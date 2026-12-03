(()=>{'use strict';const D={
 "ko": {
  "history": {
   "title": "오늘의 역사: 1884년 12월 4일, 우정국 밤의 삼일천하",
   "intro": "1884년 12월 4일 급진개화파가 정변을 일으켰다. 정령 14개조로 목표와 실패 원인을 다시 본다.",
   "href": "2026-12-04-history-1884-gapsin-coup-three-days-ko.html"
  }
 },
 "en": {
  "history": {
   "title": "On this day: December 4, 1884, the Gapsin Coup",
   "intro": "On December 4, 1884, radical reformers staged a coup that lasted three days. Read through its 14-point decree.",
   "href": "2026-12-04-history-1884-gapsin-coup-three-days-ko.html"
  }
 },
 "ja": {
  "history": {
   "title": "今日の歴史：1884年12月4日、甲申政変",
   "intro": "1884年12月4日、急進開化派が政変を起こし三日で失敗した。政令14か条で目的と限界を読む。",
   "href": "2026-12-04-history-1884-gapsin-coup-three-days-ko.html"
  }
 },
 "zh": {
  "history": {
   "title": "今日历史：1884年12月4日，甲申政变",
   "intro": "1884年12月4日激进开化派发动政变，三天即告失败。通过十四条政令回看其目标与局限。",
   "href": "2026-12-04-history-1884-gapsin-coup-three-days-ko.html"
  }
 },
 "es": {
  "history": {
   "title": "Hoy en la historia: 4 de diciembre de 1884, el golpe de Gapsin",
   "intro": "El 4 de diciembre de 1884 los reformistas radicales dieron un golpe que duró tres días. Se lee a través de su decreto de 14 puntos.",
   "href": "2026-12-04-history-1884-gapsin-coup-three-days-ko.html"
  }
 }
};;let last='';function sync(){const issue=document.querySelector('#nr-recent small');if(issue)issue.textContent='2026.12.04';const l=document.documentElement.dataset.lang||'ko';if(last===l)return;last=l;const q=D[l]||D.en;for(const [id,k] of [['president-series-feature','history']]){const e=document.getElementById(id);if(!e)continue;const a=e.querySelector('h2 a');if(a){a.textContent=q[k].title;a.href=q[k].href}e.querySelectorAll('a').forEach(a=>{a.href=q[k].href;if(!a.closest('h2'))a.textContent=({ko:'전문 읽기 →',en:'Read full article →',ja:'全文を読む →',zh:'阅读全文 →',es:'Leer texto completo →'})[l]||'Read full article →';});const p=e.querySelector('p');if(p)p.textContent=q[k].intro;if(k==='briefing'){const m=e.querySelector('div');if(m)m.textContent=({ko:'아침 브리핑',en:'Morning briefing',ja:'朝のブリーフィング',zh:'晨间简报',es:'Resumen de la mañana'})[l]+' · 2026.12.04 · 07:00 KST';}}}new MutationObserver(sync).observe(document.documentElement,{attributes:true,attributeFilter:['data-lang']});sync();})();