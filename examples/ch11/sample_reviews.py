# ch11/sample_reviews.py — 샘플 리뷰 DataFrame 생성 (본문 1.3)
"""실행: `python ch11/sample_reviews.py` → `sample_reviews.csv` 생성"""

from __future__ import annotations

import random
from datetime import datetime, timedelta
from pathlib import Path

import pandas as pd


SEEDS = [
    "배송도 빠르고 음질도 가격 대비 좋아요. 다만 케이스가 싼티남.",
    "노이즈 캔슬링이 기대만큼 안 되네요. 환불 신청함.",
    "가성비 갑! 주변 소리 잘 차단되고 착용감도 편함.",
    "디자인은 예쁜데 배터리가 너무 빨리 닳아요.",
    "고객센터가 친절했고 문제 해결이 빨랐습니다.",
    "블루투스 연결이 자꾸 끊겨요 ;;",
    "포장 꼼꼼하고 만족스러운 구매였습니다.",
    "버튼 반응이 살짝 뻑뻑하네요. 익숙해지면 괜찮아요.",
    "음질 대비 가격이 저렴합니다. 추천이요~",
    "사이즈가 생각보다 작아요. 귀가 큰 분은 다른 제품을 보세요.",
]
PRODUCTS = ["무선 이어폰 A", "무선 이어폰 B", "블루투스 스피커"]


def make_sample(n: int = 120, seed: int = 42) -> pd.DataFrame:
    rng = random.Random(seed)
    base = datetime(2026, 1, 1)
    rows = []
    for i in range(n):
        rows.append({
            "id": i + 1,
            "product": rng.choice(PRODUCTS),
            "date": (base + timedelta(days=rng.randint(0, 100),
                                      hours=rng.randint(0, 23))).strftime("%Y-%m-%d"),
            "text": rng.choice(SEEDS),
        })
    return pd.DataFrame(rows)


def main() -> int:
    df = make_sample()
    out_dir = Path(__file__).parent / "output"
    out_dir.mkdir(exist_ok=True)
    out = out_dir / "sample_reviews.csv"
    df.to_csv(out, index=False, encoding="utf-8-sig")
    print(f"샘플 {len(df)}건 저장: {out.resolve()}")
    print(df.head())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
