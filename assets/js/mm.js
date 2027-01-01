/* v13.1 图标记忆地图: 5 modes per map, lazy panes (<template>), FLIP mode switch, once-only staggered entrance, IO-paused thread flow. */
(function(){'use strict';
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const maps=[...document.querySelectorAll('.mm')];if(!maps.length)return;
function pane(m,p){let el=m.querySelector(':scope>.mm-pane[data-p="'+p+'"]');if(el)return el;const t=m.querySelector(':scope>template[data-p="'+p+'"]');if(!t)return null;
  el=document.createElement('div');el.className='mm-pane';el.dataset.p=p;el.setAttribute('role','tabpanel');el.hidden=true;el.appendChild(t.content.cloneNode(true));t.replaceWith(el);return el}
function rects(el){const o=new Map();if(!el)return o;for(const t of el.querySelectorAll('[data-k]')){const r=t.getBoundingClientRect();if(r.width)o.set(t.dataset.k,r)}return o}
function show(m,p){const cur=m.querySelector(':scope>.mm-pane:not([hidden])');if(cur&&cur.dataset.p===p)return;
  const nx=pane(m,p);if(!nx)return;
  const before=(!RM&&cur)?rects(cur):null;const h0=m.offsetHeight;
  if(cur)cur.hidden=true;nx.hidden=false;
  m.querySelectorAll(':scope>.mm-tabs .mm-tab').forEach(b=>{const on=b.dataset.p===p;b.classList.toggle('on',on);b.setAttribute('aria-selected',on?'true':'false')});
  if(RM||!before)return;
  // FLIP: same item keeps its identity across modes
  let n=0;const anims=[];
  for(const t of nx.querySelectorAll('[data-k]')){const a=before.get(t.dataset.k);if(!a)continue;const b=t.getBoundingClientRect();if(!b.width)continue;
    const dx=a.left-b.left,dy=a.top-b.top;if(Math.abs(dx)<1&&Math.abs(dy)<1)continue;
    if(n++>140)break;
    if(Math.abs(dy)>innerHeight*1.5)continue;
    anims.push([t,dx,dy,a.width/b.width])}
  for(const [t,dx,dy,s] of anims){try{t.animate([{transform:`translate(${dx}px,${dy}px) scale(${Math.min(1.6,Math.max(.6,s))})`,opacity:.55},{transform:'none',opacity:1}],{duration:420,easing:'cubic-bezier(.2,.8,.2,1)'})}catch(e){}}
  if(!anims.length){nx.classList.remove('swap');void nx.offsetWidth;nx.classList.add('swap')}
  const r=m.getBoundingClientRect();if(r.top<0&&m.offsetHeight<h0){/* keep the tab row in view when the map shrinks */const tb=m.querySelector('.mm-tabs');tb&&tb.scrollIntoView({block:'nearest'})}}
document.addEventListener('click',e=>{const b=e.target.closest('.mm-tab');if(b){const m=b.closest('.mm');m&&show(m,b.dataset.p);return}
  const a=e.target.closest('.mm a[href]');if(a){const hr=a.getAttribute('href')||'';let id='';if(hr.startsWith('#'))id=decodeURIComponent(hr.slice(1));else if(hr.includes('#')){const [pg,hs]=hr.split('#');const cur=(location.pathname.split('/').pop()||'index.html');if(!pg||pg===cur)id=decodeURIComponent(hs)}if(id){if(window.__goTo){e.preventDefault();window.__goTo(id)}else{const el=document.getElementById(id);let d=el&&el.closest('details');while(d){d.open=true;d=d.parentElement.closest('details')}}}}});
document.addEventListener('keydown',e=>{const b=e.target.closest&&e.target.closest('.mm-tab');if(!b||!/^Arrow(Left|Right)$/.test(e.key))return;const all=[...b.parentElement.children];let i=all.indexOf(b)+(e.key==='ArrowRight'?1:-1);i=(i+all.length)%all.length;all[i].focus();all[i].click();e.preventDefault()});
if(!('IntersectionObserver' in window)||RM)return;
for(const m of maps){const r=m.getBoundingClientRect();if(r.top>innerHeight)m.classList.add('arm')}
const io=new IntersectionObserver(es=>{for(const en of es){const m=en.target;if(en.isIntersecting){if(!m.classList.contains('in')){m.classList.add('in');setTimeout(()=>m.classList.add('done'),1300)}m.classList.add('vis')}else m.classList.remove('vis')}},{rootMargin:'120px 0px'});
maps.forEach(m=>io.observe(m));
})();
