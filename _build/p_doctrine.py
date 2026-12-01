"""Scripture comparisons, confessional reading and places in Reformation history."""
from lib import E, h2, h3, page, prov, rich
import mm

SOLAS = [
    ('scriptura','▤','唯独圣经','Sola Scriptura','最终权柄','提后3:14–17','使教会有判定教训的最高准则。圣经装备属神的人，教会据此检验自己的传统、信条与教导。','比利时信条第7条','forms.html#bc-a7'),
    ('gratia','✧','唯独恩典','Sola Gratia','救恩源头','弗2:1–10','救恩发端于神对死在过犯之人的怜悯。信徒是神在基督里所造，为要行祂预备的善。','海德堡要理问答第60问','forms.html#hc-q60'),
    ('fide','◇','唯独信心','Sola Fide','领受方式','罗3:21–31','信心领受基督及祂的义。信心的功用在于倚靠基督，确据因此能落在神的应许上。','比利时信条第22–23条','forms.html#bc-a22'),
    ('christus','✝','唯独基督','Solus Christus','唯一中保','提前2:5–6；来10:11–18','神子取了人性，为罪人一次献上自己，现今仍为属祂的人作中保。救恩的根据是祂的顺服与献祭。','比利时信条第21、26条','forms.html#bc-a21'),
    ('gloria','☼','唯独归荣耀于神','Soli Deo Gloria','最终目的','罗11:33–36；弗1:3–14','从拣选到得基业，救恩使教会颂赞神的恩典。日常顺服和感谢也归向这同一目的。','海德堡要理问答第86问','forms.html#hc-q86'),
]

DORT = [
    ('t','◒','T · 全然败坏','III/IV 第1–5条','人靠什么开始？','弗2:1–5；罗8:7–8','罪败坏人的各个层面，使人不能靠自己归向神。程度各有分别，人依然有良知、文化能力与社会责任。','全然说明罪的范围与属灵无能。','forms.html#dt-h2'),
    ('u','✧','U · 无条件拣选','I 第7–10条','神根据什么拣选？','罗9:6–18；弗1:3–6','神在基督里按祂自己的美意拣选。信心、圣洁和坚忍是拣选所结的果子，确据从基督与应许而来。','记住顺序：拣选 → 信与圣洁。','forms.html#dt-h0'),
    ('l','✝','L · 特定救赎','II 第3、5、8条','基督的死为谁生效？','约10:11–18；弗5:25–27','基督之死具有无限价值。福音应向万民传扬，神的救赎旨意使基督的死确实救赎祂所拣选的人。','同时记住价值、宣告与果效。','forms.html#dt-h1'),
    ('i','◉','I · 有效恩召','III/IV 第8–16条','人如何真的相信？','约6:37–45；徒16:14','福音呼召真诚临到听道者。圣灵通过神的道更新人的心，使人甘愿、真实地信而悔改。','外在呼召与内在更新要一起读。','forms.html#dt-h2'),
    ('p','⌂','P · 圣徒蒙保守','V 第3–8、14条','信徒如何走到末了？','约10:27–30；腓1:3–6','神借圣道、劝勉与圣礼保守信徒，使他们在争战中坚忍。跌倒当悔改，确据可以受扰，神的信实仍是根基。','神的保守通过信徒的坚忍显出。','forms.html#dt-h3'),
]

TERMS = [
    ('salvation','⟡','救恩','脱离罪与审判，归向神，直至身体得赎。','罗8:29–30、38–39；彼前1:3–5','既有已经领受的身份，也有尚待显明的荣耀。','海德堡第1问','forms.html#hc-q1'),
    ('grace','✧','恩典','神在基督里白白施恩，赐下赦免，也更新人。','弗2:4–10；多2:11–14','保罗把救人的恩典和教导人敬虔生活的恩典连在一起。','海德堡第60问','forms.html#hc-q60'),
    ('justified','⚖','称义','神赦免罪人，按基督的义宣告信徒为义。','罗3:23–28；罗4:4–8；罗5:1','问的是人在神法庭前的地位。基督的义是根据，信心是领受工具。','比利时第22–23条','forms.html#bc-a23'),
    ('sanctified','♧','成圣','圣灵使属基督的人分别为圣，并持续更新他们。','罗6:1–14；帖前4:3–8','问的是归属与生活如何更新。争战中的长进仍仰赖圣灵。','海德堡第88–90问','forms.html#hc-q88'),
    ('fruit','✿','救恩的果子','活信心在悔改、爱邻舍、良善与忍耐中显明。','加5:16–25；雅2:14–26','果子向外见证信心是真实的。做善工是感恩，也是服事邻舍。','比利时第24条','forms.html#bc-a24'),
]

HISTORY = [
    ('1517','维滕贝格','德国萨克森，大学城','赎罪券争论把悔改、赦罪与教会权柄推到公共讨论。印刷传播扩大争论的范围。','51.866,12.652',81,22,'提后3:14–17'),
    ('1561','图尔奈','哈布斯堡治下的南尼德兰','德布利所在的受压群体以信仰告白说明所信。比利时信条把教会的信仰和公共生活连在一起。','50.605,3.389',21,74,'彼前3:13–17'),
    ('1563','海德堡','普法尔茨，内卡河畔','要理问答以可教、可背、可讲的形式组织信仰，让家庭、学校和讲台能用同一骨架复述。','49.399,8.673',65,105,'申6:4–9'),
    ('1618–1619','多德雷赫特','尼德兰共和国，河港城市','多特大会集中处理抗辩派提出的救恩争议。海内外改革宗代表参与，大会回应见《多特信经》。','51.813,4.668',35,25,'罗9:6–18'),
]

def tx(text):
    return rich(text, False)

def summary(question, answer):
    return f'<details class="doc-recall"><summary>{E(question)}</summary><p>{tx(answer)}</p></details>'

def memory(mid, title, rows, groups, sec, index=2):
    items = [dict(e=row[1], s=row[index], f=row[index], k=row[index], g=min(i//3,len(groups)-1), h=f'#{sec}{row[0]}')
             for i,row in enumerate(rows)]
    return mm.build(mid,title,groups,items,cols=5,ico='◇',fn='doctrine.html')

def scripture_cards(rows, prefix):
    return ''.join(f'<article class="doc-entry" id="{prefix}{key}"><span class="doc-icon" aria-hidden="true">{icon}</span>'
                   f'<div><h4>{E(name)}</h4><p><strong>{E(definition)}</strong></p><p>{tx(detail)}</p>'
                   f'<p class="doc-links">{tx(ref)} <a href="{url}">{E(conf)} ↗</a></p></div></article>'
                   for key,icon,name,definition,ref,detail,conf,url in rows)

def compare(headers, rows):
    return '<div class="doc-compare" role="list">' + ''.join(
        '<article role="listitem"><h4>'+E(label)+'</h4><dl>'+''.join(f'<div><dt>{E(h)}</dt><dd>{tx(t)}</dd></div>' for h,t in zip(headers,values))+'</dl></article>'
        for label, *values in rows) + '</div>'

def history():
    dots = ''.join(f'<g class="doc-pin" data-stage="{i}"><circle cx="{x}" cy="{y}" r="5"/><text x="{x+8}" y="{y+4}">{i+1}</text></g>'
                   for i,(_,_,_,_,_,x,y,_) in enumerate(HISTORY))
    controls = ''.join(f'<button type="button" data-story-index="{i}" aria-pressed="{str(i==0).lower()}"><time>{date}</time>{city}</button>'
                       for i,(date,city,*_) in enumerate(HISTORY))
    places = []
    for i,(date,city,region,description,coords,_,__,ref) in enumerate(HISTORY):
        lat,lon=coords.split(',')
        places.append(f'<article class="doc-place" id="place-{i}"><p class="doc-era">{date} · {region}</p><h4>{city}</h4><p>{description}</p>'
                      f'<p class="doc-links">{tx(ref)} <a href="https://www.openstreetmap.org/?mlat={lat}&amp;mlon={lon}#map=10/{lat}/{lon}" target="_blank" rel="noopener">现代地图 ↗</a></p></article>')
    return f'''<div class="doc-map" data-doc-story>
<figure>
<svg viewBox="0 0 115 124" role="img" aria-label="西北欧示意图：低地在西、维滕贝格与海德堡在东">
  <path class="doc-water" d="M0 0h44L33 9l1 13-12 13-8 4-14 15z"/>
  <path class="doc-river" d="M88 124Q73 111 69 100T61 72Q56 54 47 38T31 28M0 88q18-17 31-9t23 10"/>
  <polyline class="doc-path" points="81,22 21,74 65,105 35,25"/>
  {dots}<text x="100" y="17" class="doc-north">↑ 北</text>
</svg><figcaption>现代位置的示意图。虚线连接四个历史节点，河流轮廓已简化。</figcaption></figure>
<div><div class="doc-stops" role="group" aria-label="选择历史节点">{controls}</div>
<div class="doc-places">{''.join(places)}</div><button class="doc-play" type="button" aria-pressed="false">▷ 播放四站</button></div></div>'''

def build():
    out = ['''<section class="hero doc-hero"><div class="doc-hero-inner"><p class="doc-label">圣经神学 · 圣约与信条</p>
<h1>律法与救恩</h1><p class="lead">神要求什么？基督成就什么？圣灵怎样使人活出感恩？</p>
<div class="doc-fast"><a href="#solas">▤ 五大唯独</a><a href="#dort-five">✿ 多特五要点</a><a href="#law">⚖ 律法与福音</a><a href="#saved">♧ 称义与成圣</a></div></div>
<div class="doc-hero-diagram" aria-label="救恩脉络"><span>律法<br><b>显明罪</b></span><span>基督<br><b>成就义</b></span><span>圣灵<br><b>结善果</b></span></div></section>''']
    out += [h2('solas','▤','五大唯独 · 权柄、源头、中保、领受、目的')]
    groups=[('准则与领受','#7aa69c','谁说了算，怎样领受'),('中保与目的','#be8d71','靠谁得救，荣耀归谁')]
    out += [memory('five-solas','五大唯独',SOLAS,groups,'sola-')]
    out += ['<p>可以按五个问题复述：<b>何处知道？从何而来？靠谁？怎样领受？为了谁？</b> 这五句是更正教改教信念的归纳。信条的具体论述见各项后的原文入口。</p>']
    rows=[(k,i,n,f'{latin} · {question}',ref,d,conf,url) for k,i,n,latin,question,ref,d,conf,url in SOLAS]
    out += ['<div class="doc-entries">'+scripture_cards(rows,'sola-')+'</div>']
    out += [summary('信心与恩典有何不同？','恩典说明救恩白白来自神；信心说明罪人怎样领受基督。比较弗2:8–10与罗4:4–8。')]
    out += [h2('dort-five','✿','多特五要点 · 从罪中无能到蒙保守')]
    out += [memory('dort-recall','TULIP 与多特原序',DORT,[('罪的处境与拣选','#95788f','人的处境与神的旨意'),('救赎、呼召与保守','#648496','救恩落实到信徒')],'dort-')]
    out += ['<div class="doc-order"><p><b>TULIP 记忆顺序</b> <span>T → U → L → I → P</span></p><p><b>原书顺序</b> <span>I 拣选（U） → II 救赎（L） → III/IV 败坏与归正（T、I） → V 保守（P）</span></p></div>']
    for key,icon,name,division,question,ref,detail,caution,url in DORT:
        out += [f'<article class="doc-entry" id="dort-{key}"><span class="doc-icon" aria-hidden="true">{icon}</span><div><h4>{name}</h4><p><strong>{question}</strong> {detail}</p><p class="doc-note">{caution}</p><p class="doc-links">{tx(ref)} <a href="{url}">多特 {division} ↗</a></p></div></article>']
    out += [summary('为什么五大唯独与 TULIP 容易混淆？','两组都有恩典主题。五大唯独勾勒改教信念与救恩根基；多特五要点集中回应拣选、基督之死的果效、归正与坚忍。唯独恩典的范围广于有效恩召。')]
    out += [h2('law','⚖','什么是律法 · 先问经文中的用法')]
    law_items=[('bible','▤','摩西五经'),('sin','⌕','显明罪'),('fulfilled','✝','基督成全'),('thanks','♧','感恩生活')]
    out += [mm.build('law-uses','律法的用法',[('正典与定罪','#b58864','圣约历史中的处境'),('成全与感恩','#6b9f89','基督与新生命')],[dict(e=i,s=l,f=l,k=l,h='#law-'+k,g=j//2) for j,(k,i,l) in enumerate(law_items)],ico='⚖',fn='doctrine.html')]
    out += ['<p class="doc-note"><strong>读法：</strong>「律法」可指摩西五经、神所颁的诫命或摩西之约下的安排。须先由段落决定词义；律法的善与罪人借律法称义的无能应同时记住。</p>']
    law_rows=[
        ('bible','正典与圣约','路24:44–47；出20:1–17','五经作为见证。西奈的诫命以神把百姓领出埃及为前提；整卷摩西律法也指向基督。'),
        ('sin','照见罪责','罗3:19–20；罗7:7–13','命令显出罪，使人无可推诿。民事秩序还能约束外在恶行，唯有圣灵更新内心。'),
        ('fulfilled','礼仪归于成全','加3:17–29；来10:1–14','律法在应许之后颁布，不能废去应许。献祭的影儿在基督一次献上自己时达到目的。'),
        ('thanks','规范感恩生活','太5:17–20；罗13:8–10；多2:11–14','基督显明诫命的深度。蒙恩者在圣灵里以爱回应；恩典催生顺服。')]
    out += ['<div class="doc-entries">'+''.join(f'<article class="doc-entry" id="law-{k}"><span class="doc-icon" aria-hidden="true">{law_items[i][1]}</span><div><h4>{label}</h4><p>{detail}</p><p class="doc-links">{tx(ref)}</p></div></article>' for i,(k,label,ref,detail) in enumerate(law_rows))+'</div>']
    out += [compare(['经文焦点','同读所得'],[
        ['罗马书 3 × 13','罗3:19–28问罪人怎样被神称义；罗13:8–10问蒙恩者怎样爱邻舍。','先分清称义的根据和生活的规范。'],
        ['耶利米书 31 × 希伯来书 8','耶31:31–34应许内在更新与赦罪；来8:6–13以基督的中保职分解释新约。','新约同时带来赦罪与神把律法写在心里。'],
        ['海德堡要理问答','第3–5问用律法认识愁苦；第86–91问转向感恩与善工；第115问把知罪与求更新相连。','由知罪转向基督，由在基督里蒙恩转向感恩。'],
    ])]
    out += [h2('saved','♧','什么是救恩 · 称义与成圣如何相连')]
    out += [memory('saved-map','救恩的五个关键词',TERMS,[('根源与地位','#6c9f93','救恩、恩典、称义'),('更新与可见果效','#a97b70','成圣、果子')],'term-')]
    out += ['<div class="doc-sequence" aria-label="救恩脉络"><b>基督完成救赎</b><span>→</span><b>圣灵使人与基督联合</b><span>→</span><b>称义、得儿女名分、成圣</b><span>→</span><b>结出果子，盼望得荣</b></div>']
    out += ['<div class="doc-entries">'+scripture_cards(TERMS,'term-')+'</div>']
    out += [compare(['身份或过程','经文辨析'],[
        ['称义 × 成圣','称义关乎神对罪人的判定；成圣关乎神使信徒分别为圣并更新其生活。两者同源于与基督联合。','罗5:1–2对读罗6:8–14：先读神所赐的平安，再看向罪死、向神活的生活。'],
        ['保罗 × 雅各','罗4:1–8问人在神面前凭什么被算为义；雅2:14–26问没有行动的自称信心能否救人。','对照创15:6与创22:1–18：神先算亚伯拉罕为义，后来献以撒的顺服显明他信。'],
        ['救恩根基 × 救恩果子','基督的义是根基；悔改、爱、善工是圣灵在人身上的可见果子。','弗2:8–10与加5:22–25连读：问哪一动词描述神的作为，哪一句描述信徒的行动。'],
    ])]
    out += [summary('用一句话分清救恩、恩典、称义、成圣与果子。','救恩是神在基督里所作的全程拯救；恩典是施恩的源头；称义是神的判定；成圣是圣灵的更新；果子是更新在生活中的显明。')]
    out += [h2('reformation-map','⌖','四个地点看信条怎样形成'),history()]
    transcript = ''.join(f'<li>{d} · {city}。{detail}</li>' for d,city,_,detail,*_ in HISTORY)
    out += [f'<details class="doc-recall doc-film"><summary>▷ 16 秒复习短片 · 改教四站</summary><video class="doc-video" controls playsinline preload="none" width="720" height="406" poster="assets/media/reformation-recap.webp" aria-label="无声动画，中文字幕复习改教时期四个地点"><source src="assets/media/reformation-recap.mp4" type="video/mp4"></video><ol class="doc-transcript">{transcript}</ol></details>']
    out += ['<p><a href="covenant.html">↗ 圣约神学的完整脉络</a> · <a href="geography.html">↗ 圣经历史地理地图</a> · <a href="creeds.html">↗ 三份信经干净阅读与背诵</a></p>']
    out += [prov('释读与记忆提示为本站编写。信条依据 <a href="https://ccifellowship.org/books/book-of-praise/confessions/heidelberg-catechism">CCI 海德堡要理问答</a>、<a href="https://www.ccifellowship.org/index.php/books/book-of-praise/confessions/the-belgic-confession">CCI 比利时信条</a>、<a href="https://ccifellowship.org/books/book-of-praise/confessions/canons-of-dort">CCI 多特信经</a>。历史背景参 <a href="https://calvin.edu/meeter-center/events/past-conferences-and-exhibits">Calvin University · Meeter Center</a>。')]
    return page('doctrine.html','律法与救恩 · 五大唯独、多特五要点、称义与成圣',''.join(out),
                scripts=f'<script src="assets/js/doctrine.js" defer></script>')
