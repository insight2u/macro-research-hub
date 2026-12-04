import re,html,json
E=lambda s:html.escape(s,quote=True)
slug='2026-12-05-culture-doomsday-prediction'
fn=slug+'-ko.html'
TITLE="16일 '어벤져스: 둠스데이' 무엇이 나올까: 푸티지 후기, MCU 이력, 시크릿 워즈 원작으로 읽는 예측"
LEAD="'어벤져스: 둠스데이'는 국내에서 12월 16일 세계 최초로 개봉한다. 공개된 푸티지 후기와 마블 공식 자료, 지금까지의 MCU, 원작 코믹스 '시크릿 워즈'(2015)를 근거로 확인된 내용과 예측을 나눠 정리했다. 예측은 예측이라고 따로 표시했다."
SUB=LEAD
B=[]
def h(t):B.append(f'<h2>{E(t)}</h2>')
def p(t):B.append(f'<p>{E(t)}</p>')
def ul(items):B.append('<ul>'+''.join(f'<li>{E(i)}</li>' for i in items)+'</ul>')
h('개봉일부터 정확히')
p("국내 개봉일은 12월 16일이다. 연합뉴스는 이 영화가 16일 개봉한다고 전했고, MBC 연예뉴스는 배급사 월트디즈니 컴퍼니 코리아가 2026년 12월 16일 전 세계 최초로 극장에서 개봉한다고 전했다. 마블 공식 사이트는 개봉일을 '12월 18일'로 적었는데, 이는 미국 개봉일이다. 위키백과는 12월 14일 로스앤젤레스 시사회도 적고 있다(2차 출처). 정리하면 한국 16일, 미국 18일이다.")
p("영화진흥위원회 통합전산망 기준 사전 예매 관객은 12월 4일 오후 4시 현재 32만 명을 넘었다고 MBC 연예뉴스는 전했다.")
h('확인된 것 1: 3일 푸티지 시사회')
p("연합뉴스에 따르면 배급사는 12월 3일 푸티지 시사회를 열고 영화 중 20분 분량을 공개했다. 영상에는 어벤져스, 판타스틱 4, 엑스맨이 연합하는 과정이 담겼고, 스티브 로저스(크리스 에번스)가 연인 페기와 평온하게 지내다 판타스틱 4의 우주선을 맞이하는 장면이 있었다. 닥터 둠(로버트 다우니 주니어)은 영웅들에게 \"자신에게 원대한 계획이 있다\"고 말했다고 한다. 지난 10월 별세한 패트릭 스튜어트가 자비에 교수 역으로 등장했다고도 전했다.")
p("이 푸티지를 본 한 유튜브 영상(후기, 2026년 12월 4일 확인)의 진행자는 본 분량이 약 15분이고 이미 공개된 예고편과 겹치지 않는 장면은 약 11분 45초라고 계산했다. 연합뉴스의 20분과 숫자가 다르다. 어느 쪽이 맞는지는 이 기사가 확인하지 못했고, 둘 다 해당 출처의 설명이다. 아래 장면 묘사는 이 후기 영상 진행자의 개인 시청 기록이며, 공식 발표가 아니다.")
ul(["진행자는 로키가 스티브와 페기를 찾아와 시간선 관리국(TVA)의 추적을 피해 고립된 다른 지구로 가라고 권하고, 이후 12년이 흐른 장면이 이어졌다고 설명했다.",
    "진행자는 엑스맨 지구가 폐허 상태이고, 갬빗과 미스틱이 등장하며, 자비에 교수가 '인커전'의 해답을 찾았다고 말하는 대사가 있었다고 전했다.",
    "진행자는 마지막 전투에서 닥터 둠이 토르를 막아서고, 둠이 센티넬들을 되살리는 장면, 사이클롭스의 광선으로 전투가 끝나는 장면이 있었다고 설명했다."])
h('확인된 것 2: 마블 공식 자료')
p("마블 공식 사이트(2026년 11월 5일)에 따르면 이 영화는 세 개의 서로 다른 우주의 영웅들이 치명적인 충돌 경로에 놓이는 이야기다. 닥터 둠은 마블 시네마틱 유니버스(MCU)에 처음 등장하며 로버트 다우니 주니어가 연기한다. 감독은 조 러소와 안소니 러소, 각본은 스티븐 맥필리다. 후속작 '어벤져스: 시크릿 워즈'는 2027년 12월 17일 개봉이다. 위키백과는 이 영화가 '엔드게임' 이후를 잇고, 멀티버스가 붕괴하는 가운데 어벤져스·와칸다·뉴 어벤져스(지구-616), 판타스틱 4(지구-828), 엑스맨(지구-10005)이 둠과 맞선다고 정리한다(2차 출처). 같은 문서는 프로듀서 케빈 파이기가 둠을 아이언맨 토니 스타크의 대체우주 변종이 아니라고 설명했다고 전한다.")
h('지금까지의 MCU: 이어지는 선')
p("위키백과 기준으로 스티브 로저스는 '엔드게임'(2019) 끝에 1940년대로 돌아가 페기와 살기로 했고, 이번 영화는 '썬더볼츠*'(2025) 14개월 뒤를 배경으로 한다. 푸티지 속 스티브와 페기의 평온한 생활은 이 결말을 직접 이은 장면이라는 점이 연합뉴스 묘사와 맞는다. 로키가 TVA를 언급하는 대목은 MCU 드라마 '로키'의 설정을 잇는 것으로 후기 영상 진행자는 읽었다. 이 연결은 진행자의 해석이다.")
h('원작 코믹스: 시크릿 워즈(2015)는 무엇을 보여주나')
p("위키백과에 따르면 2015년 '시크릿 워즈'의 기본 전제는 지구-616과 지구-1610이 충돌하는 우주 간 '인커전'이며, 이 충돌로 두 우주가 파괴된다. 여러 우주의 지구가 합쳐져 하나의 행성 '배틀월드'가 되고, 그 안에 영역이 나뉜다. 줄거리 요약에는 닥터 둠이 닥터 스트레인지, 몰리큘 맨과 함께 우주 파괴의 원인인 비욘더들에 맞서고, 이후 '갓 엠퍼러 둠'이 파괴되던 지구의 파편을 모아 세계를 이뤘다고 서술한다. 마블 공식 소개가 세 우주의 충돌을 다루고 후기 영상이 푸티지에서 '인커전'이라는 말이 나왔다고 전한 점으로 보면, 영화가 이 원작의 뼈대를 참고했을 가능성이 있다. 다만 영화가 원작을 그대로 따른다는 공식 발표는 이 기사가 확인한 자료에 없다.")
h('예측 (확정이 아닌 추정)')
p("아래는 위 근거로 이 기사가 세운 추정이다. 공식 확인된 내용이 아니며 개봉 후 달라질 수 있다.")
ul(["예측 1. 이번 편의 중심 위협은 둠 개인이 아니라 '세계 충돌(인커전)'일 가능성이 있다. 근거: 마블 공식의 세 우주 충돌 소개, 위키백과의 '멀티버스 붕괴' 설명, 후기 영상이 전한 자비에 교수의 '인커전' 대사.",
    "예측 2. 둠의 '원대한 계획'은 단순한 파괴가 아닐 수 있다. 근거: 연합뉴스가 전한 대사, 2015년 원작에서 둠이 파편을 모아 세계를 세웠다는 줄거리. 다만 영화의 둠이 원작과 같은 길을 간다는 근거는 없다.",
    "예측 3. 이번 편은 다음 편 '시크릿 워즈'로 가는 다리 역할을 할 가능성이 높다. 근거: 2027년 12월 17일 개봉이 마블 공식에서 확인된다. 어느 캐릭터가 살아남는지는 이 기사가 예측하지 않는다.",
    "예측 4. 스티브가 평온한 삶을 떠나 다시 합류하는 선택이 서사의 감정선이 될 가능성이 있다. 근거: 연합뉴스가 전한 푸티지 도입부. 결말은 알 수 없다."])
h('확인할 것')
p("개봉 후 영화의 실제 전개와 위 예측을 대조해 기사로 정리한다. 푸티지 후기 영상의 장면 묘사는 개인 시청 기록이며, 공식 설명과 다를 수 있다. 영화의 세부 줄거리는 개봉 전 공개된 자료의 범위에서만 다뤘다.")
SRC=[("연합뉴스, 닥터 둠 \"원대한 계획 있다\"…20분 공개된 '어벤져스: 둠스데이' (2026.12.04)","https://www.yna.co.kr/view/AKR20261204162700005"),
("MBC 연예뉴스, '어벤져스: 둠스데이' 예매 오픈 24시간만 32만 돌파 (2026.12.04)","https://enews.imbc.com/News/RetrieveNewsInfo/527080"),
("Marvel.com, Everything to Know About 'Avengers: Doomsday' (2026.11.05)","https://www.marvel.com/articles/movies/avengers-doomsday-everything-to-know"),
("Marvel.com, Watch the Final 'Avengers: Doomsday' Trailer (2026.11.23)","https://www.marvel.com/articles/movies/avengers-doomsday-final-trailer"),
("위키백과, Avengers: Doomsday (2차 출처)","https://en.wikipedia.org/wiki/Avengers:_Doomsday"),
("위키백과, Secret Wars (2015 comic book) (2차 출처)","https://en.wikipedia.org/wiki/Secret_Wars_(2015_comic_book)"),
("YouTube, 먼저 보고왔습니다. 어벤져스: 둠스데이 푸티지 시사회 후기 & 모든 떡밥 총정리 (개인 시청 후기, 2026.12.04 확인)","https://youtu.be/lZ1V-eSuWOY")]
B.append('<h2>출처</h2><ol>'+''.join(f'<li><a href="{E(u)}" rel="noopener">{E(t)}</a></li>' for t,u in SRC)+'<li>※ 위 자료를 2026-12-05 00:50 KST까지 직접 열어 확인했다. 위키백과는 2차 출처라 마블 공식 자료와 보도로 교차한 항목만 단정적으로 썼다. 국내 개봉일은 연합뉴스·MBC 보도 기준이다.</li></ol>')
imp='<aside class="reader-importance"><h2>이 기사가 중요한 이유</h2><p>개봉 전 공개된 정보는 푸티지 후기와 공식 소개, 보도에 한정된다. 이 기사는 확인된 사실과 예측을 나눠 적어, 개봉 전 기대와 실제를 구분해 볼 수 있게 한다.</p></aside>'
src=open('2026-12-04-mark-windmill-album-release-day-ko.html',encoding='utf-8').read()
head=src[:src.index('<body')]
head=re.sub(r'<title>.*?</title>',f'<title>{E(TITLE)} | DailyShot</title>',head,count=1,flags=re.S)
head=re.sub(r'(<meta name="description" content=")[^"]*',lambda m:m.group(1)+E(LEAD),head)
head=re.sub(r'(<meta property="og:title" content=")[^"]*',lambda m:m.group(1)+E(TITLE),head)
head=re.sub(r'(<meta property="og:description" content=")[^"]*',lambda m:m.group(1)+E(LEAD),head)
head=re.sub(r'(article:published_time" content=")[^"]*',r'\g<1>2026-12-05T07:00:00+09:00',head)
page=head+f'<body class="compact-reading"><header><b>DAILYSHOT MACRO RESEARCH</b><a href="./?lang=ko">매거진 홈</a></header><main><p class="meta">2026.12.05 · <a href="section.html?desk=culture&lang=ko">도파민성애자</a> · DailyShot</p><h1>{E(TITLE)}</h1><p class="lead">{E(LEAD)}</p>{imp}'+''.join(B)+'</main><footer>Macro Research Hub</footer></body></html>'
open(fn,'w',encoding='utf-8').write(page)
md='# '+TITLE+'\n\n'+LEAD
ID='report-2026-12-05-culture-doomsday-prediction'
def clone(text,indent):
    k=text.index('"id": "report-2026-12-04-mark-windmill-album-release-day"')
    a=text.rfind('{',0,k); 
    # find block end: matching brace by counting
    d=0;i=a
    while True:
        c=text[i]
        if c=='{':d+=1
        elif c=='}':
            d-=1
            if d==0:break
        i+=1
    blk=text[a:i+1]
    o=json.loads(blk)
    o.update(id=ID,title=TITLE,subtitle=SUB,summary=LEAD,date='2026.12.05',tag='2026.12.05 발행',filename=fn,read_time='6분',full_markdown=md,publication_urls={'ko':fn})
    new=json.dumps(o,ensure_ascii=False,indent=2 if indent else None)
    if indent: new=new.replace('\n','\n'+indent)
    return text[:a]+new+(',\n'+indent if indent else ',')+text[a:]
ki=open('assets/data/knowledge-items.js',encoding='utf-8').read()
ki=clone(ki,'')
open('assets/data/knowledge-items.js','w',encoding='utf-8').write(ki)
sc=open('assets/data/section-catalog.json',encoding='utf-8').read()
k=sc.index('"id": "report-2026-12-04-mark-windmill-album-release-day"'); ls=sc.rfind('\n',0,k)+1; ind=sc[ls:k]
ind=ind[:-len(ind.lstrip())] if ind.strip()=='' else ind
sc=clone(sc,ind[:-0] if False else ' '*(len(sc[ls:k])-0)) if False else clone(sc,sc[ls:sc.index('{',ls)] if False else ' '*(sc.rfind('\n',0,sc.rfind('{',0,k))+0 and 0))
open('assets/data/section-catalog.json','w',encoding='utf-8').write(sc)
json.loads(sc)
print('ok')
