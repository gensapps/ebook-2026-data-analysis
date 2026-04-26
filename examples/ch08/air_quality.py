# ch08/air_quality.py — 한국환경공단 미세먼지 실시간 (본문 3.3)
"""특정 측정소(기본 강남구)의 최근 PM10/PM2.5 값을 가져옵니다.

실행: `python ch08/air_quality.py --station 강남구 --rows 24`
필요한 키: `PUBLIC_DATA_KEY_DECODED` (data.go.kr 디코딩 키)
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


URL = "http://apis.data.go.kr/B552584/ArpltnInforInqireSvc/getMsrstnAcctoRltmMesureDnsty"


def main() -> int:
    parser = argparse.ArgumentParser(description="미세먼지 실시간 측정정보")
    parser.add_argument("--station", default="강남구", help="측정소명")
    parser.add_argument("--rows", type=int, default=24)
    parser.add_argument("--out", default=None, help="CSV 저장 경로(옵션)")
    args = parser.parse_args()

    load_env()
    key = os.getenv("PUBLIC_DATA_KEY_DECODED", "").strip()
    if not key:
        print("[!] PUBLIC_DATA_KEY_DECODED 가 없습니다.")
        print("    data.go.kr 의 '일반 인증키 (Decoding)' 값을 .env 에 넣으세요.")
        return 1

    params = {
        "serviceKey": key,
        "numOfRows": args.rows,
        "pageNo": 1,
        "stationName": args.station,
        "dataTerm": "DAILY",
        "ver": "1.3",
        "returnType": "json",
    }

    try:
        resp = requests.get(URL, params=params, timeout=10)
        resp.raise_for_status()
        data = resp.json()
    except Exception as e:  # noqa: BLE001
        print(f"[!] API 호출 실패: {e}")
        return 1

    try:
        items = data["response"]["body"]["items"]
    except (KeyError, TypeError):
        print("[!] 응답 구조가 예상과 다릅니다. 원문:")
        print(data)
        return 1

    if not items:
        print(f"[!] '{args.station}' 측정소 데이터가 비어 있습니다.")
        return 1

    df = pd.DataFrame(items)
    cols = [c for c in ["dataTime", "pm10Value", "pm25Value", "o3Value", "no2Value"]
            if c in df.columns]
    print(df[cols].head(args.rows))

    if args.out:
        out = Path(args.out)
        df.to_csv(out, index=False, encoding="utf-8-sig")
        print(f"\n저장: {out.resolve()}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
