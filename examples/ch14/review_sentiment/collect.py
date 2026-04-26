# ch14/review_sentiment/collect.py — 샘플 리뷰 생성기 (본문 2.2)
"""실행: `python collect.py`

`data/reviews_raw.csv` 에 샘플 1200건을 생성합니다.
자사 DB 가 있다면 `fetch_from_db()` 를 참고해 실제 데이터로 대체하세요.
"""

from __future__ import annotations

import argparse
from datetime import datetime, timedelta
from random import Random

import pandas as pd

from config import RAW_CSV


SEEDS = [
    "배송이 진짜 빠르네요",
    "가격 대비 괜찮습니다",
    "노이즈 캔슬링이 기대 이하",
    "포장 꼼꼼하고 만족",
    "케이스가 싼티 나요",
    "음질은 가격대 최고",
    "버튼 반응이 아쉽네요",
    "디자인 예쁘고 가벼워요",
    "배터리가 너무 빨리 닳아요",
    "고객센터가 친절했어요",
    "블루투스 연결이 자주 끊깁니다",
    "착용감 편하고 귀에 잘 맞아요",
    "가성비 갑. 다음에도 이 브랜드 살래요",
    "환불 신청했는데 처리 빨라서 만족",
    "소리가 생각보다 작아요. 볼륨 최대로 해야 함",
]
PRODUCTS = ["무선 이어폰 A", "무선 이어폰 B", "블루투스 스피커"]


def make_sample(n: int = 1200, seed: int = 42) -> pd.DataFrame:
    rng = Random(seed)
    base = datetime(2026, 1, 1)
    rows = []
    for i in range(n):
        first = rng.choice(SEEDS)
        second = rng.choice(SEEDS) if rng.random() < 0.5 else ""
        text = first + "." + ((" " + second + ".") if second else "")
        rows.append({
            "id": i + 1,
            "product": rng.choice(PRODUCTS),
            "date": (base + timedelta(
                days=rng.randint(0, 100),
                hours=rng.randint(0, 23),
            )).isoformat(timespec="seconds"),
            "text": text.strip(),
        })
    return pd.DataFrame(rows)


def fetch_from_db() -> pd.DataFrame:
    """실데이터가 있다면 이 함수를 여러분 DB에 맞게 수정.

    예: SQLAlchemy 로 reviews 테이블에서 SELECT.
    """
    raise NotImplementedError(
        "자사 DB 연결 예시입니다. 실제 구현은 환경에 맞게 추가하세요."
    )


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--n", type=int, default=1200)
    parser.add_argument("--seed", type=int, default=42)
    args = parser.parse_args()

    RAW_CSV.parent.mkdir(parents=True, exist_ok=True)
    df = make_sample(n=args.n, seed=args.seed)
    df.to_csv(RAW_CSV, index=False, encoding="utf-8-sig")
    print(f"샘플 {len(df)}건 저장: {RAW_CSV.resolve()}")
    print(df.head())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
