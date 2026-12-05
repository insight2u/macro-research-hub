import sys,re,html,subprocess
sys.path.insert(0,'/home/sandbox/macro-2330/scripts')
import jm_lib as L
D='2026-12-06'
A=[
dict(slug='2026-12-06-parkyongtaek-coercion-casting-denial',sec='연예계 뒷모습',badge='사실과 다름(당사자·제작진 모두 부인)',
title="'불꽃야구 강압 섭외' 의혹, 박용택과 제작진의 답은 같다 — 거절하고 빠진 선수가 있었다",
lead="판정: 사실과 다름. 야구 예능 '불꽃야구'의 현역 선수 섭외를 두고 '은퇴한 선배들의 강압 동원'이라는 의혹이 나왔다. 박용택은 5일 인터뷰에서 '쉬겠다는 선수는 쉬게 했다'고 밝혔고, 제작진은 구단 공문과 승인 절차를 거쳤다고 밝혔다. 강압 사례를 확인한 보도는 없다.",
facts=[("13일","스페셜 매치 '불꽃 파이터즈 시빌 워' 개최일(고척스카이돔)"),("176만 회","선수 선발 드래프트 영상 조회수(마이데일리)"),("2명","첫 섭외 대상이었으나 일정으로 불참한 선수(윤준호·류현인)")],
blocks=[
("소문. 은퇴한 선배가 현역 선수를 강압 동원했다","뉴시스에 따르면 '불꽃야구'가 13일 고척스카이돔에서 박용택과 이대호가 각각 팀을 이끄는 '불꽃 파이터즈 시빌 워'를 열고, 최지만·문현빈·노시환·김주원 등 현역 선수가 출전 명단에 오르면서 논란이 시작됐다. 일부 팬은 비시즌 휴식과 부상 위험을 우려했고, '은퇴한 선배가 직접 요청하면 후배가 거절하기 어렵지 않으냐'는 강압 섭외 지적이 커뮤니티에서 번졌다."),
("당사자의 답. '쉬겠다면 쉬게 했다'","박용택은 5일 고척스카이돔에서 취재진을 만나 '이런 반응이 있을 거라고는 눈곱만큼도 생각하지 못했다'고 했다. 뉴시스 인용 기준으로 그는 '푹 쉬겠습니다라고 하면 당연히 쉬게 했다. 결혼식 등 일정이 있는 선수들도 빠졌다'고 말했고, 처음 섭외한 윤준호(두산)와 류현인(KT)이 일정 때문에 빠진 사례를 들며 '정말 강압적으로 했다면 그 선수들이 나왔을 것'이라고 반박했다."),
("제작진의 답. 구단 공문과 승인 절차","마이데일리에 따르면 제작사 스튜디오C1의 장시원 PD는 지난달 30일 라이브 방송에서 '이대호, 박용택은 아무 힘이 없다'며 '선수 본인의 의사를 먼저 묻고 소속 구단의 의사도 물어 정식 절차로 진행했다'고 밝혔다. 제작진은 각 구단에 공식 공문을 보내고 부상 방지 대책과 진행 계획안을 전달했으며, 구단이 검토 뒤 승인 또는 거절을 선택했다고 설명했다. 위계에 의한 동원 주장에는 '허위'라고 선을 그었다."),
("독자가 기억할 구분","'선후배 위계 문화가 불편하다'는 우려와 '이번 섭외가 강압이었다'는 사실 주장은 다른 문장이다. 현재 확인되는 것은 당사자와 제작진의 부인, 그리고 거절 뒤 빠진 선수의 실재뿐이다. 강압 피해를 말한 선수의 증언은 아직 보도되지 않았다.")],
sources=[("뉴시스, '강압 섭외' 논란에 입 연 박용택 \"출연은 선수 선택…논란 예상 못했다\" (2026-12-05)","https://www.newsis.com/view/NISX20261205_0003896993"),
("마이데일리, \"이대호·박용택 그럴 힘 없다\"…현역 동원 논란 '불꽃야구', PD 해명 들어보니 (2026-12-01)","https://mydaily.co.kr/page/view/2026120108004271400")],
note="확인일 2026-12-06 08:50 KST. 뉴시스와 마이데일리 기사를 직접 열어 대조했다."),
]
L.build(A,D)
IMG='https://insight2u.github.io/macro-research-hub/assets/graphics/daily-neutral-banner.png'
for a in A:
    f=f"/home/sandbox/macro-2330/journal-monday/{a['slug']}.html"; t=open(f,encoding='utf-8').read()
    ti=html.escape(a['title'],quote=True); de=html.escape(a['lead'],quote=True)
    t=re.sub(r'(<meta (?:name="description"|property="og:description"|name="twitter:description") content=")[^"]*',lambda m:m.group(1)+de,t)
    t=re.sub(r'(<meta (?:property="og:title"|name="twitter:title") content=")[^"]*',lambda m:m.group(1)+ti,t)
    t=re.sub(r'(<meta (?:property="og:image"|property="og:image:secure_url"|name="twitter:image") content=")[^"]*',lambda m:m.group(1)+IMG,t)
    open(f,'w',encoding='utf-8').write(t)
print('built',len(A))
