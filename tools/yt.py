# -*- coding: utf-8 -*-
import os
TOOLS=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(TOOLS)
"""YouTube 연찬 학습 페이지 생성기 (데이터 dict -> HTML)."""
import html, re
E = html.escape

def tsec(t):
    p=[int(x) for x in t.split(':')]
    s=0
    for x in p: s=s*60+x
    return s

def ytlink(vid,t,label=None):
    return f'<a class="ts" href="https://www.youtube.com/watch?v={vid}&t={tsec(t)}s" target="_blank" rel="noopener">▶ {label or t}</a>'

def frame(v, t, cap=""):
    """storyboard L3 프레임(320x180) 1장을 CSS 스프라이트로 표시"""
    sb=v["sb"]; k=min(tsec(t)//(sb["ms"]//1000), sb["n"]-1)
    sheet, pos = k//(sb["c"]*sb["r"]), k%(sb["c"]*sb["r"])
    x, y = pos % sb["c"], pos // sb["c"]
    url = sb["base"].replace("$L",str(sb.get("L",3))).replace("$N",f"M{sheet}")+"&sigh="+sb["sig"]
    px = 0 if sb["c"]==1 else x*100/(sb["c"]-1); py = 0 if sb["r"]==1 else y*100/(sb["r"]-1)
    return (f'<a class="fr" href="https://www.youtube.com/watch?v={v["id"]}&t={tsec(t)}s" target="_blank" rel="noopener">'
            f'<span class="sp" style="background-image:url(\'{url}\');background-size:{sb["c"]*100}% {sb["r"]*100}%;background-position:{px}% {py}%"></span>'
            f'<span class="cap">{t}{(" · "+cap) if cap else ""}</span></a>')

def ev(summary, body):
    return f'<details class="ev"><summary>{summary}</summary><div class="evb">{body}</div></details>'

def quotes(v, qs):
    out=[]
    for t, txt in qs:
        out.append(f'<div class="q"><span class="qt">{ytlink(v["id"],t)}</span><span class="qx">{txt}</span></div>')
    return "".join(out)

def section(v, s):
    """s: dict(t, title, summary, quotes=[(t,txt)], frames=[(t,cap)], badge)"""
    fr = "".join(frame(v,t,c) for t,c in s.get("frames",[]))
    body = (f'<div class="frs">{fr}</div>' if fr else "") + \
           (f'<p class="src-label">자막 원문 (자동 생성 자막, 오탈자 그대로)</p>{quotes(v,s["quotes"])}' if s.get("quotes") else "") + \
           (s.get("extra",""))
    return (f'<div class="card"><p class="t">{s["t"]}</p><h4>{s["title"]}</h4>{s["summary"]}'
            + ev(f'근거 · 장면과 자막 ({s["t"]})', body) + '</div>')

def gallery(v):
    sb=v["sb"]; per=sb["c"]*sb["r"]; sheets=(sb["n"]+per-1)//per; secs=sb["ms"]//1000
    items=[]
    for m in range(sheets):
        a=m*per*secs; b=min((m+1)*per*secs, v["len"])
        url=sb["base"].replace("$L",str(sb.get("L",3))).replace("$N",f"M{m}")+"&sigh="+sb["sig"]
        f=lambda s: f"{s//3600}:{s%3600//60:02d}:{s%60:02d}" if s>=3600 else f"{s//60}:{s%60:02d}"
        items.append(f'<a class="g" href="https://www.youtube.com/watch?v={v["id"]}&t={a}s" target="_blank" rel="noopener"><img loading="lazy" src="{url}" alt="{f(a)}–{f(b)} 장면"><span>{f(a)} – {f(b)}</span></a>')
    return "\n".join(items)

CSS = open(__file__.replace("yt.py","style.css"),encoding="utf-8").read()

import json as _json
_ONE=_json.load(open(__file__.replace("yt.py","one.json"),encoding="utf-8"))
_TAKE=_json.load(open(__file__.replace("yt.py","take.json"),encoding="utf-8"))
def one(key, color="var(--t1)"):
    """맨 위 한 줄 요약(tools/one.json) + 바로 해 볼 3가지(tools/take.json). 없으면 빈 문자열."""
    t=_ONE.get(key); out=""
    if t:
        out+=('<p class="one" style="margin:0 0 14px;font-size:17px;line-height:1.6;font-weight:600;color:%s"><span style="display:inline-block;font-size:12px;line-height:18px;font-weight:700;color:#fff;background:#f4319c;border-radius:6px;padding:2px 8px;margin-right:8px;vertical-align:2px">한 줄 요약</span>%s</p>' % (color, E(t)))
    k=_TAKE.get(key)
    if k:
        lis="".join('<li style="margin:4px 0">%s</li>' % E(x) for x in k)
        out+=('<div class="take" style="margin:0 0 16px;padding:14px 18px;background:#feeaf4;border-radius:12px">'
              '<p style="margin:0 0 6px;font-size:13px;line-height:20px;font-weight:700;color:#d6157f">그래픽 디자이너로서 바로 해 볼 3가지</p>'
              '<ol style="margin:0;padding-left:20px;font-size:15px;line-height:1.55;color:#191f28">%s</ol>'
              '<p style="margin:8px 0 0;font-size:12px;line-height:18px;color:#6b7684">강연 내용을 바탕으로 정리한 제안입니다. 연사가 직접 권한 말은 아래 본문과 근거에서 확인하세요.</p></div>' % lis)
    return out

UX_JS = """<script>(function(){var d=document,nav=d.querySelector('nav.toc .wrap');
var b=d.createElement('button');b.className='totop';b.type='button';b.setAttribute('aria-label','맨 위로');b.title='맨 위로';b.textContent='↑';b.hidden=true;d.body.appendChild(b);
b.onclick=function(){window.scrollTo({top:0,behavior:'smooth'})};
window.addEventListener('scroll',function(){b.hidden=window.scrollY<600},{passive:true});
var ev=d.querySelectorAll('details.ev'),lim=d.getElementById('limit');
if(ev.length&&lim){var x=d.createElement('button'),op=false;x.className='exall';x.type='button';x.textContent='근거 모두 펼치기';
x.onclick=function(){op=!op;ev.forEach(function(e){e.open=op});x.textContent=op?'근거 모두 접기':'근거 모두 펼치기'};lim.appendChild(x)}
if(nav&&'IntersectionObserver' in window){var L={},cur;nav.querySelectorAll('a[href^="#"]').forEach(function(a){L[a.getAttribute('href').slice(1)]=a});
var io=new IntersectionObserver(function(es){es.forEach(function(e){if(!e.isIntersecting)return;var a=L[e.target.id];if(!a||a===cur)return;
if(cur)cur.classList.remove('on');a.classList.add('on');cur=a;nav.scrollTo({left:a.offsetLeft-nav.clientWidth/2+a.clientWidth/2,behavior:'smooth'})})},{rootMargin:'-15% 0px -75% 0px'});
Object.keys(L).forEach(function(id){var t=d.getElementById(id);if(t)io.observe(t)})}
})();</script>"""
HOME = '<a class="home" href="../../" aria-label="솔 디자인 스터디 목록으로">← 목록</a>'

def _title_of(slug, fallback):
    try:
        h=open(os.path.join(ROOT,"sessions",slug,"index.html"),encoding="utf-8").read(3000)
        m=re.search(r"<title>(.*?) \| 솔 디자인 스터디</title>",h)
        return html.unescape(m.group(1)) if m else fallback
    except OSError:
        return fallback

def pn(vid):
    """맨 아래 이전·다음 영상과 목록 링크. 순서는 videos.tsv(최신 먼저)."""
    rows=[l.rstrip("\n").split("\t") for l in open(os.path.join(TOOLS,"videos.tsv"),encoding="utf-8") if l.strip()]
    done=_json.load(open(os.path.join(TOOLS,"done.json"),encoding="utf-8")) if os.path.exists(os.path.join(TOOLS,"done.json")) else {}
    seq=[r for r in rows if r[0] in done or r[0]==vid]; ids=[r[0] for r in seq]
    out=""
    if vid in ids:
        i=ids.index(vid)
        def a(j,cls,label):
            r=seq[j]; slug=done.get(r[0])
            if not slug: return "<span></span>"
            return '<a class="%s" href="../%s/"><small>%s · %s</small>%s</a>' % (cls,slug,label,r[1],E(_title_of(slug,r[3])))
        out+= a(i-1,"pv","← 더 최근 영상") if i>0 else "<span></span>"
        out+= a(i+1,"nx","더 오래된 영상 →") if i+1<len(seq) else "<span></span>"
    return '<nav class="pn" aria-label="다른 영상">%s<a class="hm" href="../../">솔 디자인 스터디 목록으로</a></nav>' % out

def page(v):
    secs = "\n".join(
        f'<section id="p{i}"><h2><span class="n">{i+3}</span>{p["h"]}</h2><p class="lead">{p["lead"]}</p>'
        + (f'<div class="key" style="margin-bottom:16px"><b>요약</b> · {p["sum"]}</div>' if p.get("sum") else "")
        + "\n".join(section(v,s) for s in p["sections"]) + '</section>'
        for i,p in enumerate(v["parts"]))
    toc = "".join(f'<a href="#p{i}">{i+3} {E(p["short"])}</a>' for i,p in enumerate(v["parts"]))
    return f"""<!DOCTYPE html>
<html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(v['title'])} | 솔 디자인 스터디</title>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/static/pretendard.min.css">
<style>{CSS}</style></head><body>
<header class="hero"><div class="wrap">
<p class="kicker"><a href="../../">솔 디자인 스터디</a> · {v['date']} · PaTV 라이브 · {v['len']//60}분</p>
<h1>{v['h1']}</h1>
{one(v['id'])}
<p class="meta">{v['meta']} · <a style="color:#c9cdd8" href="https://www.youtube.com/watch?v={v['id']}" target="_blank">유튜브 원본 보기</a></p>
</div></header>
<nav class="toc"><div class="wrap">{HOME}<a href="#limit">⚠ 자료 범위</a><a href="#speaker">1 연사</a><a href="#tldr">2 한눈에</a>{toc}<a href="#gallery">장면 전체</a><a href="#gaps">확인 못한 것</a><a href="#sources">출처</a></div></nav>
<main class="wrap">
<div class="alert" id="limit"><h3>이 페이지가 담은 것과 담지 못한 것</h3><ul>{v['limits']}</ul>
<p style="margin:10px 0 0;font-size:13px;color:#5b616e">표시: <span class="badge f">확인됨</span>영상·자막·공개 자료에서 직접 확인 · <span class="badge g">추정</span>간접 근거로 짐작 · <span class="badge x">미확인</span>확인하지 못함. 각 요약 아래 <b>▸ 근거</b>를 누르면 그 장면과 자막 원문이 열리고, ▶ 시각을 누르면 유튜브 해당 지점이 열립니다.</p></div>
<section id="speaker"><h2><span class="n">1</span>연사</h2>{v['speaker']}</section>
<section id="tldr"><h2><span class="n">2</span>한눈에 보기</h2>{v['tldr']}</section>
{secs}
<section id="gallery"><h2>장면 전체 모아보기 ({v['sb']['ms']//1000}초 간격)</h2>
<p class="lead">유튜브가 만든 미리보기 이미지(한 장면 {'160×90' if v['sb'].get('L',3)==2 else '320×180'})를 시간순으로 모두 모았습니다. 한 장에 {v['sb']['c']*v['sb']['r']}장면({v['sb']['c']*v['sb']['r']*v['sb']['ms']//1000}초)이 들어 있고, 누르면 그 구간이 유튜브에서 열립니다. 해상도가 낮아 작은 글씨는 읽기 어렵습니다.</p>
<div class="gallery sb">{gallery(v)}</div></section>
<section id="gaps"><h2>확인하지 못한 것과 결론이 달라질 조건</h2><div class="card"><ul style="margin:0;padding-left:20px">{v['gaps']}</ul></div></section>
<section id="sources"><h2>출처</h2><ul class="src">{v['sources']}</ul></section>
{pn(v["id"])}
</main><footer><div class="wrap"><a href="../../">← 솔 디자인 스터디 목록</a> · 영상·장면 이미지의 저작권은 PaTI(PaTV)와 연사에게 있습니다. 개인 학습용 정리입니다.</div></footer>
{UX_JS}
</body></html>"""
