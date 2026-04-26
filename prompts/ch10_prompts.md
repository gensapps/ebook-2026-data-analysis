# ch10_인터랙티브_시각화_Plotly와_대시보드 — 프롬프트 모음

## 4. Streamlit 소개 — 대시보드 프레임워크

```text
Streamlit 앱 파일 `streamlit_filter.py`를 만들어 줘. 목적: `books.csv`(컬럼: title, price, rating, link; price는 "£12.34")를 로드해 사이드바 필터·KPI·히스토그램·데이터 테이블을 보여 주는 한 파일짜리 대시보드.

요구사항:
1. 라이브러리: `streamlit`, `pandas`, `plotly.express`.
2. 데이터 로드: `pd.read_csv("books.csv", encoding="utf-8-sig")`, 이어서 `df["price_num"] = df["price"].str.replace(r"[^\d.]", "", regex=True).astype(float)` (인코딩 아티팩트 처리).
3. 상단에 `st.title("📚 책 가격 탐색기")`.
4. 사이드바(`with st.sidebar:`):
   - `st.header("필터")`
   - `rating = st.slider("최소 평점", 1, 5, 3)`
   - `price_max = st.number_input("최대 가격 (£)", value=60.0)`
5. 필터 적용: `view = df[(df["rating"] >= rating) & (df["price_num"] <= price_max)]`.
6. KPI 3개를 `st.columns(3)`로 가로 배치:
   - 책 수: `f"{len(view):,}"`
   - 평균 가격: `f"£{view['price_num'].mean():.2f}"`
   - 평균 평점: `f"{view['rating'].mean():.2f}"`
7. 차트: `px.histogram(view, x="price_num", nbins=30, title="가격 분포")` → `st.plotly_chart(fig, use_container_width=True)`.
8. 테이블: `st.dataframe(view.sort_values("price_num"))`.

에러 처리:
- `books.csv`가 없으면 `st.error(...)`로 안내 후 `st.stop()`.
- 필터 결과가 0행이면 "조건을 만족하는 책이 없습니다." 안내 후 차트/테이블 건너뛰기.

실행 환경: Python 3.11, venv. `streamlit run streamlit_filter.py`로 실행. 코드만, 한국어 주석 최소.
```

---

## 6. 실전 대시보드 만들기 — "책 데이터 탐색기"

```text
Streamlit 앱 `examples/ch10/books_dashboard/app.py`를 만들어 줘. 목적: `books.csv`로 KPI + 2x1 분포 탭 + 관계 탭 + 원본 다운로드 탭으로 구성된 완성도 있는 대시보드.

파일 구조(이미 존재한다고 가정):
- `data_loader.py`의 `load_books()`: 캐시된 DataFrame 반환(컬럼: title, price_num, rating, link 등).
- `charts.py`의 함수 3개:
  - `price_hist(df) -> plotly.graph_objs.Figure`
  - `rating_bar(df) -> plotly.graph_objs.Figure`
  - `scatter_price_rating(df) -> plotly.graph_objs.Figure`

요구사항:
1. 라이브러리: `streamlit`, 그리고 위의 로컬 모듈(`data_loader`, `charts`).
2. 페이지 설정: `st.set_page_config(page_title="책 데이터 탐색기", layout="wide")`.
3. `df = load_books()`로 데이터 로드.
4. 사이드바:
   - `st.header("🔎 필터")`
   - 평점 범위 슬라이더: `r_min, r_max = st.slider("평점 범위", 1, 5, (1,5))`
   - 가격 범위 슬라이더: `p_min, p_max = st.slider("가격 범위(£)", float(df["price_num"].min()), float(df["price_num"].max()), (...))` 기본값은 전체 범위.
5. 필터 적용: `view = df[df["rating"].between(r_min, r_max) & df["price_num"].between(p_min, p_max)]`.
6. 메인:
   - `st.title("📚 책 데이터 탐색기")`
   - KPI 4카드(`st.columns(4)`): 책 수, 평균 가격(£x.xx), 평균 평점(x.xx), 최고가(£x.xx).
   - 탭 3개(`st.tabs(["📊 분포", "🔗 관계", "📄 원본"])`):
     - 탭1: `st.columns(2)` 좌우로 `price_hist(view)`, `rating_bar(view)`.
     - 탭2: `scatter_price_rating(view)` 단독.
     - 탭3: `st.dataframe(view.sort_values("price_num", ascending=False), use_container_width=True)` + `st.download_button`으로 `books_filtered.csv`(utf-8-sig) 다운로드.
7. 모든 Plotly 차트는 `use_container_width=True`로 출력.

에러 처리:
- `load_books()` 실패 시 `st.error("books.csv를 먼저 준비하세요.")` + `st.stop()`.
- `view`가 0행이면 KPI 뒤에 "필터 결과가 비어 있습니다." 안내 후 탭 내용은 빈 DataFrame/빈 Figure로 유지.

실행 환경: Python 3.11, venv. `streamlit run app.py`로 실행. 코드만, 한국어 주석 최소.
```

---

