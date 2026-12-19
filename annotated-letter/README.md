# Annotated side-by-side edition of the Open Letter to al-Baghdadi

`dist/letter-to-baghdadi-annotated.html` is a single self-contained page (text, fonts, scripts inline) that works offline.

- `en_text.md`: English text from the PDF text layer, one paragraph per `@p<page>` line, sections `@section`, letter footnotes at the end.
- `ar/*.txt`: clean Arabic transcription of all 44 pages of the Arabic PDF (its text layer is broken), read from page images and checked a second time against 300 dpi renders. Format: `=== p-NN`, `@section`, `@p` / `@p+` (continues from previous page) / `@h`, footnotes `[^NN-k]`.
- `ann/final.json`: the 117 notes (cat, severity, section, title, `en`/`ar` highlight strings, body HTML, sources). `sections_final.json`: per-section verdicts. `cmp_glossary.json`, `ref_table.json`: glossary and citation check. `wrong_in.json`: per note, which version is wrong (both/en/ar/none) and the redlines (strike + fix). `ref_recheck.json`: independent recheck of the wrong references.
- `python3 build.py` rebuilds `dist/`. Highlight strings are matched ignoring punctuation (EN) and tashkeel, hamza forms and spaces (AR); unmatched strings are reported.
