# ch06_pandas_데이터_정리의_기술 — 프롬프트 모음

## 13. 실전 미니 프로젝트 — books.csv 탐색

```text
Python 스크립트 `analyze_books.py`를 만들어 줘. 목적: 현재 디렉토리의 `books.csv`(컬럼: title, price, rating, link; price는 "£12.34" 같은 문자열)를 pandas로 로드하고 구조/분포를 간단히 요약한다.

요구사항:
1. 라이브러리: `pandas>=2.2`.
2. 파일 읽기: `pd.read_csv("books.csv", encoding="utf-8-sig")`.
3. 단계별 동작:
   1) `print(df.shape, df.dtypes)`로 구조 확인.
   2) 가격 문자열에서 숫자만 추출: `df["price_num"] = df["price"].str.replace(r"[^\d.]", "", regex=True).astype(float)` (§6.1에서 배운 인코딩 아티팩트 처리).
   3) `df["rating"].value_counts().sort_index()`로 평점 분포 출력.
   4) `df["price_num"].describe()`로 가격 분포 요약 출력.
4. 출력은 모두 `print`로 찍어, 터미널에서 바로 확인 가능해야 한다.
5. 에러 처리:
   - `books.csv`가 없으면 안내 메시지와 함께 종료.
   - price 변환 시 이상값(£ 없음, 공백 등)이 있으면 `errors="coerce"` 사용은 금지하고 대신 `str.replace`로 제거 뒤 `astype(float)` 실패 시 예외 출력.
6. 0행인 경우 "데이터가 비어 있습니다." 메시지 출력 후 종료.

실행 환경: Python 3.11, venv. 코드만 답변, 한국어 주석 최소.
```

---

