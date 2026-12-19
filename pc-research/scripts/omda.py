import re, json, html, sys
sys.stdout.reconfigure(encoding='utf-8')
D = r'D:\claude\baghdadi-letter\raw\fawzan'
m = json.load(open(D + r'\meta_ftawa-alfwzan-alomda.json', encoding='utf-8'))
print({k: m['metadata'].get(k) for k in ('title', 'publicdate', 'creator', 'uploader')})
print([f['name'] + ' ' + f.get('size', '') for f in m['files'] if re.search(r'\.(pdf|docx?|txt|xlsx)$', f['name'])][:12])
t = open(D + r'\ftawa-alfwzan-alomda_0.txt', encoding='utf-8').read()
pages = t.split('\f'); print('pages', len(pages))
for k in ('رفع الرق', 'بسبب الكفر', 'سبايا', 'بترك شرح', 'يدعى أن هناك أرقاء'):
    for i in [x.start() for x in re.finditer(k, t)][:2]:
        print('\n###', k, '| pdf page', t.count('\f', 0, i) + 1, '\n', t[max(0, i-700):i+900])
def T(f):
    s = open(D + '\\' + f + '.html', encoding='utf-8').read()
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'(?is)<(script|style).*?</\1>', '', s))))
s = re.sub('[\u064b-\u0652\u0640]', '', T('n16211'))
print('\n=== NAWAQID 16211', len(s))
for x in list(re.finditer('من لم يكفر|يكفر المشركين|الناقض الثالث', s))[:4]: print(s[max(0, x.start()-200):x.start()+1300], '\n---')
