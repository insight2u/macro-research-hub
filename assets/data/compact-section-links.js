(()=>{'use strict';
function compact(){
 const side=document.querySelector('aside.nr-side'),old=side?.querySelector('.nr-programs');
 if(!side||!old||document.getElementById('nr-section-links')||old.querySelectorAll('a[href]').length<13)return;
 const nav=document.createElement('nav');nav.id='nr-section-links';nav.className='macro-sidebar-sections';nav.setAttribute('aria-label','섹션 바로가기');
 const heading=document.createElement('h2');heading.textContent='섹션 바로가기';nav.append(heading);
 for(const el of old.querySelectorAll('.nr-program')){
  const dest=el.querySelector('a[href]');if(!dest)continue;
  const a=document.createElement('a');a.href=dest.getAttribute('href');
  const label=el.cloneNode(true);label.querySelectorAll('a,.corner-badge-sprite').forEach(x=>x.remove());
  a.textContent=label.textContent.trim().replace(/\s+/g,' ');nav.append(a);
 }
 const ent=document.createElement('a');ent.href='entertainment.html';ent.textContent='어울렁더울렁(엔터테인먼트)';nav.append(ent);const chb=document.createElement('a');chb.href='section.html?desk=chaebol&lang=ko';chb.textContent='재벌집 속으로(재벌그룹 연재)';nav.append(chb);
 const previous=old.previousElementSibling;if(previous?.tagName==='H2')previous.remove();old.remove();side.append(nav);
 for(const a of document.querySelectorAll('.nr-nav a[href="#nr-programs"]'))a.href='#nr-section-links';
}
const observer=new MutationObserver(()=>{compact();if(document.getElementById('nr-section-links'))observer.disconnect()});observer.observe(document.documentElement,{childList:true,subtree:true});
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',compact);else compact();
})();
