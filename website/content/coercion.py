"""Forced conversion, women and children: merged entries."""
from merge import T
from content.shared import *

E13, SCO, DAT, ORG, RDT = 'es-13-compulsion', 'aud-f7-scope-apostasy', 'aud-f7-dating', 'late-origin-2-256', 'rec-onrecord-2-256'
A88, A18, A10, HIS, PRV, JAB = 'asb-88-109-abrogated', 'asb-18-29-cut', 'asb-10-99', 'aud-f8-hisba', 'cmp-s13-private', 'cmp-s13-jabr'
E14, RIB, FOR, KNO, REA, E15, BUL = 'es-14-women', 'rd-women-rib', 'rd-forced-marriage', 'rd-knowledge-grading', 'rd-first-word-read', 'es-15-children', 'ft-s15-bulugh'

M = {
'forced-conversion': dict(
  short="True for non-Muslims who live under a covenant and pay jizya. The Ḥanbalī manual al-Mughnī permits compelling the enemy at war and the apostate, and al-Ṭabarī limits 'no compulsion' to those from whom jizya may be taken. The section never mentions the ruling on apostasy.",
  groups=[
   (MANUALS, "The rule covers the dhimmī. Ibn Qudāma permits telling the enemy at war and the apostate: convert or we kill you.", [
     ('Who may be compelled', T(E13, 1, b="convert or we kill you').")), ('A dhimmī who was forced', T(E13, 2))]),
   ('The ruling on apostasy', "The letter quotes 'whoever will, let him disbelieve' and stays silent on this hadith.", [("'Whoever changes his religion, kill him'", T(SCO, 2))]),
   (QURAN, "'No compulsion' (2:256) is limited to particular people in the readings al-Ṭabarī prefers.", [
     ('al-Ṭabarī', T(SCO, 0), T(SCO, 1)), ('Qatāda and Ibn Kathīr', T(SCO, 3)), ('al-Khaṭṭābī', T(E13, 4))]),
   (RECORD, "Against the letter for polytheists and apostates, for it on those who paid jizya.", [('The reports', T(E13, 3, a='أُمِرْتُ', pre='Mohammed is reported to have said: '))]),
  ]),
'no-compulsion-date': dict(
  short="The best attested occasion is the expulsion of Banū al-Naḍīr, years before the Conquest. The late dating rests on weak chains, and Ibn ʿĀshūr made it explicit in the twentieth century as his own inference. Al-Ṭabarī does hold that the verse was not abrogated, because he limits it to jizya-payers. Named authorities held it abrogated.",
  groups=[
   ('The occasion', "The sound report is early. The late ones have weak chains.", [
     ('Early: the sons of the Anṣār', T(DAT, 3)), ('Late: two weak chains', T(ORG, 1), T(DAT, 5)), ('What the late reports say', T(ORG, 2))]),
   ('Was it abrogated?', "Both views are recorded by name, so 'no one can claim' is false.", [
     ('al-Ṭabarī says no', T(DAT, 1, a='Al-Ṭabarī records the abrogation view', b="lawful to accept jizya')", post='.'), T(DAT, 2)),
     ('Those who say yes', T(DAT, 4)), ("The letter's logic", T(DAT, 6))]),
   ("Where 'after the Conquest' comes from", "Ibn ʿĀshūr offered it as what appeared to him. The letter turned it into what 'is known'.", [
     ('In outline', T(ORG, 0)), ("Ibn ʿĀshūr's argument", T(ORG, 3)), ('His supports', T(ORG, 4), T(ORG, 5), T(ORG, 6), T(ORG, 7)),
     ('Riḍā dates it early', T(ORG, 8)), ('What the letter drops', T(ORG, 9)), ("Ibn ʿĀshūr's standing", T(ORG, 10))]),
   (MODERN, "Ibn Bāz lists abrogation first of two views, and elsewhere prefers the other: that the verse covers only jizya-payers.", [
     ('In outline', T(RDT, 0)), ('Ibn Bāz', T(RDT, 1)), ('Ibn ʿUthaymīn', T(RDT, 2))]),
  ]),
'other-verses-coercion': dict(
  short="The commentaries record 88:22 and 109:6 as abrogated by the sword verse, though some deny it. 18:29 is quoted without the threat of fire that follows. On 10:99 the letter is right that the verse stands.",
  groups=[
   ('88:22 and 109:6', "Meccan verses. The letter does not mention that both are recorded as abrogated.", [
     ('In outline', T(A88, 0)), ('88:22', T(A88, 1)), ('109:6', T(A88, 2))]),
   ('18:29', "The next words speak of a fire prepared for the wrongdoers. The commentators read the whole as a threat.", [
     ('What was cut', T(A18, 0)), ('In fairness', T(A18, 1))]),
   ('10:99', "Ibn al-Jawzī upholds the verse, on the ground that belief cannot be forced.", [('In force', T(A10, 0)), ('What it covers', T(A10, 1))]),
  ]),
'no-religious-policing': dict(
  short="One report, graded good by the modern al-Albānī, describes a woman of Mohammed's time disciplining people with a whip. It is weak evidence against the letter, because it shows one person and no patrol. The Arabic claims less: it says no such case is known.",
  groups=[
   ('The one report', "Samrāʾ bint Nahīk, with a whip in her hand.", [
     ('The report', T(HIS, 0)), ('Its grading', T(HIS, 1)), ('How little it proves', T(HIS, 2))]),
   ('The office of the muḥtasib', "The manuals know an appointed inspector. That does not help ISIS.", [('Appointee and volunteer', T(HIS, 3))]),
   (VERSIONS, "The English widens the objection and blurs 'compel' into 'oblige'.", [('Private devotion', T(PRV, 0)), ("'Obliged'", T(JAB, 0))]),
  ]),

'rights-of-women': dict(
  short="No school lets a fighter force a woman to marry him. The letter leaves out that three schools let a father marry off his adult virgin daughter without her consent, that a Ḥanbalī manual lets a husband keep his wife at home, and that its hadith on treating women well gives their crookedness as the reason.",
  groups=[
   ('Marriage without consent', "Mālikī, Shāfiʿī and Ḥanbalī manuals allow it to the father. The Ḥanafīs require her consent.", [
     ('The three schools', T(FOR, 0), T(E14, 1, a='Rawḍa 7/53-54', b='7/53-54', pre='Al-Nawawī gives the Shāfiʿī rule again in ', post='.')), ('Against them', T(FOR, 1)), ("The guardian's power is not the fighter's", T(FOR, 4))]),
   ('Leaving the house', "The Ḥanbalī manual al-Mughnī lets a husband forbid it, with limits on mosques and parents. It gives that power to him, not to an armed group.", [
     ("The husband's right", T(FOR, 2)), ("What this does to the letter's objection", T(FOR, 3))]),
   ("'Treat women well'", "The hadith goes on: they were created from a rib, and trying to straighten it breaks it.", [
     ('What was cut', T(RIB, 0)), ("Muslim's versions", T(RIB, 1)), ('How it is read', T(RIB, 2), T(RIB, 3))]),
   (RECORD, "He allowed beating, 'not severely', and captive women were declared lawful. He also said that men whose wives complained of them were not the best.", [('Beating, and the captives of Awṭās', T(E14, 3, a='In his farewell sermon'))]),
   (VERSIONS, "The summary never says which rights it means.", [('Which rights?', T(E14, 2))]),
  ]),
'duty-to-learn': dict(
  short="That 'Read' came first is the standard view, with a minority report in al-Bukhārī left out. The knowledge hadith is defensible, but the Arabic footnote gives one favourable grading and leaves out the critics.",
  groups=[
   ("'Seeking knowledge is obligatory'", "Critics are divided. The letter reports one side.", [
     ('The weakness left out', T(KNO, 0)), ('The favourable gradings', T(KNO, 1)), ("The critics in the letter's own source", T(KNO, 2)), ('A double standard', T(KNO, 3))]),
   ("'Read' as the first word", "The commentators reconcile the minority report with it.", [('Jābir\'s report', T(REA, 0)), ('How it is reconciled', T(REA, 1))]),
  ]),
'rights-of-children': dict(
  short="The charges about arming and executing young children are largely in line with the schools. The letter never says where childhood ends, which the fatwa views of three schools put at fifteen lunar years at the latest, and it leaves out that a father may marry off a minor girl and that captured children become slaves.",
  groups=[
   ('Where childhood ends', "At puberty, or at fifteen or eighteen without a sign, depending on the school.", [
     ('The term', T(BUL, 0)), ('The signs and the ages', T(BUL, 1)), ('War and execution', T(BUL, 2))]),
   ('What is left out', "Marriage of a minor girl, and the enslavement of captured children.", [
     ('Child marriage', T(E15, 1)), ('Captured children', T(E15, 2, b="become slaves')", post=', Rawḍa 10/250.'))]),
   (RECORD, "Split. He sent a boy of fourteen back from battle. The captive boys of Qurayẓa were sorted by pubic hair, and those who had it were killed.", [
     ('Uḥud and Qurayẓa', T(E15, 3, a='Ibn ʿUmar says Mohammed'))]),
   (VERSIONS, "Equal in force, but the English turns a legal status into a moral one and makes age the test.", [("'Not morally accountable'", T(E15, 2, a='The Arabic «غير مكلفين»', b='match in force.'))]),
  ]),
}
