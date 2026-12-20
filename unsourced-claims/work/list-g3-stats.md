# list-g3 stats

Candidates in candidates-g3.json: 512. Candidates kept: 74 (giving 100 entries). Candidates dropped: 438. Entries added from the skim (cand empty): 24. Total entries in list-g3.json: 124.

## Entries by type

- citation: 64
- quote: 30
- fact: 22
- book-only-link: 8

## Entries by file and type

- isis-method/isis-method-vs-letter.md: citation 26, fact 22, book-only-link 8, quote 7 (total 63)
- isis-method/review-isis-method.md: citation 16, quote 3 (total 19)
- mohammed-precedents/mohammed-precedents-vs-letter.md: citation 12, quote 3 (total 15)
- mohammed-precedents/review.md: quote 17, citation 10 (total 27)

## Dropped candidates by reason

- methodology/coverage/Not-verified/changelog/cut-log/review-fix meta: 132
- summary/verdict/table restating claims sourced in the body: 127
- letter-quote: 73
- ISIS/ISI primary text already linked in report (repeat quote): 63
- reference linked in same entry/paragraph group: 25
- internal cross-reference / opinion / report reasoning (no outside citation): 14
- covered by a kept entry for the same source (header or first mention): 4

## Notes for the source-finding stage

- 85 entries carry a ready_url. Most come from existing-links-index.tsv. The press and ISIS-document URLs (MEMRI, CEP, MEF, SBS/Reuters, ecoi.net, Al Jazeera, aymennjawad.org, The Conversation, RFE/RL, Meir Amit, archive.org) come from the bare URLs in the report's own Sources lists, which the index does not hold.
- Bunzel (Brookings 2015 PDF; PoT 2019 PDF) entries have no ready_url because the Sources list links only the whole PDF. The page cited (p. 11, 17, 18-19, 19 n. 89, 20; fn 19) still needs a page anchor. PDFs: https://www.brookings.edu/wp-content/uploads/2016/06/The-ideology-of-the-Islamic-State.pdf and https://pt.icct.nl/sites/default/files/import/pdf/bunzel.pdf
- Pending in the report itself: Ibn Hazm al-Fasl 3/85; the al-Durar quotation of Abd Allah b. Abd al-Latif (no vol/page); Ibn al-Qayyim Iʿlām 2/41 (edition unknown); Muhammad b. Ibrahim's fatwa (vol/page illegible); Ibn Saʿd 2/20.
- ISIS/ISI document quotations were dropped where the document's archive.org item is linked in the report (section header or first mention). Kept: the 2.1 header that names the two Abu Umar compilation items and the Abbottabad commentary without links, and the first quotation of the Mughirat creed re-release in Part 3, whose link sits only in the Sources list.
- Summary tables, short answers and verdict lines that repeat body entries already linked to the page were dropped (mohammed-precedents sections 1-3 and every summary table; isis-method Part 4 overview and summary). The review files (review-isis-method.md, review.md) were kept per citation, mostly with ready_url, because they cite pages in their own text without links.
- Cut-log lines (`q.py cut ...`) in isis-method Part 4 were dropped as tool records. The body entries they belong to carry page links.
- One review entry (C2080) is anchored on line 79, not the candidate line 77, because the citation sits on a continuation line of the same bullet.
