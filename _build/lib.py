import json,re,html
V='v24'; DATE='2027-01-02'
import os
HERE=os.path.dirname(os.path.abspath(__file__))
CCI=os.path.join(HERE,'data','cci')+'/'
SITE=os.path.dirname(HERE)+'/'
CR=json.load(open(CCI+'creeds.json')); BC=json.load(open(CCI+'belgic.json')); HC=json.load(open(CCI+'heidelberg.json')); DT=json.load(open(CCI+'dort.json'))
HCQ={q['q']:(q,ld) for ld in HC['lordsdays'] for q in ld['questions']}
BCA={a['number']:a for a in BC['articles']}
E=html.escape
def sup(t): return re.sub(r'\^(\d+)',r'<sup>\1</sup>',E(t))
def paras(t): return ''.join('<p>'+sup(p.strip()).replace('\n','<br>')+'</p>' for p in t.strip().split('\n\n') if p.strip() and not p.strip().startswith('- '))
def refs(r): return '<ol class="refs">'+''.join(f'<li>{E(x)}</li>' for x in r)+'</ol>' if r else ''
def hc(n,open_=False,show_refs=True):
    q,ld=HCQ[n]
    return f'<details class="dx conf-d"{" open" if open_ else ""}><summary>📘 海德堡要理问答 第{n}问 <span class="tag" style="color:var(--vio)">{E(ld["title"])}</span></summary><div class="in"><div class="conf"><!--PK:cci--><a class="srcic" href="{ld["url"]}" target="_blank" rel="noopener" title="原文：ccifellowship.org · {E(ld["title"])}">原文 ↗</a><p><b>{sup(q["question"])}</b></p>{paras(q["answer"])}{refs(q["refs"]) if show_refs else ""}</div></div></details>'
def bc(n,open_=False):
    a=BCA[n]
    return f'<details class="dx conf-d"{" open" if open_ else ""}><summary>📗 比利时信条 {E(a["title"])}</summary><div class="in"><div class="conf"><!--PK:cci--><a class="srcic" href="{a["url"]}" target="_blank" rel="noopener" title="原文：ccifellowship.org · 比利时信条">原文 ↗</a>{paras(a["text"])}{refs(a["refs"])}</div></div></details>'
def dort(h,n,open_=False):
    hd=DT['heads'][h]; a=[x for x in hd['articles'] if x['number']==n][0]
    return f'<details class="dx conf-d"{" open" if open_ else ""}><summary>📕 多特信经 · {E(hd["title"])} · {E(a["title"])}</summary><div class="in"><div class="conf"><!--PK:cci--><a class="srcic" href="{a["url"]}" target="_blank" rel="noopener" title="原文：ccifellowship.org · 多特信经">原文 ↗</a>{paras(a["text"])}{refs(a["refs"])}</div></div></details>'
def confref(spec):
    """spec like 'HC1,BC12,DT0.7' -> html"""
    out=[]
    for s in [x.strip() for x in spec.split(',') if x.strip()]:
        if s.startswith('HC'): out.append(hc(int(s[2:])))
        elif s.startswith('BC'): out.append(bc(int(s[2:])))
        elif s.startswith('DT'): h,n=s[2:].split('.'); out.append(dort(int(h),int(n)))
    return ''.join(out)
def conflabel(s):
    if s.startswith('HC'): return f'海德堡{s[2:]}问'
    if s.startswith('BC'): return f'比利时{s[2:]}条'
    h,n=s[2:].split('.'); return f'多特{["一","二","三四","五"][int(h)]}·{n}'
GROUPS=[('1','66','📚',[('index.html','📚','66卷书','书架·逐卷13项解读'),('books-matrix.html','🧭','66卷速查总表','一表看全·基督·圣约·钥节'),('canon-guide.html','📜','正典与使用说明','本书说明·十类速览·正典排列·出处'),('overview-66.html','📖','66卷一句话速览','OverviewBible双语·书卷图标·英文原文'),('bible-authors.html','✍️','35位圣经作者','OverviewBible双语·人物肖像·执笔书卷')]),
 ('2','记忆','🗺️',[('memory-maps.html','🗺️','66卷记忆总览','多级筛选·全本1189章瞬搜·十大文体入口'),('mm-law.html','⚖️','律法书','5卷·187章 · 创出利民申'),('mm-history.html','🏛️','历史书','12卷·249章 · 书士得撒王代拉尼斯'),('mm-poetry.html','🎼','诗歌智慧书','5卷·243章 · 伯诗(五卷)箴传歌'),('mm-major-prophets.html','🔥','大先知书','5卷·183章 · 赛耶哀结但'),('mm-minor-prophets.html','📯','小先知书','12卷·67章 · 何珥摩俄拿弥鸿哈番该亚玛'),('mm-gospels.html','✝️','福音书','4卷·89章 · 太可路约'),('mm-acts.html','🕊️','使徒行传','1卷·28章 · 耶路撒冷直到地极'),('mm-paul.html','✉️','保罗书信','13卷·87章 · 罗林加弗腓西帖提多门'),('mm-general.html','📨','普通书信','8卷·34章 · 来雅彼约犹'),('mm-revelation.html','👑','启示录','1卷·22章 · 七教会·宝座·新天新地')]),
 ('3','全景','🧭',[('story.html','🧭','救赎大故事','四幕剧·红线·圣经神学'),('covenant.html','🤝','圣约神学','三约·六约·两种施行'),('timeline.html','⏳','时间线·诸王','11时代·8钉子·42王'),('geography.html','🗺️','地理文化','19幅地图·讲解动画+24源实景'),('culture.html','🏺','文化与生活','节期·圣殿·派别·度量衡'),('panorama.html','📜','新旧约全景','刘道顺·救赎史·66卷一卷一句'),('liu.html','📖','全景·原文全书','刘道顺·76篇逐字·重点导读'),('overview.html','🏠','全景总览','学习路线·一页纸·标注系统'),('bible-charts-60.html','🖼️','60张圣经图表','知识库60图·分类筛选·高清缩放·改革宗导读')]),
 ('4','基督与福音','✝️',[('life-of-christ.html','🌟','基督生平','事件×地图联动'),('gospels.html','📗','四福音对照','四幅肖像·段落对照'),('harmony.html','📖','四福音合参','202段·和合本·独有细节'),('acts.html','🕊️','使徒行传·初代教会','AD30–95·旅程动画')]),
 ('5','文体','🧩',[('pentateuch.html','⚖️','摩西五经对照','五经横向×纵向'),('history.html','🏛️','历史书对照','得地→被掳→归回'),('poetry.html','🎼','诗歌智慧书对照','五卷三角度看智慧'),('prophets.html','🔥','先知书对照','17先知×君王×帝国'),('epistles.html','✉️','新约书信对照','21封书信·年代·主题'),('prophetic-genre.html','📯','预言书','圣约诉讼·四大神谕·天启·改革宗解经')]),
 ('6','专题','🔍',[('topics.html','🗂️','专题总览','九组·31专题·记忆地图'),('topics-redemptive.html','🌊','救赎史主线','亚当到基督·后裔·出埃及·预言·审判'),('topics-promise.html','🌱','应许的传递','血脉·家族·余民·外邦人'),('topics-land.html','🏞️','地·国与安息','地·王国·安息'),('topics-worship.html','🏛️','同在与敬拜','圣殿·献祭·节期·祷告·圣灵'),('topics-contrast.html','⚖️','对立与选择','二分全表'),('topics-comfort.html','💚','苦难安慰与智慧','苦难·智慧'),('topics-signs.html','🔢','记号与象征','40·数字·水·名字·预表'),('topics-people.html','👤','人物与图谱','重要人物·各类图谱'),('topics-church.html','⛪','教会·救恩与末世','教会圣礼·基督三职·救恩次序·末世'),('kings-chronicles.html','👑','列王纪×历代志','42王逐王对照'),('compare.html','🔗','跨卷对照','以经解经·引用网络'),('stats.html','📊','圣经统计','章节·类别·引用')]),
 ('7','信条','🕊️',[('creeds.html','🕊️','三大信经','干净阅读·深度对比'),('forms.html','📜','三项联合信条','37条·129问·多特'),('memory.html','🧠','记忆·测验','口诀·闪卡·测验')]),
 ('8','资料','🗂️',[('sources.html','🗂️','资料来源','逐字来源·核对'),('sitemap.html','🗺️','全站导航地图','八大主题·全站页卡·架构图·速查'),('guide.html','📖','使用说明与学习路径','读经路线·记忆地图·标注与背诵'),('overview-visuals.html','🎨','OverviewBible图谱','新约白板·十二支派·66卷字数·圣经知识')])]
PAGES=[(f,i,t) for _,_,_,ps in GROUPS for f,i,t,_d in ps]
PNUM={f:(f'2.{k}' if g=='2' else f'{g}.{k+1}') for g,_,_,ps in GROUPS for k,(f,_i,_t,_d) in enumerate(ps)}
PGRP={f:(g,gn,gi) for g,gn,gi,ps in GROUPS for (f,_i,_t,_d) in ps}
GCIRC='①②③④⑤⑥⑦⑧'
def navhtml(fn):
    o=''
    for g,gn,gi,ps in GROUPS:
        on=any(f==fn for f,*_ in ps)
        links=''.join(f'<a href="{f}" class="{"on" if f==fn else ""}"><span class="pn">{PNUM[f]}</span>{i} {t}<small>{E(d)}</small></a>' for f,i,t,d in ps)
        o+=f'<div class="ng{" on" if on else ""}"><button class="ngb" aria-haspopup="true" aria-expanded="false"><span class="gn">{GCIRC[int(g)-1]}</span><span class="gi">{gi}</span>{gn}<i>▾</i></button><div class="ndd" role="menu"><b class="ndh">{GCIRC[int(g)-1]} {gn}</b>{links}</div></div>'
    return o
def pageshtml(fn):
    o=''
    for g,gn,gi,ps in GROUPS:
        o+=f'<div class="tpg"><b class="tpgh"><span class="gn">{GCIRC[int(g)-1]}</span>{gi} {gn}</b>'+''.join(f'<a href="{f}" class="{"on" if f==fn else ""}"><span class="pn">{PNUM[f]}</span>{i} {t}</a>' for f,i,t,_d in ps)+'</div>'
    return o
def crumbs(fn):
    if fn not in PNUM: return ''
    g,gn,gi=PGRP[fn]; i=[x for x in PAGES if x[0]==fn][0]
    k=[x[0] for x in PAGES].index(fn); pv=PAGES[k-1] if k>0 else None; nx=PAGES[k+1] if k+1<len(PAGES) else None
    top=f'<div class="crumb"><a href="index.html">📖 整本圣经</a><i>›</i><span>{GCIRC[int(g)-1]} {gi} {gn}</span><i>›</i><b>{PNUM[fn]} {i[1]} {i[2]}</b></div>'
    bot='<nav class="pnx">'+(f'<a href="{pv[0]}" class="pv"><small>← 上一页</small><b>{PNUM[pv[0]]} {pv[1]} {pv[2]}</b></a>' if pv else '<span></span>')+(f'<a href="{nx[0]}" class="nx"><small>下一页 →</small><b>{PNUM[nx[0]]} {nx[1]} {nx[2]}</b></a>' if nx else '<span></span>')+'</nav>'
    return top,bot
CN='零一二三四五六七八九十'
def cnum(n):
    if n<=10: return CN[n]
    if n<20: return '十'+CN[n-10]
    return CN[n//10]+'十'+(CN[n%10] if n%10 else '')
def _plain(h):
    h=re.sub(r'<small.*?</small>','',h,flags=re.S); h=re.sub(r'<span class="(ic|sn)">.*?</span>','',h,flags=re.S)
    return html.unescape(re.sub(r'<[^>]+>','',h)).strip()
HRE=re.compile(r'<h([234]) class="h([^"]*)"([^>]*)>(.*?)</h\1>',re.S)
def number(content):
    """number h2/h3/h4.h and return (content, toc entries)"""
    c=[0,0,0]; toc=[]; auto=[0]
    def rep(m):
        lv=int(m.group(1)); cls=m.group(2); at=m.group(3); inner=m.group(4)
        idm=re.search(r'\bid="([^"]+)"',at)
        if not idm: auto[0]+=1; hid=f's{auto[0]}'; at+=f' id="{hid}"'
        else: hid=idm.group(1)
        nm=re.search(r'data-num="([^"]*)"',at); tm=re.search(r'data-toc="([^"]*)"',at)
        if 'mmh' in cls:
            txt=html.unescape(tm.group(1)) if tm else _plain(inner); toc.append((lv,hid,'',txt)); return f'<h{lv} class="h{cls}"{at}>{inner}</h{lv}>'
        if lv==2: c[0]+=1;c[1]=0;c[2]=0; num=cnum(c[0])+'、'
        elif lv==3: c[1]+=1;c[2]=0; num=(nm.group(1) if nm else str(c[1]))+'.'
        else:
            c[2]+=1; num=f'{c[1]}.{c[2]}'
        if lv==3 and nm: c[1]=int(nm.group(1)) if nm.group(1).isdigit() else c[1]
        if lv==4 and nm: num=nm.group(1)
        if 'nonum' in cls: num=''
        txt=html.unescape(tm.group(1)) if tm else _plain(inner)
        icm=re.search(r'<span class="ic">(.*?)</span>',inner,re.S)
        if lv==2 and icm and not tm: txt=_plain(icm.group(1))+' '+txt
        if 'notoc' not in cls: toc.append((lv,hid,num,txt))
        sn=f'<span class="sn">{num}</span>' if num else ''
        if '<span class="ic">' in inner: inner=re.sub(r'(<span class="ic">.*?</span>)',lambda x:x.group(1)+sn,inner,count=1,flags=re.S)
        else: inner=sn+inner
        return f'<h{lv} class="h{cls}"{at}>{inner}</h{lv}>'
    return HRE.sub(rep,content),toc
def toctree(toc):
    roots=[];stack=[]
    for lv,hid,num,txt in toc:
        node={'lv':lv,'id':hid,'num':num,'txt':txt,'ch':[]}
        while stack and stack[-1]['lv']>=lv: stack.pop()
        (stack[-1]['ch'] if stack else roots).append(node); stack.append(node)
    big=len(toc)>40
    def r(nodes,d):
        o=''
        for n in nodes:
            has=bool(n['ch']); closed=' closed' if has and d>=2 and big else ''
            o+=f'<li class="l{min(d,3)}{closed}"><div class="row"><button class="tg{"" if has else " leaf"}" aria-label="展开/收起" tabindex="-1">▾</button><a href="#{n["id"]}"><span class="n">{E(n["num"])}</span>{E(n["txt"])}</a></div>'
            if has: o+=('<template class="tl"><ul>'+r(n['ch'],d+1)+'</ul></template>') if closed else ('<ul>'+r(n['ch'],d+1)+'</ul>')
            o+='</li>'
        return o
    return '<ul class="tree">'+r(roots,1)+'</ul>'
def _strip(t): return re.sub(r'\^\d+','',t)
SRC={}
for _n,(_q,_ld) in HCQ.items(): SRC['HC%d'%_n]=(_strip(_q['answer']),_ld['url'],'海德堡要理问答第%d问'%_n)
for _n,_a in BCA.items(): SRC['BC%d'%_n]=(_strip(_a['text']),_a['url'],'比利时信条第%d条'%_n)
SRC['AP']=(CR['apostles']['text'],CR['apostles']['url'],'使徒信经');SRC['NI']=(CR['nicene']['text'],CR['nicene']['url'],'尼西亚信经');SRC['AT']=(CR['athanasian']['text'],CR['athanasian']['url'],'亚他那修信经')
for _i,_h in enumerate(DT['heads']):
    for _a in _h['articles']:
        if isinstance(_a.get('number'),int): SRC[f'DT{_i}_{_a["number"]}']=(_strip(_a['text']),_a['url'],'多特信经·'+_h['title'][:6]+('·错谬反驳' if _a['title'].startswith('错谬') else '第%d条'%_a['number']))
QUOTES=[]
EMR=[(r'\*\*(.+?)\*\*',r'<b class="k">\1</b>'),(r'==(.+?)==',r'<mark class="hy">\1</mark>'),(r'%%(.+?)%%',r'<mark class="hg">\1</mark>'),
     (r'!!(.+?)!!',r'<span class="uw">\1</span>'),(r'\+\+(.+?)\+\+',r'<span class="ug">\1</span>'),(r'\^\^(.+?)\^\^',r'<span class="ub">\1</span>'),
     (r'\[\[(.+?)\]\]',r'<span class="cx">\1</span>'),(r'~~(.+?)~~',r'<span class="cr">\1</span>'),
     (r'@@(.+?)@@',r'<span class="must">\1</span>'),(r';;(.+?);;',r'<span class="ud">\1</span>'),(r'__(.+?)__',r'<span class="uo">\1</span>'),(r'\$\$(.+?)\$\$',r'<mark class="hb">\1</mark>'),(r'&lt;&lt;(.+?)&gt;&gt;',r'<span class="kch">\1</span>')]
REFRE=re.compile(r'(?<![\d:新旧立守背盟之圣])((?:撒上|撒下|王上|王下|代上|代下|林前|林后|帖前|帖后|提前|提后|彼前|彼后|约一|约二|约三|[创出利民申书士得拉尼斯伯诗箴传歌赛耶哀结但何珥摩俄拿弥鸿哈番该亚玛太可路约徒罗加弗腓西多门来雅犹启])\d{1,3}:\d{1,3}(?:[–\-]\d{1,3}(?::\d{1,3})?)?)(?![\d])')
TERMS=[
    ('恩典之约', re.compile(r'恩典之约')),
    ('行为之约', re.compile(r'行为之约')),
    ('救赎之约', re.compile(r'救赎之约')),
    ('亚伯拉罕之约', re.compile(r'亚伯拉罕之约')),
    ('摩西之约', re.compile(r'摩西之约')),
    ('西奈之约', re.compile(r'西奈之约')),
    ('大卫之约', re.compile(r'大卫之约')),
    ('挪亚之约', re.compile(r'挪亚之约')),
    ('新约应许', re.compile(r'新约应许')),
    ('因信称义', re.compile(r'因信称义')),
    ('道成肉身', re.compile(r'道成肉身')),
    ('受苦的仆人', re.compile(r'受苦的仆人')),
    ('三位一体', re.compile(r'三位一体')),
    ('神的主权', re.compile(r'神的主权')),
    ('代赎', re.compile(r'代赎')),
    ('中保', re.compile(r'(?<![暗家手心判狱难危])中保(?![有持护留存守全])')),
    ('预表', re.compile(r'预表')),
    ('护理', re.compile(r'(?<![医护养])护理(?![师员床院])')),
    ('拣选', re.compile(r'拣选')),
    ('归算', re.compile(r'归算')),
]
DATERE=re.compile(r'(?<![\d\^])((?:约|主前|主后|公元前|AD ?)?\d{2,4}(?:[–\-]\d{2,4})?(?: ?BC| ?AD|年代?))(?![\d\^])')
def em(t,auto=True):
    """escape + emphasis markup (no quote handling)"""
    x=E(t).replace('&#x27;',"'")
    if auto:
        x=DATERE.sub(lambda m:'^^'+m.group(1)+'^^' if re.search(r'BC|AD|主前|主后|公元前|年',m.group(1)) else m.group(1),x)
        seen=set()
        for w,rx in TERMS:
            if w in x and w not in seen and '[['+w not in x:
                m=rx.search(x)
                if m:
                    s,e=m.start(),m.end()
                    # skip if inside an existing [[...]] span
                    if x.rfind('[[',0,s) <= x.rfind(']]',0,s):
                        x=x[:s]+'[['+m.group(0)+']]'+x[e:]; seen.add(w)
    for p,r in EMR: x=re.sub(p,r,x)
    x=x.replace('^^','')
    x=REFRE.sub(r'<span class="rf">\1</span>',x)
    return x
def rich(t,auto=True):
    ph=[]
    def rep(m):
        k,txt=m.group(1),m.group(2); src,url,lab=SRC[k]
        if txt not in src: raise SystemExit('QUOTE NOT VERBATIM: %s %s'%(k,txt))
        QUOTES.append((k,txt))
        ph.append(f'“<span class="key">{E(txt)}</span>”<a class="tag" style="color:var(--vio)" href="{url}" target="_blank" rel="noopener">{lab}</a>')
        return f'\x00{len(ph)-1}\x00'
    t2=re.sub(r'\{\{(\w+)\|(.+?)\}\}',rep,t)
    out=em(t2,auto)
    return re.sub(r'\x00(\d+)\x00',lambda m:ph[int(m.group(1))],out)
CO={'core':('💎','核心'),'xc':('✝️','基督'),'hardc':('⚠️','难点'),'trap':('🚫','易错'),'mnc':('🧠','口诀'),'app':('🌱','应用'),'info':('ℹ️','背景'),'conf':('📚','认信')}
def co(typ,body,label=None,cls=''):
    ic,lb=CO[typ]
    lbl='' if label=='' else f'<span class="lb">{ic} {label or lb}</span>'
    return f'<div class="co {typ} {cls}">{lbl}{body}</div>'
# v10: legend grouped by memorization tier (what to memorize → understand → anchor → contrast → grace), plus how to use 背诵模式
_LG=[('💎','核心本质','大字号 + 清透暖金底纹 + 下划线',[('<mark class="hy">核心本质句</mark>','中心命题·重点'),('<span class="must">必背</span>','逐字背诵'),('<span class="mnf">口诀</span>','记忆口诀'),('<span class="kch">核心章</span>','核心章·钥节')]),
 ('✝️','基督与三一','鲜明玫红字色 + 极淡粉底',[('<span class="mk-christ">基督与三一</span>','救赎核心·位格'),('<b class="k">关键词</b>','正文核心词'),('<span class="key">“信条引文”</span>','逐字认信引用')]),
 ('🤝','圣约与术语','清新翡翠绿 + 细虚线',[('<span class="mk-cov">圣约与救恩</span>','圣约·圣礼·教会'),('<span class="cx">神学术语</span>','改革宗专词'),('<span class="ug">恩典应许</span>','恩典与回应'),('<mark class="hg">应用答案</mark>','正统应用')]),
 ('🔗','逻辑与定义','晴空蓝细线 · 靛紫双下线',[('<span class="mk-logic">逻辑枢轴</span>','转折·递进·因果'),('<span class="mk-def">关键定义</span>','大字号双线锚点'),('<span class="ub">历史年代</span>','时间锚点'),('<span class="rf">罗8:28</span>','点击弹出经文')]),
 ('⚠️','辨析与防错','珊瑚红波浪线：分清真伪',[('<span class="uw">易错·异端</span>','避坑与反驳'),('<span class="cr">罪与审判</span>','堕落与警示'),('<span class="uo">对比差异</span>','概念辨析')])]
LEGEND_EM=('<div class="legend-em">'+''.join(f'<div class="lgrp"><b class="lgh">{ic} {t}<small>{d}</small></b><div class="lgi">'+''.join(f'<span class="it">{a} {b}</span>' for a,b in items)+'</div></div>' for ic,t,d,items in _LG)
 +'<div class="lgrp lgco"><b class="lgh">🗂️ 框<small>整段的性质</small></b><div class="lgi pills">'+''.join(f'<span class="pill co {k}">{v[0]}{v[1]}框</span>' for k,v in CO.items())+'</div></div>'
 +'<p class="lgtip">🖍️ <b>12套标记体系 × 12套配色一键切换</b>（右上角 🎨 设置面板）：支持 ✏️ 水彩荧光 · ✒️ 彩色钢笔 · 📐 逻辑导图 · 🧠 闪记层次 · 📜 古典朱批 · 🌈 彩虹卡片 · 🎨 彩字清韵 · 📏 线条秩序 · 🏛️ 讲台大纲 · 🌸 柔雾雅笺 · 🎗️ 书签色带 · 🎓 经院批注 及 📄 关闭标记，并内置 16 套精美主题与 6 个可切换圣经来源。</p></div>')
_MINI=[('<mark class="hy">核心本质</mark>','大号底纹'),('<span class="mk-christ">基督三一</span>','玫红淡底'),('<span class="mk-cov">圣约术语</span>','翡翠虚线'),('<span class="mk-logic">逻辑枢轴</span>','晴空细线'),('<span class="mk-def">关键定义</span>','靛紫双线'),('<span class="uw">辨析防错</span>','珊瑚波浪')]
def _legend_mini_html():
    return '<div class="lgmini" role="note" aria-label="标注图例速览"><b>🎨</b>'+''.join(f'<span>{a}<small>{b}</small></span>' for a,b in _MINI)+'</div>'
def legend_mini():
    """v15: emits marker so provsec() places the legend unobtrusively at the very bottom of the page."""
    return '<!--LEG:mini-->'
def legend_box(open_=False):
    """v15: emits marker so provsec() places the legend unobtrusively at the very bottom of the page."""
    return '<!--LEG:full-->'
def wrap_sections(c):
    parts=re.split(r'(?=<h2 class="h)',c)
    def bal(p): return all(p.count('<'+t)==p.count('</'+t+'>') for t in ('div','section','details','article','figure','table'))
    if not all(bal(p) for p in parts): return c
    return ''.join(p if not p.startswith('<h2') else f'<section class="blk">{p}</section>' for p in parts)
# v10: single theme registry — (key, icon, name, bg, accent, ink, light?, tagline). Init script, picker and app.js all derive from it.
THEMES=[('dawn','🌅','晨曦米白','#f6f3ec','#9a6200','#1a1f36',1,'默认浅色'),('parchment','📜','羊皮古卷','#f7efe0','#8c4a12','#261b10',1,'古典羊皮'),
 ('celadon','🏺','青瓷玉润','#ebf3f0','#1f6e62','#132a26',1,'宋瓷温润'),('mist','☁️','云雾雅灰','#f1f3f7','#3b5998','#1c2434',1,'清雅灰蓝'),
 ('jade','🍃','翡翠清新','#eaf6f0','#04875a','#0d2a21',1,'清爽护眼'),('amber','☀️','暖阳琥珀','#fbf3e4','#b35f00','#2a1c0c',1,'温暖明亮'),
 ('sakura','🌸','樱花粉雾','#fcf2f5','#c2306e','#2c1520',1,'柔美轻盈'),('sepia','📔','墨纸书卷','#f4ecd8','#8a5a10','#2b2418',1,'纸书长读'),
 ('spring','🌷','春日晴空','#f2f9ff','#c4205f','#14213d',1,'明快多彩'),('night','🌌','星空深蓝','#060a1c','#ffcb5c','#edf0fb',0,'经典夜读'),
 ('walnut','🪵','胡桃书房','#17120e','#e4b26b','#f3ece1',0,'暖木静读'),('ruby','👑','红宝石宫廷','#1c0711','#ffd27a','#fbeef2',0,'庄重华丽'),
 ('violet','🔮','紫罗兰暮光','#140b28','#ffc76b','#f1ecfb',0,'暮色沉静'),('ocean','🌊','深海青蓝','#031a22','#33e3d9','#e8f7fa',0,'深邃清凉'),
 ('aurora','🌈','极光霓彩','#050f1a','#3dffb0','#eefaf6',0,'活泼鲜明'),('contrast','🔆','高对比护眼','#0b0a08','#ffd400','#fffaf0',0,'最大对比')]
THEME_RE='|'.join(t[0] for t in THEMES); THEME_LIGHT=','.join(f'{t[0]}:1' for t in THEMES if t[6])
def _tsw(k,ic,n,bg,ac,ink,lt,tag): return (f'<button data-theme="{k}" data-bg="{bg}"'+(' data-light="1"' if lt else '')+f' style="--sw:{bg};--sa:{ac};--si:{ink}" aria-label="{n}">'
    f'<span class="pv" aria-hidden="true"><i></i><i></i><i></i><em></em></span><b>{ic} {n}</b><small>{tag}</small></button>')
HDR=('''<button class="ibtn nvh" id="navHide" title="收起顶栏（向上滑动或点顶部小把手可再显示）" aria-label="收起顶栏" aria-controls="topbar"><svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 14.5l6-6 6 6"/></svg></button>'''
 '''<button class="ibtn" id="tpBtn" title="设置中心：16主题 · 12×12标记 · 阅读辅助 · 6圣经源" aria-label="设置中心" aria-expanded="false">🎨</button>'''
 '''<div class="tpanel" id="tpanel" hidden>'''
 '''<div class="tptabs" role="tablist" aria-label="设置分类">'''
 '''<button type="button" role="tab" data-tptab="theme" class="on" aria-selected="true">🎨 主题<small>16</small></button>'''
 '''<button type="button" role="tab" data-tptab="mark" aria-selected="false">🖍️ 标记<small>12×12</small></button>'''
 '''<button type="button" role="tab" data-tptab="read" aria-selected="false">👁️ 阅读</button>'''
 '''<button type="button" role="tab" data-tptab="bible" aria-selected="false">📖 圣经<small>6源</small></button>'''
 '''</div>'''
 '''<div class="tppane on" data-tppane="theme"><b class="tpt">🎨 16 套精美主题配色（默认浅色·按钮底色即主题色）</b><div class="tsw">{tsw}</div></div>'''
 '''<div class="tppane" data-tppane="mark" hidden><b class="tpt">🖍️ 12 套标记系统（一键切换）</b><div class="mkseg" role="radiogroup" aria-label="全文标记系统">'''
 '''<button type="button" role="radio" data-mark="highlighter" aria-checked="true">✏️ 水彩荧光<small>水平刷色·柔和层次</small></button>'''
 '''<button type="button" role="radio" data-mark="pen" aria-checked="false">✒️ 彩色钢笔<small>零底色·多线钢笔</small></button>'''
 '''<button type="button" role="radio" data-mark="logic" aria-checked="false">📐 逻辑导图<small>胶囊枢轴·论证骨架</small></button>'''
 '''<button type="button" role="radio" data-mark="flash" aria-checked="false">🧠 闪记层次<small>核心放大·2秒抓取</small></button>'''
 '''<button type="button" role="radio" data-mark="classic" aria-checked="false">📜 古典朱批<small>红黑靛蓝·古籍研读</small></button>'''
 '''<button type="button" role="radio" data-mark="prism" aria-checked="false">🌈 彩虹卡片<small>六色毛玻璃色卡</small></button>'''
 '''<button type="button" role="radio" data-mark="colorink" aria-checked="false">🎨 彩字清韵<small>纯彩字层次·零框线</small></button>'''
 '''<button type="button" role="radio" data-mark="underline" aria-checked="false">📏 线条秩序<small>六种几何下划线</small></button>'''
 '''<button type="button" role="radio" data-mark="sermon" aria-checked="false">🏛️ 讲台大纲<small>双线核心·框式连接</small></button>'''
 '''<button type="button" role="radio" data-mark="pastel" aria-checked="false">🌸 柔雾雅笺<small>轻盈柔雾全胶囊</small></button>'''
 '''<button type="button" role="radio" data-mark="ribbon" aria-checked="false">🎗️ 书签色带<small>左竖彩条·渐变柔底</small></button>'''
 '''<button type="button" role="radio" data-mark="academic" aria-checked="false">🎓 经院批注<small>衬线双线·严谨批注</small></button>'''
 '''<button type="button" role="radio" data-mark="off" class="mk-off" aria-checked="false">📄 关闭标记<small>纯净无标注正文</small></button>'''
 '''</div><b class="tpt">🎨 12 套标记配色方案</b><div class="mpseg" role="radiogroup" aria-label="标记配色方案">'''
 '''<button type="button" role="radio" data-mp="fresh" aria-checked="true"><i class="mpd" style="--d1:#f59e0b;--d2:#10b981;--d3:#0ea5e9"></i>🌿 清新森系</button>'''
 '''<button type="button" role="radio" data-mp="warm" aria-checked="false"><i class="mpd" style="--d1:#d97706;--d2:#e11d48;--d3:#059669"></i>☀️ 暖阳书卷</button>'''
 '''<button type="button" role="radio" data-mp="jewel" aria-checked="false"><i class="mpd" style="--d1:#2563eb;--d2:#059669;--d3:#be123c"></i>💎 宝石典雅</button>'''
 '''<button type="button" role="radio" data-mp="ink" aria-checked="false"><i class="mpd" style="--d1:#475569;--d2:#b45309;--d3:#0f766e"></i>🖋️ 极简雅墨</button>'''
 '''<button type="button" role="radio" data-mp="morandi" aria-checked="false"><i class="mpd" style="--d1:#5b7a9d;--d2:#a36a76;--d3:#547a67"></i>🌫️ 莫兰迪雾</button>'''
 '''<button type="button" role="radio" data-mp="sakura" aria-checked="false"><i class="mpd" style="--d1:#d6336c;--d2:#e67700;--d3:#2b8a6e"></i>🌸 樱花春晓</button>'''
 '''<button type="button" role="radio" data-mp="celadon" aria-checked="false"><i class="mpd" style="--d1:#1f6e62;--d2:#2b6cb0;--d3:#9c6615"></i>🏺 松柏青瓷</button>'''
 '''<button type="button" role="radio" data-mp="autumn" aria-checked="false"><i class="mpd" style="--d1:#c2410c;--d2:#b45309;--d3:#15803d"></i>🍁 琥珀秋枫</button>'''
 '''<button type="button" role="radio" data-mp="wisteria" aria-checked="false"><i class="mpd" style="--d1:#7c3aed;--d2:#be185d;--d3:#0284c7"></i>🪻 紫藤暮色</button>'''
 '''<button type="button" role="radio" data-mp="seasalt" aria-checked="false"><i class="mpd" style="--d1:#0369a1;--d2:#0f766e;--d3:#b45309"></i>🧊 海盐冰蓝</button>'''
 '''<button type="button" role="radio" data-mp="cinnabar" aria-checked="false"><i class="mpd" style="--d1:#b91c1c;--d2:#166534;--d3:#1d4ed8"></i>🏮 丹朱古卷</button>'''
 '''<button type="button" role="radio" data-mp="matcha" aria-checked="false"><i class="mpd" style="--d1:#4d7c0f;--d2:#9a3412;--d3:#0e7490"></i>🍵 抹茶竹韵</button>'''
 '''</div></div>'''
 '''<div class="tppane" data-tppane="read" hidden>'''
 '''<b class="tpt">🔠 正文字号</b><div class="rdseg" role="radiogroup" aria-label="正文字号">'''
 '''<button type="button" role="radio" data-fs="92" aria-checked="false">小<small>92%</small></button>'''
 '''<button type="button" role="radio" data-fs="100" aria-checked="true">标准<small>100%</small></button>'''
 '''<button type="button" role="radio" data-fs="110" aria-checked="false">大<small>110%</small></button>'''
 '''<button type="button" role="radio" data-fs="120" aria-checked="false">特大<small>120%</small></button>'''
 '''</div><b class="tpt">↕️ 行距与版宽</b><div class="rdseg rdseg3" role="radiogroup" aria-label="行距松紧">'''
 '''<button type="button" role="radio" data-lh="compact" aria-checked="false">紧凑<small>1.65</small></button>'''
 '''<button type="button" role="radio" data-lh="comfort" aria-checked="true">舒适<small>1.86</small></button>'''
 '''<button type="button" role="radio" data-lh="loose" aria-checked="false">宽松<small>2.08</small></button>'''
 '''</div><div class="rdseg rdseg2" role="radiogroup" aria-label="阅读宽度">'''
 '''<button type="button" role="radio" data-width="full" aria-checked="true">🖥️ 全宽 100%<small>铺满屏幕·默认</small></button>'''
 '''<button type="button" role="radio" data-width="book" aria-checked="false">📖 居中书卷<small>960px 精排</small></button>'''
 '''</div><b class="tpt">📌 顶栏与折叠区块</b><div class="nvseg" role="radiogroup" aria-label="顶栏显示方式">'''
 '''<button type="button" role="radio" data-nav="auto" aria-checked="false">↕️ 自动<small>下滑收起</small></button>'''
 '''<button type="button" role="radio" data-nav="pin" aria-checked="false">📌 常驻</button>'''
 '''<button type="button" role="radio" data-nav="hide" aria-checked="false">🙈 收起</button>'''
 '''</div><div class="rdseg rdseg2"><button type="button" id="dxExpandAll">📂 展开本页折叠</button><button type="button" id="dxCollapseAll">📁 收起本页折叠</button></div>'''
 '''<b class="tpt">✨ 阅读辅助开关</b>'''
 '''<label class="tgl"><input type="checkbox" id="plainChk"> 🖍️ 开启全文标记 <small>关闭 = 纯净无痕模式</small></label>'''
 '''<label class="tgl"><input type="checkbox" id="focusChk"> 🎯 专注重点 <small>淡化非重点，只亮关键句</small></label>'''
 '''<label class="tgl"><input type="checkbox" id="progChk"> 📊 阅读进度条 <small>页面顶部彩色阅读进度</small></label>'''
 '''<label class="tgl"><input type="checkbox" id="lenisChk"> 🫧 柔和惯性滚动 <small>桌面端轻柔飘浮滚动</small></label>'''
 '''</div>'''
 '''<div class="tppane" data-tppane="bible" hidden><b class="tpt">📖 6 个圣经来源 · 一键切换（点击任意经文生效）</b><div class="bbseg" role="radiogroup" aria-label="经文弹窗圣经来源">'''
 '''<button type="button" role="radio" data-bible="rcuv" aria-checked="true">📘 和合本修订版 2010<small>RCUV 本地秒开 · 默认</small></button>'''
 '''<button type="button" role="radio" data-bible="cuv" aria-checked="false">📗 经典和合本 CUV<small>简体和合本 · 本地秒开</small></button>'''
 '''<button type="button" role="radio" data-bible="both" aria-checked="false">📚 修订版 + 和合本<small>中文双译本对照 · 本地</small></button>'''
 '''<button type="button" role="radio" data-bible="cunps" aria-checked="false">🌐 新标点和合本 1988<small>Bolls 线上源 · 自动兜底</small></button>'''
 '''<button type="button" role="radio" data-bible="fhl" aria-checked="false">🏛️ 信望爱 RCUV 线上<small>FHL 线上源 · 自动兜底</small></button>'''
 '''<button type="button" role="radio" data-bible="rcuv_esv" aria-checked="false">🌍 中文修订版 + ESV<small>中英双语对照 · 自动兜底</small></button>'''
 '''</div><p class="tpnote">💡 本地内置 1,036 章完整经文秒开；线上源自动缓存，网络受限时无缝兜底至本地 RCUV/CUV，确保 100% 可弹出。</p></div>'''
 '''</div>''').format(tsw=''.join(_tsw(*t) for t in THEMES))
TAGRE=re.compile(r'(<[^>]+>)')
VOID={'br','img','input','meta','link','hr','wbr','source','col','area'}
SKIPT={'a','cite','svg','script','style','textarea','button','code','pre','title','h2','h3','h4','h5','summary','th'}
SKIPC=re.compile(r'class="[^"]*\b(refs|conf|creed|mersvg|kc|kcheat|rf|tag|chip|sleg|sbar|canon|kt|covflow|map|fc|ord|quiz|era)\b')
def autoref(html_):
    out=[];stack=[];skip=0
    for part in TAGRE.split(html_):
        if part.startswith('<'):
            if part.startswith('<!--') or part.startswith('<!'): out.append(part);continue
            m=re.match(r'</?([a-zA-Z0-9]+)',part)
            if not m: out.append(part);continue
            t=m.group(1).lower()
            if part.startswith('</'):
                while stack:
                    tt,sk=stack.pop()
                    if sk: skip-=1
                    if tt==t: break
            elif t not in VOID and not part.endswith('/>'):
                sk=1 if (t in SKIPT or SKIPC.search(part)) else 0
                skip+=sk; stack.append((t,sk))
            out.append(part)
        else:
            out.append(part if skip or ':' not in part else REFRE.sub(r'<span class="rf">\1</span>',part))
    return ''.join(out)
_IC={'top':'<path d="M5 4.5h14M12 20V9M7 13.5l5-5 5 5"/>','bot':'<path d="M5 19.5h14M12 4v11M7 10.5l5 5 5-5"/>',
 'back':'<path d="M19 12H5.5M11 6l-6 6 6 6"/>','fwd':'<path d="M5 12h13.5M13 6l6 6-6 6"/>',
 'home':'<path d="M3.5 11 12 4l8.5 7"/><path d="M6 9.8V20h12V9.8M10 20v-5.5h4V20"/>',
 'nav':'<rect x="3.5" y="4" width="17" height="4.5" rx="1.6"/><path d="M8 14.5l4 4 4-4M12 18.5V11"/>',
 'pv':'<path d="M11.5 6.5 6 12l5.5 5.5M18 6.5 12.5 12l5.5 5.5"/>','nx':'<path d="M12.5 6.5 18 12l-5.5 5.5M6 6.5l5.5 5.5L6 17.5"/>'}
def _svg(k): return f'<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{_IC[k]}</svg>'
FABNAV={}  # v12.1: fn -> (prev,next) as (file,icon,title) for pages outside GROUPS (Liu reader chapters)
def fab(fn):
    """v12 floating nav cluster: refined SVG icons + labels; top · back/fwd · home · prev/next page · bottom"""
    fs=[f for f,_i,_t in PAGES];k=fs.index(fn) if fn in fs else -1
    pv=PAGES[k-1] if k>0 else None;nx=PAGES[k+1] if 0<=k<len(PAGES)-1 else None
    if fn in FABNAV: pv,nx=FABNAV[fn]
    a=lambda x,cls,lab:(f'<a class="fb {cls}" href="{x[0]}" data-tip="{lab} · {x[2]}" aria-label="{lab}：{x[2]}">{_svg(cls)}</a>' if x else '')
    bt=lambda k_,lab:f'<button type="button" class="fb" data-a="{k_}" data-tip="{lab}" aria-label="{lab}">{_svg(k_)}</button>'
    return ('<nav class="fab" aria-label="快捷导航"><div class="fabm" id="fabm" role="group">'
      +bt('top','回到顶部')+bt('nav','显示 / 收起顶栏')+'<i class="fsep" aria-hidden="true"></i>'+bt('back','后退')+bt('fwd','前进')+
      f'<a class="fb" href="index.html" data-tip="首页 · 66" aria-label="首页">{_svg("home")}</a>'
      +(('<i class="fsep" aria-hidden="true"></i>'+a(pv,'pv','上一页')+a(nx,'nx','下一页')) if (pv or nx) else '')+'<i class="fsep" aria-hidden="true"></i>'+bt('bot','到页底')+'</div>'
      '<button type="button" class="fabt" aria-expanded="false" aria-controls="fabm" aria-label="快捷导航（顶部/后退/前进/首页/上下页/底部）" data-tip="快捷导航"><svg class="fring" viewBox="0 0 40 40" aria-hidden="true"><circle cx="20" cy="20" r="18"/></svg><span>✦</span></button></nav>')
PROVN={'cci':'📘📗📕 三项联合信条与三大信经原文<b>逐字</b>引自 <a href="https://ccifellowship.org/books/book-of-praise" target="_blank" rel="noopener">ccifellowship.org《赞美诗集·信条》</a>（中国改革宗教会）；构建时逐条与已存档的在线原文比对。每段原文右上角「原文 ↗」直达对应在线页面；上标数字为原脚注，其后为经文出处。',
 'liu':'📜 「全景要义」为 刘道顺 牧师《新旧约圣经全景》（房角石）的要义转述（经授权转载），引号内短语为原书用语；与三项联合信条需要校准之处以 🧭 标出。原文全文见 <a href="liu.html">📖 全景·原文全书</a>（76 篇逐字）。',
 'cuv':'📖 页内整段经文：《新标点和合本》简体（eBible.org cmn-cu89s，标注 Public Domain）。'}
VNOTE='<div class="srci" data-vnote>🔍 点按带下划点线的经文出处（含单节、跨节、单章书如「犹24-25」、整章如「创3」及多章如「创1-2」）即弹出完整经文：默认 <b>和合本修订版 2010</b>（RCUV），可在右上角 <b>🎨 设置面板 → 圣经</b>随时切换 <b>6 个圣经来源</b>（本地 RCUV / 本地 CUV / 双译本 / Bolls 新标点 / 信望爱线上 / 中英 ESV 对照），多源自动兜底永不失败。再点一次、点空白处或按 Esc 关闭。</div>'
def prov(h): return f'<!--PV-->{h}<!--/PV-->'
def provsec(content):
    bl=[];[bl.append(x) for x in re.findall(r'<!--PV-->(.*?)<!--/PV-->',content,flags=re.S) if x not in bl]
    ks=[];[ks.append(k) for k in re.findall(r'<!--PK:(\w+)-->',content) if k not in ks]
    has_leg=('<!--LEG:full-->' in content) or ('<!--LEG:mini-->' in content)
    content=re.sub(r'<!--PV-->.*?<!--/PV-->','',content,flags=re.S); content=re.sub(r'<!--PK:\w+-->','',content)
    content=content.replace('<!--LEG:full-->','').replace('<!--LEG:mini-->','')
    items=[f'<div class="srci">{x}</div>' for x in bl]+[f'<div class="srci">{PROVN[k]}</div>' for k in ks]+[VNOTE]
    leg_html=(f'<details class="dx legendbox"><summary>🎨 笔记式标注图例（颜色编码说明）</summary><div class="in">{_legend_mini_html()}{LEGEND_EM}</div></details>') if has_leg else ''
    return content+h2('srcnote','📚','出处与说明',f'出处与说明')+f'<details class="dx srcft"><summary>📚 本页出处、转载与方法说明 <span class="tag">{len(items)} 条</span></summary><div class="in srcl">{"".join(items)}</div></details>'+leg_html
def strip_prov(content):
    content=re.sub(r'<!--PV-->.*?<!--/PV-->','',content,flags=re.S); content=re.sub(r'<!--PK:\w+-->','',content)
    return content.replace('<!--LEG:full-->','').replace('<!--LEG:mini-->','')
def page(fn,title,content,extra_head='',scripts='',cv=True,omit_prov=False):
    content=__import__('mm').inject(fn,content)
    content=strip_prov(content) if omit_prov else provsec(content)
    content=content.replace(' reveal"',' rv"').replace('"reveal ','"rv ').replace('class="reveal"','class="rv"')
    from v5extra import tldr
    t5='' if fn=='index.html' else tldr(fn)
    if t5:
        if content.lstrip().startswith('<section class="hero'):
            k=content.index('</section>')+len('</section>'); content=content[:k]+t5+content[k:]
        else: content=t5+content
    content,toc=number(content)
    content=autoref(content)
    if cv: content=wrap_sections(content)
    nav=navhtml(fn); pages=pageshtml(fn); cb=crumbs(fn) or ('','')
    GEN=['pentateuch.html','history.html','poetry.html','prophets.html','gospels.html','epistles.html','prophetic-genre.html']
    if fn in GEN:
        gl=[x for g_ in GROUPS for x in g_[3] if x[0] in GEN]
        cb=(cb[0]+'<div class="gsw" role="navigation" aria-label="文体对照页切换"><b>📚 文体对照：</b>'+''.join(f'<a href="{f}" class="{"on" if f==fn else ""}">{i} {t.replace("对照","")}</a>' for f,i,t,d in gl)+'</div>',cb[1])
    return f'''<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{E(title)} · 整本圣经 欧陆改革宗研读 {V}</title><meta name="description" content="整本圣经解读：救赎历史、圣约神学、时间线、诸王、地理、66卷逐卷、三大信经与三项联合信条（欧陆改革宗）。GROKstudy {V} {DATE}">
<meta name="theme-color" content="#f6f3ec"><meta name="wb-version" content="{V}-{DATE}">
<link rel="icon" href="data:image/svg+xml,<svg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 100 100%22><text y=%22.9em%22 font-size=%2290%22>📖</text></svg>">
<script>(function(){{try{{var d=document.documentElement,L=localStorage,t=L.getItem('wb-theme');if(t==='light')t='dawn';else if(t==='dark')t='night';if(!t||!/^({THEME_RE})$/.test(t))t='dawn';d.dataset.theme=t;if({{{THEME_LIGHT}}}[t])d.classList.add('light');var mk=L.getItem('wb-mark');if(mk==='full')mk='highlighter';else if(mk==='min')mk='pen';else if(mk==='mem')mk='flash';if(!/^(highlighter|pen|logic|flash|classic|prism|colorink|underline|sermon|pastel|ribbon|academic|off)$/.test(mk||''))mk=(L.getItem('wb-plain')==='1'?'off':'highlighter');d.dataset.mark=mk;if(mk==='off')d.classList.add('plain');var mp=L.getItem('wb-markpal');if(!/^(fresh|warm|jewel|ink|morandi|sakura|celadon|autumn|wisteria|seasalt|cinnabar|matcha)$/.test(mp||''))mp='fresh';d.dataset.markpal=mp;var bb=L.getItem('wb-bible');if(!/^(rcuv|cuv|both|cunps|fhl|rcuv_esv)$/.test(bb||''))bb='rcuv';d.dataset.bible=bb;var fs=L.getItem('wb-fs');if(/^(92|100|110|120)$/.test(fs||''))d.dataset.fs=fs;var lh=L.getItem('wb-lh');if(/^(compact|comfort|loose)$/.test(lh||''))d.dataset.lh=lh;var wd=L.getItem('wb-width');if(/^(full|book)$/.test(wd||''))d.dataset.width=wd;if(L.getItem('wb-prog')==='0')d.classList.add('noprog');if(L.getItem('wb-focus')==='1')d.classList.add('focus');var nv=L.getItem('wb-nav');if(!/^(auto|pin|hide)$/.test(nv||''))nv='auto';d.dataset.nav=nv;if(nv==='hide')d.classList.add('navhid');var w=L.getItem('wb-tocw');if(w)d.style.setProperty('--toc',w+'px')}}catch(e){{}}}})()</script>
<script type="speculationrules">{{"prerender":[{{"where":{{"href_matches":"*.html"}},"eagerness":"moderate"}}]}}</script>
<link rel="stylesheet" href="assets/css/app.css?v={V}"><link rel="stylesheet" href="assets/css/mm.css?v={V}">{extra_head}</head>
<body data-mer="assets/vendor/mermaid.min.js"><div class="aurora"></div><div class="prog"></div>
<header class="top" id="topbar"><button class="ibtn" id="tocBtn" title="目录 显示/隐藏" aria-label="目录">☰</button><nav class="nav">{nav}</nav>'''+HDR+f'''</header><button type="button" class="navtab" id="navTab" aria-label="显示顶栏" aria-controls="topbar" title="显示顶栏"><i aria-hidden="true"></i></button>
<div class="wrap"><aside class="toc" id="toc"><div class="toch"><b>📑 本页目录</b><button id="tocClose" title="隐藏目录" aria-label="隐藏目录">✕</button></div><div class="toclv" role="group" aria-label="目录展开层级"><span>展开到</span><button type="button" data-lv="1" title="只看一级（大标题）" aria-pressed="false">1级</button><button type="button" data-lv="2" title="展开到二级" aria-pressed="false">2级</button><button type="button" data-lv="3" title="展开到三级" aria-pressed="false">3级</button><button type="button" data-lv="9" id="tocAll" title="全部展开" aria-pressed="false">全部</button></div>
<input id="tocq" placeholder="🔍 筛选目录…" aria-label="筛选目录"><div class="tocbody" data-lenis-prevent>{toctree(toc)}<div class="tocpages"><b>🧭 全站页面 · {len(GROUPS)} 组 {len(PAGES)} 页</b>{pages}</div></div><div class="rz" title="拖动调整目录宽度（双击复位）" role="separator" aria-orientation="vertical"><span class="rztip"></span></div><div class="rzhint" hidden>↔ 拖动右边缘调整目录宽度</div></aside><div class="scrim"></div>
<main id="main">{cb[0]}{content}
{cb[1]}<footer class="ft"><p class="ft-brand">📖 <b>整本圣经 · 欧陆改革宗研读</b> · <span class="tag" style="color:var(--gold)">GROKstudy {V}</span> · {DATE}</p>信经与信条引文逐字取自 <a href="https://ccifellowship.org" target="_blank" rel="noopener">ccifellowship.org</a>（中国改革宗教会）；页内经文采用和合本；点按经文出处弹出<b>和合本修订版</b>经文。本站为学习辅助，日期采用保守派（Thiele 式）年代学，个别年份学界有±1–2年差异。<br>{"<br>".join(f'<b>{GCIRC[int(g)-1]} {gn}</b>：'+" · ".join(f'<a href="{f}">{PNUM[f]} {t}</a>' for f,i,t,d in ps) for g,gn,gi,ps in GROUPS)}</footer></main></div>
{fab(fn)}
{scripts}<script src="assets/js/app.js?v={V}" defer></script><script src="assets/js/verse.js?v={V}" defer></script>{'<script src="assets/js/mm.js?v='+V+'" defer></script>' if ('class="mm"' in content or 'cmm-' in content) else ''}</body></html>'''
def h4(id,t,num=None): return f'<h4 class="h" id="{id}"{f" data-num={chr(34)}{num}{chr(34)}" if num else ""}>{t}</h4>'
def h2(id,ic,t,toc=None): return f'<h2 class="h reveal" id="{id}"{f" data-toc={chr(34)}{E(toc)}{chr(34)}" if toc else ""}><span class="ic">{ic}</span>{t}</h2>'
def h3(id,t,toc=None): return f'<h3 class="h" id="{id}"{f" data-toc={chr(34)}{E(toc)}{chr(34)}" if toc else ""}>{t}</h3>'
def mer(src,cap=''): return f'<figure class="mer reveal" style="margin:12px 0"><pre class="mermaid">{E(src.strip())}</pre>{f"<figcaption class=srcline>{cap}</figcaption>" if cap else ""}</figure>'
def table(head,rows,cls=''):
    return f'<div class="tw {cls}"><table><thead><tr>{"".join(f"<th>{h}</th>" for h in head)}</tr></thead><tbody>'+''.join('<tr>'+''.join(f'<td>{c}</td>' for c in r)+'</tr>' for r in rows)+'</tbody></table></div>'
def note(t,body,cls=''): return f'<div class="note {cls}"><b class="t">{t}</b>{body}</div>'
def verse(t,ref): return f'<blockquote class="v">{t}<cite>— {ref}（和合本）</cite></blockquote>'
