# ch13/price_compare/collect.py — 네이버 쇼핑 검색 API 수집 (본문 2)
"""네이버 쇼핑 API 래퍼. 키가 없으면 샘플 데이터를 반환합니다."""

from __future__ import annotations

import os
import time

import pandas as pd
import requests
from dotenv import load_dotenv

from config import DEFAULT_DELAY, NAVER_SHOP_URL

load_dotenv()


def _headers() -> dict[str, str] | None:
    cid = os.getenv("NAVER_CLIENT_ID", "").strip()
    sec = os.getenv("NAVER_CLIENT_SECRET", "").strip()
    if not cid or not sec:
        return None
    return {"X-Naver-Client-Id": cid, "X-Naver-Client-Secret": sec}


def _sample_items(query: str, n: int) -> list[dict]:
    """키가 없을 때 실행 가능하도록 하는 샘플 데이터."""
    import random
    rng = random.Random(hash(query) & 0xFFFF)
    malls = ["마켓A", "스토어B", "샵C", "플레이스D", "몰E"]
    brands = ["브랜드A", "브랜드B", "브랜드C", None]
    items = []
    for i in range(n):
        price = rng.randint(8900, 89000)
        items.append({
            "title": f"<b>{query}</b> 샘플 상품 {i+1}",
            "link": f"https://example.com/product/{i+1}",
            "image": "",
            "lprice": str(price),
            "hprice": str(price + rng.randint(0, 30000)),
            "mallName": rng.choice(malls),
            "productId": f"SAMPLE{i+1:04d}",
            "productType": "1",
            "brand": rng.choice(brands) or "",
            "maker": "",
            "category1": "디지털/가전",
            "category2": "오디오",
        })
    return items


def fetch_shop(query: str, max_items: int = 200, delay: float = DEFAULT_DELAY) -> pd.DataFrame:
    """네이버 쇼핑 검색 API 로 최대 max_items 건 수집.

    키가 없으면 샘플 데이터로 대체합니다.
    """
    headers = _headers()
    if headers is None:
        print(f"[!] NAVER 키가 없어 샘플 데이터로 대체합니다. (query={query})")
        items = _sample_items(query, max_items)
        return pd.DataFrame(items)

    rows: list[dict] = []
    display = min(100, max_items)
    for start in range(1, min(max_items, 1000) + 1, display):
        params = {"query": query, "display": display, "start": start, "sort": "sim"}
        try:
            r = requests.get(NAVER_SHOP_URL, headers=headers, params=params, timeout=10)
            r.raise_for_status()
        except requests.HTTPError as e:
            print(f"  [skip] start={start} query={query}: {e}")
            break
        items = r.json().get("items", [])
        if not items:
            break
        rows.extend(items)
        time.sleep(delay)
        if len(rows) >= max_items:
            break
    return pd.DataFrame(rows[:max_items])


def fetch_many(keywords: list[str], each: int = 100) -> pd.DataFrame:
    all_dfs: list[pd.DataFrame] = []
    for kw in keywords:
        df = fetch_shop(kw, max_items=each)
        if not df.empty:
            df["keyword"] = kw
            all_dfs.append(df)
    if not all_dfs:
        return pd.DataFrame()
    return pd.concat(all_dfs, ignore_index=True)


if __name__ == "__main__":
    df = fetch_shop("무선 이어폰", max_items=10)
    cols = [c for c in ["title", "lprice", "mallName", "link"] if c in df.columns]
    print(df.head(5)[cols])
