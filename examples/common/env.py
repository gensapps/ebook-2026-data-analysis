# common/env.py — .env 로더 래퍼. examples/ 루트의 .env를 먼저 찾고, 없으면 CWD.
"""프로젝트 루트의 .env 파일을 안전하게 로드하고 키를 조회하는 헬퍼.

```python
from common.env import load_env, get_key
load_env()
key = get_key("OPENAI_API_KEY")  # 없으면 RuntimeError
```
"""

from __future__ import annotations

import os
from pathlib import Path
from typing import Optional

from dotenv import load_dotenv


def _find_env_file() -> Optional[Path]:
    """현재 파일 기준으로 위쪽 디렉토리를 훑으며 .env 를 찾아 반환."""
    here = Path(__file__).resolve()
    for parent in [here.parent, *here.parents]:
        candidate = parent / ".env"
        if candidate.exists():
            return candidate
    # 현재 작업 디렉토리도 확인
    cwd_env = Path.cwd() / ".env"
    if cwd_env.exists():
        return cwd_env
    return None


def load_env(verbose: bool = False) -> bool:
    """프로젝트 .env를 로드. 찾으면 True, 못 찾으면 False.

    dotenv.load_dotenv()는 기본적으로 현재 디렉토리의 .env만 찾으므로,
    examples/ 안에서 실행하든 하위 디렉토리에서 실행하든 일관되게 찾게 한다.
    """
    env_path = _find_env_file()
    if env_path is None:
        if verbose:
            print("[common.env] .env 파일을 찾지 못했습니다. .env.example을 복사해서 사용하세요.")
        return False
    load_dotenv(env_path, override=False)
    if verbose:
        print(f"[common.env] loaded: {env_path}")
    return True


def get_key(name: str, required: bool = True) -> Optional[str]:
    """환경 변수 조회. required=True인데 없으면 친절한 메시지와 함께 RuntimeError."""
    value = os.getenv(name, "").strip()
    if value:
        return value
    if not required:
        return None
    raise RuntimeError(
        f"[common.env] 환경 변수 '{name}' 가 설정되지 않았습니다.\n"
        f"  1) examples/.env.example 을 examples/.env 로 복사하세요.\n"
        f"  2) .env 안에 {name}=... 형식으로 값을 넣어 주세요."
    )


if __name__ == "__main__":
    # 간단한 점검용 실행
    ok = load_env(verbose=True)
    print("ENV loaded:", ok)
    for k in ["OPENAI_API_KEY", "ANTHROPIC_API_KEY", "GEMINI_API_KEY", "NAVER_CLIENT_ID"]:
        v = get_key(k, required=False)
        print(f"  {k}: {'OK' if v else 'MISSING'}")
