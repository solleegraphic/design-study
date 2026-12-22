# -*- coding: utf-8 -*-
import os
TOOLS=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(TOOLS)
import html, json, os, sys
sys.path.insert(0,TOOLS); import yt
E = html.escape

def img(name, alt, cap=""):
    return (f'<figure class="shot"><a href="img/{name}.jpg" target="_blank" rel="noopener">'
            f'<img loading="lazy" src="img/{name}.jpg" alt="{E(alt)}"></a>'
            + (f'<figcaption>{cap}</figcaption>' if cap else '') + '</figure>')

def ev(summary, body):
    return f'<details class="ev"><summary>{summary}</summary><div class="evb">{body}</div></details>'

def slide_ev(sid, t, text, extra=""):
    return ev(f"근거 · 슬라이드 {t}",
              img(sid, text[:40], f"화면 {t}에 나온 슬라이드 (클릭하면 원본 크기)") +
              f'<p class="src-label">슬라이드 원문</p><blockquote>{text}</blockquote>' + extra)

# ---------- slide data: (id, time range, title, slide text(html), plain-language summary(html)) ----------
R1 = [
 ("s02","3:54–4:18","Round 1 · AI는 우리가 일하는 방식을 어떻게 바꾸고 있는가?",
  "Round 1 / AI는 우리가 일하는 방식을 어떻게 바꾸고 있는가?", None),
 ("s03","4:22–5:19","오프닝 이미지 · 실리콘밸리 거리의 AI 광고판",
  "사진 속 광고 문구: “STOP HIRING HUMANS — The era of AI employees is here” (Artisan) · “Your next user isn’t human” · “Fin. The #1 AI Agent for customer service.” · “The world’s most boring AI company.”",
  "라운드 1을 여는 사진입니다. 실리콘밸리 광고판이 이미 ‘AI 직원’, ‘사람이 아닌 다음 사용자’를 내세우고 있다는 현장의 분위기를 보여줍니다."),
 ("s04","5:21–6:09","01 개인 생산성 — 만드는 비용이 낮아지고 있다",
  "만드는 비용이 낮아지고 있다.<br>4.5× Amazon 기능 배포 생산성 중앙값 (일부 팀은 10배 이상 향상)<br>68%↓ Stampli 제품 출시 준비 업무 시간 (243시간 분량의 작업 → 77시간)<br>~70%↓ NVIDIA 프로토타입 제작 기간 단축 (2–3주 → 3–5일)<br>출처: AWS (2026), OpenAI case study (2026)",
  "AI 덕분에 <b>만드는 데 드는 시간과 비용이 크게 줄었다</b>는 근거로 세 회사의 수치를 제시합니다."),
 ("s05","6:13–6:36","02 개인 역량 — 혼자서 더 많은 일을 해낼 수 있다",
  "혼자서 더 많은 일을 해낼 수 있다.<br>1 Human + AI ≈ 2 Humans<br>P&amp;G 직원 791명의 제품 혁신 실험에서 비슷한 수준의 결과물 품질을 기록.<br>출처: Dell’Acqua et al., The Cybernetic Teammate (2025).",
  "<b>사람 1명 + AI가 사람 2명과 비슷한 품질</b>을 냈다는 P&amp;G 실험 결과를 인용합니다."),
 ("s06","6:37–8:07","03 개인 업무 시스템 — 흩어진 업무 정보를 모아 ‘나를 이해하는 AI’를 만든다",
  "흩어진 업무 정보를 모아, 나를 이해하는 AI 시스템을 구축한다.<br>Shared Context Layer (Second Brain): Knowledge 내가 아는 것 · Context 일에 관련된 모든 정보 · Principles 나의 판단 기준 · Playbooks 나의 일하는 방식<br>연결된 출처: Google Docs, Google Calendar, Workplace, Figma, Slack, AI chat",
  "문서·캘린더·Figma·Slack 등에 흩어진 정보를 <b>‘Shared Context Layer(세컨드 브레인)’</b> 하나로 모읍니다. 내가 아는 것(Knowledge), 일의 맥락(Context), 판단 기준(Principles), 일하는 방식(Playbooks)이라는 네 칸으로 나눠 AI가 나를 이해하도록 만드는 구조입니다."),
 ("s07","8:10–8:50","03 개인 업무 시스템 — 일할수록 나의 AI도 성장한다",
  "일할수록 나의 AI도 성장한다.<br>Shared Context Layer: 미팅 · 회사 게시판 · AI와 채팅 · 모든 결과물 · 피드백 · 의사 결정<br>Human: 목표·방향·판단 ↔ AI Agent: 조사·탐색·실행 → 결과물 → 다시 Shared Context Layer로 (순환)",
  "사람은 <b>목표·방향·판단</b>을, AI 에이전트는 <b>조사·탐색·실행</b>을 맡습니다. 그 결과물과 미팅·피드백·의사결정이 다시 컨텍스트에 쌓이므로, 일할수록 AI가 나에게 더 잘 맞게 됩니다."),
 ("s08","8:51–10:46","03 개인 업무 시스템 — 인간과 AI의 협업으로 개인의 역량을 증폭한다",
  "인간과 AI의 협업으로 개인의 역량을 증폭한다.<br>Shared Context Layer (공유된 업무 맥락) → AI Agent (업무 파악·계획·역할 분배) → Human (목표·방향·판단) + AI Agent (조사·탐색·실행) → Amplified Outcomes (개인의 한계를 넘어선 성과)",
  "공유된 맥락을 바탕으로 AI 에이전트가 <b>업무를 파악하고 계획하고 역할을 나눈 뒤</b>, 사람과 실행 에이전트가 함께 일해 개인 한계를 넘는 결과를 낸다는 구조입니다. 이 슬라이드에 약 2분을 머물렀습니다."),
 ("s09","10:48–11:12","04 조직 구조 — 팀도 더 적은 인원으로 큰 성과를 내는 구조로 재편된다",
  "팀도 더 적은 인원으로 큰 성과를 내는 구조로 재편된다.<br>기존 프로젝트 30명 · 12–18개월 → AI-native 프로젝트 6명 · 2개월<br>AWS, How frontier teams are reinventing AI-native development (2026)",
  "개인뿐 아니라 팀 단위도 바뀐다는 근거입니다. <b>30명·12~18개월 걸리던 프로젝트를 6명이 2개월에</b> 해낸 AWS 사례를 듭니다."),
 ("s10","11:14–11:55","04 조직 구조 — 작은 팀, 유연한 역할, 목표 중심의 팀 구성",
  "작은 팀, 유연한 역할, 목표 중심의 팀 구성.<br>Coinbase 1명 (1인 팀 실험) · Meta 3–4명 (소규모 Tech Pod 실험) · Atlassian 3–4명 (Zero-to-one Squad) · Amazon 6명 (AI-native 프로젝트 팀)<br>출처: Coinbase CEO 발표, Meta 관련 보도, DX CTO 인터뷰 (Atlassian), AWS 사례 (2026). 실험 및 프로젝트 사례.",
  "여러 빅테크가 <b>1~6명 규모의 작은 팀</b>을 실험하고 있다는 사례 모음입니다. 슬라이드에도 ‘실험 및 프로젝트 사례’라고 적혀 있어, 회사 전체의 표준 구조라는 뜻은 아닙니다."),
 ("s11","11:57–16:05","05 프로덕트 개발 프로세스 — 실행은 빨라져도, 방향은 저절로 정해지지 않는다",
  "실행은 빨라져도, 방향은 저절로 정해지지 않는다.<br>단계: 이해·문제 정의 → 탐색·제작 → 합의·판단 → 구현·검증<br>AI가 가속하는 일: 정보 종합·가설 탐색 / 시안·프로토타이핑 / 논의 요약·자료 제작 / 코드 생성·결과 분석<br>사람이 집중해야 하는 일: 고객 이해·문제 정의 / 방향 설정 / 합의·의사결정 / 최종 검증·다음 방향 설정",
  "제품 개발 네 단계마다 <b>AI가 빠르게 해 주는 일</b>과 <b>사람이 붙잡아야 하는 일</b>을 나눈 표입니다. 라운드 1에서 가장 오래(약 4분) 머문 슬라이드입니다."),
 ("s12","16:09–16:40","06 병목의 이동 — 핵심 병목은 ‘정의·합의·판단’으로 이동했다",
  "핵심 병목은 '정의·합의·판단'으로 이동했다.<br>Before: 문제 정의 → <b>탐색·제작</b> → 합의·판단 → <b>구현·검증</b> (빨간 강조 = 병목)<br>After: <b>문제 정의</b> → 탐색·제작 → <b>합의·판단</b> → 구현·검증",
  "예전에는 <b>만들고 구현하는 단계</b>가 시간을 가장 많이 잡아먹었다면, 이제는 <b>무엇을 풀지 정하고 합의하고 판단하는 단계</b>가 병목이 되었다는 결론입니다."),
 ("s13","16:42–17:01","Round 1 Summary",
  "더 적은 인원으로, 더 빠르게 만드는 지금, 성패는 '정의 · 합의 · 판단'에 달려 있습니다.", None),
]
R2 = [
 ("s26","26:39–26:56","Round 2 · AI 시대, 디자이너의 역할은 어떻게 달라지는가?",
  "Round 2 / AI 시대, 디자이너의 역할은 어떻게 달라지는가?", None),
 ("s27","27:00–27:54","비유 사진 · 손으로 빚는 도공 vs 공장 생산 라인",
  "(텍스트 없음) 왼쪽: 물레 앞에서 그릇을 직접 빚는 도공들(흑백 사진) / 오른쪽: 흰 그릇이 대량으로 흘러가는 공장 컨베이어",
  "다음 슬라이드의 비유를 준비하는 사진입니다. <b>손으로 하나씩 만들던 시대에서 대량 생산의 시대로</b> 바뀐 장면을 디자이너의 변화에 빗댑니다."),
 ("s28","27:56–28:47","01 역할의 변화 — 직접 만드는 일에서, 방식과 방향을 설계하는 일로",
  "직접 만드는 일에서, 방식과 방향을 설계하는 일로.<br>Making: 그릇을 직접 만든다. / Directing: 어떤 그릇을 어떻게 만들지 결정한다.",
  "그릇 비유입니다. 그릇을 <b>직접 빚는 일(Making)</b>에서 <b>어떤 그릇을 어떻게 만들지 정하는 일(Directing)</b>로 무게가 옮겨 갑니다."),
 ("s29","28:51–29:19","01 역할의 변화 — 만드는 사람에서, 방식과 방향을 설계하는 사람으로",
  "만드는 사람에서, 방식과 방향을 설계하는 사람으로.<br>Maker: 주어진 문제를 해결하고 결과물을 직접 만든다. / Director: 문제와 방향을 정의하고 과정을 설계하며 최종 품질을 책임진다.",
  "같은 비유를 디자이너에게 적용합니다. Maker는 <b>주어진 문제를 풀고 결과물을 만드는</b> 사람이고, Director는 <b>문제와 방향을 정하고 과정을 설계하며 최종 품질을 책임지는</b> 사람입니다."),
 ("s30","29:20–30:05","From Maker to Director.",
  "From Maker to Director.<br>직접 만드는 사람에서, 무엇이 옳은지 기준을 세우고, 방향을 그리며, 더 나은 선택을 이끄는 사람으로.",
  "세션 전체를 꿰는 메시지 슬라이드입니다. 디자이너는 <b>기준을 세우고, 방향을 그리고, 더 나은 선택을 이끄는 사람</b>이 되어야 한다는 것입니다."),
 ("s31","30:07–30:14","02 단계별 실천 — 각 단계에서, 디자이너는 무엇에 더 집중할까?",
  "각 단계에서, 디자이너는 무엇에 더 집중할까?<br>이해·문제 정의: 왜 만드는가 / 탐색·제작: 솔루션 선별 / 합의·판단: 최선의 솔루션 합의 / 구현·검증: 의도대로 작동 검증<br>(이해·문제 정의, 합의·판단 칸이 빨간색으로 강조)",
  "라운드 1의 네 단계를 다시 꺼내, 디자이너가 단계마다 어디에 집중할지 정리합니다. 빨간색으로 강조된 <b>문제 정의</b>와 <b>합의·판단</b>이 핵심입니다. 이어지는 네 장이 단계별 Before/After입니다."),
 ("s32","30:16–31:55","문제 정의 — ‘무엇’보다 ‘왜’를 먼저 정의한다",
  "'무엇'보다 '왜'를 먼저 정의한다.<br>Before: 리서치 인사이트 + 기존 테스트 결과 → 기획서 · 자료 수집과 정리에 시간 소모<br>After: AI 초안(✓/✗ 검토) → 기획서 · AI가 맥락과 가정을 정리하면, 우리는 풀어야 할 문제를 가려냅니다.",
  "예전에는 자료를 모으고 정리하는 데 시간을 썼습니다. 이제는 <b>AI가 맥락과 가정을 초안으로 정리하고, 디자이너는 그중 무엇이 맞고 틀린지 가려 진짜 풀 문제를 고릅니다.</b>"),
 ("s33","31:59–33:04","탐색·제작 — 넓고 빠르게 탐색하고, 최선의 솔루션을 선별한다",
  "넓고 빠르게 탐색하고, 최선의 솔루션을 선별한다.<br>Before: 빈 보드 → 팀의 첫 아이디어 · “어떤 아이디어가 있을까요?”<br>After: AI의 초안 → 팀의 최선안 선택 · “뭘 살리고, 어떻게 발전시킬까요?”",
  "출발점이 바뀝니다. 빈 보드에서 아이디어를 짜내는 대신 <b>AI가 낸 여러 초안에서 시작해 무엇을 살리고 어떻게 발전시킬지</b>를 묻습니다."),
 ("s34","33:06–35:42","합의·판단 — 차이를 보여주고, 합의를 이끈다",
  "차이를 보여주고, 합의를 이끈다.<br>시안 A vs 시안 B<br>Before “사용자 입장에서 뭐가 좋아져요?” → After 프로토타입·비전 영상으로 핵심 가치 직관화<br>Before “A랑 B는 뭐가 달라요?” → After 트레이드오프 비교로 각 안의 득실 확인<br>Before “이런 이런 부분이 걱정인데요?” → After 사전 피드백 점검으로 리스크 미리 대비",
  "회의에서 자주 나오는 세 가지 질문에 <b>미리 답을 준비해 가는</b> 방식입니다. 가치는 프로토타입이나 비전 영상으로 보여 주고, 차이는 트레이드오프로 비교하고, 걱정은 사전 피드백으로 먼저 막습니다. 약 2분 반을 머물렀습니다."),
 ("s35","35:45–38:29","구현·검증 — 제품이 처음 의도한 대로 작동하도록 직접 개선한다",
  "제품이 처음 의도한 대로 작동하도록 직접 개선한다.<br>Before: 취소/저장 버튼 간격 -20px → 말과 문서로 수정 요청<br>After: ActionBar.css <code>.actions { gap: 30px → 10px }</code> → AI로 직접 수정한 코드 제안",
  "구현 결과가 의도와 다를 때 말이나 문서로 고쳐 달라고 하는 대신, <b>AI로 코드를 직접 고쳐 제안</b>합니다. 예시는 버튼 간격(gap)을 30px에서 10px로 바꾸는 CSS 수정입니다. 약 3분을 머물렀습니다."),
 ("s36","38:31–41:46","Round 2 Summary",
  "이제 디자이너의 핵심은 '잘 만드는 것'을 넘어, '왜 만들지 정의하고, 최선을 판단하고, 팀의 합의를 이끄는 것'입니다.", None),
]
R3 = [
 ("s49","51:04–51:36","Round 3 · AI 시대, 어떻게 성장해야 하는가?",
  "Round 3 / AI 시대, 어떻게 성장해야 하는가?", None),
 ("s50","51:38–54:15","질문 던지기 — 제품의 성공을 위해 무엇이 필요한가?",
  "디자인 기본기? / AI 활용 능력? / 개발? 비즈니스? → 제품의 성공을 위해 무엇이 필요한가?",
  "흔히 떠올리는 후보(디자인 기본기, AI 활용, 개발, 비즈니스)를 늘어놓은 뒤, 질문을 <b>‘무엇을 배워야 하나’에서 ‘제품 성공에 무엇이 필요한가’로</b> 바꿉니다."),
 ("s51","54:17–56:50","01 성장의 방향 — 직무의 경계가 아닌, 제품의 성공을 중심으로",
  "직무의 경계가 아닌, 제품의 성공을 중심으로.<br>역할 중심 (Product / Design / Engineering이 분리) — 나의 역할은 무엇인가?<br>→ 임팩트 중심 (세 영역이 겹치는 가운데 Product Success) — 무엇에 기여할 수 있는가?",
  "‘내 역할이 뭐지?’라는 질문을 <b>‘제품 성공에 무엇을 기여할 수 있지?’</b>로 바꾸라는 제안입니다. 기획·디자인·개발의 경계보다 세 영역이 겹치는 곳을 봅니다."),
 ("s52","56:52–58:00","01 성장의 방향 — 내가 풀고 싶은 문제와 제품 성공이 만나는 곳에서 시작한다",
  "내가 풀고 싶은 문제와 제품 성공이 만나는 곳에서 시작한다.<br>벤 다이어그램: 내가 풀고 싶은 문제 ∩ 제품 성공에 필요한 일 = 성장의 시작점",
  "성장의 출발점은 <b>내가 풀고 싶은 문제</b>와 <b>제품 성공에 필요한 일</b>이 겹치는 곳입니다."),
 ("s53","58:02–60:23","02 성장의 방법 — AI를 작업 도구가 아닌, 학습 파트너로 활용한다",
  "AI를 작업 도구가 아닌, 학습 파트너로 활용한다.<br>AI for Execution: Me → AI → Outcome · 결과물을 얻는다.<br>AI for Learning: Me ⇄ AI (순환) · 역량을 얻는다.",
  "AI에게 일을 시켜 <b>결과물만 받으면(Execution)</b> 나에게 남는 것이 적습니다. AI와 주고받으며 <b>배우면(Learning)</b> 역량이 남습니다."),
 ("s54","60:27–60:48","02 성장의 방법 — ‘정의·합의·판단’을 잘 해내기 위한 세 가지 훈련",
  "'정의·합의·판단'을 잘 해내기 위한 세 가지 훈련<br>정의: 문제를 넓게, 깊게 본다 (다각도로 보는 시야)<br>합의: 동료의 목표와 언어를 배운다 (협업을 여는 소통)<br>판단: 많이 해보고 결과에서 배운다 (경험으로 쌓는 감각)",
  "라운드 1에서 나온 병목인 <b>정의·합의·판단</b>을 각각 어떻게 훈련할지 정리한 목차 슬라이드입니다. 다음 세 장이 하나씩 풀어 설명합니다."),
 ("s55","60:51–62:57","정의 역량 키우기 — 여러 관점으로 문제를 넓게, 깊게 본다",
  "여러 관점으로 문제를 넓게, 깊게 본다.<br>하나의 문제 ← Business: 비즈니스 목표가 무엇인가? / User: 누가, 왜 불편한가? / Design: 어떤 경험이어야 하나? / Engineering: 무엇이 가능하고, 얼마나 드나?",
  "한 문제를 <b>비즈니스·사용자·디자인·엔지니어링</b>이라는 네 관점의 질문으로 봅니다."),
 ("s56","62:59–65:00","합의 역량 키우기 — 함께 일하는 동료의 목표와 언어를 이해한다",
  "함께 일하는 동료의 목표와 언어를 이해한다.<br>PM (비즈니스 목표·지표·우선순위): “이 안은 전환율 지표를 높여 비즈니스 목표에 기여해요.”<br>Engineering (구조·비용·제약): “기술적 제약을 고려해, 개발 공수를 최소화한 안이에요.”<br>Leadership (임팩트·리스크·방향): “리스크는 줄이면서, 장기 방향에 가장 큰 임팩트를 내는 안이에요.”",
  "같은 안을 설명해도 <b>듣는 사람의 언어로</b> 말해야 합니다. PM에게는 지표, 엔지니어에게는 공수와 제약, 리더십에게는 리스크와 장기 임팩트로 이야기하는 예시 문장을 보여줍니다."),
 ("s57","65:02–66:45","판단 역량 키우기 — 직접 결정해 보고, 그 결과에서 배운다",
  "직접 결정해 보고, 그 결과에서 배운다.<br>01 예상·기준 (내가 기대하는 결과) → 02 시도 (작게, 빨리 만들기) → 03 실제 확인 (사용자 반응과 데이터) → 04 비교·기록 (왜 달랐는지 기록) → 판단 기준 수정 → 다시 01<br>내 예상과 실제 결과를 비교하고, 판단이 바뀐 이유를 다음 선택에 반영한다.",
  "판단력은 <b>예상을 적고 → 작게 시도하고 → 실제 결과를 확인하고 → 왜 달랐는지 기록하는</b> 반복으로 쌓입니다. 기록한 차이로 다음 판단 기준을 고칩니다."),
 ("s58","66:47–67:06","03 성장의 마인드셋 — 지금이 오히려 가장 빠르게 성장할 기회다",
  "지금이 오히려 가장 빠르게 성장할 기회다.<br>맥락을 더 빨리 파악한다. / 다른 직무를 더 깊이 이해한다. / 판단 경험을 더 짧은 시간에 쌓는다.<br>(그래프: 시간에 따른 역량 — ‘AI와 함께’ 곡선이 ‘예전’ 점선보다 가파르게 상승)",
  "AI 덕분에 <b>맥락 파악, 다른 직무 이해, 판단 경험</b>이 모두 빨라지므로, 지금이 오히려 성장 속도를 높일 기회라는 메시지입니다. 그래프는 개념도이며 실제 측정값이 아닙니다."),
 ("s59","67:09–69:58","03 성장의 마인드셋 — 비교하는 속도를 멈추고, 나만의 질문에 집중한다",
  "비교하는 속도를 멈추고, 나만의 질문에 집중한다.<br>타인의 속도: 트렌드와 툴을 쫓느라 조급해진다. (Claude Code, PRD 작성, Figma Make, AI skills, 지표 분석, 영상 AI, API 설계, Cursor, 시장 조사, 3D 툴, 코딩, 프롬프트, 시스템 설계, 로드맵, 브랜딩)<br>나의 기준: 내 질문에 답하기 위한 것만 남긴다. (내가 풀고 싶은 문제 ∩ 제품 성공에 필요한 일 = 지금 배울 것)",
  "쏟아지는 툴과 트렌드를 다 따라가려 하지 말고, <b>‘내가 풀고 싶은 문제 × 제품 성공’에 필요한 것만 지금 배우라</b>는 결론입니다. 약 3분을 머물렀습니다."),
 ("s60","70:00–70:41","Round 3 Summary",
  "남들의 속도가 아닌 제품의 성공과 나의 문제를 기준으로, AI와 함께 나만의 역량을 넓혀가세요.", None),
]

def round_block(rows):
    out=[]
    for sid,t,title,text,summ in rows:
        if summ is None:
            out.append(f'<div class="card summary"><p class="t">{t}</p><h4>{E(title)}</h4><p class="big">{text.split("/")[-1].strip() if "Round" in title and "Summary" not in title else text}</p>{slide_ev(sid,t,text)}</div>')
        else:
            out.append(f'<div class="card"><p class="t">{t}</p><h4>{E(title)}</h4><p>{summ}</p>{slide_ev(sid,t,text)}</div>')
    return "\n".join(out)

# ---------- Q&A ----------
def q(text, tag="", note=""):
    return f'<li>{f"<span class=tag>{tag}</span> " if tag else ""}{text}{f"<span class=note>{note}</span>" if note else ""}</li>'

QA1_HL = [
 ("17:32 전후","h_1054","[라운드1] 세컨브레인은 개인별로 다 직접 빌드하는 건가요? 지나님이 직접 개인 에이전트를 빌딩하신 건지, 팀 단위로 담당자가 따로 있는지 궁금합니다. 또 어떤 방식으로 에이전트를 구축했으며, 주로 어떤 툴을 쓰시는지도 궁금해요"),
 ("19:37 전후","h_1179","세컨브레인과 AI Agent를 활용하면 컨텍스트도 잘 이해하게 되면서 작업 효율성도 올라가고 정말 좋을 것 같은데요.. 구체적으로 어떤 툴을 활용해서 어떤 프로세스를 통해 이런 시스템을 구축하셨나요? (작성자: 조용주)"),
 ("21:04–21:20","h_1270","[라운드1] 프론트엔드와의 디자인 핸드오프 과정이 궁금합니다! 예전: 디자인을 피그마에 제작 후 링크를 전달 / 지금 제 회사: 스토리북에 있는 디자인 시스템을 기반으로 화면 구현해서 그걸 전달합니다. 다른 회사들은 어떻게 핸드오프 워크플로우가 변화했는지 궁금합니다!"),
 ("23:18–23:27","h_1405","[라운드1] 메타는 보안 환경이 어떤지 궁금합니다. 한국 기업은 보안이 까다로워서 클로드 설치하는 것도 꽤 많은 절차를 거쳐야 하거든요. 슬랙이나 구글드라이브는 당연히 막혀있습니다.."),
 ("24:36–25:12","h_1490","[라운드1] 이전에 PM으로 일할 때는 만드는 비용(리소스)이 의사결정에 주요한 기준이었는데, 이제는 주로 어떤 기준으로 의사결정을 내리는지 궁금합니다. 고객 임팩트 위주로만 내리시는 걸까요?"),
 ("26:00–26:08","h_1563","[라운드 1] 회사 업무에서 AI 도입과 사용하는 범위가 늘어나면서 하이어링하는 과정에도 변화가 생겼을까요? 예를 들면 선호하는 level (jr, sr, etc.) 또는 experience가 새롭게 바뀐 게 있는지 궁금합니다."),
]
QA1_OTHER = [
 "[라운드1] 문제정의나 기획은 PM이나 DA도 할 수 있고, UI도 대강 AI가 할 수 있는데 디자이너가 하는 일이 UI 검수나 비주얼라이징으로 납작해지는 경향이 있지는 않는지 궁금합니다.",
 "[라운드1] 대기업의 경우 AI 활용에 있어서 보안 이슈나 제약사항은 없는지 궁금합니다. 또 대기업처럼 레거시 화면들이 많은 경우 프로덕트의 전체적인 케이스를 고려해서 AI가 시안 만드는 데 어려움이 있더라구요. 최근에는 시안 제작 시 디자이너도 피그마를 켜지 않고 AI 활용해서 만들기도 하는데 그런 경우 히스토리나 버전관리가 어렵기도 하더라구요. 비슷한 사례가 있는지, 있다면 위 어려움들을 어떻게 해결하시는지 궁금합니다.",
 "[라운드1] 사람이 집중해야 하는 일에 문제정의, 합의 판단이 중요해진 것 같은데요. (AI)와 협업할 때 더 좋은 성과를 내기 위해서 사람이 집중해야 하는 일을 더 잘하려면 어떻게 하면 좋을지 궁금합니다.",
 "[라운드1] UI/UX 업무 중 이슈에 대한 합의/판단 과정에서 AI가 해줄 수 있는 부분과 해줄 수 없는 부분에 대한 구체적인 예시를 (들어주실) 수 있을까요? 어떤 부분들을 아직 인간의 판단 하에 두는지 궁금합니다.",
 "[그 외] 영어로 크리틱에 참여해야 할 때 비원어민 디자이너로서 빠르게 적응하고 의견을 내고 싶은데 시간이 지나도 쉽지 않은 것 같습니다. 혹시 극복해보신 경험이 있으신지, 실제로 하셨던 방법이 궁금해요. (추천 5)",
 "커리어를 탄탄하게 잘 쌓아오신 것 같아요. 어떤 기준으로 커리어를 쌓아오셨나요? 앞으로는 도메인보다 AI와 밀접하게 일할 수 있는 환경이 중요할까요? → 라운드 3 Q&A(86:40)에서 강조 표시됨",
 "저는 산업군으로 본다면 지나님하고 같은 군에 있지만, 펑션으로 보면 완전히 다른 HR에 있습니다. 싱가폴에 20여 년 정도 살고 있고요. 디자인 쪽으로 넘어오고 싶은데, 어떤 식으로 접근하는 것이 좋은지, 지나님의 견해가 궁금해요 (작성자: B)",
]
QA2_HL = [
 ("42:08–42:44","h_2562","[라운드2] 방금 말씀하신 시니어로의 빠른 승진은 해외에선 visibility나 영어실력이 중요하다고 느껴졌어요. 어떻게 이겨내고 계신가요?"),
 ("43:41 전후","h_2621","[라운드2] 디자인은 타 직무에 비해서 늘 성과에 대한 측정이 모호하다는 고민을 종종 합니다. 실리콘밸리 혹은 지나님께서는 디자인이 어떤 성과를 불러왔는지 정량적으로 측정하는 방법이 있는지 궁금합니다. (추천 9 · 사전 질문 중 최다)"),
 ("47:06–48:34","h_2860","[라운드2] 질문이 묻혀 다시 보냅니다. 1. 빅테크는 레퍼럴이 최근 거의 필수적인 수준이던데, 최근 입사하신 주변 분들이 실제로 레퍼럴을 통해 많이 오시는지, 지나님은 어떻게 레퍼럴을 구하셨는지 궁금합니다. 2. 시니어 외엔 채용이 멈춰 있는데, 미들급 이하가 빅테크를 진입하기 위해 실질적으로 어떤 액션을 취할 수 있을지 궁금합니다."),
 ("49:53–50:44","h_3020","[⭐라운드2⭐] 개발자, 디자이너뿐만 아니라 많은 사무직들이 결국 사라지게 된다는 이야기가 많은데요. 인간이 일하는 패턴을 다 학습하고 나면 정말 최소한만 고용할 것 같아요. 메타도 직원들의 컴퓨터를 다 기록한다고 들었어요. 당장은 판단, 조율을 인간이 한다 해도 시간이 지나면 결국 AI가 판단 능력까지 좋아질 수 있을 것 같아서요. 앞으로 얼마나 더 일할 수 있다고 생각하실까요? 먼 미래에 대한 준비도 어떻게 하고 계신지 궁금해요."),
]
QA2_OTHER = [
 "[라운드2] 한국 회사에서는 디자이너가 직접 코드 수정까지 접근하는 게 어려운 경우가 많은데 메타에서는 디자이너가 직접 코드를 에디터하고 배포할 수 있는 환경이 마련되어 있는지 궁금합니다",
 "[라운드2] UX 리서처로 근무하고 있는데요! AI로 인해 방식과 방향을 고민하는 데 더 오랜 시간을 쓰신다고 하셨는데, 혹시 디자이너와 리서처의 R&amp;R은 구분되지 않는다고 보실까요??? 요즘 AI로 인해 대체 위기를 느낍니다 ^^;; ㅠㅠㅠ → 라운드 3에 보완해 다시 올라옴(76:28 강조)",
 "[라운드2] AI가 UX의 핵심 부분까지 대체할 수 있다고 생각하시나요? 유저 리서치, 관찰, 공감, 발견, 인터뷰 같은 부분이요.",
 "[라운드2] AI로 이미지 생성이나 제품 빌딩의 진입장벽이 매우 낮아진 요즘, 대다수의 사람들은 AI가 뽑아주는 디자인을 만족하는 것 같습니다. 디자이너로서 더 나은 비주얼을 고민하는 게 의미가 없다고 느껴지는데요. 스타일의 완성도는 정말 디자이너처럼 시각적 민감도가 높은 일부 사람에게만 중요했던 걸까요?",
 "[라운드2] 주니어 디자이너와 시니어 디자이너의 차이가 무엇인가요? 스킬적인 부분에서 체감하신 차이가 궁금해요!",
 "[라운드2] 최근 메타의 UI/UX 디자이너들도 피그마에서 직접 디자인하는 비율이 현저히 줄어들었나요? 2~3년 전만 하더라도 디자이너들이 직접 피그마에서 화면을 만들었는데, 최근에는 프롬프트로 디자인을 만들고 수정하는 것 같습니다. 메타에서는 UI/UX 디자이너들이 실제로 어떤 프로세스로 일하는지 궁금합니다.",
 "[라운드2] 문제와 방향을 정의하고 결정하는 일까지 AI가 더 잘하게 될 수도 있지 않을까요? 어떻게 생각하시는지 궁금해요",
 "[라운드 2] 합의 판단을 위한 방식으로, 차이를 보여주고 합의를 이끈다라고 하셨는데, 합의 판단을 위한 방식으로 조금 더 자세한 예시를 말씀해주실 수 있으실까요? (추천 3)",
 "[라운드2] 저는 현재 파이 프리코스 2기를 수료하고, AI 리서치 회사에 브랜드 디자이너로 계약해 일하고 있는 대학생입니다. 요즘 제 고민은 AI 덕분에 시안을 만드는 비용이 0에 가까워지면서, 주변에선 주니어에게 기대하는 게 ‘만드는 능력’에서 ‘고르는 능력’으로 옮겨간다고들 해요. 그런데 고르는 능력은 경력 없이 증명하기가 어렵잖아요. 예전에는 디자이너를 대체할 수 없는 이유가 ‘만드는 손’에 있었다면, 지금 디자이너가 의사결정 테이블에서 가장 큰 영향력을 갖는 순간은 언제라고 생각하실까요?",
 "[라운드2] 저는 현재 인하우스 브랜드 디자이너로 근무하며 웹과 앱 콘텐츠, 마케팅 캠페인, 오프라인 브랜딩 등 다양한 영역의 디자인 업무를 담당하고 있습니다. 메타의 AI 광고 이미지 생성 모델을 개선하셨을 때, AI가 생성한 디자인 품질을 판단하고 개선하기 위해 어떤 디자인 원칙과 평가 기준을 활용하셨는지 궁금합니다.",
 "[라운드2] 미국에서 6년 차 인하우스 (프로덕트?) 디자이너로 일하고 있습니다! 최근 주변 프로덕트 디자이너들과 이야기를 나누거나 링(크드인)… <i>(이후 문장은 화면에서 잘려 확인하지 못했습니다)</i>",
 "1. 사용자의 이익과 비즈니스 목표가 다른 경우도 있을 것 같은데, (사용자에겐 불이익이지만 비즈니스적으로 이익을 얻기 위한 다크패턴 등) 이런 경우에는 어떤 기준을 통해서 의사결정을 하시나요? 2. 인스타그램 관련 프로젝트 경험이 있으신가요? 있다면 어떤 프로젝트였는지 궁금합니다! <i>(라운드 표기는 화면에서 확인하지 못함)</i>",
]
QA3_HL = [
 ("71:12–72:15","h_4300","[라운드 3] 이직을 하실 때 직무를 바꾸셨었는데 어떻게 대외적으로 커리어를 어필하셨나요? 요즘은 인스타나 스레드 등에서 작업 결과나 과정을 콘텐츠로 만들면서 어필하더라구요..! 지나님만의 어필 경험이 궁금합니다!"),
 ("72:48 전후","h_4368","[라운드3] UX 리서처로 근무하고 있는데요! AI로 인해 방식과 방향을 고민하는 데 더 오랜 시간을 쓰신다고 하셨는데, – 이제 직무 간 경계가 흐려지고 있는 만큼 디자이너와 리서처의 R&amp;R은 구분되지 않는다고 보시는지? – 저는 AI 시대에 오히려 빠르게 lean하게 사용자를 만나보고 사용성 테스트를 해보는 게 중요해 보이는데, 해외 빅테크에서는 어떻게 일하는지도 궁금합니다."),
 ("75:39–76:05","h_4560","[라운드3] 세컨드브레인을 클로드 에이전트로 설계하셨는데 슬랙으로 엮으신 이유가 있을까요? 에이전트에 바로 명령하지 않고 슬랙을 거치는 이유가 궁금해요."),
 ("76:28–77:23","h_4630","[라운드3] 말씀하신 것처럼 회사의 비즈니스적 니즈와 저와 잘 안 맞아요, 스스로 문제를 정의하는 것보다 대표가 원하는 일을 해줘야 좋아하거든요. 그래서 이직을 위해 문제정의 → 적용 → 개선되는지 확인해보며 개인 프로젝트를 이것저것 진행해보고 있어요. 잘하고 있는 걸까요"),
 ("86:40 전후","h_5202","커리어를 탄탄하게 잘 쌓아오신 것 같아요. 어떤 기준으로 커리어를 쌓아오셨나요? 앞으로는 도메인보다 AI와 밀접하게 일할 수 있는 환경이 중요할까요?"),
 ("88:52–91:00","h_5400","[라운드 2] 문제 정의 단계에서 AI 활용하신다는 부분이 인상 깊었는데요, 기존에는 테스트 결과나 데이터를 가지고 문제 정의하고 솔루션 탐색했다면, AI 활용한 이후에는 구체적으로 어떻게 달라졌는지 궁금해요 (제가 놓친 것일 수도 있지만..) AI가 데이터를 분석해서 문제 정의랑 가설 초안을 제시하는 건지? 아니면 바로 빠르게 프로토타입을 만들고 검증하면서 문제를 구체화시키는 방식인지 궁금해요"),
]
QA3_OTHER = [
 "[라운드3] 직무의 경계가 허물어지고 있는 시대, 프로덕트 디자이너가 프론트뿐만 아니라 백엔드도 만들어서 역제안할 때 개발자와 대화하면서 자연스럽게 개발 용어들도 굉장히 많이 쓰이는데 이제 PD의 역량에는 개발 공부도 포함될까요? (작성자: JS)",
 "[라운드3] 이직하실 때 포트폴리오 어떻게 준비하셨는지 궁금해요! UI 디자인 하시다가 UX로 넓히셨다고 했는데 UX로 넘어가실 때 포트폴리오 구성하셨는지 궁금합니다. 작업하셨던 UI 프로젝트로 UX 역량을 어필하신 건지 궁금합니다.",
 "[라운드3] UX 역량을 향상시키기 위해서는 어떻게 해야 할까요?",
 "AI한테 모든 정보를 제공하는 것에 대한 거부감은 없으셨나요? 저는 계속 두려움이 있어서 최소한으로만 제공하게 돼요..",
 "[그외] 실리콘밸리에 입성하게 되는 데 가장 크리티컬했다고 생각하는 점이 무엇인가요",
 "(재등록 메모) “답변이 된 걸로 잘못 분류가 된 것 같아서 다시 올립니다” — 어떤 질문인지는 화면에서 확인하지 못했습니다.",
]

def hl_list(items):
    out=[]
    for t,hid,text in items:
        out.append(f'<li class="hl"><span class="tag red">{t} 강조</span> {text}'
                   + ev("근거 · 화면 캡처", img(hid, text[:30], f"{t} · 연사 화면에서 이 질문이 파란색으로 선택(강조)되어 있었습니다.")) + '</li>')
    return "\n".join(out)

def other_list(items):
    return "\n".join(f"<li>{x}</li>" for x in items)

# ---------- indirect remarks ----------
INDIRECT = [
 ("“AI로 인해 (일하는) 방식과 방향을 고민하는 데 더 오랜 시간을 쓴다”", "라운드 2·3 질문(UX 리서처) — “…더 오랜 시간을 쓰신다고 하셨는데”", "슬라이드 s11·s12(병목이 정의·합의·판단으로 이동)와도 같은 방향"),
 ("“시니어로 빠르게 승진했다”는 경험담", "라운드 2 질문 — “방금 말씀하신 시니어로의 빠른 승진은…”", "Q&A 42분대. 승진 시기·방법 등 구체적 내용은 확인하지 못했습니다"),
 ("UI 디자인에서 UX로 영역을 넓혔다", "라운드 3 질문 — “UI디자인 하시다가 UX로 넓히셨다고 했는데”", "공개 이력(카카오톡 Product UI/UX 디자이너 → Grab Lead PD)과도 맞습니다"),
 ("이직하면서 직무를 바꾼 적이 있다", "라운드 3 질문 — “이직을 하실 때 직무를 바꾸셨었는데”", "어떤 직무에서 어떤 직무로 바꿨는지는 확인하지 못했습니다"),
 ("세컨드 브레인을 Claude 에이전트로 설계하고 Slack과 연결했다", "라운드 3 질문 — “세컨드브레인을 클로드 에이전트로 설계하셨는데 슬랙으로 엮으신 이유…”", "슬라이드 s06에도 연결 대상으로 Slack과 AI chat이 나옵니다. 구체적인 구성은 확인하지 못했습니다"),
 ("회사의 비즈니스 니즈와 개인이 맞지 않을 수 있다는 취지의 언급", "라운드 3 질문 — “말씀하신 것처럼 회사의 비즈니스적 니즈와 저와 잘 안 맞아요”", "정확한 발언 맥락은 알 수 없습니다(라운드 3의 ‘내가 풀고 싶은 문제 ∩ 제품 성공’ 슬라이드와 관련된 것으로 보입니다)"),
]

def indirect():
    rows="".join(f"<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>" for a,b,c in INDIRECT)
    return f'<table class="tbl"><thead><tr><th>추정되는 연사 발언</th><th>근거(질문 원문)</th><th>메모</th></tr></thead><tbody>{rows}</tbody></table>'

# ---------- gallery ----------
GAL = [("intro_100","0:00–1:50 · 오프닝 (연사 화면)")] + \
      [("s00","1:52–3:19 · 연사 작업 소개"),("s01","3:21–3:52 · 세션 구성")] + \
      [(r[0], f"{r[1]} · {r[2]}") for r in R1] + [(r[0], f"{r[1]} · {r[2]}") for r in R2] + \
      [(r[0], f"{r[1]} · {r[2]}") for r in R3] + [("s88","91:46–92:27 · 안내: 세션 노트"),("s89","92:29–93:08 · 안내: 파이 커뮤니티 채널")]

def gallery():
    return "\n".join(f'<a class="g" href="img/{i}.jpg" target="_blank" rel="noopener"><img loading="lazy" src="img/{i}_t.jpg" alt="{E(c)}"><span>{E(c)}</span></a>' for i,c in GAL)

CSS = """
:root{--ink:#16181d;--sub:#5b616e;--line:#e4e6eb;--bg:#fafaf8;--card:#fff;--red:#d2402a;--navy:#1b2133;--soft:#f3f1ec;--blue:#e8eefc}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.72 "Pretendard","Apple SD Gothic Neo","Noto Sans KR",system-ui,sans-serif;word-break:keep-all}
a{color:var(--red)}
.wrap{max-width:1120px;margin:0 auto;padding:0 22px}
header.hero{background:var(--navy);color:#fff;padding:56px 0 40px}
.hero .kicker{color:#f08a76;font-weight:700;letter-spacing:.04em;font-size:13px;margin:0 0 10px}
.hero h1{font-size:clamp(28px,4.4vw,46px);line-height:1.2;margin:0 0 14px}
.hero h1 em{font-style:normal;color:#ff6b52}
.hero .meta{color:#c9cdd8;font-size:14px;margin:0}
nav.toc{position:sticky;top:0;z-index:5;background:rgba(250,250,248,.94);backdrop-filter:blur(6px);border-bottom:1px solid var(--line)}
nav.toc .wrap{display:flex;gap:6px;overflow-x:auto;padding-top:10px;padding-bottom:10px}
nav.toc a{white-space:nowrap;text-decoration:none;color:var(--ink);font-size:13px;font-weight:600;padding:6px 12px;border-radius:999px;background:#fff;border:1px solid var(--line)}
nav.toc a:hover{border-color:var(--red);color:var(--red)}
section{padding:46px 0 10px}
h2{font-size:26px;margin:0 0 6px}h2 .n{color:var(--red);margin-right:8px}
.lead{color:var(--sub);margin:0 0 22px}
h3{font-size:19px;margin:30px 0 12px}
.alert{background:#fff4f1;border:1px solid #f3c5bb;border-left:5px solid var(--red);border-radius:10px;padding:18px 20px;margin:26px 0 0}
.alert h3{margin:0 0 8px;font-size:17px}.alert ul{margin:6px 0 0;padding-left:20px}
.grid2{display:grid;grid-template-columns:1fr 1fr;gap:18px}
@media(max-width:760px){.grid2{grid-template-columns:1fr}}
.card{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:18px 20px;margin:0 0 14px}
.card h4{margin:0 0 6px;font-size:17px;line-height:1.45}
.card .t{margin:0 0 4px;font-size:12px;font-weight:700;color:var(--red);letter-spacing:.03em}
.card.summary{background:var(--navy);color:#fff;border:0}
.card.summary h4{color:#f08a76;font-size:14px}.card.summary .big{font-size:21px;font-weight:700;line-height:1.5;margin:6px 0 10px}
.card.summary details summary{color:#c9cdd8}
.tldr{display:grid;gap:12px}
.tldr .row{background:#fff;border:1px solid var(--line);border-radius:14px;padding:16px 18px;display:grid;grid-template-columns:92px 1fr;gap:14px;align-items:start}
.tldr .row b.r{color:var(--red);font-size:13px}
.tldr .row p{margin:0}
details.ev{margin-top:10px;border-top:1px dashed var(--line);padding-top:8px}
details.ev summary{cursor:pointer;font-size:13px;font-weight:700;color:var(--sub);list-style:none}
details.ev summary::before{content:"▸ ";color:var(--red)}
details.ev[open] summary::before{content:"▾ "}
.evb{padding:10px 0 2px}
.card.summary .evb{color:#ddd}
.src-label{font-size:12px;font-weight:700;color:var(--sub);margin:10px 0 4px}
blockquote{margin:0;background:var(--soft);border-radius:10px;padding:12px 14px;font-size:14px;color:#333}
.card.summary blockquote{background:#2a3147;color:#e8e8e8}
figure.shot{margin:0}figure.shot img{width:100%;max-width:720px;border-radius:10px;border:1px solid var(--line);display:block}
figure.shot figcaption{font-size:12px;color:var(--sub);margin-top:4px}
.card.summary figure.shot figcaption{color:#aab}
.profile{display:grid;grid-template-columns:1.2fr 1fr;gap:20px}
@media(max-width:820px){.profile{grid-template-columns:1fr}}
.tl{list-style:none;margin:0;padding:0;border-left:3px solid var(--red)}
.tl li{position:relative;padding:0 0 14px 18px}
.tl li::before{content:"";position:absolute;left:-8px;top:8px;width:13px;height:13px;border-radius:50%;background:#fff;border:3px solid var(--red)}
.tl .y{font-size:12px;font-weight:700;color:var(--red)}
.works{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:12px}
.works a{display:block;background:#fff;border:1px solid var(--line);border-radius:12px;padding:14px 16px;text-decoration:none;color:var(--ink)}
.works a:hover{border-color:var(--red)}
.works a b{display:block;margin-bottom:4px}.works a span{font-size:13px;color:var(--sub)}
.works a i{display:block;font-style:normal;font-size:11px;color:var(--red);margin-top:6px;font-weight:700}
.badge{display:inline-block;font-size:11px;font-weight:700;padding:2px 8px;border-radius:999px;background:var(--blue);color:#2b4bb3;margin-right:6px;vertical-align:1px}
.badge.f{background:#e7f6ec;color:#1d7a3e}.badge.g{background:#fff3db;color:#8a5a00}.badge.x{background:#f1f1f1;color:#555}
.timeline{display:grid;grid-template-columns:repeat(9,1fr);gap:4px;margin:6px 0 4px}
.timeline div{font-size:11px;padding:8px 6px;border-radius:8px;background:#fff;border:1px solid var(--line);text-align:center;line-height:1.3}
.timeline .r{background:var(--navy);color:#fff;border:0}.timeline .q{background:var(--soft)}
@media(max-width:760px){.timeline{grid-template-columns:repeat(3,1fr)}}
ul.qs{padding-left:0;list-style:none;margin:0}
ul.qs li{background:#fff;border:1px solid var(--line);border-radius:12px;padding:12px 14px;margin:0 0 10px;font-size:14.5px}
ul.qs li.hl{border-left:4px solid #6c8ff0}
.tag{display:inline-block;font-size:11px;font-weight:700;padding:2px 8px;border-radius:6px;background:var(--blue);color:#2b4bb3;margin-right:4px}
.tag.red{background:#e8eefc;color:#2b4bb3}
.note{display:block;font-size:12px;color:var(--sub)}
.tbl{width:100%;border-collapse:collapse;background:#fff;border:1px solid var(--line);border-radius:12px;overflow:hidden;font-size:14px}
.tbl th,.tbl td{padding:10px 12px;border-bottom:1px solid var(--line);text-align:left;vertical-align:top}
.tbl th{background:var(--soft);font-size:13px}
.gallery{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:12px}
.gallery a.g{display:block;background:#fff;border:1px solid var(--line);border-radius:12px;overflow:hidden;text-decoration:none;color:var(--ink)}
.gallery a.g img{width:100%;display:block;aspect-ratio:16/9;object-fit:cover;background:#111}
.gallery a.g span{display:block;font-size:12px;padding:8px 10px;line-height:1.4}
.gallery a.g:hover{border-color:var(--red)}
footer{padding:40px 0 60px;color:var(--sub);font-size:13px}
.src li{margin-bottom:4px}
.key{background:#fff;border:1px solid var(--line);border-radius:14px;padding:16px 20px}
.key ol{margin:0;padding-left:20px}.key li{margin:4px 0}
"""

def page():
    return f"""<!DOCTYPE html>
<html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>OVERRIDE EP.03 · 성지나(Meta) — AI 시대, 실리콘밸리 디자이너의 요즘 | 솔 디자인 스터디</title>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/static/pretendard.min.css">
<style>{open(os.path.join(TOOLS,"style.css"),encoding="utf-8").read()}</style></head><body>
<header class="hero"><div class="wrap">
<p class="kicker"><a href="../../">솔 디자인 스터디</a> · 2026.12.05 · OVERRIDE EP.03</p>
<h1>From Maker <em>to Director.</em><br>AI 시대, 실리콘밸리 디자이너의 요즘은 어떤가요?</h1>
{yt.one('override')}
<p class="meta">PLAYMAKER 성지나 · Meta Lead Product Designer · 유튜브 라이브 화면 녹화 93분 · 이 페이지 하나로 세션 전체를 복습합니다</p>
</div></header>
<nav class="toc"><div class="wrap">
{yt.HOME}<a href="#limit">⚠ 자료 범위</a><a href="#speaker">1 연사</a><a href="#tldr">2 한눈에</a><a href="#flow">3 진행 순서</a>
<a href="#r1">4 Round 1</a><a href="#r2">5 Round 2</a><a href="#r3">6 Round 3</a><a href="#qa">7 Q&amp;A</a><a href="#indirect">8 간접 발언</a><a href="#gallery">9 슬라이드 전체</a><a href="#gaps">10 확인 못한 것</a><a href="#sources">출처</a>
</div></nav>
<main class="wrap">

<div class="alert" id="limit"><h3>먼저 꼭 알아둘 점: 이 페이지가 담은 것과 담지 못한 것</h3>
<ul>
<li><b>확인된 사실</b> · 원본 녹화 파일(.mov, 93분 23초)에는 <b>소리가 녹음되어 있지 않습니다</b>(오디오 트랙 없음). 그래서 연사가 <b>말로 설명한 내용은 이 페이지에 들어 있지 않습니다.</b></li>
<li><b>확인된 사실</b> · 녹화된 라이브 채팅에서 주최 측(@파이디자인스쿨)이 “다시보기는 따로 제공되지 않는다”고 공지했습니다. 유튜브 검색으로도 다시보기 영상을 찾지 못했습니다.</li>
<li><b>대신 담은 것</b> · ① 화면에 나온 <b>슬라이드 전부</b>(장면 전환 자동 감지로 추출 후 누락 검사) ② 화면에 띄워진 <b>Q&amp;A 질문 원문</b>(연사가 파란색으로 강조한 질문과 시각 포함) ③ 질문에 인용된 <b>연사 발언 단서</b>(추정으로 표시) ④ 공개 자료로 확인한 <b>연사 이력과 작업</b>.</li>
<li><b>보완 방법</b> · 주최 측은 설문에 참여하면 <b>세션 정리 노트를 메일로 보내 준다</b>고 안내했습니다(92분 슬라이드). 노트를 받으면 이 페이지에 발언 내용을 더할 수 있습니다.</li>
</ul>
<p style="margin:10px 0 0;font-size:13px;color:#5b616e">표시 규칙: <span class="badge f">확인됨</span>화면이나 공개 자료에서 직접 확인 · <span class="badge g">추정</span>간접 근거로 짐작 · <span class="badge x">미확인</span>확인하지 못함. 각 요약 아래 <b>▸ 근거</b>를 누르면 원본 화면과 원문이 열립니다.</p>
</div>

<section id="speaker"><h2><span class="n">1</span>연사 · 성지나 (Jina Seong)</h2>
<p class="lead">Meta Lead Product Designer · 서울 → 싱가포르 → 런던 → 실리콘밸리, 15년 경력</p>
<div class="profile">
<div class="card">
<h4>경력 흐름</h4>
<ul class="tl">
<li><span class="y">초기</span><br><b>네이버</b> 디자이너 · <b>카카오(카카오톡)</b> Product UI/UX 디자이너 — “제품 완성도를 파고드는 기본기”를 익힌 시기(행사 소개 글)</li>
<li><span class="y">2018.07 – 2021.02 · 싱가포르</span><br><b>Grab</b> Lead Product Designer — 문화권마다 다른 사용자 기대를 읽고 여러 나라 동료와 일하는 법을 익혔다고 소개</li>
<li><span class="y">2021.04 – · 런던</span><br><b>Meta</b> Product Designer → Lead — 17개 팀이 한 방향으로 움직이도록 이끌었다고 소개</li>
<li><span class="y">실리콘밸리 이동 후</span><br>Meta 광고주용 <b>이미지 생성 AI 제품</b> 출시 (Substack 소개: “Lead Product Designer, Meta Image Gen AI Monetization”)</li>
<li><span class="y">현재 (2026.11 기준)</span><br>Meta의 <b>결제 경험</b>을 만드는 중 · 관심사: AI 시대 디자인의 역할, AI를 활용한 경험, 비즈니스 비전 설계, 팀 리딩</li>
</ul>
{ev("근거 · 출처별 원문 요지", '''<ul>
<li><span class="badge f">확인됨</span> 행사 소개 글(EO 매거진, 2026.11.25): 15년간 서울·싱가포르·런던을 거쳐 Meta 본사, 네이버·카카오·Grab·Meta 런던 경력, 광고주용 이미지 생성 AI 제품 출시, 현재 결제 경험 담당 — <a href="https://eopla.net/magazines/49490" target="_blank">eopla.net/magazines/49490</a></li>
<li><span class="badge f">확인됨</span> 연사 본인 Facebook 프로필 소개란: Grab Lead PD 2018.7.1–2021.2, Meta Product Designer 2021.4.6– London, Naver Designer, KakaoTalk Product UI/UX Designer — <a href="https://www.facebook.com/triangles.jina" target="_blank">facebook.com/triangles.jina</a> (검색 결과 요약으로 확인)</li>
<li><span class="badge f">확인됨</span> ADPList 멘토 페이지: 12년 이상 경력, 자동화 광고 크리에이티브·슈퍼앱·소셜미디어·데이팅·클라우드 서비스 경험 — 작성 시점이 2023년 무렵으로 보여 “15년”과 차이가 나는 것은 시간 경과로 설명됩니다 <span class="badge g">추정</span></li>
<li><span class="badge f">확인됨</span> 세션 화면 1:52–3:19 연사 작업 소개 슬라이드: “Gen AI Image Creative”, “Business Billing &amp; Payment”</li>
<li><span class="badge x">미확인</span> 정확한 입사·이동 연도(실리콘밸리 이동 시점, Lead 승진 시점)와 Meta 제품에서 연사 개인이 맡은 범위</li>
</ul>''' + img("s00","연사 작업 소개 슬라이드","1:52–3:19 · 세션에서 연사가 보여 준 본인 작업 두 가지"))}
</div>
<div>
<div class="card"><h4>세션에서 보여 준 대표 작업 <span class="badge f">확인됨</span></h4>
<p style="margin:0 0 8px;font-size:14px"><b>① Gen AI Image Creative</b> — 광고주의 기존 광고 이미지를 AI가 새 크리에이티브로 바꿔 주는 기능(예시: Ritual 영양제 광고)<br><b>② Business Billing &amp; Payment</b> — 비즈니스용 결제·청구 관리 화면(현재 담당 분야)</p>
{img("s00","Gen AI Image Creative / Business Billing & Payment","세션 1:52 화면")}
</div>
</div>
</div>
<h3>대표 작업·글 바로가기</h3>
<div class="works">
<a href="https://jinaseong.webflow.io/" target="_blank"><b>포트폴리오 사이트</b><span>“Turning Vision into Reality, Together”</span><i>jinaseong.webflow.io</i></a>
<a href="https://jinaseong.webflow.io/redesign-grab-app" target="_blank"><b>Redesign Grab Home Screen</b><span>Grab 앱 홈 화면 리디자인 케이스 스터디</span><i>포트폴리오 · Grab</i></a>
<a href="https://jinaseong.webflow.io/cuppa" target="_blank"><b>Create a Trustworthy Dating App (Cuppa)</b><span>신뢰를 중심에 둔 데이팅 앱 디자인</span><i>포트폴리오</i></a>
<a href="https://www.behance.net/gallery/49001867/SSUP-Social-Media-app-Design" target="_blank"><b>SSUP — Social Media App for Subculture</b><span>서브컬처 커뮤니티용 소셜 앱 디자인</span><i>Behance</i></a>
<a href="https://jinaseong.webflow.io/banner-system" target="_blank"><b>Build a Banner System for Efficiency</b><span>배너 제작 효율화를 위한 시스템</span><i>포트폴리오</i></a>
<a href="https://techcrunch.com/2024/05/07/metas-ai-tools-for-advertisers-can-now-create-full-new-images-not-just-new-backgrounds" target="_blank"><b>Meta 광고주용 생성형 AI 이미지 기능</b><span>연사가 출시했다고 소개된 제품 영역의 공개 기사(2024.05). 연사 개인의 기여 범위는 확인 못함</span><i>TechCrunch · 관련 자료</i></a>
<a href="https://medium.com/@jinaseong/3-practical-tips-to-elevate-your-product-design-portfolio-98317f5b1624" target="_blank"><b>3 Practical Tips to Elevate Your Product Design Portfolio</b><span>포트폴리오 케이스 스터디를 돋보이게 하는 팁 (2024.02)</span><i>Medium</i></a>
<a href="https://medium.com/@jinaseong/from-korea-to-the-world-my-first-step-into-international-career-131f20f3980d" target="_blank"><b>From Korea to the World</b><span>해외 첫 취업기 — Cuppa 발표와 Grab Food 리디자인 콘셉트로 Grab 면접</span><i>Medium</i></a>
<a href="https://jinaseong.substack.com" target="_blank"><b>Jina’s Substack</b><span>뉴스레터</span><i>Substack</i></a>
<a href="https://www.linkedin.com/in/trianglesjina/" target="_blank"><b>LinkedIn</b><span>경력 상세</span><i>linkedin.com/in/trianglesjina</i></a>
<a href="https://adplist.org/mentors/jina-seong" target="_blank"><b>ADPList 멘토 프로필</b><span>커리어·포트폴리오 멘토링</span><i>ADPList</i></a>
</div>
</section>

<section id="tldr"><h2><span class="n">2</span>한눈에 보는 세션 (3줄 요약)</h2>
<p class="lead">각 라운드 마지막 ‘Summary’ 슬라이드 원문입니다. 이 세 문장이 세션의 뼈대입니다. <span class="badge f">확인됨</span></p>
<div class="tldr">
<div class="row"><b class="r">ROUND 1<br>일하는 방식</b><p><b>더 적은 인원으로, 더 빠르게 만드는 지금, 성패는 ‘정의 · 합의 · 판단’에 달려 있습니다.</b><br><span style="color:#5b616e;font-size:14px">AI로 만드는 비용이 급격히 떨어졌고, 팀도 작아지는 중입니다. 그러니 이제 병목은 ‘무엇을 풀지 정하고, 합의하고, 판단하는 일’입니다.</span></p></div>
<div class="row"><b class="r">ROUND 2<br>디자이너의 역할</b><p><b>이제 디자이너의 핵심은 ‘잘 만드는 것’을 넘어, ‘왜 만들지 정의하고, 최선을 판단하고, 팀의 합의를 이끄는 것’입니다.</b><br><span style="color:#5b616e;font-size:14px">From Maker to Director. 그릇을 직접 빚는 사람에서, 어떤 그릇을 어떻게 만들지 정하고 품질을 책임지는 사람으로 바뀝니다.</span></p></div>
<div class="row"><b class="r">ROUND 3<br>성장 방법</b><p><b>남들의 속도가 아닌 제품의 성공과 나의 문제를 기준으로, AI와 함께 나만의 역량을 넓혀가세요.</b><br><span style="color:#5b616e;font-size:14px">AI를 일을 맡기는 도구가 아니라 학습 파트너로 쓰고, 정의·합의·판단을 훈련합니다. 툴 유행보다 ‘내 문제 × 제품 성공’에 필요한 것만 배웁니다.</span></p></div>
</div>
<h3>지금 바로 써먹을 것 (슬라이드에서 뽑은 실천 목록)</h3>
<div class="key"><ol>
<li><b>나만의 세컨드 브레인 만들기</b>: 지식·업무 맥락·판단 기준·일하는 방식을 한곳에 모아 AI가 참조하게 하기 (s06–s08)</li>
<li><b>문제 정의 단계부터 AI 초안 쓰기</b>: AI가 정리한 맥락과 가정을 검토해 진짜 풀 문제를 고르기 (s32)</li>
<li><b>빈 보드 대신 AI 초안에서 출발하기</b>: “뭘 살리고 어떻게 발전시킬까?”를 묻기 (s33)</li>
<li><b>회의 전에 세 질문에 답을 준비하기</b>: 가치는 프로토타입·비전 영상으로, 차이는 트레이드오프로, 걱정은 사전 피드백으로 (s34)</li>
<li><b>디자인 QA를 말 대신 코드 제안으로</b>: AI로 직접 고친 코드를 제안하기 (s35)</li>
<li><b>듣는 사람의 언어로 설명하기</b>: PM에게는 지표, 엔지니어에게는 공수·제약, 리더에게는 리스크·장기 임팩트 (s56)</li>
<li><b>판단 일지 쓰기</b>: 예상 → 작게 시도 → 실제 확인 → 왜 달랐는지 기록 → 기준 수정 (s57)</li>
<li><b>배울 것 고르기</b>: ‘내가 풀고 싶은 문제 ∩ 제품 성공에 필요한 일’에 해당하는 것만 지금 배우기 (s59)</li>
</ol></div>
</section>

<section id="flow"><h2><span class="n">3</span>진행 순서 (93분)</h2>
<p class="lead">화면 전환 시각을 기준으로 정리했습니다. <span class="badge f">확인됨</span></p>
<div class="timeline">
<div>0:00<br>오프닝·인사</div><div>1:52<br>연사 작업·구성</div><div class="r">3:54<br>Round 1 발표</div><div class="q">17:03<br>R1 Q&amp;A</div><div class="r">26:39<br>Round 2 발표</div><div class="q">41:52<br>R2 Q&amp;A</div><div class="r">51:04<br>Round 3 발표</div><div class="q">70:43<br>R3 Q&amp;A</div><div>91:00<br>마무리·안내</div>
</div>
{ev("근거 · 진행 방식", "<p>사전 질문과 현장 질문은 baqs.ai 질문 페이지로 받았습니다. 주최 측은 채팅으로 ‘질문 앞에 라운드 번호를 붙여 달라’, ‘사전 질문은 라운드 시작 때 1차로 답한다’, ‘시간 관계상 모든 질문에 답하지 못할 수 있다’고 안내했습니다(채팅 화면 30:00 전후). 세션 첫 화면 하단 배너: OVERRIDE · EP.03 · TOPIC ‘AI 시대, 실리콘밸리 디자이너의 요즘은 어떤가요?’ · PLAYMAKER 성지나 · META · LEAD PRODUCT DESIGNER · Hosted by Phi Community.</p>" + img("s01","세션 구성","3:21 · 세션 구성 슬라이드"))}
</section>

<section id="r1"><h2><span class="n">4</span>Round 1 · AI는 우리가 일하는 방식을 어떻게 바꾸고 있는가?</h2>
<p class="lead">3:54–17:01 · 흐름: 개인 생산성 → 개인 역량 → 개인 업무 시스템 → 조직 구조 → 개발 프로세스 → 병목의 이동</p>
<div class="key" style="margin-bottom:16px"><b>요약</b> · AI로 <b>만드는 비용</b>이 줄고(Amazon 4.5×, Stampli 68%↓, NVIDIA ~70%↓) <b>1명 + AI ≈ 2명</b> 수준이 되었습니다. 개인은 ‘세컨드 브레인(Shared Context Layer)’으로 AI가 나를 이해하게 만들고, 팀은 1~6명 규모로 작아지고 있습니다. 그 결과 실행은 빨라졌지만 방향은 저절로 정해지지 않으므로, 핵심 병목은 <b>정의·합의·판단</b>으로 옮겨 갔습니다.</div>
{round_block(R1)}
</section>

<section id="r2"><h2><span class="n">5</span>Round 2 · AI 시대, 디자이너의 역할은 어떻게 달라지는가?</h2>
<p class="lead">26:39–41:46 · 흐름: 비유(도공 vs 공장) → Maker에서 Director로 → 단계별 실천 네 가지(문제 정의·탐색·합의·구현)</p>
<div class="key" style="margin-bottom:16px"><b>요약</b> · 디자이너는 그릇을 직접 빚는 <b>Maker</b>에서 무엇이 옳은지 기준을 세우고 방향을 그리는 <b>Director</b>로 바뀝니다. 실제 일은 이렇게 달라집니다. ① 문제 정의: 자료 정리 대신 AI 초안을 검토해 진짜 문제 고르기 ② 탐색: AI 초안에서 출발해 최선안 고르기 ③ 합의: 프로토타입·트레이드오프·사전 피드백으로 회의 질문에 미리 답하기 ④ 구현: 말로 요청하는 대신 AI로 고친 코드 제안하기.</div>
{round_block(R2)}
</section>

<section id="r3"><h2><span class="n">6</span>Round 3 · AI 시대, 어떻게 성장해야 하는가?</h2>
<p class="lead">51:04–70:41 · 흐름: 질문 바꾸기 → 성장의 방향 → 성장의 방법(학습 파트너, 세 가지 훈련) → 성장의 마인드셋</p>
<div class="key" style="margin-bottom:16px"><b>요약</b> · ‘무슨 스킬을 배울까’보다 <b>‘제품 성공에 무엇을 기여할까’</b>를 묻습니다. 출발점은 내가 풀고 싶은 문제와 제품 성공이 겹치는 곳입니다. AI는 결과물을 뽑는 도구가 아니라 <b>학습 파트너</b>로 쓰고, 정의(여러 관점)·합의(동료의 언어)·판단(예상과 결과 비교 기록)을 훈련합니다. 지금은 오히려 성장 속도를 높일 기회이며, 남의 속도와 툴 유행을 좇지 말고 나만의 질문에 집중합니다.</div>
{round_block(R3)}
</section>

<section id="qa"><h2><span class="n">7</span>Q&amp;A · 화면에 나온 질문 전부</h2>
<p class="lead">연사가 화면에 띄운 질문 페이지(baqs.ai)에서 읽어 낸 질문입니다. <b>파란 강조</b>는 연사가 그 시각에 해당 질문을 드래그로 선택해 두었던 것으로, <b>답변 중이던 질문으로 보입니다</b><span class="badge g">추정</span>. <b>답변 내용은 음성이 없어 확인하지 못했습니다</b><span class="badge x">미확인</span>. 질문 문장은 화면 원문을 옮기되 OCR 오류만 바로잡았습니다.</p>

<h3>Round 1 Q&amp;A · 17:03–26:37</h3>
<p style="font-size:14px;color:#5b616e;margin-top:-6px">강조된 질문 (시간순)</p>
<ul class="qs">{hl_list(QA1_HL)}</ul>
<p style="font-size:14px;color:#5b616e">화면에 함께 노출된 다른 질문 (답변 여부 미확인)</p>
<ul class="qs">{other_list(QA1_OTHER)}</ul>
{ev("근거 · Round 1 질문 목록 화면", img("s14","질문 목록","17:03 · 질문 목록 화면") + img("s15","질문 목록","17:30 · 질문 목록 화면"))}

<h3>Round 2 Q&amp;A · 41:52–51:02</h3>
<ul class="qs">{hl_list(QA2_HL)}</ul>
<p style="font-size:14px;color:#5b616e">화면에 함께 노출된 다른 질문 (답변 여부 미확인)</p>
<ul class="qs">{other_list(QA2_OTHER)}</ul>
{ev("근거 · Round 2 질문 목록 화면", img("s37","질문 목록","41:52 · 질문 목록 화면") + img("s41","질문 목록","43:45 · 질문 목록 화면") + img("s43","질문 목록","44:13 · 질문 목록 화면"))}

<h3>Round 3 Q&amp;A · 70:43–91:00 (가장 긴 Q&amp;A, 약 20분)</h3>
<ul class="qs">{hl_list(QA3_HL)}</ul>
<p style="font-size:14px;color:#5b616e">화면에 함께 노출된 다른 질문 (답변 여부 미확인)</p>
<ul class="qs">{other_list(QA3_OTHER)}</ul>
{ev("근거 · Round 3 질문 목록 화면", img("s62","질문 목록","71:05 · 질문 목록 화면") + img("s66","질문 목록","73:16 · 질문 목록 화면") + img("s74","질문 목록","78:10 · 질문 목록 화면") + img("s80","질문 목록","81:33 · 질문 목록 화면"))}
</section>

<section id="indirect"><h2><span class="n">8</span>질문 속에 인용된 연사 발언 <span class="badge g">추정</span></h2>
<p class="lead">음성이 없어 연사 발언은 직접 확인할 수 없습니다. 다만 몇몇 질문이 “~라고 하셨는데”처럼 연사의 말을 인용하고 있어, 연사가 했을 법한 발언의 <b>단서</b>로 정리했습니다. 질문자의 기억이나 해석이 섞였을 수 있으니 사실로 단정하지 마세요.</p>
{indirect()}
</section>

<section id="gallery"><h2><span class="n">9</span>슬라이드 전체 모아보기</h2>
<p class="lead">세션에 나온 화면을 시간순으로 모두 모았습니다(발표 슬라이드 {len(GAL)}장). 누르면 원본 크기로 열립니다. 녹화 화면 전체를 장면 전환 기준으로 다시 검사해, 빠진 발표 슬라이드가 없음을 확인했습니다.</p>
<div class="gallery">{gallery()}</div>
</section>

<section id="gaps"><h2><span class="n">10</span>확인하지 못한 것과 결론이 달라질 조건</h2>
<div class="card"><ul style="margin:0;padding-left:20px">
<li><span class="badge x">미확인</span> 연사가 슬라이드마다 말로 덧붙인 설명, 사례, 수치의 맥락</li>
<li><span class="badge x">미확인</span> Q&amp;A 답변 내용 전부. 강조되지 않은 질문은 답변했는지도 알 수 없습니다</li>
<li><span class="badge x">미확인</span> 0:00–1:50 오프닝과 91:00–91:45 마무리 발언(화면에 연사 얼굴만 나옴)</li>
<li><span class="badge g">주의</span> 슬라이드의 수치(Amazon 4.5×, Stampli 68%, NVIDIA ~70%, P&amp;G 791명, AWS 30명→6명, 팀 규모 사례)는 <b>슬라이드에 적힌 출처 표기를 옮긴 것</b>입니다. 원문 보고서로 직접 확인하지는 않았습니다. 특히 팀 규모 슬라이드는 출처에 ‘실험 및 프로젝트 사례’라고 적혀 있습니다</li>
<li><b>결론이 달라질 조건</b> · 주최 측 세션 노트나 음성이 담긴 녹화를 구하면 ‘추정’ 항목이 확인되거나 뒤집힐 수 있고, Q&amp;A 답변을 채울 수 있습니다</li>
</ul></div>
</section>

<section id="sources"><h2>출처</h2>
<ul class="src">
<li>원자료: 솔 님 화면 녹화 「실리콘벨리 메타 프러덕디자이너 성지나_2026-12-05 at 10.39.35 am.mov」 (93:23, 3420×2146, 오디오 없음)</li>
<li>행사 소개: <a href="https://eopla.net/magazines/49490" target="_blank">EO 매거진 — 실리콘 밸리 디자이너에게 무엇이든 물어보세요! (Phi Community)</a></li>
<li>연사 프로필: <a href="https://jinaseong.webflow.io/" target="_blank">포트폴리오</a> · <a href="https://adplist.org/mentors/jina-seong" target="_blank">ADPList</a> · <a href="https://medium.com/@jinaseong" target="_blank">Medium</a> · <a href="https://jinaseong.substack.com" target="_blank">Substack</a> · <a href="https://www.facebook.com/triangles.jina" target="_blank">Facebook</a> · <a href="https://www.linkedin.com/in/trianglesjina/" target="_blank">LinkedIn</a></li>
<li>관련 제품 기사: <a href="https://techcrunch.com/2024/05/07/metas-ai-tools-for-advertisers-can-now-create-full-new-images-not-just-new-backgrounds" target="_blank">TechCrunch (2024.05.07) — Meta’s AI tools for advertisers can now create full new images</a></li>
<li>주최 채널(마무리 슬라이드): YouTube @파이디자인스쿨 · Instagram @phi.instituteofdesign · Website</li>
</ul>
</section>
<nav class="pn" aria-label="목록"><a class="hm" href="../../">솔 디자인 스터디 목록으로</a></nav>
</main>
<footer><div class="wrap"><a href="../../">← 솔 디자인 스터디 목록</a> · 솔 디자인 스터디 · 2026.12.05 세션 정리 · 슬라이드 이미지는 개인 학습용으로 녹화 화면에서 추출했습니다(저작권은 연사와 주최 측에 있습니다).</div></footer>
{yt.UX_JS}
</body></html>"""

OUT=os.path.join(ROOT,"sessions/2026-12-05-override-seong-jina")
os.makedirs(OUT, exist_ok=True)
open(OUT+"/index.html","w",encoding="utf-8").write(page())
print("ok", len(GAL))
