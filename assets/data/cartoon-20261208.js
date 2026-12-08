(()=>{const D={
 "ko": {
  "title": "오늘의 만평: 기울어진 웨이퍼 탑, 붉은 구간의 다이얼",
  "line": "어두운 방, 검은 원판을 쌓은 탑이 한쪽으로 기울고 바닥에는 원판 세 장과 금색 동전이 떨어져 있다. 옆의 황동 다이얼 바늘은 붉은 구간을 가리킨다.",
  "meaning": "논평·상징적 풍자. 반도체·기술주가 흔들린 8일 시장과 12월 FOMC를 앞둔 긴장을 그렸습니다. 기울어진 원판 탑은 쏠림이 커진 기술주, 쓰러진 원판과 동전은 빠져나간 자금, 붉은 구간의 다이얼은 연준의 결정을 기다리는 시장의 긴장입니다. 장면과 사물은 상징이며 실제 발언이 아닙니다.",
  "alt": "어두운 방 안, 검은 원판 16장이 쌓인 탑이 오른쪽으로 크게 기울어 있고, 바닥에는 쓰러진 원판 3장과 금색 동전 1개가 놓여 있으며, 오른쪽에는 황동 테두리 다이얼의 바늘이 붉은 구간을 가리키는 3D 만평. 그림에 글자나 인물은 없습니다. DailyShot 자체 제작 3D 렌더.",
  "heading": "12/8 · 만평",
  "image": "https://insight2u.github.io/macro-research-hub/assets/graphics/cartoon-20261208.jpg",
  "href": "archive/2026-12-08-cartoon.html"
 },
 "en": {
  "title": "Editorial cartoon: a leaning tower of discs, a dial in the red",
  "line": "In a dark room a tower of black discs leans to one side, three discs and a gold coin lie on the floor, and the needle of a brass dial points into the red zone.",
  "meaning": "Commentary and symbolic satire on the December 8 tech and chip selloff ahead of the December FOMC: the leaning tower is crowded tech exposure, the fallen discs and coin are money drawn out, and the dial in the red is the market tension. Figures and scenes are symbolic, not actual statements. DailyShot original.",
  "alt": "A 3D cartoon in a dark room: a tower of 16 black discs leans heavily to the right, three fallen discs and one gold coin lie on the floor, and a brass-rimmed dial has its needle pointing into the red zone. No text or people in the image. DailyShot original 3D render.",
  "heading": "12/8 · Editorial cartoon",
  "image": "https://insight2u.github.io/macro-research-hub/assets/graphics/cartoon-20261208.jpg",
  "href": "archive/2026-12-08-cartoon.html"
 }
};;const f=document.getElementById('nr-daily-cartoon');if(!f)return;let last='';function apply(){const l=document.documentElement.dataset.lang||'ko';if(last===l)return;last=l;const z=D[l]||D.en;f.lang=l;const h=f.querySelector('h2'),badge=h.querySelector('span');h.replaceChildren();if(badge)h.append(badge);h.append(z.heading);const a=f.querySelector('.today-cartoon-open');a.href=z.href;a.querySelector('img').src=z.image;a.querySelector('img').alt=z.alt||z.title;const c=f.querySelector('figcaption');c.querySelector('strong').textContent=z.title;const p=c.querySelectorAll('p');p[0].textContent=z.line;p[1].textContent=z.meaning;}new MutationObserver(apply).observe(document.documentElement,{attributes:true,attributeFilter:['data-lang']});apply();})();