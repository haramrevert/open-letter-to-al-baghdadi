# Group g5: unsourced-claims list, stats

Input: candidates-g5.json (620 candidates). Reports: fiqh-terms/letter-fiqh-terms-dictionary-check.md and asbab-al-nuzul/*.md (9 files).

**Kept: 114 claims** in list-g5.json, from 66 candidates plus 21 claims the script missed (cand ""). 63 of them carry a ready_url (same reference already linked to its page elsewhere in the reports), so 51 need a real source search.

**Dropped: 554 candidates.**

## Kept, by type

| type | count |
|---|---|
| citation | 82 |
| quote | 19 |
| fact | 13 |

## Kept, by file

| file | citation | quote | fact | total |
|---|---|---|---|---|
| asbab-al-nuzul/asbab-compulsion.md | 3 | 0 | 0 | 3 |
| asbab-al-nuzul/asbab-warfare.md | 1 | 0 | 0 | 1 |
| asbab-al-nuzul/ibnashur-reception.md | 1 | 1 | 7 | 9 |
| asbab-al-nuzul/review-where-the-claims-come-from.md | 13 | 4 | 3 | 20 |
| asbab-al-nuzul/trace-coercion.md | 4 | 1 | 0 | 5 |
| asbab-al-nuzul/trace-jihad.md | 4 | 11 | 1 | 16 |
| asbab-al-nuzul/trace-misc.md | 0 | 1 | 1 | 2 |
| asbab-al-nuzul/where-the-claims-come-from.md | 50 | 1 | 0 | 51 |
| fiqh-terms/letter-fiqh-terms-dictionary-check.md | 6 | 0 | 1 | 7 |

## Dropped, by reason

| reason | count |
|---|---|
| reference linked to its page in the same entry/section | 144 |
| summary table row restating claims sourced in the body / appendices | 71 |
| tool command line (q.py), not a claim | 61 |
| quotes the open letter (primary text) | 57 |
| review table row: Shamela page given as short-form book/page id (mechanical link fix), or status note | 54 |
| verdict/summary restating claims sourced in the same report | 52 |
| research log / coverage or not-verified note (no claim, or claim linked elsewhere in file) | 38 |
| internal cross-reference | 27 |
| bibliography / texts-used list (book-level link appropriate, no passage cited) | 26 |
| Zuhayli quote/translation covered by kept entry for the same passage | 17 |
| repeat quote from the same web page as a kept entry | 4 |
| summary restating claims sourced in the appendices (asbab-warfare / asbab-compulsion) | 3 |

## Dropped, by file

| file | dropped |
|---|---|
| asbab-al-nuzul/asbab-al-nuzul-findings.md | 11 |
| asbab-al-nuzul/asbab-compulsion.md | 73 |
| asbab-al-nuzul/asbab-warfare.md | 83 |
| asbab-al-nuzul/ibnashur-reception.md | 13 |
| asbab-al-nuzul/review-where-the-claims-come-from.md | 65 |
| asbab-al-nuzul/trace-coercion.md | 61 |
| asbab-al-nuzul/trace-jihad.md | 62 |
| asbab-al-nuzul/trace-misc.md | 52 |
| asbab-al-nuzul/where-the-claims-come-from.md | 12 |
| fiqh-terms/letter-fiqh-terms-dictionary-check.md | 122 |

## Notes

- The asbab appendices (asbab-compulsion, asbab-warfare) and the trace files put the page link on a citation line or a "Shamela page:" line a few lines above or below each quotation; the script's one-line window missed these, so most of their blockquotes were linked already and were dropped as "linked in the same entry".
- where-the-claims-come-from.md is a summary of the three trace files but gives its many vol/page citations without links. They are kept (51 claims), almost all with ready_url from the trace files, so the fix there is mostly mechanical.
- All al-Zuḥaylī, *Āthār al-ḥarb* quotations (trace-jihad, review addendum, where-file) have no page link: the book is not on Shamela and is cited only as archive.org item 20260622_20260622_0929. They are kept as quotes with the printed page number in `ref`.
- review-where-the-claims-come-from.md: most of the 54 table rows dropped give Shamela pages as short-form ids ("12304/569-574"), not URLs. They were dropped as a mechanical formatting fix, not a missing source. Rows that cite only OpenITI with no page id were kept.
- Bibliography rows ("texts used" lists) with book-level shamela.ws/book/ID links were dropped: they name the edition and quote no passage.
- ibnashur-reception.md cites web pages (Wikipedia, Noonpost, New Lines, Al-Jazeera, Multaqā Ahl al-Tafsīr, kalemtayeb.com, islamonline.net) as "WebFetch" with no URL. These are kept as `fact`/`quote`.
- fiqh-terms: the body links almost every dictionary page. Only 7 unlinked references remain (Rawḍa 10/251, 299 and 10/282; Ibn ʿĀbidīn on the apostate envoy; al-Burhān 2/870; al-Ṭabarī 21/185; Kuwaiti 7/121; al-Albānī's *Fiqh al-wāqiʿ* date). Summary-table rows, "Letter" rows and "Earlier project work" rows were dropped.
- asbab-al-nuzul-findings.md: all its candidates are summaries of claims linked in the appendices, or the letter's own words. Nothing kept.
