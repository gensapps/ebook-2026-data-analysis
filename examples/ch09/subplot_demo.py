# ch09/subplot_demo.py — 2×2 서브플롯 (본문 7)
"""실행: `python ch09/subplot_demo.py`  →  subplot_demo.png"""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from common.fontconf import setup_korean_font  # noqa: E402


def make_sample(n: int = 500) -> pd.DataFrame:
    rng = np.random.default_rng(42)
    return pd.DataFrame({
        "price": rng.normal(25, 8, n).clip(5, 60),
        "rating": rng.integers(1, 6, n),
        "category": rng.choice(["오디오", "입력", "영상", "주변기기", "기타"], n),
    })


def main() -> int:
    setup_korean_font()
    import matplotlib.pyplot as plt

    df = make_sample()

    fig, axes = plt.subplots(2, 2, figsize=(12, 8))

    # 1) 가격 히스토그램
    axes[0, 0].hist(df["price"], bins=30, color="#00b894", edgecolor="white")
    axes[0, 0].set_title("가격 분포")
    axes[0, 0].set_xlabel("가격")

    # 2) 평점별 가격 박스플롯
    groups = [df.query("rating == @r")["price"] for r in [1, 2, 3, 4, 5]]
    axes[0, 1].boxplot(groups, tick_labels=["1점", "2점", "3점", "4점", "5점"])
    axes[0, 1].set_title("평점별 가격")

    # 3) 산점도
    axes[1, 0].scatter(df["price"], df["rating"], alpha=0.3, color="#6c5ce7")
    axes[1, 0].set_title("가격 vs 평점")
    axes[1, 0].set_xlabel("가격")
    axes[1, 0].set_ylabel("평점")

    # 4) 카테고리별 상위
    cat_counts = df["category"].value_counts().head(5)
    axes[1, 1].bar(cat_counts.index, cat_counts.values, color="#fdcb6e")
    axes[1, 1].set_title("TOP5 카테고리")

    plt.suptitle("데이터 한눈에 보기", fontsize=14)
    plt.tight_layout()

    out_dir = Path(__file__).parent / "output"
    out_dir.mkdir(exist_ok=True)
    out = out_dir / "subplot_demo.png"
    fig.savefig(out, dpi=150, bbox_inches="tight")
    print(f"saved: {out.resolve()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
