# Brief: four-stage fact-check of the refutation of the Open Letter (shared by all agents)

## What is checked (the "end product")
The person's refutation of the 2014 Open Letter to al-Baghdadi, as compiled in the annotated side-by-side page:
- Built page (what the reader sees): `/mnt/project-files/annotated-letter/letter-to-baghdadi-annotated.html` (3 MB, self-contained; notes are embedded as JSON in the page script, appendices as HTML).
- Its sources: `/mnt/project-files/annotated-letter/source/ann/final.json` (230 notes: id, cat, severity, section, title, en/ar highlight strings, body HTML, sources), `ann/extras.json` (appendices: origins table `ef`/`late`, signatories `sig`, refusals `rec3`), `ann/sections_final.json` (section verdicts), `ann/cmp_glossary.json` (glossary), `ann/ref_table.json` (citation check), `ann/wrong_in.json` (redlines), `ann/app_arabic.html`, `ann/app_ibnashur.html`. `build.py` shows which files are used.
- The letter itself: English `/mnt/project-files/annotated-letter/source/en_text.md`, Arabic `/mnt/project-files/annotated-letter/source/ar/*.txt` (clean transcription). PDFs: `/mnt/project-files/Letter_to_Baghdadi-EN.pdf`, `-ARB.pdf`.
- The long reports behind the notes (for context and leads, not themselves under check now): `/mnt/project-files/audit/`, `classical-quotes/`, `executive-summary/`, `fiqh-terms/`, `mohammed-precedents/`, `isis-method/`, `asbab-al-nuzul/`, `corrections/`, `unsourced-claims/` etc.
- NOT under check: "A Death of Jāhiliyya" (it is a source only).

## The person's requirements (all of them)
1. Check every quote against the original source, read on the exact page. Every book quote must link to the exact page holding it (e.g. `https://shamela.ws/book/<id>/<page>`). Hadith: collection + number (both numberings for al-Bukhārī where they differ) and a page link.
2. Check each quote is applied correctly: accurate wording, meaning in context, the school/view it represents (muʿtamad vs dissent), authenticity/grading where a hadith is used.
3. **Speaker check**: if a quote is credited to scholar X from X's book, but the words are really another scholar Y whom X quotes, say so, and say whether X's own view differs. Same for matn vs commentary, editor footnotes.
4. **Translation**: first check word by word, then check the meaning of the whole sentence, and propose a translation that is accurate in meaning (not word-for-word, not softened, ambiguity kept where real).
5. **Classical Arabic**: where the refutation (or the letter, as the refutation reports it) defines or relies on an Arabic word, check it against classical lexicons (Lisān al-ʿArab, al-Qāmūs, Tāj al-ʿArūs, Maqāyīs al-Lugha, al-Ṣiḥāḥ, Lane; fiqh dictionaries for legal terms) and flag any use of a modern sense to define a classical word.
6. **Logical consistency**: (a) inside each quoted source (does the source contradict itself elsewhere, e.g. same author another page); (b) inside the refutation (does note A contradict note B, a section verdict, the glossary, or an appendix; same standard applied to both sides; conclusions stronger than evidence).
7. **Make NO edits** to the page, the json, or any report. Output proposed changes only. The person approves a list first.
8. Translate Arabic for meaning; voice: "Mohammed" by name, no honorifics/pious formulas in our own words, no em dashes. Quotations are never altered.
9. Memory only tells you what to search for. A quote is verified only when read on the page. Unfindable = "not found", never guessed.

## Tools
- `sh.py` here: `python3 sh.py page <book> <page>` prints a Shamela page with its title (title gives volume/page: "ج13 - ص37"); `python3 sh.py toc <book> [filter]`; `python3 sh.py ctx <book> <page> "<regex>" [width]`. shamela.ws works with curl from this container; be polite (no more than ~3 parallel requests).
- WebSearch with an exact Arabic phrase plus `shamela.ws` finds pages. sunnah.com may or may not be reachable; Shamela pages of the hadith books are preferred.
- `q.py`: OpenITI find/cut/meta (fallback; clone `https://github.com/OpenITI/<NNNN>AH` sparse).
- `/mnt/project-files` is a network mount: always use a trailing slash on directory paths, never search the whole mount at once, re-read a shared file about ten seconds after writing it.
- Budgets shared by all agents: WebFetch ~100/hour, WebSearch ~200/turn. Prefer curl/sh.py.
- Earlier work in this project already re-checked many references (`unsourced-claims/source-check-results.md`, `unsourced-claims/fix-log.md`, `annotated-letter/source/ann/ref_recheck.json`, review files next to each report). Read these for leads; do not trust them blindly.

## Files (all in this folder: /mnt/project-files/refutation-factcheck/work/)
- `01-items.json` + `01-items.md`: Agent 1 (every quote, citation, Arabic term, factual claim).
- `02-sources-<chunk>.json`: Agent 2 workers (source found, exact page link, wording match).
- `03-application-<chunk>.json`: Agent 3 workers (application, speaker, translation, lexicon, consistency).
- `04-oversight.md`: Agent 4 (gaps, re-checks, cross-note consistency).
- Final: `../proposed-changes.md` (one numbered list for the person to approve).
