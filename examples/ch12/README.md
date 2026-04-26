# ch12/ — 시계열 데이터와 주식 분석

본문 **Ch.12**의 예제.

## 파일

| 파일 | 본문 섹션 | 설명 |
|------|-----------|------|
| `fetch_krx.py` | 2.2 | pykrx 로 한국 주식 OHLCV |
| `fetch_yf.py` | 2.3 | yfinance 로 해외 주식 OHLCV |
| `cached_fetch.py` | 2.4 | 로컬 캐싱된 OHLCV 로더 |
| `bollinger.py` | 4.1, 4.2 | 볼린저밴드 계산·시각화 |
| `rsi.py` | 4.3 | RSI(14) 계산 + 보조 차트 |
| `candles.py` | 5.2, 5.3 | 캔들스틱 + 거래량 2단 |
| `corr.py` | 6 | 여러 종목 수익률 상관 히트맵 |
| `scrape_discussion.py` | 7.3 | 네이버 증권 종목토론 제목 스크래핑 |
| `stock_sentiment.py` | 7.4 | 종목토론 게시글 LLM 감성분석 |
| `monthly_report.py` | 8 | 종목별 월간 리포트 HTML |
| `streamlit_stock/app.py` | 8 | Streamlit 인터랙티브 리포트 |

## 실행

```bash
python ch12/fetch_krx.py --code 005930 --start 20260101 --end 20260424
python ch12/fetch_yf.py --ticker AAPL --start 2026-01-01 --end 2026-04-24
python ch12/cached_fetch.py --code 005930 --start 20260101 --end 20260424
python ch12/bollinger.py --code 005930
python ch12/rsi.py --code 005930
python ch12/candles.py --code 005930
python ch12/corr.py
python ch12/monthly_report.py --code 005930 --name 삼성전자

# Streamlit
cd ch12/streamlit_stock
streamlit run app.py
```

## 필요한 키

- `stock_sentiment.py`: `.env`에 `OPENAI_API_KEY` 필요 (Ch.2 참고)
- 나머지: 없음 (pykrx, yfinance 모두 무료·키 불필요).

## 주의

- **매매 전략 추천 아님**. 데이터 감각 훈련용.
- yfinance는 Yahoo Finance의 비공식 경로라 **갑자기 깨질 수 있습니다**. 그 경우 pykrx 를 쓰세요.
