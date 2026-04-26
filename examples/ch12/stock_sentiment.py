# 주식 종목토론 게시글 감성분석 (LLM)
import os, json
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def classify_sentiment(titles: list[str]) -> list[dict]:
    joined = "\n".join(f"- {t}" for t in titles)
    resp = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content":
                "주식 종목토론 게시글 제목의 투자 감성을 분석한다. JSON만 반환한다."},
            {"role": "user", "content": f"""아래 주식 종목토론 게시글 제목들의 감성을 분석해 줘.

{joined}

다음 JSON 스키마로 응답:
{{"results": [{{"title": "원본 제목", "sentiment": "positive|negative|neutral"}}]}}
"""},
        ],
        response_format={"type": "json_object"},
    )
    data = json.loads(resp.choices[0].message.content)
    return data["results"]


if __name__ == "__main__":
    sample_titles = [
        "삼성전자 실적 역대급 나올 듯",
        "주가떨어진게 노조때문만이 아니잖아",
        "HBM 수주 기대감 상승",
        "지금 사면 물리는 거 아닌가",
        "배당금 인상 확정 감사합니다",
    ]

    results = classify_sentiment(sample_titles)
    for r in results:
        emoji = {"positive": "🟢", "negative": "🔴", "neutral": "⚪"}
        print(f"  {emoji.get(r['sentiment'], '?')} {r['sentiment']:8s} | {r['title']}")
