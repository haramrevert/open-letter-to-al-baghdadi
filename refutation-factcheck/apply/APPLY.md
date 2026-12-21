# Applying the approved changes to the annotated page

The owner has approved a set of changes to the annotated page of the 2014 open letter to al-Baghdadi. Each change was approved either as originally proposed or in a revised form. You now write them into the page's source data. Do not re-judge whether a change should be made; the owner has approved it. Make it exactly, cleanly and consistently.

## Inputs
- Your package files: pkg/<note-id>.json in this folder (/mnt/project-files/refutation-factcheck/apply/). Your slice lists the note ids. Each package holds:
  - "note": the current note object from final.json (fields id, cat, severity, section, title, en, ar, body (HTML), sources, report, src);
  - "wrong_in": its verdict record (wrong_in, basis, verdict_line, redline [{lang, strike, fix}]), or null;
  - "changes": the approved changes. "apply_text" is the approved text. When "approved_version" ends in .rN it is a revision and apply_text wins over original_proposal. When "approved_version" equals the id, apply the original proposal's "Proposed" text. "choice" records an owner choice.
- Letter text, for highlight strings: /mnt/project-files/annotated-letter/source/en_text.md and ar/*.txt.
- The owner's rules (follow them in all wording you write): /mnt/project-files/refutation-factcheck/work/minor-triage/BRIEF.md (rules 1-10) and approved-before.md in the same folder.

## What to do, for each note
1. Apply every change to the note's title, body, sources, en/ar highlight strings, severity or cat, and to its wrong_in record (verdict_line, wrong_in, redline), as each change requires.
   - Link fixes: replace the URL with the exact page URL given.
   - Speaker fixes: name the right speaker.
   - Translations: as approved.
   - "Remove", "drop" or "replace" instructions: carry them out literally.
2. Write in the page's existing style: HTML paragraphs <p>…</p>; Arabic as <span lang=ar dir=rtl>…</span> in «»; every book quote followed by its page link (a tags with https href). Keep the voice: "Mohammed", no honorifics, no em dashes. Label opinions as opinions. Mark modern sources as modern. Where a change asks for classified evidence lists (A Mohammed, B Companions for, C Companions against, D later, E Qur'an, F opinions), use them.
3. Highlight strings ("en", "ar") must be exact substrings of the letter text. The build matches EN ignoring punctuation, and AR ignoring tashkeel, hamza forms and spaces. Change them only if a change says so, and check every new string with grep against en_text.md / ar/*.txt.
4. Sources: render each source as a plain HTML link (<a href="https://...">label</a>). Do not leave escaped markup. Merge duplicate entries so that each keeps its exact page link.
5. Remove reader-visible internal remarks such as "(corrected 20 Dec 2026: ...)", "Part D2 adds", "Agent N". The exception: keep a dated notice where the note's VERDICT changed (as in note 39).
6. When two changes conflict, the revision (.rN) wins over an original proposal, and a later revision wins over an earlier one. Record the conflict in the log.
7. Do not renumber notes or change ids.

## Output, per note
- out/notes/<note-id>.json: {"note": <the full updated note object>, "wrong_in": <the updated record, or null>}
- out/notes/<note-id>.log.json: [{"id":"M-xxxx","status":"applied|already|skipped|conflict","detail":"one line"}]. Use "skipped" only when a change cannot be applied, for example when its target text does not exist; say why.

/mnt/project-files is a network mount: after writing, wait 10 s, then re-read each file and check that it parses as JSON. Use python3 to load and dump the JSON (ensure_ascii=False, indent=1). Never hand-edit the JSON structure.

Your final message: the notes done, the counts of applied / already / skipped / conflict, and every skipped or conflict item in one line each.
