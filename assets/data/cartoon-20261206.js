(()=>{const D={
 "ko": {
  "title": "오늘의 만평: 멈춘 열차 앞 빨간 신호, 풀리지 않는 네 고리",
  "line": "빨간 신호 앞에 선 열차, 맞물린 네 개의 고리, 눈금이 올라간 체온계, 막대가 솟는 칩 — 오늘 발행 기사들이 한 장의 그림으로.",
  "meaning": "논평·상징적 풍자. 철도 총파업 예고, 현대차그룹 순환출자 고리, 독감 입원 증가, 브로드컴 실적 발표 전 시장 눈높이를 그렸습니다. 인물과 장면은 상징이며 실제 발언이 아닙니다.",
  "heading": "12/6 · 만평",
  "image": "https://insight2u.github.io/macro-research-hub/assets/graphics/cartoon-20261206.svg",
  "href": "archive/2026-12-06-cartoon.html"
 },
 "en": {
  "title": "Editorial cartoon: A red signal before a stopped train, four linked rings",
  "line": "A red signal before a stopped train, four interlocking rings, a thermometer climbing, a chip with rising bars: today's articles in one wordless picture.",
  "meaning": "Commentary and symbolic satire: the announced rail strike, the circular-shareholding loops, rising flu hospitalizations and the wait for Broadcom results. Figures and scenes are symbolic, not actual statements. DailyShot original."
 }
};;const f=document.getElementById('nr-daily-cartoon');if(!f)return;let last='';function apply(){const l=document.documentElement.dataset.lang||'ko';if(last===l)return;last=l;const z=D[l]||D.en;f.lang=l;const h=f.querySelector('h2'),badge=h.querySelector('span');h.replaceChildren();if(badge)h.append(badge);h.append(z.heading);const a=f.querySelector('.today-cartoon-open');a.href=z.href;a.querySelector('img').src=z.image;a.querySelector('img').alt=z.title;const c=f.querySelector('figcaption');c.querySelector('strong').textContent=z.title;const p=c.querySelectorAll('p');p[0].textContent=z.line;p[1].textContent=z.meaning;}new MutationObserver(apply).observe(document.documentElement,{attributes:true,attributeFilter:['data-lang']});apply();})();