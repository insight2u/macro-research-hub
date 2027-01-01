# 발행 전 검수 규칙 (결정 #106, 비공개 시험)

이 문서와 `prepub_check.py`는 발행 전 검수의 기준과 실행 방법을 고정한다. 양쪽(작성 담당·QA)이 같은 스크립트를 같은 옵션으로 돌린다.

## 1. 브랜치 규칙

- 외부 앱이 올리는 글은 `main`에 직접 커밋하지 않는다. `review/<YYYY-MM-DD>-<슬러그>` 브랜치에만 커밋한다.
- 브랜치는 GitHub Pages에 공개되지 않으므로 초안은 자동으로 비공개다.
- 공개는 `main` 병합 한 번으로 일어난다. 되돌리기는 병합 커밋 리버트 한 번이다.
- 한 브랜치에는 한 편만 담는다. 여러 편을 묶으면 한 편 실패가 전체를 막는다.
- 기사·홈 카드(index.html)·매니페스트·섹션 카탈로그·검색 데이터는 같은 브랜치에 함께 올린다. 하나라도 빠지면 병합하지 않는다.

## 2. 검사 실행

```bash
# 허브 기사 (홈 카드 대조 포함)
python3 prepub_check.py --dir drafts/hub --profile hub \
  --manifest publication-manifest.json --home index.html

# 저널 먼데이
python3 prepub_check.py --dir drafts/journal --profile journal \
  --manifest journal-monday/assets/data/publication-manifest.json

# 이노베이션
python3 prepub_check.py --dir drafts/innovation --profile innovation \
  --manifest assets/data/publication-manifest.json

# 브리핑 (간략 기준)
python3 prepub_check.py --dir drafts/briefing --profile briefing --no-net

# 결과를 JSON으로 남기기 (승인 기록에 첨부)
python3 prepub_check.py --dir drafts/hub --profile hub --manifest ... --json check.json
```

종료코드: 0 = 전부 통과, 1 = 실패 있음, 2 = 사용법 오류. **실패가 있으면 병합하지 않는다.**

## 3. 판정 코드

| 코드 | 뜻 | 처리 |
|---|---|---|
| E_FORMAT_* | title·description·og·canonical·h1·왜 중요한가·SNS 카피·footer 누락 | 반려 |
| E_LEN_SHORT | 본문 2,000자(공백 제외) 미달. 브리핑은 1,500자 | 반려 |
| E_SRC_COUNT | 독립 기관 2곳 미만(같은 기관의 다른 도메인·공식 블로그는 1곳으로 셈) | 반려 |
| E_FORMAT_SRC | 출처·참고 블록 없음 | 반려 |
| E_IMG_THUMBHOST / E_IMG_SPECIALPATH | thumb.wikimedia.org·Special:FilePath 경로 사용 | 반려 |
| E_IMG_DEAD | 이미지 404·410 | 반려 |
| E_IMG_NOCAP / E_IMG_NOCRED | figcaption 없음 / 저작자·라이선스·자료 표기 없음 | 반려 |
| E_LINK_DEAD | 링크 404·410(확정 사망) | 반려 |
| E_REG_MANIFEST | 발행대장에 이 기사 행 없음 | 반려 |
| E_DUP_TITLE | 같은 제목이 배치 안에 두 번 | 반려 |
| E_CHAIR | 공식 직함 밖의 "의장" 표기 | 반려 |
| W_LINK_UNREACHABLE / W_LINK_5XX / W_IMG_UNREACHABLE | 무응답·5xx(차단·일시 장애) — 브라우저로 재확인 | 경고(사람 판단) |
| W_SRC_BLOG | 블로그(blog.naver.com 등) 출처 — 기관 출처로 대체 권장 | 경고(사람 판단) |
| W_SRC_WIKI / W_REG_HOME / W_LINK_BLOCK / W_FORMAT_SNS | 위키 편중, 홈 카드 미확인, 봇 차단(403), 저널·이노베이션 SNS 카피 없음 | 경고(사람 판단) |

## 3-1. 독립 출처 판정 (2027-01-02 보완)

도메인 수가 아니라 **기관 수**로 센다.

- 같은 기관의 다른 도메인은 1곳이다. 예: `kind.krx.co.kr`(한국거래소 공지)와 `blog.naver.com/happy_krx`(한국거래소 공식 블로그)는 한국거래소 1곳.
- `law.go.kr`·`easylaw.go.kr`는 법제처 1곳, `moj.go.kr`(법무부)는 별개 기관이다.
- 포털 도메인(`europa.eu`, `un.org`, `oecd.org` 등)은 서브도메인이 기관이다. `ecb.europa.eu`와 `economy-finance.ec.europa.eu`는 다른 기관.
- 블로그·개인 발행(`blog.naver.com`, `tistory.com`, `brunch.co.kr`, `medium.com`, `blogspot.com`, `velog.io`)은 기관 출처로 세지 않고 `W_SRC_BLOG` 경고만 남긴다.
- 위키백과·위키미디어·유튜브는 출처 집계에서 뺀다.

## 4. 승인 기록

병합 전에 PR 코멘트에 다음을 남긴다.
- 브랜치 이름과 마지막 커밋 SHA
- `check.json` 결과(통과 편수·실패 0)
- G2·G3 판정 한 줄(사실·출처·권리)과 근거 링크
- 예외를 적용했다면 사유와 적용 범위

## 5. 긴급 경로

당일 발표 기사만 G2를 "핵심 수치 3개 + 시점 검사"로 축약할 수 있다. 축약 사실을 승인 기록에 남기고 나머지 검사는 공개 후 1시간 안에 끝낸다.

## 6. 실패 처리

- 반려 시 사유 코드와 함께 브랜치에 코멘트를 남긴다.
- 기계가 고칠 수 있는 항목(이미지 경로·누락 meta·캡션 표기)은 QA가 고쳐 재검한다.
- 사실·시점·근거 귀속 오류는 작성 담당이 고친다. QA가 문장을 대신 쓰지 않는다.
- 검사 도구가 없거나 실패하면 통과가 아니라 보류다.
