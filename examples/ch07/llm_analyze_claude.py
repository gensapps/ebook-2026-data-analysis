# ch07/llm_analyze_claude.py — Claude 리뷰 분석 (자유 텍스트 응답, 본문 6.2)
"""실행: `python ch07/llm_analyze_claude.py`"""

from __future__ import annotations

import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from common.env import load_env  # noqa: E402


SAMPLE_REVIEW = (
    "와 이거 진짜 가성비 미쳤네요. 배송도 빨랐고 포장도 꼼꼼. "
    "음질은 가격대비 최고. 다만 케이스가 쪼금 싼티남. 별 4개드릴게여~"
)


def analyze_review(review: str, client, model: str = "claude-haiku-4-5-20251001") -> str:
    message = client.messages.create(
        model=model,
        max_tokens=512,
        system="너는 한국어 리뷰 분석가다.",
        messages=[
            {"role": "user", "content": f"""
다음 리뷰를 분석해 줘:
---
{review}
---
형식:
- 감성: 긍정/부정/중립
- 칭찬 포인트 (없으면 '없음'):
- 아쉬운 점 (없으면 '없음'):
- 별점 추정 (1~5):
""".strip()},
        ],
        temperature=0,
    )
    return message.content[0].text.strip()


def main() -> int:
    load_env()
    key = os.getenv("ANTHROPIC_API_KEY", "").strip()
    if not key:
        print("[!] ANTHROPIC_API_KEY 가 없습니다. .env 에 추가하세요.")
        return 1

    try:
        from anthropic import Anthropic
    except ImportError:
        print("[!] anthropic 미설치. `pip install anthropic`")
        return 1

    client = Anthropic(api_key=key)

    print("리뷰:")
    print(f"  {SAMPLE_REVIEW}\n")
    print("분석 결과:")
    print("-" * 60)
    try:
        print(analyze_review(SAMPLE_REVIEW, client))
    except Exception as e:  # noqa: BLE001
        print(f"[!] LLM 호출 실패: {e}")
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
