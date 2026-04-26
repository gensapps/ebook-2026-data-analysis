# ch13/price_compare/geocode.py — 카카오 지오코딩 (본문 6.1, 선택)
"""주소 → (위도, 경도) 변환. 결과는 lru_cache 로 메모이제이션."""

from __future__ import annotations

import os
from functools import lru_cache
from typing import Optional

import requests
from dotenv import load_dotenv

load_dotenv()

URL = "https://dapi.kakao.com/v2/local/search/address.json"


def _headers() -> dict[str, str] | None:
    key = os.getenv("KAKAO_REST_API_KEY", "").strip()
    if not key:
        return None
    return {"Authorization": f"KakaoAK {key}"}


@lru_cache(maxsize=2048)
def geocode(address: str) -> Optional[tuple[float, float]]:
    """주소를 (lat, lon) 으로 변환. 실패하거나 키가 없으면 None."""
    if not address:
        return None
    headers = _headers()
    if headers is None:
        return None
    try:
        r = requests.get(URL, headers=headers, params={"query": address}, timeout=10)
    except requests.RequestException:
        return None
    if r.status_code != 200:
        return None
    docs = r.json().get("documents", [])
    if not docs:
        return None
    return float(docs[0]["y"]), float(docs[0]["x"])
