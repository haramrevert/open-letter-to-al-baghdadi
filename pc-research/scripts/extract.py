import re, html, os, sys, zipfile
R = sys.argv[1]
OUT = sys.argv[2]
sys.stdout.reconfigure(encoding='utf-8')
W = 'https://web.archive.org/web/'
def rd(f): return open(os.path.join(R, f if f.endswith('.html') else f + '.html'), encoding='utf-8').read()
def clean(s): return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', s))).strip()
def norm(s): return re.sub(r'[^a-z]', '', s.lower().replace('\u2019', ''))

def docx(f):
    x = zipfile.ZipFile(os.path.join(R, f)).read('word/document.xml').decode('utf-8')
    rows = []
    for tr in re.findall(r'<w:tr[ >].*?</w:tr>', x, re.S):
        c = [clean(re.sub(r'</w:p>', ' ', t)) for t in re.findall(r'<w:tc>.*?</w:tc>', tr, re.S)]
        c = [v for v in c if v]
        if len(c) >= 2 and c[-2] != 'Name': rows.append((c[-2], c[-1]))
    return rows
def main(f):
    return [(clean(a), clean(b)) for a, b in re.findall(
        r'<li>\s*<span class="signName">(.*?)</span>\s*<span class="signTitle">(.*?)</span>', rd(f), re.S)]
def new(f):
    t = rd(f); b = t.find('<body'); i = t.find('Abdallah Schleifer', b)
    if i < 0: return None
    s = t.rfind('<ol', 0, i); e = t.find('</ol>', i)
    rows = []
    for li in re.findall(r'<li[^>]*>(.*?)</li>', t[s:e], re.S):
        sp = [clean(v) for v in re.findall(r'<span[^>]*>(.*?)</span>', li, re.S)]
        full = clean(li)
        if len(sp) >= 2 and norm(''.join(sp)) == norm(full): rows.append((sp[0], ' '.join(v for v in sp[1:] if v)))
        else: rows.append((full, '[UNSPLIT]'))
    return rows

launch = docx('letter_v14_20140927.docx')
m15, m22 = main('home_20150605.html'), main('home_20221207.html')
src = [('20141001015131', 'http://lettertobaghdadi.com/new-en2.php', 'new_20141001'),
       ('20141009024309', 'http://lettertobaghdadi.com/new-en2.php', 'new_20141009'),
       ('20141028032423', 'http://lettertobaghdadi.com:80/new-en2.php', 'new_20141028'),
       ('20141207114946', 'http://lettertobaghdadi.com:80/new-en2.php', 'new_20141207'),
       ('20150112030729', 'http://www.lettertobaghdadi.com:80/new-signatories/', 'new_20150112'),
       ('20150602033806', 'http://www.lettertobaghdadi.com:80/new-signatories/', 'new_20150602'),
       ('20151114061542', 'http://www.lettertobaghdadi.com/new-signatories/', 'new_20151114'),
       ('20180723154219', 'http://www.lettertobaghdadi.com/new-signatories/', 'new_20180723'),
       ('20221207164128', 'http://www.lettertobaghdadi.com/new-signatories/', 'new_20221207')]
L = []
def p(*a): L.append(' '.join(map(str, a)))
def names(x): return {norm(n): n for n, _ in x}
def cmp(a, b, la, lb):
    A, B = names(a), names(b)
    p(f'  in {lb}, not in {la}:', [B[k] for k in B if k not in A] or 'none')
    p(f'  in {la}, not in {lb}:', [A[k] for k in A if k not in B] or 'none')
    T = {norm(n): t for n, t in a}
    d = [(n, T[norm(n)], t) for n, t in b if norm(n) in T and norm(T[norm(n)]) != norm(t)]
    p('  title changes:', d or 'none')
p('COUNTS: launch docx', len(launch), '| homepage 2015-06-05', len(m15), '| homepage 2022-12-07', len(m22))
p('LAUNCH vs HOMEPAGE 2015'); cmp(launch, m15, 'launch', '2015')
p('HOMEPAGE 2015 vs 2022'); cmp(m15, m22, '2015', '2022')
prev = None; seen = {}
for ts, u, f in src:
    n = new(f); p(f'NEW SIGNATORIES {ts}: {len(n) if n is not None else "LIST NOT FOUND"}')
    if n is None: continue
    if prev: cmp(prev, n, 'previous', ts)
    dup = [a for a, _ in n if norm(a) in names(launch)]
    if dup: p('  ALSO IN LAUNCH LIST:', dup)
    prev = n; seen[f] = n
print('\n'.join(L))
with open(OUT, 'w', encoding='utf-8') as o:
    o.write('OPEN LETTER TO AL-BAGHDADI: SIGNATORY LISTS FROM THE WAYBACK MACHINE\nNames and titles as shown on the site (whitespace normalised).\n\n')
    o.write('\n'.join(L) + '\n')
    def dump(h, rows):
        o.write(f'\n\n=== {h} ({len(rows)} names)\n')
        for i, (a, b) in enumerate(rows, 1): o.write(f'{i}. {a} | {b}\n')
    dump('LAUNCH LIST, V.14 docx 24.9.14\n' + W + '20140927135004/http://lettertobaghdadi.com:80/14/Open%20Letter%20V.14%20EN%2024.9.14.docx', launch)
    dump('MAIN LIST, HOMEPAGE\n' + W + '20150605005733/http://www.lettertobaghdadi.com/', m15)
    dump('MAIN LIST, HOMEPAGE\n' + W + '20221207164114/http://www.lettertobaghdadi.com/', m22)
    for ts, u, f in src:
        if f in seen: dump(f'NEW SIGNATORIES\n{W}{ts}/{u}', seen[f])
print('\nLATEST ADDITIONS'); [print(f'{i}. {a} | {b}') for i, (a, b) in enumerate(prev, 1)]
for ts, u, f in src:
    t = rd(f); b = t.find('<body'); i = t.find('Abdallah Schleifer', b); s = t.rfind('<ol', 0, i); e = t.find('</ol>', i)
    print('\nAROUND LIST', ts, '| before:', clean(t[max(b, s-500):s])[-200:], '| after:', clean(t[e:e+900])[:250])
kw = re.compile(r'.{60}(?:withdr[ae]w|retract|refus(?:ed|al) to sign|erratum|correction|removed from|did not sign|clarification).{60}', re.I | re.S)
for f in sorted(os.listdir(R)):
    if f.endswith('.html'):
        for h in kw.findall(re.sub(r'(?is)<(script|style).*?</\1>', '', rd(f))): print('KW', f, clean(h))
