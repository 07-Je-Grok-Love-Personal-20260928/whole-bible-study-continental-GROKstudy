"""v14 topic pages: hub + 8 group pages covering all 27 topics."""
from lib import *
from topics_data import GROUPS as TGROUPS, TOPICS

def _chip(t):
    return f'<span class="chip">{t}</span>'

def _hero(ic, title, lead, chips):
    return (f'<section class="hero rv"><div class="chips">{"".join(_chip(x) for x in chips)}</div>'
            f'<h1>{ic} <em>{E(title)}</em></h1><p class="lead">{lead}</p></section>')

def _topic_block(tid):
    t=TOPICS[tid]; c=[]
    c.append(h2(tid,t['ic'],t['title']))
    c.append(note('💎 一句话核心',f'<p class="key" style="font-size:17px;font-family:var(--serif)">{E(t["core"])}</p>','gold'))
    c.append(h3(f'{tid}-pts','要点'))
    c.append('<ul class="bul">'+''.join(f'<li>{rich(p,False)}</li>' for p in t['points'])+'</ul>')
    c.append(co('mnc',f'<p class="mn" style="font-size:18px">{E(t["mn"])}</p>','口诀'))
    c.append(h3(f'{tid}-memo','速记清单'))
    c.append('<ul class="bul memo">'+''.join(f'<li><span class="chip g">{E(x)}</span></li>' for x in t['memo'])+'</ul>')
    if t.get('rows'):
        head,rows=t['rows']
        c.append(h3(f'{tid}-tbl','对照表'))
        c.append(table(head,[[rich(str(x),False) for x in r] for r in rows]))
    if t.get('mer'):
        c.append(mer(t['mer'],'可视化：'+t['title']))
    if t.get('conf'):
        c.append(h3(f'{tid}-conf','信条锚点（原文出自 ccifellowship.org）'))
        c.append(confref(t['conf']))
    if t.get('links'):
        c.append(note('🔗 互链', '<p>'+' · '.join(f'<a href="{h}">{E(lab)}</a>' for h,lab in t['links'])+'</p>'))
    return '\n'.join(c)

def hub():
    c=[]
    c.append(_hero('🗂️','圣经专题总览',
        '八组 · <span class="key">27 个贯穿全本的专题</span>：救赎史主线、应许传递、地与国、敬拜同在、对立选择、苦难安慰、记号象征、人物图谱。'
        '每题一句话核心 + 要点 + 口诀 + 速记清单；欧陆改革宗圣约与救赎史收束。',
        ['专题','圣约神学','圣经神学','记忆地图']))
    c.append(legend_box())
    c.append(h2('how','🧭','怎么用这组专题'))
    c.append(co('core','<p>'+rich('先看**总览记忆地图**（五种模式），再进各组细页。'
        '==血脉≠家族==：谱系收窄 vs 家中传承。'
        '二分页收录全部对照。与 <a href="story.html">救赎大故事</a>、<a href="covenant.html">圣约神学</a>交叉阅读。',False)+'</p>','读法'))
    # 8 group cards
    c.append(h2('groups','八','八组入口'))
    cards=[]
    for gid,fn,ic,title,desc,tids in TGROUPS:
        n=len(tids)
        chips=''.join(f'<span class="chip">{TOPICS[t]["ic"]} {E(TOPICS[t]["title"][:6])}</span>' for t in tids[:5])
        if n>5: chips+=f'<span class="chip">+{n-5}</span>'
        cards.append(f'<a class="card tile" href="{fn}"><div class="big">{ic}</div><h4>{E(title)}</h4>'
                     f'<p>{E(desc)} · <b>{n}</b> 题</p><div class="chips" style="margin-top:6px">{chips}</div></a>')
    c.append('<div class="grid g3 rv">'+''.join(cards)+'</div>')
    # full index table
    c.append(h2('index','📋','27 题完整索引'))
    rows=[]
    for i,(gid,fn,ic,title,_,tids) in enumerate(TGROUPS,1):
        for j,tid in enumerate(tids,1):
            t=TOPICS[tid]
            rows.append([f'{i}.{j}',f'{t["ic"]} <a href="{fn}#{tid}">{E(t["title"])}</a>',E(t['core'][:42]+'…'),E(t['mn'])])
    c.append(table(['#','专题','核心（摘）','口诀'],rows))
    c.append(h2('extra','✨','可继续延伸（本版卡片）'))
    c.append('<div class="grid g2">'+''.join(
        f'<div class="card"><h4>{ic} {E(t)}</h4><p>{rich(d,False)}</p></div>'
        for ic,t,d in [
            ('✨','以马内利轨迹','从「神与我们同在」的应许（赛7:14）到约1:14、启21:3——与圣殿专题互链。'),
            ('👑','三职：先知·祭司·君王','海德堡第31问；在人物与王国专题中展开。'),
        ])+'</div>')
    c.append(note('➡️ 开始','<p><a class="btn on" href="topics-redemptive.html">🌊 从救赎史主线开始</a> · '
                  '<a class="btn" href="topics-contrast.html">⚖️ 二分全表</a> · '
                  '<a class="btn" href="story.html">🧭 救赎大故事</a></p>'))
    c.append(prov('专题内容为欧陆改革宗圣经神学整理；信条引文逐字自 <a href="https://ccifellowship.org" target="_blank" rel="noopener">ccifellowship.org</a>；'
                  '并参考 ccreformed.org、reformedbeginner.net、canrc.org、urcna.org、wts.edu、canadianreformedseminary.ca 等公开教学传统。威斯敏斯特标准仅作补充参照。'))
    return page('topics.html','圣经专题总览',''.join(c))

def group_page(gid):
    meta=[g for g in TGROUPS if g[0]==gid][0]
    _gid,fn,ic,title,desc,tids=meta
    c=[]
    chips=['专题',title,'欧陆改革宗','GROKstudy']
    c.append(_hero(ic,title,f'{E(desc)}。本组 <b>{len(tids)}</b> 题，每题含核心·要点·口诀·速记·可视化与信条锚点。',chips))
    c.append(legend_box())
    # mini nav among 8 groups
    c.append('<div class="gsw" role="navigation" aria-label="专题组切换"><b>🗂️ 专题组：</b>'+
             ''.join(f'<a href="{f}" class="{"on" if f==fn else ""}">{i} {E(t)}</a>' for g,f,i,t,_d,_ts in TGROUPS)+'</div>')
    c.append(h2('tocmini','📑',f'{title} · 本组目录'))
    c.append('<div class="steps rv" style="grid-template-columns:repeat(auto-fill,minmax(min(100%,160px),1fr))">'+
             ''.join(f'<a href="#{tid}" style="--c:var(--gold);text-decoration:none;color:inherit">'
                     f'<span class="e">{TOPICS[tid]["ic"]}</span><b>{E(TOPICS[tid]["title"])}</b>'
                     f'<span>{E(TOPICS[tid]["mn"])}</span></a>' for tid in tids)+'</div>')
    for tid in tids:
        c.append(_topic_block(tid))
    # cross group links
    others=[(f,i,t) for g,f,i,t,_d,_ts in TGROUPS if f!=fn]
    c.append(h2('more','➡️','其他专题组'))
    c.append('<div class="chips">'+''.join(f'<a class="btn" href="{f}">{i} {E(t)}</a>' for f,i,t in others)+
             '<a class="btn on" href="topics.html">🗂️ 返回总览</a></div>')
    c.append(prov('本组专题为欧陆改革宗圣经/圣约神学整理；信条原文见各「信条锚点」折叠块（ccifellowship.org）。'))
    return page(fn,title,''.join(c))

def build_all():
    out={'topics.html':hub()}
    for g in TGROUPS:
        out[g[1]]=group_page(g[0])
    return out
