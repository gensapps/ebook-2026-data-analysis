# ch08_공공데이터와_API_활용 — 프롬프트 모음

## 3. 공공데이터포털 (data.go.kr) 정복

```text
Python 스크립트 `air_quality.py`를 만들어 줘. 목적: 공공데이터포털의 한국환경공단 "측정소별 실시간 측정정보 조회" API로 서울 강남구 측정소의 최근 24건 미세먼지 데이터를 받아 DataFrame으로 출력한다.

요구사항:
1. 라이브러리: `requests`, `pandas`, `python-dotenv`.
2. 환경변수: `.env`의 `PUBLIC_DATA_KEY_DECODED`(디코딩된 일반 인증키)를 `load_dotenv()`로 읽는다.
3. 엔드포인트: `http://apis.data.go.kr/B552584/ArpltnInforInqireSvc/getMsrstnAcctoRltmMesureDnsty`.
4. 쿼리 파라미터:
   - `serviceKey`: 환경변수값
   - `numOfRows`: 24
   - `pageNo`: 1
   - `stationName`: "강남구"
   - `dataTerm`: "DAILY"
   - `ver`: "1.3"
   - `returnType`: "json"  (XML 기본이지만 JSON 강제)
5. 요청: `requests.get(..., timeout=10)` → `resp.raise_for_status()` → `resp.json()`.
6. 응답 경로: `data["response"]["body"]["items"]` 리스트를 `pd.DataFrame(items)`로 변환.
7. `df[["dataTime","pm10Value","pm25Value"]].head()`를 `print`로 출력.

에러 처리:
- HTTP 오류(raise_for_status) 캐치해 메시지 출력 후 종료.
- `items` 경로가 없거나 빈 리스트면 "데이터가 없습니다." 출력 후 종료.
- `PUBLIC_DATA_KEY_DECODED` 미설정이면 안내 메시지 후 종료.

실행 환경: Python 3.11, venv. 코드만, 한국어 주석 최소.
```

---

## 4. 네이버 검색 API

```text
Python 스크립트 `naver_shopping.py`를 만들어 줘. 목적: 네이버 검색 API의 쇼핑 엔드포인트로 상품 검색 결과를 DataFrame으로 받는다.

요구사항:
1. 라이브러리: `requests`, `pandas`, `python-dotenv`.
2. 환경변수: `.env`의 `NAVER_CLIENT_ID`, `NAVER_CLIENT_SECRET`를 `load_dotenv()`로 읽는다.
3. 공통 헤더:
   - `X-Naver-Client-Id`: 환경변수 ID
   - `X-Naver-Client-Secret`: 환경변수 SECRET
4. 함수 시그니처: `search_shop(query: str, display: int = 20, start: int = 1) -> pd.DataFrame`.
5. 엔드포인트: `https://openapi.naver.com/v1/search/shop.json`.
6. 쿼리 파라미터: `query`, `display`, `start`, `sort="sim"`.
7. 요청: `requests.get(..., headers=HEADERS, params=params, timeout=10)` + `raise_for_status()`.
8. 응답의 `items` 배열을 `pd.DataFrame`으로 반환.
9. 하단에서 `search_shop("무선 이어폰", display=30)` 호출 후 `[["title","lprice","mallName","link"]].head()`를 `print`.

에러 처리:
- HTTP 오류 발생 시 메시지 출력 후 빈 DataFrame 반환.
- Client ID/SECRET 미설정 시 안내 메시지 후 종료.
- `items`가 없으면 빈 DataFrame 반환.

실행 환경: Python 3.11, venv. 코드만, 한국어 주석 최소.
```

---

## 5. 카카오 API — 지도·장소·주소

```text
Python 스크립트 `kakao_places.py`를 만들어 줘. 목적: 카카오 로컬 API의 키워드 장소 검색으로, 특정 좌표 반경 내 장소 목록을 DataFrame으로 받는다.

요구사항:
1. 라이브러리: `requests`, `pandas`, `python-dotenv`.
2. 환경변수: `.env`의 `KAKAO_REST_API_KEY`를 `load_dotenv()`로 읽는다.
3. 공통 헤더: `Authorization: f"KakaoAK {KAKAO_REST_API_KEY}"`.
4. 함수 시그니처: `search_places(query: str, x: float, y: float, radius: int = 1000) -> pd.DataFrame`.
   - `x`는 경도(longitude), `y`는 위도(latitude). 주석에 명시.
   - `radius`는 미터 단위 반경(기본 1000m).
5. 엔드포인트: `https://dapi.kakao.com/v2/local/search/keyword.json`.
6. 쿼리 파라미터: `query`, `x`, `y`, `radius`, `sort="distance"`.
7. 요청: `requests.get(..., headers=HEADERS, params=params, timeout=10)` + `raise_for_status()`.
8. 응답의 `documents` 배열을 `pd.DataFrame`으로 반환.
9. 하단에서 강남역 좌표(x=127.0276, y=37.4979)로 "편의점" 반경 500m 검색 후, `[["place_name","road_address_name","distance"]].head()`를 `print`.

에러 처리:
- HTTP 오류 메시지 출력 후 빈 DataFrame 반환.
- REST API 키 미설정 시 안내 메시지 후 종료.

실행 환경: Python 3.11, venv. 코드만, 한국어 주석 최소.
```

---

## 9. 실전 미니 프로젝트 — "강남 카페 밀집도 × 오늘 날씨"

```text
Python 스크립트 `gangnam_cafe_weather.py`를 만들어 줘. 목적: 카카오 로컬 API + 기상청 단기예보 API를 조합해 "강남역 반경 500m 카페 수 집계 + 오늘 날씨 요약"을 CSV로 저장한다.

요구사항:
1. 라이브러리: `requests`, `pandas`, 표준 `time`, `datetime`, `python-dotenv`.
2. 환경변수: `.env`에서 `KAKAO_REST_API_KEY`, `PUBLIC_DATA_KEY_DECODED`를 `load_dotenv()`로 로드.
3. 강남역 좌표: `(127.0276, 37.4979)` (경도, 위도).
4. 함수 `kakao_cafes(x, y, radius=500) -> pd.DataFrame`:
   - 엔드포인트: `https://dapi.kakao.com/v2/local/search/keyword.json`
   - 헤더: `Authorization: KakaoAK <KEY>`
   - `query="카페"`로 `page=1..3`(size=15) 반복 호출, documents가 비면 중단.
   - 호출 사이 `time.sleep(0.3)`.
   - `raise_for_status()`로 HTTP 오류 체크.
   - 최종 `pd.DataFrame(all_rows)` 반환.
5. 기상청 단기예보 호출:
   - 엔드포인트: `http://apis.data.go.kr/1360000/VilageFcstInfoService_2.0/getVilageFcst`
   - 파라미터: `serviceKey`, `pageNo=1`, `numOfRows=100`, `dataType="JSON"`, `base_date=오늘(YYYYMMDD)`, `base_time="0500"`, `nx=61`, `ny=126` (강남구 격자).
   - 응답에서 `items.item`을 DataFrame으로 만든 뒤, `category == 'TMP'`(기온), `category == 'POP'`(강수확률) 첫 행의 `fcstValue`를 추출.
6. 결과 요약:
   - 카페 수: `len(cafes)`
   - 기온·강수확률: 문자열 그대로
   - 위 세 값을 담은 한 행짜리 DataFrame을 `gangnam_today.csv`로 `utf-8-sig` 저장.
7. 진행 상황을 `print`로 각 단계마다 간단히 출력.

에러 처리:
- 각 API 호출 실패는 try/except로 잡고 메시지 출력, 해당 필드는 NA로 기록.
- 환경변수 미설정 시 안내 후 종료.

실행 환경: Python 3.11, venv. 코드만, 한국어 주석 최소.
```

---

