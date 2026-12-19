"""One-at-a-time Wayback checks; stops at the first refused connection. usage: gentle.py reports|nodes|terms [seconds]"""
import subprocess, sys, time, json, re, os, hashlib, html
from urllib.parse import quote
sys.stdout.reconfigure(encoding='utf-8')
D = 'D:/claude/baghdadi-letter/raw/fawzan/'; mode = sys.argv[1]; end = time.time() + int(sys.argv[2] if len(sys.argv) > 2 else 60)
def curl(*a):
    r = subprocess.run(['curl.exe', '-sS', '--compressed', '--max-time', '20', *a], capture_output=True)
    if r.returncode == 7: print('REFUSED - stopping'); sys.exit()
    time.sleep(1.5); return r.returncode, r.stdout
if mode == 'reports':
    for u in ['https://arabi21.com/story/1749486/' + quote('اختفاء-مفتي-السعودية-رقميا-هل-حذف-الفوزان-جميع-فتاويه'), 'https://theislamicinformation.com/news/saudi-grand-mufti-al-fawzan-deletes-all-online-fatwas-accounts-and-content-from-the-internet/', 'https://www.albawabhnews.com/4778014', 'https://archive.org/details/ftawa-alfwzan-alomda']:
        c, o = curl('-o', 'NUL', '-w', '%{http_code} %{redirect_url}', 'https://web.archive.org/web/2026/' + u); print(u[:60], '->', o.decode())
if mode == 'nodes':
    q = {'20221110183518/https://www.alfawzan.af.org.sa/ar/node/2322': 'جهاد الطلب وهو غزو المسلمين للكفار في بلادهم', '20250822212818/https://alfawzan.af.org.sa/ar/node/2352': 'جهاد الطلب ثابت بالكتاب والسنة', '20220423193004/https://alfawzan.af.org.sa/ar/node/16211': 'ما في دين إلا دين الإسلام', '20230723195916/https://alfawzan.af.org.sa/ar/node/10295': 'يُحكم بكفره', '20220504042252/https://www.alfawzan.af.org.sa/ar/node/2349': 'تتحقق في حقه شروط', '20211201221028/https://www.alfawzan.af.org.sa/ar/node/14129': 'وأمر بهدم البناء الذي عليها', '20220517075359/https://www.alfawzan.af.org.sa/ar/node/16032': 'يبنونه أحسن مما هدمتم'}
    for u, s in q.items():
        ts, r = u.split('/', 1); c, o = curl('-L', '-w', '\n%{http_code} %{url_effective}', f'https://web.archive.org/web/{ts}id_/{r}')
        t = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', o.decode('utf-8', 'replace'))))
        print(u[-10:], 'quote present' if s in t else 'QUOTE NOT MATCHED', '|', o.decode('utf-8', 'replace').rsplit('\n', 1)[-1])
if mode == 'terms':
    seen = 0
    for l in open(D + 'cdx_site_lists.txt', encoding='utf-8-sig'):
        p = l.split()
        if time.time() > end: break
        if len(p) != 2 or not re.search(r'/(ar/)?taxonomy/term/\d+$', p[1]): continue
        f = D + 'index/' + hashlib.md5(p[1].encode()).hexdigest() + '.html'
        if os.path.exists(f): continue
        c, o = curl('-L', '--fail', f'https://web.archive.org/web/{p[0]}id_/{p[1]}')
        if c == 0 and b'<html' in o[:3000].lower(): open(f, 'wb').write(o); seen += 1
    print('new pages', seen)
