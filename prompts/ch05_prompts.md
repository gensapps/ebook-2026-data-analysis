# ch05_실전_스크래핑_네이버_쿠팡_옥션 — 프롬프트 모음

## 3. 네이버 — 증권 데이터 (로그인 불필요)

```text
Python 스크립트 `naver_stock.py`를 만들어 줘. 목적: 네이버 금융의 일별 시세 페이지(`https://finance.naver.com/item/sise_day.naver?code={code}&page={page}`)를 학습용 소량(기본 1페이지)으로 스크래핑해 DataFrame으로 반환한다.

요구사항:
1. 라이브러리: `requests`, `beautifulsoup4`, `pandas`, 표준 `time`. 추가 설치 최소화.
2. 함수 시그니처: `fetch_page(code: str, page: int) -> pd.DataFrame`.
3. 요청 헤더에 다음 두 개를 반드시 포함:
   - `User-Agent`: 실제 크롬 브라우저 User-Agent 문자열
   - `Referer`: `https://finance.naver.com/item/main.naver?code={code}` (해당 종목 메인 페이지)
4. `requests.get(..., timeout=10)` 후 `resp.encoding = "euc-kr"`로 설정(네이버 증권은 EUC-KR).
5. BeautifulSoup으로 `table.type2`를 찾고, `pd.read_html(str(tbl))[0]`로 파싱한 뒤 `dropna()`로 빈 행 제거.
6. 컬럼명은 `["date","close","diff","open","high","low","volume"]`로 재설정.
7. `__main__` 블록에서 종목코드 `005930`(삼성전자)의 page=1을 호출해 `head()`를 출력.
8. 한 페이지 요청 후에는 `time.sleep(1)`로 예절 대기.

주의/에러 처리:
- HTTP 비정상 응답이면 빈 DataFrame 반환.
- 학습 목적 소량(3페이지 이하) 전제. 대량 반복 호출 금지.

실행 환경: Python 3.11, venv. 코드만, 한국어 주석 최소.
```

---

## 4. 쿠팡 — 동적 페이지와 JSON API

```text
Python 스크립트 `coupang_playwright.py`를 만들어 줘. 목적: 쿠팡 검색 페이지의 동적 렌더링 결과에서 상품명 목록을 추출한다(학습 목적, 소량).

요구사항:
1. 라이브러리: `playwright` (동기 API `playwright.sync_api.sync_playwright`). 사전 `playwright install chromium` 전제.
2. 흐름:
   1) `sync_playwright()` 컨텍스트로 진입.
   2) `p.chromium.launch(headless=True)`로 브라우저 시작.
   3) 새 페이지 생성 후 `https://www.coupang.com/np/search?q=무선+이어폰`로 이동.
   4) `page.wait_for_selector("li.search-product", timeout=10_000)`으로 검색 결과 로딩 대기.
   5) `page.eval_on_selector_all("li.search-product .name", "nodes => nodes.map(n => n.innerText)")`로 상품명 배열을 가져온다.
   6) 상위 5개만 `print`하고 `browser.close()`.
3. headless 모드 기본값 True. 타임아웃 10초.
4. 에러 처리: selector 대기 타임아웃 시 메시지 출력 후 브라우저 정상 종료.
5. 학습 목적 소량 수집 — 반복/페이지네이션 금지.

실행 환경: Python 3.11, venv. 코드만 출력, 한국어 주석 최소.
```

---

## 5. 로그인이 필요한 사이트 — 세션과 쿠키

```text
Python 스크립트 `step01_login_save.py`를 만들어 줘. 목적: Playwright로 사람처럼 한 번 로그인한 뒤, 브라우저 인증 상태(쿠키·로컬스토리지 포함)를 `auth.json`에 저장해 이후 스크립트가 재사용하도록 한다.

요구사항:
1. 라이브러리: `playwright` (동기 API), `python-dotenv`.
2. 흐름:
   1) `load_dotenv()`로 `.env`에서 `MY_ID`, `MY_PW`를 읽는다.
   2) `sync_playwright()` 컨텍스트로 진입.
   3) `p.chromium.launch(headless=False)` — 사람이 화면을 보며 CAPTCHA/2차 인증을 직접 해결할 수 있어야 한다.
   4) `browser.new_context()`, `ctx.new_page()`.
   5) `https://example.com/login`로 이동.
   6) `page.fill("#username", ...)`, `page.fill("#password", ...)`, `page.click("#login-button")`로 로그인.
   7) 로그인 후 `page.wait_for_url("**/mypage**", timeout=60_000)`으로 성공 확인(타임아웃 60초 — 사람이 2차 인증할 시간 확보).
   8) `ctx.storage_state(path="auth.json")`으로 인증 상태 저장.
   9) "로그인 상태를 auth.json 으로 저장했습니다." 출력 후 `browser.close()`.
3. `auth.json` 경로는 현재 디렉토리. 보안 경고 주석 추가: 이 파일은 쿠키 포함, `.gitignore`에 등록 필수.
4. 에러 처리: 로그인 대기 타임아웃 시 예외 메시지 출력 후 정상 종료.

실행 환경: Python 3.11, venv. 코드만, 한국어 주석 최소.
```

---

## 6. 옥션·스마트스토어 — 공통 실전 팁

```text
Python 스크립트 `template.py`를 만들어 줘. 목적: 여러 키워드에 대해 동일 사이트를 반복 스크래핑하고 결과를 단일 CSV로 저장하는 실전 스크래퍼 공통 뼈대.

요구사항:
1. 라이브러리: `playwright` 동기 API, `pandas`, 표준 `time`, `random`, `json`, `pathlib.Path`.
2. 전역 준비: `OUT = Path("raw")`, `OUT.mkdir(exist_ok=True)`.
3. 함수 `scrape_one(page, keyword: str) -> list[dict]` 구현:
   1) `https://example.com/search?q={keyword}`로 이동.
   2) `.product-card` 대기 (timeout=10초).
   3) 3번 반복 스크롤: `page.mouse.wheel(0, 4000)` 후 `time.sleep(1.5)`.
   4) `.product-card` 전부 쿼리해 각 카드에서 title, price, link를 뽑아 dict 리스트로 반환.
4. 함수 `main()`:
   1) 키워드 리스트: `["무선 이어폰", "블루투스 스피커", "기계식 키보드"]`.
   2) `sync_playwright()` 컨텍스트에서 chromium headless 실행.
   3) `new_context(user_agent="Mozilla/5.0 ...", locale="ko-KR")`로 context 생성.
   4) 각 키워드마다 `scrape_one` 호출, `print(f"{kw}: {len(rows)}건")`, 결과에 `keyword` 컬럼을 붙여 누적.
   5) 키워드 사이에 `time.sleep(random.uniform(2.0, 4.0))`로 사람같은 랜덤 딜레이.
   6) 종료 후 브라우저 close.
5. 누적된 결과를 `pd.DataFrame(...).to_csv(OUT/"products.csv", index=False, encoding="utf-8-sig")`로 저장.
6. `if __name__ == "__main__": main()` 엔트리포인트.

에러 처리:
- 카드 selector 대기 타임아웃이면 빈 리스트 반환 후 다음 키워드로 진행.
- 요소가 None일 때 AttributeError 방지(try/except 또는 존재 확인).

실행 환경: Python 3.11, venv, playwright chromium 설치 전제. 코드만, 한국어 주석 최소.
```

---

