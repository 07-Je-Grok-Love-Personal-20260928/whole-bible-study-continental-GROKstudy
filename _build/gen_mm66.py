"""Generate authoritative _build/data/mm66.json for all 66 Bible books & all 1,189 chapters."""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import books, vref

T2S = str.maketrans({'裏':'里','羣':'群','徵':'征','鈎':'钩','摺':'折','爲':'为','衆':'众','啓':'启'})
STAGE_COLS = ['#d4a017', '#2e9e6b', '#3b82f6', '#e0654a', '#8b5cf6', '#0d9488']

# 10 genre module definitions
GENRES = [
    ('law',  '2.1', 'mm-law.html',            '⚖️', '律法书',     '摩西五经 · 创造、救赎、立约与圣洁律法', 'ot'),
    ('hist', '2.2', 'mm-history.html',        '🏛️', '历史书',     '十二卷 · 得地、士师、王国兴衰、被掳与归回', 'ot'),
    ('poet', '2.3', 'mm-poetry.html',         '🎼', '诗歌智慧书', '五卷 · 苦难、敬拜赞美、敬畏智慧与良人契合', 'ot'),
    ('majp', '2.4', 'mm-major-prophets.html', '🔥', '大先知书',   '五卷 · 圣约审判、受苦仆人、新心新灵与国度异象', 'ot'),
    ('minp', '2.5', 'mm-minor-prophets.html', '📯', '小先知书',   '十二先知 · 耶和华的日子、余民归回与弥赛亚盼望', 'ot'),
    ('gosp', '2.6', 'mm-gospels.html',        '✝️', '福音书',     '四福音 · 君王、仆人、人子、神子道成肉身成就救赎', 'nt'),
    ('acts', '2.7', 'mm-acts.html',           '🕊️', '使徒行传',   '圣灵降临 · 复活基督借使徒从耶路撒冷直到地极建教会', 'nt'),
    ('paul', '2.8', 'mm-paul.html',           '✉️', '保罗书信',   '十三卷 · 因信称义、在基督里的新人、教会秩序与牧养', 'nt'),
    ('gen',  '2.9', 'mm-general.html',        '📨', '普通书信',   '八卷 · 更美大祭司、真信心、苦难盼望、相爱与真道争辩', 'nt'),
    ('rev',  '2.10','mm-revelation.html',     '👑', '启示录',     '羔羊得胜 · 历史主权、审判巴比伦与新天新地圣城降临', 'nt'),
]

# Redemptive-history 4 acts classification per book id
BOOK_ACT = {
    'gen':'creation','exo':'redemption','lev':'redemption','num':'fall','deu':'redemption',
    'jos':'redemption','jdg':'fall','rut':'redemption','1sa':'redemption','2sa':'redemption',
    '1ki':'fall','2ki':'fall','1ch':'redemption','2ch':'fall','ezr':'redemption','neh':'redemption','est':'redemption',
    'job':'fall','psa':'redemption','pro':'creation','ecc':'fall','sng':'creation',
    'isa':'consummation','jer':'fall','lam':'fall','ezk':'consummation','eze':'consummation','dan':'consummation',
    'hos':'fall','joe':'consummation','amo':'fall','oba':'fall','jon':'redemption','mic':'redemption',
    'nah':'fall','hab':'fall','zep':'consummation','hag':'redemption','zec':'consummation','mal':'consummation',
    'mat':'redemption','mrk':'redemption','luk':'redemption','jhn':'redemption','act':'redemption',
    'rom':'redemption','1co':'redemption','2co':'redemption','gal':'redemption','eph':'redemption',
    'php':'redemption','col':'redemption','1th':'consummation','2th':'consummation','1ti':'redemption',
    '2ti':'redemption','tit':'redemption','phm':'redemption',
    'heb':'redemption','jas':'redemption','1pe':'consummation','2pe':'consummation',
    '1jn':'redemption','2jn':'redemption','3jn':'redemption','jud':'consummation','rev':'consummation',
}

# Curated structural stages (name, summary, start_ch, end_ch) for every book
BOOK_STAGES = {
    'GEN': [('太初创造与堕落','创造天地、堕落与恩典首许',1,5),('洪水与列国分散','挪亚方舟、彩虹之约与巴别塔',6,11),('亚伯拉罕之约','蒙召、称义、立约与献以撒',12,25),('以撒与雅各','拣选次子、天梯与更名以色列',26,36),('约瑟与下埃及','受苦升迁、保全圣约余种',37,50)],
    'EXO': [('为奴与十灾','摩西蒙召、逾越节羔羊与出埃及',1,12),('红海与旷野','过红海、吗哪、盘石出水与征战',13,18),('西奈立约与十诫','立约典章、十诫与圣约之血',19,24),('会幕蓝图与金牛犊','天上样式、金牛犊危机与中保代求',25,34),('建造会幕荣光充满','甘心奉献、按样式造成、荣光充满',35,40)],
    'LEV': [('五祭条例','燔素平安赎罪赎愆五祭指向基督',1,7),('祭司承职与圣洁','亚伦受膏、拿答亚比户的警戒',8,10),('洁净与赎罪日','礼仪洁净、麻风条例与大赎罪日',11,16),('圣洁法典','你们要圣洁、节期与禧年安息',17,25),('圣约赏罚与许愿','顺服蒙福、背约管教与奉献条例',26,27)],
    'NUM': [('西奈数点与安营','圣约军队编组、利未人与拿细耳人',1,10),('旷野怨言与加低斯','探子报恶信、不信一代倒毙旷野',11,19),('铜蛇与巴兰祝福','击打盘石、仰望铜蛇、神必赐福',20,25),('新一代数点与分地','新一代预备、约书亚按手与摩押平原',26,36)],
    'DEU': [('第一篇：历史回顾','追述西奈到摩押的信实恩典',1,4),('第二篇：十诫与爱神','示玛宣言、独一敬拜与圣约律例',5,26),('第三篇：立约更新','以巴路基利心祝福咒诅与心里受割礼',27,30),('摩西遗歌与离世','约书亚接棒、摩西之歌、祝福十二支派',31,34)],
    'JOS': [('进迦南与得胜','过约旦河、耶利哥倒塌与艾城教训',1,8),('南征北战平定','基遍立约、日月停止与列王败亡',9,12),('拈阄分地与逃城','十二支派产业、利未城与逃城',13,21),('临终劝勉与立约','示剑重申：至于我和我家必事奉耶和华',22,24)],
    'JDG': [('未赶净外邦','背约起头、俄陀聂、以笏与底波拉',1,5),('基甸与亚比米勒','三百勇士得胜与王权试探',6,9),('耶弗他与参孙','草率许愿、拿细耳人力量与软弱',10,16),('没有王的混乱','米迦偶像、基比亚恶行——急需合神心意之王',17,21)],
    'RUT': [('归回伯利恒','饥荒丧夫、路得效忠与投靠主翼',1,1),('田间拾穗','波阿斯恩待、至近亲属的伏笔',2,2),('禾场求赎','按律法求尽至近亲属买赎之责',3,3),('城门买赎得子','买赎成婚、生俄备得——大卫与基督先祖',4,4)],
    '1SA': [('撒母耳兴起','哈拿祷告、约柜被掳与以便以谢',1,7),('扫罗受膏与失职','求立君王、私自献祭与亚玛力背命',8,15),('大卫受膏与逃亡','击败歌利亚、约拿单之谊、扫罗追杀',16,26),('扫罗阵亡','隐多珥求问、基利波山败亡',27,31)],
    '2SA': [('大卫登基与约柜','哀歌登基、攻取耶路撒冷、运约柜',1,6),('大卫之约与扩境','永远国度宝座应许、恩待米非波设',7,10),('拔示巴之罪与悔改','犯罪受责、拿单指责与家室刀剑',11,14),('押沙龙叛乱与晚年','逃离回朝、大卫感恩诗与阿劳拿禾场',15,24)],
    '1KI': [('所罗门登基建殿','求智慧、建造圣殿、荣光充满与示巴女王',1,10),('王国分裂与偶像','所罗门晚节、罗波安与耶罗波安金牛犊',11,16),('以利亚与巴力对决','迦密山降火、何烈山微声、亚哈败亡',17,22)],
    '2KI': [('以利沙双倍灵力','以利亚升天、医治乃缦与神迹护佑',1,8),('耶户革命与北国亡','北国列王行恶、主前722年亚述掳以色列',9,17),('希西家约西亚复兴','亚述围城蒙救、重寻律法书、约西亚改革',18,23),('耶路撒冷沦陷','巴比伦三度围攻、圣殿被焚与约雅斤蒙恩',24,25)],
    '1CH': [('亚当到归回族谱','九章族谱锁定犹大君王与利未祭司血脉',1,9),('大卫登基与约柜','扫罗阵亡、勇士归附、安放约柜与大卫之约',10,17),('争战得胜与备殿','扩展疆土、数点百姓、筹备圣殿与利未班次',18,29)],
    '2CH': [('所罗门圣殿荣光','建殿献殿、火降坛上、敬拜中心确立',1,9),('犹大早期列王','亚撒、约沙法复兴与圣约倚靠',10,20),('危机与希西家改革','约阿施、乌西雅、希西家守逾越节与抗亚述',21,32),('约西亚到古列诏书','最后复兴、被掳七十年与古列下诏归回建殿',33,36)],
    'EZR': [('所罗巴伯重建圣殿','古列诏书、立根基、克服拦阻、献殿守节',1,6),('以斯拉归回复兴','通达律法的文士、痛哭认罪与圣洁改革',7,10)],
    'NEH': [('重建耶路撒冷城墙','禁食祷告、五十二天完工、内外防敌',1,7),('律法宣读与立约','水门讲道、住棚节、全国认罪立约与整顿圣洁',8,13)],
    'EST': [('王后废立与以斯帖','亚哈随鲁设宴、以斯帖蒙选、末底改揭谋',1,2),('哈曼阴谋与禁食','灭族诏书、焉知不是为现今的机会',3,5),('神护理大反转','哈曼自食恶果、犹大人得胜设普珥节',6,10)],
    'JOB': [('序幕：天上试炼','义人受苦、丧产丧子仍称颂耶和华',1,3),('三友三轮辩论','报应神学破产、约伯呼求天上中保与救赎主',4,27),('智慧诗与以利户','智慧惟属神、以利户为神公义与管教申辩',28,37),('神旋风回应与复兴','创造主权问答、尘土懊悔、加倍赐福与代祷',38,42)],
    'PSA': [('卷一（1–41）：大卫诗','两路人生、弥赛亚君王、好牧人与认罪盼望',1,41),('卷二（42–72）：可拉与大卫','渴慕神、避难所、痛悔诗51与所罗门王权',42,72),('卷三（73–89）：亚萨与圣约','恶人亨通之谜、圣所领悟与大卫之约哀求',73,89),('卷四（90–106）：耶和华作王','摩西祷告、永恒主权、创造与信实历史',90,106),('卷五（107–150）：上行与哈利路亚','律法诗119、上行诗、大赞美诗终曲',107,150)],
    'PRO': [('智慧父训（1–9）','敬畏耶和华是智慧开端、智慧呼唤与远离愚昧',1,9),('所罗门箴言集（10–24）','义人恶人对比、言语工作家庭与君王公义',10,24),('希西家抄录集（25–29）','君王治理、友道警世与管教智慧',25,29),('亚古珥与才德妇人','谦卑祷告、利慕伊勒母训与才德妇人赞歌',30,31)],
    'ECC': [('日光之下皆虚空','劳碌智慧享乐皆捕风，人受限于时间',1,3),('人间不公与敬畏','压迫贪婪与进神殿谨慎言语',4,6),('智慧生活之道','好名胜膏油、喜乐领受神赏赐的份',7,10),('趁年幼记念造物主','衰老图景、总意：敬畏神谨守祂诫命',11,12)],
    'SNG': [('相慕与渴想','良人佳偶初遇、赞美与爱的苏醒',1,2),('迎娶与联合','华轿迎娶、园中赞美与新婚契合',3,4),('失落与重寻','深夜寻觅、良人肖像与重归于好',5,6),('爱的坚贞如死','爱情众水不能息灭、呼唤良人速来',7,8)],
    'ISA': [('犹大与列国审判','天地作证、以马内利童女生子、列国神谕',1,27),('信靠神与希西家','房角石应许、亚述覆灭、巴比伦预言',28,39),('安慰与受苦仆人','你们的神在这里、四首仆人之歌与代赎53章',40,55),('新约余民新天新地','圣灵膏抹、万民祷告殿、新天新地永福',56,66)],
    'JER': [('蒙召与圣殿讲道','母腹拣选、斥责虚假敬拜、假先知与陶匠',1,20),('列王冲突与新约书','真假先知、七十年被掳、31章新约刻心版',21,33),('耶路撒冷围城沦陷','烧书卷、入淤泥、城破被掳与流亡埃及',34,45),('列国神谕与尾声','审判埃及巴比伦列国、约雅斤出监曙光',46,52)],
    'LAM': [('城破哀哭','锡安如寡妇独坐、承认耶和华公义',1,2),('慈爱永不断绝','全书中心3章：每早晨都是新的，你的信实极其广大',3,3),('悔改呼求复兴','圣城倾覆之痛、求主使我们回转更新',4,5)],
    'EZK': [('荣耀宝座与审判','迦巴鲁异象、守望者、荣耀离开圣殿',1,11),('责备背约与围城','个人责任18章、不忠比喻、圣城终遭审判',12,24),('列国神谕','审判推罗埃及等七国、显明我是耶和华',25,32),('好牧人新心与新殿','34好牧人、36新心新灵、37枯骨复苏、40–48新圣殿生命河',33,48)],
    'DAN': [('宫廷忠诚与解梦','立志不沾王膳、巨像砸碎、火窑与狮子坑',1,6),('四兽人子与七十个七','亘古常在者、人子得国、认罪祷告与弥赛亚被剪除',7,9),('末后争战与复活','南北王争战、大艰难、义人复活发光如星',10,12)],
    'HOS': [('破碎婚姻喻背约','娶歌篾、非我民反转成永生神儿女',1,3),('控告北国离弃真神','无知识灭亡、以法莲如未翻的饼',4,10),('父爱不舍与医治','慈绳爱索、归向主必蒙医治如春露',11,14)],
    'JOL': [('蝗灾与撕裂心肠','蝗虫如军、呼召全国禁食痛哭归向神',1,2),('圣灵浇灌与末日','凡有血气的得圣灵、约沙法谷审判与锡安复兴',2,3)],
    'AMO': [('列国与以色列审判','三番四次犯罪、狮子吼叫、斥责欺压穷人',1,6),('五异象与大卫倒塌帐幕','准绳夏果异象、必重建大卫倒塌的帐幕',7,9)],
    'OBA': [('以东骄傲与国度归主','斥责以东幸灾乐祸、耶和华的日子临近、国度必归耶和华',1,1)],
    'JON': [('逃避使命与大鱼','往他施逃跑、风浪抛海、鱼腹感恩祷告',1,2),('尼尼微悔改与蓖麻','全城披麻蒙赦、神以蓖麻教导普世怜悯',3,4)],
    'MIC': [('审判首领与假先知','撒马利亚耶路撒冷受审、斥责剥削',1,3),('伯利恒君王与行公义','5章伯利恒出永恒君王、6:8行公义好怜悯、罪投深海',4,7)],
    'NAM': [('神公义烈怒','不轻易发怒却万不以有罪为无罪',1,1),('尼尼微倾覆','残暴亚述京城彻底覆灭、报平安好消息',2,3)],
    'HAB': [('先知两问与因信得生','义人必因信得生、迦勒底人五祸',1,2),('无花果不发旺之歌','追念红海救恩、一无所有仍因救我的神欢欣',3,3)],
    'ZEP': [('耶和华大日审判','审判犹大与列国、呼召谦卑人寻求公义',1,2),('锡安欢呼神默然爱你','赐洁净嘴唇、耶和华在你中间必因你欢欣喜乐',3,3)],
    'HAG': [('醒悟重建圣殿','省察己行、神与你们同在、后殿荣耀大过先殿',1,2)],
    'ZEC': [('八异象与大祭司洁净','夜间八异象、约书亚换华美衣、不靠势力靠圣灵',1,6),('谦卑骑驴王与牧人被击','骑驴进城、三十块钱、仰望所扎、洗罪泉源',7,14)],
    'MAL': [('圣约辩论与洁净祭司','我曾爱你们、斥责敷衍献祭与休妻',1,2),('立约使者与公义日头','十一奉献、炼金之火、公义日头带医治翅膀',3,4)],
    'MAT': [('君王降生与登山宝训','家谱降生、受洗试探、天国宪章5–7章',1,7),('神迹差遣与天国比喻','十神迹、差遣十二使徒、七个天国比喻',8,13),('教会盘石与变像','彼得认信、登山变像、饶恕与天国谦卑',14,20),('受难复活大使命','荣进圣城、橄榄山、十字架、复活与万民大使命',21,28)],
    'MRK': [('加利利权能服事','立刻行动、赶鬼医病、平静风浪与五饼二鱼',1,8),('十架之路门徒训练','该撒利亚认信、三次预言受难、人子来乃要服事人',8,10),('耶路撒冷受难复活','洁净圣殿、客西马尼、百夫长认信与空墓',11,16)],
    'LUK': [('降生序曲与受膏','施洗约翰与耶稣降生、拿撒勒宣言、呼召门徒',1,4),('加利利医治与教导','平原宝训、慈悲好撒马利亚人、失羊失钱浪子',5,15),('走向耶路撒冷','撒该悔改、十个麻风、法利赛人与税吏',16,19),('受难复活与以马忤斯','最后晚餐、十字架救强盗、以马忤斯讲明圣经与升天',20,24)],
    'JHN': [('道成肉身与七神迹','太初有道、迦拿水变酒、重生、活水、生命粮、拉撒路复活',1,12),('楼房临别讲论','洗脚、道路真理生命、真葡萄树、保惠师与大祭司祷告',13,17),('荣耀十架与复活差遣','成了！空墓、多马认信、提比哩亚海边三次托付牧羊',18,21)],
    'ACT': [('耶路撒冷','升天到司提反殉道，圣灵浇灌建教会',1,7),('犹太·撒马利亚','逼迫分散、扫罗归信、哥尼流外邦五旬节',8,12),('直到地极·宣教旅程','耶路撒冷会议、保罗三次宣教深入欧亚',13,20),('锁链见证·终于罗马','受审申辩、航海船难、罗马放胆传神国',21,28)],
    'ROM': [('普世罪恶与因信称义','福音本是神的大能、世人都犯了罪、唯独因信称义',1,5),('成圣自由与圣灵得胜','与基督同死同活、脱离律法捆绑、8章永不隔绝之爱',6,8),('主权拣选与以色列','陶匠主权、信从听道来、橄榄树嫁接与万有本于祂',9,11),('活祭生活与彼此接纳','献上活祭、顺服掌权、彼此相爱与宣教异象',12,16)],
    '1CO': [('分门结党与十架智慧','唯独传钉十架的基督、圣灵参透万事',1,4),('教会圣洁与婚姻自由','教会纪律、身体是圣灵殿、婚姻与祭偶像之物',5,10),('敬拜秩序、爱与复活','主餐、恩赐如身子、13章爱的颂歌、15章基督复活初熟果',11,16)],
    '2CO': [('新约执事与瓦器宝贝','苦难安慰、字句叫人死精意叫人活、瓦器里藏宝贝',1,7),('马其顿捐献榜样','因基督成为贫穷叫我们富足、甘心乐意奉献',8,9),('软弱中显完全能力','保罗为使徒权柄辩护、我的恩典够你用',10,13)],
    'GAL': [('唯独福音与使徒权柄','没有别的福音、安提阿当面抵挡、与基督同钉十架',1,2),('因信称义与亚伯拉罕之约','律法是训蒙师傅、在基督里都是神儿子',3,4),('圣灵自由与九果','靠圣灵行事、结出圣灵九果、唯独夸主十字架',5,6)],
    'EPH': [('在基督里的属灵福气','三一神救赎颂赞、本乎恩因着信、两下合而为一',1,3),('行事与蒙召相称','教会合一长大、脱旧穿新、夫妻亲子主仆、全副军装',4,6)],
    'PHP': [('锁链兴旺福音与谦卑颂','活着就是基督、2章基督虚己升高颂歌',1,2),('认识基督为至宝与喜乐','丢弃万事、向着标竿直跑、靠主常喜乐与知足秘诀',3,4)],
    'COL': [('基督至高与丰盛','看不见之神的像、万有靠祂造、神本性一切丰盛',1,2),('思念上面事与新人生活','与基督一同复活、治死地上肢体、凡事奉主名行',3,4)],
    '1TH': [('信心榜样与牧者心肠','离弃偶像归向真神、如乳母父亲牧养',1,3),('圣洁生活与主再临','远离淫行、主必从天降临、光明之子警醒盼望',4,5)],
    '2TH': [('公义审判与抵挡不法者','患难得安慰、大罪人显露前必有离道反教',1,2),('站立得稳与殷勤作工','坚守真道传统、若不肯做工就不可吃饭',3,3)],
    '1TI': [('防备异端与真道管家','律法正当功用、基督降世救罪人、唯一中保',1,2),('长老执事与敬虔奥秘','监督执事资格、教会是真理柱石、操练敬虔',3,4),('牧养群羊与防贪爱钱财','善待寡妇长老、敬虔加上知足、打美好仗',5,6)],
    '2TI': [('挑旺恩赐与福音精兵','不以福音为耻、交托忠心能教导人、按正意分解真道',1,2),('末世圣经全备与凯旋','圣经都是神所默示、务要传道、公义冠冕存留',3,4)],
    'TIT': [('设立长老与纯正教义','革哩底设立长老、各年龄信徒圣洁品格',1,2),('恩典洗净与热心为善','重生洗与圣灵更新、远离无知辩论',3,3)],
    'PHM': [('在基督里接纳弟兄','保罗为阿尼西母代求、归算代偿、不再是奴仆乃是亲爱弟兄',1,1)],
    'HEB': [('基督超越天使摩西','神荣耀光辉、儿女共享血肉、真安息',1,4),('麦基洗德更美大祭司','更美之约、一次献上永成赎罪、坦然进至圣所',5,10),('信心云彩与不震动国','11章信心伟人、仰望创始成终耶稣、领受不能震动的国',11,13)],
    'JAS': [('试炼智慧与行道','百般试炼生忍耐、不可单听道要行道',1,2),('信心与行为、制伏舌头','没有行为的信心是死的、勒住舌头、天上智慧',2,3),('亲近神与忍耐祷告','抵挡魔鬼、不可夸口明日、义人祈祷大有功效',4,5)],
    '1PE': [('活泼盼望与君尊祭司','天上基业、圣洁活石、被拣选的族类',1,2),('顺服榜样与为主受苦','基督受苦榜样、常作准备回答盼望缘由、火炼试验',3,4),('牧养群羊与抵挡仇敌','甘心牧养、谦卑束腰、赐诸般恩典的神必亲自成全',5,5)],
    '2PE': [('神圣恩赐与确实预言','分沾神的性情、登山变像见证、圣经无私意解说',1,1),('严斥假师傅','背道假师傅必遭速速灭亡',2,2),('主的日子与新天新地','主看千年如一日、天地熔化、盼望有义居新天新地',3,3)],
    '1JN': [('光中相交与认罪中保','神就是光、认罪必蒙赦免、耶稣作挽回祭',1,2),('神儿女与彼此相爱','不犯罪的记号、分辨诸灵、神就是爱',3,4),('胜过世界与永生确据','信神儿子就有永生、远离偶像',5,5)],
    '2JN': [('在真理与爱中同行','问候蒙拣选太太、按命令相爱、防备不认基督道成肉身者',1,1)],
    '3JN': [('效法善行与接待同工','称赞该犹诚实款待客旅、斥责丢特腓好为首、效法善',1,1)],
    'JUD': [('为真道竭力争辩','问候呼召、斥责假师傅历史鉴戒、在至圣真道上造就与颂赞',1,1)],
    'REV': [('人子与七教会书信','拔摩异象、致亚细亚七教会书信',1,3),('天上宝座与七印','圣哉圣哉圣哉、羔羊配展开书卷、十四万四千与大群众',4,7),('七号与龙兽争战','七号警告、两见证人、妇人与红龙、海兽地兽与十四万四千',8,14),('七碗审判与巴比伦倾倒','末了七灾、大淫妇巴比伦覆灭、羔羊婚筵',15,19),('千年国与新天新地','白色大宝座、新耶路撒冷降临、生命河与主必快来',20,22)],
}

# Single-chapter books broken into 4-5 verse-range section tiles!
SINGLE_CH_SECTIONS = {
    'OBA': [
        ('1–4',   '🦅', '高傲必降', '以东倚仗磐石高处，神必使之降卑', 'OBA.1:1-4',   '骄傲必败', 0),
        ('5–9',   '⚔️', '全然搜劫', '窃贼尚留剩果，以东却被盟友背叛掠尽', 'OBA.1:5-9',   '盟友背叛', 0),
        ('10–14', '💔', '欺压弟兄', '在雅各遭难之日旁观狂傲并截杀逃民', 'OBA.1:10-14', '兄弟之罪', 0),
        ('15–18', '🔥', '耶和华日', '万国受报，雅各家如火烧尽以扫家', 'OBA.1:15-18', '主日审判', 0),
        ('19–21', '👑', '国度归主', '锡安山必有逃脱者，国度必归耶和华', 'OBA.1:19-21', '国度归主', 0),
    ],
    'PHM': [
        ('1–7',   '🤝', '爱心感恩', '称赞腓利门对众圣徒的信心与爱心', 'PHM.1:1-7',   '圣徒相爱', 0),
        ('8–14',  '💌', '凭爱代求', '不凭权柄吩咐，乃为牢中所生儿子阿尼西母恳求', 'PHM.1:8-14',  '凭爱请求', 0),
        ('15–16', '🕊️', '亲爱弟兄', '暂时离开反永远得着，不再是奴仆乃是弟兄', 'PHM.1:15-16', '基督里弟兄', 0),
        ('17–20', '⚖️', '归算我账', '他若亏负你什么，都归在我的账上——福音归算写照', 'PHM.1:17-20', '代偿归算', 0),
        ('21–25', '✨', '深信问安', '深信顺服超乎所求，预备住处与同工问安', 'PHM.1:21-25', '恩惠同在', 0),
    ],
    '2JN': [
        ('1–3',   '📜', '真理问安', '长老致蒙拣选太太与儿女：真理永远同在', '2JN.1:1-3',   '真理同行', 0),
        ('4–6',   '❤️', '彼此相爱', '照父命令遵行真理，爱就是照祂命令行', '2JN.1:4-6',   '真理与爱', 0),
        ('7–9',   '🛡️', '防备敌基督', '不认耶稣道成肉身的就是迷惑人的，要常守基督教训', '2JN.1:7-9',   '守正道', 0),
        ('10–13', '🚪', '不接异端', '不带这教训的不可接进家门，盼望当面谈论满心喜乐', '2JN.1:10-13', '分辨边界', 0),
    ],
    '3JN': [
        ('1–4',   '🌱', '灵兴健壮', '长老致亲爱该犹：听见儿女按真理而行最喜乐', '3JN.1:1-4',   '按真理行', 0),
        ('5–8',   '🏠', '款待客旅', '忠心款待为基督名出外的宣教同工，与真理同工', '3JN.1:5-8',   '接待同工', 0),
        ('9–10',  '⚠️', '斥丢特腓', '责备好为首的丢特腓妄言毁谤、擅逐弟兄', '3JN.1:9-10',  '警戒专权', 0),
        ('11–14', '🌟', '效法善行', '不要效法恶要效法善，称赞低米丢并愿平安归你', '3JN.1:11-14', '效法善行', 0),
    ],
    'JUD': [
        ('1–4',   '⚔️', '为道争辩', '致蒙召蒙爱蒙保守者：为一次交付圣徒的真道竭力争辩', 'JUD.1:1-4',   '护卫真道', 0),
        ('5–7',   '🔥', '三古鉴戒', '出埃及不信者、离本位天使、所多玛蛾摩拉永火鉴戒', 'JUD.1:5-7',   '历史鉴戒', 0),
        ('8–16',  '⛈️', '假师真面', '该隐巴兰可拉之路、无雨云彩、以诺预言主降临审判', 'JUD.1:8-16',  '辨假师傅', 0),
        ('17–23', '🏗️', '真道造就', '在至圣真道上造就自己、圣灵里祷告、怜悯挽回软弱者', 'JUD.1:17-23', '真道建造', 0),
        ('24–25', '👑', '保守颂赞', '那能保守你们不失脚、无瑕无疵站在荣耀前的独一救主神', 'JUD.1:24-25', '荣耀颂赞', 0),
    ],
}

# Hand-curated chapter titles for Proverbs, Ecclesiastes, Song of Songs (which lack RCUV h2 headings on many chapters)
HAND_FULL = {
    'PRO': {
        1:'敬畏耶和华是智慧开端',2:'寻得智慧的赏赐与保护',3:'专心仰赖耶和华莫倚靠聪明',4:'保守心胜过保守一切',
        5:'警戒淫妇忠于幼年之妻',6:'戒作保懒惰与神憎恶七样',7:'远离诱惑免如牛往宰杀之地',8:'智慧在太初创世前就与神同在',
        9:'智慧与愚昧的筵席呼召',10:'义人与恶人的言语和结局',11:'诚实公正与骄傲必败',12:'喜爱管教与口舌医治',
        13:'智慧子听教训与盼望迟延',14:'智慧妇人建家室与敬畏泉源',15:'柔和回答消怒气与神眼遍察',16:'人心筹算路线耶和华指引脚步',
        17:'朋友乃时常亲爱与喜乐良药',18:'耶和华名是坚固台与生死在舌权',19:'贫穷正直胜愚昧与怜悯借给主',20:'酒使人亵慢与王的心在主手',
        21:'王心如陇沟水随神意流转',22:'教养孩童走当行的道与美名胜财',23:'节制酒色与买真理不可卖出',24:'拯救被拉往死地者与勤勉建屋',
        25:'合宜之言如金苹果落银网',26:'愚昧懒惰与传舌人的警诫',27:'铁磨铁磨出刃与朋友忠诚劝诫',28:'遮掩罪过不亨通承认离弃蒙怜恤',
        29:'没有异象民就放肆与敬畏安稳',30:'亚古珥谦卑祷告与自然界四智物',31:'利慕伊勒母训与才德妇人赞歌'
    },
    'ECC': {
        1:'日光之下虚空的虚空',2:'享乐智慧劳碌皆如捕风',3:'凡事都有定期、神将永恒放人心',4:'压迫孤单与三股合成的绳子',
        5:'到神殿谨慎脚步与贪财不满足',6:'有财却不能享用乃虚空之祸',7:'好名胜膏油与忧愁强如喜笑',8:'顺服权柄与敬畏神终必得福',
        9:'生者有指望、喜乐领受神所赐份',10:'死苍蝇败香膏与智慧安静言语',11:'撒种信靠不知哪样发旺',12:'趁年幼记念造物主与全书总意'
    },
    'SNG': {
        1:'良人爱情比酒更美',2:'沙仑玫瑰与谷中百合花',3:'夜寻良人与所罗门华轿迎娶',4:'全美无瑕的佳偶与关锁之园',
        5:'良人叩门失落与超乎万人肖像',6:'属我良人我也属他、合而为一',7:'佳偶舞姿赞美与田间同享爱',8:'爱情如死坚强、众水不能息灭'
    }
}

# Load sibling curated datasets
sys.path.insert(0, '/workspace/Acts-GROKstudy/build')
import mmap_ui as acts_mm, acts_a, acts_b, acts_c, acts_d
ACTS_LIST = {c['no']: c for c in (acts_a.CH_A + acts_b.CH_B + acts_c.CH_C + acts_d.CH_D)}

sys.path.insert(0, '/workspace/pentateuch-GROKstudy/build')
import chapters as pent_ch
PENT_MAP = {'GEN': pent_ch.GENESIS, 'EXO': pent_ch.EXODUS, 'LEV': pent_ch.LEVITICUS, 'NUM': pent_ch.NUMBERS, 'DEU': pent_ch.DEUTERONOMY}

sys.path.insert(0, '/workspace/Revelation-GROKstudy/build')
import chap as rev_ch
REV_MAP = {c['c']: c for c in rev_ch.ALLC}

sys.path.insert(0, '/workspace/Prophets-GROKstudy/src')
import v6_ch_isa, v6_ch_jer, v6_ch_ezk, v6_ch_dan_lam, v6_ch_minor
PROPH_MAP = {
    'ISA': v6_ch_isa.ISA, 'JER': v6_ch_jer.JER, 'EZK': v6_ch_ezk.EZK,
    'DAN': v6_ch_dan_lam.DAN, 'LAM': v6_ch_dan_lam.LAM,
}
MINOR_KEY = {'HOS':'hos','JOL':'jol','AMO':'amo','OBA':'oba','JON':'jon','MIC':'mic','NAM':'nam','HAB':'hab','ZEP':'zep','HAG':'hag','ZEC':'zec','MAL':'mal'}
for k, mk in MINOR_KEY.items():
    if mk in v6_ch_minor.MINOR: PROPH_MAP[k] = v6_ch_minor.MINOR[mk]

import importlib.util
spec_nt = importlib.util.spec_from_file_location('nt_ch', '/workspace/nt-epistles-GROKstudy/build/chapters.py')
nt_ch = importlib.util.module_from_spec(spec_nt); spec_nt.loader.exec_module(nt_ch)
NT_EPI_MAP = {'ROM': nt_ch.CHAPTERS.get('rom', []), '1CO': nt_ch.CHAPTERS.get('1co', []), 'HEB': nt_ch.CHAPTERS.get('heb', [])}

def rcuv_info(code, ch):
    p = f'/workspace/rcuv_raw/{code}.{ch}.json'
    if not os.path.exists(p): return [], ''
    d = json.load(open(p, encoding='utf-8'))
    hs = []
    v1 = ''
    for r in d.get('record', []):
        t = r.get('bible_text', '')
        for h in re.findall(r'<h2>(.*?)</h2>', t):
            h = re.sub(r'<[^>]+>', '', h).strip().translate(T2S)
            if h and h not in ('问候', '祝福', '结语', '卷一', '卷二', '卷三', '卷四', '卷五') and not h.startswith('卷'):
                hs.append(h)
        if not v1 and r.get('sec') == 1:
            v1 = re.sub(r'<h2>.*?</h2>', '', t)
            v1 = re.sub(r'<[^>]+>', '', v1).strip().translate(T2S)
    return hs, v1

# Semantic emoji picker based on keywords
EMOJI_RULES = [
    (r'创世|创造|天地|光暗|六日|太初', '🌍'),
    (r'洪水|方舟|彩虹|挪亚|大鱼|海|河|约旦|红海|水', '🌊'),
    (r'火|焚烧|降火|窑|烈怒|审判|雷|灾|灭', '🔥'),
    (r'圣殿|会幕|祭坛|圣所|圣城|锡安|耶路撒冷|城墙|建殿', '🏛️'),
    (r'祭|羔羊|逾越|赎罪|献上|血|挽回祭', '🐑'),
    (r'王|宝座|登基|国度|冠冕|君王|受膏|大卫|所罗门|作王', '👑'),
    (r'十架|受难|被钉|受死|流血|受苦', '✝️'),
    (r'复活|空墓|升天|得胜|生命|活水|永生', '🌅'),
    (r'圣灵|五旬|浇灌|保惠师|鸽子|灵', '🕊️'),
    (r'爱|婚|新妇|良人|佳偶|慈爱|相爱|怜悯', '❤️'),
    (r'律法|十诫|书卷|圣经|真道|教训|智慧|箴言', '📜'),
    (r'祷告|祈求|赞美|歌|颂|哀哭|哭|诗|感恩|哈利路亚', '🙏'),
    (r'牧|羊|好牧人|群羊', '🌿'),
    (r'光|星|日头|灯台|荣光|荣耀|发光|变像', '✨'),
    (r'战|军|刀|剑|争战|勇士|城|攻|得胜|军装|精兵', '⚔️'),
    (r'约|立约|誓|应许|拣选|血脉|家谱|后裔', '🤝'),
    (r'罪|堕落|偶像|金牛犊|背约|假先知|假师|试探|巴力|恶', '⚠️'),
    (r'医治|瘸|盲|麻风|神迹|五饼二鱼|赶鬼', '💚'),
    (r'船|航海|旅行|宣教|差遣|外邦|使徒|路|往', '⛵'),
    (r'牢|锁链|审问|受审|捆绑|被掳|流亡|囚', '⛓️'),
    (r'树|葡萄|果|种子|撒种|田|禾场|麦|花|百合|橄榄', '🌱'),
    (r'山|西奈|迦密|橄榄|锡安山|石|盘石|房角石', '⛰️'),
    (r'人|弟兄|教会|长老|执事|众圣徒|门徒|子民|百姓', '👥'),
    (r'信|称义|救恩|福音|恩典|盼望|平安|喜乐', '🌟'),
    (r'号|角|警告|异象|梦|天使|四活物', '📯'),
    (r'家|妻|父|母|儿女|妇人|出生|降生|婴孩', '🏠'),
    (r'银|金|财|奉献|捐|十一|贫穷|富足', '💎'),
]
FALLBACK_ICONS = ['📖','🕯️','🧭','🌿','⭐','🕊️','🛡️','🏛️','🌾','💎','🔔','🌤️']

def pick_icon(text, idx):
    for pat, ic in EMOJI_RULES:
        if re.search(pat, text):
            return ic
    return FALLBACK_ICONS[idx % len(FALLBACK_ICONS)]

def make_short(full, ch_num):
    """Condense a Chinese chapter heading into a crisp, COMPLETE 2-5 char short title."""
    s = re.sub(r'[（(][^）)]*[）)]', '', full)
    s = re.sub(r'[「」『』“”‘’《》]', '', s).strip()
    s = re.sub(r'^第[一二三四五六七八九十百\d]+[篇章回首][：:\s]*', '', s).strip()
    parts = [p.strip() for p in re.split(r'[：:·，,；;—–/、。！？!?\s-]+', s) if p.strip()]
    cand = parts[0] if parts else s
    NAMES = {'耶稣','基督','上帝','神','耶和华','保罗','大卫','摩西','彼得','约翰','以色列','亚伯拉罕','约伯','以利亚','以利沙','所罗门','扫罗','撒母耳','约书亚','雅各','以撒','约瑟','挪亚','亚当','但以理','以西结','耶利米','以赛亚'}
    # Split on conjunctions only if left side is a complete topical phrase (not just a bare name)
    s_prot = cand.replace('耶和华', '␁').replace('和好', '␂').replace('和平', '␃').replace('和睦', '␄')
    for conj in ('与', '和', '及', '并', '以及'):
        if len(cand) > 5 and conj in s_prot:
            left, right = s_prot.split(conj, 1)
            left = left.replace('␁','耶和华').replace('␂','和好').replace('␃','和平').replace('␄','和睦').strip()
            right = right.replace('␁','耶和华').replace('␂','和好').replace('␃','和平').replace('␄','和睦').strip()
            if left in NAMES and len(right) >= 2: cand = right; break
            elif 2 <= len(left) <= 5 and left not in NAMES: cand = left; break
            elif len(left) > 5: cand = left; break
    for _skip in ():
        if len(cand) > 5 and conj in cand:
            left, right = cand.split(conj, 1)
            left, right = left.strip(), right.strip()
            if left in NAMES and len(right) >= 2:
                cand = right
                break
            elif 2 <= len(left) <= 5 and left not in NAMES:
                cand = left
                break
            elif len(left) > 5:
                cand = left
                break
    # Strip verbose lead-ins only when still > 5 chars
    for pref in ('耶和华的','上帝的','神的','耶稣基督的','耶稣的','基督的','保罗的','摩西的','大卫的',
                 '上帝命令','神命','神召','耶和华','以色列人','以色列','亚伯拉罕','耶稣在','耶稣',
                 '保罗在','保罗向','保罗','大卫在','摩西在','施洗','关于','论到','论','记','在','向','对','为','从','当','劝勉','斥责','责备','预言','应许','赞美','祈求','祷告求','使'):
        if len(cand) > 5 and cand.startswith(pref):
            rest = cand[len(pref):].strip()
            if len(rest) >= 2:
                cand = rest
    for old, new in (
        ('博学之士','博士'),('基督的家谱','基督家谱'),('的君王','君王'),('的应许','应许'),
        ('的审判','审判'),('的祷告','祷告'),('的赞美','赞美'),('的异象','异象'),('的律法','律法'),
        ('的祝福','祝福'),('的咒诅','咒诅'),('的悔改','悔改'),('的拯救','拯救'),('的胜利','得胜'),
        ('的建造','建造'),('的复兴','复兴'),('的诞生','降生'),('的受难','受难'),('的复活','复活'),
        ('的教导','教导'),('的比喻','比喻'),('的神迹','神迹'),('的智慧','智慧'),('的慈爱','慈爱'),
        ('的信实','信实'),('的公义','公义'),('的圣洁','圣洁'),('的荣耀','荣耀'),('的国度','国度'),
        ('的呼召','蒙召'),('的拣选','拣选'),('的试探','试探'),('的试炼','试炼'),('的安慰','安慰'),
        ('的盼望','盼望'),('的圣殿','圣殿'),('的会幕','会幕'),('的约柜','约柜'),('的百姓','百姓'),
        ('的故事','记事'),('的结局','结局'),('的罪恶','罪恶'),('的灭亡','灭亡'),('的归回','归回'),
        ('的争战','争战'),('的建立','建立'),('的使命','使命'),('的见证','见证'),('的权柄','权柄'),
        ('的奥秘','奥秘'),('的恩典','恩典'),('的怜悯','怜悯'),('的救恩','救恩'),('的道路','道路'),
        ('的宝座','宝座'),('的歌','之歌'),('之诗','之诗'),('的诗','之诗'),('的福气','福气'),
        ('的合一','合一'),('的肉身','肉身'),('的婚礼','婚礼'),('的家谱','家谱'),('的族谱','族谱'),
    ):
        if len(cand) > 5 and old in cand:
            cand = cand.replace(old, new)
    if len(cand) > 5:
        c2 = re.sub(r'[的之于在所乃]', '', cand)
        cand = c2[:5] if len(c2) > 5 else c2
    # Avoid dangling trailing particle
    while len(cand) > 2 and cand[-1] in '的和与是在为向到了之于却而也中里':
        cand = cand[:-1]
    if len(cand) < 2 and len(parts) > 1:
        cand = (cand + parts[1])[:5]
    if len(cand) < 2:
        cand = (re.sub(r'[^\u4e00-\u9fff]', '', s) or '要旨')[:4]
    return cand[:5]

def extract_kw(full, short):
    parts = [p.strip() for p in re.split(r'[：:·，,；;—–/、。！？!?-]+', full) if 2 <= len(p.strip()) <= 8]
    if parts:
        return parts[0][:6]
    return short

def _txt(v):
    if isinstance(v, (list, tuple)): v = ' '.join(str(x) for x in v)
    return re.sub(r'<[^>]+>', '', str(v or '')).strip()
def find_stage(stages, ch):
    for i, st in enumerate(stages):
        if st['c1'] <= ch <= st['c2']:
            return i
    return max(0, len(stages) - 1)

out_books = []
total_ch = 0
for b, code in zip(books.BOOKS, vref.CODES):
    bid = b['id']
    bname = b['name']
    nch = b['ch']
    cat = b['cat']
    stages_raw = BOOK_STAGES.get(code, [('全书结构', b['one'][:28], 1, nch)])
    stages = []
    for idx, (sn, ss, s1, s2) in enumerate(stages_raw):
        stages.append({
            'name': sn,
            'sum': ss,
            'c1': s1,
            'c2': s2,
            'col': STAGE_COLS[idx % len(STAGE_COLS)],
        })

    # Covenant progression stages (Continental Reformed redemptive-historical lens)
    if code == 'ACT':
        cov_stages = [{'name':n,'sum':s,'c1':c1,'c2':c2,'col':col} for n,s,c1,c2,col in acts_mm.CH_COV]
    else:
        cov_stages = []
        xc_txt = _txt(b.get('xc'))
        cov_txt = _txt(b.get('cov'))
        for idx, st in enumerate(stages):
            cov_stages.append({
                'name': st['name'],
                'sum': st['sum'] + (' · 指向基督与恩典之约' if idx == len(stages)-1 else ''),
                'c1': st['c1'],
                'c2': st['c2'],
                'col': st['col'],
            })

    chs = []
    if code in SINGLE_CH_SECTIONS:
        # Single-chapter book: rich verse-range section tiles!
        for lbl, ic, sh, full, ref, kw, st_i in SINGLE_CH_SECTIONS[code]:
            chs.append({
                'n': 1,
                'lbl': lbl,
                'ic': ic,
                'short': sh,
                'full': full,
                'kw': kw,
                'ref': ref,
                'st': st_i,
                'col': stages[st_i]['col'],
            })
        total_ch += 1
    else:
        pent_by = {x[0]: x for x in PENT_MAP.get(code, [])}
        proph_by = {x[0]: x for x in PROPH_MAP.get(code, [])}
        nt_by = {}
        for x in NT_EPI_MAP.get(code, []):
            if isinstance(x, dict) and 'c' in x: nt_by[x['c']] = x
            elif isinstance(x, (list, tuple)) and len(x) >= 2: nt_by[x[0]] = x

        for c in range(1, nch + 1):
            st_i = find_stage(stages, c)
            col = stages[st_i]['col']
            ref = f'{code}.{c}'
            if code == 'ACT' and c in ACTS_LIST:
                ac = ACTS_LIST[c]
                sh = acts_mm.CH_SHORT[c]
                full = ac['t']
                ic = ac['ic']
                kw = ac.get('kw') or sh
                kv = ac.get('kv') or ''
            elif code == 'REV' and c in REV_MAP:
                rc = REV_MAP[c]
                full = rc['t']
                sh = make_short(full, c)
                ic = rc['ic']
                kw = rc.get('kw') or sh
                kv = rc.get('kv') or ''
            elif c in pent_by:
                pt = pent_by[c]
                full = pt[1]
                sh = make_short(full, c)
                ic = pick_icon(full, c)
                kw = extract_kw(full, sh)
                kv = ''
            elif c in proph_by:
                pr = proph_by[c]
                # pr = (ch, summary, kv, nt_conn, short_title)
                full = pr[4] if len(pr) > 4 and pr[4] else pr[1][:24]
                sh = make_short(full, c)
                ic = pick_icon(full + pr[1][:30], c)
                kw = extract_kw(full, sh)
                kv = pr[2] if len(pr) > 2 else ''
            elif c in nt_by:
                nx = nt_by[c]
                full = nx['t'] if isinstance(nx, dict) else str(nx[1])
                sh = make_short(full, c)
                ic = (nx.get('ic') if isinstance(nx, dict) else None) or pick_icon(full, c)
                kw = (nx.get('kw') if isinstance(nx, dict) else None) or extract_kw(full, sh)
                kv = (nx.get('kv') if isinstance(nx, dict) else '') or ''
            elif code in HAND_FULL and c in HAND_FULL[code]:
                full = HAND_FULL[code][c]
                sh = make_short(full, c)
                ic = pick_icon(full, c)
                kw = extract_kw(full, sh)
                kv = ''
            else:
                hs, v1 = rcuv_info(code, c)
                if hs:
                    full = ' · '.join(hs[:2]) if len(hs[0]) <= 6 and len(hs) > 1 else hs[0]
                    sh = make_short(hs[0], c)
                else:
                    # Clean excerpt from first verse
                    v1c = re.sub(r'[（(][^）)]*[）)]', '', v1)
                    v1c = re.split(r'[，。；！？、]', v1c)[0].strip()
                    full = v1c[:18] if len(v1c) >= 4 else stages[st_i]['name']
                    sh = make_short(full, c)
                ic = pick_icon(full, c)
                kw = extract_kw(full, sh)
                kv = ''

            entry = {
                'n': c,
                'lbl': str(c),
                'ic': ic,
                'short': sh,
                'full': full,
                'kw': kw,
                'ref': ref,
                'st': st_i,
                'col': col,
            }
            if kv:
                entry['kv'] = kv
            if code == 'PSA':
                entry['bk'] = 1 if c<=41 else (2 if c<=72 else (3 if c<=89 else (4 if c<=106 else 5)))
            chs.append(entry)
            total_ch += 1

    out_books.append({
        'n': b['n'],
        'id': bid,
        'code': code,
        'name': bname,
        'en': b['en'],
        'cat': cat,
        'test': 'ot' if b['n'] <= 39 else 'nt',
        'act': BOOK_ACT.get(bid, 'redemption'),
        'ch': nch,
        'single': code in SINGLE_CH_SECTIONS,
        'one': _txt(b['one']),
        'xc': _txt(b['xc']),
        'cov': _txt(b['cov']),
        'kv': _txt(b['kv']),
        'stages': stages,
        'cov_stages': cov_stages,
        'chapters': chs,
    })

assert len(out_books) == 66, f'Expected 66 books, got {len(out_books)}'
assert total_ch == 1189, f'Expected 1189 chapters, got {total_ch}'

# Strict quality audit
bad_short = []
for bk in out_books:
    for ch in bk['chapters']:
        if not (2 <= len(ch['short']) <= 5):
            bad_short.append((bk['code'], ch['lbl'], ch['short']))
assert not bad_short, f'Bad short titles: {bad_short[:10]}'

os.makedirs(os.path.join(HERE, 'data'), exist_ok=True)
out_path = os.path.join(HERE, 'data', 'mm66.json')
json.dump({'genres': GENRES, 'books': out_books}, open(out_path, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print(f'SUCCESS: wrote {out_path} ({os.path.getsize(out_path)//1024} KB)')
print(f'Books: {len(out_books)}, Total chapters covered: {total_ch}, Total tiles (incl single-ch sections): {sum(len(b["chapters"]) for b in out_books)}')
# Sample output check
for code_chk in ('GEN', 'PSA', 'OBA', 'MAT', 'ACT', 'REV'):
    bk = [b for b in out_books if b['code'] == code_chk][0]
    print(f'  {code_chk} ({bk["name"]}, {bk["ch"]}ch, {len(bk["chapters"])} tiles):', [(c['lbl'], c['ic'], c['short']) for c in bk['chapters'][:5]])
