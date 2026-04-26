# ch13/price_compare/app.py — Streamlit 진입점 (본문 5)
"""실행:
    cd ch13/price_compare
    streamlit run app.py
"""

from __future__ import annotations

from datetime import datetime

import streamlit as st

from charts import brand_treemap, keyword_box, mall_avg_bar, price_hist
from collect import fetch_many
from process import clean, summarize_by_mall, top_cheapest


@st.cache_data(show_spinner=False)
def run_pipeline(keywords: tuple[str, ...], each: int):
    raw = fetch_many(list(keywords), each=each)
    df = clean(raw)
    return df


def main() -> None:
    st.set_page_config(page_title="가격 비교 분석기", layout="wide")
    st.title("🛒 상품 가격 비교 분석기")

    # --- 사이드바 ---
    with st.sidebar:
        st.header("🔎 검색")
        keywords_raw = st.text_area(
            "키워드 (줄바꿈으로 여러 개)",
            value="무선 이어폰\n기계식 키보드\n블루투스 스피커",
            height=120,
        )
        each = st.slider("키워드당 수집 건수", 20, 200, 100, step=20)
        run = st.button("🚀 수집 시작", type="primary", use_container_width=True)

        st.divider()
        st.caption(f"🕒 {datetime.now():%Y-%m-%d %H:%M:%S}")
        st.caption("키가 없으면 샘플 데이터로 대체됩니다.")

    # --- 파이프라인 ---
    if run:
        keywords = tuple(k.strip() for k in keywords_raw.splitlines() if k.strip())
        if not keywords:
            st.warning("최소 한 개의 키워드를 입력하세요.")
            st.stop()
        with st.spinner("네이버 쇼핑에서 수집 중..."):
            df = run_pipeline(keywords, each)
        st.session_state["df"] = df
        st.success(f"✅ {len(df):,}건 수집·정제 완료")

    df = st.session_state.get("df")
    if df is None or df.empty:
        st.info("좌측에서 키워드를 입력하고 '수집 시작'을 눌러 주세요.")
        return

    # --- KPI ---
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("수집 건수", f"{len(df):,}")
    c2.metric("최저가", f"{int(df['price_low'].min()):,}원")
    c3.metric("평균가", f"{int(df['price_low'].mean()):,}원")
    c4.metric("판매몰 수", f"{df['mall'].nunique():,}")

    # --- 탭 ---
    t1, t2, t3, t4 = st.tabs(["📊 분포", "🏪 몰별", "🏷 브랜드", "📋 최저가 TOP"])

    with t1:
        left, right = st.columns(2)
        left.plotly_chart(price_hist(df), use_container_width=True)
        right.plotly_chart(keyword_box(df), use_container_width=True)

    with t2:
        sm = summarize_by_mall(df)
        st.plotly_chart(mall_avg_bar(sm, top_n=10), use_container_width=True)
        st.dataframe(sm)

    with t3:
        st.plotly_chart(brand_treemap(df), use_container_width=True)

    with t4:
        st.subheader("🔥 최저가 TOP 20")
        tc = top_cheapest(df, n=20)
        if not tc.empty and "price_low" in tc.columns:
            tc = tc.assign(price_low=lambda x: x["price_low"].map("{:,.0f}원".format))
        st.dataframe(tc)
        st.download_button(
            "📥 전체 데이터 CSV",
            df.to_csv(index=False).encode("utf-8-sig"),
            file_name=f"price_compare_{datetime.now():%Y%m%d_%H%M}.csv",
            mime="text/csv",
        )


if __name__ == "__main__":
    main()
