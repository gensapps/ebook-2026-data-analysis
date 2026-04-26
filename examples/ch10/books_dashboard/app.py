# ch10/books_dashboard/app.py — 완성형 4탭 대시보드 (본문 6.4)
"""실행:
    cd ch10/books_dashboard
    streamlit run app.py
"""

from __future__ import annotations

import streamlit as st

from charts import price_hist, rating_bar, scatter_price_rating
from data_loader import load_books


def main() -> None:
    st.set_page_config(page_title="책 데이터 탐색기", layout="wide")

    df = load_books()

    # 사이드바 필터
    with st.sidebar:
        st.header("🔎 필터")
        r_min, r_max = st.slider("평점 범위", 1, 5, (1, 5))
        p_min = float(df["price_num"].min())
        p_max = float(df["price_num"].max())
        price_range = st.slider(
            "가격 범위 (£)", p_min, p_max, (p_min, p_max),
        )
        st.caption(f"데이터: {len(df):,}건")

    view = df[
        df["rating"].between(r_min, r_max) &
        df["price_num"].between(*price_range)
    ]

    st.title("📚 책 데이터 탐색기")

    if view.empty:
        st.warning("조건에 맞는 데이터가 없습니다. 필터를 완화해 보세요.")
        return

    # KPI
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("책 수", f"{len(view):,}")
    c2.metric("평균 가격", f"£{view['price_num'].mean():.2f}")
    c3.metric("평균 평점", f"{view['rating'].mean():.2f}")
    c4.metric("최고가", f"£{view['price_num'].max():.2f}")

    # 탭
    t1, t2, t3 = st.tabs(["📊 분포", "🔗 관계", "📄 원본"])

    with t1:
        left, right = st.columns(2)
        left.plotly_chart(price_hist(view), use_container_width=True)
        right.plotly_chart(rating_bar(view), use_container_width=True)

    with t2:
        st.plotly_chart(scatter_price_rating(view), use_container_width=True)

    with t3:
        st.dataframe(
            view.sort_values("price_num", ascending=False),
            use_container_width=True,
        )
        st.download_button(
            "📥 CSV 다운로드",
            view.to_csv(index=False).encode("utf-8-sig"),
            file_name="books_filtered.csv",
            mime="text/csv",
        )


if __name__ == "__main__":
    main()
