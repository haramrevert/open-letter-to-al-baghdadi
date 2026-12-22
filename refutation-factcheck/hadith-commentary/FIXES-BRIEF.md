# Brief: body fixes from the hadith commentary pass (22 Dec 2026)

The commentary pass (result1-4.json in this folder, merged in /mnt/project-files/annotated-letter/source/ann/hadith.json) found points where a note's own text is wrong or incomplete. The commentary blocks already show each commentator's limiting reading ("adds a limit"), so do NOT rewrite notes for commentator opinions. Fix only factual errors in the note text: wrong attribution, wrong number or page, a grade given in part, a wording put in the wrong collection, a missing fact from the same report that changes its sense.

Candidates (verify each on Shamela before proposing; drop any that the note already gets right):
1. Aḥmad 16686: one of ʿAbd Allāh b. Aḥmad's additions (zawāʾid), not Aḥmad's own narration; editors (27/235) note al-Zuhrī hinted "they are of them" was abrogated; sound-chain parallel no. 16422.
2. Aḥmad 16424: the gloss the page quotes is al-Sindī's on no. 16422 (26/351, 26/355), introduced with «قيل».
3. al-Ḥākim 3218: the words are Ḥudhayfa's own, not Mohammed's.
4. al-Bukhārī 4514: in the Fatḥ numbering 4514 is the «وزاد عثمان بن صالح» addition with one unnamed informant (Ibn Ḥajar: possibly Ibn Lahīʿa).
5. Muslim 1695: «هلا تركتموه» is from Abū Dāwūd, not Muslim.
6. Ibn Mājah 3790: al-Arnaʾūṭ (4/706) grades the hadith ṣaḥīḥ by its other routes though this chain is weak, and notes a dispute whether it is Mohammed's or Abū al-Dardāʾ's words.
7. Muslim 970: al-Nawawī's comment is on Shamela 1711/1439 (labelled 7/27), not 7/36; check the printed page.
8. al-Tirmidhī 3780: cite al-Tirmidhī directly (Shākir 5/660, «حسن صحيح») rather than via al-Qurṭubī; heads displayed by al-Mukhtār's side.
9. Abū Dāwūd 4358: the same report says ʿUthmān asked for Ibn Abī Sarḥ's safety and Mohammed granted it.
10. Muslim 2906: placing it at the end of time is Ibn Ḥajar's reading; Muslim 2907 has «إنه سيكون من ذلك ما شاء الله. ثم يبعث الله ريحا طيبة».
11. al-Bukhārī 3004: Ibn Ḥajar (Fatḥ 6/141) gives the parental-consent rule as the majority (جمهور) view, with the condition that the parents are Muslim; al-Thawrī does not set it.
12. Abū Dāwūd 2682: the gloss on «المقلات» is al-Khaṭṭābī's (quoted by the editor), not Abū Dāwūd's remark.
13. Abū Dāwūd 2645: the bāb heading is from a manuscript margin per al-Arnaʾūṭ; the mursal remark is on 1726/3611.
14. al-Bukhārī 4369 vs 4269; Ḥākim and Bayhaqī 18150 (Abū Bakr's own instruction; chain stops at Ṣāliḥ b. Kaysān who never met him).
Also scan result1-4.json "issues" for any other factual error of this kind.

Source of note text: /mnt/project-files/annotated-letter/source/ann/final.json (do NOT edit it). Owner's rules: Mohammed by name, no honorifics, no em dashes, translate by meaning, every quote links to its exact Shamela page, modern authors marked modern.

Output: /mnt/project-files/refutation-factcheck/work/hadith-commentary/fixes.json, a list of {"note": id, "field": "body", "old": exact substring of the current body (must occur once), "new": replacement HTML in the same style (<span lang=ar dir=rtl>, <a class="bk" href=".." target="_blank" rel="noopener">), "why": one line, "evidence": [links]}. Keep each old string short but unique. Re-read the file 10 s after writing. Return a one-line summary per fix, plus candidates dropped and why.
