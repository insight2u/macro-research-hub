import re
fn='2026-12-05-culture-doomsday-prediction-ko.html'
s=open(fn,encoding='utf-8').read()
F='font-family="Noto Sans KR,Nanum Gothic,Malgun Gothic,Apple SD Gothic Neo,sans-serif"'
def svg(w,h,body,label):
    return f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{label}" style="width:100%;height:auto;display:block" xmlns="http://www.w3.org/2000/svg" {F}>{body}</svg>'
def fig(sv,cap):
    return f'<figure style="margin:20px 0">{sv}<figcaption style="font-size:13px;color:#5a6470;margin-top:6px">{cap}</figcaption></figure>'
def t(x,y,txt,sz=16,fill='#fff',w='700',a='middle'):
    return f'<text x="{x}" y="{y}" font-size="{sz}" fill="{fill}" font-weight="{w}" text-anchor="{a}">{txt}</text>'
# 1 hero
hero=svg(800,420,
 '<defs><radialGradient id="g1" cx="50%" cy="45%" r="60%"><stop offset="0" stop-color="#2f6b3a"/><stop offset="1" stop-color="#0b1a12"/></radialGradient></defs>'
 '<rect width="800" height="420" fill="url(#g1)"/>'
 '<circle cx="400" cy="200" r="120" fill="none" stroke="#7bd88f" stroke-width="3" opacity=".5"/>'
 '<circle cx="400" cy="200" r="170" fill="none" stroke="#7bd88f" stroke-width="2" opacity=".3"/>'
 '<circle cx="290" cy="200" r="70" fill="#1d4ed8" opacity=".55"/><circle cx="510" cy="200" r="70" fill="#b91c1c" opacity=".55"/><circle cx="400" cy="270" r="70" fill="#ca8a04" opacity=".55"/>'
 '<path d="M340 150 L360 110 L385 140 L400 95 L415 140 L440 110 L460 150 L460 190 Q400 215 340 190 Z" fill="#d7e8da" stroke="#0b1a12" stroke-width="3"/>'
 '<rect x="372" y="165" width="56" height="26" rx="6" fill="#0b1a12"/>'
 +t(290,205,'어벤져스',15)+t(510,205,'엑스맨',15)+t(400,278,'판타스틱 4',15)
 +t(400,350,'AVENGERS: DOOMSDAY',34,'#e8f5ea','800')+t(400,385,'한국 12월 16일 개봉 · 세 우주의 충돌',18,'#a9d9b3','600'),
 '어벤져스 둠스데이 대표 이미지')
# 2 timeline
def node(x,y,col,l1,l2):
    return f'<circle cx="{x}" cy="{y}" r="14" fill="{col}"/>'+t(x,y+38,l1,15,'#1a2733')+t(x,y+58,l2,13,'#5a6470','500')
tl=svg(800,220,'<rect width="800" height="220" fill="#f4f1ea"/><line x1="70" y1="80" x2="730" y2="80" stroke="#9aa5b1" stroke-width="4"/>'
 +node(100,80,'#64748b','엔드게임','2019')+node(260,80,'#64748b','썬더볼츠*','2025')
 +node(420,80,'#16a34a','둠스데이','2026.12.16 한국')+node(580,80,'#ca8a04','시크릿 워즈','2027.12.17')
 +t(400,28,'확인된 개봉 순서 (마블 공식·위키백과 기준)',15,'#1a2733')
 +t(400,200,'둠스데이는 썬더볼츠* 14개월 뒤 배경 (위키백과, 2차 출처)',13,'#5a6470','500'),
 'MCU 타임라인')
# 3 incursion
inc=svg(800,360,'<rect width="800" height="360" fill="#101828"/>'
 '<circle cx="250" cy="110" r="55" fill="#2563eb"/><circle cx="360" cy="110" r="55" fill="#dc2626"/><circle cx="305" cy="110" r="22" fill="#fff" opacity=".35"/>'
 +t(215,115,'지구 A',16)+t(395,115,'지구 B',16)+t(305,195,'① 인커전: 두 지구가 충돌',15,'#fcd34d')
 +'<path d="M305 210 L305 240" stroke="#fcd34d" stroke-width="4"/><polygon points="295,238 315,238 305,254" fill="#fcd34d"/>'
 '<rect x="165" y="260" width="280" height="70" rx="12" fill="#ca8a04"/>'
 +t(305,290,'② 배틀월드',20,'#fff','800')+t(305,316,'여러 지구의 파편이 하나의 행성으로',13,'#fff','500')
 +'<rect x="500" y="70" width="270" height="260" rx="14" fill="#1f2937" stroke="#4b5563"/>'
 +t(635,105,'원작 2015 시크릿 워즈',16,'#e5e7eb')
 +t(635,145,'지구-616 vs 지구-1610 충돌',14,'#cbd5e1','500')+t(635,180,'둠·스트레인지·몰리큘 맨이',14,'#cbd5e1','500')+t(635,202,'비욘더들에 맞섬',14,'#cbd5e1','500')
 +t(635,245,'갓 엠퍼러 둠이',14,'#fcd34d','600')+t(635,267,'파편을 모아 세계를 이룸',14,'#fcd34d','600')+t(635,305,'출처: 위키백과(2차 출처)',12,'#9ca3af','500'),
 '인커전과 배틀월드 구조도')
# 4 predictions
def card(x,y,n,l1,l2,col):
    return f'<rect x="{x}" y="{y}" width="370" height="110" rx="14" fill="#fff" stroke="{col}" stroke-width="3"/><circle cx="{x+36}" cy="{y+55}" r="22" fill="{col}"/>'+t(x+36,y+63,n,22)+t(x+70,y+48,l1,16,'#1a2733','800','start')+t(x+70,y+78,l2,13,'#5a6470','500','start')
pr=svg(800,300,'<rect width="800" height="300" fill="#f4f1ea"/>'
 +t(400,30,'예측 한눈에 보기 (확정 아님)',17,'#1a2733','800')
 +card(20,50,'1','중심 위협은 세계 충돌','근거: 세 우주 충돌 소개, 인커전 대사','#2563eb')
 +card(410,50,'2','둠의 계획은 파괴만이 아닐 수도','근거: "원대한 계획" 대사, 원작 줄거리','#dc2626')
 +card(20,180,'3','시크릿 워즈로 이어지는 다리','근거: 2027.12.17 후속작 개봉','#ca8a04')
 +card(410,180,'4','스티브의 선택이 감정선','근거: 푸티지 도입부 보도','#16a34a'),
 '예측 4개 한눈에 보기')
video=('<div style="position:relative;padding-bottom:56.25%;height:0;margin:16px 0 8px"><iframe src="https://www.youtube.com/embed/lZ1V-eSuWOY" title="어벤져스: 둠스데이 푸티지 시사회 후기" style="position:absolute;inset:0;width:100%;height:100%;border:0" allow="accelerometer; encrypted-media; picture-in-picture" allowfullscreen loading="lazy"></iframe></div>'
 '<p style="font-size:13px;color:#5a6470">영상: 푸티지 시사회 개인 후기(YouTube, <a href="https://youtu.be/lZ1V-eSuWOY" rel="noopener">원문 링크</a>). 아래는 진행자 설명 요지이며 공식 발표가 아니다.</p>'
 '<ul><li>진행자는 푸티지 약 15분 중 예고편에 없던 장면이 약 11분 45초라고 계산했다.</li><li>스티브와 페기의 평온한 삶, 로키의 등장, 12년 뒤 토르와의 만남이 이어진다고 전했다.</li><li>엑스맨 지구의 폐허, 자비에의 인커전 대사, 둠과 토르·사이클롭스의 전투가 이어진다고 전했다.</li></ul>')
# insert
s=s.replace('</aside>','</aside>'+fig(hero,'대표 이미지: 세 우주의 충돌(직접 그린 일러스트)')+video,1)
def after_h2(title,block):
    global s
    m=re.search(r'<h2>'+re.escape(title)+r'</h2>',s); assert m,title
    s=s[:m.end()]+block+s[m.end():]
after_h2('지금까지의 MCU: 이어지는 선',fig(tl,'MCU 타임라인(직접 그린 인포그래픽)'))
after_h2('원작 코믹스: 시크릿 워즈(2015)는 무엇을 보여주나',fig(inc,'인커전과 배틀월드 구조도(직접 그린 인포그래픽)'))
after_h2('예측 (확정이 아닌 추정)',fig(pr,'예측 4개 요약(직접 그린 인포그래픽)'))
open(fn,'w',encoding='utf-8').write(s)
