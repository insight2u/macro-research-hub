import re,html,json,sys
E=lambda s:html.escape(s,quote=True)
import os
DATE=os.environ.get('DAILY_DATE','2026.12.06')
ISO=DATE.replace('.','-')
def page(a,tpl_html):
    fn=a['slug']+'-ko.html'
    head=tpl_html[:tpl_html.index('<body')]
    head=re.sub(r'<title>.*?</title>',f"<title>{E(a['title'])} | DailyShot</title>",head,count=1,flags=re.S)
    for pat in [r'(<meta name="description" content=")[^"]*',r'(<meta property="og:description" content=")[^"]*',r'(<meta name="twitter:description" content=")[^"]*']:
        head=re.sub(pat,lambda m:m.group(1)+E(a['lead']),head)
    head=re.sub(r'(<meta property="og:title" content=")[^"]*',lambda m:m.group(1)+E(a['title']),head)
    head=re.sub(r'(<meta name="twitter:title" content=")[^"]*',lambda m:m.group(1)+E(a['title']),head)
    head=re.sub(r'(article:published_time" content=")[^"]*',r'\g<1>'+ISO+'T07:00:00+09:00',head)
    if 'article:published_time' not in head:
        head=head.replace('</head>',f'  <meta property="article:published_time" content="{ISO}T07:00:00+09:00">\n</head>',1)
    head=re.sub(r'(<meta property="og:url" content=")[^"]*',lambda m:m.group(1)+'https://insight2u.github.io/macro-research-hub/'+fn,head)
    B=[]
    for kind,val in a['body']:
        if kind=='h':B.append(f'<h2>{E(val)}</h2>')
        elif kind=='p':B.append(f'<p>{E(val)}</p>')
        elif kind=='ul':B.append('<ul>'+''.join(f'<li>{E(i)}</li>' for i in val)+'</ul>')
        elif kind=='table':
            B.append('<table><tr>'+''.join(f'<th>{E(c)}</th>' for c in val[0])+'</tr>'+''.join('<tr>'+''.join(f'<td>{E(c)}</td>' for c in r)+'</tr>' for r in val[1:])+'</table>')
    src='<h2>출처</h2><ol>'+''.join(f'<li><a href="{E(u)}" rel="noopener">{E(t)}</a></li>' for t,u in a['sources'])+f"<li>※ {E(a['note'])}</li></ol>"
    imp=f"<aside class=\"reader-importance\"><h2>이 기사가 중요한 이유</h2><p>{E(a['importance'])}</p></aside>"
    pg=head+f"<body class=\"compact-reading\"><header><b>DAILYSHOT MACRO RESEARCH</b><a href=\"./?lang=ko\">매거진 홈</a></header><main><p class=\"meta\">{DATE} · <a href=\"section.html?desk={a['desk']}&lang=ko\">{E(a['category'])}</a> · DailyShot</p><h1>{E(a['title'])}</h1><p class=\"lead\">{E(a['lead'])}</p>{imp}"+''.join(B)+src+'</main><footer>Macro Research Hub</footer></body></html>'
    open(fn,'w',encoding='utf-8').write(pg); return fn
def clone_entry(text,tpl_id,new):
    k=text.index(f'"id": "{tpl_id}"'); a=text.rfind('{',0,k); d=0;i=a
    while True:
        c=text[i]
        if c=='{':d+=1
        elif c=='}':
            d-=1
            if d==0:break
        i+=1
    o=json.loads(text[a:i+1]); return a,o
def entry(o,a,fn):
    o.update(id='report-'+a['slug'],title=a['title'],subtitle=a['lead'],summary=a['lead'],date=DATE,tag=DATE+' 발행',filename=fn,read_time=a.get('read','5분'),full_markdown='# '+a['title']+'\n\n'+a['lead'],publication_urls={'ko':fn},category=a['category'],field=a['category'])
    return o
def run(arts):
    for a in arts:
        tpl=open(a['tpl']+'-ko.html',encoding='utf-8').read()
        fn=page(a,tpl)
        rid='report-'+a['slug']; tid='report-'+a['tpl']
        ki=open('assets/data/knowledge-items.js',encoding='utf-8').read()
        if rid not in ki:
            p,o=clone_entry(ki,tid,a); o=entry(o,a,fn)
            ki=ki[:p]+json.dumps(o,ensure_ascii=False)+',\n'+ki[p:]
            open('assets/data/knowledge-items.js','w',encoding='utf-8').write(ki)
        raw=open('assets/data/section-catalog.json',encoding='utf-8').read(); c=json.loads(raw)
        if not any(r['id']==rid for r in c['rows']):
            t=[r for r in c['rows'] if r['id']==tid][0]; o=entry(dict(t),a,fn); c['rows'].append(o)
            open('assets/data/section-catalog.json','w',encoding='utf-8').write(json.dumps(c,ensure_ascii=False,indent=None)+('\n' if raw.endswith('\n') else ''))
        print('built',fn)
