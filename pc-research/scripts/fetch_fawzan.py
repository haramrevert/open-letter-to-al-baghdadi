import re, html, os, sys, urllib.request, gzip
from concurrent.futures import ThreadPoolExecutor
sys.stdout.reconfigure(encoding='utf-8')
D = r'D:\claude\baghdadi-letter\raw\fawzan'
S = {
 'sia_stanford': 'https://swap.stanford.edu/20090418061718/http:/www.arabianews.org/english/article.cfm?qid=132&sid=2',
 'wnd': 'https://www.wnd.com/2003/11/21700/',
 'lgf': 'https://littlegreenfootballs.com/article/8850_Slavery_Is_a_Part_of_Islam',
 'muwatin': 'https://muwatin.net/88311/salfism-slavery-discourse-ethics-islamic-thought/',
 'ahewar': 'https://www.ahewar.net/debat/show.art.asp?aid=467148&nm=1',
 'wiki_en': 'https://en.wikipedia.org/wiki/Saleh_Al-Fawzan',
}
def get(kv):
    k, u = kv
    try:
        r = urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0', 'Accept-Encoding': 'gzip'}), timeout=40)
        b = r.read()
        if r.headers.get('Content-Encoding') == 'gzip': b = gzip.decompress(b)
        m = re.search(rb'charset=["\']?([\w-]+)', b[:3000])
        t = b.decode(m[1].decode() if m else 'utf-8', 'replace')
        open(os.path.join(D, k + '.html'), 'w', encoding='utf-8').write(t)
        t = re.sub(r'(?is)<(script|style).*?</\1>', '', t)
        return k, r.status, re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', t)))
    except Exception as e: return k, repr(e), ''
with ThreadPoolExecutor(6) as ex:
    for k, st, t in ex.map(get, S.items()):
        print('=====', k, st, len(t))
        if k == 'sia_stanford': print(t[:6500]); continue
        pos = -1; n = 0
        for m in re.finditer(r'(?i)slaver|الفوزان', t):
            if m.start() < pos: continue
            print('-', t[max(0, m.start()-250):m.start()+700]); pos = m.start()+700; n += 1
            if n == 6: break
