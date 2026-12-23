"""Take passages from the baseline notes word for word, by their first and last words."""
import json, os, re, html

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.join(HERE, '..', 'annotated-letter')      # the baseline: read only, never written by this build
NOTES = {n['id']: n for n in json.load(open(os.path.join(BASE, 'ann', 'final.json'), encoding='utf-8'))}
WRONG = json.load(open(os.path.join(BASE, 'ann', 'wrong_in.json'), encoding='utf-8'))
TAG = re.compile(r'<(/?)([a-zA-Z][\w]*)[^>]*>')

def blocks(body):
    """The note body as a flat list of <p> and <li> inner HTML."""
    return [m[2] for m in re.finditer(r'<(p|li)\b[^>]*>(.*?)</\1>', body, re.S)]

def plain_map(h):
    """Plain text of h, and for every character its span in h."""
    out, pos, i = [], [], 0
    while i < len(h):
        m = TAG.match(h, i)
        if m: i = m.end(); continue
        m = re.compile(r'&#?\w+;').match(h, i)
        if m:
            for c in html.unescape(m[0]): out.append(c); pos.append((i, m.end()))
            i = m.end(); continue
        out.append(h[i]); pos.append((i, i + 1)); i += 1
    return ''.join(out), pos

def balance(h):
    """Close tags left open and reopen nothing: drop closing tags with no opener."""
    out, stack, last = [], [], 0
    for m in TAG.finditer(h):
        out.append(h[last:m.start()]); last = m.end()
        if m[1]:
            if stack and stack[-1] == m[2]: stack.pop(); out.append(m[0])
        else: stack.append(m[2]); out.append(m[0])
    out.append(h[last:])
    return ''.join(out) + ''.join(f'</{t}>' for t in reversed(stack))

def open_tags(h):
    stack = []
    for m in TAG.finditer(h):
        if m[1]:
            if stack: stack.pop()
        else: stack.append(m)
    return ''.join(m[0] for m in stack)

def find(text, phrase, start=0, where=''):
    j = text.find(phrase, start)
    if j < 0: raise ValueError(f'{where}: not found: {phrase!r}')
    return j

# Wording that pointed at something in the old notes and has nothing to point at here: (old, new).
DONE = set()
READER = [
    ("'Jihad is defensive'. The early antecedents", 'The early antecedents'),
    ('the audit found the substance defensible', 'the substance is defensible'),
    ('Al-Manīʿ, a founding member of the Council of Senior Scholars, did not sign the letter. ', ''),
    ("School's best reply (Ibn Nujaym", "The Ḥanafīs' best reply (Ibn Nujaym"),
    (' (see the 9:29 note)', ''),
    ("The page numbers here are the al-Turkī edition's; other notes cite the Maktabat al-Qāhira edition of al-Mughnī, whose volumes differ. ", ''),
    ("The note's reading is classical", 'The reading that blames the builders is classical'),
    ('The lexicon the page cites on naṣīḥa', 'Lisān al-ʿArab, on naṣīḥa,'),
    ('(see the oath fatwa in the homeland note)', '(see the oath fatwa below)'),
    (' (list A)', ''),
    ('(see the appendix note)', '(see <a href="#black-banners">the black banners</a>)'),
    ('Sorted by kind, each with its grade:', ''),
    ('(5) The other side:', 'The other side:'),
    ('The same tafsīr records Qatāda', "Al-Qurṭubī's tafsīr records Qatāda"),
    ('The same book, quoting Ibn Isḥāq', 'Al-Bidāya, quoting Ibn Isḥāq'),
    ('The commentary on that report reads', 'The commentary on Abū Dāwūd no. 2682, the report of the sons of the Anṣār, reads'),
    ('On the Paradise reading the saying', "On al-Qārī's Paradise reading the saying"),
    ("denies exactly that premise (below)", 'denies exactly that premise'),
    ('On the same page Ibn Qudāma reports', 'In al-Mughnī 9/212 Ibn Qudāma reports'),
    ('One route listed there runs', "One route in al-Shawkānī's list runs"),
    ('not to be buried with them (', 'not to be buried with Mohammed and his two companions ('),
]
def tidy(h):
    """Pointers to numbered notes mean nothing on the website, where each claim has one entry."""
    for a, b in READER:
        t, pos = plain_map(h); i = t.find(a)
        if i < 0: continue
        DONE.add(a); s, e = pos[i][0], pos[i + len(a) - 1][1]
        h = h[:s] + b + ''.join(x[0] for x in TAG.finditer(h[s:e])) + h[e:]
    h = re.sub(r"\s*(?:<em>)?See the §\d+ note[^.<]*\.(?:</em>)?", '', h)
    h = re.sub(r"\s*\((?:see|and) the §\d+ note[^()<>]*\)", '', h)
    h = re.sub(r"\s*(?:<em>)?See (?:also )?the notes? (?:on|in|to) §[^.<]*\.(?:</em>)?", '', h)
    h = re.sub(r"^(?:<(?:b|em|strong)>)?Best defence:(?:</(?:b|em|strong)>)?\s*", '', h)      # the heading already says so
    h = re.sub(r"\s*\(see the next note\)", '', h)
    h = re.sub(r"\s*\((?:see|on this see) (?:also )?the notes? [^()<>]*\)", '', h)
    return re.sub(r"; see (?:also )?the notes? [^()<>;]*\)", ')', h)

class T:
    def __init__(self, note, block, a=None, b=None, drop=(), sub=(), pre='', post=''):
        self.note, self.block, self.pre, self.post = note, block, pre, post
        h = blocks(NOTES[note]['body'])[block]; w = f'{note}[{block}]'
        def cut(h, keep_from, keep_to):
            return open_tags(h[:keep_from]) + h[keep_from:keep_to]
        t, pos = plain_map(h)
        s = find(t, a, 0, w) if a else 0
        e = find(t, b, s, w) + len(b) if b else len(t)
        end = pos[e - 1][1]
        m = re.compile(r'(?:</\w+>)+').match(h, end)      # keep closing tags that belong to the last word
        if m: end = m.end()
        h = balance(cut(h, pos[s][0], end))
        for x, y in drop:
            t, pos = plain_map(h); i = find(t, x, 0, w); j = find(t, y, i, w) + len(y)
            h = balance(h[:pos[i][0]]) + ' ' + balance(cut(h, pos[j - 1][1], len(h)))
        for old, new in sub:
            if old in h: h = h.replace(old, new, 1)
            elif html.escape(old, quote=False) in h: h = h.replace(html.escape(old, quote=False), new, 1)
            else: self.missed = getattr(self, 'missed', []) + [old]
        self.html = tidy(re.sub(r'^(\s|</\w+>)*(False as|)', lambda m: m[2], h).strip())

    def render(self):
        h = self.html
        if not self.pre: h = re.sub(r'^((?:<[^>]+>)*)([a-z])', lambda m: m[1] + m[2].upper(), h)      # a passage cut mid-sentence
        return self.pre + h + self.post
