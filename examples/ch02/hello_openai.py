# ch02/hello_openai.py — OpenAI API 첫 호출 (본문 6.2)
"""gpt-4o-mini 모델로 결측치 설명 한 줄 받기.

실행: `python ch02/hello_openai.py`
필요한 키: `.env` 의 `OPENAI_API_KEY`
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from common.env import load_env  # noqa: E402


def main() -> int:
    load_env()
    key = os.getenv("OPENAI_API_KEY", "").strip()
    if not key:
        print("[!] OPENAI_API_KEY 가 설정되지 않았습니다.")
        print("    1) platform.openai.com 에서 키를 발급받으세요.")
        print("    2) examples/.env 에 OPENAI_API_KEY=... 추가 후 다시 실행.")
        return 1

    try:
        from openai import OpenAI
    except ImportError:
        print("[!] openai 가 설치되지 않았습니다. `pip install openai`")
        return 1

    client = OpenAI(api_key=key)
    try:
        resp = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "user", "content": "데이터 분석에서 '결측치'가 뭔지 한 줄로 설명해 줘."},
            ],
        )
    except Exception as e:  # noqa: BLE001
        print(f"[!] OpenAI 호출 실패: {e}")
        print("    - 키 또는 결제 수단을 확인하세요.")
        return 1

    content = resp.choices[0].message.content or "(빈 응답)"
    print(content.strip())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
