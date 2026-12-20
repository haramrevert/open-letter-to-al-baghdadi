# list-g2 stats

Group g2. Candidates in: 727. Unsourced claims listed: 210 (in list-g2.json). Candidates represented by at least one listed claim: 115; candidates dropped: 612. Listed claims with a ready_url found in existing-links-index.tsv or in the reports: 62.

## Listed claims by type

| type | count |
|---|---|
| citation | 111 |
| quote | 81 |
| book-only-link | 9 |
| fact | 9 |

## Listed claims by file and type

| file | citation | quote | book-only-link | fact | total |
|---|---|---|---|---|---|
| classical-quotes/classical-quotes-audit.md | 43 | 68 | 9 | 0 | 120 |
| executive-summary/executive-summary-24-points.md | 63 | 12 | 0 | 9 | 84 |
| executive-summary/review-executive-summary.md | 5 | 1 | 0 | 0 | 6 |

## Dropped candidates by reason

| reason | count |
|---|---|
| reference already linked to the page in the same entry/row, or already listed once in the same entry | 303 |
| quote of the open letter itself (or its own footnote citation) | 120 |
| summary/headline/verdict-table restatement of a claim sourced or listed in its entry | 72 |
| not-verified / coverage / method note (lists of works read, no new claim) | 53 |
| earlier-work / sources row: internal cross-references or refs linked or listed in the same entry | 40 |
| Links row: pending pages listed once at the entry's body citation | 24 |

## Dropped by file

- classical-quotes/classical-quotes-audit.md: reference already linked to the page in the same entry/row, or already listed once in the same entry: 142; quote of the open letter itself (or its own footnote citation): 72; not-verified / coverage / method note (lists of works read, no new claim): 31; summary/headline/verdict-table restatement of a claim sourced or listed in its entry: 29; Links row: pending pages listed once at the entry's body citation: 24; earlier-work / sources row: internal cross-references or refs linked or listed in the same entry: 20
- executive-summary/executive-summary-24-points.md: reference already linked to the page in the same entry/row, or already listed once in the same entry: 153; quote of the open letter itself (or its own footnote citation): 41; summary/headline/verdict-table restatement of a claim sourced or listed in its entry: 34; earlier-work / sources row: internal cross-references or refs linked or listed in the same entry: 20; not-verified / coverage / method note (lists of works read, no new claim): 3
- executive-summary/review-executive-summary.md: not-verified / coverage / method note (lists of works read, no new claim): 19; summary/headline/verdict-table restatement of a claim sourced or listed in its entry: 9; reference already linked to the page in the same entry/row, or already listed once in the same entry: 8; quote of the open letter itself (or its own footnote citation): 7

## Notes

- Many listed claims were found in units the script did not flag, or one flagged unit holds several unlinked references; so the claim count does not map one-to-one onto candidates. `cand` is empty where no candidate sits on that line.
- classical-quotes-audit: every page marked "page link pending" in an entry's Links row is listed once, anchored at the first body citation of that page in the entry. Summary table rows and the Summary bullets restate the entries and are dropped.
- executive-summary-24-points: most school quotations are already linked (pass 2). What remains are body citations carried from other reports (audit, classical-quotes, refusals), hadith numbers, and the "Scholars on record against" rows (fatwa numbers, Ibn Bāz / Ibn ʿUthaymīn volumes). Headline, verdict table, corrections and findings sections restate entries that are linked in the body or in the review file and are dropped.
- review-executive-summary: its quotations are linked in the Pass 2 log; only six citations remain unlinked. al-Burhān 2/869 has no Shamela match (stated in both executive-summary files and the classical-quotes audit).
- Facts without a source: the August 2012 107-scholar Syria declaration (es point 21; the existing link in signatory-qualifications dates it Feb 2012, so check the date), Foley/Sotloff/Haines seized not sent, al-Kawākibī/al-Manār 1906, Dār al-Iftāʾ fatwā 4607, Islamweb 2003, IslamQA 203158, al-Fawzān audio, Ibn Bāz fatwā 17513, Riḍā 1903.
- Shamela has no page for al-Burhān (al-Dīb ed.; only a mustawdaʿ copy, book 34188) and no edition of al-Ṭaḥāwī's creed text (matn); the source-finding agent may need another host.
