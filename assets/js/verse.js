/* v13 verse popovers — tap a scripture ref (.bvr[data-r]) to show 和合本修订版 (RCUV 2010) text; tap again / outside / Esc / × closes.
   Data: assets/data/rcuv/<BOOK>.json, lazy-loaded per book on first tap. */
(function(){'use strict';
const BN={GEN:'创世记',EXO:'出埃及记',LEV:'利未记',NUM:'民数记',DEU:'申命记',JOS:'约书亚记',JDG:'士师记',RUT:'路得记','1SA':'撒母耳记上','2SA':'撒母耳记下','1KI':'列王纪上','2KI':'列王纪下','1CH':'历代志上','2CH':'历代志下',EZR:'以斯拉记',NEH:'尼希米记',EST:'以斯帖记',JOB:'约伯记',PSA:'诗篇',PRO:'箴言',ECC:'传道书',SNG:'雅歌',ISA:'以赛亚书',JER:'耶利米书',LAM:'耶利米哀歌',EZK:'以西结书',DAN:'但以理书',HOS:'何西阿书',JOL:'约珥书',AMO:'阿摩司书',OBA:'俄巴底亚书',JON:'约拿书',MIC:'弥迦书',NAM:'那鸿书',HAB:'哈巴谷书',ZEP:'西番雅书',HAG:'哈该书',ZEC:'撒迦利亚书',MAL:'玛拉基书',MAT:'马太福音',MRK:'马可福音',LUK:'路加福音',JHN:'约翰福音',ACT:'使徒行传',ROM:'罗马书','1CO':'哥林多前书','2CO':'哥林多后书',GAL:'加拉太书',EPH:'以弗所书',PHP:'腓立比书',COL:'歌罗西书','1TH':'帖撒罗尼迦前书','2TH':'帖撒罗尼迦后书','1TI':'提摩太前书','2TI':'提摩太后书',TIT:'提多书',PHM:'腓利门书',HEB:'希伯来书',JAS:'雅各书','1PE':'彼得前书','2PE':'彼得后书','1JN':'约翰一书','2JN':'约翰二书','3JN':'约翰三书',JUD:'犹大书',REV:'启示录'};
const V=(document.querySelector('script[src*="verse.js"]')||{}).src||'';const ver=(V.match(/[?&]v=([^&]+)/)||[])[1]||'';
const cache={};let pop=null,cur=null,raf=0;
function load(b){if(!cache[b])cache[b]=fetch('assets/data/rcuv/'+b+'.json?v='+ver).then(r=>{if(!r.ok)throw 0;return r.json()}).catch(()=>null);return cache[b]}
function parse(s){const m=s.match(/^(\w+)\.(\d+)\.(\d+)(?:-(\d+)\.(\d+))?$/);if(!m)return null;const c1=+m[2],v1=+m[3];return{b:m[1],c1,v1,c2:m[4]?+m[4]:c1,v2:m[5]?+m[5]:v1}}
function title(r){const n=BN[r.b]||r.b;if(!r.v1)return n+' '+r.c1+(r.c2!==r.c1?'–'+r.c2:'')+(r.b==='PSA'?' 篇':' 章');return n+' '+r.c1+':'+r.v1+(r.c2!==r.c1?'–'+r.c2+':'+r.v2:(r.v2!==r.v1?'–'+r.v2:''))}
function url(r){return'https://www.bible.com/bible/140/'+r.b+'.'+r.c1+'.RCUVSS'}
const esc=s=>s.replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
function body(r,d){
  if(!d)return'<p class="vpx">⚠️ 经文数据暂时无法载入，请点下方链接在线阅读。</p>';
  if(!r.v1){let h='';for(let c=r.c1;c<=r.c2&&c<r.c1+4;c++){const hs=(d.h||{})[c]||[];h+='<div class="vph"><b>第 '+c+(r.b==='PSA'?' 篇':' 章')+'</b>'+(hs.length?'<ol>'+hs.map(x=>'<li><i>'+x[0]+'</i>'+esc(x[1])+'</li>').join('')+'</ol>':'')+'</div>'}
    return h+'<p class="vpx">整章经文较长，点下方链接阅读全章。</p>'}
  let o='',n=0,miss=0,tot=0;
  for(let c=r.c1;c<=r.c2;c++){const ch=(d.v||{})[c]||{};const a=c===r.c1?r.v1:1,b=c===r.c2?r.v2:(d.m||{})[c]||176;
    for(let v=a;v<=b;v++){tot++;if(tot>20)continue;const t=ch[v];if(t==null){miss++;continue}n++;let lab=v,tx=t;
      if(t[0]==='@'){const k=+t.slice(1);if(v>a&&k>=a)continue;lab=k+'–'+v;tx=ch[k]||''}
      o+='<span class="vpv"><sup>'+(r.c2!==r.c1?c+':':'')+lab+'</sup>'+esc(tx).replace(/\n/g,'<br>')+'</span>'}}
  if(!n)return'<p class="vpx">和合本修订版此处没有这一节编号（版本分节不同或属抄本异文，见该译本脚注），请点下方链接读全章。</p>';
  if(miss)o+='<p class="vpx" data-local-partial>以上为本地经节节选。</p>';
  else if(tot>n)o+='<p class="vpx">… 共 '+tot+' 节，余下请读全章。</p>';
  return o}
const SHORT=['创','出','利','民','申','书','士','得','撒上','撒下','王上','王下','代上','代下','拉','尼','斯','伯','诗','箴','传','歌','赛','耶','哀','结','但','何','珥','摩','俄','拿','弥','鸿','哈','番','该','亚','玛','太','可','路','约','徒','罗','林前','林后','加','弗','腓','西','帖前','帖后','提前','提后','多','门','来','雅','彼前','彼后','约一','约二','约三','犹','启'];
function embedded(r){
  const book=SHORT[Object.keys(BN).indexOf(r.b)];
  if(!book)return null;
  const q=new URLSearchParams({VERSION1:'rcuv',strongflag:'0',chineses:book,chap:r.c1});
  if(r.v1){
    if(r.c1===r.c2)q.set('sec',r.v1===r.v2?r.v1:r.v1+'-'+r.v2);
    else {q.set('sec',r.v1);q.set('chap2',r.c2);q.set('sec2',r.v2)}
  }
  const frame=document.createElement('iframe');
  frame.title=title(r)+' · 信望爱简体和合本修订版';
  frame.className='vpf';
  frame.sandbox='allow-same-origin';
  frame.referrerPolicy='no-referrer';
  frame.src='https://bible.fhl.net/gbdoc/new/read.php?'+q+'#'+r.c1+':'+(r.v1||1);
  return frame;
}
function ensure(){if(pop)return pop;pop=document.createElement('div');pop.id='vpop';pop.className='vpop';pop.setAttribute('role','dialog');pop.hidden=true;
  pop.innerHTML='<div class="vpa" aria-hidden="true"></div><header><b class="vpt"></b><span class="vpb">和合本修订版</span><button type="button" class="vpc" aria-label="关闭经文">✕</button></header><div class="vpbd" tabindex="-1"></div><footer><a class="vpl" target="_blank" rel="noopener">📖 读全章 ↗</a></footer>';
  document.body.appendChild(pop);pop.querySelector('.vpc').addEventListener('click',()=>close(true));return pop}
function place(){if(!cur||!pop||pop.hidden)return;const rs=cur.getClientRects();const vw=document.documentElement.clientWidth,vh=innerHeight;
  let r=rs[0]||cur.getBoundingClientRect();if(cur._px!=null){for(const x of rs){if(cur._px>=x.left-2&&cur._px<=x.right+2&&cur._py>=x.top-2&&cur._py<=x.bottom+2){r=x;break}}}
  if(r.bottom<0||r.top>vh){close();return}
  const top=parseFloat(getComputedStyle(document.documentElement).getPropertyValue('--topv'))||0;
  const sheet=vw<560;pop.classList.toggle('sheet',sheet);
  if(sheet){pop.style.left='';pop.style.maxHeight='';
    /* bottom sheet; if the ref sits where the sheet would cover it, dock the sheet at the top instead (no page scroll, no shift) */
    const h=pop.offsetHeight,u=cur.getBoundingClientRect();const dockTop=u.bottom>vh-h-14&&u.top>top+h+20;pop.classList.toggle('stop',dockTop);
    pop.style.top=dockTop?(top+6)+'px':'';
    if(!dockTop&&u.bottom>vh-h-14){pop.style.maxHeight=Math.max(150,vh-u.bottom-20)+'px'}
    return}
  const w=pop.offsetWidth;let x=Math.min(Math.max(8,r.left+r.width/2-w/2),vw-w-8);
  const u=cur.getBoundingClientRect();const below=vh-u.bottom-12,above=u.top-12-top;pop.style.maxHeight=Math.max(160,Math.min(420,Math.max(below,above)))+'px';const h=pop.offsetHeight;
  let up=below<h&&above>below;let y=up?u.top-h-10:u.bottom+10;
  pop.classList.toggle('up',up);pop.style.left=x+'px';pop.style.top=Math.max(top+4,Math.min(y,vh-h-6))+'px';
  pop.querySelector('.vpa').style.left=Math.min(w-18,Math.max(10,r.left+r.width/2-x-7))+'px'}
async function open(el){const r=parse(el.dataset.r||'');if(!r)return;const p=ensure();if(cur)cur.classList.remove('on'),cur.setAttribute('aria-expanded','false');
  cur=el;el.classList.add('on');el.setAttribute('aria-expanded','true');el.setAttribute('aria-controls','vpop');p._scrolled=0;
  p.setAttribute('aria-label',title(r));p.querySelector('.vpt').textContent=title(r);p.querySelector('.vpl').href=url(r);
  const bd=p.querySelector('.vpbd');bd.innerHTML='<p class="vpx vpld">载入经文…</p>';p.classList.remove('in');p.hidden=false;place();void p.offsetWidth;p.classList.add('in');/* sync reflow, not rAF: the entry transition can't be left half-applied when rAF is throttled */
  const d=await load(r.b);if(cur!==el)return;
  const text=body(r,d);
  if(!text.includes('class="vpv"')||text.includes('data-local-partial')){
    const frame=embedded(r);
    if(frame){
      bd.replaceChildren(frame);
      if(text.includes('data-local-partial')){
        const details=document.createElement('details');
        details.innerHTML='<summary>查看本地可用经节</summary>'+text;
        bd.append(details)
      }
    }else bd.innerHTML=text;
  }else bd.innerHTML=text;
  bd.scrollTop=0;place()}

function close(focus){if(!pop||pop.hidden)return;pop.classList.remove('in');pop.hidden=true;pop.querySelector('iframe')?.remove();if(cur){cur.classList.remove('on');cur.setAttribute('aria-expanded','false');if(focus)cur.focus({preventScroll:true})}cur=null}
function act(el,e){e.preventDefault();e.stopPropagation();if(el===cur){close();return}el._px=e.clientX!=null&&e.detail?e.clientX:null;el._py=e.clientY;open(el)}
document.addEventListener('click',e=>{const el=e.target.closest&&e.target.closest('.bvr[data-r]');if(el){act(el,e);return}if(pop&&!pop.hidden&&!pop.contains(e.target))close()},true);
document.addEventListener('keydown',e=>{if(e.key==='Escape'&&cur){close(true);return}const el=e.target.closest&&e.target.closest('.bvr[data-r]');if(el&&(e.key==='Enter'||e.key===' ')){act(el,e)}});
addEventListener('scroll',()=>{if(!cur||raf)return;raf=requestAnimationFrame(()=>{raf=0;place()})},{passive:true});
addEventListener('resize',()=>{if(cur)place()},{passive:true});
/* tabindex/role are added here (not in the HTML) to keep pages small; hydrated book cards are armed via MutationObserver */
const ric=window.requestIdleCallback||(f=>setTimeout(f,60));let armQ=false;
function arm(){armQ=false;const l=document.querySelectorAll('.bvr:not([tabindex])');for(let i=0;i<l.length;i++){l[i].tabIndex=0;l[i].setAttribute('role','button')}}
function qarm(){if(!armQ){armQ=true;ric(arm,{timeout:600})}}
qarm();try{new MutationObserver(ms=>{for(const m of ms){if(m.addedNodes.length){qarm();break}}}).observe(document.getElementById('main')||document.body,{childList:true,subtree:true})}catch(e){}
window.__verse={open:el=>open(el),close:()=>close(),get cur(){return cur}};
})();
