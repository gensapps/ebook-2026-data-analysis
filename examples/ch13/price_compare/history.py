# ch13/price_compare/history.py — 날짜별 스냅샷 저장/로드 (본문 7)
"""매일 실행 시 `data/history/snapshot_YYYYMMDD.parquet` 누적."""

from __future__ import annotations

from datetime import datetime
from pathlib import Path

import pandas as pd


HIST_DIR = Path(__file__).resolve().parent / "data" / "history"


def save_snapshot(df: pd.DataFrame, ts: str | None = None) -> Path:
    HIST_DIR.mkdir(parents=True, exist_ok=True)
    ts = ts or datetime.now().strftime("%Y%m%d")
    out = HIST_DIR / f"snapshot_{ts}.parquet"
    df.to_parquet(out)
    return out


def load_history() -> pd.DataFrame:
    if not HIST_DIR.exists():
        return pd.DataFrame()
    files = sorted(HIST_DIR.glob("snapshot_*.parquet"))
    dfs: list[pd.DataFrame] = []
    for f in files:
        try:
            day = f.stem.split("_")[1]
            tmp = pd.read_parquet(f)
            tmp["snapshot_date"] = day
            dfs.append(tmp)
        except Exception as e:  # noqa: BLE001
            print(f"[warn] {f}: {e}")
    return pd.concat(dfs, ignore_index=True) if dfs else pd.DataFrame()


if __name__ == "__main__":
    # 데모
    import numpy as np
    df_demo = pd.DataFrame({"price_low": np.random.randint(10_000, 50_000, 20)})
    out = save_snapshot(df_demo)
    print(f"saved: {out}")
    print(load_history().tail())
