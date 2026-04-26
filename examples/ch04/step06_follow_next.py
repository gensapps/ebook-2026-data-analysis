# ch04/step06_follow_next.py — "다음 페이지" 링크 추적 (본문 5.5)
"""실행: `python ch04/step06_follow_next.py`
50페이지를 모두 돌며 1000권을 수집합니다. 약 60초.
"""

from __future__ import annotations

import time

import requests
from bs4 import BeautifulSoup

BASE_ROOT = "https://books.toscrape.com/catalogue/"
HEADERS = {"User-Agent": "Mozilla/5.0 (data-book study)"}


def main() -> int:
    url = BASE_ROOT + "page-1.html"
    all_rows = []
    page = 0

    while url:
        page += 1
        try:
            resp = requests.get(url, headers=HEADERS, timeout=10)
        except requests.RequestException as e:
            print(f"[!] page {page}: 네트워크 오류 {e}")
            break

        if resp.status_code != 200:
            print(f"[!] page {page}: 상태 {resp.status_code}, 중단")
            break

        soup = BeautifulSoup(resp.text, "html.parser")
        for card in soup.select("article.product_pod"):
            all_rows.append({
                "title": card.select_one("h3 a")["title"],
                "price": card.select_one(".price_color").text,
            })

        next_a = soup.select_one("li.next a")
        url = (BASE_ROOT + next_a["href"]) if next_a else None
        print(f"  page {page:2d} 누적 {len(all_rows)}권, next={'있음' if url else '없음'}")

        time.sleep(1.0)

    print(f"\n총 {len(all_rows)}권")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
