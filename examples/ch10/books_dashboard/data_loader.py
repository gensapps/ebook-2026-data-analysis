# ch10/books_dashboard/data_loader.py — 캐시된 데이터 로드 (본문 6.2)
"""books.csv가 없으면 샘플 데이터로 자동 대체하여 앱 실행을 보장."""

from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd
import streamlit as st


DEFAULT_CSV = Path(__file__).resolve().parent.parent.parent / "ch04" / "output" / "books.csv"


@st.cache_data
def load_books(path: str | None = None) -> pd.DataFrame:
    csv = Path(path) if path else DEFAULT_CSV
    if csv.exists():
        df = pd.read_csv(csv, encoding="utf-8-sig")
        # "Â£51.77" → 숫자·점만 남기기 (Â는 UTF-8 인코딩 아티팩트)
        df["price_num"] = df["price"].str.replace(r"[^\d.]", "", regex=True).astype(float)
        df["rating"] = df["rating"].astype(int)
        return df

    # 샘플
    rng = np.random.default_rng(42)
    n = 300
    return pd.DataFrame({
        "title": [f"샘플 상품 {i+1}" for i in range(n)],
        "price": [f"£{x:.2f}" for x in rng.uniform(5, 60, n)],
        "price_num": rng.uniform(5, 60, n),
        "rating": rng.integers(1, 6, n),
        "link": ["https://example.com/" for _ in range(n)],
    })
