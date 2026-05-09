# 9.DEMO/coupang_patchright.py — patchright 로 쿠팡 검색 결과 수집 (Akamai 우회 강화판)
"""쿠팡(Akamai Bot Manager) 우회를 위한 patchright 버전.

배경:
    coupang_playwright.py 는 일반 Playwright + playwright-stealth 조합인데,
    쿠팡은 Akamai Bot Manager 가 강력해서 그것만으로는 자주 차단됩니다
    (Access Denied / errors.edgesuite.net).
    patchright 는 Playwright 의 탐지 흔적(CDP, runtime leak 등)을 더 깊은
    레벨에서 패치한 드롭인 대체품입니다.

────────────────────────────────────────────────────────────────────────
설치 가이드
────────────────────────────────────────────────────────────────────────
    # 1) patchright 패키지 설치
    pip install patchright

    # 2) (선택) patchright 번들 Chromium 설치 — 안 써도 됨
    #    이 스크립트는 시스템에 설치된 "정품 Chrome" 을 사용하므로
    #    아래 명령은 보통 생략해도 됩니다.
    # patchright install chromium

    # 3) 시스템 Chrome 이 깔려 있어야 함 (channel="chrome")
    #    없다면 https://www.google.com/chrome/ 에서 설치.

────────────────────────────────────────────────────────────────────────
실행
────────────────────────────────────────────────────────────────────────
    python coupang_patchright.py --keyword "무선 이어폰"

    # 첫 실행 시 ./.cp_user_data 폴더가 생성되고 쿠키/세션이 저장됩니다.
    # 두 번째 실행부터는 "재방문 사용자" 로 인식되어 통과율이 더 올라갑니다.

────────────────────────────────────────────────────────────────────────
patchright 권장 사용법 (Akamai/Cloudflare 통과율 극대화)
────────────────────────────────────────────────────────────────────────
patchright README 가 명시적으로 권장하는 조건:
    1) launch_persistent_context  (launch + new_context 가 아니라)
    2) channel="chrome"           (번들 Chromium 말고 정품 Chrome)
    3) headless=False             (headless=True 는 거의 무조건 차단)
    4) no_viewport=True           (창 크기 강제하지 말 것)
    5) user_agent / locale 등 커스텀 옵션 사용 금지
       (정품 Chrome 기본값이 가장 자연스러움)

이 스크립트는 위 5가지를 모두 지킵니다.
────────────────────────────────────────────────────────────────────────
플랫폼 호환성
────────────────────────────────────────────────────────────────────────
Windows / macOS / Linux(GUI) 모두 동작합니다.

GUI 없는 Linux 서버(클라우드 VM 등)에서 실행하려면 두 가지 선택지:
    (a) xvfb 가상 디스플레이로 감싸기  ← 권장 (Akamai 우회 효과 유지)
        sudo apt install xvfb
        xvfb-run -a python coupang_patchright.py --keyword "무선 이어폰"

    (b) --headless 옵션 사용  ← 간편하지만 Akamai 차단 확률 급상승
        python coupang_patchright.py --headless --keyword "무선 이어폰"

────────────────────────────────────────────────────────────────────────
주의 — 학습용 데모임을 명심
────────────────────────────────────────────────────────────────────────
- 본 스크립트는 **학습/소량 수집 데모**입니다.
- 과도한 호출은 IP 차단, 계정 정지로 이어질 수 있습니다.

[법적 / 윤리적 이슈]
- 대부분의 상용 사이트(쿠팡 포함)는 이용약관(ToS)에서 자동화된 수집을
  명시적으로 금지합니다. 봇 탐지 우회는 ToS 위반 소지가 있고,
  사안에 따라 「정보통신망법」, 「저작권법」, 부정경쟁방지법(영업비밀 등)
  관련 법적 분쟁의 단초가 될 수 있습니다.
- 수집한 데이터의 재배포 / 상업적 이용은 별도의 라이선스 / 저작권 검토가
  필요합니다.

[권장되는 정공법]
- 상업 목적이라면 **쿠팡 파트너스 Open API** 를 사용하세요.
- 가격/리뷰 모니터링이 필요한 입점업체라면 셀러 어드민 정식 채널을
  통하세요.
- 학술/연구 목적이라도 robots.txt 를 존중하고, 트래픽 부하를 주지 않는
  속도로, 가능한 한 사이트 운영자에게 사전 양해를 구하는 것이 안전합니다.

본 코드의 사용으로 발생하는 모든 결과는 사용자 본인의 책임입니다.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path


def run(keyword: str, limit: int, headless: bool, user_data_dir: str) -> int:
    try:
        from patchright.sync_api import sync_playwright
    except ImportError:
        print("[!] patchright 가 설치되지 않았습니다.")
        print("    pip install patchright")
        return 1

    user_data_path = Path(user_data_dir).resolve()
    user_data_path.mkdir(parents=True, exist_ok=True)

    with sync_playwright() as p:
        # launch_persistent_context: launch + new_context 를 한 번에.
        # user_data_dir 에 쿠키/캐시가 누적되어 "재방문 사용자" 로 인식됨.
        try:
            ctx = p.chromium.launch_persistent_context(
                user_data_dir=str(user_data_path),
                channel="chrome",          # 정품 Chrome 사용 (필수)
                headless=headless,
                no_viewport=True,          # 창 크기 강제 X
                args=[
                    # 첫 실행 시 "환영합니다 / 기본 브라우저 설정" 페이지 비활성화
                    # — 이게 떠 있으면 page.goto 가 멈춤
                    "--no-first-run",
                    "--no-default-browser-check",
                    "--disable-features=ChromeWhatsNewUI",
                    "--disable-session-crashed-bubble",
                    "--disable-infobars",
                ],
                # user_agent / locale / viewport 등은 의도적으로 생략.
                # 정품 Chrome 의 OS 디폴트가 가장 자연스러움.
            )
        except Exception as e:  # noqa: BLE001
            print(f"[!] 브라우저 실행 실패: {e}")
            print("    - 시스템에 Chrome 이 설치되어 있는지 확인하세요.")
            print("    - 이미 실행 중인 Chrome 창을 모두 닫고 다시 시도하세요.")
            print("    - https://www.google.com/chrome/")
            return 1

        # 기존 탭(welcome 페이지 등) 대신 새 탭을 강제로 사용
        page = ctx.new_page()

        url = f"https://www.coupang.com/np/search?q={keyword}"
        try:
            page.goto(url, wait_until="domcontentloaded", timeout=30_000)
            page.wait_for_selector("li.search-product", timeout=20_000)
        except Exception as e:  # noqa: BLE001
            print(f"[!] 페이지 로드 실패: {e}")
            # 진단용: 현재 페이지 상태 스크린샷 + URL/타이틀 덤프
            try:
                shot = user_data_path.parent / "coupang_debug.png"
                page.screenshot(path=str(shot), full_page=True)
                print(f"    현재 URL: {page.url}")
                print(f"    페이지 제목: {page.title()}")
                print(f"    스크린샷 저장: {shot}")
            except Exception:  # noqa: BLE001
                pass
            print("    - Access Denied 라면 잠시 후 재시도, 또는")
            print(f"      {user_data_path} 폴더 삭제 후 처음부터 다시 시작.")
            print("    - VPN/프록시 사용 중이라면 끄고 재시도.")
            ctx.close()
            return 1

        titles = page.eval_on_selector_all(
            "li.search-product .name",
            "nodes => nodes.map(n => n.innerText)",
        )
        prices = page.eval_on_selector_all(
            "li.search-product .price-value",
            "nodes => nodes.map(n => n.innerText)",
        )

        print(f"\n검색어: {keyword}")
        print(f"수집 제목 {len(titles)}건 (앞 {limit}건만 표시):\n")
        for i, (t, pr) in enumerate(zip(titles[:limit], prices[:limit])):
            print(f"  {i+1:2d}. [{pr}원] {t}")

        ctx.close()
        return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="쿠팡 검색 데모 (patchright + 정품 Chrome)")
    parser.add_argument("--keyword", default="무선 이어폰")
    parser.add_argument("--limit", type=int, default=5, help="출력 개수")
    parser.add_argument(
        "--headless",
        action="store_true",
        help="headless 모드 (권장하지 않음 — Akamai 가 거의 차단)",
    )
    parser.add_argument(
        "--user-data-dir",
        default="./.cp_user_data",
        help="Chrome 프로필 저장 폴더 (재방문 인식용)",
    )
    args = parser.parse_args()

    return run(
        keyword=args.keyword,
        limit=args.limit,
        headless=args.headless,
        user_data_dir=args.user_data_dir,
    )


if __name__ == "__main__":
    sys.exit(main())
