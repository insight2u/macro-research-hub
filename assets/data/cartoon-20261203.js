(()=>{const D={
 "ko": {
  "title": "오늘의 만평: 자정을 넘긴 예산서와 빈 의자의 별",
  "line": "자정을 넘긴 시계와 장부 더미, 빈 의자 위의 안경과 별 하나 — 오늘 아침판 기사들이 한 장의 그림으로.",
  "meaning": "논평·상징적 풍자. 시한일의 밤을 넘겨 통과된 예산안, 떠난 투자의 신의 빈 의자, 다리 위에서 만난 두 기관차, 눈 덮인 클래퍼보드와 두 자루의 마이크까지 — 오늘 아침판이 사물로 들어간 한 장입니다. 인물과 장면은 상징이며 실제 발언이 아닙니다.",
  "heading": "12/3 · 만평",
  "image": "https://insight2u.github.io/macro-research-hub/assets/graphics/cartoon-20261203.jpg",
  "href": "archive/2026-12-03-cartoon.html"
 },
 "en": {
  "title": "Editorial cartoon: Budget ledgers past midnight, a star over an empty chair",
  "line": "A clock past midnight, a stack of ledgers, glasses on an empty chair and one bright star — today's morning edition in one wordless picture.",
  "meaning": "Commentary and symbolic satire: the budget passed past its deadline night, the investor's empty chair, two locomotives meeting on a bridge, a snow-dusted clapperboard and two microphones. Figures and scenes are symbolic, not actual statements. DailyShot original."
 }
};;const f=document.getElementById('nr-daily-cartoon');if(!f)return;let last='';function apply(){const l=document.documentElement.dataset.lang||'ko';if(last===l)return;last=l;const z=D[l]||D.en;f.lang=l;const h=f.querySelector('h2'),badge=h.querySelector('span');h.replaceChildren();if(badge)h.append(badge);h.append(z.heading);const a=f.querySelector('.today-cartoon-open');a.href=z.href;a.querySelector('img').src=z.image;a.querySelector('img').alt=z.title;const c=f.querySelector('figcaption');c.querySelector('strong').textContent=z.title;const p=c.querySelectorAll('p');p[0].textContent=z.line;p[1].textContent=z.meaning;}new MutationObserver(apply).observe(document.documentElement,{attributes:true,attributeFilter:['data-lang']});apply();})();