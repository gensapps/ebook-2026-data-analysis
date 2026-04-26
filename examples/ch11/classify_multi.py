# ch11/classify_multi.py — 다중 라벨 분류 (본문 5.3)
"""실행: `python ch11/classify_multi.py`"""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from common.env import load_env  # noqa: E402

from sample_reviews import make_sample  # noqa: E402

CATEGORIES = ["배송", "품질", "가격", "서비스", "기타"]


def classify_multi(text: str, client, model: str = "gpt-4o-mini") -> list[str]:
    resp = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "system",
             "content": f"리뷰가 해당하는 카테고리를 모두 고른다: {', '.join(CATEGORIES)}. "
                        '{"categories": [...]} JSON으로 반환.'},
            {"role": "user", "content": text},
        ],
        response_format={"type": "json_object"},
        temperature=0,
    )
    return json.loads(resp.choices[0].message.content).get("categories", [])


def main() -> int:
    load_env()
    key = os.getenv("OPENAI_API_KEY", "").strip()
    if not key:
        print("[!] OPENAI_API_KEY 가 없습니다.")
        return 1

    from openai import OpenAI

    client = OpenAI(api_key=key)
    df = make_sample(n=15)
    for _, row in df.iterrows():
        try:
            cats = classify_multi(row["text"], client)
        except Exception as e:  # noqa: BLE001
            cats = [f"err: {e}"]
        print(f"  {cats}  |  {row['text']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
