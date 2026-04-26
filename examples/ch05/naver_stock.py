# ch05/naver_stock.py — 네이버 증권 일별시세 (본문 3.3~3.4)
"""삼성전자(005930) 최근 30일 시세를 `samsung_30days.csv`로 저장.

실행: `python ch05/naver_stock.py --code 005930 --pages 3`

주의: 학습 목적의 소량 수집 (3페이지 ≒ 30일).
상업 용도라면 네이버 증권 공식 API 또는 `pykrx`(Ch.12)를 쓰세요.
"""

from __future__ import annotations

import argparse
import time
from pathlib import Path

import pandas as pd
import requests
from bs4 import BeautifulSoup

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/122.0.0.0 Safari/537.36"
    ),
}


def fetch_page(code: str, page: int) -> pd.DataFrame:
    """네이버 증권 일별시세 한 페이지(10일) 수집."""
    url = f"https://finance.naver.com/item/sise_day.naver?code={code}&page={page}"
    headers = dict(HEADERS)
    headers["Referer"] = f"https://finance.naver.com/item/main.naver?code={code}"

    resp = requests.get(url, headers=headers, timeout=10)
    resp.raise_for_status()
    resp.encoding = "euc-kr"  # 네이버 증권은 EUC-KR

    soup = BeautifulSoup(resp.text, "html.parser")
    tbl = soup.select_one("table.type2")
    if tbl is None:
        raise RuntimeError("시세 테이블(table.type2) 을 찾지 못했습니다.")

    # pandas 가 한 줄로 파싱
    df = pd.read_html(str(tbl))[0].dropna()
    df.columns = ["date", "close", "diff", "open", "high", "low", "volume"]
    return df


def main() -> int:
    parser = argparse.ArgumentParser(description="네이버 증권 일별시세 수집")
    parser.add_argument("--code", default="005930", help="종목 코드 (기본 005930 삼성전자)")
    parser.add_argument("--pages", type=int, default=3, help="페이지 수 (1페이지≒10일)")
    parser.add_argument("--delay", type=float, default=2.0, help="페이지 간 대기(초, 최소 2)")
    parser.add_argument("--out", default="samsung_30days.csv")
    args = parser.parse_args()

    if args.delay < 2.0:
        print("[!] 대기 시간은 2초 이상을 권장합니다.")

    frames: list[pd.DataFrame] = []
    for p in range(1, args.pages + 1):
        print(f"  page {p}...")
        try:
            frames.append(fetch_page(args.code, p))
        except Exception as e:  # noqa: BLE001
            print(f"  [skip] page {p}: {e}")
            continue
        time.sleep(max(args.delay, 2.0))

    if not frames:
        print("[!] 수집 결과가 비어 있습니다. 네트워크·종목 코드·사이트 구조를 확인하세요.")
        return 1

    df = pd.concat(frames, ignore_index=True)
    out = Path(args.out)
    df.to_csv(out, index=False, encoding="utf-8-sig")
    print(f"저장 완료: {out.resolve()}  ({len(df)}행)")
    print(df.head())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
