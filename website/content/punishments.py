"""Punishments, blaming God, graves, and the letter's ending: merged entries."""
from merge import T
from content.shared import *

E16, FAM, SHU, FRU, QAS = 'es-16-hudud', 'aud-p17-umar-famine', 'rd-hudud-doubts', 'rd-fruit-theft', 'cmp-s16-qaswa'
E17, KNI, E18, MUT, HEA, HUJ = 'es-17-torture', 'cmp-s17-knives', 'es-18-mutilation', 'ef-f-muthla', 'rd-heads-displayed', 'cmp-s18-hujja'
E19, Q72, HOL = 'es-19-evil-acts', 'rd-q7-28', 'rec-holds-evil'
E20, KAH, BUR, EXE, STA, MOT, RGR, DIA = 'es-20-graves', 'aud-f11-kahf-mosque', 'aud-f11-burial', 'rd-graves-exemption', 'rd-q2-125-station', 'rd-muslim-976-mother', 'rec-onrecord-graves', 'aud-f11-dispute-accurate'
BAN, DAW, NUA, CON, SHM = 'aud-f13c-black-banners', 'rd-dawla-state', 'rd-ali-nuaym-accurate', 'cmp-concl-11-119', 'rd-conclusion-mercy-accurate'

M = {
'hudud-procedure': dict(
  short="The four Sunni schools do avert a penalty where the case is ambiguous. The Ẓāhirīs do not. 'Justice and mercy' hides what the penalties are: stoning, amputation, crucifixion and death for the apostate. 'Any doubt whatsoever' overstates a defined legal term.",
  groups=[
   ('What the penalties are', "The letter names none of them.", [('In the manuals', T(E16, 1))]),
   ("'Any doubt whatsoever'", "The four schools accept the maxim and the Ẓāhirīs reject it. Al-Bukhārī calls Ibn Masʿūd's version the soundest, and 'doubt' in it is a technical term.", [
     ('The maxim and its gradings', T(SHU, 0)), ('The same weak narrator', T(SHU, 1)),
     ('What counts as a doubt', T(E16, 2, b='called the legal shubha\').'), T(SHU, 2))]),
   ("ʿUmar's famine year", "The report concerns amputation for theft, not all the ḥudūd.", [('The report', T(FAM, 0)), ('Its limits', T(FAM, 1))]),
   ('Stealing fruit', "Fruit still on the tree is exempt. Once it is in safe keeping, Mālik and al-Shāfiʿī amputate and Abū Ḥanīfa does not.", [('The schools', T(FRU, 0)), ('The hadith in full', T(FRU, 1)), ('The best defence', T(FRU, 2))]),
   (RECORD, "Split. He questioned Māʿiz and gave him ways out. He also ordered al-Ghāmidiyya stoned once her child was weaned.", [
     ('Māʿiz, al-Ghāmidiyya and the Jewish couple', T(E16, 3, a='Māʿiz was sent away'))]),
   (VERSIONS, "A rule about when the penalties apply becomes one about how.", [("'In a cruel manner'", T(QAS, 0))]),
  ]),
'torture': dict(
  short="Mohammed is reported to have had a captive tortured until hidden treasure was found, and to have had raiders maimed, blinded and refused water until they died. A Mālikī text allows beating a man accused of usurpation if he is known for it. Mohammed's words, 'God will torment those who torment people', support the letter, which does not cite them.",
  groups=[
   (RECORD, "The acts run against the letter.", [
     ('The treasure of Khaybar', T(E17, 2, a='in Ibn Ḥibbān no. 5199', sub=[('. See also the note on §17', '')]), T(E17, 0, a="Ibn al-Qayyim counts al-Zubayr's torture")),
     ('The raiders of ʿUkl and ʿUrayna, and the boy at Badr', T(E17, 3, a='Of the raiders', b='Neither reading denies it.'))]),
   (SCHOOLS, "A Mālikī text allows beating a known offender. Mālik, al-Shāfiʿī and one report from Aḥmad allow killing a killer in the way he killed. Abū Ḥanīfa allows only the sword.", [
     ("ʿAlī's burning, also left out", T(E17, 2, a="leaves out ʿAlī's burning", b='3017)', pre='The letter ', post='.')),
     ('Beating a suspect', T(E17, 1, b="was by a permitted means').")),
     ('Execution and retaliation in kind', T(KNI, 1)), ('Fire as retaliation', T(E17, 2, a='The Shāfiʿī manual names fire', b='not against beheading.'))]),
   (HOLDS, "The best texts for the letter are ones it leaves out. By the schools the charge holds against killing with knives, not against beheading.", [
     ("'God will torment those who torment'", T(E17, 3, a='إن الله', pre='Mohammed is reported to have said: ')),
     ('Two more it could have used', T(E17, 2, a='The letter cites none of the texts', b="'kill well')", post='.'))]),
   (VERSIONS, "Both versions condemn the knife, not the beheading.", [('Knives', T(KNI, 0))]),
  ]),
'mutilation': dict(
  short="The hadith the letter cites does say 'do not mutilate', and the Ḥanafī manual forbids it. The letter leaves out that Mohammed had living raiders mutilated, which the same manual counts as abrogated, that Mālik, al-Shāfiʿī and one Ḥanbalī report allow retaliation in kind, and that Companions carried heads as well as refused them.",
  groups=[
   (SCHOOLS, "The prohibition is real. Some read it as mere dislike.", [
     ('al-Nawawī and al-Qāḍī ʿIyāḍ', T(E18, 1)), ('The Ḥanafī manual', T(MUT, 0), T(MUT, 1)), ('The word', T(MUT, 2)),
     ('How narrow the restraint is', T(MUT, 3)), ('Retaliation in kind', T(E18, 2, b='(al-Mughnī 8/304).'))]),
   (RECORD, "His standing order forbids mutilation. The ʿUranī case stands against it. In a report with gaps in its chain he vowed to mutilate after Uḥud, then gave it up and forbade it.", [
     ('The order, the raiders and the vow', T(E18, 3, a='His standing order')),
     ("The schools' answer", T(MUT, 4, b='abrogation, not denial.', post=' The other answer, retaliation, is quoted under ' + link('torture', 'torture') + '.'))]),
   ('Carrying heads', "Reports on both sides, sorted by kind, with a grade where one was found.", [
     ('In outline', T(HEA, 0)), ('Mohammed', T(HEA, 1)), ('Companions who carried or received heads', T(HEA, 2)), ('Companion reports against', T(HEA, 3)),
     ('Rulers after the Companions', T(HEA, 4)), ('The Qurʾān', T(HEA, 5)), ('Opinions', T(HEA, 6)), ('The balance', T(HEA, 7, sub=[(' (B4, F1)', '')]))]),
   (VERSIONS, "The Arabic says ISIS gave the world 'the conclusive proof' against Islam. The English says 'a stick'.", [
     ("'Disfigure the dead'", T(E18, 2, a='The Arabic «المثلة»', b="the body's gloss.")), ("'A stick with which to beat Islam'", T(HUJ, 0))]),
  ]),

'evil-acts-to-god': dict(
  short="7:28 is about people who claimed that God commanded an indecency. ISIS claimed that God gave it a victory. Sunni creed holds that God creates every act, good and evil, so the charge stands only if the killing was a crime, which is the point in dispute.",
  groups=[
   (QURAN, "7:28 speaks of command. 8:17 ascribes a killing to God outright.", [
     ('The occasion of 7:28', T(Q72, 0)), ('8:17, on Badr', T(Q72, 1)), ('What is left of the charge', T(Q72, 2))]),
   ('What Sunni creed says', "God creates good and evil, and the servant does the act. Courtesy avoids naming him as the author of evil.", [
     ('Not the charge the letter makes', T(HOL, 0)), ('The doctrine', T(HOL, 1)), ('The rule of courtesy', T(HOL, 2, b='God gave a victory.'))]),
   (RECORD, "He told Saʿd that the sentence on Banū Qurayẓa was God's own judgement.", [("'You have judged by God's judgement'", T(E19, 3, a='When Saʿd ibn Muʿādh ruled'))]),
   (VERSIONS, "The English summary says 'evil acts'. The Arabic says 'forbidden and indecent acts', with the word of 7:28.", [("'Evil acts'", T(E19, 2, a='The English summary says'))]),
  ]),
'graves-and-shrines': dict(
  short="On digging up the dead the letter is right for Muslim graves. On buildings it is not: the hadiths order raised graves levelled and exempt no one, and the Shāfiʿī manual has buildings in public cemeteries demolished. The letter's body admits that scholars disagree, and its summary does not.",
  groups=[
   ('The hadiths', "Level every raised grave, and build nothing on it. No exception is made for prophets or Companions.", [
     ("ʿAlī's order, and the ban on building", T(E20, 3, a='ʿAlī sent Abū l-Hayyāj')),
     ('No exemption', T(EXE, 0), T(EXE, 1))]),
   (SCHOOLS, "Building on a grave is disliked, and the Shāfiʿīs demolish it in public cemeteries. A reported Ḥanafī view exempts shaykhs, scholars and sayyids outside them.", [
     ('Shāfiʿī and Ḥanbalī', T(E20, 1), T(KAH, 2)), ('Ḥanafī', T(EXE, 2))]),
   ("The letter's proofs", "Two verses and two reports. In each the letter leaves out context that weakens its use.", [
     ("18:21, 'a place of worship'", T(KAH, 0, drop=[("The report continues with ʿĀʾisha's comment:", 'same page.')]), T(KAH, 1)),
     ("Mohammed's burial in a room", T(BUR, 0), T(BUR, 1)),
     ("2:125, Abraham's station", T(STA, 0, b='is not a grave', post='.'), T(STA, 1)),
     ("His mother's grave", T(MOT, 0), T(MOT, 1), T(MOT, 2))]),
   ('Graves and shrines of non-Muslims', "Mohammed had graves dug up and shrines destroyed. The schools make the sanctity of a grave a Muslim privilege.", [
     (RECORD, T(KAH, 3, a='For the graves and shrines of others', drop=[('His order through ʿAlī', 'Muslim no. 969.')])), ('The schools', T(KAH, 4)), ('Churches', T(KAH, 5))]),
   (MODERN, "Saudi rulings call even the dome over Mohammed's grave a sin.", [
     ('In outline', T(RGR, 0)), ('The Saudi Permanent Committee', T(RGR, 1)), ('Ibn Bāz', T(RGR, 2)), ('al-Fawzān', T(RGR, 3)), ('An older voice: Ibn Ḥajar al-Haytamī', T(RGR, 4))]),
   (HOLDS, "The dispute is real, and disinterment is a separate question.", [
     ('The letter concedes the dispute', T(DIA, 0)), ("al-Shāfiʿī on a dead man's bones", T(DIA, 1, sub=[(' (see the notes beside them)', '')])),
     ('Levelling is not blowing up', T(EXE, 3)), ('The limit of the modern rulings', T(RGR, 5))]),
  ]),

'black-banners': dict(
  short="The saying is quoted word for word. Its chain is weak, al-Dhahabī says that no one may use its compiler as proof (Ibn Ḥajar is milder: truthful, with many mistakes), and the compiler himself files it under the rise of the ʿAbbāsids. The letter applies it line by line to ISIS.",
  groups=[
   ('The report', "A saying of ʿAlī, not of Mohammed, through the weak Ibn Lahīʿa, with the weak Rishdīn beside al-Walīd.", [
     ('The chain and the chapter', T(BAN, 0)), ("'Al-Bukhārī's teacher'", T(BAN, 1)), ('Its own rule, broken', T(BAN, 2))]),
   (VERSIONS, "'They will have the state' reads a modern word back into the report.", [('dawla', T(DAW, 0), T(DAW, 1))]),
   (HOLDS, "The text and the count of years are right.", [('The quotation', T(NUA, 0))]),
  ]),
'created-for-mercy': dict(
  short="An early report from Ibn ʿAbbās, and one from Mujāhid, support the letter. Al-Ṭabarī weighs the first against another and rules the other way, and al-Rāzī, on the page the letter cites, prefers a third reading. The letter presents its reading as plain grammar.",
  groups=[
   (QURAN, "Three readings, and the letter gives one.", [
     ('al-Ṭabarī', T(CON, 0), T(CON, 1)), ('al-Rāzī, on the page cited', T(CON, 2)), ('How old the mercy reading is', T(CON, 3))]),
   (HOLDS, "The closing hadith is cited correctly.", [("'He who shows no mercy'", T(SHM, 0))]),
  ]),
}
