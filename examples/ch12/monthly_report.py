# ch12/monthly_report.py — 종목별 월간 리포트 HTML (본문 7)
"""실행: `python ch12/monthly_report.py --code 005930 --name 삼성전자 --start 20260301 --end 20260424`"""

from __future__ import annotations

import argparse
from pathlib import Path

import pandas as pd


def analyze(code: str, name: str, start: str, end: str):
    from plotly.subplots import make_subplots
    import plotly.graph_objects as go
    from pykrx import stock

    df = stock.get_market_ohlcv(start, end, code).rename(columns={
        "시가": "open", "고가": "high", "저가": "low",
        "종가": "close", "거래량": "volume",
    })
    df["ma5"] = df["close"].rolling(5).mean()
    df["ma20"] = df["close"].rolling(20).mean()
    df["ret_1d"] = df["close"].pct_change()
    df["cum_ret"] = (1 + df["ret_1d"]).cumprod() - 1

    summary = {
        "종목": name,
        "기간": f"{start} ~ {end}",
        "누적수익률": f"{df['cum_ret'].iloc[-1]*100:.2f}%" if len(df) else "N/A",
        "변동성(일)": f"{df['ret_1d'].std()*100:.2f}%" if len(df) else "N/A",
        "최대일간상승": f"{df['ret_1d'].max()*100:.2f}%" if len(df) else "N/A",
        "최대일간하락": f"{df['ret_1d'].min()*100:.2f}%" if len(df) else "N/A",
    }

    fig = make_subplots(
        rows=2, cols=1, shared_xaxes=True,
        row_heights=[0.7, 0.3], vertical_spacing=0.03,
    )
    fig.add_trace(go.Candlestick(
        x=df.index, open=df["open"], high=df["high"],
        low=df["low"], close=df["close"],
        increasing_line_color="#00b894",
        decreasing_line_color="#e17055",
        name=name,
    ), row=1, col=1)
    fig.add_trace(go.Scatter(x=df.index, y=df["ma5"], name="MA5",
                             line=dict(color="#74b9ff", width=1)), row=1, col=1)
    fig.add_trace(go.Scatter(x=df.index, y=df["ma20"], name="MA20",
                             line=dict(color="#6c5ce7", width=1.5)), row=1, col=1)
    fig.add_trace(go.Bar(x=df.index, y=df["volume"], name="거래량",
                         marker_color="#b2bec3"), row=2, col=1)
    fig.update_layout(title=f"{name} · 월간 리포트",
                      xaxis_rangeslider_visible=False, height=700)

    return summary, fig


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--code", default="005930")
    parser.add_argument("--name", default="삼성전자")
    parser.add_argument("--start", default="20260301")
    parser.add_argument("--end", default="20260424")
    parser.add_argument("--out", default=None,
                        help="기본: <name>_report.html")
    args = parser.parse_args()

    try:
        summary, fig = analyze(args.code, args.name, args.start, args.end)
    except Exception as e:  # noqa: BLE001
        print(f"[!] 분석 실패: {e}")
        return 1

    print("=== 요약 ===")
    for k, v in summary.items():
        print(f"  {k}: {v}")

    out = Path(args.out or f"{args.name}_report.html")
    fig.write_html(out)
    print(f"\nsaved: {out.resolve()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
