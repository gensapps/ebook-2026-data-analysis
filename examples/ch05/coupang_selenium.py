# ch05/coupang_selenium.py — Selenium으로 쿠팡 검색 결과 맛보기 (본문 4.5)
"""Playwright 대신 Selenium을 쓰는 대안. 기존에 팀이 Selenium을 쓰고 있다면 참고.

실행: `python ch05/coupang_selenium.py --keyword "무선 이어폰"`
사전: Chrome 설치 (Selenium 4.x는 driver를 자동 관리)
"""

from __future__ import annotations

import argparse
import sys
import time


def run(keyword: str, limit: int, headless: bool) -> int:
    try:
        from selenium import webdriver
        from selenium.webdriver.chrome.options import Options
        from selenium.webdriver.common.by import By
    except ImportError:
        print("[!] selenium 이 설치되지 않았습니다. `pip install selenium`")
        return 1

    opts = Options()
    if headless:
        opts.add_argument("--headless=new")
    opts.add_argument(
        "--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
        "(KHTML, like Gecko) Chrome/122.0 Safari/537.36"
    )

    try:
        driver = webdriver.Chrome(options=opts)
    except Exception as e:  # noqa: BLE001
        print(f"[!] Chrome 드라이버 초기화 실패: {e}")
        print("    Chrome 설치 여부 확인 또는 `webdriver-manager` 사용을 고려.")
        return 1

    try:
        driver.get(f"https://www.coupang.com/np/search?q={keyword}")
        driver.implicitly_wait(5)
        time.sleep(2.0)  # 동적 로딩 대기

        products = driver.find_elements(By.CSS_SELECTOR, "li.search-product .name")
        print(f"\n검색어: {keyword}")
        print(f"수집 제목 {len(products)}건 (앞 {limit}건만 표시):\n")
        for i, p in enumerate(products[:limit]):
            print(f"  {i+1:2d}. {p.text}")
    except Exception as e:  # noqa: BLE001
        print(f"[!] 크롤링 실패: {e}")
        return 1
    finally:
        driver.quit()

    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="쿠팡 검색 데모 (Selenium)")
    parser.add_argument("--keyword", default="무선 이어폰")
    parser.add_argument("--limit", type=int, default=5)
    parser.add_argument("--show-browser", action="store_true")
    args = parser.parse_args()
    return run(args.keyword, args.limit, headless=not args.show_browser)


if __name__ == "__main__":
    sys.exit(main())
