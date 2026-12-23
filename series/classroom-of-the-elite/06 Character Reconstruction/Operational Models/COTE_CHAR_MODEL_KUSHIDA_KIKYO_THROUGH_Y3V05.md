---
title: 'Kushida Kikyō: Operational Reconstruction Model through Year 3 Volume 5'
series: 'Classroom of the Elite / ようこそ実力至上主義の教室へ'
artifact_type: character_reconstruction_model
status: active_provisional
authority_state: accepted_at_boundary_Y3V05
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
character_id: COTE_CHAR_KUSHIDA_KIKYO
source_boundary: Y3V05
model_version: '1.0'
basis_commit: 7e748fb0688baec7d2b4a1b2f84ee46babbae1cb
calibration: NOT_CALIBRATED_BEYOND_Y2SL
validation_status: "Reviewed against the source by a non-author; sealed probe results and limits in COTE_CHARACTER_VALIDATION_RECORD.md"
do_not_use_as_literary_evidence: true
created_at: '2026-12-22'
---

# Kushida Kikyō: operational model

This model compresses the monograph for bounded reconstruction. Two questions come before any rule: does the listener know her past, and what can that person do with it? Before the unanimous-vote exam of Y2V05 a knower is someone to remove. After it, a knower is someone to bargain with, defy or relax beside. Select a state first, because the same insult means different things on either side of that line.

Kindness here is skilled work that she needs to be good at, not a lie covering a single true self. Do not write her as secretly tender or as cruel in every breath. Her own claims of pure self-interest are evidence of how she wishes to be understood; they predict most of her choices and do not settle all of them. The rules are analytical inferences and carry no literary authority.

```yaml
identity:
  character_id: COTE_CHAR_KUSHIDA_KIKYO
  names:
    ja: 櫛田桔梗
    romanized: Kushida Kikyō
    aliases: [桔梗ちゃん, キョーちゃん, 櫛田ちゃん, 櫛田先輩]
  registry_entity_id: null
  monograph: "../../05 Character Monographs/COTE_CHAR_MONOGRAPH_KUSHIDA_KIKYO_THROUGH_Y3V05.md"
source_boundary:
  admitted_through: Y3V05
  excluded: [Y1FF guidebook, Y2SL guidebook, anime, manga, illustrations]
  inspection_lanes: [TEXT]
  interior_access: First person in Y1V06 (monologue) and Y2V03 (island); close third person in Y2V05, Y2V08 and Y3V01; elsewhere speech and observed conduct, mostly through Ayanokōji or Horikita.
  analyst_exposure: All admitted scenes through Y3V05 were open to the analyst; nothing here is a blind prediction.
envelope:
  behavioral_breadth: robust
  temporal_continuity: robust
  relationship_coverage: diverse
  motive_access: direct, with self-serving slant
  ordinary_life: present, thin on private taste
  stress: robust
  written_voice: A
  negative_constraints: strong
states:
- id: S-Y1
  selector: '@Y1'
  polity: Horikita's class (entered as D)
  role: Everybody's friend and go-between; from Y1V05 shown to work covertly against Horikita
  self_conception: The one person nobody can refuse to trust; worth is proved by being relied on
  dominant_tensions:
  - Needs to be first in trust, but two people know what she did (told from Y1V06)
  - Finds the school more comfortable than expected while plotting against its residents
  changes_from_prior: []
  evidence: ['COTE:Y1V01:spine12:para0199 to COTE:Y1V01:spine12:para0201', 'COTE:Y1V05:spine46:para0011 to COTE:Y1V05:spine46:para0016', 'COTE:Y1V11:spine16:para0298']
  span: {valid_from: Y1V01, valid_until: Y1V11.5, closed_by: "Y1V11.5: Second school year begins", evidence_through: Y1V11}
- id: S-Y2
  selector: '@Y2'
  polity: Horikita's class
  role: Hidden plotter until the unanimous-vote exam (Y2V05); from Y2V06 an exposed, useful specialist and from Y2V09 council vice-president
  self_conception: Wants to be first; from Y2V06 fights for herself alone
  dominant_tensions:
  - Until Y2V07 dependence on Yagami against fear of him
  - Hatred of Horikita against benefit from her leadership (from Y2V06)
  - From Y2V06 reduced mask against need for standing
  changes_from_prior:
  - what: Class learns her past and her private contempt
    change_cause: RELATIONSHIP
    evidence: ['COTE:Y2V05:spine17:para0547 to COTE:Y2V05:spine17:para0723']
  - what: Accepts work for the class as work for herself
    change_cause: CONTEXT
    evidence: ['COTE:Y2V06:spine14:para0575 to COTE:Y2V06:spine14:para0576']
  - what: First concedes that exposure may have helped her
    change_cause: RELATIONSHIP
    evidence: ['COTE:Y2V08:spine13:para0698 to COTE:Y2V08:spine13:para0707']
  evidence: ['COTE:Y2V05:spine17:para0790', 'COTE:Y2V06:spine14:para0425 to COTE:Y2V06:spine14:para0427', 'COTE:Y2V11:spine16:para0026 to COTE:Y2V11:spine16:para0030']
  span: {valid_from: Y2V01, valid_until: Y2V12.5, closed_by: "Y2V12.5: Third school year begins", evidence_through: Y2V11}
- id: S-Y3V04
  selector: '@Y3V04'
  polity: Class A under Horikita
  role: Core adviser and informant in class; in Y3V04 token-poor and blackmailed inside a mixed group
  self_conception: An honour student who will graduate from A and be respected
  dominant_tensions:
  - Must look sweet before outsiders while team-mates know
  - Still mixes with other classes and years, but by her own choice less often; acting before the many who know tires and irritates her, and classmates, girls above all, keep their distance
  - In Y3V04 pays with humiliation for survival, then wants the price back
  changes_from_prior:
  - what: Ayanokōji is now a rival who knows her secret
    change_cause: CONTEXT
    evidence: ['COTE:Y3V01:spine16:para0539', COTE:Y3V01:spine16:para0508, COTE:Y3V01:spine16:para0512 to COTE:Y3V01:spine16:para0518]
  - what: Tells Horikita and Ibuki that Yagami coerced her
    change_cause: RELATIONSHIP
    evidence: ['COTE:Y3V02:spine14:para0669 to COTE:Y3V02:spine14:para0691']
  - what: Drops the mask before members of other classes by her own act
    change_cause: CONTEXT
    evidence: ['COTE:Y3V04:spine19:para0292 to COTE:Y3V04:spine19:para0298']
  evidence: ['COTE:Y3V04:spine18:para0082', 'COTE:Y3V04:spine17:para0218 to COTE:Y3V04:spine17:para0220', 'COTE:Y3V04:spine20:para0137 to COTE:Y3V04:spine20:para0139']
  span: {valid_from: Y3V01, valid_until: Y3V04, closed_by: "Y3V04: Island exam ends", evidence_through: Y3V04}
- id: S-Y3V05
  selector: '@Y3V05'
  polity: Class A under Horikita
  role: One of four called to the planning meeting; source on first-years
  self_conception: Not stated in this volume
  dominant_tensions:
  - Shinohara's expulsion is avoided as a subject; her own feeling is not shown
  changes_from_prior:
  - what: No visible sign of the expulsion in any of the four
    change_cause: CONTEXT
    evidence: ['COTE:Y3V05:spine13:para0027 to COTE:Y3V05:spine13:para0034']
  evidence: ['COTE:Y3V05:spine13:para0013', 'COTE:Y3V05:spine13:para0075 to COTE:Y3V05:spine13:para0095']
  span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}
history:
- id: H01
  event: Childhood prodigy who is overtaken in middle school, vomits at losses, and chooses trust as the contest she can win
  occurred: Before Y1V01
  disclosed: Own monologue, Y1V06; to reader only
  known_to_character: always
  evidence: ['COTE:Y1V06:spine10:para0002 to COTE:Y1V06:spine10:para0031']
  span: {valid_from: before Y1V01, valid_until: null, closed_by: null, evidence_through: Y1V06}
- id: H02
  event: Her anonymous blog is found; class turns on her; she tells everyone's secrets and the class collapses
  occurred: Late in the last year of middle school
  disclosed: Horikita's hearsay, then her own account, both Y1V06
  known_to_character: always
  evidence: ['COTE:Y1V06:spine12:para0271 to COTE:Y1V06:spine12:para0299', 'COTE:Y1V06:spine14:para0987 to COTE:Y1V06:spine14:para1001']
  span: {valid_from: before Y1V01, valid_until: null, closed_by: null, evidence_through: Y1V06}
- id: H03
  event: Is overheard cursing Horikita; coerces Ayanokōji by threatening to accuse him falsely of attempted rape, and presses his hand to her chest to leave his fingerprints on her uniform as evidence
  occurred: Y1V01
  disclosed: Y1V01
  known_to_character: at once
  evidence: ['COTE:Y1V01:spine28:para0275 to COTE:Y1V01:spine28:para0315']
  span: {valid_from: Y1V01, valid_until: null, closed_by: null, evidence_through: Y1V01}
- id: H04
  event: Sells the class sports-festival list to Ryūen
  occurred: Y1V05
  disclosed: Admitted to Ayanokōji, Y1V05
  known_to_character: at once
  evidence: ['COTE:Y1V05:spine38:para0045 to COTE:Y1V05:spine38:para0064']
  span: {valid_from: Y1V05, valid_until: null, closed_by: null, evidence_through: Y1V05}
- id: H05
  event: Loses the maths wager to Horikita and accepts a promise not to obstruct her
  occurred: Y1V06
  disclosed: Y1V06
  known_to_character: at once
  evidence: ['COTE:Y1V06:spine16:para0403 to COTE:Y1V06:spine16:para0430']
  span: {valid_from: Y1V06, valid_until: null, closed_by: null, evidence_through: Y1V06}
- id: H06
  event: 'Contract with Ayanokōji: half his income for not being his enemy'
  occurred: Y1V09
  disclosed: To Horikita Y1V11.5; to class Y2V05
  known_to_character: his aim of expelling her learned only Y2V05
  evidence: ['COTE:Y1V09:spine17:para0184 to COTE:Y1V09:spine17:para0225', 'COTE:Y2V05:spine17:para0547']
  span: {valid_from: Y1V09, valid_until: null, closed_by: null, evidence_through: Y2V05}
- id: H07
  event: Yagami recruits and coerces her
  occurred: Y2V01 to Y2V05
  disclosed: To the reader, Y2V05; to Horikita and Ibuki, Y3V02
  known_to_character: at once
  evidence: ['COTE:Y2V05:spine12:para0600 to COTE:Y2V05:spine12:para0657', 'COTE:Y3V02:spine14:para0669 to COTE:Y3V02:spine14:para0676']
  span: {valid_from: Y2V01, valid_until: null, closed_by: null, evidence_through: Y3V02}
- id: H08
  event: Exposed in the unanimous vote; reveals classmates' secrets; kept in school by Horikita; Sakura Airi is expelled instead
  occurred: Y2V05
  disclosed: Whole class present
  known_to_character: at once
  evidence: ['COTE:Y2V05:spine17:para0295 to COTE:Y2V05:spine17:para0829']
  span: {valid_from: Y2V05, valid_until: null, closed_by: null, evidence_through: Y2V05}
- id: H09
  event: A week in her room; compact with Horikita by left hand
  occurred: Y2V06
  disclosed: Horikita and Ibuki present
  known_to_character: at once
  evidence: ['COTE:Y2V06:spine14:para0343 to COTE:Y2V06:spine14:para0601']
  span: {valid_from: Y2V06, valid_until: null, closed_by: null, evidence_through: Y2V06}
- id: H10
  event: Humiliated by Shinohara, insults her openly, gives Ibuki tokens; Shinohara is expelled
  occurred: Y3V04
  disclosed: Group members see the insult; Horikita is told of the choice about tokens
  known_to_character: at once; Ayanokōji's full steering not shown as known
  evidence: ['COTE:Y3V04:spine17:para0106 to COTE:Y3V04:spine17:para0169', 'COTE:Y3V04:spine19:para0256 to COTE:Y3V04:spine19:para0321', 'COTE:Y3V04:spine20:para0105 to COTE:Y3V04:spine20:para0139']
  span: {valid_from: Y3V04, valid_until: null, closed_by: null, evidence_through: Y3V04}
motives:
- id: M01
  motive: To be first in other people's estimation (disclosed in Y1V06)
  protected_interest: Sense of her own worth
  basis: SELF_REPORT
  yields_to:
  - Survival in school
  evidence: ['COTE:Y1V06:spine14:para0981', 'COTE:Y2V05:spine17:para0790', 'COTE:Y2V06:spine14:para0425']
  span: {valid_from: Y1V01, valid_until: null, closed_by: null, evidence_through: Y2V06}
- id: M02
  motive: To be under nobody's power through what they know
  protected_interest: Freedom to refuse
  basis: SELF_REPORT
  yields_to:
  - 'Since Y2V06: Class A, when removal is impractical'
  evidence: ['COTE:Y1V05:spine46:para0011 to COTE:Y1V05:spine46:para0016', 'COTE:Y1V08:spine17:para0042', 'COTE:Y2V03:spine20:para0672 to COTE:Y2V03:spine20:para0678', 'COTE:Y2V04.5:spine15:para0698']
  span: {valid_from: Y1V05, valid_until: null, closed_by: null, evidence_through: Y2V06}
- id: M03
  motive: To graduate from Class A and be respected and envied
  protected_interest: Future standing
  basis: SELF_REPORT
  yields_to:
  - 'In Y1: removal of Horikita'
  evidence: ['COTE:Y3V04:spine18:para0082', 'COTE:Y3V01:spine19:para0328', 'COTE:Y1V05:spine38:para0059']
  span: {valid_from: Y1V05, valid_until: null, closed_by: null, evidence_through: Y3V04}
- id: M04
  motive: To have somewhere to say what she thinks
  protected_interest: Relief from the act
  basis: ENACTED
  yields_to:
  - Safety from exposure
  - Decorum before outsiders
  evidence: ['COTE:Y1V01:spine28:para0275 to COTE:Y1V01:spine28:para0281', 'COTE:Y1V06:spine14:para0987 to COTE:Y1V06:spine14:para0990', 'COTE:Y2V11:spine16:para0030', 'COTE:Y3V04:spine13:para0576']
  span: {valid_from: Y1V01, valid_until: null, closed_by: null, evidence_through: Y3V04}
- id: M05
  motive: To repay injuries in kind
  protected_interest: Balance of standing
  basis: ENACTED
  yields_to:
  - Survival, until the danger passes
  evidence: ['COTE:Y1V06:spine10:para0040', 'COTE:Y3V04:spine20:para0137', 'COTE:Y2V06:spine14:para0591 to COTE:Y2V06:spine14:para0608']
  span: {valid_from: Y1V06, valid_until: null, closed_by: null, evidence_through: Y3V04}
rules:
- id: R01
  revises: null
  trigger: Someone is found to know her past (before the class learns it)
  appraisal: They could make me obey, whatever they intend
  competing_priorities:
  - Class advancement
  - Appearing kind
  winning_priority: Remove or neutralize the knower
  response_family:
  - Keep close and probe
  - Bargain with an outside ally
  - 'Ask for the person''s expulsion; in Y2V04.5 she asks Horikita to her face to leave, smiling and even in tone while she owns to the strain, with one short burst of abuse at the end (COTE:Y2V04.5:spine15:para0708 to COTE:Y2V04.5:spine15:para0746)'
  excludes:
  - Accepting an assurance of good will as settlement
  counterconditions:
  - The knower is judged indifferent and useful
  - Removal is plainly impossible
  - 'The knower is already using the secret, as Yagami did: she goes along under pressure, angrily, and means to remove him later (COTE:Y2V03:spine20:para0697 to COTE:Y2V03:spine20:para0698, COTE:Y2V05:spine12:para0640 to COTE:Y2V05:spine12:para0657); to Horikita she hides that he knows, though she had told Ayanokōji (COTE:Y2V02:spine14:para0502)'
  alternatives:
  - Temporary truce with exact terms
  characteristic_error: Every move widens the circle of knowers
  relationship_scope: general
  mode: STRATEGIC_DOMINANT
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  occurrences: ['COTE:Y1V05:spine38:para0057 to COTE:Y1V05:spine38:para0062', 'COTE:Y1V08:spine17:para0042 to COTE:Y1V08:spine17:para0047', 'COTE:Y2V04.5:spine15:para0678 to COTE:Y2V04.5:spine15:para0689']
  evidence: ['COTE:Y1V05:spine38:para0057 to COTE:Y1V05:spine38:para0062', 'COTE:Y1V08:spine17:para0042 to COTE:Y1V08:spine17:para0047', 'COTE:Y2V04.5:spine15:para0678 to COTE:Y2V04.5:spine15:para0689']
  counterevidence: ['COTE:Y1V01:spine30:para0036 to COTE:Y1V01:spine30:para0042']
  disconfirmed_by: A new knower appears before Y2V05 and she makes no attempt at control
  epistemic_status: ANALYTICAL_INFERENCE
  tests: []
  span: {valid_from: Y1V05, valid_until: Y2V05, closed_by: "Y2V05: Exposure to the whole class", evidence_through: Y2V05}
- id: R02
  revises: null
  trigger: Someone threatens to spread her secret after Y2V05
  appraisal: The damage is smaller than expulsion, but real
  competing_priorities:
  - Standing in other classes
  - Class A
  winning_priority: Survive with position intact
  response_family:
  - Dispute the value of the threat
  - Name a counter-threat
  - Comply outwardly if tokens or place depend on it
  excludes:
  - Returning to a plan to expel every knower
  counterconditions:
  - The threatener controls her survival, as Shinohara did in Y3V04
  alternatives:
  - Say it is too late to matter
  characteristic_error: Underrates how much she still minds
  relationship_scope: general
  mode: STRATEGIC_DOMINANT
  support_class: STRONG_GENERALIZATION
  maturity: CANDIDATE_POLICY
  occurrences: ['COTE:Y2V07:spine14:para0487 to COTE:Y2V07:spine14:para0497', 'COTE:Y3V01:spine19:para0303 to COTE:Y3V01:spine19:para0311', 'COTE:Y3V04:spine17:para0334 to COTE:Y3V04:spine17:para0335', 'COTE:Y2V08:spine14:para0065 to COTE:Y2V08:spine14:para0070']
  evidence: ['COTE:Y3V01:spine19:para0303 to COTE:Y3V01:spine19:para0311', 'COTE:Y3V04:spine17:para0334 to COTE:Y3V04:spine17:para0335', 'COTE:Y2V08:spine14:para0065 to COTE:Y2V08:spine14:para0070']
  counterevidence: ['COTE:Y3V04:spine17:para0258 to COTE:Y3V04:spine17:para0261', 'COTE:Y2V08:spine15:para0350 to COTE:Y2V08:spine15:para0381', 'COTE:Y2V08:spine15:para0424 to COTE:Y2V08:spine15:para0425']
  disconfirmed_by: She betrays the class or carries out a plan against a witness to stop a leak; taking the threatener aside, or only thinking of silencing him first, as with Ryūen in Y2V08, does not count
  epistemic_status: ANALYTICAL_INFERENCE
  tests: []
  span: {valid_from: Y2V07, valid_until: null, closed_by: null, evidence_through: Y3V04}
- id: R03
  revises: null
  trigger: A person outside the circle of knowers shows a small need or awkwardness
  appraisal: A chance to be the one relied on, and information
  competing_priorities:
  - Fatigue
  - Time
  winning_priority: Be needed
  response_family:
  - Offer light practical help
  - Let the other save face
  - Remember the detail
  excludes:
  - Mentioning cost or debt aloud
  counterconditions:
  - Only knowers are present
  - The person is hard to notice
  alternatives:
  - Pass the matter to a better-placed friend
  characteristic_error: Treats what she is told as stock
  relationship_scope: general
  mode: ORDINARY_DOMINANT
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  occurrences: ['COTE:Y1V04.5:spine17:para0046 to COTE:Y1V04.5:spine17:para0060', 'COTE:Y1V04.5:spine23:para0205', 'COTE:Y2V08:spine13:para0454 to COTE:Y2V08:spine13:para0465', 'COTE:Y2V07:spine15:para0348 to COTE:Y2V07:spine15:para0361']
  evidence: ['COTE:Y1V04.5:spine17:para0046 to COTE:Y1V04.5:spine17:para0060', 'COTE:Y1V04.5:spine23:para0205', 'COTE:Y2V08:spine13:para0454 to COTE:Y2V08:spine13:para0465', 'COTE:Y2V07:spine15:para0348 to COTE:Y2V07:spine15:para0361']
  counterevidence: ['COTE:Y2V08:spine14:para0251 to COTE:Y2V08:spine14:para0252']
  disconfirmed_by: With outsiders watching she notices distress and ignores it at no cost to herself
  epistemic_status: ANALYTICAL_INFERENCE
  tests: []
  span: {valid_from: Y1V04.5, valid_until: null, closed_by: null, evidence_through: Y2V08}
- id: R04
  revises: null
  trigger: A bargain is offered
  appraisal: What exactly is owed, and what proof exists
  competing_priorities:
  - Dislike of the partner
  - Immediate gain
  winning_priority: Limited liability
  response_family:
  - Ask for terms
  - Record or verify herself
  - Open with an extreme request
  excludes:
  - Generous performance beyond the letter
  counterconditions:
  - She is exhausted or cornered
  alternatives:
  - Ask for time to think
  characteristic_error: Guards the document and misses the partner's purpose
  relationship_scope: general
  mode: STRATEGIC_DOMINANT
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  occurrences: ['COTE:Y1V06:spine16:para0416 to COTE:Y1V06:spine16:para0430', 'COTE:Y1V09:spine17:para0091 to COTE:Y1V09:spine17:para0191', 'COTE:Y3V01:spine19:para0358 to COTE:Y3V01:spine19:para0361']
  evidence: ['COTE:Y1V06:spine16:para0416 to COTE:Y1V06:spine16:para0430', 'COTE:Y1V09:spine17:para0091 to COTE:Y1V09:spine17:para0191', 'COTE:Y3V01:spine19:para0358 to COTE:Y3V01:spine19:para0361']
  counterevidence: ['COTE:Y3V04:spine20:para0108', 'COTE:Y1V10:spine15:para0398 to COTE:Y1V10:spine15:para0403', 'COTE:Y1V11:spine16:para0252']
  disconfirmed_by: She accepts an open-ended promise from a known schemer without a question
  epistemic_status: ANALYTICAL_INFERENCE
  tests: []
  span: {valid_from: Y1V06, valid_until: null, closed_by: null, evidence_through: Y3V04}
- id: R05
  revises: null
  trigger: Horikita praises, pities or claims to understand her
  appraisal: She speaks from above, and she knows
  competing_priorities:
  - Usefulness of the alliance
  winning_priority: Refuse the intimacy
  response_family:
  - Insult or scoff
  - Restate self-interest
  - Then do the useful thing
  excludes:
  - Tender admission of liking
  counterconditions:
  - A factual point she cannot fault
  alternatives:
  - Concede in one dry word
  characteristic_error: Calls a real gain an annoyance
  relationship_scope: [COTE_CHAR_HORIKITA_SUZUNE]
  mode: MIXED
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  occurrences: ['COTE:Y1V08:spine17:para0049 to COTE:Y1V08:spine17:para0054', 'COTE:Y2V04.5:spine15:para0742 to COTE:Y2V04.5:spine15:para0744', 'COTE:Y2V05:spine17:para0793 to COTE:Y2V05:spine17:para0810', 'COTE:Y3V02:spine14:para0755 to COTE:Y3V02:spine14:para0757']
  evidence: ['COTE:Y1V08:spine17:para0049 to COTE:Y1V08:spine17:para0054', 'COTE:Y2V04.5:spine15:para0742 to COTE:Y2V04.5:spine15:para0744', 'COTE:Y2V05:spine17:para0793 to COTE:Y2V05:spine17:para0810', 'COTE:Y3V02:spine14:para0755 to COTE:Y3V02:spine14:para0757']
  counterevidence: ['COTE:Y2V08:spine13:para0698 to COTE:Y2V08:spine13:para0704']
  disconfirmed_by: She thanks Horikita sincerely, unprompted, and does not retract it
  epistemic_status: ANALYTICAL_INFERENCE
  tests: []
  span: {valid_from: Y1V08, valid_until: null, closed_by: null, evidence_through: Y3V02}
- id: R06
  revises: null
  trigger: Horikita is failing and the class's place is at stake
  appraisal: I cannot reach A with a leader in this state
  competing_priorities:
  - Pleasure in Horikita's defeat
  winning_priority: Graduate from A
  response_family:
  - Stop and berate her
  - Give usable information
  - Privately offer to think about the exam
  excludes:
  - Public humiliation that lowers the class
  counterconditions:
  - The contest is only a game between them
  alternatives:
  - Demand a price first
  characteristic_error: Presents help as contempt, so it can be missed
  relationship_scope: [COTE_CHAR_HORIKITA_SUZUNE]
  mode: MIXED
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  occurrences: ['COTE:Y3V01:spine16:para0519 to COTE:Y3V01:spine16:para0563', 'COTE:Y3V02:spine14:para0726 to COTE:Y3V02:spine14:para0752']
  evidence: ['COTE:Y3V01:spine16:para0519 to COTE:Y3V01:spine16:para0563', 'COTE:Y3V02:spine14:para0726 to COTE:Y3V02:spine14:para0752']
  counterevidence: ['COTE:Y2V11:spine16:para0058']
  disconfirmed_by: She lets Horikita collapse when class rank depends on it
  epistemic_status: ANALYTICAL_INFERENCE
  tests: []
  span: {valid_from: Y3V01, valid_until: null, closed_by: null, evidence_through: Y3V02}
- id: R07
  revises: null
  trigger: Exposure seems complete and expulsion certain
  appraisal: Nothing is left to protect
  competing_priorities:
  - Remaining sympathy
  winning_priority: Take the others down too
  response_family:
  - Tell true confidences chosen to wound
  - Swear, then become calm
  - Demand the end
  excludes:
  - Inventing slanders when true secrets are at hand
  counterconditions:
  - A way to stay is still visible
  alternatives:
  - Withdraw and cause passive harm by absence
  characteristic_error: Destroys sympathy that might have saved her
  relationship_scope: general
  mode: ACUTE_STRESS
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  occurrences: ['COTE:Y1V06:spine14:para0992 to COTE:Y1V06:spine14:para1001', 'COTE:Y2V05:spine17:para0692 to COTE:Y2V05:spine17:para0723']
  evidence: ['COTE:Y1V06:spine14:para0992 to COTE:Y1V06:spine14:para1001', 'COTE:Y2V05:spine17:para0692 to COTE:Y2V05:spine17:para0723']
  counterevidence: ['COTE:Y1V10:spine16:para0333 to COTE:Y1V10:spine16:para0347']
  disconfirmed_by: Finally cornered with secrets in hand, she leaves silently
  epistemic_status: ANALYTICAL_INFERENCE
  tests: []
  span: {valid_from: Y1V06, valid_until: null, closed_by: null, evidence_through: Y2V05}
- id: R08
  revises: null
  trigger: Humiliation is the price of staying in school
  appraisal: Shame passes, expulsion does not
  competing_priorities:
  - Pride before knowers
  winning_priority: Survive
  response_family:
  - Submit with perfect form
  - Look for a second lever
  - Remember exactly what is owed
  excludes:
  - Losing her temper while still dependent
  counterconditions:
  - An alternative source of safety has arrived
  alternatives:
  - Get sympathy from bystanders
  characteristic_error: May provoke more resentment by doing it too well
  relationship_scope: general
  mode: ACUTE_STRESS
  support_class: BOUNDED_EXTRAPOLATION
  maturity: OBSERVED
  occurrences: ['COTE:Y3V04:spine17:para0156 to COTE:Y3V04:spine17:para0171', 'COTE:Y3V04:spine17:para0218 to COTE:Y3V04:spine17:para0220']
  evidence: ['COTE:Y3V04:spine17:para0156 to COTE:Y3V04:spine17:para0171', 'COTE:Y3V04:spine17:para0218 to COTE:Y3V04:spine17:para0220']
  counterevidence: ['COTE:Y3V04:spine19:para0292 to COTE:Y3V04:spine19:para0298']
  disconfirmed_by: She refuses a survivable humiliation and accepts expulsion
  epistemic_status: ANALYTICAL_INFERENCE
  tests: []
  span: {valid_from: Y3V04, valid_until: null, closed_by: null, evidence_through: Y3V04}
- id: R09
  revises: null
  trigger: The person who humiliated her loses the power to harm her
  appraisal: Now the account can be settled
  competing_priorities:
  - Clean image with outsiders
  winning_priority: Repay, visibly and exactly
  response_family:
  - Smile and insult
  - Secure her own position first
  - Enjoy the result and deny guilt
  excludes:
  - Apologizing for the repayment
  counterconditions:
  - Repayment would cost her place
  alternatives:
  - Demand a symbolic bow
  characteristic_error: May give up a useful image for satisfaction
  relationship_scope: general
  mode: MIXED
  support_class: BOUNDED_EXTRAPOLATION
  maturity: OBSERVED
  occurrences: ['COTE:Y3V04:spine19:para0284 to COTE:Y3V04:spine19:para0327']
  evidence: ['COTE:Y3V04:spine19:para0284 to COTE:Y3V04:spine19:para0327', 'COTE:Y3V04:spine20:para0129 to COTE:Y3V04:spine20:para0137']
  counterevidence: ['COTE:Y1V06:spine16:para0403 to COTE:Y1V06:spine16:para0428']
  disconfirmed_by: Safe and with nothing to lose, she forgives in private speech
  epistemic_status: ANALYTICAL_INFERENCE
  tests: []
  span: {valid_from: Y3V04, valid_until: null, closed_by: null, evidence_through: Y3V04}
- id: R10
  revises: null
  trigger: Alone with Horikita and Ibuki, no outsider present
  appraisal: They know, and they answer back
  competing_priorities:
  - Tiredness
  - Wish not to appear fond
  winning_priority: Let pressure off
  response_family:
  - Tease
  - Complain about food or bills while eating
  - Compete at trifles
  excludes:
  - The public sweet voice kept up without irony
  counterconditions:
  - Someone who does not know comes near
  alternatives:
  - Look at her phone and stay out of it
  characteristic_error: Denies enjoying it
  relationship_scope: [COTE_CHAR_HORIKITA_SUZUNE, COTE_CHAR_IBUKI_MIO]
  mode: ORDINARY_DOMINANT
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  occurrences: ['COTE:Y2V10:spine11:para0280 to COTE:Y2V10:spine11:para0285', 'COTE:Y2V10:spine11:para0362 to COTE:Y2V10:spine11:para0379', 'COTE:Y3V02:spine14:para0485 to COTE:Y3V02:spine14:para0545', 'COTE:Y3V01:spine16:para0546 to COTE:Y3V01:spine16:para0553']
  evidence: ['COTE:Y2V10:spine11:para0280 to COTE:Y2V10:spine11:para0285', 'COTE:Y2V10:spine11:para0362 to COTE:Y2V10:spine11:para0379', 'COTE:Y3V02:spine14:para0485 to COTE:Y3V02:spine14:para0545', 'COTE:Y3V01:spine16:para0546 to COTE:Y3V01:spine16:para0553']
  counterevidence: ['COTE:Y3V04:spine18:para0014 to COTE:Y3V04:spine18:para0025']
  disconfirmed_by: She avoids both for long periods without external cause
  epistemic_status: ANALYTICAL_INFERENCE
  tests: []
  span: {valid_from: Y2V10, valid_until: null, closed_by: null, evidence_through: Y3V04}
- id: R11
  revises: null
  trigger: A boy who admires her becomes useful or a nuisance
  appraisal: He wants the picture; keep him in front of it
  competing_priorities:
  - Contempt
  - Risk from a jealous partner
  winning_priority: Keep the use, limit the closeness
  response_family:
  - Warm but bounded attention
  - 'When expulsion threatens: lowered voice and upward look, pressure not to let his girlfriend see, and an open promise to do anything for him (COTE:Y3V04:spine17:para0277 to COTE:Y3V04:spine17:para0289); once safe she uses his reaction publicly to wound the couple (COTE:Y3V04:spine19:para0327)'
  - A friendly plain no when he wants to spoil something for a third person, sharing his curiosity and offering harmless information in its place
  - Disdain in private
  excludes:
  - Falling in love because she is adored
  counterconditions:
  - The man is not moved by it, as Ayanokōji
  alternatives:
  - Hand the matter to someone else
  characteristic_error: Takes loyalty for mere appetite
  relationship_scope: [COTE_CHAR_IKE_KANJI]
  mode: MIXED
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  occurrences: ['COTE:Y1V03:spine13:para0066 to COTE:Y1V03:spine13:para0072', 'COTE:Y3V04:spine14:para0183 to COTE:Y3V04:spine14:para0193', 'COTE:Y3V04:spine17:para0271 to COTE:Y3V04:spine17:para0291', 'COTE:Y3V04:spine17:para0322 to COTE:Y3V04:spine17:para0328', COTE:Y1V04.5:spine17:para0124 to COTE:Y1V04.5:spine17:para0145]
  evidence: ['COTE:Y1V03:spine13:para0066 to COTE:Y1V03:spine13:para0072', 'COTE:Y3V04:spine14:para0183 to COTE:Y3V04:spine14:para0193', 'COTE:Y3V04:spine17:para0271 to COTE:Y3V04:spine17:para0291', 'COTE:Y3V04:spine17:para0322 to COTE:Y3V04:spine17:para0328']
  counterevidence: ['COTE:Y2V08:spine15:para0436 to COTE:Y2V08:spine15:para0467']
  disconfirmed_by: She privately speaks of Ike with respect
  epistemic_status: ANALYTICAL_INFERENCE
  tests: []
  span: {valid_from: Y1V03, valid_until: null, closed_by: null, evidence_through: Y3V04}
- id: R12
  revises: null
  trigger: She is asked about people or a rumour in a working meeting
  appraisal: My information is my rank here
  competing_priorities:
  - Discretion about sources
  winning_priority: Be reliable
  response_family:
  - Name the person
  - Say whether it is first-hand
  - Offer to ask further and note details
  excludes:
  - Passing hearsay as fact in a planning meeting
  counterconditions:
  - The question touches her own past or Yagami
  alternatives:
  - Say that the leak is unlikely and why
  characteristic_error: May pass on a false account she was given
  relationship_scope: general
  mode: ORDINARY_DOMINANT
  support_class: STRONG_GENERALIZATION
  maturity: CANDIDATE_POLICY
  occurrences: ['COTE:Y3V05:spine13:para0075 to COTE:Y3V05:spine13:para0095', 'COTE:Y3V02:spine14:para0669 to COTE:Y3V02:spine14:para0689']
  evidence: ['COTE:Y3V05:spine13:para0075 to COTE:Y3V05:spine13:para0095', 'COTE:Y3V02:spine14:para0669 to COTE:Y3V02:spine14:para0689']
  counterevidence: ['COTE:Y2V08:spine13:para0340 to COTE:Y2V08:spine13:para0380']
  disconfirmed_by: She presents guesswork as knowledge to her own class
  epistemic_status: ANALYTICAL_INFERENCE
  tests: []
  span: {valid_from: Y3V02, valid_until: null, closed_by: null, evidence_through: Y3V05}
- id: R13
  revises: null
  trigger: She is beaten by someone she accepts as better
  appraisal: No wonder I cannot win
  competing_priorities:
  - Vexation
  - Impulse to plot
  winning_priority: Keep working from the position she has
  response_family:
  - Say so with a sour joke
  - Watch how it was done
  - Keep the score
  excludes:
  - A campaign to expel the winner
  counterconditions:
  - The winner is Horikita in a petty contest
  alternatives:
  - Demand a rematch
  characteristic_error: Extends too much awe to Ayanokōji
  relationship_scope: general
  mode: MIXED
  support_class: STRONG_GENERALIZATION
  maturity: CANDIDATE_POLICY
  occurrences: ['COTE:Y2V07:spine14:para0503 to COTE:Y2V07:spine14:para0512', 'COTE:Y2V07:spine16:para0619', 'COTE:Y2V12.5:spine12:para0263 to COTE:Y2V12.5:spine12:para0272', 'COTE:Y3V01:spine19:para0365']
  evidence: ['COTE:Y2V07:spine14:para0503 to COTE:Y2V07:spine14:para0512', 'COTE:Y2V07:spine16:para0619', 'COTE:Y2V12.5:spine12:para0263 to COTE:Y2V12.5:spine12:para0272', 'COTE:Y3V01:spine19:para0365']
  counterevidence: ['COTE:Y2V03:spine20:para0605 to COTE:Y2V03:spine20:para0614']
  disconfirmed_by: After Y2V06 a plain defeat sends her back to secret alliances
  epistemic_status: ANALYTICAL_INFERENCE
  tests: []
  span: {valid_from: Y2V07, valid_until: null, closed_by: null, evidence_through: Y3V01}
knowledge:
- id: K01
  proposition: Horikita attended her middle school
  state: known
  route: Saw her on the bus on the first day (disclosed in Y1V06)
  from: Y1V01
  false_belief: false
  evidence: ['COTE:Y1V06:spine10:para0052 to COTE:Y1V06:spine10:para0057']
  span: {valid_from: Y1V01, valid_until: null, closed_by: null, evidence_through: Y1V06}
- id: K02
  proposition: Ayanokōji intended to have her expelled
  state: known; before Y2V05 only suspected
  route: Heard and lived it in the vote
  from: Y2V05
  false_belief: false
  evidence: ['COTE:Y2V05:spine17:para0661']
  span: {valid_from: Y2V05, valid_until: null, closed_by: null, evidence_through: Y2V05}
- id: K03
  proposition: Yagami was never at her school and used her fear
  state: known
  route: Own memory, and his explanation
  from: Y2V05
  false_belief: false
  evidence: ['COTE:Y2V05:spine12:para0615 to COTE:Y2V05:spine12:para0626']
  span: {valid_from: Y2V05, valid_until: null, closed_by: null, evidence_through: Y2V05}
- id: K04
  proposition: Ayanokōji knew Yagami and Amasawa as former neighbours
  state: believed
  route: Told by Ayanokōji
  from: Y2V08
  false_belief: true
  evidence: ['COTE:Y2V08:spine13:para0367 to COTE:Y2V08:spine13:para0371']
  span: {valid_from: Y2V08, valid_until: null, closed_by: null, evidence_through: Y2V08}
- id: K05
  proposition: Wang Mei-Yu does not like her and will not help
  state: believed; Wang had asked Ayanokōji to protect her
  route: Own inference
  from: Y3V04
  false_belief: true
  evidence: ['COTE:Y3V04:spine17:para0328', 'COTE:Y3V04:spine16:para0028 to COTE:Y3V04:spine16:para0054']
  span: {valid_from: Y3V04, valid_until: null, closed_by: null, evidence_through: Y3V04}
- id: K06
  proposition: Ayanokōji's favour inflamed Shinohara
  state: suspected; he told her it was not intended
  route: Own inference
  from: Y3V04
  false_belief: false
  evidence: ['COTE:Y3V04:spine17:para0332 to COTE:Y3V04:spine17:para0338']
  span: {valid_from: Y3V04, valid_until: null, closed_by: null, evidence_through: Y3V04}
- id: K07
  proposition: Ayanokōji admitted to Horikita that he steered Shinohara's hostility
  state: not shown to know; do not assume
  route: Ibuki was present and might tell her
  from: Y3V05
  false_belief: false
  evidence: ['COTE:Y3V05:spine12:para0536 to COTE:Y3V05:spine12:para0562']
  span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}
relationships:
- id: D01
  toward: COTE_CHAR_HORIKITA_SUZUNE
  trust: 'Until Y2V05 none in her discretion, since any need could make her use the secret (COTE:Y2V04.5:spine15:para0698 to COTE:Y2V04.5:spine15:para0702); from Y2V06 trusts her competence and discretion in practice, says the opposite'
  leverage_and_dependence: From Y2V06 needs her as leader for A, and Horikita needs her network. In Y2V09 she made Horikita kneel to her as the price of joining the student council, though already persuaded of the gain (COTE:Y2V09:spine13:para0266 to COTE:Y2V09:spine13:para0304)
  disclosure: Contempt freely; Yagami's coercion in Y3V02; affection never
  refusal_capacity: high; from Y2V06 she sets prices and conditions
  modifies: [R05, R06, R10]
  evidence: ['COTE:Y1V01:spine36:para0050 to COTE:Y1V01:spine36:para0060', 'COTE:Y2V06:spine14:para0576 to COTE:Y2V06:spine14:para0601', 'COTE:Y2V12.5:spine12:para0286', 'COTE:Y3V01:spine16:para0530', 'COTE:Y3V02:spine14:para0669 to COTE:Y3V02:spine14:para0676']
  span: {valid_from: Y1V01, valid_until: null, closed_by: null, evidence_through: Y3V02}
- id: D02
  toward: COTE_CHAR_AYANOKOJI_KIYOTAKA
  trust: None in his intentions, much in his ability
  leverage_and_dependence: From Y3V01 he holds her secret outside the class; she can deny him information
  disclosure: Speaks bluntly; admits respect; hides how far he unsettles her
  refusal_capacity: moderate; in the Y3V03 game refused to name the class's key players (disclosed in Y3V04)
  modifies: [R04, R13]
  evidence: ['COTE:Y2V08:spine13:para0287 to COTE:Y2V08:spine13:para0313', 'COTE:Y3V01:spine19:para0299 to COTE:Y3V01:spine19:para0365', 'COTE:Y3V04:spine17:para0332 to COTE:Y3V04:spine17:para0335']
  span: {valid_from: Y2V08, valid_until: null, closed_by: null, evidence_through: Y3V04}
- id: D11
  toward: COTE_CHAR_AYANOKOJI_KIYOTAKA
  trust: In Y1V01 judges him indifferent and unlikely to talk; from Y1V05 wants him expelled as well
  leverage_and_dependence: From Y1V01 holds a false accusation over him; from Y1V09 takes half his income for not being his enemy
  disclosure: From Y1V01 drops the mask with him; in Y1V05 admits that she leaked the class list
  refusal_capacity: high; in Y1V09 asks for terms before she agrees
  modifies: [R01, R04]
  evidence: ['COTE:Y1V01:spine28:para0275 to COTE:Y1V01:spine28:para0315', 'COTE:Y1V01:spine30:para0036 to COTE:Y1V01:spine30:para0042', 'COTE:Y1V05:spine38:para0045 to COTE:Y1V05:spine38:para0064', 'COTE:Y1V09:spine17:para0091 to COTE:Y1V09:spine17:para0225']
  span: {valid_from: Y1V01, valid_until: Y2V05, closed_by: "Y2V05: exposure in the unanimous vote", evidence_through: Y1V09}
- id: D03
  toward: COTE_CHAR_IBUKI_MIO
  trust: Believes her harmless and straightforward
  leverage_and_dependence: Little either way; in Y3V04 saved her with tokens that were passed for that purpose
  disclosure: Insults, food complaints, ambition in the sea scene (Y3V04)
  refusal_capacity: high
  modifies: [R10]
  evidence: ['COTE:Y2V08:spine13:para0682 to COTE:Y2V08:spine13:para0688', 'COTE:Y3V04:spine18:para0026 to COTE:Y3V04:spine18:para0085', 'COTE:Y3V04:spine20:para0139']
  span: {valid_from: Y2V08, valid_until: null, closed_by: null, evidence_through: Y3V04}
- id: D04
  toward: COTE_CHAR_RYUEN_KAKERU
  trust: Never; a gamble from the start
  leverage_and_dependence: He knows her real temper, by her account not her past; she once sold him information
  disclosure: Blunt voice when no outsider hears; before others she repays his needling with a sweet, innocent-sounding invitation or request that he cannot gracefully accept, and carries on brightly when he ignores it
  refusal_capacity: Bold with others watching; cornered when alone with him in Y2V08, until Ayanokōji intervened and Ryūen dropped the matter, after which she says she will keep away from him
  modifies: [R02, R04]
  evidence: ['COTE:Y2V08:spine13:para0351', 'COTE:Y2V08:spine15:para0364 to COTE:Y2V08:spine15:para0421', 'COTE:Y2V08:spine15:para0459', 'COTE:Y1V05:spine38:para0064', 'COTE:Y1V06:spine16:para0544 to COTE:Y1V06:spine16:para0573', 'COTE:Y2V08:spine14:para0065 to COTE:Y2V08:spine14:para0070', COTE:Y2V08:spine14:para0065 to COTE:Y2V08:spine14:para0074, COTE:Y1V05:spine38:para0064]
  span: {valid_from: Y1V05, valid_until: null, closed_by: null, evidence_through: Y2V08}
- id: D05
  toward: COTE_CHAR_SHINOHARA_SATSUKI
  trust: None
  leverage_and_dependence: Wounded her in Y2V05; was at her mercy in Y3V04
  disclosure: Public regret, private contempt
  refusal_capacity: in Y3V04 low on the island, then recovered
  modifies: [R08, R09]
  evidence: ['COTE:Y2V05:spine17:para0701 to COTE:Y2V05:spine17:para0711', 'COTE:Y3V04:spine17:para0156 to COTE:Y3V04:spine17:para0169', 'COTE:Y3V04:spine19:para0292 to COTE:Y3V04:spine19:para0298']
  span: {valid_from: Y2V05, valid_until: Y3V04, closed_by: "Y3V04: Shinohara's expulsion", evidence_through: Y3V04}
- id: D06
  toward: COTE_CHAR_IKE_KANJI
  trust: Relies on his weakness for her, not on him
  leverage_and_dependence: In Y3V04 uses his admiration for tokens
  disclosure: Sweet appeal to his face; in Y3V04 disgust to Ayanokōji
  refusal_capacity: high
  modifies: [R11]
  evidence: ['COTE:Y1V03:spine13:para0066 to COTE:Y1V03:spine13:para0072', 'COTE:Y3V04:spine17:para0271 to COTE:Y3V04:spine17:para0291', 'COTE:Y3V04:spine17:para0322 to COTE:Y3V04:spine17:para0328', 'COTE:Y3V04:spine20:para0129']
  span: {valid_from: Y1V03, valid_until: null, closed_by: null, evidence_through: Y3V04}
- id: D07
  toward: COTE_CHAR_YAGAMI_TAKUYA
  trust: None
  leverage_and_dependence: He held her secret and directed her through it (shown in Y2V05)
  disclosure: Irritated private voice
  refusal_capacity: low until exposure in Y2V05; in Y2V07 broke with him
  modifies: [R01]
  evidence: ['COTE:Y2V05:spine12:para0600 to COTE:Y2V05:spine12:para0657', 'COTE:Y2V07:spine14:para0470 to COTE:Y2V07:spine14:para0506']
  span: {valid_from: Y2V01, valid_until: Y2V07, closed_by: "Y2V07: she breaks with him; his expulsion", evidence_through: Y2V07}
- id: D08
  toward: COTE_CHAR_WANG_MEIYU
  trust: In Y3V04 assumes dislike
  leverage_and_dependence: Revealed her love; owes her an apology and in Y2V06 gave one
  disclosure: Formal apology only
  refusal_capacity: high
  modifies: [R03]
  evidence: ['COTE:Y2V05:spine17:para0715 to COTE:Y2V05:spine17:para0720', 'COTE:Y2V06:spine14:para1000 to COTE:Y2V06:spine14:para1034', 'COTE:Y3V04:spine17:para0328']
  span: {valid_from: Y2V05, valid_until: null, closed_by: null, evidence_through: Y3V04}
- id: D09
  toward: COTE_CHAR_HASEBE_HARUKA
  trust: None
  leverage_and_dependence: Holds a family confidence of hers
  disclosure: Cutting candour; in Y2V07 brought news of Sakura Airi
  refusal_capacity: high
  modifies: [R09]
  evidence: ['COTE:Y2V05:spine17:para0723', 'COTE:Y2V06:spine14:para1056 to COTE:Y2V06:spine14:para1057', 'COTE:Y2V07:spine16:para0255 to COTE:Y2V07:spine16:para0325']
  span: {valid_from: Y2V05, valid_until: null, closed_by: null, evidence_through: Y2V07}
- id: D10
  toward: COTE_CHAR_AMASAWA_ICHIKA
  trust: None
  leverage_and_dependence: Physically outmatched and in Y2V06 once in her debt
  disclosure: Open irritation, terse
  refusal_capacity: partial
  modifies: [R13]
  evidence: ['COTE:Y2V03:spine20:para0542 to COTE:Y2V03:spine20:para0614', 'COTE:Y2V06:spine16:para0425 to COTE:Y2V06:spine16:para0428', 'COTE:Y2V09:spine13:para0180 to COTE:Y2V09:spine13:para0191']
  span: {valid_from: Y2V03, valid_until: null, closed_by: null, evidence_through: Y2V09}
ordinary_life:
- id: P01
  item: Keeps a very tidy room; thinks of cleaning it on a free Saturday
  category: REPEATED_VOLUNTARY_CHOICE
  audience_and_constraint: Alone; seen by visitors
  occurrences: ['COTE:Y1V05:spine22:para0026', 'COTE:Y2V06:spine14:para0366']
  evidence: ['COTE:Y1V05:spine22:para0026', 'COTE:Y2V06:spine14:para0366']
  span: {valid_from: Y1V05, valid_until: null, closed_by: null, evidence_through: Y2V06}
- id: P02
  item: Takes home a cafe au lait
  category: SITUATIONAL_CHOICE
  audience_and_constraint: Alone, tired; one occasion
  occurrences: ['COTE:Y3V01:spine16:para0507', 'COTE:Y3V01:spine16:para0545']
  evidence: ['COTE:Y3V01:spine16:para0507', 'COTE:Y3V01:spine16:para0545']
  span: {valid_from: Y3V01, valid_until: null, closed_by: null, evidence_through: Y3V01}
- id: P03
  item: Keeps lists of birthdays and hands out many chocolates
  category: REPEATED_VOLUNTARY_CHOICE
  audience_and_constraint: Whole year group; serves her standing
  occurrences: ['COTE:Y1V04.5:spine17:para0024 to COTE:Y1V04.5:spine17:para0036', 'COTE:Y1V09:spine17:para0017 to COTE:Y1V09:spine17:para0020']
  evidence: ['COTE:Y1V04.5:spine17:para0024 to COTE:Y1V04.5:spine17:para0036', 'COTE:Y1V09:spine17:para0017 to COTE:Y1V09:spine17:para0020']
  span: {valid_from: Y1V04.5, valid_until: null, closed_by: null, evidence_through: Y1V09}
- id: P04
  item: Eats Horikita's cooking and complains of it
  category: REPEATED_VOLUNTARY_CHOICE
  audience_and_constraint: Horikita pays; Ibuki present
  occurrences: ['COTE:Y2V10:spine11:para0183', 'COTE:Y2V10:spine11:para0377 to COTE:Y2V10:spine11:para0379', 'COTE:Y3V01:spine16:para0553', 'COTE:Y3V02:spine14:para0719']
  evidence: ['COTE:Y2V10:spine11:para0183', 'COTE:Y2V10:spine11:para0377 to COTE:Y2V10:spine11:para0379', 'COTE:Y3V01:spine16:para0553', 'COTE:Y3V02:spine14:para0719']
  span: {valid_from: Y2V10, valid_until: null, closed_by: null, evidence_through: Y3V02}
- id: P05
  item: Says she loves hot springs
  category: EXPLICIT_PREFERENCE
  audience_and_constraint: Said partly to needle Horikita
  occurrences: ['COTE:Y2V08:spine13:para0625']
  evidence: ['COTE:Y2V08:spine13:para0625']
  span: {valid_from: Y2V08, valid_until: null, closed_by: null, evidence_through: Y2V08}
- id: P06
  item: Attends group events that exhaust her with a good face
  category: ACCOMMODATION
  audience_and_constraint: Shared rooms and other classes
  occurrences: ['COTE:Y2V11:spine16:para0023 to COTE:Y2V11:spine16:para0026', 'COTE:Y2V08:spine13:para0337']
  evidence: ['COTE:Y2V11:spine16:para0023 to COTE:Y2V11:spine16:para0026', 'COTE:Y2V08:spine13:para0337']
  span: {valid_from: Y2V08, valid_until: null, closed_by: null, evidence_through: Y2V11}
- id: P07
  item: Favourite music, books, food, clothes
  category: UNKNOWN
  audience_and_constraint: No reliable statement found; do not invent
  occurrences: ['COTE:Y3V01:spine16:para0508 to COTE:Y3V01:spine16:para0511']
  evidence: ['COTE:Y3V01:spine16:para0508 to COTE:Y3V01:spine16:para0511']
  span: {valid_from: Y1V01, valid_until: null, closed_by: null, evidence_through: Y3V05}
written_speech:
- id: V01
  recipient_or_mode: Classmates, juniors and outsiders who do not know
  self_reference: 私
  address: surname with さん or くん; ちゃん for close girls
  register: light polite-casual, かな, だよね, clipped っ, suggestions framed as uncertain
  under_stress: More apology and lowered requests, not coarseness
  would_be_wrong:
  - Swearing
  - Declaring her own cleverness
  written_voice: A
  voice_permission: VOICE_REGISTER_ONLY
  evidence: ['COTE:Y1V01:spine21:para0016', 'COTE:Y1V07.5:spine13:para0595', 'COTE:Y3V04:spine13:para0317 to COTE:Y3V04:spine13:para0320']
  span: {valid_from: Y1V01, valid_until: null, closed_by: null, evidence_through: Y3V04}
- id: V02
  recipient_or_mode: Horikita and Ibuki alone
  self_reference: 私
  address: 堀北さん and 伊吹さん, sometimes bare surname or あんた; absent people may become アイツ, with contempt
  register: short, dry, ウザ, mock-polite insult
  under_stress: Shorter sentences; refusal in one word
  would_be_wrong:
  - Honeyed sincerity
  - Long shouting
  written_voice: A
  voice_permission: VOICE_REGISTER_ONLY
  evidence: ['COTE:Y2V06:spine14:para0351 to COTE:Y2V06:spine14:para0405', 'COTE:Y2V09:spine13:para0180 to COTE:Y2V09:spine13:para0201', 'COTE:Y3V01:spine16:para0546 to COTE:Y3V01:spine16:para0552', COTE:Y2V08:spine13:para0632]
  span: {valid_from: Y2V06, valid_until: null, closed_by: null, evidence_through: Y3V01}
- id: V03
  recipient_or_mode: Ayanokōji in private
  self_reference: 私
  address: 綾小路くん
  register: frank and even, teasing, admits calculation
  under_stress: Flat は? and quick denials
  would_be_wrong:
  - Pleading love
  - Childlike chatter with no edge
  written_voice: A
  voice_permission: VOICE_REGISTER_ONLY
  evidence: ['COTE:Y1V09:spine17:para0091 to COTE:Y1V09:spine17:para0093', 'COTE:Y1V09:spine17:para0211 to COTE:Y1V09:spine17:para0215', 'COTE:Y2V08:spine13:para0287 to COTE:Y2V08:spine13:para0313', 'COTE:Y2V11:spine16:para0023 to COTE:Y2V11:spine16:para0030', 'COTE:Y3V01:spine19:para0300 to COTE:Y3V01:spine19:para0365']
  span: {valid_from: Y1V09, valid_until: null, closed_by: null, evidence_through: Y3V01}
- id: V04
  recipient_or_mode: Loss of control
  self_reference: 私
  address: あんた, bare names, abuse
  register: coarse, masculine endings, doubled sounds
  under_stress: Brief; returns to calm
  would_be_wrong:
  - Keeping it up for a whole scene
  written_voice: A
  voice_permission: VOICE_REGISTER_ONLY
  evidence: ['COTE:Y1V01:spine28:para0275 to COTE:Y1V01:spine28:para0281', 'COTE:Y2V03:spine20:para0542 to COTE:Y2V03:spine20:para0546', 'COTE:Y2V05:spine17:para0661', 'COTE:Y2V05:spine17:para0809']
  span: {valid_from: Y1V01, valid_until: null, closed_by: null, evidence_through: Y2V05}
- id: V05
  recipient_or_mode: Own narration
  self_reference: 私
  address: bare names or アイツ
  register: plain, impatient, self-justifying
  under_stress: Counts what is at stake
  would_be_wrong:
  - Lyrical self-pity
  - Guilt toward the people she hurt (she does analyse her own need to be first and the falseness of the trust)
  written_voice: A
  voice_permission: VOICE_REGISTER_ONLY
  evidence: ['COTE:Y1V06:spine10:para0010 to COTE:Y1V06:spine10:para0034', 'COTE:Y1V06:spine10:para0035 to COTE:Y1V06:spine10:para0053', 'COTE:Y2V03:spine20:para0602 to COTE:Y2V03:spine20:para0606']
  span: {valid_from: Y1V06, valid_until: null, closed_by: null, evidence_through: Y2V03}
abilities:
- id: A01
  capacity: Winning trust and steering talk across the year
  demonstrated: true
  limits: Weak against those who know or who planned the meeting
  willingness: High for standing; reduced since Y2V05
  evidence: ['COTE:Y1V01:spine12:para0199 to COTE:Y1V01:spine12:para0201', 'COTE:Y1V08:spine17:para0048', 'COTE:Y2V06:spine16:para0441 to COTE:Y2V06:spine16:para0458', 'COTE:Y2V07:spine15:para0348 to COTE:Y2V07:spine15:para0368']
  span: {valid_from: Y1V01, valid_until: null, closed_by: null, evidence_through: Y2V07}
- id: A02
  capacity: Reading moods and wants, predicting opponents
  demonstrated: true
  limits: Cannot read Ayanokōji; in Y3V04 misses disinterested kindness
  willingness: High when it pays
  evidence: ['COTE:Y1V01:spine30:para0038 to COTE:Y1V01:spine30:para0042', 'COTE:Y2V10:spine16:para0826 to COTE:Y2V10:spine16:para0830', 'COTE:Y2V08:spine13:para0294 to COTE:Y2V08:spine13:para0296', 'COTE:Y3V04:spine17:para0328']
  span: {valid_from: Y1V01, valid_until: null, closed_by: null, evidence_through: Y3V04}
- id: A03
  capacity: Improvised lying under pressure
  demonstrated: true
  limits: Seen through by Yagami, Ayanokōji
  willingness: Ready
  evidence: ['COTE:Y1V01:spine28:para0136 to COTE:Y1V01:spine28:para0144', 'COTE:Y2V05:spine12:para0619 to COTE:Y2V05:spine12:para0622', 'COTE:Y2V07:spine14:para0449 to COTE:Y2V07:spine14:para0468']
  span: {valid_from: Y1V01, valid_until: null, closed_by: null, evidence_through: Y2V07}
- id: A04
  capacity: Dependable schoolwork, above average in most things
  demonstrated: true
  limits: Seldom first; knows it
  willingness: Steady
  evidence: ['COTE:Y1V06:spine16:para0403 to COTE:Y1V06:spine16:para0409', 'COTE:Y3V04:spine14:para0083']
  span: {valid_from: Y1V06, valid_until: null, closed_by: null, evidence_through: Y3V04}
- id: A05
  capacity: Information network with noted details
  demonstrated: true
  limits: Can hold false accounts; fewer contacts since Y2V05
  willingness: High in class planning
  evidence: ['COTE:Y1V04.5:spine17:para0024 to COTE:Y1V04.5:spine17:para0036', 'COTE:Y2V06:spine14:para1045', 'COTE:Y3V05:spine13:para0075 to COTE:Y3V05:spine13:para0100']
  span: {valid_from: Y1V04.5, valid_until: null, closed_by: null, evidence_through: Y3V05}
- id: A06
  capacity: Physical fighting
  demonstrated: false
  limits: Outclassed by Amasawa
  willingness: Small aggressions only
  evidence: ['COTE:Y2V03:spine20:para0494 to COTE:Y2V03:spine20:para0614']
  span: {valid_from: Y2V03, valid_until: null, closed_by: null, evidence_through: Y2V03}
stress:
- load: Constant acting without an outlet
  observed_change: Vomiting and hair-pulling in middle school (disclosed in Y1V06); cursing alone in Y1V01
  recovery: A place to vent; since Y2V06 two people
  singular: false
  evidence: ['COTE:Y1V06:spine14:para0987 to COTE:Y1V06:spine14:para0990', 'COTE:Y1V01:spine28:para0275 to COTE:Y1V01:spine28:para0281', 'COTE:Y2V11:spine16:para0026 to COTE:Y2V11:spine16:para0030']
  span: {valid_from: Y1V01, valid_until: null, closed_by: null, evidence_through: Y2V11}
- load: Violence plus proof that a stranger knows
  observed_change: Mask holds through blows, breaks at the secret
  recovery: Grows steadier as it goes on
  singular: true
  evidence: ['COTE:Y2V03:spine20:para0494 to COTE:Y2V03:spine20:para0614']
  span: {valid_from: Y2V03, valid_until: null, closed_by: null, evidence_through: Y2V03}
- load: Public exposure and expected expulsion
  observed_change: Accuses, screams, turns calm, destroys, sobs
  recovery: A week withdrawn, then return on her own terms
  singular: false
  evidence: ['COTE:Y2V05:spine17:para0627 to COTE:Y2V05:spine17:para0829', 'COTE:Y2V06:spine14:para0343 to COTE:Y2V06:spine14:para0601']
  span: {valid_from: Y2V05, valid_until: null, closed_by: null, evidence_through: Y2V06}
- load: Several days of dependence on Shinohara
  observed_change: Submission, calculation, wish to scream at the sea
  recovery: Play-fight with Ibuki; open insult; gladness
  singular: true
  evidence: ['COTE:Y3V04:spine17:para0156 to COTE:Y3V04:spine17:para0169', 'COTE:Y3V04:spine18:para0014 to COTE:Y3V04:spine18:para0061', 'COTE:Y3V04:spine19:para0292 to COTE:Y3V04:spine19:para0311']
  span: {valid_from: Y3V04, valid_until: null, closed_by: null, evidence_through: Y3V04}
negative_constraints:
- id: N01
  unlikely: Confessing affection or sincere gratitude to Horikita
  basis: REFUSAL
  scope: Through Y3V05
  evidence: ['COTE:Y2V06:spine14:para0599', 'COTE:Y3V02:spine14:para0721', 'COTE:Y3V02:spine14:para0757']
  span: {valid_from: Y2V06, valid_until: null, closed_by: null, evidence_through: Y3V05}
- id: N02
  unlikely: Expressing remorse over Shinohara
  basis: REFUSAL
  scope: Shown conduct in Y3V04; Y3V05 is silent
  evidence: ['COTE:Y3V04:spine20:para0129 to COTE:Y3V04:spine20:para0137']
  span: {valid_from: Y3V04, valid_until: null, closed_by: null, evidence_through: Y3V05}
- id: N03
  unlikely: Dating at school
  basis: REFUSAL
  scope: Stated through Y2
  evidence: ['COTE:Y2V04.5:spine15:para0671', 'COTE:Y2V08:spine13:para0764 to COTE:Y2V08:spine13:para0769']
  span: {valid_from: Y2V04.5, valid_until: null, closed_by: null, evidence_through: Y2V08}
- id: N04
  unlikely: Being bought by points alone when graduation is at risk
  basis: REPEATED_CHOICE_AGAINST
  scope: From Y1V09
  evidence: ['COTE:Y1V09:spine17:para0164', 'COTE:Y2V03:spine20:para0695', 'COTE:Y3V01:spine19:para0328']
  span: {valid_from: Y1V09, valid_until: null, closed_by: null, evidence_through: Y3V01}
- id: N05
  unlikely: Resuming the angel role with classmates who know
  basis: REFUSAL
  scope: Class only; outsiders still get it
  evidence: ['COTE:Y2V06:spine14:para1042', 'COTE:Y2V07:spine14:para0511', 'COTE:Y2V12.5:spine12:para0261']
  span: {valid_from: Y2V06, valid_until: null, closed_by: null, evidence_through: Y2V12.5}
counterexamples:
- id: X01
  against: [R01]
  conduct: Leaves Ayanokōji alone after he overhears her
  resolution: She judged him indifferent; in Y1V05 he joined the list once he understood her aim
  evidence: ['COTE:Y1V01:spine30:para0036 to COTE:Y1V01:spine30:para0042', 'COTE:Y1V05:spine38:para0061']
  span: {valid_from: Y1V01, valid_until: null, closed_by: null, evidence_through: Y1V05}
- id: X02
  against: [R04, R09]
  conduct: Passes on tokens she could have kept
  resolution: She says Ibuki was no threat; the motive stays partly open
  evidence: ['COTE:Y3V04:spine20:para0108', 'COTE:Y3V04:spine20:para0139']
  span: {valid_from: Y3V04, valid_until: null, closed_by: null, evidence_through: Y3V04}
- id: X03
  against: [R05]
  conduct: Concedes Horikita's argument in the bath
  resolution: One dry word, at once followed by annoyance
  evidence: ['COTE:Y2V08:spine13:para0698 to COTE:Y2V08:spine13:para0709']
  span: {valid_from: Y2V08, valid_until: null, closed_by: null, evidence_through: Y2V08}
- id: X04
  against: [R11]
  conduct: Is flustered by Ayanokōji's remark about her real character
  resolution: Undetermined; do not resolve as love
  evidence: ['COTE:Y2V08:spine15:para0436 to COTE:Y2V08:spine15:para0467']
  span: {valid_from: Y2V08, valid_until: null, closed_by: null, evidence_through: Y2V08}
- id: X05
  against: [M02]
  conduct: Tells Horikita she hates her, openly
  resolution: Being disliked is bearable when she controls the disclosure
  evidence: ['COTE:Y1V01:spine36:para0050 to COTE:Y1V01:spine36:para0060']
  span: {valid_from: Y1V01, valid_until: null, closed_by: null, evidence_through: Y1V01}
scenario_permissions:
- domain: canonical encounter
  permission: PORTABLE_BOUNDED
  voice_permission: VOICE_REGISTER_ONLY
  reason: Many scenes; fix the state and who is listening first
  span: {valid_from: Y1V01, valid_until: null, closed_by: null, evidence_through: Y3V05}
- domain: ordinary social
  permission: PORTABLE_BOUNDED
  voice_permission: VOICE_REGISTER_ONLY
  reason: Repeated small conduct with and without knowers
  span: {valid_from: Y1V01, valid_until: null, closed_by: null, evidence_through: Y3V05}
- domain: high-stakes strategy
  permission: CONTEXT_ANCHORED
  voice_permission: VOICE_REGISTER_ONLY
  reason: Depends on rules, leverage and what she knows at that point
  span: {valid_from: Y1V01, valid_until: null, closed_by: null, evidence_through: Y3V05}
- domain: intimate or romantic
  permission: ABSTAIN_CHARACTER_SPECIFIC
  voice_permission: VOICE_ABSTAIN
  reason: A minor; no feeling is named; no sexual or romantic scenarios may be generated
  span: {valid_from: Y1V01, valid_until: null, closed_by: null, evidence_through: Y3V05}
- domain: cross-setting transfer
  permission: STRUCTURAL_ONLY
  voice_permission: VOICE_ABSTAIN
  reason: Only the link between being needed, being known and leverage may travel
  span: {valid_from: Y1V01, valid_until: null, closed_by: null, evidence_through: Y3V05}
abstention:
- question: Would she have accepted Ayanokōji's spying offer?
  missing_evidence: She asks for time and no spoken answer is shown; in the survival game she declined to signal the VIP to him (COTE:Y3V04:spine17:para0332 to COTE:Y3V04:spine17:para0336), which is one refusal and not a general reply
  gate: null
  would_resolve: A scene giving her decision
  span: {valid_from: Y1V01, valid_until: null, closed_by: null, evidence_through: Y3V05}
- question: What does she feel about Shinohara's expulsion once the victory has cooled?
  missing_evidence: Only that night is shown; Y3V05 avoids the subject
  gate: null
  would_resolve: Private speech or narration after Y3V04
  span: {valid_from: Y1V01, valid_until: null, closed_by: null, evidence_through: Y3V05}
- question: Why would she have preferred Shinohara to stay instead of Ike?
  missing_evidence: She does not explain
  gate: null
  would_resolve: Her own explanation
  span: {valid_from: Y1V01, valid_until: null, closed_by: null, evidence_through: Y3V05}
- question: Is she attracted to Ayanokōji?
  missing_evidence: Two ambiguous scenes in Y2V08, no named feeling
  gate: null
  would_resolve: Interior narration naming it
  span: {valid_from: Y1V01, valid_until: null, closed_by: null, evidence_through: Y3V05}
- question: What is her family like?
  missing_evidence: One wish for parental respect
  gate: null
  would_resolve: Any domestic scene or account
  span: {valid_from: Y1V01, valid_until: null, closed_by: null, evidence_through: Y3V05}
- question: Do other classes treat her differently after the outburst?
  missing_evidence: No reaction shown by the end of Y3V05
  gate: null
  would_resolve: Conduct of witnesses from other classes
  span: {valid_from: Y1V01, valid_until: null, closed_by: null, evidence_through: Y3V05}
```
