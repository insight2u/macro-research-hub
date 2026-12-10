(()=>{const D={
  "ko": {
    "title": "오늘의 만평: 주유기는 아래로, 장바구니는 위로",
    "line": "주유기 옆 화살표는 아래를, 식료품 바구니 옆 화살표는 위를 가리킨다.",
    "meaning": "논평·상징적 풍자. 미국 노동통계국의 11월 물가에서 휘발유는 전월보다 8.6% 내렸지만 가정용 식품은 0.6% 올랐습니다. 두 수치는 계절조정 기준입니다. DailyShot 자체 제작 3D 렌더.",
    "alt": "빈 화면이 달린 초록색 주유기와 아래 화살표, 사과와 빵을 담은 바구니와 위 화살표를 놓은 글자 없는 3D 만평.",
    "heading": "12/11 · 만평",
    "image": "https://lh3.googleusercontent.com/d/1BsXeglDyt_HD3QB8K-rFyvwZQawuq4Sr",
    "href": "archive/2026-12-11-cartoon.html"
  },
  "en": {
    "title": "Editorial cartoon: fuel down, groceries up",
    "line": "The arrow beside the fuel pump points down, and the one beside the grocery basket points up.",
    "meaning": "Symbolic commentary on November U.S. consumer prices: gasoline fell 8.6% and food at home rose 0.6% from October, seasonally adjusted. Original DailyShot 3D render.",
    "alt": "Text-free 3D rendering of a fuel pump with a down arrow and a grocery basket with an up arrow.",
    "heading": "12/11 · Editorial cartoon",
    "image": "https://lh3.googleusercontent.com/d/1BsXeglDyt_HD3QB8K-rFyvwZQawuq4Sr",
    "href": "archive/2026-12-11-cartoon.html"
  }
};;const f=document.getElementById('nr-daily-cartoon');if(!f)return;let last='';function apply(){const l=document.documentElement.dataset.lang||'ko';if(last===l)return;last=l;const z=D[l]||D.en;f.lang=l;const h=f.querySelector('h2'),badge=h.querySelector('span');h.replaceChildren();if(badge)h.append(badge);h.append(z.heading);const a=f.querySelector('.today-cartoon-open');a.href=z.href;a.querySelector('img').src=z.image;a.querySelector('img').alt=z.alt||z.title;const c=f.querySelector('figcaption');c.querySelector('strong').textContent=z.title;const p=c.querySelectorAll('p');p[0].textContent=z.line;p[1].textContent=z.meaning;}new MutationObserver(apply).observe(document.documentElement,{attributes:true,attributeFilter:['data-lang']});apply();})();