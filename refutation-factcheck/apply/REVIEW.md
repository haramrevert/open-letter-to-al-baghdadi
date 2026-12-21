# Independent review of the applied changes

You did not write these edits. Check that the owner's approved changes were written into the page faithfully, correctly and by the owner's rules.

- Old source: /mnt/project-files/annotated-letter/source/ann/ (final.json, wrong_in.json, extras.json, sections_final.json, cmp_glossary.json, ref_table.json)
- New source: /mnt/project-files/refutation-factcheck/apply/source/ann/ (same files). The built page is at source/dist/letter-to-baghdadi-annotated.html.
- What was approved: approved.json (final[id] = approved version and text), plus ../work/minor-triage/approved-before.md (the owner's rulings).
- Logs: out/notes/*.log.json, out/phase2A.log.json, out/phase2B.log.json, out/phase3.log.json.
- Rules: ../work/minor-triage/BRIEF.md (rules 1-10).

Sampling, aiming for about 80 changes:
- all approved changes of severity 3 (the C-ids with sev-3 revisions in approved-before.md);
- the 5 new notes (mp-*);
- 10 random notes from each phase-1 slice (pkg/slice1-6.txt);
- 10 random glossary, appendix and citation-table changes.

For each sampled change, compare the old and new text. Check that:
(a) the approved text was applied completely and nothing else was changed;
(b) no counter-evidence or a quote's condition was lost;
(c) every new or changed book quote links to the exact page (curl Shamela, strip diacritics [\u064B-\u0652\u0670], and find the quote);
(d) the voice and labels follow the rules: opinions labelled as opinions, modern sources marked modern, "Mohammed", no em dashes, "humiliated" for saghar;
(e) the Arabic quotes match their sources and the translations are by meaning.

Also confirm for the whole page:
- No note lost text that no change asked to remove. Diff the body lengths per note; for each note that shrank by more than 30%, read it and check that the removal was approved.
- Every id in approved.json appears in some log with the status applied, already, conflict or skipped.

Do not edit any files. Write findings to out/review.json as [{"where","problem","evidence","fix"}] and a short summary in out/review.md. Final message: the number of checks done, the number of problems (with severity), and the most serious ones in one line each.
