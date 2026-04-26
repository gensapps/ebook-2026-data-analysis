# ch11/plot_aspects.py — 측면별 감성 바 차트 (본문 3.3)
"""실행: `python ch11/plot_aspects.py --out aspects.html`"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import pandas as pd
import plotly.express as px


def load(csv: Path) -> pd.DataFrame:
    if csv.exists():
        return pd.read_csv(csv, encoding="utf-8-sig")
    # 데모 데이터
    rows = []
    samples = [
        {"delivery": "positive", "quality": "positive", "price": "positive", "service": "not_mentioned"},
        {"delivery": "positive", "quality": "negative", "price": "not_mentioned", "service": "positive"},
        {"delivery": "not_mentioned", "quality": "negative", "price": "negative", "service": "not_mentioned"},
    ] * 20
    for i, a in enumerate(samples):
        rows.append({"id": i, "aspects": json.dumps(a, ensure_ascii=False)})
    return pd.DataFrame(rows)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--csv", default="analyzed_reviews.csv")
    parser.add_argument("--out", default=None)
    args = parser.parse_args()

    df = load(Path(args.csv))
    rows = []
    for asp in ["delivery", "quality", "price", "service"]:
        counts = df["aspects"].apply(
            lambda a: json.loads(a).get(asp)
            if isinstance(a, str) else a.get(asp)
        ).value_counts()
        for k, v in counts.items():
            if k == "not_mentioned":
                continue
            rows.append({"aspect": asp, "sentiment": k, "count": int(v)})

    a = pd.DataFrame(rows)
    fig = px.bar(
        a, x="aspect", y="count", color="sentiment",
        barmode="group", title="측면별 감성 분포",
        color_discrete_map={"positive": "#00b894", "negative": "#e17055", "neutral": "#b2bec3"},
    )
    if args.out:
        fig.write_html(args.out)
        print(f"saved: {Path(args.out).resolve()}")
    else:
        fig.show()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
