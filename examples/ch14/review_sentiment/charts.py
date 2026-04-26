# ch14/review_sentiment/charts.py — Plotly 차트 함수 (본문 4)
"""분석된 DataFrame 을 받아 Plotly Figure 를 반환하는 함수들."""

from __future__ import annotations

import json
from collections import Counter

import pandas as pd
import plotly.express as px

from config import SENT_COLOR


def _parse_list(val) -> list:
    if isinstance(val, list):
        return val
    if not val:
        return []
    try:
        return json.loads(val)
    except (json.JSONDecodeError, TypeError):
        return []


def _parse_aspects(val) -> dict:
    if isinstance(val, dict):
        return val
    if not val:
        return {}
    try:
        return json.loads(val)
    except (json.JSONDecodeError, TypeError):
        return {}


def sentiment_pie(df: pd.DataFrame):
    if df.empty:
        return px.pie(title="감성 분포 (데이터 없음)")
    cnt = df["sentiment"].value_counts().reset_index()
    cnt.columns = ["sentiment", "count"]
    return px.pie(
        cnt, names="sentiment", values="count", title="감성 분포",
        color="sentiment", color_discrete_map=SENT_COLOR,
    )


def sentiment_trend(df: pd.DataFrame):
    if df.empty:
        return px.area(title="월별 감성 비율 (데이터 없음)")
    d = df.copy()
    d["date"] = pd.to_datetime(d["date"])
    d["ym"] = d["date"].dt.to_period("M").astype(str)
    pivot = d.groupby(["ym", "sentiment"]).size().unstack(fill_value=0)
    if pivot.empty:
        return px.area(title="월별 감성 비율 (데이터 없음)")
    pct = pivot.div(pivot.sum(axis=1), axis=0) * 100
    long = pct.reset_index().melt(id_vars="ym", var_name="sentiment", value_name="pct")
    return px.area(
        long, x="ym", y="pct", color="sentiment",
        color_discrete_map=SENT_COLOR,
        title="월별 감성 비율 추이",
    )


def aspect_bar(df: pd.DataFrame):
    if df.empty:
        return px.bar(title="측면별 감성 (데이터 없음)")
    rows = []
    for asp in ["delivery", "quality", "price", "service"]:
        values = df["aspects"].apply(lambda a, asp=asp: _parse_aspects(a).get(asp))
        counts = values.value_counts()
        for k, v in counts.items():
            if k in (None, "not_mentioned"):
                continue
            rows.append({"aspect": asp, "sentiment": k, "count": int(v)})
    if not rows:
        return px.bar(title="측면별 감성 (모두 not_mentioned)")
    a = pd.DataFrame(rows)
    return px.bar(
        a, x="aspect", y="count", color="sentiment",
        barmode="group", color_discrete_map=SENT_COLOR,
        title="측면별 감성",
    )


def keyword_bars(df: pd.DataFrame):
    """(칭찬 TOP10 fig, 불만 TOP10 fig) 를 반환."""
    pos_c, neg_c = Counter(), Counter()
    for _, row in df.iterrows():
        for k in _parse_list(row.get("praise")):
            pos_c[k] += 1
        for k in _parse_list(row.get("complaint")):
            neg_c[k] += 1

    def _bar(counter: Counter, color: str, title: str):
        if not counter:
            return px.bar(title=f"{title} (데이터 없음)")
        d = pd.DataFrame(counter.most_common(10), columns=["keyword", "count"])
        return px.bar(
            d.sort_values("count"), x="count", y="keyword",
            orientation="h", title=title,
            color_discrete_sequence=[color],
        )

    return _bar(pos_c, "#00b894", "칭찬 키워드 TOP10"), \
           _bar(neg_c, "#e17055", "불만 키워드 TOP10")
