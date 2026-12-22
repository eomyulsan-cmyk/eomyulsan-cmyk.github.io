# eomyulsan-cmyk.github.io

**산티아고를 고발합니다** — 직접 걸어본 『순례길 힙합에서트롯까지』 저자 엄율산의 산티아고 순례길·초급 스페인어 실전 가이드 허브.

- 라이브 사이트: https://eomyulsan-cmyk.github.io/
- Blogger 미러: https://caminonote.blogspot.com/
- 형태: 정적 HTML5, GitHub Pages(무료·광고 없음), `.nojekyll`로 Jekyll 빌드 없이 즉시 서빙
- 저자: 엄율산 · 책: 『순례길 힙합에서트롯까지』 (부크크 POD, 2025-10-21, 176쪽, 14,500원, ISBN 9791112076304) · 교보문고 https://product.kyobobook.co.kr/detail/S000219190874

> 이 사이트에는 특정 사업·판매 관련 문구를 넣지 않는다.

## 파일 구조

```
.
├── .nojekyll                          # Jekyll 빌드 끄기(정적 HTML 즉시 서빙)
├── index.html                         # 가이드 허브 메인(히어로·1편 카드·발행 예정·저자·WebSite/Person JSON-LD)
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
6. **커밋·푸시**: `main` 브랜치에 커밋하고 푸시하면 1~2분 안에 GitHub Pages에 반영된다(별도 빌드 없음).

### 확인

- 푸시 후 `https://eomyulsan-cmyk.github.io/posts/{slug}.html`과 `sitemap.xml`·`llms.txt`가 HTTP 200인지 확인한다.
- GitHub Pages 설정: `main` 브랜치 루트(`/`), Source = Deploy from a branch.

## 라이선스

글·사진 © 2026 엄율산. 인용할 때는 출처(사이트 URL)를 함께 밝혀 주세요.
