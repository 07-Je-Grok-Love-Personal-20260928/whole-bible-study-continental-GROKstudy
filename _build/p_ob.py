"""v24: OverviewBible integration — overview-66.html (1.4), bible-authors.html (1.5), overview-visuals.html (8.4)."""
import json, os, re
from lib import *
from books import BOOKS, CATS

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, 'data')

OB_BOOKS = json.load(open(os.path.join(DATA, 'ob_books.json'), encoding='utf-8'))
OB_AUTHORS = json.load(open(os.path.join(DATA, 'ob_authors.json'), encoding='utf-8'))
OB_EXTRA = json.load(open(os.path.join(DATA, 'ob_extra.json'), encoding='utf-8'))
MM66 = json.load(open(os.path.join(DATA, 'mm66.json'), encoding='utf-8'))
GENRE_FILE = {g[0]: g[2] for g in MM66['genres']}

# Map book number (1..66) -> local book dict
BK_BY_N = {b['n']: b for b in BOOKS}
BK_BY_EN = {b['en'].lower(): b for b in BOOKS}
# Aliases for OverviewBible author book names
EN_ALIAS = {
    'song of solomon': 'sng', 'song of songs': 'sng', 'psalms': 'psa', 'psalm': 'psa',
    '1 & 2 chronicles': ['1ch', '2ch'], '1 & 2 samuel': ['1sa', '2sa'], '1 & 2 kings': ['1ki', '2ki'],
    'romans – philemon': ['rom', '1co', '2co', 'gal', 'eph', 'php', 'col', '1th', '2th', '1ti', '2ti', 'tit', 'phm'],
    'romans - philemon': ['rom', '1co', '2co', 'gal', 'eph', 'php', 'col', '1th', '2th', '1ti', '2ti', 'tit', 'phm'],
}
BK_BY_ID = {b['id']: b for b in BOOKS}

# Author Chinese metadata: num -> (zh_name, testament, role_key, role_label, reformed_anchor)
AUTHOR_META = {
    1: ('摩西', 'ot', 'prophet', '先知 · 律法中保', '旧约立约中保与救赎史奠基者，预表那位更大的先知基督（申18:15；来3:1-6）。'),
    2: ('以斯拉', 'ot', 'priest', '祭司 · 文士', '归回时期的敏捷文士，按圣约重新教导律法，借历代志显明大卫之约从未断绝（拉7:10）。'),
    3: ('尼希米', 'ot', 'leader', '省长 · 领袖', '祷告与行动并重的圣约领袖，重建耶路撒冷城墙与敬拜秩序（尼1:4-11）。'),
    4: ('大卫', 'ot', 'king', '君王 · 诗人', '合神心意的受膏君王与诗篇主要作者，大卫之约直接指向永恒君王基督（撒下7:12-16；诗2、诗22、诗110）。'),
    5: ('所罗门', 'ot', 'king', '君王 · 智慧人', '建造圣殿的和平之君，借箴言、传道书、雅歌教导敬畏耶和华是智慧的开端（箴1:7）。'),
    6: ('亚萨及其家族', 'ot', 'poet', '利未诗班 · 诗人', '圣殿敬拜诗班领袖，诗篇73–83深思义人受苦与神公义的圣约信实（诗73:25-26）。'),
    7: ('可拉后裔', 'ot', 'poet', '利未守门人 · 诗人', '蒙恩免于祖先审判的圣殿歌手，以渴慕锡安与神同在的诗篇闻名（诗42、诗46、诗84）。'),
    8: ('希幔', 'ot', 'poet', '利未歌唱者 · 诗人', '以斯拉人希幔在极深苦难中仍向拯救他的神呼求（诗88:1），显明改革宗哀歌的真实信心。'),
    9: ('以探', 'ot', 'poet', '智者 · 诗人', '诗篇89篇作者，在国破之时紧抓神向大卫所起不可更改的圣约誓言（诗89:3-4、34）。'),
    10: ('亚古珥', 'ot', 'poet', '智慧人', '箴言30章作者，在神全知全能前谦卑自省，宣告「神的言语句句都是炼净的」（箴30:5）。'),
    11: ('利慕伊勒王', 'ot', 'king', '君王 · 智慧人', '箴言31章记述其母的敬虔训诲，以才德妇人作敬畏耶和华之智慧的化身（箴31:30）。'),
    12: ('以赛亚', 'ot', 'prophet', '大先知', '「第五福音书」先知，最清晰预言童女怀孕生子（赛7:14）与代赎受苦仆人（赛53）。'),
    13: ('耶利米', 'ot', 'prophet', '大先知 · 祭司', '流泪先知，见证圣城陷落仍宣告神必立「新约」，将律法写在人心版上（耶31:31-34）。'),
    14: ('以西结', 'ot', 'prophet', '大先知 · 祭司', '被掳巴比伦的祭司先知，应许神赐新心新灵（结36:26-27）与枯骨复生之恩（结37）。'),
    15: ('但以理', 'ot', 'prophet', '先知 · 宰相', '外邦帝国中的忠心见证人，启示至高者在人国中掌权与人子永恒国度（但7:13-14）。'),
    16: ('何西阿', 'ot', 'prophet', '小先知', '以自身婚姻活演神对背约选民不离不弃的圣约之爱（何2:19-20、何11:8）。'),
    17: ('约珥', 'ot', 'prophet', '小先知', '从蝗灾指向耶和华的日子，预言五旬节圣灵浇灌凡有血气的（珥2:28-32；徒2:16-21）。'),
    18: ('阿摩司', 'ot', 'prophet', '小先知 · 牧人', '提哥亚牧人奉差控告北国虚伪敬拜，呼召「惟愿公平如大水滚滚」（摩5:24）并应许重建大卫倒塌的帐幕（摩9:11）。'),
    19: ('俄巴底亚', 'ot', 'prophet', '小先知', '旧约最短书卷作者，宣告骄傲欺压选民的以东必受审判，「国度就归耶和华了」（俄21）。'),
    20: ('约拿', 'ot', 'prophet', '小先知', '借尼尼微悔改显明神的主权怜悯远超狭隘民族主义，三日鱼腹预表基督受死复活（太12:40）。'),
    21: ('弥迦', 'ot', 'prophet', '小先知', '预言弥赛亚生于伯利恒（弥5:2），总结敬虔真义：行公义、好怜悯、存谦卑的心与神同行（弥6:8）。'),
    22: ('那鸿', 'ot', 'prophet', '小先知', '宣告残暴尼尼微必遭公义倾覆，安慰受压迫的余民：「耶和华本为善，在患难的日子为人的保障」（鸿1:7）。'),
    23: ('哈巴谷', 'ot', 'prophet', '小先知', '从困惑呼问走向信靠赞美，宣告宗教改革核心经文：「惟义人因信得生」（哈2:4；罗1:17）。'),
    24: ('西番雅', 'ot', 'prophet', '小先知', '宣告耶和华大日临近，却以神在选民中间因爱欢呼的温柔应许作结（番3:17）。'),
    25: ('哈该', 'ot', 'prophet', '归回先知', '激励归回余民优先重建圣殿，应许这殿后来的荣耀必大过先前的荣耀（该2:9）。'),
    26: ('撒迦利亚', 'ot', 'prophet', '归回先知 · 祭司', '以夜间异象与弥赛亚预言坚固百姓：谦卑骑驴进城（亚9:9）、被扎的牧人（亚12:10）与开泉洗罪（亚13:1）。'),
    27: ('玛拉基', 'ot', 'prophet', '旧约末位先知', '旧约压轴先知，责备敷衍敬拜并预言施洗约翰开路与公义日头升起（玛3:1、玛4:2）。'),
    28: ('马太（利未）', 'nt', 'apostle', '使徒 · 税吏', '蒙召税吏写成马太福音，高频引用旧约证明耶稣正是亚伯拉罕与大卫的后裔、应许的弥赛亚君王（太1:1、太28:18-20）。'),
    29: ('约翰·马可', 'nt', 'coworker', '使徒同工 · 福音作者', '巴拿巴表弟与彼得属灵儿子，节奏紧凑地见证耶稣是谦卑服事、舍命作多人的赎价之神的儿子（可10:45）。'),
    30: ('路加', 'nt', 'coworker', '医生 · 历史家', '外邦医生与保罗同工，以严谨史笔写成路加福音与使徒行传（占新约四分之一以上），展现救恩从耶路撒冷临到地极（路1:1-4；徒1:8）。'),
    31: ('使徒约翰', 'nt', 'apostle', '使徒 · 雷子', '主所爱的门徒，以福音书、三封书信与启示录见证道成肉身、神就是爱，以及羔羊得胜的新天新地（约1:14；启21:1-5）。'),
    32: ('使徒保罗', 'nt', 'apostle', '外邦使徒', '大马士革蒙恩归正的法利赛学者，执笔13封新约书信，系统阐明因信称义、与基督联合与教会圣约真理（罗3:21-26；弗1:3-14）。'),
    33: ('雅各（主的兄弟）', 'nt', 'leader', '耶路撒冷教会柱石', '复活后归信成为耶路撒冷教会领袖，强调真信心必生发顺服的果子，与保罗因信称义相辅相成（雅2:17-26）。'),
    34: ('使徒彼得', 'nt', 'apostle', '使徒 · 渔夫', '从三次不认主到牧养主羊的使徒，坚固分散寄居的圣徒仰望基督宝血与不能朽坏的基业（彼前1:3-9、彼前2:9）。'),
    35: ('犹大（主的兄弟）', 'nt', 'leader', '教会领袖 · 主的兄弟', '简短有力地劝勉圣徒「为从前一次交付圣徒的真道竭力争辩」，以荣耀颂高举保守圣徒到底的救主（犹3、犹24-25）。'),
}

ROLE_FILTERS = [
    ('all', '全部 35 位'),
    ('ot', '旧约作者 (27)'),
    ('nt', '新约作者 (8)'),
    ('prophet', '🔥 先知'),
    ('king', '👑 君王'),
    ('poet', '🎼 诗人·智者'),
    ('priest', '🕯️ 祭司·文士'),
    ('apostle', '✝️ 使徒'),
    ('coworker', '🕊️ 使徒同工'),
    ('leader', '🏛️ 领袖·柱石'),
]

def _book_links(en_list):
    out = []
    for raw in en_list:
        key = raw.strip().lower()
        if key in EN_ALIAS:
            val = EN_ALIAS[key]
            ids = val if isinstance(val, list) else [val]
            if key.startswith('romans'):
                out.append(f'<a class="ob-btag" href="index.html#bk-rom" title="罗马书至腓利门书（13卷）">罗马书–腓利门书 (13卷)</a>')
                continue
            for bid in ids:
                b = BK_BY_ID[bid]
                out.append(f'<a class="ob-btag" href="index.html#bk-{b["id"]}">{E(b["name"])}</a>')
        elif key in BK_BY_EN:
            b = BK_BY_EN[key]
            out.append(f'<a class="ob-btag" href="index.html#bk-{b["id"]}">{E(b["name"])}</a>')
        else:
            out.append(f'<span class="ob-btag">{E(raw)}</span>')
    return ''.join(out)

def build_overview_66():
    c = []
    c.append('<div class="hero"><h1><span class="ic">📖</span> 66卷一句话速览（双语图解）</h1>'
             '<p class="sub">完整保留 <b>OverviewBible</b> 原版英文一句话精要与 66 卷专属图标，配中文书卷核心与一键直达精读页 / 记忆地图。</p></div>')

    # Filter & search toolbar
    cat_btns = [
        '<button type="button" class="ob-fb on" data-f="all">全部 66 卷</button>',
        '<button type="button" class="ob-fb" data-f="ot">旧约 39 卷</button>',
        '<button type="button" class="ob-fb" data-f="nt">新约 27 卷</button>',
    ]
    for ck, (cname, ccol, cic) in CATS.items():
        cat_btns.append(f'<button type="button" class="ob-fb" data-f="cat-{ck}">{cic} {cname}</button>')

    c.append('<div class="ob-bar" data-ob-scope="books">'
             '<div class="ob-filters">' + ''.join(cat_btns) + '</div>'
             '<div class="ob-search-row">'
             '<input type="search" class="ob-search" placeholder="搜索书卷名、英文关键词或作者（如 Genesis / 救赎 / Moses）…" aria-label="搜索66卷一句话速览">'
             '<span class="ob-cnt">显示 <b>66</b> / 66 卷</span>'
             '</div></div>')

    # Group by OT / NT
    for t_key, t_id, t_ic, t_title, rng in [
        ('ot', 'ob-ot', '📜', '旧约 39 卷（Old Testament · 1–39）', range(1, 40)),
        ('nt', 'ob-nt', '✝️', '新约 27 卷（New Testament · 40–66）', range(40, 67)),
    ]:
        c.append(h2(t_id, t_ic, t_title))
        cards = []
        for b in OB_BOOKS:
            if b['num'] not in rng: continue
            lb = BK_BY_N[b['num']]
            ck = lb['cat']
            cname, ccol, cic = CATS[ck]
            mm_file = GENRE_FILE.get(ck, 'memory-maps.html')
            img_h = (f'<img class="ob-ic" src="{E(b["img"])}" alt="{E(b["en"])} icon" width="{b.get("w",150)}" height="{b.get("h",150)}" loading="lazy" decoding="async">'
                     if b.get('img') else '')
            au_h = f'<div class="ob-meta-row"><b>Author:</b> {E(b["author_en"])}</div>' if b.get('author_en') else ''
            ff_h = f'<div class="ob-fun"><b>Fun fact:</b> {E(b["fun_fact_en"])}</div>' if b.get('fun_fact_en') else ''
            s_text = f'{b["num"]} {lb["name"]} {b["en"]} {cname} {b["summary_en"]} {b.get("author_en","")} {lb["one"]}'.lower()
            cards.append(
                f'<article class="ob-bcard" data-t="{t_key}" data-cat="cat-{ck}" data-q="{E(s_text)}" style="--cc:{ccol}">'
                f'<div class="ob-btop">'
                f'<div class="ob-icw">{img_h}</div>'
                f'<div class="ob-bhd">'
                f'<div class="ob-bnum"><span class="ob-no">#{b["num"]:02d}</span><span class="ob-gbadge">{cic} {cname}</span><span class="ob-ch">{lb["ch"]}章</span></div>'
                f'<h3 class="ob-btitle">{E(lb["name"])} <small>{E(b["en"])}</small></h3>'
                f'</div></div>'
                f'<p class="ob-en">{E(b["summary_en"])}</p>'
                f'<p class="ob-zh"><b>中文对应：</b>{E(lb["one"])}</p>'
                f'{au_h}{ff_h}'
                f'<div class="ob-jumps">'
                f'<a href="index.html#bk-{lb["id"]}">📖 书卷精读 →</a>'
                f'<a href="{mm_file}#mm-{lb["id"]}">🗺️ 逐章记忆地图 →</a>'
                f'</div></article>'
            )
        c.append('<div class="ob-bgrid">' + ''.join(cards) + '</div>')

    c.append('<!--PV-->本页英文一句话精要、作者简介、趣闻与 66 卷书卷图标均采自 <a href="https://overviewbible.com/books-of-the-bible/" target="_blank" rel="noopener">OverviewBible — All 66 Books of the Bible in Easy, One-Sentence Summaries</a>（Jeffrey Kranz 编著，保留原始英文与原版书卷图标并本地化保存以保证稳定加载），并补充中文书卷对应与站内精读/记忆地图跳转。<!--/PV-->')
    return page('overview-66.html', '66卷一句话速览（双语图解）', ''.join(c))

def build_bible_authors():
    c = []
    c.append('<div class="hero"><h1><span class="ic">✍️</span> 35位圣经作者图谱（双语人物肖像）</h1>'
             '<p class="sub">完整保留 <b>OverviewBible</b> 原版英文人物传记与 35 位传统圣经作者肖像插画，辅以欧陆改革宗圣约导读与执笔书卷直达链接。</p></div>')

    # Top overview charts (click to zoom lightbox!)
    c.append(h2('au-charts', '🖼️', '全本圣经作者总览图（点击高清放大）'))
    c.append('<div class="ob-chart-pair">'
             '<figure class="ob-fig lb-trig" data-lb-src="assets/img/ob/authors/authors-whiteboard.webp" data-lb-title="Authors of the Bible — Whiteboard Overview（35位圣经作者手绘总览）">'
             '<img src="assets/img/ob/authors/authors-whiteboard.webp" alt="Authors of the Bible Whiteboard" width="1024" height="601" loading="lazy" decoding="async">'
             '<figcaption><b>圣经作者手绘总览图</b> · 点击放大查看 ↗</figcaption></figure>'
             '<figure class="ob-fig lb-trig" data-lb-src="assets/img/ob/authors/authors-chart.webp" data-lb-title="The Traditional Authors of the Bible Infographic（圣经传统作者全景信息长图）">'
             '<img src="assets/img/ob/authors/authors-chart.webp" alt="Authors of the Bible Infographic" width="1200" height="5892" loading="lazy" decoding="async" class="ob-tall-thumb">'
             '<figcaption><b>35位圣经传统作者全景长图</b> · 点击放大浏览完整长图 ↗</figcaption></figure>'
             '</div>')

    # Filter toolbar
    fbtns = ''.join(f'<button type="button" class="ob-fb{" on" if k=="all" else ""}" data-f="{k}">{lbl}</button>' for k, lbl in ROLE_FILTERS)
    c.append('<div class="ob-bar" data-ob-scope="authors">'
             '<div class="ob-filters">' + fbtns + '</div>'
             '<div class="ob-search-row">'
             '<input type="search" class="ob-search" placeholder="搜索作者中英文名、书卷或身份（如 Moses / 保罗 / 先知 / Psalms）…" aria-label="搜索35位圣经作者">'
             '<span class="ob-cnt">显示 <b>35</b> / 35 位作者</span>'
             '</div></div>')

    for t_key, t_id, t_ic, t_title, rng in [
        ('ot', 'au-ot', '📜', '旧约传统作者（1–27）', range(1, 28)),
        ('nt', 'au-nt', '✝️', '新约传统作者（28–35）', range(28, 36)),
    ]:
        c.append(h2(t_id, t_ic, t_title))
        cards = []
        for a in OB_AUTHORS:
            if a['num'] not in rng: continue
            zh, tk, rkey, rlbl, anchor = AUTHOR_META[a['num']]
            img_h = (f'<img class="ob-port" src="{E(a["img"])}" alt="{E(a["en"])} portrait" width="{a.get("w",210)}" height="{a.get("h",300)}" loading="lazy" decoding="async">'
                     if a.get('img') else '')
            paras_h = ''.join(f'<p class="ob-aen">{E(p)}</p>' for p in a['paras_en'])
            bks_h = _book_links(a['books_en'])
            qtxt = f'{a["num"]} {zh} {a["en"]} {rlbl} {" ".join(a["books_en"])} {" ".join(a["paras_en"])} {anchor}'.lower()
            cards.append(
                f'<article class="ob-acard" data-t="{tk}" data-role="{rkey}" data-q="{E(qtxt)}">'
                f'<div class="ob-atop">'
                f'<div class="ob-portw lb-trig" data-lb-src="{E(a.get("img",""))}" data-lb-title="#{a["num"]:02d} {E(zh)} ({E(a["en"])})">{img_h}</div>'
                f'<div class="ob-ahd">'
                f'<div class="ob-bnum"><span class="ob-no">#{a["num"]:02d}</span><span class="ob-gbadge">{E(rlbl)}</span></div>'
                f'<h3 class="ob-atitle">{E(zh)} <small>{E(a["en"])}</small></h3>'
                f'<div class="ob-abooks">{bks_h}</div>'
                f'<div class="ob-anchor"><b>改革宗导读：</b>{anchor}</div>'
                f'</div></div>'
                f'<div class="ob-abio">{paras_h}</div>'
                f'</article>'
            )
        c.append('<div class="ob-agrid">' + ''.join(cards) + '</div>')

    c.append('<!--PV-->本页 35 位传统圣经作者英文传记、人物插画肖像与作者总览信息图均采自 <a href="https://overviewbible.com/authors-who-wrote-bible/" target="_blank" rel="noopener">OverviewBible — Who Wrote the Bible? Meet the 35 (Traditional) Authors</a>（保留原始英文与人物肖像并本地化存储），并按欧陆改革宗圣约神学立场补充中文导读与站内 66 卷书直达链接。注：部分书卷（如约伯记、士师记、希伯来书等）作者传统虽有不同考证，正典权威仍唯独建立在圣灵默示之上（提后3:16；比利时信条第3–5条）。<!--/PV-->')
    return page('bible-authors.html', '35位圣经作者图谱（双语）', ''.join(c))

def build_overview_visuals():
    c = []
    c.append('<div class="hero"><h1><span class="ic">🎨</span> OverviewBible 精选图谱与圣经数据</h1>'
             '<p class="sub">精选挖掘 <b>OverviewBible</b> 站内最具教学价值的可视化图谱：旧约五大文体图标、新约手绘白板、以色列十二支派长图、66 卷英文圣经字数排行与圣经冷知识精选。</p></div>')

    # 1. OT 5 Divisions Icons
    c.append(h2('ov-otdiv', '⚖️', '旧约五大文体结构图标（Old Testament Divisions）'))
    ot_defs = [
        ('Law / Torah', '摩西五经（律法书）', '5卷 · 创–申', '创造、堕落、选民立约与献祭敬拜秩序。', 'mm-law.html'),
        ('History', '旧约历史书', '12卷 · 书–斯', '得地、士师、大卫王国兴衰、被掳与归回。', 'mm-history.html'),
        ('Poetry', '诗歌智慧书', '5卷 · 伯–歌', '苦难中的信靠、圣约敬拜与敬畏神的智慧。', 'mm-poetry.html'),
        ('Major Prophets', '大先知书', '5卷 · 赛–但', '篇幅宏大的圣约诉讼、受苦仆人与新约应许。', 'mm-major-prophets.html'),
        ('Minor Prophets', '小先知书', '12卷 · 何–玛', '十二先知同声呼召悔改并指向弥赛亚国度。', 'mm-minor-prophets.html'),
    ]
    div_cards = []
    for i, (en, zh, span, desc, href) in enumerate(ot_defs):
        im = OB_EXTRA['ot_divisions'][i] if i < len(OB_EXTRA['ot_divisions']) else None
        im_h = f'<img src="{E(im["img"])}" alt="{E(en)}" width="{im["w"]}" height="{im["h"]}" loading="lazy" decoding="async">' if im else ''
        div_cards.append(
            f'<a class="ob-divcard" href="{href}">'
            f'<div class="ob-divic">{im_h}</div>'
            f'<div><b>{E(zh)}</b> <small>{E(en)} · {span}</small><p>{E(desc)}</p></div></a>'
        )
    c.append('<div class="ob-divgrid">' + ''.join(div_cards) + '</div>')

    # 2. Featured Infographics Gallery (Click-to-zoom lightbox)
    c.append(h2('ov-gallery', '🖼️', 'OverviewBible 精选高清图谱（点击全屏放大）'))
    info_cards = []
    for inf in OB_EXTRA['infographics']:
        tall = ' ob-tall-thumb' if inf['h'] > inf['w'] * 2 else ''
        info_cards.append(
            f'<figure class="ob-fig lb-trig" data-lb-src="{E(inf["img"])}" data-lb-title="{E(inf["zh"])} — {E(inf["en"])}">'
            f'<img src="{E(inf["img"])}" alt="{E(inf["en"])}" width="{inf["w"]}" height="{inf["h"]}" loading="lazy" decoding="async" class="{tall.strip()}">'
            f'<figcaption><b>{E(inf["zh"])}</b><small>{E(inf["en"])} · 点击高清放大 ↗</small></figcaption></figure>'
        )
    c.append('<div class="ob-infogrid">' + ''.join(info_cards) + '</div>')

    # 3. 66-Book Word Count Table (from OverviewBible ESV/English word counts)
    c.append(h2('ov-wc', '📊', '圣经66卷篇幅与字数排行（OverviewBible Word Counts）'))
    wc_rows = OB_EXTRA.get('word_counts', [])
    if len(wc_rows) > 1:
        hdr = wc_rows[0]
        body_rows = wc_rows[1:]
        # Find max numeric word count for bar visualization
        nums = []
        for r in body_rows:
            v = int(re.sub(r'[^0-9]', '', r[1])) if len(r) > 1 and re.search(r'[0-9]', r[1]) else 0
            nums.append(v)
        max_w = max(nums) if nums else 1
        trows = []
        for idx, r in enumerate(body_rows):
            bk_en = r[0]
            lb = BK_BY_EN.get(bk_en.lower()) or BK_BY_EN.get(bk_en.lower().replace('song of songs', 'song of solomon'))
            zh_link = f'<a href="index.html#bk-{lb["id"]}"><b>{E(lb["name"])}</b></a> <small>{E(bk_en)}</small>' if lb else E(bk_en)
            wval = nums[idx]
            pct = round(wval * 100 / max_w, 1) if max_w else 0
            bar = f'<div class="ob-wbar"><span style="width:{pct}%"></span><b>{E(r[1])}</b></div>'
            rest = [E(x) for x in r[2:4]]
            trows.append([str(idx + 1), zh_link, bar] + rest)
        cols = ['#', '书卷（中英）', hdr[1] if len(hdr) > 1 else 'Word Count'] + hdr[2:4]
        c.append('<div class="tw"><table><thead><tr>' + ''.join(f'<th>{E(x)}</th>' for x in cols) + '</tr></thead><tbody>'
                 + ''.join('<tr>' + ''.join(f'<td>{cell}</td>' for cell in row) + '</tr>' for row in trows)
                 + '</tbody></table></div>')

    # 4. Curated Bilingual Bible Facts
    c.append(h2('ov-facts', '💡', 'OverviewBible 圣经知识精选（双语）'))
    facts = OB_EXTRA.get('facts', [])[:12]
    fcards = []
    for f in facts:
        fcards.append(f'<div class="ob-fcard"><h4>{E(f["h_en"])}</h4><p>{E(f["p_en"])}</p></div>')
    c.append('<div class="ob-fgrid">' + ''.join(fcards) + '</div>')

    c.append('<!--PV-->本页精选图谱、旧约五大文体图标、66卷字数统计与英文圣经知识均采自 <a href="https://overviewbible.com/" target="_blank" rel="noopener">OverviewBible</a>（包含 <a href="https://overviewbible.com/old-testament-books/" target="_blank" rel="noopener">Old Testament Books</a>、<a href="https://overviewbible.com/new-testament-books/" target="_blank" rel="noopener">New Testament Books</a>、<a href="https://overviewbible.com/12-tribes-israel/" target="_blank" rel="noopener">12 Tribes of Israel</a>、<a href="https://overviewbible.com/word-counts-books-of-bible/" target="_blank" rel="noopener">Word Counts of the Bible</a> 与 <a href="https://overviewbible.com/bible-facts/" target="_blank" rel="noopener">Bible Facts</a>），所有图像均已本地化保存并优化加载。<!--/PV-->')
    return page('overview-visuals.html', 'OverviewBible 精选图谱与圣经数据', ''.join(c))

def build_all():
    return {
        'overview-66.html': build_overview_66(),
        'bible-authors.html': build_bible_authors(),
        'overview-visuals.html': build_overview_visuals(),
    }
