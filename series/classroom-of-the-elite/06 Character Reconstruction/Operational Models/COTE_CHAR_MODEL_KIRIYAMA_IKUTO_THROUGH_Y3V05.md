---
title: "Kiriyama Ikuto: reconstruction model through Year 3 Volume 5"
series: "Classroom of the Elite / ようこそ実力至上主義の教室へ"
artifact_type: character_reconstruction_model
status: active_provisional
authority_state: accepted_at_boundary_Y3V05
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
character_id: COTE_CHAR_KIRIYAMA_IKUTO
source_boundary: Y3V05
model_version: '1.0'
basis_commit: 7e748fb0688baec7d2b4a1b2f84ee46babbae1cb
calibration: NOT_CALIBRATED_BEYOND_Y2SL
validation_status: "Reviewed against the source by a non-author; sealed probe results and limits in COTE_CHARACTER_VALIDATION_RECORD.md"
do_not_use_as_literary_evidence: true
created_at: '2026-12-22'
---

# Kiriyama Ikuto: operational model

Kiriyama Ikuto is vice-president of the student council under Nagumo Miyabi, one year above the main cast. The model runs from the Christmas of Year 1 to the council hearing in Y2V09 and stops there; no state is given for Year 3 because he is not named in it. The chief selector is whether he has already accepted Nagumo's ticket. The second is who will judge him. Most descriptions of his motives by Ayanokōji Kiyotaka are that narrator's opinion.

```yaml
identity:
  character_id: COTE_CHAR_KIRIYAMA_IKUTO
  names:
    ja: 桐山生叶
    romanized: Kiriyama Ikuto
    aliases:
    - 桐山
    - 桐山副会長
    - 桐山先輩
  given_name_status: not attested in the 35 source texts; carried from the repository registry
  registry_entity_id: null
  monograph: "../../05 Character Monographs/COTE_CHAR_MONOGRAPH_KIRIYAMA_IKUTO_THROUGH_Y3V05.md"
source_boundary:
  admitted_through: Y3V05
  excluded:
  - 'Y1FF and Y2SL guidebooks: not used'
  - 'Year 3: not named in any volume'
  inspection_lanes:
  - TEXT
  interior_access: A few thoughts in Y2V04 spine16, where narration stays near him; otherwise his own statements and the narration of Ayanokōji Kiyotaka
  analyst_exposure: All 35 texts searched by surname; the main scenes read in full, passing mentions in context
envelope:
  behavioral_breadth: narrow_diagnostic
  temporal_continuity: robust
  relationship_coverage: specific_deep
  motive_access: direct
  ordinary_life: absent
  stress: robust
  written_voice: unprofiled
  negative_constraints: some
states:
- id: S-Y1
  selector: '@Y1'
  polity: Second-year Class B (formerly Class A); student council under Nagumo Miyabi
  role: Vice-president; private informant of Horikita Manabu
  self_conception: A loyal man stuck beside a power he could not stop
  dominant_tensions:
  - Loyalty to Manabu against dependence on Nagumo for his post
  - Stated concern for juniors against caution for himself
  - Professed wish to bring Nagumo down
  changes_from_prior: []
  span:
    valid_from: Y1V07.5
    valid_until: Y2V01
    closed_by: Y2V01
    evidence_through: Y1V11.5
- id: S-Y2
  selector: '@Y2'
  polity: Third-year Class B; bound to Nagumo by a contract for a Class A ticket
  role: Vice-president until the council handover in Y2V09
  self_conception: First someone making a sensible bargain; by Y2V09 someone who can hardly bear what it makes him
  dominant_tensions:
  - Wish to graduate from Class A against the resentment of classmates
  - Obedience to Nagumo against waste of the year's common funds
  changes_from_prior:
  - what: Gives up opposing Nagumo, a will that by his Y2V04.5 account was fading from the middle of his second year, and accepts his ticket
    change_cause: CONTEXT
    evidence:
    - COTE:Y2V04.5:spine12:para0160 to COTE:Y2V04.5:spine12:para0172
  - what: Wants the earlier plan against Nagumo dropped
    change_cause: RESOURCE
    evidence:
    - COTE:Y2V02:spine14:para0677 to COTE:Y2V02:spine14:para0698
  - what: Says that classmates' resentment is hard to bear, having said it would not matter
    change_cause: KNOWLEDGE
    evidence:
    - COTE:Y2V04.5:spine12:para0176
    - COTE:Y2V09:spine17:para0272
  - what: Shows anger on behalf of his year
    change_cause: REVEALED_NOT_NEW
    evidence:
    - COTE:Y2V04.5:spine12:para0188 to COTE:Y2V04.5:spine12:para0196
    - COTE:Y2V09:spine17:para0273 to COTE:Y2V09:spine17:para0279
  span:
    valid_from: Y2V02
    valid_until: Y2V09
    closed_by: "Y2V09: Last scene"
    evidence_through: Y2V09
history:
- id: H01
  event: His class falls from A to B after losing to Nagumo's
  occurred: before Y1V07.5
  disclosed: Y1V07.5
  known_to_character: knows
  evidence:
  - COTE:Y1V07.5:spine15:para0042 to COTE:Y1V07.5:spine15:para0044
  span:
    valid_from: before Y1V07.5
    valid_until: null
    closed_by: null
    evidence_through: Y1V07.5
- id: H02
  event: Meets Ayanokōji as Manabu's contact and offers information within the rules
  occurred: Y1V07.5
  disclosed: Y1V07.5
  known_to_character: knows
  evidence:
  - COTE:Y1V07.5:spine15:para0034 to COTE:Y1V07.5:spine15:para0142
  span:
    valid_from: Y1V07.5
    valid_until: null
    closed_by: null
    evidence_through: Y1V07.5
- id: H03
  event: Posts rumours from his own phone under threat of being reported to Manabu
  occurred: Y1V09
  disclosed: Y1V09
  known_to_character: knows; the full purpose was explained by Ayanokōji
  evidence:
  - COTE:Y1V09:spine17:para0272 to COTE:Y1V09:spine17:para0311
  span:
    valid_from: Y1V09
    valid_until: null
    closed_by: null
    evidence_through: Y1V09
- id: H04
  event: Accepts a promised ticket and Nagumo's rules at the start of his third year
  occurred: start of Year 2
  disclosed: Y2V02 (implied), Y2V04.5 (admitted)
  known_to_character: knows
  evidence:
  - COTE:Y2V02:spine14:para0704 to COTE:Y2V02:spine14:para0717
  - COTE:Y2V04.5:spine12:para0167 to COTE:Y2V04.5:spine12:para0172
  span:
    valid_from: start of Year 2
    valid_until: null
    closed_by: null
    evidence_through: Y2V04.5
- id: H05
  event: Leads the attempt to stop Kōenji; it fails and his group misses the top three
  occurred: Y2V04
  disclosed: Y2V04
  known_to_character: knows
  evidence:
  - COTE:Y2V04:spine16:para0001 to COTE:Y2V04:spine16:para0392
  - COTE:Y2V04:spine19:para0079
  span:
    valid_from: Y2V04
    valid_until: null
    closed_by: null
    evidence_through: Y2V04
- id: H06
  event: Has a false shoplifting charge attempted against Kiryūin through Tachibana (立花) and Yamanaka, and times her complaint for the election meeting
  occurred: before and during Y2V09
  disclosed: Y2V09 spine17
  known_to_character: planned it
  evidence:
  - COTE:Y2V09:spine17:para0241 to COTE:Y2V09:spine17:para0266
  span:
    valid_from: before and during Y2V09
    valid_until: null
    closed_by: null
    evidence_through: Y2V09
- id: H07
  event: Is named by Horikita Suzune, confesses, apologises by ruling, is told to stay away about a week, keeps the ticket
  occurred: Y2V09
  disclosed: Y2V09
  known_to_character: knows
  evidence:
  - COTE:Y2V09:spine17:para0211 to COTE:Y2V09:spine17:para0333
  span:
    valid_from: Y2V09
    valid_until: null
    closed_by: null
    evidence_through: Y2V09
motives:
- id: M01
  motive: Be worthy of Horikita Manabu
  protected_interest: Being judged loyal and decent by the one person he admires
  basis: SELF_REPORT
  yields_to:
  - M02 during the first half of Year 2
  span:
    valid_from: Y1V07.5
    valid_until: null
    closed_by: null
    evidence_through: Y2V09
  evidence:
  - COTE:Y1V07.5:spine15:para0042
  - COTE:Y1V09:spine17:para0291 to COTE:Y1V09:spine17:para0302
  - COTE:Y2V04.5:spine12:para0155 to COTE:Y2V04.5:spine12:para0159
  - COTE:Y2V09:spine17:para0299
- id: M02
  motive: Graduate from Class A
  protected_interest: A place he thinks his ability deserves
  basis: SELF_REPORT
  yields_to:
  - M04 once, in Y2V09
  span:
    valid_from: Y2V02
    valid_until: null
    closed_by: null
    evidence_through: Y2V09
  evidence:
  - COTE:Y2V02:spine14:para0714 to COTE:Y2V02:spine14:para0717
  - COTE:Y2V04.5:spine12:para0172 to COTE:Y2V04.5:spine12:para0176
- id: M03
  motive: Keep his post and safety under Nagumo
  protected_interest: 'From Y1V07.5: vice-presidency and non-expulsion; from Y2V02: also the promised ticket to Class A'
  basis: SELF_REPORT
  yields_to:
  - M01 when Manabu's opinion is threatened
  span:
    valid_from: Y1V07.5
    valid_until: null
    closed_by: null
    evidence_through: Y2V02
  evidence:
  - COTE:Y1V07.5:spine15:para0131 to COTE:Y1V07.5:spine15:para0133
  - COTE:Y1V09:spine17:para0287
  - COTE:Y2V02:spine14:para0696 to COTE:Y2V02:spine14:para0698
- id: M04
  motive: Keep the third-years' points for the third-years
  protected_interest: The cohort's chances, and his own bearable standing among them
  basis: SELF_REPORT
  yields_to:
  - M03 for most of Year 2
  span:
    valid_from: Y2V04.5
    valid_until: null
    closed_by: null
    evidence_through: Y2V09
  evidence:
  - COTE:Y2V04.5:spine12:para0188 to COTE:Y2V04.5:spine12:para0196
  - COTE:Y2V09:spine12:para0302 to COTE:Y2V09:spine12:para0304
  - COTE:Y2V09:spine17:para0269 to COTE:Y2V09:spine17:para0279
rules:
- id: R01
  revises: null
  trigger: He is asked why he is doing something
  appraisal: This will decide whether I look respectable
  competing_priorities:
  - M01
  - M03
  winning_priority: Respectability
  response_family:
  - offers a duty or a general good first
  - shifts to a related denial when questioned
  - admits the interest after a pause, then defends it
  excludes:
  - volunteering the self-interested reason at the start
  - joking his way out
  counterconditions:
  - A precise follow-up question
  - Horikita Manabu's name
  alternatives:
  - Ayanokōji's distrust shapes how the scenes read
  - Ordinary caution with a junior he does not know
  characteristic_error: Believes the first account is the true one
  relationship_scope: general
  mode: MIXED
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences:
  - Y1V07.5 juniors, then the relay
  - Y2V02 duel, then Class A
  - Y2V04.5 denial, then the ticket
  evidence:
  - COTE:Y1V07.5:spine15:para0110 to COTE:Y1V07.5:spine15:para0127
  - COTE:Y2V02:spine14:para0655 to COTE:Y2V02:spine14:para0714
  - COTE:Y2V04.5:spine12:para0144 to COTE:Y2V04.5:spine12:para0172
  counterevidence:
  - COTE:Y2V09:spine17:para0269 to COTE:Y2V09:spine17:para0301
  disconfirmed_by: He states the interested motive first, unprompted, to a doubtful listener
  span:
    valid_from: Y1V07.5
    valid_until: null
    closed_by: null
    evidence_through: Y2V09
  tests: []
- id: R02
  revises: null
  trigger: He is asked to take a risk that Nagumo could trace to him
  appraisal: My position is what I stand to lose
  competing_priorities:
  - M01
  - M03
  winning_priority: M03 unless Manabu's opinion is directly at stake
  response_family:
  - objects that there is no benefit
  - objects for the council's credit
  - names the penalty
  - yields and calls it a debt owed to him
  excludes:
  - enthusiastic conspiracy
  - breaking a rule that carries expulsion merely to help
  counterconditions:
  - Refusal would be reported to Manabu as surrender
  - He has made the plan himself (Y2V09)
  alternatives:
  - Real respect for school rules
  - Doubt of Ayanokōji's ability
  characteristic_error: Leaves the initiative to others and is moved by pressure instead of judgment
  relationship_scope: COTE_CHAR_AYANOKOJI_KIYOTAKA
  mode: STRATEGIC_DOMINANT
  support_class: BOUNDED_EXTRAPOLATION
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences:
  - Y1V07.5 says he will withdraw if the tie endangers him
  - Y1V09 phone scene
  evidence:
  - COTE:Y1V07.5:spine15:para0131 to COTE:Y1V07.5:spine15:para0139
  - COTE:Y1V09:spine17:para0276 to COTE:Y1V09:spine17:para0311
  - COTE:Y2V02:spine14:para0685 to COTE:Y2V02:spine14:para0698
  counterevidence:
  - COTE:Y2V09:spine17:para0241 to COTE:Y2V09:spine17:para0301
  disconfirmed_by: He accepts a traceable risk at a junior's request without pressure
  span:
    valid_from: Y1V07.5
    valid_until: null
    closed_by: null
    evidence_through: Y2V09
  tests: []
- id: R03
  revises: null
  trigger: A capable person refuses to serve the group
  appraisal: He or she is an offence against everyone else's effort
  competing_priorities:
  - common order
  - dignity
  winning_priority: Common order
  response_family:
  - appeals to the whole
  - calls the person childish or foreign to the class
  - withdraws or calls further talk useless
  excludes:
  - being amused
  - crediting the person's freedom
  counterconditions:
  - He needs the person's character for a plan
  alternatives:
  - Performance of the vice-president's role
  - Resentment at talent wasted while his class fell
  characteristic_error: Assumes the other shares his premise of common duty; explains his own defeat by the other's absence
  relationship_scope: COTE_CHAR_KOENJI_ROKUSUKE; COTE_CHAR_KIRYUIN_FUKA
  mode: MIXED
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences:
  - Y1V08 classroom
  - Y2V02 mall
  - Y2V04 judgement of Kōenji on the island
  evidence:
  - COTE:Y2V04:spine16:para0012
  - COTE:Y1V08:spine13:para0064 to COTE:Y1V08:spine13:para0084
  - COTE:Y2V02:spine14:para0765 to COTE:Y2V02:spine14:para0794
  - COTE:Y2V02:spine14:para0850 to COTE:Y2V02:spine14:para0854
  - COTE:Y2V04.5:spine12:para0104 to COTE:Y2V04.5:spine12:para0120
  counterevidence:
  - COTE:Y2V04:spine16:para0366
  - COTE:Y2V09:spine17:para0251 to COTE:Y2V09:spine17:para0262
  disconfirmed_by: He defends such a person's right not to contribute
  span:
    valid_from: Y1V08
    valid_until: null
    closed_by: null
    evidence_through: Y2V09
  tests: []
- id: R04
  revises: null
  trigger: He commands others against a strong opponent
  appraisal: Only I or Nagumo can be trusted with this
  competing_priorities:
  - own group's score
  - order of the operation
  winning_priority: Personal control
  response_family:
  - takes command himself
  - prepares stages
  - adjusts orders from above on his own judgment
  - 'reassures a failed subordinate that the opponent''s strength was allowed for, and leaves out that the failure itself served his plan (COTE:Y2V04:spine16:para0388 to COTE:Y2V04:spine16:para0392)'
  excludes:
  - reporting the subordinate upward for credit
  - panic
  counterconditions:
  - 'A subordinate openly rebels: he lets him try'
  alternatives:
  - Prudent use of scarce people
  characteristic_error: Does not look at the resentment he causes
  relationship_scope: third-year subordinates
  mode: STRATEGIC_DOMINANT
  support_class: BOUNDED_EXTRAPOLATION
  maturity: OBSERVED
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences:
  - Y2V04 pursuit of Kōenji
  evidence:
  - COTE:Y2V04:spine16:para0048 to COTE:Y2V04:spine16:para0058
  - COTE:Y2V04:spine16:para0077
  - COTE:Y2V04:spine16:para0201 to COTE:Y2V04:spine16:para0208
  - COTE:Y2V04:spine16:para0260 to COTE:Y2V04:spine16:para0289
  - COTE:Y2V04:spine16:para0369 to COTE:Y2V04:spine16:para0392
  counterevidence: []
  disconfirmed_by: He hands a decisive task to a subordinate willingly, or tells one that the failure was part of the plan
  span:
    valid_from: Y2V04
    valid_until: null
    closed_by: null
    evidence_through: Y2V04
  tests: []
- id: R05
  revises: null
  trigger: Nagumo spends the year's common points on private contests and will not listen
  appraisal: My year is being robbed and I am paid to watch
  competing_priorities:
  - M02
  - M04
  winning_priority: M04
  response_family:
  - objects openly on procedure and amount
  - urges the other party to withdraw
  - plans covertly through people who trust his office
  - denies, then confesses and accepts the penalty
  excludes:
  - open mutiny
  - asking pardon for the aim
  counterconditions:
  - A judge he respects hears the matter
  - The points are spent on third-years
  alternatives:
  - Protection of the fund behind his own ticket
  - Rivalry with Nagumo
  characteristic_error: Treats uninvolved people as acceptable means
  relationship_scope: COTE_CHAR_NAGUMO_MIYABI
  mode: ACUTE_STRESS
  support_class: BOUNDED_EXTRAPOLATION
  maturity: OBSERVED
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences:
  - Y2V09, one connected episode
  evidence:
  - COTE:Y2V09:spine12:para0302 to COTE:Y2V09:spine12:para0330
  - COTE:Y2V09:spine12:para0385 to COTE:Y2V09:spine12:para0405
  - COTE:Y2V09:spine17:para0142 to COTE:Y2V09:spine17:para0162
  - COTE:Y2V09:spine17:para0238 to COTE:Y2V09:spine17:para0301
  counterevidence:
  - COTE:Y2V09:spine13:para0672
  - COTE:Y2V04.5:spine12:para0176
  - COTE:Y2V09:spine17:para0266
  disconfirmed_by: Evidence that the plan served only his own ticket
  span:
    valid_from: Y2V09
    valid_until: null
    closed_by: null
    evidence_through: Y2V09
  tests: []
knowledge:
- id: K01
  proposition: Nagumo suspects that he informed for Manabu
  state: knows he is suspected
  route: own observation
  from: Nagumo's conduct
  false_belief: false
  evidence:
  - COTE:Y2V02:spine14:para0696
  span:
    valid_from: Y2V02
    valid_until: null
    closed_by: null
    evidence_through: Y2V02
- id: K02
  proposition: Ayanokōji and Karuizawa Kei have some tie
  state: saw them together; a romance was not disclosed to him
  route: the Christmas meeting
  from: own sight
  false_belief: false
  evidence:
  - COTE:Y1V07.5:spine15:para0034 to COTE:Y1V07.5:spine15:para0036
  - COTE:Y2V04.5:spine14:para1069 to COTE:Y2V04.5:spine14:para1071
  span:
    valid_from: Y1V07.5
    valid_until: null
    closed_by: null
    evidence_through: Y2V04.5
- id: K03
  proposition: Ichinose intends to leave the council
  state: did not know until she said so, after his plan had run
  route: her statement in the council room
  from: Ichinose Honami
  false_belief: true
  evidence:
  - COTE:Y2V09:spine12:para0518 to COTE:Y2V09:spine12:para0523
  - COTE:Y2V09:spine17:para0266
  span:
    valid_from: Y2V09
    valid_until: null
    closed_by: null
    evidence_through: Y2V09
- id: K04
  proposition: Ichinose once shoplifted
  state: knows and uses it
  route: not shown
  from: UNKNOWN
  false_belief: false
  evidence:
  - COTE:Y2V09:spine17:para0261 to COTE:Y2V09:spine17:para0262
  span:
    valid_from: Y2V09
    valid_until: null
    closed_by: null
    evidence_through: Y2V09
- id: K05
  proposition: The ticket is a promise held by Nagumo, not in his hands
  state: knows
  route: contract
  from: Nagumo Miyabi
  false_belief: false
  evidence:
  - COTE:Y2V04.5:spine12:para0203 to COTE:Y2V04.5:spine12:para0206
  - COTE:Y2V09:spine17:para0282
  span:
    valid_from: Y2V04.5
    valid_until: null
    closed_by: null
    evidence_through: Y2V09
relationships:
- id: D01
  toward: COTE_CHAR_HORIKITA_MANABU
  trust: Admires without reserve
  leverage_and_dependence: His good opinion can force him
  disclosure: In Year 1 reports what he sees of Nagumo
  refusal_capacity: None shown
  modifies:
  - 'R02: threat to this opinion reverses his refusal'
  - R01
  span:
    valid_from: Y1V07.5
    valid_until: null
    closed_by: null
    evidence_through: Y2V04.5
  evidence:
  - COTE:Y1V07.5:spine15:para0042
  - COTE:Y1V07.5:spine15:para0065
  - COTE:Y1V09:spine14:para0337 to COTE:Y1V09:spine14:para0343
  - COTE:Y1V09:spine17:para0292 to COTE:Y1V09:spine17:para0302
  - COTE:Y2V04.5:spine12:para0155 to COTE:Y2V04.5:spine12:para0159
- id: D02
  toward: COTE_CHAR_NAGUMO_MIYABI
  trust: Trusts his ability, not his judgment or motives
  leverage_and_dependence: 'From Y1V07.5: his post depends on him, and no ticket is in view; from Y2V02: the ticket depends on him too'
  disclosure: 'In Year 1: hides that he informs Manabu; from Y2V02: Nagumo half guesses the old link and tolerates it, and he carries him news of Ayanokōji (Y2V02 spine14 para0869); Y2V09: objects openly to a wager, and hides his plan'
  refusal_capacity: Can object; cannot stop him
  modifies:
  - R02
  - R05
  span:
    valid_from: Y1V07.5
    valid_until: null
    closed_by: null
    evidence_through: Y2V09
  evidence:
  - COTE:Y1V07.5:spine15:para0042 to COTE:Y1V07.5:spine15:para0067
  - COTE:Y2V02:spine14:para0696
  - COTE:Y2V04:spine18:para0249
  - COTE:Y2V04.5:spine12:para0200 to COTE:Y2V04.5:spine12:para0226
  - COTE:Y2V09:spine12:para0302 to COTE:Y2V09:spine12:para0309
  - COTE:Y2V09:spine17:para0269 to COTE:Y2V09:spine17:para0282
- id: D03
  toward: COTE_CHAR_KIRYUIN_FUKA
  trust: Dislikes her; in Y2V09 relies on her detection and temper as facts
  leverage_and_dependence: She provokes him at will; in Y2V09 he uses her once
  disclosure: Minimal
  refusal_capacity: Leaves; cannot win the exchange
  modifies:
  - R03
  span:
    valid_from: Y2V02
    valid_until: null
    closed_by: null
    evidence_through: Y2V09
  evidence:
  - COTE:Y2V02:spine14:para0761 to COTE:Y2V02:spine14:para0794
  - COTE:Y2V02:spine14:para0846 to COTE:Y2V02:spine14:para0854
  - COTE:Y2V04.5:spine12:para0104 to COTE:Y2V04.5:spine12:para0120
  - COTE:Y2V09:spine17:para0218
  - COTE:Y2V09:spine17:para0244 to COTE:Y2V09:spine17:para0264
- id: D04
  toward: COTE_CHAR_AYANOKOJI_KIYOTAKA
  trust: Doubts him, needs him, warns him
  leverage_and_dependence: Ayanokōji holds knowledge of his informing
  disclosure: Extracted by questioning
  refusal_capacity: Weak under precise pressure
  modifies:
  - R01
  - R02
  span:
    valid_from: Y1V07.5
    valid_until: null
    closed_by: null
    evidence_through: Y2V04.5
  evidence:
  - COTE:Y1V07.5:spine15:para0108 to COTE:Y1V07.5:spine15:para0139
  - COTE:Y1V09:spine17:para0279 to COTE:Y1V09:spine17:para0307
  - COTE:Y2V02:spine14:para0669 to COTE:Y2V02:spine14:para0722
  - COTE:Y2V04.5:spine12:para0144 to COTE:Y2V04.5:spine12:para0252
- id: D05
  toward: COTE_CHAR_HORIKITA_SUZUNE
  trust: In Y2V02 a nuisance to be kept still; in Y2V09 someone he will be judged by
  leverage_and_dependence: In Y2V09 she rules on him
  disclosure: In Y2V09 confirms her reading of his aim
  refusal_capacity: In Y2V09 accepts her ruling with doubt
  modifies:
  - 'R05: a respected judge ends his resistance'
  span:
    valid_from: Y2V02
    valid_until: null
    closed_by: null
    evidence_through: Y2V09
  evidence:
  - COTE:Y2V02:spine14:para0673 to COTE:Y2V02:spine14:para0685
  - COTE:Y2V09:spine17:para0291 to COTE:Y2V09:spine17:para0329
- id: D06
  toward: "Mikitani (三木谷)"
  trust: Does not trust him with command
  leverage_and_dependence: Holds the higher standing
  disclosure: Conceals that he expected failure
  refusal_capacity: Refuses him, then gives way
  modifies:
  - R04
  span:
    valid_from: Y2V04
    valid_until: null
    closed_by: null
    evidence_through: Y2V04
  evidence:
  - COTE:Y2V04:spine16:para0049 to COTE:Y2V04:spine16:para0058
  - COTE:Y2V04:spine16:para0077
  - COTE:Y2V04:spine16:para0369 to COTE:Y2V04:spine16:para0392
- id: D07
  toward: COTE_CHAR_ICHINOSE_HONAMI
  trust: Correct and, by her account, helpful
  leverage_and_dependence: Uses her past against her
  disclosure: Not told of his plan at the time
  refusal_capacity: UNKNOWN
  modifies:
  - R05
  span:
    valid_from: Y2V09
    valid_until: null
    closed_by: null
    evidence_through: Y2V09
  evidence:
  - COTE:Y2V09:spine12:para0388 to COTE:Y2V09:spine12:para0392
  - COTE:Y2V09:spine12:para0522 to COTE:Y2V09:spine12:para0523
  - COTE:Y2V09:spine17:para0261 to COTE:Y2V09:spine17:para0266
ordinary_life:
- id: P01
  item: Chatting cheerfully with friends between tasks
  category: SITUATIONAL_CHOICE
  audience_and_constraint: Island exam; breaks off when he sees Ayanokōji
  occurrences:
  - Y2V03
  evidence:
  - COTE:Y2V03:spine16:para0132
  span:
    valid_from: Y2V03
    valid_until: null
    closed_by: null
    evidence_through: Y2V03
- id: P02
  item: Food, music, reading, leisure, family, home
  category: UNKNOWN
  audience_and_constraint: Never shown
  occurrences: []
  evidence: []
  span:
    valid_from: Y1V07.5
    valid_until: null
    closed_by: null
    evidence_through: Y3V05
written_speech:
- id: V01
  recipient_or_mode: Ayanokōji and other juniors
  self_reference: 俺
  address: おまえ, 綾小路; 堀北先輩 for Manabu
  register: Plain form, complete formal sentences, lists of reasons, closing challenge 違うか
  under_stress: Pause or sigh, short admission, then a longer defence
  would_be_wrong:
  - polite desu/masu to juniors
  - banter
  - easy confession
  written_voice: unprofiled
  voice_permission: VOICE_PARAPHRASE_ONLY
  evidence:
  - COTE:Y1V07.5:spine15:para0092
  - COTE:Y1V07.5:spine15:para0110
  - COTE:Y2V02:spine14:para0698 to COTE:Y2V02:spine14:para0717
  - COTE:Y2V04.5:spine12:para0160 to COTE:Y2V04.5:spine12:para0176
  span:
    valid_from: Y1V07.5
    valid_until: null
    closed_by: null
    evidence_through: Y2V04.5
- id: V02
  recipient_or_mode: Nagumo
  self_reference: 俺
  address: 南雲, おまえ
  register: Level, unflattering, procedural
  under_stress: Direct accusation with rhetorical questions
  would_be_wrong:
  - title for Nagumo used in deference (once, Y2V07 spine13 para0181, it is a barb)
  - fawning
  written_voice: unprofiled
  voice_permission: VOICE_PARAPHRASE_ONLY
  evidence:
  - COTE:Y2V09:spine12:para0302 to COTE:Y2V09:spine12:para0309
  - COTE:Y2V09:spine17:para0269 to COTE:Y2V09:spine17:para0274
  span:
    valid_from: Y2V07
    valid_until: null
    closed_by: null
    evidence_through: Y2V09
- id: V03
  recipient_or_mode: Kiryūin
  self_reference: 俺
  address: 鬼龍院, おまえ, この女; 貴様 when furious
  register: Curt dismissal, insult under the breath
  under_stress: Walks away
  would_be_wrong:
  - playful return of her teasing
  written_voice: unprofiled
  voice_permission: VOICE_PARAPHRASE_ONLY
  evidence:
  - COTE:Y2V02:spine14:para0776 to COTE:Y2V02:spine14:para0792
  - COTE:Y2V02:spine14:para0850 to COTE:Y2V02:spine14:para0854
  - COTE:Y2V04.5:spine12:para0112 to COTE:Y2V04.5:spine12:para0120
  span:
    valid_from: Y2V02
    valid_until: null
    closed_by: null
    evidence_through: Y2V04.5
abilities:
- id: A01
  capacity: General school ability
  demonstrated: true
  limits: B+ or above throughout; below Nagumo overall in the narrator's estimate
  willingness: Full
  evidence:
  - COTE:Y2V02:spine14:para0661
  - COTE:Y2V03:spine16:para0169
  span:
    valid_from: Y2V02
    valid_until: null
    closed_by: null
    evidence_through: Y2V03
- id: A02
  capacity: Planning in stages and reading known people
  demonstrated: true
  limits: Fails with Kōenji; misses Mikitani's resentment (Y2V04) and Ichinose's decision (Y2V09)
  willingness: Will use it against the uninvolved in Y2V09
  evidence:
  - COTE:Y2V04:spine16:para0208
  - COTE:Y2V04:spine16:para0058
  - COTE:Y2V09:spine17:para0251 to COTE:Y2V09:spine17:para0266
  span:
    valid_from: Y2V04
    valid_until: null
    closed_by: null
    evidence_through: Y2V09
- id: A03
  capacity: Withstanding close questioning
  demonstrated: false
  limits: Slips about sides; in Y2V09 confesses when witnesses are to be called
  willingness: Evades first
  evidence:
  - COTE:Y2V04.5:spine12:para0144 to COTE:Y2V04.5:spine12:para0172
  - COTE:Y2V09:spine17:para0223 to COTE:Y2V09:spine17:para0241
  span:
    valid_from: Y2V04.5
    valid_until: null
    closed_by: null
    evidence_through: Y2V09
stress:
- load: Threat to his standing with Manabu
  observed_change: Anger, long thought, then compliance
  recovery: Recasts it as a favour owed to him
  singular: true
  evidence:
  - COTE:Y1V09:spine17:para0289 to COTE:Y1V09:spine17:para0307
  span:
    valid_from: Y1V09
    valid_until: null
    closed_by: null
    evidence_through: Y1V09
- load: Questioned about his allegiance
  observed_change: Verbal slip, stiff face, hard grip on the rail, sigh
  recovery: Justifies the choice, then argues for the cohort
  singular: false
  evidence:
  - COTE:Y2V02:spine14:para0695 to COTE:Y2V02:spine14:para0717
  - COTE:Y2V04.5:spine12:para0144 to COTE:Y2V04.5:spine12:para0176
  span:
    valid_from: Y2V02
    valid_until: null
    closed_by: null
    evidence_through: Y2V04.5
- load: Exposure before the council
  observed_change: Denial, attempt to stop witnesses, then composure, then open anger
  recovery: Accepts judgment; final expression unreadable to the narrator
  singular: true
  evidence:
  - COTE:Y2V09:spine17:para0213 to COTE:Y2V09:spine17:para0282
  - COTE:Y2V09:spine17:para0326 to COTE:Y2V09:spine17:para0333
  span:
    valid_from: Y2V09
    valid_until: null
    closed_by: null
    evidence_through: Y2V09
negative_constraints:
- id: N01
  unlikely: Reveals protected exam information as a favour
  basis: REFUSAL
  scope: One explicit refusal, Year 1
  evidence:
  - COTE:Y1V07.5:spine15:para0092
  span:
    valid_from: Y1V07.5
    valid_until: null
    closed_by: null
    evidence_through: Y1V07.5
- id: N02
  unlikely: Enjoys or seeks Kiryūin's company
  basis: AVERSION
  scope: Every shared scene
  evidence:
  - COTE:Y2V02:spine14:para0792 to COTE:Y2V02:spine14:para0794
  - COTE:Y2V04.5:spine12:para0104 to COTE:Y2V04.5:spine12:para0120
  span:
    valid_from: Y2V02
    valid_until: null
    closed_by: null
    evidence_through: Y2V04.5
- id: N03
  unlikely: Quits the council or breaks with Nagumo outright
  basis: REPEATED_CHOICE_AGAINST
  scope: Years 1 and 2
  evidence:
  - COTE:Y1V07.5:spine15:para0064 to COTE:Y1V07.5:spine15:para0065
  - COTE:Y2V02:spine14:para0696
  span:
    valid_from: Y1V07.5
    valid_until: null
    closed_by: null
    evidence_through: Y2V02
counterexamples:
- id: X01
  against: R02
  conduct: Runs a traceable scheme on his own initiative
  resolution: The aim is his own, the harm to his year is concrete, and discovery was at least accepted
  evidence:
  - COTE:Y2V09:spine17:para0241 to COTE:Y2V09:spine17:para0301
  span:
    valid_from: Y2V09
    valid_until: null
    closed_by: null
    evidence_through: Y2V09
- id: X02
  against: R01
  conduct: In Y2V09 the first story is a small evasion and what lies beneath is larger than self-interest
  resolution: Same layered disclosure, opposite content
  evidence:
  - COTE:Y2V09:spine17:para0142 to COTE:Y2V09:spine17:para0162
  - COTE:Y2V09:spine17:para0269 to COTE:Y2V09:spine17:para0301
  span:
    valid_from: Y2V09
    valid_until: null
    closed_by: null
    evidence_through: Y2V09
- id: X03
  against: M04
  conduct: Deceives two third-years with a false ticket
  resolution: Cares for the year as a whole more reliably than for its weakest members
  evidence:
  - COTE:Y2V09:spine17:para0246 to COTE:Y2V09:spine17:para0251
  span:
    valid_from: Y2V09
    valid_until: null
    closed_by: null
    evidence_through: Y2V09
scenario_permissions:
- domain: canonical encounter
  permission: CONTEXT_ANCHORED
  voice_permission: VOICE_PARAPHRASE_ONLY
  reason: Years 1 and 2 with named partners; fix whether the ticket has been accepted
  span:
    valid_from: Y1V07.5
    valid_until: null
    closed_by: null
    evidence_through: Y2V09
- domain: ordinary social
  permission: STRUCTURAL_ONLY
  voice_permission: VOICE_PARAPHRASE_ONLY
  reason: One glimpse with friends; tastes and private manner unknown
  span:
    valid_from: Y2V03
    valid_until: null
    closed_by: null
    evidence_through: Y2V03
- domain: high-stakes strategy
  permission: PORTABLE_BOUNDED
  voice_permission: VOICE_PARAPHRASE_ONLY
  reason: Risk aversion and staged planning are shown more than once; covert use of others only in Y2V09, so do not generalize it
  span:
    valid_from: Y1V07.5
    valid_until: null
    closed_by: null
    evidence_through: Y2V09
- domain: intimate or romantic
  permission: ABSTAIN_CHARACTER_SPECIFIC
  voice_permission: VOICE_ABSTAIN
  reason: Nothing depicted; no sexual scenarios
  span:
    valid_from: Y1V07.5
    valid_until: null
    closed_by: null
    evidence_through: Y3V05
- domain: cross-setting transfer
  permission: STRUCTURAL_ONLY
  voice_permission: VOICE_PARAPHRASE_ONLY
  reason: Layered self-justification and need of a respected judge may travel; council detail does not
  span:
    valid_from: Y1V07.5
    valid_until: null
    closed_by: null
    evidence_through: Y2V09
abstention:
- question: Did he graduate from Class A?
  missing_evidence: No scene or report after Y2V09 settles it
  gate: null
  would_resolve: A graduation record or later mention
  evidence:
  - COTE:Y2V09:spine17:para0315 to COTE:Y2V09:spine17:para0319
  span:
    valid_from: Y2V09
    valid_until: null
    closed_by: null
    evidence_through: Y3V05
- question: What did his last expression mean?
  missing_evidence: The narrator cannot read it
  gate: null
  would_resolve: A later scene from his side
  evidence:
  - COTE:Y2V09:spine17:para0331 to COTE:Y2V09:spine17:para0333
  span:
    valid_from: Y2V09
    valid_until: null
    closed_by: null
    evidence_through: Y2V09
- question: How far was being caught intended from the start?
  missing_evidence: Horikita infers it and he agrees afterwards, but he had resisted the witnesses
  gate: null
  would_resolve: Interior narration of the planning
  evidence:
  - COTE:Y2V09:spine17:para0223 to COTE:Y2V09:spine17:para0241
  - COTE:Y2V09:spine17:para0294 to COTE:Y2V09:spine17:para0301
  span:
    valid_from: Y2V09
    valid_until: null
    closed_by: null
    evidence_through: Y2V09
- question: Did he tell Nagumo about Karuizawa?
  missing_evidence: Only Ayanokōji's inference
  gate: null
  would_resolve: Statement by either
  evidence:
  - COTE:Y2V04.5:spine14:para1051
  - COTE:Y2V04.5:spine14:para1069 to COTE:Y2V04.5:spine14:para1071
  span:
    valid_from: Y2V04.5
    valid_until: null
    closed_by: null
    evidence_through: Y2V04.5
- question: What are his family, tastes and friendships?
  missing_evidence: Never shown
  gate: null
  would_resolve: Any private scene
  evidence: []
  span:
    valid_from: Y1V07.5
    valid_until: null
    closed_by: null
    evidence_through: Y3V05
```

Use notes. Do not run R05 as a general habit: it rests on one episode under extreme pressure. The constraint placed on Nagumo in Y2V09 came from the ruling of Horikita Suzune and Nagumo's consent, so it should not be credited to Kiriyama as an achieved aim.
