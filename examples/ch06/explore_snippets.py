# ch06/explore_snippets.py — 7단계 탐색 루틴 + 선택 방식 (본문 3, 4)
"""실행: `python ch06/explore_snippets.py`

내장 샘플 DataFrame을 만들어 7단계 탐색과 loc/iloc/query 사용법을 시연합니다.
"""

from __future__ import annotations

import pandas as pd


def make_sample() -> pd.DataFrame:
    return pd.DataFrame({
        "name":   ["이어폰A", "이어폰B", "키보드A", "마우스A", "스피커A"],
        "price":  [12800, 29900, 59000, 8900, 49800],
        "qty":    [3, 1, 2, 5, 1],
        "rating": [4.5, 4.2, 4.8, 3.9, 4.6],
        "category": ["오디오", "오디오", "입력", "입력", "오디오"],
    })


def step_1_7_exploration(df: pd.DataFrame) -> None:
    print("1) shape       :", df.shape)
    print("2) head()      :")
    print(df.head())
    print("3) tail()      :")
    print(df.tail())
    print("4) info()      :")
    df.info()
    print("5) describe()  :")
    print(df.describe())
    print("6) dtypes      :")
    print(df.dtypes)
    print("7) isna().sum():")
    print(df.isna().sum())


def selection_demo(df: pd.DataFrame) -> None:
    print("\n[컬럼 선택]")
    print("df['name']:\n", df["name"])
    print("\ndf[['name','price']]:\n", df[["name", "price"]])

    print("\n[loc vs iloc]")
    print("df.loc[0, 'name'] :", df.loc[0, "name"])
    print("df.iloc[0, 0]     :", df.iloc[0, 0])
    print("df.loc[0:2]       :\n", df.loc[0:2])  # 양끝 포함
    print("df.iloc[0:2]      :\n", df.iloc[0:2])  # 끝 제외

    print("\n[불리언 필터]")
    good = df[df["rating"] >= 4.5]
    print("평점 4.5 이상:\n", good)

    print("\n[query]")
    q = df.query("rating >= 4.5 and price < 30000")
    print("4.5+ & 3만원 미만:\n", q)


def main() -> int:
    df = make_sample()
    step_1_7_exploration(df)
    selection_demo(df)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
