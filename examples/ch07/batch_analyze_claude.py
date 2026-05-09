# ch07/batch_analyze_claude.py — 배치 분석 + 캐시 + 재시도 (본문 6.4, Claude 버전)
"""실행: `python ch07/batch_analyze_claude.py`

여러 리뷰를 **배치**로 묶어 한 번에 분석하고, 결과를 `cache_llm/` 에 저장.
같은 리뷰는 두 번 호출하지 않습니다.
"""

from __future__ import annotations

import hashlib
import json
import os
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from common.env import load_env  # noqa: E402


REVIEWS = [
    "가성비 미쳤네요. 배송도 빠름!",
    "배터리가 너무 빨리 닳아요 ㅠㅠ",
    "음질은 가격대비 최고. 다만 케이스가 싼티남.",
    "노이즈 캔슬링 기대 이하. 환불 신청 중.",
    "디자인 예쁘고 가벼워요. 만족합니다.",
    "고객센터가 친절했어요. 문제 해결 빨랐음.",
    "버튼 반응이 살짝 뻑뻑하네요.",
    "포장이 꼼꼼해서 안심했어요.",
    "블루투스 연결이 자꾸 끊겨요 ;;",
    "가격 대비 정말 훌륭한 제품입니다.",
]

CACHE_DIR = Path(__file__).resolve().parent / "cache_llm"


def cache_path(text: str) -> Path:
    CACHE_DIR.mkdir(exist_ok=True)
    key = hashlib.md5(text.encode("utf-8")).hexdigest()
    return CACHE_DIR / f"{key}.json"


def analyze_batch(reviews: list[str], client, model: str = "claude-haiku-4-5-20251001") -> list[dict]:
    """여러 리뷰를 한 번의 호출로 분석 후 리스트 반환."""
    numbered = "\n".join(f"{i+1}. {r}" for i, r in enumerate(reviews))
    message = client.messages.create(
        model=model,
        max_tokens=2048,
        system=(
            "여러 리뷰를 분석한다. 반드시 JSON 객체 하나만 반환하며, "
            "items 필드에 각 리뷰에 대한 분석 결과를 배열로 담는다. "
            "다른 텍스트는 절대 포함하지 마라."
        ),
        messages=[
            {"role": "user", "content": f"""
리뷰 목록 (번호 매김):
{numbered}

응답 스키마:
{{"items": [
  {{"idx": 1, "sentiment": "positive|negative|neutral", "stars": 1~5,
    "praise": [str], "complaint": [str]}},
  ...
]}}
""".strip()},
        ],
        temperature=0,
    )
    raw = message.content[0].text.strip()
    if raw.startswith("```"):
        raw = raw.split("\n", 1)[1].rsplit("```", 1)[0].strip()
    data = json.loads(raw)
    return data["items"]


def safe_call(fn, *args, retries: int = 3, **kwargs):
    """지수 백오프 재시도."""
    for k in range(retries):
        try:
            return fn(*args, **kwargs)
        except Exception as e:  # noqa: BLE001
            wait = 2 ** k
            print(f"    [retry {k+1}] {e} — {wait}s 대기")
            time.sleep(wait)
    raise RuntimeError(f"{retries}회 실패")


def main() -> int:
    load_env()
    key = os.getenv("ANTHROPIC_API_KEY", "").strip()
    if not key:
        print("[!] ANTHROPIC_API_KEY 가 없습니다.")
        return 1

    try:
        from anthropic import Anthropic
        from tqdm import tqdm
    except ImportError as e:
        print(f"[!] 필요 패키지 누락: {e}")
        return 1

    client = Anthropic(api_key=key)

    # 캐시 확인
    to_analyze: list[tuple[int, str]] = []
    results: dict[int, dict] = {}
    for i, r in enumerate(REVIEWS):
        cp = cache_path(r)
        if cp.exists():
            results[i] = json.loads(cp.read_text(encoding="utf-8"))
        else:
            to_analyze.append((i, r))

    print(f"전체 {len(REVIEWS)}건 · 캐시 히트 {len(REVIEWS) - len(to_analyze)}건 · 분석 대상 {len(to_analyze)}건")

    batch_size = 5
    for start in tqdm(range(0, len(to_analyze), batch_size), desc="배치"):
        chunk = to_analyze[start:start + batch_size]
        texts = [t for _, t in chunk]
        try:
            items = safe_call(analyze_batch, texts, client)
        except Exception as e:  # noqa: BLE001
            print(f"  [skip batch] {e}")
            continue

        for j, item in enumerate(items[:len(chunk)]):
            global_i = chunk[j][0]
            text = chunk[j][1]
            results[global_i] = item
            cache_path(text).write_text(
                json.dumps(item, ensure_ascii=False), encoding="utf-8",
            )

    print("\n분석 결과 요약:")
    for i in range(len(REVIEWS)):
        r = results.get(i, {})
        print(f"  [{i+1}] sentiment={r.get('sentiment', '-')}, stars={r.get('stars', '-')}  | {REVIEWS[i][:30]}...")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
