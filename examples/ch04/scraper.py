# ch04/scraper.py — 연습장 사이트 전체 수집기 (본문 8)
"""실행: `python ch04/scraper.py`

books.toscrape.com 의 1~50페이지를 모두 훑어 1000권 정보를 `books.csv`에 저장합니다.
- robots.txt 확인
- User-Agent 설정
- crawl-delay 준수 (최소 1초)
- utf-8-sig 로 저장 (엑셀 한글 호환)

완료 메시지가 뜨면 Ch.6/9/10 에서 이 파일을 재사용합니다.
"""

from __future__ import annotations

import argparse
import csv
import time
from pathlib import Path
from urllib.robotparser import RobotFileParser

import requests
from bs4 import BeautifulSoup

ROOT = "https://books.toscrape.com/"
BASE = ROOT + "catalogue/page-{n}.html"
HEADERS = {"User-Agent": "Mozilla/5.0 (data-book study; contact: hyunlove@gmail.com)"}
RATING_MAP = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}


def parse_card(card) -> dict:
    return {
        "title": card.select_one("h3 a")["title"],
        "price": card.select_one(".price_color").text,
        "rating": RATING_MAP.get(card.select_one(".star-rating")["class"][1], 0),
        "link": ROOT + "catalogue/" + card.select_one("h3 a")["href"],
    }


def scrape(max_pages: int, out_path: Path) -> int:
    # 1) robots.txt 확인
    rp = RobotFileParser()
    rp.set_url(ROOT + "robots.txt")
    try:
        rp.read()
    except Exception as e:  # noqa: BLE001
        print(f"[!] robots.txt 읽기 실패: {e} — 기본 1초 대기로 진행")
        delay = 1.0
    else:
        delay = rp.crawl_delay("*") or 1.0
    print(f"robots.txt 권고 지연: {delay}초")

    # 2) 수집 루프
    rows: list[dict] = []
    for n in range(1, max_pages + 1):
        url = BASE.format(n=n)
        if not rp.can_fetch("*", url):
            print(f"  [skip] robots.txt 차단: {url}")
            continue

        try:
            resp = requests.get(url, headers=HEADERS, timeout=10)
        except requests.RequestException as e:
            print(f"  [skip] 네트워크 오류: {e}")
            time.sleep(delay)
            continue

        if resp.status_code != 200:
            print(f"  [skip] HTTP {resp.status_code}: {url}")
            time.sleep(delay)
            continue

        soup = BeautifulSoup(resp.text, "html.parser")
        cards = soup.select("article.product_pod")
        if not cards:
            print(f"  [end] 카드 없음 → 종료 (page {n})")
            break

        for card in cards:
            try:
                rows.append(parse_card(card))
            except (KeyError, TypeError) as e:
                print(f"    [warn] 카드 파싱 실패: {e}")

        if n % 10 == 0 or n <= 3:
            print(f"  page {n:2d} 누적 {len(rows)}권")
        time.sleep(delay)

    # 3) 저장
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with out_path.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["title", "price", "rating", "link"])
        writer.writeheader()
        writer.writerows(rows)

    print(f"\n완료: {len(rows)}권 → {out_path.resolve()}")
    return 0


DEFAULT_OUT = Path(__file__).parent / "output" / "books.csv"


def main() -> int:
    parser = argparse.ArgumentParser(description="books.toscrape.com 스크래퍼")
    parser.add_argument("--pages", type=int, default=50, help="수집 페이지 수 (기본 50 = 1000권)")
    parser.add_argument("--out", type=str, default=str(DEFAULT_OUT), help="출력 CSV 경로 (기본: ch04/output/books.csv)")
    args = parser.parse_args()

    return scrape(max_pages=args.pages, out_path=Path(args.out))


if __name__ == "__main__":
    raise SystemExit(main())
