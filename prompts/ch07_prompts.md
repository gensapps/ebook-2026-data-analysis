# ch07_텍스트_데이터_전처리와_한국어_NLP — 프롬프트 모음

## 6. LLM으로 한국어 텍스트 다루기 (이 챕터의 본론)

```text
Python 스크립트 `llm_analyze.py`를 만들어 줘. 목적: 한국어 상품 리뷰 한 건을 OpenAI LLM에 보내 감성·칭찬 포인트·아쉬운 점·별점 추정을 텍스트 리포트로 받는다.

요구사항:
1. 라이브러리: `openai`, `python-dotenv`.
2. 환경변수: 프로젝트 루트 `.env`의 `OPENAI_API_KEY`를 `load_dotenv()`로 읽는다.
3. 함수 시그니처: `analyze_review(review: str) -> str`.
4. 모델: `gpt-4o-mini`, `chat.completions.create` 사용.
5. 메시지 구성:
   - system: "너는 한국어 리뷰 분석가다."
   - user: 리뷰 본문을 `---` 구분자 사이에 넣고, 출력 형식을 불릿으로 명시:
     - 감성: 긍정/부정/중립
     - 칭찬 포인트 (없으면 '없음'):
     - 아쉬운 점 (없으면 '없음'):
     - 별점 추정 (1~5):
6. 함수는 `resp.choices[0].message.content` 문자열을 반환.
7. 파일 하단에서 예시 리뷰 한 건으로 `analyze_review(...)`를 호출하고 결과를 `print`.

에러 처리:
- API 호출 실패 시 예외 메시지 출력 후 빈 문자열 반환.
- `OPENAI_API_KEY`가 없으면 안내 메시지 후 종료.

실행 환경: Python 3.11, venv. 코드만, 한국어 주석 최소.
```

---

## 6. LLM으로 한국어 텍스트 다루기 (이 챕터의 본론)

```text
Python 함수 `analyze_json(review: str) -> dict`를 만들어 줘. 목적: 한국어 리뷰 한 건을 OpenAI LLM에 보내 JSON 객체로 결과를 받아 dict로 파싱한다.

요구사항:
1. 라이브러리: `openai`, 표준 `json`. 같은 파일 상단에서 `python-dotenv`로 `OPENAI_API_KEY` 로드, `OpenAI` 클라이언트 `client` 생성 전제.
2. 모델: `gpt-4o-mini`.
3. `chat.completions.create` 호출 시 `response_format={"type": "json_object"}` 옵션으로 JSON 강제.
4. 메시지 구성:
   - system: "너는 한국어 리뷰 분석가다. JSON으로만 답한다."
   - user: 리뷰 본문 + 다음 형식의 JSON 객체로만 응답하라는 지시:
     ```
     {
       "sentiment": "positive|negative|neutral",
       "praise": ["키워드1","키워드2"],
       "complaint": ["키워드1","키워드2"],
       "stars": 1~5 정수
     }
     ```
5. 반환: `json.loads(resp.choices[0].message.content)`.
6. 하단에서 예시 리뷰로 호출 후 `sentiment`, `praise` 키를 `print`.

에러 처리:
- `json.loads` 실패 시 `{"sentiment": "neutral", "praise": [], "complaint": [], "stars": 3}` 기본값 반환 + 오류 메시지 출력.
- API 호출 실패 시 동일한 기본값 반환.

실행 환경: Python 3.11, venv. 코드만, 한국어 주석 최소.
```

---

## 6. LLM으로 한국어 텍스트 다루기 (이 챕터의 본론)

```text
Python 함수 `analyze_batch(reviews: list[str]) -> list[dict]`를 만들어 줘. 목적: 여러 한국어 리뷰를 한 번의 LLM 호출로 묶어 감성·별점을 받는다(비용·속도 최적화).

요구사항:
1. 라이브러리: `openai`, 표준 `json`. `OpenAI` 클라이언트 `client` 전역 준비 전제(같은 파일 상단).
2. 모델: `gpt-4o-mini`, `response_format={"type": "json_object"}`.
3. 입력 리뷰 리스트를 "1. ...", "2. ..." 형태로 번호 매겨 하나의 문자열로 합친다.
4. 메시지 구성:
   - system: "JSON 배열로만 답한다."
   - user: 번호 매긴 리뷰 목록 + "각 리뷰에 대해 {\"idx\": 1~N, \"sentiment\": \"positive|negative|neutral\", \"stars\": 1~5} 객체를 만들어 **배열**로 반환해라." 지시. 예시 응답도 포함.
5. 반환: `json.loads(resp.choices[0].message.content)` — 이 결과는 dict가 아니라 리스트여야 한다. 응답 JSON이 최상위 key로 감싸져 있을 수 있으니, 리스트가 아니면 내부 배열 값을 찾아 반환하는 방어 코드 포함.
6. 권장 배치 크기는 10~20건. 입력 크기 제한 없음(호출 측 책임).

에러 처리:
- JSON 파싱 실패 시 각 리뷰마다 `{"idx": i, "sentiment": "neutral", "stars": 3}` 기본값 리스트 반환.
- API 실패 시에도 동일 기본값 리스트 반환 + 오류 메시지 출력.

실행 환경: Python 3.11, venv. 코드만, 한국어 주석 최소.
```

---

## 7. 워드클라우드 — 시각적 요약

```text
Python 스크립트 `wordcloud_demo.py`를 만들어 줘. 목적: 앞에서 만든 긍정 키워드 카운트(`pos_words: collections.Counter` 또는 dict)를 이용해 한글 워드클라우드를 그려 PNG로 저장한다.

요구사항:
1. 라이브러리: `wordcloud`, `matplotlib`.
2. 한글 폰트 경로 변수 `FONT`를 상단에 선언하고 macOS/Windows 각각 주석으로 예시 표기:
   - macOS: `/System/Library/Fonts/AppleSDGothicNeo.ttc`
   - Windows: `C:/Windows/Fonts/malgun.ttf`
3. `WordCloud` 생성자 옵션:
   - `font_path=FONT`
   - `background_color="white"`
   - `width=1200, height=700`
   - `colormap="viridis"`
4. `.generate_from_frequencies(dict(pos_words))`로 빈도 기반 생성.
5. `plt.figure(figsize=(12, 7))` → `plt.imshow(wc, interpolation="bilinear")` → `plt.axis("off")` → `plt.savefig("wc_positive.png", dpi=150)`.
6. 파일 내에 `pos_words`가 없을 때를 대비해, 데모용 Counter 몇 개(가성비:120, 배송:98 등)를 `if __name__ == "__main__":` 블록에서 준비해 실행 가능하게 한다.

에러 처리:
- 지정한 폰트 경로가 없으면 안내 메시지 출력 후 종료.
- 빈도 dict가 비어 있으면 "시각화할 단어가 없습니다." 출력 후 종료.

실행 환경: Python 3.11, venv. 코드만, 한국어 주석 최소.
```

---

