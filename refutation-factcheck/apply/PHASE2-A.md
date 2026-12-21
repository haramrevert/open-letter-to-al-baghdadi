# Phase 2A: approved changes outside the notes

Follow APPLY.md (same folder) for the rules, style and voice. One difference: you edit the working copy directly. The working copy is /mnt/project-files/refutation-factcheck/apply/source/. Only you write to these files:
- ann/sections_final.json (section verdicts)
- ann/cmp_glossary.json (glossary)
- ann/extras.json (appendices: d, ef, asbab, sig = ranking, rec = critics/silent, late, rec3)
- ann/ref_table.json (citation table)
- ann/app_arabic.html
- ann/app_ibnashur.html
- template.html (page intro, method text)

Do not touch final.json, wrong_in.json or build.py; another worker owns them.

Your changes are in pkg/OTHER.json, keyed by target: "section-verdict:sN", "app-glossary N", "app-citations row N", "app-ranking ...", "app-critics ...", "app-origins ...", "app-arabic ...", "app-ibnashur ...", "app-method", "page-intro". The "GLOBAL" key (K-, R, B- items) is NOT yours. Skip it.

Also apply:
- C-303: it targets the s13 section verdict. Its text is in proposed-changes.md and in its revision, if any: grep approved.json.
- The approved citation recount (M-1209, M-1222, M-1224, M-1225 in approved.json). Correct the rows, then recount from the table. Expected: 151 = 137 correct, 9 wrong, 5 not reached; Qur'an 89 = 87 correct, 2 wrong; hadith and book 62 = 50 correct, 7 wrong, 5 not reached. Update every place that prints these counts, including any count text in template.html, extras.json or sections_final.json. If your recount differs, use the table's actual count and report the difference.
- The owner's ruling K-01.r2 (al-Baghdadi's caliphate): grep its "apply_text" in approved.json. Wherever the appendices (extras: rec3, sig, d) say his authority covered "only the people inside his territory" or "cannot make him caliph of all Muslims", rewrite it to K-01.r2's wording: on the conquest route, in the 2014 vacancy, bay'a was binding on all Muslims while he held power; it lapsed in 2017-19; the regional-ruler rule is opinion; the election-route conditions are still disputed.

How to work: load each file with python3 json, edit it, and dump it with ensure_ascii=False, indent=1. Keep the existing structure. Before you edit, find out where each target lives by grepping and by reading how build.py renders the file. Afterwards run `cd /mnt/project-files/refutation-factcheck/apply/source && python3 build.py`. It must run without errors and must report no unmatched highlight strings.

Write a log to out/phase2A.log.json in this form: [{"id","target","status","detail"}]. Final message: counts, every skipped or conflict item, and the final citation counts.
