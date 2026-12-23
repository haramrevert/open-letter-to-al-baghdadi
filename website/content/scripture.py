"""Christians and Yazidis: merged entries."""
from merge import T
from content.shared import *

E10, PAC, TAG, OLD, BYZ, A60 = 'es-10-christians', 'sira-pact-of-umar', 'sira-taghlib-sadaqa', 'sira-umar-old-dhimmi', 'sira-christians-byzantines', 'asb-60-8'
PRE, TWO, TBR, SPL, SAG = 'sira-coercion-pressure', 'ef-origin-two-jizyas', 'aud-f9a-tabari-relocated', 'late-origin-9-13', 'cmp-s10-saghirun'
E11, MAG, YAZ, Q22, MAL, HIN, MUK = 'es-11-yazidis', 'aud-f9b-magians', 'ef-origin-yazidi', 'rd-q22-17-magians', 'aud-f9c-maliki-only', 'late-origin-hindus', 'cmp-s11-mukadhdhib'

M = {
'harming-christians': dict(
  short="A Christian who keeps a covenant may not be attacked or forced out of his religion. 'In any way' is false: the same manuals impose jizya, distinctive dress and a ban on new churches, and the agreement jurists ascribe to ʿUmar holds terms the letter never mentions.",
  groups=[
   (MANUALS, "The covenant protects. The Ḥanafī Hidāya says that its dress rule is there to humiliate.", [
     ('What is right, and the terms that come with it', T(E10, 1)),
     ('The body against the summary', T(E10, 2))]),
   ("ʿUmar's agreements", "The letter appeals to them without giving their terms.", [
     ('The Pact of ʿUmar', T(PAC, 0)),
     ('Its chain and its standing', T(PAC, 1, b='2/272.', sub=[('Standing: the', 'The')]), T(PRE, 1, a='Ismāʿīl b. ʿAyyāsh from unnamed', b='2/272 note 1)', pre='The unnamed informants stand behind ', post='.'), T(PRE, 1, a='Ibn al-Qayyim:'), T(PRE, 1, a='Aḥkām ahl al-dhimma 2/272–274', b='2/272–274', pre='The text runs over ', post='.'), T(PAC, 1, a='If the "agreements')),
     ('Banū Taghlib: double the rate, and no baptism', T(TAG, 0), T(PRE, 2, a='as reported by Dāwūd b. Kurdūs', pre='The settlement, ')),
     ("'It is jizya; call it what you like'", T(TAG, 1)),
     ("ʿUmar's charity to Christians", T(OLD, 0), T(OLD, 1, drop=[('Ibn al-Qayyim:', "2/277).")]))]),
   (RECORD, "Split. The Najrān treaty, on a chain of disputed grade, protects churches and priests. Muslim reports the order to drive Jews and Christians out of Arabia.", [
     ('Najrān, Dūma and the expulsion', T(E10, 3, a='the Najrān treaty guarantees')),
     ('How far the expulsion order reaches', T(BYZ, 2, a='The letter quotes the parallel about idolaters'))]),
   ("Christians 'alongside the Prophet's army'", "No source is given, and the sīra shows a Christian king of that frontier captured and made to pay jizya. The modern ʿAbduh names Christian Arabs there as Byzantium's allies.", [
     ('The claim and its modern terms', T(BYZ, 0, sub=[(' (see that note)', '')])), ('Ukaydir of Dūma', T(BYZ, 1)), ('The best defence', T(BYZ, 3))]),
   (QURAN, "The letter's use of 60:8 matches al-Ṭabarī and most exegetes. An old abrogation view is left out.", [
     ('The leading reading', T(A60, 0)), ('What is left out', T(A60, 1))]),
  ]),

'two-kinds-of-jizya': dict(
  short="No definition read divides jizya by who attacked first. The letter quotes al-Ṭabarī's words on 5:13 as if he were explaining 9:29, limits 9:29 by a verse about Quraysh, and softens 'humiliated' to 'readily being subdued' in English.",
  groups=[
   ('The two kinds', "The Ḥanafīs and Mālikīs define jizya by treaty and jizya after conquest as one levy, and none calls it a substitute for zakat.", [
     ('In outline', T(TWO, 0)), ('What is real', T(TWO, 1)), ('What is not', T(TWO, 2, sub=[('was moved from 5:13 (see the note on fn. 41)', 'was moved from 5:13')]))]),
   ("al-Ṭabarī's comment, moved from 5:13", "The words are al-Ṭabarī's comment on 5:13, where he says that Jews who pay jizya after fighting may still be pardoned.", [
     ('What the footnote quotes', T(TBR, 0)), ('al-Ṭabarī on 9:29 itself', T(TBR, 1)), ('The words the ellipsis drops', T(TBR, 3)), ('Whose idea was it?', T(TBR, 4))]),
   ('9:29 limited by 9:13', "9:13 speaks of Quraysh. Applying it to the People of the Book was not found before the letter.", [
     ('A different enemy', T(TBR, 2)), ('From al-Manār', T(SPL, 0), T(SPL, 1)), ('The admission the letter drops', T(SPL, 2, b='the plain sense of the sūra.'))]),
   ("'While humiliated'", "The lexicons and al-Ṭabarī give abasement. Al-Shāfiʿī reads it as subjection to Islamic rule, which does not support 'readily' either. The English keeps the submission and drops the humiliation.", [
     ('The word', T(SAG, 0)), ("'Readily'", T(SAG, 1)), ('The evidence, sorted', T(SAG, 2)), ("Riḍā's soft reading", T(SAG, 3)), ("The best defence: al-Shāfiʿī", T(SAG, 4))]),
  ]),

'yazidis': dict(
  short="The letter's proof is 'treat them as the People of the Book are treated', said of the Magians, and most jurists read it as proof that the Magians are not People of the Book. No classical source was found that counts Yazidis as Magians. What the letter could defend is narrower: two schools would take jizya from them.",
  groups=[
   ("'Treat them as you treat the People of the Book'", "An order to treat one group like another implies that they are not the same, and most jurists read it so. A report from ʿAlī that they once had a book is accepted by Ibn Ḥajar and rejected by Aḥmad.", [
     ('The inference', T(MAG, 0)), ('Ibn Qudāma', T(E11, 1), T(MAG, 1)),
     ('Ibn ʿAbd al-Barr and Ibn al-Qayyim', T(MAG, 4)),
     ("The broken chain, and ʿAlī's report that they had a book", T(MAG, 3)),
     ('The minority', T(E11, 2, a='Abū Thawr allowed their women and meat', b='minority view an obligation.'), T(E11, 2, a='كانوا أهل', b="and altered it')", pre='The view reported from al-Shāfiʿī is ', post='.'), T(E11, 3, a='ʿAlī, by a chain he grades ḥasan', b='lifted from them', pre='In Ibn Ḥajar the fuller wording is from ', post='.'))]),
   ('Yazidis as Magians', "The one classical author found on their forebears treats them as Muslims with innovations.", [
     ('No source', T(YAZ, 0)), ('Ibn Taymiyya', T(YAZ, 1), T(YAZ, 3)), ('A group with a similar name', T(YAZ, 2)), ('Where the gap lies', T(MAG, 2))]),
   (QURAN, "22:17 lists the Magians apart from Jews and Christians.", [
     ('al-Ṭabarī on 22:17', T(Q22, 0), T(Q22, 2)), ('Riḍā argues the opposite', T(Q22, 1)), ('The best defence', T(Q22, 3))]),
   (RECORD, "He took jizya from the Magians of Hajar.", [('Hajar', T(E11, 3, a='ʿUmar took no jizya from the Magians', b='That is jizya, not a book.'))]),
   ("The fallback: jizya from any unbeliever", "Two schools accept it and two refuse. The letter names one of them and presents the rule as settled.", [
     ('The schools that refuse', T(MAL, 0)), ('The schools that accept', T(MAL, 1)), ('Where the quotation stops', T(MAL, 2)),
     ('What it decides', T(E11, 3, a='So the classification decides the outcome'))]),
   ("'The Umayyads considered Hindus dhimmis'", "A commander's treaties in Sind, on the same pages as his mass killings.", [
     ('The source', T(HIN, 0)), ('al-Rūr', T(HIN, 1)), ('Brahmanābād and Multān', T(HIN, 2)), ('What it proves', T(HIN, 3))]),
   (MODERN, "Two widely used fatwa services deny the label.", [('IslamQA', T(MAG, 5)), ('Islamweb', T(MAG, 6))]),
   (VERSIONS, "One word is modernised in the quotation from al-Awzāʿī.", [("'Agnostics'", T(MUK, 0))]),
  ]),
}
