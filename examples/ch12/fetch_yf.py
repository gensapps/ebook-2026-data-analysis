# ch12/fetch_yf.py — yfinance 로 해외 주식 OHLCV (본문 2.3)
"""실행: `python ch12/fetch_yf.py --ticker AAPL --start 2026-01-01 --end 2026-04-24`"""

from __future__ import annotations

import argparse
import sys


def main() -> int:
    parser = argparse.ArgumentParser(description="yfinance OHLCV")
    parser.add_argument("--ticker", default="AAPL")
    parser.add_argument("--start", default="2026-01-01")
    parser.add_argument("--end", default="2026-04-24")
    parser.add_argument("--out", default=None)
    args = parser.parse_args()

    try:
        import yfinance as yf
    except ImportError:
        print("[!] yfinance 미설치. `pip install yfinance`")
        return 1

    try:
        df = yf.download(args.ticker, start=args.start, end=args.end, progress=False)
    except Exception as e:  # noqa: BLE001
        print(f"[!] 수집 실패: {e}")
        return 1

    if df is None or df.empty:
        print("[!] 결과가 비었습니다. 티커/기간을 확인하세요.")
        return 1

    if isinstance(df.columns, type(df.columns)) and hasattr(df.columns, "levels"):
        df.columns = df.columns.get_level_values(0)

    keep = [c for c in ["Open", "High", "Low", "Close", "Volume"] if c in df.columns]
    df = df[keep]
    df.columns = [c.lower() for c in df.columns]
    df.index.name = "date"

    print(df.tail())
    print(f"\n총 {len(df)}일")

    if args.out:
        df.to_csv(args.out, encoding="utf-8-sig")
        print(f"저장: {args.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
