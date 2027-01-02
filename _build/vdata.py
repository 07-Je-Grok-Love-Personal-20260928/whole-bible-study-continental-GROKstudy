"""v17: build per-book RCUV (2010) and CUV JSON for ALL referenced chapters (including whole-chapter & multi-chapter refs)."""
import json,os,re
import vref
RAW='/workspace/wb/src/rcuv/raw/'
RAW2='/workspace/rcuv_raw/'
CUV_TXT='/workspace/wb/cuv/cmn-cu89s_vpl.txt'
_CUV={'SOL':'SNG','EZE':'EZK','JOE':'JOL','NAH':'NAM','MAR':'MRK','JOH':'JHN','PHI':'PHP','JAM':'JAS','1JO':'1JN','2JO':'2JN','3JO':'3JN'}
T2S=str.maketrans({'裏':'里','羣':'群','徵':'征','鈎':'钩','摺':'折'})

def notes(t,depth=0):
    """remove translator notes '([v.v] ...)' (may nest '(v56(v*' markers or run into the next verse); returns (text, open_depth)"""
    o=[];i=0;n=len(t)
    while i<n:
        if depth==0:
            m=re.match(r'[(（]\s*\[\s*\d',t[i:])
            if m: depth=1;i+=1;continue
            o.append(t[i]);i+=1
        else:
            c=t[i]
            if c in '(（': depth+=1
            elif c in ')）': depth-=1
            i+=1
    return ''.join(o),depth

def clean(t,depth=0):
    hs=re.findall(r'<h2>(.*?)</h2>',t,flags=re.S)
    t=re.sub(r'<h2>.*?</h2>','',t,flags=re.S)
    t=re.sub(r'<[^>]+>',lambda m:m.group(0) if m.group(0).startswith('<br') else '',t)
    t=re.sub(r'\(v\s*\d+\s*\(v\s*\*','',t)
    t,depth=notes(t,depth)
    t=re.sub(r'[(（]#[^)）]*[)）]','',t)
    t=re.sub(r'<br\s*/?>','\n',t); t=re.sub(r'<[^>]+>','',t)
    t=re.sub(r'[ \t\u3000]+','',t); t=re.sub(r'\n+','\n',t).strip()
    return t.translate(T2S),[re.sub(r'<[^>]+>','',h).strip().translate(T2S) for h in hs],depth

def _load_cuv():
    cuv={}
    for l in open(CUV_TXT,encoding='utf-8'):
        m=re.match(r'(\w+) (\d+):(\d+)\s+(.*)',l.strip())
        if m:
            c=_CUV.get(m.group(1),m.group(1))
            ch=int(m.group(2)); v=int(m.group(3))
            tx=re.sub(r'[ \t\u3000]+','',m.group(4)).strip()
            cuv.setdefault((c,ch),{})[v]=tx
    return cuv

def run(site):
    # Collect ALL needed (book, ch) chapters (for both verse-level and whole/multi-chapter refs)
    chs=set()
    need_v={}
    for code,chmap in vref.VC.items():
        for c in chmap: chs.add((code,c))
    for code,c1,v1,c2,v2 in vref.REFS:
        for c in range(c1,c2+1):
            chs.add((code,c))
        if v1>0:
            for c in range(c1,c2+1):
                a=v1 if c==c1 else 1; b=v2 if c==c2 else vref.VC[code][c]
                for v in range(a,b+1):
                    need_v.setdefault(code,set()).add((c,v))

    # 1. Load RCUV raw chapters
    raw={}; miss_ch=[]
    for b,c in sorted(chs):
        f=f'{RAW}{b}.{c}.json'
        if not os.path.exists(f): f=f'{RAW2}{b}.{c}.json'
        if os.path.exists(f):
            d={}; dp=0
            for r in json.load(open(f))['record']:
                tx,hs,dp=clean(r['bible_text'],dp); d[int(r['sec'])]=(tx,hs)
            raw[(b,c)]=d
        else:
            miss_ch.append(f'{b}.{c}')

    # Build RCUV per-book JSON (full chapters for every referenced chapter!)
    out_rcuv={}; miss_v=[]; tot_v=0
    for b in vref.CODES:
        o={'v':{},'h':{},'m':{}}
        bchs=sorted(c for bb,c in chs if bb==b)
        for c in bchs:
            d=raw.get((b,c))
            if not d: continue
            cv={}
            for v,(tx,hs) in sorted(d.items()):
                if tx=='a':
                    k=v-1
                    while k>0 and d.get(k,('',))[0]=='a': k-=1
                    if k>0 and d.get(k,('',))[0]:
                        cv[str(v)]='@'+str(k)
                        cv.setdefault(str(k),d[k][0])
                elif tx:
                    cv[str(v)]=tx
            if cv: o['v'][str(c)]=cv
            hs_list=[[v,h] for v,(t,hs) in sorted(d.items()) for h in hs]
            if hs_list: o['h'][str(c)]=hs_list
            o['m'][str(c)]=max(d)
        for c,v in sorted(need_v.get(b,())):
            tot_v+=1
            if str(c) not in o['v'] or str(v) not in o['v'][str(c)]:
                miss_v.append(f'{b}.{c}.{v}')
        if o['v'] or o['h']: out_rcuv[b]=o

    D=os.path.join(site,'assets','data','rcuv'); os.makedirs(D,exist_ok=True)
    for f in os.listdir(D): os.remove(os.path.join(D,f))
    sz_r=0
    for b,o in out_rcuv.items():
        s=json.dumps(o,ensure_ascii=False,separators=(',',':'))
        open(os.path.join(D,b+'.json'),'w',encoding='utf-8').write(s); sz_r+=len(s.encode())

    # 2. Build CUV per-book JSON from local cmn-cu89s_vpl.txt for ALL referenced chapters
    cuv_all=_load_cuv()
    out_cuv={}
    for b in vref.CODES:
        o={'v':{},'m':{}}
        for c in sorted(c for bb,c in chs if bb==b):
            d=cuv_all.get((b,c))
            if not d: continue
            o['v'][str(c)]={str(v):tx for v,tx in sorted(d.items())}
            o['m'][str(c)]=max(d)
        if o['v']: out_cuv[b]=o

    DC=os.path.join(site,'assets','data','cuv'); os.makedirs(DC,exist_ok=True)
    for f in os.listdir(DC): os.remove(os.path.join(DC,f))
    sz_c=0
    for b,o in out_cuv.items():
        s=json.dumps(o,ensure_ascii=False,separators=(',',':'))
        open(os.path.join(DC,b+'.json'),'w',encoding='utf-8').write(s); sz_c+=len(s.encode())

    emb=tot_v-len(miss_v)
    print(f'RCUV: chapters {len(raw)}/{len(chs)} (missing ch {len(miss_ch)}), verses {emb}/{tot_v} ({100*emb/max(tot_v,1):.2f}%), books {len(out_rcuv)}, {sz_r//1024} KB')
    print(f'CUV : chapters {sum(len(o["v"]) for o in out_cuv.values())}/{len(chs)}, books {len(out_cuv)}, {sz_c//1024} KB')
    if miss_ch: print('MISSING_RCUV_CHS:', ','.join(miss_ch[:40]), ('...' if len(miss_ch)>40 else ''))
    json.dump({'refs':vref.STATS['refs'],'unique_refs':len(vref.REFS),'chapters':len(chs),'rcuv_chapters':len(raw),'missing_rcuv_chapters':miss_ch,'needed':tot_v,'embedded':emb,'missing':miss_v[:200]},open(os.path.join(HERE,'data','vstats.json'),'w'),ensure_ascii=False)
    return emb,tot_v

HERE=os.path.dirname(os.path.abspath(__file__))
