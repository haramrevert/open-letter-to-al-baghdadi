#!/usr/bin/env python3
"""Build the annotated side-by-side page of the Open Letter to al-Baghdadi.
Inputs (in this folder): en_text.md, en_sign.json, ar/*.txt, ann/final.json,
ann/sections_final.json, ann/cmp_glossary.json, ann/ref_table.json, fonts/inline.css,
template.html. Output: dist/letter-to-baghdadi-annotated.html
"""
import json, re, html, glob, os, sys, collections

HERE = os.path.dirname(os.path.abspath(__file__))
P = lambda *a: os.path.join(HERE, *a)

ORDER = ['cover', 'summary', 'intro'] + [f's{i}' for i in range(1, 25)] + ['conclusion', 'ali', 'signatories']
SPECIAL_TITLES = {
    'cover': ('Cover', 'الغلاف'), 'summary': ('Executive Summary', 'مختصر تنفيذي'),
    'intro': ('Opening', 'الافتتاحية'), 'conclusion': ('Conclusion', 'الخلاصة'),
    'ali': ('The saying of Ali ibn Abi Talib', 'قول علي بن أبي طالب'),
    'signatories': ('Signatories', 'الموقعون'),
}
CATS = [  # key, label, short description
    ('false', 'Contradicted by the texts', 'The classical texts the letter relies on say otherwise.'),
    ('omitted', 'Left out', 'A related rule, dissent or context the letter does not mention.'),
    ('misquote', 'Cut or misused source', 'A source cut short, relocated, misattributed or read against its context.'),
    ('diff', 'Arabic and English differ', 'The two versions of the letter say different things.'),
    ('translation', 'Translation vs lexicons', 'A Qurʾān, ḥadīth or legal term rendered against the classical dictionaries.'),
    ('grading', 'Ḥadīth grading', 'A grading stated one-sidedly or applied with a double standard.'),
    ('sira', 'Sīra and history', 'A historical claim tested against the sīra sources.'),
    ('reference', 'Citation error', 'A wrong verse, ḥadīth number, volume or page.'),
    ('asbab', 'Occasion of revelation', 'The dating, occasion or tafsīr reading of a verse the letter relies on.'),
    ('origin', 'Where the claim comes from', 'The modern source of a claim the letter presents as classical.'),
    ('onrecord', 'Scholars on record against it', 'Named senior scholars whose fatwas or books contradict this claim.'),
    ('accurate', 'Checks out', 'Tested and found accurate.'),
    ('context', 'Background', 'Explanation of a term, person or event.'),
]
CATKEYS = [c[0] for c in CATS]

# ---------------------------------------------------------------- English
def en_inline(t):
    t = t.replace('<sup>', '\x02sup\x03').replace('</sup>', '\x02/sup\x03')
    t = t.replace('<i>', '\x02i\x03').replace('</i>', '\x02/i\x03').replace('<b>', '\x02b\x03').replace('</b>', '\x02/b\x03')
    t = re.sub(r'\[\^(\d+)\]', lambda m: f'\x04en:{m[1]}\x05', t)
    return t

def parse_en():
    secs = collections.OrderedDict(); fns = {}; cur = None
    for line in open(P('en_text.md'), encoding='utf-8'):
        line = line.rstrip('\n')
        if line.startswith('@section '):
            cur = line.split()[1]; secs.setdefault(cur, []); continue
        if line.startswith('@footnotes'):
            cur = '__fn'; continue
        m = re.match(r'\[\^(\d+)\]:\s*(.*)', line)
        if cur == '__fn' and m:
            fns[m[1]] = en_inline(m[2]); continue
        m = re.match(r'@p(\d+)\s(.*)', line)
        if m and cur and cur != '__fn':
            secs[cur].append(dict(page=int(m[1]), t=en_inline(m[2])))
    return secs, fns

# ---------------------------------------------------------------- Arabic
def ar_inline(t):
    t = re.sub(r'\*\*(.+?)\*\*', '\x02b\x03\\1\x02/b\x03', t)
    t = re.sub(r'\{([^}]+)\}', '\x02span class="hon"\x03\\1\x02/span\x03', t)
    t = re.sub(r'﴿', '\x02span class="qr"\x03﴿', t)
    t = re.sub(r'﴾', '﴾\x02/span\x03', t)
    t = re.sub(r'\[\^(\d+)-(\w+)\]', lambda m: f'\x04ar:{m[1]}-{m[2]}\x05', t)
    return t

def parse_ar():
    secs = collections.OrderedDict(); fns = {}; fnsec = {}; cur = None; page = 0
    for f in sorted(glob.glob(P('ar', '*.txt'))):
        for line in open(f, encoding='utf-8'):
            line = line.rstrip('\n')
            m = re.match(r'=== p-(\d+)', line)
            if m: page = int(m[1]); continue
            if line.startswith('@section '):
                cur = line.split()[1]; secs.setdefault(cur, []); continue
            m = re.match(r'\[\^(\d+)-(\w+)\]:\s*(.*)', line)
            if m:
                key = f'{m[1]}-{m[2]}'
                if m[2] == 'cont':  # continuation of last footnote on previous page
                    last = list(fns)[-1]; fns[last] += ' ' + ar_inline(m[3])
                else:
                    fns[key] = ar_inline(m[3]); fnsec[key] = cur
                continue
            m = re.match(r'@(p\+?|h)\s?(.*)', line)
            if m and cur:
                kind, txt = m[1], m[2]
                if kind == 'p+' and secs[cur]:
                    secs[cur][-1]['t'] += ' ' + ar_inline(txt)
                else:
                    secs[cur].append(dict(page=page, t=ar_inline(txt), h=(kind == 'h')))
    return secs, fns, fnsec

# ---------------------------------------------------------------- normalisation & matching
AR_DIAC = re.compile(r'[\u0610-\u061A\u064B-\u065F\u0670\u06D6-\u06ED\u0640]')
AR_MAP = str.maketrans({'أ': 'ا', 'إ': 'ا', 'آ': 'ا', 'ٱ': 'ا', 'ى': 'ي', 'ة': 'ه', 'ؤ': 'و', 'ئ': 'ي', 'ء': ''})

def norm_char(c, lang):
    if lang == 'ar':
        if AR_DIAC.match(c): return ''
        c = c.translate(AR_MAP)
        if '\u0621' <= c <= '\u064A' or c.isdigit(): return c
        return ''
    c = c.lower()
    if c.isalnum(): return c
    if c.isspace(): return ' '
    return ''

def norm_str(s, lang):
    s = re.sub(r'<[^>]+>', '', s)
    s = re.sub(r'\[\^[^\]]+\]', '', s)
    o = ''.join(norm_char(c, lang) for c in s)
    return re.sub(r' +', ' ', o).strip()

class Para:
    """Paragraph with inline markup tokens; supports char-level annotation."""
    def __init__(self, raw, lang):
        self.lang = lang
        self.tokens = re.split(r'(\x02[^\x03]*\x03|\x04[^\x05]*\x05)', raw)
        self.chars = []  # (token_index, offset)
        for ti, tok in enumerate(self.tokens):
            if tok.startswith('\x02') or tok.startswith('\x04'): continue
            for oi in range(len(tok)): self.chars.append((ti, oi))
        self.text = ''.join(self.tokens[ti][oi] for ti, oi in self.chars)
        nm, idx = [], []
        prev_space = True
        for i, c in enumerate(self.text):
            n = norm_char(c, lang)
            if n == ' ':
                if prev_space: continue
                prev_space = True
            elif n: prev_space = False
            for ch in n: nm.append(ch); idx.append(i)
        self.norm = ''.join(nm); self.idx = idx
        self.ann = [set() for _ in self.text]
        self.after = collections.defaultdict(list)  # char index -> note refs
        self.strike = {}  # char index -> note id
        self.fixes = collections.defaultdict(list)  # char index -> (note id, text)

    def find_all(self, s):
        q = norm_str(s, self.lang); out = []
        if not q: return out
        j = self.norm.find(q)
        while j >= 0:
            out.append((self.idx[j], self.idx[j + len(q) - 1])); j = self.norm.find(q, j + len(q))
        return out

    def find(self, s):
        q = norm_str(s, self.lang)
        if not q: return None
        j = self.norm.find(q)
        if j < 0: return None
        return self.idx[j], self.idx[j + len(q) - 1]

    def render(self, notes_meta, fn_render):
        out = []
        ci = 0
        for ti, tok in enumerate(self.tokens):
            if tok.startswith('\x02'):
                out.append('<' + tok[1:-1] + '>'); continue
            if tok.startswith('\x04'):
                out.append(fn_render(tok[1:-1])); continue
            run_ids, run = None, []
            def flush():
                if not run: return
                txt = html.escape(''.join(run), quote=False)
                sid = run_ids[1]
                if sid:
                    txt = f'<del class="rl" data-id="{sid}" title="Wrong: click for the explanation">{txt}</del>'
                ids_ = run_ids[0]
                if ids_:
                    ids = sorted(ids_)
                    cats = sorted({notes_meta[i]['cat'] for i in ids})
                    sev = max(notes_meta[i]['severity'] for i in ids)
                    out.append(f'<mark class="hl {" ".join("c-" + c for c in cats)} sev{sev}" data-ids="{" ".join(ids)}">{txt}</mark>')
                else:
                    out.append(txt)
            for oi in range(len(tok)):
                ids = (frozenset(self.ann[ci]), self.strike.get(ci))
                if ids != run_ids:
                    flush(); run = []; run_ids = ids
                run.append(tok[oi])
                if ci in self.after or ci in self.fixes:
                    flush(); run = []
                    for nid, ftxt in self.fixes.get(ci, []):
                        out.append(f'<ins class="rlfix" data-id="{nid}" title="Correction: click for the explanation">{html.escape(ftxt)}</ins>')
                    for nid in self.after.get(ci, []):
                        n = notes_meta[nid]
                        w = n.get('wrong_in', 'none')
                        out.append(f'<a class="nref c-{n["cat"]} w-{w}" href="#note-{nid}" data-id="{nid}" title="{html.escape(n.get("vl",""))}">{n["num"]}</a>')
                ci += 1
            flush()
        return ''.join(out)

# ---------------------------------------------------------------- build
def main():
    en_secs, en_fns = parse_en()
    ar_secs, ar_fns, ar_fnsec = parse_ar()
    notes = json.load(open(P('ann', 'final.json'), encoding='utf-8'))
    verdicts = json.load(open(P('ann', 'sections_final.json'), encoding='utf-8'))
    gloss = json.load(open(P('ann', 'cmp_glossary.json'), encoding='utf-8'))
    reftab = json.load(open(P('ann', 'ref_table.json'), encoding='utf-8'))
    en_sign = json.load(open(P('en_sign.json'), encoding='utf-8'))
    en_secs['signatories'] = [dict(page=30, t=f'\x02b\x03{a}. {html.unescape(b)}\x02/b\x03 · {re.sub("<[^>]+>", "", c)}') for a, b, c in en_sign]
    en_secs['signatories'].insert(0, dict(page=30, t='List of Signatories (in alphabetical order)', h=True))
    for p in ar_secs.get('signatories', []):
        if not p.get('h'): p['t'] = re.sub(r'^\s*([^|]+?)\s*\|\s*', '\x02b\x03\\1\x02/b\x03 · ', p['t'])
    WI = json.load(open(P('ann', 'wrong_in.json'), encoding='utf-8'))
    for n in notes:
        w = WI.get(n['id'], {})
        n['wrong_in'] = w.get('wrong_in', 'none'); n['verdict_line'] = w.get('verdict_line', ''); n['basis'] = w.get('basis', '')
        n['redline'] = w.get('redline', [])

    # paragraphs per section/lang; footnotes are paragraphs too
    paras = {}  # (lang, sec) -> list of (kind, key, Para)
    en_fn_sec = {}
    for sec, ps in en_secs.items():
        for p in ps:
            for m in re.finditer(r'\x04en:(\d+)\x05', p['t']): en_fn_sec.setdefault(m[1], sec)
    for sec in ORDER:
        L = []
        for i, p in enumerate(en_secs.get(sec, [])): L.append(('p', i, Para(p['t'], 'en')))
        for k, v in en_fns.items():
            if en_fn_sec.get(k) == sec: L.append(('fn', k, Para(v, 'en')))
        paras[('en', sec)] = L
        L = []
        for i, p in enumerate(ar_secs.get(sec, [])): L.append(('p', i, Para(p['t'], 'ar')))
        if sec == ORDER[0]:
            for s2, ps in ar_secs.items():
                for p in ps:
                    for m in re.finditer(r'\x04ar:([^\x05]+)\x05', p['t']): ar_fnsec[m[1]] = s2
        for k, v in ar_fns.items():
            if ar_fnsec.get(k) == sec: L.append(('fn', k, Para(v, 'ar')))
        paras[('ar', sec)] = L

    # order notes by section then by first match position
    secpos = {s: i for i, s in enumerate(ORDER)}
    misses = []
    placed = []
    for n in notes:
        n.setdefault('severity', 1)
        if n['cat'] not in CATKEYS: print('bad cat', n['id'], n['cat']); n['cat'] = 'context'
        n['hits'] = {'en': [], 'ar': []}
        for lang in ('en', 'ar'):
            for s in n.get(lang) or []:
                found = None
                cands = [n['section']] + [x for x in ORDER if x != n['section']]
                for sec in cands:
                    for kind, key, para in paras[(lang, sec)]:
                        r = para.find(s)
                        if r: found = (sec, kind, key, para, r); break
                    if found: break
                if not found: misses.append((n['id'], lang, s)); continue
                n['hits'][lang].append(found)
        first = None; firstsec = None
        for lang in ('en', 'ar'):
            for (sec, kind, key, para, r) in n['hits'][lang]:
                k = (secpos[sec], 0 if kind == 'p' else 1, key if isinstance(key, int) else 999, r[0])
                if first is None or k < first: first = k; firstsec = sec
        n['_sort'] = first or (secpos.get(n['section'], 99), 9, 999, 0)
        # B-5: a note is shown in the section of the hit that fixes its number, so numbers run in order on the page
        n['home'] = firstsec or n['section']
    notes.sort(key=lambda n: n['_sort'])
    meta = {}
    for i, n in enumerate(notes, 1):
        n['num'] = i
        meta[n['id']] = dict(cat=n['cat'], severity=n['severity'], num=i, wrong_in=n['wrong_in'], vl=n['verdict_line'])
    _numof = {n['id']: n['num'] for n in notes}
    for n in notes:
        n['body'] = resolve_note_refs(n['body'], _numof)
        n['basis'] = NOTE_TOKEN.sub(lambda m: f"note {_numof.get(m[1], '')}", n['basis'] or '')
        n['verdict_line'] = NOTE_TOKEN.sub(lambda m: f"note {_numof.get(m[1], '')}", n['verdict_line'] or '')
    for n in notes:
        for lang in ('en', 'ar'):
            for j, (sec, kind, key, para, (a, b)) in enumerate(n['hits'][lang]):
                for c in range(a, b + 1): para.ann[c].add(n['id'])
                if j == len(n['hits'][lang]) - 1 or True:
                    pass
            # note marker after the last span in each paragraph group: put after every span's end
            for (sec, kind, key, para, (a, b)) in n['hits'][lang]:
                para.after[b].append(n['id'])
    for n in notes:
        for rl in n['redline']:
            lang = rl['lang']; occ = rl.get('occurrence', 1)
            homes = [h[0] for h in n['hits'][lang]] + [n['section']]
            cands = list(dict.fromkeys(homes + ORDER))
            done = 0
            for sec in cands:
                for kind, key, para in paras[(lang, sec)]:
                    for (a, b) in para.find_all(rl['strike']):
                        if any(c in para.strike for c in range(a, b + 1)): continue
                        for c in range(a, b + 1): para.strike[c] = n['id']
                        para.fixes[b].append((n['id'], rl['fix'])); done += 1
                        if occ != 'all': break
                    if done and occ != 'all': break
                if done and occ != 'all': break
            if not done: misses.append((n['id'], 'redline-' + lang, rl['strike']))
    if misses:
        print(f'{len(misses)} unmatched spans:')
        for m in misses: print('  ', m)

    def fn_render_en(tok):
        _, k = tok.split(':'); return f'<sup class="lfn"><a href="#en-fn-{k}" id="en-fnr-{k}">{k}</a></sup>'
    def fn_render_ar(tok):
        _, k = tok.split(':'); n = k.split('-')[1]
        return f'<sup class="lfn"><a href="#ar-fn-{k}" id="ar-fnr-{k}">{n}</a></sup>'
    AR_DIG = str.maketrans('0123456789', '٠١٢٣٤٥٦٧٨٩')

    def sec_titles(sec):
        if sec in SPECIAL_TITLES: return SPECIAL_TITLES[sec]
        num = sec[1:]
        def grab(lang):
            ps = en_secs.get(sec) if lang == 'en' else ar_secs.get(sec)
            if not ps: return ''
            t = ps[0]['t']
            t = re.sub(r'\x04[^\x05]*\x05', '', t)
            # title = text up to first ':' or '.' after number, stripped of markup
            plain = re.sub(r'\x02[^\x03]*\x03', '', t)
            m = re.match(r'\s*[\d٠-٩]+\s*\.\s*([^:.]+)', plain)
            return (m[1] if m else plain[:60]).strip()
        return grab('en'), grab('ar')

    # ------------------------------------------------ render sections
    out = []
    toc = []
    notes_by_home = collections.defaultdict(list)
    for n in notes: notes_by_home[n['home']].append(n)
    for sec in ORDER:
        te, ta = sec_titles(sec)
        num = sec[1:] if re.fullmatch(r's\d+', sec) else ''
        nn = notes_by_home.get(sec, [])
        cats = collections.Counter(n['cat'] for n in nn)
        toc.append((sec, num, te, len(nn), cats))
        out.append(f'<section class="lsec" id="sec-{sec}" data-sec="{sec}">')
        out.append('<header class="sec-head">')
        out.append(f'<h2><span class="secnum">{("§" + num) if num else ""}</span> <span class="t-en">{html.escape(te)}</span> <span class="t-ar" lang="ar" dir="rtl">{html.escape(ta)}</span></h2>')
        v = verdicts.get(sec, '')
        if v:
            out.append(f'<div class="verdict"><span class="vlabel">Our reading</span> {html.escape(v)}</div>')
        if sec == 'summary':
            out.append('<div class="placement">In the English the executive summary opens the letter. In the Arabic it stands at the very end, after the report of ʿAlī and before the signatories. It is shown here beside the English for comparison.</div>')
        out.append('</header>')
        out.append('<div class="cols">')
        for lang in ('en', 'ar'):
            attrs = 'lang="en" dir="ltr"' if lang == 'en' else 'lang="ar" dir="rtl"'
            out.append(f'<div class="col col-{lang}" {attrs}>')
            fr = fn_render_en if lang == 'en' else fn_render_ar
            body = [(k, key, p) for k, key, p in paras[(lang, sec)] if k == 'p']
            fnl = [(k, key, p) for k, key, p in paras[(lang, sec)] if k == 'fn']
            src = en_secs.get(sec, []) if lang == 'en' else ar_secs.get(sec, [])
            lastpage = None
            for _, i, p in body:
                pg = src[i]['page']
                pgm = ''
                if pg != lastpage:
                    lbl = f'p. {pg}' if lang == 'en' else f'ص {str(pg).translate(AR_DIG)}'
                    pgm = f'<span class="pg" title="PDF page {pg}">{lbl}</span>'
                    lastpage = pg
                cls = 'h' if src[i].get('h') else 'p'
                tag = 'h3' if cls == 'h' else 'p'
                out.append(f'<{tag} class="lp">{pgm}{p.render(meta, fr)}</{tag}>')
            if not body:
                out.append('<p class="empty">Not present in this version.</p>')
            if fnl:
                lab = "The letter's own footnotes" if lang == 'en' else 'حواشي الرسالة'
                out.append(f'<details class="lfns" open><summary>{lab} ({len(fnl)})</summary><ol class="lfnlist">')
                for _, key, p in fnl:
                    shown = key if lang == 'en' else key.split('-')[1]
                    pid = f'{lang}-fn-{key}'
                    out.append(f'<li id="{pid}"><a class="fnback" href="#{lang}-fnr-{key}">{shown if lang=="en" else shown.translate(AR_DIG)}</a> {p.render(meta, fr)}</li>')
                out.append('</ol></details>')
            out.append('</div>')
        out.append('</div>')
        if nn:
            out.append(f'<div class="secnotes"><h3 class="nh">Notes on this section <span class="cnt">{len(nn)}</span></h3><ol class="notes">')
            for n in nn:
                out.append(render_note(n))
            out.append('</ol></div>')
        out.append('</section>')

    # notes data for JS panel
    js_notes = {n['id']: dict(num=n['num'], cat=n['cat'], sev=n['severity'], title=n['title'], sec=n['home'], w=n['wrong_in']) for n in notes}

    # ------------------------------------------------ appendices
    app = []
    # signatories
    ar_sig = []
    for p in ar_secs.get('signatories', []):
        if p.get('h'): continue
        raw = re.sub(r'\x02[^\x03]*\x03', '', p['t'])
        m = re.match(r'\s*([٠-٩\d]+)\s*\.\s*(.*)', raw)
        if m:
            name, _, title = m[2].partition(' · '); ar_sig.append((m[1], name.strip(), title.strip()))
    EX = json.load(open(P('ann', 'extras.json'), encoding='utf-8'))
    E = lambda x: html.escape(str(x or ''))
    def LK(x, links):
        t = E(x)
        for l in links or []:
            et = html.escape(l['text'])
            if et in t and 'href="' + l['url'] not in t:
                t = t.replace(et, f'<a class="bk" href="{html.escape(l["url"])}" target="_blank" rel="noopener">{et}</a>', 1)
        return t
    def link(u, t='source'):
        return f'<a href="{html.escape(u)}" rel="noopener">{t}</a>' if u else ''
    # signatory ranking
    sg = EX['sig']; arm = {int(k): v for k, v in (sg.get('ar_match') or {}).items()}
    ar_by_no = {}
    for no, name, title in ar_sig:
        try: ar_by_no[int(no.translate(str.maketrans('٠١٢٣٤٥٦٧٨٩', '0123456789')))] = name
        except ValueError: pass
    rows = sorted(sg['signatories'], key=lambda x: (x.get('rank') or 999, x['en_no']))
    app.append('<section class="app" id="app-ranking" data-sec="app-ranking"><h2>The signatories against the letter\'s own standard <span class="sub">The Arabic summary makes "the conditions of ijtihad" the bar for giving a fatwa. "Not shown" means no source found shows that the person meets those conditions; it is not a judgement on anyone\'s learning.</span></h2>')
    app.append(f'<div class="prose">{sg.get("summary_html","")}</div>')
    app.append('<div class="filterrow"><input type="search" id="sigq" placeholder="Filter by name, training or verdict" aria-label="Filter signatories"></div>')
    app.append('<div class="tablewrap"><table class="reftab sigtab"><thead><tr><th>Rank</th><th>Signatory (EN no. / AR name)</th><th>Training</th><th>Meets the bar</th><th>Verdict</th><th></th></tr></thead><tbody>')
    for x in rows:
        arn = ar_by_no.get(arm.get(x['en_no'])) or ''
        mb = {'no': 'not shown', 'unknown': 'unknown', 'yes': 'yes', 'arguably': 'arguably'}.get(x.get('meets_bar'), E(x.get('meets_bar')))
        app.append(f'<tr><td>{E(x.get("rank") or "–")}</td><td><b>{E(x["name"])}</b> <span class="muted">EN {x["en_no"]}</span><br><span lang="ar" dir="rtl" class="gar">{E(arn)}</span></td><td>{E(x.get("training"))}<br><span class="muted">{E(x.get("tier"))}</span></td><td class="mb mb-{E(x.get("meets_bar"))}">{mb}</td><td>{E(x.get("verdict"))}</td><td>{link(x.get("source_url"))}</td></tr>')
    app.append('</tbody></table></div>')
    if sg.get('method_audit'):
        app.append('<h3>Do the leading signatories keep to their own letter?</h3><dl class="gloss">')
        for m in sg['method_audit']:
            app.append(f'<div class="gi"><dt>{E(m["name"])} <span class="gen">EN {E(m["en_no"])}</span></dt><dd>{E(m["finding"])}</dd></div>')
        app.append('</dl>')
    if sg.get('baghdadi_html'):
        app.append(f'<h3>Al-Baghdadi by the same books</h3><div class="prose">{sg["baghdadi_html"]}</div>')
    app.append('</section>')
    app.append('<section class="app" id="app-arabic" data-sec="app-arabic"><h2>Mastery of Arabic <span class="sub">The letter\'s summary point 2, applied to its own signatories</span></h2>' + open(os.path.join(HERE, 'ann/app_arabic.html')).read() + '</section>')
    # critics, silent, on record
    rc = EX['rec3']
    app.append('<section class="app" id="app-critics" data-sec="app-critics"><h2>Who objected, who stayed silent, and who contradicted the letter on record</h2>')
    app.append(f'<div class="prose">{rc.get("summary_html","")}</div>')
    onr = [n for n in notes if n['cat'] == 'onrecord']
    if onr:
        app.append('<h3>Senior scholars on record against the letter\'s claims</h3><ul class="onr">' + ''.join(f'<li><a href="#note-{n["id"]}" class="nlink" data-id="{n["id"]}">{n["num"]}. {E(n["title"])}</a></li>' for n in onr) + '</ul>')
    if rc.get('conclusion_html'): app.append(f'<div class="prose">{rc["conclusion_html"]}</div>')
    if rc.get('refused'): app.append(f'<h3>Asked to sign and refused</h3><p>{E(rc["refused"])}</p>')
    if rc.get('later_signers'): app.append(f'<h3>Later signatories</h3><p>{E(rc["later_signers"])}</p>')
    app.append('<h3>Open critics of the letter</h3><div class="tablewrap"><table class="reftab"><thead><tr><th>Critic</th><th>Tier</th><th>Position</th><th>What they said</th><th>Date</th><th></th></tr></thead><tbody>')
    for c in rc.get('critics', []):
        app.append(f'<tr><td><b>{E(c["name"])}</b></td><td>{E(c.get("rank_tier"))}</td><td>{E(c.get("position"))}</td><td>{E(c.get("what_they_said"))}</td><td>{E(c.get("date"))}</td><td>{link(c.get("source_url"))}</td></tr>')
    app.append('</tbody></table></div>')
    app.append('<h3>Senior scholars of 2014 who did not sign</h3><div class="tablewrap"><table class="reftab"><thead><tr><th>Scholar</th><th>Office in 2014</th><th>Tier</th><th>Note</th><th></th></tr></thead><tbody>')
    for c in rc.get('silent', []):
        app.append(f'<tr><td><b>{E(c["name"])}</b></td><td>{E(c.get("office_2014"))}</td><td>{E(c.get("tier"))}</td><td>{LK(c.get("note"), c.get("links"))}</td><td>{link(c.get("source_url"))}</td></tr>')
    app.append('</tbody></table></div></section>')
    # origins
    ot = list(EX['ef'].get('origins_table', []))
    for r_ in EX['late'].get('origins_table_add', []):
        if 'field' in r_:
            for o in ot:
                if o['claim'] == r_['claim']:
                    o[r_['field']] = r_['new_value']
                    if r_.get('links'): o['links'] = list(o.get('links', [])) + r_['links']
        else: ot.append(r_)
    app.append('<section class="app" id="app-origins" data-sec="app-origins"><h2>Where the claims come from</h2>')
    app.append(f'<div class="prose">{EX["ef"].get("origins_summary","")}</div>')
    app.append('<div class="tablewrap"><table class="reftab"><thead><tr><th>Claim in the letter</th><th>Where</th><th>Earliest source found</th><th>Who spread it</th></tr></thead><tbody>')
    for o in ot:
        lk = o.get('links', [])
        app.append(f'<tr><td>{LK(o.get("claim"), lk)}</td><td>{E(o.get("letter_section"))}</td><td>{LK(o.get("earliest_source"), lk)}</td><td>{LK(o.get("who_spread_it"), lk)}</td></tr>')
    app.append('</tbody></table></div></section>')
    app.append('<section class="app" id="app-ibnashur" data-sec="app-ibnashur"><h2>Ibn ʿĀshūr and the date of 2:256 <span class="sub">His standing in the tradition, and what became of his reading</span></h2>' + open(os.path.join(HERE, 'ann/app_ibnashur.html')).read() + '</section>')
    # glossary
    app.append('<section class="app" id="app-glossary" data-sec="app-glossary"><h2>Glossary</h2><dl class="gloss">')
    for g in sorted(gloss, key=lambda g: g['translit'].lower().lstrip("'ʿʾ").replace('al-', '')):
        app.append(f'<div class="gi"><dt><span class="gar" lang="ar" dir="rtl">{html.escape(g["term_ar"])}</span> <i>{html.escape(g["translit"])}</i> <span class="gen">{html.escape(g["en"])}</span></dt><dd>{html.escape(g["def"])}</dd></div>')
    app.append('</dl></section>')
    # citation table
    cnt = collections.Counter(r['status'] for r in reftab)
    app.append(f'<section class="app" id="app-citations" data-sec="app-citations"><h2>Citation check <span class="sub">{len(reftab)} references in the letter: {cnt["ok"]} correct, {cnt["wrong"]} wrong, {cnt["unchecked"]} not reached</span></h2>')
    app.append('<div class="filterrow"><label><input type="checkbox" class="rt-f" value="ok" checked> correct</label> <label><input type="checkbox" class="rt-f" value="wrong" checked> wrong</label> <label><input type="checkbox" class="rt-f" value="unchecked" checked> not reached</label></div>')
    app.append('<div class="tablewrap"><table class="reftab"><thead><tr><th>Where</th><th>Cited as</th><th>Result</th><th>Note</th></tr></thead><tbody>')
    numof = {n['id']: n['num'] for n in notes}
    def refnote(t, links=None):
        t = html.escape(t)
        for l in links or []:
            et = html.escape(l['text'])
            if et in t:
                t = t.replace(et, f'<a class="bk" href="{html.escape(l["url"])}" target="_blank" rel="noopener">{et}</a>', 1)
        def rep(m):
            k = m[1].rstrip('.;,')
            return f'(<a href="#note-{k}">note {numof[k]}</a>)' if k in numof else ''
        t = re.sub(r'\s*\(?(?:see )?[Ii]tems? ((?:ref|cmp|aud|sira|cq|rd|ef|late|rec|sig|asb|r4)-[\w-]+)\)?\.?', lambda m: ' ' + rep(m), t)
        return t.strip()
    order = {'wrong': 0, 'unchecked': 2, 'ok': 1}
    for r in sorted(reftab, key=lambda r: order.get(r['status'], 3)):
        app.append(f'<tr class="st-{r["status"]}"><td>{html.escape(r["where"])}</td><td>{(LK(r["cited"], r.get("links")) if r.get("links") else (f'<a class="bk" href="{html.escape(r["url"])}" target="_blank" rel="noopener">{html.escape(r["cited"])}</a>' if r.get("url") else html.escape(r["cited"])))}</td><td><span class="st">{ {"ok":"correct","wrong":"wrong","unchecked":"not reached"}.get(r["status"], r["status"]) }</span></td><td>{refnote(r.get("note",""), r.get("note_links"))}</td></tr>')
    app.append('</tbody></table></div></section>')

    # ------------------------------------------------ toc + legend + stats
    catcount = collections.Counter(n['cat'] for n in notes)
    wcount = collections.Counter(n['wrong_in'] for n in notes)
    legend = ''.join(f'<label class="lg c-{k}" title="{html.escape(d)}"><input type="checkbox" data-cat="{k}" checked><span class="sw"></span>{html.escape(l)} <span class="cnt">{catcount.get(k,0)}</span></label>' for k, l, d in CATS)
    tochtml = []
    for sec, num, te, nnum, cats in toc:
        dots = ''.join(f'<i class="dot c-{c}"></i>' for c in CATKEYS if cats.get(c))
        tochtml.append(f'<li><a href="#sec-{sec}" data-sec="{sec}"><span class="tn">{("§" + num) if num else ""}</span><span class="tt">{html.escape(te)}</span><span class="tc">{nnum or ""}</span></a></li>')
    tochtml.append('<li class="tocsep"></li>')
    for aid, lab in (('app-ranking', 'Signatories ranked'), ('app-arabic', 'Mastery of Arabic'), ('app-critics', 'Critics and scholars on record'), ('app-origins', 'Where the claims come from'), ('app-ibnashur', 'Ibn ʿĀshūr and 2:256'), ('app-glossary', 'Glossary'), ('app-citations', 'Citation check'), ('app-method', 'Method and sources')):
        tochtml.append(f'<li><a href="#{aid}" data-sec="{aid}"><span class="tn"></span><span class="tt">{lab}</span><span class="tc"></span></a></li>')

    tpl = open(P('template.html'), encoding='utf-8').read()
    page = (tpl.replace('/*FONTS*/', open(P('fonts', 'inline.css'), encoding='utf-8').read())
               .replace('<!--LEGEND-->', legend)
               .replace('<!--WLEGEND-->', ''.join(f'<label class="lg wl w-{k}"><input type="checkbox" data-w="{k}" checked><span class="sw"></span>{l} <span class="cnt">{wcount.get(k,0)}</span></label>' for k, l in (('both','Wrong in both versions'),('en','English only'),('ar','Arabic only'),('none','No error in either (difference, credit, background)'))))
               .replace('<!--TOC-->', ''.join(tochtml))
               .replace('<!--SECTIONS-->', '\n'.join(out))
               .replace('<!--APPENDICES-->', '\n'.join(app))
               .replace('<!--NNOTES-->', str(len(notes)))
               .replace('/*NOTES_JSON*/null', json.dumps(js_notes, ensure_ascii=False)))
    os.makedirs(P('dist'), exist_ok=True)
    fn = P('dist', 'letter-to-baghdadi-annotated.html')
    open(fn, 'w', encoding='utf-8').write(page)
    print('wrote', fn, len(page) // 1024, 'KB;', len(notes), 'notes;', dict(catcount), dict(wcount))

WLAB = {'both': '✗ Wrong in both versions', 'en': '✗ Wrong in the English only', 'ar': '✗ Wrong in the Arabic only', 'none': ''}

SRC_A = re.compile(r'<a\s+href="(https?://[^"]+)"[^>]*>(.*?)</a>', re.S)
URL_RE = re.compile(r'https?://[^\s<>"]+[^\s<>".,;:)]')

def render_src(s):
    # B-1: Sources entries carry plain <a href="https://...">label</a> links. Render those links;
    # escape everything else, and turn a bare URL into a link.
    out, pos = [], 0
    def plain(t):
        t = html.unescape(t)
        res, p = [], 0
        for m in URL_RE.finditer(t):
            res.append(html.escape(t[p:m.start()], quote=False))
            res.append(f'<a class="bk" href="{html.escape(m[0])}" target="_blank" rel="noopener">{html.escape(m[0], quote=False)}</a>')
            p = m.end()
        res.append(html.escape(t[p:], quote=False))
        return ''.join(res)
    for m in SRC_A.finditer(s):
        out.append(plain(s[pos:m.start()]))
        label = html.escape(html.unescape(re.sub(r'<[^>]+>', '', m[2])), quote=False)
        out.append(f'<a class="bk" href="{html.escape(html.unescape(m[1]))}" target="_blank" rel="noopener">{label}</a>')
        pos = m.end()
    out.append(plain(s[pos:]))
    return ''.join(out)

NOTE_TOKEN = re.compile(r'\{\{note:([\w-]+)\}\}')

def resolve_note_refs(t, numof):
    # {{note:<id>}} in a note body becomes a link that shows the note's current number
    def rep(m):
        k = m[1]
        if k not in numof:
            print('unknown note reference', k); return 'the note'
        return f'<a href="#note-{k}" class="nlink" data-id="{k}">note {numof[k]}</a>'
    return NOTE_TOKEN.sub(rep, t)


HAD = None
def hadith_block(nid):
    global HAD
    if HAD is None:
        try: HAD = json.load(open(P('ann', 'hadith.json'), encoding='utf-8'))
        except FileNotFoundError: HAD = {}
    items = [v for k, v in sorted(HAD.items(), key=lambda kv: (kv[0].split(':')[0], int(kv[0].split(':')[1]) if kv[0].split(':')[1].isdigit() else 0)) if nid in v.get('notes', [])]
    if not items: return ''
    E = lambda t: html.escape(t or '', quote=False)
    A = lambda t: f'<span lang=ar dir=rtl>\u00ab{E(t)}\u00bb</span>' if t else ''
    L = lambda u, t: f'<a class="bk" href="{html.escape(u)}" target="_blank" rel="noopener">{E(t)}</a>' if u and u.startswith('http') else E(t)
    BEARS = {'supports': 'supports the note', 'qualifies': 'adds a limit', 'against': 'against the note'}
    lis = []
    for v in items:
        c, num = v['key'].split(':', 1)
        head = L(v.get('collection_link'), f'{c} {num}') + (f' <span class="hcn">({E(v.get("numbering"))})</span>' if v.get('numbering') else '')
        b = v.get('bab') or {}
        bab = f'<div><i>Chapter:</i> {A(b.get("ar"))} {("(" + E(b.get("by")) + ")") if b.get("by") else ""}</div>' if b.get('ar') else ''
        r = v.get('remark') or {}
        if r.get('ar'):
            rem = f'<div><i>Collector\'s remark:</i> {L(r.get("link"), "") if False else ""}{A(r["ar"])}' + (f' (\u2018{E(r.get("en"))}\u2019)' if r.get('en') else '') + (f' {L(r.get("link"), "page")}' if r.get('link') else '') + '</div>'
        else:
            rem = '<div><i>Collector\'s remark:</i> none</div>'
        com = ''
        for m in v.get('commentary') or []:
            tag = BEARS.get(m.get('bears'), '')
            com += (f'<div class="hcc"><i>Commentary:</i> {L(m.get("link"), (m.get("work") or "") + " " + (m.get("vol_page") or ""))}: {A(m.get("ar"))}'
                    + (f' (\u2018{E(m.get("en"))}\u2019)' if m.get('en') else '')
                    + (f' <span class="hcb hcb-{E(m.get("bears"))}">{tag}</span>' if tag else '')
                    + (f' {E(m.get("why"))}' if m.get('bears') in ('qualifies', 'against') and m.get('why') else '') + '</div>')
        lis.append(f'<li><b>{head}</b>{bab}{rem}{com}</li>')
    return f'<details class="srcs hc"><summary>Hadith: chapter and commentary ({len(items)})</summary><ul>{"".join(lis)}</ul></details>'

def render_note(n):
    srcs = ''.join(f'<li>{render_src(s)}</li>' for s in n.get('sources') or [])
    label = dict((k, l) for k, l, _ in CATS)[n['cat']]
    sev = {3: 'central', 2: 'significant', 1: 'minor'}.get(n['severity'], '')
    jump = []
    if n['hits']['en']: jump.append(f'<button class="jump" data-id="{n["id"]}" data-lang="en">Show in English</button>')
    if n['hits']['ar']: jump.append(f'<button class="jump" data-id="{n["id"]}" data-lang="ar">Show in Arabic</button>')
    return (f'<li class="note c-{n["cat"]}" id="note-{n["id"]}" data-id="{n["id"]}" value="{n["num"]}">'
            f'<div class="nhead"><span class="nnum">{n["num"]}</span><span class="chip c-{n["cat"]}">{label}</span>'
            f'<span class="sev sev{n["severity"]}" title="Weight of this point in the letter\'s argument">{sev}</span>'
            + (f'<span class="wchip w-{n["wrong_in"]}">{WLAB[n["wrong_in"]]}</span>' if n['wrong_in'] != 'none' else '')
            + f'<h4>{html.escape(n["title"])}</h4></div>'
            + (f'<div class="wline w-{n["wrong_in"]}"><b>{html.escape(n["verdict_line"])}</b>' + (f' <span class="basis">{html.escape(n["basis"])}</span>' if n['basis'] else '') + '</div>' if n['verdict_line'] else '')
            + f'<div class="nbody">{n["body"]}</div>'
            + (f'<details class="srcs"><summary>Sources</summary><ul>{srcs}</ul></details>' if srcs else '')
            + hadith_block(n['id'])
            + f'<div class="nfoot">{"".join(jump)}</div></li>')

if __name__ == '__main__':
    main()
