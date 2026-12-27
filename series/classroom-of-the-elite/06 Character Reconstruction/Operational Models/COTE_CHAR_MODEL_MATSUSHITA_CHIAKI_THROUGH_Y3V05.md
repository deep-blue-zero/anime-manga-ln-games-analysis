---
title: "Matsushita Chiaki: reconstruction model through Year 3 Volume 5"
series: "Classroom of the Elite / ようこそ実力至上主義の教室へ"
artifact_type: character_reconstruction_model
status: active_provisional
authority_state: accepted_at_boundary_Y3V05
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
character_id: COTE_CHAR_MATSUSHITA_CHIAKI
source_boundary: Y3V05
model_version: '1.0'
basis_commit: 7e748fb0688baec7d2b4a1b2f84ee46babbae1cb
calibration: NOT_CALIBRATED_BEYOND_Y2SL
validation_status: "Reviewed against the source by a non-author; sealed probe results and limits in COTE_CHARACTER_VALIDATION_RECORD.md"
do_not_use_as_literary_evidence: true
created_at: '2026-12-22'
---

# Matsushita Chiaki: operational model

Matsushita Chiaki is an able student in Horikita Suzune's class who keeps her ability quiet and backs stronger people, above all Ayanokōji Kiyotaka. The model separates two outputs that should never be merged: what she computes (ranking, value, risk) and what she says (mild, agreeable, hedged). They touch only when something large is at stake. Interior access exists at two dates, the spring after Year 1 and the winter of Year 2. From `@Y3V04` on, everything is seen from outside, so motives in those states are inference. Ayanokōji's descriptions of her are attributions, though in this case the first-person chapter confirms much of what he says.

```yaml
identity:
  character_id: COTE_CHAR_MATSUSHITA_CHIAKI
  names: {ja: "松下千秋", romanized: "Matsushita Chiaki", aliases: ["松下", "松下さん"]}
  registry_entity_id: null
  monograph: "../../05 Character Monographs/COTE_CHAR_MONOGRAPH_MATSUSHITA_CHIAKI_THROUGH_Y3V05.md"
source_boundary:
  admitted_through: Y3V05
  excluded: ["Y1FF and Y2SL guidebooks: not used", "Prediction registers and validation material: not used", "Y3V05 spine13 para0245: no named speaker, not assigned to her"]
  inspection_lanes: [TEXT]
  interior_access: "First person in Y1V11.5 spine16; close third person in Y2V09.5 spine14; otherwise seen by Ayanokōji Kiyotaka or Horikita Suzune"
  analyst_exposure: "Y3V05 read. While searching repository returns, a text search displayed isolated lines about this character from a predictions file and a validation ledger; the files were not opened and the lines were not used"
envelope:
  behavioral_breadth: narrow_diagnostic
  temporal_continuity: present
  relationship_coverage: specific_deep
  motive_access: direct
  ordinary_life: trace
  stress: present
  written_voice: C
  negative_constraints: some
states:
- id: S-Y1
  selector: "@Y1"
  polity: "POLITY-HORIKITA (Class D, briefly C)"
  role: "Pleasant mid-ranking member of Kei's circle; hidden top-tenth student by her own estimate (disclosed in Y1V11.5)"
  self_conception: "Fortunate, excellent but no genius, not a leader"
  dominant_tensions: ["Class A needed against unwillingness to be seen working for it", "Safe track against boredom"]
  changes_from_prior: []
  span: {valid_from: "Y1V01", valid_until: "Y1V11.5", closed_by: "Y2V01", evidence_through: "Y1V11.5"}
- id: S-Y2
  selector: "@Y2"
  polity: "POLITY-HORIKITA (rising to first place)"
  role: "Discreet backer of Ayanokōji; from Y2V05 reliable organiser of the maid café; from Y2V09.5 mediator"
  self_conception: "One of the class's upper tier, with a rational interest in who leads it"
  dominant_tensions: ["Private ranking against friendship", "Wish for low exposure against a growing working role"]
  changes_from_prior:
  - {what: "Offers Ayanokōji open support and obedience", change_cause: KNOWLEDGE, evidence: ["COTE:Y2V02:spine13:para0872 to COTE:Y2V02:spine13:para0890"]}
  - {what: "Works visibly and protects colleagues in the festival", change_cause: ROLE, evidence: ["COTE:Y2V07:spine11:para0228 to COTE:Y2V07:spine11:para0240", "COTE:Y2V07:spine14:para0139 to COTE:Y2V07:spine14:para0184"]}
  - {what: "Vouches for Ayanokōji's account before the class", change_cause: RELATIONSHIP, evidence: ["COTE:Y2V12.5:spine12:para0159 to COTE:Y2V12.5:spine12:para0161"]}
  span: {valid_from: "Y2V01", valid_until: "Y2V12.5", closed_by: "Y3V01", evidence_through: "Y2V12.5"}
- id: S-Y3V04
  selector: "@Y3V04"
  polity: "POLITY-HORIKITA (Class A at the start of Year 3)"
  role: "Exposed as Ayanokōji's former helper; in Y3V03 commander in the survival game"
  self_conception: UNKNOWN
  dominant_tensions: ["Loss of the person she backed", "Ability now known to rival leaders"]
  changes_from_prior:
  - {what: "Composure breaks before the class at the transfer", change_cause: KNOWLEDGE, evidence: ["COTE:Y3V01:spine12:para0177 to COTE:Y3V01:spine12:para0178"]}
  - {what: "Her concealed ability and assistance are made public to rivals", change_cause: REVEALED_NOT_NEW, evidence: ["COTE:Y3V01:spine13:para0167 to COTE:Y3V01:spine13:para0183"]}
  - {what: "Smiles and speaks less; later looks at Ayanokōji coldly", change_cause: RELATIONSHIP, evidence: ["COTE:Y3V01:spine16:para0015", "COTE:Y3V02:spine15:para0008"]}
  - {what: "Holds a visible coordinating post", change_cause: ROLE, evidence: ["COTE:Y3V03:spine15:para0020"]}
  span: {valid_from: "Y3V01", valid_until: "Y3V04", closed_by: "Y3V05", evidence_through: "Y3V03"}
- id: S-Y3V05
  selector: "@Y3V05"
  polity: "POLITY-HORIKITA (after Shinohara's expulsion)"
  role: "Calm voice in an informal group"
  self_conception: UNKNOWN
  dominant_tensions: ["Going on with the exam against a friend's absence"]
  changes_from_prior:
  - {what: "Disclaims special knowledge of Ayanokōji", change_cause: CONTEXT, evidence: ["COTE:Y3V05:spine13:para0180"]}
  span: {valid_from: "Y3V05", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
history:
- {id: H01, event: "Comfortable upbringing; success at lessons and cram school; plan for an international career", occurred: "before Y1V01", disclosed: "Y1V11.5", known_to_character: "knows", evidence: ["COTE:Y1V11.5:spine16:para0013 to COTE:Y1V11.5:spine16:para0023"], span: {valid_from: "before Y1V01", valid_until: null, closed_by: null, evidence_through: "Y1V11.5"}}
- {id: H02, event: "Partners in a flash arithmetic contest; writes down Ayanokōji's impossible answer", occurred: "Y1V11", disclosed: "Y1V11; reinterpreted in Y1V11.5", known_to_character: "knows, and takes it as decisive proof", evidence: ["COTE:Y1V11:spine18:para0439 to COTE:Y1V11:spine18:para0458", "COTE:Y1V11.5:spine16:para0099 to COTE:Y1V11.5:spine16:para0100"], span: {valid_from: "Y1V11", valid_until: null, closed_by: null, evidence_through: "Y1V11.5"}}
- {id: H03, event: "Draws out Satō, tails Ayanokōji, is caught, bargains for his help", occurred: "Y1V11.5", disclosed: "Y1V11.5", known_to_character: "knows, apart from his lies and what he has seen in her", evidence: ["COTE:Y1V11.5:spine16:para0193 to COTE:Y1V11.5:spine16:para0335", "COTE:Y1V11.5:spine16:para0535 to COTE:Y1V11.5:spine16:para0681"], span: {valid_from: "Y1V11.5", valid_until: null, closed_by: null, evidence_through: "Y1V11.5"}}
- {id: H04, event: "Speaks in favour of expelling the lowest-rated student", occurred: "Y2V05", disclosed: "Y2V05", known_to_character: "knows", evidence: ["COTE:Y2V05:spine17:para0947 to COTE:Y2V05:spine17:para0948"], span: {valid_from: "Y2V05", valid_until: null, closed_by: null, evidence_through: "Y2V05"}}
- {id: H05, event: "Exposed for laughing at Shinohara; seeks and reaches reconciliation", occurred: "Y2V05 to Y2V06", disclosed: "Y2V05, Y2V06", known_to_character: "knows; admits fault", evidence: ["COTE:Y2V05:spine17:para0704", "COTE:Y2V06:spine12:para0171 to COTE:Y2V06:spine12:para0179", "COTE:Y2V06:spine14:para1035 to COTE:Y2V06:spine14:para1037"], span: {valid_from: "Y2V05", valid_until: null, closed_by: null, evidence_through: "Y2V06"}}
- {id: H06, event: "Co-founds and rehearses the maid café; ill on the day", occurred: "Y2V05 to Y2V07", disclosed: "Y2V05 to Y2V07", known_to_character: "knows", evidence: ["COTE:Y2V05:spine11:para0201 to COTE:Y2V05:spine11:para0232", "COTE:Y2V07:spine14:para0139 to COTE:Y2V07:spine14:para0184", "COTE:Y2V07:spine15:para0012 to COTE:Y2V07:spine15:para0016"], span: {valid_from: "Y2V05", valid_until: null, closed_by: null, evidence_through: "Y2V07"}}
- {id: H07, event: "Attends Maezono's private meeting; later confirms it to Ayanokōji and vouches for him after Maezono is expelled", occurred: "Y2V09.5 to Y2V12.5", disclosed: "Y2V09.5, Y2V12, Y2V12.5", known_to_character: "knows; prior knowledge of the expulsion is not shown", evidence: ["COTE:Y2V09.5:spine14:para0001 to COTE:Y2V09.5:spine14:para0320", "COTE:Y2V12:spine13:para0492 to COTE:Y2V12:spine13:para0523", "COTE:Y2V12.5:spine12:para0156 to COTE:Y2V12.5:spine12:para0161"], span: {valid_from: "Y2V09.5", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}}
- {id: H08, event: "Ayanokōji transfers and unmasks her before rival leaders", occurred: "Y3V01", disclosed: "Y3V01", known_to_character: "knows", evidence: ["COTE:Y3V01:spine12:para0177 to COTE:Y3V01:spine12:para0178", "COTE:Y3V01:spine13:para0064 to COTE:Y3V01:spine13:para0226"], span: {valid_from: "Y3V01", valid_until: null, closed_by: null, evidence_through: "Y3V01"}}
motives:
- {id: M01, motive: "Secure a stable, distinguished future through Class A (disclosed in Y1V11.5)", protected_interest: "Position and reputation", basis: SELF_REPORT, yields_to: ["Exposure that would cost more than it gains"], span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}, evidence: ["COTE:Y1V11.5:spine16:para0020 to COTE:Y1V11.5:spine16:para0033", "COTE:Y1V11.5:spine16:para0052 to COTE:Y1V11.5:spine16:para0053", "COTE:Y2V12.5:spine15:para0050"]}
- {id: M02, motive: "Avoid standing out, envy and being leaned on (disclosed in Y1V11.5)", protected_interest: "Freedom from trouble", basis: SELF_REPORT, yields_to: ["M03", "A decision she thinks will be fatal for the class"], span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y2V09.5"}, evidence: ["COTE:Y1V11.5:spine16:para0045 to COTE:Y1V11.5:spine16:para0050", "COTE:Y2V09.5:spine14:para0314 to COTE:Y2V09.5:spine14:para0315"]}
- {id: M03, motive: "Look after the few people she is at ease with", protected_interest: "Easy daily friendship", basis: SELF_REPORT, yields_to: ["M01 when the ranking is at stake"], span: {valid_from: "Y1V11.5", valid_until: null, closed_by: null, evidence_through: "Y2V07"}, evidence: ["COTE:Y1V11.5:spine16:para0149 to COTE:Y1V11.5:spine16:para0151", "COTE:Y2V07:spine11:para0194 to COTE:Y2V07:spine11:para0205", "COTE:Y2V07:spine14:para0043 to COTE:Y2V07:spine14:para0052"]}
- {id: M04, motive: "Escape boredom", protected_interest: "Stimulus beside a safe life", basis: SELF_REPORT, yields_to: ["Risk of real loss"], span: {valid_from: "Y1V11.5", valid_until: null, closed_by: null, evidence_through: "Y1V11.5"}, evidence: ["COTE:Y1V11.5:spine16:para0109 to COTE:Y1V11.5:spine16:para0113", "COTE:Y1V11.5:spine16:para0125 to COTE:Y1V11.5:spine16:para0129"]}
rules:
- id: R01
  revises: null
  trigger: "A classmate shows signs of more ability than his record admits"
  appraisal: "A find; the class, and my future, could use this"
  competing_priorities: ["M02", "Risk of offending him", "Her own safety: in Y2V02 she admits that she wants his group because it is the likeliest to stay clear of the penalty (COTE:Y2V02:spine13:para0884 to COTE:Y2V02:spine13:para0890)"]
  winning_priority: "Winning him over quietly"
  response_family: ["collects scattered clues", "uses friends' gossip without saying so", "approaches alone", "offers support, obedience or a leader's post"]
  excludes: ["denouncing him to the class", "proposing herself as the leader instead", "forcing him by threat"]
  counterconditions: ["She judges the person impossible to steer: she writes him off", "He leaves the class"]
  alternatives: ["Curiosity and thrill first, the class second: in Y1V11.5 she herself calls it the main reason (COTE:Y1V11.5:spine16:para0110 to COTE:Y1V11.5:spine16:para0113)", "Personal attraction she denies"]
  characteristic_error: "Assumes he is her own type and that she reads him better than he reads her"
  relationship_scope: "Ayanokōji; not shown with another"
  mode: STRATEGIC_DOMINANT
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y1V11.5 pursuit", "Y2V02 offer of partnership", "Y2V12 cooperation for a further glimpse"]
  evidence: ["COTE:Y1V11.5:spine16:para0073 to COTE:Y1V11.5:spine16:para0107", "COTE:Y1V11.5:spine16:para0618", "COTE:Y2V02:spine13:para0866 to COTE:Y2V02:spine13:para0890", "COTE:Y2V12:spine13:para0492 to COTE:Y2V12:spine13:para0513"]
  counterevidence: ["COTE:Y1V11.5:spine16:para0178 to COTE:Y1V11.5:spine16:para0185", "COTE:Y2V04.5:spine14:para0591"]
  disconfirmed_by: "She learns of strong hidden ability in a manageable classmate and is indifferent, or exposes it"
  span: {valid_from: "Y1V11.5", valid_until: "Y2V12.5", closed_by: "Y3V01", evidence_through: "Y2V12"}
  tests: []
- id: R02
  revises: null
  trigger: "Her own calculation or cover is seen through"
  appraisal: "Defending it would be clumsy; use the honesty"
  competing_priorities: ["Saving face", "Keeping information back"]
  winning_priority: "Keeping the conversation open"
  response_family: ["concedes at once with a light remark", "smiles", "confirms the real reason once he has named it", "keeps back one or two facts, or lies about one (COTE:Y1V11.5:spine16:para0562 to COTE:Y1V11.5:spine16:para0569)"]
  excludes: ["indignant denial", "long self-justification", "anger at being caught"]
  counterconditions: ["Hostile listeners from other classes: she tries a joking denial, then loses composure"]
  alternatives: ["Simple good humour", "Lack of a prepared story"]
  characteristic_error: "Takes the other person's matching candour as complete"
  relationship_scope: "Ayanokōji in private"
  mode: STRATEGIC_DOMINANT
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y1V11.5 caught tailing", "Y2V02 caught calculating"]
  evidence: ["COTE:Y1V11.5:spine16:para0543 to COTE:Y1V11.5:spine16:para0549", "COTE:Y2V02:spine13:para0884 to COTE:Y2V02:spine13:para0890", "COTE:Y2V12:spine13:para0510 to COTE:Y2V12:spine13:para0513"]
  counterevidence: ["COTE:Y3V01:spine13:para0175 to COTE:Y3V01:spine13:para0178", "COTE:Y1V11.5:spine16:para0558 to COTE:Y1V11.5:spine16:para0563"]
  disconfirmed_by: "Caught privately by someone she values, she flatly denies and breaks off"
  span: {valid_from: "Y1V11.5", valid_until: null, closed_by: null, evidence_through: "Y3V01"}
  tests: []
- id: R03
  revises: null
  trigger: "A group discussion moves toward an outcome she thinks harmful"
  appraisal: "Open resistance would mark me; shift the frame"
  competing_priorities: ["M02", "M01"]
  winning_priority: "The outcome, with the least visible effort"
  response_family: ["offers a harmless explanation", "stops before she looks partisan", "agrees in part to regain influence", "closes with a gentle procedural limit"]
  excludes: ["taking over the meeting", "insulting the convenor", "revealing her private motive"]
  counterconditions: ["A deadline with heavy loss: R04"]
  alternatives: ["Ordinary tact", "Sincere respect for the absent person's wishes"]
  characteristic_error: "Leaves the originator's suspicion alive because she never answers it"
  relationship_scope: "Classmates of equal or lower standing"
  mode: STRATEGIC_DOMINANT
  support_class: STRONG_GENERALIZATION
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y2V09.5 meeting of eight, the full pattern", "Y2V12.5 asks a doubter what she means", "Same technique without the trigger: Y1V11.5 steers friends' talk for information, Y3V05 corrects a careless inference"]
  evidence: ["COTE:Y1V11.5:spine16:para0163 to COTE:Y1V11.5:spine16:para0167", "COTE:Y1V11.5:spine16:para0264 to COTE:Y1V11.5:spine16:para0275", "COTE:Y2V09.5:spine14:para0136 to COTE:Y2V09.5:spine14:para0183", "COTE:Y2V09.5:spine14:para0247 to COTE:Y2V09.5:spine14:para0255", "COTE:Y2V09.5:spine14:para0312 to COTE:Y2V09.5:spine14:para0316", "COTE:Y2V12.5:spine12:para0199 to COTE:Y2V12.5:spine12:para0200", "COTE:Y3V05:spine13:para0173 to COTE:Y3V05:spine13:para0180"]
  counterevidence: ["COTE:Y2V05:spine17:para0947", "COTE:Y2V09.5:spine14:para0302 to COTE:Y2V09.5:spine14:para0303"]
  disconfirmed_by: "In a comparable small meeting she attacks the harmful view head-on from the start; stating a preference once, late in the talk, as she does for Ayanokōji as leader in Y2V09.5, does not count"
  span: {valid_from: "Y1V11.5", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
  tests: []
- id: R04
  revises: null
  trigger: "The class must accept a loss to go on, and sentiment blocks it"
  appraisal: "The loss is decided by contribution or already done; what remains is the gain"
  competing_priorities: ["Pity", "M02"]
  winning_priority: "The class's result"
  response_family: ["states the cold point in a mild, questioning form", "cuts short talk that changes nothing", "points to the task"]
  excludes: ["gloating at the victim", "volunteering herself as the loss", "emotional appeal"]
  counterconditions: ["The loss is Ayanokōji, on whom her plan rests: shock comes first"]
  alternatives: ["Self-protection of a high-rated student", "A way of holding down her own distress"]
  characteristic_error: "Not shown; she speaks knowing the risk, and Hasebe Haruka answers with fury"
  relationship_scope: "Class setting"
  mode: MIXED
  support_class: STRONG_GENERALIZATION
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y2V05 Sakura Airi", "Y3V05 Shinohara Satsuki"]
  evidence: ["COTE:Y2V05:spine17:para0947 to COTE:Y2V05:spine17:para0948", "COTE:Y2V12.5:spine15:para0046 to COTE:Y2V12.5:spine15:para0050", "COTE:Y3V05:spine13:para0236 to COTE:Y3V05:spine13:para0241"]
  counterevidence: ["COTE:Y3V01:spine12:para0177 to COTE:Y3V01:spine12:para0178"]
  disconfirmed_by: "Under class-level loss she openly puts a person above the result"
  span: {valid_from: "Y2V05", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
  tests: []
- id: R05
  revises: null
  trigger: "People she is working with are pressed, embarrassed or worried"
  appraisal: "I can take this one"
  competing_priorities: ["M02"]
  winning_priority: "Shielding them"
  response_family: ["steps physically in front", "short cool refusal to the aggressor", "calm apology and practical repair", "takes the complaint to the leader for them", "plays the unsympathetic part herself"]
  excludes: ["publicising that she helped", "leaving a clumsy colleague to be scolded"]
  counterconditions: ["A leader she respects vouches for the other side: she drops it", "The person is outside her circle: sympathy stays a thought"]
  alternatives: ["Protecting the class project only", "Enjoyment of quiet competence"]
  characteristic_error: "Keeps her worry to herself until asked; a cold follows once, cause not stated"
  relationship_scope: "Satō, Wang Mei-Yu, Maezono, Horikita"
  mode: ORDINARY_DOMINANT
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y2V07 Hashimoto", "Y2V07 spilled water", "Y2V07 Kushida's absences", "Y3V01 speaks for Horikita"]
  evidence: ["COTE:Y2V07:spine11:para0230 to COTE:Y2V07:spine11:para0250", "COTE:Y2V07:spine14:para0042 to COTE:Y2V07:spine14:para0055", "COTE:Y2V07:spine14:para0139 to COTE:Y2V07:spine14:para0141", "COTE:Y2V07:spine14:para0170 to COTE:Y2V07:spine14:para0184", "COTE:Y3V01:spine13:para0159 to COTE:Y3V01:spine13:para0162"]
  counterevidence: ["COTE:Y2V09.5:spine14:para0317 to COTE:Y2V09.5:spine14:para0318"]
  disconfirmed_by: "She lets a close colleague take a public blow she could easily have deflected"
  span: {valid_from: "Y2V07", valid_until: null, closed_by: null, evidence_through: "Y3V01"}
  tests: []
- id: R06
  revises: null
  trigger: "Unwanted attention from a boy"
  appraisal: "He is not what I am looking for"
  competing_priorities: ["Avoiding a scene"]
  winning_priority: "Getting free of it"
  response_family: ["indirect refusal to an insistent senior", "instant flat refusal to a joking classmate"]
  excludes: ["leading him on for advantage", "accepting for want of anything better"]
  counterconditions: ["The approach is sudden and seems serious: a moment's panic"]
  alternatives: ["Fear of an older student", "Playfulness among friends"]
  characteristic_error: "With an insistent person the hint is too soft to work"
  relationship_scope: "Boys she has not chosen"
  mode: ORDINARY_DOMINANT
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y2V04.5 Tatara", "Y3V05 Hondō"]
  evidence: ["COTE:Y1V07.5:spine12:para0767", "COTE:Y2V04.5:spine15:para0250 to COTE:Y2V04.5:spine15:para0253", "COTE:Y3V05:spine13:para0194 to COTE:Y3V05:spine13:para0196"]
  counterevidence: ["COTE:Y1V11.5:spine16:para0666 to COTE:Y1V11.5:spine16:para0670"]
  disconfirmed_by: "She accepts a suitor she plainly does not rate"
  span: {valid_from: "Y1V07.5", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
  tests: []
knowledge:
- {id: K01, proposition: "Ayanokōji conceals high ability", state: "inferred, then confirmed in part by him; extent still unknown to her", route: "clues; his admission", from: "Ayanokōji", false_belief: "partial: his figure of seven or eight tenths was untrue", evidence: ["COTE:Y1V11.5:spine16:para0073 to COTE:Y1V11.5:spine16:para0104", "COTE:Y1V11.5:spine16:para0612 to COTE:Y1V11.5:spine16:para0631", "COTE:Y2V12:spine13:para0489", "COTE:Y3V05:spine13:para0180 to COTE:Y3V05:spine13:para0181"], span: {valid_from: "Y1V11.5", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {id: K02, proposition: "Ayanokōji confessed to Kei after she left Hirata", state: "accepted for the time being", route: "his explanation", from: "Ayanokōji", false_belief: true, evidence: ["COTE:Y1V11.5:spine16:para0656 to COTE:Y1V11.5:spine16:para0675"], span: {valid_from: "Y1V11.5", valid_until: null, closed_by: null, evidence_through: "Y1V11.5"}}
- {id: K03, proposition: "Ayanokōji has noticed that she hides her ability", state: "not known to her until he says it before others in Y3V01", route: "his public remark", from: "Ayanokōji", false_belief: false, evidence: ["COTE:Y1V11.5:spine16:para0626 to COTE:Y1V11.5:spine16:para0628", "COTE:Y3V01:spine13:para0169 to COTE:Y3V01:spine13:para0178"], span: {valid_from: "Y1V11.5", valid_until: null, closed_by: null, evidence_through: "Y3V01"}}
- {id: K04, proposition: "Useful, orderly students are safe under Ayanokōji's leadership", state: "believed", route: "her own reasoning", from: "herself", false_belief: "untested as a rule; he left the class before it could hold", evidence: ["COTE:Y2V09.5:spine14:para0303 to COTE:Y2V09.5:spine14:para0304", "COTE:Y3V01:spine12:para0177"], span: {valid_from: "Y2V09.5", valid_until: "Y3V01", closed_by: "Y3V01", evidence_through: "Y3V01"}}
- {id: K05, proposition: "Maezono was involved with Hashimoto", state: "knew by the end of Year 2", route: "not stated; Ayanokōji guesses she worked it out", from: null, false_belief: false, evidence: ["COTE:Y2V12.5:spine12:para0138 to COTE:Y2V12.5:spine12:para0143"], span: {valid_from: "Y2V12.5", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}}
- {id: K06, proposition: "Satō was refused, and suspects that Kei and Ayanokōji love each other", state: "knows, under promise of secrecy", route: "Satō's confidence", from: "Satō Maya", false_belief: false, evidence: ["COTE:Y1V11.5:spine16:para0203 to COTE:Y1V11.5:spine16:para0263"], span: {valid_from: "Y1V11.5", valid_until: null, closed_by: null, evidence_through: "Y1V11.5"}}
relationships:
- {id: D01, toward: COTE_CHAR_AYANOKOJI_KIYOTAKA, trust: "High in his ability, curious about his honesty; from Y3V01 withdrawn after the transfer", leverage_and_dependence: "Until Y3V01 she depends on him for Class A; he knows more of her than she of him", disclosure: "Reasons when caught; seldom before. Y2V12: summoned alone, she keeps a normal face over unease and asks for his source before she relaxes; afterwards she offers to keep the contact secret", refusal_capacity: "Low while he seems the best chance; from Y3V02 colder", modifies: ["R01", "R02"], span: {valid_from: "Y1V11.5", valid_until: null, closed_by: null, evidence_through: "Y3V02"}, evidence: ["COTE:Y2V12:spine13:para0471 to COTE:Y2V12:spine13:para0477", "COTE:Y1V11.5:spine16:para0102 to COTE:Y1V11.5:spine16:para0107", "COTE:Y2V02:spine13:para0866 to COTE:Y2V02:spine13:para0890", "COTE:Y2V12:spine13:para0492 to COTE:Y2V12:spine13:para0523", "COTE:Y3V02:spine15:para0008"]}
- {id: D02, toward: COTE_CHAR_SATO_MAYA, trust: "At ease with her; not her intellectual confidante", leverage_and_dependence: "Steers her; from Y2V07 also watches over her", disclosure: "Keeps her real opinions back", refusal_capacity: "Easy", modifies: ["R05"], span: {valid_from: "Y1V11.5", valid_until: null, closed_by: null, evidence_through: "Y2V07"}, evidence: ["COTE:Y1V11.5:spine16:para0146 to COTE:Y1V11.5:spine16:para0152", "COTE:Y2V04.5:spine15:para0281 to COTE:Y2V04.5:spine15:para0284", "COTE:Y2V07:spine11:para0194 to COTE:Y2V07:spine11:para0208", "COTE:Y2V07:spine14:para0043"]}
- {id: D03, toward: COTE_CHAR_SHINOHARA_SATSUKI, trust: "Friend, ridiculed behind her back (exposed in Y2V05), from Y2V06 reconciled", leverage_and_dependence: "Shared circle", disclosure: "Never states her low estimate to her", refusal_capacity: "In Y2V06 admits being in the wrong", modifies: ["R04"], span: {valid_from: "Y1V11.5", valid_until: "Y3V04", closed_by: "Y3V04", evidence_through: "Y3V05"}, evidence: ["COTE:Y1V11.5:spine16:para0136 to COTE:Y1V11.5:spine16:para0141", "COTE:Y2V05:spine17:para0704", "COTE:Y2V06:spine12:para0173 to COTE:Y2V06:spine12:para0179", "COTE:Y3V05:spine13:para0241"]}
- {id: D04, toward: COTE_CHAR_HORIKITA_SUZUNE, trust: "Accepts her as leader; from Y2V09.5 doubts her steadiness in private", leverage_and_dependence: "Works through her", disclosure: "Practical advice, in Y3V01 open warnings", refusal_capacity: "Objects once, then yields (Y2V07)", modifies: ["R03", "R05"], span: {valid_from: "Y2V07", valid_until: null, closed_by: null, evidence_through: "Y3V01"}, evidence: ["COTE:Y2V07:spine14:para0042 to COTE:Y2V07:spine14:para0055", "COTE:Y2V09.5:spine14:para0304", "COTE:Y3V01:spine13:para0067 to COTE:Y3V01:spine13:para0108", "COTE:Y3V01:spine13:para0160 to COTE:Y3V01:spine13:para0161"]}
- {id: D05, toward: COTE_CHAR_MAEZONO, trust: "Company without respect", leverage_and_dependence: "Attends her meeting, corrects its course", disclosure: "Hides her opinion", refusal_capacity: "Soft but effective", modifies: ["R03"], span: {valid_from: "Y2V09.5", valid_until: "Y2V12.5", closed_by: "Y2V12.5", evidence_through: "Y2V12.5"}, evidence: ["COTE:Y2V09.5:spine14:para0011 to COTE:Y2V09.5:spine14:para0018", "COTE:Y2V09.5:spine14:para0050", "COTE:Y2V12.5:spine12:para0159 to COTE:Y2V12.5:spine12:para0161"]}
ordinary_life:
- {id: P01, item: "Outings with a small group of girls", category: ACCOMMODATION, audience_and_constraint: "Does not dislike them; finds them dull", occurrences: ["Y1V07.5", "Y1V11.5", "Y2V12"], evidence: ["COTE:Y1V07.5:spine12:para0759", "COTE:Y1V11.5:spine16:para0125", "COTE:Y2V12:spine13:para0472 to COTE:Y2V12:spine13:para0473"], span: {valid_from: "Y1V07.5", valid_until: null, closed_by: null, evidence_through: "Y2V12"}}
- {id: P02, item: "Would rather be single than compromise; older, accomplished, well-bred partner as a stated ideal", category: EXPLICIT_PREFERENCE, audience_and_constraint: "Said to friends, partly to steer talk", occurrences: ["Y1V07.5", "Y1V11.5"], evidence: ["COTE:Y1V07.5:spine12:para0767 to COTE:Y1V07.5:spine12:para0775", "COTE:Y1V11.5:spine16:para0166 to COTE:Y1V11.5:spine16:para0171"], span: {valid_from: "Y1V07.5", valid_until: null, closed_by: null, evidence_through: "Y1V11.5"}}
- {id: P03, item: "Flash arithmetic learned in childhood or middle school", category: SITUATIONAL_CHOICE, audience_and_constraint: "Mentioned as evidence, not as a pleasure", occurrences: ["Y1V11.5"], evidence: ["COTE:Y1V11.5:spine16:para0578"], span: {valid_from: "Y1V11.5", valid_until: null, closed_by: null, evidence_through: "Y1V11.5"}}
- {id: P04, item: "Food, hobbies, reading, siblings, daily routine", category: UNKNOWN, audience_and_constraint: "Not shown", occurrences: [], evidence: [], span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
written_speech:
- {id: V01, recipient_or_mode: "Classmates", self_reference: "私", address: "surname with さん or くん, including 軽井沢さん; みーちゃん for Wang", register: "Mild, clear, softened endings asking for assent; concession before objection", under_stress: "Usually still soft, but short; cuts across a speaker; openly irritated with an outsider who presses her friends (COTE:Y2V07:spine11:para0240)", would_be_wrong: "Open contempt, slangy gushing, long lectures", voice_coverage: C, voice_permission: VOICE_PARAPHRASE_ONLY, evidence: ["COTE:Y1V11.5:spine16:para0268 to COTE:Y1V11.5:spine16:para0271", "COTE:Y2V09.5:spine14:para0136", "COTE:Y2V09.5:spine14:para0247 to COTE:Y2V09.5:spine14:para0254", "COTE:Y2V12:spine13:para0470", "COTE:Y3V05:spine13:para0173 to COTE:Y3V05:spine13:para0180", "COTE:Y3V05:spine13:para0236 to COTE:Y3V05:spine13:para0241"], span: {valid_from: "Y1V11.5", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {id: V02, recipient_or_mode: "Ayanokōji in private", self_reference: "私", address: "綾小路くん", register: "Quick, playful, businesslike; questions that carry a guess", under_stress: "A light concession; a joking protest", would_be_wrong: "Shy confession; command", voice_coverage: C, voice_permission: VOICE_PARAPHRASE_ONLY, evidence: ["COTE:Y1V11.5:spine16:para0543 to COTE:Y1V11.5:spine16:para0618", "COTE:Y2V02:spine13:para0859 to COTE:Y2V02:spine13:para0910", "COTE:Y2V12:spine13:para0470 to COTE:Y2V12:spine13:para0523", "COTE:Y3V01:spine13:para0175"], span: {valid_from: "Y1V11.5", valid_until: null, closed_by: null, evidence_through: "Y3V01"}}
- {id: V03, recipient_or_mode: "Interior narration", self_reference: "私", address: "surnames; assessments by rank", register: "Cool, comparative, stock-taking, dryly self-mocking", under_stress: "Revises the plan aloud to herself", would_be_wrong: "Letting this voice speak to friends", voice_coverage: C, voice_permission: VOICE_PARAPHRASE_ONLY, evidence: ["COTE:Y1V11.5:spine16:para0002 to COTE:Y1V11.5:spine16:para0335"], span: {valid_from: "Y1V11.5", valid_until: null, closed_by: null, evidence_through: "Y1V11.5"}}
abilities:
- {id: A01, capacity: "Joining scattered clues into a sound inference", demonstrated: true, limits: "Stronger on traces than on a person actively deceiving her", willingness: "High when her future is involved", evidence: ["COTE:Y1V11.5:spine16:para0073 to COTE:Y1V11.5:spine16:para0100", "COTE:Y1V11.5:spine16:para0573 to COTE:Y1V11.5:spine16:para0604", "COTE:Y2V04.5:spine15:para0265 to COTE:Y2V04.5:spine15:para0276", "COTE:Y2V12.5:spine12:para0141 to COTE:Y2V12.5:spine12:para0143", "COTE:Y3V05:spine13:para0175 to COTE:Y3V05:spine13:para0177"], span: {valid_from: "Y1V11.5", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {id: A02, capacity: "Schoolwork above her displayed level", demonstrated: "claimed by her, supported by Ayanokōji's observation; no full-strength result shown", limits: "Not a genius by her own account", willingness: "Deliberately low in Year 1; in the Year 2 autumn mid-term among the ten best of the class; Year 3 unknown", evidence: ["COTE:Y2V07:spine11:para0098 to COTE:Y2V07:spine11:para0100", "COTE:Y1V11.5:spine16:para0044 to COTE:Y1V11.5:spine16:para0049", "COTE:Y1V11:spine18:para0428 to COTE:Y1V11:spine18:para0439", "COTE:Y3V01:spine13:para0174"], span: {valid_from: "Y1V11", valid_until: null, closed_by: null, evidence_through: "Y3V01"}}
- {id: A03, capacity: "Service, logistics and quick repair under observation", demonstrated: true, limits: "Hides fatigue; fell ill", willingness: "High within a chosen project", evidence: ["COTE:Y2V05:spine11:para0211", "COTE:Y2V07:spine14:para0139 to COTE:Y2V07:spine14:para0184"], span: {valid_from: "Y2V05", valid_until: null, closed_by: null, evidence_through: "Y2V07"}}
- {id: A04, capacity: "Coordination by radio as commander", demonstrated: true, limits: "Prompt reports; no independent strategy shown; class finished last", willingness: "Accepted a visible post", evidence: ["COTE:Y3V03:spine15:para0020 to COTE:Y3V03:spine15:para0023", "COTE:Y3V03:spine20:para0158 to COTE:Y3V03:spine20:para0168", "COTE:Y3V03:spine21:para0288"], span: {valid_from: "Y3V03", valid_until: null, closed_by: null, evidence_through: "Y3V03"}}
- {id: A05, capacity: "Public leadership", demonstrated: UNKNOWN, limits: "She says she is not the type; never tested. UNKNOWN, not LIMITATION", willingness: Low, evidence: ["COTE:Y1V11.5:spine16:para0050", "COTE:Y2V09.5:spine14:para0315"], span: {valid_from: "Y1V11.5", valid_until: null, closed_by: null, evidence_through: "Y2V09.5"}}
stress:
- {load: "A day of expecting sabotage while carrying the rehearsal", observed_change: "Stiff face, relief, unsteady walk; ill next day", recovery: "Reassured by Horikita and Ayanokōji; absent on the festival day", singular: true, evidence: ["COTE:Y2V07:spine14:para0170 to COTE:Y2V07:spine14:para0184", "COTE:Y2V07:spine15:para0012 to COTE:Y2V07:spine15:para0016"], span: {valid_from: "Y2V07", valid_until: null, closed_by: null, evidence_through: "Y2V07"}}
- {load: "Ayanokōji's transfer and unmasking", observed_change: "Raised voice, visible shock, failed joke", recovery: "Fewer smiles and words for a time; working again by the survival game", singular: true, evidence: ["COTE:Y3V01:spine12:para0177 to COTE:Y3V01:spine12:para0178", "COTE:Y3V01:spine13:para0171 to COTE:Y3V01:spine13:para0178", "COTE:Y3V01:spine16:para0015", "COTE:Y3V03:spine15:para0020"], span: {valid_from: "Y3V01", valid_until: null, closed_by: null, evidence_through: "Y3V03"}}
negative_constraints:
- {id: N01, unlikely: "Puts herself forward as the class's leader or star", basis: AVERSION, scope: "Stated in Year 1, consistent since", evidence: ["COTE:Y1V11.5:spine16:para0045 to COTE:Y1V11.5:spine16:para0050", "COTE:Y2V09.5:spine14:para0314 to COTE:Y2V09.5:spine14:para0315"], span: {valid_from: "Y1V11.5", valid_until: null, closed_by: null, evidence_through: "Y2V09.5"}}
- {id: N02, unlikely: "Tells friends her private estimate of them", basis: REPEATED_CHOICE_AGAINST, scope: "Shinohara, Satō, Maezono", evidence: ["COTE:Y1V11.5:spine16:para0153", "COTE:Y1V11.5:spine16:para0258", "COTE:Y2V09.5:spine14:para0018", "COTE:Y2V09.5:spine14:para0050"], span: {valid_from: "Y1V11.5", valid_until: null, closed_by: null, evidence_through: "Y2V09.5"}}
- {id: N03, unlikely: "Leaks a class secret for revenge", basis: REFUSAL, scope: "Kushida's exposure", evidence: ["COTE:Y2V06:spine12:para0372 to COTE:Y2V06:spine12:para0374"], span: {valid_from: "Y2V06", valid_until: null, closed_by: null, evidence_through: "Y2V06"}}
- {id: N04, unlikely: "Accepts a partner as a compromise", basis: REPEATED_CHOICE_AGAINST, scope: "Statements and refusals", evidence: ["COTE:Y1V07.5:spine12:para0767", "COTE:Y3V05:spine13:para0195"], span: {valid_from: "Y1V07.5", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
counterexamples:
- {id: X01, against: M02, conduct: "Volunteers before the class that she was Ayanokōji's source", resolution: "Loyalty to the venture outweighed cover; not fully explained by the model", evidence: ["COTE:Y2V12.5:spine12:para0159 to COTE:Y2V12.5:spine12:para0161"], span: {valid_from: "Y2V12.5", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}}
- {id: X02, against: R04, conduct: "Loses composure at a loss already completed", resolution: "Her own plan rested on that person", evidence: ["COTE:Y3V01:spine12:para0177 to COTE:Y3V01:spine12:para0178"], span: {valid_from: "Y3V01", valid_until: null, closed_by: null, evidence_through: "Y3V01"}}
- {id: X03, against: R03, conduct: "Speaks directly for an expulsion against a friend's plea", resolution: "Deadline and class-level loss; still phrased as a question", evidence: ["COTE:Y2V05:spine17:para0947 to COTE:Y2V05:spine17:para0948"], span: {valid_from: "Y2V05", valid_until: null, closed_by: null, evidence_through: "Y2V05"}}
- {id: X04, against: M03, conduct: "Joined in mocking Shinohara", resolution: "Affection and ranking coexist; she later owns the fault", evidence: ["COTE:Y2V05:spine17:para0704", "COTE:Y2V06:spine12:para0177"], span: {valid_from: "Y2V05", valid_until: null, closed_by: null, evidence_through: "Y2V06"}}
scenario_permissions:
- {domain: "canonical encounter", permission: CONTEXT_ANCHORED, voice_permission: VOICE_PARAPHRASE_ONLY, reason: "Strong through Year 2 with Ayanokōji and friends; Year 3 only from outside", span: {valid_from: "Y1V11.5", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {domain: "ordinary social", permission: CONTEXT_ANCHORED, voice_permission: VOICE_PARAPHRASE_ONLY, reason: "Group talk and project work are evidenced; private tastes are nearly blank", span: {valid_from: "Y1V07.5", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {domain: "high-stakes strategy", permission: PORTABLE_BOUNDED, voice_permission: VOICE_PARAPHRASE_ONLY, reason: "Clue-joining, quiet recruitment and reframing recur; do not credit her with master plans", span: {valid_from: "Y1V11.5", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {domain: "intimate or romantic", permission: ABSTAIN_CHARACTER_SPECIFIC, voice_permission: VOICE_ABSTAIN, reason: "Only stated standards and refusals are depicted; she is a minor and there is no sexual content", span: {valid_from: "Y1V07.5", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {domain: "cross-setting transfer", permission: STRUCTURAL_ONLY, voice_permission: VOICE_PARAPHRASE_ONLY, reason: "Backing a stronger person at low exposure could travel; the school's reward system shapes the details", span: {valid_from: "Y1V11.5", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}}
abstention:
- {question: "What does she feel toward Ayanokōji after his transfer?", missing_evidence: "A cold look and a disclaimer, no interior", gate: null, would_resolve: "Her own account or narration", span: {valid_from: "Y3V01", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {question: "Did she foresee Maezono's expulsion, and does she regret it?", missing_evidence: "Neither foresight nor remorse is shown", gate: null, would_resolve: "Interior or a frank conversation", span: {valid_from: "Y2V12", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {question: "Does she grieve for Shinohara?", missing_evidence: "She closes the subject; no reaction is described", gate: null, would_resolve: "A private scene after the expulsion", span: {valid_from: "Y3V05", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {question: "Does she still hold back in her studies?", missing_evidence: "No Year 3 results or statement of intent", gate: null, would_resolve: "Results or a statement", span: {valid_from: "Y3V01", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {question: "How would she act if her own place were the one at risk?", missing_evidence: "Never tested", gate: null, would_resolve: "A vote or exam naming her", span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
```
