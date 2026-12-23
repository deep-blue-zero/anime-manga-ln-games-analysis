---
title: "Chabashira Sae: reconstruction model through Year 3 Volume 5"
series: "Classroom of the Elite / ようこそ実力至上主義の教室へ"
artifact_type: character_reconstruction_model
status: active_provisional
authority_state: accepted_at_boundary_Y3V05
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
character_id: COTE_CHAR_CHABASHIRA_SAE
source_boundary: Y3V05
model_version: '1.0'
basis_commit: 7e748fb0688baec7d2b4a1b2f84ee46babbae1cb
calibration: NOT_CALIBRATED_BEYOND_Y2SL
validation_status: "Reviewed against the source by a non-author; sealed probe results and limits in COTE_CHARACTER_VALIDATION_RECORD.md"
do_not_use_as_literary_evidence: true
created_at: '2026-12-22'
---

# Chabashira Sae: operational model

Chabashira Sae is the homeroom teacher of the class later led by Horikita Suzune, and once lost an exam at this school by casting the one vote that would not change. Fix the date before using any rule: her conduct toward pupils differs before and after the unanimity exam of Y2V05. The main switches are who is listening (class, one pupil, old classmates, officials) and whether her private wish for Class A is touched. She has no lines in Y3V05 and is not named in Y3V03 or Y3V04, so the state for Y3V05 holds presence and one shared reaction only. Effectiveness of a response here implies no approval of it.

```yaml
identity:
  character_id: COTE_CHAR_CHABASHIRA_SAE
  names: {ja: "茶柱佐枝", romanized: "Chabashira Sae", aliases: ["茶柱先生", "佐枝ちゃん先生", "サエちゃん", "佐枝ちゃん"]}
  registry_entity_id: null
  monograph: "../../05 Character Monographs/COTE_CHAR_MONOGRAPH_CHABASHIRA_SAE_THROUGH_Y3V05.md"
source_boundary:
  admitted_through: Y3V05
  excluded: ["Y1FF and Y2SL guidebooks: not used", "Y3V03 and Y3V04: no named appearance"]
  inspection_lanes: [TEXT]
  interior_access: "Direct first person in Y1V03 spine11, Y2V05 spine10 and the opening of Y2V05 spine13; close third person in Y2V04.5 spine16 and Y2V12.5 spine22; otherwise mainly the narration of Ayanokōji Kiyotaka"
  analyst_exposure: "All named scenes read in Japanese. LIMITATION: during a file search the author accidentally saw a few lines of the Volume 5 predictions (an item about teachers) and one line of the prospective validation ledger; neither was used or reopened"
envelope:
  behavioral_breadth: robust
  temporal_continuity: robust
  relationship_coverage: diverse
  motive_access: direct
  ordinary_life: present
  stress: robust
  written_voice: A_B
  negative_constraints: strong
states:
- id: S-Y1
  selector: "@Y1"
  polity: "POLITY-HORIKITA (Class D; C for the third term, from Y1V08)"
  role: "Distant homeroom teacher; coercer of one pupil until Y1V07; by Y1V11.5 an uneasy ally of his"
  self_conception: "Says nothing in the charge of coldness can be denied, but that it differs from the truth"
  dominant_tensions: ["Wish for Class A against a belief that it is folly", "Office as duty against office as shelter"]
  changes_from_prior: []
  evidence: ["COTE:Y1V03:spine11:para0017 to COTE:Y1V03:spine11:para0021", "COTE:Y1V03:spine31:para0172 to COTE:Y1V03:spine31:para0178", "COTE:Y1V03:spine31:para0199 to COTE:Y1V03:spine31:para0211"]
  span: {valid_from: "Y1V01", valid_until: "Y1V11.5", closed_by: "Y2V01", evidence_through: "Y1V11.5"}
- id: S-Y2
  selector: "@Y2"
  polity: "POLITY-HORIKITA (Class D rising to A in Y2V12.5)"
  role: "Until Y2V05 distant and softening; afterwards an engaged teacher who still keeps out of the contest"
  self_conception: "By Y2V12: immature teacher who called her flight fairness"
  dominant_tensions: ["From Y2V05: vow to bring the class to A against the limits of a teacher", "Debt to Hoshinomiya against duty to pupils"]
  changes_from_prior:
  - {what: "Tells the class of her own past and speaks to pupils with open concern", change_cause: DISPOSITION, evidence: ["COTE:Y2V05:spine13:para0824 to COTE:Y2V05:spine13:para0839", "COTE:Y2V06:spine14:para0054 to COTE:Y2V06:spine14:para0081", "COTE:Y2V12:spine12:para0019 to COTE:Y2V12:spine12:para0026"]}
  - {what: "The mistake of her student days is identified as a refused vote", change_cause: REVEALED_NOT_NEW, evidence: ["COTE:Y2V05:spine18:para0042 to COTE:Y2V05:spine18:para0072"]}
  - {what: "Is told what kind of teacher she looks like and accepts it", change_cause: RELATIONSHIP, evidence: ["COTE:Y2V04.5:spine16:para0791 to COTE:Y2V04.5:spine16:para0815"]}
  span: {valid_from: "Y2V01", valid_until: "Y2V12.5", closed_by: "Y3V01", evidence_through: "Y2V12.5"}
- id: S-Y3-EARLY
  selector: "@Y3V01-@Y3V02"
  polity: "POLITY-HORIKITA (Class A)"
  role: "Teacher of a class that has lost Ayanokōji"
  self_conception: "Suspects the loss is her fault; is told it is not"
  dominant_tensions: ["Shock against the duty to steady the class"]
  changes_from_prior:
  - {what: "Loses the pupil on whom much of her hope rested", change_cause: CONTEXT, evidence: ["COTE:Y2V12.5:spine22:para0056 to COTE:Y2V12.5:spine22:para0060", "COTE:Y3V01:spine12:para0229 to COTE:Y3V01:spine12:para0230"]}
  span: {valid_from: "Y3V01", valid_until: "Y3V03", closed_by: "Y3V03", evidence_through: "Y3V02"}
- id: S-Y3V04
  selector: "@Y3V04"
  polity: "POLITY-HORIKITA"
  role: UNKNOWN
  self_conception: UNKNOWN
  dominant_tensions: ["LIMITATION: not named in this volume"]
  changes_from_prior: []
  evidence: []
  span: {valid_from: "Y3V04", valid_until: "Y3V04", closed_by: "Y3V05", evidence_through: "Y3V04"}
- id: S-Y3V05
  selector: "@Y3V05"
  polity: "POLITY-HORIKITA"
  role: "One of four homeroom teachers present behind Mashima"
  self_conception: UNKNOWN
  dominant_tensions: ["LIMITATION: no speech; one reaction shared with two colleagues"]
  changes_from_prior: []
  evidence: ["COTE:Y3V05:spine12:para0835", "COTE:Y3V05:spine12:para0953 to COTE:Y3V05:spine12:para0955"]
  span: {valid_from: "Y3V05", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
history:
- {id: H01, event: "As a third-year pupil casts the sole lasting vote against the expulsion of the class leader, her sweetheart of one day (by her account serious but scatterbrained, caring and clever but poor at reading the mood, both leader and mood-maker; not met since); time runs out and Class A is lost", occurred: "about eleven years before Y2V05", disclosed: "Y1V03 (an unnamed mistake); Y2V05 (in full to Ayanokōji)", known_to_character: "always", evidence: ["COTE:Y1V03:spine31:para0180 to COTE:Y1V03:spine31:para0185", "COTE:Y2V05:spine10:para0015 to COTE:Y2V05:spine10:para0030", "COTE:Y2V05:spine18:para0023 to COTE:Y2V05:spine18:para0072", "COTE:Y2V05:spine10:para0031", "COTE:Y2V05:spine18:para0042 to COTE:Y2V05:spine18:para0044", "COTE:Y2V05:spine18:para0067 to COTE:Y2V05:spine18:para0069"], span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y2V05"}}
- {id: H02, event: "Threatens Ayanokōji with fabricated expulsion, on a false story of his father, to make him pursue Class A", occurred: "Y1V03", disclosed: "Y1V03; the lie is admitted in Y1V07", known_to_character: "always", evidence: ["COTE:Y1V03:spine31:para0191 to COTE:Y1V03:spine31:para0206", "COTE:Y1V07:spine20:para0038 to COTE:Y1V07:spine20:para0040", "COTE:Y1V07:spine34:para0247 to COTE:Y1V07:spine34:para0249"], span: {valid_from: "Y1V03", valid_until: null, closed_by: null, evidence_through: "Y1V07"}}
- {id: H03, event: "Briefed by Chairman Sakayanagi that the boy is exceptional and needs protection", occurred: "before Y1V01", disclosed: "Y1V07 and Y1V11.5", known_to_character: "always", evidence: ["COTE:Y1V07:spine34:para0247", "COTE:Y1V11.5:spine12:para0717 to COTE:Y1V11.5:spine12:para0733"], span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y1V11.5"}}
- {id: H04, event: "Proctors the same exam for her own class; Sakura Airi is expelled", occurred: "Y2V05", disclosed: "Y2V05", known_to_character: "at the time", evidence: ["COTE:Y2V05:spine13:para0815 to COTE:Y2V05:spine13:para0845", "COTE:Y2V05:spine17:para1019 to COTE:Y2V05:spine17:para1032"], span: {valid_from: "Y2V05", valid_until: null, closed_by: null, evidence_through: "Y2V05"}}
- {id: H05, event: "Learns that Hoshinomiya tried to buy a loss, confronts her, and later hears her withdraw the threat to cheat", occurred: "Y2V12.5", disclosed: "Y2V12.5", known_to_character: "at the time", evidence: ["COTE:Y2V12.5:spine15:para0273 to COTE:Y2V12.5:spine15:para0293", "COTE:Y2V12.5:spine15:para0371 to COTE:Y2V12.5:spine15:para0412", "COTE:Y2V12.5:spine22:para0018 to COTE:Y2V12.5:spine22:para0033"], span: {valid_from: "Y2V12.5", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}}
- {id: H06, event: "Ayanokōji transfers out of her class", occurred: "start of Year 3", disclosed: "Y2V12.5 and Y3V01", known_to_character: "on the first morning, without warning", evidence: ["COTE:Y2V12.5:spine22:para0056 to COTE:Y2V12.5:spine22:para0060", "COTE:Y3V01:spine12:para0104 to COTE:Y3V01:spine12:para0116"], span: {valid_from: "Y2V12.5", valid_until: null, closed_by: null, evidence_through: "Y3V01"}}
motives:
- {id: M01, motive: "See a class of hers graduate from A", protected_interest: "A wish left over from her own defeat", basis: SELF_REPORT, yields_to: ["M02", "Rules, when bending the contest is the price"], span: {valid_from: "Y1V03", valid_until: null, closed_by: null, evidence_through: "Y2V05"}, evidence: ["COTE:Y1V03:spine31:para0211", "COTE:Y2V05:spine18:para0117 to COTE:Y2V05:spine18:para0119"]}
- {id: M02, motive: "Not lose pupils, and let them act without regret", protected_interest: "The pupils' future", basis: ENACTED, yields_to: ["The school's valid decision to expel"], span: {valid_from: "Y1V06", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}, evidence: ["COTE:Y1V06:spine12:para0059", "COTE:Y2V02:spine16:para0033", "COTE:Y2V05:spine18:para0114", "COTE:Y2V12.5:spine11:para0059"]}
- {id: M03, motive: "Stay within the office", protected_interest: "Fairness, and also cover for herself and her post", basis: SELF_REPORT, yields_to: ["A pupil in personal danger", "A legitimate loophole shown to her"], span: {valid_from: "Y1V07", valid_until: null, closed_by: null, evidence_through: "Y2V12"}, evidence: ["COTE:Y1V07:spine34:para0152 to COTE:Y1V07:spine34:para0154", "COTE:Y1V11.5:spine12:para0777 to COTE:Y1V11.5:spine12:para0779", "COTE:Y2V12:spine12:para0022 to COTE:Y2V12:spine12:para0024"]}
- {id: M04, motive: "Answer for the harm done to Hoshinomiya", protected_interest: "What is left of a friendship", basis: ENACTED, yields_to: ["M02"], span: {valid_from: "Y2V08", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}, evidence: ["COTE:Y2V08:spine15:para0613 to COTE:Y2V08:spine15:para0628", "COTE:Y2V12.5:spine15:para0385", "COTE:Y2V12.5:spine15:para0402 to COTE:Y2V12.5:spine15:para0407"]}
rules:
- id: R01
  revises: null
  trigger: "A pupil finds an unexpected but arguable use of a rule"
  appraisal: "Unusual, and permitted unless a rule forbids it"
  competing_priorities: ["M03", "amusement at ability"]
  winning_priority: "Let the rule decide"
  response_family: ["tests the wording or names a price", "accepts it with a dry remark", "warns about its limits afterwards"]
  excludes: ["punishing the cleverness itself", "pretending the rule does not exist once it is shown to her"]
  counterconditions: ["She herself is the object: she protests and stalls", "A real rule stands against it: she refuses"]
  alternatives: ["Interest in the gifted pupil only", "Hope of Class A disguised as tolerance"]
  characteristic_error: "Enjoys the feat and says little about its cost"
  relationship_scope: general
  mode: ORDINARY_DOMINANT
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y1V01 sale of a mark", "Y1V06 pretence of accepting Kushida's paper", "Y1V08 Kōenji's irregular roll call"]
  evidence: ["COTE:Y1V01:spine37:para0129 to COTE:Y1V01:spine37:para0148", "COTE:Y1V06:spine16:para0181 to COTE:Y1V06:spine16:para0196", "COTE:Y1V08:spine15:para0149 to COTE:Y1V08:spine15:para0154"]
  counterevidence: ["COTE:Y2V07:spine16:para0553 to COTE:Y2V07:spine16:para0563"]
  disconfirmed_by: "She penalizes a permitted loophole because it was clever"
  span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y2V07"}
  tests: []
- id: R02
  revises: null
  trigger: "Pupils fail to notice an unstated condition or are hurt by missing information (@Y1)"
  appraisal: "Noticing is their task; explaining is not mine to do"
  competing_priorities: ["M03", "M02"]
  winning_priority: "Distance"
  response_family: ["states the bare fact late", "irony at their failure", "closes the subject"]
  excludes: ["an apology that shows regret (a flat word of excuse is possible, Y1V01)", "comfort before the class"]
  counterconditions: ["One pupil comes back with a reasoned demand", "A pupil's own habits are the matter: she may advise directly (Sudō, Y1V02)"]
  alternatives: ["School instruction to stay silent", "Plain carelessness"]
  characteristic_error: "Calls withdrawal fairness"
  relationship_scope: "own class"
  mode: STRATEGIC_DOMINANT
  support_class: STRONG_GENERALIZATION
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y1V01 lost points", "Y1V01 exam range", "Y1V02 club points"]
  evidence: ["COTE:Y1V01:spine23:para0011", "COTE:Y1V01:spine25:para0043 to COTE:Y1V01:spine25:para0048", "COTE:Y1V01:spine35:para0040 to COTE:Y1V01:spine35:para0052", "COTE:Y1V02:spine22:para0083 to COTE:Y1V02:spine22:para0084", "COTE:Y2V12:spine12:para0022"]
  counterevidence: ["COTE:Y1V02:spine40:para0479 to COTE:Y1V02:spine40:para0487", "COTE:Y1V01:spine25:para0015"]
  disconfirmed_by: "A Year 1 scene in which she volunteers a correction with an apology"
  span: {valid_from: "Y1V01", valid_until: "Y2V04.5", closed_by: "Y2V05", evidence_through: "Y2V12"}
  tests: []
- id: R03
  revises: R02
  trigger: "Pupils are stuck or ashamed and ask for an answer she may not give (@Y2V05 onward)"
  appraisal: "I may not decide for them, but I must not leave them alone with it"
  competing_priorities: ["M02", "M03"]
  winning_priority: "Help that does not choose for them"
  response_family: ["states the limit", "offers her own failure or a question", "suggests where else to look"]
  excludes: ["telling them which option to take", "claiming to have been right herself"]
  counterconditions: ["School script forbids explanation (Y3V02): she is curt and leaves a hint", "She is in shock herself (Y3V01)"]
  alternatives: ["Repair of her own past through them", "A better technique for the same aim, Class A"]
  characteristic_error: "Speaks from her own old exam, which may not match theirs"
  relationship_scope: "own class"
  mode: MIXED
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y2V05 story to the class", "Y2V06 talk with Horikita", "Y2V12 speech before the final exam"]
  evidence: ["COTE:Y2V05:spine13:para0824 to COTE:Y2V05:spine13:para0845", "COTE:Y2V06:spine14:para0050 to COTE:Y2V06:spine14:para0081", "COTE:Y2V06:spine14:para0113 to COTE:Y2V06:spine14:para0123", "COTE:Y2V12:spine12:para0019 to COTE:Y2V12:spine12:para0048"]
  counterevidence: ["COTE:Y3V02:spine14:para0006 to COTE:Y3V02:spine14:para0012"]
  disconfirmed_by: "She hands her class an answer in a live exam"
  span: {valid_from: "Y2V05", valid_until: null, closed_by: null, evidence_through: "Y3V02"}
  tests: []
- id: R04
  revises: null
  trigger: "Hoshinomiya or the old exam strikes at her share in the lost Class A"
  appraisal: "The charge is just enough that I cannot answer it"
  competing_priorities: ["M04", "dignity"]
  winning_priority: "Accept the blow"
  response_family: ["silence", "averted eyes or lowered head", "curt denial of interest", "leaves"]
  excludes: ["arguing that she voted rightly", "reproaching Hoshinomiya for her grievance"]
  counterconditions: ["Pupils are present or affected: R05"]
  alternatives: ["Contempt for a drunken quarrel", "Fear of exposure as a former pupil"]
  characteristic_error: "Silence is read by Hoshinomiya as proof or contempt"
  relationship_scope: "HOSHINOMIYA_CHIE"
  mode: ACUTE_STRESS
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y1V11 corridor", "Y2V04.5 bar", "Y2V05 before the exam"]
  evidence: ["COTE:Y1V11:spine12:para0100 to COTE:Y1V11:spine12:para0119", "COTE:Y2V04.5:spine16:para0267 to COTE:Y2V04.5:spine16:para0315", "COTE:Y2V05:spine13:para0075 to COTE:Y2V05:spine13:para0084"]
  counterevidence: ["COTE:Y2V08:spine15:para0599 to COTE:Y2V08:spine15:para0609", "COTE:Y2V04.5:spine16:para0224 to COTE:Y2V04.5:spine16:para0250"]
  disconfirmed_by: "She defends her old vote to Hoshinomiya's face"
  span: {valid_from: "Y1V11", valid_until: null, closed_by: null, evidence_through: "Y2V08"}
  tests: []
- id: R05
  revises: null
  trigger: "Hoshinomiya's grievance spills over onto pupils or into misconduct"
  appraisal: "My debt is mine; it may not be collected from them"
  competing_priorities: ["M02", "M04"]
  winning_priority: "Protect the pupils, then the friend"
  response_family: ["stops her sharply", "pleads with her in person", "seeks to settle it among colleagues first", "covers for her afterwards"]
  excludes: ["giving up the class's chance to pacify her", "abandoning her to the consequences at once"]
  counterconditions: ["Clear intention to cheat remains: she resolves to report it"]
  alternatives: ["Protecting her own standing", "Following the lead of Mashima"]
  characteristic_error: "Expects concern to calm a person whom it enrages"
  relationship_scope: "HOSHINOMIYA_CHIE"
  mode: MIXED
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y1V04 pulls her off a pupil", "Y2V08 shout", "Y2V12.5 meeting and resolve"]
  evidence: ["COTE:Y1V04:spine29:para0072 to COTE:Y1V04:spine29:para0073", "COTE:Y2V08:spine15:para0599 to COTE:Y2V08:spine15:para0613", "COTE:Y2V08:spine15:para0628", "COTE:Y2V12.5:spine15:para0293", "COTE:Y2V12.5:spine15:para0371 to COTE:Y2V12.5:spine15:para0407", "COTE:Y2V12.5:spine22:para0020 to COTE:Y2V12.5:spine22:para0021"]
  counterevidence: ["COTE:Y2V12.5:spine15:para0408 to COTE:Y2V12.5:spine15:para0413"]
  disconfirmed_by: "She turns cold to her class at Hoshinomiya's request"
  span: {valid_from: "Y1V04", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}
  tests: []
- id: R06
  revises: null
  trigger: "Her last means to Class A seems about to slip away and one pupil could supply it (@Y1)"
  appraisal: "I am cornered; only pressure will move him"
  competing_priorities: ["M01", "duty to the pupil"]
  winning_priority: "M01"
  response_family: ["private room", "partial truth about herself", "false or inflated threat", "calls it a bargain"]
  excludes: ["asking openly for help", "admitting that the wish is hers alone without a price attached"]
  counterconditions: ["He shows that he knows the lie: she admits it and loses the lever"]
  alternatives: ["Carrying out the chairman's request in a harsh way", "Testing him"]
  characteristic_error: "Mistakes compliance for commitment"
  relationship_scope: "AYANOKOJI_KIYOTAKA"
  mode: ACUTE_STRESS
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y1V03 threat", "Y1V07 threat renewed after exposure"]
  evidence: ["COTE:Y1V03:spine11:para0018 to COTE:Y1V03:spine11:para0021", "COTE:Y1V03:spine31:para0188 to COTE:Y1V03:spine31:para0214", "COTE:Y1V07:spine20:para0038 to COTE:Y1V07:spine20:para0068"]
  counterevidence: ["COTE:Y1V07:spine34:para0247 to COTE:Y1V07:spine34:para0249"]
  disconfirmed_by: "Evidence that the threat itself was ordered by the chairman (she says only that they agreed to make the boy wish to stay, and that she then told him the story of his father)"
  span: {valid_from: "Y1V03", valid_until: "Y1V07", closed_by: "Y1V07", evidence_through: "Y1V07"}
  tests: []
- id: R07
  revises: null
  trigger: "Her past use of Ayanokōji comes up, or she needs a clean start with him (@Y1V07 onward)"
  appraisal: "It was wrong and he knows it"
  competing_priorities: ["authority", "honesty"]
  winning_priority: "Admission"
  response_family: ["short agreement", "names the fault", "goes on to the duty at hand"]
  excludes: ["denying it", "asking to be forgiven", "threatening him again"]
  counterconditions: ["He is flippant about it: she glares first"]
  alternatives: ["Prudence toward a stronger party", "Wish to keep his help"]
  characteristic_error: "May let an admission stand in for repair"
  relationship_scope: "AYANOKOJI_KIYOTAKA"
  mode: MIXED
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y1V07 names her failure", "Y2V04.5 agrees", "Y2V11 apologizes", "Y2V12.5 recalls it"]
  evidence: ["COTE:Y1V07:spine34:para0249", "COTE:Y2V04.5:spine16:para0796 to COTE:Y2V04.5:spine16:para0797", "COTE:Y2V11:spine12:para0066", "COTE:Y2V12.5:spine15:para0220 to COTE:Y2V12.5:spine15:para0226"]
  counterevidence: ["COTE:Y2V01:spine19:para0076"]
  disconfirmed_by: "She justifies the threat to him after Y2V05"
  span: {valid_from: "Y1V07", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}
  tests: []
- id: R08
  revises: null
  trigger: "A pupil is in physical danger or asks to meet her privately in trouble"
  appraisal: "Answering is part of the post"
  competing_priorities: ["M02", "M03"]
  winning_priority: "Go in person"
  response_family: ["comes at odd hours", "stands between or stands by", "asks little in public", "apologizes if she was of no use"]
  excludes: ["ignoring the call", "publicizing the pupil's secret"]
  counterconditions: ["An official threat to her post or to the pupil: she steps back", "@Y1 she first says teachers do not settle pupils' disputes"]
  alternatives: ["Interest in keeping a valuable pupil", "Chairman's request to report on him"]
  characteristic_error: "Arrives with presence but no plan"
  relationship_scope: "own class; every counted occurrence concerns Ayanokōji"
  mode: ACUTE_STRESS
  support_class: STRONG_GENERALIZATION
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y1V04 pool", "Y1V07 rooftop aftermath, brought by him", "Y2V01 knife wound", "Y2V04.5 Tsukishiro", "Y2V12.5 mall"]
  evidence: ["COTE:Y1V04:spine29:para0049 to COTE:Y1V04:spine29:para0051", "COTE:Y1V07.5:spine11:para0019", "COTE:Y2V01:spine18:para0104 to COTE:Y2V01:spine18:para0106", "COTE:Y2V04.5:spine16:para0851 to COTE:Y2V04.5:spine16:para0867", "COTE:Y2V12.5:spine15:para0449 to COTE:Y2V12.5:spine15:para0451"]
  counterevidence: ["COTE:Y1V07:spine34:para0152 to COTE:Y1V07:spine34:para0154", "COTE:Y2V04:spine18:para1230 to COTE:Y2V04:spine18:para1232"]
  disconfirmed_by: "She learns of danger to a pupil and stays away without being prevented"
  span: {valid_from: "Y1V04", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}
  tests: []
- id: R09
  revises: null
  trigger: "Someone she depends on leaves or acts strangely"
  appraisal: "This must be because of me"
  competing_priorities: ["need to know", "limits of a teacher"]
  winning_priority: "Ask, then let go"
  response_family: ["seeks the person out privately", "asks if it is her fault", "searches the face", "withdraws with an apology"]
  excludes: ["public accusation", "using rules to force the person back"]
  counterconditions: ["The class is present: she first protects order and the absent person"]
  alternatives: ["Fear for Class A", "Reasonable suspicion, since Hoshinomiya had just hinted at a link"]
  characteristic_error: "Reads a decision made for its own reasons as a sacrifice"
  relationship_scope: "AYANOKOJI_KIYOTAKA"
  mode: ACUTE_STRESS
  support_class: BOUNDED_EXTRAPOLATION
  maturity: OBSERVED
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y3V01 outside the dormitory"]
  evidence: ["COTE:Y3V01:spine15:para0187 to COTE:Y3V01:spine15:para0238", "COTE:Y3V01:spine12:para0278 to COTE:Y3V01:spine12:para0282"]
  counterevidence: []
  disconfirmed_by: "A comparable loss that she attributes at once to the other's own aims"
  span: {valid_from: "Y3V01", valid_until: null, closed_by: null, evidence_through: "Y3V01"}
  tests: []
- id: R10
  revises: null
  trigger: "The school imposes a rule or result she thinks unfair"
  appraisal: "I disagree and I am bound to carry it out"
  competing_priorities: ["M02", "M03", "keeping her post"]
  winning_priority: "Carry it out"
  response_family: ["may say briefly that she too finds it unreasonable", "explains the rule exactly", "shortens or breaks off cruelty that serves nothing"]
  excludes: ["open defiance of the school before pupils", "delight in an expulsion"]
  counterconditions: ["The authority itself is breaking rules and a colleague will act with her (Y1V11.5)"]
  alternatives: ["Belief in the school's philosophy", "Self-protection"]
  characteristic_error: "Defends the system more smoothly than she believes in it"
  relationship_scope: general
  mode: ORDINARY_DOMINANT
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y1V10 class vote", "Y2V05 end of the exam", "Y3V01 lawful transfer"]
  evidence: ["COTE:Y1V10:spine13:para0125", "COTE:Y1V10:spine16:para0566 to COTE:Y1V10:spine16:para0570", "COTE:Y1V10:spine18:para0325 to COTE:Y1V10:spine18:para0349", "COTE:Y2V05:spine17:para1025 to COTE:Y2V05:spine17:para1027", "COTE:Y3V01:spine12:para0278"]
  counterevidence: ["COTE:Y1V11.5:spine12:para0693 to COTE:Y1V11.5:spine12:para0696", "COTE:Y1V11.5:spine12:para0810"]
  disconfirmed_by: "She refuses alone and openly to execute a valid school decision"
  span: {valid_from: "Y1V10", valid_until: null, closed_by: null, evidence_through: "Y3V01"}
  tests: []
- id: R11
  revises: null
  trigger: "Her dignity is made the joke"
  appraisal: "Embarrassing; this is not fitting for a teacher"
  competing_priorities: ["dignity", "rules already agreed"]
  winning_priority: "Protest, then endure"
  response_family: ["blushes", "scolds in strong words", "complains long afterwards", "remains civil once it is over"]
  excludes: ["official punishment as revenge", "joining in the joke"]
  counterconditions: ["No rule or payment binds her: she simply refuses"]
  alternatives: ["Real distress that the comic narration plays down"]
  characteristic_error: "Protests too late to stop it"
  relationship_scope: "AYANOKOJI_KIYOTAKA in both occurrences; a pupil's crude joke in Year 1 is simply ignored (COTE:Y1V01:spine23:para0003 to COTE:Y1V01:spine23:para0006)"
  mode: MIXED
  support_class: STRONG_GENERALIZATION
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y2V07 café", "Y2V08 massage chair"]
  evidence: ["COTE:Y2V07:spine16:para0509 to COTE:Y2V07:spine16:para0582", "COTE:Y2V07:spine18:para0309 to COTE:Y2V07:spine18:para0358", "COTE:Y2V08:spine15:para0554 to COTE:Y2V08:spine15:para0566"]
  counterevidence: []
  disconfirmed_by: "She plays along willingly from the start"
  span: {valid_from: "Y2V07", valid_until: null, closed_by: null, evidence_through: "Y2V08"}
  tests: []
knowledge:
- {id: K01, proposition: "Ayanokōji hides exceptional ability", state: knows, route: "entrance marks and the chairman's briefing, later events", from: "Chairman Sakayanagi before entrance, disclosed Y1V07; observation", false_belief: false, evidence: ["COTE:Y1V11.5:spine12:para0720 to COTE:Y1V11.5:spine12:para0728", "COTE:Y1V07:spine34:para0247"], span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y1V11.5"}}
- {id: K02, proposition: "His father is an ordinary affectionate parent", state: believes, route: "one parent interview", from: "Ayanokōji Atsuomi's performance", false_belief: true, evidence: ["COTE:Y2V12.5:spine18:para0152 to COTE:Y2V12.5:spine18:para0155"], span: {valid_from: "Y2V12.5", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}}
- {id: K03, proposition: "What the White Room is", state: "not shown to know", route: "only that he was raised far from love and that his father is powerful", from: "Chairman Sakayanagi before entrance, disclosed Y1V07", false_belief: false, evidence: ["COTE:Y1V07:spine34:para0247", "COTE:Y2V11:spine12:para0066"], span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y2V11"}}
- {id: K04, proposition: "Why Ayanokōji left the class", state: "told it was for his own purposes, decided earlier; not told the purpose", route: "his answer", from: "Ayanokōji Kiyotaka", false_belief: false, evidence: ["COTE:Y3V01:spine15:para0222 to COTE:Y3V01:spine15:para0231"], span: {valid_from: "Y3V01", valid_until: null, closed_by: null, evidence_through: "Y3V01"}}
- {id: K05, proposition: "Hoshinomiya has withdrawn the threat to cheat and Ayanokōji persuaded her", state: "told; doubts it at first", route: "her statement, confirmed in outline by him", from: "Hoshinomiya Chie, Ayanokōji Kiyotaka", false_belief: false, evidence: ["COTE:Y2V12.5:spine22:para0022 to COTE:Y2V12.5:spine22:para0040", "COTE:Y3V01:spine15:para0217"], span: {valid_from: "Y2V12.5", valid_until: null, closed_by: null, evidence_through: "Y3V01"}}
- {id: K06, proposition: "Some of Kushida Kikyō's past", state: knows, route: "shared among some teachers", from: UNKNOWN, false_belief: false, evidence: ["COTE:Y2V06:spine14:para0120"], span: {valid_from: "Y2V06", valid_until: null, closed_by: null, evidence_through: "Y2V06"}}
relationships:
- {id: D01, toward: COTE_CHAR_AYANOKOJI_KIYOTAKA, trust: "By Y2V05 relies on his judgment without understanding him", leverage_and_dependence: "Held a false threat until Y1V07; since then she depends on him more than he on her", disclosure: "In Y2V05 he alone hears the whole story of the exam from her", refusal_capacity: "Weak against his arguments from rules in Y2V07", modifies: ["R06", "R07", "R09"], span: {valid_from: "Y1V03", valid_until: null, closed_by: null, evidence_through: "Y3V01"}, evidence: ["COTE:Y1V03:spine31:para0196 to COTE:Y1V03:spine31:para0206", "COTE:Y1V07:spine34:para0158", "COTE:Y2V05:spine18:para0020 to COTE:Y2V05:spine18:para0072", "COTE:Y2V07:spine16:para0527 to COTE:Y2V07:spine16:para0563", "COTE:Y3V01:spine15:para0221"]}
- {id: D02, toward: COTE_CHAR_HORIKITA_SUZUNE, trust: "Grows from an instrument (his attribution) to real confidence by Y2V06", leverage_and_dependence: "Teacher of the leader; in Y2V08 steadied by her", disclosure: "From Y2V06 speaks of her own failure", refusal_capacity: "Full; declines to certify decisions", modifies: ["R03"], span: {valid_from: "Y1V02", valid_until: null, closed_by: null, evidence_through: "Y2V08"}, evidence: ["COTE:Y1V02:spine40:para0560 to COTE:Y1V02:spine40:para0564", "COTE:Y1V07:spine34:para0255", "COTE:Y2V06:spine14:para0047 to COTE:Y2V06:spine14:para0127", "COTE:Y2V08:spine15:para0619 to COTE:Y2V08:spine15:para0624"]}
- {id: D03, toward: COTE_CHAR_HOSHINOMIYA_CHIE, trust: "Knows her calculation; in Y2V12.5 does not trust her word at once", leverage_and_dependence: "Feels herself the debtor", disclosure: "Candid over trifles, silent on the exam", refusal_capacity: "Low on her own behalf, firm for pupils", modifies: ["R04", "R05"], span: {valid_from: "Y1V11", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}, evidence: ["COTE:Y1V11:spine12:para0102 to COTE:Y1V11:spine12:para0103", "COTE:Y2V05:spine10:para0021", "COTE:Y2V04.5:spine16:para0201", "COTE:Y2V12.5:spine15:para0385 to COTE:Y2V12.5:spine15:para0407", "COTE:Y2V12.5:spine22:para0024"]}
- {id: D04, toward: COTE_CHAR_MASHIMA_TOMOYA, trust: "High as colleague and contemporary from the same school year", leverage_and_dependence: "Lets him lead formal steps", disclosure: "Shares what little she knows of Ayanokōji when needed", refusal_capacity: "Holds him back when he is rash", modifies: ["R10"], span: {valid_from: "Y1V11", valid_until: null, closed_by: null, evidence_through: "Y3V05"}, evidence: ["COTE:Y1V11:spine12:para0048 to COTE:Y1V11:spine12:para0050", "COTE:Y1V11:spine12:para0118", "COTE:Y1V11.5:spine12:para0693 to COTE:Y1V11.5:spine12:para0733", "COTE:Y1V11.5:spine12:para0810", "COTE:Y3V05:spine12:para0835"]}
- {id: D05, toward: COTE_CHAR_TSUKISHIRO, trust: "None", leverage_and_dependence: "He can end her career", disclosure: "Guarded", refusal_capacity: "Objects once, retreats under threat", modifies: ["R08", "R10"], span: {valid_from: "Y1V11", valid_until: "Y2V04.5", closed_by: "Y2V04.5", evidence_through: "Y2V04.5"}, evidence: ["COTE:Y1V11:spine12:para0089", "COTE:Y1V11.5:spine12:para0777 to COTE:Y1V11.5:spine12:para0779", "COTE:Y2V04.5:spine16:para0851 to COTE:Y2V04.5:spine16:para0867"]}
- {id: D06, toward: COTE_CHAR_AYANOKOJI_ATSUOMI, trust: "Fears him unseen, then in Y2V12.5 is charmed in person", leverage_and_dependence: "None shown", disclosure: "Professional report", refusal_capacity: UNKNOWN, modifies: [], span: {valid_from: "Y1V07", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}, evidence: ["COTE:Y1V07:spine16:para0300 to COTE:Y1V07:spine16:para0366", "COTE:Y2V01:spine19:para0070 to COTE:Y2V01:spine19:para0073", "COTE:Y2V12.5:spine18:para0152"]}
- {id: D07, toward: COTE_CHAR_SAKURA_AIRI, trust: "Knew of her feelings for Ayanokōji", leverage_and_dependence: "Her teacher; executes her expulsion", disclosure: "None shown", refusal_capacity: "Bound by the vote", modifies: ["R10"], span: {valid_from: "Y2V05", valid_until: "Y2V06", closed_by: "Y2V06", evidence_through: "Y2V06"}, evidence: ["COTE:Y2V05:spine17:para1021 to COTE:Y2V05:spine17:para1031", "COTE:Y2V05:spine18:para0093 to COTE:Y2V05:spine18:para0097", "COTE:Y2V06:spine12:para0574 to COTE:Y2V06:spine12:para0615"]}
ordinary_life:
- {id: P01, item: "Wears a suit even on holidays", category: REPEATED_VOLUNTARY_CHOICE, audience_and_constraint: "Remarked on by Ayanokōji as narrator", occurrences: "habitual by report", evidence: ["COTE:Y2V09.5:spine13:para0467 to COTE:Y2V09.5:spine13:para0468"], span: {valid_from: "Y2V09.5", valid_until: null, closed_by: null, evidence_through: "Y2V09.5"}}
- {id: P02, item: "Hardly uses cosmetics", category: REPEATED_VOLUNTARY_CHOICE, audience_and_constraint: "Exception: hiding sleeplessness from pupils", occurrences: "habitual by self-report", evidence: ["COTE:Y2V05:spine13:para0011 to COTE:Y2V05:spine13:para0012"], span: {valid_from: "Y2V05", valid_until: null, closed_by: null, evidence_through: "Y2V05"}}
- {id: P03, item: "Drinks slowly with colleagues: cocktail, beer, nuts", category: SITUATIONAL_CHOICE, audience_and_constraint: "Old classmates, on board ship", occurrences: 2, evidence: ["COTE:Y1V04:spine23:para0018", "COTE:Y2V04.5:spine16:para0201 to COTE:Y2V04.5:spine16:para0202"], span: {valid_from: "Y1V04", valid_until: null, closed_by: null, evidence_through: "Y2V04.5"}}
- {id: P04, item: "Massage chair for stiff shoulders", category: EXPLICIT_PREFERENCE, audience_and_constraint: "School trip, with Hoshinomiya", occurrences: 1, evidence: ["COTE:Y2V08:spine15:para0540 to COTE:Y2V08:spine15:para0545"], span: {valid_from: "Y2V08", valid_until: null, closed_by: null, evidence_through: "Y2V08"}}
- {id: P05, item: "Talks to and apologizes to a ten-year-old alarm clock", category: REPEATED_VOLUNTARY_CHOICE, audience_and_constraint: "Alone at home; one morning is shown, the rough treatment is habitual", occurrences: 1, evidence: ["COTE:Y2V05:spine13:para0003 to COTE:Y2V05:spine13:para0008"], span: {valid_from: "Y2V05", valid_until: null, closed_by: null, evidence_through: "Y2V05"}}
- {id: P06, item: "Christmas alone, said to be no trouble", category: ACCOMMODATION, audience_and_constraint: "Said to Hoshinomiya, who is teasing", occurrences: 1, evidence: ["COTE:Y2V09.5:spine13:para0480"], span: {valid_from: "Y2V09.5", valid_until: null, closed_by: null, evidence_through: "Y2V09.5"}}
- {id: P10, item: "Karaoke with Hoshinomiya on Christmas Day; says she is only being taken along", category: ACCOMMODATION, audience_and_constraint: "Hoshinomiya says she is just as keen; she denies it weakly", occurrences: 1, evidence: ["COTE:Y2V09.5:spine13:para0486 to COTE:Y2V09.5:spine13:para0491"], span: {valid_from: "Y2V09.5", valid_until: null, closed_by: null, evidence_through: "Y2V09.5"}}
- {id: P07, item: "Once liked snow, less so as an adult", category: EXPLICIT_PREFERENCE, audience_and_constraint: "To Ayanokōji", occurrences: 1, evidence: ["COTE:Y1V07:spine34:para0123"], span: {valid_from: "Y1V07", valid_until: null, closed_by: null, evidence_through: "Y1V07"}}
- {id: P08, item: "Maid costume at the festival", category: IMPOSED_CONDUCT, audience_and_constraint: "Hired through a hidden rule after she had refused", occurrences: 1, evidence: ["COTE:Y2V07:spine16:para0511 to COTE:Y2V07:spine16:para0582"], span: {valid_from: "Y2V07", valid_until: null, closed_by: null, evidence_through: "Y2V07"}}
- {id: P09, item: "Hobbies, reading, family, home life", category: UNKNOWN, audience_and_constraint: "LIMITATION: no evidence", occurrences: 0, evidence: [], span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
written_speech:
- {id: V01, recipient_or_mode: "The class", self_reference: "私", address: "お前ら and お前たち in Y1V01; おまえたち by Y2V02; surnames without suffix", register: "Plain da/dearu, complete sentences, rhetorical questions, dry irony, 以上だ as a close; more requests after Y2V05", under_stress: "Halting, ellipses, broken announcements", would_be_wrong: ["polite forms to the class", "gushing praise", "pet names"], voice_coverage: A_B, voice_permission: VOICE_PARAPHRASE_ONLY, evidence: ["COTE:Y1V01:spine25:para0043 to COTE:Y1V01:spine25:para0050", "COTE:Y2V02:spine16:para0031 to COTE:Y2V02:spine16:para0033", "COTE:Y2V12:spine12:para0019 to COTE:Y2V12:spine12:para0047", "COTE:Y3V01:spine12:para0100 to COTE:Y3V01:spine12:para0116"], span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y3V01"}}
- {id: V02, recipient_or_mode: "Ayanokōji alone", self_reference: "私", address: "綾小路, おまえ", register: "Plain; fluent when threatening, brief when admitting fault", under_stress: "Averted eyes, unfinished sentences, strong words when embarrassed", would_be_wrong: ["romantic address", "long self-justification after Y2V05"], voice_coverage: A_B, voice_permission: VOICE_PARAPHRASE_ONLY, evidence: ["COTE:Y1V03:spine31:para0188 to COTE:Y1V03:spine31:para0214", "COTE:Y2V05:spine18:para0055 to COTE:Y2V05:spine18:para0072", "COTE:Y2V08:spine15:para0558 to COTE:Y2V08:spine15:para0566", "COTE:Y3V01:spine15:para0196 to COTE:Y3V01:spine15:para0238"], span: {valid_from: "Y1V03", valid_until: null, closed_by: null, evidence_through: "Y3V01"}}
- {id: V03, recipient_or_mode: "Hoshinomiya and Mashima off duty", self_reference: "私", address: "チエ (知恵 in some Y2 scenes), 真嶋; おまえ", register: "Plain, short, teasing or curt", under_stress: "Silence; once a shout", would_be_wrong: ["polite forms in private", "open discussion of the old vote"], voice_coverage: A_B, voice_permission: VOICE_PARAPHRASE_ONLY, evidence: ["COTE:Y1V04:spine23:para0019 to COTE:Y1V04:spine23:para0027", "COTE:Y2V04.5:spine16:para0201", "COTE:Y2V08:spine15:para0599 to COTE:Y2V08:spine15:para0609", "COTE:Y2V12.5:spine15:para0371 to COTE:Y2V12.5:spine15:para0385"], span: {valid_from: "Y1V04", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}}
- {id: V04, recipient_or_mode: "Officials, parents, colleagues on duty", self_reference: "私", address: "surname and 先生 or さん", register: "Even desu/masu", under_stress: "Corrects a slip into private address", would_be_wrong: ["sarcasm to a parent"], voice_coverage: A_B, voice_permission: VOICE_PARAPHRASE_ONLY, evidence: ["COTE:Y1V02:spine36:para0177", "COTE:Y2V05:spine13:para0826", "COTE:Y2V12.5:spine18:para0047 to COTE:Y2V12.5:spine18:para0060", "COTE:Y2V12.5:spine15:para0264"], span: {valid_from: "Y1V02", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}}
- {id: V05, recipient_or_mode: "Interior", self_reference: "私", address: "speaks to herself and objects", register: "Self-mocking, sensory, orders herself about", under_stress: "Counts bodily signs, repeats reassurances she does not believe", would_be_wrong: ["cool strategic planning"], voice_coverage: B, voice_permission: VOICE_PARAPHRASE_ONLY, evidence: ["COTE:Y1V03:spine11:para0017 to COTE:Y1V03:spine11:para0021", "COTE:Y2V05:spine10:para0001 to COTE:Y2V05:spine10:para0030", "COTE:Y2V05:spine13:para0001 to COTE:Y2V05:spine13:para0030"], span: {valid_from: "Y1V03", valid_until: null, closed_by: null, evidence_through: "Y2V05"}}
abilities:
- {id: A01, capacity: "Knowledge of the school's rules and their edges", demonstrated: true, limits: "Some provisions are unknown to teachers too", willingness: "Shares only what is allowed", evidence: ["COTE:Y1V01:spine37:para0133 to COTE:Y1V01:spine37:para0145", "COTE:Y1V07:spine34:para0222", "COTE:Y2V07:spine16:para0525 to COTE:Y2V07:spine16:para0541"], span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y2V07"}}
- {id: A02, capacity: "Reading pupils' feelings and trouble", demonstrated: true, limits: "Fails with Ayanokōji and his father", willingness: "High after Y2V05, concealed before", evidence: ["COTE:Y1V02:spine40:para0481 to COTE:Y1V02:spine40:para0487", "COTE:Y2V05:spine18:para0093 to COTE:Y2V05:spine18:para0095", "COTE:Y2V06:spine14:para0045", "COTE:Y2V12.5:spine18:para0152"], span: {valid_from: "Y1V02", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}}
- {id: A03, capacity: "Counselling one pupil", demonstrated: true, limits: "Rarely used in Year 1", willingness: "Has grown by Y2V06", evidence: ["COTE:Y1V02:spine40:para0479 to COTE:Y1V02:spine40:para0490", "COTE:Y2V06:spine14:para0047 to COTE:Y2V06:spine14:para0127"], span: {valid_from: "Y1V02", valid_until: null, closed_by: null, evidence_through: "Y2V06"}}
- {id: A04, capacity: "Bluffing and strategy against an equal", demonstrated: false, limits: "Her lie is broken within half a year; distress shows", willingness: "Abandoned after Y1V07", evidence: ["COTE:Y1V03:spine31:para0191 to COTE:Y1V03:spine31:para0214", "COTE:Y1V07:spine16:para0341 to COTE:Y1V07:spine16:para0366", "COTE:Y1V07:spine20:para0001 to COTE:Y1V07:spine20:para0073"], span: {valid_from: "Y1V03", valid_until: null, closed_by: null, evidence_through: "Y1V07"}}
- {id: A05, capacity: "Deciding in time when someone must be given up", demonstrated: false, limits: "Failed as a pupil; says she will never manage it without hesitation", willingness: "Does not wish to acquire it", evidence: ["COTE:Y2V05:spine18:para0055 to COTE:Y2V05:spine18:para0072", "COTE:Y2V05:spine18:para0109 to COTE:Y2V05:spine18:para0111"], span: {valid_from: "Y2V05", valid_until: null, closed_by: null, evidence_through: "Y2V05"}}
stress:
- {load: "Her old exam is given to her own class", observed_change: "Two hours' sleep, no appetite, blankness, pallor, a stagger at the lectern", recovery: "Speaks openly to the class; then confides on the roof", singular: true, evidence: ["COTE:Y2V05:spine13:para0006 to COTE:Y2V05:spine13:para0014", "COTE:Y2V05:spine13:para0070 to COTE:Y2V05:spine13:para0084", "COTE:Y2V05:spine13:para0815 to COTE:Y2V05:spine13:para0839", "COTE:Y2V05:spine18:para0114 to COTE:Y2V05:spine18:para0119"], span: {valid_from: "Y2V05", valid_until: "Y2V05", closed_by: "Y2V05", evidence_through: "Y2V05"}}
- {load: "Ayanokōji's transfer", observed_change: "Vacant stare, broken sentences, clumsy pursuit outside the dormitory", recovery: "Hand on the lectern and return to procedure; outwardly normal by a later homeroom", singular: true, evidence: ["COTE:Y2V12.5:spine22:para0053 to COTE:Y2V12.5:spine22:para0060", "COTE:Y3V01:spine12:para0100 to COTE:Y3V01:spine12:para0116", "COTE:Y3V01:spine12:para0278 to COTE:Y3V01:spine12:para0282", "COTE:Y3V01:spine15:para0187 to COTE:Y3V01:spine15:para0238", "COTE:Y3V01:spine16:para0043"], span: {valid_from: "Y2V12.5", valid_until: null, closed_by: null, evidence_through: "Y3V01"}}
- {load: "Hoshinomiya's accusation", observed_change: "Silence, lowered head, exit; wavering when told to turn cold again", recovery: "In Y2V12.5 resolve to report cheating", singular: false, evidence: ["COTE:Y2V04.5:spine16:para0300 to COTE:Y2V04.5:spine16:para0315", "COTE:Y2V05:spine13:para0079 to COTE:Y2V05:spine13:para0084", "COTE:Y2V12.5:spine15:para0402 to COTE:Y2V12.5:spine15:para0412", "COTE:Y2V12.5:spine22:para0020 to COTE:Y2V12.5:spine22:para0021"], span: {valid_from: "Y2V04.5", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}}
negative_constraints:
- {id: N01, unlikely: "Tells her class the answer to a live exam", basis: REFUSAL, scope: "All years", evidence: ["COTE:Y2V05:spine13:para0824 to COTE:Y2V05:spine13:para0841", "COTE:Y3V02:spine14:para0006 to COTE:Y3V02:spine14:para0009"], span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y3V02"}}
- {id: N02, unlikely: "Defends her old vote as right before Hoshinomiya", basis: REPEATED_CHOICE_AGAINST, scope: "Private and semi-private quarrels", evidence: ["COTE:Y2V04.5:spine16:para0307 to COTE:Y2V04.5:spine16:para0315", "COTE:Y2V12.5:spine15:para0385", "COTE:Y2V12.5:spine15:para0402"], span: {valid_from: "Y2V04.5", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}}
- {id: N03, unlikely: "Repeats a threat to fabricate misconduct", basis: AVERSION, scope: "After Y2V05", evidence: ["COTE:Y2V11:spine12:para0066", "COTE:Y2V12.5:spine15:para0220"], span: {valid_from: "Y2V05", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}}
- {id: N04, unlikely: "Sacrifices her class's chance to quiet Hoshinomiya", basis: REFUSAL, scope: "After Y2V05", evidence: ["COTE:Y2V12.5:spine15:para0407", "COTE:Y2V12.5:spine18:para0036"], span: {valid_from: "Y2V12.5", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}}
- {id: N05, unlikely: "Celebrates an advance bought with an expulsion", basis: AVERSION, scope: "Own class", evidence: ["COTE:Y2V12.5:spine11:para0059", "COTE:Y2V05:spine17:para1025 to COTE:Y2V05:spine17:para1027"], span: {valid_from: "Y2V05", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}}
counterexamples:
- {id: X01, against: R02, conduct: "Counsels Sudō seriously in Year 1", resolution: "Distance is a policy with exceptions, not an absence of interest", evidence: ["COTE:Y1V02:spine40:para0479 to COTE:Y1V02:spine40:para0487"], span: {valid_from: "Y1V02", valid_until: "Y1V02", closed_by: "Y1V02", evidence_through: "Y1V02"}}
- {id: X02, against: R03, conduct: "Curt no-questions announcement in Year 3", resolution: "Bound by the exam's design; possibly a coded hint", evidence: ["COTE:Y3V02:spine14:para0003 to COTE:Y3V02:spine14:para0012", "COTE:Y3V02:spine14:para0820 to COTE:Y3V02:spine14:para0838"], span: {valid_from: "Y3V02", valid_until: "Y3V02", closed_by: "Y3V02", evidence_through: "Y3V02"}}
- {id: X03, against: R10, conduct: "Supports pupils' complaint against the acting chairman", resolution: "The authority itself was cheating, and Mashima might act with her", evidence: ["COTE:Y1V11.5:spine12:para0693 to COTE:Y1V11.5:spine12:para0733", "COTE:Y1V11.5:spine12:para0810"], span: {valid_from: "Y1V11.5", valid_until: "Y1V11.5", closed_by: "Y1V11.5", evidence_through: "Y1V11.5"}}
- {id: X04, against: N01, conduct: "Warns Ayanokōji at night that an extra exam is coming", resolution: "Notice of an exam, not its solution; still a breach she admits is not praiseworthy", evidence: ["COTE:Y2V04.5:spine16:para0762 to COTE:Y2V04.5:spine16:para0767", "COTE:Y2V04.5:spine16:para0854 to COTE:Y2V04.5:spine16:para0856"], span: {valid_from: "Y2V04.5", valid_until: "Y2V04.5", closed_by: "Y2V04.5", evidence_through: "Y2V04.5"}}
- {id: X05, against: R06, conduct: "Tells Ayanokōji that a teacher who meddles too far in class matters gains nothing by it, that her old attempt to use him hurt her, and that she wants no more of it", resolution: "Said once Class A is in prospect; the need that drove the rule is gone, so it does not show restraint under the old pressure", evidence: ["COTE:Y2V12.5:spine15:para0220"], span: {valid_from: "Y2V12.5", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}}
scenario_permissions:
- {domain: "canonical encounter", permission: PORTABLE_BOUNDED, voice_permission: VOICE_PARAPHRASE_ONLY, reason: "Year 1 and Year 2 encounters are well evidenced once dated; @Y3V05 presence only", span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {domain: "ordinary social", permission: CONTEXT_ANCHORED, voice_permission: VOICE_PARAPHRASE_ONLY, reason: "Drinks with old classmates, corridors and one private morning; no hobbies or family", span: {valid_from: "Y1V04", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}}
- {domain: "high-stakes strategy", permission: CONTEXT_ANCHORED, voice_permission: VOICE_PARAPHRASE_ONLY, reason: "Teacher's role, limits and hints are evidenced; she is not a planner", span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y3V02"}}
- {domain: "intimate or romantic", permission: ABSTAIN_CHARACTER_SPECIFIC, voice_permission: VOICE_ABSTAIN, reason: "Only a one-day relationship recalled from her own school years; nothing with any pupil; no sexual scenarios", span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {domain: "cross-setting transfer", permission: STRUCTURAL_ONLY, voice_permission: VOICE_PARAPHRASE_ONLY, reason: "Silence under a just accusation and help that will not choose could travel; the rest depends on this school", span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y3V02"}}
abstention:
- {question: "Was her own class D or B before the exam?", missing_evidence: "Two self-reports differ; a climb does not settle it, since in the first it is Class D that falls (Y1V03)", gate: null, would_resolve: "A school record or a third account", evidence: ["COTE:Y1V03:spine31:para0180 to COTE:Y1V03:spine31:para0185", "COTE:Y2V05:spine10:para0008", "COTE:Y2V05:spine18:para0023"], span: {valid_from: "Y1V03", valid_until: null, closed_by: null, evidence_through: "Y2V05"}}
- {question: "How long has she taught?", missing_evidence: "Fourth year and second class in Y1V11.5; eighth year after two classes in Y2V12", gate: null, would_resolve: "A dated record", evidence: ["COTE:Y1V06:spine12:para0059", "COTE:Y1V10:spine18:para0101", "COTE:Y1V11.5:spine12:para0214", "COTE:Y2V12:spine12:para0019"], span: {valid_from: "Y1V06", valid_until: null, closed_by: null, evidence_through: "Y2V12"}}
- {question: "Why did she become a teacher?", missing_evidence: "Only Hoshinomiya's guess", gate: null, would_resolve: "Her own statement", evidence: ["COTE:Y2V12:spine11:para0012 to COTE:Y2V12:spine11:para0013", "COTE:Y2V05:spine13:para0023 to COTE:Y2V05:spine13:para0024"], span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y2V12"}}
- {question: "What does she think of Ayanokōji's exclusion in Y3V05?", missing_evidence: "One reaction shared by three teachers", gate: null, would_resolve: "Speech or interior after the notice", evidence: ["COTE:Y3V05:spine12:para0953 to COTE:Y3V05:spine12:para0955"], span: {valid_from: "Y3V05", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {question: "Does she still love the boy from her class?", missing_evidence: "She describes regret over the decision; Hoshinomiya alleges love", gate: null, would_resolve: "Her own statement or a meeting", evidence: ["COTE:Y2V04.5:spine16:para0307", "COTE:Y2V05:spine18:para0067 to COTE:Y2V05:spine18:para0072"], span: {valid_from: "Y2V04.5", valid_until: null, closed_by: null, evidence_through: "Y2V05"}}
```

Use notes. R06 is closed: it describes one course of conduct in Year 1 and should not be revived as a standing tendency. R09 rests on a single scene. R02 and R03 are one policy before and after a dated change; a scene set between Y2V02 and Y2V05 may show either.
