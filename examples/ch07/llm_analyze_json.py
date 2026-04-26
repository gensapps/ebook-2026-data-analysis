# ch07/llm_analyze_json.py — LLM JSON 응답 고정 (본문 6.3)
"""실행: `python ch07/llm_analyze_json.py`"""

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


def analyze_json(review: str, client, model: str = "gpt-4o-mini") -> dict:
    resp = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "system",
             "content": "너는 한국어 리뷰 분석가다. JSON 객체로만 답한다."},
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
        response_format={"type": "json_object"},
        temperature=0,
    )
    return json.loads(resp.choices[0].message.content)


def main() -> int:
    load_env()
    key = os.getenv("OPENAI_API_KEY", "").strip()
    if not key:
        print("[!] OPENAI_API_KEY 가 없습니다.")
        return 1

    try:
        from openai import OpenAI
    except ImportError:
        print("[!] openai 미설치.")
        return 1

    client = OpenAI(api_key=key)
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
