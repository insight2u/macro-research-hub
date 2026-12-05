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
    for p,t in bad[:30]: print('STRAY HEAD TEXT',p,repr(t))
    if bad: print('FAIL: %d pages'%len(bad)); sys.exit(1)
    print('PASS: no stray text inside <head>')
