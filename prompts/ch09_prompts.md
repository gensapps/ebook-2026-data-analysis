# ch09_차트로_말하기_matplotlib과_seaborn — 프롬프트 모음

## 10. 실전 — books.csv 한 장 요약

```text
Python 스크립트 `books_summary.py`를 만들어 줘. 목적: `books.csv`(컬럼: title, price, rating, link; price는 "£12.34")에서 파생 변수 `price_num`을 만들고, 2x2 서브플롯으로 한 장짜리 데이터 요약 차트를 PNG로 저장한다.

요구사항:
1. 라이브러리: `pandas`, `matplotlib`, `seaborn`. 한글 폰트 설정 헬퍼 `fontconf.setup_korean_font()`가 같은 디렉토리에 있다고 가정하고 호출한다.
2. `sns.set_theme(style="whitegrid")` 적용.
3. 데이터 로드: `pd.read_csv("books.csv", encoding="utf-8-sig")`. `df["price_num"] = df["price"].str.replace(r"[^\d.]", "", regex=True).astype(float)` (Ch.6에서 배운 인코딩 아티팩트 처리).
4. `fig, axes = plt.subplots(2, 2, figsize=(13, 9))`.
5. 서브플롯 4장:
   - `axes[0,0]`: 평점 분포 막대 그래프. `df["rating"].value_counts().sort_index().plot(kind="bar", color="#00b894")`. 제목 "평점 분포", xlabel "평점".
   - `axes[0,1]`: 가격 히스토그램. `axes[0,1].hist(df["price_num"], bins=30, color="#6c5ce7", edgecolor="white")`. 제목 "가격 분포", xlabel "가격(£)".
   - `axes[1,0]`: 평점별 가격 박스플롯. `sns.boxplot(data=df, x="rating", y="price_num", palette="Set2")`. 제목 "평점별 가격", xlabel "평점".
   - `axes[1,1]`: 가격 vs 평점 산점도+회귀선. `sns.regplot(data=df, x="price_num", y="rating", scatter_kws={"alpha":0.3}, color="#e17055")`. 제목 "가격 vs 평점".
6. `plt.suptitle("books.toscrape.com · 1000권 데이터 요약", fontsize=15)` + `plt.tight_layout()`.
7. `plt.savefig("books_summary.png", dpi=180, bbox_inches="tight")` 후 `plt.show()`.

에러 처리:
- `books.csv`가 없거나 0행이면 안내 메시지 후 종료.
- 한글 폰트 설정 실패 시 경고만 출력하고 진행.

실행 환경: Python 3.11, venv. 코드만, 한국어 주석 최소.
```

---

