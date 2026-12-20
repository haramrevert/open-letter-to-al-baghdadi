# Plan for the next step: hadith commentary links, chapter titles and collectors' remarks

For after you approve the changes. The data for all 188 hadith entries is in `work/04-hadith-merged.json`; below is what is still open.


`04-hadith-merged.json` merges the 201 records of the twelve `03-hadith-*.json` files and the 256 hadith objects in the `02-sources-*.json` files into **188 entries**, one per hadith per collection and number (al-Bukhārī by the Fatḥ/ʿAbd al-Bāqī/Sulṭāniyya numbering with al-Bughā beside it; Muslim by ʿAbd al-Bāqī; al-Tirmidhī by Shākir; Abū Dāwūd by al-Arnaʾūṭ unless stated). A hadith cited in two collections appears under each, linked by `parallels`, because each needs its own commentary (Fatḥ vs al-Nawawī). Every item id from every record is kept.

Rules kept in the file: al-Bukhārī's bāb headings are his own wording (his remark). **Muslim's bāb headings are by later editors** (chiefly al-Nawawī; ʿAbd al-Bāqī's print follows them): every Muslim entry carries this note and must not present the heading as Muslim's. Ibn Ḥibbān's dhikr-headings and al-Ḥākim's «صحيح على شرط ...» lines are the collectors' own.

**Hadith on the page with no Agent-3 record:** 20 entries existed only as Agent-2 objects, almost all the letter's own hadith in the citation appendix (app-citations, I5393-I5414) plus a few side references: Muslim 55 («الدين النصيحة»), al-Bukhārī 1 / Muslim 1907, al-Bukhārī 7422 / Muslim 2751, al-Bukhārī 7458 / Muslim 1904, Muslim 1905, al-Bukhārī 4403 / Muslim 66, al-Bukhārī 6786 / Muslim 2327, Muslim 1637, al-Bukhārī 6030, 6104, Ibn Mājah 4204, al-Tirmidhī 1408, al-Ḥākim 3218, Ibn Ḥibbān 140, al-Nasāʾī al-Kubrā 10982. They have collection page, bāb and remark from Agent 2, but **no commentary link** yet.

## Filled by Agent 4 on the page (28 entries)

| entry | what was added |
|---|---|
| abudawud:2682 (I0742, I3474, I3477, I3534) | commentary: ʿAwn al-maʿbūd 7/246-247 (starts https://shamela.ws/book/5760/2366), quoting al-Khaṭṭābī (Maʿālim al-sunan) https://shamela.ws/book/5760/2367: al-Khaṭṭābī: «وأما قوله سبحانه وتعالى لا إكراه في الدين فإن حكم الآية مقصور على ما نزلت فيه من قصة اليهود وأما إكراه الكافر على دين الحق فواجب ولهذا قاتلناهم على أن يسلموا أو يؤدوا الجزية» (the ruling of the verse is limited to the case of the Jews it was reve |
| abudawud:2683 (I2603, I2622, I2634, I2635) | commentary: ʿAwn al-maʿbūd 7/247, باب قتل الأسير ولا يعرض عليه الإسلام https://shamela.ws/book/5760/2367: page located; meaning not yet read |
| abudawud:2686 (I2541, I2549, I2474) | commentary: ʿAwn al-maʿbūd 7/250, باب في قتل الأسير صبرا https://shamela.ws/book/5760/2370: page located; meaning not yet read |
| abudawud:4904 (I1614, I1615, I1618, I1619) | commentary: ʿAwn al-maʿbūd 13/168 (ḥasad hadith; ʿAwn's numbering may differ by one from al-Arnaʾūṭ's 4904: check) https://shamela.ws/book/5760/4408: page located; meaning not yet read |
| bukhari:2783 (I1216, I4331, I4332, I4335) | al-Bughā 2631 confirmed (al-Bughā 3/1025, https://shamela.ws/book/735/4474), bāb باب فضل الجهاد والسير |
| bukhari:2946 (I2001, I5404) | Sulṭāniyya 4/48 https://shamela.ws/book/1681/4668 bāb باب دعاء النبي ﷺ الناس إلى الإسلام والنبوة ; Confirmed: the letter's fn 21 'no. 2946, Kitāb al-Jihād' is correct in the Fatḥ/Sulṭāniyya numbering (Abū Hurayra, «أمرت أن أقاتل الناس حتى يقولوا لا إله إلا الله»). al-Bughā number not found; Fatḥ commentary not yet located. |
| bukhari:3053 (I1136, I1137, I5405) | al-Bughā 2888 confirmed (al-Bughā 3/1111, https://shamela.ws/book/735/4902), bāb باب جوائز الوفد |
| bukhari:3635 (I0822) | Sulṭāniyya 4/206 https://shamela.ws/book/1681/5555 bāb باب قول الله تعالى يعرفونه كما يعرفون أبناءهم ; Sulṭāniyya page confirmed; al-Bughā number still not found (search by bāb in book 735). |
| bukhari:3900 (I1159, I1161, I1162, I1175) | al-Bughā 3687 confirmed (al-Bughā 3/1416, https://shamela.ws/book/735/5945), bāb باب هجرة النبي ﷺ وأصحابه إلى المدينة |
| bukhari:3933 (I1136, I1137, I4293, I4294) | al-Bughā 3718 confirmed (al-Bughā 3/1431, https://shamela.ws/book/735/5978), bāb باب إقامة المهاجر بمكة بعد قضاء نسكه |
| bukhari:4121 (I0920, I0921, I2523, I2544) | al-Bughā 3895 confirmed (al-Bughā 4/1511, https://shamela.ws/book/735/6189), bāb باب مرجع النبي ﷺ من الأحزاب ومخرجه إلى بني قريظة ومحاصرته إياهم |
| bukhari:4369 (I4326) | Sulṭāniyya 5/169 https://shamela.ws/book/1681/6400 bāb باب وفد عبد القيس ; Confirms note 140: 4369 is the ʿAbd al-Qays delegation hadith, so the letter's number is wrong for the Usāma report (4269). |
| bukhari:4513 (I1999, I5251) | Fatḥ 8/183 (matn 4513-4515) https://shamela.ws/book/1673/4530  ; commentary: Fatḥ al-Bārī 8/310 (on no. 4651, Sūrat al-Anfāl); the short note at 8/184 (https://shamela.ws/book/1673/4531) says «ويأتي شرح الحديث هناك» https://shamela.ws/book/1673/4657: Ibn Ḥajar: «والحاصل أن السائل كان يرى قتال من خالف الإمام الذي يعتقد طاعته، وكان ابن عمر يرى ترك القتال فيما يتعلق بالملك» (the questioner held that one fights whoever opposes the imam he believes he must obey; Ibn ʿUmar held one should not fight over rule). I ; Numbering to reconcile: the Sulṭāniyya page (https://shamela.ws/book/1681/6587, 6/26) prints ٤٥١٥ against the «أتاه رجلان في فتنة ابن الزبير» report, while Fatḥ prints 4513-4515 for the block (4515 = «فما قولك في علي وعثمان»). Bughā number not found. |
| bukhari:4544 (I3522, I3532) | Sulṭāniyya 6/33 https://shamela.ws/book/1681/6636 bāb باب واتقوا يوما ترجعون فيه إلى الله ; Sulṭāniyya page confirmed; al-Bughā number not found. |
| bukhari:6878 (I0268) | al-Bughā 6484 confirmed (al-Bughā 6/2521, https://shamela.ws/book/735/10348), bāb باب قول الله تعالى (أن النفس بالنفس...) |
| bukhari:7055 (I1039, I5273) | al-Bughā 6647 confirmed (al-Bughā 6/2588, https://shamela.ws/book/735/10626), bāb باب قول النبي ﷺ سترون بعدي أمورا تنكرونها |
| bukhari:7218 (I1104) | al-Bughā 6792 confirmed (al-Bughā 6/2638, https://shamela.ws/book/735/10849), bāb باب الاستخلاف |
| hakim:1825 (I2042, I2050, I5299) | Read on https://shamela.ws/book/2266/1859 (1/673): «هذا حديث صحيح الإسناد، ولم يخرجاه». No Talkhīṣ line on this page of the ʿIlmiyya print. |
| hakim:3219 (I3974, I4005, I5445) | Read on https://shamela.ws/book/2266/3336 (2/342): Talkhīṣ «[التعليق - من تلخيص الذهبي] ٣٢١٩ - صحيح». |
| ibnhibban:5199 (I0233, I0841, I0842, I0844) | Heading read on https://shamela.ws/book/1729/7732 (al-Iḥsān 11/607): «ذكر خبر ثالث يصرح بأن الزجر عن المخابرة والمزارعة اللتين نهى عنهما إنما زجر عنه إذا كان على شرط مجهول»: Ibn Ḥibbān files the Khaybar report under share-cropping, not war. |
| muslim:976 (I3832, I3836, I3840) | commentary: al-Nawawī, Sharḥ Muslim 7/45 (this Shamela edition prints the bracket [٩٧٥] at this hadith) https://shamela.ws/book/1711/1456: «فيه جواز زيارة المشركين في الحياة وقبورهم بعد الوفاة ... وفيه النهي عن الاستغفار للكفار»; ʿIyāḍ: the purpose of the visit was admonition and remembrance of death. |
| muslim:977 (I3835, I3839, I5415) | commentary: al-Nawawī, Sharḥ Muslim 7/46 https://shamela.ws/book/1711/1457: «هذا من الأحاديث التي تجمع الناسخ والمنسوخ وهو صريح في نسخ نهي الرجال عن زيارتها»: the ban on men visiting graves is abrogated. |
| muslim:1468 (I3664, I3665, I3669, I3670) | commentary: al-Nawawī, Sharḥ Muslim 10/57, باب الوصية بالنساء https://shamela.ws/book/1711/2170: «وفي هذا الحديث ملاطفة النساء والإحسان إليهن والصبر على عوج أخلاقهن واحتمال ضعف عقولهن وكراهة طلاقهن بلا سبب وأنه لا يطمع باستقامتها» (kindness to women, patience with their crooked character, bearing the weakness of their minds, dislike of divorcing them with |
| tirmidhi:1054 (I3833, I3841, I5415) | commentary: Tuḥfat al-aḥwadhī 4/135, باب ما جاء في الرخصة في زيارة القبور https://shamela.ws/book/21662/1763: page located by its bāb title; meaning not yet read |
| tirmidhi:1450 ((none on page; proposed in I4018)) | commentary: Tuḥfat al-aḥwadhī 5/9, باب ما جاء أن لا يقطع الأيدي في الغزو https://shamela.ws/book/21662/2236: page located; meaning not yet read |
| tirmidhi:1582 (I2538, I2548) | commentary: Tuḥfat al-aḥwadhī 5/171, باب ما جاء في النزول على الحكم https://shamela.ws/book/21662/2398: page located; meaning not yet read |
| tirmidhi:2950 (I0190, I0191, I1614, I1616) | commentary: Tuḥfat al-aḥwadhī 8/224-226, باب ما جاء في الذي يفسر القرآن برأيه (the tafsīr section prints no bracketed numbers; located by bāb title) https://shamela.ws/book/21662/3915: page located; meaning not yet read |
| tirmidhi:3377 (I2035, I2041, I2049, I5299) | commentary: Tuḥfat al-aḥwadhī 9/224 ([٣٣٧٧]) https://shamela.ws/book/21662/4400: page located; meaning not yet read |

Two findings from the fills that bear on the page:
- al-Bukhārī 4513 (Ibn ʿUmar on «حتى لا تكون فتنة»): Ibn Ḥajar defers the explanation to no. 4651 and there (Fatḥ 8/310) says the questioner wanted to fight whoever opposes the imam, while Ibn ʿUmar refused to fight over rule; Ibn ʿUmar's own gloss of fitna is persecution of Muslims. This supports changing the redline 'fitna (unbelief)' (see 04-coverage.md R3).
- Abū Dāwūd 2682 (occasion of 2:256): ʿAwn al-maʿbūd 7/246-247 quotes al-Khaṭṭābī: «فإن حكم الآية مقصور على ما نزلت فيه من قصة اليهود وأما إكراه الكافر على دين الحق فواجب». Not on the page; it is in 04-missing-points-merged.md as a strong point.

## Still open (83 entries with at least one gap)

Gap counts: commentary page not located 45, numbering unconfirmed 20, no Agent-3 hadith record 20, bāb unconfirmed 12, commentary partly unconfirmed (check wording) 11, bāb missing 7, collection page link missing 7, collector's remark missing/unconfirmed 6, al-Bughā number missing 5, no al-Nawawī (Sharḥ Muslim) link among the commentaries 4.

Gap flags are set by keyword from the records (e.g. 'not opened', 'not checked'); a few may be over-cautious. 'commentary page not located' also covers entries whose commentary is a non-sharḥ book.

| entry | collection as recorded | items | gaps | next step |
|---|---|---|---|---|
| abdalrazzaq:18990 | Muṣannaf ʿAbd al-Razzāq / Muṣannaf Ibn Abī Shayba (via al-Su | I3726 | numbering unconfirmed | open the collection page |
| abudawud:3 | Sunan Abī Dāwūd / al-Tirmidhī (via Ibn Ḥazm, al-Muḥallā 12/1 | I4352 | bāb unconfirmed; numbering unconfirmed; collector's remark missing/unconfirmed | read heading on the page; open the collection page; read the line after the hadith |
| abudawud:2762 | Sunan Abī Dāwūd | I0299, I1759, I1766, I1767, I1768 | numbering unconfirmed | open the collection page |
| abudawud:3006 | Sunan Abī Dāwūd; Ṣaḥīḥ Ibn Ḥibbān | I0233, I2502, I2503, I2514 | commentary partly unconfirmed (check wording); bāb unconfirmed | re-read the commentary sentence; read heading on the page |
| abudawud:4031 | Sunan Abī Dāwūd | I1334, I1339, I1345, I1347, I1348 | bāb unconfirmed; collector's remark missing/unconfirmed | read heading on the page; read the line after the hadith |
| abudawud:4388 | Sunan (Abū Dāwūd, al-Nasāʾī) via Ibn Qudāma, al-Mughnī 9/119 | I3751, I3752, I3753 | bāb unconfirmed; numbering unconfirmed; collector's remark missing/unconfirmed | read heading on the page; open the collection page; read the line after the hadith |
| abudawud:4408 | Sunan Abī Dāwūd (as cited by Ibn al-Qayyim: «رَوَاهُ أَبُو د | I1737, I1740 | bāb unconfirmed; numbering unconfirmed; collector's remark missing/unconfirmed | read heading on the page; open the collection page; read the line after the hadith |
| ahmad:3761 | Musnad Aḥmad | I1759, I1760, I1762, I1763, I1764 | commentary page not located | find the sharḥ page (Fatḥ 1673, Sharḥ Muslim 1711, Tuḥfa 21662, ʿAwn 5760; bracket numbers [n] in 1711/21662/5760) |
| ahmad:6541 | Musnad Aḥmad | I4400, I4403, I4410, I4413, I4415 | commentary page not located | find the sharḥ page (Fatḥ 1673, Sharḥ Muslim 1711, Tuḥfa 21662, ʿAwn 5760; bracket numbers [n] in 1711/21662/5760) |
| ahmad:7036 | Musnad Aḥmad (Risāla ed.) | I3765, I3769, I4416, I4417, I4420 | commentary page not located; numbering unconfirmed | find the sharḥ page (Fatḥ 1673, Sharḥ Muslim 1711, Tuḥfa 21662, ʿAwn 5760; bracket numbers [n] in 1711/21662/5760); open the collection page |
| bayhaqi:18275 | al-Bayhaqī, al-Sunan al-kubrā (ed. ʿIlmiyya) | I2607, I2608, I2609, I2610, I2611 | commentary page not located | find the sharḥ page (Fatḥ 1673, Sharḥ Muslim 1711, Tuḥfa 21662, ʿAwn 5760; bracket numbers [n] in 1711/21662/5760) |
| bukhari:1 | Ṣaḥīḥ al-Bukhārī | I5410 | no Agent-3 hadith record; commentary page not located | add commentary + bāb; find the sharḥ page (Fatḥ 1673, Sharḥ Muslim 1711, Tuḥfa 21662, ʿAwn 5760; bracket numbers [n] in 1711/21662/5760) |
| bukhari:2541 | Ṣaḥīḥ al-Bukhārī; Ṣaḥīḥ Muslim | I0426, I2123, I2128 | numbering unconfirmed | open the collection page |
| bukhari:2739 | Ṣaḥīḥ al-Bukhārī | I0691, I3327, I3391, I3403 | commentary partly unconfirmed (check wording) | re-read the commentary sentence |
| bukhari:2946 | Ṣaḥīḥ al-Bukhārī, Kitāb al-Jihād (letter fn 21: no. 2946) | I2001, I5404 | commentary page not located; al-Bughā number missing | find the sharḥ page (Fatḥ 1673, Sharḥ Muslim 1711, Tuḥfa 21662, ʿAwn 5760; bracket numbers [n] in 1711/21662/5760); find in book 735 by bāb title |
| bukhari:3004 | Ṣaḥīḥ al-Bukhārī, Kitāb al-Jihād wa-l-siyar | I1901, I1909, I1916, I5401 | numbering unconfirmed | open the collection page |
| bukhari:3635 | Ṣaḥīḥ al-Bukhārī | I0822 | al-Bughā number missing; numbering unconfirmed | find in book 735 by bāb title; open the collection page |
| bukhari:4138 | Ṣaḥīḥ al-Bukhārī | I0688, I0689 | commentary partly unconfirmed (check wording) | re-read the commentary sentence |
| bukhari:4369 | Ṣaḥīḥ al-Bukhārī | I4326 | commentary page not located; al-Bughā number missing | find the sharḥ page (Fatḥ 1673, Sharḥ Muslim 1711, Tuḥfa 21662, ʿAwn 5760; bracket numbers [n] in 1711/21662/5760); find in book 735 by bāb title |
| bukhari:4403 | Ṣaḥīḥ al-Bukhārī | I5408 | no Agent-3 hadith record; commentary page not located | add commentary + bāb; find the sharḥ page (Fatḥ 1673, Sharḥ Muslim 1711, Tuḥfa 21662, ʿAwn 5760; bracket numbers [n] in 1711/21662/5760) |
| bukhari:4513 | Ṣaḥīḥ al-Bukhārī, Kitāb al-Tafsīr (al-Baqara; al-Anfāl) | I1999, I5251 | al-Bughā number missing; numbering unconfirmed | find in book 735 by bāb title; open the collection page |
| bukhari:4544 | Ṣaḥīḥ al-Bukhārī (cited by Agent 3 as evidence, not by the p | I3522, I3532 | commentary page not located; al-Bughā number missing; numbering unconfirmed | find the sharḥ page (Fatḥ 1673, Sharḥ Muslim 1711, Tuḥfa 21662, ʿAwn 5760; bracket numbers [n] in 1711/21662/5760); find in book 735 by bāb title; open the collection page |
| bukhari:5978 | Ṣaḥīḥ al-Bukhārī | I3033 | numbering unconfirmed | open the collection page |
| bukhari:6030 | Ṣaḥīḥ al-Bukhārī | I5398 | no Agent-3 hadith record; commentary page not located | add commentary + bāb; find the sharḥ page (Fatḥ 1673, Sharḥ Muslim 1711, Tuḥfa 21662, ʿAwn 5760; bracket numbers [n] in 1711/21662/5760) |
| bukhari:6104 | Ṣaḥīḥ al-Bukhārī | I5409 | no Agent-3 hadith record; commentary page not located | add commentary + bāb; find the sharḥ page (Fatḥ 1673, Sharḥ Muslim 1711, Tuḥfa 21662, ʿAwn 5760; bracket numbers [n] in 1711/21662/5760) |
| bukhari:6786 | Ṣaḥīḥ al-Bukhārī | I5396 | no Agent-3 hadith record; commentary page not located | add commentary + bāb; find the sharḥ page (Fatḥ 1673, Sharḥ Muslim 1711, Tuḥfa 21662, ʿAwn 5760; bracket numbers [n] in 1711/21662/5760) |
| bukhari:7116 | al-Bukhārī; Muslim | I2977, I2981, I2982, I2985 | numbering unconfirmed | open the collection page |
| bukhari:7422 | Ṣaḥīḥ al-Bukhārī | I5394 | no Agent-3 hadith record; commentary page not located | add commentary + bāb; find the sharḥ page (Fatḥ 1673, Sharḥ Muslim 1711, Tuḥfa 21662, ʿAwn 5760; bracket numbers [n] in 1711/21662/5760) |
| bukhari:7458 | Ṣaḥīḥ al-Bukhārī | I5402 | no Agent-3 hadith record; commentary page not located | add commentary + bāb; find the sharḥ page (Fatḥ 1673, Sharḥ Muslim 1711, Tuḥfa 21662, ʿAwn 5760; bracket numbers [n] in 1711/21662/5760) |
| hakim:44 | al-Mustadrak (al-Ḥākim) | I0741 | commentary page not located; bāb unconfirmed; collector's remark missing/unconfirmed | find the sharḥ page (Fatḥ 1673, Sharḥ Muslim 1711, Tuḥfa 21662, ʿAwn 5760; bracket numbers [n] in 1711/21662/5760); read heading on the page; read the line after the hadith |
| hakim:1825 | al-Ḥākim, al-Mustadrak | I2042, I2050, I5299 | commentary page not located | find the sharḥ page (Fatḥ 1673, Sharḥ Muslim 1711, Tuḥfa 21662, ʿAwn 5760; bracket numbers [n] in 1711/21662/5760) |
| hakim:3218 | al-Ḥākim, al-Mustadrak | I3989 | no Agent-3 hadith record; commentary page not located | add commentary + bāb; find the sharḥ page (Fatḥ 1673, Sharḥ Muslim 1711, Tuḥfa 21662, ʿAwn 5760; bracket numbers [n] in 1711/21662/5760) |
| ibnabishayba:?B2#0 | Muṣannaf Ibn Abī Shayba (mursal corroboration) | I1334, I1339, I1345, I1347, I1348 | bāb missing | read heading on the page |
| ibnabishayba:8635 | Muṣannaf ʿAbd al-Razzāq / Muṣannaf Ibn Abī Shayba (via al-Su | I3726 | numbering unconfirmed | open the collection page |
| ibnabishayba:38515 | Ibn Abī Shayba, al-Muṣannaf; Ibn Saʿd, al-Ṭabaqāt (report, n | I2133, I2143, I2132 | commentary page not located; bāb missing | find the sharḥ page (Fatḥ 1673, Sharḥ Muslim 1711, Tuḥfa 21662, ʿAwn 5760; bracket numbers [n] in 1711/21662/5760); read heading on the page |
| ibnhibban:140 | Ṣaḥīḥ Ibn Ḥibbān | I3474 | no Agent-3 hadith record; commentary page not located | add commentary + bāb; find the sharḥ page (Fatḥ 1673, Sharḥ Muslim 1711, Tuḥfa 21662, ʿAwn 5760; bracket numbers [n] in 1711/21662/5760) |
| ibnhibban:5199 | Sunan Abī Dāwūd; Ṣaḥīḥ Ibn Ḥibbān | I0233, I0841, I0842, I0844, I2505 | commentary partly unconfirmed (check wording) | re-read the commentary sentence |
| ibnhisham:?D1#13 | Ibn Hishām, al-Sīra (Ibn Isḥāq) | I2599, I2600, I2601 | commentary page not located | find the sharḥ page (Fatḥ 1673, Sharḥ Muslim 1711, Tuḥfa 21662, ʿAwn 5760; bracket numbers [n] in 1711/21662/5760) |
| ibnmajah:3790 | Ibn Mājah, al-Sunan, Kitāb al-Adab | I2036, I2047, I5299 | commentary page not located | find the sharḥ page (Fatḥ 1673, Sharḥ Muslim 1711, Tuḥfa 21662, ʿAwn 5760; bracket numbers [n] in 1711/21662/5760) |
| ibnmajah:4204 | Sunan Ibn Mājah | I5411 | no Agent-3 hadith record; commentary page not located | add commentary + bāb; find the sharḥ page (Fatḥ 1673, Sharḥ Muslim 1711, Tuḥfa 21662, ʿAwn 5760; bracket numbers [n] in 1711/21662/5760) |
| istiab:812 | Ibn ʿAbd al-Barr, al-Istīʿāb (ed. al-Bajāwī), report of Yazī | I2569, I2570, I2701 | commentary page not located | find the sharḥ page (Fatḥ 1673, Sharḥ Muslim 1711, Tuḥfa 21662, ʿAwn 5760; bracket numbers [n] in 1711/21662/5760) |
| khatib:7297 | al-Khaṭīb, Taʾrīkh Baghdād (report on the 'greater jihad') | I4325, I4329 | commentary page not located | find the sharḥ page (Fatḥ 1673, Sharḥ Muslim 1711, Tuḥfa 21662, ʿAwn 5760; bracket numbers [n] in 1711/21662/5760) |
| majma:405 | al-Ṭabarānī, al-Muʿjam al-kabīr 13089 (via al-Haythamī, Majm | I2756, I2757, I2758, I2759, I2760 | commentary page not located | find the sharḥ page (Fatḥ 1673, Sharḥ Muslim 1711, Tuḥfa 21662, ʿAwn 5760; bracket numbers [n] in 1711/21662/5760) |
| majma:410 | Majmaʿ al-zawāʾid nos. 410-411 (ʿAlī; Jābir) | I2770, I2771, I2772, I2773, I2774 | commentary page not located | find the sharḥ page (Fatḥ 1673, Sharḥ Muslim 1711, Tuḥfa 21662, ʿAwn 5760; bracket numbers [n] in 1711/21662/5760) |
| majma:413 | Majmaʿ al-zawāʾid no. 413 | I2766, I2767, I2768, I2769, I2759 | commentary page not located | find the sharḥ page (Fatḥ 1673, Sharḥ Muslim 1711, Tuḥfa 21662, ʿAwn 5760; bracket numbers [n] in 1711/21662/5760) |
| majma:415 | Abū Yaʿlā 2317 (via Majmaʿ al-zawāʾid no. 415) | I2775, I2776, I2777, I2778, I2779 | commentary page not located | find the sharḥ page (Fatḥ 1673, Sharḥ Muslim 1711, Tuḥfa 21662, ʿAwn 5760; bracket numbers [n] in 1711/21662/5760) |
| marwazi:21 | Aḥmad b. ʿAlī al-Marwazī, Musnad Abī Bakr | I2388 | commentary page not located | find the sharḥ page (Fatḥ 1673, Sharḥ Muslim 1711, Tuḥfa 21662, ʿAwn 5760; bracket numbers [n] in 1711/21662/5760) |
| muslim:1 | Ṣaḥīḥ Muslim (flag by Agent 1 only) | I3423, I3424 | commentary page not located; bāb missing | find the sharḥ page (Fatḥ 1673, Sharḥ Muslim 1711, Tuḥfa 21662, ʿAwn 5760; bracket numbers [n] in 1711/21662/5760); read heading on the page |
| muslim:55 | Ṣaḥīḥ Muslim | I5393 | no Agent-3 hadith record; commentary page not located | add commentary + bāb; find the sharḥ page (Fatḥ 1673, Sharḥ Muslim 1711, Tuḥfa 21662, ʿAwn 5760; bracket numbers [n] in 1711/21662/5760) |
| muslim:66 | Ṣaḥīḥ Muslim | I5408 | no Agent-3 hadith record; commentary page not located | add commentary + bāb; find the sharḥ page (Fatḥ 1673, Sharḥ Muslim 1711, Tuḥfa 21662, ʿAwn 5760; bracket numbers [n] in 1711/21662/5760) |
| muslim:771 | Ṣaḥīḥ Muslim, Kitāb Ṣalāt al-musāfirīn | I0894, I0895, I0896, I0897, I0913 | commentary partly unconfirmed (check wording) | re-read the commentary sentence |
| muslim:970 | Ṣaḥīḥ Muslim, Kitāb al-Janāʾiz | I0980, I3850, I3864 | commentary partly unconfirmed (check wording) | re-read the commentary sentence |
| muslim:1352 | Ṣaḥīḥ Muslim | I4293 | bāb unconfirmed; collection page link missing | read heading on the page; add page link |
| muslim:1353 | Ṣaḥīḥ Muslim, Kitāb al-Imāra (and al-Ḥajj) | I1162, I1166, I1216 | collection page link missing | add page link |
| muslim:1602 | Ṣaḥīḥ Muslim | I3392, I3404 | commentary partly unconfirmed (check wording) | re-read the commentary sentence |
| muslim:1637 | Ṣaḥīḥ Muslim | I5405 | no Agent-3 hadith record; commentary page not located | add commentary + bāb; find the sharḥ page (Fatḥ 1673, Sharḥ Muslim 1711, Tuḥfa 21662, ʿAwn 5760; bracket numbers [n] in 1711/21662/5760) |
| muslim:1676 | Ṣaḥīḥ al-Bukhārī; Ṣaḥīḥ Muslim | I0268 | numbering unconfirmed | open the collection page |
| muslim:1709 | Ṣaḥīḥ al-Bukhārī; Ṣaḥīḥ Muslim | I5273, I3913 | no al-Nawawī (Sharḥ Muslim) link among the commentaries | add Sharḥ Muslim page |
| muslim:1767 | Ṣaḥīḥ Muslim | I0533, I3008, I3014, I3009 | commentary partly unconfirmed (check wording) | re-read the commentary sentence |
| muslim:1801 | Ṣaḥīḥ al-Bukhārī; Ṣaḥīḥ Muslim | I0314 | no al-Nawawī (Sharḥ Muslim) link among the commentaries | add Sharḥ Muslim page |
| muslim:1847 | Ṣaḥīḥ Muslim, Kitāb al-Imāra | I1041 | no al-Nawawī (Sharḥ Muslim) link among the commentaries | add Sharḥ Muslim page |
| muslim:1854 | Ṣaḥīḥ Muslim, Kitāb al-Imāra | I1029 | collection page link missing | add page link |
| muslim:1904 | Ṣaḥīḥ Muslim | I5402 | no Agent-3 hadith record; commentary page not located | add commentary + bāb; find the sharḥ page (Fatḥ 1673, Sharḥ Muslim 1711, Tuḥfa 21662, ʿAwn 5760; bracket numbers [n] in 1711/21662/5760) |
| muslim:1905 | Ṣaḥīḥ Muslim | I5403 | no Agent-3 hadith record; commentary page not located | add commentary + bāb; find the sharḥ page (Fatḥ 1673, Sharḥ Muslim 1711, Tuḥfa 21662, ʿAwn 5760; bracket numbers [n] in 1711/21662/5760) |
| muslim:1907 | Ṣaḥīḥ Muslim | I5410 | no Agent-3 hadith record; commentary page not located | add commentary + bāb; find the sharḥ page (Fatḥ 1673, Sharḥ Muslim 1711, Tuḥfa 21662, ʿAwn 5760; bracket numbers [n] in 1711/21662/5760) |
| muslim:1955 | Ṣaḥīḥ Muslim | I0830, I0843, I0857, I3764, I3768 | commentary partly unconfirmed (check wording) | re-read the commentary sentence |
| muslim:2327 | Ṣaḥīḥ Muslim | I5396 | no Agent-3 hadith record; commentary page not located | add commentary + bāb; find the sharḥ page (Fatḥ 1673, Sharḥ Muslim 1711, Tuḥfa 21662, ʿAwn 5760; bracket numbers [n] in 1711/21662/5760) |
| muslim:2751 | Ṣaḥīḥ Muslim | I5394 | no Agent-3 hadith record; commentary page not located | add commentary + bāb; find the sharḥ page (Fatḥ 1673, Sharḥ Muslim 1711, Tuḥfa 21662, ʿAwn 5760; bracket numbers [n] in 1711/21662/5760) |
| muslim:2906 | al-Bukhārī; Muslim | I2977, I2981, I2982, I2985 | numbering unconfirmed; no al-Nawawī (Sharḥ Muslim) link among the commentaries | open the collection page; add Sharḥ Muslim page |
| muwatta:15 | Mālik, al-Muwaṭṭaʾ (Yaḥyā recension, ed. ʿAbd al-Bāqī) | I2021, I2022, I2023, I2026, I2027 | commentary partly unconfirmed (check wording) | re-read the commentary sentence |
| muwatta:42 | al-Muwaṭṭaʾ (Yaḥyā) | I0543, I0572, I0574, I0583, I0595 | numbering unconfirmed | open the collection page |
| muwatta:617 | Mālik, al-Muwaṭṭaʾ; al-Shāfiʿī, Musnad (as cited in the lett | I3175 (letter fn. 43) | bāb unconfirmed; collection page link missing | read heading on the page; add page link |
| nasai:4958 | Sunan (Abū Dāwūd, al-Nasāʾī) via Ibn Qudāma, al-Mughnī 9/119 | I3751, I3752, I3753 | bāb unconfirmed; numbering unconfirmed | read heading on the page; open the collection page |
| nasai:10982 | al-Nasāʾī, al-Sunan al-kubrā | I3474 | no Agent-3 hadith record; commentary page not located | add commentary + bāb; find the sharḥ page (Fatḥ 1673, Sharḥ Muslim 1711, Tuḥfa 21662, ʿAwn 5760; bracket numbers [n] in 1711/21662/5760) |
| other:D1#14 | al-Bukhārī, al-Adab al-mufrad (Anas: كان رحيما) | I2615, I2616 | commentary page not located; bāb unconfirmed; collection page link missing | find the sharḥ page (Fatḥ 1673, Sharḥ Muslim 1711, Tuḥfa 21662, ʿAwn 5760; bracket numbers [n] in 1711/21662/5760); read heading on the page; add page link |
| other:D1#17 | report لا يحافظ على الوضوء إلا مؤمن (via al-Dhahabī, Siyar) | I2964 | commentary page not located; bāb missing; collection page link missing | find the sharḥ page (Fatḥ 1673, Sharḥ Muslim 1711, Tuḥfa 21662, ʿAwn 5760; bracket numbers [n] in 1711/21662/5760); read heading on the page; add page link |
| other:A1#20 | Kharijite hadith (dogs of Hell / they pass through religion) | I0250 | commentary page not located; bāb unconfirmed; numbering unconfirmed; collection page link missing | find the sharḥ page (Fatḥ 1673, Sharḥ Muslim 1711, Tuḥfa 21662, ʿAwn 5760; bracket numbers [n] in 1711/21662/5760); read heading on the page; open the collection page; add page link |
| other:A2#31 | maxim «ادرءوا الحدود بالشبهات» (no Ṣaḥīḥ number) | I0810, I0811 | bāb missing | read heading on the page |
| tabari:5829 | al-Ṭabarī, Jāmiʿ al-bayān (exegetical reports, not a hadith  | I5121, I5122, I5223, I5224, I5080 | commentary page not located; bāb missing | find the sharḥ page (Fatḥ 1673, Sharḥ Muslim 1711, Tuḥfa 21662, ʿAwn 5760; bracket numbers [n] in 1711/21662/5760); read heading on the page |
| tirmidhi:1408 | Jāmiʿ al-Tirmidhī | I5406 | no Agent-3 hadith record; commentary page not located | add commentary + bāb; find the sharḥ page (Fatḥ 1673, Sharḥ Muslim 1711, Tuḥfa 21662, ʿAwn 5760; bracket numbers [n] in 1711/21662/5760) |
| tirmidhi:1621 | (quoted by Ibn Taymiyya without chain) «والمجاهد من جاهد نفس | I1930 | commentary page not located; bāb unconfirmed; numbering unconfirmed; collector's remark missing/unconfirmed | find the sharḥ page (Fatḥ 1673, Sharḥ Muslim 1711, Tuḥfa 21662, ʿAwn 5760; bracket numbers [n] in 1711/21662/5760); read heading on the page; open the collection page; read the line after the hadith |
| tirmidhi:3926 | Jāmiʿ al-Tirmidhī, Abwāb al-Manāqib | I1135, I4247, I4249, I4252, I5419 | commentary partly unconfirmed (check wording) | re-read the commentary sentence |
| wahidi:239 | al-Wāḥidī, Asbāb al-nuzūl (Ibn ʿUmar on Badr captives) | I2585 | bāb missing | read heading on the page |
