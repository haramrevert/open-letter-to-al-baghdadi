"""For links that still failed, save the nearest Wayback copy. Resumable; stops if refused. usage: archive_fallback.py [seconds]"""
import csv, os, re, sys, subprocess, time, hashlib
from urllib.parse import urlsplit, unquote, quote
sys.stdout.reconfigure(encoding='utf-8')
S = 'D:/claude/baghdadi-letter/sources/'; IDX = S + 'index.csv'; end = time.time() + int(sys.argv[1] if len(sys.argv) > 1 else 60)
rows = list(csv.DictReader(open(IDX, encoding='utf-8-sig', newline='')))
safe = lambda s: re.sub(r'_+', '_', re.sub(r'[^\w.\-]', '_', s)).strip('._') or 'x'
def flush():
    with open(IDX + '.tmp', 'w', encoding='utf-8-sig', newline='') as f:
        w = csv.DictWriter(f, ['report', 'url', 'local_path', 'status', 'bytes', 'retrieved_at']); w.writeheader(); w.writerows(rows)
    os.replace(IDX + '.tmp', IDX)
    with open(S + 'failures.txt', 'w', encoding='utf-8-sig') as f:
        for r in rows:
            if not r['status'].startswith('saved'): f.write(f"{r['report']}\t{r['status']}\t{r['url']}\n")
refused = 0
for r in rows:
    if r['status'].startswith('saved') or 'no archived copy' in r['status'] or 'web.archive.org' in r['url'] or 'linkedin.com' in r['url']: continue
    if time.time() > end: break
    u = quote(r['url'].split('#')[0], safe="%/:?=&;,+@!$'()*~[]"); sp = urlsplit(r['url'])
    d = S + safe(r['report']) + '/' + safe(sp.hostname); os.makedirs(d, exist_ok=True); tmp = d + '/_part'
    p = subprocess.run(['curl.exe', '-sS', '-L', '--fail', '--compressed', '--globoff', '--max-time', '40', '--max-filesize', '200000000', '-o', tmp, '-w', '%{http_code}|%{content_type}|%{url_effective}', 'https://web.archive.org/web/2026id_/' + u], capture_output=True)
    code, ct, eff = (p.stdout.decode('utf-8', 'replace').split('|', 2) + ['', ''])[:3]
    b = os.path.getsize(tmp) if os.path.exists(tmp) else 0; h = open(tmp, 'rb').read(60000).lower() if b else b''
    ts = re.search(r'/web/(\d{14})', eff)
    if p.returncode == 7: refused += 1
    if refused >= 2: print('refused, stopping'); break
    if p.returncode == 0 and b > 300 and ts and not (b < 60000 and re.search(rb'just a moment|cf-chl|captcha-delivery|access denied|403 forbidden', h)):
        ext = '.pdf' if h[:5] == b'%pdf-' else '.html'
        f = f"{d}/{safe(unquote(sp.path + ('_' + sp.query if sp.query else '')))[-80:].removesuffix('.html').removesuffix('.pdf')}_archived{ts[1]}{ext}"
        os.replace(tmp, f); r.update(local_path=os.path.relpath(f, S).replace('\\', '/'), status=f'saved (archived copy {ts[1]})', bytes=b, retrieved_at=time.strftime('%Y-%m-%d %H:%M:%S'))
    elif code == '404': r['status'] += ' | no archived copy'
    if os.path.exists(tmp): os.remove(tmp)
    flush(); time.sleep(4)
flush()
left = [r for r in rows if not r['status'].startswith('saved')]; print('archived copies', sum('archived copy 2' in r['status'] or 'archived copy 1' in r['status'] for r in rows), 'still failed', len(left))
