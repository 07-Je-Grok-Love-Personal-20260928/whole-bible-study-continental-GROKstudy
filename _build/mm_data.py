# v13.1 map content (essence-only labels; theology Continental Reformed)
import json,os,re
from mm import reg,build
HERE=os.path.dirname(os.path.abspath(__file__))
REF=json.load(open(os.path.join(HERE,'data','ref_mmap.json')))
def books():
    from books import BOOKS,CATS
    return BOOKS,CATS
BC_={'law':'#ffcb5c','hist':'#ff9f43','poet':'#ff6fa5','majp':'#ff6b6b','minp':'#f472b6','gosp':'#ffd27a','acts':'#3ee0a1','paul':'#5cc8ff','gen':'#2dd4bf','rev':'#b78cff'}
CATK=['law','hist','poet','majp','minp','gosp','acts','paul','gen','rev']
CATSUB={'law':'创—申 · 5卷','hist':'书—斯 · 12卷','poet':'伯—歌 · 5卷','majp':'赛—但 · 5卷','minp':'何—玛 · 12卷','gosp':'太—约 · 4卷','acts':'徒 · 1卷','paul':'罗—门 · 13卷','gen':'来—犹 · 8卷','rev':'启 · 1卷'}
def kw1(one):
    k=re.split('[：:]',one)[0].strip('“”"「」 ')
    return k.replace('之书','')
def bic():
    import p_reader; return p_reader.BIC
# Liu's 12 eras -> books (redemptive-history thread)
ERA=[('创造·堕落·族长','创 · 伯','#ffcb5c',['gen','job']),('出埃及·律法','出—申','#ff9f43',['exo','lev','num','deu']),('征服·士师','书 · 士 · 得','#ff6fa5',['jos','jdg','rut']),
 ('联合王国','撒上下 · 代上 · 诗箴传歌','#b78cff',['1sa','2sa','1ch','psa','pro','ecc','sng']),('分裂王国','王上下 · 代下 · 被掳前先知','#8b9cff',['1ki','2ki','2ch','isa','jer','hos','joe','amo','oba','jon','mic','nah','hab','zep']),
 ('被掳','哀 · 结 · 但','#5cc8ff',['lam','eze','dan']),('归回','拉 · 尼 · 斯 · 该 · 亚 · 玛','#2dd4bf',['ezr','neh','est','hag','zec','mal']),('基督','四福音','#ffd27a',['mat','mrk','luk','jhn']),
 ('教会','徒 · 21封书信','#3ee0a1',['act','rom','1co','2co','gal','eph','php','col','1th','2th','1ti','2ti','tit','phm','heb','jas','1pe','2pe','1jn','2jn','3jn','jud']),('成全','启','#fbbf24',['rev'])]
def _bookitems(sel=None,href='#b-'):
    BOOKS,CATS=books(); I=bic(); out=[]
    for b in BOOKS:
        if sel and b['id'] not in sel: continue
        out.append(dict(e=I[b['id']],n=b['ch'],s=b['name'],f=f"{b['n']}. {b['name']} · {b['ch']}章 · {kw1(b['one'])}",g=CATK.index(b['cat']),k=kw1(b['one']),h=f"{href}{b['id']}",key='b'+b['id'],bid=b['id']))
    return out
LEG_CAT=None
def legcat():
    BOOKS,CATS=books(); return [(CATS[c][0],BC_[c],CATSUB[c]) for c in CATK]
@reg('index.html',('after','shelf-h'),'books','66 卷')
def m_books(fn):
    it=_bookitems(); ix={x['bid']:k for k,x in enumerate(it)}
    st=[(a,b,c,[ix[i] for i in ids]) for a,b,c,ids in ERA]
    return build('books','66 卷',legcat(),it,['一屏图块','完整标题','十类文体','救赎史脉络','主题词谱'],st,'数字＝章数',cols=6,ico='📚',fn=fn)
# ---------- panorama: Liu 12 eras
@reg('panorama.html',('after','flow'),'eras','救赎史十二段')
def m_eras(fn):
    import p_liu
    G=[('应许','创造—族长','#ffcb5c'),('国度','出埃及—分裂王国','#ff6fa5'),('审判·归回','被掳—四百年','#5cc8ff'),('成全','基督—新天新地','#3ee0a1')]
    gi=[0,0,1,1,1,1,2,2,2,3,3,3]
    it=[dict(e=ic,n=k+1,s=t,f=f'{t} · {d}',k=re.split('[：；;]',kk)[0],g=gi[k],h=f'index.html#b-{bid}') for k,(ic,t,d,bid,kk,col) in enumerate(p_liu.ERAS)]
    st=[('恩典之约宣告','创3:15 女人的后裔','#ffcb5c',[0]),('亚伯拉罕之约','后裔 · 土地 · 福气','#ff9f43',[1]),('摩西之约','救赎→律法→会幕','#ff6fa5',[2,3]),('大卫之约','永远的宝座（撒下7）','#b78cff',[4,5]),('新约应许','耶31 · 结36 · 等候','#5cc8ff',[6,7,8]),('新约成就','基督的血 · 圣灵 · 新天地','#3ee0a1',[9,10,11])]
    return build('eras','救赎史十二段',G,it,['一屏图块','完整标题','四大段','圣约脉络','要义词谱'],st,'刘道顺十二段',ico='🌊',fn=fn)
# ---------- liu.html: 76 chapters
@reg('liu.html',('after','how'),'liu76','全书 76 篇')
def m_liu(fn):
    import p_reader as R
    from books import BOOKS
    BN={b['id']:b for b in BOOKS}
    G=[('推荐辞','#ffd27a','前言 · 2篇'),('旧约全景','#ff9f43','序言·序论 + 39卷'),('新约全景','#5cc8ff','序言·序论 + 27卷'),('附录','#b78cff','救赎史讲道法')]
    PI={'front':0,'ot':1,'nt':2,'ap':3}
    it=[];cnt={}
    for c in R.CH:
        g=PI[c['part']]; cnt[g]=cnt.get(g,0)+1
        bid=c.get('bid') if c.get('bid') not in (None,'None') else None
        t=c['title']; sub=(c.get('g') or {}).get('t','') if isinstance(c.get('g'),dict) else ''
        sub=re.sub(r'\*\*|==|%%|!!|\+\+','',sub)
        s=BN[bid]['name'] if bid else re.sub(r'^\d+[．.]\s*','',t).replace('圣经全景','').replace('全景','') or t
        s=s.replace('旧约序言','旧约序言').replace('新约序言','新约序言')
        n=re.match(r'^(\d+)[．.]',t); n=n.group(1) if n else ''
        SO={'ap1':'耶和华的军队','ap2':'讲道法方向','ap3':'讲道需改革','ap4':'讲道前准备'}
        if c['key'] in SO: s=SO[c['key']]; n='附'+c['key'][2]
        it.append(dict(e=c['ic'],n=n,s=s,f=t+(f' · {sub}' if sub else ''),k=c.get('mn') or sub or s,g=g,h=c['file'],key='l'+c['key'],cat=(BN[bid]['cat'] if bid else None)))
    # story: by genre for book chapters
    from books import CATS
    st=[('导论','推荐辞 · 序言 · 序论','#ffd27a',[k for k,x in enumerate(it) if not x['cat'] and x['g']<3])]
    for c in CATK:
        ks=[k for k,x in enumerate(it) if x['cat']==c]
        if ks: st.append((CATS[c][0],CATSUB[c],BC_[c],ks))
    st.append(('附录','救赎史讲道法','#b78cff',[k for k,x in enumerate(it) if x['g']==3]))
    return build('liu76','全书 76 篇',G,it,['一屏图块','完整标题','四部分','十类文体','口诀词谱'],st,'',cols=7,ico='📖',fn=fn)
# ---------- overview: whole-site map
@reg('overview.html',('after','path'),'site','全站导航')
def m_site(fn):
    from lib import GROUPS
    COL=['#ffcb5c','#ff9f43','#ffd27a','#ff6fa5','#b78cff','#5cc8ff','#3ee0a1']
    G=[(gn,COL[k%7],f'{len(ps)} 页') for k,(g,gn,gi,ps) in enumerate(GROUPS)]
    it=[]; idx=[]
    for k,(g,gn,gi,ps) in enumerate(GROUPS):
        ks=[]
        for j,(f,i,t,d) in enumerate(ps):
            ks.append(len(it)); it.append(dict(e=i,n=f'{g}.{j+1}',s=t[:6],f=f'{t} · {d}',k=d.split('·')[0],g=k,h=f))
        idx.append(ks)
    # learning-path story covering every tile
    st=[(GROUPS[k][1],f'{len(idx[k])} 页',COL[k%7],idx[k]) for k in range(len(GROUPS))]
    n=len(it)
    return build('site',f'全站 {n} 页',G,it,['一屏图块','完整标题','七组','学习路线','要点词谱'],st,'点图块进入该页',cols=6,ico='🗺️',fn=fn)
# ---------- covenant chain
@reg('covenant.html',('after','hist'),'cov','圣约链')
def m_cov(fn):
    G=[('永恒','#ffd27a','创立世界以前'),('行为之约','#ff6b6b','伊甸 · 亚当'),('恩典之约 · 旧约施行','#ff9f43','应许 · 预表'),('恩典之约 · 新约施行','#3ee0a1','成就 · 实体')]
    it=[dict(e='♾️',n='',s='救赎之约',f='救赎之约：父与子在永恒中的约（弗1:4；约17）',k='父差子 · 子担当',g=0,h='#three'),
        dict(e='🌳',n='创2',s='行为之约',f='行为之约：亚当为全人类元首，完全顺服得生（创2:16–17；何6:7）',k='顺服得生',g=1,h='#three'),
        dict(e='🩸',n='创3',s='原福音',f='恩典之约首次宣告：女人的后裔（创3:15）',k='女人的后裔',g=2,h='#flow'),
        dict(e='🌈',n='创9',s='挪亚之约',f='挪亚之约：保存之约，普遍恩典（创8:21–9:17）',k='保存',g=2,h='#six'),
        dict(e='⭐',n='创15',s='亚伯拉罕之约',f='亚伯拉罕之约：后裔·土地·福气；记号割礼（创12；15；17）',k='因信称义',g=2,h='#six'),
        dict(e='🔥',n='出19',s='摩西之约',f='摩西之约：先救赎后律法；祭司国度（出19–24）',k='训蒙的师傅',g=2,h='#six'),
        dict(e='👑',n='撒下7',s='大卫之约',f='大卫之约：永远的家、国、位（撒下7）',k='永远的宝座',g=2,h='#six'),
        dict(e='📜',n='耶31',s='新约应许',f='新约应许：律法写在心上，罪不再记念（耶31:31–34）',k='写在心上',g=2,h='#six'),
        dict(e='✝️',n='路22',s='新约成就',f='新约成就：基督立约的血（路22:20；来8–10）',k='立约的血',g=3,h='#six'),
        dict(e='🏙️',n='启21',s='新天新地',f='圣约成全：神的帐幕在人间（启21:3）',k='神与人同住',g=3,h='#flow')]
    st=[('永恒的根','救赎之约','#ffd27a',[0]),('违约','行为之约破裂','#ff6b6b',[1]),('一个恩典之约','应许 → 递进','#ff9f43',[2,3,4,5,6,7]),('成就与成全','基督 → 新天新地','#3ee0a1',[8,9])]
    return build('cov','圣约链',G,it,['一屏图块','完整标题','三约结构','一约两施行','钥词谱'],st,'公式：我要作你们的神，你们要作我的子民',cols=5,ico='🤝',fn=fn)
# ---------- timeline: 11 eras
@reg('timeline.html',('after','ov'),'tl11','十一个时代')
def m_tl(fn):
    import p_timeline as T
    E_=['🌍','⛺','🌊','⚔️','👑','💔','⛓️','🧱','🕯️','✝️','🕊️']
    gi=[0,0,1,1,1,1,2,2,2,3,3]
    G=[('起源','#ffb34d','创1–50'),('立国','#ff7aa8','出—王下'),('被掳·等候','#b18cff','但—玛 · 四百年'),('新约','#ff6b6b','福音—启')]
    K=['创造·堕落','应许','救赎·律法','得地','大卫之约','分裂·先知','七十年','重建','预备','道成肉身','圣灵·教会']
    it=[dict(e=E_[k],n=k+1,s=n,f=f'{n} · {r} · {y}',k=K[k],g=gi[k],h='#eras') for k,(n,r,c,y) in enumerate(T.ERAS)]
    st=[('骨架①','从创造到约瑟','#ffb34d',[0,1]),('骨架②','出埃及到亡国','#ff7aa8',[2,3,4,5]),('骨架③','被掳到四百年','#b18cff',[6,7,8]),('骨架④','基督与教会','#ff6b6b',[9,10])]
    return build('tl11','十一个时代',G,it,['一屏图块','完整标题','四段','年代脉络','钥词谱'],st,'先背时代，再挂年份',cols=4,ico='⏳',fn=fn)
# ---------- kings
@reg('kings-chronicles.html',('after','par'),'kings','42 位君王')
def m_kings(fn):
    import kings
    G=[('统一王国','#ffcb5c','3 王 · 1050–931'),('南国犹大','#5cc8ff','20 位 · 931–586'),('北国以色列','#ff6b6b','19 王 · 931–722')]
    VE={'good':'✅','evil':'❌','mix':'⚖️'}
    it=[]
    for g,(L,h) in enumerate([(kings.UNITED,'#par-u'),(kings.JUDAH,'#par-j'),(kings.ISRAEL,'#par-i')]):
        for k,x in enumerate(L):
            nm,alt,a,b,yrs,v,dyn,pro,ref,note=x
            it.append(dict(e=VE[v],n=k+1,s=nm,f=f'{nm}{alt} · {a}–{b} BC · {yrs}年'+(f' · {dyn}' if dyn and g==2 else ''),k=re.split('[；;，,—]',note)[0],g=g,h=h,v=v))
    st=[('✅ 善','行耶和华眼中看为正的事','#3ee0a1',[k for k,x in enumerate(it) if x['v']=='good']),('⚖️ 参半','先善后恶 / 善恶参半','#ffcb5c',[k for k,x in enumerate(it) if x['v']=='mix']),('❌ 恶','行耶和华眼中看为恶的事','#ff6b6b',[k for k,x in enumerate(it) if x['v']=='evil'])]
    return build('kings','42 位君王',G,it,['一屏图块','完整标题','三国分列','善恶谱','一句话'],st,'图标＝圣经评语',cols=6,ico='👑',fn=fn)
# ---------- geography: 19 maps
@reg('geography.html',('after','why-geo'),'geo19','19 幅地图')
def m_geo(fn):
    import p_geo
    G=[('旧约','#ff9f43','11 幅'),('两约之间','#b78cff','2 幅'),('新约','#5cc8ff','5 幅'),('教会史','#3ee0a1','1 幅')]
    ap=lambda t:(t.split(' ',1)[0],t.split(' ',1)[1] if ' ' in t else t)
    SH={'nations':'万国与巴别','ane':'古代近东','patri':'族长之路','exodus':'出埃及','tribes':'支派分地','judges':'士师时代','united':'联合王国','divided':'分裂王国','elijah':'以利亚','empires':'帝国·被掳','prophets':'先知地理','hellen':'希腊化','herods':'希律与罗马','jesus':'耶稣事工','jerusalem':'耶路撒冷城','paul':'保罗旅程','roman':'书信与大道','seven':'七教会','creeds':'信经诞生地'}
    RG={'nations':3,'ane':0,'patri':0,'exodus':1,'tribes':2,'judges':2,'united':2,'divided':2,'elijah':2,'empires':0,'prophets':0,'hellen':3,'herods':2,'jesus':2,'jerusalem':2,'paul':3,'roman':3,'seven':3,'creeds':3}
    it=[]
    for k,m in enumerate(p_geo.ORDER):
        e,t=ap(p_geo.TITLES[m][0]); sub=p_geo.TITLES[m][1] if len(p_geo.TITLES[m])>1 else ''
        g=0 if k<11 else 1 if k<13 else 2 if k<18 else 3
        it.append(dict(e=e,n=k+1,s=SH[m],f=t,k=re.split('[，。；—]',sub)[0] if sub else SH[m],g=g,h=f'#map-{m}',rg=RG[m]))
    st=[('美索不达米亚 · 两河','东方帝国','#ff9f43',[k for k,x in enumerate(it) if x['rg']==0]),('埃及 · 西奈','南方旷野','#ffcb5c',[k for k,x in enumerate(it) if x['rg']==1]),('迦南 · 应许之地','陆桥中心','#3ee0a1',[k for k,x in enumerate(it) if x['rg']==2]),('地中海世界','向西 · 直到地极','#5cc8ff',[k for k,x in enumerate(it) if x['rg']==3])]
    return build('geo19','19 幅地图',G,it,['一屏图块','完整标题','四个时期','地理区域','一句话'],st,'点图块跳到该地图',cols=5,ico='🗺️',fn=fn)
# ---------- culture: 20 elements
@reg('culture.html',('after','calendar'),'cult','文化要素 20 项')
def m_cult(fn):
    G=[('节期','#ffcb5c','利23 · 七个节期'),('圣所','#ff9f43','会幕 · 圣殿'),('派别','#ff6fa5','耶稣时代'),('罗马与钱币','#5cc8ff','福音的道路'),('生活与传承','#3ee0a1','房屋 · 婚俗 · 抄本')]
    D=[('🐑','逾越节','正月十四 · 羔羊的血（出12）','羔羊的血',0,'#calendar'),('🫓','无酵节','正月十五起七日 · 除酵','除酵',0,'#calendar'),('🌾','初熟节','安息日次日 · 初熟的禾捆','初熟',0,'#calendar'),('🔥','五旬节','七七节 · 收割与律法','收割',0,'#calendar'),
       ('📯','吹角节','七月初一 · 吹角聚集','聚集',0,'#calendar'),('🐐','赎罪日','七月初十 · 大祭司入至圣所（利16）','代赎',0,'#calendar'),('⛺','住棚节','七月十五起 · 记念旷野','同住',0,'#calendar'),
       ('📦','约柜','至圣所 · 施恩座','施恩座',1,'#temple'),('🕍','圣殿','所罗门殿 → 第二殿 → 希律殿','神的居所',1,'#temple'),
       ('📜','法利赛人','守律法与口传传统；信复活','口传传统',2,'#sects'),('🏛️','撒都该人','祭司贵族；不信复活','不信复活',2,'#sects'),('🏜️','艾赛尼派','旷野群体 · 死海古卷','死海古卷',2,'#sects'),('🗡️','奋锐党','武力反罗马','武力复国',2,'#sects'),
       ('🦅','罗马和平','罗马大道 · 一种语言 · 一个帝国','福音的道路',3,'#rome'),('⚖️','巡抚·分封王','彼拉多 · 希律安提帕；死刑权在罗马','死刑权',3,'#rome'),('🪙','得拿利','一日工价','一日工价',3,'#measures'),
       ('🏠','四室房','平屋顶 · 楼房（上房）','平屋顶',4,'#life'),('💍','婚俗','订婚 → 迎娶 → 婚宴','新郎来到',4,'#marriage'),('🏺','考古','把经文钉在真实时空','真实时空',4,'#arch'),('✍️','圣经传承','原文 → 抄本 → 和合本修订版','神护理传承',4,'#transmit')]
    it=[dict(e=e,n=k+1,s=s,f=f'{s} · {f}',k=kk,g=g,h=h) for k,(e,s,f,kk,g,h) in enumerate(D)]
    st=[('基督受死','逾越 · 无酵 · 赎罪日 · 施恩座','#ff6b6b',[0,1,5,7]),('基督复活与圣灵','初熟 · 五旬','#3ee0a1',[2,3]),('基督再来与同住','吹角 · 住棚 · 圣殿 · 婚宴','#ffcb5c',[4,6,8,17]),('福音的处境','派别 · 罗马 · 生活','#5cc8ff',[9,10,11,12,13,14,15,16]),('话语的保存','考古 · 传承','#b78cff',[18,19])]
    return build('cult','文化要素 20 项',G,it,['一屏图块','完整标题','五类','影儿→基督','钥词谱'],st,'节期＝写进日历的福音',cols=5,ico='🏺',fn=fn)
# ---------- harmony: 13 periods
@reg('harmony.html',('after','hm-how'),'hm13','合参 13 段')
def m_hm(fn):
    import p_harmony as H
    import re as _r
    s=getattr(H,'_cache',None)
    G=[('预备','#ffcb5c','降生 · 约翰'),('事工','#5cc8ff','犹太 · 加利利 · 比利亚'),('受难','#ff6b6b','最后一周'),('得胜','#3ee0a1','复活 · 升天')]
    D=[('📜','降生童年','序言 · 降生 · 童年 · 约前6/5–主后8',0,'道成肉身'),('🌊','约翰预备','施洗约翰的预备 · 约主后26–27',0,'预备主的道'),('🍷','早期事工','犹太与撒玛利亚 · 约主后27–28',1,'迦拿 · 重生'),('⛵','加利利上','加利利大事工（上） · 约主后28',1,'天国近了'),
       ('⛰️','登山宝训','登山宝训 · 约主后28',1,'天国的宪章'),('🌾','加利利下','加利利大事工（下） · 约主后28–29',1,'比喻 · 神迹'),('🍞','训练门徒','退修与训练十二门徒 · 约主后29',1,'你是基督'),('🕯️','后期犹太','后期犹太事工 · 约主后29秋',1,'世界的光'),
       ('🛤️','比利亚','比利亚事工与走向耶路撒冷 · 约主后29–30',1,'定意上耶路撒冷'),('🌿','受难周上','受难周（周六至周三） · 主后30',2,'王进圣城'),('🍞','最后晚餐','最后的晚餐与告别讲论 · 周四晚',2,'新约的血'),('✝️','十字架','被捕、受审、钉十字架 · 周四深夜至周五',2,'成了'),('🌅','复活升天','复活、显现与升天 · 主后30',3,'他已复活')]
    it=[dict(e=e,n=k+1,s=s,f=f,k=kk,g=g,h=f'#hp-{k+1}') for k,(e,s,f,g,kk) in enumerate(D)]
    st=[('先知','宣讲天国','#5cc8ff',[1,2,3,4,5,7,8]),('君王','训练门徒 · 进城','#ffcb5c',[0,6,9]),('祭司','献上自己','#ff6b6b',[10,11]),('升高','复活 · 升天','#3ee0a1',[12])]
    return build('hm13','合参 13 段',G,it,['一屏图块','完整标题','四段','三职脉络','钥词谱'],st,'',cols=4,ico='📖',fn=fn)
# ---------- life of christ: passion week 9 days
@reg('life-of-christ.html',('after','passion'),'pw9','受难周 9 天')
def m_pw(fn):
    G=[('进城','#ffcb5c','周六—周一'),('辩论','#5cc8ff','周二—周三'),('受难','#ff6b6b','周四—周六'),('复活','#3ee0a1','第一日')]
    D=[('🏺','周六','伯大尼受膏','为安葬',0,'JHN.12.3'),('🐴','周日','骑驴进耶路撒冷','和散那',0,'MAT.21.9'),('🌳','周一','咒诅无花果树；洁净圣殿','祷告的殿',0,'MRK.11.17'),('🗣️','周二','权柄的辩论；橄榄山讲论','人子再来',1,'MAT.24.30'),
       ('💰','周三','犹大约定出卖','三十块钱',1,'MAT.26.15'),('🍷','周四','最后晚餐；客西马尼','新约的血',2,'LUK.22.20'),('✝️','周五','审讯、钉十字架、受死、埋葬','成了',2,'JHN.19.30'),('🪨','周六','在坟墓中；兵丁看守','封石',2,'MAT.27.66'),('🌅','周日','复活：空坟墓','他已复活',3,'MAT.28.6')]
    it=[dict(e=e,n=n,s=s.split('；')[0],f=f'{n} · {s}',k=kk,g=g,r=r) for (e,n,s,kk,g,r) in D]
    st=[('君王来到','受膏 · 进城 · 洁净','#ffcb5c',[0,1,2]),('先知宣告','辩论 · 末世讲论','#5cc8ff',[3,4]),('祭司献上','晚餐 · 十架 · 坟墓','#ff6b6b',[5,6,7]),('胜过死亡','第三天','#3ee0a1',[8])]
    return build('pw9','受难周 9 天',G,it,['一屏图块','完整标题','四段','三职脉络','钥词谱'],st,'',cols=5,ico='✝️',fn=fn)
# ---------- acts: 28 chapters (tap = key verse)
@reg('acts.html',('after','a18'),'act28','28 章 · 使徒行传')
def m_act(fn):
    G=[('耶路撒冷','#ffcb5c','1–7章'),('犹太·撒玛利亚','#ff9f43','8–12章'),('直到地极','#5cc8ff','13–28章')]
    D=[('☁️','升天','1.8'),('🔥','五旬节','2.4'),('🦵','瘸腿得医','3.6'),('🛡️','唯独这名','4.12'),('⚖️','亚拿尼亚','5.29'),('🍞','选立七人','6.4'),('🪨','司提反','7.56'),
       ('🌊','腓利·太监','8.35'),('⚡','扫罗归主','9.15'),('🍽️','哥尼流','10.34'),('⛪','安提阿','11.26'),('⛓️','彼得出监','12.24'),
       ('🚢','一次旅程','13.2'),('🗿','路司得','14.22'),('🏛️','耶路撒冷会议','15.11'),('🌉','马其顿呼声','16.31'),('🏟️','亚略巴古','17.30'),('⛺','哥林多','18.10'),('📚','以弗所','19.20'),
       ('👋','米利都告别','20.28'),('🪢','保罗被捕','21.13'),('🗣️','圣殿辩护','22.15'),('🌙','公会·密谋','23.11'),('⚖️','腓力斯','24.15'),('🧑‍⚖️','上告凯撒','25.11'),('👑','亚基帕','26.18'),('🌊','船难','27.25'),('🏛️','到罗马','28.31')]
    KW=['见证','圣灵','耶稣的名','别无拯救','顺从神','祈祷传道','站在右边','这经','器皿','不偏待人','基督徒','道兴旺','分派','多受艰难','因恩得救','信主耶稣','当悔改','我与你同在','主的道兴旺','神的教会','为主的名','见证人','放心','复活','上告','得光明','信神','放胆传']
    it=[]
    for k,(e,s,r) in enumerate(D):
        c,v=r.split('.'); g=0 if k<7 else 1 if k<12 else 2
        it.append(dict(e=e,n=k+1,s=s,f=f'徒{k+1}章 · {s} · 钥节 {c}:{v}',k=KW[k],g=g,r=f'ACT.{c}.{v}'))
    st=[('彼得 · 向犹太人','1–12章','#ffcb5c',list(range(12))),('保罗旅程①②③','13–21章','#5cc8ff',list(range(12,21))),('保罗受审 · 到罗马','22–28章','#b78cff',list(range(21,28)))]
    return build('act28','28 章 · 使徒行传',G,it,['一屏图块','完整标题','1:8 三圈','彼得→保罗','钥词谱'],st,'点图块看本章钥节（和合本修订版）',cols=6,ico='🕊️',fn=fn)
# ---------- judges 12
@reg('history.html',('after','h-jdg'),'jdg12','十二士师')
def m_jdg(fn):
    G=[('大士师','#ff9f43','详细记载 6 位'),('小士师','#5cc8ff','简短记载 6 位')]
    D=[('🦁','俄陀聂','米所波大米','JDG.3.9',0,'犹大 · 迦勒侄'),('🗡️','以笏','摩押','JDG.3.21',0,'左手 · 两刃剑'),('🐂','珊迦','非利士','JDG.3.31',1,'赶牛的棍'),('🌴','底波拉','迦南（夏琐）','JDG.4.14',0,'女先知 · 巴拉'),('🏺','基甸','米甸','JDG.7.20',0,'三百人 · 瓶与角'),
       ('🌳','陀拉','（无外敌）','JDG.10.1',1,'以萨迦人'),('🫏','睚珥','（无外敌）','JDG.10.4',1,'三十子 · 驴驹'),('🎯','耶弗他','亚扪','JDG.11.29',0,'鲁莽的誓'),('👨‍👩‍👧','以比赞','（无外敌）','JDG.12.8',1,'伯利恒人'),('🌲','以伦','（无外敌）','JDG.12.11',1,'西布伦人'),('🐎','押顿','（无外敌）','JDG.12.14',1,'七十驴驹'),('💪','参孙','非利士','JDG.16.28',0,'拿细耳人')]
    it=[dict(e=e,n=k+1,s=s,f=f'{s} · 压迫者：{o} · {kk}',k=kk,g=g,r=r,o=o) for k,(e,s,o,r,g,kk) in enumerate(D)]
    st=[('螺旋第①圈','南方 · 东方','#ffcb5c',[0,1,2]),('螺旋第②圈','北方 · 迦南','#ff9f43',[3,4]),('螺旋第③圈','约旦河东','#ff6fa5',[5,6,7]),('螺旋第④圈','越来越暗','#ff6b6b',[8,9,10,11])]
    return build('jdg12','十二士师',G,it,['一屏图块','完整标题','大·小士师','下降螺旋','特征词谱'],st,'犯罪→受压→呼求→拯救，一圈比一圈深',cols=4,ico='🔄',fn=fn)
# ---------- psalms key 20
@reg('poetry.html',('after','w-ps'),'ps20','钥诗 20 篇')
def m_ps(fn):
    G=[('卷一 1–41','#ffcb5c','大卫'),('卷二 42–72','#ff9f43','可拉 · 大卫'),('卷三 73–89','#ff6fa5','亚萨 · 约之危机'),('卷四 90–106','#5cc8ff','摩西 · 耶和华作王'),('卷五 107–150','#3ee0a1','赞美 · 上行')]
    D=[(1,'🌳','两条路','1.6','智慧'),(2,'👑','受膏者','2.7','弥赛亚君王'),(8,'🌌','人算什么','8.4','创造'),(16,'🛐','不见朽坏','16.10','复活'),(19,'☀️','诸天述说','19.1','启示'),(22,'✝️','为何离弃我','22.1','受难'),(23,'🐑','耶和华是牧者','23.1','信靠'),(32,'🕊️','得赦免','32.1','称义'),
       (45,'💍','王的婚歌','45.6','王与新妇'),(51,'💧','求你洗净','51.10','悔罪'),(72,'🌾','公义的王','72.8','国度'),(73,'⚖️','到神圣所','73.17','智慧'),(89,'📜','大卫之约','89.3','约之危机'),(90,'⏳','世世代代','90.2','永恒'),
       (95,'🙇','不要硬心','95.7','安息'),(103,'🙌','不可忘记','103.2','恩典'),(110,'🪑','坐我右边','110.1','祭司君王'),(119,'📖','脚前的灯','119.105','圣言'),(130,'🌙','从深处','130.4','赦免'),(150,'🎺','哈利路亚','150.6','赞美')]
    gb=lambda p:0 if p<=41 else 1 if p<=72 else 2 if p<=89 else 3 if p<=106 else 4
    it=[dict(e=e,n=p,s=s,f=f'诗{p} · {s} · {kk}',k=kk,g=gb(p),r=f'PSA.{r}') for (p,e,s,r,kk) in D]
    st=[('基督的受难与复活','诗2 · 16 · 22 · 110','#ff6b6b',[1,3,5,16]),('罪与赦免','诗32 · 51 · 130','#5cc8ff',[7,9,18]),('王与约','诗45 · 72 · 89','#ffcb5c',[8,10,12]),('智慧与圣言','诗1 · 19 · 73 · 119','#ff9f43',[0,4,11,17]),('信靠与敬拜','诗8 · 23 · 90 · 95 · 103 · 150','#3ee0a1',[2,6,13,14,15,19])]
    return build('ps20','钥诗 20 篇',G,it,['一屏图块','完整标题','诗篇五卷','指向基督','主题词谱'],st,'点图块看钥节（和合本修订版）',cols=5,ico='🎵',fn=fn)
# ---------- prophets 17
@reg('prophets.html',('after','r-ov'),'pro17','17 位写作先知')
def m_pro(fn):
    import p_proph as P
    from books import BOOKS
    BN={b['id']:b for b in BOOKS}; I=bic()
    AU=['北国','南国','外邦','被掳','归回']; AC={'北国':'#ff6b6b','南国':'#5cc8ff','外邦':'#ff9f43','被掳':'#b78cff','归回':'#2dd4bf'}
    G=[(a+'听众',AC[a],'') for a in AU]
    G=[('对北国','#ff6b6b','以色列'),('对南国','#5cc8ff','犹大'),('对外邦','#ff9f43','尼尼微 · 以东'),('被掳中','#b78cff','巴比伦'),('归回后','#2dd4bf','耶路撒冷')]
    it=[]
    for nm,a,b,au,kg,emp,bid in P.PR:
        if not bid: continue
        bk=BN[bid]
        it.append(dict(e=I[bid],n=f'{a}',s=nm,f=f'{nm} · 约{a}{"–"+str(b) if b!=a else ""} BC · {kg}',k=kw1(bk['one']),g=AU.index(au),h=f'index.html#b-{bid}',emp=emp))
    st=[('亚述时期','8—7世纪','#ff6b6b',[k for k,x in enumerate(it) if x['emp'] in ('亚述','—')]),('巴比伦时期','7—6世纪','#b78cff',[k for k,x in enumerate(it) if '巴比伦' in x['emp'] or x['emp']=='亚述→巴比伦']),('波斯时期','6—5世纪','#2dd4bf',[k for k,x in enumerate(it) if x['emp']=='波斯'])]
    return build('pro17','17 位写作先知',G,it,['一屏图块','完整标题','听众分组','帝国脉络','信息词谱'],st,'数字＝开始年份（BC）',cols=5,ico='🔥',fn=fn)
# ---------- epistles 21
@reg('epistles.html',('after','e-ov'),'ep21','21 封书信')
def m_ep(fn):
    import p_epis as P
    from books import BOOKS
    I=bic(); GO=['早期','大书信','监狱','教牧','希伯来','普通']
    SUB={'早期':'约48–51','大书信':'约55–57','监狱':'约60–62','教牧':'约62–67','希伯来':'约67前','普通':'约45–90'}
    G=[(g+('书信' if g in ('早期','监狱','教牧','普通') else ''),P.GC[g],SUB[g]) for g in GO]
    it=[dict(e=I[b['id']],n=b['ch'],s=b['name'],f=f"{b['name']} · {b['ch']}章 · {kw1(b['one'])}",k=kw1(b['one']),g=GO.index(P.GRP[b['id']]),h=f"index.html#b-{b['id']}",bid=b['id']) for b in BOOKS if b['id'] in P.GRP]
    ix={x['bid']:k for k,x in enumerate(it)}
    T=[('信心 · 称义','罗 · 加 · 来','#ffcb5c',['rom','gal','heb']),('教会 · 基督身体','林前后 · 弗 · 西 · 腓 · 门','#b78cff',['1co','2co','eph','col','php','phm']),('盼望 · 再来','帖前后 · 彼后 · 犹','#ff9f43',['1th','2th','2pe','jud']),('牧养 · 秩序','提前后 · 多','#2dd4bf',['1ti','2ti','tit']),('爱 · 行出信心','雅 · 彼前 · 约壹二三','#5cc8ff',['jas','1pe','1jn','2jn','3jn'])]
    st=[(a,b,c,[ix[i] for i in ids]) for a,b,c,ids in T]
    return build('ep21','21 封书信',G,it,['一屏图块','完整标题','六组','信·望·爱脉络','主题词谱'],st,'数字＝章数',cols=5,ico='✉️',fn=fn)
# ---------- Revelation 22 chapters (index rev section)
@reg('index.html',('after','rev-h'),'rev22','22 章 · 启示录')
def m_rev(fn):
    G=[('所看见的','#ffd27a','1章'),('现在的事','#5cc8ff','2–3章'),('以后的事','#ff6b6b','4–20章'),('新天新地','#3ee0a1','21–22章')]
    D=[('🕯️','人子显现','1.8'),('⛪','四教会','2.10'),('🚪','三教会','3.20'),('🪑','天上宝座','4.11'),('🐑','羔羊开书卷','5.9'),('🐎','六印','6.17'),('🧑‍🤝‍🧑','十四万四千','7.9'),('📯','四号','8.4'),('🦂','五六号','9.20'),('📜','小书卷','10.7'),('👥','两见证人','11.15'),
       ('🐉','妇人与龙','12.11'),('🐻','两兽','13.8'),('🌾','收割','14.13'),('🎶','摩西的歌','15.3'),('🥣','七碗','16.15'),('🍷','大淫妇','17.14'),('🏚️','巴比伦倾倒','18.4'),('🤍','羔羊婚筵','19.7'),('⛓️','千禧年','20.12'),('🏙️','新耶路撒冷','21.3'),('🌳','生命河','22.20')]
    KW=['阿拉法·俄梅戛','至死忠心','我站在门外','配得荣耀','羔羊配得','忿怒的大日','无数的人','圣徒的祈祷','仍不悔改','奥秘成全','国成了主的国','羔羊的血','羔羊生命册','在主里死','万国的王','警醒','万王之王','从那城出来','婚娶的时候','案卷展开','神与人同住','我愿你来']
    it=[]
    for k,(e,s,r) in enumerate(D):
        c,v=r.split('.'); g=0 if k<1 else 1 if k<3 else 2 if k<20 else 3
        it.append(dict(e=e,n=k+1,s=s,f=f'启{k+1}章 · {s} · 钥节 {c}:{v}',k=KW[k],g=g,r=f'REV.{c}.{v}'))
    st=[('七教会','1–3','#5cc8ff',[0,1,2]),('七印','4–7 · 宝座与羔羊','#ffd27a',[3,4,5,6]),('七号','8–11','#ff9f43',[7,8,9,10]),('大争战','12–14 · 龙与兽','#ff6b6b',[11,12,13]),('七碗','15–16','#ff6fa5',[14,15]),('审判与得胜','17–20','#b78cff',[16,17,18,19]),('成全','21–22 · 创世记的回响','#3ee0a1',[20,21])]
    return build('rev22','22 章 · 启示录',G,it,['一屏图块','完整标题','1:19 三段','七重循环','钥词谱'],st,'点图块看本章钥节（和合本修订版）',cols=6,ico='👑',fn=fn)
# ---------- creeds: Apostles 12 articles + Athanasian 42
@reg('creeds.html',('after','apostles'),'ap12','使徒信经 12 条')
def m_ap(fn):
    G=[('圣父','#ffcb5c','第1条 · 创造'),('圣子','#ff6b6b','第2–7条 · 救赎'),('圣灵','#3ee0a1','第8–12条 · 成圣')]
    D=[('🌍','父·创造',0,'全能的父','HC 9–10'),('👑','独生子·主',1,'独生子','HC 11–13'),('👶','灵孕·童女生',1,'道成肉身','HC 14'),('✝️','受难·死·葬',1,'代赎','HC 15–16'),('🌅','三日复活',1,'复活','HC 17'),('☁️','升天·右边',1,'坐在右边','HC 18–19'),('⚖️','再来审判',1,'审判','HC 19'),
       ('🕊️','信圣灵',2,'圣灵','HC 20'),('⛪','圣而公教会',2,'圣徒相通','HC 21'),('🧾','罪得赦免',2,'赦免','HC 21'),('🌱','身体复活',2,'复活','HC 22'),('♾️','永生',2,'永生','HC 22')]
    it=[dict(e=e,n=k+1,s=s,f=f'第{k+1}条 · {s} · 海德堡 {hc.split()[1]}问',k=kk,g=g,h='#apostles') for k,(e,s,g,kk,hc) in enumerate(D)]
    st=[('我信 · 神','父与创造','#ffcb5c',[0]),('降卑','成肉身 → 受难 → 埋葬','#ff6b6b',[1,2,3]),('升高','复活 → 升天 → 再来','#ffd27a',[4,5,6]),('圣灵的工作','教会 → 赦罪 → 复活 → 永生','#3ee0a1',[7,8,9,10,11])]
    return build('ap12','使徒信经 12 条',G,it,['一屏图块','完整标题','三位一体三段','降卑→升高','钥词谱'],st,'海德堡第23–58问逐条讲解',cols=4,ico='🌱',fn=fn)
@reg('creeds.html',('after','athanasian'),'ath42','亚他那修信经 42 节')
def m_ath(fn):
    G=[('引言','#ffcb5c','1–2 · 必须持守'),('三位一体','#b78cff','3–28'),('道成肉身','#ff6b6b','29–41'),('结语','#3ee0a1','42')]
    S=['持守大公信仰','否则沉沦','一体三位','不紊不分','三个位格','同一位神','父如何子亦然','皆非受造','皆无限','皆永恒','一位永恒者','一位无限者','皆全能','一位全能者','皆是神','一位神','皆是主','一位主','各是神是主','不可说三神','父非受生','子受生于父','灵从父子出','一父一子一灵','无先后尊卑','同永恒平等','同受敬拜','如此思想三一',
       '须信道成肉身','既是神又是人','与父同质·与母同质','完全的神·完全的人','神性同等·人性低于父','一位非两位','取了人性','二性合于一位格','如灵与肉合一','受难·阴间·复活','升天·再来审判','身体复活·供认','永生·永火','大公信仰·阿们']
    E_=['🛡️','⚠️','🔺','🧩','👤','☝️','🪞','🚫','♾️','⏳','1️⃣','🌌','💪','1️⃣','✨','☝️','👑','1️⃣','⚖️','🚫','🌄','🌟','🕊️','🔢','🟰','🤝','🙇','🧠',
        '✝️','🔗','🧬','💎','⚖️','1️⃣','🫴','🤝','🫀','🌅','☁️','📖','🔥','🙏']
    gi=lambda n:0 if n<=2 else 1 if n<=28 else 2 if n<=41 else 3
    it=[dict(e=E_[k],n=k+1,s=S[k],f=f'第{k+1}节 · {S[k]}',k=S[k],g=gi(k+1),h='#athanasian') for k in range(42)]
    st=[('救恩的门槛','1–2','#ffcb5c',[0,1]),('一体不分','3–6 · 驳撒伯流','#b78cff',list(range(2,6))),('同等属性','7–20 · 永恒·无限·全能','#8b9cff',list(range(6,20))),('位格之别','21–28 · 受生·发出','#5cc8ff',list(range(20,28))),('二性一位','29–37 · 驳聂斯脱利·欧迪奇','#ff6b6b',list(range(28,37))),('基督的工作','38–41 · 再来审判','#ff9f43',list(range(37,41))),('结语','42','#3ee0a1',[41])]
    return build('ath42','亚他那修信经 42 节',G,it,['一屏图块','完整标题','三段结构','护教脉络','钥词谱'],st,'标签为本站提要，原文见上',cols=6,ico='🔺',fn=fn)
# ---------- forms (labels/icons from the user's own 三项联合信条 site map, adapted)
def _rng(sub):
    m=re.search(r'(\d+)(?:–(\d+))?\s*(?:条)?\s*$',sub.strip())
    a=int(m.group(1)); b=int(m.group(2) or a); return a,b
def _band(h):
    m=re.match(r'(.*?) <small>(.*?)</small>',h); return m.group(1),m.group(2)
@reg('forms.html',('after','heidelberg'),'hc52','海德堡 52 主日')
def m_hc(fn):
    R=REF['hc']; cols={}
    G=[('总纲','#d4af37','唯一的安慰 · 主日 1'),('困苦','#e07a5f','认识罪与愁苦 · 主日 2–4'),('拯救','#5aa9e6','信经与圣礼 · 主日 5–31'),('感恩','#81b29a','十诫与主祷文 · 主日 32–52')]
    CI={g[1]:k for k,g in enumerate(G)}
    it=[dict(e=e,n=int(n),s=s,f=R['full'][k][4],k=R['kw'][k][4],g=CI[c],h=f'#hc-ld{int(n)}') for k,(h,c,e,n,s) in enumerate(R['fit'])]
    SC=['#c9a227','#c45c5c','#5b8def','#7c6cf0','#2f9e8f','#3fa07a','#d08a3a','#9b6bd6']
    st=[]
    for j,b in enumerate(R['story']):
        a,sub=_band(b); x,y=_rng(sub.split('主日')[-1]); st.append((a,sub,SC[j%8],[k for k in range(len(it)) if x<=it[k]['n']<=y]))
    return build('hc52','海德堡 52 主日',G,it,['一屏图块','完整标题','三部结构','圣约脉络','关键词谱'],st,'罪 · 救 · 谢',cols=6,ico='📘',fn=fn)
@reg('forms.html',('after','belgic'),'bc37','比利时信条 37 条')
def m_bc(fn):
    R=REF['bc']
    bands=[_band(b) for b in R['bands']]
    G=[];CI={}
    for a,sub in bands: G.append((a,None,sub))
    it=[];gcol={}
    for k,(h,c,e,n,s) in enumerate(R['fit']):
        n=int(n); g=[j for j,(a,sub) in enumerate(bands) if _rng(sub)[0]<=n<=_rng(sub)[1]][0]; gcol[g]=c
        it.append(dict(e=e,n=n,s=s,f=R['full'][k][4],k=R['kw'][k][4],g=g,h=f'#bc-a{n}'))
    G=[(a,gcol[j],sub) for j,(a,_,sub) in enumerate(G)]
    SC=['#5aa9e6','#a78bfa','#81b29a','#d4af37','#e0a35f','#e07a5f','#c9a0dc']
    st=[]
    for j,b in enumerate(R['story']):
        a,sub=_band(b); x,y=_rng(sub); st.append((a,sub,SC[j%7],[k for k in range(len(it)) if x<=it[k]['n']<=y]))
    return build('bc37','比利时信条 37 条',G,it,['一屏图块','完整标题','七部分','信仰脉络','关键词谱'],st,'',cols=6,ico='📗',fn=fn)
@reg('forms.html',('after','dort'),'dt20','多特信经 · 五项教义')
def m_dt(fn):
    R=REF['dort']; HI={'dd-h1':0,'dd-h2':1,'dd-h3-4':2,'dd-h5':3}
    G=[('第一项 · 父的拣选','#c9a227','18 条'),('第二项 · 子的救赎','#c45c5c','9 条'),('第三、四项 · 灵的归正','#5b8def','17 条'),('第五项 · 圣徒的保守','#3fa07a','15 条')]
    HE=['🌟','🩸','💓','🛡️']
    it=[]
    for k,(h,c,e,n,s) in enumerate(R['fit']):
        hd=HI[h]; a=int(n.split('–')[0])
        it.append(dict(e=HE[hd],n=n,s=s,f=R['full'][k][4],k=s,g=hd,h=f'#dt{hd}-{a}'))
    st=[('父拣选','无条件拣选','#c9a227',[k for k,x in enumerate(it) if x['g']==0]),('子救赎','有效的救赎','#c45c5c',[k for k,x in enumerate(it) if x['g']==1]),('灵重生','全然败坏 · 不可抗拒的恩典','#5b8def',[k for k,x in enumerate(it) if x['g']==2]),('神保守','圣徒的坚忍','#3fa07a',[k for k,x in enumerate(it) if x['g']==3])]
    return build('dt20','多特信经 · 五项教义',G,it,['一屏图块','完整标题','四部结构','三一救恩脉络','关键词谱'],st,'数字＝条目范围',cols=5,ico='📕',fn=fn)
# ---------- story: 12 scenes = 4 acts
@reg('story.html',('after','whole'),'sc12','十二场景 · 四幕')
def m_sc(fn):
    D=[('🌳','伊甸','创造与行为之约','创1–2',0,'创造'),('🐍','堕落','原福音 3:15','创3',1,'女人的后裔'),('🌊','洪水','挪亚之约：保存','创6–9',1,'保存'),('🗼','巴别','万国分散','创11',1,'分散'),('⭐','亚伯拉罕','应许万国得福','创12–22',2,'应许'),('🔥','出埃及·西奈','救赎→立约→律法→会幕','出—申',2,'救赎'),
       ('🏞️','进迦南·士师','得地与循环下沉','书—得',2,'得地'),('👑','大卫·圣殿','大卫之约：永远的国','撒—王上',2,'国度'),('💔','分裂·被掳','约的咒诅临到','王上12—王下25',2,'审判'),('🏗️','归回·等候','殿、城、律法，仍在等候','拉—尼—玛',2,'等候'),('✝️','基督','道成肉身·受死·复活·升天·圣灵降临','福音书—徒2',3,'成就'),('🌅','新天新地','教会→再来→神的帐幕在人间','徒—启',3,'成全')]
    G=[('创造','#ffb34d','第一幕'),('堕落','#ff6b6b','第二幕'),('救赎','#ff9f43','第三幕 · 以色列中的预备'),('成全','#3ee0a1','第四幕 · 基督与教会')]
    it=[dict(e=e,n=k+1,s=s,f=f'{s} · {d} · {r}',k=kk,g=g,h='#drama') for k,(e,s,d,r,g,kk) in enumerate(D)]
    st=[('神的国·在伊甸','神的子民在神的地方受神管治','#ffb34d',[0]),('国度失落','罪 · 审判 · 分散','#ff6b6b',[1,2,3]),('国度应许','亚伯拉罕 → 西奈','#ff9f43',[4,5]),('国度预表','迦南 → 大卫 → 被掳 → 归回','#b78cff',[6,7,8,9]),('国度临到·成全','基督 → 新天新地','#3ee0a1',[10,11])]
    return build('sc12','十二场景 · 四幕',G,it,['一屏图块','完整标题','四幕剧','神国脉络','钥词谱'],st,'创造 · 堕落 · 救赎 · 成全',cols=4,ico='🎬',fn=fn)
# ---------- pentateuch: Genesis 10 toledot (tap = verse)
@reg('pentateuch.html',('after','p-tol'),'tol10','十个托勒多')
def m_tol(fn):
    T=[('2.4','天地','🌍','创造的结果',0),('5.1','亚当','🧑','塞特一线',0),('6.9','挪亚','🚢','洪水与新开始',0),('10.1','挪亚三子','🗺️','万国表',0),('11.10','闪','🧬','拣选线收窄',0),
       ('11.27','他拉','⭐','亚伯拉罕故事',1),('25.12','以实玛利','🏜️','落选线：简短',2),('25.19','以撒','🐏','拣选线：详细',1),('36.1','以扫','🏔️','落选线：简短',2),('37.2','雅各','🧥','约瑟故事',1)]
    G=[('原始史','#5cc8ff','创1–11 · 全人类'),('族长史','#ffcb5c','创12–50 · 拣选线'),('落选线','#ff6b6b','简短交代')]
    it=[dict(e=e,n=k+1,s=n,f=f'创{r.replace(".",":")} · 这是{n}的后代 · {d}',k=d,g=g,r=f'GEN.{r}') for k,(r,n,e,d,g) in enumerate(T)]
    st=[('全人类','天地 → 亚当 → 挪亚 → 万国','#5cc8ff',[0,1,2,3]),('收窄','闪 → 他拉（亚伯拉罕）','#ff9f43',[4,5]),('拣选与落选','以实玛利 / 以撒 · 以扫 / 雅各','#ffcb5c',[6,7,8,9])]
    return build('tol10','十个托勒多',G,it,['一屏图块','完整标题','三类','拣选线收窄','钥词谱'],st,'点图块看经文：“这是……的后代”',cols=5,ico='🧬',fn=fn)


# ---------- v14 topics hub: 27 topics
@reg('topics.html',('after','how'),'topics27','27 专题')
def m_topics(fn):
    from topics_data import GROUPS as TG, TOPICS
    COL=['#ffcb5c','#ff9f43','#3ee0a1','#5cc8ff','#b78cff','#ff6fa5','#fbbf24','#2dd4bf','#f87171']
    G=[(t,COL[i],d) for i,(_,_,ic,t,d,_) in enumerate(TG)]
    it=[]; st=[]
    for gi,(_g,f,_ic,_t,_d,tids) in enumerate(TG):
        ks=[]
        for tid in tids:
            T=TOPICS[tid]; ks.append(len(it))
            it.append(dict(e=T['ic'],n=len(it)+1,s=T['title'][:6],f=T['title']+' · '+T['mn'],k=T['mn'][:8],g=gi,h=f'{f}#{tid}',key=tid))
        st.append((TG[gi][3],TG[gi][4],COL[gi],ks))
    return build('topics27','31 专题',G,it,['一屏图块','完整标题','九组结构','圣约脉络','口诀词谱'],st,'九组',cols=7,ico='🗂️',fn=fn)

@reg('topics-contrast.html',('after','tocmini'),'contrast14','二分 14 对')
def m_contrast(fn):
    pairs=[('该隐∥塞特','两条线','#ff6b6b'),('以实∥以撒','两条线','#ff6b6b'),('以扫∥雅各','两条线','#ff6b6b'),
           ('行为∥恩典','两约','#ffcb5c'),('旧约∥新约','两约','#ffcb5c'),('律法∥福音','信息','#ff9f43'),
           ('两座城','城','#b78cff'),('两个亚当','元首','#5cc8ff'),('两条路','道路','#3ee0a1'),
           ('两种智慧','智慧','#fbbf24'),('税吏∥法利赛','人心','#ff6fa5'),('两国度','国','#2dd4bf'),
           ('肉体∥圣灵','生活','#8b9cff'),('西奈∥锡安','山','#ffd27a')]
    G=[('后裔与约','#ff6b6b','6'),('城·亚当·路','#5cc8ff','4'),('其他对照','#b78cff','4')]
    gi=[0,0,0,0,0,0,1,1,1,2,2,2,2,1]
    it=[dict(e='⚖️',n=k+1,s=a,f=a+' · '+b,k=b,g=gi[k],h='#contrast',key='c'+str(k)) for k,(a,b,col) in enumerate(pairs)]
    st=[('后裔与约','三条线·两约·律法福音','#ff6b6b',[0,1,2,3,4,5]),('城亚当路智','城·亚当·路·智慧','#5cc8ff',[6,7,8,9]),('人心国度灵山','税吏·国度·肉体·锡安','#b78cff',[10,11,12,13])]
    return build('contrast14','二分 14 对',G,it,['一屏图块','完整标题','三部结构','圣约脉络','关键词谱'],st,'',cols=7,ico='⚖️',fn=fn)

# ---------- v15 topics-church: 16-tile memory map (4 topics x 4 pillars)
@reg('topics-church.html',('after','tocmini'),'church16','教会·三职·救恩·末世 16 钥')
def m_church(fn):
    D=[
      ('📖','纯正宣道','真教会第一记号：以圣经传基督','比利时29条',0,'#church'),
      ('💧','纯正圣礼','洗礼入约·圣餐属灵真实临在','海德堡65–82问',0,'#church'),
      ('🔑','教会纪律','天国钥匙：挽回弟兄维护圣洁','太18:15–18',0,'#church'),
      ('⛪','圣而公教会','不可见/可见 · 争战/凯旋','比利时27–28条',0,'#church'),
      ('📣','大先知','显明父旨意·圣道圣灵光照','海德堡31问',1,'#offices'),
      ('🩸','大祭司','一次献己赎罪·天上长远代求','来7:25',1,'#offices'),
      ('👑','永恒君王','圣道圣灵治理·保护教会到底','弗1:22',1,'#offices'),
      ('🤝','信徒三职','见证主名·献上活祭·与罪争战','海德堡32问',1,'#offices'),
      ('⚡','拣选重生','创世前拣选·圣灵先重生后生信','多特一·三四',2,'#ordo'),
      ('⚖️','因信称义','一次法庭宣告·归算基督之义','海德堡60问',2,'#ordo'),
      ('🌱','渐进成圣','治死旧人活出新人·感恩果子','海德堡86问',2,'#ordo'),
      ('🛡️','坚忍得荣','神保守真信徒到底·终必得荣','罗8:29–30',2,'#ordo'),
      ('⏳','已然未然','首临开启天国·再来完全成全','两世代交叠',3,'#eschatology'),
      ('📜','无千禧年','启20一千年＝整个教会时代','七循环异象',3,'#eschatology'),
      ('🎺','复活审判','死人身体复活·审判主即救主','海德堡52·57问',3,'#eschatology'),
      ('🌅','新天新地','神的帐幕在人间·面对面同住','启21:1–5',3,'#eschatology'),
    ]
    G=[('教会圣礼','#5cc8ff','4'),('基督三职','#ffcb5c','4'),('救恩次序','#3ee0a1','4'),('末世新天','#b78cff','4')]
    it=[dict(e=e,n=k+1,s=s,f=f'{s} · {d} · {r}',k=r,g=g,h=h) for k,(e,s,d,r,g,h) in enumerate(D)]
    st=[('教会与圣礼','道·礼·纪三记号 · 洗礼圣餐','#5cc8ff',[0,1,2,3]),
        ('基督三重职分','先知·祭司·君王 · 信徒分享','#ffcb5c',[4,5,6,7]),
        ('救恩次序金链','拣选→重生→称义→成圣→坚忍得荣','#3ee0a1',[8,9,10,11]),
        ('末世新天新地','已然未然·无千禧年·复活·新天新地','#b78cff',[12,13,14,15])]
    return build('church16','教会·三职·救恩·末世 16 钥',G,it,['一屏图块','完整标题','四题结构','圣约脉络','关键词谱'],st,'四题十六钥',cols=4,ico='⛪',fn=fn)

@reg('prophetic-genre.html',('before','essence'),'proph_g','预言书 12 钥')
def m_proph_g(fn):
    D=[
      ('⚖️','圣约诉讼','呼天唤地·控告背约·公义追讨','弥6:1–8',0,'#essence'),
      ('🗣️','宣讲为主','面向当代呼召悔改·非水晶球','Forth-telling',0,'#essence'),
      ('🔭','预告盼望','穿透审判见余民与永远国度','Fore-telling',0,'#essence'),
      ('🔥','审判神谕','因你们背约→所以耶和华如此说','摩2·赛5',1,'#oracles'),
      ('🌈','拯救神谕','到那日·新心新灵·弥赛亚作王','耶31·结36',1,'#oracles'),
      ('🎭','象征行动','何娶淫妇·耶打瓦瓶·结画围城','看得见的讲道',1,'#sym-act'),
      ('⛰️','先知透视','近远山峰重叠·间隔教会时代','路4:18–21',2,'#perspective'),
      ('👁️','天启异象','但以理·启示录·象征数字兽角','安慰受苦教会',2,'#apocalyptic'),
      ('🔄','循环平行','启示录七组异象反复映照末世','无千禧年',2,'#apocalyptic'),
      ('🤝','圣约统一','以色列与教会同属一恩典之约','罗11·加3',3,'#hermeneutics'),
      ('✝️','基督中心','一切应许在基督里都是是的','林后1:20',3,'#hermeneutics'),
      ('📜','认信印证','预言应验证明圣经出于神','比利时5·25条',3,'#hermeneutics'),
    ]
    G=[('本质','#ffcb5c','3'),('神谕','#ff6b6b','3'),('透视与天启','#5cc8ff','3'),('改革宗解经','#3ee0a1','3')]
    it=[dict(e=e,n=k+1,s=s,f=f'{s} · {d} · {r}',k=r,g=g,h=h) for k,(e,s,d,r,g,h) in enumerate(D)]
    st=[('本质定位','圣约诉讼 · 宣讲与预告','#ffcb5c',[0,1,2]),
        ('神谕形式','审判 · 拯救 · 象征行动','#ff6b6b',[3,4,5]),
        ('透视与天启','山峰透视 · 天启循环平行','#5cc8ff',[6,7,8]),
        ('改革宗解经','圣约统一 · 基督中心 · 认信印证','#3ee0a1',[9,10,11])]
    return build('proph_g','预言书 12 钥',G,it,['一屏图块','完整标题','四维结构','解经脉络','关键词谱'],st,'预言书十二钥',cols=4,ico='📯',fn=fn)

@reg('sitemap.html',('before','arch'),'sitemap7','全站七大主题')
def m_sitemap7(fn):
    from lib import GROUPS,PNUM
    gcols=['#ffcb5c','#3ee0a1','#ff6b6b','#b78cff','#5cc8ff','#f472b6','#2dd4bf']
    G=[(gn,gcols[k%len(gcols)],f'{len(ps)}页') for k,(g,gn,gi,ps) in enumerate(GROUPS)]
    it=[]; st=[]
    for k,(g,gn,gi,ps) in enumerate(GROUPS):
        idxs=[]
        for f,i,t,d in ps:
            idxs.append(len(it))
            it.append(dict(e=i,n=PNUM[f],s=t[:5],f=f'{PNUM[f]} {t} · {d}',k=t,g=k,h=f))
        st.append((f'{g}. {gn}',f'{len(ps)} 页',gcols[k%len(gcols)],idxs))
    return build('sitemap7','全站七大主题',G,it,['一屏图块','完整标题','七大主题','学习脉络','页面词谱'],st,'点图块直达页面',cols=6,ico='🗺️',fn=fn)

@reg('books-matrix.html',('before','flow-66'),'ten10','十类文体 · 66 卷')
def m_ten10(fn):
    G=[('旧约·根基历史','#5ec8ff','2类'),('旧约·智慧先知','#ff9f43','3类'),('新约·福音教会','#ff6b6b','2类'),('新约·书信终局','#b78cff','3类')]
    rows=[
        ('⚖️','5','律法书','创—申 · 187章 · 创造堕落立约律法','起出圣数重',0,'index.html#law-h'),
        ('🏛️','12','历史书','书—斯 · 249章 · 得地王国被掳归回','得地到归回',0,'index.html#hist-h'),
        ('🎼','5','诗歌智慧','伯—歌 · 243章 · 受苦敬拜智慧爱','敬畏耶和华',1,'index.html#poet-h'),
        ('🔥','5','大先知','赛—但 · 183章 · 审判安慰新约国度','受苦仆人',1,'index.html#majp-h'),
        ('📯','12','小先知','何—玛 · 67章 · 圣约诉讼余民盼望','耶和华日子',1,'index.html#minp-h'),
        ('✝️','4','福音书','太—约 · 89章 · 君王仆人人子神子','四幅基督像',2,'index.html#gosp-h'),
        ('🕊️','1','使徒行传','徒 · 28章 · 圣灵降临福音到地极','教会扩展',2,'index.html#acts-h'),
        ('✉️','13','保罗书信','罗—门 · 87章 · 因信称义基督联合','恩典与教会',3,'index.html#paul-h'),
        ('📨','8','普通书信','来—犹 · 34章 · 患难中持守真道','坚忍与真道',3,'index.html#gen-h'),
        ('👑','1','启示录','启 · 22章 · 羔羊得胜新天新地','万有更新',3,'index.html#rev-h'),
    ]
    it=[dict(e=e,n=n,s=s,f=f,k=k,g=g,h=h) for e,n,s,f,k,g,h in rows]
    st=[('旧约根基','律5+史12','#5ec8ff',[0,1]),('旧约心灵与预言','诗5+先17','#ff9f43',[2,3,4]),('基督与教会','福4+徒1','#ff6b6b',[5,6]),('教义与终局','信21+启1','#b78cff',[7,8,9])]
    return build('ten10','十类文体 · 66 卷',G,it,['一屏图块','完整标题','四段分组','救赎史脉络','口诀词谱'],st,'数字＝卷数 · 点击直达 1.1',cols=5,ico='🧭',fn=fn)
