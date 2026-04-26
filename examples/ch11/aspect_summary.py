# ch11/aspect_summary.py — 측면별 감성 분포 집계 (본문 3.2)
"""실행: `python ch11/aspect_summary.py`

`analyzed_reviews.csv` 를 읽고 aspects 컬럼을 파싱해 측면별 분포를 출력합니다.
없으면 샘플 분석 결과를 합성해서 시연합니다.
"""

from __future__ import annotations

import json
from pathlib import Path

import pandas as pd


def aspect_dist(df: pd.DataFrame, aspect: str) -> pd.Series:
    return (
        df["aspects"]
        .apply(lambda a: json.loads(a).get(aspect, "not_mentioned")
               if isinstance(a, str) else a.get(aspect, "not_mentioned"))
        .value_counts()
    )


def make_demo() -> pd.DataFrame:
    rows = []
    samples = [
        {"delivery": "positive", "quality": "positive", "price": "positive", "service": "not_mentioned"},
        {"delivery": "positive", "quality": "negative", "price": "not_mentioned", "service": "positive"},
        {"delivery": "not_mentioned", "quality": "negative", "price": "negative", "service": "not_mentioned"},
        {"delivery": "positive", "quality": "neutral", "price": "positive", "service": "not_mentioned"},
        {"delivery": "negative", "quality": "positive", "price": "not_mentioned", "service": "negative"},
    ] * 10
    for i, a in enumerate(samples):
        rows.append({"id": i, "aspects": json.dumps(a, ensure_ascii=False)})
    return pd.DataFrame(rows)


def main() -> int:
    csv = Path("analyzed_reviews.csv")
    if csv.exists():
        df = pd.read_csv(csv, encoding="utf-8-sig")
        print(f"분석 결과 {len(df)}건 로드")
    else:
        print("analyzed_reviews.csv 가 없어 샘플 데이터로 시연합니다.")
        df = make_demo()

    for asp in ["delivery", "quality", "price", "service"]:
        print(f"\n=== {asp} ===")
        print(aspect_dist(df, asp))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
