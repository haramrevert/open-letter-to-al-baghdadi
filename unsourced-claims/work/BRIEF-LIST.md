# Stage 1 brief: list every claim that has no source link

Project: an audit of the 2014 "Open Letter to al-Baghdadi" (Arabic + English), judged by the Islamic tradition's own standards. The reports are Markdown files under /mnt/project-files/. The person's standing rule: **every book quote or citation must link to the exact page of that book holding it** (e.g. https://shamela.ws/book/8463/7311), not just to the book. Your job is only to LIST what lacks such a link. A later agent will find the sources.

## Inputs
- `candidates-gN.json` (your group, in /mnt/project-files/unsourced-claims/work/): units (paragraph / bullet / table row) that a script flagged. Fields: id, file, line, section, kind, text. Kinds:
  - `no-link`: has a citation pattern (vol/page, book name, Arabic quote, hadith no.) and no URL in the unit or nearby.
  - `maybe-letter-quote`: probably quotes the open letter itself.
  - `book-only-link`: links shamela.ws/book/ID with no page.
  - `note-no-link` / `note-book-only`: notes of the annotated page (annotated-letter/source/ann/final.json; fields body, sources).
- The report files themselves (paths in `file`, relative to /mnt/project-files/). Open them around `line` for context.
- `existing-links-index.tsv`: every page URL already used anywhere in the reports, with its link text and the words before it. Use it to propose a ready URL when the same reference is already linked elsewhere.

## What counts as unsourced (keep)
1. A book/hadith/tafsir/fiqh citation (e.g. "Mughnī 9/230", "Muslim 1779", "Rawḍa 10/46", "Ṭabarī 6/157") with no URL to that page in the same unit, and no URL for that same reference in the line just before/after.
2. An Arabic (or English) quotation from a classical or modern source with no page link near it.
3. A link to a book without the page (book-only-link).
4. A factual claim about a person, event, date, statement, fatwa or publication (e.g. "X studied at al-Azhar", "Y condemned ISIS in 2015", "ISIS's Dabiq issue 4 says") that has no link in its unit or its entry. Skim each of your report files once, fast, for such claims the script missed (it only flagged units with citation patterns). Do not list opinions, the report's own reasoning, verdict lines or summaries that restate claims sourced elsewhere in the same report (note where the sourced version is, if you see it).

## What to drop
- Quotations of the open letter itself (its English or Arabic text): the letter is the primary text; no link needed. Same for quotes of the texts under review that the report already sources once at the top (e.g. el-Faisal's rebuttal, ISIS publications whose URL is given in the entry header) — drop repeats, keep the first if it has no link.
- Units whose reference is already linked to the page in the same entry/row/paragraph group.
- Internal cross-references ("see C-23", "ES Pt 20", "Audit Part A §1").
- Annotated-page notes whose body has page links but whose `sources` list names reports: list them only if a book/page cited in the body has no link.

## Output
Write `/mnt/project-files/unsourced-claims/work/list-gN.json`: a JSON array, one object per unsourced claim (a unit with three unlinked citations = three objects):
```
{"id":"gN-0001", "cand":"C0123", "file":"audit/Letter_to_Baghdadi_audit.md", "line":384,
 "section":"Finding 9 ...", "type":"citation|quote|book-only-link|fact",
 "claim":"one-line English summary of what is claimed",
 "ref":"the reference exactly as the report gives it (author, book, vol/page, edition, hadith no.), or empty",
 "anchor":"an EXACT substring copied from the file (20-120 chars, unique on that line) right after which a link should go",
 "arabic":"first 6-15 Arabic words of the quote if there is one (for full-text search), else empty",
 "ready_url":"page URL from existing-links-index.tsv if the very same reference is already linked elsewhere, else empty"}
```
`anchor` must be copied character for character from the file (check with grep -F). Then write `/mnt/project-files/unsourced-claims/work/list-gN-stats.md`: counts by type and file, how many candidates you dropped and why (counts per reason).

## Rules
- /mnt/project-files is a network mount: use trailing slashes on its path, never search the whole folder, and re-read a file ~10 s after you write it to confirm.
- Do NOT edit any report. Read-only except your two output files.
- Work file by file; use python to iterate the candidates and print them in batches, decide, and append decisions; do not try to hold everything in context at once.
- No web access needed in this stage.
- Final reply: the two file paths and the counts (kept by type, dropped by reason), under 150 words.
