# list-g4 stats

Candidates in candidates-g4.json: 592. Candidates kept (at least one list item): 26. Candidates dropped: 566.
List items written: 64 (38 of them are claims the script missed, with empty `cand`). Items with a ready_url: 13.

## Kept items by type

| Type | Count |
|---|---|
| fact | 27 |
| quote | 25 |
| citation | 12 |

## Kept items by file and type

| File | citation | quote | fact | book-only-link | Total |
|---|---|---|---|---|---|
| letter-refusals/interim-research-notes.md | 0 | 0 | 5 | 0 | 5 |
| letter-refusals/refusers-critics-and-silent-scholars.md | 6 | 1 | 16 | 0 | 23 |
| letter-refusals/review-refusals-and-contradictors.md | 2 | 6 | 1 | 0 | 9 |
| signatory-qualifications/review-signatories.md | 2 | 8 | 0 | 0 | 10 |
| signatory-qualifications/signatories-and-baghdadi-qualifications.md | 2 | 10 | 5 | 0 | 17 |

## Candidates per file

| File | Candidates | Kept | Dropped |
|---|---|---|---|
| letter-refusals/refusers-critics-and-silent-scholars.md | 35 | 2 | 33 |
| letter-refusals/review-refusals-and-contradictors.md | 94 | 8 | 86 |
| signatory-qualifications/review-signatories.md | 136 | 8 | 128 |
| signatory-qualifications/signatories-and-baghdadi-qualifications.md | 327 | 8 | 319 |

## Dropped candidates by reason

| Reason | Count |
|---|---|
| quotation of the open letter itself (its Arabic/English signatory list) | 202 |
| biographical fact/quote whose source URL is in the same signatory entry (Sources line) | 65 |
| review table row giving Shamela book/page id of a reference linked in the reviewed report | 57 |
| restates item of reviewed report whose URL is given there; source named | 46 |
| internal cross-reference (see section 7.2) | 40 |
| page link already in same entry (sub-bullets) | 27 |
| meta/methodology note or internal reference (search log) | 24 |
| meta/methodology note or internal reference (ranking, coverage) | 22 |
| repeat within review file; kept once (first full instance) | 21 |
| quotation of the open letter itself | 18 |
| summary/reasoning restating claim sourced elsewhere in same report | 12 |
| quote/claim of critic whose source URL is in the same entry | 8 |
| meta/methodology note or internal reference (letter, en_sign.json) | 6 |
| restates a quote/citation of the reviewed report that is listed there (main report entry kept) | 6 |
| summary restating claim given with quote elsewhere in same file | 5 |
| URL given in same corrections section (slugged binbaz links) | 3 |
| restates claim sourced in section 4 of same report (archive.org link) | 1 |
| linked to online translation (deoband.org) in same entry | 1 |
| common-knowledge death dates of classical authors (reviewer note) | 1 |
| repeat within same report; kept once (quote at line 2862) | 1 |

## Notes

- The two review files mostly restate the reports they review. Table rows that give a Shamela book/page id (e.g. "8381/12550") for a reference that the reviewed report already links were dropped. Corrections that quote new text from a book page with no link (Rawḍa 10/42, 10/46, 10/50; Ghiyāth 1/55-56, 1/229-230, 1/239; Nūr ʿalā al-darb 2/353; Majmūʿ Ibn Bāz 1/130-132, 3/196-197) were kept. Where the same page is linked elsewhere, ready_url carries it.
- Section 6 of signatories-and-baghdadi-qualifications.md gives every signatory a "Sources:" line with URLs. Biographical facts and Arabic quotes from those sources were treated as sourced at entry level. Arabic-name and title quotations taken from the letter's own signatory list count as quotations of the letter.
- Still unlinked in that report: the six al-Juwaynī *Ghiyāth* quotes and the al-Nawawī *Rawḍa* quotes (10/42, 10/46, 10/50), all marked "OpenITI ..., page link pending". Rawḍa 10/46 already has a page link elsewhere in the project: https://shamela.ws/book/499/3975.
- letter-refusals/refusers-critics-and-silent-scholars.md: section 4 is fully page-linked except Ibn Kathīr 2/251 and al-Ṭabarī 4/553-554 (link is bare https://shamela.ws/; page URLs from the review are in ready_url) and the Majmūʿ citations of Ibn Bāz 22/343 and 1/130-132, which link only to binbaz.org.sa. The added facts are List 3 death dates and 2014 statements with no link (marked LEAD in the report).
- letter-refusals/interim-research-notes.md (working notes) had no candidates. Five facts in it have no link and do not appear in the final report; they were added. later-signatories-174.md is fully sourced.
