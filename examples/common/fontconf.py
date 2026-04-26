# common/fontconf.py — OS별 한글 폰트 설정 (matplotlib)
"""차트 스크립트 맨 위에서 `setup_korean_font()`를 호출하세요.

```python
from common.fontconf import setup_korean_font
setup_korean_font()
```

- macOS: AppleGothic
- Windows: Malgun Gothic
- Linux: NanumGothic (없으면 `sudo apt install fonts-nanum` 후 재실행)
"""

from __future__ import annotations

import platform
import warnings

import matplotlib
import matplotlib.pyplot as plt


def _available_korean_font() -> str | None:
    """matplotlib 폰트 목록에서 한글 지원 폰트를 찾아 첫 이름을 반환."""
    candidates = [
        "AppleGothic", "Apple SD Gothic Neo",
        "Malgun Gothic",
        "NanumGothic", "Nanum Gothic", "Noto Sans CJK KR", "Noto Sans KR",
        "UnDotum", "Gulim",
    ]
    from matplotlib import font_manager
    installed = {f.name for f in font_manager.fontManager.ttflist}
    for name in candidates:
        if name in installed:
            return name
    return None


def setup_korean_font(verbose: bool = False) -> str:
    """OS에 맞는 한글 폰트를 matplotlib에 등록. 반환값은 선택된 폰트 이름."""
    os_name = platform.system()

    if os_name == "Darwin":
        chosen = "AppleGothic"
    elif os_name == "Windows":
        chosen = "Malgun Gothic"
    else:
        chosen = "NanumGothic"

    # 실제로 설치되어 있지 않다면 대체 후보 탐색
    detected = _available_korean_font()
    if detected and detected != chosen:
        chosen = detected

    plt.rcParams["font.family"] = chosen
    plt.rcParams["axes.unicode_minus"] = False  # 마이너스 기호 깨짐 방지

    if verbose:
        print(f"[common.fontconf] 한글 폰트 적용: {chosen}")

    if detected is None:
        warnings.warn(
            "[common.fontconf] 한글 폰트를 찾지 못했습니다. Linux라면 "
            "`sudo apt install fonts-nanum` 후 다시 실행하세요.",
            stacklevel=2,
        )

    return chosen


if __name__ == "__main__":
    setup_korean_font(verbose=True)
    # 샘플 차트 한 장
    fig, ax = plt.subplots(figsize=(6, 3))
    ax.plot([1, 2, 3, 4], [10, 25, 15, 30], marker="o")
    ax.set_title("한글 폰트 점검 — 데이터 분석")
    ax.set_xlabel("가로축")
    ax.set_ylabel("세로축")
    out = "fontconf_check.png"
    fig.savefig(out, dpi=120, bbox_inches="tight")
    print(f"saved: {out}")
