# ch08/kakao_places.py — 카카오 장소 검색 (본문 5.3)
"""실행: `python ch08/kakao_places.py --query 편의점 --x 127.0276 --y 37.4979 --radius 500`

필요한 키: `KAKAO_REST_API_KEY`
"""

from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path

import pandas as pd
import requests

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from common.env import load_env  # noqa: E402


URL = "https://dapi.kakao.com/v2/local/search/keyword.json"


def search_places(query: str, x: float, y: float, radius: int, headers: dict) -> pd.DataFrame:
    params = {
        "query": query, "x": x, "y": y,
        "radius": radius, "sort": "distance", "size": 15,
    }
    resp = requests.get(URL, headers=headers, params=params, timeout=10)
    resp.raise_for_status()
    return pd.DataFrame(resp.json()["documents"])


def main() -> int:
    parser = argparse.ArgumentParser(description="카카오 장소 검색")
    parser.add_argument("--query", default="편의점")
    parser.add_argument("--x", type=float, default=127.0276, help="경도 (기본 강남역)")
    parser.add_argument("--y", type=float, default=37.4979, help="위도")
    parser.add_argument("--radius", type=int, default=500, help="반경 m")
    args = parser.parse_args()

    load_env()
    key = os.getenv("KAKAO_REST_API_KEY", "").strip()
    if not key:
        print("[!] KAKAO_REST_API_KEY 가 없습니다.")
        print("    developers.kakao.com 에서 REST API 키를 발급받으세요.")
        return 1

    headers = {"Authorization": f"KakaoAK {key}"}

    try:
        df = search_places(args.query, args.x, args.y, args.radius, headers)
    except requests.HTTPError as e:
        print(f"[!] API 호출 실패: {e}")
        return 1

    if df.empty:
        print("[!] 결과 없음")
        return 0

    cols = [c for c in ["place_name", "road_address_name", "phone", "distance"] if c in df.columns]
    print(df[cols].to_string(index=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
