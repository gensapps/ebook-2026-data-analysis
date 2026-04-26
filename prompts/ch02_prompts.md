# ch02_도구_세팅_Antigravity와_API키 — 프롬프트 모음

## 6. 첫 번째 AI 호출 — "Hello, Data World!"

```text
Python 스크립트 `hello_gemini.py`를 만들어 줘. 요구사항:

1. 프로젝트 루트의 `.env` 파일에서 `GEMINI_API_KEY` 환경 변수를 읽는다.
   - `python-dotenv` 라이브러리의 `load_dotenv()` 사용.
2. `google-genai` (google.genai) SDK로 Gemini 클라이언트를 생성한다.
   - 모델은 `gemini-2.5-flash`.
3. 프롬프트: "데이터 분석을 막 시작한 비전공자에게 짧은 응원 한 문장을 해 줘."
4. 응답 텍스트만 `print`로 출력.
5. 외부 의존성은 최소 (`google-genai`, `python-dotenv`만).
6. 파일 상단에는 한 줄짜리 한국어 설명 주석.

실행 환경: Python 3.11, venv 활성화된 상태. 코드만 제공하고 그 외 설명은 생략해 줘.
```

---

## 6. 첫 번째 AI 호출 — "Hello, Data World!"

```text
Python 스크립트 `hello_openai.py`를 만들어 줘. 요구사항:

1. 프로젝트 루트의 `.env` 파일에서 `OPENAI_API_KEY` 환경 변수를 읽는다.
   - `python-dotenv` 라이브러리의 `load_dotenv()` 사용.
2. `openai` 파이썬 SDK로 `OpenAI` 클라이언트를 생성한다.
   - 모델은 `gpt-4o-mini`.
3. `chat.completions.create`로 호출하고, 메시지는 user 역할 단일 메시지.
   - 내용: "데이터 분석에서 '결측치'가 뭔지 한 줄로 설명해 줘."
4. 응답의 `choices[0].message.content`만 `print`로 출력.
5. 외부 의존성은 최소 (`openai`, `python-dotenv`만).
6. 파일 상단에는 한 줄짜리 한국어 설명 주석.

실행 환경: Python 3.11, venv 활성화된 상태. 코드만 제공하고 그 외 설명은 생략해 줘.
```

---

