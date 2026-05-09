# ch06/analyze_books.py — books.csv 전체 탐색·정제·질문 답변 (본문 13)
"""실행: `python ch06/analyze_books.py --csv books.csv`

출력:
- 데이터 구조 요약
- 결측치 체크
- 가격 숫자 변환
- 평점 분포
- 평점 5점 책들의 평균 가격
- 평점별 가격 요약
- 가격 상위 10권
- 평점-가격 상관계수
"""

from __future__ import annotations

import argparse
from pathlib import Path

import pandas as pd


DEFAULT_CSV = Path(__file__).resolve().parent.parent / "ch04" / "output" / "books.csv"


def main() -> int:
    parser = argparse.ArgumentParser(description="books.csv 탐색·분석")
    parser.add_argument("--csv", default=str(DEFAULT_CSV), help="books.csv 경로 (기본: ch04/output/books.csv)")
    args = parser.parse_args()

    csv_path = Path(args.csv)
    if not csv_path.exists():
        print(f"[!] {csv_path} 가 없습니다. 먼저 `python ch04/scraper.py` 로 생성하세요.")
        return 1

    df = pd.read_csv(csv_path, encoding="utf-8-sig")
    print(f"=== 구조 ===")
    print(f"shape : {df.shape}")
    print(f"dtypes:\n{df.dtypes}\n")

    print("=== head ===")
    print(df.head())
    print()

    print("=== 결측치 ===")
    print(df.isna().sum())
    print()

    # 가격 숫자화 — 원본이 "Â£51.77" 형태 (UTF-8 인코딩 아티팩트)
    # "£"만 제거하면 "Â"가 남아 float 변환 실패 → 숫자·점 외 모든 문자 제거
    df["price_num"] = df["price"].str.replace(r"[^\d.]", "", regex=True).astype(float)

    print("=== 평점 분포 ===")
    print(df["rating"].value_counts().sort_index())
    print()

    print("=== 가격 분포 요약 ===")
    print(df["price_num"].describe().round(2))
    print()

    print("=== Q1. 평점 5점 책들의 평균 가격 ===")
    mean5 = df.query("rating == 5")["price_num"].mean()
    print(f"£{mean5:.2f}\n")

    print("=== Q2. 평점별 가격 요약 (count / mean / min / max) ===")
    by_rating = df.groupby("rating")["price_num"].agg(["count", "mean", "min", "max"]).round(2)
    print(by_rating)
    print()

    print("=== Q3. 가격 상위 10권 ===")
    top10 = df.nlargest(10, "price_num")[["title", "price", "rating"]]
    print(top10.to_string(index=False))
    print()

    print("=== Q4. 평점-가격 상관계수 ===")
    corr = df[["rating", "price_num"]].corr().round(3)
    print(corr)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
