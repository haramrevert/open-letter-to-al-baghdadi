import json, re, sys
from urllib.parse import quote
sys.stdout.reconfigure(encoding='utf-8')
D = 'D:/claude/baghdadi-letter/raw/fawzan/'
b = open(D + 'omda.doc', 'rb').read()
best = ''
for off in (0, 1):
    t = b[off:].decode('utf-16-le', 'ignore')
    for s in re.findall(r'[\u0600-\u06ff\s\d\[\]().,:;!?\-–/«»"\u200e\u200f\xa0]{200,}', t): best += s + '\n@@\n'
keys = ['هذا كلام باطل، كما يقول', 'بسبب الكفر، بسبب الكفر', 'يعود بإذن الله', 'السبايا من أموال الكفار']
for k in keys:
    ms = [m.start() for m in re.finditer(re.escape(k), best)]
    print('\n#####', k, len(ms))
    for i in ms[:1]: print(re.sub(r'\s+', ' ', best[max(0, i-600):i+350]))
m = json.load(open(D + 'meta_ftawa-alfwzan-alomda.json', encoding='utf-8'))
print('\n##### clips')
for f in m['files']:
    n = f['name']
    if n.endswith('.mp3') and f.get('source') == 'original' and re.search(r'(سبي|سبايا|استرقاق|(?<![\u0621-\u064a])(ال|لل)?رق(?![\u0621-\u064a])|رقيق|العبيد|عبيد|إماء|الأمة|أمة|جارية|جواري|أسير|أسرى|أسارى|مملوك|\[2(195|201) )', n):
        print(n, '|', f.get('length'), '| https://archive.org/download/ftawa-alfwzan-alomda/' + quote(n) if re.search(r'\[2(195|201) ', n) else n + ' | ' + str(f.get('length')))
