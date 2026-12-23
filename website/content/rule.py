"""Rebellion, the caliphate, homeland and emigration: merged entries."""
from merge import T
from content.shared import *

E21, QUI, ORB, REF = 'es-21-rebellion', 'aud-f5-quietism-accurate', 'rec-onrecord-rebellion', 'rd-s21-refs-accurate'
BAW, CBA, SEC = 'aud-f5-kufr-bawah', 'cmp-s21-bawah', 'aud-f5-national-security'
LEV, TAK = 'rd-ibn-abbas-levels', 'mp-s21-takfir-rule'
E22, CON, ORI, ORC, IJM, HOC, DIL = 'es-22-caliphate', 'aud-f6-consensus', 'ef-origin-consensus', 'rec-onrecord-caliphate', 'cmp-s22-ijma-triple', 'rec-holds-caliphate', 'mp-s22-dilemma'
SER, TAG, OBL, CEN = 'aud-f6-umar-sermon', 'cmp-s22-umar-taghirra', 'rd-caliphate-obligatory', 'rd-century-claim'
E23, CIT, WRE, WAT, RAZ, HYP, MED, MEC = 'es-23-homeland', 'corr-s23-citizenship', 'rec-onrecord-watan', 'cmp-s23-watan', 'rd-razi-homeland', 'rd-q4-66-hypocrites', 'rd-medina-emigrants', 'rd-s23-mecca-accurate'
E24, S24, OHI, RHI, F3, P22, ALI = 'es-24-emigration', 'cmp-sum24-hijra', 'ef-origin-hijra', 'rec-onrecord-hijra', 'aud-f3-emigration', 'aud-p22-refs', 'cmp-ali-hijra'

M = {
'armed-rebellion': dict(
  short="The ban on armed revolt against a sinful ruler is the later majority view, and hadiths support it. The letter states it as 'Islam' and leaves out the dissent. Jurists from three of the schools hold or report the view that an openly sinful ruler loses his office, and al-Qāḍī ʿIyāḍ says the same of one who changes the Sharia.",
  groups=[
   ('What the schools record', "A dispute, which some later writers call a consensus.", [
     ('The claim of consensus', T(QUI, 0, a='Al-Nawawī claims consensus', drop=[("But his removal grounds are wider", 'calling to it.')])),
     ('al-Qāḍī ʿIyāḍ: a change to the Sharia ends his authority', T(BAW, 1)),
     ('Deposing the openly sinful ruler', T(QUI, 1)),
     ('The ruler who sets the Sharia aside', T(QUI, 2, drop=[('Ibn Kathīr says of rulers', 'on Q 5:50.')])),
     ('The ruler who took power by force', T(REF, 2, sub=[('The same proof-text covers', "The hadith 'Listen and obey even if an Abyssinian is given authority over you' also covers")])),
     ('How the ban entered the creeds', T(QUI, 3)),
     ('Removal without strife', T(QUI, 4))]),
   (RECORD, "His recorded words support the ban, short of open unbelief.", [
     ('Obey even if he flogs you', T(E21, 3, a='To Ḥudhayfa', pre='The pledge not to dispute authority is quoted under ' + link('kufr-bawah', 'open unbelief') + '. '))]),
   (MODERN, "Ibn Bāz's test is clear unbelief with proof from God. The Permanent Committee says prayer does not save from unbelief one who prefers man-made law, but it says nothing about revolt.", [
     ('In outline', T(ORB, 0)), ('Ibn Bāz', T(ORB, 2)), ('The Saudi Permanent Committee', T(ORB, 3))]),
   (VERSIONS, "The Arabic protects the ruler while he upholds the prayer. The English protects him unless he stops people praying.", [
     ('The prayer test', T(E21, 1, b='not under the hadith', post='.'))]),
   (HOLDS, "The hadiths are quoted correctly. They bar armed revolt while the prayer is kept, and do not speak of deposition.", [
     ('The two references', T(REF, 0)), ("The letter's strongest proofs", T(REF, 1), T(ORB, 1, a='It does not address deposition', b='Muslim no. 1838', pre='On the prayer test: ', post=').', sub=[('It does not address', 'it does not address')]))]),
  ]),
'kufr-bawah': dict(
  short="The hadith's condition is that the unbelief be open and proven from God. The letter adds the ruler's own admission, which no source read asks for, and a consensus. In the Arabic the consensus is on the act. In the English it is on the person.",
  groups=[
   ('What the hadith asks for', "Open unbelief that others can see, with proof from God.", [
     ('The text', T(E21, 3, a='ʿUbāda ibn al-Ṣāmit reports', b="by its compiler's grading."), T(BAW, 0, drop=[('Al-Bukhārī no. 7056', "proof from God').")])), ("What 'open' means", T(BAW, 2, b='not confessed by the ruler.'), T(CBA, 1, b='state only the prohibition.', drop=[('The root can mean disclosing a secret', 'not a confession.')])),
     ("Ibn Ḥajar's own test", T(E21, 2, a="Ibn Ḥajar's own inference", b='unless he commits kufr\')', post='.')),
     ('Once the unbelief is open', T(ORB, 4, b='Kitāb al-Fitan.'))]),
   ("'National security'", "The letter also calls it permissible to restrict the Sharia on security grounds, and cites nothing.", [
     ('No source', T(SEC, 0)), ('A borrowed title', T(SEC, 1)), ('Against its own next sentence', T(SEC, 2))]),
   (VERSIONS, "The Arabic wants consensus that the act is unbelief. The English wants consensus that the person is a non-Muslim.", [('From the act to the person', T(CBA, 0))]),
   (HOLDS, "Ibn Ḥajar's own test comes close to a consensus.", [('The best defence', T(CBA, 2))]),
  ]),
'levels-of-unbelief': dict(
  short="That the unbelief of 5:44 is not unbelief in God is Ibn ʿAbbās's well-attested view, though the phrase 'unbelief short of unbelief' rests on one disputed narrator. The line between total and partial application of the Sharia, and the clause that forbids rebellion, are the letter's own, placed under his name.",
  groups=[
   ('What Ibn ʿAbbās said', "One report, with a gap in its chain, separates denial from acknowledgement. None separates whole from part, and none mentions rebellion.", [
     ('The report', T(LEV, 0)), ('Its chains', T(LEV, 2)), ('Early views left out', T(LEV, 1))]),
   ('The ruler who sets the Sharia aside', "Ibn al-Qayyim rejects the line between whole and part, and Ibn Kathīr's ruling leaves no room for it. Ibn Taymiyya cuts both ways. Removal is a further question.", [
     ('On his unbelief', T(LEV, 4, a='Ibn al-Qayyim rejects', pre='(1) ')),
     ('On his removal', T(LEV, 5, a='Takfīr and removal are separate', drop=[('(2) Al-Qāḍī ʿIyāḍ, quoted by', 'not folded into it.'), ('(3) The athar from Mohammed', 'own words.')], sub=[('(4) Removal', '(2) Removal'), ('; see the note on the sinful ruler', '')], pre='(1) ',
        post=' Al-Qāḍī ʿIyāḍ names a change to the Sharia beside unbelief, not as part of it. His words, and the hadith that ties obedience to rule by the book, are quoted under ' + link('armed-rebellion', 'armed revolt') + '.')),
     ('Opinions on the other side', T(LEV, 6, a='The view that a sinful ruler')), ('The result', T(LEV, 7))]),
   ('The letter breaks its own rule of takfīr', "It bars takfīr by deeds and on disputed questions, then declares a ruler who prevents the Sharia altogether an unbeliever, by his deed.", [
     ('The two passages', T(TAK, 0), T(TAK, 1)), ('What the schools say', T(TAK, 2, a="Each school's apostasy chapter", b='open declaration', post='. The four texts are quoted under ' + link('takfir-open-declaration', 'open declaration') + '.')), ('The point', T(TAK, 7))]),
   (HOLDS, "The report itself. Ibn al-Qayyim says most of the Companions read the verse the same way.", [('The best defence', T(LEV, 8, sub=[(' (see part B above and the note on the sinful ruler)', '')]))]),
  ]),

'caliphate-consensus': dict(
  short="No text read from a Sunni school asks for the consensus of all Muslims. The one named early author found who does is al-Aṣamm, a Muʿtazilī who held that no caliph is needed. The Shāfiʿī and Ḥanbalī texts accept even a caliph who took power by force, though for al-Juwaynī and Ibn Taymiyya a pledge by a small group without power makes none.",
  groups=[
   (SCHOOLS, "The electors are a body of notables. Conquest is a further route.", [
     ('In outline', T(ORC, 0)), ('Shāfiʿī', T(CON, 1), T(ORC, 3)), ('Ḥanbalī', T(CON, 2, a="al-Buhūtī's base text", pre="Aḥmad's words on the man who takes power by the sword are under 'One imam at a time'. "), T(ORC, 4)),
     ('al-Juwaynī, whom the letter quotes elsewhere', T(CON, 3)), ('The fiqh encyclopedia', T(CON, 5)),
     ('A ruler not all had agreed on', T(CON, 6, b="is the editor's note)", post='.'))]),
   ('Who did ask for consensus', "A Muʿtazilī, an unnamed group that al-Māwardī rejects, and in part a modern author.", [
     ('al-Aṣamm', T(ORI, 0), T(ORI, 1)), ("al-Māwardī's unnamed group", T(ORI, 2)), ('Aḥmad and al-Zuḥaylī', T(ORI, 4))]),
   (RECORD, "By ʿUmar's account he named no successor.", [('ʿUmar, asked to name one', T(E22, 3, a='ʿUmar, asked to name one', b='(al-Bughā no. 6792).'))]),
   ('Conquest, and one imam', "On this route the texts bind every Muslim to the man who holds power, if he meets the conditions they keep.", [
     ('Seizing the office', T(HOC, 3)), ('One imam at a time', T(HOC, 4, sub=[(', quoted above,', '')])), ('Opinions that allow several', T(HOC, 5)), ('Applied to 2014', T(HOC, 6))]),
   ("'Either they are Muslims and did not appoint you'", "The dilemma assumes that every Muslim takes part in making a caliph. The classical theory says that only the electors do.", [
     ('Who must know the caliph', T(DIL, 1)), ('What follows', T(DIL, 2, b="not a militia's own council", post='.')),
     ("Abū Bakr's pledge", T(DIL, 3)), ('A limit on this point', T(DIL, 4)), ('What the precedent does not prove', T(DIL, 6))]),
   (MODERN, "Two Saudi authorities accept a caliph who took power by force. Al-Fawzān's quotation adds that the people must unite on him.", [('Ibn ʿUthaymīn', T(ORC, 1)), ('al-Fawzān', T(ORC, 2))]),
   (VERSIONS, "The Arabic says ijmāʿ three times, of states, of scholarly bodies and of the public.", [('ijmāʿ', T(IJM, 0))]),
   (HOLDS, "On the route of pledge, by al-Juwaynī's and Ibn Taymiyya's test, a self-appointed group without power makes no caliph.", [
     ('In outline', T(HOC, 0)), ("Aḥmad's description of the imam", T(CON, 6, a="The letter's best reply", b="for the letter's condition", post='.')), ('Ibn Taymiyya', T(HOC, 1)), ("al-Juwaynī's test", T(HOC, 2, a='By that test', pre="Al-Juwaynī asks for a following with evident power. "))]),
  ]),
'umar-on-consultation': dict(
  short="ʿUmar does say this, and the rule asks for consultation, not consensus. In the same sermon he grants that Abū Bakr's own pledge was sudden, that ʿAlī and al-Zubayr stayed away, and that God averted its evil, and he calls it an exception. The letter leaves that out.",
  groups=[
   ('The rest of the sermon', "The first caliph was chosen in a hurried meeting.", [
     ("'A sudden, unplanned affair'", T(E22, 2, a="The letter's own source, ʿUmar's sermon", b='(al-Bukhārī no. 6830)', post='.'), T(SER, 0)), ('An exception, by his own account', T(SER, 1)),
     ("'We leapt on Saʿd'", T(E22, 3, a='tells how, once the pledge', b='so the hasty pledge is no precedent', pre='ʿUmar ', post='.')),
     ('What the commentators make of it', T(DIL, 5, a='من بايع', pre="ʿUmar's warning reads: ", b="which is the dilemma's premise."))]),
   (HOLDS, "The rule stands as one of consultation.", [("al-Azharī's reading", T(E22, 3, a='That is the sentence the letter quotes', b="notables')."))]),
   (VERSIONS, "'Has fooled himself' is not in ʿUmar's words.", [('taghirra', T(TAG, 0)), ('The wording', T(TAG, 1))]),
  ]),
'caliphate-obligatory': dict(
  short="Both statements check out. The 1924 date has a cost: the Ottomans were not of Quraysh and ruled without any consensus of Muslims, so to count their office as a caliphate is to give up the letter's own condition.",
  groups=[
   (HOLDS, "A reported consensus on the duty, with al-Aṣamm dissenting, and the abolition of 1924.", [('The duty and the date', T(OBL, 0))]),
   ('What does not follow', "The duty does not carry the condition the letter attaches to it.", [
     ('Not consensus', T(OBL, 1)), ('What the date concedes', T(OBL, 2))]),
  ]),
'no-caliph-for-a-century': dict(
  short="Cemaleddin Kaplan's group in Cologne declared a caliphate in 1994, with him as caliph. The claim was marginal and held no territory. The Arabic says only that no one had claimed to be 'the State of Islam'.",
  groups=[
   ('Two later claimants', "One in 1994, one in the days after the abolition of 1924.", [('Kaplan and Sharīf Ḥusayn', T(CEN, 0))]),
   (HOLDS, "Kaplan held no territory, and the Arabic claims less.", [('The best defence', T(CEN, 1))]),
  ]),

'loyalty-to-nation': dict(
  short="Natural love of one's birthplace is allowed, and Mohammed voiced it of Mecca. The letter goes further. It calls such love part of faith and 'a Sunna', echoing a saying with no source, and it sets no limit where a non-Muslim homeland is at war with Muslims. Classical jurists set one.",
  groups=[
   ("'Loving one's country stems from faith'", "The words echo a saying for which the hadith specialists found no source.", [
     ('al-Sakhāwī', T(WAT, 1)), ('Harsher verdicts', T(WAT, 2)), ("al-Qārī's readings", T(WAT, 3)),
     ('al-Albānī', T(WRE, 1), T(E23, 1, a='Al-Albānī, who grades', b='(4/18).'))]),
   ("The letter's proofs", "Q 4:66 speaks of people who would not leave home, al-Rāzī praises those who did, and Ibn Ḥajar's homeland is Medina, the city of emigration.", [
     ('Q 4:66', T(HYP, 0), T(HYP, 1), T(HYP, 2, drop=[('His first reading takes the country out', 'p. 182.')])),
     ('How al-Ṭabarī and al-Albānī read it', T(E23, 2, a='Q 4:66 speaks of hypocrites', b='reads it of the Jews)', post='.'), T(HYP, 3)),
     ("The step to 'a Sunna'", T(HYP, 4)),
     ('al-Rāzī', T(RAZ, 0), T(RAZ, 1), T(RAZ, 2)),
     ("Ibn Ḥajar's 'homeland' is Medina", T(MED, 0), T(MED, 1), T(MED, 2))]),
   (RECORD, "Split. He loved Mecca, and he set religion above birthplace.", [
     ('Mecca, the emigrants and the expulsions', T(E23, 3, a='For the letter')), ('The sister report', T(MEC, 2))]),
   ('War on Muslims for a non-Muslim homeland', "The limit the letter leaves out.", [
     ('In outline', T(CIT, 0)), ('Fighting beside non-Muslims', T(CIT, 2), T(HYP, 8, a='al-Shāfiʿī reports that al-Zubayr', b='al-Awsaṭ 6/416', pre='On the other side, ', post='.'), T(HYP, 8, a='So a Muslim in a non-Muslim country', b='defend his own life.')),
     ('Service in the army', T(HYP, 8, a='فإن كان', b='12/126', pre='Ibn Ḥazm, of one who lives in the land of unbelief: ', post='.'), T(CIT, 3, a='Al-Munajjid tells', drop=[('and calls helping them', "outside Islam'),")])),
     ('The outward act is what counts', T(HYP, 8, a='Unbelief is judged by the outward act', b='whatever the heart holds', post='. Al-Qāḍī ʿIyāḍ and Ibn Nujaym are quoted on this under ' + link('takfir-open-declaration', 'open declaration') + '.'))]),
   ('Citizenship of a non-Muslim state', "Modern opinions. By Yusrī's count most contemporary jurists forbid it. Others allow it, some only in need.", [
     ('The Saudi Permanent Committee and al-Dajawī', T(CIT, 1)), ('How many forbid it', T(CIT, 4)),
     ('Ibn Bāz, and the other side', T(HYP, 10, a='Ibn Bāz claims consensus')), ('Two more texts', T(HYP, 10, a='fatwa 12087', b='18/448', pre='The Permanent Committee on taking an unbelieving nationality, ', post='.'), T(HYP, 10, a='Al-Munajjid', b='1/1099', post='.')),
     ('On nationalism', T(WRE, 2))]),
   ('Modern jihadi-Salafi authors', "Quoted for what they hold. Al-Fahd denies any covenant with America and says a visa must be honoured, but not an American one. Al-ʿUyayrī voids treaties that let bases be used against Muslims.", [
     ('As quoted by al-Ẓawāhirī', T(HYP, 11, a='Modern jihadi-Salafi authors')), ('The case of Kaʿb ibn al-Ashraf', T(HYP, 6, a='The killing of Kaʿb', drop=[('with «', "His messenger')")], post=' The words are quoted under ' + link('envoys-journalists', 'envoys and journalists') + '.', sub=[('for  ,', 'for,'), ("al-Fahd's exception in list F", "al-Fahd's exception")])), ('The result', T(HYP, 12, sub=[(", and the jihadi-Salafi authors deny that today's treaties bind Muslims at all.", '. Of the jihadi-Salafi authors, al-Fahd recognises no covenant with America, and al-ʿUyayrī calls void the treaties that let bases be used to strike Muslims. Al-Fahd holds that a visa must be honoured even in a country at war with Muslims, but not in America, whose people he likens to Kaʿb ibn al-Ashraf.')]))]),
   (VERSIONS, "The Arabic speaks of belonging, the English of loyalty.", [
     ('intimāʾ', T(E23, 0, a='«الانتماء» is belonging')), ('A saying, or a comment', T(WAT, 0)), ('waṭan', T(WAT, 4))]),
   (HOLDS, "The report is sound, and attachment to home is natural.", [("Mohammed's words to Mecca", T(MEC, 0)), ('The attachment is natural', T(RAZ, 3))]),
  ]),
'no-emigration': dict(
  short="The Mālikī, Shāfiʿī and Ḥanbalī views quoted keep a duty to emigrate, the last two for a Muslim who cannot practise his religion. The Ḥanafīs hold that the duty ended with the conquest of Mecca, though one of their works keeps it for a convert in the land of war. The English says that no one is required to emigrate anywhere. The Arabic says 'not necessarily', which can be squared with the schools.",
  groups=[
   (SCHOOLS, "Most read the hadith as speaking of Mecca, or of any land once conquered. The Ḥanafīs read it as ending the duty, with one work excepting the convert.", [
     ('Ḥanbalī', T(F3, 0), T(F3, 1)),
     ('Mālikī, and Ibn Ḥajar', T(F3, 2, drop=[('He also quotes the Mālikī', "('for whoever fears for himself').")]), T(OHI, 4)),
     ('Shāfiʿī', T(RHI, 3, b='Day of Resurrection")', post='.'), T(OHI, 0, a='The Shāfiʿīs and Ḥanbalīs go further', b='42/183–184.')),
     ('Ḥanafī', T(OHI, 0, a='That the duty of emigration ended', b='for some cases.'), T(OHI, 2, b='from al-Baḥr al-rāʾiq 1/368', post='.'), T(F3, 3)), ('al-Khaṭṭābī: recommended, not required', T(OHI, 3)),
     ('Ibn Ḥazm', T(F3, 4)), ('The term', T(OHI, 5))]),
   (RECORD, "Split in the texts.", [('The hadiths on each side', T(E24, 3, a='For the letter')), ('ʿĀʾisha, and how Ibn Ḥajar reads her', T(OHI, 1))]),
   (MODERN, "For the Permanent Committee the duty lasts until the Hour, for one who is able and cannot practise his religion. Ibn Bāz adds that otherwise staying is better.", [
     ('The Saudi Permanent Committee', T(RHI, 1)), ('Ibn Bāz', T(RHI, 2))]),
   (VERSIONS, "A hedged Arabic sentence becomes an absolute.", [
     ("'Not necessarily'", T(S24, 0), T(S24, 1)), ("'After the death of the Prophet'", T(E24, 2, b='when summoned.')), ("'Do not join them'", T(ALI, 0))]),
   (HOLDS, "One Ḥanafī dictionary goes as far as the English, and the two references here are right.", [
     ('al-Kafawī', T(F3, 5)), ("The letter's references", T(P22, 0), T(P22, 1))]),
  ]),
}
