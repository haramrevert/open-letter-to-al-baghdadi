"""Quality check of saved sources: counts, failure reasons, and HTML pages with little readable text or a block notice."""
import csv, re, html, sys, collections, os
sys.stdout.reconfigure(encoding='utf-8')
S = 'D:/claude/baghdadi-letter/sources/'
rows = list(csv.DictReader(open(S + 'index.csv', encoding='utf-8-sig', newline='')))
c = collections.defaultdict(collections.Counter)
for r in rows: c[r['report']][r['status'].split(':')[0]] += 1
print({k: dict(v) for k, v in c.items()})
for s, n in collections.Counter(r['status'] for r in rows if r['status'] != 'saved').most_common(25): print(n, s)
host = lambda r: r['url'].split('/')[2]
print('failed hosts', collections.Counter(host(r) for r in rows if r['status'] != 'saved').most_common(25))
sus = []
for r in rows:
    if r['status'] != 'saved': continue
    p = S + r['local_path']
    if not os.path.exists(p): sus.append((r['url'], 'MISSING FILE')); continue
    if p.endswith('.pdf') and open(p, 'rb').read(5) != b'%PDF-': sus.append((r['url'], 'not a PDF')); continue
    if not p.endswith('.html'): continue
    t = open(p, 'rb').read().decode('utf-8', 'replace')
    ti = re.search(r'(?is)<title[^>]*>(.*?)</title>', t); ti = html.unescape(ti[1]).strip()[:70] if ti else ''
    b = re.sub(r'(?is)<(script|style|noscript).*?</\1>', '', t); x = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', b))).strip()
    if len(x) < 400 or re.search(r'(?i)just a moment|attention required|access denied|page not found|404|not found|verify you are|sign in|sign up|log in or', ti): sus.append((r['url'], f'{len(x)} chars | {ti}'))
print('suspicious', len(sus))
for s in sus[:int(sys.argv[1]) if len(sys.argv) > 1 else 40]: print('  ', *s)
