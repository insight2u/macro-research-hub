import sys,re,html,json; sys.path.insert(0,'scripts')
from build_daily import entry,clone_entry
E=html.escape
t=open('2026-12-04-morning-briefing-ko.html',encoding='utf-8').read()
head=t[:t.index('<body')]
title='12월 5일 아침 브리핑 — 미국 AI주 급락, 필라델피아 반도체 6.4% 하락'
lead='12월 4일 한국 증시 마감 기준. 코스피 5,241.55(-5.01%), 코스닥 711.39(-5.92%). 미국 증시는 한국시간 5일 오전 6시에 4일 장을 마감했다. 다우 50,760.79(-0.77%), S&P500 7,297.07(-1.47%), 나스닥 24,186.78(-2.37%), VIX 21.80(+18.09%), 필라델피아 반도체지수 -6.4%(연합인포맥스·파이낸셜뉴스, 5일 06:52 KST 확인).'
head=re.sub(r'<title>.*?</title>',f'<title>{E(title)} | DailyShot</title>',head,count=1,flags=re.S)
for pat in [r'(<meta name="description" content=")[^"]*',r'(<meta property="og:description" content=")[^"]*']:
    head=re.sub(pat,lambda m:m.group(1)+E(lead),head)
head=re.sub(r'(<meta property="og:title" content=")[^"]*',lambda m:m.group(1)+E(title),head)
head=re.sub(r'(article:published_time" content=")[^"]*',r'\g<1>2026-12-05T07:00:00+09:00',head)
head=re.sub(r'(<meta property="og:url" content=")[^"]*',lambda m:m.group(1)+'https://insight2u.github.io/macro-research-hub/2026-12-05-morning-briefing-ko.html',head)
body=f'''<body class="compact-reading"><header><b>DAILYSHOT MACRO RESEARCH</b><a href="./?lang=ko">매거진 홈</a></header><main><p class="meta">2026.12.05 · <a href="section.html?desk=briefing&lang=ko">Daily News Briefing</a> · DailyShot</p><h1>{E(title)}</h1><h2>시장</h2><p class="lead">{E(lead)}</p>
<p>사실: 4일 한국 증시는 월스트리트저널의 오픈AI 매출 정체 보도로 급락했고 양 시장에 매도 사이드카가 발동됐다(연합뉴스). 4일 미국 증시에서는 엔비디아가 7.81% 내린 138.81달러, AMD가 8.01%, 브로드컴이 7.82% 하락했다. 엔비디아는 분기 보고서(10-Q) 제출을 연기했다고 세마포를 인용해 파이낸셜뉴스가 전했다. 한국 지수·환율은 12월 4일 마감 수치를 그대로 쓴다.</p>
<h2>국내 정치</h2><p>더불어민주당은 정기국회 마지막 날인 9일 의원총회에서 조희대 대법원장 탄핵소추안을 소속 의원들에게 보고할 예정이다. 소추안은 260쪽 안팎이다(뉴시스, 이투데이). 민주당은 이를 사법부 전체가 아닌 대법원장 개인의 위헌·위법 행위에 대한 책임을 묻는 것이라고 설명한다(이투데이). 국민의힘은 삼권분립을 내세워 탄핵 중단과 대통령 재판 재개를 요구하고 있다(이투데이). 이르면 15일 본회의 처리가 거론되지만 구체적 일정은 의원총회 이후에 가려진다(연합뉴스, 4일 보도).</p>
<h2>외신종합</h2><p>뉴욕증시는 AI·반도체주 약세 속에 3대 지수가 모두 내렸다. 나스닥100은 2.59% 하락한 26,895.39였다. 오픈AI 매출 부진 보도 속에 네오클라우드 업체 코어위브가 12.23%, 네비우스가 11.49% 떨어졌다. 반도체 3배 레버리지 ETF(SOXL)는 19.78% 폭락했다. 같은 날 앤트로픽은 4.10% 올랐다(파이낸셜뉴스). 연합인포맥스는 미국 고용지표 부진에 따른 추가 금리 인상 경계감 완화에도 AI 투자 수익성 우려와 가상화폐 급락이 위험회피를 키웠다고 전했다.</p>
<h2>오늘 일정</h2><p>5일은 토요일이라 한국 증시는 열리지 않는다. 국회에서는 소통관 기자회견이 예정돼 있다(뉴시스 국회 일정). 이번 주 주요 일정은 9일 민주당 의원총회, 10일 미국 중앙은행(Fed) 기준금리 결정과 11월 소비자물가지수(CPI) 발표다(한국경제).</p>
<h2>확인 필요</h2><ul><li>VIX 21.80은 파이낸셜뉴스 단일 출처이며, 지수 3종과 필라델피아 반도체지수 -6.4%는 두 매체 보도가 일치한다.</li><li>오픈AI 연 환산 매출 500억 달러는 월스트리트저널을 인용한 국내 보도이며 원문은 열람하지 못했다.</li><li>엔비디아 10-Q 연기의 사유는 확인되지 않았다.</li><li>탄핵소추안 발의·표결 시점은 9일 의원총회 이후 확인이 필요하다.</li></ul>
<h2>출처</h2><ol><li>연합뉴스·조선비즈·동아일보·한국경제(한국 증시 마감, 4일), 파이낸셜뉴스 「엔비디아·AI 매도세에 일제히 하락…속슬(SOXL), 19.8%↓」(5일 06:34), 연합인포맥스 「오픈AI·비트코인에 발목 잡힌 연말 랠리…필리 6.4%↓」(5일 06:09), 뉴시스 「與, 내주 조희대 탄핵안 의총 보고」(5일 06:00), 이투데이 「예산 정국 끝나자 조희대 탄핵 전운」(5일 07:00) — 확인 2026-12-05 03:35~07:08 KST. ※ 직접 열람한 기사만 인용했다.</li></ol>
</main><footer>Macro Research Hub</footer></body></html>'''
fn='2026-12-05-morning-briefing-ko.html'
open(fn,'w',encoding='utf-8').write(head+body)
a=dict(slug='2026-12-05-morning-briefing',title=title,lead=lead,category='Daily News Briefing',read='3분')
ki=open('assets/data/knowledge-items.js',encoding='utf-8').read()
tid='report-2026-12-04-morning-briefing'
p,o=clone_entry(ki,tid,a); o=entry(o,a,fn); o['publication_urls']={'ko':fn}; o['available_languages']=['ko']
ki=ki[:p]+json.dumps(o,ensure_ascii=False)+',\n'+ki[p:]
open('assets/data/knowledge-items.js','w',encoding='utf-8').write(ki)
raw=open('assets/data/section-catalog.json',encoding='utf-8').read(); c=json.loads(raw)
r=[x for x in c['rows'] if x['id']==tid][0]; n=entry(dict(r),a,fn); n['available_languages']=['ko']; n['publication_urls']={'ko':fn}
c['rows'].append(n)
open('assets/data/section-catalog.json','w',encoding='utf-8').write(json.dumps(c,ensure_ascii=False,indent=2)+('\n' if raw.endswith('\n') else ''))
