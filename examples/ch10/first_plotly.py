# ch10/first_plotly.py — 첫 Plotly 산점도 (본문 2.1)
"""실행: `python ch10/first_plotly.py --csv books.csv`

books.csv 가 없으면 샘플 데이터로 대신 시연합니다.
결과는 기본적으로 브라우저에 뜨고, `--out` 옵션을 주면 HTML 파일로 저장.
"""

from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import pandas as pd


def load_or_sample(csv: Path) -> pd.DataFrame:
    if csv.exists():
        df = pd.read_csv(csv, encoding="utf-8-sig")
        # "Â£51.77" → 숫자·점만 남기기 (Â는 UTF-8 인코딩 아티팩트)
        df["price_num"] = df["price"].str.replace(r"[^\d.]", "", regex=True).astype(float)
        return df
    # 샘플
    rng = np.random.default_rng(0)
    n = 300
    return pd.DataFrame({
        "title": [f"샘플 상품 {i}" for i in range(n)],
        "price_num": rng.uniform(5, 60, n),
        "rating": rng.integers(1, 6, n),
    })


DEFAULT_CSV = Path(__file__).resolve().parent.parent / "ch04" / "output" / "books.csv"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--csv", default=str(DEFAULT_CSV), help="입력 CSV (기본: ch04/output/books.csv)")
    parser.add_argument("--out", default=None, help="HTML로 저장할 경로 (옵션)")
    args = parser.parse_args()

    try:
        import plotly.express as px
    except ImportError:
        print("[!] plotly 미설치. `pip install plotly`")
        return 1

    df = load_or_sample(Path(args.csv))

    fig = px.scatter(
        df, x="price_num", y="rating",
        hover_data=["title"],
        color="rating",
        title="가격 × 평점 (호버하면 상품명)",
        color_continuous_scale="Tealgrn",
    )
    if args.out:
        fig.write_html(args.out)
        print(f"HTML 저장: {Path(args.out).resolve()}")
    else:
        fig.show()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
