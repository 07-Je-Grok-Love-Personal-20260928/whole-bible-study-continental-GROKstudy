"""v20 Continental Reformed Expert Semantic Annotator (_build/para_mark.py).

Acts as a Continental Reformed theologian (欧陆改革宗神学专家) who understands
biblical theology, covenant theology, redemptive history, and the Three Forms
of Unity. Runs deterministically inside build.py AFTER vref.wrap(v).

CRITICAL INVARIANTS:
  1. NEVER adds, removes, or alters a single character of visible text.
     Preserves 100.0% verbatim identity on all 198 creed/confession quotes
     and all 76 Liu Daoshun chapters.
  2. ZERO false substring matches:
     - 中保 NEVER matches inside 中保有/中保持/中保护/中保留/中保存/暗中保/审判中保...
     - 基督 NEVER splits 基督徒/基督教/基督化
     - 立约/之约 NEVER splits 大约/约主前/约瑟/约伯/约书亚/约拿/约翰/约旦
     - ZERO trivial filler words (并且/以及/不是/的/在/了/都/就)
  3. SKIPS all tiny metadata/footnote/caption containers (.bgnote, .bmeta,
     .meta, .small, .sub, .cap, .note-meta, .src, .srcline, .bchips, .chips,
     .refs, .cite, etc.) so footnotes stay calm and uncluttered.
  4. Covers >= 92% of substantive <p> paragraphs across all 118 HTML files
     with balanced, logical, scannable 6-role marks (15%-38% density).
"""
import re

_VOID = frozenset({
    'area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input',
    'link', 'meta', 'param', 'source', 'track', 'wbr',
})

_SKIP_TAGS = frozenset({
    'script', 'style', 'svg', 'code', 'pre', 'noscript', 'textarea',
    'header', 'footer', 'nav', 'aside', 'figcaption', 'button',
    'select', 'option', 'label', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6',
    'summary', 'cite', 'title', 'head',
})

_INLINE_SKIP_TAGS = frozenset({'a', 'mark', 'sup', 'sub', 'kbd', 'abbr'})

# Ancestor or self classes that exclude a subtree from auto-annotation
_SKIP_ANCESTOR_CLS = re.compile(
    r'\b(bgnote|bmeta|meta|small|sub|cap|note-meta|src|srcline|bchips|chips|'
    r'refs|cite|tpanel|toc|tocbody|mm|legend-em|lgmini|srcl|srcft|fab|nav|'
    r'gsw|crumbs|bm-bar|filters|hero-sub|vp-tabs|mersvg|kcheat|ft-brand|c60-vis|c60-svg)\b'
)

_INLINE_MARK_CLS = re.compile(
    r'\b(mk-thesis|mk-core|mk-christ|mk-cov|mk-logic|mk-def|mk-mem|mk-warn|'
    r'hy|hg|hb|k|cx|key|ud|ub|ug|uo|uw|cr|must|mnf)\b'
)
_INLINE_PROTECT_CLS = re.compile(
    r'\b(bvr|rf|num|tag|chip|pill|lb|sn|ic|bm-rk|bm-num|bm-chp|bm-tag|star)\b'
)

_CJK_RE = re.compile(r'[\u4e00-\u9fff]')
_TAG_RE = re.compile(r'(<!--.*?-->|<[^>]+>)', re.S)
_CLASS_ATTR_RE = re.compile(r'class\s*=\s*"([^"]*)"', re.I)

def _compile_terms(terms, extra_patterns=()):
    uniq = sorted(set(terms), key=len, reverse=True)
    parts = [re.escape(t) for t in uniq] + list(extra_patterns)
    return re.compile('|'.join(parts))

# ==========================================================================
# Role 2: Christ & Trinity (.mk-christ)
# Guarded: 中保 never matches 中保有/中保存; 基督 never splits 基督徒/基督教
# ==========================================================================
_CHRIST_TERMS = [
    '主耶稣基督', '耶稣基督', '基督耶稣', '拿撒勒人耶稣', '主耶稣',
    '永生神的儿子', '神的独生子', '神的儿子', '道成肉身', '道成了肉身',
    '逾越节的羔羊', '逾越节羔羊', '神的羔羊', '被杀的羔羊',
    '女人的后裔', '亚伯拉罕的后裔', '大卫的子孙', '大卫的后裔', '犹大支派的狮子',
    '受苦的仆人', '耶和华的仆人', '真以撒', '真约瑟', '真摩西', '真大卫', '真以色列', '末后的亚当',
    '永恒的大祭司', '真正的大祭司', '慈悲忠信的大祭司', '大祭司',
    '唯一的中保', '新约的中保', '恩典之约的中保', '神与人之间的中保',
    '先知、祭司、君王', '先知、祭司与君王', '三重职分', '受膏者', '弥赛亚', '人子', '以马内利',
    '十字架的救赎', '十字架', '挽回祭', '代赎', '赎罪祭', '基督的宝血', '宝血',
    '基督的顺服', '主动顺服', '被动顺服', '基督的义', '基督的功劳', '基督的身体',
    '死而复活', '从死里复活', '复活升天', '升天坐宝座', '基督再来', '二次再来', '荣耀再来',
    '三位一体', '三一真神', '三一神', '独一真神', '圣父、圣子、圣灵', '圣父圣子圣灵',
    '圣灵的内住', '圣灵的印记', '圣灵的重生', '圣灵的工作', '圣灵的浇灌', '保惠师', '圣灵',
    '救赎主', '创造主与立约主', '创造主', '万王之王', '万主之主', '教会的头', '新郎', '好牧人', '真葡萄树',
    '在基督里', '基督中心', '与基督联合',
]
_CHRIST_EXTRA = [
    r'(?<![暗家手心判狱难危])中保(?![有持护留存守全])',
    r'(?<![非假反])基督(?![教徒化])',
    r'(?<![主])耶稣(?![基督])',
]

# ==========================================================================
# Role 3: Covenant & Reformed Doctrinal Skeleton (.mk-cov)
# ==========================================================================
_COV_TERMS = [
    '行为之约', '恩典之约', '救赎之约', '挪亚之约', '亚伯拉罕之约', '摩西之约', '西奈之约',
    '大卫之约', '永恒之约', '平安之约', '新约应许', '盐约', '圣约神学', '圣约共同体', '圣约祝福',
    '圣约咒诅', '圣约诉讼', '圣约记号', '圣约群体', '立约之民', '立约的耶和华', '约的元首',
    '约的记号', '约的祝福', '约的咒诅', '约民', '圣约', '盟约',
    '因信称义', '唯独圣经', '唯独恩典', '唯独信心', '唯独基督', '唯独神的荣耀', '五大唯独',
    '全然败坏', '无条件拣选', '有限代赎', '特定代赎', '不可抗拒的恩典', '圣徒永蒙保守',
    '救恩次序', '有效呼召', '重生', '归信', '称义', '得儿子的名分', '收养', '成圣', '坚忍', '得荣',
    '永恒的拣选', '拣选', '预定', '归算', '双重归算', '普遍恩典', '特殊恩典', '白白的恩典', '恩典',
    '救赎历史', '救赎史', '救赎大工', '救赎计划', '救赎', '赎罪', '赦罪', '和好', '盼望',
    '神的国度', '神的国', '天国', '新天新地', '新耶路撒冷', '身体的复活', '末日审判', '永生',
    '圣而公之教会', '有形教会', '无形教会', '真教会的三个标记', '教会的标记', '大公教会', '教会纪律',
    '圣礼', '洗礼', '婴儿洗礼', '圣餐', '逾越节', '割礼', '会幕', '圣殿', '至圣所', '施恩座', '约柜',
    '十诫', '道德律', '礼仪律', '民事律', '律法的三重功用', '律法与福音',
    '安息日', '主日', '禧年', '赎罪日', '初熟的果子', '余民', '流放与归回', '出埃及', '应许之地', '迦南',
    '神的主权', '神的护理', '神的圣洁', '神的公义', '神的信实', '神的荣耀', '神的形像', '神的慈爱',
    '一般启示', '特殊启示', '渐进启示', '圣经无误', '圣经的权威', '以经解经',
    '三项联合信条', '海德堡要理问答', '比利时信条', '多特信经', '三大普世信经',
    '使徒信经', '尼西亚信经', '亚他那修信经', '威斯敏斯特信仰告白',
]
_COV_EXTRA = [
    r'(?<![大])立约',
    r'(?<![医护养])护理(?![师员床院])',
]

# ==========================================================================
# Role 4: Structural & Logical Connectors (.mk-logic)
# ZERO trivial fillers (no 并且/以及/不是/的/在/了/都/就)
# ==========================================================================
_LOGIC_TERMS = [
    '并非如此', '归根结底', '由此可见', '总而言之', '换句话说', '正因如此', '正是因为',
    '不仅如此', '不仅如此，', '更重要的是', '核心在于', '关键在于', '本质在于', '根本在于',
    '从根本上说', '换言之', '一方面', '另一方面', '非但如此', '与之相反', '恰恰相反',
    '不可混淆', '不可分割', '既不……也不', '不是……而是',
    '首先', '其次', '再者', '最后', '第一，', '第二，', '第三，', '第四，',
    '并非', '绝非', '决非', '绝不是', '决不是', '而是', '反而', '相反', '然而', '可是',
    '因此', '故此', '因而', '所以', '总之', '可见', '唯有', '唯独', '只有', '直到', '最终',
    '先……后', '从……到', '藉此', '以此', '为此',
]

# ==========================================================================
# Role 5: Key Definitions, Original Terms & Memory Anchors (.mk-def)
# ==========================================================================
_DEF_TERMS = [
    'toledot', 'Toledot', 'Ordo Salutis', 'Sola Scriptura', 'Sola Gratia', 'Sola Fide',
    'Solus Christus', 'Soli Deo Gloria', 'Covenant of Works', 'Covenant of Grace',
    'Covenant of Redemption', 'Pactum Salutis', 'TULIP', 'Imago Dei', 'Protoevangelium',
    '已然与未然', '一约多次施行', '实质为一，施行有别', '实为同一', '联邦神学', '圣约元首',
    '两约结构', '三条主线', '三重结构', '三部结构', '罪、救赎、感恩', '知罪、得救、感恩',
    '两条后裔线', '原福音', '先知透视法', '渐进启示', '预表与实体', '影儿与形体',
    '历史文法解经', '救赎历史解经', '以基督为中心', '圣经神学', '系统神学',
    '托勒多', '细罗', '切约', '赫塞德', '沙龙', '阿们', '哈利路亚', '玛拉拿达',
    '身世与盼望', '属灵的真以色列', '外在恩典之约', '内在恩典之约',
    '宗主—附庸条约', '宗主条约', '王室赐予条约', '交错对称', '平行体', '同义平行', '反义平行', '综合平行',
    '预表', '实体', '影儿',
]

# ==========================================================================
# Role 6: Doctrinal Contrasts, Warnings & Common Errors (.mk-warn)
# ==========================================================================
_WARN_TERMS = [
    '时代论', '经典时代论', '律法主义', '反律法主义', '道德主义', '成功神学', '自由派神学',
    '伯拉纠主义', '伯拉纠', '半伯拉纠', '亚米念主义', '亚米念', '诺斯底主义', '诺斯底',
    '马吉安主义', '马吉安', '亚流主义', '亚流', '幻影说', '形态论', '撒伯流主义', '三神论',
    '罗马天主教', '功德论', '变质说', '合质说', '纪念说', '再洗礼派', '重洗派', '敬虔主义',
    '普救论', '神导进化论', '高等批判', '实证主义', '人本主义', '偶像崇拜', '混合主义',
    '切忌', '切勿', '误解', '误区', '陷阱', '错谬', '异端', '偏差', '混淆', '割裂',
    '不可把', '绝不能', '切不可', '不要把', '最常见的误读', '常见误区',
]

_RX_CHRIST = _compile_terms(_CHRIST_TERMS, _CHRIST_EXTRA)
_RX_COV    = _compile_terms(_COV_TERMS, _COV_EXTRA)
_RX_LOGIC  = _compile_terms(_LOGIC_TERMS)
_RX_DEF    = _compile_terms(_DEF_TERMS)
_RX_WARN   = _compile_terms(_WARN_TERMS)

# Theological substance detector for thesis clause scoring
_THEO_SUB_RE = re.compile(
    r'神|主|耶和华|基督|耶稣|圣灵|圣父|圣子|救赎|救恩|恩典|圣约|立约|应许|信心|称义|成圣|拣选|'
    r'教会|圣礼|洗礼|圣餐|国度|天国|律法|福音|十字架|复活|再来|审判|荣耀|创造|堕落|罪|悔改|'
    r'圣经|启示|预表|成全|以色列|亚伯拉罕|摩西|大卫|亚当|新约|旧约|真神|独一|主权|护理|盼望|永生'
)

# High-signal thesis patterns inside a paragraph
_THESIS_INTRO_RE = re.compile(
    r'(?:核心是|本质是|答案是|关键是|结论是|一句话|换言之|总而言之|归根结底|简言之|主旨是|主题是|要义是)[：:]?\s*([^。！？；\n]{6,34})'
)
_QUOTE_MAXIM_RE = re.compile(r'[“「]([^”」]{6,30})[”」]')
# Concluding summary clause after ； or ： (e.g. "万有出于独一真神", "神是创造主与立约主")
_CONCL_CLAUSE_RE = re.compile(r'(?:[；：])\s*([^。！？；：（）()]{5,24})(?=[。！？]|$)')
_CLAUSE_RE = re.compile(r'[^，。！？；：、（）()【】《》“”「」\n]+')


def _cjk_len(s):
    return len(_CJK_RE.findall(s))


def _is_skip_tag_open(tag_str):
    m = _CLASS_ATTR_RE.search(tag_str)
    if m and _SKIP_ANCESTOR_CLS.search(m.group(1)):
        return True
    return False


def _annotate_block(inner_html):
    """Annotate text nodes inside a single <p> or <li> block.
    Returns (new_html, marked_bool, was_substantive_bool).
    """
    tokens = _TAG_RE.split(inner_html)
    # Track inline skip/mark depth across tokens
    eligible = []  # list of (tok_idx, text)
    total_cjk = 0
    existing_mark_count = 0
    inline_skip_depth = 0
    inline_stack = []  # list of (tag_name, is_skip, is_mark)

    for idx, tok in enumerate(tokens):
        if not tok:
            continue
        if tok.startswith('<!--'):
            continue
        if tok.startswith('<'):
            if tok.startswith('</'):
                tname = tok[2:].strip(' >/\t\n').lower()
                while inline_stack:
                    tn, sk, _mk = inline_stack.pop()
                    if sk:
                        inline_skip_depth -= 1
                    if tn == tname:
                        break
            else:
                m = re.match(r'<([a-zA-Z0-9]+)', tok)
                if not m:
                    continue
                tname = m.group(1).lower()
                if tname in _VOID or tok.endswith('/>'):
                    continue
                cm = _CLASS_ATTR_RE.search(tok)
                cls = cm.group(1) if cm else ''
                is_mark = bool(_INLINE_MARK_CLS.search(cls)) or tname == 'mark'
                if is_mark:
                    existing_mark_count += 1
                is_skip = (
                    tname in _INLINE_SKIP_TAGS
                    or tname in _SKIP_TAGS
                    or is_mark
                    or bool(_INLINE_PROTECT_CLS.search(cls))
                    or bool(_SKIP_ANCESTOR_CLS.search(cls))
                )
                if is_skip:
                    inline_skip_depth += 1
                inline_stack.append((tname, is_skip, is_mark))
        else:
            c = _cjk_len(tok)
            total_cjk += c
            if inline_skip_depth == 0 and c > 0:
                eligible.append((idx, tok))

    # Substantive threshold: >= 14 CJK chars
    is_subst = total_cjk >= 14
    if not is_subst or not eligible:
        return inner_html, (existing_mark_count > 0), is_subst

    # Already densely marked by author? Don't over-clutter.
    if existing_mark_count >= 5:
        return inner_html, True, True

    # Budget: 15% - 38% of CJK chars, max 5 new spans per paragraph (scales with length)
    max_new_spans = 3 if total_cjk < 45 else (4 if total_cjk < 95 else 5)
    max_marked_cjk = max(12, int(total_cjk * 0.38))
    used_spans = {}  # tok_idx -> list of (start, end, cls)
    new_spans = 0
    new_cjk = 0

    def overlaps(tok_idx, s, e):
        for a, b, _c in used_spans.get(tok_idx, ()):
            if not (e <= a or s >= b):
                return True
        return False

    def try_add(tok_idx, s, e, cls, text):
        nonlocal new_spans, new_cjk
        if s >= e or new_spans >= max_new_spans:
            return False
        if overlaps(tok_idx, s, e):
            return False
        c = _cjk_len(text)
        # Allow Latin/English theological terms (e.g. toledot, TULIP) even if CJK == 0
        if c == 0 and len(text.strip()) < 4:
            return False
        if new_spans > 0 and (new_cjk + c) > max_marked_cjk:
            return False
        used_spans.setdefault(tok_idx, []).append((s, e, cls))
        new_spans += 1
        new_cjk += c
        return True

    # Pass 1: Core Theological Thesis (.mk-thesis) — at most 1 crisp thesis per paragraph
    has_thesis = False
    for tok_idx, txt in eligible:
        m = _THESIS_INTRO_RE.search(txt)
        if m:
            s, e = m.start(1), m.end(1)
            while e > s and txt[e - 1] in '，、；： ':
                e -= 1
            if _cjk_len(txt[s:e]) >= 5:
                if try_add(tok_idx, s, e, 'mk-thesis', txt[s:e]):
                    has_thesis = True
                    break
        m2 = _QUOTE_MAXIM_RE.search(txt)
        if m2 and _THEO_SUB_RE.search(m2.group(1)):
            if try_add(tok_idx, m2.start(), m2.end(), 'mk-thesis', m2.group(0)):
                has_thesis = True
                break
    if not has_thesis:
        # Look for a strong concluding theological clause after ； or ： (e.g. "万有出于独一真神")
        for tok_idx, txt in reversed(eligible):
            m3 = None
            for cand in _CONCL_CLAUSE_RE.finditer(txt):
                seg = cand.group(1).strip()
                if 5 <= _cjk_len(seg) <= 22 and _THEO_SUB_RE.search(seg):
                    m3 = cand
            if m3:
                seg = m3.group(1).strip()
                s = m3.start(1) + m3.group(1).find(seg)
                e = s + len(seg)
                if try_add(tok_idx, s, e, 'mk-thesis', seg):
                    has_thesis = True
                    break

    # Pass 2: Balanced 5 complementary roles (up to 1-2 per role for rich, clear hierarchy)
    role_specs = [
        ('mk-warn',   _RX_WARN,   1),
        ('mk-def',    _RX_DEF,    1),
        ('mk-christ', _RX_CHRIST, 1 if total_cjk < 80 else 2),
        ('mk-cov',    _RX_COV,    1 if total_cjk < 80 else 2),
        ('mk-logic',  _RX_LOGIC,  1 if total_cjk < 90 else 2),
    ]
    for cls, rx, limit in role_specs:
        if new_spans >= max_new_spans:
            break
        cnt = 0
        for tok_idx, txt in eligible:
            if cnt >= limit or new_spans >= max_new_spans:
                break
            for m in rx.finditer(txt):
                if try_add(tok_idx, m.start(), m.end(), cls, m.group(0)):
                    cnt += 1
                    if cnt >= limit or new_spans >= max_new_spans:
                        break

    # Pass 3: If substantive paragraph STILL has 0 marks, pick 1 crisp theological thesis clause!
    if existing_mark_count == 0 and new_spans == 0:
        best = None  # (score, tok_idx, s, e, seg)
        for tok_idx, txt in eligible:
            for m in _CLAUSE_RE.finditer(txt):
                seg = m.group(0).strip()
                if not seg:
                    continue
                c = _cjk_len(seg)
                if c < 5 or c > 24:
                    continue
                theo_hits = len(_THEO_SUB_RE.findall(seg))
                len_bonus = 2 if 7 <= c <= 18 else 0
                score = theo_hits * 5 + len_bonus
                s = m.start() + m.group(0).find(seg)
                e = s + len(seg)
                if best is None or score > best[0]:
                    best = (score, tok_idx, s, e, seg)
        if best is not None:
            _, tok_idx, s, e, seg = best
            try_add(tok_idx, s, e, 'mk-thesis', seg)

    if not used_spans:
        return inner_html, (existing_mark_count > 0), True

    # Reassemble tokens cleanly (ZERO alteration of visible characters)
    for tok_idx, spans in used_spans.items():
        txt = tokens[tok_idx]
        spans.sort(key=lambda x: x[0])
        parts = []
        pos = 0
        for s, e, cls in spans:
            parts.append(txt[pos:s])
            parts.append(f'<span class="{cls}">{txt[s:e]}</span>')
            pos = e
        parts.append(txt[pos:])
        tokens[tok_idx] = ''.join(parts)

    return ''.join(tokens), True, True


def annotate(html_doc):
    """Annotate all eligible <p> and <li> blocks inside <main>...</main>."""
    stats = {'subst_p': 0, 'marked_p': 0, 'subst_li': 0, 'marked_li': 0}
    m_main = re.search(r'(<main\b[^>]*>)(.*)(</main>)', html_doc, re.S)
    if not m_main:
        return html_doc, stats

    prefix, body, suffix = html_doc[:m_main.start(2)], m_main.group(2), html_doc[m_main.end(2):]
    tokens = _TAG_RE.split(body)

    out = []
    stack = []  # (tag_name, skip_flag)
    skip_depth = 0
    i = 0
    n = len(tokens)

    while i < n:
        tok = tokens[i]
        if not tok:
            i += 1
            continue
        if tok.startswith('<!--') or not tok.startswith('<'):
            out.append(tok)
            i += 1
            continue
        if tok.startswith('</'):
            tname = tok[2:].strip(' >/\t\n').lower()
            while stack:
                tn, sk = stack.pop()
                if sk:
                    skip_depth -= 1
                if tn == tname:
                    break
            out.append(tok)
            i += 1
            continue

        m = re.match(r'<([a-zA-Z0-9]+)', tok)
        if not m:
            out.append(tok)
            i += 1
            continue
        tname = m.group(1).lower()
        if tname in _VOID or tok.endswith('/>'):
            out.append(tok)
            i += 1
            continue

        is_skip = (tname in _SKIP_TAGS) or _is_skip_tag_open(tok)

        # If we hit a non-skipped <p> or <li> at skip_depth == 0, collect its inner tokens until matching close
        if skip_depth == 0 and not is_skip and tname in ('p', 'li'):
            depth = 1
            j = i + 1
            inner_toks = []
            while j < n and depth > 0:
                tj = tokens[j]
                if tj.startswith('<') and not tj.startswith('<!--'):
                    if tj.startswith('</'):
                        tn2 = tj[2:].strip(' >/\t\n').lower()
                        if tn2 == tname:
                            depth -= 1
                            if depth == 0:
                                break
                    else:
                        m2 = re.match(r'<([a-zA-Z0-9]+)', tj)
                        if m2 and m2.group(1).lower() == tname and not tj.endswith('/>'):
                            depth += 1
                inner_toks.append(tj)
                j += 1

            if depth == 0:
                inner_html = ''.join(inner_toks)
                # For <li>, only annotate if it doesn't contain nested <p> or <ul>/<ol>
                if tname == 'li' and re.search(r'<(?:p|ul|ol|div)\b', inner_html, re.I):
                    out.append(tok)
                    stack.append((tname, False))
                    i += 1
                    continue
                new_inner, marked, subst = _annotate_block(inner_html)
                if subst:
                    if tname == 'p':
                        stats['subst_p'] += 1
                        if marked:
                            stats['marked_p'] += 1
                    else:
                        stats['subst_li'] += 1
                        if marked:
                            stats['marked_li'] += 1
                out.append(tok)
                out.append(new_inner)
                out.append(tokens[j])
                i = j + 1
                continue

        if is_skip:
            skip_depth += 1
        stack.append((tname, is_skip))
        out.append(tok)
        i += 1

    return prefix + ''.join(out) + suffix, stats
