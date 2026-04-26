# ch14/review_sentiment/app.py — Streamlit 메인 (본문 6)
"""실행:
    python collect.py                     # 1회 샘플 생성

    # OpenAI 사용 시
    python -c "from analyze import run_pipeline; run_pipeline()"

    # Claude 사용 시
    python -c "from analyze_claude import run_pipeline; run_pipeline()"

    streamlit run app.py
"""

from __future__ import annotations

import os
from pathlib import Path

import pandas as pd
import streamlit as st

from charts import aspect_bar, keyword_bars, sentiment_pie, sentiment_trend
from config import ANALYZED_CSV
from report import compute_stats  # 통계 계산은 공통

# API 키에 따라 리포트 생성 함수 자동 선택
if os.getenv("ANTHROPIC_API_KEY", "").strip():
    from report_claude import generate_report
else:
    from report import generate_report


@st.cache_data
def load_analyzed() -> pd.DataFrame:
    if not ANALYZED_CSV.exists():
        return pd.DataFrame()
    df = pd.read_csv(ANALYZED_CSV, encoding="utf-8-sig")
    df["date"] = pd.to_datetime(df["date"])
    return df


def main() -> None:
    st.set_page_config(page_title="리뷰 감성 대시보드", layout="wide")
    st.title("🫶 리뷰 감성 대시보드")

    df = load_analyzed()
    if df.empty:
        st.warning(
            f"분석 결과가 없습니다.\n\n"
            f"터미널에서 다음을 먼저 실행하세요:\n"
            f"```bash\n"
            f"python collect.py\n"
            f"python -c \"from analyze import run_pipeline; run_pipeline()\"\n"
            f"```"
        )
        return

    # --- 사이드바 ---
    with st.sidebar:
        st.header("🔎 필터")
        products_all = sorted(df["product"].unique())
        sel_products = st.multiselect("제품", products_all, default=products_all)
        d1 = st.date_input("시작", value=df["date"].min().date())
        d2 = st.date_input("종료", value=df["date"].max().date())

    view = df[
        df["product"].isin(sel_products)
        & (df["date"] >= pd.Timestamp(d1))
        & (df["date"] <= pd.Timestamp(d2))
    ]

    # --- KPI ---
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("리뷰 수", f"{len(view):,}")
    if len(view):
        c2.metric("긍정 비율", f"{(view['sentiment']=='positive').mean()*100:.1f}%")
        c3.metric("부정 비율", f"{(view['sentiment']=='negative').mean()*100:.1f}%")
        c4.metric("평균 점수", f"{view['score'].mean():.2f}")

    # --- 탭 ---
    t1, t2, t3, t4 = st.tabs(["📊 분포", "⏳ 트렌드", "🔑 키워드", "🧠 AI 리포트"])

    with t1:
        left, right = st.columns([1, 2])
        left.plotly_chart(sentiment_pie(view), use_container_width=True)
        right.plotly_chart(aspect_bar(view), use_container_width=True)

    with t2:
        st.plotly_chart(sentiment_trend(view), use_container_width=True)

    with t3:
        pos_fig, neg_fig = keyword_bars(view)
        left, right = st.columns(2)
        left.plotly_chart(pos_fig, use_container_width=True)
        right.plotly_chart(neg_fig, use_container_width=True)

    with t4:
        if st.button("📝 AI 리포트 생성", type="primary"):
            if view.empty:
                st.error("필터 결과가 비어 있어 리포트를 생성할 수 없습니다.")
            else:
                with st.spinner("작성 중..."):
                    stats = compute_stats(view, d1.isoformat(), d2.isoformat(), sel_products)
                    md = generate_report(stats)
                st.session_state["report_md"] = md

        md = st.session_state.get("report_md")
        if md:
            st.markdown(md)
            st.download_button(
                "📥 다운로드(.md)", md.encode("utf-8"),
                file_name=f"report_{d1}_{d2}.md", mime="text/markdown",
            )


if __name__ == "__main__":
    main()
