import sys,re,html,json; sys.path.insert(0,'scripts')
from build_daily import entry,clone_entry
E=html.escape
t=open('2026-12-05-morning-briefing-ko.html',encoding='utf-8').read()
head=t[:t.index('<body')]
title='12월 6일 아침 브리핑 — 미국 12월 소비심리 55.7로 반등, 조희대 탄핵 공방 이어져'
lead='6일은 일요일이라 한국·미국 증시가 열리지 않는다. 가장 최근 거래일인 4일 마감은 코스피 5,241.55(-5.01%), 코스닥 711.39(-5.92%)다. 미국 12월 미시간대 소비심리 속보치는 55.7로 전월 51.5보다 올랐다. 조희대 대법원장 탄핵안은 9일 민주당 의원총회 보고가 예정돼 있다.'
head=re.sub(r'<title>.*?</title>',f'<title>{E(title)} | DailyShot</title>',head,count=1,flags=re.S)
for pat in [r'(<meta name="description" content=")[^"]*',r'(<meta property="og:description" content=")[^"]*',r'(<meta name="twitter:description" content=")[^"]*']:
    head=re.sub(pat,lambda m:m.group(1)+E(lead),head)
for pat in [r'(<meta property="og:title" content=")[^"]*',r'(<meta name="twitter:title" content=")[^"]*']:
    head=re.sub(pat,lambda m:m.group(1)+E(title),head)
head=re.sub(r'(article:published_time" content=")[^"]*',r'\g<1>2026-12-06T07:00:00+09:00',head)
head=head.replace('2026-12-05-morning-briefing-ko.html','2026-12-06-morning-briefing-ko.html')
body=f'''<body class="compact-reading"><header><b>DAILYSHOT MACRO RESEARCH</b><a href="./?lang=ko">매거진 홈</a></header><main><p class="meta">2026.12.06 · <a href="section.html?desk=briefing&lang=ko">Daily News Briefing</a> · DailyShot</p><h1>{E(title)}</h1><p class="lead">{E(lead)}</p>
<h2>시장</h2><p>한국 증시 최근 거래일은 12월 4일이다. 코스피 5,241.55(-5.01%), 코스닥 711.39(-5.92%). 주간(11월 30일~12월 4일)으로 코스피는 6.63%, 코스닥은 0.34% 올랐다(이투데이, 한국거래소 집계 인용). 원/달러 1,322.7원, VIX 21.80, 필라델피아 반도체지수 -6.4%도 4일 마감 수치를 그대로 쓴다(5일 브리핑과 같은 출처).</p>
<p>사실: 미시간대 12월 소비자심리지수 속보치는 55.7로 전월 확정치 51.5보다 4.2포인트 올랐고 시장 예상치 53.0을 웃돌았다. 향후 1년 기대 인플레이션은 3.5%(전월 3.7%), 향후 5년은 3.2%(전월 3.3%)다. 뉴시스가 마켓워치 등 보도를 인용해 전했다.</p>
<p>전망: NH투자증권은 7~11일 코스피 예상 범위를 5000~5900으로 제시했다. 상승 요인으로 FOMC 불확실성 해소를, 하락 요인으로 매파적 FOMC와 선물·옵션 동시 만기를 꼽았다(이투데이).</p>
<h2>국내 정치</h2><p>사실: 국민의힘은 5일 경북에서 5주째 주말 규탄대회를 열어 조희대 대법원장 탄핵 추진과 조작기소 특검법을 규탄했다. 국민의힘 대표는 탄핵을 삼권분립에 대한 탄핵이라고 규정했다(연합뉴스TV).</p>
<p>더불어민주당은 법원장회의가 낸 부당한 탄핵 반대 성명에 대해 사법 독립은 사법부를 비판과 책임에서 벗어나게 하는 방패가 아니라고 반박했다(전은수 원내대변인, 연합뉴스TV).</p>
<p>일정: 소추안은 260쪽 가까운 분량이며 사유는 12·3 비상계엄 당시 대응, 대법관 후보자 재제청 거부 등 6가지로 알려졌다. 민주당은 9일 의원총회에서 소속 의원들에게 보고할 예정이다(MBN). 표결 시점은 의원총회 이후에 가려진다.</p>
<h2>외신종합</h2><p>사실: 야데니리서치는 4일(현지) S&amp;P500이 1.5%, 나스닥100이 2.6% 내렸고 엔비디아가 7.8% 하락했다고 정리했다. 같은 글은 월스트리트저널을 인용해 오픈AI의 11월 말 연 환산 매출이 약 500억 달러로 두 달 전과 같았고 내부 4분기 목표보다 20% 가까이 낮다고 전했다. 11월 미국 비농업 고용은 6천 명 감소(컨센서스 8만5천 명 증가), 실업률은 4.0%였다.</p>
<p>전망: 연준은 9일(현지) 25bp 인상으로 기준금리를 4.00~4.25%로 올릴 것으로 시장에 반영돼 있다. 50bp 인상 확률은 4.4%다(야데니리서치). CMC마켓츠는 선물 시장이 2027년 추가 인상 2~3회를 반영한다고 전했다. RBC는 11월 CPI(10일 목요일 발표)가 휘발유 하락으로 전월 대비 -0.1%, 근원은 +0.3%일 것으로 예상했다. 모두 전문가·시장 전망이며 결정이나 발표가 아니다.</p>
<p>일정: 브로드컴은 9일(현지) 장 마감 후 실적을 발표한다. 시장 예상 매출은 349억 달러이며 옵션 시장은 발표 후 ±10% 안팎의 변동을 반영하고 있다(CMC마켓츠).</p>
<h2>오늘 일정</h2><p>6일은 일요일이라 한국·미국 증시가 열리지 않는다. 7일 월요일 한국 증시가 열린다. 주요 일정은 9일 민주당 의원총회, 한국시간 10일 새벽 미 연준 기준금리 결정, 같은 날 개장 전 브로드컴·어도비 실적과 국내 선물·옵션 동시 만기, 미국시간 10일 목요일 11월 CPI 발표다(한국경제, RBC).</p>
<h2>확인 필요</h2><ul><li>미시간대 소비심리 55.7과 기대 인플레이션은 뉴시스가 마켓워치 등을 인용한 보도이며 원문은 열람하지 못했다.</li><li>오픈AI 연 환산 매출 약 500억 달러는 월스트리트저널을 인용한 2차 정리이며 원문은 열람하지 못했다.</li><li>연준 25bp 인상, 11월 CPI 수치, 브로드컴 실적은 전문가·시장 전망이다. 실제 결과는 발표 후 확인한다.</li><li>탄핵소추안 보고 이후 표결 시점은 아직 확인되지 않았다.</li><li>4일 이후 새 거래일이 없어 한국·미국 지수와 환율은 갱신하지 않았다.</li></ul>
<h2>출처</h2><ol><li>이투데이 「[주간증시전망] 코스피, 급등락에 5200선 회귀…美 FOMC·선물옵션 만기 분수령」(5일 06:00)</li><li>한국경제 「美 금리 결정에 네마녀의 날까지..증시 반등 가를 10일」(5일 11:00)</li><li>파이낸셜뉴스(뉴시스) 「12월 美 소비자 신뢰지수 55.7·4.2P '개선'…"기대 인플레 하락"」(5일 22:36)</li><li>연합뉴스TV 「야 "曺 탄핵, 개가 주인 무는 짓"…여 "성찰부터"」(5일 20:28)</li><li>MBN 「[뉴스추적] 민주, 9일 의총서 탄핵안 보고...조희대 탄핵 전선 넓히는 여야」(5일 19:44)</li><li>Yardeni Research 「ECONOMIC WEEK AHEAD: December 7-11」(5일), RBC Economics 「US Week Ahead: Fed hike won't solve the inflation problem」(4일), CMC Markets 「The Week Ahead: Fed meeting, US CPI, Broadcom earnings」(4일)</li></ol></main><footer>Macro Research Hub</footer></body></html>'''
fn='2026-12-06-morning-briefing-ko.html'
open(fn,'w',encoding='utf-8').write(head+body)
a=dict(slug='2026-12-06-morning-briefing',title=title,lead=lead,category='Daily News Briefing',read='3분')
ki=open('assets/data/knowledge-items.js',encoding='utf-8').read()
tid='report-2026-12-05-morning-briefing'
rid='report-2026-12-06-morning-briefing'
if rid not in ki:
    p,o=clone_entry(ki,tid,a); o=entry(o,a,fn); o['publication_urls']={'ko':fn}; o['available_languages']=['ko']
    ki=ki[:p]+json.dumps(o,ensure_ascii=False)+',\n'+ki[p:]
    open('assets/data/knowledge-items.js','w',encoding='utf-8').write(ki)
raw=open('assets/data/section-catalog.json',encoding='utf-8').read(); c=json.loads(raw)
if not any(x['id']==rid for x in c['rows']):
    r=[x for x in c['rows'] if x['id']==tid][0]; n=entry(dict(r),a,fn); n['available_languages']=['ko']; n['publication_urls']={'ko':fn}
    c['rows'].append(n)
    open('assets/data/section-catalog.json','w',encoding='utf-8').write(json.dumps(c,ensure_ascii=False,indent=None)+('\n' if raw.endswith('\n') else ''))
print('built',fn)
