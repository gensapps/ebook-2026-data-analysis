# ch08/weather.py — 기상청 단기예보 (본문 6.3)
"""실행: `python ch08/weather.py --nx 60 --ny 127`  # 서울시청 격자

필요한 키: `PUBLIC_DATA_KEY_DECODED`
기상청 base_time 발표본: 02, 05, 08, 11, 14, 17, 20, 23 시.
"""

from __future__ import annotations

import argparse
import os
import sys
from datetime import datetime, timedelta
from pathlib import Path

import pandas as pd
import requests

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from common.env import load_env  # noqa: E402


URL = "http://apis.data.go.kr/1360000/VilageFcstInfoService_2.0/getVilageFcst"

# 기상청 단기예보 발표 시각
BASE_TIMES = ["0200", "0500", "0800", "1100", "1400", "1700", "2000", "2300"]


def pick_base() -> tuple[str, str]:
    """현재 시각 기준 가장 가까운(직전) 발표 시각 반환."""
    now = datetime.now()
    # 발표 후 10분 뒤부터 조회 가능 — 안전하게 1시간 전을 기준
    target = now - timedelta(hours=1)
    candidate_times = [int(t[:2]) for t in BASE_TIMES]
    chosen_hour = max([h for h in candidate_times if h <= target.hour], default=23)
    if chosen_hour > target.hour:
        target -= timedelta(days=1)
    base_date = target.strftime("%Y%m%d")
    base_time = f"{chosen_hour:02d}00"
    return base_date, base_time


def main() -> int:
    parser = argparse.ArgumentParser(description="기상청 단기예보")
    parser.add_argument("--nx", type=int, default=60, help="격자 X (서울시청 60)")
    parser.add_argument("--ny", type=int, default=127, help="격자 Y (서울시청 127)")
    parser.add_argument("--out", default=None)
    args = parser.parse_args()

    load_env()
    key = os.getenv("PUBLIC_DATA_KEY_DECODED", "").strip()
    if not key:
        print("[!] PUBLIC_DATA_KEY_DECODED 가 없습니다.")
        return 1

    base_date, base_time = pick_base()
    params = {
        "serviceKey": key,
        "pageNo": 1, "numOfRows": 1000,
        "dataType": "JSON",
        "base_date": base_date, "base_time": base_time,
        "nx": args.nx, "ny": args.ny,
    }
    print(f"조회 발표 시각: {base_date} {base_time}")

    try:
        resp = requests.get(URL, params=params, timeout=10)
        resp.raise_for_status()
        data = resp.json()
    except Exception as e:  # noqa: BLE001
        print(f"[!] API 호출 실패: {e}")
        return 1

    try:
        items = data["response"]["body"]["items"]["item"]
    except (KeyError, TypeError):
        print("[!] 응답 구조 이상 또는 데이터 없음. 응답 앞부분:")
        print(str(data)[:500])
        return 1

    df = pd.DataFrame(items)
    # TMP(기온), POP(강수확률), SKY(하늘상태) 만 발췌
    df_pick = df[df["category"].isin(["TMP", "POP", "SKY"])].copy()
    pivot = df_pick.pivot_table(
        index=["fcstDate", "fcstTime"],
        columns="category",
        values="fcstValue",
        aggfunc="first",
    ).reset_index()
    print(pivot.head(12))

    if args.out:
        out = Path(args.out)
        pivot.to_csv(out, index=False, encoding="utf-8-sig")
        print(f"\n저장: {out.resolve()}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
