"""List the archive.org recordings that match the cited al-Fawzan lessons."""
import json, re, subprocess, sys, os
from concurrent.futures import ThreadPoolExecutor
sys.stdout.reconfigure(encoding='utf-8')
D = r'D:\claude\baghdadi-letter\raw\fawzan'
def meta(i):
    f = os.path.join(D, 'meta_' + i + '.json')
    if not os.path.exists(f):
        r = subprocess.run(['curl.exe', '-sS', '--fail', '--compressed', '--max-time', '50', f'https://archive.org/metadata/{i}'], capture_output=True)
        if r.returncode: return i, None, r.stderr.decode('utf-8', 'replace')
        json.loads(r.stdout); open(f, 'wb').write(r.stdout)
    return i, json.load(open(f, encoding='utf-8')), ''
ids = ['11-08-1429_202305', 'ftawa-alfwzan-alomda', '03-06-1-1443', 'fath-al-majeed-salih-al-fawzan', 'Fateh.Elmajeed.Fawzan', 'islami-158_202310']
with ThreadPoolExecutor(3) as ex: res = list(ex.map(meta, ids))
for i, m, e in res:
    if not m: print('FAILED', i, e); continue
    av = [f for f in m['files'] if re.search(r'\.(mp3|mp4|m4a|ogg|wma|rm|avi|mkv)$', f['name'], re.I) and f.get('source') == 'original']
    md = m['metadata']; print('=====', i, '|', md.get('title'), '|', md.get('publicdate'), '| recordings', len(av))
    if i == 'ftawa-alfwzan-alomda':
        for f in av:
            s = f.get('title', '') + ' ' + f['name']
            if re.search(r'العتق|الرق|المكاتب|المدبر|أمهات|الجهاد', s): print('  ', f['name'], '|', f.get('title', '')[:150], '|', f.get('length'))
    elif i == '11-08-1429_202305':
        for f in av: print('  ', f['name'], '|', f.get('length'))
    else:
        print('  ', [f['name'] for f in av][:6], '...', [f['name'] for f in av][-2:])
