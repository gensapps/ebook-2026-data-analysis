# ch12_시계열_데이터와_주식_분석 — 프롬프트 모음

## 4. 기술적 지표 — 볼린저밴드와 RSI

```text
Python 스니펫 `bollinger.py`를 만들어 줘. 목적: 주가 DataFrame `df`(컬럼 `close` 포함, 날짜가 index)에 볼린저밴드(중심선, 상단, 하단)를 계산해 새 컬럼을 추가한다.

요구사항:
1. 라이브러리: `numpy`, `pandas`. `df`와 `close` 컬럼은 이미 존재한다고 가정.
2. 파라미터: `MA = 20`, `STD = 2`.
3. 계산:
   - `df["mid"] = df["close"].rolling(MA).mean()`
   - `df["std"] = df["close"].rolling(MA).std()`
   - `df["upper"] = df["mid"] + STD * df["std"]`
   - `df["lower"] = df["mid"] - STD * df["std"]`
4. 상단에 한 줄 한국어 설명 주석만 허용.
5. rolling 구간이 부족한 앞쪽 NaN은 그대로 유지(투자 신호를 내기 전 관찰 기간 필요).

추가로 RSI 계산 함수 `rsi(close: pd.Series, period: int = 14) -> pd.Series`도 같은 파일 혹은 별도 `rsi.py`에 작성:
- `delta = close.diff()`
- `up = delta.clip(lower=0).rolling(period).mean()`
- `down = -delta.clip(upper=0).rolling(period).mean()`
- `rs = up / down`
- `return 100 - (100 / (1 + rs))`
- `df["rsi14"] = rsi(df["close"], 14)` 호출 예시도 포함.

에러 처리:
- `close` 컬럼이 없으면 KeyError 메시지 출력 후 종료.
- 0으로 나눔 대비: `rs = up / down.replace(0, np.nan)` 또는 결과를 `fillna(50)` 처리(선택).

실행 환경: Python 3.11, venv. 코드만, 한국어 주석 최소.
```

---

## 7. 종목 토론 스크래핑과 감성 분석

```text
Python 스크립트 `scrape_discussion.py`를 만들어 줘. 목적: 네이버 증권 종목토론 게시판에서 게시글 제목을 스크래핑해 DataFrame으로 반환한다.

요구사항:
1. 라이브러리: `requests`, `beautifulsoup4`, `pandas`.
2. 함수 시그니처: `fetch_titles(code: str, page: int = 1) -> pd.DataFrame`
3. URL: `https://finance.naver.com/item/board.naver?code={code}&page={page}`
4. User-Agent 헤더 필수 (네이버가 없으면 차단).
5. CSS 선택자 `td.title a`로 제목 추출, `title` 속성에서 전체 텍스트.
6. `span.tah`에서 날짜 추출.
7. 반환 DataFrame 컬럼: `date`, `title`.
8. 빈 결과면 빈 DataFrame 반환.

실행 환경: Python 3.11, venv. 코드만, 한국어 주석 최소.
```

---

## 7. 종목 토론 스크래핑과 감성 분석

```text
Python 함수 `classify_sentiment(titles: list[str]) -> list[dict]`를 만들어 줘. 목적: 주식 종목토론 게시글 제목 목록을 받아 각 제목의 감성(긍정/부정/중립)을 LLM으로 분류해 반환한다.

요구사항:
1. 라이브러리: `openai`, `python-dotenv`, 표준 `json`.
2. 환경변수: `.env`의 `OPENAI_API_KEY`. `load_dotenv()`.
3. 모델: `gpt-4o-mini`, `response_format={"type": "json_object"}`.
4. 시스템 프롬프트: "주식 종목토론 게시글 제목의 투자 감성을 분석한다. JSON만 반환한다."
5. 유저 메시지에 제목을 불릿 목록으로 넣고, 다음 JSON 스키마로 응답 지시:
   `{"results": [{"title": str, "sentiment": "positive|negative|neutral"}]}`
6. 반환: `list[dict]` (각 dict에 `title`, `sentiment` 키).
7. 한 번에 최대 20건 처리. 초과 시 배치 분할.

실행 환경: Python 3.11, venv. 코드만, 한국어 주석 최소.
```

---

## 8. 실전 미니 프로젝트 — "내 관심 종목 월간 리포트"

```text
Python 스크립트 `monthly_report.py`를 만들어 줘. 목적: pykrx로 한국 주식 OHLCV 데이터를 받아 이동평균·누적수익률·변동성 요약 + 캔들+이동평균+거래량 복합 차트를 Plotly로 그리고 HTML로 저장한다.

요구사항:
1. 라이브러리: `pandas`, `plotly.graph_objects as go`, `plotly.subplots.make_subplots`, `pykrx.stock`.
2. 함수 시그니처: `analyze(code: str, name: str, start: str, end: str) -> tuple[dict, go.Figure]`
   - `start`, `end`는 "YYYYMMDD" 문자열.
3. 데이터 로드: `stock.get_market_ohlcv(start, end, code)`. 한글 컬럼명을 영문으로 rename: 시가→open, 고가→high, 저가→low, 종가→close, 거래량→volume.
4. 파생 컬럼:
   - `ma5 = close.rolling(5).mean()`
   - `ma20 = close.rolling(20).mean()`
   - `ret_1d = close.pct_change()`
   - `cum_ret = (1 + ret_1d).cumprod() - 1`
5. 요약 dict에 다음 키 포함: "종목","기간","누적수익률","변동성(일)","최대일간상승","최대일간하락". 퍼센트는 소수점 2자리.
6. 차트: `make_subplots(rows=2, cols=1, shared_xaxes=True, row_heights=[0.7, 0.3], vertical_spacing=0.03)`.
   - row 1: Candlestick(증가=#00b894, 감소=#e17055) + MA5(#74b9ff) + MA20(#6c5ce7).
   - row 2: 거래량 Bar(#b2bec3).
   - `update_layout(title=f"{name} · 월간 리포트", xaxis_rangeslider_visible=False, height=700)`.
7. 함수는 `(summary_dict, fig)` 튜플 반환.
8. `__main__`에서 `analyze("005930", "삼성전자", "20260301", "20260424")` 호출, 요약을 `print`, `fig.write_html("samsung_report.html")`.

에러 처리:
- pykrx 호출 실패/빈 DataFrame이면 메시지 출력 후 `({}, go.Figure())` 반환.
- 기간이 거래일이 하나도 없으면 "해당 기간 데이터 없음" 출력.

실행 환경: Python 3.11, venv. 코드만, 한국어 주석 최소.
```

---

