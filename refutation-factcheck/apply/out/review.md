# Independent review of the applied changes (21 Dec 2026)

## Scope
- **Sample: 96 items.**
  - All 21 severity-3 C-ids.
  - 10 random notes from each of slices 1-6, with one approved change checked in each (60).
  - 10 changes to the glossary and appendices (ranking, critics, origins).
  - The 5 new notes: mp-s21-takfir-rule, mp-s22-dilemma, mp-s9-zakat-war, mp-s22-99-percent and mp-intro-other-media.
- **Each sampled change** was compared old against new and against approved.json, plus the logs. The Arabic quotes and URLs in each approved text were checked for presence in the new note.
- **Quote links:** 396 new or changed Arabic quotes in the sampled notes were fetched on Shamela (cached), with diacritics stripped, and searched for on the linked page.
  - 342 were found on the linked page or on another link in the same paragraph.
  - 18 were found on the adjacent page. All of these are page ranges cited with both links.
  - 9 are on archive.org scans (al-Zuḥaylī, al-Tabriʾa), which were not fetched.
  - 10 are quotes of the letter itself.
  - 25 did not match automatically. Each was read by hand: all are elisions, spans across pages, or the letter's own words. One is a one-letter emendation (see findings).
- **Whole page:**
  - All 1641 approved ids appear in a log as applied, already, conflict, skipped or handoff. K-14's handoff was carried out in phase 3.
  - Per-note body length: no note shrank by 30%, or even by 15%. Only es-09-takfir's wrong_in record shrank, which C-071 approved.
  - Every Arabic quote that disappeared from a note (13) traces to an approved change: C-162, C-167, C-249, C-321, M-0946, M-0015/C-011, or a reworded variant.
  - English sentences carrying counter-evidence were compared old against new in the sampled notes. No unapproved loss was found.
  - Style scans of the built page:
    - em dashes, "the Prophet", "Muhammad", honorifics, "humbled" and "subdued": found only in letter text, in quotes or translations, or in names;
    - no "corrected 20 Dec", "Agent", "Part D2", escaped `&lt;a href` or `{AR(`;
    - dated notices only in aud-f5-quietism-accurate and es-23-homeland.
  - Citation counts are 137/9/5, Qurʾān 87/2, hadith and book 50/7/5, everywhere they appear. They match ref_table.json.
  - Every note with highlight strings has a mark in dist.
  - K-01.r2 is in the appendices and in rec-holds-caliphate.

## Result
The application is faithful. In the sample, every approved text was applied in full or merged as logged. No counter-evidence was lost, and no unapproved deletions were found. The links are accurate.

**15 findings: 4 at severity 2, 11 at severity 1** (details in review.json).

Severity 2:
1. mp-s22-dilemma says the letter's conclusion 'can still stand' on the electors ground. It leaves out K-01.r2's conquest route, under which the pledge was binding on all Muslims while al-Baghdadi held power.
2. rd-heads-displayed: the 'Net' paragraph counts the Ibn al-Zubayr report as chained, but the note's own F(1) shows it is al-Zuhrī via an unnamed man. The fault is in the approved C-327.r1 text.
3. es-06-innocent credits Ṣaḥīḥ Muslim's bāb heading to Muslim himself. The fault is in the approved C-041.r1 text.
4. K-01.r2's 'Death of Jahiliyya assessment point 5' is still not applied, because it is outside source/.

Severity 1:
- rec-holds-evil prints the same quote twice (M-0154.r1).
- C-374.r2 (undecided) was added to rd-q4-66-hypocrites; the owner should confirm.
- Two unsourced claims about ISIS in the new notes mp-s21-takfir-rule and mp-intro-other-media.
- A silent emendation ووطئوهن (the page has ووطئوهم) in cmp-s12-sabaya.
- Aḥmad's 'لا أدري' has no link of its own and no named reporter.
- Three rule-7 gaps (Abū Dāwūd 4244, Faḍl Murād, Ibn Ḥajar's «مدرجة»).
- The jizya glossary entry still has 'abased' instead of 'humiliated'.
- al-Yaqoubi and al-Yacoubi are spelled both ways.
- BRIEF rule 10's 'deceive' for taghrīr disagrees with the later approved M-1000.r1; the page follows M-1000.r1.
- Four items skipped as unverifiable remain open (M-0419, M-0030, M-0663, M-0583).
