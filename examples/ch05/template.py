# ch05/template.py — 실전 스크래퍼 공통 뼈대 (본문 6.3)
"""여러 키워드 × 여러 페이지를 훑는 Playwright 스크래퍼의 골격.

실행: `python ch05/template.py --keywords "무선 이어폰" "기계식 키보드"`

실제 사이트의 선택자는 각자 상황에 맞게 수정하세요. 이 파일은 **템플릿**입니다.
"""

from __future__ import annotations

import argparse
import random
import time
from pathlib import Path

import pandas as pd


DEFAULT_UA = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/122.0 Safari/537.36"
)


def scrape_one(page, keyword: str, selector_card: str, selector_title: str,
               selector_price: str, selector_link: str,
               scroll_times: int = 3) -> list[dict]:
    """한 키워드에 대해 카드를 훑어 list[dict] 반환."""
    # 실제 사이트 URL 로 바꾸세요
    page.goto(f"https://example.com/search?q={keyword}", wait_until="domcontentloaded")
    try:
        page.wait_for_selector(selector_card, timeout=10_000)
    except Exception:  # noqa: BLE001
        print(f"  [skip] '{keyword}' 카드 selector 대기 실패")
        return []

    # 무한 스크롤 대응
    for _ in range(scroll_times):
        page.mouse.wheel(0, 4000)
        time.sleep(1.5)

    cards = page.query_selector_all(selector_card)
    rows: list[dict] = []
    for c in cards:
        try:
            title_el = c.query_selector(selector_title)
            price_el = c.query_selector(selector_price)
            link_el = c.query_selector(selector_link)
            rows.append({
                "title": title_el.inner_text() if title_el else None,
                "price": price_el.inner_text() if price_el else None,
                "link": link_el.get_attribute("href") if link_el else None,
            })
        except Exception as e:  # noqa: BLE001
            print(f"    [warn] 카드 파싱 실패: {e}")
    return rows


def main() -> int:
    parser = argparse.ArgumentParser(description="실전 스크래퍼 템플릿")
    parser.add_argument("--keywords", nargs="+", required=True)
    parser.add_argument("--out-dir", default="raw")
    parser.add_argument("--selector-card", default=".product-card")
    parser.add_argument("--selector-title", default=".title")
    parser.add_argument("--selector-price", default=".price")
    parser.add_argument("--selector-link", default="a")
    parser.add_argument("--show-browser", action="store_true")
    args = parser.parse_args()

    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print("[!] playwright 가 필요합니다.")
        return 1

    out_dir = Path(args.out_dir)
    out_dir.mkdir(exist_ok=True)

    all_rows: list[dict] = []
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=not args.show_browser)
        ctx = browser.new_context(user_agent=DEFAULT_UA, locale="ko-KR")
        page = ctx.new_page()

        for kw in args.keywords:
            rows = scrape_one(
                page, kw,
                args.selector_card, args.selector_title,
                args.selector_price, args.selector_link,
            )
            print(f"  {kw}: {len(rows)}건")
            all_rows.extend([{"keyword": kw, **r} for r in rows])
            time.sleep(random.uniform(2.0, 4.0))  # 예절 대기 + 약간의 랜덤

        browser.close()

    df = pd.DataFrame(all_rows)
    out_path = out_dir / "products.csv"
    df.to_csv(out_path, index=False, encoding="utf-8-sig")
    print(f"\n저장: {out_path.resolve()}  ({len(df)}행)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
