# Brief: audit of every classical scholar quoted in the 2014 Open Letter to al-Baghdadi

## Goal (the person's words, paraphrased)
For every classical scholar (and early authority: Companion, Successor) the letter quotes or names as holding a view, check in BOTH the English and the Arabic version:
1. Is the quote represented correctly, or cut off early?
2. Is meaning changed by leaving out context (the next lines, the condition, the dissent, the scholar's own conclusion)?
3. Is it a minority view (within the scholar's school or overall), sold as the standard?
4. Is it contradicted by weightier scholars of the same madhhab (the school's muʿtamad / relied-upon books)?
5. Is it contradicted by the same scholar's other or later works?

## Build on existing work. Do not redo it.
- /mnt/project-files/audit/Letter_to_Baghdadi_audit.md (365 KB; grep it, do not print it whole). Parts A (findings 1-14), B (translations), C (sira), D/D2 (claim by claim), E (genealogy), F (fiqh dictionaries).
- /mnt/project-files/audit/review-parts-D-E-F.md: independent review with corrections and WITHDRAWN claims. Where it corrects the audit, the review wins. Known results: Rawda 10/46; Tabari 21/185 «لا يجوز قتل الأسير» (audit E2 withdrawn); D-7 Qatada; D-11 Ibn al-Qayyim; D-13 Juwayni; D2-F2 Razi 15/515; D2-F3 Qari on hubb al-watan.
- /mnt/project-files/annotated-letter/source/ann/ref_table.json: the 151-citation reference check (page numbers, editions). /mnt/project-files/annotated-letter/source/ann/*.json hold annotations already shown on the page.
- /mnt/project-files/asbab-al-nuzul/*.md (Tabari on 2:256, 9:29 etc.).
- Letter text: English /mnt/project-files/annotated-letter/source/en_text.md (footnotes at the end, [^N]); Arabic clean transcription /mnt/project-files/annotated-letter/source/ar/p*.txt (footnotes [^page-N]). Quote both versions of the letter's sentence.
Reuse a verified quotation from these files if its `q.py cut` command or Shamela link is recorded; re-run the cut if you can. Spend your effort on what is NOT yet checked: points 3-5 above especially.

## Method (islamic-critical-scholarship skill rules; summary)
- A quotation is read on a page or it is not used. Tool: /home/user/tools/q.py (find / cut / meta / verify). Copy it into your own scratch dir if you like. Every Arabic quotation you give is a `q.py cut` output pasted unchanged, with the command recorded beside it in backticks, OR a Shamela page you read (shamela.ws/book/<id>/<page>).
- OpenITI: `git clone --depth 1 --filter=blob:none --sparse https://github.com/OpenITI/0700AH` then `git sparse-checkout set data/<author>/<work>`. Repos by 25-year death period. Clone into /home/user/oiti/<repo> (shared by other agents working in parallel: if the folder exists, just add to sparse-checkout with `git sparse-checkout add`; do not delete others' checkouts). Prefer Shamela00NNNNN files; run `meta`. Shamela (shamela.ws) is reachable from the shell and by WebFetch.
- A school's position comes from its own relied-upon book with page (Hanafi: Hidaya/Fath al-Qadir, Badaʾiʿ, Radd al-muhtar; Maliki: Mudawwana, Dhakhira, Mawahib/Dasuqi; Shafiʿi: Umm, Rawda, Minhaj+Tuhfa/Nihaya/Mughni al-muhtaj; Hanbali: Mughni, Kashshaf, Insaf). Name the layer: manual, internal dissent, fatwa-preferred view.
- Read the whole passage around each quote: who speaks, what qualifies it, the next lines.
- Tag each counter-quote: muʿtamad / minority / dissent. One jurist does not stand for his school. Present every side that has real advocates.
- Voice: Mohammed by name, no honorifics or blessing formulas, no "Imam"/"Shaykh al-Islam" in your own words, no em dashes. "Lie" = a statement that departs from reality, proved from the text; intent is a separate claim.
- What cannot be verified is left out of the table and listed under "Not verified" at the end of your file.
- Budget: shared WebFetch ~100/hour and WebSearch ~200 across all agents; prefer OpenITI + q.py.
- /mnt/project-files is a network mount: write with a trailing slash path, never search the whole folder, re-read your file ~10 s after writing.

## Output format (one table per quote), written to /mnt/project-files/classical-quotes/work/<your group>.md

### Q<n>. <Scholar> (d. <AH>/<CE>, <madhhab>): "<short form of the quote>" (§<section>, fn <n>)

| | |
|---|---|
| Letter, English | exact sentence(s) |
| Letter, Arabic | exact sentence(s) from the transcription; note any EN/AR difference |
| Source as cited | work, vol/page as the letter gives it; correct locus + edition if different |
| Source text (full passage) | the Arabic passage, wider than the letter's excerpt, with the letter's part in **bold** and the omitted part visible; `q.py cut ...` command |
| Translation | your own precise translation of the passage |
| 1. Quoted accurately? | yes / altered (how) |
| 2. Cut short or stripped of context? | verdict + what was left out and what it changes |
| 3. Minority view? | verdict + evidence |
| 4. Contradicted within the madhhab? | counter-quote(s), Arabic + translation + cite + tag (muʿtamad/minority), or "no" |
| 5. Contradicted by the scholar's own other/later works? | counter-quote(s) or "none found in <works checked>" |
| Verdict | one of: Accurate and fair / Accurate but stripped of context / Cut short (changes meaning) / Minority view presented as standard / Misattributed / Contradicted by the school / Not found at cited place, + one sentence |
| Links | shamela.ws/book/<id>/<page> or OpenITI file path |
| Earlier project work | pointer (audit part/finding, review correction) or "new" |

End your file with: "Not verified" list and a coverage line (works actually read).
Return to the caller a SHORT summary (≤250 words): verdict per quote, plus any finding that reverses an earlier project finding.
