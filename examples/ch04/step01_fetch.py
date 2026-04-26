# ch04/step01_fetch.py — requests로 HTML 받아오기 (본문 3.1)
"""실행: `python ch04/step01_fetch.py`"""

from __future__ import annotations

import requests

URL = "https://books.toscrape.com/"
HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/122.0.0.0 Safari/537.36"
    )
}


def main() -> int:
    try:
        resp = requests.get(URL, headers=HEADERS, timeout=10)
    except requests.RequestException as e:
        print(f"[!] 네트워크 오류: {e}")
        return 1

    print(f"status_code : {resp.status_code}")
    print(f"encoding    : {resp.encoding}")
    print(f"final_url   : {resp.url}")
    print("-" * 50)
    print("HTML 미리보기 (앞 300자):")
    print(resp.text[:300])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
