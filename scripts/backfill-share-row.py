#!/usr/bin/env python3
"""Insert the SNS share row into hub article pages that predate the share-row standard.
Usage: backfill-share-row.py FILE [FILE...]  (idempotent; skips pages that already have it)
Copy line: the page's own meta description, first sentence (<=160 chars)."""
import re,sys,html,urllib.parse
BASE='https://insight2u.github.io/macro-research-hub/'
done=[];skipped=[]
for f in sys.argv[1:]:
    s=open(f).read()
    if 'sns-copy' in s or 'sharer.php' in s: skipped.append(f);continue
    m=re.search(r'<meta name="description" content="([^"]*)"',s)
    if not m: skipped.append(f+' (no description)');continue
    d=html.unescape(m.group(1))
    k=d.find('. ')
    line=d[:k+1] if 0<k<160 else d[:160]
    esc=line.replace('&','&amp;').replace('"','&quot;').replace('<','&lt;')
    url=BASE+f;enc=urllib.parse.quote(url,safe='')
    block=('<aside class="sns-copy" style="padding:18px;background:#f6f3ed;border-top:2px solid #b48845;margin:20px 0;font-size:14px">'
      '<h2 style="border:0;margin:0;padding:0;font-size:16px">SNS 한 줄 카피</h2>'
      '<p style="margin:6px 0">'+esc+'</p>'
      '<p style="margin:6px 0"><a href="https://www.facebook.com/sharer/sharer.php?u='+enc+'" target="_blank" rel="noopener">페이스북에 공유</a> · '
      '<a href="'+url+'" onclick="if(navigator.clipboard){navigator.clipboard.writeText(this.href);this.textContent=\'복사됨\';return false}">링크 복사</a></p></aside>')
    lm=re.search(r'<p class="lead">.*?</p>',s,re.S) or re.search(r'<section class="reader-importance">.*?</section>',s,re.S) or re.search(r'</figure>',s,re.S) or re.search(r'<p>.*?</p>',s,re.S)
    if not lm: skipped.append(f+' (no anchor)');continue
    s=s[:lm.end()]+block+s[lm.end():]
    open(f,'w').write(s);done.append(f)
print('inserted:',len(done));print('skipped:',len(skipped))
for x in skipped:print('  skip',x)
