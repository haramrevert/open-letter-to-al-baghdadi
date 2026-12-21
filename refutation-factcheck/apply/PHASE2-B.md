# Phase 2B: cross-note items, consistency (K), redlines (R), build fixes (B) and the 18 new points

Follow APPLY.md (same folder) for the rules, style and voice. You edit the working copy directly: /mnt/project-files/refutation-factcheck/apply/source/. You alone own these files:
- ann/final.json (the notes)
- ann/wrong_in.json (verdict lines and redlines)
- build.py

Another worker owns sections_final.json, cmp_glossary.json, extras.json, ref_table.json, app_*.html and template.html at the same time. If one of your items requires a change in those files, do NOT edit them. Write the change to out/handoff-B.json instead, as [{"id","file","where","change"}].

Load and save the JSON with python3 (ensure_ascii=False, indent=1). Run `python3 build.py` at the end. It must run without errors and must report no unmatched highlight strings.

## Items
1. The GLOBAL list in pkg/OTHER.json: K-01..K-24 (K-09 and K-10 included, as recorded), R1-R6 and B-1..B-6. approved.json → final[<id>] gives the approved version and text; the original texts are in ../proposed-changes.md, Section 2 (K) and Section 3 (R, B). K-01's approved text is K-01.r2.
   - Many K items say "note X says A, note Y says B, fix both". The phase-1 writers have already rewritten the notes, so check the current text before you edit. Some K fixes will already be in place; log those as "already".
   - B-1 (render Sources entries as links) is a fix in build.py. Note that phase 1 already turned sources into <a> links, so make sure the build no longer escapes them.
2. Leftover halves that the phase-1 writers could not apply, because they target a note outside their package. Find each change's text in approved.json and apply only the missing part:
   - C-066 → es-09-takfir
   - C-228 → ef-origin-prisoners (paragraph and verdict basis)
   - C-339 → rec-onrecord-rebellion
   - C-272 → late-origin-9-13
   - C-183 → cmp-s8-fitna: after "al-Ṭabarī 3/574" add "(on 2:190 itself Mujāhid reads a general order to fight the unbelievers, 3/562)" with its link
   - C-138 → es-24-emigration verdict line
   - C-112 → es-19-evil-acts
   - M-1004.r1 → add al-Juwaynī's «فانتفى الإجماع بالإجماع» to rec-onrecord-caliphate, ef-origin-consensus and aud-f6-consensus
   - C-137.r1 → ef-origin-hijra
   - C-199 → ef-f-cause-harb
   - M-0272 → the reverse cross-reference in note 39 (aud-f5-quietism-accurate)
   - C-270.r1 → sira-umar-old-dhimmi (check it is there)
   Also check phase1-issues.md in this folder and fix anything that is fixable.
3. Verdicts the owner approved on 21 Dec:
   - es-19-evil-acts (C-329.r1 and M-0160.r1): the verdict becomes "Partly misapplied", in the verdict line and in the lead.
   - C-266.r1 (note 139): "one-sided" becomes "partly one-sided".
   - C-140/C-142: option (a). Keep "On its central legal questions" and list the questions. Apply the footnote-3 grading correction from C-140.r1.
   - C-291.r1: accepted as written.
   - C-072.r1: keep "even in jest" for all four schools.
   - es-23-homeland: keep the dated "(corrected 19 Dec 2026)" notice, because its verdict changed.
4. The 18 new points against the letter, approved by the owner. The list is ../missing-points.md, Section 1 table A (rows 1-18). Add each point to the note that covers its section, or create a new note when none fits.
   - A new note uses the final.json schema. Choose id, cat, severity (strong = 2, medium = 1), section, title, en/ar highlight strings that match the letter text exactly, body and sources. Add a wrong_in record when it makes sense.
   - Use the exact quotes and links in the table. Re-check each link with curl on Shamela.
   - The owner's adjustments:
     - Point 10 (al-Shawkānī's regional rulers) goes in as opinion only, under K-01.r2's one-imam athar (Muslim 1853).
     - Point 16 (reasons for the Mecca exceptions) is labelled Ibn Isḥāq's report without a chain (C-236.r1); only Ibn Abī Sarḥ's apostasy is chained.
     - Point 7 (the 99% claim) is worded as an ilzām under §9c's first sentence: «ولا يجوز أن يُفَسَّر مقتضى عمل بتفسير غير صاحب هذا العمل إذا كان عملاً عليه اختلاف بين المسلمين». State both limits: the letter frames it conditionally ("in this case"), and if al-ʿAdnānī's declaration said that non-pledgers are outside Islam, the reading is ISIS's own (still unverified).
     - Point 1 fits K-01.r2.
     - Point 2: give al-Nawawī's consensus as his claim.

Log: out/phase2B.log.json, as [{"id","target","status","detail"}]. Final message: counts, every skipped or conflict item, the ids of any new notes, and whether the build is clean.
