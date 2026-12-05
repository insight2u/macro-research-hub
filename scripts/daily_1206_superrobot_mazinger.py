import sys,json; sys.path.insert(0,'scripts')
import build_daily as B
A=dict(slug='2026-12-06-superrobot-mazinger-z-54th-nagai-go-exhibition',desk='superrobot',category='초합금의 변신은 무죄 / 드래곤볼을 삼킨 요술공주 (망가 특촬물)',read='5분',
title='마징가 Z 방영 54주년: 불타버린 영웅의 원화, 교토에서 다시 전시 중이다',
lead='1972년 12월 3일 첫 방송된 마징가 Z가 54주년을 맞았다. 같은 때 교토문화박물관에서는 2024년 노토반도 지진 화재에서 살아남은 나가이 고 원화 108점과 피규어 25점이 전시되고 있다. 전시는 1월 11일까지다.',
importance='마징가 Z는 사람이 올라타 조종하는 거대 로봇의 출발점으로 꼽힌다. 54주년이 된 올해는 작품이 잿더미에서 살아남은 이야기와 함께 다시 보이고 있다. 기념일, 전시 일정, 신제품 소식을 한자리에 모아 확인 가능한 사실만 정리한다.',
body=[
('h','54년 전 일요일 저녁'),
('p','와다이노호코의 정리에 따르면 애니메이션 『마징가 Z』는 1972년 12월 3일 일요일에 후지TV에서 첫 방송을 시작했다. 제작은 도에이동화(현 도에이애니메이션)였고 1974년 9월 1일까지 전 92화가 방송됐다. 1화 제목은 「경이의 로봇 탄생」이다. 같은 글은 나가이 고의 만화판이 1972년 10월 「주간 소년 점프」에서 먼저 시작됐고 약 두 달 뒤 애니메이션이 이어졌다고 전했다.'),
('table',[['항목','내용'],['첫 방송','1972년 12월 3일(일) 후지TV'],['방송 기간','1972년 12월 3일~1974년 9월 1일, 전 92화'],['제작','도에이동화(현 도에이애니메이션)'],['만화판 연재 시작','1972년 10월 「주간 소년 점프」']]),
('p','기념일에는 도에이애니메이션 공식 계정이 "오늘로부터 54년 전 마징가 Z가 첫 방송되었다"는 글을 올렸다. 루리웹 애니메이션 정보 게시판이 12월 4일 이 글을 옮겼다. 일본에서는 마사미 오바리 등 애니메이터들이 12월 3일과 4일에 54주년을 축하하는 그림을 올렸다(트위맨 모음).'),
('h','불에 탄 기념관에서 나온 원화'),
('p','산케이신문(12월 1일)에 따르면 이시카와현 와지마시 출신 만화가 나가이 고(81)의 전시 「불타지 않는 힘 나가이 고 -나가이 고 기념관 리바이벌-」이 교토문화박물관에서 열리고 있다. 와지마 아침시장 거리에 있던 나가이 고 기념관은 2024년 1월 1일 노토반도 지진 직후의 큰 화재로 전소됐다.'),
('p','ラジトピ(라지오간사이 토픽스, 12월 5일)는 개관 때 갖춘 내화 설비 덕에 원화 108점과 피규어 25점이 거의 그대로 남아 있었다고 전했다. 산케이는 지진 약 3주 뒤 시 직원들이 전소된 건물 안을 조사해 원화와 피규어 대부분이 무사함을 확인했고, 소화 때 방수로 습기를 먹고 그을린 원화 일부는 전문가가 복원했다고 설명했다. 간판이던 「그레이트마징가」 대형 피규어도 화재를 피했고 이번에 전시된다.'),
('p','전시에는 부분 손상 뒤 복원된 「마징가 Z」 원화가 나온다. 나가이 고가 이번 전시를 위해 새로 그린 어린 시절 와지마의 추억 만화도 처음 공개됐다. 방문객 대상 자선 경매에서는 그림이 들어간 색지가 나오며, 낙찰 뒤 수수료를 뺀 금액 전액이 와지마시에 기부된다(ラジトピ).'),
('ul',['장소: 교토문화박물관(교토시 나카교구)','기간: 2027년 1월 11일까지. 월요일 휴관(단 1월 11일은 개관), 12월 28일~1월 4일 휴관(산케이)']),
('p','나가이 고는 산케이에 "구출됐다는 말을 들었을 때 정말 감동했다"고 말했다. 산케이는 지진 이후 3년이 다 돼 가는 지금도 이시카와현의 가설 주택 등 임시 거처 입주자가 약 1만 3천 명(11월 1일 현재)이라고 전했다.'),
('h','신제품 소식'),
('p','오리콘뉴스(12월 3일)는 프리미엄 반다이가 「그라비티 제로 그렌다이저/마징가 Z/그레이트마징가」를 예약받는다고 전했다. 자석으로 전시하는 액션 피규어라는 점이 제목에 소개돼 있다.'),
('h','정리'),
('ul',['사실: 마징가 Z 방송 시작은 1972년 12월 3일이고 올해가 54주년이다.','사실: 나가이 고 원화 108점과 피규어 25점이 화재에서 살아남았고, 교토문화박물관 전시는 2027년 1월 11일까지다.','관람 계획이 있다면 월요일과 12월 28일~1월 4일은 휴관이다.'])
],
sources=[('와다이노호코, 【12월 3일】마징가 Z 방송 시작의 날 (2026.12.02)','https://wadainohouko.com/2026-12-03-mazinger-z-anime/'),
('루리웹, 토에이 애니메이션 마징가 Z 방영 54주년 (2026.12.04)','https://m.ruliweb.com/family/211/board/300015/read/2444598'),
('산케이신문, 「불타지 않는 힘」 나가이 고 전 교토문화박물관 (2026.12.01)','https://www.sankei.com/article/20261201-BOON3FMGERJYDNCQGQDEX2LRKU/'),
('ラジトピ(라지오간사이 토픽스), 불탄 자리에서 발견된 나가이 고 원화, 교토에서 공개 (2026.12.05)','https://jocr.jp/raditopi/2026/12/05/711803/'),
('오리콘뉴스, 그렌다이저·마징가 Z·그레이트마징가 액션 피규어 (2026.12.03)','https://www.oricon.co.jp/article/3456135/'),
('트위맨, 마징가 Z 54주년 팬 일러스트 모음 (2026.12.03~04)','https://twiman.net/user/298477416/illust/2128497214062522807')],
note='')
# drop empty note li later
tpl=open('2026-12-05-superrobot-december-smp-great-mazinger-ko.html',encoding='utf-8').read()
fn=B.page(A,tpl)
rid='report-'+A['slug']
ki=open('assets/data/knowledge-items.js',encoding='utf-8').read()
if rid not in ki:
    p,o=B.clone_entry(ki,'report-2026-12-05-economy-kospi-crash-openai-sidecar',A); o=B.entry(o,A,fn); o['available_languages']=['ko']
    ki=ki[:p]+json.dumps(o,ensure_ascii=False)+',\n'+ki[p:]
    open('assets/data/knowledge-items.js','w',encoding='utf-8').write(ki)
raw=open('assets/data/section-catalog.json',encoding='utf-8').read(); c=json.loads(raw)
if not any(r['id']==rid for r in c['rows']):
    t=[r for r in c['rows'] if r['id'].startswith('report-2026-12-05-superrobot-december-smp')][0]
    o=B.entry(dict(t),A,fn); o['section']='superrobot'; o['available_languages']=['ko']
    o['local']={'ko':{'title':A['title'],'summary':A['lead']}}; o['urls']={'ko':fn}
    c['rows'].append(o)
    open('assets/data/section-catalog.json','w',encoding='utf-8').write(json.dumps(c,ensure_ascii=False,indent=None)+('\n' if raw.endswith('\n') else ''))
print('built',fn)
