"""Slavery: merged entries."""
from merge import T
from content.shared import *

E12, NOS, CNS, OSL, RSL, MOD = 'es-12-slavery', 'aud-f10-no-scholar', 'aud-f10-consensus', 'ef-origin-slavery', 'rec-onrecord-slavery', 'aud-modern-authorities'
FRE, FRA, SAB = 'sira-freed-all-slaves', 'cmp-s12-freed-all', 'cmp-s12-sabaya'

MALIKI = ' Mālikī, Khalīl, in the school\'s standard manual, lists among the ruler\'s five choices for captives <span lang=ar dir=rtl>أو جزية أو استرقاق</span> (\'or jizya or enslavement\'; the others are under <a href="#prisoners-forbidden">killing prisoners</a>), <a class="bk" href="https://shamela.ws/book/11355/121" target="_blank" rel="noopener"><i>al-Mukhtaṣar</i> p. 89</a>. Al-Dardīr\'s commentary applies the five choices to fighting men and adds: <span lang=ar dir=rtl>وَأَمَّا النِّسَاءُ وَالذَّرَارِيُّ فَلَيْسَ فِيهِمْ إلَّا الِاسْتِرْقَاقُ أَوْ الْفِدَاءُ</span> (\'as for the women and children, there is nothing for them but enslavement or ransom\'), <a class="bk" href="https://shamela.ws/book/21604/734" target="_blank" rel="noopener"><i>al-Sharḥ al-kabīr</i> 2/184</a>. Ibn Rushd the elder reports the five choices, enslavement included, from <span lang=ar dir=rtl>مالك وجمهور أهل العلم</span> (\'Mālik and the majority of scholars\'), <a class="bk" href="https://shamela.ws/book/21735/355" target="_blank" rel="noopener"><i>al-Muqaddimāt</i> 1/366</a>.'
M = {
'slavery-abolished': dict(
  short="The manuals of every school regulate enslavement as law. Treaties between modern states are not ijmāʿ, and senior scholars ruled the other way in print inside the letter's 'century of consensus'. The treaties can support a narrower claim, made by Taqi Usmani and the Kuwaiti encyclopedia (both modern): no enslavement while the treaties stand.",
  groups=[
   (SCHOOLS, "Captives may be enslaved in the manuals of all four schools, and no classical text read describes the rule as temporary.", [
     ('In the manuals', T(NOS, 0, post=MALIKI)), ('Captive women', T(NOS, 1)), ('Never abrogated, in Ibn al-Qayyim', T(OSL, 4))]),
   ("'By universal consensus'", "Ijmāʿ is the agreement of qualified jurists, and by the majority view it cannot cancel a text.", [
     ('Whose agreement counts', T(CNS, 0)), ('Consensus does not abrogate', T(CNS, 1)), ('The Kuwaiti encyclopedia', T(CNS, 3))]),
   ("'Islam aims to abolish slavery'", "The slogan is modern. It appears in Aḥmad Shafīq in 1891 and in a statement of ʿAbduh's printed in 1906.", [
     ('Where it first appears', T(OSL, 0), T(OSL, 1)), ('Riḍā and Ibn ʿĀshūr', T(OSL, 3)), ('al-Zuḥaylī', T(OSL, 2)),
     ("The maxim 'the Law looks toward freedom'", T(NOS, 2)), ("The letter's two proof-texts", T(NOS, 3)),
     ("'No scholar disputes': one did within a month", T(NOS, 4))]),
   (RECORD, "Slaves were kept and captives used. His marriage to Juwayriya led to the freeing of a hundred households, and he left no slave at his death.", [
     ('Sound reports on both sides', T(E12, 3, a='Sound reports show slaves kept')), ('The man who freed his six slaves', T(E12, 4))]),
   (MODERN, "The Saudi fatwa committee allows the enslavement of captives 'in any era'.", [
     ('In outline', T(RSL, 0)), ('The Saudi Permanent Committee', T(RSL, 1)), ('Ibn Bāz', T(RSL, 2)), ('al-Shinqīṭī', T(RSL, 3)), ('Ibn ʿUthaymīn', T(RSL, 4)),
     ('Taqi Usmani', T(RSL, 5)), ('What this does to the consensus', T(RSL, 6, b='this rank exists.'))]),
   (REPLY, "Treaties bind Muslims. That can bar enslavement today without making it forbidden 'in Islam'.", [
     ('The treaty argument', T(MOD, 0)), ('What it does not show', T(MOD, 1, b='"abolished by universal consensus"', post='.')),
     ('Who accepts it', T(MOD, 3)), ('A modern authority quoted for less than he says', T(MOD, 2))]),
   (VERSIONS, "The Arabic says slavery is not permitted 'after its ending', which admits that it was once lawful.", [
     ('What the Arabic concedes', T(CNS, 2)), ('What the English adds', T(E12, 2, a='The summary drops the date'))]),
  ]),
'freed-all-slaves': dict(
  short="Ibn Kathīr, the letter's source, guesses that he freed 'some' of his slaves. Shīrīn was given away, Māriya was kept as a concubine, and captives of Qurayẓa were sold for horses and weapons. That he left no slave at his death is true, and is a different claim.",
  groups=[
   (RECORD, "Some slaves and captives were given away, exchanged or sold. Reports differ on whether he freed Rayḥāna.", [
     ('Māriya and Shīrīn', T(FRE, 0)), ('The captives of Qurayẓa', T(FRE, 1)), ('Others he gave away or kept', T(FRE, 2)),
     ('Two slaves for one', T(FRA, 2, a='Muslim no. 1602')), ('Rayḥāna', T(FRA, 4))]),
   ("The letter's footnote", "Its own quotation says 'some'. The body says 'every'.", [
     ("'Some' became 'every'", T(FRA, 0)), ('A guess in the source', T(FRA, 3)), ('What the footnote does support', T(FRA, 1), T(E12, 3, a='adds that nothing of it', b='(Dār Hajar', pre='Ibn Kathīr ', post=').'))]),
   (REPLY, "No slave was left to be inherited. That supports less than the letter says.", [('The best defence', T(FRE, 3))]),
  ]),
'sabaya-concubines': dict(
  short="The Arabic says sabāyā, women taken captive in war. 'Concubines' names a later status and hides the legal route, which the classical law permitted. The hadith of Awṭās sets one condition, a waiting period. The four schools add conversion for a captive without scripture, which Ibn al-Qayyim rejects. The letter mentions none of this.",
  groups=[
   (VERSIONS, "The English names a domestic status where the Arabic names capture.", [('The two words', T(SAB, 0)), ('What the reader is not told', T(SAB, 1))]),
   ('Captives who had no scripture', "The schools require conversion first. The hadith does not say so, and Ibn al-Qayyim takes it at its word.", [
     ("The schools' rule, and how the hadith was made to fit", T(SAB, 2)), ('Ibn al-Qayyim and Ibn Taymiyya', T(SAB, 3)),
     ('Among the Successors, and Ibn Ḥazm', T(SAB, 4)), ('The other side', T(SAB, 5))]),
  ]),
}
