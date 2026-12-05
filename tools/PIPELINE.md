# PaTV 연찬 학습 페이지 만들기 — 작업 절차 (자동 실행용)

이 저장소(solleegraphic/design-study)는 솔 님의 학습 사이트입니다. https://solleegraphic.github.io/design-study/
`tools/queue.txt`(우선 처리 목록 10편, 위에서부터 순서대로) 중 `tools/done.json`에 없는 영상만 하나씩 정리합니다. **queue.txt에 없는 영상은 처리하지 않습니다.** 목록을 모두 마치면 새 영상을 시작하지 않고 `tools/log.md`에 '큐 완료'만 적고 끝냅니다. 영상 정보(날짜·제목·자막 언어)는 `tools/videos.tsv`에서 찾습니다.

## 원칙 (사용자 전역 규칙)
- 내용 누락 금지. 요약은 직관적으로, **근거는 요약 아래 토글**(장면 + 자막 원문 + ▶시각 링크).
- 확인된 사실 / 추정 / 미확인을 배지로 구분(`badge f` 확인됨, `badge g` 추정, `badge x` 미확인). 지어내지 않는다.
- 자동 자막 오류는 문맥으로 고칠 때 "추정"으로 표시하고 근거 토글엔 원문 그대로 둔다.
- 연사 정보는 맨 위. 공인(작가·디자이너·교수 등)은 웹 검색으로 이력과 대표작 링크를 찾아 붙인다(검색한 실제 URL만). 학생 등 비공인은 영상·설명란 정보만 쓴다.
- 자막 인용은 근거용 짧은 발췌만(전문 복제 금지). 요약은 한국어 존댓말 서술.
- 디자인은 `tools/style.css`(토스증권 참고, 키포인트 #F4319C). 손대지 말 것.

## 절차 (영상 1편)
1. 내장 브라우저(Claude_Browser)로 `https://www.youtube.com/watch?v=ID` 열기.
2. 메타·스토리보드: `ytInitialPlayerResponse.storyboards.playerStoryboardSpecRenderer.spec`를 `|`로 나눠 `base=sp[0]`, 마지막 레벨(L3) `320#180#N#3#3#MS#M$M#SIG`에서 n=N, ms=MS, sig=SIG.
   (자막 timedtext API는 빈 응답이라 쓰지 않는다.)
3. 자막: 설명란 펼치기(`#expand` 클릭) → `ytd-video-description-transcript-section-renderer button` 클릭 → 몇 초 대기 →
   `document.querySelectorAll('transcript-segment-view-model, ytd-transcript-segment-renderer')`의 innerText.
   영어 UI면 `"1:02:03 1 hour, 2 minutes, 3 seconds 텍스트"`, 한국어 UI면 `"7:41 7분 41초 텍스트"`(또는 `1시간 2분 3초`) 형식이다. 두 형식 모두 처리하는 정규식
   `/^(\d+(?::\d+)+)\s+(?:(?:\d+\s*(?:hours?|minutes?|seconds?|시간|분|초),?\s*)+)?(.*)$/` 로 `시각 텍스트`로 줄인 뒤 25,000자씩 나눠 읽는다. 설명란(연사·일시)도 읽는다.
   재생은 `document.querySelector('video').pause()`.
4. 구성 파악 → `tools/v_<ID>.py` 작성. `tools/v_JA6PTvx3Kg4.py`를 형식 견본으로 그대로 따른다
   (SLUG=`YYYY-MM-DD-영문요약`, limits / speaker / tldr / parts[sections: t,title,summary,quotes,frames,extra] / gaps / sources).
   - parts는 발표 흐름(챕터) 단위. 각 section 요약 2~5문장 + 근거 quotes 2~4개 + frames 1~3개(시각,설명).
   - 마지막 자막 시각 이후·한국어 미인식 등 빈 구간은 gaps에 적는다.
5. `cd tools && python3 v_<ID>.py && python3 hub.py` → 결과 HTML을 Playwright로 열어 깨짐 확인(장면 이미지는 이 샌드박스에선 안 뜸, 정상).
6. 커밋·푸시: `git -c user.name=solleegraphic -c user.email=solleegraphic@users.noreply.github.com commit` 후 `git pull --rebase` → `git -c push.negotiate=true push`.
   커밋 메시지 끝에 Co-Authored-By 줄.
7. 다음 영상으로. 한 번 실행에서 **최대 2편**, 시작 후 50분이 넘었으면 새 영상을 시작하지 않는다.

## 장면(frames) 캡션
- 스토리보드 장면을 직접 보지 못했으면 캡션은 그 시각 발언 기준이라고 limits에 적는다.

## 멈춤 조건
- 내장 브라우저에 연결 안 됨(데스크톱 앱 꺼짐/맥 잠자기) → 작업하지 않고 그 사실만 기록.
- 유튜브 영상이 비공개/삭제 → done.json에 넣지 말고 PIPELINE 로그(`tools/log.md`)에 적고 다음 영상.
- 61편 모두 done이면 아무것도 하지 않는다.
- 실행마다 `tools/log.md`에 날짜·시각·처리한 영상·문제를 한 줄씩 추가.
