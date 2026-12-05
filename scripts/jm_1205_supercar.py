import sys,re
sys.path.insert(0,'/home/sandbox/macro-2330/scripts')
import jm_lib as L
A=[dict(slug='2026-12-05-supercar-market-end-claim-factcheck',sec='음모론 검증소',badge='다툼(국내 등록은 브랜드별로 갈림)',
title="'슈퍼카 시장은 길어야 5년 남았다'는 말, 국내 등록 숫자는 반대로도 읽힌다",
lead="판정: 다툼. 영상 속 '끝물' 주장은 개인 전망이라 검증되지 않았다. 국내 초고가 4개 브랜드의 1~11월 등록은 1,266대로 5.7% 늘었지만, 람보르기니는 25.3% 늘고 페라리는 27.0% 줄었다.",
facts=[("1,266대","국내 초고가 4개 브랜드 1~11월 등록(+5.7%)"),("+25.3% / -27.0%","람보르기니 / 페라리"),("2028년","페라리 주문 잔량이 차 있는 시점(회사 발언)")],
blocks=[
("소문 1. 슈퍼카 시장은 곧 끝난다","미확인. 영상에서 슈퍼카를 15년 탄 업체 대표가 '길어야 5년'이라고 말했지만 국내 등록이나 제조사 공시에서 시한을 가리키는 숫자는 찾지 못했다. 완전자율주행이 6~10년 안에 온다는 말도 개인 전망으로, 이 기사는 검증하지 않았다."),
("소문 2. 시장이 줄고 있다","다툼. 수입 승용차 전체가 1~11월 23.4% 늘 때 초고가 4개 브랜드는 5.7% 늘어 비중이 0.43%에서 0.37%로 낮아졌다. 그러나 람보르기니는 490대로 2025년 연간(478대)을 이미 넘었고 페라리는 235대로 322대에서 줄었다. 합계만 보면 위축도 호황도 아니다."),
("소문 3. 해외에서는 수요가 꺾였다","사실과 다르다. 로이터에 따르면 페라리는 2026년 11월 3일 연간 전망을 올렸고 주문 잔량이 2028년까지 차 있다고 밝혔다. 다만 3분기 출하는 3,368대로 1년 전보다 33대 적었다. 람보르기니는 1~9월 인도 7,983대, 매출 25.3억 유로이고 5년 연속 기록이 올해 끊길 수 있다는 보도가 있다."),
("어느 숫자를 믿어야 하나","국내 수치는 KAIDA 월별 보도자료를 카프리즘이 합산한 값이고, 아주경제(1~9월)와 생생비즈플러스(1~10월) 보도와 방향이 같다. 페라리 감소 원인은 자료에 설명이 없다. 신차 등록 기준이라 중고차 거래는 포함하지 않는다."),
("독자가 기억할 구분","'끝물'은 한 사람의 전망이고, 확인된 것은 브랜드마다 국내 방향이 다르다는 점이다. 이 기사는 투자나 구매를 권하지 않는다.")],
sources=[("카프리즘, 초고가 수입차 국내 등록 1~11월 (2026-12-03)","https://carprism.tmhub.co.kr/articles/ultra-luxury-car-registrations-korea-2026-rolls-royce-bentley-lamborghini-jan-nov-kaida-price.html"),
("아주경제 (2026-10-08)","https://www.ajunews.com/view/20261008164226054"),
("생생비즈플러스 (2026-11-25)","https://www.livebiz.today/news/articleView.html?idxno=206840"),
("로이터(유로넥스트 게재), Ferrari lifts forecasts (2026-11-03)","https://live.euronext.com/en/financial-news/ferrari-lifts-forecasts-after-outperformance-luce-ev-demand-strong"),
("람보르기니 공식 분기 자료","https://www.lamborghini.com/en-en/financials/quarterly-financial-communication"),
("유튜브 영상(주장의 출처)","https://www.youtube.com/watch?v=PhOH9A_hyCA")],
note="확인일 2026-12-05 19:36 KST. 카프리즘·아주경제·생생비즈플러스 기사와 로이터 기사, 람보르기니 분기 자료를 직접 열어 대조했다. KAIDA 원문 보도자료와 영상 전체는 열람하지 못했다(영상은 자막 번역 일부만 읽음).")]
L.build(A,'2026-12-05')
L.wire(A,'2026-12-05',"슈퍼카 시장 '끝물' 주장을 국내 등록과 제조사 공시로 확인했다.")
p='journal-monday/index.html'
s=open(p,encoding='utf-8').read()
m=list(re.finditer(r'<section class="lead2"[^>]*id="lead-2026-12-05">.*?</section>',s,flags=re.S))
print('lead2 blocks',len(m))
if len(m)>1:
    s=s[:m[0].start()]+s[m[0].end():]
open(p,'w',encoding='utf-8').write(s)
