"""The letter's own claims, how to reach a ruling, and envoys: merged entries."""
from merge import T
from content.shared import *

MAJ, OPI, SWG, SWE, FN3, MED = 'aud-majority-claim', 'aud-opinion-or-rulings', 'aud-f13a-sword-grading', 'rd-sword-expired', 'rd-fn3-tenses', 'mp-intro-other-media'
E1, SUM, JUW, MUS, CON, ITQ, IDN = 'es-01-fatwa-conditions', 'cmp-sum1-ijtihad', 'NEW-juwayni-mukhtar', 'rd-mustasfa', 'rd-usul-consensus', 'cq-A4-suyuti-itqan', 'cmp-s1-idin'
E2, TAR, LEX, A55, R14, HAK = 'es-02-arabic-mastery', 'cmp-s2-taraduf', 'cmp-s2-istikhlaf-lexicon', 'asb-24-55-later', 'aud-f13c-1400-rule', 'cmp-s2-hakimiyya'
E3, ALB, E4, MER, AFW, PRE, WEA, RIS = 'es-03-oversimplify', 'cmp-s3-albab', 'es-04-difference', 'aud-method-merciful', 'cmp-s4-afw', 'sira-coercion-pressure', 'NEW-unflagged-weak-reports', 'rd-risala-praiseworthy'
E5, WAQ, CUT, CHG = 'es-05-reality', 'cmp-s5-ghazali-waqi', 'cmp-s5-ghazali-cut', 'rd-ibn-qayyim-change'

M = {
'majority-of-scholars': dict(
  short="On killing prisoners and on jihad the manuals of all four schools say the opposite, and on other central rulings leading manuals do. The Arabic claims only 'most' scholars, and for its key rulings the letter leans on modern authorities.",
  groups=[
   ('The rulings against the claim', "On prisoners, jihad, slavery, the caliphate and, in the English, emigration, relied-upon manuals contradict the letter.", [
     ('In outline', T(MAJ, 0)), ('Five rulings', T(MAJ, 1)), ('The pattern', T(MAJ, 2))]),
   ('An opinion, or 24 rulings', "It calls itself a scholarly opinion and reads as a list of rulings.", [
     ('Its form', T(OPI, 0)), ('Its modern authorities', T(OPI, 1)), ('What a fatwa can bind', T(OPI, 2))]),
   (VERSIONS, "'Most' in Arabic becomes 'the overwhelming majority' in English.", [('The wording', T(MAJ, 3))]),
  ]),
'sent-with-the-sword': dict(
  short="Ibn Taymiyya graded the report's chain good, and a modern compiler quotes al-Dhahabī and al-ʿIrāqī as accepting it. The letter gives only the weak grading. No source is given for calling it expired; Ibn Ḥajar's commentary reads it as lasting to the end of time.",
  groups=[
   ("'Expired'", "Ibn Ḥajar reads the report as permanent, and Ibn Taymiyya never limits it in time.", [
     ('Ibn Ḥajar', T(SWE, 0, drop=[('Its second point, in footnote 3', 'See the note on footnote 3.')])),
     ('Ibn Taymiyya', T(SWE, 1)),
     ('A sound text for the same point', T(SWE, 2)),
     ('The best defence', T(SWE, 3))]),
   ('The grading', "Disputed, not settled. The letter reports one side.", [
     ('What the letter leaves out', T(SWG, 0)),
     ('al-Dhahabī', T(SWG, 1)), ('Ibn Taymiyya', T(SWG, 2), T(SWG, 7)), ('al-ʿIrāqī', T(SWG, 3)),
     ('Ibn Ḥajar', T(SWE, 0, a='on the same page Ibn Ḥajar notes only', b='Fatḥ al-bārī 6/98)', post='.', sub=[('on the same page ', '')]),
        T(SWG, 4, a='as al-Baṣṣāra quotes him', pre='Elsewhere, ', sub=[(', calls Abū', ', he calls Abū')]), T(SWG, 6)),
     ('A double standard', T(SWG, 5, b='The letter states only the weak side, while it relies on weaker reports elsewhere', post=': <a href="#pardon-and-amnesty">\'Go, for you are free\'</a> and <a href="#black-banners">the black banners</a>.'))]),
   (VERSIONS, "The English loosens the report's wording and turns a past tense into a future.", [
     ('Two shifts', T(FN3, 0)), ('The Arabic footnote', T(FN3, 1, b='وإسناده ضعيف.'))]),
  ]),
'no-other-media': dict(
  short="Two footnotes cite the BBC, and the letter's heaviest casualty figures cite nothing.",
  groups=[('The two footnotes and the figures', "By its own rule the two BBC citations should not be there, though it treats both as al-Baghdadi's own words. For the casualty figures the reader cannot tell.", [('Where it departs from its rule', T(MED, 0), T(MED, 1))])]),

'fatwa-conditions': dict(
  short="The rule itself is real: in legal theory the mufti is a mujtahid. The Arabic says so, and the English hides it behind 'learning requirements'. The letter then breaks its own rule against partial quotation, because al-Juwaynī and al-Ghazālī go on to lower the bar somewhat and it does not say so.",
  groups=[
   (VERSIONS, "The Arabic demands a full mujtahid. The English speaks of 'learning requirements'.", [('The bar in each version', T(SUM, 0))]),
   (SCHOOLS, "The strict definition is the books' own. In practice every school lets a trained follower pass on its rulings.", [
     ('The strict form', T(SUM, 1, b='al-Mawsūʿa al-fiqhiyya 32/28.')),
     ('The lighter grade in al-Nawawī', T(E1, 1, a='Al-Nawawī, al-Majmūʿ 1/44'))]),
   ('Its own authorities, cut short', "Al-Juwaynī and al-Ghazālī both lighten the demand, and al-Suyūṭī's list answers another question.", [
     ("al-Juwaynī's chosen view", T(JUW, 0)), ('Words dropped inside the ellipsis', T(JUW, 1)), ('How much it changes', T(JUW, 2)),
     ('al-Ghazālī', T(MUS, 0), T(MUS, 1), T(MUS, 2), T(MUS, 3)),
     ('al-Suyūṭī', T(ITQ, 0), T(ITQ, 1))]),
   ("'Universal consensus among all usul scholars'", "The method is defensible. The consensus has no source, and the order of its steps is disputed.", [
     ('The method and the formula', T(CON, 0)), ('The order of the steps', T(CON, 1)), ('Who reports the consensus?', T(CON, 2))]),
   ('15:91 as a rule of method', "The verse speaks of people who rejected the Qurʾān. The letter extends it to jurists.", [
     ('What the word means', T(IDN, 0)), ('Who the verse is about', T(IDN, 1))]),
   (RECORD, "Here it supports the letter.", [('The man with the head wound', T(E1, 4, a='A man with a head wound'))]),
  ]),
'arabic-mastery': dict(
  short="The requirement is sound for a mujtahid, but the authorities the letter quotes ask for less than 'mastery'. Its own language arguments fall short of the standard it sets.",
  groups=[
   ('How much Arabic is required', "Al-Shāṭibī sets the strict bar. Al-Juwaynī and al-Ghazālī set a lower one.", [
     ('The strict form, and the lighter one', T(E2, 1, drop=[('Al-Juwaynī:', '¶1484).')], post=' For al-Juwaynī see ' + link('fatwa-conditions', 'the conditions for a fatwa') + '.'))]),
   ("The letter's own Arabic", "The English mistranslates a technical term, and both versions turn 'rare or non-existent' into 'none'.", [
     ('Synonymy, not tautology', T(TAR, 0)), ('A hedge made absolute', T(TAR, 1)),
     ('Two more slips', T(E2, 2, a='It reads 24:55 through 7:129'))]),
  ]),
'istikhlaf': dict(
  short="The lexicon treats khilāfa and istikhlāf as one notion, and al-Ṭabarī and Ibn Kathīr read the word in 24:55 as rule. The commentators also carried the promise forward to later ages. The letter's narrower point, that no group may name itself the fulfilment, holds.",
  groups=[
   ('The word', "In the lexicon and in the jurists' usage istikhlāf includes appointing a ruler.", [
     ('In the lexicon', T(LEX, 0)), ("In the jurists' usage", T(LEX, 1))]),
   ('24:55 in the commentaries', "The letter argues from the gloss on 7:129 and leaves out the gloss on the verse in dispute.", [
     ('al-Ṭabarī and Ibn Kathīr', T(LEX, 2)),
     ("A proof-text for Abū Bakr's caliphate", T(LEX, 4, a='On 24:55, al-Suyūṭī')),
     ('Ibn Taymiyya', T(TAR, 2, b='(35/49).'))]),
   ("'Not to an event 1400 years later'", "No earlier source for this rule was found. The commentators and Ibn Taymiyya apply the promise to later generations.", [
     ('What is right in it', T(A55, 0)), ('The commentators on later ages', T(A55, 1)), ('What none of them does', T(A55, 2)),
     ('Ibn Taymiyya', T(R14, 2)),
     ('The letter breaks the rule itself', T(R14, 0), T(R14, 1))]),
   (REPLY, "Istikhlāf does not always mean a caliphate. That is less than the letter claims.", [('The best defence', T(LEX, 3))]),
   ("The letter's references", "Accurate as quoted.", [('Ibn Taymiyya and al-Ṭabarī', T(LEX, 4, b='not verified).'))]),
   (VERSIONS, "The Arabic word for 'rulership' also names a modern Islamist slogan.", [('al-ḥākimiyya', T(HAK, 0))]),
  ]),
'no-oversimplifying': dict(
  short="No school lets the layman ignore the learned. The letter's own rule in section 4, take the milder opinion, is itself disputed, and al-Shāṭibī argues against it.",
  groups=[
   (HOLDS, "Asking the learned is the position of the four schools.", [('The layman and the scholar', T(E3, 1))]),
   ('What is left out', "The letter's own method takes the lighter of two views.", [
     ('Section 4 against section 3', T(E3, 2, b='is taking the lighter of two views.', post=' Al-Shāṭibī answers that rule: see ' + link('merciful-opinion', 'the more merciful opinion') + '.'))]),
   (VERSIONS, "The two versions match. One literal rendering suggests that the English was translated from the Arabic.", [
     ("'Oversimplify'", T(E3, 2, a='The Arabic الاستسهال', b='match.')), ("'People of cores'", T(ALB, 0)), ('Its register', T(ALB, 1))]),
  ]),
'difference-allowed': dict(
  short="The schools allow less disagreement than 'any matter, except the fundamentals'. The same summary then forbids, as 'Islam', views that their manuals hold, in points 8, 11 and 12.",
  groups=[
   (SCHOOLS, "Only the branches open to ijtihād are open to lawful disagreement, and any consensus closes a question.", [
     ("The letter's rule", T(E4, 0, a='The schools tolerate less')), ('Four kinds of disputed matter', T(E4, 1)), ('What closes a question', T(E4, 2, sub=[('the notes on §12 show the manuals against it', link('slavery-abolished', 'the manuals are against it'))]))]),
   ('The summary against itself', "By point 4 defensive jihad, the Yazidis and slavery are open questions.", [('Points 8, 11 and 12', T(E4, 3))]),
   (RECORD, "Here it supports the letter.", [('The prayer at Banū Qurayẓa', T(E4, 4, a='Told not to pray'))]),
  ]),
'merciful-opinion': dict(
  short="Taking the lighter of two views is a real position in legal theory with a serious advocate, Ibn al-Humām. It is also disputed: al-Shāṭibī argues against it, and by the Kuwaiti encyclopedia's report three schools tell their muftis to follow whichever view is closer to the proofs or to the school's rules. The letter presents it as the settled method.",
  groups=[
   ('A disputed method', "Al-Rāzī records it from 'some' and does not reject it. Al-Shāṭibī says it would dissolve every obligation.", [
     ('The view and its record', T(MER, 0)),
     ('al-Shāṭibī against it', T(MER, 1), T(E3, 2, a='The Mālikī al-Shāṭibī calls that following desire', b='as its editor cites it)', post=' (<a class="bk" href="https://shamela.ws/book/11435/2395" target="_blank" rel="noopener"><i>al-Muwāfaqāt</i> 5/104</a>).')),
     ('The rule for muftis', T(MER, 2)), ('Hunting for concessions', T(MER, 3))]),
   (REPLY, "Ibn al-Humām allows it, on one condition. His is a dissent, not the schools' method.", [
     ('Ibn al-Humām', T(MER, 4), T(SUM, 1, a='the Ḥanafī Ibn al-Humām, «وأنا لا', b='Fatḥ al-qadīr 7/258', pre='In another work he says it again: ', post='.')),
     ('Severity is no measure of piety', T(MER, 5))]),
   ('Its proof-texts', "The verse on 'afw is about treating people, and al-Shāfiʿī settles disputes by proof.", [
     ("7:199, 'afw", T(AFW, 0)),
     ('al-Shāfiʿī in al-Risāla', T(RIS, 0), T(RIS, 1), T(RIS, 2)),
     ('Weak reports cited without comment', T(WEA, 0), T(WEA, 1), T(WEA, 2))]),
   ("'Not through severity and coercion'", "Terms ʿUmar approved or set, in the letter's own sources, put legal pressure on Christians to convert, though not force.", [
     ('In outline', T(PRE, 0)), ('What this shows', T(PRE, 3, post=' Both sets of terms are quoted under ' + link('harming-christians', 'harming Christians') + '.'))]),
  ]),
'reality-of-the-times': dict(
  short="That a mufti must understand the case before him is classical. The proof offered is not: al-Ghazālī's sentence is about interests 'falling within' necessity, and it is cut before his own example, shooting through Muslim captives used as a shield. Ibn al-Qayyim keeps the fixed rulings out of change, which the letter does not say.",
  groups=[
   ("al-Ghazālī's sentence", "A misread word, a dropped word and an example left out.", [
     ('The word al-wāqiʿ', T(WAQ, 0)),
     ('The example that was cut', T(CUT, 0)), ("Against the letter's own section 6", T(CUT, 1)),
     ("In the letter's favour", T(CUT, 2)), ("Ibn Taymiyya's version", T(CUT, 3))]),
   ('Ibn al-Qayyim on change', "Only rulings that depend on the public interest change. Duties, prohibitions and ḥudūd do not.", [
     ('Two kinds of ruling', T(CHG, 0)), ('His two cases on ḥudūd', T(CHG, 1)), ('What the letter builds on it', T(CHG, 2)),
     ('Understanding the case', T(E5, 1))]),
   (RECORD, "Mostly for the letter.", [('The Kaʿba, and the idol of Thaqīf', T(E5, 3, a='To ʿĀʾisha he said'))]),
   (VERSIONS, "The English adds a word.", [('One added word', T(E5, 2, a="The English adds 'contemporary'", b="'contemporary'", post=' to the reality a ruling must follow.'))]),
  ]),
}
