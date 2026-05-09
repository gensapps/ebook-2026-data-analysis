# ch14/review_sentiment/config.py — 팔레트·프롬프트 상수
"""프로젝트 전역 설정."""

from pathlib import Path

SENT_COLOR = {
    "positive": "#00b894",
    "negative": "#e17055",
    "neutral": "#b2bec3",
}

DEFAULT_MODEL = "gpt-4o-mini"
DEFAULT_MODEL_CLAUDE = "claude-haiku-4-5-20251001"
BATCH_SIZE = 10

PROJECT_DIR = Path(__file__).resolve().parent
DATA_DIR = PROJECT_DIR / "data"
CACHE_DIR = PROJECT_DIR / "cache"
OUTPUT_DIR = PROJECT_DIR / "output"
RAW_CSV = DATA_DIR / "reviews_raw.csv"
ANALYZED_CSV = CACHE_DIR / "analyzed_reviews.csv"
DATA_DIR.mkdir(exist_ok=True)
CACHE_DIR.mkdir(exist_ok=True)
OUTPUT_DIR.mkdir(exist_ok=True)

SYSTEM_PROMPT = (
    "너는 한국어 쇼핑 리뷰 분석가다. 응답은 JSON만 반환한다. "
    "주어진 리뷰에 대해 전반 감성, 측면별(배송/품질/가격/서비스) 감성, "
    "칭찬/불만 키워드를 분석한다. "
    "'neutral' 과 'not_mentioned' 를 구분한다. "
    "구어체, 이모티콘(~;;, ㅜㅜ) 도 감정 신호로 해석한다."
)

SCHEMA_HINT = """JSON 스키마:
{
  "sentiment": "positive|negative|neutral",
  "score": -1.0 ~ 1.0 실수,
  "aspects": {
    "delivery": "positive|negative|neutral|not_mentioned",
    "quality":  "positive|negative|neutral|not_mentioned",
    "price":    "positive|negative|neutral|not_mentioned",
    "service":  "positive|negative|neutral|not_mentioned"
  },
  "praise":    [str, ...],
  "complaint": [str, ...]
}"""
