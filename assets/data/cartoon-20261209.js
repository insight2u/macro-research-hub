(()=>{const D={
 "ko": {
  "title": "오늘의 만평: 용수철에서 튀어 오른 붉은 공, 멈춰 선 저울",
  "line": "어두운 무대 위, 눌렸던 황동 용수철에서 붉은 공이 높이 튀어 오르고 잔상이 이어진다. 수평을 맞춘 황동 저울 꼭대기에는 작은 검은 고양이가 올라앉아 공을 올려다본다.",
  "meaning": "논평·상징적 풍자. 8일 코스피가 2.00% 반등한 흐름과 그날 밤 예정된 연준의 금리 결정을 그렸습니다. 튀어 오른 붉은 공은 급락 뒤 반등한 시장, 수평의 저울은 결정을 앞둔 연준입니다. 저울 위 고양이가 묻습니다. '공은 이미 튀었는데, 저울은 왜 아직인가요?' 답은 오늘 밤 연준의 몫입니다. 장면과 사물은 상징이며 실제 발언이 아닙니다.",
  "alt": "어두운 무대 위, 황동 용수철 위로 붉은 공이 높이 튀어 오르고 옅은 잔상 두 개가 아래로 이어지며, 오른쪽 황동 저울은 두 접시를 수평으로 맞춘 채 서 있고, 저울 기둥 꼭대기에 작은 검은 고양이가 올라앉아 공을 올려다보는 3D 만평. 그림에 글자나 인물은 없습니다. 장면과 사물은 상징이며 실제 인물·발언·제품 사진이 아닙니다. DailyShot 자체 제작 3D 렌더.",
  "heading": "12/9 · 만평",
  "image": "https://insight2u.github.io/macro-research-hub/assets/graphics/cartoon-20261209.jpg",
  "href": "archive/2026-12-09-cartoon.html"
 },
 "en": {
  "title": "Editorial cartoon: a red ball off a spring, a balance standing still",
  "line": "On a dark stage a red ball bounces high off a compressed brass spring, leaving a faint trail, while a small black cat sits atop a level brass balance and looks up at the ball.",
  "meaning": "Commentary and symbolic satire on the KOSPI rebound (+2.00%) on December 8 and the Fed rate decision due that night (US time): the red ball off the spring is the rebounding market, the level balance is the Fed weighing its decision, and the small black cat on top asks why the scale still waits when the ball has already jumped. Figures and scenes are symbolic, not actual statements. DailyShot original.",
  "alt": "A 3D cartoon on a dark stage: a red ball bounces high off a compressed brass spring with faint ghost trails below, a brass balance stands level, and a small black cat sits on top of the balance column looking up at the ball. No text or people in the image. DailyShot original 3D render.",
  "heading": "12/9 · Editorial cartoon",
  "image": "https://insight2u.github.io/macro-research-hub/assets/graphics/cartoon-20261209.jpg",
  "href": "archive/2026-12-09-cartoon.html"
 }
};;const f=document.getElementById('nr-daily-cartoon');if(!f)return;let last='';function apply(){const l=document.documentElement.dataset.lang||'ko';if(last===l)return;last=l;const z=D[l]||D.en;f.lang=l;const h=f.querySelector('h2'),badge=h.querySelector('span');h.replaceChildren();if(badge)h.append(badge);h.append(z.heading);const a=f.querySelector('.today-cartoon-open');a.href=z.href;a.querySelector('img').src=z.image;a.querySelector('img').alt=z.alt||z.title;const c=f.querySelector('figcaption');c.querySelector('strong').textContent=z.title;const p=c.querySelectorAll('p');p[0].textContent=z.line;p[1].textContent=z.meaning;}new MutationObserver(apply).observe(document.documentElement,{attributes:true,attributeFilter:['data-lang']});apply();})();