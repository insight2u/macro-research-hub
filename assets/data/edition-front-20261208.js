(()=>{'use strict';const D={
 "ko": {
  "history": {
   "title": "오늘의 역사: 1941년 12월 7일, 진주만 공격 85주년",
   "intro": "1941년 12월 7일 일본 해군이 진주만을 기습했다. 85주년을 맞아 그날의 숫자와 기억을 다시 본다.",
   "href": "2026-12-07-history-pearl-harbor-85th-anniversary-ko.html"
  }
 },
 "en": {
  "history": {
   "title": "On this day: December 7, 1941, the 85th anniversary of Pearl Harbor",
   "intro": "On December 7, 1941, the Imperial Japanese Navy struck Pearl Harbor. On the 85th anniversary, revisit the numbers and the memory.",
   "href": "2026-12-07-history-pearl-harbor-85th-anniversary-ko.html"
  }
 },
 "ja": {
  "history": {
   "title": "今日の歴史：1941年12月7日、真珠湾攻撃85年",
   "intro": "1941年12月7日、日本海軍が真珠湾を奇襲した。85年を迎え、あの日の数字と記憶を振り返る。",
   "href": "2026-12-07-history-pearl-harbor-85th-anniversary-ko.html"
  }
 },
 "zh": {
  "history": {
   "title": "今日历史：1941年12月7日，珍珠港事件85周年",
   "intro": "1941年12月7日，日本海军偷袭珍珠港。值此85周年之际，重温当天的数字与记忆。",
   "href": "2026-12-07-history-pearl-harbor-85th-anniversary-ko.html"
  }
 },
 "es": {
  "history": {
   "title": "Hoy en la historia: 7 de diciembre de 1941, 85.º aniversario de Pearl Harbor",
   "intro": "El 7 de diciembre de 1941 la Armada japonesa atacó Pearl Harbor. En su 85.º aniversario, se repasan las cifras y la memoria.",
   "href": "2026-12-07-history-pearl-harbor-85th-anniversary-ko.html"
  }
 }
};;let last='';function sync(){const issue=document.querySelector('#nr-recent small');if(issue)issue.textContent='2026.12.08';const l=document.documentElement.dataset.lang||'ko';if(last===l)return;last=l;const q=D[l]||D.en;for(const [id,k] of [['president-series-feature','history']]){const e=document.getElementById(id);if(!e)continue;const a=e.querySelector('h2 a');if(a){a.textContent=q[k].title;a.href=q[k].href}e.querySelectorAll('a').forEach(a=>{a.href=q[k].href;if(!a.closest('h2'))a.textContent=({ko:'전문 읽기 →',en:'Read full article →',ja:'全文を読む →',zh:'阅读全文 →',es:'Leer texto completo →'})[l]||'Read full article →';});const p=e.querySelector('p');if(p)p.textContent=q[k].intro;if(k==='briefing'){const m=e.querySelector('div');if(m)m.textContent=({ko:'아침 브리핑',en:'Morning briefing',ja:'朝のブリーフィング',zh:'晨间简报',es:'Resumen de la mañana'})[l]+' · 2026.12.08 · 07:00 KST';}}}new MutationObserver(sync).observe(document.documentElement,{attributes:true,attributeFilter:['data-lang']});sync();})();