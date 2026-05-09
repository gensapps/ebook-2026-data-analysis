# ch07/wordcloud_demo.py — 한글 폰트 적용 워드클라우드 (본문 7.3)
"""실행: `python ch07/wordcloud_demo.py`

샘플 키워드 카운터를 만들어 `wc_positive.png` 로 저장합니다.
OS별로 한글 폰트 경로를 자동 탐색합니다.
"""

from __future__ import annotations

import platform
import sys
from collections import Counter
from pathlib import Path


SAMPLE_WORDS = {
    "가성비": 120, "배송": 98, "음질": 75, "디자인": 55,
    "포장": 40, "노이즈": 35, "고객센터": 28, "가격": 22,
    "케이스": 20, "연결": 18, "블루투스": 15, "버튼": 12,
    "배터리": 10, "착용감": 9, "할인": 8,
}


def find_korean_font() -> str | None:
    candidates_mac = [
        "/System/Library/Fonts/AppleSDGothicNeo.ttc",
        "/Library/Fonts/AppleGothic.ttf",
    ]
    candidates_win = [
        "C:/Windows/Fonts/malgun.ttf",
        "C:/Windows/Fonts/NanumGothic.ttf",
    ]
    candidates_linux = [
        "/usr/share/fonts/truetype/nanum/NanumGothic.ttf",
        "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc",
        "/usr/share/fonts/truetype/noto/NotoSansCJK-Regular.ttc",
    ]
    system = platform.system()
    if system == "Darwin":
        cands = candidates_mac
    elif system == "Windows":
        cands = candidates_win
    else:
        cands = candidates_linux

    for path in cands:
        if Path(path).exists():
            return path
    return None


def main() -> int:
    try:
        import matplotlib.pyplot as plt
        from wordcloud import WordCloud
    except ImportError as e:
        print(f"[!] 패키지 누락: {e}. `pip install wordcloud matplotlib` ")
        return 1

    font_path = find_korean_font()
    if not font_path:
        print("[!] 한글 폰트를 찾지 못했습니다.")
        print("    Linux: sudo apt install fonts-nanum")
        print("    macOS/Windows: 기본 시스템 폰트가 누락된 상태")
        return 1

    print(f"한글 폰트: {font_path}")

    # Counter → dict 로 변환
    freq = dict(Counter(SAMPLE_WORDS))
    wc = WordCloud(
        font_path=font_path,
        background_color="white",
        width=1200, height=700,
        colormap="viridis",
    ).generate_from_frequencies(freq)

    fig, ax = plt.subplots(figsize=(12, 7))
    ax.imshow(wc, interpolation="bilinear")
    ax.axis("off")
    out_dir = Path(__file__).parent / "output"
    out_dir.mkdir(exist_ok=True)
    out = out_dir / "wc_positive.png"
    fig.savefig(out, dpi=150, bbox_inches="tight")
    print(f"저장 완료: {out.resolve()}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
