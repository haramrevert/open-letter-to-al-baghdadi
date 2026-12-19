"""usage: fetch_wb.py outdir key=timestamp|url ...   Saves raw + prints cleaned text (limit via LIMIT=n)."""
import re, html, os, sys, subprocess, time
from concurrent.futures import ThreadPoolExecutor
sys.stdout.reconfigure(encoding='utf-8')
out = sys.argv[1]; LIMIT = 5000; items = []
for a in sys.argv[2:]:
    if a.startswith('LIMIT='): LIMIT = int(a[6:]); continue
    k, v = a.split('=', 1); ts, u = v.split('|', 1)
    items.append((k, f'https://web.archive.org/web/{ts}id_/{u}' if ts else u))
def get(kv):
    k, u = kv; err = ''
    for n in range(3):
        try:
            r = subprocess.run(['curl.exe','-sS','-L','--fail','--compressed','-A','Mozilla/5.0','--max-time','25','-w','\nURL=%{url_effective}',u], capture_output=True)
            if r.returncode: raise IOError(r.stderr.decode('utf-8','replace').strip())
            b, final = r.stdout.rsplit(b'\nURL=', 1)
            m = re.search(rb'charset=["\']?([\w-]+)', b[:3000]); t = b.decode(m[1].decode() if m else 'utf-8', 'replace')
            open(os.path.join(out, k + '.html'), 'w', encoding='utf-8').write(t)
            return k, final.decode(), t
        except Exception as e: err = repr(e); time.sleep(2)
    return k, u + ' FAILED ' + err, ''
def clean(t):
    t = re.sub(r'(?is)<(script|style|noscript).*?</\1>', '', t)
    i = t.find('<h1'); t = t[i:] if i > 0 else t
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', t)))
if __name__ == '__main__':
    with ThreadPoolExecutor(3) as ex:
        for k, u, t in ex.map(get, items): print('=====', k, u, len(t)); print(clean(t)[:LIMIT])
