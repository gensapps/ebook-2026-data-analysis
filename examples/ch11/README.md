# ch11/ — 텍스트 분석과 감성분석

본문 **Ch.11**의 감성분석 예제. Ch.7 의 LLM 기초를 실전에 적용.

## 파일

| 파일 | 본문 섹션 | 설명 |
|------|-----------|------|
| `sample_reviews.py` | 1.3 | 샘플 리뷰 DataFrame 생성 (CSV 저장) |
| `llm_sentiment.py` | 2.2 | 한 리뷰의 aspect/키워드 JSON 분석 (OpenAI) |
| `llm_sentiment_claude.py` | 2.2 | 한 리뷰의 aspect/키워드 JSON 분석 (Claude) |
| `aspect_summary.py` | 3.2 | 측면별 분포 집계 |
| `plot_aspects.py` | 3.3 | 측면별 바 차트 (Plotly) |
| `top_keywords.py` | 4.1, 4.2 | 배치 요약 → 키워드 합산 (OpenAI) |
| `top_keywords_claude.py` | 4.1, 4.2 | 배치 요약 → 키워드 합산 (Claude) |
| `classify_single.py` | 5.2 | 단일 라벨 분류 (OpenAI) |
| `classify_single_claude.py` | 5.2 | 단일 라벨 분류 (Claude) |
| `classify_multi.py` | 5.3 | 다중 라벨 분류 (OpenAI) |
| `classify_multi_claude.py` | 5.3 | 다중 라벨 분류 (Claude) |
| `sentiment_trend.py` | 6 | 월별 감성 비율 영역 차트 |
| `sentiment_dashboard/app.py` | 7 | 미니 Streamlit 대시보드 |

## 실행 순서

```bash
# 1) 샘플 생성 → ch11/output/sample_reviews.csv
python ch11/sample_reviews.py

# 2) 분석 시연
python ch11/llm_sentiment.py
python ch11/top_keywords.py
python ch11/classify_single.py
python ch11/classify_multi.py

# 3) 전체 분석 + 트렌드 (OpenAI 호출 발생)
python ch11/sentiment_trend.py

# 4) 대시보드
cd ch11/sentiment_dashboard
streamlit run app.py
```

## 필요한 키

- `OPENAI_API_KEY` (OpenAI 버전)
- `ANTHROPIC_API_KEY` (*_claude.py — Claude 버전)

## 참고

- `aspect_summary.py`, `plot_aspects.py` 는 `analyzed_reviews.csv` 를 기대합니다.
  `sentiment_trend.py` 가 분석 후 이 파일을 생성합니다.
