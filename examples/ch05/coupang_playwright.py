# ch05/coupang_playwright.py — Playwright로 쿠팡 검색 결과 맛보기 (본문 4.4)
"""학습 목적의 **소량** 수집 예제.

실행: `python ch05/coupang_playwright.py --keyword "무선 이어폰"`
사전: `playwright install chromium`

주의:
- 쿠팡은 봇 탐지가 강한 편이라 IP/시점에 따라 실패할 수 있습니다.
- 본 스크립트는 상품 제목 상위 몇 개만 출력하는 **데모**입니다.
- 실제 분석이라면 파트너스 API 또는 제휴를 고려하세요.
"""

from __future__ import annotations

import argparse
import sys


def run(keyword: str, limit: int, headless: bool) -> int:
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print("[!] playwright 가 설치되지 않았습니다.")
        print("    pip install playwright && playwright install chromium")
        return 1

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=headless)
        ctx = browser.new_context(
            locale="ko-KR",
            user_agent=(
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                "(KHTML, like Gecko) Chrome/122.0 Safari/537.36"
            ),
        )
        page = ctx.new_page()

        url = f"https://www.coupang.com/np/search?q={keyword}"
        try:
            page.goto(url, wait_until="domcontentloaded", timeout=30_000)
            page.wait_for_selector("li.search-product", timeout=15_000)
        except Exception as e:  # noqa: BLE001
            print(f"[!] 페이지 로드 실패: {e}")
            print("    - 쿠팡 봇 탐지에 걸렸을 수 있습니다.")
            print("    - headless=False 로 바꿔 보세요 (브라우저 UI 표시).")
            browser.close()
            return 1

        titles = page.eval_on_selector_all(
            "li.search-product .name",
            "nodes => nodes.map(n => n.innerText)",
        )
        prices = page.eval_on_selector_all(
            "li.search-product .price-value",
            "nodes => nodes.map(n => n.innerText)",
        )

        print(f"\n검색어: {keyword}")
        print(f"수집 제목 {len(titles)}건 (앞 {limit}건만 표시):\n")
        for i, (t, p_) in enumerate(zip(titles[:limit], prices[:limit])):
            print(f"  {i+1:2d}. [{p_}원] {t}")

        browser.close()
        return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="쿠팡 검색 데모 (Playwright)")
    parser.add_argument("--keyword", default="무선 이어폰")
    parser.add_argument("--limit", type=int, default=5, help="출력 개수")
    parser.add_argument("--show-browser", action="store_true", help="headless=False 로 실행")
    args = parser.parse_args()

    return run(args.keyword, args.limit, headless=not args.show_browser)


if __name__ == "__main__":
    sys.exit(main())
