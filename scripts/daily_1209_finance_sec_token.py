import sys; sys.path.insert(0,'scripts')
from mk1209 import *
A=dict(slug='2026-12-09-finance-sec-tokenized-crypto-custody-rule',desk='finance',category='마이다스의 Z-Tech',read='6분',
title='SEC가 연 토큰화 증권 수탁의 길: 순자본 2%·20% 헤어컷과 새 고객보호 규칙 15c3-6',
lead='미국 증권거래위원회(SEC)가 12월 8일 브로커딜러의 재무책임 규칙을 토큰화 증권과 비증권 가상자산까지 적용하는 개정안과 신규 규칙을 제안했다. 지니어스법 요건을 충족한 결제용 스테이블코인에는 2%, 일정 요건의 비증권 가상자산에는 20% 순자본 헤어컷을 적용하고, 새 규칙 15c3-6으로 비증권 가상자산 고객 보호 장치를 둔다.',
importance='전통 증권사가 고객의 가상자산을 직접 보관할 수 있는 길이 규제 문서로 처음 구체화됐다. JP모건, 골드만삭스 같은 대형 브로커딜러와 코인베이스, 크라켄 같은 가상자산 업체가 같은 규칙 무대에 서게 된다. 다만 비증권 가상자산은 증권투자자보호법(SIPA) 보호 대상이 아니라는 점을 SEC 스스로 명시했다.',
body=[
('h','무엇이 제안됐나'),
('p','SEC 보도자료(2026-126호)에 따르면 이번 제안은 1934년 증권거래법 아래 브로커딜러의 순자본, 고객 보호, 장부·기록, 보고, 통지, 증권 수량 확인 규칙을 토큰화 증권과 비증권 가상자산에 맞게 고치고, 비증권 가상자산 전용 고객 보호 규칙을 새로 만드는 내용이다. 폴 앳킨스 SEC 위원장은 브로커딜러가 고객을 대신해 비증권 가상자산을 수탁할 수 있는 명확한 경로를 제공하는 것이라고 설명했다.'),
('p','제안의 골자는 두 가지라고 앳킨스 위원장이 별도 성명에서 밝혔다. 첫째, 순자본 계산에서 어떤 비증권 가상자산에 기존 20% 헤어컷(시장성 있는 현물 상품에 적용되는 비율)을 적용할지 객관적 기준을 정하고, 지니어스법(GENIUS Act) 요건을 충족하는 결제용 스테이블코인에는 2% 헤어컷을 적용한다. 둘째, 규칙 15c3-3 개정과 신규 규칙 15c3-6으로 하나의 등록 법인이 전통 증권, 토큰화 증권, 비증권 가상자산을 함께 취급할 수 있게 한다.'),
('h','새 규칙 15c3-6이 정하는 것'),
('table',[['항목','제안 내용(SEC 성명·보도자료)'],['보유·통제 요건','비증권 가상자산에 대한 possession and control 요건 신설'],['고객 자금','비증권 가상자산 고객 자금에 대한 별도 준비금 요건'],['법적 보호','통일상법전(UCC) 제8편을 활용한 고객 보호 장치'],['SIPA 적용','비증권 가상자산은 증권투자자보호법 보호 대상이 아님을 명시']]),
('p','제이미 셀웨이 SEC 거래·시장 국장은 브로커딜러 재무책임 규칙이 오랫동안 투자자 보호의 규제 골격이었다며, 이를 가상자산으로 명시적으로 확장하는 것이라고 말했다.'),
('h','시장에는 어떤 의미인가'),
('p','CNBC는 이 제안이 JP모건과 골드만삭스처럼 브로커리지를 운영하는 대형 금융회사와 코인베이스, 크라켄처럼 블록체인 기반 금융 서비스를 모색해 온 디지털 우선 플랫폼 모두에 영향을 줄 수 있다고 전했다. 규제 불확실성이 전통 금융회사를 주저하게 했는데, 이번 제안이 토큰화가 시범 단계를 넘어 실제 금융상품으로 가는 문을 열 수 있다는 해석이다.'),
('p','다만 이 단계는 최종 규칙이 아니다. SEC는 연방관보 게재 뒤 60일간 공개 의견을 받는다. 최종안은 의견 수렴 뒤 확정되며, 적용 시점과 세부 비율은 바뀔 수 있다.'),
('h','앞으로 확인할 것'),
('ul',['60일 의견 수렴 기간에 대형 브로커딜러와 가상자산 업계가 제출하는 의견의 방향.','20% 헤어컷 대상 비증권 가상자산의 객관적 기준 최종 문구.','규칙 15c3-6의 최종 확정과 발효 시점.','토큰화 증권 수탁을 실제 상품으로 내놓는 첫 대형 브로커딜러.']),
('p','이 글은 투자 권유가 아니라 규제 제안의 내용을 정리한 기사다.'),
],
sources=[('SEC 보도자료 2026-126, SEC Proposes Amendments to Broker-Dealer Financial Responsibility Requirements for Crypto Assets (2026.12.08)','https://www.sec.gov/newsroom/press-releases/2026-126-sec-proposes-amendments-broker-dealer-financial-responsibility-requirements-crypto-assets'),
('SEC, 폴 앳킨스 위원장 성명: Statement on Proposed Amendments to Broker-Dealer Financial Responsibility Rules as Applied to Crypto Assets (2026.12.08)','https://www.sec.gov/newsroom/speeches-statements/atkins-120826-statement-proposed-amendments-broker-dealer-financial-responsibility-rules-applied-crypto-assets'),
('CNBC, Stock market today: Live updates(SEC 관련 항목) (2026.12.08)','https://www.cnbc.com/2026/12/07/stock-market-today-live-updates.html')],
note='기사 본문은 SEC 보도자료와 앳킨스 위원장 성명 원문, CNBC 라이브 페이지를 2026-12-09 04시경 KST에 직접 열어 확인한 내용이다.')
build(A,'finance','황동 손잡이가 달린 강철 금고 문 앞에 금화 토큰이 쌓이고 사슬 고리가 둘을 잇는 3D 렌더 이미지','report-2026-12-08-finance-bok-dissent-two-members-growth-41')
