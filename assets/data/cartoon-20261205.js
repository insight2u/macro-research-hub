(()=>{const D={
 "ko": {
  "title": "오늘의 만평: 주인 없는 트로피와 혼자 선 로봇 가수",
  "line": "1위 시상대 위의 작은 로봇 가수와 주인 없는 황금 트로피, 홀로 선 마이크 스탠드 — 오늘 발행 기사들이 한 장의 그림으로.",
  "meaning": "논평·상징적 풍자. AI 가상 가수의 음악방송 첫 1위, 받을 사람이 없는 트로피와 갈 곳을 잃은 저작권료, 물어 볼 사람이 없는 질문을 그렸습니다. 인물과 장면은 상징이며 실제 발언이 아닙니다.",
  "heading": "12/5 · 만평",
  "image": "https://insight2u.github.io/macro-research-hub/assets/graphics/cartoon-20261205.jpg",
  "href": "archive/2026-12-05-cartoon.html"
 },
 "en": {
  "title": "Editorial cartoon: A trophy with no owner, a robot singer alone on the podium",
  "line": "A small robot singer on the winner's podium, a golden trophy with no one to receive it, and an empty MC stand — today's articles in one wordless picture.",
  "meaning": "Commentary and symbolic satire: an AI virtual singer's first #1 on a terrestrial music show, a trophy with no recipient, royalties with nowhere to go, and a question with no one to ask. Figures and scenes are symbolic, not actual statements. DailyShot original."
 }
};;const f=document.getElementById('nr-daily-cartoon');if(!f)return;let last='';function apply(){const l=document.documentElement.dataset.lang||'ko';if(last===l)return;last=l;const z=D[l]||D.en;f.lang=l;const h=f.querySelector('h2'),badge=h.querySelector('span');h.replaceChildren();if(badge)h.append(badge);h.append(z.heading);const a=f.querySelector('.today-cartoon-open');a.href=z.href;a.querySelector('img').src=z.image;a.querySelector('img').alt=z.title;const c=f.querySelector('figcaption');c.querySelector('strong').textContent=z.title;const p=c.querySelectorAll('p');p[0].textContent=z.line;p[1].textContent=z.meaning;}new MutationObserver(apply).observe(document.documentElement,{attributes:true,attributeFilter:['data-lang']});apply();})();