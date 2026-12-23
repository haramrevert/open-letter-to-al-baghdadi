# Minor-change triage brief

Context: an annotated side-by-side page (English/Arabic) of the 2014 open letter to al-Baghdadi, with refutation notes. A fact-check produced "minor change" proposals (M-ids). Your job is to judge each proposal in your slice the way the page's owner would. You are working on their behalf.

Inputs (read-only):
- Your slice: /mnt/project-files/refutation-factcheck/work/minor-triage/sliceN.md. One proposal per line: **M-id** (I-id, kind): proposal.
- Item text by I-id: /mnt/project-files/refutation-factcheck/work/01-items.json. This is a list of objects with these fields: id, location, speaker_as_credited, work, citation_as_printed, link, arabic, english, used_for, notes, context.
- The page itself: /mnt/project-files/annotated-letter/letter-to-baghdadi-annotated.html. Use grep only. Never print it whole.

The owner's rules. Apply each one:
1. Only scripture, or an athar with a chain (a hadith or a Companion report), counts as counter-evidence. A scholar's ta'wil, harm-weighing, or claim of ijma' or "the majority" is non-binding opinion. Present it as "X's opinion" or "X claims consensus". Never let the page present it as "Islam says". Weigh athar by their chain.
2. Keep deposition separate from armed revolt.
3. Takfir of groups is looser than takfir of a named individual (takfir al-mu'ayyan).
4. The sanctity of graves applies to Muslims only.
5. Mark modern sources as modern.
6. Translate by meaning, not word for word. Use the classical lexicons (Lisan, Taj, al-Azhari), never modern senses. For Qur'an verses, give Sahih International as the main translation and note other translations and tafsir splits where they matter. Q 9:29 saghirun means "humiliated". For "harm" (adha), say whether it was physical or verbal.
7. Every book quote links to the exact page (e.g. shamela.ws/book/<id>/<page>).
8. Use the voice "Mohammed": no honorifics, no em dashes. Quotes of al-Fawzan come only from archive copies.
9. Be honest and keep counter-evidence. Never soften toward apologetics, and never overclaim against the tradition. Attribute every quote to its real speaker: matn or commentary, the author or the scholar he quotes, or the editor.
10. Do not soften classical words: taghrir means "to deceive" (al-Azhari). Za'amu stays "they claim". A muqallid can be someone who follows a school.

For each proposal, decide one of:
- "ok": it is correct and useful. Spot-check the source when the claim rests on a page; use curl on https://shamela.ws/book/<b>/<p>, strip tags, and remove diacritics [\u064B-\u0652\u0670] before searching.
- "no": it is wrong, unneeded, or it would breach a rule above. Give the reason.
- "revise": the idea is right but the wording or fix needs changing, for example to apply rule 1 or rule 6. Give the revised fix.
- "raise": it is important enough for the owner to decide. Use this only when it changes a verdict, reverses or substantially weakens a claim on the page, touches the owner's own theses, or you cannot settle it. Be sparing: expect at most about 1 in 15.

Verify sources with curl (Shamela, archive.org/cors/<id>/<file>, raw.githubusercontent.com). Do NOT use WebFetch or WebSearch, which share a small budget. Mechanical "other" items (raw HTML, duplicates, build glitches) can be decided quickly.

Output: write JSON to /mnt/project-files/refutation-factcheck/work/minor-triage/resultN.json, a list of:
{"id":"M-xxxx","v":"ok|no|revise|raise","why":"one or two sentences","fix":"revised fix text (revise/raise only)","evidence":[{"text":"...","url":"https://..."}]}
It must contain every M-id in the slice. /mnt/project-files is a network mount: write the file, wait 10 s, re-read it to confirm it is valid JSON. Your final message: counts per verdict, plus each "raise" in two lines.
