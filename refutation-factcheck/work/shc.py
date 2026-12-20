#!/usr/bin/env python3
# sh.py page <book> <page>  | toc <book> [filter]
import sys, re, subprocess, html as H
import hashlib,os
CACHE='/home/user/srccache'
def get(u):
    fn=os.path.join(CACHE,re.sub(r'[^A-Za-z0-9._-]','_',u.split('://',1)[-1])[:180]+'.html')
    if os.path.exists(fn) and os.path.getsize(fn)>2000: return open(fn,encoding='utf-8',errors='replace').read()
    h=_get(u)
    if len(h)>2000: open(fn,'w',encoding='utf-8').write(h)
    return h
def _get(u):
    return subprocess.run(['curl','-s','-m','40',u],capture_output=True,text=True).stdout
def page(b,p):
    h=get(f'https://shamela.ws/book/{b}/{p}')
    t=re.search(r'<title>(.*?)</title>',h,re.S); print('TITLE',t.group(1) if t else '?', f'https://shamela.ws/book/{b}/{p}')
    m=re.search(r'<div class="nass[^>]*>(.*?)</div>\s*<(?:div|hr)',h,re.S)
    x=m.group(1) if m else h
    x=re.sub(r'</p>','\n',x); x=re.sub(r'<hr[^>]*>','\n----\n',x); x=re.sub(r'<[^>]+>','',x)
    print(H.unescape(x).strip())
def toc(b,f=None):
    h=get(f'https://shamela.ws/book/{b}')
    for u,t in re.findall(r'<a href="https://shamela.ws/book/%s/(\d+)[^"]*"[^>]*>(.*?)</a>'%b,h):
        t=re.sub(r'<[^>]+>','',t).strip()
        if not f or f in t: print(u,t)
import signal; signal.signal(signal.SIGPIPE, signal.SIG_DFL)
a=sys.argv
if a[1]=='page':
    for p in a[3:]: page(a[2],p); print('=====')
elif a[1]=='ctx':
    import io,contextlib
    f=io.StringIO()
    with contextlib.redirect_stdout(f): page(a[2],a[3])
    t=f.getvalue(); print(t.splitlines()[0])
    for m in re.finditer(a[4],t): print('...',t[max(0,m.start()-int(a[5]) if len(a)>5 else m.start()-250):m.end()+(int(a[5]) if len(a)>5 else 400)].replace('\n',' '),'...')
else: toc(a[2], a[3] if len(a)>3 else None)
