# ch04/step02_parse.py — BeautifulSoup 첫 파싱 (본문 4.1)
"""실행: `python ch04/step02_parse.py`"""

from __future__ import annotations

import requests
from bs4 import BeautifulSoup

URL = "https://books.toscrape.com/"
HEADERS = {"User-Agent": "Mozilla/5.0 (data-book study)"}


def main() -> int:
    resp = requests.get(URL, headers=HEADERS, timeout=10)
    resp.raise_for_status()

    soup = BeautifulSoup(resp.text, "html.parser")

    first = soup.select_one("article.product_pod")
    if first is None:
        print("[!] article.product_pod 를 찾지 못했습니다. 선택자를 확인하세요.")
        return 1

    print("첫 책 카드의 일부 HTML:")
    print(first.prettify()[:400])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
