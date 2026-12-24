#!/usr/bin/env python3
"""Fail if any HTML <head> holds visible stray text outside tags (e.g. a broken attribute tail)."""
import glob,re,sys
def stray(s):
    m=re.search(r'<head[^>]*>(.*?)</head>',s,re.S|re.I)
    if not m: return ''
    h=m.group(1)
    h=re.sub(r'<(script|style|noscript|title)\b.*?</\1>','',h,flags=re.S|re.I)
    h=re.sub(r'<!--.*?-->','',h,flags=re.S)
    h=re.sub(r'<[^>]*>','',h,flags=re.S)
    return h.strip()
if __name__=='__main__':
    bad=[]
    for p in glob.glob('**/*.html',recursive=True):
        if p.startswith(('node_modules','.git')): continue
        t=stray(open(p,encoding='utf-8',errors='replace').read())
        if t: bad.append((p,t[:80]))
    for p in glob.glob('*morning-briefing*.html'):
        h=re.search(r'<head[^>]*>(.*?)</head>',open(p,encoding='utf-8',errors='replace').read(),re.S|re.I)
        if h and not any(re.search(r'name="description"',m) and re.search(r'content="[^"]+"',m) for m in re.findall(r'<meta[^>]*>',h.group(1))): bad.append((p,'missing meta description'))
    seen={}
    for p in sorted(glob.glob('*morning-briefing*.html')):
        mm=re.match(r'(\d{4})-(\d\d)-(\d\d)-morning-briefing-(\w+)\.html',p)
        if not mm: continue
        d=(int(mm.group(2)),int(mm.group(3))); lang=mm.group(4)
        h=re.search(r'<head[^>]*>(.*?)</head>',open(p,encoding='utf-8',errors='replace').read(),re.S|re.I)
        if not h: continue
        metas=re.findall(r'<meta[^>]*>',h.group(1))
        descs=[]
        for m in metas:
            if re.search(r'name="description"|property="og:description"|name="twitter:description"',m):
                c=re.search(r'content="([^"]*)"',m)
                if c: descs.append(c.group(1))
        if len(set(descs))>1 and False: pass
        for c in set(descs):
            k=(lang,c)
            if k in seen and seen[k]!=d: bad.append((p,'description copied from another date page %s'%('%d-%02d'%seen[k])))
            seen[k]=d
        t=re.search(r'<title>(.*?)</title>',h.group(1),re.S)
        if t:
            T=re.sub(r'\s+(?=[月日])|(?<=月)\s+','',t.group(1)); mo,da=d
            ok=any(x in T for x in ('%d월 %d일'%(mo,da),'%d月%d日'%(mo,da),'December %d'%da,'%d de diciembre'%da,'Dec %d'%da)) or da==0
            if not ok and not any(x in T for x in ('월','月','December','diciembre')): ok=True
            if not ok: bad.append((p,'title date does not match filename date'))
    for p in sorted(glob.glob('**/*.html',recursive=True)):
        if not re.match(r'(journal-monday/)?2026-',p) or p.startswith('reports/'): continue
        h=re.search(r'<head[^>]*>(.*?)</head>',open(p,encoding='utf-8',errors='replace').read(),re.S|re.I)
        if not h: continue
        import html as _h
        tt=re.search(r'<title>(.*?)</title>',h.group(1),re.S)
        if not tt: continue
        base=lambda x:re.split(r'\s+\|\s+',_h.unescape(x))[0].strip()
        T=base(tt.group(1)); md={}
        for m in re.findall(r'<meta[^>]*>',h.group(1)):
            k=re.search(r'(?:name|property)="([^"]*)"',m); c=re.search(r'content="([^"]*)"',m)
            if k and c: md[k.group(1)]=_h.unescape(c.group(1))
        for k in ('og:title','twitter:title'):
            if k in md and base(md[k])!=T: bad.append((p,k+' differs from <title>'))
        d=md.get('description')
        for k in ('og:description','twitter:description'):
            if d and k in md and md[k]!=d: bad.append((p,k+' differs from meta description'))
    import collections as _c
    for p in sorted(glob.glob('**/*.html',recursive=True)):
        if not re.match(r'(journal-monday/)?2026-',p) or p.startswith('reports/'): continue
        h=re.search(r'<head[^>]*>(.*?)</head>',open(p,encoding='utf-8',errors='replace').read(),re.S|re.I)
        if not h: continue
        ks=[re.search(r'(?:name|property)="([^"]*)"',m).group(1) for m in re.findall(r'<meta[^>]*>',h.group(1)) if re.search(r'(?:name|property)="([^"]*)"',m)]
        c=_c.Counter(ks)
        for k,v in c.items():
            if v>1 and (k in('og:title','og:description','og:url','og:type','description') or k.startswith('twitter:')): bad.append((p,'duplicate '+k))
        if c['og:title']==0: bad.append((p,'missing og:title'))
        if c['og:description']==0 and c['description']>0: bad.append((p,'missing og:description'))
        nonempty=lambda key:any(re.search(r'(?:name|property)="%s"'%key,m) and re.search(r'content="[^"]+"',m) for m in re.findall(r'<meta[^>]*>',h.group(1)))
        required=('description','og:description')
        if c['twitter:description']: required+=('twitter:description',)
        for key in required:
            if not nonempty(key): bad.append((p,'empty or missing '+key))
    for p,t in bad[:30]: print('STRAY HEAD TEXT',p,repr(t))
    if bad: print('FAIL: %d pages'%len(bad)); sys.exit(1)
    print('PASS: no stray text inside <head>')
