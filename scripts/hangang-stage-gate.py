#!/usr/bin/env python3
"""Gate for the Hangang staging folder: no glued nttId, no long unspaced Hangul runs."""
import re,glob,html,sys
D='hangang-report-v3-stage-4c9f/'
bad=0
for f in sorted(glob.glob(D+'*.html')):
    t=open(f).read()
    for m in re.finditer(r'nttId=(\d+)',t):
        if len(m.group(1))>8: print('LONG nttId',f,m.group(1)); bad+=1
    body=re.sub(r'<(script|style)[^>]*>.*?</\1>','',t,flags=re.S)
    for txt in re.split(r'<[^>]+>',body):
        for m in re.finditer(r'[^\s]{22,}',html.unescape(txt)):
            s=m.group(0)
            if len(re.findall('[가-힣]',s))>=12 and 'http' not in s and 'dapt' not in s and s.count('·')<2 and '「' not in s:
                print('UNSPACED',f,s[:50]); bad+=1
print('FAIL' if bad else 'PASS: hangang stage gate',bad)
sys.exit(1 if bad else 0)
