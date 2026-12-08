import sys,json,os,re; sys.path.insert(0,'scripts')
os.environ['DAILY_DATE']='2026.12.09'
import build_daily as B
BASE='https://insight2u.github.io/macro-research-hub/'
def build(A,section,alt,tplid,tpl='2026-12-05-society-ai-music-royalty-gap-ko.html'):
    tplhtml=open(tpl,encoding='utf-8').read()
    fn=B.page(A,tplhtml)
    hero=BASE+'assets/img/hero-20261209-'+A['slug'].replace("2026-12-09-","")
    s=open(fn,encoding='utf-8').read()
    fig='<figure><img class="hero" src="%s.jpg" alt="%s" width="1600" height="900" loading="eager"><figcaption class="image-credit">자체 제작 3D 렌더(Three.js(MIT 라이선스), 외부 이미지 소스 없음)</figcaption></figure>'%(hero,alt)
    s=s.replace('<aside class="reader-importance">',fig+'<aside class="reader-importance">',1)
    s=re.sub(r'(<meta property="og:image" content=")[^"]*',lambda m:m.group(1)+hero+'-og.jpg',s)
    s=re.sub(r'(<meta name="twitter:image" content=")[^"]*',lambda m:m.group(1)+hero+'-og.jpg',s)
    s=re.sub(r'(og:image:secure_url" content=")[^"]*',lambda m:m.group(1)+hero+'-og.jpg',s)
    open(fn,'w',encoding='utf-8').write(s)
    rid='report-'+A['slug']
    ki=open('assets/data/knowledge-items.js',encoding='utf-8').read()
    if rid not in ki:
        p,o=B.clone_entry(ki,tplid,A); o=B.entry(o,A,fn); o['available_languages']=['ko']
        ki=ki[:p]+json.dumps(o,ensure_ascii=False)+',\n'+ki[p:]
        open('assets/data/knowledge-items.js','w',encoding='utf-8').write(ki)
    rawc=open('assets/data/section-catalog.json',encoding='utf-8').read(); c=json.loads(rawc)
    if not any(r['id']==rid for r in c['rows']):
        t=[r for r in c['rows'] if r['id']==tplid][0]
        o=B.entry(dict(t),A,fn); o['section']=section; o['available_languages']=['ko']
        o['local']={'ko':{'title':A['title'],'summary':A['lead']}}; o['urls']={'ko':fn}
        c['rows'].append(o)
        open('assets/data/section-catalog.json','w',encoding='utf-8').write(json.dumps(c,ensure_ascii=False,indent=None)+('\n' if rawc.endswith('\n') else ''))
    os.system('python3 scripts/fix_head_1208.py '+fn)
    print('built',fn)
    return fn
