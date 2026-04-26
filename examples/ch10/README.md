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

Ch.4 의 `books.csv` 필요. 먼저 `python ch04/scraper.py` 로 생성하세요.

## 실행

```bash
# Plotly 먼저
python ch10/first_plotly.py --csv books.csv

# Streamlit (포트 8501)
streamlit run ch10/streamlit_hello.py
streamlit run ch10/streamlit_filter.py

# 완성형 대시보드
cd ch10/books_dashboard
streamlit run app.py
```

## 필요한 키

없음.
