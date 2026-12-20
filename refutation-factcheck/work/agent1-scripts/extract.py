import json, re, sys, collections, html as H
from bs4 import BeautifulSoup, NavigableString, Tag
ROOT='/mnt/project-files/annotated-letter/'
SRC=ROOT+'source/'
page=open(ROOT+'letter-to-baghdadi-annotated.html',encoding='utf-8').read()
S=BeautifulSoup(page,'lxml')
final={n['id']:n for n in json.load(open(SRC+'ann/final.json',encoding='utf-8'))}
WI=json.load(open(SRC+'ann/wrong_in.json',encoding='utf-8'))

# ---------- letter text for letter-quote detection
AR_DIAC = re.compile(r'[\u0610-\u061A\u064B-\u065F\u0670\u06D6-\u06ED\u0640]')
AR_MAP = str.maketrans({'أ':'ا','إ':'ا','آ':'ا','ٱ':'ا','ى':'ي','ة':'ه','ؤ':'و','ئ':'ي','ء':''})
def nar(s):
    s=AR_DIAC.sub('',s).translate(AR_MAP)
    s=re.sub(r'[^\u0621-\u064A ]',' ',s); return re.sub(r' +',' ',s).strip()
def nen(s):
    s=s.lower().replace('’',"'").replace('‘',"'")
    s=re.sub(r"[^a-z0-9ʿʾāīūḥṣḍṭẓ ]",' ',s); return re.sub(r' +',' ',s).strip()
import glob
LAR=nar(' '.join(re.sub(r'\[\^[^\]]+\]','',open(f,encoding='utf-8').read()) for f in sorted(glob.glob(SRC+'ar/*.txt'))))
LEN=nen(re.sub(r'\[\^\d+\]','',open(SRC+'en_text.md',encoding='utf-8').read()) + ' '.join(' '.join(map(str,x)) if isinstance(x,list) else str(x) for x in json.load(open(SRC+'en_sign.json'))))

ARCH=re.compile(r'[\u0600-\u06FF]')
# ---------- linearise a block element
def linearise(el):
    """returns flat string with placeholders and side tables"""
    ars=[]; links=[]; its=[]; bolds=[]
    out=[]
    def walk(node, in_a=None, in_b=False):
        for c in node.children:
            if isinstance(c, NavigableString):
                t=str(c)
                if c.__class__.__name__ in ('Comment',): continue
                # Arabic outside lang=ar spans
                out.append(t); continue
            if not isinstance(c, Tag): continue
            if c.get('lang')=='ar':
                ars.append(c.get_text()); out.append(f'⟪AR{len(ars)-1}⟫'); continue
            if c.name=='a' and c.get('href'):
                links.append(dict(href=c['href'], text=c.get_text(), i=[x.get_text() for x in c.find_all('i')])); k=len(links)-1
                out.append(f'⟦L{k}⟧'); walk(c, in_a=k, in_b=in_b); out.append(f'⟦/L{k}⟧'); continue
            if c.name=='i' and in_a is None:
                its.append(c.get_text()); out.append(f'⟨I{len(its)-1}⟩'); walk(c,in_a,in_b); out.append('⟨/I⟩'); continue
            if c.name=='b':
                out.append('⟨B⟩'); walk(c,in_a,True); out.append('⟨/B⟩'); continue
            if c.name=='br': out.append(' '); continue
            walk(c,in_a,in_b)
    walk(el)
    return ''.join(out), ars, links, its

def plain(flat, ars, keep_ar=True):
    t=re.sub(r'⟪AR(\d+)⟫', lambda m: ('«'+ars[int(m[1])]+'»') if keep_ar else '[AR]', flat)
    t=re.sub(r'⟦/?L\d+⟧|⟨/?I\d*⟩|⟨/?B⟩','',t)
    return re.sub(r'\s+',' ',t).strip()

ABBR=r'(?:\bd|\bb|\bno|\bnos|\bp|\bpp|\bvol|\bvols|\bed|\beds|\bfn|\bfns|\bcf|\be\.g|\bi\.e|\bca|\bc|\bDr|\bHE|\bSt|\bvs|\bMr|\bMt|\bnn|\bn|\bal|\bQ|\bibid|\bet al|\bJr|\bProf|\bH|\bA\.H|\bU\.S|\bU\.K|\bU\.N)'
def sentences(flat):
    # split at . ? ! followed by space+capital/quote/placeholder, not after abbreviations or single initial
    res=[]; start=0
    for m in re.finditer(r'[.?!](?:[’”"\')\]]|⟨/[IB]\d*⟩|⟦/L\d+⟧)*\s+(?=[A-Z"“‘\'(⟪⟦⟨ʿĀĪŪḤṢḌṬẒ0-9])', flat):
        pre=flat[max(0,m.start()-12):m.start()]
        pre_c=re.sub(r'⟨/?[IB]\d*⟩|⟦/?L\d+⟧','',pre)
        if re.search(ABBR+r'$', pre_c) or re.search(r'(?:^|[\s(])[A-Z]$', pre_c): continue
        # inside parentheses depth?
        seg=flat[start:m.end()]
        if seg.count('(')>seg.count(')'): continue
        res.append(seg); start=m.end()
    if start<len(flat): res.append(flat[start:])
    return [s for s in res if s.strip()]

NAME=re.compile(r"(?:(?:[Ii]bn al-|[Ii]bn ʿAbd al-|[Aa]bū ʿAbd al-|[Aa]l-|[Ii]bn |[Aa]bū |[Aa]bu |Umm |Shaykh |Imam )(?:[A-ZʿʾĀĪŪḤṢḌṬẒ][^\s,;:.()'’”\"]*)(?: (?:ibn|b\.|bin|al-|Ibn)\s?[A-ZʿĀĪŪḤṢḌṬẒa-z][^\s,;:.()'’”\"]*)*|Mālik|Aḥmad|Khalīl|Riḍā|ʿAbduh|ʿUmar|ʿAlī|ʿĀʾisha|Abū Ḥanīfa|Bin Bayyah|Gomaa|Qaraḍāwī|al-Qaradawi|Shawqi Allam|McCants|ISIS|IS|the letter|The letter|the Permanent Committee|the Council of Senior Scholars|Ibn Taymiyya|Ibn Qudāma|Ibn Kathīr|Ibn Ḥajar|Ibn ʿĀshūr|Ibn ʿAbbās|Muslim|Mohammed|Lane|Lisān al-ʿArab)")
def speaker_of(prefix, prevsent, flat_links_texts):
    t=plain(prefix,[],False)
    for lt in flat_links_texts: t=t.replace(lt,' ')
    ms=[m[0] for m in NAME.finditer(t)]
    if ms: return ms[-1]
    t2=plain(prevsent,[],False)
    for lt in flat_links_texts: t2=t2.replace(lt,' ')
    ms=[m[0] for m in NAME.finditer(t2)]
    return (ms[-1]+' (prev. sentence)') if ms else ''

def grab_paren(s):
    """s begins (after whitespace) with '(' or a quote; return (translation, consumed_len)"""
    m=re.match(r'[\s»”]*',s); i=m.end()
    if i<len(s) and s[i]=='(':
        d=0
        for j in range(i,len(s)):
            if s[j]=='(': d+=1
            elif s[j]==')':
                d-=1
                if d==0:
                    inner=s[i+1:j].strip()
                    if re.match(r"^[\"“‘'«]",inner): return inner, j+1
                    return None,0
        return None,0
    if i<len(s) and s[i]==',' :
        r,c=grab_paren(s[i+1:])
        if r and re.match(r'\s*["“‘\']',s[i+1:]): return r, i+1+c
    if i<len(s) and s[i] in '"“‘\'':
        q=s[i]; close={'"':'"','“':'”','‘':'’',"'":"'"}[q]
        for m2 in re.finditer(re.escape(close), s[i+1:]):
            j=i+1+m2.start()
            nxt=s[j+1:j+2]
            if close=="'" and nxt and (nxt.isalpha()): continue
            return s[i:j+1], j+1
    return None,0

def strip_q(t):
    t=re.sub(r'⟦/?L\d+⟧|⟨/?[IB]\d*⟩','',t).strip()
    return t
CITPAT=re.compile(r"(?:\bQ\.?\s?\d{1,3}:\d{1,3}(?:[-–]\d{1,3})?|\b(?:[Ss]ūra|[Ss]urah)\s\d+|\b\d{1,2}/\d{1,4}(?:[-–]\d{1,4})?\b|\bnos?\.\s?\d[\d,\s–-]*|\bpp?\.\s?\d+(?:[-–]\d+)?|\b(?:vol\.|volume)\s?\d+|\b\d{1,3}:\d{1,3}(?:[-–]\d{1,3})?\b|\b(?:ḥadīth|hadith|Ḥadīth)\s(?:no\.\s)?\d+|(?:Bukhārī|Muslim|Abū Dāwūd|Tirmidhī|Nasāʾī|Ibn Mājah|Aḥmad|Ṭabarī|Musnad|Dārimī|Bayhaqī|Ḥākim|Ṭabarānī|Mālik)\s\d{2,5}\b)")
def unlinked_cits(sent_flat):
    t=re.sub(r'⟦L\d+⟧.*?⟦/L\d+⟧',' ',sent_flat)
    t=plain(t,[],False)
    out=[]
    for m in CITPAT.finditer(t):
        x=m[0]
        mm=re.match(r'(\d{1,4})/(\d{1,4})',x)
        pre=t[max(0,m.start()-4):m.start()]
        if mm:
            a,b=int(mm[1]),int(mm[2])
            if re.search(r'\b[db]\.\s?$|c\.\s?$',pre) or (a>60 and b>500) or (b>1000 and a>100): continue
            if a>60: continue
        out.append((x, t[max(0,m.start()-60):m.end()+20]))
    return out

def classify_ar(txt):
    n=nar(txt); w=len(n.split())
    inletter = len(n)>0 and (n in LAR)
    return w, inletter

def link_info(L):
    return dict(text=re.sub(r'\s+',' ',L['text']).strip(), url=L['href'], work=(L['i'][0] if L['i'] else ''))

TITLES=set()
for a in S.select('a[href] i'): TITLES.add(a.get_text().strip())
LOWTERMS={'hudud','jizya','jihad','fatwa','hijra','sunna','fiqh','usul','taqlid','takfir','kufr','shirk','ijma','qiyas','madhhab','sharia','mufti','ijtihad','mujtahid','dar al-islam','dar al-harb','khawarij','bayʿa','imam','caliph','ijaza'}
GL=json.load(open(SRC+'ann/cmp_glossary.json',encoding='utf-8'))
TERMS={g['translit'] for g in GL}|{'ijmāʿ','bulūgh','rasūl','rusul','jizya','ṣaghār','ṣāghirūn','taghallub','khurūj','ṣabī','ṣibyān','ḥarbī','ḥarbiyyūn','mukallaf','dhimmī','amān','istīlāʾ','muthla','riqq','sabī','sabāyā','ikrāh','irtidād','ridda','takfīr','walāʾ','barāʾ','ahl al-kitāb','majūs','shirk','kufr','fatwā','muftī','mujtahid','ijtihād','taqlīd','madhhab','muʿtamad','khilāfa','imāma','bayʿa','hijra','waṭan','jihād','qitāl','fiqh al-wāqiʿ','maṣlaḥa','ḍarūra','tatarrus','hudūd','ḥudūd','sunna','bidʿa','ghulūl','nasakh','naskh','mansūkh','nāsikh','sabab al-nuzūl'}
TERMRE=re.compile(r'(?<![\w-])(?:'+'|'.join(sorted((re.escape(t) for t in TERMS if len(t)>2), key=len, reverse=True))+r')(?![\w-])')
items=[]
def add(**kw):
    base=dict(id=None,location='',section='',type='',speaker_as_credited='',work='',citation_as_printed='',link=[],arabic='',english='',used_for='',notes='',context='')
    base.update(kw); items.append(base); return base

TRANSLIT_TERM=re.compile(r"^[a-zʿʾāīūḥṣḍṭẓġḏṯšA-ZʿĀĪŪḤṢḌṬẒ\-' ]+$")
def process_block(el, loc, section, unit, english_quotes=True):
    flat, ars, links, its = linearise(el)
    sents=sentences(flat)
    used_links=set(); prev=''
    blocktext=plain(flat,ars)
    for si,sent in enumerate(sents):
        sp=plain(sent,ars)
        sl=[int(x) for x in re.findall(r'⟦L(\d+)⟧',sent)]
        prevl=[int(x) for x in re.findall(r'⟦L(\d+)⟧',prev)]
        linktexts=[re.sub(r'\s+',' ',links[k]['text']).strip() for k in sl+prevl]
        consumed=[]
        sent_items=[]
        for m in re.finditer(r'⟪AR(\d+)⟫',sent):
            k=int(m[1]); txt=ars[k].strip()
            after=sent[m.end():]
            tr,cl=grab_paren(after)
            if tr: consumed.append(tr)
            pos='after'
            if not tr:
                # translation before: 'xxx' (AR) or 'xxx', AR
                mb=re.search(r"([\"“‘'][^\"“”‘’]{1,300}[\"”’'])\s*[(,:]?\s*$", sent[:m.start()])
                if mb and len(sent[:m.start()])-mb.end()<4: tr=mb[1]; consumed.append(tr); pos='before'
            w,inl=classify_ar(txt)
            if not tr and w<=3:
                pa=plain(after,ars,False)
                mg=re.match(r"^[\s»”]*(?:means|meaning|is|denotes|refers to)\s+([^.;:]{2,120})",pa) or re.match(r"^[\s»”]*,\s*((?:no|the|a|an)?\s?[a-z][^,.;:(]{1,60})[,.;]",pa)
                if mg: tr='(prose) '+mg[1].strip(); pos='prose-after'
            if w<=3: typ='arabic-term'
            else: typ='letter-quote' if inl else 'quote'
            cits=[k2 for k2 in sl]
            # prefer nearest preceding link in sentence, else following, else previous sentence
            before=[int(x) for x in re.findall(r'⟦L(\d+)⟧',sent[:m.start()])]
            afterl=[int(x) for x in re.findall(r'⟦L(\d+)⟧',sent[m.end():])]
            chosen=before[-1:] or afterl[:1] or prevl[-1:]
            src='same sentence' if (before or afterl) else ('previous sentence' if prevl else '')
            for c in chosen: used_links.add(c)
            ln=[link_info(links[c]) for c in chosen]+[link_info(links[c]) for c in (before+afterl) if c not in chosen]
            for c in before+afterl: used_links.add(c)
            # extend citation text with following 'to 19'
            cap=''
            if chosen:
                c=chosen[0]
                mm=re.search(r'⟦/L%d⟧(\s*(?:to|-|–)\s*\d+)'%c, flat)
                cap=ln[0]['text']+(mm[1] if mm else '')
                if len(ln)>1: cap+=' || also in sentence: '+' ; '.join(x['text'] for x in ln[1:])
            uc=unlinked_cits(sent)
            spk=speaker_of(sent[:m.start()], prev, linktexts)
            work=ln[0]['work'] if ln else ''
            if not work:
                ib=re.findall(r'⟨I(\d+)⟩',sent[:m.start()])
                if ib: work=its[int(ib[-1])]
            notes=[]
            if typ!='arabic-term' and not chosen: notes.append('quote without link')
            if src=='previous sentence': notes.append('link taken from previous sentence')
            if inl: notes.append('Arabic found verbatim in the letter text')
            if typ=='quote' and not tr: notes.append('no English translation given next to it')
            it=add(location=loc, section=section, type=typ, speaker_as_credited=spk, work=work,
                citation_as_printed=cap or (('(unlinked refs in same sentence) '+'; '.join(x for x,_ in uc)) if uc else ''), link=[x['url'] for x in ln],
                arabic=txt, english=strip_q(tr) if tr else '', used_for='', notes='; '.join(notes),
                context=sp[:700], _unit=unit, _trpos=pos if tr else '', _unlinked=[x for x,_ in uc])
            sent_items.append(it)
        # links not used by an Arabic quote -> citation items
        for c in sl:
            if c in used_links: continue
            used_links.add(c)
            L=link_info(links[c])
            mm=re.search(r'⟦/L%d⟧(\s*(?:to|-|–)\s*\d+)'%c, flat)
            add(location=loc, section=section, type='citation', work=L['work'], citation_as_printed=L['text']+(mm[1] if mm else ''),
                link=[L['url']], speaker_as_credited=speaker_of(sent[:sent.find('⟦L%d⟧'%c)], prev, linktexts), context=sp[:700], _unit=unit)
        # English quotes (not translations)
        if english_quotes:
            tmp=re.sub(r'⟪AR\d+⟫','[AR]',sent); tmp=re.sub(r'⟦/?L\d+⟧|⟨/?[IB]\d*⟩','',tmp)
            for tr in consumed:
                tmp=tmp.replace(strip_q(tr),' ')
            for m in re.finditer(r"“([^”]{3,})”|\"([^\"]{3,})\"|‘([^’]{3,})’|(?:(?<=[\s(\[])|^)'((?:[^']|'(?=[a-zA-Z]))+?)'(?=[\s,.;:)!?\]]|$)", tmp):
                q=next(g for g in m.groups() if g)
                if '[AR]' in q: continue
                if len(q.split())<2: continue
                inl = len(nen(q))>0 and nen(q) in LEN
                add(location=loc, section=section, type='letter-quote' if inl else 'quote', english=q.strip(),
                    speaker_as_credited=('the letter (English)' if inl else speaker_of(sent[:sent.find(q[:10])] if q[:10] in sent else '', prev, linktexts)),
                    notes=('English found verbatim in the letter' if inl else 'English-only quotation; speaker/source to be identified from context'),
                    context=sp[:700], _unit=unit, _eng=True)
        # Arabic outside spans (e.g. «...»)
        rawt=re.sub(r'⟪AR\d+⟫','',sent)
        for m in re.finditer(r'[\u0600-\u06FF][\u0600-\u06FF\s،؛]*[\u0600-\u06FF]|[\u0600-\u06FF]', rawt):
            txt=m[0].strip(); w,inl=classify_ar(txt)
            tr,_=grab_paren(rawt[m.end():].lstrip('»” ')) 
            add(location=loc, section=section, type='arabic-term' if w<=3 else ('letter-quote' if inl else 'quote'), arabic=txt,
                english=strip_q(tr) if tr else '', speaker_as_credited=speaker_of(rawt[:m.start()], prev, linktexts),
                notes='Arabic in plain text (not in a lang=ar span)'+('; found in letter' if inl else ''), context=sp[:700], _unit=unit)
        # italic transliterated terms (not book titles)
        for m in re.finditer(r'⟨I(\d+)⟩',sent):
            t=its[int(m[1])].strip()
            rest=plain(sent[m.end():],ars)[:40]
            rest=re.sub(r'^.*?⟨/I⟩','',sent[m.end():])
            rest_p=plain(rest,ars)
            if re.match(r'^\s*,?\s*(?:\d|vol|no\.|pp?\.|ed\.|\()?\s*\d', rest_p) : continue  # title + citation
            if len(t.split())>4: continue
            if not TRANSLIT_TERM.match(t): continue
            if t in TITLES or re.match(r'^(?:al-)?[A-ZĀĪŪḤṢḌṬẒ]', t.replace('al-','',1)) and t not in ('Siyāsa',) and not re.search(r'[a-zāīūḥṣḍṭẓʿ] [a-zāīūḥṣḍṭẓʿ]',t) and t[0].isupper() and len(t.split())<=1 and t.lower() not in LOWTERMS: continue
            if not re.search(r'[āīūḥṣḍṭẓʿʾ]', t) and t.lower() not in LOWTERMS: continue
            if re.match(r"^(?:al-)?[A-ZĀĪŪḤṢḌṬẒ]", t) and t not in ('Siyāsa',): continue
            gl,_=grab_paren(rest)
            if not gl:
                pre=plain(sent[:m.start()],ars)
                if pre.rstrip().endswith('('):
                    gl='(before) '+' '.join(pre.rstrip()[:-1].split()[-8:])
            add(location=loc, section=section, type='arabic-term', arabic='', english=strip_q(gl) if gl else '', work='',
                notes='transliterated term (italic)'+('' if gl else '; no adjacent gloss (may be a title or plain use)'), context=sp[:700], _unit=unit, _translit=t)
        # supplementary: known transliterated terms in roman text with an adjacent gloss
        ptxt=plain(re.sub(r'⟨I\d+⟩.*?⟨/I⟩','',sent),ars,False)
        for m in TERMRE.finditer(ptxt):
            gl,_=grab_paren(ptxt[m.end():])
            if gl and re.match(r'\s*\(',ptxt[m.end():]):
                add(location=loc, section=section, type='arabic-term', english=strip_q(gl), notes='transliterated term in roman text with gloss', context=sp[:700], _unit=unit, _translit=m[0])
        # unlinked citations not attached to quotes
        if not sent_items:
            for x,ctx in unlinked_cits(sent):
                add(location=loc, section=section, type='citation', citation_as_printed=x, notes='citation printed without link', context=sp[:700], _unit=unit)
        # claim: sentence with no quote and no link
        if not sent_items and not sl:
            add(location=loc, section=section, type='claim', english='', used_for=sp[:700], context=sp[:700], _unit=unit, _claim=True)
        for it in sent_items: it['used_for']=sp[:400]
        prev=sent

def blocks(container):
    out=[]
    for el in container.find_all(['p','li','dd','dt','td','h3','h4']):
        if el.find(['p','li','dd','td']) : continue
        out.append(el)
    if not out: out=[container]
    return out

# ---------- walk the page in order
hero=S.select_one('section.hero')
card=hero.select('div.card')[0]
add(location='page-intro (hero lede)', section='hero', type='verdict', english=hero.select_one('p.lede').get_text(' ',strip=True), _unit='hero')
add(location='page-intro (finding in brief)', section='hero', type='verdict', english=card.find('p').get_text(' ',strip=True), _unit='hero')
for k,li in enumerate(card.select('li')):
    add(location=f'page-intro (finding in brief) point {k+1}', section='hero', type='verdict', english=li.get_text(' ',strip=True), _unit='hero')

for sec in S.select('section.lsec'):
    sid=sec['data-sec']
    v=sec.select_one('.verdict')
    if v:
        add(location=f'section-verdict:{sid}', section=sid, type='verdict', english=v.get_text(' ',strip=True).replace('Our reading ','',1), _unit='sv-'+sid)
    for li in sec.select('li.note'):
        nid=li['data-id']; num=li['value']; loc=f'note {num} ({nid})'
        n=final[nid]; w=WI.get(nid,{})
        add(location=loc, section=sid, type='verdict', english=n['title'], used_for=f"cat={n['cat']}; severity={n['severity']}; wrong_in={w.get('wrong_in')}; verdict_line={w.get('verdict_line','')}; basis={w.get('basis','')}", _unit=nid, _note=nid)
        for k,rl in enumerate(w.get('redline',[])):
            add(location=loc+f' redline {k+1}', section=sid, type='claim', english=f"strike ({rl['lang']}): {rl['strike']}  ->  fix: {rl['fix']}", used_for='redline shown in the letter text', arabic=rl['strike'] if rl['lang']=='ar' else '', _unit=nid, _note=nid)
        # basis may contain Arabic
        for m in re.finditer(r'[\u0600-\u06FF][\u0600-\u06FF\s،]*', w.get('basis','')):
            add(location=loc+' basis', section=sid, type='arabic-term' if len(m[0].split())<=3 else 'letter-quote', arabic=m[0].strip(), context=w.get('basis',''), _unit=nid, _note=nid, notes='Arabic in the verdict basis line')
        for b in blocks(li.select_one('.nbody')):
            process_block(b, loc, sid, nid)
        for k,s in enumerate(n.get('sources') or []):
            add(location=loc+f' sources[{k+1}]', section=sid, type='citation', citation_as_printed=s, notes='Sources list entry', _unit=nid, _note=nid, _srclist=True,
                link=(re.findall(r'href="([^"]+)"',s) or re.findall(r'(?:https?://)?(?:shamela\.ws|sunnah\.com|quran\.com|[a-z0-9.-]+\.(?:com|org|net))/[^\s);,<"]*',s)))
            if '<a' in s: items[-1]['notes']+='; RAW HTML shown as literal text in the Sources list (render_note escapes it)'
        for it in items:
            if it.get('_unit')==nid: it['_note']=nid

# appendices
for app in S.select('section.app'):
    aid=app['id']
    h2=app.find('h2')
    if aid=='app-ranking':
        for el in app.find_all(['div','h3','dl','table'],recursive=False) + []:
            pass
        for p in app.select('div.prose p'):
            process_block(p, f'{aid} prose', aid, aid+'-prose'+str(hash(p.get_text())%7))
        for i,tr in enumerate(app.select('table.sigtab tbody tr')):
            tds=tr.find_all('td'); a=tr.find('a')
            add(location=f'{aid} row {i+1}', section=aid, type='claim', speaker_as_credited='', arabic=tds[1].find('span',attrs={'lang':'ar'}).get_text() if tds[1].find('span',attrs={'lang':'ar'}) else '',
                english=' | '.join(td.get_text(' ',strip=True) for td in tds[:5]), link=[a['href']] if a else [], used_for='signatory ranking row: training / meets bar / verdict', notes='' if a else 'row without source link', _unit=f'{aid}-rows{i//20}')
        for i,gi in enumerate(app.select('dl.gloss div.gi')):
            process_block(gi.find('dd'), f'{aid} method_audit {i+1} ({gi.find("dt").get_text(" ",strip=True)})', aid, f'{aid}-audit')
    elif aid=='app-critics':
        for p in app.find_all(['div','p'],recursive=False):
            if p.name=='div' and 'prose' not in (p.get('class') or []): continue
            for b in blocks(p): process_block(b, f'{aid} prose', aid, aid+'-prose')
        tabs=app.select('table')
        for i,tr in enumerate(tabs[0].select('tbody tr')):
            tds=tr.find_all('td'); a=tr.find('a')
            add(location=f'{aid} critics row {i+1}', section=aid, type='quote' if re.search(r'["“«]',tds[3].get_text()) else 'claim', speaker_as_credited=tds[0].get_text(strip=True),
                english=tds[3].get_text(' ',strip=True), used_for=f"critic: tier {tds[1].get_text()} | {tds[2].get_text(' ',strip=True)} | date {tds[4].get_text()}", link=[a['href']] if a else [], citation_as_printed=tds[4].get_text(), notes='' if a else 'row without source link', _unit=f'{aid}-critics')
            for m in re.finditer(r'[\u0600-\u06FF][\u0600-\u06FF\s،]*[\u0600-\u06FF]', tds[3].get_text()):
                items[-1]['arabic']+=(' | ' if items[-1]['arabic'] else '')+m[0]
        for i,tr in enumerate(tabs[1].select('tbody tr')):
            tds=tr.find_all('td')
            hrefs=[a['href'] for a in tr.find_all('a')]
            add(location=f'{aid} silent row {i+1}', section=aid, type='claim', speaker_as_credited=tds[0].get_text(strip=True), english=tds[3].get_text(' ',strip=True),
                used_for=f"silent senior scholar: office {tds[1].get_text(' ',strip=True)} | tier {tds[2].get_text()}", link=hrefs, notes='' if hrefs else 'row without source link', _unit=f'{aid}-silent')
            for m in re.finditer(r'[\u0600-\u06FF][\u0600-\u06FF\s،]*[\u0600-\u06FF]', tds[3].get_text()):
                items[-1]['arabic']+=(' | ' if items[-1]['arabic'] else '')+m[0]
                items[-1]['type']='quote'
    elif aid=='app-origins':
        for p in app.select('div.prose'):
            for b in blocks(p): process_block(b, f'{aid} prose', aid, aid+'-prose')
        for i,tr in enumerate(app.select('tbody tr')):
            tds=tr.find_all('td')
            add(location=f'{aid} row {i+1}', section=aid, type='claim', english=' || '.join(td.get_text(' ',strip=True) for td in tds), used_for='origin of a letter claim (claim | letter section | earliest source | who spread it)', _unit=f'{aid}-r{i}')
            for a in tr.find_all('a'):
                add(location=f'{aid} row {i+1}', section=aid, type='citation', citation_as_printed=a.get_text(' ',strip=True), link=[a['href']], context=a.find_parent('td').get_text(' ',strip=True)[:600], _unit=f'{aid}-r{i}')
            uc=set()
            for td in tds:
                tmp=BeautifulSoup(str(td),'lxml')
                for a in tmp.find_all('a'): a.decompose()
                for x,ctx in unlinked_cits(tmp.get_text(' ')):
                    if x in uc: continue
                    uc.add(x); add(location=f'{aid} row {i+1}', section=aid, type='citation', citation_as_printed=x, notes='citation printed without link', context=ctx, _unit=f'{aid}-r{i}')
    elif aid=='app-glossary':
        for i,gi in enumerate(app.select('div.gi')):
            dt=gi.find('dt')
            add(location=f'{aid} {i+1}', section=aid, type='arabic-term', arabic=dt.find('span',class_='gar').get_text(), english=dt.find('span',class_='gen').get_text()+' :: '+gi.find('dd').get_text(' ',strip=True),
                used_for='glossary entry', _translit=dt.find('i').get_text(), _unit=f'{aid}-{i//15}')
    elif aid=='app-citations':
        for i,tr in enumerate(app.select('tbody tr')):
            tds=tr.find_all('td')
            add(location=f'{aid} row {i+1}', section=aid, type='citation', speaker_as_credited='the letter', citation_as_printed=tds[1].get_text(' ',strip=True),
                link=[a['href'] for a in tds[1].find_all('a')]+[a['href'] for a in tds[3].find_all('a') if not a['href'].startswith('#')],
                used_for=f"where: {tds[0].get_text()} | result: {tds[2].get_text()} | note: {tds[3].get_text(' ',strip=True)}", notes='letter citation as checked by the page', _unit=f'{aid}-{i//25}')
            for m in re.finditer(r'[\u0600-\u06FF][\u0600-\u06FF\s،]*[\u0600-\u06FF]', tds[3].get_text()):
                items[-1]['arabic']+=(' | ' if items[-1]['arabic'] else '')+m[0]
    elif aid=='app-method':
        for b in blocks(app): process_block(b, f'{aid}', aid, aid)
    else:  # app-arabic, app-ibnashur
        for b in blocks(app):
            if b.name=='td':
                continue
            process_block(b, f'{aid} prose', aid, aid+'-prose')
        for i,tr in enumerate(app.select('tbody tr')):
            tds=tr.find_all('td')
            add(location=f'{aid} table row {i+1}', section=aid, type='claim', english=' | '.join(td.get_text(' ',strip=True) for td in tds), link=[a['href'] for a in tr.find_all('a')], used_for='appendix table row', _unit=f'{aid}-t{i//10}')
            for a in tr.find_all('a'):
                add(location=f'{aid} table row {i+1}', section=aid, type='citation', citation_as_printed=a.get_text(' ',strip=True), link=[a['href']], context=' | '.join(td.get_text(' ',strip=True) for td in tds)[:500], _unit=f'{aid}-t{i//10}')
            for m in re.finditer(r'[\u0600-\u06FF][\u0600-\u06FF\s،]*[\u0600-\u06FF]', tr.get_text()):
                add(location=f'{aid} table row {i+1}', section=aid, type='quote' if len(m[0].split())>3 else 'arabic-term', arabic=m[0], context=tr.get_text(' ',strip=True)[:500], notes='Arabic in table cell', _unit=f'{aid}-t{i//10}')

# intro/cover template text (finding in brief, method)
intro=S.select_one('.intro, #intro, header.cover, .hero')
json.dump(items, open('/home/user/work/raw_items.json','w'), ensure_ascii=False, indent=0)
print(len(items), collections.Counter(i['type'] for i in items))
