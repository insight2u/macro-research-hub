import sys,json; sys.path.insert(0,'scripts')
import build_daily as B
A=dict(slug='2026-12-06-company-big4-yearend-reshuffle-stability-finance',desk='company',category='재벌집의 도박판',read='5분',
title='4대 그룹 연말 인사: 수장은 대부분 유임, 재무 전문가가 앞으로 나왔다',
lead='삼성·SK·현대차·LG 4대 그룹의 2027년 정기 인사가 사실상 마무리됐다. 아시아타임즈와 이코노미스트는 주요 CEO 유임과 재무·기술 인재 전면 배치를 올해 인사의 특징으로 꼽았다. 그룹별 승진 규모는 엇갈렸다.',
importance='연말 인사는 각 그룹이 내년을 어떻게 보는지 드러낸다. 같은 4일 보도에서 매체마다 숫자와 표현이 다른 부분이 있어, 어느 숫자가 어느 매체의 것인지 나눠 정리한다.',
body=[
('h','큰 흐름: 안정과 재무'),
('p','아시아타임즈(12월 4일 14:20)는 올해 인사의 열쇳말을 안정과 재무로 요약했다. 4대 그룹이 핵심 계열사 CEO를 대부분 유임하고 재무 전문가를 경영 전면에 세웠으며, 관세와 환율, 대규모 투자 부담이 겹친 데 따른 현금 관리 능력 중시로 해석된다고 전했다. 이코노미스트(12월 4일 17:54)는 같은 흐름을 안정 속 혁신이라고 불렀고, AI·반도체·로보틱스 인재를 중용하는 흐름도 짚었다.'),
('table',[['그룹','핵심 내용','출처'],['삼성','전영현·노태문 투톱 유지. 사장 승진 3명 모두 반도체(DS) 부문. 임원 승진 131명(전년 161명)','아시아타임즈, 이코노미스트'],['SK','곽노정 SK하이닉스 CEO 유임. 신규 임원 112명(전년 85명). 부회장 승진자 없음','아시아타임즈'],['현대차','11월 30일 이승조 CFO(부사장)를 대표이사로 선임. 완성차 대표 유임','아시아타임즈, 이코노미스트'],['LG','주요 계열사 CEO 모두 유임. 임원 승진 132명(전년 98명). 사장 승진 2명(전년 4명)','아시아타임즈']]),
('h','삼성'),
('p','아시아타임즈에 따르면 삼성전자는 11월 20일 전영현 부회장과 노태문 사장의 투톱 체제를 유지하면서, 두 사람이 겸직하던 메모리사업부장과 MX사업부장에 황상준 사장과 최원준 사장을 선임했다. 11월 24일 임원 승진자는 131명으로 전년 161명보다 30명 줄었다. 부사장 승진은 51명에서 39명으로, 상무는 93명에서 78명으로 줄었다. 이코노미스트는 사장 승진자 3명이 황상준 메모리사업부장, 조상연 시스템LSI사업부장, 이종명 DS부문 CTO 겸 반도체연구소장이라고 전했고, HBM·파운드리·선행 기술 인재 전면 배치가 돋보였다고 썼다.'),
('h','SK'),
('p','아시아타임즈는 SK그룹이 12월 3일 신규 임원 112명을 선임해 큰 줄기가 정해졌다고 전했다. 10월 30일 사장단 인사에서 곽노정 SK하이닉스 사장 등 주요 CEO가 유임됐다. SK이노베이션 각자대표 겸 SK에너지 대표에 강동수 사장이 앉았다. 강 사장은 전략·재무부문장과 포트폴리오부문장을 지냈고, 이 매체는 SK이노베이션 3분기 말 순차입금을 19조 6,000억 원으로 소개했다. SK하이닉스에는 사장급 미주총괄 조직이 새로 생겼다. 이코노미스트는 부회장 3명을 SK하이닉스로 이동시킨 것이 가장 큰 변화였다고 전했다.'),
('h','현대차'),
('p','아시아타임즈는 현대차가 11월 30일 이승조 재경본부장(부사장)을 대표이사로 선임했다고 전했다. 국내생산 담당 임원이 겸직하던 대표이사 자리를 CFO가 맡게 됐다는 점이 눈에 띈다고 썼다. 현대차그룹은 11월 26일 사장단 인사에서 무뇨스 사장과 송호성 기아 사장을 유임했고 현대모비스·현대트랜시스·현대엔지니어링·현대케피코 4곳 대표만 바꿨다. 이코노미스트는 장재훈 부회장, 무뇨스 사장, 송호성 사장 체제가 유지됐고 이승조 부사장이 현대차 각자대표로 선임됐다고 전했다. 두 매체의 설명 방식은 다르다. 아시아타임즈는 같은 날 기사에서 현대차그룹만 정기 임원인사를 남겨 두고 있다고 썼고, 이코노미스트는 4대 그룹 인사가 모두 마무리됐다고 썼다.'),
('h','LG'),
('p','아시아타임즈에 따르면 LG그룹은 11월 19일 류재철 LG전자 사장, 김동춘 LG화학 사장 등 주요 계열사 CEO를 모두 유임했다. 사장 승진자는 전년 4명에서 2명으로 줄었다. 임원 승진은 132명으로 전년 98명보다 35% 늘었다. 이코노미스트는 LG가 AX·로보틱스·AI데이터센터 등 신사업을 가속하는 인사를 했다고 전했다.'),
('h','발표 시기'),
('p','아시아타임즈는 인사 시계도 빨라졌다고 전했다. LG그룹은 발표를 전년보다 8일, 삼성전자는 약 한 주 앞당겼다.'),
('p','이 글은 투자 권유가 아니다.')
],
sources=[('아시아타임즈, 재계, 연말인사 마무리… 수장은 지키고 \'재무통\' 전면에 (2026.12.04 14:20)','https://www.asiatime.co.kr/article/20261204500243'),
('이코노미스트, 4대 그룹 사장단 인사, \'경영 연속성\'에 초점 맞춘 이유는 (2026.12.04 17:54)','https://economist.co.kr/article/view/ecn202612040042')],
note='')
tpl=open('2026-12-05-company-hanssem-pe-bet-clock-ko.html',encoding='utf-8').read()
fn=B.page(A,tpl)
rid='report-'+A['slug']
ki=open('assets/data/knowledge-items.js',encoding='utf-8').read()
if rid not in ki:
    p,o=B.clone_entry(ki,'report-2026-12-05-economy-kospi-crash-openai-sidecar',A); o=B.entry(o,A,fn); o['available_languages']=['ko']
    ki=ki[:p]+json.dumps(o,ensure_ascii=False)+',\n'+ki[p:]
    open('assets/data/knowledge-items.js','w',encoding='utf-8').write(ki)
raw=open('assets/data/section-catalog.json',encoding='utf-8').read(); c=json.loads(raw)
if not any(r['id']==rid for r in c['rows']):
    t=[r for r in c['rows'] if r['id'].startswith('report-2026-12-05-company-hanssem')][0]
    o=B.entry(dict(t),A,fn); o['section']='company'; o['available_languages']=['ko']
    o['local']={'ko':{'title':A['title'],'summary':A['lead']}}; o['urls']={'ko':fn}
    c['rows'].append(o)
    open('assets/data/section-catalog.json','w',encoding='utf-8').write(json.dumps(c,ensure_ascii=False,indent=None)+('\n' if raw.endswith('\n') else ''))
print('built',fn)
