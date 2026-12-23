---
title: 'Katsuragi Kōhei: Operational Reconstruction Model through Year 3 Volume 5'
series: 'Classroom of the Elite / ようこそ実力至上主義の教室へ'
artifact_type: character_reconstruction_model
status: active_provisional
authority_state: accepted_at_boundary_Y3V05
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
character_id: COTE_CHAR_KATSURAGI_KOHEI
source_boundary: Y3V05
model_version: '1.0'
basis_commit: 7e748fb0688baec7d2b4a1b2f84ee46babbae1cb
calibration: NOT_CALIBRATED_BEYOND_Y2SL
validation_status: "Reviewed against the source by a non-author; sealed probe results and limits in COTE_CHARACTER_VALIDATION_RECORD.md"
do_not_use_as_literary_evidence: true
created_at: '2026-12-22'
---

# Katsuragi Kōhei: operational model

Katsuragi Kōhei leads and loses a faction in Class A in Year 1, then serves Ryūen Kakeru as staff officer and open objector. The model is built on guardianship under recognised procedure. Caution is a method here, not a motive: R01 and R07 show him leaving it when someone he answers for is at stake. R02 describes his best public conduct and also his worst error, the belief that taking the blame protects others. R03 to R05 carry his work under a leader he does not admire and the limits of that service.

```yaml
identity:
  character_id: COTE_CHAR_KATSURAGI_KOHEI
  names:
    ja: 葛城康平
    romanized: Katsuragi Kōhei
    aliases:
    - 葛城
    - 葛城くん
    - 葛城さん
  registry_entity_id: null
  monograph: "../../05 Character Monographs/COTE_CHAR_MONOGRAPH_KATSURAGI_KOHEI_THROUGH_Y3V05.md"
source_boundary:
  admitted_through: Y3V05
  excluded:
  - 'Y1FF and Y2SL guidebooks: not in the text set and not used'
  - Y3V05 names him once, in Ayanokōji's narration; no conduct of his own
  inspection_lanes:
  - TEXT
  interior_access: No sustained own narration. Close third person in Y1V04.5 spine19 (end), Y2V05 spine15 (end) and Y2V12 spine16-17. Otherwise outside view, mainly
    Ayanokōji Kiyotaka; Ibuki Mio narrates Y1V03 spine37.
  analyst_exposure: All scenes in which he is named read through Y3V05
envelope:
  behavioral_breadth: robust
  temporal_continuity: robust
  relationship_coverage: diverse
  motive_access: strongly_inferred
  ordinary_life: present
  stress: present
  written_voice: unprofiled
  negative_constraints: strong
states:
- id: S-Y1
  selector: '@Y1'
  polity: POLITY-SAKAYANAGI-ORIGIN (Class A)
  role: Leader of one of two factions, from Y1V10 a beaten remnant kept for his use
  self_conception: A lifelong class officer who (told in Y1V06) has lost the right that office gave him; stand-in parent to his sister
  dominant_tensions:
  - Wish to lead by consent against a faction war
  - Responsibility for his bargain with Ryūen against regret for it (from Y1V06)
  - From Y1V10 anger at Sakayanagi against the safety of classmates she can expel
  changes_from_prior:
  - what: Loses his faction after the council's refusal and the island failure
    change_cause: CONTEXT
    evidence:
    - COTE:Y1V03:spine37:para0228
    - COTE:Y1V03:spine43:para0096 to COTE:Y1V03:spine43:para0098
    - COTE:Y1V05:spine28:para0271 to COTE:Y1V05:spine28:para0289
  - what: Yahiko is expelled in his place; open opposition ends
    change_cause: RELATIONSHIP
    evidence:
    - COTE:Y1V10:spine18:para0112 to COTE:Y1V10:spine18:para0189
  span:
    valid_from: Y1V03
    valid_until: Y2V02
    closed_by: "Y2V02: transfer to Ryūen's class"
    evidence_through: Y1V10
- id: S-Y2
  selector: '@Y2'
  polity: POLITY-RYUEN (Class B at transfer; letter changes during the year)
  role: Staff officer and licensed objector; in Y2V12 middle representative in the final examination
  self_conception: An outsider who follows the leader the class has chosen, but no one's dog
  dominant_tensions:
  - Loyalty to the class against disapproval of its leader's methods
  - Vengeance for Yahiko against sober play
  changes_from_prior:
  - what: Changes class with money raised by Ryūen, asking first whether he may speak freely
    change_cause: CONTEXT
    evidence:
    - COTE:Y2V02:spine15:para0208 to COTE:Y2V02:spine15:para0230
  - what: Comes to want Class A together with this class
    change_cause: RELATIONSHIP
    evidence:
    - COTE:Y2V05:spine15:para0471 to COTE:Y2V05:spine15:para0473
    - COTE:Y2V08:spine15:para0330
  span:
    valid_from: Y2V02
    valid_until: Y3V01
    closed_by: "Y3V01: new school year and Sakayanagi's absence"
    evidence_through: Y2V12
- id: S-Y3V04
  selector: '@Y3V04'
  polity: POLITY-RYUEN (Class B)
  role: Second in command; from Y3V04 elected token holder of his class's members in a mixed group
  self_conception: One who has known being cut and will not act on the premise of discarding a comrade
  dominant_tensions:
  - From Y3V04 truthfulness to Ibuki against her safety and the class's gain
  - From Y3V04 protecting comrades against helping to expel someone else's
  changes_from_prior:
  - what: Agrees to play the betrayer in a plan whose whole content he knows
    change_cause: KNOWLEDGE
    evidence:
    - COTE:Y3V04:spine20:para0045 to COTE:Y3V04:spine20:para0069
    - COTE:Y3V04:spine19:para0136
    - COTE:Y3V04:spine19:para0189
  - what: Willingness to break form for a dependent is old, not new
    change_cause: REVEALED_NOT_NEW
    evidence:
    - COTE:Y1V04.5:spine19:para0275 to COTE:Y1V04.5:spine19:para0304
  span:
    valid_from: Y3V01
    valid_until: null
    closed_by: null
    evidence_through: Y3V04
- id: S-Y3V05
  selector: '@Y3V05'
  polity: POLITY-RYUEN
  role: UNKNOWN beyond the last known role
  self_conception: UNKNOWN
  dominant_tensions:
  - 'UNKNOWN: one retrospective mention, no conduct'
  changes_from_prior: []
  span:
    valid_from: Y3V05
    valid_until: null
    closed_by: null
    evidence_through: Y3V05
history:
- id: H01
  event: Loses parents and grandparents; sickly twin sister lives with relatives; he regards himself as her parent
  occurred: before enrolment
  disclosed: Y1V04.5, his own account
  known_to_character: knows
  evidence:
  - COTE:Y1V04.5:spine19:para0121
  - COTE:Y1V04.5:spine19:para0288
  span:
    valid_from: before Y1V01
    valid_until: null
    closed_by: null
    evidence_through: Y1V04.5
- id: H02
  event: Class officer and council member from elementary school, president in both schools
  occurred: before enrolment
  disclosed: Y1V06, his own account
  known_to_character: knows
  evidence:
  - COTE:Y1V06:spine15:para0717
  span:
    valid_from: before Y1V01
    valid_until: null
    closed_by: null
    evidence_through: Y1V06
- id: H03
  event: Refused by the student council
  occurred: first term of Year 1
  disclosed: Y1V03 by Ryūen
  known_to_character: knows the refusal; Manabu's protective reason was told only to Ayanokōji
  evidence:
  - COTE:Y1V03:spine37:para0228
  - COTE:Y1V06:spine15:para0719
  - COTE:Y1V07:spine20:para0357
  span:
    valid_from: Y1V01
    valid_until: null
    closed_by: null
    evidence_through: Y1V07
- id: H04
  event: Contracts with Ryūen on the island for supplies against monthly payments until graduation
  occurred: Y1V03
  disclosed: Y1V03, terms in Y1V07
  known_to_character: knows; regrets
  evidence:
  - COTE:Y1V03:spine37:para0228 to COTE:Y1V03:spine37:para0233
  - COTE:Y1V06:spine11:para0143 to COTE:Y1V06:spine11:para0145
  - COTE:Y1V07:spine26:para0163 to COTE:Y1V07:spine26:para0172
  span:
    valid_from: Y1V03
    valid_until: Y2V02
    closed_by: "Y2V02: sold back to Sakayanagi by Ryūen"
    evidence_through: Y1V07
- id: H05
  event: Has a birthday parcel for his sister posted against the rules
  occurred: Y1V04.5
  disclosed: Y1V04.5
  known_to_character: knows it was posted; arrival not shown
  evidence:
  - COTE:Y1V04.5:spine19:para0275 to COTE:Y1V04.5:spine19:para0358
  - COTE:Y1V04.5:spine19:para0370
  span:
    valid_from: Y1V04.5
    valid_until: null
    closed_by: null
    evidence_through: Y1V04.5
- id: H06
  event: Accepts being named for expulsion; Totsuka Yahiko is expelled instead by Sakayanagi's design
  occurred: Y1V10
  disclosed: Y1V10
  known_to_character: learns only at the result
  evidence:
  - COTE:Y1V10:spine17:para0333 to COTE:Y1V10:spine17:para0379
  - COTE:Y1V10:spine18:para0112 to COTE:Y1V10:spine18:para0189
  span:
    valid_from: Y1V10
    valid_until: null
    closed_by: null
    evidence_through: Y1V10
- id: H07
  event: Moves from Class A to Ryūen's class
  occurred: Y2V02
  disclosed: Y2V02
  known_to_character: knows
  evidence:
  - COTE:Y2V02:spine15:para0180 to COTE:Y2V02:spine15:para0230
  span:
    valid_from: Y2V02
    valid_until: null
    closed_by: null
    evidence_through: Y2V02
- id: H08
  event: Meets Sakayanagi in the year-end examination, declares his wish to avenge Yahiko, loses
  occurred: Y2V12
  disclosed: Y2V12
  known_to_character: knows
  evidence:
  - COTE:Y2V12:spine16:para0300 to COTE:Y2V12:spine16:para0302
  - COTE:Y2V12:spine17:para0195 to COTE:Y2V12:spine17:para0200
  - COTE:Y2V12:spine17:para0440 to COTE:Y2V12:spine17:para0470
  span:
    valid_from: Y2V12
    valid_until: null
    closed_by: null
    evidence_through: Y2V12
- id: H09
  event: Plays the betrayer of Ibuki so that she is saved and Shinohara Satsuki is expelled
  occurred: Y3V04
  disclosed: Y3V04
  known_to_character: knows the whole plan; Ibuki does not
  evidence:
  - COTE:Y3V04:spine19:para0136
  - COTE:Y3V04:spine19:para0189
  - COTE:Y3V04:spine20:para0045 to COTE:Y3V04:spine20:para0069
  - COTE:Y3V04:spine20:para0086
  span:
    valid_from: Y3V04
    valid_until: null
    closed_by: null
    evidence_through: Y3V04
motives:
- id: M01
  motive: To look after those he counts as his
  protected_interest: Sister, Yahiko, from Y2V05 also his present class
  basis: ENACTED
  yields_to:
  - a comrade's own refusal of a last chance (Y2V05)
  span:
    valid_from: Y1V04.5
    valid_until: null
    closed_by: null
    evidence_through: Y3V04
  evidence:
  - COTE:Y1V04.5:spine19:para0288
  - COTE:Y2V05:spine15:para0394 to COTE:Y2V05:spine15:para0398
  - COTE:Y3V04:spine14:para0039
  - COTE:Y3V04:spine20:para0050
- id: M02
  motive: To hold a recognised standing from which to act
  protected_interest: '権利: the right that office confers'
  basis: SELF_REPORT
  yields_to:
  - from Y2V02 a leader already chosen by the class he enters
  span:
    valid_from: Y1V06
    valid_until: null
    closed_by: null
    evidence_through: Y2V05
  evidence:
  - COTE:Y1V06:spine15:para0717 to COTE:Y1V06:spine15:para0723
  - COTE:Y2V02:spine15:para0229
  - COTE:Y2V05:spine15:para0345
- id: M03
  motive: To avenge Yahiko's expulsion
  protected_interest: Yahiko, and his own failure to protect him
  basis: SELF_REPORT
  yields_to:
  - safety of other classmates
  span:
    valid_from: Y1V11
    valid_until: Y3V01
    closed_by: "Y3V01: Sakayanagi has left the school"
    evidence_through: Y2V12
  evidence:
  - COTE:Y1V11:spine16:para0917
  - COTE:Y1V11:spine16:para0932
  - COTE:Y1V11:spine18:para0475
  - COTE:Y2V12:spine16:para0300 to COTE:Y2V12:spine16:para0302
- id: M04
  motive: To reach Class A together with his present class, with neither himself nor Ryūen lost on the way
  protected_interest: The present class
  basis: SELF_REPORT
  yields_to:
  - 'the limits of what he can do: he says he will not talk of protecting everyone (COTE:Y3V04:spine20:para0050)'
  span:
    valid_from: Y2V04.5
    valid_until: null
    closed_by: null
    evidence_through: Y3V04
  evidence:
  - COTE:Y2V04.5:spine14:para0572
  - COTE:Y2V05:spine15:para0471 to COTE:Y2V05:spine15:para0473
rules:
- id: R01
  revises: null
  trigger: A dependent needs something that the rules forbid
  appraisal: This is my duty; I must try the proper way first
  competing_priorities:
  - obedience to rules
  - his own safety
  - the dependent's need
  winning_priority: The dependent's need
  response_family:
  - long preparation and a formal request
  - resignation in words
  - acceptance of an improper way when a practical one is shown
  - bowing, generous payment, and safeguards that keep the breach from being traced to him; by Ayanokōji's judgement Sudō would in effect bear the blame alone (COTE:Y1V04.5:spine19:para0309)
  excludes:
  - lying to the helper about the danger
  - boasting of the breach
  - breaking the rule before trying to ask
  counterconditions:
  - the breach would put another dependent at risk
  - 'no dependent is involved: he keeps to the rule'
  alternatives:
  - a single sentimental exception for a birthday
  characteristic_error: Announces that he takes no risks, so others misjudge what he will do
  relationship_scope: general
  mode: ORDINARY_DOMINANT
  support_class: BOUNDED_EXTRAPOLATION
  maturity: OBSERVED
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences:
  - the sister's parcel (Y1V04.5)
  evidence:
  - COTE:Y1V04.5:spine19:para0098 to COTE:Y1V04.5:spine19:para0137
  - COTE:Y1V04.5:spine19:para0177 to COTE:Y1V04.5:spine19:para0194
  - COTE:Y1V04.5:spine19:para0275 to COTE:Y1V04.5:spine19:para0358
  counterevidence:
  - COTE:Y1V04.5:spine19:para0194
  disconfirmed_by: He leaves a dependent's urgent need unmet, though a workable breach is offered, solely because of the rule
  span:
    valid_from: Y1V04.5
    valid_until: null
    closed_by: null
    evidence_through: Y1V04.5
  tests: []
- id: R02
  revises: null
  trigger: He is blamed or shamed before others for a collective failure
  appraisal: Some of this is true, and quarrelling will make it worse
  competing_priorities:
  - dignity
  - truth about who sabotaged him
  - the group's task
  winning_priority: The group's task
  response_family:
  - grants the fair part
  - takes responsibility aloud
  - calls people back to the work
  - apologises afterwards
  excludes:
  - exposing a classmate to save his own face; a warning that defeat would then be Sakayanagi's responsibility is within the pattern (COTE:Y1V05:spine28:para0286)
  - a plea for pity
  - walking out
  counterconditions:
  - 'Yahiko''s name is used to wound him: anger shows (R06)'
  - 'he judges the criticism unfair to the class, not to himself: he argues'
  alternatives:
  - lack of support leaves him no alternative
  - calculated appeal to moderates
  characteristic_error: Believes that taking the blame ends the danger; in Y1V10 Yahiko was unguarded behind it
  relationship_scope: general
  mode: MIXED
  support_class: STRONG_GENERALIZATION
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences:
  - tug-of-war mutiny (Y1V05)
  - naming for expulsion (Y1V10)
  - Shinohara's retort about Ibuki, a minor case (Y3V04)
  evidence:
  - COTE:Y1V05:spine28:para0271 to COTE:Y1V05:spine28:para0289
  - COTE:Y1V05:spine28:para0368 to COTE:Y1V05:spine28:para0373
  - COTE:Y1V10:spine17:para0341 to COTE:Y1V10:spine17:para0379
  - COTE:Y3V04:spine16:para0329 to COTE:Y3V04:spine16:para0332
  counterevidence:
  - COTE:Y1V10:spine18:para0115 to COTE:Y1V10:spine18:para0135
  disconfirmed_by: He answers a public charge by exposing a classmate to save his face
  span:
    valid_from: Y1V05
    valid_until: null
    closed_by: null
    evidence_through: Y3V04
  tests: []
- id: R03
  revises: null
  trigger: His leader proposes what he thinks wrong or wasteful
  appraisal: I follow the one the class has settled on, and it is my part to object
  competing_priorities:
  - the leader's authority
  - his own judgment
  - comrades' safety
  winning_priority: Open objection first, then the settled decision
  response_family:
  - objects to his face with reasons and numbers
  - offers a version he could support
  - carries out the decision or quietly supplies what it lacks
  - stops small abuses on the spot
  excludes:
  - plotting against the leader
  - informing on dissenters
  - silent sulking
  - flattery
  counterconditions:
  - 'a comrade is to be cast off lightly: he resists (R04)'
  - 'foul means: he says he will stop them, but by Y3V02 he reluctantly advises using acts that border on a foul (COTE:Y3V02:spine16:para0446)'
  - 'an open challenge to the leader that endangers no one and is right: he says he would side with it (COTE:Y2V05:spine15:para0398)'
  - 'he sees that the leader''s reason was better: he says so'
  alternatives:
  - Ryūen tolerates dissent because he bought it
  - an outsider's weak position
  characteristic_error: Trusts that being heard is a check; a serious foul has not tested it
  relationship_scope:
  - COTE_CHAR_RYUEN_KAKERU
  mode: ORDINARY_DOMINANT
  support_class: STRONG_GENERALIZATION
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences:
  - resting on the island (Y2V03)
  - talks with Horikita (Y2V06)
  - secret lessons (Y2V09.5)
  - Yamamura waved away (Y2V09.5)
  - cost of the study contest (Y3V01)
  - foul means (Y3V02)
  - pursuit called off (Y3V03)
  evidence:
  - COTE:Y2V02:spine15:para0229 to COTE:Y2V02:spine15:para0230
  - COTE:Y2V03:spine18:para0041 to COTE:Y2V03:spine18:para0053
  - COTE:Y2V04.5:spine14:para0467 to COTE:Y2V04.5:spine14:para0469
  - COTE:Y2V04.5:spine14:para0524
  - COTE:Y2V06:spine15:para0207
  - COTE:Y2V06:spine15:para0314
  - COTE:Y2V09.5:spine15:para0093
  - COTE:Y2V09.5:spine15:para0414 to COTE:Y2V09.5:spine15:para0417
  - COTE:Y3V01:spine16:para0704 to COTE:Y3V01:spine16:para0721
  - COTE:Y3V02:spine16:para0446 to COTE:Y3V02:spine16:para0448
  - COTE:Y3V03:spine16:para0057 to COTE:Y3V03:spine16:para0078
  counterevidence:
  - COTE:Y2V09.5:spine15:para0195
  disconfirmed_by: He conceals a serious objection from Ryūen, or conspires to remove him
  span:
    valid_from: Y2V02
    valid_until: null
    closed_by: null
    evidence_through: Y3V03
  tests: []
- id: R04
  revises: null
  trigger: A comrade faces expulsion
  appraisal: No one is unnecessary; there must be a real chance
  competing_priorities:
  - the class's points and time
  - the leader's plan
  - the comrade's own choice
  winning_priority: Securing the chance
  response_family:
  - interrupts
  - argues the comrade's worth
  - shares the danger by his own vote or role
  - tells both sides their fault
  - leaves the final choice to the comrade
  excludes:
  - voting someone out for convenience
  - rescue without conditions for one who refuses it
  - pretending the comrade was right
  counterconditions:
  - 'the comrade rejects the last chance: he accepts expulsion'
  - 'the person belongs to another class: from Y3V04 he may help to bring it about (R07)'
  - 'he himself is the target: he submits (R02)'
  alternatives:
  - protecting a dissenter useful to himself
  - repaying Yahiko
  characteristic_error: From Y3V04, can be lured by a false target and miss the real one
  relationship_scope: general
  mode: ACUTE_STRESS
  support_class: STRONG_GENERALIZATION
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences:
  - Tokitō (Y2V05)
  - Ibuki, on learning that she is said to be the target (Y3V04)
  evidence:
  - COTE:Y2V05:spine15:para0342 to COTE:Y2V05:spine15:para0345
  - COTE:Y2V05:spine15:para0364
  - COTE:Y2V05:spine15:para0389 to COTE:Y2V05:spine15:para0424
  - COTE:Y3V04:spine20:para0045 to COTE:Y3V04:spine20:para0060
  counterevidence:
  - COTE:Y2V05:spine15:para0422 to COTE:Y2V05:spine15:para0424
  - COTE:Y2V05:spine15:para0406 to COTE:Y2V05:spine15:para0408
  disconfirmed_by: He votes without protest to expel a willing comrade for points
  span:
    valid_from: Y2V05
    valid_until: null
    closed_by: null
    evidence_through: Y3V04
  tests: []
- id: R05
  revises: null
  trigger: An outsider offers him advantage for betraying his class, or asks for its secrets
  appraisal: This is a shabby bargain and there are people behind it
  competing_priorities:
  - grievance against the leader
  - loyalty to classmates
  - fair dealing
  winning_priority: Refusal of the bargain
  response_family:
  - takes the offer apart
  - refuses payment
  - does not pass inside information to an enemy leader
  - may add a personal opinion for nothing when anger moves him
  excludes:
  - selling information
  - despising the person who asked
  counterconditions:
  - 'the leader has forfeited his respect and no classmate will pay: he may help the opponent'
  - transfer under the rules with his right to speak acknowledged
  - 'after a transfer the duty follows his new class: Hashimoto reports that a little information about Class A reached Ryūen (COTE:Y3V01:spine13:para0192)'
  alternatives:
  - fear of Sakayanagi's retaliation
  - he has no useful secret to sell; in Y2V02 he says that nobody knows her plans
  characteristic_error: Anger makes him promise help that he does not deliver; Sakayanagi says she had threatened others beforehand, and whether that came before or after his promise is not shown (COTE:Y1V11:spine18:para0475)
  relationship_scope: general
  mode: STRATEGIC_DOMINANT
  support_class: STRONG_GENERALIZATION
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences:
  - Yukimura's offer (Y1V11)
  - Ryūen's questions in the café (Y2V02)
  - silence about who is slandering Ichinose (Y1V09)
  evidence:
  - COTE:Y1V09:spine14:para0043 to COTE:Y1V09:spine14:para0079
  - COTE:Y1V11:spine16:para0877 to COTE:Y1V11:spine16:para0932
  - COTE:Y1V11:spine18:para0475
  - COTE:Y2V02:spine15:para0080 to COTE:Y2V02:spine15:para0086
  - COTE:Y2V02:spine15:para0127
  counterevidence:
  - COTE:Y1V11:spine16:para0932 to COTE:Y1V11:spine16:para0954
  disconfirmed_by: He trades a classmate's safety or the class's plans for personal gain
  span:
    valid_from: Y1V09
    valid_until: null
    closed_by: null
    evidence_through: Y3V01
  tests: []
- id: R06
  revises: null
  trigger: Yahiko's expulsion is brought up, or its author is before him
  appraisal: I failed him, and she is answerable
  competing_priorities:
  - composure
  - justice for Yahiko
  - the present task
  winning_priority: 'UNKNOWN: composure usually returns, but not before the anger has shown'
  response_family:
  - a fist, a sharp question or a clenched hand
  - naming his own anger
  - folding his arms and returning to procedure
  - denying agitation that others can see
  excludes:
  - violence against the speaker
  - laughing it off
  - full confession to a crowd
  counterconditions:
  - a threat to other classmates makes him yield at once
  - he recognises the provocation in time
  alternatives:
  - injured pride at losing the leadership
  characteristic_error: Denies the feeling, so an observant opponent can steer his caution
  relationship_scope:
  - COTE_CHAR_SAKAYANAGI_ARISU
  - COTE_CHAR_RYUEN_KAKERU
  mode: ACUTE_STRESS
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences:
  - result and confrontation (Y1V10)
  - café (Y2V02)
  - duel (Y2V12)
  evidence:
  - COTE:Y1V10:spine18:para0115 to COTE:Y1V10:spine18:para0189
  - COTE:Y2V02:spine15:para0091 to COTE:Y2V02:spine15:para0093
  - COTE:Y2V12:spine16:para0218 to COTE:Y2V12:spine16:para0220
  - COTE:Y2V12:spine16:para0300 to COTE:Y2V12:spine16:para0302
  - COTE:Y2V12:spine17:para0195 to COTE:Y2V12:spine17:para0200
  - COTE:Y2V12:spine17:para0440 to COTE:Y2V12:spine17:para0464
  counterevidence:
  - COTE:Y2V12:spine16:para0218 to COTE:Y2V12:spine16:para0220
  disconfirmed_by: He speaks of Yahiko without any sign of anger or guilt in the period to Y2V12
  span:
    valid_from: Y1V10
    valid_until: Y3V01
    closed_by: "Y3V01: Sakayanagi has left the school; in Y3V04 he names the loss evenly, with guilt but no shown anger"
    evidence_through: Y2V12
  tests: []
- id: R07
  revises: null
  trigger: A plan that helps his class needs deception and harms someone outside it
  appraisal: If my own come out safe and I know the whole, I can carry this
  competing_priorities:
  - candour toward the comrade used
  - the comrade's safety
  - the class's gain
  - the outsider's place
  winning_priority: The comrade's safety and the class's gain
  response_family:
  - refuses while a comrade is the real target
  - raises practical objections once he understands
  - plays the hateful part
  - breaks role if the comrade is about to be lost
  excludes:
  - agreeing before he knows the plan's end
  - sacrificing the comrade in earnest
  counterconditions:
  - the plan needs a comrade truly expelled
  - violence or threats outside the examination
  alternatives:
  - deference to Ayanokōji
  - imitation of Ryūen's methods
  characteristic_error: Leaves the comrade to suffer in ignorance, and counts the outsider's loss as the price
  relationship_scope: general
  mode: STRATEGIC_DOMINANT
  support_class: BOUNDED_EXTRAPOLATION
  maturity: OBSERVED
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences:
  - decoy plan (Y3V04); false announcement to Sanada in Y2V12 is a smaller deception within the game
  - 'related, without a victim outside the class: false votes in Y2V05 and silence about the staged quarrel in Y2V07'
  evidence:
  - COTE:Y2V05:spine15:para0406 to COTE:Y2V05:spine15:para0408
  - COTE:Y2V07:spine18:para0119 to COTE:Y2V07:spine18:para0133
  - COTE:Y3V04:spine20:para0045 to COTE:Y3V04:spine20:para0069
  - COTE:Y3V04:spine20:para0086
  - COTE:Y3V04:spine19:para0136
  - COTE:Y3V04:spine19:para0189
  - COTE:Y3V04:spine19:para0302 to COTE:Y3V04:spine19:para0305
  - COTE:Y2V12:spine16:para0200 to COTE:Y2V12:spine16:para0211
  counterevidence:
  - COTE:Y3V04:spine20:para0050
  disconfirmed_by: He refuses a like plan although his comrades are safe, or joins one that truly discards a comrade
  span:
    valid_from: Y3V04
    valid_until: null
    closed_by: null
    evidence_through: Y3V04
  tests: []
- id: R08
  revises: null
  trigger: He must choose or advise a strategy while his side has something to keep
  appraisal: Protect what we have; reduce variance before seeking gain
  competing_priorities:
  - the present position
  - a possible large gain
  - criticism from others
  winning_priority: The present position
  response_family:
  - looks for a course in which results do not differ
  - waits or passes until the evidence is better
  - states the reasoning and ignores complaints of passivity
  - puts a figure on risk and cost
  excludes:
  - a gamble for its own sake
  - abandoning a sound plan because outsiders object
  counterconditions:
  - 'his standing or a dependent is threatened: he may take a bad risk (X03, R01)'
  - 'the opponent is weakened and the moment will pass: he urges attack (Y3V03)'
  - 'the leader gives a better reason: he adopts it (Y3V03)'
  alternatives:
  - temperament rather than responsibility
  characteristic_error: Predictable to an opponent who knows what careful looks like
  relationship_scope: general
  mode: STRATEGIC_DOMINANT
  support_class: STRONG_GENERALIZATION
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences:
  - refusal to talk in the ship examination (Y1V04)
  - watching Sakayanagi without moving (Y2V09.5)
  - the safe pass in the duel (Y2V12)
  - advice to stay on the defensive (Y3V03)
  evidence:
  - COTE:Y1V04:spine27:para0098 to COTE:Y1V04:spine27:para0114
  - COTE:Y2V09.5:spine15:para0407 to COTE:Y2V09.5:spine15:para0410
  - COTE:Y2V12:spine17:para0190 to COTE:Y2V12:spine17:para0194
  - COTE:Y2V12:spine17:para0440 to COTE:Y2V12:spine17:para0454
  - COTE:Y3V03:spine17:para0030 to COTE:Y3V03:spine17:para0044
  counterevidence:
  - COTE:Y1V03:spine37:para0228 to COTE:Y1V03:spine37:para0233
  - COTE:Y2V12:spine16:para0249
  - COTE:Y3V03:spine16:para0057 to COTE:Y3V03:spine16:para0078
  disconfirmed_by: He repeatedly prefers a gamble while his side is ahead and no one he answers for is in danger
  span:
    valid_from: Y1V04
    valid_until: null
    closed_by: null
    evidence_through: Y3V03
  tests: []
knowledge:
- id: K01
  proposition: A bargain with Ryūen is dangerous
  state: knows
  route: experience
  from: self
  false_belief: false
  evidence:
  - COTE:Y1V06:spine11:para0143 to COTE:Y1V06:spine11:para0145
  span:
    valid_from: Y1V06
    valid_until: null
    closed_by: null
    evidence_through: Y1V06
- id: K02
  proposition: He was to be the one expelled
  state: believed until the result
  route: Sakayanagi's statement to the class
  from: Sakayanagi Arisu
  false_belief: true
  evidence:
  - COTE:Y1V10:spine17:para0333 to COTE:Y1V10:spine17:para0341
  - COTE:Y1V10:spine18:para0129 to COTE:Y1V10:spine18:para0133
  span:
    valid_from: Y1V10
    valid_until: Y1V10
    closed_by: "Y1V10: announcement of the result"
    evidence_through: Y1V10
- id: K03
  proposition: Ayanokōji was the hidden hand behind Horikita's class and defeated Ryūen
  state: knows
  route: told on the second-year island; disclosed to the reader in Y2V04.5
  from: Ryūen Kakeru
  false_belief: false
  evidence:
  - COTE:Y2V04.5:spine14:para0599 to COTE:Y2V04.5:spine14:para0608
  span:
    valid_from: Y2V03
    valid_until: null
    closed_by: null
    evidence_through: Y2V04.5
- id: K04
  proposition: The council refused him in order to keep him from Nagumo
  state: not shown to know
  route: told only to Ayanokōji
  from: none
  false_belief: false
  evidence:
  - COTE:Y1V07:spine20:para0357
  - COTE:Y1V06:spine15:para0719
  span:
    valid_from: Y1V07
    valid_until: null
    closed_by: null
    evidence_through: Y1V07
- id: K05
  proposition: Ibuki is a decoy and the targets are in Class A
  state: knows
  route: Ayanokōji's explanation
  from: Ayanokōji Kiyotaka
  false_belief: false
  evidence:
  - COTE:Y3V04:spine20:para0057 to COTE:Y3V04:spine20:para0069
  - COTE:Y3V05:spine12:para0517
  span:
    valid_from: Y3V04
    valid_until: null
    closed_by: null
    evidence_through: Y3V05
relationships:
- id: D01
  toward: COTE_CHAR_TOTSUKA_YAHIKO
  trust: Complete in his loyalty, little in his judgment
  leverage_and_dependence: Yahiko depends on him; Katsuragi depends on being needed
  disclosure: Keeps worries from him and sends him ahead
  refusal_capacity: Corrects him bluntly; gives in to small pleas
  modifies:
  - R02 fails to protect him
  - R06 follows his loss
  span:
    valid_from: Y1V03
    valid_until: Y1V10
    closed_by: "Y1V10: expulsion"
    evidence_through: Y1V10
  evidence:
  - COTE:Y1V03:spine17:para0373 to COTE:Y1V03:spine17:para0384
  - COTE:Y1V06:spine11:para0111
  - COTE:Y1V08:spine13:para0416 to COTE:Y1V08:spine13:para0421
  - COTE:Y1V10:spine17:para0338 to COTE:Y1V10:spine17:para0379
  - COTE:Y1V10:spine18:para0146 to COTE:Y1V10:spine18:para0147
- id: D02
  toward: COTE_CHAR_SAKAYANAGI_ARISU
  trust: None after Y1V10; respects her ability throughout
  leverage_and_dependence: From Y1V10 she holds classmates as hostages; from Y2V02 she loses hold because he transfers
  disclosure: Criticises her secrecy to outsiders; in Y2V12 admits his purpose to her face
  refusal_capacity: Yields to threats against others; in Y2V02 refuses to sell her plans
  modifies:
  - R05 and R06 apply
  span:
    valid_from: Y1V05
    valid_until: Y3V01
    closed_by: "Y3V01: she has left the school"
    evidence_through: Y2V12
  evidence:
  - COTE:Y1V05:spine14:para0003
  - COTE:Y1V10:spine18:para0177 to COTE:Y1V10:spine18:para0189
  - COTE:Y1V11:spine16:para0917 to COTE:Y1V11:spine16:para0921
  - COTE:Y2V02:spine15:para0080 to COTE:Y2V02:spine15:para0086
  - COTE:Y2V12:spine17:para0195 to COTE:Y2V12:spine17:para0200
  - COTE:Y2V12:spine17:para0464 to COTE:Y2V12:spine17:para0470
- id: D08
  toward: COTE_CHAR_RYUEN_KAKERU
  trust: None; from Y1V06 regrets having dealt with him and warns others off
  leverage_and_dependence: Pressed over his failed council bid into a contract that makes Class A pay Ryūen every month
  disclosure: Admits the regret to Ayanokōji without giving the terms
  refusal_capacity: Failed once, when his leadership was in danger; an opponent from another class to whom he owes no counsel
  modifies:
  - R08 gave way here (X03)
  span:
    valid_from: Y1V03
    valid_until: Y2V02
    closed_by: "Y2V02: his move to Ryūen's class"
    evidence_through: Y1V07
  evidence:
  - COTE:Y1V03:spine37:para0228 to COTE:Y1V03:spine37:para0233
  - COTE:Y1V06:spine11:para0141 to COTE:Y1V06:spine11:para0145
  - COTE:Y1V07:spine26:para0163 to COTE:Y1V07:spine26:para0173
- id: D03
  toward: COTE_CHAR_RYUEN_KAKERU
  trust: Distrusts his methods, trusts that he may speak and that he is worth following
  leverage_and_dependence: Bought with the class's money; Ryūen needs his skill and his resistance
  disclosure: Insists on being told everything; in Y2V09.5 keeps the lessons secret
  refusal_capacity: High; stated limits on casual expulsion (from Y2V05) and foul play (Y3V02)
  modifies:
  - R03 applies
  span:
    valid_from: Y2V02
    valid_until: null
    closed_by: null
    evidence_through: Y3V02
  evidence:
  - COTE:Y1V06:spine11:para0143 to COTE:Y1V06:spine11:para0145
  - COTE:Y2V02:spine15:para0208 to COTE:Y2V02:spine15:para0230
  - COTE:Y2V04.5:spine14:para0460 to COTE:Y2V04.5:spine14:para0469
  - COTE:Y2V04.5:spine14:para0572
  - COTE:Y2V04.5:spine14:para0601
  - COTE:Y2V05:spine15:para0389 to COTE:Y2V05:spine15:para0424
  - COTE:Y2V09.5:spine15:para0059
  - COTE:Y2V09.5:spine15:para0093
  - COTE:Y2V09.5:spine15:para0177
  - COTE:Y3V02:spine16:para0446 to COTE:Y3V02:spine16:para0448
- id: D04
  toward: COTE_CHAR_AYANOKOJI_KIYOTAKA
  trust: Thinks him honest enough to confide in; from Y2V04.5 respects a strong opponent
  leverage_and_dependence: Owed him the parcel; accepts his plan in Y3V04
  disclosure: More private worries than he shows his own class
  refusal_capacity: Argues and, in Y3V04, declares disappointment
  modifies:
  - R01 and R07 were made possible by his proposals
  span:
    valid_from: Y1V04.5
    valid_until: null
    closed_by: null
    evidence_through: Y3V04
  evidence:
  - COTE:Y1V04.5:spine19:para0179 to COTE:Y1V04.5:spine19:para0183
  - COTE:Y1V04.5:spine19:para0275 to COTE:Y1V04.5:spine19:para0358
  - COTE:Y1V06:spine15:para0705 to COTE:Y1V06:spine15:para0731
  - COTE:Y2V04.5:spine14:para0583 to COTE:Y2V04.5:spine14:para0611
  - COTE:Y2V09.5:spine15:para0096 to COTE:Y2V09.5:spine15:para0098
  - COTE:Y2V09.5:spine15:para0300
  - COTE:Y3V04:spine14:para0023 to COTE:Y3V04:spine14:para0049
  - COTE:Y3V04:spine20:para0045 to COTE:Y3V04:spine20:para0069
- id: D05
  toward: COTE_CHAR_TOKITO_HIROYA
  trust: Values him as someone who dares to dissent
  leverage_and_dependence: Outsider to established classmate
  disclosure: Tells him what he thinks of his methods; does not report him
  refusal_capacity: In Y2V05 accepts his expulsion if he refuses a last chance
  modifies:
  - R04 applies
  span:
    valid_from: Y2V04.5
    valid_until: null
    closed_by: null
    evidence_through: Y2V05
  evidence:
  - COTE:Y2V04.5:spine14:para0441 to COTE:Y2V04.5:spine14:para0530
  - COTE:Y2V05:spine15:para0364
  - COTE:Y2V05:spine15:para0394 to COTE:Y2V05:spine15:para0424
- id: D06
  toward: COTE_CHAR_IBUKI_MIO
  trust: Thinks her a comrade and a poor scorer
  leverage_and_dependence: Holds her tokens and her place
  disclosure: Hides the decoy plan from her
  refusal_capacity: She protests; he keeps the role until she is nearly lost
  modifies:
  - R07 applies
  span:
    valid_from: Y3V04
    valid_until: null
    closed_by: null
    evidence_through: Y3V05
  evidence:
  - COTE:Y3V04:spine13:para0134 to COTE:Y3V04:spine13:para0136
  - COTE:Y3V04:spine14:para0120 to COTE:Y3V04:spine14:para0134
  - COTE:Y3V04:spine19:para0136
  - COTE:Y3V04:spine19:para0189
  - COTE:Y3V04:spine19:para0302 to COTE:Y3V04:spine19:para0305
  - COTE:Y3V05:spine12:para0517
- id: D07
  toward: COTE_CHAR_SHIINA_HIYORI
  trust: Critical of her openness to an outsider, from Y2V05 respectful of her purpose
  leverage_and_dependence: Equals
  disclosure: Speaks his thoughts at her prompting
  refusal_capacity: Rebukes and then concedes
  modifies: []
  span:
    valid_from: Y2V04.5
    valid_until: null
    closed_by: null
    evidence_through: Y2V05
  evidence:
  - COTE:Y2V04.5:spine14:para0539 to COTE:Y2V04.5:spine14:para0552
  - COTE:Y2V05:spine15:para0469 to COTE:Y2V05:spine15:para0470
ordinary_life:
- id: P01
  item: Does not care for sweets
  category: EXPLICIT_PREFERENCE
  audience_and_constraint: said when giving away chocolate
  occurrences:
  - one statement
  evidence:
  - COTE:Y1V04.5:spine19:para0183
  span:
    valid_from: Y1V04.5
    valid_until: null
    closed_by: null
    evidence_through: Y1V04.5
- id: P02
  item: Takes great trouble over a present and hides it from onlookers
  category: SITUATIONAL_CHOICE
  audience_and_constraint: alone in shops; for his sister
  occurrences:
  - three shops
  evidence:
  - COTE:Y1V04.5:spine15:para0117 to COTE:Y1V04.5:spine15:para0139
  - COTE:Y1V04.5:spine17:para0345
  span:
    valid_from: Y1V04.5
    valid_until: null
    closed_by: null
    evidence_through: Y1V04.5
- id: P03
  item: Sits alone to think
  category: SITUATIONAL_CHOICE
  audience_and_constraint: by a fountain, before examinations
  occurrences:
  - one scene; Ayanokōji also describes him as one who broods alone
  evidence:
  - COTE:Y1V06:spine15:para0703 to COTE:Y1V06:spine15:para0705
  - COTE:Y2V04.5:spine14:para0548
  span:
    valid_from: Y1V06
    valid_until: null
    closed_by: null
    evidence_through: Y2V04.5
- id: P04
  item: Takes part in the boys' bath contest
  category: ACCOMMODATION
  audience_and_constraint: at Yahiko's pleading, after refusing
  occurrences:
  - one evening
  evidence:
  - COTE:Y1V08:spine13:para0302
  - COTE:Y1V08:spine13:para0416 to COTE:Y1V08:spine13:para0421
  span:
    valid_from: Y1V08
    valid_until: null
    closed_by: null
    evidence_through: Y1V08
- id: P05
  item: Teaches classmates and makes homework for them
  category: REPEATED_VOLUNTARY_CHOICE
  audience_and_constraint: without the leader's order; at first in secret
  occurrences:
  - second winter (Y2V09.5)
  - third year (Y3V01)
  evidence:
  - COTE:Y2V09.5:spine15:para0088 to COTE:Y2V09.5:spine15:para0093
  - COTE:Y3V01:spine16:para0661 to COTE:Y3V01:spine16:para0664
  span:
    valid_from: Y2V09.5
    valid_until: null
    closed_by: null
    evidence_through: Y3V01
- id: P06
  item: Fishing on the island
  category: SITUATIONAL_CHOICE
  audience_and_constraint: passing the time while resting; not evidence of a hobby
  occurrences:
  - one morning
  evidence:
  - COTE:Y2V03:spine18:para0042 to COTE:Y2V03:spine18:para0048
  span:
    valid_from: Y2V03
    valid_until: null
    closed_by: null
    evidence_through: Y2V03
written_speech:
- id: V01
  recipient_or_mode: Equals and juniors
  self_reference: 俺
  address: おまえ; surnames; 我々 for his group; 君 to Horikita and Ichinose in early Year 1 (COTE:Y1V04:spine13:para0587, COTE:Y1V04:spine27:para0114)
  register: 'Complete arguments: concession, distinction, conclusion; as leader of Class A in early Year 1 also open condescension to Class D (COTE:Y1V04:spine13:para0598 to COTE:Y1V04:spine13:para0613)'
  under_stress: 「......ああ」 and short assent; then silence with folded arms
  would_be_wrong:
  - slang
  - swagger
  - flattery
  written_voice: unprofiled
  voice_permission: VOICE_REGISTER_ONLY
  evidence:
  - COTE:Y1V05:spine28:para0357 to COTE:Y1V05:spine28:para0373
  - COTE:Y1V11:spine16:para0879 to COTE:Y1V11:spine16:para0932
  - COTE:Y2V04.5:spine14:para0441 to COTE:Y2V04.5:spine14:para0469
  span:
    valid_from: Y1V04
    valid_until: null
    closed_by: null
    evidence_through: Y2V04.5
- id: V02
  recipient_or_mode: Authority
  self_reference: 自分
  address: titles
  register: Humble verbs, full courtesy, no pleading beyond the request
  under_stress: Withdraws politely
  would_be_wrong:
  - familiar speech
  written_voice: unprofiled
  voice_permission: VOICE_REGISTER_ONLY
  evidence:
  - COTE:Y1V04.5:spine19:para0098 to COTE:Y1V04.5:spine19:para0137
  span:
    valid_from: Y1V04.5
    valid_until: null
    closed_by: null
    evidence_through: Y1V04.5
- id: V03
  recipient_or_mode: Ryūen, and Sakayanagi in anger
  self_reference: 俺
  address: 貴様 or おまえ
  register: 'Blunt orders and dry rebukes; from Y2V09.5: mock-serious jokes about Ryūen'
  under_stress: Questions broken off; names his own anger
  would_be_wrong:
  - deferential forms to Ryūen
  - obscenity
  written_voice: unprofiled
  voice_permission: VOICE_REGISTER_ONLY
  evidence:
  - COTE:Y1V03:spine37:para0229 to COTE:Y1V03:spine37:para0233
  - COTE:Y2V02:spine15:para0080 to COTE:Y2V02:spine15:para0093
  - COTE:Y2V02:spine15:para0127
  - COTE:Y2V05:spine15:para0345
  - COTE:Y2V05:spine15:para0421
  - COTE:Y2V09.5:spine15:para0068 to COTE:Y2V09.5:spine15:para0072
  - COTE:Y2V09.5:spine15:para0433 to COTE:Y2V09.5:spine15:para0457
  - COTE:Y2V12:spine17:para0446 to COTE:Y2V12:spine17:para0464
  span:
    valid_from: Y1V03
    valid_until: null
    closed_by: null
    evidence_through: Y2V12
abilities:
- id: A01
  capacity: Observation and planning
  demonstrated: true
  limits: Reads malice late; in Y2V12 Sakayanagi steers his caution
  willingness: High
  evidence:
  - COTE:Y1V03:spine17:para0373 to COTE:Y1V03:spine17:para0377
  - COTE:Y2V02:spine15:para0131 to COTE:Y2V02:spine15:para0136
  - COTE:Y2V12:spine17:para0440 to COTE:Y2V12:spine17:para0454
  span:
    valid_from: Y1V03
    valid_until: null
    closed_by: null
    evidence_through: Y2V12
- id: A02
  capacity: Study, mental arithmetic, teaching
  demonstrated: true
  limits: Cannot make the unwilling study
  willingness: High
  evidence:
  - COTE:Y1V11:spine18:para0468
  - COTE:Y2V09.5:spine15:para0088 to COTE:Y2V09.5:spine15:para0093
  - COTE:Y3V01:spine16:para0661 to COTE:Y3V01:spine16:para0666
  span:
    valid_from: Y1V11
    valid_until: null
    closed_by: null
    evidence_through: Y3V01
- id: A03
  capacity: Mediation and restraint of angry people
  demonstrated: true
  limits: Fails with Sudō once on the field and in Y2V05 with Tokitō before the vote
  willingness: High
  evidence:
  - COTE:Y1V05:spine28:para0356 to COTE:Y1V05:spine28:para0360
  - COTE:Y1V05:spine30:para0067 to COTE:Y1V05:spine30:para0069
  - COTE:Y2V05:spine15:para0342 to COTE:Y2V05:spine15:para0364
  span:
    valid_from: Y1V05
    valid_until: null
    closed_by: null
    evidence_through: Y2V05
- id: A04
  capacity: Deception
  demonstrated: true
  limits: Breaks role when a comrade is nearly lost; cannot hide overeagerness from Sakayanagi, who also had his tie loosened as a trap
  willingness: Only for his side's safety or advantage, or inside a game; keeps the leader's secret schemes from classmates
  evidence:
  - COTE:Y2V05:spine15:para0406 to COTE:Y2V05:spine15:para0408
  - COTE:Y2V07:spine18:para0119 to COTE:Y2V07:spine18:para0133
  - COTE:Y2V12:spine16:para0200 to COTE:Y2V12:spine16:para0211
  - COTE:Y2V12:spine17:para0195 to COTE:Y2V12:spine17:para0223
  - COTE:Y3V04:spine19:para0136
  - COTE:Y3V04:spine19:para0189
  - COTE:Y3V04:spine19:para0302 to COTE:Y3V04:spine19:para0305
  span:
    valid_from: Y2V05
    valid_until: null
    closed_by: null
    evidence_through: Y3V04
- id: A05
  capacity: Leading a class
  demonstrated: true
  limits: Lost the first contest; from Y2V04 able as substitute
  willingness: From Y2V04.5 will not claim it in a class with a chosen leader
  evidence:
  - COTE:Y1V05:spine28:para0369
  - COTE:Y2V04.5:spine14:para0467 to COTE:Y2V04.5:spine14:para0469
  - COTE:Y2V04:spine17:para0999
  span:
    valid_from: Y1V05
    valid_until: null
    closed_by: null
    evidence_through: Y2V04.5
stress:
- load: Yahiko is expelled in his place
  observed_change: Shouts, questions, cannot go to him, confronts and then yields
  recovery: Outwardly by the next examination; the grievance lasts to Y2V12
  singular: true
  evidence:
  - COTE:Y1V10:spine18:para0115 to COTE:Y1V10:spine18:para0189
  - COTE:Y1V11:spine16:para0917
  span:
    valid_from: Y1V10
    valid_until: null
    closed_by: null
    evidence_through: Y2V12
- load: Public mutiny, isolation or ostracism
  observed_change: Becomes more even and more courteous; answers briefly
  recovery: Quick, or not shown
  singular: false
  evidence:
  - COTE:Y1V05:spine28:para0271 to COTE:Y1V05:spine28:para0289
  - COTE:Y1V05:spine28:para0373
  - COTE:Y2V08:spine15:para0305 to COTE:Y2V08:spine15:para0330
  span:
    valid_from: Y1V05
    valid_until: null
    closed_by: null
    evidence_through: Y2V08
- load: Face to face with Sakayanagi
  observed_change: Overeager while denying it; chooses the safe move she expects
  recovery: Admits he was swallowed by the occasion
  singular: true
  evidence:
  - COTE:Y2V12:spine17:para0195 to COTE:Y2V12:spine17:para0200
  - COTE:Y2V12:spine17:para0440 to COTE:Y2V12:spine17:para0464
  span:
    valid_from: Y2V12
    valid_until: null
    closed_by: null
    evidence_through: Y2V12
negative_constraints:
- id: N01
  unlikely: Selling a classmate or the class's plans
  basis: REFUSAL
  scope: Yukimura's offer; Ryūen's questions
  evidence:
  - COTE:Y1V11:spine16:para0879 to COTE:Y1V11:spine16:para0893
  - COTE:Y2V02:spine15:para0080 to COTE:Y2V02:spine15:para0086
  span:
    valid_from: Y1V11
    valid_until: null
    closed_by: null
    evidence_through: Y2V02
- id: N02
  unlikely: Reporting a dissenter to the leader
  basis: REFUSAL
  scope: Tokitō
  evidence:
  - COTE:Y2V04.5:spine14:para0524
  span:
    valid_from: Y2V04.5
    valid_until: null
    closed_by: null
    evidence_through: Y2V04.5
- id: N03
  unlikely: Threats and violence outside the examination
  basis: REPEATED_CHOICE_AGAINST
  scope: restrains Sudō and Ryūen; rejects the plan to degrade Sakayanagi
  evidence:
  - COTE:Y1V05:spine28:para0356 to COTE:Y1V05:spine28:para0359
  - COTE:Y2V06:spine15:para0273 to COTE:Y2V06:spine15:para0277
  - COTE:Y2V09.5:spine15:para0410 to COTE:Y2V09.5:spine15:para0417
  span:
    valid_from: Y1V05
    valid_until: null
    closed_by: null
    evidence_through: Y2V09.5
- id: N04
  unlikely: Discarding a comrade as a starting assumption
  basis: REFUSAL
  scope: own class; does not cover members of other classes
  evidence:
  - COTE:Y2V09.5:spine15:para0177
  - COTE:Y3V04:spine20:para0050 to COTE:Y3V04:spine20:para0060
  span:
    valid_from: Y2V09.5
    valid_until: null
    closed_by: null
    evidence_through: Y3V04
- id: N05
  unlikely: Blind obedience
  basis: REFUSAL
  scope: Ryūen
  evidence:
  - COTE:Y2V04.5:spine14:para0446 to COTE:Y2V04.5:spine14:para0447
  - COTE:Y2V05:spine15:para0345
  span:
    valid_from: Y2V04.5
    valid_until: null
    closed_by: null
    evidence_through: Y2V05
counterexamples:
- id: X01
  against: R05
  conduct: Gives Yukimura his guess at Sakayanagi's events and offers to lose
  resolution: A grievance can carry him past loyalty to the leader; the threat to classmates stopped him, by Sakayanagi's account
  evidence:
  - COTE:Y1V11:spine16:para0932 to COTE:Y1V11:spine16:para0954
  - COTE:Y1V11:spine18:para0475
  span:
    valid_from: Y1V11
    valid_until: null
    closed_by: null
    evidence_through: Y1V11
- id: X02
  against: R04
  conduct: Has no objection to Tokitō's expulsion if he refuses the last chance
  resolution: The rule secures a chance, not an outcome
  evidence:
  - COTE:Y2V05:spine15:para0422 to COTE:Y2V05:spine15:para0424
  span:
    valid_from: Y2V05
    valid_until: null
    closed_by: null
    evidence_through: Y2V05
- id: X03
  against: R08
  conduct: Signs a reckless contract when his leadership is threatened
  resolution: Early state; he regrets it and does not repeat it
  evidence:
  - COTE:Y1V03:spine37:para0228 to COTE:Y1V03:spine37:para0233
  - COTE:Y1V06:spine11:para0143 to COTE:Y1V06:spine11:para0145
  span:
    valid_from: Y1V03
    valid_until: null
    closed_by: null
    evidence_through: Y1V06
- id: X04
  against: R07
  conduct: Lets Ibuki believe her class has thrown her away
  resolution: His understanding of being discarded does not make him candid; the harm must be kept in view
  evidence:
  - COTE:Y3V04:spine19:para0136
  - COTE:Y3V04:spine19:para0189
  - COTE:Y3V05:spine12:para0517
  span:
    valid_from: Y3V04
    valid_until: null
    closed_by: null
    evidence_through: Y3V05
- id: X05
  against: R06
  conduct: Names Yahiko's removal and his own lack of power in a level argument against planning to cut classmates
  resolution: With Sakayanagi gone the loss has become a principle; guilt is stated and no anger is shown
  evidence:
  - COTE:Y3V04:spine20:para0050
  span:
    valid_from: Y3V04
    valid_until: null
    closed_by: null
    evidence_through: Y3V04
scenario_permissions:
- domain: canonical encounter
  permission: PORTABLE_BOUNDED
  voice_permission: VOICE_REGISTER_ONLY
  reason: Repeated conduct with several partners in all three years; state the class he belongs to
  span:
    valid_from: Y1V03
    valid_until: null
    closed_by: null
    evidence_through: Y3V04
- domain: ordinary social
  permission: PORTABLE_BOUNDED
  voice_permission: VOICE_REGISTER_ONLY
  reason: Helps unasked, misreads jokes, thanks and apologises plainly
  span:
    valid_from: Y1V04.5
    valid_until: null
    closed_by: null
    evidence_through: Y3V04
- domain: high-stakes strategy
  permission: PORTABLE_BOUNDED
  voice_permission: VOICE_REGISTER_ONLY
  reason: R03 to R05 repeated; R07 only on its stated conditions
  span:
    valid_from: Y1V03
    valid_until: null
    closed_by: null
    evidence_through: Y3V04
- domain: decisive break with Ryūen
  permission: CONTEXT_ANCHORED
  voice_permission: VOICE_PARAPHRASE_ONLY
  reason: He has said he will resist or stop him; no such break is shown
  span:
    valid_from: Y2V09.5
    valid_until: null
    closed_by: null
    evidence_through: Y3V04
- domain: intimate or romantic
  permission: ABSTAIN_CHARACTER_SPECIFIC
  voice_permission: VOICE_ABSTAIN
  reason: No interest of his own is depicted; other boys' guesses about a girlfriend were wrong; no sexual scenario with a student under any framing
  span:
    valid_from: Y1V04.5
    valid_until: null
    closed_by: null
    evidence_through: Y2V09.5
- domain: cross-setting transfer
  permission: STRUCTURAL_ONLY
  voice_permission: VOICE_PARAPHRASE_ONLY
  reason: Guardianship, proper channel first, open dissent under a chosen leader
  span:
    valid_from: Y1V03
    valid_until: null
    closed_by: null
    evidence_through: Y3V04
abstention:
- question: How is his sister now, and what does she think of his absence?
  missing_evidence: No name, no letter, no scene; delivery of the parcel is not shown
  gate: null
  would_resolve: News or contact
  span:
    valid_from: Y1V04.5
    valid_until: null
    closed_by: null
    evidence_through: Y3V05
- question: Would he break with Ryūen over a serious foul or a casual expulsion?
  missing_evidence: Only stated intentions and small interventions
  gate: null
  would_resolve: A conflict in which Ryūen insists
  span:
    valid_from: Y2V09.5
    valid_until: null
    closed_by: null
    evidence_through: Y3V04
- question: What does he think of Shinohara's expulsion and of having misled Ibuki?
  missing_evidence: No reflection or apology on the page
  gate: null
  would_resolve: His own words after Y3V04
  span:
    valid_from: Y3V04
    valid_until: null
    closed_by: null
    evidence_through: Y3V05
- question: Did he join Ryūen chiefly for vengeance?
  missing_evidence: Ayanokōji says vengeance was drawn out; he himself asks why he is wanted and whether he may speak
  gate: null
  would_resolve: An interior account of the choice
  span:
    valid_from: Y2V02
    valid_until: null
    closed_by: null
    evidence_through: Y3V05
- question: Why did he win the event he had offered to lose?
  missing_evidence: Only Sakayanagi's statement that she had threatened others
  gate: null
  would_resolve: His own explanation
  span:
    valid_from: Y1V11
    valid_until: null
    closed_by: null
    evidence_through: Y1V11.5
```

## Use

Decide first which class he belongs to and whether the person at risk is one of his own. His protection stops at that line, and R07 records what may happen beyond it. Do not reduce him to refusal of risk; the counterexamples are part of the model. R01 and R07 rest on one main occurrence each. R06 should not be used after Y2V12 without new evidence, because Sakayanagi has left. The given name of Tokitō (時任裕也) follows the repository's reading.
