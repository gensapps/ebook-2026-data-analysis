# ch02/hello_claude.py — Claude API 첫 호출 (본문 6.3)
"""claude-haiku-4-5 모델로 결측치 설명 한 줄 받기.

실행: `python ch02/hello_claude.py`
필요한 키: `.env` 의 `ANTHROPIC_API_KEY`
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from common.env import load_env  # noqa: E402


def main() -> int:
    load_env()
    key = os.getenv("ANTHROPIC_API_KEY", "").strip()
    if not key:
        print("[!] ANTHROPIC_API_KEY 가 설정되지 않았습니다.")
        print("    1) console.anthropic.com 에서 키를 발급받으세요.")
        print("    2) examples/.env 에 ANTHROPIC_API_KEY=... 추가 후 다시 실행.")
        return 1

    try:
        from anthropic import Anthropic
    except ImportError:
        print("[!] anthropic 가 설치되지 않았습니다. `pip install anthropic`")
        return 1

    client = Anthropic(api_key=key)
    try:
        message = client.messages.create(
            model="claude-haiku-4-5-20251001",
            max_tokens=256,
            messages=[
                {"role": "user", "content": "데이터 분석에서 '결측치'가 뭔지 한 줄로 설명해 줘."},
            ],
        )
    except Exception as e:  # noqa: BLE001
        print(f"[!] Claude 호출 실패: {e}")
        print("    - 키 또는 결제 수단을 확인하세요.")
        return 1

    content = message.content[0].text or "(빈 응답)"
    print(content.strip())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
