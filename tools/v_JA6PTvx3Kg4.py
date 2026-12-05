# -*- coding: utf-8 -*-
import os
TOOLS=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(TOOLS)
import sys; sys.path.insert(0,TOOLS)
import yt, os, json
SLUG="2026-09-28-pati-exchange-students"
v=dict(
 id="JA6PTvx3Kg4", date="2026-09-28", len=94*60,
 title="2026 PaTI 가을학기 교환배우미 연찬",
 h1="다섯 교환배우미가 가져온 <em>다섯 학교, 다섯 작업 방식</em><br>2026 PaTI 가을학기 교환배우미 연찬",
 meta="PaTI 큰집 풍류당 · 2026.9.28(월) 낮 2시 · 발표는 영어 · 연사 5명",
 sb=dict(base="https://i.ytimg.com/sb/JA6PTvx3Kg4/storyboard3_L$L/$N.jpg?sqp=-oaymwENSDfyq4qpAwVwAcABBqLzl_8DBgjR7erVBg==", sig="rs$AOn4CLCR_hzIWoOtbx1RDtNbdwO11A-Dtw", n=563, c=3, r=3, ms=10000),
 limits="""
<li><span class="badge f">확인됨</span> 이 영상에는 <b>영어 자동 생성 자막만</b> 있습니다. 발표는 영어로 진행됐고, 요약은 이 자막을 바탕으로 했습니다.</li>
<li><span class="badge g">주의</span> 한국어로 말한 부분(사회·인사로 보이는 0:00–8:19 구간 등)은 자동 자막에 “Foreign”으로만 찍혀 <b>내용을 확인하지 못했습니다</b>. 질의응답은 자막에 나오지 않습니다(마지막 자막 1:32:51).</li>
<li><span class="badge g">주의</span> 자동 자막이라 고유명사가 틀린 곳이 많습니다(예: ‘Bow House’ = Bauhaus, ‘Lac/Lombra’ = La Cambre, ‘Arico/Ardico’ = EnsAD 학과명으로 추정). 확실한 것만 바로잡고, 근거 토글에는 자막 원문을 그대로 두었습니다.</li>
<li>장면 이미지는 유튜브 미리보기(320×180)라 작은 글씨는 읽기 어렵습니다. ▶ 시각을 누르면 원본 영상의 해당 지점이 열립니다.</li>""",
 speaker="""
<p class="lead">2026년 가을학기에 PaTI로 온 교환배우미 다섯 명입니다. 이름과 학교는 영상 설명란 기준입니다 <span class="badge f">확인됨</span></p>
<div class="people">
<div class="card"><p class="t">발표 1 · 8:19–23:09</p><h4>아드리엔 Adrienne Caye</h4><p>EnsAD(파리 국립장식미술학교) · 인쇄 이미지(일러스트·책) 전공으로 소개<br><a href="https://www.ensad.fr" target="_blank">학교 사이트 ↗</a></p></div>
<div class="card"><p class="t">발표 2 · 24:10–38:09</p><h4>알리스 Alice Lück</h4><p>ENSAV 라 캉브르(브뤼셀) · 석사 과정 · 22세, 파리 출신<br><a href="https://www.lacambre.be" target="_blank">학교 사이트 ↗</a></p></div>
<div class="card"><p class="t">발표 3 · 39:33–51:50</p><h4>조에 Zoé Castel</h4><p>ENSAV 라 캉브르(브뤼셀) · 편집·타이포그래피·코딩 작업 소개</p></div>
<div class="card"><p class="t">발표 4 · 53:15–1:15:05</p><h4>루시 Lucie Prigent</h4><p>ENSAV 라 캉브르(브뤼셀) · 프랑스 남서부 출신, 파리에서 미술사 학사 후 입학</p></div>
<div class="card"><p class="t">발표 5 · 1:16:54–1:32:51</p><h4>타라 Tara Parschau</h4><p>바우하우스 대학교 바이마르 · 시각커뮤니케이션 학사 7학기<br><a href="https://www.uni-weimar.de" target="_blank">학교 사이트 ↗</a></p></div>
</div>
<p style="font-size:13px;color:#8b95a1">연사들은 공인이 아닌 학생이라, 개인 SNS나 외부 이력은 찾아 붙이지 않았습니다. 발표 중 언급된 작업만 정리했습니다.</p>
""",
 tldr="""
<div class="tldr">
<div class="row"><b class="r">공통 주제</b><p><b>학교마다 배우는 방식이 다르다</b> — 장비가 풍부한 프랑스 국립학교, 수도원 건물의 벨기에 학교, 학기마다 분야를 바꿔 볼 수 있는 바우하우스. 다섯 명이 각자의 학교 환경과 작업을 소개했습니다.</p></div>
<div class="row"><b class="r">작업 경향</b><p>손으로 하는 인쇄(에칭·실크스크린·리소), 직접 만든 도구로 쓰는 글자, 손그림 애니메이션, 정치를 풍자하는 가짜 신문, 웹 코딩, 실험적 서체와 타이포 견본집.</p></div>
<div class="row"><b class="r">기억할 말</b><p>“재료가 부족하면 오히려 재료를 다루는 데 더 영리해진다”(아드리엔, 15:06) · “광고처럼 보이지 않는 그림을 그린다”(20:39) · “디자인은 혼자가 아니게 하는 일, 대화를 만드는 일”(22:07)</p></div>
</div>""",
 parts=[
  dict(short="아드리엔", h="아드리엔 · EnsAD 파리", lead="8:19–23:09 · 학교 소개 → 판화·실크스크린·리소 작업 → 첫 만화책", sum="EnsAD는 학과가 10개쯤인 큰 국립학교이고 장비와 예산이 넉넉합니다. 그녀는 이를 장점으로 보면서도 장비에 기대게 만든다고 짚었습니다. 작업의 중심은 <b>손으로 찍는 인쇄 이미지</b>와 <b>사람들 사이에 퍼지는 출판물</b>(진, 리플릿, 만화)입니다.",
   sections=[
    dict(t="8:51–10:52", title="학교 소개 — 국립장식미술학교(EnsAD)와 1학년 공통과정", summary="<p>학과가 10개쯤인 큰 학교이고, 그녀는 ‘인쇄 이미지’(일러스트·책) 전공입니다. 1학년은 모두 함께 사물·공간 작업을 합니다. 자기 교실을 축소 모형으로 만들어 사람들이 인형처럼 갖고 놀게 한 작업, 올림픽 해에 ‘쓰레기 나르기’를 스포츠로 만든 조별 작업을 보여 줬습니다.</p>",
     quotes=[("9:05","school of decorative arts in Paris and um so it's a big school with like uh 10 departments of design like clothes design, graphic design uh and me I mean printed pictures."),("10:27","we wanted to create a sport a sport about carrying trash and it was the Olympic year.")], frames=[("9:05","학교 소개"),("10:19","1학년 조별 작업")]),
    dict(t="10:52–13:01", title="에칭 판화와 공공장소 개입 작업", summary="<p>동판 에칭 수업(그린 판을 산에 담가 점점 어둡게 만드는 과정)과 판화 공방을 소개했습니다. 이어 프랑스은행 앞 루이 14세 동상에 커다란 바람자루를 다는 정치적 퍼포먼스 사진을 보여 줬습니다. 그녀 말로는 탈식민 과정과 관련해 은행이 가져간 돈을 고발하는 작업이었고, 허가 없이 했으며 경찰이 오기 직전에 사진을 찍었다고 합니다.</p>",
     quotes=[("11:08","so on copper etching and it's like you draw on the same uh plate ... there's a whole process of going through acid to make dark"),("12:16","the point was to like be in the city in the public space and it was um like a political statement"),("13:01","we just had the time to take photos before the police just took it.")], frames=[("11:33","판화 공방"),("12:34","바람자루 작업")]),
    dict(t="13:09–16:47", title="실크스크린 — 빛과 색, 그리고 ‘재료가 부족할 때 더 영리해진다’", summary="<p>모든 작업에서 <b>빛과 ‘만지고 싶은 색’</b>이 중요하다고 했습니다. 학교가 국가 지원을 많이 받아 장비가 풍부하지만, 최근 예산이 줄고 있다고 덧붙였습니다. 장비가 많으면 거기에 의존하게 되기 때문에, PaTI처럼 실크스크린 공방이 넉넉하지 않은 곳에서는 <b>재료를 더 영리하게 쓰게 된다</b>고 말했습니다. 직접 만든 잡지에는 만화 이론과 신간 비평을 실었습니다. 그림을 만드는 사람은 시장에 나오는 이미지를 비판적으로 볼 줄 알아야 한다는 이유입니다.</p>",
     quotes=[("13:38","I told that light is important in all my projects. I want colors to be kind of tasty and like you want to touch it."),("14:48","sometimes it's great to have all these materials but it makes you kind of dependent on what you have"),("14:57","in a pati the screen print workshop is harder you know but it makes you smarter with the material so it's great"),("16:28","have a critical thinking of what uh what pictures are brought on on the market")], frames=[("13:15","실크스크린 워크숍"),("15:20","2인 실크스크린 작업"),("15:47","직접 만든 잡지")]),
    dict(t="16:47–18:42", title="리소 인쇄 — 파스퇴르 연구소 협업과 ‘친구 냉장고에 붙는 만화’", summary="<p>파스퇴르 연구소 과학자들의 일상을 담은 공동 작업에서 리소 인쇄를 맡았습니다. 대화에서 나온 이야기를 작은 만화 리플릿으로 찍어 친구들에게 나눠 주는데, 친구 집 냉장고에 붙어 있는 걸 보면 그것이 성공이라고 했습니다. 진과 책은 <b>멀리 있는 사람과 나누고 이야기하는 수단</b>이라는 생각입니다.</p>",
     quotes=[("16:54","we do a lot of collective in Arico ... this was made with the scientists of the pastor institute"),("18:08","comic books and books and fines are all about sharing and talking to people when they're too far to speak to them directly."),("18:33","that's great to have your pictures on your friend's fridge.")], frames=[("17:18","리소 인쇄 작업"),("17:50","만화 리플릿")]),
    dict(t="18:42–21:34", title="크로키·스케치북, 냅킨에 인쇄한 대화, 휴가 유화", summary="<p>누드 크로키는 ‘몸을 깊이 들여다보는 명상’ 같지만, 지루하지 않으려면 보이는 것을 새로 발명해야 한다고 했습니다. 퀴어 레딧 게시판 대화를 가족용 냅킨에 인쇄한 작업은 <b>친밀한 공간의 말을 가족의 자리로 옮기는</b> 실험입니다. 브르타뉴에서 그린 유화에 대해서는 등대 같은 뻔한 소재가 <b>광고처럼 보이지 않게</b> 그리는 것이 목표라고 했습니다.</p>",
     quotes=[("19:10","it's really meditative to intensely look at somebody's body and to be true and u but not to be boring you know you got to invent what you see"),("19:42","I had printed a Reddit uh like forums discussions on a family napkin"),("20:39","it's important when you do paintings to not do paintings that look like advertisement, to make it look new to every eyes.")], frames=[("18:51","스케치북"),("19:42","냅킨 인쇄"),("20:16","브르타뉴 유화")]),
    dict(t="21:34–23:09", title="첫 만화책 — ‘디자인은 혼자가 아니게 하는 일’", summary="<p>평생 만화를 그리고 싶다는 그녀의 첫 만화책입니다. 실크스크린으로 찍어 거의 오프셋처럼 보이게 했습니다. 내용은 책에 관한 책이자, 우리가 마주한 정치적 문제와 함께 찾을 수 있는 해법을 다룹니다. 그녀는 <b>디자인은 늘 혼자가 아니게 하는 일, 대화를 만드는 일</b>이라고 정리했습니다.</p>",
     quotes=[("21:51","it was my first comic book and I want to make comic books all my life."),("22:07","design always kind of is about not being alone like making a dialogue"),("22:51","how can I have like the slightest influence on this world?")], frames=[("21:42","첫 만화책"),("22:25","실크스크린 인쇄 결과")]),
   ]),
  dict(short="알리스", h="알리스 · ENSAV 라 캉브르", lead="24:10–38:09 · 학교 소개 → 풍자 신문 → 손그림 애니메이션 → 직접 만든 도구로 쓴 글자 → 타투·회화·만화", sum="1926년 세워진 라 캉브르는 패션으로 특히 유명하고, 옛 수도원 건물을 씁니다. 알리스의 작업은 <b>유머와 정치 풍자</b>, <b>손으로 직접 만드는 도구와 이미지</b>가 특징입니다. 손그림 450장으로 만든 애니메이션, 직접 만든 붓으로 쓴 2.5m 글자, 친구 피부에 그리는 타투가 그 예입니다.",
   sections=[
    dict(t="24:10–28:22", title="학교 소개 — 수도원 건물의 라 캉브르", summary="<p>파리 출신이고 3년째 브뤼셀에서 공부하는 석사생입니다. 입시 준비 과정(프레파)을 1년 거쳤습니다. 학교는 1926년에 세워졌고 학과가 19개쯤이라고 소개했습니다. 패션 학과가 특히 유명하고, 사진·타이포·편집·도자·산업디자인 등이 있습니다. 옛 수도원 건물이라 수업 중에 장례식이나 결혼식이 열리기도 한다고 했습니다.</p>",
     quotes=[("24:10","my name is Alice. I'm 22 years old."),("25:24","20 19 26 by van um and there were like 19 departments"),("25:40","famous for the fashion department"),("26:38","it's an old um how do you say monk house?")], frames=[("26:30","학교 건물"),("27:46","타이포그래피실")],
     extra='<p class="note">자막의 ‘20 19 26 by van’은 ‘1926년, 앙리 반 데 벨데(Henry van de Velde)’로 보입니다 <span class="badge g">추정</span></p>'),
    dict(t="28:25–30:18", title="풍자 신문 — 가짜 뉴스로 권력을 비트는 지면", summary="<p>권력자와 정치인을 겨냥한 가상의 풍자 신문입니다. 블랙레터 제호와 빽빽한 단 구성 같은 <b>흑백 신문 편집 관습</b>을 그대로 빌렸습니다. 제호는 프랑스 주요 일간지 ‘리베라시옹’과 ‘조건부 형’(집행유예)을 섞은 말장난입니다. 전직 대통령, 테일러 스위프트, 제프 베이조스가 등장하는 가짜 기사와 가짜 광고를 넣었습니다.</p>",
     quotes=[("28:33","a fictional satical newspaper targeting the powerful and political figures using the convention of print journalism black letter type face dance columns black and white"),("29:31","it's all it's not it's all fake news")], frames=[("28:33","풍자 신문"),("30:01","가짜 광고 지면")]),
    dict(t="30:18–32:45", title="손그림 애니메이션 — 『당나귀 가죽』 한 장면, 그림 450장", summary="<p>가장 좋아하는 영화(자크 드미의 『당나귀 가죽(Peau d’âne)』으로 보임)의 한 장면을 <b>색연필로 그린 450장</b>으로 애니메이션을 만들었습니다. 음악은 원곡을 음악가 친구가 리믹스했습니다. 이 애니메이션은 브뤼셀 극장에서 영화 시작 전에 상영되고 있다고 했습니다.</p>",
     quotes=[("30:28","I made um an animation of my of my favorite scene in my favorite movie who is called Podan who means donkey skin"),("32:36","I did like 450 drawings by hand")], frames=[("30:44","애니메이션"),("32:24","원화 전시")]),
    dict(t="32:48–34:25", title="직접 만든 도구로 쓰는 글자 — 타이포 워크숍", summary="<p>‘자기 도구를 직접 만드는’ 타이포 워크숍입니다. 판지에 천과 테이프를 붙여 붓을 만들고, 잉크를 묻혀 약 2.5m×1.5m 크기로 문장을 썼습니다(프랑스어로 운율이 맞는 농담 문장). 다른 워크숍에서 만든 서체로는 학교 축구 동아리 ‘BFF’의 비주얼을 만들었습니다.</p>",
     quotes=[("32:55","the point was to make our own tools."),("33:20","it was like a huge um huge uh forma like 2 m two and a half meters"),("34:16","I used it to make um visuals for for the my football club in in my school.")], frames=[("33:01","직접 만든 도구"),("33:27","대형 글자")]),
    dict(t="34:29–38:09", title="열쇠 모양 레이저 컷, 타투, ‘내가 죽으면 무엇을 가져갈래?’ 회화, 만화, 필름 사진", summary="<p>머리와 끝을 골라 조합하는 <b>열쇠 모양 레이저 컷 아크릴</b> 작업을 보여 줬습니다. 열쇠 모티프는 친구 피부에 하는 타투로도 이어집니다. 친구들에게 ‘내가 죽으면 내 물건 중 무엇을 가져갈지’ 세 가지씩 고르게 해 그린 아크릴 회화 연작도 있습니다. 그 밖에 입시 때 그린 만화와 6년째 하는 필름 사진을 소개했습니다.</p>",
     quotes=[("34:42","I love working with keys and stuff. So here you can just do your own keys."),("35:21","two years ago I decided to just draw on my friends skins"),("35:48","if I die why um what which items of mine would you choose?"),("37:53","I'm doing film photography. It's been like six years now.")], frames=[("34:49","열쇠 레이저 컷"),("35:53","회화 연작"),("37:59","필름 사진")]),
   ]),
  dict(short="조에", h="조에 · ENSAV 라 캉브르", lead="39:33–51:50 · 소설 재출간 → ‘시간’ 출판물 → 인터뷰 편집 → 손 포스터 → 가변 서체 견본 → 쓸모없는 웹사이트", sum="조에의 작업은 <b>제약 조건 안에서 편집하기</b>입니다. 64쪽 고정, 흑백만, 서체 하나만, 손으로만, 접어서 책이 되는 포스터 같은 조건이 붙었습니다. 마지막으로는 처음 써 본 자바스크립트로 ‘쓸모없는 웹사이트’를 만들었습니다.",
   sections=[
    dict(t="39:45–41:41", title="소설 재출간 — 64쪽이라는 제약", summary="<p>목록에서 소설 한 권을 골라 다시 출간하는 조별 과제입니다. 조건은 <b>64쪽</b> 하나였습니다. 작가 정보를 앞에 넣고, 풍경 묘사가 많은 소설이라 일부러 <b>흐릿한 사진</b>을 써서 독자가 해석할 여지를 남겼습니다. 인상 깊은 단어에는 강조 표시를 했습니다. 예산 때문에 학교의 저렴한 프린터로 시안과 검정 두 색만 썼습니다.</p>",
     quotes=[("39:55","the only restraint was we needed to have a 64 pages"),("40:54","we purposely choose photography that were kind of blurry"),("41:28","we only used cyan and black for the print.")], frames=[("39:45","재출간 소설"),("41:04","내지")]),
    dict(t="41:41–43:31", title="‘시간’ 주제 출판물, 인터뷰 편집", summary="<p>교수가 해마다 정하는 주제가 이번에는 ‘시간’이었습니다. 조에는 <b>자라면서 시간을 다르게 느끼는 경험</b>을 연필 한 자루로만 그려 흑백 출판물로 만들었습니다. 다른 과제에서는 동료가 고른 책 10권 인터뷰를 <b>서체 하나만</b> 써서 흑백으로 편집했습니다. 서체 이름은 자막에서 정확히 들리지 않습니다.</p>",
     quotes=[("41:41","each year uh our professor chooses uh a theme and this year theme was time"),("42:12","I took some of my own experience ... I only worked with a basic pencil."),("42:50","we needed to work with only one typography that we chose.")], frames=[("42:02","‘시간’ 출판물"),("43:04","인터뷰 편집")]),
    dict(t="43:31–46:55", title="시네마테크 손 포스터, 가변 서체 견본(접으면 책)", summary="<p>브뤼셀 시네마테크를 위해 아벨 강스의 1930년대 영화 『세상의 종말』 포스터를 <b>손으로만</b>(연필·자) 한 학기 동안 그렸습니다. 혜성 앞에서 ‘파티파’와 ‘조직파’로 갈리는 사람들을 정돈된 부분과 흐트러진 부분으로 나눠 표현했습니다. 선배가 만든 <b>가변 서체</b>의 견본은 한 장짜리 포스터이면서 접으면 작은 책이 되도록, 가로와 세로 모두에서 작동하게 설계했습니다.</p>",
     quotes=[("44:04","we needed to do a poster but only by hand. So, we used a lot of pencils and rulers"),("44:54","there's like two groups of people ... we're going to party before we die and the other groups who say that okay we need to organize"),("45:59","it was a variable typography you know the the typography who changes"),("46:30","it also needed to work as an addition so we had to fold the posture in a certain way to form a little book.")], frames=[("44:20","손 포스터"),("45:41","서체 견본"),("47:03","서체 영상")]),
    dict(t="48:22–51:50", title="‘쓸모없는 웹사이트’ — 처음 써 본 자바스크립트", summary="<p>일부러 <b>아무 쓸모없는</b> 웹사이트를 만드는 코딩 과제입니다. 친구와 HTML/CSS와 JavaScript를 나눠 맡았는데, 조에는 처음 써 보는 자바스크립트를 맡았습니다. 클릭하면 도형이 생기는 도시 야경 같은 화면, 마우스를 따라 커지는 원 등 <b>상호작용</b>에 집중했습니다.</p>",
     quotes=[("48:31","we needed to do a website that was useless."),("49:05","I worked on the JavaScript part ... I never worked in JavaScript."),("50:11","you can click on the website. It's going to make shapes appear.")], frames=[("49:45","Geometrics 사이트"),("50:28","상호작용 화면")]),
   ]),
  dict(short="루시", h="루시 · ENSAV 라 캉브르", lead="53:15–1:15:05 · 무대미술 여성 아카이브 → 브뤼셀 농장 책 → 정치 신문 → 애니메이션 → 엽서 → 어린이 워크숍", sum="미술사를 공부하다가 ‘미술에 대해 말하기보다 직접 만들기’를 택한 루시의 작업은 <b>종이</b>와 <b>드로잉</b>, 그리고 <b>사람을 만나 듣는 일</b>에서 나옵니다. 기차에서 만난 정원사 덕분에 시작한 농장 책, 할아버지에게 보낸 엽서 연작이 그 예입니다.",
   sections=[
    dict(t="53:31–54:59", title="자기소개 — 미술사에서 만드는 쪽으로", summary="<p>프랑스 남서부 출신이고 파리에서 미술사 학사를 했습니다. 미술에 대해 말하기보다 <b>직접 만드는 쪽</b>이 맞다고 깨달아 라 캉브르에 들어갔다고 합니다. 가장 좋아하는 것은 드로잉이라 더 자유롭게 그릴 수 있는 석사 과정을 고민 중이라고 했습니다.</p>",
     quotes=[("53:46","I realized that I rather make art than to art."),("54:47","what I prefer the most is is drawing.")], frames=[("53:39","자기소개")]),
    dict(t="55:07–58:15", title="무대미술 속 여성들의 아카이브 전시 아이덴티티 — 포스트잇에서 출발", summary="<p>기록이 많지 않은 <b>무대미술 분야 여성들의 작업</b>을 아카이브로 보여 주는 전시 아이덴티티 프로젝트입니다. 전시 예산이 적어 <b>포스트잇</b>에서 출발해, 같은 노란색 큰 종이로 작품 설명(카르텔)을 만들었습니다. 입체 연표도 제안했지만 인쇄비가 비싸 최종안으로 채택되지 않았다고 했습니다. 다른 사람과 함께 작업하는 일의 어려움도 솔직하게 말했습니다.</p>",
     quotes=[("55:30","work with archive to uh show uh the work of women in synography because we don't have a lot of archive about them"),("56:54","they did not have a lot of money for the exhibition. So, I wanted to have something simple. So, I try to work with like postit."),("58:15","it's expensive to print. That's why the project was not the one they choose")], frames=[("55:52","전시 로고"),("57:06","노란 종이 카르텔"),("57:57","입체 연표")]),
    dict(t="58:22–59:48", title="브뤼셀 도시 농장 출판물 — 기차에서 만난 정원사", summary="<p>브뤼셀의 한 장소를 다루는 출판 과제로 <b>도시 농장</b>을 골랐습니다. 여러 사람을 인터뷰하고 농장 도면을 그렸고, 텃밭·경제·교육·정치 참여라는 네 축으로 책을 구성했습니다. 기차에서 우연히 만난 정원사 마티아스 덕분에 시작된 프로젝트라고 했습니다.</p>",
     quotes=[("59:10","the project is organized around several aspect of the farm market gardening economics education and politic engagement."),("59:36","I went to this farm because I met um um a gardener in the train")], frames=[("58:50","농장 책"),("59:21","내지")]),
    dict(t="59:48–1:03:13", title="정치 신문 — 지면을 잠식하는 캐리커처", summary="<p>알리스와 같은 신문 과제입니다. 루시는 <b>프랑스 언론의 극우화 경향</b>을 드러내려고 여러 주간지의 정치적 관점을 한 지면에서 비교하게 했습니다. 섹션이 경제 → 문화 → 정치로 갈수록 주제가 민감해지고, 정치인 캐리커처가 지면을 점점 더 많이 차지합니다. 후반부에는 지금의 정치 상황을 기술적 용어로 설명하는 한 여성 필자(자막상 이름 불명확)의 글을 지면에 크게 실었습니다.</p>",
     quotes=[("1:00:07","the idea was to shed the light on the fascist tendencies within the French media"),("1:00:44","Gradually the section take increasely controversial topics and the caricature of this politician take up more and more space")], frames=[("1:01:08","첫 지면"),("1:01:45","커지는 캐리커처")]),
    dict(t="1:03:13–1:06:53", title="애니메이션 두 편 — 애프터이펙트 카메라, 규칙을 비튼 모션 타이포", summary="<p>자연물을 하나하나 그려 평면에 배치하고 애프터이펙트 카메라로 움직인 애니메이션입니다. 지금 보면 ‘그림은 좋지만 애니메이션은 아쉽다’고 했습니다. 모션 타이포 과제에서는 규칙을 따르기보다 글자로 패턴을 만들었습니다. 교수는 별로라고 했지만 졸업 심사에 온 현업 전문가는 좋게 봤다고 합니다.</p>",
     quotes=[("1:03:31","I had to draw um every piece of nature and learn to use after effect like with um a camera effect."),("1:05:19","for me it's difficult to follow the rules."),("1:05:48","the the professional who came to see our work was like oh this is great.")], frames=[("1:04:44","자연 애니메이션"),("1:06:12","모션 타이포")]),
    dict(t="1:06:53–1:12:02", title="할아버지에게 보낸 파스텔 엽서, 스케치북, 어린이 워크숍", summary="<p>오랜만에 만난 할아버지(시골에서 자란 양봉가)를 생각하며 처음 써 본 <b>드라이 파스텔</b>로 엽서 연작을 그렸습니다. 뒷면에는 할아버지에게 쓴 편지를 담았습니다. 8월에 직접 전했더니 할아버지가 우셨다고 합니다. 3년 중 가장 좋았던 것은 워크숍이라고 했습니다. 그 예로 <b>글 없는 어린이 책</b>을 접는 포스터로 만들고, 아이들이 입을 수 있는 크기로 키워 실제 학교에서 써 보게 한 작업을 소개했습니다.</p>",
     quotes=[("1:07:42","it was the first time during those day I tried a dry pastel."),("1:08:06","the other side was just the letter I wrote to him. And actually I give it um a few weeks ago in August and he cried."),("1:10:11","books. Uh but with no writing in it, it was for children's"),("1:10:43","maybe we can we can do bigger one and the children can wear it.")], frames=[("1:07:58","파스텔 엽서"),("1:10:34","접는 어린이 책"),("1:11:11","아이들이 입는 책")]),
    dict(t="1:12:02–1:15:05", title="학교생활 영상", summary="<p>비닐봉지를 입고 눈밭에서 미끄럼을 타는 등 친구들과 학교에서 놀던 영상을 보여 주며 마무리했습니다. 작업 설명은 없는 구간입니다.</p>",
     quotes=[("1:12:40","So we use plastic bags of course.")], frames=[("1:12:45","학교생활 영상")]),
   ]),
  dict(short="타라", h="타라 · 바우하우스 대학교 바이마르", lead="1:16:54–1:32:51 · 학교 소개 → 학생 잡지 → 장식 서체 → 소리에 반응하는 서체 → 터프팅 카펫 타임캡슐", sum="바우하우스 대학교는 학생이 학기마다 분야를 바꿔 볼 수 있을 만큼 <b>자유로운 커리큘럼</b>과 <b>공방</b>이 특징이라고 소개했습니다. 타라의 작업은 <b>기획부터 후원 유치·인쇄·행사까지 맡은 학생 잡지</b>, 그리고 실험적 서체 두 개입니다.",
   sections=[
    dict(t="1:17:23–1:21:49", title="학교 소개 — 바우하우스 대학교의 자유로운 커리큘럼", summary="<p>1919년 바우하우스(예술·공예·기술의 결합)에서 시작된 학교로, 학생은 약 4천 명이고 4개 단과대학이 있습니다. 시각커뮤니케이션은 사진·영상·글과 이미지·그래픽디자인·타이포그래피 분야로 나뉩니다. 학사는 8학기이고, <b>전공 분야를 고정하지 않고 학기마다 다른 분야나 다른 학과 수업을 들을 수 있다</b>고 했습니다. 사진·영화·판화·석고·모형·금속·목공·섬유 공방이 있습니다. 교환을 온다면 여름 학기를 추천했는데, 연말 전시 ‘summaery’에 5천 명 넘게 찾아온다는 이유였습니다.</p>",
     quotes=[("1:17:53","with back then a revolutionary idea of combining art, craftsmanship and technology."),("1:19:53","we don't have to choose uh focus through our whole time of studying."),("1:20:57","I would highly recommend to come in the summer semester because at the end we have our um great big exhibition.")], frames=[("1:17:41","학교"),("1:20:22","공방"),("1:21:09","연말 전시")],
     extra='<p class="note">자막의 ‘April 199’는 1919년으로 보입니다(바우하우스 설립 연도) <span class="badge g">추정</span></p>'),
    dict(t="1:21:52–1:26:41", title="학생 잡지 『Port』(자막 표기) — ‘키오스크’를 주제로 기획부터 파티까지", summary="<p>해마다 학생들이 만드는 잡지를 4명이 맡았습니다. 주제는 <b>‘키오스크’</b>(동네 편의점)로, 여러 학과의 프로젝트가 모이는 공동체의 장소라는 뜻을 담았습니다. 오픈 콜 포스터, 아이덴티티, <b>후원 유치</b>, 오프셋 인쇄(인쇄소 이름은 자막에서 불명확, 재단·제본은 외부 업체), 출간 파티까지 직접 했습니다. 파티에서는 냉장고 4대를 빌려 그 안에 잡지를 진열했습니다. 올해는 학교 지원금이 적어 외부 후원에 기대야 했고, 일이 많아 힘들었다고 했습니다.</p>",
     quotes=[("1:22:42","we choose the theme of a kiosk for this year's issue."),("1:23:13","reaching out for sponsors to get some financial support"),("1:24:33","we rented four fridges that was very expensive"),("1:26:00","this time the university couldn't give us a lot of financial support.")], frames=[("1:22:01","Port 매거진"),("1:24:17","출간 포스터"),("1:24:37","냉장고 진열")]),
    dict(t="1:26:41–1:30:08", title="70년대 벽지 장식 서체, 자전거 벨 소리에 반응하는 서체", summary="<p>장식을 탐구하는 서체 수업에서 <b>70년대 벽지 무늬</b>의 원과 뾰족한 형태로 실험적 서체를 만들었습니다. 견본집은 학교 프린터로 찍어 직접 꿰매 제본했고, 글자가 무늬가 되는 두 번째 컷도 만들었습니다. 다음 수업에서는 <b>자전거 벨 소리</b>를 시각화한 인터랙티브 서체를 만들었습니다. 웹사이트가 소리를 받으면 두 번째 컷이 나타나는 방식인데, 전시 이틀 전 노트북 마이크 차이 때문에 다시 만들어야 했다고 합니다.</p>",
     quotes=[("1:27:35","the inspiration for my tface come came from the kind of iconic ornaments of um 70 wallpapers."),("1:28:50","My starting point for that was um a bicycle bell"),("1:29:43","we had to do it all over again two days before the exhibition.")], frames=[("1:27:09","70s 견본집"),("1:28:50","자전거 벨 서체"),("1:29:50","전시")]),
    dict(t="1:30:08–1:32:51", title="타임캡슐 카펫 『Data Wins』 — 터프팅", summary="<p>‘타임캡슐’을 만드는 실험 수업입니다. 언젠가 지하실에서 발견될 <b>터프팅 카펫</b>을 만들었고, 처음 써 본 터프팅 건이 무척 재미있었다고 했습니다. 시각적으로는 적외선 위성 사진과 기상도를, 주제로는 기후변화와 재난 관리를 담았습니다. 이 카펫을 위해 숫자 전용 서체도 새로 만들었습니다.</p>",
     quotes=[("1:30:50","I decided to make a quite uh abstract form of time capsule and made a carpet using the um tufting method."),("1:31:58","it was inspired by the infrared satellite images and weather maps and thematically it addressed like topics like climate change"),("1:32:35","I also did made a like new type face for numbers only for that project")], frames=[("1:31:00","터프팅 카펫"),("1:32:28","라벨")]),
   ]),
 ],
 gaps="""
<li><span class="badge x">미확인</span> 0:00–8:19 한국어 진행(사회·인사)과 발표 사이의 한국어 진행·통역 — 영어 자동 자막에 내용이 없습니다</li>
<li><span class="badge x">미확인</span> 질의응답 여부와 내용(자막은 1:32:51 타라의 마무리에서 끝납니다)</li>
<li><span class="badge g">추정</span> 자동 자막의 학교명·인명·작품명 오류를 문맥으로 바로잡은 부분(1926년 설립, 『당나귀 가죽』, 1919년 등). 근거 토글의 원문과 함께 보세요</li>
<li>발표 순서와 이름 연결은 발표 내용(학교 이름)과 설명란 명단을 맞춰 판단했습니다. 첫 발표자는 EnsAD 소개로 볼 때 아드리엔입니다 <span class="badge g">추정</span></li>""",
 sources="""
<li>영상: <a href="https://www.youtube.com/watch?v=JA6PTvx3Kg4" target="_blank">PaTV — 2026_PaTI_가을학기 교환배우미 연찬</a> (2026.9.28, 94분, 영어 자동 자막)</li>
<li>연사 명단·일시·장소: 같은 영상의 설명란</li>
<li>학교: <a href="https://www.ensad.fr" target="_blank">EnsAD</a> · <a href="https://www.lacambre.be" target="_blank">ENSAV La Cambre</a> · <a href="https://www.uni-weimar.de" target="_blank">Bauhaus-Universität Weimar</a></li>""",
)
OUT=os.path.join(ROOT,"sessions",SLUG)
os.makedirs(OUT,exist_ok=True)
open(OUT+"/index.html","w",encoding="utf-8").write(yt.page(v))
d=json.load(open(os.path.join(TOOLS,"done.json"))) if os.path.exists(os.path.join(TOOLS,"done.json")) else {}
d[v["id"]]=SLUG; json.dump(d,open(os.path.join(TOOLS,"done.json"),"w"),ensure_ascii=False)
print("ok",OUT)
