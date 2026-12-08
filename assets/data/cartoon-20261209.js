(()=>{const D={
 "ko": {
  "title": "오늘의 만평: 용수철에서 튀어 오른 붉은 공, 멈춰 선 저울",
  "line": "어두운 무대 위, 눌렸던 황동 용수철에서 붉은 공이 높이 튀어 오르고 그 아래 잔상이 남아 있다. 옆에는 황동 저울이 양쪽 접시를 수평으로 맞춘 채 멈춰 서 있다.",
  "meaning": "논평·상징적 풍자. 8일 코스피가 2.00% 반등한 흐름과 그날 밤 예정된 연준의 금리 결정을 그렸습니다. 용수철에서 튀어 오른 붉은 공은 급락 뒤 반등한 시장, 수평을 맞춘 채 멈춰 선 저울은 결정을 앞두고 무게를 재는 연준입니다. 장면과 사물은 상징이며 실제 발언이 아닙니다.",
  "alt": "어두운 무대 위, 황동 용수철 위로 붉은 공이 높이 튀어 오르고 그 아래에 옅은 잔상 세 개가 이어져 있으며, 오른쪽에는 황동 저울이 두 접시를 수평으로 맞춘 채 서 있는 3D 만평. 그림에 글자나 인물은 없습니다. DailyShot 자체 제작 3D 렌더.",
  "heading": "12/9 · 만평",
  "image": "https://insight2u.github.io/macro-research-hub/assets/graphics/cartoon-20261209.jpg",
  "href": "archive/2026-12-09-cartoon.html"
 },
 "en": {
  "title": "Editorial cartoon: a red ball off a spring, a balance standing still",
  "line": "On a dark stage a red ball bounces high off a compressed brass spring, leaving a faint trail, while a brass balance stands still with both pans level.",
  "meaning": "Commentary and symbolic satire on the KOSPI rebound (+2.00%) on December 8 and the Fed rate decision due the next day (US time): the red ball off the spring is the rebounding market, the still balance is the Fed weighing its decision. Figures and scenes are symbolic, not actual statements. DailyShot original.",
  "alt": "A 3D cartoon on a dark stage: a red ball bounces high off a compressed brass spring with three faint ghost images trailing below, and a brass balance stands with both pans level. No text or people in the image. DailyShot original 3D render.",
  "heading": "12/9 · Editorial cartoon",
  "image": "https://insight2u.github.io/macro-research-hub/assets/graphics/cartoon-20261209.jpg",
  "href": "archive/2026-12-09-cartoon.html"
 }
};;const f=document.getElementById('nr-daily-cartoon');if(!f)return;let last='';function apply(){const l=document.documentElement.dataset.lang||'ko';if(last===l)return;last=l;const z=D[l]||D.en;f.lang=l;const h=f.querySelector('h2'),badge=h.querySelector('span');h.replaceChildren();if(badge)h.append(badge);h.append(z.heading);const a=f.querySelector('.today-cartoon-open');a.href=z.href;a.querySelector('img').src=z.image;a.querySelector('img').alt=z.alt||z.title;const c=f.querySelector('figcaption');c.querySelector('strong').textContent=z.title;const p=c.querySelectorAll('p');p[0].textContent=z.line;p[1].textContent=z.meaning;}new MutationObserver(apply).observe(document.documentElement,{attributes:true,attributeFilter:['data-lang']});apply();})();