"""Build upload copies in github/private and github/public-files. Originals are not changed.
usage: stage_github.py   (the PC's public address is looked up at run time and blanked out in the copies)"""
import os, shutil, subprocess, sys
sys.stdout.reconfigure(encoding='utf-8')
B = 'D:/claude/baghdadi-letter/'; P = B + 'github/private/'; U = B + 'github/public-files/'
ips = {subprocess.run(['curl.exe', '-sS', '--max-time', '10', u], capture_output=True).stdout.strip() for u in ('https://api.ipify.org', 'https://api64.ipify.org')}
ips = {i for i in ips if 6 < len(i) < 46}; assert ips, 'address lookup failed'
forms = {f for i in ips for f in (i, i.replace(b':', b'%3A'), i.replace(b'.', b'-'))}
red, n, left = [], 0, []
for top in ('raw', 'sources'):
    for d, _, fs in os.walk(B + top):
        for f in fs:
            if f.endswith('.info.json') or f == '_part': left.append(f); continue
            s = os.path.join(d, f); t = P + os.path.relpath(s, B).replace('\\', '/'); os.makedirs(os.path.dirname(t), exist_ok=True)
            b = open(s, 'rb').read(); c = b
            for i in forms: c = c.replace(i, b'[address removed]')
            open(t, 'wb').write(c); n += 1
            if c != b: red.append(os.path.relpath(s, B))
open(P + '.gitattributes', 'w').write('* -text\n')
open(P + 'README.md', 'w', encoding='utf-8').write('# Saved source copies\n\nPrivate archive of pages, PDFs and recordings cited in the open-letter project.\n\n- `sources/index.csv`: every cited link, its file, status and date\n- `sources/failures.txt`: links that could not be saved\n- `sources/fawzan/index.txt`: al-Fawzan files\n- `raw/`: captures used for the signatory and al-Fawzan checks\n\nThe internet address of the PC that made the copies was replaced by `[address removed]` in: ' + ', '.join(f'`{r}`' for r in red) + '\n')
os.makedirs(U + 'scripts', exist_ok=True)
for f in os.listdir(B):
    if f.endswith('.py'): shutil.copy2(B + f, U + 'scripts/' + f)
for s, t in (('fawzan.txt', 'fawzan.txt'), ('signatory-lists.txt', 'signatory-lists.txt'), ('sources/index.csv', 'source-index.csv'), ('sources/failures.txt', 'source-failures.txt'), ('sources/fawzan/index.txt', 'fawzan-source-index.txt')): shutil.copy2(B + s, U + t)
print('private files', n, 'left out', left); print('blanked in', red)
bad = [p for r in (P, U) for d, _, fs in os.walk(r) for f in fs for p in [os.path.join(d, f)] if any(i in open(p, 'rb').read() for i in forms)]
print('copies still containing the address:', bad)
