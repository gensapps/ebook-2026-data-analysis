# ch13/price_compare/charts.py — Plotly 차트 함수 (본문 4)
"""시각화 함수 모음."""

from __future__ import annotations

import pandas as pd
import plotly.express as px

from config import PALETTE


def price_hist(df: pd.DataFrame):
    return px.histogram(
        df, x="price_low", nbins=30,
        title="가격 분포",
        color_discrete_sequence=[PALETTE[0]],
    )


def mall_avg_bar(summary: pd.DataFrame, top_n: int = 10):
    if summary.empty:
        return px.bar(title="몰별 평균가 (데이터 없음)")
    view = summary.head(top_n).reset_index()
    fig = px.bar(
        view.sort_values("avg"), x="avg", y="mall",
        orientation="h", title=f"몰별 평균가 TOP {top_n}",
        color_discrete_sequence=[PALETTE[1]],
    )
    fig.update_layout(yaxis_title="", xaxis_title="평균가(원)")
    return fig


def brand_treemap(df: pd.DataFrame, top_n: int = 15):
    if df.empty or "brand" not in df.columns:
        return px.treemap(title="브랜드 비중 (데이터 없음)")
    cnt = df["brand"].value_counts().head(top_n).reset_index()
    cnt.columns = ["brand", "count"]
    return px.treemap(
        cnt, path=["brand"], values="count",
        title=f"브랜드 비중 TOP {top_n}",
        color="count", color_continuous_scale="Teal",
    )


def keyword_box(df: pd.DataFrame):
    if df.empty or "keyword" not in df.columns:
        return px.box(title="키워드별 가격 (데이터 없음)")
    return px.box(
        df, x="keyword", y="price_low",
        title="키워드별 가격 분포",
        color_discrete_sequence=[PALETTE[2]],
    )
