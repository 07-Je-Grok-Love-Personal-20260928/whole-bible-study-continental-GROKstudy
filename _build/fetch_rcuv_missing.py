import json, os, urllib.request, urllib.parse
from concurrent.futures import ThreadPoolExecutor

RAW = '/workspace/wb/src/rcuv/raw/'
vs = json.load(open('/workspace/wb/site/_build/data/vstats.json'))
miss = vs.get('missing_rcuv_chapters', [])
print('Missing RCUV chapters to fetch:', len(miss))

# FHL Chinese short names (traditional/simplified accepted; FHL standard chineses)
FHL_B = {
    'GEN':'創','EXO':'出','LEV':'利','NUM':'民','DEU':'申','JOS':'書','JDG':'士','RUT':'得',
    '1SA':'撒上','2SA':'撒下','1KI':'王上','2KI':'王下','1CH':'代上','2CH':'代下','EZR':'拉','NEH':'尼','EST':'斯',
    'JOB':'伯','PSA':'詩','PRO':'箴','ECC':'傳','SNG':'歌','ISA':'賽','JER':'耶','LAM':'哀','EZK':'結','DAN':'但',
    'HOS':'何','JOL':'珥','AMO':'摩','OBA':'俄','JON':'拿','MIC':'彌','NAM':'鴻','HAB':'哈','ZEP':'番','HAG':'該','ZEC':'亞','MAL':'瑪',
    'MAT':'太','MRK':'可','LUK':'路','JHN':'約','ACT':'徒','ROM':'羅','1CO':'林前','2CO':'林後','GAL':'加','EPH':'弗','PHP':'腓','COL':'西',
    '1TH':'帖前','2TH':'帖後','1TI':'提前','2TI':'提後','TIT':'多','PHM':'門','HEB':'來','JAS':'雅','1PE':'彼前','2PE':'彼後',
    '1JN':'約一','2JN':'約二','3JN':'約三','JUD':'猶','REV':'啟'
}

def fetch_one(item):
    b, c = item.split('.')
    out = os.path.join(RAW, f'{b}.{c}.json')
    if os.path.exists(out):
        return (item, 'exists')
    import sys; sys.path.insert(0, '/workspace/wb/site/_build'); import vref
    ch_name = urllib.parse.quote(vref.SHORT[b])
    url = f'https://bible.fhl.net/json/qb.php?chineses={ch_name}&chap={c}&version=rcuv&gb=1'
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req, timeout=20) as resp:
            data = resp.read().decode('utf-8')
        j = json.loads(data)
        if not j.get('record'):
            return (item, f'empty:{len(data)}')
        with open(out, 'w', encoding='utf-8') as f:
            f.write(data)
        return (item, f'ok:{len(j["record"])}')
    except Exception as e:
        return (item, f'err:{e}')

with ThreadPoolExecutor(max_workers=8) as ex:
    res = list(ex.map(fetch_one, miss))

ok = [x for x in res if x[1].startswith('ok:') or x[1] == 'exists']
bad = [x for x in res if x not in ok]
print(f'Done: {len(ok)}/{len(miss)} ok, {len(bad)} failed')
if bad:
    print('Failed:', bad[:15])
