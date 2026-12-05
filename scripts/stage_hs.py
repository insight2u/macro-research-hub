import sys,re,importlib.util
sys.path.insert(0,'scripts'); sys.path.insert(0,'/home/sandbox/macro-2330/scripts')
spec=importlib.util.spec_from_file_location('hs','/tmp/hs_content.py'); H=importlib.util.module_from_spec(spec); spec.loader.exec_module(H)
import build_daily as B, jm_lib as L
SLUG=sys.argv[1]; STAGE=len(sys.argv)>2
C=dict(slug=SLUG,tpl='2026-12-04-future-fund-201trillion-local-108',desk='economy',category='경제 체온계',read='9분',title=H.TITLE,lead=H.LEAD,importance=H.IMP,body=H.BODY,sources=H.SRC,note=H.NOTE)
tpl=open(C['tpl']+'-ko.html',encoding='utf-8').read()
fn=B.page(C,tpl); print(fn)
blocks=[]
for k,v in H.BODY:
    if k=='h': cur=[v,[]]; blocks.append(cur)
    elif k=='p': cur[1].append(v)
    elif k=='ul': cur[1].extend('· '+x for x in v)
    elif k=='table':
        for r in v[1:]: cur[1].append(' / '.join(r))
bl=[(h,' '.join(ps)) for h,ps in blocks]
A=[dict(slug=SLUG,sec='검증 노트',badge='다툼·미확인 구분',title=H.TITLE,lead=H.LEAD,facts=[("-48.3%","코스피 종가 기준 낙폭(6/22 → 11/23)"),("103.7","10월 선행지수 순환변동치(9월 104.1)"),("15 / 21","한은 점도표에서 현 금리보다 높은 점")],blocks=bl,sources=H.SRC,note=H.NOTE)]
L.build(A,'2026-12-05')
if STAGE:
    for p in [fn,'journal-monday/'+SLUG+'.html']:
        t=open(p,encoding='utf-8').read()
        t=t.replace('</head>','<meta name="robots" content="noindex,nofollow"></head>',1)
        open(p,'w',encoding='utf-8').write(t)

# PATCHMETA
import re as _re,html as _h
_p='journal-monday/'+SLUG+'.html'
_s=open(_p,encoding='utf-8').read()
_d=_h.escape(H.LEAD,quote=True); _t=_h.escape(H.TITLE,quote=True)
_s=_re.sub(r'(<meta[^>]*name="description"[^>]*content=")[^"]*',lambda m:m.group(1)+_d,_s,count=1)
_s=_re.sub(r'(<meta content=")[^"]*("[^>]*name="description")',lambda m:m.group(1)+_d+m.group(2),_s,count=1)
_s=_re.sub(r'(<meta[^>]*property="og:title"[^>]*content=")[^"]*',lambda m:m.group(1)+_t,_s,count=1)
_s=_re.sub(r'(<meta content=")[^"]*("[^>]*property="og:title")',lambda m:m.group(1)+_t+m.group(2),_s,count=1)
_s=_re.sub(r'(<meta content=")[^"]*("[^>]*property="og:description")',lambda m:m.group(1)+_d+m.group(2),_s,count=1)
_s=_re.sub(r'(<meta[^>]*property="og:description"[^>]*content=")[^"]*',lambda m:m.group(1)+_d,_s,count=1)
_s=_re.sub(r'(<meta[^>]*property="og:url"[^>]*content=")[^"]*',lambda m:m.group(1)+'https://insight2u.github.io/macro-research-hub/journal-monday/'+SLUG+'.html',_s,count=1)
open(_p,'w',encoding='utf-8').write(_s)

_s=open(_p,encoding='utf-8').read()
_s=_re.sub(r'(<meta[^>]*name="twitter:description"[^>]*content=")[^"]*',lambda m:m.group(1)+_d,_s,count=1)
_s=_re.sub(r'(<meta[^>]*name="twitter:title"[^>]*content=")[^"]*',lambda m:m.group(1)+_t,_s,count=1)
open(_p,'w',encoding='utf-8').write(_s)

_p2=SLUG+'-ko.html'
_s=open(_p2,encoding='utf-8').read()
_s=_re.sub(r'(<meta[^>]*name="twitter:description"[^>]*content=")[^"]*',lambda m:m.group(1)+_d,_s,count=1)
_s=_re.sub(r'(<meta[^>]*name="twitter:title"[^>]*content=")[^"]*',lambda m:m.group(1)+_t,_s,count=1)
open(_p2,'w',encoding='utf-8').write(_s)
