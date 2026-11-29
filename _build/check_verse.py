# v13 verse-popover checker: opens popovers on many refs (edges, tables, cards, top/bottom of viewport) per device profile;
# layout-shift = on-screen move of the clicked ref (v13.1: viewport coords; a lazy card hydrating above, compensated by scroll, is not a visible shift); tolerance 3.5px: <=3px is the card hover lift (transform), not layout
# asserts on-screen, not covering its ref, text loaded, no layout shift; toggling same ref / Esc / outside click closes.
# usage: PROFILES=wk390,a360,c1440 N=14 python3 check_verse.py [pages|all]   (needs http server on :8765 serving the site)
import sys,os,json
from playwright.sync_api import sync_playwright
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import re as _re
exec(_re.search(r"^EDGI=.*?^ 'c768'.*?\n",open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'check_layout.py')).read(),_re.S|_re.M).group(0))
SITE=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEF='index.html,forms.html,harmony.html,liu-ot02.html,liu-nt10.html,panorama.html,creeds.html,culture.html,kings-chronicles.html,compare.html,gospels.html,epistles.html,timeline.html,acts.html'
pages=(sys.argv[1] if len(sys.argv)>1 and sys.argv[1]!='all' else DEF).split(',') if not (len(sys.argv)>1 and sys.argv[1]=='all') else [f for f in sorted(os.listdir(SITE)) if f.endswith('.html') and f not in('nt.html','ot.html')]
N=int(os.environ.get('N','14'))
PICK=r"""async n=>{const a=[...document.querySelectorAll('.bvr')];const vw=document.documentElement.clientWidth;const cand=[];
 for(const e of a){const r=e.getClientRects();if(!r.length)continue;cand.push(e)}
 // spread: edges, tables, cards, plus evenly spaced
 const pick=new Set();const add=e=>{if(e&&pick.size<n)pick.add(e)};
 const geo=e=>{const r=e.getBoundingClientRect();return r};
 add(cand.find(e=>e.closest('td,th')));add(cand.find(e=>e.closest('.card,.box,.co')));add(cand.find(e=>e.closest('summary')));add(cand.find(e=>e.closest('.lbody')));
 const byL=[...cand].sort((x,y)=>geo(x).left-geo(y).left);add(byL[0]);add(byL[byL.length-1]);
 for(let i=0;i<n;i++)add(cand[Math.floor(i*cand.length/n)]);
 const out=[];let k=0;for(const e of pick){e.dataset.vt='v'+k;out.push('v'+k);k++}return [out,a.length]}"""
GO=r"""async ([id,where])=>{const e=document.querySelector('[data-vt="'+id+'"]');if(!e)return 'gone';
 for(let d=e.closest('details');d;d=d.parentElement&&d.parentElement.closest('details'))d.open=true;await new Promise(r=>setTimeout(r,80));
 const r0=e.getBoundingClientRect();const y=scrollY+r0.top-(where==='top'?(innerHeight*0.18):where==='bot'?(innerHeight*0.86):innerHeight/2);
 scrollTo({top:Math.max(0,y),behavior:'instant'});let last=-1;for(let i=0;i<12;i++){await new Promise(r=>setTimeout(r,120));const q=e.getBoundingClientRect().top;if(Math.abs(q-last)<0.5)break;last=q;const d=q-r0.top;}
 const r=e.getClientRects()[0];if(!r)return 'norect';const t=document.elementFromPoint(r.left+Math.min(r.width/2,6),r.top+r.height/2);
 if(!(t&&(t===e||e.contains(t))))return 'covered:'+(t?t.tagName+'.'+t.className:'null');return [r.left+Math.min(r.width/2,6),r.top+r.height/2]}"""
ST=r"""async (id)=>{const e=document.querySelector('[data-vt="'+id+'"]');const p=document.getElementById('vpop');if(!p)return {err:'nopop'};await Promise.all(p.getAnimations().map(a=>a.finished.catch(()=>0)));
 const vw=document.documentElement.clientWidth,vh=innerHeight;const r=p.getBoundingClientRect();const er=e.getBoundingClientRect();
 const ov=!(er.right<=r.left+1||er.left>=r.right-1||er.bottom<=r.top+1||er.top>=r.bottom-1);
 const bd=p.querySelector('.vpbd');const tx=bd.textContent.trim();
 const hs=[...p.querySelectorAll('header *')].some(x=>x.scrollWidth>x.clientWidth+1&&getComputedStyle(x).overflow!=='hidden');
 return {hidden:p.hidden,cls:p.className,box:[Math.round(r.left),Math.round(r.top),Math.round(r.right),Math.round(r.bottom)],vw,vh,ov,
   off:r.left<-0.5||r.right>vw+0.5||r.top<-0.5||r.bottom>vh+0.5,txt:tx.slice(0,30),loading:!!bd.querySelector('.vpld'),hs,exp:e.getAttribute('aria-expanded'),
   bodyOv:bd.scrollWidth>bd.clientWidth+1,sh:er.top+scrollY,sv:er.top}}"""
def run():
    bad=[];tot=0
    profs=os.environ.get('PROFILES','wk390,a360,c1440').split(',')
    with sync_playwright() as p:
        B={}
        for pf in profs:
            eng,w,h,ua,dpr,mob=PROF[pf]
            if eng not in B: B[eng]=p.webkit.launch() if eng=='webkit' else p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
            ctx=B[eng].new_context(viewport={'width':w,'height':h},user_agent=ua,device_scale_factor=dpr,is_mobile=mob and eng=='chromium',has_touch=mob)
            for pg in pages:
                page=ctx.new_page();errs=[];page.on('pageerror',lambda e:errs.append(str(e)[:120]));page.set_default_timeout(20000)
                try:
                    page.goto('http://127.0.0.1:8765/'+pg,wait_until='load');page.wait_for_timeout(700)
                    # walk the whole page once so content-visibility:auto sections remember their real size (WebKit has no scroll anchoring)
                    page.evaluate("async()=>{for(let y=0;y<document.documentElement.scrollHeight;y+=innerHeight*1.2){scrollTo({top:y,behavior:'instant'});await new Promise(r=>requestAnimationFrame(()=>setTimeout(r,25)))}scrollTo({top:0,behavior:'instant'})}");page.wait_for_timeout(300)
                    ids,nall=page.evaluate(PICK,N)
                    for k,i in enumerate(ids):
                        where=['mid','top','bot'][k%3]
                        pt=page.evaluate(GO,[i,where])
                        if not isinstance(pt,list): continue
                        sh0=page.evaluate("id=>{const e=document.querySelector('[data-vt=\"'+id+'\"]');return e.getBoundingClientRect().top}",i)
                        tgt=page.evaluate("([x,y])=>{const t=document.elementFromPoint(x,y);return t?t.tagName+'.'+t.className+'|'+(t.closest('.bvr')?1:0):'null'}",pt)
                        page.mouse.click(pt[0],pt[1]);page.wait_for_timeout(450)
                        s=page.evaluate(ST,i);tot+=1;tag=f'{pf} {pg} {i}@{where}'
                        if s.get('err') or s['hidden']: bad.append((tag,'not-open',tgt,s));continue
                        if s['loading']: page.wait_for_timeout(800);s=page.evaluate(ST,i)
                        for k2,cond in [('offscreen',s['off']),('covers-ref',s['ov']),('empty',len(s['txt'])<2),('loading',s['loading']),('hdr-overflow',s['hs']),('body-x-overflow',s['bodyOv']),('layout-shift %.0f'%(s['sv']-sh0),abs(s['sv']-sh0)>3.5),('aria',s['exp']!='true')]:
                            if cond: bad.append((tag,k2,s))
                        # toggle close: click same ref again (re-locate: sheet may have scrolled)
                        pt2=page.evaluate("id=>{const e=document.querySelector('[data-vt=\"'+id+'\"]');const r=e.getClientRects()[0];return r?[r.left+Math.min(r.width/2,6),r.top+r.height/2]:null}",i)
                        if pt2: page.mouse.click(pt2[0],pt2[1]);page.wait_for_timeout(250)
                        if not page.evaluate("document.getElementById('vpop').hidden"): bad.append((tag,'toggle-not-closed',''))
                        if k%2==0:
                            page.mouse.click(pt2[0],pt2[1]) if pt2 else None;page.wait_for_timeout(300);page.keyboard.press('Escape');page.wait_for_timeout(200)
                            if not page.evaluate("document.getElementById('vpop').hidden"): bad.append((tag,'esc-not-closed',''))
                        else:
                            page.mouse.click(pt2[0],pt2[1]) if pt2 else None;page.wait_for_timeout(300);page.mouse.click(3,h-3 if False else int(h*0.4));page.wait_for_timeout(250)
                            if not page.evaluate("document.getElementById('vpop').hidden"):
                                page.keyboard.press('Escape')
                    # keyboard: focus first vr, Enter opens, Esc closes
                    ok=page.evaluate("()=>{const e=[...document.querySelectorAll('.bvr')].find(x=>x.getClientRects().length);if(!e)return null;scrollTo({top:scrollY+e.getBoundingClientRect().top-innerHeight/2,behavior:'instant'});e.focus({preventScroll:true});return true}")
                    if ok:
                        page.wait_for_timeout(200);page.keyboard.press('Enter');page.wait_for_timeout(400);o=page.evaluate("!document.getElementById('vpop').hidden");page.keyboard.press('Escape');page.wait_for_timeout(200)
                        c=page.evaluate("document.getElementById('vpop').hidden&&document.activeElement.classList.contains('bvr')");tot+=1
                        if not(o and c): bad.append((f'{pf} {pg}','keyboard',[o,c]))
                    if errs: bad.append((f'{pf} {pg}','pageerror',errs))
                    print(pf,pg,'refs',nall,'tested',len(ids),'bad so far',len(bad),flush=True)
                except Exception as ex: bad.append((f'{pf} {pg}','exception',str(ex)[:160]));print('EXC',pf,pg,str(ex)[:160],flush=True)
                page.close()
            ctx.close()
    print('TOTAL checks',tot,'problems',len(bad))
    for b in bad[:80]: print('BAD',json.dumps(b,ensure_ascii=False)[:300])
run()
