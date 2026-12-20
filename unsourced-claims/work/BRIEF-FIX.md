# Brief: fix the 42 report errors found by the source check

Project: an audit of the 2014 "Open Letter to al-Baghdadi", judged by the Islamic tradition's own standards (sourced, non-apologetic; islamic-critical-scholarship style). A source check (20 Dec 2026) found 42 places where a report's reference or claim is wrong. Each now carries an in-place note `*source check 20 Dec 2026: ...*` (in final.json: `<i>source check 20 Dec 2026: ...</i>`) next to the correct page link. The person asked to fix them.

## Input
`/mnt/project-files/unsourced-claims/work/fix-list.json`: id, file, line, section, claim, ref, anchor, url (correct page), label, printed, evidence, note (what is wrong).

## Where to edit
Edit ONLY the working copy in the git clone: `/home/user/open-letter-to-al-baghdadi/` (same relative paths, except `annotated-letter/source/ann/final.json` is `annotated-letter/ann/final.json` there). Do not edit /mnt/project-files; the main session copies the results over.

## For each item
1. **Re-verify first.** Open the page (`python3 -I /mnt/project-files/unsourced-claims/work/sh.py page <book> <page>` or `pg.py <book> <page> "<regex>"` for Shamela; `ss.py "<phrase>" [book]` to search; WebFetch for web pages, archive.org/cors/<id>/<file> for archive.org OCR). The first-pass agent may itself be wrong. If on checking the report was right, restore the report's reference, drop the source-check note, and record `reverted` in your log.
2. **Fix the text**, not just the reference: correct vol/page, hadith number, edition, attribution (e.g. a quote that is Ibn Ḥazm's not al-Ghazālī's), dates, school (al-Haytamī is Shāfiʿī), and any sentence, verdict or translation that rests on the error. If a correction weakens or overturns the report's point, say so plainly and change the verdict line; never soften it to protect the argument. Translate Arabic by meaning, not word for word.
3. **Replace the source-check note** with the corrected text plus a short marker in the report's existing style: ` *(corrected 20 Dec 2026: was "<old ref/claim>")*` — keep the page link (exact page; Shamela links may add `#:~:text=` with 3-8 percent-encoded Arabic words copied exactly from the page).
4. **Ripple:** grep the same report and the other reports in the repo (`grep -rn` over the .md files and annotated-letter/ann/final.json, ann/extras.json, ann/wrong_in.json) for the same wrong reference or claim (e.g. "Rawḍa 10/46" used for the two-imams rule, "Abū Dāwūd 2762", "al-Kāfī 1/328", "5/413", "3/85"), and fix every place that carries the same error, including summary tables, verdict tables and the annotated-page notes. Careful: the same reference may be correct in another context (e.g. Rawḍa 10/46 is right for the conquest/taghallub ruling) — only change places that use it for the wrong claim.
5. Keep markdown tables valid (escape `|` inside cells) and final.json valid JSON (check with python json.load after each edit to it).

## Output
- `/mnt/project-files/unsourced-claims/fix-log.md`: one row per id: report, what was wrong, what it is now, page link, status (fixed / fixed-with-verdict-change / reverted / could-not-verify), plus a section listing every ripple edit (file:line, before → after). Lead with a short list of the corrections that change a verdict or weaken an argument.
- Final reply (under 200 words): counts by status, the verdict-changing ones, and every file you edited.

## Rules
- /mnt/project-files is a network mount: trailing slash on its path, don't search the whole folder, re-read the log ~10 s after writing.
- No git commits or pushes; the main session does that.
- No source-check note for these 42 may remain in the repo when you finish (grep "source check 20 Dec 2026" should only find not-found markers: "no page source found").
