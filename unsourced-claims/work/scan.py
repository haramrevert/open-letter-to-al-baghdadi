import re,json,sys,os,glob,hashlib
B='/mnt/project-files/'
reports=['audit/Letter_to_Baghdadi_audit.md','audit/review-parts-D-E-F.md',
'asbab-al-nuzul/asbab-al-nuzul-findings.md','asbab-al-nuzul/asbab-compulsion.md','asbab-al-nuzul/asbab-warfare.md','asbab-al-nuzul/ibnashur-reception.md','asbab-al-nuzul/review-where-the-claims-come-from.md','asbab-al-nuzul/trace-coercion.md','asbab-al-nuzul/trace-jihad.md','asbab-al-nuzul/trace-misc.md','asbab-al-nuzul/where-the-claims-come-from.md',
'classical-quotes/classical-quotes-audit.md','corrections/rebellion-and-homeland-correction.md',
'executive-summary/executive-summary-24-points.md','executive-summary/review-executive-summary.md',
'faisal-rebuttal/faisal-rebuttal-assessment.md','fiqh-terms/letter-fiqh-terms-dictionary-check.md',
'isis-method/isis-method-vs-letter.md','isis-method/review-isis-method.md','letter-comparison/arabic-vs-english-comparison.md',
'letter-refusals/refusers-critics-and-silent-scholars.md','letter-refusals/review-refusals-and-contradictors.md','letter-refusals/later-signatories-174.md',
'mohammed-precedents/mohammed-precedents-vs-letter.md','mohammed-precedents/review.md',
'signatory-qualifications/signatories-and-baghdadi-qualifications.md','signatory-qualifications/review-signatories.md']
URL=re.compile(r'https?://\S+')
CIT=re.compile(r'(\b\d{1,2}\s*/\s*\d{1,4}\b|\bp\.\s*\d|\bpp\.|\bvol\.|\bno\.\s*\d|\bḥadīth\s+\d|\bhadith\s+\d|«|[\u0600-\u06FF]{3,}.*[\u0600-\u06FF]{3,}|Ṣaḥīḥ|Sahih|Sunan|Musnad|Mughn|Majmū|Majmu|Tafs[iī]r|Fatḥ|Fath al|Mabs[uū]t|Rawḍa|Rawda|al-Umm|Muwaṭṭa|Siyar|Ṭabar|Tabari|Ibn Kath|Ibn Hish|Wāqid|Waqidi|Ibn Sa|Zād|Zad al)',re.I)
BOOKONLY=re.compile(r'shamela\.ws/book/\d+/?(?=[\s\)\]>"\'.,;]|$)')
def units(text):
    cur=[];head=''
    for ln in text.split('\n'):
        s=ln.strip()
        if s.startswith('#'):
            if cur: yield head,'\n'.join(cur); cur=[]
            head=s.lstrip('#').strip(); continue
        if not s:
            if cur: yield head,'\n'.join(cur); cur=[]
            continue
        if (s.startswith('|') or re.match(r'^([-*]|\d+\.)\s',s)) and cur and not cur[-1].strip().startswith(('|','-','*')) is False:
            yield head,'\n'.join(cur); cur=[]
        if s.startswith('|') or re.match(r'^([-*]|\d+\.)\s',s):
            if cur: yield head,'\n'.join(cur); cur=[]
        cur.append(s)
    if cur: yield head,'\n'.join(cur)
out=[];n=0
for r in reports:
    p=B+r
    if not os.path.exists(p): print('MISSING',r);continue
    t=open(p,encoding='utf-8').read()
    lines=t.split('\n')
    for h,u in units(t):
        if re.match(r'^\|[\s:|-]+\|?$',u): continue
        if len(u)<40: continue
        hasurl=bool(URL.search(u)); bo=bool(BOOKONLY.search(u))
        if (not hasurl and CIT.search(u)) or bo:
            n+=1
            # line no
            first=u.split('\n')[0][:60]
            ln=next((i+1 for i,l in enumerate(lines) if first in l),0)
            out.append({'file':r,'line':ln,'section':h[:120],'kind':'book-only-link' if bo else 'no-link','text':u[:1500]})
fin=json.load(open(B+'annotated-letter/source/ann/final.json'))
for a in fin:
    s=json.dumps(a.get('sources',[]),ensure_ascii=False)+a.get('body','')
    if not URL.search(s):
        out.append({'file':'annotated-letter/source/ann/final.json','line':0,'section':a['id'],'kind':'note-no-link','text':re.sub('<[^>]+>','',a.get('body',''))[:1500]})
    elif BOOKONLY.search(s):
        out.append({'file':'annotated-letter/source/ann/final.json','line':0,'section':a['id'],'kind':'note-book-only','text':re.sub('<[^>]+>','',a.get('body',''))[:1500]})
json.dump(out,open('candidates.json','w'),ensure_ascii=False,indent=1)
from collections import Counter
print(len(out));print(Counter(o['file'] for o in out).most_common());print(Counter(o['kind'] for o in out))
