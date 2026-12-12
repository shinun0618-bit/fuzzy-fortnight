# 꿀딜 허브 — GitHub Pages 배포 기록

작성 2026-12-12 · 신희수 계정 `@shinun0618-bit`

## 라이브

| 항목 | 값 |
| --- | --- |
| 허브 | **https://shinun0618-bit.github.io/fuzzy-fortnight/** |
| 여행 경비 계산기 | **https://shinun0618-bit.github.io/fuzzy-fortnight/travel/** |
| 저장소 | `shinun0618-bit/fuzzy-fortnight` (Public) |
| Pages 소스 | `gh-pages` 브랜치 `/` (빌드 방식 legacy) |
| 비용 | 0원 · 갱신 횟수 제한 없음 (GitHub Pages) |

⚠️ **Pages는 `gh-pages` 브랜치를 서빙합니다.** `main`만 푸시하면 사이트는 그대로입니다.
업데이트는 `qa/publish.sh "커밋 메시지"` 한 번으로 `main`과 `gh-pages`를 같이 밀어 올립니다.

## 왜 `gh-pages` 브랜치인가

- Pickle의 GitHub 앱에는 `pages: write` 권한이 없어 `POST /repos/{owner}/{repo}/pages`가 `403 Resource not accessible by integration`으로 막혔습니다.
- 빈 저장소에 `gh-pages` 브랜치를 푸시하자 GitHub이 Pages를 **자동으로 켰습니다**(`build_type: legacy`, `source.branch: gh-pages`). 그래서 소스 브랜치를 `gh-pages`로 두고 있습니다.
- `.github/workflows` 파일은 앱에 `workflows` 권한이 없어 푸시가 거부됩니다. Actions 배포로 바꾸려면 사용자가 Settings → Pages에서 직접 설정해야 합니다.

## 폴더 구성

```
gh-pages-site/
  index.html                 꿀딜 허브 (단일 파일, 폰트 2종 외 의존성 0)
  fonts/                     Pretendard Variable · JetBrains Mono (로컬)
  assets/og.png              1200×630 공유 이미지 (qa/og-frame.html 원본)
  travel/                    여행 경비 계산기 — 허브 + 5개 도시
    index.html · tokyo/ osaka/ fukuoka/ bangkok/ danang/
    assets/ (app.js, data.js, styles.css, fonts, og-*.png)
    sitemap.xml · robots.txt
  sitemap.xml · robots.txt   https://shinun0618-bit.github.io/fuzzy-fortnight/ 기준
  qa/                        검수 스크립트 (배포 제외)
    check_site.py            로컬 검수: 링크·문구·넘침·콘솔·계산기
    live_check.py            라이브 검수 + 캡처(deals-live-mobile/desktop.png)
    deploy_pages.py          저장소 확인 → 푸시 → Pages 상태 → 라이브 검수
    publish.sh               커밋 + main/gh-pages 동시 푸시
    og-frame.html            공유 이미지 원본
  deals-live-mobile.png      라이브 모바일 캡처 (390×844)
  deals-live-desktop.png     라이브 데스크톱 캡처 (1280×900)
```

## 페이지 구성 (허브)

1. **최상단 쿠팡 파트너스 대가성 문구** — "이 포스팅은 쿠팡 파트너스 활동의 일환으로, 이에 따른 일정액의 수수료를 제공받습니다." (검은 띠, 스크롤 전 노출). 푸터에 한 번 더.
2. 히어로 — h1 "오늘 가격 확인한 로켓특가 4건" + **57% ↓ 30,660원** 훅 + **카카오톡 실시간 꿀딜 알림방 무료 입장**(`https://open.kakao.com/o/gYoaW70i`)
3. 오늘 가장 큰 하락 카드 — 곰표한일 워셔블 전기요 GP-500
4. 로켓특가 4건 — 곰표한일 전기요 30,660원(57%) · 쿠쿠 전기주전자 43,120원 · 엑토 보풀제거기 16,900원 · 오아 무드 가습기 34,800원 (전부 로켓배송 내일 도착)
5. 마감 기획전 2종 — 골드박스(매일 07시) · 겨울맞이 생필품 대전(~12/13)
6. 오픈채팅 밴드 — "새 특가 뜰 때마다 바로 받기"
7. 무료 계산기 — 여행 경비 계산기(`travel/`) + 마진·3.3% 계산기(넷틀리파이)
8. 숫자의 출처 — 확인 시각과 확인 방법, 상세 페이지 403 제약 고지

## 제휴 링크 (전부 쿠팡 파트너스 공식 `link.coupang.com`)

| 상품·기획전 | 가격 | 링크 |
| --- | --- | --- |
| 곰표한일 워셔블 전기요 대형 GP-500 135×180 | 57% 30,660원 | https://link.coupang.com/a/jp81MC7iE0 |
| 쿠쿠 스테인리스 전기주전자 1.7L CK-C170TW | 43,120원 | https://link.coupang.com/a/jp8KvZ5crs |
| 엑토 충전식 6중날 무선 보풀제거기 SLH-27 | 16,900원 | https://link.coupang.com/a/jp8MBi1gCO |
| 오아 무드 가습기 500ml OA-HM210 | 34,800원 | https://link.coupang.com/a/jp8NWrMMKq |
| 쿠팡 골드박스 (매일 07시) | — | https://link.coupang.com/a/jp83zhsk7o |
| 겨울맞이 생필품 대전 (~12/13) | — | https://link.coupang.com/a/jp855KYAKq |
| 여행 계산기 입장권·투어 (클룩, Travelpayouts) | — | https://klook.tpo.mx/Xz7gwTak |

모든 제휴 링크는 `rel="noopener noreferrer sponsored"`, `target="_blank"`.

## 검수

```bash
cd work_studio/gh-pages-site
export PLAYWRIGHT_BROWSERS_PATH=/workspace/pw-browsers
export LD_LIBRARY_PATH=/workspace/pw-libs/usr/lib/x86_64-linux-gnu:/workspace/pw-libs/lib/x86_64-linux-gnu
python3 qa/check_site.py                 # 로컬: 링크·문구·가로넘침·콘솔·계산기
python3 qa/live_check.py                 # 라이브: 200 확인 + 캡처
python3 qa/deploy_pages.py               # 푸시 → Pages 상태 → 라이브 검수
```

## 가격 표기 원칙

- 할인율은 쿠팡 파트너스 카드에 **표시된 것만** 적었습니다. 4건 중 57%는 곰표한일 1건뿐이고, 나머지 3건은 할인 표시가 없어 금액만 적었습니다.
- 정가를 계산해 넣지 않았습니다(검증되지 않은 숫자).
- 쿠팡 상품 상세 페이지는 작업 환경에서 403으로 막혀, 옵션별 재고·배송비는 확인하지 못했다는 사실을 페이지 하단에 적었습니다.

## 롤백

`git push origin <이전 커밋>:gh-pages --force` → Pages가 약 1분 뒤 이전 배포로 돌아갑니다.
