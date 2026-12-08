import sys,re,html,json; sys.path.insert(0,'scripts')
import build_daily
from build_daily import clone_entry
E=html.escape
t=open('2026-12-08-morning-briefing-ko.html',encoding='utf-8').read()
head=t[:t.index('<body')]
title='12월 9일 아침 브리핑: 美 기술주 반등에 다우 0.63% 상승, FOMC 결정과 정기국회 마지막 날이 겹친 수요일'
lead='8일 뉴욕 증시는 마이크로소프트를 앞세운 기술주 강세에 3거래일 만에 반등했다. 9일은 미 연준이 올해 마지막 기준금리를 결정하고(한국시간 10일 오전 4시), 정기국회가 마지막 날을 맞으며, 철도 총파업이 하루 앞으로 다가온다.'
head=re.sub(r'<title>.*?</title>',f'<title>{E(title)} | DailyShot</title>',head,count=1,flags=re.S)
for pat in [r'(<meta name="description" content=")[^"]*',r'(<meta property="og:description" content=")[^"]*',r'(<meta name="twitter:description" content=")[^"]*']:
    head=re.sub(pat,lambda m:m.group(1)+E(lead),head)
for pat in [r'(<meta property="og:title" content=")[^"]*',r'(<meta name="twitter:title" content=")[^"]*']:
    head=re.sub(pat,lambda m:m.group(1)+E(title),head)
head=re.sub(r'(article:published_time" content=")[^"]*',r'\g<1>2026-12-09T07:00:00+09:00',head)
head=head.replace('2026-12-08-morning-briefing-ko.html','2026-12-09-morning-briefing-ko.html')
head=head.replace('og-20261208-morning-briefing.jpg','og-20261209-morning-briefing.jpg')
body=f'''<body class="compact-reading"><header><b>DAILYSHOT MACRO RESEARCH</b><a href="./?lang=ko">매거진 홈</a></header><main><p class="meta">2026.12.09 · <a href="section.html?desk=briefing&lang=ko">Daily News Briefing</a> · DailyShot</p><h1>{E(title)}</h1><p class="lead">{E(lead)}</p>
<h2>오늘의 3줄 요약</h2><ul><li>8일(현지) 뉴욕 증시는 다우 +0.63%, S&amp;P500 +0.48%, 나스닥 +0.84%로 3거래일 만에 반등했다. 마이크로소프트가 3.99% 올랐다(연합뉴스, 뉴스투데이).</li><li>미 연준은 9일(현지) 올해 마지막 FOMC에서 기준금리를 결정하고 한국시간 10일 오전 4시에 결과를 낸다. 시장은 0.25%포인트 인상을 높게 본다(경북매일).</li><li>정기국회가 9일 마지막 날을 맞고, 철도노조 총파업은 10일 오전 9시로 하루 앞이다. 한국은행은 8시에 3분기 국민소득 잠정치를 낸다(뉴스1, 연합뉴스, 뉴스투데이).</li></ul>
<h2>오늘의 톱: 美 기술주 반등, 그 안의 엇갈림</h2><ul><li>지수: 8일(현지) 다우존스30 50,738.80(+318.19, +0.63%), S&amp;P500 7,257.08(+34.54, +0.48%), 나스닥종합 24,026.11(+200.07, +0.84%)(연합뉴스).</li><li>대형 기술주: 마이크로소프트 +3.99%, 아마존닷컴 +1.63%, 메타 +1.54%, 애플 +1.31%가 올랐고 알파벳A는 -1.11%였다(뉴스투데이).</li><li>반도체: 엔비디아 -0.77%, AMD -2.27%, 마이크론 -1.91%, TSMC ADR -0.93%이 내렸고 SK하이닉스 ADR +2.47%, 브로드컴 +0.59%는 올랐다. 필라델피아 반도체지수는 0.65% 내린 8,933.82다(뉴스투데이).</li><li>테슬라와 스페이스X: 합병 협상 결렬 다음 날 테슬라는 -0.93%, 스페이스X는 +5.40%로 엇갈렸다(뉴스투데이). 세마포르는 협상이 지난주까지 진행 중이었고 재개될 수 있다고 전했다(CNBC 인용).</li><li>그 외: 광고 기술 기업 앱러빈 +11.40%, 크라우드스트라이크 +4.79%, 팔란티어 +3.86%, 델 +2.36%가 올랐다(뉴스투데이).</li></ul>
<h2>시장</h2><ul><li>코스피: 8일 5,328.41로 2.00% 올라 마감했다. LG에너지솔루션이 7.95% 뛰었고 원·달러 환율은 1,314.4원이었다(머니투데이).</li><li>국내 9일 장은 미 증시 반등과 FOMC 경계감이 겹친 상태로 출발한다. 개장 전 기준 해외 변수는 연준 결정과 미 11월 CPI(10일 발표)다.</li><li>엔비디아: 미 증권거래위원회(SEC)에 분기보고서를 연장 시한인 9일까지 제출할 수 있을 것으로 세마포르가 전했다. 장중 보합권에서 마감은 -0.77%였다(경북매일, 뉴스투데이).</li></ul>
<h2>FOMC: 결정일</h2><ul><li>일정: 8~9일(현지) 회의, 한국시간 10일 오전 4시 결정과 경제전망 발표(뉴스1, 시대신문).</li><li>전망: 현행 3.75~4.00%에서 0.25%포인트 인상이 우세하다. 시카고상품거래소 페드워치는 8일 기준 그 확률을 94.6%로 반영했다(뉴스1).</li><li>주목점: 케빈 워시 연준 의장의 기자회견에서 내년 금리 경로 단서가 나올지다(경북매일).</li><li>변수: 10일 발표되는 미 11월 소비자물가지수(CPI)와 점도표가 추가 긴축 여부를 가를 것으로 본다(시대신문).</li></ul>
<h2>국내</h2><ul><li>정기국회: 9일 마지막 날로 본회의와 상임위 일정이 잡혀 있다(뉴스1).</li><li>철도: 전국철도노조가 10일 오전 9시 무기한 총파업을 예고했다. 노사는 8일과 9일 본교섭을 이어가고 국토교통부는 고속열차 운행률 75% 이상 유지를 목표로 비상수송대책을 점검한다(연합뉴스, 머니투데이).</li><li>경제 일정: 재정경제부는 9시 비상경제장관회의와 3차 기업투자·혁신 지원방안 발표, 10시 대외경제장관회의를 연다. 한국은행은 8시 3분기 국민소득 잠정치, 아시아개발은행은 9시 2026년 아시아경제전망 보충전망을 낸다(뉴스투데이).</li></ul>
<h2>해외 일정</h2><ul><li>미 하원은 9일 셧다운 방지용 임시예산안 표결을 진행한다. 시한은 11일이고 상원 여야 이견이 남아 있다(로이터통신, 뉴스투데이 인용).</li><li>미 연준 결정은 한국시간 10일 오전 4시, 미 11월 CPI는 10일 발표다.</li></ul>
<h2>오늘 일정</h2><ul><li>9일(수) 08시 한은 3분기 국민소득(잠정), 09시 비상경제장관회의·기업투자 지원방안(3차), 10시 대외경제장관회의.</li><li>9일(수) 정기국회 마지막 날, 철도 노사 본교섭 이틀째.</li><li>9일(현지) 미 FOMC 결정, 미 하원 임시예산안 표결.</li><li>10일(목) 오전 4시 연준 결정(한국시간), 오전 9시 철도 총파업 예고 시각, 미 11월 CPI.</li></ul>
<h2>확인 필요</h2><ul><li>연준 인상은 전망이며 결정이 아니다. 결과는 한국시간 10일 새벽에 나온다.</li><li>테슬라와 스페이스X 협상 재개 가능성은 세마포르 보도이고 양사 공식 발표 원문은 열람하지 못했다.</li><li>철도 파업 돌입 여부는 9일 교섭 결과에 따라 바뀐다.</li><li>코스피·환율 수치는 8일 마감 기준이며 9일 장중에 계속 바뀐다.</li></ul>
<h2>출처</h2><ol><li><a href="https://www.yna.co.kr/view/AKR20261209010100072" rel="noopener" target="_blank">연합뉴스 「뉴욕증시, 기술주 강세에 일제히 상승…나스닥 0.8%↑」</a>(9일 06:24), <a href="https://stock.mk.co.kr/news/view/1213816" rel="noopener" target="_blank">같은 보도(매일경제 증권 게재)</a></li><li><a href="https://www.news2day.co.kr/article/20261208500122" rel="noopener" target="_blank">뉴스투데이 「[N2 모닝 경제 브리핑-12월 9일] 美 증시, 3대 지수 동반 상승…반도체주 약세에 상승폭 제한」</a>(9일 06:32)</li><li><a href="https://www.kbmaeil.com/article/20261209500007" rel="noopener" target="_blank">경북매일 「뉴욕증시, AI주 저가 매수에 반등…다우 0.26%↑」</a>(9일, 장중 기사)</li><li><a href="https://www.cnbc.com/2026/12/08/stocks-moving-the-most-today-live-updates.html" rel="noopener" target="_blank">CNBC 「Stocks moving the most today: Live updates」</a>(8일)</li><li><a href="https://www.mt.co.kr/stock/2026/12/08/2026120815252393399" rel="noopener" target="_blank">머니투데이 코스피 8일 마감 보도</a>(8일)</li><li><a href="https://www.fnnews.com/news/202612090503278477" rel="noopener" target="_blank">뉴스1(파이낸셜뉴스 게재) 9일 국회 일정 보도</a>(9일)</li><li><a href="https://www.yna.co.kr/view/AKR20261208148351063" rel="noopener" target="_blank">연합뉴스 철도 노사 교섭·파업 관련 보도</a>(8일), <a href="https://www.mt.co.kr/estate/2026/12/08/2026120810105156666" rel="noopener" target="_blank">머니투데이 「철도노조 파업 하루 앞두고… 국토부, 비상수송대책 최종 점검」</a>(8일)</li><li>FOMC 전망 확률과 CPI 일정은 8일 열람한 뉴스1·시대신문 보도를 따랐다. 정리는 <a href="2026-12-08-morning-briefing-ko.html">8일 브리핑</a>에 있다.</li></ol><p class="meta">썸네일(og 이미지): 자체 제작 3D 렌더(Three.js(MIT 라이선스), 외부 이미지 소스 없음)</p></main><footer>Macro Research Hub</footer></body></html>'''
fn='2026-12-09-morning-briefing-ko.html'
open(fn,'w',encoding='utf-8').write(head+body)
a=dict(slug='2026-12-09-morning-briefing',title=title,lead=lead,category='Daily News Briefing',read='4분')
ki=open('assets/data/knowledge-items.js',encoding='utf-8').read()
tid='report-2026-12-08-morning-briefing'; rid='report-2026-12-09-morning-briefing'
if rid not in ki:
    p,o=clone_entry(ki,tid,a); o=build_daily.entry(o,a,fn)
    o.update(date='2026.12.09',tag='2026.12.09 발행'); o['publication_urls']={'ko':fn}; o['available_languages']=['ko']
    ki=ki[:p]+json.dumps(o,ensure_ascii=False)+',\n'+ki[p:]
    open('assets/data/knowledge-items.js','w',encoding='utf-8').write(ki)
raw=open('assets/data/section-catalog.json',encoding='utf-8').read(); c=json.loads(raw)
if not any(x['id']==rid for x in c['rows']):
    r=[x for x in c['rows'] if x['id']==tid][0]; n=build_daily.entry(dict(r),a,fn); n.update(date='2026.12.09',tag='2026.12.09 발행'); n['available_languages']=['ko']; n['publication_urls']={'ko':fn}
    c['rows'].append(n)
    open('assets/data/section-catalog.json','w',encoding='utf-8').write(json.dumps(c,ensure_ascii=False,indent=None)+('\n' if raw.endswith('\n') else ''))
print('built',fn)
