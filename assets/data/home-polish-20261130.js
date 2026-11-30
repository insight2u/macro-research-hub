(()=>{'use strict';
if(!document.getElementById('home-polish-style')){const st=document.createElement('style');st.id='home-polish-style';st.textContent=`
#magazine-subscribe{display:flex!important;flex-wrap:nowrap;align-items:center;gap:10px;position:relative}
#magazine-subscribe #sub-compact-form{flex:1 1 auto;min-width:0;margin:0}
#magazine-subscribe #subscription-privacy{flex:0 0 auto;max-width:96px;margin:0!important}
#magazine-subscribe #subscription-privacy>summary{font-size:12px;line-height:1.35;white-space:normal;cursor:pointer}
#magazine-subscribe #subscription-privacy[open]>:not(summary){position:absolute;left:0;right:0;z-index:30;background:#fffdf6;border:1px solid #c9c2ad;padding:10px 12px;margin:0;box-sizing:border-box;font-size:12px;line-height:1.6}
#magazine-subscribe #subscription-privacy[open]>summary+p{top:100%;margin-top:6px}
@media(max-width:480px){#magazine-subscribe{gap:8px}#magazine-subscribe #subscription-privacy{max-width:82px}#magazine-subscribe #subscription-privacy>summary{font-size:11px}}
#nr-article-grid>.nr-card{display:grid!important;grid-template-columns:minmax(0,1fr) auto;column-gap:12px;align-items:end}
#nr-article-grid>.nr-card>*{grid-column:1/-1}
#nr-article-grid>.nr-card>p{grid-column:1;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden;margin-bottom:0}
#nr-article-grid>.nr-card>.nr-read,#nr-article-grid>.nr-card>a:last-child{grid-column:2;grid-row:var(--rr,auto);white-space:nowrap;align-self:end;margin:0 0 2px;padding:0;background:none;border:0;font-size:13px;cursor:pointer;color:var(--accent,#24716a);font-weight:700}
#nr-media #nm-prev,#nr-media #nm-pause,#nr-media #nm-next{padding:2px 9px!important;min-height:0!important;height:auto!important;line-height:1.4!important;font-size:12px!important;width:auto!important}
#nr-media #nm-prev,#nr-media #nm-pause,#nr-media #nm-next{margin:0 4px 0 0!important}
#nr-section-links{display:flex!important;flex-direction:column!important;flex-wrap:nowrap!important;width:100%!important;max-width:100%!important;box-sizing:border-box;overflow:hidden;align-items:stretch!important;gap:7px;text-align:left!important}
#nr-section-links>h2{margin:0 0 4px;width:100%!important;flex:0 0 auto!important}#nr-section-links>a.sec-chip b,#nr-section-links>a.sec-chip small{overflow-wrap:anywhere;word-break:keep-all;white-space:normal;max-width:100%}
#nr-section-links>a.sec-chip{display:flex!important;min-width:0!important;flex:0 0 auto!important;flex-direction:column;align-items:flex-start!important;width:100%!important;max-width:none!important;margin:0!important;text-align:left!important;box-sizing:border-box;gap:1px;padding:9px 12px 9px 14px;border:1px solid #d7d2c3;border-left:5px solid var(--sc,#24716a);border-radius:6px;background:#fffdf8;text-decoration:none;color:#173e39;line-height:1.35}
#nr-section-links>a.sec-chip b{font-size:15px;font-weight:700}
#nr-section-links>a.sec-chip small{font-size:12px;color:#6b7472}
#nr-section-links>a.sec-chip:hover,#nr-section-links>a.sec-chip:focus{background:#f1f5ef}
`;document.head.append(st)}
const colors=['#24716a','#ad8546','#b4553d','#4a6fa5','#7a5c99','#5f8f3e','#c0842b'];
function polish(){const nav=document.getElementById('nr-section-links');if(!nav)return;let i=0;nav.querySelectorAll(':scope>a').forEach(a=>{if(a.dataset.chip==='1'){i++;return}const t=a.textContent.trim();const m=t.match(/^(.*?)\s*[(（]([^()（）]*)[)）]$/);a.className=(a.className+' sec-chip').trim();a.style.setProperty('--sc',colors[i%colors.length]);a.dataset.chip='1';a.replaceChildren();const b=document.createElement('b');b.textContent=m?m[1]:t;a.append(b);if(m){const s=document.createElement('small');s.textContent=m[2];a.append(s)}i++})}
polish();new MutationObserver(polish).observe(document.body,{childList:true,subtree:true});
})();
