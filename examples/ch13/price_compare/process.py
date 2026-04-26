# ch13/price_compare/process.py — 정제·집계 (본문 3)
"""수집한 원본 DataFrame을 분석용으로 정제."""

from __future__ import annotations

import pandas as pd


def clean(df: pd.DataFrame) -> pd.DataFrame:
    if df.empty:
        return df
    out = df.copy()

    # 1) 숫자 변환
    out["price_low"] = pd.to_numeric(out["lprice"], errors="coerce")
    out["price_high"] = pd.to_numeric(out.get("hprice"), errors="coerce").fillna(out["price_low"])

    # 2) HTML 태그 제거
    out["title_clean"] = out["title"].str.replace(r"<.*?>", "", regex=True)

    # 3) 중복 제거 (productId 신뢰)
    if "productId" in out.columns:
        out = out.drop_duplicates(subset=["productId"]).reset_index(drop=True)

    # 4) 판매몰 표준화
    out["mall"] = out["mallName"].fillna("(미상)").astype(str).str.strip()

    # 5) 결측치
    for c in ["brand", "maker", "category1", "category2"]:
        if c in out.columns:
            out[c] = out[c].fillna("(미상)").replace("", "(미상)")

    # 6) 유효 가격만
    out = out[out["price_low"] > 0].reset_index(drop=True)

    cols = ["title_clean", "price_low", "price_high", "mall", "brand", "maker",
            "category1", "category2", "keyword", "link", "image", "productId"]
    return out[[c for c in cols if c in out.columns]]


def summarize_by_mall(df: pd.DataFrame) -> pd.DataFrame:
    if df.empty:
        return pd.DataFrame()
    return (
        df.groupby("mall")
        .agg(items=("price_low", "size"),
             avg=("price_low", "mean"),
             median=("price_low", "median"),
             min=("price_low", "min"),
             max=("price_low", "max"))
        .sort_values("items", ascending=False)
        .round(0)
    )


def top_cheapest(df: pd.DataFrame, n: int = 10) -> pd.DataFrame:
    if df.empty:
        return df
    cols = [c for c in ["title_clean", "mall", "price_low", "link"] if c in df.columns]
    return df.sort_values("price_low").head(n)[cols]
