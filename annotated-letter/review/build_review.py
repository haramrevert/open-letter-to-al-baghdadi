#!/usr/bin/env python3
"""Build the review page: the letter side by side (EN/AR) with every comment linked to its text span.
Comments: refutation notes, section verdicts, proposed changes (C-), consistency fixes (K-), redline fixes (R-),
build fixes (B-), minor changes (M-), missing points (P-). Each gets a decision (accept / reject / later) in the browser.
Run: python3 build_review.py  ->  out/letter-review.html
"""
import json, re, html, os, sys, glob, collections
import markdown

SRC = '/mnt/project-files/annotated-letter/source'
FC = '/mnt/project-files/refutation-factcheck'
W = FC + '/work'
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, SRC)
import build as B  # parse_en, parse_ar, Para, ORDER, CATS, SPECIAL_TITLES, norm helpers

E = lambda x: html.escape(str(x if x is not None else ''), quote=True)
MD = lambda t: markdown.markdown(t or '', extensions=['tables'])

def plain(t):
    return re.sub(r'\x02[^\x03]*\x03|\x04[^\x05]*\x05', '', t)

def main():
    en_secs, en_fns = B.parse_en()
    ar_secs, ar_fns, ar_fnsec = B.parse_ar()
    notes = json.load(open(f'{SRC}/ann/final.json', encoding='utf-8'))
    verdicts = json.load(open(f'{SRC}/ann/sections_final.json', encoding='utf-8'))
    WI = json.load(open(f'{SRC}/ann/wrong_in.json', encoding='utf-8'))
    en_sign = json.load(open(f'{SRC}/en_sign.json', encoding='utf-8'))
    en_secs['signatories'] = [dict(page=30, t=f'{a}. {html.unescape(b)} · {re.sub("<[^>]+>", "", c)}') for a, b, c in en_sign]
    en_secs['signatories'].insert(0, dict(page=30, t='List of Signatories (in alphabetical order)', h=True))

    # ---------------- paragraphs
    paras = {}  # (lang, sec) -> [(pid, kind, key, Para, page, is_head)]
    en_fn_sec = {}
    for sec, ps in en_secs.items():
        for p in ps:
            for m in re.finditer(r'\x04en:(\d+)\x05', p['t']): en_fn_sec.setdefault(m[1], sec)
    for s2, ps in ar_secs.items():
        for p in ps:
            for m in re.finditer(r'\x04ar:([^\x05]+)\x05', p['t']): ar_fnsec.setdefault(m[1], s2)
    PID = {}
    for sec in B.ORDER:
        for lang, secs, fns, fsec in (('en', en_secs, en_fns, en_fn_sec), ('ar', ar_secs, ar_fns, ar_fnsec)):
            L = []
            for i, p in enumerate(secs.get(sec, [])):
                pid = f'{lang}-{sec}-p{i}'
                L.append((pid, 'p', i, B.Para(p['t'], lang), p['page'], bool(p.get('h'))))
            for k, v in fns.items():
                if fsec.get(k) == sec:
                    L.append((f'{lang}-{sec}-fn{k}', 'fn', k, B.Para(v, lang), None, False))
            paras[(lang, sec)] = L
            for t in L: PID[t[0]] = t

    # ---------------- units
    units = {}  # uid -> dict(kind, sec, ranges={lang:[(pid,a,b)]}, comments=[])
    def unit(uid, **kw):
        if uid not in units: units[uid] = dict(uid=uid, comments=[], ranges={'en': [], 'ar': []}, **kw)
        return units[uid]
    for sec in B.ORDER:
        u = unit(f'S-{sec}', kind='section', sec=sec)
        for lang in ('en', 'ar'):
            for (pid, kind, key, para, pg, hd) in paras[(lang, sec)]:
                if para.text: u['ranges'][lang].append((pid, 0, len(para.text) - 1))
        # paragraph units, aligned by index of non-heading body paragraphs when counts match
        body = {lang: [t for t in paras[(lang, sec)] if t[1] == 'p' and not t[5] and t[3].text.strip()] for lang in ('en', 'ar')}
        aligned = len(body['en']) == len(body['ar']) and len(body['en']) > 1
        for lang in ('en', 'ar'):
            for j, (pid, kind, key, para, pg, hd) in enumerate([t for t in paras[(lang, sec)] if t[3].text.strip()]):
                if len(paras[(lang, sec)]) < 2: continue
                if aligned and kind == 'p' and not hd:
                    jj = [t[0] for t in body[lang]].index(pid)
                    uid = f'P-{sec}-{jj}'
                else:
                    uid = f'P-{pid}'
                u = unit(uid, kind='paragraph', sec=sec)
                u['ranges'][lang].append((pid, 0, len(para.text) - 1))

    # note units
    misses = []
    note_unit = {}
    keymap = {}
    for n in notes:
        hits = []
        for lang in ('en', 'ar'):
            for s in n.get(lang) or []:
                found = None
                cands = [n['section']] + [x for x in B.ORDER if x != n['section']]
                for sec in cands:
                    for (pid, kind, key, para, pg, hd) in paras[(lang, sec)]:
                        r = para.find(s)
                        if r: found = (lang, pid, r[0], r[1]); break
                    if found: break
                if found: hits.append(found)
                else: misses.append((n['id'], lang, s[:50]))
        if not hits:
            note_unit[n['id']] = f'S-{n["section"]}'; continue
        k = tuple(sorted(hits))
        if k not in keymap:
            uid = f'N-{len(keymap) + 1}'
            keymap[k] = uid
            u = unit(uid, kind='span', sec=n['section'])
            for (lang, pid, a, b) in k: u['ranges'][lang].append((pid, a, b))
        note_unit[n['id']] = keymap[k]
    print('unmatched note spans:', len(misses))

    # ---------------- comments
    comments = {}
    def add(cid, uid, **kw):
        c = comments.get(cid)
        if not c:
            c = dict(id=cid, **kw); comments[cid] = c; c['units'] = []
        if uid and uid not in c['units']:
            c['units'].append(uid); units[uid]['comments'].append(cid)
        return c
    CATL = {k: l for k, l, _ in B.CATS}
    WLAB = {'both': 'Wrong in both versions', 'en': 'Wrong in the English only', 'ar': 'Wrong in the Arabic only'}
    notes_by_id = {n['id']: n for n in notes}
    num = {}
    for i, n in enumerate(notes, 1):
        w = WI.get(n['id'], {})
        srcs = ''.join(f'<li>{s}</li>' for s in n.get('sources') or [])
        body = ''
        if w.get('verdict_line'):
            body += f'<p class="wl"><b>{E(w["verdict_line"])}</b> {E(w.get("basis", ""))}</p>'
        body += n['body']
        if srcs: body += f'<details><summary>Sources</summary><ul>{srcs}</ul></details>'
        tags = [CATL.get(n['cat'], n['cat'])]
        if w.get('wrong_in') in WLAB: tags.append(WLAB[w['wrong_in']])
        add(f'N:{n["id"]}', note_unit[n['id']], type='note', title=n['title'], sev=n.get('severity', 1), tags=tags, html=body, ref=n['id'])
    for sec, v in verdicts.items():
        if v and f'S-{sec}' in units:
            add(f'V:{sec}', f'S-{sec}', type='verdict', title=f'Section verdict', sev=2, tags=['Our reading'], html=f'<p>{E(v)}</p>', ref=sec)

    items = {x['id']: x for x in json.load(open(f'{W}/01-items.json', encoding='utf-8'))}
    loc_note = {}
    for iid, x in items.items():
        m = re.match(r'note \d+ \(([^)]+)\)', x['location'])
        if m: loc_note[iid] = ('note', m[1])
        else:
            m = re.match(r'section-verdict:(\S+)', x['location'])
            loc_note[iid] = ('sec', m[1]) if m else ('gen', x['location'].split(' ')[0])
    def uid_for_items(ids):
        out = []
        for i in ids:
            t, v = loc_note.get(i, ('gen', 'other'))
            if t == 'note' and v in note_unit: out.append(note_unit[v])
            elif t == 'sec' and f'S-{v}' in units: out.append(f'S-{v}')
        return list(dict.fromkeys(out))
    def gen_group(ids):
        for i in ids:
            t, v = loc_note.get(i, ('gen', 'other'))
            if t == 'gen': return v
        return 'other'

    # proposed changes C-
    pc = open(f'{FC}/proposed-changes.md', encoding='utf-8').read()
    for m in re.finditer(r'\*\*(C-\d+)\*\* · severity (\d) · (\w+) · (.*?)  \n\*Items: ([^*]+)\*\n\n- \*\*Problem:\*\* (.*?)\n(?:- \*\*Now:\*\* (.*?)\n)?- \*\*Proposed:\*\* (.*?)\n', pc, re.S):
        cid, sev, kind, where, ids, prob, now, prop = m.groups()
        ids = [x.strip() for x in ids.split(',')]
        h = f'<p class="where">{E(where)}</p><p><b>Problem.</b> {MD(prob)[3:-4]}</p>'
        if now: h += f'<p class="now"><b>Now:</b> {MD(now)[3:-4]}</p>'
        h += f'<p class="prop"><b>Proposed:</b> {MD(prop)[3:-4]}</p>'
        us = uid_for_items(ids)
        c = add(cid, us[0] if us else None, type='change', title=f'{cid}: {where[:120]}', sev=int(sev), tags=[kind], html=h, ref=','.join(ids), group=None if us else gen_group(ids))
        for u in us[1:]: add(cid, u)
    # minor M-
    mn = open(f'{FC}/minor-changes.md', encoding='utf-8').read()
    for m in re.finditer(r'\*\*(M-\d+)\*\* \((I\d+), ([^)]*)\): (.*?)  \n→ (.*?)\n', mn, re.S):
        cid, iid, kind, find, prop = m.groups()
        us = uid_for_items([iid])
        add(cid, us[0] if us else None, type='minor', title=f'{cid}: {re.sub("<[^>]+>", "", MD(find))[:110]}', sev=1, tags=[kind], html=f'<p>{MD(find)[3:-4]}</p><p class="prop"><b>Proposed:</b> {MD(prop)[3:-4]}</p>', ref=iid, group=None if us else gen_group([iid]))
    # consistency K-
    cons = open(f'{W}/04-consistency.md', encoding='utf-8').read()
    parts = re.split(r'^## (\d+)\. (.*)$', cons, flags=re.M)
    nid_re = re.compile('|'.join(sorted((re.escape(k) for k in notes_by_id), key=len, reverse=True)))
    for j in range(1, len(parts) - 2, 3):
        k = int(parts[j]); title = parts[j + 1]; body = parts[j + 2].split('\n## Part')[0]
        refs = list(dict.fromkeys(nid_re.findall(body + title)))
        us = list(dict.fromkeys(note_unit[r] for r in refs if r in note_unit))
        secs = list(dict.fromkeys(re.findall(r'section verdict (s\d+|summary|intro)', body)))
        us += [f'S-{s}' for s in secs if f'S-{s}' in units]
        cid = f'K-{k:02d}'
        c = add(cid, us[0] if us else None, type='consistency', title=f'{cid}: {title}', sev=3 if k <= 12 else 2, tags=['internal consistency'], html=MD(body), ref=','.join(refs), group=None if us else 'consistency')
        for u in us[1:]: add(cid, u)
    # redlines R-
    cov = open(f'{W}/04-coverage.md', encoding='utf-8').read()
    for m in re.finditer(r'^\| (R\d) \| ([\w-]+) \| (.*?) \| (.*?) \| (.*?) \| (.*?) \| (\d) \|$', cov, re.M):
        r, nid, arq, now, prob, fix, sev = m.groups()
        us = [note_unit[nid]] if nid in note_unit else []
        add(f'{r}', us[0] if us else None, type='redline', title=f'{r}: redline fix in {nid}', sev=int(sev), tags=['redline'], html=f'<p>Letter: {E(arq)}</p><p class="now"><b>Redline now:</b> {E(now)}</p><p>{MD(prob)[3:-4]}</p><p class="prop"><b>Proposed:</b> {MD(fix)[3:-4]}</p>', ref=nid, group=None if us else 'redline')
    # build fixes B-
    sec3 = open(f'{FC}/proposed-changes.md', encoding='utf-8').read().split('### 3b. Page build fixes', 1)[1].split('\n---', 1)[0]
    for m in re.finditer(r'^- \*\*(B-\d) \(severity (\d)\)\.\*\* (.*)$', sec3, re.M):
        add(m[1], None, type='build', title=f'{m[1]}: page display fix', sev=int(m[2]), tags=['build'], html=MD(m[3]), ref='', group='page build')
    # missing points P-
    mp = open(f'{W}/04-missing-points-merged.md', encoding='utf-8').read().split('## B.', 1)[0]
    for m in re.finditer(r'^\| (\d+) \| (.*?) \| (.*?) \| (.*?) \| (.*?) \| (\w+) \|$', mp, re.M):
        k, point, ev, lim, absent, strength = m.groups()
        secs = re.findall(r'§(\d+)', point)
        us = [f'S-s{secs[0]}'] if secs and f'S-s{secs[0]}' in units else []
        if not us and re.search(r'summary point', point, re.I): us = ['S-summary']
        cid = f'P-{int(k):02d}'
        add(cid, us[0] if us else None, type='missing', title=f'{cid}: {re.sub(r"[*]", "", point)[:150]}', sev=3 if strength == 'strong' else 2, tags=[f'new point ({strength})'], html=f'<p>{MD(point)[3:-4]}</p><p><b>Evidence.</b> {MD(ev)[3:-4]}</p><p><b>Speaker and limits.</b> {MD(lim)[3:-4]}</p>', ref='', group=None if us else 'new points')
        for s in secs[1:2]:
            if f'S-s{s}' in units: add(cid, f'S-s{s}')

    # ---------------- containment (per language)
    def rng(u, lang): return [(pid, a, b) for (pid, a, b) in u['ranges'][lang]]
    for u in units.values():
        u['size'] = {lang: sum(b - a + 1 for _, a, b in u['ranges'][lang]) for lang in ('en', 'ar')}
    order_units = [u for u in units.values()]
    # character coverage: para -> char -> set(uids) (span units only)
    cov_map = collections.defaultdict(lambda: collections.defaultdict(set))
    for u in units.values():
        if u['kind'] != 'span': continue
        for lang in ('en', 'ar'):
            for pid, a, b in u['ranges'][lang]:
                for c in range(a, b + 1): cov_map[pid][c].add(u['uid'])
    # inner units of each unit: span units whose every range in some language lies inside this unit's ranges
    def inside(inner, outer):
        for lang in ('en', 'ar'):
            ri = inner['ranges'][lang]; ro = outer['ranges'][lang]
            if ri and ro and all(any(p1 == p2 and a2 <= a1 and b1 <= b2 for p2, a2, b2 in ro) for p1, a1, b1 in ri):
                return True
        return False
    spans = [u for u in units.values() if u['kind'] == 'span']
    for u in units.values():
        u['inner'] = [v['uid'] for v in spans if v is not u and inside(v, u) and not (u['kind'] == 'span' and inside(u, v) and v['size']['en'] + v['size']['ar'] == u['size']['en'] + u['size']['ar'])]
    # paragraph/section of each span unit
    para_units = collections.defaultdict(list)
    for u in units.values():
        if u['kind'] in ('paragraph', 'section'):
            for lang in ('en', 'ar'):
                for pid, a, b in u['ranges'][lang]: para_units[pid].append(u['uid'])

    # ---------------- render letter
    AR_DIG = str.maketrans('0123456789', '٠١٢٣٤٥٦٧٨٩')
    def render_para(pid, para, lang):
        out = []; ci = 0; cm = cov_map.get(pid, {})
        for tok in para.tokens:
            if tok.startswith('\x02'):
                t = tok[1:-1]
                if re.match(r'/?(b|i|sup)$', t) or t.startswith('span class') or t == '/span': out.append('<' + t + '>')
                continue
            if tok.startswith('\x04'):
                k = tok[1:-1].split(':')[1]
                lab = k if lang == 'en' else k.split('-')[1].translate(AR_DIG)
                out.append(f'<sup class="lfn">{E(lab)}</sup>'); continue
            run, key = [], None
            def flush():
                if not run: return
                t = E(''.join(run))
                if key: out.append(f'<span class="r" data-u="{" ".join(sorted(key))}">{t}</span>')
                else: out.append(t)
            for ch in tok:
                k2 = frozenset(cm.get(ci, ()))
                if k2 != key: flush(); run = []; key = k2
                run.append(ch); ci += 1
            flush()
        return ''.join(out)
    secs_html = []
    for sec in B.ORDER:
        if sec in B.SPECIAL_TITLES: te, ta = B.SPECIAL_TITLES[sec]
        else:
            num = sec[1:]
            def g(ps):
                if not ps: return ''
                t = plain(ps[0]['t']); m = re.match(r'\s*[\d٠-٩]+\s*\.\s*([^:.]+)', t)
                return (m[1] if m else t[:60]).strip()
            te, ta = g(en_secs.get(sec)), g(ar_secs.get(sec))
        num = sec[1:] if re.fullmatch(r's\d+', sec) else ''
        nc = len(units[f'S-{sec}']['comments'])
        secs_html.append(f'<section class="lsec" id="sec-{sec}" data-s="S-{sec}"><h2 class="sh" data-s="S-{sec}"><span class="secnum">{("§" + num) if num else ""}</span> {E(te)} <span lang="ar" dir="rtl">{E(ta)}</span> <span class="scount" title="Comments on the section as a whole">{nc or ""}</span></h2><div class="cols">')
        for lang in ('en', 'ar'):
            attrs = 'lang="en" dir="ltr"' if lang == 'en' else 'lang="ar" dir="rtl"'
            secs_html.append(f'<div class="col col-{lang}" {attrs}>')
            L = paras[(lang, sec)]
            if not L: secs_html.append('<p class="empty">Not in this version.</p>')
            fnopen = False
            for (pid, kind, key, para, pg, hd) in L:
                pu = [x for x in para_units.get(pid, []) if x.startswith('P-')]
                pattr = f' data-p="{pu[0]}"' if pu else ''
                if kind == 'fn' and not fnopen:
                    secs_html.append('<div class="fns"><div class="fnh">' + ("The letter's footnotes" if lang == 'en' else 'حواشي الرسالة') + '</div>'); fnopen = True
                if kind == 'fn':
                    lab = key if lang == 'en' else key.split('-')[1].translate(AR_DIG)
                    secs_html.append(f'<p class="fn" id="{pid}"{pattr}><span class="fnn">{E(lab)}</span> {render_para(pid, para, lang)}</p>')
                else:
                    tag = 'h3' if hd else 'p'
                    secs_html.append(f'<{tag} class="lp" id="{pid}"{pattr}>{render_para(pid, para, lang)}</{tag}>')
            if fnopen: secs_html.append('</div>')
            secs_html.append('</div>')
        secs_html.append('</div></section>')

    # general (not tied to the letter text)
    groups = collections.defaultdict(list)
    for c in comments.values():
        if not c['units']: groups[c.get('group') or 'other'].append(c['id'])
    GL = {'app-ranking': 'Appendix: signatory ranking', 'app-citations': 'Appendix: citation table', 'app-origins': 'Appendix: where the claims come from',
          'app-arabic': 'Appendix: the Arabic version', 'app-critics': 'Appendix: critics, silent and on record', 'app-glossary': 'Appendix: glossary',
          'app-ibnashur': 'Appendix: Ibn ʿĀshūr', 'app-method': 'Appendix: method', 'page-intro': 'Page introduction', 'page build': 'Page display (build)',
          'new points': 'New points with no single section', 'consistency': 'Consistency, page-wide', 'redline': 'Redlines', 'other': 'Other'}
    gen = [dict(key=g, label=GL.get(g, g), ids=ids) for g, ids in sorted(groups.items(), key=lambda kv: list(GL).index(kv[0]) if kv[0] in GL else 99)]

    data = dict(
        units={u['uid']: dict(k=u['kind'], s=u['sec'], c=u['comments'], i=u['inner'], z=u['size'],
                              r={lang: [[p, a, b] for p, a, b in u['ranges'][lang]] for lang in ('en', 'ar')}) for u in units.values()},
        comments={c['id']: {k: c.get(k) for k in ('type', 'title', 'sev', 'tags', 'html', 'ref')} for c in comments.values()},
        gen=gen)
    tpl = open(os.path.join(HERE, 'review_template.html'), encoding='utf-8').read()
    fonts = ''
    fp = '/home/user/open-letter-to-al-baghdadi/annotated-letter/fonts/inline.css'
    if os.path.exists(fp): fonts = open(fp, encoding='utf-8').read()
    cnt = collections.Counter(c['type'] for c in comments.values())
    page = (tpl.replace('/*FONTS*/', fonts).replace('<!--LETTER-->', '\n'.join(secs_html))
            .replace('/*DATA*/null', json.dumps(data, ensure_ascii=False).replace('</', '<\\/'))
            .replace('<!--COUNTS-->', E(json.dumps(cnt))))
    os.makedirs(os.path.join(HERE, 'out'), exist_ok=True)
    fn = os.path.join(HERE, 'out', 'letter-review.html')
    open(fn, 'w', encoding='utf-8').write(page)
    unplaced = sum(len(g['ids']) for g in gen)
    print('wrote', fn, len(page) // 1024, 'KB', dict(cnt), 'units', collections.Counter(u['kind'] for u in units.values()), 'not tied to text', unplaced)
    print('misses', misses[:10])

if __name__ == '__main__':
    main()
