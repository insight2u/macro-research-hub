import re
T="오늘의 만평: 기울어진 웨이퍼 탑, 붉은 구간의 다이얼"
ALT="어두운 방 안, 검은 원판 16장이 쌓인 탑이 오른쪽으로 크게 기울어 있고, 바닥에는 쓰러진 원판 3장과 금색 동전 1개가 놓여 있으며, 오른쪽에는 황동 테두리 다이얼의 바늘이 붉은 구간을 가리키는 3D 만평. 그림에 글자나 인물은 없습니다. 장면과 사물은 상징이며 실제 인물·발언·제품 사진이 아닙니다. DailyShot 자체 제작 3D 렌더."
LINE="어두운 방, 검은 원판을 쌓은 탑이 한쪽으로 기울고 바닥에는 원판 세 장과 금색 동전이 떨어져 있다. 옆의 황동 다이얼 바늘은 붉은 구간을 가리킨다."
MEAN="논평·상징적 풍자. 반도체·기술주가 흔들린 8일 시장과 12월 FOMC를 앞둔 긴장을 그렸습니다. 기울어진 원판 탑은 쏠림이 커진 기술주, 쓰러진 원판과 동전은 빠져나간 자금, 붉은 구간의 다이얼은 연준의 결정을 기다리는 시장의 긴장입니다. 장면과 사물은 상징이며 실제 발언이 아닙니다."
HEAD="12/8 · 만평"
H=open('archive/2026-12-07-cartoon.html').read()
H=H.replace('20261207','20261208').replace('2026-12-07T07:50','2026-12-08T11:40').replace('2026.12.07','2026.12.08')
H=H.replace('오늘의 만평: 최고점에 멈춘 진자, 숨 고르는 시장',T)
H=re.sub(r'alt="[^"]*"','alt="%s"'%ALT,H,1)
H=re.sub(r'<figcaption>.*?</figcaption>','<figcaption>%s 장면과 사물은 상징이며 실제 인물·발언·제품 사진이 아닙니다. DailyShot 자체 제작 3D 렌더.</figcaption>'%LINE,H,1,flags=re.S)
body='''<h2>그림 읽는 법</h2>
<p>그림에는 글자도 인물도 없습니다. 검은 원판 탑, 바닥의 원판과 동전, 붉은 구간을 가리키는 다이얼 세 가지만 보세요.</p>
<h2>기울어진 탑</h2>
<p>원판 16장이 쌓인 탑이 한쪽으로 기울었습니다. 반도체·기술주에 쏠렸던 시장이 흔들린 모습을 상징합니다. 쓰러진 원판 세 장과 금색 동전 한 개는 빠져나간 자금을 뜻합니다. (<a href="../2026-12-08-morning-briefing-ko.html">모닝 브리핑</a>)</p>
<h2>붉은 구간의 다이얼</h2>
<p>오른쪽 다이얼의 바늘은 붉은 구간을 가리킵니다. 12월 연방공개시장위원회(FOMC)를 앞두고 시장이 느끼는 긴장입니다. 어느 쪽으로 움직일지는 정해지지 않았고, 그림은 상황을 상징할 뿐 전망이나 권유가 아닙니다.</p>
<h2>출처</h2><ol><li>제작: DailyShot 자체 제작 3D 렌더(Three.js(MIT 라이선스), 외부 이미지 소스 없음). 장면과 사물은 상징이며 실제 인물·발언·제품 사진이 아닙니다.</li></ol></main>'''
H=re.sub(r'<h2>그림 읽는 법</h2>.*?</main>',body,H,1,flags=re.S)
open('archive/2026-12-08-cartoon.html','w').write(H)
J=open('assets/data/cartoon-20261207.js').read()
J=J.replace('20261207','20261208').replace('2026-12-07','2026-12-08')
J=re.sub(r'"title": "오늘의 만평[^"]*"','"title": "%s"'%T,J)
J=re.sub(r'("ko": \{.*?"line": )"[^"]*"',lambda m:m.group(1)+'"%s"'%LINE,J,1,flags=re.S)
J=re.sub(r'("ko": \{.*?"meaning": )"[^"]*"',lambda m:m.group(1)+'"%s"'%MEAN,J,1,flags=re.S)
J=J.replace('12/7 ·','12/8 ·')
J=re.sub(r'"title": "Editorial cartoon[^"]*"','"title": "Editorial cartoon: a leaning tower of discs, a dial in the red"',J)
J=re.sub(r'"line": "In the exchange[^"]*"','"line": "In a dark room a tower of black discs leans to one side, three discs and a gold coin lie on the floor, and the needle of a brass dial points into the red zone."',J)
J=re.sub(r'"meaning": "Commentary[^"]*"','"meaning": "Commentary and symbolic satire on the December 8 tech and chip selloff ahead of the December FOMC: the leaning tower is crowded tech exposure, the fallen discs and coin are money drawn out, and the dial in the red is the market tension. Figures and scenes are symbolic, not actual statements. DailyShot original."',J)
open('assets/data/cartoon-20261208.js','w').write(J)
I=open('index.html').read()
s=I.index('<figure class="nr-daily-cartoon"');e=I.index('</figure>',s)+9
F=I[s:e].replace('2026-12-07','2026-12-08').replace('12/7 · 만평','12/8 · 만평').replace('20261207','20261208').replace('오늘의 만평: 최고점에 멈춘 진자, 숨 고르는 시장',T)
F=re.sub(r'<p>거래소 홀.*?</p><p>논평·상징적 풍자.*?</p>','<p>%s</p><p>논평·상징적 풍자. 장면과 사물은 상징이며 실제 인물·발언·제품 사진이 아닙니다.</p>'%LINE,F,1,flags=re.S)
I=I[:s]+F+I[e:]
I=I.replace('cartoon-20261207.js?v=20261207-0645','cartoon-20261208.js?v=20261208-1140')
open('index.html','w').write(I)
