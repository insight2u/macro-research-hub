import json,re,sys
items=[]
s=open('assets/data/knowledge-items.js').read(); dec=json.JSONDecoder()
for m in re.finditer(r'\{"id": "(report-2026-12-08-[^"]+)"',s):
    o,_=dec.raw_decode(s[m.start():]); items.append(o)
order=['morning-briefing','finance-kospi-5200','industry-lges','global-nvidia','housing-seoul','consumer-cpi','politics-chief','society-rail','finance-bok','culture-avengers','opinion-two','economy-current','company-treasury','entertainment-year','health-flu','history-1987','superrobot','books-three']
def k(o):
    t=o['id'].split('2026-12-08-')[1]
    for i,x in enumerate(order):
        if t.startswith(x): return i
    return 99
items.sort(key=k)
D={};C={}
for o in items:
    f=o['filename']; href=f if f.endswith('.html') else f+'-ko.html'
    v={"title":o['title'],"summary":o['summary'],"href":href}
    D[o['id']]={"ko":v,"en":v}; C[o['id']]=o['field']
x=open('index.html').read()
a=x.rfind('<script',0,x.index("const D={\"report-2026-12-08")); b=x.find('</script>',a)
sc=x[a:b]; i=sc.find('const D='); j=sc.find(';const labels=')
new=sc[:i]+'const D='+json.dumps(D,ensure_ascii=False)+';const cats='+json.dumps(C,ensure_ascii=False)+sc[j:]
x=x[:a]+new+x[b:]
x=re.sub(r'<span>2026\.12\.08 · \d+편 · 한국어</span>',f'<span>2026.12.08 · {len(D)}편 · 한국어</span>',x)
# briefing card
br=[o for o in items if 'morning-briefing' in o['id']][0]
i=x.find('id="daily-news-briefing"'); a=x.rfind('<section',0,i); b=x.find('</section>',i)+10
card=('<section aria-label="Daily News Briefing" data-issue-date="2026-12-08" data-text-only="true" id="daily-news-briefing" style="margin:18px 0 26px;padding:22px;border:1px solid #b9c8c2;background:#f6f2e9"><div style="font-size:13px;color:#086b70">아침 브리핑 · 2026.12.08</div><h2><a href="2026-12-08-morning-briefing-ko.html">'+br['title']+'</a></h2><p>'+br['summary']+'</p><a href="2026-12-08-morning-briefing-ko.html">전문 읽기 →</a></section>')
x=x[:a]+card+x[b:]
open('index.html','w').write(x); print(len(D))
