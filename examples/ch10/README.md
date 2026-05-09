# ch10/ — 인터랙티브 시각화 (Plotly · Streamlit)

본문 **Ch.10**의 예제.

## 파일

| 파일 | 본문 섹션 | 설명 |
|------|-----------|------|
| `first_plotly.py` | 2.1 | 한 줄 인터랙티브 산점도 |
| `streamlit_hello.py` | 4.1 | 첫 Streamlit 앱 |
| `streamlit_filter.py` | 4.3 | 사이드바 필터 + KPI + 차트 |
| `books_dashboard/` | 6 | 완성형 4탭 대시보드 |

## 사전

Ch.4 의 `ch04/output/books.csv` 필요. 먼저 `python ch04/scraper.py` 로 생성하세요. 모든 스크립트가 자동으로 같은 경로를 참조하며, 파일이 없으면 샘플 데이터로 자동 대체됩니다.

## 실행

```bash
# Plotly (브라우저 자동 오픈, --out 으로 HTML 저장 가능)
python ch10/first_plotly.py

# Streamlit (포트 8501)
streamlit run ch10/streamlit_hello.py
streamlit run ch10/streamlit_filter.py

# 완성형 대시보드
cd ch10/books_dashboard
streamlit run app.py
```

## 필요한 키

없음.
