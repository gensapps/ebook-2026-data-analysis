# ch04/step03_one_card.py — 카드 1개에서 4개 값 추출 (본문 4.2)
"""실행: `python ch04/step03_one_card.py`"""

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
    card = soup.select_one("article.product_pod")
    if card is None:
        print("[!] 책 카드를 찾지 못했습니다.")
        return 1

    title = card.select_one("h3 a")["title"]
    price = card.select_one(".price_color").text
    stars = card.select_one(".star-rating")["class"]  # ['star-rating', 'Three']
    link = card.select_one("h3 a")["href"]

    print(f"title  : {title}")
    print(f"price  : {price}")
    print(f"stars  : {stars}  →  {RATING_MAP.get(stars[1], 0)}")
    print(f"link   : {link}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
