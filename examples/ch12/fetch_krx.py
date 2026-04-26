# ch12/fetch_krx.py — pykrx 로 한국 주식 OHLCV (본문 2.2)
"""실행: `python ch12/fetch_krx.py --code 005930 --start 20260101 --end 20260424`"""

from __future__ import annotations

import argparse
import sys


def main() -> int:
    parser = argparse.ArgumentParser(description="pykrx OHLCV")
    parser.add_argument("--code", default="005930", help="종목 코드 (기본 005930 삼성전자)")
    parser.add_argument("--start", default="20260101")
    parser.add_argument("--end", default="20260424")
    parser.add_argument("--out", default=None, help="CSV 저장 경로")
    args = parser.parse_args()

    try:
        from pykrx import stock
    except ImportError:
        print("[!] pykrx 미설치. `pip install pykrx`")
        return 1

    try:
        df = stock.get_market_ohlcv(args.start, args.end, args.code)
    except Exception as e:  # noqa: BLE001
        print(f"[!] 수집 실패: {e}")
        print("    기간 포맷은 YYYYMMDD 8자리여야 합니다.")
        return 1

    if df is None or df.empty:
        print("[!] 결과가 비었습니다. 종목/기간을 확인하세요.")
        return 1

    df = df.rename(columns={
        "시가": "open", "고가": "high", "저가": "low",
        "종가": "close", "거래량": "volume",
    })
    df.index.name = "date"

    print(df.head())
    print(f"\n총 {len(df)}일")

    if args.out:
        df.to_csv(args.out, encoding="utf-8-sig")
        print(f"저장: {args.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
