# v13.1 memory-map checker: every map × every mode pill; overlap/overflow/clipping/truncation + one-screen fit of 一屏图块.
# usage: PROFILES=wk390,a360,c1440 python3 check_mm.py [pages|all]
import sys,os,json,time,re as _re
from playwright.sync_api import sync_playwright
HERE=os.path.dirname(os.path.abspath(__file__)); SITE=os.path.dirname(HERE)
exec(_re.search(r"^EDGI=.*?^ 'c768'.*?\n",open(os.path.join(HERE,'check_layout.py')).read(),_re.S|_re.M).group(0))
pages=[f for f in sorted(os.listdir(SITE)) if f.endswith('.html') and 'class="mm"' in open(os.path.join(SITE,f)).read()] if len(sys.argv)<2 or sys.argv[1]=='all' else sys.argv[1].split(',')
CHK=r"""async (id)=>{const m=document.querySelector('.mm[data-mm="'+id+'"]');const out=[];await Promise.all(m.getAnimations({subtree:true}).filter(a=>{const t=a.effect&&a.effect.getComputedTiming();return t&&isFinite(t.endTime)}).map(a=>a.finished.catch(()=>0)));await new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)));const vw=document.documentElement.clientWidth;
 const pn=m.querySelector(':scope>.mm-pane:not([hidden])');const mr=m.getBoundingClientRect();
 if(mr.right>vw+1||mr.left<-1)out.push(['map-offscreen',id+' '+Math.round(mr.left)+'..'+Math.round(mr.right)]);
 if(document.documentElement.scrollWidth>vw+1)out.push(['page-hscroll',document.documentElement.scrollWidth+'>'+vw]);
 const T=[...pn.querySelectorAll('.mt,.mk,.mm-band,.mm-st,h5')];const R=new Map(T.map(t=>[t,t.getBoundingClientRect()]));
 for(const t of T){const r=R.get(t);if(r.right>mr.right+1||r.left<mr.left-1)out.push(['tile-escape',id+' «'+t.textContent.trim().slice(0,12)+'» '+Math.round(r.left)+'..'+Math.round(r.right)+' map '+Math.round(mr.left)+'..'+Math.round(mr.right)]);
  if(t.scrollWidth>t.clientWidth+1&&!t.matches('h5'))out.push(['tile-overflow-x',id+' «'+t.textContent.trim().slice(0,12)+'» '+t.scrollWidth+'>'+t.clientWidth]);
  if(t.scrollHeight>t.clientHeight+1&&t.matches('.mt,.mk'))out.push(['tile-overflow-y',id+' «'+t.textContent.trim().slice(0,12)+'»']);
  for(const c of t.querySelectorAll(':scope>span,:scope>b,:scope>i,:scope>small,:scope>em')){const q=c.getBoundingClientRect();if(!q.width)continue;
   if(q.right>r.right+1||q.left<r.left-1||q.bottom>r.bottom+1||q.top<r.top-1)out.push(['clip',id+' «'+c.textContent.trim().slice(0,12)+'»']);
   const fs=parseFloat(getComputedStyle(c).fontSize);const t2=c.textContent.trim();if([...t2].length>4&&q.width<fs*2.2&&q.height>fs*3.2)out.push(['narrow-stack',id+' «'+t2.slice(0,10)+'» w'+Math.round(q.width)]);
   const cs=getComputedStyle(c);if(cs.textOverflow==='ellipsis'||/clamp/.test(cs.webkitLineClamp||''))out.push(['truncation',id])}}
 const tiles=T.filter(t=>t.matches('.mt,.mk'));
 for(let i=0;i<tiles.length;i++){const a=R.get(tiles[i]);for(let j=i+1;j<tiles.length;j++){const b=R.get(tiles[j]);const w=Math.min(a.right,b.right)-Math.max(a.left,b.left),h=Math.min(a.bottom,b.bottom)-Math.max(a.top,b.top);if(w>1&&h>1){out.push(['tile-overlap',id+' «'+tiles[i].textContent.trim().slice(0,8)+'»×«'+tiles[j].textContent.trim().slice(0,8)+'»']);break}}}
 const vis=tiles.filter(t=>+getComputedStyle(t).opacity<0.99).length;if(vis)out.push(['tile-transparent',id+' '+vis]);
 return out}"""
FIT=r"""(id)=>{const m=document.querySelector('.mm[data-mm="'+id+'"]');const h=document.getElementById('mm-'+id);const a=h.getBoundingClientRect(),b=m.getBoundingClientRect();return [Math.round(b.bottom-a.top),Math.round(b.height),innerHeight,m.querySelectorAll(':scope>.mm-pane[data-p=fit] .mt').length]}"""
tot={};fits=[]
def rep(prof,pg,where,L):
    for k,v in L:
        tot[k]=tot.get(k,0)+1
        if tot[k]<=12: print('BAD',prof,pg,where,k,v,flush=True)
with sync_playwright() as p:
    B={}
    for prof in os.environ.get('PROFILES','wk390').split(','):
        eng,w,h,ua,dpr,mob=PROF[prof]
        kw=dict(viewport={'width':w,'height':h},device_scale_factor=dpr,has_touch=mob)
        if ua: kw['user_agent']=ua
        if mob: kw['is_mobile']=True
        def newctx():
            if eng in B:
                try: B[eng].close()
                except Exception: pass
            B[eng]=p.webkit.launch() if eng=='webkit' else p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
            return B[eng].new_context(**kw)
        ctx=newctx(); n=0; t0=time.time()
        for pg in pages:
          for att in range(3):
           try:
            page=ctx.new_page();errs=[];page.on('pageerror',lambda e,errs=errs:errs.append(str(e)))
            page.goto('file://'+SITE+'/'+pg);page.wait_for_timeout(700)
            ids=page.evaluate("()=>[...document.querySelectorAll('.mm')].map(m=>m.dataset.mm)")
            for mid in ids:
                page.evaluate("(id)=>{const h=document.getElementById('mm-'+id);for(let d=h.closest('details');d;d=d.parentElement.closest('details'))d.open=true;scrollTo({top:scrollY+h.getBoundingClientRect().top-4,behavior:'instant'})}",mid)
                page.wait_for_timeout(1700)
                f=page.evaluate(FIT,mid); fits.append((prof,pg,mid,f))
                for rnd in range(2):
                    for tab in ['fit','full','parts','story','kw']:
                        page.evaluate("([id,t])=>{const b=document.querySelector('.mm[data-mm=\"'+id+'\"] .mm-tab[data-p=\"'+t+'\"]');b.click()}",[mid,tab]);page.wait_for_timeout(520)
                        rep(prof,pg,f'{mid}:{tab}',page.evaluate(CHK,mid)); n+=1
                page.evaluate("(id)=>document.querySelector('.mm[data-mm=\"'+id+'\"] .mm-tab[data-p=fit]').click()",mid)
            if errs: rep(prof,pg,'js',[('pageerror',e[:200]) for e in errs])
            page.close(); break
           except Exception as ex:
            print('RETRY',prof,pg,str(ex)[:120],flush=True); fits[:]=[f for f in fits if not (f[0]==prof and f[1]==pg)]; ctx=newctx()
        print(f'DONE {prof} {len(pages)}p {n} mode-checks {time.time()-t0:.0f}s',flush=True); ctx.close()
    for b in B.values(): b.close()
print('FIT (h3→map bottom px, map px, viewport, tiles):')
for prof,pg,mid,f in fits: print(f'  {prof} {pg} {mid}: {f[0]} / {f[2]} {"✓" if f[0]<=f[2] else "✗"} ({f[3]} tiles)')
print('TOTAL',json.dumps(tot))
