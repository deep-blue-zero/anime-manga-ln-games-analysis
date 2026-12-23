---
title: 'Nagumo Miyabi: Operational Reconstruction Model through Year 3 Volume 5'
series: 'Classroom of the Elite / ようこそ実力至上主義の教室へ'
artifact_type: character_reconstruction_model
status: active_provisional
authority_state: accepted_at_boundary_Y3V05
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
character_id: COTE_CHAR_NAGUMO_MIYABI
source_boundary: Y3V05
model_version: '1.0'
basis_commit: 7e748fb0688baec7d2b4a1b2f84ee46babbae1cb
calibration: NOT_CALIBRATED_BEYOND_Y2SL
validation_status: "Reviewed against the source by a non-author; sealed probe results and limits in COTE_CHARACTER_VALIDATION_RECORD.md"
do_not_use_as_literary_evidence: true
created_at: '2026-12-22'
---

# Nagumo Miyabi: operational model

Nagumo Miyabi was one year above Ayanokoji Kiyotaka, president of the student council and master of his own year. The model is built around one conflict. He secures contests so well (R02) that they cannot settle the doubt that drives him (R01). R03 and R04 describe how he behaves once a result or a legitimate ruling exists. R05 and R06 describe what his habits do to weaker people. R07 rests on a single night scene and must stay narrow.

Use the state that fits the date. In Year 1 the target is Horikita Manabu and defeat is argued away. From the autumn of the following year he can accept a result, though never as a reason to stop. Everything after the exchange camp is off page.

```yaml
identity:
  character_id: COTE_CHAR_NAGUMO_MIYABI
  names:
    ja: 南雲雅
    romanized: Nagumo Miyabi
    aliases: [南雲先輩, 南雲生徒会長, 雅]
  registry_entity_id: classroom-of-the-elite:nagumo-miyabi
  monograph: "../../05 Character Monographs/COTE_CHAR_MONOGRAPH_NAGUMO_MIYABI_THROUGH_Y3V05.md"
source_boundary:
  admitted_through: Y3V05
  excluded: ['Y1FF and Y2SL guidebooks: not in the text set, not used', No scene shows him after Y2V11; Y2V12 onward is report or recollection only]
  inspection_lanes: [TEXT]
  interior_access: Own first-person monologue Y2V09 spine11; third person with his thoughts Y1V09 spine10 and Y2V11 spine18; partial third person Y2V02 spine14. Otherwise seen by Ayanokoji
    Kiyotaka, and by Horikita Suzune in Y2V06 spine16.
  analyst_exposure: Y3V05; all named scenes read
envelope: {behavioral_breadth: robust, temporal_continuity: robust, relationship_coverage: diverse, motive_access: direct, ordinary_life: trace, stress: present, written_voice: A_B,
  negative_constraints: strong}
states:
- id: S-Y1
  selector: '@Y1'
  polity: 'UNKNOWN: no stable ID registered for the class; second-year Class A, entered as Class B'
  role: Vice president, then from Y1V06 student council president; controls almost all of his year
  self_conception: Belonged in Class A from the start; the man who will make Horikita Manabu acknowledge him
  dominant_tensions: [Wants Manabu present and also wants him shaken, Keeps his word as policy and is willing to spend that credit]
  changes_from_prior:
  - what: Ends his record of kept promises toward Manabu through the trap laid for Tachibana Akane
    change_cause: RELATIONSHIP
    evidence: ['COTE:Y1V08:spine18:para0320', 'COTE:Y1V08:spine18:para0324', 'COTE:Y1V08:spine18:para0329']
  evidence: ['COTE:Y1V04.5:spine29:para0098', 'COTE:Y1V06:spine11:para0018', 'COTE:Y1V06:spine11:para0021', 'COTE:Y1V09:spine10:para0080', 'COTE:Y1V11.5:spine12:para1064']
  span: {valid_from: Y1V04.5, valid_until: Y1V11.5, closed_by: Y1V11.5, evidence_through: Y1V11.5}
- id: S-Y2
  selector: '@Y2'
  polity: 'UNKNOWN: no stable ID registered; third-year Class A'
  role: Council president until the autumn handover (Y2V09), then former president and holder of the tickets of his year; camp group leader in the third term
  self_conception: Fears he may be only a naked emperor (Y2V09); in Y2V11 says the shortfall was his own
  dominant_tensions: [Total control makes victory uninformative, Pooled money of his year against private contests, Respect for the office against his own habits of command]
  changes_from_prior:
  - what: Lifelong unease about being first is disclosed; it predates high school
    change_cause: REVEALED_NOT_NEW
    evidence: ['COTE:Y2V09:spine11:para0014', 'COTE:Y2V09:spine11:para0016', 'COTE:Y2V09:spine11:para0022', 'COTE:Y2V09:spine11:para0032']
  - what: Ayanokoji replaces the departed Manabu as the person whose defeat would count
    change_cause: CONTEXT
    evidence: ['COTE:Y2V04:spine18:para0286', 'COTE:Y2V04:spine18:para0287', 'COTE:Y2V09:spine11:para0034']
  - what: Leaves office and accepts being judged by his successor
    change_cause: ROLE
    evidence: ['COTE:Y2V09:spine17:para0310', 'COTE:Y2V09:spine17:para0322']
  - what: Locates the lack in himself instead of in his rivals, while keeping the wish to compete
    change_cause: KNOWLEDGE
    evidence: ['COTE:Y2V11:spine18:para0255', 'COTE:Y2V11:spine18:para0260', 'COTE:Y2V11:spine18:para0262']
  evidence: ['COTE:Y2V02:spine12:para0149', 'COTE:Y2V09:spine11:para0030', 'COTE:Y2V09:spine11:para0034', 'COTE:Y2V11:spine18:para0255']
  span: {valid_from: Y2V01, valid_until: Y2V11, closed_by: Y2V12, evidence_through: Y2V11}
- id: S-Y3V05
  selector: '@Y3V05'
  polity: 'None: has left the school'
  role: Graduate; one passing recollection by Ayanokoji
  self_conception: UNKNOWN
  dominant_tensions: [UNKNOWN]
  changes_from_prior:
  - what: Off page; no state can be asserted beyond absence
    change_cause: CONTEXT
    evidence: ['COTE:Y3V05:spine12:para0813']
  evidence: ['COTE:Y2V12:spine14:para0016', 'COTE:Y3V05:spine12:para0813']
  span: {valid_from: Y2V12, valid_until: null, closed_by: null, evidence_through: Y3V05}
history:
- id: H01
  event: Effortless first place and popularity through childhood, with a small unexplained unease
  occurred: Before entry
  disclosed: Y2V09
  known_to_character: Always; its meaning became clear to him only in high school
  evidence: ['COTE:Y2V09:spine11:para0002', 'COTE:Y2V09:spine11:para0004', 'COTE:Y2V09:spine11:para0007', 'COTE:Y2V09:spine11:para0014', 'COTE:Y2V09:spine11:para0032']
  span: {valid_from: Y2V09, valid_until: null, closed_by: null, evidence_through: Y2V09}
- id: H02
  event: Recruits Ichinose Honami to the council with a false account of Manabu and draws out her secret
  occurred: Ichinose first term
  disclosed: Y1V09
  known_to_character: From the event
  evidence: ['COTE:Y1V09:spine10:para0049', 'COTE:Y1V09:spine10:para0051', 'COTE:Y1V09:spine10:para0065', 'COTE:Y1V09:spine10:para0067', 'COTE:Y1V09:spine10:para0078', 'COTE:Y1V09:spine10:para0085']
  span: {valid_from: Y1V09, valid_until: null, closed_by: null, evidence_through: Y1V09}
- id: H03
  event: Becomes president and promises to tear down the old school
  occurred: Y1V06
  disclosed: Y1V06
  known_to_character: From the event
  evidence: ['COTE:Y1V06:spine11:para0021', 'COTE:Y1V06:spine11:para0025']
  span: {valid_from: Y1V06, valid_until: null, closed_by: null, evidence_through: Y1V06}
- id: H04
  event: Breaks the agreement with Manabu by having Tachibana dragged toward expulsion; Manabu pays to save her
  occurred: Y1V08
  disclosed: Y1V08
  known_to_character: From the event
  evidence: ['COTE:Y1V08:spine11:para0717', 'COTE:Y1V08:spine18:para0311', 'COTE:Y1V08:spine18:para0320', 'COTE:Y1V08:spine18:para0329', 'COTE:Y1V08:spine18:para0341']
  span: {valid_from: Y1V08, valid_until: null, closed_by: null, evidence_through: Y1V08}
- id: H05
  event: 'Shakes hands with the graduating Manabu, praises him, and plans to follow him to university; when Asahina calls the outcome his defeat he disputes the word: his own rank and office are untouched, he was after recognition and not a win, and pupils a year apart cannot have a proper contest'
  occurred: Y1V11.5
  disclosed: Y1V11.5
  known_to_character: From the event
  evidence: ['COTE:Y1V11.5:spine12:para0982', 'COTE:Y1V11.5:spine12:para0990', 'COTE:Y1V11.5:spine12:para0992', 'COTE:Y1V11.5:spine12:para0988', 'COTE:Y1V11.5:spine12:para1045 to COTE:Y1V11.5:spine12:para1064', 'COTE:Y1V11.5:spine12:para1070']
  span: {valid_from: Y1V11.5, valid_until: null, closed_by: null, evidence_through: Y1V11.5}
- id: H06
  event: Leaves a leading position in the island exam to confront Ayanokoji, is knocked out, and finishes second by two points
  occurred: Y2V04
  disclosed: Y2V04
  known_to_character: From the event
  evidence: ['COTE:Y2V04:spine18:para0324', 'COTE:Y2V04:spine18:para0325', 'COTE:Y2V04:spine18:para0332', 'COTE:Y2V04:spine19:para0085', 'COTE:Y2V04:spine19:para0088']
  span: {valid_from: Y2V04, valid_until: null, closed_by: null, evidence_through: Y2V04}
- id: H07
  event: 'Binds most of his year by contract: points, obedience and revocable tickets'
  occurred: After his class secured Class A
  disclosed: Y2V09
  known_to_character: He designed it
  evidence: ['COTE:Y2V09:spine16:para0339', 'COTE:Y2V09:spine16:para0340', 'COTE:Y2V09:spine16:para0341', 'COTE:Y2V09:spine16:para0342', 'COTE:Y2V09:spine16:para0343', 'COTE:Y2V09:spine16:para0346',
    'COTE:Y2V09:spine16:para0348']
  span: {valid_from: Y2V09, valid_until: null, closed_by: null, evidence_through: Y2V09}
- id: H08
  event: Hands the presidency to Horikita Suzune and then submits to her ruling on Kiriyama
  occurred: Y2V09
  disclosed: Y2V09
  known_to_character: From the event
  evidence: ['COTE:Y2V09:spine13:para0607', 'COTE:Y2V09:spine13:para0614', 'COTE:Y2V09:spine17:para0310', 'COTE:Y2V09:spine17:para0322', 'COTE:Y2V09:spine17:para0327']
  span: {valid_from: Y2V09, valid_until: null, closed_by: null, evidence_through: Y2V09}
- id: H09
  event: Loses the camp wager to Ayanokoji, pays, and speaks openly to Amasawa Ichika at night
  occurred: Y2V11
  disclosed: Y2V11
  known_to_character: From the event
  evidence: ['COTE:Y2V11:spine17:para0374', 'COTE:Y2V11:spine17:para0427', 'COTE:Y2V11:spine18:para0253', 'COTE:Y2V11:spine18:para0255']
  span: {valid_from: Y2V11, valid_until: null, closed_by: null, evidence_through: Y2V11}
- id: H10
  event: Gives Sakayanagi the secret Ichinose had confessed to him under promise of secrecy, allows her to weaken Ichinose short of expulsion, then agrees to look away
  occurred: Y1V09 and shortly before
  disclosed: Y1V09
  known_to_character: He did it; Ichinose infers the leak and still thanks him
  evidence: ['COTE:Y1V09:spine10:para0097', 'COTE:Y1V09:spine11:para0050', 'COTE:Y1V09:spine11:para0051', 'COTE:Y1V09:spine11:para0069', 'COTE:Y1V09:spine11:para0070', 'COTE:Y1V09:spine11:para0071', 'COTE:Y1V09:spine17:para0417', 'COTE:Y1V09:spine18:para0068', 'COTE:Y1V09:spine18:para0072']
  span: {valid_from: Y1V09, valid_until: null, closed_by: null, evidence_through: Y1V09}
- id: H11
  event: Fifteen third-years in low groups that served his plan are expelled when the rescue planned for them is not carried out; Kiriyama blames an unreasonable act by Nagumo, and his own reason is not shown
  occurred: Y2V04
  disclosed: Y2V04 and Y2V04.5
  known_to_character: From the event; his face shows no change
  evidence: ['COTE:Y2V04:spine19:para0055', 'COTE:Y2V04:spine19:para0061', 'COTE:Y2V04:spine19:para0066', 'COTE:Y2V04.5:spine12:para0190', 'COTE:Y2V04.5:spine12:para0192', 'COTE:Y2V04.5:spine12:para0193', 'COTE:Y2V04.5:spine12:para0194', 'COTE:Y2V04.5:spine12:para0196']
  span: {valid_from: Y2V04, valid_until: null, closed_by: null, evidence_through: Y2V04.5}
motives:
- id: M01
  motive: Obtain a verdict on whether his ability is genuine from someone he ranks at or above himself
  protected_interest: The belief that he belongs at the top (the doubt behind it is disclosed in Y2V09)
  basis: SELF_REPORT
  yields_to: [Nothing observed removes it; form and timing yield to a legitimate office or to lack of opportunity]
  evidence: ['COTE:Y2V09:spine11:para0029', 'COTE:Y2V09:spine11:para0030', 'COTE:Y2V09:spine11:para0033', 'COTE:Y2V09:spine11:para0034', 'COTE:Y1V08:spine11:para0693', 'COTE:Y1V11.5:spine12:para1064']
  span: {valid_from: Y1V08, valid_until: null, closed_by: null, evidence_through: Y2V09}
- id: M02
  motive: Relief from boredom
  protected_interest: A game whose result is not already known
  basis: ENACTED
  yields_to: [M01]
  evidence: ['COTE:Y1V07.5:spine14:para0495', 'COTE:Y2V06:spine16:para0126', 'COTE:Y2V11:spine13:para0491']
  span: {valid_from: Y1V07.5, valid_until: null, closed_by: null, evidence_through: Y2V11}
- id: M03
  motive: Raise the able across class lines
  protected_interest: His programme as reformer
  basis: SELF_REPORT
  yields_to: [M01 when pooled money can buy a contest]
  evidence: ['COTE:Y1V06:spine11:para0025', 'COTE:Y2V09:spine13:para0614', 'COTE:Y2V09:spine13:para0617']
  span: {valid_from: Y1V06, valid_until: null, closed_by: null, evidence_through: Y2V09}
- id: M04
  motive: Keep attractive and gifted people close and under his claim
  protected_interest: Status and control
  basis: ENACTED
  yields_to: [UNKNOWN; he lets Ichinose postpone (Y1V10) and leave the council (Y2V09)]
  evidence: ['COTE:Y1V09:spine10:para0051', 'COTE:Y1V09:spine10:para0079', 'COTE:Y1V09:spine11:para0051', 'COTE:Y1V10:spine17:para0275', 'COTE:Y2V09:spine12:para0514']
  span: {valid_from: Y1V09, valid_until: null, closed_by: null, evidence_through: Y2V09}
rules:
- id: R01
  revises: null
  trigger: 'A person he ranks at or above himself (Horikita Manabu from Y1V08, Ayanokoji only from Y2V04) declines to meet him or treats him as unimportant'
  appraisal: The refusal leaves the only question that matters unanswered
  competing_priorities: [Secure rank and wealth, Goodwill of his year, A result against this one person]
  winning_priority: A result against this one person
  response_family: ['Works through people around the target, including implied threats to those close to him', Improves the terms until refusal looks unreasonable, Abandons a safer contest to press in person, 'Accepts a task from the rival when a contest is the price']
  excludes: [Treating an easier victory as a substitute, Dropping the person because others advise it, Pleading]
  counterconditions: ['The target speaks bluntly and privately: he then bargains directly', 'No shared contest remains: he postpones and announces a later one']
  alternatives: [Simple wounded pride at being ignored, Desire to possess a resisting person]
  characteristic_error: Raises pressure on bystanders, which teaches the target that he is a nuisance and not a rival
  relationship_scope: [COTE_CHAR_HORIKITA_MANABU, COTE_CHAR_AYANOKOJI_KIYOTAKA]
  mode: STRATEGIC_DOMINANT
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  occurrences: [Y1V08 camp challenge and trap, Y2V04 island confrontation, Y2V04.5 to Y2V06 surveillance and loose sports festival terms, Y2V11 camp wager]
  evidence: ['COTE:Y1V08:spine11:para0693', 'COTE:Y1V08:spine18:para0320', 'COTE:Y2V04:spine18:para0325', 'COTE:Y2V04:spine18:para0327', 'COTE:Y2V04.5:spine14:para1092', 'COTE:Y2V06:spine12:para0486',
    'COTE:Y2V11:spine13:para0486']
  counterevidence: ['COTE:Y2V06:spine16:para0139']
  disconfirmed_by: He shows lasting contentment after beating lesser opponents while a ranked rival ignores him
  epistemic_status: ANALYTICAL_INFERENCE
  tests: []
  span: {valid_from: Y1V08, valid_until: null, closed_by: null, evidence_through: Y2V11}
- id: R02
  revises: null
  trigger: He is about to enter a contest whose outcome he can influence beforehand
  appraisal: Preparing the ground is part of skill, and leaving it unprepared is negligence
  competing_priorities: [Certainty of winning, Interest of the contest]
  winning_priority: Certainty first; he then loosens a condition to keep interest alive
  response_family: ['Shapes rules, rosters or information in advance', Uses many hands to close every route, Grants a visible concession from a strong position]
  excludes: [Trusting to luck when preparation is possible, 'Hiding afterwards that he had arranged the odds, when he respects the listener']
  counterconditions: ['The stake no longer matters to him: he delegates or lets it go', A true game of chance decides]
  alternatives: [Duty to the third-years who depend on his victories, Pleasure in display]
  characteristic_error: The better the preparation, the less the win proves to him
  relationship_scope: general
  mode: STRATEGIC_DOMINANT
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  occurrences: [Y1V08 exam used to trap Tachibana, Y2V04 tenth place held as a barrier, Y2V11 terms and strong roster]
  evidence: ['COTE:Y1V08:spine18:para0383', 'COTE:Y2V04:spine18:para0237', 'COTE:Y2V04:spine18:para0275', 'COTE:Y2V04:spine18:para0281', 'COTE:Y2V11:spine13:para0486', 'COTE:Y2V11:spine13:para0491',
    'COTE:Y2V11:spine13:para0497', 'COTE:Y2V11:spine13:para0512']
  counterevidence: ['COTE:Y2V07:spine11:para0880']
  disconfirmed_by: He repeatedly enters contests he cares about without arranging anything
  epistemic_status: ANALYTICAL_INFERENCE
  tests: []
  span: {valid_from: Y1V08, valid_until: null, closed_by: null, evidence_through: Y2V11}
- id: R03
  revises: null
  trigger: He has publicly set terms, or lost under terms he set
  appraisal: His word is capital, and quibbling would lower him
  competing_priorities: [Credit, Advantage, Desire to see a guarded person react]
  winning_priority: Credit, with one deliberate exception
  response_family: [Performs the bargain promptly, 'From Y2V11: declines excuses offered on his behalf; in Y1V11.5 he still argued the word defeat away (H05)', States openly that he is not satisfied]
  excludes: [Petty default, Blaming the rules he wrote]
  counterconditions: [Breaking faith is itself the move and the target is unique to him]
  alternatives: [Reputation management before witnesses, Indifference to sums that are small for him]
  characteristic_error: Assumes that trust, once spent for effect, was his alone to spend
  relationship_scope: 'Publicly set terms, wagers and rulings; does not cover private assurances to people he means to possess (promise of secrecy to Ichinose, broken in Y1V09)'
  mode: MIXED
  support_class: STRONG_GENERALIZATION
  maturity: CANDIDATE_POLICY
  occurrences: [Y2V09 promise to follow the ruling, Y2V11 immediate payment]
  evidence: ['COTE:Y2V09:spine17:para0310', 'COTE:Y2V09:spine17:para0322', 'COTE:Y2V11:spine17:para0381', 'COTE:Y2V11:spine17:para0427', 'COTE:Y2V11:spine17:para0429', 'COTE:Y1V08:spine13:para0601',
    'COTE:Y1V08:spine15:para0479']
  counterevidence: ['COTE:Y1V08:spine18:para0329', 'COTE:Y1V09:spine10:para0097', 'COTE:Y1V09:spine11:para0050', 'COTE:Y1V09:spine11:para0051', 'COTE:Y1V09:spine11:para0069', 'COTE:Y1V09:spine11:para0070', 'COTE:Y2V04.5:spine12:para0192', 'COTE:Y2V04.5:spine12:para0193']
  disconfirmed_by: He evades a clear debt to someone who has beaten him
  epistemic_status: ANALYTICAL_INFERENCE
  tests: []
  span: {valid_from: Y1V08, valid_until: null, closed_by: null, evidence_through: Y2V11}
- id: R04
  revises: null
  trigger: The student council in its proper form rules against his interest
  appraisal: The office he held deserves obedience, and resisting it would be graceless
  competing_priorities: [Freedom to use his money and power, Dignity of the presidency]
  winning_priority: Dignity of the presidency
  response_family: [Tests the ruling with a dry question, Complies in public, Makes a wry remark about his luck]
  excludes: [Overruling the new president by force of his year, 'Private revenge on the person the ruling protects, as far as shown']
  counterconditions: ['The instruction comes from someone without office: he ignores or teases', 'No ruling has yet been made: he first moves to punish the disloyal subordinate himself (COTE:Y2V09:spine17:para0280)']
  alternatives: [Fatigue after the lost election wager, New regard for Kiriyama, Low personal cost]
  characteristic_error: Treats formal compliance as settling the discontent beneath it
  relationship_scope: [COTE_CHAR_HORIKITA_SUZUNE]
  mode: MIXED
  support_class: BOUNDED_EXTRAPOLATION
  maturity: OBSERVED
  occurrences: [Y2V09 hearing]
  evidence: ['COTE:Y2V09:spine17:para0308', 'COTE:Y2V09:spine17:para0310', 'COTE:Y2V09:spine17:para0315', 'COTE:Y2V09:spine17:para0319', 'COTE:Y2V09:spine17:para0322', 'COTE:Y2V09:spine17:para0324',
    'COTE:Y2V09:spine17:para0327']
  counterevidence: ['COTE:Y2V11:spine13:para0546']
  disconfirmed_by: Evidence that he later revoked the ticket of Kiriyama or spent pooled points against the ruling
  epistemic_status: ANALYTICAL_INFERENCE
  tests: []
  span: {valid_from: Y2V09, valid_until: null, closed_by: null, evidence_through: Y2V11}
- id: R05
  revises: null
  trigger: Someone gifted or attractive but weaker comes to him in need
  appraisal: Here is a person worth having, and need gives him the terms
  competing_priorities: [Generosity, Claim over the person, Fair notice]
  winning_priority: Help joined to a claim
  response_family: [Offers real help quickly, 'Lies to make himself the only door (Y1V09, about Manabu)', 'Uses the need as pressure: in Y1V10 the loan that would save a classmate is conditional on her dating him', 'Draws out a weakness under promise of secrecy, then uses it: he passed the secret of Ichinose to Sakayanagi and licensed her to weaken Ichinose', Allows time while expecting the person to return]
  excludes: [Help given with no mark of ownership, 'Humiliating the person openly by his own hand; he lets another do it']
  counterconditions: ['The person has nothing he wants: he may be simply decent', 'The person firmly withdraws: he argues once and moves on']
  alternatives: [Sincere liking expressed clumsily, Testing whether the person will stand up to him]
  characteristic_error: Reads dependence as attachment
  relationship_scope: [COTE_CHAR_ICHINOSE_HONAMI]
  mode: MIXED
  support_class: STRONG_GENERALIZATION
  maturity: CANDIDATE_POLICY
  occurrences: [Y1V09 recruitment, Y1V10 loan]
  evidence: ['COTE:Y1V09:spine10:para0051', 'COTE:Y1V09:spine10:para0065', 'COTE:Y1V09:spine10:para0078', 'COTE:Y1V09:spine10:para0085', 'COTE:Y1V10:spine17:para0244', 'COTE:Y1V10:spine17:para0275',
    'COTE:Y1V10:spine17:para0285', 'COTE:Y1V10:spine17:para0296']
  counterevidence: ['COTE:Y2V02:spine12:para0171']
  disconfirmed_by: Repeated costly help to such a person with no condition or claim
  epistemic_status: ANALYTICAL_INFERENCE
  tests: []
  span: {valid_from: Y1V09, valid_until: null, closed_by: null, evidence_through: Y2V02}
- id: R06
  revises: null
  trigger: A person under his system drops out or suffers without directly confronting him
  appraisal: An expected cost, if it registers at all
  competing_priorities: [Total yield of the system, The individual case]
  winning_priority: Total yield of the system
  response_family: [Shows nothing and does not mention it, 'Speaks of it as a trade of losses against points, even unprompted, without regret (Y2V09)']
  excludes: [Spontaneous mourning, Changing the system unprompted]
  counterconditions: ['The case is put before him by someone with standing: he can admit a share of responsibility (Y2V09)']
  alternatives: [He notices and keeps silent, His friends do not tell him]
  characteristic_error: Mistakes silence for consent, and is then surprised by Kiriyama (Y2V09)
  relationship_scope: general
  mode: ORDINARY_DOMINANT
  support_class: STRONG_GENERALIZATION
  maturity: CANDIDATE_POLICY
  occurrences: [Y2V04 fifteen expulsions after the planned rescue is not carried out, Y2V09 account of last year and its three expulsions, Y2V09 surprise at the grievance of Kiriyama]
  evidence: ['COTE:Y2V04:spine19:para0055', 'COTE:Y2V04:spine19:para0066', 'COTE:Y2V04.5:spine12:para0193', 'COTE:Y2V04.5:spine12:para0196', 'COTE:Y2V09:spine12:para0236', 'COTE:Y2V09:spine12:para0238', 'COTE:Y2V09:spine16:para0323', 'COTE:Y2V09:spine17:para0276', 'COTE:Y2V09:spine17:para0302', 'COTE:Y2V09:spine17:para0306']
  counterevidence: ['COTE:Y2V09:spine13:para0617']
  disconfirmed_by: He raises such a loss himself, with concern, before anyone else does
  epistemic_status: ANALYTICAL_INFERENCE
  tests: []
  span: {valid_from: Y2V04, valid_until: null, closed_by: null, evidence_through: Y2V09}
- id: R07
  revises: null
  trigger: 'Alone, after his last contest is over, with someone outside his rivalries whom he cannot talk out of attacking him (COTE:Y2V11:spine18:para0196, COTE:Y2V11:spine18:para0209, COTE:Y2V11:spine18:para0228)'
  appraisal: No verdict can be lost here, and what she says of him strikes him as deserved
  competing_priorities: [Image, Relief of speaking plainly]
  winning_priority: Relief of speaking plainly
  response_family: [Admits a limit in a few plain sentences, Gives small practical care, Ends the exchange lightly]
  excludes: [Long tearful confession, Using the admission to win sympathy]
  counterconditions: [An audience of his year is present, The listener is a rival whose judgment he wants]
  alternatives: [Exhaustion after the camp, Keeping a dangerous person calm]
  characteristic_error: UNKNOWN
  relationship_scope: general
  mode: MIXED
  support_class: BOUNDED_EXTRAPOLATION
  maturity: OBSERVED
  occurrences: [Y2V11 night in the dining hall]
  evidence: ['COTE:Y2V11:spine18:para0253', 'COTE:Y2V11:spine18:para0255', 'COTE:Y2V11:spine18:para0263', 'COTE:Y2V11:spine18:para0264', 'COTE:Y2V11:spine18:para0284']
  disconfirmed_by: Another such private scene in which he only boasts or manipulates
  epistemic_status: ANALYTICAL_INFERENCE
  counterevidence: []
  tests: []
  span: {valid_from: Y2V11, valid_until: null, closed_by: null, evidence_through: Y2V11}
knowledge:
- id: K01
  proposition: Ayanokoji has real and exceptional ability
  state: knows
  route: Island confrontation, sources in his year, later meetings
  from: Own observation
  false_belief: false
  evidence: ['COTE:Y2V04:spine18:para0279', 'COTE:Y2V09:spine11:para0026']
  span: {valid_from: Y2V04, valid_until: null, closed_by: null, evidence_through: Y2V09}
- id: K06
  proposition: Ayanokoji looks an ordinary student apart from his running, but Horikita Manabu rates him above every other first-year, so there must be something in him
  state: 'believes; trusts the judgment of Manabu and presses him for the reason. Speaks half in jest of Ayanokoji as a playmate for the dull year after Manabu graduates; Manabu remains the person he wants to beat'
  route: 'The sports festival relay, talk about Manabu, his own look at Ayanokoji in the winter holiday; asks Hashimoto at the camp'
  from: Y1V07.5
  false_belief: false
  evidence: ['COTE:Y1V07.5:spine14:para0477', 'COTE:Y1V07.5:spine14:para0484', 'COTE:Y1V07.5:spine14:para0493', 'COTE:Y1V07.5:spine14:para0495', 'COTE:Y1V08:spine16:para0356 to COTE:Y1V08:spine16:para0367']
  span: {valid_from: Y1V07.5, valid_until: Y2V04, closed_by: Y2V04, evidence_through: Y1V08}
- id: K02
  proposition: Horikita Manabu rejects applicants for their class label
  state: states what he knows to be untrue
  route: Lie told to Ichinose
  from: Himself
  false_belief: false
  evidence: ['COTE:Y1V09:spine10:para0065', 'COTE:Y1V09:spine10:para0067', 'COTE:Y1V09:spine10:para0069']
  span: {valid_from: Y1V09, valid_until: null, closed_by: null, evidence_through: Y1V09}
- id: K03
  proposition: Every ticket holder cares only about his own graduation
  state: believed, then corrected
  route: Assumption about Kiriyama and others
  from: Himself
  false_belief: true
  evidence: ['COTE:Y2V09:spine17:para0276']
  span: {valid_from: Y2V09, valid_until: Y2V09, closed_by: Y2V09, evidence_through: Y2V09}
- id: K04
  proposition: The past of Ichinose, including shoplifting
  state: knows
  route: Her own account, prompted by information from her homeroom teacher
  from: Ichinose and her teacher
  false_belief: false
  evidence: ['COTE:Y1V09:spine10:para0088', 'COTE:Y2V09:spine17:para0261']
  span: {valid_from: Y1V09, valid_until: null, closed_by: null, evidence_through: Y2V09}
- id: K05
  proposition: The upbringing of Ayanokoji and who trained him
  state: 'UNKNOWN: no scene shows him learning it'
  route: none shown
  from: none
  false_belief: false
  evidence: ['COTE:Y2V04:spine18:para0307']
  span: {valid_from: Y2V04, valid_until: null, closed_by: null, evidence_through: Y2V04}
relationships:
- id: D01
  toward: COTE_CHAR_HORIKITA_MANABU
  trust: High regard, no intimacy
  leverage_and_dependence: Until Manabu graduates (Y1V11.5) depends on him for the acknowledgment nobody else can give
  disclosure: Partial; respect shown through needling politeness
  refusal_capacity: Accepts limits in words, may break them for effect
  modifies: [R01 strongest here, R03 broken once here (Y1V08)]
  evidence: ['COTE:Y1V08:spine18:para0320', 'COTE:Y1V11.5:spine12:para0988', 'COTE:Y1V11.5:spine12:para1064', 'COTE:Y2V09:spine11:para0024']
  span: {valid_from: Y1V08, valid_until: null, closed_by: null, evidence_through: Y2V09}
- id: D02
  toward: COTE_CHAR_AYANOKOJI_KIYOTAKA
  trust: Grows from none (Y2V04.5) to wary respect (from Y2V07); carries his message faithfully (Y2V11)
  leverage_and_dependence: Tries leverage through surveillance and friends; needs his consent to a contest
  disclosure: High near the end (Y2V11), though not the night admission
  refusal_capacity: Can refuse, rarely wishes to
  modifies: [R01, R03 performed without quibble]
  evidence: ['COTE:Y2V04.5:spine14:para1092', 'COTE:Y2V07:spine11:para0913', 'COTE:Y2V07:spine11:para1024', 'COTE:Y2V11:spine17:para0422', 'COTE:Y2V11:spine17:para0427', 'COTE:Y2V11:spine17:para0433',
    'COTE:Y2V11:spine17:para0443']
  span: {valid_from: Y2V04.5, valid_until: null, closed_by: null, evidence_through: Y2V11}
- id: D03
  toward: COTE_CHAR_ICHINOSE_HONAMI
  trust: Confident of her dependence (Y1V10)
  leverage_and_dependence: Holds office, money and her secret
  disclosure: Withholds his own reason while taking hers, promises secrecy, and passes her secret to Sakayanagi (Y1V09)
  refusal_capacity: Lets her delay (Y1V10) and resign (Y2V09)
  modifies: [R03, R05]
  evidence: ['COTE:Y1V09:spine10:para0097', 'COTE:Y1V09:spine11:para0051', 'COTE:Y1V09:spine11:para0069', 'COTE:Y1V09:spine10:para0051', 'COTE:Y1V09:spine10:para0085', 'COTE:Y1V10:spine17:para0275', 'COTE:Y1V10:spine17:para0296', 'COTE:Y2V04.5:spine14:para1058', 'COTE:Y2V09:spine12:para0514']
  span: {valid_from: Y1V09, valid_until: null, closed_by: null, evidence_through: Y2V09}
- id: D04
  toward: COTE_CHAR_ASAHINA_NAZUNA
  trust: Highest ordinary trust shown
  leverage_and_dependence: She lives under his system but speaks freely
  disclosure: Everyday, joking; dismisses questions about it from others
  refusal_capacity: Tells her to stay out and usually lets her stay
  modifies: [R06 weaker if she is the one at risk]
  evidence: ['COTE:Y1V11.5:spine12:para1069', 'COTE:Y1V11.5:spine12:para1070', 'COTE:Y2V11:spine13:para0434', 'COTE:Y2V11:spine13:para0508', 'COTE:Y2V11:spine13:para0585', 'COTE:Y2V11:spine13:para0588',
    'COTE:Y2V11:spine18:para0196']
  span: {valid_from: Y1V11.5, valid_until: null, closed_by: null, evidence_through: Y2V11}
- id: D05
  toward: COTE_CHAR_KIRIYAMA_IKUTO
  trust: Functional; he knows he is disliked
  leverage_and_dependence: Holds his ticket
  disclosure: Little; overrides his objections
  refusal_capacity: High until the hearing in Y2V09
  modifies: [R06 exposed here]
  evidence: ['COTE:Y2V04:spine18:para0249', 'COTE:Y2V09:spine12:para0306', 'COTE:Y2V09:spine12:para0308', 'COTE:Y2V09:spine17:para0276', 'COTE:Y2V09:spine17:para0318']
  span: {valid_from: Y2V04, valid_until: null, closed_by: null, evidence_through: Y2V09}
- id: D06
  toward: COTE_CHAR_HORIKITA_SUZUNE
  trust: Rises with her performance in office from Y2V09
  leverage_and_dependence: First senior and patron, from Y2V09 subject to her ruling
  disclosure: Direct, slightly teasing
  refusal_capacity: Chooses to yield (Y2V09)
  modifies: [R04]
  evidence: ['COTE:Y2V02:spine12:para0173', 'COTE:Y2V02:spine12:para0205', 'COTE:Y2V02:spine12:para0213', 'COTE:Y2V09:spine13:para0607', 'COTE:Y2V09:spine17:para0308', 'COTE:Y2V09:spine17:para0324']
  span: {valid_from: Y2V02, valid_until: null, closed_by: null, evidence_through: Y2V09}
- id: D07
  toward: COTE_CHAR_KIRYUIN_FUKA
  trust: Limited; expects no cooperation and gets blunt truth
  leverage_and_dependence: Almost none either way
  disclosure: Banter with real questions inside it
  refusal_capacity: Brushes off her advice
  modifies: ['R01 inactive: he no longer seeks a verdict from her']
  evidence: ['COTE:Y2V02:spine14:para0883', 'COTE:Y2V02:spine14:para0894', 'COTE:Y2V02:spine14:para0926', 'COTE:Y2V02:spine14:para0929', 'COTE:Y2V06:spine16:para0130', 'COTE:Y2V09:spine17:para0132',
    'COTE:Y2V12:spine14:para0016']
  span: {valid_from: Y2V02, valid_until: null, closed_by: null, evidence_through: Y2V12}
ordinary_life:
- id: P01
  item: 'Leisure in company: karaoke, swimming, ball games, cards'
  category: REPEATED_VOLUNTARY_CHOICE
  audience_and_constraint: Friends of his year or juniors; he sets the tone
  occurrences: [Y1V07.5, Y1V08, Y2V03]
  evidence: ['COTE:Y1V07.5:spine14:para0473', 'COTE:Y1V08:spine12:para0326', 'COTE:Y1V08:spine12:para0337', 'COTE:Y2V03:spine16:para0223', 'COTE:Y2V03:spine16:para0226']
  span: {valid_from: Y1V07.5, valid_until: null, closed_by: null, evidence_through: Y2V03}
- id: P02
  item: Soccer kept as a pleasure after leaving the club
  category: REPEATED_VOLUNTARY_CHOICE
  audience_and_constraint: Coaches the team informally; says it can be played anywhere
  occurrences: [Y1V05, Y1V08 statement]
  evidence: ['COTE:Y1V05:spine22:para0196', 'COTE:Y1V08:spine12:para0388']
  span: {valid_from: Y1V05, valid_until: null, closed_by: null, evidence_through: Y1V08}
- id: P03
  item: Fills the council room with his own things
  category: SITUATIONAL_CHOICE
  audience_and_constraint: As new president
  occurrences: [Y1V09]
  evidence: ['COTE:Y1V09:spine11:para0006']
  span: {valid_from: Y1V09, valid_until: null, closed_by: null, evidence_through: Y1V09}
- id: P04
  item: Dislike of flattery and put-on sweetness in women
  category: EXPLICIT_PREFERENCE
  audience_and_constraint: Said to brush off Amasawa
  occurrences: [Y2V11]
  evidence: ['COTE:Y2V11:spine13:para0595']
  span: {valid_from: Y2V11, valid_until: null, closed_by: null, evidence_through: Y2V11}
- id: P05
  item: Food, home habits, family, reading
  category: UNKNOWN
  audience_and_constraint: Never shown
  occurrences: []
  evidence: ['COTE:Y2V06:spine12:para0511']
  span: {valid_from: Y2V06, valid_until: null, closed_by: null, evidence_through: Y2V06}
written_speech:
- id: V01
  recipient_or_mode: Juniors and peers in private
  self_reference: 俺
  address: おまえ; given name for women he claims or likes, surname for men
  register: Loose masculine endings such as ぜ and さ; teasing first, real question second
  under_stress: 'Short: click of the tongue, a bare admission, or あ? when challenged'
  would_be_wrong: [Humble polite speech to juniors, Constant shouting, Long self-justification]
  voice_coverage: A_B
  voice_permission: VOICE_REALIZATION_BOUNDED
  evidence: ['COTE:Y1V08:spine12:para0321 to COTE:Y1V08:spine12:para0343', 'COTE:Y2V02:spine12:para0205', 'COTE:Y2V02:spine12:para0241', 'COTE:Y2V04:spine18:para0310', 'COTE:Y2V09:spine17:para0302', 'COTE:Y2V11:spine17:para0427']
  span: {valid_from: Y1V08, valid_until: null, closed_by: null, evidence_through: Y2V11}
- id: V02
  recipient_or_mode: Horikita Manabu and other seniors
  self_reference: 俺
  address: 堀北先輩
  register: Sporty politeness with ッス and スか; compliments with an edge
  under_stress: Laughs and explains more
  would_be_wrong: [Plain rude forms to Manabu, Reverent formality without needling]
  voice_coverage: A_B
  voice_permission: VOICE_REALIZATION_BOUNDED
  evidence: ['COTE:Y1V08:spine11:para0676', 'COTE:Y1V08:spine11:para0693', 'COTE:Y1V08:spine18:para0316', 'COTE:Y1V11.5:spine12:para0982']
  span: {valid_from: Y1V08, valid_until: null, closed_by: null, evidence_through: Y1V11.5}
- id: V03
  recipient_or_mode: Public speech as president
  self_reference: 私
  address: The assembly
  register: Complete formal sentences; provocation kept for the end
  under_stress: UNKNOWN
  would_be_wrong: [Slang on the platform]
  voice_coverage: B
  voice_permission: VOICE_REGISTER_ONLY
  evidence: ['COTE:Y1V06:spine11:para0017', 'COTE:Y1V06:spine11:para0021', 'COTE:Y2V04.5:spine15:para0040']
  span: {valid_from: Y1V06, valid_until: null, closed_by: null, evidence_through: Y2V04.5}
- id: V04
  recipient_or_mode: Interior monologue
  self_reference: 俺
  address: none
  register: Bare short declaratives; questions to himself; no performing particles
  under_stress: Breaks off
  would_be_wrong: [Boasting inwardly as he does aloud]
  voice_coverage: B
  voice_permission: VOICE_REGISTER_ONLY
  evidence: ['COTE:Y2V09:spine11:para0002', 'COTE:Y2V09:spine11:para0029', 'COTE:Y2V09:spine11:para0030', 'COTE:Y2V09:spine11:para0035']
  span: {valid_from: Y2V09, valid_until: null, closed_by: null, evidence_through: Y2V09}
abilities:
- id: A01
  capacity: Large-scale organization of people and money
  demonstrated: true
  limits: Poor sense of hidden resentment
  willingness: High when a contest interests him; otherwise neglect
  evidence: ['COTE:Y1V08:spine18:para0380 to COTE:Y1V08:spine18:para0383', 'COTE:Y2V04:spine18:para0275', 'COTE:Y2V04:spine18:para0284', 'COTE:Y2V09:spine16:para0348', 'COTE:Y2V09:spine17:para0276', 'COTE:Y2V07:spine11:para0683']
  span: {valid_from: Y1V08, valid_until: null, closed_by: null, evidence_through: Y2V09}
- id: A02
  capacity: Inference from small signs
  demonstrated: true
  limits: Misses the exact rank; dulled by contempt
  willingness: Shows it off
  evidence: ['COTE:Y1V08:spine11:para0728', 'COTE:Y2V04:spine18:para0260', 'COTE:Y2V04:spine18:para0268']
  span: {valid_from: Y1V08, valid_until: null, closed_by: null, evidence_through: Y2V04}
- id: A03
  capacity: Athletic and academic excellence
  demonstrated: true
  limits: Overpowered at once by Ayanokoji in a fight (Y2V04)
  willingness: High in public
  evidence: ['COTE:Y1V05:spine22:para0200', 'COTE:Y2V04.5:spine12:para0068', 'COTE:Y2V06:spine16:para0105', 'COTE:Y2V04:spine18:para0332']
  span: {valid_from: Y1V05, valid_until: null, closed_by: null, evidence_through: Y2V06}
- id: A04
  capacity: Sound routine administration
  demonstrated: true
  limits: Could not overturn decisions of the school
  willingness: Steady
  evidence: ['COTE:Y2V02:spine14:para0632', 'COTE:Y2V09:spine12:para0548', 'COTE:Y2V09:spine13:para0617']
  span: {valid_from: Y2V02, valid_until: null, closed_by: null, evidence_through: Y2V09}
stress:
- load: Threat and physical attack by Ayanokoji
  observed_change: Fear, then self-command and renewed challenge
  recovery: Turns to surveillance and pressure
  singular: true
  evidence: ['COTE:Y2V04:spine18:para0312', 'COTE:Y2V04:spine18:para0314', 'COTE:Y2V04:spine18:para0327', 'COTE:Y2V04.5:spine14:para1092']
  span: {valid_from: Y2V04, valid_until: null, closed_by: null, evidence_through: Y2V04.5}
- load: Collapse of the council election wager
  observed_change: Irritation and a petty extra task for Ayanokoji
  recovery: Immediate practical arrangements
  singular: true
  evidence: ['COTE:Y2V09:spine12:para0541', 'COTE:Y2V09:spine12:para0548', 'COTE:Y2V09:spine12:para0578', 'COTE:Y2V09:spine12:para0581']
  span: {valid_from: Y2V09, valid_until: null, closed_by: null, evidence_through: Y2V09}
- load: Final loss to Ayanokoji and the end of school contests
  observed_change: Emptiness, reflection, less anger
  recovery: Restates that he will go on competing
  singular: true
  evidence: ['COTE:Y2V11:spine17:para0411', 'COTE:Y2V11:spine17:para0422', 'COTE:Y2V11:spine18:para0249', 'COTE:Y2V11:spine18:para0262']
  span: {valid_from: Y2V11, valid_until: null, closed_by: null, evidence_through: Y2V11}
negative_constraints:
- id: N01
  unlikely: Giving up competition after insight or defeat
  basis: REFUSAL
  scope: General
  evidence: ['COTE:Y2V11:spine18:para0260', 'COTE:Y2V11:spine18:para0262', 'COTE:Y2V11:spine17:para0449']
  span: {valid_from: Y2V11, valid_until: null, closed_by: null, evidence_through: Y2V11}
- id: N02
  unlikely: Using the Class A privilege to enter university
  basis: REFUSAL
  scope: His stated plan; outcome unseen
  evidence: ['COTE:Y2V11:spine13:para0404', 'COTE:Y2V11:spine13:para0410']
  span: {valid_from: Y2V11, valid_until: null, closed_by: null, evidence_through: Y2V11}
- id: N03
  unlikely: Seeking the expulsion of Manabu himself
  basis: AVERSION
  scope: Year 1; he wanted to go on meeting him
  evidence: ['COTE:Y1V08:spine18:para0320']
  span: {valid_from: Y1V08, valid_until: null, closed_by: null, evidence_through: Y1V08}
- id: N04
  unlikely: Disputing a wager he has lost by the agreed count
  basis: REPEATED_CHOICE_AGAINST
  scope: Lost wagers and rulings; the only full wager is Y2V11
  evidence: ['COTE:Y2V11:spine17:para0381', 'COTE:Y2V11:spine17:para0427', 'COTE:Y2V09:spine17:para0322']
  span: {valid_from: Y2V09, valid_until: null, closed_by: null, evidence_through: Y2V11}
- id: N05
  unlikely: Thanking a rival in plain words
  basis: REFUSAL
  scope: Ayanokoji after the camp
  evidence: ['COTE:Y2V11:spine19:para0008']
  span: {valid_from: Y2V11, valid_until: null, closed_by: null, evidence_through: Y2V11}
counterexamples:
- id: X01
  against: R03
  conduct: Breaks the promise not to involve outsiders
  resolution: A deliberate, declared expenditure of credit. It is not the only breach, since he also broke his promise of secrecy to Ichinose (COTE:Y1V09:spine11:para0069); the rule therefore covers public terms only
  evidence: ['COTE:Y1V08:spine11:para0717', 'COTE:Y1V08:spine11:para0720', 'COTE:Y1V08:spine18:para0329']
  span: {valid_from: Y1V08, valid_until: null, closed_by: null, evidence_through: Y1V09}
- id: X02
  against: R05
  conduct: Admits council applicants without caring why they come
  resolution: The claim appears only when the person interests him
  evidence: ['COTE:Y2V02:spine12:para0171', 'COTE:Y2V02:spine12:para0173']
  span: {valid_from: Y2V02, valid_until: null, closed_by: null, evidence_through: Y2V02}
- id: X03
  against: R04
  conduct: Offers Kiryuin a wager for the price of a ticket after agreeing to restrict pooled money
  resolution: Unaccepted and possibly banter; it limits any claim that the ruling reformed him
  evidence: ['COTE:Y2V09:spine17:para0319', 'COTE:Y2V09:spine17:para0322', 'COTE:Y2V11:spine13:para0546']
  span: {valid_from: Y2V09, valid_until: null, closed_by: null, evidence_through: Y2V11}
- id: X04
  against: R01
  conduct: Says he has finished with Ayanokoji after the sports festival
  resolution: He was still preparing moves, as his reaction in the council room shows (Y2V07)
  evidence: ['COTE:Y2V06:spine16:para0139', 'COTE:Y2V07:spine11:para1014', 'COTE:Y2V07:spine11:para1017', 'COTE:Y2V07:spine11:para1021']
  span: {valid_from: Y2V06, valid_until: null, closed_by: null, evidence_through: Y2V07}
scenario_permissions:
- domain: Canonical school encounter
  permission: PORTABLE_BOUNDED
  voice_permission: VOICE_REALIZATION_BOUNDED
  reason: Many scenes with juniors, seniors and equals
  evidence: ['COTE:Y2V09:spine12:para0595', 'COTE:Y2V11:spine13:para0400']
  span: {valid_from: Y2V09, valid_until: null, closed_by: null, evidence_through: Y2V11}
- domain: Ordinary social life
  permission: CONTEXT_ANCHORED
  voice_permission: VOICE_REGISTER_ONLY
  reason: Leisure in company only; home and family unseen
  evidence: ['COTE:Y2V03:spine16:para0226']
  span: {valid_from: Y2V03, valid_until: null, closed_by: null, evidence_through: Y2V03}
- domain: High-stakes strategy
  permission: PORTABLE_BOUNDED
  voice_permission: VOICE_REALIZATION_BOUNDED
  reason: Repeated, with method and failures shown; assumes he holds comparable resources
  evidence: ['COTE:Y2V04:spine18:para0275', 'COTE:Y2V11:spine13:para0497']
  span: {valid_from: Y2V04, valid_until: null, closed_by: null, evidence_through: Y2V11}
- domain: Intimate or romantic
  permission: ABSTAIN_CHARACTER_SPECIFIC
  voice_permission: VOICE_ABSTAIN
  reason: Only a coercive proposal and banter are depicted. He is a student and sexual content is excluded outright
  evidence: ['COTE:Y1V10:spine17:para0275', 'COTE:Y2V11:spine13:para0588']
  span: {valid_from: Y1V10, valid_until: null, closed_by: null, evidence_through: Y2V11}
- domain: Transfer to another setting or to university
  permission: STRUCTURAL_ONLY
  voice_permission: VOICE_PARAPHRASE_ONLY
  reason: Nothing shows him without rank, points or an audience
  evidence: ['COTE:Y2V11:spine17:para0433']
  span: {valid_from: Y2V11, valid_until: null, closed_by: null, evidence_through: Y2V11}
abstention:
- question: Did he enter his chosen university and meet Manabu again?
  missing_evidence: No report after graduation
  gate: null
  would_resolve: A dated later report
  evidence: ['COTE:Y2V11:spine13:para0418', 'COTE:Y3V05:spine12:para0813']
  span: {valid_from: Y2V11, valid_until: null, closed_by: null, evidence_through: Y3V05}
- question: Why was he placed in Class B?
  missing_evidence: He says he confessed the cause and refuses to state it
  gate: null
  would_resolve: His own or a teacher account
  evidence: ['COTE:Y1V09:spine10:para0080', 'COTE:Y1V09:spine10:para0085']
  span: {valid_from: Y1V09, valid_until: null, closed_by: null, evidence_through: Y1V09}
- question: Was his feeling for Ichinose sincere?
  missing_evidence: Narration gives possession as the motive; his later claim is ambiguous
  gate: null
  would_resolve: Interior access during Y1V10 or later
  evidence: ['COTE:Y1V09:spine10:para0051', 'COTE:Y1V10:spine17:para0285']
  span: {valid_from: Y1V09, valid_until: null, closed_by: null, evidence_through: Y1V10}
- question: Could his system give individual mobility without patronage?
  missing_evidence: Tickets depended on his approval; the final allocation is unseen. The register records an answer by revelation; this model adds nothing to it
  gate: Y1H-030
  would_resolve: The final list and terms of transfers
  evidence: ['COTE:Y2V09:spine16:para0341', 'COTE:Y2V09:spine16:para0343', 'COTE:Y2V09:spine16:para0346']
  span: {valid_from: Y2V09, valid_until: null, closed_by: null, evidence_through: Y2V09}
- question: Did he mean to shield Ichinose when Kiryuin denounced shoplifting?
  missing_evidence: Only the reading of Ayanokoji
  gate: null
  would_resolve: His own statement
  evidence: ['COTE:Y2V09:spine12:para0461', 'COTE:Y2V09:spine12:para0463']
  span: {valid_from: Y2V09, valid_until: null, closed_by: null, evidence_through: Y2V09}
```

## Notes for use

The commonest failure will be to play him as a sneering seducer. He is usually relaxed, often helpful, and dangerous because the help comes with a claim. The opposite failure is to let the last scenes redeem the whole. He never apologizes to Ichinose or for Tachibana, and he goes on wanting to be first.

Rules R04 and R07 are single-occurrence rules. Statements by Ayanokoji about his motives have been used only where his own words or conduct agree. The registry entity is cited as it stands; no Year 1 or Year 2 hypothesis is closed here.
