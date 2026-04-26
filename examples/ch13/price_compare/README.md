# ch13/price_compare — 프로젝트1: 상품 가격 비교 분석기

본문 **Ch.13**의 완성형 프로젝트.

## 구조

```
price_compare/
├── app.py                # Streamlit 진입점
├── config.py             # 팔레트·상수
├── collect.py            # 네이버 쇼핑 API 수집
├── process.py            # 정제·집계
├── charts.py             # Plotly 차트 함수
├── geocode.py            # (선택) 카카오 지오코딩
├── history.py            # (선택) 스냅샷 저장/로드
├── requirements.txt
└── .env.example
```

## 실행

```bash
# 1) .env 복사 및 키 입력
cp .env.example .env
# NAVER_CLIENT_ID, NAVER_CLIENT_SECRET 필수
# KAKAO_REST_API_KEY 는 지도 기능에만 필요

# 2) 의존성 (상위 examples/.venv 활성화 후)
pip install -r requirements.txt

# 3) 실행
streamlit run app.py
```

## 필요한 키

| 키 | 필수 여부 | 용도 |
|----|---------|-----|
| `NAVER_CLIENT_ID` | 필수 | 쇼핑 검색 |
| `NAVER_CLIENT_SECRET` | 필수 | 쇼핑 검색 |
| `KAKAO_REST_API_KEY` | 선택 | 판매자 주소 → 좌표 (지도용) |

## 회고 & 확장

본문 9장 참고. 자동 스케줄링·알림 봇·카테고리 트렌드 등.
