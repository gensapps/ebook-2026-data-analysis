# ch04/ — 첫 스크래핑 (books.toscrape.com)

본문 **Ch.4 (첫 스크래핑)**의 단계별 스크립트와 최종 완성본.

## 파일

| 파일 | 본문 섹션 | 설명 |
|------|-----------|------|
| `step01_fetch.py` | 3.1 | requests 로 HTML 받기 |
| `step02_parse.py` | 4.1 | BeautifulSoup 첫 파싱 |
| `step03_one_card.py` | 4.2 | 카드 1개에서 4개 값 추출 |
| `step04_all_cards.py` | 4.3 | 한 페이지 20권 추출 |
| `step05_loop.py` | 5.3 | 5페이지 순회 (총 100권) |
| `step06_follow_next.py` | 5.5 | "다음 페이지" 링크 추적 |
| `step07_save_csv.py` | 6.1 | CSV 저장 (utf-8-sig) |
| `step08_robots.py` | 7.3 | robots.txt 점검 |
| `scraper.py` | 8 | 최종 완성판 — 1000권 수집 |

## 실행

```bash
# 순서대로 훑어보려면 step01 ~ step08
python ch04/step01_fetch.py
python ch04/step02_parse.py
...

# 최종 완성본 (books.csv 1000권 생성, 약 60초)
python ch04/scraper.py
```

`scraper.py` 실행 시 **`ch04/output/books.csv`** 가 만들어집니다. 이 파일은 Ch.6/9/10 의 스크립트가 자동으로 같은 경로를 참조합니다 (별도 옵션 불필요).

> 출력 경로를 바꾸려면 `python ch04/scraper.py --out 경로/파일.csv` 형태로 지정하세요.

## 필요한 키

없음. 연습용 공개 사이트입니다.

## 주의

- 실행 전 `time.sleep` 을 줄이지 마세요 (기본 1초 이상 권장).
- `books.toscrape.com` 은 **연습용**입니다. 실제 상용 사이트에서는 반드시 `robots.txt`를 확인하세요.
