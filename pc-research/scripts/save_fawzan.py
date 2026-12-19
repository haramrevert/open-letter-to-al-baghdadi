"""Save al-Fawzan sources cited in fawzan.txt to sources/fawzan, one request at a time. Resumable. usage: save_fawzan.py [seconds]"""
import json, re, os, sys, subprocess, time, html
from urllib.parse import quote
sys.stdout.reconfigure(encoding='utf-8')
B = 'D:/claude/baghdadi-letter/'; O = B + 'sources/fawzan/'; end = time.time() + int(sys.argv[1] if len(sys.argv) > 1 else 90)
for s in ('audio', 'transcript', 'his-site', 'secondhand', 'youtube-pages'): os.makedirs(O + s, exist_ok=True)
m = json.load(open(B + 'raw/fawzan/meta_ftawa-alfwzan-alomda.json', encoding='utf-8'))
IA = 'https://archive.org/download/ftawa-alfwzan-alomda/'
jobs = []
for n in (2201, 2194, 2195, 2889):
    f = next(f for f in m['files'] if f['name'].startswith(f'[{n} ') and f['name'].endswith('.mp3'))
    jobs.append((f'audio/umdat-al-fiqh_q{n}.mp3', IA + quote(f['name']), int(f['size'])))
for f in m['files']:
    if re.search(r'\.docx?$', f['name'], re.I) and f.get('source') == 'original':
        jobs.append(('transcript/umdat-al-fiqh_' + re.sub(r'[<>:"/\\|?*]', '_', f['name'])[-90:], IA + quote(f['name']), int(f['size'])))
t = open(B + 'fawzan.txt', encoding='utf-8-sig').read()
for u in dict.fromkeys(re.findall(r'https://web\.archive\.org/web/\d{14}/\S+', t)):
    ts, r = re.match(r'https://web\.archive\.org/web/(\d{14})/(.+)', u).groups()
    r2 = r if r.isascii() else quote(r, safe=':/?=&%')
    n = re.search(r'alfawzan\.af\.org\.sa/ar/node/(\d+)', r); y = re.search(r'watch\?v=([\w-]+)', r)
    name = f'his-site/node{n[1]}_{ts}.html' if n else f'youtube-pages/{y[1]}_{ts}.html' if y else 'his-site/homepage-suspended_' + ts + '.html' if 'alfawzan.af' in r else 'secondhand/' + re.sub(r'\W+', '-', r.split('//')[1].split('/')[0]).replace('-80', '') + f'_{ts}.html'
    jobs.append((name, f'https://web.archive.org/web/{ts}id_/{r2}', 0))
for nm, u in (('arabi21', 'https://arabi21.com/storyamp/1749486/'), ('theislamicinformation', 'https://theislamicinformation.com/news/saudi-grand-mufti-al-fawzan-deletes-all-online-fatwas-accounts-and-content-from-the-internet/'), ('albawabhnews', 'https://www.albawabhnews.com/4778014'), ('muwatin', 'https://muwatin.net/88311/salfism-slavery-discourse-ethics-islamic-thought/')):
    jobs.append((f'secondhand/{nm}_live.html', u, 0))
LOG = O + 'log.json'; log = json.load(open(LOG, encoding='utf-8')) if os.path.exists(LOG) else {}
for name, u, size in jobs:
    p = O + name
    if log.get(name, {}).get('status') == 'saved' and os.path.exists(p): continue
    if time.time() > end: log.setdefault(name, {'url': u, 'status': 'pending'}); continue
    r = subprocess.run(['curl.exe', '-sS', '-L', '--fail', '--compressed', '--max-time', '60', '--max-filesize', '200000000', '-o', p + '.part', '-w', '%{http_code}', u], capture_output=True)
    n = os.path.getsize(p + '.part') if os.path.exists(p + '.part') else 0
    ok = r.returncode == 0 and n > 500 and (not size or n == size)
    if ok: os.replace(p + '.part', p)
    log[name] = {'url': u, 'status': 'saved' if ok else 'failed: ' + r.stdout.decode() + ' ' + r.stderr.decode('utf-8', 'replace').strip()[:120], 'bytes': n, 'at': time.strftime('%Y-%m-%d %H:%M:%S')}
    time.sleep(3 if 'web.archive' in u else 1.5)
json.dump(log, open(LOG, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
with open(O + 'index.txt', 'w', encoding='utf-8-sig') as fo:
    for k, v in log.items(): fo.write(f"{k}\n  {v['url']}\n  {v['status']} | {v.get('bytes', 0)} bytes | retrieved {v.get('at', '-')} (local time)\n")
for k, v in log.items(): print(k, v['status'], v.get('bytes'))
