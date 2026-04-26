# ch08/gangnam_cafe_weather.py — 카카오 + 기상청 복합 미니 프로젝트 (본문 9)
"""강남역 반경 500m 카페 + 오늘 강남 날씨를 엮어 CSV로.

실행: `python ch08/gangnam_cafe_weather.py`
필요한 키: `KAKAO_REST_API_KEY`, `PUBLIC_DATA_KEY_DECODED`
"""

from __future__ import annotations

import os
import sys
import time
from datetime import datetime
from pathlib import Path

import pandas as pd
import requests

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from common.env import load_env  # noqa: E402


GANGNAM_LNG, GANGNAM_LAT = 127.0276, 37.4979  # 강남역
GANGNAM_GRID = (61, 126)  # 강남구 격자


def fetch_cafes(kakao_key: str, x: float, y: float, radius: int = 500) -> pd.DataFrame:
    URL = "https://dapi.kakao.com/v2/local/search/keyword.json"
    headers = {"Authorization": f"KakaoAK {kakao_key}"}
    rows: list[dict] = []
    for page in range(1, 4):  # 최대 45건
        r = requests.get(URL, headers=headers, params={
            "query": "카페", "x": x, "y": y, "radius": radius,
            "page": page, "size": 15,
        }, timeout=10)
        r.raise_for_status()
        docs = r.json()["documents"]
        if not docs:
            break
        rows.extend(docs)
        time.sleep(0.3)
    return pd.DataFrame(rows)


def fetch_weather(pub_key: str, nx: int, ny: int) -> tuple[str, str]:
    URL = "http://apis.data.go.kr/1360000/VilageFcstInfoService_2.0/getVilageFcst"
    params = {
        "serviceKey": pub_key,
        "pageNo": 1, "numOfRows": 100, "dataType": "JSON",
        "base_date": datetime.now().strftime("%Y%m%d"),
        "base_time": "0500",
        "nx": nx, "ny": ny,
    }
    r = requests.get(URL, params=params, timeout=10)
    r.raise_for_status()
    items = r.json()["response"]["body"]["items"]["item"]
    df = pd.DataFrame(items)
    tmp = df.query("category == 'TMP'").iloc[0]["fcstValue"]
    pop = df.query("category == 'POP'").iloc[0]["fcstValue"]
    return tmp, pop


def main() -> int:
    load_env()
    kakao = os.getenv("KAKAO_REST_API_KEY", "").strip()
    pub = os.getenv("PUBLIC_DATA_KEY_DECODED", "").strip()
    missing = [k for k, v in [("KAKAO_REST_API_KEY", kakao),
                              ("PUBLIC_DATA_KEY_DECODED", pub)] if not v]
    if missing:
        print(f"[!] 누락된 키: {missing}")
        print("    .env 에 추가 후 재실행하세요.")
        return 1

    try:
        cafes = fetch_cafes(kakao, GANGNAM_LNG, GANGNAM_LAT)
        print(f"카페 {len(cafes)}곳")

        tmp, pop = fetch_weather(pub, *GANGNAM_GRID)
        print(f"기온 {tmp}℃, 강수확률 {pop}%")
    except requests.HTTPError as e:
        print(f"[!] API 호출 실패: {e}")
        return 1

    cafes["snapshot_date"] = datetime.now().strftime("%Y-%m-%d")
    cafes["tmp"] = tmp
    cafes["pop"] = pop

    out = Path("gangnam_cafes_weather.csv")
    cafes.to_csv(out, index=False, encoding="utf-8-sig")
    print(f"\n저장: {out.resolve()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
