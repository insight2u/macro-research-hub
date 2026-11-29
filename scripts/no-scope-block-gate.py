#!/usr/bin/env python3
from pathlib import Path
import re,sys
labels=['검증\s*범위','Verification scope','Scope of verification','Scope of the check','Reporting scope','検証範囲','核验范围','Alcance de la verificación','確認範囲','核对范围','Alcance','核实范围','核查范围','确认范围','確認した範囲']
pat=re.compile(r'<(?:h[2-4]|summary)\b[^>]*>\s*(?:'+ '|'.join(labels)+r')\s*</',re.I)
bad=[str(p) for p in Path('.').rglob('*.html') if '.git' not in p.parts and pat.search(p.read_text())]
if bad:
 print('FAIL: standalone scope blocks prohibited. Use bottom key references only.');print('\n'.join(bad));sys.exit(1)
print('PASS: no standalone scope blocks in article HTML.')
