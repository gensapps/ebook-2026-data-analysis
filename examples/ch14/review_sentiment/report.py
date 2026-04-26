# ch14/review_sentiment/report.py — AI 리포트 자동 생성 (본문 5)
"""통계 요약 + LLM 호출로 한 장짜리 실무 리포트 생성."""

from __future__ import annotations

import json
import os
from collections import Counter

import pandas as pd
from dotenv import load_dotenv

load_dotenv()


REPORT_SYS = (
    "너는 고객 경험 분석 전문가다. 실무자가 읽기 편한 한글 리포트를 쓴다.\n"
    "- 감정 숫자보다 '무엇이 문제인가'와 '다음에 뭘 하면 좋은가'를 강조.\n"
    "- 과장 없이 사실과 근거 중심으로.\n"
    "- 마크다운 헤더(##, ###)와 간결한 불릿 사용."
)

USER_TPL = """분석 대상:
- 기간: {start} ~ {end}
- 제품: {products}
- 총 리뷰: {total}건

감성 분포:
- positive: {pos_cnt} ({pos_pct:.1f}%)
- negative: {neg_cnt} ({neg_pct:.1f}%)
- neutral:  {neu_cnt} ({neu_pct:.1f}%)

측면별 부정 건수:
{aspects_neg}

칭찬 TOP10 키워드:
{top_praise}

불만 TOP10 키워드:
{top_complaint}

위 데이터를 바탕으로 아래 섹션 구조로 한 장짜리 리포트를 작성해라:
## 요약
### 긍정 포인트 TOP3
### 부정 포인트 TOP3
### 시간적 변화와 해석
### 추천 조치 3가지
### 주의할 점
"""


def _parse_list(val) -> list:
    if isinstance(val, list):
        return val
    if not val:
        return []
    try:
        return json.loads(val)
    except (json.JSONDecodeError, TypeError):
        return []


def _parse_aspects(val) -> dict:
    if isinstance(val, dict):
        return val
    if not val:
        return {}
    try:
        return json.loads(val)
    except (json.JSONDecodeError, TypeError):
        return {}


def compute_stats(df: pd.DataFrame, start: str, end: str, products: list[str]) -> dict:
    total = len(df)
    vc = df["sentiment"].value_counts() if total else pd.Series(dtype=int)

    def pct(k: str) -> float:
        return (vc.get(k, 0) / total * 100) if total else 0.0

    neg_rows = []
    for asp in ["delivery", "quality", "price", "service"]:
        n = df["aspects"].apply(lambda a, asp=asp: _parse_aspects(a).get(asp) == "negative").sum()
        neg_rows.append(f"- {asp}: {int(n)}건")

    pos_c, neg_c = Counter(), Counter()
    for _, row in df.iterrows():
        pos_c.update(_parse_list(row.get("praise")))
        neg_c.update(_parse_list(row.get("complaint")))

    return {
        "start": start,
        "end": end,
        "products": ", ".join(products) if products else "(전체)",
        "total": total,
        "pos_cnt": int(vc.get("positive", 0)),
        "pos_pct": pct("positive"),
        "neg_cnt": int(vc.get("negative", 0)),
        "neg_pct": pct("negative"),
        "neu_cnt": int(vc.get("neutral", 0)),
        "neu_pct": pct("neutral"),
        "aspects_neg": "\n".join(neg_rows),
        "top_praise": "\n".join(f"- {k} ({v})" for k, v in pos_c.most_common(10)) or "- (없음)",
        "top_complaint": "\n".join(f"- {k} ({v})" for k, v in neg_c.most_common(10)) or "- (없음)",
    }


def generate_report(stats: dict, model: str = "gpt-4o-mini") -> str:
    key = os.getenv("OPENAI_API_KEY", "").strip()
    if not key:
        return "[!] OPENAI_API_KEY 가 없어 리포트를 생성할 수 없습니다."

    from openai import OpenAI

    client = OpenAI(api_key=key)
    resp = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "system", "content": REPORT_SYS},
            {"role": "user", "content": USER_TPL.format(**stats)},
        ],
        temperature=0.2,
    )
    return resp.choices[0].message.content or ""
