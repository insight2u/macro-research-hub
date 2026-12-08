import sys,re,html,json; sys.path.insert(0,'scripts')
import build_daily
from build_daily import clone_entry
E=html.escape
t=open('2026-12-07-morning-briefing-ko.html',encoding='utf-8').read()
head=t[:t.index('<body')]
title='12월 8일 아침 브리핑: 美 기술주 급락에 코스피 2%대 하락 출발, FOMC 개막과 철도 본교섭이 겹친 화요일'
lead='7일 뉴욕 증시는 테슬라와 엔비디아가 급락하며 나스닥이 1.49% 내렸고, 8일 코스피는 5,113.64로 2.11% 내려 출발한 뒤 낙폭을 줄였다. 오늘은 미 연준 FOMC가 개막하고, 철도 노사 본교섭이 오후 1시에 시작하며, 민주당 의원총회가 오후 2시에 열린다.'
head=re.sub(r'<title>.*?</title>',f'<title>{E(title)} | DailyShot</title>',head,count=1,flags=re.S)
for pat in [r'(<meta name="description" content=")[^"]*',r'(<meta property="og:description" content=")[^"]*',r'(<meta name="twitter:description" content=")[^"]*']:
    head=re.sub(pat,lambda m:m.group(1)+E(lead),head)
for pat in [r'(<meta property="og:title" content=")[^"]*',r'(<meta name="twitter:title" content=")[^"]*']:
    head=re.sub(pat,lambda m:m.group(1)+E(title),head)
head=re.sub(r'(article:published_time" content=")[^"]*',r'\g<1>2026-12-08T11:50:00+09:00',head)
head=head.replace('2026-12-07-morning-briefing-ko.html','2026-12-08-morning-briefing-ko.html')
head=head.replace('https://lh3.googleusercontent.com/d/1jIg8ayzLMpQQ5tQD9LBh_44n5nnImkHB','https://insight2u.github.io/macro-research-hub/assets/img/og-20261208-morning-briefing.jpg')
body=f'''<body class="compact-reading"><header><b>DAILYSHOT MACRO RESEARCH</b><a href="./?lang=ko">매거진 홈</a></header><main><p class="meta">2026.12.08 · <a href="section.html?desk=briefing&lang=ko">Daily News Briefing</a> · DailyShot</p><h1>{E(title)}</h1><p class="lead">{E(lead)}</p>
<h2>오늘의 3줄 요약</h2><ul><li>뉴욕 증시는 7일 다우 -0.67%, S&amp;P500 -1.02%, 나스닥 -1.49%로 마감했다. 테슬라는 10.36%, 엔비디아는 5.72% 내렸다(연합뉴스).</li><li>코스피는 8일 5,113.64로 2.11% 내려 출발해 장 초반 5,200선을 회복했다(이데일리, 9시 29분 수정 기사 기준).</li><li>미 연준은 8~9일 FOMC를 열고 한국시간 10일 오전 4시 결과를 낸다. 국내 증권사 10곳이 모두 0.25%포인트 인상을 전망했다(시대신문).</li></ul>
<h2>오늘의 톱: 美 기술주 급락, 이유는 두 갈래다</h2><ul><li>지수: 7일(현지) 다우존스30 50,420.61(-0.67%), S&amp;P500 7,222.54(-1.02%), 나스닥종합 23,826.04(-1.49%). 필라델피아 반도체지수는 4.0% 내렸고 변동성지수 VIX는 7.34% 올라 23.26이다(연합뉴스).</li><li>테슬라: 스페이스X와의 합병 협상이 결렬됐다는 소식에 10.36% 하락했다(연합뉴스). 한국경제는 스페이스X 주가도 3% 가까이 내렸다고 전했다.</li><li>엔비디아: 분기보고서 제출 지연, 젠슨 황 최고경영자(CEO)의 하원 정보위원회 비공개 출석 일정, 대중국 수출 통제 강화 논의가 겹쳐 5.72% 내렸다(연합뉴스).</li><li>흐름: 나스닥은 지난 4일 2.4% 하락에 이어 이날 낙폭이 커졌다(한국경제). 나스닥100은 10월 말 연준 회의 이후 9% 넘게 내렸다(파이낸셜뉴스).</li><li>해석이 갈린다: 한국경제는 "지금이 바닥"이라며 반등에 베팅하는 시각과 연말 랠리 기대가 약해졌다는 평가를 함께 전했다.</li></ul>
<h2>시장</h2><ul><li>코스피: 8일 5,113.64로 2.11% 하락 출발했다. 직전 거래일 종가는 5,223.94(-0.34%)다. 장 초반 낙폭을 줄여 5,200선을 회복했고 삼성전자와 SK하이닉스는 1%대 하락이었다(이데일리).</li><li>코스닥: 전 거래일 707.27에서 695.84(-1.62%)로 시작해 장중 690.31까지 밀렸다. 오전 9시 10분 694.53(-1.80%), 외국인 356억원, 기관 55억원 순매도, 개인 419억원 순매수다(이데일리).</li><li>비트코인: 8일 오전 9시 30분 코인마켓캡 기준 4만 7,413달러로 전날보다 2.05% 올랐고, 빗썸 기준 6,380만 1,000원이다. 일주일 전보다 20%, 연초보다 46% 낮다. 공포탐욕지수는 7로 극단적 공포 구간이다(뉴스1). 미국 비트코인 현물 ETF는 지난주 약 18억 달러 순유출이었다(바이낸스 리서치 인용, 뉴스1).</li></ul>
<h2>FOMC: 인상 폭보다 점도표</h2><ul><li>일정: 8~9일(현지) 회의, 한국시간 10일 오전 4시 결정과 경제전망 발표(시대신문, 뉴스1).</li><li>전망: 현행 3.75~4.00%에서 4.00~4.25%로 0.25%포인트 인상이 우세하다. 시카고상품거래소 페드워치는 8일 기준 그 확률을 94.6%로 반영했다(뉴스1).</li><li>설문: FT와 시카고대 부스경영대학원 설문에서 응답자 84%가 0.25%포인트 인상을 예상했고, 40% 이상은 이번 회의에서 0.50%포인트 인상이 필요하다고 답했다(파이낸셜뉴스).</li><li>변수: 10일 발표되는 미 11월 소비자물가지수(CPI)와 연준 위원들의 점도표가 추가 긴축 여부를 가를 것으로 본다(시대신문). 케빈 워시 연준 의장의 기자회견 발언도 주목 대상이다(연합뉴스).</li></ul>
<h2>국내 정치</h2><ul><li>민주당: 조희대 대법원장 탄핵소추안을 8일 오후 2시 의원총회에서 논의한다. 9일 정기국회 종료 뒤 임시회를 열어 이달 안에 처리한다는 방침이다(연합뉴스, 서울신문 보도 종합).</li><li>절차: 국회법상 소추안은 보고 24시간 이후 72시간 이내에 표결해야 하고, 표결하지 않으면 자동 폐기된다(연합뉴스, 서울신문 설명).</li><li>일정은 엇갈린다: 매일경제는 이르면 15일, 서울신문은 22일과 29일 본회의 안이 거론된다고 전했다.</li><li>소추안 원문은 공개되지 않았고 위 내용은 보도된 범위다.</li></ul>
<h2>사회: 철도 노사 본교섭</h2><ul><li>8일: 전국철도노조가 낮 12시 40분 코레일 서울본부 앞에서 결의대회를 연 뒤 오후 1시부터 본교섭에 들어간다(YTN).</li><li>10일 오전 9시: 노조가 무기한 총파업을 예고했다. 요구는 안전인력 충원과 승진·보상체계 개편 등이다(머니투데이).</li><li>정부 대비: 국토교통부는 9일 비상수송대책 점검회의를 열고, 고속열차 운행률을 평시의 75% 이상으로 유지한다는 목표를 제시했다. 코레일은 75.2%까지 가능하다고 본다(머니투데이).</li><li>머니투데이는 노사가 8일과 9일 본교섭을 이어가지만 합의 가능성은 높지 않다고 전했다.</li></ul>
<h2>오늘 일정</h2><ul><li>8일(화) 낮 12시 40분 철도노조 결의대회, 오후 1시 철도 본교섭, 오후 2시 민주당 의원총회.</li><li>8일(현지) 미 연준 FOMC 개막.</li><li>9일(수) 정기국회 종료, 국토부 철도 비상수송대책 점검회의.</li><li>10일(목) 오전 4시 연준 결정(한국시간), 미 11월 CPI 발표, 오전 9시 철도 총파업 예고 시각.</li></ul>
<h2>확인 필요</h2><ul><li>코스피·코스닥 수치는 오전 장 초반 기준이며 장중에 계속 바뀐다. 마감 수치는 별도 기사에서 확인한다.</li><li>테슬라와 스페이스X 합병 협상 결렬은 연합뉴스·한국경제 보도를 따랐고, 양사 공식 발표 원문은 열람하지 못했다.</li><li>연준 인상은 전망이며 결정이 아니다. 결과는 한국시간 10일 새벽에 나온다.</li><li>철도 파업 돌입 여부는 8일과 9일 교섭 결과에 따라 바뀐다.</li></ul>
<h2>출처</h2><ol><li><a href="https://www.yna.co.kr/view/AKR20261208010751072" rel="noopener" target="_blank">연합뉴스 「뉴욕증시, 기술주 약세에 일제히 하락…테슬라 10.4%↓(종합)」</a>(8일 07:14)</li><li><a href="https://www.hankyung.com/article/202612085336i" rel="noopener" target="_blank">한국경제 「기술주 투매 극단적 수준…"지금이 바닥" 반등 베팅도」</a>(8일 06:48)</li><li><a href="https://www.edaily.co.kr/News/Read?newsId=02050006645676552" rel="noopener" target="_blank">이데일리 「코스피, 美 기술주 쇼크·FOMC 경계에 2%대 급락 출발 후 낙폭 축소」</a>(8일 09:01, 09:29 수정)</li><li><a href="https://www.fnnews.com/news/202612081010129614" rel="noopener" target="_blank">뉴스1(파이낸셜뉴스 게재) 「한숨 돌린 비트코인…연준 금리 결정 앞두고 4.7만달러까지 반등」</a>(8일 10:10)</li><li><a href="https://www.fnnews.com/news/202612080939507041" rel="noopener" target="_blank">파이낸셜뉴스 「경제전문가들, 美 연준 금리 2회 연속 인상 유력」</a>(8일 10:17)</li><li><a href="https://www.sidae.com/article/2026120711064553317" rel="noopener" target="_blank">시대신문 「이틀 앞둔 연준 금리 발표…추가 긴축 예고」</a>(8일 04:30)</li><li><a href="https://www.ytn.co.kr/_ln/0102_202612080000093140" rel="noopener" target="_blank">YTN 「철도 노사, 오늘부터 본교섭...쟁점 이견 여전」</a>(8일), <a href="https://www.mt.co.kr/estate/2026/12/08/2026120810105156666" rel="noopener" target="_blank">머니투데이 「철도노조 파업 하루 앞두고… 국토부, 비상수송대책 최종 점검」</a>(8일 10:36 수정)</li><li>국내 정치 항목은 연합뉴스, 서울신문, 매일경제 보도를 8일 08:36에 열람해 정리한 <a href="2026-12-08-politics-chief-justice-impeachment-procedure-dates-ko.html">같은 날 허브 기사</a>를 따랐다.</li></ol><p class="meta">썸네일(og 이미지): 자체 제작 3D 렌더(Three.js(MIT 라이선스), 외부 이미지 소스 없음)</p></main><footer>Macro Research Hub</footer></body></html>'''
fn='2026-12-08-morning-briefing-ko.html'
open(fn,'w',encoding='utf-8').write(head+body)
a=dict(slug='2026-12-08-morning-briefing',title=title,lead=lead,category='Daily News Briefing',read='4분')
ki=open('assets/data/knowledge-items.js',encoding='utf-8').read()
tid='report-2026-12-07-morning-briefing'; rid='report-2026-12-08-morning-briefing'
if rid not in ki:
    p,o=clone_entry(ki,tid,a); o=build_daily.entry(o,a,fn)
    o.update(date='2026.12.08',tag='2026.12.08 발행'); o['publication_urls']={'ko':fn}; o['available_languages']=['ko']
    ki=ki[:p]+json.dumps(o,ensure_ascii=False)+',\n'+ki[p:]
    open('assets/data/knowledge-items.js','w',encoding='utf-8').write(ki)
raw=open('assets/data/section-catalog.json',encoding='utf-8').read(); c=json.loads(raw)
if not any(x['id']==rid for x in c['rows']):
    r=[x for x in c['rows'] if x['id']==tid][0]; n=build_daily.entry(dict(r),a,fn); n.update(date='2026.12.08',tag='2026.12.08 발행'); n['available_languages']=['ko']; n['publication_urls']={'ko':fn}
    c['rows'].append(n)
    open('assets/data/section-catalog.json','w',encoding='utf-8').write(json.dumps(c,ensure_ascii=False,indent=None)+('\n' if raw.endswith('\n') else ''))
print('built',fn)
