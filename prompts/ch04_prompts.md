# ch04_첫_스크래핑_연습장에서_시작하기 — 프롬프트 모음

## 8. 전체 완성 코드

```text
Python 스크립트 `scraper.py`를 만들어 줘. 목적: https://books.toscrape.com/ 의 1~50페이지를 순회하며 책 1000권의 제목·가격·평점·상세 링크를 수집하고 `books.csv`로 저장한다.

요구사항:
1. 사용 라이브러리: `requests`, `beautifulsoup4`, 표준 라이브러리 `csv`, `time`, `urllib.robotparser.RobotFileParser`.
2. 시작 시 `https://books.toscrape.com/robots.txt`를 읽어 `RobotFileParser`로 파싱한다. `crawl_delay("*")`를 읽어 값이 있으면 그 값을, 없으면 기본 1.0초를 페이지 사이 `time.sleep` 지연으로 사용한다.
3. 각 요청마다 `rp.can_fetch("*", url)`로 허용 여부를 확인하고 차단된 URL은 건너뛴다.
4. HTTP 요청에는 `User-Agent` 헤더를 넣고 `timeout=10`초. 200이 아니면 스킵.
5. 페이지 URL 패턴: `https://books.toscrape.com/catalogue/page-{n}.html`, n은 1~50.
6. 각 페이지의 `article.product_pod` 카드에서 다음 필드를 추출:
   - `title`: `h3 a`의 `title` 속성
   - `price`: `.price_color`의 텍스트(파운드 기호 포함 그대로)
   - `rating`: `.star-rating`의 두 번째 class(`One`~`Five`)를 1~5 숫자로 변환
   - `link`: `h3 a` href의 절대 URL(루트 + `catalogue/` + href)
7. 최종 결과를 `books.csv`에 `utf-8-sig`(BOM) 인코딩, `newline=""`로 저장. 필드 순서: title,price,rating,link. `csv.DictWriter` 사용.
8. 수집 완료 후 "완료: N권 → books.csv" 형식으로 출력.
9. 에러 처리: HTTP 비정상 응답은 스킵하고 진행, 네트워크 예외는 메시지만 출력하고 다음 페이지로.

실행 환경: Python 3.11, venv 활성화. 코드만 답변(설명문 금지), 주석은 한국어로 핵심만.
```

---

