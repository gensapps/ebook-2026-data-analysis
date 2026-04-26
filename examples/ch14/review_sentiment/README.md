# ch14/review_sentiment — 프로젝트2: 리뷰 감성분석 대시보드

본문 **Ch.14**의 완성형 프로젝트. LLM + Streamlit + Plotly 로 감성 인사이트 대시보드 + AI 리포트 생성.

## 구조

```
review_sentiment/
├── app.py              # Streamlit 진입점 (API 키 자동 감지)
├── config.py           # 팔레트, 프롬프트 상수
├── collect.py          # 샘플 1200건 생성기 (실데이터 수집도 가능)
├── analyze.py          # LLM 배치 분석 파이프라인 — OpenAI (캐싱 O)
├── analyze_claude.py   # LLM 배치 분석 파이프라인 — Claude
├── charts.py           # Plotly 차트 함수 (공통)
├── report.py           # 통계 계산(공통) + AI 리포트 생성 — OpenAI
├── report_claude.py    # AI 리포트 생성 — Claude (공통 로직은 report.py 재사용)
├── data/               # 원본 리뷰 CSV
├── cache/              # 분석 결과 캐시
├── .env.example
└── requirements.txt
```

## 실행 순서

```bash
# 1) .env 준비 — 둘 중 하나만 있으면 OK
cp .env.example .env      # OPENAI_API_KEY 또는 ANTHROPIC_API_KEY

# 2) 의존성
pip install -r requirements.txt

# 3) 샘플 데이터 생성
python collect.py

# 4-A) OpenAI 로 LLM 분석 (약 1200건, gpt-4o-mini 기준 ~70원)
python -c "from analyze import run_pipeline; run_pipeline()"

# 4-B) Claude 로 LLM 분석
python -c "from analyze_claude import run_pipeline; run_pipeline()"

# 5) 대시보드 실행 — .env에 있는 API 키를 자동 감지하여 리포트 생성
streamlit run app.py
```

## 필요한 키

- `OPENAI_API_KEY` (OpenAI 버전 사용 시)
- `ANTHROPIC_API_KEY` (Claude 버전 사용 시)

## 비용 감각

- 샘플 1200건 × 평균 100자 → 입력 ~96K 토큰, 출력 ~60K 토큰.
- gpt-4o-mini: **$0.05 (약 70원)** 수준.
- 품질을 올리려면 gpt-4o 사용 가능 (약 $0.8).
