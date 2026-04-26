# ch02/hello_gemini.py — Google Gemini 첫 호출 (본문 6.1)
"""Gemini API로 한 문장 응원 받기.

실행: `python ch02/hello_gemini.py`
필요한 키: `.env` 의 `GEMINI_API_KEY`
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

# common 모듈을 import하기 위한 sys.path 설정
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from common.env import load_env  # noqa: E402


def main() -> int:
    load_env()
    key = os.getenv("GEMINI_API_KEY", "").strip()
    if not key:
        print("[!] GEMINI_API_KEY 가 설정되지 않았습니다.")
        print("    1) aistudio.google.com 에서 키를 발급받으세요.")
        print("    2) examples/.env 에 GEMINI_API_KEY=... 추가 후 다시 실행.")
        return 1

    try:
        from google import genai
    except ImportError:
        print("[!] google-genai 가 설치되지 않았습니다. `pip install google-genai`")
        return 1

    client = genai.Client(api_key=key)
    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents="데이터 분석을 막 시작한 비전공자에게 짧은 응원 한 문장을 해 줘.",
        )
    except Exception as e:  # noqa: BLE001
        print(f"[!] Gemini 호출 실패: {e}")
        print("    - 키가 유효한지 다시 확인하세요.")
        print("    - 무료 티어 한도 초과일 수 있습니다 (1~2분 후 재시도).")
        return 1

    print(response.text.strip() if response.text else "(빈 응답)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
