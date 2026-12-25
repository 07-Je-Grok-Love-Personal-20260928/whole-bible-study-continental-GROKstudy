"""v14.3 topic pages: hub + 8 group pages; deep 27 topics (本质核心 + 有血有肉)."""
from lib import *
from topics_data import GROUPS as TGROUPS, TOPICS
from topics_deep import DEEP, PROFILES, PROFILES_V142
for _k,_d in DEEP.items():
    _eh = _d.get('extra_hard')
    TOPICS[_k].update(_d)
    if _eh:
        TOPICS[_k]['hard'] = list(TOPICS[_k].get('hard') or []) + list(_eh)

def _chip(t):
    return f'<span class="chip">{t}</span>'

def _hero(ic, title, lead, chips):
    return (f'<section class="hero rv"><div class="chips">{"".join(_chip(x) for x in chips)}</div>'
            f'<h1>{ic} <em>{E(title)}</em></h1><p class="lead">{lead}</p></section>')

def _stage_block(tid, stages):
    if not stages: return ''
    parts=[]
    for i,(era,title,body) in enumerate(stages,1):
        parts.append(
            f'<div class="card stage" style="--i:{i}">'
            f'<div class="chips"><span class="chip g">{E(era)}</span>'
            f'<span class="chip">第{i}站</span></div>'
            f'<h4>{E(title)}</h4><div class="prose">{rich(body,False)}</div></div>'
        )
    return (h3(f'{tid}-arc','📖 圣经脉络（逐站）')
            + f'<div class="grid g1 rv stages-grid">{"".join(parts)}</div>')

def _stories_block(tid, stories):
    if not stories: return ''
    parts=[]
    for title,body in stories:
        parts.append(
            f'<details class="dx story-d"><summary>🩸 {E(title)}</summary>'
            f'<div class="in prose">{rich(body,False)}</div></details>'
        )
    return h3(f'{tid}-stories','有血有肉 · 关键故事') + ''.join(parts)

def _list_block(tid, sid, title, items, ic='•'):
    if not items: return ''
    return (h3(f'{tid}-{sid}', title)
            + '<ul class="bul">'+''.join(f'<li>{rich(p,False)}</li>' for p in items)+'</ul>')


PC=['var(--gold)','var(--sky)','var(--emer)','var(--rose)','var(--vio)','var(--teal)','var(--orange)']
def _deep_block(tid):
    t=TOPICS[tid]; c=[]
    if t.get('deep'):
        c.append(h3(f'{tid}-deep','🔎 深度挖掘 · 本质与全本展开'))
        for i,(title,body) in enumerate(t['deep']):
            c.append(f'<div class="card deep-card rv" style="--c:{PC[i%len(PC)]};border-left:4px solid var(--c);margin:0 0 10px"><h4 style="color:var(--c)">{E(title)}</h4><div class="prose">{rich(body,False)}</div></div>')
    if t.get('contrast_14'):
        c.append(h3(f'{tid}-c14','⚖️ 十四组二分 · 逐一深挖（正典 · 圣约 · 基督 · 误解 · 应用）'))
        cards=[]
        for i,(title,body) in enumerate(t['contrast_14']):
            paras=''.join(f'<p>{rich(ln,False)}</p>' for ln in body.split('\n') if ln.strip())
            cards.append(f'<details class="dx prof-d" style="--c:{PC[i%len(PC)]}"><summary>⚖️ <b>{E(title)}</b></summary><div class="in prose">{paras}</div></details>')
        c.append(''.join(cards))
    if t.get('people_timeline_mer'):
        c.append(mer(t['people_timeline_mer'],'可视化：40 位重要人物救赎史脉络时间轴'))
    if t.get('profiles'):
        c.append(h3(f'{tid}-profiles',f'👤 {len(PROFILES_V142)} 位重要人物完整档案（背景呼召 · 叙事脉络 · 关系 · 失败信心 · 圣约 · 基督 · 应用 · 口诀）'))
        cards=[]
        for i,p in enumerate(PROFILES_V142):
            cards.append(
                f'<details class="dx prof-d" style="--c:{PC[i%len(PC)]}">'
                f'<summary>{p["ic"]} <b>{i+1}. {E(p["nm"])}</b> <span class="chip g">{E(p["era"].split("（")[0])}</span></summary>'
                f'<div class="in prose">'
                f'<p><b class="k">📍 时代与地点：</b>{E(p["era"])} · {E(p["place"])}</p>'
                f'<p><b class="k">📣 背景与呼召：</b>{rich(p["calling"],False)}</p>'
                f'<p><b class="k">📖 关键事件：</b>{rich(p["events"],False)}</p>'
                f'<p><b class="k">👥 重要关系：</b>{rich(p["relations"],False)}</p>'
                f'<p><b class="k">⚖️ 失败与信心：</b>{rich(p["ff"],False)}</p>'
                f'<p><b class="k">🤝 圣约位置：</b>{rich(p["cov"],False)}</p>'
                f'<p><b class="k">✝️ 预表与指向基督：</b>{rich(p["xc"],False)}</p>'
                f'<p><b class="k">🙏 属灵功课：</b>{rich(p["lessons"],False)}</p>'
                f'<p><b class="k">🎵 速记口诀：</b><span class="mn">{E(p["mn"])}</span></p>'
                f'<p><b class="k">📜 核心经文：</b>{rich(p["refs"],False)}</p>'
                f'</div></details>'
            )
        c.append(''.join(cards))
    if t.get('deep_stories'):
        c.append(h3(f'{tid}-stories2','🩸 更多故事'))
        for title,body in t['deep_stories']:
            c.append(f'<details class="dx story-d"><summary>🩸 {E(title)}</summary><div class="in prose">{rich(body,False)}</div></details>')
    if t.get('deep_rows'):
        head,rows=t['deep_rows']
        c.append(h3(f'{tid}-tbl3', '📊 '+t.get('deep_rows_title','深挖对照表')))
        c.append(table(head,[[rich(str(x),False) for x in r] for r in rows]))
    return ''.join(c)

def _topic_block(tid):
    t=TOPICS[tid]; c=[]
    c.append(h2(tid,t['ic'],t['title']))
    c.append(note('💎 一句话核心',
        f'<p class="key" style="font-size:17px;font-family:var(--serif)">{E(t["core"])}</p>','gold'))
    # essence points
    c.append(h3(f'{tid}-pts','要点（本质）'))
    c.append('<ul class="bul">'+''.join(f'<li>{rich(p,False)}</li>' for p in t['points'])+'</ul>')
    # deep arc
    c.append(_stage_block(tid, t.get('stages') or []))
    # vivid stories
    c.append(_stories_block(tid, t.get('stories') or []))
    # v14.3 second pass: deep dive
    c.append(_deep_block(tid))
    # culture
    if t.get('culture'):
        c.append(note('🏺 历史·文化背景', f'<div class="prose">{rich(t["culture"],False)}</div>','teal'))
    # christ
    if t.get('christ'):
        c.append(note('✝️ 基督中心成全', f'<div class="prose">{rich(t["christ"],False)}</div>','gold'))
    # hard points
    c.append(_list_block(tid,'hard','⚠️ 难点与常见误解', t.get('hard') or []))
    # apply guilt-grace-gratitude
    if t.get('apply'):
        c.append(note('🙏 罪·救赎·感恩（应用）', f'<div class="prose">{rich(t["apply"],False)}</div>','vio'))
    # memory
    c.append(co('mnc',f'<p class="mn" style="font-size:18px">{E(t["mn"])}</p>','口诀'))
    c.append(h3(f'{tid}-memo','速记清单'))
    c.append('<ul class="bul memo">'+''.join(f'<li><span class="chip g">{E(x)}</span></li>' for x in t['memo'])+'</ul>')
    # tables
    if t.get('rows'):
        head,rows=t['rows']
        c.append(h3(f'{tid}-tbl','对照表'))
        c.append(table(head,[[rich(str(x),False) for x in r] for r in rows]))
    if t.get('rows2'):
        head,rows=t['rows2']
        c.append(h3(f'{tid}-tbl2', t.get('rows2_title') or '进阶对照'))
        c.append(table(head,[[rich(str(x),False) for x in r] for r in rows]))
    # mermaid visuals
    if t.get('mer'):
        c.append(mer(t['mer'],'可视化：'+t['title']))
    if t.get('mer2'):
        c.append(mer(t['mer2'], t.get('mer2_cap') or ('可视化二：'+t['title'])))
    # confessional anchors
    if t.get('conf'):
        c.append(h3(f'{tid}-conf','信条锚点（原文出自 ccifellowship.org）'))
        c.append(confref(t['conf']))
    # optional westminster supplement note (not verbatim assert)
    if t.get('wcf'):
        c.append(note('📎 威斯敏斯特补充（非本站信条原文校验范围）',
                      f'<p class="srcline">{rich(t["wcf"],False)}</p>'))
    if t.get('links'):
        c.append(note('🔗 互链', '<p>'+' · '.join(f'<a href="{h}">{E(lab)}</a>' for h,lab in t['links'])+'</p>'))
    return chr(10).join(c)

def hub():
    c=[]
    c.append(_hero('🗂️','圣经专题总览',
        '八组 · <span class="key">27 个贯穿全本的专题</span>（v14.3 深挖）：每题含核心·圣经脉络·故事血肉·文化·基督成全·难点·罪救赎感恩·口诀·图谱。'
        '欧陆改革宗圣约与救赎史收束。',
        ['专题','圣约神学','圣经神学','记忆地图','v14.3']))
    c.append(legend_box())
    c.append(h2('how','🧭','怎么用这组专题'))
    c.append(co('core','<p>'+rich('先看**总览记忆地图**（五种模式），再进各组细页。'
        '==血脉≠家族==：谱系收窄 vs 家中传承。'
        '二分页收录全部对照。与 <a href="story.html">救赎大故事</a>、<a href="covenant.html">圣约神学</a>交叉阅读。'
        '每题先抓住==一句话核心==，再展开脉络与故事。',False)+'</p>','读法'))
    # 8 group cards — icon-only chips to avoid multi-row wrap overflow
    c.append(h2('groups','八','八组入口'))
    cards=[]
    for gid,fn,ic,title,desc,tids in TGROUPS:
        n=len(tids)
        chips=''.join(f'<span class="chip" title="{E(TOPICS[t]["title"])}">{TOPICS[t]["ic"]}</span>' for t in tids)
        cards.append(f'<a class="card tile" href="{fn}"><div class="big">{ic}</div><h4>{E(title)}</h4>'
                     f'<p>{E(desc)} · <b>{n}</b> 题</p>'
                     f'<div class="chips card-chips" style="margin-top:6px">{chips}</div></a>')
    c.append('<div class="grid g3 rv">'+''.join(cards)+'</div>')
    # full index table
    c.append(h2('index','📋','27 题完整索引'))
    rows=[]
    for i,(gid,fn,ic,title,_,tids) in enumerate(TGROUPS,1):
        for j,tid in enumerate(tids,1):
            t=TOPICS[tid]
            core=t['core']
            short=core if len(core)<=48 else core[:46]+'…'
            rows.append([f'{i}.{j}',f'{t["ic"]} <a href="{fn}#{tid}">{E(t["title"])}</a>',E(short),E(t['mn'])])
    c.append(table(['#','专题','核心（摘）','口诀'],rows))
    c.append(h2('extra','✨','可继续延伸（本版卡片）'))
    c.append('<div class="grid g2">'+''.join(
        f'<div class="card"><h4>{ic} {E(t)}</h4><p>{rich(d,False)}</p></div>'
        for ic,t,d in [
            ('✨','以马内利轨迹：神与人同在的五站','创2:8 伊甸园同在 → 出25:8 会幕与圣殿居所 → 赛7:14 应许「以马内利」 → 约1:14 道成肉身支搭帐幕 → 启21:3 神的帐幕在人间，永远作我们的神。详见 <a href="topics-worship.html#temple">圣殿与同在</a>、<a href="topics-redemptive.html#exodus">出埃及与救赎</a>。'),
            ('👑','三职：先知·祭司·君王（基督的受膏）','海德堡要理问答第31问总括基督的三重职分：终极先知完全启示神救赎旨意（申18:15；来1:1–2），唯一大祭司一次献己为祭并长远代求（诗110:4；来7:25），永远君王以道和圣灵治理护卫教会（撒下7:16；太28:18）。详见 <a href="topics-redemptive.html#adam">从亚当到基督</a>、<a href="topics-land.html#kingdom">王国与君王</a>、<a href="topics-people.html#people">重要人物</a>。'),
        ])+'</div>')
    c.append(note('➡️ 开始','<p><a class="btn on" href="topics-redemptive.html">🌊 从救赎史主线开始</a> · '
                  '<a class="btn" href="topics-contrast.html">⚖️ 二分全表</a> · '
                  '<a class="btn" href="story.html">🧭 救赎大故事</a></p>'))
    c.append(prov('专题内容为欧陆改革宗圣经神学整理（v14.3 深挖）；信条引文逐字自 <a href="https://ccifellowship.org" target="_blank" rel="noopener">ccifellowship.org</a>；'
                  '并参考 ccreformed.org、reformedbeginner.net、canrc.org、urcna.org、wts.edu、canadianreformedseminary.ca 等公开教学传统。威斯敏斯特标准仅作补充参照。'))
    return page('topics.html','圣经专题总览',''.join(c))

def group_page(gid):
    meta=[g for g in TGROUPS if g[0]==gid][0]
    _gid,fn,ic,title,desc,tids=meta
    c=[]
    chips=['专题',title,'欧陆改革宗','v14.3']
    c.append(_hero(ic,title,
        f'{E(desc)}。本组 <b>{len(tids)}</b> 题：每题含核心·圣经脉络·故事·文化·基督成全·难点·应用·口诀·可视化与信条锚点。',
        chips))
    c.append(legend_box())
    c.append('<div class="gsw" role="navigation" aria-label="专题组切换"><b>🗂️ 专题组：</b>'+
             ''.join(f'<a href="{f}" class="{"on" if f==fn else ""}">{i} {E(t)}</a>' for g,f,i,t,_d,_ts in TGROUPS)+'</div>')
    c.append(h2('tocmini','📑',f'{title} · 本组目录'))
    c.append('<div class="steps rv" style="grid-template-columns:repeat(auto-fill,minmax(min(100%,160px),1fr))">'+
             ''.join(f'<a href="#{tid}" style="--c:var(--gold);text-decoration:none;color:inherit">'
                     f'<span class="e">{TOPICS[tid]["ic"]}</span><b>{E(TOPICS[tid]["title"])}</b>'
                     f'<span>{E(TOPICS[tid]["mn"])}</span></a>' for tid in tids)+'</div>')
    for tid in tids:
        c.append(_topic_block(tid))
    others=[(f,i,t) for g,f,i,t,_d,_ts in TGROUPS if f!=fn]
    c.append(h2('more','➡️','其他专题组'))
    c.append('<div class="chips">'+''.join(f'<a class="btn" href="{f}">{i} {E(t)}</a>' for f,i,t in others)+
             '<a class="btn on" href="topics.html">🗂️ 返回总览</a></div>')
    c.append(prov('本组专题为欧陆改革宗圣经/圣约神学整理（v14.3）；信条原文见各「信条锚点」折叠块（ccifellowship.org）。'))
    return page(fn,title,''.join(c))

def build_all():
    out={'topics.html':hub()}
    for g in TGROUPS:
        out[g[1]]=group_page(g[0])
    return out
