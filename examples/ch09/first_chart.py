# ch09/first_chart.py — 가장 짧은 한 장 차트 (본문 2)
"""실행: `python ch09/first_chart.py`  →  first_chart.png"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from common.fontconf import setup_korean_font  # noqa: E402


def main() -> int:
    setup_korean_font()
    import matplotlib.pyplot as plt

    days = ["월", "화", "수", "목", "금"]
    visits = [120, 150, 180, 170, 220]

    fig, ax = plt.subplots(figsize=(7, 4))
    ax.plot(days, visits, marker="o", color="#00b894", linewidth=2)
    ax.set_title("요일별 방문자 수")
    ax.set_xlabel("요일")
    ax.set_ylabel("방문자")
    ax.grid(alpha=0.3)

    out_dir = Path(__file__).parent / "output"
    out_dir.mkdir(exist_ok=True)
    out = out_dir / "first_chart.png"
    fig.savefig(out, dpi=150, bbox_inches="tight")
    print(f"saved: {out.resolve()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
