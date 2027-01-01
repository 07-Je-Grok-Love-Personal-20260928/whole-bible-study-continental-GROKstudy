"""v19 Site-Wide Paragraph-Level Smart Semantic Annotator (_build/para_mark.py).

Runs deterministically inside build.py AFTER vref.wrap(v) so it never touches
clickable Bible references (<span class="bvr">), links, code, SVG, headings,
nav, TOC, footer, or existing semantic marks.

CRITICAL INVARIANT:
  NEVER adds, removes, or alters a single character of visible text.
  Only wraps existing plain-text substrings in <span class="mk-...">...</span>,
  preserving 100.0% verbatim identity on all 198 creed/confession quotes and
  all 76 Liu Daoshun chapters.
"""
import re

# Void HTML elements (never push onto tag stack)
_VOID = frozenset({
    'area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input',
    'link', 'meta', 'param', 'source', 'track', 'wbr',
})

# Containers whose subtrees we completely skip (never annotate inside)
_SKIP_TAGS = frozenset({
    'script', 'style', 'svg', 'code', 'pre', 'noscript', 'textarea',
    'header', 'footer', 'nav', 'aside', 'figcaption', 'button',
    'select', 'option', 'label', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6',
    'summary', 'cite', 'title', 'head',
})

# Inline elements inside <p>/<li> that we do NOT split or wrap inside
_INLINE_SKIP_TAGS = frozenset({'a', 'mark', 'sup', 'sub', 'kbd', 'abbr'})

# Class tokens on ancestors that exclude a subtree from auto-annotation
_SKIP_ANCESTOR_CLS = re.compile(
    r'\b(tpanel|toc|tocbody|mm|legend-em|lgmini|srcl|srcft|fab|nav|gsw|crumbs|'
    r'bm-bar|filters|hero-sub|srcline|vp-tabs|mersvg|kcheat)\b'
)

# Class tokens on inline elements that mean "already marked" or "protected"
_INLINE_MARK_CLS = re.compile(
    r'\b(mk-thesis|mk-core|mk-christ|mk-cov|mk-logic|mk-def|mk-mem|mk-warn|'
    r'hy|hg|hb|k|cx|key|ud|ub|ug|uo|uw|cr|must|mnf)\b'
)
_INLINE_PROTECT_CLS = re.compile(
    r'\b(bvr|rf|num|tag|chip|pill|lb|sn|ic|bm-rk|bm-num|bm-chp|bm-tag)\b'
)

_CJK_RE = re.compile(r'[\u4e00-\u9fff]')
_TAG_RE = re.compile(r'(<!--.*?-->|<[^>]+>)', re.S)
_CLASS_ATTR_RE = re.compile(r'class\s*=\s*"([^"]*)"', re.I)

# ==========================================================================
# Curated 6-Role Semantic Lexicons (longest-first for greedy accurate match)
# ==========================================================================
def _compile_terms(terms):
    uniq = sorted(set(terms), key=len, reverse=True)
    return re.compile('|'.join(re.escape(t) for t in uniq))

# Role 2: Christ & Trinity (.mk-christ)
_CHRIST_TERMS = [
    '主耶稣基督', '耶稣基督', '基督耶稣', '永生神的儿子', '神的独生子', '神的儿子',
    '道成肉身', '道成了肉身', '逾越节的羔羊', '逾越节羔羊', '神的羔羊', '被杀的羔羊',
    '女人的后裔', '亚伯拉罕的后裔', '大卫的子孙', '大卫的后裔', '受苦的仆人', '耶和华的仆人',
    '永恒的大祭司', '真正的大祭司', '慈悲忠信的大祭司', '大祭司', '唯一的中保', '新约的中保', '中保',
    '先知、祭司、君王', '先知、祭司与君王', '三重职分', '受膏者', '弥赛亚', '人子',
    '十字架的救赎', '十字架', '挽回祭', '代赎', '赎罪祭', '基督的宝血', '宝血',
    '死而复活', '从死里复活', '复活升天', '升天坐宝座', '基督再来', '二次再来', '荣耀再来',
    '三位一体', '三一真神', '三一神', '圣父、圣子、圣灵', '圣父圣子圣灵',
    '圣灵的内住', '圣灵的印记', '圣灵的重生', '圣灵的工作', '圣灵的浇灌', '保惠师', '圣灵',
    '教会的元首', '基督的身体', '真圣殿', '生命的粮', '世界的光', '好牧人', '真葡萄树',
    '房角石', '末后的亚当', '第二亚当', '真以色列', '以马内利', '救赎主', '救主', '万王之王',
    '基督', '耶稣',
]

# Role 3: Covenant, Salvation & Ecclesiology (.mk-cov)
_COV_TERMS = [
    '创造—堕落—救赎—成全', '创造、堕落、救赎、成全', '知罪—救赎—感恩', '罪恶—救赎—感恩',
    '唯独归荣耀于神', '不可抗拒的恩典', '圣徒永蒙保守', '无条件拣选', '真教会的三个标记',
    '律法的三重功用', '亚伯拉罕之约', '唯独圣经', '唯独恩典', '唯独信心', '唯独基督', '五大唯独',
    '救赎之约', '行为之约', '恩典之约', '创造之约', '挪亚之约', '西奈之约', '摩西之约', '大卫之约',
    '圣约神学', '圣约关系', '圣约群体', '圣约应许', '圣约的记号', '圣约的印记', '圣约子民', '立约',
    '因信称义', '完全堕落', '限定代赎', '救恩次序', '有效呼召', '得儿子的名分',
    '救赎历史', '救恩历史', '救赎大故事', '救赎计划', '应许与应验', '已然与未然',
    '有形教会', '无形教会', '教会治理', '教会惩戒', '新天新地', '神的国度', '神的国', '天国',
    '道德律', '礼仪律', '司法律', '律法与福音', '献祭制度', '应许之地', '圣约', '新约',
    '重生', '归信', '称义', '成圣', '坚忍', '得荣耀', '拣选', '预定', '预表', '实体',
    '圣礼', '洗礼', '圣餐', '约民', '选民', '十诫', '安息日', '会幕', '圣殿',
    '被掳', '归回', '余民', '禧年', '逾越节', '赎罪日', '五旬节', '恩典', '救赎', '救恩', '福音',
]

# Role 4: Structural Logic Pivots (.mk-logic) — NEVER trivial 并且/以及/因为/所以
_LOGIC_TERMS = [
    '不仅如此，', '更重要的是', '总而言之', '归根结底', '换句话说', '正因如此',
    '与之相对', '相比之下', '由此可见', '与此同时', '从根本上说', '本质上说',
    '一方面', '另一方面', '换言之', '并非', '而是', '不是', '乃是', '非但', '而且',
    '然而，', '但是，', '相反，', '反之，', '因此，', '故此，',
    '首先，', '其次，', '再次，', '最后，', '第一，', '第二，', '第三，', '第四，', '第五，',
]

# Role 5: Key Definitions & Memory Anchors (.mk-def)
_DEF_TERMS = [
    '不可混合、不可改变、不可分割、不可离散', '旧约隐藏，新约显明', '旧约预表，新约实体',
    '完全的神、完全的人', '一约多次施行', '实为同一', '三大普世信经', '三项联合信条',
    '海德堡要理问答', '比利时信条', '多特信经', '威斯敏斯特信仰告白', '威斯敏斯特小要理问答',
    '使徒信经', '尼西亚信经', '亚他那修信经', '迦克墩信经', '欧陆改革宗', '改革宗神学',
    '圣经神学', '系统神学', '盟约神学', '原福音', '先知透视法', '圣约诉讼', '平行体', '交错结构',
    'simul justus et peccator', 'pactum salutis', 'foedus operum', 'foedus gratiae',
    'historia salutis', 'ordo salutis', 'sola scriptura', 'sola gratia', 'sola fide',
    'solus Christus', 'soli Deo gloria', 'protoevangelium', 'imago Dei', 'toledot',
    'hesed', 'shalom', 'berit', 'ekklesia', 'diatheke', 'parousia', 'eschaton',
]

# Role 6: Doctrinal Warnings & Contrasts (.mk-warn)
_WARN_TERMS = [
    '半伯拉纠主义', '伯拉纠主义', '亚米念主义', '诺斯底主义', '反律法主义', '律法主义',
    '亚流主义', '成功神学', '自由派神学', '道德主义', '不可混淆', '不可分割',
    '不是靠行为', '不是靠功德', '时代论', '伯拉纠', '亚米念', '诺斯底', '重洗派',
    '撒伯流', '涅斯多留', '欧迪奇', '并非指', '切忌', '误区', '误解', '绝非', '异端', '错谬', '偏差',
]

_RX_CHRIST = _compile_terms(_CHRIST_TERMS)
_RX_COV = _compile_terms(_COV_TERMS)
_RX_LOGIC = _compile_terms(_LOGIC_TERMS)
_RX_DEF = _compile_terms(_DEF_TERMS)
_RX_WARN = _compile_terms(_WARN_TERMS)

# Role 1: Core Thesis patterns (.mk-thesis)
# 1a: Decisive clause after thesis cue
_THESIS_CUE_RE = re.compile(
    r'(?:核心在于|本质在于|关键在于|核心是|本质是|主旨是|主题是|总纲是|中心信息是|中心主题是|'
    r'要义在于|根本在于|意义在于|目的在于|归根结底|一言以蔽之|一句话[：:]|结论[：:是]|'
    r'揭示了|显明了|启示了|表明了|教导我们|宣告了|确立了)'
    r'([^。？！；\n]{5,28})'
)
# 1b: Substantive quoted maxim 「...」 or “...” (6-26 chars, contains theological substance)
_QUOTE_MAXIM_RE = re.compile(r'[「“]([^」”]{5,26})[」”]')
_THEO_SUB_RE = re.compile(
    r'神|主|上帝|基督|耶稣|圣灵|圣经|圣约|恩典|救赎|救恩|信心|福音|教会|国度|天国|'
    r'应许|律法|真理|荣耀|罪|悔改|审判|永生|复活|敬拜|祷告|顺服|呼召|盼望|慈爱|公义|'
    r'圣洁|智慧|生命|见证|以色列|选民|祭司|君王|先知|圣殿|安息|十字架|宝血|称义|成圣|拣选'
)

# Fallback clause splitter for substantive paragraphs with 0 lexicon hits
_CLAUSE_RE = re.compile(r'[^，。？！；：、\n]{6,26}')


def _cjk_len(s):
    return len(_CJK_RE.findall(s))


def _annotate_block(inner_html, is_li=False):
    """Annotate inner HTML of a single <p> or <li> block verbatim-safely."""
    tokens = _TAG_RE.split(inner_html)
    # Walk tokens to compute plain text length, existing mark length, and eligible text segments
    plain_cjk = 0
    existing_mark_cjk = 0
    existing_mark_count = 0
    in_mark_depth = 0
    in_protect_depth = 0
    tag_stack = []  # list of (tag, is_mark, is_protect)

    # Record eligible text token indices
    eligible = []  # list of (tok_idx, text)

    for idx, tok in enumerate(tokens):
        if not tok:
            continue
        if tok.startswith('<'):
            if tok.startswith('<!--') or tok.startswith('<!'):
                continue
            m = re.match(r'^<(/?)([a-zA-Z0-9]+)', tok)
            if not m:
                continue
            closing = bool(m.group(1))
            tag = m.group(2).lower()
            if closing:
                while tag_stack:
                    t, im, ip = tag_stack.pop()
                    if im:
                        in_mark_depth -= 1
                    if ip:
                        in_protect_depth -= 1
                    if t == tag:
                        break
            elif tag not in _VOID and not tok.endswith('/>'):
                cm = _CLASS_ATTR_RE.search(tok)
                cls = cm.group(1) if cm else ''
                is_mk = (tag == 'mark') or bool(_INLINE_MARK_CLS.search(cls))
                is_pr = (tag in _INLINE_SKIP_TAGS) or (tag in _SKIP_TAGS) or bool(_INLINE_PROTECT_CLS.search(cls))
                if is_mk:
                    in_mark_depth += 1
                    existing_mark_count += 1
                if is_pr:
                    in_protect_depth += 1
                tag_stack.append((tag, is_mk, is_pr))
        else:
            c = _cjk_len(tok)
            plain_cjk += c
            if in_mark_depth > 0:
                existing_mark_cjk += c
            elif in_protect_depth == 0:
                eligible.append((idx, tok))

    min_cjk = 24 if is_li else 18
    if plain_cjk < min_cjk:
        return inner_html, False, False  # (html, is_substantive, is_marked)

    # Already richly marked? Leave clean!
    if existing_mark_count >= 2 and (existing_mark_cjk / max(1, plain_cjk)) >= 0.14:
        return inner_html, True, True
    if not eligible:
        return inner_html, True, existing_mark_count > 0

    # Budget: cap total marked chars at 36% of paragraph CJK (minimum 6 chars budget)
    max_mark_cjk = max(8, int(plain_cjk * 0.36))
    used_cjk = existing_mark_cjk
    max_new_spans = 3 if plain_cjk < 130 else 4
    new_spans = 0

    # Collect candidate spans per token: list of (start, end, cls, priority, text)
    # Priority: 0=thesis, 1=warn, 2=def, 3=christ, 4=cov, 5=logic
    chosen_by_tok = {idx: [] for idx, _ in eligible}
    used_texts = set()
    used_roles = set()

    def overlaps(spans, s, e):
        for a, b, _ in spans:
            if not (e <= a or s >= b):
                return True
        return False

    def try_add(tok_idx, s, e, cls, text):
        nonlocal used_cjk, new_spans
        if new_spans >= max_new_spans:
            return False
        if text in used_texts:
            return False
        c = _cjk_len(text) or max(1, len(text) // 2)
        if used_cjk + c > max_mark_cjk and new_spans >= 1:
            return False
        spans = chosen_by_tok[tok_idx]
        if overlaps(spans, s, e):
            return False
        spans.append((s, e, cls))
        used_texts.add(text)
        used_roles.add(cls)
        used_cjk += c
        new_spans += 1
        return True

    # Pass 1: Core thesis (max 1 per paragraph)
    for tok_idx, txt in eligible:
        if 'mk-thesis' in used_roles:
            break
        m = _THESIS_CUE_RE.search(txt)
        if m:
            seg = m.group(1)
            # Trim leading/trailing punctuation/spaces
            s, e = m.start(1), m.end(1)
            while s < e and txt[s] in ' ：:，、':
                s += 1
            while e > s and txt[e - 1] in ' ：:，、':
                e -= 1
            if _cjk_len(txt[s:e]) >= 5:
                try_add(tok_idx, s, e, 'mk-thesis', txt[s:e])
                break
        m2 = _QUOTE_MAXIM_RE.search(txt)
        if m2 and _THEO_SUB_RE.search(m2.group(1)):
            try_add(tok_idx, m2.start(), m2.end(), 'mk-thesis', m2.group(0))
            break

    # Pass 2: Warnings, Definitions, Christ, Covenant, Logic (1 each max per paragraph for clean variety)
    role_specs = [
        ('mk-warn', _RX_WARN, 1),
        ('mk-def', _RX_DEF, 1),
        ('mk-christ', _RX_CHRIST, 1),
        ('mk-cov', _RX_COV, 1),
        ('mk-logic', _RX_LOGIC, 1),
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
                    break

    # Pass 3: If substantive paragraph STILL has 0 marks (neither existing nor new), pick 1 crisp thesis clause!
    if existing_mark_count == 0 and new_spans == 0:
        best = None  # (score, tok_idx, s, e, seg)
        for tok_idx, txt in eligible:
            for m in _CLAUSE_RE.finditer(txt):
                seg = m.group(0).strip()
                if not seg:
                    continue
                c = _cjk_len(seg)
                if c < 6 or c > 24:
                    continue
                # Score clauses with theological vocabulary highest, prefer crisp length 8-18
                theo_hits = len(_THEO_SUB_RE.findall(seg))
                len_bonus = 2 if 8 <= c <= 18 else 0
                score = theo_hits * 5 + len_bonus
                s = m.start() + m.group(0).find(seg)
                e = s + len(seg)
                if best is None or score > best[0]:
                    best = (score, tok_idx, s, e, seg)
        if best is not None:
            _, tok_idx, s, e, seg = best
            # Allow slight budget flex for single fallback span
            spans = chosen_by_tok[tok_idx]
            if not overlaps(spans, s, e):
                spans.append((s, e, 'mk-thesis'))
                new_spans += 1

    if new_spans == 0:
        return inner_html, True, existing_mark_count > 0

    # Reconstruct tokens with inserted <span> wrappers
    for tok_idx, spans in chosen_by_tok.items():
        if not spans:
            continue
        txt = tokens[tok_idx]
        spans.sort(key=lambda x: x[0])
        out = []
        pos = 0
        for s, e, cls in spans:
            out.append(txt[pos:s])
            out.append(f'<span class="{cls}">{txt[s:e]}</span>')
            pos = e
        out.append(txt[pos:])
        tokens[tok_idx] = ''.join(out)

    return ''.join(tokens), True, True


# Match <p ...>...</p> and <li ...>...</li> inside <main>
# We stream-scan HTML tracking <main>, skip ancestors, and <template class="tl">
def annotate(html_str):
    """Annotate all substantive <p> and prose <li> inside <main> of a full HTML page.
    Returns (new_html, stats_dict).
    """
    m_main = re.search(r'<main\b[^>]*>', html_str, re.I)
    m_end = re.search(r'</main>', html_str, re.I)
    if not m_main or not m_end or m_end.start() <= m_main.end():
        return html_str, {'subst_p': 0, 'marked_p': 0, 'subst_li': 0, 'marked_li': 0}

    prefix = html_str[:m_main.end()]
    body = html_str[m_main.end():m_end.start()]
    suffix = html_str[m_end.start():]

    tokens = _TAG_RE.split(body)
    out = []
    stack = []  # (tag, skip_flag)
    skip_depth = 0
    stats = {'subst_p': 0, 'marked_p': 0, 'subst_li': 0, 'marked_li': 0}

    i = 0
    n = len(tokens)
    while i < n:
        tok = tokens[i]
        if not tok:
            i += 1
            continue
        if tok.startswith('<') and not tok.startswith('<!--') and not tok.startswith('<!'):
            m = re.match(r'^<(/?)([a-zA-Z0-9]+)', tok)
            if m:
                closing = bool(m.group(1))
                tag = m.group(2).lower()
                if closing:
                    out.append(tok)
                    while stack:
                        t, sf = stack.pop()
                        if sf:
                            skip_depth -= 1
                        if t == tag:
                            break
                    i += 1
                    continue
                if tag not in _VOID and not tok.endswith('/>'):
                    cm = _CLASS_ATTR_RE.search(tok)
                    cls = cm.group(1) if cm else ''
                    # Skip <template class="tl"> (TOC templates), but allow <template class="bkb"> (book bodies)!
                    is_skip_tpl = (tag == 'template' and 'tl' in cls.split())
                    sf = 1 if (tag in _SKIP_TAGS or is_skip_tpl or bool(_SKIP_ANCESTOR_CLS.search(cls))) else 0

                    # If we hit a <p> or <li> at skip_depth == 0 (and not itself skipped)
                    if skip_depth == 0 and sf == 0 and tag in ('p', 'li'):
                        # Capture until matching </p> or </li>
                        depth = 1
                        j = i + 1
                        inner = []
                        has_nested_block = False
                        while j < n and depth > 0:
                            tj = tokens[j]
                            if tj.startswith('<') and not tj.startswith('<!--'):
                                mj = re.match(r'^<(/?)([a-zA-Z0-9]+)', tj)
                                if mj:
                                    tj_tag = mj.group(2).lower()
                                    if mj.group(1):
                                        if tj_tag == tag:
                                            depth -= 1
                                            if depth == 0:
                                                break
                                    elif tj_tag not in _VOID and not tj.endswith('/>'):
                                        if tj_tag == tag:
                                            depth += 1
                                        if tag == 'li' and tj_tag in ('p', 'ul', 'ol', 'div', 'details', 'table'):
                                            has_nested_block = True
                            inner.append(tj)
                            j += 1
                        if depth == 0 and not has_nested_block:
                            inner_html = ''.join(inner)
                            new_inner, is_sub, is_mk = _annotate_block(inner_html, is_li=(tag == 'li'))
                            if is_sub:
                                if tag == 'p':
                                    stats['subst_p'] += 1
                                    if is_mk:
                                        stats['marked_p'] += 1
                                else:
                                    stats['subst_li'] += 1
                                    if is_mk:
                                        stats['marked_li'] += 1
                            out.append(tok)
                            out.append(new_inner)
                            out.append(tokens[j])
                            i = j + 1
                            continue
                        # If <li> has nested blocks (<p>, <ul>, etc.), fall through to recurse normally!
                    skip_depth += sf
                    stack.append((tag, sf))
                    out.append(tok)
                    i += 1
                    continue
        out.append(tok)
        i += 1

    return prefix + ''.join(out) + suffix, stats
