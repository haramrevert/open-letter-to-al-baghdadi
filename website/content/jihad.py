"""Jihad and war: the 42 notes on section 8 and points 6 and 8, merged into one entry per claim.

T(note, block, a=, b=, drop=[(from, to)], sub=[(old, new)], pre=, post=) takes a paragraph of the baseline
note word for word. a/b: first and last words kept. drop: stretches left out because the same evidence
already stands elsewhere in the topic. check_merge.py proves no Arabic quotation or link was lost.
"""
from merge import T
from content.shared import MANUALS

DEF, TAY, KIF = 'aud-f1-defensive-schools', 'aud-f1-ibn-taymiyya', 'aud-f1-fard-kifaya'
ODEF, HARB, A190 = 'ef-origin-defensive', 'ef-f-cause-harb', 'asb-2-190-omits'
REC, ES8, ES6 = 'rec-onrecord-jihad', 'es-08-defensive-jihad', 'es-06-innocent'
PRI, OPRI, A47, RPRI = 'aud-f2-prisoners-forbidden', 'ef-origin-prisoners', 'asb-47-4-captives', 'rec-onrecord-captives'
SOL, BADR, REG = 'aud-f2-single-soldier', 'sira-badr-two', 'sira-regular-soldier'
AMN, MEC, TUL = 'aud-f2-amnesty', 'sira-mecca-amnesty', 'cmp-s8d-tulaqa'

RECORD, QURAN, SCHOOLS = "Mohammed's own record", 'The Qurʾān and its commentators', 'The four schools'
MODERN, REPLY, VERSIONS = 'Modern authorities on record', 'The best reply, and the answer', 'Arabic and English'

KAWTHAR = ' </p><p>The route in al-Marwazī is not broken: it runs from Kawthar ibn Ḥakīm to Nāfiʿ to Ibn ʿUmar to Abū Bakr (<a class="bk" href="https://shamela.ws/book/13156/27" target="_blank" rel="noopener">no. 21, p. 69</a>). Its fault is Kawthar. Al-Nasāʾī: <span lang=ar dir=rtl>متروك الحديث</span> (\'his hadith is abandoned\'), <a class="bk" href="https://shamela.ws/book/10805/79" target="_blank" rel="noopener"><i>al-Ḍuʿafāʾ</i> p. 89</a>. Aḥmad: <span lang=ar dir=rtl>أحاديثه بواطيل ليس بشيء</span> (\'his hadiths are baseless; he is nothing\'), and al-Bukhārī: <span lang=ar dir=rtl>منكر الحديث</span> (\'his hadith is rejected\'), both in Ibn ʿAdī, <a class="bk" href="https://shamela.ws/book/12579/3429" target="_blank" rel="noopener"><i>al-Kāmil</i> 7/217</a>. Al-Dhahabī quotes the opening of this same report in his entry on Kawthar among the weak narrators, <a class="bk" href="https://shamela.ws/book/1692/1767" target="_blank" rel="noopener"><i>Mīzān al-iʿtidāl</i> 3/416</a>-<a class="bk" href="https://shamela.ws/book/1692/1768" target="_blank" rel="noopener">417</a>. The one critic found on the other side is al-Ḥākim, who graded a different report of Kawthar\'s sound. Ibn Ḥajar answers that he erred, because Kawthar is <span lang=ar dir=rtl>متروك</span> (\'abandoned\'), <a class="bk" href="https://shamela.ws/book/17757/1411" target="_blank" rel="noopener"><i>Bulūgh al-marām</i> p. 451</a>. So this route is very weak, and it does not repair the others.'
ENTRIES = [
dict(id='jihad-defensive', title='Jihad is only defensive', verdict='false', points=[8],
  notes=[DEF, TAY, ODEF, HARB, A190, REC, ES8],
  claim=[(DEF, 'en', [0, 1, 2]), (TAY, 'en', [0]), (HARB, 'en', [0]), (ES8, 'en', None)],
  claim_ar=[(DEF, [0, 1, 2]), (TAY, [0, 1]), (HARB, [0])],
  short="The manuals of all four schools make war on unbelievers a standing duty that Muslims may begin, and three of them belong to the imams the letter names for the opposite view. The old dispute the letter leans on is about who may be killed in a war, not about who may start one. As an absolute rule, defence-only jihad is found mainly in modern writers, from al-Manār in the early twentieth century on. The one earlier name given is a Zaydī, al-Ḥasan al-Jalāl (d. 1084).",
  groups=[
   (RECORD, "Sound reports have him raiding people who were not attacking him.", [
     ('Dawn raids without warning', T(ES8, 3, a='Sound reports show him', sub=[('(see the note on point 6)', '')])),
     ('The hadith the letter cuts', T(ES8, 1, a="The letter's own source for the rules of conduct", b="('if they refuse [Islam and the jizya], seek God's help and fight them').", sub=[('; see the note on that wording', '; see <a href="#rules-of-conduct">the rules of conduct</a>')])),
   ]),
   (QURAN, "Classical readers took 2:190 as an early stage later abrogated, or as a rule about non-combatants. Neither gives 'only fight back' as the rule in force.", [
     ('First reading of 2:190: a stage, later abrogated', T(A190, 1)),
     ("Second reading: do not attack the enemy's non-combatants", T(A190, 2)),
     ('What follows', T(A190, 3)),
     ('22:39 is stage two of four', T(DEF, 7, b='The letter takes the permission stage and presents it as the final rule.')),
   ]),
   (SCHOOLS, "Ḥanafī, Mālikī, Shāfiʿī and Ḥanbalī manuals all order fighting the enemy has not started.", [
     ('Ḥanafī', T(DEF, 1)),
     ('Mālikī', T(DEF, 2), T(REC, 7, b='("until they enter Islam or pay the jizya").')),
     ('Shāfiʿī', T(TAY, 5, a='The Shāfiʿī manuals are explicit', sub=[("(see the note on the origin of the defensive-jihad view)", "(see below, who held something close)")])),
     ('Ḥanbalī', T(DEF, 3, sub=[(', quoted below', '')]), T(TAY, 0, a='the Ḥanbalī Ibn ʿĀdil claims consensus', b='2/1302', pre='On the communal duty of offensive war, ', post='.')),
     ("'Cause of jihad' means a state of war, not a first attack", T(HARB, 0), T(HARB, 1)),
     ('The definitions agree', T(HARB, 2)),
   ]),
   ('Truces', "A treaty suspends the fighting for a term. No school lets it end the duty.", [
     ('Truces in the four schools', T(DEF, 8)),
   ]),
   ('Ibn Taymiyya', "His signed works call for war until Islam prevails. The one text that helps the letter is an abridgement whose attribution Ibn Qāsim, Ibn Bāz and others deny.", [
     ('His signed work, al-Siyāsa al-sharʿiyya', T(TAY, 2, b="who did not respond to it must be fought {until there is no fitna and all religion is God's}').")),
     ('The sentence the letter shortens', T(HARB, 3, b='into a rule against starting one.')),
     ('The list of names is his, on another question', T(ODEF, 2), T(TAY, 0, a='whether an unbeliever is fought for his unbelief', b='(2/1306)', pre='Al-Rumayḥī (modern) puts the question the same way: ', post='.')),
     ('The text that helps the letter', T(TAY, 4)),
     ('A modern author who reads him the letter\'s way', T(TAY, 1, sub=[(', discussed below', '')]), T(ES8, 1, a='who files the view as', b='argues against it', pre='Al-Rumayḥī, ', post=', gives both sides.')),
   ]),
   ('Who held something close', "A few early figures said fighting was not obligatory unless attacked. None of those jurists called it forbidden. Only Mujāhid's gloss on 2:193 is worded as a ban.", [
     ('al-Thawrī and Ibn Shubruma', T(DEF, 5), T(ODEF, 4, a="His word is 'jurist'", b="al-Ṭabarī 3/574", sub=[("His word is", "Al-Jaṣṣāṣ's word is")], post='.')),
     ('The early antecedents in full', T(ODEF, 1, b='but the duty of fighting is for the purpose of making the religion mighty and subduing the polytheists; when some achieve the purpose, it falls from the rest\'), pp. 187–188.')),
     ('The rule as a minority view', T(A190, 4, a='The rule has early holders', b='not a ban.'), T(A190, 4, a='from 2:191 and 9:36', b='9:36', pre='Al-Thawrī argued ', post='; al-Sarakhsī answers him with 9:123, 2:190 and 9:29.'), T(A190, 4, a='a ban in form', b='3/562)', pre="Mujāhid's gloss on 2:193 is ", post='.')),
     ('The Mālikī dissent', T(DEF, 6)),
   ]),
   ("Where the letter's version comes from", "The absolute form belongs to modern writers: Riḍā, in print by 1915, and al-Zuḥaylī, the letter's footnote 20. One earlier Zaydī author comes near it.", [
     ('Before the moderns: a Zaydī author', T(ODEF, 1, a='As a general rule that fighting the unbeliever', b="fighting him is not permitted').")),
     ('ʿAbduh and Riḍā', T(ODEF, 1, a='Among modern authors the absolute form'), T(A190, 4, a="The step from 'not obligatory'"), T(ODEF, 5, sub=[('; see the note on 9:13', ''), ])),
     ("al-Zuḥaylī, the letter's footnote 20", T(ODEF, 3, b="Ibn al-Qayyim's Zād al-maʿād 2/58 for it."), T(ODEF, 4, a="al-Zuḥaylī's own al-Fiqh al-islāmī 8/5845", pre='Yet ')),
   ]),
   (MODERN, "Ibn Bāz rejects the defence-only view by name, and the other Saudi authorities quoted keep offensive war as a duty. The Kuwaiti encyclopedia reports it as the majority's rule. Taqi Usmani partly overlaps with the letter.", [
     ('Ibn Bāz, Grand Mufti of Saudi Arabia', T(REC, 1)),
     ('The Saudi Permanent Committee', T(REC, 2)),
     ('Ibn ʿUthaymīn', T(REC, 3)),
     ('al-Fawzān', T(REC, 5)),
     ('Taqi Usmani, who partly overlaps with the letter', T(REC, 4)),
     ('The Kuwaiti encyclopedia', T(REC, 6)),
   ]),
   (REPLY, "Many jurists make hostility, not unbelief, the cause of fighting. That decides who may be killed, not whether Muslims may attack.", [
     ("'The cause is hostility, not unbelief'", T(DEF, 4)),
     ("Ibn al-Qayyim's version", T(HARB, 4)),
   ]),
  ]),

dict(id='jihad-communal', title='Jihad is a communal duty, not an individual one', verdict='misleading', points=[],
  notes=[KIF], claim=[(KIF, 'en', None)], claim_ar=[(KIF, None)],
  short="The label is right. The letter leaves out what it covers: in the manuals the communal duty is the yearly campaign into enemy land, and it becomes an individual duty in three cases.",
  groups=[
   (SCHOOLS, "The communal duty is the offensive campaign. Defence of an attacked land is an individual duty of its people.", [
     ('What the label covers', T(KIF, 0)),
     ('The yearly campaign and its excuses', T(KIF, 1, sub=[("; see the note on the schools' position on defensive jihad", '; see <a href="#jihad-defensive">jihad is only defensive</a>')])),
     ('When it becomes individual', T(KIF, 2)),
     ("Defence in al-Qudūrī's wording", T(KIF, 3)),
     ('Yearly raids in the later Ḥanafī and Shāfiʿī manuals', T(KIF, 4)),
   ])]),

dict(id='parents-consent', title="All scholars require the parents' consent", verdict='misleading', points=[],
  notes=['aud-p15-parents'], claim=[('aud-p15-parents', 'en', None)], claim_ar=[('aud-p15-parents', None)],
  short="Real agreement exists for voluntary jihad only. The letter drops the word 'voluntary', and the rule fits the offensive campaign it says does not exist.",
  groups=[
   (MANUALS, "Once jihad is an individual duty, Ibn Qudāma says, the parents' permission no longer counts.", [
     ('The limit the letter leaves out', T('aud-p15-parents', 0)),
     ("Why it works against the letter's own thesis", T('aud-p15-parents', 1)),
   ]),
   ('What holds', "The hadith is quoted correctly, and for voluntary jihad the agreement is close to complete.", [
     ('The reference', T('aud-p15-parents', 2)),
     ('The agreement on voluntary jihad', T('aud-p15-parents', 3)),
   ])]),

dict(id='jihad-against-muslims', title="'Jihad' can never be used against Muslims", verdict='disputed', points=[],
  notes=['rd-jihad-against-muslims'], claim=[('rd-jihad-against-muslims', 'en', None)], claim_ar=[('rd-jihad-against-muslims', None)],
  short="The Ḥanbalī definitions do reserve the word for war on unbelievers. Ibn Taymiyya, whom the letter cites, uses it for war on groups that profess Islam, so it is no 'firmly established principle'.",
  groups=[
   ('For the letter', "The technical definition limits the word to fighting unbelievers.", [('The definitions', T('rd-jihad-against-muslims', 1))]),
   ('Against it', "Ibn Taymiyya calls the war on the Tatars, who professed Islam, jihad.", [
     ('In outline', T('rd-jihad-against-muslims', 0)),
     ('Ibn Taymiyya on the Tatars', T('rd-jihad-against-muslims', 2)),
     ('What the definition does to the defensive thesis', T('rd-jihad-against-muslims', 3, sub=[('for §8b', 'for the letter\'s <a href="#jihad-defensive">defensive jihad</a>')])),
   ])]),

dict(id='greater-jihad', title='The greater jihad is against the ego', verdict='misleading', points=[],
  notes=['aud-f13b-greater-jihad', 'cmp-s8-greater-jihad', 'ref-muwatta-abu-darda'],
  claim=[('aud-f13b-greater-jihad', 'en', [0, 1]), ('cmp-s8-greater-jihad', 'en', None), ('ref-muwatta-abu-darda', 'en', None)],
  claim_ar=[('aud-f13b-greater-jihad', [0, 1]), ('cmp-s8-greater-jihad', None), ('ref-muwatta-abu-darda', None)],
  short="Striving against the self is an old idea with classical backers. The letter rests it on a report its own source calls weak, on a verse about striving against unbelievers, and on a saying that never mentions jihad of the ego.",
  groups=[
   ("The report 'we have returned from the lesser jihad'", "Weak according to al-Bayhaqī, baseless according to Ibn Taymiyya, and misquoted.", [
     ('Its grading', T('aud-f13b-greater-jihad', 0)),
     ('Its wording and reference', T('aud-f13b-greater-jihad', 1)),
     ('Who said it', T('aud-f13b-greater-jihad', 3)),
     ('A double standard', T('aud-f13b-greater-jihad', 2, b='is dismissed in one line.')),
   ]),
   ('The verse, 25:52', "The verse speaks of striving against the unbelievers. No reading found in al-Ṭabarī mentions the ego.", [
     ('Who the striving is against', T('cmp-s8-greater-jihad', 0)),
     ('al-Ṭabarī', T('cmp-s8-greater-jihad', 1)),
     ('Its occasion', T('cmp-s8-greater-jihad', 3)),
     ("The best defence: a jihad of argument", T('cmp-s8-greater-jihad', 2)),
   ]),
   ("The saying on remembrance of God", "In the letter's first source these are Abū al-Dardāʾ's words. Other collections give them to Mohammed, and several critics call that sound. Neither version mentions the ego.", [
     ("Mālik's version", T('ref-muwatta-abu-darda', 0)),
     ("The version attributed to Mohammed", T('ref-muwatta-abu-darda', 1)),
     ('Two versions, and what neither says', T('ref-muwatta-abu-darda', 2)),
   ]),
   ('What holds', "Ibn al-Qayyim and Ibn al-Mubārak support the idea, from other texts.", [('Better proofs for the same idea', T('cmp-s8-greater-jihad', 4))]),
  ]),

dict(id='jihad-gives-life', title="'That which gives you life' (8:24) does not mean jihad", verdict='accurate', points=[],
  notes=['asb-8-24-accurate'], claim=[('asb-8-24-accurate', 'en', None)], claim_ar=[('asb-8-24-accurate', None)],
  short="Most commentators read the verse generally, as the letter says. The jihad reading is old too, and al-Ṭabarī's general reading includes it.",
  groups=[(QURAN, "The majority reading is the letter's. Ibn Isḥāq and Ibn Qutayba read it as war.", [
     ('The majority', T('asb-8-24-accurate', 0)), ('The jihad reading', T('asb-8-24-accurate', 1))])]),

dict(id='not-jihad-but-hiraba', title='What ISIS does is not jihad', verdict='misleading', points=[],
  notes=['cmp-s8-hiraba'], claim=[('cmp-s8-hiraba', 'en', None)], claim_ar=[('cmp-s8-hiraba', [0])],
  short="The Arabic letter calls it ḥirāba, a crime whose penalties in the Qurʾān include crucifixion and amputation. The English says only 'warmongering', so English readers never see the legal charge.",
  groups=[
   (VERSIONS, "A defined ḥadd crime in Arabic becomes a moral word in English.", [
     ('The largest legal change in the translation', T('cmp-s8-hiraba', 0)), ('What the English reader misses', T('cmp-s8-hiraba', 1))]),
   (SCHOOLS, "Whether fighters of this kind are brigands, rebels or apostates is itself disputed.", [('The classification', T('cmp-s8-hiraba', 2))]),
  ]),

dict(id='who-struck-first', title='The Muslims only fought back after thirteen years of persecution', verdict='misleading', points=[],
  notes=['sira-thirteen-years', 'sira-caravan-raids'],
  claim=[('sira-thirteen-years', 'en', None), ('sira-caravan-raids', 'en', None)], claim_ar=[('sira-thirteen-years', None), ('sira-caravan-raids', None)],
  short="Torture in Mecca is well attested and the dating is right. The letter leaves out that in the sīra's own account, the first man killed by Muslims, their first captives and their first booty came from a raid they started.",
  groups=[
   (RECORD, "The raid at Nakhla came first, and Badr began as an attempt to seize a caravan. Mohammed first rebuked the raiders of Nakhla, then took the booty.", [
     ('Nakhla', T('sira-caravan-raids', 0)), ('The Badr caravan', T('sira-caravan-raids', 1))]),
   ('The persecution in Mecca', "Torture is well attested. Killing is recorded for very few named people.", [
     ('What is attested', T('sira-thirteen-years', 0)), ('What the word can carry', T('sira-thirteen-years', 1)), ('The dating is right', T('sira-thirteen-years', 2))]),
   (REPLY, "Defenders say the raids continued a war that Quraysh began by expelling the Muslims. The letter does not say so.", [("'An existing war'", T('sira-caravan-raids', 2))]),
  ]),

dict(id='goal-of-jihad', title='The goal of jihad is peace, and it was met in Arabia', verdict='misleading', points=[],
  notes=['cmp-s8-fitna', 'asb-2-193-desist', 'asb-arabia-only'],
  claim=[('cmp-s8-fitna', 'en', None), ('asb-arabia-only', 'en', None), ('asb-2-193-desist', 'en', None)],
  claim_ar=[('cmp-s8-fitna', None), ('asb-arabia-only', None), ('asb-2-193-desist', None)],
  short="In the letter's own commentator, al-Ṭabarī, 2:193 orders fighting until idolatry ends, 'if they desist' means entering Islam, and the promise that Islam will prevail is fulfilled when Jesus descends. The Arabia-only reading is an unnamed 'it is said'.",
  groups=[
   ("'Till there is no sedition' (2:193)", "Fitna here is unbelief in the lexicon and in al-Ṭabarī. Ibn ʿUmar and Ibn al-Humām read it as persecution. No one quoted here reads it as 'sedition'.", [
     ('What fitna means here', T('cmp-s8-fitna', 0)),
     ('What that does to the war aim', T('cmp-s8-fitna', 1)),
     ('The persecution reading', T('cmp-s8-fitna', 4)),
     ('Early support the letter could have cited', T('cmp-s8-fitna', 3, sub=[('the note on "if they desist" covers the truce reading', 'the truce reading is covered next')])),
     ('The best defence', T('cmp-s8-fitna', 2)),
   ]),
   ("'If they desist' (2:193)", "For al-Ṭabarī it means they stop fighting and become Muslims. It is not a commander's truce clause.", [
     ("al-Ṭabarī's reading", T('asb-2-193-desist', 0), T('asb-2-193-desist', 1)),
     ('Truces rest on other proofs', T('asb-2-193-desist', 2)),
     ('The best defence', T('asb-2-193-desist', 3)),
   ]),
   ("'Must be the Arabian Peninsula'", "The commentators look to Byzantium, the whole earth and the end of time. Many called the promise already fulfilled, by proof, and al-Shāfiʿī also by conquest. The limit to Arabia has no named authority.", [
     ('The claim', T('asb-arabia-only', 0)),
     ('9:123', T('asb-arabia-only', 1), T('cmp-s8d-harsh', 0, a='uses 9:123 to show', b='14/575)', pre='The letter ', post='.')),
     ('6:92', T('asb-arabia-only', 2)),
     ('48:28 and 61:9', T('asb-arabia-only', 3)),
     ('Prevailing by proof', T('asb-arabia-only', 4)),
     ("Where the letter's reading appears", T('asb-arabia-only', 5)),
     ('How the reading narrowed', T('asb-arabia-only', 6)),
   ]),
  ]),

dict(id='rules-of-conduct', title="'Do not be severe' and 'those retreating are not to be killed'", verdict='misleading', points=[],
  notes=['cmp-s8d-taghullu', 'rd-mecca-retreating'],
  claim=[('cmp-s8d-taghullu', 'en', None), ('rd-mecca-retreating', 'en', None)], claim_ar=[('cmp-s8d-taghullu', None), ('rd-mecca-retreating', None)],
  short="'Do not be severe' is a mistranslation of 'do not steal from the spoils'. The rule on sparing those who flee comes from a broken chain. The manuals file it under war on Muslim rebels, not war on unbelievers, and Abū Ḥanīfa limits it even there.",
  groups=[
   ("'Do not be severe'", "The Arabic forbids embezzling the spoils, and the letter cuts the order to fight unbelievers that precedes it.", [
     ('The word', T('cmp-s8d-taghullu', 0)),
     ('What was cut, and how al-Nawawī reads it', T('cmp-s8d-taghullu', 1, sub=[('(see the note on mutilation)', '(see <a href="#mutilation">mutilation</a>)')])),
     ('The best defence', T('cmp-s8d-taghullu', 2)),
     ("Point 8's wording", T(ES8, 2, a="The English 'cause, purpose, rules of conduct'", b='the English reorders the three.')),
   ]),
   ("'Those retreating are not to be killed'", "The jurists take this rule from ʿAlī's war against Muslims.", [
     ('The chain', T('rd-mecca-retreating', 0)),
     ("ʿAlī's order at the Camel", T('rd-mecca-retreating', 1)),
     ('Where the manuals file it', T('rd-mecca-retreating', 2)),
     ("The best reply: Muslim's report", T('rd-mecca-retreating', 3)),
     ('The modern book behind footnote 20', T('rd-mecca-retreating', 4, sub=[("The modern book behind the letter's fn. 20. ", '')])),
   ]),
  ]),

dict(id='abu-bakr-orders', title="Abū Bakr's orders to his army", verdict='misleading', points=[],
  notes=['sira-abubakr-chain', 'sira-abubakr-burning', 'cmp-s8d-deacons'],
  claim=[('sira-abubakr-chain', 'en', None), ('cmp-s8d-deacons', 'en', None), ('sira-abubakr-burning', 'en', None)],
  claim_ar=[('sira-abubakr-chain', None), ('cmp-s8d-deacons', None), ('sira-abubakr-burning', None)],
  short="No route of the report found here is sound, which the letter does not say. Those in al-Bayhaqī and Mālik break off before Abū Bakr, and the one in al-Marwazī runs through a narrator the critics abandoned. 'Armed' deacons is the letter's own word, placed inside his speech in English. A report of the same quality has him burn a man alive.",
  groups=[
   ('The report', "None of the Successors who carry it in al-Bayhaqī and Mālik met Abū Bakr. The route in the letter's second source, al-Marwazī, is connected on paper, but only through Kawthar ibn Ḥakīm, whom the critics abandoned.", [
     ('The route the letter uses', T('sira-abubakr-chain', 0)), ('Its grading', T('sira-abubakr-chain', 1, sub=[('Every route is broken.', 'Every one of these routes is broken.'), ('none of them is connected', 'none of these is connected')], post=KAWTHAR))]),
   ("The 'armed' deacons", "The order names a mark, the shaved crown. Weapons are not mentioned. A later narrator, not Abū Bakr, explains that deacons fought.", [
     ('What Abū Bakr is reported to say', T('cmp-s8d-deacons', 0)), ('Who the deacons are', T('cmp-s8d-deacons', 1)), ("Where 'combatant' comes from", T('cmp-s8d-deacons', 2, sub=[('is not graded here', 'is very weak (its grading is given above)')]))]),
   ('The man he had burned', "An equally broken report, which the letter leaves out.", [
     ('al-Fujāʾa', T('sira-abubakr-burning', 0)), ('The same kind of chain', T('sira-abubakr-burning', 1))]),
  ]),

dict(id='prisoners-forbidden', title='Killing prisoners is forbidden', verdict='false', points=[],
  notes=[PRI, OPRI, A47, RPRI], claim=[(PRI, 'en', None), (A47, 'en', None)], claim_ar=[(PRI, None), (A47, None)],
  short="All four schools let the ruler kill adult male captives. An early minority did forbid it, and the letter never cites them. Its own rule, no killing except for 'war criminals', is close to the personal view of al-Zuḥaylī, a modern jurist, stated here as Islamic law.",
  groups=[
   (QURAN, "47:4 does say 'grace or ransom'. Al-Ṭabarī and al-Qurṭubī still keep killing open, against some early exegetes. 8:67 faults the ransom at Badr.", [
     ('47:4 and abrogation', T(A47, 1)),
     ('The occasion of 8:67', T(A47, 2)),
     ("Qatāda and al-Qurṭubī on 47:4", T('rd-qatada-captives', 3)),
     ("al-Ṭabarī's own ruling", T(OPRI, 2)),
   ]),
   (SCHOOLS, "Killing is among the ruler's options in every manual.", [
     ('Mālikī', T(PRI, 1, sub=[(', below', '')])),
     ('Ḥanafī', T(PRI, 2, sub=[('or leaves them free as dhimmīs', 'or leaves them free as dhimmīs (<span lang=ar dir=rtl>وإن شاء تركهم أحرارا ذمة للمسلمين</span>)')])),
     ('Shāfiʿī', T(PRI, 3)),
     ('Ḥanbalī', T(PRI, 4), T(ES8, 2, a='in al-Mughnī the imam may kill', b='9/220–221)', pre='The test is the interest of the Muslims: ', post='.'), T(A47, 3, a='al-Shāfiʿī, al-Awzāʿī, Abū Thawr', b='Abū Thawr', pre='Ibn Qudāma lists with them ', post='.')),
     ('Agreement claimed', T(PRI, 12)),
     ("Abū ʿUbayd's three practices", T(OPRI, 3)),
   ]),
   ('Why the Ḥanafīs forbid letting captives go', "A freed fighter strengthens the enemy, so 'pardon' is the option this school rules out.", [
     ('al-Marghīnānī', T(PRI, 6)), ('al-Sarakhsī', T(PRI, 7)), ('The split over exchange', T(PRI, 8)), ('The narrow exceptions', T(PRI, 9)), ('In short', T(PRI, 10)),
   ]),
   ('The early minority the letter could have cited', "Ibn ʿUmar, al-Ḥasan and ʿAṭāʾ are reported against killing captives. Al-Qurṭubī also lists the same three among those who leave the imam every option. Al-Ṭabarī records the view and rejects it.", [
     ('In al-Ṭabarī', T(OPRI, 1)),
     ('In Ibn Qudāma', T(PRI, 11, a='Ibn Qudāma reports, in the passive', b='1/32)', post='.', sub=[('killing prisoners (', 'killing prisoners (<span lang=ar dir=rtl>كراهة قتل الأسرى</span>, ')])),
     ('Its proof from the Qurʾān', T(PRI, 13)),
   ]),
   ("Where the letter's rule comes from", "It is neither the schools' rule nor the early minority's. It matches al-Zuḥaylī, who marks it as his own opinion.", [
     ("'War criminals' and al-Zuḥaylī", T(PRI, 11, a='in the next paragraph it allows', b='on the treatment of captives).', pre="The letter's rule is not the early minority's either: ")),
     ('What the letter drops', T(OPRI, 4, a='«فلا يجوز قتل الأسير في رأيي', pre='Al-Zuḥaylī (modern) writes ')),
     (VERSIONS, T(OPRI, 0, a="the English calls the result 'Islamic Law'", pre='On the rule itself, ')),
   ]),
   (MODERN, "The Saudi committee claims a consensus for the ruler's choice, killing included.", [
     ('The Saudi Permanent Committee', T(RPRI, 1), T(RPRI, 3, a="The committee's 'consensus of the imams' is its own claim", b='is its own claim', post=', against the early minority above.')),
     ('The Kuwaiti encyclopedia', T(RPRI, 2)),
   ]),
  ]),

dict(id='regular-soldier', title='Only two captives at Badr, and never a regular soldier', verdict='false', points=[],
  notes=[SOL, BADR, REG], claim=[(BADR, 'en', None), (REG, 'en', None), (SOL, 'en', None)], claim_ar=[(BADR, None), (REG, None), (SOL, None)],
  short="After Banū Qurayẓa surrendered, their fighting men were killed as a class: about four hundred in the soundest count. The sources record no trial and no war crime for the two men at Badr.",
  groups=[
   ('Banū Qurayẓa', "The verdict was on 'their fighting men', every male who had reached puberty.", [
     ('The verdict', T(SOL, 0)),
     ('The number, and who was spared', T(SOL, 4, a='The soundest count of the Qurayẓa dead', drop=[('At Badr ʿUqba, a captive', "sound chain per al-Arnaʾūṭ. On")], sub=[(' the other side, al-Bukhārī', ' On the other side, al-Bukhārī')])),
     ('What the jurists drew from it', T(SOL, 1, sub=[('who numbered between six hundred and seven hundred', 'who numbered between six hundred and seven hundred\' (<span lang=ar dir=rtl>وهم بين الستمائة والسبعمائة</span>)')])),
   ]),
   ('Badr', "Two bound captives, killed on the march home for what they did in Mecca.", [
     ('al-Naḍr and ʿUqba', T(BADR, 0)), ('Their offence', T(BADR, 1)), ("'Only two' is a cut quotation", T(BADR, 3)),
   ]),
   ('Khaybar, Kaʿb and Abū Rāfiʿ', "A captive tortured for hidden treasure (in Ibn Isḥāq the same man is then beheaded), and two men killed by surprise at night.", [
     ('Khaybar', T(REG, 1)), ('Kaʿb ibn al-Ashraf', T(REG, 2)), ('Abū Rāfiʿ', T(REG, 3)),
   ]),
   (REPLY, "Qurayẓa broke a treaty, and Kaʿb incited. That explains the killings. It does not make every man a war criminal.", [
     ('Qurayẓa as treaty-breakers', T(SOL, 2)), ('Kaʿb, Abū Rāfiʿ and Kināna', T(REG, 4)),
   ]),
   (VERSIONS, "The Arabic concedes more than the English.", [
     ("'Other than the leaders'", T(SOL, 3)), ("'Only' is added in English", T(BADR, 2, sub=[('The notes on the conquest of Mecca and on Khaybar test that.', 'Khaybar, above, and <a href="#pardon-and-amnesty">the conquest of Mecca</a> test that.')])),
   ]),
  ]),

dict(id='pardon-and-amnesty', title="The true Sunna on captives is pardon and amnesty", verdict='misleading', points=[],
  notes=[AMN, MEC, TUL], claim=[(AMN, 'en', None), (MEC, 'en', None), (TUL, 'en', None)], claim_ar=[(AMN, None), (MEC, None), (TUL, None)],
  short="The words 'Go, for you are free' have no sound chain. In the sound report of the same day the safety comes after an order to cut Quraysh down, and other reports name people to be killed even if they clung to the Kaʿba.",
  groups=[
   ("'Go, for you are free'", "No established chain. Al-ʿIrāqī and the modern al-Albānī call it weak.", [
     ('Its grading', T(AMN, 0)), ("The page the letter cites", T(AMN, 2)), ("The letter's second source", T(AMN, 6)),
   ]),
   ('What happened that day', "First the order 'mow them down', then the plea, then the safety.", [('Muslim 1780', T(AMN, 1))]),
   ('The kill list', "Four men and two women in the chained report, more in Ibn Isḥāq. For two singing girls the only offence he records, without a chain, is satire.", [
     ('The chained report', T(AMN, 3), T(MEC, 3, a='Al-Arnaʾūṭ: «إسناده حسن»')),
     ("Ibn Isḥāq's list", T(MEC, 0), T(MEC, 1, a='al-Ḥuwayrith, «وَكَانَ', b='same page.', pre='It includes ')),
     ('What each was accused of', T(AMN, 4)),
     ('Who was killed and who was spared', T(MEC, 2, b='has a chain (Abū Dāwūd 4358).')),
   ]),
   (SCHOOLS, "For male prisoners the Ḥanafīs hold the reverse: death, enslavement or life as dhimmīs under Muslim rule, with no release and no ransom.", [('The Ḥanafī rule', T(AMN, 5, b='a freed fighter strengthens the enemy', post=' (see <a href="#prisoners-forbidden">killing prisoners</a>).'))]),
   (VERSIONS, "'Free' hides a legal status: in the lexicon, captives spared enslavement; for al-Bayhaqī, people under a conditional safety.", [("What ṭulaqāʾ means", T(TUL, 0)), ('A second sense: converted by force', T(TUL, 1, sub=[(' (see the note "Conquest of Mecca: amnesty with a kill list")', '')]))]),
   (REPLY, "Amnesty was the rule and the killings the exception. True, but the letter never mentions the exceptions.", [('Rule and exception', T(MEC, 4))]),
  ]),

dict(id='captives-kindness', title='Mohammed ordered that captives be treated kindly', verdict='accurate', points=[],
  notes=['rd-qatada-captives', 'cq-B6-istiab-812'], claim=[('rd-qatada-captives', 'en', None), ('cq-B6-istiab-812', 'en', None)], claim_ar=[('rd-qatada-captives', None), ('cq-B6-istiab-812', None)],
  short="The quotation is accurate and supports kind treatment in custody. The same page keeps the ruler's option over the captive's life, and the English footnote credits one source with another's words.",
  groups=[
   ('The page the letter cites', "Al-Qurṭubī has Qatāda's words, and beside them one view that the sword verse abrogated the feeding of captives, which others reject.", [
     ("Qatāda's words", T('rd-qatada-captives', 0)),
     ('What else the page says', T('rd-qatada-captives', 1)), ('What it supports', T('rd-qatada-captives', 2, sub=[('(see the note on that sentence)', '(see <a href="#prisoners-forbidden">killing prisoners</a>)')])),
   ]),
   ('The footnote', "Al-Istīʿāb has a different report, on the bonds of al-ʿAbbās.", [
     ('What al-Istīʿāb has', T('cq-B6-istiab-812', 0), T('rd-qatada-captives', 4, a='It has Yazīd ibn al-Aṣamm', b='with all the captives', sub=[('It has Yazīd', 'The occasion: Yazīd')], post="').")),
     (VERSIONS, T('cq-B6-istiab-812', 1)),
   ]),
  ]),

dict(id='killing-the-innocent', title='It is forbidden to kill the innocent', verdict='accurate', gap=True, points=[6],
  notes=[ES6], claim=[(ES6, 'en', None)], claim_ar=[(ES6, None)],
  short="Every school forbids killing women and children on purpose when they do not fight. 'Innocent' is never defined, though, and it is not the test the manuals use: they ask whether a person's blood is protected, by Islam or by a safe-conduct.",
  groups=[
   (SCHOOLS, "Agreement covers women and children who do not fight. Monks and old men are disputed.", [
     ("al-Nawawī on the agreement", T(ES6, 1)),
     ("'Innocent' is not the test", T(ES6, 3, sub=[("'Innocent' is not the manuals' test either. ", '')])),
   ]),
   ("The letter's own text", "The verses it quotes for 'any soul' carry an exception.", [('17:33 and 6:151', T(ES6, 2, sub=[(' See also the notes on §6 and §8.', '')]))]),
  ]),

dict(id='only-combatants', title='Only combatants may be killed, and the rest die by accident', verdict='misleading', points=[],
  notes=['aud-p16-noncombatants', 'cmp-s8d-dharari', 'cmp-s8d-accident'],
  claim=[('aud-p16-noncombatants', 'en', None), ('cmp-s8d-dharari', 'en', None), ('cmp-s8d-accident', 'en', None)],
  claim_ar=[('aud-p16-noncombatants', None), ('cmp-s8d-dharari', None), ('cmp-s8d-accident', None)],
  short="The stronger view in the Shāfiʿī school allows killing monks and old men who do not fight. The hadith the letter calls an accident is about a planned night raid, where Mohammed was asked about the children who would be hit and answered: 'They are of them.'",
  groups=[
   (RECORD, "He forbade killing women and children, and he allowed night raids in which they would be hit.", [
     ('For the letter', T(ES6, 4, a='when a woman was found killed on a raid', b='so a woman who fights may be killed.', sub=[('when a woman', 'When a woman')])),
     ("'They are of them'", T(ES6, 4, a='Mohammed was asked about a deliberate night raid', b='5/45', post='.')),
     ('Foreseen, not accidental', T(ES6, 4, a='The not-knowing is part of the method', b='nobody forces a night raid on him.')),
     ('The raids were not defence', T(ES6, 4, a='The raids in question were not defence.', b='afterwards is not necessity.', drop=[("The defence's only answer is Ibn Isḥāq's report", 'is still an attack the Muslims began.')]), T(ES6, 4, a='The commander chooses the hour', b='cannot call the civilian dead an accident.')),
     ('The dawn raid', T(ES6, 4, a='In another version the Companion asks', b='26/351)', post='.')),
     ('A slave woman killed for insult', T(ES6, 4, a='when a blind man killed the slave woman', b='strong chain per al-Arnaʾūṭ.', sub=[('when a blind', 'When a blind')])),
   ]),
   (SCHOOLS, "Most scholars spare monks and the very old, as the letter says. The stronger Shāfiʿī view permits killing them, and most jurists permit the night raid if women and children are not the target.", [
     ('The Shāfiʿī rule', T('aud-p16-noncombatants', 0)),
     ('What supports the letter', T('aud-p16-noncombatants', 1)),
     ('The night raid in the schools', T('cmp-s8d-accident', 0, sub=[('and here the deaths are the known outcome of a chosen night attack (see {{note:es-06-innocent}})', 'and here the deaths are the known outcome of a chosen night attack')]), T('cmp-s8d-accident', 1)),
     ('Aiming at children, and the dissent', T(ES6, 4, a='Even Ibn Ḥajar, who says', b='a minority against the majority.')),
   ]),
   (VERSIONS, "The Arabic asks about children. The English says 'bystanders'.", [
     ('The word dharārī', T('cmp-s8d-dharari', 0)),
     ('A legal glossary, and the reading of the hadith', T('cmp-s8d-dharari', 1, b='children will foreseeably be killed.')),
   ]),
  ]),

dict(id='harshness', title="'Be harsh with them' applies only during war", verdict='disputed', points=[],
  notes=['cmp-s8d-harsh'], claim=[('cmp-s8d-harsh', 'en', [0])], claim_ar=[('cmp-s8d-harsh', None)],
  short="For 9:123 the letter is close to al-Ṭabarī. The harshness of 9:73 covers the hypocrites too, who were not at war, so it is not limited to wartime.",
  groups=[(QURAN, "One verse fits the letter. The other does not.", [
     ('9:123', T('cmp-s8d-harsh', 0, a='Al-Tabari ties the harshness', b='which supports "during war".'), T('cmp-s8d-harsh', 0, a='Ibn Zayd, quoted by al-Tabari')),
     ('9:73', T('cmp-s8d-harsh', 1))])]),
]
ORDER = ['jihad-defensive', 'who-struck-first', 'goal-of-jihad', 'jihad-communal', 'parents-consent', 'greater-jihad', 'jihad-gives-life',
         'jihad-against-muslims', 'not-jihad-but-hiraba', 'killing-the-innocent', 'only-combatants', 'rules-of-conduct', 'abu-bakr-orders', 'harshness',
         'prisoners-forbidden', 'regular-soldier', 'pardon-and-amnesty', 'captives-kindness']
ENTRIES.sort(key=lambda e: ORDER.index(e['id']))
