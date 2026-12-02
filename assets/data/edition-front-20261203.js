(()=>{'use strict';const D={
 "ko": {
  "briefing": {
   "title": "12월 3일 아침 브리핑: 825조 예산 시한일 통과",
   "intro": "예산안(총지출 825조260억원)이 법정 시한일인 2일 본회의를 통과했다. 5년 만의 순증. 코스피는 5,348.86(+1.22%)으로 5거래일 연속 상승 마감.",
   "href": "2026-12-03-morning-briefing-ko.html"
  },
  "history": {
   "title": "오늘의 역사: 1997년 12월 3일, IMF 구제금융 협상 타결",
   "intro": "1997년 12월 3일, 정부와 IMF의 구제금융 협상이 타결됐다. 당시 BBC 디스패치와 기록으로 29년 전 오늘을 다시 본다.",
   "href": "2026-12-03-history-1997-imf-agreement-ko.html"
  }
 },
 "en": {
  "briefing": {
   "title": "December 3 morning briefing: 825-trillion-won budget passes on deadline",
   "intro": "Budget passed on deadline night; KOSPI up five straight at 5,348.86. US December 2 session closes 6 a.m. KST.",
   "href": "2026-12-03-morning-briefing-en.html"
  },
  "history": {
   "title": "On this day: December 3, 1997, Korea agrees the IMF rescue",
   "intro": "After a week of tough talks in a Seoul hotel, Seoul and the IMF reached agreement on December 3, 1997. Revisited through the BBC dispatch of the day.",
   "href": "2026-12-03-history-1997-imf-agreement-ko.html"
  }
 },
 "ja": {
  "briefing": {
   "title": "12月3日朝ブリーフィング：825兆ウォン予算が法定処理期限に可決",
   "intro": "予算案が法定処理期限の2日に可決、5年ぶり純増。KOSPIは5,348.86(+1.22%)で5営業日続伸。",
   "href": "2026-12-03-morning-briefing-ja.html"
  },
  "history": {
   "title": "今日の歴史：1997年12月3日、IMF救済交渉が妥結",
   "intro": "1997年12月3日、政府とIMFの救済交渉が妥結。当時のBBC電と記録で29年前の今日を振り返る。",
   "href": "2026-12-03-history-1997-imf-agreement-ko.html"
  }
 },
 "zh": {
  "briefing": {
   "title": "12月3日早报：825万亿韩元预算在法定期限通过",
   "intro": "预算案在法定期限12月2日通过，五年来首次净增。KOSPI收于5,348.86(+1.22%)，连涨五日。",
   "href": "2026-12-03-morning-briefing-zh.html"
  },
  "history": {
   "title": "今日历史：1997年12月3日，IMF救助谈判达成协议",
   "intro": "1997年12月3日，韩国政府与IMF达成救助协议。通过当天BBC电讯与记录回顾29年前的今天。",
   "href": "2026-12-03-history-1997-imf-agreement-ko.html"
  }
 },
 "es": {
  "briefing": {
   "title": "Informe del 3 de diciembre: presupuesto de 825 billones de wones aprobado en la fecha limite",
   "intro": "El presupuesto se aprobo en la fecha limite, primer aumento neto en cinco anos. El KOSPI subio cinco sesiones seguidas hasta 5.348,86.",
   "href": "2026-12-03-morning-briefing-es.html"
  },
  "history": {
   "title": "Hoy en la historia: 3 de diciembre de 1997, acuerdo con el FMI",
   "intro": "El 3 de diciembre de 1997, Corea y el FMI cerraron el rescate. Lo revisitamos con el despacho de la BBC de ese dia.",
   "href": "2026-12-03-history-1997-imf-agreement-ko.html"
  }
 }
};;let last='';function sync(){const issue=document.querySelector('#nr-recent small');if(issue)issue.textContent='2026.12.03';const l=document.documentElement.dataset.lang||'ko';if(last===l)return;last=l;const q=D[l]||D.en;for(const [id,k] of [['president-series-feature','history']]){const e=document.getElementById(id);if(!e)continue;const a=e.querySelector('h2 a');if(a){a.textContent=q[k].title;a.href=q[k].href}e.querySelectorAll('a').forEach(a=>{a.href=q[k].href;if(!a.closest('h2'))a.textContent=({ko:'전문 읽기 →',en:'Read full article →',ja:'全文を読む →',zh:'阅读全文 →',es:'Leer texto completo →'})[l]||'Read full article →';});const p=e.querySelector('p');if(p)p.textContent=q[k].intro;if(k==='briefing'){const m=e.querySelector('div');if(m)m.textContent=({ko:'아침 브리핑',en:'Morning briefing',ja:'朝のブリーフィング',zh:'晨间简报',es:'Resumen de la mañana'})[l]+' · 2026.12.03 · 07:00 KST';}}}new MutationObserver(sync).observe(document.documentElement,{attributes:true,attributeFilter:['data-lang']});sync();})();