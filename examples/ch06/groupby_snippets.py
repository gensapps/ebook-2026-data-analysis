# ch06/groupby_snippets.py — groupby·agg·pivot_table (본문 9)
"""실행: `python ch06/groupby_snippets.py`"""

from __future__ import annotations

import pandas as pd


def main() -> int:
    df = pd.DataFrame({
        "order_id": range(1, 11),
        "category": ["오디오", "입력", "오디오", "입력", "오디오",
                     "영상", "영상", "오디오", "입력", "영상"],
        "region":   ["서울", "서울", "부산", "서울", "부산",
                     "서울", "부산", "서울", "부산", "부산"],
        "price":    [12800, 29900, 49800, 8900, 59000,
                     129000, 199000, 39000, 15000, 89000],
        "qty":      [1, 2, 1, 3, 1, 1, 2, 1, 1, 1],
    })
    df["sales"] = df["price"] * df["qty"]
    print("=== 원본 ===")
    print(df)

    print("\n=== 카테고리별 평균 가격 ===")
    print(df.groupby("category")["price"].mean().round(0))

    print("\n=== 카테고리별 주문·평균가·최대가 ===")
    summary = df.groupby("category").agg(
        orders=("order_id", "count"),
        avg_price=("price", "mean"),
        max_price=("price", "max"),
    ).round(0).sort_values("orders", ascending=False)
    print(summary)

    print("\n=== 카테고리 x 지역 매출 피벗 ===")
    pivot = df.pivot_table(
        index="category", columns="region",
        values="sales", aggfunc="sum", fill_value=0,
    )
    print(pivot)

    print("\n=== 지역별 평균 주문금액 ===")
    print(df.groupby("region")["sales"].mean().round(0))

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
