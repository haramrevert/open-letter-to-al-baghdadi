"""Envoys and journalists, and declaring Muslims unbelievers: merged entries."""
from merge import T
from content.shared import *

E7, SEQ, ITT, ALI, REF = 'es-07-envoys-journalists', 'rd-envoy-sequel', 'cmp-s7-ittifaq', 'cmp-ali-envoys', 'ref-ahmad-6-306-emissaries'
TAK, E9, INT, ORI, REC, SLP = 'mp-s21-takfir-rule', 'es-09-takfir', 'aud-f4-intention', 'ef-origin-intention', 'rec-onrecord-takfir', 'aud-f4-slips-accurate'
GRP, NON, DIS, DBT = 'aud-f4-group-takfir', 'aud-f4-non-takfir', 'cq-C1-ibn-taymiyya-distinction', 'cmp-s9c-doubt'
QIB, ZAK, TAB, ASL, SAL = 'aud-p18-qiblah', 'mp-s9-zakat-war', 'cmp-s9a-tabayyanu', 'cmp-s9a-asl', 'cmp-s9b-salam'
LAT, DEE, P99, SHK, HYP, DHA, ACC = 'late-origin-interpret-deeds', 'cmp-s9c-deeds', 'mp-s22-99-percent', 'rd-shirk-moot', 'late-hypocrites-accurate', 'aud-p20-dhahabi', 'cmp-accurate-renderings'

M = {
'envoys-journalists': dict(
  short="That envoys may not be killed is a firm rule. Extending it to journalists and aid workers is the authors' own analogy, stated as Islam. The manuals protect a man because he carries messages between two sides. Ḥanafī and Ḥanbalī texts refuse the claim of one who carries none. The Arabic adds 'by agreement' without a source.",
  groups=[
   (MANUALS, "The envoy is safe because messages must pass between enemies. In the Ḥanafī and Ḥanbalī view he is safe until he has delivered his message and gone back.", [
     ('The rule', T(E7, 1, a='Al-Nawawī, Rawḍa 10/244', b="('it is not permitted to kill the unbelievers' envoy').")),
     ('Its ground', T(SEQ, 2, a='The Ḥanbalī manual grounds')),
     ('What an envoy is', T(SEQ, 3, b='al-Mughrib 1/398.')),
     ('Why he is immune', T(SEQ, 3, a='The manuals give the reason'))]),
   ('Journalists and aid workers', "They were seized, not sent. The manuals have other protections that the letter never argues.", [
     ('Metaphor as a premise', T(E7, 2, drop=[('The Arabic body adds', 'and gives no source;')], b='or against it.', sub=[(' no senior scholar', ' No senior scholar')])),
     ('Safe-conduct and custom', T(SEQ, 4))]),
   (RECORD, "He spared Musaylima's envoys. Ibn Masʿūd later had one of them beheaded. Mohammed had a hostile poet killed.", [
     ("Musaylima's envoys", T(SEQ, 0), T(E7, 3, a="To Musaylima's two envoys", b="the second's chain sound.")),
     ("'Today you are not an envoy'", T(SEQ, 1), T(SEQ, 2, b='the immunity lasts only for the mission.')),
     ('Kaʿb ibn al-Ashraf, a poet killed for his words', T(E7, 3, a='Of Kaʿb ibn al-Ashraf'))]),
   (VERSIONS, "The Arabic claims agreement and calls the men 'envoys sent'. The English drops both.", [
     ("'Forbidden by agreement'", T(ITT, 0), T(ITT, 1, b='nobody sent them to ISIS.')),
     ('What the word can mean', T(ITT, 2)),
     ("'Envoys sent to it'", T(ALI, 0), T(ALI, 1)),
     ('Aid workers', T(E7, 2, a='The Arabic summary names only journalists', b="'aid workers'."))]),
   ("The letter's reference", "Correct in the edition it uses.", [('Musnad 6/306', T(REF, 0), T(REF, 1))]),
  ]),

'takfir-open-declaration': dict(
  short="The manuals of all four schools make a person an unbeliever by deliberate, clear words of unbelief, jokes included, and by certain acts. Intent decides only what can be read two ways. 'Intention of disbelief' is a Ḥanafī minority view, recorded and rejected in the school's own books. The letter's best support is a rule of caution for fatwas on a named person, which it presents as the doctrine.",
  groups=[
   (SCHOOLS, "The intent that counts is the intent to say it, not the intent to disbelieve.", [
     ('Ḥanafī', T(INT, 0), T(TAK, 6, a='Majmaʿ al-anhur', b='1/688', pre='The passage is quoted again in ', post='.'), T(INT, 1, a='Ibn ʿĀbidīn on the man who jokes')),
     ('Mālikī', T(TAK, 4, a='Khalīl'), T(E9, 1, a="Khalīl's matn", b='if worn in play.'), T(E9, 0, a='Ibn al-ʿArabī, quoted by al-Qurṭubī', b='8/197', post='.'), T(REC, 5, b='but only for insulting Mohammed.', sub=[('The Mālikī al-Qāḍī', 'Al-Qāḍī')])),
     ('Shāfiʿī', T(E9, 1, a='al-Nawawī, Rawḍa 10/64', b='prostrating to an idol.'), T(TAK, 3, a='al-Nawawī', pre='In his manual, ')),
     ('Ḥanbalī', T(TAK, 5, a='al-Buhūtī'), T(E9, 1, a='al-Buhūtī', b="('even if he was joking').")),
     ('Ibn Taymiyya', T(INT, 3), T(ORI, 5, b='Majmūʿ 5/306', post='.')),
     ('The definitions agree', T(INT, 1, b='not the intent to disbelieve.', sub=[("The fiqh dictionaries and the schools' manuals", "The fiqh dictionaries and the schools' manuals")]))]),
   (QURAN, "16:106 excepts the man who was forced. The men who joked (9:65-66) were told they had disbelieved. 63:1 is about a true profession that hides unbelief.", [
     ('16:106', T(INT, 6, a='16:106 came down', b='the case the verse excepts.')),
     ('9:65-66', T(INT, 6, a='9:65-66 came down', b='14/333-334', post='.')),
     ('63:1', T(INT, 6, a='63:1 is the reverse case'))]),
   ("Where the letter's condition comes from", "A minority opinion among the Ḥanafīs, and a remark by a Ḥanbalī that Ibn Taymiyya calls a gross slip.", [
     ('A Ḥanafī minority', T(ORI, 1, a='on the case', b="does not believe kufr')", pre='Ibn Nujaym records it ', post=':'), T(ORI, 4), T(INT, 2, drop=[('Ibn ʿĀbidīn quotes', 'of his religion\'), 4/224.')])),
     ("Abū Yaʿlā's remark", T(ORI, 2, a='A remark of al-Qāḍī Abū Yaʿlā')),
     ("The letter's own form", T(ORI, 3)),
     ('A rule for ambiguous words', T(E9, 2, a="The summary's wording echoes", b='renders it fairly.'))]),
   (REPLY, "The mufti looks for any reading that avoids takfīr. That restrains the fatwa on a named person; it does not change the doctrine.", [
     ("Ibn Nujaym's caution", T(INT, 4, b='not a rule of fatwa caution.')),
     ("The letter's best support on the page", T(ORI, 1, a="The page also has the letter's best support", b='5/135.', sub=[(', as the summary above shows', '')])),
     ('The outward act decides', T(INT, 4, a='the tradition judges by the outward act')),
     ("al-Ṭaḥāwī's creed", T(ORI, 5, a='The oldest creed in the chain', b='not of an intention to disbelieve.'))]),
   (RECORD, "He protected people who professed Islam, even clumsily. Those reports are not about words of kufr.", [
     ('Usāma, and Khālid at Banū Jadhīma', T(E9, 3, a='When Usāma killed a man'))]),
   (MODERN, "The Saudi fatwa bodies and Ibn ʿUthaymīn hold the reverse in print.", [
     ('In outline', T(REC, 0, b='not common ground', post='.')),
     ("Ibn ʿAbd al-Wahhāb's nullifiers, endorsed by Ibn Bāz", T(REC, 1, sub=[('</b>, whose books the letter blames ISIS for distributing, in his ten nullifiers of Islam.', '</b> wrote the ten nullifiers of Islam, and the letter blames ISIS for distributing his books.'), ('see the note on ʿIyāḍ', 'see <a href="#takfir-of-groups">takfīr of groups</a>')])),
     ('The Saudi Permanent Committee', T(REC, 2)), ('Ibn ʿUthaymīn', T(REC, 3)), ('al-Fawzān', T(REC, 4))]),
   (HOLDS, "Genuine slips and compulsion are excused, 'according to all' in Ibn Nujaym's words. ʿIyāḍ refuses the plea of a slip from one who insulted Mohammed.", [
     ('Slips and compulsion', T(SLP, 0), T(SLP, 1, b='genuine slip.')), ('The man who found his camel', T(SLP, 2))]),
  ]),

'takfir-of-groups': dict(
  short="Al-Qāḍī ʿIyāḍ and Ibn Taymiyya declare whole groups unbelievers, and both make refusing some takfīr an act of unbelief itself. The caution the letter quotes from Ibn Taymiyya is real, and it concerns the named individual. The Arabic is narrower than the English: it forbids wholesale takfīr of specified people.",
  groups=[
   ('al-Qāḍī ʿIyāḍ', "He claims consensus on the unbelief of whole sects, and himself declares an unbeliever whoever hesitates about followers of other religions.", [
     ('Whole groups', T(GRP, 0), T(GRP, 1, drop=[('After the consensus claim (2/610):', "the letter's doubter rule.")])),
     ('Whoever refuses takfīr', T(NON, 0)), ('How far his rule reaches', T(NON, 1))]),
   ('Ibn Taymiyya', "He separates the statement from the speaker, and still condemns groups and those who doubt.", [
     ('The distinction is his', T(DIS, 0)), ('What he does with it', T(DIS, 1)), ('Against the three rules, and the best support for them', T(DIS, 2))]),
   ('Individual and group', "Judging a group is a looser procedure than judging a person. The letter speaks of persons, and ISIS mostly judged groups.", [
     ('Two procedures', T(INT, 5)), ('What the letter leaves out', T(GRP, 2))]),
   (VERSIONS, "The English reverses the Arabic on whoever doubts.", [("'Who do not doubt'", T(DBT, 0), T(DBT, 1))]),
  ]),

'people-of-the-qibla': dict(
  short="That a professed Muslim is presumed a Muslim is common ground. The letter makes it absolute: it drops 'for a sin' from its quotation, and leaves out that Abū Bakr fought people who said the shahāda and refused zakat.",
  groups=[
   ("'People of the qibla'", "The reports forbid takfīr 'for a sin'. The letter drops those words, and their chains are weak or disputed. A sounder report, from Jābir, is not cited.", [
     ('The missing words', T(QIB, 0)), ('The two reports', T(QIB, 1)), ('What the words change', T(QIB, 2)),
     ("The editors' gradings", T(QIB, 3)), ('The rule with its exception', T(QIB, 4)), ('The support the letter does not cite', T(QIB, 5))]),
   ("The war on the zakat-refusers", "ʿUmar raised the letter's own hadith against this war, and gave way.", [
     ('ʿUmar and Abū Bakr', T(ZAK, 0), T(ZAK, 1), T(ZAK, 5)),
     ('Were they rebels?', T(ZAK, 2), T(ZAK, 16, a='Ibn Qudāma, for the Ḥanbalīs')),
     ('Were they apostates?', T(ZAK, 3), T(ZAK, 6), T(ZAK, 7), T(ZAK, 8), T(ZAK, 9)),
     ('Later scholars who judge by the act', T(ZAK, 11), T(ZAK, 12), T(ZAK, 13), T(ZAK, 14), T(ZAK, 15)),
     ('Either way', T(ZAK, 17))]),
   (QURAN, "4:94 asks for verification. In al-Ṭabarī's reading 4:90 protects hypocrites because of a truce, not because they professed Islam.", [
     ("4:94, 'verify'", T(TAB, 0)), ('Its setting', T(TAB, 1)), ("4:90, 'offer you peace'", T(SAL, 0))]),
   (VERSIONS, "A default rule in Arabic becomes the essence of Islam in English.", [("'Quintessentially'", T(ASL, 0))]),
  ]),

'interpreting-deeds': dict(
  short="No source was found for the rule in this form. The nearest one is about doctrines, not deeds. The Arabic limits it to deeds on which Muslims differ, which has classical support, and the English widens it to all deeds. In section 22 the letter appears to break it, unless ISIS's own declaration said what the letter infers, which was not checked.",
  groups=[
   ('Two rules and their sources', "The first moves a rule about doctrine to deeds. The second makes a Ḥanafī rule for fatwas into a general ban.", [
     ('In outline', T(LAT, 0)), ("'The implication of a doctrine is not a doctrine'", T(LAT, 1)),
     ('No takfīr where scholars differ', T(LAT, 2, a='He supports it from', b='listed before it.', pre="The second rule is Ibn Nujaym's rule for fatwas: no fatwa of unbelief where the words can be read in a good sense or the unbelief is disputed. It is quoted under " + link('takfir-open-declaration', 'open declaration') + '. ', sub=[('He supports it', 'He supports it')]), T(LAT, 2, a='the sentence after it,', b='in a fatwa\')', pre='In al-Baḥr ', post='.', sub=[('the sentence after it,', 'the sentence after the rule is')]), T(LAT, 2, a='narrower in its measure of dispute', pre='The rule is also '))]),
   (VERSIONS, "Taken at its word, the English would end all judging of apostasy by acts.", [
     ("'Particularly when'", T(DEE, 0)), ('What follows from the English', T(DEE, 1))]),
   ('Does the letter keep the rule?', "It reads ISIS's declaration of a caliphate as takfīr of 99% of Muslims, and quotes no statement saying so.", [
     ('Section 22 against section 9', T(P99, 0), T(P99, 1, a='Declaring a caliphate is such a deed')), ('Two limits', T(P99, 2, a='First, the letter frames'))]),
  ]),

'shirk-is-moot': dict(
  short="The hadith speaks of Satan's despair of being worshipped in the Peninsula. It gives no guarantee, and al-Bukhārī has a sound report that idols will be worshipped there again before the Hour, which Ibn Ḥajar places after the last believers have died.",
  groups=[
   ('The two reports', "One speaks of despair, the other of a return to idols before the end.", [
     ("The letter's report", T(SHK, 0)), ('The report it leaves out', T(SHK, 1))]),
   ('What the report can prove', "It does not make unbelief impossible, and Arabs did turn back within months of Mohammed's death.", [
     ('Despair is not a guarantee', T(SHK, 2)), ("'Moot' is too strong", T(SHK, 3))])]),

'hypocrites-spared': dict(
  short="Quoted accurately, with the right reference. The letter leaves out that ʿUmar asked to kill one of them, and that scholars disputed whether the pardon lasted.",
  groups=[
   (HOLDS, "The report and the reference are right.", [('The report, and how long the pardon lasted', T(HYP, 0))]),
   ('What is left out', "ʿUmar asked for permission to kill, and was refused.", [("ʿUmar's request", T(HYP, 1), T(HYP, 2))])]),

'takfir-quotations': dict(
  short="Al-Dhahabī is quoted correctly, and most of the letter's renderings hold. The quotation is an aside about Muslims who keep the prayers, and Ibn Taymiyya's written rulings show its limits.",
  groups=[
   ('al-Dhahabī and Ibn Taymiyya', "An oral remark in a biography, not a ruling on acts of kufr.", [
     ('The quotation', T(DHA, 0)), ('What the written rulings say', T(DHA, 1, drop=[('In al-Ṣārim al-maslūl', "heedless of his belief'.")]))]),
   (VERSIONS, "Most renderings are accurate. Two are not.", [
     ('The renderings', T(ACC, 0, sub=[('see the note "Do not steal from the spoils" became "do not be severe"', 'see <a href="#rules-of-conduct">the rules of conduct</a>')])), ('Overall', T(ACC, 1))])]),
}
