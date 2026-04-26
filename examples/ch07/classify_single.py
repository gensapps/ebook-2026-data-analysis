# ch07/classify_single.py — LLM 단일 카테고리 분류 (본문 8.2)
"""실행: `python ch07/classify_single.py`"""

from __future__ import annotations

import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from common.env import load_env  # noqa: E402


REVIEWS = [
    "배송이 진짜 빠르네요.",
    "가격 대비 괜찮습니다.",
    "노이즈 캔슬링이 기대 이하.",
    "고객센터가 친절했어요.",
    "디자인도 예쁘고 가볍습니다.",
]

CATEGORIES = ["배송", "품질", "가격", "서비스", "기타"]


def classify(text: str, client, model: str = "gpt-4o-mini") -> str:
    resp = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "system",
             "content": f"다음 카테고리 중 하나를 고른다: {', '.join(CATEGORIES)}. "
                        "카테고리 이름만 한 단어로 반환한다."},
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

    for r in REVIEWS:
        try:
            cat = classify(r, client)
        except Exception as e:  # noqa: BLE001
            cat = f"[error: {e}]"
        print(f"  [{cat:5s}] {r}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
