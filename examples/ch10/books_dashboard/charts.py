# ch10/books_dashboard/charts.py — 차트 함수 모음 (본문 6.3)
"""Plotly 차트를 만드는 순수 함수들. app.py에서 import."""

from __future__ import annotations

import pandas as pd
import plotly.express as px


PALETTE = {
    "teal": "#00b894",
    "purple": "#6c5ce7",
    "yellow": "#fdcb6e",
    "red": "#e17055",
}


def price_hist(df: pd.DataFrame):
    return px.histogram(
        df, x="price_num", nbins=30,
        title="가격 분포",
        color_discrete_sequence=[PALETTE["teal"]],
    )


def rating_bar(df: pd.DataFrame):
    cnt = df["rating"].value_counts().sort_index().reset_index()
    cnt.columns = ["rating", "count"]
    return px.bar(
        cnt, x="rating", y="count",
        title="평점 분포",
        color_discrete_sequence=[PALETTE["purple"]],
    )


def scatter_price_rating(df: pd.DataFrame):
    # trendline="ols" 는 statsmodels 필요
    try:
        import statsmodels  # noqa: F401
        trendline = "ols"
    except ImportError:
        trendline = None

    return px.scatter(
        df, x="price_num", y="rating",
        hover_data=["title"],
        trendline=trendline,
        title="가격 vs 평점",
    )
