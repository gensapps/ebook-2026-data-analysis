# ch07/ — 텍스트 데이터와 한국어 NLP (LLM 중심)

본문 **Ch.7**의 LLM 기반 텍스트 분석 예제.

## 파일

| 파일 | 본문 섹션 | 설명 |
|------|-----------|------|
| `regex_demo.py` | 2.2 | 정규식으로 이메일·전화·가격 추출 |
| `llm_analyze.py` | 6.2 | LLM 리뷰 분석 (자유 텍스트, OpenAI) |
| `llm_analyze_claude.py` | 6.2 | LLM 리뷰 분석 (자유 텍스트, Claude) |
| `llm_analyze_json.py` | 6.3 | LLM JSON 응답 고정 (OpenAI) |
| `llm_analyze_json_claude.py` | 6.3 | LLM JSON 응답 고정 (Claude) |
| `batch_analyze.py` | 6.4 | 배치 처리 + 캐싱 (OpenAI) |
| `batch_analyze_claude.py` | 6.4 | 배치 처리 + 캐싱 (Claude) |
| `wordcloud_demo.py` | 7.3 | 키워드 카운터 → 워드클라우드 PNG |
| `classify_single.py` | 8.2 | LLM 한 카테고리 분류 |
| `classify_multi.py` | 8.3 | LLM 다중 라벨 분류 |

## 실행

```bash
# 정규식 (키 불필요)
python ch07/regex_demo.py

# LLM 예제 (OPENAI_API_KEY 필요)
python ch07/llm_analyze.py
python ch07/llm_analyze_json.py
python ch07/batch_analyze.py
python ch07/classify_single.py
python ch07/classify_multi.py

# 워드클라우드 → ch07/output/wc_positive.png 생성
python ch07/wordcloud_demo.py
```

## 필요한 키

- `OPENAI_API_KEY` (llm_*, batch_*, classify_* 등 — OpenAI 버전)
- `ANTHROPIC_API_KEY` (*_claude.py — Claude 버전)
- 기타 없음
