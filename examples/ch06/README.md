# ch06/ — pandas 데이터 정리의 기술

본문 **Ch.6 (pandas)**의 실전 예제.

## 파일

| 파일 | 본문 섹션 | 설명 |
|------|-----------|------|
| `analyze_books.py` | 13 | `books.csv` 전체 탐색·정제·질문 답변 |
| `explore_snippets.py` | 3, 4 | 7단계 탐색 루틴 + loc/iloc 예제 |
| `cleaning_snippets.py` | 5, 6 | 결측치·중복·타입 변환 예제 |
| `groupby_snippets.py` | 9 | groupby·agg·pivot_table 예제 |

## 사전 준비

**`ch04/output/books.csv`** 파일이 필요합니다. Ch.4 의 스크래퍼를 먼저 실행하세요.

```bash
python ch04/scraper.py            # → ch04/output/books.csv 생성
python ch06/analyze_books.py      # ch04/output/books.csv 자동 참조
```

다른 CSV로 분석하려면 `--csv 경로/파일.csv` 옵션을 사용하세요.

## 필요한 키

없음.
