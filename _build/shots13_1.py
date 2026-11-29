import sys,os,re as _re
from playwright.sync_api import sync_playwright
HERE='/workspace/wb/site/_build'; SITE='/workspace/wb/site'
exec(_re.search(r"^EDGI=.*?^ 'c768'.*?\n",open(HERE+'/check_layout.py').read(),_re.S|_re.M).group(0))
pg,mid,prof=sys.argv[1],sys.argv[2],sys.argv[3]; tabs=sys.argv[4].split(',') if len(sys.argv)>4 else ['fit']
eng,w,h,ua,dpr,mob=PROF[prof]
with sync_playwright() as p:
    b=p.webkit.launch() if eng=='webkit' else p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    kw=dict(viewport={'width':w,'height':h},device_scale_factor=2 if mob else 1,has_touch=mob)
    if ua: kw['user_agent']=ua
    if mob: kw['is_mobile']=True
    th=os.environ.get('TH')
    ctx=b.new_context(**kw)
    if th: ctx.add_init_script(f"localStorage.setItem('wb-theme','{th}')")
    page=ctx.new_page(); page.goto('file://'+SITE+'/'+pg); page.wait_for_timeout(800)
    page.evaluate("(id)=>{const h=document.getElementById('mm-'+id);for(let d=h.closest('details');d;d=d.parentElement.closest('details'))d.open=true;scrollTo({top:scrollY+h.getBoundingClientRect().top-4,behavior:'instant'})}",mid)
    page.wait_for_timeout(1800)
    print(page.evaluate("(id)=>{const m=document.querySelector('.mm[data-mm=\"'+id+'\"]');const t=m.querySelector('.mt');const r=t.getBoundingClientRect();return [m.className,getComputedStyle(t).opacity,getComputedStyle(t).transform,t.getAnimations().length,r.top,r.height]}",mid))
    OUT='/workspace/wb/shots/v13_1'
    for t in tabs:
        page.evaluate("([id,t])=>document.querySelector('.mm[data-mm=\"'+id+'\"] .mm-tab[data-p=\"'+t+'\"]').click()",[mid,t]); page.wait_for_timeout(900)
        f=f'{OUT}/{pg[:-5]}_{mid}_{prof}_{t}.png'; page.screenshot(path=f); print(f)
    b.close()
