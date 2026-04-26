# ch04/step05_loop.py — 페이지 루프로 100권 수집 (본문 5.3)
"""실행: `python ch04/step05_loop.py`
약 5초 정도 걸립니다 (5페이지 × 1초 대기 + 네트워크).
"""

from __future__ import annotations

import time

import requests
from bs4 import BeautifulSoup

BASE = "https://books.toscrape.com/catalogue/page-{n}.html"
HEADERS = {"User-Agent": "Mozilla/5.0 (data-book study)"}
RATING_MAP = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}


def main() -> int:
    all_rows = []
    for n in range(1, 6):  # 5페이지 × 20권 = 100권
        url = BASE.format(n=n)
        print(f"→ 페이지 {n}: {url}")

        try:
            resp = requests.get(url, headers=HEADERS, timeout=10)
        except requests.RequestException as e:
            print(f"  [skip] 네트워크 오류: {e}")
            continue

        if resp.status_code != 200:
            print(f"  [skip] 상태 코드 {resp.status_code}")
            continue

        soup = BeautifulSoup(resp.text, "html.parser")
        for card in soup.select("article.product_pod"):
            all_rows.append({
                "title": card.select_one("h3 a")["title"],
                "price": card.select_one(".price_color").text,
                "rating": RATING_MAP.get(card.select_one(".star-rating")["class"][1], 0),
                "link": card.select_one("h3 a")["href"],
            })

        time.sleep(1.0)  # 예절 대기 — 줄이지 마세요

    print(f"\n총 {len(all_rows)}권 수집 완료")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
