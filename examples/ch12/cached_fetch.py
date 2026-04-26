# ch12/cached_fetch.py — 로컬 캐시된 OHLCV 로더 (본문 2.4)
"""실행: `python ch12/cached_fetch.py --code 005930 --start 20260101 --end 20260424`

같은 범위를 두 번째 이후로 호출하면 디스크 캐시를 재사용합니다.
"""

from __future__ import annotations

import argparse
from pathlib import Path

import pandas as pd


CACHE = Path("data/stock")


def load_ohlcv(code: str, start: str, end: str) -> pd.DataFrame:
    from pykrx import stock  # import 지연

    CACHE.mkdir(parents=True, exist_ok=True)
    fname = CACHE / f"{code}_{start}_{end}.csv"
    if fname.exists():
        print(f"  (cache) {fname}")
        return pd.read_csv(fname, parse_dates=["date"], index_col="date")

    df = stock.get_market_ohlcv(start, end, code)
    df = df.rename(columns={
        "시가": "open", "고가": "high", "저가": "low",
        "종가": "close", "거래량": "volume",
    })
    df.index.name = "date"
    df.to_csv(fname, encoding="utf-8-sig")
    print(f"  (fetched → cached) {fname}")
    return df


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--code", default="005930")
    parser.add_argument("--start", default="20260101")
    parser.add_argument("--end", default="20260424")
    args = parser.parse_args()

    try:
        df = load_ohlcv(args.code, args.start, args.end)
    except Exception as e:  # noqa: BLE001
        print(f"[!] 실패: {e}")
        return 1
    print(df.head())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
