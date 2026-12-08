#!/usr/bin/env python3
"""Fail publication when a journal-monday toon image is not a self-made 3D render.

Chairman rule 2026-12-08: every 만평 image must be an in-house 3D render
(no 2D / 낙서풍 / 애니풍, no external or Drive-hosted images). Enforced by:
  1. every <img class="today-toon"> src in journal-monday pages is a LOCAL path
     under journal-monday/assets/ (no http(s), no drive links);
  2. the referenced file exists in the repo;
  3. the file is registered in scripts/toon-3d-manifest.json, which records the
     3D scene used to render it. An image absent from the manifest is treated
     as not verified 3D.
"""
from pathlib import Path
import json,re,sys
ROOT=Path(__file__).resolve().parents[1]
JM=ROOT/'journal-monday'
manifest=json.loads((ROOT/'scripts/toon-3d-manifest.json').read_text())
pages=[JM/'cartoons.html',JM/'index.html',JM/'sections.html']
bad=[]
for page in pages:
    if not page.is_file(): continue
    for m in re.finditer(r'<img[^>]*class="[^"]*today-toon[^"]*"[^>]*src="([^"]+)"', page.read_text()):
        src=m.group(1)
        rel=str((Path('journal-monday')/src).as_posix()) if not src.startswith(('journal-monday','http')) else src
        if src.startswith(('http://','https://')):
            bad.append(f'{page.name}: remote toon image {src}')
            continue
        if 'drive.google' in src:
            bad.append(f'{page.name}: drive-hosted toon image {src}')
            continue
        if not (ROOT/rel).is_file():
            bad.append(f'{page.name}: missing toon asset {rel}')
            continue
        rec=manifest.get(rel)
        if not rec:
            bad.append(f'{page.name}: {rel} not in toon-3d-manifest.json (3D render unverified)')
        elif rec.get('render')!='three.js':
            bad.append(f'{page.name}: {rel} manifest render={rec.get("render")!r}, expected three.js')
if bad:
    print('STOP: toon 3D-render gate failed:');[print(' -',b) for b in bad];sys.exit(1)
print('PASS: every journal-monday toon image is a local, manifest-registered 3D render.')
