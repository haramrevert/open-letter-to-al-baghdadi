# Stage 2 brief: find an exact-page source for each listed claim

Project: an audit of the 2014 "Open Letter to al-Baghdadi", judged by the Islamic tradition's own standards (sourced, non-apologetic). The person's rule: **every book quote or citation links to the exact page of the book that holds it** (e.g. https://shamela.ws/book/8463/7311), not to the book. Stage 1 listed claims in the reports that lack such a link. You find the link. You do NOT edit any report: you write results, and the main session inserts them.

## Input
`/mnt/project-files/unsourced-claims/work/list-all.json` — take only the ids given in your task. Fields: id, file, line, section, type (citation / quote / book-only-link / fact), claim, ref (as the report gives it), anchor, arabic (opening words of a quote), ready_url (a page URL already used elsewhere in the project for what looks like the same reference; matched by machine, so VERIFY it).
Open the report at `file`/`line` (relative to /mnt/project-files/) when you need context.

## Tools (in /mnt/project-files/unsourced-claims/work/, run with `python3 -I <path>`)
- `ss.py "<Arabic phrase>" [book ids...]` — Shamela full-text search (POST to shamela.ws/ajax/search); prints page URLs with snippets and "(ج N، ص M)" = printed volume/page. Search 4-8 distinctive words without diacritics. Add a book id to search inside one book.
- `sh.py page <book> <page>` — prints the page title (shows printed volume/page, e.g. "ج1 - ص102") and text. `sh.py toc <book> [filter]` — chapter list with page ids. `sh.py ctx <book> <page> "<regex>"` — context around a match.
- `pg.py <book> <page> "<regex>"` — same, diacritics stripped.
These use curl and do not count against the WebFetch limit. Shamela page ids are NOT printed pages: always open the page and confirm the printed vol/page in its title and that the quoted words are there. Prefer the edition the report names; if the quote sits in another edition/page, link where it actually is and say so in `note`.
- Allowed hosts besides shamela.ws include archive.org, ketabonline.com, lib.eshia.ir, sunnah-type pages only if reachable. For modern facts (people, dates, statements, ISIS publications, press) use WebSearch sparingly and WebFetch only to confirm (a shared limit of about 100 WebFetch calls an hour across all agents: spend at most ~15). Prefer an official or primary page, or a reputable outlet; an archive.org copy is fine.
- Hadith numbers: find the hadith on Shamela in the standard edition (e.g. Ṣaḥīḥ Muslim ed. ʿAbd al-Bāqī, book 1727; al-Bukhārī Sulṭāniyya, book 735) by searching its text, and link its page. If you can't fix the id of a standard edition, search the matn.

## Output
Write `/mnt/project-files/unsourced-claims/work/sourced-<name>.json` (name given in your task), a JSON array, one object per id, saving progress every ~20 ids so nothing is lost:
```
{"id":"g2-0007", "status":"found|ready-verified|ready-wrong-replaced|corrected-ref|not-found|no-link-needed",
 "url":"exact page URL (may end with #:~:text=<percent-encoded 3-8 Arabic words copied exactly from the page> to jump to the quote)",
 "label":"short link text as it would read in the report, e.g. 'al-Mughnī 9/230' or 'Shamela 1727/2011' or 'Reuters, 3 Feb 2015'",
 "printed":"vol/page shown on the page, e.g. 9/230",
 "evidence":"the words on the page that carry the claim (Arabic as on page, max ~40 words)",
 "note":"anything the main session must know: the report's vol/page is wrong (give the right one), the quote is worded differently, the claim is not supported or is contradicted by the page (say how), edition differs, why not found"}
```
- `corrected-ref`: the source exists but the report's reference or wording is wrong — give the right page in url and explain in note. If the page CONTRADICTS the claim, say so plainly in note; that matters more than the link.
- `not-found`: you searched and could not source it; note what you tried. Never invent or guess a URL. A URL is only allowed if you opened it and saw the evidence.
- `no-link-needed`: on reflection it quotes the letter itself or is the report's own reasoning.
- Translate Arabic by meaning, not word for word, wherever you write English.

## Rules
- /mnt/project-files is a network mount: trailing slash on its path, never search the whole folder, re-read your output ~10 s after the final write.
- Work through the ids in order, but group the same reference (same book+page) and resolve it once.
- Be quick per item: about 3 tool calls; if an item resists after ~6 calls, mark not-found with what you tried and move on.
- Final reply (under 150 words): the output path and counts by status, plus the most important `corrected-ref` findings (where a report's reference or claim is wrong).
