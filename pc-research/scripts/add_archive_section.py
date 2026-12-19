"""Append the archive section (E) to fawzan.txt and point A/B entries to it."""
import json, sys
from urllib.parse import quote
sys.stdout.reconfigure(encoding='utf-8')
P = 'D:/claude/baghdadi-letter/fawzan.txt'
t = open(P, encoding='utf-8-sig').read()
if '\nE. ARCHIVED COPIES' in t: sys.exit('already added')
m = json.load(open('D:/claude/baghdadi-letter/raw/fawzan/meta_ftawa-alfwzan-alomda.json', encoding='utf-8'))
clip = {n: next(f for f in m['files'] if f['name'].startswith(f'[{n} ') and f['name'].endswith('.mp3')) for n in (2201, 2194, 2195, 2889)}
L = lambda n: f"https://archive.org/download/ftawa-alfwzan-alomda/{quote(clip[n]['name'])} ({float(clip[n]['length']):.0f} s)"
t = t.replace('SOURCE CHECK (19 Dec 2026)', 'SOURCE CHECK (19 Dec 2026)\nCITE THE ARCHIVED LINKS IN SECTION E, not live pages (owner instruction, 19 Dec 2026).', 1)
t = t.rstrip() + f"""

E. ARCHIVED COPIES TO CITE (added 19 Dec 2026)
E1. Slavery Q&A (A2). Recording of each answer on the Internet Archive, matched by question. I have not listened to them; wording is from the Word file in the same item.
(a) "false talk" = question 2201: {L(2201)}
(b) captured women and children = question 2194: {L(2194)}
(c) the chapter on manumission = question 2195: {L(2195)}
(d) gangs, ruler-run jihad = question 2889: {L(2889)}
E2. Al-Kaba'ir lesson (A1). Full recording of the lesson dated 04-08-1429 AH (84 min): https://archive.org/details/11-08-1429_202305 (file name ends 04-08-1429هـ.mp4). Matched by date only; the position of the passage inside it has not been located. No Wayback capture of the YouTube clip was listed.
E3. Uncaptioned clips (A3). Wayback has the PAGE (title, date), not the video:
soN0JDj4_Ls: https://web.archive.org/web/20210211094707/https://www.youtube.com/watch?v=soN0JDj4_Ls
LVANvx0z39U: https://web.archive.org/web/20201224002004/https://www.youtube.com/watch?v=LVANvx0z39U
_egfIJGtAmI: no capture listed.
Full Fath al-Majid lesson recordings, where the original wording may be: https://archive.org/details/islami-158_202310 , https://archive.org/details/Fateh.Elmajeed.Fawzan , https://archive.org/details/fath-al-majeed-salih-al-fawzan . Not listened to.
E4. Secondhand reports: B1 is already archived.
B2: https://web.archive.org/web/20230930171118/https://www.wnd.com/2003/11/21700/
B3: https://web.archive.org/web/20260126025602/https://www.aljazeera.net/opinions/2015/1/3/{quote('إباحة-الرق-بين-البغدادي-ومناظريه')} (quote present in this copy)
B4 (Muwatin): no archived copy found.
E5. His site (C1-C7): all seven links were already Wayback copies. Re-fetched 19 Dec 2026; the quoted wording was found on each page.

F. WHAT HAPPENED TO HIS ONLINE ARCHIVE
- Appointed Grand Mufti 22 Oct 2025.
- Wayback captures of his Arabic home page continue monthly to 2 Mar 2026. On 12 Apr 2026 it redirects to the web host's "account suspended" page: https://web.archive.org/web/20260412153032/https://www.alfawzan.af.org.sa/ar
- The Islamic Information, 3 Apr 2026, says he deleted his site and accounts: https://theislamicinformation.com/news/saudi-grand-mufti-al-fawzan-deletes-all-online-fatwas-accounts-and-content-from-the-internet/
- Arabi21, 4 Apr 2026, reports the disappearance, says deliberate deletion is speculation and that there was no official comment: https://arabi21.com/storyamp/1749486/
- So: the disappearance is documented; who did it and why is not. The site may also have been suspended for other reasons.
- The four YouTube clips cited here still resolved on 19 Dec 2026. His live site answers, but with an expired certificate, so I did not read it.

G. NEW SECONDHAND LEAD
Al-Bawaba News, 27 Mar 2023, attributes a fatwa to him with no source or date: https://www.albawabhnews.com/4778014 (no archived copy)
«إن الإسلام لم يحرم سبي النساء ومن ينادي بتحريم السبي هو جاهل وملحد، إن هذا الحكم مرتبط بالقرآن ولا يمكن إلغاؤه طالما استمر الجهاد في سبيل الله»
It says the text circulates on extremist-linked accounts. Do not use as his words.

H. SEARCH OF ARCHIVED SITE INDEXES
Read 50 of 697 archived index pages (564 distinct page titles). No title mentions slavery or captives. The rest could not be read: the Wayback Machine throttled and briefly refused my connections. This is not proof of absence.
"""
open(P, 'w', encoding='utf-8-sig').write(t)
for n in clip: print(n, L(n))
