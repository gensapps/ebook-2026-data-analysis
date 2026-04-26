# ch11/sentiment_dashboard/app.py — 미니 감성 모니터 (본문 7)
"""실행:
    cd ch11/sentiment_dashboard
    streamlit run app.py

사전에 `analyzed_reviews.csv` 파일이 있어야 합니다.
(ch11/sentiment_trend.py 실행 시 생성됨)

없으면 내장 샘플 데이터로 대체합니다.
"""

from __future__ import annotations

import json
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st


@st.cache_data
def load_analyzed(path: str = "analyzed_reviews.csv") -> pd.DataFrame:
    # 탐색 경로: 현재 디렉토리 → 부모 디렉토리 → examples 루트
    candidates = [Path(path), Path("..") / path, Path("../..") / path]
    for p in candidates:
        if p.exists():
            df = pd.read_csv(p, encoding="utf-8-sig")
            df["date"] = pd.to_datetime(df["date"])
            return df

    # 데모 샘플
    import random
    rng = random.Random(0)
    n = 60
    dates = pd.date_range("2026-01-01", periods=100).tolist()
    samples = []
    for i in range(n):
        s = rng.choice(["positive", "negative", "neutral"])
        samples.append({
            "id": i + 1,
            "product": rng.choice(["무선 이어폰 A", "무선 이어폰 B", "블루투스 스피커"]),
            "date": rng.choice(dates),
            "text": f"샘플 리뷰 {i+1}",
            "sentiment": s,
            "score": rng.uniform(-1, 1),
            "aspects": json.dumps({"delivery": s, "quality": s,
                                   "price": "not_mentioned", "service": "not_mentioned"}),
            "praise": json.dumps([]),
            "complaint": json.dumps([]),
        })
    return pd.DataFrame(samples)


def main() -> None:
    st.set_page_config(page_title="감성 모니터", layout="wide")
    st.title("🫶 리뷰 감성 모니터")

    df = load_analyzed()

    with st.sidebar:
        products = ["전체"] + sorted(df["product"].unique().tolist())
        p = st.selectbox("제품", products)
        d1, d2 = st.date_input(
            "기간",
            value=(df["date"].min().date(), df["date"].max().date()),
        )

    view = df[(df["date"] >= pd.Timestamp(d1)) & (df["date"] <= pd.Timestamp(d2))]
    if p != "전체":
        view = view[view["product"] == p]

    if view.empty:
        st.warning("조건에 맞는 데이터가 없습니다.")
        return

    c1, c2, c3 = st.columns(3)
    pos_pct = (view["sentiment"] == "positive").mean() * 100
    neg_pct = (view["sentiment"] == "negative").mean() * 100
    c1.metric("리뷰 수", f"{len(view):,}")
    c2.metric("긍정 비율", f"{pos_pct:.1f}%")
    c3.metric("부정 비율", f"{neg_pct:.1f}%")

    view = view.copy()
    view["ym"] = view["date"].dt.to_period("M").astype(str)
    trend = view.groupby(["ym", "sentiment"]).size().unstack(fill_value=0)
    trend_pct = trend.div(trend.sum(axis=1), axis=0) * 100
    long = trend_pct.reset_index().melt(id_vars="ym", var_name="sentiment", value_name="pct")

    st.plotly_chart(
        px.area(
            long, x="ym", y="pct", color="sentiment",
            color_discrete_map={"positive": "#00b894", "negative": "#e17055", "neutral": "#b2bec3"},
            title="월별 감성 비율",
        ),
        use_container_width=True,
    )

    st.dataframe(view.sort_values("date", ascending=False).head(50))


if __name__ == "__main__":
    main()
