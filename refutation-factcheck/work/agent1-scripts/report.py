import json,re,collections
from urllib.parse import urlparse
it=json.load(open('01-items.json'))
fin=json.load(open('/mnt/project-files/annotated-letter/source/ann/final.json'))
AR_DIAC = re.compile(r'[\u0610-\u061A\u064B-\u065F\u0670\u06D6-\u06ED\u0640]')
AR_MAP = str.maketrans({'أ':'ا','إ':'ا','آ':'ا','ٱ':'ا','ى':'ي','ة':'ه','ؤ':'و','ئ':'ي','ء':''})
def nar(s):
    s=AR_DIAC.sub('',s).translate(AR_MAP); s=re.sub(r'[^\u0621-\u064A ]',' ',s); return re.sub(r' +',' ',s).strip()
def nen(s): return re.sub(r'[^a-z0-9 ]','',re.sub(r'\s+',' ',s.lower().replace('’',"'"))).strip()
def note_of(x):
    m=re.search(r'\(([^)]+)\)',x['location']); return m[1] if x['location'].startswith('note') and m else x['location'].split()[0]
L=[]
P=L.append
types=collections.Counter(x['type'] for x in it)
P('# Agent 1: item inventory of the annotated page\n')
P('Source of truth: the built page `/mnt/project-files/annotated-letter/letter-to-baghdadi-annotated.html` (built 20 Dec 08:28 from `source/ann/final.json` etc.), parsed with BeautifulSoup; every `<span lang=ar>` and every `<a href>` in every note body and appendix was extracted, then attached to its sentence, translation, link and (heuristic) speaker. Item file: `01-items.json` (%d items).\n'%len(it))
P('## What reaches the reader (confirmed in build.py and the built HTML)\n')
P('''- Page head (template.html): lede, "The finding in brief" (intro + 5 points), "Method and sources" (app-method). Items: `page-intro ...`, `app-method`.
- 22 section verdicts ("Our reading", from sections_final.json; s3, s7, s14, s15, s17, s18, s19 are empty and not shown).
- 230 notes: title, chip (cat, severity), wrong-in chip, verdict_line + basis (wrong_in.json), body HTML, Sources list (final.json `sources`), plus redlines (wrong_in.json `redline`: strike + fix drawn inside the letter text).
- Appendices, in page order: app-ranking (extras `sig`: summary_html, signatories table with Arabic names, method_audit, baghdadi_html), app-arabic (app_arabic.html), app-critics (extras `rec3` only: summary_html, list of `onrecord` notes, conclusion_html, refused, later_signers, critics table, silent table), app-origins (extras `ef` origins_summary + origins_table, with `late.origins_table_add` merged), app-ibnashur (app_ibnashur.html), app-glossary (cmp_glossary.json, 61 entries), app-citations (ref_table.json, 151 rows), app-method (template).
- NOT shown to the reader: extras `d`, `asbab`, `rec` (superseded by `rec3`); final.json fields `report`, `src`, `en`/`ar` (highlight anchors only); `aud*.json`, `cmp.json`, `review*.json`, `staged*`, `ref.json`, `ref_recheck.json`, `sira.json`, `r2-*`, `r3-rec.json`, `all.json`, `final_r1.json`, `wrong_in_r1.json`.
''')
P('## Field notes for later agents\n')
P('''- `type`: quote (source text, Arabic and/or English), letter-quote (the letter's own Arabic or English, found verbatim in the transcription, or English found verbatim in en_text.md), citation, arabic-term, claim, verdict.
- Each Arabic span is one item. Its `english` is the translation printed right next to it (after it, or before it, or "(prose) ..." when the page glosses a term in running prose). Empty `english` = no translation printed next to it.
- English-only quotations (quoted English not attached to an Arabic span) are separate quote/letter-quote items with `notes` "English-only quotation". Many are the English half of a source quote whose Arabic is not given, or the letter's English paraphrased.
- `speaker_as_credited` is a HEURISTIC (last personal name before the quote in the sentence, else the previous sentence, marked "(prev. sentence)"). Always read `used_for`/`context` (the full sentence) before relying on it. Items whose sentence contains words like "quoted by / quotes / citing / reports from / commentary" are flagged `SPEAKER-CHECK`.
- `citation_as_printed`: the anchor text of the nearest link (plus "to NN" if the page prints a range after the link); other links in the same sentence follow after "|| also in sentence:"; `link` lists all of them, primary first. Unlinked references (Q x:y, vol/page, no.) are given as separate `citation` items "citation printed without link" when the sentence has no quote.
- `hadith_collection` is set where a hadith collection + number appears in the sentence; Ṣaḥīḥ collections (al-Bukhārī, Muslim, Ibn Ḥibbān, Ibn Khuzayma, al-Ḥākim/Mustadrak, Abū ʿAwāna, al-Mukhtāra) are flagged "ṢAḤĪḤ-COLLECTION hadith: collector's own comment to be added/checked" (the person wants every Ṣaḥīḥ hadith to carry what the collector himself said about it).
- `claim` items are every sentence of a note/appendix prose that contains neither a quote nor a link (sentences with links are carried by the citation items' `context`). Table rows of appendices are one claim item each.
- Sources-list entries are `citation` items located `note N (...) sources[k]`.
''')
P('## Counts\n')
P('| type | count |\n|---|---|')
for t in ['quote','letter-quote','citation','arabic-term','claim','verdict']: P(f'| {t} | {types[t]} |')
P(f'| **total** | {len(it)} |\n')
cc=collections.Counter((x['chunk'],x['type']) for x in it)
P('| chunk | quote | letter-quote | citation | arabic-term | claim | verdict | quote+letter-quote+citation | first item | last item | covers |\n|---|---|---|---|---|---|---|---|---|---|---|')
for ch in 'ABCDEF':
    xs=[x for x in it if x['chunk']==ch]
    locs=[]
    for x in xs:
        n=note_of(x)
        if not locs or locs[-1]!=n: locs.append(n)
    nn=[x for x in xs if x['location'].startswith('note')]
    nums=[int(re.match(r'note (\d+)',x['location'])[1]) for x in nn]
    secs=sorted({x['location'].split()[0] for x in xs if not x['location'].startswith('note')})
    un=list(dict.fromkeys(nums)); oo=[str(n) for i,n in enumerate(un) if i and n<un[i-1]]
    cov=(f'notes {min(n for n in un if str(n) not in oo)}–{max(un)}' if nums else '')+(f' (plus note {", ".join(oo)}, displayed here out of numeric order)' if oo else '')+(('; '+', '.join(secs)) if secs else '')
    P(f"| {ch} | {cc[(ch,'quote')]} | {cc[(ch,'letter-quote')]} | {cc[(ch,'citation')]} | {cc[(ch,'arabic-term')]} | {cc[(ch,'claim')]} | {cc[(ch,'verdict')]} | {cc[(ch,'quote')]+cc[(ch,'letter-quote')]+cc[(ch,'citation')]} | {xs[0]['id']} | {xs[-1]['id']} | {cov} |")
P('\nSection verdicts sit in their page position (before the notes of their section), so they fall in the chunk of that section.\n')
# coverage
P('## Coverage\n')
nids=[n['id'] for n in fin]
got=collections.OrderedDict()
for x in it:
    if x['location'].startswith('note'):
        m=re.match(r'note (\d+) \(([^)]+)\)',x['location']); got.setdefault(m[2],(int(m[1]),x['chunk'],collections.Counter()))[2][x['type']]+=1
missing=[n for n in nids if n not in got]
P(f'- Notes covered: {len(got)} of {len(nids)} (missing: {missing or "none"}). Every note has a verdict item.')
apps=collections.Counter(x['location'].split()[0] for x in it if not x['location'].startswith('note'))
P('- Non-note locations covered: '+', '.join(f'{k} ({v})' for k,v in apps.items() if not k.startswith('section-verdict'))+f'; section verdicts: {sum(v for k,v in apps.items() if k.startswith("section-verdict"))}.')
P('- Machine cross-checks: all 1079 Arabic spans in note bodies are items; all 833 links in note bodies are in some item; all external links in every appendix are in some item (the only links not itemised are internal `#note-...` jumps).\n')
P('<details><summary>Per-note list (number, id, chunk, item counts)</summary>\n')
P('| no. | note id | chunk | quote | letter-q | citation | term | claim |\n|---|---|---|---|---|---|---|---|')
for k,(num,ch,c) in sorted(got.items(), key=lambda z:z[1][0]):
    P(f"| {num} | {k} | {ch} | {c['quote']} | {c['letter-quote']} | {c['citation']} | {c['arabic-term']} | {c['claim']} |")
P('\n</details>\n')
# anomalies
P('## Anomalies noticed in passing (flags only, not judgements)\n')
# 1 raw html in sources
raw=[x for x in it if 'RAW HTML' in x['notes']]
rn=sorted({note_of(x) for x in raw})
P(f'### 1. Raw HTML printed as text in the Sources lists\n{len(raw)} Sources entries in {len(rn)} notes contain `<a href=...>` markup that `render_note` escapes, so the reader sees literal tags (139 escaped `&lt;a href` strings in the built page). Notes: '+', '.join(rn)+'.\n')
# 2 shamela home links
home=[x for x in it if 'book home' in x['notes']]
P(f'### 2. Links to a Shamela book home, not a page ({len(home)} items)\n'+'\n'.join(f"- {x['id']} {x['location']}: {x['citation_as_printed'][:140]}" for x in home)+'\n')
# 3 link page vs printed
lp=[x for x in it if 'LINK-PAGE?' in x['notes']]
P(f'### 3. Shamela page id lower than the printed vol/page (possible wrong page) ({len(lp)})\nHeuristic: Shamela page ids are cumulative, so a page id below the printed page in vol. >1 is suspicious; editions differ, so these are leads only.\n'+'\n'.join(f"- {x['id']} {x['location']}: printed `{x['citation_as_printed'][:80]}` -> {x['link'][0]}" for x in lp)+'\n')
# 4 domains
dom=collections.Counter()
for x in it:
    for u in x['link']:
        if u.startswith('#'): dom['(internal #anchor)']+=1; continue
        dom[urlparse(u if '://' in u else 'https://'+u).netloc]+=1
P('### 4. Link domains\n'+', '.join(f'{d} ({c})' for d,c in dom.most_common())+'\n')
nonsh=[(x,u) for x in it for u in x['link'] if 'shamela.ws' not in u and not u.startswith('#') and x['type'] in('quote','letter-quote','citation') and 'app-ranking' not in x['location']]
P(f'Non-Shamela links on quotes/citations outside the signatory table ({len(nonsh)}); these are the ones most likely to rot or to point to a home/search page rather than the passage:\n')
for x,u in nonsh:
    flag=''
    p=urlparse(u if '://' in u else 'https://'+u)
    if p.path in ('','/') and not p.query: flag=' **(site home)**'
    if 'search' in u or '?q=' in u: flag+=' **(search URL)**'
    if 'web.archive.org' in u: flag+=' (archive)'
    P(f"- {x['id']} {x['location'][:45]}: {u}{flag}")
P('')
# 5 quotes without link
nl=[x for x in it if x['type']=='quote' and x['arabic'] and not x['link']]
P(f'### 5. Arabic source quotes with no link in their sentence or the previous one ({len(nl)})\nMany are short follow-on quotes from the same page as an earlier link in the note; others give a hadith number or a named work with no link.\n')
for x in nl: P(f"- {x['id']} {x['location'][:45]} | {x['speaker_as_credited'][:30]} | {x['arabic'][:70]} | printed: {x['citation_as_printed'][:60] or '(none)'}")
P('')
# 6 Arabic quotes w/o translation
nt=[x for x in it if x['type']=='quote' and x['arabic'] and not x['english']]
P(f'### 6. Arabic source quotes with no translation next to them ({len(nt)})\n'+'\n'.join(f"- {x['id']} {x['location'][:45]} | {x['arabic'][:80]}" for x in nt)+'\n')
# 7 Sahih
sh=[x for x in it if 'ṢAḤĪḤ-COLLECTION' in x['notes']]
P(f'### 7. Items citing a Ṣaḥīḥ collection ({len(sh)}) — each needs the collector\'s own comment checked/added\n'+'\n'.join(f"- {x['id']} {x['location'][:45]} | {', '.join(x.get('hadith_collection',[]))} | {x['citation_as_printed'][:70]}" for x in sh)+'\n')
bk=[x for x in it if 'Bukhārī number' in x['notes']]
P(f'Of these, {len(bk)} mention al-Bukhārī with what looks like a single numbering (the brief wants both numberings where they differ): '+', '.join(x['id'] for x in bk)+'\n')
# 8 speaker-check
sc=[x for x in it if 'SPEAKER-CHECK' in x['notes']]
P(f'### 8. Quotes in sentences with secondary-attribution wording ({len(sc)}) — speaker check (requirement 3)\n'+'\n'.join(f"- {x['id']} {x['location'][:45]} | credited: {x['speaker_as_credited'][:35]} | {x['citation_as_printed'][:50]} | {re.search(r'wording \(\"([^\"]+)',x['notes'])[1] if re.search(r'wording \(\"([^\"]+)',x['notes']) else ''}" for x in sc)+'\n')
# 9 recurrences arabic
P('### 9. Recurring quotations (same Arabic in several places)\nGrouped by normalised Arabic (diacritics, hamza forms removed); a group joins items whose text is identical or contained in another member (≥4 words). Listed where the group spans more than one note/appendix. Differences in translation or citation are shown so consistency can be checked.\n')
qs=[x for x in it if x['arabic'] and x['type'] in('quote','letter-quote','arabic-term')]
for x in qs: x['_n']=nar(x['arabic'])
qs=[x for x in qs if len(x['_n'].split())>=4]
qs.sort(key=lambda x:-len(x['_n']))
groups=[]
for x in qs:
    for g in groups:
        if x['_n'] in g[0]['_n'] or g[0]['_n'] in x['_n']: g.append(x); break
    else: groups.append([x])
rec=[g for g in groups if len({note_of(y) for y in g})>1]
rec.sort(key=lambda g:g[0]['id'])
diffcount=0
for g in rec:
    trs={nen(y['english'].replace('(prose)','')) for y in g if y['english']}
    cits={y['citation_as_printed'].split('||')[0].strip() for y in g if y['citation_as_printed']}
    lks={y['link'][0] for y in g if y['link']}
    d=[]
    if len(trs)>1: d.append('TRANSLATIONS DIFFER')
    if len(lks)>1: d.append('LINKS DIFFER')
    if len(cits)>1: d.append('CITATIONS PRINTED DIFFERENTLY')
    if d: diffcount+=1
    P(f"- **{g[0]['arabic'][:90]}** ({len(g)} items, {len({note_of(y) for y in g})} places) {' / '.join(d)}")
    for y in sorted(g,key=lambda y:y['id']):
        P(f"  - {y['id']} {y['location'][:50]} [{y['type']}] tr: {y['english'][:110] or '(none)'} | cit: {y['citation_as_printed'][:60] or '(none)'} | {y['link'][0] if y['link'] else '(no link)'}")
P(f'\n{len(rec)} recurring Arabic quotations; {diffcount} of them differ in translation, link or printed citation across places.\n')
# 10 recurring English quotes (non-letter)
eq=[x for x in it if x['type']=='quote' and not x['arabic'] and x['english'] and len(x['english'].split())>=4 and 'critics row' not in x['location']]
g2=collections.defaultdict(list)
for x in eq: g2[nen(x['english'])].append(x)
r2={k:v for k,v in g2.items() if len({note_of(y) for y in v})>1}
P(f'### 10. Recurring English-only quotations across notes ({len(r2)})\n')
for k,v in r2.items():
    P(f"- \"{v[0]['english'][:100]}\": "+'; '.join(f"{y['id']} {y['location'][:40]}" for y in v))
P('')
# 11 same URL different printed citations ; same printed citation different URL
byurl=collections.defaultdict(set); bycit=collections.defaultdict(set)
for x in it:
    if not x['link'] or 'sources[' in x['location']: continue
    c=x['citation_as_printed'].split('||')[0].strip()
    if not c: continue
    byurl[x['link'][0]].add((c,x['id']))
    m=re.search(r'(\d{1,2}/\d{1,4})',c)
    w=x['work'] or re.sub(r'[\d/–\-,. ]+$','',c)
    if m and w: bycit[(w.strip(),m[1])].add((x['link'][0],x['id']))
P('### 11. Same Shamela page printed as different vol/page\nSame URL, printed vol/page numbers differ (may be a range or another edition; may be a wrong page):\n')
n11=0
for u,s in sorted(byurl.items()):
    vp={re.findall(r'\d{1,2}/\d{1,4}',c)[0] for c,_ in s if re.findall(r'\d{1,2}/\d{1,4}',c)}
    if len(vp)>1:
        n11+=1; P(f"- {u}: "+'; '.join(f"`{c[:50]}` ({i})" for c,i in sorted(s,key=lambda z:z[1])))
P(f'\n({n11} URLs)\n\nSame work + vol/page printed, but linked to different URLs:\n')
n12=0
for (w,vp),s in sorted(bycit.items()):
    us={u for u,_ in s}
    if len(us)>1:
        n12+=1; P(f"- {w} {vp}: "+'; '.join(f"{u} ({i})" for u,i in sorted(s,key=lambda z:z[1])))
P(f'\n({n12} cases)\n')
# 12 manual observations
P('''### 12. Other things noticed while reading (flags only)
- **Three notes appear out of numeric order on the page** (number comes from the first highlight in either language, placement from the first English highlight): note 7 (rd-mustasfa) is printed under §1 after note 59; note 40 (late-onrecord-s21-syria) under §21 after note 189; note 205 (aud-p22-refs) under §24 after note 213. Items keep page (DOM) order, so these sit in chunks B, E and F.
- **Count of identified signatories differs**: section verdict "signatories" (I-item `section-verdict:signatories`) says "Only 7 of the 113 identified"; note 4 (cmp-sum1-ijtihad), note 225 (sig-ranking-overview) and the app-ranking prose say 115 identified (and 11 unidentified, 115 + 11 = 126). Score bands 7 + 26 + 40 + 42 = 115.
- **Two editions for one al-Burhān passage** in note 63 (aud-mufti-standard): body cites al-Burhān (ʿIlmiyya) 2/177 no. 1173 with a Shamela link; Sources list also has "al-Burhān 2/870 (al-Dīb ed.)". Same passage, two editions; reader sees both.
- **Speaker structure inside one sentence**: note 63 cites "al-Juwaynī, al-Burhān 2/177 ... also quoted in al-Abyārī's commentary (4/217)", then quotes al-Abyārī rejecting it with the 4/217 link; the heuristic speaker column puts al-Abyārī on the first quote. Typical of quotes where X is quoted inside Y's book (see §8).
- **Ibn ʿAbd al-Barr via al-Qurṭubī and via Ibn Ḥajar** (note aud-f9b-magians): quotes of Ibn ʿAbd al-Barr are given from al-Qurṭubī 8/111, al-Tamhīd 2/119 and Fatḥ 6/261 in one note; sources list has both linked and unlinked forms of the same refs (and raw HTML).
- Sources lists often repeat a reference twice: once as plain text with a book-home Shamela URL (e.g. `shamela.ws/book/20855`) and once as raw `<a href>` HTML to the exact page. See §1 and §2.
- Notes whose highlights say "Arabic in the verdict basis line": the basis line (wrong_in.json) quotes the letter's Arabic; these are letter-quote/arabic-term items located `note N (...) basis`.
- The app-citations table (151 rows) states its own totals in the heading; each row is one citation item carrying the page's verdict ("correct/wrong/not reached") in `used_for`.
''')
open('01-items.md','w').write('\n'.join(L))
print(len(L), len(rec), diffcount, n11, n12, len(home), len(lp), len(nl), len(nt), len(sh), len(sc))
