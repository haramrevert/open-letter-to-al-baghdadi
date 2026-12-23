# Agent 1: item inventory of the annotated page

Source of truth: the built page `/mnt/project-files/annotated-letter/letter-to-baghdadi-annotated.html` (built 20 Dec 08:28 from `source/ann/final.json` etc.), parsed with BeautifulSoup; every `<span lang=ar>` and every `<a href>` in every note body and appendix was extracted, then attached to its sentence, translation, link and (heuristic) speaker. Item file: `01-items.json` (5469 items).

## What reaches the reader (confirmed in build.py and the built HTML)

- Page head (template.html): lede, "The finding in brief" (intro + 5 points), "Method and sources" (app-method). Items: `page-intro ...`, `app-method`.
- 22 section verdicts ("Our reading", from sections_final.json; s3, s7, s14, s15, s17, s18, s19 are empty and not shown).
- 230 notes: title, chip (cat, severity), wrong-in chip, verdict_line + basis (wrong_in.json), body HTML, Sources list (final.json `sources`), plus redlines (wrong_in.json `redline`: strike + fix drawn inside the letter text).
- Appendices, in page order: app-ranking (extras `sig`: summary_html, signatories table with Arabic names, method_audit, baghdadi_html), app-arabic (app_arabic.html), app-critics (extras `rec3` only: summary_html, list of `onrecord` notes, conclusion_html, refused, later_signers, critics table, silent table), app-origins (extras `ef` origins_summary + origins_table, with `late.origins_table_add` merged), app-ibnashur (app_ibnashur.html), app-glossary (cmp_glossary.json, 61 entries), app-citations (ref_table.json, 151 rows), app-method (template).
- NOT shown to the reader: extras `d`, `asbab`, `rec` (superseded by `rec3`); final.json fields `report`, `src`, `en`/`ar` (highlight anchors only); `aud*.json`, `cmp.json`, `review*.json`, `staged*`, `ref.json`, `ref_recheck.json`, `sira.json`, `r2-*`, `r3-rec.json`, `all.json`, `final_r1.json`, `wrong_in_r1.json`.

## Field notes for later agents

- `type`: quote (source text, Arabic and/or English), letter-quote (the letter's own Arabic or English, found verbatim in the transcription, or English found verbatim in en_text.md), citation, arabic-term, claim, verdict.
- Each Arabic span is one item. Its `english` is the translation printed right next to it (after it, or before it, or "(prose) ..." when the page glosses a term in running prose). Empty `english` = no translation printed next to it.
- English-only quotations (quoted English not attached to an Arabic span) are separate quote/letter-quote items with `notes` "English-only quotation". Many are the English half of a source quote whose Arabic is not given, or the letter's English paraphrased.
- `speaker_as_credited` is a HEURISTIC (last personal name before the quote in the sentence, else the previous sentence, marked "(prev. sentence)"). Always read `used_for`/`context` (the full sentence) before relying on it. Items whose sentence contains words like "quoted by / quotes / citing / reports from / commentary" are flagged `SPEAKER-CHECK`.
- `citation_as_printed`: the anchor text of the nearest link (plus "to NN" if the page prints a range after the link); other links in the same sentence follow after "|| also in sentence:"; `link` lists all of them, primary first. Unlinked references (Q x:y, vol/page, no.) are given as separate `citation` items "citation printed without link" when the sentence has no quote.
- `hadith_collection` is set where a hadith collection + number appears in the sentence; Ṣaḥīḥ collections (al-Bukhārī, Muslim, Ibn Ḥibbān, Ibn Khuzayma, al-Ḥākim/Mustadrak, Abū ʿAwāna, al-Mukhtāra) are flagged "ṢAḤĪḤ-COLLECTION hadith: collector's own comment to be added/checked" (the person wants every Ṣaḥīḥ hadith to carry what the collector himself said about it).
- `claim` items are every sentence of a note/appendix prose that contains neither a quote nor a link (sentences with links are carried by the citation items' `context`). Table rows of appendices are one claim item each.
- Sources-list entries are `citation` items located `note N (...) sources[k]`.

## Counts

| type | count |
|---|---|
| quote | 1082 |
| letter-quote | 429 |
| citation | 1412 |
| arabic-term | 486 |
| claim | 1764 |
| verdict | 296 |
| **total** | 5469 |

| chunk | quote | letter-quote | citation | arabic-term | claim | verdict | quote+letter-quote+citation | first item | last item | covers |
|---|---|---|---|---|---|---|---|---|---|---|
| A | 214 | 79 | 202 | 64 | 264 | 59 | 495 | I0001 | I0882 | notes 1–33; page-intro, section-verdict:summary |
| B | 195 | 84 | 202 | 90 | 281 | 62 | 481 | I0883 | I1796 | notes 34–81 (plus note 7, displayed here out of numeric order); section-verdict:intro, section-verdict:s1, section-verdict:s2, section-verdict:s4, section-verdict:s5, section-verdict:s6 |
| C | 187 | 65 | 238 | 71 | 182 | 35 | 490 | I1797 | I2574 | notes 82–113; section-verdict:s8 |
| D | 194 | 86 | 204 | 77 | 221 | 52 | 484 | I2575 | I3408 | notes 114–160; section-verdict:s10, section-verdict:s11, section-verdict:s12, section-verdict:s9 |
| E | 191 | 77 | 218 | 63 | 270 | 62 | 486 | I3409 | I4289 | notes 161–211 (plus note 40, displayed here out of numeric order); section-verdict:s13, section-verdict:s16, section-verdict:s20, section-verdict:s21, section-verdict:s22, section-verdict:s23 |
| F | 101 | 38 | 348 | 121 | 546 | 26 | 487 | I4290 | I5469 | notes 212–230 (plus note 205, displayed here out of numeric order); app-arabic, app-citations, app-critics, app-glossary, app-ibnashur, app-method, app-origins, app-ranking, section-verdict:ali, section-verdict:conclusion, section-verdict:s24, section-verdict:signatories |

Section verdicts sit in their page position (before the notes of their section), so they fall in the chunk of that section.

## Coverage

- Notes covered: 230 of 230 (missing: none). Every note has a verdict item.
- Non-note locations covered: page-intro (7), app-ranking (257), app-arabic (127), app-critics (73), app-origins (138), app-ibnashur (48), app-glossary (61), app-citations (151), app-method (22); section verdicts: 22.
- Machine cross-checks: all 1079 Arabic spans in note bodies are items; all 833 links in note bodies are in some item; all external links in every appendix are in some item (the only links not itemised are internal `#note-...` jumps).

<details><summary>Per-note list (number, id, chunk, item counts)</summary>

| no. | note id | chunk | quote | letter-q | citation | term | claim |
|---|---|---|---|---|---|---|---|
| 1 | sig-baghdadi-doctorate | A | 3 | 1 | 6 | 2 | 11 |
| 2 | cmp-cover-date | A | 0 | 2 | 2 | 0 | 6 |
| 3 | cmp-summary-placement | A | 0 | 1 | 2 | 2 | 6 |
| 4 | cmp-sum1-ijtihad | A | 3 | 5 | 6 | 0 | 11 |
| 5 | sig-hilali-inheritance-2018 | A | 3 | 0 | 4 | 1 | 4 |
| 6 | es-01-fatwa-conditions | A | 6 | 3 | 7 | 1 | 11 |
| 7 | rd-mustasfa | B | 3 | 1 | 3 | 0 | 6 |
| 8 | r4-sum2-arabic-mastery | A | 2 | 2 | 9 | 3 | 11 |
| 9 | es-02-arabic-mastery | A | 3 | 3 | 8 | 1 | 9 |
| 10 | es-03-oversimplify | A | 2 | 3 | 6 | 2 | 6 |
| 11 | es-04-difference | A | 7 | 3 | 5 | 0 | 11 |
| 12 | es-05-reality | A | 5 | 1 | 4 | 2 | 5 |
| 13 | sig-gomaa-kharijites-2013 | A | 2 | 1 | 2 | 3 | 4 |
| 14 | es-06-innocent | A | 9 | 4 | 4 | 3 | 9 |
| 15 | es-07-envoys-journalists | A | 5 | 4 | 4 | 2 | 10 |
| 16 | aud-f1-defensive-schools | A | 13 | 2 | 15 | 3 | 14 |
| 17 | rec-onrecord-jihad | A | 19 | 2 | 8 | 1 | 6 |
| 18 | es-08-defensive-jihad | A | 9 | 3 | 6 | 4 | 9 |
| 19 | aud-f4-intention | A | 15 | 3 | 14 | 4 | 10 |
| 20 | es-09-takfir | A | 8 | 3 | 5 | 2 | 10 |
| 21 | es-10-christians | A | 7 | 6 | 4 | 2 | 6 |
| 22 | aud-f9b-magians | A | 16 | 6 | 18 | 1 | 8 |
| 23 | es-11-yazidis | A | 8 | 1 | 3 | 1 | 10 |
| 24 | aud-f10-consensus | A | 4 | 5 | 4 | 2 | 8 |
| 25 | rec-onrecord-slavery | A | 13 | 1 | 8 | 3 | 6 |
| 26 | es-12-slavery | A | 4 | 2 | 3 | 2 | 10 |
| 27 | aud-f7-scope-apostasy | A | 7 | 1 | 11 | 1 | 4 |
| 28 | es-13-compulsion | A | 7 | 2 | 6 | 1 | 12 |
| 29 | es-14-women | A | 6 | 1 | 6 | 2 | 9 |
| 30 | es-15-children | A | 6 | 2 | 6 | 1 | 6 |
| 31 | es-16-hudud | A | 6 | 4 | 6 | 4 | 7 |
| 32 | es-17-torture | A | 12 | 1 | 6 | 2 | 9 |
| 33 | es-18-mutilation | A | 4 | 1 | 4 | 6 | 6 |
| 34 | rec-holds-evil | B | 5 | 3 | 4 | 1 | 6 |
| 35 | es-19-evil-acts | B | 4 | 3 | 5 | 3 | 6 |
| 36 | aud-f11-kahf-mosque | B | 2 | 1 | 3 | 2 | 6 |
| 37 | rec-onrecord-graves | B | 9 | 1 | 7 | 1 | 3 |
| 38 | es-20-graves | B | 9 | 1 | 3 | 0 | 9 |
| 39 | aud-f5-quietism-accurate | B | 13 | 0 | 9 | 0 | 11 |
| 40 | late-onrecord-s21-syria | E | 8 | 5 | 6 | 0 | 11 |
| 41 | es-21-rebellion | B | 6 | 0 | 5 | 2 | 9 |
| 42 | aud-f6-consensus | B | 8 | 3 | 5 | 2 | 7 |
| 43 | rec-onrecord-caliphate | B | 4 | 3 | 4 | 1 | 3 |
| 44 | es-22-caliphate | B | 7 | 1 | 6 | 1 | 9 |
| 45 | es-23-homeland | B | 6 | 3 | 3 | 1 | 14 |
| 46 | cmp-sum24-hijra | B | 1 | 3 | 3 | 1 | 5 |
| 47 | ef-origin-hijra | B | 8 | 1 | 7 | 2 | 4 |
| 48 | rec-onrecord-hijra | B | 7 | 1 | 6 | 1 | 3 |
| 49 | es-24-emigration | B | 5 | 4 | 4 | 2 | 8 |
| 50 | cmp-intro-quoting | B | 0 | 1 | 1 | 3 | 4 |
| 51 | aud-opinion-or-rulings | B | 1 | 5 | 3 | 0 | 9 |
| 52 | cmp-intro-nasiha | B | 1 | 0 | 1 | 1 | 4 |
| 53 | cmp-intro-fabrication | B | 0 | 3 | 1 | 0 | 4 |
| 54 | aud-majority-claim | B | 1 | 5 | 1 | 2 | 9 |
| 55 | ref-anbiya-22-107 | B | 1 | 1 | 1 | 4 | 6 |
| 56 | rd-sword-expired | B | 3 | 2 | 11 | 1 | 3 |
| 57 | ref-an-am-6-12-dropped | B | 0 | 1 | 1 | 2 | 3 |
| 58 | rd-fn3-tenses | B | 3 | 5 | 1 | 2 | 4 |
| 59 | aud-f13a-sword-grading | B | 5 | 0 | 8 | 5 | 6 |
| 60 | cmp-s1-idin | B | 3 | 0 | 1 | 2 | 3 |
| 61 | rd-usul-consensus | B | 3 | 0 | 5 | 2 | 6 |
| 62 | NEW-juwayni-mukhtar | B | 4 | 2 | 1 | 2 | 4 |
| 63 | aud-mufti-standard | B | 3 | 2 | 6 | 1 | 12 |
| 64 | cq-A4-suyuti-itqan | B | 2 | 1 | 1 | 1 | 2 |
| 65 | aud-f13c-1400-rule | B | 2 | 1 | 8 | 0 | 7 |
| 66 | asb-24-55-later | B | 4 | 4 | 6 | 1 | 5 |
| 67 | cmp-s2-taraduf | B | 2 | 1 | 6 | 4 | 8 |
| 68 | cmp-s2-istikhlaf-lexicon | B | 13 | 2 | 19 | 7 | 11 |
| 69 | cmp-s2-hakimiyya | B | 0 | 1 | 2 | 2 | 5 |
| 70 | ref-nahl-16-43-dropped | B | 1 | 1 | 2 | 4 | 5 |
| 71 | cmp-s3-albab | B | 1 | 1 | 1 | 3 | 2 |
| 72 | NEW-unflagged-weak-reports | B | 1 | 4 | 7 | 6 | 4 |
| 73 | rd-risala-praiseworthy | B | 6 | 1 | 3 | 0 | 5 |
| 74 | aud-method-merciful | B | 12 | 1 | 10 | 1 | 7 |
| 75 | cmp-s4-afw | B | 2 | 0 | 1 | 3 | 2 |
| 76 | sira-coercion-pressure | B | 2 | 1 | 2 | 1 | 3 |
| 77 | cmp-s5-ghazali-waqi | B | 2 | 3 | 1 | 3 | 6 |
| 78 | cmp-s5-ghazali-cut | B | 5 | 2 | 1 | 1 | 5 |
| 79 | rd-ibn-qayyim-change | B | 2 | 0 | 3 | 2 | 3 |
| 80 | late-hypocrites-accurate | B | 1 | 2 | 2 | 0 | 4 |
| 81 | rd-envoy-sequel | B | 12 | 2 | 8 | 4 | 11 |
| 82 | cmp-s7-ittifaq | C | 2 | 2 | 4 | 4 | 8 |
| 83 | ref-ahmad-6-306-emissaries | C | 0 | 1 | 3 | 1 | 3 |
| 84 | asb-2-190-omits | C | 10 | 2 | 12 | 2 | 5 |
| 85 | aud-f1-fard-kifaya | C | 6 | 1 | 7 | 1 | 5 |
| 86 | rd-jihad-against-muslims | C | 6 | 2 | 4 | 2 | 3 |
| 87 | aud-p15-parents | C | 3 | 3 | 5 | 1 | 6 |
| 88 | aud-f13b-greater-jihad | C | 6 | 3 | 8 | 4 | 7 |
| 89 | cmp-s8-greater-jihad | C | 5 | 4 | 14 | 8 | 4 |
| 90 | cmp-s8-fitna | C | 10 | 2 | 13 | 2 | 9 |
| 91 | ref-muwatta-abu-darda | C | 5 | 2 | 8 | 6 | 8 |
| 92 | asb-8-24-accurate | C | 6 | 2 | 6 | 1 | 2 |
| 93 | cmp-s8-hiraba | C | 1 | 0 | 3 | 2 | 8 |
| 94 | ef-f-cause-harb | C | 11 | 2 | 9 | 3 | 4 |
| 95 | sira-caravan-raids | C | 5 | 0 | 3 | 1 | 5 |
| 96 | sira-thirteen-years | C | 3 | 1 | 11 | 0 | 4 |
| 97 | ef-origin-defensive | C | 14 | 0 | 21 | 3 | 9 |
| 98 | aud-f1-ibn-taymiyya | C | 11 | 1 | 6 | 2 | 6 |
| 99 | asb-arabia-only | C | 8 | 7 | 14 | 3 | 6 |
| 100 | cmp-s8d-harsh | C | 7 | 3 | 13 | 0 | 7 |
| 101 | asb-2-193-desist | C | 3 | 2 | 3 | 2 | 8 |
| 102 | cmp-s8d-taghullu | C | 3 | 3 | 4 | 7 | 6 |
| 103 | rd-mecca-retreating | C | 6 | 2 | 8 | 2 | 5 |
| 104 | sira-abubakr-chain | C | 1 | 2 | 6 | 2 | 2 |
| 105 | cmp-s8d-deacons | C | 7 | 1 | 5 | 0 | 6 |
| 106 | sira-abubakr-burning | C | 2 | 0 | 1 | 1 | 4 |
| 107 | aud-f2-prisoners-forbidden | C | 7 | 3 | 10 | 1 | 6 |
| 108 | ef-origin-prisoners | C | 6 | 3 | 4 | 1 | 3 |
| 109 | rec-onrecord-captives | C | 7 | 1 | 5 | 0 | 5 |
| 110 | sira-badr-two | C | 6 | 3 | 8 | 0 | 9 |
| 111 | sira-regular-soldier | C | 5 | 2 | 4 | 4 | 5 |
| 112 | aud-f2-single-soldier | C | 8 | 2 | 11 | 5 | 6 |
| 113 | rd-qatada-captives | C | 7 | 3 | 5 | 0 | 8 |
| 114 | asb-47-4-captives | D | 4 | 1 | 7 | 1 | 4 |
| 115 | aud-f2-amnesty | D | 14 | 2 | 9 | 4 | 3 |
| 116 | sira-mecca-amnesty | D | 6 | 1 | 2 | 1 | 4 |
| 117 | cmp-s8d-tulaqa | D | 3 | 0 | 1 | 1 | 5 |
| 118 | aud-p16-noncombatants | D | 3 | 1 | 3 | 1 | 3 |
| 119 | cmp-s8d-dharari | D | 5 | 1 | 5 | 5 | 5 |
| 120 | cmp-s8d-accident | D | 3 | 1 | 1 | 1 | 5 |
| 121 | cq-B6-istiab-812 | D | 2 | 3 | 3 | 0 | 4 |
| 122 | cq-C1-ibn-taymiyya-distinction | D | 8 | 2 | 2 | 0 | 4 |
| 123 | cmp-s9a-asl | D | 1 | 1 | 1 | 1 | 4 |
| 124 | cmp-s9a-tabayyanu | D | 4 | 2 | 3 | 1 | 2 |
| 125 | aud-p18-qiblah | D | 13 | 2 | 6 | 2 | 8 |
| 126 | cmp-s9b-salam | D | 1 | 1 | 1 | 1 | 4 |
| 127 | cmp-accurate-renderings | D | 0 | 6 | 1 | 5 | 1 |
| 128 | cmp-s9b-daesh | D | 0 | 2 | 1 | 3 | 4 |
| 129 | ef-origin-intention | D | 7 | 2 | 12 | 3 | 5 |
| 130 | rec-onrecord-takfir | D | 12 | 4 | 7 | 2 | 7 |
| 131 | aud-f4-slips-accurate | D | 3 | 2 | 4 | 0 | 4 |
| 132 | cmp-s9c-deeds | D | 0 | 3 | 2 | 1 | 5 |
| 133 | late-origin-interpret-deeds | D | 5 | 1 | 3 | 1 | 5 |
| 134 | aud-f4-group-takfir | D | 1 | 1 | 1 | 0 | 4 |
| 135 | cmp-s9c-doubt | D | 0 | 4 | 1 | 0 | 5 |
| 136 | aud-f4-non-takfir | D | 2 | 0 | 2 | 1 | 4 |
| 137 | cmp-s9c-ibnabdalwahhab | D | 0 | 1 | 1 | 4 | 3 |
| 138 | aud-p20-dhahabi | D | 3 | 1 | 5 | 0 | 5 |
| 139 | rd-shirk-moot | D | 3 | 1 | 2 | 0 | 2 |
| 140 | ref-bukhari-4369-usama | D | 0 | 1 | 5 | 4 | 5 |
| 141 | sira-christians-byzantines | D | 2 | 2 | 2 | 0 | 5 |
| 142 | sira-pact-of-umar | D | 4 | 1 | 1 | 2 | 2 |
| 143 | asb-60-8 | D | 5 | 0 | 5 | 0 | 3 |
| 144 | aud-f9a-tabari-relocated | D | 8 | 6 | 26 | 5 | 11 |
| 145 | ef-origin-two-jizyas | D | 4 | 1 | 3 | 4 | 6 |
| 146 | cmp-s10-saghirun | D | 7 | 2 | 4 | 4 | 4 |
| 147 | late-origin-9-13 | D | 3 | 1 | 4 | 2 | 6 |
| 148 | sira-taghlib-sadaqa | D | 2 | 1 | 2 | 2 | 3 |
| 149 | sira-umar-old-dhimmi | D | 2 | 0 | 2 | 1 | 1 |
| 150 | ef-origin-yazidi | D | 2 | 2 | 5 | 1 | 7 |
| 151 | rd-q22-17-magians | D | 3 | 2 | 1 | 0 | 5 |
| 152 | late-origin-hindus | D | 3 | 2 | 1 | 0 | 4 |
| 153 | cmp-s11-mukadhdhib | D | 0 | 2 | 2 | 1 | 2 |
| 154 | aud-f9c-maliki-only | D | 5 | 1 | 11 | 1 | 7 |
| 155 | aud-f10-no-scholar | D | 6 | 4 | 14 | 3 | 10 |
| 156 | ef-origin-slavery | D | 14 | 2 | 7 | 0 | 6 |
| 157 | sira-freed-all-slaves | D | 7 | 1 | 4 | 0 | 3 |
| 158 | cmp-s12-sabaya | D | 2 | 1 | 3 | 2 | 5 |
| 159 | aud-modern-authorities | D | 6 | 2 | 6 | 1 | 11 |
| 160 | cmp-s12-freed-all | D | 6 | 6 | 10 | 5 | 6 |
| 161 | asb-88-109-abrogated | E | 7 | 1 | 13 | 3 | 2 |
| 162 | asb-10-99 | E | 2 | 0 | 5 | 1 | 1 |
| 163 | asb-18-29-cut | E | 4 | 2 | 5 | 0 | 3 |
| 164 | aud-f7-dating | E | 11 | 3 | 19 | 2 | 10 |
| 165 | late-origin-2-256 | E | 13 | 2 | 25 | 1 | 17 |
| 166 | rec-onrecord-2-256 | E | 4 | 1 | 3 | 2 | 5 |
| 167 | cmp-s13-private | E | 0 | 3 | 1 | 0 | 4 |
| 168 | aud-f8-hisba | E | 3 | 2 | 3 | 2 | 7 |
| 169 | cmp-s13-jabr | E | 0 | 0 | 1 | 3 | 4 |
| 170 | rd-forced-marriage | E | 4 | 1 | 3 | 3 | 9 |
| 171 | rd-knowledge-grading | E | 7 | 1 | 4 | 0 | 2 |
| 172 | rd-first-word-read | E | 1 | 0 | 1 | 0 | 2 |
| 173 | rd-women-rib | E | 2 | 0 | 4 | 1 | 3 |
| 174 | cq-D5b-kashf-page | E | 1 | 0 | 7 | 0 | 3 |
| 175 | ft-s15-bulugh | E | 5 | 3 | 6 | 4 | 9 |
| 176 | cmp-s16-qaswa | E | 1 | 2 | 1 | 0 | 4 |
| 177 | aud-p17-umar-famine | E | 1 | 1 | 2 | 1 | 5 |
| 178 | rd-hudud-doubts | E | 3 | 3 | 2 | 2 | 3 |
| 179 | rd-fruit-theft | E | 3 | 1 | 2 | 1 | 2 |
| 180 | cmp-s17-knives | E | 2 | 1 | 4 | 2 | 4 |
| 181 | ef-f-muthla | E | 1 | 1 | 1 | 0 | 2 |
| 182 | cmp-s18-hujja | E | 0 | 2 | 1 | 1 | 4 |
| 183 | rd-heads-displayed | E | 5 | 0 | 3 | 2 | 6 |
| 184 | rd-q7-28 | E | 2 | 0 | 2 | 0 | 6 |
| 185 | aud-f11-dispute-accurate | E | 0 | 0 | 3 | 0 | 5 |
| 186 | rd-q2-125-station | E | 3 | 0 | 1 | 0 | 3 |
| 187 | rd-muslim-976-mother | E | 1 | 1 | 5 | 1 | 2 |
| 188 | rd-graves-exemption | E | 9 | 1 | 4 | 1 | 8 |
| 189 | aud-f11-burial | E | 2 | 1 | 1 | 0 | 3 |
| 190 | aud-f5-kufr-bawah | E | 3 | 1 | 2 | 0 | 5 |
| 191 | rec-onrecord-rebellion | E | 5 | 2 | 3 | 0 | 6 |
| 192 | cmp-s21-bawah | E | 5 | 3 | 3 | 2 | 10 |
| 193 | rd-s21-refs-accurate | E | 2 | 2 | 3 | 1 | 1 |
| 194 | rd-ibn-abbas-levels | E | 13 | 3 | 14 | 7 | 9 |
| 195 | aud-f5-national-security | E | 3 | 2 | 3 | 4 | 6 |
| 196 | sig-halabi-lajna-21517 | E | 0 | 2 | 3 | 1 | 10 |
| 197 | rd-caliphate-obligatory | E | 1 | 1 | 1 | 1 | 3 |
| 198 | ef-origin-consensus | E | 8 | 1 | 6 | 0 | 5 |
| 199 | aud-f6-umar-sermon | E | 4 | 1 | 2 | 0 | 5 |
| 200 | cmp-s22-umar-taghirra | E | 1 | 4 | 2 | 2 | 5 |
| 201 | cmp-s22-mosul-imams | E | 0 | 2 | 1 | 1 | 3 |
| 202 | rec-holds-caliphate | E | 4 | 3 | 5 | 1 | 7 |
| 203 | cmp-s22-size | E | 0 | 3 | 1 | 0 | 3 |
| 204 | cmp-s22-ijma-triple | E | 3 | 2 | 3 | 1 | 7 |
| 205 | aud-p22-refs | F | 0 | 1 | 12 | 0 | 5 |
| 206 | corr-s23-citizenship | E | 6 | 0 | 10 | 1 | 7 |
| 207 | cmp-s23-watan | E | 12 | 3 | 9 | 3 | 9 |
| 208 | rec-onrecord-watan | E | 4 | 2 | 2 | 2 | 5 |
| 209 | rd-s23-mecca-accurate | E | 1 | 0 | 1 | 0 | 2 |
| 210 | rd-q4-66-hypocrites | E | 6 | 1 | 2 | 1 | 4 |
| 211 | rd-razi-homeland | E | 5 | 1 | 4 | 2 | 9 |
| 212 | rd-medina-emigrants | F | 2 | 1 | 2 | 0 | 4 |
| 213 | ref-fn57-bukhari-replaced | F | 3 | 0 | 6 | 3 | 4 |
| 214 | aud-f3-emigration | F | 12 | 1 | 9 | 3 | 10 |
| 215 | cmp-concl-11-119 | F | 9 | 1 | 4 | 0 | 7 |
| 216 | rd-conclusion-mercy-accurate | F | 0 | 1 | 3 | 0 | 2 |
| 217 | ref-ahmad-2-160-mercy | F | 1 | 0 | 4 | 5 | 7 |
| 218 | aud-f13c-black-banners | F | 7 | 2 | 4 | 1 | 6 |
| 219 | rd-dawla-state | F | 3 | 1 | 1 | 2 | 4 |
| 220 | rd-ali-nuaym-accurate | F | 1 | 1 | 2 | 3 | 2 |
| 221 | cmp-ali-hijra | F | 1 | 2 | 1 | 1 | 4 |
| 222 | rd-century-claim | F | 2 | 1 | 7 | 2 | 2 |
| 223 | cmp-ali-numbers | F | 0 | 4 | 1 | 2 | 3 |
| 224 | cmp-ali-envoys | F | 0 | 3 | 1 | 1 | 5 |
| 225 | sig-ranking-overview | F | 0 | 0 | 1 | 0 | 8 |
| 226 | sig-ar-honorific-lay-heads | F | 1 | 0 | 3 | 3 | 4 |
| 227 | sig-amir-mansoura | F | 0 | 0 | 1 | 1 | 6 |
| 228 | sig-en-muslim-scholar | F | 1 | 3 | 4 | 9 | 6 |
| 229 | sig-titles-both | F | 0 | 0 | 3 | 4 | 6 |
| 230 | sig-tamimi-china | F | 0 | 0 | 1 | 4 | 3 |

</details>

## Anomalies noticed in passing (flags only, not judgements)

### 1. Raw HTML printed as text in the Sources lists
106 Sources entries in 37 notes contain `<a href=...>` markup that `render_note` escapes, so the reader sees literal tags (139 escaped `&lt;a href` strings in the built page). Notes: asb-10-99, asb-18-29-cut, asb-2-190-omits, asb-2-193-desist, asb-24-55-later, asb-47-4-captives, asb-60-8, asb-8-24-accurate, asb-88-109-abrogated, asb-arabia-only, aud-f1-defensive-schools, aud-f10-no-scholar, aud-f13c-1400-rule, aud-f3-emigration, aud-f4-intention, aud-f4-slips-accurate, aud-f7-dating, aud-f7-scope-apostasy, aud-f9a-tabari-relocated, aud-f9b-magians, aud-f9c-maliki-only, aud-p15-parents, cmp-s12-freed-all, cmp-s2-taraduf, cmp-s8-fitna, cmp-s8-greater-jihad, cmp-s8d-harsh, ef-origin-intention, ef-origin-slavery, ef-origin-yazidi, es-03-oversimplify, late-origin-2-256, late-origin-interpret-deeds, rd-century-claim, rd-ibn-abbas-levels, sira-badr-two, sira-thirteen-years.

### 2. Links to a Shamela book home, not a page (76 items)
- I0194 note 10 (es-03-oversimplify) sources[1]: Ibn Ḥazm, al-Muḥallā 1/85 (shamela.ws/book/767)
- I0361 note 16 (aud-f1-defensive-schools) sources[7]: Ibn al-Qayyim, Zād al-maʿād 3/64, 5/82-83 (shamela.ws/book/21713)
- I0474 note 19 (aud-f4-intention) sources[3]: al-Ṭabarī, Jāmiʿ al-bayān 17/304 (16:106), 14/333-334 no. 16912 (9:65), 23/390 (63:1) (shamela.ws/book/43)
- I0475 note 19 (aud-f4-intention) sources[4]: al-Qurṭubī, al-Jāmiʿ 8/197 (shamela.ws/book/20855)
- I0476 note 19 (aud-f4-intention) sources[5]: Ibn Taymiyya, Majmūʿ al-fatāwā 35/372-373 (Ibn Qāsim ed.; OpenITI 0728IbnTaymiyya.MajmucFatawa.Shamela0007289; shamela.ws/book/7289)
- I0575 note 22 (aud-f9b-magians) sources[5]: al-Qurṭubī, al-Jāmiʿ 8/111 (shamela.ws/book/20855)
- I0576 note 22 (aud-f9b-magians) sources[6]: Ibn al-Qayyim, Zād al-maʿād 5/84 (shamela.ws/book/21713)
- I0577 note 22 (aud-f9b-magians) sources[7]: Ibn Kathīr, Tafsīr, ed. Shams al-Dīn (Dār al-Kutub al-ʿIlmiyya) 3/36 (shamela.ws/book/23604)
- I0578 note 22 (aud-f9b-magians) sources[8]: al-Ṭabarī, Jāmiʿ al-bayān 18/584-585 (on 22:17) (shamela.ws/book/43)
- I0712 note 27 (aud-f7-scope-apostasy) sources[4]: al-Ṭabarī, Jāmiʿ al-bayān no. 5828, 5/413 (shamela.ws/book/43)
- I0713 note 27 (aud-f7-scope-apostasy) sources[5]: Ibn Kathīr, Tafsīr, ed. Shams al-Dīn (Dār al-Kutub al-ʿIlmiyya) 1/522 (shamela.ws/book/23604)
- I0714 note 27 (aud-f7-scope-apostasy) sources[6]: Ibn al-Jawzī, Nawāsikh al-Qurʾān 1/299 (shamela.ws/book/2176)
- I1480 note 65 (aud-f13c-1400-rule) sources[3]: Ibn Taymiyya, Majmūʿ al-fatāwā 18/302 (shamela.ws/book/7289)
- I1497 note 66 (asb-24-55-later) sources[1]: al-Wāḥidī, Asbāb nuzūl al-Qurʾān 1/328 (shamela.ws/book/11314)
- I1498 note 66 (asb-24-55-later) sources[2]: al-Ṭabarī, Jāmiʿ al-bayān 19/209 (on 24:55) (shamela.ws/book/43)
- I1499 note 66 (asb-24-55-later) sources[3]: Ibn Kathīr, Tafsīr, ed. Shams al-Dīn (Dār al-Kutub al-ʿIlmiyya) 6/70-72 (shamela.ws/book/23604)
- I1523 note 67 (cmp-s2-taraduf) sources[2]: Ibn Taymiyya, Majmūʿ al-fatāwā 35/43-44, 35/48-49 (shamela.ws/book/7289)
- I1850 note 84 (asb-2-190-omits) sources[1]: al-Ṭabarī, Jāmiʿ al-bayān 3/561-563 (on 2:190) (shamela.ws/book/43)
- I1851 note 84 (asb-2-190-omits) sources[2]: al-Naḥḥās, al-Nāsikh wa-l-mansūkh 1/107 (shamela.ws/book/13073)
- I1852 note 84 (asb-2-190-omits) sources[3]: Ibn Kathīr, Tafsīr, ed. Salāma (Dār Ṭayba) 1/523-524 (shamela.ws/book/8473)
- I1917 note 87 (aud-p15-parents) sources[3]: Ibn Qudāma, al-Mughnī 9/208 (shamela.ws/book/8463)
- I1976 note 89 (cmp-s8-greater-jihad) sources[2]: al-Qurṭubī, al-Jāmiʿ 13/1, 13/58 (shamela.ws/book/20855)
- I1977 note 89 (cmp-s8-greater-jihad) sources[3]: Ibn al-Qayyim, Zād al-maʿād 3/6, 3/63 (shamela.ws/book/21713)
- I1978 note 89 (cmp-s8-greater-jihad) sources[4]: Ibn Kathīr, Tafsīr, ed. Salāma (Dār Ṭayba) 6/116 (shamela.ws/book/8473)
- I1979 note 89 (cmp-s8-greater-jihad) sources[5]: Ibn al-Jawzī, Zād al-masīr 3/253 (shamela.ws/book/23619)
- I2012 note 90 (cmp-s8-fitna) sources[4]: al-Ṭabarī, Jāmiʿ al-bayān 3/574 (on 2:193) (shamela.ws/book/43)
- I2013 note 90 (cmp-s8-fitna) sources[5]: Ibn Kathīr, Tafsīr, ed. Salāma (Dār Ṭayba) 4/55 (shamela.ws/book/8473)
- I2014 note 90 (cmp-s8-fitna) sources[6]: Ibn al-Humām, Fatḥ al-qadīr 5/437-438, 5/441 (shamela.ws/book/21744)
- I2015 note 90 (cmp-s8-fitna) sources[7]: al-Shāfiʿī, al-Umm 4/181, 4/200 (shamela.ws/book/1655)
- I2063 note 92 (asb-8-24-accurate) sources[1]: al-Qurṭubī, al-Jāmiʿ 7/389-390 (shamela.ws/book/20855)
- I2064 note 92 (asb-8-24-accurate) sources[2]: al-Ṭabarī, Jāmiʿ al-bayān 13/465 (on 8:24) (shamela.ws/book/43)
- I2065 note 92 (asb-8-24-accurate) sources[3]: Ibn al-Jawzī, Zād al-masīr 2/200 (shamela.ws/book/23619)
- I2144 note 96 (sira-thirteen-years) sources[3]: al-Ṭabarī, Jāmiʿ al-bayān 18/644 (on 22:39) (shamela.ws/book/43)
- I2145 note 96 (sira-thirteen-years) sources[4]: Ibn al-Qayyim, Zād al-maʿād 5/82 (shamela.ws/book/21713)
- I2146 note 96 (sira-thirteen-years) sources[5]: al-Suyūṭī, al-Itqān 1/99 (shamela.ws/book/11728)
- I2254 note 99 (asb-arabia-only) sources[1]: al-Ṭabarī, Jāmiʿ al-bayān 14/574-575 (9:123), 11/531 (6:92), 22/260 (48:28), 23/361 (61:9) (shamela.ws/book/43)
- I2255 note 99 (asb-arabia-only) sources[2]: al-Qurṭubī, al-Jāmiʿ li-aḥkām al-Qurʾān 8/121-122 (on 9:33) (shamela.ws/book/20855)
- I2256 note 99 (asb-arabia-only) sources[3]: al-Shāfiʿī, al-Umm 4/180 (shamela.ws/book/1655)
- I2257 note 99 (asb-arabia-only) sources[4]: al-Māwardī, al-Nukat wa-l-ʿuyūn 2/356 (shamela.ws/book/8346)
- I2291 note 100 (cmp-s8d-harsh) sources[2]: al-Ṭabarī, Jāmiʿ al-bayān 14/359-360 (on 9:73) (shamela.ws/book/43)
- I2292 note 100 (cmp-s8d-harsh) sources[3]: Ibn al-Qayyim, Zād al-maʿād 3/5 (shamela.ws/book/21713)
- I2312 note 101 (asb-2-193-desist) sources[1]: al-Ṭabarī, Jāmiʿ al-bayān 3/572, 3/574 (on 2:193) (shamela.ws/book/43)
- I2493 note 110 (sira-badr-two) sources[4]: Ibn Hishām, al-Sīra al-nabawiyya 2/240-241 (shamela.ws/book/23833)
- I2589 note 114 (asb-47-4-captives) sources[1]: al-Ṭabarī, Jāmiʿ al-bayān 22/154-156 (on 47:4), 14/58-59 (on 8:67) (shamela.ws/book/43)
- I2590 note 114 (asb-47-4-captives) sources[2]: al-Wāḥidī, Asbāb nuzūl al-Qurʾān 1/239 (shamela.ws/book/11314)
- I2919 note 133 (late-origin-interpret-deeds) sources[1]: Ibn Taymiyya, Majmūʿ al-fatāwā 5/306, 20/217 (shamela.ws/book/7289)
- I3036 note 143 (asb-60-8) sources[1]: al-Ṭabarī, Jāmiʿ al-bayān 23/322-323 (on 60:8) (shamela.ws/book/43)
- I3037 note 143 (asb-60-8) sources[2]: al-Qurṭubī, al-Jāmiʿ 18/59 (shamela.ws/book/20855)
- I3088 note 144 (aud-f9a-tabari-relocated) sources[3]: al-Ṭabarī, Jāmiʿ al-bayān 14/158-159 (on 9:13) (shamela.ws/book/43)
- I3089 note 144 (aud-f9a-tabari-relocated) sources[4]: Ibn Kathīr, Tafsīr, ed. Salāma (Dār Ṭayba) 4/132 (shamela.ws/book/8473)
- I3090 note 144 (aud-f9a-tabari-relocated) sources[5]: al-Qurṭubī, al-Jāmiʿ 8/112 (shamela.ws/book/20855)
- I3189 note 150 (ef-origin-yazidi) sources[3]: Ibn Taymiyya, Majmūʿ al-fatāwā 3/377, 3/395 (shamela.ws/book/7289)
- I3241 note 154 (aud-f9c-maliki-only) sources[3]: al-Qurṭubī, al-Jāmiʿ 8/110 (shamela.ws/book/20855)
- I3283 note 155 (aud-f10-no-scholar) sources[5]: Ibn al-Jawzī, Zād al-masīr 4/242, 4/446, 4/448-449 (shamela.ws/book/23619)
- I3284 note 155 (aud-f10-no-scholar) sources[6]: al-Qurṭubī, al-Jāmiʿ 16/228, 17/282 (shamela.ws/book/20855)
- I3313 note 156 (ef-origin-slavery) sources[3]: Ibn ʿĀshūr, al-Taḥrīr wa-l-tanwīr 26/81, 30/358 (shamela.ws/book/9776)
- I3314 note 156 (ef-origin-slavery) sources[4]: Ibn al-Qayyim, Zād al-maʿād 5/59-61 (shamela.ws/book/21713)
- I3405 note 160 (cmp-s12-freed-all) sources[4]: Ibn Kathīr, al-Bidāya wa-l-nihāya (Dār Hajar) 6/96-97, 8/184-185, 8/234 (shamela.ws/book/4445)
- I3429 note 161 (asb-88-109-abrogated) sources[1]: al-Ṭabarī, Jāmiʿ al-bayān 24/390 (on 88:22) (shamela.ws/book/43)
- I3430 note 161 (asb-88-109-abrogated) sources[2]: al-Qurṭubī, al-Jāmiʿ 20/37, 20/229 (shamela.ws/book/20855)
- I3431 note 161 (asb-88-109-abrogated) sources[3]: Ibn al-Jawzī, Nawāsikh al-Qurʾān 2/627 (shamela.ws/book/2176)
- I3432 note 161 (asb-88-109-abrogated) sources[4]: Ibn al-Jawzī, Zād al-masīr 4/434, 4/499 (shamela.ws/book/23619)
- I3443 note 162 (asb-10-99) sources[1]: Ibn al-Jawzī, Nawāsikh al-Qurʾān 2/479 (shamela.ws/book/2176)
- I3444 note 162 (asb-10-99) sources[2]: al-Qurṭubī, al-Jāmiʿ 8/385 (shamela.ws/book/20855)
- I3458 note 163 (asb-18-29-cut) sources[1]: al-Ṭabarī, Jāmiʿ al-bayān 18/10 (on 18:29) (shamela.ws/book/43)
- I3459 note 163 (asb-18-29-cut) sources[2]: Ibn al-Jawzī, Nawāsikh al-Qurʾān 2/505 (shamela.ws/book/2176)
- I3494 note 164 (aud-f7-dating) sources[2]: al-Ṭabarī, Jāmiʿ al-bayān nos. 5812, 5825, 5829-5830, 5833; 5/408-414 (shamela.ws/book/43)
- I3496 note 164 (aud-f7-dating) sources[4]: al-Naḥḥās, al-Nāsikh wa-l-mansūkh 1/259 (shamela.ws/book/13073)
- I3497 note 164 (aud-f7-dating) sources[5]: al-Qurṭubī, al-Jāmiʿ 3/280 (shamela.ws/book/20855)
- I3498 note 164 (aud-f7-dating) sources[6]: Ibn al-Jawzī, Nawāsikh al-Qurʾān 1/299 (shamela.ws/book/2176)
- I3499 note 164 (aud-f7-dating) sources[7]: Ibn Kathīr, Tafsīr, ed. Shams al-Dīn (Dār al-Kutub al-ʿIlmiyya) 8/90 (shamela.ws/book/23604)
- I3551 note 165 (late-origin-2-256) sources[1]: Ibn ʿĀshūr, al-Taḥrīr wa-l-tanwīr 1/135, 3/26-27 (shamela.ws/book/9776)
- I3553 note 165 (late-origin-2-256) sources[3]: Ibn al-Qayyim, Zād al-maʿād 5/83-84 (shamela.ws/book/21713)
- I4009 note 194 (rd-ibn-abbas-levels) sources[5]: al-Ṭabarī, Jāmiʿ al-bayān (Shākir) 10/355–356 (shamela.ws/book/43)
- I4369 note 214 (aud-f3-emigration) sources[6]: Ibn Ḥazm, al-Muḥallā 12/125-126 (OpenITI 0456IbnHazm.MuhallaBiAthar.Shamela0000767; shamela.ws/book/767)
- I4646 app-ranking row 4: 

### 3. Shamela page id lower than the printed vol/page (possible wrong page) (47)
Heuristic: Shamela page ids are cumulative, so a page id below the printed page in vol. >1 is suspicious; editions differ, so these are leads only.
- I0207 note 11 (es-04-difference): printed `al-Furūq 1/135` -> https://shamela.ws/book/2215/74
- I0208 note 11 (es-04-difference): printed `al-Furūq 1/135` -> https://shamela.ws/book/2215/74
- I0326 note 16 (aud-f1-defensive-schools): printed `Mukhtaṣar 1/405` -> https://shamela.ws/book/14605/296
- I0357 note 16 (aud-f1-defensive-schools) sources[3]: printed `Khalīl, al-Mukhtaṣar 1/405 (shamela.ws/book/14605/296)` -> shamela.ws/book/14605/296
- I1351 note 59 (aud-f13a-sword-grading): printed `Anīs al-sārī 7/4978` -> https://shamela.ws/book/14317/4969
- I1369 note 59 (aud-f13a-sword-grading) sources[1]: printed `al-Baṣṣāra, Anīs al-sārī 7/4978 (shamela.ws/book/14317/4969)` -> shamela.ws/book/14317/4969
- I1669 note 74 (aud-method-merciful): printed `al-Taḥbīr 8/4091` -> https://shamela.ws/book/6336/4085
- I1681 note 74 (aud-method-merciful) sources[3]: printed `al-Mardāwī, al-Taḥbīr sharḥ al-Taḥrīr 8/4091, quoting Ibn ʿAbd al-Barr (shamela.` -> shamela.ws/book/6336/4085
- I1733 note 78 (cmp-s5-ghazali-cut): printed `1/420` -> https://shamela.ws/book/5459/173
- I1735 note 78 (cmp-s5-ghazali-cut): printed `1/430` -> https://shamela.ws/book/5459/177
- I1736 note 78 (cmp-s5-ghazali-cut) sources[1]: printed `al-Ghazālī, al-Mustaṣfā, al-aṣl al-rābiʿ (al-istiṣlāḥ), p. 175, single-volume ed` -> shamela.ws/book/5459/173
- I1838 note 84 (asb-2-190-omits): printed `1/107` -> https://shamela.ws/book/13073/62
- I2103 note 94 (ef-f-cause-harb): printed `al-Fiqh al-islāmī 8/6425` -> https://shamela.ws/book/384/6236
- I2113 note 94 (ef-f-cause-harb) sources[7]: printed `al-Zuḥaylī, al-Fiqh al-islāmī wa-adillatuh 8/6425 (shamela.ws/book/384/6236)` -> shamela.ws/book/384/6236
- I2173 note 97 (ef-origin-defensive): printed `al-Fiqh al-islāmī 8/6425` -> https://shamela.ws/book/384/6236
- I2178 note 97 (ef-origin-defensive): printed `al-Fiqh al-islāmī 8/5845` -> https://shamela.ws/book/384/5660
- I2187 note 97 (ef-origin-defensive) sources[5]: printed `al-Zuḥaylī, al-Fiqh al-islāmī wa-adillatuh 8/5845 (shamela.ws/book/384/5660)` -> shamela.ws/book/384/5660
- I2191 note 97 (ef-origin-defensive) sources[9]: printed `al-Zuḥaylī, al-Fiqh al-islāmī wa-adillatuh 8/6425 and n. 1 (shamela.ws/book/384/` -> shamela.ws/book/384/6236
- I2446 note 108 (ef-origin-prisoners): printed `al-Fiqh al-islāmī 8/5915` -> https://shamela.ws/book/384/5730
- I2449 note 108 (ef-origin-prisoners) sources[3]: printed `al-Zuḥaylī, al-Fiqh al-islāmī wa-adillatuh 8/5913, 5915 (shamela.ws/book/384/572` -> shamela.ws/book/384/5728
- I2726 note 122 (cq-C1-ibn-taymiyya-distinction): printed `al-Istighātha 2/494` -> https://shamela.ws/book/18328/241
- I3168 note 149 (sira-umar-old-dhimmi): printed `Dirāsa naqdiyya fī al-marwiyyāt al-wārida fī shakhṣiyyat ʿUmar 2/1057` -> https://shamela.ws/book/12012/1016
- I3169 note 149 (sira-umar-old-dhimmi): printed `Dirāsa naqdiyya fī al-marwiyyāt al-wārida fī shakhṣiyyat ʿUmar 2/1057` -> https://shamela.ws/book/12012/1016
- I3171 note 149 (sira-umar-old-dhimmi) sources[1]: printed `ʿAbd al-Salām Āl ʿĪsā, Dirāsa naqdiyya ... ʿUmar 2/1057 (shamela.ws/book/12012/1` -> shamela.ws/book/12012/1016
- I3297 note 156 (ef-origin-slavery): printed `3/2020` -> https://shamela.ws/book/384/1953
- I3298 note 156 (ef-origin-slavery): printed `8/5916` -> https://shamela.ws/book/384/5731
- I3312 note 156 (ef-origin-slavery) sources[2]: printed `al-Zuḥaylī, al-Fiqh al-islāmī wa-adillatuh 3/2020, 8/5916 (shamela.ws/book/384/1` -> shamela.ws/book/384/1953
- I3360 note 159 (aud-modern-authorities): printed `8/5845 || also in sentence: 8/5913` -> https://shamela.ws/book/384/5660
- I3371 note 159 (aud-modern-authorities) sources[2]: printed `al-Zuḥaylī, al-Fiqh al-islāmī wa-adillatuh 8/5845, 8/5913 (shamela.ws/book/384/5` -> shamela.ws/book/384/5660
- I3428 note 161 (asb-88-109-abrogated): printed `Nawāsikh 2/627` -> https://shamela.ws/book/2176/581
- I3435 note 161 (asb-88-109-abrogated) sources[7]: printed `(<a href="https://shamela.ws/book/2176/581">Nawāsikh al-Qurʾān 2/627</a>)` -> https://shamela.ws/book/2176/581
- I3440 note 162 (asb-10-99): printed `Nawāsikh 2/479` -> https://shamela.ws/book/2176/444
- I3441 note 162 (asb-10-99): printed `Nawāsikh 2/479` -> https://shamela.ws/book/2176/444
- I3445 note 162 (asb-10-99) sources[3]: printed `(<a href="https://shamela.ws/book/2176/444">Nawāsikh al-Qurʾān 2/479</a>)` -> https://shamela.ws/book/2176/444
- I3455 note 163 (asb-18-29-cut): printed `Nawāsikh 2/505` -> https://shamela.ws/book/2176/469
- I3461 note 163 (asb-18-29-cut) sources[4]: printed `(<a href="https://shamela.ws/book/2176/469">Nawāsikh al-Qurʾān 2/505</a>)` -> https://shamela.ws/book/2176/469
- I4071 note 198 (ef-origin-consensus): printed `al-Fiqh al-islāmī 8/6172` -> https://shamela.ws/book/384/5983
- I4074 note 198 (ef-origin-consensus): printed `8/6166 || also in sentence: 8/6167` -> https://shamela.ws/book/384/5977
- I4075 note 198 (ef-origin-consensus): printed `8/6172` -> https://shamela.ws/book/384/5983
- I4081 note 198 (ef-origin-consensus) sources[3]: printed `al-Zuḥaylī, al-Fiqh al-islāmī wa-adillatuh 8/6172 (shamela.ws/book/384/5983)` -> shamela.ws/book/384/5983
- I4083 note 198 (ef-origin-consensus) sources[5]: printed `al-Khallāl, al-Sunna 1/80 (shamela.ws/book/1077/12)` -> shamela.ws/book/1077/12
- I4084 note 198 (ef-origin-consensus) sources[6]: printed `al-Zuḥaylī, al-Fiqh al-islāmī wa-adillatuh 8/6166-6167 (shamela.ws/book/384/5977` -> shamela.ws/book/384/5977
- I4175 note 206 (corr-s23-citizenship): printed `Yusrī, Fiqh al-nawāzil 2/1120` -> https://shamela.ws/book/17800/1109
- I4187 note 206 (corr-s23-citizenship) sources[3]: printed `Yusrī, Fiqh al-nawāzil 2/1119-1120 (shamela.ws/book/17800/1108, /1109)` -> shamela.ws/book/17800/1108
- I5088 app-origins row 1: printed `al-Fiqh al-islāmī 8/6425` -> https://shamela.ws/book/384/6236
- I5102 app-origins row 5: printed `al-Fiqh al-islāmī 8/6172` -> https://shamela.ws/book/384/5983
- I5103 app-origins row 5: printed `(8/6166)` -> https://shamela.ws/book/384/5977

### 4. Link domains
shamela.ws (1917), en.wikipedia.org (77), www.dar-alifta.org (14), archive.org (7), web.archive.org (6), parliamentofreligions.org (5), www.youm7.com (5), iifa-aifi.org (5), www.aljazeera.net (4), www.marefa.org (4), manhom.com (4), berkleycenter.georgetown.edu (4), nabic.org (3), www.deoband.org (3), www.linkedin.com (3), iagd.net (3), www.birmingham.ac.uk (3), www.parlmany.com (3), ci.nii.ac.jp (3), www.lanacion.com.ar (3), (internal #anchor) (2), seekersguidance.org (2), www.kurandersi.com (2), aawsat.com (2), www.voanews.com (2), wasatyea.net (2), hafidisbai.blogspot.com (2), www.wasatyea.net (2), www.mdpi.com (2), unscin.org (2), www.ajnet.me (2), www.masrawy.com (2), areq.net (2), midad.com (2), thenationsmosque.org (2), www.as.uky.edu (2), firstthings.com (2), www.newsweek.com (1), arabi21.com (1), islamqa.info (1), quranpedia.net (1), kalemtayeb.com (1), islamqa.org (1), www.dailysabah.com (1), www.salafi-dawah.com (1), dawn.com (1), voanews.com (1), www.im.nrw (1), www.kas.de (1), www.uab.ae (1), mawdoo3.com (1), 3rabica.org (1), azhar.eg (1), m.akhbarelyom.com (1), ar.wikipedia.org (1), feqhweb.com (1), gate.ahram.org.eg (1), osoul-cairo.com (1), x.com (1), qkt.journals.ekb.eg (1), sites.google.com (1), t4p.co (1), www.noonpost.com (1), wikiwand.com (1), www.albawabhnews.com (1), www.elbalad.news (1), www.transnational-dispute-management.com (1), tdb2.tanta.edu.eg (1), arn.ps (1), www.alarabiya.net (1), standard.gm (1), rebatalex.com (1), aqidati.gomhuriaonline.com (1), www.amjaonline.org (1), www.skynewsarabia.com (1), www.beitalhikma.tn (1), news.un.org (1), www.awraqpress.net (1), www.enterprisecommunity.org (1), www.hespress.com (1), www.meforum.org (1), ojbio.uscmo.org (1), nos.nl (1), www.yemenipress.net (1), www.ibnkathir-edu.org (1), sufirfan.org (1), althawra-news.net (1), www.middleeasteye.net (1), doi.org (1), new-age-islam.blogspot.com (1), muslimmatters.org (1), kuranmetodu.net (1), feminismandreligion.com (1), www.kulalsalafiyeen.com (1), www.memri.org (1), qantara.de (1), blog.studiumdigitale.uni-frankfurt.de (1), meforum.org (1), archive.askdrbrown.org (1), gulfnews.com (1), www.aljazeera.com (1), www.dawn.com (1), www.enabbaladi.net (1)

Non-Shamela links on quotes/citations outside the signatory table (94); these are the ones most likely to rot or to point to a home/search page rather than the passage:

- I0026 note 1 (sig-baghdadi-doctorate) sources[1]: https://www.newsweek.com/who-exactly-abu-bakr-al-baghdadi-leader-isis-368907
- I0027 note 1 (sig-baghdadi-doctorate) sources[2]: https://en.wikipedia.org/wiki/Abu_Bakr_al-Baghdadi
- I0093 note 5 (sig-hilali-inheritance-2018) sources[: https://arabi21.com/story/1140360
- I0107 note 6 (es-01-fatwa-conditions): https://archive.org/details/Pdf0881/page/n825/mode/1up
- I0146 note 8 (r4-sum2-arabic-mastery) sources[2]: https://en.wikipedia.org/wiki/Saad_Abubakar
- I0147 note 8 (r4-sum2-arabic-mastery) sources[3]: https://nabic.org/?p=2338
- I0148 note 8 (r4-sum2-arabic-mastery) sources[4]: https://parliamentofreligions.org/speakers/naeem-baig/
- I0151 note 8 (r4-sum2-arabic-mastery) sources[7]: https://en.wikipedia.org/wiki/Bola_Ajibola
- I0258 note 13 (sig-gomaa-kharijites-2013) sources[1: https://www.aljazeera.net/news/2013/10/10/فتوى-جمعة-تغضب-المصريين
- I0259 note 13 (sig-gomaa-kharijites-2013) sources[2: https://www.aljazeera.net/news/reportsandinterviews/2013/10/13/الريسوني-مفتي-مصر-السابق-شريك-في-القتل
- I0398 note 17 (rec-onrecord-jihad) sources[4]: https://seekersguidance.org/articles/general-artices/mufti-muhammad-taqi-usmani-clarifies-his-stance-on-jihad-2
- I0399 note 17 (rec-onrecord-jihad) sources[5]: https://web.archive.org/web/20221110183518/https://www.alfawzan.af.org.sa/ar/node/2322 (archive)
- I0399 note 17 (rec-onrecord-jihad) sources[5]: https://web.archive.org/web/20250822212818/https://alfawzan.af.org.sa/ar/node/2352 (archive)
- I0566 note 22 (aud-f9b-magians): https://islamqa.info/ar/answers/203158
- I0669 note 25 (rec-onrecord-slavery) sources[7]: https://www.deoband.org/2013/01/theology-rulings/slavery-in-islam/
- I0961 note 37 (rec-onrecord-graves) sources[5]: https://web.archive.org/web/20211201221028/https://www.alfawzan.af.org.sa/ar/node/14129 (archive)
- I1015 note 39 (aud-f5-quietism-accurate) sources[2]: https://en.wikipedia.org/wiki/Muhammad_al-Yaqoubi
- I1418 note 62 (NEW-juwayni-mukhtar): https://archive.org/details/Pdf0881/page/n825/mode/1up
- I1419 note 62 (NEW-juwayni-mukhtar): https://archive.org/details/Pdf0881/page/n825/mode/1up
- I1420 note 62 (NEW-juwayni-mukhtar): https://archive.org/details/Pdf0881/page/n826/mode/1up
- I1422 note 62 (NEW-juwayni-mukhtar): https://archive.org/details/Pdf0881/page/n825/mode/1up
- I1423 note 62 (NEW-juwayni-mukhtar): https://archive.org/details/Pdf0881/page/n826/mode/1up
- I2430 note 107 (aud-f2-prisoners-forbidden) sources: https://quranpedia.net/surah/9/47/book/314
- I2877 note 130 (rec-onrecord-takfir) sources[4]: https://web.archive.org/web/20230723195916/https://alfawzan.af.org.sa/ar/node/10295 (archive)
- I2877 note 130 (rec-onrecord-takfir) sources[4]: https://web.archive.org/web/20220504042252/https://www.alfawzan.af.org.sa/ar/node/2349 (archive)
- I3285 note 155 (aud-f10-no-scholar) sources[7]: https://www.kurandersi.com/mukayeseli-fikih-dersleri/islam-alimlerinin-iside-gonderdikleri-mektubun-elestirisi/
- I3372 note 159 (aud-modern-authorities) sources[3]: https://www.deoband.org/2013/01/theology-rulings/slavery-in-islam/
- I3560 note 165 (late-origin-2-256) sources[10]: https://kalemtayeb.com/safahat/item/10497
- I3900 note 40 (late-onrecord-s21-syria) sources[1]: https://en.wikipedia.org/wiki/Muhammad_al-Yaqoubi
- I3901 note 40 (late-onrecord-s21-syria) sources[2]: https://islamqa.org/maliki/binbayyah/29851/joint-declaration-on-syria-by-107-muslim-scholars-from-throughout-the-arab-world/
- I3902 note 40 (late-onrecord-s21-syria) sources[3]: https://www.dailysabah.com/world/2012/02/09/islamic-scholars-issue-fetwa-for-syria
- I3904 note 40 (late-onrecord-s21-syria) sources[5]: https://www.aljazeera.net/news/2013/6/13/مؤتمر-علماء-المسلمين-يدعو-للجهاد
- I3905 note 40 (late-onrecord-s21-syria) sources[6]: https://aawsat.com/node/3159
- I4053 note 196 (sig-halabi-lajna-21517) sources[1]: https://www.salafi-dawah.com/a-warning-against-the-two-books-entitled-al-tahdhir-min-fitnat-al-takfir-and-sayhat-nadhir-compiled-by-ali-hasan-al-halabi.html
- I4479 note 222 (rd-century-claim): https://www.voanews.com/a/a-13-a-2001-12-12-27-germany/397435.html
- I4481 note 222 (rd-century-claim): https://en.wikipedia.org/wiki/Sharifian_Caliphate
- I4488 note 222 (rd-century-claim) sources[2]: dawn.com/news/10389
- I4490 note 222 (rd-century-claim) sources[4]: voanews.com/a/a-13-a-2001-12-12-27-germany/397435.html
- I4491 note 222 (rd-century-claim) sources[5]: https://www.im.nrw/sites/default/files/documents/2017-11/jb2014_nrw_kalifatsstaat.pdf
- I4491 note 222 (rd-century-claim) sources[5]: https://www.kas.de/en/web/extremismus/islamismus/der-kalifatsstaat
- I4491 note 222 (rd-century-claim) sources[5]: https://www.voanews.com/a/a-13-a-2001-12-12-27-germany/397435.html
- I4534 note 226 (sig-ar-honorific-lay-heads) sources: https://en.wikipedia.org/wiki/Nihad_Awad
- I4535 note 226 (sig-ar-honorific-lay-heads) sources: https://parliamentofreligions.org/speakers/naeem-baig/
- I4536 note 226 (sig-ar-honorific-lay-heads) sources: https://www.linkedin.com/in/azhar-azeez-a60baa38a/
- I4566 note 228 (sig-en-muslim-scholar) sources[1]: https://wasatyea.net/ar/content/الدكتور-محمد-طلابي
- I4568 note 228 (sig-en-muslim-scholar) sources[3]: http://hafidisbai.blogspot.com/2009/04/blog-post.html
- I4569 note 228 (sig-en-muslim-scholar) sources[4]: https://www.wasatyea.net/ar/content/الأستاذ-صلاح-الدين-محمد-الجعفراوي
- I4581 note 229 (sig-titles-both) sources[1]: https://www.mdpi.com/2077-1444/14/1/98
- I4583 note 229 (sig-titles-both) sources[3]: http://unscin.org/wp-content/uploads/2019/11/السيرة-الذاتية-للأستاذ-الدكتور-ماهر-خضير.pdf
- I4592 note 230 (sig-tamimi-china) sources[1]: https://en.wikipedia.org/wiki/Salmann_Tamimi
- I4912 app-arabic table row 1: https://en.wikipedia.org/wiki/Saad_Abubakar
- I4914 app-arabic table row 2: https://nabic.org/?p=2338
- I4916 app-arabic table row 3: https://parliamentofreligions.org/speakers/naeem-baig/
- I4918 app-arabic table row 4: https://berkleycenter.georgetown.edu/people/muhammad-suheyl-umar
- I4920 app-arabic table row 5: https://www.lanacion.com.ar/el-mundo/omar-abboud-la-invitacion-es-un-gesto-que-tiene-escala-universal-nid1693396
- I4922 app-arabic table row 6: https://en.wikipedia.org/wiki/Bola_Ajibola
- I4924 app-arabic table row 7: https://en.wikipedia.org/wiki/Ed_Husain
- I4926 app-arabic table row 8: https://thenationsmosque.org/our-imam/
- I4928 app-arabic table row 9: https://en.wikipedia.org/wiki/Caner_Dagli
- I4930 app-arabic table row 10: https://en.wikipedia.org/wiki/Joseph_E._B._Lumbard
- I4932 app-arabic table row 11: https://en.wikipedia.org/wiki/Osman_Bakar
- I4934 app-arabic table row 12: https://www.as.uky.edu/node/150367
- I4936 app-arabic table row 13: https://en.wikipedia.org/wiki/Mohammad_Hashim_Kamali
- I4938 app-arabic table row 14: https://iagd.net/religiousdirector/
- I4940 app-arabic table row 15: https://www.birmingham.ac.uk/staff/profiles/tr/monawar-hussain
- I4942 app-arabic table row 16: https://en.wikipedia.org/wiki/Mustafa_%C3%87a%C4%9Fr%C4%B1c%C4%B1
- I4944 app-arabic table row 17: https://en.wikipedia.org/wiki/Mustafa_Hadzhi
- I4946 app-arabic table row 18: https://en.wikipedia.org/wiki/Enes_Kari%C4%87
- I4948 app-arabic table row 19: https://www.dar-alifta.org/ar/Articles/Details/5837/مفتي-الجمهورية-ينعى-الدكتور-جعفر-عبد-السلام-الأمين-العام-لرابطة-الجامعات-الإسلامي
- I4950 app-arabic table row 20: https://en.wikipedia.org/wiki/Mustafa_Abu_Sway
- I4952 app-arabic table row 21: https://manhom.com/%D8%B4%D8%AE%D8%B5%D9%8A%D8%A7%D8%AA/%D9%85%D8%AD%D9%85%D8%AF-%D9%85%D9%87%D9%86%D8%A7/
- I4954 app-arabic table row 22: https://en.wikipedia.org/wiki/Jamal_Badawi
- I4956 app-arabic table row 23: https://en.wikipedia.org/wiki/Hatem_Bazian
- I4958 app-arabic table row 24: https://iifa-aifi.org/en/48420.html
- I4960 app-arabic table row 25: https://en.wikipedia.org/wiki/Amr_Khalid
- I4962 app-arabic table row 26: https://en.wikipedia.org/wiki/Sadiq_al-Mahdi
- I4964 app-arabic table row 27: https://en.wikipedia.org/wiki/Moez_Masoud
- I4966 app-arabic table row 28: https://www.parlmany.com/News/7/240357/%D9%85%D9%86-%D9%87%D9%88-%D8%B9%D8%A8%D8%AF-%D8%A7%D9%84%D9%87%D8%A7%D8%AF%D9%89-%D8%A7%D9%84%D9%82%D8%B5%D8%A8%D9%89-%D8%B1%D8%A6%D9%8A%D8%B3-%D8%A7%D8%A6%D8%AA%D9%84%D8%A7%D9%81-%D8%AF%D8%B9%D9%85-%D9%85%D8%B5%D8%B1
- I4968 app-arabic table row 29: https://www.marefa.org/%D9%85%D8%AD%D9%85%D8%AF_%D8%B3%D9%85%D8%A7%D9%83
- I4970 app-arabic table row 30: https://ci.nii.ac.jp/ncid/BB08256756
- I4972 app-arabic table row 31: https://en.wikipedia.org/wiki/Nihad_Awad
- I4974 app-arabic table row 32: https://www.youm7.com/2532609
- I4976 app-arabic table row 33: https://en.wikipedia.org/wiki/Salmann_Tamimi
- I5004 app-critics critics row 1: https://www.kurandersi.com/mukayeseli-fikih-dersleri/islam-alimlerinin-iside-gonderdikleri-mektubun-elestirisi/
- I5005 app-critics critics row 2: https://www.middleeasteye.net/opinion/statement-condemning-unlikely-reap-results
- I5006 app-critics critics row 3: https://doi.org/10.1186/S41018-016-0012-X
- I5007 app-critics critics row 4: https://www.aljazeera.net/opinions/2015/1/3/إباحة-الرق-بين-البغدادي-ومناظريه
- I5008 app-critics critics row 5: https://new-age-islam.blogspot.com/2015/09/what-is-wrong-with-120-moderate-ulemas.html
- I5009 app-critics critics row 6: https://muslimmatters.org/2014/10/01/muslim-scholars-letter-to-al-baghdadi-of-isis-or-isil-a-missed-opportunity/
- I5012 app-critics critics row 9: https://www.kulalsalafiyeen.com/vb/showthread.php?t=63406
- I5013 app-critics critics row 10: https://www.memri.org/reports/delegitimizing-isis-islamic-grounds-criticism-abu-bakr-al-baghdadi-muslim-scholars
- I5020 app-critics critics row 17: https://gulfnews.com/opinion/op-eds/muslim-scholars-chastise-al-baghdadi-1.1424915
- I5021 app-critics silent row 1: https://aawsat.com/node/241576
- I5038 app-critics silent row 18: https://www.enabbaladi.net/18000/

### 5. Arabic source quotes with no link in their sentence or the previous one (92)
Many are short follow-on quotes from the same page as an earlier link in the note; others give a hadith number or a named work with no link.

- I0084 note 5 (sig-hilali-inheritance-2018) | al-Azhar (prev. sentence) | صحيح فقهيا.. ولا يعارض كلام الله | printed: (none)
- I0089 note 5 (sig-hilali-inheritance-2018) | Al-Azhar | خيالات جامحة وأطروحات تصادم القواعد والمحكمات، ولا تستند إلى علم صحيح | printed: (none)
- I0090 note 5 (sig-hilali-inheritance-2018) | Al-Azhar | الدكتور الهلالي لا يمثل جامعة الأزهر من قريب أو بعيد، بل يمثل شخصه | printed: (none)
- I0160 note 9 (es-02-arabic-mastery) | Al-Juwaynī | ثم لا يشترط أن يكون غواصا في بحور اللغة متعمقا فيها | printed: (none)
- I0251 note 13 (sig-gomaa-kharijites-2013) | Gomaa (prev. sentence) | كتاب الله وتعاليم الإسلام لا تتجاوز حناجرهم | printed: (none)
- I0255 note 13 (sig-gomaa-kharijites-2013) | Gomaa | تحريض صريح على القتل والتنكيل بالمعارضين | printed: (none)
- I0339 note 16 (aud-f1-defensive-schools) | al-Qudūrī | الجهاد واجبٌ عندنا، وقال الثوري: لا يجب إلا إن ابتدأنا الكفار بالقتال | printed: (none)
- I0345 note 16 (aud-f1-defensive-schools) | Mālik | إلا ما روي عن مالك أنه قال: لا يجوز ابتداء الحبشة بالحرب ولا الترك | printed: (none)
- I0388 note 17 (rec-onrecord-jihad) | the Permanent Committee | جهاد الطلب وهو غزو المسلمين للكفار في بلادهم بعد دعوتهم إلى الله ـ إذا | printed: (none)
- I0553 note 22 (aud-f9b-magians) | ʿAlī | كَانَ الْمَجُوسُ أَهْلَ كِتَابٍ يَقْرَءُونَهُ | printed: (none)
- I0554 note 22 (aud-f9b-magians) | ʿUmar | إِنَّ الْمَجُوسَ لَيْسُوا أَهْلَ كِتَابٍ | printed: (none)
- I0555 note 22 (aud-f9b-magians) | ʿAlī | فقال علي: بل هم أهل كتاب | printed: (none)
- I0567 note 22 (aud-f9b-magians) |  | لأنهم ليسوا أهل كتاب | printed: (none)
- I0568 note 22 (aud-f9b-magians) |  | بل هم إما كفار وإما مرتدون | printed: (none)
- I0697 note 27 (aud-f7-scope-apostasy) | Mohammed | أكره على الإسلام قوما فأبى أن يقبل منهم إلا الإسلام، وحكم بقتلهم إن ام | printed: (none)
- I0952 note 37 (rec-onrecord-graves) | the letter | والرسول ﷺ دفن في بيت عائشة لئلا تقع الفتنة به | printed: (none)
- I0953 note 37 (rec-onrecord-graves) | Mohammed | نهى… عن البناء على القبور، وأمر بهدم البناء الذي عليها | printed: (none)
- I1187 note 48 (rec-onrecord-hijra) | al-ʿAzīz Ibn Bāz | فكل بلد لا يستطيع إظهار دينه فيه، أو يجبر على المعاصي فيه يجب أن يهاجر | printed: (none)
- I1299 note 55 (ref-anbiya-22-107) |  | وَمَآ أَرْسَلْنَٰكَ إِلَّا رَحْمَةًۭ لِّلْعَٰلَمِينَ | printed: (unlinked refs in same sentence) Q 21:107
- I1379 note 7 (rd-mustasfa) |  | وَلْنُخَفِّفْ عَنْهُ أَمْرَيْنِ: أَحَدَهُمَا: أَنَّهُ لَا يُشْتَرَطُ م | printed: (none)
- I1541 note 68 (cmp-s2-istikhlaf-lexicon) | al-Tabari | ليورثنهم الله أرض المشركين من العرب والعجم، فيجعلهم ملوكها وساستها | printed: (unlinked refs in same sentence) Q 24:55
- I1600 note 70 (ref-nahl-16-43-dropped) |  | فَسْـَٔلُوٓا۟ أَهْلَ ٱلذِّكْرِ إِن كُنتُمْ لَا تَعْلَمُونَ | printed: (unlinked refs in same sentence) Q 16:43; 21:7
- I1648 note 73 (rd-risala-praiseworthy) | Al-Shāfiʿī (prev. sentence) | قل ما اختلفوا فيه إلا وجدنا فيه عندنا دلالة من كتاب الله أو سنة رسوله، | printed: (unlinked refs in same sentence) pp. 561–562; pp. 596–597
- I1649 note 73 (rd-risala-praiseworthy) | Al-Shāfiʿī (prev. sentence) | نصير منها إلى ما وافق الكتاب، أو السنة، أو الإجماع، أو كان أصح في القي | printed: (unlinked refs in same sentence) pp. 561–562; pp. 596–597
- I1725 note 78 (cmp-s5-ghazali-cut) | Muslim (prev. sentence) | ومثاله إن الكفار إذا تترسوا بجماعة من أسارى المسلمين فلو كففنا عنهم لص | printed: (none)
- I1834 note 84 (asb-2-190-omits) | al-Ṭabarī | أمر فيها المسلمون بقتال من قاتلهم من المشركين، والكف عمن كف عنهم، ثم ن | printed: (none)
- I1890 note 86 (rd-jihad-against-muslims) | Ibn Taymiyya | قِتَالُ التَّتَارِ الَّذِينَ قَدِمُوا إلَى بِلَادِ الشَّامِ وَاجِبٌ بِ | printed: (none)
- I1930 note 88 (aud-f13b-greater-jihad) | Mohammed | والمجاهد من جاهد نفسه في ذات الله | printed: (none)
- I1931 note 88 (aud-f13b-greater-jihad) | Mohammed | أفضل ما تطوع به الإنسان | printed: (none)
- I1932 note 88 (aud-f13b-greater-jihad) |  | قدمتم خير مقدم من الجهاد الأصغر إلى الجهاد الأكبر | printed: (none)
- I1940 note 88 (aud-f13b-greater-jihad) | Mohammed | قال الحافظ ابن حجر في تسديد القوس: هو مشهور على الألسنة وهو من كلام إب | printed: (none)
- I2027 note 91 (ref-muwatta-abu-darda) | al-Dardāʾ | عن زياد بن أبي زياد أنه قال قال أبو الدرداء ألا أخبركم بخير أعمالكم .. | printed: (none)
- I2211 note 98 (aud-f1-ibn-taymiyya) |  | وقوله: {ويكون الدين لله}، وهذا يحصل إذا ظهرت كلمة الإسلام، وكان حكم ال | printed: (none)
- I2268 note 100 (cmp-s8d-harsh) | Al-Tabari | هؤلاء الكفار الذين تقاتلونهم | printed: (none)
- I2272 note 100 (cmp-s8d-harsh) | Al-Tabari | فإن الفرض على أهل كل ناحية، قتال من وليهم من الأعداء دون الأبعد منهم | printed: (none)
- I2329 note 102 (cmp-s8d-taghullu) | The letter | قاتلوا من كفر بالله | printed: (none)
- I2380 note 105 (cmp-s8d-deacons) | the letter (prev. sentence) | قد اتخذ الشيطان على رؤوسهم مقاعد يعني الشمامسة فاضربوا تلك الأعناق | printed: (none)
- I2456 note 109 (rec-onrecord-captives) | Mohammed | بل جرى العمل في الأسرى بعده على ما كان عليه في زمنه بإجماع الأئمة | printed: (none)
- I2457 note 109 (rec-onrecord-captives) | Mohammed (prev. sentence) | فإن وجدت اليوم حروب شرعية بين المسلمين والكفار | printed: (none)
- I2458 note 109 (rec-onrecord-captives) | Muslim | فلإمام المسلمين الحكم فيمن أسر منهم بالمن، أو الفداء، أو القتل، أو الا | printed: (none)
- I2556 note 113 (rd-qatada-captives) |  | وَقِيلَ: نَسَخَ إِطْعَامَ الْمِسْكِينِ آيَةُ الصَّدَقَاتِ، وَإِطْعَامَ | printed: (none)
- I2557 note 113 (rd-qatada-captives) | Al-Māwardī | وَيُحْتَمَلُ أَنْ يُرِيدَ بِالْأَسِيرِ النَّاقِصَ الْعَقْلِ، لِأَنَّهُ | printed: (none)
- I2558 note 113 (rd-qatada-captives) | al-Qurṭubī | وَكَأَنَّ هَذَا الْقَوْلَ عَامٌّ يَجْمَعُ جَمِيعَ الْأَقْوَالِ، وَيَكُ | printed: (none)
- I2611 note 115 (aud-f2-amnesty) |  | فِيمَا حَكَى الشَّافِعِيُّ عَنْ أَبِي يُوسُفَ | printed: (none)
- I2612 note 115 (aud-f2-amnesty) | al-Bayhaqī | وَإِنَّمَا أَطْلَقَهُمْ بِالْأَمَانِ الْأَوَّلِ الَّذِي عَقَدَهُ عَلَى | printed: (none)
- I2631 note 116 (sira-mecca-amnesty) | Ibn Khaṭal | وَكَانَتَا تُغَنِّيَانِ بِهِجَاءِ رَسُولِ اللَّهِ | printed: (none)
- I2632 note 116 (sira-mecca-amnesty) | al-Ḥuwayrith | وَكَانَ مِمَّنْ يُؤْذِيهِ بِمَكَّةَ | printed: (none)
- I2668 note 119 (cmp-s8d-dharari) | Mohammed | الذراري من المشركين يصابون هم والنساء | printed: (none)
- I2746 note 124 (cmp-s9a-tabayyanu) | the letter | إذا سرتم مسيرا لله في جهاد أعدائكم | printed: (none)
- I2747 note 124 (cmp-s9a-tabayyanu) | the letter | من علمتموه يقينا حربا لكم | printed: (none)
- I2757 note 125 (aud-p18-qiblah) | Ibn ʿUmar | كفوا عن أهل لا إله إلا الله، لا تكفروهم بذنب | printed: (none)
- I2758 note 125 (aud-p18-qiblah) | Al-Haythamī | وفيه الضحاك بن حمرة، عن علي بن زيد، وقد اختلف في الاحتجاج بهما | printed: (none)
- I2759 note 125 (aud-p18-qiblah) | ʿĀʾisha | لا تكفروا أحدا من أهل القبلة بذنب وإن عملوا بالكبائر | printed: (none)
- I2760 note 125 (aud-p18-qiblah) | Al-Haythamī | وفيه علي بن أبي سارة، وهو ضعيف متروك الحديث | printed: (none)
- I2775 note 125 (aud-p18-qiblah) | Abū Sufyān | هل كنتم تدعون أحدا منهم كافرا قال لا | printed: (none)
- I2825 note 129 (ef-origin-intention) | al-Bazzāziyya | إلا إذا صرح بإرادة موجب الكفر | printed: (none)
- I2914 note 133 (late-origin-interpret-deeds) | Ibn Nujaym | والذي تحرر أنه لا يفتى بتكفير مسلم أمكن حمل كلامه على محمل حسن أو كان  | printed: (none)
- I2915 note 133 (late-origin-interpret-deeds) | al-Fatāwā | الكفر شيء عظيم فلا أجعل المؤمن كافرا متى وجدت رواية أنه لا يكفر | printed: (none)
- I2916 note 133 (late-origin-interpret-deeds) | al-Tatārkhāniyya (prev. senten | ولقد ألزمت نفسي أن لا أفتي بشيء منها | printed: (none)
- I2944 note 136 (aud-f4-non-takfir) | Al-Qāḍī | ولهذا نكفر من لم يكفر من دان بغير ملة المسلمين من الملل.. أو وقف فيهم، | printed: (none)
- I3020 note 142 (sira-pact-of-umar) |  | ولكتاب الشروط طرق أخرى وشواهد تعضده | printed: (none)
- I3022 note 142 (sira-pact-of-umar) | Ibn al-Qayyim | وشهرة هذه الشروط تغني عن إسنادها، فإنَّ الأئمة تلقَّوها بالقبول | printed: (none)
- I3108 note 145 (ef-origin-two-jizyas) | Al-Shāfiʿī (prev. sentence) | مَالٌ يُؤْخَذُ مِنْهُمْ عَلَى وَجْهِ الصَّغَارِ كُل عَامٍ بَدَلاً عَنْ | printed: (none)
- I3197 note 151 (rd-q22-17-magians) | Al-Ṭabarī | الذي عظموا النيران وخدموها | printed: (none)
- I3198 note 151 (rd-q22-17-magians) | Al-Ṭabarī | إدخاله النار الأحزاب كلهم والجنة المؤمنين | printed: (none)
- I3209 note 152 (late-origin-hindus) |  | ففتحها محمد عنوة وقتل بها ثمانية آلاف وقيل ستة وعشرين ألفا | printed: (none)
- I3210 note 152 (late-origin-hindus) |  | فقتل محمد المقاتلة وسبى الذرية وسبى سدنة البد وهم ستة آلاف | printed: (none)
- I3258 note 155 (aud-f10-no-scholar) |  | الشرع متشوف إلى الحرية | printed: (none)
- I3644 note 171 (rd-knowledge-grading) | al-Albānī | دون قوله وواضع العلم الخ فإنه ضعيف جدا | printed: (none)
- I3726 note 177 (aud-p17-umar-famine) |  | لا تقطع في عذق، ولا في عام السنة | printed: (none)
- I3829 note 186 (rd-q2-125-station) | the letter (prev. sentence) | إنما أمروا أن يصلوا عنده، ولم يؤمروا بمسحه. ولقد تكلفت هذه الأمة شيئا  | printed: (none)
- I3856 note 188 (rd-graves-exemption) | Ibn ʿĀbidīn (prev. sentence) | وأما البناء عليه فلم أر من اختار جوازه | printed: (none)
- I3889 note 40 (late-onrecord-s21-syria) | Muslim | النفرة والجهاد بالنفس والمال والسلاح لنصرة الشعب السوري | printed: (none)
- I3949 note 192 (cmp-s21-bawah) | Ibn Hajar | إلا أن يكفر فيجب الخروج عليه | printed: (none)
- I3980 note 194 (rd-ibn-abbas-levels) | al-Suddī | فتركه عمدًا وجار وهو يعلم، فهو من الكافرين | printed: (none)
- I4068 note 198 (ef-origin-consensus) | Al-Māwardī | بِجُمْهُورِ أَهْلِ الْعَقْدِ وَالْحَلِّ مِنْ كُلِّ بَلَدٍ؛ لِيَكُونَ ا | printed: (none)
- I4258 note 210 (rd-q4-66-hypocrites) |  | مَا ادَّعَاهُ مِنْ صِحَّةِ مَعْنَاهُ عَجِيبٌ إِذْ لَا مُلَازَمَةَ بَيْ | printed: (none)
- I4262 note 210 (rd-q4-66-hypocrites) | the letter | وقد أخرجنا من ديارنا | printed: (unlinked refs in same sentence) 2:246
- I4343 note 214 (aud-f3-emigration) | Abū Dāwūd | لا تنقطع الهجرة حتى تنقطع التوبة | printed: (none)
- I4352 note 214 (aud-f3-emigration) | the letter (prev. sentence) | أنا بريء من كل مسلم يقيم بين أظهر المشركين | printed: (none)
- I4353 note 214 (aud-f3-emigration) | Muslim | فصح بهذا أن من لحق بدار الكفر والحرب مختارا محاربا لمن يليه من المسلمي | printed: (none)
- I4378 note 215 (cmp-concl-11-119) | Al-Tabari (prev. sentence) | للرحمة خلقهم ولم يخلقهم للعذاب | printed: (none)
- I4379 note 215 (cmp-concl-11-119) |  | خلقهم فريقين: فريقا يرحم فلا يختلف، وفريقا لا يرحم يختلف | printed: (none)
- I4380 note 215 (cmp-concl-11-119) | Al-Tabari | وأولى القولين في ذلك بالصواب، قول من قال: وللاختلاف بالشقاء والسعادة خ | printed: (none)
- I4387 note 215 (cmp-concl-11-119) | Ibn ʿAbbās | وَأَهْلَ الْعَذَابِ لِأَنْ يَخْتَلِفُوا، وَخَلَقَ الْجَنَّةَ وَخَلَقَ  | printed: (none)
- I4390 note 215 (cmp-concl-11-119) | al-Ṭabarī | عن مجاهد: (ولذلك خلقهم) ، قال: للرحمة | printed: (none)
- I4429 note 218 (aud-f13c-black-banners) | Mohammed (prev. sentence) | في خروج بني العباس | printed: (none)
- I4800 app-ranking method_audit 8 (Sa'd al-Din al-Hi |  | ولا يعارض كلام الله | printed: (none)
- I5195 app-ibnashur prose | Riḍā | أشهر علماء المالكية والحنفية العارفين بحال العصر، القادرين على خدمة ال | printed: (none)
- I5198 app-ibnashur prose | Riḍā | شيخي الإسلام شيخ الجامع الأعظم، وهو المفتي المالكي ومفتي الحنفية | printed: (none)
- I5207 app-ibnashur prose | Al-Jazeera | يجب الصوم على الأصحّاء أصحاب الأشغال اليدوية الشاقة المضطرين للشغل | printed: (none)
- I5210 app-ibnashur prose | al-Khālidī | عقلي يقدم الرأي في تفسيره | printed: (none)

### 6. Arabic source quotes with no translation next to them (31)
- I0493 note 20 (es-09-takfir) | إلا إذا صرح بإرادة موجب الكفر
- I1168 note 47 (ef-origin-hijra) | وَلَيْسَ الْأَمْرُ فِي انْقِطَاعِ الْهِجْرَةِ مِنَ الْفِرَارِ مِنَ الْكُفَّارِ ع
- I1441 note 63 (aud-mufti-standard) | هذا الذي ذكره الإمام ممنوع من حيث الجملة والتفصيل
- I1600 note 70 (ref-nahl-16-43-dropped) | فَسْـَٔلُوٓا۟ أَهْلَ ٱلذِّكْرِ إِن كُنتُمْ لَا تَعْلَمُونَ
- I1669 note 74 (aud-method-merciful) | لا يجوز للعامي تتبع الرخص إجماعا
- I1887 note 86 (rd-jihad-against-muslims) | عبارة عن قتال الكفار خاصة
- I1890 note 86 (rd-jihad-against-muslims) | قِتَالُ التَّتَارِ الَّذِينَ قَدِمُوا إلَى بِلَادِ الشَّامِ وَاجِبٌ بِالْكِتَابِ
- I1891 note 86 (rd-jihad-against-muslims) | دَخَلُوا فِي الْإِسْلَامِ وَالْتَزَمُوا الصَّلَاةَ وَالصِّيَامَ
- I1941 note 88 (aud-f13b-greater-jihad) | والمشهور على الألسنة: رجعنا من الجهاد الأصغر إلى الجهاد الأكبر, دون باقيه ففيه ا
- I2040 note 91 (ref-muwatta-abu-darda) | أخرجه الموطأ والترمذي، إلا أن الموطأ وقفه على أبي الدرداء
- I2042 note 91 (ref-muwatta-abu-darda) | هَذَا حَدِيثٌ صَحِيحُ الْإِسْنَادِ
- I2158 note 97 (ef-origin-defensive) | الجهاد واجب على المسلمين
- I2250 note 99 (asb-arabia-only) | الأديان التي حول النبي
- I2340 note 103 (rd-mecca-retreating) | عَنْ حُصَيْنٍ قَالَ: قَالَ رَسُولُ اللَّهِ ... يَوْمَ فَتْحِ مَكَّةَ
- I2380 note 105 (cmp-s8d-deacons) | قد اتخذ الشيطان على رؤوسهم مقاعد يعني الشمامسة فاضربوا تلك الأعناق
- I2384 note 105 (cmp-s8d-deacons) | الذين فحصوا عن رؤوسهم الشمامسة
- I2602 note 115 (aud-f2-amnesty) | إن ابن خطل متعلق بأستار الكعبة، فقال: اقتلوه
- I2632 note 116 (sira-mecca-amnesty) | وَكَانَ مِمَّنْ يُؤْذِيهِ بِمَكَّةَ
- I2836 note 129 (ef-origin-intention) | إلا بجحود ما أدخله فيه
- I3020 note 142 (sira-pact-of-umar) | ولكتاب الشروط طرق أخرى وشواهد تعضده
- I3073 note 144 (aud-f9a-tabari-relocated) | أن الجزية تؤخذ من الرجال المقاتلين
- I3103 note 145 (ef-origin-two-jizyas) | سَوَاءٌ أَكَانَ مُوجِبُهَا الْقَهْرَ ... أَوْ عَقْدَ الذِّمَّةِ الَّذِي يَنْشَأُ
- I3168 note 149 (sira-umar-old-dhimmi) | ما أنصفناه أن أكلنا شبيبته ثم نخذله عند الهرم
- I3469 note 164 (aud-f7-dating) | ولا معنى لقول من زعم أن الآية منسوخة الحكم
- I3644 note 171 (rd-knowledge-grading) | دون قوله وواضع العلم الخ فإنه ضعيف جدا
- I3763 note 180 (cmp-s17-knives) | لَهُ ذَلِكَ. وَهُوَ قَوْلُ مَالِكٍ، وَالشَّافِعِيِّ ... لَا يَسْتَوْفِي إلَّا بِ
- I4071 note 198 (ef-origin-consensus) | الإمام الذي يجمع عليه المسلمون، كلهم يقول: هذا إمام
- I4294 note 212 (rd-medina-emigrants) | بَاب: إِقَامَةِ الْمُهَاجِرِ بِمَكَّةَ بَعْدَ قَضَاءِ نُسُكِهِ
- I4387 note 215 (cmp-concl-11-119) | وَأَهْلَ الْعَذَابِ لِأَنْ يَخْتَلِفُوا، وَخَلَقَ الْجَنَّةَ وَخَلَقَ لَهَا أَهْ
- I4427 note 218 (aud-f13c-black-banners) | حدثنا الوليد، ورشدين، عن ابن لهيعة، عن أبي قبيل، عن أبي رومان، عن علي
- I4436 note 218 (aud-f13c-black-banners) | روى عنه البخاري مقرونا

### 7. Items citing a Ṣaḥīḥ collection (290) — each needs the collector's own comment checked/added
- I0214 note 11 (es-04-difference) | Muslim | Sharḥ Muslim 2/23
- I0221 note 11 (es-04-difference) | Bukhārī | al-Bukhārī no. 946
- I0224 note 11 (es-04-difference) sources[2] | Muslim, Ṣaḥīḥ | al-Nawawī, Sharḥ Ṣaḥīḥ Muslim 2/23
- I0242 note 12 (es-05-reality) | Bukhārī | al-Bukhārī no. 1586
- I0265 note 14 (es-06-innocent) | Muslim | Sharḥ Muslim 12/48
- I0268 note 14 (es-06-innocent) | Bukhārī, Muslim | Al-Bukhārī no. 6878
- I0269 note 14 (es-06-innocent) | Bukhārī, Muslim | 
- I0273 note 14 (es-06-innocent) | Muslim | al-Mawsūʿa al-fiqhiyya 30/138 || also in sentence: 30/139
- I0274 note 14 (es-06-innocent) | Muslim | al-Mawsūʿa al-fiqhiyya 30/138 || also in sentence: 30/139
- I0276 note 14 (es-06-innocent) | Muslim | 21/47 || also in sentence: 7/109
- I0277 note 14 (es-06-innocent) | Muslim | 21/47 || also in sentence: 7/109
- I0282 note 14 (es-06-innocent) | Abū Dāwūd, Bukhārī | al-Bukhārī no. 3015 || also in sentence: Abū Dāwūd no. 2669
- I0283 note 14 (es-06-innocent) | Abū Dāwūd, Bukhārī | al-Bukhārī no. 3015 || also in sentence: Abū Dāwūd no. 2669
- I0285 note 14 (es-06-innocent) | Abū Dāwūd, Bukhārī | al-Bukhārī no. 3012 || also in sentence: Abū Dāwūd no. 4361
- I0287 note 14 (es-06-innocent) sources[1] | Muslim, Ṣaḥīḥ | al-Nawawī, Sharḥ Ṣaḥīḥ Muslim 12/48 (OpenITI Shamela0001711)
- I0288 note 14 (es-06-innocent) sources[2] | Bukhārī | al-Bukhārī no. 6878
- I0314 note 15 (es-07-envoys-journalists) | Bukhārī | al-Bukhārī no. 4037
- I0327 note 16 (aud-f1-defensive-schools) | Muslim | al-Mughnī 9/198
- I0328 note 16 (aud-f1-defensive-schools) | Muslim | 9/212
- I0329 note 16 (aud-f1-defensive-schools) | Muslim | 
- I0330 note 16 (aud-f1-defensive-schools) | Muslim | 
- I0409 note 18 (es-08-defensive-jihad) | Muslim | Muslim no. 1731
- I0410 note 18 (es-08-defensive-jihad) | Muslim | Muslim no. 1731
- I0411 note 18 (es-08-defensive-jihad) | Muslim | 
- I0426 note 18 (es-08-defensive-jihad) | Bukhārī | al-Bukhārī no. 2541
- I0427 note 18 (es-08-defensive-jihad) | Bukhārī | al-Bukhārī no. 610 || also in sentence: al-Bukhārī no. 4200
- I0428 note 18 (es-08-defensive-jihad) | Bukhārī | al-Bukhārī no. 610 || also in sentence: al-Bukhārī no. 4200
- I0430 note 18 (es-08-defensive-jihad) | Muslim | Sharḥ Muslim 12/36
- I0432 note 18 (es-08-defensive-jihad) sources[2] | Muslim | Muslim no. 1731 (shamela.ws/book/1727/4462)
- I0442 note 19 (aud-f4-intention) | Muslim | al-Mawsūʿa al-fiqhiyya 22/180 || also in sentence: al-Mawsūʿa al-fiqhi
- I0443 note 19 (aud-f4-intention) | Muslim | al-Mawsūʿa al-fiqhiyya 22/180 || also in sentence: al-Mawsūʿa al-fiqhi
- I0500 note 20 (es-09-takfir) | Muslim | Muslim no. 96
- I0501 note 20 (es-09-takfir) | Muslim | 
- I0502 note 20 (es-09-takfir) | Bukhārī | al-Bukhārī no. 4339
- I0503 note 20 (es-09-takfir) | Bukhārī | 
- I0504 note 20 (es-09-takfir) | Bukhārī | 
- I0520 note 21 (es-10-christians) | Muslim | Hidāya 2/404
- I0521 note 21 (es-10-christians) | Muslim | Hidāya 2/404
- I0532 note 21 (es-10-christians) | Abū Dāwūd, Muslim | Abū Dāwūd no. 3037 || also in sentence: Muslim no. 1767
- I0533 note 21 (es-10-christians) | Abū Dāwūd, Muslim | Abū Dāwūd no. 3037 || also in sentence: Muslim no. 1767
- I0534 note 21 (es-10-christians) | Abū Dāwūd, Muslim | 
- I0535 note 21 (es-10-christians) | Muslim | Muslim no. 1731
- I0605 note 23 (es-11-yazidis) | Bukhārī | al-Bukhārī no. 3157
- I0676 note 26 (es-12-slavery) | Muslim | 
- I0677 note 26 (es-12-slavery) | Muslim | Q 17:34
- I0687 note 26 (es-12-slavery) | Bukhārī | al-Bukhārī no. 4234
- I0688 note 26 (es-12-slavery) | Bukhārī | al-Bukhārī no. 4138
- I0689 note 26 (es-12-slavery) | Bukhārī | al-Bukhārī no. 4138
- I0698 note 27 (aud-f7-scope-apostasy) | Muslim | al-Mughnī 9/212
- I0699 note 27 (aud-f7-scope-apostasy) | Muslim | 
- I0700 note 27 (aud-f7-scope-apostasy) | Bukhārī | Al-Bukhārī no. 3017
- I0710 note 27 (aud-f7-scope-apostasy) sources[2] | Bukhārī | al-Bukhārī no. 3017 (al-Bughā 2854) (shamela.ws/book/735/4843)
- I0723 note 28 (es-13-compulsion) | Bukhārī | al-Bukhārī no. 3017
- I0727 note 28 (es-13-compulsion) | Muslim | al-Mabsūṭ 24/84
- I0728 note 28 (es-13-compulsion) | Muslim | al-Mabsūṭ 24/84
- I0729 note 28 (es-13-compulsion) | Muslim | al-Mabsūṭ 24/84
- I0737 note 28 (es-13-compulsion) | Muslim | Muslim no. 22
- I0738 note 28 (es-13-compulsion) | Bukhārī, Muslim | al-Bukhārī no. 6923
- I0741 note 28 (es-13-compulsion) | al-Ḥākim | al-Sīra 2/403
- I0746 note 28 (es-13-compulsion) sources[3] | Bukhārī | al-Bukhārī no. 3017
- I0765 note 29 (es-14-women) | Muslim | Muslim no. 1218
- I0766 note 29 (es-14-women) | Muslim | Muslim no. 1456
- I0790 note 30 (es-15-children) | Bukhārī, Muslim | al-Bukhārī no. 2664 || also in sentence: Muslim no. 1812
- I0791 note 30 (es-15-children) | Bukhārī, Muslim | al-Bukhārī no. 2664 || also in sentence: Muslim no. 1812
- I0810 note 31 (es-16-hudud) | Bukhārī | Nayl al-awṭār 13/269-270
- I0811 note 31 (es-16-hudud) | Bukhārī | 
- I0820 note 31 (es-16-hudud) | Abū Dāwūd, Muslim | Muslim no. 1695 || also in sentence: Abū Dāwūd no. 4419
- I0821 note 31 (es-16-hudud) | Muslim | Muslim no. 1695
- I0843 note 32 (es-17-torture) | Bukhārī, Ibn Ḥibbān, Muslim | 
- I0848 note 32 (es-17-torture) | Bukhārī | al-Bukhārī no. 6804
- I0849 note 32 (es-17-torture) | Bukhārī | al-Bukhārī no. 6804
- I0850 note 32 (es-17-torture) | Muslim | Muslim no. 1779 || also in sentence: Sharḥ Muslim 12/126
- I0853 note 32 (es-17-torture) | Muslim | Muslim no. 2613
- I0857 note 32 (es-17-torture) sources[4] | Bukhārī, Muslim | al-Bukhārī no. 3016; Muslim no. 1955
- I0864 note 33 (es-18-mutilation) | Muslim | Sharḥ Muslim 12/37
- I0868 note 33 (es-18-mutilation) | Bukhārī, Muslim | al-Mughnī 8/304
- I0877 note 33 (es-18-mutilation) | Bukhārī | al-Bukhārī no. 6804
- I0881 note 33 (es-18-mutilation) sources[1] | Muslim, Ṣaḥīḥ | al-Nawawī, Sharḥ Ṣaḥīḥ Muslim 12/37 (shamela.ws/book/1711/2605)
- I0890 note 34 (rec-holds-evil) | Muslim, Ṣaḥīḥ | Sharḥ Ṣaḥīḥ Muslim 1/154
- I0891 note 34 (rec-holds-evil) | Muslim, Ṣaḥīḥ | Sharḥ Ṣaḥīḥ Muslim 1/154
- I0895 note 34 (rec-holds-evil) | Muslim | Sharḥ Muslim 6/59
- I0896 note 34 (rec-holds-evil) | Muslim | Sharḥ Muslim 6/59
- I0897 note 34 (rec-holds-evil) | Muslim | Sharḥ Muslim 6/59
- I0901 note 34 (rec-holds-evil) sources[1] | Muslim, Ṣaḥīḥ | al-Nawawī, Sharḥ Ṣaḥīḥ Muslim 1/154, quoting al-Khaṭṭābī (https://sham
- I0902 note 34 (rec-holds-evil) sources[2] | Muslim, Ṣaḥīḥ | al-Nawawī, Sharḥ Ṣaḥīḥ Muslim 6/59 (https://shamela.ws/book/1711/1235)
- I0910 note 35 (es-19-evil-acts) | Muslim | Sharḥ Muslim 1/154 || also in sentence: 13/441
- I0914 note 35 (es-19-evil-acts) | Muslim | Sharḥ Muslim 6/59
- I0915 note 35 (es-19-evil-acts) | Muslim | Sharḥ Muslim 6/59
- I0924 note 35 (es-19-evil-acts) sources[2] | Muslim, Ṣaḥīḥ | al-Nawawī, Sharḥ Ṣaḥīḥ Muslim 1/154 (shamela.ws/book/1711/154)
- I0925 note 35 (es-19-evil-acts) sources[3] | Muslim, Ṣaḥīḥ | al-Nawawī, Sharḥ Ṣaḥīḥ Muslim 6/59 (shamela.ws/book/1711/1235)
- I0932 note 36 (aud-f11-kahf-mosque) | Bukhārī | Al-Bukhārī no. 1390
- I0939 note 36 (aud-f11-kahf-mosque) sources[1] | Bukhārī | al-Bukhārī no. 1390 (al-Bughā 1324) (shamela.ws/book/735/2254)
- I0980 note 38 (es-20-graves) | Muslim | Muslim no. 969
- I0981 note 38 (es-20-graves) | Bukhārī | al-Bukhārī no. 435 || also in sentence: al-Bukhārī no. 1390
- I0982 note 38 (es-20-graves) | Bukhārī | al-Bukhārī no. 435 || also in sentence: al-Bukhārī no. 1390
- I0992 note 39 (aud-f5-quietism-accurate) | Muslim | Sharḥ Muslim 12/229
- I0993 note 39 (aud-f5-quietism-accurate) | Muslim | Sharḥ Muslim 12/229
- I1014 note 39 (aud-f5-quietism-accurate) sources[1] | Muslim, Ṣaḥīḥ | al-Nawawī, Sharḥ Ṣaḥīḥ Muslim 12/229 (shamela.ws/book/1711/2795)
- I1030 note 41 (es-21-rebellion) | Muslim | Sharḥ Muslim 12/229
- I1039 note 41 (es-21-rebellion) | Bukhārī | al-Bukhārī no. 7056
- I1041 note 41 (es-21-rebellion) | Dāraquṭnī, Muslim | Muslim no. 1847
- I1043 note 41 (es-21-rebellion) sources[1] | Muslim | Muslim no. 1855
- I1044 note 41 (es-21-rebellion) sources[2] | Muslim, Ṣaḥīḥ | al-Nawawī, Sharḥ Ṣaḥīḥ Muslim 12/229 (shamela.ws/book/1711/2795)
- I1104 note 44 (es-22-caliphate) | Bukhārī | al-Bukhārī no. 7218
- I1105 note 44 (es-22-caliphate) | Bukhārī | al-Bukhārī no. 6830
- I1106 note 44 (es-22-caliphate) | Bukhārī | al-Bukhārī no. 6830
- I1112 note 44 (es-22-caliphate) sources[5] | Bukhārī | al-Bukhārī no. 6830 (shamela.ws/book/735/10283)
- I1136 note 45 (es-23-homeland) | Bukhārī | al-Bukhārī no. 3933 || also in sentence: al-Bukhārī no. 4028 ; al-Bukh
- I1137 note 45 (es-23-homeland) | Bukhārī | al-Bukhārī no. 4028 || also in sentence: al-Bukhārī no. 3933 ; al-Bukh
- I1175 note 47 (ef-origin-hijra) sources[4] | Bukhārī | al-Bukhārī no. 3900, with Ibn Ḥajar, Fatḥ al-bārī 7/229 (shamela.ws/bo
- I1189 note 48 (rec-onrecord-hijra) | Muslim, Ṣaḥīḥ | Sharḥ Ṣaḥīḥ Muslim 13/8
- I1196 note 48 (rec-onrecord-hijra) sources[5] | Muslim, Ṣaḥīḥ | al-Nawawī, Sharḥ Ṣaḥīḥ Muslim 13/8 (https://shamela.ws/book/1711/2818)
- I1216 note 49 (es-24-emigration) | Bukhārī | al-Bukhārī no. 2783
- I1217 note 49 (es-24-emigration) | Abū Dāwūd, Bukhārī, Muslim | Abū Dāwūd no. 2479 || also in sentence: Abū Dāwūd no. 2645
- I1218 note 49 (es-24-emigration) | Abū Dāwūd, Bukhārī, Muslim | Abū Dāwūd no. 2479 || also in sentence: Abū Dāwūd no. 2645
- I1242 note 51 (aud-opinion-or-rulings) | Muslim | 
- I1370 note 59 (aud-f13a-sword-grading) sources[2] | Bukhārī | al-Bukhārī, Kitāb al-Jihād, bāb mā qīla fī al-rimāḥ (shamela.ws/book/7
- I1753 note 80 (late-hypocrites-accurate) | Bukhārī, Muslim | Tafsīr, ed. Salāma, 8/129
- I1757 note 80 (late-hypocrites-accurate) sources[1] | Bukhārī, Muslim | al-Bukhārī no. 4907; Muslim no. 2584 (the letter's fn. 13)
- I1784 note 81 (rd-envoy-sequel) | Muslim | al-Mughnī (al-Turkī ed.) 13/75
- I1916 note 87 (aud-p15-parents) sources[2] | Bukhārī | al-Bukhārī no. 3004 (al-Bughā 2842) (shamela.ws/book/735/4820)
- I1999 note 90 (cmp-s8-fitna) | Bukhārī | 4/55
- I2050 note 91 (ref-muwatta-abu-darda) sources[5] | Mustadrak, al-Ḥākim | al-Ḥākim, al-Mustadrak 1/673 no. 1825 (shamela.ws/book/2266/1859)
- I2122 note 95 (sira-caravan-raids) | Bukhārī | al-Bukhārī no. 3951 (al-Bughā 3735)
- I2123 note 95 (sira-caravan-raids) | Bukhārī | al-Bukhārī no. 2541 (al-Bughā 2403)
- I2127 note 95 (sira-caravan-raids) sources[2] | Bukhārī | al-Bukhārī no. 3951 (al-Bughā 3735) (shamela.ws/book/735/6004)
- I2128 note 95 (sira-caravan-raids) sources[3] | Bukhārī | al-Bukhārī no. 2541 (al-Bughā 2403) (shamela.ws/book/735/4088)
- I2334 note 102 (cmp-s8d-taghullu) sources[1] | Muslim | Muslim no. 1731, in al-Nawawi, Sharh Muslim 12/37 (shamela.ws/book/171
- I2336 note 102 (cmp-s8d-taghullu) sources[3] | Muslim | al-Nawawi, Sharh Muslim 16/130 (shamela.ws/book/1711/3621)
- I2352 note 103 (rd-mecca-retreating) | Bayhaqī, Muslim, Ṣaḥīḥ | al-Sunan al-kubrā no. 11179
- I2353 note 103 (rd-mecca-retreating) | Bayhaqī, Muslim, Ṣaḥīḥ | 
- I2508 note 111 (sira-regular-soldier) | Bukhārī | al-Bukhārī no. 4037, al-Bughā 3811
- I2509 note 111 (sira-regular-soldier) | Bukhārī | al-Bukhārī no. 4039, al-Bughā 3813
- I2516 note 111 (sira-regular-soldier) sources[3] | Bukhārī | al-Bukhārī nos. 4037, 4039 (al-Bughā 3811, 3813) (shamela.ws/book/735/
- I2517 note 111 (sira-regular-soldier) sources[4] | Ibn Ḥibbān, Ṣaḥīḥ | Ibn Ḥibbān, Ṣaḥīḥ no. 5199, ed. al-Arnaʾūṭ (https://shamela.ws/book/17
- I2523 note 112 (aud-f2-single-soldier) | Bukhārī | al-Bukhārī no. 4121
- I2529 note 112 (aud-f2-single-soldier) | Bukhārī | al-Bukhārī no. 4028 || also in sentence: al-Sīra 2/221
- I2530 note 112 (aud-f2-single-soldier) | Bukhārī | al-Bukhārī no. 4028 || also in sentence: al-Sīra 2/221
- I2531 note 112 (aud-f2-single-soldier) | Bukhārī | 
- I2532 note 112 (aud-f2-single-soldier) | Bukhārī | 
- I2542 note 112 (aud-f2-single-soldier) | Bukhārī | al-Bukhārī no. 4372
- I2543 note 112 (aud-f2-single-soldier) | Bukhārī | no. 4028 
- I2544 note 112 (aud-f2-single-soldier) sources[1] | Bukhārī | al-Bukhārī no. 4121 (al-Bughā 3895) (shamela.ws/book/735/6189)
- I2546 note 112 (aud-f2-single-soldier) sources[3] | Bukhārī | al-Bukhārī no. 4028 (shamela.ws/book/735/6081)
- I2550 note 112 (aud-f2-single-soldier) sources[7] | Bukhārī | al-Bukhārī no. 4372 (shamela.ws/book/735/6446)
- I2602 note 115 (aud-f2-amnesty) | Bukhārī | no. 1846
- I2621 note 115 (aud-f2-amnesty) sources[3] | Bukhārī | al-Bukhārī no. 1846 (al-Bughā 1749) (shamela.ws/book/735/2966)
- I2678 note 119 (cmp-s8d-dharari) | Muslim | Sharḥ Muslim 12/49
- I2679 note 119 (cmp-s8d-dharari) | Muslim | Sharḥ Muslim 12/49
- I2683 note 119 (cmp-s8d-dharari) sources[3] | Muslim | Muslim no. 1745 (letter fn. 29)
- I2685 note 119 (cmp-s8d-dharari) sources[5] | Muslim, Ṣaḥīḥ | al-Nawawī, Sharḥ Ṣaḥīḥ Muslim 12/49 (shamela.ws/book/1711/2617)
- I2697 note 120 (cmp-s8d-accident) sources[1] | Muslim | al-Nawawi, Sharh Muslim 12/49 (shamela.ws/book/1711/2617)
- I2860 note 130 (rec-onrecord-takfir) | Muslim | fatwa 4144, 1/136
- I2866 note 130 (rec-onrecord-takfir) | Muslim | Sharḥ Thalāthat al-uṣūl p. 308
- I2867 note 130 (rec-onrecord-takfir) | Muslim | Sharḥ Thalāthat al-uṣūl p. 308
- I2887 note 131 (aud-f4-slips-accurate) | Muslim | 7/205
- I2888 note 131 (aud-f4-slips-accurate) | Muslim | 7/205
- I2978 note 139 (rd-shirk-moot) basis | Muslim | 
- I2980 note 139 (rd-shirk-moot) | Muslim | Muslim no. 2812 || also in sentence: Sharḥ Muslim 17/156
- I2981 note 139 (rd-shirk-moot) | Bukhārī | no. 7116 Fatḥ, al-Bughā 6699
- I2982 note 139 (rd-shirk-moot) | Bukhārī | no. 7116 Fatḥ, al-Bughā 6699
- I2984 note 139 (rd-shirk-moot) sources[1] | Muslim | al-Nawawī, Sharḥ Muslim 17/156 (shamela.ws/book/1711/3871)
- I2985 note 139 (rd-shirk-moot) sources[2] | Bukhārī | al-Bukhārī no. 7116 (al-Bughā 6699) (shamela.ws/book/735/10698)
- I2998 note 140 (ref-bukhari-4369-usama) | Muslim | no. 96
- I3001 note 140 (ref-bukhari-4369-usama) sources[2] | Muslim | Muslim, Sahih, no. 96 (same dataset, Abd al-Baqi numbering)
- I3008 note 141 (sira-christians-byzantines) | Muslim | Muslim 1767
- I3014 note 141 (sira-christians-byzantines) sources | Muslim | Muslim no. 1767 (shamela.ws/book/1727/4534)
- I3257 note 155 (aud-f10-no-scholar) | Muslim | Muslim no. 1456
- I3266 note 155 (aud-f10-no-scholar) | Muslim | 4/242
- I3267 note 155 (aud-f10-no-scholar) | Muslim | al-Qurṭubī 17/282
- I3268 note 155 (aud-f10-no-scholar) | Muslim | 58:3
- I3281 note 155 (aud-f10-no-scholar) sources[3] | Muslim | Muslim no. 1456 (shamela.ws/book/1727/3535)
- I3293 note 156 (ef-origin-slavery) | Muslim | al-Manār 8/841
- I3294 note 156 (ef-origin-slavery) | Muslim | al-Manār 8/841
- I3295 note 156 (ef-origin-slavery) | Muslim | al-Manār 8/841
- I3326 note 157 (sira-freed-all-slaves) | Muslim | 5/292
- I3327 note 157 (sira-freed-all-slaves) | Bukhārī | al-Bukhārī 2739
- I3346 note 158 (cmp-s12-sabaya) sources[2] | Muslim | Muslim no. 1456 (shamela.ws/book/1727/3535)
- I3391 note 160 (cmp-s12-freed-all) | Bukhārī | al-Bukhārī no. 2739
- I3404 note 160 (cmp-s12-freed-all) sources[3] | Muslim | Muslim no. 1602 (shamela.ws/book/1727/4047)
- I3423 note 161 (asb-88-109-abrogated) | Muslim | al-Ṭabarī 24/390 || also in sentence: 20/37
- I3424 note 161 (asb-88-109-abrogated) | Muslim | al-Ṭabarī 24/390 || also in sentence: 20/37
- I3425 note 161 (asb-88-109-abrogated) | Muslim | 20/37 || also in sentence: al-Ṭabarī 24/390
- I3657 note 172 (rd-first-word-read) | Bukhārī | Al-Bukhārī no. 4922
- I3659 note 172 (rd-first-word-read) sources[1] | Bukhārī | al-Bukhārī no. 4922 (al-Bughā 4638) (shamela.ws/book/735/7393)
- I3663 note 173 (rd-women-rib) | Bukhārī | Al-Bukhārī no. 5186
- I3664 note 173 (rd-women-rib) | Muslim | Muslim no. 1468
- I3665 note 173 (rd-women-rib) | Muslim | Muslim no. 1468
- I3668 note 173 (rd-women-rib) sources[1] | Bukhārī | al-Bukhārī no. 5186 (al-Bughā 4890) (shamela.ws/book/735/7837)
- I3669 note 173 (rd-women-rib) sources[2] | Muslim | Muslim no. 1468 (shamela.ws/book/1727/3573)
- I3670 note 173 (rd-women-rib) sources[3] | Muslim | Muslim no. 1468, version 60 (shamela.ws/book/1727/3574)
- I3736 note 178 (rd-hudud-doubts) | Bukhārī, Tirmidhī | Nayl al-awṭār 13/269–270
- I3738 note 178 (rd-hudud-doubts) | Bukhārī, Tirmidhī | Nayl al-awṭār 13/269–270
- I3764 note 180 (cmp-s17-knives) | Muslim | Muslim no. 1955
- I3768 note 180 (cmp-s17-knives) sources[3] | Muslim | Muslim no. 1955 (shamela.ws/book/1727/4989)
- I3832 note 187 (rd-muslim-976-mother) | Muslim | no. 976 || also in sentence: Muslim no. 977
- I3835 note 187 (rd-muslim-976-mother) | Muslim | Muslim 977
- I3836 note 187 (rd-muslim-976-mother) | Muslim | Muslim 976
- I3839 note 187 (rd-muslim-976-mother) sources[1] | Muslim | Muslim no. 977 (shamela.ws/book/1727/2192)
- I3840 note 187 (rd-muslim-976-mother) sources[2] | Muslim | Muslim no. 976 (shamela.ws/book/1727/2190)
- I3847 note 188 (rd-graves-exemption) | Muslim | Muslim no. 968
- I3848 note 188 (rd-graves-exemption) | Muslim | 
- I3849 note 188 (rd-graves-exemption) | Muslim | Sharḥ Muslim 7/36
- I3850 note 188 (rd-graves-exemption) | Muslim | Muslim no. 970
- I3862 note 188 (rd-graves-exemption) sources[1] | Muslim | Muslim no. 968 (shamela.ws/book/1727/2174)
- I3863 note 188 (rd-graves-exemption) sources[2] | Muslim | al-Nawawī, Sharḥ Muslim 7/36 (shamela.ws/book/1711/1447)
- I3864 note 188 (rd-graves-exemption) sources[3] | Muslim | Muslim no. 970 (shamela.ws/book/1727/2177)
- I3869 note 189 (aud-f11-burial) | Bukhārī | al-Bukhārī no. 1390
- I3870 note 189 (aud-f11-burial) | Bukhārī | 
- I3873 note 189 (aud-f11-burial) sources[1] | Bukhārī | al-Bukhārī no. 1390 (al-Bughā 1324) (shamela.ws/book/735/2254)
- I3880 note 40 (late-onrecord-s21-syria) | Muslim | 
- I3889 note 40 (late-onrecord-s21-syria) | Muslim | 
- I3901 note 40 (late-onrecord-s21-syria) sources[2] | Muslim | Joint Declaration on Syria by 107 Muslim Scholars, Feb 2012 (repost of
- I3910 note 190 (aud-f5-kufr-bawah) | Bukhārī | Al-Bukhārī no. 7056
- I3913 note 190 (aud-f5-kufr-bawah) | Muslim | Sharḥ Muslim 12/229
- I3916 note 190 (aud-f5-kufr-bawah) sources[1] | Bukhārī | al-Bukhārī no. 7056 (al-Bughā 6647) (shamela.ws/book/735/10626)
- I3917 note 190 (aud-f5-kufr-bawah) sources[2] | Muslim, Ṣaḥīḥ | al-Nawawī, Sharḥ Ṣaḥīḥ Muslim 12/229, quoting al-Qāḍī ʿIyāḍ (shamela.w
- I3931 note 191 (rec-onrecord-rebellion) | Muslim | Fatḥ al-Bārī 13/123
- I3962 note 193 (rd-s21-refs-accurate) | Bukhārī | Al-Bukhārī no. 693 (al-Bughā 661)
- I3963 note 193 (rd-s21-refs-accurate) | Bukhārī | 
- I3965 note 193 (rd-s21-refs-accurate) | Muslim | Muslim no. 1855
- I3966 note 193 (rd-s21-refs-accurate) | Muslim | 
- I3969 note 193 (rd-s21-refs-accurate) sources[1] | Bukhārī | al-Bukhārī no. 693 (al-Bughā 661) (shamela.ws/book/735/1136)
- I3970 note 193 (rd-s21-refs-accurate) sources[2] | Muslim | Muslim no. 1855 (shamela.ws/book/1727/4742)
- I3989 note 194 (rd-ibn-abbas-levels) | Mustadrak | al-Ṭabarī 10/355–356
- I4005 note 194 (rd-ibn-abbas-levels) sources[1] | Mustadrak, al-Ḥākim | al-Ḥākim, al-Mustadrak 2/342 no. 3219 (shamela.ws/book/2266/3336)
- I4033 note 195 (aud-f5-national-security) | Muslim | Sharḥ Muslim 12/229
- I4034 note 195 (aud-f5-national-security) | Muslim | 
- I4036 note 195 (aud-f5-national-security) sources[2 | Muslim, Ṣaḥīḥ | al-Nawawī, Sharḥ Ṣaḥīḥ Muslim 12/229 (shamela.ws/book/1711/2795)
- I4088 note 199 (aud-f6-umar-sermon) | Bukhārī | Al-Bukhārī no. 6830
- I4096 note 199 (aud-f6-umar-sermon) sources[1] | Bukhārī | al-Bukhārī no. 6830 (al-Bughā 6442) (shamela.ws/book/735/10283)
- I4173 note 206 (corr-s23-citizenship) | Muslim | Muʿjam al-tawḥīd 1/185 || also in sentence: fatwa 12087 ; Fatāwā al-La
- I4174 note 206 (corr-s23-citizenship) | Muslim | fatwa 12087 || also in sentence: Muʿjam al-tawḥīd 1/185 ; Fatāwā al-La
- I4181 note 206 (corr-s23-citizenship) | Muslim | Ibn al-Mundhir, al-Awsaṭ 6/416
- I4183 note 206 (corr-s23-citizenship) | Muslim | fatwa 6397
- I4242 note 208 (rec-onrecord-watan) | Muslim | Fatāwā al-Lajna al-Dāʾima 2/217 to 218
- I4243 note 208 (rec-onrecord-watan) | Muslim | Fatāwā al-Lajna al-Dāʾima 2/217 to 218
- I4294 note 212 (rd-medina-emigrants) | Bukhārī | no. 3933 (al-Bughā 3718)
- I4295 note 212 (rd-medina-emigrants) | Bukhārī | no. 3933 (al-Bughā 3718)
- I4299 note 212 (rd-medina-emigrants) sources[2] | Bukhārī | al-Bukhārī no. 3933 (al-Bughā 3718) (shamela.ws/book/735/5977, /5978)
- I4323 note 205 (aud-p22-refs) | Bukhārī, Musnad, Muwaṭṭaʾ | 1/396
- I4324 note 205 (aud-p22-refs) | Bukhārī, Musnad, Muwaṭṭaʾ | 2/165
- I4325 note 205 (aud-p22-refs) | Bukhārī, Musnad, Muwaṭṭaʾ | vol. 13
- I4326 note 205 (aud-p22-refs) | Bukhārī, Musnad, Muwaṭṭaʾ | Bukhārī 4369
- I4327 note 205 (aud-p22-refs) | Bukhārī, Musnad, Muwaṭṭaʾ | 6/306
- I4328 note 205 (aud-p22-refs) | Bukhārī, Musnad, Muwaṭṭaʾ | 2/160
- I4329 note 205 (aud-p22-refs) | Bukhārī, Musnad, Muwaṭṭaʾ | vol. 3
- I4331 note 205 (aud-p22-refs) | Bukhārī | al-Bukhārī no. 2783
- I4332 note 205 (aud-p22-refs) | Bukhārī | 
- I4333 note 205 (aud-p22-refs) | Bukhārī | al-Bukhārī no. 6830
- I4335 note 205 (aud-p22-refs) sources[1] | Bukhārī | al-Bukhārī no. 2783
- I4336 note 205 (aud-p22-refs) sources[2] | Bukhārī | al-Bukhārī no. 6830 (shamela.ws/book/735/10283)
- I4355 note 214 (aud-f3-emigration) | Muslim | 12/126
- I4365 note 214 (aud-f3-emigration) sources[2] | Bukhārī | al-Bukhārī no. 2783
- I4371 note 214 (aud-f3-emigration) sources[8] | Bukhārī | (<a href="https://shamela.ws/book/1681/4413">Bukhārī no. 2783 (Sulṭāni
- I4397 note 216 (rd-conclusion-mercy-accurate) | Bukhārī, Muslim | 5997
- I4398 note 216 (rd-conclusion-mercy-accurate) | Bukhārī, Muslim | Muslim no. 2318
- I4402 note 216 (rd-conclusion-mercy-accurate) sourc | Bukhārī | al-Bukhārī no. 5997 (shamela.ws/book/735/9073)
- I4436 note 218 (aud-f13c-black-banners) | Bukhārī | 10/458
- I4553 note 228 (sig-en-muslim-scholar) | Muslim | 
- I4556 note 228 (sig-en-muslim-scholar) | Muslim | 
- I4561 note 228 (sig-en-muslim-scholar) | Muslim | 
- I4920 app-arabic table row 5 | Muslim | La Nación
- I4940 app-arabic table row 15 | Muslim | University of Birmingham
- I5096 app-origins row 3 | Bukhārī | al-Bukhārī 3900
- I5097 app-origins row 3 | Bukhārī | al-Mabsūṭ 10/6
- I5185 app-origins row 29 | Bukhārī, Muslim | al-Bukhārī 4907
- I5186 app-origins row 29 | Bukhārī, Muslim | Muslim 2584
- I5187 app-origins row 29 | Bukhārī, Muslim | Tafsīr (Salāma ed.) 8/129
- I5200 app-ibnashur prose | Muslim | Majallat al-Manār 33/151 || also in sentence: 33/224
- I5201 app-ibnashur prose | Muslim | Majallat al-Manār 33/151 || also in sentence: 33/224
- I5299 app-citations row 3 | Ibn Mājah, Tirmidhī, al-Ḥākim | Muwatta' 490 (K. al-Nida' li-l-Salah); Tirmidhi (Da'awat) [AR: 3377] ;
- I5300 app-citations row 4 | Muslim | Muslim 96 (Iman); Bukhari 4369 (Maghazi)
- I5393 app-citations row 97 | Muslim | Muslim, K. al-Iman 55
- I5394 app-citations row 98 | Muslim | Bukhari 7422 (Tawhid); Muslim 2751 (Tawba)
- I5396 app-citations row 100 | Muslim | Bukhari 6786 (Hudud); Muslim 2327 (Fada'il)
- I5399 app-citations row 103 | Muslim | Bukhari 4907 (Tafsir); Muslim 2584 (Birr)
- I5402 app-citations row 106 | Muslim | Bukhari 7458 (Tawhid); Muslim 1904 (Imara)
- I5403 app-citations row 107 | Muslim | Muslim 1905 (Imara)
- I5405 app-citations row 109 | Muslim | Bukhari 3053 (Jihad); Muslim 1637 (Wasiyya)
- I5406 app-citations row 110 | Muslim | Muslim 1731 (Jihad); Tirmidhi 1408 (Diyat)
- I5407 app-citations row 111 | Muslim | Muslim 1745 (Jihad)
- I5408 app-citations row 112 | Muslim | Bukhari 4403 (Maghazi); Muslim 66 (Iman)
- I5410 app-citations row 114 | Muslim | Bukhari 1 (Bad' al-wahy); Muslim 1907 (Imara)
- I5412 app-citations row 116 | Muslim | Muslim 2812 (Sifat al-Qiyama)
- I5414 app-citations row 118 | Muslim | Bukhari 5186 (Nikah); Muslim 1468 (Rida')
- I5415 app-citations row 119 | Muslim | Muslim 977 ; Tirmidhi 1054
- I5417 app-citations row 121 | Muslim | Muslim 1855 (Imara)
- I5421 app-citations row 125 | Muslim | Bukhari 5997 (Adab); Muslim 2318 (Fada'il)
- I5445 app-citations row 149 | Mustadrak | al-Hakim, Mustadrak 2/342

Of these, 68 mention al-Bukhārī with what looks like a single numbering (the brief wants both numberings where they differ): I0221, I0242, I0268, I0269, I0282, I0283, I0285, I0288, I0314, I0426, I0427, I0428, I0502, I0503, I0504, I0605, I0687, I0688, I0689, I0700, I0723, I0738, I0746, I0843, I0848, I0849, I0857, I0877, I0932, I0981, I0982, I1039, I1104, I1105, I1106, I1136, I1137, I1216, I1217, I1218, I1757, I2122, I2123, I2508, I2509, I2523, I2542, I2543, I2602, I3327, I3391, I3657, I3663, I3869, I3870, I3910, I3962, I3963, I4088, I4294, I4295, I4331, I4332, I4333, I4335, I4365, I4397, I4398

### 8. Quotes in sentences with secondary-attribution wording (174) — speaker check (requirement 3)
- I0103 note 6 (es-01-fatwa-conditions) | credited: Ibn al-Ṣalāḥ | al-Majmūʿ 1/44 | transmits
- I0107 note 6 (es-01-fatwa-conditions) | credited: al-Juwaynī | al-Burhān ¶1484, 1491-1492 | quotes
- I0265 note 14 (es-06-innocent) | credited: Al-Nawawī | Sharḥ Muslim 12/48 | Sharḥ
- I0267 note 14 (es-06-innocent) | credited: the letter (English) |  | quotes
- I0268 note 14 (es-06-innocent) | credited: Muslim | Al-Bukhārī no. 6878 | cited in
- I0269 note 14 (es-06-innocent) | credited: the letter (English) |  | cited in
- I0339 note 16 (aud-f1-defensive-schools) | credited: al-Qudūrī |  | commentary
- I0345 note 16 (aud-f1-defensive-schools) | credited: Mālik |  | reported from
- I0379 note 17 (rec-onrecord-jihad) | credited: the Council of Senior Scholars | al-Sharḥ al-mumtiʿ 15/248 | Sharḥ
- I0380 note 17 (rec-onrecord-jihad) | credited: the Council of Senior Scholars | al-Sharḥ al-mumtiʿ 15/248 | Sharḥ
- I0447 note 19 (aud-f4-intention) | credited: al-Jāmiʿ al-aṣghar | 4/224 | quotes
- I0448 note 19 (aud-f4-intention) | credited: al-Jāmiʿ al-aṣghar | 4/224 | quotes
- I0524 note 21 (es-10-christians) | credited:  |  | quotes
- I0552 note 22 (aud-f9b-magians) | credited: Ibn ʿAbd al-Barr | Fatḥ 6/261 | quotes
- I0561 note 22 (aud-f9b-magians) | credited: the letter | al-Tamhīd 2/119 || also in sentence: 8/111 | quoted by
- I0562 note 22 (aud-f9b-magians) | credited: Ibn ʿAbd al-Barr |  | quoted by
- I0563 note 22 (aud-f9b-magians) | credited: Ibn ʿAbd al-Barr (prev. sentence) | al-Tamhīd 2/119 | reported from
- I0654 note 25 (rec-onrecord-slavery) | credited: the Council of Senior Scholars | al-Sharḥ al-mumtiʿ 11/333 | Sharḥ
- I0699 note 27 (aud-f7-scope-apostasy) | credited: Mohammed (prev. sentence) |  | matn
- I0752 note 29 (es-14-women) | credited: al-Dardīr | al-Sharḥ al-kabīr 2/222 | Sharḥ
- I0753 note 29 (es-14-women) | credited: al-Dasūqī | al-Sharḥ al-kabīr 2/222 | Sharḥ
- I0833 note 32 (es-17-torture) | credited: al-Ḥaṭṭāb | Mawāhib al-jalīl 5/275 | quoted by
- I0850 note 32 (es-17-torture) | credited:  | Muslim no. 1779 || also in sentence: Sharḥ Muslim  | Sharḥ
- I0864 note 33 (es-18-mutilation) | credited: the letter | Sharḥ Muslim 12/37 | Sharḥ
- I0890 note 34 (rec-holds-evil) | credited: al-Khaṭṭābī | Sharḥ Ṣaḥīḥ Muslim 1/154 | Sharḥ
- I0891 note 34 (rec-holds-evil) | credited: al-Khaṭṭābī | Sharḥ Ṣaḥīḥ Muslim 1/154 | Sharḥ
- I0895 note 34 (rec-holds-evil) | credited: al-Khaṭṭābī | Sharḥ Muslim 6/59 | reported from
- I0896 note 34 (rec-holds-evil) | credited: al-Muzanī | Sharḥ Muslim 6/59 | reported from
- I0897 note 34 (rec-holds-evil) | credited: al-Muzanī | Sharḥ Muslim 6/59 | reported from
- I0910 note 35 (es-19-evil-acts) | credited: al-Ṭabarī | Sharḥ Muslim 1/154 || also in sentence: 13/441 | Sharḥ
- I0914 note 35 (es-19-evil-acts) | credited: al-Khaṭṭābī | Sharḥ Muslim 6/59 | reported from
- I0915 note 35 (es-19-evil-acts) | credited: al-Muzanī | Sharḥ Muslim 6/59 | reported from
- I0992 note 39 (aud-f5-quietism-accurate) | credited: Al-Nawawī | Sharḥ Muslim 12/229 | Sharḥ
- I1001 note 39 (aud-f5-quietism-accurate) | credited: Ibn Ḥajar | Fatḥ al-bārī 13/8 | reports that
- I1030 note 41 (es-21-rebellion) | credited: al-Qāḍī | Sharḥ Muslim 12/229 | Sharḥ
- I1054 note 42 (aud-f6-consensus) | credited: al-Buhūtī | Kashshāf al-qināʿ 14/203 | quoted by
- I1055 note 42 (aud-f6-consensus) | credited: the letter | Ghiyāth al-umam ¶82, p. 67 | quotes
- I1056 note 42 (aud-f6-consensus) | credited: Abū Bakr | Ghiyāth al-umam ¶82, p. 67 | quotes
- I1077 note 43 (rec-onrecord-caliphate) | credited: the Council of Senior Scholars | al-Sharḥ al-mumtiʿ 14/396 to 397 | Sharḥ
- I1078 note 43 (rec-onrecord-caliphate) | credited: al-Shāfiʿī | Muhimmāt ḥawla al-jihād pp. 18 to 19 | quotes
- I1079 note 43 (rec-onrecord-caliphate) | credited: al-Rāfiʿī | al-ʿAzīz sharḥ al-Wajīz 11/73 | sharḥ
- I1105 note 44 (es-22-caliphate) | credited: Abū Bakr | al-Bukhārī no. 6830 | quotes
- I1106 note 44 (es-22-caliphate) | credited: Abū Bakr | al-Bukhārī no. 6830 | quotes
- I1165 note 47 (ef-origin-hijra) | credited: Ibn Nujaym | 42/181 || also in sentence: 42/185 ; al-Baḥr al-rā | reports it from
- I1168 note 47 (ef-origin-hijra) | credited: Ibn Ḥajar | Fatḥ al-bārī 6/39 | citing
- I1169 note 47 (ef-origin-hijra) | credited: Ibn al-ʿArabī | Fatḥ al-bārī 6/39 | citing
- I1170 note 47 (ef-origin-hijra) | credited: al-Ṭībī |  | citing
- I1183 note 48 (rec-onrecord-hijra) | credited: the letter | Fatāwā al-Lajna al-Dāʾima, first collection 12/260 | quotes
- I1184 note 48 (rec-onrecord-hijra) | credited: the letter | Fatāwā al-Lajna al-Dāʾima, first collection 12/260 | quotes
- I1185 note 48 (rec-onrecord-hijra) | credited: the letter (English) |  | quotes
- I1189 note 48 (rec-onrecord-hijra) | credited: al-Nawawī | Sharḥ Ṣaḥīḥ Muslim 13/8 | Sharḥ
- I1228 note 50 (cmp-intro-quoting) | credited: al-Baghdadi |  | quoting
- I1257 note 52 (cmp-intro-nasiha) | credited: Ibn al-Athir | Lisan al-'Arab | quoting
- I1265 note 53 (cmp-intro-fabrication) | credited:  |  | attributes
- I1315 note 56 (rd-sword-expired) | credited: The letter | Majmūʿ 28/270 || also in sentence: Iṭrāf al-musnad | footnote
- I1392 note 60 (cmp-s1-idin) | credited:  | 15/68 | citing
- I1439 note 63 (aud-mufti-standard) | credited: al-Juwaynī (prev. sentence) |  | quotes
- I1440 note 63 (aud-mufti-standard) | credited: al-Abyārī | 4/217 || also in sentence: al-Burhān (ʿIlmiyya ed. | commentary
- I1513 note 67 (cmp-s2-taraduf) | credited: al-Fatawa |  | footnote
- I1565 note 68 (cmp-s2-istikhlaf-lexicon) | credited: Ibn Kathīr | Tārīkh al-khulafāʾ p. 77 | quotes
- I1566 note 68 (cmp-s2-istikhlaf-lexicon) | credited: al-Mahdī | Tārīkh al-khulafāʾ p. 77 | quotes
- I1625 note 72 (NEW-unflagged-weak-reports) | credited: the letter (English) |  | footnote
- I1669 note 74 (aud-method-merciful) | credited: Ibn ʿAbd al-Barr | al-Taḥbīr 8/4091 | quoted by
- I1673 note 74 (aud-method-merciful) | credited: Ibn al-Humām | al-Taḥrīr with Ibn Amīr Ḥājj's commentary 3/351 | commentary
- I1674 note 74 (aud-method-merciful) | credited: Ibn al-Humām | al-Taḥrīr with Ibn Amīr Ḥājj's commentary 3/351 | commentary
- I1730 note 78 (cmp-s5-ghazali-cut) | credited: The letter (prev. sentence) |  | quoting
- I1753 note 80 (late-hypocrites-accurate) | credited: Muslim | Tafsīr, ed. Salāma, 8/129 | citing
- I1760 note 81 (rd-envoy-sequel) basis | credited:  |  | quotes
- I1779 note 81 (rd-envoy-sequel) | credited: al-Sarakhsī | Sharḥ al-Siyar al-kabīr p. 296 | Sharḥ
- I1829 note 84 (asb-2-190-omits) basis | credited:  |  | quoting
- I1845 note 84 (asb-2-190-omits) | credited: al-Thawrī | Sharḥ al-Siyar al-kabīr 1/187 | Sharḥ
- I1868 note 85 (aud-f1-fard-kifaya) | credited: Ibn Qudāma (prev. sentence) | 9/196 | reported from
- I1869 note 85 (aud-f1-fard-kifaya) | credited: the letter (English) |  | reported from
- I1930 note 88 (aud-f13b-greater-jihad) | credited: Mohammed |  | quotes
- I1931 note 88 (aud-f13b-greater-jihad) | credited: Mohammed |  | quotes
- I1940 note 88 (aud-f13b-greater-jihad) | credited: Mohammed |  | quotes
- I1999 note 90 (cmp-s8-fitna) | credited: Ibn ʿUmar | 4/55 | quoted by
- I2099 note 94 (ef-f-cause-harb) | credited: al-Siyāsa al-sharʿiyya | Majmūʿ al-fatāwā 28/354 | citing
- I2100 note 94 (ef-f-cause-harb) | credited: Muslim | Majmūʿ al-fatāwā 28/354 | citing
- I2156 note 97 (ef-origin-defensive) | credited: Al-Sarakhsī | Sharḥ al-Siyar al-kabīr 1/187 | Sharḥ
- I2157 note 97 (ef-origin-defensive) | credited: Ibn Shubruma | Aḥkām al-Qurʾān 4/312 | reports from
- I2159 note 97 (ef-origin-defensive) | credited: al-Ḥasan al-Jalāl | al-Rumayḥī 2/1303 | quoted by
- I2168 note 97 (ef-origin-defensive) | credited: The letter (prev. sentence) | pp. 87–88 | editor
- I2171 note 97 (ef-origin-defensive) | credited: the letter | al-Ḥabash | quoted by
- I2201 note 98 (aud-f1-ibn-taymiyya) | credited: al-Rumayḥī | Fiqh al-jihād 1/406 | quoted by
- I2202 note 98 (aud-f1-ibn-taymiyya) | credited: Ibn Taymiyya | Fiqh al-jihād 1/406 | quoted by
- I2203 note 98 (aud-f1-ibn-taymiyya) | credited: al-Rumayḥī | Fiqh al-jihād 1/406 | quoted by
- I2273 note 100 (cmp-s8d-harsh) | credited: al-Tabari |  | quoted by
- I2342 note 103 (rd-mecca-retreating) | credited: ibn ʿUtba | 18/418 | editor
- I2347 note 103 (rd-mecca-retreating) | credited: al-Dasūqī | Ḥāshiya 4/299 | quoted by
- I2368 note 104 (sira-abubakr-chain) | credited:  | Nayl al-awṭār 14/120 | editor
- I2380 note 105 (cmp-s8d-deacons) | credited: the letter (prev. sentence) |  | quotes
- I2384 note 105 (cmp-s8d-deacons) | credited: al-Razzāq | quoted by Ibn ʿAbd al-Barr | quoted by
- I2421 note 107 (aud-f2-prisoners-forbidden) | credited: the letter (prev. sentence) |  | citing
- I2568 note 113 (rd-qatada-captives) | credited: Ibn ʿAbd al-Barr |  | footnote
- I2582 note 114 (asb-47-4-captives) | credited: al-Suddī | al-Ṭabarī 22/154 || also in sentence: 22/156 | citing
- I2583 note 114 (asb-47-4-captives) | credited: al-Ṭabarī | al-Ṭabarī 22/154 || also in sentence: 22/156 | citing
- I2615 note 115 (aud-f2-amnesty) | credited: al-Munāwī | Fayḍ al-qadīr 5/171 | footnote
- I2616 note 115 (aud-f2-amnesty) | credited: al-Munāwī |  | footnote
- I2617 note 115 (aud-f2-amnesty) | credited: Ibn ʿArabī | Fayḍ al-qadīr 5/171 | quotes
- I2660 note 118 (aud-p16-noncombatants) | credited: Ibn Taymiyya |  | reports that
- I2678 note 119 (cmp-s8d-dharari) | credited: Al-Nawawī | Sharḥ Muslim 12/49 | Sharḥ
- I2679 note 119 (cmp-s8d-dharari) | credited: Al-Nawawī | Sharḥ Muslim 12/49 | Sharḥ
- I2704 note 121 (cq-B6-istiab-812) | credited:  |  | footnote
- I2705 note 121 (cq-B6-istiab-812) | credited: the letter (English) |  | footnote
- I2794 note 127 (cmp-accurate-renderings) | credited: the letter (prev. sentence) | (unlinked refs in same sentence) Q 2:190; Q 60:8;  | footnote
- I2795 note 127 (cmp-accurate-renderings) | credited: Ibn Masʿūd | (unlinked refs in same sentence) Q 2:190; Q 60:8;  | footnote
- I2798 note 127 (cmp-accurate-renderings) | credited: the letter (English) |  | footnote
- I2799 note 127 (cmp-accurate-renderings) | credited: the letter (English) |  | footnote
- I2866 note 130 (rec-onrecord-takfir) | credited: the Permanent Committee | Sharḥ Thalāthat al-uṣūl p. 308 | Sharḥ
- I2867 note 130 (rec-onrecord-takfir) | credited: the Permanent Committee | Sharḥ Thalāthat al-uṣūl p. 308 | Sharḥ
- I2887 note 131 (aud-f4-slips-accurate) | credited: Muslim | 7/205 | quoted by
- I2888 note 131 (aud-f4-slips-accurate) | credited: Muslim | 7/205 | quoted by
- I2980 note 139 (rd-shirk-moot) | credited: al-Nawawī | Muslim no. 2812 || also in sentence: Sharḥ Muslim  | Sharḥ
- I3020 note 142 (sira-pact-of-umar) | credited:  |  | editor
- I3043 note 144 (aud-f9a-tabari-relocated) basis | credited:  |  | footnote
- I3063 note 144 (aud-f9a-tabari-relocated) | credited: al-Ṭabarī (prev. sentence) | 14/200 | reports that
- I3104 note 145 (ef-origin-two-jizyas) | credited: al-Shāfiʿī | al-Umm 4/186 | reports that
- I3118 note 146 (cmp-s10-saghirun) basis | credited:  |  | quotes
- I3130 note 146 (cmp-s10-saghirun) | credited: the letter (English) |  | reports that
- I3146 note 147 (late-origin-9-13) | credited: ʿAbduh | al-Manār 2/173 | quoting
- I3168 note 149 (sira-umar-old-dhimmi) | credited: ʿUmar (prev. sentence) | Dirāsa naqdiyya fī al-marwiyyāt al-wārida fī shakh | citing
- I3169 note 149 (sira-umar-old-dhimmi) | credited: ʿUmar (prev. sentence) | Dirāsa naqdiyya fī al-marwiyyāt al-wārida fī shakh | citing
- I3212 note 152 (late-origin-hindus) | credited: the letter (English) |  | attributes
- I3230 note 154 (aud-f9c-maliki-only) | credited: al-Dardīr | al-Dasūqī 2/201 | matn
- I3269 note 155 (aud-f10-no-scholar) | credited: al-Qurṭubī | 16/228 | quoted by
- I3293 note 156 (ef-origin-slavery) | credited: Al-Kawākibī | al-Manār 8/841 | editor
- I3294 note 156 (ef-origin-slavery) | credited: Riḍā | al-Manār 8/841 | editor
- I3295 note 156 (ef-origin-slavery) | credited: al-Qaʿda | al-Manār 8/841 | editor
- I3326 note 157 (sira-freed-all-slaves) | credited: Ibn Kathīr | 5/292 | reports that
- I3377 note 160 (cmp-s12-freed-all) basis | credited:  |  | footnote
- I3382 note 160 (cmp-s12-freed-all) | credited: Ibn Kathīr |  | quotes
- I3385 note 160 (cmp-s12-freed-all) | credited: the letter (English) |  | footnote
- I3387 note 160 (cmp-s12-freed-all) | credited: Ibn Kathīr | al-Bidāya 5/282 | footnote
- I3388 note 160 (cmp-s12-freed-all) | credited: the letter (English) |  | footnote
- I3400 note 160 (cmp-s12-freed-all) | credited: Ibn Isḥāq | 6/96-97 | quoting
- I3448 note 163 (asb-18-29-cut) basis | credited:  |  | quotes
- I3465 note 164 (aud-f7-dating) | credited: al-Naḍīr | Jāmiʿ al-bayān 5/407–408 | report from
- I3467 note 164 (aud-f7-dating) | credited: Ibn ʿAbbās | 5/414 | report from
- I3479 note 164 (aud-f7-dating) | credited: al-Qurṭubī | 3/280 | reported from
- I3480 note 164 (aud-f7-dating) | credited: al-Qurṭubī | 3/280 | reported from
- I3574 note 166 (rec-onrecord-2-256) | credited: the Council of Senior Scholars | al-Sharḥ al-mumtiʿ 8/60 | Sharḥ
- I3644 note 171 (rd-knowledge-grading) | credited: al-Albānī |  | quoted by
- I3645 note 171 (rd-knowledge-grading) | credited: al-Albānī |  | quoted by
- I3646 note 171 (rd-knowledge-grading) | credited: Ibn ʿAbd al-Barr | Kashf al-khafāʾ no. 1665 || also in sentence: 2/49 | footnote
- I3647 note 171 (rd-knowledge-grading) | credited: al-Bayhaqī | Kashf al-khafāʾ no. 1665 || also in sentence: 2/49 | footnote
- I3648 note 171 (rd-knowledge-grading) | credited: Aḥmad | Kashf al-khafāʾ no. 1665 || also in sentence: 2/49 | footnote
- I3676 note 174 (cq-D5b-kashf-page) | credited: al-Mizzī | Kashf al-khafāʾ | reported from
- I3736 note 178 (rd-hudud-doubts) | credited: al-Tirmidhī | Nayl al-awṭār 13/269–270 | report from
- I3738 note 178 (rd-hudud-doubts) | credited: al-Bukhārī | Nayl al-awṭār 13/269–270 | report from
- I3752 note 179 (rd-fruit-theft) | credited:  |  | cited by
- I3796 note 183 (rd-heads-displayed) | credited: al-Daylamī | al-Talkhīṣ al-ḥabīr 4/287 | quotes
- I3849 note 188 (rd-graves-exemption) | credited: Al-Nawawī | Sharḥ Muslim 7/36 | Sharḥ
- I3854 note 188 (rd-graves-exemption) | credited: Ibn ʿĀbidīn | al-Durr al-mukhtār 2/237 | reports from
- I3855 note 188 (rd-graves-exemption) | credited: Ibn ʿĀbidīn | al-Durr al-mukhtār 2/237 | reports from
- I3913 note 190 (aud-f5-kufr-bawah) | credited: Al-Qāḍī (prev. sentence) | Sharḥ Muslim 12/229 | Sharḥ
- I3945 note 192 (cmp-s21-bawah) | credited:  | Ibn Hajar, quoting al-Khattabi | quoting
- I3946 note 192 (cmp-s21-bawah) | credited:  |  | quoting
- I4034 note 195 (aud-f5-national-security) | credited: al-Qāḍī |  | Sharḥ
- I4071 note 198 (ef-origin-consensus) | credited: Aḥmad | al-Fiqh al-islāmī 8/6172 | quotes
- I4075 note 198 (ef-origin-consensus) | credited: Abū Bakr | 8/6172 | quotes
- I4086 note 199 (aud-f6-umar-sermon) basis | credited:  |  | quotes
- I4089 note 199 (aud-f6-umar-sermon) | credited: Abū Bakr (prev. sentence) | Lisān al-ʿArab | citing
- I4100 note 200 (cmp-s22-umar-taghirra) basis | credited:  |  | quotes
- I4102 note 200 (cmp-s22-umar-taghirra) | credited:  |  | quotes
- I4204 note 207 (cmp-s23-watan) | credited: al-Sakhāwī (prev. sentence) | al-Maqāṣid (2/404) || also in sentence: no. 81 in  | editor
- I4205 note 207 (cmp-s23-watan) | credited: al-Qārī | no. 81 in al-Ṣaghānī's al-Mawḍūʿāt || also in sent | editor
- I4212 note 207 (cmp-s23-watan) | credited: the letter | Kashf al-khafāʾ no. 1102, 1/398–399 | quotes
- I4213 note 207 (cmp-s23-watan) | credited: the letter | Kashf al-khafāʾ no. 1102, 1/398–399 | quotes
- I4633 app-ranking prose | credited: al-Khilāfa | 1/239 | quoted by
- I5058 app-origins prose | credited: Ibn Taymiyya |  | citing
- I5059 app-origins prose | credited: Ibn Taymiyya |  | citing
- I5207 app-ibnashur prose | credited: Al-Jazeera |  | quotes
- I5210 app-ibnashur prose | credited: al-Khālidī |  | attributes

### 9. Recurring quotations (same Arabic in several places)
Grouped by normalised Arabic (diacritics, hamza forms removed); a group joins items whose text is identical or contained in another member (≥4 words). Listed where the group spans more than one note/appendix. Differences in translation or citation are shown so consistency can be checked.

- **العلم المؤدي إلى الاجتهاد في النوازل والأحكام** (2 items, 2 places) TRANSLATIONS DIFFER / CITATIONS PRINTED DIFFERENTLY
  - I0018 note 1 (sig-baghdadi-doctorate) [quote] tr: 'knowledge that leads to ijtihad in new cases and rulings' | cit: al-Aḥkām al-Sulṭāniyya pp. 19-20 | https://shamela.ws/book/22881/12
  - I4621 app-ranking prose [quote] tr: 'knowledge sufficient for ijtihad on new cases and rulings' | cit: Al-Māwardī's second condition | https://shamela.ws/book/22881/12
- **إلا بعد استكمال الشخص المفتي لشروط الاجتهاد المنصوص عليها في كتب الأصول** (3 items, 2 places) 
  - I0058 note 4 (cmp-sum1-ijtihad) basis [letter-quote] tr: (none) | cit: (none) | (no link)
  - I0060 note 4 (cmp-sum1-ijtihad) [letter-quote] tr: 'until the mufti has fulfilled the conditions of ijtihad laid down in the books of legal theory' | cit: (none) | (no link)
  - I4594 app-ranking prose [letter-quote] tr: 'until the mufti has fulfilled the conditions of ijtihad laid down in the books of legal theory' | cit: (none) | (no link)
- **وَقَدْ اسْتَقَرَّ رَأْيُ الْأُصُولِيِّينَ عَلَى أَنَّ الْمُفْتِيَ هُوَ الْمُجْتَهِدُ** (2 items, 2 places) 
  - I0065 note 4 (cmp-sum1-ijtihad) [quote] tr: 'the uṣūl scholars have settled that the mufti is the mujtahid' | cit: Fatḥ al-qadīr 7/256 | https://shamela.ws/book/21744/3352
  - I0101 note 6 (es-01-fatwa-conditions) [quote] tr: 'the uṣūl scholars have settled that the mufti is the mujtahid' | cit: Fatḥ al-qadīr 7/256 | https://shamela.ws/book/21744/3352
- **صحيح فقهيا.. ولا يعارض كلام الله** (2 items, 2 places) TRANSLATIONS DIFFER
  - I0084 note 5 (sig-hilali-inheritance-2018) [quote] tr: 'juristically correct ... and not contrary to the word of God' | cit: (none) | (no link)
  - I4800 app-ranking method_audit 8 (Sa'd al-Din al-Hilali  [quote] tr: 'juristically correct and not contrary to the word of God' | cit: (none) | (no link)
- **ثم لا يشترط أن يكون غواصا في بحور اللغة متعمقا فيها** (3 items, 3 places) TRANSLATIONS DIFFER / CITATIONS PRINTED DIFFERENTLY
  - I0107 note 6 (es-01-fatwa-conditions) [quote] tr: 'he need not be a diver in the seas of language' | cit: al-Burhān ¶1484, 1491-1492 | https://archive.org/details/Pdf0881/page/n825/mode/1up
  - I0160 note 9 (es-02-arabic-mastery) [quote] tr: 'it is not required that he be a diver in the seas of language, going deep into it' | cit: (none) | (no link)
  - I1422 note 62 (NEW-juwayni-mukhtar) [quote] tr: 'nor, moreover, is it required that he plunge into the depths of the language and be steeped in it' | cit: 2/869 | https://archive.org/details/Pdf0881/page/n825/mode/1up
- **إِلَى إِيجَابِ إِسْقَاطِ التَّكْلِيفِ جُمْلَةً** (2 items, 2 places) TRANSLATIONS DIFFER / CITATIONS PRINTED DIFFERENTLY
  - I0188 note 10 (es-03-oversimplify) [quote] tr: 'to requiring that legal obligation be dropped altogether' | cit: al-Shāṭibī | https://shamela.ws/book/11435/2396
  - I1661 note 74 (aud-method-merciful) [quote] tr: 'leads to requiring that obligation be dropped altogether, for all obligations are hard and heavy' | cit: al-Muwāfaqāt 5/104–105 | https://shamela.ws/book/11435/2396
- **وقتال الكفار واجب وإن لم يبدؤونا** (3 items, 3 places) TRANSLATIONS DIFFER / CITATIONS PRINTED DIFFERENTLY
  - I0212 note 11 (es-04-difference) [quote] tr: 'fighting the unbelievers is obligatory even if they do not start the fighting' | cit: al-Qudūrī | https://shamela.ws/book/124336/221
  - I0322 note 16 (aud-f1-defensive-schools) [quote] tr: "fighting the unbelievers is obligatory even if they do not attack first" | cit: Mukhtaṣar p. 231 | https://shamela.ws/book/124336/221
  - I0408 note 18 (es-08-defensive-jihad) [quote] tr: 'fighting the unbelievers is obligatory even if they have not started it against us' | cit: al-Qudūrī | https://shamela.ws/book/124336/221
- **لا يجوز في الإسلام قتل النفس البريئة** (2 items, 2 places) 
  - I0248 note 13 (sig-gomaa-kharijites-2013) basis [letter-quote] tr: (none) | cit: (none) | (no link)
  - I0261 note 14 (es-06-innocent) basis [letter-quote] tr: (none) | cit: (none) | (no link)
- **مَنْ لِكَعْبِ بْنِ الْأَشْرَفِ، فَإِنَّهُ قَدْ آذَى اللَّهَ وَرَسُولَهُ** (2 items, 2 places) CITATIONS PRINTED DIFFERENTLY
  - I0314 note 15 (es-07-envoys-journalists) [quote] tr: 'who will deal with Kaʿb ibn al-Ashraf? He has offended God and his messenger' | cit: al-Bukhārī no. 4037 | https://shamela.ws/book/735/6089
  - I2508 note 111 (sira-regular-soldier) [quote] tr: 'who will deal with Kaʿb ibn al-Ashraf? He has offended God and his messenger' | cit: al-Bukhārī no. 4037, al-Bughā 3811 | https://shamela.ws/book/735/6089
- **الجهاد في الإسلام دفاعي** (3 items, 3 places) 
  - I0319 note 16 (aud-f1-defensive-schools) basis [letter-quote] tr: (none) | cit: (none) | (no link)
  - I0367 note 17 (rec-onrecord-jihad) basis [letter-quote] tr: (none) | cit: (none) | (no link)
  - I0404 note 18 (es-08-defensive-jihad) basis [letter-quote] tr: (none) | cit: (none) | (no link)
- **وَلَا نَعْلَمُ أَحَدًا مِنْ الْفُقَهَاءِ يَحْظُرُ قِتَالَ مَنْ اعْتَزَلَ قِتَالَنَا مِنْ ا** (2 items, 2 places) 
  - I0342 note 16 (aud-f1-defensive-schools) [quote] tr: 'we know of no jurist who forbids fighting polytheists who stay out of fighting us' | cit: Aḥkām al-Qurʾān 2/278 | https://shamela.ws/book/7370/1402
  - I2177 note 97 (ef-origin-defensive) [quote] tr: 'we know of no jurist who forbids fighting polytheists who stay out of fighting us' | cit: Aḥkām al-Qurʾān 2/278 | https://shamela.ws/book/7370/1402
- **اغزوا باسم الله في سبيل الله، قاتلوا من كفر بالله** (3 items, 2 places) TRANSLATIONS DIFFER
  - I0409 note 18 (es-08-defensive-jihad) [quote] tr: 'raid in the name of God, in the path of God; fight whoever disbelieves in God' | cit: Muslim no. 1731 | https://shamela.ws/book/1727/4462
  - I2317 note 102 (cmp-s8d-taghullu) basis [letter-quote] tr: (none) | cit: (none) | (no link)
  - I2329 note 102 (cmp-s8d-taghullu) [quote] tr: "fight whoever disbelieves in God" | cit: (none) | (no link)
- **أَغَارَ عَلَى بَنِي الْمُصْطَلِقِ وَهُمْ غَارُّونَ** (2 items, 2 places) TRANSLATIONS DIFFER / CITATIONS PRINTED DIFFERENTLY
  - I0426 note 18 (es-08-defensive-jihad) [quote] tr: 'he raided Banū al-Muṣṭaliq while they were off guard' | cit: al-Bukhārī no. 2541 | https://shamela.ws/book/735/4088
  - I2123 note 95 (sira-caravan-raids) [quote] tr: 'raided Banū al-Muṣṭaliq while they were unaware' | cit: al-Bukhārī no. 2541 (al-Bughā 2403) | https://shamela.ws/book/735/4088
- **الكفر يتطلب قصد ونية الكفر** (2 items, 2 places) 
  - I0436 note 19 (aud-f4-intention) basis [letter-quote] tr: (none) | cit: (none) | (no link)
  - I2818 note 129 (ef-origin-intention) basis [letter-quote] tr: (none) | cit: (none) | (no link)
- **والحاصل أن من تكلم بكلمة الكفر هازلا أو لاعبا كفر عند الكل ولا اعتبار باعتقاده ... ومن تكل** (3 items, 3 places) TRANSLATIONS DIFFER
  - I0440 note 19 (aud-f4-intention) [quote] tr: 'in sum: whoever speaks a word of kufr joking or playing becomes a kāfir according to all, and his belief is n | cit: al-Baḥr al-rāʾiq 5/134 | https://shamela.ws/book/12227/1706
  - I0489 note 20 (es-09-takfir) [quote] tr: 'in sum, whoever speaks a word of kufr joking or playing is a kāfir according to all, and his belief is not co | cit: al-Baḥr al-rāʾiq 5/134 | https://shamela.ws/book/12227/1706
  - I2882 note 131 (aud-f4-slips-accurate) [quote] tr: 'whoever says it by mistake or under compulsion does not become a kāfir, according to all' | cit: al-Baḥr al-rāʾiq 5/134 | https://shamela.ws/book/12227/1706
- **إلا إذا صرح بإرادة موجب الكفر** (2 items, 2 places) 
  - I0493 note 20 (es-09-takfir) [quote] tr: (none) | cit: al-Baḥr 5/134 | https://shamela.ws/book/12227/1706
  - I2825 note 129 (ef-origin-intention) [quote] tr: 'unless he states that he meant what entails kufr' | cit: (none) | (no link)
- **أَفَلَا شَقَقْتَ عَنْ قَلْبِهِ حَتَّى تَعْلَمَ أَقَالَهَا أَمْ لَا** (2 items, 2 places) TRANSLATIONS DIFFER / CITATIONS PRINTED DIFFERENTLY
  - I0500 note 20 (es-09-takfir) [letter-quote] tr: 'did you cut his heart open to know whether he meant it?' | cit: Muslim no. 96 | https://shamela.ws/book/1727/238
  - I2794 note 127 (cmp-accurate-renderings) [letter-quote] tr: 'why did you not split open his heart [to see]?' | cit: (unlinked refs in same sentence) Q 2:190; Q 60:8; 9:29 | (no link)
- **عن يد وهم صاغرون** (2 items, 2 places) 
  - I0524 note 21 (es-10-christians) [letter-quote] tr: (none) | cit: (none) | (no link)
  - I3118 note 146 (cmp-s10-saghirun) basis [letter-quote] tr: (none) | cit: (none) | (no link)
- **لَأُخْرِجَنَّ الْيَهُودَ وَالنَّصَارَى مِنْ جَزِيرَةِ الْعَرَبِ. حَتَّى لَا أَدَعَ إلا مسل** (2 items, 2 places) TRANSLATIONS DIFFER / LINKS DIFFER / CITATIONS PRINTED DIFFERENTLY
  - I0533 note 21 (es-10-christians) [quote] tr: 'I will drive the Jews and Christians out of the Arabian Peninsula, until I leave none there but Muslims' | cit: Abū Dāwūd no. 3037 || also in sentence: Muslim no. 1767 | https://shamela.ws/book/117359/2532
  - I3008 note 141 (sira-christians-byzantines) [quote] tr: 'I will expel the Jews and the Christians from the Arabian Peninsula until I leave none but Muslims' | cit: Muslim 1767 | https://shamela.ws/book/1727/4534
- **ومن الناحية الشرعية هم مجوس** (2 items, 2 places) 
  - I0540 note 22 (aud-f9b-magians) basis [letter-quote] tr: (none) | cit: (none) | (no link)
  - I3175 note 150 (ef-origin-yazidi) basis [letter-quote] tr: (none) | cit: (none) | (no link)
- **وبالتالي هم أهل كتاب** (3 items, 2 places) 
  - I0541 note 22 (aud-f9b-magians) basis [letter-quote] tr: (none) | cit: (none) | (no link)
  - I0544 note 22 (aud-f9b-magians) [letter-quote] tr: 'therefore they are People of the Book' | cit: (none) | (no link)
  - I3193 note 151 (rd-q22-17-magians) basis [letter-quote] tr: (none) | cit: (none) | (no link)
- **وَهَذَا مُنْقَطِعٌ مَعَ ثِقَةِ رِجَالِهِ** (2 items, 2 places) TRANSLATIONS DIFFER / CITATIONS PRINTED DIFFERENTLY
  - I0551 note 22 (aud-f9b-magians) [quote] tr: 'this is broken, though its narrators are reliable' | cit: Fatḥ 6/261 | https://shamela.ws/book/1673/3455
  - I0607 note 23 (es-11-yazidis) [quote] tr: 'this is broken, though its men are trustworthy' | cit: Fatḥ al-bārī 6/261 | https://shamela.ws/book/1673/3455
- **وَلاَ عِبْرَةَ بِاتِّفَاقِ غَيْرِهِمْ مَهْمَا كَانَ مِقْدَارُ ثَقَافَتِهِمْ** (2 items, 2 places) 
  - I0619 note 24 (aud-f10-consensus) [quote] tr: 'the agreement of anyone else counts for nothing, however educated they are' | cit: al-Mawsūʿa al-fiqhiyya 2/48 | https://shamela.ws/book/11430/650
  - I4156 note 204 (cmp-s22-ijma-triple) [quote] tr: 'the agreement of anyone else counts for nothing, however educated they are' | cit: al-Mawsūʿa al-fiqhiyya 2/48 | https://shamela.ws/book/11430/650
- **لا يجوز الرق في الإسلام بعد انتهائه بالإجماع** (2 items, 2 places) 
  - I0624 note 24 (aud-f10-consensus) [letter-quote] tr: 'slavery is not permissible in Islam after its ending by consensus' | cit: (none) | (no link)
  - I0671 note 26 (es-12-slavery) basis [letter-quote] tr: (none) | cit: (none) | (no link)
- **ويجوز استرقاق الأسرى الكفار في الحروب التي تقع بين مسلمين وكفار في أي عصر، سواء كانوا يهود** (2 items, 2 places) TRANSLATIONS DIFFER / CITATIONS PRINTED DIFFERENTLY
  - I0645 note 25 (rec-onrecord-slavery) [quote] tr: "it is permissible to enslave unbelieving captives in wars between Muslims and unbelievers in any era, whether | cit: Fatāwā al-Lajna al-Dāʾima, first collection 16/575 | https://shamela.ws/book/8381/12555
  - I0674 note 26 (es-12-slavery) [quote] tr: 'it is permitted to enslave unbelieving captives in wars between Muslims and unbelievers, in any era' | cit: Fatāwā al-Lajna al-Dāʾima 16/575 | https://shamela.ws/book/8381/12555
- **فلا يجوز إنشاء استرقاق وابتداؤه** (2 items, 2 places) CITATIONS PRINTED DIFFERENTLY
  - I0648 note 25 (rec-onrecord-slavery) [quote] tr: "starting enslavement is not permitted" | cit: 16/573 | https://shamela.ws/book/8381/12550
  - I3367 note 159 (aud-modern-authorities) [quote] tr: "starting enslavement is not permitted" | cit: fatwa 515, 16/573 | https://shamela.ws/book/8381/12550
- **من بدل دينه فاقتلوه** (2 items, 2 places) CITATIONS PRINTED DIFFERENTLY
  - I0700 note 27 (aud-f7-scope-apostasy) [quote] tr: 'whoever changes his religion, kill him' | cit: Al-Bukhārī no. 3017 | https://shamela.ws/book/735/4843
  - I0723 note 28 (es-13-compulsion) [quote] tr: 'whoever changes his religion, kill him' | cit: al-Bukhārī no. 3017 | https://shamela.ws/book/735/4843
- **فَهُنَّ لَكُمْ حَلَالٌ إِذَا انْقَضَتْ عِدَّتُهُنَّ** (2 items, 2 places) TRANSLATIONS DIFFER
  - I0766 note 29 (es-14-women) [quote] tr: 'they are lawful to you once their waiting period is over' | cit: Muslim no. 1456 | https://shamela.ws/book/1727/3535
  - I3257 note 155 (aud-f10-no-scholar) [quote] tr: 'they are lawful to you when their waiting period is over' | cit: Muslim no. 1456 | https://shamela.ws/book/1727/3535
- **فيما يحسب أبو سلمة** (2 items, 2 places) 
  - I0844 note 32 (es-17-torture) [quote] tr: 'as far as Abū Salama recalls', 1729/7732 | cit: 1729/7732 | https://shamela.ws/book/1729/7732
  - I2507 note 111 (sira-regular-soldier) [quote] tr: 'as far as Abū Salama recalls', 1729/7732 | cit: 1729/7732 | https://shamela.ws/book/1729/7732
- **نبرأ إلى الله من حولنا وقوتنا** (2 items, 2 places) 
  - I0892 note 34 (rec-holds-evil) [letter-quote] tr: 'we disclaim before God our own might and power' | cit: (none) | (no link)
  - I0908 note 35 (es-19-evil-acts) [letter-quote] tr: 'we disclaim before God our own might and power' | cit: (none) | (no link)
- **الإرشاد إلى الأدب في الثناء على الله تعالى ومدحه بأن يضاف إليه محاسن الأمور دون مساويها** (2 items, 2 places) TRANSLATIONS DIFFER
  - I0895 note 34 (rec-holds-evil) [quote] tr: 'guidance to courtesy in praising God: good things are ascribed to him, not bad ones' | cit: Sharḥ Muslim 6/59 | https://shamela.ws/book/1711/1235
  - I0914 note 35 (es-19-evil-acts) [quote] tr: 'guidance to courtesy in praising God' | cit: Sharḥ Muslim 6/59 | https://shamela.ws/book/1711/1235
- **لا يضاف إليك على انفراده** (2 items, 2 places) 
  - I0896 note 34 (rec-holds-evil) [quote] tr: 'it is not ascribed to you on its own' | cit: Sharḥ Muslim 6/59 | https://shamela.ws/book/1711/1235
  - I0915 note 35 (es-19-evil-acts) [quote] tr: 'it is not ascribed to you on its own' | cit: Sharḥ Muslim 6/59 | https://shamela.ws/book/1711/1235
- **وقيل: لا بأس به، وهو المختار** (2 items, 2 places) CITATIONS PRINTED DIFFERENTLY
  - I0973 note 38 (es-20-graves) [quote] tr: 'it was said: there is no harm in it, and that is the chosen view' | cit: Durr (2/237) | https://shamela.ws/book/21613/893
  - I3853 note 188 (rd-graves-exemption) [quote] tr: 'it was said: there is no harm in it, and that is the chosen view' | cit: al-Durr al-mukhtār 2/237 | https://shamela.ws/book/21613/893
- **وأما البناء عليه فلم أر من اختار جوازه** (2 items, 2 places) 
  - I0974 note 38 (es-20-graves) [quote] tr: 'as for building on it, I have seen no one who chose to permit it' | cit: Durr (2/237) | https://shamela.ws/book/21613/893
  - I3856 note 188 (rd-graves-exemption) [quote] tr: 'as for building on it, I have seen no one who chose to permit it' | cit: (none) | (no link)
- **نص آية أو خبر صحيح لا يحتمل التأويل** (2 items, 2 places) TRANSLATIONS DIFFER / CITATIONS PRINTED DIFFERENTLY
  - I1032 note 41 (es-21-rebellion) [quote] tr: 'the text of a verse or a sound report that admits no interpretation' | cit: Fatḥ al-bārī 13/8 | https://shamela.ws/book/1673/7439
  - I3945 note 192 (cmp-s21-bawah) [quote] tr: "a verse or sound report that admits no other interpretation" | cit: Ibn Hajar, quoting al-Khattabi | https://shamela.ws/book/1673/7439
- **إِلَّا أَنْ تَرَوْا كُفْرًا بَوَاحًا، عِنْدَكُمْ مِنَ اللهِ فِيهِ بُرْهَانٌ** (2 items, 2 places) TRANSLATIONS DIFFER / LINKS DIFFER / CITATIONS PRINTED DIFFERENTLY
  - I1039 note 41 (es-21-rebellion) [quote] tr: 'unless you see open kufr for which you have proof from God' | cit: al-Bukhārī no. 7056 | https://shamela.ws/book/1681/10541
  - I3910 note 190 (aud-f5-kufr-bawah) [quote] tr: 'unless you see blatant kufr for which you have a proof from God' | cit: Al-Bukhārī no. 7056 | https://shamela.ws/book/735/10626
- **الخلافة الجديدة تتطلب إجماعا من المسلمين** (3 items, 3 places) 
  - I1048 note 42 (aud-f6-consensus) basis [letter-quote] tr: (none) | cit: (none) | (no link)
  - I1074 note 43 (rec-onrecord-caliphate) basis [letter-quote] tr: (none) | cit: (none) | (no link)
  - I4065 note 198 (ef-origin-consensus) basis [letter-quote] tr: (none) | cit: (none) | (no link)
- **مما يقطع به أن الإجماع ليس شرطا في عقد الإمامة بالإجماع** (2 items, 2 places) CITATIONS PRINTED DIFFERENTLY
  - I1055 note 42 (aud-f6-consensus) [quote] tr: 'it is certain, by consensus, that consensus is not a condition for contracting the imamate' | cit: Ghiyāth al-umam ¶82, p. 67 | https://shamela.ws/book/8323/64
  - I1096 note 44 (es-22-caliphate) [quote] tr: 'it is certain, by consensus, that consensus is not a condition for contracting the imamate' | cit: Ghiyāth al-umam ¶82 | https://shamela.ws/book/8323/64
- **ولا يشترط اتفاق أهل الحل والعقد في سائر البلاد والأصقاع، بل إذا وصل الخبر إلى أهل البلاد ا** (2 items, 2 places) TRANSLATIONS DIFFER / CITATIONS PRINTED DIFFERENTLY
  - I1079 note 43 (rec-onrecord-caliphate) [quote] tr: "agreement of those who loose and bind in all lands and regions is not required; when the news reaches distant | cit: al-ʿAzīz sharḥ al-Wajīz 11/73 | https://shamela.ws/book/13577/5720
  - I1095 note 44 (es-22-caliphate) [quote] tr: 'agreement of those who loose and bind in all lands and regions is not a condition' | cit: al-ʿAzīz 11/72-73 | https://shamela.ws/book/13577/5720
- **لا يجوز في الإسلام إعلان الخلافة بدون إجماع الأمة الإسلامية** (3 items, 3 places) 
  - I1047 note 42 (aud-f6-consensus) basis [letter-quote] tr: (none) | cit: (none) | (no link)
  - I1073 note 43 (rec-onrecord-caliphate) basis [letter-quote] tr: (none) | cit: (none) | (no link)
  - I1089 note 44 (es-22-caliphate) basis [letter-quote] tr: (none) | cit: (none) | (no link)
- **لَا تَنْعَقِدُ إلَّا بِجُمْهُورِ أَهْلِ الْعَقْدِ وَالْحَلِّ مِنْ كُلِّ بَلَدٍ؛ لِيَكُونَ ** (2 items, 2 places) TRANSLATIONS DIFFER
  - I1092 note 44 (es-22-caliphate) [quote] tr: 'it is contracted only by the majority of those who loose and bind from every land, so that consent to him is  | cit: al-Aḥkām al-sulṭāniyya p. 23 | https://shamela.ws/book/22881/16
  - I4068 note 198 (ef-origin-consensus) [quote] tr: 'the majority of those who loose and bind from every land, so that consent to him is general and submission to | cit: (none) | (no link)
- **ثَلَاثٌ لِلْمُهَاجِرِ بَعْدَ الصَّدَرِ** (2 items, 2 places) TRANSLATIONS DIFFER / LINKS DIFFER / CITATIONS PRINTED DIFFERENTLY
  - I1136 note 45 (es-23-homeland) [quote] tr: 'three days for the emigrant after the pilgrimage is over' | cit: al-Bukhārī no. 3933 || also in sentence: al-Bukhārī no. 4028 | https://shamela.ws/book/1681/5927
  - I4295 note 212 (rd-medina-emigrants) [quote] tr: 'three [days] for the emigrant after leaving [Minā]' | cit: no. 3933 (al-Bughā 3718) | https://shamela.ws/book/735/5978
- **لا هجرة بالضرورة بعد النبي ﷺ في الإسلام** (4 items, 3 places) 
  - I1144 note 46 (cmp-sum24-hijra) basis [letter-quote] tr: (none) | cit: (none) | (no link)
  - I1146 note 46 (cmp-sum24-hijra) [letter-quote] tr: 'after the Prophet, emigration is not necessarily an obligation in Islam' | cit: (none) | (no link)
  - I1157 note 47 (ef-origin-hijra) basis [letter-quote] tr: (none) | cit: (none) | (no link)
  - I1199 note 49 (es-24-emigration) basis [letter-quote] tr: (none) | cit: (none) | (no link)
- **وهذا في وقت كانت الهجرة فريضة وذلك قبل فتح مكة ... ثم انتسخ ذلك بعد الفتح** (2 items, 2 places) TRANSLATIONS DIFFER
  - I1163 note 47 (ef-origin-hijra) [quote] tr: 'this was when emigration was an obligation, before the conquest of Mecca ... then that was abrogated after th | cit: al-Mabsūṭ 10/6 | https://shamela.ws/book/5423/2011
  - I4346 note 214 (aud-f3-emigration) [quote] tr: 'then that was abrogated after the conquest' | cit: al-Mabsūṭ 10/6 | https://shamela.ws/book/5423/2011
- **واستثنى في معراج الدراية من نسخ وجوبها بعده ما إذا أسلم في دار الحرب فإنه تلزمه الهجرة إلى** (3 items, 3 places) TRANSLATIONS DIFFER / LINKS DIFFER / CITATIONS PRINTED DIFFERENTLY
  - I1165 note 47 (ef-origin-hijra) [quote] tr: 'he must emigrate to the abode of Islam' | cit: 42/181 || also in sentence: 42/185 ; al-Baḥr al-rāʾiq 1/368 | https://shamela.ws/book/11430/27781
  - I1205 note 49 (es-24-emigration) [quote] tr: 'in Miʿrāj al-dirāya he excepted from the abrogation of its obligation after [the conquest] the case of one wh | cit: al-Baḥr al-rāʾiq 1/368 | https://shamela.ws/book/12227/367
  - I4348 note 214 (aud-f3-emigration) [quote] tr: 'in Miʿrāj al-dirāya he excepted from the abrogation of its obligation after [the conquest] the case of one wh | cit: al-Baḥr al-rāʾiq 1/368 | https://shamela.ws/book/12227/367
- **وحكم الهجرة باق، لا ينقطع إلى يوم القيامة. في قول عامة أهل العلم** (2 items, 2 places) TRANSLATIONS DIFFER
  - I1207 note 49 (es-24-emigration) [quote] tr: 'the ruling of emigration remains until the Day of Resurrection, in the view of the generality of the people o | cit: al-Mughnī 9/294 | https://shamela.ws/book/8463/4208
  - I4340 note 214 (aud-f3-emigration) [quote] tr: 'the ruling of emigration remains and does not end until the Day of Resurrection, in the view of the generalit | cit: al-Mughnī 9/294 | https://shamela.ws/book/8463/4208
- **لَا هِجْرَةَ بَعْدَ الْفَتْحِ وَلَكِنْ جِهَادٌ وَنِيَّةٌ** (2 items, 2 places) 
  - I1216 note 49 (es-24-emigration) [letter-quote] tr: 'there is no emigration after the conquest, only jihad and intention' | cit: al-Bukhārī no. 2783 | https://shamela.ws/book/1681/4413
  - I4338 note 214 (aud-f3-emigration) basis [letter-quote] tr: (none) | cit: (none) | (no link)
- **لا تنقطع الهجرةُ حتى تنقطعَ التوبةُ** (2 items, 2 places) TRANSLATIONS DIFFER
  - I1217 note 49 (es-24-emigration) [quote] tr: 'emigration will not end until repentance ends', and repentance ends when the sun rises in the west | cit: Abū Dāwūd no. 2479 || also in sentence: Abū Dāwūd no. 2645 | https://shamela.ws/book/117359/2025
  - I4343 note 214 (aud-f3-emigration) [quote] tr: 'emigration does not end until repentance ends' | cit: (none) | (no link)
- **أنا بريء من كل مُسلم يقيم بين أظْهُرِ المشركين** (2 items, 2 places) 
  - I1218 note 49 (es-24-emigration) [quote] tr: 'I disown every Muslim who lives among the polytheists' | cit: Abū Dāwūd no. 2479 || also in sentence: Abū Dāwūd no. 2645 | https://shamela.ws/book/117359/2025
  - I4352 note 214 (aud-f3-emigration) [quote] tr: 'I disown every Muslim who lives among the polytheists' | cit: (none) | (no link)
- **وعبروا عن جملة ذلك بأن المفتي من يستقل بمعرفة أحكام الشريعة نصا واستنباطا** (2 items, 2 places) TRANSLATIONS DIFFER
  - I1419 note 62 (NEW-juwayni-mukhtar) [letter-quote] tr: 'they expressed all of that by saying: the mufti is one who independently knows the rulings of the Sharia by t | cit: al-Burhān 2/869 | https://archive.org/details/Pdf0881/page/n825/mode/1up
  - I1439 note 63 (aud-mufti-standard) [letter-quote] tr: 'they summarised all this' | cit: (none) | (no link)
- **فَإِنَّ التَّرَادُفَ فِي اللُّغَةِ قَلِيلٌ وَأَمَّا فِي أَلْفَاظِ الْقُرْآنِ فَإِمَّا نَاد** (3 items, 3 places) TRANSLATIONS DIFFER / CITATIONS PRINTED DIFFERENTLY
  - I0163 note 9 (es-02-arabic-mastery) [letter-quote] tr: 'either rare or non-existent', Majmūʿ al-fatāwā 13/341 | cit: Majmūʿ al-fatāwā 13/341 | https://shamela.ws/book/7289/6980
  - I1513 note 67 (cmp-s2-taraduf) [letter-quote] tr: "either rare or non-existent" | cit: (none) | (no link)
  - I1561 note 68 (cmp-s2-istikhlaf-lexicon) [letter-quote] tr: (none) | cit: Majmūʿ 13/341 | https://shamela.ws/book/7289/6980
- **فمضت السنة أن الرسل لا تقتل** (3 items, 3 places) TRANSLATIONS DIFFER / CITATIONS PRINTED DIFFERENTLY
  - I1760 note 81 (rd-envoy-sequel) basis [letter-quote] tr: (none) | cit: (none) | (no link)
  - I1820 note 83 (ref-ahmad-6-306-emissaries) [letter-quote] tr: 'so the Sunna was established that envoys are not killed' | cit: vol. 6, p. 306 | https://shamela.ws/book/25794/2791
  - I2795 note 127 (cmp-accurate-renderings) [letter-quote] tr: 'the Sunnah continues that emissaries are never killed' | cit: (unlinked refs in same sentence) Q 2:190; Q 60:8; 9:29 | (no link)
- **ولأن الحاجة تدعو إلى ذلك، فإننا لو قتلنا رسلهم، لقتلوا رسلنا، فتفوت مصلحة المراسلة** (2 items, 2 places) TRANSLATIONS DIFFER
  - I0298 note 15 (es-07-envoys-journalists) [quote] tr: 'if we killed their envoys, they would kill ours, and the benefit of exchanging messages would be lost' | cit: al-Mughnī 9/244 | https://shamela.ws/book/8463/4158
  - I1770 note 81 (rd-envoy-sequel) [quote] tr: 'and because there is a need for it: if we killed their envoys they would kill ours, and the benefit of exchan | cit: al-Mughnī 9/244 | https://shamela.ws/book/8463/4158
- **هو أن يقاتل المسلمون من يقاتلهم، ولا يقاتلوا أحداً لم يقاتلهم** (3 items, 2 places) 
  - I1829 note 84 (asb-2-190-omits) basis [letter-quote] tr: (none) | cit: (none) | (no link)
  - I2086 note 94 (ef-f-cause-harb) basis [letter-quote] tr: (none) | cit: (none) | (no link)
  - I2101 note 94 (ef-f-cause-harb) [letter-quote] tr: (none) | cit: Majmūʿ al-fatāwā 28/354 | https://shamela.ws/book/7289/13945
- **لا تقاتلوا إلا من قاتلكم** (3 items, 3 places) TRANSLATIONS DIFFER
  - I1846 note 84 (asb-2-190-omits) [quote] tr: 'fight only those who fight you' | cit: al-Ṭabarī 3/574 | https://shamela.ws/book/43/1710
  - I1997 note 90 (cmp-s8-fitna) [quote] tr: "do not fight except whoever fights you" | cit: al-Ṭabarī 3/574 | https://shamela.ws/book/43/1710
  - I2308 note 101 (asb-2-193-desist) [quote] tr: "do not fight except whoever fights you" | cit: al-Ṭabarī 3/574 | https://shamela.ws/book/43/1710
- **وَاجِبٌ وَإِنْ لَمْ يَبْدَءُونَا لِأَنَّ الْأَدِلَّةَ الْمُوجِبَةَ لَهُ لَمْ تُقَيِّدْ الْ** (2 items, 2 places) TRANSLATIONS DIFFER / CITATIONS PRINTED DIFFERENTLY
  - I2007 note 90 (cmp-s8-fitna) [quote] tr: '[fighting them] is obligatory even if they do not start the fighting' | cit: 5/441 | https://shamela.ws/book/21744/2501
  - I2094 note 94 (ef-f-cause-harb) [quote] tr: 'obligatory even if they do not start the fighting, because the proofs that make it obligatory did not make th | cit: Fatḥ al-qadīr 5/441 | https://shamela.ws/book/21744/2501
- **لأن القتال هو لمن يقاتلنا إذا أردنا إظهار دين الله** (4 items, 4 places) TRANSLATIONS DIFFER / CITATIONS PRINTED DIFFERENTLY
  - I0412 note 18 (es-08-defensive-jihad) [quote] tr: 'when we seek to make God's religion prevail' | cit: Majmūʿ al-fatāwā 28/354 | https://shamela.ws/book/7289/13945
  - I2100 note 94 (ef-f-cause-harb) [quote] tr: 'because fighting is for those who fight us when we seek to make God's religion prevail' | cit: Majmūʿ al-fatāwā 28/354 | https://shamela.ws/book/7289/13945
  - I2174 note 97 (ef-origin-defensive) [quote] tr: 'because fighting is for those who fight us when we seek to make God's religion prevail' | cit: Majmūʿ al-fatāwā 28/354 | https://shamela.ws/book/7289/13945
  - I2206 note 98 (aud-f1-ibn-taymiyya) [quote] tr: 'those who fight us' as the targets of a war waged 'when we seek to make God's religion prevail' | cit: 28/354 | https://shamela.ws/book/7289/13945
- **فكان الثوري يقول: القتال مع المشركين ليس بفرض، إلا أن تكون البداية منهم** (2 items, 2 places) TRANSLATIONS DIFFER
  - I1845 note 84 (asb-2-190-omits) [quote] tr: 'fighting the polytheists is not obligatory unless they start it' | cit: Sharḥ al-Siyar al-kabīr 1/187 | https://shamela.ws/book/5434/187
  - I2156 note 97 (ef-origin-defensive) [quote] tr: 'al-Thawrī [d. 161] used to say: fighting the polytheists is not obligatory unless they start it' | cit: Sharḥ al-Siyar al-kabīr 1/187 | https://shamela.ws/book/5434/187
- **فأبو حنيفة رأى أن الكفر مطلقا إنما يقاتل صاحبه لمحاربته فمن لا حراب فيه لا يقاتل ... وقد و** (2 items, 2 places) TRANSLATIONS DIFFER / CITATIONS PRINTED DIFFERENTLY
  - I2165 note 97 (ef-origin-defensive) [quote] tr: 'Abū Ḥanīfa held that any unbeliever is fought only for his waging war, so one in whom there is no ḥirāb is no | cit: Majmūʿ al-fatāwā 20/101-102 | https://shamela.ws/book/7289/9925
  - I2207 note 98 (aud-f1-ibn-taymiyya) [quote] tr: 's list of names: Abū Ḥanīfa, with Mālik and Aḥmad 'in one of his two views' | cit: Majmūʿ 20/101-102 | https://shamela.ws/book/7289/9925
- **فإن الفرض على أهل كل ناحية، قتال من وليهم من الأعداء دون الأبعد منهم** (2 items, 2 places) TRANSLATIONS DIFFER
  - I2236 note 99 (asb-arabia-only) [quote] tr: "the duty on the people of every region is to fight the enemies near them" | cit: al-Ṭabarī 14/574-575 | https://shamela.ws/book/43/8146
  - I2272 note 100 (cmp-s8d-harsh) [quote] tr: "the duty on the people of every region is to fight the enemies nearest them rather than those farther away" | cit: (none) | (no link)
- **أما بالنسبة لقتل الأسرى فهو حرام** (3 items, 3 places) 
  - I2406 note 107 (aud-f2-prisoners-forbidden) basis [letter-quote] tr: (none) | cit: (none) | (no link)
  - I2434 note 108 (ef-origin-prisoners) basis [letter-quote] tr: (none) | cit: (none) | (no link)
  - I2452 note 109 (rec-onrecord-captives) basis [letter-quote] tr: (none) | cit: (none) | (no link)
- **وقتل مجرم الحرب جائز بأمر الحاكم** (3 items, 2 places) 
  - I2407 note 107 (aud-f2-prisoners-forbidden) basis [letter-quote] tr: (none) | cit: (none) | (no link)
  - I2421 note 107 (aud-f2-prisoners-forbidden) [letter-quote] tr: 'the execution of war criminals ... if the ruler orders it' | cit: (none) | (no link)
  - I2498 note 111 (sira-regular-soldier) basis [letter-quote] tr: (none) | cit: (none) | (no link)
- **وقال آخرون: هي محكمة، وليست بمنسوخة. وقالوا: لا يجوز قتل الأسير، وإنما يجوز المن عليه والف** (2 items, 2 places) TRANSLATIONS DIFFER
  - I2417 note 107 (aud-f2-prisoners-forbidden) [quote] tr: 'they said: killing the captive is not permitted; only release or ransom is' | cit: Jāmiʿ al-bayān 21/185 | https://shamela.ws/book/7798/14244
  - I2440 note 108 (ef-origin-prisoners) [quote] tr: 'Others said: it is still in force, not abrogated. They said: killing the captive is not permitted; only relea | cit: Jāmiʿ al-bayān 21/185 | https://shamela.ws/book/7798/14244
- **فلإمام المسلمين الحكم فيمن أسر منهم بالمن، أو الفداء، أو القتل، أو الاسترقاق** (2 items, 2 places) TRANSLATIONS DIFFER
  - I0647 note 25 (rec-onrecord-slavery) [quote] tr: "release, ransom, killing or enslavement" | cit: 16/573 | https://shamela.ws/book/8381/12550
  - I2458 note 109 (rec-onrecord-captives) [quote] tr: "the Muslims' imam rules on their captives by release, ransom, killing or enslavement" | cit: (none) | (no link)
- **فافعل ذلك بالأسرى كلهم** (2 items, 2 places) 
  - I2569 note 113 (rd-qatada-captives) [quote] tr: 'do that with all the captives' | cit: al-Istīʿāb 2/811–812 | https://shamela.ws/book/12288/813
  - I2701 note 121 (cq-B6-istiab-812) [quote] tr: 'do that with all the captives' | cit: al-Istīʿāb 2/811–812 | https://shamela.ws/book/12288/813
- **في الأسرى هي سنة فتح مكة وهي العفو** (2 items, 2 places) 
  - I2595 note 115 (aud-f2-amnesty) basis [letter-quote] tr: (none) | cit: (none) | (no link)
  - I2627 note 116 (sira-mecca-amnesty) basis [letter-quote] tr: (none) | cit: (none) | (no link)
- **بَاب جَوَازِ قَتْلِ النِّسَاءِ وَالصِّبْيَانِ فِي الْبَيَاتِ مِنْ غَيْرِ تَعَمُّدٍ** (2 items, 2 places) TRANSLATIONS DIFFER / CITATIONS PRINTED DIFFERENTLY
  - I2678 note 119 (cmp-s8d-dharari) [quote] tr: 'chapter: it is permitted to kill women and children in a night raid without aiming at them' | cit: Sharḥ Muslim 12/49 | https://shamela.ws/book/1711/2617
  - I2691 note 120 (cmp-s8d-accident) [quote] tr: "the permissibility of killing women and children in a night raid without intent" | cit: Al-Nawawi | https://shamela.ws/book/1711/2617
- **هم من آبائهم أي لا بأس بذلك لأن أحكام آبائهم جارية عليهم** (2 items, 2 places) TRANSLATIONS DIFFER / CITATIONS PRINTED DIFFERENTLY
  - I2679 note 119 (cmp-s8d-dharari) [quote] tr: 'they are of their fathers, that is, there is no harm in it' | cit: Sharḥ Muslim 12/49 | https://shamela.ws/book/1711/2617
  - I2692 note 120 (cmp-s8d-accident) [quote] tr: "they are of their fathers, i.e. there is no harm in it, since their fathers' rulings apply to them" | cit: Al-Nawawi | https://shamela.ws/book/1711/2617
- **قال بعض أصحابنا لا يكفر لأن الكفر يتعلق بالضمير ولم يعقد الضمير على الكفر وقال بعضهم يكفر ** (4 items, 2 places) TRANSLATIONS DIFFER / LINKS DIFFER / CITATIONS PRINTED DIFFERENTLY
  - I0447 note 19 (aud-f4-intention) [quote] tr: 'some of our school said he does not become an unbeliever, because unbelief is a matter of the heart' | cit: 4/224 | https://shamela.ws/book/21613/2355
  - I0448 note 19 (aud-f4-intention) [quote] tr: 'others said he does, and that is the sound view in my judgement, because he made light of his religion' | cit: 4/224 | https://shamela.ws/book/21613/2355
  - I2822 note 129 (ef-origin-intention) [quote] tr: 'some of our colleagues said he does not become a kāfir, because kufr belongs to the inner conscience' | cit: al-Baḥr al-rāʾiq 5/134 | https://shamela.ws/book/12227/1706
  - I2833 note 129 (ef-origin-intention) [quote] tr: 'some of our colleagues said he does not become a kāfir, because kufr belongs to the conscience ... others sai | cit: al-Baḥr al-rāʾiq 5/134 | https://shamela.ws/book/12227/1706
- **فهذا كافر وإن نطق بالشهادتين وصلى وصام** (2 items, 2 places) CITATIONS PRINTED DIFFERENTLY
  - I2861 note 130 (rec-onrecord-takfir) [quote] tr: "is an unbeliever, even if he pronounced the two testimonies, prayed and fasted" | cit: 2/69 to 70 | https://shamela.ws/book/8381/1145
  - I3927 note 191 (rec-onrecord-rebellion) [quote] tr: "is an unbeliever, even if he pronounced the two testimonies, prayed and fasted" | cit: Fatāwā al-Lajna al-Dāʾima 2/69 to 70 | https://shamela.ws/book/8381/1145
- **ولا يجوز أن يُفسَّر مقتضى عمل بتفسير غير صاحب هذا العمل إذا كان عملاً عليه اختلاف بين المس** (3 items, 2 places) 
  - I2896 note 132 (cmp-s9c-deeds) basis [letter-quote] tr: (none) | cit: (none) | (no link)
  - I2898 note 132 (cmp-s9c-deeds) [letter-quote] tr: (none) | cit: (none) | (no link)
  - I2907 note 133 (late-origin-interpret-deeds) basis [letter-quote] tr: (none) | cit: (none) | (no link)
- **ولا يجوز تكفير من يشكك في كفر الآخرين أو من لا يكفرهم** (3 items, 2 places) 
  - I2848 note 130 (rec-onrecord-takfir) basis [letter-quote] tr: (none) | cit: (none) | (no link)
  - I2932 note 135 (cmp-s9c-doubt) basis [letter-quote] tr: (none) | cit: (none) | (no link)
  - I2934 note 135 (cmp-s9c-doubt) [letter-quote] tr: 'it is not permissible to declare a kāfir someone who casts doubt on others' | cit: (none) | (no link)
- **ولا نجدِّد ما خرب من كنائسنا ... ولا نرغِّب في دينِنا ولا ندعو إليه أحدًا ... وأن لا نمنع ** (2 items, 2 places) TRANSLATIONS DIFFER / LINKS DIFFER
  - I1698 note 76 (sira-coercion-pressure) [quote] tr: 'nor make our religion attractive or call anyone to it ... nor prevent any of our relatives who wish to enter  | cit: Aḥkām ahl al-dhimma 2/272–274 | https://shamela.ws/book/218/918
  - I3018 note 142 (sira-pact-of-umar) [quote] tr: "nor repair those of our churches that have fallen into ruin ... nor make our religion attractive or call anyo | cit: Aḥkām ahl al-dhimma 2/272–274 | https://shamela.ws/book/218/917
- **فَصَالَحَهُمْ عُمَرُ بْنُ الْخَطَّابِ، عَلَى أَنْ أَضْعَفَ عَلَيْهِمُ الصَّدَقَةَ، وَاشْتَ** (2 items, 2 places) TRANSLATIONS DIFFER
  - I1699 note 76 (sira-coercion-pressure) [quote] tr: 'he stipulated that they not baptise their children as Christians' | cit: al-Amwāl no. 71 | https://shamela.ws/book/12999/69
  - I3159 note 148 (sira-taghlib-sadaqa) [quote] tr: 'ʿUmar made terms with them on condition that he would double the ṣadaqa on them, and he stipulated that they  | cit: al-Amwāl no. 71 | https://shamela.ws/book/12999/69
- **فلا تقبل منهم الجزية، ولا يقبل منهم سوى الإسلام. هذا ظاهر المذهب وهو مذهب الشافعي** (2 items, 2 places) TRANSLATIONS DIFFER
  - I0609 note 23 (es-11-yazidis) [quote] tr: 'no jizya is accepted from them, and nothing but Islam' | cit: al-Mughnī 9/212 | https://shamela.ws/book/8463/4126
  - I3227 note 154 (aud-f9c-maliki-only) [quote] tr: 'jizya is not accepted from them, and nothing but Islam is accepted from them. This is the apparent position o | cit: al-Mughnī 9/212 | https://shamela.ws/book/8463/4126
- **من أهداف الإسلام التي لا ينكرها أحد من العلماء القضاء على الرق** (2 items, 2 places) 
  - I3252 note 155 (aud-f10-no-scholar) basis [letter-quote] tr: (none) | cit: (none) | (no link)
  - I3289 note 156 (ef-origin-slavery) basis [letter-quote] tr: (none) | cit: (none) | (no link)
- **أنه أعتق كل عبد وأمّة كان في مُلكه أو أعطي له** (3 items, 2 places) 
  - I3319 note 157 (sira-freed-all-slaves) basis [letter-quote] tr: (none) | cit: (none) | (no link)
  - I3377 note 160 (cmp-s12-freed-all) basis [letter-quote] tr: (none) | cit: (none) | (no link)
  - I3380 note 160 (cmp-s12-freed-all) [letter-quote] tr: (none) | cit: (none) | (no link)
- **صدوق يخطئ كثيرا وكان شيعيا مدلسا** (2 items, 2 places) TRANSLATIONS DIFFER
  - I3468 note 164 (aud-f7-dating) [quote] tr: 'truthful, makes many mistakes; a Shīʿī and a mudallis' | cit: Taqrīb no. 4616 | https://shamela.ws/book/8609/319
  - I3516 note 165 (late-origin-2-256) [quote] tr: 'truthful, makes many mistakes; he was a Shīʿī and a mudallis' | cit: Taqrīb no. 4616 | https://shamela.ws/book/8609/319
- **فلما أجليت بنو النضير كان فيهم من أبناء الأنصار، فقالوا: لا ندع أبناءنا! فأنزل الله تعالى ** (3 items, 2 places) TRANSLATIONS DIFFER / LINKS DIFFER / CITATIONS PRINTED DIFFERENTLY
  - I3465 note 164 (aud-f7-dating) [quote] tr: 'when the Banū al-Naḍīr were expelled' | cit: Jāmiʿ al-bayān 5/407–408 | https://shamela.ws/book/43/2715
  - I3474 note 164 (aud-f7-dating) [quote] tr: "when Banū al-Naḍīr were expelled, there were sons of the Anṣār among them, and they said: We will not leave o | cit: al-Ṭabarī no. 5812, 5/408 | https://shamela.ws/book/43/2715
  - I3534 note 165 (late-origin-2-256) [quote] tr: 'when Banū al-Naḍīr were expelled, there were sons of the Anṣār among them' | cit: Abū Dāwūd 2682 | https://shamela.ws/book/117359/2206
- **لا إكراه في الدين قد تبين الرشد من الغي، قال: وذلك لما دخل الناس في الإسلام، وأعطى أهل الك** (2 items, 2 places) TRANSLATIONS DIFFER / CITATIONS PRINTED DIFFERENTLY
  - I3467 note 164 (aud-f7-dating) [quote] tr: 'that was when the people had entered Islam and the People of the Book had paid the jizya' | cit: 5/414 | https://shamela.ws/book/43/2721
  - I3515 note 165 (late-origin-2-256) [quote] tr: 'There is no compulsion in religion ... he said: that was when the people had entered Islam and the People of  | cit: Jāmiʿ al-bayān 5/414 | https://shamela.ws/book/43/2721
- **ولا جائز أن تكون هذه الآية قد نزلت قبل ابتداء القتال كله، فالظاهر أن هذه الآية نزلت بعد فت** (3 items, 2 places) 
  - I3463 note 164 (aud-f7-dating) basis [letter-quote] tr: (none) | cit: (none) | (no link)
  - I3510 note 165 (late-origin-2-256) basis [letter-quote] tr: (none) | cit: (none) | (no link)
  - I3523 note 165 (late-origin-2-256) [quote] tr: 'it cannot be that this verse came down before fighting began at all, so the apparent conclusion is that it ca | cit: al-Taḥrīr wa-l-tanwīr 3/26 | https://shamela.ws/book/9776/1282
- **هذا ما يظهر لنا** (2 items, 2 places) TRANSLATIONS DIFFER
  - I3538 note 165 (late-origin-2-256) [quote] tr: 'this is what appears to us' | cit: 3/27 | https://shamela.ws/book/9776/1283
  - I5225 app-ibnashur prose [quote] tr: 'what appears to us', 3/27 | cit: 3/27 | https://shamela.ws/book/9776/1283
- **أبطل الله القتال على الدين وأبقى القتال على توسيع سلطانه** (2 items, 2 places) TRANSLATIONS DIFFER
  - I3547 note 165 (late-origin-2-256) [quote] tr: 'God annulled fighting for religion and kept fighting to expand His dominion' | cit: 3/26 | https://shamela.ws/book/9776/1282
  - I5217 app-ibnashur prose [quote] tr: 'God abolished fighting over religion and kept fighting to extend its dominion' | cit: 3/26 | https://shamela.ws/book/9776/1282
- **البكر البالغة، له إجبارها أيضا. على الصحيح من المذهب مطلقا ... وعليه جماهير الأصحاب** (2 items, 2 places) TRANSLATIONS DIFFER
  - I0754 note 29 (es-14-women) [quote] tr: 'the adult virgin: he may compel her too, on the sound view of the school' | cit: al-Inṣāf 8/55 | https://shamela.ws/book/21609/3598
  - I3625 note 170 (rd-forced-marriage) [quote] tr: 'the adult virgin: he may compel her too, according to the sound view of the school, without qualification ... | cit: al-Inṣāf 8/55 | https://shamela.ws/book/21609/3598
- **لَهُ ذَلِكَ. وَهُوَ قَوْلُ مَالِكٍ، وَالشَّافِعِيِّ ... لَا يَسْتَوْفِي إلَّا بِالسَّيْفِ ** (2 items, 2 places) 
  - I0837 note 32 (es-17-torture) [quote] tr: 'this is the view of Mālik and al-Shāfiʿī' | cit: al-Mughnī 8/304 | https://shamela.ws/book/8463/3680
  - I3763 note 180 (cmp-s17-knives) [quote] tr: (none) | cit: al-Mughnī 8/304 | https://shamela.ws/book/8463/3680
- **فاستنان بفارس والروم؟! لا تحمل إلي رأس** (2 items, 2 places) TRANSLATIONS DIFFER / LINKS DIFFER / CITATIONS PRINTED DIFFERENTLY
  - I0869 note 33 (es-18-mutilation) [quote] tr: 'let no head be carried to me' | cit: al-Mughnī 8/304 | https://shamela.ws/book/8463/3680
  - I3789 note 183 (rd-heads-displayed) [quote] tr: 'following the custom of Persia and Byzantium?! Do not carry a head to me' | cit: al-Awsaṭ 6/408 | https://shamela.ws/book/1568/2803
- **فلم تقتلوا المشركين، أيها المؤمنون، أنتم، ولكن الله قتلهم ... ففي ذلك أدلُّ الدليل على فسا** (2 items, 2 places) TRANSLATIONS DIFFER / LINKS DIFFER / CITATIONS PRINTED DIFFERENTLY
  - I0910 note 35 (es-19-evil-acts) [quote] tr: 'the clearest proof that those who deny God any part in making the acts of his creatures are wrong' | cit: Sharḥ Muslim 1/154 || also in sentence: 13/441 | https://shamela.ws/book/1711/154
  - I3807 note 184 (rd-q7-28) [quote] tr: 'you did not kill the polytheists, believers, but God killed them ... this is the clearest proof against those | cit: 13/441 | https://shamela.ws/book/43/7436
- **لولا ذلك أبرز قبره، غير أنه خشي، أو خشي، أن يتخذ مسجدا** (2 items, 2 places) TRANSLATIONS DIFFER / LINKS DIFFER / CITATIONS PRINTED DIFFERENTLY
  - I0982 note 38 (es-20-graves) [quote] tr: 'he feared, or it was feared, that it would be made a place of worship' | cit: al-Bukhārī no. 435 || also in sentence: al-Bukhārī no. 1390 | https://shamela.ws/book/1681/734
  - I3869 note 189 (aud-f11-burial) [quote] tr: "were it not for that, his grave would have been made prominent, but he feared, or it was feared, that it woul | cit: al-Bukhārī no. 1390 | https://shamela.ws/book/735/2254
- **أي بكفر اعترف هو به صراحة مما انعقد إجماع المسلمين على التكفير به** (4 items, 3 places) 
  - I3907 note 190 (aud-f5-kufr-bawah) basis [letter-quote] tr: (none) | cit: (none) | (no link)
  - I3919 note 191 (rec-onrecord-rebellion) basis [letter-quote] tr: (none) | cit: (none) | (no link)
  - I3938 note 192 (cmp-s21-bawah) basis [letter-quote] tr: (none) | cit: (none) | (no link)
  - I3940 note 192 (cmp-s21-bawah) [letter-quote] tr: (none) | cit: (none) | (no link)
- **إنما كانت بيعة أبي بكر فلتة وتمت، ألا وإنها قد كانت كذلك** (2 items, 2 places) TRANSLATIONS DIFFER / LINKS DIFFER / CITATIONS PRINTED DIFFERENTLY
  - I1105 note 44 (es-22-caliphate) [quote] tr: 'it was indeed so', though God warded off its harm | cit: al-Bukhārī no. 6830 | https://shamela.ws/book/1681/10202
  - I4088 note 199 (aud-f6-umar-sermon) [quote] tr: 'the pledge to Abū Bakr was nothing but a falta, and it went through. It was indeed that' | cit: Al-Bukhārī no. 6830 | https://shamela.ws/book/735/10283
- **فمن بايع رجلاً على غير مشورة من المسلمين فلا يُتابَع هو ولا الذي بايعه تغرّةَ أن يُقتلا** (3 items, 2 places) 
  - I4086 note 199 (aud-f6-umar-sermon) basis [letter-quote] tr: (none) | cit: (none) | (no link)
  - I4100 note 200 (cmp-s22-umar-taghirra) basis [letter-quote] tr: (none) | cit: (none) | (no link)
  - I4102 note 200 (cmp-s22-umar-taghirra) [letter-quote] tr: "whoever pledges allegiance to a man without consulting the Muslims: neither he nor the one he pledged to is t | cit: (none) | (no link)
- **لم يصر إماما بذلك، وإنما صار إماما بمبايعة جمهور الصحابة، الذين هم أهل القدرة والشوكة** (2 items, 2 places) TRANSLATIONS DIFFER / LINKS DIFFER / CITATIONS PRINTED DIFFERENTLY
  - I4075 note 198 (ef-origin-consensus) [quote] tr: 'who were the people of power and force' | cit: 8/6172 | https://shamela.ws/book/384/5983
  - I4125 note 202 (rec-holds-caliphate) [quote] tr: "he would not have become imam by that; he became imam by the pledge of the majority of the Companions, who we | cit: Minhāj al-sunna 1/529 to 530 | https://shamela.ws/book/927/528
- **فَقَالَتْ طَائِفَةٌ: لَا تَنْعَقِدُ إلَّا بِجُمْهُورِ أَهْلِ الْعَقْدِ وَالْحَلِّ مِنْ كُل** (3 items, 3 places) TRANSLATIONS DIFFER
  - I1093 note 44 (es-22-caliphate) [quote] tr: 'this view is refuted by the pledge to Abū Bakr' | cit: al-Aḥkām al-sulṭāniyya p. 23 | https://shamela.ws/book/22881/16
  - I4070 note 198 (ef-origin-consensus) [quote] tr: 'this view is refuted by the pledge to Abū Bakr' | cit: al-Aḥkām al-sulṭāniyya p. 23 | https://shamela.ws/book/22881/16
  - I4162 note 204 (cmp-s22-ijma-triple) [quote] tr: 'one group said the imamate is contracted only by most of those who bind and loose in every land ...; this vie | cit: al-Aḥkām al-sulṭāniyya p. 23 | https://shamela.ws/book/22881/16
- **حديث: حب الوطن من الإيمان، لم أقف عليه، ومعناه صحيح** (5 items, 3 places) TRANSLATIONS DIFFER / LINKS DIFFER / CITATIONS PRINTED DIFFERENTLY
  - I1125 note 45 (es-23-homeland) [quote] tr: 'I have not come across it; its meaning is sound' | cit: al-Maqāṣid al-ḥasana 2/404 | https://shamela.ws/book/1266/1008
  - I4194 note 207 (cmp-s23-watan) basis [letter-quote] tr: (none) | cit: (none) | (no link)
  - I4196 note 207 (cmp-s23-watan) [letter-quote] tr: (none) | cit: (none) | (no link)
  - I4201 note 207 (cmp-s23-watan) [quote] tr: '"Love of the homeland is part of faith": I have not found it; its meaning is sound' | cit: Al-Sakhāwī | https://shamela.ws/book/1266/1008
  - I4235 note 208 (rec-onrecord-watan) [letter-quote] tr: (none) | cit: al-Silsila al-ḍaʿīfa 1/110 | https://shamela.ws/book/36190/1581
- **ثم الأظهر في معنى الحديث إن صح مبناه أن يحمل على أن المراد بالوطن الجنة** (2 items, 2 places) TRANSLATIONS DIFFER / LINKS DIFFER / CITATIONS PRINTED DIFFERENTLY
  - I4212 note 207 (cmp-s23-watan) [quote] tr: 'the most apparent sense, if its wording is sound, is that the homeland meant is Paradise' | cit: Kashf al-khafāʾ no. 1102, 1/398–399 | https://shamela.ws/book/9576/416
  - I4264 note 210 (rd-q4-66-hypocrites) [quote] tr: 'the most apparent meaning, if its wording is sound, is that the homeland meant is Paradise' | cit: p. 181 | https://shamela.ws/book/6056/181
- **فصح بهذا أن من لحق بدار الكفر والحرب مختارا محاربا لمن يليه من المسلمين، فهو بهذا الفعل مر** (2 items, 2 places) TRANSLATIONS DIFFER
  - I4179 note 206 (corr-s23-citizenship) [quote] tr: 'whoever goes over to the land of unbelief and war by choice, fighting the Muslims near him, is by that act an | cit: al-Muḥallā 12/125 | https://shamela.ws/book/767/5036
  - I4353 note 214 (aud-f3-emigration) [quote] tr: 'so it is established that whoever joins the abode of unbelief and war by choice, making war on the Muslims ne | cit: (none) | (no link)
- **فإن لم يكن جامعا للشرائط بأن كان فاسقا، أو جاهلا، فوجهان، أصحهما: انعقادها** (2 items, 2 places) TRANSLATIONS DIFFER / CITATIONS PRINTED DIFFERENTLY
  - I0023 note 1 (sig-baghdadi-doctorate) [quote] tr: 'does not meet the conditions, being a sinner or ignorant, there are two views, the soundest of which is that  | cit: Rawḍat al-ṭālibīn 10/46 | https://shamela.ws/book/499/3975
  - I4628 app-ranking prose [quote] tr: 'if he does not meet the conditions, because he is a grave sinner or ignorant, there are two views, the sounde | cit: Rawḍa 10/46 | https://shamela.ws/book/499/3975
- **لا يجوز الحكم الشرعي في الإسلام دون إتقان اللغة العربية** (3 items, 3 places) 
  - I0126 note 8 (r4-sum2-arabic-mastery) basis [letter-quote] tr: (none) | cit: (none) | (no link)
  - I0154 note 9 (es-02-arabic-mastery) basis [letter-quote] tr: (none) | cit: (none) | (no link)
  - I4850 app-arabic prose [letter-quote] tr: 'issuing a legal ruling is not permitted in Islam without mastery of the Arabic language' | cit: (none) | (no link)

98 recurring Arabic quotations; 63 of them differ in translation, link or printed citation across places.

### 10. Recurring English-only quotations across notes (13)

- "a student of Islam": I0132 note 8 (r4-sum2-arabic-mastery); I4530 note 226 (sig-ar-honorific-lay-heads)
- "are fought until they become Muslim": I0330 note 16 (aud-f1-defensive-schools); I0699 note 27 (aud-f7-scope-apostasy)
- "whether the insulter believes it is forbidden, or holds it permissible, or is heedless of his belief": I0455 note 19 (aud-f4-intention); I2971 note 138 (aud-p20-dhahabi)
- "Al-Baghdadi by the same books": I1059 note 42 (aud-f6-consensus); I4136 note 202 (rec-holds-caliphate)
- "love of the homeland is from faith": I1121 note 45 (es-23-homeland); I5075 app-origins prose
- "the generality of the people of knowledge": I1151 note 46 (cmp-sum24-hijra); I1278 note 54 (aud-majority-claim)
- "Go, you are free": I1359 note 59 (aud-f13a-sword-grading); I2630 note 116 (sira-mecca-amnesty); I3793 note 183 (rd-heads-displayed)
- "fight only those who fight you": I1830 note 84 (asb-2-190-omits); I5077 app-origins prose
- "when we seek to make God's religion prevail": I2102 note 94 (ef-f-cause-harb); I5059 app-origins prose
- "in one of his two views": I2166 note 97 (ef-origin-defensive); I5057 app-origins prose
- "two kinds of jizya": I3119 note 146 (cmp-s10-saghirun); I5073 app-origins prose
- "even though he sins by doing it": I4133 note 202 (rec-holds-caliphate); I4629 app-ranking prose
- "love of the homeland is part of faith": I4220 note 207 (cmp-s23-watan); I4257 note 210 (rd-q4-66-hypocrites)

### 11. Same Shamela page printed as different vol/page
Same URL, printed vol/page numbers differ (may be a range or another edition; may be a wrong page):

- https://shamela.ws/book/11620/258: `Iqtiḍāʾ al-ṣirāṭ al-mustaqīm 1/269–270` (I1353); `Iqtiḍāʾ 1/268–269` (I1364)
- https://shamela.ws/book/12304/569: `al-Manār 2/168-173` (I1847); `Tafsīr 2/205` (I2161); `Tafsīr al-Manār 2/168-173` (I5130)
- https://shamela.ws/book/12304/574: `al-Manār 2/172-173` (I2179); `al-Manār 2/173` (I3146); `al-Manār 2/173` (I5139)
- https://shamela.ws/book/13577/5720: `al-ʿAzīz sharḥ al-Wajīz 11/73` (I1079); `al-ʿAzīz 11/72-73` (I1095)
- https://shamela.ws/book/20855/7019: `al-Jāmiʿ 19/129` (I2553); `al-Qurṭubī 19/129` (I2702); `Ibn 'Abd al-Barr, al-Isti'ab 2/812; al-Qurtubi 19/` (I5303)
- https://shamela.ws/book/21713/1948: `Zād al-maʿād 5/60` (I2485); `Zād al-maʿād 5/59-61` (I3309); `Zād al-maʿād 5/59-61` (I3310); `Zād al-maʿād 5/60` (I5177)
- https://shamela.ws/book/21713/1971: `5/82-83` (I0351); `5/82-83` (I0352); `Zād al-maʿād 5/83` (I3520)
- https://shamela.ws/book/23833/978: `Ibn Hishām 2/240-241` (I2487); `al-Sīra 2/241` (I2539)
- https://shamela.ws/book/25794/2791: `6/306, no. 3761` (I1763); `vol. 6, p. 306` (I1820); `1/396` (I1821); `1/396` (I4323); `Ahmad, Musnad 6/306` (I5400)
- https://shamela.ws/book/36190/1581: `Jāmiʿ turāth al-Albānī 4/17` (I1120); `al-Ḍaʿīfa 1/110` (I1126); `al-Silsila al-ḍaʿīfa 1/110` (I4235); `al-Silsila al-ḍaʿīfa 1/110` (I4236); `al-Silsila al-ḍaʿīfa 1/110` (I4237); `al-Silsila al-ḍaʿīfa 1/110` (I4238)
- https://shamela.ws/book/43/13562: `al-Ṭabarī, 23/323` (I3029); `al-Ṭabarī, 23/323` (I3030); `al-Ṭabarī, 23/323` (I3031); `al-Ṭabarī 23/322-323` (I3034)
- https://shamela.ws/book/43/2715: `Jāmiʿ al-bayān 5/407–408` (I3465); `al-Ṭabarī no. 5812, 5/408` (I3474)
- https://shamela.ws/book/43/5401: `Jāmiʿ al-bayān 10/135` (I3047); `Jāmiʿ al-bayān 10/135` (I3052); `Shākir 10/135` (I5151); `al-Tabari, Tafsir 6/157` (I5434)
- https://shamela.ws/book/43/7051: `Shākir ed. 13/45` (I1562); `al-Tabari, Tafsir 9/28 (Q 7:129)` (I5429)
- https://shamela.ws/book/8381/12550: `16/573` (I0646); `16/573` (I0647); `16/573` (I0648); `Fatāwā al-Lajna al-Dāʾima, first collection 16/572` (I2454); `fatwa 515, 16/573` (I3367)

(15 URLs)

Same work + vol/page printed, but linked to different URLs:

- Aḥkām ahl al-dhimma 2/272: https://shamela.ws/book/218/918 (I1698); https://shamela.ws/book/218/917 (I3018); https://shamela.ws/book/218/917 (I3019)
- Minhāj al-sunna 1/529: https://shamela.ws/book/927/527 (I4072); https://shamela.ws/book/927/528 (I4125); https://shamela.ws/book/927/528 (I4126)
- Nayl al-awṭār 13/269: https://shamela.ws/book/1218/6414 (I0810); https://shamela.ws/book/1218/6413 (I3736); https://shamela.ws/book/1218/6413 (I3737); https://shamela.ws/book/1218/6413 (I3738)

(3 cases)

### 12. Other things noticed while reading (flags only)
- **Three notes appear out of numeric order on the page** (number comes from the first highlight in either language, placement from the first English highlight): note 7 (rd-mustasfa) is printed under §1 after note 59; note 40 (late-onrecord-s21-syria) under §21 after note 189; note 205 (aud-p22-refs) under §24 after note 213. Items keep page (DOM) order, so these sit in chunks B, E and F.
- **Count of identified signatories differs**: section verdict "signatories" (I-item `section-verdict:signatories`) says "Only 7 of the 113 identified"; note 4 (cmp-sum1-ijtihad), note 225 (sig-ranking-overview) and the app-ranking prose say 115 identified (and 11 unidentified, 115 + 11 = 126). Score bands 7 + 26 + 40 + 42 = 115.
- **Two editions for one al-Burhān passage** in note 63 (aud-mufti-standard): body cites al-Burhān (ʿIlmiyya) 2/177 no. 1173 with a Shamela link; Sources list also has "al-Burhān 2/870 (al-Dīb ed.)". Same passage, two editions; reader sees both.
- **Speaker structure inside one sentence**: note 63 cites "al-Juwaynī, al-Burhān 2/177 ... also quoted in al-Abyārī's commentary (4/217)", then quotes al-Abyārī rejecting it with the 4/217 link; the heuristic speaker column puts al-Abyārī on the first quote. Typical of quotes where X is quoted inside Y's book (see §8).
- **Ibn ʿAbd al-Barr via al-Qurṭubī and via Ibn Ḥajar** (note aud-f9b-magians): quotes of Ibn ʿAbd al-Barr are given from al-Qurṭubī 8/111, al-Tamhīd 2/119 and Fatḥ 6/261 in one note; sources list has both linked and unlinked forms of the same refs (and raw HTML).
- Sources lists often repeat a reference twice: once as plain text with a book-home Shamela URL (e.g. `shamela.ws/book/20855`) and once as raw `<a href>` HTML to the exact page. See §1 and §2.
- Notes whose highlights say "Arabic in the verdict basis line": the basis line (wrong_in.json) quotes the letter's Arabic; these are letter-quote/arabic-term items located `note N (...) basis`.
- The app-citations table (151 rows) states its own totals in the heading; each row is one citation item carrying the page's verdict ("correct/wrong/not reached") in `used_for`.
