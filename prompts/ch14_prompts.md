# ch14_프로젝트2_리뷰_감성분석_대시보드 — 프롬프트 모음

## 3. LLM 전처리 파이프라인

```text
Python 모듈 `examples/ch14/review_sentiment/analyze.py`의 단건 분석 함수 `analyze_one`을 만들어 줘. 목적: 한국어 쇼핑 리뷰 한 건을 OpenAI LLM(JSON 모드)으로 분석해 전반 감성·측면별 감성·칭찬/불만 키워드를 dict로 반환.

요구사항:
1. 라이브러리: `openai`, `python-dotenv`, 표준 `os`, `json`, `time`.
2. `.env`의 `OPENAI_API_KEY`를 `load_dotenv()`로 로드, `OpenAI` 클라이언트 `client` 생성.
3. 상단에 SYSTEM 프롬프트 상수:
   ```
   너는 한국어 쇼핑 리뷰 분석가다. 응답은 JSON만.
   주어진 리뷰에 대해 전반 감성, 측면별(배송/품질/가격/서비스) 감성, 칭찬/불만 키워드를 분석한다.
   - 'neutral'과 'not_mentioned'를 구분하라.
   - 구어체, 이모티콘(~;;, ㅜㅜ)도 감정 신호로 해석.
   ```
4. USER_TPL 상수: 리뷰를 `{review}`로 받는 f-string 템플릿. 스키마(sentiment/score/aspects{delivery,quality,price,service}/praise/complaint)를 그대로 포함.
5. 함수 시그니처: `analyze_one(review: str, model: str = "gpt-4o-mini") -> dict`.
6. 호출 파라미터: `response_format={"type": "json_object"}`, `temperature=0`.
7. 반환: `json.loads(resp.choices[0].message.content)`.

에러 처리:
- JSON 파싱 실패 시 `{"sentiment":"neutral","score":0.0,"aspects":{...not_mentioned},"praise":[],"complaint":[]}` 기본값 반환.
- API 호출 실패 시 동일한 기본값 반환 + 오류 메시지 출력.

실행 환경: Python 3.11, venv. 코드만, 한국어 주석 최소.
```

---

## 3. LLM 전처리 파이프라인

```text
같은 `analyze.py`에 배치 함수 `analyze_batch(reviews: list[str]) -> list[dict]`를 추가해 줘. 목적: 여러 리뷰를 한 번의 LLM 호출로 처리해 속도·비용을 줄인다.

요구사항:
1. 리뷰 리스트를 `"1. ...\n2. ..."` 형식으로 번호 매긴 단일 문자열 `numbered`로 합친다.
2. 상단에 BATCH_TPL 상수:
   ```
   아래 리뷰들 각각을 위와 동일한 스키마로 분석해
   [{"idx": 1, ...}, ...] 형태의 JSON 배열로 돌려주세요.

   리뷰:
   {numbered}
   ```
3. 호출: `client.chat.completions.create(model="gpt-4o-mini", messages=[{system:SYSTEM},{user:BATCH_TPL.format(numbered=numbered)}], response_format={"type": "json_object"}, temperature=0)`.
4. JSON 파싱: `data = json.loads(resp.choices[0].message.content)`. 응답 JSON이 배열 직접이 아니라 최상위 key(`items`, `results` 등)로 감싸져 올 수 있다. 다음 순서로 리스트를 추출한다:
   - `data.get("items")`
   - 없으면 `data.get("results")`
   - 그래도 없으면 `list(data.values())[0]` (첫 value가 배열이라고 가정)
5. 반환 타입은 `list[dict]`, 각 dict는 `analyze_one`과 동일한 스키마 + `idx` 포함.

에러 처리:
- JSON 파싱 실패 시 각 입력 리뷰마다 기본 dict(neutral/not_mentioned)로 채운 리스트 반환.
- API 호출 실패 시 동일 기본값 리스트 반환 + 오류 메시지 출력.

실행 환경: Python 3.11, venv. 코드만, 한국어 주석 최소.
```

---

## 3. LLM 전처리 파이프라인

```text
같은 `analyze.py`에 `run_pipeline(raw_csv: str = "data/reviews_raw.csv", batch_size: int = 10) -> pd.DataFrame`을 추가해 줘. 목적: 원본 리뷰 CSV를 batch_size 단위로 LLM 분석하고 결과를 캐시 CSV에 누적 저장. 이미 분석된 id는 건너뛴다.

요구사항:
1. 라이브러리: `pandas`, `tqdm`, 표준 `pathlib.Path`, `json`, `time`. `analyze_batch`는 같은 파일에 존재.
2. 입력 CSV 컬럼: `id, product, date, text` (최소).
3. 캐시 경로: `CACHE = Path("cache/analyzed_reviews.csv")`. 파일 상단에서 `CACHE.parent.mkdir(parents=True, exist_ok=True)`.
4. 동작:
   1) `df = pd.read_csv(raw_csv)`.
   2) `CACHE`가 있으면 `done = pd.read_csv(CACHE)` → `df = df[~df["id"].isin(done["id"])]`. 콘솔에 "캐시 N건 존재, 추가 분석 대상 M건" 출력. 없으면 `done = pd.DataFrame()`.
   3) `tqdm(range(0, len(df), batch_size))` 루프로 chunk 처리. 각 chunk에 대해:
      - `parsed = analyze_batch(chunk["text"].tolist())` (실패 시 except로 잡아 `print(f"[skip] batch {i}: {e}")` + `time.sleep(2)` 후 계속).
      - 각 parsed[j] 결과에 원본의 id/product/date/text를 병합해 results에 append. 병합 컬럼: sentiment, score, aspects, praise, complaint.
   4) `new_df = pd.DataFrame(results)`.
   5) `aspects`, `praise`, `complaint`는 `json.dumps(ensure_ascii=False)`로 문자열 직렬화해 CSV에 저장(dict/list를 CSV에 그대로 두지 않기).
   6) `final = pd.concat([done, new_df], ignore_index=True)` → `final.to_csv(CACHE, index=False, encoding="utf-8-sig")`.
5. `final` 반환.

에러 처리:
- 입력 CSV 없으면 FileNotFoundError 메시지 후 빈 DataFrame 반환.
- 배치 실패는 스킵하되 2초 쉬고 다음 배치 진행.
- `parsed` 개수가 chunk 크기와 다르면 min으로 맞춰 매핑.

실행 환경: Python 3.11, venv. 코드만, 한국어 주석 최소.
```

---

## 4. 차트 모듈 — charts.py

```text
Python 모듈 `examples/ch14/review_sentiment/charts.py`를 만들어 줘. 목적: `run_pipeline`이 만든 `analyzed_reviews.csv`(컬럼: id, product, date, text, sentiment, score, aspects(JSON 문자열), praise(JSON 문자열), complaint(JSON 문자열))를 입력으로 받아 감성 관련 Plotly 차트를 함수로 제공.

요구사항:
1. 라이브러리: `pandas`, `plotly.express as px`, `plotly.graph_objects as go`, 표준 `json`, `collections.Counter`.
2. 상단에 공통 팔레트: `SENT_COLOR = {"positive":"#00b894", "negative":"#e17055", "neutral":"#b2bec3"}`.
3. 함수 4개(혹은 5개) 구현:
   - `sentiment_pie(df) -> Figure`: 감성 분포 파이. `df["sentiment"].value_counts()`를 `px.pie`로, `color_discrete_map=SENT_COLOR`.
   - `sentiment_trend(df) -> Figure`: 월별 감성 비율 누적 영역 차트.
     - `d["date"] = pd.to_datetime(d["date"])`, `d["ym"] = d["date"].dt.to_period("M").astype(str)`.
     - 월·감성별 건수를 피벗해 행 합으로 나눠 퍼센트, `melt` 후 `px.area`.
   - `aspect_bar(df) -> Figure`: delivery/quality/price/service 4개 측면에 대해 감성별 건수 막대(barmode="group"). `df["aspects"]`는 JSON 문자열이므로 `json.loads(a).get(asp)`로 파싱. `not_mentioned`는 제외.
   - `keyword_bars(df) -> tuple[Figure, Figure]`: 칭찬/불만 키워드 TOP10을 각각 가로 막대로. `praise`, `complaint`는 JSON 문자열 리스트이므로 `json.loads(row["praise"] or "[]")`로 파싱해 `Counter`에 누적. 반환은 (긍정#00b894, 부정#e17055) 튜플.
4. 모든 함수는 빈 DataFrame 입력 시 annotation "데이터 없음" 한 Figure만 반환.

에러 처리:
- `json.loads` 실패 행은 건너뛰기.
- 필수 컬럼(`sentiment`, `date`, `aspects`, `praise`, `complaint`) 중 하나라도 없으면 해당 차트는 빈 Figure 반환 + 경고 print.

실행 환경: Python 3.11, venv. 코드만, 한국어 주석 최소.
```

---

## 5. AI 리포트 자동 생성 — report.py

```text
Python 모듈 `examples/ch14/review_sentiment/report.py`를 만들어 줘. 목적: 분석 결과 통계 dict를 받아 경영진용 한 장짜리 마크다운 리포트를 LLM으로 자동 생성한다. 통계 계산 헬퍼 `compute_stats`도 같은 파일에 포함.

요구사항:
1. 라이브러리: `openai`, `python-dotenv`, 표준 `os`, `json`, `collections.Counter`.
2. `.env`의 `OPENAI_API_KEY`를 `load_dotenv()`로 로드, `OpenAI` 클라이언트 `client` 생성.
3. 상단에 REPORT_SYS 상수:
   ```
   너는 고객 경험 분석 전문가다. 실무자가 읽기 편한 한글 리포트를 쓴다.
   - 감정 숫자보다 '무엇이 문제인가'와 '다음에 뭘 하면 좋은가'를 강조.
   - 과장 없이 사실과 근거 중심으로.
   - 마크다운 헤더(##, ###)와 간결한 불릿.
   ```
4. USER_TPL 상수: 기간, 제품, 총 리뷰 수, 감성 분포, 측면별 부정 건수, 칭찬/불만 TOP10 키워드를 plug-in할 수 있는 f-string 템플릿. 출력 섹션 구조를 지시(## 요약 / ### 긍정 포인트 TOP3 / ### 부정 포인트 TOP3 / ### 시간적 변화와 해석 / ### 추천 조치 3가지 / ### 주의할 점).
5. 함수 `generate_report(stats: dict) -> str`:
   - 모델 `gpt-4o-mini`, `temperature=0.2`.
   - 메시지: system=REPORT_SYS, user=USER_TPL.format(**stats).
   - `resp.choices[0].message.content` 반환.
6. 함수 `compute_stats(df, start, end, products) -> dict`:
   - `total = len(df)`, `vc = df["sentiment"].value_counts()`, 비율 계산 함수 `pct`.
   - 측면별 부정 건수: delivery/quality/price/service에 대해 `json.loads(a).get(asp) == "negative"` 합.
   - 키워드: `praise`, `complaint`를 JSON 파싱해 `Counter`에 누적, `most_common(10)`을 `"- keyword (count)"` 줄로 포맷.
   - 반환 dict 키: `start, end, products(문자열), total, pos_cnt, pos_pct, neg_cnt, neg_pct, neu_cnt, neu_pct, aspects_neg, top_praise, top_complaint`.

에러 처리:
- `df`가 0행이면 모든 숫자 0, 키워드는 "- (없음)"으로 채워 템플릿이 빈 값으로도 렌더링되게.
- LLM 호출 실패 시 "리포트 생성 실패" + 예외 메시지 반환.

실행 환경: Python 3.11, venv. 코드만, 한국어 주석 최소.
```

---

## 6. 메인 대시보드 app.py

```text
Streamlit 앱 `examples/ch14/review_sentiment/app.py`를 만들어 줘. 목적: `analyze.run_pipeline`이 만든 `cache/analyzed_reviews.csv`를 읽어, 제품/기간 필터 + 감성 KPI + 분포/트렌드/키워드/AI 리포트 4개 탭으로 구성된 리뷰 감성 대시보드.

가정(이미 존재):
- `charts.py`: `sentiment_pie`, `sentiment_trend`, `aspect_bar`, `keyword_bars`
- `report.py`: `compute_stats(df, start, end, products) -> dict`, `generate_report(stats) -> str`

요구사항:
1. 라이브러리: `streamlit`, `pandas`, `datetime`, 그리고 위의 로컬 모듈.
2. `st.set_page_config(page_title="리뷰 감성 대시보드", layout="wide")`, `st.title("🫶 리뷰 감성 대시보드")`.
3. `@st.cache_data`로 `load_analyzed(path="cache/analyzed_reviews.csv")` — CSV 로드 후 `df["date"] = pd.to_datetime(df["date"])`.
4. 사이드바:
   - 제품 `st.multiselect("제품", all_products, default=all_products)`.
   - `d1 = st.date_input("시작", value=df["date"].min().date())`, `d2 = st.date_input("종료", value=df["date"].max().date())`.
5. 필터 적용: `view = df[df["product"].isin(sel_products) & (df["date"] >= pd.Timestamp(d1)) & (df["date"] <= pd.Timestamp(d2))]`.
6. KPI 4카드(`st.columns(4)`): 리뷰 수, 긍정 비율(%), 부정 비율(%), 평균 점수(score 평균, 소수 2자리).
7. 탭 4개(`st.tabs(["📊 분포","⏳ 트렌드","🔑 키워드","🧠 AI 리포트"])`):
   - 탭1: 좌 `sentiment_pie(view)`, 우 `aspect_bar(view)` (컬럼 비율 1:2).
   - 탭2: `sentiment_trend(view)` 단독.
   - 탭3: `keyword_bars(view)` 튜플을 좌(칭찬)/우(불만) 컬럼에 배치.
   - 탭4: `st.button("📝 AI 리포트 생성", type="primary")` 클릭 시 `compute_stats` → `generate_report` 호출, 결과를 `st.markdown` + `st.download_button`(`.md` 다운로드, utf-8).
8. 모든 차트는 `use_container_width=True`.

에러 처리:
- CSV 없으면 `st.error("먼저 analyze.run_pipeline()으로 분석 결과를 생성하세요.")` + `st.stop()`.
- 필터 결과 0행이면 KPI는 0/0.0%로, 탭 차트는 "데이터 없음" 메시지로 처리.

실행 환경: Python 3.11, venv. `streamlit run app.py`. 코드만, 한국어 주석 최소.
```

---

