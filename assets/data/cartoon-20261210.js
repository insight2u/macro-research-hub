(()=>{const D={
 "ko": {
  "title": "오늘의 만평: 무거운 금리 추, 공중에 들린 작은 집",
  "line": "어두운 무대 위, 커다란 금속 저울의 왼쪽 접시에 무거운 추가 놓여 바닥으로 처지고, 오른쪽 접시의 작은 집은 공중으로 들려 있다. 추 옆으로 붉은 상승 화살표가 솟고, 들린 집 주변으로 동전이 흩날린다.",
  "meaning": "논평·상징적 풍자. 미 연준이 12월 9일(현지 시간) 기준금리를 0.25%p 올린 4.00~4.25%로 결정했고, 국내 코픽스는 3.62%로 2년 8개월 만의 최고를 기록했습니다. 무거운 금리 추가 작은 집을 공중으로 들어 올리는 모습은 오르는 이자와 전세 부담에 흔들리는 서민의 주거를 상징합니다. 장면과 사물은 상징이며 실제 인물·발언·제품 사진이 아닙니다.",
  "alt": "어두운 무대 위, 금속 저울의 왼쪽 접시에는 무거운 추가 놓여 바닥 가까이 처지고 그 옆으로 붉은 상승 화살표 두 개가 솟아 있으며, 오른쪽 접시에는 지붕이 붉은 작은 집이 공중으로 들려 있고 주변에 동전 여러 개가 흩날리는 3D 만평. 그림에 글자나 인물은 없습니다. 장면과 사물은 상징이며 실제 인물·발언·제품 사진이 아닙니다. DailyShot 자체 제작 3D 렌더.",
  "heading": "12/10 · 만평",
  "image": "https://insight2u.github.io/macro-research-hub/assets/graphics/cartoon-20261210.jpg",
  "href": "archive/2026-12-10-cartoon.html"
},
 "en": {
  "title": "Editorial cartoon: a heavy rate weight, a small house lifted into the air",
  "line": "On a dark stage, a heavy weight sinks the left pan of a large metal balance while a small house on the right pan floats high, red rising arrows springing beside the weight and coins scattering around the lifted house.",
  "meaning": "Commentary and symbolic satire on the Fed's 25bp rate hike to 4.00-4.25% on December 9 (local time) and Korea's COFIX at 3.62%, a 32-month high: the heavy rate weight lifting the small house into the air stands for households shaken by rising interest and jeonse costs. Figures and scenes are symbolic, not actual statements. DailyShot original.",
  "alt": "A 3D cartoon on a dark stage: a heavy weight pulls the left pan of a metal balance toward the floor with two red rising arrows beside it, while a small red-roofed house on the right pan floats in the air with coins scattering around. No text or people in the image. Figures and scenes are symbolic. DailyShot original 3D render.",
  "heading": "12/10 · Editorial cartoon",
  "image": "https://insight2u.github.io/macro-research-hub/assets/graphics/cartoon-20261210.jpg",
  "href": "archive/2026-12-10-cartoon.html"
}
};;const f=document.getElementById('nr-daily-cartoon');if(!f)return;let last='';function apply(){const l=document.documentElement.dataset.lang||'ko';if(last===l)return;last=l;const z=D[l]||D.en;f.lang=l;const h=f.querySelector('h2'),badge=h.querySelector('span');h.replaceChildren();if(badge)h.append(badge);h.append(z.heading);const a=f.querySelector('.today-cartoon-open');a.href=z.href;a.querySelector('img').src=z.image;a.querySelector('img').alt=z.alt||z.title;const c=f.querySelector('figcaption');c.querySelector('strong').textContent=z.title;const p=c.querySelectorAll('p');p[0].textContent=z.line;p[1].textContent=z.meaning;}new MutationObserver(apply).observe(document.documentElement,{attributes:true,attributeFilter:['data-lang']});apply();})();