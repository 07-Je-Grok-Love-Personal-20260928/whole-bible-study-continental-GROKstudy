/* GROKstudy whole-Bible v7 (based on v5) — shared UI: 5 themes, IO-only scroll-spy, lazy book bodies, paused off-screen loops */
(function(){
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const root=document.documentElement,body=document.body,LS={g:k=>{try{return localStorage.getItem(k)}catch(e){return null}},s:(k,v)=>{try{localStorage.setItem(k,v)}catch(e){}}};
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches, MOB=()=>innerWidth<=1000;
/* ---------- v21 themes (16, default dawn), 12×12 marks, reading aids & 6 bible sources ---------- */
const THEMES=[],LIGHT={},TC={};$$('.tsw button').forEach(b=>{const k=b.dataset.theme;THEMES.push(k);if(b.dataset.light)LIGHT[k]=1;TC[k]=b.dataset.bg});if(!THEMES.length)THEMES.push('dawn');
const tp=$('#tpanel'),tpb=$('#tpBtn');
function markTheme(){const t=root.dataset.theme||'dawn';$$('.tsw button').forEach(b=>b.classList.toggle('on',b.dataset.theme===t));const m=$('meta[name=theme-color]');m&&m.setAttribute('content',TC[t]||TC.dawn||'#f6f3ec')}
function setTheme(t){if(!THEMES.includes(t))t='dawn';const ap=()=>{root.dataset.theme=t;root.classList.toggle('light',!!LIGHT[t]);markTheme()};LS.s('wb-theme',t);
  if(document.startViewTransition&&!RM){if(window.__vt)try{window.__vt.skipTransition()}catch(e){}const v=window.__vt=document.startViewTransition(ap);[v.ready,v.finished,v.updateCallbackDone].forEach(x=>x&&x.catch(()=>{}))}else ap()}
markTheme();
$$('.tsw button').forEach(b=>b.addEventListener('click',()=>setTheme(b.dataset.theme)));
/* Settings hub tabs */
function setTpTab(tab){
  $$('.tptabs button[data-tptab]').forEach(b=>{const on=b.dataset.tptab===tab;b.classList.toggle('on',on);b.setAttribute('aria-selected',String(on))});
  $$('.tppane[data-tppane]').forEach(p=>{const on=p.dataset.tppane===tab;p.classList.toggle('on',on);p.hidden=!on});
}
$$('.tptabs button[data-tptab]').forEach(b=>b.addEventListener('click',e=>{e.stopPropagation();setTpTab(b.dataset.tptab)}));
tpb&&tpb.addEventListener('click',e=>{e.stopPropagation();tp.hidden=!tp.hidden;tpb.setAttribute('aria-expanded',String(!tp.hidden))});
document.addEventListener('click',e=>{if(tp&&!tp.hidden&&!e.target.closest('#tpanel,#tpBtn')){tp.hidden=true;tpb.setAttribute('aria-expanded','false')}});
document.addEventListener('keydown',e=>{if(e.key==='Escape'&&tp&&!tp.hidden){tp.hidden=true;tpb&&tpb.setAttribute('aria-expanded','false')}});
const MARKS=['highlighter','pen','logic','flash','classic','prism','colorink','underline','sermon','pastel','ribbon','academic','off'];
const PALS=['fresh','warm','jewel','ink','morandi','sakura','celadon','autumn','wisteria','seasalt','cinnabar','matcha'];
const BIBLES=['rcuv','cuv','both','cunps','fhl','rcuv_esv'];
const MARK_MAP={full:'highlighter',min:'pen',mem:'flash'};
let lastMark='highlighter';
function setMark(m){m=MARK_MAP[m]||m;if(!MARKS.includes(m))m='highlighter';if(m!=='off')lastMark=m;root.dataset.mark=m;root.classList.toggle('plain',m==='off');LS.s('wb-mark',m);LS.s('wb-plain',m==='off'?'1':'0');syncModes()}
function setMarkPal(p){if(!PALS.includes(p))p='fresh';root.dataset.markpal=p;LS.s('wb-markpal',p);$$('.mpseg button[data-mp]').forEach(x=>{const on=x.dataset.mp===p;x.classList.toggle('on',on);x.setAttribute('aria-checked',String(on))})}
function setBible(b){if(!BIBLES.includes(b))b='rcuv';root.dataset.bible=b;LS.s('wb-bible',b);$$('.bbseg button[data-bible]').forEach(x=>{const on=x.dataset.bible===b;x.classList.toggle('on',on);x.setAttribute('aria-checked',String(on))});if(window.__verse&&window.__verse.setSource)window.__verse.setSource(b)}
function setFs(v){if(!/^(92|100|110|120)$/.test(v||''))v='100';root.dataset.fs=v;LS.s('wb-fs',v);$$('.rdseg button[data-fs]').forEach(x=>{const on=x.dataset.fs===v;x.classList.toggle('on',on);x.setAttribute('aria-checked',String(on))})}
function setLh(v){if(!/^(compact|comfort|loose)$/.test(v||''))v='comfort';root.dataset.lh=v;LS.s('wb-lh',v);$$('.rdseg button[data-lh]').forEach(x=>{const on=x.dataset.lh===v;x.classList.toggle('on',on);x.setAttribute('aria-checked',String(on))})}
function setWidth(v){if(!/^(full|book)$/.test(v||''))v='full';root.dataset.width=v;LS.s('wb-width',v);$$('.rdseg button[data-width]').forEach(x=>{const on=x.dataset.width===v;x.classList.toggle('on',on);x.setAttribute('aria-checked',String(on))})}
function setProg(on){root.classList.toggle('noprog',!on);LS.s('wb-prog',on?'1':'0');$('#progChk')&&($('#progChk').checked=on)}
function mode(cls,key,on){root.classList.toggle(cls,on);LS.s(key,on?'1':'0');syncModes()}
function syncModes(){const mk=root.dataset.mark||(root.classList.contains('plain')?'off':'highlighter');const pl=(mk==='off'),fo=root.classList.contains('focus');
  $$('.mkseg button[data-mark]').forEach(x=>{const on=x.dataset.mark===mk;x.classList.toggle('on',on);x.setAttribute('aria-checked',String(on))});
  const mp=root.dataset.markpal||LS.g('wb-markpal')||'fresh';
  $$('.mpseg button[data-mp]').forEach(x=>{const on=x.dataset.mp===mp;x.classList.toggle('on',on);x.setAttribute('aria-checked',String(on))});
  const bb=root.dataset.bible||LS.g('wb-bible')||'rcuv';
  $$('.bbseg button[data-bible]').forEach(x=>{const on=x.dataset.bible===bb;x.classList.toggle('on',on);x.setAttribute('aria-checked',String(on))});
  const fs=root.dataset.fs||LS.g('wb-fs')||'100';
  $$('.rdseg button[data-fs]').forEach(x=>{const on=x.dataset.fs===fs;x.classList.toggle('on',on);x.setAttribute('aria-checked',String(on))});
  const lh=root.dataset.lh||LS.g('wb-lh')||'comfort';
  $$('.rdseg button[data-lh]').forEach(x=>{const on=x.dataset.lh===lh;x.classList.toggle('on',on);x.setAttribute('aria-checked',String(on))});
  const wd=root.dataset.width||LS.g('wb-width')||'full';
  $$('.rdseg button[data-width]').forEach(x=>{const on=x.dataset.width===wd;x.classList.toggle('on',on);x.setAttribute('aria-checked',String(on))});
  $('#plainChk')&&($('#plainChk').checked=!pl);$('#focusChk')&&($('#focusChk').checked=fo);
  $('#progChk')&&($('#progChk').checked=!root.classList.contains('noprog'));
  $('#plainBtn')&&$('#plainBtn').classList.toggle('on',!pl);$('#focusBtn')&&$('#focusBtn').classList.toggle('on',fo)}
syncModes();
$$('.mkseg button[data-mark]').forEach(b=>b.addEventListener('click',()=>setMark(b.dataset.mark)));
$$('.mpseg button[data-mp]').forEach(b=>b.addEventListener('click',()=>setMarkPal(b.dataset.mp)));
$$('.bbseg button[data-bible]').forEach(b=>b.addEventListener('click',()=>setBible(b.dataset.bible)));
$$('.rdseg button[data-fs]').forEach(b=>b.addEventListener('click',()=>setFs(b.dataset.fs)));
$$('.rdseg button[data-lh]').forEach(b=>b.addEventListener('click',()=>setLh(b.dataset.lh)));
$$('.rdseg button[data-width]').forEach(b=>b.addEventListener('click',()=>setWidth(b.dataset.width)));
$('#dxExpandAll')&&$('#dxExpandAll').addEventListener('click',()=>{$$('main details').forEach(d=>{d.open=true})});
$('#dxCollapseAll')&&$('#dxCollapseAll').addEventListener('click',()=>{$$('main details').forEach(d=>{d.open=false})});
$('#plainChk')&&$('#plainChk').addEventListener('change',e=>setMark(e.target.checked?lastMark:'off'));
$('#focusChk')&&$('#focusChk').addEventListener('change',e=>mode('focus','wb-focus',e.target.checked));
$('#progChk')&&$('#progChk').addEventListener('change',e=>setProg(e.target.checked));
window.__setTheme=setTheme;window.__setMark=setMark;window.__setMarkPal=setMarkPal;window.__setBible=setBible;window.__setTpTab=setTpTab;
/* ---------- v10 背诵模式 (recall):必背层 + 关键词 are masked; tap to reveal / re-mask; progress chip ---------- */
const RSEL=':is(.must,mark.hy,b.k,.mnf,span.key)';
const rq=()=>$$('main '+RSEL).filter(e=>!e.closest('.legend-em,h1,h2,h3,h4,summary,.hero,.top,nav'));
let rchip=null;
function rcount(){if(!rchip)return;const all=rq(),n=all.filter(e=>e.classList.contains('shown')).length;rchip.querySelector('b').textContent=n+' / '+all.length}
function recall(on){root.classList.toggle('recall',on);LS.s('wb-recall',on?'1':'0');$('#recallChk')&&($('#recallChk').checked=on);
  const rb=$('#recallBtn');rb&&(rb.classList.toggle('on',on),rb.setAttribute('aria-pressed',String(on)));
  if(on&&!rchip){rchip=document.createElement('div');rchip.className='rchip';rchip.innerHTML='🙈 已揭开 <b></b> <button type="button" data-a="hide">全部遮住</button><button type="button" data-a="show">全部揭开</button>';
    rchip.addEventListener('click',e=>{const a=e.target.dataset&&e.target.dataset.a;if(!a)return;rq().forEach(x=>x.classList.toggle('shown',a==='show'));rcount()});body.appendChild(rchip)}
  if(rchip)rchip.hidden=!on;if(on)rcount()}
document.addEventListener('click',e=>{if(!root.classList.contains('recall'))return;const t=e.target.closest&&e.target.closest('main '+RSEL);
  if(!t||t.closest('.mm,.legend-em,h1,h2,h3,h4,summary,.hero'))return;if(!t.classList.contains('shown')||!e.target.closest('a')){e.preventDefault();e.stopPropagation()}t.classList.toggle('shown');rcount()},true);
$('#recallBtn')&&$('#recallBtn').addEventListener('click',()=>recall(!root.classList.contains('recall')));
$('#recallChk')&&$('#recallChk').addEventListener('change',e=>recall(e.target.checked));
if(root.classList.contains('recall'))recall(true);

/* ---------- Lenis (opt-in, loaded on demand) ---------- */
let lenis=null;
function lenisOn(){if(lenis||RM)return;const go=()=>{lenis=new Lenis({lerp:.11,wheelMultiplier:1,smoothWheel:true,anchors:{offset:-(parseInt(getComputedStyle(root).getPropertyValue('--top'))||56)-10},prevent:n=>n.closest&&n.closest('.tocbody,.leaflet-container,.tpanel')});
  const raf=t=>{lenis&&(lenis.raf(t),requestAnimationFrame(raf))};requestAnimationFrame(raf);root.classList.add('wb-smooth')};
  if(window.Lenis)go();else{const s=document.createElement('script');s.src='assets/vendor/lenis.min.js';s.onload=go;document.head.appendChild(s)}}
function lenisOff(){if(lenis){lenis.destroy();lenis=null;root.classList.remove('wb-smooth')}}
const lc=$('#lenisChk');if(LS.g('wb-lenis')==='1'&&matchMedia('(pointer:fine)').matches&&!RM)lenisOn();
lc&&(lc.checked=LS.g('wb-lenis')==='1',lc.addEventListener('change',()=>{if(lc.checked){lenisOn();LS.s('wb-lenis','1')}else{lenisOff();LS.s('wb-lenis','0')}}));
/* ---------- v8.1 windowed book bodies: shells up front, full body only near the viewport ----------
   A card body is cloned from its <template> when the card comes within ~1 screen (IO), and dropped back to the
   template (height kept) when it is > 3 screens away and the user is idle. Deep-linked / expanded cards are pinned. */
const lazyQ=[];let lazyT=0;const onHyd=[],onDehyd=[];let keepAll=false;
let lastScroll=0,lastY=scrollY,vel=0,selfScroll=0;addEventListener('scroll',()=>{if(selfScroll){selfScroll=0;lastY=scrollY;return}const t=performance.now(),dt=Math.max(8,t-lastScroll);vel=dt>200?Math.abs(scrollY-lastY)/16:vel*.5+.5*Math.abs(scrollY-lastY)/dt;lastY=scrollY;lastScroll=t},{passive:true});
const ric=window.requestIdleCallback||(f=>setTimeout(()=>f({timeRemaining:()=>8,didTimeout:false}),50));
/* hydration is chunked: a card body is split into units (top-level blocks; .bgrid boxes one by one) and units are
   appended per frame within a small layout budget (CJK layout of one box ~5ms at 4x throttle), so no task gets long.
   While the page is actively scrolling the budget is tiny, so flings stay compositor-smooth. */
function units(body,t){const f=t.content.cloneNode(true),u=[];for(const ch of [...f.children]){if(ch.classList.contains('bgrid')&&ch.children.length>1){const g=ch.cloneNode(false);u.push([body,g]);for(const x of [...ch.children])u.push([g,x])}else u.push([body,ch])}return u}
function finish(body){body.style.minHeight='';delete body.__u;const c=body.closest('.bk');onHyd.forEach(f=>f(body))}
function hydrate(body,sync){if(!body)return;if(body.hasAttribute('data-lazy')){const t=body.querySelector(':scope>template');if(!sync)body.style.minHeight=body.offsetHeight+'px';body.removeAttribute('data-lazy');if(!t){finish(body);return}
    body.__u=units(body,t);const c=body.closest('.bk');c&&c.classList.add('pl')}
  if(!body.__u)return;if(sync){for(const [p,x] of body.__u)p.appendChild(x);body.__u=[]}
  if(!body.__u.length)finish(body)}
function step(body,budget){const u=body.__u,t0=performance.now();let k=0;while(u&&u.length){const [p,x]=u.shift();p.appendChild(x);body.offsetHeight;k++;if(performance.now()-t0>budget)break}window.__hlog&&__hlog.push([t0|0,body.parentElement.id,k,(performance.now()-t0)|0]);if(u&&!u.length)finish(body)}
/* v13.1: a card hydrating above the reading position can come out taller/shorter than its build-time height estimate.
   If its top is above the viewport and the reader is mostly looking at what follows it, scroll by the difference so the
   visible text does not jump (Chromium's scroll anchoring picks an anchor inside a partly visible card; WebKit has none). */
const ANCH=!!(window.CSS&&CSS.supports&&CSS.supports('overflow-anchor','auto'));
function keep(b,r0){if(r0.top>=0)return;const r1=b.getBoundingClientRect(),d=r1.bottom-r0.bottom;if(Math.abs(d)<.5)return;
  if(r0.bottom<=0?ANCH:r0.bottom>innerHeight*.5)return;if(lenis&&lenis.isScrolling)return;selfScroll=1;scrollBy({left:0,top:d,behavior:'instant'})}
function dehydrate(body){if(!body||body.hasAttribute('data-lazy'))return;const c=body.closest('.bk');if(keepAll||(c&&c.__pin)||body.contains(document.activeElement))return;
  const t=body.querySelector(':scope>template');if(!t)return;const h=body.__u?parseFloat(body.style.minHeight)||body.offsetHeight:body.offsetHeight;if(!body.__u)onDehyd.forEach(f=>f(body));delete body.__u;
  body.replaceChildren(t);body.style.minHeight=h+'px';body.setAttribute('data-lazy','');c&&c.classList.remove('pl')}
function pump(){lazyT=0;const now=performance.now(),idle=now-lastScroll>HB_W,B=idle?HB_I:vel<HB_V?HB_S:0;if(!B){lazyT=requestAnimationFrame(pump);return}const t0=performance.now();
  while(lazyQ.length&&performance.now()-t0<B){const b=lazyQ[0];if(!b.__near){lazyQ.shift();continue}const r0=b.getBoundingClientRect();if(b.hasAttribute('data-lazy'))hydrate(b);if(b.__u&&b.__u.length)step(b,B-(performance.now()-t0));keep(b,r0);if(!b.__u||!b.__u.length)lazyQ.shift()}
  if(lazyQ.length)lazyT=requestAnimationFrame(pump)}
const HB_S=+(window.__HB_S??3),HB_I=+(window.__HB_I??6),HB_V=+(window.__HB_V??1),HB_W=+(window.__HB_W??300);
const lazies=$$('.bk>.body[data-lazy]');
if(lazies.length){if('IntersectionObserver' in window){
  const near=new IntersectionObserver(es=>es.forEach(en=>{const b=en.target.querySelector(':scope>.body');if(!b)return;b.__near=en.isIntersecting;if(!en.isIntersecting){const i=lazyQ.indexOf(b);i>=0&&lazyQ.splice(i,1);return}if(b&&(b.hasAttribute('data-lazy')||b.__u)&&!lazyQ.includes(b)){lazyQ.push(b);if(!lazyT)lazyT=requestAnimationFrame(pump)}}),{rootMargin:'100% 0px 100% 0px'});
  const farQ=new Set();let farT=0;
  const drain=dl=>{farT=0;if(performance.now()-lastScroll<400){farT=1;setTimeout(()=>ric(drain,{timeout:3000}),450);return}
    for(const b of farQ){if(dl&&!dl.didTimeout&&dl.timeRemaining()<4)break;farQ.delete(b);dehydrate(b)}if(farQ.size){farT=1;ric(drain,{timeout:3000})}};
  const far=new IntersectionObserver(es=>es.forEach(en=>{const b=en.target.querySelector(':scope>.body');if(!b)return;if(en.isIntersecting)farQ.delete(b);else if(!b.hasAttribute('data-lazy')){farQ.add(b);if(!farT){farT=1;ric(drain,{timeout:3000})}}}),{rootMargin:'300% 0px 300% 0px'});
  lazies.forEach(b=>{near.observe(b.parentElement);far.observe(b.parentElement)})}else lazies.forEach(hydrate)}
let lazyIx=null;/* v13: id -> lazy card body, built once (was O(ids x cards) at load: ~400ms on index @4x CPU) */
function findLazy(id){if(!lazyIx){lazyIx=new Map();for(const b of $$('.bk>.body')){const t=b.querySelector(':scope>template');if(t)for(const e of t.content.querySelectorAll('[id]'))if(!lazyIx.has(e.id))lazyIx.set(e.id,b)}}
  const b=lazyIx.get(id);if(b&&(b.hasAttribute('data-lazy')||b.__u)){const t=b.querySelector(':scope>template');if(t&&t.content.getElementById(id))return b}
  if(b)return null;for(const x of $$('.bk>.body')){if(!x.hasAttribute('data-lazy')&&!x.__u)continue;const t=x.querySelector(':scope>template');if(t&&t.content.getElementById(id)){lazyIx.set(id,x);return x}}return null}
window.__hydrateAll=()=>{keepAll=true;$$('.bk>.body').forEach(b=>hydrate(b,1))};
window.__onDehyd=onDehyd;
/* idle pre-layout for page sections (book cards are windowed above and excluded here) */
const cards=$$('section.blk');
if(cards.length){
  const next=()=>{let best=null,bd=1e15;const y=scrollY+innerHeight/2;for(const c of cards){if(c.__pl||c.classList.contains('hidden'))continue;const d=Math.abs(c.offsetTop+c.offsetHeight/2-y);if(d<bd){bd=d;best=c}}return best};
  const step=dl=>{if(performance.now()-lastScroll<300){setTimeout(()=>ric(step,{timeout:2000}),320);return}
    if(dl&&!dl.didTimeout&&dl.timeRemaining()<6){ric(step,{timeout:2000});return}
    let k=0;do{const c=next();if(!c)return;c.__pl=1;c.classList.add('pl');void c.offsetHeight;k++}while(dl&&!dl.didTimeout&&dl.timeRemaining()>9&&k<4);
    ric(step,{timeout:2000})};
  addEventListener('load',()=>setTimeout(()=>ric(step,{timeout:2000}),400))}
function goTo(id){let el=document.getElementById(id);if(!el&&document.getElementById('b-'+id))el=document.getElementById(id='b-'+id);if(!el){const lb=findLazy(id);if(lb){hydrate(lb,1);el=document.getElementById(id)}}if(!el)return;
  {const c=el.closest('.bk');if(c){if(c.classList.contains('hidden')){const fb=$('.filters');if(fb){const q=fb.querySelector('input');if(q&&q.value){q.value='';q.dispatchEvent(new Event('input'))}const ab=fb.querySelector('[data-cat="all"]');ab&&ab.click()}c.classList.remove('hidden')}c.__pin=1;const b=c.querySelector(':scope>.body');b&&hydrate(b,1);c.classList.remove('flash');void c.offsetWidth;c.classList.add('flash');setTimeout(()=>c.classList.remove('flash'),1300)}}
  let dd=el.closest('details');while(dd){dd.open=true;dd=dd.parentElement.closest('details')}
  const off=()=>(parseFloat(getComputedStyle(root).scrollPaddingTop)||68)-2+(el.closest('.bk')&&$('.filters')&&innerWidth>1000?$('.filters').offsetHeight+10:0);
  const far=Math.abs(el.getBoundingClientRect().top)>innerHeight*1.2;
  const tgt=()=>Math.max(0,scrollY+el.getBoundingClientRect().top-off());const jump=y=>lenis?lenis.scrollTo(y,{immediate:true,force:true}):scrollTo({top:y,behavior:'instant'});
  if(far||RM)jump(tgt());else if(lenis)lenis.scrollTo(tgt(),{duration:.7});else scrollTo({top:tgt(),behavior:'smooth'});
  history.replaceState(null,'','#'+id);
  let n=0,ly=-1,stop=false;const cancel=()=>{stop=true};['wheel','touchstart','keydown','pointerdown'].forEach(ev=>addEventListener(ev,cancel,{once:true,passive:true}));const fix=()=>{if(stop)return;n++;const y=scrollY,d=el.getBoundingClientRect().top-off();if(y===ly&&Math.abs(d)>10){jump(tgt())}ly=y;if(n<14)setTimeout(fix,180)};setTimeout(fix,far?60:320)}
window.__goTo=goTo;
if(location.hash.length>1)addEventListener('load',()=>setTimeout(()=>goTo(decodeURIComponent(location.hash.slice(1))),60));
/* ---------- TOC tree ---------- */
const toc=$('#toc'),tree=$('#toc .tree'),tb=$('.tocbody');let cur=null,syncT=0,sync=()=>{};
/* v8.1: closed TOC branches ship as <template>; nodes are moved (identity kept) into the tree on demand */
const mat=li=>{const t=li&&li.querySelector(':scope>template.tl');if(t)li.replaceChild(t.content,t)};
const matAll=()=>{let t;while((t=tree&&tree.querySelector('template.tl')))t.parentElement.replaceChild(t.content,t)};
const tocLinks=()=>{const out=[];const walk=n=>{for(const c of n.children){if(c.tagName==='TEMPLATE')walk(c.content);else{if(c.tagName==='A')out.push(c);walk(c)}}};tree&&walk(tree);return out};
const ensure=a=>{if(a.isConnected)return;const ts=[...tree.querySelectorAll('template.tl')];for(const t of ts){if(t.content.contains(a)){t.parentElement.replaceChild(t.content,t);break}}if(!a.isConnected)ensure(a)};
if(tree){
  tree.addEventListener('click',e=>{const t=e.target.closest('.tg');if(t){const li=t.closest('li');mat(li);li.classList.toggle('closed');return}
    const a=e.target.closest('a');if(a){e.preventDefault();if(MOB())body.classList.remove('tocopen');requestAnimationFrame(()=>goTo(a.getAttribute('href').slice(1)))}});
  /* v12: per-level expansion — 1/2/3/all; remembered; current branch still auto-expands (sync) */
  const lvBtns=$$('.toclv button');
  const depth=li=>li.classList.contains('l1')?1:li.classList.contains('l2')?2:3;
  const setLv=(n,save)=>{if(n>=3)matAll();$$('li',tree).forEach(l=>{if(l.querySelector(':scope>ul,:scope>template'))l.classList.toggle('closed',depth(l)>=n)});
    lvBtns.forEach(b=>b.setAttribute('aria-pressed',String(+b.dataset.lv===n)));if(save)LS.s('wb-toclv',n);if(cur){clearTimeout(syncT);syncT=setTimeout(sync,60)}};
  lvBtns.forEach(b=>b.addEventListener('click',()=>setLv(+b.dataset.lv,true)));
  const lv0=+LS.g('wb-toclv')||0;
  if(lv0)setLv(lv0,false);else{const big=!!tree.querySelector('template.tl');lvBtns.forEach(b=>b.setAttribute('aria-pressed',String(+b.dataset.lv===(big?2:9))))}
  const q=$('#tocq');q&&q.addEventListener('input',()=>{const v=q.value.trim().toLowerCase();if(v)matAll();
    $$('li',tree).forEach(li=>{li.classList.remove('hidden')});if(!v)return;
    $$('li',tree).forEach(li=>{const own=li.querySelector(':scope>.row>a').textContent.toLowerCase().includes(v);const sub=[...li.querySelectorAll('a')].some(a=>a.textContent.toLowerCase().includes(v));li.classList.toggle('hidden',!sub);if(sub&&!own)li.classList.remove('closed');if(own)li.classList.remove('closed')})});
}
$('#tocBtn')&&$('#tocBtn').addEventListener('click',()=>{if(MOB())body.classList.toggle('tocopen');else{body.classList.toggle('tochide');LS.s('wb-toc',body.classList.contains('tochide')?'0':'1')}});
$('#tocClose')&&$('#tocClose').addEventListener('click',()=>{if(MOB())body.classList.remove('tocopen');else{body.classList.add('tochide');LS.s('wb-toc','0')}});
if(LS.g('wb-toc')==='0'&&!MOB())body.classList.add('tochide');
$('.scrim')&&$('.scrim').addEventListener('click',()=>body.classList.remove('tocopen'));
document.addEventListener('keydown',e=>{if(e.key==='Escape')body.classList.remove('tocopen')});
/* resizable TOC */
const W0=parseInt(LS.g('wb-tocw'));if(W0)root.style.setProperty('--toc',W0+'px');
const rz=$('.rz');
if(rz){let sx=0,sw=0,raf=0,nw=0,ty=0;const tip=$('.rztip',rz),hint=$('.rzhint');
  const show=()=>{tip.textContent=Math.round(nw||toc.getBoundingClientRect().width)+' px';tip.style.transform='translateY('+(ty-toc.getBoundingClientRect().top-14)+'px)'};
  const mv=e=>{nw=Math.max(220,Math.min(MOB()?innerWidth*.96:Math.min(680,innerWidth*.6),sw+e.clientX-sx));ty=e.clientY;if(!raf)raf=requestAnimationFrame(()=>{root.style.setProperty('--toc',nw+'px');show();raf=0})};
  const up=()=>{body.classList.remove('rzing');removeEventListener('pointermove',mv);removeEventListener('pointerup',up);if(nw)LS.s('wb-tocw',Math.round(nw))};
  const hideHint=()=>{if(hint&&!hint.hidden){hint.classList.add('out');setTimeout(()=>hint.hidden=true,400);LS.s('wb-rzhint','1')}};
  rz.addEventListener('pointerdown',e=>{e.preventDefault();hideHint();sx=e.clientX;sw=toc.getBoundingClientRect().width;nw=sw;ty=e.clientY;show();body.classList.add('rzing');addEventListener('pointermove',mv,{passive:true});addEventListener('pointerup',up)});
  rz.addEventListener('pointermove',e=>{if(!body.classList.contains('rzing')){ty=e.clientY;nw=0;show()}},{passive:true});
  if(hint&&!LS.g('wb-rzhint')&&!MOB()&&!body.classList.contains('tochide')){setTimeout(()=>{hint.hidden=false},900);setTimeout(hideHint,8000)}
  rz.addEventListener('dblclick',()=>{root.style.removeProperty('--toc');LS.s('wb-tocw','')});
}
/* ---------- progress (CSS scroll-timeline when supported) / totop ---------- */
const prog=$('.prog'),tt=$('.totop'),CSSPROG=window.CSS&&CSS.supports&&CSS.supports('animation-timeline:scroll()');let maxY=1,tick=false,lastOn=null,mT=0;
const measure=()=>{maxY=Math.max(1,root.scrollHeight-innerHeight)};
const measureSoon=()=>{if(!mT)mT=setTimeout(()=>{mT=0;measure()},200)};measure();
addEventListener('resize',measureSoon,{passive:true});if(!CSSPROG&&'ResizeObserver' in window)new ResizeObserver(measureSoon).observe(body);
function onS(){tick=false;const y=scrollY;if(prog&&!CSSPROG)prog.style.transform='scaleX('+Math.min(1,y/maxY)+')';const on=y>600;if(on!==lastOn){tt&&tt.classList.toggle('on',on);lastOn=on}}
/* v10: no scroll-linked JS when CSS scroll-timeline drives the progress bar — the back-to-top toggle uses an IO sentinel */
if(CSSPROG&&'IntersectionObserver' in window){const sn=document.createElement('div');sn.style.cssText='position:absolute;top:600px;left:0;width:1px;height:1px;pointer-events:none';body.appendChild(sn);
  new IntersectionObserver(es=>{const en=es[0],on=!en.isIntersecting&&en.boundingClientRect.top<0;if(on!==lastOn){tt&&tt.classList.toggle('on',on);lastOn=on}}).observe(sn)}
else{addEventListener('scroll',()=>{if(!tick){tick=true;requestAnimationFrame(onS)}},{passive:true});onS()}
tt&&tt.addEventListener('click',()=>lenis?lenis.scrollTo(0):scrollTo({top:0,behavior:'smooth'}));
/* ---------- v12 floating nav cluster (.fab): tap/hover/focus to open; fades while scrolling; history back falls back to home ---------- */
const fab=$('.fab');if(fab){const t=fab.querySelector('.fabt');let sT=0,sc=false;const items=()=>$$('.fb',fab);
  const SSK='wb-hist';let hn=0;try{hn=(+sessionStorage.getItem(SSK)||0)+1;sessionStorage.setItem(SSK,hn)}catch(e){}const hl0=history.length;
  const canBack=()=>(window.navigation&&'canGoBack' in navigation)?navigation.canGoBack:(hn>1||history.length>hl0);
  const bk=$('[data-a="back"]',fab),fw=$('[data-a="fwd"]',fab);
  const upd=()=>{if(bk)bk.dataset.tip=canBack()?'后退':'后退 · 回首页';if(fw&&window.navigation&&'canGoForward' in navigation){fw.disabled=!navigation.canGoForward;fw.dataset.tip=fw.disabled?'前进（无记录）':'前进'}};upd();
  if(window.navigation)navigation.addEventListener('currententrychange',upd);
  const set=(o,focus)=>{fab.classList.toggle('open',o);t.setAttribute('aria-expanded',o);if(o){upd();if(focus){const f=items().find(x=>!x.disabled);f&&f.focus()}}};
  t.addEventListener('click',e=>{e.stopPropagation();set(!fab.classList.contains('open'),e.detail===0)});
  document.addEventListener('click',e=>{if(fab.classList.contains('open')&&!fab.contains(e.target))set(false)});
  fab.addEventListener('keydown',e=>{if(e.key==='Escape'){set(false);t.focus();return}
    if(e.key==='ArrowUp'||e.key==='ArrowDown'){const L=items().filter(x=>!x.disabled);const i=L.indexOf(document.activeElement);if(i<0&&e.target!==t)return;e.preventDefault();const n=e.target===t?L.length-1:(i+(e.key==='ArrowDown'?1:-1)+L.length)%L.length;L[n].focus()}});
  const go=y=>lenis?lenis.scrollTo(y):scrollTo({top:y,behavior:'smooth'});
  fab.addEventListener('click',e=>{const b=e.target.closest('[data-a]');if(!b)return;const a=b.dataset.a;
    if(a==='back'){if(canBack())history.back();else location.href='index.html'}else if(a==='fwd')history.forward();else if(a==='top')go(0);else if(a==='bot'){measure();go(root.scrollHeight)}
    if(MOB())setTimeout(()=>set(false),250)});
  addEventListener('scroll',()=>{if(!sc){sc=true;fab.classList.add('sc')}clearTimeout(sT);sT=setTimeout(()=>{sc=false;fab.classList.remove('sc');ring()},700)},{passive:true});
  /* progress ring: updated once when scrolling settles (a scroll-driven SVG animation repaints every frame) */
  const rc=fab.querySelector('.fring circle'),ring=()=>{if(!rc)return;const h=root.scrollHeight-innerHeight;rc.style.strokeDashoffset=(113.1*(1-(h>0?Math.min(1,scrollY/h):0))).toFixed(1)};ring()}
/* ---------- scroll-spy: IntersectionObserver only (no layout reads while scrolling) ----------
   Band = everything above 28% of the viewport. A heading is "passed" when it is in the band.
   Headings inside skipped content (content-visibility / lazy template) fall back to their container being fully passed. */
if(tree&&'IntersectionObserver' in window){
  const links=tocLinks(),n=links.length,ids=links.map(a=>a.getAttribute('href').slice(1));
  const hAbove=new Uint8Array(n),cGone=new Map();let raf=0;const idx=new Map(),cont=new Array(n);
  const TOPM=-(parseInt(getComputedStyle(root).getPropertyValue('--top'))||56);
  const hio=new IntersectionObserver(es=>{es.forEach(e=>{const i=idx.get(e.target);if(i!==undefined)hAbove[i]=e.isIntersecting?1:0});sched()},{rootMargin:'100000px 0px -72% 0px'});
  // container fully above the band  <=>  container NOT intersecting the region below the 28% line, and its top is above it
  const cio2=new IntersectionObserver(es=>{es.forEach(e=>{const g=!e.isIntersecting&&e.boundingClientRect.top<(e.rootBounds?e.rootBounds.top:0);cGone.set(e.target,g)});sched()},{rootMargin:'-28% 0px 100000px 0px'});
  function bind(i){const el=document.getElementById(ids[i]);const c=el?el.closest('section.blk,.bk'):null;
    if(el){idx.set(el,i);hio.observe(el)}
    let pc=c;if(!el){const lb=findLazy(ids[i]);pc=lb?lb.closest('.bk'):null}
    cont[i]=pc;if(pc&&!cGone.has(pc)){cGone.set(pc,false);cio2.observe(pc)}}
  for(let i=0;i<n;i++)bind(i);
  onDehyd.push(body=>{for(const [el,i] of [...idx]){if(body.contains(el)){hio.unobserve(el);idx.delete(el);hAbove[i]=0}}});
  onHyd.push(body=>{const card=body.closest('.bk');for(let i=0;i<n;i++){if(cont[i]!==card)continue;const el=document.getElementById(ids[i]);if(el&&!idx.has(el))bind(i)}sched()});
  function sched(){if(!raf)raf=requestAnimationFrame(spy)}
  let ancs=[];
  function spy(){raf=0;let ans=0;for(let i=n-1;i>=0;i--){if(hAbove[i]||(cont[i]&&cGone.get(cont[i]))){ans=i;break}}
    const a=links[ans];if(!a||a===cur)return;ensure(a);cur&&cur.classList.remove('act');cur=a;a.classList.add('act');
    /* branch expansion + TOC auto-scroll need layout: defer until scrolling pauses so flings stay compositor-only */
    clearTimeout(syncT);syncT=setTimeout(sync,140)}
  sync=function(){const a=cur;if(!a)return;if(performance.now()-lastScroll<120){syncT=setTimeout(sync,140);return}
    ancs.forEach(x=>x.classList.remove('anc'));ancs=[];
    let li=a.closest('li').parentElement.closest('li');while(li){li.classList.remove('closed');const x=li.querySelector(':scope>.row>a');x.classList.add('anc');ancs.push(x);li=li.parentElement.closest('li')}
    if(tb&&(!MOB()||body.classList.contains('tocopen'))){const r=a.getBoundingClientRect(),br=tb.getBoundingClientRect();if(r.top<br.top+30||r.bottom>br.bottom-30)tb.scrollTo({top:tb.scrollTop+r.top-br.top-br.height/3})}}
}
/* ---------- reveal + structure bars + charts ---------- */
const ro='IntersectionObserver' in window&&!RM?new IntersectionObserver(es=>es.forEach(en=>{if(en.isIntersecting){en.target.classList.add('in','go');ro.unobserve(en.target)}}),{rootMargin:'0px 0px -5% 0px'}):null;
const REV='.rv,.sbar,.vchart,.hbar';
function reveal(r){$$(REV,r).forEach(el=>ro?ro.observe(el):el.classList.add('in','go'))}
reveal(document);onHyd.push(reveal);
/* ---------- pause infinite animations when off-screen ---------- */
if('IntersectionObserver' in window){const lo2=new IntersectionObserver(es=>es.forEach(e=>e.target.classList.toggle('run',e.isIntersecting)),{rootMargin:'100px 0px'});$$('.covflow,.floaty,.loop').forEach(el=>lo2.observe(el))}
/* ---------- instant navigation: prefetch on hover / touch (fallback when Speculation Rules are unsupported) ---------- */
if(!(HTMLScriptElement.supports&&HTMLScriptElement.supports('speculationrules'))){const done=new Set();const pf=e=>{const a=e.target.closest&&e.target.closest('a[href$=".html"],a[href*=".html#"]');if(!a)return;const u=a.href.split('#')[0];if(done.has(u)||u===location.href.split('#')[0])return;done.add(u);const l=document.createElement('link');l.rel='prefetch';l.href=u;document.head.appendChild(l)};
  document.addEventListener('pointerover',pf,{passive:true});document.addEventListener('touchstart',pf,{passive:true})}
/* ---------- print a block ---------- */
$$('[data-print]').forEach(b=>b.addEventListener('click',()=>{body.classList.add('pk');addEventListener('afterprint',()=>body.classList.remove('pk'),{once:true});print();setTimeout(()=>body.classList.remove('pk'),1500)}));
/* ---------- era band ---------- */
const eb=$('.eraband');if(eb&&'IntersectionObserver' in window){const sp=$$('span',eb);const eo=new IntersectionObserver(es=>es.forEach(en=>{if(en.isIntersecting){const i=+en.target.dataset.era;sp.forEach((x,j)=>x.classList.toggle('on',j===i))}}),{rootMargin:'-30% 0px -60% 0px'});$$('[data-era]').forEach(e=>{if(e.dataset.era!=='')eo.observe(e)})}
/* ---------- lazy Mermaid ---------- */
let merP=null;const merQ=[];
function loadMer(){if(merP)return merP;merP=new Promise((res,rej)=>{const s=document.createElement('script');s.src=body.dataset.mer||'assets/vendor/mermaid.min.js';s.onload=()=>{initMer();res()};s.onerror=rej;document.head.appendChild(s)});return merP}
function initMer(){const light=root.classList.contains('light');mermaid.initialize({startOnLoad:false,securityLevel:'loose',theme:light?'default':'dark',fontFamily:'"Noto Sans CJK SC","PingFang SC","Microsoft YaHei",sans-serif',flowchart:{htmlLabels:true,curve:'basis',useMaxWidth:true},mindmap:{useMaxWidth:true},themeVariables:light?{}:{primaryColor:'#26306a',primaryTextColor:'#eef',lineColor:'#ffcb5c',secondaryColor:'#3a2350',tertiaryColor:'#13324a'}})}
function renderMer(p){if(!p.dataset.src)p.dataset.src=p.textContent;loadMer().then(()=>mermaid.run({nodes:[p]})).catch(e=>{p.style.color='inherit';p.style.whiteSpace='pre-wrap';console.warn('mermaid',e)})}
function rerenderMer(){if(!window.mermaid)return;initMer();$$('pre.mermaid[data-processed]').forEach(p=>{p.removeAttribute('data-processed');p.innerHTML='';p.textContent=p.dataset.src;mermaid.run({nodes:[p]})})}
const mers=$$('pre.mermaid');
if(mers.length){if('IntersectionObserver' in window){const mo=new IntersectionObserver(es=>es.forEach(en=>{if(en.isIntersecting){mo.unobserve(en.target);renderMer(en.target)}}),{rootMargin:'700px 0px'});mers.forEach(p=>mo.observe(p))}else mers.forEach(renderMer)}
window.__merAll=()=>Promise.all(mers.map(p=>{renderMer(p);return loadMer()}));
/* ---------- filters ---------- */
const txt=it=>{if(!it.__t){const t=it.querySelector('template');it.__t=(it.textContent+(t?t.content.textContent:'')).toLowerCase()}return it.__t};
$$('.filters').forEach(f=>{const items=$$(f.dataset.target);const q=$('input',f);let cat='all';
  function apply(){const v=(q&&q.value||'').trim().toLowerCase();items.forEach(it=>{const okc=cat==='all'||it.dataset.cat===cat||it.dataset.t===cat;const okq=!v||txt(it).includes(v);it.classList.toggle('hidden',!(okc&&okq))});measure()}
  $$('button[data-cat]',f).forEach(b=>b.addEventListener('click',()=>{$$('button[data-cat]',f).forEach(x=>x.classList.remove('on'));b.classList.add('on');cat=b.dataset.cat;apply()}));
  let tq;q&&q.addEventListener('input',()=>{clearTimeout(tq);tq=setTimeout(apply,160)});});
$$('[data-expand]').forEach(b=>b.addEventListener('click',()=>{const open=b.dataset.state!=='open';if(open&&/\.bk/.test(b.dataset.expand))window.__hydrateAll();$$(b.dataset.expand).forEach(d=>d.open=open);b.dataset.state=open?'open':'closed';b.textContent=open?'全部收起':'全部展开';measure()}));
/* ---------- creed tools ---------- */
/* v17: .ctool clutter toolbar removed */
/* ---------- flashcards / quiz / order ---------- */
document.addEventListener('click',e=>{const f=e.target.closest('.fc');if(f)f.classList.toggle('flip')});
$$('[data-shuffle]').forEach(b=>b.addEventListener('click',()=>{const g=$(b.dataset.shuffle);[...g.children].sort(()=>Math.random()-.5).forEach(c=>{c.classList.remove('flip');g.appendChild(c)})}));
$$('.quiz').forEach(qz=>{let sc=0,done=0;const tot=$$('.q',qz).length,out=$('.score',qz);
  $$('.q',qz).forEach(q=>{const ans=q.dataset.a;$$('.opts button',q).forEach(b=>b.addEventListener('click',()=>{if(q.dataset.done)return;q.dataset.done=1;done++;
    if(b.dataset.k===ans){b.classList.add('ok');sc++}else{b.classList.add('no');$$('.opts button',q).find(x=>x.dataset.k===ans).classList.add('ok')}
    const ex=$('.ex',q);ex&&ex.classList.remove('hidden');out&&(out.textContent=`得分 ${sc} / ${tot}（已答 ${done}）`)}))});
  const rs=$('[data-reset]',qz);rs&&rs.addEventListener('click',()=>{sc=0;done=0;$$('.q',qz).forEach(q=>{delete q.dataset.done;$$('.opts button',q).forEach(b=>b.classList.remove('ok','no'));const ex=$('.ex',q);ex&&ex.classList.add('hidden')});out&&(out.textContent='得分 0 / '+tot)})});
$$('.ordgame').forEach(g=>{const seq=JSON.parse(g.dataset.seq),pool=$('.ord',g),ans=$('.ans',g),msg=$('.msg',g);let i=0;
  function init(){i=0;ans.textContent='';msg.textContent='';pool.innerHTML='';[...seq].sort(()=>Math.random()-.5).forEach(s=>{const b=document.createElement('button');b.textContent=s;b.onclick=()=>{if(s===seq[i]){b.classList.add('done');ans.textContent+=(i?' → ':'')+s;i++;if(i===seq.length)msg.textContent='🎉 全部正确！'}else{msg.textContent='✗ 下一个应是第 '+(i+1)+' 个';b.animate([{transform:'translateX(-4px)'},{transform:'translateX(4px)'},{transform:'none'}],{duration:220})}};pool.appendChild(b)})}
  init();$('[data-restart]',g)&&$('[data-restart]',g).addEventListener('click',init)});
/* ---------- kings interactive timeline ---------- */
$$('.kt').forEach(k=>{const info=$(k.dataset.info);
  k.addEventListener('click',e=>{const b=e.target.closest('.kb');if(!b)return;$$('.kb.sel',k).forEach(x=>x.classList.remove('sel'));b.classList.add('sel');
    info&&(info.innerHTML=b.dataset.html)});
  k.addEventListener('mouseover',e=>{const b=e.target.closest('.kb');if(b&&info&&!$('.kb.sel',k))info.innerHTML=b.dataset.html},{passive:true})});
$$('[data-kfilter]').forEach(btn=>btn.addEventListener('click',()=>{const k=$(btn.dataset.kt),v=btn.dataset.kfilter;$$('[data-kt="'+btn.dataset.kt+'"]').forEach(x=>x.classList.remove('on'));btn.classList.add('on');
  $$('.kb',k).forEach(b=>b.classList.toggle('dim',v!=='all'&&!b.classList.contains(v)))}));
/* ---------- covenant flow ---------- */
$$('.covflow').forEach(cf=>{const info=$(cf.dataset.info);cf.addEventListener('click',e=>{const n=e.target.closest('.nd');if(n&&info){info.innerHTML=n.dataset.html;$$('.nd',cf).forEach(x=>x.style.opacity=x===n?1:.55)}})});

/* ---------- v7 grouped nav dropdowns ---------- */
(()=>{const gs=$$('.nav .ng');if(!gs.length)return;let hov=matchMedia('(hover:hover)').matches,ht=0;
  const place=g=>{const r=g.querySelector('.ngb').getBoundingClientRect(),d=g.querySelector('.ndd');const w=Math.min(330,innerWidth*.94);d.style.setProperty('--ddx',Math.max(6,Math.min(r.left,innerWidth-w-6))+'px')};
  const close=x=>gs.forEach(g=>{if(g!==x&&g.classList.contains('open')){g.classList.remove('open');g.querySelector('.ngb').setAttribute('aria-expanded','false')}});
  const open=g=>{close(g);place(g);g.classList.add('open');g.querySelector('.ngb').setAttribute('aria-expanded','true')};
  gs.forEach(g=>{const b=g.querySelector('.ngb');b.addEventListener('click',e=>{e.stopPropagation();g.classList.contains('open')?close():open(g)});
    if(hov){g.addEventListener('pointerenter',()=>{clearTimeout(ht);ht=setTimeout(()=>open(g),90)});g.addEventListener('pointerleave',()=>{clearTimeout(ht);ht=setTimeout(()=>{if(!g.matches(':hover'))g.classList.remove('open')},220)})}});
  document.addEventListener('click',e=>{if(!e.target.closest('.ng'))close()});document.addEventListener('keydown',e=>{if(e.key==='Escape')close()});
  addEventListener('scroll',()=>{if(document.querySelector('.nav .ng.open'))close()},{passive:true});
  const cur=document.querySelector('.nav .ng.on');cur&&cur.scrollIntoView&&innerWidth<=1000&&(()=>{const nv=document.querySelector('.nav');nv.scrollLeft+=cur.getBoundingClientRect().left-nv.getBoundingClientRect().left-8})()})();
})();
/* v10: 14-day memorization tracker (localStorage) */
document.querySelectorAll('.memtrk').forEach(w=>{const k=w.dataset.k,bs=[...w.querySelectorAll('button[data-d]')],out=w.querySelector('.mtp b');let st={};try{st=JSON.parse(localStorage.getItem(k)||'{}')}catch(e){}
  const paint=()=>{let n=0;bs.forEach(b=>{const on=!!st[b.dataset.d];n+=on;b.setAttribute('aria-pressed',on)});if(out)out.textContent=n};
  w.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;if(b.classList.contains('mtr'))st={};else if(b.dataset.d)st[b.dataset.d]=!st[b.dataset.d];try{localStorage.setItem(k,JSON.stringify(st))}catch(e){}paint()});paint()});
/* v11.1 one-row shelf: edge fades, arrows, tap → book, active spine follows reading */
(()=>{const sh=document.getElementById('shelf');if(!sh)return;
const wraps=[...sh.querySelectorAll('.spwrap')];
const upd=w=>{const s=w.firstElementChild.nextElementSibling;const l=s.scrollLeft>2,r=s.scrollLeft+s.clientWidth<s.scrollWidth-2;w.classList.toggle('cl',l);w.classList.toggle('cr',r)};
wraps.forEach(w=>{const s=w.querySelector('.spines');let q=0;s.addEventListener('scroll',()=>{if(!q){q=1;requestAnimationFrame(()=>{q=0;upd(w)})}},{passive:true});upd(w);
 w.querySelectorAll('.spbtn').forEach(b=>b.addEventListener('click',()=>s.scrollBy({left:(b.classList.contains('l')?-1:1)*s.clientWidth*.8,behavior:'smooth'})));});
addEventListener('resize',()=>wraps.forEach(upd),{passive:true});
const map=new Map();sh.querySelectorAll('.spines a').forEach(a=>map.set(a.getAttribute('href').slice(3),a));
let cur=null;const act=id=>{const a=map.get(id);if(!a||a===cur)return;cur&&cur.classList.remove('on');a.classList.add('on');cur=a;const s=a.parentElement,x=a.offsetLeft-s.clientWidth/2+a.offsetWidth/2;s.scrollTo({left:Math.max(0,x),behavior:'smooth'})};
let jt=0;['wheel','touchstart','keydown'].forEach(t=>addEventListener(t,()=>{jt++},{passive:true}));const off=()=>parseFloat(getComputedStyle(document.documentElement).scrollPaddingTop)||76;
sh.addEventListener('click',e=>{const a=e.target.closest('.spines a');if(!a||e.metaKey||e.ctrlKey)return;const id=a.getAttribute('href').slice(3);const bk=document.getElementById('bk-'+id);if(!bk)return;e.preventDefault();act(id);
 history.replaceState(null,'','#b-'+id);const my=++jt;const go=()=>{if(my!==jt)return;const d=bk.getBoundingClientRect().top-off();if(Math.abs(d)>3)scrollTo({top:scrollY+d,behavior:'instant'})};go();[120,350,800,1500].forEach(t=>setTimeout(go,t));
 bk.classList.add('spot');setTimeout(()=>bk.classList.remove('spot'),1800)});
if('IntersectionObserver'in window){const io=new IntersectionObserver(es=>{for(const e of es)if(e.isIntersecting){act(e.target.id.slice(3))}},{rootMargin:'-35% 0px -60% 0px'});document.querySelectorAll('article.bk[id^="bk-"]').forEach(b=>io.observe(b))}
})();
/* v11.1 fit labels in proportional bars: hide text that can't fit (tooltip/click keeps details) */
(()=>{const SEL='.kt .kb,.dk,.dm,.obar>span,.cbar>a';let t=0;const run=()=>{const els=[...document.querySelectorAll(SEL)];els.forEach(e=>e.classList.remove('tx0'));const bad=els.filter(e=>e.clientWidth>0&&e.clientWidth<26&&e.scrollWidth>e.clientWidth+1);bad.forEach(e=>e.classList.add('tx0'))};
const go=()=>{clearTimeout(t);t=setTimeout(()=>requestAnimationFrame(run),150)};if(document.readyState!=='loading')go();else addEventListener('DOMContentLoaded',go);addEventListener('load',go);addEventListener('resize',go,{passive:true});window.__fitBars=run})();

/* v12.2 hideable top bar — modes (localStorage wb-nav): auto = hide on scroll down / reveal on scroll up; pin = always shown; hide = stays hidden until the pull-tab, the ✦ menu or 🎨 panel brings it back.
   Only transform moves (no layout shift); --topv drives sticky offsets / scroll-padding. */
(()=>{const R=document.documentElement,B=document.body,top=document.getElementById('topbar');if(!top)return;
const tab=document.getElementById('navTab'),hb=document.getElementById('navHide'),tp=document.getElementById('tpanel');
const LS={g:k=>{try{return localStorage.getItem(k)}catch(e){return null}},s:(k,v)=>{try{localStorage.setItem(k,v)}catch(e){}}};
let mode=/^(auto|pin|hide)$/.test(R.dataset.nav||'')?R.dataset.nav:'auto',hid=R.classList.contains('navhid'),lock=0,ly=scrollY,acc=0,raf=0,mx=0;
let mxT=0;const updMx=()=>{mx=Math.max(0,R.scrollHeight-innerHeight)};const updMxSoon=()=>{if(!mxT)mxT=setTimeout(()=>{mxT=0;updMx()},250)};updMx();addEventListener('resize',updMxSoon,{passive:true});if('ResizeObserver'in window)new ResizeObserver(updMxSoon).observe(B);
const busy=()=>B.classList.contains('tocopen')||!!document.querySelector('.nav .ng.open')||(tp&&!tp.hidden);
const nvBtns=[...document.querySelectorAll('.nvseg [data-nav]')],nvFbs=[...document.querySelectorAll('.fb[data-a=nav]')];
function sync(modeChanged){if(modeChanged&&R.dataset.nav!==mode)R.dataset.nav=mode;
  tab&&tab.setAttribute('aria-expanded',String(!hid));hb&&hb.setAttribute('aria-expanded',String(!hid));
  if(modeChanged)nvBtns.forEach(b=>b.setAttribute('aria-checked',String(b.dataset.nav===mode)));
  const tip=hid?'显示顶栏':'收起顶栏';nvFbs.forEach(b=>{b.dataset.tip=tip;b.setAttribute('aria-label',tip)})}
const nvEls=[top,tab,document.querySelector('.prog'),document.querySelector('.toc'),document.querySelector('.fab'),document.querySelector('.scrim'),...document.querySelectorAll('.filters,.eraband,.hfil')].filter(Boolean);
const smEls=[...document.querySelectorAll('.testb,.lbody h3.lsec')];
/* v14.3: keep scroll-padding / scroll-margin adapted while the top bar is hidden, without toggling a root class or inherited var (O(1) style work) */
const setPad=h=>{if(h)R.style.scrollPaddingTop='12px';else R.style.removeProperty('scroll-padding-top');smEls.forEach(e=>{if(h)e.style.scrollMarginTop=e.classList.contains('lsec')?'14px':'12px';else e.style.removeProperty('scroll-margin-top')})};
if(hid)nvEls.forEach(e=>e.classList.add('navhid'));
R.classList.remove('navhid');setPad(hid);
function setHid(h,force){if(h&&!force&&busy())return;if(h&&tp&&!tp.hidden){tp.hidden=true;const b=document.getElementById('tpBtn');b&&b.setAttribute('aria-expanded','false')}if(h!==hid){hid=h;nvEls.forEach(e=>e.classList.toggle('navhid',h));setPad(h)}sync()}
function setMode(m){if(m!=='hide'&&mode!=='hide')LS.s('wb-navp',m);mode=m;LS.s('wb-nav',m);setHid(m==='hide',true);sync(true);lock=performance.now()+500}
const restore=()=>{const p=LS.g('wb-navp');setMode(p==='pin'?'pin':'auto')};
const toggle=()=>{if(hid){if(mode==='hide')restore();else setHid(false)}else setMode('hide')};
hb&&hb.addEventListener('click',e=>{e.stopPropagation();setMode('hide');tab&&tab.focus({preventScroll:true})});
tab&&tab.addEventListener('click',()=>{if(mode==='hide')restore();else{setHid(false);lock=performance.now()+500}const f=document.getElementById('tocBtn');f&&document.activeElement===tab&&f.focus({preventScroll:true})});
document.addEventListener('click',e=>{const b=e.target.closest('.fb[data-a=nav]');if(b){toggle();return}const s=e.target.closest('.nvseg [data-nav]');if(s){setMode(s.dataset.nav);return}
  if(e.target.closest('a[href^="#"],.toc a,#tocBtn'))lock=performance.now()+1100});
top.addEventListener('focusin',()=>{if(hid)setHid(false)});
document.getElementById('tocBtn')&&document.getElementById('tocBtn').addEventListener('click',()=>setHid(false,true));
addEventListener('scroll',()=>{if(raf)return;raf=requestAnimationFrame(()=>{raf=0;const y=scrollY,d=y-ly;ly=y;if(performance.now()<lock){acc=0;return}
  if(y<70){if(mode!=='hide'&&hid)setHid(false);acc=0;return}
  if(mode==='pin'){if(hid)setHid(false);return}
  if(mx>0&&y>=mx-2)return; /* iOS bottom bounce (cached mx avoids forced layout on scroll) */
  if((d>0)!==(acc>0))acc=0;acc+=d;
  if(acc>28&&!hid)setHid(true);else if(acc<-40&&hid&&mode==='auto')setHid(false)})},{passive:true});
document.addEventListener('keydown',e=>{if(e.altKey&&!e.ctrlKey&&!e.metaKey&&(e.key==='n'||e.key==='N'||e.code==='KeyN')){e.preventDefault();toggle()}});
sync(true);window.__nav={hide:()=>setHid(true,true),show:()=>setHid(false,true),mode:setMode,get state(){return{mode,hid}}}})();

/* v18: 1.2 books-matrix.html instant testament/genre filter + keyword search */
(()=>{const bar=document.getElementById('bmBar'),wrap=document.getElementById('bmWrap');if(!bar||!wrap)return;
const tabs=[...bar.querySelectorAll('.bm-tab[data-bm-t]')];
const pills=[...bar.querySelectorAll('.bm-pill[data-bm-cat]')];
const inp=document.getElementById('bmQ'),cnt=document.getElementById('bmCnt'),emp=document.getElementById('bmEmpty');
const grps=[...wrap.querySelectorAll('.bm-grp')];
const cards=[...wrap.querySelectorAll('.bm-card')];
let curT='all',curCat='all';
function apply(){
  const q=(inp?inp.value:'').trim().toLowerCase();
  let shown=0;
  for(const g of grps){
    const gt=g.dataset.t,gc=g.dataset.cat;
    if((curT!=='all'&&gt!==curT)||(curCat!=='all'&&gc!==curCat)){g.hidden=true;continue}
    let gShown=0;
    for(const card of g.querySelectorAll('.bm-card')){
      const ok=!q||(card.dataset.s||'').includes(q);
      card.hidden=!ok;
      if(ok){gShown++;shown++}
    }
    g.hidden=(gShown===0);
  }
  if(cnt)cnt.textContent=shown+' / '+cards.length+' 卷';
  if(emp)emp.hidden=(shown>0);
}
tabs.forEach(t=>t.addEventListener('click',()=>{
  curT=t.dataset.bmT||'all';
  if(curCat!=='all'&&curT!=='all'){
    const p=pills.find(x=>x.dataset.bmCat===curCat);
    if(p&&p.dataset.bmT&&p.dataset.bmT!==curT){curCat='all';pills.forEach(x=>x.classList.toggle('on',x.dataset.bmCat==='all'))}
  }
  tabs.forEach(x=>{const on=x===t;x.classList.toggle('on',on);x.setAttribute('aria-selected',String(on))});
  apply();
}));
pills.forEach(p=>p.addEventListener('click',()=>{
  curCat=p.dataset.bmCat||'all';
  if(curCat!=='all'&&p.dataset.bmT&&curT!=='all'&&curT!==p.dataset.bmT){
    curT='all';tabs.forEach(x=>{const on=x.dataset.bmT==='all';x.classList.toggle('on',on);x.setAttribute('aria-selected',String(on))});
  }
  pills.forEach(x=>x.classList.toggle('on',x===p));
  apply();
}));
inp&&inp.addEventListener('input',apply);
})();


/* === v24: Filter/Search for OverviewBible & 60 Charts + Fullscreen Lightbox === */
(function(){
  // 1. Live filter & search bars
  document.querySelectorAll('.ob-bar[data-ob-scope]').forEach(function(bar){
    var scope = bar.getAttribute('data-ob-scope');
    var sel = scope === 'books' ? '.ob-bcard' : (scope === 'authors' ? '.ob-acard' : '.c60-card');
    var cards = Array.prototype.slice.call(document.querySelectorAll(sel));
    if (!cards.length) return;
    var active = 'all', q = '';
    var cntEl = bar.querySelector('.ob-cnt b');
    var inp = bar.querySelector('.ob-search');
    function apply(){
      var shown = 0;
      cards.forEach(function(el){
        var okF = active === 'all'
          || el.getAttribute('data-t') === active
          || el.getAttribute('data-cat') === active
          || el.getAttribute('data-role') === active;
        var okQ = !q || (el.getAttribute('data-q') || '').indexOf(q) !== -1;
        var vis = okF && okQ;
        el.hidden = !vis;
        if (vis) shown++;
      });
      if (cntEl) cntEl.textContent = String(shown);
      // Hide empty section blocks when filtering
      document.querySelectorAll('.ob-bgrid,.ob-agrid,.c60-grid,.c60-vgrid').forEach(function(g){
        var any = !!g.querySelector(sel + ':not([hidden])');
        g.hidden = !any;
        var prev = g.previousElementSibling;
        if (prev && /^H[23]$/.test(prev.tagName)) prev.hidden = !any;
      });
    }
    bar.querySelectorAll('.ob-fb').forEach(function(btn){
      btn.addEventListener('click', function(){
        bar.querySelectorAll('.ob-fb').forEach(function(b){ b.classList.remove('on'); });
        btn.classList.add('on');
        active = btn.getAttribute('data-f') || 'all';
        apply();
      });
    });
    if (inp) inp.addEventListener('input', function(){ q = inp.value.trim().toLowerCase(); apply(); });
  });

  // 2. Shared Fullscreen Lightbox
  var trigs = Array.prototype.slice.call(document.querySelectorAll('.lb-trig[data-lb-src]'));
  if (!trigs.length) return;
  var modal = document.createElement('div');
  modal.className = 'lb-modal'; modal.hidden = true; modal.setAttribute('role','dialog'); modal.setAttribute('aria-modal','true');
  modal.innerHTML = '<div class="lb-top"><div class="lb-cap"></div><div class="lb-acts">'
    + '<button type="button" class="lb-btn" data-lb="prev" aria-label="上一张">← 上一张</button>'
    + '<button type="button" class="lb-btn" data-lb="next" aria-label="下一张">下一张 →</button>'
    + '<button type="button" class="lb-btn" data-lb="zoom">🔍 缩放</button>'
    + '<button type="button" class="lb-btn" data-lb="close" aria-label="关闭">✕ 关闭</button>'
    + '</div></div><div class="lb-stage"><img alt=""></div>';
  document.body.appendChild(modal);
  var capEl = modal.querySelector('.lb-cap'), stage = modal.querySelector('.lb-stage'), imgEl = stage.querySelector('img');
  var prevBtn = modal.querySelector('[data-lb="prev"]'), nextBtn = modal.querySelector('[data-lb="next"]');
  var grp = [], cur = 0;

  function showAt(i){
    if (!grp.length) return;
    cur = (i + grp.length) % grp.length;
    var el = grp[cur];
    stage.classList.remove('zoomed');
    imgEl.src = el.getAttribute('data-lb-src') || '';
    imgEl.alt = el.getAttribute('data-lb-title') || '';
    capEl.textContent = (grp.length > 1 ? '(' + (cur + 1) + '/' + grp.length + ') ' : '') + (el.getAttribute('data-lb-title') || '');
    prevBtn.hidden = grp.length <= 1;
    nextBtn.hidden = grp.length <= 1;
    modal.hidden = false;
    document.body.style.overflow = 'hidden';
  }
  function closeLb(){ modal.hidden = true; document.body.style.overflow = ''; stage.classList.remove('zoomed'); }

  trigs.forEach(function(el){
    el.addEventListener('click', function(){
      var g = el.getAttribute('data-lb-group');
      grp = g ? trigs.filter(function(x){ return x.getAttribute('data-lb-group') === g && !x.closest('[hidden]'); }) : [el];
      var idx = grp.indexOf(el);
      showAt(idx >= 0 ? idx : 0);
    });
  });
  modal.addEventListener('click', function(e){
    var b = e.target.closest('[data-lb]');
    if (b) {
      var a = b.getAttribute('data-lb');
      if (a === 'close') closeLb();
      else if (a === 'prev') showAt(cur - 1);
      else if (a === 'next') showAt(cur + 1);
      else if (a === 'zoom') stage.classList.toggle('zoomed');
      return;
    }
    if (e.target === imgEl) { stage.classList.toggle('zoomed'); return; }
    if (e.target === modal || e.target === stage) closeLb();
  });
  document.addEventListener('keydown', function(e){
    if (modal.hidden) return;
    if (e.key === 'Escape') closeLb();
    else if (e.key === 'ArrowLeft' && grp.length > 1) showAt(cur - 1);
    else if (e.key === 'ArrowRight' && grp.length > 1) showAt(cur + 1);
  });
})();


/* v25: 1-Click Fullscreen Native SVG/HTML Chart Focus Modal */
(function(){
  var exps = document.querySelectorAll('.c60-exp[data-c60-expand]');
  if (!exps.length) return;
  var modal = document.createElement('div');
  modal.className = 'c60-modal'; modal.hidden = true; modal.setAttribute('role','dialog'); modal.setAttribute('aria-modal','true');
  modal.innerHTML = '<div class="c60-mbox"><div class="c60-mtop"><b class="c60-mcap"></b><button type="button" class="c60-mclose">✕ 关闭</button></div><div class="c60-mbody"></div></div>';
  document.body.appendChild(modal);
  var mcap = modal.querySelector('.c60-mcap'), mbody = modal.querySelector('.c60-mbody');
  function closeM(){ modal.hidden = true; document.body.style.overflow = ''; mbody.innerHTML = ''; }
  exps.forEach(function(btn){
    btn.addEventListener('click', function(){
      var card = document.getElementById(btn.getAttribute('data-c60-expand'));
      if (!card) return;
      var num = card.querySelector('.ob-no'), ttl = card.querySelector('.c60-title'), vis = card.querySelector('.c60-vis'), note = card.querySelector('.c60-note');
      mcap.textContent = (num ? num.textContent + ' · ' : '') + (ttl ? ttl.textContent : '');
      mbody.innerHTML = '';
      if (vis) mbody.appendChild(vis.cloneNode(true));
      if (note) mbody.appendChild(note.cloneNode(true));
      modal.hidden = false; document.body.style.overflow = 'hidden';
    });
  });
  modal.querySelector('.c60-mclose').addEventListener('click', closeM);
  modal.addEventListener('click', function(e){ if (e.target === modal) closeM(); });
  document.addEventListener('keydown', function(e){ if (!modal.hidden && e.key === 'Escape') closeM(); });
})();
