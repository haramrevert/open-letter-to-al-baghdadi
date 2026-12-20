import json,re,os,shutil,sys,html
W='/mnt/project-files/unsourced-claims/work/'; B='/mnt/project-files/'
R={}
for n in 'g1a g1b g2 g3 g45 retry'.split():
    for o in json.load(open(W+f'sourced-{n}.json')): R[o['id']]=o
L={o['id']:o for o in json.load(open(W+'list-all.json'))}
def enc(u): return u.replace(' ','%20').replace('(','%28').replace(')','%29')
def short(s,n=350):
    s=re.sub(r'\s+',' ',s or '').strip(); return s if len(s)<=n else s[:n].rsplit(' ',1)[0]+' …'
def urls(r): return re.findall(r'https?://[^\s|;]+',r.get('url') or '')
def mdl(lab,r):
    us=urls(r); return ', '.join(f"[{lab if i==0 else 'p. '+str(i+1)}]({enc(u.rstrip(','))})" for i,u in enumerate(us))
def htl(lab,r):
    us=urls(r); return ', '.join(f'<a href="{html.escape(u.rstrip(","))}">{lab if i==0 else "p. "+str(i+1)}</a>' for i,u in enumerate(us))
def md_ins(o,r):
    st=r['status']; lab=(r.get('label') or 'source').replace('[','(').replace(']',')')
    if st in('found','ready-verified','ready-wrong-replaced'): return f" ({mdl(lab,r)})"
    if st=='corrected-ref':
        u=mdl(lab,r)+'; ' if urls(r) else ''
        return f" ({u}*source check 20 Dec 2026: {short(r.get('note')).replace('*','')}*)"
    if st=='not-found': return " *(no page source found in the 20 Dec 2026 source check)*"
    return ''
def html_ins(o,r):
    st=r['status']; lab=html.escape(r.get('label') or 'source')
    if st in('found','ready-verified','ready-wrong-replaced'): return f' ({htl(lab,r)})'
    if st=='corrected-ref':
        u=htl(lab,r)+'; ' if urls(r) else ''
        return f' ({u}<i>source check 20 Dec 2026: {html.escape(short(r.get("note")))}</i>)'
    if st=='not-found': return ' <i>(no page source found in the 20 Dec 2026 source check)</i>'
    return ''
byfile={}
for i,o in L.items(): byfile.setdefault(o['file'],[]).append(o)
log=[];miss=[]
for f,items in byfile.items():
    p=B+f; bk=W+'backup/'+f; os.makedirs(os.path.dirname(bk),exist_ok=True)
    if not os.path.exists(bk): shutil.copy(p,bk)
    t=open(bk,encoding='utf-8').read()
    if f.endswith('.json'):
        notes=json.loads(t)
        for o in items:
            r=R[o['id']]; ins=html_ins(o,r)
            if not ins: continue
            a=o['anchor']; done=False
            order=sorted(notes,key=lambda n:n['id']!=o.get('section'))
            for n in order:
                if a in n.get('body',''):
                    n['body']=n['body'].replace(a,a+ins,1); done=True; break
            if not done:
                # try sources list
                for n in notes:
                    if n['id']==o.get('section'):
                        n.setdefault('sources',[]).append(ins.strip()); done=True
            (log if done else miss).append((o['id'],f))
        open(p,'w',encoding='utf-8').write(json.dumps(notes,ensure_ascii=False,indent=1))
        continue
    lines=t.split('\n')
    def pos(o):
        ln=(o.get('line') or 0)-1
        if 0<=ln<len(lines) and o['anchor'] in lines[ln]: return (ln, lines[ln].index(o['anchor'])+len(o['anchor']))
        ks=[k for k,l in enumerate(lines) if o['anchor'] in l]
        k=min(ks,key=lambda k:abs(k-ln)) if ks else -1
        return (k, lines[k].index(o['anchor'])+len(o['anchor']) if ks else 0)
    P={o['id']:pos(o) for o in items}
    for o in sorted(items,key=lambda o:P[o['id']],reverse=True):
        r=R[o['id']]; ins=md_ins(o,r)
        if not ins: continue
        a=o['anchor']; k,j=P[o['id']]
        if k<0: miss.append((o['id'],f,a)); continue
        l=lines[k]
        # avoid breaking a markdown link: if anchor ends inside [..](..), move after ')'
        m=re.search(r'\]\([^)]*$',l[:j])
        if m: j=l.index(')',j)+1 if ')' in l[j:] else j
        ins=ins.replace("|","\\|") if l.lstrip().startswith("|") else ins
        lines[k]=l[:j]+ins+l[j:]; log.append((o['id'],f))
    open(p,'w',encoding='utf-8').write('\n'.join(lines))
print('applied',len(log),'missed',len(miss)); json.dump(miss,open(W+'apply-missed.json','w'),ensure_ascii=False,indent=1)
for x in miss[:20]: print(x)
