# Trace-back: 2:256 dated "after the Conquest", the "1400 years" rule on 24:55, and "kufr requires the intention of kufr"

Scope: three claims of the 2014 "Open Letter to al-Baghdadi". For each: the letter's words, the chain from latest to earliest, where the claim first appears, a verdict ((a) found in the earlier source as stated; (b) altered on the way; (c) no earlier source, first appears as a named author's own inference or assertion), and what the earliest source says. "Lie" here means a statement that departs from what the sources say, whatever the motive; no claim about intent is made.

Files: OpenITI digitised texts of Shamela editions. Each quotation is followed by a link to the exact Shamela page (or pages) where it stands; each link was fetched with curl on 2026-12-19 and the quoted words were matched on that page (harakat and eulogy formulas stripped). Volume/page are those of the linked Shamela edition. English renderings give the meaning; where the literal wording matters it follows in brackets as [lit. '...']. Paths: `oiti2/f/*` and `t/*` (lead researcher), `oiti3/coer/*` (fetched for this trace). Every Arabic quotation below is the output of the `q.py cut` command printed beside it, run from /home/user/w.

---

## Claim 1. Q 2:256 "was revealed after the Conquest of Mecca", "it is known"

**Letter.** EN (en.txt l. 810-811): "It is known that the verse: 'There is no compulsion in religion' was revealed after the Conquest of Mecca, hence, no one can claim that it was abrogated." AR (ar.txt l. 571-572, OCR): «ومن المعلوم أن آية لا إكراه في الدين ... نزلت بعد فتح مكة؛ فلا يستطيع أحد أن يقول بأنها منسوخة». No source is given.

### 1.1 The only explicit post-Conquest dating: Ibn ʿĀshūr (d. 1393/1973)

Ibn ʿĀshūr, al-Taḥrīr wa-l-tanwīr, on 2:256, 3/26-27 · Shamela 9776

`q.py cut oiti2/f/ibnashur "وقد تقرر في صدر الإسلام قتال المشركين على الإسلام" "فنسخت حكم القتال على قبول الكافرين الإسلام"`

Shamela page: [3/26](https://shamela.ws/book/9776/1282)

> وقد تقرر في صدر الإسلام قتال المشركين على الإسلام، وفي الحديث: «أمرت أن أقاتل الناس حتى يقولوا لا إله إلا الله فإذا قالوها عصموا مني دماءهم وأموالهم إلا بحقها» . ولا جائز أن تكون هذه الآية قد نزلت قبل ابتداء القتال كله، فالظاهر أن هذه الآية نزلت بعد فتح مكة واستخلاص بلاد العرب، إذ يمكن أن يدوم نزول السورة سنين كما قدمناه في صدر تفسير سورة الفاتحة لا سيما وقد قيل بأن آخر آية نزلت هي في سورة النساء [176] يبين الله لكم أن تضلوا الآية، فنسخت حكم القتال على قبول الكافرين الإسلام

"Fighting the polytheists until they accept Islam [lit. 'over Islam'] was established early in Islam, and in the ḥadīth: 'I have been commanded to fight people until they say there is no god but God; once they say it, their blood and property are protected from me, except by its due.' It is not possible that this verse came down before fighting began at all, **so the most likely conclusion (fa-l-ẓāhir) is that this verse came down after the Conquest of Mecca** and the taking of Arabia, since the revelation of a sūra can go on for years, as we set out at the start of the tafsīr of al-Fātiḥa, especially as it has been said that the last verse to come down is in Sūrat al-Nisāʾ [176], 'God makes [this] clear to you lest you go astray'. So it abrogated the rule of fighting until the unbelievers accept Islam."

`q.py cut oiti2/f/ibnashur "هذا ما يظهر لنا في معنى الآية" "ولأهل العلم قبلنا فيها قولان"`

Shamela page: [3/27](https://shamela.ws/book/9776/1283)

> هذا ما يظهر لنا في معنى الآية، والله أعلم. ولأهل العلم قبلنا فيها قولان

"This is how the meaning of the verse appears to us [lit. 'what appears to us'], and God knows best. The scholars before us held two views on it." (He then gives: abrogated (Ibn Masʿūd, Sulaymān b. Mūsā), or in force but restricted to jizya-payers (al-Shaʿbī, Qatāda, al-Ḥasan, al-Ḍaḥḥāk, al-Shāfiʿī).)

He names no source for the date. Each support he gives is checked below.

**(a) "As we set out at the start of the tafsīr of al-Fātiḥa."** The Fātiḥa preface (1/131-136) does not say that a sūra's revelation can last years. It says only that some held al-Fātiḥa was the first sūra revealed whole, unlike al-Qalam:

`q.py cut oiti2/f/ibnashur "وقال بعضهم هي أول سورة نزلت كاملة" "بخلاف سورة القلم"`

Shamela page: [1/135](https://shamela.ws/book/9776/166)

> وقال بعضهم هي أول سورة نزلت كاملة أي غير منجمة، بخلاف سورة القلم

"Some said it was the first sūra revealed complete, that is, not in instalments, unlike Sūrat al-Qalam." (1/135)

The discussion he means is in his own Eighth Introduction (al-muqaddima al-thāmina), 1/80-81, which he cites correctly elsewhere (see (b)):

`q.py cut oiti2/f/ibnashur "لأنه قد يكون سبب وضعها في موضعها" "عقب آخر آية انتهى إليها النزول"`

Shamela page: [1/81](https://shamela.ws/book/9776/112)

> لأنه قد يكون سبب وضعها في موضعها أنها قد نزلت على سبب وكان حدوث سبب نزولها في مدة نزول السورة التي وضعت فيها فقرئت تلك الآية عقب آخر آية انتهى إليها النزول

"For the reason a verse stands where it does may be that it came down on an occasion that happened while the sūra in which it was placed was being revealed, so it was recited after the last verse that had been reached."

So the cross-reference points to the wrong place. More to the point, the passage it should point to states a general possibility (a sūra could stay open for years). It says nothing about when 2:256 came down.

**(b) "It has been said that the last verse to come down is in al-Nisāʾ [4:176]."** This is al-Barāʾ b. ʿĀzib's report, given by al-Bukhārī and Muslim according to al-Suyūṭī. It concerns a verse in another sūra, so it says nothing about how long al-Baqara stayed open. The reports that do bear on al-Baqara name 2:278-281, verses inside al-Baqara:

al-Suyūṭī (d. 911), al-Itqān, al-nawʿ al-thāmin, 1/101-102 · Shamela 11728

`q.py cut oiti2/f/itqan "فروى الشيخان عن البراء بن عازب" "آخر آية نزلت آية الربا"`

Shamela page: [1/101](https://shamela.ws/book/11728/94)

> فروى الشيخان عن البراء بن عازب قال: آخر آية نزلت: {يستفتونك قل الله يفتيكم في الكلالة} وآخر سورة نزلت براءة. وأخرج البخاري عن ابن عباس قال: آخر آية نزلت آية الربا

"Al-Bukhārī and Muslim report that al-Barāʾ b. ʿĀzib said: the last verse revealed was 'They ask you for a ruling; say: God gives you a ruling about kalāla' and the last sūra revealed was Barāʾa. Al-Bukhārī reports that Ibn ʿAbbās said: the last verse revealed was the verse of usury." (Al-Suyūṭī goes on to list Ibn ʿAbbās via ʿIkrima, Saʿīd b. Jubayr and others for 2:281.)

`q.py cut oiti2/f/itqan "وقول البراء: آخر ما نزل" "أي في شأن الفرائض"`

Shamela page: [1/102](https://shamela.ws/book/11728/95)

> وقول البراء: آخر ما نزل: {يستفتونك} ، أي في شأن الفرائض

"Al-Barāʾ's statement 'the last revealed was "They ask you"' means: concerning inheritance shares."

In his own introduction to al-Baqara (1/201-202), Ibn ʿĀshūr uses the report that does bear on al-Baqara:

`q.py cut oiti2/f/ibnashur "على أنه قد قيل إن قوله" "فتنزل في أثناء مدة نزولها سور أخرى"`

Shamela page: [1/202](https://shamela.ws/book/9776/233)

> على أنه قد قيل إن قوله: واتقوا يوما ترجعون فيه إلى الله [البقرة: 281] الآية هو آخر ما نزل من القرآن، وقد بينا في المقدمة الثامنة أنه قد يستمر نزول السورة فتنزل في أثناء مدة نزولها سور أخرى

"It has been said that 'And fear a day when you will be returned to God' [2:281] is the last of the Qurʾān revealed, and we showed in the Eighth Introduction that a sūra's revelation may go on, with other sūras revealed while it is still coming down."

Even the stronger report shows only that some al-Baqara verses are late. It does not show that 2:256 is one of them.

**(c) The occasion he reports, and what he dropped.** Later on the same verse (3/27) he gives the Anṣār occasion:

`q.py cut oiti2/f/ibnashur "وقال ابن عباس وسعيد بن جبير ومجاهد" "فأنزل الله تعالى: لا إكراه في الدين"`

Shamela page: [3/27](https://shamela.ws/book/9776/1283)

> وقال ابن عباس وسعيد بن جبير ومجاهد: نزلت هذه الآية في الأنصار كانوا في الجاهلية إذا كانت المرأة منهم مقلاتا أي لا يعيش لها ولد (1) تنذر إن عاش لها ولد أن تهوده، فلما جاء الإسلام وأسلموا كان كثير من أبناء الأنصار يهودا فقالوا: لا ندع أبناءنا بل نكرههم على الإسلام، فأنزل الله تعالى: لا إكراه في الدين

"Ibn ʿAbbās, Saʿīd b. Jubayr and Mujāhid said: this verse came down about the Anṣār. In the Jāhiliyya, when one of their women was miqlāt, that is, none of her children survived, she would vow that if a child of hers lived she would make it a Jew. **When Islam came and they became Muslims**, many sons of the Anṣār were Jews, and they said: 'We will not leave our sons; rather we will force them into Islam.' So God revealed: There is no compulsion in religion."

Here is what each of the three authorities he names actually says.

Ibn ʿAbbās (via Saʿīd b. Jubayr), Abū Dāwūd (d. 275), Sunan, no. 2682, Bāb fī al-asīr yukrah ʿalā al-islām, 3/58 · Shamela 1726

`q.py cut oiti2/f/abudawud "كانت المرأة تكون مقلاتا فتجعل على نفسها إن عاش لها ولد أن تهوده، فلما" "لا ندع أبناءنا"`

Shamela page: [3/58](https://shamela.ws/book/1726/3669)

> كانت المرأة تكون مقلاتا فتجعل على نفسها إن عاش لها ولد أن تهوده، فلما أجليت بنو النضير كان فيهم من أبناء الأنصار فقالوا: لا ندع أبناءنا

"A woman would be miqlāt [one whose children do not survive], and she would vow that if a child of hers lived she would make it a Jew. **When Banū al-Naḍīr were expelled**, there were some sons of the Anṣār among them, and they said: 'We will not leave our sons.'" (Same text in al-Ṭabarī no. 5812, 5/408.)

Saʿīd b. Jubayr himself, al-Ṭabarī no. 5818, 5/410:

`q.py cut oiti2/f/tabari "فجاء الإسلام وفيهم منهم" "يا رسول الله، أبناؤنا وإخواننا فيهم"`

Shamela page: [5/410](https://shamela.ws/book/43/2717)

> فجاء الإسلام وفيهم منهم، فلما أجليت النضير قالوا: يا رسول الله، أبناؤنا وإخواننا فيهم

"Islam came while some of them were among them; **then when al-Naḍīr were expelled** they said: 'Messenger of God, our sons and brothers are among them.'"

Mujāhid, al-Ṭabarī no. 5820, 5/411:

`q.py cut oiti2/f/tabari "كانت في اليهود بني النضير" "ففيهم نزلت هذه الآية"`

Shamela page: [5/411](https://shamela.ws/book/43/2718)

> كانت في اليهود بني النضير، (1) أرضعوا رجالا من الأوس، فلما أمر النبي صلى الله عليه وسلم بإجلائهم، قال أبناؤهم من الأوس: لنذهبن معهم، ولندينن بدينهم! فمنعهم أهلوهم، وأكرهوهم على الإسلام، ففيهم نزلت هذه الآية

"It was about the Jews of Banū al-Naḍīr, who had wet-nursed men of al-Aws. **When the Prophet ordered their expulsion**, their foster-sons from al-Aws said: 'We will go with them and follow their religion!' Their families stopped them and forced them into Islam, and it was about them that this verse came down." (No. 5821, Mujāhid via Khuṣayf, places the nursing with Banū Qurayẓa.)

The wording "Islam came … we will force them" belongs to al-Shaʿbī, whom Ibn ʿĀshūr does not name in his list. Al-Ṭabarī no. 5814, 5/408-409:

`q.py cut oiti2/f/tabari "فجاء الإسلام وطوائف من أبناء الأنصار على دينهم" "ومن أقام اختار الإسلام"`

Shamela pages: [5/408](https://shamela.ws/book/43/2715), [5/409](https://shamela.ws/book/43/2716)

> فجاء الإسلام وطوائف من أبناء الأنصار على دينهم، فقالوا: إنما جعلناهم على دينهم، ونحن نرى أن دينهم أفضل من ديننا! وإذ جاء الله بالإسلام فلنكرهنهم! فنزلت:"لا إكراه في الدين"، فكان فصل ما بين من اختار اليهودية والإسلام، فمن لحق بهم اختار اليهودية، ومن أقام اختار الإسلام

"Islam came while groups of the Anṣār's sons were following their [the Jews'] religion. They said: 'We put them in their religion only because we thought their religion better than ours. Now that God has brought Islam, we will force them [into it]!' Then came down 'There is no compulsion in religion'. That was the dividing line between those who chose Judaism and those who chose Islam: whoever joined them chose Judaism, and whoever stayed chose Islam."

The next version of the same report from al-Shaʿbī (no. 5815, 5/409) says what that "separation" was:

`q.py cut oiti2/f/tabari "فكان فصل ما بينهم، إجلاء رسول الله" "وبقي من أسلم"`

Shamela page: [5/409](https://shamela.ws/book/43/2716)

> فكان فصل ما بينهم، إجلاء رسول الله صلى الله عليه وسلم بني النضير، فلحق بهم من كان يهوديا ولم يسلم منهم، وبقي من أسلم

"What separated them was **the Messenger of God's expulsion of Banū al-Naḍīr**: whoever was a Jew and had not become Muslim joined them, and whoever had become Muslim stayed."

The probable immediate source of his paraphrase is al-Qurṭubī (d. 671), al-Jāmiʿ, 3/280. Al-Qurṭubī has the "many (kathīr) sons of the Anṣār" wording that Abū Dāwūd lacks, the "Islam came … we will force them" variant, and the list "Saʿīd b. Jubayr, al-Shaʿbī and Mujāhid":

`q.py cut oiti2/f/qurtubi "فلما أجليت بنو النضير كان فيهم كثير من أبناء الأنصار" "كان سبب كونهم في بني النضير الاسترضاع"`

Shamela page: [3/280](https://shamela.ws/book/20855/1188)

> فلما أجليت بنو النضير كان فيهم كثير من أبناء الأنصار فقالوا: لا ندع أبناءنا! فأنزل الله تعالى:" لا إكراه في الدين قد تبين الرشد من الغي". قال أبو داود: والمقلات التي لا يعيش لها ولد. في رواية: إنما فعلنا ما فعلنا ونحن نرى أن دينهم أفضل مما نحن عليه، وأما إذا جاء الله بالإسلام فنكرههم عليه فنزلت:" لا إكراه في الدين" من شاء التحق بهم ومن شاء دخل في الإسلام. وهذا قول سعيد ابن جبير والشعبي ومجاهد إلا أنه قال: كان سبب كونهم في بني النضير الاسترضاع

"When Banū al-Naḍīr were expelled, **many sons of the Anṣār were among them**, and they said: 'We will not leave our sons!' So God revealed: 'There is no compulsion in religion; right has become distinct from error.' Abū Dāwūd said: the miqlāt is a woman whose children do not survive. In one version: 'We did what we did only because we thought their religion better than ours; but now that God has brought Islam, we will force them into it.' Then came down 'There is no compulsion in religion': whoever wished joined them, and whoever wished entered Islam. **This is the view of Saʿīd b. Jubayr, al-Shaʿbī and Mujāhid**, except that he [Mujāhid] said: the reason they were among Banū al-Naḍīr was wet-nursing."

**Map of the merge.** Ibn ʿĀshūr's paraphrase takes (1) the frame of Ibn ʿAbbās's report and al-Qurṭubī's "many (kathīr)"; (2) the "when Islam came" and "we will force them" wording of al-Shaʿbī's variant; and (3) a list of authorities in which al-Shaʿbī is replaced by Ibn ʿAbbās. He adds "and they became Muslims (wa-aslamū)", which none of the sources has. He leaves out the one dating element that every named authority gives: "when Banū al-Naḍīr were expelled" (Ibn ʿAbbās, Saʿīd b. Jubayr, al-Shaʿbī in 5815-5816, Mujāhid in 5820). The expulsion of al-Naḍīr is dated to year 4 (Rabīʿ I), or before Uḥud (year 3) on the dating Riḍā attributes to al-Bukhārī; see 1.3. With that clause the report contradicts his "after the Conquest". Without it, the report reads as undated.

He also reports, two lines later (3/28), al-Suddī's occasion with its explicit early dating, without discussing how it fits his date:

`q.py cut oiti2/f/ibnashur "ولم يؤمر يومئذ بالقتال" "ثم نسخ ذلك بآيات القتال"`

Shamela page: [3/28](https://shamela.ws/book/9776/1284)

> ولم يؤمر يومئذ بالقتال ثم نسخ ذلك بآيات القتال

"He had not yet been commanded to fight at that time; then that was abrogated by the verses of fighting."

**(d) His use of Ibn al-ʿArabī.** Ibn ʿĀshūr quotes one sentence of Ibn al-ʿArabī for the jizya-restriction view: «وعلى هذا فكل من رأى قبول الجزية من جنس يحمل الآية عليه» ("on this view, whoever holds that jizya may be accepted from a kind [of unbeliever] applies the verse to it"; Ibn ʿĀshūr 3/27, https://shamela.ws/book/9776/1283). The source:

Ibn al-ʿArabī (d. 543), Aḥkām al-Qurʾān, 1/310-311 · Shamela 1464

`q.py cut oiti3/coer/ibnarabi "الثاني: أنها مخصوصة في أهل الكتاب" "تحمل الآية عليه"`

Shamela page: [1/310](https://shamela.ws/book/1464/308)

> الثاني: أنها مخصوصة في أهل الكتاب الذين يقرون على الجزية؛ وعلى هذا فكل من رأى قبول الجزية من جنس تحمل الآية عليه

"The second: it is specific to the People of the Book who are confirmed [in their religion] by paying jizya. On this view, the verse is applied to every kind [of unbeliever] from whom one holds that jizya may be accepted."

The quotation is accurate. In the same paragraph, Ibn al-ʿArabī's third view is the al-Naḍīr occasion, with the expulsion in it:

`q.py cut oiti3/coer/ibnarabi "الثالث: أنها نزلت في الأنصار" "كيف نصنع بأبنائنا"`

Shamela page: [1/310](https://shamela.ws/book/1464/308)

> الثالث: أنها نزلت في الأنصار؛ كانت المرأة منهم إذا لم يعش لها ولد تجعل على نفسها إن عاش أن تهوده ترجو به طول عمره، فلما أجلى الله تعالى بني النضير قالوا: كيف نصنع بأبنائنا

"The third: it came down about the Anṣār. When one of their women had no child that survived, she would vow that if one lived she would make it a Jew, hoping in this way that it would live long. **When God expelled Banū al-Naḍīr**, they said: 'What shall we do about our sons?'"

Ibn al-ʿArabī's own position, which comes next, is that the verse forbids only coercion to falsehood:

`q.py cut oiti3/coer/ibnarabi "المسألة الثانية: قوله تعالى: (لا إكراه): عموم في نفي إكراه الباطل" "وهل يقتل الكافر إلا على الدين"`

Shamela page: [1/310](https://shamela.ws/book/1464/308)

> المسألة الثانية: قوله تعالى: (لا إكراه): عموم في نفي إكراه الباطل؛ فأما الإكراه بالحق فإنه من الدين؛ وهل يقتل الكافر إلا على الدين

"The second question: his words 'No compulsion' are general in negating **compulsion in the cause of falsehood (ikrāh al-bāṭil)**; as for compulsion in the cause of truth (al-ikrāh bi-l-ḥaqq), it is part of religion. Is the unbeliever killed for anything but religion?"

`q.py cut oiti3/coer/ibnarabi "ثم نقله من حال الإذاية إلى العصمة" "وأمره بالدعاء بالسيف"`

Shamela page: [1/311](https://shamela.ws/book/1464/309)

> ثم نقله من حال الإذاية إلى العصمة، وعن الهوان إلى العزة، وجعل له أنصارا بالقوة، وأمره بالدعاء بالسيف

"Then he moved him from being persecuted to being protected, from humiliation to might, gave him helpers with strength, **and commanded him to call [to Islam] by the sword**."

`q.py cut oiti3/coer/ibnarabi "جواب ثان: وذلك أنهم يؤخذون أولا كرها" "فقوي اعتقاده"`

Shamela page: [1/311](https://shamela.ws/book/1464/309)

> جواب ثان: وذلك أنهم يؤخذون أولا كرها، فإذا ظهر الدين وحصل في جملة المسلمين، وعمت الدعوة في العالمين حصلت لهم بمثافنتهم وإقامة الطاعة معهم النية؛ فقوي اعتقاده

"A second answer: **they are taken by force at first**; then, once the religion prevails, he is counted among the Muslims, and the call has spread through the world, the intention comes to them through close company with them [the Muslims] and practising obedience alongside them, and his belief grows strong."

`q.py cut oiti3/coer/ibnarabi "وبهذا يستدل على ضعف قول من قال" "إنها منسوخة"`

Shamela page: [1/311](https://shamela.ws/book/1464/309)

> وبهذا يستدل على ضعف قول من قال: إنها منسوخة

"This shows the weakness of the view of those who say it is abrogated."

So Ibn al-ʿArabī also rejects abrogation, but by reading the verse so that it allows coercion to Islam. The sentence Ibn ʿĀshūr quotes is accurate. The source he quotes from dates the verse to al-Naḍīr and reads it as permitting coercion to the truth.

**(e) "He took jizya from all unbelievers."**

`q.py cut oiti2/f/ibnashur "والاستدلال على نسخها" "فوجه الجمع هو التنصيص"`

Shamela page: [3/27](https://shamela.ws/book/9776/1283)

> والاستدلال على نسخها بقتال النبيء صلى الله عليه وسلم العرب على الإسلام، يعارضه أنه عليه السلام أخذ الجزية من جميع الكفار، فوجه الجمع هو التنصيص

"Arguing for its abrogation from the Prophet's fighting the Arabs until they accepted Islam [lit. 'over Islam'] is countered by the fact that **he took jizya from all unbelievers**, so the way to reconcile the two is the explicit text (al-tanṣīṣ) …"

Against this, al-Ṭabarī (d. 310), on 2:256, 5/414-415:

`q.py cut oiti2/f/tabari "وكان المسلمون جميعا قد نقلوا عن نبيهم" "وذلك كعبدة الأوثان من مشركي العرب"`

Shamela pages: [5/414](https://shamela.ws/book/43/2721), [5/415](https://shamela.ws/book/43/2722)

> وكان المسلمون جميعا قد نقلوا عن نبيهم صلى الله عليه وسلم أنه أكره على الإسلام قوما فأبى أن يقبل منهم إلا الإسلام، وحكم بقتلهم إن امتنعوا منه، وذلك كعبدة الأوثان من مشركي العرب

"All Muslims have transmitted from their Prophet that he forced a people into Islam, refused to accept anything from them but Islam, and ruled that they be killed if they refused, such as the idol-worshippers among the Arab polytheists."

Ibn al-Qayyim (d. 751), Zād al-maʿād, 5/83-84:

`q.py cut t/zadmaad-ara1 "ثم لما نزلت (براءة) سنة ثمان" "ولم يأخذها من مشركي العرب"`

Shamela page: [5/83](https://shamela.ws/book/21713/1971)

> ثم لما نزلت (براءة) سنة ثمان أمره بقتال جميع من لم يسلم من العرب: من قاتله، أو كف عن قتاله إلا من عاهده، ولم ينقصه من عهده شيئا، فأمره أن يفي له بعهده، ولم يأمره بأخذ الجزية من المشركين، وحارب اليهود مرارا، ولم يؤمر بأخذ الجزية منهم. ثم أمره بقتال أهل الكتاب كلهم حتى يسلموا أو يعطوا الجزية، فامتثل أمر ربه فقاتلهم، فأسلم بعضهم، وأعطى بعضهم الجزية، واستمر بعضهم على محاربته، فأخذها صلى الله عليه وسلم من أهل نجران وأيلة، وهم من نصارى العرب، ومن أهل دومة الجندل، وأكثرهم عرب، وأخذها من المجوس، ومن أهل الكتاب باليمن، وكانوا يهودا. ولم يأخذها من مشركي العرب

"Then when Barāʾa came down in year eight, **he [God] ordered him to fight all the Arabs who had not become Muslim**, whether they fought him or held back from fighting him, except those with whom he had a treaty and who had not failed him in any part of it: he ordered him to honour his treaty with them. He did not order him to take jizya from the polytheists. He fought the Jews several times and was not ordered to take jizya from them. Then he ordered him to fight all the People of the Book until they became Muslim or paid the jizya. He obeyed his Lord's command and fought them: some became Muslim, some paid the jizya, and some kept fighting him. He took it from the people of Najrān and Ayla, who were Christian Arabs, from the people of Dūmat al-Jandal, most of whom were Arabs, from the Majūs, and from the People of the Book in Yemen, who were Jews. **He did not take it from the Arab polytheists.**"

Ibn al-Qayyim does hold that jizya may be taken from all nations. That is his reasoning about what Mohammed would have done:

`q.py cut t/zadmaad-ara1 "وإنما لم يأخذها صلى الله عليه وسلم من عبدة الأوثان من العرب" "كما قبلها من عبدة الصلبان والنيران"`

Shamela page: [5/83](https://shamela.ws/book/21713/1971)

> وإنما لم يأخذها صلى الله عليه وسلم من عبدة الأوثان من العرب؛ لأنهم أسلموا كلهم قبل نزول آية الجزية، فإنها نزلت بعد تبوك، وكان رسول الله صلى الله عليه وسلم قد فرغ من قتال العرب، واستوثقت كلها له بالإسلام، ولهذا لم يأخذها من اليهود الذين حاربوه؛ لأنها لم تكن نزلت بعد، فلما نزلت أخذها من نصارى العرب ومن المجوس، ولو بقي حينئذ أحد من عبدة الأوثان بذلها لقبلها منه، كما قبلها من عبدة الصلبان والنيران

`q.py cut t/zadmaad-ara1 "وهذا القول أصح في الدليل" "كما ترى"`

Shamela page: [5/84](https://shamela.ws/book/21713/1972)

> وهذا القول أصح في الدليل كما ترى

"He did not take it from the Arab idol-worshippers only because they had all become Muslim before the jizya verse came down, for it came down after Tabūk, when the Messenger had finished fighting the Arabs and all of them had firmly submitted to him in Islam. That is also why he did not take it from the Jews who fought him: it had not yet come down. When it came down he took it from the Christian Arabs and from the Majūs; **had any idol-worshipper remained at that time** and offered it, he would have accepted it from him, as he accepted it from the worshippers of crosses and of fire." … "This view is the soundest in proof, as you see."

So "he took jizya from all unbelievers" is false as a statement of what Mohammed did. Ibn al-Qayyim, the strongest classical advocate of jizya from all, says plainly that Mohammed did not take it from the Arab polytheists. Al-Ṭabarī says that "all Muslims" report Mohammed compelled them to Islam on pain of death. Al-Shāfiʿī and Aḥmad (as Ibn al-Qayyim reports them, 5/83) restrict jizya to Jews, Christians and Majūs. Ibn al-Qayyim's account also places the order to fight every non-Muslim Arab in year 8, after the Conquest. On that account, the period after the Conquest is when compulsion of Arab polytheists was commanded, not when it was lifted.

### 1.2 Earlier and other tafsīrs: no post-Conquest date found

Read or keyword-scanned at 2:256 for a date (search terms فتح مكة / بعد الفتح / عام الفتح / يوم الفتح, plus النضير / نزلت / نسخ within 2,500-6,000 characters of each occurrence of the verse):

| Author | Work | Finding on date |
|---|---|---|
| al-Ṭabarī (d. 310) | Jāmiʿ al-bayān 5/407-416 | al-Naḍīr (Ibn ʿAbbās, Saʿīd, al-Shaʿbī, Mujāhid); al-Suddī "before fighting the People of the Book was ordered"; no Conquest dating (prior audit) |
| al-Māwardī (d. 450) | al-Nukat wa-l-ʿuyūn | no Conquest dating found |
| al-Baghawī (d. 516) | Maʿālim al-tanzīl | no Conquest dating found |
| Ibn al-ʿArabī (d. 543) | Aḥkām al-Qurʾān 1/310 | al-Naḍīr (quoted above) |
| Ibn ʿAṭiyya (d. 541/2) | al-Muḥarrar al-wajīz | no Conquest dating found |
| al-Rāzī (d. 606) | Mafātīḥ al-ghayb | no Conquest dating found (scan only) |
| al-Qurṭubī (d. 671) | al-Jāmiʿ 3/280 | al-Naḍīr; al-Naḥḥās: Ibn ʿAbbās's report is the soundest |
| Abū Ḥayyān (d. 745) | al-Baḥr al-muḥīṭ 2/614 | *(no page source found in the 20 Dec 2026 source check)* Anṣār children; no Conquest dating found |
| Ibn Kathīr (d. 774) | Tafsīr 1/682 | ([Ibn Kathīr (Salāma) 1/682](https://shamela.ws/book/8473/731)) al-Naḍīr |
| al-Ālūsī (d. 1270) | Rūḥ al-maʿānī 2/14 (https://shamela.ws/book/22835/571) | on 2:256: abrogated (Ibn Masʿūd, Ibn Zayd, Sulaymān b. Mūsā) or restricted to jizya-payers (al-Ḥasan, Qatāda, al-Ḍaḥḥāk); no date. The line "before the command to fight, then abrogated" at 1/281 is al-Siyālkūtī's, quoted by al-Ālūsī on 2:63 |
| ʿAbduh/Riḍā (d. 1354) | Tafsīr al-Manār 3/31 | al-Naḍīr, Rabīʿ I year 4 (quoted below) |
| al-Marāghī (d. 1371) | Tafsīr 3/17 | al-Naḍīr, year 4 |
| al-Saʿdī (d. 1376) | Taysīr al-Karīm al-Raḥmān | no date; verse "does not address fighting at all" |

al-Ālūsī, Rūḥ al-maʿānī, 1/281 · Shamela 22835 (the link check shows the passage is in the commentary on 2:63, inside al-Ālūsī's report of al-Siyālkūtī's objection: «وفيه كما قال الساليكوتي ...», "against this, as al-Siyālkūtī said, ...")

`q.py cut oiti3/coer/f/alusi "وأما قوله: لا إكراه في الدين" "ثم نسخ به"`

Shamela page: [1/281](https://shamela.ws/book/22835/279)

> وأما قوله: لا إكراه في الدين [البقرة: 256] وقوله سبحانه: أفأنت تكره الناس حتى يكونوا مؤمنين [يونس: 99] فقد كان قبل الأمر بالقتال ثم نسخ به

"As for 'There is no compulsion in religion' and 'Would you then compel people …', that was before the command to fight, then it was abrogated by it."

### 1.3 The modernist predecessor dated it EARLY: Tafsīr al-Manār

The reformist tafsīr that Ibn ʿĀshūr's generation knew argues against coercion and does so with an early date:

Muḥammad ʿAbduh / Rashīd Riḍā (d. 1354/1935), Tafsīr al-Manār, on 2:256, 3/31 (al-Hayʾa al-Miṣriyya edn., Shamela 12304)

`q.py cut oiti3/coer/f/manar2 "وهذه الآية قد نزلت في غرة هذا الاعتزاز" "في شوال سنة ثلاث"`

Shamela page: [3/31](https://shamela.ws/book/12304/825)

> وهذه الآية قد نزلت في غرة هذا الاعتزاز، فإن غزوة بني النضير كانت في ربيع الأول من السنة الرابعة. وقال البخاري: إنها كانت قبل غزوة أحد التي لا خلاف في أنها كانت في شوال سنة ثلاث

"This verse came down at the very start of this strength, for the campaign against Banū al-Naḍīr was in Rabīʿ I of year four, and al-Bukhārī said it was before Uḥud, which was without dispute in Shawwāl of year three."

al-Marāghī (d. 1371/1952), Tafsīr al-Marāghī, 3/17 (Shamela 23608), follows al-Manār:

`q.py cut oiti3/coer/f/maraghi "وقد نزلت هذه الآية في" "السنة الرابعة للهجرة"`

Shamela page: [3/17](https://shamela.ws/book/23608/477)

> وقد نزلت هذه الآية في مبدأ هذه العزة، فإن غزوة بنى النضير كانت في السنة الرابعة للهجرة

"This verse came down at the beginning of this strength, for the campaign against Banū al-Naḍīr was in the fourth year of the Hijra."

So the "no coercion" reading of modern reformist tafsīr did not depend on a late date, and its main text dates the verse to year 3 or 4. Ibn ʿĀshūr's post-Conquest date departs from both the classical and the modernist tafsīrs.

### 1.4 Modern circulation

Web search for «لا إكراه في الدين» «نزلت بعد فتح مكة» ("There is no compulsion in religion", "came down after the Conquest of Mecca") led to pages that reproduce Ibn ʿĀshūr. For example, kalemtayeb.com/safahat/item/10497 (no author named) ([kalemtayeb.com, item 10497](https://kalemtayeb.com/safahat/item/10497)) gives «نزلت بعد فتح مكة، واستخلاص بلاد العرب، فنسخت حكم القتال على قبول الإسلام» ("it came down after the Conquest of Mecca and the taking of Arabia, and abrogated the rule of fighting until [people] accept Islam") as Ibn ʿĀshūr's view (read through WebFetch only, not on a full page). A. al-Raysūnī's islamonline.net/31894 quotes Ibn ʿĀshūr on the verse's generality and gives no date. No source was found that predates Ibn ʿĀshūr and dates the verse after the Conquest.

### Verdict, claim 1

**First appears: Ibn ʿĀshūr (d. 1973), al-Taḥrīr wa-l-tanwīr 3/26, as his own inference ("fa-l-ẓāhir", "what appears to us").** Verdict **(c)**. No earlier source was found, and his supports do not carry the date:
- the cross-reference to the Fātiḥa preface points to a passage that does not say what he cites it for;
- the "last verse" report is about al-Nisāʾ, and at most shows that a sūra may stay open;
- the occasion he reports was cut from its dating clause, "when Banū al-Naḍīr were expelled" (alteration **(b)** within his own chain);
- his factual premise "he took jizya from all unbelievers" is contradicted by al-Ṭabarī and by Ibn al-Qayyim.

The letter then turns his "the most likely conclusion" (fa-l-ẓāhir) into "it is known" and drops his statement that the scholars before him held two other views. On the letter's side, Ibn ʿĀshūr does conclude that the verse is not abrogated and is itself the abrogating text. But his reading keeps fighting "for the expansion of Islam's dominion" (3/26, prior audit).

**What the earliest sources say:** the verse came down when Banū al-Naḍīr were expelled (year 3/4), concerning Anṣār children raised as Jews (Ibn ʿAbbās via Saʿīd b. Jubayr, Abū Dāwūd 2682; al-Ṭabarī 5812-5820). Or, per al-Suddī, it came down before fighting the People of the Book was commanded and was later abrogated.

---

## Claim 2. Q 24:55: "not permissible to apply a verse to an event 1400 years later", and the Ibn Taymiyya tarāduf argument

**Letter.** EN l. 199-216: "it is not permissible to invoke a specific verse from the Qur'an as applying to an event that has occurred 1400 years after the verse was revealed … According to Ibn Taymiyyah, there is no tautology in the Qur'an [fn 5]. There is a difference between 'khilafah' and 'istikhlaf'." AR l. 116-124: «لكن لا يجوز أن تحمل آية من آيات القرآن الكريم بشكل خاص على حدث حصل بعد 1400 عام من نزول القرآن … فعلى رأي ابن تيمية لا ترادف في القرآن!». Footnote 5 (AR l. 126): «قال الشيخ ابن تيمية في مجموع الفتاوى (13/341): فإن الترادف في اللغة قليل وأما في ألفاظ القرآن فإما نادر وإما معدوم», plus al-Rāghib, Mufradāt p. 55. Footnote 6: al-Ṭabarī on 7:129.

### 2.1 The "1400 years" rule

No classical statement of it was found. The nearest classical doctrine is the uṣūl question "the general wording or the particular occasion?". On that question al-Suyūṭī calls the general-wording view the sounder one and says that verses revealed on particular occasions were, by agreement, extended beyond them (al-Itqān 1/110, quoted in the prior audit) ([al-Itqān 1/110](https://shamela.ws/book/11728/103)). Even the minority view ("the particular occasion governs") is about how far a legal ruling extends. It does not forbid applying a promise to later people.

The letter's own authority applies this verse to every later generation, in proportion to their faith:

Ibn Taymiyya (d. 728), Majmūʿ al-fatāwā 18/302 · Shamela 7289

`q.py cut oiti3/coer/f/majmu "فهذا الوعد مناسب لكل من اتصف بهذا الوصف" "كان في تمكينه خلل ونقص"`

Shamela page: [18/302](https://shamela.ws/book/7289/9438)

> فهذا الوعد مناسب لكل من اتصف بهذا الوصف. فلما اتصف به الأولون استخلفهم الله كما وعد. وقد اتصف بعدهم به قوم بحسب إيمانهم وعملهم الصالح. فمن كان أكمل إيمانا وعمل صالحا كان استخلافه المذكور أتم. فإن كان فيه نقص وخلل كان في تمكينه خلل ونقص

"This promise fits **everyone who has this description**. When the first generations had it, God made them successors as he promised. **After them, people have had it according to their faith and righteous deeds**: the more complete his faith and deeds, the more complete the istikhlāf; if there is a defect, there is a defect in his empowerment."

Part of the letter's wording does have a basis here: "even if … he should have said: 'this is *of* God's promise'" fits Ibn Taymiyya's graded application. The flat ban on applying the verse to a later event does not.

### 2.2 The tarāduf footnote: accurately quoted, wrongly applied

Majmūʿ al-fatāwā 13/341 (Muqaddima fī uṣūl al-tafsīr, as printed in the Majmūʿ):

`q.py cut oiti3/coer/f/majmu "ومن الأقوال الموجودة عنهم ويجعلها بعض الناس اختلافا" "وهذا من أسباب إعجاز القرآن"`

Shamela page: [13/341](https://shamela.ws/book/7289/6980)

> ومن الأقوال الموجودة عنهم ويجعلها بعض الناس اختلافا أن يعبروا عن المعاني بألفاظ متقاربة لا مترادفة فإن الترادف في اللغة قليل وأما في ألفاظ القرآن فإما نادر وإما معدوم وقل أن يعبر عن لفظ واحد بلفظ واحد يؤدي جميع معناه؛ بل يكون فيه تقريب لمعناه وهذا من أسباب إعجاز القرآن

"Among the statements reported from them [the Salaf] that some people take to be disagreement: their expressing meanings with words that are close but not synonymous. **Synonymy is rare in the language, and in the words of the Qurʾān it is either rare or non-existent.** Rarely is one word rendered by another that conveys its whole meaning; rather [the gloss] approximates its meaning, and this is one of the aspects of the Qurʾān's inimitability."

Footnote 5 quotes this correctly; the volume and page match. Three problems remain:
1. The main text turns "rare or non-existent" into "there is no synonymy in the Qurʾān!" (AR «لا ترادف في القرآن!»; EN "no tautology"). One alternative is dropped.
2. In context, the point is that differing Salaf glosses with near-synonyms are approximations, not real disagreement. It is a rule about reading tafsīr reports. It is not a claim that *khilāfa* and *istikhlāf* differ in meaning.
3. Ibn Taymiyya himself groups the istikhlāf of 24:55 under *khalīfa* and uses 24:55 as Qurʾānic evidence for Abū Bakr's caliphate:

Majmūʿ al-fatāwā 35/43-44:

`q.py cut oiti3/coer/f/majmu "أنه خلف من كان قبله من الخلق" "لأنه خلفه على أمته بعد موته"`

Shamela page: [35/43](https://shamela.ws/book/7289/16486)

> أنه خلف من كان قبله من الخلق. والخلف فيه مناسبة كما كان أبو بكر الصديق خليفة رسول الله صلى الله عليه وسلم لأنه خلفه على أمته بعد موته

`q.py cut oiti3/coer/f/majmu "ومنه قوله تعالى {وعد الله الذين آمنوا منكم وعملوا الصالحات ليستخلفنهم في الأرض كما استخلف" "الآية. وقد ظن"`

Shamela page: [35/44](https://shamela.ws/book/7289/16487)

> ومنه قوله تعالى {وعد الله الذين آمنوا منكم وعملوا الصالحات ليستخلفنهم في الأرض كما استخلف الذين من قبلهم وليمكنن لهم دينهم الذي ارتضى لهم} الآية. وقد ظن

"[The khalīfa is so called because] he succeeds those of creation who came before him, and a successor bears some correspondence [to the one he succeeds], as Abū Bakr al-Ṣiddīq was the khalīfa of the Messenger of God, because he succeeded him over his community after his death." … "**And of this [usage] is** 'God has promised those of you who believe and do righteous deeds that he will make them successors in the land as he made those before them successors, and that he will establish for them their religion which he has approved for them'. Some have thought …"

Majmūʿ al-fatāwā 35/48-49:

`q.py cut oiti3/coer/f/majmu "وأن النبي صلى الله عليه وسلم أخبر بوقوعها على سبيل الحمد لها والرضى بها" "فالأول"`

Shamela page: [35/48](https://shamela.ws/book/7289/16491)

> وأن النبي صلى الله عليه وسلم أخبر بوقوعها على سبيل الحمد لها والرضى بها؛ وأنه أمر بطاعته وتفويض الأمر إليه وأنه دل الأمة وأرشدهم إلى بيعته. فهذه الأوجه الثلاثة: الخبر والأمر والإرشاد: ثابت من النبي صلى الله عليه وسلم. " فالأول

`q.py cut oiti3/coer/f/majmu "وهذه الوجوه الثلاثة الثابتة بالسنة دل عليها القرآن" "ليستخلفنهم} الآية"`

Shamela page: [35/49](https://shamela.ws/book/7289/16492)

> وهذه الوجوه الثلاثة الثابتة بالسنة دل عليها القرآن. " فالأول " في قوله: {وعد الله الذين آمنوا منكم وعملوا الصالحات ليستخلفنهم} الآية

"[Abū Bakr's caliphate:] the Prophet foretold it approvingly [lit. 'by way of praising it and being pleased with it'], commanded obedience to him and entrusting the affair to him, and guided the community to pledge allegiance to him. These three aspects, foretelling, command and guidance, are established from the Prophet." … "These three aspects established by the Sunna are indicated by the Qurʾān: **the first [the foretelling of his caliphate] in 'God has promised those of you who believe and do righteous deeds that he will make them successors'**."

### 2.3 al-Ṭabarī on 7:129

`q.py cut oiti2/f/tabari "يجعلكم تخلفونهم في أرضهم بعد هلاكهم" "ولا أحدا من الناس غيرهم"`

Shamela page: [13/45](https://shamela.ws/book/43/7051)

> يجعلكم تخلفونهم في أرضهم بعد هلاكهم، لا تخافونهم ولا أحدا من الناس غيرهم

"[He will] make you succeed them in their land after they are destroyed, fearing neither them nor anyone else."

Accurately quoted (al-Ṭabarī 13/45 in this edition; the letter's "9/28" is another edition). But on 24:55 itself, al-Ṭabarī explains "as he made those before them successors" by the Israelites being made the **kings** of Syria, and glosses the promise as "making them its kings and governors" (19/208, quoted in the prior audit, asbab-compulsion.md §5) ([al-Ṭabarī 19/208](https://shamela.ws/book/43/10928)). So al-Ṭabarī treats the same verb, in the verse actually at issue, as kingship.

### Verdict, claim 2

- "1400 years" rule: **(c)**. No earlier source found. It first appears in the letter as its own assertion, and it is contradicted by al-Suyūṭī's uṣūl verdict and by Ibn Taymiyya's application of 24:55 to every later generation.
- Ibn Taymiyya on tarāduf: **(b)**, altered. The quotation is accurate in the footnote. The main text drops "rare", and the principle is moved from a rule about reading Salaf glosses to a semantic split between khilāfa and istikhlāf, which Ibn Taymiyya himself does not make for 24:55 (35/44, 35/49).
- al-Ṭabarī on 7:129: accurate as a quotation. Leaving out his gloss on 24:55 ("kings") is selective.

---

## Claim 3. "Kufr requires the intention of kufr"; "only the person may interpret his own deeds"

**Letter.** EN l. 624-648: "This means that disbelief requires the intention of disbelief, and not just absentminded words or deeds. It is not permissible to accuse anyone of disbelief without proof of the intention of disbelief … It is forbidden to interpret the implications of a person's deeds; only the person himself or herself may interpret their own deeds, particularly when there is a difference of opinion … It is also forbidden to declare others non-Muslim based on any matter in which there is a difference of opinion." AR l. 440-442, 455-457: «فهذا يعني أن الكفر يتطلب قصد ونية الكفر، وليس مجرد قول سهو أو عمل غافل. فلا يجوز الحكم على أي شخص بالكفر دون أن تثبت عليه نية الكفر … ولا يجوز أن يفسر مقتضى عمل بتفسير غير صاحب هذا العمل إذا كان عملا عليه اختلاف بين المسلمين. ولا يجوز التكفير بأي مسألة عليها اختلاف بين علماء المسلمين».

### 3.1 Earliest related formulae

(i) al-Ṭaḥāwī (d. 321), al-ʿAqīda, art. 61 (ed. al-Albānī, Shamela 9568, p. 61)

`q.py cut oiti3/coer/f/tahawi "ولا يخرج العبد من الإيمان" "إلا بجحود ما أدخله فيه"`

Shamela page: [p. 61](https://shamela.ws/book/9568/69)

> ولا يخرج العبد من الإيمان إلا بجحود ما أدخله فيه

"The servant does not leave faith except by denying (juḥūd) what brought him into it."

This is the oldest creedal text found that places exit from Islam in denial. It says *juḥūd* (denial), not *qaṣd al-kufr* (intent to disbelieve). Ibn Nujaym cites it through Jāmiʿ al-fuṣūlayn as «روى الطحاوي عن أصحابنا» (al-Baḥr al-rāʾiq 5/134):

`q.py cut oiti3/coer/f/bahr "وفي جامع الفصولين روى الطحاوي عن أصحابنا لا يخرج" "إلا جحود ما أدخله فيه"`

Shamela page: [5/134](https://shamela.ws/book/12227/1706)

> وفي جامع الفصولين روى الطحاوي عن أصحابنا لا يخرج الرجل من الإيمان إلا جحود ما أدخله فيه

"In Jāmiʿ al-fuṣūlayn: al-Ṭaḥāwī reported from our [Ḥanafī] masters: a man does not leave faith except by denying what brought him into it."

(ii) The closest match to the letter's formula is a minority Ḥanafī view that Ibn Nujaym quotes from al-Jāmiʿ al-aṣghar, together with its rejection:

Ibn Nujaym (d. 970), al-Baḥr al-rāʾiq 5/134 · Shamela 12227

`q.py cut oiti3/coer/f/bahr "إذا أطلق الرجل كلمة الكفر عمدا" "لأنه استخف بدينه"`

Shamela page: [5/134](https://shamela.ws/book/12227/1706)

> إذا أطلق الرجل كلمة الكفر عمدا لكنه لم يعتقد الكفر قال بعض أصحابنا لا يكفر لأن الكفر يتعلق بالضمير ولم يعقد الضمير على الكفر وقال بعضهم يكفر وهو الصحيح عندي لأنه استخف بدينه

"If a man utters a word of kufr deliberately but does not believe kufr, **some of our companions said he does not become a kāfir, because kufr attaches to the inner conscience, and his conscience was not bound to kufr**. Others said he does become a kāfir, **and that is the correct view in my opinion, because he made light of his religion**."

(iii) The school's settled summary, in the same place (5/134-135):

`q.py cut oiti3/coer/f/bahr "والحاصل أن من تكلم بكلمة الكفر هازلا" "ولقد ألزمت نفسي أن لا أفتي بشيء منها"`

Shamela pages: [5/134](https://shamela.ws/book/12227/1706), [5/135](https://shamela.ws/book/12227/1707)

> والحاصل أن من تكلم بكلمة الكفر هازلا أو لاعبا كفر عند الكل ولا اعتبار باعتقاده كما صرح به قاضي خان في فتاويه ومن تكلم بها مخطئا أو مكرها لا يكفر عند الكل ومن تكلم بها عالما عامدا كفر عند الكل ومن تكلم بها اختيارا جاهلا بأنها كفر ففيه اختلاف والذي تحرر أنه لا يفتى بتكفير مسلم أمكن حمل كلامه على محمل حسن أو كان في كفره اختلاف ولو رواية ضعيفة فعلى هذا فأكثر ألفاظ التكفير المذكورة لا يفتى بالتكفير بها ولقد ألزمت نفسي أن لا أفتي بشيء منها

"In sum: whoever speaks a word of kufr in jest or play disbelieves **by everyone's account, and his belief is not taken into account**, as Qāḍīkhān states. Whoever speaks it by mistake or under compulsion does not disbelieve, by everyone's account. Whoever speaks it knowing and deliberate disbelieves, by everyone's account. Whoever speaks it by choice, ignorant that it is kufr: there is disagreement. What has been settled [in the school] is that **no fatwā of kufr is given against a Muslim whose words can be read in a good sense, or where there is disagreement over his kufr, even if only a weak transmitted view (riwāya)**. On that basis most of the listed expressions of kufr are not to be ruled kufr, and **I have bound myself not to give a fatwā on any of them**."

So the letter's "no takfīr on any disputed matter" has a real Ḥanafī anchor: Ibn Nujaym, in the fatwā literature, for *expressions* whose sense or status is disputed. But the same passage rules out "requires the intention of disbelief": jest disbelieves "by everyone's account, and his belief is not taken into account". The letter's "absentminded (sahw) words" matches the excused category "by mistake (mukhṭiʾan)". Its jump from that to "intention of disbelief" goes against the school.

### 3.2 Ibn Taymiyya: intent to become a kāfir is not required

al-Ṣārim al-maslūl (d. 728), pp. 177-178 (Shamela 7344; this edition has no volume numbers, so the file's "1/177" is p. 177)

`q.py cut oiti3/coer/f/sarim "وبالجملة فمن قال أو فعل ما هو كفر" "إلا ما شاء الله"`

Shamela pages: [p. 177](https://shamela.ws/book/7344/178), [p. 178](https://shamela.ws/book/7344/179)

> وبالجملة فمن قال أو فعل ما هو كفر كفر بذلك وإن لم يقصد أن يكون كافرا إذ لا يقصد الكفر أحد إلا ما شاء الله

"In short, whoever says or does what is kufr disbelieves by it, **even if he did not intend to become a kāfir, since almost no one sets out to commit kufr** [lit. 'no one intends kufr, except as God wills']."

al-Ṣārim al-maslūl p. 512:

`q.py cut oiti3/coer/f/sarim "إن سب الله أو سب رسوله كفر ظاهرا وباطنا" "القائلين بأن الإيمان قول وعمل"`

Shamela page: [p. 512](https://shamela.ws/book/7344/516)

> إن سب الله أو سب رسوله كفر ظاهرا وباطنا وسواء كان الساب يعتقد أن ذلك محرم أو كان مستحلا له أو كان ذاهلا عن اعتقاده هذا مذهب الفقهاء وسائر أهل السنة القائلين بأن الإيمان قول وعمل

"Reviling God or his Messenger is kufr outwardly and inwardly, whether the reviler believes it forbidden, holds it lawful, **or gives no thought to what he believes [about it]**. This is the doctrine of the jurists and all of Ahl al-Sunna who hold that faith is word and deed."

His actual condition is that proof must be established (knowledge), not intent. Majmūʿ al-fatāwā 5/306:

`q.py cut oiti3/coer/f/majmu "لكن ليس كل من تكلم بالكفر يكفر" "كفر حينئذ"`

Shamela page: [5/306](https://shamela.ws/book/7289/2166)

> لكن ليس كل من تكلم بالكفر يكفر حتى تقوم عليه الحجة المثبتة لكفره فإذا قامت عليه الحجة كفر حينئذ

"But not everyone who speaks kufr becomes a kāfir **until the proof establishing his kufr has been made against him**; once it has, he disbelieves."

### 3.3 "Only the person may interpret the implications of his deeds"

The nearest source is the principle that the implication of a doctrine is not the doctrine of the one who holds it (lāzim al-madhhab laysa bi-madhhab):

Majmūʿ al-fatāwā 5/306 and 20/217:

`q.py cut oiti3/coer/f/majmu "فلازم المذهب ليس بمذهب" "إلا أن يستلزمه صاحب المذهب"`

Shamela page: [5/306](https://shamela.ws/book/7289/2166)

> فلازم المذهب ليس بمذهب؛ إلا أن يستلزمه صاحب المذهب

`q.py cut oiti3/coer/f/majmu "مذهب الإنسان ليس بمذهب له إذا لم يلتزمه" "كانت إضافته إليه كذبا عليه"`

Shamela page: [20/217](https://shamela.ws/book/7289/10041)

> مذهب الإنسان ليس بمذهب له إذا لم يلتزمه؛ فإنه إذا كان قد أنكره ونفاه كانت إضافته إليه كذبا عليه

"The implication of a doctrine is not [his] doctrine, unless its holder accepts the implication." (5/306) "[The implication of] a man's doctrine is not his doctrine if he does not accept it; if he has denied it, attributing it to him is a lie against him." (20/217) The principle concerns doctrinal entailments of statements. Ibn Taymiyya does not extend it to the person's own deeds or make the actor the only interpreter of them. In the same Ṣārim passages, a plain word or act of kufr is judged by what it is.

### Verdict, claim 3

- "Kufr requires the intention of kufr": **(b)**, altered. It is a minority Ḥanafī view ("kufr attaches to the conscience", reported anonymously as «بعض أصحابنا», "some of our [Ḥanafī] masters", in al-Jāmiʿ al-aṣghar, via Ibn Nujaym). That view was rejected in the same source («وهو الصحيح عندي … لأنه استخف بدينه», "that is the correct view in my opinion … because he made light of his religion"). The letter presents it as the rule, against the Ḥanafī summary («كفر عند الكل ولا اعتبار باعتقاده», "he disbelieves by everyone's account, and his belief is not taken into account", for jest) and against Ibn Taymiyya («وإن لم يقصد أن يكون كافرا», "even if he did not intend to become a kāfir"). The oldest related creedal formula, al-Ṭaḥāwī's «إلا بجحود ما أدخله فيه» ("except by denying what brought him into it"), speaks of denial, not intent.
- "No takfīr on any disputed matter": found **(a)** in Ibn Nujaym as a fatwā restraint for disputed expressions, which he binds *himself* to. In the same passage he records consensus kufr for deliberate and jesting speech. Presenting his personal restraint as a general prohibition is an overextension.
- "Only the person may interpret his deeds": no source found in that form **(c)**. It extends lāzim al-madhhab (doctrinal implications) to deeds, which Ibn Taymiyya does not do.

---

## Summary table

| # | Letter's claim | First appears | Verdict | What the earliest source says |
|---|---|---|---|---|
| 1 | 2:256 "known" to be after the Conquest, so not abrogated | Ibn ʿĀshūr (d. 1973), Taḥrīr 3/26, "fa-l-ẓāhir" | (c); his chain also has (b): al-Naḍīr clause dropped from the occasion; jizya "from all unbelievers" false | Revealed at the expulsion of Banū al-Naḍīr, year 3/4 (Ibn ʿAbbās/Saʿīd/al-Shaʿbī/Mujāhid; Abū Dāwūd 2682; al-Ṭabarī 5812-5820); al-Suddī: before fighting was ordered, later abrogated. Al-Manār and al-Marāghī also date it to year 4 |
| 1e | Mohammed took jizya from all unbelievers (Ibn ʿĀshūr's premise) | Ibn ʿĀshūr 3/27 | false | al-Ṭabarī 5/414-415: "all Muslims transmitted" he forced Arab idolaters into Islam; Ibn al-Qayyim, Zād 5/83: "he did not take it from the Arab polytheists"; Barāʾa, year 8, ordered fighting all non-Muslim Arabs |
| 2 | No verse may be applied to an event 1400 years later | the letter | (c) | al-Suyūṭī: general wording governs (sounder view); Ibn Taymiyya, Majmūʿ 18/302: 24:55 applies to later generations by degree |
| 2b | Ibn Taymiyya: "no synonymy in the Qurʾān", so khilāfa ≠ istikhlāf | Majmūʿ 13/341 (quoted correctly in fn. 5) | (b) | "rare or non-existent", about Salaf glosses; Ibn Taymiyya himself reads 24:55 as khilāfa and as proof of Abū Bakr's caliphate (35/44, 35/49) |
| 3 | Kufr requires the intention of kufr | anonymous Ḥanafī minority in al-Jāmiʿ al-aṣghar (via Ibn Nujaym 5/134) | (b) minority made rule | Ibn Nujaym: jest = kufr "by everyone's account, his belief not considered"; Ibn Taymiyya: kufr "even if he did not intend to become a kāfir"; al-Ṭaḥāwī: exit only by juḥūd |
| 3b | No takfīr on disputed matters | Ibn Nujaym 5/135 | (a), as one jurist's fatwā restraint, generalised | same passage records consensus kufr for deliberate and jesting speech |
| 3c | Only the actor may interpret his deeds' implications | the letter | (c) | lāzim al-madhhab (Majmūʿ 5/306, 20/217) concerns doctrines, not deeds |

## Not verified / limits

- The al-Bukhārī wording of al-Barāʾ's and Ibn ʿAbbās's "last verse" reports was read only as quoted in al-Itqān, not in al-Bukhārī directly.
- Sayyid Quṭb, Fī ẓilāl al-Qurʾān: the OpenITI file (Tafsir07053) holds only verse text, so it was not checked. Al-Zuḥaylī, al-Tafsīr al-munīr, and al-Qaraḍāwī, Fiqh al-jihād: not available locally and not found on a readable page. Ibn Bāz, Majmūʿ fatāwā: downloaded but not searched.
- al-Māwardī, al-Baghawī, Ibn ʿAṭiyya, al-Rāzī, Abū Ḥayyān, al-Ālūsī: keyword scans near the verse, not full readings. The al-Rāzī and Abū Ḥayyān scans matched few windows. "No Conquest dating found" means none was found by those terms.
- Tafsīr al-Manār: the dating at 3/31 is quoted. Its full position on abrogation of 2:256 was not read; it rejects abrogation of the parallel 6:107-type verses ("al-mughramīn bi-taktīr al-āyāt al-mansūkha").
- Web pages repeating Ibn ʿĀshūr (kalemtayeb, islamonline) were read only through WebFetch summaries.
- Al-Jāmiʿ al-aṣghar, Fatāwā Qāḍīkhān and Jāmiʿ al-fuṣūlayn were read only as quoted by Ibn Nujaym. The Mālikī, Shāfiʿī and Ḥanbalī manuals on intent in ridda (e.g. al-Nawawī, Rawḍa; al-Bahūtī, Kashshāf) were not checked for this trace.
- Page numbers are those of the linked Shamela editions; each link was fetched and the quoted words matched on the page (2026-12-19). Other print editions were not compared.
