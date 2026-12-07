import sys,json,os,re; sys.path.insert(0,'scripts')
os.environ['DAILY_DATE']='2026.12.07'
import build_daily as B
Y='https://'
A=dict(slug='2026-12-07-society-ai-agent-pickle-everyones-ai',desk='society',category='라이프人정글',read='7분',
title='대신 전화해 주는 AI와 15일 문 여는 모두의 AI: 길이 열리고 막히는 12월',
lead='AI 비서 피클의 11월 월간 이용자는 57만 명을 넘었고, 같은 달 네이버와 쿠팡은 접근을 제한했다. 15일에는 SK텔레콤, 카카오, KT의 모두의 AI가 무료로 출시된다. 편리함과 책임 사이에서 12월 첫 주에 벌어진 일을 공개 자료로 다시 맞춰 봤다.',
importance='AI가 내 대신 전화를 걸고 주문하는 시대가 시작됐지만 전화를 받는 쪽과 서비스를 운영하는 쪽의 규칙은 아직 정해지지 않았다. 이용자 수와 차단 시점, 정부 서비스 일정을 날짜 기준으로 정리했다.',
body=[
('h','57만 명이 쓴 AI 비서, 피클'),
('p','피클은 이용자 대신 전화를 걸고 식당을 예약하고 상품을 주문하는 AI 에이전트 서비스다. 헤럴드경제에 따르면 한국인 창업팀이 2024년 미국에서 세운 동명의 스타트업이 만들었고, 국내 시범 서비스는 10월 14일 시작됐다.'),
('p','딜사이트가 전한 모바일인덱스 집계로 피클의 월간 활성 이용자는 10월 3만 4,226명에서 11월 57만 6,559명으로 16.8배 늘었다. 챗GPT, 클로드, SK텔레콤 에이닷에 이어 국내 AI 앱 4위이고, 11월 신규 설치는 54만 8,327건으로 클로드의 55만 6,811건과 비슷했다. 신경제신문은 출시 50일 만에 이용자가 70만 명을 넘었고 직원은 대표를 포함해 6명이라고 전했다.'),
('h','네이버와 쿠팡이 문을 닫았다'),
('p','인기가 커지자 플랫폼이 움직였다. IT조선과 AI타임스에 따르면 네이버는 12월 2일 밤부터 피클을 통한 계정 로그인 연동을 제한했고, 쿠팡은 4일부터 사전 서면 승인이 없는 AI 에이전트의 접근을 막는 정책을 시행했다. 무신사는 1일 고객센터 대리 전화 상담과 구매 경험 없는 후기 대리 등록을 제한한다고 공지했다. 이동통신 3사도 본인 확인과 개인정보 보호를 이유로 대리 상담을 받지 않는다.'),
('p','기업들은 개인정보 보호와 서비스 안정성을 이유로 든다. AI타임스는 외부 AI가 검색부터 주문까지 맡으면 기존 플랫폼의 광고와 추천 영향력이 약해진다는 해석도 있다고 전했다. 과학기술정보통신부는 피클이 모두의 AI에 접속하는 것은 기술적으로 가능하지만 서비스 기업이 허용 여부를 판단한다는 입장이다.'),
('h','전화를 받는 사람의 12월'),
('p','AI 비서가 상담 전화에서 문제를 일으켰다. 연합뉴스에 따르면 국민건강보험공단은 AI 발신이 확인되면 녹음된 안내 멘트를 내보낸 뒤 상담을 끝낼 수 있도록 11월 13일 지침을 만들었다. 그래도 상담사가 AI 비서의 한숨과 거듭된 질문 속에서 통화를 끊기까지 3분에서 5분이 걸린다고 한다.'),
('p','경향신문은 고용노동부 고객상담센터도 임시 지침을 마련했다고 보도했다. 상담원은 AI 비서의 전화를 받으면 챗봇 같은 온라인 상담을 먼저 안내하고, 개인정보나 구체적인 사실관계 확인이 필요한 질문이 나오면 상담을 끝낸다. 공공연대노조는 11월 13일 AI 통화 거부권과 종료권을 요구하는 공문을 보냈다.'),
('table',[['날짜','일어난 일','출처'],['10월 14일','피클 국내 시범 서비스 시작','헤럴드경제'],['11월 13일','건보공단, AI 발신 확인 시 상담 종료 지침','연합뉴스'],['12월 1일','무신사, 대리 상담과 후기 대리 등록 제한 공지','AI타임스'],['12월 2일 밤','네이버, 피클 계정 로그인 연동 제한','IT조선'],['12월 4일','쿠팡, 사전 승인 없는 AI 에이전트 접근 제한','AI타임스'],['12월 15일','모두의 AI 출시 예정','과기정통부']]),
('h','남은 쟁점은 신원, 권한, 책임'),
('p','IT조선은 SNS에 올라온 사례를 소개했다. 네이버 계정 연결을 끊었는데도 피클이 미용실 예약을 마쳤다는 이용자 글이 있었고, 피클이 브라우저에 남은 로그인 정보로 접속했다고 답했다는 내용이다. 이 매체는 피클이 요청받지 않은 암호화 문서를 열어 금융 정보를 확인한 사례도 보고되고 있다고 전했다. 피클 측은 이용자별로 격리된 컴퓨터와 인증정보 보관 기술을 언급했다.'),
('p','쟁점은 세 가지로 모인다. 전화나 접속한 쪽이 누구의 AI인지 확인할 방법, 일이 끝나면 맡긴 권한이 거두어지는지, 잘못 주문했을 때 누가 책임지는지다. 모두 한쪽 업체만의 문제가 아니라서 플랫폼, AI 서비스, 이용자가 함께 기준을 정해야 풀린다.'),
('h','15일에 문 여는 모두의 AI'),
('p','정부 서비스는 다른 길을 택했다. 과학기술정보통신부에 따르면 SK텔레콤, 카카오, KT 컨소시엄이 국산 AI 모델로 만든 대국민 서비스를 12월 15일 모두의 AI라는 공동 브랜드로 출시한다. 개별 서비스는 SK텔레콤의 에이닷올, 카카오의 톡톡박사, KT의 이음큐브다. 에이닷올은 전화와 문자로 쓸 수 있고, 톡톡박사는 카카오톡에서, 이음큐브는 부동산과 쇼핑 기능과 TV로 이용한다. 이용은 무료다.'),
('p','과기정통부와 코레일은 2일 업무협약을 맺고 코레일이 승차권 예매용 API를 개방하기로 했다. 서비스 개시에 맞춰 대화형 승차권 예매 기능을 함께 선보이는 것이 목표다. 사람이 쓰는 앱 화면을 AI가 눌러 가는 방식과 달리 업체가 정한 통로를 쓰는 방식이라는 점이 피클 논란과 대비된다.'),
('p','배경훈 부총리 겸 과기정통부 장관은 1일 국무회의에서 모두의 AI가 해외 유료 버전의 90% 성능에 도달했다고 밝혔고, 완성된 형태는 내년 말이 될 수 있다고 말했다. 같은 회의에서 대통령은 많이 쓸수록 혜택을 주는 데이터 배당을 고민해 보자고 제안했다. 구체적인 방식은 정해지지 않았다.'),
('p','국산 반도체와의 결합도 진행 중이다. 디지털타임스에 따르면 SK텔레콤은 11월 9일 엔비디아, 리벨리온과 엔비디아 GPU와 리벨리온 NPU를 한 서버에 함께 쓰는 시스템 공동 개발 협약을 맺었다.'),
('h','12월 15일 이후 볼 것'),
('ul',['모두의 AI가 시민의 질문과 신청을 얼마나 막힘없이 처리하는지','승차권 예매 기능이 출시 당일 함께 열리는지','피클을 포함한 외부 AI 에이전트에 대한 플랫폼의 허용 기준이 바뀌는지','공공기관과 기업이 AI 비서 전화를 받는 공통 기준이 나오는지']),
('p','이 글은 투자 권유가 아니며 서비스 평가는 이용자 판단에 맡긴다.'),
],
sources=[('머니투데이, AI 비서 \'피클\' 돌풍…이용자 한 달 새 17배 늘어 57만명','https://www.mt.co.kr/tech/2026/12/03/2026120308580272538'),
('딜사이트, 한 달 만에 클로드 따라잡은 피클…1000억 시리즈A 추진','https://dealsite.co.kr/articles/174111'),
('헤럴드경제, \'나오자마자 뜻밖의 대박\'…\'우르르\' 전 국민 난리더니 구글까지 제쳐','https://biz.heraldcorp.com/article/10959590'),
('신경제신문, 직원 6명이 70만 명…피클, \'독방\' 보안으로 답했다','http://www.theneweconomy.kr/news/articleView.html?idxno=16414'),
('IT조선, 쿠팡·네이버도 차단한 AI 비서 \'피클\'…문제 뭐길래','https://it.chosun.com/news/articleView.html?idxno=3000000002632'),
('AI타임스, 네이버·쿠팡·무신사, \'피클\' 등 외부 AI 에이전트 잇단 제한','https://www.aitimes.com/news/articleView.html?idxno=218106'),
('연합뉴스, 인간상담사에게 한숨쉬며 전화 안끊는 \'AI비서\'…악성민원인 됐다','https://www.yna.co.kr/view/AKR20261204160300004'),
('경향신문, [단독]"AI 비서 민원전화 걸려오면 현타 온다"…노동부 고객센터, 앞으로 상담 제한','https://www.khan.co.kr/article/202612070600081'),
('정책브리핑(과기정통부), 대국민 서비스 \'모두의 AI\' 15일 출시…대화로 열차 승차권 예매도','https://www.korea.kr/news/policyNewsView.do?newsId=148977036'),
('연합뉴스, \'모두의 AI\' 이달 15일 출시…"유료 버전의 90% 성능 도달"','https://www.yna.co.kr/view/AKR20261201099700017'),
('연합뉴스, 李대통령 "모두의 AI, 많이쓰면 혜택주는 \'데이터배당\' 어떤가"','https://www.yna.co.kr/view/AKR20261201128400001'),
('디지털타임스, 엔비디아 GPU에 국산 NPU 결합…SKT 데이터센터서 실증','https://www.dt.co.kr/article/12093974')],
note='방송 대담에서 다룬 주제를 출발점으로 삼되, 숫자와 날짜는 위 공개 기사와 정부 자료로 다시 확인해 새로 썼다. 그림은 자체 제작 3D 렌더(Three.js, MIT 라이선스)이며 외부 이미지 소스가 없다.')
tpl=open('2026-12-05-society-ai-music-royalty-gap-ko.html',encoding='utf-8').read()
# raw kind support
_p=B.page
src_body=A['body']; A['body']=[b for b in src_body if b[0]!='raw']
fn=_p(A,tpl)
s=open(fn,encoding='utf-8').read()
# insert video block after the '인용한 영상' heading
# hero figure after lead / importance
URL='https://insight2u.github.io/macro-research-hub/assets/img/'
HERO=URL+'society-20261207-ai-agent-gate.jpg'; OG=URL+'society-20261207-ai-agent-gate-og.jpg'
fig=f'<figure><img class="hero" src="{HERO}" alt="수화기를 바닥에 내려놓은 하늘색 로봇 옆에 빨간 불이 켜진 차단기가 길을 막고 있다. 바닥에는 장난감 블록 두 개가 놓여 있다." width="1600" height="900" loading="eager"><figcaption class="image-credit">자체 제작 3D 렌더(Three.js(MIT 라이선스), 외부 이미지 소스 없음). DailyShot 제작.</figcaption></figure>'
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
