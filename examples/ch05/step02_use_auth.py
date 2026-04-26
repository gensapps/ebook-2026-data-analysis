# ch05/step02_use_auth.py — 저장된 auth.json 으로 로그인 재사용 (본문 5.4)
"""`step01_login_save.py` 로 저장한 `auth.json` 을 사용해 로그인 후 페이지에 접근.

실행:
    python ch05/step02_use_auth.py \\
        --target https://example.com/mypage \\
        --auth auth.json
"""

from __future__ import annotations

import argparse
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser(description="저장된 세션으로 페이지 접근")
    parser.add_argument("--target", required=True, help="로그인 필요 페이지 URL")
    parser.add_argument("--auth", default="auth.json")
    parser.add_argument("--headless", action="store_true", default=True)
    parser.add_argument("--show-browser", action="store_true")
    args = parser.parse_args()

    auth_path = Path(args.auth)
    if not auth_path.exists():
        print(f"[!] {auth_path} 가 없습니다. 먼저 step01_login_save.py 로 만드세요.")
        return 1

    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print("[!] playwright 가 필요합니다.")
        return 1

    headless = not args.show_browser
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=headless)
        ctx = browser.new_context(storage_state=str(auth_path), locale="ko-KR")
        page = ctx.new_page()

        try:
            page.goto(args.target, wait_until="domcontentloaded", timeout=30_000)
        except Exception as e:  # noqa: BLE001
            print(f"[!] 접근 실패: {e}")
            browser.close()
            return 1

        html = page.content()
        print(f"현재 URL: {page.url}")
        print(f"HTML 크기: {len(html):,}자")
        print("앞 500자 미리보기:")
        print("-" * 60)
        print(html[:500])
        print("-" * 60)
        browser.close()

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
