#!/usr/bin/env python3
"""Prove the merge lost nothing: every Arabic quotation and every link of the merged baseline notes must
still be in the merged topic. Also lists the sentences that were left out, for reading."""
import re, sys, html
from merge import NOTES, blocks, plain_map
from content import jihad

AR = re.compile(r'[\u0600-\u06ff][\u0600-\u06ff\s،؛:.؟!"«»{}()\[\]\-]*[\u0600-\u06ff]')
DIA = re.compile(r'[\u0610-\u061A\u064B-\u065F\u0670\u06D6-\u06ED\u0640]')
norm = lambda s: re.sub(r'\s+', ' ', re.sub(r'[^\u0621-\u064A\s]', ' ', DIA.sub('', s))).strip()
strip = lambda h: html.unescape(re.sub(r'<[^>]+>', '', h))
words = lambda s: re.sub(r'[^\w]+', ' ', s).strip().lower()

merged = ' '.join(x.render() for e in jihad.ENTRIES for _, _, items in e['groups'] for it in items for x in it[1:])
m_ar, m_txt = norm(strip(merged)), words(strip(merged))
used = [n for e in jihad.ENTRIES for n in e['notes']]
assert len(used) == len(set(used)), 'note used twice'
want = {n for n, v in NOTES.items() if v['section'] == 's8'} | {'es-06-innocent', 'es-08-defensive-jihad'}
print('notes merged:', len(used), '| missing:', want - set(used), '| extra:', set(used) - want)
bad = 0
for nid in used:
    body = NOTES[nid]['body']; src = ' '.join(NOTES[nid]['sources'])
    for u in dict.fromkeys(re.findall(r'href="(https?[^"]+)"', body)):
        if u not in merged: bad += 1; print('LINK LOST', nid, u)
    for q in AR.findall(strip(body)):
        for part in re.split(r'\.\.\.|…', q):
            q_ = re.sub('^و', '', norm(part))      # the same quotation may open with 'and'
            if len(q_) > 5 and q_ not in m_ar: bad += 1; print('ARABIC LOST', nid, part[:90])
print('lost:', bad)
if '-v' in sys.argv:
    for nid in used:
        for i, b in enumerate(blocks(NOTES[nid]['body'])):
            for s in re.split(r'(?<=[.;:])\s+(?=[A-ZʿʾĀ\'"(])', plain_map(b)[0]):
                if len(words(s)) > 25 and words(s) not in m_txt: print(f'- {nid}[{i}] {s}')
for e in jihad.ENTRIES:
    for _, _, items in e['groups']:
        for it in items:
            for x in it[1:]:
                for m in getattr(x, 'missed', []): print('SUB MISSED', x.note, x.block, m)
sys.exit(bool(bad))
