import sys,os
from playwright.sync_api import sync_playwright
OUT='/workspace/wb/shots/v13/'
EDGI='Mozilla/5.0 (iPhone; CPU iPhone OS 17_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 EdgiOS/129.0.2792.84 Mobile/15E148 Safari/604.1'
B='http://127.0.0.1:8765/'
def goto_el(pg,sel,off=0.12):
    pg.evaluate("([s,o])=>{const e=document.querySelector(s);scrollTo({top:scrollY+e.getBoundingClientRect().top-innerHeight*o,behavior:'instant'})}",[sel,off]);pg.wait_for_timeout(700)
def popover(pg,sel):
    pt=pg.evaluate("s=>{const e=document.querySelector(s);for(let d=e.closest('details');d;d=d.parentElement&&d.parentElement.closest('details'))d.open=true;scrollTo({top:scrollY+e.getBoundingClientRect().top-innerHeight*0.38,behavior:'instant'});return null}",sel);pg.wait_for_timeout(600)
    r=pg.evaluate("s=>{const r=document.querySelector(s).getClientRects()[0];return [r.left+Math.min(6,r.width/2),r.top+r.height/2]}",sel)
    pg.mouse.click(r[0],r[1]);pg.wait_for_timeout(900)
with sync_playwright() as p:
    wk=p.webkit.launch(); ch=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    m=wk.new_context(viewport={'width':390,'height':664},user_agent=EDGI,device_scale_factor=2,has_touch=True)
    d=ch.new_context(viewport={'width':1440,'height':900},device_scale_factor=1)
    for nm,ctx in (('wk390',m),('c1440',d)):
        pg=ctx.new_page()
        pg.goto(B+'creeds.html');pg.wait_for_timeout(900)
        pg.evaluate("document.querySelector('.srcft').open=true");goto_el(pg,'#srcnote',0.08);pg.screenshot(path=f'{OUT}sources_bottom_creeds_{nm}.png')
        pg.goto(B+'liu-ot02.html');pg.wait_for_timeout(900);pg.screenshot(path=f'{OUT}liu_chapter_top_{nm}.png')
        pg.evaluate("document.querySelector('.srcft').open=true");goto_el(pg,'#srcnote',0.1);pg.screenshot(path=f'{OUT}sources_bottom_liu_{nm}.png')
        pg.goto(B+'panorama.html');pg.wait_for_timeout(900);pg.screenshot(path=f'{OUT}panorama_top_{nm}.png')
        pg.goto(B+'liu-nt10.html');pg.wait_for_timeout(900)
        pg.evaluate("()=>{const a=[...document.querySelectorAll('.lbody .bvr')];a[Math.min(3,a.length-1)].id='SV'}");popover(pg,'#SV');pg.screenshot(path=f'{OUT}verse_popover_liu_{nm}.png')
        pg.goto(B+'forms.html');pg.wait_for_timeout(900)
        pg.evaluate("()=>{const a=[...document.querySelectorAll('.refs .bvr')];a[40].id='SV'}");popover(pg,'#SV');pg.screenshot(path=f'{OUT}verse_popover_forms_{nm}.png')
        pg.goto(B+'culture.html');pg.wait_for_timeout(900);goto_el(pg,'#transmit',0.06);pg.wait_for_timeout(900);pg.screenshot(path=f'{OUT}new_transmission_{nm}.png')
        goto_el(pg,'#langmap',0.06);pg.wait_for_timeout(600);pg.screenshot(path=f'{OUT}new_langmap_{nm}.png')
        pg.close()
    wk.close();ch.close()
print('ok')
