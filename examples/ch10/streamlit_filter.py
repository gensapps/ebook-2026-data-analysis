# ch10/streamlit_filter.py — 사이드바 필터 + KPI + 차트 (본문 4.3)
"""실행: `streamlit run ch10/streamlit_filter.py`"""

from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd
import plotly.express as px
import streamlit as st


DEFAULT_CSV = Path(__file__).resolve().parent.parent / "ch04" / "output" / "books.csv"


@st.cache_data
def load_data() -> pd.DataFrame:
    csv = DEFAULT_CSV
    if csv.exists():
        df = pd.read_csv(csv, encoding="utf-8-sig")
        # "Â£51.77" → 숫자·점만 남기기 (Â는 UTF-8 인코딩 아티팩트)
        df["price_num"] = df["price"].str.replace(r"[^\d.]", "", regex=True).astype(float)
        df["rating"] = df["rating"].astype(int)
        return df
    # 샘플
    rng = np.random.default_rng(0)
    n = 300
    return pd.DataFrame({
        "title": [f"샘플 상품 {i}" for i in range(n)],
        "price_num": rng.uniform(5, 60, n),
        "rating": rng.integers(1, 6, n),
    })


def main() -> None:
    st.set_page_config(page_title="책 가격 탐색기", layout="wide")
    st.title("📚 책 가격 탐색기")

    df = load_data()

    with st.sidebar:
        st.header("🔎 필터")
        rating = st.slider("최소 평점", 1, 5, 3)
        price_max = st.number_input("최대 가격 (£)", value=60.0)

    view = df[(df["rating"] >= rating) & (df["price_num"] <= price_max)]

    if view.empty:
        st.warning("조건에 맞는 데이터가 없습니다. 필터를 완화해 보세요.")
        st.stop()

    c1, c2, c3 = st.columns(3)
    c1.metric("책 수", f"{len(view):,}")
    c2.metric("평균 가격", f"£{view['price_num'].mean():.2f}")
    c3.metric("평균 평점", f"{view['rating'].mean():.2f}")

    fig = px.histogram(view, x="price_num", nbins=30, title="가격 분포",
                       color_discrete_sequence=["#00b894"])
    st.plotly_chart(fig, use_container_width=True)

    st.dataframe(view.sort_values("price_num"))


if __name__ == "__main__":
    main()
