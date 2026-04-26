# ch07/llm_analyze_json_claude.py — Claude JSON 응답 고정 (본문 6.3)
"""실행: `python ch07/llm_analyze_json_claude.py`"""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from common.env import load_env  # noqa: E402


SAMPLE_REVIEWS = [
    "와 이거 진짜 가성비 미쳤네요. 배송도 빨랐고 음질도 가격대비 최고.",
    "노이즈 캔슬링이 기대만큼 안 되네요. 환불 신청함.",
    "디자인은 예쁜데 배터리가 너무 빨리 닳아요.",
]


def analyze_json(review: str, client, model: str = "claude-haiku-4-5-20251001") -> dict:
    message = client.messages.create(
        model=model,
        max_tokens=512,
        system="너는 한국어 리뷰 분석가다. 반드시 JSON 객체만 반환한다. 다른 텍스트는 절대 포함하지 마라.",
        messages=[
            {"role": "user",
             "content": f"""
리뷰: {review}

아래 형식의 JSON 객체로만 응답해라:
{{
  "sentiment": "positive|negative|neutral",
  "praise": ["키워드1", "키워드2"],
  "complaint": ["키워드1", "키워드2"],
  "stars": 1~5 정수
}}
""".strip()},
        ],
        temperature=0,
    )
    raw = message.content[0].text.strip()
    # Claude가 ```json ... ``` 으로 감쌀 수 있으므로 제거
    if raw.startswith("```"):
        raw = raw.split("\n", 1)[1].rsplit("```", 1)[0].strip()
    return json.loads(raw)


def main() -> int:
    load_env()
    key = os.getenv("ANTHROPIC_API_KEY", "").strip()
    if not key:
        print("[!] ANTHROPIC_API_KEY 가 없습니다.")
        return 1

    try:
        from anthropic import Anthropic
    except ImportError:
        print("[!] anthropic 미설치.")
        return 1

    client = Anthropic(api_key=key)
    for i, r in enumerate(SAMPLE_REVIEWS, 1):
        print(f"\n[{i}] {r}")
        try:
            result = analyze_json(r, client)
            print(f"    → {result}")
        except Exception as e:  # noqa: BLE001
            print(f"    [!] {e}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
