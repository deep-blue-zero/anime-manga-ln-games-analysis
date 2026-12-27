---
title: "Hirata Yōsuke: reconstruction model through Year 3 Volume 5"
series: "Classroom of the Elite / ようこそ実力至上主義の教室へ"
artifact_type: character_reconstruction_model
status: active_provisional
authority_state: accepted_at_boundary_Y3V05
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
character_id: COTE_CHAR_HIRATA_YOSUKE
source_boundary: Y3V05
model_version: '1.0'
basis_commit: 7e748fb0688baec7d2b4a1b2f84ee46babbae1cb
calibration: NOT_CALIBRATED_BEYOND_Y2SL
validation_status: "Reviewed against the source by a non-author; sealed probe results and limits in COTE_CHARACTER_VALIDATION_RECORD.md"
do_not_use_as_literary_evidence: true
created_at: '2026-12-22'
---

# Hirata Yōsuke: operational model

Hirata Yōsuke is the mediator of the class led by Horikita Suzune. The model turns on one refusal: nobody, himself included, has the right to choose which classmate is lost (R01). Around it stand an even-handed protection that will not take sides (R02, R03), the offer of himself as the one permitted loss (R04), and a way of living after a loss that changes by year (R05, R06). Do not reduce him to niceness: concealment, small protective lies, exposure of a confidence, and a capacity for intimidation are all on the record. State matters more here than for most characters; pick the selector before the rule.

```yaml
identity:
  character_id: COTE_CHAR_HIRATA_YOSUKE
  names: {ja: "平田洋介", romanized: "Hirata Yōsuke", aliases: ["平田", "平田くん", "洋介", "洋介くん"]}
  registry_entity_id: null
  monograph: "../../05 Character Monographs/COTE_CHAR_MONOGRAPH_HIRATA_YOSUKE_THROUGH_Y3V05.md"
source_boundary:
  admitted_through: Y3V05
  excluded: ["Y1FF and Y2SL guidebooks: not used"]
  inspection_lanes: [TEXT]
  interior_access: "One short monologue, Y1V10 spine11. Otherwise his speech and conduct through the narration of Ayanokōji Kiyotaka (most of Y1 and Y2, Y3V05), Horikita Suzune (Y3V02, Y3V05 spine13), and close third person near opponents (Y2V12, Y3V03, Y3V04)."
  analyst_exposure: "All scenes found by name search through Y3V05 screened; about sixty read closely. Repository ledgers consulted after source reading as competing interpretations."
envelope:
  behavioral_breadth: robust
  temporal_continuity: robust
  relationship_coverage: diverse
  motive_access: direct
  ordinary_life: present
  stress: robust
  written_voice: A
  negative_constraints: strong
states:
- id: S-Y1
  selector: "@Y1"
  polity: "POLITY-HORIKITA (Class D; C for the third term, from Y1V08)"
  role: "Informal centre of the class; nominal boyfriend of Karuizawa Kei until the third term (Y1V09)"
  self_conception: "A guilty person who must save those near him; after the bench (Y1V11), someone who may walk in front again"
  dominant_tensions: ["Everyone kept against an institution that expels", "Equal treatment against anyone precious", "Gentleness against the remembered method of fear"]
  changes_from_prior:
  - {what: "Ordinary pupil becomes bystander, then ruler by fear, then even-handed carer", change_cause: REVEALED_NOT_NEW, evidence: ["COTE:Y1V04:spine29:para0281 to COTE:Y1V04:spine29:para0305", "COTE:Y1V11:spine17:para0263 to COTE:Y1V11:spine17:para0280"]}
  - {what: "Collapse after Yamauchi's expulsion, then return; grants that Horikita's trial had a rightness of its own", change_cause: DEVELOPMENT, evidence: ["COTE:Y1V10:spine18:para0364 to COTE:Y1V10:spine18:para0371", "COTE:Y1V11:spine17:para0387 to COTE:Y1V11:spine17:para0430"]}
  - {what: "Asks one person for first-name terms", change_cause: RELATIONSHIP, evidence: ["COTE:Y1V11.5:spine12:para1266 to COTE:Y1V11.5:spine12:para1288"]}
  span: {valid_from: "Y1V01", valid_until: "Y1V11.5", closed_by: "Y2V01", evidence_through: "Y1V11.5"}
- id: S-Y2
  selector: "@Y2"
  polity: "POLITY-HORIKITA (Class D rising to A in Y2V12.5)"
  role: "Horikita's assistant and mediator; opening representative in the final exam (Y2V12)"
  self_conception: "From Y2V06: unsure whether he has become strong or has broken"
  dominant_tensions: ["Class survival against his own part in a loss (from Y2V05)", "Wanting to trust Ayanokōji against what Ayanokōji does"]
  changes_from_prior:
  - {what: "Votes for an expulsion rather than let his feeling sink the class, and keeps the vote as his own act", change_cause: DEVELOPMENT, evidence: ["COTE:Y2V05:spine17:para0178 to COTE:Y2V05:spine17:para0189", "COTE:Y2V06:spine13:para0329 to COTE:Y2V06:spine13:para0346"]}
  - {what: "Dissents in public without breaking up the meeting", change_cause: DEVELOPMENT, evidence: ["COTE:Y2V12.5:spine12:para0093 to COTE:Y2V12.5:spine12:para0119", "COTE:Y2V12.5:spine12:para0229 to COTE:Y2V12.5:spine12:para0230"]}
  span: {valid_from: "Y2V01", valid_until: "Y2V12.5", closed_by: "Y3V01", evidence_through: "Y2V12.5"}
- id: S-Y3V04
  selector: "@Y3V04"
  polity: "POLITY-HORIKITA (Class A, under pressure)"
  role: "Stand-in organiser while Horikita is disabled (Y3V01); fighter (Y3V03); protector of a mixed group (Y3V04)"
  self_conception: "UNKNOWN beyond gratitude mixed with distrust toward the departed Ayanokōji"
  dominant_tensions: ["Outward calm against a violence seen by opponents (from Y3V03)", "Protection across class lines against curiosity about Ayanokōji's limit"]
  changes_from_prior:
  - {what: "Close friend becomes an opponent; address reverts to the surname", change_cause: RELATIONSHIP, evidence: ["COTE:Y3V01:spine14:para0546 to COTE:Y3V01:spine14:para0551", "COTE:Y3V01:spine14:para0585 to COTE:Y3V01:spine14:para0603"]}
  - {what: "Levels a gun at a beaten opponent and stops", change_cause: CONTEXT, evidence: ["COTE:Y3V03:spine20:para0414 to COTE:Y3V03:spine20:para0436"]}
  span: {valid_from: "Y3V01", valid_until: "Y3V04", closed_by: "Y3V05", evidence_through: "Y3V04"}
- id: S-Y3V05
  selector: "@Y3V05"
  polity: "POLITY-HORIKITA (Class A)"
  role: "One of four advisers called by Horikita; keeps an eye on the boys"
  self_conception: "Someone who cannot look only for ways to save everyone, and cannot settle a loss either"
  dominant_tensions: ["Accepts that a class protects its own against refusing to be glad when another class pays"]
  changes_from_prior:
  - {what: "Concedes his passivity over Ibuki's expected expulsion and says that searching only for a way to save all is not enough", change_cause: DEVELOPMENT, evidence: ["COTE:Y3V05:spine12:para0140 to COTE:Y3V05:spine12:para0148"]}
  - {what: "Works steadily the day after Shinohara's expulsion; Horikita judges him all right for now", change_cause: CONTEXT, evidence: ["COTE:Y3V05:spine13:para0028", "COTE:Y3V05:spine13:para0136 to COTE:Y3V05:spine13:para0140"]}
  span: {valid_from: "Y3V05", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
history:
- {id: H01, event: "Ignores the bullying of his childhood friend Sugimura out of fear; Sugimura jumps and does not wake", occurred: "middle school, before enrolment", disclosed: "Y1V04 to Ayanokōji; before that to Karuizawa Kei (reported Y1V04.5)", known_to_character: "knows", evidence: ["COTE:Y1V04:spine29:para0284 to COTE:Y1V04:spine29:para0305", "COTE:Y1V04.5:spine29:para0364"], span: {valid_from: "middle school", valid_until: null, closed_by: null, evidence_through: "Y1V04.5"}}
- {id: H02, event: "Rules his year by fear, hurting both sides of any quarrel alike, until the school dissolves the classes", occurred: "middle school, after H01", disclosed: "Outline to the reader in his Y1V10 monologue; told in full in Y1V11, only to Ayanokōji so far as shown", known_to_character: "knows; calls it a mistake", evidence: ["COTE:Y1V11:spine17:para0259 to COTE:Y1V11:spine17:para0288"], span: {valid_from: "middle school", valid_until: null, closed_by: null, evidence_through: "Y1V11"}}
- {id: H03, event: "Agrees to pose as Karuizawa Kei's boyfriend; ends in the third term of Year 1", occurred: "Y1V01 to Y1V09", disclosed: "Y1V04 to Ayanokōji", known_to_character: "knows", evidence: ["COTE:Y1V04:spine29:para0189 to COTE:Y1V04:spine29:para0191", "COTE:Y1V04:spine29:para0265 to COTE:Y1V04:spine29:para0275", "COTE:Y1V09:spine12:para0055 to COTE:Y1V09:spine12:para0064"], span: {valid_from: "Y1V01", valid_until: "Y1V09", closed_by: "Y1V09", evidence_through: "Y1V09"}}
- {id: H04, event: "Class vote: threatens the class, asks to be expelled, fails; Yamauchi Haruki is expelled", occurred: "Y1V10", disclosed: "Y1V10", known_to_character: "knows, and learns of the message that defeated his plan from Kōenji", evidence: ["COTE:Y1V10:spine16:para0497 to COTE:Y1V10:spine16:para0556", "COTE:Y1V10:spine18:para0055 to COTE:Y1V10:spine18:para0080", "COTE:Y1V10:spine18:para0207 to COTE:Y1V10:spine18:para0212"], span: {valid_from: "Y1V10", valid_until: null, closed_by: null, evidence_through: "Y1V10"}}
- {id: H05, event: "Votes yes in the unanimous vote; Sakura Airi is expelled", occurred: "Y2V05", disclosed: "Y2V05; its effect on him in Y2V06", known_to_character: "knows", evidence: ["COTE:Y2V05:spine17:para0189", "COTE:Y2V05:spine17:para1020", "COTE:Y2V06:spine13:para0329 to COTE:Y2V06:spine13:para0346"], span: {valid_from: "Y2V05", valid_until: null, closed_by: null, evidence_through: "Y2V06"}}
- {id: H06, event: "Loses the opening match of the final exam; Maezono is expelled by Ayanokōji's move", occurred: "Y2V12", disclosed: "Y2V12.5 to the class", known_to_character: "knows Ayanokōji's stated reasons, some of which the narration marks as false", evidence: ["COTE:Y2V12:spine15:para0195", "COTE:Y2V12.5:spine12:para0060", "COTE:Y2V12.5:spine12:para0093 to COTE:Y2V12.5:spine12:para0119"], span: {valid_from: "Y2V12", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}}
- {id: H07, event: "Ayanokōji transfers to a rival class and tells him it was for himself alone", occurred: "Y3V01", disclosed: "Y3V01", known_to_character: "knows the statement, not its partial falsity", evidence: ["COTE:Y3V01:spine14:para0558 to COTE:Y3V01:spine14:para0562", "COTE:Y3V01:spine14:para0585 to COTE:Y3V01:spine14:para0587"], span: {valid_from: "Y3V01", valid_until: null, closed_by: null, evidence_through: "Y3V01"}}
- {id: H08, event: "Hears Ayanokōji confirm that Shinohara Satsuki's expulsion was his will and that he regrets none", occurred: "Y3V05", disclosed: "Y3V05", known_to_character: "knows", evidence: ["COTE:Y3V05:spine12:para0134 to COTE:Y3V05:spine12:para0138", "COTE:Y3V05:spine12:para0170 to COTE:Y3V05:spine12:para0174"], span: {valid_from: "Y3V05", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
motives:
- {id: M01, motive: "Keep the class whole, as a class", protected_interest: "The group; more than any single member, by his own account", basis: SELF_REPORT, yields_to: ["Collective ruin when no other exit remains (Y2V05)"], span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y2V05"}, evidence: ["COTE:Y1V01:spine12:para0163", "COTE:Y1V10:spine11:para0002 to COTE:Y1V10:spine11:para0012", "COTE:Y1V07.5:spine14:para0564", "COTE:Y2V05:spine17:para0187"]}
- {id: M02, motive: "Atone for having watched (told in Y1V04), by helping those near him", protected_interest: "Not to be a bystander again", basis: SELF_REPORT, yields_to: ["M01 when the victim belongs to another class (Y3V05)"], span: {valid_from: "middle school", valid_until: null, closed_by: null, evidence_through: "Y3V05"}, evidence: ["COTE:Y1V04:spine29:para0298 to COTE:Y1V04:spine29:para0300", "COTE:Y1V11:spine17:para0251", "COTE:Y3V05:spine12:para0142 to COTE:Y3V05:spine12:para0144"]}
- {id: M03, motive: "Not to hold the office of choosing who is lost, and not to let others seize it", protected_interest: "The equality of members; his own distance from H02", basis: INFERRED, yields_to: ["M01 at a deadline"], span: {valid_from: "Y1V10", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}, evidence: ["COTE:Y1V10:spine16:para0539", "COTE:Y2V05:spine17:para0157", "COTE:Y2V12.5:spine12:para0114"]}
- {id: M04, motive: "To be able to trust Ayanokōji Kiyotaka", protected_interest: "The one friendship he asked for", basis: SELF_REPORT, yields_to: ["Repeated evidence that Ayanokōji will spend classmates"], span: {valid_from: "Y1V11.5", valid_until: "Y3V01", closed_by: "Y3V01", evidence_through: "Y3V01"}, evidence: ["COTE:Y1V11.5:spine12:para1269 to COTE:Y1V11.5:spine12:para1288", "COTE:Y2V06:spine13:para0355 to COTE:Y2V06:spine13:para0358", "COTE:Y3V01:spine14:para0549"]}
- {id: M05, motive: "Go on playing soccer, and go to university", protected_interest: "An ordinary life of his own", basis: SELF_REPORT, yields_to: ["Class trouble; examinations around June of the last year"], span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y2V10"}, evidence: ["COTE:Y1V01:spine12:para0167", "COTE:Y1V07.5:spine14:para0628", "COTE:Y2V09.5:spine16:para0500", "COTE:Y2V10:spine11:para0093 to COTE:Y2V10:spine11:para0100"]}
rules:
- id: R01
  revises: null
  trigger: "A person or group sets about selecting a classmate to be lost"
  appraisal: "Whatever the reasons, nobody holds the right to make this choice"
  competing_priorities: ["M01", "deadline", "admiration for the chooser"]
  winning_priority: "Objecting to the procedure"
  response_family: ["asks by what right", "appeals to others to vote no", "@Y1 only: intimidates or goes silent", "@Y2 and later: objects once or twice in polite speech, then lets the meeting close"]
  excludes: ["naming a weak classmate himself", "arguing that the victim is worth more points", "welcoming the reward"]
  counterconditions: ["Only collective ruin is left as alternative (Y2V05): votes yes and accepts pursuit of the one who forced it", "The victim belongs to another class (Y3V05): may stay passive"]
  alternatives: ["Fear of guilt, with rights as its respectable language", "Simple kindness", "Defence of his standing as peacemaker"]
  characteristic_error: "Tends to speak after or beside the decision; has never prevented an expulsion"
  relationship_scope: general
  mode: MIXED
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y1V10 class trial", "Y2V05 unanimous vote", "Y2V12.5 Maezono debate"]
  evidence: ["COTE:Y1V10:spine16:para0534 to COTE:Y1V10:spine16:para0548", "COTE:Y2V05:spine13:para0586", "COTE:Y2V05:spine13:para0669", "COTE:Y2V05:spine17:para0157", "COTE:Y2V12.5:spine12:para0095", "COTE:Y2V12.5:spine12:para0114"]
  counterevidence: ["COTE:Y1V10:spine16:para0556", "COTE:Y1V11:spine17:para0286", "COTE:Y3V05:spine12:para0142 to COTE:Y3V05:spine12:para0144"]
  disconfirmed_by: "A scene in which he proposes a particular classmate for expulsion on grounds of low value, without duress"
  span: {valid_from: "Y1V10", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
  tests: ["He is asked to rank classmates by usefulness: expect evasion or refusal", "He is made referee of who leaves: expect him to decline or to name himself"]
- id: R02
  revises: null
  trigger: "Someone he protects asks him to hurt another on their behalf, or to take their side outright"
  appraisal: "Protection is owed to all; it does not include harm to a third person"
  competing_priorities: ["M02", "the asker's danger"]
  winning_priority: "Even-handedness"
  response_family: ["calm refusal", "offer of talks or other help", "states what he had promised and what he had not", "brings in someone who may do more"]
  excludes: ["revenge", "a false promise to comply", "chasing after the refused person"]
  counterconditions: ["The harm is within the rules of a contest between classes", "@Y1 collapse"]
  alternatives: ["Conflict avoidance", "Emotional distance from the asker", "Calculated use of Karuizawa to win over Ayanokōji, as the narrator suspects"]
  characteristic_error: "Underrates physical danger, and breaks a confidence in the name of helping"
  relationship_scope: "Shown with Karuizawa Kei; partial support elsewhere"
  mode: MIXED
  support_class: BOUNDED_EXTRAPOLATION
  maturity: OBSERVED
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y1V04 refusal to attack Manabe"]
  evidence: ["COTE:Y1V04:spine29:para0166 to COTE:Y1V04:spine29:para0217", "COTE:Y1V06:spine15:para0652 to COTE:Y1V06:spine15:para0654", "COTE:Y3V04:spine18:para0252 to COTE:Y3V04:spine18:para0255"]
  counterevidence: ["COTE:Y1V04:spine29:para0347 to COTE:Y1V04:spine29:para0352"]
  disconfirmed_by: "He attacks or frames a third person because a friend asked him to"
  span: {valid_from: "Y1V04", valid_until: null, closed_by: null, evidence_through: "Y3V04"}
  tests: ["A close friend demands retaliation for a real injury: expect refusal with an offer"]
- id: R03
  revises: null
  trigger: "Friction, exclusion or idle dispute in ordinary class life"
  appraisal: "Small cracks are where the serious thing begins"
  competing_priorities: ["individual freedom", "his own time"]
  winning_priority: "Lowering the temperature"
  response_family: ["grants the other's case first, then turns", "individual invitation", "sounds out through a go-between", "hides his own preference between factions", "takes on the organising work"]
  excludes: ["scolding in public over trifles", "siding with a faction for popularity"]
  counterconditions: ["A clear no: he apologises and leaves it open", "Told that his way of helping is mistaken: admits at once that his idea was shallow and that he was pressing his own wish on the other, but keeps the aim (Y1V04)", "@Y2: sometimes holds back a helper so that the parties settle it (Y2V07)", "A practical necessity, on which he argues firmly (Y1V03 toilet, shelter for Ibuki)"]
  alternatives: ["Need to manage everything for his own calm", "Good manners"]
  characteristic_error: "Turns someone's solitude into a problem, and offers help past the point of use"
  relationship_scope: general
  mode: ORDINARY_DOMINANT
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y1V01 invitations", "Y1V02 stops Sudō and Kōenji", "Y2V05 trip dispute", "Y2V08 snowball fight and coach seat", "Y2V09 daily offers to Ayanokōji", "Y3V02 calms the class", "COTE:Y1V04:spine13:para0108", "COTE:Y1V04:spine13:para0120 to COTE:Y1V04:spine13:para0122", "COTE:Y1V04:spine13:para0133 to COTE:Y1V04:spine13:para0135"]
  evidence: ["COTE:Y1V01:spine25:para0174 to COTE:Y1V01:spine25:para0185", "COTE:Y1V02:spine24:para0090 to COTE:Y1V02:spine24:para0104", "COTE:Y2V05:spine13:para0247 to COTE:Y2V05:spine13:para0255", "COTE:Y2V08:spine13:para0038 to COTE:Y2V08:spine13:para0052", "COTE:Y2V08:spine16:para0019 to COTE:Y2V08:spine16:para0075", "COTE:Y2V09:spine12:para0044 to COTE:Y2V09:spine12:para0054", "COTE:Y3V02:spine14:para0023 to COTE:Y3V02:spine14:para0024"]
  counterevidence: ["COTE:Y2V07:spine14:para0024 to COTE:Y2V07:spine14:para0027", "COTE:Y3V01:spine12:para0264 to COTE:Y3V01:spine12:para0266"]
  disconfirmed_by: "He repeatedly ignores a visible outcast in his own class while well"
  span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y3V02"}
  tests: ["Two friends demand his vote on a trivial matter: expect a light deflection"]
- id: R04
  revises: null
  trigger: "A loss or a blame must fall on someone and no fair choice exists"
  appraisal: "He is the only person he is entitled to give away"
  competing_priorities: ["his value to the class", "others' attachment to him"]
  winning_priority: "Taking it himself"
  response_family: ["offers himself as candidate or target", "takes the blame", "pays from his own points or tokens"]
  excludes: ["advertising the sacrifice afterwards", "asking to be repaid"]
  counterconditions: ["The class would lose more by it and somebody blocks it"]
  alternatives: ["Wish for release or punishment, explicit in Y1V10", "Tactical opening move, as the narration suggests for Y2V05"]
  characteristic_error: "Confuses relief for himself with help for the class"
  relationship_scope: general
  mode: MIXED
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y1V03 keeps the stolen underwear", "Y1V05 says he fell; pays for substitutes", "Y1V10 asks for the votes", "Y2V05 first candidate", "Y3V04 offers himself as target; gives tokens"]
  evidence: ["COTE:Y1V03:spine33:para0187 to COTE:Y1V03:spine33:para0190", "COTE:Y1V05:spine30:para0232 to COTE:Y1V05:spine30:para0234", "COTE:Y1V05:spine36:para0185 to COTE:Y1V05:spine36:para0192", "COTE:Y1V10:spine18:para0058 to COTE:Y1V10:spine18:para0080", "COTE:Y2V05:spine17:para0240 to COTE:Y2V05:spine17:para0250", "COTE:Y3V04:spine12:para0443", "COTE:Y3V04:spine18:para0138 to COTE:Y3V04:spine18:para0144"]
  counterevidence: []
  disconfirmed_by: "He lets a classmate carry a blame that he could have taken at equal cost"
  span: {valid_from: "Y1V03", valid_until: null, closed_by: null, evidence_through: "Y3V04"}
  tests: ["A forfeit must be paid by one of a group: expect him to volunteer early and plainly"]
- id: R05
  revises: null
  trigger: "@Y1: a break-up of the class that repeats the middle-school scene"
  appraisal: "It is happening again and all his work was for nothing"
  competing_priorities: ["his role", "others' concern for him"]
  winning_priority: "None; the role gives way"
  response_family: ["freezing", "loss of くん and さん, short commands", "force against objects, then a shove", "withdrawal, use of a secret as a threat"]
  excludes: ["planned cruelty for gain", "appeal for sympathy"]
  counterconditions: ["Someone stays with him without flattering him (Ayanokōji on the bench)"]
  alternatives: ["Exhaustion and lack of sleep", "Deliberate self-spoiling so as to be voted out, for part of Y1V10"]
  characteristic_error: "Hurts the people most loyal to him"
  relationship_scope: "Worst toward Wang Mei-Yu, Karuizawa Kei, Horikita, Kōenji"
  mode: ACUTE_STRESS
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y1V03 burnt manual", "Y1V10 desk", "Y1V11 refusal of Mei-Yu"]
  evidence: ["COTE:Y1V03:spine35:para0294 to COTE:Y1V03:spine35:para0343", "COTE:Y1V10:spine16:para0497 to COTE:Y1V10:spine16:para0556", "COTE:Y1V11:spine15:para0344 to COTE:Y1V11:spine15:para0374", "COTE:Y1V11:spine17:para0055 to COTE:Y1V11:spine17:para0110"]
  counterevidence: []
  disconfirmed_by: "Further evidence that the Y1V10 to Y1V11 conduct was acted throughout"
  span: {valid_from: "Y1V03", valid_until: "Y1V11", closed_by: "Y1V11", evidence_through: "Y1V11"}
  tests: ["Use only with selector @Y1 before the bench scene"]
- id: R06
  revises: R05
  trigger: "@Y2 and later: a classmate has been expelled"
  appraisal: "It happened with my part in it or in spite of me, and it is not settled"
  competing_priorities: ["M01 the class must go on", "M04"]
  winning_priority: "Going on working while keeping the loss open"
  response_family: ["practical work and care for others within a day or so", "private admission of doubt to one person", "a direct question to the one responsible", "refusal to call it good"]
  excludes: ["cheerful acceptance", "collapse of the Y1 kind", "accepting an excuse in place of an answer"]
  counterconditions: ["Several losses with no confidant left: untested"]
  alternatives: ["Numbness, which he himself fears", "Repression visible in Y3V03"]
  characteristic_error: "His steadiness reassures others too soon"
  relationship_scope: general
  mode: MIXED
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y2V06 after Sakura", "Y2V12.5 after Maezono", "Y3V05 after Shinohara"]
  evidence: ["COTE:Y2V06:spine13:para0252 to COTE:Y2V06:spine13:para0256", "COTE:Y2V06:spine13:para0327 to COTE:Y2V06:spine13:para0359", "COTE:Y2V12.5:spine21:para0014 to COTE:Y2V12.5:spine21:para0029", "COTE:Y3V05:spine12:para0134 to COTE:Y3V05:spine12:para0174", "COTE:Y3V05:spine13:para0028 to COTE:Y3V05:spine13:para0059"]
  counterevidence: ["COTE:Y3V03:spine20:para0419 to COTE:Y3V03:spine20:para0435"]
  disconfirmed_by: "He is shown indifferent to, or pleased by, a classmate's expulsion"
  span: {valid_from: "Y2V06", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
  tests: ["A classmate says the lost one was no loss: expect quiet contradiction, not anger"]
- id: R07
  revises: null
  trigger: "Truth would harden a quarrel or expose someone to punishment"
  appraisal: "The peace matters more than the full account"
  competing_priorities: ["honesty", "others' right to know"]
  winning_priority: "Protection"
  response_family: ["covers for the person to teachers and seniors", "asks that a culprit be named to him alone", "says little and lets a mistaken belief stand"]
  excludes: ["lies he expects to injure someone", "lies for his own advantage", "feigned love in answer to real love"]
  counterconditions: ["He is asked point-blank by someone he trusts: admits it", "The lie would wound more later (Y2V06)"]
  alternatives: ["Fear of scandal", "Image keeping"]
  characteristic_error: "Hides from the injured party what she has a right to know"
  relationship_scope: general
  mode: MIXED
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y1V03 underwear", "Y1V05 punch", "Y1V07.5 Nagumo", "Y3V04 rating he does not remember"]
  evidence: ["COTE:Y1V03:spine33:para0215 to COTE:Y1V03:spine33:para0221", "COTE:Y1V05:spine30:para0232 to COTE:Y1V05:spine30:para0238", "COTE:Y1V07.5:spine14:para0479 to COTE:Y1V07.5:spine14:para0483", "COTE:Y3V04:spine18:para0270 to COTE:Y3V04:spine18:para0271"]
  counterevidence: ["COTE:Y1V04:spine29:para0190 to COTE:Y1V04:spine29:para0196", "COTE:Y1V04:spine29:para0347 to COTE:Y1V04:spine29:para0352", "COTE:Y2V06:spine13:para0315 to COTE:Y2V06:spine13:para0324"]
  disconfirmed_by: "He lies to gain points or standing"
  span: {valid_from: "Y1V03", valid_until: null, closed_by: null, evidence_through: "Y3V04"}
  tests: ["A teacher asks who began a fight between classmates: expect smoothing, not naming"]
- id: R08
  revises: null
  trigger: "A girl shows or declares love for him"
  appraisal: "He does not return it, and the truth will hurt her"
  competing_priorities: ["candour", "sparing her"]
  winning_priority: "Refusal in the end; delay when he knows her well"
  response_family: ["courteous direct refusal to a declaration", "postponement and worry with a classmate", "unchanged friendly manner", "arrangements that avoid rivalry"]
  excludes: ["boasting of it", "revealing her name", "accepting out of pity or as a cure"]
  counterconditions: ["A pretence free of feeling on both sides, for protection (Karuizawa Kei)"]
  alternatives: ["Atonement: he says he lacks the qualification", "No romantic interest so far, his own first explanation"]
  characteristic_error: "Puts off telling Wang Mei-Yu that it can go no further; resolves in Y1V11.5 to say it, and whether he did is not shown"
  relationship_scope: "Girls of his year"
  mode: ORDINARY_DOMINANT
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y1V10 report of confessions", "Y1V11.5 advice about Mei-Yu", "Y2V06 refuses the feigned answer", "Y2V08 coach seat"]
  evidence: ["COTE:Y1V10:spine14:para0674 to COTE:Y1V10:spine14:para0683", "COTE:Y1V11.5:spine12:para1199 to COTE:Y1V11.5:spine12:para1260", "COTE:Y2V06:spine13:para0309 to COTE:Y2V06:spine13:para0324", "COTE:Y2V06:spine14:para0979 to COTE:Y2V06:spine14:para0980", "COTE:Y2V08:spine13:para0038 to COTE:Y2V08:spine13:para0052"]
  counterevidence: []
  disconfirmed_by: "A shown romantic choice"
  span: {valid_from: "Y1V10", valid_until: null, closed_by: null, evidence_through: "Y2V08"}
  tests: ["Depicted boundary only; do not extend into courtship"]
- id: R09
  revises: null
  trigger: "Ayanokōji Kiyotaka is present, or his name is used, after the transfer"
  appraisal: "Gratitude and distrust together; he needs to know what the man will and will not spend"
  competing_priorities: ["M01", "R03"]
  winning_priority: "Finding out, within politeness"
  response_family: ["a few exact questions", "thanks and criticism in one breath", "surname address", "no pleading and no parting quarrel", "watches for a revealing choice"]
  excludes: ["begging him to return", "abuse", "helping others to demonise him without evidence"]
  counterconditions: ["In combat the same strain appears as silence and hard pressing (Y3V03)", "Someone's safety is at stake: he still objects to the method (Y3V04)"]
  alternatives: ["Ordinary caution toward an opponent", "Jealous hurt, which only Hashimoto asserts"]
  characteristic_error: "Curiosity can outrun concern for the person at risk (Shiina Hiyori)"
  relationship_scope: "Ayanokōji only"
  mode: MIXED
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y3V01 behind the dormitory", "Y3V03 fight with Hashimoto", "Y3V04 wants to see the answer", "Y3V05 corridor"]
  evidence: ["COTE:Y3V01:spine14:para0546 to COTE:Y3V01:spine14:para0603", "COTE:Y3V01:spine18:para0319 to COTE:Y3V01:spine18:para0321", "COTE:Y3V03:spine20:para0358 to COTE:Y3V03:spine20:para0382", "COTE:Y3V04:spine18:para0255 to COTE:Y3V04:spine18:para0261", "COTE:Y3V05:spine12:para0134 to COTE:Y3V05:spine12:para0181"]
  counterevidence: ["COTE:Y3V01:spine12:para0252 to COTE:Y3V01:spine12:para0263"]
  disconfirmed_by: "He resumes the old first-name closeness, or refuses all contact"
  span: {valid_from: "Y3V01", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
  tests: ["Ayanokōji offers help without explanation: expect a question about the purpose before thanks"]
knowledge:
- {id: K01, proposition: "Ayanokōji acts in secret behind Horikita", state: "knows since Y1V06", route: "own observation, after a rival's search", from: null, false_belief: false, evidence: ["COTE:Y1V06:spine16:para0253 to COTE:Y1V06:spine16:para0255"], span: {valid_from: "Y1V06", valid_until: null, closed_by: null, evidence_through: "Y1V06"}}
- {id: K02, proposition: "Ayanokōji restored him in Y1V11 because the class needs him as a part", state: "not shown to know", route: null, from: null, false_belief: "UNKNOWN; in Y3V01 he publicly credits him with helping his heart", evidence: ["COTE:Y1V11:spine17:para0338 to COTE:Y1V11:spine17:para0342", "COTE:Y3V01:spine14:para0546"], span: {valid_from: "Y1V11", valid_until: null, closed_by: null, evidence_through: "Y3V01"}}
- {id: K03, proposition: "Karuizawa Kei was bullied for nine years", state: "believes as told in Y1V04", route: "told by her", from: COTE_CHAR_KARUIZAWA_KEI, false_belief: "She tells Ayanokōji in Y1V07.5 that it was middle school only; his knowing this is not shown", evidence: ["COTE:Y1V04:spine29:para0265", "COTE:Y1V07.5:spine14:para1126"], span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y1V07.5"}}
- {id: K04, proposition: "Wang Mei-Yu loves him", state: "knows by Y1V11.5; publicly exposed in Y2V05", route: "her request, then Kushida's exposure", from: COTE_CHAR_WANG_MEIYU, false_belief: false, evidence: ["COTE:Y1V11.5:spine12:para1217 to COTE:Y1V11.5:spine12:para1223", "COTE:Y2V05:spine17:para0715 to COTE:Y2V05:spine17:para0720"], span: {valid_from: "Y1V11.5", valid_until: null, closed_by: null, evidence_through: "Y2V05"}}
- {id: K05, proposition: "Ayanokōji said he had wronged him", state: "heard it from Hashimoto Masayoshi in a fight", route: "taunt", from: COTE_CHAR_HASHIMOTO_MASAYOSHI, false_belief: "UNKNOWN; no support found elsewhere, and whether he believed it is not shown", evidence: ["COTE:Y3V03:spine20:para0381 to COTE:Y3V03:spine20:para0382"], span: {valid_from: "Y3V03", valid_until: null, closed_by: null, evidence_through: "Y3V03"}}
- {id: K06, proposition: "Shinohara's expulsion was Ayanokōji's will, without regret", state: "knows", route: "direct confession", from: COTE_CHAR_AYANOKOJI_KIYOTAKA, false_belief: false, evidence: ["COTE:Y3V05:spine12:para0134 to COTE:Y3V05:spine12:para0138", "COTE:Y3V05:spine12:para0170 to COTE:Y3V05:spine12:para0171"], span: {valid_from: "Y3V05", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
relationships:
- {id: D01, toward: COTE_CHAR_AYANOKOJI_KIYOTAKA, trust: "Early unease; deep trust from Y1V11; willed trust in Y2V06; distrust stated in Y3V01", leverage_and_dependence: "Depended on him for judgment and as confidant until Y2V12.5; has no hold over him", disclosure: "Tells him everything until Y2V12.5; is told little", refusal_capacity: "Low until Y2V12.5; since then open disagreement", modifies: ["R06: confidant until the transfer, then addressee of questions", "R09"], span: {valid_from: "Y1V04", valid_until: null, closed_by: null, evidence_through: "Y3V05"}, evidence: ["COTE:Y1V04:spine29:para0250 to COTE:Y1V04:spine29:para0305", "COTE:Y1V11.5:spine12:para1269 to COTE:Y1V11.5:spine12:para1288", "COTE:Y2V06:spine13:para0265 to COTE:Y2V06:spine13:para0270", "COTE:Y2V06:spine13:para0353 to COTE:Y2V06:spine13:para0358", "COTE:Y2V12.5:spine12:para0114", "COTE:Y3V01:spine14:para0549", "COTE:Y3V05:spine12:para0170 to COTE:Y3V05:spine12:para0174"]}
- {id: D02, toward: COTE_CHAR_KARUIZAWA_KEI, trust: "Protective and unromantic; friendly by Y2V06", leverage_and_dependence: "Held her secret; used it once as a threat in Y1V11", disclosure: "Told her of H01; not shown telling her H02", refusal_capacity: "Complete", modifies: ["R02", "R03"], span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}, evidence: ["COTE:Y1V04:spine29:para0187 to COTE:Y1V04:spine29:para0217", "COTE:Y1V07.5:spine14:para0545 to COTE:Y1V07.5:spine14:para0566", "COTE:Y1V11:spine15:para0355 to COTE:Y1V11:spine15:para0368", "COTE:Y2V06:spine13:para0244 to COTE:Y2V06:spine13:para0245", "COTE:Y2V12.5:spine21:para0018 to COTE:Y2V12.5:spine21:para0021"]}
- {id: D03, toward: COTE_CHAR_HORIKITA_SUZUNE, trust: "From courted outsider (Y1V01) to opponent (Y1V10) to accepted leader (by Y2V01)", leverage_and_dependence: "Supports her lead; stands in for her in Y3V01", disclosure: "Class matters; not his private strain", refusal_capacity: "Full; disagrees when he must", modifies: ["R01: does not deny her a rightness of her own", "R03"], span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y3V05"}, evidence: ["COTE:Y1V01:spine25:para0174 to COTE:Y1V01:spine25:para0185", "COTE:Y1V10:spine16:para0515 to COTE:Y1V10:spine16:para0558", "COTE:Y1V11:spine17:para0415 to COTE:Y1V11:spine17:para0430", "COTE:Y2V01:spine14:para0235 to COTE:Y2V01:spine14:para0266", "COTE:Y2V10:spine12:para0218 to COTE:Y2V10:spine12:para0233", "COTE:Y3V01:spine12:para0252 to COTE:Y3V01:spine12:para0263", "COTE:Y3V05:spine13:para0035 to COTE:Y3V05:spine13:para0059"]}
- {id: D04, toward: COTE_CHAR_WANG_MEIYU, trust: "Kindly; guilt after hurting her in Y1V11", leverage_and_dependence: "She depends on his notice; in Y2V06 he feels responsible for her absence", disclosure: "Has not told her that it cannot go further, so far as shown", refusal_capacity: "Harsh in collapse (Y1V11); hesitant when well", modifies: ["R08", "R05"], span: {valid_from: "Y1V11", valid_until: null, closed_by: null, evidence_through: "Y2V06"}, evidence: ["COTE:Y1V11:spine15:para0344 to COTE:Y1V11:spine15:para0353", "COTE:Y1V11:spine17:para0387 to COTE:Y1V11:spine17:para0391", "COTE:Y1V11.5:spine12:para1217 to COTE:Y1V11.5:spine12:para1260", "COTE:Y2V06:spine13:para0303 to COTE:Y2V06:spine13:para0324"]}
- {id: D05, toward: COTE_CHAR_SUDO_KEN, trust: "One-sided goodwill becomes real friendship in Year 2", leverage_and_dependence: "Mutual by Y3V05", disclosure: "Easy, everyday", refusal_capacity: "Relaxed", modifies: ["R06: Sudō takes him out of a stuck conversation"], span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y3V05"}, evidence: ["COTE:Y1V01:spine14:para0014 to COTE:Y1V01:spine14:para0024", "COTE:Y1V05:spine30:para0226 to COTE:Y1V05:spine30:para0248", "COTE:Y2V09.5:spine16:para0384 to COTE:Y2V09.5:spine16:para0481", "COTE:Y3V05:spine12:para0118 to COTE:Y3V05:spine12:para0181"]}
- {id: D06, toward: COTE_CHAR_KOENJI_ROKUSUKE, trust: "Correct and wary; asks without expecting", leverage_and_dependence: "None", disclosure: "None sought", refusal_capacity: "In Y2V05 contradicts him about expulsions", modifies: ["R03 weakens", "R05 strengthens"], span: {valid_from: "Y1V02", valid_until: null, closed_by: null, evidence_through: "Y3V01"}, evidence: ["COTE:Y1V02:spine24:para0092 to COTE:Y1V02:spine24:para0104", "COTE:Y1V10:spine14:para0568 to COTE:Y1V10:spine14:para0597", "COTE:Y1V11:spine17:para0082 to COTE:Y1V11:spine17:para0110", "COTE:Y2V05:spine13:para0669", "COTE:Y3V01:spine18:para0286"]}
- {id: D07, toward: COTE_CHAR_RYUEN_KAKERU, trust: "None on aims; will deal with him", leverage_and_dependence: "In Y3V04 offers cooperation for others' safety", disclosure: "Guarded, with sarcasm", refusal_capacity: "Does not give way under his stare", modifies: ["R04", "R03: bargaining and taunt replace appeal"], span: {valid_from: "Y1V05", valid_until: null, closed_by: null, evidence_through: "Y3V04"}, evidence: ["COTE:Y1V05:spine30:para0257 to COTE:Y1V05:spine30:para0271", "COTE:Y1V08:spine11:para0536", "COTE:Y3V04:spine12:para0441 to COTE:Y3V04:spine12:para0463", "COTE:Y3V04:spine18:para0130 to COTE:Y3V04:spine18:para0144", "COTE:Y3V04:spine18:para0257 to COTE:Y3V04:spine18:para0261"]}
ordinary_life:
- {id: P01, item: "Soccer, as player and club member; meant to stay a hobby after school", category: REPEATED_VOLUNTARY_CHOICE, audience_and_constraint: "Stated to class and friends; club time limits his evenings", occurrences: ["Y1V01", "Y1V05", "Y1V07.5", "Y2V06", "Y2V09.5", "Y2V10"], evidence: ["COTE:Y1V01:spine12:para0167", "COTE:Y1V05:spine22:para0179 to COTE:Y1V05:spine22:para0181", "COTE:Y1V07.5:spine14:para0628", "COTE:Y2V06:spine13:para0013 to COTE:Y2V06:spine13:para0014", "COTE:Y2V10:spine11:para0100"], span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y2V10"}}
- {id: P02, item: "Rice over bread; bread about once a week", category: EXPLICIT_PREFERENCE, audience_and_constraint: "Hypothetical question among friends", occurrences: ["Y2V05"], evidence: ["COTE:Y2V05:spine12:para0479"], span: {valid_from: "Y2V05", valid_until: null, closed_by: null, evidence_through: "Y2V05"}}
- {id: P03, item: "Organises group games", category: SITUATIONAL_CHOICE, audience_and_constraint: "School trip; he had taken on the sign-up", occurrences: ["Y2V08"], evidence: ["COTE:Y2V08:spine16:para0019 to COTE:Y2V08:spine16:para0075"], span: {valid_from: "Y2V08", valid_until: null, closed_by: null, evidence_through: "Y2V08"}}
- {id: P04, item: "Lunch with Sudō after practice", category: REPEATED_VOLUNTARY_CHOICE, audience_and_constraint: "Both say it has become frequent; sometimes with Onodera", occurrences: ["Y2V09.5"], evidence: ["COTE:Y2V09.5:spine16:para0384 to COTE:Y2V09.5:spine16:para0391"], span: {valid_from: "Y2V09.5", valid_until: null, closed_by: null, evidence_through: "Y2V09.5"}}
- {id: P05, item: "Karaoke duets, couple's outings, Christmas kept free", category: ACCOMMODATION, audience_and_constraint: "Role as Karuizawa's nominal boyfriend", occurrences: ["Y1V06", "Y1V07.5"], evidence: ["COTE:Y1V06:spine15:para0608", "COTE:Y1V07.5:spine14:para0069", "COTE:Y1V07.5:spine14:para0561"], span: {valid_from: "Y1V06", valid_until: "Y1V09", closed_by: "Y1V09", evidence_through: "Y1V07.5"}}
- {id: P06, item: "Plain tidy room, light scent, coffee for guests", category: SITUATIONAL_CHOICE, audience_and_constraint: "One visit seen; coffee brand sour to the narrator", occurrences: ["Y1V10"], evidence: ["COTE:Y1V10:spine14:para0602 to COTE:Y1V10:spine14:para0609", "COTE:Y1V10:spine14:para0658 to COTE:Y1V10:spine14:para0659"], span: {valid_from: "Y1V10", valid_until: null, closed_by: null, evidence_through: "Y1V10"}}
- {id: P07, item: "Reading, music, solitary leisure, family contact beyond university plans", category: UNKNOWN, audience_and_constraint: "Not shown", occurrences: [], evidence: [], span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
written_speech:
- {id: V01, recipient_or_mode: "Classmates, ordinary and mediating", self_reference: "僕", address: "surname with くん or さん; 君; みーちゃん for Wang Mei-Yu", register: "Gentle plain speech; concedes with もちろん or 確かに, turns on だけど; requests end in かな; quick ごめん", under_stress: "Unfinished sentences and self-correction", would_be_wrong: ["俺", "おまえ", "crude insults while well", "sermons about forgiveness"], voice_coverage: A, voice_permission: VOICE_REGISTER_ONLY, evidence: ["COTE:Y1V01:spine25:para0174 to COTE:Y1V01:spine25:para0184", "COTE:Y1V02:spine22:para0014", "COTE:Y2V05:spine13:para0586", "COTE:Y2V05:spine17:para0182 to COTE:Y2V05:spine17:para0189", "COTE:Y3V05:spine12:para0140 to COTE:Y3V05:spine12:para0148"], span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {id: V02, recipient_or_mode: "Ayanokōji Kiyotaka", self_reference: "僕", address: "綾小路くん in Year 1; mixes 清隆くん and 綾小路くん in Year 2; 綾小路くん throughout Y2V12.5 and after", register: "More hesitant and confiding; in Year 3 compact and exact", under_stress: "Corrects a statement of belief into one of will", would_be_wrong: ["清隆くん at @Y3V05", "bare 清隆", "scolding tone"], voice_coverage: A, voice_permission: VOICE_REGISTER_ONLY, evidence: ["COTE:Y1V02:spine22:para0309 to COTE:Y1V02:spine22:para0316", "COTE:Y1V11.5:spine12:para1269 to COTE:Y1V11.5:spine12:para1288", "COTE:Y2V06:spine13:para0355 to COTE:Y2V06:spine13:para0357", "COTE:Y2V06:spine13:para0499 to COTE:Y2V06:spine13:para0505", "COTE:Y2V09.5:spine16:para0406", "COTE:Y2V09.5:spine16:para0516", "COTE:Y2V12.5:spine21:para0027", "COTE:Y3V05:spine12:para0134 to COTE:Y3V05:spine12:para0174"], span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {id: V03, recipient_or_mode: "Teachers and seniors", self_reference: "僕", address: "先生, 先輩", register: "Polite です and ます; smooth even when untruthful", under_stress: "Becomes insistent and formal", would_be_wrong: ["plain forms to a teacher"], voice_coverage: B, voice_permission: VOICE_REGISTER_ONLY, evidence: ["COTE:Y1V05:spine30:para0232 to COTE:Y1V05:spine30:para0238", "COTE:Y1V07.5:spine14:para0478 to COTE:Y1V07.5:spine14:para0483", "COTE:Y2V05:spine17:para0240 to COTE:Y2V05:spine17:para0242", "COTE:Y3V01:spine12:para0060 to COTE:Y3V01:spine12:para0081"], span: {valid_from: "Y1V05", valid_until: null, closed_by: null, evidence_through: "Y3V01"}}
- {id: V04, recipient_or_mode: "Collapse of Year 1", self_reference: "僕", address: "bare surname; 君ら", register: "Short, cold, commanding", under_stress: "Is the stress form", would_be_wrong: ["use after Y1V11 without new cause", "change of pronoun"], voice_coverage: B, voice_permission: VOICE_PARAPHRASE_ONLY, evidence: ["COTE:Y1V10:spine16:para0506 to COTE:Y1V10:spine16:para0556", "COTE:Y1V11:spine15:para0344 to COTE:Y1V11:spine15:para0373", "COTE:Y1V11:spine17:para0091 to COTE:Y1V11:spine17:para0110"], span: {valid_from: "Y1V10", valid_until: "Y1V11", closed_by: "Y1V11", evidence_through: "Y1V11"}}
abilities:
- {id: A01, capacity: "Reading moods and unspoken rules in a class", demonstrated: true, limits: "Misjudges a sincere panic under an adversarial rule; finds no hint of who voted yes", willingness: "Constant", evidence: ["COTE:Y1V04:spine29:para0222", "COTE:Y2V08:spine13:para0046 to COTE:Y2V08:spine13:para0052", "COTE:Y2V09.5:spine16:para0427", "COTE:Y2V05:spine13:para0798", "COTE:Y2V12:spine15:para0149 to COTE:Y2V12:spine15:para0162"], span: {valid_from: "Y1V04", valid_until: null, closed_by: null, evidence_through: "Y2V12"}}
- {id: A02, capacity: "Athletics, including marksmanship in the paint game", demonstrated: true, limits: "Calls Shibata better; says he is no exceptional fighter", willingness: "Ready in sport; force against people only in H02, Y1V11 and the Y3V03 contest", evidence: ["COTE:Y1V01:spine20:para0070 to COTE:Y1V01:spine20:para0089", "COTE:Y1V05:spine22:para0179 to COTE:Y1V05:spine22:para0181", "COTE:Y1V05:spine26:para0055 to COTE:Y1V05:spine26:para0060", "COTE:Y1V11:spine17:para0275", "COTE:Y3V03:spine20:para0342 to COTE:Y3V03:spine20:para0409"], span: {valid_from: "middle school", valid_until: null, closed_by: null, evidence_through: "Y3V03"}}
- {id: A03, capacity: "Organising people and delegating consultation", demonstrated: true, limits: "Predictable to someone who knows him; his team was read in Y3V01", willingness: "High; prefers consultation to deciding alone", evidence: ["COTE:Y1V01:spine12:para0163 to COTE:Y1V01:spine12:para0167", "COTE:Y2V08:spine16:para0019 to COTE:Y2V08:spine16:para0075", "COTE:Y3V01:spine18:para0279 to COTE:Y3V01:spine18:para0289", "COTE:Y3V01:spine19:para0344"], span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y3V01"}}
- {id: A04, capacity: "Adversarial deception", demonstrated: false, limits: "Defensive play and loss in the final exam", willingness: "Dislikes it", evidence: ["COTE:Y2V12:spine15:para0119 to COTE:Y2V12:spine15:para0128", "COTE:Y2V12:spine15:para0182 to COTE:Y2V12:spine15:para0195"], span: {valid_from: "Y2V12", valid_until: null, closed_by: null, evidence_through: "Y2V12"}}
- {id: A05, capacity: "Coercion by fear", demonstrated: true, limits: "He judges it a mistake", willingness: "Refused as method since Y1V11; near return in Y3V03", evidence: ["COTE:Y1V11:spine17:para0273 to COTE:Y1V11:spine17:para0288", "COTE:Y3V03:spine20:para0419 to COTE:Y3V03:spine20:para0435"], span: {valid_from: "middle school", valid_until: null, closed_by: null, evidence_through: "Y3V03"}}
stress:
- {load: "Class feud after sabotage on the island", observed_change: "Crushes a bottle, freezes, does not hear calls", recovery: "Minutes, when touched and spoken to", singular: false, evidence: ["COTE:Y1V03:spine35:para0294 to COTE:Y1V03:spine35:para0347"], span: {valid_from: "Y1V03", valid_until: "Y1V03", closed_by: "Y1V03", evidence_through: "Y1V03"}}
- {load: "Vote to expel a classmate, then Yamauchi's expulsion", observed_change: "Sleeplessness, intimidation, request to be expelled, isolation, cruelty, shoving", recovery: "About two weeks, after the bench conversation; public apology next day", singular: false, evidence: ["COTE:Y1V10:spine14:para0518", "COTE:Y1V10:spine16:para0497 to COTE:Y1V10:spine16:para0556", "COTE:Y1V11:spine17:para0055 to COTE:Y1V11:spine17:para0110", "COTE:Y1V11:spine17:para0354 to COTE:Y1V11:spine17:para0366", "COTE:Y1V11:spine17:para0387 to COTE:Y1V11:spine17:para0399"], span: {valid_from: "Y1V10", valid_until: "Y1V11", closed_by: "Y1V11", evidence_through: "Y1V11"}}
- {load: "Having voted for Sakura's expulsion", observed_change: "Lingering sensation in the fingers, doubt, tears held to one wipe", recovery: "Functions throughout; not shown as finished", singular: false, evidence: ["COTE:Y2V06:spine13:para0329 to COTE:Y2V06:spine13:para0350"], span: {valid_from: "Y2V06", valid_until: null, closed_by: null, evidence_through: "Y2V06"}}
- {load: "Ayanokōji's transfer, taunted by Hashimoto", observed_change: "Silence, fierce pressing, gun raised again after the win, trigger half pulled", recovery: "Stops himself and rejoins the fight", singular: true, evidence: ["COTE:Y3V03:spine20:para0342 to COTE:Y3V03:spine20:para0436"], span: {valid_from: "Y3V03", valid_until: null, closed_by: null, evidence_through: "Y3V03"}}
negative_constraints:
- {id: N01, unlikely: "Nominates a weak or unpopular classmate for expulsion", basis: REPEATED_CHOICE_AGAINST, scope: "All votes. He did threaten Horikita with his own vote", evidence: ["COTE:Y1V10:spine14:para0642 to COTE:Y1V10:spine14:para0652", "COTE:Y1V10:spine16:para0546 to COTE:Y1V10:spine16:para0556", "COTE:Y2V05:spine17:para0240 to COTE:Y2V05:spine17:para0243"], span: {valid_from: "Y1V10", valid_until: null, closed_by: null, evidence_through: "Y2V05"}}
- {id: N02, unlikely: "Takes revenge at the request of someone he protects", basis: REFUSAL, scope: "Including against rival classes", evidence: ["COTE:Y1V04:spine29:para0171 to COTE:Y1V04:spine29:para0187"], span: {valid_from: "Y1V04", valid_until: null, closed_by: null, evidence_through: "Y1V04"}}
- {id: N03, unlikely: "Feigns love in answer to real love", basis: REFUSAL, scope: "After Y2V06; differs from the pretence with Karuizawa", evidence: ["COTE:Y2V06:spine13:para0315", "COTE:Y2V06:spine13:para0324"], span: {valid_from: "Y2V06", valid_until: null, closed_by: null, evidence_through: "Y2V06"}}
- {id: N04, unlikely: "Calls an expulsion a gain", basis: REPEATED_CHOICE_AGAINST, scope: "Any class, by his own words in Y3V05", evidence: ["COTE:Y2V05:spine13:para0586", "COTE:Y2V05:spine13:para0669", "COTE:Y3V05:spine12:para0146"], span: {valid_from: "Y2V05", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {id: N05, unlikely: "Leaves soccer for the student council or for status", basis: REFUSAL, scope: "Year 1; Horikita respects it in Year 2", evidence: ["COTE:Y1V07.5:spine14:para0628", "COTE:Y2V09:spine12:para0668 to COTE:Y2V09:spine12:para0670"], span: {valid_from: "Y1V07.5", valid_until: null, closed_by: null, evidence_through: "Y2V09"}}
counterexamples:
- {id: X01, against: R01, conduct: "Stays passive while Ibuki of another class is the expected victim", resolution: "Not resolved; he concedes it. The rule is strongest inside his class", evidence: ["COTE:Y3V05:spine12:para0141 to COTE:Y3V05:spine12:para0144"], span: {valid_from: "Y3V04", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {id: X06, against: R01, conduct: "In the unanimous vote says the class should work toward expelling the persistent yes-voter", resolution: "Under a deadline, and after denying the right to judge that person; the target is unnamed and chosen for conduct, not low worth. The rule bends further than a reluctant vote", evidence: ["COTE:Y2V05:spine17:para0157", "COTE:Y2V05:spine17:para0189", "COTE:Y2V05:spine17:para0204 to COTE:Y2V05:spine17:para0205"], span: {valid_from: "Y2V05", valid_until: "Y2V05", closed_by: "Y2V05", evidence_through: "Y2V05"}}
- {id: X02, against: R01, conduct: "Says he will write Horikita's name", resolution: "Said in collapse as judgment on the judge; next day he asks for his own expulsion", evidence: ["COTE:Y1V10:spine16:para0556", "COTE:Y1V10:spine18:para0058"], span: {valid_from: "Y1V10", valid_until: "Y1V10", closed_by: "Y1V10", evidence_through: "Y1V10"}}
- {id: X03, against: R07, conduct: "Exposes Karuizawa's fictitious relationship before Ayanokōji", resolution: "He judged that she needed a new option; costs her a confidence", evidence: ["COTE:Y1V04:spine29:para0190 to COTE:Y1V04:spine29:para0196"], span: {valid_from: "Y1V04", valid_until: "Y1V04", closed_by: "Y1V04", evidence_through: "Y1V04"}}
- {id: X07, against: R02, conduct: "At Ayanokōji's request lures Karuizawa with a false appointment to an isolated deck and passes on the contact of Manabe, who had already set upon her; Manabe's group attacks her there", resolution: "He is not told the plan, and writes that he will lend himself to no more lies and that she must not be made sad. The deception and its harm to the person he had promised to protect stand", evidence: ["COTE:Y1V04:spine29:para0345 to COTE:Y1V04:spine29:para0355", "COTE:Y1V04:spine29:para0411 to COTE:Y1V04:spine29:para0423"], span: {valid_from: "Y1V04", valid_until: "Y1V04", closed_by: "Y1V04", evidence_through: "Y1V04"}}
- {id: X04, against: R06, conduct: "Presses a gun to Hashimoto's forehead after the fight is won", resolution: "Steadiness is not the whole of him; reason for stopping not given", evidence: ["COTE:Y3V03:spine20:para0419 to COTE:Y3V03:spine20:para0435"], span: {valid_from: "Y3V03", valid_until: null, closed_by: null, evidence_through: "Y3V03"}}
- {id: X05, against: R03, conduct: "Does not comfort Horikita's hope of a mistake after the transfer", resolution: "Holds that a fact must first be accepted; a voluntary transfer is not an expulsion to him", evidence: ["COTE:Y3V01:spine12:para0252 to COTE:Y3V01:spine12:para0266"], span: {valid_from: "Y3V01", valid_until: "Y3V01", closed_by: "Y3V01", evidence_through: "Y3V01"}}
scenario_permissions:
- {domain: "canonical encounter", permission: CONTEXT_ANCHORED, voice_permission: VOICE_REGISTER_ONLY, reason: "Rich evidence in every year; choose the state first", span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {domain: "ordinary social", permission: PORTABLE_BOUNDED, voice_permission: VOICE_REGISTER_ONLY, reason: "Invitations, organising, light deflection and small talk recur; tastes are thin", span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {domain: "high-stakes strategy", permission: PORTABLE_BOUNDED, voice_permission: VOICE_REGISTER_ONLY, reason: "Three votes and several exams; return branches of R01, R04 and R06", span: {valid_from: "Y1V03", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {domain: "violence or loss of control", permission: CONTEXT_ANCHORED, voice_permission: VOICE_PARAPHRASE_ONLY, reason: "Two episodes with different triggers; motive in the second is not given", span: {valid_from: "Y1V10", valid_until: null, closed_by: null, evidence_through: "Y3V03"}}
- {domain: "intimate or romantic", permission: ABSTAIN_CHARACTER_SPECIFIC, voice_permission: VOICE_ABSTAIN, reason: "Only refusal and lack of experience are depicted; R08 marks the boundary; no sexual scenarios", span: {valid_from: "Y1V07.5", valid_until: null, closed_by: null, evidence_through: "Y2V08"}}
- {domain: "cross-setting transfer", permission: STRUCTURAL_ONLY, voice_permission: VOICE_PARAPHRASE_ONLY, reason: "R02, R03 and R04 may travel as tendencies; R01 depends on an institution that expels", span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
abstention:
- {question: "Can he choose one particular attachment without anxiety that it betrays everyone?", missing_evidence: "One attempt, the friendship with Ayanokōji, ended by the friend's acts and departure", gate: "Y1H-034", would_resolve: "A kept preference at another's expense, with his own account of it. Remains PARTIALLY_ANSWERED", evidence: ["COTE:Y1V11.5:spine12:para1282", "COTE:Y3V05:spine12:para0170 to COTE:Y3V05:spine12:para0181"], span: {valid_from: "Y1V11.5", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {question: "What stopped the trigger?", missing_evidence: "No interior and no words", gate: null, would_resolve: "Later reflection or disclosure", evidence: ["COTE:Y3V03:spine20:para0432 to COTE:Y3V03:spine20:para0436"], span: {valid_from: "Y3V03", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {question: "Has he given Wang Mei-Yu an answer?", missing_evidence: "No scene", gate: null, would_resolve: "A conversation between them", evidence: ["COTE:Y1V11.5:spine12:para1221 to COTE:Y1V11.5:spine12:para1260", "COTE:Y2V06:spine14:para0979 to COTE:Y2V06:spine14:para0984"], span: {valid_from: "Y1V11.5", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {question: "Why did Shiina Hiyori's gift and first name trouble him?", missing_evidence: "He says that he noticed the first name because he had not heard Ayanokōji use one outside their class; he does not say why it troubled him", gate: null, would_resolve: "His own statement", evidence: ["COTE:Y2V09.5:spine16:para0482 to COTE:Y2V09.5:spine16:para0539"], span: {valid_from: "Y2V09.5", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {question: "Would he act to prevent the expulsion of a student from another class?", missing_evidence: "Protected his mixed group in Y3V04, passive over Ibuki", gate: null, would_resolve: "A case with his own class at real cost", evidence: ["COTE:Y3V04:spine12:para0441 to COTE:Y3V04:spine12:para0463", "COTE:Y3V05:spine12:para0141 to COTE:Y3V05:spine12:para0146"], span: {valid_from: "Y3V04", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
```

Use notes. R05 belongs to Year 1 and must not be used as his ordinary response to later losses; R06 replaces it from Year 2. When Ayanokōji Kiyotaka is present in Year 3, apply R09 before R03. The claim about rights in R01 is his own wording; that it organises the rest of his conduct is an inference, and the main alternative, fear of guilt, should be carried along with it.
