# 바이브코딩으로 시작하는 데이터 분석과 시각화 — 예제 코드 & 프롬프트

이 리포지토리는 도서 **「바이브코딩으로 시작하는 데이터 분석과 시각화」**(박수현, 2026)의 **예제 코드 완전판**과 **AI 프롬프트 모음**입니다.

- `examples/` — 본문에 등장하는 모든 실행 가능한 코드
- `prompts/` — 본문의 💬 코드 생성 프롬프트를 챕터별로 모아놓은 파일

---

## 1. 빠른 시작 (Quick Start)

### 1.1 가상환경 생성

```bash
# Python 3.11+ 필요
python -m venv .venv

# 활성화 (macOS / Linux)
source .venv/bin/activate
# 활성화 (Windows PowerShell)
.venv\Scripts\Activate.ps1
```

### 1.2 의존성 설치

```bash
cd examples
pip install -r requirements.txt

# Ch.5 동적 스크래핑 예제용 (선택)
playwright install chromium
```

### 1.3 API 키 설정

```bash
cp examples/.env.example examples/.env
# 에디터로 .env 열어서 가진 키만 채우세요.
# 모든 키가 필요한 건 아니에요 — 챕터별로 다릅니다.
```

### 1.4 챕터별 실행

각 `examples/chNN/` 폴더에 `README.md`가 있어서 필요한 키와 실행 방법을 안내합니다.

```bash
# 예: Ch.2 첫 AI 호출
python examples/ch02/hello_gemini.py

# 예: Ch.4 스크래핑
python examples/ch04/scraper.py

# 예: Ch.10 Streamlit 대시보드
cd examples/ch10/books_dashboard
streamlit run app.py
```

---

## 2. 디렉토리 구조

```
├── README.md                        # 이 문서
│
├── examples/                        # 실행 가능한 예제 코드
│   ├── README.md                    # examples 상세 안내
│   ├── requirements.txt             # 전체 공통 의존성
│   ├── .env.example                 # 모든 API 키 템플릿
│   ├── common/                      # 공용 유틸 (한글 폰트, env 로더)
│   ├── ch02/                        # 첫 AI 호출, 가상환경 점검
│   ├── ch03/                        # 개발자 도구 실습 가이드 (코드 없음)
│   ├── ch04/                        # books.toscrape.com 스크래핑
│   ├── ch05/                        # 네이버/쿠팡 실전 스크래핑
│   ├── ch06/                        # pandas 실전
│   ├── ch07/                        # LLM 기반 한국어 텍스트 분석
│   ├── ch08/                        # 공공데이터·네이버·카카오·기상청 API
│   ├── ch09/                        # matplotlib · seaborn
│   ├── ch10/                        # Plotly · Streamlit 대시보드
│   ├── ch11/                        # 감성분석 파이프라인
│   ├── ch12/                        # 시계열·주식 (pykrx·yfinance)
│   ├── ch13/price_compare/          # 프로젝트1: 상품 가격 비교 분석기
│   └── ch14/review_sentiment/       # 프로젝트2: 리뷰 감성분석 대시보드
│
└── prompts/                         # AI 코드 생성 프롬프트
    ├── ch02_prompts.md              # 도구 세팅 · 첫 AI 호출
    ├── ch04_prompts.md              # 첫 스크래핑 연습
    ├── ch05_prompts.md              # 실전 스크래핑 (네이버·쿠팡·옥션)
    ├── ch06_prompts.md              # pandas 데이터 정리
    ├── ch07_prompts.md              # 한국어 텍스트 전처리 · NLP
    ├── ch08_prompts.md              # 공공데이터 · API 활용
    ├── ch09_prompts.md              # matplotlib · seaborn 차트
    ├── ch10_prompts.md              # Plotly · Streamlit 대시보드
    ├── ch11_prompts.md              # 텍스트 분석 · 감성분석
    ├── ch12_prompts.md              # 시계열 · 주식 분석
    ├── ch13_prompts.md              # 프로젝트1: 가격 비교 분석기
    └── ch14_prompts.md              # 프로젝트2: 리뷰 감성분석 대시보드
```

---

## 3. 챕터별 요약

| 챕터 | 주제 | 예제 | 프롬프트 | 필요한 키 |
|------|------|:----:|:-------:|----------|
| Ch.2 | 도구 세팅, 첫 AI 호출 | ✅ | ✅ | `GEMINI_API_KEY` 또는 `OPENAI_API_KEY` |
| Ch.3 | F12 개발자 도구 실습 (브라우저만) | ✅ | — | 없음 |
| Ch.4 | 정적 페이지 스크래핑 | ✅ | ✅ | 없음 |
| Ch.5 | 실전 스크래핑 (로그인·동적) | ✅ | ✅ | 없음 |
| Ch.6 | pandas 탐색 | ✅ | ✅ | 없음 |
| Ch.7 | LLM으로 리뷰 분석 | ✅ | ✅ | `OPENAI_API_KEY` |
| Ch.8 | 공공/네이버/카카오/기상청 API | ✅ | ✅ | `PUBLIC_DATA_KEY_DECODED`, `NAVER_CLIENT_ID/SECRET`, `KAKAO_REST_API_KEY` |
| Ch.9 | 정적 차트 (matplotlib·seaborn) | ✅ | ✅ | 없음 |
| Ch.10 | 인터랙티브 차트·대시보드 | ✅ | ✅ | 없음 |
| Ch.11 | 감성분석 대시보드 | ✅ | ✅ | `OPENAI_API_KEY` |
| Ch.12 | 시계열·주식 | ✅ | ✅ | 없음 (무료 API) |
| Ch.13 | 프로젝트1: 가격 비교 분석기 | ✅ | ✅ | `NAVER_CLIENT_ID/SECRET` |
| Ch.14 | 프로젝트2: 리뷰 감성분석 | ✅ | ✅ | `OPENAI_API_KEY` |

---

## 4. 프롬프트 사용법

`prompts/` 디렉토리에는 본문에서 💬 아이콘과 함께 등장하는 **AI 코드 생성 프롬프트**가 챕터별로 정리되어 있습니다.

### 활용 방법

1. **복사-붙여넣기**: 프롬프트를 ChatGPT, Claude, Gemini 등 AI 도구에 그대로 붙여넣으면 실행 가능한 코드를 생성합니다.
2. **커스터마이즈**: 프롬프트의 요구사항을 수정하여 자신만의 버전을 만들어 보세요.
3. **학습 참고**: AI에게 어떻게 지시해야 원하는 코드를 얻을 수 있는지, 프롬프트 엔지니어링의 좋은 예시로 활용할 수 있습니다.

### 프롬프트 구조

각 프롬프트 파일은 다음과 같은 형식입니다:

```markdown
# chNN_챕터_제목 — 프롬프트 모음

## 섹션 번호. 섹션 제목

​```text
실제 AI에게 전달할 프롬프트 내용...
​```
```

### 프롬프트 하이라이트

| 프롬프트 파일 | 주요 내용 | 프롬프트 수 |
|--------------|----------|:-----------:|
| `ch02_prompts.md` | Gemini/OpenAI 첫 호출 스크립트 | 2 |
| `ch04_prompts.md` | books.toscrape.com 전체 스크래퍼 | 1 |
| `ch05_prompts.md` | 네이버 증권, 쿠팡 동적, 로그인 세션, 공통 뼈대 | 4 |
| `ch06_prompts.md` | books.csv pandas 탐색 | 1 |
| `ch07_prompts.md` | LLM 감성분석, 키워드, 리뷰 요약, 워드클라우드 | 4 |
| `ch08_prompts.md` | 공공데이터, 네이버 뉴스, 카카오 맵, 기상청, 매시업 | 5 |
| `ch09_prompts.md` | 2x2 서브플롯 요약 차트 | 1 |
| `ch10_prompts.md` | Plotly 인터랙티브, Streamlit 대시보드 | 2 |
| `ch11_prompts.md` | 감성사전, LLM 감성분석, 토픽모델링, 종합 파이프라인 | 4 |
| `ch12_prompts.md` | 주가 수집, 볼린저밴드/RSI, 상관분석, 종합 대시보드 | 4 |
| `ch13_prompts.md` | 수집/분석/시각화/Streamlit 모듈 (가격 비교) | 4 |
| `ch14_prompts.md` | 수집/LLM 전처리/분석/대시보드/배포 (감성분석) | 4 |

---

## 5. 공용 유틸 — `examples/common/`

- `common/fontconf.py`: OS별 한글 폰트 자동 설정 (Ch.9 이후 모든 차트 스크립트가 import).
- `common/env.py`: `.env` 로더 래퍼 (프로젝트 루트의 `.env`를 안전하게 찾음).

```python
# 사용 예
from common.fontconf import setup_korean_font
setup_korean_font()

from common.env import load_env, get_key
load_env()
key = get_key("OPENAI_API_KEY")  # 없으면 친절한 에러 메시지
```

> Python이 `common` 모듈을 찾으려면 `examples/` 디렉토리에서 스크립트를 실행하거나, `sys.path`에 추가가 필요합니다. 각 챕터 스크립트는 상대 경로로 처리합니다.

---

## 6. 자주 겪는 문제

| 증상 | 해결 |
|------|------|
| `ModuleNotFoundError: openai` | `pip install -r examples/requirements.txt` |
| `AuthenticationError: Invalid API key` | `.env`의 키 양쪽 공백·따옴표 제거 |
| `한글이 □로 나옴` (차트) | `common/fontconf.py`의 `setup_korean_font()` 호출, 리눅스는 `sudo apt install fonts-nanum` |
| Playwright가 실행 안 됨 | `playwright install chromium` 1회 실행 |
| Streamlit 포트 충돌 | `streamlit run app.py --server.port 8502` |

---

## 7. 라이선스와 저작권

- **저자**: 박수현
- **발행**: 2026년
- **용도**: 교육 목적으로 자유 사용 허용 (학습, 수업, 개인 포트폴리오). 상업적 재배포는 별도 문의.
- **API 키**: 예제 코드에 **키 하드코딩 금지**. 모든 호출은 `.env`로 관리.
- **스크래핑**: `robots.txt`·이용약관을 존중하는 범위 내에서만 실행. 대량 수집·서버 방해 금지.

질문·피드백: GitHub Issues를 이용해 주세요.
