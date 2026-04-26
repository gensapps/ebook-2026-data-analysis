# ch11/llm_sentiment_claude.py — 리뷰 1건의 aspect/키워드 JSON 분석 (본문 2.2, Claude 버전)
"""실행: `python ch11/llm_sentiment_claude.py`"""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from common.env import load_env  # noqa: E402


SAMPLE = "배송도 빠르고 음질도 가격 대비 좋아요. 다만 케이스가 싼티남."

SYSTEM = "한국어 리뷰의 감성을 분석한다. 반드시 JSON만 반환한다. 다른 텍스트는 절대 포함하지 마라."

USER_TPL = """리뷰: {text}

다음 JSON 스키마로 응답:
{{
  "sentiment": "positive|negative|neutral",
  "score": -1.0 ~ 1.0 사이 실수,
  "aspects": {{
    "delivery": "positive|negative|neutral|not_mentioned",
    "quality":  "positive|negative|neutral|not_mentioned",
    "price":    "positive|negative|neutral|not_mentioned",
    "service":  "positive|negative|neutral|not_mentioned"
  }},
  "praise": [핵심 칭찬 키워드],
  "complaint": [핵심 불만 키워드]
}}
"""


def sentiment_of(text: str, client, model: str = "claude-haiku-4-5-20251001") -> dict:
    message = client.messages.create(
        model=model,
        max_tokens=512,
        system=SYSTEM,
        messages=[
            {"role": "user", "content": USER_TPL.format(text=text)},
        ],
        temperature=0,
    )
    raw = message.content[0].text.strip()
    if raw.startswith("```"):
        raw = raw.split("\n", 1)[1].rsplit("```", 1)[0].strip()
    return json.loads(raw)


def main() -> int:
    load_env()
    key = os.getenv("ANTHROPIC_API_KEY", "").strip()
    if not key:
        print("[!] ANTHROPIC_API_KEY 가 없습니다.")
        return 1
    from anthropic import Anthropic

    client = Anthropic(api_key=key)
    print(f"리뷰: {SAMPLE}\n")
    result = sentiment_of(SAMPLE, client)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
