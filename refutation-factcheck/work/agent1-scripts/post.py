import json, re, collections
from urllib.parse import urlparse
it=json.load(open('/home/user/work/raw_items.json'))
AR_DIAC = re.compile(r'[\u0610-\u061A\u064B-\u065F\u0670\u06D6-\u06ED\u0640]')
AR_MAP = str.maketrans({'أ':'ا','إ':'ا','آ':'ا','ٱ':'ا','ى':'ي','ة':'ه','ؤ':'و','ئ':'ي','ء':''})
def nar(s):
    s=AR_DIAC.sub('',s).translate(AR_MAP); s=re.sub(r'[^\u0621-\u064A ]',' ',s); return re.sub(r' +',' ',s).strip()
def nen(s): return re.sub(r'[^a-z0-9 ]','',re.sub(r'\s+',' ',s.lower())).strip()
SEC=re.compile(r"quoted by|quotes|quoting|reports? (?:it )?from|citing|cited (?:by|in|from)|as cited|in (?:his|the) commentary|commentary|editor|footnote|muḥaqqiq|matn|sharḥ|Sharḥ|ḥāshiya|Ḥāshiya|transmits|reports that|relays|attributes|reported from|on the authority")
HAD=re.compile(r"Bukhārī|Muslim\b|Ṣaḥīḥ|Ibn Ḥibbān|Ibn Khuzayma|Mustadrak|al-Ḥākim|Abū Dāwūd|Tirmidhī|Nasāʾī|Ibn Mājah|Musnad|Muwaṭṭaʾ|Dāraquṭnī|Bayhaqī|ṭabarānī|Ṭabarānī|Ibn Abī Shayba|ʿAbd al-Razzāq|Dārimī|Saʿīd ibn Manṣūr|Abū ʿAwāna|Ḍiyāʾ")
SAHIH=re.compile(r"Bukhārī|Muslim\b|Ibn Ḥibbān|Ibn Khuzayma|Mustadrak|al-Ḥākim|Abū ʿAwāna|al-Mukhtāra|Ḍiyāʾ")
VW=re.compile(r"\b(Accurate|False|Split|incomplete|[Ss]upports? the letter|supports the first|Misrepresents|right|wrong|[Cc]orrect|Mostly for|Partly|Overstated|Unsupported|Mixed|True)\b")
for x in it:
    if x['type']=='claim' and len(x['used_for'].split())<=6 and VW.search(x['used_for']):
        x['type']='verdict'; x['notes']=(x['notes']+'; ' if x['notes'] else '')+'sub-verdict sentence inside the note body'
for x in it:
    ctx=x.get('context') or x.get('used_for') or ''
    fl=[x['notes']] if x['notes'] else []
    if x['type'] in('quote','letter-quote') :
        if SEC.search(ctx): fl.append('SPEAKER-CHECK: sentence has secondary-attribution wording ("%s")'%SEC.search(ctx)[0])
    if x['type'] in('quote','citation','letter-quote'):
        hm=HAD.findall(ctx+' '+x['citation_as_printed'])
        if hm and (re.search(r'\bno\.|\d{2,5}',ctx+x['citation_as_printed'])):
            x['hadith_collection']=sorted(set(hm))
            if SAHIH.search(' '.join(hm)): fl.append('ṢAḤĪḤ-COLLECTION hadith: collector\'s own comment to be added/checked (%s)'%', '.join(sorted(set(SAHIH.findall(' '.join(hm))))))
            if 'Bukhārī' in hm and not re.search(r'Fatḥ|\d+\s*[/(]\s*\d+|Sulṭāniyya|both|=|\(\d+\)',ctx+x['citation_as_printed']): fl.append('Bukhārī number: only one numbering printed?')
    for u in x['link']:
        p=urlparse(u if '://' in u else 'https://'+u)
        if 'shamela.ws' in p.netloc:
            if not re.match(r'^/book/\d+/\d+',p.path): fl.append('LINK to book home or non-page shamela path: '+u)
        elif x['type']!='claim' or x['section'] not in ('app-ranking','app-critics'):
            pass
    x['notes']='; '.join(f for f in fl if f)
# page-number sanity: printed vol/page vs shamela page id
for x in it:
    cp=x['citation_as_printed'].split('||')[0]
    m=re.search(r'\b(\d{1,2})/(\d{1,4})\b',cp)
    if m and x['link']:
        u=x['link'][0]; mm=re.search(r'shamela\.ws/book/\d+/(\d+)',u)
        if mm:
            vol,pg,sid=int(m[1]),int(m[2]),int(mm[1])
            if (vol==1 and sid+40<pg) or (vol>1 and sid<pg-5):
                x['notes']+=('; ' if x['notes'] else '')+f'LINK-PAGE? shamela page {sid} is lower than printed {vol}/{pg}'
# ids, chunking
units=[]; seen={}
for x in it:
    u=x['_unit']
    if u not in seen: seen[u]=len(units); units.append(u)
w=collections.Counter(); 
for x in it:
    if x['type'] in('quote','citation','letter-quote'): w[x['_unit']]+=1
total=sum(w.values()); target=total/6
chunk={}; c=0; acc=0
for u in units:
    if acc>=target*(c+1) and c<5: c+=1
    chunk[u]='ABCDEF'[c]; acc+=w[u]
out=[]
for i,x in enumerate(it,1):
    x['id']=f'I{i:04d}'; x['chunk']=chunk[x['_unit']]
    if x.get('_translit'): x['arabic_translit']=x['_translit']
    if x['type']=='verdict' and x['location'].startswith('note'): pass
    o={k:x.get(k,'') for k in ['id','chunk','location','section','type','speaker_as_credited','work','citation_as_printed','link','arabic','arabic_translit','english','used_for','notes','context','hadith_collection']}
    if not o['hadith_collection']: o.pop('hadith_collection')
    if not o['arabic_translit']: o.pop('arabic_translit')
    if o['context']==o['used_for']: o['context']=''
    out.append(o)
json.dump(out, open('/home/user/work/01-items.json','w'), ensure_ascii=False, indent=1)
print(len(out))
cc=collections.Counter((o['chunk'],o['type']) for o in out)
for ch in 'ABCDEF': print(ch, {t:cc[(ch,t)] for t in ['quote','letter-quote','citation','arabic-term','claim','verdict']}, sum(w[u] for u in units if chunk[u]==ch))
