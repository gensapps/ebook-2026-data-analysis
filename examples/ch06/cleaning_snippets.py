# ch06/cleaning_snippets.py — 결측치·중복·타입 변환 (본문 5, 6)
"""실행: `python ch06/cleaning_snippets.py`"""

from __future__ import annotations

import numpy as np
import pandas as pd


def main() -> int:
    df = pd.DataFrame({
        "title":   ["이어폰A", "이어폰B", None, "마우스A", "이어폰A"],
        "price_str": ["12,800원", "29,900원", None, "8,900원", "12,800원"],
        "category":[None, "오디오", "입력", "입력", None],
        "review":  [120, np.nan, 30, np.nan, 120],
    })

    print("=== 원본 ===")
    print(df)

    print("\n=== 결측치 현황 ===")
    print(df.isna().sum())

    # 결측치 처리 4가지 전략
    cleaned = df.copy()
    cleaned = cleaned.dropna(subset=["title"])               # 핵심 컬럼 없으면 행 삭제
    cleaned["category"] = cleaned["category"].fillna("기타")  # 카테고리 기본값
    cleaned["review"] = cleaned["review"].fillna(0)          # 리뷰 0건

    print("\n=== 결측치 처리 후 ===")
    print(cleaned)

    # 중복 제거
    dedup = cleaned.drop_duplicates(subset=["title"])
    print("\n=== 중복 제거 후 (title 기준) ===")
    print(dedup)

    # 타입 변환: "12,800원" → 12800
    dedup = dedup.copy()
    dedup["price"] = (
        dedup["price_str"]
        .fillna("0")
        .str.replace(",", "", regex=False)
        .str.replace("원", "", regex=False)
        .astype(int)
    )
    print("\n=== 숫자 변환 후 ===")
    print(dedup[["title", "price", "category", "review"]])
    print("\ndtypes:")
    print(dedup.dtypes)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
