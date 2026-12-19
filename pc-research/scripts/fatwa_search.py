import re, os, sys, json, subprocess, urllib.parse
from concurrent.futures import ThreadPoolExecutor
sys.stdout.reconfigure(encoding='utf-8')
D = r'D:\claude\baghdadi-letter\raw\fawzan'
def curl(u, o, t=45):
    if os.path.exists(o) and os.path.getsize(o): return ''
    r = subprocess.run(['curl.exe', '-sS', '-L', '--fail', '--compressed', '--max-time', str(t), '-o', o, u], capture_output=True)
    return r.stderr.decode('utf-8', 'replace') if r.returncode else ''
def item(i):
    m = os.path.join(D, f'meta_{i}.json'); e = curl(f'https://archive.org/metadata/{i}', m, 25)
    if e: return i, [], e
    fs = [f['name'] for f in json.load(open(m, encoding='utf-8')).get('files', [])]
    txt = [f for f in fs if f.endswith('_djvu.txt')][:4]; res = []
    for n, f in enumerate(txt):
        o = os.path.join(D, f'{i}_{n}.txt'); e = curl(f'https://archive.org/download/{i}/' + urllib.parse.quote(f), o)
        res.append((f, e, open(o, encoding='utf-8', errors='replace').read() if not e else ''))
    return i, res, '' if txt else 'no text layer; files: ' + ', '.join(fs[:8])
K = r'(?<![\u0621-\u064a])(?:و|ف|ب|ل)?(?:الرق|للرق|الرقيق|الأرقاء|الاسترقاق|السبي|السبايا|ملك اليمين|اليزيدية|اليزيديين|الإيزيدية|جهاد الطلب)(?![\u0621-\u064a])'
with ThreadPoolExecutor(3) as ex:
    for i, res, e in ex.map(item, sys.argv[1:]):
        print('=====', i, e)
        for f, e, t in res:
            t = re.sub(r'\s+', ' ', re.sub('[\u064b-\u0652\u0640\u200e\u200f]', '', t)); print('--', f, len(t), e); last = -999; n = 0
            for m in re.finditer(K, t):
                if m.start() - last < 450: continue
                last = m.start(); n += 1
                if n <= 14: print(f'  [{m[0]}]', t[max(0, last-200):last+400])
