# -*- coding: utf-8 -*-
import os
TOOLS=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(TOOLS)
import sys; sys.path.insert(0,TOOLS)
import yt, os, json
SLUG="2024-09-25-pati-exchange-ensad-briefing"
G='<span class="badge g">추정</span>'
X='<span class="badge x">미확인</span>'
v=dict(
 id="_pLWYpe1IWw", date="2024-09-25", len=7425,
 title="PaTI 연찬 · 2024년 가을학기 교환배움 설명회",
 h1="파리 장식미술학교에서 온 세 사람의 <em>작업과 배움</em><br>2024 가을학기 교환배움 설명회",
 meta="PaTI 큰집 풍류방 · 2024.09.25(물날) 14:00–16:00 · PaTV 유튜브 생중계 녹화 · 교환배우미 발표 약 108분 + 2025 봄학기 교환배움 안내 약 15분",
 sb=dict(base="https://i.ytimg.com/sb/_pLWYpe1IWw/storyboard3_L$L/$N.jpg?sqp=-oaymwENSDfyq4qpAwVwAcABBqLzl_8DBgi-kdS3Bg==", sig="rs$AOn4CLDkawLRRgs0mCfxRRpxFccVtmaZRQ", n=744, c=3, r=3, ms=10000),
 limits="""
<li><span class="badge f">확인됨</span> 이 영상에는 <b>한국어 자동 생성 자막</b>만 있습니다. 발표는 영어로 하고 PaTI 스승이 한국어로 이어서 통역했는데, 자동 자막이 영어 부분도 상당 부분 받아 적었습니다. 요약은 <b>영어 발언과 한국어 통역을 함께</b> 대조해 만들었습니다.</li>
<li><span class="badge g">주의</span> 영어 부분 자막은 군데군데 빠지거나 뭉개져 있습니다(특히 고유명사·인명). 통역과 영어가 다를 때는 영어 발언을 기준으로 하고 차이를 적었습니다.</li>
<li><span class="badge g">주의</span> 장면은 스토리보드 일부(49:30–51:00, 통역자·발표자 세 명·화면이 함께 보이는 강의실 모습과 서체 견본 슬라이드)만 직접 봤습니다. 나머지 장면 캡션은 그 시각의 발언 기준입니다.</li>
<li><span class="badge g">주의</span> 발표자들은 학생이라 외부 이력은 찾지 않았습니다. 작업에 언급된 외부 디자이너·스튜디오·스승 이름도 자막이 불명확해 확실한 것만 적었습니다.</li>""",
 speaker="""
<p class="lead">2024년 가을학기에 프랑스 파리 국립장식미술학교(EnsAD)에서 PaTI로 온 교환배우미 세 사람과, 통역 및 교환배움 안내를 맡은 PaTI 스승입니다.</p>
<div class="people">
<div class="card"><p class="t">발표 · 38:01–53:07 (공동 작업은 21:31–)</p><h4>마티아스</h4><p><span class="badge f">확인됨</span> 설명란: 교환배우미, EnsAD 재학<br><span class="badge f">확인됨</span> 발언: 미술 공부 8년째. 고등학교 과정, 파리의 편집·타입 디자인 학교, EnsAD 그래픽 디자인 과정을 거쳤다고 함(38:01–38:24) · 자수·니팅·직조 등 <b>텍스타일과 글자</b>에 관심<br>"""+X+""" 앞서 다닌 학교명(자막 ‘olivier school’)</p></div>
<div class="card"><p class="t">발표 · 53:33–1:07:27 (공동 작업은 12:43–, 29:06–)</p><h4>알리스</h4><p><span class="badge f">확인됨</span> 설명란: 교환배우미, EnsAD 재학<br><span class="badge f">확인됨</span> 통역: 프랑스 리옹 출신, 이후 파리에서 공부(54:55–55:21) · 드로잉에서 출발해 <b>정치·사회적 발언</b>으로서의 그래픽 디자인에 관심</p></div>
<div class="card"><p class="t">발표 · 2:47–12:03, 1:07:36–1:47:22</p><h4>탕 (설명란 ‘까오’)</h4><p><span class="badge f">확인됨</span> 발언: 베트남에서 커뮤니케이션 대학 2년, 프랑스에서 6년(보르도에서 어학 1년 → 다른 도시에서 기초과정 → 파리 EnsAD)(1:07:52–1:11:23)<br>"""+G+""" 설명란의 ‘까오’와 통역이 부른 ‘탕’은 같은 사람으로 보입니다(설명란 명단 3명 중 남은 한 명)</p></div>
<div class="card"><p class="t">통역 · 교환배움 안내 · 1:48:53–2:03:42</p><h4>민호 (PaTI 스승)</h4><p><span class="badge f">확인됨</span> 사회자 소개: “민호 … 내년 봄학기 교환배움 설명회를 진행”(0:07) · 탕이 PaTI에서 ‘민호’와 일러스트레이션 수업을 듣는다고 함(1:45:17)<br>"""+X+""" 성과 정확한 직함(자막 ‘건민어’)</p></div>
</div>
<p style="font-size:13px;color:#8b95a1">학생들은 공인이 아니라 개인 SNS나 외부 이력은 찾아 붙이지 않았습니다. 발표에서 말한 내용만 정리했습니다.</p>
""",
 tldr="""
<div class="tldr">
<div class="row"><b class="r">학교</b><p>EnsAD(파리 국립장식미술학교) 그래픽 디자인 과정은 타이포·편집·코딩·인터랙티브·디자인사 등 수업이 다양하고, <b>PaTI처럼 원하는 과목을 골라 듣는</b> 구조라고 소개했습니다. 세 사람은 학부 1학년 때 만났습니다.</p></div>
<div class="row"><b class="r">작업 경향</b><p>우연을 겹치는 실크스크린, 디자이너 인터뷰를 책과 설치로 확장한 출판, 영수증 프린터로 짧은 글을 나눠 주는 기계, 철망에 놓은 자수, 반복 복사로 만든 책, 소리를 아카이브하는 웹사이트. 공통적으로 <b>재료의 성질을 메시지로 쓰는</b> 방식이 두드러집니다.</p></div>
<div class="row"><b class="r">교환배움 안내</b><p>2025 봄학기 교환은 <b>지금(가을학기 초) 지원</b>해야 합니다. 절차는 구글 폼 신청 → PaTI 심사·추천(노미네이션) → 상대 학교의 개별 메일 안내입니다. 포트폴리오, 학업 계획서, 영어 성적이 필요합니다. 마감 예로 EnsAD 11월 1일, 벨기에 학교 10월 15일을 들었습니다. 영국 UCA·스위스 바젤 디자인학교와는 학위 연계 프로그램이 있습니다.</p></div>
<div class="row"><b class="r">기억할 말</b><p>“교환학생이 오는 이런 자리는 명함 교환의 시간이고, 우리의 명함은 작업일 수밖에 없다”(민호, 1:47:30)</p></div>
</div>""",
 parts=[
  dict(short="공동 작업", h="공동 작업 · 세 사람이 함께한 워크숍과 프로젝트", lead="0:00–37:46 · 소개 → 실크스크린 워크숍 → 디자이너 인터뷰 출판 → 오픈소스 설치 → 영수증 프린터 도서관", sum="세 사람은 EnsAD에서 함께 한 워크숍과 조별 프로젝트부터 보여 줬습니다. <b>우연한 색과 이미지의 겹침</b>(실크스크린), <b>디자이너 인터뷰를 책·포스터·설치로 확장</b>(출판), <b>디지털을 손에 잡히는 물건으로 만드는</b> 설치가 그 예입니다.",
   sections=[
    dict(t="0:00–2:47", title="소개 — EnsAD 그래픽 디자인 과정", summary="<p>사회자가 프랑스에서 온 세 교환배우미의 이야기, 이어서 민호 스승의 2025 봄학기 교환배움 설명이 있을 거라고 소개했습니다. 마티아스는 세 사람이 파리 장식미술학교(EnsAD) 그래픽 디자인 과정에서 만났다고 했습니다. 타입 디자인, 편집, 코딩, 인터랙티브 디자인, 그래픽 디자인사 등 수업이 많고, 사진·무대미술·도자 같은 다른 분야 수업도 골라 들을 수 있다고 했습니다. 통역은 이를 ‘파티처럼 원하는 과목을 선택해 듣는다’고 옮겼습니다.</p>",
     quotes=[("0:07","낳는 시간을 나누는 시간을 가질 거고요 이후에는 민호 이제 내년 봄학기 교환 배움 설명회를 진행해"),("1:12","Design such as typ Design editorial Design coding and interactive Design also history of"),("2:16","대학원에 다니고 있고 또 대학원 1학년 때 처음 만났습니다 그리고 파티처럼")], frames=[("0:30","발표 시작"),("1:12","학교 소개")],
     extra='<p class="note">통역은 “대학원 1학년 때 처음 만났다”고 했지만, 이어진 영어 발언에서는 지난해가 “학사 3학년 2학기(마지막 해)”였다고 해 학부 과정에서 만난 것으로 보입니다 '+G+'</p>'),
    dict(t="2:47–12:03", title="실크스크린 워크숍 — 색에서 떠올린 이미지를 겹치기 (탕)", summary="<p>학사 마지막 해 2학기에 네덜란드 그래픽 디자이너 <b>하르먼 림뷔르흐</b>(자막 ‘haron limber/하만 림버’)가 이끈 실크스크린 워크숍입니다. 색마다 떠오르는 이미지를 정했습니다(노랑=강황·금, 검정=우주·블랙홀, 파랑=슬픔). 각자 색에 맞는 이미지를 만든 뒤, 무엇을 할지 모르는 상태에서 지시에 따라 서로의 이미지를 <b>겹쳐 찍었습니다</b>. 탕은 외계인·괴물이 섞인 용을 파랑으로, 다른 학생은 석고 조각상을 찍었습니다. 혼자 찍을 땐 너무 밝아 안 보이던 색이 겹치자 <b>디테일과 볼륨이 생기기도, 사라지기도</b> 했다고 합니다. 결과물은 아무렇게나 뽑은 세 색 단어로 지은 제목 『Vanilla Ice Spice』의 작은 책으로 묶었습니다. 2주 뒤 확장 워크숍에서는 파리의 유명한 실크스크린 스튜디오(영어로 ‘도마뱀’이라는 뜻)를 찾아가, 사람 키만 한(통역: 170cm 넘는) 대형 판을 <b>기계로</b> 찍었습니다.</p>",
     quotes=[("3:41","Link directly to the colors for example with the the yellow could be curcuma or Golden the the Black"),("5:08","in the interesting part is like at first When I print the the DRAGON I didn't see it as the color is too bright"),("7:46","vanilla Ice Spice and It's also very random title because van Ice and Spice is from three colors"),("8:43","museum exhibition and companies in in Paris And also in Europe they they print their poster here Because the"),("10:41","중요한 컨셉은 랜덤 있던 거 같아요 우연 우연의 기대 보자였던 거 같고")], frames=[("4:28","탕의 용 이미지"),("7:46","『Vanilla Ice Spice』"),("11:37","대형 실크스크린")],
     extra='<p class="note">워크숍 지도자 이름은 자막으로 ‘하르먼 림뷔르흐(Harmen Liemburg)’로 보입니다 '+G+'. 스튜디오 이름은 자막에서 들리지 않습니다 '+X+'</p>'),
    dict(t="12:43–21:15", title="디자이너 인터뷰를 책과 설치로 — 조별 출판 프로젝트 (알리스)", summary="<p>프랑스에서 활동하며 <b>인터랙티비티를 주요 매체로 쓰는</b> 그래픽 디자이너·컬렉티브 여섯 팀을 인터뷰하고, 그 기록을 책으로 엮은 조별 프로젝트입니다(통역: 200부, 판매하지 않음). 레이아웃·이미지·표지 팀으로 나눠 작업했습니다. 웹 디자이너라면 누구나 쓰는 <b>도구의 화면을 캡처한 이미지만으로</b> 레이아웃을 짜, 작업의 뒷면을 드러냈습니다. 인쇄는 오프셋·디지털 인쇄, 이미지는 리소그래피로 했습니다. 두 번째 단계로 인터뷰에서 나온 질문을 <b>인터랙티브 설치</b>로 만들어 행사에서 보여 줬습니다. 알리스가 반 친구 세 명과 만든 두 색 실크스크린 포스터는 픽셀처럼 조각나 있어, 한 조각씩 떼어 가면 초대장이 되고 포스터는 시간이 지나며 사라집니다. 인쇄소에서 책을 찍어 보는 <b>구체적인 그래픽 디자인 과정</b>을 경험한 프로젝트였다고 했습니다.</p>",
     quotes=[("13:02","so the project was structured in Two Steps first the interview Which let"),("14:06","alter tool of layout so the book has been made just with screenshots of"),("15:40","It's a pret pret poster So it's degrades through the time And you can"),("20:08","보이는이이 포스터는 지금 저 보시는 것처럼 픽셀처럼이 하나로 합쳐지면 거대한 포스터가 되지만 또 픽셀로 떨어져서")], frames=[("13:51","출판물"),("15:33","초대장 포스터"),("21:06","설치")],
     extra='<p class="note">인터뷰한 디자이너들의 이름과 책 제목은 자막에서 정확히 들리지 않습니다 '+X+'. 통역자도 이름은 “발음을 잘 못하겠다”며 생략했습니다(17:19).</p>'),
    dict(t="21:31–28:50", title="오픈소스 정신을 담은 설치 — 바퀴를 돌려 아카이브를 보다 (탕·마티아스)", summary="<p>한 그래픽 디자인 컬렉티브의 작업에서 출발한 설치입니다. 이 컬렉티브는 <b>기술 비평·오픈소스</b>, <b>지식의 확산</b>, <b>글쓰기</b>를 연구 축으로 삼고, 필요한 디지털 도구를 직접 만들어 씁니다. 두 사람은 그 가치인 <b>공유·아카이빙·손으로 만지작거리기(tinkering)</b>를 프로젝트에 담으려 했습니다. 바퀴(휠)를 돌리면 연결된 모니터에서 수업 첫 아이디어부터 레퍼런스, 웹사이트와 도구 제작 과정까지 모든 기록을 볼 수 있습니다. 오픈소스 하드웨어 운동처럼 도면만이 아니라 사진·글·영상·소리·스케치를 모두 나눴다고 했습니다. 책 만들기, 코딩, 아두이노 사용, 전문가들 앞 발표까지 해 본 <b>보람 있는 경험</b>이었다고 했습니다.</p>",
     quotes=[("22:43","important to the collective such as sharing archiving and"),("23:08","depend on what already exists They are not afraid to create the tools and reuse them and adapt"),("24:41","sharing the plans but very We are giving way more such as photos text"),("27:39","돌려서이 지금 저 연결되 있는 모니터로 이들이 리서치한 각가지의 결과물들을 접근할")], frames=[("23:37","웹사이트 화면"),("27:31","바퀴와 모니터")],
     extra='<p class="note">컬렉티브의 이름은 자막에서 알아들을 수 없습니다 '+X+'</p>'),
    dict(t="29:06–37:46", title="영수증 프린터 ‘이상적인 도서관’ — 질문을 고르면 책 발췌가 나온다 (알리스·코코)", summary="<p>알리스와 지금 교토에 교환 중인 친구가 함께 만든 설치입니다. 아카이빙과 타이포그래피 연구를 하는 한 디자이너의 인터뷰에서 출발했습니다. 화면에 <b>정치·사회와 연결된 질문</b>이 뜨면 조이스틱으로 고르고, 그러면 <b>영수증 프린터</b>에서 그 질문에 답이 될 만한 책 발췌가 인쇄됩니다(예: ‘사랑이라는 병을 어떻게 고칠까’). 서점들을 돌며 질문에 맞는 책을 추천받아 발췌를 골랐다고 합니다. 영수증 프린터를 쓴 이유는 종이와 열만 있으면 되어 자원이 적게 들고, 좁은 단이라 <b>짧은 읽기</b>에 알맞고, 접어서 주머니나 지갑에 넣기 쉽기 때문입니다. <b>소비 데이터를 기록하던 물건을 읽기 위한 물건으로 바꾼 것</b>이 핵심입니다.</p>",
     quotes=[("31:51","this machine machine"),("32:02","Yeah and WE biblio ID ideal library in"),("34:36","Roll of paper and and heats so the re is also an"),("35:16","function which is to report numerical data linked to consumption to make it reading objects")], frames=[("32:20","조이스틱과 화면"),("35:32","영수증 출력")],
     extra='<p class="note">함께 작업한 친구 이름은 통역에서 ‘코코’ 정도로 들리고, 그 친구의 작업 주제는 탈식민·페미니즘이라고 했습니다 '+X+'</p>'),
   ]),
  dict(short="마티아스", h="마티아스 · 실과 글자", lead="38:01–53:07 · 자수 → 니팅 머신 글자 → 철망 자수 포스터 → 직조 워크숍 → 켈트 문양 서체", sum="마티아스의 관심은 <b>손으로 만드는 기술(크래프트)</b>로서의 타이포그래피, 특히 <b>텍스타일과 글자의 결합</b>입니다. 자수의 앞뒷면, 실밥, 철망 같은 재료의 성질을 그대로 메시지로 씁니다.",
   sections=[
    dict(t="38:01–42:51", title="자수와 니팅 머신으로 쓴 글자 — 입는 메시지", summary="<p>8년째 미술을 공부해 왔고, 앞으로 그래픽·타입 디자이너로서 <b>손의 작업</b>을 창작에 들이고 싶다고 했습니다. 철망, 채소 자루, 플라스틱 등 여러 바탕에 자수를 놓고, 들어가는 서체도 직접 디자인합니다. 철망이 주는 <b>투명함</b>을 좋아한다고 했습니다. 최근에는 <b>니팅 머신</b>으로 옷감 대신 글자를 짰습니다. 젠더 정체성과 페미니즘 수업에서 레그 워머 같은 몸 장신구에 성차별·동성애 혐오 표현을 짜 넣어, 입었을 때 타투처럼 <b>부끄러워하지 않고 드러내는</b> 효과를 노렸다고 통역했습니다.</p>",
     quotes=[("39:08","bags or FR for example so I like the transparency that fence off"),("39:38","use this machine to create conventional cles I wrote with"),("40:06","har War and I did I did it in the cont of a class about gender Identity and"),("42:27","드러내고자 하는 메시지 혹은 내가 나의 정체성에 관련된 것인데 그걸 더 이상 수치스럽게 생각하지")], frames=[("39:15","철망 자수"),("41:53","니팅 머신 작업")]),
    dict(t="42:51–47:52", title="철망 자수 포스터 — 양쪽에서 읽히는 두 선언문", summary="<p>이스라엘-팔레스타인 분쟁이 다시 격해졌을 때 만든 정치 포스터입니다. 자수는 한쪽에 놓아도 반대쪽에서 보인다는 <b>양면 효과</b>가 있어서, 한쪽에는 가자지구 주민의 선언문, 다른 쪽에는 이스라엘 주민의 선언문을 놓아 <b>두 목소리가 함께 보이게</b> 했습니다. 통역에 따르면 철망은 두 지역을 가르는 선을, 자수 뒤로 삐져나온 실은 전쟁을 겪는 사람들의 처연함이나 눈물을 상징한다고 봐서 일부러 자르지 않았습니다. 이를 스캔해 리소그래프로 인쇄했습니다.</p>",
     quotes=[("43:07","political subject isra and palestinian"),("43:32","very conclusive and specially the double side effect that the metallic fence all"),("45:21","사람의 선언문이 들어가 있고 그리고 반대쪽에는 지금 이스라엘 살고 있는"),("47:24","그 그 전쟁 는 람들 쟁을고 있는 사람들이 가지 있는 처연함 이런 것들을 혹은 눈물 같은 것들을 상징할")], frames=[("44:21","철망 자수 포스터"),("47:40","리소 인쇄 포스터")],
     extra='<p class="note">통역자는 “갑자기 기억이 안 난다”며 일부를 간추려 옮겼습니다(46:50). 실밥의 상징 해석이 마티아스 본인의 말인지 통역자의 덧붙임인지는 분명하지 않습니다 '+G+'</p>'),
    dict(t="48:09–50:42", title="직조 워크숍 — 실 2천 가닥의 직기", summary="<p>텍스타일 학과의 오래된 대형 직기를 써 본 워크숍입니다. 드로잉에서 출발해 실 색을 고르고 소프트웨어로 직조 패턴을 만들었습니다. 다른 학생 11명과 함께 각자의 드로잉을 한 천 안에 섞어 <b>즐거운 봄 같은 무늬</b>를 짰다고 했습니다. 실이 2천 가닥 넘게 걸리는 직기였고, 엄격한 직조 과정 전체를 알게 된 것이 행운이었다고 했습니다.</p>",
     quotes=[("48:33","entire and rigorous process of the weaving so for this"),("48:41","project we created a textile piece with 11 other students all our drawing are mixed"),("50:12","제공했었습니다이 전통 직조기 엄청 컸고요 그리고 개인적으로는이 전통 방식의 직조기를 직접 사용할 수 있어서 큰")], frames=[("48:48","직조 작품"),("50:12","직기")],
     extra='<p class="note">통역은 “제가 실제로 진행한 워크숍”이라고 했지만, 영어 발언은 워크숍에 <b>참여</b>했다는 내용입니다(49:08)</p>'),
    dict(t="50:42–53:07", title="켈트 문양에서 온 모노스페이스 서체", summary="<p>직선과 사선을 섞은 <b>모노스페이스 로마자 서체</b>입니다. 첫 스케치가 전통 <b>켈트 장식 문양</b>에서 영감을 받았고, 서체 이름도 그 문양 이름에서 따왔다고 합니다. 곡선과 둥근 형태를 좋아한다고 했고, 지금 PaTI에서 듣는 <b>한글 서체 디자인 수업</b>에서 이 경험이 어떻게 이어질지 기대한다고 했습니다.</p>",
     quotes=[("50:56","typ face with mix straight and diagonal lines lara because of My"),("51:05","first sketches for this font which are inspired by traditional celtic"),("52:59","한글 폰트 디자인 클래스를 듣고 있는데 내가 경험했던 이런 것들이 어떻게 한글 디자인으로 연결돼서")], frames=[("50:50","서체 견본"),("51:21","서체 견본")],
     extra='<p class="note">서체 이름은 자막에 ‘라하/다하’ 등으로 엇갈려 나옵니다 '+X+'</p>'),
   ]),
  dict(short="알리스", h="알리스 · 정치적 발언으로서의 디자인", lead="53:33–1:07:27 · 자기소개 → 참여형 진 → 에칭 음악 포스터 → 쉼표 서체 → 반복 복사로 만든 책", sum="알리스에게 드로잉은 작업의 출발점이고, 그래픽 디자인은 <b>물질적·인간적 선택을 요구하기 때문에 정치적인 일</b>입니다. 진, 에칭, 복사기처럼 <b>적은 자원으로 할 수 있는 매체</b>를 써서 사회적 메시지를 전했습니다.",
   sections=[
    dict(t="53:33–1:00:01", title="자기소개와 참여형 학생 진", summary="<p>리옹 출신으로 파리에서 공부했고, 그래픽 디자인 외에 공간 디자인, 디자인 철학, 예술 철학, 회화에도 관심이 있다고 했습니다. 일러스트레이션을 통해 그래픽 디자인에 들어왔고, 늘 작업을 <b>정치적 참여</b>와 연결하려 한다고 했습니다. 디자인은 재료와 사람 모두에 대해 선택을 해야 하기 때문입니다. 친구들과 만드는 <b>참여형 학생 진</b>은 누구나 이미지나 증언으로 참여해 정치 뉴스를 질문하는 잡지라고 소개했습니다(통역: 제목은 ‘다시 전한다’와 ‘반응·저항한다’는 뜻을 함께 가진 말, 2022년 시작). 진은 공인된 출판물이 아니고 <b>적은 장비로도 만들 수 있어 표현의 자유</b>가 크다는 점을 강조했습니다.</p>",
     quotes=[("54:14","Design I always tried to Link my practice to political"),("54:31","broly Design istic PR because it requires to do to make choices both"),("57:02","med and It's always of made with little equipment and often"),("57:34","November and aspire the of generation to")], frames=[("54:47","자기소개"),("57:19","학생 진")],
     extra='<p class="note">진 제목은 통역에서 ‘리포스트’로 들립니다 '+G+'. 창간 시점은 영어로 “11월부터”, 통역으로 “2022년”이라고 했습니다.</p>'),
    dict(t="1:00:01–1:03:33", title="에칭 음악 포스터, 쉼표로 만든 서체", summary="<p>지난 학기 워크숍에서 자연의 소리와 타악기에서 영감을 받은 <b>앰비언트·딥 테크노 음악가</b>를 위한 포스터를 에칭으로 만들었습니다. 판을 산에 몇 시간씩 <b>거꾸로 담가 부식을 키워</b>, 통제되지 않는 유기적 형태로 음악과 연결했다고 했습니다. 구성은 중앙 정렬을 썼습니다. 이어서 <b>쉼표(,)만으로 모든 글자를 만든</b> 디스플레이용 서체를 소개했습니다.</p>",
     quotes=[("1:00:38","the sound of nature and percussion under the name of ambi deep"),("1:01:04","and I imed the PL in the A during hours upside down to increase the"),("1:03:09","페이스는 그 타입 페이스는 저 커마로 코마를 활용해서 만들어진 거였습니다 그래서 이것은 좀 그 뭐랄까요 그")], frames=[("1:00:18","에칭 포스터"),("1:03:01","쉼표 서체")],
     extra='<p class="note">음악가 이름은 자막에서 들리지 않습니다 '+X+'</p>'),
    dict(t="1:03:33–1:07:27", title="반복 복사로 만든 책 — 조립 라인 노동 비판", summary="<p>서로 다른 두 텍스트에서 발췌해 엮은 책입니다. 같은 문장을 <b>복사기로 계속 반복 복사</b>해, 조립 라인에서 같은 동작을 되풀이하는 노동을 흉내 냈습니다. 그래서 책은 실험적 인쇄로 생긴 <b>‘소음’ 페이지와 조용한 페이지</b>가 번갈아 나옵니다. 통역은 『모던 타임스』를 예로 들며, 단조로움과 비인간성, 사람이 중시되지 않는 현대 산업 현장에 대한 비판이라고 설명했습니다.</p>",
     quotes=[("1:04:37","repetitive task to mimic the word of the text in photocopying repe extracts of the text"),("1:04:53","this experimental printing Yes more silence"),("1:06:33","연속적으로 복사기를 해 복사를 해냈을 때 그 벌어지는 현상들 그러니까 아")], frames=[("1:04:29","복사로 만든 책"),("1:05:48","내지")],
     extra='<p class="note">어떤 텍스트를 썼는지는 자막에서 확인하지 못했습니다 '+X+'</p>'),
   ]),
  dict(short="탕", h="탕 · 이동하는 사람의 드로잉·편집·코딩", lead="1:07:36–1:47:22 · 6년의 여정 → 드로잉에서 출발한 작업 → 편집 → 코딩 → PaTI에서의 배움", sum="베트남에서 프랑스로, 다시 한국으로 온 탕에게 핵심어는 <b>이동</b>과 <b>이중 문화</b>입니다. 작업은 일러스트레이션·편집·코딩 세 갈래로 나눠 소개했고, 어린 시절부터 그려 온 용과 괴물, 동양 문화, 도시의 소리가 반복해서 나옵니다.",
   sections=[
    dict(t="1:07:36–1:15:08", title="베트남–프랑스–한국, 6년의 여정과 ‘이중 문화’", summary="<p>베트남 커뮤니케이션 대학에서 2년 공부하다 그래픽 디자인에 끌려 프랑스로 갔습니다. 프랑스어와 영어, 날씨와 음식, 행정 서류와 어려운 수업까지 <b>처음부터 다시 시작</b>했다고 했습니다. 6년을 살며 서구 문화를 흡수했지만 아시아 문화 배경도 안에 있어 <b>이중 문화</b>를 갖게 됐고, 그것이 한국에 오게 된 동기라고 했습니다. 베트남에서도 프랑스에서도 자주 옮겨 다녔기 때문에 이동은 <b>정체성과 지역 문화를 묻게 하는</b> 중요한 키워드입니다. 한국의 예술·디자인 교육이 프랑스와 매우 달라 흥미롭다고 했습니다.</p>",
     quotes=[("1:08:00","Vietnam for Two years is the university of communication and while being studying"),("1:09:40","kind of a double culture because um six years living in France make me"),("1:10:37","designs and art Here is very very interesting and the more interesting is is very different from what I saw in"),("1:11:32","some kind of important to me and it Give me many the the questions about my Identity or the")], frames=[("1:08:30","자기소개"),("1:11:08","이동의 경로")]),
    dict(t="1:15:08–1:26:38", title="드로잉에서 출발한 작업 — 목탄, 쌀종이 조각, 카드, 말 그림", summary="<p>드로잉은 미술과 디자인에 들어온 첫걸음입니다. 프랑스에서는 드로잉을 <b>다른 형식과 기법으로 옮기는 법</b>을 배웠다고 했습니다. 식탁보로 쓰는 얇은 종이에 찢어지지 않게 <b>목탄</b>으로 겹을 쌓은 큰 그림, 쌀과 종이를 갈아 만든 <b>괴물 조각</b>을 유리 상자에 넣어 숲에 둔 설치(어린 시절의 상상 세계와 바깥 세계의 관계)를 보여 줬습니다. 실크스크린 수업에서는 자신을 이루는 여덟 요소를 <b>모으는 카드</b>로 만들었습니다. 중국 가정에 흔한 <b>행운의 말 그림</b>을 다시 그려, 말들의 경주를 사회의 경쟁으로 비틀었습니다. 느긋한 말, 애쓰는 말, 노력하지 않아도 되는 ‘금수저’ 말이 등장합니다. 예전에 만든 포스터는 PaTI 포스터 수업에서도 다시 활용했다고 했습니다.</p>",
     quotes=[("1:16:37","eating So it's a challenge that I need to use some technique that I I Don't i i I might not tear the paper"),("1:18:45","already Yeah the the is the sculpture that I make from rice and paper I just grind it into"),("1:22:12","c We have eight cars and It's like this eight parts that represent myself that I have to collect to"),("1:23:45","the second positions There's a horse that working also I mean like there some people born with the the Golden spoon They don't have to")], frames=[("1:16:21","목탄 드로잉"),("1:19:11","쌀종이 조각 설치"),("1:22:58","말 그림 실크스크린")]),
    dict(t="1:26:38–1:35:47", title="편집 — 바쇼의 하이쿠, 벨 훅스와 켄터키 민법", summary="<p>EnsAD는 1학년 기초과정부터 책·표지 디자인 수업이 많고, 2~3학년이면 북 디자인·제본·표지 수업이 더 늘어 <b>편집에 집중</b>한다고 했습니다. 2학년 때는 <b>마쓰오 바쇼의 하이쿠</b>를 단어 단위로 쪼개 트레이싱지 페이지에 흩어 놓았습니다. 사진을 원래 시를 짐작하게 하는 힌트로 넣어, 읽는 사람마다 <b>새로운 시</b>를 조합하게 했습니다. 3학년 때는 전혀 다른 두 텍스트를 한 권으로 엮는 과제를 했습니다. 알리스가 추천한 <b>벨 훅스의 『올 어바웃 러브』</b>와, 훅스가 자란 <b>켄터키주의 결혼·이혼 민법</b>을 트레이싱지로 겹쳐, 사랑에 대한 철학적·낭만적 글과 법의 문장을 대비시켰습니다.</p>",
     quotes=[("1:27:03","editorial project even that When It was in first year uh It's the time that we are not separated into Fields or"),("1:28:09","a mat material mas is a very famous poet Japanese poet"),("1:29:05","if we place the ords of the Words randomly AS We want It's we create a new poem in in our way"),("1:32:56","law sections of divorce and marriage and was a civil law from kentucky State")], frames=[("1:28:48","하이쿠 책"),("1:32:24","『올 어바웃 러브』 편집")],
     extra='<p class="note">자막 ‘mas B/마츠오 바시’는 마쓰오 바쇼, ‘Bell hooks’는 벨 훅스로 보입니다 '+G+'</p>'),
    dict(t="1:35:47–1:45:08", title="코딩 — 소리 아카이브 웹사이트, 죽은 사람과 대화하는 플랫폼", summary="<p>코딩은 처음 해 보는 까다로운 분야지만 흥미롭다고 했습니다. 2학년 웹사이트 과제의 주제는 <b>소음 공해</b>였습니다. 공사·산업에서 나는 ‘회색 소음’과 사람·새 같은 삶의 ‘녹색 소음’을 나누고, 녹색 소음을 녹음해 사진·이름·설명·시간·장소와 함께 <b>예술 작품처럼</b> 보여 주는 아카이브를 만들었습니다. 소리를 그래픽 요소로 다뤄 본 첫 경험이고, 소리가 지역 문화와 깊이 이어져 있다는 걸 깨달았다고 했습니다(지금 사는 합정에서는 노래방 소리를 많이 듣는다고 함). 마지막 프로젝트는 북유럽 데이터센터에서 일하다 사고로 숨진 여성 노동자 이야기에서 출발했습니다. 그 영혼이 기계에 깃들었다고 상상하고, 그녀와 디지털 세계의 미래를 묻는 <b>대화 플랫폼</b>을 만들었습니다. <b>메이키 메이키</b>를 써서 사람들이 손을 잡아 회로를 닫아야 작동하게 했고, 아시아의 영혼 부르는 놀이(통역: 분신사바)에서 형식을 빌려 왔다고 했습니다.</p>",
     quotes=[("1:36:19","like sounds pollution so I want to just questions the word sound pollution that because in our"),("1:37:31","that we can hear but it's like kind of i want to treat it like a piece of Art like a painting because"),("1:39:41","for now I listen a lot of the sound of karaoke here and It's totally different from France So it's kind of some some we"),("1:41:13","of Europe there a female workers when she work there for main the machine"),("1:42:26","turn it on or off and we have to use the hand to to holding together to to make the the Circle Electric")], frames=[("1:37:46","소리 아카이브 사이트"),("1:42:35","손을 잡아 작동하는 설치")],
     extra='<p class="note">플랫폼 이름과 실제 사건의 사실관계는 자막만으로 확인하지 못했습니다 '+X+'</p>'),
    dict(t="1:45:08–1:48:09", title="PaTI에서의 배움, 그리고 ‘명함은 작업’", summary="<p>PaTI에서 일러스트레이션(민호), 소리 디자인, 타이포그래피, 매주 포스터를 만드는 포스터 디자인 수업을 듣고 있다고 했습니다. 소리 수업은 앞서 소개한 소리 작업과 이어집니다. 가장 흥미로운 것은 <b>명상</b> 수업이라고 했습니다. 디자인 이야기를 할 줄 알았는데 불교와 철학에 대해 이야기하고, 한 주에 배운 것을 돌아보며 자신과 친구들과 연결되는 시간이라는 것입니다. 마무리에서 민호 스승은 교환학생이 오는 자리는 <b>명함 교환의 시간</b>이고 우리의 명함은 작업이니, 배우미들도 이들을 초대해 작업을 보여 주고 함께할 프로젝트를 찾아보라고 권했습니다.</p>",
     quotes=[("1:45:33","medium that I had to use I take the sound Design with remy and It's very interesting because uh It's turn out to be the same with the the project about"),("1:46:12","very very for me is very interesting one because because I"),("1:47:30","이게 항상 교환 학생들이 오면 그 요런 시간은 사실은 명함 교환의 시간이잖아요 그 지금 우리의 명함"),("1:47:46","공유할 수 있는 도모할 수 있는 프로젝트가 있는지 이렇게 한번 보시는 것이 필요 할 것 같아요 그러라고 있는")], frames=[("1:45:41","PaTI 수업"),("1:47:39","마무리")],
     extra='<p class="note">PaTI 수업 스승 이름은 자막에 ‘minho’, ‘remy’ 등으로 나오지만 정확한 이름은 확인하지 못했습니다 '+X+'</p>'),
   ]),
  dict(short="교환 안내", h="2025 봄학기 교환배움 안내", lead="1:48:53–2:03:42 · 지원 시기 → 절차와 준비물 → 대상 학교와 마감 → UCA·바젤 학위 연계 → UCA 스승 방문", sum="민호 스승이 2025 봄학기 교환배움 정보를 간추려 전했습니다. 핵심은 <b>한 학기 전에 지원이 열린다</b>는 것, 그리고 <b>PaTI의 추천(노미네이션) 마감이 학교마다 다르다</b>는 것입니다. 2024년 가을 기준 정보이니, 실제 지원 때는 최신 공지를 확인하세요.",
   sections=[
    dict(t="1:48:53–1:54:27", title="지원 시기와 절차, 준비물", summary="<p>협정 학교들이 다음 학기 학생을 <b>지금</b> 모집하므로, 2025 봄학기에 가려면 지금 지원해야 합니다. 이미 운영기획팀 메일과 카카오워크로 안내가 나갔다고 했습니다. 절차는 다음과 같습니다. ① 온라인 신청 폼(구글 폼)으로 의사를 알리고, 알림이 안 갈 수 있으니 스승에게 메일도 한 번 더 보냅니다. ② PaTI가 기준 충족 여부를 심사해 <b>노미네이션</b>(이름과 정보를 상대 학교로 보냄)합니다. ③ 상대 학교가 개인 메일로 준비물과 양식을 안내합니다. ④ 학교 규정에 따라 지원하고, 선발 여부를 메일로 받습니다. 준비물은 <b>포트폴리오</b>, <b>학업 계획서</b>(그 학과에서 무엇을 공부할지), 영어 성적(6.5 또는 7 이상)입니다. 재학 배우미만 지원할 수 있고, 복학 예정자는 등록했다면 가능하다고 했습니다.</p>",
     quotes=[("1:49:50","학교들에서 그 학생을 모집 하는 시기가 지금이기 때문에 그렇습니다 그러니까 2025년 봄학기에 내가"),("1:52:19","알림이 오지 않을 수 있어요 그러니까 제메일로 한 번 더 내가이 구글 신청"),("1:52:52","6.5 혹은 7 이상의 성적표 영어 성적표가 있어야 되고요 그리고 말씀드렸던 학업"),("1:53:24","여러분들을 미네이 여러분들의 이름과 여러분들의 정보를 취합해서 특정 학교로 보내게 됩니다")], frames=[("1:49:19","2025 봄학기 안내"),("1:51:09","지원 절차"),("1:52:52","준비물")],
     extra='<p class="note">‘6.5 혹은 7 이상’은 어떤 영어 시험 기준인지 말하지 않았습니다. IELTS 점수로 보입니다 '+G+'</p>'),
    dict(t="1:54:27–1:57:12", title="대상 학교와 노미네이션 마감", summary="<p>협정 학교 목록과, 이번에 2025 봄학기 교환이 열려 지원을 요청한 학교 목록을 따로 보여 줬습니다(후자는 계속 업데이트). 발표한 세 사람의 학교인 파리 <b>EnsAD</b>는 노미네이션 마감이 <b>11월 1일</b>, 벨기에 학교(자막 ‘엔서브 라프레’)는 <b>10월 15일</b>이라 서둘러야 한다고 했습니다. 이후 정보는 카카오워크와 운영지원팀 메일로 안내한다고 했습니다.</p>",
     quotes=[("1:55:46","프랑스에 있죠 지금 보면은 여기 노미네이션 데드라인이 11월 1일이에요 무슨 얘기냐면 여기에 가고자 하는"),("1:56:10","엔서브 라프레 같은 경우는 벨기에 있는 학교고 이거 역시 지금 얼마 남지 않았죠 자 10월 15일까지")], frames=[("1:54:45","협정 학교 목록"),("1:55:46","마감 일정")],
     extra='<p class="note">벨기에 학교는 ENSAV 라 캉브르(ENSAV La Cambre)로 보입니다 '+G+'. 화면의 학교 목록 전체는 확인하지 못했습니다 '+X+'</p>'),
    dict(t="1:57:12–2:03:42", title="UCA·바젤 학위 연계 프로그램과 UCA 스승 방문", summary="<p>영국 <b>UCA</b>(런던 근교 여러 지역 캠퍼스)와 스위스 <b>바젤 디자인학교</b>와 학위 연계 협정이 있습니다. 한배움(학부) 과정은 PaTI에서 3.5년(3학년을 마치고 한 학기 이상 더 수료)을 마친 뒤 지원합니다. UCA는 그래픽 디자인이면 1년, 일러스트레이션·애니메이션·필름·순수미술·사진 등 다른 전공이면 2년을 더 공부하면 학위가 나옵니다. 바젤은 2년을 공부해야 합니다. 더배움(대학원) 과정은 PaTI 1.5년 뒤 UCA 1년 또는 바젤 2년이라고 했습니다. UCA 국제교류 담당 스승이 <b>10월 8일 PaTI를 방문</b>해 1:1 면담을 열고, 그 뒤 UCA 타이포그래피 담당 스승과 온라인 포트폴리오 면담, 11월경 다른 분야 스승들과의 면담도 기획 중이라고 했습니다. 학위 연계에 관심이 없더라도 <b>외국 스승에게 작업을 보여 주고 의견을 듣는 기회</b>로 참여해 보라고 권했습니다.</p>",
     quotes=[("1:57:29","배우이은미 마친 배우이 혹은 자 3.5년 그러니까 3학년을 마치고 그리고 또"),("1:58:05","3.5년을 수학하고 난 다음에 그래픽 디자인일 경우에는 1년 더 여기서"),("2:00:03","지금 소통을 하고 있고요 이분이 어 이제 오는 얼마 안 남았죠 10월"),("2:01:38","스승이 내 작업을 면밀히 보고이 작업에 대서 어떤 의견을 주는지 어")], frames=[("1:57:20","학위 연계 프로그램"),("1:59:54","UCA 스승 방문")],
     extra='<p class="note">‘한 배/더 배’는 PaTI의 한배움(학부)·더배움(대학원)으로 보입니다 '+G+'. 더배움 과정의 바젤 기간 설명은 말이 엇갈려(1.5년+2년) 정확하지 않을 수 있습니다. UCA 스승들의 이름(자막 ‘룩 시먼스’, ‘톰 데이’)은 확인하지 못했습니다 '+X+'</p>'),
   ]),
 ],
 gaps="""
<li><span class="badge x">미확인</span> 영어 발표 중 자동 자막이 빠지거나 뭉개진 부분(예: 12:03–12:43, 18:08–18:26, 29:13–30:28, 45:41–46:32, 57:49–58:25, 1:12:02 전후). 한국어 통역으로 보완했지만 통역도 간추린 곳이 있습니다</li>
<li><span class="badge x">미확인</span> 인용된 외부 디자이너·컬렉티브·스튜디오·음악가·PaTI 및 UCA 스승의 정확한 이름</li>
<li><span class="badge x">미확인</span> 슬라이드에 나온 작업 이미지와 학교 목록 전체(스토리보드는 일부만 직접 봄)</li>
<li><span class="badge x">미확인</span> 질의응답 — 안내 뒤 박수로 끝나고(2:03:42) 질의응답은 영상에 없습니다</li>
<li><span class="badge g">추정</span> 자막 오류를 문맥으로 바로잡은 이름(하르먼 림뷔르흐, 마쓰오 바쇼, 벨 훅스, 라 캉브르 등). 근거 토글의 원문과 함께 보세요</li>""",
 sources="""
<li>영상: <a href="https://www.youtube.com/watch?v=_pLWYpe1IWw" target="_blank">PaTV — PaTI 연찬 | 2024년 가을학기 교환배움 설명회</a> (2024.09.25, 약 124분, 한국어 자동 자막)</li>
<li>발표자 명단·학교·일시·장소: 같은 영상의 설명란</li>""",
)
OUT=os.path.join(ROOT,"sessions",SLUG)
os.makedirs(OUT,exist_ok=True)
open(OUT+"/index.html","w",encoding="utf-8").write(yt.page(v))
d=json.load(open(os.path.join(TOOLS,"done.json"))) if os.path.exists(os.path.join(TOOLS,"done.json")) else {}
d[v["id"]]=SLUG; json.dump(d,open(os.path.join(TOOLS,"done.json"),"w"),ensure_ascii=False)
print("ok",OUT)
