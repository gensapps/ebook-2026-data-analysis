# ch10/streamlit_hello.py — 첫 Streamlit 앱 (본문 4.1)
"""실행: `streamlit run ch10/streamlit_hello.py`

books.csv 가 없으면 샘플 데이터로 자동 대체됩니다.
"""

from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd
import streamlit as st


DEFAULT_CSV = Path(__file__).resolve().parent.parent / "ch04" / "output" / "books.csv"


@st.cache_data
def load_data() -> pd.DataFrame:
    csv = DEFAULT_CSV
    if csv.exists():
        df = pd.read_csv(csv, encoding="utf-8-sig")
        if "price" in df.columns:
            # "Â£51.77" → 숫자·점만 남기기 (Â는 UTF-8 인코딩 아티팩트)
            df["price_num"] = df["price"].str.replace(r"[^\d.]", "", regex=True).astype(float)
        return df
    # 샘플
    rng = np.random.default_rng(0)
    n = 200
    return pd.DataFrame({
        "title": [f"샘플 상품 {i}" for i in range(n)],
        "price": [f"£{x:.2f}" for x in rng.uniform(5, 60, n)],
        "price_num": rng.uniform(5, 60, n),
        "rating": rng.integers(1, 6, n),
    })


def main() -> None:
    st.title("📊 내 첫 대시보드")

    df = load_data()
    st.write(f"총 {len(df):,}권")
    st.dataframe(df.head(20))


if __name__ == "__main__":
    main()
