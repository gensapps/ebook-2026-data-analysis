# ch11/sentiment_trend.py — 분석 후 월별 감성 비율 영역 차트 (본문 6)
"""실행: `python ch11/sentiment_trend.py`

1) 샘플 리뷰 생성 (없으면)
2) 각 리뷰에 LLM 감성 분석 적용
3) analyzed_reviews.csv 로 저장
4) 월별 감성 비율 Plotly 영역 차트 → sentiment_trend.html
"""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from common.env import load_env  # noqa: E402

from llm_sentiment import sentiment_of  # noqa: E402
from sample_reviews import make_sample  # noqa: E402


CSV_ANALYZED = Path("analyzed_reviews.csv")


def analyze_all(df: pd.DataFrame, client) -> pd.DataFrame:
    out_rows: list[dict] = []
    from tqdm import tqdm

    for _, row in tqdm(df.iterrows(), total=len(df), desc="LLM 분석"):
        try:
            res = sentiment_of(row["text"], client)
        except Exception as e:  # noqa: BLE001
            print(f"\n  [skip id={row['id']}] {e}")
            continue
        out_rows.append({
            "id": row["id"],
            "product": row["product"],
            "date": row["date"],
            "text": row["text"],
            "sentiment": res.get("sentiment"),
            "score": res.get("score"),
            "aspects": json.dumps(res.get("aspects", {}), ensure_ascii=False),
            "praise": json.dumps(res.get("praise", []), ensure_ascii=False),
            "complaint": json.dumps(res.get("complaint", []), ensure_ascii=False),
        })
    return pd.DataFrame(out_rows)


def plot_trend(df: pd.DataFrame, out: str = "sentiment_trend.html") -> None:
    import plotly.express as px

    d = df.copy()
    d["date"] = pd.to_datetime(d["date"])
    d["ym"] = d["date"].dt.to_period("M").astype(str)

    pivot = d.groupby(["ym", "sentiment"]).size().unstack(fill_value=0)
    pct = pivot.div(pivot.sum(axis=1), axis=0) * 100
    long = pct.reset_index().melt(id_vars="ym", var_name="sentiment", value_name="pct")

    fig = px.area(
        long, x="ym", y="pct", color="sentiment",
        title="월별 감성 비율 추이",
        color_discrete_map={"positive": "#00b894", "negative": "#e17055", "neutral": "#b2bec3"},
    )
    fig.write_html(out)
    print(f"saved: {Path(out).resolve()}")


def main() -> int:
    load_env()
    key = os.getenv("OPENAI_API_KEY", "").strip()
    if not key:
        print("[!] OPENAI_API_KEY 가 없습니다.")
        return 1

    from openai import OpenAI

    client = OpenAI(api_key=key)

    if CSV_ANALYZED.exists():
        print(f"기존 분석 결과 재사용: {CSV_ANALYZED}")
        df = pd.read_csv(CSV_ANALYZED, encoding="utf-8-sig")
    else:
        raw = make_sample(n=60)
        print(f"샘플 {len(raw)}건 분석 시작...")
        df = analyze_all(raw, client)
        if df.empty:
            print("[!] 분석 결과가 비었습니다.")
            return 1
        df.to_csv(CSV_ANALYZED, index=False, encoding="utf-8-sig")
        print(f"저장: {CSV_ANALYZED.resolve()}")

    plot_trend(df)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
