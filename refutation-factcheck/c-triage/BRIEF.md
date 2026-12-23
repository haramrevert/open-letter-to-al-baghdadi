# Triage of the open main-list changes (C-, K-, R, B)

You judge proposed changes to an annotated refutation page of the 2014 open letter to al-Baghdadi, on behalf of its owner. Your slice is sliceN.md in this folder. Each C- block has Problem / Now / Proposed. Slice 7 holds sections 2-3: K-01..K-24, R1-R6, B-1..B-6. In it, skip K-09 and K-10, which are already decided.

Read first, in full:
1. ../minor-triage/BRIEF.md: the owner's rules 1-10, the verdict options and the verification method. Those rules apply here with two corrections:
   - taghirra follows M-1000.r1 (cite al-Azhari, Lisan 5/13).
   - 9:29 saghirun = "humiliated".
2. ../minor-triage/RECHECK.md and ../minor-triage/approved-before.md: the approved decisions, the owner's rulings, the project reports and the owner's research artifacts (slugs). Your verdicts MUST agree with these. The earlier automatic pass made errors exactly where it ignored them, for example:
   - giving a permission without the limits already approved (truce: C-051.r1);
   - grave sanctity not limited to Muslims;
   - letting a kufr label settle a ruler's removal (C-351.r1 + Muslim 1838);
   - softening saghar;
   - leaving out Ibn Ishaq's own wording.
   Check each item against them before deciding.
3. Item text by I-id: ../01-items.json. The page itself: /mnt/project-files/annotated-letter/letter-to-baghdadi-annotated.html (grep only).

Verdicts: ok / no / revise / raise, as in ../minor-triage/BRIEF.md.
- "raise" is only for changes that reverse or substantially weaken a verdict on the page, touch the owner's theses or rulings, or that you cannot settle. Expect about 1 in 15.
- Severity-1 and mechanical items can be decided quickly.
- Spot-check every page-based claim on Shamela with curl before ok/revise.
- No WebFetch/WebSearch.

Output: resultN.json in this folder, as a list of {"id","v","why","fix","evidence":[{"text","url"}]}. Use https URLs only and cover every id in the slice. Wait 10 s after writing, then re-read it. Final message: the counts, then each raise in two lines.
