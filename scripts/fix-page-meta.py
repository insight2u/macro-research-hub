#!/usr/bin/env python3
"""Align og/twitter title+description with the page <title>/description. JM pages with a copied description take it from <p class="lead">."""
import glob,re,html,sys
sys.path.insert(0,'scripts')
def metas(s):
    h=re.search(r'<head[^>]*>(.*?)</head>',s,re.S|re.I)
    out={}
    for m in re.findall(r'<meta[^>]*>',h.group(1)):
        k=re.search(r'(?:name|property)="([^"]*)"',m); c=re.search(r'content="([^"]*)"',m)
        if k and c: out[k.group(1)]=html.unescape(c.group(1))
    t=re.search(r'<title>(.*?)</title>',h.group(1),re.S); out['_title']=html.unescape(t.group(1)) if t else ''
    return out
def base(t): return re.split(r'\s+\|\s+',t)[0].strip()
def setmeta(s,key,val):
    e=html.escape(val,quote=True)
    pat1=re.compile(r'(<meta[^>]*(?:name|property)="%s"[^>]*content=")[^"]*(")'%re.escape(key))
    pat2=re.compile(r'(<meta content=")[^"]*("[^>]*(?:name|property)="%s")'%re.escape(key))
    s,n=pat1.subn(lambda m:m.group(1)+e+m.group(2),s,count=1)
    if n==0: s,n=pat2.subn(lambda m:m.group(1)+e+m.group(2),s,count=1)
    return s,n
def fix(p,BUD):
    s=open(p,encoding='utf-8').read(); o=s
    m=metas(s); T=base(m['_title']); d=m.get('description')
    if p.startswith('journal-monday/') and d==BUD and 'budget-825' not in p:
        lead=re.search(r'<p class="lead">(.*?)</p>',s,re.S)
        if lead: d=html.unescape(re.sub(r'<[^>]+>','',lead.group(1))).strip(); s,_=setmeta(s,'description',d)
    for k in ('og:title','twitter:title'):
        if k in m and base(m[k])!=T: s,_=setmeta(s,k,T)
    for k in ('og:description','twitter:description'):
        if (k in m and m[k]!=d) or (d and k not in m and p.startswith('journal-monday/') and k=='og:description'):
            if k in m: s,_=setmeta(s,k,d)
            else: s=s.replace('<meta property="og:title"','<meta property="og:description" content="%s"><meta property="og:title"'%html.escape(d,quote=True),1)
    if s!=o: open(p,'w',encoding='utf-8').write(s); return True
if __name__=='__main__':
    BUD=metas(open('journal-monday/2026-12-05-budget-825.html',encoding='utf-8').read())['description']
    for p in sorted(glob.glob('**/*.html',recursive=True)):
        if p.startswith(('reports/','node_modules')) or not re.match(r'(journal-monday/)?2026-',p): continue
        try:
            if fix(p,BUD): print('fixed',p)
        except Exception as ex: print('skip',p,ex)
