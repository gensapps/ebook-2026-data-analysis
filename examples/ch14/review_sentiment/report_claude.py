# ch14/review_sentiment/report_claude.py — AI 리포트 자동 생성 (Claude 버전)
"""공통 로직(compute_stats 등)은 report.py 를 재사용, LLM 호출만 Claude 로 교체."""

from __future__ import annotations

import os

from dotenv import load_dotenv

from report import REPORT_SYS, USER_TPL, compute_stats  # noqa: F401 — 공통 재사용

load_dotenv()


def generate_report(stats: dict, model: str = "claude-haiku-4-5-20251001") -> str:
    key = os.getenv("ANTHROPIC_API_KEY", "").strip()
    if not key:
        return "[!] ANTHROPIC_API_KEY 가 없어 리포트를 생성할 수 없습니다."

    from anthropic import Anthropic

    client = Anthropic(api_key=key)
    message = client.messages.create(
        model=model,
        max_tokens=2048,
        system=REPORT_SYS,
        messages=[
            {"role": "user", "content": USER_TPL.format(**stats)},
        ],
        temperature=0.2,
    )
    return message.content[0].text or ""
