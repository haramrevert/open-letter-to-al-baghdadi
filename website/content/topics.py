"""Topics and claims. Every baseline note belongs to exactly one claim (build_site.py stops if one is missing or used twice).
E(id, title, verdict, points of the executive summary, notes, one-line answer). The merged text comes from jihad.py and,
through merged.py, from the other content modules; the short answer given there replaces the one here."""

GAP = {'no-oversimplifying', 'rights-of-women', 'rights-of-children', 'hudud-procedure', 'mutilation', 'duty-to-learn', 'hypocrites-spared'}     # accurate but incomplete
from content.merged import M
def E(id, title, verdict, points, notes, short):
    return {**dict(gap=id in GAP, id=id, title=title, verdict=verdict, points=points, notes=notes.split(), short=short), **M.get(id, {})}

TOPICS = [
('self-claims', "The letter's own claims", "Whom it speaks for, and how it says it works", 'intro', [
  E('majority-of-scholars', "It speaks for the overwhelming majority of Sunni scholars", 'false', [], 'aud-majority-claim aud-opinion-or-rulings',
    "On the central rulings the manuals of the four schools say the opposite. The Arabic claims only 'most' scholars."),
  E('sent-with-the-sword', "'I was sent with the sword' is weak and belongs to the past", 'disputed', [], 'aud-f13a-sword-grading rd-sword-expired rd-fn3-tenses',
    "Three critics graded the report's chain acceptable, good or sound, and the commentary reads it as permanent. The letter gives only the weak grading."),
  E('no-other-media', "It judges ISIS only by its own words", 'misleading', [], 'mp-intro-other-media',
    "Two footnotes cite the BBC, and the casualty figures cite nothing."),
]),
('method', 'How to reach a ruling', 'Points 1 to 5: who may give a fatwa, and by what method', 's1', [
  E('fatwa-conditions', "No fatwa without the full learning, and no cherry-picking", 'misleading', [1], 'es-01-fatwa-conditions cmp-sum1-ijtihad NEW-juwayni-mukhtar rd-mustasfa rd-usul-consensus cq-A4-suyuti-itqan cmp-s1-idin',
    "The rule is real, and the letter breaks it: it cuts its own authorities short, and the English hides that the Arabic demands a full mujtahid."),
  E('arabic-mastery', 'No legal rulings without mastery of Arabic', 'misleading', [2], 'es-02-arabic-mastery cmp-s2-taraduf',
    "The authorities the letter quotes ask for less than mastery, and its own language arguments fall short of the standard it sets."),
  E('istikhlaf', "'Succession' in 24:55 has nothing to do with a caliphate", 'false', [], 'cmp-s2-istikhlaf-lexicon asb-24-55-later aud-f13c-1400-rule cmp-s2-hakimiyya',
    "The commentators read the word in 24:55 as rule, and carried the promise forward to later ages."),
  E('no-oversimplifying', 'Sharia matters may not be oversimplified', 'accurate', [3], 'es-03-oversimplify cmp-s3-albab',
    "The letter's own method in section 4 is the shortcut it condemns here."),
  E('difference-allowed', 'Scholars may differ on anything but the fundamentals', 'misleading', [4], 'es-04-difference',
    "The same summary goes on to forbid views the schools hold, in points 8, 11 and 12."),
  E('merciful-opinion', 'Where scholars differ, the more merciful opinion is chosen', 'disputed', [], 'aud-method-merciful cmp-s4-afw sira-coercion-pressure NEW-unflagged-weak-reports rd-risala-praiseworthy',
    "A minority view in legal theory, presented as the settled method."),
  E('reality-of-the-times', "Rulings must follow the reality of the times", 'misleading', [5], 'es-05-reality cmp-s5-ghazali-waqi cmp-s5-ghazali-cut rd-ibn-qayyim-change',
    "The idea is classical. The proof offered is a sentence of al-Ghazālī cut before his own example: shooting through Muslim captives used as a shield."),
]),
('jihad', 'Jihad and war', 'Points 6 and 8: why, whom and how Muslims may fight', 's8', None),
('envoys', 'Envoys and journalists', 'Point 7', 's7', [
  E('envoys-journalists', 'Envoys may not be killed, so journalists and aid workers may not', 'misleading', [7], 'es-07-envoys-journalists rd-envoy-sequel cmp-s7-ittifaq cmp-ali-envoys ref-ahmad-6-306-emissaries',
    "Envoys are protected. Extending that to journalists is the authors' own analogy, and no classical text was found for it."),
]),
('takfir', 'Declaring Muslims unbelievers', 'Point 9: takfīr', 's9', [
  E('takfir-open-declaration', 'No one is an unbeliever unless they openly declare it', 'false', [9], 'es-09-takfir aud-f4-intention ef-origin-intention rec-onrecord-takfir aud-f4-slips-accurate',
    "The manuals of all four schools make takfīr by deliberate words and acts, jokes included, with no proof of inner belief."),
  E('takfir-of-groups', 'Whole groups may not be declared unbelievers', 'false', [], 'aud-f4-group-takfir aud-f4-non-takfir cq-C1-ibn-taymiyya-distinction',
    "Ibn Taymiyya condemned whole groups, and al-Qāḍī ʿIyāḍ makes refusing some takfīr an act of unbelief itself."),
  E('people-of-the-qibla', "Saying the shahāda protects a person", 'misleading', [], 'aud-p18-qiblah mp-s9-zakat-war cmp-s9a-tabayyanu cmp-s9a-asl cmp-s9b-salam',
    "The letter drops the words 'for a sin' from its quotation, and leaves out that Abū Bakr fought people who said the shahāda and refused zakat."),
  E('interpreting-deeds', "Only the doer may interpret his deeds", 'misleading', [], 'late-origin-interpret-deeds cmp-s9c-deeds cmp-s9c-doubt mp-s22-99-percent',
    "A rule about doctrine moved to deeds, with no source given. The English also widens the Arabic, which speaks of disputed deeds."),
  E('shirk-is-moot', "Idolatry among the Arabs is no longer possible", 'disputed', [], 'rd-shirk-moot',
    "The hadith speaks of Satan's despair. It is not a guarantee."),
  E('hypocrites-spared', "Mohammed did not kill the hypocrites", 'accurate', [], 'late-hypocrites-accurate',
    "The report is quoted accurately, with ʿUmar's request to kill one left out."),
  E('takfir-quotations', "Al-Dhahabī and the other quotations on takfīr", 'accurate', [], 'aud-p20-dhahabi cmp-accurate-renderings',
    "Quoted correctly, and most of the renderings hold."),
]),
('scripture', 'Christians and Yazidis', 'Points 10 and 11: the People of the Book, jizya and the Magians', 's10', [
  E('harming-christians', "Christians may not be harmed in any way", 'false', [10], 'es-10-christians sira-pact-of-umar sira-taghlib-sadaqa sira-umar-old-dhimmi sira-christians-byzantines asb-60-8',
    "Those under a covenant may not be attacked. 'In any way' is false against every manual read."),
  E('two-kinds-of-jizya', "There are two kinds of jizya", 'false', [], 'aud-f9a-tabari-relocated ef-origin-two-jizyas late-origin-9-13 cmp-s10-saghirun',
    "No definition makes that split. The letter quotes al-Ṭabarī on 5:13 as if he were explaining 9:29, and the English softens 'humiliated'."),
  E('yazidis', "Yazidis must be treated as People of the Scripture", 'false', [11], 'es-11-yazidis aud-f9b-magians ef-origin-yazidi rd-q22-17-magians aud-f9c-maliki-only late-origin-hindus cmp-s11-mukadhdhib',
    "The schools read the hadith the letter cites as proof that the Magians have no scripture, and no classical source was found that counts Yazidis as Magians."),
]),
('slavery', 'Slavery', 'Point 12', 's12', [
  E('slavery-abolished', "Slavery was abolished by universal consensus", 'false', [12], 'es-12-slavery aud-f10-no-scholar aud-f10-consensus ef-origin-slavery rec-onrecord-slavery aud-modern-authorities',
    "The manuals of every school regulate enslavement. Treaties between states are not ijmāʿ, and senior scholars rejected the claim in print before 2014."),
  E('freed-all-slaves', "Mohammed freed all his slaves", 'false', [], 'sira-freed-all-slaves cmp-s12-freed-all',
    "Ibn Kathīr says 'some'. Shīrīn was given away, Māriya was kept as a concubine and captives of Qurayẓa were sold."),
  E('sabaya-concubines', "The women ISIS took were 'concubines'", 'misleading', [], 'cmp-s12-sabaya',
    "The Arabic says sabāyā, war captives. The English hides the legal category."),
]),
('coercion', 'Forced conversion', 'Point 13', 's13', [
  E('forced-conversion', "It is forbidden to force people to convert", 'misleading', [13], 'es-13-compulsion aud-f7-scope-apostasy',
    "True for protected non-Muslims. The same manuals compel the enemy at war and the apostate, and the letter never mentions apostasy."),
  E('no-compulsion-date', "'No compulsion' (2:256) came after the Conquest and was never abrogated", 'disputed', [], 'aud-f7-dating late-origin-2-256 rec-onrecord-2-256',
    "The dating is weak and disputed, and first made explicit by Ibn ʿĀshūr in the twentieth century. Named authorities held the verse abrogated."),
  E('other-verses-coercion', "The other verses against coercion", 'misleading', [], 'asb-88-109-abrogated asb-18-29-cut asb-10-99',
    "Four of the five are Meccan, 88:22 and 109:6 are recorded as abrogated, and 18:29 is quoted without its threat of fire."),
  E('no-religious-policing', "No Companion ever policed private devotion", 'misleading', [], 'aud-f8-hisba cmp-s13-private cmp-s13-jabr',
    "One report graded good says otherwise. The Arabic is narrower: it says none is known."),
]),
('women-children', 'Women and children', 'Points 14 and 15', 's14', [
  E('rights-of-women', "Women may not be denied their rights", 'accurate', [14], 'es-14-women rd-women-rib rd-forced-marriage',
    "Three schools let a father marry off his adult virgin daughter without her consent."),
  E('duty-to-learn', "Seeking knowledge is a duty, and 'Read' came first", 'accurate', [], 'rd-knowledge-grading rd-first-word-read',
    "The standard view on 'Read', with a minority report left out. The Arabic gives the knowledge hadith only its kindest grading."),
  E('rights-of-children', "Children may not be denied their rights", 'accurate', [15], 'es-15-children ft-s15-bulugh',
    "The letter never says where childhood ends, and the schools let a father marry off a minor girl."),
]),
('punishments', 'Punishment, torture and the dead', 'Points 16 to 18', 's16', [
  E('hudud-procedure', "Ḥudūd need procedures that ensure justice and mercy", 'accurate', [16], 'es-16-hudud aud-p17-umar-famine rd-hudud-doubts rd-fruit-theft cmp-s16-qaswa',
    "The strict proof is real, and the phrase hides what the fixed penalties are."),
  E('torture', "Torture is forbidden", 'misleading', [17], 'es-17-torture cmp-s17-knives',
    "Mohammed had a captive tortured to reveal treasure, and Mālikī texts allow beating a suspect known for such crimes."),
  E('mutilation', "Disfiguring the dead is forbidden", 'accurate', [18], 'es-18-mutilation ef-f-muthla rd-heads-displayed cmp-s18-hujja',
    "The hadith says 'do not mutilate', and the ʿUranī case and retaliation in kind are left out."),
]),
('god-graves', 'Blaming God, and destroying graves', 'Points 19 and 20', 's19', [
  E('evil-acts-to-god', "Evil acts may not be attributed to God", 'misleading', [19], 'es-19-evil-acts rd-q7-28 rec-holds-evil',
    "The verse it uses is about claiming that God commands indecency. ISIS claimed that God gave it victory, which is a different thing."),
  E('graves-and-shrines', "Graves and shrines may not be destroyed", 'misleading', [20], 'es-20-graves aud-f11-kahf-mosque aud-f11-burial rd-graves-exemption rd-q2-125-station rd-muslim-976-mother rec-onrecord-graves aud-f11-dispute-accurate',
    "The letter's body admits that scholars disagree, and the summary removes the dispute. The hadiths on levelling graves exempt no one."),
]),
('rule', 'Rebellion and the caliphate', 'Points 21 and 22', 's21', [
  E('armed-rebellion', "Armed revolt is forbidden except against open unbelief", 'disputed', [21], 'es-21-rebellion aud-f5-quietism-accurate rec-onrecord-rebellion rd-s21-refs-accurate',
    "The later majority view, stated as 'Islam'. The schools recorded a dispute, and the English turns 'as long as he prays' into 'not allowing people to pray'."),
  E('kufr-bawah', "Open unbelief needs the ruler's admission and everyone's consensus", 'false', [], 'aud-f5-kufr-bawah cmp-s21-bawah aud-f5-national-security',
    "The hadith sets neither condition, and no source read asks for the ruler's own admission."),
  E('levels-of-unbelief', "Ibn ʿAbbās on 5:44: a lesser unbelief, so no revolt", 'false', [], 'rd-ibn-abbas-levels mp-s21-takfir-rule',
    "'A lesser unbelief' is his. The three levels and the clause on rebellion are the letter's own."),
  E('caliphate-consensus', "A caliphate needs the consensus of all Muslims", 'false', [22], 'es-22-caliphate aud-f6-consensus ef-origin-consensus rec-onrecord-caliphate cmp-s22-ijma-triple rec-holds-caliphate mp-s22-dilemma',
    "No Sunni school sets that condition. The Shāfiʿī and Ḥanbalī texts accept even a caliph who took power by force."),
  E('umar-on-consultation', "ʿUmar: no pledge without consultation", 'misleading', [], 'aud-f6-umar-sermon cmp-s22-umar-taghirra',
    "The rule is real. In the same sermon ʿUmar calls Abū Bakr's own pledge a sudden affair whose evil God averted."),
  E('caliphate-obligatory', "A caliphate is an agreed duty, lost in 1924", 'accurate', [], 'rd-caliphate-obligatory',
    "Both parts check out."),
  E('no-caliph-for-a-century', "No one has claimed a caliphate for almost a century", 'false', [], 'rd-century-claim',
    "Kaplan did. The Arabic makes a narrower claim."),
]),
('homeland', 'Homeland and emigration', 'Points 23 and 24', 's23', [
  E('loyalty-to-nation', "Loyalty to one's nation is permitted", 'misleading', [23], 'es-23-homeland corr-s23-citizenship rec-onrecord-watan cmp-s23-watan rd-razi-homeland rd-q4-66-hypocrites rd-medina-emigrants rd-s23-mecca-accurate',
    "The rule has no limit where a non-Muslim homeland meets war on Muslims, and the proofs it offers praise emigrants or were used against love of the homeland."),
  E('no-emigration', "Islam no longer requires anyone to emigrate", 'false', [24], 'es-24-emigration cmp-sum24-hijra ef-origin-hijra rec-onrecord-hijra aud-f3-emigration aud-p22-refs cmp-ali-hijra',
    "Every school read keeps some duty to emigrate, the Ḥanafīs included. The Arabic hedges: 'not necessarily'."),
]),
('closing', "The letter's ending", "ʿAlī's saying on the black banners, and the conclusion", 'ali', [
  E('black-banners', "ʿAlī's saying on the black banners fits ISIS", 'misleading', [], 'aud-f13c-black-banners rd-dawla-state rd-ali-nuaym-accurate',
    "Quoted word for word from a weak chain, in a book whose author al-Dhahabī says no one may use as proof, and filed there under the ʿAbbāsids."),
  E('created-for-mercy', "Mankind was created for mercy (11:119)", 'disputed', [], 'cmp-concl-11-119 rd-conclusion-mercy-accurate',
    "One report from Ibn ʿAbbās says so. Al-Ṭabarī weighs both and prefers 'created for difference'."),
]),
]

# Small matters: translation shifts and wrong references that carry no argument
SMALL = [
 ('Wrong or missing references', 'ref-anbiya-22-107 ref-an-am-6-12-dropped ref-nahl-16-43-dropped ref-bukhari-4369-usama ref-fn57-bukhari-replaced ref-ahmad-2-160-mercy cq-D5b-kashf-page'.split()),
 ('Arabic and English say different things', 'cmp-cover-date cmp-summary-placement cmp-intro-fabrication cmp-intro-quoting cmp-intro-nasiha cmp-s9b-daesh cmp-s9c-ibnabdalwahhab cmp-s22-size cmp-s22-mosul-imams cmp-ali-numbers'.split()),
]
APPENDIX_NOTES = ['sig-baghdadi-doctorate']     # shown with the appendix on al-Baghdadi
