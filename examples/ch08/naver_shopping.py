# ch08/naver_shopping.py — 네이버 쇼핑 검색 API (본문 4.3)
"""실행: `python ch08/naver_shopping.py --query "무선 이어폰" --n 30`

필요한 키: `NAVER_CLIENT_ID`, `NAVER_CLIENT_SECRET`
네이버 검색은 최대 start=1000까지만 반환.
"""

from __future__ import annotations

import argparse
import os
import sys
import time
from pathlib import Path

import pandas as pd
import requests

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from common.env import load_env  # noqa: E402


URL = "https://openapi.naver.com/v1/search/shop.json"


def search_shop(query: str, display: int, start: int, headers: dict) -> list[dict]:
    params = {"query": query, "display": display, "start": start, "sort": "sim"}
    resp = requests.get(URL, headers=headers, params=params, timeout=10)
    resp.raise_for_status()
    return resp.json().get("items", [])


def main() -> int:
    parser = argparse.ArgumentParser(description="네이버 쇼핑 검색")
    parser.add_argument("--query", required=True)
    parser.add_argument("--n", type=int, default=30, help="총 수집 건수 (최대 1000)")
    parser.add_argument("--out", default=None)
    args = parser.parse_args()

    load_env()
    cid = os.getenv("NAVER_CLIENT_ID", "").strip()
    sec = os.getenv("NAVER_CLIENT_SECRET", "").strip()
    if not cid or not sec:
        print("[!] NAVER_CLIENT_ID / NAVER_CLIENT_SECRET 이 없습니다.")
        print("    developers.naver.com 에서 앱을 등록한 뒤 .env 에 추가하세요.")
        return 1

    headers = {"X-Naver-Client-Id": cid, "X-Naver-Client-Secret": sec}

    display = min(100, args.n)
    all_items: list[dict] = []
    for start in range(1, min(args.n, 1000) + 1, display):
        try:
            items = search_shop(args.query, display=display, start=start, headers=headers)
        except requests.HTTPError as e:
            print(f"  [skip] start={start}: {e}")
            break
        if not items:
            break
        all_items.extend(items)
        time.sleep(0.3)
        if len(all_items) >= args.n:
            break

    all_items = all_items[:args.n]
    df = pd.DataFrame(all_items)
    if not df.empty:
        # 검색어 강조 태그(<b>...</b>) 제거
        df["title_clean"] = df["title"].str.replace(r"<.*?>", "", regex=True)
        cols = [c for c in ["title_clean", "lprice", "mallName", "brand", "link"]
                if c in df.columns]
        print(df[cols].head(10))
    print(f"\n총 {len(df)}건 수집")

    if args.out:
        out = Path(args.out)
        df.to_csv(out, index=False, encoding="utf-8-sig")
        print(f"저장: {out.resolve()}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
