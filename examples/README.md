# examples/ — 바이브코딩으로 시작하는 데이터 분석과 시각화

이 디렉토리는 도서 **「바이브코딩으로 시작하는 데이터 분석과 시각화」**(박수현, 2026)의 각 챕터 본문 예제 코드 **완전판**입니다.

본문에는 핵심 부분만 실려 있고, 실제 실행 가능한 전체 코드는 이 디렉토리에 있습니다.

---

## 1. 빠른 시작 (Quick Start)

### 1.1 가상환경 생성

```bash
# 이 디렉토리(examples/)에서
cd examples

# Python 3.11+ 필요
python -m venv .venv

# 활성화 (macOS / Linux)
source .venv/bin/activate
# 활성화 (Windows PowerShell)
.venv\Scripts\Activate.ps1
```

### 1.2 의존성 설치

```bash
pip install -r requirements.txt

# Ch.5 동적 스크래핑 예제용 (선택)
playwright install chromium
```

### 1.3 API 키 설정

```bash
cp .env.example .env
# 에디터로 .env 열어서 가진 키만 채우세요.
# 모든 키가 필요한 건 아니에요 — 챕터별로 다릅니다.
```

### 1.4 챕터별 실행

각 `chNN/` 폴더에 `README.md`가 있어서 필요한 키와 실행 방법을 안내합니다.

```bash
# 예: Ch.2 첫 AI 호출
python ch02/hello_gemini.py

# 예: Ch.4 스크래핑
python ch04/scraper.py

# 예: Ch.10 Streamlit 대시보드
cd ch10/books_dashboard
streamlit run app.py
```

---

## 2. 디렉토리 구조

```
examples/
├── README.md                 # 이 문서
├── requirements.txt          # 전체 공통 의존성
├── .env.example              # 모든 API 키 템플릿
├── common/                   # 공용 유틸 (한글 폰트, env 로더)
├── ch02/                     # 첫 AI 호출, 가상환경 점검
├── ch03/                     # 개발자 도구 실습 가이드 (코드 없음)
├── ch04/                     # books.toscrape.com 스크래핑
├── ch05/                     # 네이버/쿠팡 실전 스크래핑
├── ch06/                     # pandas 실전
├── ch07/                     # LLM 기반 한국어 텍스트 분석
├── ch08/                     # 공공데이터·네이버·카카오·기상청 API
├── ch09/                     # matplotlib · seaborn
├── ch10/                     # Plotly · Streamlit 대시보드
├── ch11/                     # 감성분석 파이프라인
├── ch12/                     # 시계열·주식 (pykrx·yfinance)
├── ch13/price_compare/       # 프로젝트1: 상품 가격 비교 분석기
└── ch14/review_sentiment/    # 프로젝트2: 리뷰 감성분석 대시보드
```

각 챕터 스크립트가 만들어내는 산출물(`*.png`, `*.csv` 등)은 그 챕터의 **`output/`** 하위에 떨어집니다. 자기 완결형 프로젝트(ch13/ch14) 는 자체 `data/`, `cache/`, `output/` 구조를 갖습니다. 모든 산출물은 본문 학습 결과 비교용으로 리포에 함께 커밋되어 있습니다.

---

## 3. 챕터별 목적 요약

| 폴더 | 주제 | 필요한 키 |
|------|------|----------|
| `ch02/` | 도구 세팅 확인, 첫 AI 호출 | `GEMINI_API_KEY` 또는 `OPENAI_API_KEY` |
| `ch03/` | F12 개발자 도구 실습 (브라우저만) | 없음 |
| `ch04/` | 정적 페이지 스크래핑 | 없음 |
| `ch05/` | 실전 스크래핑 (로그인·동적) | 없음 (로그인 예제는 샘플 계정) |
| `ch06/` | pandas 탐색 | 없음 (Ch.4 결과 `ch04/output/books.csv` 재사용) |
| `ch07/` | LLM으로 리뷰 분석 | `OPENAI_API_KEY` |
| `ch08/` | 공공/네이버/카카오/기상청 API | `PUBLIC_DATA_KEY_DECODED`, `NAVER_CLIENT_ID/SECRET`, `KAKAO_REST_API_KEY` |
| `ch09/` | 정적 차트 | 없음 |
| `ch10/` | 인터랙티브 차트·대시보드 | 없음 |
| `ch11/` | 감성분석 대시보드 맛보기 | `OPENAI_API_KEY` |
| `ch12/` | 시계열·주식 | 없음 (무료 API) |
| `ch13/` | 프로젝트1 | `NAVER_CLIENT_ID/SECRET` (필수), `KAKAO_REST_API_KEY` (선택) |
| `ch14/` | 프로젝트2 | `OPENAI_API_KEY` |

---

## 4. 공용 유틸 — `common/`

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

## 5. 자주 겪는 문제

| 증상 | 해결 |
|------|------|
| `ModuleNotFoundError: openai` | `pip install -r requirements.txt` |
| `AuthenticationError: Invalid API key` | `.env`의 키 양쪽 공백·따옴표 제거 |
| `한글이 □로 나옴` (차트) | `common/fontconf.py`의 `setup_korean_font()` 호출, 리눅스는 `sudo apt install fonts-nanum` |
| Playwright가 실행 안 됨 | `playwright install chromium` 1회 실행 |
| Streamlit 포트 충돌 | `streamlit run app.py --server.port 8502` |

---

## 6. 라이선스와 저작권

- **저자**: 박수현
- **발행**: 2026년
- **용도**: 교육 목적으로 자유 사용 허용 (학습, 수업, 개인 포트폴리오). 상업적 재배포는 별도 문의.
- **API 키**: 예제 코드에 **키 하드코딩 금지**. 모든 호출은 `.env`로 관리.
- **스크래핑**: `robots.txt`·이용약관을 존중하는 범위 내에서만 실행. 대량 수집·서버 방해 금지.

질문·피드백: GitHub Issues를 이용해 주세요.
