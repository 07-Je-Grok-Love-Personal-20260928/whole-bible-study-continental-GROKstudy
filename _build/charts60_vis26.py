"""v26: High-impact bespoke vector SVG diagrams & illustrated medallions for all 25 upgraded charts in bible-charts-60.html.
All colors use theme-adaptive --cv-* CSS variables (WCAG AA >= 4.5:1 across all 16 light & dark themes).
Uses inline polygon arrowheads (zero duplicate marker IDs across 64 SVGs).
"""
import html
E = html.escape

def _svg(w, h, body, title=''):
    aria = f' role="img" aria-label="{E(title)}"' if title else ''
    return (
        f'<svg class="c60-svg c60-svg-hd" viewBox="0 0 {w} {h}" width="100%" '
        f'preserveAspectRatio="xMidYMid meet" xmlns="http://www.w3.org/2000/svg"{aria}>'
        f'{body}</svg>'
    )

def _arr_r(x1, y, x2, color='var(--cv-gold)'):
    return (
        f'<line x1="{x1}" y1="{y}" x2="{x2-6}" y2="{y}" stroke="{color}" stroke-width="2" stroke-linecap="round"/>'
        f'<polygon points="{x2},{y} {x2-8},{y-4} {x2-8},{y+4}" fill="{color}"/>'
    )

def _arr_d(x, y1, y2, color='var(--cv-gold)'):
    return (
        f'<line x1="{x}" y1="{y1}" x2="{x}" y2="{y2-6}" stroke="{color}" stroke-width="2" stroke-linecap="round"/>'
        f'<polygon points="{x},{y2} {x-4},{y2-8} {x+4},{y2-8}" fill="{color}"/>'
    )

def _pill(x, y, w, h, title, sub='', bg='var(--cv-blue-bg)', st='var(--cv-blue)', icon=''):
    out = [
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="9" fill="{bg}" stroke="{st}" stroke-width="1.6"/>',
        f'<rect x="{x}" y="{y}" width="{w}" height="4" rx="2" fill="{st}" opacity="0.85"/>',
    ]
    cx = x + w / 2
    if sub:
        lbl = f'{icon} {title}'.strip() if icon else title
        out.append(f'<text x="{cx:.1f}" y="{y+h/2-2:.1f}" text-anchor="middle" font-size="11.5" font-weight="800" fill="var(--cv-ink)">{E(lbl)}</text>')
        out.append(f'<text x="{cx:.1f}" y="{y+h/2+13:.1f}" text-anchor="middle" font-size="9.5" fill="var(--cv-muted)">{E(sub)}</text>')
    else:
        lbl = f'{icon} {title}'.strip() if icon else title
        out.append(f'<text x="{cx:.1f}" y="{y+h/2+4:.1f}" text-anchor="middle" font-size="11.5" font-weight="800" fill="var(--cv-ink)">{E(lbl)}</text>')
    return ''.join(out)

# ==============================================================================
# #10: 埃及十灾图解 — 3x3+1 递进结构总图 + 10 枚专属矢量微插画徽章
# ==============================================================================
def svg_plagues_banner():
    b = []
    # Title ribbon
    b.append('<text x="320" y="18" text-anchor="middle" font-size="11.5" font-weight="800" fill="var(--cv-muted)">十灾 3×3＋1 圣约审判递进结构 · 逐一击碎埃及诸假神</text>')
    groups = [
        (10,  28, 142, 68, '第一组 · 第 1–3 灾', '🩸水变血 · 🐸蛙 · 🦟虱', '尼罗河与大地（未分歌珊）', 'var(--cv-rose-bg)', 'var(--cv-rose)'),
        (166, 28, 142, 68, '第二组 · 第 4–6 灾', '🪰蝇 · 🐄畜疫 · 🔥疮', '歌珊得分别保守', 'var(--cv-teal-bg)', 'var(--cv-teal)'),
        (322, 28, 142, 68, '第三组 · 第 7–9 灾', '⛈️雹 · 🦗蝗 · 🌑黑暗', '天象震动 · 太阳熄灭', 'var(--cv-vio-bg)', 'var(--cv-vio)'),
        (478, 26, 152, 72, '高潮 · 第 10 灾', '🐑 逾越节 · 击杀长子', '门框涂血 · 预表基督代赎', 'var(--cv-gold-bg)', 'var(--cv-gold)'),
    ]
    for i, (x, y, w, h, t1, t2, t3, bg, st) in enumerate(groups):
        sw = '2.3' if i == 3 else '1.5'
        b.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{bg}" stroke="{st}" stroke-width="{sw}"/>')
        b.append(f'<rect x="{x}" y="{y}" width="{w}" height="5" rx="2" fill="{st}"/>')
        b.append(f'<text x="{x+w/2:.1f}" y="{y+22}" text-anchor="middle" font-size="10.5" font-weight="800" fill="{st}">{E(t1)}</text>')
        b.append(f'<text x="{x+w/2:.1f}" y="{y+40}" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--cv-ink)">{E(t2)}</text>')
        b.append(f'<text x="{x+w/2:.1f}" y="{y+56}" text-anchor="middle" font-size="9" fill="var(--cv-muted)">{E(t3)}</text>')
        if i < 3:
            b.append(_arr_r(x + w + 2, y + h / 2, x + w + 14, st))
    return _svg(640, 108, ''.join(b), '埃及十灾3x3加1递进审判结构图')

def plague_medallion(num):
    """Crisp 44x44 bespoke vector SVG mini-illustration for each of the 10 Plagues."""
    art = {
        # 1. 水变血: crimson waves + blood drop
        1: ('var(--cv-rose-bg)', 'var(--cv-rose)',
            '<path d="M22 7 C22 7 15 16 15 20.5 A7 7 0 0 0 29 20.5 C29 16 22 7 22 7 Z" fill="var(--cv-rose)"/>'
            '<path d="M8 31 Q13 27 18 31 T28 31 T36 31" fill="none" stroke="var(--cv-rose)" stroke-width="2.4" stroke-linecap="round"/>'
            '<path d="M10 36 Q15 33 20 36 T30 36 T35 36" fill="none" stroke="var(--cv-rose)" stroke-width="1.8" stroke-linecap="round" opacity=".7"/>'),
        # 2. 蛙灾: stylized frog silhouette
        2: ('var(--cv-green-bg)', 'var(--cv-green)',
            '<circle cx="15" cy="15" r="4" fill="var(--cv-green)"/><circle cx="29" cy="15" r="4" fill="var(--cv-green)"/>'
            '<circle cx="15" cy="14.5" r="1.5" fill="var(--cv-card)"/><circle cx="29" cy="14.5" r="1.5" fill="var(--cv-card)"/>'
            '<ellipse cx="22" cy="24" rx="11" ry="8" fill="var(--cv-green)"/>'
            '<path d="M13 30 Q9 35 14 36 M31 30 Q35 35 30 36" fill="none" stroke="var(--cv-green)" stroke-width="2.4" stroke-linecap="round"/>'
            '<path d="M17 25 Q22 29 27 25" fill="none" stroke="var(--cv-card)" stroke-width="1.6" stroke-linecap="round"/>'),
        # 3. 虱灾: dust cloud + gnats
        3: ('var(--cv-gold-bg)', 'var(--cv-gold)',
            '<path d="M9 34 Q16 28 23 32 Q30 27 36 34" fill="none" stroke="var(--cv-gold)" stroke-width="2.4" stroke-linecap="round"/>'
            '<circle cx="15" cy="16" r="2.3" fill="var(--cv-gold)"/><circle cx="24" cy="12" r="2.5" fill="var(--cv-gold)"/>'
            '<circle cx="31" cy="19" r="2.2" fill="var(--cv-gold)"/><circle cx="20" cy="23" r="2.4" fill="var(--cv-gold)"/>'
            '<circle cx="12" cy="25" r="1.8" fill="var(--cv-gold)"/><circle cx="29" cy="26" r="1.8" fill="var(--cv-gold)"/>'
            '<path d="M13 14 L10 11 M26 10 L29 8 M33 17 L36 15" stroke="var(--cv-gold)" stroke-width="1.3"/>'),
        # 4. 蝇灾: fly + Goshen shield split
        4: ('var(--cv-blue-bg)', 'var(--cv-blue)',
            '<ellipse cx="16" cy="22" rx="4" ry="6" fill="var(--cv-blue)"/>'
            '<ellipse cx="11" cy="18" rx="4.5" ry="2.2" transform="rotate(-25 11 18)" fill="var(--cv-card)" stroke="var(--cv-blue)" stroke-width="1.3"/>'
            '<ellipse cx="21" cy="18" rx="4.5" ry="2.2" transform="rotate(25 21 18)" fill="var(--cv-card)" stroke="var(--cv-blue)" stroke-width="1.3"/>'
            '<line x1="25" y1="9" x2="25" y2="35" stroke="var(--cv-blue)" stroke-width="1.6" stroke-dasharray="3 2"/>'
            '<path d="M29 14 L36 16 L36 24 Q36 30 32.5 33 Q29 30 29 24 Z" fill="var(--cv-green-bg)" stroke="var(--cv-green)" stroke-width="1.6"/>'),
        # 5. 畜疫之灾: bull head with X
        5: ('var(--cv-teal-bg)', 'var(--cv-teal)',
            '<path d="M11 13 Q14 20 18 19 L26 19 Q30 20 33 13" fill="none" stroke="var(--cv-teal)" stroke-width="2.4" stroke-linecap="round"/>'
            '<rect x="14" y="19" width="16" height="14" rx="5" fill="var(--cv-teal)" opacity=".88"/>'
            '<line x1="18" y1="23" x2="26" y2="30" stroke="var(--cv-card)" stroke-width="2.2" stroke-linecap="round"/>'
            '<line x1="26" y1="23" x2="18" y2="30" stroke="var(--cv-card)" stroke-width="2.2" stroke-linecap="round"/>'),
        # 6. 疮灾: furnace ash rising + boils
        6: ('var(--cv-vio-bg)', 'var(--cv-vio)',
            '<path d="M12 34 L15 24 L29 24 L32 34 Z" fill="var(--cv-vio)" opacity=".85"/>'
            '<path d="M17 22 Q16 15 20 12 Q22 16 25 11 Q28 16 26 22" fill="none" stroke="var(--cv-vio)" stroke-width="2" stroke-linecap="round"/>'
            '<circle cx="13" cy="14" r="2.3" fill="var(--cv-rose)"/><circle cx="31" cy="15" r="2.3" fill="var(--cv-rose)"/><circle cx="22" cy="8" r="2" fill="var(--cv-rose)"/>'),
        # 7. 雹灾: storm cloud + lightning + hailstones
        7: ('var(--cv-blue-bg)', 'var(--cv-blue)',
            '<path d="M12 22 A6 6 0 0 1 18 14 A7 7 0 0 1 31 16 A5 5 0 0 1 32 25 L12 25 Z" fill="var(--cv-blue)"/>'
            '<polygon points="22,23 18,31 22,31 20,38 27,28 23,28" fill="var(--cv-gold)"/>'
            '<circle cx="13" cy="31" r="2.2" fill="var(--cv-blue)"/><circle cx="31" cy="31" r="2.2" fill="var(--cv-blue)"/><circle cx="15" cy="36" r="1.8" fill="var(--cv-blue)"/>'),
        # 8. 蝗灾: locust silhouette + eaten leaf
        8: ('var(--cv-gold-bg)', 'var(--cv-gold)',
            '<ellipse cx="22" cy="22" rx="11" ry="4.5" transform="rotate(-15 22 22)" fill="var(--cv-gold)"/>'
            '<path d="M15 20 Q23 10 33 15" fill="none" stroke="var(--cv-gold)" stroke-width="2"/>'
            '<path d="M13 24 L9 32 M19 25 L17 34 M27 23 L33 33 L36 30" fill="none" stroke="var(--cv-gold)" stroke-width="2" stroke-linecap="round"/>'
            '<path d="M31 17 L36 12 M30 15 L33 10" stroke="var(--cv-gold)" stroke-width="1.3"/>'),
        # 9. 黑暗之灾: eclipsed sun Ra
        9: ('var(--cv-vio-bg)', 'var(--cv-vio)',
            '<circle cx="22" cy="22" r="11" fill="var(--cv-ink)"/>'
            '<circle cx="26" cy="19" r="9" fill="var(--cv-vio-bg)"/>'
            '<circle cx="22" cy="22" r="11" fill="none" stroke="var(--cv-vio)" stroke-width="2"/>'
            '<path d="M22 6 L22 9 M22 35 L22 38 M6 22 L9 22 M35 22 L38 22" stroke="var(--cv-gold)" stroke-width="1.8" stroke-linecap="round" opacity=".7"/>'),
        # 10. 击杀长子·逾越节: Passover doorpost stained with blood + lamb cross
        10: ('var(--cv-rose-bg)', 'var(--cv-rose)',
            '<rect x="11" y="10" width="22" height="27" rx="2" fill="var(--cv-card)" stroke="var(--cv-gold)" stroke-width="2"/>'
            '<rect x="10" y="9" width="24" height="5" rx="1.5" fill="var(--cv-rose)"/>'
            '<rect x="10" y="13" width="4" height="24" fill="var(--cv-rose)"/>'
            '<rect x="30" y="13" width="4" height="24" fill="var(--cv-rose)"/>'
            '<line x1="22" y1="18" x2="22" y2="32" stroke="var(--cv-rose)" stroke-width="2.4" stroke-linecap="round"/>'
            '<line x1="17" y1="23" x2="27" y2="23" stroke="var(--cv-rose)" stroke-width="2.4" stroke-linecap="round"/>'),
    }
    bg, st, inner = art[num]
    return (
        f'<svg class="c60-med" viewBox="0 0 44 44" width="44" height="44" aria-hidden="true">'
        f'<rect x="1.5" y="1.5" width="41" height="41" rx="11" fill="{bg}" stroke="{st}" stroke-width="1.6"/>'
        f'{inner}</svg>'
    )

# ==============================================================================
# Remaining 24 Upgraded Charts — Bespoke Vector SVG Visual Diagrams
# ==============================================================================

# #02: 旧约与新约六大文体核心启示总表
def svg_six_genres_bridge():
    b = [
        _pill(12, 16, 178, 62, '旧约 39 卷', '律法历史 · 诗歌智慧 · 大小先知', 'var(--cv-gold-bg)', 'var(--cv-gold)', '📜'),
        _pill(224, 12, 192, 70, '✝️ 耶稣基督为核心', '旧约预表应许 · 新约成全宣教（路24:27）', 'var(--cv-rose-bg)', 'var(--cv-rose)', ''),
        _pill(450, 16, 178, 62, '新约 27 卷', '四福音行传 · 保罗书信 · 普通启示', 'var(--cv-blue-bg)', 'var(--cv-blue)', '✉️'),
        _arr_r(192, 47, 222, 'var(--cv-gold)'),
        '<line x1="448" y1="47" x2="424" y2="47" stroke="var(--cv-blue)" stroke-width="2" stroke-linecap="round"/>',
        '<polygon points="418,47 426,43 426,51" fill="var(--cv-blue)"/>',
    ]
    return _svg(640, 94, ''.join(b), '旧约与新约六大文体共指基督总图')

# #05: 神与人立的七个约关系图（改革宗双约架构）
def svg_seven_covenants_tree():
    b = [
        _pill(14, 12, 148, 52, '⚖️ 行为之约', '创2:16-17 · 亚当背约', 'var(--cv-rose-bg)', 'var(--cv-rose)'),
        _pill(174, 12, 152, 52, '🌈 普遍恩典之约', '创9 · 挪亚彩虹保存世界', 'var(--cv-teal-bg)', 'var(--cv-teal)'),
        _pill(338, 12, 288, 52, '✝️ 恩典之约（一个实体 · 五重历史施行）', '创3:15 → 亚伯拉罕 → 摩西 → 大卫 → 基督新约', 'var(--cv-gold-bg)', 'var(--cv-gold)'),
    ]
    steps = [
        (338, '原始福音', '创3:15', 'var(--cv-rose)'),
        (396, '亚伯拉罕', '创12/15', 'var(--cv-gold)'),
        (454, '西奈律法', '出19-24', 'var(--cv-blue)'),
        (512, '大卫宝座', '撒下7', 'var(--cv-vio)'),
        (570, '基督新约', '来8:6', 'var(--cv-green)'),
    ]
    for i, (x, t, ref, st) in enumerate(steps):
        b.append(f'<rect x="{x}" y="76" width="54" height="32" rx="6" fill="var(--cv-card)" stroke="{st}" stroke-width="1.4"/>')
        b.append(f'<text x="{x+27}" y="90" text-anchor="middle" font-size="9.5" font-weight="800" fill="{st}">{t}</text>')
        b.append(f'<text x="{x+27}" y="102" text-anchor="middle" font-size="8" fill="var(--cv-muted)">{ref}</text>')
        if i < 4:
            b.append(_arr_r(x+54, 92, x+58, st))
    b.append(_arr_d(482, 64, 75, 'var(--cv-gold)'))
    b.append('<text x="164" y="96" text-anchor="middle" font-size="10" font-weight="700" fill="var(--cv-muted)">基督作末后亚当成全行为之约，开启恩典之约</text>')
    return _svg(640, 118, ''.join(b), '改革宗双约架构与历史七约关系图')

# #08: 亚当至亚伯拉罕二十代寿命骤降曲线图
def svg_lifespan_curve():
    # Pre-flood plateau ~900+, Flood wall, Post-flood exponential drop 600 -> 175
    pts = [
        (36, 26, '亚当 930'), (90, 28, '塞特 912'), (144, 24, '雅列 962'),
        (198, 66, '以诺 365↑'), (252, 22, '玛土撒拉 969'), (306, 25, '挪亚 950'),
        (374, 50, '闪 600'), (432, 63, '希伯 464'), (490, 80, '法勒 239'),
        (548, 84, '他拉 205'), (604, 87, '亚伯拉罕 175'),
    ]
    poly = ' '.join(f'{x},{y}' for x, y, _ in pts)
    b = [
        '<rect x="14" y="14" width="318" height="86" rx="8" fill="var(--cv-blue-bg)" opacity=".45"/>',
        '<rect x="348" y="14" width="278" height="86" rx="8" fill="var(--cv-gold-bg)" opacity=".45"/>',
        '<line x1="340" y1="12" x2="340" y2="104" stroke="var(--cv-rose)" stroke-width="2.2" stroke-dasharray="4 3"/>',
        '<text x="340" y="10" text-anchor="middle" font-size="9.5" font-weight="800" fill="var(--cv-rose)">🌊 大洪水转折点</text>',
        '<text x="170" y="96" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--cv-blue)">洪水前十代 · 平均约 900+ 岁（创5）</text>',
        '<text x="488" y="96" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--cv-gold)">洪水后十代 · 寿命急速递减至 175 岁（创11）</text>',
        f'<polyline points="{poly}" fill="none" stroke="var(--cv-rose)" stroke-width="2.4" stroke-linejoin="round"/>',
    ]
    for i, (x, y, lab) in enumerate(pts):
        col = 'var(--cv-blue)' if i < 6 else 'var(--cv-gold)'
        b.append(f'<circle cx="{x}" cy="{y}" r="3.6" fill="var(--cv-card)" stroke="{col}" stroke-width="2"/>')
        if i in (0, 3, 4, 5, 6, 8, 10):
            dy = -7 if y > 30 else 13
            b.append(f'<text x="{x}" y="{y+dy}" text-anchor="middle" font-size="8.5" font-weight="700" fill="var(--cv-ink)">{lab}</text>')
    return _svg(640, 110, ''.join(b), '洪水前后二十代寿命变化趋势图')

# #14: 以色列人重大死亡事件统计表 — 圣约管教警示条图头
def svg_judgment_banner():
    b = [
        _pill(14, 12, 194, 58, '⚠️ 拜偶像与叛逆', '金牛犊 3千 · 可拉 1.47万', 'var(--cv-rose-bg)', 'var(--cv-rose)'),
        _pill(222, 12, 196, 58, '⚔️ 淫乱与轻慢圣物', '巴力毗珥 2.4万 · 窥看约柜', 'var(--cv-gold-bg)', 'var(--cv-gold)'),
        _pill(432, 12, 194, 58, '👑 骄傲数点百姓', '大卫瘟疫 7万 · 止于禾场祭坛', 'var(--cv-vio-bg)', 'var(--cv-vio)'),
        _arr_r(209, 41, 221, 'var(--cv-rose)'),
        _arr_r(419, 41, 431, 'var(--cv-gold)'),
        '<text x="320" y="86" text-anchor="middle" font-size="10" font-weight="700" fill="var(--cv-muted)">林前 10:11：这些事都是我们的鉴戒，显明神圣洁公义与惟靠代赎祭坛蒙赦</text>',
    ]
    return _svg(640, 94, ''.join(b), '以色列重大圣约管教事件总览')

# #22: 士师记七次循环与螺旋下滑图
def svg_judges_spiral():
    nodes = [
        (46, 26, '① 俄陀聂', '最佳起点', 'var(--cv-green)'),
        (134, 34, '② 以笏', '左手刺王', 'var(--cv-teal)'),
        (222, 42, '③ 底波拉', '女先知兴起', 'var(--cv-blue)'),
        (310, 50, '④ 基甸', '晚年造以弗得', 'var(--cv-gold)'),
        (398, 58, '⑤ 耶弗他', '鲁莽许愿', 'var(--cv-gold)'),
        (486, 66, '⑥ 参孙', '个人恩赐孤战', 'var(--cv-rose)'),
        (574, 74, '⑦ 末章大乱', '各人任意而行', 'var(--cv-vio)'),
    ]
    poly = ' '.join(f'{x},{y}' for x, y, _, _, _ in nodes)
    b = [
        '<text x="320" y="14" text-anchor="middle" font-size="10.5" font-weight="800" fill="var(--cv-rose)">↘ 士师记螺旋下滑曲线：从忠心拯救走向「以色列中没有王，各人任意而行」</text>',
        f'<polyline points="{poly}" fill="none" stroke="var(--cv-rose)" stroke-width="2.2" stroke-dasharray="5 3"/>',
    ]
    for x, y, t, sub, st in nodes:
        b.append(f'<circle cx="{x}" cy="{y}" r="5.5" fill="var(--cv-card)" stroke="{st}" stroke-width="2.2"/>')
        b.append(f'<text x="{x}" y="{y+17}" text-anchor="middle" font-size="9.5" font-weight="800" fill="{st}">{t}</text>')
        b.append(f'<text x="{x}" y="{y+29}" text-anchor="middle" font-size="8.2" fill="var(--cv-muted)">{sub}</text>')
    return _svg(640, 110, ''.join(b), '士师记七次循环螺旋下滑趋势图')

# #23: 大卫王的家谱（恩典谱系）
def svg_david_lineage():
    nodes = [
        (12, '🦁 犹大支派', '他玛 · 创38', 'var(--cv-gold-bg)', 'var(--cv-gold)'),
        (138, '🪢 撒门·喇合', '耶利哥蒙恩', 'var(--cv-rose-bg)', 'var(--cv-rose)'),
        (264, '🌾 波阿斯·路得', '摩押女归信', 'var(--cv-green-bg)', 'var(--cv-green)'),
        (390, '👑 耶西→大卫', '大卫之约 撒下7', 'var(--cv-blue-bg)', 'var(--cv-blue)'),
        (516, '✝️ 耶稣基督', '大卫的子孙 太1', 'var(--cv-vio-bg)', 'var(--cv-vio)'),
    ]
    b = ['<text x="320" y="15" text-anchor="middle" font-size="10.5" font-weight="800" fill="var(--cv-muted)">恩典超越血统与罪污：外邦蒙恩女子写入弥赛亚君王家谱</text>']
    for i, (x, t, sub, bg, st) in enumerate(nodes):
        b.append(_pill(x, 24, 112, 54, t, sub, bg, st))
        if i < 4:
            b.append(_arr_r(x+113, 51, x+125, st))
    return _svg(640, 88, ''.join(b), '大卫王恩典家谱通向基督图')

# #25: 南国犹大 vs 北国以色列 13项对照头图
def svg_north_south_vs():
    b = [
        _pill(14, 14, 266, 68, '👑 南国犹大（2支派 · 耶路撒冷）', '大卫单王朝 · 20王（8善王） · 圣殿正统 · BC 586被掳归回', 'var(--cv-gold-bg)', 'var(--cv-gold)'),
        '<circle cx="320" cy="48" r="22" fill="var(--cv-card)" stroke="var(--cv-rose)" stroke-width="2.2"/>',
        '<text x="320" y="53" text-anchor="middle" font-size="13" font-weight="900" fill="var(--cv-rose)">VS</text>',
        _pill(360, 14, 266, 68, '⚡ 北国以色列（10支派 · 撒玛利亚）', '9王朝更迭 · 19王（0善王） · 金牛犊邱坛 · BC 722亚述灭亡', 'var(--cv-rose-bg)', 'var(--cv-rose)'),
    ]
    return _svg(640, 94, ''.join(b), '南国犹大与北国以色列核心对照图')

# #26: 北国以色列九王朝动荡时间轴
def svg_nine_dynasties():
    dyns = [
        ('1 耶罗波安', 'var(--cv-rose)'), ('2 巴沙', 'var(--cv-gold)'), ('3 心利7日', 'var(--cv-vio)'),
        ('4 暗利·亚哈', 'var(--cv-rose)'), ('5 耶户5代', 'var(--cv-blue)'), ('6 沙龙1月', 'var(--cv-muted)'),
        ('7 米拿现', 'var(--cv-teal)'), ('8 比加', 'var(--cv-gold)'), ('9 何细亚亡', 'var(--cv-rose)'),
    ]
    b = ['<text x="320" y="16" text-anchor="middle" font-size="10.5" font-weight="800" fill="var(--cv-rose)">BC 931 → BC 722（209年）：9 个王朝 · 19 位君王 · 0 位善王 · 7 次篡位暗杀</text>']
    x = 12
    for i, (name, st) in enumerate(dyns):
        w = 64
        b.append(f'<rect x="{x}" y="28" width="{w}" height="40" rx="7" fill="var(--cv-card)" stroke="{st}" stroke-width="1.5"/>')
        b.append(f'<rect x="{x}" y="28" width="{w}" height="4" rx="2" fill="{st}"/>')
        b.append(f'<text x="{x+w/2:.1f}" y="52" text-anchor="middle" font-size="9.5" font-weight="800" fill="var(--cv-ink)">{name}</text>')
        if i < 8:
            b.append(f'<line x1="{x+w}" y1="48" x2="{x+w+5}" y2="48" stroke="var(--cv-muted)" stroke-width="1.5"/>')
        x += 69
    return _svg(640, 78, ''.join(b), '北国以色列九王朝动荡时间轴')

# #28: 列王纪下双轨倾覆时间轴
def svg_2kings_tracks():
    b = [
        '<text x="16" y="22" font-size="10.5" font-weight="800" fill="var(--cv-rose)">北国轨迹（王下 1–17 章）</text>',
        '<rect x="16" y="28" width="400" height="24" rx="6" fill="var(--cv-rose-bg)" stroke="var(--cv-rose)" stroke-width="1.4"/>',
        '<text x="216" y="44" text-anchor="middle" font-size="10" font-weight="700" fill="var(--cv-ink)">以利沙神迹 → 耶户革命 → 拜偶像不悔改 → BC 722 亚述灭亡</text>',
        '<text x="16" y="72" font-size="10.5" font-weight="800" fill="var(--cv-gold)">南国轨迹（王下 1–25 章）</text>',
        '<rect x="16" y="78" width="608" height="24" rx="6" fill="var(--cv-gold-bg)" stroke="var(--cv-gold)" stroke-width="1.4"/>',
        '<text x="320" y="94" text-anchor="middle" font-size="10" font-weight="700" fill="var(--cv-ink)">希西家·约西亚复兴 → 玛拿西罪恶 → BC 586 圣殿被焚 → 约雅斤蒙恩抬头（盼望火种）</text>',
    ]
    return _svg(640, 112, ''.join(b), '列王纪下南北双轨倾覆与大卫余种盼望图')

# #29: 先知书信息两大维度罗盘
def svg_prophets_compass():
    b = [
        _pill(14, 14, 290, 66, '🎯 按宣讲对象（三大方向）', '向北国以色列 · 向南国犹大 · 向外邦列国', 'var(--cv-blue-bg)', 'var(--cv-blue)'),
        _pill(336, 14, 290, 66, '🔥 按信息核心（三步圣约诉状）', '控罪背约 → 预告管教 → 应许弥赛亚复兴', 'var(--cv-rose-bg)', 'var(--cv-rose)'),
        '<circle cx="320" cy="47" r="14" fill="var(--cv-gold-bg)" stroke="var(--cv-gold)" stroke-width="1.8"/>',
        '<text x="320" y="51" text-anchor="middle" font-size="11" font-weight="800" fill="var(--cv-gold)">×</text>',
    ]
    return _svg(640, 90, ''.join(b), '先知书按对象与按内容两大维度图')

# #32: 耶利米书五王倒计时时间轴
def svg_jeremiah_five_kings():
    kings = [
        (12, '① 约西亚', '宗教改革', 'var(--cv-green-bg)', 'var(--cv-green)'),
        (138, '② 约哈斯', '在位3月被掳', 'var(--cv-blue-bg)', 'var(--cv-blue)'),
        (264, '③ 约雅敬', '刀割焚烧书卷', 'var(--cv-rose-bg)', 'var(--cv-rose)'),
        (390, '④ 约雅斤', 'BC 597被掳', 'var(--cv-vio-bg)', 'var(--cv-vio)'),
        (516, '⑤ 西底家', 'BC 586城破·新约', 'var(--cv-gold-bg)', 'var(--cv-gold)'),
    ]
    b = ['<text x="320" y="15" text-anchor="middle" font-size="10.5" font-weight="800" fill="var(--cv-muted)">流泪先知耶利米服事 40 年 · 跨越犹大最后五王（BC 640–586）</text>']
    for i, (x, t, sub, bg, st) in enumerate(kings):
        b.append(_pill(x, 24, 112, 50, t, sub, bg, st))
        if i < 4:
            b.append(_arr_r(x+113, 49, x+125, st))
    return _svg(640, 84, ''.join(b), '耶利米书跨越犹大最后五王时间线')

# #34: 但以理书巴比伦与波斯王朝更迭图
def svg_daniel_empires():
    b = [
        _pill(14, 14, 246, 62, '🏛️ 巴比伦帝国（金头）', '尼布甲尼撒（火窑·狂傲）→ 伯沙撒（墙上手指）', 'var(--cv-gold-bg)', 'var(--cv-gold)'),
        _pill(284, 22, 72, 46, '⚡', 'BC 539', 'var(--cv-rose-bg)', 'var(--cv-rose)'),
        _pill(380, 14, 246, 62, '🦁 玛代波斯（银胸）', '大利乌（狮子坑）→ 居鲁士（下诏归回建殿）', 'var(--cv-blue-bg)', 'var(--cv-blue)'),
        _arr_r(262, 45, 282, 'var(--cv-gold)'),
        _arr_r(358, 45, 378, 'var(--cv-rose)'),
    ]
    return _svg(640, 86, ''.join(b), '但以理书巴比伦至波斯政权更迭图')

# #38: 三一神新约救赎经纶图
def svg_trinity_economy():
    b = [
        _pill(14, 16, 188, 62, '👑 圣父 · 计划与拣选', '创世以前在基督里拣选（弗1:4）', 'var(--cv-gold-bg)', 'var(--cv-gold)'),
        _pill(226, 16, 188, 62, '✝️ 圣子 · 成就与代赎', '道成肉身·十架受死复活（弗1:7）', 'var(--cv-rose-bg)', 'var(--cv-rose)'),
        _pill(438, 16, 188, 62, '🕊️ 圣灵 · 施行与印记', '重生归信·保守得基业（弗1:13）', 'var(--cv-teal-bg)', 'var(--cv-teal)'),
        _arr_r(203, 47, 225, 'var(--cv-gold)'),
        _arr_r(415, 47, 437, 'var(--cv-rose)'),
        '<text x="320" y="94" text-anchor="middle" font-size="10" font-weight="700" fill="var(--cv-muted)">正统三一神学原则：三一神对外的一切作为不可分割（Opera ad extra indivisa sunt）</text>',
    ]
    return _svg(640, 102, ''.join(b), '三一神新约救赎经纶协同图')

# #39: 耶稣基督双家谱汇合图（马太 vs 路加）
def svg_jesus_genealogy_dual():
    b = [
        _pill(14, 14, 214, 58, '👑 马太福音（1:1–17）', '亚伯拉罕 → 大卫 → 约瑟（王位法定继承）', 'var(--cv-gold-bg)', 'var(--cv-gold)'),
        _pill(248, 12, 144, 62, '✝️ 耶稣基督', '大卫之子 · 神的儿子', 'var(--cv-rose-bg)', 'var(--cv-rose)'),
        _pill(412, 14, 214, 58, '🌍 路加福音（3:23–38）', '马利亚血脉 → 大卫 → 亚当 → 神（万民救主）', 'var(--cv-blue-bg)', 'var(--cv-blue)'),
        _arr_r(229, 43, 247, 'var(--cv-gold)'),
        '<line x1="411" y1="43" x2="399" y2="43" stroke="var(--cv-blue)" stroke-width="2" stroke-linecap="round"/>',
        '<polygon points="393,43 401,39 401,47" fill="var(--cv-blue)"/>',
    ]
    return _svg(640, 84, ''.join(b), '马太与路加双家谱共证基督图')

# #41: 耶稣四大类神迹权柄罗盘
def svg_miracles_compass():
    quads = [
        (14, '🌊 掌管自然', '平静风浪 · 五饼二鱼', 'var(--cv-blue-bg)', 'var(--cv-blue)'),
        (170, '🩺 医治疾病', '麻风 · 瞎眼 · 瘫子', 'var(--cv-green-bg)', 'var(--cv-green)'),
        (326, '⚔️ 胜过鬼魔', '格拉森群鬼 · 哑巴鬼', 'var(--cv-vio-bg)', 'var(--cv-vio)'),
        (482, '🌅 胜过死亡', '睚鲁女儿 · 拉撒路复活', 'var(--cv-rose-bg)', 'var(--cv-rose)'),
    ]
    b = ['<text x="320" y="15" text-anchor="middle" font-size="10.5" font-weight="800" fill="var(--cv-muted)">神迹（Semeia）不是炫技，乃神国降临与基督弥赛亚权柄的铁证</text>']
    for x, t, sub, bg, st in quads:
        b.append(_pill(x, 24, 144, 54, t, sub, bg, st))
    return _svg(640, 88, ''.join(b), '耶稣四大类神迹权柄图')

# #43: 约翰福音四幕结构弧线
def svg_john_structure():
    acts = [
        (12, '📖 序言 1:1–18', '太初有道 · 道成肉身', 'var(--cv-vio-bg)', 'var(--cv-vio)'),
        (170, '✨ 神迹之书 1–12', '七大神迹 · 七个我是', 'var(--cv-blue-bg)', 'var(--cv-blue)'),
        (328, '✝️ 荣耀之书 13–20', '临别讲论 · 受死复活', 'var(--cv-rose-bg)', 'var(--cv-rose)'),
        (486, '🐑 尾声 21 章', '提比哩亚 · 喂养我羊', 'var(--cv-green-bg)', 'var(--cv-green)'),
    ]
    b = []
    for i, (x, t, sub, bg, st) in enumerate(acts):
        b.append(_pill(x, 14, 142, 58, t, sub, bg, st))
        if i < 3:
            b.append(_arr_r(x+143, 43, x+157, st))
    return _svg(640, 84, ''.join(b), '约翰福音四幕结构图')

# #44: 四福音与使徒行传五卷联动图
def svg_gospels_acts():
    items = [
        (12, '🦁 马太', '犹太君王', 'var(--cv-gold-bg)', 'var(--cv-gold)'),
        (134, '🐂 马可', '受苦仆人', 'var(--cv-rose-bg)', 'var(--cv-rose)'),
        (256, '🧑 路加', '完全人子', 'var(--cv-green-bg)', 'var(--cv-green)'),
        (378, '🦅 约翰', '永生神子', 'var(--cv-vio-bg)', 'var(--cv-vio)'),
        (506, '🔥 行传', '圣灵建教会', 'var(--cv-blue-bg)', 'var(--cv-blue)'),
    ]
    b = []
    for i, (x, t, sub, bg, st) in enumerate(items):
        w = 122 if i == 4 else 112
        b.append(_pill(x, 14, w, 56, t, sub, bg, st))
        if i == 3:
            b.append(_arr_r(x+113, 42, 505, 'var(--cv-blue)'))
    return _svg(640, 82, ''.join(b), '四福音与使徒行传五卷联动图')

# #52: 保罗的人生加减法天平图（腓3:7-8）
def svg_paul_balance():
    b = [
        # Balance beam tilted toward Christ (right side heavier = supreme worth)
        '<line x1="320" y1="20" x2="320" y2="88" stroke="var(--cv-muted)" stroke-width="2.5"/>',
        '<polygon points="300,90 340,90 320,76" fill="var(--cv-muted)"/>',
        '<line x1="120" y1="36" x2="520" y2="56" stroke="var(--cv-gold)" stroke-width="3" stroke-linecap="round"/>',
        '<circle cx="320" cy="46" r="5" fill="var(--cv-gold)"/>',
        _pill(18, 12, 232, 52, '➖ 减法：昔日肉体夸口', '割礼 · 血统 · 法利赛热心 ＝ 亏损粪土', 'var(--cv-rose-bg)', 'var(--cv-rose)'),
        _pill(386, 30, 238, 56, '➕ 加法：以认识基督为至宝', '因信称义 · 复活大能 · 永恒奖赏（腓3:8）', 'var(--cv-gold-bg)', 'var(--cv-gold)'),
    ]
    return _svg(640, 96, ''.join(b), '保罗人生加减法价值天平图')

# #58: 地上福气 vs 天上属灵福气对比图
def svg_heaven_earth_blessings():
    b = [
        _pill(14, 16, 270, 58, '🌍 地上暂时福气', '物质丰裕 · 身体健康 · 世间美名（会朽坏）', 'var(--cv-blue-bg)', 'var(--cv-blue)'),
        '<text x="320" y="50" text-anchor="middle" font-size="16" font-weight="900" fill="var(--cv-gold)">≪</text>',
        _pill(356, 12, 270, 66, '✨ 天上永恒属灵福气（弗1:3–14）', '蒙拣选 · 得儿子名分 · 宝血救赎 · 圣灵印记', 'var(--cv-gold-bg)', 'var(--cv-gold)'),
    ]
    return _svg(640, 88, ''.join(b), '地上暂时福气与天上永恒属灵福气对比图')

# #60: 基督徒群体彼此担当六柱图（加6:1-10）
def svg_gal6_pillars():
    pillars = [
        (12, '🌿 温柔挽回', 'var(--cv-green)'), (116, '🪞 省察自己', 'var(--cv-blue)'),
        (220, '⚖️ 担当重担', 'var(--cv-gold)'), (324, '🤝 帮扶牧者', 'var(--cv-teal)'),
        (428, '🌱 圣灵撒种', 'var(--cv-vio)'), (532, '❤️ 趁机行善', 'var(--cv-rose)'),
    ]
    b = ['<text x="320" y="15" text-anchor="middle" font-size="10.5" font-weight="800" fill="var(--cv-muted)">加拉太书 6:1–10 · 圣约团契六大操练支柱</text>']
    for x, t, st in pillars:
        b.append(f'<rect x="{x}" y="24" width="96" height="44" rx="8" fill="var(--cv-card)" stroke="{st}" stroke-width="1.6"/>')
        b.append(f'<rect x="{x}" y="24" width="96" height="5" rx="2" fill="{st}"/>')
        b.append(f'<text x="{x+48}" y="51" text-anchor="middle" font-size="10.5" font-weight="800" fill="var(--cv-ink)">{t}</text>')
    return _svg(640, 78, ''.join(b), '基督徒群体彼此担当六大支柱图')

# #61: 警戒肉体三毒 vs 圣灵三美德盾牌图
def svg_warning_shield():
    b = [
        _pill(14, 14, 268, 60, '🚫 肉体三毒（加5:26）', '贪图虚名 × 彼此惹气 × 互相嫉妒', 'var(--cv-rose-bg)', 'var(--cv-rose)'),
        '<circle cx="320" cy="44" r="18" fill="var(--cv-card)" stroke="var(--cv-teal)" stroke-width="2"/>',
        '<text x="320" y="49" text-anchor="middle" font-size="14" font-weight="900" fill="var(--cv-teal)">⇄</text>',
        _pill(358, 14, 268, 60, '🛡️ 圣灵三美德（加6:1–2）', '柔和谦卑 · 温柔挽回 · 彼此担当重担', 'var(--cv-green-bg)', 'var(--cv-green)'),
    ]
    return _svg(640, 86, ''.join(b), '肉体三毒与圣灵三美德对照盾牌图')

# #62: 用爱心互相服事闭环图
def svg_love_service_loop():
    steps = [
        (12, '✝️ 基督之爱', '十架成全律法', 'var(--cv-rose-bg)', 'var(--cv-rose)'),
        (170, '🤲 担当重担', '温柔挽回软弱', 'var(--cv-blue-bg)', 'var(--cv-blue)'),
        (328, '🌱 圣灵撒种', '收成永生果子', 'var(--cv-green-bg)', 'var(--cv-green)'),
        (486, '🏠 善待一家', '信徒团契见证', 'var(--cv-gold-bg)', 'var(--cv-gold)'),
    ]
    b = []
    for i, (x, t, sub, bg, st) in enumerate(steps):
        b.append(_pill(x, 14, 142, 56, t, sub, bg, st))
        if i < 3:
            b.append(_arr_r(x+143, 42, x+157, st))
    return _svg(640, 82, ''.join(b), '用爱心互相服事闭环图')

# #63: 祷告蒙垂听八大原则祭坛星轮图
def svg_prayer_wheel():
    b = [
        _pill(14, 14, 186, 58, '🍇 根基（1–3）', '住在主里 · 照神旨意 · 奉主名', 'var(--cv-blue-bg)', 'var(--cv-blue)'),
        _pill(226, 14, 188, 58, '💧 心态（4–6）', '认罪离恶 · 凭信不疑 · 恒切祷告', 'var(--cv-vio-bg)', 'var(--cv-vio)'),
        _pill(440, 14, 186, 58, '🕊️ 果效（7–8）', '饶恕和睦 · 凡事谢恩荣耀神', 'var(--cv-gold-bg)', 'var(--cv-gold)'),
        _arr_r(201, 43, 225, 'var(--cv-blue)'),
        _arr_r(415, 43, 439, 'var(--cv-vio)'),
    ]
    return _svg(640, 84, ''.join(b), '祷告蒙垂听八大原则三段图')

# #64: 归信基督四阶梯（改革宗重生归信导读）
def svg_conversion_ladder():
    steps = [
        (12, '💡 ① 圣灵重生', '真道光照赐新心', 'var(--cv-vio-bg)', 'var(--cv-vio)'),
        (170, '💧 ② 真实悔改', '恨恶罪恶回转', 'var(--cv-rose-bg)', 'var(--cv-rose)'),
        (328, '✝️ ③ 唯独信心', '单靠基督称义', 'var(--cv-gold-bg)', 'var(--cv-gold)'),
        (486, '🏛️ ④ 委身教会', '圣礼敬拜感恩', 'var(--cv-green-bg)', 'var(--cv-green)'),
    ]
    b = []
    for i, (x, t, sub, bg, st) in enumerate(steps):
        b.append(_pill(x, 14, 142, 56, t, sub, bg, st))
        if i < 3:
            b.append(_arr_r(x+143, 42, x+157, st))
    return _svg(640, 82, ''.join(b), '改革宗重生归信四阶梯图')
