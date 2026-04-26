# ch12/candles.py — 캔들스틱 + 거래량 2단 (본문 5.2, 5.3)
"""실행: `python ch12/candles.py --code 005930`  →  candles.html"""

from __future__ import annotations

import argparse
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--code", default="005930")
    parser.add_argument("--start", default="20260101")
    parser.add_argument("--end", default="20260424")
    parser.add_argument("--out", default="candles.html")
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

    fig = make_subplots(rows=2, cols=1, shared_xaxes=True,
                        row_heights=[0.75, 0.25], vertical_spacing=0.03)

    fig.add_trace(go.Candlestick(
        x=df.index, open=df["open"], high=df["high"],
        low=df["low"], close=df["close"],
        increasing_line_color="#00b894",
        decreasing_line_color="#e17055",
        name="일봉",
    ), row=1, col=1)

    fig.add_trace(go.Bar(x=df.index, y=df["volume"],
                         marker_color="#74b9ff", name="거래량"), row=2, col=1)

    fig.update_layout(title=f"{args.code} · 일봉 + 거래량",
                      xaxis_rangeslider_visible=False, height=700)

    fig.write_html(args.out)
    print(f"saved: {Path(args.out).resolve()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
