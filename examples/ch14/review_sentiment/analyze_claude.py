# ch14/review_sentiment/analyze_claude.py — Claude 배치 분석 파이프라인 (본문 3)
"""실행:
    python collect.py
    python -c "from analyze_claude import run_pipeline; run_pipeline()"

- 배치 단위로 묶어 API 호출 수 최소화
- 중간 실패 시 재시도 + 건너뛰기
- 결과를 `cache/analyzed_reviews.csv` 로 저장, 재실행 시 증분 처리
"""

from __future__ import annotations

import json
import os
import time

import pandas as pd
from dotenv import load_dotenv

from config import ANALYZED_CSV, BATCH_SIZE, DEFAULT_MODEL_CLAUDE, RAW_CSV, SCHEMA_HINT, SYSTEM_PROMPT

load_dotenv()


def _client():
    key = os.getenv("ANTHROPIC_API_KEY", "").strip()
    if not key:
        raise RuntimeError("ANTHROPIC_API_KEY 가 없습니다. .env 를 확인하세요.")
    from anthropic import Anthropic
    return Anthropic(api_key=key)


def analyze_one(review: str, model: str = DEFAULT_MODEL_CLAUDE) -> dict:
    client = _client()
    user_msg = f"리뷰: {review}\n\n{SCHEMA_HINT}"
    message = client.messages.create(
        model=model,
        max_tokens=512,
        system=SYSTEM_PROMPT + "\n반드시 JSON만 반환한다. 다른 텍스트는 절대 포함하지 마라.",
        messages=[
            {"role": "user", "content": user_msg},
        ],
        temperature=0,
    )
    raw = message.content[0].text.strip()
    if raw.startswith("```"):
        raw = raw.split("\n", 1)[1].rsplit("```", 1)[0].strip()
    return json.loads(raw)


def analyze_batch(reviews: list[str], model: str = DEFAULT_MODEL_CLAUDE) -> list[dict]:
    """여러 리뷰를 한 번의 호출로 분석. items 배열 반환."""
    client = _client()
    numbered = "\n".join(f"{i+1}. {r}" for i, r in enumerate(reviews))
    user_msg = (
        f"아래 리뷰들 각각을 위와 동일한 스키마로 분석해 "
        f'{{"items": [...]}} JSON 형태로 돌려주세요. 각 원소는 '
        f'{{"idx": 1~N, ... 스키마 필드들}} 로 구성합니다.\n\n'
        f"{SCHEMA_HINT}\n\n"
        f"리뷰:\n{numbered}"
    )
    message = client.messages.create(
        model=model,
        max_tokens=4096,
        system=SYSTEM_PROMPT + "\n반드시 JSON만 반환한다. 다른 텍스트는 절대 포함하지 마라.",
        messages=[
            {"role": "user", "content": user_msg},
        ],
        temperature=0,
    )
    raw = message.content[0].text.strip()
    if raw.startswith("```"):
        raw = raw.split("\n", 1)[1].rsplit("```", 1)[0].strip()
    data = json.loads(raw)
    if "items" in data:
        return data["items"]
    # 모델이 키 이름을 달리 쓸 경우 방어
    for v in data.values():
        if isinstance(v, list):
            return v
    return []


def run_pipeline(raw_csv: str | None = None,
                 batch_size: int = BATCH_SIZE) -> pd.DataFrame:
    """원본 CSV 를 읽어 미분석 행만 LLM 으로 분석·저장."""
    from tqdm import tqdm

    raw_path = raw_csv or RAW_CSV
    df_raw = pd.read_csv(raw_path, encoding="utf-8-sig")
    ANALYZED_CSV.parent.mkdir(parents=True, exist_ok=True)

    if ANALYZED_CSV.exists():
        done = pd.read_csv(ANALYZED_CSV, encoding="utf-8-sig")
        todo = df_raw[~df_raw["id"].isin(done["id"])]
        print(f"캐시 {len(done)}건 · 추가 분석 {len(todo)}건")
    else:
        done = pd.DataFrame()
        todo = df_raw
        print(f"새로 분석 {len(todo)}건")

    new_rows: list[dict] = []
    for i in tqdm(range(0, len(todo), batch_size), desc="LLM 배치"):
        chunk = todo.iloc[i:i + batch_size]
        try:
            parsed = analyze_batch(chunk["text"].tolist())
        except Exception as e:  # noqa: BLE001
            print(f"  [skip] batch {i}: {e}")
            time.sleep(2)
            continue

        if len(parsed) < len(chunk):
            print(f"  [warn] batch {i}: {len(chunk)}건 요청 → {len(parsed)}건 반환")
        for j in range(len(chunk)):
            if j >= len(parsed):
                break
            p = parsed[j]
            r = chunk.iloc[j]
            new_rows.append({
                "id": int(r["id"]),
                "product": r["product"],
                "date": r["date"],
                "text": r["text"],
                "sentiment": p.get("sentiment"),
                "score": p.get("score"),
                "aspects": json.dumps(p.get("aspects", {}), ensure_ascii=False),
                "praise": json.dumps(p.get("praise", []), ensure_ascii=False),
                "complaint": json.dumps(p.get("complaint", []), ensure_ascii=False),
            })

    new_df = pd.DataFrame(new_rows)
    final = pd.concat([done, new_df], ignore_index=True) if not done.empty else new_df
    if not final.empty:
        final.to_csv(ANALYZED_CSV, index=False, encoding="utf-8-sig")
        print(f"저장: {ANALYZED_CSV.resolve()}  (총 {len(final)}건)")
    return final


if __name__ == "__main__":
    run_pipeline()
