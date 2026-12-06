# -*- coding: utf-8 -*-
import os
TOOLS=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(TOOLS)
import sys; sys.path.insert(0,TOOLS)
import yt, os, json
SLUG="2024-05-13-gianluca-alla-animating-means-experimenting"
G='<span class="badge g">추정</span>'
X='<span class="badge x">미확인</span>'
F='<span class="badge f">확인됨</span>'
v=dict(
 id="bEDR1GPjL00", date="2024-05-13", len=4494,
 title="PaTI 연찬 · 잔루카 알라 · 애니메이팅은 실험이다",
 h1="애니메이션은 실험이고, 실험은 애니메이션이다<br><em>Animating Means Experimenting</em> · 잔루카 알라",
 meta="PaTI 큰집 영상 스튜디오 · 설명란 표기 2024.05.03(쇠날) 14:00–16:00 · 2024.05.13 PaTV 유튜브 생중계 녹화로 게시 · ‘돌발 연찬’ · 영어 발표 + 한국어 순차 통역 약 57분 + 묻고 답하기 약 17분",
 sb=dict(base="https://i.ytimg.com/sb/bEDR1GPjL00/storyboard3_L$L/$N.jpg?sqp=-oaymwENSDfyq4qpAwVwAcABBqLzl_8DBgjIt4myBg==", sig="rs$AOn4CLBd664Oi_G4spKV155fQEq0eZ4bxg", n=451, c=3, r=3, ms=10000),
 limits="""
<li><span class="badge f">확인됨</span> 이 영상에는 <b>자동 생성 자막</b>이 있고(영어 발표 + 한국어 순차 통역이 섞여 인식됨), 요약은 그 자막(0:16–1:14:24)과 설명란을 바탕으로 했습니다. 발표와 묻고 답하기를 모두 다뤘습니다.</li>
<li><span class="badge g">주의</span> 영어 발화는 자동 인식이 군데군데 끊기거나 뭉개져 있습니다. 이런 곳은 <b>한국어 통역</b>과 대조해 정리했고, 통역이 원문을 줄이거나 바꾼 곳이 있을 수 있습니다. 근거 토글의 원문을 함께 보세요.</li>
<li><span class="badge g">주의</span> 인명·회사명 자동 자막 오류가 많습니다(예: ‘wolf/볼프강 바인가르트’, ‘헬트 슈미트’, ‘카라고 스디오 픽’, ‘letter gif’ 등). 문맥·웹 자료로 바로잡은 곳은 <span class="badge g">추정</span>, 확인하지 못한 곳은 <span class="badge x">미확인</span>을 붙였습니다.</li>
<li><span class="badge g">주의</span> 설명란에는 ‘때 2024.05.03’과 ‘2024.05.13 생중계 녹화’가 함께 적혀 있어 실제 강연일이 어느 쪽인지 확인하지 못했습니다 <span class="badge x">미확인</span>. 페이지 날짜는 게시일(videos.tsv) 기준입니다.</li>
<li><span class="badge f">확인됨</span> 스토리보드 장면 일부(3:00–4:30, 43:30–45:00)는 직접 열어 봤습니다. 검은 바탕 흰 글씨 슬라이드(“I started animating by mistake.”), 연사와 통역자가 탁자에 나란히 앉은 모습, 카펫 사진들과 거울 글자 ‘VICE VERSA’ 화면이 보입니다. <span class="badge g">주의</span> 나머지 캡션은 그 시각 발언 기준입니다. 작업 영상 구간은 음악만 있어 장면 내용을 자막으로 알 수 없습니다.</li>""",
 speaker="""
<p class="lead">연사 잔루카 알라(Gianluca Alla)는 런던에서 활동하는 이탈리아 출신 그래픽 디자이너입니다. 이력은 <b>공개 웹 자료</b>와 영상 속 발언을 함께 썼습니다. 통역은 진행을 맡은 PaTI 스승이 했습니다(이름은 영상에서 밝히지 않음 """+X+""").</p>
<div class="people">
<div class="card"><p class="t">연사 · 1:35–1:14:09</p><h4>잔루카 알라 · Gianluca Alla</h4>
<p>"""+F+""" 설명란: 런던을 기반으로 활동하는 그래픽 디자이너<br>
"""+F+""" Graphic Days 2023 게스트 소개: 런던 거주 이탈리아 출신 디자이너. 타이포그래피와 기본 도형으로 시각 체계를 만들며, 애니메이션·아이덴티티·일러스트·포스터를 Apple, It's Nice That, London College of Communication, Nike, The New York Times, Pinterest, Wired UK 등과 작업 — <a href="https://graphicdays.it/2023/en/guest/gianluca-alla-2" target="_blank">graphicdays.it</a><br>
"""+F+""" LABASAD 강사 소개: 2024년 디자인 실무 스튜디오 <b>agof</b> 설립 — <a href="https://labasad.com/en/?p=22310" target="_blank">labasad.com</a><br>
"""+F+""" It's Nice That(2019.03.20): Neubad Bistrò(루체른) 콘서트 포스터, 이탈리아 통계청 의뢰 출판물 『90 Numeri Statistici』, 움직이는 타이포그래피 GIF 프로젝트 <b>Letterzip</b> 소개 — <a href="https://itsnicethat.com/articles/gianluca-alla-graphic-design-200319" target="_blank">itsnicethat.com</a><br>
"""+F+""" 영상 속 발언: 원래 출판·편집 디자인을 하고 싶었으나 우연히 애니메이션을 시작함(2:26). 이탈리아 북부의 <b>파브리카</b>에서 장학금을 받고 1년간 지냄(11:53–13:33). 2017–2018년 스위스 <b>루체른</b>의 한 스튜디오에서 일하며 창립자에게 애프터 이펙트를 배움(11:36, 13:41–15:46). 이후 런던으로 옮겨 최근 자기 스튜디오를 엶(17:00, 25:40). 이탈리아 우르비노의 대학에서 단기 워크숍을 가르침(50:57)<br>
"""+G+""" 루체른 스튜디오와 창립자는 자막 ‘카라고 스디오 픽’, ‘founder of felix’로 보아 <b>Studio Feixen</b>(펠릭스 페플리)로 보이지만 영상과 위 자료에서 이름을 확인하지 못했습니다</p></div>
</div>
""",
 tldr="""
<div class="tldr">
<div class="row"><b class="r">우연한 시작</b><p>책을 만들고 싶던 학생이 <b>바인가르트</b>의 인쇄된 페이지에서 ‘앞뒤의 움직임’을 보고, 페이지를 <b>시퀀스로 놓으면 애니메이션</b>이 된다는 걸 발견했습니다. 툴을 몰라 인디자인으로 프레임을 하나씩 만들며 원리를 익혔습니다.</p></div>
<div class="row"><b class="r">애니메이션 = 수사</b><p>애니메이션은 <b>수사적 표현</b>과 같습니다. <b>형태(form)</b>를 리듬·속도·루프로 바꾸고, 단어의 <b>의미(meaning)</b>를 움직임으로 연기하게 해(rotate가 회전) <b>장관(spectacular)</b>을 만들되, 개념과 장관의 균형을 잡습니다.</p></div>
<div class="row"><b class="r">도구로서의 애니메이션</b><p>옵션 탐색(프레임을 뽑아 표지·포스터로), 복잡한 효과, 아이덴티티, <b>디자인 시스템</b>, 사물(돌려야 읽히는 카펫 ‘VICE VERSA’), <b>재료 실험</b>(아크릴·종이·철가루·거울), 새 기술 배우기.</p></div>
<div class="row"><b class="r">정지와 움직임은 하나</b><p>애니메이션은 이미지의 연속이 만드는 <b>환영</b>이고, 거꾸로 한 장의 이미지는 더 큰 움직임의 한 순간입니다. 그래서 정지 그래픽과 모션을 따로 생각하지 않는다고 했습니다.</p></div>
</div>""",
 parts=[
  dict(short="시작", h="시작 · 우연히 애니메이션을 만나다", lead="0:16–11:24 · 돌발 연찬 소개 → 주제 → 우연한 시작 → 학교와 실무의 차이 → 바인가르트·슈미트의 페이지 속 움직임 → Letterzip", sum="책을 만들고 싶던 학생이 졸업 후 실무에 실망하던 때, 스위스 타이포그래피의 <b>인쇄된 페이지 속 움직임</b>을 발견하고 흑백 타이포그래피 애니메이션을 시작했습니다.",
   sections=[
    dict(t="0:16–2:26", title="돌발 연찬, 그리고 주제", summary="<p>진행자는 갑자기 찾아온 손님이나 우연한 이벤트로 만든 연찬을 예전부터 <b>‘돌발 연찬’</b>이라 불렀다며, 한국을 일주일쯤 여행 중인 런던의 디자이너가 PaTI에서 이야기하고 싶다고 연락해 와 스튜디오 시간을 빌려 마련했다고 소개했습니다. 작업에 애니메이션이 많아 주제는 ‘<b>Animating Means Experimenting</b>’이고, 한 시간쯤 듣고 질의응답을 하며 자신이 통역하겠다고 했습니다. 연사는 이 주제가 반대로도 성립한다며, <b>실험은 애니메이션</b>이고 애니메이션은 실험이어서 둘이 서로에게 어떻게 영향을 주는지 보여 주겠다고 했습니다.</p>",
     quotes=[("0:16","오늘 파티 돌발 연찬이라고 제가 좀 이름을"),("0:40","지금 한국을 한 일주일 정도 여행하고 있는 어 디자이너 그요"),("1:35","so as you might notice today's talk is animation means experimenting but it works also in in the other way"),("2:11","반대로도 사실은 이야기가 될 것 같습니다 그니까 실험은 애니메이션이다")], frames=[("0:30","진행자 소개"),("1:40","주제 소개")],
     extra='<p class="note">통역 자막 ‘애니메이션은 싫어합니다’(2:03)는 ‘애니메이션은 실험입니다’의 인식 오류로 보입니다 '+G+'</p>'),
    dict(t="2:26–4:36", title="“I started animating by mistake” — 학교와 실무의 차이", summary="<p>애니메이션은 계획에 없었고 <b>우연히</b> 시작했다고 했습니다. 원래 출판 분야에서 멋진 책을 만들고 싶은 야망 있는 학생이었는데 애니메이션 세계를 발견하고 길을 조금 바꿨다는 것입니다. 대학을 마치고 나간 실무는 학교와 많이 달랐습니다. 학교에서는 자유와 프로젝트를 발전시킬 시간이 많았지만, 실무는 <b>브리프</b>가 없는 경우가 많고 훨씬 빨라서 실망스러운 시기였다고 했습니다.</p>",
     quotes=[("2:26","I start animating by mistake It was not on my plans I wanted to work on the publishing field"),("3:31","in UN there was a lot of freedom and you had a lot of time to develop projects"),("3:40","while the the real world work was much different always missing brief"),("4:18","내가 쓸 수 있는 시간은 훨씬 적었고")], frames=[("3:00","I started animating by mistake."),("3:50","통역")],
     extra='<p class="note">3:00–4:30 스토리보드에서 “I started animating by mistake.” 슬라이드와, 연사와 통역자가 노트북을 두고 나란히 앉은 모습을 봤습니다 '+F+'</p>'),
    dict(t="4:36–9:36", title="인쇄된 페이지 속의 움직임 — 바인가르트, 슈미트", summary="<p>그때 기준점은 몇몇 디자이너, 특히 스위스 타이포그래피의 <b>볼프강 바인가르트</b>였다고 했습니다. 그의 책에서 인쇄된 페이지들이 <b>움직임</b>처럼 보였고, “이 페이지 전에는 무슨 일이 있었고 다음에는 무슨 일이 일어날까”를 묻게 됐다는 것입니다. 바인가르트는 수많은 테스트를 하고 그중 일부를 골랐을 텐데, 그 테스트들이 더 큰 애니메이션의 <b>프레임</b>처럼 느껴졌고, 실제로 작업을 <b>시퀀스</b>로 놓으면 애니메이션을 만들 수 있었다고 했습니다. 다른 디자이너의 책, 레귤러체와 이탤릭체를 번갈아 써서 시계의 <b>틱톡 소리</b>가 느껴지는 한 페이지, <b>헬무트 슈미트</b>의 책에서도 고정된 지면 안의 리듬과 모션을 느꼈다고 했습니다. 필름과 그래픽의 연계를 학생들과 실험한 또 다른 디자이너의 책에서도 그래픽의 움직임을 보여 주는 페이지들을 발견했다고 했습니다.</p>",
     quotes=[("5:05","스위스 그 스위스 포그라피 볼프강 바인가르트"),("5:30","printed pages They were like movement and I start asking myself What was happening before this page"),("5:45","vanguard did lots of tests before and all of these tests They were kind of frame of a bigger animation"),("6:42","실제로 그 바가라 워크를 시퀀스로 이렇게 놓게 되면 애니메이션을 만들 수 있다는 것을"),("7:36","레귤러 체랑 이릭 체 두 가지를 번갈아 쓰면서 저는 어떤 소리를"),("8:16","헬 헬트 슈미트의 책에서도")], frames=[("6:00","바인가르트의 책"),("6:45","시퀀스로 놓은 페이지"),("7:40","틱톡 페이지"),("8:20","슈미트의 책")],
     extra='<p class="note">자막 ‘헬 헬트 슈미트’는 헬무트 슈미트로 보입니다 '+G+'. 7:09의 다른 디자이너와 9:07의 ‘원스 피터 스’라는 디자이너 이름, 책 제목은 확인하지 못했습니다 '+X+'</p>'),
    dict(t="9:36–11:24", title="Letterzip — 메시지가 말하는 대로 움직이는 글자", summary="<p>이 기준점에서 출발해 개인 프로젝트를 시작했습니다. <b>타이포그래피</b>로 흑백의 단순한 애니메이션을 만들되, <b>애니메이션이 메시지가 말하는 것을 그대로 하게</b> 하는 것이 아이디어였습니다. 당시엔 모션 툴을 쓸 줄 몰라 <b>일러스트레이터로 프레임을 하나씩</b> 디자인하고 인디자인에서 차례로 놓아 움직임을 만들었는데, 어려웠지만 그 과정에서 <b>속도·타이밍</b> 같은 모션의 원리를 배웠다고 했습니다.</p>",
     quotes=[("9:38","i start working on an Personal project called letter gif and the idea was to work with typography"),("9:53","basically the animation does what the message say"),("10:28","I had to Design each frame and with illustrator and then place them one after one with in Design"),("10:43","I started learning the principles of motion like the speed the R the timing")], frames=[("10:00","Letterzip 애니메이션"),("10:50","프레임 바이 프레임")],
     extra='<p class="note">자막 ‘letter gif’는 It\'s Nice That 기사에 나오는 프로젝트 이름 <b>Letterzip</b>으로 보입니다 '+G+'</p>'),
   ]),
  dict(short="파브리카·스튜디오", h="경력 · 파브리카, 루체른의 스튜디오, 런던", lead="11:24–17:56 · 파브리카 1년 → 루체른 스튜디오(2017–2018) → 애프터 이펙트와 ‘유튜브에 다 있다’ → 런던", sum="파브리카에서 클라이언트 일로 커리어를 시작했고, 루체른의 스튜디오에서 애니메이터로 오해받은 덕에 <b>애니메이션을 제대로 배울 시간</b>을 얻었습니다. 핵심 팁은 “<b>모든 건 유튜브에 있다</b>”, 단 무엇을 만들지 먼저 알아야 한다는 것입니다.",
   sections=[
    dict(t="11:24–13:41", title="파브리카 — 장학금을 받고 1년", summary="<p>이탈리아 북부의 ‘마법 같은 곳’ <b>파브리카</b>는 장학금을 받고 1년 동안 머무는 곳이고, 사람마다 다른 이야기를 할 수 있다고 했습니다. 연사는 거기서 기업·문화 프로젝트, 많은 포스터와 아이덴티티 등 다양한 일을 했고, 혼자 일할 자유와 클라이언트와 일할 기회가 있어 애니메이션과 그동안 배운 것으로 <b>커리어를 본격적으로 시작하기 좋은 때</b>였다고 했습니다.</p>",
     quotes=[("11:53","FA Magic place in in ital in the north of italy where basically you got a scholarship And You stay there for one year"),("12:17","I work on corporate projects cultural projects lot of post identities"),("13:17","이때가 저가 이제 애니메이션이랑 그동안 배웠던 것들을 가지고 커리어를 본격적으로")], frames=[("12:10","파브리카"),("12:40","포스터·아이덴티티 작업")],
     extra='<p class="note">자막 ‘FA’는 파브리카(Fabrica)로, 통역에서 ‘리카’로 들립니다 '+G+'. 파브리카 재직 연도는 말하지 않았습니다 '+X+'</p>'),
    dict(t="13:41–17:00", title="루체른의 스튜디오 — 해고될까 걱정했던 애니메이터", summary="<p>2017–2018년 스위스 <b>루체른</b>의 스튜디오에서 일했는데, 스튜디오는 그가 인디자인으로 만든 작업을 보고 <b>애니메이터</b>라고 생각했다고 합니다. 사실 아직 애니메이션 툴을 쓸 줄 몰랐고 파브리카에서는 주로 그래픽 작업을 했기에, 다음 날 해고될까 봐 걱정했다고 했습니다. 그런데 창립자가 공부할 시간을 주고 <b>애프터 이펙트</b> 인터페이스를 소개한 뒤 아주 중요한 팁을 주었습니다. “<b>유튜브에서 모든 걸 찾을 수 있다</b>.” 연사는 이 팁이 우습게 들릴 수 있지만, 무엇을 만들지 분명히 알고 있으면 방법은 찾을 수 있으니 그 전에 <b>무엇을 만들려는지 아는 것</b>이 중요하다는 뜻이라고 했습니다.</p>",
     quotes=[("11:36","2017년에서 2018년 사이에 제가 카라고 스디오 픽이라고 하는 저 스튜디오에서 일하면서"),("14:28","카가 라고 생각한 거래요 왜냐면 그 예전에 그 작업 내가 인디자인으로 막 만들었던 그것들을 보고"),("14:43","and I was a b scared to be fired like the day after"),("15:14","he introduc me the interface of afters and then he gave me a really important You can find everything on YouTube"),("16:36","그니까 어떤 것을 만들려면 그 전에 내가 뭘 만들려고 하는 것인지는 분명하게 아는 것이")], frames=[("13:50","스튜디오 생일 사진"),("15:20","You can find everything on YouTube"),("17:00","그때 만든 작업들")],
     extra='<p class="note">스튜디오 이름은 확인하지 못했습니다. 위치(루체른)와 창립자 이름(‘felix’)으로 보아 Studio Feixen으로 보입니다 '+G+'. 통역의 ‘로자 세 아 루’는 루체른으로 보입니다 '+G+'</p>'),
    dict(t="17:00–17:56", title="런던으로 — 이야기하고 놀라게 하는 애니메이션", summary="<p>자기 프로젝트를 하고 싶어 <b>런던</b>으로 옮겼다고 했습니다. 모션 그래픽 분야에서 일하되, 그 분야에서 흔히 하던 것과 달리 애니메이션으로 <b>이야기를 하고</b>, 무언가를 고양시키고, 사람들을 <b>놀라게 할</b> 수 있는 작업을 하고 싶었다고 했습니다.</p>",
     quotes=[("17:00","I deci to move to London because I wanted to my own PR"),("17:49","그때 그 분야에서 벌어지고 있는 그런 것들이 아니라 어 애니메이션을 통해서 어떤 이야기를 하고")], frames=[("17:30","런던")]),
   ]),
  dict(short="애니메이션이란", h="이론 · 애니메이션은 수사(修辭)다 — 형태, 의미, 장관", lead="17:56–28:15 · 수사적 표현 → 형태(form) → 의미(meaning) → 리듬·속도·루프와 장관 → 개념과 장관의 균형 → 애니메이션은 환영 → agof 매니페스토", sum="애니메이션은 <b>수사적 표현</b>처럼 효과를 만듭니다. <b>형태</b>와 <b>의미</b>가 개념을 만들고, 리듬·속도·루프가 <b>장관</b>을 만들며, 그 사이의 <b>균형</b>이 중요합니다.",
   sections=[
    dict(t="17:56–19:49", title="애니메이션은 수사적 표현과 같다", summary="<p>애니메이션이 무엇인지 생각하다 얻은 답은, 애니메이션이 <b>수사적 표현(rhetorical figures)</b>과 비슷하다는 것이었습니다. 수사학에서 무언가를 과장해 말하듯 애니메이션으로 특정한 수사적 효과를 만들 수 있고, 그 효과는 <b>형태(form)</b>와 <b>의미(meaning)</b>를 다루며 만들어지고, 이 둘이 <b>개념(concept)</b>을 만든다고 결론 내렸다고 했습니다.</p>",
     quotes=[("18:04","thinking What's animation and I found an Answer the animation is similar to rhetorical figures"),("18:20","to create a particular rical effect"),("19:35","그래서이 형태라는 거하고 형상이라는 거하고 의미이 두 개가 어떤 컨셉이라는 것을 만들어낼 수")], frames=[("18:20","rhetorical figures"),("19:40","form + meaning = concept")]),
    dict(t="19:49–21:16", title="형태와 의미 — rotate가 회전한다", summary="<p><b>형태</b>는 요소의 모양을 바꾸며 무언가를 만드는 것으로, 단순한 움직임에 <b>속도·리듬</b>을 더하거나 <b>효과</b>를 넣어 복잡도와 변형을 키울 수 있습니다. <b>의미</b>는 단어의 뜻을 가지고 노는 것으로, 예를 들어 단어가 ‘rotate’이면 실제로 그 단어가 <b>회전</b>합니다.</p>",
     quotes=[("20:17","weev it adding like speed"),("20:42","when I speak about meaning it means that really plays with mean of the word in this case the word is rotate and word is rotating"),("20:59","그 글자가 이야기하는 그 내용 내용이 여기서 회전이아요 그리고 실제로 여기 움직임도 회전하고 있죠")], frames=[("20:10","형태의 변화"),("20:50","rotate")]),
    dict(t="21:16–24:11", title="리듬·속도·루프, 장관, 그리고 균형", summary="<p>여기에 속도·리듬을 더하고 분해해 더 복잡하게 만들 수 있으며, <b>리듬·속도·루프</b> 세 요소가 애니메이션의 <b>장관(spectacular)</b> 느낌을 만든다고 했습니다. 장관은 의미를 <b>오래 남게</b> 하는 중요한 기능을 합니다. 연사는 애니메이션을 만들 때 늘 <b>개념과 장관의 균형</b>을 고민한다며, 개념이 너무 크면 애니메이션에 맞지 않는 소재일 수 있고, 장관이 너무 크면 멋져 보여도 “왜 굳이 이렇게 하나”라는 질문이 생길 수 있다고 했습니다.</p>",
     quotes=[("21:41","여기에 리듬과 스피드와 루프이 세 가지 요소가 그 그 애니메이션의 그"),("22:34","것들이 애니메이션에서 중요한데 그것들이 그 의미를 오랫동안 남게 하는 그런 중요한"),("23:17","은하고 me 만들어지는 스를 통해서 저것의 균형을 어떻게 잘 조절할 것인가에"),("23:49","적합하지 않은 그런 소재일 수도 있고 또 굉장히 그런 장관 거리로서 장관인")], frames=[("21:45","rhythm · speed · loop"),("22:30","spectacular"),("23:30","개념과 장관의 균형")]),
    dict(t="24:11–25:24", title="애니메이션은 환영이다 — 그리고 그 반대", summary="<p>형식적으로 애니메이션은 일련의 이미지가 나열되어 <b>움직임의 환영(illusion)</b>을 만드는 것이라고 정의했습니다. 이것이 사실이라면 거꾸로, <b>하나의 이미지는 그것이 속한 더 큰 움직임의 일부</b>로 이해할 수 있다고 했습니다(이 생각은 묻고 답하기에서 다시 나옴).</p>",
     quotes=[("24:26","애니메이션은 어떤 환은 것입니다 어떤 환상 같은 것입니다"),("24:37","imate of movement 그래서 어떤 1년의 이미지들이 쭉 나열돼 있어서 그것이 어떤 움직임을"),("25:06","앞에서 말했던 것들이 만약에 사실이라면 어떤 하나의 어떤 이미지는 그것이 속했던 어떤 더 커다란 차원의")], frames=[("24:40","illusion of movement"),("25:10","한 장의 이미지")],
     extra='<p class="note">통역 자막 ‘1년의 이미지들’은 ‘일련의 이미지들’로 보입니다 '+G+'</p>'),
    dict(t="25:24–28:15", title="자기 스튜디오와 매니페스토 애니메이션", summary="<p>이런 생각으로 최근 자기 스튜디오를 열었다고 했습니다. 오늘날 우리가 사는 상황을 더 잘 설명하는 방법을 <b>창의적으로 찾기</b> 위한 스튜디오라는 것입니다. 스튜디오가 하려는 것을 전하려고 만든 <b>매니페스토 애니메이션</b>을 보여 주며, 세상의 모든 것이 연결돼 있고 매일 새로운 도구가 나오는 <b>변화하는 시나리오</b> 속에서, 새로운 도구로 새로운 미학을 만들어 오늘의 상황을 설명할 이미지를 생산하고자 한다고 했습니다.</p>",
     quotes=[("25:40","그리고 그래서 런 생각을 가지고 제가 최근에 저의 그 스튜디오를 열었고요"),("26:50","man 메이션 스토 스토로 만든 작업이고요 악프 스튜디오가 하고자 하는 것을 좀 소통하기 위해서"),("27:08","We live in evolving scenario world and every time new tools are created"),("27:39","새로운 것들이 나와서 이런 것들이 새로운 어떤 미적인 부분들을 만들어낼 수 있고")], frames=[("26:00","스튜디오 소개"),("26:50","매니페스토 애니메이션")],
     extra='<p class="note">자막 ‘악프/AG’는 LABASAD 소개에 나오는 2024년 설립 스튜디오 <b>agof</b>로 보입니다 '+G+'</p>'),
   ]),
  dict(short="도구로서", h="작업 · 애니메이션을 도구로 쓰는 일곱 가지 방법", lead="28:15–57:40 · 옵션 탐색 → 복잡한 효과 → 아이덴티티 → 디자인 시스템 → 사물 디자인 → 재료 실험 → 워크숍 → 새로운 것 배우기", sum="개념보다 <b>애니메이션이 도구로서 어떻게 쓰였는지</b>를 중심으로 최근 작업을 보여 줬습니다. 움직임에서 프레임을 뽑아 정지 그래픽으로 쓰고, 돌려야 읽히는 카펫을 만들고, 소프트웨어 없이도 애니메이션을 만듭니다.",
   sections=[
    dict(t="28:15–32:18", title="옵션을 탐색하는 도구 — 일본 잡지 표지, 포스터, 밴드 포스터", summary="<p>첫째, 애니메이션은 <b>옵션을 탐색하는 도구</b>입니다. 일본 디자인 잡지 작업에서 도형을 공간 안에서 움직이는 애니메이션을 만든 뒤 <b>프레임을 추출</b>해, 각 형태가 <b>표지</b>로 쓰일 수 있는 시스템을 만들었습니다. 요소를 여러 위치에 배치하는 레이아웃 옵션도 애니메이션으로 만들어, 하나하나 다시 그리는 것보다 훨씬 빠르게 테스트하고 원하는 것을 고를 수 있었다고 했습니다. 예전 공간을 문화 공간으로 바꾼 곳의 포스터에서도 효과와 움직임으로 많은 옵션을 만들고 마음에 드는 프레임을 골랐고, 공연하는 <b>밴드 이름</b>으로 포스터를 만든 예도 보였습니다.</p>",
     quotes=[("28:15","지금부터는 제가 최근에 했던 여러 작업들을 좀 보여줄 건데 컨셉적인 부분보다는 어떻게 애니메이션이 도구로서"),("29:10","extrapolated frames and basically each of this shapes could have been used for for the cover"),("30:07","저것들을 하나하나 일일이 다시 그려가지고 하는 것보다는 훨씬 빠르게 이런 것들을 테스트해볼 수"),("31:22","and then again You can extrapolate frames and use the ones that you prefer"),("31:45","What are the text coming from Where the name of the Band")], frames=[("28:50","일본 잡지 표지"),("29:45","레이아웃 옵션"),("31:00","문화 공간 포스터"),("32:00","밴드 포스터")],
     extra='<p class="note">자막 ‘Design brain magazine’의 잡지명(『브레인』), 문화 공간 이름은 확인하지 못했습니다 '+X+'. 밴드 포스터는 It\'s Nice That 기사의 Neubad 루체른 콘서트 포스터일 수 있습니다 '+G+'</p>'),
    dict(t="32:18–34:56", title="복잡한 효과 — 일상 재료로 만든 조각 사진에 움직임 더하기", summary="<p>둘째, 더 <b>복잡한 효과</b>를 만드는 도구입니다. 한 사진가가 설탕·스펀지 같은 <b>일상 재료</b>로 만든 조각 같은 사진에 애니메이션을 적용해 입체감을 살리고, <b>그레인</b>이나 <b>픽셀로 분해되는</b> 효과를 넣어 이미지를 만들었다고 했습니다. 이 사진 작업들을 연속 이벤트 시리즈의 여러 매체(애플리케이션)로 확장했습니다.</p>",
     quotes=[("32:59","Pictures and did an amazing job because basically everyday material like Sugar or sponges"),("34:05","거기 이것들이 좀 그 그레인 조금 이렇게 오래되거나 아니면 이렇게 그 픽셀로 그 분해되는"),("34:36","어플리케이션의 형식으로 만들어낸 예시들입니다 그래서 어떤 이벤트 쭉 연서 열리는")], frames=[("33:10","일상 재료 조각 사진"),("34:10","그레인·픽셀 효과"),("34:40","이벤트 시리즈")],
     extra='<p class="note">프로젝트 이름과 사진가 이름(자막 ‘세실리아 포폰’)은 확인하지 못했습니다 '+X+'</p>'),
    dict(t="34:56–38:41", title="아이덴티티 — 메타버스 속 가구 전시 ‘만남’", summary="<p>셋째, <b>아이덴티티</b>를 위한 도구입니다. 런던의 한 가구점과 협업해 <b>메타버스</b> 안에 컬렉션을 다시 만들어 전시하는 프로젝트였고, 주제가 ‘<b>만남(meet)</b>’이라 네 개의 삼각형이 한 점에서 만나는 형상으로 아이덴티티를 만들었습니다. 이 형상은 지도·표지판 같은 아이디어와 만나 여러 형태로 변형되었고, 메타버스라는 <b>디지털</b> 주제를 강조하려고 뒤에서 누군가 코딩하는 듯한 테크한 움직임을 주었습니다. 가구점 안 전시와 <b>사인 시스템</b> 속에서 애니메이션이 어떻게 작동하는지도 보여 주었습니다.</p>",
     quotes=[("35:16","런던에 있는 어떤 가구점 하고의 협업하는 프로젝트였다고 합니다"),("35:44","그 메타버스 안에 자기들이 가지고 있는 그 컬렉션 하고 있는 물건들을 다시이 만들어서"),("36:20","네개 삼각형이 하나점 만나는 저런 어떤 형상을 통해서 저것의 아이덴티티를 만드는 것"),("37:05","the idea was to create a really TECH digital like someone is coding behind"),("38:09","the Identity Works in the System inside exh")], frames=[("35:30","메타버스 전시"),("36:30","네 삼각형의 만남"),("37:30","디지털 모션"),("38:10","사인 시스템")],
     extra='<p class="note">프로젝트·가구점 이름은 확인하지 못했습니다 '+X+'</p>'),
    dict(t="38:41–42:00", title="디자인 시스템 — 창업자들의 길을 남기는 글자", summary="<p>넷째, <b>디자인 시스템</b>을 개발하는 도구입니다. 창업자·사업가들이 모여 사업 아이디어와 여정을 나누는 <b>Apple</b>의 한 행사 아트워크에서, 행사 제목들이 움직이며 <b>흔적을 남기는</b> 애니메이션을 만들어 각자 걸어온 비즈니스의 길을 표현했습니다. 모션으로 만든 요소라도 가장 좋은 형태를 추출하면 <b>정지 그래픽 시스템</b>으로 쓸 수 있어서, 같은 요소가 모션과 정지 이미지 양쪽에 쓰이는 모습을 보여 주었습니다.</p>",
     quotes=[("39:01","Apple 아 app 이게 그 change me 비즈니스라고 하는이 캠페인을 가진 어떤 플의 이벤트를"),("40:20","각각의 이벤트의 어떤 제목들이 움직이면서 흔적들을 남기는 애니메이션을 만들었고"),("40:43","can use animation to build systems because even those elements generated through motion then we can extrapolate"),("41:42","어떻게 동일한 어떤 그런 요소들이 모션과 함께 사용되는 경우와 그리고 정지된 이미지로")], frames=[("39:10","Apple 행사"),("40:20","흔적을 남기는 제목"),("41:45","모션과 정지 이미지")],
     extra='<p class="note">캠페인·행사 이름(자막 ‘change me 비즈니스’)은 확인하지 못했습니다 '+X+'. Apple 작업 이력은 Graphic Days 소개에서 확인됩니다 '+F+'</p>'),
    dict(t="42:00–47:29", title="사물 디자인 — 돌려야 읽히는 카펫 ‘VICE VERSA’", summary="<p>다섯째, <b>사물·가구</b>를 디자인하는 도구입니다. 카펫과 러그를 만드는 이탈리아 디자인 회사가 “<b>모션 디자인을 정지된 사물로 어떻게 옮길 수 있나</b>”라는 도발적인 의뢰를 했다고 했습니다. 결과물인 카펫의 앞면에는 이탈리아어로 ‘반대로(vice versa)’라는 단어가 <b>뒤집혀</b> 있고, 카펫을 돌려야 바르게 읽힙니다. 카펫 시장에서는 <b>수작업</b>임을 보여 주려고 카펫을 뒤집어 매듭을 보여 주는데, 그 <b>돌리는 행위</b>가 움직임을 만들어 작품의 일부가 된다는 것입니다. 같은 원리의 다른 제품, 여러 색 버전, 두 스튜디오 이름으로 구름 글자가 날아가는 타이틀 애니메이션, 앞뒷면에서 다른 그림이 보이는 <b>제품 라벨</b>, 플립북도 함께 보여 주었습니다.</p>",
     quotes=[("42:35","and prov provoc me asking how we can translate motion Design to static"),("43:16","basically the the carp reads on the front of the carpet There is the word alar Which in itan means VI versa but it's flipped"),("43:40","this is done because in the carpet market When you want to show if the carpet is handmade you have to rotate it"),("44:21","뒤집었을 때는 그 글자가 다시 제대로 보이는 그래서 이게이 돌리는 이런 행위 자체가"),("46:14","those are the labels for for the products")], frames=[("43:30","카펫 앞면"),("44:30","거울 글자 VICE VERSA"),("45:50","구름 글자 타이틀"),("47:00","플립북")],
     extra='<p class="note">43:30–45:00 스토리보드에서 벽에 건 빨강·남색 카펫 사진들과 거울처럼 뒤집힌 ‘VICE VERSA’ 화면, 흑백 카펫 사진을 봤습니다 '+F+'. 회사 이름(자막 ‘한로 로’)과 협력 스튜디오 이름(‘HG’)은 확인하지 못했습니다 '+X+'</p>'),
    dict(t="47:29–50:51", title="재료 실험 — 블렌더에서 아크릴로, 마커·종이, 파노라마, 프로젝터", summary="<p>여섯째, <b>재료와 물성</b>을 실험하는 도구입니다. 애니메이션은 디지털 툴뿐 아니라 <b>아크릴</b> 같은 아날로그 재료로도 만들 수 있습니다. <b>블렌더</b>로 3D 애니메이션을 만들고 프레임을 출력한 뒤 하나하나 <b>아크릴로 칠해</b> 다시 애니메이션으로 만든 작업이 디지털과 아날로그를 합친 좋은 예라고 했습니다. 네덜란드의 한 전시를 위해 마커·종이·아크릴로 만든 예도 보였고, 휴대폰 <b>파노라마</b> 촬영으로 글자를 늘리거나, 어두운 공간에서 <b>프로젝터를 움직여</b> 애니메이션을 만들 수도 있다고 했습니다.</p>",
     quotes=[("47:44","with tools 어 당연히 애니메이션이 어떤 디지털 툴로도 만들 수 있지만 이렇게 아크릴릭 같은 아날로그적인 재료를 가지고도"),("48:25","이 애니메이션 같은 경우에는 블렌더에서 우선 애니메이션을 3D 만들었고요 저것들을 아까 프레임들로 다 출력을 한 다음에 아크릴로"),("48:56","This is for an exhibition called demo in in netherlands"),("50:15","아이폰 같은 파노라마 사진 찍는 거 있죠 그걸 가지고이 글자들을 쭉 늘리는"),("50:42","프로젝터를 이렇게 움직이는 걸 통해서도")], frames=[("48:30","아크릴로 칠한 프레임"),("49:10","마커·종이·아크릴"),("50:20","파노라마 글자"),("50:45","프로젝터 애니메이션")],
     extra='<p class="note">네덜란드 전시 이름(자막 ‘demo’)은 확인하지 못했습니다 '+X+'</p>'),
    dict(t="50:51–55:16", title="워크숍 — 모션 소프트웨어 없이 움직임 만들기", summary="<p>이탈리아 <b>우르비노</b>의 대학에서 짧은 과정을 가르치며 학생들에게 <b>모션 소프트웨어 없이</b> 움직임을 만들게 했다고 했습니다. 학생들은 원하는 글자를 골라 아날로그 방식으로 애니메이션을 만들고 타이포그래피는 나중에 올렸습니다. 자석과 <b>철가루</b>, 일러스트레이터로 그린 프레임을 <b>텍스트 에디터로 열어 데이터를 수정</b>해 글리치를 만든 것(PNG를 해킹한 셈), 작은 <b>거울</b>로 3D 공간처럼 보이게 한 것, 소리를 주고 그 소리를 시각화한 것, <b>종이를 잘라</b> 만든 스톱모션, <b>돌멩이</b>, 계단을 오르는 장면을 <b>루프</b>로 이은 것 등이 나왔습니다.</p>",
     quotes=[("51:01","urbino University in ital and I ask students to create motion without motion softwares"),("52:13","이거는 그 자석 철가루 있죠 그걸로 애니메이션을 만드는 거였고요"),("52:51","에디터로이 아웃풋을 하면은 내가 그 수정을 할 수 있거든요 그 텍스트 에디터 데이터를 그럼 이런 식으로 이게 좀 글리치가 생겨서"),("53:35","작은 거울을 가지고 약간 공간처럼 거울처럼 이렇게 만들어 가지고"),("55:06","계단을 올라가는 장면을 촬영한 다음에 그것을 루프로 연결해서 붙여서 만든")], frames=[("51:40","워크숍 결과"),("52:15","철가루"),("52:55","PNG 글리치"),("54:40","돌멩이")],
     extra='<p class="note">학교 이름은 ‘urbino University’로만 나와 정확한 기관명은 확인하지 못했습니다 '+X+'</p>'),
    dict(t="55:16–57:40", title="새로운 것을 배우는 방법, 그리고 순환", summary="<p>마지막으로 애니메이션은 <b>새로운 것을 배우는</b> 좋은 방법이라고 했습니다. 움직임의 감각으로 프레임마다 다른 이미지를 만들거나, 시각적 <b>콜라주</b>를 만들거나, 새로 만든 이미지를 <b>3D 공간</b>으로 바꾸고 그것을 다시 평면 이미지의 재료로 쓰는 식으로 <b>계속 순환</b>할 수 있습니다. 애니메이션을 만드는 구조를 그래프로 보여 주며, 여기에 색·레이어·효과 같은 여러 도구를 더해 이미지를 만들고 <b>시각적 결과물(아트워크)</b>로 확장할 수 있다고 하며 발표를 마쳤습니다.</p>",
     quotes=[("55:16","이제 마지막 부분이고요 션이 어 새로운을 배우기위한 좋은 방"),("56:08","used to generate New images that Then can beed in a dimensional shapes"),("56:38","이미지를 만드는 재료로서 계속 순환하는 식으로 활용을 할 수"),("57:01","can be expanded where a lot of different tools can be used to generate images")], frames=[("55:50","프레임마다 다른 이미지"),("56:20","3D 공간화"),("57:10","애니메이션 구조 그래프")],
     extra='<p class="note">55:16–55:45 사이 통역 자막이 끊겨 있습니다.</p>'),
   ]),
  dict(short="묻고 답하기", h="묻고 답하기 · 배우는 시간, 학생 반응, 정지와 움직임", lead="57:40–1:14:24 · 애프터 이펙트를 익히는 시간 → 애니메이션을 보나 → 학생 반응 → 디지털에서 아날로그로 → 포스터와 모션의 시간", sum="툴은 <b>레고처럼</b> 프로젝트마다 한 조각씩 더해 가는 것이고, 소프트웨어는 <b>여러 도구 중 하나</b>일 뿐입니다. 정지 그래픽과 모션은 따로가 아니라 <b>같은 이야기</b>라고 했습니다.",
   sections=[
    dict(t="58:20–1:00:03", title="애프터 이펙트를 익히는 데 얼마나 걸리나", summary="<p>얼마나 걸려야 능숙해지느냐는 질문에, 사람마다, 쓸 수 있는 시간마다 다르다며 자신은 <b>서너 달</b>에 익혔지만 이런 소프트웨어를 다 아는 건 불가능하다고 했습니다. 새 브리프마다 하고 싶은 것을 찾아야 하고, 그래서 “<b>모든 건 유튜브에 있다</b>”는 팁으로 돌아간다고 했습니다. 과거에 배운 것과 지금 프로젝트에서 배운 것을 합치는, 끝없이 한 조각씩 더하는 <b>레고</b> 같은 일이며, 기본은 몇 번의 연습으로 익힐 수 있다고 했습니다.</p>",
     quotes=[("58:41","i think I learn it in a few months like three or F month"),("59:11","you have to search for what you want to do and this is go back to the best tip like Everything is on YouTube"),("59:36","It's like I feel a sort of LED thing Every time you just add a piece but there is no like end of this building")], frames=[("58:30","질문")],
     extra='<p class="note">자막 ‘LED thing’은 문맥상 ‘레고(LEGO)’로 보입니다 '+G+'. 이 구간은 통역 없이 영어로만 진행됐습니다.</p>'),
    dict(t="1:00:03–1:02:57", title="애니메이션을 보나, 여전히 발견 중인가", summary="<p>애니메이션을 많이 보느냐는 질문에 만화 몇 편 정도로 많이 보지 않는다고 했습니다. 바인가르트의 타이포그래피를 보다 우연히 이 분야를 만났느냐는 질문에, 정직하게 말하면 애니메이션은 계획에 없었고 <b>물리적 사물로서의 책</b>을 사랑해 편집 분야에서 일하고 싶었다고 했습니다. 개인 작업으로 이 세계를 발견하고 스튜디오에서 깊이 들어갈 기회를 얻었는데, 애니메이션이 기술을 <b>확장</b>하고 정지·모션·아이덴티티 시스템까지 아우르는 작업을 만들게 해 줘 매혹적이라고 했습니다. 새 도구가 계속 나와 조합되며 새로운 작업이 생기니, 한 분야를 다 안다고 말하기 어렵고 <b>여전히 발견 중</b>이라고 했습니다.</p>",
     quotes=[("1:00:21","Do you watch animation you watch anation Ah no no not too many"),("1:01:00","I really want to work in the editorial field i do love books like the physical OB"),("1:02:08","artworks they can be static in motion they can be bigger like visual Identity systems"),("1:02:24","still discovering yeah I mean it's really hard to say that you know everything")], frames=[("1:00:30","질문"),("1:02:20","still discovering")],
     extra='<p class="note">이 구간은 통역 없이 영어로만 진행됐고 자동 자막이 부분적으로 뭉개져 있습니다.</p>'),
    dict(t="1:02:57–1:04:57", title="소프트웨어 없는 워크숍, 학생 반응은", summary="<p>아날로그 애니메이션 워크숍에 대한 학생 반응을 묻자, 결과도 좋아 <b>긍정적</b>이었다고 했습니다. 처음엔 노트북을 닫고 손으로 생각하기 어려워했지만, 다른 요소로 움직임을 만들 가능성을 깨닫자 즐기며 여러 도구를 실험했다고 했습니다. 대부분 애니메이션을 <b>극도로 디지털</b>한 것, 노트북으로만 하는 것이라 생각하지만, 노트북과 지식에는 한계가 있으니 <b>소프트웨어는 하나의 도구</b>일 뿐이고 그것을 넘어서 가진 것으로 놀 수 있다는 걸 이해하게 하는 것이 목적이었다고 했습니다. 워크숍은 <b>일주일</b>이었습니다.</p>",
     quotes=[("1:03:13","the so It was Positive feel because also the results really good"),("1:03:30","to close the the laptop start thinking like in with hands in analog way"),("1:04:01","because I feel most everyone thinks that animation is something extremely digital"),("1:04:24","it was like to just understand that the software is just one tool that you can use to make animations"),("1:04:49","It was one week")], frames=[("1:03:10","질문"),("1:04:20","software is just one tool")]),
    dict(t="1:04:57–1:08:29", title="디지털에서 아날로그로 — 한계를 배움의 기회로", summary="<p>한 참석자가 디지털로 아날로그를 흉내 내다 차라리 손으로 하자고 생각한 적은 있어도, 블렌더 애니메이션을 손으로 칠한 것처럼 <b>디지털에서 아날로그로</b> 가는 반대 방향은 생각해 본 적이 없다며 다른 예를 물었습니다. 연사는 당장 떠오르는 예는 없지만, 워크숍 학생들에게 바란 것처럼 자신도 <b>한계를 넘어서려</b> 했다고 했습니다. 3D를 배우고 싶었지만 당시 블렌더에서 <b>재질(텍스처)</b>을 다룰 줄 몰라 손으로 칠해 합쳤다는 것입니다. 새로운 걸 만들 때마다 어려움이 있고, 그 <b>개인적 한계</b>를 새로운 것을 배우는 기회로 삼는다고 했습니다.</p>",
     quotes=[("1:05:06","디지털로 아날로그 거를 흉내를 내다가음 차라리 그걸 손으로 해 버리라는 생각을 해 본 적 있어도"),("1:06:45","for this type of animations because I want to I wanted to learn 3D But I was not able at that time to play with materials"),("1:07:15","Something new Of course is a difficulty I try to take this kind of Personal limit to learn something"),("1:08:11","근데 그런 것들을 항상 좀 새로운 것들을 알기 위한 또 새로운 작업을 하기 위한 기회로서")], frames=[("1:05:10","질문"),("1:07:20","한계를 기회로")]),
    dict(t="1:08:29–1:14:24", title="포스터와 모션 — 둘은 같은 이야기", summary="<p>한 참석자가 포스터를 만들고 나면 움직이게 하는 데는 두 배의 시간이 들어 늘 정지 이미지만 하고 끝난다며, 정지 그래픽과 모션을 어떻게 함께 생각하느냐고 물었습니다. 연사는 정적인 걸 생각하는 때와 모션을 생각하는 때가 따로 없고 <b>둘이 함께 산다</b>고 했습니다. 정해진 규칙은 없지만, 애니메이션을 디자인할 때도 첫 프레임을 스케치하는 순간 어떤 요소가 어떻게 움직일지 이미 생각한다는 것입니다. 애니메이션이 이미지의 연속이 만드는 <b>환영</b>이라면 그 반대로 <b>정지 이미지는 움직임</b>이고, 사진도 모든 것이 움직이는 가운데 <b>한 순간을 포착</b>한 것이니, 둘은 다른 것이 아니라 <b>같은 이야기의 같은 부분</b>이라고 했습니다. 진행자의 감사 인사와 박수로 마쳤습니다.</p>",
     quotes=[("1:08:57","저의 경험상이 포스터를 만들고음 그 움직이는 거는 그냥 포스터 만드는 거보다 시간이 배로 드는 일이라고 생각을 해요"),("1:10:06","motion they they live together I think There is no a moment Where I think When I think static When I think motion"),("1:11:47","start sketching a stard just the first frame I think"),("1:12:04","is there are those are not two different things It's the same stories the same part"),("1:12:28","is movement and even When you simple example even If you take a picture of something the Everything is moving You just capture capture that moment")], frames=[("1:09:00","질문"),("1:12:10","same story"),("1:14:10","마무리")]),
   ]),
 ],
 gaps="""
<li><span class="badge x">미확인</span> 영어 발화 중 자동 인식이 끊긴 부분(특히 4:37–5:00, 8:08–9:07, 12:26–12:46, 32:26–32:59, 42:17–42:35, 질의응답 일부). 한국어 통역으로 보완했지만 통역이 줄인 내용은 알 수 없습니다</li>
<li><span class="badge x">미확인</span> 작업 영상이 음악만으로 재생되는 구간의 화면 내용(직접 확인한 두 장면 구간 제외)</li>
<li><span class="badge x">미확인</span> 바인가르트·슈미트 외 디자이너와 책 이름, 일본 잡지·문화 공간·가구점·카펫 회사·사진가·네덜란드 전시·Apple 행사 이름, 우르비노의 정확한 학교명</li>
<li><span class="badge x">미확인</span> 실제 강연일(설명란에 05.03과 05.13이 함께 적힘), 통역자와 질문자 이름</li>
<li><span class="badge g">추정</span> 자막 오류를 문맥·웹 자료로 바로잡은 이름(Letterzip, 헬무트 슈미트, 파브리카, 루체른의 Studio Feixen, agof, 레고 등). 근거 토글의 원문과 함께 보세요</li>""",
 sources="""
<li>영상: <a href="https://www.youtube.com/watch?v=bEDR1GPjL00" target="_blank">PaTV — PaTI 연찬 | 잔루카 알라 | 애니메이팅은 실험이다 Animating Means Experimenting</a> (2024.05.13 게시, 약 75분, 자동 자막)</li>
<li>일시·장소·연사 소개: 같은 영상의 설명란</li>
<li>연사 소개·작업 이력: <a href="https://graphicdays.it/2023/en/guest/gianluca-alla-2" target="_blank">Graphic Days 2023 — Gianluca Alla</a></li>
<li>스튜디오 agof 설립(2024): <a href="https://labasad.com/en/?p=22310" target="_blank">LABASAD — Gianluca Alla</a></li>
<li>Letterzip·포스터·출판물: <a href="https://itsnicethat.com/articles/gianluca-alla-graphic-design-200319" target="_blank">It's Nice That — For Gianluca Alla, typography is “literally the A, B, C of visual communication” (2019.03.20)</a></li>""",
)
OUT=os.path.join(ROOT,"sessions",SLUG)
os.makedirs(OUT,exist_ok=True)
open(OUT+"/index.html","w",encoding="utf-8").write(yt.page(v))
d=json.load(open(os.path.join(TOOLS,"done.json"))) if os.path.exists(os.path.join(TOOLS,"done.json")) else {}
d[v["id"]]=SLUG; json.dump(d,open(os.path.join(TOOLS,"done.json"),"w"),ensure_ascii=False)
print("ok",OUT)
