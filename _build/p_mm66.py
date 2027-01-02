"""v22: 66-Book Chapter Memory Maps Hub (memory-maps.html) + 10 Genre Sub-Module Pages (mm-*.html)."""
import json, os
from lib import *

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = json.load(open(os.path.join(HERE, 'data', 'mm66.json'), encoding='utf-8'))
GENRES = DATA['genres']
BOOKS66 = DATA['books']
GENRE_FILE = {g[0]: g[2] for g in GENRES}
GENRE_META = {g[0]: g for g in GENRES}

ACT_LABELS = [
    ('all', '全部四幕'),
    ('creation', '🌍 创造'),
    ('fall', '⚠️ 堕落'),
    ('redemption', '✝️ 救赎'),
    ('consummation', '👑 成全'),
]

PS_BOOKS = [
    ('1', '卷一 1–41'),
    ('2', '卷二 42–72'),
    ('3', '卷三 73–89'),
    ('4', '卷四 90–106'),
    ('5', '卷五 107–150'),
    ('all', '全部 150 篇'),
]

def _tile(ch, mode='fit'):
    bk_attr = f' data-psbk="{ch["bk"]}"' if 'bk' in ch else ''
    hid = ' hidden' if ('bk' in ch and ch['bk'] != 1) else ''
    if mode == 'fit':
        return (
            f'<button type="button" class="cmm-tile" data-r="{E(ch["ref"])}" style="--c:{ch["col"]}"'
            f'{bk_attr}{hid} title="{E(ch["full"])}（点按弹出经文）">'
            f'<span class="cmm-ic" aria-hidden="true">{ch["ic"]}</span>'
            f'<b class="cmm-n">{E(ch["lbl"])}</b>'
            f'<span class="cmm-t">{E(ch["short"])}</span>'
            f'</button>'
        )
    if mode == 'full':
        kv_h = f'<small class="cmm-kv">{E(ch["kv"])}</small>' if ch.get('kv') else ''
        return (
            f'<button type="button" class="cmm-tile cmm-tile-full" data-r="{E(ch["ref"])}" style="--c:{ch["col"]}"'
            f'{bk_attr}{hid}>'
            f'<span class="cmm-fhd"><span class="cmm-ic" aria-hidden="true">{ch["ic"]}</span><b class="cmm-n">第 {E(ch["lbl"])} {"段" if "–" in ch["lbl"] else "章"}</b>{kv_h}</span>'
            f'<span class="cmm-t">{E(ch["full"])}</span>'
            f'</button>'
        )
    # kw chip
    return (
        f'<button type="button" class="cmm-tile cmm-kw" data-r="{E(ch["ref"])}" style="--c:{ch["col"]}"'
        f'{bk_attr}{hid} title="{E(ch["full"])}">'
        f'<b class="cmm-n">{E(ch["lbl"])}</b>'
        f'<span class="cmm-t">{E(ch["kw"])}</span>'
        f'</button>'
    )

def _stage_bands(bk, stages, is_cov=False):
    out = []
    if is_cov:
        out.append(
            f'<div class="cmm-cov-bar">'
            f'<div><b>✝️ 指向基督</b>：{E(bk["xc"])}</div>'
            f'<div><b>🤝 圣约推进</b>：{E(bk["cov"])}</div>'
            f'</div>'
        )
    for st in stages:
        chs = [c for c in bk['chapters'] if st['c1'] <= c['n'] <= st['c2']]
        if not chs:
            continue
        rng = f'{st["c1"]}–{st["c2"]} 章' if st['c1'] != st['c2'] else f'第 {st["c1"]} 章'
        tiles = ''.join(
            f'<button type="button" class="cmm-tile" data-r="{E(c["ref"])}" style="--c:{st["col"]}" title="{E(c["full"])}">'
            f'<span class="cmm-ic" aria-hidden="true">{c["ic"]}</span>'
            f'<b class="cmm-n">{E(c["lbl"])}</b>'
            f'<span class="cmm-t">{E(c["short"])}</span>'
            f'</button>'
            for c in chs
        )
        out.append(
            f'<div class="cmm-band" style="--c:{st["col"]}">'
            f'<div class="cmm-bhd"><b>{E(st["name"])}</b> <span class="cmm-brng">{rng}</span><small>{E(st["sum"])}</small></div>'
            f'<div class="cmm-grid">{tiles}</div>'
            f'</div>'
        )
    return ''.join(out)

def render_book_card(bk):
    unit = f'1章·{len(bk["chapters"])}段' if bk['single'] else f'{bk["ch"]}章'
    leg = ''.join(
        f'<span class="cmm-li"><i class="cmm-dot" style="--c:{st["col"]}"></i>{E(st["name"])}</span>'
        for st in bk['stages']
    )
    ps_tabs = ''
    if bk['code'] == 'PSA':
        ps_tabs = '<div class="cmm-psbar" role="tablist" aria-label="诗篇五卷切换">' + ''.join(
            f'<button type="button" class="cmm-psb{" on" if i==0 else ""}" data-ps="{k}">{lab}</button>'
            for i, (k, lab) in enumerate(PS_BOOKS)
        ) + '</div>'

    fit_tiles = ''.join(_tile(c, 'fit') for c in bk['chapters'])
    full_tiles = ''.join(_tile(c, 'full') for c in bk['chapters'])
    parts_html = _stage_bands(bk, bk['stages'], is_cov=False)
    cov_html = _stage_bands(bk, bk['cov_stages'], is_cov=True)
    kw_tiles = ''.join(_tile(c, 'kw') for c in bk['chapters'])

    tabs = [
        ('fit', '一屏图块'),
        ('full', '完整标题'),
        ('parts', '结构分段'),
        ('cov', '圣约脉络'),
        ('kw', '关键词谱'),
    ]
    tab_html = ''.join(
        f'<button type="button" class="cmm-tab{" on" if i==0 else ""}" data-m="{k}" aria-pressed="{"true" if i==0 else "false"}">{lab}</button>'
        for i, (k, lab) in enumerate(tabs)
    )
    return (
        f'<h2 class="h" id="mm-{bk["id"]}"><span class="n">{bk["n"]:02d}</span>{E(bk["name"])} <small style="font-size:.66em;color:var(--mut);font-weight:600">{E(bk["en"])} · {unit}</small></h2>'
        f'<div class="cmm-card" data-book="{bk["code"]}" id="cmm-{bk["id"]}">'
        f'<div class="cmm-hd">'
        f'<div class="cmm-title"><span>图标记忆地图 · {E(bk["name"])}（{unit}）</span>'
        f'<a class="cmm-read" href="index.html#b-{bk["id"]}">精读 →</a></div>'
        f'<button type="button" class="cmm-mask-btn" aria-pressed="false" title="遮住短标题进行主动回忆，点击单个图块可核对答案">默记</button>'
        f'</div>'
        f'<div class="cmm-leg">{leg}</div>'
        f'<div class="cmm-tabs" role="tablist" aria-label="{E(bk["name"])} 记忆视图切换">{tab_html}</div>'
        f'{ps_tabs}'
        f'<div class="cmm-pane on" data-p="fit"><div class="cmm-grid">{fit_tiles}</div></div>'
        f'<div class="cmm-pane" data-p="full" hidden><div class="cmm-grid-full">{full_tiles}</div></div>'
        f'<div class="cmm-pane" data-p="parts" hidden>{parts_html}</div>'
        f'<div class="cmm-pane" data-p="cov" hidden>{cov_html}</div>'
        f'<div class="cmm-pane" data-p="kw" hidden><div class="cmm-kw-grid">{kw_tiles}</div></div>'
        f'</div>'
    )

def _genre_bar(cur_cat=None):
    items = [f'<a class="cmm-glink{" on" if cur_cat is None else ""}" href="memory-maps.html">🗺️ 66卷总览</a>']
    for cat, pnum, fn, ic, name, _desc, _test in GENRES:
        cnt = sum(1 for b in BOOKS66 if b['cat'] == cat)
        items.append(f'<a class="cmm-glink{" on" if cur_cat==cat else ""}" href="{fn}">{ic} {name} <small>{cnt}</small></a>')
    return '<nav class="cmm-gbar" aria-label="十大文体记忆地图快捷切换">' + ''.join(items) + '</nav>'

def build_hub():
    c = []
    c.append(_genre_bar(None))
    c.append(h2('mm-hub-filter', '🧭', '多级筛选与全本 1,189 章瞬搜'))
    # Filter controls: Testament + 4 Acts + Search
    test_btns = '<button type="button" class="on" data-ftest="all">全部 66 卷</button><button type="button" data-ftest="ot">📜 旧约 39 卷</button><button type="button" data-ftest="nt">✝️ 新约 27 卷</button>'
    act_btns = ''.join(f'<button type="button" class="{"on" if k=="all" else ""}" data-fact="{k}">{lab}</button>' for k, lab in ACT_LABELS)
    genre_btns = '<button type="button" class="on" data-fcat="all">全部 10 大文体</button>' + ''.join(
        f'<button type="button" data-fcat="{cat}">{ic} {name}</button>' for cat, _pn, _fn, ic, name, _d, _t in GENRES
    )
    c.append(
        '<div class="cmm-hub-ctrl" id="cmmHubCtrl">'
        f'<div class="cmm-frow"><span class="cmm-flab">约别</span><div class="cmm-fgrp">{test_btns}</div></div>'
        f'<div class="cmm-frow"><span class="cmm-flab">四幕</span><div class="cmm-fgrp">{act_btns}</div></div>'
        f'<div class="cmm-frow"><span class="cmm-flab">文体</span><div class="cmm-fgrp">{genre_btns}</div></div>'
        '<div class="cmm-srow"><input id="cmmSearch" type="search" placeholder="🔍 搜索 66 卷书名或 1,189 章标题（如：五旬、好牧人、创3、出埃及、大卫之约）…" aria-label="搜索书卷或章节"><span id="cmmHitCount" class="cmm-scnt">66 卷 · 1,189 章</span></div>'
        '<div id="cmmChHits" class="cmm-chhits" hidden></div>'
        '</div>'
    )

    c.append(h2('mm-hub-genres', '📚', '十大文体分模块入口（10 页轻量分载）'))
    cards = []
    for cat, pnum, fn, ic, name, desc, test in GENRES:
        bks = [b for b in BOOKS66 if b['cat'] == cat]
        ch_sum = sum(b['ch'] for b in bks)
        pills = ''.join(
            f'<a class="cmm-bpill" href="{fn}#mm-{b["id"]}" data-test="{b["test"]}" data-cat="{b["cat"]}" data-act="{b["act"]}">'
            f'<b>{E(b["name"])}</b><small>{b["ch"]}章</small></a>'
            for b in bks
        )
        cards.append(
            f'<article class="cmm-gcard" data-cat="{cat}" data-test="{test}">'
            f'<div class="cmm-ghd"><span class="cmm-gic">{ic}</span><div><h3><a href="{fn}">{PNUM[fn]} {name}</a></h3>'
            f'<p class="cmm-gmeta">{len(bks)} 卷 · {ch_sum} 章 · {E(desc)}</p></div>'
            f'<a class="cmm-go" href="{fn}">进入 →</a></div>'
            f'<div class="cmm-bpills">{pills}</div>'
            f'</article>'
        )
    c.append('<div class="cmm-ggrid" id="cmmGenreGrid">' + ''.join(cards) + '</div>')

    c.append(h2('mm-hub-matrix', '🗺️', '66 卷书一屏直达矩阵'))
    for tkey, tlab in (('ot', '📜 旧约 39 卷 · 929 章'), ('nt', '✝️ 新约 27 卷 · 260 章')):
        bks = [b for b in BOOKS66 if b['test'] == tkey]
        cells = ''.join(
            f'<a class="cmm-mcell" href="{GENRE_FILE[b["cat"]]}#mm-{b["id"]}" data-test="{b["test"]}" data-cat="{b["cat"]}" data-act="{b["act"]}" data-q="{E(b["name"]+" "+b["en"]+" "+b["one"])}">'
            f'<span class="cmm-mn">{b["n"]:02d}</span>'
            f'<b class="cmm-mname">{E(b["name"])}</b>'
            f'<small class="cmm-mch">{b["ch"]}章 · {GENRE_META[b["cat"]][4]}</small>'
            f'</a>'
            for b in bks
        )
        c.append(f'<h3 class="cmm-mth" data-test="{tkey}">{tlab}</h3><div class="cmm-mgrid">{cells}</div>')

    note = '<p>🗺️ <b>使用说明</b>：点击任意文体模块或书卷即可进入对应分模块页（共 10 页，手机端加载轻快无卡顿）；每卷均提供 <b>一屏图块 / 完整标题 / 结构分段 / 圣约脉络 / 关键词谱</b> 5 种看法与右上角 <b>「默记」</b> 主动回忆自测，正常模式下点按任意章图块即弹出该章和合本修订版 2010（及 6 套可切换圣经源）经文。</p>'
    return page('memory-maps.html', '66卷记忆地图总览', ''.join(c) + f'<div class="srcnote" id="srcnote">{note}</div>', cv=False, omit_prov=True)

def build_genre(g):
    cat, pnum, fn, ic, name, desc, test = g
    bks = [b for b in BOOKS66 if b['cat'] == cat]
    ch_sum = sum(b['ch'] for b in bks)
    c = [_genre_bar(cat)]
    # Quick book jump strip inside this genre
    if len(bks) > 1:
        jumps = ''.join(f'<a class="cmm-bjump" href="#mm-{b["id"]}">{E(b["name"])} <small>{b["ch"]}</small></a>' for b in bks)
        c.append(f'<div class="cmm-bjumps" aria-label="本模块书卷直达"><span>{ic} {name}（{len(bks)} 卷 · {ch_sum} 章）</span>{jumps}</div>')
    for b in bks:
        c.append(render_book_card(b))
    note = (
        f'<p>🗺️ <b>{name}记忆地图使用说明</b>：五种看法——<b>一屏图块</b>采用 2–5 字完整短标题（绝不截断）；<b>完整标题</b>展示逐章主题；<b>结构分段</b>按卷内大纲色块分组；<b>圣约脉络</b>以欧陆改革宗救赎史与基督中心串联全卷；<b>关键词谱</b>提炼核心记忆词。'
        f'正常模式下点击任意图块直接弹出该章 <b>和合本修订版 2010（RCUV）</b> 经文（再次点击收起，可在右上角设置中心切换 6 套圣经来源）；点右上角 <b>「默记」</b> 遮住短标题，逐块点按核对答案。</p>'
    )
    return page(fn, f'{name} · 记忆地图', ''.join(c) + f'<div class="srcnote" id="srcnote">{note}</div>', cv=False, omit_prov=True)

def build_all():
    out = {'memory-maps.html': build_hub()}
    for g in GENRES:
        out[g[2]] = build_genre(g)
    # Write compact search index for instant 1,189-chapter search on memory-maps.html
    idx = []
    for b in BOOKS66:
        fn = GENRE_FILE[b['cat']]
        for ch in b['chapters']:
            idx.append([b['name'], b['id'], fn, ch['lbl'], ch['ic'], ch['short'], ch['full'], ch['ref']])
    idx_dir = os.path.join(SITE, 'assets', 'data')
    os.makedirs(idx_dir, exist_ok=True)
    json.dump(idx, open(os.path.join(idx_dir, 'mm66-idx.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    return out
