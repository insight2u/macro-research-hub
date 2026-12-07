#!/usr/bin/env python3
"""Image-only hero swap for existing 2026-12-07 articles. usage: swap_hero_1207.py <slug> <scene> "<alt>" """
import sys,re,shutil,os
from PIL import Image
slug,scene,alt=sys.argv[1:4]
root='/home/sandbox/macro-2330/'
f=root+f'2026-12-07-{slug}-ko.html'
base='https://insight2u.github.io/macro-research-hub/assets/img/'
png=f'/tmp/c3d/out/{scene}.png'
name=f'hero-20261207-{slug}'
im=Image.open(png).convert('RGB').resize((1600,900),Image.LANCZOS)
im.save(root+f'assets/img/{name}.jpg',quality=90)
im.resize((1200,675),Image.LANCZOS).crop((0,22,1200,652)).save(root+f'assets/img/{name}-og.jpg',quality=90)
s=open(f,encoding='utf-8').read()
# og / secure_url / twitter: any existing image url in meta
def meta_sub(s,prop,url):
    return re.sub(r'(<meta (?:property|name)="%s" content=")[^"]*(")'%re.escape(prop),r'\g<1>'+url+r'\2',s)
og=base+name+'-og.jpg';hero=base+name+'.jpg'
for p in ['og:image','og:image:secure_url','twitter:image']: s=meta_sub(s,p,og)
s=re.sub(r'(<meta property="og:image:width" content=")\d+(")',r'\g<1>1200\2',s)
s=re.sub(r'(<meta property="og:image:height" content=")\d+(")',r'\g<1>630\2',s)
s=re.sub(r'<figure><img class="hero"[^>]*>(<figcaption[^>]*>[^<]*</figcaption>)?</figure>',
 f'<figure><img class="hero" src="{hero}" alt="{alt}" width="1600" height="900" loading="eager"><figcaption class="image-credit">자체 제작 3D 렌더(Three.js(MIT 라이선스), 외부 이미지 소스 없음)</figcaption></figure>',s,count=1)
s=re.sub(r'(<meta property="og:image:type" content=")[^"]*(")',r'\g<1>image/jpeg\2',s)
if 'figcaption.image-credit' not in s: s=s.replace('</style>','figcaption.image-credit{font-size:.82rem;color:#6b7280;margin:.4rem 0 0}</style>',1)
assert 'googleusercontent' not in s and hero in s
open(f,'w',encoding='utf-8').write(s)
# production record
d=f'/home/sandbox/internal/img-replace-20261207/{slug}/'
os.makedirs(d,exist_ok=True)
shutil.copy(f'/tmp/c3d/scenes/{scene}.html',d+'scene.html');shutil.copy('/tmp/c3d/ed.js',d+'ed.js')
shutil.copy(root+f'assets/img/{name}.jpg',d+'hero.jpg');shutil.copy(root+f'assets/img/{name}-og.jpg',d+'og.jpg')
open(d+'README.txt','w').write('Self-made 3D render (Three.js r160, MIT license), no external image source. scene.html + ed.js (shared stage/post), rendered headless Chrome SwiftShader 1600x900, og 1200x630 crop. 2026-12-07 replacement of prior illustration-style image.\n')
print('ok',slug)
