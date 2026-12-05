# -*- coding: utf-8 -*-
import os
TOOLS=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(TOOLS)
import sys; sys.path.insert(0,TOOLS)
import yt, os, json
SLUG="2023-08-29-alex-balgiu-graphic-listening"
v=dict(
 id="JG7Ii9tdDwU", date="2023-08-29", len=3087,
 title="PaTI 연찬 · 알렉스 발지우 · 그래픽 듣기에 대하여",
 h1="읽기는 디자인, 듣기는 작곡<br><em>그래픽 듣기에 대하여</em> · 알렉스 발지우",
 meta="PaTI 연찬 · 제1회 PaTI 국제워크숍(PaTI IWW 2023) · 2023.8.29 PaTV 유튜브 생중계 녹화 · 영어 렉처 퍼포먼스 약 51분",
 sb=dict(base="https://i.ytimg.com/sb/JG7Ii9tdDwU/storyboard3_L$L/$N.jpg?sqp=-oaymwENSDfyq4qpAwVwAcABBqLzl_8DBgin-renBg==", sig="rs$AOn4CLAX3mOwIofSihzIzDnDL1QtZFryvQ", n=310, c=3, r=3, ms=10000),
 limits="""
<li><span class="badge f">확인됨</span> 이 영상에는 <b>영어 자동 생성 자막</b>만 있고, 요약은 그 자막(0:22–51:16)과 설명란을 바탕으로 했습니다. 영상 전체를 다뤘습니다.</li>
<li><span class="badge g">주의</span> 이 영상은 일반 강연이 아니라 어두운 공간에서 낭독·음악·영상·움직임이 섞인 <b>렉처 퍼포먼스</b>입니다. 음악·박수만 있는 구간이 길고, 한국어 통역이나 한국어 발화로 보이는 부분은 자막에 “foreign”으로만 찍혀 <b>내용을 확인하지 못했습니다</b>.</li>
<li><span class="badge g">주의</span> 자동 자막이라 고유명사가 틀린 곳이 많습니다(예: ‘mediatek’=미디어테크(도서관), ‘ikal/ekaline lausanne’=ECAL 로잔, ‘Jackson McLeod’=잭슨 맥 로, ‘Gerald fiadero’=주앙 피아데이루로 추정). 문맥으로 바로잡은 곳엔 <span class="badge g">추정</span>을 붙였고, 근거 토글엔 자막 원문을 그대로 두었습니다.</li>
<li><span class="badge f">확인됨</span> 스토리보드 장면 일부(0:00–1:20 포스터·공연장·텍스트 화면, 7:30–8:50 영상 속 책과 그림, 15:00–16:20 퍼포먼스, 34:30–35:50 파란 오프셋 인쇄물)는 직접 열어 봤습니다. <span class="badge g">주의</span> 나머지 캡션은 그 시각 발언 기준입니다.</li>""",
 speaker="""
<p class="lead">연사는 교육자·디자이너·작가 알렉스 발지우(Alex Balgiu, 공인)입니다. 아래 이력은 <b>영상 설명란</b>, 영상 속 발언, 웹에서 직접 열어 본 페이지를 기준으로 했습니다.</p>
<div class="people">
<div class="card"><p class="t">연사 · 0:22–51:16</p><h4>알렉스 발지우 Alex Balgiu</h4>
<p><span class="badge f">확인됨</span> 설명란: 교육자, 디자이너, 작가, ‘하이델베르크 GTO 52(오프셋 인쇄기)만큼 나이 든’ 책 수집가. 집단 창의성을 위한 공간을 디자인하고 다양한 전달 방식을 실험하는 데 관심. 로잔(ECAL), 리옹(ENSBA), 파리(Doc &amp; PCa), 교토(빌라 구조야마) 등에서 읽고 놀고 퍼뜨림. 올리비에 르브룅과 편집 인형극 시리즈 <b>Bibliomania</b>를 만들어 순회 중. “요즘은 숲과 강에서 배우는 중”<br>
<span class="badge f">확인됨</span> 『Women in Concrete Poetry 1959–1979』 모니카 데 라 토레와 공동 편집, Primary Information, 2020, 384쪽 — <a href="https://artbook.com/9781734489729.html" target="_blank">artbook.com</a><br>
<span class="badge f">확인됨</span> 영상 속 발언: 2016년 개인 책 수집에서 ‘designing writing’ 프로젝트 시작, 2017년 ECAL 로잔에서 연구 프로그램으로 발전(27:16–29:29). 파리에 오프셋 인쇄기가 있는 공유 작업실 운영(33:13)<br>
<span class="badge g">추정</span> 검색 결과로만 본 관련 페이지(열어 보지 않음): <a href="https://hyperallergic.com/587077/women-concrete-poets-anthology-primary-information/" target="_blank">Hyperallergic 서평</a>(열어 봤으나 편집자 이름은 나오지 않음)</p></div>
<div class="card"><p class="t">맥락 · PaTI IWW 2023</p><h4>제1회 PaTI 국제워크숍</h4>
<p><span class="badge f">확인됨</span> 설명란 해시태그 #PaTIIWW2023 #제1회파티국제워크숍. 영상 속 발언: PaTI에서 진행 중인 워크숍의 참여자를 ‘listeners(듣는 이들)’라 부르고(11:36), 전날 이들과 파주 인근 인쇄소를 방문했으며(34:40), 다음 날 오후 4시 산을 걷고 파주출판도시를 촉각으로 경험한 뒤 ‘함께 듣기’ 세션을 연다고 안내(50:20–50:59)</p></div>
</div>
""",
 tldr="""
<div class="tldr">
<div class="row"><b class="r">핵심 생각</b><p><b>읽기는 디자인의 실천, 듣기는 작곡의 실천</b>. 출판과 유통도 디자인의 한 방식이며, 언어를 타자기·몸·몸짓·공간·시간 같은 도구로 물질화한다고 했습니다.</p></div>
<div class="row"><b class="r">악보(score)</b><p>인쇄물은 과거의 <b>기록</b>이면서 미래를 위한 <b>그래픽 악보</b>가 될 수 있다. 좋은 악보는 해석자를 통제하지 않고 <b>창의성에 에너지를 준다</b>(잭슨 맥 로의 가타, 할프린의 RSVP 사이클).</p></div>
<div class="row"><b class="r">방법</b><p>버려질 도서관 책을 관객과 오려 붙여 아티스트북으로, 무용과 학생들과 <b>공간을 페이지로</b>, 책을 물통에 담아 해변·숲으로, 오프셋 인쇄기로 <b>수평선에 주의를 기울이는 지침</b>을 찍어 바닷가에서 함께 실행.</p></div>
<div class="row"><b class="r">기억할 말</b><p>디자인은 우리를 둘러싼 것에 <b>주의를 기울이게</b> 돕는다. 여러 장을 찍어도 한 장 한 장이 다르다 — 거기 들인 삶·공간·시간·에너지가 다르기 때문.</p></div>
</div>""",
 parts=[
  dict(short="열기", h="열기 — 발걸음 속의 보이지 않는 것", lead="0:19–6:23 · 낭독 퍼포먼스 → ‘그래픽 듣기’로의 초대 → 책 수레와 사물들 → 한산(Cold Mountain)", sum="강연은 설명 없이 어두운 공간에서 낭독과 음악으로 시작합니다. 책과 사물을 하나씩 꺼내 보이며 ‘함께 읽는 시간’으로 관객을 들입니다.",
   sections=[
    dict(t="0:19–2:03", title="낭독 — “보이지 않는 것은 발걸음 속에”", summary="<p>음악과 함께 시 같은 글을 낭독했습니다. 더 잘 보기 위한 안경도, 관념도, 이미지도 필요 없고, <b>보이지 않는 것은 안에도 밖에도 저 너머에도 있지 않고 발걸음 속에</b> 있다는 내용입니다. 봄·가을·여름·겨울의 대기, 윤곽도 한계도 없이 떠다니는 시간, 매 순간의 분위기가 삶의 참모습을 준다는 구절이 이어졌고, 같은 문장을 반복하며 끝났습니다. 낭독한 글의 출처는 영상에서 밝혀지지 않습니다.</p>",
     quotes=[("0:22","step of gesture no need to stand glasses to see better"),("0:46","Illuminating Vision no vision or divisible but the invisible the invisible is"),("0:54","neither inside nor outside neither the Beyond nor the inside of that but in the"),("1:02","footsteps no sight no life no sound no gesture it")], frames=[("0:00","PaTI IWW 포스터 ‘On Graphic Listening 그래픽 듣기에 대하여’(직접 확인)"),("0:30","어두운 공간의 낭독(직접 확인)"),("1:00","텍스트 화면(직접 확인)")],
     extra='<p class="note">낭독 글의 저자는 확인하지 못했습니다 <span class="badge x">미확인</span></p>'),
    dict(t="2:03–6:23", title="‘그래픽 듣기’의 함께 읽기 — 책 수레와 사물들", summary="<p>“그래픽 듣기에 대한 <b>함께 읽기의 시간</b>에 오신 걸 환영합니다”라며 시작했습니다. 파주출판도시의 <b>책이 가득한 수레</b>, 걷기와 소리에 관한 책들(책이면서 <b>상자</b>이기도 한), 기록이면서 <b>그래픽 악보</b>이기도 한 새김(inscription), 걸으며 쓴 집으로 보내는 편지, 말(pawn)이 든 봉투를 차례로 꺼내 소개했습니다. 이어 음악과 함께 “한산(Cold Mountain)에 갔다 돌아오라”는 구절을 반복했습니다. 사이사이 한국어 발화나 통역으로 보이는 부분은 자막에 잡히지 않았습니다.</p>",
     quotes=[("2:03","welcome to a time of share reading on graphic listening"),("2:15","a cart full of books in paju book City"),("2:42","books on walking sound that are not only books but our boxes"),("3:01","an inscription a graphic notation that is also a record")], frames=[("1:10","휴대전화 속 텍스트(직접 확인)"),("2:20","책 수레"),("5:10","한산 낭송")],
     extra='<p class="note">‘Cold Mountain’은 당나라 시인 한산(寒山)의 시를 가리킬 수 있으나 영상에서 밝히지 않았습니다 <span class="badge g">추정</span></p>'),
   ]),
  dict(short="실천", h="읽기·듣기·출판으로서의 디자인", lead="6:23–12:01 · 실천의 키워드 → 종이를 펼쳐 시를 찾기 → 앨빈 루시에 → 버려질 책을 아티스트북으로", sum="연사의 관심을 압축한 대목입니다. <b>읽기=디자인, 듣기=작곡, 출판과 유통=디자인의 방식</b>.",
   sections=[
    dict(t="6:23–9:58", title="실천의 키워드, 그리고 ‘종이를 펼치고 시를 찾으라’", summary="<p>자신의 실천을 몇 가지 예로 보여 주겠다며 관심사를 밝혔습니다 — <b>디자인의 실천으로서 읽기</b>, 음악·몸짓·출판을 <b>작곡하는 실천으로서 듣기</b>, <b>디자인의 방식으로서 출판과 유통</b>, 그리고 타자기·몸짓·공간·시간 같은 도구로 <b>언어를 물질화</b>하는 접근입니다. 이어 사물을 조작하며 “이 종이를 펼치고 시를 찾으세요”를 반복하는 퍼포먼스를 했고, 방 안의 공명 주파수가 말을 덮어 가는 녹음(“I am sitting in a room…”)이 흘렀습니다. 연사는 20:51에 이것이 <b>앨빈 루시에</b>의 작품이라고 밝혔습니다.</p>",
     quotes=[("6:31","among these things is reading reading as a practice of Designing and"),("6:38","listening as a practice of composing composing music composing gesture composing publishing"),("6:46","publishing and distribution as the mode of Designing as an approach to materializing language with tools"),("7:12","this paper and find a poem")], frames=[("7:30","공연 공간(직접 확인)"),("8:00","영상 속 책 펼침(직접 확인)"),("8:20","펜촉이 든 전구 그림(직접 확인)")]),
    dict(t="9:58–12:01", title="버려질 책을 새 아티스트북으로", summary="<p>2021년 남프랑스의 한 <b>공공 도서관(미디어테크)</b>이 시즌 행사에 초대했을 때, 도서관 소장품으로 작업하고 싶었다고 했습니다. 파주출판도시에 있는 만큼 <b>책의 생애</b>는 우리가 함께 고민하는 문제라며, 도서관은 자리가 모자라 책을 폐기해야 할 때가 있다고 했습니다. 그래서 창고에서 버려질 책을 모아 <b>관객과 함께 세 번의 워크숍</b>을 열어 오리고 붙여 새 <b>아티스트북</b>으로 바꾸고, 이것이 디자인·예술 오브제로 다시 도서관의 일부가 되게 했습니다. 여기서 디자인의 몸짓은 <b>변형과 수정</b>, 그리고 <b>사물의 생애에 주의를 기울이는 일</b>이라고 했고, 지금 PaTI 워크숍에서도 ‘듣는 이들’과 함께 감각으로 듣기, 디자인하며 듣기가 세상 속 행동과 몸짓에 어떤 영향을 주는지 성찰하고 있다고 했습니다.</p>",
     quotes=[("9:58","a library in France in the south of France named um mediatek DeVries"),("10:55","their depot and gather all the books that we're going to be thrown away and transform them with the audience"),("11:28","so the gesture of working and designing here is one of transformation of modification"),("11:45","we are concerned during a workshop that we're currently doing at party reflecting how")], frames=[("10:20","도서관 이야기"),("11:10","워크숍 결과물")],
     extra='<p class="note">도서관 이름(자막 ‘mediatek DeVries’)은 확인하지 못했습니다 <span class="badge x">미확인</span></p>'),
   ]),
  dict(short="출판물", h="악보가 되는 인쇄물 — 소리시 신문과 구체시 선집", lead="12:11–17:56 · 소리시 신문 → 퍼포먼스 → 『Women in Concrete Poetry』", sum="인쇄물은 지난 일을 <b>기록</b>하는 동시에 미래를 위한 <b>그래픽 악보</b>가 될 수 있다는 생각을 두 출판물로 보였습니다.",
   sections=[
    dict(t="12:11–15:24", title="소리시 신문 — 저널이 악보가 될 때", summary="<p>친구와 편집한 작은 <b>신문</b>은 <b>소리시(sound poetry)</b>를 인쇄물로 어떻게 번역·전달할 수 있는지를 다뤘습니다. 저널이 악보가 될 수 있는지, 인쇄물이 과거를 기록하면서 동시에 <b>미래를 위한 그래픽 악보</b>가 될 수 있는지를 물었다고 했습니다. 소리·타이포그래피·구체시로 작업한 시인 <b>릴리 그린햄</b>의 글을 재수록해 가운데 펼침면에 두고 그 주변에 자료들을 별자리처럼 배치했으며, 신문 지면이면서 포스터처럼 쓰이는 형식도 있다고 했습니다. 영어가 너무 빠르거나 어려우면 말해 달라고 관객에게 묻기도 했습니다. 이어 ‘비를 사운드트랙 삼아’ 등 짧은 소리 퍼포먼스가 이어졌습니다.</p>",
     quotes=[("12:18","edit with a friend which is concerned with the question of sound poetry and how sound poetry can be"),("12:41","documenting something that happened in the past but perhaps can also"),("12:48","be a graphic notation for the future and please let me know if I'm going too"),("13:08","reprint of an article by the poet Lily greenham and")], frames=[("12:30","신문 지면"),("13:40","포스터 형식 지면"),("14:20","소리 퍼포먼스")],
     extra='<p class="note">함께 편집한 친구와 신문 제목은 영상에서 나오지 않습니다 <span class="badge x">미확인</span></p>'),
    dict(t="15:24–17:56", title="『Women in Concrete Poetry 1959–79』", summary="<p>2020년 친구와 공동 편집한 구체시 선집을 소개했습니다. 20세기 구체시의 주요 선집에서 마땅한 주목을 받지 못한 <b>50명 넘는 여성 작가</b>의 작업을 <b>1950년대 후반부터 70년대 후반</b>까지 모았다고 했습니다. 이어 책의 갈래로 보이는 말들을 낭독했습니다 — 공간 속 언어, 낱말·의미·변화의 단위, 글자꼴과 시간, 기계적 형태와 손글씨·콜라주, <b>움직임을 위한 악보로서의 타이포그래피</b>, 시로서의 기술·과학 언어, <b>음악이자 체조로서의 타자 연습</b>, 반복, 발레와 일상, 문학 기계, 숫자와 글자의 키네틱 댄스, 구두점의 악보 등입니다.</p>",
     quotes=[("15:24","so concrete poetry is something that I've been quite interested for a while and in 2020 with a friend we co-edited"),("15:31","an anthology of concrete poetry called women in concrete poetry it gathered over 50"),("16:36","typography as score for movement Technical and scientific language"),("16:46","as poetry typewriting exercises as music")], frames=[("15:00","퍼포먼스(직접 확인)"),("16:00","손에 든 책(직접 확인)"),("16:40","갈래 낭독")],
     extra='<p class="note">공동 편집자는 모니카 데 라 토레, 출판사는 Primary Information, 384쪽입니다 <span class="badge f">확인됨</span>(설명란·artbook.com). 같은 사이트의 <a href="../2024-10-30-kim-hyunmi-concrete-poetry/">김현미 구체시 연찬 페이지</a>도 함께 보면 좋습니다</p>'),
   ]),
  dict(short="인형극·몸", h="이야기와 몸 — 비블리오마니아, 공간이라는 페이지", lead="17:56–27:16 · 편집 인형극 → 리옹·리스본 학생 워크숍 → 마젠타 포스터 → 피아데이루의 즉흥", sum="출판물은 이야기를 한다. 책을 인형처럼 다루는 공연과, <b>공간을 페이지 삼아 몸으로</b> 내용을 엮는 워크숍을 보였습니다.",
   sections=[
    dict(t="17:56–21:19", title="비블리오마니아 — 책 수집광들의 편집 인형극", summary="<p>프랑스의 친구 <b>올리비에 르브룅</b>과 시작한 <b>Bibliomania</b>는 ‘편집 인형극’입니다. 초대받은 곳에 주로 자기 소장품인 출판물들을 가져가, 책 수집의 광기에 사로잡힌 사람들, <b>사물의 현기증</b>에 홀려 책과 그 이야기, 물질성을 사랑한 사람들의 이야기를 들려줍니다. 2021년 팬데믹 때 독일 라이프치히의 초대를 받아 집에서 작은 배경과 사물로 촬영해 온라인으로 송출했고, 화면에는 커튼 배경, 사물 조작, 조명과 연출, ‘보여 주고 말하기’ 놀이처럼 등장하는 인형들이 담겼다고 했습니다. 앞서 흐른 녹음이 <b>앨빈 루시에의 ‘I am sitting in a room’</b>이며, 송출된 것을 듣는 일이 음악을 구성한다는 생각을 덧붙였습니다.</p>",
     quotes=[("17:56","so Publications tell stories and with a friend Olivia LeBron from France we initiated a project called"),("18:04","bibliomania biblio Mania is a an editorial puppet show so we are invited in different places"),("18:29","books who are possessed by the vertigo of objects who love books and their stories and their"),("20:51","what you're hearing now is the piece by Alvin lucier called I'm sitting in a room that plays with the feedback of the")], frames=[("18:40","라이프치히 공연"),("19:20","인형극 영상"),("20:10","사물 조작")]),
    dict(t="21:19–27:16", title="공간이 페이지가 될 때 — 리옹·리스본 학생들과", summary="<p>스토리텔링과 짝을 이루는 또 다른 관심은 <b>함께 배우기</b>입니다. 유럽을 다니며 워크숍을 하는데, 매 상황이 ‘함께 만드는’ 기회라고 했습니다. 리옹 학생들과 리스본의 디자이너 <b>마르쿠 발레스테로스</b>, 안무가 <b>사라 바스</b>의 학생들(그래픽 디자인·무용 전공)과 함께 <b>공간이 어떻게 페이지가 되고, 내용이 몸으로 어떻게 엮이는지</b> 탐구했습니다. 오후에 사물로 작업을 시작하면 관객이 펼쳐지는 읽기에 합류했고, 포르투갈어·프랑스어·영어가 섞여 <b>서로 이해하지 못하면서 어떻게 이해하는지</b>도 다루는 번역 작업이었다고 했습니다. 리옹에서 찍어 온 <b>마젠타 포스터</b>에 낱말을 쓰고 오려 내 읽고 따라 움직이고 춤출 수 있는 경로를 만들었습니다. 이는 포르투갈 안무가(주앙 피아데이루로 추정)의 즉흥 기법에서 영감을 받았는데, 표면에 놓인 사물을 각자 골라 앞사람이 한 것에 응답하며 함께 구성하고, <b>에고가 집단 구성을 장악하지 않게</b> 하는 것이 핵심이라고 했습니다.</p>",
     quotes=[("21:49","relationship between body and gesture and graphic design was experienced during a work that we've done with the"),("22:12","explored how a space become a page and how content can be articulated with"),("23:33","was also work of translation and um playing with understanding what do we"),("25:53","idea is to respond to what each person has done with something and the idea is to not let your ego take over the collective")], frames=[("22:50","공간을 페이지로"),("24:20","마젠타 포스터"),("25:30","안무가에 관한 책")],
     extra='<p class="note">‘Gerald fiadero/jealous yadero’는 포르투갈 안무가 주앙 피아데이루(João Fiadeiro)로 보입니다 <span class="badge g">추정</span>. ‘Marco balesteros’, ‘Sarah Vaz’ 표기도 자막 기준입니다 <span class="badge g">추정</span>. 27:05 셰익스피어 언급은 맥락을 알 수 없습니다 <span class="badge x">미확인</span></p>'),
   ]),
  dict(short="쓰기·유통", h="디자이닝 라이팅, 움직이는 도서관", lead="27:16–31:55 · 형식 쪽에만 머물던 고민 → 단편 아카이브 → ECAL 연구 프로그램 → 해변의 책", sum="디자이너가 <b>내용에 더 가까이</b> 가려는 시도가 ‘designing writing’이 됐고, 책을 학교·서점 밖 <b>숲·해변·산</b>으로 가져가는 유통 실험으로 이어졌습니다.",
   sections=[
    dict(t="27:16–30:05", title="디자이닝 라이팅 — 진행형(-ing)으로", summary="<p>2016년 쓰기와 디자인의 관계를 탐구하고 싶었다고 했습니다. 디자이너 교육을 받을 때 <b>형식 쪽에만 머물고 내용에 관여하지 않는</b> 데 고민이 있었고, 페이지에 배치하는 텍스트·이미지·소리, 사물이 출판되는 방식에 더 가까이 가고 싶어 과거와 현재의 사물을 모으기 시작했다고 했습니다. 이 수집에서 고른 단편들을 <b>소셜 미디어에 일지처럼</b> 공유했는데, 기존 유통 도구와 전략을 다르게 쓰는 것, 처음부터 새로 만들기보다 <b>기존 채널을 어떻게 여행할지</b> 생각하는 것도 디자이너의 일이라고 했습니다. 이것이 2017년 <b>ECAL 로잔</b>의 연구 프로그램이 되어 출판인·저자·이론가·디자이너를 초대했고, 핵심은 designing·writing의 <b>‘-ing’, 끝나지 않은 진행형</b> — 학회는 시작 전에 시작됐고 끝난 뒤에도 이어진다는 것이었습니다.</p>",
     quotes=[("27:40","trouble just staying on the side of form and not engaging with content I was very interested in how we can get closer and"),("28:35","and tools for circulation and to use in them in a different way it feels like that's also the work of a designer"),("29:35","so what became really interesting is the ing of Designing and writing the present continuous the fact that something is"),("29:44","not finished the conference started before the conference started and it will continue")], frames=[("28:10","단편 아카이브 화면"),("29:20","ECAL 연구 프로그램"),("29:57","발표자들")],
     extra='<p class="note">자막 ‘ikal/ekaline lausanne’은 ECAL(로잔 예술대학)로 보입니다 <span class="badge g">추정</span>. 설명란에도 로잔(ECAL)이 나옵니다 <span class="badge f">확인됨</span></p>'),
    dict(t="30:05–31:55", title="움직이는 도서관 — 물통에 담은 책", summary="<p>로잔 연구의 첫 장이 끝난 뒤 출판인들이 가져온 출판물을 어떻게 계속 유통할지 고민해 <b>움직이는 도서관</b>을 생각했다고 했습니다. 학교·서점·도서관 같은 관습적인 장소 밖, <b>숲·해변·산</b>에서 책을 보여 줄 수 있을지 묻고, 물을 담는 큰 통에 책을 넣어 해변으로 가져가 사람들이 생각지 못한 곳에서 <b>독립 아티스트북</b>을 만나게 했습니다. 이는 ‘걸음 내딛기’를 디자인의 중심 접근으로 삼는 생각의 일부라고 했습니다.</p>",
     quotes=[("30:22","and so I was very much concerned about the moving Library"),("30:50","present books in settings as the forest or the beach or the mountain"),("31:04","for collecting water and I had the books inside and I can bring them to the beach and people would discover a collection"),("31:24","so this is part of the idea of taking steps as a central approach")], frames=[("30:40","움직이는 도서관"),("31:10","물통 속 책")]),
   ]),
  dict(short="주의", h="주의 기울이기 — 오프셋 인쇄와 수평선 지침", lead="31:55–38:30 · 영상 발췌 → 공유 작업실의 오프셋 인쇄기 → ‘제3의 새의 결사’ → 수평선에 주의를 기울이는 프로토콜", sum="연사는 <b>디자인이 우리를 둘러싼 것에 주의를 기울이게 돕는다</b>고 믿는다고 했습니다. 이 믿음을 오프셋 인쇄물과 바닷가 퍼포먼스로 실행했습니다.",
   sections=[
    dict(t="31:55–34:31", title="공유 작업실의 오프셋 인쇄기, 그리고 주의의 친구들", summary="<p>디자이너·편집자 인터뷰 연작 ‘편집자란 무엇인가’를 만들고 있는 한 편집자가 연사의 실천에 관해 찍은 영화의 일부를 보여 줬습니다(올해 공개 예정이라고 함). 중요한 두 가지로 <b>민감한 물질성을 가진 사물을 만드는 인쇄</b>를 들었고, 파리에 <b>오프셋 인쇄기</b>가 있는 작업실을 함께 쓰며 이를 <b>함께 배우는 도구</b>이자 우연한 인쇄 실험의 도구로 쓴다고 했습니다. 3년 전 만난 국제 집단 <b>‘제3의 새의 결사(The Order of the Third Bird)’</b>는 공간이나 사물에 주의를 기울이는 집단이라며, 상자 하나에도 여러 방식으로 주의를 기울일 수 있고 <b>“디자인은 우리를 둘러싼 것에 주의를 기울이도록 돕는다고 정말로 믿는다”</b>고 했습니다. 이들과 ‘주의의 친구들’은 주의를 더 잘 모으는 수행적·연극적 전략을 개발한다고 했습니다.</p>",
     quotes=[("33:03","important are printing as a way to create objects that are sensitive that have a particular materiality to them"),("33:22","used as a tool for learning together and for producing accidental experiments in printing"),("33:59","there's different ways in which one can pay attention to this box and design I believe helps us to pay"),("34:08","attention to the things that surround us I truly do believe that and so this group called")], frames=[("32:30","영상 발췌"),("33:20","오프셋 인쇄기"),("34:30","상자를 들고(직접 확인)")],
     extra='<p class="note">영화를 만든 편집자(자막 ‘Emery Norton’)와 작업실 이름(설명란의 Doc &amp; PCa와 같은 곳인지)은 확인하지 못했습니다 <span class="badge x">미확인</span></p>'),
    dict(t="34:31–38:30", title="수평선에 주의를 기울이는 프로토콜", summary="<p>그 집단과 함께 <b>바다와 수평선에 주의를 기울이는 방법</b>에 대한 지침을 썼습니다. 손에 든 것은 그 지침을 새긴 <b>오프셋 금속판</b>이고, 전날 PaTI의 ‘듣는 이들’과 파주 근처 인쇄소들을 방문해 오프셋 인쇄기를 봤다고 했습니다. 바닷가에서 <b>40명</b>이 한 줄로 서서 수평선과 그 주변을 바라보고, 한 점에 주의를 모으고, 거리를 두고, 각도를 바꿔 보다가, 마지막엔 <b>눈높이까지 물이 차오를 때까지 바다로 걸어 들어가</b> 수평선을 ‘실현’했습니다. 다섯 문단의 지침을 오프셋으로 찍어 찢어 해변의 사람들에게 나눴고, 물과 용제를 섞으며 <b>인쇄의 우연</b>과 놀다 보니 파란색 농도가 장마다 달랐다고 했습니다. 여러 장을 찍어도 <b>한 장 한 장이 다르다</b> — 거기 들인 삶·공간·시간·에너지가 다르기 때문이라고 했고, 숲과 강 사이로 책을 나르며 배우는 일로 이어진다고 했습니다.</p>",
     quotes=[("34:31","so together with this group we um wrote an instruction on how to pay attention to the ocean to"),("35:28","by the seaside Gathering Together in the line standing"),("35:51","and then finally realizing the Horizon by walking in the ocean"),("38:06","single copy every single print is different because the life and the space and the time and the energy that you")], frames=[("34:50","파란 오프셋 인쇄물(직접 확인)"),("35:30","인쇄물을 비추며(직접 확인)"),("35:50","퍼포먼스(직접 확인)")],
     extra='<p class="note">자막 ‘algero’, ‘elme’는 장소·사람 이름으로 보이나 확인하지 못했습니다 <span class="badge x">미확인</span></p>'),
   ]),
  dict(short="악보·마무리", h="통제하지 않는 악보, 그리고 다시 발걸음으로", lead="38:30–51:16 · 상상의 책과 라디오 → 잭슨 맥 로의 가타 → RSVP 사이클 → 주의에 관한 12개 테제 → 인쇄기 연주회 → 초대", sum="좋은 악보는 해석자를 <b>통제하지 않고 에너지를 준다</b> — 해석자도 작곡 체계 안에서 행위 주체가 된다는 것이 이 강연의 또 다른 축입니다.",
   sections=[
    dict(t="38:30–42:12", title="상상의 책, 소리로 펼치는 출판", summary="<p>같은 오프셋 인쇄기로 만든 것들을 보였습니다. 암스테르담의 친구와 떨어져 작업하며 <b>상상의 책</b>을 발명하는 지침과 그 책에 생명을 주는 드로잉·도표를 모았고, 색의 <b>그라데이션</b>으로 인쇄했습니다(가지, 웅덩이, 돌, 이끼, 버섯 같은 형태가 낭독됨). 또 다른 친구와는 출판물을 <b>소리로 펼쳐 보이는</b> 라디오 쇼를 진행했다고 했습니다. ‘보고 읽기 위한 도구’, 디자인된 사물뿐 아니라 유사·비·바깥·횡단 디자인된 사물과 <b>인쇄물의 단편</b>에서 흥미를 찾는다는 말이 이어졌습니다.</p>",
     quotes=[("38:53","imagining inventing imaginary books and drawings diagrams that give life to this book"),("39:27","and as you can see we worked with the gradients of being able to print"),("40:18","and this show was concerned with focusing on the publication that we"),("41:52","finding interest in objects that are designed cage change and objects that are")], frames=[("39:00","상상의 책"),("39:40","그라데이션 인쇄"),("40:20","라디오 쇼")],
     extra='<p class="note">협업자 이름(자막 ‘Juliet lepino’, ‘Valentina trainova’)과 라디오 쇼 제목은 확인하지 못했습니다 <span class="badge x">미확인</span></p>'),
    dict(t="42:12–45:30", title="잭슨 맥 로의 가타, 할프린의 RSVP 사이클", summary="<p>오늘 아침 워크숍의 ‘길과 언어 찾기’ 경험과 연결된 예로, 뉴욕의 시인·퍼포머 <b>잭슨 맥 로</b>의 지침 작품 <b>‘가타(gathas)’</b>를 보였습니다. 수행자가 스스로 선택해 다른 낱말·소리를 읽고 활성화하는 작품으로, 음악·무용의 해석자가 안무가·작곡가 아래 있지 않고 <b>함께 일하며 작곡 체계 안에서 행위 주체성</b>을 가진다는 점, <b>악보를 통제가 아니라 에너지를 주는 방법</b>으로 쓰는 것이 매우 중요하다고 했습니다. 이어 로런스 할프린의 『RSVP 사이클: 인간 환경의 창작 과정』을 소개하며, 예술·디자인·건축·무용에서 해석자의 수행을 통제하지 않고 창의성의 순간에 에너지를 주어 <b>사람들이 창작에서 해방되도록</b> 돕는 악보 체계를 이야기한다고 했습니다. 이 책에도 맥 로의 예가 실려 있다고 했습니다.</p>",
     quotes=[("42:32","the workshop then also the experience of this morning finding paths and language this is a work by Jackson McLeod"),("43:15","under the choreographer or the composer the person who interprets works together with and has the possibility of agency"),("43:32","scores as a method to energize and not control this is really very important"),("44:06","the RSVP Cycles creative processes in the human environment")], frames=[("42:40","가타"),("44:00","RSVP 사이클 책"),("44:50","책 속 맥 로")],
     extra='<p class="note">‘Jackson McLeod’는 잭슨 맥 로(Jackson Mac Low)로 보입니다 <span class="badge g">추정</span>. 자막에는 책을 로런스 할프린이 ‘애나 할프린, 짐 번스와 함께’ 썼다고 들리나, 공저 관계는 확인하지 않았습니다 <span class="badge x">미확인</span></p>'),
    dict(t="45:56–51:16", title="주의에 관한 12개 테제, 인쇄기 연주회, 그리고 초대", summary="<p>‘제3의 새의 결사’, 주의의 친구들과 함께 쓴 <b>주의에 관한 12개 테제</b>를 오프셋으로 찍은 ‘인쇄된 선언문’을 보이며 인쇄의 변이를 보여 줬습니다. 겹쳐 쓰기(<b>팔림프세스트</b>) — “글 아래 많은 글이, 읽기 아래 많은 읽기가 있고, 아무것도 지워지지 않는다” — 를 낭독하고, 바람 소리를 듣는 것만으로 태어난 보람이 있다는 시를 읽었습니다. 작업실은 기술을 이해하고 시를 읽고 산업적 인쇄 공정에 가까이 다가가게 초대하는 공간이며, 한 작곡가가 와서 <b>오프셋 인쇄기를 조율해 그 소리를 증폭</b>하고 관객이 인쇄기의 연주를 듣는 실험 음악 공연도 열었다고 했습니다. 끝으로 다시 ‘발걸음’으로 돌아와 공간을 돌며, 다음 날 오후 4시 산을 걷고 파주출판도시를 촉각으로 경험한 ‘듣는 이들’과 함께하는 <b>듣기 세션</b>에 초대했습니다.</p>",
     quotes=[("46:04","the order of the third bird and the exercise on on attention so we wrote 12"),("46:50","there are many writings beneath a writing explore the notion of palimpsest so the overlaying of writing there are"),("48:51","studio to create concerts of experimental music composition such as"),("50:09","and we are back on the footsteps circling the space")], frames=[("46:10","12개 테제 인쇄물"),("48:20","작업실의 인쇄기"),("50:30","다음 날 초대")],
     extra='<p class="note">바람 시(47:08–47:24)의 저자는 영상에서 밝히지 않았습니다 <span class="badge x">미확인</span>. 인쇄기를 조율한 작곡가(자막 ‘sahabah’)는 확인하지 못했습니다 <span class="badge x">미확인</span></p>'),
   ]),
 ],
 gaps="""
<li><span class="badge x">미확인</span> 0:00–0:19, 1:49–2:03, 3:42–4:51, 5:21–6:23, 13:41–15:24, 19:13–19:56, 22:31–22:47, 26:07–26:37, 41:00–41:39, 45:30–45:56, 48:21–48:45, 49:39–50:09 등 음악·박수·퍼포먼스 구간은 말이 없거나 자막이 뜻을 이루지 않습니다</li>
<li><span class="badge x">미확인</span> 자막에 “foreign”으로만 찍힌 구간(2:29, 3:42, 4:51, 6:13, 29:27, 45:56)의 한국어 발화·통역 내용</li>
<li><span class="badge x">미확인</span> 협업자·장소 이름 다수 — 자동 자막이 인명을 정확히 받지 못했습니다</li>
<li><span class="badge x">미확인</span> 슬라이드·영상 화면 대부분 — 네 구간만 직접 봤고 나머지 캡션은 발언 기준입니다</li>""",
 sources="""
<li>영상: <a href="https://www.youtube.com/watch?v=JG7Ii9tdDwU" target="_blank">PaTV — PaTI 연찬⎪알렉스 발지우⎪그래픽 듣기에 대하여</a> (2023.8.29, 51분, 영어 자동 자막)</li>
<li>연사 소개·일시·워크숍 맥락: 같은 영상의 설명란(국문·영문)</li>
<li>『Women in Concrete Poetry 1959–1979』 편집자·출판사·연도·쪽수: <a href="https://artbook.com/9781734489729.html" target="_blank">Artbook | D.A.P.</a></li>
<li>선집이 50명의 작가를 다룬다는 서평: <a href="https://hyperallergic.com/587077/women-concrete-poets-anthology-primary-information/" target="_blank">Hyperallergic</a></li>""",
)
OUT=os.path.join(ROOT,"sessions",SLUG)
os.makedirs(OUT,exist_ok=True)
open(OUT+"/index.html","w",encoding="utf-8").write(yt.page(v))
d=json.load(open(os.path.join(TOOLS,"done.json"))) if os.path.exists(os.path.join(TOOLS,"done.json")) else {}
d[v["id"]]=SLUG; json.dump(d,open(os.path.join(TOOLS,"done.json"),"w"),ensure_ascii=False)
print("ok",OUT)
