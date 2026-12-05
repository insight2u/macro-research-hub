import sys,json; sys.path.insert(0,'scripts')
import build_daily as B
A=dict(slug='2026-12-06-history-1995-unesco-seokguram-haeinsa-jongmyo',desk='history',category='역사로 오늘을 읽다',read='4분',
title='1995년 12월 6일, 석굴암·해인사 장경판전·종묘가 한꺼번에 세계유산이 됐다',
lead='연합뉴스 일본어판 「오늘의 역사」(12월 6일)는 1995년 이날 유네스코가 석굴암, 팔만대장경(해인사 장경판전), 종묘를 세계문화유산으로 등재했다고 전한다. 세 곳이 각각 어떤 곳인지 유네스코 세계유산센터의 설명으로 짚는다.',
importance='세계유산 등재는 한 나라가 지켜 온 것을 국제 기구가 인정하는 일이다. 31년 전 오늘 세 곳이 함께 이름을 올린 이유를 유네스코가 직접 쓴 설명으로 보면, 이 유산들이 무엇 때문에 특별한지 분명해진다.',
body=[
('h','오늘의 역사'),
('p','연합뉴스 일본어판이 12월 6일자로 낸 「오늘의 역사」 목록에는 1995년 항목이 있다. 유네스코(UNESCO)가 석굴암, 팔만대장경, 종묘를 세계문화유산으로 등재했다는 내용이다. 같은 목록에는 1912년 서울 을지로에서 전차 운행이 시작됐고, 1971년 12월 6일 국가비상사태 선언이 있었으며, 1979년 통일주체국민회의가 제10대 대통령을 선출했다는 항목도 있다. 이 글은 1995년 항목을 다룬다.'),
('table',[['유산','유네스코 설명 요지'],['석굴암과 불국사','8세기 토함산 비탈에 조성. 동해를 바라보는 부처상을 모신 화강암 인공 석굴'],['해인사 장경판전','가야산. 1237~1248년 새긴 8만 장 목판의 팔만대장경을 보관하는 15세기 건물'],['종묘','조선(1392~1910) 선조를 모신 유교 왕실 사당. 현재의 모습은 16세기부터']]),
('h','석굴암과 불국사'),
('p','유네스코 세계유산센터는 석굴암이 8세기에 토함산 비탈에 조성됐고, 바다를 바라보는 모습으로 항마촉지인 자세의 거대한 부처상을 모셨다고 설명한다. 주변에는 신, 보살, 제자들이 정교하게 조각돼 있다. 석굴암은 화강암으로 만든 인공 석굴이며 전실, 통로, 원형 주실로 이뤄진다고 설명한다.'),
('h','해인사 장경판전'),
('p','유네스코는 가야산 해인사가 1237년부터 1248년 사이 8만 장의 목판에 새긴 팔만대장경을 보관하고 있다고 설명한다. 장경판전은 15세기 건물로, 목판을 보관하려고 지었다. 유네스코는 이곳을 가장 오래된 팔만대장경 보관 시설로 소개하며 목판을 보존하는 기술이 놀라운 수준이라고 평가했다. 세계유산 이름은 목판 자체가 아니라 판을 보관하는 건물 장경판전이다.'),
('h','종묘'),
('p','유네스코는 종묘를 현재까지 보존된 유교 왕실 사당 중 가장 오래되고 가장 원형에 가까운 곳이라고 설명한다. 조선 왕조(1392~1910) 선조를 모신 곳이고 지금 모습은 16세기부터다. 부지는 19.4헥타르의 타원형이며, 건물들은 계곡에 놓이고 낮은 언덕에 둘러싸여 있다. 유네스코는 주변 고층 건물이 종묘의 조망선에 영향을 줄 수 있다고 지적한다.'),
('h','등재 연도'),
('p','유네스코 세계유산센터 페이지에서 해인사 장경판전과 종묘의 등재 연도(Date of Inscription)는 1995년으로 확인된다. 12월 6일이라는 날짜와 석굴암의 등재는 연합뉴스 목록을 따른다.'),
('ul',['석굴암·해인사·종묘는 모두 1995년 등재다.','등재 대상은 건물과 유적이다. 장경판전은 판을 보관한 건물이다.','종묘는 유네스코가 주변 고층 건물 영향을 주의 항목으로 적어 둔 곳이다.'])
],
sources=[('연합뉴스 일본어판, 今日の歴史（12月6日） (2026.12.06)','https://jp.yna.co.kr/view/AJP20261130002900882'),
('UNESCO World Heritage Centre, Seokguram Grotto and Bulguksa Temple','https://whc.unesco.org/en/list/736/'),
('UNESCO World Heritage Centre, Haeinsa Temple Janggyeong Panjeon, the Depositories for the Tripitaka Koreana Woodblocks','https://whc.unesco.org/en/list/737/'),
('UNESCO World Heritage Centre, Jongmyo Shrine','https://whc.unesco.org/en/list/738/')],
note='')
tpl=open('2026-12-05-history-jamsil-island-to-olympic-town-ko.html',encoding='utf-8').read()
fn=B.page(A,tpl)
rid='report-'+A['slug']
ki=open('assets/data/knowledge-items.js',encoding='utf-8').read()
if rid not in ki:
    p,o=B.clone_entry(ki,'report-2026-12-05-economy-kospi-crash-openai-sidecar',A); o=B.entry(o,A,fn); o['available_languages']=['ko']
    ki=ki[:p]+json.dumps(o,ensure_ascii=False)+',\n'+ki[p:]
    open('assets/data/knowledge-items.js','w',encoding='utf-8').write(ki)
raw=open('assets/data/section-catalog.json',encoding='utf-8').read(); c=json.loads(raw)
if not any(r['id']==rid for r in c['rows']):
    t=[r for r in c['rows'] if r['id'].startswith('report-2026-12-05-history-jamsil')][0]
    o=B.entry(dict(t),A,fn); o['section']='history'; o['available_languages']=['ko']
    o['local']={'ko':{'title':A['title'],'summary':A['lead']}}; o['urls']={'ko':fn}
    c['rows'].append(o)
    open('assets/data/section-catalog.json','w',encoding='utf-8').write(json.dumps(c,ensure_ascii=False,indent=None)+('\n' if raw.endswith('\n') else ''))
print('built',fn)
