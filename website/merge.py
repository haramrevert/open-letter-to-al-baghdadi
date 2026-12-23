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
        self.html = re.sub(r'^(\s|</\w+>)*(False as|)', lambda m: m[2], h).strip()

    def render(self): return self.pre + self.html + self.post
