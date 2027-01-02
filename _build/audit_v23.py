import glob, re, os

os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
files = sorted(glob.glob("*.html"))
print(f"Total HTML files: {len(files)}")

esc_hits = []
split_hits = []
srcline_hits = []
md_hits = []
raw_tag_re = re.compile(r'&lt;/?(a|span|div|strong|em|br|p|li|ul|ol|h[1-6]|table|tr|td|code|b|i)[\s&>/]', re.I)
split_num_re = re.compile(r'(?:<span class="ln">\d</span>\s*<span class="ln"><span class="num">\d\)|\b\d\s*<span[^>]*class="num"[^>]*>\d\))')
srcline_re = re.compile(r'<p class="srcline[^"]*">(.*?)</p>', re.S)
md_re = re.compile(r'\*\*[^\s*<][^\n*]{1,40}\*\*|\]\(https?://')

for f in files:
    s = open(f, encoding="utf-8").read()
    # Strip script/style and quoted attributes for text-node checks
    clean = re.sub(r'<script[^>]*>.*?</script>', '', s, flags=re.S)
    clean = re.sub(r'<style[^>]*>.*?</style>', '', clean, flags=re.S)
    clean_noattr = re.sub(r'\s+[a-zA-Z0-9_:-]+="[^"]*"', '', clean)
    for m in raw_tag_re.finditer(clean_noattr):
        esc_hits.append((f, clean_noattr[max(0, m.start()-30):m.end()+50]))
    for m in split_num_re.finditer(clean):
        split_hits.append((f, m.group(0)[:120]))
    for m in srcline_re.finditer(clean):
        txt = re.sub(r'<[^>]+>', '', m.group(1)).strip()
        if txt:
            srcline_hits.append((f, txt[:140]))
    for m in md_re.finditer(clean_noattr):
        md_hits.append((f, clean_noattr[max(0, m.start()-20):m.end()+30]))

print(f"\n[1] Text-node escaped HTML: {len(esc_hits)}")
for f, ctx in esc_hits[:30]:
    print(f"  {f}: {ctx}")

print(f"\n[2] Split multi-digit creed numbers: {len(split_hits)}")
for f, ctx in split_hits[:15]:
    print(f"  {f}: {ctx}")

print(f"\n[3] Mid-page .srcline paragraphs: {len(srcline_hits)}")
for f, ctx in srcline_hits[:30]:
    print(f"  {f}: {ctx}")

print(f"\n[4] Raw markdown leaks: {len(md_hits)}")
for f, ctx in md_hits[:20]:
    print(f"  {f}: {ctx}")
