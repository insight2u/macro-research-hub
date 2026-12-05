import sys,re,html
sys.path.insert(0,'/home/sandbox/macro-2330/scripts')
import jm_lib as L
V=[("tU6gZrNEyOM","삼일천하라더니 진짜 사흘이었다, 우정국 사건 142년"),("6KjYCThHdL0","코스피 5% 폭락, 한 줄 기사 하나가 범인일까"),("j684_Uvh5Ps","마크 풍차를 돌렸다, 12곡 직접 작사·작곡은 어디까지 맞나"),("mmcEaZOUCT8","하객이 안 와도 밥값은 낸다, 최소보증인원 64%"),("AOWvpVMEsEw","[풍자] 사이드카가 오토바이를 두고 휴가를 떠났다"),("zxwEuhrTuKU","국민 절반이 반대? 응답률 1.8%가 말해 주는 것"),("OApCdTdWDAw","한화가 재계 5위, 순위의 정체는 방산")]
E=L.E
H=L.head()
title='저널 먼데이 영상 · 2026.12.04 영상 7편'
items=''.join(f'<section style="margin:26px 0"><h2>{n}. {E(t)}</h2><div style="position:relative;padding-top:56.25%"><iframe src="https://www.youtube-nocookie.com/embed/{i}" title="{E(t)}" loading="lazy" allow="encrypted-media; picture-in-picture; fullscreen" allowfullscreen referrerpolicy="strict-origin-when-cross-origin" style="position:absolute;inset:0;width:100%;height:100%;border:0"></iframe></div><p><a href="https://www.youtube.com/watch?v={i}" rel="noopener">유튜브에서 보기 →</a></p></section>' for n,(i,t) in enumerate(V,1))
lead='저널 먼데이가 12월 4일 올린 영상 7편입니다. 영상이 열리지 않으면 각 항목의 유튜브 링크로 보세요.'
page=H+f'<body class="compact-reading"><header><a href="index.html">저널 먼데이</a><span>영상</span></header><main><div class="meta">2026.12.06 · 영상 · 한국어</div><h1>{title}</h1><p class="lead">{lead}</p>{items}<h2>재생목록과 채널</h2><p><a href="https://www.youtube.com/playlist?list=PLeXCQhlcImfc" rel="noopener">저널 먼데이 재생목록 전체 보기 →</a></p><p><a href="https://www.youtube.com/@youngsun1976" rel="noopener">유튜브 채널 youngsun1976 →</a></p></main><footer>저널 먼데이</footer></body></html>'
page=re.sub(r'<title>.*?</title>','<title>'+title+' | 저널 먼데이</title>',page,count=1,flags=re.S)
IMG='https://insight2u.github.io/macro-research-hub/assets/graphics/daily-neutral-banner.png'
page=re.sub(r'(<meta (?:name="description"|property="og:description"|name="twitter:description") content=")[^"]*',lambda m:m.group(1)+html.escape(lead,quote=True),page)
page=re.sub(r'(<meta (?:property="og:title"|name="twitter:title") content=")[^"]*',lambda m:m.group(1)+title,page)
page=re.sub(r'(<meta (?:property="og:image"|property="og:image:secure_url"|name="twitter:image") content=")[^"]*',lambda m:m.group(1)+IMG,page)
open(L.R+'/videos.html','w',encoding='utf-8').write(page)
p=L.R+'/index.html'; s=open(p,encoding='utf-8').read()
a='<a data-go="4" href="#p-rules">철칙</a></nav>'
assert s.count(a)==1
s=s.replace(a,'<a data-go="4" href="#p-rules">철칙</a><a href="videos.html">영상</a></nav>')
open(p,'w',encoding='utf-8').write(s)
