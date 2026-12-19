import re,html,sys
sys.stdout.reconfigure(encoding='utf-8')
for f in ('ahewar2','wiki_ar','state2003'):
    try: t=open(r'D:\claude\baghdadi-letter\raw\fawzan\\'+f+'.html',encoding='utf-8').read()
    except OSError as e: print(f,e); continue
    t=re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',re.sub(r'(?is)<(script|style).*?</\1>','',t)))); print('==',f,len(t)); last=-999
    for m in re.finditer('\u0627\u0644\u0631\u0642 |\u0639\u0628\u0648\u062f\u064a\u0629 \u062c\u0632\u0621|Fawzan|slavery is',t):
        if m.start()-last>700: print('-',t[max(0,m.start()-200):m.start()+700]); last=m.start()