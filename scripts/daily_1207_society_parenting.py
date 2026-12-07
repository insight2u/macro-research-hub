import sys,json,os,re; sys.path.insert(0,'scripts')
os.environ['DAILY_DATE']='2026.12.07'
import build_daily as B
VID='zRhpliok7Bs'
VT='자녀를 취약하게 만드는 요즘 부모들의 잘못된 육아ㅣ지식인초대석 EP.120 (김경일 교수 2부) | 지식인사이드'
A=dict(slug='2026-12-07-society-parents-1980s-anxiety-private-tutoring',desk='society',category='라이프人정글',read='6분',
title='80년대생 부모는 왜 더 불안한가: 10대에 외환위기를 본 세대와 월 60만 4천원 사교육비',
lead='인지심리학자 김경일 교수는 지식인사이드 \'지식인초대석\'에서 80년대생 부모가 미래를 더 부정적으로 보고 더 불안해한다고 설명했다. 국가데이터처와 교육부의 2025년 조사에서 사교육에 참여한 학생의 월평균 사교육비는 60만 4천원으로 전년보다 2.0% 늘었다.',
importance='육아 불안은 성격의 문제로 끝나지 않고 학원비 같은 지출로 나타난다. 영상에서 김 교수가 한 설명과 공식 통계를 나란히 놓고, 각각이 무엇을 말하는지 나눠 읽는다.',
body=[
('h','영상에서 김경일 교수가 한 말'),
('p','지식인사이드 \'지식인초대석\' EP.120(김경일 교수 2부)에서 진행자 한석준 씨는 80년대생 부모의 육아가 왜 더 어렵다고 하는지 물었다. 김 교수의 설명은 세 갈래로 정리된다.'),
('h','첫째, 미래를 보는 눈'),
('p','김 교수는 70년대 초반생 부모와 80년대 초반생 부모를 다른 요인을 비슷하게 맞춰 놓고 비교하면 80년대 초반생 부모의 사교육비 지출이 더 많고, 주거 환경과 안전에 대한 불안도 더 크다고 말했다. 80년대생 부모들이 미래를 더 부정적으로 예측하고, 더 경쟁해야 한다고 생각한다는 설명도 덧붙였다.'),
('h','둘째, 10대에 본 외환위기'),
('p','김 교수는 80년대생이 10대에 외환위기를 맞은 것이 더 큰 영향을 줬을 것이라고 짚었다. 지옥 안에 있는 사람보다 밖에서 지켜보는 사람이 더 힘들다는 말이 있다며, 10대는 20대보다 훨씬 취약하고 그 고통을 자기와 부모의 고통으로 받는다고 설명했다.'),
('p','반대로 70년대생은 고도성장기의 결실을 보며 자라 하면 된다는 경험이 많고, 낙관성 검사에서도 70년생, 특히 75년 이전 출생이 높게 나온다고 했다. 그래서 80년대생 부모보다 덜 불안하다는 것이다. 김 교수는 세대 차이보다 세대 안의 편차가 더 크다는 말도 했다.'),
('h','셋째, 한 번에 최고의 방법을 찾으려는 마음'),
('p','김 교수는 육아 정보가 넘치는 환경을 김치찌개에 빗댔다. 끓이는 법이 열 가지라도 김치찌개는 여러 번 끓여 보고 입맛에 맞는 방법을 고르면 되지만, 육아는 아이에게 이것저것 시험해 볼 수 없다고 느끼기 때문에 부모들이 한 번에 최고의 방법을 적용하려 한다는 설명이다.'),
('p','그는 최고의 양육 방법을 결정하는 것은 부모가 아니라 아이라고 말했다. 크게 문제가 되지 않는 선에서 여러 양육 방법을 써 보며 아이에게 맞는 방법을 찾는 일이 좋은 양육 하나를 고르는 일보다 중요하다는 취지다.'),
('h','결론은 적절한 좌절'),
('p','김 교수는 어릴 때 \'이건 아닌데\' 하는 기억을 하나도 만들어 주지 않는 부모가 오히려 아이를 면역력 없는 상태로 만든다고 지적했다. 적절한 좌절이 하나도 없는 양육은 아이를 굉장히 취약하게 만들 수 있고, 부모는 그것이 완벽하다고 생각해 밀어붙이지만 결과는 반대가 될 수 있다는 것이다.'),
('h','공식 통계로 본 사교육비'),
('p','국가데이터처와 교육부가 3월 12일 발표한 2025년 초중고사교육비조사에서 사교육비 총액은 27조 5천억원으로 전년 29조 2천억원보다 1조 7천억원(5.7%) 줄었다. 초중고 전체 학생 수는 513만 명에서 502만 명으로 2.3% 줄었다.'),
('table',[['구분','2025년','전년 대비'],['사교육비 총액','27조 5천억원','-5.7%'],['사교육 참여율','75.7%','-4.3%p'],['주당 참여시간','7.1시간','-0.4시간'],['전체 학생 1인당 월평균','45만 8천원','-3.5%'],['참여 학생 1인당 월평균','60만 4천원','+2.0%']]),
('p','학생 수와 참여율이 함께 줄어 총액이 줄었고, 전체 학생 평균도 내려갔다. 반면 사교육에 참여한 학생 기준으로는 월평균이 60만 4천원으로 올랐다. 이데일리는 전년 수치를 59만 2천원으로 전했다. 참여 학생의 학교급별 월평균은 초등학교 51만 2천원, 중학교 63만 2천원, 고등학교 79만 3천원이다.'),
('h','영상과 통계를 함께 읽는 법'),
('p','통계가 보여 주는 것은 사교육에 참여한 학생 한 명에게 들어가는 비용이 늘었다는 사실이다. 이 조사는 학생을 기준으로 한 통계이고, 영상에서 나온 70년대생과 80년대생 부모의 비교는 이 자료에서 제시된 내용이 아니다. 부모 세대의 불안이 지출을 키운다는 해석은 김 교수의 설명이며, 통계는 지출 수준을 확인해 주는 자료로 읽는 것이 맞다.'),
('h','인용한 영상'),
('raw',f'<div class="video-embed" style="position:relative;padding-bottom:56.25%;height:0;margin:16px 0"><iframe src="https://www.youtube.com/embed/{VID}" title="{VT}" style="position:absolute;inset:0;width:100%;height:100%" frameborder="0" allowfullscreen></iframe></div>'),
('p','위 영상은 지식인사이드 채널의 김경일 교수 인터뷰 2부다. 이 글은 영상에서 김 교수가 한 말을 간접 인용으로 옮겼다.'),
],
sources=[('지식인사이드, '+VT.split(' | ')[0],'https://www.youtube.com/watch?v='+VID),
('국가데이터처, 2025년 초중고사교육비조사 결과 (2026.03.12)','https://mods.go.kr/board.es?act=view&bid=245&list_no=443953&mid=a10301010000'),
('정책브리핑(교육부), 2025년 초중고 사교육비 조사 결과 (2026.03.12)','https://www.korea.kr/briefing/pressReleaseView.do?newsId=156748555'),
('이데일리, 월 사교육비 60.4만원 \'역대 최고\'...소득 계층별로 갈렸다(종합) (2026.03.12)','https://www.edaily.co.kr/News/Read?mediaCodeNo=257&newsId=04490326645382664')],
note='지식에디트의 \'80년대생 부모들이 유독 육아를 힘들어하는 진짜 이유\' 기사를 참고해 영상과 공식 통계로 다시 확인하고 새로 구성했다. 그림은 자체 제작 3D 렌더(Three.js, MIT 라이선스)이며 외부 이미지 소스가 없다.')
tpl=open('2026-12-05-society-ai-music-royalty-gap-ko.html',encoding='utf-8').read()
# raw kind support
_p=B.page
src_body=A['body']; A['body']=[b for b in src_body if b[0]!='raw']
fn=_p(A,tpl)
s=open(fn,encoding='utf-8').read()
raw=[b[1] for b in src_body if b[0]=='raw'][0]
# insert video block after the '인용한 영상' heading
s=s.replace('<h2>인용한 영상</h2>','<h2>인용한 영상</h2>'+raw,1)
# hero figure after lead / importance
URL='https://insight2u.github.io/macro-research-hub/assets/img/'
HERO=URL+'society-20261207-parenting-blocks.jpg'; OG=URL+'society-20261207-parenting-blocks-og.jpg'
fig=f'<figure><img class="hero" src="{HERO}" alt="나무 블록 탑의 위쪽 블록이 기울고 블록 두 개가 바닥에 떨어져 있다. 작은 나무 인형이 떨어진 블록 옆에 서 있고, 키 큰 나무 인형이 멀찍이 떨어져 서 있다." width="1600" height="900" loading="eager"><figcaption class="image-credit">상징적 자체 제작 3D 렌더. 실제 사진이 아닙니다. Three.js(MIT 라이선스), 외부 이미지 소스 없음. DailyShot 제작.</figcaption></figure>'
s=s.replace('<aside class="reader-importance">',fig+'<aside class="reader-importance">',1)
def setmeta(s,pat,val):
    return re.sub(pat,lambda m:m.group(1)+val,s)
for prop in ['og:image','og:image:secure_url']:
    s=re.sub(r'(<meta property="'+prop+r'" content=")[^"]*',lambda m:m.group(1)+OG,s)
s=re.sub(r'(<meta name="twitter:image" content=")[^"]*',lambda m:m.group(1)+OG,s)
s=re.sub(r'(<meta property="og:image:width" content=")[^"]*',lambda m:m.group(1)+'1200',s)
s=re.sub(r'(<meta property="og:image:height" content=")[^"]*',lambda m:m.group(1)+'630',s)
open(fn,'w',encoding='utf-8').write(s)
# registry
rid='report-'+A['slug']
ki=open('assets/data/knowledge-items.js',encoding='utf-8').read()
if rid not in ki:
    p,o=B.clone_entry(ki,'report-2026-12-07-society-rail-strike-d3-dec8-talks',A); o=B.entry(o,A,fn); o['available_languages']=['ko']
    ki=ki[:p]+json.dumps(o,ensure_ascii=False)+',\n'+ki[p:]
    open('assets/data/knowledge-items.js','w',encoding='utf-8').write(ki)
rawc=open('assets/data/section-catalog.json',encoding='utf-8').read(); c=json.loads(rawc)
if not any(r['id']==rid for r in c['rows']):
    t=[r for r in c['rows'] if r['id']=='report-2026-12-07-society-rail-strike-d3-dec8-talks'][0]
    o=B.entry(dict(t),A,fn); o['section']='society'; o['available_languages']=['ko']
    o['local']={'ko':{'title':A['title'],'summary':A['lead']}}; o['urls']={'ko':fn}
    c['rows'].append(o)
    open('assets/data/section-catalog.json','w',encoding='utf-8').write(json.dumps(c,ensure_ascii=False,indent=None)+('\n' if rawc.endswith('\n') else ''))
print('built',fn)
