#!/usr/bin/env python3
# ss.py "<term>" [book ids...]   -- shamela full-text search (books optional); prints link + snippet
import sys, re, subprocess, html as H
t=sys.argv[1]; bs=sys.argv[2:]
args=['curl','-s','-m','60','-X','POST','https://shamela.ws/ajax/search','--data-urlencode','term='+t,'-H','X-Requested-With: XMLHttpRequest']
for b in bs: args+=['--data-urlencode','books[]='+b]
h=subprocess.run(args,capture_output=True,text=True).stdout
blocks=re.split(r'(?=<a[^>]+href="https://shamela.ws/book/\d+/\d+)',h)
seen=set()
for bl in blocks:
    m=re.search(r'href="https://shamela.ws/book/(\d+)/(\d+)',bl)
    if not m or m.group(0) in seen: continue
    seen.add(m.group(0))
    x=H.unescape(re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',bl))).strip()
    try: print(f'https://shamela.ws/book/{m[1]}/{m[2]} :: {x[:600]}\n')
    except BrokenPipeError: sys.exit(0)
if not seen: print(re.sub(r'<[^>]+>',' ',h)[:300])
