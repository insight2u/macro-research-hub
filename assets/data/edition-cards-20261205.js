(()=>{'use strict';const D={
 "report-2026-12-05-economy-kospi-crash-openai-sidecar": {
  "ko": {
   "title": "코스피 5.01% 급락한 5,241.55, 오픈AI 매출 정체 보도에 7거래일 랠리 끝",
   "summary": "12월 4일 코스피는 276.72포인트(5.01%) 내린 5,241.55로 마감했고 코스닥은 5.92% 내린 711.39를 기록했다. 월스트리트저널의 오픈AI 매출 정체 보도가 AI 반도체주 매도로 번졌다. 숫자와 해석을 나눠 정리한다(기준일: 2026-12-04 마감, 연합뉴스·조선비즈·동아일보·한국경제).",
   "href": "2026-12-05-economy-kospi-crash-openai-sidecar-ko.html"
  }
 },
 "report-2026-12-05-buffett-series-03-giving-back": {
  "ko": {
   "title": "버핏 시리즈 ③ 99% 기부 약속, 2034년 12월 31일까지 남은 주식 가족재단에",
   "summary": "워런 버핏은 2010년 기빙 플레지 서한에서 재산의 99% 이상을 생전 또는 사후에 기부하겠다고 약속했다. 올해 7월에는 남은 버크셔 주식을 2034년 12월 31일까지 가족재단 4곳에 넘기겠다고 밝혔고, 게이츠재단은 명단에서 빠졌다(기준일: 2026-12-02, 기빙플레지 서한·CNBC·연합뉴스·더팩트).",
   "href": "2026-12-05-buffett-series-03-giving-back-ko.html"
  }
 },
 "report-2026-12-05-opinion-gallup-685-party-gap-9p": {
  "ko": {
   "title": "(여론) 네 생각, 내 생각, 우리 생각: 정당 지지 37%·28%, 숫자 뒤의 응답률 10.3%",
   "summary": "한국갤럽이 12월 1~3일 1,000명에게 물은 조사에서 더불어민주당 37%, 국민의힘 28%, 무당층 26%가 나왔다. 두 당의 격차는 9%포인트다. 숫자와 함께 응답률 10.3%라는 조건을 같이 읽어야 한다(기준일: 2026-12-03 조사, 2026-12-04 공개, 한국갤럽 데일리 오피니언 제685호).",
   "href": "2026-12-05-opinion-gallup-685-party-gap-9p-ko.html"
  }
 },
 "report-2026-12-05-morning-briefing": {
  "ko": {
   "title": "12월 5일 아침 브리핑 — 미국 AI주 급락, 필라델피아 반도체 6.4% 하락",
   "summary": "12월 4일 한국 증시 마감 기준. 코스피 5,241.55(-5.01%), 코스닥 711.39(-5.92%). 미국 증시는 한국시간 5일 오전 6시에 4일 장을 마감했다. 다우 50,760.79(-0.77%), S&P500 7,297.07(-1.47%), 나스닥 24,186.78(-2.37%), VIX 21.80(+18.09%), 필라델피아 반도체지수 -6.4%(연합인포맥스·파이낸셜뉴스, 5일 06:52 KST 확인).",
   "href": "2026-12-05-morning-briefing-ko.html"
  }
 },
 "report-2026-12-05-culture-doomsday-prediction": {
  "ko": {
   "title": "16일 '어벤져스: 둠스데이' 무엇이 나올까: 푸티지 후기, MCU 이력, 시크릿 워즈 원작으로 읽는 예측",
   "summary": "'어벤져스: 둠스데이'는 국내에서 12월 16일 세계 최초로 개봉한다. 공개된 푸티지 후기와 마블 공식 자료, 지금까지의 MCU, 원작 코믹스 '시크릿 워즈'(2015)를 근거로 확인된 내용과 예측을 나눠 정리했다. 예측은 예측이라고 따로 표시했다.",
   "href": "2026-12-05-culture-doomsday-prediction-ko.html"
  }
 }
};function apply(){const l=document.documentElement.dataset.lang||'ko';for(const a of document.querySelectorAll('#nr-article-grid .nr-card[data-article-id]')){const all=D[a.dataset.articleId];if(!all)continue;const z=all[l]||all.en;a.setAttribute('translate','no');const h=a.querySelector('h3'),p=a.querySelector('p');if(a.dataset.articleId==='report-2026-12-05-morning-briefing'){const b=a.querySelector('b');const label=({ko:'아침 브리핑',en:'Morning briefing',ja:'朝のブリーフィング',zh:'晨间简报',es:'Resumen de la mañana'})[l]||'Morning briefing';if(b&&b.textContent!==label+' · 2026.12.05')b.textContent=label+' · 2026.12.05';}if(h&&h.textContent!==z.title)h.textContent=z.title;if(p&&p.textContent!==z.summary)p.textContent=z.summary;}}new MutationObserver(apply).observe(document.documentElement,{attributes:true,attributeFilter:['data-lang']});const grid=document.getElementById('nr-article-grid');if(grid)new MutationObserver(apply).observe(grid,{childList:true,subtree:true});apply();})();