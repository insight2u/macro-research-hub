import sys,re
sys.path.insert(0,'/home/sandbox/macro-2330/scripts')
import jm_lib as L
A=[dict(slug='2026-12-05-half-stock-buy-now-claims-factcheck',sec='음모론 검증소',badge='다툼(바닥은 확인되지 않았다)',
title="'반토막 난 주식, 지금 사면 부자 된다'는 기대, 숫자는 조건부로만 말한다",
lead="판정: 다툼. 코스피는 종가 기준 고점 대비 48.3% 내려 반토막 수준이 맞다. 그러나 '바닥이 확인됐다'는 말은 확인되지 않았고, 영상이 내건 매수 조건(금리 하락과 이익 증가)도 지금은 충족되지 않았다.",
facts=[("-48.3%","6월 22일 종가 9,114.55 → 11월 23일 4,708.54"),("5,241.55","12월 4일 종가(-5.01%), 고점 대비 -42.5%(필자 계산)"),("93명 전원","12월 9일 연준 인상 예상(로이터 설문)")],
blocks=[
("소문 1. 주식이 정말 반토막 났다","확인(기준 명시). 한국경제에 따르면 종가 기준 고점은 6월 22일 9,114.55, 11월 23일 종가는 4,708.54로 -48.3%다. 뉴데일리는 11월 23일 장중 4,586.80 기준 -51.13%라고 썼다. 종가 기준은 48%, 장중 저점 기준은 51%다."),
("소문 2. 바닥은 이미 확인됐다","미확인. 11월 27일 한국경제 보도에서 증권사 센터장들은 4,300선이 바닥이라는 의견과 최악의 경우 4,200~4,300까지 열어둬야 한다는 의견으로 갈렸고, 한 연구원은 바닥을 예단하기보다 환경 개선을 확인할 때라고 했다. 이후 지수는 12월 3일 5,518.27까지 17.47% 올랐다가 12월 4일 5.01% 내렸다(이투데이)."),
("소문 3. 빚투 때문에 더 떨어진다","일부 확인. 뉴데일리에 따르면 신용융자 잔고는 6월 24일 38조6,328억 원에서 12월 3일 24조5,676억 원으로 36.4% 줄었고, 반대매매는 11월 10일 630억 원에서 12월 1일 26.5억 원으로 줄었다. 빚투 압력은 줄었지만 이것이 바닥이라는 증거는 아니다."),
("소문 4. 곧 금리가 내려 주가가 오른다","다툼에 가깝다. 영상은 신용 사고 뒤 연준 금리 인하가 시작되면 2027~2028년이 바닥일 수 있다고 말한다(개인 전망). 로이터 설문에서는 이코노미스트 93명 전원이 12월 9일 인상을, 52명이 그 뒤 추가 인상을 예상했다. 시장은 2027년 중반까지 세 차례 인상을 반영 중이다."),
("소문 5. 버핏은 한번 사면 영원히 팔지 않는다","사실과 다르다. 이데일리가 전한 버크셔 10-Q 공시에 따르면 버크셔는 2024년 2분기 애플 보유량을 7억8,900만 주에서 약 4억 주로 49.3% 줄였다. 버크셔는 2008년 골드만삭스 우선주 50억 달러, 2016년 애플 10억 달러 넘는 지분을 사기도 했다(골드만삭스 보도자료, 로이터). 싼값에 샀는지는 이 글에서 검증하지 않았다."),
("독자가 기억할 구분","확인된 것은 낙폭과 빚투 감소, 연준 인상 전망이다. 바닥 시점과 2027~2028년 시나리오는 한 사람의 전망이다. 이 기사는 매수·매도를 권하지 않는다.")],
sources=[("한국경제, 코스피 반토막에 전문가들도 충격 (2026-11-27)","https://www.hankyung.com/article/202611274867H"),
("뉴데일리, 코스피 고점 대비 낙폭 (2026-11-27)","https://biz.newdaily.co.kr/site/data/html/2026/11/27/2026112750060.html"),
("이투데이, 코스피 5% 급락 (2026-12-04)","https://www.etoday.co.kr/news/view/2657115"),
("뉴데일리, 빚투 24조원대 (2026-12-04)","https://biz.newdaily.co.kr/site/data/html/2026/12/04/2026120450228.html"),
("로이터(인베스팅닷컴 게재), Fed to raise interest rates (2026-12-02)","https://www.investing.com/news/economy-news/fed-to-raise-interest-rates-this-month-and-again-early-next-year-reuters-poll-5061281"),
("이데일리, 버핏 애플 지분 절반으로 (2024-08-04)","https://www.edaily.co.kr/News/Read?mediaCodeNo=257&newsId=01216886638984040"),
("골드만삭스 보도자료 (2008-09-23)","https://www.goldmansachs.com/pressroom/press-releases/2008/berkshire-hathaway-invest"),
("로이터, Berkshire takes $1 billion bite of Apple (2016-05-17)","https://www.reuters.com/article/us-investments-funds-buffett/warren-buffetts-berkshire-takes-1-billion-bite-of-apple-idUSKCN0Y71CS/"),
("껄무새, 영상 발언 정리","https://ggulmuse.woongstar.com/videos/6VNVFXXpGe8"),
("유튜브 영상(주장의 출처)","https://www.youtube.com/watch?v=6VNVFXXpGe8")],
note="확인일 2026-12-05 20:30 KST. 영상은 접속 제한으로 직접 재생하지 못했고 껄무새의 발언 13건 정리로 확인했다. 기사와 보도자료는 직접 열어 대조했다.")]
L.build(A,'2026-12-05')
L.wire(A,'2026-12-05',"반토막 난 주식 '지금 사라' 영상의 주장을 지수·빚투·금리 숫자로 확인했다.")
p='journal-monday/index.html'
s=open(p,encoding='utf-8').read()
m=list(re.finditer(r'<section class="lead2"[^>]*id="lead-2026-12-05">.*?</section>',s,flags=re.S))
print('lead2 blocks',len(m))
if len(m)>1:
    s=s[:m[0].start()]+s[m[0].end():]
open(p,'w',encoding='utf-8').write(s)
