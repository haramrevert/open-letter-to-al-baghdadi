# Brief: check the 24-point executive summary of the 2014 Open Letter to al-Baghdadi

## The person's ask (their words)
"Check the executive summary with the 24 points of what is permitted/forbidden/obligatory in Islam. Check whether the letter itself goes against this, whether they misrepresent the meaning, whether they cherry picked certain madhabs for this and if there is a difference of opinion here, or whether they are lying by omission."

## The points
English: /mnt/project-files/annotated-letter/source/en_text.md, lines 7-31 (`@section summary`). Body sections s1..s24 in the same file match the 24 points by number (section N = point N); footnotes at the end ([^N]).
Arabic: /mnt/project-files/annotated-letter/source/ar/p23-33.txt, from the line `@h مختصر تنفيذي` (about line 72-95). Body in ar/p01-11.txt, p12-22.txt, p23-33.txt (footnotes [^page-N]).

## For each point you own, answer these six checks
1. **Body vs summary.** Quote the summary (EN + AR) and the body section it condenses. Does the body say something narrower, wider, or different? Does the letter elsewhere contradict the point or do the forbidden thing itself (e.g. the letter cites a part of a verse while point 1 forbids that; declares disputed matters "forbidden in Islam" while point 4 allows difference)?
2. **Arabic vs English.** Any difference in force or scope between the two summaries (e.g. AR 24 «لا هجرة بالضرورة» vs EN "does not require anyone to emigrate anywhere"; AR 1 «شروط الاجتهاد» vs EN "learning requirements"). Check /mnt/project-files/letter-comparison/arabic-vs-english-comparison.md first; add only what it lacks.
3. **Meaning misrepresented.** Are the proofs the letter gives for the point used against their plain sense or context? (Reuse audit findings; verify new ones.)
4. **Madhhab selection / real disagreement.** What do the Ḥanafī, Mālikī, Shāfiʿī, Ḥanbalī schools (and Ẓāhirīs) actually hold, from their own relied-upon books with page: manual position, internal dissent, fatwa-preferred view? Is the point a consensus, a majority view, one school's view, a minority view, or a modern view? Does the letter present it as "Islam" without disclosing the disagreement? Which school(s) did it pick from?
5. **Omission.** What directly related rulings, conditions or exceptions does the point leave out that change its meaning (e.g. "innocent" undefined; envoys vs journalists; apostasy ruling absent from "no compulsion"; ijbār in women's rights; ḥudūd that the schools fix)?
6. **Verdict** (one of): Accurate / Accurate but incomplete / Overstated (absolute where schools differ) / Minority or modern view sold as "Islam" / Contradicted by the letter's own body / Misrepresents its proofs / False. Plus one sentence. Use "lie" only per the skill's definition (a statement that departs from reality, proved from the text; intent is a separate claim).

## Build on existing work. Do not redo it.
grep these, never print whole:
- /mnt/project-files/audit/Letter_to_Baghdadi_audit.md (365 KB). Part A findings 1-14 (lines ~85-536), B (translations), C (sira), D/D2 (claim by claim), E (genealogy), F (fiqh dictionaries, jihad).
- /mnt/project-files/audit/review-parts-D-E-F.md: independent review. Where it corrects the audit, the review wins (e.g. Tabari 21/185 records «لا يجوز قتل الأسير», so "nobody before held it" is withdrawn; Rawda 10/46 asahh validates a conqueror's caliphate; D2-F5 ijbar strengthened).
- /mnt/project-files/letter-refusals/refusers-critics-and-silent-scholars.md section 4 (from line 239): high-ranked scholars on record against each numbered point, with quotes. Also its review file letter-refusals/review-refusals-and-contradictors.md.
- /mnt/project-files/letter-comparison/arabic-vs-english-comparison.md.
- /mnt/project-files/asbab-al-nuzul/*.md (2:256 dating etc., and the review file there).
- /mnt/project-files/annotated-letter/source/ann/*.json (annotations already on the page; grep by keyword).
- /mnt/project-files/classical-quotes/work/*.md: another thread is auditing every classical quote the letter uses. Reuse its verdicts where present; don't redo per-quote audits. Your job is the RULING in each summary point.
When you reuse a finding, cite it ("audit A-F5", "review D2-F5 corrected") and carry the quote + page over. A reused quote must have a Shamela link or a recorded q.py cut.

## Method (islamic-critical-scholarship skill; summary)
- A quotation is read on a page or it is not used. Tool: /home/user/tools/q.py (find / cut / meta / verify). Every NEW Arabic quotation is a `q.py cut` output pasted unchanged, with the command in backticks beside it, OR a Shamela page you read (shamela.ws/book/<id>/<page>).
- OpenITI: `git clone --depth 1 --filter=blob:none --sparse https://github.com/OpenITI/0700AH /home/user/oiti/0700AH` then `git sparse-checkout add data/<author>/<work>`. Repos by 25-year death period. /home/user/oiti/ is shared with other agents: if a repo folder exists, only `git sparse-checkout add`; never delete. Prefer Shamela00NNNNN files; run `meta`. shamela.ws is reachable from the shell and WebFetch.
- School positions from relied-upon books with page (Ḥanafī: Hidāya/Fatḥ al-Qadīr, Badāʾiʿ, Radd al-muḥtār; Mālikī: Mudawwana, Dhakhīra, Mawāhib/Dasūqī; Shāfiʿī: Umm, Rawḍa, Minhāj + Tuḥfa/Nihāya/Mughnī al-muḥtāj; Ḥanbalī: Mughnī, Kashshāf, Inṣāf; Ẓāhirī: Muḥallā). Name the layer. Tag counter-quotes muʿtamad / minority / dissent. Present every side with real advocates, including where the letter is RIGHT or the schools support it (say so plainly).
- Read the whole passage around each quote.
- Voice: Mohammed by name, no honorifics/blessing formulas, no "Imam"/"Shaykh al-Islam" in your own words, no em dashes. Quotations unaltered.
- Budget: WebFetch ~100/hour and WebSearch ~200 shared by all agents; prefer existing project files, then OpenITI + q.py.
- /mnt/project-files is a network mount: never search the whole folder; re-read your file ~10 s after writing.
- Unverifiable items are left out of the entries and listed under "Not verified".

## Output, written to /mnt/project-files/executive-summary/work/points-<range>.md

### Point N. <short English title>
| | |
|---|---|
| Summary, English | exact |
| Summary, Arabic | exact + my precise translation |
| Body section | the body's key sentence(s), EN (and AR where it differs) |
| 1. Body vs summary / letter goes against it | finding + quotes |
| 2. Arabic vs English | finding |
| 3. Meaning of proofs misrepresented | finding |
| 4. Schools and disagreement | per school: position, book, page, Arabic quote + translation, tag; is it consensus/majority/one school/minority/modern? which school(s) did the letter follow? |
| 5. Left out | the omitted rulings/conditions, with sources |
| Scholars on record against | pointer to refusals §4 entries (name, rank, text) |
| Verdict | category + one sentence |
| Sources | links / OpenITI paths |
| Earlier project work | pointers, or "new" |

End with "Not verified" and a coverage line (works actually read). Return to the caller a SHORT summary (≤300 words): verdict per point, and any finding that reverses earlier project work.
