# -*- coding: utf-8 -*-
import os
TOOLS=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(TOOLS)
import html, os, json
E=html.escape
done=json.load(open(os.path.join(TOOLS,"done.json"))) if os.path.exists(os.path.join(TOOLS,"done.json")) else {}
rows=[l.rstrip("\n").split("\t") for l in open(os.path.join(TOOLS,"videos.tsv"),encoding="utf-8") if l.strip()]
items=[]
for vid,date,mins,title,caps in rows:
    if vid in done:
        items.append(f'<a class="item" href="sessions/{done[vid]}/"><span class="d">{date}</span><span class="tt">{E(title)}<br><span style="font-size:13px;color:#8b95a1;font-weight:500">{mins}분 · 자동 자막 {E(caps.replace("*",""))}</span></span><span class="st done">정리 완료</span></a>')
    else:
        items.append(f'<a class="item" href="https://www.youtube.com/watch?v={vid}" target="_blank" rel="noopener"><span class="d">{date}</span><span class="tt">{E(title)}<br><span style="font-size:13px;color:#8b95a1;font-weight:500">{mins}분 · 유튜브 원본</span></span><span class="st todo">정리 예정</span></a>')
n=len(done)
html_=f"""<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>솔 디자인 스터디</title>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/static/pretendard.min.css">
<style>{open(os.path.join(TOOLS,'style.css'),encoding='utf-8').read()}</style></head><body>
<header class="hero"><div class="wrap"><p class="kicker">SOL DESIGN STUDY</p>
<h1>솔 디자인 스터디</h1>
<p class="meta">들은 세션과 볼 영상을 링크 하나로 복습합니다. 요약마다 근거(원본 화면·자막)를 토글로 붙였습니다.</p></div></header>
<main class="wrap">
<section><h2>직접 들은 세션</h2><p class="lead">화면 녹화 파일로 정리한 세션</p><div class="list">
<a class="item" href="sessions/2026-12-05-override-seong-jina/"><span class="d">2026-12-05</span><span class="tt">OVERRIDE EP.03 · AI 시대, 실리콘밸리 디자이너의 요즘은 어떤가요? — 성지나 (Meta)<br><span style="font-size:13px;color:#8b95a1;font-weight:500">93분 · 파이 커뮤니티 라이브 · 녹화에 음성 없음(슬라이드·Q&amp;A 기반)</span></span><span class="st done">정리 완료</span></a>
</div></section>
<section><h2>PaTV 연찬 <span style="color:#8b95a1;font-weight:600;font-size:18px">{n} / {len(rows)} 정리</span></h2><p class="lead">최신 영상부터 차례로 정리합니다. 모두 유튜브 자동 생성 자막만 있어 고유명사·용어에 오류가 있을 수 있습니다.</p>
<div class="list">{''.join(items)}</div></section>
</main><footer><div class="wrap">개인 학습용 정리 · 영상과 슬라이드의 저작권은 각 연사와 주최 측에 있습니다.</div></footer></body></html>"""
open(os.path.join(ROOT,"index.html"),"w",encoding="utf-8").write(html_)
print("hub ok", n)
