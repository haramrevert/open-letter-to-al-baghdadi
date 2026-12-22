# Final review brief: the annotated refutation page (22 Dec 2026)

The owner asked for one more full check of the final paper: "check thoroughly to make sure it has no mistakes ... having everything correct is extremely important." The paper is an annotated side-by-side page of the 2014 "Open Letter to al-Baghdadi" (Arabic and English), with 235 notes that test the letter's claims against the classical sources, plus appendices. You are an independent reviewer: you did not write it. Your slice is `sliceNN.json` (notes) or `sliceNN.html` (appendices) in this folder.

The letter's own text, if you need to check what a note says the letter says: /mnt/project-files/annotated-letter/source/ar/ and the English en_text.md one level up from ann/ (in /mnt/project-files/annotated-letter/source/). A note's `en` and `ar` fields are the spans of the letter it comments on.

## What to check, for every note
1. **Quotes.** Open every linked page (Shamela, archive.org) and confirm that each Arabic quotation is on that page, word for word (ignore vocalisation), and that the page is the right volume/page as stated. Read the surrounding passage: is the speaker who the note says (author, the author quoting someone else, the matn vs the commentary, an editor's footnote)? Does the quote stop before a condition, an exception, a dissent or the author's own contrary view?
2. **Translations.** Word by word for the shāhid, then whole-sentence meaning. Unsoftened and not overstated. Classical words in their classical sense (Lisān etc.), not modern.
3. **Attributions and facts.** Names, death dates, schools, book titles, editions, hadith numbers (al-Bukhārī Sulṭāniyya/Fatḥ vs al-Bughā numbering), gradings and who gave them. A grading names its critic.
4. **School positions.** A claim about what a school holds must rest on that school's relied-upon book; say if the muʿtamad is misstated, if an internal dissent is hidden, or a minority view is sold as the school's.
5. **Claims of ijmāʿ / "majority" / "all".** Attributed to whoever makes them, with recorded dissent.
6. **Logic.** Does the note's verdict (title, bold lead) follow from what it quotes? Overclaims either way: stronger than the texts, or softer than the texts.
7. **Consistency.** Contradictions with the owner's rulings below or with other notes in your slice.
8. **Qurʾān.** Verse numbers and Arabic must match the muṣḥaf (check on a Shamela tafsīr page that prints the verse).
9. **Links.** Each link goes to the page that holds the quote (not a neighbouring page or the book's first page).

Do not re-argue the owner's rulings; apply them.

## The owner's standing rules and rulings
- Only scripture or an athar (a chained report) counts as counter-evidence. A scholar's taʾwīl, harm-weighing, majority or ijmāʿ claim is opinion and is labelled as such.
- Separate deposition from armed revolt. Takfīr of groups is looser than takfīr al-muʿayyan. Grave sanctity applies to Muslims only.
- Mark modern sources as modern. Every book quote links to its exact page. Translate by meaning. Sahih International is the main Qurʾān translation; show other translations and tafsīr splits where they matter. For أذى ("harm") say whether it was physical or verbal.
- Voice in the page's own prose: "Mohammed", no "the Prophet" (inside quotations and their translations this is allowed), no honorifics, no em dashes.
- al-Fawzān only from archive copies.
- Rulings: Q 9:29 ṣāghirūn = "humiliated". zaʿamū = "they claim". Taqlīd includes following a school. Taghirra: al-Azharī's reading (Lisān 5/13). Waṭan = birthplace, can mean where one lived. Ghāmidiyya: Mohammed's rebuke of Khālid concerns her purification, not her piety. "Sharia urges freeing slaves" is opinion. Citizenship of a non-Muslim state is allowed only in need, without a pledge of allegiance to the state. al-Fahd retracted under political pressure. Bulūgh is disputed between the schools. The muʿtamad of three of the four schools lets a father force an adult virgin to marry. A ruler who does not rule by the Sharia can be removed whatever kufr label he is given (Muslim 1838). A conquest imam with shawka in a vacancy who meets the classical conditions is owed bayʿa by all Muslims, not only his territory, while he holds power; the regional-ruler rule is opinion. A council's pledge to a qualified (incl. Qurashī) man binds everyone whether known or not; al-Baghdadi's descent is unproven. Many make takfīr by acts alone; "open declaration" is the letter's own rule. The Ḥanafīs bar releasing captives because a freed fighter strengthens the enemy.
- Further approved decisions (for context only): /mnt/project-files/refutation-factcheck/work/minor-triage/approved-before.md.

## Tools
- Shamela page: `curl -sL https://shamela.ws/book/<b>/<p>`; strip tags; strip diacritics `[\u064B-\u0652\u0670]` before matching; the vol/page is in the `"name":"ج.. - ص.."` JSON field; the page text sits after the last `أ + أ − التشكيل` and before `تحميل الصفحة التالية`.
- Search: `curl -sL -X POST https://shamela.ws/ajax/search --data-urlencode "term=<phrase>"` (add `--data-urlencode "books[]=<id>"`). Result links: `href="https://shamela.ws/book/<b>/<p>"`.
- archive.org: `https://archive.org/cors/<id>/<file>` serves OCR text and page maps; ia* download hosts and web.archive.org are often blocked.
- Wait about 1 s between requests. Never quote from memory. If a page cannot be reached, record it as unchecked; do not guess.
- /mnt/project-files is a network mount: write only your output file, use full paths, never search the whole folder, re-read your file about 10 s after writing it.

## Output
`resultNN.json` in this folder (NN = your slice number), a JSON object:
```
{"slice": NN, "notes_checked": n, "quotes_checked": n, "links_checked": n,
 "findings": [{"note": "<id or appendix id>", "type": "quote|translation|attribution|school|ijma|logic|consistency|quran|link|voice",
   "severity": "error|overclaim|minor",
   "problem": "one or two sentences", "evidence": [{"text": "what the page says (Arabic copied)", "url": "..."}],
   "old": "exact substring of the current text to replace (must occur once in that note's body or appendix)", "new": "replacement in the same HTML style, or empty if you only report"}],
 "unchecked": ["note id: what could not be reached and why"]}
```
"error" = wrong quote, wrong attribution, wrong number/page, mistranslation, false statement. "overclaim" = conclusion stronger or softer than the texts. "minor" = style, voice, link to a neighbouring page, small slips. Keep `new` text in the note's style (`<span lang=ar dir=rtl>`, `<a class="bk" href=".." target="_blank" rel="noopener">`, Mohammed, no em dashes).

Return a short summary: counts, then every error and overclaim in one line each, then what you could not check.
