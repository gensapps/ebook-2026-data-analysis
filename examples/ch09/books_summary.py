# ch09/books_summary.py — books.csv 4패널 요약 (본문 10)
"""실행: `python ch09/books_summary.py --csv books.csv`  →  books_summary.png

Ch.4 의 `scraper.py` 결과를 재사용합니다.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from common.fontconf import setup_korean_font  # noqa: E402


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--csv", default="books.csv")
    parser.add_argument("--out", default="books_summary.png")
    args = parser.parse_args()

    csv_path = Path(args.csv)
    if not csv_path.exists():
        print(f"[!] {csv_path} 가 없습니다. 먼저 `python ch04/scraper.py` 실행.")
        return 1

    setup_korean_font()

    import matplotlib.pyplot as plt
    import seaborn as sns

    sns.set_theme(style="whitegrid")

    df = pd.read_csv(csv_path, encoding="utf-8-sig")
    # "Â£51.77" → 숫자·점만 남기기 (Â는 UTF-8 인코딩 아티팩트)
    df["price_num"] = df["price"].str.replace(r"[^\d.]", "", regex=True).astype(float)

    fig, axes = plt.subplots(2, 2, figsize=(13, 9))

    # 1) 평점 분포
    df["rating"].value_counts().sort_index().plot(
        kind="bar", ax=axes[0, 0], color="#00b894",
    )
    axes[0, 0].set_title("평점 분포")
    axes[0, 0].set_xlabel("평점")

    # 2) 가격 히스토그램
    axes[0, 1].hist(df["price_num"], bins=30, color="#6c5ce7", edgecolor="white")
    axes[0, 1].set_title("가격 분포")
    axes[0, 1].set_xlabel("가격 (£)")

    # 3) 평점별 가격 박스플롯
    sns.boxplot(data=df, x="rating", y="price_num", hue="rating",
                palette="Set2", ax=axes[1, 0], legend=False)
    axes[1, 0].set_title("평점별 가격")
    axes[1, 0].set_xlabel("평점")

    # 4) 가격 vs 평점 회귀선
    sns.regplot(data=df, x="price_num", y="rating",
                scatter_kws={"alpha": 0.3}, ax=axes[1, 1], color="#e17055")
    axes[1, 1].set_title("가격 vs 평점")

    plt.suptitle("books.toscrape.com · 1000권 데이터 요약", fontsize=15)
    plt.tight_layout()

    out = Path(args.out)
    fig.savefig(out, dpi=180, bbox_inches="tight")
    print(f"saved: {out.resolve()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
