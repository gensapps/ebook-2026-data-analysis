# ch11/llm_sentiment.py — 리뷰 1건의 aspect/키워드 JSON 분석 (본문 2.2)
"""실행: `python ch11/llm_sentiment.py`"""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from common.env import load_env  # noqa: E402


SAMPLE = "배송도 빠르고 음질도 가격 대비 좋아요. 다만 케이스가 싼티남."

SYSTEM = "한국어 리뷰의 감성을 분석한다. JSON만 반환한다."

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


def sentiment_of(text: str, client, model: str = "gpt-4o-mini") -> dict:
    resp = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "system", "content": SYSTEM},
            {"role": "user", "content": USER_TPL.format(text=text)},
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
    from openai import OpenAI

    client = OpenAI(api_key=key)
    print(f"리뷰: {SAMPLE}\n")
    result = sentiment_of(SAMPLE, client)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
