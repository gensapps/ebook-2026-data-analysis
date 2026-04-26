# ch07/classify_multi.py — LLM 다중 라벨 분류 (본문 8.3)
"""실행: `python ch07/classify_multi.py`"""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from common.env import load_env  # noqa: E402


REVIEWS = [
    "배송 빠르고 가격도 저렴해요. 추천!",
    "디자인은 예쁜데 배터리가 너무 빨리 닳아요.",
    "고객센터가 친절했고 문제 해결이 빨랐습니다.",
    "노이즈 캔슬링이 기대 이하라 환불 신청 중이에요.",
]

CATEGORIES = ["배송", "품질", "가격", "서비스", "기타"]


def classify_multi(text: str, client, model: str = "gpt-4o-mini") -> list[str]:
    resp = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "system", "content":
                f"리뷰가 해당하는 카테고리를 모두 고른다: {', '.join(CATEGORIES)}. "
                '{"categories": [...]} JSON으로 반환한다.'},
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

    for r in REVIEWS:
        try:
            cats = classify_multi(r, client)
        except Exception as e:  # noqa: BLE001
            cats = [f"[error: {e}]"]
        print(f"  {cats}  |  {r}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
