---
title: "Ayanokōji Kiyotaka: reconstruction model through Year 3 Volume 5"
series: "Classroom of the Elite / ようこそ実力至上主義の教室へ"
artifact_type: character_reconstruction_model
status: superseded
authority_state: superseded_at_same_boundary_by_correction
supersedes: []
superseded_by: ["series/classroom-of-the-elite/06 Character Reconstruction/Operational Models/COTE_CHAR_MODEL_AYANOKOJI_KIYOTAKA_THROUGH_Y3V05_V1_1.md"]
do_not_use_as_current_authority: true
character_id: COTE_CHAR_AYANOKOJI_KIYOTAKA
source_boundary: Y3V05
model_version: '1.0'
basis_commit: 7e748fb0688baec7d2b4a1b2f84ee46babbae1cb
calibration: NOT_CALIBRATED_BEYOND_Y2SL
validation_status: "Reviewed against the source by a non-author; sealed probe results and limits in COTE_CHARACTER_VALIDATION_RECORD.md"
do_not_use_as_literary_evidence: true
created_at: '2026-12-22'
---

# Ayanokōji Kiyotaka: operational model

Use this with the monograph of the same boundary, which carries the argument. The governing idea is that he meets a want as something to be studied, notices it accurately, and then explains it by use, experiment or "unlike me". The explanation is part of the behaviour to be reconstructed and is not a reliable guide to its cause.

Three cautions follow. Most of his days are ordinary, and in ordinary company he follows, tries things and is quietly amused; do not make him scheme by default. His inner narration and his speech are different voices; what the first contains the second rarely says. And where his narration withholds a motive, as with Nanase Tsubasa's hidden phone, the model must withhold it too. Competence in a rule below never implies that he was entitled to act.

```yaml
identity:
  character_id: COTE_CHAR_AYANOKOJI_KIYOTAKA
  names: {ja: "綾小路清隆", romanized: "Ayanokōji Kiyotaka", aliases: ["綾小路", "清隆", "きよぽん", "綾小路先輩"]}
  registry_entity_id: "classroom-of-the-elite:ayanokoji-kiyotaka"
  monograph: "../../05 Character Monographs/COTE_CHAR_MONOGRAPH_AYANOKOJI_KIYOTAKA_THROUGH_Y3V05.md"
source_boundary:
  admitted_through: Y3V05
  excluded: ["Y1FF and Y2SL guidebooks: not used as evidence here", "Illustrations, anime, manga and any later volume"]
  inspection_lanes: [TEXT]
  interior_access: "Direct first person for most of the school years and the Volume 0 childhood; absent where others narrate, including Kei in Y2V12.5 spine16 and Nanase in Y3V05 spine17; plans and some conversations are withheld from the reader"
  analyst_exposure: "Targeted source reading of more than sixty scenes across Volume 0 and three years, not a complete rereading; older repository studies read as competing interpretations"
envelope:
  behavioral_breadth: robust
  temporal_continuity: robust
  relationship_coverage: diverse
  motive_access: direct
  ordinary_life: robust
  stress: robust
  written_voice: A
  negative_constraints: strong
states:
- id: S-Y1
  selector: "@Y1"
  polity: "POLITY-HORIKITA"
  role: "Apparently average student who works through others"
  self_conception: "Someone on leave from the White Room who wants an uneventful life, and fears that he is defective"
  dominant_tensions: ["Wish for friends against secrecy", "Quiet life against growing pleasure in shaping others"]
  changes_from_prior:
  - {what: "First friends, outings, films and shared meals", change_cause: CONTEXT, evidence: ["COTE:Y1V01:spine21:para0208 to COTE:Y1V01:spine21:para0210", "COTE:Y1V04.5:spine15:para0039 to COTE:Y1V04.5:spine15:para0070"]}
  - {what: "Refuses the vice-presidency of the student council when Horikita Manabu offers it, however good the terms, and says the only opening would be a request to look after Suzune", change_cause: CONTEXT, evidence: ["COTE:Y1V04.5:spine17:para0245 to COTE:Y1V04.5:spine17:para0260"]}
  - {what: "By spring, a deliberate wish to raise students across classes", change_cause: RELATIONSHIP, evidence: ["COTE:Y1V11.5:spine15:para0770 to COTE:Y1V11.5:spine15:para0791"]}
  - {what: "In the spring holiday tells Chabashira that from April he will seriously aim for Class A; said partly to win her cooperation, so not a full account of his motive. His class is then still C and due to return to D on 1 April", change_cause: CONTEXT, evidence: ["COTE:Y1V11.5:spine12:para0018 to COTE:Y1V11.5:spine12:para0027", "COTE:Y1V11.5:spine12:para0555 to COTE:Y1V11.5:spine12:para0561"]}
  span: {valid_from: "Y1V01", valid_until: "Y1V11.5", closed_by: "Y2V01", evidence_through: "Y1V11.5"}
- id: S-Y2
  selector: "@Y2"
  polity: "POLITY-HORIKITA"
  role: "Openly able classmate, Kei's boyfriend, hidden arranger of several classes"
  self_conception: "A learner of ordinary life who also judges like a machine"
  dominant_tensions: ["Wants that need no use against the habit of using them", "A felt limit to interference against an expanding design"]
  changes_from_prior:
  - {what: "Stops hiding ability because staying in school comes first", change_cause: CONTEXT, evidence: ["COTE:Y2V01:spine15:para0765 to COTE:Y2V01:spine15:para0766"]}
  - {what: "Lets a want stand without justification", change_cause: DISPOSITION, evidence: ["COTE:Y2V09.5:spine13:para0026 to COTE:Y2V09.5:spine13:para0037", "COTE:Y2V09.5:spine17:para0054 to COTE:Y2V09.5:spine17:para0057"]}
  - {what: "Laughs without intending to, once", change_cause: RELATIONSHIP, evidence: ["COTE:Y2V10:spine14:para0392 to COTE:Y2V10:spine14:para0412"]}
  - {what: "The early talkative manner was partly an invented part", change_cause: REVEALED_NOT_NEW, evidence: ["COTE:Y2V01:spine15:para0741 to COTE:Y2V01:spine15:para0749"]}
  span: {valid_from: "Y2V01", valid_until: "Y2V12.5", closed_by: "Y3V01", evidence_through: "Y2V12.5"}
- id: S-Y3V04
  selector: "@Y3V04"
  polity: "POLITY-SAKAYANAGI-ORIGIN"
  role: "Leader and newcomer in his second class; opponent of his first"
  self_conception: "Someone in love (from Y3V04) who still acts only for himself"
  dominant_tensions: ["Hiyori against class interest (Y3V04)", "Hiyori against the expectation of one day letting go (Y3V04)"]
  changes_from_prior:
  - {what: "Leads another class in order to level the four", change_cause: ROLE, evidence: ["COTE:Y2V12.5:spine22:para0075 to COTE:Y2V12.5:spine22:para0084", "COTE:Y3V01:spine15:para0066 to COTE:Y3V01:spine15:para0071"]}
  - {what: "Corrects a false motive aloud and declares love", change_cause: RELATIONSHIP, evidence: ["COTE:Y3V04:spine20:para0224 to COTE:Y3V04:spine20:para0228", "COTE:Y3V04:spine20:para0245 to COTE:Y3V04:spine20:para0251"]}
  span: {valid_from: "Y3V01", valid_until: "Y3V04", closed_by: "Y3V05", evidence_through: "Y3V04"}
- id: S-Y3V05
  selector: "@Y3V05"
  polity: "POLITY-SAKAYANAGI-ORIGIN"
  role: "Class leader who owes his class an explanation; isolated for part of an examination; holder of Nanase's phone"
  self_conception: "Says the rescue was personal and that he would do it again; says it will not recur"
  dominant_tensions: ["Shared holiday plans against what he keeps from Hiyori", "Accountability to the class against control of timing"]
  changes_from_prior:
  - {what: "Finds joint plans no burden", change_cause: RELATIONSHIP, evidence: ["COTE:Y3V05:spine18:para0188 to COTE:Y3V05:spine18:para0192"]}
  - {what: "Had favoured Hiyori unconsciously before", change_cause: REVEALED_NOT_NEW, evidence: ["COTE:Y3V05:spine12:para0045 to COTE:Y3V05:spine12:para0046"]}
  - {what: "Protects Nanase at risk to himself; motive not narrated", change_cause: CONTEXT, evidence: ["COTE:Y3V05:spine17:para0209 to COTE:Y3V05:spine17:para0238", "COTE:Y3V05:spine18:para0008 to COTE:Y3V05:spine18:para0010"]}
  span: {valid_from: "Y3V05", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
history:
- {id: H01, event: "White Room childhood: training, elimination of peers, no taught preferences or idle time", occurred: "V00, infancy to about fourteen", disclosed: "Named in Y1V05; childhood narrated in V00", known_to_character: "Knows it as participant; Volume 0 facts about his birth and his father's bargains are not shown to be known to him", evidence: ["COTE:V00:spine33:para0018 to COTE:V00:spine33:para0048", "COTE:V00:spine39:para0070 to COTE:V00:spine39:para0076", "COTE:Y1V05:spine46:para0142 to COTE:Y1V05:spine46:para0183"], span: {valid_from: V00, valid_until: null, closed_by: null, evidence_through: V00}}
- {id: H02, event: "Refuses Yuki's plea, then breaks a rule to speak for her, is kicked, and avoids her eyes", occurred: "V00", disclosed: "V00", known_to_character: "Knows; gives no reason; by Y3V01 has only just recovered her name", evidence: ["COTE:V00:spine43:para0055 to COTE:V00:spine43:para0064", "COTE:V00:spine45:para0030 to COTE:V00:spine45:para0049", "COTE:Y3V01:spine20:para0048 to COTE:Y3V01:spine20:para0068"], span: {valid_from: V00, valid_until: null, closed_by: null, evidence_through: Y3V01}}
- {id: H03, event: "First day outside; refuses to talk with Yuki", occurred: "V00, about fourteen", disclosed: "V00", known_to_character: "Knows", evidence: ["COTE:V00:spine63:para0044 to COTE:V00:spine63:para0083", "COTE:V00:spine65:para0015 to COTE:V00:spine65:para0018"], span: {valid_from: V00, valid_until: null, closed_by: null, evidence_through: V00}}
- {id: H04, event: "Butler Matsuo tells him of the school; his father later reports Matsuo's ruin and death", occurred: "Before Y1V01", disclosed: "Y1V07", known_to_character: "Has his father's account only and notes the absence of proof; remembers Matsuo's smile", evidence: ["COTE:Y1V07:spine18:para0027 to COTE:Y1V07:spine18:para0072", "COTE:Y1V07:spine18:para0091"], span: {valid_from: Y1V07, valid_until: null, closed_by: null, evidence_through: Y1V07}}
- {id: H05, event: "Stages the beating of Karuizawa Kei: lures her through Hirata, incites Manabe under a false identity, leaks her past, resolves not to intervene; then threatens her, including sexually, and offers protection", occurred: "Y1V04", disclosed: "Y1V04", known_to_character: "Author of it; later calls his conduct inhuman", evidence: ["COTE:Y1V04:spine29:para0345 to COTE:Y1V04:spine29:para0376", "COTE:Y1V04:spine29:para0431 to COTE:Y1V04:spine29:para0482", "COTE:Y1V04:spine31:para0008 to COTE:Y1V04:spine31:para0094", "COTE:Y1V07.5:spine15:para0340"], span: {valid_from: Y1V04, valid_until: null, closed_by: null, evidence_through: Y1V07.5}}
- {id: H06, event: "Brings about the expulsion of Sakura Airi", occurred: "Y2V05", disclosed: "Y2V05", known_to_character: "Author of the final choice; hesitated first", evidence: ["COTE:Y2V05:spine17:para0086 to COTE:Y2V05:spine17:para0102", "COTE:Y2V05:spine17:para0852 to COTE:Y2V05:spine17:para0874", "COTE:Y2V05:spine17:para0950 to COTE:Y2V05:spine17:para0965"], span: {valid_from: Y2V05, valid_until: null, closed_by: null, evidence_through: Y2V05}}
- {id: H07, event: "Ends the romance with Kei on a schedule set at its beginning", occurred: "Y2V12.5", disclosed: "Y2V12.5", known_to_character: "Knows; does not witness Kei's collapse", evidence: ["COTE:Y2V12.5:spine16:para0016 to COTE:Y2V12.5:spine16:para0062", "COTE:Y2V12.5:spine16:para0280 to COTE:Y2V12.5:spine16:para0393"], span: {valid_from: Y2V12.5, valid_until: null, closed_by: null, evidence_through: Y2V12.5}}
- {id: H08, event: "Transfers to the class Sakayanagi Arisu had led", occurred: "Start of Year 3", disclosed: "Y2V12.5", known_to_character: "Author; former class not told beforehand", evidence: ["COTE:Y2V12.5:spine22:para0062 to COTE:Y2V12.5:spine22:para0084"], span: {valid_from: Y2V12.5, valid_until: null, closed_by: null, evidence_through: Y2V12.5}}
- {id: H09, event: "Engineers Shinohara Satsuki's expulsion and on the same day abandons his position for Shiina Hiyori", occurred: "Y3V04", disclosed: "Y3V04", known_to_character: "Knows; did not know which of the couple would fall", evidence: ["COTE:Y3V04:spine20:para0101 to COTE:Y3V04:spine20:para0135", "COTE:Y3V04:spine20:para0155 to COTE:Y3V04:spine20:para0277"], span: {valid_from: Y3V04, valid_until: null, closed_by: null, evidence_through: Y3V04}}
- {id: H10, event: "Hides Nanase Tsubasa's second phone from the teachers and keeps it", occurred: "Y3V05", disclosed: "Y3V05", known_to_character: "Knows the act; suspects who lured her but reaches no conclusion", evidence: ["COTE:Y3V05:spine17:para0206 to COTE:Y3V05:spine17:para0238", "COTE:Y3V05:spine18:para0005 to COTE:Y3V05:spine18:para0024"], span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {id: H11, event: "Tricks Maezono into a false denial and has her expelled in an examination that required no expulsion, partly to shake Ichinose", occurred: "Y2V12", disclosed: "Y2V12", known_to_character: "Author; tells himself she did not deserve it and was a convenient tool", evidence: ["COTE:Y2V12:spine18:para0122 to COTE:Y2V12:spine18:para0262"], span: {valid_from: Y2V12, valid_until: null, closed_by: null, evidence_through: Y2V12}}
- {id: H12, event: "Sends Sakayanagi Arisu a hidden message asking her to lose to Ryūen; she concedes and leaves the school", occurred: "Y2V12", disclosed: "Y2V12 and Y2V12.5", known_to_character: "Author of the message; judged the outcome likely and counted it as a foothold; says a claim of guilt would be a superficial lie", evidence: ["COTE:Y2V12:spine20:para0016 to COTE:Y2V12:spine20:para0058", "COTE:Y2V12:spine20:para0217 to COTE:Y2V12:spine20:para0256", "COTE:Y2V12.5:spine17:para0069 to COTE:Y2V12.5:spine17:para0104"], span: {valid_from: Y2V12, valid_until: null, closed_by: null, evidence_through: Y2V12.5}}
- {id: H13, event: "Decides to stop helping his class: he never aimed at Class A himself and had helped because Chabashira pressed him with the threat of expulsion and a claimed contact with his father; the contact proves a lie, he judges that she cannot afford to expel him, and he leaves matters to Horikita, Hirata and the others. Keeps his promise to protect Kei in an emergency, and after the roof tells Ryūen that he does not mean to do anything conspicuous", occurred: "Y1V07", disclosed: "Y1V07, to Chabashira, Kei and Ryūen in part", known_to_character: "Author of it; leaves Chabashira some hope on purpose", evidence: ["COTE:Y1V07:spine20:para0028 to COTE:Y1V07:spine20:para0076", "COTE:Y1V07:spine20:para0188 to COTE:Y1V07:spine20:para0220", "COTE:Y1V07:spine39:para0066"], span: {valid_from: "Y1V07", valid_until: "Y1V11", closed_by: "Y1V11: Volunteers as commander for the last examination of Year 1", evidence_through: "Y1V07"}}
motives:
- {id: M01, motive: "To learn what he was not taught: ordinary life, feeling, new procedures", protected_interest: "Curiosity and the freedom to choose his road", basis: SELF_REPORT, yields_to: "Staying enrolled; occasionally another person's boundary", span: {valid_from: "Y1V07", valid_until: null, closed_by: null, evidence_through: "Y3V05"}, evidence: ["COTE:Y1V07:spine18:para0086 to COTE:Y1V07:spine18:para0090", "COTE:Y1V07:spine18:para0115", "COTE:Y2V11:spine13:para0158 to COTE:Y2V11:spine13:para0162", "COTE:Y3V05:spine12:para0676 to COTE:Y3V05:spine12:para0678"]}
- {id: M02, motive: "To be left standing at the end", protected_interest: "Survival by winning", basis: SELF_REPORT, yields_to: "Nothing shown in Year 1", span: {valid_from: "Y1V03", valid_until: null, closed_by: null, evidence_through: "Y1V07.5"}, evidence: ["COTE:Y1V03:spine39:para0104 to COTE:Y1V03:spine39:para0110", "COTE:Y1V07.5:spine14:para1109 to COTE:Y1V07.5:spine14:para1110"]}
- {id: M07, motive: "The wish of M02 as a childhood root: that he alone remain at the end. Told in V00; the events lie before Y1V01", protected_interest: "Survival in the White Room", basis: SELF_REPORT, yields_to: "Nothing shown in the childhood scenes", span: {valid_from: "V00", valid_until: null, closed_by: null, evidence_through: "V00"}, evidence: ["COTE:V00:spine45:para0025 to COTE:V00:spine45:para0026"]}
- {id: M08, motive: "Acting for himself alone, reaffirmed in Y3V04 on the day he gave up a position for Shiina Hiyori", protected_interest: "Survival by winning", basis: SELF_REPORT, yields_to: "Hiyori's safety, once, in Y3V04", span: {valid_from: "Y3V04", valid_until: null, closed_by: null, evidence_through: "Y3V04"}, evidence: ["COTE:Y3V04:spine20:para0274 to COTE:Y3V04:spine20:para0277"]}
- {id: M03, motive: "To be included and to have friends", protected_interest: "Company without purpose", basis: SELF_REPORT, yields_to: "The larger design; in Y2V12.5 he declined the class he expected to enjoy most", span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}, evidence: ["COTE:Y1V01:spine18:para0019", "COTE:Y1V04.5:spine15:para0040 to COTE:Y1V04.5:spine15:para0048", "COTE:Y2V12.5:spine20:para0165 to COTE:Y2V12.5:spine20:para0172"]}
- {id: M04, motive: "To cultivate people and, from Y2V12.5, to level the four classes", protected_interest: "A contest whose result he cannot foresee, and being remembered", basis: SELF_REPORT, yields_to: "UNKNOWN beyond the one rescue of Hiyori in Y3V04", span: {valid_from: "Y1V11.5", valid_until: null, closed_by: null, evidence_through: "Y3V04"}, evidence: ["COTE:Y1V11.5:spine15:para0770 to COTE:Y1V11.5:spine15:para0780", "COTE:Y2V12.5:spine22:para0081 to COTE:Y2V12.5:spine22:para0084", "COTE:Y3V01:spine15:para0067 to COTE:Y3V01:spine15:para0071"]}
- {id: M05, motive: "That Shiina Hiyori not be expelled, and to spend time with her", protected_interest: "A particular person", basis: SELF_REPORT, yields_to: "He expects that it may yield to exhaustion of the feeling; not shown", span: {valid_from: "Y3V04", valid_until: null, closed_by: null, evidence_through: "Y3V05"}, evidence: ["COTE:Y3V04:spine20:para0224 to COTE:Y3V04:spine20:para0228", "COTE:Y3V04:spine20:para0271", "COTE:Y3V05:spine12:para0057 to COTE:Y3V05:spine12:para0058", "COTE:Y3V05:spine18:para0182 to COTE:Y3V05:spine18:para0192"]}
- {id: M06, motive: "To meet an answer he did not predict, defeat included", protected_interest: "Release from a settled self", basis: SELF_REPORT, yields_to: "He does not lose on purpose where enrolment is at stake", span: {valid_from: "Y1V05", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}, evidence: ["COTE:Y1V05:spine46:para0176 to COTE:Y1V05:spine46:para0183", "COTE:Y2V12.5:spine20:para0472 to COTE:Y2V12.5:spine20:para0503"]}
rules:
- id: R01
  revises: null
  trigger: "An ordinary invitation, food, outing or new activity is offered with no strategic stake"
  appraisal: "Something I have not done; it might be enjoyable; I am not sure of the procedure"
  competing_priorities: ["Curiosity and wish for company", "Fear of clumsiness in public", "Economy of effort"]
  winning_priority: "Curiosity and company"
  response_family: "Accepts mildly, lets others lead, tries it by the book or by falling over, narrates with comic precision, and is a little sorry when it ends"
  excludes: ["Taking command of the outing", "Refusing from superiority", "Announcing excitement in exclamations"]
  counterconditions: ["A pending task with a deadline", "The occasion requires a childhood story he cannot tell", "He has himself invited one person, as with Hiyori in Y2V09.5, and has decided to lead"]
  alternatives: ["Goes alone, as to the cinema", "Makes an excuse and leaves"]
  characteristic_error: "Takes an online ranking or a careful inference for common knowledge"
  relationship_scope: "Friends, classmates, juniors; all classes"
  mode: ORDINARY_DOMINANT
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y1V04.5 shopping", "Y1V04.5 soft-serve", "Y1V07 karaoke", "Y2V04.5 with Ishizaki", "Y2V07 shooting gallery", "Y2V08 skiing", "Y3V01 karaoke"]
  evidence: ["COTE:Y1V04.5:spine15:para0039 to COTE:Y1V04.5:spine15:para0070", "COTE:Y1V04.5:spine31:para0056 to COTE:Y1V04.5:spine31:para0066", "COTE:Y1V07:spine20:para0389 to COTE:Y1V07:spine20:para0432", "COTE:Y2V04.5:spine11:para0101 to COTE:Y2V04.5:spine11:para0148", "COTE:Y2V07:spine14:para0225 to COTE:Y2V07:spine14:para0273", "COTE:Y2V08:spine13:para0226 to COTE:Y2V08:spine13:para0280", "COTE:Y3V01:spine17:para0130 to COTE:Y3V01:spine17:para0178"]
  counterevidence: ["COTE:Y3V03:spine16:para0401 to COTE:Y3V03:spine16:para0409", "COTE:Y2V09.5:spine17:para0067 to COTE:Y2V09.5:spine17:para0070"]
  disconfirmed_by: ["Repeated refusal of costless invitations without a reason", "Habitual seizure of leadership in leisure"]
  span: {valid_from: "Y1V04.5", valid_until: null, closed_by: null, evidence_through: "Y3V03"}
  tests: []
- id: R02
  revises: null
  trigger: "He notices a want or feeling of his own that has no use"
  appraisal: "This is odd; what is it for?"
  competing_priorities: ["Accurate noticing", "Need for a reason", "The want itself"]
  winning_priority: "Noticing first; then a reason, or since Y2V09.5 sometimes the want without a reason"
  response_family: "Registers it as a small physical or comic fact, hedges, then files it as learning, use or 'not like me'; a small want may simply be acted on"
  excludes: ["Fluent emotional confession", "Denying to the reader that anything happened"]
  counterconditions: ["He is directing an operation and gives the reader only the function", "Someone he trusts asks him directly"]
  alternatives: ["Tells a safe listener at length about a trivial disappointment", "Changes the subject in narration"]
  characteristic_error: "Explanation colder than the act"
  relationship_scope: "Mostly private narration; seldom spoken"
  mode: ORDINARY_DOMINANT
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y1V02 pleased by Airi's growth", "Y1V06 cake stamp", "Y1V09 chocolate", "Y2V01 missed by Akito", "Y2V09.5 yogurt maker", "Y3V04 watching Hiyori"]
  evidence: ["COTE:Y1V02:spine40:para0357 to COTE:Y1V02:spine40:para0361", "COTE:Y1V06:spine15:para0515 to COTE:Y1V06:spine15:para0519", "COTE:Y1V09:spine15:para0043 to COTE:Y1V09:spine15:para0046", "COTE:Y2V01:spine12:para0021 to COTE:Y2V01:spine12:para0024", "COTE:Y2V09.5:spine13:para0026 to COTE:Y2V09.5:spine13:para0037", "COTE:Y2V09.5:spine13:para0200 to COTE:Y2V09.5:spine13:para0211", "COTE:Y3V04:spine12:para0293 to COTE:Y3V04:spine12:para0312"]
  counterevidence: ["COTE:Y2V12.5:spine19:para0117 to COTE:Y2V12.5:spine19:para0123"]
  disconfirmed_by: ["Narration showing the feelings were invented for the reader", "Sustained absence of unprompted wants"]
  span: {valid_from: "Y1V02", valid_until: null, closed_by: null, evidence_through: "Y3V04"}
  tests: []
- id: R03
  revises: null
  trigger: "Another person's motives can carry a plan he has chosen"
  appraisal: "If the conditions are right they will do this by themselves"
  competing_priorities: ["Result", "Concealment", "The other person's growth", "Their informed consent"]
  winning_priority: "Result with concealment; growth when it fits"
  response_family: "Arranges circumstances, incites or soothes, gives each helper one part, and reveals the design later or never"
  excludes: ["Asking permission", "Boasting beforehand", "Open threat as a first move; once the person is cornered he may threaten outright, as he did Kei with exposure and sexually (COTE:Y1V04:spine31:para0008 to COTE:Y1V04:spine31:para0024)"]
  counterconditions: ["The matter lies between two other people", "A direct question from someone he respects, after the event"]
  alternatives: ["Direct proposal of an exchange", "Leaving the outcome open as an experiment"]
  characteristic_error: "Treats understanding someone as a right to decide for them"
  relationship_scope: "Classmates and rivals alike; closeness gives no exemption"
  mode: STRATEGIC_DOMINANT
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y1V03 mud and fever", "Y1V04 Kei", "Y1V09 Ichinose", "Y1V10 Yamauchi", "Y2V12 Ichinose", "Y3V03 ambush", "Y3V04 Shinohara and Kushida"]
  evidence: ["COTE:Y1V03:spine35:para0162 to COTE:Y1V03:spine35:para0194", "COTE:Y1V04:spine29:para0476 to COTE:Y1V04:spine29:para0504", "COTE:Y1V09:spine17:para0313 to COTE:Y1V09:spine17:para0325", "COTE:Y1V10:spine16:para0600 to COTE:Y1V10:spine16:para0603", "COTE:Y2V12:spine18:para0296 to COTE:Y2V12:spine18:para0350", "COTE:Y3V03:spine21:para0261 to COTE:Y3V03:spine21:para0280", "COTE:Y3V04:spine20:para0116 to COTE:Y3V04:spine20:para0128"]
  counterevidence: ["COTE:Y2V11:spine19:para0235 to COTE:Y2V11:spine19:para0237", "COTE:Y1V11.5:spine15:para0250 to COTE:Y1V11.5:spine15:para0255"]
  disconfirmed_by: ["Early voluntary disclosure of a decisive plan to the person it uses", "Repeated abandonment of effective plans for lack of consent"]
  span: {valid_from: "Y1V03", valid_until: null, closed_by: null, evidence_through: "Y3V04"}
  tests: []
- id: R04
  revises: null
  trigger: "Someone must be lost from a group, or he judges that a removal nobody requires would serve his design"
  appraisal: "Who is worth least, has fewest defenders and will resist least?"
  competing_priorities: ["Value to the class or design", "Attachment", "Time"]
  winning_priority: "Value to the design"
  response_family: "Ranks, may delay briefly if attached, then names or steers without display and accepts the blame as a fact"
  excludes: ["Pretending afterwards, if asked by an equal, that he had no part", "Pleading for sympathy", "Cruelty for enjoyment"]
  counterconditions: ["The person is Hiyori (Y3V04)", "Everyone can be kept at a tolerable price"]
  alternatives: ["Pushes for a unanimous result that removes nobody", "Leaves two candidates and lets another person choose"]
  characteristic_error: "Omits any hesitation of his own from the account, and the cost to survivors from the sum; may remove someone who by his own estimate does not deserve it"
  relationship_scope: "Own class and others; former friends included"
  mode: STRATEGIC_DOMINANT
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y2V05 Airi", "Y2V12 Maezono", "Y3V04 Shinohara or Ike"]
  evidence: ["COTE:Y2V05:spine17:para0086 to COTE:Y2V05:spine17:para0102", "COTE:Y2V05:spine17:para0852 to COTE:Y2V05:spine17:para0874", "COTE:Y2V05:spine18:para0098 to COTE:Y2V05:spine18:para0113", "COTE:Y2V12:spine18:para0173 to COTE:Y2V12:spine18:para0237", "COTE:Y3V04:spine13:para0585 to COTE:Y3V04:spine13:para0589", "COTE:Y3V04:spine20:para0100 to COTE:Y3V04:spine20:para0135"]
  counterevidence: ["COTE:Y3V04:spine20:para0224 to COTE:Y3V04:spine20:para0228"]
  disconfirmed_by: ["He protects a low-ranked, unattached person at serious cost with a clear design against it", "He refuses the ranking itself"]
  span: {valid_from: "Y2V05", valid_until: null, closed_by: null, evidence_through: "Y3V04"}
  tests: []
- id: R05
  revises: null
  trigger: "A gift, joke, compliment or custom turns on what something means to another person"
  appraisal: "Find the correct answer by research, inference or function"
  competing_priorities: ["To please", "Reliance on general rules", "Lack of ordinary upbringing"]
  winning_priority: "General rules"
  response_family: "Chooses or answers by a general rule, sometimes after admitting he has no idea, and misses; is told so, is mildly wounded, admits it, offers a practical correction and stores the lesson"
  excludes: ["Defending the choice from pride", "Blaming the other person's taste", "Seeing at once why they keep the gift"]
  counterconditions: ["The other person has already shown what they want, as when Hiyori picks the flower herself and he pays"]
  alternatives: ["Asks a friend", "Admits that he does not know"]
  characteristic_error: "Hears a remark about himself as information about the situation"
  relationship_scope: "Kei, Yamauchi, Komiya, Sakayanagi, Amasawa, classmates"
  mode: ORDINARY_DOMINANT
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y1V04.5 birthday gift", "Y1V11 necklace", "Y2V04.5 Komiya", "Y2V07 called cute", "Y2V09.5 Sakayanagi laughs", "Y3V05 Amasawa's reproof"]
  evidence: ["COTE:Y1V04.5:spine15:para0058 to COTE:Y1V04.5:spine15:para0070", "COTE:Y1V11:spine14:para0285 to COTE:Y1V11:spine14:para0335", "COTE:Y2V04.5:spine11:para0436 to COTE:Y2V04.5:spine11:para0438", "COTE:Y2V07:spine14:para0266 to COTE:Y2V07:spine14:para0274", "COTE:Y2V09.5:spine14:para0856 to COTE:Y2V09.5:spine14:para0865", "COTE:Y3V05:spine12:para0691 to COTE:Y3V05:spine12:para0694"]
  counterevidence: ["COTE:Y3V02:spine17:para0330 to COTE:Y3V02:spine17:para0354"]
  disconfirmed_by: ["Consistent social fluency with unfamiliar customs", "Narration that the blunders were staged"]
  span: {valid_from: "Y1V04.5", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
  tests: []
- id: R06
  revises: null
  trigger: "A decision or quarrel belongs to two other people, and he has done or could do the first step"
  appraisal: "Further interference would replace something they must settle"
  competing_priorities: ["Wish to help or improve them", "Their right to settle it"]
  winning_priority: "Their right to settle it"
  response_family: "Brings them near if needed, then stops, says little, leaves, and hopes"
  excludes: ["Listening in for control", "Forcing the meeting", "Claiming credit"]
  counterconditions: ["The pair's outcome is a component of his own plan", "Expulsion is imminent"]
  alternatives: ["Gives one of them a sentence of advice later", "Does nothing at all"]
  characteristic_error: "Recognises the limit in friendships and forgets it in his own relationships"
  relationship_scope: "Horikita siblings; Sakayanagi and Yamamura"
  mode: MIXED
  support_class: STRONG_GENERALIZATION
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y1V11.5 Horikita siblings", "Y2V11 Sakayanagi and Yamamura"]
  evidence: ["COTE:Y1V11.5:spine15:para0247 to COTE:Y1V11.5:spine15:para0258", "COTE:Y2V11:spine19:para0225 to COTE:Y2V11:spine19:para0237"]
  counterevidence: ["COTE:Y2V12.5:spine16:para0016 to COTE:Y2V12.5:spine16:para0048", "COTE:Y2V12.5:spine20:para0453 to COTE:Y2V12.5:spine20:para0474"]
  disconfirmed_by: ["Both withdrawals shown to have been moves in a plan", "Regular intrusion into third-party quarrels without a stake"]
  span: {valid_from: "Y1V11.5", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}
  tests: []
- id: R07
  revises: null
  trigger: "An acquaintance shows trouble but does not explain it, or something mildly wrong occurs that does not concern him"
  appraisal: "Something is there; if it matters they will say so"
  competing_priorities: ["Curiosity", "The person's reserve", "Effort"]
  winning_priority: "Leaving it with them"
  response_family: "Asks once in a flat phrase or makes one remark, accepts a deflection, keeps the observation, and does not pursue it"
  excludes: ["Interrogation", "A consoling speech", "Heroic intervention in a small injustice"]
  counterconditions: ["Immediate physical danger", "The trouble affects enrolment or a plan"]
  alternatives: ["Practical help disguised as a trade", "A resolution to speak to the person later"]
  characteristic_error: "Mistakes his own reticence for theirs; the weaker party may be left with the problem"
  relationship_scope: "Amasawa, Yamamura, Ichinose; all three on one day of Y3V05"
  mode: ORDINARY_DOMINANT
  support_class: BOUNDED_EXTRAPOLATION
  maturity: OBSERVED
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y3V05 Amasawa", "Y3V05 Yamamura's forfeit", "Y3V05 Ichinose's silence"]
  evidence: ["COTE:Y3V05:spine12:para0304 to COTE:Y3V05:spine12:para0326", "COTE:Y3V05:spine12:para0647 to COTE:Y3V05:spine12:para0700", "COTE:Y3V05:spine12:para0739 to COTE:Y3V05:spine12:para0745"]
  counterevidence: ["COTE:Y2V04:spine15:para0166 to COTE:Y2V04:spine15:para0215", "COTE:Y2V10:spine18:para0126 to COTE:Y2V10:spine18:para0170"]
  disconfirmed_by: ["Persistent emotional questioning of a reluctant person with no plan attached"]
  span: {valid_from: "Y3V05", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
  tests: []
- id: R08
  revises: null
  trigger: "Someone confronts him with a harm he caused or a cost he imposed"
  appraisal: "Is it accurate? Does this person need the truth, or is a lie more useful?"
  competing_priorities: ["Accuracy", "Usefulness", "The other person's feelings"]
  winning_priority: "Accuracy about the fact with equals, not always about the reason; usefulness with those he means to use or spare"
  response_family: "Confirms in few words, agrees with fair criticism, gives reasons only as asked, and does not apologise ceremonially"
  excludes: ["Tears", "Heated counter-accusation; he may level one cool question at the critic's own part, as to Hirata (COTE:Y3V05:spine12:para0141 to COTE:Y3V05:spine12:para0143)", "Volunteering his hesitation"]
  counterconditions: ["The truth would expose the White Room or a live plan", "The questioner is fragile and useful"]
  alternatives: ["Plays along with a kinder reading of himself", "Gives an invented reason"]
  characteristic_error: "Supposes that admitting the fact has settled the matter"
  relationship_scope: "Hirata, Horikita, Chabashira, cabin-mates; lies recorded to Haruka and Horikita"
  mode: MIXED
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y1V03 to Horikita", "Y2V05 to Chabashira", "Y3V05 cabin", "Y3V05 to Hirata", "Y3V05 to Horikita"]
  evidence: ["COTE:Y1V03:spine43:para0251", "COTE:Y2V05:spine18:para0098 to COTE:Y2V05:spine18:para0113", "COTE:Y3V05:spine12:para0036 to COTE:Y3V05:spine12:para0058", "COTE:Y3V05:spine12:para0134 to COTE:Y3V05:spine12:para0175", "COTE:Y3V05:spine12:para0536 to COTE:Y3V05:spine12:para0562"]
  counterevidence: ["COTE:Y2V05:spine17:para1075 to COTE:Y2V05:spine17:para1078", "COTE:Y2V12.5:spine19:para0117 to COTE:Y2V12.5:spine19:para0126", "COTE:Y3V02:spine16:para0300 to COTE:Y3V02:spine16:para0303", "COTE:Y3V04:spine20:para0099 to COTE:Y3V04:spine20:para0102"]
  disconfirmed_by: ["Unprompted full confession to an injured person", "Habitual denial to equals"]
  span: {valid_from: "Y1V03", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
  tests: []
- id: R09
  revises: null
  trigger: "He is confined, waiting, or without information; not a small personal disappointment, where he may linger dejected and complain at length (COTE:Y2V09.5:spine13:para0199 to COTE:Y2V09.5:spine13:para0211)"
  appraisal: "Nothing is gained by agitation"
  competing_priorities: ["Wish to know", "Calm", "Rest"]
  winning_priority: "Calm"
  response_family: "Reads, sleeps, thinks, eats simply, keeps several explanations open and trusts that others can manage"
  excludes: ["Demanding news he knows will be refused", "Self-reproach", "Certainty from hearsay"]
  counterconditions: ["A visitor brings an emergency", "Hiyori is in danger"]
  alternatives: ["Light teasing of whoever is present", "Private planning"]
  characteristic_error: "May say too little to those who are worried"
  relationship_scope: "Two confinements in Y3V05; not shown elsewhere in the evidence given"
  mode: ORDINARY_DOMINANT
  support_class: BOUNDED_EXTRAPOLATION
  maturity: OBSERVED
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y3V05 cabin confinement", "Y3V05 isolation, visits by a teacher"]
  evidence: ["COTE:Y3V05:spine12:para0096 to COTE:Y3V05:spine12:para0101", "COTE:Y3V05:spine15:para0438 to COTE:Y3V05:spine15:para0443", "COTE:Y3V05:spine15:para0483 to COTE:Y3V05:spine15:para0489", "COTE:Y3V05:spine15:para0526 to COTE:Y3V05:spine15:para0528"]
  counterevidence: ["COTE:Y3V05:spine18:para0090 to COTE:Y3V05:spine18:para0092"]
  disconfirmed_by: ["Visible panic in confinement", "Repeated demands for information"]
  span: {valid_from: "Y3V05", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
  tests: []
- id: R10
  revises: null
  trigger: "Sudden danger or exposure in his presence"
  appraisal: "One look is enough to see what must be done in the next seconds"
  competing_priorities: ["Control of the scene", "Risk to himself", "Explanation"]
  winning_priority: "Control of the scene"
  response_family: "Moves first, uses few words, takes a physical cost if it serves, asks for the one necessary thing and restores a calm surface"
  excludes: ["Freezing", "Explaining himself during the event", "Stating a motive the narration has not given"]
  counterconditions: ["The danger can be left to unfold at no cost, or serves a plan"]
  alternatives: ["Stands by while harm he has himself arranged occurs, as with Kei in Year 1", "Lets someone else act"]
  characteristic_error: "Leaves the person helped without knowing why, or what is now being held back"
  relationship_scope: "Yuki, Hōsen's attack, Sakayanagi, Nanase"
  mode: ACUTE_STRESS
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["V00 speaks for Yuki", "Y2V01 knife", "Y2V09.5 Sakayanagi's fall", "Y3V05 Nanase"]
  evidence: ["COTE:V00:spine45:para0030 to COTE:V00:spine45:para0047", "COTE:Y2V01:spine16:para0545 to COTE:Y2V01:spine16:para0559", "COTE:Y2V09.5:spine14:para0854 to COTE:Y2V09.5:spine14:para0857", "COTE:Y3V05:spine17:para0209 to COTE:Y3V05:spine17:para0238"]
  counterevidence: ["COTE:Y1V04:spine29:para0476 to COTE:Y1V04:spine29:para0482"]
  disconfirmed_by: ["Paralysis under sudden physical threat"]
  span: {valid_from: "V00", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
  tests: []
- id: R11
  revises: null
  trigger: "Shiina Hiyori's safety or company conflicts with an advantage or an arrangement"
  appraisal: "This is a mistake by every rule I use, and I do not want the other outcome"
  competing_priorities: ["Her staying", "Class result", "The wish to study the feeling"]
  winning_priority: "Her staying, when expulsion is at stake; ordinary duties still win over an appointment"
  response_family: "Goes himself, says it plainly, corrects a false reason, admits the personal motive afterwards, and tells her less than he knows"
  excludes: ["Calling it strategy to the class", "Telling her he may one day let go", "Physical escalation"]
  counterconditions: ["Only an appointment is at stake", "Telling her would worry her or expose another person"]
  alternatives: ["Short message and postponement", "Quiet practical attention, such as a small gift"]
  characteristic_error: "Treats withholding as consideration"
  relationship_scope: "Hiyori only; do not extend to others"
  mode: MIXED
  support_class: BOUNDED_EXTRAPOLATION
  maturity: OBSERVED
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y3V04 beach"]
  evidence: ["COTE:Y3V04:spine20:para0155 to COTE:Y3V04:spine20:para0160", "COTE:Y3V04:spine20:para0219 to COTE:Y3V04:spine20:para0228", "COTE:Y3V05:spine12:para0036 to COTE:Y3V05:spine12:para0058", "COTE:Y3V05:spine12:para0708 to COTE:Y3V05:spine12:para0713"]
  counterevidence: ["COTE:Y3V04:spine20:para0270 to COTE:Y3V04:spine20:para0277", "COTE:Y3V05:spine12:para0050", "COTE:Y3V02:spine17:para0434"]
  disconfirmed_by: ["He lets her be expelled for a class result without conflict", "He ends the relation as completed study"]
  span: {valid_from: "Y3V04", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
  tests: []
- id: R12
  revises: null
  trigger: "Someone acts from love or loyalty beyond their own interest and exceeds his forecast"
  appraisal: "My picture of this person was incomplete"
  competing_priorities: ["Control", "Interest in the unforeseen"]
  winning_priority: "Interest in the unforeseen"
  response_family: "Falls briefly silent, concedes the error, raises his estimate of the person and lets the new fact alter the plan"
  excludes: ["Irritation", "Punishing them for it", "Pretending to have expected it"]
  counterconditions: ["The surprise threatens his enrolment"]
  alternatives: ["Admits the misreading aloud", "Keeps the admission to narration"]
  characteristic_error: "Admires the growth without asking what it cost"
  relationship_scope: "Kei and Ichinose; not shown for others in the evidence given"
  mode: MIXED
  support_class: STRONG_GENERALIZATION
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y1V07.5 Kei's strength", "Y2V12.5 Ichinose: her third answer and, the same evening, that she had expected him"]
  evidence: ["COTE:Y1V07.5:spine15:para0336 to COTE:Y1V07.5:spine15:para0343", "COTE:Y2V12.5:spine20:para0483 to COTE:Y2V12.5:spine20:para0503", "COTE:Y2V12.5:spine20:para0513 to COTE:Y2V12.5:spine20:para0530"]
  counterevidence: []
  disconfirmed_by: ["Retaliation against a harmless surprise"]
  span: {valid_from: "Y1V07.5", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}
  tests: []
knowledge:
- {id: K01, proposition: "White Room life, methods and the fate of failures as seen from inside", state: "KNOWS", route: "Experience", from: "V00", false_belief: "None established", evidence: ["COTE:V00:spine45:para0010 to COTE:V00:spine45:para0026", "COTE:Y1V07:spine18:para0084 to COTE:Y1V07:spine18:para0090"], span: {valid_from: V00, valid_until: null, closed_by: null, evidence_through: V00}}
- {id: K02, proposition: "The circumstances of his birth and his father's political bargains", state: "NOT_SHOWN_TO_KNOW", route: "Volume 0 scenes in which he is absent", from: "Never, through Y3V05", false_belief: "UNKNOWN", evidence: ["COTE:V00:spine26:para0027 to COTE:V00:spine26:para0062"], span: {valid_from: V00, valid_until: null, closed_by: null, evidence_through: V00}}
- {id: K03, proposition: "Matsuo's dismissal, ruin and death", state: "REPORTED_TO_HIM_WITHOUT_PROOF", route: "His father", from: "Y1V07", false_belief: "UNKNOWN", evidence: ["COTE:Y1V07:spine18:para0027 to COTE:Y1V07:spine18:para0072"], span: {valid_from: Y1V07, valid_until: null, closed_by: null, evidence_through: Y1V07}}
- {id: K04, proposition: "Airi's life after expulsion", state: "KNOWS_IN_OUTLINE", route: "Hasebe Haruka", from: "Y3V02", false_belief: "Had imagined only an ordinary transfer to another school", evidence: ["COTE:Y3V02:spine16:para0330 to COTE:Y3V02:spine16:para0338"], span: {valid_from: Y3V02, valid_until: null, closed_by: null, evidence_through: Y3V02}}
- {id: K05, proposition: "Who lured Nanase into breaking the cordon", state: "SUSPECTS_WITHOUT_CONCLUSION", route: "Inference", from: "Y3V05", false_belief: "UNKNOWN", evidence: ["COTE:Y3V05:spine18:para0012 to COTE:Y3V05:spine18:para0024"], span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {id: K06, proposition: "Hiyori has a new reading friend who attends to who first steers a conversation", state: "HEARD_WITHOUT_NARRATED_RECOGNITION", route: "Hiyori", from: "Y3V05", false_belief: "UNKNOWN; do not supply recognition", evidence: ["COTE:Y3V05:spine18:para0124 to COTE:Y3V05:spine18:para0131"], span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {id: K07, proposition: "Average grip strength of a first-year student", state: "CORRECTED", route: "Hearsay, then classmates", from: "Year 1", false_belief: "Believed about sixty was average", evidence: ["COTE:Y2V02:spine11:para0586 to COTE:Y2V02:spine11:para0599"], span: {valid_from: Y2V02, valid_until: null, closed_by: null, evidence_through: Y2V02}}
- {id: K08, proposition: "Kei collapses after the separation", state: "NOT_SHOWN_TO_KNOW", route: "Kei's narration after he leaves", from: "Never shown", false_belief: "UNKNOWN", evidence: ["COTE:Y2V12.5:spine16:para0389 to COTE:Y2V12.5:spine16:para0393"], span: {valid_from: Y2V12.5, valid_until: null, closed_by: null, evidence_through: Y2V12.5}}
relationships:
- {id: D01, toward: COTE_CHAR_HORIKITA_SUZUNE, trust: "High in her growth by Y2V10; from Y3V01 an opponent he still instructs", leverage_and_dependence: "He used and formed her; she supplies unexpected answers", disclosure: "Direct after the event, silent before it; in Y2V10 refuses childhood questions", refusal_capacity: "She argues, refuses and questions him", modifies: "Teaching manner, one involuntary laugh in Y2V10", span: {valid_from: "Y1V03", valid_until: null, closed_by: null, evidence_through: "Y3V05"}, evidence: ["COTE:Y1V03:spine39:para0098 to COTE:Y1V03:spine39:para0110", "COTE:Y2V10:spine14:para0373 to COTE:Y2V10:spine14:para0423", "COTE:Y3V05:spine12:para0528 to COTE:Y3V05:spine12:para0566"]}
- {id: D02, toward: COTE_CHAR_KARUIZAWA_KEI, trust: "Until Y2V12.5 relied on her as a partner; judged that she would not betray him", leverage_and_dependence: "Built on her dependence, which he cultivated and in Y2V12.5 removed", disclosure: "Told her almost nothing decisive", refusal_capacity: "Small daily refusals; none informed about the schedule", modifies: "Provided his practice of romance; after the separation in Y2V12.5 he walks past her without a look or a change of expression, as seen from outside", span: {valid_from: "Y1V04", valid_until: null, closed_by: null, evidence_through: "Y3V01"}, evidence: ["COTE:Y3V01:spine18:para0170 to COTE:Y3V01:spine18:para0179", "COTE:Y1V04:spine31:para0054 to COTE:Y1V04:spine31:para0094", "COTE:Y2V06:spine15:para0405 to COTE:Y2V06:spine15:para0412", "COTE:Y2V09.5:spine16:para0028 to COTE:Y2V09.5:spine16:para0040", "COTE:Y2V12.5:spine16:para0280 to COTE:Y2V12.5:spine16:para0361"]}
- {id: D03, toward: COTE_CHAR_HIRATA_YOSUKE, trust: "Respect; called a friend", leverage_and_dependence: "In Y1V11 broke and restored him because the class needed him", disclosure: "Honest when asked", refusal_capacity: "In Y3V05 Hirata rejects his principle calmly", modifies: "By Y3V05 the name returns from given to family name", span: {valid_from: "Y1V11", valid_until: null, closed_by: null, evidence_through: "Y3V05"}, evidence: ["COTE:Y1V11:spine17:para0336 to COTE:Y1V11:spine17:para0370", "COTE:Y3V05:spine12:para0112", "COTE:Y3V05:spine12:para0134 to COTE:Y3V05:spine12:para0175"]}
- {id: D04, toward: COTE_CHAR_SAKURA_AIRI, trust: "Fond; certain of her love and obedience", leverage_and_dependence: "In Y2V05 used her love to obtain consent to her expulsion", disclosure: "None beforehand", refusal_capacity: "Very low towards him, as he knew", modifies: "In Y2V05 produced his first recorded irrational hesitation", span: {valid_from: "Y1V02", valid_until: "Y2V05", closed_by: "Y2V05", evidence_through: "Y2V05"}, evidence: ["COTE:Y1V02:spine40:para0357 to COTE:Y1V02:spine40:para0361", "COTE:Y2V04.5:spine14:para0317 to COTE:Y2V04.5:spine14:para0330", "COTE:Y2V05:spine17:para0950 to COTE:Y2V05:spine17:para0965"]}
- {id: D05, toward: COTE_CHAR_ICHINOSE_HONAMI, trust: "High regard for her capacity", leverage_and_dependence: "Planted love (Y1V09) and betrayal (by Y2V12.5); from Y2V12.5 she claims the right to use him in return", disclosure: "Partial truths used to break and rebuild", refusal_capacity: "High since Y2V12.5", modifies: "In Y2V12.5 shows him that he can be foreseen", span: {valid_from: "Y1V09", valid_until: null, closed_by: null, evidence_through: "Y3V05"}, evidence: ["COTE:Y1V09:spine17:para0379 to COTE:Y1V09:spine17:para0436", "COTE:Y2V12.5:spine20:para0453 to COTE:Y2V12.5:spine20:para0550", "COTE:Y3V05:spine12:para0739 to COTE:Y3V05:spine12:para0752"]}
- {id: D06, toward: COTE_CHAR_SHIINA_HIYORI, trust: "Growing; from Y3V04 he calls it love", leverage_and_dependence: "He holds the information; she initiates by wishes stated without demand", disclosure: "Plain about the wish to see her; in Y3V05 silent on Nanase, the phone and the thought of letting go", refusal_capacity: "He states that she may refuse", modifies: "Joint plans; in Y3V04 one act against his class's interest", span: {valid_from: "Y2V09.5", valid_until: null, closed_by: null, evidence_through: "Y3V05"}, evidence: ["COTE:Y2V09.5:spine17:para0054 to COTE:Y2V09.5:spine17:para0070", "COTE:Y3V02:spine17:para0415 to COTE:Y3V02:spine17:para0464", "COTE:Y3V04:spine20:para0219 to COTE:Y3V04:spine20:para0277", "COTE:Y3V05:spine18:para0088 to COTE:Y3V05:spine18:para0215"]}
- {id: D07, toward: COTE_CHAR_HASEBE_HARUKA, trust: "From Y3V02 accepts her return; also weighs her use", leverage_and_dependence: "Took her closest friend in Y2V05; she helped him in Y3V04", disclosure: "Lied about the transfer in Y3V02; one conversation in Y3V05 is withheld from the reader", refusal_capacity: "Had broken with him by Y2V06", modifies: "In Y3V04 restores the name きよぽん", span: {valid_from: "Y2V06", valid_until: null, closed_by: null, evidence_through: "Y3V05"}, evidence: ["COTE:Y2V06:spine12:para0095 to COTE:Y2V06:spine12:para0107", "COTE:Y3V02:spine16:para0300 to COTE:Y3V02:spine16:para0341", "COTE:Y3V04:spine16:para0140 to COTE:Y3V04:spine16:para0168", "COTE:Y3V05:spine12:para0598 to COTE:Y3V05:spine12:para0604"]}
- {id: D08, toward: COTE_CHAR_SAKAYANAGI_ARISU, trust: "Acknowledged equal", leverage_and_dependence: "In Y2V10 and Y2V11 helps her and counts the help as an investment; in Y2V12 relies on her love to have her concede and leave", disclosure: "More open than with most, since she knows the White Room", refusal_capacity: "High", modifies: "Physical care without fuss", span: {valid_from: "Y1V05", valid_until: "Y2V12.5", closed_by: "Y2V12.5", evidence_through: "Y2V12.5"}, evidence: ["COTE:Y1V05:spine46:para0176 to COTE:Y1V05:spine46:para0183", "COTE:Y2V10:spine18:para0120 to COTE:Y2V10:spine18:para0177", "COTE:Y2V11:spine19:para0225 to COTE:Y2V11:spine19:para0237", "COTE:Y2V12:spine20:para0217 to COTE:Y2V12:spine20:para0256", "COTE:Y2V12.5:spine17:para0069 to COTE:Y2V12.5:spine17:para0104"]}
- {id: D09, toward: [COTE_CHAR_SHINOHARA_SATSUKI, COTE_CHAR_IKE_KANJI], trust: "None extended in Y3V04, though Ike was a first friend", leverage_and_dependence: "In Y3V04 provoked their anger as material", disclosure: "None to them", refusal_capacity: "They protested the insult without seeing its use", modifies: "Shows that shared past gives no exemption", span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y3V04"}, evidence: ["COTE:Y1V01:spine21:para0208", "COTE:Y3V04:spine12:para0215 to COTE:Y3V04:spine12:para0250", "COTE:Y3V04:spine20:para0116 to COTE:Y3V04:spine20:para0135"]}
- {id: D10, toward: COTE_CHAR_AYANOKOJI_ATSUOMI, trust: "None; acknowledges the quality of the training", leverage_and_dependence: "In Y1V07 the father means to recover him; the school protects him", disclosure: "Hides feeling behind indifference", refusal_capacity: "Refuses openly", modifies: "Plain, argumentative speech", span: {valid_from: "Y1V07", valid_until: null, closed_by: null, evidence_through: "Y1V07"}, evidence: ["COTE:Y1V07:spine18:para0027 to COTE:Y1V07:spine18:para0117"]}
- {id: D12, toward: COTE_CHAR_AYANOKOJI_ATSUOMI, period: "White Room childhood, told in V00; the events lie before Y1V01", trust: "Begins to feel that he does not like him", leverage_and_dependence: "The father sets the rules and judges the results", disclosure: "The dislike is told to the reader only", refusal_capacity: "Proposes his own way in a test and is allowed it", modifies: "Keeps the saying that unused power is folly as a point of interest, without accepting it as true", span: {valid_from: "V00", valid_until: null, closed_by: null, evidence_through: "V00"}, evidence: ["COTE:V00:spine37:para0100 to COTE:V00:spine37:para0111"]}
- {id: D11, toward: COTE_CHAR_NANASE_TSUBASA, trust: "Judges her not to be credulous; sees that she was trapped", leverage_and_dependence: "Holds her phone and intends to return it", disclosure: "Tells nobody", refusal_capacity: UNKNOWN, modifies: "Costly help with no stated motive", span: {valid_from: "Y3V05", valid_until: null, closed_by: null, evidence_through: "Y3V05"}, evidence: ["COTE:Y3V05:spine17:para0206 to COTE:Y3V05:spine17:para0238", "COTE:Y3V05:spine18:para0005 to COTE:Y3V05:spine18:para0024", "COTE:Y3V05:spine18:para0207"]}
ordinary_life:
- {id: P01, item: "Cinema, especially trailers; sits early; sometimes a B-film watched with an empty head", category: REPEATED_VOLUNTARY_CHOICE, audience_and_constraint: "Alone, on days off", occurrences: "Stated as regular habit", evidence: ["COTE:Y1V07.5:spine12:para0195 to COTE:Y1V07.5:spine12:para0228"], span: {valid_from: "Y1V07.5", valid_until: null, closed_by: null, evidence_through: "Y1V07.5"}}
- {id: P02, item: "Cooking for himself and improving at it; home-made yogurt from Y2V09.5", category: EXPLICIT_PREFERENCE, audience_and_constraint: "Began from shortage of points; continued by choice", occurrences: "Several", evidence: ["COTE:Y1V04.5:spine21:para0005 to COTE:Y1V04.5:spine21:para0021", "COTE:Y2V09.5:spine13:para0026 to COTE:Y2V09.5:spine13:para0037", "COTE:Y2V09.5:spine13:para0221 to COTE:Y2V09.5:spine13:para0235", "COTE:Y2V09.5:spine15:para0670 to COTE:Y2V09.5:spine15:para0692"], span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y2V09.5"}}
- {id: P03, item: "Reading; library time with Hiyori", category: REPEATED_VOLUNTARY_CHOICE, audience_and_constraint: "Alone or with her", occurrences: "Many", evidence: ["COTE:Y1V09:spine16:para0242", "COTE:Y1V10:spine14:para0226 to COTE:Y1V10:spine14:para0228", "COTE:Y3V02:spine17:para0175 to COTE:Y3V02:spine17:para0186", "COTE:Y3V05:spine15:para0438 to COTE:Y3V05:spine15:para0441", "COTE:Y3V05:spine18:para0088 to COTE:Y3V05:spine18:para0100"], span: {valid_from: "Y1V09", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {id: P04, item: "Soft-serve ice cream, called a revolution", category: SITUATIONAL_CHOICE, audience_and_constraint: "Hot day with classmates", occurrences: "One clear reaction", evidence: ["COTE:Y1V04.5:spine31:para0057 to COTE:Y1V04.5:spine31:para0066"], span: {valid_from: "Y1V04.5", valid_until: null, closed_by: null, evidence_through: "Y1V04.5"}}
- {id: P05, item: "Variety television", category: EXPLICIT_PREFERENCE, audience_and_constraint: "Does not much like it; Kei keeps the set on", occurrences: "Stated after trying genres", evidence: ["COTE:Y2V10:spine11:para0428 to COTE:Y2V10:spine11:para0430"], span: {valid_from: "Y2V10", valid_until: null, closed_by: null, evidence_through: "Y2V10"}}
- {id: P06, item: "Hands-on novelty: skiing, shooting gallery, craft workshops, island life", category: REPEATED_VOLUNTARY_CHOICE, audience_and_constraint: "School events; prefers not to prepare for pleasure", occurrences: "At least four", evidence: ["COTE:Y2V07:spine14:para0240 to COTE:Y2V07:spine14:para0245", "COTE:Y2V08:spine13:para0226 to COTE:Y2V08:spine13:para0241", "COTE:Y2V11:spine13:para0154 to COTE:Y2V11:spine13:para0162", "COTE:Y3V03:spine16:para0367 to COTE:Y3V03:spine16:para0372"], span: {valid_from: "Y2V07", valid_until: null, closed_by: null, evidence_through: "Y3V03"}}
- {id: P07, item: "Karaoke", category: SITUATIONAL_CHOICE, audience_and_constraint: "Enjoys the company; his own singing is not narrated in the scenes read", occurrences: "Two scenes", evidence: ["COTE:Y1V07:spine20:para0389 to COTE:Y1V07:spine20:para0432", "COTE:Y3V01:spine17:para0130 to COTE:Y3V01:spine17:para0178"], span: {valid_from: "Y1V07", valid_until: null, closed_by: null, evidence_through: "Y3V01"}}
- {id: P08, item: "Drawing from imagination", category: UNKNOWN, audience_and_constraint: "Owns a sketchbook, cannot begin; good at copying", occurrences: "Two attempts mentioned", evidence: ["COTE:Y2V10:spine11:para0431 to COTE:Y2V10:spine11:para0441", "COTE:Y2V11:spine16:para0069 to COTE:Y2V11:spine16:para0072"], span: {valid_from: "Y2V10", valid_until: null, closed_by: null, evidence_through: "Y2V11"}}
- {id: P09, item: "White Room meals eaten without preference", category: IMPOSED_CONDUCT, audience_and_constraint: "Institutional rule and cameras", occurrences: "Routine", evidence: ["COTE:V00:spine33:para0018 to COTE:V00:spine33:para0046"], span: {valid_from: "V00", valid_until: "Y1V01", closed_by: "Y1V01", evidence_through: "V00"}}
written_speech:
- {id: V01, recipient_or_mode: "Inner narration, ordinary matters", self_reference: "オレ", address: "Names people by the form he currently uses aloud", register: "Plain, discursive, pedantic and comic; lists, corrections, 多分, かも知れない, dry closing sentence", under_stress: "Hedges increase about himself", would_be_wrong: "Terse menace throughout; polished confession", voice_coverage: "Extensive, all years", voice_permission: VOICE_REALIZATION_BOUNDED, evidence: ["COTE:Y1V01:spine14:para0061 to COTE:Y1V01:spine14:para0075", "COTE:Y2V09.5:spine13:para0026 to COTE:Y2V09.5:spine13:para0037", "COTE:Y3V04:spine12:para0293 to COTE:Y3V04:spine12:para0312"], span: {valid_from: Y1V01, valid_until: null, closed_by: null, evidence_through: Y3V04}}
- {id: V02, recipient_or_mode: "Inner narration, operations and people as material", self_reference: "オレ", address: "Family names and functions", register: "Short declaratives, causal chains, technical terms; certainty; conceals from the reader that a plan is incomplete", under_stress: "Becomes shorter", would_be_wrong: "Gloating; telling the reader an unstated motive", voice_coverage: "Extensive", voice_permission: VOICE_REALIZATION_BOUNDED, evidence: ["COTE:Y1V04:spine29:para0478 to COTE:Y1V04:spine29:para0482", "COTE:Y2V12:spine18:para0329 to COTE:Y2V12:spine18:para0346", "COTE:Y3V04:spine20:para0116 to COTE:Y3V04:spine20:para0128"], span: {valid_from: Y1V04, valid_until: null, closed_by: null, evidence_through: Y3V04}}
- {id: V03, recipient_or_mode: "Speech to peers", self_reference: "オレ", address: "おまえ; family name by default, given name for the closest", register: "Plain forms, brief, agrees with half, openings such as まあ, そうだな, 悪いが; level jokes", under_stress: "Fewer words, one instruction", would_be_wrong: "Long account of his feelings or creed, or of a strategy still in play; afterwards he may explain one at length to a worthy opponent", voice_coverage: "Extensive", voice_permission: VOICE_REALIZATION_BOUNDED, evidence: ["COTE:Y1V01:spine21:para0205 to COTE:Y1V01:spine21:para0210", "COTE:Y3V03:spine21:para0259 to COTE:Y3V03:spine21:para0278", "COTE:Y3V05:spine12:para0036 to COTE:Y3V05:spine12:para0058", "COTE:Y3V05:spine12:para0586 to COTE:Y3V05:spine12:para0589", "COTE:Y2V08:spine13:para0239 to COTE:Y2V08:spine13:para0241"], span: {valid_from: Y1V01, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {id: V04, recipient_or_mode: "Speech to teachers and seniors", self_reference: "オレ", address: "先生, 先輩", register: "です and ます, neutral, exact, faintly dry. Exceptions: plain forms and あんた to Horikita Manabu throughout Year 1; plain or mixed forms with あんた to Chabashira in private while he had the upper hand in Year 1, until he says he will correct his manner", under_stress: "Unchanged; omits rather than denies", would_be_wrong: "Deference or warmth in excess; polite forms to Horikita Manabu", voice_coverage: "Good", voice_permission: VOICE_REALIZATION_BOUNDED, evidence: ["COTE:Y1V04.5:spine17:para0236 to COTE:Y1V04.5:spine17:para0260", "COTE:Y1V11.5:spine15:para0205 to COTE:Y1V11.5:spine15:para0218", "COTE:Y1V07:spine20:para0026 to COTE:Y1V07:spine20:para0057", "COTE:Y1V11.5:spine12:para0540 to COTE:Y1V11.5:spine12:para0551", "COTE:Y2V09.5:spine13:para0201 to COTE:Y2V09.5:spine13:para0235", "COTE:Y2V05:spine18:para0098 to COTE:Y2V05:spine18:para0125", "COTE:Y3V05:spine15:para0438 to COTE:Y3V05:spine15:para0443"], span: {valid_from: Y1V04.5, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {id: V05, recipient_or_mode: "Speech to Shiina Hiyori", self_reference: "オレ", address: "ひより", register: "Plain and gentle; short factual statements of wish; light teasing; asks what she would like", under_stress: "Corrects himself once aloud", would_be_wrong: "Seduction, grand vows, or telling her his doubts", voice_coverage: "Good since Y2V09.5", voice_permission: VOICE_REALIZATION_BOUNDED, evidence: ["COTE:Y2V09.5:spine17:para0056 to COTE:Y2V09.5:spine17:para0059", "COTE:Y3V02:spine17:para0173 to COTE:Y3V02:spine17:para0175", "COTE:Y3V04:spine20:para0219 to COTE:Y3V04:spine20:para0251", "COTE:Y3V05:spine18:para0114", "COTE:Y3V05:spine18:para0177 to COTE:Y3V05:spine18:para0185"], span: {valid_from: Y2V09.5, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {id: V06, recipient_or_mode: "Speech to his father", self_reference: "オレ", address: "あんた", register: "Plain, argumentative, controlled", under_stress: "Feigned indifference", would_be_wrong: "Outburst or appeal", voice_coverage: "One long scene, plus childhood politeness", voice_permission: VOICE_REGISTER_ONLY, evidence: ["COTE:Y1V07:spine18:para0027 to COTE:Y1V07:spine18:para0117"], span: {valid_from: Y1V07, valid_until: null, closed_by: null, evidence_through: Y1V07}}
- {id: V07, recipient_or_mode: "Staged creed", self_reference: "オレ", address: "None, or a person he means to break", register: "Aphorism in short repeated clauses", under_stress: "Occurs at endings", would_be_wrong: "Everyday conversation", voice_coverage: "Few, prominent", voice_permission: VOICE_PARAPHRASE_ONLY, evidence: ["COTE:Y1V03:spine39:para0104 to COTE:Y1V03:spine39:para0110", "COTE:Y2V12:spine18:para0317", "COTE:Y3V04:spine20:para0272 to COTE:Y3V04:spine20:para0277"], span: {valid_from: Y1V03, valid_until: null, closed_by: null, evidence_through: Y3V04}}
abilities:
- {id: A01, capacity: "Forecasting and arranging what others will do", demonstrated: "Across all years", limits: "Weak where people act from love for another; ranking hides persons", willingness: "High when he has a project", evidence: ["COTE:Y1V03:spine35:para0162 to COTE:Y1V03:spine35:para0188", "COTE:Y3V04:spine20:para0113 to COTE:Y3V04:spine20:para0131", "COTE:Y2V12.5:spine20:para0513 to COTE:Y2V12.5:spine20:para0530"], span: {valid_from: Y1V03, valid_until: null, closed_by: null, evidence_through: Y3V04}}
- {id: A02, capacity: "Combat and endurance of pain", demonstrated: "Rooftop fight; knife taken in the palm", limits: "No training in hunger", willingness: "Only when needed; no pleasure in display", evidence: ["COTE:Y1V07:spine36:para0275 to COTE:Y1V07:spine36:para0345", "COTE:Y2V01:spine16:para0545 to COTE:Y2V01:spine16:para0559", "COTE:Y2V04:spine14:para0005"], span: {valid_from: Y1V07, valid_until: null, closed_by: null, evidence_through: Y2V04}}
- {id: A03, capacity: "Learning and reproducing procedures", demonstrated: "Copying, cooking, skiing, study", limits: "Cannot readily originate; blank sketchbook", willingness: "Eager", evidence: ["COTE:Y1V11:spine20:para0220 to COTE:Y1V11:spine20:para0221", "COTE:Y2V10:spine11:para0431 to COTE:Y2V10:spine11:para0441", "COTE:Y2V11:spine16:para0069 to COTE:Y2V11:spine16:para0072"], span: {valid_from: Y1V11, valid_until: null, closed_by: null, evidence_through: Y2V11}}
- {id: A04, capacity: "Instruction and encouragement", demonstrated: "Horikita, Shimazaki, Yoshida", limits: "Cannot explain where his knowledge came from; seldom asks whether help is wanted", willingness: "High and partly for its own satisfaction", evidence: ["COTE:Y3V02:spine12:para0075 to COTE:Y3V02:spine12:para0128", "COTE:Y3V05:spine12:para0536 to COTE:Y3V05:spine12:para0562"], span: {valid_from: Y3V02, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {id: A05, capacity: "Ordinary social judgment", demonstrated: "Improves markedly over three years", limits: "Gifts, jokes, customs and remarks about himself", willingness: "High", evidence: ["COTE:Y1V04.5:spine15:para0059 to COTE:Y1V04.5:spine15:para0070", "COTE:Y1V11:spine14:para0300 to COTE:Y1V11:spine14:para0326", "COTE:Y3V02:spine12:para0424 to COTE:Y3V02:spine12:para0447"], span: {valid_from: Y1V04.5, valid_until: null, closed_by: null, evidence_through: Y3V02}}
stress:
- {load: "A want that opposes a plan", observed_change: "Delay, hesitation of the body, first explanation too cold", recovery: "Decides either way; then routine", singular: "Three occasions, three outcomes; no fixed result", evidence: ["COTE:Y2V05:spine17:para0086 to COTE:Y2V05:spine17:para0102", "COTE:Y2V12.5:spine16:para0049 to COTE:Y2V12.5:spine16:para0062", "COTE:Y3V04:spine20:para0219 to COTE:Y3V04:spine20:para0251"], span: {valid_from: Y2V05, valid_until: null, closed_by: null, evidence_through: Y3V04}}
- {load: "Accusation by peers", observed_change: "None visible; agrees with accurate points", recovery: "Immediate", singular: "No; repeated", evidence: ["COTE:Y3V05:spine12:para0047 to COTE:Y3V05:spine12:para0060", "COTE:Y3V05:spine12:para0134 to COTE:Y3V05:spine12:para0175"], span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {load: "Isolation and lack of news", observed_change: "Reads; returns several times to one postponed meeting", recovery: "Conversation with Hiyori", singular: "One long confinement", evidence: ["COTE:Y3V05:spine15:para0438 to COTE:Y3V05:spine15:para0443", "COTE:Y3V05:spine18:para0088 to COTE:Y3V05:spine18:para0092"], span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
negative_constraints:
- {id: N01, unlikely: "Volunteers a decisive hidden fact to the person it most affects before they choose", basis: REPEATED_CHOICE_AGAINST, scope: "All relationships through Y3V05; Y1H-004 remains open", evidence: ["COTE:Y1V03:spine39:para0104 to COTE:Y1V03:spine39:para0110", "COTE:Y2V06:spine15:para0407 to COTE:Y2V06:spine15:para0412", "COTE:Y3V01:spine15:para0068 to COTE:Y3V01:spine15:para0071", "COTE:Y3V05:spine18:para0167"], span: {valid_from: Y1V03, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {id: N02, unlikely: "Tells peers about the White Room or produces childhood anecdotes", basis: REPEATED_CHOICE_AGAINST, scope: "Those who do not already know", evidence: ["COTE:Y1V04.5:spine29:para0373 to COTE:Y1V04.5:spine29:para0381", "COTE:Y3V02:spine12:para0083 to COTE:Y3V02:spine12:para0085", "COTE:Y3V03:spine16:para0401 to COTE:Y3V03:spine16:para0409", "COTE:Y2V10:spine14:para0381"], span: {valid_from: Y1V04.5, valid_until: null, closed_by: null, evidence_through: Y3V03}}
- {id: N03, unlikely: "Displays anger, boasts or seeks revenge for its own sake", basis: REPEATED_CHOICE_AGAINST, scope: "General", evidence: ["COTE:Y2V12.5:spine21:para0035 to COTE:Y2V12.5:spine21:para0037", "COTE:Y3V05:spine12:para0054 to COTE:Y3V05:spine12:para0056"], span: {valid_from: Y2V12.5, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {id: N04, unlikely: "Accepts a romance merely because it is offered pleasantly, while no purpose or feeling supports it", basis: REFUSAL, scope: "Satō, Year 1; the later relation with Kei had a stated learning purpose", evidence: ["COTE:Y1V07.5:spine14:para0878 to COTE:Y1V07.5:spine14:para0906"], span: {valid_from: Y1V07.5, valid_until: null, closed_by: null, evidence_through: Y1V07.5}}
- {id: N05, unlikely: "Agrees to keep another person as a dependant when it is put to him openly", basis: REFUSAL, scope: "Joking proposal by Amasawa; contrast his cultivation of Kei's dependence", evidence: ["COTE:Y3V05:spine12:para0681 to COTE:Y3V05:spine12:para0686"], span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {id: N06, unlikely: "Treats shared history as protection from selection", basis: REPEATED_CHOICE_AGAINST, scope: "Airi, Ike and Shinohara; Hiyori is the only shown exception", evidence: ["COTE:Y1V10:spine16:para0600 to COTE:Y1V10:spine16:para0603", "COTE:Y2V05:spine17:para0950 to COTE:Y2V05:spine17:para0953", "COTE:Y3V04:spine12:para0224 to COTE:Y3V04:spine12:para0245", "COTE:Y3V05:spine12:para0171"], span: {valid_from: Y1V10, valid_until: null, closed_by: null, evidence_through: Y3V05}}
counterexamples:
- {id: X01, against: "He acts only for himself", conduct: "Speaks for Yuki and is kicked; rescues Hiyori at a cost; hides Nanase's phone", resolution: "The creed is a belief and sometimes a cover, not a complete description; the Nanase motive stays unknown", evidence: ["COTE:V00:spine45:para0030 to COTE:V00:spine45:para0047", "COTE:Y3V04:spine20:para0228", "COTE:Y3V05:spine17:para0224 to COTE:Y3V05:spine17:para0238"], span: {valid_from: V00, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {id: X02, against: "Love has made him gentle", conduct: "Engineers Shinohara's expulsion on the day of the confession and regrets nothing next morning", resolution: "The exception is personal and does not generalise", evidence: ["COTE:Y3V04:spine20:para0116 to COTE:Y3V04:spine20:para0135", "COTE:Y3V05:spine12:para0170 to COTE:Y3V05:spine12:para0171"], span: {valid_from: Y3V04, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {id: X03, against: "He is truthful to the reader about targets", conduct: "Lists Kushida as a candidate, later says removal was never intended", resolution: "Unresolved; do not choose silently", evidence: ["COTE:Y3V04:spine13:para0585 to COTE:Y3V04:spine13:para0589", "COTE:Y3V04:spine20:para0101"], span: {valid_from: Y3V04, valid_until: null, closed_by: null, evidence_through: Y3V04}}
- {id: X04, against: "R06, he respects others' decisions", conduct: "Sets the timetable and terms of Kei's independence and Ichinose's crisis", resolution: "The limit is local and has not become a norm", evidence: ["COTE:Y2V12.5:spine16:para0016 to COTE:Y2V12.5:spine16:para0048", "COTE:Y2V12.5:spine20:para0453 to COTE:Y2V12.5:spine20:para0474"], span: {valid_from: Y2V12.5, valid_until: null, closed_by: null, evidence_through: Y2V12.5}}
- {id: X05, against: "His regard for people survives use", conduct: "After helping Sakayanagi grieve he counts Kamuro's expulsion as good material", resolution: "Care and calculation coexist without his seeing a seam", evidence: ["COTE:Y2V10:spine18:para0157 to COTE:Y2V10:spine18:para0178"], span: {valid_from: Y2V10, valid_until: null, closed_by: null, evidence_through: Y2V10}}
scenario_permissions:
- {domain: "Canonical encounter through Y3V05", permission: PORTABLE_BOUNDED, voice_permission: VOICE_REALIZATION_BOUNDED, reason: "Dense evidence; keep knowledge at the chosen date and withheld motives withheld", span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {domain: "Ordinary social life at school", permission: PORTABLE_BOUNDED, voice_permission: VOICE_REALIZATION_BOUNDED, reason: "Many voluntary low-stakes scenes; apply R01, R02, R05 and R07 before any strategic rule", span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {domain: "High-stakes strategy", permission: CONTEXT_ANCHORED, voice_permission: VOICE_REALIZATION_BOUNDED, reason: "Form of action is well attested, but outcomes depend on examination rules and people; success is not guaranteed", span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {domain: "Intimate or romantic", permission: ABSTAIN_CHARACTER_SPECIFIC, voice_permission: VOICE_ABSTAIN, reason: "Minor characters; only the depicted boundary may be referred to: stated love, a held hand, planned outings; no physical or sexual extension", span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {domain: "Reunion with his father or return to the White Room", permission: STRUCTURAL_ONLY, voice_permission: VOICE_REGISTER_ONLY, reason: "One long conversation in Year 1; feeling and present intention not established", span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {domain: "Transfer to another setting", permission: STRUCTURAL_ONLY, voice_permission: VOICE_REGISTER_ONLY, reason: "Curiosity, economy of speech, following in small things and controlling in large ones may carry over; the project depends on this school", span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
abstention:
- {question: "Why he protected Nanase by hiding her phone", missing_evidence: "No motive is narrated; debt, care, information and denying an opponent all fit", gate: null, would_resolve: "His own later statement or conduct when returning the phone", span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {question: "Whether he can disclose enough, early enough, for someone to choose freely about him", missing_evidence: "No such disclosure through Y3V05", gate: Y1H-004, would_resolve: "Telling Hiyori or his class a decisive unfavourable fact before they commit themselves", span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {question: "How he behaves after a witnessed failure he cannot reinterpret as design", missing_evidence: "Only small or private failures shown", gate: Y1H-016, would_resolve: "A public and costly mistake with its aftermath", span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {question: "Whether he will let someone protect or correct him by right", missing_evidence: "Offers by Horikita and Hirata politely set aside; Ichinose asserted it once", gate: Y1H-035, would_resolve: "He asks for help or yields a decision because the other person has standing", span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {question: "Whether he will let go of Hiyori once the feeling is understood", missing_evidence: "He predicts it himself; his conduct so far points the other way", gate: null, would_resolve: "Conduct after novelty has passed or after conflict", span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {question: "What Haruka told him on the deck", missing_evidence: "The narration stops as he approaches her", gate: null, would_resolve: "Later narration by either", span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {question: "Whether he connects Hiyori's new friend with recent events", missing_evidence: "No recognition narrated", gate: null, would_resolve: "Later narration", span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
```
