# ch02/ — 도구 세팅 점검

본문 **Ch.2 (도구 세팅 — Antigravity와 API 키)**의 완전 예제.

## 파일

| 파일 | 본문 섹션 | 설명 |
|------|-----------|------|
| `check.py` | 2.4 | pandas/requests/bs4/dotenv 버전 점검 |
| `hello_gemini.py` | 6.1 | Gemini API 첫 호출 |
| `hello_openai.py` | 6.2 | OpenAI API 첫 호출 |
| `hello_claude.py` | 6.3 | Claude API 첫 호출 |

## 실행

```bash
# 가상환경 활성화·설치를 마친 상태에서
python ch02/check.py

# 셋 중 하나라도 동작하면 합격
python ch02/hello_gemini.py
python ch02/hello_openai.py
python ch02/hello_claude.py
```

## 필요한 키

- `GEMINI_API_KEY` (hello_gemini.py)
- `OPENAI_API_KEY` (hello_openai.py)
- `ANTHROPIC_API_KEY` (hello_claude.py)

키가 없으면 친절한 안내 메시지를 내고 종료합니다.
