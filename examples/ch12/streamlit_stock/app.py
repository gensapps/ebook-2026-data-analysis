# ch12/streamlit_stock/app.py — 인터랙티브 종목 리포트
"""실행:
    cd ch12/streamlit_stock
    streamlit run app.py

종목 코드와 기간을 선택하면 캔들 + MA + 거래량 + 요약 지표를 볼 수 있습니다.
"""

from __future__ import annotations

from datetime import date

import pandas as pd
import plotly.graph_objects as go
import streamlit as st
from plotly.subplots import make_subplots


TICKERS = {
    "삼성전자": "005930",
    "SK하이닉스": "000660",
    "NAVER": "035420",
    "카카오": "035720",
    "현대차": "005380",
    "LG화학": "051910",
}


@st.cache_data
def fetch(code: str, start: str, end: str) -> pd.DataFrame:
    try:
        from pykrx import stock
    except ImportError:
        raise RuntimeError("pykrx 가 설치되지 않았습니다. `pip install pykrx`")
    df = stock.get_market_ohlcv(start, end, code)
    if df is None or df.empty:
        return pd.DataFrame()
    df = df.rename(columns={"시가": "open", "고가": "high", "저가": "low",
                            "종가": "close", "거래량": "volume"})
    return df


def main() -> None:
    st.set_page_config(page_title="주식 리포트", layout="wide")
    st.title("📈 종목 리포트")

    with st.sidebar:
        name = st.selectbox("종목", list(TICKERS.keys()))
        start = st.date_input("시작일", value=date(2026, 1, 1))
        end = st.date_input("종료일", value=date(2026, 4, 24))
        st.caption("pykrx 데이터 (한국 증시)")

    code = TICKERS[name]
    start_str = start.strftime("%Y%m%d")
    end_str = end.strftime("%Y%m%d")

    try:
        df = fetch(code, start_str, end_str)
    except Exception as e:  # noqa: BLE001
        st.error(f"데이터 수집 실패: {e}")
        return

    if df.empty:
        st.warning("데이터가 비어 있습니다. 기간을 확인하세요.")
        return

    df["ma5"] = df["close"].rolling(5).mean()
    df["ma20"] = df["close"].rolling(20).mean()
    df["ret_1d"] = df["close"].pct_change()
    df["cum_ret"] = (1 + df["ret_1d"]).cumprod() - 1

    # KPI
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("영업일 수", f"{len(df)}")
    c2.metric("누적수익률", f"{df['cum_ret'].iloc[-1]*100:.2f}%")
    c3.metric("최대 상승일", f"{df['ret_1d'].max()*100:.2f}%")
    c4.metric("최대 하락일", f"{df['ret_1d'].min()*100:.2f}%")

    fig = make_subplots(rows=2, cols=1, shared_xaxes=True,
                        row_heights=[0.7, 0.3], vertical_spacing=0.03)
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
    fig.update_layout(xaxis_rangeslider_visible=False, height=700,
                      title=f"{name} · {start_str} ~ {end_str}")

    st.plotly_chart(fig, use_container_width=True)

    with st.expander("원본 데이터"):
        st.dataframe(df.tail(30), use_container_width=True)


if __name__ == "__main__":
    main()
