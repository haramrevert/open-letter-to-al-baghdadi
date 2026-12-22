# Brief: hadith commentary links for the annotated page (22 Dec 2026)

The owner asked: link each hadith on the page to its commentary page, give the bāb (chapter) title and the collector's own remark, for every collection (Ibn Khuzayma, Ibn Ḥibbān and al-Ḥākim too).

Your slice: `sliceN.json` in this folder. Each item has `key` (collection:number as the page cites it), `notes` (page note ids), `page_links_near` (Shamela book/page links found next to the citation on the page), `context` (page text around the citation) and `earlier_record` (an earlier agent's findings: treat as leads only, re-read every page yourself).

## What to do for each item
1. Decide whether it is really a hadith citation (some hits are false: a volume number, a person named Aḥmad, a footnote). If not, return `{"key":..,"skip":"reason"}`.
2. Open the collection page on Shamela and confirm the number (say which numbering: al-Bukhārī Sulṭāniyya/Fatḥ book 1681 or al-Bughā book 735; Muslim ʿAbd al-Bāqī book 1727; Abū Dāwūd al-Arnaʾūṭ book 117359; Tirmidhī Shākir; etc.). Give the exact page link.
3. Bāb title, copied from the page. State who wrote it:
   - al-Bukhārī: his own tarjama (his remark on the hadith; quote it).
   - Muslim: headings are by later editors (al-Nawawī, followed by ʿAbd al-Bāqī). Never present one as Muslim's.
   - Abū Dāwūd, al-Tirmidhī, al-Nasāʾī, Ibn Mājah: their own headings.
   - Ibn Ḥibbān: his own «ذكر ...» heading. Ibn Khuzayma: his own «باب ...».
4. Collector's own remark, copied: al-Tirmidhī's grade line («هذا حديث حسن صحيح ...»), Abū Dāwūd's comment, al-Ḥākim's «صحيح على شرط ...» with al-Dhahabi's Talkhīṣ reply, al-Bayhaqī's comment, Ibn Khuzayma's/Ibn Ḥibbān's comment. If there is none, say "none".
5. Commentary page, with the exact Shamela page link and vol/page, and the passage that explains the very wording or point the page uses (copy the Arabic exactly, translate by meaning, mark omissions with …). Main commentaries:
   - al-Bukhārī: Ibn Ḥajar, Fatḥ al-bārī (book 1673). Use the page where he explains this hadith, not where he only mentions it; if he defers ("سيأتي"/"تقدم"), follow him to the place.
   - Muslim: al-Nawawī, Sharḥ Muslim (book 1711). Add al-Qāḍī ʿIyāḍ, Ikmāl al-muʿlim, only if al-Nawawī is silent on the point.
   - Abū Dāwūd: ʿAwn al-maʿbūd (book 5760); al-Khaṭṭābī's Maʿālim al-sunan where it speaks to the point.
   - al-Tirmidhī: al-Mubārakfūrī, Tuḥfat al-aḥwadhī (find the id).
   - al-Nasāʾī: al-Sindī's Ḥāshiya or al-Ityūbī's Dhakhīrat al-ʿuqbā (modern, mark it).
   - Ibn Mājah: al-Sindī's Ḥāshiya.
   - Ibn Ḥibbān, al-Ḥākim, Aḥmad, al-Bayhaqī: no classical sharḥ; give the editor's grading footnote (al-Arnaʾūṭ etc., modern, mark it) and al-Dhahabī for al-Ḥākim.
6. Say how the commentary bears on the page's use: `supports`, `qualifies` (adds a condition, a dissent or another reading the page omits) or `against`. Any `qualifies`/`against` goes in `issues` with one sentence on what the page should change.

## The owner's rules (apply them)
- A commentator's reading, ta'wīl or harm-weighing is an opinion: label it as his reading. Only a text or a chained athar is counter-evidence.
- Mark modern authors as modern. Every quote links to its exact page. Translate by meaning, unsoftened. Never quote from memory: copy from the page, or say "not found".
- Voice: "Mohammed", no honorifics, no em dashes (in your English).
- Grave sanctity is for Muslims only; separate deposition from armed revolt; say whether a harm (أذى) was physical or verbal when the commentary speaks to it.

## Tools
- Fetch a page: `curl -sL https://shamela.ws/book/<b>/<p>`; strip tags, strip diacritics `[\u064B-\u0652\u0670]` to match; page title (vol/page) is in the `"name":"ج.. - ص.."` JSON field. The page text sits after the last `أ + أ − التشكيل` and before `تحميل الصفحة التالية`.
- Search: `curl -sL -X POST https://shamela.ws/ajax/search --data-urlencode "term=<phrase>"` (add `--data-urlencode "books[]=<id>"` to limit to one book). Result links are in `href="https://shamela.ws/book/<b>/<p>"`.
- Wait about 1 s between requests. /mnt/project-files is a network mount: write only your output file, then re-read it after ~10 s.

## Output
Write `resultN.json` in this folder: a JSON list, one object per item:
```
{"key":"Muslim:1780","numbering":"ʿAbd al-Bāqī","collection_link":"https://shamela.ws/book/1727/4563",
 "bab":{"ar":"...","by":"later editors (al-Nawawī)","link":"..."},
 "remark":{"ar":"...","en":"...","link":"..."} or {"none":true},
 "commentary":[{"work":"al-Nawawī, Sharḥ Muslim","vol_page":"12/130","link":"...","ar":"...","en":"...","bears":"supports|qualifies|against","why":"..."}],
 "issues":["..."], "unchecked":"what you could not read"}
```
Return a short summary: counts, skipped keys, and every `qualifies`/`against` issue in one line each.
