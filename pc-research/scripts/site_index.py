"""Resumable scan of archived index pages of alfawzan.af.org.sa. usage: site_index.py [seconds]
Saves pages to raw/fawzan/index, then prints links whose titles mention slavery terms."""
import re, html, os, sys, subprocess, time, hashlib
from concurrent.futures import ThreadPoolExecutor
sys.stdout.reconfigure(encoding='utf-8')
D = r'D:\claude\baghdadi-letter\raw\fawzan'; O = os.path.join(D, 'index'); os.makedirs(O, exist_ok=True)
end = time.time() + int(sys.argv[1] if len(sys.argv) > 1 else 50)
want = []
for l in open(os.path.join(D, 'cdx_site_lists.txt'), encoding='utf-8-sig', errors='replace'):
    p = l.split()
    if len(p) != 2: continue
    path = re.sub(r'^https?://[^/]+', '', p[1])
    if re.match(r'^/(allftwa|ar/ftawa/all|alldroos|ar/fwaid|ar/mohadrat|allmohadrat|allarticle|ahkam)/?(\?(page|tid_)[^ ]*)?$', path): want.append((0, p[0], p[1]))
    elif re.match(r'^/(ar/)?taxonomy/term/\d+(\?page=\d+)?$', path): want.append((1, p[0], p[1]))
want.sort(key=lambda w: w[0])
f = lambda u: os.path.join(O, hashlib.md5(u.encode()).hexdigest() + '.html')
def get(w):
    _, ts, u = w
    if os.path.exists(f(u)) or time.time() > end: return
    r = subprocess.run(['curl.exe','-sS','-L','--fail','--compressed','--max-time','15',f'https://web.archive.org/web/{ts}id_/{u}'], capture_output=True)
    if r.returncode == 0 and b'<html' in r.stdout[:3000].lower(): open(f(u), 'wb').write(r.stdout)
with ThreadPoolExecutor(5) as ex: list(ex.map(get, want))
have = [w for w in want if os.path.exists(f(w[2]))]
print('index pages saved', len(have), 'of', len(want))
pat = re.compile(r'(?<![\u0621-\u064a])(?:و|ب|ل|ف|ك)?(?:ال|لل)?(?:رق|رقيق|أرقاء|ارقاء|استرقاق|عبودية|سبي|سبايا|إماء|اماء|جارية|جواري|عتق|ملك اليمين|مملوك|يزيدية|ايزيدية)(?![\u0621-\u064a])')
links, hits = {}, {}
for _, ts, u in have:
    t = open(f(u), 'rb').read().decode('utf-8', 'replace')
    for h, a in re.findall(r'(?is)<a[^>]+href="([^"]*node/\d+)"[^>]*>(.*?)</a>', t):
        title = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', a))).strip()
        n = re.search(r'node/(\d+)', h)[1]
        if len(title) > 3: links[n] = title
        if pat.search(re.sub(r'[\u064b-\u0652]', '', title)): hits[n, title] = (ts, u)
print('distinct pages seen in indexes', len(links))
for (n, t), w in sorted(hits.items(), key=lambda x: int(x[0][0])): print(n, t, '|', w[0], w[1])
