import re,json,sys
rid,fn=sys.argv[1],sys.argv[2]
c=json.load(open('assets/data/section-catalog.json',encoding='utf-8'))
r=[x for x in c['rows'] if x['id']==rid][0]
p='assets/data/edition-cards-20261205.js'
s=open(p,encoding='utf-8').read()
a=s.index('const D=')+8; m=re.search(r'\n\}\n?;',s[a:])
D=json.loads(s[a:a+m.start()+2]); D[rid]={'ko':{'title':r['title'],'summary':r['summary'],'href':fn}}
s=s[:a]+json.dumps(D,ensure_ascii=False,indent=1)+s[a+m.start()+2:]
open(p,'w',encoding='utf-8').write(s)
