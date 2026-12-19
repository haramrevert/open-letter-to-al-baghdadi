"""Read the Word 97 file as UTF-16 text only (nothing in it is executed) and print the key answers."""
import re, os, sys, subprocess, urllib.parse
sys.stdout.reconfigure(encoding='utf-8')
o = r'D:\claude\baghdadi-letter\raw\fawzan\omda.doc'
if not os.path.exists(o):
    import json; m = json.load(open(r'D:\claude\baghdadi-letter\raw\fawzan\meta_ftawa-alfwzan-alomda.json', encoding='utf-8'))
    n = [f['name'] for f in m['files'] if f['name'].endswith('.doc')][0]
    u = 'https://archive.org/download/ftawa-alfwzan-alomda/' + urllib.parse.quote(n)
    r = subprocess.run(['curl.exe', '-sS', '-L', '--fail', '--max-time', '80', '-o', o, u], capture_output=True)
    if r.returncode: sys.exit(r.stderr.decode('utf-8', 'replace'))
b = open(o, 'rb').read(); print(len(b), b[:8].hex())
D = '[\u064b-\u0652\u0640]'
for off in (0, 1):
    t = re.sub(D, '', b[off:].decode('utf-16-le', 'replace'))
    for k in ('رفع الرق', 'بسبب الكفر', 'السبايا من أموال', 'بترك شرح كتاب العتق'):
        for m in list(re.finditer(k, t))[:1]:
            print('\n##', off, k, '\n', re.sub(r'[\x00-\x08\x0b-\x1f]', '\n', t[max(0, m.start()-350):m.start()+520]))
