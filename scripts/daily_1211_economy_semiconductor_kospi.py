import sys; sys.path.insert(0,'scripts')
from mk1211 import *

B3='https://insight2u.github.io/macro-research-hub/assets/img/'
A=dict(slug='2026-12-11-economy-semiconductor-record-kospi-536-plunge',desk='economy',category='경제 체온계',read='7분',
hero_base='',hero_url=B3+'hero-20261211-economy-semiconductor-record-kospi-536-plunge-photo.jpg',og_url=B3+'hero-20261211-economy-semiconductor-record-kospi-536-plunge-photo-og.jpg',
credit='미국 워싱턴 D.C. 연방준비제도 이사회 청사(2010년 자료사진). 사진: <a href="https://commons.wikimedia.org/wiki/File:Eccles_Building_-_north_side.JPG" rel="noopener">AgnosticPreachersKid / Wikimedia Commons</a> · <a href="https://creativecommons.org/licenses/by-sa/3.0/" rel="noopener">CC BY-SA 3.0</a> · 공유용 이미지는 가로로 잘랐다.',
title='반도체 수출은 신기록, 코스피는 5.36% 급락…AI의 돈줄을 보라',
lead='12월 초 수출 377억 달러에도 외국인 2.7조 원 순매도. 연준의 추가 인상 가능성과 데이터센터 건설 지연이 반도체 호황의 지속성에 질문을 던졌다.',
importance='통관 실적은 이미 출하한 물량의 값이고, 주가는 다음 주문과 그 투자 자금의 조달 비용까지 반영한다. 수출 신기록과 코스피 5.36% 급락이 같은 날 나온 것은 모순이 아니라, 시장이 현재의 판매가 아니라 다음 투자를 의심했다는 뜻이다. 반등을 가늠하려면 지수보다 자금 조달, 일평균 수출, 외국인 수급을 먼저 봐야 한다.',
body=[
('p','한국 반도체가 수출 신기록을 세운 날, 코스피는 286.77포인트를 잃었다. 11일 아침 관세청은 12월 1~10일 수출이 377억 달러로 같은 기간 역대 최대라고 발표했다. 오후 코스피는 전날보다 5.36% 내린 5,064.32에 마감했다. 서로 모순되는 숫자가 아니다. 통관 실적은 이미 출하한 물량의 값이고, 주가는 다음 주문이 들어올지와 그 주문에 필요한 돈을 얼마나 비싸게 빌려야 할지까지 반영한다. 이날 시장이 의심한 건 현재의 반도체 판매가 아니라 다음 투자였다.'),
('h','실적이 나빠서가 아니라, 투자가 늦어질 수 있어서'),
('p','현지시간 10일 뉴욕에서 다우는 3.13%, S&P 500은 2.91%, 나스닥은 3.03% 하락했다. 시카고옵션거래소 변동성지수(VIX)는 장중 26.23까지 올랐다. 이튿날 서울에서는 개장 초 매도 사이드카가 발동됐다. 외국인은 유가증권시장에서 약 2조7천억 원을 순매도했다. 삼성전자는 5.89%, SK하이닉스는 8.12% 하락했다.'),
('p','방아쇠 가운데 하나는 영국 AI 인프라 기업 엔스케일이었다. 로이터에 따르면 엔스케일은 전체 자금 조달을 마치지 못해 미국 웨스트버지니아 데이터센터 공사를 일시 중단했다. 앤트로픽과 맺은 컴퓨팅 공급 계약에 필요한 시설이지만, 엔스케일은 사업을 취소한 게 아니라 자금 조달이 끝나면 공사를 재개하겠다고 밝혔다. 하나의 공사 중단을 AI 전체의 수요 붕괴로 읽을 이유는 없다. 다만 고객사의 주문 의사와 실제 공사비 집행은 다른 문제라는 점을 보여준다. 공사나 전력 연결이 늦어지면 가속기와 고대역폭메모리(HBM) 발주 시점도 밀릴 수 있다.'),
('h','수출액은 늘었지만, 증가율의 속도는 달라졌다'),
('p','12월 1~10일 수출은 전년 같은 기간보다 83.4% 늘었다. 조업일수를 반영한 하루 평균 수출도 44억3천만 달러로 83.4% 증가했다. 반도체 수출은 181억 달러로 243.8% 늘어 전체의 48.1%를 차지했다. 컴퓨터 주변기기와 승용차도 늘었지만, 반도체 하나가 수출의 절반 가까이를 차지하는 구조에서는 AI 설비 투자 일정이 흔들릴 때 수출주에 충격이 집중될 수 있다.'),
('p','같은 초순끼리 비교하면 수출액은 11월 335억 달러에서 12월 377억 달러로 늘었고, 전년 동기 대비 증가율은 111.9%에서 83.4%로 낮아졌다. 전년 비교 기준과 조업일수가 다른 만큼 월간 둔화를 단정할 수는 없다. 대신 이달 전체의 하루 평균 수출과 반도체를 뺀 품목의 흐름을 함께 보면, 반등이 몇몇 대형주를 넘어 퍼질지 가늠할 수 있다.'),
('p','한국은행이 발표한 3분기 실질 GDP는 전기보다 1.1%, 전년 같은 분기보다 3.5% 성장했다. 같은 기간 명목 GDP의 전년 대비 증가율은 29.7%였다. 명목 수치에는 가격 변화가 포함되므로 생산량이나 내수가 30% 가까이 늘었다는 뜻은 아니다. 반면 OECD 한국 경기선행지수는 매크로티커가 집계한 계열에서 6월 102.42에서 11월 101.28로 다섯 달째 낮아졌다. 100을 웃돌아 당장 침체를 뜻하지는 않지만, 지난 분기의 성장과 앞으로의 경기 속도를 구분할 이유는 된다. 코스피의 적정 수준도 명목 GDP 하나로 정하기보다 이익 전망과 할인율을 함께 봐야 한다.'),
('h','채권은 먼저 방향을 틀었다'),
('p','미 연준은 9일 기준금리 목표 범위를 0.25%포인트 올려 4.00~4.25%로 정했다. 2027년 말 금리 전망 중간값은 4.6%로, 같은 폭이라면 두 차례 추가 인상에 해당한다. 그러나 점도표는 약속이 아니다. 이튿날 공개된 11월 미국 소비자물가는 1년 전보다 3.7%, 식품과 에너지를 뺀 근원 물가는 2.9% 올랐다. 물가 압력이 남는 상황에서 주가가 하락했다는 이유로 연준이 곧바로 돌아서기는 어렵다. 반대로 소비와 고용이 함께 식으면 긴축 경로가 바뀔 여지도 있다.'),
('p','서울 채권시장에서는 11일 국고채 10년물이 연 3.642%로 8.8bp 내렸고, 1년물은 3.660%에 마감했다. 10년물이 1년물보다 1.8bp 낮아진 것이다. 경기 둔화 우려가 반영될 수 있지만, 이날처럼 주식에서 채권으로 돈이 옮겨가는 날의 금리 역전을 침체 판정표로 읽으면 곤란하다. 주식시장으로 자금이 돌아오는지도 하루의 지수 반등보다 예금 금리, 기업 이익 전망, 고객예탁금 흐름을 함께 봐야 판단할 수 있다. 한국은행의 10월 통화·유동성 통계 발표는 15일 정오로 예정돼 있다.'),
('p','서울 외환시장에서 원·달러 환율은 11일 오후 3시 30분 1,327.7원으로, 전날보다 6.5원 올랐다. 일본은행은 17~18일 금융정책결정회의를 연다. 일본의 정책금리 결정뿐 아니라 미국과 일본의 장기금리 차가 좁아지는지도 봐야 한다. 엔화가 빠르게 강해지면 엔화를 빌려 다른 자산에 투자한 포지션의 청산이 변동성을 키울 수 있다. 반대로 미국 금리가 높게 유지되면 엔화 강세가 곧바로 이어진다고 볼 수 없다.'),
('h','반등을 확인하려면 주가보다 먼저 볼 것'),
('p','단기 반등과 추세 회복은 다르다. 수출과 기업실적이 받쳐주면 급락 뒤 반등은 가능하다. 하지만 데이터센터의 자금 조달과 공사 재개가 확인되지 않고, 반도체 외 품목의 수출이 힘을 받지 못한다면 반등이 일부 종목에 그칠 수 있다. 2000년 닷컴 고점 이후에도 미국 주가지수의 명목 회복과 물가를 감안한 회복은 같은 시점에 오지 않았다. 지금이 당시와 같다는 뜻이 아니라, 장기 수익률을 볼 때 매수가격과 물가, 배당을 구분해야 한다는 뜻이다.'),
('p','다음 주의 확인 순서는 분명하다. 데이터센터 투자에서는 계약 발표보다 자금 조달 완료와 공사 일정, 한국 수출에서는 총액보다 일평균 금액과 반도체 밖 확산, 금융시장에서는 지수 반등보다 외국인 수급과 장단기 금리 차다. 여러 시장에 나눠 투자했더라도 미국 AI주와 국내 반도체주를 함께 많이 보유하면 같은 위험을 두 번 안고 있을 수 있다. 지금 필요한 것은 지수 바닥을 맞히는 일이 아니라, 무엇이 반등을 지탱하는지 살피는 일이다.'),
],
sources=[('관세청 12월 1~10일 수출입 잠정치(KDI)','https://eiec.kdi.re.kr/policy/materialView.do?num=291201&pg=&topic=O'),
('관세청 11월 1~10일 수출입 잠정치(KDI)','https://eiec.kdi.re.kr/policy/materialView.do?num=289368&pg=&topic=P'),
('연합뉴스, 12월 품목별·일평균 수출','https://www.yna.co.kr/view/AKR20261211047051002?section=economy%2Feconomic-policy'),
('한국은행, 3분기 국민소득 잠정치','https://www.bok.or.kr/portal/bbs/B0000501/view.do?menuNo=201264&nttId=11067596'),
('한국은행, 12월 통계 공표 일정','https://www.bok.or.kr/portal/stats/statsPublictSchdul/listCldr.do?date=2026-12&menuNo=200775'),
('OECD, 경기선행지수 설명','https://www.oecd.org/en/data/datasets/oecd-composite-leading-indicators-clis.html'),
('매크로티커, 한국 경기선행지수 월별 계열','https://macroticker.kr/item/KOR-CLI'),
('미국 연방준비제도, FOMC 성명 (2026.12.09)','https://www.federalreserve.gov/newsevents/pressreleases/monetary20261209a.htm'),
('미국 연방준비제도, 경제전망·점도표 (2026.12.09)','https://www.federalreserve.gov/monetarypolicy/fomcprojtabl20261209.htm'),
('미국 노동통계국, 11월 소비자물가지수','https://www.bls.gov/news.release/archives/cpi_12102026.htm'),
('일본은행, 금융정책결정회의 일정','https://www.boj.or.jp/en/mopo/mpmsche%5Fminu/index.htm'),
('연합뉴스(영문), 서울 증시 마감','https://en.yna.co.kr/view/AEN20261211005851320'),
('연합뉴스, 뉴욕 증시와 VIX','https://www.yna.co.kr/view/AKR20261211009252072'),
('연합뉴스, 국고채 금리','https://www.yna.co.kr/view/AKR20261211142451008'),
('연합뉴스, 서울 외환시장 마감','https://www.yna.co.kr/view/AKR20261211132100002'),
('로이터, 엔스케일 웨스트버지니아 AI 캠퍼스 공사 일시 중단','https://www.investing.com/news/stock-market-news/nscale-to-temporarily-pause-work-at-west-virginia-ai-campus-over-financing-delays-5077953'),
('미주중앙일보, 한·미 시장 반응','https://www.koreadaily.com/article/20261210231348078'),
('예일대 로버트 실러, 장기 미국 주가·물가 계열','http://www.econ.yale.edu/~shiller/data.htm')],
note='각 링크는 원고 작성 단계(2026-12-11)에서 열어 확인한 원자료다. 유튜브 기반 기사로, 본문 수치는 영상이 아니라 위 원자료에서 확인했다.')
fn=build(A,'economy','미국 워싱턴 D.C.의 연방준비제도 이사회 청사 북쪽 외관','report-2026-12-11-economy-us-cpi-november-gas-food',tpl='2026-12-10-economy-fomc-dots-2027-gap-100bp-won-ko.html')

# 1) hero dims to actual bytes
s=open(fn,encoding='utf-8').read()
s=s.replace('width="1600" height="900"','width="960" height="543"',1)
# 2) related video section after the Nscale paragraph
anchor='발주 시점도 밀릴 수 있다.</p>'
vid=('<section class="video-wrap" aria-label="관련 영상"><h2>관련 영상 | KBS 뉴스, 12월 11일 장 초반 보도</h2>'
'<p>개장 직후 매도 사이드카 발동과 반도체주 동반 하락을 전한 영상이다. 영상 속 약 4% 하락은 장 초반 수치이며, 본문의 5.36%는 마감 수치다.</p>'
'<iframe loading="lazy" title="KBS 뉴스: 12월 11일 장 초반 매도 사이드카 발동 보도" src="https://www.youtube-nocookie.com/embed/pcuFNMIX4QY" allow="accelerometer; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>'
'<p><a href="https://www.youtube.com/watch?v=pcuFNMIX4QY" rel="noopener">YouTube에서 보기</a></p></section>')
assert anchor in s
s=s.replace(anchor,anchor+vid,1)
open(fn,'w',encoding='utf-8').write(s)

# 3) section-catalog: move my row before the CPI row (first card on tie)
import json
p='assets/data/section-catalog.json'
c=json.load(open(p,encoding='utf-8'))
rid='report-'+A['slug']; cid='report-2026-12-11-economy-us-cpi-november-gas-food'
rows=c['rows']; mine=[r for r in rows if r['id']==rid]
assert len(mine)==1
rows.remove(mine[0])
i=[j for j,r in enumerate(rows) if r['id']==cid][0]
rows.insert(i,mine[0])
open(p,'w',encoding='utf-8').write(json.dumps(c,ensure_ascii=False,indent=None)+'\n')

# 4) home article board D map + cats
s=open('index.html',encoding='utf-8').read()
cpi='"report-2026-12-11-economy-us-cpi-november-gas-food": {'
entry=('"report-'+A['slug']+'": {"ko": {"title": '+json.dumps(A['title'],ensure_ascii=False)+', "summary": '+json.dumps(A['lead'],ensure_ascii=False)+', "href": "'+fn+'"}, "en": {"title": '+json.dumps(A['title'],ensure_ascii=False)+', "summary": '+json.dumps(A['lead'],ensure_ascii=False)+', "href": "'+fn+'"}}, ')
assert cpi in s
s=s.replace(cpi,entry+cpi,1)
catk='"report-2026-12-11-economy-us-cpi-november-gas-food": "경제 체온계"'
assert catk in s
s=s.replace(catk,'"report-'+A['slug']+'": "경제 체온계", '+catk,1)
open('index.html','w',encoding='utf-8').write(s)
print('done',fn)
