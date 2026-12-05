import sys,re,html,subprocess
sys.path.insert(0,'/home/sandbox/macro-2330/scripts')
import jm_lib as L
ns={}
exec(open('/home/sandbox/macro-2330/scripts/jm_1206.py',encoding='utf-8').read().split('L.build')[0],ns)
A1=ns['A']
ns2={}
exec(open('/home/sandbox/macro-2330/scripts/jm_1206c.py',encoding='utf-8').read().split('ALL=A')[0],ns2)
A2=ns2['A']+ns2['B']
ns3={}
src=open('/home/sandbox/macro-2330/scripts/jm_1206d.py',encoding='utf-8').read()
exec(src.split('L.build')[0],ns3)
A3=ns3['A']
ALL=A2+A3
D='2026-12-06'
subprocess.run(['git','checkout','299a01b','--','journal-monday/index.html','journal-monday/sections.html'],cwd='/home/sandbox/macro-2330',check=True)
L.wire(ALL,D,"비트코인 양자컴 루머, 연준 50bp 확정설, 서장훈·엄지원 플러팅 의혹, 조권·구용규 열애설까지 오늘 9편을 출처로 확인했다.")
print('wired',len(ALL))
