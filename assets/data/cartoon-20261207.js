(()=>{const D={
 "ko": {
  "title": "오늘의 만평: 최고점에 멈춘 진자, 숨 고르는 시장",
  "line": "거래소 홀, 황금 진자가 궤도의 최고점에 멈춰 섰다. 황소와 곰이 나란히 진자만 올려다보고, 바닥에는 위를 향한 화살표 그림자가 드리웠다.",
  "meaning": "논평·상징적 풍자. 20년 만의 기준금리 인상이 유력시되는 12월 FOMC를 앞둔 시장을 그렸습니다. 멈춰 선 진자는 결정 직전의 연준, 함께 올려다보는 황소와 곰은 방향을 기다리는 투자자, 화살표 그림자는 시장이 예상하는 인상의 방향입니다. 장면과 사물은 상징이며 실제 발언이 아닙니다.",
  "heading": "12/7 · 만평",
  "image": "https://insight2u.github.io/macro-research-hub/assets/graphics/cartoon-20261207.jpg",
  "href": "archive/2026-12-07-cartoon.html"
 },
 "en": {
  "title": "Editorial cartoon: the pendulum frozen at its peak, a market holding its breath",
  "line": "In the exchange hall a golden pendulum hangs frozen at the top of its arc. Bull and bear stand side by side, gazing up, while its shadow stretches across the floor as an upward arrow.",
  "meaning": "Commentary and symbolic satire on markets awaiting the December FOMC, where a first rate hike in 20 years is widely expected: the frozen pendulum is the Fed on the brink of a decision, the bull and bear watching together are investors waiting for direction, and the arrow shadow is the hike the market expects. Figures and scenes are symbolic, not actual statements. DailyShot original.",
  "heading": "12/7 · Editorial cartoon",
  "image": "https://insight2u.github.io/macro-research-hub/assets/graphics/cartoon-20261207.jpg",
  "href": "archive/2026-12-07-cartoon.html"
 }
};;const f=document.getElementById('nr-daily-cartoon');if(!f)return;let last='';function apply(){const l=document.documentElement.dataset.lang||'ko';if(last===l)return;last=l;const z=D[l]||D.en;f.lang=l;const h=f.querySelector('h2'),badge=h.querySelector('span');h.replaceChildren();if(badge)h.append(badge);h.append(z.heading);const a=f.querySelector('.today-cartoon-open');a.href=z.href;a.querySelector('img').src=z.image;a.querySelector('img').alt=z.title;const c=f.querySelector('figcaption');c.querySelector('strong').textContent=z.title;const p=c.querySelectorAll('p');p[0].textContent=z.line;p[1].textContent=z.meaning;}new MutationObserver(apply).observe(document.documentElement,{attributes:true,attributeFilter:['data-lang']});apply();})();