"""v26: Bespoke inline SVG diagram generators for the 64 Bible Charts (theme-adaptive, WCAG AA in all 16 themes)."""
import math, html
E = html.escape

def _svg(w, h, body, title=''):
    aria = f' role="img" aria-label="{E(title)}"' if title else ''
    return (
        f'<svg class="c60-svg" viewBox="0 0 {w} {h}" width="100%" '
        f'preserveAspectRatio="xMidYMid meet" xmlns="http://www.w3.org/2000/svg"{aria}>'
        f'{body}</svg>'
    )

def _box(x, y, w, h, title, sub='', fill='var(--cv-blue-bg)', stroke='var(--cv-blue)', tc='var(--cv-ink)', rx=8, fs=12):
    t = (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="1.6"/>'
         f'<rect x="{x+1}" y="{y+1}" width="{max(0,w-2)}" height="3.2" rx="2" fill="{stroke}" opacity="0.72"/>')
    if sub:
        t += f'<text x="{x+w/2:.1f}" y="{y+h/2-5:.1f}" text-anchor="middle" font-size="{fs}" font-weight="700" fill="{tc}">{E(title)}</text>'
        t += f'<text x="{x+w/2:.1f}" y="{y+h/2+11:.1f}" text-anchor="middle" font-size="{max(9,fs-2)}" fill="var(--cv-muted)">{E(sub)}</text>'
    else:
        t += f'<text x="{x+w/2:.1f}" y="{y+h/2+4:.1f}" text-anchor="middle" font-size="{fs}" font-weight="700" fill="{tc}">{E(title)}</text>'
    return t

def _arrow_defs():
    return ('<defs>'
            '<marker id="c60arr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">'
            '<path d="M1,1 L9,5 L1,9 z" fill="var(--cv-gold)"/></marker>'
            '<marker id="c60arrb" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">'
            '<path d="M1,1 L9,5 L1,9 z" fill="var(--cv-blue)"/></marker>'
            '<marker id="c60arrr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">'
            '<path d="M1,1 L9,5 L1,9 z" fill="var(--cv-rose)"/></marker>'
            '</defs>')

# 01: 66-Book Bible Bookshelf SVG
def svg_bookshelf():
    ot = [
        ('律法 5', ['创','出','利','民','申'], 'var(--cv-gold-bg)', 'var(--cv-gold)'),
        ('历史 12', ['书','士','得','撒上','撒下','王上','王下','代上','代下','拉','尼','斯'], 'var(--cv-blue-bg)', 'var(--cv-blue)'),
        ('诗歌智慧 5', ['伯','诗','箴','传','歌'], 'var(--cv-green-bg)', 'var(--cv-green)'),
        ('大先知 5', ['赛','耶','哀','结','但'], 'var(--cv-rose-bg)', 'var(--cv-rose)'),
        ('小先知 12', ['何','珥','摩','俄','拿','弥','鸿','哈','番','该','亚','玛'], 'var(--cv-vio-bg)', 'var(--cv-vio)'),
    ]
    nt = [
        ('福音 4', ['太','可','路','约'], 'var(--cv-rose-bg)', 'var(--cv-rose)'),
        ('历史 1', ['徒'], 'var(--cv-blue-bg)', 'var(--cv-blue)'),
        ('保罗书信 13', ['罗','林前','林后','加','弗','腓','西','帖前','帖后','提前','提后','多','门'], 'var(--cv-teal-bg)', 'var(--cv-teal)'),
        ('普通书信 8', ['来','雅','彼前','彼后','约一','约二','约三','犹'], 'var(--cv-gold-bg)', 'var(--cv-gold)'),
        ('启示 1', ['启'], 'var(--cv-vio-bg)', 'var(--cv-vio)'),
    ]
    b = ['<text x="16" y="22" font-size="13" font-weight="800" fill="var(--cv-gold)">旧约 39 卷 · 应许与预表</text>']
    def draw_row(groups, y0):
        out = []
        x = 14
        for label, books, bg, st in groups:
            bw = 17.5 if len(books) > 8 else 21
            gw = len(books) * bw + 8
            if x + gw > 630:
                x = 14; y0 += 72
            out.append(f'<rect x="{x}" y="{y0}" width="{gw}" height="58" rx="7" fill="{bg}" stroke="{st}" stroke-width="1.3"/>')
            out.append(f'<text x="{x+gw/2:.1f}" y="{y0+13}" text-anchor="middle" font-size="10" font-weight="700" fill="{st}">{label}</text>')
            for i, bk in enumerate(books):
                bx = x + 4 + i * bw
                out.append(f'<rect x="{bx:.1f}" y="{y0+18}" width="{bw-2:.1f}" height="35" rx="3" fill="var(--cv-card)" stroke="{st}" stroke-width="0.9"/>')
                if len(bk) == 1:
                    out.append(f'<text x="{bx+(bw-2)/2:.1f}" y="{y0+40}" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--cv-ink)">{bk}</text>')
                else:
                    out.append(f'<text x="{bx+(bw-2)/2:.1f}" y="{y0+32}" text-anchor="middle" font-size="8.5" font-weight="700" fill="var(--cv-ink)">{bk[0]}</text>')
                    out.append(f'<text x="{bx+(bw-2)/2:.1f}" y="{y0+45}" text-anchor="middle" font-size="8.5" font-weight="700" fill="var(--cv-ink)">{bk[1]}</text>')
            x += gw + 8
        return ''.join(out), y0 + 72
    r1, ny = draw_row(ot, 30)
    b.append(r1)
    b.append(f'<text x="16" y="{ny+8}" font-size="13" font-weight="800" fill="var(--cv-rose)">新约 27 卷 · 成就与成全</text>')
    r2, fy = draw_row(nt, ny + 16)
    b.append(r2)
    return _svg(640, fy + 6, ''.join(b), '圣经66卷分类书架图')

# 03: Bible History vs Chinese Dynasties Timeline SVG
def svg_china_timeline():
    eras = [
        ('前4000+', '创造·洪水', '三皇五帝', 'var(--cv-gold)'),
        ('前2091', '亚伯拉罕', '夏朝初立', 'var(--cv-blue)'),
        ('前1446', '出埃及', '商朝中叶', 'var(--cv-teal)'),
        ('前1010', '大卫·所罗门', '西周初年', 'var(--cv-green)'),
        ('前722/586', '南北国被掳', '春秋时期', 'var(--cv-rose)'),
        ('前538', '波斯归回', '孔子时代', 'var(--cv-vio)'),
        ('前400–4', '两约之间', '战国·秦·西汉', 'var(--cv-muted)'),
        ('AD 1–95', '基督与教会', '西汉末·东汉', 'var(--cv-gold)'),
    ]
    b = [_arrow_defs()]
    b.append('<text x="16" y="20" font-size="11.5" font-weight="800" fill="var(--cv-blue)">▲ 圣经救赎史坐标</text>')
    b.append('<text x="16" y="198" font-size="11.5" font-weight="800" fill="var(--cv-gold)">▼ 中国历史朝代对照</text>')
    b.append('<line x1="20" y1="108" x2="622" y2="108" stroke="var(--cv-gold)" stroke-width="2.5" marker-end="url(#c60arr)"/>')
    for i, (yr, bib, chn, col) in enumerate(eras):
        cx = 52 + i * 74
        b.append(f'<circle cx="{cx}" cy="108" r="6" fill="{col}" stroke="var(--cv-card)" stroke-width="2"/>')
        b.append(f'<text x="{cx}" y="95" text-anchor="middle" font-size="9.5" font-weight="800" fill="{col}">{yr}</text>')
        b.append(f'<rect x="{cx-33}" y="30" width="66" height="46" rx="7" fill="var(--cv-card)" stroke="{col}" stroke-width="1.3"/>')
        b.append(f'<text x="{cx}" y="57" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--cv-ink)">{bib}</text>')
        b.append(f'<line x1="{cx}" y1="76" x2="{cx}" y2="100" stroke="{col}" stroke-dasharray="3,2"/>')
        b.append(f'<rect x="{cx-33}" y="128" width="66" height="44" rx="7" fill="var(--cv-soft)" stroke="var(--cv-bd)" stroke-width="1.2"/>')
        b.append(f'<text x="{cx}" y="154" text-anchor="middle" font-size="10" font-weight="700" fill="var(--cv-ink)">{chn}</text>')
        b.append(f'<line x1="{cx}" y1="114" x2="{cx}" y2="128" stroke="var(--cv-bd)" stroke-dasharray="3,2"/>')
    return _svg(640, 210, ''.join(b), '圣经历史时间线与中国朝代对照')

# 04: Covenant Redemptive Arc SVG
def svg_covenant_arc():
    nodes = [
        (58, 138, '原始福音', '创3:15', 'var(--cv-rose)'),
        (162, 108, '挪亚之约', '普遍保存·虹', 'var(--cv-teal)'),
        (268, 84, '亚伯拉罕之约', '后裔·地·祝福', 'var(--cv-blue)'),
        (376, 68, '西奈摩西之约', '律法·会幕·献祭', 'var(--cv-gold)'),
        (482, 54, '大卫之约', '永恒国度君王', 'var(--cv-vio)'),
        (586, 40, '基督新约', '宝血成全·圣灵', 'var(--cv-green)'),
    ]
    b = [_arrow_defs()]
    b.append('<path d="M58,138 Q320,76 586,40" fill="none" stroke="var(--cv-gold)" stroke-width="3" stroke-dasharray="6,4" marker-end="url(#c60arr)"/>')
    b.append('<text x="320" y="182" text-anchor="middle" font-size="11.5" font-weight="800" fill="var(--cv-gold)">同一个「恩典之约」在不同救赎时代的渐进展开 · 全部汇聚于耶稣基督</text>')
    for x, y, t, s, col in nodes:
        b.append(f'<circle cx="{x}" cy="{y}" r="8" fill="{col}" stroke="var(--cv-card)" stroke-width="2"/>')
        by = y - 34 if y > 70 else y + 16
        b.append(f'<rect x="{x-48}" y="{by}" width="96" height="36" rx="7" fill="var(--cv-card)" stroke="{col}" stroke-width="1.4"/>')
        b.append(f'<text x="{x}" y="{by+15}" text-anchor="middle" font-size="10.5" font-weight="800" fill="{col}">{t}</text>')
        b.append(f'<text x="{x}" y="{by+29}" text-anchor="middle" font-size="9" fill="var(--cv-muted)">{s}</text>')
    return _svg(640, 196, ''.join(b), '圣约救赎史脉络图')

# 06 (Bonus): Reformed Three Covenants Architecture SVG
def svg_three_covenants():
    b = [_arrow_defs()]
    b.append(_box(150, 12, 340, 48, '永恒 · 救赎之约（Pactum Salutis）', '圣父拣选托付 · 圣子甘愿作中保 · 圣灵施行救恩（弗1:3-14）', 'var(--cv-vio-bg)', 'var(--cv-vio)', 'var(--cv-vio)', 10, 12.5))
    b.append('<line x1="250" y1="60" x2="165" y2="96" stroke="var(--cv-rose)" stroke-width="2" marker-end="url(#c60arrr)"/>')
    b.append('<line x1="390" y1="60" x2="475" y2="96" stroke="var(--cv-blue)" stroke-width="2" marker-end="url(#c60arrb)"/>')
    b.append(_box(22, 98, 276, 86, '行为之约（与始祖亚当）', '条件：完全顺服｜记号：生命树｜背约：全人类陷罪死（罗5:12）', 'var(--cv-rose-bg)', 'var(--cv-rose)', 'var(--cv-rose)', 10, 12))
    b.append(_box(342, 98, 276, 86, '恩典之约（在末后亚当基督里）', '条件：唯独信心｜记号：洗礼·圣餐｜成全：称义与永生（罗5:19）', 'var(--cv-green-bg)', 'var(--cv-green)', 'var(--cv-green)', 10, 12))
    b.append('<line x1="298" y1="141" x2="340" y2="141" stroke="var(--cv-gold)" stroke-width="2.5" marker-end="url(#c60arr)"/>')
    b.append('<text x="319" y="133" text-anchor="middle" font-size="9.5" font-weight="800" fill="var(--cv-gold)">基督成全</text>')
    return _svg(640, 198, ''.join(b), '欧陆改革宗三约神学总图')

# 07: Why Study Bible Concentric SVG
def svg_study_rings():
    rings = [
        (88, 'var(--cv-gold-bg)', 'var(--cv-gold)', '4. 默想顺服 · 荣耀真神'),
        (68, 'var(--cv-green-bg)', 'var(--cv-green)', '3. 圣约整合 · 指向基督'),
        (48, 'var(--cv-blue-bg)', 'var(--cv-blue)', '2. 历史文法 · 按正意分解'),
        (28, 'var(--cv-rose-bg)', 'var(--cv-rose)', '1. 细心观察'),
    ]
    b = []
    for r, bg, st, _ in rings:
        b.append(f'<circle cx="150" cy="100" r="{r}" fill="{bg}" stroke="{st}" stroke-width="1.8"/>')
    b.append('<text x="150" y="104" text-anchor="middle" font-size="10.5" font-weight="800" fill="var(--cv-rose)">圣经原文</text>')
    steps = [
        ('① 观察（看清写了什么）', '词句、结构、体裁、重复词与上下文', 'var(--cv-rose)'),
        ('② 解释（明白原初意义）', '历史背景、圣约语境、以经解经', 'var(--cv-blue)'),
        ('③ 整合（看见基督中心）', '救赎史定位、预表与应验（路24:27）', 'var(--cv-green)'),
        ('④ 默想与顺服（生命回应）', '倚靠圣灵光照、信靠敬拜与遵行（诗119:18）', 'var(--cv-gold)'),
    ]
    for i, (t, s, col) in enumerate(steps):
        y = 14 + i * 44
        b.append(_box(268, y, 356, 36, t, s, 'var(--cv-card)', col, col, 8, 11))
    return _svg(640, 200, ''.join(b), '圣经研读分析与默想四层图')

# 09: Abraham Family Tree SVG
def svg_abraham_tree():
    b = [_arrow_defs()]
    b.append(_box(235, 8, 170, 34, '亚伯拉罕 · 撒拉', '应许之约起点（创12）', 'var(--cv-gold-bg)', 'var(--cv-gold)', 'var(--cv-gold)', 8, 11.5))
    b.append('<path d="M275,42 L115,66 M365,42 L385,66" stroke="var(--cv-muted)" stroke-width="1.5"/>')
    b.append(_box(36, 66, 158, 34, '以实玛利（夏甲）', '阿拉伯诸族', 'var(--cv-soft)', 'var(--cv-bd)', 'var(--cv-muted)', 7, 10.5))
    b.append(_box(295, 66, 180, 34, '以撒 · 利百加', '应许之子（创21）', 'var(--cv-blue-bg)', 'var(--cv-blue)', 'var(--cv-blue)', 8, 11.5))
    b.append('<path d="M340,100 L150,124 M425,100 L435,124" stroke="var(--cv-muted)" stroke-width="1.5"/>')
    b.append(_box(72, 124, 150, 32, '以扫（以东族）', '轻看长子名分', 'var(--cv-soft)', 'var(--cv-bd)', 'var(--cv-muted)', 7, 10.5))
    b.append(_box(335, 124, 200, 32, '雅各（以色列）→ 十二支派', '主权拣选（罗9:11-13）', 'var(--cv-green-bg)', 'var(--cv-green)', 'var(--cv-green)', 8, 11))
    wives = [
        ('利亚 6子', '流便·西缅·利未·犹大(弥赛亚)·以萨迦·西布伦', 'var(--cv-rose)'),
        ('拉结 2子', '约瑟（以法莲·玛拿西）·便雅悯', 'var(--cv-blue)'),
        ('辟拉/悉帕 4子', '但·拿弗他利 · 迦得·亚设', 'var(--cv-teal)'),
    ]
    for i, (w, sons, col) in enumerate(wives):
        x = 16 + i * 206
        b.append(f'<rect x="{x}" y="172" width="196" height="46" rx="7" fill="var(--cv-card)" stroke="{col}" stroke-width="1.3"/>')
        b.append(f'<text x="{x+98}" y="189" text-anchor="middle" font-size="10.5" font-weight="800" fill="{col}">{w}</text>')
        b.append(f'<text x="{x+98}" y="206" text-anchor="middle" font-size="9" fill="var(--cv-ink)">{sons}</text>')
    return _svg(640, 226, ''.join(b), '亚伯拉罕家族史谱系图')

# 11: Exodus Route Map SVG
def svg_exodus_route():
    b = [_arrow_defs()]
    # Sea & land backdrop
    b.append('<rect x="10" y="10" width="620" height="196" rx="12" fill="var(--cv-soft)" stroke="var(--cv-bd)"/>')
    b.append('<path d="M10,10 L350,10 L330,45 L210,55 L110,48 L10,58 Z" fill="var(--cv-blue-bg)" opacity="0.85"/>')
    b.append('<text x="165" y="34" text-anchor="middle" font-size="11" font-weight="700" fill="var(--cv-blue)">地中海（大海）</text>')
    b.append('<path d="M175,90 L225,180 L250,180 L215,96 L285,180 L306,180 L250,100 Z" fill="var(--cv-blue-bg)" opacity="0.85"/>')
    b.append('<text x="242" y="170" text-anchor="middle" font-size="10" font-weight="700" fill="var(--cv-blue)">红海</text>')
    # Route polyline
    pts = [(75,92,'① 兰塞/歌珊'), (188,104,'② 过红海'), (262,158,'③ 西奈山领约'), (346,112,'④ 加低斯巴尼亚'), (448,142,'⑤ 旷野40年绕行'), (510,96,'⑥ 摩押/尼波山'), (564,68,'⑦ 过约旦·耶利哥')]
    path_d = 'M' + ' L'.join(f'{x},{y}' for x,y,_ in pts)
    b.append(f'<path d="{path_d}" fill="none" stroke="var(--cv-rose)" stroke-width="2.6" stroke-dasharray="6,3" marker-end="url(#c60arrr)"/>')
    for i, (x, y, lab) in enumerate(pts):
        b.append(f'<circle cx="{x}" cy="{y}" r="5.5" fill="var(--cv-rose)" stroke="var(--cv-card)" stroke-width="2"/>')
        dy = -12 if i in (0, 1, 3, 6) else 18
        b.append(f'<text x="{x}" y="{y+dy}" text-anchor="middle" font-size="10" font-weight="800" fill="var(--cv-ink)">{lab}</text>')
    return _svg(640, 216, ''.join(b), '以色列人出埃及与进入迦南路线图')

# 12: Ten Commandments Twin Stone Tablets SVG
def svg_ten_commandments():
    b = []
    # Tablet 1
    b.append('<path d="M24,52 Q24,14 155,14 Q286,14 286,52 L286,216 L24,216 Z" fill="var(--cv-blue-bg)" stroke="var(--cv-blue)" stroke-width="2"/>')
    b.append('<text x="155" y="42" text-anchor="middle" font-size="13" font-weight="800" fill="var(--cv-blue)">第一块法版 · 爱神（1–4诫）</text>')
    t1 = ['一、不可有别的神', '二、不可雕刻跪拜偶像', '三、不可妄称耶和华的名', '四、当记念安息日守为圣日']
    for i, line in enumerate(t1):
        b.append(f'<text x="46" y="{78+i*32}" font-size="11.5" font-weight="700" fill="var(--cv-ink)">{line}</text>')
    # Tablet 2
    b.append('<path d="M326,52 Q326,14 471,14 Q616,14 616,52 L616,216 L326,216 Z" fill="var(--cv-gold-bg)" stroke="var(--cv-gold)" stroke-width="2"/>')
    b.append('<text x="471" y="42" text-anchor="middle" font-size="13" font-weight="800" fill="var(--cv-gold)">第二块法版 · 爱人（5–10诫）</text>')
    t2 = ['五、当孝敬父母', '六、不可杀人', '七、不可奸淫', '八、不可偷盗', '九、不可作假见证陷害人', '十、不可贪恋人的房屋一切']
    for i, line in enumerate(t2):
        b.append(f'<text x="348" y="{72+i*24}" font-size="11.2" font-weight="700" fill="var(--cv-ink)">{line}</text>')
    return _svg(640, 226, ''.join(b), '十诫双法版图解')

# 13: Two Wilderness Censuses Paired Bar Chart SVG
def svg_two_censuses():
    tribes = [
        ('犹大', 74600, 76500), ('但', 62700, 64400), ('以萨迦', 54400, 64300),
        ('西布伦', 57400, 60500), ('亚设', 41500, 53400), ('玛拿西', 32200, 52700),
        ('便雅悯', 35400, 45600), ('拿弗他利', 53400, 45400), ('流便', 46500, 43730),
        ('迦得', 45650, 40500), ('以法莲', 40500, 32500), ('西缅', 59300, 22200),
    ]
    b = [
        '<text x="16" y="18" font-size="11" font-weight="800" fill="var(--cv-blue)">■ 民1 第一次数点：603,550</text>',
        '<text x="230" y="18" font-size="11" font-weight="800" fill="var(--cv-green)">■ 民26 第二次数点：601,730（-1,820）</text>',
    ]
    for i, (tr, c1, c2) in enumerate(tribes):
        col = 0 if i < 6 else 1
        row = i % 6
        x0 = 14 + col * 314
        y = 32 + row * 31
        w1 = c1 / 80000 * 195
        w2 = c2 / 80000 * 195
        b.append(f'<text x="{x0+44}" y="{y+15}" text-anchor="end" font-size="10.5" font-weight="700" fill="var(--cv-ink)">{tr}</text>')
        b.append(f'<rect x="{x0+50}" y="{y+2}" width="{w1:.1f}" height="9" rx="3" fill="var(--cv-blue)" opacity="0.85"/>')
        b.append(f'<rect x="{x0+50}" y="{y+13}" width="{w2:.1f}" height="9" rx="3" fill="var(--cv-green)" opacity="0.9"/>')
        diff = c2 - c1
        dcol = 'var(--cv-green)' if diff >= 0 else 'var(--cv-rose)'
        sign = '+' if diff >= 0 else ''
        b.append(f'<text x="{x0+54+max(w1,w2):.1f}" y="{y+16}" font-size="9.2" font-weight="700" fill="{dcol}">{sign}{diff//1000}k</text>')
    return _svg(640, 224, ''.join(b), '旷野两次人口数点对照条形图')

# 15: 12 Tribes of Canaan Map SVG
def svg_canaan_tribes():
    b = []
    b.append('<rect x="10" y="10" width="620" height="230" rx="12" fill="var(--cv-soft)" stroke="var(--cv-bd)"/>')
    # Mediterranean
    b.append('<path d="M10,10 L190,10 L165,95 L130,185 L85,240 L10,240 Z" fill="var(--cv-blue-bg)"/>')
    b.append('<text x="72" y="128" text-anchor="middle" font-size="12" font-weight="800" fill="var(--cv-blue)">地中海</text>')
    # Jordan river & seas
    b.append('<ellipse cx="362" cy="52" rx="14" ry="18" fill="var(--cv-blue)" opacity="0.7"/>')
    b.append('<line x1="362" y1="70" x2="362" y2="152" stroke="var(--cv-blue)" stroke-width="3"/>')
    b.append('<ellipse cx="362" cy="186" rx="16" ry="34" fill="var(--cv-blue)" opacity="0.7"/>')
    b.append('<text x="362" y="190" text-anchor="middle" font-size="9" font-weight="700" fill="#fff">死海</text>')
    # West tribes
    west = [
        (215, 22, 62, 26, '亚设', 'var(--cv-teal-bg)', 'var(--cv-teal)'),
        (285, 22, 62, 26, '拿弗他利', 'var(--cv-blue-bg)', 'var(--cv-blue)'),
        (228, 54, 58, 24, '西布伦', 'var(--cv-green-bg)', 'var(--cv-green)'),
        (292, 54, 56, 24, '以萨迦', 'var(--cv-gold-bg)', 'var(--cv-gold)'),
        (206, 84, 140, 28, '玛拿西（西半）', 'var(--cv-vio-bg)', 'var(--cv-vio)'),
        (202, 117, 144, 26, '以法莲 · 但', 'var(--cv-blue-bg)', 'var(--cv-blue)'),
        (235, 148, 108, 22, '便雅悯（耶路撒冷）', 'var(--cv-rose-bg)', 'var(--cv-rose)'),
        (162, 175, 180, 32, '犹大（君王支派）', 'var(--cv-gold-bg)', 'var(--cv-gold)'),
        (158, 212, 120, 22, '西缅', 'var(--cv-teal-bg)', 'var(--cv-teal)'),
    ]
    east = [
        (390, 26, 215, 52, '东玛拿西半支派（巴珊）', 'var(--cv-vio-bg)', 'var(--cv-vio)'),
        (390, 86, 215, 48, '迦得支派（基列）', 'var(--cv-green-bg)', 'var(--cv-green)'),
        (390, 142, 215, 52, '流便支派（亚嫩河北）', 'var(--cv-blue-bg)', 'var(--cv-blue)'),
    ]
    for x, y, w, h, name, bg, st in west + east:
        b.append(_box(x, y, w, h, name, '', bg, st, 'var(--cv-ink)', 6, 10))
    b.append('<text x="498" y="218" text-anchor="middle" font-size="10" font-weight="700" fill="var(--cv-gold)">★ 利未支派分得 48 座城（含 6 座逃城）</text>')
    return _svg(640, 250, ''.join(b), '迦南地十二支派分地分布图')

# 16: Wilderness Tabernacle Floorplan SVG
def svg_tabernacle():
    b = [_arrow_defs()]
    # Outer Court
    b.append('<rect x="18" y="22" width="604" height="176" rx="10" fill="var(--cv-soft)" stroke="var(--cv-gold)" stroke-width="2" stroke-dasharray="6,3"/>')
    b.append('<text x="320" y="16" text-anchor="middle" font-size="11" font-weight="800" fill="var(--cv-gold)">外院（100×50 肘）· 东门进 → 西向至圣所</text>')
    # East Gate
    b.append('<rect x="614" y="76" width="14" height="68" rx="4" fill="var(--cv-blue)"/>')
    b.append('<text x="606" y="114" text-anchor="end" font-size="10" font-weight="800" fill="var(--cv-blue)">东门</text>')
    # Bronze Altar & Laver
    b.append(_box(478, 76, 100, 68, '铜祭坛', '十架代赎', 'var(--cv-rose-bg)', 'var(--cv-rose)', 'var(--cv-rose)', 8, 11))
    b.append('<circle cx="416" cy="110" r="30" fill="var(--cv-teal-bg)" stroke="var(--cv-teal)" stroke-width="1.8"/>')
    b.append('<text x="416" y="108" text-anchor="middle" font-size="10.5" font-weight="800" fill="var(--cv-teal)">洗濯盆</text>')
    b.append('<text x="416" y="122" text-anchor="middle" font-size="9" fill="var(--cv-muted)">真道洁净</text>')
    # Tent of Meeting
    b.append('<rect x="44" y="46" width="318" height="128" rx="8" fill="var(--cv-card)" stroke="var(--cv-gold)" stroke-width="2.2"/>')
    # Veil
    b.append('<line x1="164" y1="46" x2="164" y2="174" stroke="var(--cv-vio)" stroke-width="3" stroke-dasharray="4,3"/>')
    b.append('<text x="164" y="190" text-anchor="middle" font-size="9.5" font-weight="800" fill="var(--cv-vio)">幔子（基督身体裂开）</text>')
    # Most Holy Place
    b.append('<rect x="52" y="54" width="104" height="112" rx="6" fill="var(--cv-gold-bg)"/>')
    b.append(_box(64, 78, 80, 64, '约柜·施恩座', '至圣所·神同在', 'var(--cv-card)', 'var(--cv-gold)', 'var(--cv-gold)', 7, 10.5))
    # Holy Place furniture
    b.append(_box(180, 56, 78, 34, '香坛', '基督代求', 'var(--cv-vio-bg)', 'var(--cv-vio)', 'var(--cv-vio)', 6, 10))
    b.append(_box(266, 56, 84, 34, '陈设饼桌', '生命之粮', 'var(--cv-blue-bg)', 'var(--cv-blue)', 'var(--cv-blue)', 6, 10))
    b.append(_box(266, 130, 84, 34, '金灯台', '世界的光', 'var(--cv-gold-bg)', 'var(--cv-gold)', 'var(--cv-gold)', 6, 10))
    b.append('<text x="262" y="114" text-anchor="middle" font-size="10.5" font-weight="800" fill="var(--cv-muted)">圣所（20×10 肘）</text>')
    return _svg(640, 206, ''.join(b), '旷野会幕与院子平面结构图')

# 17: 12 Tribes Encampment Compass SVG
def svg_camp_order():
    b = []
    # Center Tabernacle
    b.append(_box(240, 82, 160, 56, '会幕（神居中间）', '利未人四面环绕看守', 'var(--cv-gold-bg)', 'var(--cv-gold)', 'var(--cv-gold)', 10, 11.5))
    # Inner Levites
    b.append('<text x="320" y="75" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--cv-vio)">北：米拉利</text>')
    b.append('<text x="320" y="152" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--cv-vio)">南：哥辖</text>')
    b.append('<text x="232" y="114" text-anchor="end" font-size="9.5" font-weight="700" fill="var(--cv-vio)">西：革顺</text>')
    b.append('<text x="408" y="114" text-anchor="start" font-size="9.5" font-weight="700" fill="var(--cv-vio)">东：摩西·亚伦</text>')
    # 4 Outer Camps
    b.append(_box(195, 10, 250, 48, '北营 · 但纛（157,600）', '但 · 亚设 · 拿弗他利', 'var(--cv-teal-bg)', 'var(--cv-teal)', 'var(--cv-teal)', 8, 11))
    b.append(_box(195, 166, 250, 48, '南营 · 流便纛（151,450）', '流便 · 西缅 · 迦得', 'var(--cv-blue-bg)', 'var(--cv-blue)', 'var(--cv-blue)', 8, 11))
    b.append(_box(12, 74, 156, 72, '西营 · 以法莲纛', '以法莲·玛拿西·便雅悯 (108,100)', 'var(--cv-green-bg)', 'var(--cv-green)', 'var(--cv-green)', 8, 10.5))
    b.append(_box(472, 74, 156, 72, '东营 · 犹大纛（首营）', '犹大·以萨迦·西布伦 (186,400)', 'var(--cv-rose-bg)', 'var(--cv-rose)', 'var(--cv-rose)', 8, 10.5))
    return _svg(640, 224, ''.join(b), '以色列十二支派围绕会幕安营次序图')

# 18: 12 Tribes Marching Order SVG
def svg_march_order():
    steps = [
        ('1. 约柜前行', '云柱火柱开路', 'var(--cv-gold-bg)', 'var(--cv-gold)'),
        ('2. 犹大营', '犹大·以萨迦·西布伦', 'var(--cv-rose-bg)', 'var(--cv-rose)'),
        ('3. 抬帐幕', '革顺·米拉利(车)', 'var(--cv-vio-bg)', 'var(--cv-vio)'),
        ('4. 流便营', '流便·西缅·迦得', 'var(--cv-blue-bg)', 'var(--cv-blue)'),
        ('5. 抬圣物', '哥辖肩扛圣具', 'var(--cv-vio-bg)', 'var(--cv-vio)'),
        ('6. 以法莲营', '以法莲·玛拿西·便雅悯', 'var(--cv-green-bg)', 'var(--cv-green)'),
        ('7. 但营殿后', '但·亚设·拿弗他利', 'var(--cv-teal-bg)', 'var(--cv-teal)'),
    ]
    b = [_arrow_defs()]
    b.append('<text x="320" y="18" text-anchor="middle" font-size="11.5" font-weight="800" fill="var(--cv-gold)">◀ 行进方向：约柜在前引领全会众迈向应许之地（民2；民10）</text>')
    # Top row 1-4, Bottom row 5-7
    for i, (t, s, bg, st) in enumerate(steps):
        row = 0 if i < 4 else 1
        col = i if i < 4 else (i - 4)
        w = 142 if row == 0 else 188
        x = 14 + col * (w + 14)
        y = 32 if row == 0 else 112
        b.append(_box(x, y, w, 58, t, s, bg, st, st, 9, 11))
        if (row == 0 and col < 3) or (row == 1 and col < 2):
            b.append(f'<line x1="{x+w}" y1="{y+29}" x2="{x+w+13}" y2="{y+29}" stroke="var(--cv-gold)" stroke-width="2" marker-end="url(#c60arr)"/>')
    return _svg(640, 184, ''.join(b), '以色列十二支派起行次序图')

# 19: Seven Feasts & Sacred Calendar Wheel SVG
def svg_seven_feasts():
    feasts = [
        ('1. 逾越节', '正月14 · 基督代赎', 'var(--cv-rose)'),
        ('2. 除酵节', '正月15 · 圣洁无罪', 'var(--cv-rose)'),
        ('3. 初熟节', '正月16 · 基督复活', 'var(--cv-gold)'),
        ('4. 五旬节', '三月初 · 圣灵降临', 'var(--cv-green)'),
        ('5. 吹角节', '七月1 · 呼召聚集', 'var(--cv-blue)'),
        ('6. 赎罪日', '七月10 · 终极洁净', 'var(--cv-vio)'),
        ('7. 住棚节', '七月15 · 永世同住', 'var(--cv-teal)'),
    ]
    b = []
    cx, cy, R = 142, 112, 84
    b.append(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="var(--cv-soft)" stroke="var(--cv-gold)" stroke-width="2"/>')
    b.append(f'<circle cx="{cx}" cy="{cy}" r="36" fill="var(--cv-card)" stroke="var(--cv-gold)" stroke-width="1.5"/>')
    b.append(f'<text x="{cx}" y="{cy-2}" text-anchor="middle" font-size="11" font-weight="800" fill="var(--cv-gold)">耶和华</text>')
    b.append(f'<text x="{cx}" y="{cy+13}" text-anchor="middle" font-size="11" font-weight="800" fill="var(--cv-gold)">七大节期</text>')
    for i, (name, sub, col) in enumerate(feasts):
        ang = -math.pi/2 + i * (2 * math.pi / 7)
        px = cx + (R - 20) * math.cos(ang)
        py = cy + (R - 20) * math.sin(ang)
        b.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="11" fill="{col}"/>')
        b.append(f'<text x="{px:.1f}" y="{py+4:.1f}" text-anchor="middle" font-size="10" font-weight="800" fill="#fff">{i+1}</text>')
        # Right legend list
        ry = 14 + i * 28
        b.append(f'<rect x="260" y="{ry}" width="366" height="23" rx="6" fill="var(--cv-card)" stroke="{col}" stroke-width="1.2"/>')
        b.append(f'<text x="272" y="{ry+15}" font-size="10.8" font-weight="800" fill="{col}">{name}</text>')
        b.append(f'<text x="372" y="{ry+15}" font-size="10" fill="var(--cv-ink)">{sub}</text>')
    return _svg(640, 222, ''.join(b), '以色列七大节期与圣历圆盘图')

# 20: Herod's Temple Plan SVG
def svg_herod_temple():
    b = []
    b.append('<rect x="16" y="16" width="608" height="194" rx="10" fill="var(--cv-soft)" stroke="var(--cv-bd)" stroke-width="2"/>')
    b.append('<text x="320" y="34" text-anchor="middle" font-size="11" font-weight="800" fill="var(--cv-muted)">外邦人院（主洁净圣殿之地）</text>')
    b.append(_box(24, 24, 108, 36, '安东尼营楼', '罗马驻军', 'var(--cv-rose-bg)', 'var(--cv-rose)', 'var(--cv-rose)', 6, 10))
    b.append(_box(24, 168, 592, 32, '南面皇家廊柱 · 东面所罗门廊（五旬节后使徒教导处）', '', 'var(--cv-blue-bg)', 'var(--cv-blue)', 'var(--cv-blue)', 6, 10))
    # Inner Wall
    b.append('<rect x="148" y="46" width="388" height="112" rx="8" fill="var(--cv-card)" stroke="var(--cv-gold)" stroke-width="2"/>')
    b.append(_box(436, 56, 90, 92, '妇女院', '美门入口·奉献箱', 'var(--cv-teal-bg)', 'var(--cv-teal)', 'var(--cv-teal)', 6, 10))
    b.append(_box(336, 56, 92, 92, '以色列/祭司院', '祭坛·洗濯盆', 'var(--cv-green-bg)', 'var(--cv-green)', 'var(--cv-green)', 6, 10))
    b.append(_box(160, 56, 168, 92, '圣殿主体（圣所＋至圣所）', '主受死时幔子从上到下裂为两半', 'var(--cv-gold-bg)', 'var(--cv-gold)', 'var(--cv-gold)', 6, 10.5))
    return _svg(640, 222, ''.join(b), '耶稣时代的耶路撒冷圣殿结构图')

# 21: Judges Cycle Spiral SVG
def svg_judges_cycle():
    nodes = [
        (320, 36, '1. 背道行恶', '拜巴力与亚斯他录', 'var(--cv-rose-bg)', 'var(--cv-rose)'),
        (524, 98, '2. 落入奴役', '神交在列国手中管教', 'var(--cv-gold-bg)', 'var(--cv-gold)'),
        (456, 176, '3. 痛苦呼求', '以色列人向耶和华哀求', 'var(--cv-blue-bg)', 'var(--cv-blue)'),
        (184, 176, '4. 兴起拯救', '神按怜悯差遣士师', 'var(--cv-green-bg)', 'var(--cv-green)'),
        (116, 98, '5. 太平复堕落', '士师死后比前更恶', 'var(--cv-vio-bg)', 'var(--cv-vio)'),
    ]
    b = [_arrow_defs()]
    b.append('<ellipse cx="320" cy="112" rx="185" ry="68" fill="none" stroke="var(--cv-gold)" stroke-width="2" stroke-dasharray="6,4"/>')
    b.append('<text x="320" y="108" text-anchor="middle" font-size="11.5" font-weight="800" fill="var(--cv-rose)">士师记七次螺旋下坠</text>')
    b.append('<text x="320" y="126" text-anchor="middle" font-size="10" fill="var(--cv-muted)">「那时以色列中没有王」（士21:25）</text>')
    for x, y, t, s, bg, st in nodes:
        b.append(_box(x-76, y-22, 152, 44, t, s, bg, st, st, 9, 10.5))
    return _svg(640, 212, ''.join(b), '士师记历史循环图')

# 24: United Kingdom Territory SVG
def svg_united_kingdom():
    b = []
    b.append('<rect x="14" y="14" width="612" height="190" rx="12" fill="var(--cv-soft)" stroke="var(--cv-bd)"/>')
    # Concentric territory zones
    b.append('<ellipse cx="330" cy="110" rx="260" ry="78" fill="var(--cv-gold-bg)" stroke="var(--cv-gold)" stroke-width="1.8" stroke-dasharray="6,3"/>')
    b.append('<ellipse cx="310" cy="112" rx="182" ry="58" fill="var(--cv-blue-bg)" stroke="var(--cv-blue)" stroke-width="1.8"/>')
    b.append('<ellipse cx="290" cy="114" rx="96" ry="38" fill="var(--cv-green-bg)" stroke="var(--cv-green)" stroke-width="2"/>')
    b.append('<text x="290" y="110" text-anchor="middle" font-size="11" font-weight="800" fill="var(--cv-green)">扫罗时期</text>')
    b.append('<text x="290" y="126" text-anchor="middle" font-size="9.5" fill="var(--cv-ink)">山地核心区</text>')
    b.append('<text x="430" y="96" text-anchor="middle" font-size="11" font-weight="800" fill="var(--cv-blue)">大卫征服</text>')
    b.append('<text x="430" y="112" text-anchor="middle" font-size="9.5" fill="var(--cv-ink)">制伏非利士·摩押·亚兰</text>')
    b.append('<text x="530" y="64" text-anchor="middle" font-size="11" font-weight="800" fill="var(--cv-gold)">所罗门极盛</text>')
    b.append('<text x="530" y="80" text-anchor="middle" font-size="9.2" fill="var(--cv-ink)">幼发拉底河→埃及小河</text>')
    return _svg(640, 214, ''.join(b), '联合王国疆域扩展示意图')

# 27: Jehu Revolution Tactical Flow SVG
def svg_jehu_revolution():
    steps = [
        ('1. 基列拉末', '先知门徒膏立耶户', 'var(--cv-blue-bg)', 'var(--cv-blue)'),
        ('2. 耶斯列城', '射杀约兰·亚哈谢·耶洗别', 'var(--cv-rose-bg)', 'var(--cv-rose)'),
        ('3. 撒玛利亚', '处决亚哈七十个儿子', 'var(--cv-gold-bg)', 'var(--cv-gold)'),
        ('4. 巴力庙', '尽灭巴力先知与柱像', 'var(--cv-green-bg)', 'var(--cv-green)'),
    ]
    b = [_arrow_defs()]
    for i, (t, s, bg, st) in enumerate(steps):
        x = 16 + i * 156
        b.append(_box(x, 34, 140, 74, t, s, bg, st, st, 9, 11))
        if i < 3:
            b.append(f'<line x1="{x+140}" y1="71" x2="{x+154}" y2="71" stroke="var(--cv-gold)" stroke-width="2.2" marker-end="url(#c60arr)"/>')
    b.append('<text x="320" y="136" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--cv-muted)">应验以利亚预言（王下9–10）· 唯耶户仍未离弃耶罗波安金牛犊之罪</text>')
    return _svg(640, 152, ''.join(b), '亚哈家灭门与耶户革命示意图')

# 30: Prophets Three-Step Lawsuit SVG
def svg_prophets_lawsuit():
    b = [_arrow_defs()]
    b.append(_box(16, 26, 188, 96, '① 圣约控罪', '指出拜偶像、社会不公与背约实情（赛1；摩2）', 'var(--cv-rose-bg)', 'var(--cv-rose)', 'var(--cv-rose)', 10, 12))
    b.append(_box(226, 26, 188, 96, '② 宣告祸哉/审判', '耶和华的日子临到，兴起亚述/巴比伦作管教之杖', 'var(--cv-gold-bg)', 'var(--cv-gold)', 'var(--cv-gold)', 10, 12))
    b.append(_box(436, 26, 188, 96, '③ 余民复兴与应许', '新约、新心新灵与弥赛亚永恒国度（耶31；赛53）', 'var(--cv-green-bg)', 'var(--cv-green)', 'var(--cv-green)', 10, 12))
    b.append('<line x1="204" y1="74" x2="224" y2="74" stroke="var(--cv-gold)" stroke-width="2.5" marker-end="url(#c60arr)"/>')
    b.append('<line x1="414" y1="74" x2="434" y2="74" stroke="var(--cv-gold)" stroke-width="2.5" marker-end="url(#c60arr)"/>')
    return _svg(640, 142, ''.join(b), '先知书三大架构图')

# 31: Isaiah Kings Timeline SVG
def svg_isaiah_timeline():
    kings = [
        ('乌西雅', '前790–739', '赛6 蒙召异象', 'var(--cv-blue)'),
        ('约坦', '前750–731', '国势尚稳', 'var(--cv-teal)'),
        ('亚哈斯', '前735–715', '赛7 以马内利预言', 'var(--cv-rose)'),
        ('希西家', '前715–686', '前701 亚述退兵', 'var(--cv-green)'),
    ]
    b = [_arrow_defs()]
    b.append('<line x1="24" y1="92" x2="616" y2="92" stroke="var(--cv-gold)" stroke-width="2.5" marker-end="url(#c60arr)"/>')
    for i, (k, yr, ev, col) in enumerate(kings):
        x = 34 + i * 148
        b.append(_box(x, 18, 134, 58, f'{k}（{yr}）', ev, 'var(--cv-card)', col, col, 8, 10.5))
        b.append(f'<circle cx="{x+67}" cy="92" r="5" fill="{col}"/>')
    b.append('<rect x="180" y="110" width="280" height="30" rx="7" fill="var(--cv-rose-bg)" stroke="var(--cv-rose)" stroke-width="1.3"/>')
    b.append('<text x="320" y="129" text-anchor="middle" font-size="10.5" font-weight="800" fill="var(--cv-rose)">外部局势：亚述崛起 → 前722 北国撒玛利亚沦陷</text>')
    return _svg(640, 152, ''.join(b), '以赛亚书时代背景与诸王时间线')

# 33: Assyria, Babylon, Persia Exile & Return Map SVG
def svg_exile_routes():
    b = [_arrow_defs()]
    b.append('<rect x="12" y="12" width="616" height="196" rx="12" fill="var(--cv-soft)" stroke="var(--cv-bd)"/>')
    b.append(_box(48, 108, 118, 56, '耶路撒冷·撒玛利亚', '应许之地', 'var(--cv-gold-bg)', 'var(--cv-gold)', 'var(--cv-gold)', 8, 10.5))
    b.append(_box(262, 28, 134, 46, '亚述（尼尼微）', '前722 掳北国十支派', 'var(--cv-rose-bg)', 'var(--cv-rose)', 'var(--cv-rose)', 8, 10.5))
    b.append(_box(366, 128, 130, 48, '巴比伦', '前605/597/586 三次掳犹大', 'var(--cv-vio-bg)', 'var(--cv-vio)', 'var(--cv-vio)', 8, 10.5))
    b.append(_box(510, 56, 108, 52, '波斯（书珊）', '前538 古列诏归回', 'var(--cv-green-bg)', 'var(--cv-green)', 'var(--cv-green)', 8, 10.5))
    b.append('<path d="M115,108 Q185,54 260,50" fill="none" stroke="var(--cv-rose)" stroke-width="2.2" marker-end="url(#c60arrr)"/>')
    b.append('<path d="M166,140 Q268,164 364,154" fill="none" stroke="var(--cv-vio)" stroke-width="2.2" marker-end="url(#c60arr)"/>')
    b.append('<path d="M510,84 Q340,96 168,122" fill="none" stroke="var(--cv-green)" stroke-width="2.5" stroke-dasharray="6,3" marker-end="url(#c60arrb)"/>')
    b.append('<text x="336" y="100" text-anchor="middle" font-size="10" font-weight="800" fill="var(--cv-green)">三次归回：所罗巴伯(538) · 以斯拉(458) · 尼希米(445)</text>')
    return _svg(640, 220, ''.join(b), '三大帝国版图与被掳归回路线图')

# 35: Daniel's Statue & Four Empires SVG
def svg_daniel_statue():
    parts = [
        (16, 140, 34, '金头 · 巴比伦（前605–539）', '尼布甲尼撒 · 狮有鹰翅', 'var(--cv-gold-bg)', 'var(--cv-gold)'),
        (56, 190, 36, '银胸臂 · 玛代波斯（前539–331）', '古列准归回 · 熊旁跨坐', 'var(--cv-blue-bg)', 'var(--cv-blue)'),
        (98, 170, 36, '铜腹腰 · 希腊（前331–168）', '亚历山大 · 四头豹', 'var(--cv-teal-bg)', 'var(--cv-teal)'),
        (140, 156, 40, '铁腿/半铁半泥脚 · 罗马', '铁牙怪兽 · 基督降生受死时', 'var(--cv-rose-bg)', 'var(--cv-rose)'),
    ]
    b = [_arrow_defs()]
    for y, w, h, t, s, bg, st in parts:
        x = 130 - w/2
        b.append(f'<rect x="{x:.1f}" y="{y}" width="{w}" height="{h}" rx="8" fill="{bg}" stroke="{st}" stroke-width="1.8"/>')
        b.append(f'<text x="130" y="{y+h/2+4:.1f}" text-anchor="middle" font-size="10.5" font-weight="800" fill="{st}">{t.split(" · ")[0]}</text>')
        b.append(f'<line x1="{x+w:.1f}" y1="{y+h/2:.1f}" x2="255" y2="{y+h/2:.1f}" stroke="{st}" stroke-dasharray="3,2"/>')
        b.append(_box(258, y, 364, h, t, s, 'var(--cv-card)', st, st, 7, 10.5))
    b.append(_box(24, 190, 598, 38, '⛰️ 非人手凿出的磐石 → 砸碎大像、充满天下 = 基督永恒的国度（但2:44；但7:13-14）', '', 'var(--cv-green-bg)', 'var(--cv-green)', 'var(--cv-green)', 9, 11.5))
    return _svg(640, 238, ''.join(b), '但以理书大像与四大帝国图解')

# 36: 700-Year Exile to Intertestamental Bridge SVG
def svg_intertestamental():
    eras = [
        ('前722–586', '南北国被掳', '亚述·巴比伦', 'var(--cv-rose)'),
        ('前538–430', '波斯归回', '重建圣殿城墙', 'var(--cv-green)'),
        ('前331–167', '希腊化时期', '七十士译本', 'var(--cv-blue)'),
        ('前167–63', '马加比独立', '法利赛/撒都该', 'var(--cv-vio)'),
        ('前63–AD1', '罗马和平', '道路·语言预备', 'var(--cv-gold)'),
    ]
    b = [_arrow_defs()]
    b.append('<line x1="20" y1="96" x2="620" y2="96" stroke="var(--cv-gold)" stroke-width="2.5" marker-end="url(#c60arr)"/>')
    for i, (yr, t, s, col) in enumerate(eras):
        x = 20 + i * 120
        b.append(_box(x, 18, 112, 62, t, s, 'var(--cv-card)', col, col, 8, 10.5))
        b.append(f'<circle cx="{x+56}" cy="96" r="5" fill="{col}"/>')
        b.append(f'<text x="{x+56}" y="116" text-anchor="middle" font-size="9.5" font-weight="800" fill="{col}">{yr}</text>')
    b.append('<text x="320" y="140" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--cv-ink)">及至时候满足，神就差遣祂的儿子（加4:4）</text>')
    return _svg(640, 152, ''.join(b), '被掳归回与两约之间历史总图')

# 37: Christ Sevenfold Supremacy Sunburst SVG (Heb 1:1-4)
def svg_christ_glory():
    rays = [
        '承受万有', '创造诸世界', '荣耀所发光辉', '神本体真像', '权能命令托住万有', '洗净人的罪', '坐高天至大者右边'
    ]
    b = []
    cx, cy = 320, 106
    for i, lab in enumerate(rays):
        ang = -math.pi/2 + i * (2 * math.pi / 7)
        x2 = cx + 195 * math.cos(ang)
        y2 = cy + 78 * math.sin(ang)
        b.append(f'<line x1="{cx}" y1="{cy}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="var(--cv-gold)" stroke-width="1.8" stroke-dasharray="4,3"/>')
        b.append(f'<rect x="{x2-66:.1f}" y="{y2-14:.1f}" width="132" height="28" rx="14" fill="var(--cv-card)" stroke="var(--cv-gold)" stroke-width="1.5"/>')
        b.append(f'<text x="{x2:.1f}" y="{y2+4:.1f}" text-anchor="middle" font-size="10" font-weight="800" fill="var(--cv-ink)">{lab}</text>')
    b.append(f'<ellipse cx="{cx}" cy="{cy}" rx="86" ry="30" fill="var(--cv-rose-bg)" stroke="var(--cv-rose)" stroke-width="2.2"/>')
    b.append(f'<text x="{cx}" y="{cy-2}" text-anchor="middle" font-size="12" font-weight="800" fill="var(--cv-rose)">耶稣基督</text>')
    b.append(f'<text x="{cx}" y="{cy+14}" text-anchor="middle" font-size="9.5" fill="var(--cv-ink)">来1:1–4 七重至高荣耀</text>')
    return _svg(640, 212, ''.join(b), '基督荣耀光辉与托住万有七重图')

# 40: Synoptic Gospels Venn/Overlap SVG
def svg_synoptic_venn():
    b = []
    # 3 overlapping circles
    b.append('<circle cx="170" cy="88" r="68" fill="var(--cv-gold-bg)" stroke="var(--cv-gold)" stroke-width="2" opacity="0.82"/>')
    b.append('<circle cx="256" cy="88" r="68" fill="var(--cv-blue-bg)" stroke="var(--cv-blue)" stroke-width="2" opacity="0.82"/>')
    b.append('<circle cx="213" cy="146" r="68" fill="var(--cv-green-bg)" stroke="var(--cv-green)" stroke-width="2" opacity="0.82"/>')
    b.append('<text x="134" y="76" text-anchor="middle" font-size="11" font-weight="800" fill="var(--cv-gold)">马太独有</text>')
    b.append('<text x="134" y="92" text-anchor="middle" font-size="10" fill="var(--cv-ink)">约 42%</text>')
    b.append('<text x="292" y="76" text-anchor="middle" font-size="11" font-weight="800" fill="var(--cv-blue)">马可</text>')
    b.append('<text x="292" y="92" text-anchor="middle" font-size="10" fill="var(--cv-ink)">独有 7%</text>')
    b.append('<text x="213" y="176" text-anchor="middle" font-size="11" font-weight="800" fill="var(--cv-green)">路加独有 59%</text>')
    b.append('<text x="213" y="114" text-anchor="middle" font-size="10.5" font-weight="800" fill="var(--cv-rose)">三卷共有</text>')
    # John separate box
    b.append(_box(406, 42, 214, 134, '约翰福音（神学补充）', '约 92% 为独有材料：七大神迹 · 七个「我是」 · 楼房讲论', 'var(--cv-vio-bg)', 'var(--cv-vio)', 'var(--cv-vio)', 12, 11.5))
    return _svg(640, 224, ''.join(b), '符类福音内容重叠比例图')

# 42: Passion Week Timeline SVG
def svg_passion_week():
    days = [
        ('周日', '棕枝进城', 'var(--cv-green)'),
        ('周一', '洁净圣殿', 'var(--cv-blue)'),
        ('周二', '橄榄山讲论', 'var(--cv-teal)'),
        ('周三', '马利亚膏主', 'var(--cv-vio)'),
        ('周四', '圣餐·客西马尼', 'var(--cv-gold)'),
        ('周五', '受审·各各他', 'var(--cv-rose)'),
        ('主日', '空坟墓复活！', 'var(--cv-green)'),
    ]
    b = [_arrow_defs()]
    b.append('<line x1="20" y1="88" x2="620" y2="88" stroke="var(--cv-rose)" stroke-width="2.5" marker-end="url(#c60arrr)"/>')
    for i, (d, ev, col) in enumerate(days):
        x = 18 + i * 87
        b.append(_box(x, 18, 80, 56, d, ev, 'var(--cv-card)', col, col, 7, 10))
        b.append(f'<circle cx="{x+40}" cy="88" r="5" fill="{col}"/>')
    b.append('<text x="320" y="118" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--cv-ink)">圣城动线：伯大尼 → 橄榄山 → 圣殿 → 马可楼 → 客西马尼 → 衙门 → 各各他 → 园中空墓</text>')
    return _svg(640, 134, ''.join(b), '耶路撒冷受难周与动线图')

# 45: Paul Life & 13 Epistles Timeline SVG
def svg_paul_timeline():
    items = [
        ('AD 34', '大马士革蒙召', '徒9', 'var(--cv-gold)'),
        ('AD 47–48', '第一次旅程', '加拉太书', 'var(--cv-blue)'),
        ('AD 49–52', '第二次旅程', '帖前·帖后', 'var(--cv-teal)'),
        ('AD 53–57', '第三次旅程', '林前·林后·罗', 'var(--cv-green)'),
        ('AD 60–62', '罗马初次被囚', '弗·腓·西·门', 'var(--cv-vio)'),
        ('AD 63–67', '释放与殉道', '提前·多·提后', 'var(--cv-rose)'),
    ]
    b = [_arrow_defs()]
    b.append('<line x1="20" y1="100" x2="620" y2="100" stroke="var(--cv-blue)" stroke-width="2.5" marker-end="url(#c60arrb)"/>')
    for i, (yr, ev, let, col) in enumerate(items):
        x = 16 + i * 102
        b.append(_box(x, 14, 96, 68, ev, let, 'var(--cv-card)', col, col, 8, 10))
        b.append(f'<circle cx="{x+48}" cy="100" r="5" fill="{col}"/>')
        b.append(f'<text x="{x+48}" y="120" text-anchor="middle" font-size="9.5" font-weight="800" fill="{col}">{yr}</text>')
    return _svg(640, 134, ''.join(b), '保罗生平与13卷书信年代总图')

# 46-49: Generic Paul Missionary Route SVG builder
def svg_paul_route(title, stops, color='var(--cv-blue)', badge=''):
    b = [_arrow_defs()]
    b.append('<rect x="12" y="12" width="616" height="176" rx="12" fill="var(--cv-soft)" stroke="var(--cv-bd)"/>')
    b.append(f'<text x="26" y="34" font-size="11.5" font-weight="800" fill="{color}">{E(badge or title)}</text>')
    n = len(stops)
    coords = []
    for i, (name, sub) in enumerate(stops):
        x = 58 + i * (524 / max(1, n - 1))
        y = 84 if i % 2 == 0 else 132
        coords.append((x, y, name, sub))
    path_d = 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x,y,_,_ in coords)
    b.append(f'<path d="{path_d}" fill="none" stroke="{color}" stroke-width="2.6" stroke-dasharray="6,3" marker-end="url(#c60arr)"/>')
    for i, (x, y, name, sub) in enumerate(coords):
        b.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="9" fill="{color}"/>')
        b.append(f'<text x="{x:.1f}" y="{y+3.5:.1f}" text-anchor="middle" font-size="9.5" font-weight="800" fill="#fff">{i+1}</text>')
        dy = -24 if i % 2 == 0 else 22
        b.append(f'<text x="{x:.1f}" y="{y+dy:.1f}" text-anchor="middle" font-size="10.2" font-weight="800" fill="var(--cv-ink)">{E(name)}</text>')
        if sub:
            b.append(f'<text x="{x:.1f}" y="{y+dy+13:.1f}" text-anchor="middle" font-size="8.8" fill="var(--cv-muted)">{E(sub)}</text>')
    return _svg(640, 198, ''.join(b), title)

# 50: Armor of God Schematic SVG (Eph 6:10-18)
def svg_armor_of_god():
    left = [
        (24, '救恩的头盔', '保守心思·得救确据', 'var(--cv-gold)'),
        (82, '公义的护心镜', '基督归算之义护心', 'var(--cv-blue)'),
        (140, '真理的腰带', '束紧全人·抵挡谎言', 'var(--cv-teal)'),
    ]
    right = [
        (24, '信德的藤牌', '灭尽恶者一切火箭', 'var(--cv-green)'),
        (82, '圣灵的宝剑', '神的道·攻防合一', 'var(--cv-rose)'),
        (140, '平安福音的鞋', '随时预备站稳传道', 'var(--cv-vio)'),
    ]
    b = []
    # Center figure silhouette
    b.append('<circle cx="320" cy="46" r="18" fill="var(--cv-gold-bg)" stroke="var(--cv-gold)" stroke-width="2"/>')
    b.append('<rect x="296" y="70" width="48" height="62" rx="12" fill="var(--cv-blue-bg)" stroke="var(--cv-blue)" stroke-width="2"/>')
    b.append('<line x1="308" y1="132" x2="302" y2="180" stroke="var(--cv-vio)" stroke-width="5" stroke-linecap="round"/>')
    b.append('<line x1="332" y1="132" x2="338" y2="180" stroke="var(--cv-vio)" stroke-width="5" stroke-linecap="round"/>')
    b.append('<text x="320" y="105" text-anchor="middle" font-size="10.5" font-weight="800" fill="var(--cv-ink)">靠主刚强</text>')
    for y, t, s, col in left:
        b.append(_box(18, y, 224, 46, t, s, 'var(--cv-card)', col, col, 8, 11))
        b.append(f'<line x1="242" y1="{y+23}" x2="294" y2="{y+23}" stroke="{col}" stroke-dasharray="3,2"/>')
    for y, t, s, col in right:
        b.append(_box(398, y, 224, 46, t, s, 'var(--cv-card)', col, col, 8, 11))
        b.append(f'<line x1="346" y1="{y+23}" x2="398" y2="{y+23}" stroke="{col}" stroke-dasharray="3,2"/>')
    return _svg(640, 200, ''.join(b), '属灵全副军装图解')

# 51: Fruit of the Spirit 9-Facet Radial SVG
def svg_fruit_spirit():
    fruits = [
        ('仁爱', '向神', 'var(--cv-rose)'), ('喜乐', '向神', 'var(--cv-rose)'), ('和平', '向神', 'var(--cv-rose)'),
        ('忍耐', '待人', 'var(--cv-blue)'), ('恩慈', '待人', 'var(--cv-blue)'), ('良善', '待人', 'var(--cv-blue)'),
        ('信实', '律己', 'var(--cv-green)'), ('温柔', '律己', 'var(--cv-green)'), ('节制', '律己', 'var(--cv-green)'),
    ]
    b = []
    cx, cy = 320, 110
    for i, (f, grp, col) in enumerate(fruits):
        ang = -math.pi/2 + i * (2 * math.pi / 9)
        x = cx + 195 * math.cos(ang)
        y = cy + 82 * math.sin(ang)
        b.append(f'<line x1="{cx}" y1="{cy}" x2="{x:.1f}" y2="{y:.1f}" stroke="{col}" stroke-width="1.6"/>')
        b.append(f'<rect x="{x-48:.1f}" y="{y-16:.1f}" width="96" height="32" rx="16" fill="var(--cv-card)" stroke="{col}" stroke-width="1.6"/>')
        b.append(f'<text x="{x:.1f}" y="{y-1:.1f}" text-anchor="middle" font-size="11" font-weight="800" fill="{col}">{f}</text>')
        b.append(f'<text x="{x:.1f}" y="{y+12:.1f}" text-anchor="middle" font-size="8.5" fill="var(--cv-muted)">{grp}</text>')
    b.append(f'<circle cx="{cx}" cy="{cy}" r="42" fill="var(--cv-gold-bg)" stroke="var(--cv-gold)" stroke-width="2.2"/>')
    b.append(f'<text x="{cx}" y="{cy-3}" text-anchor="middle" font-size="11.5" font-weight="800" fill="var(--cv-gold)">圣灵的果子</text>')
    b.append(f'<text x="{cx}" y="{cy+13}" text-anchor="middle" font-size="9" fill="var(--cv-ink)">原文单数·一体</text>')
    return _svg(640, 222, ''.join(b), '圣灵九果放射图解')

# 53: Shield of the Trinity (Scutum Fidei) SVG
def svg_trinity_shield():
    b = []
    # Triangle edges (IS NOT)
    pts = [(320, 34), (118, 186), (522, 186)]
    cx, cy = 320, 128
    # Outer lines
    for (x1,y1), (x2,y2) in [(pts[0],pts[1]), (pts[1],pts[2]), (pts[2],pts[0])]:
        b.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="var(--cv-rose)" stroke-width="2.5"/>')
        mx, my = (x1+x2)/2, (y1+y2)/2
        b.append(f'<rect x="{mx-28:.1f}" y="{my-11:.1f}" width="56" height="22" rx="11" fill="var(--cv-rose-bg)" stroke="var(--cv-rose)"/>')
        b.append(f'<text x="{mx:.1f}" y="{my+4:.1f}" text-anchor="middle" font-size="10" font-weight="800" fill="var(--cv-rose)">不是</text>')
    # Inner lines (IS)
    for x, y in pts:
        b.append(f'<line x1="{x}" y1="{y}" x2="{cx}" y2="{cy}" stroke="var(--cv-green)" stroke-width="2.5"/>')
        mx, my = (x+cx)/2, (y+cy)/2
        b.append(f'<rect x="{mx-18:.1f}" y="{my-10:.1f}" width="36" height="20" rx="10" fill="var(--cv-green-bg)" stroke="var(--cv-green)"/>')
        b.append(f'<text x="{mx:.1f}" y="{my+4:.1f}" text-anchor="middle" font-size="10" font-weight="800" fill="var(--cv-green)">是</text>')
    # Nodes
    for (x, y), lab, col in zip(pts, ['圣父', '圣子', '圣灵'], ['var(--cv-blue)', 'var(--cv-gold)', 'var(--cv-vio)']):
        b.append(f'<circle cx="{x}" cy="{y}" r="26" fill="var(--cv-card)" stroke="{col}" stroke-width="2.4"/>')
        b.append(f'<text x="{x}" y="{y+5}" text-anchor="middle" font-size="12.5" font-weight="800" fill="{col}">{lab}</text>')
    b.append(f'<circle cx="{cx}" cy="{cy}" r="32" fill="var(--cv-gold-bg)" stroke="var(--cv-gold)" stroke-width="2.6"/>')
    b.append(f'<text x="{cx}" y="{cy+5}" text-anchor="middle" font-size="13" font-weight="800" fill="var(--cv-gold)">独一真神</text>')
    return _svg(640, 224, ''.join(b), '三位一体盾牌图')

# 54: Religion vs Grace Contrast SVG
def svg_religion_vs_grace():
    b = [_arrow_defs()]
    # Left: Religion ladder
    b.append('<rect x="18" y="14" width="290" height="184" rx="12" fill="var(--cv-rose-bg)" stroke="var(--cv-rose)" stroke-width="1.6"/>')
    b.append('<text x="163" y="38" text-anchor="middle" font-size="12.5" font-weight="800" fill="var(--cv-rose)">❌ 人为宗教：靠行为爬梯</text>')
    b.append('<line x1="143" y1="176" x2="143" y2="96" stroke="var(--cv-rose)" stroke-width="3"/>')
    b.append('<line x1="183" y1="176" x2="183" y2="96" stroke="var(--cv-rose)" stroke-width="3"/>')
    for y in (110, 128, 146, 164):
        b.append(f'<line x1="143" y1="{y}" x2="183" y2="{y}" stroke="var(--cv-rose)" stroke-width="2.5"/>')
    b.append('<text x="163" y="76" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--cv-rose)">罪的鸿沟 · 永远够不到神的圣洁</text>')
    # Right: Grace descending Cross
    b.append('<rect x="332" y="14" width="290" height="184" rx="12" fill="var(--cv-green-bg)" stroke="var(--cv-green)" stroke-width="1.6"/>')
    b.append('<text x="477" y="38" text-anchor="middle" font-size="12.5" font-weight="800" fill="var(--cv-green)">✅ 基督福音：神在恩典中降卑拯救</text>')
    b.append('<line x1="477" y1="54" x2="477" y2="168" stroke="var(--cv-gold)" stroke-width="6" stroke-linecap="round"/>')
    b.append('<line x1="432" y1="92" x2="522" y2="92" stroke="var(--cv-gold)" stroke-width="6" stroke-linecap="round"/>')
    b.append('<text x="477" y="186" text-anchor="middle" font-size="10.5" font-weight="800" fill="var(--cv-green)">本乎恩 · 因着信 · 唯独基督（弗2:8-9）</text>')
    return _svg(640, 210, ''.join(b), '宗教与恩典对比图')

# 55 (Bonus): Ordo Salutis Golden Chain SVG
def svg_ordo_salutis():
    chain = [
        ('1. 永恒拣选', '创世以前', 'var(--cv-vio)'),
        ('2. 有效恩召', '真道呼召', 'var(--cv-blue)'),
        ('3. 圣灵重生', '赐下新心', 'var(--cv-teal)'),
        ('4. 悔改归信', '信靠基督', 'var(--cv-green)'),
        ('5. 因信称义', '宣告为义', 'var(--cv-gold)'),
        ('6. 儿女名分', '神家后嗣', 'var(--cv-gold)'),
        ('7. 渐进成圣', '效法基督', 'var(--cv-blue)'),
        ('8. 圣徒坚忍', '蒙保守到底', 'var(--cv-teal)'),
        ('9. 终极得荣', '新天新地', 'var(--cv-rose)'),
    ]
    b = [_arrow_defs()]
    for i, (t, s, col) in enumerate(chain):
        row = i // 3
        col_i = i % 3
        x = 18 + col_i * 208
        y = 14 + row * 64
        b.append(_box(x, y, 188, 48, t, s, 'var(--cv-card)', col, col, 9, 11))
        if col_i < 2:
            b.append(f'<line x1="{x+188}" y1="{y+24}" x2="{x+206}" y2="{y+24}" stroke="var(--cv-gold)" stroke-width="2" marker-end="url(#c60arr)"/>')
    return _svg(640, 206, ''.join(b), '救恩次序黄金链全景图')

# 56 (Bonus): Triplex Munus (Christ's Threefold Office) SVG
def svg_threefold_office():
    b = []
    b.append(_box(195, 10, 250, 44, '受膏者 · 耶稣基督（海德堡31问）', '唯一中保兼救赎主', 'var(--cv-gold-bg)', 'var(--cv-gold)', 'var(--cv-gold)', 10, 12))
    offices = [
        (16, '先知职分', '照亮我们的无知，完全启示神救赎的旨意', 'var(--cv-blue-bg)', 'var(--cv-blue)'),
        (224, '大祭司职分', '一次献身代赎，并长远活着为我们代求', 'var(--cv-rose-bg)', 'var(--cv-rose)'),
        (432, '永恒君王职分', '以道与圣灵治理保护我们，胜过一切仇敌', 'var(--cv-green-bg)', 'var(--cv-green)'),
    ]
    for x, t, s, bg, st in offices:
        b.append(f'<line x1="320" y1="54" x2="{x+96}" y2="86" stroke="{st}" stroke-width="2"/>')
        b.append(_box(x, 86, 192, 84, t, s, bg, st, st, 10, 12))
    return _svg(640, 182, ''.join(b), '基督的三重职分图谱')

# 57 (Bonus): Continental Reformed Confessions Architecture SVG
def svg_reformed_confessions():
    b = []
    b.append(_box(140, 10, 360, 40, '唯独圣经（Sola Scriptura）· 最高规范', '66 卷正典：全部信仰与生活的唯一绝对权威', 'var(--cv-gold-bg)', 'var(--cv-gold)', 'var(--cv-gold)', 9, 11.5))
    # Row 1: 3 Ecumenical Creeds
    b.append(_box(16, 68, 196, 52, '使徒信经', '早期大公教会洗礼认信', 'var(--cv-blue-bg)', 'var(--cv-blue)', 'var(--cv-blue)', 8, 11))
    b.append(_box(222, 68, 196, 52, '尼西亚信经 (325/381)', '基督神性与圣灵神性', 'var(--cv-blue-bg)', 'var(--cv-blue)', 'var(--cv-blue)', 8, 11))
    b.append(_box(428, 68, 196, 52, '亚他那修信经', '正统三一与基督二性', 'var(--cv-blue-bg)', 'var(--cv-blue)', 'var(--cv-blue)', 8, 11))
    # Row 2: Three Forms of Unity
    b.append(_box(16, 136, 196, 56, '比利时信条 (1561)', '37 条 · 全面系统神学告白', 'var(--cv-green-bg)', 'var(--cv-green)', 'var(--cv-green)', 8, 11))
    b.append(_box(222, 136, 196, 56, '海德堡要理问答 (1563)', '52 主日 · 129 问 · 罪·救·恩', 'var(--cv-green-bg)', 'var(--cv-green)', 'var(--cv-green)', 8, 11))
    b.append(_box(428, 136, 196, 56, '多特信经 (1618–19)', '恩典五要点 · 捍卫主权恩典', 'var(--cv-green-bg)', 'var(--cv-green)', 'var(--cv-green)', 8, 11))
    return _svg(640, 204, ''.join(b), '欧陆改革宗三大信经与三项联合信条全景图')

# 59: Six Pillars of Christian Life Hexagon SVG
def svg_life_hexagon():
    pillars = ['神不变的爱', '基督里称义身份', '圣灵内住更新', '神的话语为粮', '圣约教会团契', '永生荣耀盼望']
    cols = ['var(--cv-rose)', 'var(--cv-gold)', 'var(--cv-green)', 'var(--cv-blue)', 'var(--cv-teal)', 'var(--cv-vio)']
    b = []
    cx, cy = 320, 104
    pts = []
    for i in range(6):
        ang = -math.pi/2 + i * (math.pi / 3)
        pts.append((cx + 180 * math.cos(ang), cy + 74 * math.sin(ang)))
    poly = ' '.join(f'{x:.1f},{y:.1f}' for x,y in pts)
    b.append(f'<polygon points="{poly}" fill="var(--cv-soft)" stroke="var(--cv-gold)" stroke-width="1.8"/>')
    for (x, y), lab, col in zip(pts, pillars, cols):
        b.append(f'<rect x="{x-62:.1f}" y="{y-15:.1f}" width="124" height="30" rx="15" fill="var(--cv-card)" stroke="{col}" stroke-width="1.6"/>')
        b.append(f'<text x="{x:.1f}" y="{y+4:.1f}" text-anchor="middle" font-size="10.2" font-weight="800" fill="{col}">{lab}</text>')
    b.append(f'<circle cx="{cx}" cy="{cy}" r="34" fill="var(--cv-rose-bg)" stroke="var(--cv-rose)" stroke-width="2"/>')
    b.append(f'<text x="{cx}" y="{cy+4}" text-anchor="middle" font-size="11.5" font-weight="800" fill="var(--cv-rose)">十字架根基</text>')
    return _svg(640, 208, ''.join(b), '基督徒生命根基六面图')
