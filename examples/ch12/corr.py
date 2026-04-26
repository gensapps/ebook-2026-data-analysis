# ch12/corr.py — 여러 종목 수익률 상관 히트맵 (본문 6)
"""실행: `python ch12/corr.py`"""

from __future__ import annotations

import argparse
from pathlib import Path

import pandas as pd


TICKERS = {
    "삼성전자": "005930",
    "SK하이닉스": "000660",
    "NAVER": "035420",
    "카카오": "035720",
    "현대차": "005380",
    "LG화학": "051910",
}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--start", default="20260101")
    parser.add_argument("--end", default="20260424")
    parser.add_argument("--out", default="corr.html")
    args = parser.parse_args()

    try:
        import plotly.express as px
        from pykrx import stock
    except ImportError as e:
        print(f"[!] 필수 패키지 누락: {e}")
        return 1

    closes = {}
    for name, code in TICKERS.items():
        try:
            d = stock.get_market_ohlcv(args.start, args.end, code)
            if d is None or d.empty:
                print(f"  [skip] {name}: 빈 결과")
                continue
            closes[name] = d["종가"]
        except Exception as e:  # noqa: BLE001
            print(f"  [skip] {name}: {e}")

    if len(closes) < 2:
        print("[!] 종목이 2개 미만이라 상관을 계산할 수 없습니다.")
        return 1

    df = pd.DataFrame(closes)
    rets = df.pct_change().dropna()
    corr = rets.corr().round(2)

    print("=== 수익률 상관행렬 ===")
    print(corr)

    fig = px.imshow(
        corr, text_auto=".2f",
        color_continuous_scale="RdBu_r",
        zmin=-1, zmax=1, aspect="auto",
        title=f"수익률 상관관계 ({args.start}~{args.end})",
    )
    fig.write_html(args.out)
    print(f"\nsaved: {Path(args.out).resolve()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
