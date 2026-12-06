(()=>{const D={
 "ko": {
  "title": "오늘의 만평: 매듭지어진 선로, 떠나지 못하는 막차",
  "line": "황혼의 역, 시계는 막차 시각인 9시를 가리키고 신호는 빨간불. 선로는 신발끈처럼 단단히 묶였다.",
  "meaning": "논평·상징적 풍자. 8일 본교섭을 남겨 둔 철도 총파업 예고(10일 오전 9시)를 그렸습니다. 꼬인 협상은 묶인 선로, 9시는 파업 예고 시각, 황혼은 막차의 시간입니다. 장면과 사물은 상징이며 실제 발언이 아닙니다.",
  "heading": "12/6 · 만평",
  "image": "https://insight2u.github.io/macro-research-hub/assets/graphics/cartoon-20261206.jpg",
  "href": "archive/2026-12-06-cartoon.html"
 },
 "en": {
  "title": "Editorial cartoon: rails tied in a knot, the last train that cannot leave",
  "line": "At dusk the station clock points to nine, the signal is red, and the rails ahead are tied in a single huge knot.",
  "meaning": "Commentary and symbolic satire on the announced rail strike (9 a.m. on the 10th) with final talks due on the 8th: the knotted rails are the deadlocked talks, nine o'clock is the strike hour, dusk is the last train. Figures and scenes are symbolic, not actual statements. DailyShot original.",
  "heading": "12/6 · Editorial cartoon",
  "image": "https://insight2u.github.io/macro-research-hub/assets/graphics/cartoon-20261206.jpg",
  "href": "archive/2026-12-06-cartoon.html"
 }
};;const f=document.getElementById('nr-daily-cartoon');if(!f)return;let last='';function apply(){const l=document.documentElement.dataset.lang||'ko';if(last===l)return;last=l;const z=D[l]||D.en;f.lang=l;const h=f.querySelector('h2'),badge=h.querySelector('span');h.replaceChildren();if(badge)h.append(badge);h.append(z.heading);const a=f.querySelector('.today-cartoon-open');a.href=z.href;a.querySelector('img').src=z.image;a.querySelector('img').alt=z.title;const c=f.querySelector('figcaption');c.querySelector('strong').textContent=z.title;const p=c.querySelectorAll('p');p[0].textContent=z.line;p[1].textContent=z.meaning;}new MutationObserver(apply).observe(document.documentElement,{attributes:true,attributeFilter:['data-lang']});apply();})();