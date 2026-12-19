# Brief: the letter's fiqh terms against the fiqh dictionaries

## Goal (the person's words, paraphrased)
"Go over all the meanings of the words [the letter uses] in a fiqh dictionary and whether they are right; e.g. the meaning of an emissary in fiqh and how the writers used it." For each technical legal term the 2014 Open Letter to al-Baghdadi uses (Arabic and English), say whether the letter uses it in its TECHNICAL fiqh sense, STRETCHES it (extends it to cases the definition does not cover), NARROWS it (adds/removes conditions), or SWAPS it for a LAY meaning, and what that changes in the ruling. Mode: internal (ilzam): judge by the tradition's own definitions.

## Dictionaries to check for EVERY term (Shamela book ids)
- al-Mawsu'a al-fiqhiyya al-Kuwaytiyya 11430 (modern survey of the four schools; give its school-by-school definitions)
- Qal'aji, Mu'jam lughat al-fuqaha' 1214 (modern; alphabetical; page ids ~ printed page minus 10)
- al-Jurjani (d. 816), al-Ta'rifat 7312
- al-Qunawi (d. 978, Hanafi), Anis al-fuqaha' 10930
- al-Ba'li (d. 709, Hanbali), al-Mutli' 'ala alfaz al-Muqni' 11809
- al-Nasafi (d. 537, Hanafi), Tilbat al-talaba 6039
- al-Kafawi (d. 1094), al-Kulliyyat 7037
- also useful: al-Mutarrizi, al-Mughrib 1406 (Hanafi); al-Fayyumi, al-Misbah al-munir 12145; al-Nawawi, Tahrir alfaz al-Tanbih 7043 (Shafi'i); al-Azhari, al-Zahir 11319 (Shafi'i); al-Munawi, al-Tawqif 10640; al-Barakati, al-Ta'rifat al-fiqhiyya 13939 (Hanafi, modern); Abu Jib, al-Qamus al-fiqhi 2918 (modern).
Not every dictionary has every term: say "no entry" when it has none (after searching), do not invent. Then add the madhhab manual definition where the dictionaries leave a gap (Hanafi: Radd al-muhtar 21613, Fath al-qadir 21744; Maliki: Mawahib 569, Dasuqi 21604; Shafi'i: Rawda 499, Mughni al-muhtaj 11444; Hanbali: al-Mughni (Turki ed.) 6910, Kashshaf 622).

## Tools (Shamela is reachable from the shell; mcp.shamela.ws is NOT)
Copy from /mnt/project-files/fiqh-terms/work/ to your scratch dir:
- `python3 ss.py '<term>' <book ids...>`: full-text search (POST shamela.ws/ajax/search). Words are OR'd by default; use '+word +word' to require all, '"exact phrase"' for a phrase. Prints page link + snippet.
- `python3 sh.py page <book> <page>` prints the page with its printed vol/page in TITLE; `python3 sh.py ctx <book> <page> '<regex>' [chars]` prints context around a match.
- Read the passage on the page before quoting it. Every Arabic quotation must come from a page you fetched, and carry its exact page link https://shamela.ws/book/<id>/<page> plus printed vol/page. **The person's standing rule: every book quote is linked to the exact page where the quote appears.**
- Keep fetches reasonable (other agents share the network). No WebFetch needed.

## Letter text
- English: /mnt/project-files/annotated-letter/source/en_text.md (footnotes [^N] at the end).
- Arabic (clean transcription): /mnt/project-files/annotated-letter/source/ar/p01-11.txt, p12-22.txt, p23-33.txt (exec summary at p23-33 ~line 72), footnotes [^page-N].
Quote the letter's sentence in BOTH languages for each term; note where the English renders the term differently from the Arabic.

## Build on, do not redo
- /mnt/project-files/audit/Letter_to_Baghdadi_audit.md Part F (grep "## Part F"): jihad, cause of jihad, fitna, fard kifaya, hiraba, jizya, dar al-islam, hijra, bughat, khilafa, takfir (thin), riqq, muthla already checked against the Kuwaiti encyclopedia, Ta'rifat, Mutli' and the manuals. For those terms ADD only the dictionaries Part F lacks (Anis, Tilba, Kulliyyat, Mu'jam lughat al-fuqaha', Mughrib) and cite Part F for the rest.
- /mnt/project-files/audit/review-parts-D-E-F.md (corrections; it wins over the audit).
- /mnt/project-files/letter-comparison/arabic-vs-english-comparison.md Table 2 (lexical senses from Lisan/Lane: sagharun, 'an yad, dharari, fitna, salam, tabayyun, 'idin, tulaqa', sabaya, shamamisa, bawah, taghirra, falta, nasiha, 'afw). Do not redo the lexical side; the job here is the TECHNICAL (istilahi) sense.
- /mnt/project-files/executive-summary/executive-summary-24-points.md and /mnt/project-files/classical-quotes/classical-quotes-audit.md: point verdicts; grep before re-checking a claim.

## Rules (islamic-critical-scholarship)
- Translate Arabic by meaning, not word for word (person's rule); precise and unsoftened.
- Name the layer: dictionary definition / school manual / internal dissent / fatwa-preferred view. One jurist does not stand for his school; give every side that has real advocates.
- Voice: Mohammed by name in your own words, no honorifics or blessing formulas, no em dashes. Quotations unaltered.
- Give the letter its due: where it uses a term correctly, say so plainly.
- What cannot be verified on a page is left out and listed under "Not verified".
- /mnt/project-files is a network mount: write your file with the full path, re-read it ~10 s after writing.

## Output: /mnt/project-files/fiqh-terms/work/<your group>.md
For each term:

### T<n>. <Arabic term> (<transliteration>, "<English>")
| | |
|---|---|
| Letter, Arabic | sentence + section |
| Letter, English | sentence + section; note rendering differences |
| How the letter uses it | one line |
| Dictionaries | one bullet per dictionary: Arabic definition (quoted) + meaning-accurate English + printed vol/page + exact page link; "no entry" where none |
| Madhhab manuals | only where needed; same format |
| Verdict | TECHNICAL / STRETCHED / NARROWED / LAY SWAP / MIXED, + what it changes in the ruling (2-4 sentences) |
| Earlier project work | pointer or "new" |

End with: summary table (term | verdict | one-line effect), "Not verified", coverage line.
Return to the caller a SHORT summary (<=250 words).
