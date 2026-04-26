# ch13_프로젝트1_상품_가격_비교_분석기 — 프롬프트 모음

## 2. 수집 모듈 — collect.py

```text
Python 모듈 `examples/ch13/price_compare/collect.py`를 만들어 줘. 목적: 네이버 쇼핑 검색 API 래퍼. 한 키워드에 대해 최대 200건까지 페이지네이션으로 수집하는 `fetch_shop` + 여러 키워드를 순회하는 `fetch_many` 헬퍼 제공.

요구사항:
1. 라이브러리: `requests`, `pandas`, `python-dotenv`, 표준 `os`, `time`.
2. `.env`에서 `NAVER_CLIENT_ID`, `NAVER_CLIENT_SECRET`를 로드해 공통 헤더 HEADERS 구성.
3. 엔드포인트 상수: `BASE = "https://openapi.naver.com/v1/search/shop.json"`.
4. 함수 `fetch_shop(query: str, max_items: int = 200, delay: float = 0.2) -> pd.DataFrame`:
   - `display=100`으로 시작, `start`를 1부터 `min(max_items, 1000)+1`까지 `display` 간격으로 반복.
   - 파라미터: `query`, `display`, `start`, `sort="sim"`.
   - 각 요청 후 `r.raise_for_status()`, `items = r.json().get("items", [])`.
   - items가 비면 중단, rows에 누적, `time.sleep(delay)`.
   - 누적 ≥ `max_items` 되면 중단.
   - 마지막에 `pd.DataFrame(rows[:max_items])` 반환.
   - docstring에 "네이버 쇼핑 검색 API로 최대 max_items 건 수집." 한 줄.
5. 함수 `fetch_many(keywords: list[str], each: int = 100) -> pd.DataFrame`:
   - 각 키워드별로 `fetch_shop(kw, max_items=each)` 호출.
   - 결과 DataFrame에 `keyword` 컬럼 추가 후 `pd.concat(..., ignore_index=True)`로 합침.
6. `__main__` 블록: `fetch_shop("무선 이어폰", max_items=50)` 호출 후 컬럼과 상위 3행의 `[["title","lprice","mallName","link"]]` 출력.

에러 처리:
- HTTP 오류 → 메시지 출력 후 현재까지 모은 rows로 DataFrame 반환.
- 네이버 한도 초과(429) → 60초 대기 후 1회 재시도, 그래도 실패면 현재까지 반환.
- 환경변수 누락 시 안내 메시지 후 빈 DataFrame 반환.

실행 환경: Python 3.11, venv. 코드만, 한국어 주석 최소.
```

---

## 3. 정제 모듈 — process.py

```text
Python 모듈 `examples/ch13/price_compare/process.py`를 만들어 줘. 목적: `collect.py`가 수집한 네이버 쇼핑 결과 DataFrame을 정제해서 분석·시각화에 바로 쓸 수 있는 형태로 만들고 집계 함수도 제공.

요구사항:
1. 라이브러리: `pandas`.
2. 함수 `clean(df: pd.DataFrame) -> pd.DataFrame`:
   1) 원본 보존: `out = df.copy()`.
   2) 가격 숫자화: `out["price_low"] = pd.to_numeric(out["lprice"], errors="coerce")`, `out["price_high"] = pd.to_numeric(out["hprice"], errors="coerce").fillna(out["price_low"])`.
   3) HTML 태그 제거: `out["title_clean"] = out["title"].str.replace(r"<.*?>", "", regex=True)`.
   4) 중복 제거: `out = out.drop_duplicates(subset=["productId"]).reset_index(drop=True)`.
   5) 판매몰 표준화: `out["mall"] = out["mallName"].str.strip()`.
   6) 결측치 처리: `brand`, `maker`, `category1`, `category2`를 `"(미상)"`으로 채움.
   7) 유효 가격 필터: `out = out[out["price_low"] > 0].reset_index(drop=True)`.
   8) 최종 컬럼 순서: `["title_clean","price_low","price_high","mall","brand","maker","category1","category2","keyword","link","image","productId"]` 중 존재하는 것만 반환.
3. 함수 `summarize_by_mall(df) -> pd.DataFrame`:
   - `groupby("mall")`로 `items(size)`, `avg(mean)`, `median`, `min`, `max`를 `price_low` 기준으로 집계.
   - `items` 내림차순 정렬 후 `.round(0)` 반환.
4. 함수 `top_cheapest(df, n=10) -> pd.DataFrame`:
   - `price_low` 오름차순 정렬 후 상위 n개의 `[["title_clean","mall","price_low","link"]]` 반환.

에러 처리:
- 필수 컬럼(lprice, title, productId 등)이 없으면 경고 출력 후 가능한 한 진행(해당 단계만 스킵).
- 빈 DataFrame이 들어오면 그대로 빈 DataFrame 반환.

실행 환경: Python 3.11, venv, pandas>=2.2. 코드만, 한국어 주석 최소.
```

---

## 4. 시각화 모듈 — charts.py

```text
Python 모듈 `examples/ch13/price_compare/charts.py`를 만들어 줘. 목적: 정제된 상품 DataFrame과 몰별 요약 DataFrame을 Plotly 차트로 변환하는 함수 모음.

요구사항:
1. 라이브러리: `plotly.express as px`, `plotly.graph_objects as go`, `pandas`.
2. 상단에 팔레트 상수:
   `PALETTE = ["#00b894","#6c5ce7","#fdcb6e","#e17055","#74b9ff","#a29bfe","#b2bec3"]`
3. 함수 4개, 모두 `plotly.graph_objs.Figure` 반환:
   - `price_hist(df) -> Figure`: `px.histogram(df, x="price_low", nbins=30, title="가격 분포", color_discrete_sequence=[PALETTE[0]])`.
   - `mall_avg_bar(summary, top_n=10) -> Figure`: `summary.head(top_n).reset_index()`에서 `avg` 오름차순으로 정렬한 뒤 가로 막대. 제목 `f"몰별 평균가 TOP {top_n}"`, `PALETTE[1]` 색. x축 "평균가(원)", y축 빈 문자열.
   - `brand_treemap(df, top_n=15) -> Figure`: `df["brand"].value_counts().head(top_n)`을 `brand/count` DataFrame으로 변환해 `px.treemap(path=["brand"], values="count", color="count", color_continuous_scale="Teal")`. 제목 `f"브랜드 비중 TOP {top_n}"`.
   - `keyword_box(df) -> Figure`: `px.box(df, x="keyword", y="price_low", title="키워드별 가격 분포", color_discrete_sequence=[PALETTE[2]])`.
4. 모든 함수는 빈 DataFrame이 들어오면 빈 `go.Figure()`에 annotation으로 "데이터 없음"을 표시해 반환.

에러 처리:
- 필수 컬럼(`price_low`, `brand`, `mall`, `keyword`) 누락 시 ValueError 대신 빈 Figure 반환 + 경고 print.

실행 환경: Python 3.11, venv. 코드만, 한국어 주석 최소.
```

---

## 5. Streamlit UI — app.py

```text
Streamlit 앱 `examples/ch13/price_compare/app.py`를 만들어 줘. 목적: 키워드 입력 → 네이버 쇼핑 수집(`collect.fetch_many`) → 정제(`process.clean`) → 집계(`process.summarize_by_mall`, `top_cheapest`) → 시각화(`charts.*`)까지 이어지는 상품 가격 비교 분석 대시보드.

가정(이미 존재):
- `collect.py`: `fetch_many(keywords: list[str], each: int) -> pd.DataFrame`
- `process.py`: `clean(df)`, `summarize_by_mall(df)`, `top_cheapest(df, n)`
- `charts.py`: `price_hist(df)`, `mall_avg_bar(summary, top_n)`, `brand_treemap(df, top_n)`, `keyword_box(df)`

요구사항:
1. 라이브러리: `streamlit`, `datetime`, 그리고 위의 로컬 모듈.
2. `st.set_page_config(page_title="가격 비교 분석기", layout="wide")`, `st.title("🛒 상품 가격 비교 분석기")`.
3. 사이드바:
   - `st.header("🔎 검색")`
   - `keywords_raw = st.text_area("키워드 (줄바꿈으로 여러 개)", value="무선 이어폰\n기계식 키보드\n블루투스 스피커", height=120)`
   - `each = st.slider("키워드당 수집 건수", 20, 200, 100, step=20)`
   - `run = st.button("🚀 수집 시작", type="primary", use_container_width=True)`
   - `st.divider()`, 현재 시각 `st.caption`.
4. `@st.cache_data(show_spinner=False)` 데코레이터로 `run_pipeline(keywords: tuple[str,...], each: int) -> pd.DataFrame` 구현 — 내부에서 `fetch_many` + `clean`.
5. 버튼 눌렀을 때:
   - 키워드를 줄 단위로 파싱, `tuple`로 변환.
   - `with st.spinner("네이버 쇼핑에서 수집 중...")`: `df = run_pipeline(keywords, each)`.
   - `st.session_state["df"] = df`, `st.success(f"✅ {len(df):,}건 수집·정제 완료")`.
6. `df = st.session_state.get("df")` — None이면 안내 후 `st.stop()`.
7. KPI 4카드(`st.columns(4)`): 총 상품 수, 평균 최저가, 중앙값, 몰 수.
8. 탭 4개(`st.tabs(["📊 분포", "🏬 몰 비교", "🏷 브랜드", "💰 최저가 TOP"])`):
   - 탭1: `price_hist(df)`, `keyword_box(df)` 좌우 2컬럼.
   - 탭2: `summarize_by_mall(df)`를 DataFrame으로 보여주고 `mall_avg_bar(summary, top_n=10)` 차트.
   - 탭3: `brand_treemap(df, top_n=15)`.
   - 탭4: `top_cheapest(df, n=20)`를 테이블로, CSV 다운로드 버튼 제공(utf-8-sig).
9. 모든 차트는 `use_container_width=True`.

에러 처리:
- 환경변수(`NAVER_CLIENT_ID`, `NAVER_CLIENT_SECRET`)가 없으면 `st.error` 후 `st.stop()`.
- `df`가 0행이면 각 탭에서 "데이터 없음" 표시.

실행 환경: Python 3.11, venv. `streamlit run app.py`. 코드만, 한국어 주석 최소.
```

---

