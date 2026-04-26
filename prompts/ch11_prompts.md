# ch11_텍스트_분석과_감성분석 — 프롬프트 모음

## 2. 두 가지 접근 — 감성사전 vs LLM

```text
Python 스크립트 `llm_sentiment.py`를 만들어 줘. 목적: 한국어 리뷰 한 건의 감성·측면별 평가·칭찬/불만 키워드를 OpenAI LLM에 JSON으로 요청해 dict로 반환한다.

요구사항:
1. 라이브러리: `openai`, `python-dotenv`, 표준 `json`.
2. 환경변수: `.env`의 `OPENAI_API_KEY`를 `load_dotenv()`로 읽고 `OpenAI` 클라이언트 생성.
3. 함수 시그니처: `sentiment_of(text: str) -> dict`.
4. 모델: `gpt-4o-mini`, `response_format={"type": "json_object"}`.
5. 메시지 구성:
   - system: "한국어 리뷰의 감성을 분석한다. JSON만 반환한다."
   - user: 리뷰 본문 + 다음 JSON 스키마로 응답하라는 지시. 스키마 그대로 포함:
     ```
     {
       "sentiment": "positive|negative|neutral",
       "score": -1.0 ~ 1.0 사이 실수,
       "aspects": {
         "delivery": "positive|negative|neutral|not_mentioned",
         "quality":  "positive|negative|neutral|not_mentioned",
         "price":    "positive|negative|neutral|not_mentioned",
         "service":  "positive|negative|neutral|not_mentioned"
       },
       "praise": [핵심 칭찬 키워드],
       "complaint": [핵심 불만 키워드]
     }
     ```
6. 반환: `json.loads(resp.choices[0].message.content)`.
7. 파일 하단에서 예시 리뷰로 호출 후 결과 `print`.

에러 처리:
- JSON 파싱 실패 시 기본 구조(모든 필드를 neutral/not_mentioned, score=0.0, praise=[], complaint=[])로 반환 + 오류 메시지 출력.
- API 실패 시 동일한 기본 구조 반환.

실행 환경: Python 3.11, venv. 코드만, 한국어 주석 최소.
```

---

## 4. 키워드 · 토픽 뽑기 — "사람들이 뭘 많이 말하나"

```text
Python 함수 `topic_summary(reviews: list[str]) -> dict`를 만들어 줘. 목적: 한국어 리뷰 목록을 LLM에 주고 칭찬/불만 주제를 키워드+언급수+예시로 요약한 JSON을 받는다.

요구사항:
1. 라이브러리: `openai`, 표준 `json`. 같은 파일 상단에서 `OpenAI` 클라이언트 `client` 및 `load_dotenv`로 API 키 로드 전제.
2. 모델: `gpt-4o-mini`, `response_format={"type": "json_object"}`.
3. 입력 리뷰 리스트를 `"- ..."` 불릿 형태로 합쳐 하나의 문자열로 만든다.
4. 메시지 구성:
   - system: "쇼핑몰 리뷰 목록을 주제별로 요약한다. JSON만 반환한다."
   - user: 리뷰 목록 + 다음 스키마로 응답하라는 지시:
     ```
     {
       "top_praise": [{"keyword": str, "count": int, "examples": [str]}]   // 최대 5개
       "top_complaint": [{"keyword": str, "count": int, "examples": [str]}] // 최대 5개
     }
     ```
5. 반환: `json.loads(resp.choices[0].message.content)`.
6. 권장 배치 크기 50건 이하. 큰 입력은 호출 측에서 쪼개 호출한다는 주석 포함.

에러 처리:
- JSON 파싱 실패 시 `{"top_praise": [], "top_complaint": []}` 반환 + 오류 메시지 출력.
- API 실패 시 동일 기본값 반환.

실행 환경: Python 3.11, venv. 코드만, 한국어 주석 최소.
```

---

## 7. 미니 대시보드 — "감성 모니터"

```text
Streamlit 앱 `examples/ch11/sentiment_dashboard/app.py`를 만들어 줘. 목적: 사전 분석된 리뷰 CSV(`analyzed_reviews.csv`)로 기간·제품 필터, 감성 KPI, 월별 트렌드, 측면 히트맵까지 한 번에 보여 주는 감성 모니터 대시보드.

입력 CSV(`analyzed_reviews.csv`, utf-8-sig) 컬럼:
- `id`, `product`, `date`(YYYY-MM-DD), `text`, `sentiment`(positive|negative|neutral), `score`(-1~1), `aspects`(JSON 문자열), `praise`, `complaint`

요구사항:
1. 라이브러리: `streamlit`, `pandas`, `plotly.express`.
2. `st.set_page_config(page_title="감성 모니터", layout="wide")`, `st.title("🫶 리뷰 감성 모니터")`.
3. `@st.cache_data`로 감싼 `load_analyzed()`에서 CSV 로드 + `df["date"] = pd.to_datetime(df["date"])`.
4. 사이드바:
   - 제품 셀렉트박스: "전체" + 정렬된 제품 목록.
   - 기간 입력: `st.date_input("기간", value=(df.date.min(), df.date.max()))`.
5. 필터 적용: 기간, 제품(전체가 아니면). 결과 `view`.
6. KPI 3개(`st.columns(3)`): 리뷰 수, 긍정 비율(%), 부정 비율(%). 형식은 소수점 1자리.
7. 월별 트렌드:
   - `view["ym"] = view["date"].dt.to_period("M").astype(str)`.
   - 월·감성별 건수 → 행 합으로 나눠 퍼센트.
   - `px.area`로 월별 감성 비율 누적 영역 차트. color_discrete_map은 positive=#00b894, negative=#e17055, neutral=#b2bec3.
   - `st.plotly_chart(..., use_container_width=True)`.
8. (선택) 측면별 요약: `aspects` JSON을 파싱해 delivery/quality/price/service의 긍정/부정 비율을 `px.bar`로 표시.
9. 하단에 `st.dataframe(view[["date","product","sentiment","score","text"]].sort_values("date", ascending=False))`.

에러 처리:
- CSV 없으면 `st.error("analyzed_reviews.csv를 먼저 준비하세요.")` + `st.stop()`.
- 필터 결과 0행이면 KPI는 0/0.0% 표시, 차트는 "데이터 없음" 메시지.

실행 환경: Python 3.11, venv. `streamlit run app.py`. 코드만, 한국어 주석 최소.
```

---

