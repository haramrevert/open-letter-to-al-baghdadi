#!/usr/bin/env python3
"""Check the merge. Fails if an Arabic quotation or a link of a merged baseline note is gone from the merged entries.
Also reports passages quoted twice, and with -v the sentences that were left out, for reading."""
import re, sys, html
from merge import NOTES, blocks, plain_map, tidy
from content import jihad, topics

AR = re.compile(r'[\u0600-\u06ff][\u0600-\u06ff\s،؛:.؟!"«»{}()\[\]\-]*[\u0600-\u06ff]')
DIA = re.compile(r'[\u0610-\u061A\u064B-\u065F\u0670\u06D6-\u06ED\u0640]')
norm = lambda s: re.sub(r'\s+', ' ', re.sub(r'[^\u0621-\u064A\s]', ' ', DIA.sub('', s))).strip()
strip = lambda h: html.unescape(re.sub(r'<[^>]+>', '', h))
words = lambda s: re.sub(r'[^\w]+', ' ', s).strip().lower()

# Quotations the baseline prints in two nearly identical forms: the website keeps the fuller one, so the other is not a loss.
SAME = {norm(k): v for k, v in {
    'أنه ينعزل بالكفر إجماعا': 'rec-onrecord-rebellion[4], the same page without the first word',
    'والذي تحرر أنه لا يفتى بتكفير مسلم مهما أمكن': 'aud-f4-intention[0], from al-Baḥr itself',
    'ومن غلب عليهم بالسيف حتى صار خليفة وسمي أمير المؤمنين، فلا يحل': 'rec-holds-caliphate[4], from Abū Yaʿlā',
    'ثم الأظهر في معنى الحديث': 'cmp-s23-watan[3], as al-ʿAjlūnī quotes it',
    'إذ لا يعذر أحد في الكفر بالجهالة ولا بدعوى زلل اللسان، ولا بشيء': 'rec-onrecord-takfir[5], the same sentence shortened',
    'لَا تَنْعَقِدُ إلَّا بِجُمْهُورِ أَهْلِ الْعَقْدِ': 'ef-origin-consensus[2], the same sentence from its fourth word',
    'فَقَالَتْ طَائِفَةٌ: لَا تَنْعَقِدُ إلَّا بِجُمْهُورِ': 'ef-origin-consensus[2], the same sentence',
}.items()}

ENTRIES = jihad.ENTRIES + [e for t in topics.TOPICS for e in t[4] or [] if e.get('groups')]
PIECES = [(e['id'], it[0], x) for e in ENTRIES for _, _, items in e['groups'] for it in items for x in it[1:]]
merged = ' '.join(x.render() for _, _, x in PIECES)
m_ar, m_txt = norm(strip(merged)), words(strip(merged))
used = [n for e in ENTRIES for n in e['notes']]

def main():
    assert len(used) == len(set(used)), 'note used twice'
    bad, kept = 0, set()
    for nid in used:
        body = NOTES[nid]['body']
        for u in dict.fromkeys(re.findall(r'href="(https?[^"]+)"', body)):
            if u not in merged: bad += 1; print('LINK LOST', nid, u)
        for q in AR.findall(strip(body)):
            for part in re.split(r'\.\.\.|…', q):
                q_ = re.sub('^و', '', norm(part))      # the same quotation may open with 'and'
                if any(norm(part).startswith(k) for k in SAME): kept.add(norm(part))
                elif len(q_) > 5 and q_ not in m_ar: bad += 1; print('ARABIC LOST', nid, part[:90])
    seen, twice = {}, {}
    for eid, head, x in PIECES:
        w = norm(strip(x.render())).split()
        for j in range(len(w) - 6): seen.setdefault(' '.join(w[j:j + 7]), []).append((eid, head, x.note, x.block))
    for k, v in seen.items():
        v = list(dict.fromkeys(v))
        if len(v) > 1: twice.setdefault(tuple(v), k)
    for v, k in twice.items(): print('QUOTED TWICE', ' ~ '.join(f'{a}/{b} ({c}[{d}])' for a, b, c, d in v), '|', k)
    for eid, head, x in PIECES:
        for m in getattr(x, 'missed', []): bad += 1; print('SUB MISSED', x.note, x.block, m)
        for m in re.findall(r".{40}\b(?:the|this) notes? (?:on|in|to|there|above|below).{30}|.{30}\bquoted (?:above|below).{10}", strip(x.render())): print('POINTER', x.note, x.block, m)
    todo = [e['id'] for t in topics.TOPICS for e in t[4] or [] if not e.get('groups')]
    print(f'claims merged {len(ENTRIES)}, notes {len(used)}, not merged yet {len(todo)}; passages quoted twice {len(twice)}; lost {bad}; kept in a near-identical form {len(kept)}')
    if '-v' in sys.argv:
        only = [a for a in sys.argv[2:]]
        for nid in used:
            if only and nid not in only: continue
            for i, b in enumerate(blocks(NOTES[nid]['body'])):
                for s in re.split(r'(?<=[.;:])\s+(?=[A-ZʿʾĀ\'"(])', plain_map(tidy(b))[0]):
                    if len(words(s)) > 25 and words(s) not in m_txt: print(f'- {nid}[{i}] ' + AR.sub(lambda m: ' '.join(m[0].split()[:3]) + '~', s))
    return bool(bad)

if __name__ == '__main__': sys.exit(main())
