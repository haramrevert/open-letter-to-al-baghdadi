## Section 2. Logical consistency


Agent 4 (oversight), role "consistency". Nothing in the page, the json or the reports was edited. Every proposed change below is a proposal for the person to approve.

Scope: A = inside the refutation (notes in final.json with their verdict lines from wrong_in.json, section verdicts in sections_final.json, appendices in extras.json, glossary, citation table); B = inside the quoted sources (the same author says otherwise, or the quoted author's own view differs from the scholar he quotes); C = the refutation's charges that the letter contradicts itself.

Notes are named by id and title (the page number of a note can shift; the id does not). "Read" means read on the page linked, in this pass. "A3" = an Agent 3 finding (03-application-*.json) that I re-read and confirm; where I correct Agent 3, that is said.

Findings are numbered strongest first. Each gives: the parts in conflict, the evidence, which side is right, and the fix (current text -> new text). Part R at the end resolves the 63 recurring Arabic quotations that differ between places. Part S lists the Agent 3 consistency and symmetry items I checked and their status.

---

### K-01. The caliphate: one appendix says the letter's verdict on ISIS "survives on the classical test"; another note and appendix say the classical books do not void it and the limit is "our own reasoning" (A and B)

Parts in conflict:
- extras rec3.summary_html: "its verdict on ISIS's caliphate survives on the classical test." rec3.conclusion_html: "Where the letter argues from treaties or from the classical test for a valid caliph, higher authorities agree with it."
- extras sig.baghdadi_html: "So these books do not void his caliphate for want of learning or probity ... None of these texts sets a threshold of territory. That a faction holding part of Iraq and Syria cannot declare a caliphate over all Muslims is our own reasoning, not a rule stated in these texts."
- Note rec-holds-caliphate ("A group's pledge makes no caliph; conquest is another question"): "None of the texts quoted in these notes sets a threshold of territory ... is our own reasoning, not a rule stated in these texts."
- Note aud-majority-claim and note aud-f6-consensus: "al-Nawawī and Aḥmad validate even a caliphate taken by force", quoting Aḥmad's ʿAbdūs creed (via al-Buhūtī) with no qualification.

Evidence (read):
- al-Nawawī, Rawḍat al-ṭālibīn 10/46 (https://shamela.ws/book/499/3975): «فإذا مات الإمام، فتصدى للإمامة من جمع شرائطها من غير استخلاف ولا بيعة، وقهر الناس بشوكته وجنوده، انعقدت خلافته لينتظم شمل المسلمين» ("when the imam has died and someone who meets its conditions takes up the imamate without designation or pledge, and subdues the people by his strength and troops, his caliphate is contracted, so that the Muslims are united"). The conqueror's imamate is tied to a vacancy, to actually subduing "the people", and to the purpose of uniting the Muslims.
- Abū Yaʿlā, al-Aḥkām al-sulṭāniyya p. 20 (https://shamela.ws/book/22877/3): after the ʿAbdūs report he writes «وقد روى عنه ما يعارض هذا» ("a report from him contradicts this", Ḥanbal's), and reconciles: the ʿAbdūs report applies only «إذا كان هناك عارض يمنع من نصبة العدل العالم الفاضل وهو أن تكون النفوس قد سكنت إليهم وكلمتهم عليه أجمع، وفي العدول عنهم يكثر الهرج» ("when something prevents installing the just, learned, excellent man, namely that people have settled on them and are united on them, and turning away from them would bring much bloodshed"). This is a speaker point too: the page quotes Aḥmad through al-Buhūtī and does not say that the Ḥanbalī who transmits the ʿAbdūs report limits it.
- Rashīd Riḍā, al-Khilāfa p. 45 (https://shamela.ws/book/9682/39), the work the appendix uses for Ibn al-Humām: «ومعنى هذا أن سلطة التغلب كأكل الميتة ولحم الخنزير عند الضرورة ... ومقتضاه أنه يجب السعي دائما لإزالتها عند الإمكان» ("the authority of conquest is like eating carrion and pork in necessity ... so one must always strive to remove it when possible"). Riḍā's own view is left out where the appendix cites him (A3 I0024, confirmed).

Which side is right: the texts do set a test, effective and settled rule that unites the Muslims, though they name no territory (A3 I4627, confirmed on both pages). So rec3 is right in substance, and the Baghdadi appendix and rec-holds-caliphate understate the texts they quote. aud-majority-claim and aud-f6-consensus state the conquest rule more widely than al-Nawawī and Abū Yaʿlā do.

Fix:
- sig.baghdadi_html: "None of these texts sets a threshold of territory. That a faction holding part of Iraq and Syria cannot declare a caliphate over all Muslims is our own reasoning, not a rule stated in these texts;" -> "None of these texts names a territory, but each ties the conqueror's imamate to settled rule over the people: al-Nawawī to one who, when the imamate is vacant, «قهر الناس بشوكته وجنوده» ('subdues the people by his strength and troops') so that «ينتظم شمل المسلمين» ('the Muslims are united'), Rawḍa 10/46; Abū Yaʿlā limits Aḥmad's ʿAbdūs report to rulers on whom people have settled and are united (al-Aḥkām al-sulṭāniyya p. 20). A faction holding part of Iraq and Syria, rejected by most Muslims, does not meet that test;"
- Same appendix, after "Aḥmad, in ʿAbdūs's report via Abū Yaʿlā, accepts whoever 'conquers by the sword until he becomes caliph', righteous or wicked." add: "Abū Yaʿlā notes a contrary report from Aḥmad (via Ḥanbal) and limits the ʿAbdūs report to a ruler on whom people have settled (p. 20)." After the Ibn al-Humām sentence add: "Riḍā, who quotes him, calls such rule a necessity 'like eating carrion and pork', which must be removed whenever possible (al-Khilāfa p. 45)."
- rec-holds-caliphate, last paragraph: "That a faction holding part of Iraq and Syria could not claim a caliphate over all Muslims is our own reasoning, not a rule stated in these texts" -> "The texts tie a conqueror's imamate to subduing the people and uniting the Muslims (al-Nawawī) or to rule people have settled on (Abū Yaʿlā); by that test a faction holding part of Iraq and Syria could not claim a caliphate over all Muslims."
- aud-f6-consensus, after the al-Buhūtī quotation add: "(Abū Yaʿlā, who transmits this report, records a contrary report from Aḥmad and limits this one to a ruler on whom people have settled, al-Aḥkām al-sulṭāniyya p. 20; al-Nawawī's conqueror must 'subdue the people' after the imam's death)."
- aud-majority-claim: "al-Nawawī and Aḥmad validate even a caliphate taken by force" -> "al-Nawawī and Aḥmad validate even a caliphate taken by force, once the conqueror has subdued the people".

### K-02. Emigration: one note and two summaries call the letter wrong in both versions; four notes say the Arabic hedges and only the English is wrong (A)

Parts in conflict:
- aud-f3-emigration ("No emigration duty? The schools keep one, the Ḥanafīs in narrower cases"): verdict "One-sided in both versions", wrong_in=both, severity 3; last paragraph says al-Kafawī's abrogation view "is the letter's position".
- aud-majority-claim lists "Emigration (no obligation)" among five rulings where "the relied-upon manuals contradict" the letter, verdict "Wrong in both versions".
- sections_final "summary": "stated as absolutes that the four schools' manuals contradict: ... no duty to emigrate (24)".
- Against: cmp-sum24-hijra ("Wrong in the English only ... The Arabic wording is compatible with that view"), ef-origin-hijra ("English only"), rec-onrecord-hijra ("Wrong in the English only; the Arabic hedges"), es-24-emigration ("Wrong in the English only; the Arabic hedges ... the Arabic 'not necessarily' is accurate but incomplete"), and the origins table row ("English only; the Arabic hedges").

Evidence (read): the Arabic summary, ar/p23-33.txt line 97: «لا هجرة بالضرورة بعد النبي ﷺ في الإسلام»; the Arabic §24 (line 26) only quotes al-Bukhārī 2783 against ISIS's call to emigrate to its lands; the English summary (en_text.md line 31): "Islam does not require anyone to emigrate anywhere".

Which side is right: the four "English only" notes. The §24 body answers ISIS's call to come to its territory; whether that territory is an abode one must emigrate to is the very question, so leaving out Ibn Qudāma's continuing duty is an omission, not a false rule. Neither the Arabic body nor the Arabic summary states "no duty".

Fix:
- aud-f3-emigration verdict_line: "One-sided in both versions" -> "Incomplete in both versions: the hadith quoted, the continuing duty left out"; severity 3 -> 2. Last paragraph: "That is the letter's position, and it has this backing." -> "That is the English summary's position, and it has this backing; the Arabic 'not necessarily' stops short of it."
- aud-majority-claim: "Emigration (no obligation): Ibn Qudāma gives" -> "Emigration (no obligation, in the English summary; the Arabic says 'not necessarily'): Ibn Qudāma gives".
- sections_final "summary": "no duty to emigrate (24)" -> "no duty to emigrate (24, in the English)".

### K-03. Q 2:256: al-Ṭabarī's own preferred reading is called "a weak minority report"; the section verdict says the only late dating is 20th-century, while the notes under it cite classical late reports; the same claim is graded severity 2 and severity 3 (A and B)

Parts in conflict:
- late-origin-2-256, title "'After the Conquest': a weak minority report, made explicit by Ibn ʿĀshūr, made 'known'"; body "it is a weak minority report, and it ties the verse to jizya-payers"; aud-f7-dating "The late placements are a minority report group"; origins table row (late.origins_table_add): "A weak minority report tying the verse to jizya-payers ... The letter, which dropped the jizya frame and the minority status".
- But aud-f7-scope-apostasy and sections_final s13 rely on the same jizya-payers reading as al-Ṭabarī's own: "For al-Ṭabarī the verse protects only those from whom jizya is taken."
- s13: "the one late dating of 2:256 found is a 20th-century inference", against aud-f7-dating and late-origin-2-256, which cite classical reports placing the verse late (al-Ṭabarī nos. 5829, 5832).
- aud-f7-dating grades the letter's sentence severity 2, category "omitted"; late-origin-2-256 grades the same sentence severity 3, "Wrong in both versions" (A3 I3508).

Evidence (read): al-Ṭabarī, Jāmiʿ al-bayān 5/414 (https://shamela.ws/book/43/2721): «وأولى هذه الأقوال بالصواب قول من قال: نزلت هذه الآية في خاص من الناس ... أهل الكتابين والمجوس وكل من جاء إقراره على دينه المخالف دين الحق، وأخذ الجزية منه» ("the most correct of these views is that of those who say the verse came down about a particular group: the people of the two Books, the Magians, and everyone whose remaining in his false religion is allowed and from whom jizya is taken"). 5/415 (https://shamela.ws/book/43/2722): «ولا معنى لقول من زعم أن الآية منسوخة الحكم» and, on the Anṣār report, «ذلك غير مدفوعة صحته، ولكن الآية قد تنزل في خاص من الأمر، ثم يكون حكمها عاما» ("its soundness is not denied, but a verse may come down about a particular matter and its ruling then be general"). So al-Ṭabarī keeps both the early occasion and the jizya-payers restriction; he does not see them as conflicting and does not adopt a date.

Which side is right: the jizya-payers restriction is al-Ṭabarī's preferred reading, not a minority view. What is weakly transmitted is the time marker in nos. 5829 and 5832 (al-ʿAwfī, Juwaybir). s13 is wrong as worded.

Fix:
- late-origin-2-256 title -> "'After the Conquest': a weakly transmitted time marker, made explicit by Ibn ʿĀshūr, made 'known'". Verdict_line -> "Wrong in both versions: a weakly transmitted dating stated as known". Body: "but it is a weak minority report, and it ties the verse to jizya-payers" -> "but it rests on weakly transmitted reports, and it ties the verse to jizya-payers, which is the reading al-Ṭabarī himself prefers (5/414)". "the weakness and minority status of the reports" -> "the weakness of the reports".
- aud-f7-dating: "The late placements are a minority report group" -> "The late placements rest on weak chains"; after "with Qatāda's restriction to jizya-payers beside them (no. 5830)" add "(the restriction, without the date, is the reading al-Ṭabarī prefers, 5/414, and he accepts the Anṣār report as well: «ذلك غير مدفوعة صحته», 5/415)". Severity: set both notes to the same level (2 with "Disputed dating stated as known", or 3 for both).
- Origins row: "A weak minority report tying the verse to jizya-payers" -> "Weakly transmitted reports tying the verse to jizya-payers (the restriction itself, without the date, is al-Ṭabarī's preferred reading, 5/414)"; "dropped the jizya frame and the minority status" -> "dropped the jizya frame and the weakness of the dating".
- s13: "the one late dating of 2:256 found is a 20th-century inference" -> "the only explicit 'after the Conquest' found is a 20th-century inference (Ibn ʿĀshūr); two weak classical reports place the verse late without naming the Conquest".

### K-04. Mecca: the Meccans are "captives spared as a favour" in one note and "released by a prior guarantee of safety, not a ruling on prisoners" in another, and the captives frame is used again where it helps (A, double standard)

Parts in conflict:
- cmp-s8d-tulaqa ("Tulaqa': spared captives, not simply 'free'"): "The Meccans were addressed as captives who could have been enslaved and were spared as a favour." Glossary ṭulaqāʾ: "Captives released without being enslaved, the name given to the Meccans at the conquest."
- aud-f2-amnesty ("'Pardon and amnesty' rests on a report graded weak"): with al-Bayhaqī, «وَإِنَّمَا أَطْلَقَهُمْ بِالْأَمَانِ الْأَوَّلِ» ("he released them only by the first guarantee of safety"), so "A conquest settlement on terms, not a ruling on prisoners of war."
- sira-mecca-amnesty uses Abū Dāwūd 2683 under the heading «بَابُ قَتْلِ الْأَسِيرِ وَلَا يُعْرَضُ عَلَيْهِ الْإِسْلَامُ» ("killing the captive without offering him Islam") for the Mecca exceptions, i.e. treats Mecca as a ruling on captives when the point is that some were killed.

Which side is right: both readings exist (Lisān's gloss for the captive reading; al-Bayhaqī for amān). The page cannot hold "not a ruling on prisoners" against the letter and "a ruling on captives" for the kill list. Either Mecca is a precedent on captives (then its general release also counts, which helps the letter) or it is not (then neither the release nor the exceptions are a ruling on captives).

Fix:
- cmp-s8d-tulaqa: "The Meccans were addressed as captives who could have been enslaved and were spared as a favour." -> "The word treats the Meccans as captives who could have been enslaved and were spared as a favour; al-Bayhaqī reads the release instead as the earlier guarantee of safety (see the note on 'pardon and amnesty'). On either reading 'free' hides the status."
- aud-f2-amnesty, after "A conquest settlement on terms, not a ruling on prisoners of war." add: "Abū Dāwūd, by contrast, files the Mecca exceptions under 'killing the captive' (no. 2683), and the word ṭulaqāʾ itself means released captives; the classification is disputed."
- sira-mecca-amnesty, after the Abū Dāwūd heading add: "(al-Bayhaqī treats the Meccans as covered by a guarantee of safety, not as captives; see the note on 'pardon and amnesty')."
- Glossary ṭulaqāʾ: add "al-Bayhaqī holds that they were released under the earlier guarantee of safety."

### K-05. "Ibn al-Qayyim excludes obligations and the ḥudūd" from change, but in the very book the letter cites he gives ḥudūd suspended in war and in famine as his own examples of a changing fatwa; the refutation elsewhere accepts the famine report (B and A)

Parts in conflict:
- rd-ibn-qayyim-change, title "'Fatwas change': Ibn al-Qayyim excludes obligations and the ḥudūd"; body: "The letter builds on 'change' in summary point 5, §5 and §16 on the ḥudūd, without this rule."
- aud-p17-umar-famine and sections_final s16 accept the famine report as ʿUmar's and fault the letter only for widening it from theft to all ḥudūd.

Evidence (read), Iʿlām al-muwaqqiʿīn (ʿIlmiyya), the chapter «فصل في تغيير الفتوى، واختلافها بحسب تغير الأزمنة والأمكنة والأحوال والنيات والعوائد», 3/11 (https://shamela.ws/book/11496/607). Its second example, 3/13 (https://shamela.ws/book/11496/609): «نهى أن تقطع الأيدي في الغزو ... فهذا حد من حدود الله تعالى، وقد نهى عن إقامته في الغزو» ("this is one of God's ḥudūd, and he forbade carrying it out on campaign"). Its third example, 3/17 (https://shamela.ws/book/11496/613): «أن عمر بن الخطاب أسقط القطع عن السارق في عام المجاعة», with a chain from al-Saʿdī (al-Jūzajānī): Yaḥyā b. Abī Kathīr ← Ḥassān b. Zāhir ← Ibn Ḥudayr ← ʿUmar, and Aḥmad's answer when asked whether he holds it: «إي لعمري».

Which side is right: Ibn al-Qayyim separates the fixed measure of a ḥadd (Ighātha 1/330-331) from its application, which he lets circumstances suspend. The letter's §16 use (ʿUmar in the famine) is his own example. The title overstates.

Correction to Agent 3 (I3726): A3 proposed saying the famine report's "chain is broken" because ʿAbd al-Razzāq and Ibn Abī Shayba have it from Yaḥyā direct from ʿUmar. Ibn al-Qayyim's route above names two links between Yaḥyā and ʿUmar. Do not print "broken" without qualification; at most: "the ʿAbd al-Razzāq route is broken; al-Jūzajānī's route, quoted by Ibn al-Qayyim, names its links, and Aḥmad accepted the report."

Fix:
- Title -> "'Fatwas change': Ibn al-Qayyim fixes the ḥudūd themselves but lets their application yield to circumstance".
- Verdict_line: "One-sided in both versions; the quotation itself is accurate" -> "Accurate in both versions; the limit the same author sets is left out".
- Body, after the Ighātha quotation add: "In the Iʿlām chapter on change itself he gives as examples Mohammed's ban on cutting hands on campaign («فهذا حد من حدود الله تعالى، وقد نهى عن إقامته في الغزو», 3/13) and ʿUmar's dropping of amputation in the famine year, which Aḥmad accepted (3/17). So for §16 the letter's use has his support; what it lacks is his line between the fixed ḥadd and its application." Replace "The letter builds on 'change' in summary point 5, §5 and §16 on the ḥudūd, without this rule. Defensible, but one-sided." -> "The letter builds on 'change' in summary point 5 and §5 without this rule; for §16 its example is one Ibn al-Qayyim himself uses."
- aud-p17-umar-famine: add "Ibn al-Qayyim gives the report with a chain and Aḥmad's acceptance (Iʿlām 3/17)."

### K-06. Takfīr: a note dismisses the Ḥanafī fatwa rule against takfīr as "for ambiguous words only"; the author's own next lines say more, and the origins table calls the same rule "stated as settled" (B and A)

Parts in conflict:
- aud-f4-intention: "School's best reply (Ibn Nujaym, same page): ... the mufti leans to the one that prevents it. Answer: that rule governs ambiguous words, not deliberate, unambiguous ones, which the same page rules are kufr." Also es-09-takfir and ef-origin-intention use al-Baḥr 5/134 only against the letter.
- late.origins_table_add, row "No takfīr on any disputed matter": "The Ḥanafī fatwā rule, stated as settled by Ibn Nujaym, al-Baḥr al-rāʾiq 5/134-135".

Evidence (read): al-Baḥr al-rāʾiq 5/135 (https://shamela.ws/book/12227/1707), Ibn Nujaym's own conclusion right after the quoted «والحاصل»: «والذي تحرر أنه لا يفتى بتكفير مسلم أمكن حمل كلامه على محمل حسن أو كان في كفره اختلاف ولو رواية ضعيفة فعلى هذا فأكثر ألفاظ التكفير المذكورة لا يفتى بالتكفير بها ولقد ألزمت نفسي أن لا أفتي بشيء منها» ("what has been settled is that no fatwa of unbelief is given against a Muslim whose words can be read in a good sense, or whose unbelief is disputed, even by a weak report; so most of the listed words of unbelief get no fatwa of unbelief, and I have bound myself never to give one on any of them"). A3 I0439/I0462, confirmed.

Which side is right: the doctrine on 5/134 ("deliberate words make a kāfir according to all") stands, but Ibn Nujaym's own fatwa rule bars takfīr wherever there is any disagreement, which is wider than "ambiguous words". The note's "answer" is contradicted by its own source.

Fix:
- aud-f4-intention: replace the "School's best reply ... Answer: ..." paragraph with: "School's best reply: Ibn Nujaym's own fatwa rule on the next lines: «والذي تحرر أنه لا يفتى بتكفير مسلم أمكن حمل كلامه على محمل حسن أو كان في كفره اختلاف ولو رواية ضعيفة» ('the settled rule is that no fatwa of unbelief is given against a Muslim whose words can be read in a good sense, or whose unbelief is disputed, even by a weak report'), and he bound himself never to give one on the listed words (5/135). Answer: that is a rule for the mufti's fatwa, not a doctrine that unbelief needs intent; on the doctrine, deliberate words make a kāfir 'according to all'. The letter's rule is close to the Ḥanafī fatwa practice and far from its doctrine."
- es-09-takfir and ef-origin-intention: add the same one-sentence reference to 5/135.

### K-07. "Disliked" (karāha): the glossary reads early jurists' "yakrahu" in the later technical sense, against the refutation's own note and against the classical warning on exactly this (A, B, classical lexicon)

Parts in conflict:
- Glossary كراهة: "A ruling short of prohibition ... Al-Hasan and 'Ata' are reported to have disliked killing prisoners, not to have forbidden it."
- ef-origin-prisoners places ʿAṭāʾ's «كان يكره قتل المشرك صبرا» under al-Ṭabarī's heading of those who said «لا يجوز قتل الأسير» ("killing the captive is not permitted"), 21/185-186. asb-47-4-captives: "Ibn ʿUmar, ʿAṭāʾ and al-Ḥasan opposed killing captives". The origins table: "ʿAṭāʾ (d. 114) disliked it, al-Ḥasan (d. 110) allowed it in war". aud-f2-prisoners-forbidden: "al-Ḥasan, ʿAṭāʾ and Saʿīd ibn Jubayr disliked killing prisoners".

Evidence (read): Ibn al-Qayyim, Iʿlām al-muwaqqiʿīn 1/32 (https://shamela.ws/book/11496/30), section «لفظ الكراهة يطلق على المحرم»: «وقد غلط كثير من المتأخرين من أتباع الأئمة على أئمتهم بسبب ذلك، حيث تورع الأئمة عن إطلاق لفظ التحريم، وأطلقوا لفظ الكراهة، فنفى المتأخرون التحريم عما أطلق عليه الأئمة الكراهة» ("many later followers erred about their imams because of this: the imams, out of scruple, avoided the word 'forbidden' and used 'disliked', and the later ones then denied the prohibition of what the imams called disliked"); 1/34 (https://shamela.ws/book/11496/32): «فالسلف كانوا يستعملون الكراهة في معناها الذي استعملت فيه في كلام الله ورسوله، ولكن المتأخرون اصطلحوا على تخصيص الكراهة بما ليس بمحرم» ("the early generations used karāha in the sense it has in the speech of God and his Messenger; the later ones made it a technical term for what is not forbidden"), with Q 17:38 «كل ذلك كان سيئه عند ربك مكروها» said of grave sins.

Which side is right: for Successors of the first and second century, "yakrahu" does not show that they held killing a captive permitted; al-Ṭabarī himself files ʿAṭāʾ with those who forbid it. The glossary defines an early word by a later technical sense, which is the person's rule against defining classical usage by later usage.

Fix:
- Glossary كراهة: "A ruling short of prohibition: the act is discouraged but not forbidden. Al-Hasan and 'Ata' are reported to have disliked killing prisoners, not to have forbidden it." -> "In the later schools, a ruling short of prohibition. In the usage of the early generations the word could also mean prohibition: Ibn al-Qayyim warns that later followers wrongly read their imams' 'I dislike it' as 'permitted' (Iʿlām 1/32-34). So the reports that ʿAṭāʾ and al-Ḥasan 'disliked' killing prisoners do not settle whether they forbade it; al-Ṭabarī lists ʿAṭāʾ among those who held it not permitted (21/186)."
- aud-f2-prisoners-forbidden: "disliked killing prisoners (9/221)" -> "disliked (yakrah) killing prisoners (9/221), a word that in early usage can mean forbidden".
- Origins row: "ʿAṭāʾ (d. 114) disliked it, al-Ḥasan (d. 110) allowed it in war" -> "ʿAṭāʾ (d. 114) 'disliked' it (filed by al-Ṭabarī under those who forbade it); al-Ḥasan (d. 110) is reported both disliking it and allowing it in war (al-Ṭabarī 21/186; al-Qurṭubī 16/227)".

### K-08. Hadith grading: the refutation faults the letter for giving one side of a grading, and does the same in at least seven places (A, symmetry)

The standard: aud-f13a-sword-grading ("One-sided grading in both versions"), the intro verdict ("without mentioning that al-Dhahabī, Ibn Taymiyya and al-ʿIrāqī graded its chain acceptable"), aud-majority-claim ("double standards in hadith grading"), rd-knowledge-grading.

Places where the refutation gives only the side that suits it (all read):
- Citation table, s3 fn7, al-Tirmidhī 2950: "graded daif by Shakir, al-Albani, Zubair Ali Zai (dataset)". The collector on the page (https://shamela.ws/book/1435/5031): «هذا حديث حسن». Fix -> "al-Tirmidhī: «حسن»; weak per al-Albānī and others".
- Citation table, s4 fn9, Abū Dāwūd 4904: "graded daif by al-Albani and others (dataset)". Al-Arnaʾūṭ on the page (https://shamela.ws/book/117359/4154): «حديث حسن لغيره، وهذا إسناد محتمل للتحسين». Also the hadith starts on /4153. Fix -> "ḥasan li-ghayrihi per al-Arnaʾūṭ; weak per al-Albānī"; link /4153.
- NEW-unflagged-weak-reports (A3 I1627): the al-Arnaʾūṭ footnote it cites also reports al-Haythamī «رجاله رجال الصحيح غير سعيد بن عبد الرحمن» and the Itḥāf grading; the note lists only weak graders. Fix as A3 proposed: "Disputed reports cited without comment"; add the two favourable gradings.
- rd-knowledge-grading (A3 I3641): Kashf al-khafāʾ 2/49 (https://shamela.ws/book/9576/598) has «قال العراقي: قد صحح بعض الأئمة بعض طرقه» and, for Ibn Mājah's wording, «وهو حسن» (Ibn Ḥajar, as the page says «أي: كلام ابن حجر»). The citation table row s14 fn47 gives Ibn Mājah 224 only as "very weak by al-Albani, Arna'ut". Fix: add both on the note and the row.
- rd-sword-expired (A3 I2770): uses «والجهاد ماض إلى يوم القيامة» against the letter; al-Haythamī on the same page (https://shamela.ws/book/96615/624): «وفيه إسماعيل بن يحيى التيمي كان يضع الحديث» ("it contains Ismāʿīl b. Yaḥyā al-Taymī, who used to forge hadith"). Fix as A3 proposed: state the grading; drop "works against its claim".
- sections_final "ali" and aud-f13c-1400-rule: "Nuʿaym ibn Ḥammād (weak per al-Nasāʾī)". On Siyar 9/26 (https://shamela.ws/book/22669/4867) that verdict comes through al-Dawlābī, and the next line is Ibn ʿAdī: «ابن حماد متهم فيما يقول؛ لصلابته في أهل الرأي». aud-f13c-black-banners gives both sides correctly. Fix the verdict and aud-f13c-1400-rule: "(weak per al-Nasāʾī)" -> "(disputed: al-Nasāʾī's 'weak' comes via al-Dawlābī, whom Ibn ʿAdī suspected; al-ʿIjlī called him reliable)"; the chain is weak on firmer grounds (Rishdīn, Ibn Lahīʿa), which can be said instead.
- rd-hudud-doubts (A3 I3736): gives only weak gradings; al-Ḥākim's «صحيح الإسناد» is reported in the Nayl footnote it cites. Fix: add it.

### K-09. Citation count: "41 of 47 correct" counts a reference the page calls correct, and omits two errors the citation table lists (A)

Parts in conflict:
- aud-p22-refs ("The letter's references: nearly all correct"): "Of 47 hadith and book references checked, 41 are correct. The errors ... al-Bukhārī 4369 for 4269 (Usāma), Aḥmad's Musnad 6/306 for 1/396 (envoys) and 2/160 for 2/165, Taʾrīkh Baghdād vol. 3 for vol. 13, the Muwaṭṭaʾ citation, and the English footnote 57."
- ref-ahmad-6-306-emissaries: "Musnad 6/306 is right in the Risāla edition" (read: https://shamela.ws/book/25794/2791, title «ج6 - ص306 ... ط الرسالة»).
- Citation table (ref_table.json; heading built as "151 references: 133 correct, 8 wrong, 10 not reached"): 6/306 is not among the wrong; the wrong ones include al-Istīʿāb 2/812 (English fn 27) and Kashf al-khafāʾ 2/654 (Arabic fn 47), which aud-p22-refs does not list.

Which side is right: the table and ref-ahmad-6-306-emissaries.

Fix, aud-p22-refs: "Of its 89 Qurʾān references, 88 are correct; the one slip is 'Al-Anbiya', 22: 107' in the English, for 21:107. Of 47 hadith and book references checked, 41 are correct. The errors are noted beside them: al-Bukhārī 4369 for 4269 (Usāma), Aḥmad's Musnad 6/306 for 1/396 (envoys) and 2/160 for 2/165, Taʾrīkh Baghdād vol. 3 for vol. 13, the Muwaṭṭaʾ citation, and the English footnote 57." -> "Of the 151 references in the citation table, 133 are correct, 8 wrong and 10 not reached. The wrong ones: 'Al-Anbiya', 22: 107' in the English (for 21:107), al-Bukhārī 4369 for 4269 (Usāma), Aḥmad's Musnad 2/160 for 2/165, Taʾrīkh Baghdād vol. 3 for vol. 13, the Muwaṭṭaʾ citation, the English footnote 57, the English footnote 27 (al-Istīʿāb 2/812 for Qatāda's words) and the Arabic footnote 47 (Kashf al-khafāʾ 2/654). Aḥmad's Musnad 6/306 is right in the Risāla edition." (If the person prefers to keep a "hadith and book" count, it must be recomputed from the table; the table has 63 non-Qurʾān rows, of which 46 ok, 7 wrong, 10 not reached, by my count.)

### K-10. Signatory counts: 113 vs 115 identified; 41 vs 42 with little training; one "unidentified" person scored (A)

Parts in conflict:
- sections_final "signatories": "Only 7 of the 113 identified ... and 41 have little or no Islamic training."
- sig-ranking-overview: "115 could be identified ... 42 score 0-2 ... Among the 41 are the heads of CAIR ... 11 names remain unidentified".
- sig.summary_html: "115 could be identified ... 42 score 0-2 ... 11 remain unidentified".
- Table (extras sig.signatories, counted): 126 rows; 115 ranked (7 + 26 + 40 + 42); 11 unranked (6 not identified, 5 possible match). One ranked row, Bakkay Marzouq (rank 112, score 0), reads "Not identified; scored 0 on the letter's own description".

Which side is right: no figure 113 exists in the table. Strictly, 114 are identified; Marzouq is scored though unidentified (A3 I4754, confirmed).

Fix (option 1, as A3: unrank Marzouq): table row tier -> "Unranked: not identified"; sig.summary_html and sig-ranking-overview: "115 could be identified" -> "114 could be identified", "42 score 0-2" -> "41 score 0-2", "11 remain unidentified" -> "12 remain unidentified"; sig-ranking-overview "Among the 41" stays; sections_final "113 identified" -> "114 identified" (41 stays).
Fix (option 2, keep the score): sections_final "Only 7 of the 113 identified ... and 41 have" -> "Only 7 of the 115 scored ... and 42 have"; sig-ranking-overview "Among the 41" -> "Among the 42"; add to summary_html "(one of them, Bakkay Marzouq, not identified and scored 0 on the letter's own description)".

### K-11. Where the letter's list of names comes from: the section verdict says a 1949 printing of an abridgement; the notes and appendix say Ibn Taymiyya's signed fatwas; one note calls the abridgement "his", the scholar the page cites calls it forged (A and B)

Parts in conflict:
- sections_final s8: "the letter's list of names comes from a 1949 printing of an abridgement attributed to Ibn Taymiyya."
- ef-origin-defensive and ef.origins_summary: "The list of names is Ibn Taymiyya's, in his signed fatwas (Majmūʿ 20/101-102 ...) and in the Qāʿida attributed to him." (A3 I1827.)
- aud-f1-ibn-taymiyya: "The sentence the letter can use is in his Qāʿida mukhtaṣara, p. 92"; its Sources list has "Ibn Taymiyya, Qāʿida mukhtaṣara" with no "(attrib.)", while ef-origin-defensive has "Ibn Taymiyya (attrib.)".
- rec-onrecord-jihad and rec3.summary_html cite Ibn Bāz, Majmūʿ 3/196, as "Ibn Bāz knew of no early scholar who held jihad to be defensive only".

Evidence (read): Ibn Bāz, Majmūʿ fatāwā 3/196 (https://shamela.ws/book/21537/1158): «فهذا القول ما علمته لأحد من العلماء القدامى، أن الجهاد شرع في الإسلام بعد آية السيف للدفاع فقط» ("I know this view from none of the early scholars: that jihad was prescribed, after the verse of the sword, for defence only"); and on the same page: «وفي الرد على رسالة افتراها بعض الناس على شيخ الإسلام ابن تيمية، زعم فيها أنه يرى أن الجهاد للدفاع فقط» ("a treatise that some people forged in the name of Ibn Taymiyya, claiming he held jihad to be for defence only"), and Sulaymān b. Ḥamdān's report «أن هذا القول منقول عن بعض أهل الكوفة».

Which side is right: ef-origin-defensive. The verdict's "comes from a 1949 printing" is not what the notes show. The attribution of the Qāʿida is disputed, and the page's own Saudi source calls it forged.

Fix:
- s8: "the letter's list of names comes from a 1949 printing of an abridgement attributed to Ibn Taymiyya" -> "the letter's list of names is Ibn Taymiyya's (Majmūʿ al-fatāwā 20/101-102, repeated in a Qāʿida attributed to him), where it concerns whom one may kill, not whether one may attack".
- aud-f1-ibn-taymiyya: "in his Qāʿida mukhtaṣara, p. 92" -> "in the Qāʿida mukhtaṣara attributed to him, p. 92 (Ibn Bāz calls it a treatise forged in his name, Majmūʿ 3/196)"; Sources: "Ibn Taymiyya, Qāʿida mukhtaṣara" -> "Ibn Taymiyya (attrib.), Qāʿida mukhtaṣara".
- rec3.summary_html and rec-onrecord-jihad: "Ibn Bāz knew of no early scholar who held jihad to be defensive only" -> "Ibn Bāz knew of no early scholar who held that, after the verse of the sword, jihad was for defence only; he reports that the view was transmitted from some Kufans (Majmūʿ 3/196)".

### K-12. Rebellion: a note quotes the fiqh encyclopedia for an exception and leaves out the majority view stated in the same sentence (B)

Parts in conflict: aud-f5-quietism-accurate cites al-Mawsūʿa al-fiqhiyya 31/227 for "even those who forbid it make an exception: «إلا أن يقوم عليه إمام عدل»", while its paragraph "Named schools depose the openly sinful ruler" presents deposition as the schools' view. The section verdicts (summary: the ban holds "as the majority view"; s21: "the later majority and creedal view") are closer to the source.

Evidence (read): al-Mawsūʿa 31/227 (https://shamela.ws/book/11430/19857), the same sentence: «لكن الجمهور على عدم اشتراط العدالة في دوام الإمامة، فلا ينعزل السلطان بالظلم والفسق وتعطيل الحقوق، ولا يجب الخروج عليه» ("but the majority do not require probity for remaining imam: the ruler is not removed for injustice, sin and denying rights, and rising against him is not obligatory"). A3 I1006, confirmed.

Fix: before "and even those who forbid it make an exception" add: "The same sentence states the majority view: «لكن الجمهور على عدم اشتراط العدالة في دوام الإمامة، فلا ينعزل السلطان بالظلم والفسق» ('the majority do not require probity for remaining imam, so the ruler is not removed for injustice and sin'), 31/227;". Heading "Named schools depose the openly sinful ruler." -> "Named authorities in the schools depose the openly sinful ruler, against the majority view."

### K-13. "Freed all ... given to him": the title names Māriya and Rayḥāna as counter-examples; the note's own defence and the next note say otherwise (A and B)

Parts in conflict:
- sira-freed-all-slaves, title "'Freed all ... given to him': Shīrīn, Māriya, Rayḥāna"; body: "Māriya became free at his death as umm walad" and "On Rayḥāna the reports differ".
- cmp-s12-freed-all: "Al-Wāqidī reports from al-Zuhrī that he freed and married her, and calls that the firmer report (8/234)" (a different edition of the same book).
- cmp-s12-freed-all also says first that the Arabic fn 45 keeps the partitive «أعتق من إمائه», then that it "turns «أعتق من أعتق» ('freed some') into freeing all" (A3 I3396).

Evidence (read): al-Bidāya (Saʿāda) 5/305 (https://shamela.ws/book/23708/1718): Ibn Isḥāq: «فكانت عنده حتى توفى عنها وهي في ملكه»; al-Wāqidī's two reports (she chose to stay in his ownership; al-Zuhrī: «فأعتقها وتزوجها»), then «قال الواقدي: وهذا أثبت الحديثين عندنا» ("this is the firmer of the two reports in our view").

Fix:
- Title -> "'Freed all ... given to him': Shīrīn given away, Qurayẓa captives sold". Body: "On Rayḥāna the reports differ: Ibn Isḥāq has her in his ownership at his death, while Ibn Kathīr also reports ..." -> "On Rayḥāna the reports differ: Ibn Isḥāq has her in his ownership at his death; al-Wāqidī calls the report that he freed and married her the firmer one (al-Bidāya 5/305), and Ibn Kathīr also reports ...". Use one edition of al-Bidāya across both notes, or give both pagings.
- cmp-s12-freed-all: as A3 I3396: "turns «أعتق من أعتق» ('freed some') into freeing all" -> "shortens «أعتق من أعتق من إمائه» to «أعتق من إمائه», which is still partitive; the body then turns it into 'every slave'."

### K-14. Glossary entries that contradict the notes and appendices (A)

All five are in cmp_glossary.json; the notes are right in each case.
- إجبار: "The father's right, in the Mālikī and Shāfiʿī schools and one Ḥanbalī report, to marry off a virgin daughter without her consent." Against es-14-women (title "three schools let a father marry off his adult virgin daughter") and rd-forced-marriage, both quoting al-Inṣāf 8/55 «على الصحيح من المذهب مطلقا ... وعليه جماهير الأصحاب». Fix -> "The father's right, in the Mālikī and Shāfiʿī schools and in the relied-upon Ḥanbalī view (al-Inṣāf 8/55), to marry off a virgin daughter, even an adult one, without her consent; the Ḥanafīs give the guardian this power over minors only." (A3 I5261.)
- تغلب: "in the Shafi'i and Hanbali texts". Against ef.origins_summary ("al-Zuḥaylī himself records conquest as valid in all four schools") and sig.baghdadi_html (Ibn al-Humām; "the relied-upon Ḥanafī view"). Fix -> "One of the recognised ways an imamate is contracted, explicit in the Shāfiʿī and Ḥanbalī texts, held by Ibn al-Humām for the Ḥanafīs, and recorded by al-Zuḥaylī for all four schools (8/6166)."
- حديث موضوع: "Al-Sakhawi says of 'love of the homeland is part of faith' only that he found no source; later critics called it mawdu'." Against ef.origins_summary and the origins table ("a saying al-Ṣaghānī lists as fabricated", al-Ṣaghānī d. 650, al-Sakhāwī d. 902) and es-23-homeland/cmp-s23-watan ("its meaning is sound"). Fix -> "Al-Ṣaghānī (d. 650) listed 'love of the homeland is part of faith' as fabricated; al-Sakhāwī (d. 902) found no source for it but called its meaning sound." (A3 I5278.)
- فتنة: "For Q 2:193 Lisan al-'Arab and al-Tabari give 'unbelief' or 'shirk'". Against the origins table row on 2:193, which credits Ibn ʿUmar with "persecution", and against Lisān's next sense in the same entry, «والفتنة: العذاب نحو تعذيب الكفار ضعفى المؤمنين» (13/319, A3 I5251). Fix: add "Ibn ʿUmar read it as persecution (al-Bukhārī 4514), a sense Lisān also gives ('torment, as the unbelievers tormented the weak believers')."
- مثلة: "Forbidden in the Hanafi Hidaya". Against es-18-mutilation (al-Nawawī: «كراهة المثلة»). The Hidāya's own word is «وينبغي للمسلمين أن لا ... يمثلوا» (read, https://shamela.ws/book/11820/510). Fix -> "Mutilating the living or the dead. The Ḥanafī Hidāya says Muslims 'should not' mutilate and treats the ʿUranī case as abrogated; al-Nawawī lists it as disapproved (karāha) beside things forbidden; al-Qāḍī ʿIyāḍ reports that only 'some' read the ban as mere dislike."

### K-15. Mutilation: the note on point 18 says the letter is "stronger than its source"; the note on §18 says the source forbids it; the verdict line contradicts itself (A)

Parts in conflict:
- es-18-mutilation, verdict_line "Accurate in both versions, but stronger than its source; the Arabic is wider", wrong_in=none, title "the letter's own source, as al-Nawawī reads it, says 'disliked'".
- ef-f-muthla: "Mutilation of corpses: the Ḥanafī manual forbids it ... Accurate in both versions".

Evidence (read): al-Nawawī, Sharḥ Muslim 12/37 (https://shamela.ws/book/1711/2605): «تحريم الغدر وتحريم الغلول وتحريم قتل الصبيان إذا لم يقاتلوا وكراهة المثلة». Sharḥ Muslim 11/154 (https://shamela.ws/book/1711/2497), on the ʿUranīs, reporting al-Qāḍī: «وقال بعضهم النهي عن المثلة نهي تنزيه ليس بحرام» ("some said the ban on mutilation is a ban of mere dislike, not a prohibition"), i.e. the dislike reading is the view of "some". The hadith itself is the prohibitive «ولا تمثلوا».

Which side is right: "forbidden" has support (the hadith's imperative, the Hidāya, those whom ʿIyāḍ contrasts with "some"); al-Nawawī's 12/37 wording is milder. The verdict cannot be both "accurate" and "stronger than its source" (A3 I0859, confirmed).

Fix: es-18-mutilation verdict_line -> "Accurate in both versions; the commentator on the letter's source words it more mildly; the Arabic is wider". Title -> "Point 18: forbidden in the hadith and the Hidāya; al-Nawawī words it as 'disapproved'". Body, after «كراهة»: "; elsewhere (11/154) he reports through al-Qāḍī ʿIyāḍ that only 'some' read the ban as mere dislike".

### K-16. Chain standards: a report is rejected for an unnamed informant on one side and a chainless list is used as proof on the other (A, double standard)

Parts in conflict:
- aud-f2-amnesty rejects "Go, you are free" because Ibn Isḥāq introduces it with «فحدثني بعض أهل العلم» (an unnamed informant) and it is muʿḍal.
- sira-badr-two casts doubt on the letter's account of al-Naḍr because Ibn Isḥāq has it «كَمَا أَخْبَرَنِي بَعْضُ أَهْلِ الْعِلْمِ مِنْ أَهْلِ مَكَّةَ», yet aud-f2-single-soldier's title and body use al-Naḍr's and Abū ʿAzza's killings as established, citing only Ibn Qudāma's statement «وهذه قصص عمت واشتهرت» and Ibn ʿĀshūr's list, with no chain for Abū ʿAzza.
- sira-abubakr-burning states the right rule: "chain grounds cannot keep one and drop the other."
- rd-heads-displayed uses al-Zuhrī (a Successor, no chain) for the letter's side while grading the Ibn Isḥāq report against it (A3 I3790).

Fix:
- aud-f2-single-soldier: after "'and killed Abū ʿAzza at Uḥud'" add "(Ibn Qudāma gives these without chains; the Qurayẓa verdict is in al-Bukhārī, ʿUqba's killing has a sound chain in Abū Dāwūd no. 2686, al-Naḍr's rests on Ibn Isḥāq's unnamed informants, and Abū ʿAzza's on reports whose chains were not graded here)".
- rd-heads-displayed: after al-Zuhrī's quotation add "(a Successor's statement, without chain)".
- aud-f2-amnesty: no change; it is the standard the others should meet.

### K-17. Ibn Masʿūd's "Sunna" on envoys, Muslim no. 96, Ibn ʿĀshūr's "dominion", al-Qārī's gloss: four recurring quotations whose renderings differ in meaning or speaker (A, translation, speaker)

- Muslim no. 96, «أَفَلَا شَقَقْتَ عَنْ قَلْبِهِ حَتَّى تَعْلَمَ أَقَالَهَا أَمْ لَا». es-09-takfir: "did you cut his heart open to know whether he meant it?"; cmp-accurate-renderings (the letter's English, judged accurate): "why did you not split open his heart [to see]?". «أفلا» is a reproach ("why did you not"), and the subject of «أقالها» is the heart (al-Nawawī reads it so). Fix es-09-takfir -> "why did you not cut open his heart, so as to know whether it said it or not?" (link https://shamela.ws/book/1727/238).
- Ibn ʿĀshūr 3/26, «أبطل الله القتال على الدين وأبقى القتال على توسيع سلطانه». late-origin-2-256: "God annulled fighting for religion and kept fighting to expand His dominion"; app_ibnashur: "God abolished fighting over religion and kept fighting to extend its dominion". Read (https://shamela.ws/book/9776/1282): the same paragraph speaks of «الدخول تحت سلطان الإسلام» ("entering under the dominion of Islam"), so «سلطانه» most naturally refers to Islam; "God's dominion" is grammatically possible. «القتال على الدين» is fighting over religion, i.e. to make people accept it. One form for both places: "God abolished fighting [people] over religion and kept fighting to extend its dominion [Islam's]".
- «فمضت السنة أن الرسل لا تقتل». ref-ahmad-6-306-emissaries: "so the Sunna was established that envoys are not killed" (right); cmp-accurate-renderings accepts the letter's "the Sunnah continues that emissaries are never killed". "never" is the letter's addition. Fix cmp-accurate-renderings: add "(the English adds 'never'; «مضت السنة» is 'the practice was established')".
- «ثم الأظهر في معنى الحديث إن صح مبناه أن يحمل على أن المراد بالوطن الجنة». cmp-s23-watan credits it to Kashf al-khafāʾ no. 1102 (al-ʿAjlūnī); rd-q4-66-hypocrites to al-Qārī p. 181. Read: al-Qārī, al-Asrār al-marfūʿa p. 181 (https://shamela.ws/book/6056/181) has the sentence; Kashf 1/399 (https://shamela.ws/book/9576/416) says «كذا نقله القاري ثم عقبه بقوله», i.e. al-ʿAjlūnī quotes al-Qārī. Speaker fix in cmp-s23-watan: "Kashf al-khafāʾ no. 1102, 1/398-399" -> "al-Qārī, al-Asrār al-marfūʿa p. 181, quoted by al-ʿAjlūnī, Kashf al-khafāʾ no. 1102, 1/398-399".

### K-18. Mujāhid on Q 2:193: "none of them makes it a ban" against the prohibitive wording the same note quotes (A)

Parts in conflict: asb-2-190-omits: "The rule has early holders, as a minority, and none of them makes it a ban", then quotes Mujāhid «لا تقاتلوا إلا من قاتلكم». cmp-s8-fitna offers the same words as "early support the letter could have cited"; asb-2-193-desist as "the best defence".

Evidence (read): al-Ṭabarī 3/574 (https://shamela.ws/book/43/1710): «وقال آخرون: معنى قوله: فلا عدوان إلا على الظالمين: فلا تقاتل إلا من قاتل ... عن مجاهد: فإن انتهوا فلا عدوان إلا على الظالمين يقول: لا تقاتلوا إلا من قاتلكم». It is a prohibition, glossing the clause on those who have desisted.

Fix (asb-2-190-omits): "The rule has early holders, as a minority, and none of them makes it a ban." -> "The rule has early holders, as a minority. Al-Thawrī denied only that fighting is obligatory; Mujāhid words it as a ban, «لا تقاتلوا إلا من قاتلكم» ('do not fight anyone except those who fight you'), but as a gloss on 'if they desist' in 2:193, not on 2:190, which he reads as a general order to fight (al-Ṭabarī 3/562)." Use the same English for Mujāhid's words in all three notes (Part R, G33).

### K-19. "Choose the more merciful opinion": the section verdict names al-Rāzī as its holder; one note says al-Rāzī records it; another names Ibn al-Humām as its one advocate (A, speaker)

Parts in conflict: sections_final s4 "a recorded minority uṣūl view (al-Rāzī)"; aud-method-merciful "Al-Rāzī records it: «قال قوم ...»" and "a serious advocate, the Ḥanafī Ibn al-Humām"; es-03-oversimplify "a minority method, with one Ḥanafī advocate, Ibn al-Humām".

Evidence (read): al-Maḥṣūl 6/159-160 (https://shamela.ws/book/2022/2152, /2153): «قال قوم يجب على المكلف الأخذ بأخف القولين»; al-Rāzī reduces it to his own principle «الأصل في الملاذ الإباحة وفي الآلام الحرمة» and rejects the "lesser amount" argument for it («قلنا هذا ضعيف»). So he reports it from "some", partly grounds it, and rejects one argument.

Fix: s4 "a recorded minority uṣūl view (al-Rāzī)" -> "a minority uṣūl view, reported by al-Rāzī from 'some' and allowed by the Ḥanafī Ibn al-Humām". es-03-oversimplify "with one Ḥanafī advocate, Ibn al-Humām" -> "reported by al-Rāzī from 'some' and defended by the Ḥanafī Ibn al-Humām".

### K-20. The prayer test for rebellion: one note faults it; it is the answer in the hadith another note calls correctly quoted (A)

Parts in conflict: rec-onrecord-rebellion ("no admission and no prayer test in the Saudi rulings", partly against the letter); es-21-rebellion (the Arabic «ما أقام الصلاة» correctly means 'as long as he establishes the prayer'); rd-s21-refs-accurate (the obedience hadiths "quoted correctly"). The prayer test is Mohammed's answer in Muslim no. 1855: «أفلا ننابذهم بالسيف؟ فقال: لا، ما أقاموا فيكم الصلاة» (A3 I3918/I3968; link https://shamela.ws/book/1727/4742, not re-read by me).

Fix (rec-onrecord-rebellion), after the first paragraph: "The prayer test itself has a basis: it is the answer in Muslim no. 1855 ('no, as long as they establish the prayer among you'). The Saudi rulings read here do not use it."

### K-21. §5 and §6: "two pages later" and "without exception" (C: is the charge of self-contradiction fair?)

Parts: cmp-s5-ghazali-cut: "two pages later (§6) declares the killing of innocents forbidden without exception"; s5 verdict "the absolute ban on killing innocents two pages later"; s6 verdict.

Evidence (read, en_text.md): §5 and §6 are both on letter page 10 (@p10, lines 63 and 66). §6 quotes Q 17:33 "except with due cause" and Q 6:151 "except rightfully", then says "The slaying of a soul, any soul, is haraam".

Which side is right: the tension with al-Ghazālī's shield case is real (A3 I1729), and "any soul" supports "absolute", but the letter quotes the verses' exception, and the sections are adjacent.

Fix: cmp-s5-ghazali-cut "and two pages later (§6) declares the killing of innocents forbidden without exception" -> "and in the next section (§6), on the same page, declares that killing 'any soul' is forbidden, though the verses it quotes say 'except by right'". s5 verdict "the absolute ban on killing innocents two pages later" -> "the ban on killing 'any soul' in the next section".

### K-22. The 1,400-year rule and the black banners (C)

Parts: aud-f13c-1400-rule ("A rule that forbids applying a verse of the Qurʾān ... cannot allow applying a weak non-prophetic report ... On the letter's own standard, the appendix fails"); aud-f13c-black-banners ("Here it does exactly that"); s2 verdict ("Its rule against applying a verse ... is broken by its own appendix").

Evidence (read): the letter's rule (en_text.md line 51) concerns "a specific verse from the Qur'an", and it allows the softer "this is of God's promise". The appendix applies a saying of ʿAlī, not a verse.

Which side is right: the charge holds by analogy (a fortiori: if a verse may not be so applied, a weak non-prophetic report may not either), not literally. aud-f13c-1400-rule already argues it a fortiori; aud-f13c-black-banners overstates.

Fix: aud-f13c-black-banners "Here it does exactly that with a weak report" -> "Here it does the same, a fortiori, with a weak report"; s2 "is broken by its own appendix" -> "is broken, by its own logic, in its appendix".

### K-23. A verdict that says one version is wrong and marks neither (A)

cmp-s22-size: verdict_line "The two versions contradict each other; at least one is wrong", wrong_in=none. The chip then says "neither wrong". Fix: verdict_line -> "The two versions contradict each other; which figure is right was not established" and keep wrong_in=none; or set wrong_in to the version found wrong once a source for ISIS's 2014 numbers is read.

### K-24. Q 4:66 and al-Albānī (B, A3 lead, partly confirmed)

rec-onrecord-watan quotes al-Albānī, Jāmiʿ turāth al-Albānī 4/17, against the saying; A3 (I1120, I1129) reports that al-Albānī on the next lines proves from Q 4:66 that love of one's land is instinctive, the use rd-q4-66-hypocrites says "the classical critics" made against the saying. I confirmed the other side on the page: al-Qārī, al-Asrār al-marfūʿa p. 181: «فصحت معارضته بقوله تعالى {ولو أنا كتبنا عليهم أن اقتلوا}» ("so its rebuttal by 4:66 is valid"). Both uses exist. Fix (rd-q4-66-hypocrites): add "Al-Albānī, quoted in the note beside this one, uses the same verse to show that love of one's land is instinctive, though not part of faith (Jāmiʿ turāth al-Albānī 4/17-18)." (al-Albānī's 4/17-18 wording to be read on https://shamela.ws/book/36190/1581 before printing.)

---

### Part R. The 63 recurring Arabic quotations that differ between places: one form for each

Rule applied: same Arabic, same English and same citation everywhere it appears; the fuller passage may be quoted in one place and a shorter piece elsewhere, but the shared words get the same rendering. Where the difference is only a link to another edition, keep the more precise page and give the same printed reference. Substantive cases are in finding 17 (G10, G31, G52, G61), finding 18 (G33) and finding 3 (G49/G50).

| G | Arabic (start) | Places (item, note id) | One form (English; citation) |
|---|---|---|---|
| 1 | العلم المؤدي إلى الاجتهاد | I0018 sig-baghdadi-doctorate; I4621 app-ranking | "knowledge that qualifies him for ijtihad on new cases and rulings"; al-Māwardī, al-Aḥkām al-sulṭāniyya pp. 19-20 |
| 2 | صحيح فقهيا.. ولا يعارض كلام الله | I0084; I4800 | "juristically correct ... and not contrary to the word of God" (keep the ellipsis for «..») |
| 3 | لا يشترط أن يكون غواصا في بحور اللغة | I0107 es-01; I0160 es-02; I1422 NEW-juwayni-mukhtar | "it is not required that he be a diver in the seas of language, going deep into it"; al-Burhān 2/869 (¶1491-1492) in all three |
| 4 | إلى إيجاب إسقاط التكليف جملة | I0188 es-03; I1661 aud-method-merciful | "to requiring that legal obligation be dropped altogether"; al-Muwāfaqāt 5/104-105 |
| 5 | وقتال الكفار واجب وإن لم يبدؤونا | I0212 es-04; I0322 aud-f1-defensive-schools; I0408 es-08 | "fighting the unbelievers is obligatory even if they do not attack us first"; al-Qudūrī, al-Mukhtaṣar p. 231 |
| 6 | من لكعب بن الأشرف | I0314; I2508 | same English; "al-Bukhārī no. 4037 (al-Bughā 3811)" in both |
| 7 | اغزوا باسم الله ... قاتلوا من كفر بالله | I0409 es-08; I2329 cmp-s8d-taghullu | "raid in the name of God, in the path of God; fight whoever disbelieves in God"; Muslim no. 1731 in both |
| 8 | أغار على بني المصطلق وهم غارون | I0426; I2123 | "he raided Banū al-Muṣṭaliq while they were off guard"; al-Bukhārī no. 2541 (al-Bughā 2403) |
| 9 | والحاصل أن من تكلم بكلمة الكفر | I0440; I0489; I2882 | "becomes a kāfir according to all" (not "is"); "his belief is not taken into account"; al-Baḥr al-rāʾiq 5/134 |
| 10 | أفلا شققت عن قلبه | I0500 es-09; I2794 | see finding 17: "why did you not cut open his heart, so as to know whether it said it or not?" |
| 11 | لأخرجن اليهود والنصارى | I0533 es-10; I3008 | "I will expel the Jews and the Christians from the Arabian Peninsula until I leave none but Muslims"; Muslim no. 1767 (es-10 cites it correctly; Agent 1's "Abū Dāwūd 3037" belongs to the Ukaydir report in the same sentence, read: https://shamela.ws/book/117359/2532) |
| 12 | وهذا منقطع مع ثقة رجاله | I0551; I0607 | "this is broken, though its narrators are reliable"; Fatḥ al-bārī 6/261 |
| 13 | ويجوز استرقاق الأسرى الكفار | I0645; I0674 | the fuller form "... in any era, whether they are Jews or other unbelievers" in both; Fatāwā al-Lajna al-Dāʾima, first collection 16/575 |
| 14 | فلا يجوز إنشاء استرقاق وابتداؤه | I0648; I3367 | same English; "fatwa 515, 16/573" in both |
| 15 | من بدل دينه فاقتلوه | I0700; I0723 | same; "al-Bukhārī no. 3017" (one capitalisation) |
| 16 | فهن لكم حلال إذا انقضت عدتهن | I0766; I3257 | "they are lawful to you once their waiting period is over"; Muslim no. 1456 |
| 17 | الإرشاد إلى الأدب في الثناء على الله | I0895; I0914 | "guidance to courtesy in praising God: good things are ascribed to him, not bad ones"; credit al-Khaṭṭābī, reported by al-Nawawī, Sharḥ Muslim 6/59 |
| 18 | وقيل: لا بأس به، وهو المختار | I0973; I3853 | same English; "al-Durr al-mukhtār 2/237" in both |
| 19 | نص آية أو خبر صحيح لا يحتمل التأويل | I1032; I3945 | "the text of a verse or a sound report that admits no other interpretation"; al-Khaṭṭābī, quoted by Ibn Ḥajar, Fatḥ al-bārī 13/8, in both |
| 20 | إلا أن تروا كفرا بواحا | I1039; I3910 | "unless you see open unbelief (kufr bawāḥ) for which you have a proof from God"; al-Bukhārī no. 7056, one link (735/10626) |
| 21 | مما يقطع به أن الإجماع ليس شرطا | I1055; I1096 | same English; "Ghiyāth al-umam ¶82, p. 67" in both |
| 22 | ولا يشترط اتفاق أهل الحل والعقد | I1079; I1095 | "is not a condition" (يشترط = made a condition); "al-ʿAzīz sharḥ al-Wajīz 11/72-73" in both |
| 23 | لا تنعقد إلا بجمهور أهل العقد والحل | I1092; I4068 | same English; add "al-Aḥkām al-sulṭāniyya p. 23" to I4068 |
| 24 | ثلاث للمهاجر بعد الصدر | I1136 es-23; I4295 rd-medina-emigrants | "three [days] for the emigrant after the ṣadar [the departure from Minā at the end of the pilgrimage]"; al-Bukhārī no. 3933 (al-Bughā 3718) |
| 25 | وهذا في وقت كانت الهجرة فريضة | I1163; I4346 | shared clause "then that was abrogated after the conquest" (same); no change |
| 26 | واستثنى في معراج الدراية | I1165 ef-origin-hijra; I1205; I4348 | full English as in I1205; cite "al-Baḥr al-rāʾiq 1/368, reported in al-Mawsūʿa 42/185" (I1165's link /27781 is 42/181; use /27788) |
| 27 | وحكم الهجرة باق | I1207; I4340 | "the ruling of emigration remains and does not end until the Day of Resurrection, in the view of the generality of the people of knowledge"; al-Mughnī 9/294 |
| 28 | لا تنقطع الهجرة حتى تنقطع التوبة | I1217; I4343 | "emigration does not end until repentance ends"; add "Abū Dāwūd no. 2479" and its grading to I4343 |
| 29 | وعبروا عن جملة ذلك | I1419; I1439 | "they summed all this up by saying: the mufti is one who independently knows the rulings of the Sharia by text and by inference"; al-Burhān 2/869 |
| 30 | فإما نادر وإما معدوم | I0163; I1513; I1561 | "either rare or non-existent"; Majmūʿ al-fatāwā 13/341 in all three; add the English to I1561 |
| 31 | فمضت السنة أن الرسل لا تقتل | I1820; I2795 | see finding 17: "so the practice was established that envoys are not killed" |
| 32 | فإننا لو قتلنا رسلهم | I0298; I1770 | same English for the shared clause; al-Mughnī 9/244 |
| 33 | لا تقاتلوا إلا من قاتلكم | I1846; I1997; I2308 | "do not fight anyone except those who fight you" (keep the prohibitive form; see finding 18); al-Ṭabarī 3/574 |
| 34 | واجب وإن لم يبدءونا | I2007; I2094 | "[fighting them] is obligatory even if they do not attack us first"; Fatḥ al-qadīr 5/441 in both |
| 35 | لأن القتال هو لمن يقاتلنا إذا أردنا إظهار دين الله | I0412; I2100; I2174; I2206 | same English; "Majmūʿ al-fatāwā 28/354" in all four |
| 36 | فكان الثوري يقول | I1845; I2156 | same English; Sharḥ al-Siyar al-kabīr 1/187 |
| 37 | فأبو حنيفة رأى أن الكفر مطلقا | I2165; I2207 | same; "Majmūʿ al-fatāwā 20/101-102" in both |
| 38 | فإن الفرض على أهل كل ناحية | I2236; I2272 | "the duty on the people of every region is to fight the enemies nearest them rather than those farther away"; al-Ṭabarī 14/574-575 in both |
| 39 | وقالوا: لا يجوز قتل الأسير | I2417; I2440 | same; Jāmiʿ al-bayān (Turkī) 21/185 |
| 40 | فلإمام المسلمين الحكم فيمن أسر منهم | I0647; I2458 | "the Muslims' imam rules on their captives by release, ransom, killing or enslavement"; Fatāwā al-Lajna 16/573 (add to I2458) |
| 41 | باب جواز قتل النساء والصبيان في البيات | I2678; I2691 | "chapter: the permissibility of killing women and children in a night raid without aiming at them"; al-Nawawī, Sharḥ Muslim 12/49 |
| 42 | هم من آبائهم أي لا بأس بذلك | I2679; I2692 | fuller form in both; Sharḥ Muslim 12/49 |
| 43 | قال بعض أصحابنا لا يكفر | I0447; I0448; I2822; I2833 | "some of our colleagues said he does not become a kāfir, because kufr belongs to the inner self (al-ḍamīr) ... others said he does, and that is the correct view in my judgement, because he made light of his religion"; credit "the author of al-Jāmiʿ al-aṣghar, quoted in al-Baḥr al-rāʾiq 5/134 and Radd al-muḥtār 4/224" in both notes |
| 44 | فهذا كافر وإن نطق بالشهادتين | I2861; I3927 | same; "Fatāwā al-Lajna al-Dāʾima 2/69-70" in both |
| 45 | ولا نجدد ما خرب من كنائسنا | I1698; I3018 | same English for shared clauses; one link for Aḥkām ahl al-dhimma 2/272 (check whether the quoted lines are on /917 or /918 and use that one) |
| 46 | فصالحهم عمر ... أن لا ينصروا أولادهم | I1699; I3159 | "he stipulated that they not raise their children as Christians" (نصّر = make Christian; "baptise" narrows it); al-Amwāl no. 71 |
| 47 | فلا تقبل منهم الجزية | I0609; I3227 | "jizya is not accepted from them, and nothing but Islam is accepted from them"; al-Mughnī 9/212 |
| 48 | صدوق يخطئ كثيرا | I3468; I3516 | "truthful, makes many mistakes; he was a Shīʿī and a mudallis"; Taqrīb no. 4616 |
| 49 | فلما أجليت بنو النضير | I3465; I3474; I3534 | same English; cite "al-Ṭabarī no. 5812, 5/408; Abū Dāwūd no. 2682" in both notes; delete the duplicate first-paragraph version in aud-f7-dating (A3 I3465) |
| 50 | وذلك لما دخل الناس في الإسلام | I3467; I3515 | same; "al-Ṭabarī no. 5832, 5/414" in both |
| 51 | هذا ما يظهر لنا | I3538; I5225 | "this is what appears to us"; al-Taḥrīr 3/27 |
| 52 | أبطل الله القتال على الدين | I3547; I5217 | see finding 17 |
| 53 | البكر البالغة، له إجبارها أيضا | I0754; I3625 | fuller form in both: "on the sound view of the school, without qualification ... and most of the school's authorities hold it"; al-Inṣāf 8/55 |
| 54 | لا تحمل إلي رأس | I0869 es-18-mutilation; I3789 | "Following the custom of Persia and Byzantium?! Let no head be carried to me"; cite Ibn al-Mundhir, al-Awsaṭ 6/408 in es-18-mutilation too (its Sources list only al-Mughnī 8/304, which concerns retaliation) |
| 55 | ففي ذلك أدل الدليل | I0910; I3807 | "the clearest proof against those who deny that God has any part in the acts of his creatures"; al-Ṭabarī 13/441 (es-19-evil-acts cites it correctly; give it a link there) |
| 56 | خشي، أو خشي، أن يتخذ مسجدا | I0982; I3869 | "he feared, or it was feared, that it would be taken as a masjid (a place of worship)"; al-Bukhārī no. 1390 in both (es-20-graves also cites 435) |
| 57 | إنما كانت بيعة أبي بكر فلتة | I1105; I4088 | "the pledge to Abū Bakr was a falta (a hasty, unconsidered act), and it went through. It was indeed so, but God warded off its harm"; al-Bukhārī no. 6830 (al-Bughā 6442), one link |
| 58 | الذين هم أهل القدرة والشوكة | I4075; I4125 | "who were the people of power and armed strength"; Minhāj al-sunna 1/529-530 (I4075 is al-Zuḥaylī quoting it, 8/6172: say so) |
| 59 | فقالت طائفة: لا تنعقد إلا بجمهور | I1093; I4070; I4162 | "this view is refuted by the pledge to Abū Bakr"; "most" -> "the majority" in I4162 |
| 60 | حب الوطن من الإيمان، لم أقف عليه | I1125; I4201 | "I have not come across it; its meaning is sound"; al-Maqāṣid al-ḥasana no. 394, 2/404 |
| 61 | ثم الأظهر في معنى الحديث | I4212; I4264 | see finding 17 (speaker: al-Qārī) |
| 62 | فصح بهذا أن من لحق بدار الكفر | I4179; I4353 | "so it is established that whoever joins the abode of unbelief and war by choice, making war on the Muslims near him, is by that act an apostate"; al-Muḥallā 12/125 in both |
| 63 | فإن لم يكن جامعا للشرائط | I0023; I4628 | "if he does not meet the conditions, being a fāsiq (open sinner) or ignorant, there are two views, the sounder being that it is contracted"; Rawḍat al-ṭālibīn 10/46 |

---

### Part S. Agent 3 consistency and symmetry items (171): status

Collected from 03-application-*.json (kind "consistency" 105, "symmetry" 66). Many repeat across items (the same issue on 2 to 5 items).

Re-read on the page by me and confirmed (used above): I0024 (Riḍā p. 45), I0439/I0440/I0462 (Ibn Nujaym 5/135), I0859/I0863 (al-Nawawī 11/154), I1006 (Mawsūʿa 31/227), I2641 (ṭulaqāʾ vs amān), I2770/I2771 (al-Haythamī), I3326 (al-Bidāya 5/305), I3490/I5080/I5121/I5223/I5224 (al-Ṭabarī 5/414-415), I4319/I4322/I4323/I4327 (Musnad 6/306), I4514/I4518/I4522/I4599/I4602/I4754 (counts), I4627/I4634/I4635 (Abū Yaʿlā p. 20), I1827 (s8 verdict), I1844/I1997 (Mujāhid), I4988 (Ibn Bāz 3/196), I5261, I5278, I5291, I5251 (glossary), I5395/I5397 (citation table gradings), I3641 (Kashf 2/49), I1468 (Siyar 9/26), I1729 (§5/§6), I1737/I1740/I1744/I1745 (Iʿlām 3/13-17).

Corrected: I3726 (famine report "broken chain"): Ibn al-Qayyim's route names its links; see finding 5.

Accepted as leads, not re-read by me (Agent 3 gives page links; to be read before printing): I0119 (Muʿādh report), I0189, I0333, I0464, I0524, I0553/I0558/I0597 (Magians), I0620, I0653, I0730, I0742, I0821, I0835, I0907, I0920, I1007, I1063, I1105, I1120/I1129, I1152, I1247, I1257, I1275, I1350, I1388/I1396, I1458, I1551, I1587, I1626, I1627, I1695-I1702 (al-Amwāl no. 70), I1865, I1872, I1908, I1945, I2117, I2177, I2204, I2218, I2242, I2379, I2388, I2423, I2565, I2638, I2894, I3002, I3024/I3170 (Pact of ʿUmar standard), I3120, I3162, I3225, I3237, I3297, I3330, I3366, I3409, I3465, I3479, I3508, I3518, I3600, I3619, I3636, I3685, I3711, I3736, I3788, I3790, I3861, I3878, I3918, I3948, I3968, I3975, I4003, I4018, I4051, I4054, I4062, I4085, I4108-I4110, I4167/I4168/I4171, I4221, I4261, I4343, I4363, I4606/I4608/I4770/I4772/I4776 (Gomaa's own explanation), I4642, I4675/I4876, I4688/I4717/I4732 (rubric), I4824/I4826 (al-Kubaisi retraction), I4900, I5050/I5083, I5193/I5196, I5238/I5275, I5288.

Two Agent 3 items need care before use: I4261 (al-Qārī "بل يكفي غالبا", p. 182, not read; on p. 181 al-Qārī says the rebuttal by Q 4:66 is valid, see finding 24) and I1007 (whether the Assad government falls under the letter's kufr clause is argued, not sourced on a page).


---

## Section 3. Redline and build fixes

### 3a. Redline fixes (the red corrections drawn on the letter's text)

All 57 redlines were read against the letter's Arabic. The citation, date and name redlines are right. Of 28 translation redlines, 23 are accurate; these need a change:


All 57 redlines were read against `ar/*.txt`. The citation, date and name redlines are right. Translation redlines: 28 checked; 23 are accurate; the five below need a change (Agent 3 had already flagged R3 and R4, and R5 partly).

| # | Note | Letter's Arabic | Redline now | Problem | Proposed fix | Sev |
|---|---|---|---|---|---|---|
| R1 | cmp-s10-saghirun | «حتى يعطوا الجزية عن يد وهم صاغرون» (Q 9:29) and «الجزية التي تؤخذ عن يد وهم صاغرون» | 'readily being subdued' -> 'humbled, abased' (occurrence: all) | The strike occurs twice; in both, 'readily' renders عن يد. The fix drops عن يد entirely, so the redlined verse reads 'until they pay the jizya tribute, humbled, abased'. The note itself discusses عن يد (al-Ṭabarī: paid to one who overpowers, طائعا له أو كارها). | fix: 'by hand (ʿan yad), in abasement' (keeps the disputed phrase without choosing a gloss) | 2 |
| R2 | cmp-intro-fabrication | «وإن شاء الله لا يكون هذا تقوّلاً عليكم بأي افتراء أو سوء فهم» | 'God willing, this contains no fabrication or misunderstanding.' | Drops تقوّلاً عليكم. تقوّل عليه = to put words in someone's mouth, as in Q 69:44 «ولو تقوّل علينا بعض الأقاويل» (lexicon entry not opened in this pass). The note body itself translates it correctly ('none of this falsely attributes anything to you'). | fix: 'God willing, none of this falsely attributes anything to you through fabrication or misunderstanding.' | 1 |
| R3 | cmp-s8-fitna | «حتى لا تكون فتنة» (Q 2:193) | 'sedition' -> 'fitna (unbelief)' (occurrence: all) | One-sided. The classical readings are both shirk/unbelief (al-Ṭabarī from Ibn ʿAbbās) and persecution: Ibn ʿUmar in al-Bukhārī 4513/4650 glosses the fitna as a Muslim «يفتن في دينه إما قتلوه وإما يعذبونه», and Ibn Ḥajar explains it so, Fatḥ 8/310 (https://shamela.ws/book/1673/4657). Lisān 13/319 gives both (Agent 3, I1985). The page's own notes already give Ibn ʿUmar's persecution reading (al-Ṭabarī 3/574 quote, and the origins appendix row '2:193: fitna is persecution'), so the redline contradicts the page. | fix: 'fitna (unbelief or persecution; the exegetes differ)' | 2 |
| R4 | cmp-s9c-deeds | «... إذا كان عملاً عليه اختلاف بين المسلمين» | 'particularly when' -> 'only when' | 'only' over-strengthens a plain conditional (Agent 3, I2895, agreed). | fix: 'when' | 1 |
| R5 | cmp-s13-jabr | «لأجبر الناس على أدق تفاصيل دينه رغما عنهم» | 'obliged them' -> 'compelled them' | Right word, but the English also lacks رغما عنهم, which is what makes it jabr. | fix: 'compelled people, against their will,' | 1 |
| R6 | cmp-s11-mukadhdhib | «من كل عابد وثن أو نار أو جاحد أو مكذب» | 'agnostics' -> 'deniers' | Leaves 'unbelievers and deniers' for جاحد / مكذب. Classically الجاحد is one who denies what he knows, المكذّب one who calls the message a lie. | fix: 'deniers and those who give the lie [to the message]' (or keep 'deniers' and change 'unbelievers' to 'rejecters') | 1 |

Checked and accurate (no change): majority (أغلب), longed to be rid of (تشوّف الشرع إلى الخلاص منه), mosque (masjid), conditions of ijtihad, sincere goodwill (naṣīḥa), not ḥākimiyya (Agent 3 prefers 'rulership'; either is defensible), synonymy (ترادف) x2, 'what falls within the rank of necessities' (الواقع here is the participle 'what falls', not 'reality': the note's point), ḥirāba, do not steal from the spoils (لا تغلّوا, ghulūl), children (ذراري), deacons, ṭulaqāʾ, by default (al-aṣl), cast doubt on (يشكك; modern sense, but the letter is modern Arabic), war captives (sabāyā), 'some of his' (partitive من), 'in matters which are between...' , in circumstances of hardship (قسوة; 'harsh circumstances' is closer and keeps the ambiguity, optional), the conclusive proof (الحجة البالغة), such an act being kufr, [not in ʿUmar's words], do not emigrate to them, as long as he establishes the prayer (ما أقام الصلاة), Belonging (الانتماء; classically انتمى = to trace one's descent to, the modern sense 'belonging' fits a modern letter).

Two non-translation redline notes: (a) cmp-sum24-hijra fixes one reading of an ambiguous phrase (Agent 3, I1143, agreed); (b) the Arabic redlines on the letter's own text (ref-bukhari-4369-usama, cmp-s9c-ibnabdalwahhab) alter the letter's Arabic; Agent 3 asks for them to be comments. Agreed: show them as margin corrections, not as edits of the quotation.

### 3b. Page build fixes

- **B-1 (severity 2).** 106 entries in the Sources lists of 37 notes contain raw `<a href=...>` markup that the build escapes, so readers see literal code (139 places). Fix once in `build.py` (render Sources entries as links). This replaces about 100 separate minor items.
- **B-2 (severity 2).** Internal editing remarks are visible to readers: "(corrected 20 Dec 2026 ...)" in Sources lists (notes 131 and others), and "The person's two examples are weaker." in note 28. Remove them or reword in the page's voice.
- **B-3 (severity 2).** Note asb-88-109-abrogated shows an unrendered template call, `{AR("مكية كلها بإجماعهم")}`, as literal text. Render the Arabic.
- **B-4 (severity 1).** 76 Sources entries link to a Shamela book's home page, not the page. The exact pages are given in `minor-changes.md`.
- **B-5 (severity 1).** Three notes appear out of numeric order (note 7 after note 59, note 40 after note 189, note 205 after note 213). Renumber or reorder.
- **B-6 (severity 1).** Range links like ".../2207-2208" do not open; link the first page and print the range.


---

