# ch12/rsi.py — RSI(14) 계산 + 가격 보조 차트 (본문 4.3)
"""실행: `python ch12/rsi.py --code 005930`  →  rsi.html"""

from __future__ import annotations

import argparse
from pathlib import Path

import pandas as pd


def rsi(close: pd.Series, period: int = 14) -> pd.Series:
    delta = close.diff()
    up = delta.clip(lower=0).rolling(period).mean()
    down = (-delta.clip(upper=0)).rolling(period).mean()
    rs = up / down
    return 100 - (100 / (1 + rs))


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--code", default="005930")
    parser.add_argument("--start", default="20260101")
    parser.add_argument("--end", default="20260424")
    parser.add_argument("--period", type=int, default=14)
    parser.add_argument("--out", default="rsi.html")
    args = parser.parse_args()

    try:
        import plotly.graph_objects as go
        from plotly.subplots import make_subplots
        from pykrx import stock
    except ImportError as e:
        print(f"[!] 필수 패키지 누락: {e}")
        return 1

    try:
        df = stock.get_market_ohlcv(args.start, args.end, args.code)
    except Exception as e:  # noqa: BLE001
        print(f"[!] 수집 실패: {e}")
        return 1

    if df is None or df.empty:
        print("[!] 빈 결과")
        return 1

    df = df.rename(columns={"시가": "open", "고가": "high", "저가": "low",
                            "종가": "close", "거래량": "volume"})
    df["ma20"] = df["close"].rolling(20).mean()
    df[f"rsi{args.period}"] = rsi(df["close"], args.period)

    fig = make_subplots(rows=2, cols=1, shared_xaxes=True,
                        row_heights=[0.7, 0.3], vertical_spacing=0.05)
    fig.add_trace(go.Scatter(x=df.index, y=df["close"], name="Close",
                             line=dict(color="#636e72")), row=1, col=1)
    fig.add_trace(go.Scatter(x=df.index, y=df["ma20"], name="MA20",
                             line=dict(color="#00b894")), row=1, col=1)
    fig.add_trace(go.Scatter(x=df.index, y=df[f"rsi{args.period}"],
                             name=f"RSI{args.period}",
                             line=dict(color="#6c5ce7")), row=2, col=1)
    fig.add_hline(y=70, line_dash="dot", row=2, col=1)
    fig.add_hline(y=30, line_dash="dot", row=2, col=1)
    fig.update_layout(title=f"{args.code} · 가격 + RSI({args.period})",
                      height=700, xaxis_rangeslider_visible=False)

    fig.write_html(args.out)
    print(f"saved: {Path(args.out).resolve()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
