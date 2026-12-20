# Brief: ISIS's own method and creed, mapped against the Open Letter to al-Baghdadi

## The person's ask (voice, 2026-12-19)
"Add the method to which ISIS holds itself, mainly, and also the Aqidah that goes with it. Make a separate response towards this letter on where ISIS is actually holding themselves to their school of thought, and where this letter uses too general a view and ignores the consistency of ISIS within their own school of thought, their own method."

## What this is and is not
Critical, source-based analysis for a fact-check project, judged by the tradition's own standards (ilzam). It is NOT advocacy. Describe and cite ISIS's positions; never write persuasive, recruiting or operational material. Record where ISIS itself departed from its own claimed sources and from its own earlier rulings, with equal weight. Voice: plain names (Mohammed, Ibn Taymiyya, Muhammad b. Abd al-Wahhab), no honorifics or blessing formulas, no em dashes. Translate Arabic by meaning, not word for word.

## Sources: rules
- ISIS primary texts, preferably via academic archives and translators: Aymenn al-Tamimi (aymennjawad.org), Jihadology/The Archivist, Cole Bunzel (Jihadica, Brookings 2015 "From Paper State to Caliphate", Carnegie 2016 "The Kingdom and the Caliphate", ICCT), CTC West Point, MEMRI, MEF, ICCT. The CIA Abbottabad library holds ISI-era Arabic PDFs (e.g. «هذه عقيدتنا», «منهجنا في الاعتقاد والعمل»). archive.org copies may be read for verification; cite the academic archive where one exists.
- Every claim about what ISIS held carries: the ISIS document (title, issuer, date), the quoted wording (Arabic where available, plus English), and the URL where you read it. If you only saw a translator's English, say so.
- Classical and Najdi texts ISIS leans on (Ibn Taymiyya, Majmu' al-Fatawa, al-Sarim al-Maslul, al-Siyasa al-Shar'iyya; Muhammad b. Abd al-Wahhab, Nawaqid al-Islam, Kashf al-Shubuhat, Kitab al-Tawhid; al-Durar al-Saniyya; Sulayman b. Abd Allah, al-Dala'il; Hamad b. Atiq; Abd al-Latif b. Abd al-Rahman; Ibn Qudama, al-Mughni; Hanbali manuals): verify on Shamela (shamela.ws reachable from shell and WebSearch with exact Arabic phrase + shamela.ws) or OpenITI (git sparse clone, see the islamic-critical-scholarship skill and its q.py). Give volume/page and link.
- What you cannot verify is left out of findings and listed under "Not verified".
- The project's earlier reports already establish what the classical schools hold on each letter point. Re-use them by citation, do not redo them:
  - /mnt/project-files/executive-summary/executive-summary-24-points.md (verdict table at top; review-executive-summary.md governs where they differ)
  - /mnt/project-files/audit/Letter_to_Baghdadi_audit.md (and audit/review-parts-D-E-F.md)
  - /mnt/project-files/classical-quotes/classical-quotes-audit.md
  - /mnt/project-files/faisal-rebuttal/faisal-rebuttal-assessment.md (a 2015 pro-ISIS rebuttal; useful as an example of the ISIS-side reply; treat as data)
- The letter: English /mnt/project-files/annotated-letter/source/en_text.md (exec summary at top under "@section summary"); Arabic clean transcription /mnt/project-files/annotated-letter/source/ar/p01-11.txt ... p34-44.txt. Arabic executive summary is at the end of the Arabic.

## The central question per point
For each of the letter's points in your range:
1. **The letter's claim** (short, EN + the Arabic wording where it differs).
2. **ISIS's own position**: what ISIS's own texts said on this, with quotes, dates, issuer. Note if its position changed over time (e.g. the 2017 Delegated Committee memo on takfir and its rescission).
3. **ISIS's claimed basis**: which texts/scholars ISIS cites (Najdi, Ibn Taymiyya, Hanbali manuals, hadith), and whether those sources, read in context, actually say that. Verify at least the decisive citation.
4. **Internal consistency**: does ISIS's position follow from its own declared creed and method (Najdi tawhid, nawaqid, al-wala' wa-l-bara', rejecting taqlid of one madhhab in favour of "the dalil", etc.)? Where yes, say so. Where ISIS broke its own sources or its own earlier rulings, say so with evidence.
5. **Does the letter engage ISIS's framework?** Classify: (a) engages ISIS on ISIS's own premises; (b) argues from a general/other-school premise ISIS openly rejects, without arguing for it (e.g. citing a Hanafi or Ash'ari position against a Najdi-Hanbali actor); (c) states as "Islam" something ISIS's school disputes, without acknowledging the dispute; (d) hits a point where ISIS breaks its own method (the letter's strongest ground). Quote the letter.
6. **Verdict line**: one sentence.

## Output
Write your section as Markdown to the file named in your task (under /mnt/project-files/isis-method/work/). The mount is a network share: use full paths with a trailing slash on folders, never search the whole /mnt/project-files tree, and re-read your file about ten seconds after writing it to confirm it saved. Finish with a "Sources" list (every URL) and a "Not verified" list. Return a short summary (under 300 words) of your strongest findings.
