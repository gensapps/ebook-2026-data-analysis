# ch11/classify_single.py — 단일 라벨 분류 (본문 5.2, Ch.7 와 거의 동일)
"""실행: `python ch11/classify_single.py`"""

from __future__ import annotations

import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from common.env import load_env  # noqa: E402

from sample_reviews import make_sample  # noqa: E402

CATEGORIES = ["배송", "품질", "가격", "서비스", "기타"]


def classify(text: str, client, model: str = "gpt-4o-mini") -> str:
    resp = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "system",
             "content": f"리뷰를 다음 카테고리 중 하나로 분류한다: {', '.join(CATEGORIES)}. "
                        "카테고리 이름만 반환."},
            {"role": "user", "content": text},
        ],
        temperature=0,
    )
    return resp.choices[0].message.content.strip()


def main() -> int:
    load_env()
    key = os.getenv("OPENAI_API_KEY", "").strip()
    if not key:
        print("[!] OPENAI_API_KEY 가 없습니다.")
        return 1

    from openai import OpenAI

    client = OpenAI(api_key=key)
    df = make_sample(n=20)
    for _, row in df.iterrows():
        try:
            cat = classify(row["text"], client)
        except Exception as e:  # noqa: BLE001
            cat = f"[err: {e}]"
        print(f"  [{cat:5s}] {row['text']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
