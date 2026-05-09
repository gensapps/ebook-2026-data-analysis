# ch09/ — 차트로 말하기 (matplotlib · seaborn)

본문 **Ch.9**의 정적 차트 예제.

## 파일

| 파일 | 본문 섹션 | 설명 |
|------|-----------|------|
| `first_chart.py` | 2 | 가장 짧은 한 장 (선 그래프) |
| `subplot_demo.py` | 7 | 2×2 subplot 레이아웃 |
| `books_summary.py` | 10 | `books.csv` 4패널 요약 |

## 사전

- 한글 폰트: `common/fontconf.py::setup_korean_font()` 자동 호출.
- Linux 는 `sudo apt install fonts-nanum` 필요 시 설치.
- `books_summary.py` 는 Ch.4 의 `ch04/output/books.csv` 필요 (자동 참조).

## 실행

```bash
python ch09/first_chart.py     # → ch09/output/first_chart.png
python ch09/subplot_demo.py    # → ch09/output/subplot_demo.png
python ch09/books_summary.py   # → ch09/output/books_summary.png
```

> `books_summary.py` 의 입력 CSV·출력 PNG 경로는 각각 `--csv`, `--out` 옵션으로 변경 가능.

## 필요한 키

없음.
