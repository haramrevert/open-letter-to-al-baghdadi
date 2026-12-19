import csv, collections, re, html, os, sys
sys.stdout.reconfigure(encoding='utf-8')
S = 'D:/claude/baghdadi-letter/sources/'
rows = list(csv.DictReader(open(S + 'index.csv', encoding='utf-8-sig', newline='')))
c = collections.defaultdict(collections.Counter)
for r in rows: c[r['report']]['live' if r['status'] == 'saved' else 'archived' if r['status'].startswith('saved') else 'failed'] += 1
print(len(rows), {k: dict(v) for k, v in c.items()}, 'MB', sum(int(r['bytes']) for r in rows) // 10**6)
print(collections.Counter(re.sub(r'\(\d+\).*', '(connection)', r['status']) for r in rows if not r['status'].startswith('saved')))
for r in rows:
    if not r['status'].startswith('saved') and 'linkedin' not in r['url']: print('FAIL', r['report'], r['status'][:70], r['url'])
for r in rows:
    if not r['status'].startswith('saved'): continue
    p = S + r['local_path']
    if not os.path.exists(p): print('MISSING', r['url']); continue
    if '(' in r['status'] and p.endswith('.html'):
        t = open(p, 'rb').read().decode('utf-8', 'replace'); ti = re.search(r'(?is)<title[^>]*>(.*?)</title>', t)
        x = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', re.sub(r'(?is)<(script|style|noscript).*?</\1>', '', t)))
        ti = html.unescape(ti[1]).strip()[:60] if ti else ''
        if len(x) < 700 or re.search(r'(?i)not found|404|denied|just a moment|error', ti): print('THIN', len(x), ti, r['url'])
