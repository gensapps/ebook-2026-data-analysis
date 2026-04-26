# ch02/check.py — 설치된 핵심 패키지 버전 점검 (본문 2.4)
"""실행: `python ch02/check.py`

가상환경이 활성화되어 있는지, 기본 라이브러리가 설치되어 있는지 확인합니다.
모든 줄에 버전이 찍히면 세팅 끝.
"""

from __future__ import annotations

import sys


def _try_import(name: str):
    """모듈을 import 시도하고 성공하면 (module, None), 실패하면 (None, error_msg)."""
    try:
        mod = __import__(name)
        return mod, None
    except ImportError as e:
        return None, str(e)


def main() -> int:
    print(f"Python     : {sys.version.split()[0]}")
    print(f"executable : {sys.executable}")
    print("-" * 50)

    targets = [
        ("pandas", "pandas"),
        ("requests", "requests"),
        ("bs4", "beautifulsoup4"),
        ("dotenv", "python-dotenv"),
    ]

    all_ok = True
    for mod_name, pkg_name in targets:
        mod, err = _try_import(mod_name)
        if mod is None:
            print(f"  [FAIL] {pkg_name:20s} — {err}")
            all_ok = False
        else:
            ver = getattr(mod, "__version__", "(no __version__)")
            print(f"  [OK]   {pkg_name:20s} {ver}")

    print("-" * 50)
    if not all_ok:
        print("설치가 누락되었습니다. 다음을 실행하세요:")
        print("  pip install -r requirements.txt")
        return 1
    print("모든 기초 패키지가 정상입니다. Ch.3 스크래핑으로 진행 가능합니다.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
