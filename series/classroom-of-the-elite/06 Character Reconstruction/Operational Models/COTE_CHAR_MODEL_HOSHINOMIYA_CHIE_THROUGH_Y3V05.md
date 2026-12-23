---
title: "Hoshinomiya Chie: reconstruction model through Year 3 Volume 5"
series: "Classroom of the Elite / ようこそ実力至上主義の教室へ"
artifact_type: character_reconstruction_model
status: active_provisional
authority_state: accepted_at_boundary_Y3V05
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
character_id: COTE_CHAR_HOSHINOMIYA_CHIE
source_boundary: Y3V05
model_version: '1.0'
basis_commit: 7e748fb0688baec7d2b4a1b2f84ee46babbae1cb
calibration: NOT_CALIBRATED_BEYOND_Y2SL
validation_status: "Reviewed against the source by a non-author; sealed probe results and limits in COTE_CHARACTER_VALIDATION_RECORD.md"
do_not_use_as_literary_evidence: true
created_at: '2026-12-22'
---

# Hoshinomiya Chie: operational model

Hoshinomiya Chie is the homeroom teacher of the class led by Ichinose Honami, and a former classmate and best friend of Chabashira Sae, whose refused vote cost their class its place in A. Two switches matter most: how her class is standing, and whether Chabashira's success or guilt is in play. Playfulness is her default instrument, not a sign that nothing is meant. She is not named in Y3V04; in Y3V05 she has four short lines. Her abuse of position toward a pupil in Y2V12 is recorded as conduct, not as a scenario to extend.

```yaml
identity:
  character_id: COTE_CHAR_HOSHINOMIYA_CHIE
  names: {ja: "星之宮知恵", romanized: "Hoshinomiya Chie", aliases: ["星之宮先生", "チエ", "知恵", "チエちゃん"]}
  registry_entity_id: null
  monograph: "../../05 Character Monographs/COTE_CHAR_MONOGRAPH_HOSHINOMIYA_CHIE_THROUGH_Y3V05.md"
source_boundary:
  admitted_through: Y3V05
  excluded: ["Y1FF and Y2SL guidebooks: not used", "Y3V04: no named appearance"]
  inspection_lanes: [TEXT]
  interior_access: "First-person monologue in Y2V12 spine11; close third person in Y2V10 spine16 and Y2V12.5 spines 11 and 12; otherwise mainly the narration of Ayanokōji Kiyotaka"
  analyst_exposure: "All named scenes read in Japanese. LIMITATION: during a file search the author accidentally saw a few lines of the Volume 5 predictions (an item about teachers) and one line of the prospective validation ledger; neither was used or reopened"
envelope:
  behavioral_breadth: narrow_diagnostic
  temporal_continuity: present
  relationship_coverage: specific_deep
  motive_access: direct
  ordinary_life: present
  stress: robust
  written_voice: A_B
  negative_constraints: some
states:
- id: S-Y1
  selector: "@Y1"
  polity: "POLITY-ICHINOSE (Class B)"
  role: "Popular homeroom teacher with a class ahead of Chabashira's; her ordinary duty is school health teacher (保健医)"
  self_conception: "Says she has no regrets left; will not lose to Sae"
  dominant_tensions: ["Playful front against a kept grudge"]
  changes_from_prior: []
  evidence: ["COTE:Y1V03:spine17:para0004", "COTE:Y1V04:spine23:para0026", "COTE:Y1V11:spine12:para0102", "COTE:Y1V11:spine12:para0123 to COTE:Y1V11:spine12:para0140"]
  span: {valid_from: "Y1V01", valid_until: "Y1V11.5", closed_by: "Y2V01", evidence_through: "Y1V11"}
- id: S-Y2
  selector: "@Y2"
  polity: "POLITY-ICHINOSE (falls to D)"
  role: "Teacher of a sinking class; from Y2V12 prepares to break rules"
  self_conception: "From Y2V12: captive to the past; in Y2V12.5: lowest sort of woman, and used to it"
  dominant_tensions: ["Friend against rival", "Care for the class against using it"]
  changes_from_prior:
  - {what: "Openly admits resentment", change_cause: REVEALED_NOT_NEW, evidence: ["COTE:Y2V04.5:spine16:para0322 to COTE:Y2V04.5:spine16:para0324", "COTE:Y2V12.5:spine15:para0384"]}
  - {what: "Loses her margin as the class falls", change_cause: CONTEXT, evidence: ["COTE:Y2V03:spine14:para0256 to COTE:Y2V03:spine14:para0258", "COTE:Y2V12:spine14:para0405"]}
  span: {valid_from: "Y2V01", valid_until: "Y2V12.5", closed_by: "Y3V01", evidence_through: "Y2V12.5"}
- id: S-Y3-EARLY
  selector: "@Y3V01-@Y3V03"
  polity: "POLITY-ICHINOSE (Class D, allied with Ayanokōji's class)"
  role: "Wary beneficiary of the alliance"
  self_conception: "Has promised to fight fairly, though Y3V02 shows her still trying tricks; will still not let Sae graduate a Class A"
  dominant_tensions: ["Impatience against a promise to wait"]
  changes_from_prior:
  - {what: "Withdraws the threat to cheat", change_cause: CONTEXT, evidence: ["COTE:Y2V12.5:spine22:para0022 to COTE:Y2V12.5:spine22:para0049", "COTE:Y3V02:spine17:para0082"]}
  span: {valid_from: "Y3V01", valid_until: "Y3V03", closed_by: "Y3V04", evidence_through: "Y3V03"}
- id: S-Y3V04
  selector: "@Y3V04"
  polity: "POLITY-ICHINOSE"
  role: UNKNOWN
  self_conception: UNKNOWN
  dominant_tensions: ["LIMITATION: not named in this volume"]
  changes_from_prior: []
  evidence: []
  span: {valid_from: "Y3V04", valid_until: "Y3V04", closed_by: "Y3V05", evidence_through: "Y3V04"}
- id: S-Y3V05
  selector: "@Y3V05"
  polity: "POLITY-ICHINOSE"
  role: "Cheerful second voice to Mashima; only adult to object aloud to a pupil's total exclusion"
  self_conception: UNKNOWN
  dominant_tensions: ["Fairness and her class's interest point the same way"]
  changes_from_prior: []
  evidence: ["COTE:Y3V05:spine12:para0850 to COTE:Y3V05:spine12:para0853", "COTE:Y3V05:spine12:para0980 to COTE:Y3V05:spine12:para0985"]
  span: {valid_from: "Y3V05", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
history:
- {id: H01, event: "Loses her last chance of graduating from Class A when Chabashira will not vote for an expulsion; seizes her by the collar", occurred: "about eleven years before Y2V05", disclosed: "Y1V04 and Y1V11 as a hint; Y2V04.5 and Y2V05 in substance", known_to_character: "always", evidence: ["COTE:Y1V04:spine23:para0026", "COTE:Y2V04.5:spine16:para0322 to COTE:Y2V04.5:spine16:para0326", "COTE:Y2V05:spine10:para0021", "COTE:Y2V05:spine14:para0135 to COTE:Y2V05:spine14:para0154"], span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y2V05"}}
- {id: H02, event: "Becomes a teacher, by her own account to deny Chabashira her hope", occurred: "after graduation", disclosed: "Y2V12", known_to_character: "always", evidence: ["COTE:Y2V12:spine11:para0012 to COTE:Y2V12:spine11:para0019"], span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y2V12"}}
- {id: H03, event: "Asks Ayanokōji to throw an exam, offering exam information and implying her body", occurred: "Y2V12", disclosed: "to three colleagues in Y2V12.5", known_to_character: "always", evidence: ["COTE:Y2V12:spine14:para0411 to COTE:Y2V12:spine14:para0438", "COTE:Y2V12.5:spine15:para0273 to COTE:Y2V12.5:spine15:para0278"], span: {valid_from: "Y2V12", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}}
- {id: H04, event: "Withdraws the threat to cheat after Ayanokōji persuades her", occurred: "end of Y2V12.5", disclosed: "Y2V12.5", known_to_character: "at the time", evidence: ["COTE:Y2V12.5:spine22:para0022 to COTE:Y2V12.5:spine22:para0049"], span: {valid_from: "Y2V12.5", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}}
motives:
- {id: M01, motive: "Keep Chabashira from graduating a Class A", protected_interest: "The meaning of her own loss", basis: SELF_REPORT, yields_to: ["A better lawful chance to defeat her"], span: {valid_from: "Y1V11", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}, evidence: ["COTE:Y1V11:spine12:para0098 to COTE:Y1V11:spine12:para0105", "COTE:Y2V12:spine11:para0018 to COTE:Y2V12:spine11:para0027", "COTE:Y2V12.5:spine15:para0391 to COTE:Y2V12.5:spine15:para0394", "COTE:Y2V12.5:spine22:para0011"]}
- {id: M02, motive: "Win with her own class", protected_interest: "Standing, a bonus and vindication", basis: SELF_REPORT, yields_to: ["M01 when both cannot be had"], span: {valid_from: "Y1V02", valid_until: null, closed_by: null, evidence_through: "Y3V01"}, evidence: ["COTE:Y1V02:spine24:para0358", "COTE:Y2V03:spine14:para0258 to COTE:Y2V03:spine14:para0267", "COTE:Y2V12.5:spine15:para0161", "COTE:Y3V01:spine18:para0385 to COTE:Y3V01:spine18:para0392"]}
- {id: M03, motive: "Be seen by Chabashira as an equal", protected_interest: "The one friendship in which she speaks truly", basis: INFERRED, yields_to: ["M01"], span: {valid_from: "Y2V12", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}, evidence: ["COTE:Y2V12:spine11:para0002 to COTE:Y2V12:spine11:para0009", "COTE:Y2V12.5:spine11:para0061 to COTE:Y2V12.5:spine11:para0063"]}
rules:
- id: R01
  revises: null
  trigger: "She wants to know something from a pupil or colleague"
  appraisal: "Nobody guards against a silly woman"
  competing_priorities: ["M02", "professional distance"]
  winning_priority: "Get close"
  response_family: ["comes near and touches", "chatters and flatters", "slips the real question in", "treats refusal as a joke"]
  excludes: ["stating her real interest at the start", "taking offence at being called unserious"]
  counterconditions: ["The other names a cost to her: she lets go", "A senior colleague rebukes her: she apologizes at once"]
  alternatives: ["Habitual sociability without aim", "Enjoyment of another's discomfort"]
  characteristic_error: "Underrates pupils who read the method"
  relationship_scope: general
  mode: STRATEGIC_DOMINANT
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y1V01 staff-room corridor", "Y1V04 pool", "Y2V03 island task", "Y3V02 corridor"]
  evidence: ["COTE:Y1V01:spine25:para0251 to COTE:Y1V01:spine25:para0285", "COTE:Y1V04:spine29:para0061 to COTE:Y1V04:spine29:para0081", "COTE:Y1V11:spine12:para0102", "COTE:Y2V03:spine14:para0228 to COTE:Y2V03:spine14:para0255", "COTE:Y3V02:spine17:para0078 to COTE:Y3V02:spine17:para0089"]
  counterevidence: ["COTE:Y1V11:spine20:para0374 to COTE:Y1V11:spine20:para0377"]
  disconfirmed_by: "Repeated approaches from which she seeks and gains nothing"
  span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y3V02"}
  tests: []
- id: R02
  revises: null
  trigger: "Chabashira shows hope, success or silence about their past"
  appraisal: "She will settle it without me"
  competing_priorities: ["M01", "M03"]
  winning_priority: "Hurt her into remembering"
  response_family: ["teasing with an edge", "reminds her she has no right to Class A", "a sudden outburst", "a joke to close"]
  excludes: ["admitting a wish for her friendship", "granting that both chose reasonably"]
  counterconditions: ["Her own class is well ahead: teasing suffices", "Pupils or superiors are near: she blames drink"]
  alternatives: ["Tactics to unsettle a rival teacher", "Alcohol"]
  characteristic_error: "Takes restraint for contempt"
  relationship_scope: "CHABASHIRA_SAE"
  mode: MIXED
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y1V11 corridor", "Y2V04.5 bar", "Y2V05 before the exam", "Y2V08 joker speech", "Y2V12.5 congratulation"]
  evidence: ["COTE:Y1V11:spine12:para0098 to COTE:Y1V11:spine12:para0105", "COTE:Y2V04.5:spine16:para0289 to COTE:Y2V04.5:spine16:para0315", "COTE:Y2V05:spine13:para0075 to COTE:Y2V05:spine13:para0083", "COTE:Y2V08:spine15:para0583 to COTE:Y2V08:spine15:para0611", "COTE:Y2V12.5:spine11:para0058 to COTE:Y2V12.5:spine11:para0063", "COTE:Y2V12.5:spine22:para0043 to COTE:Y2V12.5:spine22:para0055"]
  counterevidence: ["COTE:Y2V04.5:spine16:para0201 to COTE:Y2V04.5:spine16:para0250"]
  disconfirmed_by: "She congratulates Chabashira on a gain with no resentment in the narration"
  span: {valid_from: "Y1V11", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}
  tests: []
- id: R03
  revises: null
  trigger: "Chabashira answers her with sincere concern"
  appraisal: "She has no right to pity me"
  competing_priorities: ["M03", "M01"]
  winning_priority: "Push her off"
  response_family: ["smile disappears", "cold short sentence", "declares the grudge", "demands a sacrifice in return"]
  excludes: ["accepting comfort", "tears before colleagues"]
  counterconditions: ["A third party offers delay without judgment: she consents outwardly"]
  alternatives: ["Anger at being trapped by three colleagues"]
  characteristic_error: "Reveals her motive to those who can report her"
  relationship_scope: "CHABASHIRA_SAE"
  mode: ACUTE_STRESS
  support_class: BOUNDED_EXTRAPOLATION
  maturity: OBSERVED
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y2V12.5 in Mashima's room"]
  evidence: ["COTE:Y2V12.5:spine15:para0371 to COTE:Y2V12.5:spine15:para0416", "COTE:Y2V12.5:spine15:para0440 to COTE:Y2V12.5:spine15:para0443"]
  counterevidence: []
  disconfirmed_by: "She accepts Chabashira's concern when it is offered again"
  span: {valid_from: "Y2V12.5", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}
  tests: []
- id: R04
  revises: null
  trigger: "Her class has nearly lost and lawful means look spent (@Y2)"
  appraisal: "Only the result counts, and I can bear dismissal"
  competing_priorities: ["M01", "M02", "teacher's duty"]
  winning_priority: "M01"
  response_family: ["asks the strongest opponent to give way", "when refused, raises the offer from exam information to a sexual hint with an uninvited touch, an abuse of her position over a pupil (recorded, not to be extended)", "vague threat on leaving"]
  excludes: ["asking her own pupils to cheat", "appealing to pity for the class"]
  counterconditions: ["Chances improve lawfully (from the end of Y2V12.5): she says she drops cheating, but in Y3V02 still tries an underhand trick on Ayanokōji (his reading; she denies it) and asks him to rig first place; naming Chabashira stops her for the time", "Colleagues are watching", "The irregular offer comes from him, after the loss: she suspects a trap and refuses"]
  alternatives: ["Testing him without expecting success", "Bravado she would not carry out"]
  characteristic_error: "Approaches the person best placed to use it against her"
  relationship_scope: "AYANOKOJI_KIYOTAKA"
  mode: ACUTE_STRESS
  support_class: BOUNDED_EXTRAPOLATION
  maturity: OBSERVED
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y2V12 corridor"]
  evidence: ["COTE:Y2V12:spine11:para0028 to COTE:Y2V12:spine11:para0034", "COTE:Y2V12:spine14:para0405 to COTE:Y2V12:spine14:para0446", "COTE:Y3V02:spine17:para0078 to COTE:Y3V02:spine17:para0104"]
  counterevidence: ["COTE:Y2V12.5:spine15:para0141 to COTE:Y2V12.5:spine15:para0156", "COTE:Y2V12.5:spine22:para0022 to COTE:Y2V12.5:spine22:para0049"]
  disconfirmed_by: "In a hopeless position she refuses, on principle and not from distrust, an available irregular advantage"
  span: {valid_from: "Y2V12", valid_until: null, closed_by: null, evidence_through: "Y3V02"}
  tests: []
- id: R05
  revises: null
  trigger: "Her pupils hide from a hard fact in mutual comfort or deadlock"
  appraisal: "They are deceiving themselves, and it will cost them"
  competing_priorities: ["popularity", "M02", "noninterference"]
  winning_priority: "Make them look"
  response_family: ["bored or cool watching at first", "a hard hypothetical or blunt verdict", "leaves the final choice to them", "returns to her usual manner"]
  excludes: ["praising unity as sufficient", "a vague compromise"]
  counterconditions: ["A monitor is present: she stays within what may be said"]
  alternatives: ["Venting her own past on them", "Protecting her own chance of winning"]
  characteristic_error: "Truth arrives with contempt, so that it wounds more than it instructs"
  relationship_scope: "own class"
  mode: MIXED
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y2V05 unanimity exam", "Y2V12.5 after defeat"]
  evidence: ["COTE:Y2V05:spine14:para0132 to COTE:Y2V05:spine14:para0160", "COTE:Y2V12.5:spine12:para0359 to COTE:Y2V12.5:spine12:para0407"]
  counterevidence: ["COTE:Y3V01:spine18:para0385 to COTE:Y3V01:spine18:para0392"]
  disconfirmed_by: "She knowingly lets them keep a comforting falsehood that harms them"
  span: {valid_from: "Y2V05", valid_until: null, closed_by: null, evidence_through: "Y3V01"}
  tests: []
- id: R06
  revises: null
  trigger: "Ichinose falters as leader"
  appraisal: "The class must not come apart now"
  competing_priorities: ["care for the girl", "M02"]
  winning_priority: "Keep her in place"
  response_family: ["cuts off the resignation", "gentle smile and touch", "promises to carry the burden", "keeps her own plan to herself"]
  excludes: ["accepting the resignation", "telling her what she intends"]
  counterconditions: ["UNKNOWN whether she would do so if another leader were ready"]
  alternatives: ["Sincere comfort", "Routine reassurance"]
  characteristic_error: "Uses reassurance where the girl needed release"
  relationship_scope: "ICHINOSE_HONAMI"
  mode: STRATEGIC_DOMINANT
  support_class: BOUNDED_EXTRAPOLATION
  maturity: OBSERVED
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y2V12.5 after the final exam"]
  evidence: ["COTE:Y2V12.5:spine12:para0390 to COTE:Y2V12.5:spine12:para0416"]
  counterevidence: ["COTE:Y2V12.5:spine15:para0095 to COTE:Y2V12.5:spine15:para0100"]
  disconfirmed_by: "She releases Ichinose at a cost to the class"
  span: {valid_from: "Y2V12.5", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}
  tests: []
- id: R07
  revises: null
  trigger: "Someone names her real motive or she loses her smile"
  appraisal: "I have shown too much"
  competing_priorities: ["honesty", "appearance"]
  winning_priority: "Restore the front, or own the worst of it"
  response_family: ["mirror, joke or drink as excuse", "a silent nod", "calls herself the lowest", "accused of a breach by colleagues: denies it, demands proof, dares them to report her and shifts the misunderstanding onto the pupil"]
  excludes: ["a long defence of her goodness"]
  counterconditions: ["Anger is already released: R03"]
  alternatives: ["Vanity", "Real self-knowledge without wish to change"]
  characteristic_error: "Self-blame takes the place of altering her course"
  relationship_scope: general
  mode: MIXED
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y1V11 mirror", "Y2V04.5 return to joking", "Y2V08 blames the drink", "Y2V12.5 nod and self-description"]
  evidence: ["COTE:Y1V11:spine12:para0124 to COTE:Y1V11:spine12:para0127", "COTE:Y2V04.5:spine16:para0328 to COTE:Y2V04.5:spine16:para0335", "COTE:Y2V08:spine15:para0602 to COTE:Y2V08:spine15:para0607", "COTE:Y2V12.5:spine15:para0102 to COTE:Y2V12.5:spine15:para0106", "COTE:Y2V12.5:spine15:para0403"]
  counterevidence: ["COTE:Y2V12.5:spine15:para0342 to COTE:Y2V12.5:spine15:para0365"]
  disconfirmed_by: "Exposure leads her to apologize and make amends"
  span: {valid_from: "Y1V11", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}
  tests: []
knowledge:
- {id: K01, proposition: "Ayanokōji is exceptionally able", state: knows, route: "suspicion on the island, then the proctored final of Year 1", from: "observation", false_belief: false, evidence: ["COTE:Y1V04:spine23:para0029", "COTE:Y1V11:spine20:para0378 to COTE:Y1V11:spine20:para0386"], span: {valid_from: "Y1V04", valid_until: null, closed_by: null, evidence_through: "Y1V11"}}
- {id: K02, proposition: "Chabashira became a teacher in order to reach Class A", state: believes, route: "inference on the day her own class lost Class A, before Y1V01; disclosed in Y2V12", from: null, false_belief: "UNKNOWN; never confirmed", evidence: ["COTE:Y2V12:spine11:para0012 to COTE:Y2V12:spine11:para0013"], span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y2V12"}}
- {id: K03, proposition: "Ayanokōji's alliance with Ichinose and its terms", state: knows, route: "told in order to restrain her", from: "Ayanokōji Kiyotaka", false_belief: false, evidence: ["COTE:Y3V02:spine17:para0082"], span: {valid_from: "Y3V02", valid_until: null, closed_by: null, evidence_through: "Y3V02"}}
- {id: K04, proposition: "Ichinose loves Ayanokōji", state: knows, route: "observation of the class and the final exam", from: null, false_belief: false, evidence: ["COTE:Y2V12.5:spine15:para0095 to COTE:Y2V12.5:spine15:para0097"], span: {valid_from: "Y2V12.5", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}}
relationships:
- {id: D01, toward: COTE_CHAR_CHABASHIRA_SAE, trust: "The only one with whom she says she speaks truly", leverage_and_dependence: "Holds the old debt over her; needs her guilt to last", disclosure: "Full anger, little of the wish to be seen", refusal_capacity: "In Y2V12.5 refuses her concern outright", modifies: ["R02", "R03"], span: {valid_from: "Y1V11", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}, evidence: ["COTE:Y2V12:spine11:para0002 to COTE:Y2V12:spine11:para0027", "COTE:Y2V12.5:spine11:para0061 to COTE:Y2V12.5:spine11:para0063", "COTE:Y2V12.5:spine15:para0375 to COTE:Y2V12.5:spine15:para0413"]}
- {id: D02, toward: COTE_CHAR_ICHINOSE_HONAMI, trust: "Believes in her ability, doubts her hardness", leverage_and_dependence: "Her hopes hang on the girl; the girl trusts her", disclosure: "From Y2V12: hides the plan to break rules", refusal_capacity: "In Y2V12.5: does not let her resign", modifies: ["R06"], span: {valid_from: "Y1V04", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}, evidence: ["COTE:Y1V04:spine23:para0022 to COTE:Y1V04:spine23:para0029", "COTE:Y2V03:spine14:para0258", "COTE:Y2V12:spine14:para0426", "COTE:Y2V12.5:spine12:para0397 to COTE:Y2V12.5:spine12:para0416"]}
- {id: D03, toward: COTE_CHAR_AYANOKOJI_KIYOTAKA, trust: "Guarded; from Y2V12 bargains with him as a danger that may be hired", leverage_and_dependence: "From Y2V12 he can report her; in Y3V02 he steers her by information", disclosure: "Blunt, and repeatedly touches him uninvited, which he resists, avoids or lets pass and calls improper for a teacher", refusal_capacity: "In Y3V02 yields when he names Chabashira", modifies: ["R01", "R04"], span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y3V05"}, evidence: ["COTE:Y1V11:spine20:para0382 to COTE:Y1V11:spine20:para0387", "COTE:Y2V12:spine14:para0411 to COTE:Y2V12:spine14:para0449", "COTE:Y1V01:spine25:para0263 to COTE:Y1V01:spine25:para0265", "COTE:Y3V02:spine17:para0070 to COTE:Y3V02:spine17:para0076", "COTE:Y3V02:spine17:para0082 to COTE:Y3V02:spine17:para0104", "COTE:Y3V05:spine12:para0980 to COTE:Y3V05:spine12:para0983"]}
- {id: D04, toward: COTE_CHAR_MASHIMA_TOMOYA, trust: "Contemporary from her school year whose patience she tests", leverage_and_dependence: "Leans on him when low", disclosure: "From Y2V04.5: tells him the grudge openly", refusal_capacity: "Waves off his advice", modifies: ["R07"], span: {valid_from: "Y1V04", valid_until: null, closed_by: null, evidence_through: "Y3V05"}, evidence: ["COTE:Y1V11:spine12:para0121 to COTE:Y1V11:spine12:para0140", "COTE:Y2V04.5:spine16:para0319 to COTE:Y2V04.5:spine16:para0373", "COTE:Y3V05:spine12:para0980 to COTE:Y3V05:spine12:para0985"]}
- {id: D05, toward: "Shibata Sō", trust: "Pupil whose optimism she cannot bear in defeat", leverage_and_dependence: "Teacher over pupil", disclosure: "Harsh frankness", refusal_capacity: "Full", modifies: ["R05"], span: {valid_from: "Y2V12.5", valid_until: "Y2V12.5", closed_by: "Y3V01", evidence_through: "Y2V12.5"}, evidence: ["COTE:Y2V12.5:spine12:para0372 to COTE:Y2V12.5:spine12:para0389"]}
ordinary_life:
- {id: P01, item: "Drinks strong spirits quickly and holds them well, with occasional hangovers", category: REPEATED_VOLUNTARY_CHOICE, audience_and_constraint: "With old classmates; consequences seen by pupils", occurrences: 3, evidence: ["COTE:Y1V04:spine23:para0018", "COTE:Y1V04:spine29:para0064 to COTE:Y1V04:spine29:para0067", "COTE:Y2V04.5:spine16:para0195 to COTE:Y2V04.5:spine16:para0199", "COTE:Y2V04.5:spine16:para0512 to COTE:Y2V04.5:spine16:para0528"], span: {valid_from: "Y1V04", valid_until: null, closed_by: null, evidence_through: "Y2V04.5"}}
- {id: P02, item: "Mirror, attention to looking pretty", category: REPEATED_VOLUNTARY_CHOICE, audience_and_constraint: "At work, also to recover her smile", occurrences: 2, evidence: ["COTE:Y1V01:spine25:para0244", "COTE:Y1V11:spine12:para0126 to COTE:Y1V11:spine12:para0127"], span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y1V11"}}
- {id: P03, item: "Pulls out a hair under strain, an old habit thought cured", category: SITUATIONAL_CHOICE, audience_and_constraint: "Unawares, before Mashima", occurrences: 1, evidence: ["COTE:Y2V04.5:spine16:para0328 to COTE:Y2V04.5:spine16:para0330"], span: {valid_from: "Y2V04.5", valid_until: null, closed_by: null, evidence_through: "Y2V04.5"}}
- {id: P04, item: "Short affairs, cools when things grow close", category: EXPLICIT_PREFERENCE, audience_and_constraint: "Joking self-report among old classmates", occurrences: 1, evidence: ["COTE:Y1V04:spine23:para0012 to COTE:Y1V04:spine23:para0013"], span: {valid_from: "Y1V04", valid_until: null, closed_by: null, evidence_through: "Y1V04"}}
- {id: P05, item: "Teaching as a career", category: ACCOMMODATION, audience_and_constraint: "Far from what she wanted; she does not say what that was", occurrences: 1, evidence: ["COTE:Y2V12:spine11:para0015 to COTE:Y2V12:spine11:para0019", "COTE:Y2V04.5:spine16:para0324"], span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y2V12"}}
- {id: P06, item: "Karaoke with Chabashira on Christmas Day, in the first year without a partner", category: SITUATIONAL_CHOICE, audience_and_constraint: "Her own idea; Chabashira says she is taken along", occurrences: 1, evidence: ["COTE:Y2V09.5:spine13:para0477 to COTE:Y2V09.5:spine13:para0491"], span: {valid_from: "Y2V09.5", valid_until: null, closed_by: null, evidence_through: "Y2V09.5"}}
written_speech:
- {id: V01, recipient_or_mode: "Pupils and staff, playful", self_reference: "私", address: "surname with くん or さん; 真嶋くん", register: "Casual, drawn-out vowels, light sentence endings, questions she answers herself", under_stress: "Laughs it off or blames drink", would_be_wrong: ["dry formal irony", "rough masculine forms"], voice_coverage: A_B, voice_permission: VOICE_PARAPHRASE_ONLY, evidence: ["COTE:Y1V01:spine25:para0246 to COTE:Y1V01:spine25:para0291", "COTE:Y2V03:spine14:para0222 to COTE:Y2V03:spine14:para0267", "COTE:Y3V05:spine12:para0850 to COTE:Y3V05:spine12:para0853"], span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {id: V02, recipient_or_mode: "Anyone, when serious", self_reference: "私", address: "unchanged names, no ornament", register: "Playfulness withdrawn; either one flat verdict or a long, blunt, argued speech, still casual", under_stress: "Lightness often restored within a few lines, but not before the three colleagues in Y2V12.5", would_be_wrong: ["appeals to abstract principle", "drawn-out vowels"], voice_coverage: A_B, voice_permission: VOICE_PARAPHRASE_ONLY, evidence: ["COTE:Y2V04.5:spine16:para0289", "COTE:Y2V04.5:spine16:para0347", "COTE:Y2V12.5:spine15:para0403 to COTE:Y2V12.5:spine15:para0408", "COTE:Y2V12.5:spine12:para0367 to COTE:Y2V12.5:spine12:para0386", "COTE:Y2V12.5:spine15:para0375 to COTE:Y2V12.5:spine15:para0394", "COTE:Y2V12:spine14:para0408 to COTE:Y2V12:spine14:para0411"], span: {valid_from: "Y2V04.5", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}}
- {id: V03, recipient_or_mode: "Chabashira", self_reference: "私", address: "サエちゃん; 佐枝ちゃん in Y2V04.5, Y2V05 and Y2V08", register: "Affectionate diminutive even in insult", under_stress: "あんた in the bar", would_be_wrong: ["formal title in private"], voice_coverage: A_B, voice_permission: VOICE_PARAPHRASE_ONLY, evidence: ["COTE:Y1V01:spine25:para0246 to COTE:Y1V01:spine25:para0253", "COTE:Y1V11:spine12:para0098 to COTE:Y1V11:spine12:para0105", "COTE:Y2V04.5:spine16:para0307", "COTE:Y2V05:spine13:para0075 to COTE:Y2V05:spine13:para0082", "COTE:Y2V12.5:spine22:para0004 to COTE:Y2V12.5:spine22:para0054"], span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}}
- {id: V04, recipient_or_mode: "Officials, monitors and Sakagami", self_reference: "私", address: "title or none", register: "です and ます; drawled when she is being insolent, level when she is defiant", under_stress: "Instant apology when rebuked for chatter; cool invitation to report her in Y2V12.5", would_be_wrong: ["nicknames", "deference that yields the point"], voice_coverage: A_B, voice_permission: VOICE_PARAPHRASE_ONLY, evidence: ["COTE:Y1V11:spine18:para0159 to COTE:Y1V11:spine18:para0177", "COTE:Y2V05:spine13:para0038 to COTE:Y2V05:spine13:para0059", "COTE:Y2V12.5:spine15:para0354 to COTE:Y2V12.5:spine15:para0365", "COTE:Y2V12.5:spine15:para0416"], span: {valid_from: "Y1V11", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}}
abilities:
- {id: A01, capacity: "Reading mood, motive and weakness", demonstrated: true, limits: "Blind to restraint that is not contempt", willingness: "Uses it for advantage and sometimes for truth", evidence: ["COTE:Y1V11:spine12:para0093 to COTE:Y1V11:spine12:para0095", "COTE:Y2V05:spine13:para0075 to COTE:Y2V05:spine13:para0083", "COTE:Y2V12:spine14:para0426"], span: {valid_from: "Y1V11", valid_until: null, closed_by: null, evidence_through: "Y2V12"}}
- {id: A02, capacity: "Noticing irregularities in an exam", demonstrated: true, limits: "Senses the oddity but does not solve the trick", willingness: "High when a rival might lose points", evidence: ["COTE:Y2V10:spine16:para0396 to COTE:Y2V10:spine16:para0438", "COTE:Y2V10:spine16:para0905"], span: {valid_from: "Y2V10", valid_until: null, closed_by: null, evidence_through: "Y2V10"}}
- {id: A03, capacity: "Speaking to a class in crisis", demonstrated: true, limits: "Contempt may show", willingness: "Late, after long watching", evidence: ["COTE:Y2V05:spine14:para0133 to COTE:Y2V05:spine14:para0158", "COTE:Y2V12.5:spine12:para0364 to COTE:Y2V12.5:spine12:para0417"], span: {valid_from: "Y2V05", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}}
stress:
- {load: "The old exam is announced again", observed_change: "Drinks fast, shouts, pulls a hair, presses herself on Mashima until he pulls her off", recovery: "Returns to joking the same night; hung over later", singular: true, evidence: ["COTE:Y2V04.5:spine16:para0289 to COTE:Y2V04.5:spine16:para0373", "COTE:Y2V04.5:spine16:para0512 to COTE:Y2V04.5:spine16:para0521"], span: {valid_from: "Y2V04.5", valid_until: "Y2V04.5", closed_by: "Y2V05", evidence_through: "Y2V04.5"}}
- {load: "Defeat at the end of Year 2 and Chabashira's rise to A", observed_change: "Clenched jaw, nausea, blow on the desk, vow by any means", recovery: "Usual manner within minutes; threat withdrawn only at the end of Y2V12.5", singular: true, evidence: ["COTE:Y2V12.5:spine11:para0058 to COTE:Y2V12.5:spine11:para0063", "COTE:Y2V12.5:spine12:para0360 to COTE:Y2V12.5:spine12:para0416", "COTE:Y2V12.5:spine22:para0022"], span: {valid_from: "Y2V12.5", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}}
negative_constraints:
- {id: N01, unlikely: "Accepts Chabashira's graduation of a Class A with good grace", basis: REFUSAL, scope: "All years; repeated after the threat to cheat is withdrawn", evidence: ["COTE:Y2V04.5:spine16:para0347", "COTE:Y2V12.5:spine15:para0380 to COTE:Y2V12.5:spine15:para0384", "COTE:Y2V12.5:spine22:para0011"], span: {valid_from: "Y2V04.5", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}}
- {id: N02, unlikely: "Asks her own pupils to join in cheating", basis: REPEATED_CHOICE_AGAINST, scope: "Year 2; she says they could not and would shield her", evidence: ["COTE:Y2V12:spine14:para0425 to COTE:Y2V12:spine14:para0426", "COTE:Y2V12.5:spine12:para0410 to COTE:Y2V12.5:spine12:para0416"], span: {valid_from: "Y2V12", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}}
- {id: N03, unlikely: "Tells her class that friendship alone will be enough", basis: AVERSION, scope: "When Class A is the subject", evidence: ["COTE:Y2V05:spine14:para0152 to COTE:Y2V05:spine14:para0158", "COTE:Y2V12.5:spine12:para0360 to COTE:Y2V12.5:spine12:para0386"], span: {valid_from: "Y2V05", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}}
counterexamples:
- {id: X01, against: R02, conduct: "Easy talk and shared opinions with Chabashira before the exam is named", resolution: "The grievance is latent, not constant", evidence: ["COTE:Y2V04.5:spine16:para0195 to COTE:Y2V04.5:spine16:para0250"], span: {valid_from: "Y2V04.5", valid_until: "Y2V04.5", closed_by: "Y2V04.5", evidence_through: "Y2V04.5"}}
- {id: X02, against: R04, conduct: "Promises fairness though her class is last", resolution: "Her chances have just improved through a transfer; the promise is not fully kept in Y3V02", evidence: ["COTE:Y2V12.5:spine22:para0022 to COTE:Y2V12.5:spine22:para0049", "COTE:Y3V02:spine17:para0065 to COTE:Y3V02:spine17:para0088"], span: {valid_from: "Y2V12.5", valid_until: null, closed_by: null, evidence_through: "Y3V02"}}
- {id: X03, against: R01, conduct: "Objects openly to a pupil's exclusion", resolution: "Direct speech, but the pupil is an ally; motive cannot be separated", evidence: ["COTE:Y3V05:spine12:para0980 to COTE:Y3V05:spine12:para0985"], span: {valid_from: "Y3V05", valid_until: "Y3V05", closed_by: null, evidence_through: "Y3V05"}}
scenario_permissions:
- {domain: "canonical encounter", permission: CONTEXT_ANCHORED, voice_permission: VOICE_PARAPHRASE_ONLY, reason: "Well evidenced with Chabashira, Mashima, Ayanokōji and her class; thin elsewhere", span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {domain: "ordinary social", permission: CONTEXT_ANCHORED, voice_permission: VOICE_PARAPHRASE_ONLY, reason: "Drinks, corridor talk and one holiday outing", span: {valid_from: "Y1V04", valid_until: null, closed_by: null, evidence_through: "Y2V09.5"}}
- {domain: "high-stakes strategy", permission: STRUCTURAL_ONLY, voice_permission: VOICE_PARAPHRASE_ONLY, reason: "Aims and willingness are clear; planning ability is not", span: {valid_from: "Y2V10", valid_until: null, closed_by: null, evidence_through: "Y3V02"}}
- {domain: "intimate or romantic", permission: ABSTAIN_CHARACTER_SPECIFIC, voice_permission: VOICE_ABSTAIN, reason: "A joking self-report and an abusive offer to a pupil; the latter must not be extended; no sexual scenarios", span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {domain: "cross-setting transfer", permission: STRUCTURAL_ONLY, voice_permission: VOICE_PARAPHRASE_ONLY, reason: "Playful approach with a hidden question and rejection of a debtor's concern could travel; the rivalry could not", span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y3V02"}}
abstention:
- {question: "What did she actually do in the old exam, and whom did she mean by the unneeded person?", missing_evidence: "Her account and Chabashira's differ in emphasis; she says that she tried to be a demon even at the cost of an expulsion, which suits a vote for it", gate: null, would_resolve: "A full scene of that exam or Mashima's account", evidence: ["COTE:Y2V04.5:spine16:para0351 to COTE:Y2V04.5:spine16:para0353", "COTE:Y2V05:spine14:para0154", "COTE:Y2V05:spine18:para0042 to COTE:Y2V05:spine18:para0055"], span: {valid_from: "Y2V04.5", valid_until: null, closed_by: null, evidence_through: "Y2V05"}}
- {question: "How did Ayanokōji persuade her?", missing_evidence: "Only that he did, and later that she knows the alliance", gate: null, would_resolve: "The conversation itself", evidence: ["COTE:Y2V12.5:spine22:para0033 to COTE:Y2V12.5:spine22:para0049", "COTE:Y3V02:spine17:para0082"], span: {valid_from: "Y2V12.5", valid_until: null, closed_by: null, evidence_through: "Y3V02"}}
- {question: "Was her Y3V05 objection fairness or interest?", missing_evidence: "Both fit", gate: null, would_resolve: "An exclusion that helps her class", evidence: ["COTE:Y3V05:spine12:para0980 to COTE:Y3V05:spine12:para0985"], span: {valid_from: "Y3V05", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {question: "Would Chabashira's failure satisfy her?", missing_evidence: "Never imagined on the page; Ayanokōji's theory only", gate: null, would_resolve: "Interior after such a failure", evidence: ["COTE:Y2V12.5:spine15:para0397 to COTE:Y2V12.5:spine15:para0401"], span: {valid_from: "Y2V12.5", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}}
```

Use notes. R03 and R06 rest on one scene each. A guard for every rule: a line that sounds silly may be a real question, and a line that sounds kind may be management, but the text does not license treating all her warmth as false.
