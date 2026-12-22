# eomyulsan-cmyk.github.io

**산티아고를 고발합니다** — 직접 걸어본 『순례길 힙합에서트롯까지』 저자 엄율산의 산티아고 순례길 허브.

- 라이브 사이트: https://eomyulsan-cmyk.github.io/
- 오늘의 순례길 날씨: https://eomyulsan-cmyk.github.io/weather.html
- 프랑스길 코스·마을 가이드: https://eomyulsan-cmyk.github.io/route.html
- Blogger 미러: https://caminonote.blogspot.com/ · 티스토리: https://caminonote.tistory.com/
- 형태: 정적 HTML5, GitHub Pages(무료·광고 없음), `.nojekyll`로 Jekyll 빌드 없이 즉시 서빙
- 저자: 엄율산 · 책: 『순례길 힙합에서트롯까지』 (부크크 POD, 2025-10-21, 176쪽, 14,500원, ISBN 9791112076304) · 교보문고 https://product.kyobobook.co.kr/detail/S000219190874

> 이 사이트에는 특정 사업·판매 관련 문구를 넣지 않는다. 직접 걸어본 저자 포지션을 유지한다.
> 미사 시간·영업시간·요금·전화번호는 공식/안내 페이지에서 확인된 것만 적고, 확인되지 않은 항목은 실명을 지어내지 않고 “현장/공식 확인” 표시와 Google 지도 검색 링크만 둔다.

## 파일 구조

```
.
├── .nojekyll                          # Jekyll 빌드 끄기(정적 HTML 즉시 서빙)
├── index.html                         # 공식 브랜드 홈(히어로·오늘 날씨 띠·코스 하이라이트·가이드·책·음악·채널·JSON-LD)
├── weather.html                       # 오늘의 순례길 날씨(6개 거점 현재+7일 예보, Apple Weather)
├── route.html                         # 생장 → 산티아고 프랑스길 코스·마을 가이드(32개 마을, 5개 구간, 지도 버튼, 확인 정보)
├── data/
│   ├── weather.json                   # 6개 거점 날씨 스냅샷(관찰 시각·출처·현재·7일·주의보)
│   └── camino-stages.json             # 32개 마을 코스 데이터(거리·요약·지도 링크·확인된 알베르게/식당/성당·출처)
├── scripts/
│   ├── update-weather.py              # `weather` 명령으로 data/weather.json 재생성
│   └── update-weather.sh              # 재생성 → 변경 시 커밋·푸시(매일 8시 갱신용)
├── posts/
│   └── camino-survival-spanish-3.html # 1편 (Blogger 본문 + HTML5 래퍼 + Article/FAQPage JSON-LD)
├── assets/
│   ├── favicon.svg
│   └── images/
│       ├── santo-domingo-canola-path.jpg    # 1편 대표컷·허브 히어로(1210×588)
│       └── santo-domingo-arch-signpost.jpg  # 1편 보조컷·허브 1편 카드(1200×900)
├── sitemap.xml                        # 사이트맵(이미지 확장 포함)
├── robots.txt                         # 전체 허용 + 사이트맵 위치
├── llms.txt                           # AI 검색·GEO 대응 요약(llmstxt.org 형식)
└── README.md
```

## 오늘의 날씨 갱신 (매일 오전 8시, 한국 시간)

- `data/weather.json`은 **Apple Weather**(`weather` 명령)에서 6개 거점(생장 피에드포르·팜플로나·로그로뇨·부르고스·레온·산티아고 데 콤포스텔라)의 그날 현지 날씨와 7일 예보를 받아 저장한다.
- 수동 갱신:
  ```bash
  bash scripts/update-weather.sh              # 오늘(한국 날짜) 기준
  python3 scripts/update-weather.py 2026-12-22 # 특정 날짜만 재생성(커밋 안 함)
  ```
- `update-weather.sh`는 `scripts/update-weather.py` 실행 → `data/weather.json` 변경이 있으면 커밋(`data: 순례길 6개 거점 날씨 갱신 (YYYY-MM-DD)`) → `git push origin main`.
- 매일 08:00 자동 실행: Pickle scheduled action `📝 매일 블로그 발행`(08:00)이 저장소 푸시 전에 `bash scripts/update-weather.sh`를 실행하도록 연결한다(또는 별도 scheduled action이 같은 명령을 실행). 08:00 KST는 스페인 현지 00:00(CET)이라 `--date`의 현지 날짜가 한국 날짜와 같다.
- 한 곳이 실패해도 나머지는 갱신하고, 실패한 곳은 이전 값을 유지한다(스크립트 종료코드 1).
- 표시 원칙: `weather.html`과 홈 날씨 띠에는 관찰 시각·출처 **Apple Weather** 링크(`attribution_html`, `&#xF8FF; Weather` → Apple WeatherKit data source attribution)를 그대로 표시한다.

## 코스 데이터 메모

- `data/camino-stages.json`의 거리는 주요 안내서의 표준 구간 거리(생장→론세스바예스는 나폴레옹 루트 기준) 근사치이며 합계 약 772.7km.
- 마을마다 `maps`에 Google 지도 검색 링크 6종(`town`, `albergue`, `food`, `supermarket`, `laundry`, `church`)이 들어 있다. 형식: `https://www.google.com/maps/search/?api=1&query=<인코딩>`.
- 주요 마을(생장·론세스바예스·팜플로나·로그로뇨·산토 도밍고·부르고스·레온·아스토르가·사리아·산티아고, 그리고 오 세브레이로)은 `verified` 배열에 2026-12-22에 확인한 실명 정보(`status`: `official` 공식 확인 / `guide` 안내 사이트 확인)와 출처 링크를 담았다. 상단 `sources`에 전체 출처 목록이 있다.
- 시간·요금·운영 여부는 바뀔 수 있다. 데이터를 수정할 때는 `verified_on`을 갱신하고, 확인하지 못한 항목은 “현장/공식 확인” 상태로 둔다.

## 글 추가 규칙 (매일 오전 8시 자동 발행용)

매일 08:00 Blogger(`caminonote.blogspot.com`)에 발행한 글과 같은 원고를 이 저장소에도 추가한다.

1. **새 글 HTML**: `posts/{slug}.html`
   - `{slug}` = Blogger 게시물의 사용자설정 퍼머링크와 같은 영문 소문자·하이픈 (예: `posts/camino-survival-spanish-3.html`, 다음 글 예: `posts/albergue-booking-myths.html`).
   - 원본은 `camino-content/{번호}-{slug}/blogger-post-published.html`.
   - `<head>`: `<link rel="canonical" href="https://eomyulsan-cmyk.github.io/posts/{slug}.html">` (자체 정규 URL), `og:title`·`og:description`·`og:image`·`og:url`, viewport, `../assets/favicon.svg`.
   - 본문: Blogger 본문을 그대로 살리고, 이미지 `src`는 `../assets/images/...` 상대 경로로 바꾼다.
   - 상단에 허브 홈 링크(`../index.html`), 하단에 Blogger 원문(미러) 링크를 넣는다.
   - JSON-LD(`Article`·`FAQPage`·`Person`·`Book`)의 `@id`·`url`·`image`·`mainEntityOfPage`는 모두 GitHub Pages 절대 URL로 맞춘다:
     - `Article.@id`: `https://eomyulsan-cmyk.github.io/posts/{slug}.html#article` · `Article.url`: `https://eomyulsan-cmyk.github.io/posts/{slug}.html`
     - `FAQPage.@id` / `url`: `https://eomyulsan-cmyk.github.io/posts/{slug}.html#faq`
     - `Person.@id`: `https://eomyulsan-cmyk.github.io/#person-eomyulsan`
     - `Article.image`: `https://eomyulsan-cmyk.github.io/assets/images/{파일명}`
2. **새 이미지**: `assets/images/{slug}-cover.jpg`(대표컷), `assets/images/{slug}-02.jpg`, `-03.jpg`…(본문 사진). 영문 소문자·하이픈, 1200px 내외, JPG.
   - (1편은 예외적으로 `santo-domingo-canola-path.jpg`, `santo-domingo-arch-signpost.jpg` 이름을 사용한다.)
3. **`index.html` 갱신**:
   - `#guides` 영역 맨 위에 새 글 카드(`article.guide-card`) 추가 — 제목 링크 `posts/{slug}.html`, 발행일, 태그, 카드 이미지.
   - `#upcoming` 목록에서 발행된 항목을 제거하고 번호를 다시 매긴다.
   - `WebSite.hasPart`에 새 WebPage 항목 추가.
4. **`sitemap.xml` 갱신**: 새 `<url>` 항목(`<loc>https://eomyulsan-cmyk.github.io/posts/{slug}.html</loc>`, `<lastmod>YYYY-MM-DD</lastmod>`, 대표 이미지 `<image:image>`) 추가. 필요하면 기존 글의 `<lastmod>`도 갱신.
5. **`llms.txt` 갱신**: `## 가이드` 목록 맨 위에 새 글(링크·발행일·한 줄 요약·핵심 문장), `## 발행 예정`에서 해당 항목 제거.
6. **날씨 갱신**: `bash scripts/update-weather.sh`로 `data/weather.json`을 오늘 날짜로 갱신한다(같은 커밋에 포함하거나 별도 커밋).
7. **커밋·푸시**: `main` 브랜치에 커밋하고 푸시하면 1~2분 안에 GitHub Pages에 반영된다(별도 빌드 없음).

### 확인

- 푸시 후 `https://eomyulsan-cmyk.github.io/` · `/weather.html` · `/route.html` · `/data/weather.json` · `/data/camino-stages.json` · `/posts/{slug}.html` · `sitemap.xml` · `llms.txt`가 HTTP 200인지 확인한다.
- GitHub Pages 설정: `main` 브랜치 루트(`/`), Source = Deploy from a branch.

## 라이선스

글·사진 © 2026 엄율산. 인용할 때는 출처(사이트 URL)를 함께 밝혀 주세요.
