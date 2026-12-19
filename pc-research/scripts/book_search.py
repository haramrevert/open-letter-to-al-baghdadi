import re, os, sys, subprocess, urllib.parse, json
from concurrent.futures import ThreadPoolExecutor
sys.stdout.reconfigure(encoding='utf-8')
D = r'D:\claude\baghdadi-letter\raw\fawzan'; I = 'shar7-fat7-almageed-alfawzan'
names = [f'شرح_فتح_المجيد_بشرح_كتاب_التوحيد_للفوزان_{n}_djvu.txt' for n in (1, 2, 3, 4)]
def get(a):
    n, f = a; p = os.path.join(D, f'sharh_vol{n}.txt')
    if not os.path.exists(p):
        r = subprocess.run(['curl.exe', '-sS', '-L', '--fail', '--max-time', '45', '-o', p, f'https://archive.org/download/{I}/' + urllib.parse.quote(f)], capture_output=True)
        if r.returncode: return n, None, r.stderr.decode('utf-8', 'replace')
    return n, open(p, encoding='utf-8', errors='replace').read(), ''
def strip(s): return re.sub(r'[\u064b-\u0652\u0640\u200e\u200f]', '', s)
S = r'(?:الرق|للرق|بالرق|الرقيق|الاسترقاق|العبودية جزء|ملك اليمين)'
with ThreadPoolExecutor(2) as ex:
    for n, t, e in ex.map(get, enumerate(names, 1)):
        if t is None: print('VOL', n, 'FAILED', e); continue
        t = re.sub(r'\s+', ' ', strip(t)); print('== VOL', n, len(t), 'words found:', len(re.findall(S + r'(?![\u0621-\u064a])', t)))
        last = -9999
        for m in re.finditer(S + r'(?![\u0621-\u064a])', t):
            w = t[max(0, m.start()-350):m.start()+500]
            if re.search(r'جهاد|الكفر|ملحد|جاهل|الإسلام', w) and m.start() - last > 500:
                print(f'[{m.start()*100//len(t)}%]', w, '\n--'); last = m.start()
