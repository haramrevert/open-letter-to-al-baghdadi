# Phase 3: cross-file leftovers

Follow APPLY.md for the rules, style and voice. You are the only writer now, so you may edit any file in the working copy /mnt/project-files/refutation-factcheck/apply/source/: ann/*.json, ann/app_*.html, template.html and build.py. Load and save JSON with python3 (ensure_ascii=False, indent=1).

Apply:
1. Every entry in out/handoff-B.json (24 changes from the K items, for sections_final, extras, cmp_glossary, ref_table and app_ibnashur). Check each target's current text first: phase 2A may already have covered some.
2. The note-side halves that phase 2A could not make. These are in final.json and wrong_in.json. For each, find the change text in approved.json (final[<id>]) and apply only the part that belongs in the notes:
   - C-335, C-336, C-357, C-358, C-367, C-376
   - C-383: the "more than twelve centuries later" wording
   - C-387: notes sig-ranking-overview and cmp-sum1-ijtihad
   - C-389, C-390, C-395
   - C-400: the "summary sentence" in a note
   - C-414: "the jizya frame, the weakness and minority status of the reports"
   - C-419: its "second place"
   - M-1207: note cq-D5b-kashf-page, the "three editions" fix
   - M-1224: the old 133/8/10 figures in note text. The counts must now be 137/9/5, Qur'an 87/2, hadith and book 50/7/5.
3. Also fix sig-ranking-overview's "42 score 0-2" against "Among the 41". Count from the ranking data in extras.json and use the true number. The approved K-10.r1 says 41 score 0-2.
4. Clean-up search across the whole built page (dist/letter-to-baghdadi-annotated.html, read with grep):
   - em dashes outside letter highlight strings;
   - "corrected 20 Dec";
   - "Agent ";
   - "Part D2";
   - "the Prophet" in our own voice;
   - honorific formulas in our own voice;
   - "humbled" for saghar;
   - escaped "&lt;a href";
   - "{AR(".
   Fix any that are in our own text. Quotes of the letter, and quotes inside sources, stay as they are.
5. Run python3 build.py. It must be clean: no unmatched spans, no unknown note references.

Log: out/phase3.log.json. Final message: counts, anything skipped and why, and the build result.
