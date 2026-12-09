import json,sys
rid='report-'+sys.argv[1]
p='assets/data/section-catalog.json'; raw=open(p,encoding='utf-8').read(); c=json.loads(raw)
c['rows']=[r for r in c['rows'] if r['id']!=rid]
open(p,'w',encoding='utf-8').write(json.dumps(c,ensure_ascii=False,indent=None)+('\n' if raw.endswith('\n') else ''))
p='assets/data/knowledge-items.js'; t=open(p,encoding='utf-8').read()
key='"id": "%s"'%rid; n=0
while key in t:
    k=t.index(key); a=t.rfind('{',0,k); d=0; i=a; ins=False; esc=False
    while True:
        ch=t[i]
        if ins:
            if esc: esc=False
            elif ch=='\\': esc=True
            elif ch=='"': ins=False
        else:
            if ch=='"': ins=True
            elif ch=='{': d+=1
            elif ch=='}':
                d-=1
                if d==0: break
        i+=1
    e=i+1
    if t[e:e+1]==',': e+=1
    if t[e:e+1]=='\n': e+=1
    t=t[:a]+t[e:]; n+=1
open(p,'w',encoding='utf-8').write(t); print(n,'removed')
