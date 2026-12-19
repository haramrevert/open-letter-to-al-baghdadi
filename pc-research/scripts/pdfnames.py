"""Stdlib-only PDF text extraction (ToUnicode CMaps), then check launch names against each PDF."""
import re, zlib, sys, os
sys.argv[2:2] = []
sys.stdout.reconfigure(encoding='utf-8')
R = sys.argv[1]
def objs(data):
    o = {}
    for m in re.finditer(rb'(\d+) 0 obj(.*?)endobj', data, re.S): o[int(m[1])] = m[2]
    for k, b in list(o.items()):
        if b'/ObjStm' in b:
            s = stream(b); n = int(re.search(rb'/N (\d+)', b)[1]); f = int(re.search(rb'/First (\d+)', b)[1])
            h = list(map(int, s[:f].split()[:2*n]))
            for i in range(n):
                a = h[2*i+1]; e = h[2*i+3] if i < n-1 else len(s) - f
                o.setdefault(h[2*i], s[f+a:f+e])
    return o
def stream(b):
    m = re.search(rb'stream\r?\n(.*?)(?:\r?\n)?endstream', b, re.S)
    if not m: return b''
    if b'FlateDecode' in b[:m.start()]:
        try: return zlib.decompressobj().decompress(m[1])
        except zlib.error: return b''
    return m[1]
def u16(h): return bytes.fromhex(h.decode()).decode('utf-16-be', 'replace')
def cmap(s):
    d = {}
    for blk in re.findall(rb'beginbfchar(.*?)endbfchar', s, re.S):
        for a, b in re.findall(rb'<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>', blk): d[int(a, 16)] = u16(b)
    for blk in re.findall(rb'beginbfrange(.*?)endbfrange', s, re.S):
        for a, b, c in re.findall(rb'<(\w+)>\s*<(\w+)>\s*(<\w+>|\[.*?\])', blk, re.S):
            lo, hi = int(a, 16), int(b, 16)
            if c[:1] == b'<':
                base = int(c[1:-1], 16)
                for i in range(lo, min(hi, lo+70000)+1): d[i] = chr(base+i-lo)
            else:
                for i, v in enumerate(re.findall(rb'<(\w+)>', c)): d[lo+i] = u16(v)
    return d
def text(path):
    o = objs(open(path, 'rb').read()); fonts = {}
    for k, b in o.items():
        if b'/Type/Font' in b.replace(b' ', b'') and b'FontDescriptor' not in b.split(b'/Type')[0][:0]:
            t = re.search(rb'/ToUnicode (\d+) 0 R', b)
            fonts[k] = (b'Identity-H' in b, cmap(stream(o[int(t[1])])) if t else None)
    def deref(b, key):
        m = re.search(key + rb'\s*(\d+) 0 R', b)
        return o.get(int(m[1]), b'') if m else b
    pages = []
    for k, b in sorted(o.items()):
        if not re.search(rb'/Type\s*/Page\b(?!s)', b): continue
        res = deref(b, rb'/Resources'); fd = deref(res, rb'/Font')
        names = {n: int(i) for n, i in re.findall(rb'/([\w+\-.]+)\s+(\d+) 0 R', fd)}
        c = re.search(rb'/Contents\s*(\[.*?\]|\d+ 0 R)', b, re.S)
        s = b'\n'.join(stream(o[int(i)]) for i in re.findall(rb'(\d+) 0 R', c[1])) if c else b''
        cur = (False, None); out = []
        for m in re.finditer(rb'/([\w+\-.]+)\s+[\d.]+\s+Tf|<([0-9A-Fa-f\s]+)>|\(((?:\\.|[^\\()])*)\)|\b(ET|T\*|Td|TD|Tm)\b', s, re.S):
            if m[1]: cur = fonts.get(names.get(m[1]), (False, None))
            elif m[4]: out.append(' ' if m[4] == b'ET' else '')
            else:
                raw = bytes.fromhex(re.sub(rb'\s', b'', m[2]).decode()) if m[2] is not None else re.sub(
                    rb'\\([0-7]{1,3}|.)', lambda q: bytes([int(q[1], 8) & 255]) if q[1].isdigit() else {b'n': b'\n', b'r': b'\r', b't': b'\t'}.get(q[1], q[1]), m[3], flags=re.S)
                w = 2 if cur[0] else 1; cm = cur[1] or {}
                for i in range(0, len(raw)-w+1, w):
                    v = int.from_bytes(raw[i:i+w], 'big')
                    out.append(cm.get(v) or ('' if cur[0] else bytes([v]).decode('cp1252', 'replace')))
        pages.append(''.join(out))
    return '\n'.join(pages)
def norm(s): return re.sub(r'[^a-z]', '', s.lower())
L = open(sys.argv[2], encoding='utf-8').read()
sec = L[L.index('=== LAUNCH LIST'):L.index('=== MAIN LIST')]
names = [m for m in re.findall(r'^\d+\. (.*?) \| ', sec, re.M)]
for f in sys.argv[3:]:
    p = os.path.join(R, f)
    if not os.path.exists(p): print(f, 'MISSING'); continue
    t = text(p); n = norm(t)
    open(p + '.txt', 'w', encoding='utf-8').write(t)
    miss = [x for x in names if norm(x) not in n]
    print(f, 'bytes', os.path.getsize(p), '| text chars', len(t), '| launch names found', len(names)-len(miss), 'of', len(names), '| not found:', miss[:30])
    i = t.rfind('alphabetical order'); print('   list start:', re.sub(r'\s+', ' ', t[max(0, i-150):i+400]))
    print('   "112|119|126" near list end:', re.sub(r'\s+', ' ', t[-900:])[:900])
