# ch11/classify_multi_claude.py — 다중 라벨 분류 (본문 5.3, Claude 버전)
"""실행: `python ch11/classify_multi_claude.py`"""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from common.env import load_env  # noqa: E402

from sample_reviews import make_sample  # noqa: E402

CATEGORIES = ["배송", "품질", "가격", "서비스", "기타"]


def classify_multi(text: str, client, model: str = "claude-haiku-4-5-20251001") -> list[str]:
    message = client.messages.create(
        model=model,
        max_tokens=256,
        system=f"리뷰가 해당하는 카테고리를 모두 고른다: {', '.join(CATEGORIES)}. "
               '반드시 {"categories": [...]} JSON으로만 반환. 다른 텍스트는 절대 포함하지 마라.',
        messages=[
            {"role": "user", "content": text},
        ],
        temperature=0,
    )
    raw = message.content[0].text.strip()
    if raw.startswith("```"):
        raw = raw.split("\n", 1)[1].rsplit("```", 1)[0].strip()
    return json.loads(raw).get("categories", [])


def main() -> int:
    load_env()
    key = os.getenv("ANTHROPIC_API_KEY", "").strip()
    if not key:
        print("[!] ANTHROPIC_API_KEY 가 없습니다.")
        return 1

    from anthropic import Anthropic

    client = Anthropic(api_key=key)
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
