"""Save every link in sources/manifest.tsv (report<TAB>url) under sources/<report>/<domain>/. Resumable, one request at a time.
usage: save_sources.py [seconds] [retry]   Writes sources/index.csv and sources/failures.txt"""
import csv, os, re, sys, subprocess, time, hashlib
from urllib.parse import urlsplit, unquote, quote
sys.stdout.reconfigure(encoding='utf-8')
S = 'D:/claude/baghdadi-letter/sources/'; end = time.time() + int(sys.argv[1] if len(sys.argv) > 1 else 60); retry = 'retry' in sys.argv
EXT = {'application/pdf': '.pdf', 'audio/mpeg': '.mp3', 'text/plain': '.txt', 'application/json': '.json', 'image/jpeg': '.jpg', 'image/png': '.png', 'application/msword': '.doc', 'application/vnd.openxmlformats-officedocument.wordprocessingml.document': '.docx', 'application/zip': '.zip', 'application/epub+zip': '.epub'}
rows = []
for l in open(S + 'manifest.tsv', encoding='utf-8-sig'):
    p = l.rstrip('\r\n').split('\t')
    if len(p) >= 2 and re.match(r'https?://', p[1]): rows.append((p[0].strip(), p[1].strip()))
rows = list(dict.fromkeys(rows)); IDX = S + 'index.csv'; done = {}
if os.path.exists(IDX):
    for r in csv.DictReader(open(IDX, encoding='utf-8-sig', newline='')): done[r['report'], r['url']] = r
safe = lambda s: re.sub(r'_+', '_', re.sub(r'[^\w.\-]', '_', s)).strip('._') or 'x'
def flush():
    with open(IDX + '.tmp', 'w', encoding='utf-8-sig', newline='') as f:
        w = csv.DictWriter(f, ['report', 'url', 'local_path', 'status', 'bytes', 'retrieved_at']); w.writeheader(); w.writerows(done.values())
    os.replace(IDX + '.tmp', IDX)
    with open(S + 'failures.txt', 'w', encoding='utf-8-sig') as f:
        for r in done.values():
            if r['status'] != 'saved': f.write(f"{r['report']}\t{r['status']}\t{r['url']}\n")
n = 0
for rep, u in rows:
    k = (rep, u); old = done.get(k)
    if old and (old['status'] == 'saved' or not retry): continue
    if time.time() > end: break
    sp = urlsplit(u); host = sp.hostname or 'unknown'; path = unquote(sp.path + ('_' + sp.query if sp.query else ''))
    base = safe(path)[-80:]; stem, ext = os.path.splitext(base)
    if not re.fullmatch(r'\.(pdf|mp3|mp4|m4a|docx?|txt|epub|zip|jpe?g|png)', ext, re.I): stem, ext = base, ''
    d = S + safe(rep) + '/' + safe(host); os.makedirs(d, exist_ok=True); tmp = d + '/_part'
    get = quote(u.split('#')[0], safe="%/:?=&;,+@!$'()*~[]")
    m = re.match(r'(https?://web\.archive\.org/web/\d{4,14})/(.*)', get)
    if m: get = m[1] + 'id_/' + m[2]
    r = subprocess.run(['curl.exe', '-sS', '-L', '--fail', '--compressed', '--globoff', '-A', 'Mozilla/5.0', '--max-time', '45', '--max-filesize', '200000000', '-o', tmp, '-w', '%{http_code}|%{content_type}', get], capture_output=True)
    code, _, ct = r.stdout.decode('utf-8', 'replace').partition('|'); ct = ct.split(';')[0].strip().lower()
    b = os.path.getsize(tmp) if os.path.exists(tmp) else 0; lp = ''
    if r.returncode == 63: st = 'skipped: over 200 MB'
    elif r.returncode: st = f'failed: HTTP {code}' if code not in ('000', '200') else 'failed: ' + re.sub(r'\s+', ' ', r.stderr.decode('utf-8', 'replace'))[:110]
    elif b < 300: st = f'failed: only {b} bytes'
    else:
        st = 'saved'
        if not ext or ct == 'text/html':
            h = open(tmp, 'rb').read(60000).lower()
            if ct == 'text/html' and re.search(rb'just a moment|cf-chl|captcha-delivery|access denied|temporarily offline', h) and b < 60000: st = 'failed: block page'
            ext = EXT.get(ct, '.html' if ct in ('text/html', 'application/xhtml+xml', '') else ext or '.bin')
        if st == 'saved':
            f = f'{d}/{stem}{ext}'
            if os.path.exists(f): f = f'{d}/{stem}_{hashlib.md5(u.encode()).hexdigest()[:6]}{ext}'
            os.replace(tmp, f); lp = os.path.relpath(f, S).replace('\\', '/')
    if os.path.exists(tmp): os.remove(tmp)
    done[k] = dict(report=rep, url=u, local_path=lp, status=st, bytes=b if lp else 0, retrieved_at=time.strftime('%Y-%m-%d %H:%M:%S')); n += 1
    if n % 10 == 0: flush()
    time.sleep(4 if 'archive.org' in host else 1.5)
flush(); c = {}
for k in rows:
    s = done[k]['status'].split(':')[0] if k in done else 'pending'; c.setdefault(k[0], {}).setdefault(s, 0); c[k[0]][s] += 1
print(c)
