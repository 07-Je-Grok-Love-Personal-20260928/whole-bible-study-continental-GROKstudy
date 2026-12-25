"""Pre-render Mermaid diagrams to inline SVG (dark + light) so no Mermaid runtime is needed in the browser."""
import re,json,hashlib,html,os,colorsys
from playwright.sync_api import sync_playwright
HERE=os.path.dirname(os.path.abspath(__file__)); SITE=os.path.dirname(HERE)
CACHE=os.path.join(HERE,'data','mercache.json')
FONT='"Noto Sans CJK SC","PingFang SC","Hiragino Sans GB","Microsoft YaHei",sans-serif'
DARK={'primaryColor':'#26306a','primaryTextColor':'#f4f6ff','lineColor':'#ffcb5c','secondaryColor':'#3a2350','tertiaryColor':'#13324a','nodeTextColor':'#f4f6ff'}
LIGHT={'primaryColor':'#f3effb','primaryTextColor':'#1a1d2e','primaryBorderColor':'#7b62c4','lineColor':'#4d5575','secondaryColor':'#eaf4fb','tertiaryColor':'#fdf4e3','nodeTextColor':'#1a1d2e','edgeLabelBackground':'#ffffff','cScale0':'#ebe4fb','cScale1':'#e2f2fc','cScale2':'#fef1da','cScale3':'#e1f7ee','cScale4':'#fde8ef','cScale5':'#eef3e2','cScale6':'#f8eafb','cScale7':'#e8eefb','cScaleLabel0':'#1a1d2e','cScaleLabel1':'#1a1d2e','cScaleLabel2':'#1a1d2e','cScaleLabel3':'#1a1d2e','cScaleLabel4':'#1a1d2e','cScaleLabel5':'#1a1d2e','cScaleLabel6':'#1a1d2e','cScaleLabel7':'#1a1d2e'}
PRE=re.compile(r'<pre class="mermaid">(.*?)</pre>',re.S)
STYLE_LINE=re.compile(r'^(\s*(?:style|classDef)\s+\S+\s+)(.+)$',re.M)
HEX_RE=re.compile(r'^#([0-9a-fA-F]{3}|[0-9a-fA-F]{6})$')

def _hex_to_rgb(c):
    m=HEX_RE.match(c.strip())
    if not m: return None
    s=m.group(1)
    if len(s)==3: s=''.join(ch*2 for ch in s)
    return int(s[0:2],16)/255.0, int(s[2:4],16)/255.0, int(s[4:6],16)/255.0

def _rgb_to_hex(r,g,b):
    return '#%02x%02x%02x'%(max(0,min(255,round(r*255))),max(0,min(255,round(g*255))),max(0,min(255,round(b*255))))

def _lum(rgb):
    def lin(c): return c/12.92 if c<=0.03928 else ((c+0.055)/1.055)**2.4
    r,g,b=rgb
    return 0.2126*lin(r)+0.7152*lin(g)+0.0722*lin(b)

def _remap_style_props(props_str, mode):
    parts=[p.strip() for p in props_str.split(',') if p.strip()]
    kv=[]
    idx={}
    for p in parts:
        if ':' in p:
            k,v=p.split(':',1)
            k=k.strip(); v=v.strip()
            idx[k.lower()]=len(kv)
            kv.append([k,v])
        else:
            kv.append([p,''])
    fill_rgb=_hex_to_rgb(kv[idx['fill']][1]) if 'fill' in idx else None
    stroke_rgb=_hex_to_rgb(kv[idx['stroke']][1]) if 'stroke' in idx else None
    color_rgb=_hex_to_rgb(kv[idx['color']][1]) if 'color' in idx else None
    if mode=='light':
        if fill_rgb is not None and _lum(fill_rgb) < 0.42:
            h,l,s=colorsys.rgb_to_hls(*fill_rgb)
            # Soft harmonious pastel tint preserving hue, WCAG AAA contrast (>11:1) with #1a1d2e ink
            nr,ng,nb=colorsys.hls_to_rgb(h, 0.915, min(max(s,0.45),0.72))
            kv[idx['fill']][1]=_rgb_to_hex(nr,ng,nb)
            if stroke_rgb is not None and _lum(stroke_rgb) > 0.45:
                sh,sl,ss=colorsys.rgb_to_hls(*stroke_rgb)
                sr,sg,sb=colorsys.hls_to_rgb(sh, 0.38, min(max(ss,0.55),0.85))
                kv[idx['stroke']][1]=_rgb_to_hex(sr,sg,sb)
            if 'color' in idx: kv[idx['color']][1]='#1a1d2e'
            else: kv.append(['color','#1a1d2e'])
        elif color_rgb is not None and _lum(color_rgb) > 0.50:
            kv[idx['color']][1]='#1a1d2e'
        elif 'color' not in idx and fill_rgb is not None:
            kv.append(['color','#1a1d2e'])
    else:
        if fill_rgb is not None and _lum(fill_rgb) < 0.42:
            if 'color' in idx:
                if color_rgb is None or _lum(color_rgb) < 0.55:
                    kv[idx['color']][1]='#f4f6ff'
            else:
                kv.append(['color','#f4f6ff'])
    return ','.join(f'{k}:{v}' if v else k for k,v in kv)

def _prep_src(src, mode):
    return STYLE_LINE.sub(lambda m: m.group(1)+_remap_style_props(m.group(2), mode), src)

def run(files):
    cache=json.load(open(CACHE)) if os.path.exists(CACHE) else {}
    srcs={}
    for f in files:
        for m in PRE.finditer(open(os.path.join(SITE,f)).read()):
            raw=m.group(1)
            h=hashlib.sha1(('v15b:'+raw).encode()).hexdigest()[:12]
            srcs[h]=html.unescape(raw)
    todo=[h for h in srcs if h not in cache]
    if todo:
        with sync_playwright() as p:
            b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
            pg=b.new_page(viewport={'width':1200,'height':900})
            pg.set_content('<html><body style="width:1100px"><div id="x"></div></body></html>')
            pg.add_script_tag(path=os.path.join(SITE,'assets/vendor/mermaid.min.js'))
            for h in todo:
                out={}
                for th in ('dark','light'):
                    cfg={'startOnLoad':False,'securityLevel':'loose','theme':'dark' if th=='dark' else 'default','fontFamily':FONT,'flowchart':{'htmlLabels':True,'curve':'basis','useMaxWidth':True},'mindmap':{'useMaxWidth':True}}
                    cfg['themeVariables']=DARK if th=='dark' else LIGHT
                    src_th=_prep_src(srcs[h], th)
                    out[th]=pg.evaluate("async ([c,s,id])=>{mermaid.initialize(c);const r=await mermaid.render(id,s);return r.svg}",[cfg,src_th,f'm{h}{th[0]}'])
                cache[h]=out; print('rendered',h)
            b.close()
        json.dump(cache,open(CACHE,'w'))
    n=0
    for f in files:
        fp=os.path.join(SITE,f); s=open(fp).read()
        def rep(m):
            nonlocal n; h=hashlib.sha1(('v15b:'+m.group(1)).encode()).hexdigest()[:12]; n+=1
            vb=re.search(r'viewBox="([-0-9. ]+)"',cache[h]["dark"]); w,hh=(float(x) for x in vb.group(1).split()[2:4]) if vb else (0,1)
            wide=f' mwide" style="--mw:{round(w*.78)}px' if w>1000 and w/hh>6 else ''   # v10: long LR chains keep a readable size and scroll sideways
            return f'<div class="mersvg md{wide}">{cache[h]["dark"]}</div><div class="mersvg ml{wide}">{cache[h]["light"]}</div>'
        s=PRE.sub(rep,s); open(fp,'w').write(s)
    print('mermaid prerendered:',n)
