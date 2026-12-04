(()=>{'use strict';const D={
 "report-2026-12-05-economy-kospi-crash-openai-sidecar": {
  "ko": {
   "title": "코스피 5.01% 급락한 5,241.55, 오픈AI 매출 정체 보도에 7거래일 랠리 끝",
   "summary": "12월 4일 코스피는 276.72포인트(5.01%) 내린 5,241.55로 마감했고 코스닥은 5.92% 내린 711.39를 기록했다. 월스트리트저널의 오픈AI 매출 정체 보도가 AI 반도체주 매도로 번졌다. 숫자와 해석을 나눠 정리한다(기준일: 2026-12-04 마감, 연합뉴스·조선비즈·동아일보·한국경제).",
   "href": "2026-12-05-economy-kospi-crash-openai-sidecar-ko.html"
  }
 }
};function apply(){const l=document.documentElement.dataset.lang||'ko';for(const a of document.querySelectorAll('#nr-article-grid .nr-card[data-article-id]')){const all=D[a.dataset.articleId];if(!all)continue;const z=all[l]||all.en;a.setAttribute('translate','no');const h=a.querySelector('h3'),p=a.querySelector('p');if(a.dataset.articleId==='report-2026-12-05-morning-briefing'){const b=a.querySelector('b');const label=({ko:'아침 브리핑',en:'Morning briefing',ja:'朝のブリーフィング',zh:'晨间简报',es:'Resumen de la mañana'})[l]||'Morning briefing';if(b&&b.textContent!==label+' · 2026.12.05')b.textContent=label+' · 2026.12.05';}if(h&&h.textContent!==z.title)h.textContent=z.title;if(p&&p.textContent!==z.summary)p.textContent=z.summary;}}new MutationObserver(apply).observe(document.documentElement,{attributes:true,attributeFilter:['data-lang']});const grid=document.getElementById('nr-article-grid');if(grid)new MutationObserver(apply).observe(grid,{childList:true,subtree:true});apply();})();