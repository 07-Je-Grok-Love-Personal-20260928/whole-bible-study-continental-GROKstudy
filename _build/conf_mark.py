"""v18: 100% verbatim-preserving 6-role theological, logical & memory highlight engine
for 6.1 三大信经 (creeds.html) and 6.2 三项联合信条 (forms.html).

Design principles:
- NEVER mark trivial filler conjunctions (并且/以及/因为/所以/故此/由此/然后/但是/而且/同样/却/乃).
- Match across inline <sup>N</sup> footnote markers cleanly (closing/reopening <span> around <sup>)
  so real multi-clause theological gold (e.g. Heidelberg Q1) is highlighted intact.
- 6 distinct semantic roles with diverse visual encodings (font size, soft tint, font color, underlines):
    1. mk-thesis : 💎 核心本质 / 中心命题 (elevated size + sunlit soft tint + warm underline)
    2. mk-christ : ✝️ 基督与三一核心 (rose-coral ink + delicate blush tint)
    3. mk-cov    : 🤝 圣约与救恩术语 (emerald-teal ink + crisp dotted underline)
    4. mk-logic  : 🔗 逻辑结构枢轴 (sky-sapphire ink + hairline underline, NO loud box)
    5. mk-def    : 🎯 关键定义 / 记忆锚点 (elevated size + indigo/violet ink + double underline)
    6. mk-warn   : ⚠️ 辨析与防错 (coral-red ink + crisp wavy underline)
- Every call asserts stripped plain text is 100% byte-identical to input.
"""
import re

# 1. Core doctrinal theses & recitation gold (longer clauses first)
_THESIS = [
    # Apostles' Creed
    '创造天地的主',
    '圣而公之教会',
    # Nicene Creed
    '创造天地及其中可见不可见之万物的主',
    '在万世以前为父所生',
    '出于神且是神，出于光且是光，出于真神且是真神',
    '受生却非被造，与父同质',
    '万物都是藉着他造的',
    '为了拯救我们，他从天上降世为人',
    '他的国没有穷尽',
    '圣而公之使徒性教会',
    '完全被更新的世界',
    # Athanasian Creed
    '敬拜一体三位又三位一体的神',
    '其位格不紊，其本质不分',
    '同荣耀，其威严也同永恒',
    '完全的神，又是完全的人',
    '并非神性变为人性，而是神性取了人性',
    '并非本性混合，而是位格合一',
    # Heidelberg Catechism
    '或生或死，我的身体和灵魂都不属于我自己，而属于我信实的救主耶稣基督',
    '若没有天父的允许，我连一根头发也不能掉落',
    '我的罪恶和愁苦有多么深重',
    '我怎样才能得救，并脱离这一切的罪恶和愁苦',
    '我当如何为这样的拯救而感谢神',
    '真信心是一种确知',
    '真信心也是一种确信',
    '唯独藉着真心信靠耶稣基督',
    '神以他白白的恩典',
    '将基督按律法要求完全偿还一切罪而成就的',
    '他的义和圣洁都归给了我',
    '只要我凭信心接受这个恩典就够了',
    # Belgic Confession & Canons of Dort
    '只有一位神',
    '是盈溢一切美善的泉源',
    '我们通过两种途径认识神',
    '藉着神对宇宙的创造、维护和管理',
    '藉着他的圣言，神将他自己更清楚、更完全地启示给我们',
    '普世的人都伏在神审判之下',
    '世人都犯了罪，亏缺了神的荣耀',
    '罪的工价乃是死',
    '神不仅极其仁慈，也极其公义',
    '除非神的公义得到满足',
    '因信称义', '唯独恩典', '唯独信心', '唯独基督', '唯独圣经', '唯独神的荣耀',
    '神的圣洁和公义', '神的永恒旨意', '无条件的拣选', '有限的救赎',
    '完全的堕落', '不可抗拒的恩典', '圣徒的坚忍', '圣徒蒙保守',
]

# 2. Christological & Trinitarian identity and work
_CHRIST = [
    '因圣灵感孕，从童贞女马利亚所生',
    '被钉在十字架上，受死，被埋葬，降在阴间',
    '在本丢·彼拉多手下被钉十字架；受难、被埋葬',
    '第三天从死里复活', '他在第三天复活',
    '坐在全能父神的右边', '坐在父的右边',
    '审判活人死人', '赐生命的主', '他从父和子而出',
    '我信实的救主耶稣基督', '信实的救主耶稣基督',
    '独一主耶稣基督', '我主耶稣基督', '神的独生子',
    '全能的父', '全能父神', '我们的中保',
    '用自己的宝血完全偿还了我一切的罪债',
    '基督的宝血', '基督的功劳', '基督的顺服', '基督的义',
    '耶稣基督', '三位一体', '真神', '真人',
    '先知', '祭司', '君王', '中保', '圣父', '圣子', '圣灵',
]

# 3. Covenant, church, sacraments & salvation terms
_COV = [
    '大公基督教会', '圣徒相通', '罪得赦免', '身体复活', '永生',
    '恩典之约', '行为之约', '救赎之约', '新约', '旧约', '圣约',
    '洗礼和圣餐', '独一洗礼', '洗礼', '圣餐', '圣礼',
    '藉着圣灵确保我得到永生', '甘心乐意地为他而活', '他叫万事互相效力，使我得救',
    '真信心', '赦罪之恩', '永远的公义', '白白的恩典', '神的恩典',
    '神的护理', '神的律法', '神的荣耀', '神的国', '天国的钥匙',
    '十诫', '主祷文', '圣经', '福音', '教会',
    '重生', '归信', '归正', '称义', '成圣', '拣选', '救赎', '救恩', '感恩',
]

# 4. Genuine structural / argumentative pivots ONLY (NO trivial filler words)
_LOGIC = [
    '第一，', '第二，', '第三，', '第四，', '首先，', '其次，', '最后，',
    '不仅如此，', '不仅如此', '相反，', '由此可见', '总而言之', '换言之',
    '因此，', '然而，', '既非', '也非', '并非', '非但', '而是',
    '唯独', '单单', '除非', '否则',
]

# 5. Key definitions & crisp recitation anchors
_DEF = [
    '同受敬拜和尊崇', '与父同质', '同永恒', '同荣耀',
    '救我脱离魔鬼一切的权势', '大公信仰', '唯一的安慰', '原罪', '位格', '本质',
    '永恒的', '不可测透', '不可见', '不改变', '全能', '全智', '公义', '良善',
    '始祖亚当和夏娃', '神的主权', '真基督徒', '教会的标记',
]

# 6. Error / heresy contrasts & warnings
_WARN = [
    '而非因我的任何功德', '并非靠自己的功德', '不是靠行为',
    '冒犯他无限的威严', '无可推诿',
    '非被造', '非三位', '不可混淆', '不可分割',
    '绝非', '绝不能', '错谬', '异端', '咒诅之下', '永死',
]

ROLES = [
    ('mk-thesis', _THESIS),
    ('mk-christ', _CHRIST),
    ('mk-cov',    _COV),
    ('mk-def',    _DEF),
    ('mk-warn',   _WARN),
    ('mk-logic',  _LOGIC),
]

# Build regexes that allow optional <sup>N</sup> between any two characters of a phrase,
# so verbatim footnote superscripts never break theological clause matching.
_SUP_OPT = r'(?:<sup>\d+</sup>)?'

def _phrase_pattern(w):
    core = _SUP_OPT.join(re.escape(ch) for ch in w)
    if w == '中保':
        return r'(?<![暗家手心判狱难危])' + core + r'(?![有持护留存守全])'
    if w == '基督':
        return r'(?<![非假反])' + core + r'(?![教徒化])'
    return core

def _build_rx(words):
    ws = sorted(set(words), key=len, reverse=True)
    return re.compile('|'.join(_phrase_pattern(w) for w in ws))

COMPILED = [(cls, _build_rx(words)) for cls, words in ROLES]

# Tokenize into: <sup>N</sup> tags vs other HTML tags vs text
_TOKEN_RE = re.compile(r'(<sup>\d+</sup>|<[^>]+>)')
_SUP_SPLIT = re.compile(r'(<sup>\d+</sup>)')

def _wrap_preserving_sup(matched_str, cls):
    """Wrap matched text in <span class="cls">...</span> while keeping <sup>N</sup> outside spans."""
    if '<sup>' not in matched_str:
        return f'<span class="{cls}">{matched_str}</span>'
    parts = _SUP_SPLIT.split(matched_str)
    out = []
    for p in parts:
        if not p:
            continue
        if p.startswith('<sup>'):
            out.append(p)
        else:
            out.append(f'<span class="{cls}">{p}</span>')
    return ''.join(out)

def _apply_one(html_str, rx, cls):
    """Apply rx to contiguous runs of (plain text + <sup>N</sup>) that are NOT inside
    existing mk-* spans or skip elements (a, code, b, script, style)."""
    tokens = _TOKEN_RE.split(html_str)
    out = []
    buf = []
    depth_mk = 0
    depth_skip = 0

    def flush():
        if not buf:
            return
        chunk = ''.join(buf)
        buf.clear()
        if depth_mk == 0 and depth_skip == 0:
            chunk = rx.sub(lambda m: _wrap_preserving_sup(m.group(0), cls), chunk)
        out.append(chunk)

    for tok in tokens:
        if not tok:
            continue
        if tok.startswith('<sup>') and tok.endswith('</sup>'):
            if depth_mk == 0 and depth_skip == 0:
                buf.append(tok)
            else:
                flush()
                out.append(tok)
        elif tok.startswith('<'):
            flush()
            low = tok.lower()
            if low.startswith('<span class="mk-'):
                depth_mk += 1
            elif low.startswith('</span') and depth_mk > 0:
                depth_mk -= 1
            elif re.match(r'^<(a|code|b\b|script|style)\b', low):
                depth_skip += 1
            elif re.match(r'^</(a|code|b|script|style)\b', low) and depth_skip > 0:
                depth_skip -= 1
            out.append(tok)
        else:
            if depth_mk == 0 and depth_skip == 0:
                buf.append(tok)
            else:
                out.append(tok)
    flush()
    return ''.join(out)

_STRIP_TAGS = re.compile(r'<[^>]+>')

def mark_html(html_str):
    """Apply 6-role verbatim-preserving theological, logical & memory marks to HTML.
    Asserts 100% byte-identical stripped textContent."""
    if not html_str:
        return html_str
    orig = _STRIP_TAGS.sub('', html_str)
    res = html_str
    for cls, rx in COMPILED:
        res = _apply_one(res, rx, cls)
    after = _STRIP_TAGS.sub('', res)
    assert orig == after, f'conf_mark violated verbatim guarantee: {orig[:80]!r} != {after[:80]!r}'
    return res
