"""v13: build per-book RCUV JSON for exactly the verses the site references (cap 20 verses per ref)."""
import json,os,re
import vref
RAW='/workspace/wb/src/rcuv/raw/'
T2S=str.maketrans({'裏':'里','羣':'群','徵':'征','鈎':'钩','摺':'折'})
def clean(t):
    hs=re.findall(r'<h2>(.*?)</h2>',t,flags=re.S)
    t=re.sub(r'<h2>.*?</h2>','',t,flags=re.S)
    t=re.sub(r'\(\[\d+\.\d+\][^()]*(?:\([^()]*\)[^()]*)*\)','',t)
    t=re.sub(r'<br\s*/?>','\n',t); t=re.sub(r'<[^>]+>','',t)
    t=re.sub(r'[ \t\u3000]+','',t); t=re.sub(r'\n+','\n',t).strip()
    return t.translate(T2S),[re.sub(r'<[^>]+>','',h).strip().translate(T2S) for h in hs]
def run(site):
    need={};heads=set();miss=[];tot=0
    for code,c1,v1,c2,v2 in vref.REFS:
        if v1==0:
            for c in range(c1,c2+1): heads.add((code,c))
            continue
        n=0
        for c in range(c1,c2+1):
            a=v1 if c==c1 else 1; b=v2 if c==c2 else vref.VC[code][c]
            for v in range(a,b+1):
                if n<20: need.setdefault(code,set()).add((c,v)); n+=1
    out={}
    chs={(b,c) for b,s in need.items() for c,_ in s}|heads
    raw={}
    for b,c in chs:
        f=f'{RAW}{b}.{c}.json'
        if os.path.exists(f):
            d={}
            for r in json.load(open(f))['record']: d[int(r['sec'])]=clean(r['bible_text'])
            raw[(b,c)]=d
    for b in vref.CODES:
        o={'v':{},'h':{},'m':{}}
        for c,v in sorted(need.get(b,())):
            tot+=1; d=raw.get((b,c))
            if d and v in d and d[v][0]: o['v'].setdefault(str(c),{})[str(v)]=d[v][0]
            else: miss.append(f'{b}.{c}.{v}')
        for bb,c in sorted(heads):
            if bb==b and (b,c) in raw: o['h'][str(c)]=[[v,h] for v,(t,hs) in sorted(raw[(b,c)].items()) for h in hs]
        for (bb,c) in raw:
            if bb==b: o['m'][str(c)]=max(raw[(bb,c)])
        if o['v'] or o['h']: out[b]=o
    D=os.path.join(site,'assets','data','rcuv'); os.makedirs(D,exist_ok=True)
    for f in os.listdir(D): os.remove(os.path.join(D,f))
    sz=0
    for b,o in out.items():
        s=json.dumps(o,ensure_ascii=False,separators=(',',':')); open(os.path.join(D,b+'.json'),'w',encoding='utf-8').write(s); sz+=len(s.encode())
    emb=tot-len(miss)
    print(f'RCUV verses: needed {tot}, embedded {emb}, missing {len(miss)}, coverage {100*emb/max(tot,1):.2f}%, chapters w/ headings {sum(len(o["h"]) for o in out.values())}, books {len(out)}, {sz//1024} KB')
    json.dump({'refs':vref.STATS['refs'],'unique_refs':len(vref.REFS),'needed':tot,'embedded':emb,'missing':miss[:200]},open(os.path.join(HERE,'data','vstats.json'),'w'),ensure_ascii=False)
    return emb,tot
HERE=os.path.dirname(os.path.abspath(__file__))
