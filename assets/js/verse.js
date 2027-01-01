/* v17 verse popovers — single verse, verse range, whole chapter (创3), multi-chapter (创1-2 / 创1–11),
   multi-source switcher (RCUV 2010 / CUV / Dual) synced with top-right 🎨 panel + automatic fallback chain. */
(function(){'use strict';
const BN={GEN:'创世记',EXO:'出埃及记',LEV:'利未记',NUM:'民数记',DEU:'申命记',JOS:'约书亚记',JDG:'士师记',RUT:'路得记','1SA':'撒母耳记上','2SA':'撒母耳记下','1KI':'列王纪上','2KI':'列王纪下','1CH':'历代志上','2CH':'历代志下',EZR:'以斯拉记',NEH:'尼希米记',EST:'以斯帖记',JOB:'约伯记',PSA:'诗篇',PRO:'箴言',ECC:'传道书',SNG:'雅歌',ISA:'以赛亚书',JER:'耶利米书',LAM:'耶利米哀歌',EZK:'以西结书',DAN:'但以理书',HOS:'何西阿书',JOL:'约珥书',AMO:'阿摩司书',OBA:'俄巴底亚书',JON:'约拿书',MIC:'弥迦书',NAM:'那鸿书',HAB:'哈巴谷书',ZEP:'西番雅书',HAG:'哈该书',ZEC:'撒迦利亚书',MAL:'玛拉基书',MAT:'马太福音',MRK:'马可福音',LUK:'路加福音',JHN:'约翰福音',ACT:'使徒行传',ROM:'罗马书','1CO':'哥林多前书','2CO':'哥林多后书',GAL:'加拉太书',EPH:'以弗所书',PHP:'腓立比书',COL:'歌罗西书','1TH':'帖撒罗尼迦前书','2TH':'帖撒罗尼迦后书','1TI':'提摩太前书','2TI':'提摩太后书',TIT:'提多书',PHM:'腓利门书',HEB:'希伯来书',JAS:'雅各书','1PE':'彼得前书','2PE':'彼得后书','1JN':'约翰一书','2JN':'约翰二书','3JN':'约翰三书',JUD:'犹大书',REV:'启示录'};
const SH={GEN:'创',EXO:'出',LEV:'利',NUM:'民',DEU:'申',JOS:'书',JDG:'士',RUT:'得','1SA':'撒上','2SA':'撒下','1KI':'王上','2KI':'王下','1CH':'代上','2CH':'代下',EZR:'拉',NEH:'尼',EST:'斯',JOB:'伯',PSA:'诗',PRO:'箴',ECC:'传',SNG:'歌',ISA:'赛',JER:'耶',LAM:'哀',EZK:'结',DAN:'但',HOS:'何',JOL:'珥',AMO:'摩',OBA:'俄',JON:'拿',MIC:'弥',NAM:'鸿',HAB:'哈',ZEP:'番',HAG:'该',ZEC:'亚',MAL:'玛',MAT:'太',MRK:'可',LUK:'路',JHN:'约',ACT:'徒',ROM:'罗','1CO':'林前','2CO':'林后',GAL:'加',EPH:'弗',PHP:'腓',COL:'西','1TH':'帖前','2TH':'帖后','1TI':'提前','2TI':'提后',TIT:'多',PHM:'门',HEB:'来',JAS:'雅','1PE':'彼前','2PE':'彼后','1JN':'约壹','2JN':'约贰','3JN':'约叁',JUD:'犹',REV:'启'};
const V=(document.querySelector('script[src*="verse.js"]')||{}).src||'';
const ver=(V.match(/[?&]v=([^&]+)/)||[])[1]||'v17';
const LS={g:k=>{try{return localStorage.getItem(k)}catch(e){return null}},s:(k,v)=>{try{localStorage.setItem(k,v)}catch(e){}}};
const SRCS=['rcuv','cuv','both'];
const SRC_LAB={rcuv:'和合本修订版 2010',cuv:'和合本 CUV',both:'双译本对照'};
let src=LS.g('wb-bible');if(!SRCS.includes(src))src='rcuv';
const cache={rcuv:{},cuv:{},fhl:{}};
let pop=null,cur=null,curRef=null,activeCh=0,raf=0;

function loadLocal(s,b){
  if(!cache[s][b])cache[s][b]=fetch('assets/data/'+s+'/'+b+'.json?v='+ver).then(r=>{if(!r.ok)throw 0;return r.json()}).catch(()=>null);
  return cache[s][b];
}
function loadFhl(b,c){
  const k=b+'.'+c;
  if(!cache.fhl[k]){
    const cn=encodeURIComponent(SH[b]||b);
    cache.fhl[k]=fetch('https://bible.fhl.net/json/qb.php?chineses='+cn+'&chap='+c+'&version=rcuv&gb=1')
      .then(r=>{if(!r.ok)throw 0;return r.json()})
      .then(j=>{if(!j||!j.record||!j.record.length)return null;const ch={};for(const x of j.record){ch[x.sec]=String(x.bible_text||'').replace(/<[^>]+>/g,'').trim()}return{v:{[c]:ch},h:{},m:{[c]:j.record.length}}})
      .catch(()=>null);
  }
  return cache.fhl[k];
}
function parse(s){const m=s.match(/^(\w+)\.(\d+)\.(\d+)(?:-(\d+)\.(\d+))?$/);if(!m)return null;const c1=+m[2],v1=+m[3];return{b:m[1],c1,v1,c2:m[4]?+m[4]:c1,v2:m[5]?+m[5]:v1}}
function title(r){const n=BN[r.b]||r.b;if(!r.v1)return n+' '+r.c1+(r.c2!==r.c1?'–'+r.c2:'')+(r.b==='PSA'?' 篇':' 章');return n+' '+r.c1+':'+r.v1+(r.c2!==r.c1?'–'+r.c2+':'+r.v2:(r.v2!==r.v1?'–'+r.v2:''))}
function url(r,c){const ch=c||r.c1;return src==='cuv'?'https://www.bible.com/bible/48/'+r.b+'.'+ch+'.CUNPSS':'https://www.bible.com/bible/140/'+r.b+'.'+ch+'.RCUVSS'}
const esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));

function getVerse(d,c,v){
  if(!d||!d.v||!d.v[c])return null;
  const ch=d.v[c];const t=ch[v];if(t==null)return null;
  if(t[0]==='@'){const k=+t.slice(1);return{k,tx:ch[k]||'',merged:true}}
  return{k:v,tx:t,merged:false};
}

function renderChapter(r,chNum,dR,dC){
  const u=r.b==='PSA'?'篇':'章';
  const chR=(dR&&dR.v&&dR.v[chNum])||null;
  const chC=(dC&&dC.v&&dC.v[chNum])||null;
  const maxV=Math.max((dR&&dR.m&&dR.m[chNum])||0,(dC&&dC.m&&dC.m[chNum])||0,chR?Object.keys(chR).length:0,chC?Object.keys(chC).length:0);
  if(!maxV)return'<p class="vpx">⚠️ 第 '+chNum+' '+u+'经文暂未载入，请点下方链接在线阅读。</p>';
  const hMap={};
  if(dR&&dR.h&&dR.h[chNum])for(const x of dR.h[chNum])(hMap[x[0]]=hMap[x[0]]||[]).push(x[1]);
  let o='',n=0;
  for(let v=1;v<=maxV;v++){
    if(hMap[v])for(const h of hMap[v])o+='<div class="vp-sec">'+esc(h)+'</div>';
    const rv=getVerse(dR,chNum,v), cv=getVerse(dC,chNum,v);
    if(src==='both'){
      if(!rv&&!cv)continue;
      n++;
      const rTxt=rv?esc(rv.tx).replace(/\n/g,'<br>'):'<em>（RCUV 无此节）</em>';
      const cTxt=cv?esc(cv.tx).replace(/\n/g,'<br>'):'<em>（CUV 无此节）</em>';
      o+='<div class="vp-dual"><div class="vpv"><sup>'+v+'</sup><span class="vp-tag">RCUV</span>'+rTxt+'</div><div class="vpv vp-cuv"><span class="vp-tag">CUV</span>'+cTxt+'</div></div>';
    }else if(src==='cuv'){
      const x=cv||rv;if(!x)continue;
      if(x.merged&&v>1&&x.k<v)continue;
      n++;
      o+='<span class="vpv"><sup>'+(x.merged?x.k+'–'+v:v)+'</sup>'+esc(x.tx).replace(/\n/g,'<br>')+'</span>';
    }else{
      if(rv){
        if(rv.merged&&v>1&&rv.k<v)continue;
        n++;
        o+='<span class="vpv"><sup>'+(rv.merged?rv.k+'–'+v:v)+'</sup>'+esc(rv.tx).replace(/\n/g,'<br>')+'</span>';
      }else if(cv){
        n++;
        o+='<span class="vpv vp-fb"><sup>'+v+'</sup><span class="vp-tag">CUV补</span>'+esc(cv.tx).replace(/\n/g,'<br>')+'</span>';
      }
    }
  }
  return n?o:'<p class="vpx">⚠️ 第 '+chNum+' '+u+'经文暂未载入。</p>';
}

function renderBody(r,dR,dC){
  if(!dR&&!dC)return'<p class="vpx">⚠️ 经文数据暂时无法载入，请切换圣经来源或点下方链接在线阅读。</p>';
  if(!r.v1){
    const u=r.b==='PSA'?'篇':'章';
    let head='';
    if(r.c2>r.c1){
      head='<div class="vp-tabs" role="tablist" aria-label="切换章节">';
      for(let c=r.c1;c<=r.c2;c++){
        const on=c===activeCh;
        head+='<button type="button" class="vp-tab'+(on?' on':'')+'" role="tab" aria-selected="'+on+'" data-ch="'+c+'">第'+c+u+'</button>';
      }
      head+='</div>';
    }
    return head+'<div class="vp-chbody">'+renderChapter(r,activeCh,dR,dC)+'</div>';
  }
  let o='',n=0,tot=0;
  for(let c=r.c1;c<=r.c2;c++){
    const a=c===r.c1?r.v1:1;
    const mR=(dR&&dR.m&&dR.m[c])||0, mC=(dC&&dC.m&&dC.m[c])||0;
    const b=c===r.c2?r.v2:(Math.max(mR,mC)||176);
    for(let v=a;v<=b;v++){
      tot++;
      const rv=getVerse(dR,c,v), cv=getVerse(dC,c,v);
      const pref=r.c2!==r.c1?c+':':'';
      if(src==='both'){
        if(!rv&&!cv)continue;
        n++;
        const rTxt=rv?esc(rv.tx).replace(/\n/g,'<br>'):'<em>（RCUV 无此节编号，属版本分节差异）</em>';
        const cTxt=cv?esc(cv.tx).replace(/\n/g,'<br>'):'<em>（CUV 无此节）</em>';
        o+='<div class="vp-dual"><div class="vpv"><sup>'+pref+v+'</sup><span class="vp-tag">RCUV</span>'+rTxt+'</div><div class="vpv vp-cuv"><span class="vp-tag">CUV</span>'+cTxt+'</div></div>';
      }else if(src==='cuv'){
        const x=cv||rv;if(!x)continue;
        if(x.merged&&v>a&&x.k>=a)continue;
        n++;
        o+='<span class="vpv"><sup>'+pref+(x.merged?x.k+'–'+v:v)+'</sup>'+esc(x.tx).replace(/\n/g,'<br>')+'</span>';
      }else{
        if(rv){
          if(rv.merged&&v>a&&rv.k>=a)continue;
          n++;
          o+='<span class="vpv"><sup>'+pref+(rv.merged?rv.k+'–'+v:v)+'</sup>'+esc(rv.tx).replace(/\n/g,'<br>')+'</span>';
        }else if(cv){
          n++;
          o+='<span class="vpv vp-fb"><sup>'+pref+v+'</sup><span class="vp-tag">CUV补</span>'+esc(cv.tx).replace(/\n/g,'<br>')+'</span><p class="vpx" style="margin-top:4px">注：和合本修订版此处无此节编号（版本分节或抄本异文），已自动以和合本 CUV 补齐。</p>';
        }
      }
    }
  }
  if(!n)return'<p class="vpx">此节编号在当前译本中未收录，请点右上角切换译本或点下方链接读全章。</p>';
  return o;
}

function syncSrcUI(){
  document.documentElement.dataset.bible=src;
  if(pop){const b=pop.querySelector('.vpb');if(b)b.textContent=SRC_LAB[src]||'RCUV 2010';}
  document.querySelectorAll('.bbseg button[data-bible]').forEach(btn=>{
    const on=btn.dataset.bible===src;
    btn.classList.toggle('on',on);
    btn.setAttribute('aria-checked',String(on));
  });
}

function setSource(s){
  if(!SRCS.includes(s))s='rcuv';
  src=s;LS.s('wb-bible',s);syncSrcUI();
  if(cur&&curRef&&pop&&!pop.hidden)refresh();
}

function ensure(){
  if(pop)return pop;
  pop=document.createElement('div');pop.id='vpop';pop.className='vpop';pop.setAttribute('role','dialog');pop.hidden=true;
  pop.innerHTML='<div class="vpa" aria-hidden="true"></div><header><b class="vpt"></b><button type="button" class="vpb" title="点击切换圣经译本来源（RCUV / CUV / 双译本）"></button><button type="button" class="vpc" aria-label="关闭经文">✕</button></header><div class="vpbd" tabindex="-1"></div><footer><span class="vp-hint">🎨 可在主题面板切换译本</span><a class="vpl" target="_blank" rel="noopener">📖 读全章 ↗</a></footer>';
  document.body.appendChild(pop);
  pop.querySelector('.vpc').addEventListener('click',()=>close(true));
  pop.querySelector('.vpb').addEventListener('click',e=>{e.stopPropagation();setSource(SRCS[(SRCS.indexOf(src)+1)%SRCS.length])});
  pop.querySelector('.vpbd').addEventListener('click',e=>{
    const tb=e.target.closest&&e.target.closest('.vp-tab[data-ch]');
    if(!tb||!curRef)return;
    e.stopPropagation();
    activeCh=+tb.dataset.ch;
    refresh(true);
  });
  syncSrcUI();
  return pop;
}

function place(){
  if(!cur||!pop||pop.hidden)return;
  const rs=cur.getClientRects();const vw=document.documentElement.clientWidth,vh=innerHeight;
  let r=rs[0]||cur.getBoundingClientRect();
  if(cur._px!=null){for(const x of rs){if(cur._px>=x.left-2&&cur._px<=x.right+2&&cur._py>=x.top-2&&cur._py<=x.bottom+2){r=x;break}}}
  if(r.bottom<0||r.top>vh){close();return}
  const top=parseFloat(getComputedStyle(document.documentElement).getPropertyValue('--topv'))||0;
  const sheet=vw<560;pop.classList.toggle('sheet',sheet);
  if(sheet){
    pop.style.left='';pop.style.maxHeight='';
    const h=pop.offsetHeight,u=cur.getBoundingClientRect();
    const dockTop=u.bottom>vh-h-14&&u.top>top+h+20;
    pop.classList.toggle('stop',dockTop);
    pop.style.top=dockTop?(top+6)+'px':'';
    if(!dockTop&&u.bottom>vh-h-14){pop.style.maxHeight=Math.max(170,vh-u.bottom-18)+'px'}
    return;
  }
  const w=pop.offsetWidth;let x=Math.min(Math.max(8,r.left+r.width/2-w/2),vw-w-8);
  const u=cur.getBoundingClientRect();const below=vh-u.bottom-12,above=u.top-12-top;
  pop.style.maxHeight=Math.max(180,Math.min(460,Math.max(below,above)))+'px';
  const h=pop.offsetHeight;
  let up=below<h&&above>below;let y=up?u.top-h-10:u.bottom+10;
  pop.classList.toggle('up',up);pop.style.left=x+'px';pop.style.top=Math.max(top+4,Math.min(y,vh-h-6))+'px';
  pop.querySelector('.vpa').style.left=Math.min(w-18,Math.max(10,r.left+r.width/2-x-7))+'px';
}

async function refresh(keepScroll){
  const el=cur, r=curRef;
  if(!el||!r||!pop)return;
  const bd=pop.querySelector('.vpbd');
  pop.querySelector('.vpl').href=url(r,activeCh||r.c1);
  let dR=null, dC=null;
  if(src==='both'){
    [dR,dC]=await Promise.all([loadLocal('rcuv',r.b),loadLocal('cuv',r.b)]);
  }else if(src==='cuv'){
    dC=await loadLocal('cuv',r.b);
    if(!dC||!dC.v||!dC.v[activeCh||r.c1])dR=await loadLocal('rcuv',r.b);
  }else{
    dR=await loadLocal('rcuv',r.b);
    // Preload CUV if RCUV missing book/chapter or any cited verse (e.g. textual variants)
    const needFb=!dR||!dR.v||!dR.v[activeCh||r.c1]||(r.v1>0&&!getVerse(dR,r.c1,r.v1));
    if(needFb)dC=await loadLocal('cuv',r.b);
  }
  if(!dR&&!dC)dR=await loadFhl(r.b,activeCh||r.c1);
  if(cur!==el)return;
  bd.innerHTML=renderBody(r,dR,dC);
  if(!keepScroll)bd.scrollTop=0;
  place();
}

async function open(el){
  const r=parse(el.dataset.r||'');if(!r)return;
  const p=ensure();
  if(cur)cur.classList.remove('on'),cur.setAttribute('aria-expanded','false');
  cur=el;curRef=r;activeCh=r.c1;
  el.classList.add('on');el.setAttribute('aria-expanded','true');el.setAttribute('aria-controls','vpop');
  p.setAttribute('aria-label',title(r));
  p.querySelector('.vpt').textContent=title(r);
  p.querySelector('.vpb').textContent=SRC_LAB[src]||'RCUV 2010';
  p.querySelector('.vpl').href=url(r,activeCh);
  const bd=p.querySelector('.vpbd');bd.innerHTML='<p class="vpx vpld">载入经文…</p>';
  p.classList.remove('in');p.hidden=false;place();void p.offsetWidth;p.classList.add('in');
  await refresh(false);
}

function close(focus){
  if(!pop||pop.hidden)return;
  pop.classList.remove('in');pop.hidden=true;
  if(cur){cur.classList.remove('on');cur.setAttribute('aria-expanded','false');if(focus)cur.focus({preventScroll:true})}
  cur=null;curRef=null;
}

function act(el,e){e.preventDefault();e.stopPropagation();if(el===cur){close();return}el._px=e.clientX!=null&&e.detail?e.clientX:null;el._py=e.clientY;open(el)}
document.addEventListener('click',e=>{const el=e.target.closest&&e.target.closest('.bvr[data-r]');if(el){act(el,e);return}if(pop&&!pop.hidden&&!pop.contains(e.target)&&!(e.target.closest&&e.target.closest('#tpanel,#tpBtn,#navTab')))close()},true);
document.addEventListener('keydown',e=>{if(e.key==='Escape'&&cur){close(true);return}const el=e.target.closest&&e.target.closest('.bvr[data-r]');if(el&&(e.key==='Enter'||e.key===' ')){act(el,e)}});
addEventListener('scroll',()=>{if(!cur||raf)return;raf=requestAnimationFrame(()=>{raf=0;place()})},{passive:true});
addEventListener('resize',()=>{if(cur)place()},{passive:true});

const ric=window.requestIdleCallback||(f=>setTimeout(f,60));let armQ=false;
function arm(){armQ=false;const l=document.querySelectorAll('.bvr:not([tabindex])');for(let i=0;i<l.length;i++){l[i].tabIndex=0;l[i].setAttribute('role','button')}}
function qarm(){if(!armQ){armQ=true;ric(arm,{timeout:600})}}
qarm();try{new MutationObserver(ms=>{for(const m of ms){if(m.addedNodes.length){qarm();break}}}).observe(document.getElementById('main')||document.body,{childList:true,subtree:true})}catch(e){}
syncSrcUI();
window.__verse={open:el=>open(el),close:()=>close(),setSource,getSource:()=>src,get cur(){return cur}};
})();
