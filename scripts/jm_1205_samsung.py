import sys,re
sys.path.insert(0,'/home/sandbox/macro-2330/scripts')
import jm_lib as L
A=[dict(slug='2026-12-05-samsung-third-circuit-standing',sec='음모론 검증소',badge='확인(판결문 직접 열람)',
title="삼성 고객정보 유출 집단소송, 항소법원이 막은 것은 '삼성의 책임'이 아니라 '소송 자격'이었다",
lead="판정: 확인. 미국 제3순회항소법원은 2022년 삼성전자 미국법인 고객정보 유출 사건의 원고 41명이 소송을 이어갈 헌법상 자격(원고적격)을 갖추지 못했다고 판단했다. 삼성의 보안이 적절했는지는 판단하지 않았다.",
facts=[("41명","원고 소비자 수(의견서 기준)"),("8/31 · 11/20","의견서 기재일 · 공개 게시·보도일"),("본안 미판단","삼성 보안의 적절성은 다루지 않음")],
blocks=[
("소문 1. 법원이 삼성의 보안은 문제없다고 확인했다","사실과 다르다. 의견서는 원고들이 연방법원에서 소송할 헌법상 자격이 없다고 판단했을 뿐 삼성의 보안 조치가 적절했는지는 판단하지 않았다. 원고적격이 없으면 본안을 판단할 권한도 없다. 더비즈와 법률신문도 같은 취지로 전했다."),
("소문 2. 소송은 이제 완전히 끝났다","단정할 수 없다. 1심은 재소송을 막는 방식(with prejudice)으로 기각했지만 항소법원은 이를 재소송이 가능한 방식(without prejudice)으로 수정하고 그 상태로 판결을 유지했다. 다만 소송 수정 신청은 이미 다섯 차례 소장을 냈고 증거개시 자료 제출 뒤에도 수정 요청이 없었다는 이유로 허용되지 않았다."),
("소문 3. 유출된 정보가 신원도용에 쓰일 만큼 민감했다","의견서 기준으로 그렇지 않다. 유출 항목은 이름, 생년월일(원고 중 한 명), 삼성 계정 정보, 연락처, 기기 식별번호(IMEI) 등으로 적혔고 사회보장번호·카드번호·비밀번호·생체정보는 포함되지 않았다. 재판부는 장래 피해가 가정에 기댄다고 보았다."),
("날짜가 두 개인 이유","의견서 첫 장에는 접수 2026년 6월 9일, 선고 8월 31일로 적혀 있다. 더비즈는 9월 2일자 보도에서 8월 31일 판결로 전했다. 반면 Justia와 미국 정부 판결문 데이터베이스 GovInfo의 게시일, 블룸버그로 보도는 11월 20일이다. 이 기사는 8월 31일을 의견서 기재일, 11월 20일을 공개 게시·보도일로 구분해 적는다."),
("사건 정보","사건번호 No. 25-1895, 1심은 뉴저지 연방지방법원(병합사건 1:23-md-03055)이다. 다지역소송위원회는 2023년 2월 관련 소송 16건을 병합했다(블룸버그로). 의견서는 판례로 구속력을 갖지 않는 비판례(nonprecedential) 의견이다."),
("독자가 기억할 구분","'삼성 승소'는 맞지만 '삼성의 보안 문제없음'은 아니다. 이 기사는 판결문과 보도에서 직접 확인한 내용만 적었다.")],
sources=[("제3순회항소법원 No. 25-1895 의견서(Justia 게시본)","https://law.justia.com/cases/federal/appellate-courts/ca3/25-1895/25-1895-2026-11-20.html"),
("GovInfo, 25-1895 In re: Samsung Electronics America Inc","https://www.govinfo.gov/app/details/USCOURTS-ca3-25-01895/USCOURTS-ca3-25-01895-0"),
("블룸버그로, Samsung Defeats Consumer Data-Breach Lawsuit at Third Circuit (2026.11.20)","https://news.bloomberglaw.com/litigation/samsung-defeats-consumer-data-breach-lawsuit-at-third-circuit"),
("더비즈, 삼성전자 美 개인정보 유출사건 집단소송 승소 (2026.09.02)","http://www.the-biz.co.kr/news/articleView.html?idxno=727164"),
("법률신문, 美 법원, 三電 고객정보 유출 소송 각하 (2026.11.25)","https://www.lawtimes.co.kr/news/articleView.html?idxno=229953")],
note="확인일 2026-12-05 08:25 KST. 의견서 본문과 GovInfo 게시 페이지, 더비즈, 법률신문 기사를 직접 열어 대조했다. 블룸버그로 기사는 앞부분만 열람했다. 도켓(PACER 등)은 확인하지 못했다.")]
L.build(A,'2026-12-05')
L.wire(A,'2026-12-05','삼성 고객정보 유출 소송의 항소심 판결을 판결문으로 확인했다.')
p='journal-monday/index.html'
s=open(p,encoding='utf-8').read()
m=list(re.finditer(r'<section class="lead2"[^>]*id="lead-2026-12-05">.*?</section>',s,flags=re.S))
print('lead2 blocks',len(m))
if len(m)>1:
    s=s[:m[0].start()]+s[m[0].end():]
open(p,'w',encoding='utf-8').write(s)
