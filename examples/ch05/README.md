# ch05/ — 실전 스크래핑 (네이버·쿠팡·옥션)

본문 **Ch.5**의 실전 예제. 학습 목적의 **소량 수집**만 합니다.

## 파일

| 파일 | 본문 섹션 | 설명 |
|------|-----------|------|
| `naver_stock.py` | 3.3 | 네이버 증권 삼성전자 일별시세 (정적 + EUC-KR) |
| `coupang_playwright.py` | 4.4 | Playwright 로 쿠팡 검색 (동적, stealth 패치) |
| `coupang_patchright.py` | 4.4 부록 | **patchright** 기반 Akamai 우회 강화판 — Playwright stealth 만으로 차단될 때 |
| `coupang_selenium.py` | 4.5 | Selenium 대안 |
| `step01_login_save.py` | 5.4 | 로그인 후 세션 JSON 저장 (수동 인증 대응) |
| `step02_use_auth.py` | 5.4 | 저장된 세션으로 재접속 |
| `template.py` | 6.3 | 실전 스크래퍼 공통 뼈대 |

## 사전 준비

```bash
pip install -r ../requirements.txt
playwright install chromium    # Playwright 예제 1회만

# coupang_patchright.py 만 별도 패키지가 필요합니다 (선택)
pip install patchright         # 시스템 Chrome 사용, 별도 chromium 설치는 불요
```

## 실행

```bash
# 네이버 증권 — 키 불필요
python ch05/naver_stock.py

# 쿠팡 (Playwright) — 키 불필요, 하지만 사이트 정책상 실패 가능
python ch05/coupang_playwright.py --keyword "무선 이어폰"

# 쿠팡 (patchright) — 위 스크립트가 Akamai 차단으로 실패할 때 시도
#   ./.cp_user_data/ 에 쿠키·세션 자동 저장 → 다음 실행부터 더 안정적
python ch05/coupang_patchright.py --keyword "무선 이어폰"

# 로그인 저장 → 재사용 패턴 (데모용, example.com을 대상으로)
python ch05/step01_login_save.py --help
python ch05/step02_use_auth.py --help

# 템플릿
python ch05/template.py --help
```

## 주의

- **쿠팡/네이버의 이용약관은 대부분 자동 수집을 금지**합니다. 이 예제는 **기법 이해**를 위한 것이지 서비스 구축용이 아닙니다.
- 대량 수집 · 상업적 용도는 **공식 API**(Ch.8) 또는 **파트너십**을 통해야 합니다.
- 스크립트는 모두 `time.sleep`로 초당 1회 이하 요청을 기본으로 합니다. **절대 빠르게 수정하지 마세요.**
