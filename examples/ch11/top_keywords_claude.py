# ch11/top_keywords_claude.py — LLM 배치 요약 + 키워드 합산 (본문 4.1, 4.2, Claude 버전)
"""실행: `python ch11/top_keywords_claude.py`

샘플 리뷰 목록을 배치(기본 50건)로 요약해 LLM에 키워드 TOP5를 뽑게 하고,
여러 배치를 Counter 로 합산합니다.
"""

from __future__ import annotations

import json
import os
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from common.env import load_env  # noqa: E402
from sample_reviews import make_sample  # noqa: E402


SYSTEM = "쇼핑몰 리뷰 목록을 주제별로 요약한다. 반드시 JSON만 반환한다. 다른 텍스트는 절대 포함하지 마라."

USER_TPL = """리뷰 목록:
{joined}

다음 JSON으로 답:
{{
  "top_praise": [{{"keyword": str, "count": int}}],
  "top_complaint": [{{"keyword": str, "count": int}}]
}}
최대 5개씩.
"""


def topic_summary(reviews: list[str], client, model: str = "claude-haiku-4-5-20251001") -> dict:
    joined = "\n".join(f"- {r}" for r in reviews)
    message = client.messages.create(
        model=model,
        max_tokens=1024,
        system=SYSTEM,
        messages=[
            {"role": "user", "content": USER_TPL.format(joined=joined)},
        ],
        temperature=0,
    )
    raw = message.content[0].text.strip()
    if raw.startswith("```"):
        raw = raw.split("\n", 1)[1].rsplit("```", 1)[0].strip()
    return json.loads(raw)


def agg_topic(reviews: list[str], client, batch: int = 50) -> dict:
    pos, neg = Counter(), Counter()
    for i in range(0, len(reviews), batch):
        chunk = reviews[i:i + batch]
        try:
            summary = topic_summary(chunk, client)
        except Exception as e:  # noqa: BLE001
            print(f"  [skip batch {i}] {e}")
            continue
        for item in summary.get("top_praise", []):
            pos[item["keyword"]] += int(item.get("count", 1))
        for item in summary.get("top_complaint", []):
            neg[item["keyword"]] += int(item.get("count", 1))
    return {"praise": pos.most_common(10), "complaint": neg.most_common(10)}


def main() -> int:
    load_env()
    key = os.getenv("ANTHROPIC_API_KEY", "").strip()
    if not key:
        print("[!] ANTHROPIC_API_KEY 가 없습니다.")
        return 1

    from anthropic import Anthropic

    client = Anthropic(api_key=key)
    reviews_df = make_sample(n=100)
    reviews = reviews_df["text"].tolist()

    print(f"리뷰 {len(reviews)}건 · 배치 크기 50")
    result = agg_topic(reviews, client, batch=50)
    print("\n칭찬 TOP:")
    for k, v in result["praise"]:
        print(f"  {k:15s}  {v}")
    print("\n불만 TOP:")
    for k, v in result["complaint"]:
        print(f"  {k:15s}  {v}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
