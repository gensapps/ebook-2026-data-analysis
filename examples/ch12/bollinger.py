# ch12/bollinger.py — 볼린저밴드 계산·시각화 (본문 4.1, 4.2)
"""실행: `python ch12/bollinger.py --code 005930`"""

from __future__ import annotations

import argparse
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--code", default="005930")
    parser.add_argument("--start", default="20260101")
    parser.add_argument("--end", default="20260424")
    parser.add_argument("--ma", type=int, default=20)
    parser.add_argument("--std", type=int, default=2)
    parser.add_argument("--out", default="bollinger.html")
    args = parser.parse_args()

    try:
        import plotly.graph_objects as go
        from pykrx import stock
    except ImportError as e:
        print(f"[!] 필수 패키지 누락: {e}")
        return 1

    try:
        df = stock.get_market_ohlcv(args.start, args.end, args.code)
    except Exception as e:  # noqa: BLE001
        print(f"[!] 데이터 수집 실패: {e}")
        return 1

    if df is None or df.empty:
        print("[!] 빈 결과")
        return 1

    df = df.rename(columns={"시가": "open", "고가": "high", "저가": "low",
                            "종가": "close", "거래량": "volume"})

    df["mid"] = df["close"].rolling(args.ma).mean()
    df["std"] = df["close"].rolling(args.ma).std()
    df["upper"] = df["mid"] + args.std * df["std"]
    df["lower"] = df["mid"] - args.std * df["std"]

    fig = go.Figure()
    fig.add_trace(go.Scatter(x=df.index, y=df["upper"], name="Upper",
                             line=dict(color="#6c5ce7", dash="dot")))
    fig.add_trace(go.Scatter(x=df.index, y=df["mid"], name=f"MA{args.ma}",
                             line=dict(color="#00b894")))
    fig.add_trace(go.Scatter(x=df.index, y=df["lower"], name="Lower",
                             line=dict(color="#6c5ce7", dash="dot"),
                             fill="tonexty",
                             fillcolor="rgba(108,92,231,0.08)"))
    fig.add_trace(go.Scatter(x=df.index, y=df["close"], name="Close",
                             line=dict(color="#636e72", width=1.5)))
    fig.update_layout(title=f"{args.code} · 볼린저밴드({args.ma},{args.std})",
                      xaxis_rangeslider_visible=False)

    fig.write_html(args.out)
    print(f"saved: {Path(args.out).resolve()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
