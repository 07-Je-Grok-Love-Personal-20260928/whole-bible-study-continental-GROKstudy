from lib import *
from books import *
MM_PAGE={'law':'mm-law.html','hist':'mm-history.html','poet':'mm-poetry.html','majp':'mm-major-prophets.html','minp':'mm-minor-prophets.html','gosp':'mm-gospels.html','acts':'mm-acts.html','paul':'mm-paul.html','gen':'mm-general.html','rev':'mm-revelation.html'}

def filters(keys,target):
    return f'<div class="filters" data-target="{target}"><button class="on" data-cat="all">全部</button><button data-cat="ot">📜 旧约</button><button data-cat="nt">✝️ 新约</button>'+''.join(f'<button data-cat="{k}">{CATS[k][2]} {CATS[k][0]}</button>' for k in keys)+'<input placeholder="🔍 搜索书卷/主题/经文…" aria-label="搜索书卷"><button data-expand=".bk details" data-state="closed">全部展开</button></div>'
HOW='<div class="grid g3">'+co('core','<p>每卷先看<b class="k">前因后果</b>与<b class="k">结构图</b>（彩色条按章数比例绘制），再读<b class="k">📜 全景要义</b>（刘道顺《新旧约圣经全景》一卷一句）、背景、目的与基督中心；卷末用<b class="k">核心三要点 · 口诀</b>收束。</p>','先抓骨架')+co('trap','<p>每卷都有<span class="uw">易错点</span>：常见误读、异端或断章取义——这是改革宗正统与其他读法分歧最多的地方。</p>','再避陷阱')+co('conf','<p>卷末<span class="cx">认信连接</span>展开三项联合信条原文，把经文与教义连在一起。</p>','后连信条')+'</div>'+legend_box()
GI={'law-h':'**摩西五经**是全本圣经的根基：==创造—堕落—应许—救赎—立约—律法==。主前^^1446^^年出埃及是旧约年代的锚点；五经教导[[圣约]]的基本语法：神先施恩，再赐律法作为感恩生活的规则。',
'hist-h':'从^^1406 BC^^进迦南到^^430 BC^^尼希米：**得地—士师—王国—分裂—被掳—归回**。前先知书以申命记为标准评判历史；历代志从被掳归回者的角度重述，焦点是**大卫之约与圣殿**。',
'poet-h':'不是按年代，而是**约民如何在日常中与神相交**：受苦（伯）、敬拜（诗）、智慧（箴）、虚空中的敬畏（传）、婚姻之爱（歌）。共同钥句：==敬畏耶和华是智慧的开端==。',
'majp-h':'“大”指篇幅不是重要性。主轴：**审判—被掳—安慰—新约**。以赛亚（^^740–680 BC^^）看见受苦的仆人；耶利米（^^627–580 BC^^）宣告新约（31:31）；以西结与但以理在被掳之地看见神的荣耀与国度。',
'minp-h':'希伯来正典中合为一卷“十二先知书”。三组：**亚述时期**（何珥摩俄拿弥）、**巴比伦时期**（鸿哈番）、**波斯归回后**（该亚玛）。共同主题：!!背约!!必受审判，但神为**余民**保留盼望。',
'gosp-h':'四卷福音书是**一位基督的四幅画像**：马太（君王）、马可（仆人）、路加（人子）、约翰（神子）。约^^主后30^^年（或33年）受难复活是新约的中心事件。',
'acts-h':'路加的第二卷：**升天的基督藉圣灵**把福音从耶路撒冷带到罗马（1:8）。记载^^主后30–62^^年；是保罗书信的历史框架。',
'paul-h':'13 卷按篇幅（非年代）排列：先写给教会（罗—帖后），后写给个人（提前—门）。主线：==因信称义、与基督联合、在圣灵里过感恩的生活==。',
'gen-h':'希伯来书至犹大书：面对**逼迫、假教师、退后的试探**，呼召信徒持守信心、真道与爱。',
'rev-h':'以**旧约意象**写成的预言与书信；**七个循环平行**的异象展示从基督升天到再来的整个教会时代，结局是新天新地。'}
GL={'law-h':' <a class="glink" href="pentateuch.html">⚖️ 五经横向×纵向深度对照 →</a>','hist-h':' <a class="glink" href="history.html">🏛️ 历史书深度对照 →</a>','poet-h':' <a class="glink" href="poetry.html">🎼 诗歌智慧书深度对照 →</a>','majp-h':' <a class="glink" href="prophets.html">🔥 先知书 × 君王时间轴 →</a>','minp-h':' <a class="glink" href="prophets.html#r-tl">🔥 小先知 × 君王时间轴 →</a>','gosp-h':' <a class="glink" href="gospels.html">📗 四福音对照 →</a>','paul-h':' <a class="glink" href="epistles.html">✉️ 书信年代与对照 →</a>','gen-h':' <a class="glink" href="epistles.html#e-h">✉️ 21 封书信横向对照 →</a>'}
def ot():
    c=['''<section class="hero reveal"><div class="chips"><span class="chip g">📜 旧约 39 卷</span><span class="chip">律法5 · 历史12 · 诗歌5 · 大先知5 · 小先知12</span></div><h1>旧约：<em>应许、预表与等候</em></h1><p class="lead">“这经就是为我作见证的”（约5:39）。每卷包含：作者·日期·真实背景·为什么写·结构大纲·核心信息·基督中心·圣约位置·关键经文·难点辨析·应用·记忆口诀·认信连接（三项联合信条原文）。</p></section>''']
    c.append(h2('ot-ov','🗂️','旧约总览'));c.append(h3('ot-map','书卷总图（点击跳转）'))
    c.append(legend(['law','hist','poet','majp','minp'])+canon_grid(lambda b:b['n']<=39))
    c.append(h3('ot-cat','五大类速览'));c.append(table(['分类','书卷','时间范围','主题','口诀'],[['⚖️ 律法书（摩西五经）','创—申','创造—1406 BC','根基：创造、拣选、救赎、立约、律法','创出利民申：“起·出·圣·数·重”'],['🏛️ 历史书','书—斯','1406–430 BC','得地、王国、分裂、被掳、归回','书士得 撒撒王王代代 拉尼斯'],['🎼 诗歌智慧书','伯—歌','（跨越各时期）','在约中如何受苦、敬拜、生活、相爱','伯诗箴传歌：“苦·赞·智·虚·爱”'],['🔥 大先知书','赛—但','740–536 BC','审判与安慰、新约、神的国','赛耶哀结但'],['📯 小先知书','何—玛','约800–430 BC','背约的控诉、耶和华的日子、余民的盼望','何珥摩俄拿弥，鸿哈番该亚玛']]))
    c.append(h3('ot-tanak','希伯来正典的排列（TaNaK）'));c.append(note('📜 希伯来正典的排列（TaNaK）','<p>犹太人的圣经（24 卷，内容与新教 39 卷相同）分为：<span class="key">律法（Torah）</span>、<span class="key">先知（Nevi’im，含约书亚—列王纪“前先知”与以赛亚—小先知“后先知”）</span>、<span class="key">圣卷（Ketuvim，诗篇—历代志）</span>。耶稣说“摩西的律法、先知的书和诗篇”（路24:44），正对应这三部分；“从亚伯的血起，直到……撒迦利亚的血为止”（太23:35）则是从创世记到历代志（希伯来正典最后一卷）。</p>','vio'))
    c.append(bc(4))
    c.append(h3('ot-how','如何使用逐卷卡片'));c.append(HOW)
    c.append(filters(['law','hist','poet','majp','minp'],'.bk'))
    groups={1:('law-h','⚖️ 律法书'),6:('hist-h','🏛️ 历史书'),18:('poet-h','🎼 诗歌智慧书'),23:('majp-h','🔥 大先知书'),28:('minp-h','📯 小先知书')}
    for b in BOOKS[:39]:
        if b['n'] in groups: c.append(h2(groups[b['n']][0],groups[b['n']][1].split(' ')[0],groups[b['n']][1].split(' ')[1])+co('info','<p>'+rich(GI[groups[b['n']][0]],False)+GL.get(groups[b['n']][0],'')+'</p>','本组要旨'))
        c.append(card(b))
    return page('ot.html','旧约39卷',''.join(c),cv=False)
def nt():
    c=['''<section class="hero reveal"><div class="chips"><span class="chip g">✝️ 新约 27 卷</span><span class="chip">福音4 · 历史1 · 保罗13 · 普通8 · 预言1</span></div><h1>新约：<em>应验、实体与差遣</em></h1><p class="lead">“神既在古时藉着众先知多次多方地晓谕列祖，就在这末世藉着他儿子晓谕我们”（来1:1–2）。新约是旧约应许在基督里的成就，也是教会在“已然—未然”之间生活的指南。</p></section>''']
    c.append(h2('nt-ov','🗂️','新约总览'));c.append(h3('nt-map','书卷总图（点击跳转）'))
    c.append(legend(['gosp','acts','paul','gen','rev'])+canon_grid(lambda b:b['n']>39))
    c.append(h3('nt-cat','五大类速览'));c.append(table(['分类','书卷','核心','口诀'],[['✝️ 福音书','太 可 路 约','基督是谁、做了什么','君王·仆人·人子·神子'],['🕊️ 历史','徒','升天基督藉圣灵建立教会','耶路撒冷→犹太撒玛利亚→地极'],['✉️ 保罗书信','罗—门（13）','福音的教义与生活','罗林林加，弗腓西，帖帖提提多门'],['📨 普通书信','来—犹（8）','持守信心、真道与爱','来雅彼彼，约约约犹'],['👑 预言','启','羔羊得胜，万有更新','七教会·七印·七号·七碗']]))
    c.append(h3('synoptic','🔭 四福音：四个视角，一位基督'))
    c.append(table(['','马太','马可','路加','约翰'],[['对象','犹太人','罗马人','希腊人/外邦人','普世信徒'],['基督形象','👑 君王（狮子）','🐂 仆人（牛）','🧑 人子（人）','🦅 神子（鹰）'],['开头','家谱（亚伯拉罕）','施洗约翰','序言+出生','太初有道'],['特色','五大讲论、应验','“立刻”、行动','比喻、祷告、圣灵','七记号、七“我是”'],['钥节','太1:1；28:19','可10:45','路19:10','约20:31']],'cmp'))
    c.append(mer('''flowchart LR
G["✝️ 福音书<br/>基督成就救恩"]-->A["🕊️ 使徒行传<br/>圣灵施行"]-->E["✉️ 书信<br/>救恩的解释与生活"]-->R["👑 启示录<br/>救恩的完成"]
style G fill:#173a5a,stroke:#5ec8ff
style R fill:#4a1d2a,stroke:#ff6b6b''','新约的四段结构'))
    c.append(h3('nt-how','如何使用逐卷卡片'));c.append(HOW)
    c.append(filters(['gosp','acts','paul','gen','rev'],'.bk'))
    groups={40:('gosp-h','✝️ 福音书'),44:('acts-h','🕊️ 使徒行传'),45:('paul-h','✉️ 保罗书信'),58:('gen-h','📨 普通书信'),66:('rev-h','👑 启示录')}
    for b in BOOKS[39:]:
        if b['n'] in groups: c.append(h2(groups[b['n']][0],groups[b['n']][1].split(' ')[0],groups[b['n']][1].split(' ')[1])+co('info','<p>'+rich(GI[groups[b['n']][0]],False)+GL.get(groups[b['n']][0],'')+'</p>','本组要旨'))
        c.append(card(b))
    return page('nt.html','新约27卷',''.join(c),cv=False)

def shelf():
    """v8: visual bookshelf — spine height ∝ √chapters, colour = genre; click jumps to the card."""
    import math
    def row(sel,lab):
        o=''
        for b in BOOKS:
            if not sel(b): continue
            cl,col,ic=CATS[b['cat']]; h=74+math.sqrt(b['ch'])*7.4
            nm={'撒母耳记上':'撒上','撒母耳记下':'撒下','耶利米哀歌':'哀歌','帖撒罗尼迦前书':'帖前','帖撒罗尼迦后书':'帖后'}.get(b['name'],b['name'].rstrip('书') if len(b['name'])>3 else b['name'])
            o+=f'<a href="#b-{b["id"]}" data-cat="{b["cat"]}" data-t="{"ot" if b["n"]<=39 else "nt"}" style="--c:{col};--h:{h:.0f}px;--i:{b["n"]%40}" title="{b["n"]}. {b["name"]} · {b["ch"]}章 · {cl}：{E(b["one"][:46])}"><i>{b["ch"]}</i><span>{E(nm)}</span></a>'
        return f'<div class="shelfrow"><b class="shlab">{lab}</b><div class="spwrap"><button class="spbtn l" type="button" aria-label="向左滚动" tabindex="-1">‹</button><div class="spines" tabindex="0" aria-label="{lab} 书架（可左右滑动）">{o}</div><button class="spbtn r" type="button" aria-label="向右滚动" tabindex="-1">›</button></div></div>'
    assert sum(b['ch'] for b in BOOKS)==1189
    return '<div class="shelf rv" id="shelf">'+row(lambda b:b['n']<=39,'📜 旧约 39')+row(lambda b:b['n']>39,'✝️ 新约 27')+'</div><p class="srcline shelfnote">🔢 书脊数字＝<b class="k">章数</b>（共 1189 章）· 高度 ∝ √章数 · 颜色＝文体 · ⇆ 左右滑动 · 点击直达该卷</p>'
def books():
    c=[]
    c.append(h2('shelf-h','🗄️','书架：66 卷一眼看全'))
    c.append(filters(list(CATS.keys()),'.bk,.shelf a'))
    c.append(shelf())
    groups={1:('law-h','⚖️ 律法书'),6:('hist-h','🏛️ 历史书'),18:('poet-h','🎼 诗歌智慧书'),23:('majp-h','🔥 大先知书'),28:('minp-h','📯 小先知书'),40:('gosp-h','✝️ 福音书'),44:('acts-h','🕊️ 使徒行传'),45:('paul-h','✉️ 保罗书信'),58:('gen-h','📨 普通书信'),66:('rev-h','👑 启示录')}
    for b in BOOKS:
        if b['n']==1: c.append('<div class="testb" id="ot"><b>📜 旧约 39 卷</b><span>应许 · 预表 · 等候</span></div>')
        if b['n']==40: c.append('<div class="testb nt" id="nt"><b>✝️ 新约 27 卷</b><span>应验 · 实体 · 差遣</span></div>')
        if b['n'] in groups: c.append(h2(groups[b['n']][0],groups[b['n']][1].split(' ')[0],groups[b['n']][1].split(' ')[1])+co('info','<p>'+rich(GI[groups[b['n']][0]],False)+GL.get(groups[b['n']][0],'')+'</p>','本组要旨'))
        c.append(card(b))
    c.append('<p class="srcline" style="margin:18px 0 4px">🧭 延伸导航：<a href="books-matrix.html">1.2 66卷速查总表（一表看全基督·圣约·钥节）</a> · <a href="canon-guide.html">1.3 正典与使用说明（本书说明 · 十类速览 · 希伯来正典 · 卡片读法 · 出处与图例）</a></p>')
    return page('index.html','66卷书',''.join(c),cv=False,omit_prov=True)

def books_matrix():
    """1.2 66卷速查总表 (v18): airy, filterable & searchable 10-genre grouped card matrix (zero wide tables)."""
    nOT=sum(b['ch'] for b in BOOKS[:39]); nNT=sum(b['ch'] for b in BOOKS[39:])
    c=[f'''<section class="hero reveal"><div class="chips"><span class="chip g">🧭 1.2 66卷速查总表</span><span class="chip">旧约 39 卷 · {nOT} 章</span><span class="chip">新约 27 卷 · {nNT} 章</span><span class="chip">10 类文体 · 卡片矩阵</span></div>
<h1>66 卷速查总表：<em>十类文体卡片一眼看全</em></h1>
<p class="lead">按<b class="k">十类文体</b>与<b class="k">救赎史主轴</b>重组为清爽卡片矩阵，随时按新旧约、文体或关键词秒筛；每张卡片精炼呈现<mark class="hy">核心主题 · 基督指向 · 圣约锚点 · 必背钥节</mark>，点击书卷直达 <a href="index.html">1.1 66卷书</a> 细读，点击经文即刻弹出全文。</p>
<div class="chips" style="margin-top:8px"><a class="btn on" href="#bm-matrix">🗂️ 66 卷卡片矩阵</a><a class="btn" href="#flow-66">🗺️ 十类主轴图</a><a class="btn" href="#rhymes">🧠 十类记忆口诀</a><a class="btn" href="index.html">📚 返回 1.1 66卷书</a></div></section>''']

    c.append(h2('flow-66','🗺️','十类文体与救赎主轴总览图'))
    c.append(mer('''flowchart LR
  subgraph OT["📜 旧约 39 卷 · 929 章（应许 · 预表 · 等候）"]
    direction TB
    L1["⚖️ 律法书 5 卷<br/>创—申 · 187章"]
    L2["🏛️ 历史书 12 卷<br/>书—斯 · 249章"]
    L3["🎼 诗歌智慧 5 卷<br/>伯—歌 · 243章"]
    L4["🔥 大先知 5 卷<br/>赛—但 · 183章"]
    L5["📯 小先知 12 卷<br/>何—玛 · 67章"]
    L1 --> L2 --> L4 & L5
    L2 -.约中敬拜智慧.-> L3
  end
  XC["✝️ 耶稣基督<br/>实体与成全（西2:17）"]
  subgraph NT["✝️ 新约 27 卷 · 260 章（应验 · 实体 · 差遣）"]
    direction TB
    N1["✝️ 福音书 4 卷<br/>太—约 · 89章"]
    N2["🕊️ 使徒行传 1 卷<br/>徒 · 28章"]
    N3["✉️ 保罗书信 13 卷<br/>罗—门 · 87章"]
    N4["📨 普通书信 8 卷<br/>来—犹 · 34章"]
    N5["👑 启示录 1 卷<br/>启 · 22章"]
    N1 --> N2 --> N3 & N4 --> N5
  end
  OT ==> XC ==> NT
  style XC fill:#3a2b12,stroke:#ffcb5c,color:#fff
  style L1 fill:#173a5a,stroke:#5ec8ff,color:#fff
  style L2 fill:#163d33,stroke:#3ee0a1,color:#fff
  style L3 fill:#2e1f4d,stroke:#b78cff,color:#fff
  style L4 fill:#4a1d2a,stroke:#ff6b6b,color:#fff
  style L5 fill:#3b2416,stroke:#ff9f43,color:#fff
  style N1 fill:#4a1d2a,stroke:#ff6b6b,color:#fff
  style N2 fill:#183a4a,stroke:#2dd4bf,color:#fff
  style N3 fill:#173a5a,stroke:#5ec8ff,color:#fff
  style N4 fill:#2e1f4d,stroke:#b78cff,color:#fff
  style N5 fill:#3a2b12,stroke:#ffcb5c,color:#fff''','旧约 39 卷与新约 27 卷在基督里合为一个救赎故事'))

    def _clean(s):
        return re.sub(r'\*\*|==|!!|\^\^|\[\[|\]\]|\{\{[^}]+\}\}|%%|@@|;;|__|\$\$|~~|\+\+','',s).strip()

    def _punch(s, n=36):
        t = _clean(s)
        t = re.split(r'[。；;]', t)[0].strip() or t
        return t if len(t)<=n else t[:n-1]+'…'

    def _tag_phrase(s):
        t = _clean(s)
        if '：' in t:
            h = t.split('：', 1)[0].strip()
            if 3 <= len(h) <= 10:
                return h
        t = re.split(r'[。；;，,]', t)[0].strip()
        return t if len(t)<=10 else t[:9]+'…'

    CAT_META = [
        ('law',  'ot', '神先以恩典立约拯救，再赐律法作约民感恩生活的规范。'),
        ('hist', 'ot', '从进迦南到被掳归回，以申命记与大卫之约为尺评判历史。'),
        ('poet', 'ot', '敬畏耶和华是智慧开端：约民在受苦、敬拜与日常中与神相交。'),
        ('majp', 'ot', '圣约检察官宣告审判与被掳，更指向受苦仆人与新约盼望。'),
        ('minp', 'ot', '十二先知横跨亚述、巴比伦与波斯三代：背约必审、余民蒙救。'),
        ('gosp', 'nt', '一位基督的四幅肖像：君王、仆人、人子、神子，受死复活成全应许。'),
        ('acts', 'nt', '升天基督藉圣灵与使徒，把福音从耶路撒冷推进到地极。'),
        ('paul', 'nt', '从因信称义、与基督联合到教会与圣洁生活，展开整全福音神学。'),
        ('gen',  'nt', '在逼迫、试炼与异端中持守至高大祭司基督、真道与圣洁之爱。'),
        ('rev',  'nt', '七组循环异象照亮教会世代：被杀羔羊得胜，新天新地必然降临。'),
    ]

    c.append(h2('bm-matrix','🗂️','66 卷十类文体卡片矩阵'))

    # Interactive filter & search bar
    pills = ['<button type="button" class="bm-pill on" data-bm-cat="all">✨ 全部十类</button>']
    for ck, testm, _ in CAT_META:
        cl, col, ic = CATS[ck]
        cnt = sum(1 for b in BOOKS if b['cat'] == ck)
        short_cl = cl.replace('书','').replace('智慧','').replace('教会历史','徒')
        pills.append(f'<button type="button" class="bm-pill" data-bm-cat="{ck}" data-bm-t="{testm}" style="--gc:{col}">{ic} {short_cl} <em>{cnt}</em></button>')

    c.append(f'''<div class="bm-bar" id="bmBar" role="region" aria-label="66卷书筛选与搜索">
  <div class="bm-top">
    <div class="bm-tabs" role="tablist" aria-label="按新旧约筛选">
      <button type="button" class="bm-tab on" data-bm-t="all" role="tab" aria-selected="true">全部 66</button>
      <button type="button" class="bm-tab" data-bm-t="ot" role="tab" aria-selected="false">📜 旧约 39</button>
      <button type="button" class="bm-tab" data-bm-t="nt" role="tab" aria-selected="false">✝️ 新约 27</button>
    </div>
    <div class="bm-sbox">
      <input id="bmQ" type="search" placeholder="🔍 搜书卷 / 基督 / 圣约 / 关键词…" aria-label="搜索66卷书">
      <span class="bm-cnt" id="bmCnt">66 / 66 卷</span>
    </div>
  </div>
  <div class="bm-pills" role="group" aria-label="按十类文体筛选">{"".join(pills)}</div>
</div>''')

    # 10 grouped genre sections with responsive 1/2/3-col card grids
    groups_html = []
    for ck, testm, essence in CAT_META:
        cl, col, ic = CATS[ck]
        gbks = [b for b in BOOKS if b['cat'] == ck]
        gch = sum(b['ch'] for b in gbks)
        cards = []
        for b in gbks:
            kv_txt, kv_ref = b['kv'][0] if b['kv'] else ('', '')
            kv_hook = _punch(kv_txt, 22) if kv_txt else ''
            xc_line = _punch(b['xc'], 36)
            cv_line = _punch(b['cov'], 36)
            theme_tag = _tag_phrase(b['one'])
            sblob = E(f"{b['n']} {b['name']} {cl} {_clean(b['one'])} {_clean(b['xc'])} {_clean(b['cov'])} {kv_ref} {kv_hook}".lower())
            cards.append(f'''<article class="bm-card" data-t="{testm}" data-cat="{ck}" data-s="{sblob}" style="--gc:{col}">
  <header class="bm-ch">
    <span class="bm-num">#{b["n"]:02d}</span>
    <a class="bm-name" href="index.html#b-{b["id"]}">{ic} {E(b["name"])}</a>
    <span class="bm-chp">{b["ch"]}章</span>
    <span class="bm-tag">{E(theme_tag)}</span>
  </header>
  <div class="bm-rows">
    <div class="bm-r"><span class="bm-rk bm-rk-xc">✝️ 基督</span><span class="bm-rv">{E(xc_line)}</span></div>
    <div class="bm-r"><span class="bm-rk bm-rk-cv">🤝 圣约</span><span class="bm-rv">{E(cv_line)}</span></div>
    <div class="bm-r"><span class="bm-rk bm-rk-kv">📖 钥节</span><span class="bm-rv"><span class="rf">{E(kv_ref)}</span>{(" · " + E(kv_hook)) if kv_hook else ""}</span></div>
  </div>
</article>''')
        groups_html.append(f'''<section class="bm-grp" data-t="{testm}" data-cat="{ck}" style="--gc:{col}">
  <div class="bm-gh">
    <div class="bm-gt"><h3>{ic} {cl}</h3><span class="bm-gmeta">{len(gbks)} 卷 · {gch} 章</span></div>
    <p class="bm-gdesc">{E(essence)}</p>
  </div>
  <div class="bm-grid">{"".join(cards)}</div>
</section>''')

    c.append('<div class="bm-wrap" id="bmWrap">' + ''.join(groups_html) + '<div class="bm-empty" id="bmEmpty" hidden>🔍 没有找到匹配的书卷，试试清空关键词或点击「全部 66」。</div></div>')

    c.append(h2('rhymes','🧠','十类文体记忆口诀与黄金锚点'))
    c.append('<div class="grid g2">'
      + co('mnc','<p class="mn"><span class="mnq">旧约 39 = 5 · 12 · 5 · 5 · 12</span><span class="mnx">律法 5（起·出·圣·数·重）→ 历史 12（书士得 撒撒王王代代 拉尼斯）→ 诗歌 5（苦·赞·智·虚·爱）→ 大先知 5（赛耶哀结但）→ 小先知 12（何珥摩俄拿弥，鸿哈番该亚玛）。</span></p>','📜 旧约 39 卷结构口诀')
      + co('mnc','<p class="mn"><span class="mnq">新约 27 = 4 · 1 · 13 · 8 · 1</span><span class="mnx">福音 4（君王·仆人·人子·神子）→ 徒 1（耶路撒冷到地极）→ 保罗 13（罗林林加，弗腓西，帖帖提提多门）→ 普通 8（来雅彼彼，约约约犹）→ 启 1（羔羊得胜，新天新地）。</span></p>','✝️ 新约 27 卷结构口诀')
      + '</div>')
    c.append(prov('<b>🧭 本页使用建议</b>：复习前先扫一遍 <b>十类文体一屏记忆地图</b>，再按新旧约或十类文体筛选卡片，聚焦每卷的「基督 · 圣约 · 钥节」；点任意书卷直达 <a href="index.html">1.1 66卷书</a> 展开 13 项逐卷细读，点任意经文即刻弹出全文。'))
    c.append(legend_box())
    return page('books-matrix.html','66卷速查总表',''.join(c))

def canon_guide():
    """1.3 正典与使用说明: moved homepage appendix (本书说明·分类速览·正典排列·使用方法·出处与图例)."""
    from v5extra import tldr
    nOT=sum(b['ch'] for b in BOOKS[:39]); nNT=sum(b['ch'] for b in BOOKS[39:])
    c=[f'''<section class="hero reveal" id="intro-notes"><div class="chips"><span class="chip g">📜 1.3 正典与使用说明</span><span class="chip">旧约 39 · 新约 27 · {nOT+nNT} 章</span><span class="chip">每卷 13 项 · 认信连接逐字</span></div>
<h1>66 卷正典与<em>研读使用说明</em></h1>
<p class="lead">“这经就是为我作见证的”（约5:39）。旧约＝<mark class="hy">应许、预表与等候</mark>，新约＝<mark class="hy">应验、实体与差遣</mark>（西2:17）。本页集中收纳 66 卷书的十类速览、希伯来正典排列（TaNaK）、逐卷卡片读法、标注图例与出处说明，让 <a href="index.html">1.1 66卷书</a> 保持纯粹专注。</p>
<div class="chips" style="margin-top:8px"><a class="btn on" href="index.html#ot">📜 旧约 39 卷</a><a class="btn" href="index.html#nt">✝️ 新约 27 卷</a><a class="btn" href="books-matrix.html">🧭 66卷速查总表</a><a class="btn" href="overview.html">🏠 全景总览</a></div></section>''']
    t = tldr('index.html') or ''
    if t: c.append(t)

    c.append(h2('cat10','🗂️','十类文体速览'))
    c.append(legend(list(CATS.keys()))+table(['分类','书卷','核心','口诀'],[
        ['⚖️ 律法书','创—申（5）','根基：创造、拣选、救赎、立约、律法','起·出·圣·数·重'],
        ['🏛️ 历史书','书—斯（12）','得地、王国、分裂、被掳、归回','书士得 撒撒王王代代 拉尼斯'],
        ['🎼 诗歌智慧书','伯—歌（5）','在约中受苦、敬拜、生活、相爱','苦·赞·智·虚·爱'],
        ['🔥 大先知书','赛—但（5）','审判与安慰、新约、神的国','赛耶哀结但'],
        ['📯 小先知书','何—玛（12）','背约控诉、耶和华的日子、余民','何珥摩俄拿弥，鸿哈番该亚玛'],
        ['✝️ 福音书','太—约（4）','基督是谁、做了什么','君王·仆人·人子·神子'],
        ['🕊️ 使徒行传','徒（1）','升天基督藉圣灵建立教会','耶路撒冷→犹太撒玛利亚→地极'],
        ['✉️ 保罗书信','罗—门（13）','福音的教义与生活','罗林林加，弗腓西，帖帖提提多门'],
        ['📨 普通书信','来—犹（8）','持守信心、真道与爱','来雅彼彼，约约约犹'],
        ['👑 启示录','启（1）','羔羊得胜，万有更新','七教会·七印·七号·七碗']
    ]))

    c.append(h2('tanak','📜','希伯来正典的排列（TaNaK）与正典认信'))
    c.append(note('📜 希伯来正典的排列（TaNaK）','<p>犹太人的圣经（24 卷，内容与新教 39 卷相同）分为：<span class="key">律法（Torah）</span>、<span class="key">先知（Nevi’im，含约书亚—列王纪“前先知”与以赛亚—小先知“后先知”）</span>、<span class="key">圣卷（Ketuvim，诗篇—历代志）</span>。耶稣说“摩西的律法、先知的书和诗篇”（路24:44），正对应这三部分；“从亚伯的血起，直到……撒迦利亚的血为止”（太23:35）则是从创世记到历代志（希伯来正典最后一卷）。</p>','vio'))
    c.append(bc(4))

    c.append(h2('how','🧭','如何使用逐卷卡片与标注系统'))
    c.append(HOW)
    c.append('<!--PK:cci--><!--PK:liu--><!--PK:cuv-->')
    c.append(prov('<b>📚 关于 1.1 66卷书的纯粹布局</b>：原首页底部的「本书说明 · 分类速览 · 正典排列 · 使用方法」与「出处与说明」已全部移入本页（1.3 正典与使用说明），方便随时查阅而不打断 66 卷正文研读。'))
    return page('canon-guide.html','正典与使用说明',''.join(c))

def stub(fn,anchor,title):
    return f'''<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><title>{title} → 66</title><meta name="viewport" content="width=device-width,initial-scale=1"><meta http-equiv="refresh" content="0;url=index.html#{anchor}"><link rel="canonical" href="index.html#{anchor}"><script>location.replace('index.html'+(location.hash&&location.hash.length>1?location.hash:'#{anchor}'))</script></head><body style="font-family:sans-serif;background:#0b1020;color:#eee;padding:40px"><p id="{anchor}">{title}已并入 <a href="index.html#{anchor}" style="color:#ffcb5c">66</a>（v8）。</p></body></html>'''
