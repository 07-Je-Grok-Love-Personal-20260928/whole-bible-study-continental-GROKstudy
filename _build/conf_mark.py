"""v17: 100% verbatim-preserving theological, logical, and memory highlight engine
for 6.1 三大信经 (creeds.html) and 6.2 三项联合信条 (forms.html).
Every transformation asserts that stripped text is 100% byte-identical to input."""
import re

# Ordered carefully: longer phrases first, never splitting inside an HTML tag.
# Classes:
#   mk-core  = core doctrinal affirmation (key points)
#   mk-logic = logical pivot / contrast / structure connector
#   mk-mem   = memory anchor / key clause for recitation
#   mk-term  = key Reformed / ecumenical theological term

_CORE = [
    # Apostles' & Nicene & Athanasian
    '创造天地的主', '创造天地及其中可见不可见之万物的主',
    '神的独生子', '因圣灵感孕，从童贞女马利亚所生',
    '在万世以前为父所生', '出于神且是神，出于光且是光，出于真神且是真神',
    '受生却非被造，与父同质', '万物都是藉着他造的',
    '为了拯救我们，他从天上降世为人', '第三天从死里复活', '他在第三天复活',
    '审判活人死人', '他的国没有穷尽', '赐生命的主', '他从父和子而出',
    '圣而公之教会', '圣而公之使徒性教会', '圣徒相通', '罪得赦免', '身体复活', '永生',
    '敬拜一体三位又三位一体的神', '其位格不紊，其本质不分',
    '同荣耀，其威严也同永恒', '完全的神，又是完全的人',
    '并非神性变为人性，而是神性取了人性', '并非本性混合，而是位格合一',
    # Heidelberg / Belgic / Dort core phrases
    '我生时死时唯一的安慰', '我无论是生是死，身体灵魂都不属于自己，而是属于我信实的救主耶稣基督',
    '用他宝血完全偿还了我一切的罪债', '脱离魔鬼的一切权势',
    '神的圣洁和公义', '唯一的真神', '因信称义', '唯独恩典', '唯独信心', '唯独基督',
    '无条件的拣选', '有限的救赎', '完全的堕落', '不可抗拒的恩典', '圣徒的坚忍',
    '神的永恒旨意', '基督的宝血', '圣灵的重生', '大公基督教会', '圣礼',
    '洗礼和圣餐', '真信心', '神的律法', '十诫', '主祷文', '感恩的生活',
]

_LOGIC = [
    '因此，', '然而，', '但是，', '因为', '所以，', '不仅如此，', '相反，',
    '正如', '同样，', '既然', '虽然', '却', '乃', '非但', '而且', '而是',
    '第一，', '第二，', '第三，', '首先，', '其次，', '最后，',
    '既非', '也非', '并非', '非三位', '只有一位', '由此可见', '换言之',
    '总而言之', '由此', '故此', '并且', '以及',
]

_MEM = [
    '全能的父', '我主耶稣基督', '独一主耶稣基督', '独一的神',
    '被钉在十字架上，受死，被埋葬，降在阴间',
    '在本丢·彼拉多手下被钉十字架；受难、被埋葬',
    '坐在全能父神的右边', '坐在父的右边', '我信圣灵', '我们信圣灵',
    '独一洗礼', '完全被更新的世界',
    '大公信仰', '位格', '本质', '同永恒', '同受敬拜和尊崇',
    '神的荣耀', '耶稣基督', '圣灵', '教会', '救赎', '恩典', '圣约', '拣选', '称义', '成圣', '复活',
]

def _build_rx(words):
    ws = sorted(set(words), key=len, reverse=True)
    return re.compile('|'.join(re.escape(w) for w in ws))

RX_CORE = _build_rx(_CORE)
RX_LOGIC = _build_rx(_LOGIC)
RX_MEM = _build_rx(_MEM)

TAG_SPLIT = re.compile(r'(<[^>]+>)')

def _apply_one(html_str, rx, cls):
    parts = TAG_SPLIT.split(html_str)
    out = []
    depth_mk = 0
    depth_skip = 0
    for p in parts:
        if not p:
            continue
        if p.startswith('<'):
            low = p.lower()
            if low.startswith('<span class="mk-'):
                depth_mk += 1
            elif low.startswith('</span') and depth_mk > 0:
                depth_mk -= 1
            elif re.match(r'^<(a|sup|code|b|script|style)', low):
                depth_skip += 1
            elif re.match(r'^</(a|sup|code|b|script|style)>', low) and depth_skip > 0:
                depth_skip -= 1
            out.append(p)
        else:
            if depth_mk > 0 or depth_skip > 0:
                out.append(p)
            else:
                out.append(rx.sub(lambda m: f'<span class="{cls}">{m.group(0)}</span>', p))
    return ''.join(out)

def mark_html(html_str):
    """Wrap key phrases in verbatim HTML without altering a single character of text."""
    orig_plain = re.sub(r'<[^>]+>', '', html_str)
    res = _apply_one(html_str, RX_CORE, 'mk-core')
    res = _apply_one(res, RX_MEM, 'mk-mem')
    res = _apply_one(res, RX_LOGIC, 'mk-logic')
    new_plain = re.sub(r'<[^>]+>', '', res)
    assert new_plain == orig_plain, 'VERBATIM BROKEN IN conf_mark!'
    return res
