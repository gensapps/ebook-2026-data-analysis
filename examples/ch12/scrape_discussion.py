# 네이버 증권 종목토론 게시글 제목 스크래핑
import requests
from bs4 import BeautifulSoup
import pandas as pd


def fetch_titles(code: str, page: int = 1) -> pd.DataFrame:
    url = f"https://finance.naver.com/item/board.naver?code={code}&page={page}"
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                      "AppleWebKit/537.36 Chrome/125.0.0.0 Safari/537.36"
    }
    resp = requests.get(url, headers=headers)
    resp.raise_for_status()
    soup = BeautifulSoup(resp.text, "html.parser")

    rows = soup.select("table.type2 tr[onmouseover]")
    records = []
    for row in rows:
        title_a = row.select_one("td.title a")
        date_span = row.select_one("span.tah")
        if title_a and date_span:
            records.append({
                "date": date_span.text.strip(),
                "title": title_a.get("title", title_a.text.strip()),
            })
    return pd.DataFrame(records)


if __name__ == "__main__":
    df = fetch_titles("005930")
    print(df.to_string(index=False))
