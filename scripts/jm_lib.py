import re,html,json
R='/home/sandbox/macro-2330/journal-monday'
E=lambda s:html.escape(s,quote=False)
ORDER=['음모론 검증소','연예계 뒷모습','재벌 가계도·지배구조','정치권 막후','풍자 코너','혼맥·결혼비용','역사·기록']
def head():
    T=open(R+'/2026-12-01-auto-referral-factcheck.html',encoding='utf-8').read()
    return T[:T.index('<body')]
def build(A,date):
    H=head()
    for a in A:
        b=''
        if a['facts']:
            b+='<div aria-label="기사 핵심 수치" class="facts">'+''.join(f'<div><strong>{E(k)}</strong><small>{E(v)}</small></div>' for k,v in a['facts'])+'</div>'
        for h,p in a['blocks']: b+=f'<h2>{E(h)}</h2><p>{E(p)}</p>'
        if a['sources']:
            b+='<h2>출처와 확인 범위</h2><div class="scope">'+E(a['note'])+'</div><ol class="sources">'+''.join(f'<li><a href="{E(u)}" rel="noopener">{E(t)}</a></li>' for t,u in a['sources'])+'</ol>'
        else: b+='<p class="scope">'+E(a['note'])+'</p>'
        d=date.replace('-','.')
        page=H+f'<body class="compact-reading"><header><a href="index.html">저널 먼데이</a><span>{E(a["sec"])}</span></header><main><div class="meta">{d} · {E(a["badge"])} · 한국어</div><h1>{E(a["title"])}</h1><p class="lead">{E(a["lead"])}</p>{b}</main><footer>저널 먼데이 · 확인되지 않은 의혹을 사실로 단정하지 않습니다.</footer></body></html>'
        page=re.sub(r'<title>.*?</title>','<title>'+E(a['title'])+' | 저널 먼데이</title>',page,count=1,flags=re.S)
        open(f"{R}/{a['slug']}.html",'w',encoding='utf-8').write(page)
def wire(A,date,summary):
    bycls=lambda b:'ok' if b.startswith('확인') else 'part'
    i=open(R+'/index.html',encoding='utf-8').read()
    cards=''.join(f'<article class="art" data-edition-date="{date}" style="padding:22px;border-top:3px solid #a98040"><div class="cm"><span class="sec">{E(a["sec"])}</span><span class="dt">{date}</span><span class="badge {bycls(a["badge"])}">{E(a["badge"])}</span></div><h3><a href="{a["slug"]}.html">{E(a["title"])}</a></h3><div class="nr-summary-action"><p>{E(a["lead"][:120])}</p><a href="{a["slug"]}.html">전문 읽기 →</a></div></article>' for a in sorted(A,key=lambda a:ORDER.index(a['sec'])))
    i=i.replace('<div class="grid2" id="arts">','<div class="grid2" id="arts">'+cards,1)
    lead2=f'<section class="lead2" data-edition-date="{date}" id="lead-{date}"><div class="lk">오늘의 기사 · {date.replace("-",".")}</div><h2>섹션별 1건씩, 오늘은 {len(A)}편</h2><p>{E(summary)}</p><a class="btn" href="#arts">오늘의 기사 {len(A)}편 보기 →</a></section>'
    k=i.find('<section class="lead2"'); i=i[:k]+lead2+i[k:]
    rows=''.join(f'<li><a class="" href="{a["slug"]}.html">★ {E(a["title"])}</a></li>' for a in A)
    i=re.sub(r'(<div class="bh">저널 기사 <small>)\d+편 제목(</small></div><ul class="rot">)',lambda m:m.group(1)+'제목'+m.group(2)+rows,i,count=1)
    open(R+'/index.html','w',encoding='utf-8').write(i)
    s=open(R+'/sections.html',encoding='utf-8').read()
    for n,sec in enumerate(ORDER,1):
        for a in [x for x in A if x['sec']==sec][:1]:
            d=f'<details class="art"><summary><div class="cm"><span class="sec">{E(sec)}</span><span class="dt">{date}</span><span class="badge {bycls(a["badge"])}">{E(a["badge"])}</span></div><h3><a href="{a["slug"]}.html">{E(a["title"])}</a></h3><p class="sn">{E(a["lead"][:140])}</p><span class="more"><a href="{a["slug"]}.html">전문 읽기 →</a></span></summary></details>'
            s=re.sub(r'(<section class="jm-archive" id="archive-%d"><h2>[^<]*</h2>)'%n,lambda m:m.group(1)+d,s,count=1)
    open(R+'/sections.html','w',encoding='utf-8').write(s)
