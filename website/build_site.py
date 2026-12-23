#!/usr/bin/env python3
"""Build the website from the baseline (../annotated-letter, read only) and content/. Output: dist/index.html, one offline file."""
import collections, html, json, os, re, sys
from merge import NOTES, WRONG, BASE, blocks
from content import topics as TP, jihad as JH
sys.path.insert(0, BASE); sys.dont_write_bytecode = True
import build as B                                          # the baseline's own renderer, for sources and hadith blocks

HERE = os.path.dirname(os.path.abspath(__file__))
rd = lambda *p: open(os.path.join(*p), encoding='utf-8').read()
E = lambda s: html.escape(s, quote=False)
A = lambda s: html.escape(s, quote=True)
VERDICT = {'false': 'False', 'misleading': 'Misleading', 'disputed': 'Disputed', 'accurate': 'Accurate'}
label = lambda e: VERDICT[e['verdict']] + (' but incomplete' if e.get('gap') else '')
BASEPAGE = rd(BASE, 'dist', 'letter-to-baghdadi-annotated.html')

TOPICS = [dict(id=i, title=t, sub=s, sec=sec, merged=es is None or all(e.get('groups') for e in es), entries=es or JH.ENTRIES) for i, t, s, sec, es in TP.TOPICS]
ENTRIES = {e['id']: e for t in TOPICS for e in t['entries']}
HOME = {}                                                  # note id -> anchor of the claim that holds it
for e in ENTRIES.values():
    for n in e['notes']:
        assert n not in HOME, n; HOME[n] = e['id']
for _, ns in TP.SMALL:
    for n in ns: assert n not in HOME, n; HOME[n] = 'n-' + n
for n in TP.APPENDIX_NOTES: HOME[n] = 'n-' + n
assert set(HOME) == set(NOTES), set(HOME) ^ set(NOTES)
name = lambda n: ENTRIES[HOME[n]]['title'] if HOME[n] in ENTRIES else NOTES[n]['title']

def links(h, here=None):
    """Baseline cross-references ({{note:x}}, #note-x) now point to the claim."""
    def tok(m):
        n = m[1]
        if HOME[n] == here and here in ENTRIES and ENTRIES[here].get('groups'): return 'elsewhere in this entry'
        return f'<a href="#{HOME[n]}">{E(name(n))}</a>'
    h = re.sub(r'\{\{note:([\w-]+)\}\}', tok, h)
    def a(m):
        t = re.sub(r'^\d+\. ', '', m[2])
        return f'<a href="#{HOME[m[1]]}">{E(name(m[1])) if re.fullmatch(r"note \d+", t) else t}</a>'
    return re.sub(r'<a href="#note-([\w-]+)"[^>]*>(.*?)</a>', a, h, flags=re.S)

def item(it):
    """One piece of evidence under its heading; a paragraph that opens by repeating the heading loses the repeat."""
    ps = [x.render() for x in it[1:]]
    ps[0] = re.sub(rf'^{re.escape(it[0])}[,:] ', '', ps[0])
    if not ps[0].startswith('al-'):
        ps[0] = ps[0][:1].upper() + ps[0][1:]
    return f'<h4>{E(it[0])}</h4>' + ''.join(f'<p>{p}</p>' for p in ps)

def fold(title, line, body, cls=''):
    return f'<details class="g {cls}"><summary><b>{title}</b>{f"<span>{line}</span>" if line else ""}</summary><div class="gb">{body}</div></details>'

def said(e):
    """The letter's own words, English and Arabic, as the baseline highlights them."""
    if 'claim' in e:
        pick = lambda spec: [NOTES[n][l][i] for n, l, ix in spec for i in (ix if ix is not None else range(len(NOTES[n][l])))]
        en, ar = pick(e['claim']), pick([(n, 'ar', ix) for n, ix in e['claim_ar']])
    else:
        ns = sorted(e['notes'], key=lambda n: n.startswith('es-')); en = [s for n in ns for s in NOTES[n]['en'] or []]; ar = [s for n in ns for s in NOTES[n]['ar'] or []]
    def uniq(l):
        l = [re.sub(r'<[^>]+>', '', s).strip() for s in l]; return [s for i, s in enumerate(l) if s not in l[:i] and not any(s != o and s in o for o in l)]
    en, ar = uniq(en)[:6], uniq(ar)[:6]
    if not en and not ar: return ''
    return ('<div class="said"><h3>The letter says</h3><div>' + ''.join(f'<p>“{E(s)}”</p>' for s in en) + '</div><div lang="ar" dir="rtl">' + ''.join(f'<p>«{E(s)}»</p>' for s in ar) + '</div></div>')

def versions(ns):
    """Which version is wrong: the baseline's label and reason for each note."""
    out = []
    for n in ns:
        w = WRONG.get(n, {})
        if w.get('verdict_line') or w.get('basis'):
            out.append(f'<li><strong>{E(NOTES[n]["title"])}.</strong> {links(E(w.get("verdict_line", "")))}. {links(E(w.get("basis", "")))}</li>')
    return fold('Is it wrong in the English, the Arabic or both?', '', '<ul>' + ''.join(out) + '</ul>', 'minor') if out else ''

def sources(ns):
    seen, urls, out = set(), set(), []
    for n in ns:
        for s in NOTES[n]['sources']:
            r = B.render_src(s); u = set(re.findall(r'href="([^"]+)"', r)); k = re.sub(r'\W+', '', re.sub(r'<[^>]+>', '', r)).lower()
            if k in seen or (u and u <= urls): continue
            seen.add(k); urls |= u; out.append(f'<li>{r}</li>')
    return fold(f'Sources ({len(out)})', '', '<ul>' + ''.join(out) + '</ul>', 'minor') if out else ''

B.hadith_block('')                                         # loads the baseline's hadith data
HAD = B.HAD; shown = {}
def hadith(eid, ns):
    """Chapter and commentary of each hadith used, once on the site; later claims link to the first."""
    keys = [k for k, v in HAD.items() if set(v['notes']) & set(ns)]
    new = [k for k in keys if k not in shown]; old = [k for k in keys if k in shown]
    for k in new: shown[k] = eid
    B.HAD = {k: {**HAD[k], 'notes': [eid]} for k in new}
    body = B.hadith_block(eid)
    m = re.search(r'<ul>.*</ul>', body, re.S); body = m[0] if m else ''
    if old: body += '<p>Also used here: ' + ', '.join(f'<a href="#{shown[k]}">{E(k.replace(":", " "))}</a>' for k in old) + '.</p>'
    return fold(f'Hadith: chapter and commentary ({len(keys)})', '', links(body), 'minor') if keys else ''

def note_fold(n):
    return f'<div id="n-{n}">' + fold(E(NOTES[n]['title']), '', links(NOTES[n]['body'], HOME[n])) + '</div>'

def entry(e, t):
    pts = ''.join(f'<span>Point {p} of the summary</span>' for p in e['points'])
    short = links(e['short'])
    sec = next((NOTES[n]['section'] for n in e['notes'] if NOTES[n]['section'] != 'summary'), t['sec'])
    if e.get('groups'):
        body = ''.join(fold(E(g), E(line), links(''.join(item(it) for it in items), e['id'])) for g, line, items in e['groups'])
    else: body = ''.join(note_fold(n) for n in e['notes'])
    return (f'<article class="entry v-{e["verdict"]}" id="{e["id"]}"><div class="meta"><span class="v">{label(e)}</span>{pts}<a href="#sec-{sec}">Read it in the letter</a></div>'
            + f'<h2>{E(e["title"])}</h2><p class="ans">{short}</p>{said(e)}{body}{versions(e["notes"])}{hadith(e["id"], e["notes"])}{sources(e["notes"])}</article>')

def topic(i):
    t = TOPICS[i]; nav = ''.join(f'<li><a class="v-{e["verdict"]}" href="#{e["id"]}">{E(e["title"])}</a></li>' for e in t['entries'])
    state = '' if t['merged'] else '<p class="state">Not merged yet. The research notes of this topic are grouped under their claim, but still stand as they were written, so some evidence repeats.</p>'
    prev, nxt = (TOPICS[i - 1] if i else None), (TOPICS[i + 1] if i + 1 < len(TOPICS) else None)
    return (f'<main class="view" id="{t["id"]}"><div class="wrap"><header class="top"><p class="crumb"><a href="#home">All 24 points</a></p><h1>{E(t["title"])}</h1><p class="sub">{E(t["sub"])}</p>{state}</header>'
            f'<div class="cols2"><nav class="side" aria-label="Claims in this topic"><details><summary>{len(t["entries"])} claim{"s" if len(t["entries"]) > 1 else ""}</summary><ol>{nav}</ol></details></nav><div>'
            + ''.join(entry(e, t) for e in t['entries'])
            + '<nav class="np" aria-label="Topics">' + (f'<a href="#{prev["id"]}"><small>Previous topic</small>{E(prev["title"])}</a>' if prev else '<a href="#home"><small>Back to</small>All 24 points</a>')
            + (f'<a href="#{nxt["id"]}"><small>Next topic</small>{E(nxt["title"])}</a>' if nxt else '<a href="#letter"><small>Next</small>The letter, side by side</a>') + '</nav></div></div></div></main>')

def home():
    pts = sorted((p, e) for e in ENTRIES.values() for p in e['points']); assert [p for p, _ in pts] == list(range(1, 25))
    cnt = collections.Counter(e['verdict'] for _, e in pts)
    first = lambda s: re.match(r'.*?[^A-Z]\.(?=\s|$)', re.sub(r'<[^>]+>', '', s))[0]
    grid = ''.join(f'<li><a class="v-{e["verdict"]}" href="#{e["id"]}" aria-label="Point {p}: {A(e["title"])}. {label(e)}" title="{A(e["title"])}">{p}</a></li>' for p, e in pts)
    key = ''.join(f'<button class="v-{k}" data-v="{k}" aria-pressed="false">{l} {cnt[k]}</button>' for k, l in VERDICT.items())
    rows = ''.join(f'<li data-v="{e["verdict"]}"><a class="v-{e["verdict"]}" href="#{e["id"]}"><span class="n">{p}</span><div><strong>{E(e["title"])}</strong><span class="a">{E(first(e["short"]))}</span></div><span class="v">{label(e)}</span></a></li>' for p, e in pts)
    tops = ''.join(f'<a href="#{t["id"]}"><strong>{E(t["title"])}</strong><span>{E(t["sub"])}</span><span class="dots" aria-hidden="true">' + ''.join(f'<i class="v-{e["verdict"]}"></i>' for e in t['entries']) + '</span></a>' for t in TOPICS)
    refs = ''.join(f'<a href="#{i}"><strong>{E(l)}</strong><span>{E(s)}</span></a>' for i, l, s in REFS)
    return f'''<main class="view on" id="home"><header class="sky"><div class="ridge far"></div><div class="ridge near"></div>
<h1>The Open Letter to <span class="nb">al-Baghdadi</span>, fact-checked</h1>
<p>In September 2014 a group of Muslim scholars told ISIS what Islam forbids, in 24 rulings. Each one is tested here against the books the letter itself relies on.</p>
<ol class="grid24">{grid}</ol><div class="key jsonly" role="group" aria-label="Show only one verdict">{key}</div></header>
<div class="wrap"><h2 class="h" id="points">The 24 rulings</h2><p class="sub">Each ruling has one entry with the letter's words, a short answer, and the evidence folded beneath it. Nothing here defends ISIS. The question is whether the letter tells the truth about the tradition.</p>
<ol class="index">{rows}</ol>
<h2 class="h" id="topics">By topic</h2><p class="sub">{len(ENTRIES)} claims in {len(TOPICS)} topics, including those the summary leaves out. Each square is one claim.</p><div class="topics">{tops}</div>
<h2 class="h">Reference</h2><div class="topics">{refs}</div></div></main>'''

def letter():
    """The baseline's side-by-side text; highlights lead to the claim instead of a numbered note."""
    rank = {'false': 3, 'misleading': 2, 'disputed': 1, 'accurate': 0}
    vs = lambda ids: max((ENTRIES[HOME[i]]['verdict'] if HOME[i] in ENTRIES else 'disputed' for i in ids), key=rank.get)
    out, opts = [], []
    for s in re.findall(r'<section class="lsec".*?</section>', BASEPAGE, re.S):
        s = re.sub(r'<div class="secnotes">.*', '</section>', s, flags=re.S)
        s = re.sub(r'<mark class="hl [^"]*" data-ids="([^"]+)">', lambda m: (lambda ids: f'<mark class="hl v-{vs(ids)}" data-n="{m[1]}" data-e="{" ".join(dict.fromkeys(HOME[i] for i in ids))}">')(m[1].split()), s)
        def refs(m):
            seen = dict.fromkeys(HOME[i] for i in re.findall(r'data-id="([^"]+)"', m[0]))
            return ''.join(f'<a class="nref v-{ENTRIES[h]["verdict"] if h in ENTRIES else "disputed"}" href="#{h}" title="{A(CL[h][0])}" aria-label="{A(CL[h][0])}"></a>' for h in seen)
        s = re.sub(r'(?:<a class="nref[^>]*>\d+</a>)+', refs, s)
        s = re.sub(r'<(del|ins) class="(rl|rlfix)" data-id="([^"]+)" title="[^"]*">', lambda m: f'<{m[1]} class="{m[2]}" data-e="{HOME[m[3]]}">', s)
        s = re.sub(r'<div class="verdict"><span class="vlabel">Our reading</span>(.*?)</div>', lambda m: '<div class="lread">' + fold('Our reading of this section', '', f'<p>{links(m[1])}</p>') + '</div>', s, flags=re.S)
        sid = re.search(r'id="(sec-[^"]+)"', s)[1]; n = re.search(r'class="secnum">([^<]*)', s)[1]; te = re.search(r'class="t-en">([^<]*)', s)[1]
        opts.append(f'<option value="{sid}">{n} {te}</option>'); out.append(s)
    return (f'<main class="view" id="letter"><div class="wrap"><header class="top"><p class="crumb"><a href="#home">All 24 points</a></p><h1>The letter, side by side</h1><p class="sub">The full English and Arabic text. Click a highlight to open the claim it belongs to. Struck-out words are plainly wrong, with the correction beside them.</p></header></div>'
            f'<div class="tools jsonly"><div class="wrap"><div class="seg" role="group" aria-label="Language"><button data-lv="both">Both</button><button data-lv="en">English</button><button data-lv="ar">Arabic</button></div><select id="jump" aria-label="Go to section">{"".join(opts)}</select></div></div>'
            f'<div class="wrap">{"".join(out)}</div><div id="pop" hidden></div></main>')

REFS = [('small', 'Translation slips and wrong references', 'Small errors that carry no argument'), ('app-citations', 'Citation check', 'All the references in the letter, one by one'),
        ('app-origins', 'Where the claims come from', 'The earliest source found for each modern claim'), ('app-critics', 'Critics and scholars on record', 'Who objected, and who had already ruled otherwise'),
        ('app-baghdadi', 'Al-Baghdadi by the classical books', 'His training and his claim to rule'), ('app-ibnashur', 'Ibn ʿĀshūr and 2:256', "The date of 'no compulsion'"),
        ('app-glossary', 'Glossary', 'Arabic legal terms in plain English'), ('app-method', 'Method and limits', 'How the checking was done')]

def reference():
    out = []
    for i, l, _ in REFS:
        if i == 'small':
            body = ''.join(f'<h3>{E(h)}</h3>' + ''.join(note_fold(n) for n in ns) for h, ns in TP.SMALL)
            ns = [n for _, l_ in TP.SMALL for n in l_]
            body = f'<article class="entry" id="small-errors"><h2>{sum(len(x) for _, x in TP.SMALL)} small errors and shifts</h2>{body}{versions(ns)}{hadith("small-errors", ns)}{sources(ns)}</article>'
        else:
            s = re.search(rf'<section class="app[^"]*" id="{i}".*?</section>', BASEPAGE, re.S)[0]
            body = links(re.sub(r'^<section[^>]*>|</section>$', '', s))
            body = re.sub(r'<h2>[^<]*(?:<span class="sub">(.*?)</span>)?</h2>', lambda m: f'<p class="sub">{m[1]}</p>' if m[1] else '', body, count=1)
            if i == 'app-method': body = re.sub(r'"Contradicted by the texts" means', 'A verdict of false means', body)
            if i == 'app-baghdadi': body += ''.join(note_fold(n) for n in TP.APPENDIX_NOTES) + sources(TP.APPENDIX_NOTES)
        out.append(f'<main class="view" id="{i}"><div class="wrap"><header class="top"><p class="crumb"><a href="#home">All 24 points</a></p><h1>{E(l)}</h1></header><div class="ref">{body}</div></div></main>')
    return ''.join(out)

CL = {e['id']: [e['title'], 'v-' + e['verdict'], label(e)] for e in ENTRIES.values()} | {HOME[n]: [NOTES[n]['title'], 'v-disputed', 'Small difference or error'] for n in NOTES if HOME[n] not in ENTRIES}
pages = ''.join(topic(i) for i in range(len(TOPICS)))
page = f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>The Open Letter to al-Baghdadi, fact-checked</title>
<meta name="claude:search" content="A fact-check of the 2014 Open Letter to al-Baghdadi. The front page lists the letter's 24 rulings with a verdict each, linked to one entry per claim with folded evidence; a second page shows the full English and Arabic letter side by side. Night-sky look with gold serif titles, searchable.">
<meta name="viewport" content="width=device-width,initial-scale=1"><meta name="description" content="The 24 rulings of the 2014 Open Letter to al-Baghdadi, each tested against the books the letter relies on.">
<style>{rd(HERE, 'fonts.css')}{rd(HERE, 'style.css')}</style><script>document.documentElement.classList.add('js')</script></head><body>
<div class="bar"><div class="wrap"><a class="brand" href="#home">Open Letter to <span class="nb">al-Baghdadi</span></a><nav aria-label="Main"><a href="#home">24 rulings</a><a href="#topics">Topics</a><a href="#letter">The letter</a><a href="#app-method">Method</a></nav><input id="q" class="jsonly" type="search" placeholder="Search claims" aria-label="Search claims, sources and quotations" autocomplete="off"></div><div id="hits" hidden></div></div>
{home()}{pages}{letter()}{reference()}
<footer><div class="wrap">Works offline: this file holds its own text, fonts and scripts. Links to books open the page cited.</div></footer>
<script>const CLAIMS = {json.dumps(CL, ensure_ascii=False)};
{rd(HERE, 'app.js')}</script></body></html>'''
os.makedirs(os.path.join(HERE, 'dist'), exist_ok=True)
open(os.path.join(HERE, 'dist', 'index.html'), 'w', encoding='utf-8').write(page)

# checks: no dead inner link, no lost book link, no leftover token
ids = re.findall(r'\sid="([^"]+)"', page); dup = [i for i, c in collections.Counter(ids).items() if c > 1]
dead = {h for h in re.findall(r'href="#([^"]+)"', page)} - set(ids)
lost = set(re.findall(r'href="(https?[^"]+)"', BASEPAGE)) - set(re.findall(r'href="(https?[^"]+)"', page))
print(f'{len(page)//1024} KB; {len(ENTRIES)} claims; duplicate ids {dup}; dead links {dead}; book links lost from the baseline {len(lost)} {sorted(lost)[:5]}; tokens left {page.count("{{note")}')
