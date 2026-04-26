# ch04/step07_save_csv.py — 수집 결과를 CSV로 저장 (본문 6.1)
"""실행: `python ch04/step07_save_csv.py`
페이지 5개(100권)만 수집해 `books_sample.csv`로 저장합니다.
"""

from __future__ import annotations

import csv
import time
from pathlib import Path

import requests
from bs4 import BeautifulSoup

BASE = "https://books.toscrape.com/catalogue/page-{n}.html"
HEADERS = {"User-Agent": "Mozilla/5.0 (data-book study)"}
RATING_MAP = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}
OUT = Path("books_sample.csv")


def main() -> int:
    rows = []
    for n in range(1, 6):
        url = BASE.format(n=n)
        resp = requests.get(url, headers=HEADERS, timeout=10)
        if resp.status_code != 200:
            print(f"  skip page {n}: {resp.status_code}")
            continue

        soup = BeautifulSoup(resp.text, "html.parser")
        for card in soup.select("article.product_pod"):
            rows.append({
                "title": card.select_one("h3 a")["title"],
                "price": card.select_one(".price_color").text,
                "rating": RATING_MAP.get(card.select_one(".star-rating")["class"][1], 0),
                "link": card.select_one("h3 a")["href"],
            })
        time.sleep(1.0)

    # encoding="utf-8-sig" → Windows 엑셀에서도 한글 안 깨짐
    with OUT.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["title", "price", "rating", "link"])
        writer.writeheader()
        writer.writerows(rows)

    print(f"저장 완료: {OUT.resolve()}  ({len(rows)}행)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
