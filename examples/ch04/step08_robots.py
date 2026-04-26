# ch04/step08_robots.py — robots.txt 자동 확인 (본문 7.3)
"""실행: `python ch04/step08_robots.py`"""

from __future__ import annotations

from urllib.robotparser import RobotFileParser

ROOT = "https://books.toscrape.com/"


def main() -> int:
    rp = RobotFileParser()
    rp.set_url(ROOT + "robots.txt")
    try:
        rp.read()
    except Exception as e:  # noqa: BLE001
        print(f"[!] robots.txt 읽기 실패: {e}")
        return 1

    test_urls = [
        ROOT + "catalogue/page-1.html",
        ROOT + "catalogue/page-50.html",
        ROOT + "media/cache/abc.jpg",
    ]

    print(f"robots.txt 위치: {ROOT}robots.txt")
    print(f"crawl_delay('*'): {rp.crawl_delay('*')}")
    print("-" * 50)
    for url in test_urls:
        allowed = rp.can_fetch("*", url)
        mark = "OK " if allowed else "BAN"
        print(f"  [{mark}] {url}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
