# v13.1 图标记忆地图 (icon memory maps): one compact tile grid per module, 5 switchable modes.
# Modes: fit (一屏图块) · full (完整标题) · parts (结构分组) · story (脉络, threaded) · kw (关键词谱)
# Non-default panes ship as <template> and are instantiated on first use (DOM stays small).
import html,re,json,os
E=html.escape
HERE=os.path.dirname(os.path.abspath(__file__))
REG={}   # fn -> [(where, id, builder)]
STAT=[]  # (fn, id, title, n)
def reg(fn,where,mid,title):
    def deco(f): REG.setdefault(fn,[]).append((where,mid,title,f)); return f
    return deco
def _vr(r):
    """'ACT.2.1-2.4' -> register for vdata"""
    import vref
    m=re.match(r'^([0-9A-Z]{3})\.(\d+)\.(\d+)(?:-(\d+)\.(\d+))?$',r)
    if not m: raise ValueError(r)
    b,c1,v1,c2,v2=m.group(1),int(m.group(2)),int(m.group(3)),m.group(4),m.group(5)
    c2=int(c2) if c2 else c1; v2=int(v2) if v2 else v1
    vref.REFS.add((b,c1,v1,c2,v2))
def _tile(it,legend,cls='mt',lab='s',i=0):
    c=legend[it['g']][1]
    n=it.get('n','')
    inner=f'<i aria-hidden="true">{it["e"]}</i>'+(f'<b>{E(str(n))}</b>' if n!='' else '')+f'<span>{E(it[lab])}</span>'
    tip=E((it['f'] if str(n) in it['f'] else f'{n} {it["f"]}'.strip())+(f' · {it["k"]}' if it.get('k') and it['k'] not in it['f'] else ''))
    st=f'--c:{c};--d:{min(i,48)*13}ms'
    if it.get('r'):
        _vr(it['r'])
        return f'<button type="button" class="{cls} bvr" data-r="{it["r"]}" data-k="{it["key"]}" style="{st}" title="{tip} · 点看经文">{inner}</button>'
    return f'<a class="{cls}" href="{it["h"]}" data-k="{it["key"]}" style="{st}" title="{tip}">{inner}</a>'
def _grid(items,legend,cls='mm-g',lab='s'):
    return f'<div class="{cls}">'+''.join(_tile(it,legend,lab=lab,i=k) for k,it in enumerate(items))+'</div>'
def build(mid,title,legend,items,modes=None,story=None,note='',cols=None,ico='🧩',fn=''):
    """legend: [(name,color,sub)] ; items: dict(e,n,s,f,g,k,h|r) ; story: [(label,sub,color,[item idx])]"""
    for k,it in enumerate(items): it.setdefault('key',f'{mid}{k}'); it.setdefault('k',it['s']); it.setdefault('f',it['s'])
    n=len(items)
    if cols is None: cols=4 if n<=12 else 5 if n<=25 else 6 if n<=54 else 7
    coln=9 if n>=70 else 8 if n>=55 else 7 if n>=40 else cols
    modes=modes or ['一屏图块','完整标题','结构分组','救赎脉络','关键词谱']
    used=sorted({it['g'] for it in items})
    leg='<span class="mm-k">'+''.join(f'<span style="--c:{legend[g][1]}"><i></i>{E(legend[g][0])}</span>' for g in used)+'</span>'
    tabs='<div class="mm-tabs" role="tablist" aria-label="记忆地图模式">'+''.join(f'<button type="button" class="mm-tab{" on" if k==0 else ""}" role="tab" aria-selected="{"true" if k==0 else "false"}" data-p="{p}">{E(m)}</button>' for k,(p,m) in enumerate(zip(['fit','full','parts','story','kw'],modes)))+'</div>'
    fit=f'<div class="mm-pane" data-p="fit" role="tabpanel">{_grid(items,legend)}</div>'
    full=_grid(items,legend,'mm-g mm-full',lab='f')
    parts='<div class="mm-bands">'+''.join(f'<div class="mm-band" style="--c:{legend[g][1]}"><h5>{E(legend[g][0])}<small>{E(legend[g][2])}</small></h5>{_grid([it for it in items if it["g"]==g],legend)}</div>' for g in used)+'</div>'
    st=story or [(legend[g][0],legend[g][2],legend[g][1],[k for k,it in enumerate(items) if it['g']==g]) for g in used]
    seen=set(k for *_,ks in st for k in ks); assert seen==set(range(n)),(mid,set(range(n))-seen)
    storyh='<ol class="mm-thread">'+''.join(f'<li class="mm-st" style="--c:{c};--d:{j*90}ms"><h5><em>{j+1}</em>{E(lb)}<small>{E(sb)}</small></h5>{_grid([items[k] for k in ks],legend)}</li>' for j,(lb,sb,c,ks) in enumerate(st))+'</ol>'
    mx=max(len(it['k']) for it in items)
    kw='<div class="mm-kws">'+''.join(f'<a class="mk w{it.get("w",1)}" href="{it["h"]}" data-k="{it["key"]}" style="--c:{legend[it["g"]][1]}" title="{E(it["f"])}"><b>{E(str(it.get("n","")))}</b>{E(it["k"])}</a>' if not it.get('r') else f'<button type="button" class="mk bvr w{it.get("w",1)}" data-r="{it["r"]}" data-k="{it["key"]}" style="--c:{legend[it["g"]][1]}" title="{E(it["f"])}"><b>{E(str(it.get("n","")))}</b>{E(it["k"])}</button>' for it in items)+'</div>'
    tpl=''.join(f'<template data-p="{p}">{h}</template>' for p,h in [('full',full),('parts',parts),('story',storyh),('kw',kw)])
    hint=f'<p class="mm-n">👆 {note} · 切换上方 5 种模式</p>' if note.startswith('点图块') else f'<p class="mm-n">👆 点图块{"看经文" if items[0].get("r") else "跳到该处"} · 切换上方 5 种模式{(" · "+note) if note else ""}</p>'
    STAT.append((fn,mid,title,n))
    h3=f'<h3 class="h mmh" id="mm-{mid}" data-toc="{ico} 记忆地图 · {E(title)}"><span class="mmi" aria-hidden="true">{ico}</span>图标记忆地图 · {E(title)}<small class="mmc">{n} 项</small></h3>'
    return h3+f'<div class="mm" data-mm="{mid}" style="--cols:{cols};--cols2:{max(3,cols-1)};--coln:{coln}">{leg}{tabs}{fit}{tpl}{hint}</div>'
def route(fn, headings):
    """Compact reading map for pages without a custom topic map."""
    icons=['▤','◇','⌖','⚖','♧','✧','◉','↔']
    groups=[('进入与定位','#739c92','先找到主题和读法'),('对读与回忆','#b98973','用证据和复述检验理解')]
    items=[
        dict(e=icons[i % len(icons)], n=i+1, s=title, f=title, k=title.split('·')[0].strip(),
             g=min(i//max(2,(len(headings)+1)//2),1), h='#'+anchor)
        for i,(anchor,title) in enumerate(headings)
    ]
    return build('reading-route','本页研读路线',groups,items,cols=min(5,len(items)),ico='◇',fn=fn)

def inject(fn,content):
    for where,mid,title,f in REG.get(fn,[]):
        h=f(fn)
        kind,anchor=where
        m=re.search(r'<h([23])\b[^>]*\bid="'+re.escape(anchor)+r'"',content)
        assert m,(fn,anchor)
        if kind=='before': k=m.start()
        else: k=content.index(f'</h{m.group(1)}>',m.end())+5
        content=content[:k]+h+content[k:]
    return content
import mm_data  # noqa: registers the maps
