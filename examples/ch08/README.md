# ch08/ — 공공데이터와 API 활용

본문 **Ch.8**의 공공데이터·네이버·카카오·기상청 API 예제.

## 파일

| 파일 | 본문 섹션 | 설명 | 필요한 키 |
|------|-----------|------|-----------|
| `air_quality.py` | 3.3 | 강남구 미세먼지 실시간 (한국환경공단) | `PUBLIC_DATA_KEY_DECODED` |
| `naver_shopping.py` | 4.3 | 네이버 쇼핑 검색 | `NAVER_CLIENT_ID`, `NAVER_CLIENT_SECRET` |
| `kakao_places.py` | 5.3 | 카카오 장소 검색 (반경 500m) | `KAKAO_REST_API_KEY` |
| `weather.py` | 6.3 | 기상청 단기예보 | `PUBLIC_DATA_KEY_DECODED` |
| `gangnam_cafe_weather.py` | 9 | 카카오 + 기상청 복합 미니 프로젝트 | 카카오 + 공공데이터 |

## 실행 예

```bash
python ch08/naver_shopping.py --query "무선 이어폰" --n 30
python ch08/kakao_places.py --query 편의점 --x 127.0276 --y 37.4979
python ch08/air_quality.py --station 강남구
python ch08/weather.py --nx 60 --ny 127
python ch08/gangnam_cafe_weather.py
```

## 키 발급

- `data.go.kr` — 개발계정에서 "일반 인증키 (Decoding)" 사용
- `developers.naver.com` — 애플리케이션 등록 후 Client ID/Secret
- `developers.kakao.com` — REST API 키 (JavaScript 키 아님)

모두 `.env` 에 넣으세요.
