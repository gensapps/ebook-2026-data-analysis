# ch07/regex_demo.py — 정규식으로 이메일·전화·가격 패턴 추출 (본문 2.2)
"""실행: `python ch07/regex_demo.py`"""

from __future__ import annotations

import re


TEXT = (
    "문의는 help@company.co.kr 또는 support@foo.kr 로 보내 주세요. "
    "전화는 02-1234-5678 이나 010-9876-5432 가능합니다. "
    "가격은 ₩12,800 ~ ₩45,000 사이입니다. "
    "해시태그: #데이터분석 #AI #파이썬  "
    "URL: https://example.com/docs/intro"
)


def main() -> int:
    print("원문:")
    print(TEXT)
    print("-" * 60)

    emails = re.findall(r"[\w.+-]+@[\w-]+\.[\w.-]+", TEXT)
    phones = re.findall(r"\d{2,3}-\d{3,4}-\d{4}", TEXT)
    prices = re.findall(r"₩[\d,]+", TEXT)
    tags = re.findall(r"#\S+", TEXT)
    urls = re.findall(r"https?://\S+", TEXT)

    print(f"emails  : {emails}")
    print(f"phones  : {phones}")
    print(f"prices  : {prices}")
    print(f"tags    : {tags}")
    print(f"urls    : {urls}")

    print("\n[DataFrame 적용 예]")
    try:
        import pandas as pd

        df = pd.DataFrame({"email": ["a@foo.com", "b@bar.co.kr", "c@baz.kr"]})
        df["domain"] = df["email"].str.extract(r"@([\w.-]+)")
        print(df)
    except ImportError:
        print("(pandas 미설치)")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
