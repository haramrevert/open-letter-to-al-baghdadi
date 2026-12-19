import re,html,sys
sys.stdout.reconfigure(encoding='utf-8')
D=r'D:\claude\baghdadi-letter\raw\fawzan'
def T(f):
    t=open(D+'\\'+f+'.html',encoding='utf-8').read()
    return re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',re.sub(r'(?is)<(script|style).*?</\1>','',t))))
t=T('n16032')
for m in list(re.finditer(r'القباب|هدم',t)): pass
L=[m.start() for m in re.finditer(r'القباب|هدم|بهدم',t)]; print(len(L)); 
if L: print(t[max(0,L[0]-600):L[-1]+700][:6500])
print('=== NAWAQID'); t=T('n16211')
for m in list(re.finditer(r'(?:لم ي[ُ]?كف|شك في كفر)',t))[:2]: print(t[max(0,m.start()-300):m.start()+2500],'\n---')