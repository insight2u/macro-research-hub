import sys,json; sys.path.insert(0,'scripts')
import build_daily as B
A=dict(slug='2026-12-06-economy-kospi-crash-conditions-openai-fed-nvidia',desk='economy',category='경제 체온계',read='6분',
title='코스피 5% 급락의 조건들: 오픈AI 보도와 금리 인상 논의, 엔비디아 청문회가 겹친 하루',
lead='12월 4일 코스피는 5.01% 내린 5,241.55에 마감했고 코스닥은 5.92% 급락했다. 장중 월스트리트저널의 오픈AI 매출 정체 보도가 알려졌지만, 이날 하락은 보도 하나가 아니라 미국 금리 인상 논의와 엔비디아 수출통제 청문회라는 조건 위에서 나왔다.',
importance='급락의 이유를 하나로 단정하면 다음 움직임도 잘못 읽기 쉽다. 이날 시장에는 매출 정체 보도, 50bp 인상 주장, 수출통제 청문회라는 세 가지 재료가 동시에 있었다. 무엇이 확인된 사실이고 무엇이 발언자의 해석인지 나눠 보면 이번 주 연준 결정(한국시간 10일 새벽)을 앞둔 시장을 읽는 기준이 선다.',
body=[
('h','무슨 일이 있었나: 12월 4일 장의 기록'),
('p','한국경제 집계에 따르면 4일 코스피는 전일 대비 276.72포인트(5.01%) 내린 5,241.55에 마감했다. 지수는 1.83% 오른 5,619.51로 출발해 오전 11시께 5,682.55까지 올랐다가 11시 44분께 하락으로 돌아섰고, 오후 3시 2분께 5,226.87까지 밀렸다. 장중 고점과 저점의 차이는 455.68포인트다.'),
('p','오후 2시 13분 코스닥시장, 오후 2시 43분 유가증권시장에서 잇달아 매도 사이드카가 발동됐다. 코스닥은 44.74포인트(5.92%) 내린 711.39에 마쳤다. 유가증권시장에서 외국인은 1조 3,378억 원어치를 순매도했고 기관과 개인은 각각 2,487억 원, 2,176억 원어치를 순매수했다.'),
('h','촉발 보도: 월스트리트저널의 오픈AI 매출 기사'),
('p','월스트리트저널은 현지 3일, 복수의 소식통을 인용해 오픈AI의 매출 성장이 최근 두 달간 정체됐다고 보도했고 연합뉴스가 이를 전했다. 소식통들에 따르면 11월 말 기준 연환산 매출은 500억 달러(약 66조 1,000억 원)로 9월 말과 거의 비슷한 수준이고, 소식통 한 명은 분기 내부 전망치보다 20%가량 낮다고 전했다. 소식통들은 최신 모델 GPT-6.2의 부진한 출시를 꼽았고, 개인과 기업 사용자 모두 회사 기대만큼 지출을 늘리지 않았다고 말했다.'),
('p','연환산 매출은 한 달치 실적을 12배 해 추정하는 방식이다. 두 달 연속 비슷한 수치가 나왔다는 사실과 별개로, 이 방식만으로 매출 방향을 단정하기는 이르다. 오픈AI 대변인은 성명에서 "우리는 이 기술의 경제적 잠재력을 실현하는 초기 단계에 있다"며 "광고 사업이 빠르게 성장하고 있고 사이버 보안 같은 분야에서 상당한 새로운 상업적 기회를 열고 있다"고 밝혔다. 사라 프라이어 최고재무책임자는 지난달 10일 인터뷰에서 3분기 연환산 매출이 500억 달러에 가깝다며 기업 부문이 분기 대비 2배로 커졌다고 말했다. 회사는 3분기 말 대차대조표상 현금이 1,300억 달러를 넘는다고 밝혔다.'),
('p','같은 보도에서 오픈AI는 2020년대 말까지 약 7,500억 달러의 컴퓨팅 약정을 맺은 것으로 전해졌고, 최근 조달에서 기업가치는 1조 2,500억 달러로 평가됐다. 컴퓨팅 약정 규모와 현재 매출 규모의 간극이 시장이 예민하게 반응한 배경이다.'),
('h','조건 하나: 금리 인상 논의'),
('p','연준의 크리스토퍼 월러 이사는 11월 18일 CNBC 인터뷰에서 "인플레이션이 잘못된 방향으로 가고 있으며 확산하고 있다"며 12월 연방공개시장위원회(FOMC, 현지 8~9일)에서 기준금리를 50bp 올리는 방안을 요구했다. 최근 3개월 인플레이션이 연 환산 기준 3.5% 부근으로 목표치 2%를 크게 웃돈다는 것이 근거였다. 반면 존 윌리엄스 뉴욕 연방준비은행 총재는 "50bp와 같은 극단적 조치가 필요한 상황은 아니다"라고 다른 입장을 냈다.'),
('p','CMC마켓츠에 따르면 시장은 이번 FOMC에서 25bp 인상(4.0~4.25%)을 예상하고 선물 시장은 2027년 추가 인상 2~3회를 반영한다. 11월 소비자물가는 같은 주 목요일에 나온다. 연준 결정은 한국시간 10일 새벽이다.'),
('h','조건 둘: 엔비디아 수출통제 청문회'),
('p','로이터통신에 따르면 미국 의회는 엔비디아의 AI 반도체 중국 우회 반출 의혹 조사를 상무부로 확대하고 있다. 젠슨 황 엔비디아 최고경영자는 현지 3일 상원 공개 청문회에서 의혹의 핵심인 싱가포르 기업 메가스피드가 제품 점검에 협조하지 않아 출하를 중단했다고 설명했고, 서면 증언에서는 수출통제 정책 결정은 미국 정부의 몫이라고 밝혔다. 하워드 러트닉 상무장관은 오는 17일 상원 은행위원회에 공개 증언대에 선다.'),
('p','청문회와 명단 등재는 진행 중인 절차다. 의회 조사가 어떤 결론과 추가 규제로 이어질지는 정해지지 않았다.'),
('h','방송에서 나온 해석: 발언자별로 정리'),
('p','연합뉴스경제TV 인포맥스라이브(12월 4일 방송)에 출연한 김열매 연구원은 장 막판 급락에 오픈AI 보도가 작용했다고 보면서도 "바닥은 알 수 없다"고 말했다. 그는 오픈AI의 현금 규모를 들어 당장의 자금난은 아니라고 보면서도, AI 산업이 오픈AI와 앤트로픽 두 회사의 부채와 외부 자금 위에 쌓여 있다는 불안이 시장에 깔려 있다고 진단했다. 금리를 올리지 않으면 AI 관련 부채는 버틸 수 있지만 인상 국면에서는 채권시장이 문제가 될 수 있다고 했고, 매매를 줄이고 시장과 거리를 두는 편이 낫다는 의견을 냈다.'),
('p','파이낸셜뉴스 유튜브에 공개된 오건영 신한 프리미어 패스파인더 단장의 통합본 강연에서 오 단장은 지금 시장의 프레임을 "성장 기대는 꺾이는데 금리는 높은 채로 유지되는 상태"라고 정리했다. 그는 유동성 축소 요인으로 중동 국부펀드의 자산 매도 가능성, 엔비디아 신임 최고재무책임자의 금융지원 보수화 우려, 한국·미국·일본의 금리 인상 논의를 들었다. 또 레버리지를 쓰는 투자자는 유동성이 조이면 좋은 자산도 팔아야 하기 때문에 이유 없는 동반 하락이 생긴다고 설명했다. 다만 이번 하락은 은행 시스템 붕괴로 가는 2008년과는 다르며, 닷컴버블처럼 금융위기가 아닌 조정도 가능하다고 봤다.'),
('h','하락장을 읽는 세 가지 프레임'),
('p','급락의 성격은 보통 세 가지로 나눠 본다. 은행 시스템이 흔들리는 금융위기형, 높아진 기대가 꺾이는 기대 조정형(닷컴버블이 대표 사례), 빚을 낸 투자자들의 청산이 연쇄되는 유동성 압박형이다. 위 두 발언자의 해석을 종합하면 지금은 기대 조정형과 유동성 압박형이 겹친 모양에 가깝고, 어느 쪽으로 기우는지는 이번 주 연준 결정과 물가 지표가 가를 변수다. 원인을 하나로 단정할 단계는 아니다.'),
('h','AI 기업을 볼 때 바뀐 기준'),
('p','두 발언자가 공통으로 짚은 대목은 평가 기준의 이동이다. 투자 발표의 규모보다 현금흐름과 실제 매출, 부채 구조를 먼저 보는 옥석 가리기가 시작됐다는 것이다. 오픈AI 보도에 시장이 민감하게 반응한 것 자체가 그 신호다.'),
('h','독자를 위한 일반 원칙'),
('ul',['변동성이 큰 구간에서는 매매 횟수를 줄이고 시장과 거리를 두는 것도 방법이다(김열매의 조언이기도 하다).','한 종목·한 테마에 몰리지 않게 분산한다.','순환매를 쫓기보다 균형 잡힌 포트폴리오를 유지한다(오건영의 연말 조언).','어떤 전문가도 바닥과 천장을 알 수 없다.']),
('p','이 글은 투자 권유가 아니다. 인용한 전망과 조언은 각 발언자의 의견이다.')],
sources=[('한국경제, 코스피 5.01% 하락한 5241.55 마감…양 시장 매도 사이드카 (2026.12.04)','https://www.hankyung.com/article/2026120401906'),
('연합뉴스, WSJ "오픈AI 성장 정체…4분기 매출, 내부 목표 20% 미달" (2026.12.04)','https://www.yna.co.kr/view/AKR20261204106000009'),
('노컷뉴스, 美연준 월러 이사, 12월에 기준금리 50bp 빅스텝 언급 (2026.11.19)','https://www.nocutnews.co.kr/news/6609145'),
('포커스타임즈, 美 의회, 엔비디아 넘어 상무부로 조사 확대…러트닉 17일 증언 (2026.12.05, 로이터 인용)','https://focustimes.co.kr/View.aspx?No=4344985'),
('CMC마켓츠, The Week Ahead: Fed meeting, US CPI, Broadcom earnings (2026.12.04)','https://www.cmcmarkets.com/en-gb/news-and-analysis/the-week-ahead-fed-meeting-us-cpi-broadcom-earnings'),
('연합뉴스경제TV 인포맥스라이브, 지금은 시장을 잠시 떠나있어야 할 때 입니다 (김열매) 2026.12.04 방송','https://www.youtube.com/watch?v=eV6BykuAgh4'),
('파이낸셜뉴스, [통합본] "돈이 넘치던 시대는 끝났다" 2027년 시장을 덮칠 무서운 암초들 (오건영 단장)','https://www.youtube.com/watch?v=lF4myOPYaJ4')],
note='방송 인용은 방송일과 발언자를 기준으로 정리했다.')
tpl=open('2026-12-05-economy-kospi-crash-openai-sidecar-ko.html',encoding='utf-8').read()
fn=B.page(A,tpl)
h=open(fn,encoding='utf-8').read()
NB='https://insight2u.github.io/macro-research-hub/assets/graphics/daily-neutral-banner.png'
import re
h=re.sub(r'(og:image[^>]*content=")[^"]*',r'\g<1>'+NB,h)
h=re.sub(r'(twitter:image" content=")[^"]*',r'\g<1>'+NB,h)
url='https://insight2u.github.io/macro-research-hub/'+fn
import urllib.parse
eu=urllib.parse.quote(url,safe='')
sns=('<aside class="sns-copy" style="padding:18px;background:#f6f3ed;border-top:2px solid #b48845;margin:20px 0;font-size:14px">'
'<h2 style="border:0;margin:0;padding:0;font-size:16px">SNS 한 줄 카피</h2>'
'<p style="margin:6px 0">코스피가 하루 5% 급락한 12월 4일, 시장에는 오픈AI 보도만 있던 게 아니었습니다. 금리 인상 논의와 엔비디아 청문회, 세 가지 조건을 나눠 봤습니다.</p>'
f'<p style="margin:6px 0"><a href="https://www.facebook.com/sharer/sharer.php?u={eu}" target="_blank" rel="noopener">페이스북에 공유</a> · <a href="{url}" onclick="if(navigator.clipboard){{navigator.clipboard.writeText(this.href);this.textContent=\'복사됨\';return false}}">링크 복사</a></p></aside>')
hero=f'<figure><img class="hero" referrerpolicy="no-referrer" src="{NB}" alt="DailyShot 대표 이미지"></figure>'
vids=('<h2>인용한 방송</h2>'
'<div class="video-embed" style="position:relative;padding-bottom:56.25%;height:0;margin:16px 0"><iframe src="https://www.youtube.com/embed/eV6BykuAgh4" title="지금은 시장을 잠시 떠나있어야 할 때 입니다 (김열매) | 인포맥스라이브 2026년 12월 4일 방송" style="position:absolute;inset:0;width:100%;height:100%" frameborder="0" allowfullscreen></iframe></div>'
'<div class="video-embed" style="position:relative;padding-bottom:56.25%;height:0;margin:16px 0"><iframe src="https://www.youtube.com/embed/lF4myOPYaJ4" title="[통합본] 돈이 넘치던 시대는 끝났다 2027년 시장을 덮칠 무서운 암초들 (오건영 단장)" style="position:absolute;inset:0;width:100%;height:100%" frameborder="0" allowfullscreen></iframe></div>')
h=h.replace('<aside class="reader-importance">',sns+hero+'<aside class="reader-importance">',1)
h=h.replace('<h2>출처</h2>',vids+'<h2>출처</h2>',1)
open(fn,'w',encoding='utf-8').write(h)
rid='report-'+A['slug']
ki=open('assets/data/knowledge-items.js',encoding='utf-8').read()
if rid not in ki:
    p,o=B.clone_entry(ki,'report-2026-12-06-economy-broadcom-q4-preview-ai-guidance',A); o=B.entry(o,A,fn); o['available_languages']=['ko']
    ki=ki[:p]+json.dumps(o,ensure_ascii=False)+',\n'+ki[p:]
    open('assets/data/knowledge-items.js','w',encoding='utf-8').write(ki)
raw=open('assets/data/section-catalog.json',encoding='utf-8').read(); c=json.loads(raw)
if not any(r['id']==rid for r in c['rows']):
    t=[r for r in c['rows'] if r['id']=='report-2026-12-06-economy-broadcom-q4-preview-ai-guidance'][0]
    o=B.entry(dict(t),A,fn); o['section']='economy'; o['available_languages']=['ko']
    o['local']={'ko':{'title':A['title'],'summary':A['lead']}}; o['urls']={'ko':fn}
    c['rows'].append(o)
    open('assets/data/section-catalog.json','w',encoding='utf-8').write(json.dumps(c,ensure_ascii=False,indent=None)+('\n' if raw.endswith('\n') else ''))
print('built',fn)
