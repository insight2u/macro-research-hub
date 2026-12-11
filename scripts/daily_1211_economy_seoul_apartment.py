import sys, json, re; sys.path.insert(0,'scripts')
from mk1211 import *

MD='/downloads/서울-아파트-주택시장-초고-e80857b0.md'
raw=open(MD,encoding='utf-8').read()
blocks=[b.strip() for b in raw.split('\n\n') if b.strip()]
title=blocks[0].lstrip('# ').strip()
lead=blocks[1].strip('*').strip()
body=[]; src_lines=[]; in_src=False
for b in blocks[2:]:
    if b.startswith('### 자료'):
        in_src=True; continue
    if in_src:
        src_lines.extend(l for l in b.splitlines() if l.strip().startswith('- '))
        continue
    if b.startswith('## '):
        body.append(('h',b[3:].strip()))
    else:
        t=b.replace('\n',' ').replace('**','')
        body.append(('p',t))
sources=[]
for line in src_lines:
    line=line.strip().lstrip('- ').strip()
    for m in re.finditer(r'\[([^\]]+)\]\((https?://[^)]+)\)',line):
        sources.append((m.group(1),m.group(2)))
assert len(sources)>=15, len(sources)

B3='https://insight2u.github.io/macro-research-hub/assets/img/'
A=dict(slug='2026-12-11-economy-seoul-apartment-population-liquidity',desk='economy',category='경제 체온계',read='8분',
hero_base='',hero_url=B3+'photo-20261211-economy-seoul-apartment-ktv1976.jpg',og_url=B3+'photo-20261211-economy-seoul-apartment-ktv1976-og.jpg',
credit='1976년 서울 한강변 아파트 단지. 사진: 한국정책방송원(KTV)·<a href="https://gongu.copyright.or.kr/gongu/wrt/wrt/view.do?menuNo=200018&wrtSn=13071787" rel="noopener">공유마당</a>, <a href="https://www.kogl.or.kr/info/licenseType1.do" rel="noopener">공공누리 제1유형</a> · 화면 표시용으로 크기를 줄였다.',
title=title,lead=lead,
importance='서울 인구는 5년 새 2.8% 줄었는데 아파트값은 따로 움직였다. 이 기사는 그 간극을 가구 수, 통화량, 월세 비중, 맞벌이 구매력으로 나눠 설명한다. 2027년 매매가와 임대료가 다른 방향으로 움직일 수 있다는 전망은, 집값을 인구 하나로 읽는 습관이 왜 위험한지 보여준다.',
body=body,sources=sources,
note='각 링크는 원고 작성 단계(2026-12-11)에서 열어 확인한 원자료다. 유튜브 기반 기사로, 본문 수치는 영상이 아니라 위 원자료에서 확인했다.')

TPLID='report-2026-12-11-economy-semiconductor-record-kospi-536-plunge'
fn=build(A,'economy','1976년 서울 한강변 아파트 단지 흑백 사진',TPLID,tpl='2026-12-11-economy-semiconductor-record-kospi-536-plunge-ko.html')

s=open(fn,encoding='utf-8').read()
# 1) remove the top hero figure (photo goes inline under the first subheading instead)
s=re.sub(r'<figure><img class="hero".*?</figure>','',s,count=1,flags=re.S)
# 2) inline photo under the first population/household subheading
fig=('<figure><img src="%sphoto-20261211-economy-seoul-apartment-ktv1976.jpg" alt="1976년 서울 한강변 아파트 단지 흑백 항공 사진" width="1200" height="944" loading="lazy">'
     '<figcaption class="image-credit">%s</figcaption></figure>')%(B3,A['credit'])
anchor='<h2>인구는 줄고, 살림을 꾸리는 집은 늘었다</h2>'
assert anchor in s
s=s.replace(anchor,anchor+fig,1)
# 3) related video section before sources (no channel or speaker names)
vid=('<section class="video-wrap" aria-label="관련 영상"><h2>관련 영상 | 인구가 줄면 집값도 떨어질까</h2>'
'<p>이 기사의 출발점이 된 대담 영상이다. 본문의 수치는 영상이 아니라 아래 출처의 원자료에서 확인했다.</p>'
'<iframe loading="lazy" title="인구 감소와 서울 아파트 가격 결정 요인 대담 영상" src="https://www.youtube-nocookie.com/embed/t1HE5JhRz8I" allow="accelerometer; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>'
'<p><a href="https://www.youtube.com/watch?v=t1HE5JhRz8I" rel="noopener">YouTube에서 보기</a></p></section>')
sanchor='<h2>출처</h2>'
assert sanchor in s
s=s.replace(sanchor,vid+sanchor,1)
open(fn,'w',encoding='utf-8').write(s)

# 4) section-catalog: move my row before the semiconductor row (first card on tie)
p='assets/data/section-catalog.json'
c=json.load(open(p,encoding='utf-8'))
rid='report-'+A['slug']
rows=c['rows']; mine=[r for r in rows if r['id']==rid]
assert len(mine)==1
rows.remove(mine[0])
i=[j for j,r in enumerate(rows) if r['id']==TPLID][0]
rows.insert(i,mine[0])
open(p,'w',encoding='utf-8').write(json.dumps(c,ensure_ascii=False,indent=None)+'\n')

# 5) home article board D map + cats
s=open('index.html',encoding='utf-8').read()
semi='"'+TPLID+'": {'
entry=('"report-'+A['slug']+'": {"ko": {"title": '+json.dumps(A['title'],ensure_ascii=False)+', "summary": '+json.dumps(A['lead'],ensure_ascii=False)+', "href": "'+fn+'"}, "en": {"title": '+json.dumps(A['title'],ensure_ascii=False)+', "summary": '+json.dumps(A['lead'],ensure_ascii=False)+', "href": "'+fn+'"}}, ')
assert semi in s
s=s.replace(semi,entry+semi,1)
catk='"'+TPLID+'": "경제 체온계"'
assert catk in s
s=s.replace(catk,'"report-'+A['slug']+'": "경제 체온계", '+catk,1)
open('index.html','w',encoding='utf-8').write(s)
print('done',fn,len(sources),'sources')
