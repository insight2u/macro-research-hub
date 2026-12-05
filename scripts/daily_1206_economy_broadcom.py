import sys,json; sys.path.insert(0,'scripts')
import build_daily as B
A=dict(slug='2026-12-06-economy-broadcom-q4-preview-ai-guidance',desk='economy',category='경제 체온계',read='5분',
title='브로드컴 9일 실적 발표: 시장이 보는 숫자는 매출 349억 달러와 AI 반도체 217억 달러',
lead='브로드컴은 한국시간 10일 새벽, 현지 9일 장 마감 뒤 2026 회계연도 4분기 실적을 낸다. 시장 예상은 매출 약 349억 달러, 주당순이익 3.81~3.82달러다. 회사는 지난 분기에 AI 반도체 매출 217억 달러를 안내했다.',
importance='코스피를 하루에 5% 움직인 이번 주 AI 반도체 불안 속에서, 다음 주 첫 시험대는 브로드컴 실적이다. 회사가 이미 내놓은 안내치, 증권가 예상, 아직 확인되지 않은 구글 관련 보도를 나눠 보면 발표 뒤 숫자를 무엇과 비교해야 하는지 분명해진다.',
body=[
('h','발표 일정과 시장 예상'),
('p','모닝스타에 따르면 브로드컴은 2026년 12월 9일 수요일 장 마감 뒤 회계연도 4분기 실적을 발표한다. 한국시간으로는 10일 새벽이다. 하그리브스 랜스다운은 LSEG 평균 예상치로 매출 349억 달러(전년 180억 달러, +93.7%), 조정 EBITDA 235억 달러, 조정 주당순이익 3.81달러(전년 1.95달러, +95.6%)를 제시했다.'),
('table',[['항목','4분기 예상','출처'],['매출','약 349억 달러(+93.7%)','하그리브스 랜스다운(LSEG), CMC마켓츠'],['조정 주당순이익','3.81달러(HL), 3.82달러(CMC)','출처마다 소수점 차이'],['회사 안내 매출','약 348억 달러','모틀리풀'],['AI 반도체 매출 안내','217억 달러(+236%)','모틀리풀'],['모닝스타 AI 반도체 추정','220억 달러 안팎(전년의 3배 이상)','모닝스타']]),
('p','주당순이익 예상치가 3.81달러와 3.82달러로 갈리는 것은 집계 시점과 방식 차이로 보이나 확인하지 못했다. 방향은 같다. 두 곳 모두 전년 대비 약 96% 증가를 예상한다.'),
('h','회사가 이미 약속한 것'),
('p','모틀리풀에 따르면 8월 2일 끝난 분기 매출은 296억 달러(+86%)였고 AI 반도체 매출은 167억 달러로 회사가 3개월 전 안내한 160억 달러를 넘었다. 4분기 안내는 매출 약 348억 달러, 이 중 AI 반도체 217억 달러다. AI 반도체 비중은 3분기 56%에서 약 62%로 높아진다. 브로드컴은 AI 반도체 매출 안내를 두 분기 연속 웃돌았다.'),
('p','하그리브스 랜스다운은 9월에 브로드컴이 2027년 AI 매출을 약 1,150억 달러로 보고 2028년에 다시 두 배가 된다고 밝혔다고 전했다. 이 증권사는 석 달간 고객·공급사 대화를 거친 경영진이 이 숫자를 올릴지가 이번 발표의 핵심이라고 썼다.'),
('h','주가를 흔든 변수'),
('p','모틀리풀은 11월 20일 브로드컴 주가가 하루에 12% 넘게 떨어졌다고 전했다. TF인터내셔널증권의 궈밍치 애널리스트가 구글이 브로드컴이 설계한 AI 반도체 한 제품군의 2027년 출하 계획을 약 20% 줄였다고 밝힌 뒤였다. 두 회사 모두 이 내용을 확인하지 않았다. 주가는 11월 25일 저점 278달러를 찍고 그 주 말 310달러 위로 올랐다. 12월 4일 종가는 317.18달러(-7.82%)로 표시돼 있다.'),
('p','CMC마켓츠는 옵션 시장이 발표 뒤 위아래 약 10%의 변동을 반영하고 있다고 전했다. 이 글은 이 수치를 전망이나 권유가 아니라 시장 가격에 담긴 기대로만 소개한다.'),
('h','같은 주의 일정'),
('p','CMC마켓츠에 따르면 같은 주에 미국 연준이 기준금리를 25bp 올려 4~4.25%로 만들 것으로 예상되고 선물 시장은 2027년 추가 인상 2~3회를 반영한다. 11월 소비자물가는 목요일에 나온다. 연준 결정은 한국시간 10일 새벽이다. 브로드컴 발표는 같은 새벽이어서 국내 증시는 같은 날 두 재료를 한꺼번에 받는다.'),
('h','숫자를 볼 때 비교할 것'),
('ul',['매출: 시장 349억 달러, 회사 안내 348억 달러','AI 반도체 매출: 회사 안내 217억 달러, 모닝스타 220억 달러 안팎','다음 분기: CMC마켓츠 집계 예상은 매출 373억 달러, 주당순이익 4.09달러','2027년 AI 매출 1,150억 달러 안내를 올리는지']),
('p','이 글은 투자 권유가 아니다.')
],
sources=[('모닝스타, What to Watch for in Broadcom Earnings as AI Jitters Pressure Shares (2026.12.03)','https://www.morningstar.com/stocks/what-watch-broadcom-earnings-ai-jitters-pressure-shares'),
('모틀리풀, What to Watch When Broadcom Reports on Dec. 9 (2026.12.02)','https://www.fool.com/investing/2026/12/02/what-to-watch-when-broadcom-reports-on-dec-9/'),
('하그리브스 랜스다운, Broadcom (Q4 Preview): all eyes on the guide (2026.12.02)','https://www.hl.co.uk/shares/share-research/broadcom-q4-preview-all-eyes-on-the-guide'),
('CMC마켓츠, The Week Ahead: Fed meeting, US CPI, Broadcom earnings (2026.12.04)','https://www.cmcmarkets.com/en-gb/news-and-analysis/the-week-ahead-fed-meeting-us-cpi-broadcom-earnings')],
note='')
tpl=open('2026-12-05-economy-kospi-crash-openai-sidecar-ko.html',encoding='utf-8').read()
fn=B.page(A,tpl)
rid='report-'+A['slug']
ki=open('assets/data/knowledge-items.js',encoding='utf-8').read()
if rid not in ki:
    p,o=B.clone_entry(ki,'report-2026-12-05-economy-kospi-crash-openai-sidecar',A); o=B.entry(o,A,fn); o['available_languages']=['ko']
    ki=ki[:p]+json.dumps(o,ensure_ascii=False)+',\n'+ki[p:]
    open('assets/data/knowledge-items.js','w',encoding='utf-8').write(ki)
raw=open('assets/data/section-catalog.json',encoding='utf-8').read(); c=json.loads(raw)
if not any(r['id']==rid for r in c['rows']):
    t=[r for r in c['rows'] if r['id'].startswith('report-2026-12-05-ai-datacenter-gridcode')][0]
    o=B.entry(dict(t),A,fn); o['section']='economy'; o['available_languages']=['ko']
    o['local']={'ko':{'title':A['title'],'summary':A['lead']}}; o['urls']={'ko':fn}
    c['rows'].append(o)
    open('assets/data/section-catalog.json','w',encoding='utf-8').write(json.dumps(c,ensure_ascii=False,indent=None)+('\n' if raw.endswith('\n') else ''))
print('built',fn)
