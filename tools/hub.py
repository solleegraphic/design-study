# -*- coding: utf-8 -*-
import os
TOOLS=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(TOOLS)
import html, os, json, sys
sys.path.insert(0,TOOLS); import yt
E=html.escape
done=json.load(open(os.path.join(TOOLS,"done.json"))) if os.path.exists(os.path.join(TOOLS,"done.json")) else {}
one=json.load(open(os.path.join(TOOLS,"one.json"),encoding="utf-8"))
rows=[l.rstrip("\n").split("\t") for l in open(os.path.join(TOOLS,"videos.tsv"),encoding="utf-8") if l.strip()]

def item(href, date, title, summary, meta, ext=False, todo=False):
    t = ' target="_blank" rel="noopener"' if ext else ''
    sm = f'<span class="sm">{E(summary)}</span>' if summary else ''
    st = '<span class="st todo">정리 예정</span>' if todo else ''
    return (f'<a class="item" href="{href}"{t}><span class="d">{date}</span>'
            f'<span class="tt">{E(title)}{sm}<span class="mt">{E(meta)}</span></span>{st}</a>')

years={}
for vid,date,mins,title,caps in rows:
    if vid in done:
        slug=done[vid]
        it=item(f"sessions/{slug}/", date, yt._title_of(slug,title), one.get(vid,""), f"{mins}분 · 자동 자막 {caps.replace('*','')}")
    else:
        it=item(f"https://www.youtube.com/watch?v={vid}", date, title, "", f"{mins}분 · 유튜브 원본", ext=True, todo=True)
    years.setdefault(date[:4],[]).append(it)
n=len(done)
chips="".join(f'<a href="#y{y}">{y} <span style="font-weight:500">{len(v)}</span></a>' for y,v in years.items())
lists="".join(f'<h3 class="yr" id="y{y}">{y}년<small>{len(v)}편</small></h3><div class="list">{"".join(v)}</div>' for y,v in years.items())
JS="""<script>(function(){var d=document,q=d.getElementById('q'),items=[].slice.call(d.querySelectorAll('.item')),cnt=d.getElementById('cnt'),none=d.getElementById('none');
var txt=items.map(function(a){return a.textContent.toLowerCase().replace(/\\s+/g,' ')});
function run(){var k=q.value.toLowerCase().trim().split(/\\s+/).filter(Boolean),n=0;
items.forEach(function(a,i){var ok=k.every(function(w){return txt[i].indexOf(w)>=0});a.hidden=!ok;if(ok)n++});
d.querySelectorAll('h3.yr').forEach(function(h){var l=h.nextElementSibling;h.hidden=!l.querySelector('.item:not([hidden])')});
var s=d.getElementById('direct');if(s)s.hidden=!s.querySelector('.item:not([hidden])');
cnt.textContent=k.length?(n+'편 찾음'):('모두 '+items.length+'편');none.hidden=n>0}
q.addEventListener('input',run);run();
var b=d.createElement('button');b.className='totop';b.type='button';b.setAttribute('aria-label','맨 위로');b.title='맨 위로';b.textContent='↑';b.hidden=true;d.body.appendChild(b);
b.onclick=function(){window.scrollTo({top:0,behavior:'smooth'})};
window.addEventListener('scroll',function(){b.hidden=window.scrollY<600},{passive:true});
})();</script>"""
html_=f"""<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>솔 디자인 스터디</title>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/static/pretendard.min.css">
<style>{open(os.path.join(TOOLS,'style.css'),encoding='utf-8').read()}</style></head><body>
<header class="hero"><div class="wrap"><p class="kicker">SOL DESIGN STUDY</p>
<h1>솔 디자인 스터디</h1>
<p class="meta">들은 세션과 볼 영상을 링크 하나로 복습합니다. 요약마다 근거(원본 화면·자막)를 토글로 붙였습니다.</p></div></header>
<main class="wrap">
<div class="find"><label for="q" style="position:absolute;left:-9999px">찾기</label>
<input id="q" type="search" placeholder="연사, 제목, 내용으로 찾기 (예: 타이포잔치, 색, 우리말)" autocomplete="off"></div>
<div class="yrs">{chips}</div><p class="cnt" id="cnt" aria-live="polite"></p>
<p class="none" id="none" hidden>찾는 말이 들어간 자료가 없습니다. 다른 낱말로 찾아보세요.</p>
<section id="direct" style="padding-top:16px"><h2>직접 들은 세션</h2><p class="lead">화면 녹화 파일로 정리한 세션</p><div class="list">
{item("sessions/2026-12-05-override-seong-jina/","2026-12-05","OVERRIDE EP.03 · AI 시대, 실리콘밸리 디자이너의 요즘은 어떤가요? — 성지나 (Meta)",one.get("override",""),"93분 · 파이 커뮤니티 라이브 · 녹화에 음성 없음(슬라이드·Q&A 기반)")}
</div></section>
<section><h2>PaTV 연찬 <span style="color:#8b95a1;font-weight:600;font-size:18px">{n} / {len(rows)} 정리</span></h2><p class="lead">최신 영상부터 차례로 정리했습니다. 모두 유튜브 자동 생성 자막만 있어 고유명사·용어에 오류가 있을 수 있습니다.</p>
{lists}</section>
</main><footer><div class="wrap">개인 학습용 정리 · 영상과 슬라이드의 저작권은 각 연사와 주최 측에 있습니다.</div></footer>
{JS}</body></html>"""
open(os.path.join(ROOT,"index.html"),"w",encoding="utf-8").write(html_)
print("hub ok", n)
