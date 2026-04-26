# ch04/step04_all_cards.py — 한 페이지 20권 모두 추출 (본문 4.3)
"""실행: `python ch04/step04_all_cards.py`"""

from __future__ import annotations

import requests
from bs4 import BeautifulSoup

URL = "https://books.toscrape.com/"
HEADERS = {"User-Agent": "Mozilla/5.0 (data-book study)"}

RATING_MAP = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}


def main() -> int:
    resp = requests.get(URL, headers=HEADERS, timeout=10)
    resp.raise_for_status()

    soup = BeautifulSoup(resp.text, "html.parser")
    cards = soup.select("article.product_pod")
    print(f"카드 수: {len(cards)}")

    rows = []
    for card in cards:
        rows.append({
            "title": card.select_one("h3 a")["title"],
            "price": card.select_one(".price_color").text,
            "rating": RATING_MAP.get(card.select_one(".star-rating")["class"][1], 0),
            "link": card.select_one("h3 a")["href"],
        })

    print("앞 3권:")
    for r in rows[:3]:
        print(f"  {r}")

    print(f"\n총 {len(rows)}권 수집")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
