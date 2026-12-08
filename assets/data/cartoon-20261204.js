(()=>{const D={
 "ko": {
  "title": "오늘의 만평: 저울 위의 보석함과 금고로 쏟아지는 금화",
  "line": "기운 저울과 법원 계단의 나무 망치, 금고로 쏟아지는 금화와 빈 양동이 — 오늘 아침판 기사들이 한 장의 그림으로.",
  "meaning": "논평·상징적 풍자. 대법원 확정 판결의 갈림, 미래기금으로 들어가는 초과세수와 지방의 가는 물줄기, 날짜가 비어 있는 탄핵 일정, 먼 배경의 갑신정변과 '윈드밀'·'폭설'·책 더미까지 — 오늘 아침판이 사물로 들어간 한 장입니다. 인물과 장면은 상징이며 실제 발언이 아닙니다.",
  "heading": "12/4 · 만평",
  "image": "https://insight2u.github.io/macro-research-hub/assets/graphics/cartoon-20261204.jpg",
  "href": "archive/2026-12-04-cartoon.html"
 },
 "en": {
  "title": "Editorial cartoon: A jewelry box on the scale, gold pouring into the vault",
  "line": "A tilted scale, a gavel on the courthouse steps, coins into a vault and empty buckets below — today's morning edition in one wordless picture.",
  "meaning": "Commentary and symbolic satire: a split Supreme Court ruling, surplus tax revenue flowing into the future fund while a thin stream reaches local governments, an impeachment calendar with blank dates, and small scenes of the 1884 coup, a new album, a box-office leader and a bestseller. Figures and scenes are symbolic, not actual statements. DailyShot original."
 }
};;const f=document.getElementById('nr-daily-cartoon');if(!f)return;let last='';function apply(){const l=document.documentElement.dataset.lang||'ko';if(last===l)return;last=l;const z=D[l]||D.en;f.lang=l;const h=f.querySelector('h2'),badge=h.querySelector('span');h.replaceChildren();if(badge)h.append(badge);h.append(z.heading);const a=f.querySelector('.today-cartoon-open');a.href=z.href;a.querySelector('img').src=z.image;a.querySelector('img').alt=z.title;const c=f.querySelector('figcaption');c.querySelector('strong').textContent=z.title;const p=c.querySelectorAll('p');p[0].textContent=z.line;p[1].textContent=z.meaning;}new MutationObserver(apply).observe(document.documentElement,{attributes:true,attributeFilter:['data-lang']});apply();})();