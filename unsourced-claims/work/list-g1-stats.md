# list-g1 statistics

Group g1: 580 candidates from candidates-g1.json. Output: `list-g1.json`, **371 unsourced claims** (219 candidates kept, some split into several claims; 10 claims added from skimming the files for unflagged facts/citations). 361 candidates dropped.

`ready_url` is filled for 235 of 371 claims (same reference already linked elsewhere in the reports, from existing-links-index.tsv, the g1 files themselves, or the shamela book/page IDs the review table already gives). Where a claim covers several pages, ready_url lists several URLs separated by " | ". Matches were made by vol/page + book-name text and should be checked by the sourcing agent before insertion.

## Kept, by type

| Type | Count |
|---|---|
| citation | 218 |
| quote | 53 |
| book-only-link | 83 |
| fact | 17 |
| **total** | **371** |

## Kept, by file and type

| File | citation | quote | book-only-link | fact | total |
|---|---|---|---|---|---|
| annotated-letter/source/ann/final.json | 28 | 0 | 79 | 2 | 109 |
| audit/Letter_to_Baghdadi_audit.md | 6 | 3 | 0 | 1 | 10 |
| audit/review-parts-D-E-F.md | 155 | 9 | 0 | 0 | 164 |
| faisal-rebuttal/faisal-rebuttal-assessment.md | 7 | 12 | 2 | 10 | 31 |
| letter-comparison/arabic-vs-english-comparison.md | 22 | 29 | 2 | 4 | 57 |

## Dropped candidates, by reason

| Reason | Count | Meaning |
|---|---|---|
| letter-quote | 159 | quotes or restates the open letter itself (its text, its footnote citations, Arabic-vs-English wording), or the text under review (el-Faisal's own citations) |
| summary-sourced-elsewhere | 147 | verdicts, summaries, inventories, coverage/"not verified" lists, fixes, headline lists that restate claims sourced (or listed) elsewhere in the same report |
| internal-crossref | 18 | internal cross-references only (ES Pt N, AUD, SIG, report names, inventory "see no. N") |
| same-entry-linked | 18 | reference already linked to the page in the same entry/paragraph group ("on the same page" under a linked heading) |
| text-under-review | 9 | el-Faisal's own claims/citations as reported (text under review), no claim of the report |
| same-ref-already-listed | 5 | same reference/page already listed from the adjacent unit of the same entry |
| quran-verse-ref | 4 | Qurʾān verse references / verse-count notes only |
| sources-linked | 1 | annotated note whose sources list already carries the page link |
| **total** | **361** | |

## Dropped, by file and reason

| File | Reason | Count |
|---|---|---|
| annotated-letter/source/ann/final.json | internal-crossref | 3 |
| annotated-letter/source/ann/final.json | letter-quote | 19 |
| annotated-letter/source/ann/final.json | quran-verse-ref | 3 |
| annotated-letter/source/ann/final.json | sources-linked | 1 |
| audit/Letter_to_Baghdadi_audit.md | internal-crossref | 12 |
| audit/Letter_to_Baghdadi_audit.md | letter-quote | 92 |
| audit/Letter_to_Baghdadi_audit.md | same-entry-linked | 17 |
| audit/Letter_to_Baghdadi_audit.md | summary-sourced-elsewhere | 101 |
| audit/review-parts-D-E-F.md | letter-quote | 10 |
| audit/review-parts-D-E-F.md | same-entry-linked | 1 |
| audit/review-parts-D-E-F.md | summary-sourced-elsewhere | 30 |
| corrections/rebellion-and-homeland-correction.md | letter-quote | 1 |
| corrections/rebellion-and-homeland-correction.md | summary-sourced-elsewhere | 3 |
| faisal-rebuttal/faisal-rebuttal-assessment.md | internal-crossref | 3 |
| faisal-rebuttal/faisal-rebuttal-assessment.md | letter-quote | 1 |
| faisal-rebuttal/faisal-rebuttal-assessment.md | same-ref-already-listed | 4 |
| faisal-rebuttal/faisal-rebuttal-assessment.md | summary-sourced-elsewhere | 6 |
| faisal-rebuttal/faisal-rebuttal-assessment.md | text-under-review | 9 |
| letter-comparison/arabic-vs-english-comparison.md | letter-quote | 36 |
| letter-comparison/arabic-vs-english-comparison.md | quran-verse-ref | 1 |
| letter-comparison/arabic-vs-english-comparison.md | same-ref-already-listed | 1 |
| letter-comparison/arabic-vs-english-comparison.md | summary-sourced-elsewhere | 7 |

## Notes

- `faisal-rebuttal/faisal-rebuttal-assessment.md` has almost no page links: its §2-§3 primary readings (al-Sulūk, Majmūʿ 35/372-373, Rawḍa 9/229, 10/46, 10/90, al-Muḥallā 12/125-126, Nayl 7/140, Ibn Kathīr 2/351, al-Furqān p. 56) are all listed; the summary-table repeats of the same pages were dropped. Background rows citing "Wikipedia" / "CEP" without a URL are listed as facts.
- `letter-comparison/arabic-vs-english-comparison.md` has no URLs at all. Every dictionary citation in Table 2 (Lisān, al-Qāmūs, Maqāyīs, Lane's page numbers) is listed one per citation.
- `annotated-letter/source/ann/final.json`: anchors are substrings of the raw JSON line (the `sources` entry or the `body` line). Most entries are `sources` strings that name a book page with only a book-level link (shamela.ws/book/ID) or no link, while the note body links the page; ready_url gives that body link.
- `audit/review-parts-D-E-F.md`: its tables cite pages as bare shamela IDs ("7289/14135") or vol/page with no URL; each reference is listed, with ready_url built from the ID when that URL is already used in the reports.
- `audit/Letter_to_Baghdadi_audit.md` is densely linked; most of its candidates were letter quotations, verdict/summary lines or text under a linked heading. al-Zuḥaylī's *Āthār al-ḥarb* (pp. 103, 121, 122 n. 4, 123-124) is cited only by an archive.org identifier, with no URL, in both audit files.
- `corrections/`: all 4 candidates were letter quotes or coverage lists of pages linked in the body.
