# ch05/step01_login_save.py — 로그인 상태를 auth.json 으로 저장 (본문 5.4)
"""Playwright 로 브라우저를 띄워 로그인한 뒤, 세션 쿠키를 `auth.json` 으로 저장합니다.

이 스크립트는 **example.com** 을 기본 대상으로 하며, 실제 사이트에 맞게 URL/셀렉터를 조정하세요.

실행:
    python ch05/step01_login_save.py \\
        --login-url https://example.com/login \\
        --success-url-pattern "**/mypage**" \\
        --user-selector "#username" \\
        --pass-selector "#password" \\
        --submit-selector "#login-button"

필요한 .env 값:
    MY_ID=your_id
    MY_PW=your_password
"""

from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from common.env import load_env  # noqa: E402


def main() -> int:
    parser = argparse.ArgumentParser(description="로그인 세션 저장 (최초 1회)")
    parser.add_argument("--login-url", required=True)
    parser.add_argument("--success-url-pattern", default="**/mypage**",
                        help="로그인 성공 후 도달할 URL 패턴 (Playwright glob)")
    parser.add_argument("--user-selector", default="#username")
    parser.add_argument("--pass-selector", default="#password")
    parser.add_argument("--submit-selector", default="#login-button")
    parser.add_argument("--out", default="auth.json")
    parser.add_argument("--wait", type=int, default=60,
                        help="성공 URL 도달까지 최대 대기 초 (CAPTCHA 수동 해결용)")
    args = parser.parse_args()

    load_env()
    user = os.getenv("MY_ID", "")
    pw = os.getenv("MY_PW", "")
    if not user or not pw:
        print("[!] .env 에 MY_ID / MY_PW 를 설정하세요.")
        return 1

    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print("[!] playwright 가 필요합니다. pip install playwright && playwright install chromium")
        return 1

    with sync_playwright() as p:
        # headless=False — 캡차 등 수동 대응을 위해
        browser = p.chromium.launch(headless=False)
        ctx = browser.new_context(locale="ko-KR")
        page = ctx.new_page()

        print(f"→ 로그인 페이지 이동: {args.login_url}")
        page.goto(args.login_url, wait_until="domcontentloaded")

        try:
            page.fill(args.user_selector, user)
            page.fill(args.pass_selector, pw)
            page.click(args.submit_selector)
        except Exception as e:  # noqa: BLE001
            print(f"[!] 로그인 폼 조작 실패: {e}")
            print("    선택자를 확인하거나 --wait 을 늘려 수동으로 로그인하세요.")

        print(f"→ 성공 URL({args.success_url_pattern}) 도달까지 최대 {args.wait}초 대기")
        print("  CAPTCHA·2차인증이 있으면 브라우저에서 직접 해결하세요.")
        try:
            page.wait_for_url(args.success_url_pattern, timeout=args.wait * 1000)
            print("→ 로그인 성공 확인")
        except Exception:  # noqa: BLE001
            print("[!] 성공 URL 에 도달하지 못했습니다. 그래도 현재 상태를 저장합니다.")

        out_path = Path(args.out)
        ctx.storage_state(path=str(out_path))
        print(f"\n저장 완료: {out_path.resolve()}")
        print("  이 파일은 쿠키·localStorage를 포함합니다. **절대 커밋하지 마세요.**")
        browser.close()

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
