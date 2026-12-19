import re,sys
sys.stdout.reconfigure(encoding='utf-8')
D=r'D:\claude\baghdadi-letter\raw\fawzan'
for n in (1,2,3,4):
    t=open(D+fr'\sharh_vol{n}.txt',encoding='utf-8',errors='replace').read()
    t=re.sub(r'\s+',' ',re.sub('[\u064b-\u0652\u0640]','',t)).replace('ی','ي').replace('ک','ك')
    print('== VOL',n,'جهاد:',t.count('جهاد'))
    for k,w in ((r'(?:جزء من (?:الإسلام|الاسلام|الجهاد)|ما بقي (?:الإسلام|الجهاد)|الاسترقاق|استرقاق|ملك اليمين|ملكت أيمان)',350),(r'(?<![\u0621-\u064a])(?:الرق|للرق|الرقيق|الأرقاء)(?![\u0621-\u064a])',160)):
        for m in list(re.finditer(k,t))[:12]: print(f'[{m.start()*100/len(t):.1f}%] {m[0]} ::',t[max(0,m.start()-w):m.end()+w],'\n')