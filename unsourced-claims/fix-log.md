# Fix log: the 42 errors from the 20 Dec 2026 source check

Edited in the working copy `/home/user/open-letter-to-al-baghdadi/` (not committed). Every item was re-checked on the page before editing (Shamela pages fetched; archive.org OCR for al-Kāfī, Lane and al-Zuḥaylī; WebFetch for Wikipedia, CEP, KAS, VOA, Islamweb, Meir Amit, Hindustan Times, Bunzel PDFs).

**Counts:** 32 fixed, 10 reverted (the first-pass check was wrong, or the report was already right), 0 could-not-verify. No verdict line changed. Three edition equivalences rest on an edition that is not online (marked "not re-checked" in the text): al-Ashqar's *Mustaṣfā* 1/430, the two-volume *Talkhīṣ al-Istighātha* 2/494, and Dār al-Jīl Ibn Hishām 1/265-266.

## Corrections that weaken an argument (no verdict line changed)

- **g1-0149** (annotated note `rd-ibn-abbas-levels`): Ibn Taymiyya's warning that "the Khārijites use this verse to declare rulers kāfir" comes straight after Q 4:65, not 5:44, and the same page says «ومن لم يلتزم حكم الله ورسوله فهو كافر». The point "in the letter's favour" is now presented as a general warning that cuts both ways.
- **g2-0206** (review-executive-summary (c)): *Minhāj* 8/517's "group of Aḥmad's companions" follow al-Shāfiʿī on **who may pay jizya**, not on unbelief as the cause of fighting. They no longer count as holders of the other side; the text now says the passage supports the point only indirectly.
- **g3-0029** (isis-method point 23): fatwa 5845 Q2 does not allow "natural love of the homeland". It allows saying «أنا وطني» when it only states one's nationality, and condemns national zeal used to boast over other Muslims. Reworded from "the senior Salafi bodies allow it" to "allow belonging within limits".
- **g1-0198** (audit §5): Saʿīd ibn Jubayr is not in al-Ṭabarī 21/185-186. Ibn Qudāma reports his dislike only with «حُكي» (*Mughnī* 9/221), and Abū ʿUbayd (*al-Nāsikh* no. 395) has him saying captives **are** killed until the enemy is decimated. Al-Ḥasan's view is "not except in battle", which is not a flat ban. The charge is still dropped (early authority exists), but its support is thinner.
- **g4-0015** (refusals List 3): Salman Nadwi's letter is reported (18 Jul 2014) as praise, addressing al-Baghdadi as Amīr al-Muʾminīn. It is not dated, and the source does not say "congratulating". The outlier stands in weaker form.

## Per item

| id | report | what was wrong | what it is now | page link | status |
|---|---|---|---|---|---|
| g1-0002 | faisal-rebuttal l.22 | "No published works, no post" | No scholarly works (one book listed: *Natural Instincts*, 1997); only post imam of Brixton Mosque 1991-93; Jamaica ban (12 mosques, worship allowed) | https://en.wikipedia.org/wiki/Abdullah_el-Faisal | fixed |
| g1-0003 | faisal-rebuttal l.23 | UK date given only as 24 Feb; 2023 dates not tied to a source | 24 Feb 2003 (Wikipedia) / 23 Feb (CEP); deportation 25 May 2007; SDGT, extradition, conviction 26 Jan 2023 and sentence 23 Mar 2023 attributed to CEP; Wikipedia's inconsistency noted | https://www.counterextremism.com/extremists/abdullah-al-faisal | fixed |
| g1-0008 | faisal-rebuttal l.52 (+ l.141) | "Shinqīṭī's page is unverified" | Passage quoted at *Aḍwāʾ* 3/29 (Dār al-Fikr) and 3/504 (ʿAṭāʾāt al-ʿIlm); Faisal's 3/387 matches neither | https://shamela.ws/book/22918/1040 | fixed |
| g1-0014 | faisal-rebuttal l.81 | Both texts cited as "Abū Dāwūd 2762; Mughnī 9/244" | «لقتلتكما» = Mughnī 9/244; Abū Dāwūd 2761 has «لضربت أعناقكما»; Ibn Masʿūd's «فمضت السنة» = Musnad Aḥmad 3761 (6/306) | https://shamela.ws/book/1726/3788 | fixed |
| g1-0027 | faisal-rebuttal l.129 (+ l.141) | *Uṣūl al-Kāfī* 1/328 for badāʾ; "not re-read" | 1/328 is on al-ʿAskarī's succession; badāʾ chapter 1/146, the "say God spoke the truth" hadith 1/368-369 with the badāʾ gloss; reading of the polemic unchanged | archive.org item 2_20201121_20201121_1558, n195, n418 | fixed |
| g1-0037 | letter-comparison l.67 | "vol. 8 ... art. يد (page marker missing)" | Lane, Lexicon p. 3063 (Supplement, art. يد; confirmed in the OCR after "END OF BOOK I") | https://archive.org/details/an-arabic-english-lexicon/page/n3246/mode/1up | fixed |
| g1-0097 | final.json `aud-f4-slips-accurate` | Source list: Ibn Kathīr ed. Shams al-Dīn | ed. Salāma (Dār Ṭayba) 7/205 | https://shamela.ws/book/8473/3703 | fixed |
| g1-0099 | final.json `aud-f7-dating` | Body and source linked 1726/3668 (chapter heading only) | 1726/3669 (hadith 2682, 3/58) | https://shamela.ws/book/1726/3669 | fixed |
| g1-0139 | final.json `sira-badr-two` | Zād al-maʿād 5/59 | 5/60 (body, source list) | https://shamela.ws/book/21713/1948 | fixed |
| g1-0149 | final.json `rd-ibn-abbas-levels` | Ibn Taymiyya's Khārijite warning presented as on 5:44 | Said to follow 4:65; fuller quote; the page's «فهو كافر» line added | https://shamela.ws/book/927/2439 | fixed (weakens) |
| g1-0150 | final.json `rd-century-claim` | 1994 caliphate and "December 2001" rested on the NRW report alone | KAS for the 1994 homage (and the son's succession "im Kalifenamt" 1995); VOA 12 Dec 2001 for the ban; body now "12 December 2001" | https://www.voanews.com/a/a-13-a-2001-12-12-27-germany/397435.html | fixed |
| g1-0192 | final.json `late-origin-2-256` | Check said al-Khiḍr Ḥusayn dates the Zaytūna headship to 1364/1944, not 1351/1932 | **Report was right.** The checker read a footnote to a letter (11/2:7). The biography itself (11/1:155-156) gives the Jumādā I 1351 decree as Shaykh al-Islām and, the same month, Shaykh of the Great Mosque. The al-Mahdī b. Ḥamīda biography (*Taḥrīr* intro) agrees: September 1932, resigned 1933, reappointed 1364/1945. The reappointment was added and the link corrected | https://shamela.ws/book/14579/5031 | reverted |
| g1-0198 | audit l.508 | Saʿīd b. Jubayr placed on al-Ṭabarī 21/185 | Al-Ṭabarī's group plus ʿAṭāʾ and al-Ḥasan ("not except in battle") on 21/185-186; Saʿīd via *Mughnī* 9/221 («حُكي»), and Abū ʿUbayd no. 395 reporting him the other way | https://shamela.ws/book/7798/14245 ; https://shamela.ws/book/8463/4135 ; https://shamela.ws/book/37834/288 | fixed (weakens) |
| g1-0285 | review-parts-D-E-F l.224 | "769/1284, /1293, /1305" | 769/1295 (2/1293 n.1: *Manār* 6/412), 769/1305 (al-Jalāl), *Manār* 13/321 (6947/2276) for Riḍā's *Tafsīr* 2/205 pointer | https://shamela.ws/book/769/1295 | fixed |
| g2-0008 | classical-quotes l.165 | (check: link for verse should be 35/49) | Report already says 35/48–49 and links 16492; note dropped, 35/48 link added | https://shamela.ws/book/7289/16492 | reverted |
| g2-0016 | classical-quotes l.219 | Link labelled ʿIlmiyya p. 179 under al-Ashqar 1/430-432 | "1/430-432 in al-Ashqar (not on Shamela, not re-checked) = ʿIlmiyya p. 179" | https://shamela.ws/book/5459/177 | fixed |
| g2-0034 | classical-quotes l.321 | (check: quote is on 6/22) | Report already cites 6/22 at 11444/2750 for that quote (6/8 for the two-states line); note dropped | https://shamela.ws/book/11444/2750 | reverted |
| g2-0045 | classical-quotes l.358 | Check could not read Kashshāf 7/14 | 7/14 (Wizārat al-ʿAdl, 622/2839) confirmed: «وأقل ما يفعل الجهاد مع القدرة عليه كل عام مرة»; = 3/36 Muṣayliḥī | https://shamela.ws/book/622/2839 | reverted |
| g2-0058 | classical-quotes l.432 | Check said the «فاضرب ما فحصوا» wording is not in al-Marwazī | The report already gives al-Marwazī «فاضربوا أعناقهم» and Mālik/Bayhaqī for «فاضرب ما فحصوا»; note dropped; no. 21 begins p. 69; Links row given the Shamela pages and the Muwaṭṭaʾ page | https://shamela.ws/book/13156/28 | reverted |
| g2-0068 | classical-quotes l.489 | Claim label shifted | Report pairs 35/154 with the no-marriage quote, correctly; note dropped | https://shamela.ws/book/7289/16597 | reverted |
| g2-0069 | classical-quotes l.489 | Claim label shifted | Report pairs 35/158 with the jihad quote, correctly; note dropped | https://shamela.ws/book/7289/16601 | reverted |
| g2-0078 | classical-quotes l.495 | Link labelled for another edition | "Talkhīṣ 2/494 (not on Shamela, not re-checked) = al-Suhlī ed. p. 253" | https://shamela.ws/book/18328/241 | fixed |
| g2-0079 | classical-quotes l.496 (+ ll.868, 884) | *al-Ṣārim* "1/177" | pp. 177–178 (one-volume ed.) | https://shamela.ws/book/7344/179 | fixed |
| g2-0117 | classical-quotes l.823 | Link labelled for another edition | "Dār al-Jīl 1/265-266 (not on Shamela, not re-checked) = al-Saqqā 1/134" | https://shamela.ws/book/23833/157 | fixed |
| g2-0145 | executive-summary l.296 | Ibn Bāz title cited to 3/196 | Title of the lecture 3/171; argument at 3/196; reprint 18/101 | https://shamela.ws/book/21537/1131 | fixed |
| g2-0146 | executive-summary l.296 | Check said 15/248 is on judgeship | **Report right.** 15/248 (judgeship chapter, section on the imam's foreign policy) says the imam «يجب عليه أن يقاتلهم حتى يكون الدين لله» until Islam or jizya. Link changed to 15/248; 8/16 «جهاد هجوم وجهاد دفاع» added | https://shamela.ws/book/10649/6476 | reverted |
| g2-0157 | executive-summary l.419 | "Islamweb 2003" | Fatwa 56882, 15 Dec 2004 (4 Dhū al-Qaʿda 1425) | https://www.islamweb.net/ar/fatwa/56882/ | fixed |
| g2-0202 | executive-summary l.1194 | Check found the duty on p. 266, "268-270 not checked" | **Report right.** p. 268 «ترك الهجرة فقد ترك واجبا», p. 269 reconciles «لا هجرة بعد الفتح», p. 270 «وأما الهجرة من بلاد الكفر فهي باقية إلى أن تقوم الساعة». pp. 268-270 kept and linked; p. 266 added | https://shamela.ws/book/8600/261 ; https://shamela.ws/book/8600/263 | reverted |
| g2-0206 | review-executive-summary l.68 | *Minhāj* 8/516; "group of Aḥmad's companions" counted for the other side | 8/517; they follow al-Shāfiʿī on who may pay jizya, which supports the point only indirectly | https://shamela.ws/book/927/4348 | fixed (weakens) |
| g3-0010 | isis-method l.405 | Bunzel "pp. 9 to 12" | pp. 11-12; "keeper" line is Bunzel's paraphrase of Bin'ali | Brookings PDF | fixed |
| g3-0012 | isis-method l.406 | Bunzel "p. 20" | p. 19 (Conclusion) | https://pt.icct.nl/sites/default/files/import/pdf/bunzel.pdf | fixed |
| g3-0029 | isis-method l.1575 | 5845 "allows natural love of homeland" | Belonging allowed within limits; quote of the "pickaxe" line; the fatwa says nothing on love of homeland as such | https://shamela.ws/book/8381/1331 | fixed (weakens) |
| g3-0044 | review-isis-method l.21 | Source check flagged the review's quote of the headline's wrong citation | **Review right.** It describes that error, and the headline (l.11) is already fixed. The Location line now states that the citation is the one shown wrong and links both pages | https://shamela.ws/book/7629/15 | reverted |
| g3-0082 | mohammed-precedents/review l.81 | al-Ṭabarī 5/413 | 5/415 | https://shamela.ws/book/43/2722 | fixed |
| g3-0103 | isis-method l.332 | al-Fasl 3/85, page link pending | "3/85 as Bin'ali cites it = Khānjī ed. 4/130"; Ibn Ḥazm's full sentence quoted; "pending" entry at l.526 removed | https://shamela.ws/book/6521/577 | fixed |
| g3-0122 | isis-method l.1596 | "scholars, judges, doctors, engineers and administrators" | clerics, military men, administrators, academics, doctors and engineers (no judges), with the Arabic | https://www.terrorism-info.org.il/ar/20879/ | fixed |
| g4-0015 | refusals l.235 | "wrote ... in July 2014 congratulating him on the caliphate" | Reported 18 Jul 2014; praise and "Ammirul Momineen"; letter undated | pressreader HT 18 Jul 2014 | fixed (weakens) |
| g4-0046 | review-signatories l.232 | Two-imams rule cited to Rawḍa 10/46 | 10/47, as the jumhūr's sound view, with Abū Isḥāq's dissent (chosen by al-Juwaynī) noted | https://shamela.ws/book/499/3976 | fixed |
| g5-0041 | trace-jihad l.56 | "pp. 121-122 by OCR position" | p. 122 (argument begins p. 121) | archive.org 20260622_20260622_0929 n122 | fixed |
| g5-0042 | trace-jihad l.62 | "p. 121 (footnote)" | p. 122 n. 5, continued p. 123 | n122, n123 | fixed |
| g5-0044 | trace-jihad l.75 | "c. p. 113" | footnote, p. 112 | n112 | fixed |
| g5-0047 | trace-jihad l.255 | "c. p. 104" | p. 103, footnote 3 | n103 | fixed |

## Ripple edits (same error elsewhere)

- `faisal-rebuttal/faisal-rebuttal-assessment.md:141` (Not verified list): "al-Shinqīṭī, *Aḍwāʾ* 3/387" → "... 3/387 as a page reference (the passage itself was found at 3/29 ..., 3/504 ...)"; "the Shīʿī citations" → "the Shīʿī citations other than al-Kāfī (checked on the archive.org OCR, 20 Dec 2026)".
- `classical-quotes/classical-quotes-audit.md:868` and `:884`: "*al-Ṣārim al-maslūl* 1/177 to 178" / "*Ṣārim* 1/177 to 178" → "pp. 177 to 178".
- `classical-quotes/classical-quotes-audit.md:440` (B8 Links row): "al-Marwazī no. 21: Shamela 13156, page link pending (... pp. 70–73)" → Shamela 13156/27 (p. 69) and /28 (pp. 71–73), plus the Muwaṭṭaʾ page for Mālik's wording.
- `asbab-al-nuzul/where-the-claims-come-from.md:99`: "al-Ṣārim al-maslūl 1/177-178" → "pp. 177-178, one-volume edition".
- `annotated-letter/ann/final.json`, note `ef-origin-intention`, source list: "al-Ṣārim al-maslūl 1/177-178 (shamela.ws/book/7344)" → "pp. 177-178 (one-volume ed.; shamela.ws/book/7344/179)".
- `annotated-letter/ann/extras.json`, origin entry "Mohammed killed only two captives": "Zād al-maʿād 5/59" → "5/60" (earliest_source and link text).
- `asbab-al-nuzul/review-where-the-claims-come-from.md:212` and `audit/review-parts-D-E-F.md:440`: "p. 121 says the majority ... made war the default" → "pp. 121-122 say ... (the sentence itself is on p. 122 ...)".
- `isis-method/isis-method-vs-letter.md:526`: the "Page link pending: Ibn Hazm, al-Fasl 3/85" entry removed (now linked).
- Work drafts given the same fixes: `isis-method/work/part1-creed-method.md:253, 447` (al-Fasl 3/85 → = 4/130 Khānjī; pending entry removed); `isis-method/work/part3-points-13-24.md:511` (5845 wording), `:532` (no judges); `executive-summary/work/points-C.md:123` ("Islamweb 2003" → fatwa 56882, 15 Dec 2004); `executive-summary/work/points-B.md:78` (Ibn Bāz title 3/171, argument 3/196).
- `annotated-letter/dist/letter-to-baghdadi-annotated.html` rebuilt with `python3 build.py` (8 lines changed: the six notes and the extras entry).

Checked and left alone, because the same reference is right in its context: Abū Dāwūd 2762 wherever it is used for Ibn al-Nawwāḥa's execution; Rawḍa 10/46 for conquest/taghallub; Kashshāf 7/14; *Mumtiʿ* 15/248 (letter-refusals l.323, final.json); al-Ṭabarī 5/413 for the Qatāda and al-Ḍaḥḥāk reports; Saʿīd b. Jubayr in isis-method l.2304 and audit l.198 (both cite Ibn Qudāma, who does report him); "Zād al-maʿād 5/59-61" ranges; executive-summary l.1170 and refusals l.306 on fatwa 5845 (already qualified).

Records under `unsourced-claims/` (lists, source-check results) were not edited.
