---
title: "Utomiya Riku: reconstruction model through Year 3 Volume 5"
series: "Classroom of the Elite / ようこそ実力至上主義の教室へ"
artifact_type: character_reconstruction_model
status: active_provisional
authority_state: accepted_at_boundary_Y3V05
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
character_id: COTE_CHAR_UTOMIYA_RIKU
source_boundary: Y3V05
model_version: '1.0'
basis_commit: 7e748fb0688baec7d2b4a1b2f84ee46babbae1cb
calibration: NOT_CALIBRATED_BEYOND_Y2SL
validation_status: "Reviewed against the source by a non-author; sealed probe results and limits in COTE_CHARACTER_VALIDATION_RECORD.md"
do_not_use_as_literary_evidence: true
created_at: '2026-12-22'
---

# Utomiya Riku: operational model

Utomiya Riku is in the third class of the year below Ayanokōji Kiyotaka, usually beside Tsubaki Sakurako. The model turns on one conflict: he keeps out of what is not his affair, and he cannot leave a person he feels answerable for.

It is a small model from about a dozen scenes. The motive for his secret work with Yagami Takuya is supplied by Yagami and Amasawa Ichika; his acts fit it, but he never states it. He should not be written as simply honest, nor as Tsubaki's instrument.

```yaml
identity:
  character_id: COTE_CHAR_UTOMIYA_RIKU
  names:
    ja: 宇都宮陸
    romanized: Utomiya Riku
    aliases:
      - 宇都宮
      - 宇都宮くん
      - 陸
  registry_entity_id: null
  monograph: "../../05 Character Monographs/COTE_CHAR_MONOGRAPH_UTOMIYA_RIKU_THROUGH_Y3V05.md"
source_boundary:
  admitted_through: Y3V05
  excluded:
    - 'Y1FF and Y2SL guidebooks: not in the text set and not used'
    - The surname is read うとみや in the source; older notes that spell it otherwise mean the same person
  inspection_lanes:
    - TEXT
  interior_access: Brief third-person access in Y2V02 spine14, Y2V04 spine17 and Y3V05 spine14; otherwise outside only, chiefly Ayanokōji Kiyotaka. Illustrations known only from the project image audit.
  analyst_exposure: Y3V05
envelope:
  behavioral_breadth: narrow_diagnostic
  temporal_continuity: present
  relationship_coverage: specific_deep
  motive_access: strongly_inferred
  ordinary_life: trace
  stress: present
  written_voice: unprofiled
  negative_constraints: some
states:
  - id: S-Y2
    selector: '@Y2'
    polity: First-year Class C of Year 2; no registered POLITY id
    role: Reluctant spokesman; Tsubaki's partner; from Y2V04 secret contact of Yagami
    self_conception: Not a leader; good only for fighting, he says
    dominant_tensions:
      - Respect for Tsubaki's decision against refusal to lose another classmate
      - Keeping to the proper line against getting it done
    changes_from_prior:
      - what: Moves from accepting Tsubaki's departure (Y2V01) to preventing it (from Y2V04)
        change_cause: RELATIONSHIP
        evidence:
          - COTE:Y2V04:spine17:para0388 to COTE:Y2V04:spine17:para0392
          - COTE:Y2V04:spine17:para1113 to COTE:Y2V04:spine17:para1116
          - COTE:Y2V07:spine18:para0298
    span:
      valid_from: Y2V01
      valid_until: Y2V12.5
      closed_by: Y3V01
      evidence_through: Y2V11
  - id: S-Y3V04
    selector: '@Y3V04'
    polity: Second-year Class C
    role: Tsubaki's companion; in Y3V02 has brought a new first-year to the gym
    self_conception: UNKNOWN
    dominant_tensions:
      - 'LIMITATION: two passing scenes'
    changes_from_prior: []
    span:
      valid_from: Y3V01
      valid_until: Y3V04
      closed_by: Y3V05
      evidence_through: Y3V02
  - id: S-Y3V05
    selector: '@Y3V05'
    polity: Second-year Class C; one of the "representatives" of an unnamed school
    role: Unwilling listener to Nanase; guardian of Kuze
    self_conception: Someone here to live as an ordinary student
    dominant_tensions:
      - The duty not to stand out against not leaving Kuze alone
    changes_from_prior:
      - what: Origin at a school that sends one pupil a year
        change_cause: REVEALED_NOT_NEW
        evidence:
          - COTE:Y3V05:spine14:para0241 to COTE:Y3V05:spine14:para0271
      - what: Says openly why he stays
        change_cause: RELATIONSHIP_SPECIFIC_EXPRESSION
        evidence:
          - COTE:Y3V05:spine14:para0302 to COTE:Y3V05:spine14:para0310
    span:
      valid_from: Y3V05
      valid_until: null
      closed_by: null
      evidence_through: Y3V05
history:
  - id: H01
    event: Comes from a school that sends one representative a year; Shiraishi before him, Kuze after
    occurred: before Y2V01
    disclosed: Y3V05
    known_to_character: knows; hides it from Tsubaki
    evidence:
      - COTE:Y3V05:spine14:para0241 to COTE:Y3V05:spine14:para0271
    span:
      valid_from: Y2V01
      valid_until: null
      closed_by: null
      evidence_through: Y3V05
  - id: H02
    event: Is persuaded by Tsubaki to join the bounty on Kiyotaka
    occurred: Y2V01
    disclosed: Y2V02, Y2V04
    known_to_character: knows
    evidence:
      - COTE:Y2V04:spine17:para0385 to COTE:Y2V04:spine17:para0397
    span:
      valid_from: Y2V01
      valid_until: null
      closed_by: null
      evidence_through: Y2V04
  - id: H03
    event: Hatano is expelled; he blames Hōsen
    occurred: before Y2V02 spine14
    disclosed: Y2V02
    known_to_character: wrong about the culprit until told of Yagami, by Y2V07
    evidence:
      - COTE:Y2V02:spine14:para0022 to COTE:Y2V02:spine14:para0031
      - COTE:Y2V02:spine14:para0098 to COTE:Y2V02:spine14:para0102
      - COTE:Y2V07:spine18:para0295
    span:
      valid_from: Y2V02
      valid_until: null
      closed_by: null
      evidence_through: Y2V07
  - id: H04
    event: For Tsubaki, seizes Yagami from behind, chokes him and threatens him with retirement until he tells Kushida's past
    occurred: Y2V03
    disclosed: Y2V03
    known_to_character: knows
    evidence:
      - COTE:Y2V03:spine19:para0143 to COTE:Y2V03:spine19:para0163
    span:
      valid_from: Y2V03
      valid_until: null
      closed_by: null
      evidence_through: Y2V03
  - id: H05
    event: Works secretly with Yagami so that Tsubaki's plan fails
    occurred: Y2V04
    disclosed: Y2V04, explained in Y2V04.5
    known_to_character: knows; Tsubaki is not shown to know
    evidence:
      - COTE:Y2V04:spine17:para1112 to COTE:Y2V04:spine17:para1117
      - COTE:Y2V04.5:spine16:para0708 to COTE:Y2V04.5:spine16:para0709
    span:
      valid_from: Y2V04
      valid_until: null
      closed_by: null
      evidence_through: Y2V04.5
  - id: H06
    event: Helps against Yagami; asks Tsubaki not to leave
    occurred: Y2V07
    disclosed: Y2V07
    known_to_character: knows
    evidence:
      - COTE:Y2V07:spine18:para0258 to COTE:Y2V07:spine18:para0303
    span:
      valid_from: Y2V07
      valid_until: null
      closed_by: null
      evidence_through: Y2V07
  - id: H07
    event: Steps in for Tokitō against Ryūen
    occurred: Y2V11
    disclosed: Y2V11
    known_to_character: knows
    evidence:
      - COTE:Y2V11:spine16:para0303 to COTE:Y2V11:spine16:para0349
    span:
      valid_from: Y2V11
      valid_until: null
      closed_by: null
      evidence_through: Y2V11
motives:
  - id: M01
    motive: Not lose another person he is answerable for
    protected_interest: Tsubaki, classmates; from Y3V05 Kuze
    basis: ENACTED
    yields_to:
      - His word not to ask, but only outwardly
    evidence:
      - COTE:Y2V02:spine14:para0583
      - COTE:Y2V04:spine17:para1104 to COTE:Y2V04:spine17:para1116
      - COTE:Y2V07:spine18:para0298
      - COTE:Y3V05:spine14:para0299 to COTE:Y3V05:spine14:para0304
    span:
      valid_from: Y2V02
      valid_until: null
      closed_by: null
      evidence_through: Y3V05
  - id: M02
    motive: Do things in the proper way
    protected_interest: A line he can stand by
    basis: SELF_REPORT
    yields_to:
      - M01
      - Tsubaki's wishes; the phrase about 筋 in Y2V04 also hides that she is behind the talk
    evidence:
      - COTE:Y2V04:spine17:para0080 to COTE:Y2V04:spine17:para0109
      - COTE:Y2V02:spine14:para0093 to COTE:Y2V02:spine14:para0095
      - COTE:Y2V11:spine16:para0319
    span:
      valid_from: Y2V02
      valid_until: null
      closed_by: null
      evidence_through: Y2V11
  - id: M03
    motive: Live as an ordinary student and not stand out
    protected_interest: His standing as a representative (disclosed in Y3V05)
    basis: SELF_REPORT
    yields_to:
      - M01
    evidence:
      - COTE:Y3V05:spine14:para0271 to COTE:Y3V05:spine14:para0277
    span:
      valid_from: Y2V01
      valid_until: null
      closed_by: null
      evidence_through: Y3V05
  - id: M04
    motive: Settle accounts for Hatano
    protected_interest: A lost friend and the class
    basis: SELF_REPORT
    yields_to:
      - Prevention of further losses
    evidence:
      - COTE:Y2V02:spine14:para0098 to COTE:Y2V02:spine14:para0102
      - COTE:Y2V02:spine14:para0580 to COTE:Y2V02:spine14:para0583
      - COTE:Y2V07:spine18:para0298
    span:
      valid_from: Y2V02
      valid_until: Y2V07
      closed_by: Y2V07
      evidence_through: Y2V07
rules:
  - id: R01
    revises: null
    trigger: Someone within his care is hurt or cornered in front of him
    appraisal: This cannot be let pass
    competing_priorities:
      - not standing out
      - the person
    winning_priority: The person
    response_family:
      - steps between
      - takes hold of the aggressor's arm
      - offers to fight on condition that it ends
    excludes:
      - looking on
      - going for help first
    counterconditions:
      - 'The injured one says it was nothing: he still objects'
      - The danger is only to himself
    alternatives:
      - Dislike of the aggressor
      - Practical interest of the group
    characteristic_error: Widens a quarrel that might have ended
    relationship_scope: general
    mode: ACUTE_STRESS
    support_class: DEMONSTRATED
    maturity: CANDIDATE_POLICY
    epistemic_status: ANALYTICAL_INFERENCE
    occurrences:
      - Y2V02 Takahashi
      - Y2V11 Tokitō
    evidence:
      - COTE:Y2V02:spine14:para0076 to COTE:Y2V02:spine14:para0095
      - COTE:Y2V11:spine16:para0311 to COTE:Y2V11:spine16:para0331
    counterevidence:
      - COTE:Y3V02:spine14:para0183 to COTE:Y3V02:spine14:para0184
    disconfirmed_by: He watches such a scene without acting though able
    span:
      valid_from: Y2V02
      valid_until: null
      closed_by: null
      evidence_through: Y3V02
    tests: []
  - id: R02
    revises: null
    trigger: He is asked to join an affair that does not concern his people
    appraisal: Not ours
    competing_priorities:
      - curiosity
      - quiet
    winning_priority: Quiet
    response_family:
      - denies knowledge
      - says plainly that the talk is over
      - warns others off
    excludes:
      - eager questions
      - joining for reward alone
    counterconditions:
      - 'A person he guards is going in: R03'
    alternatives:
      - Fear of exposure
      - Orders of his former school (disclosed in Y3V05)
    characteristic_error: Says more than needed while refusing
    relationship_scope: general
    mode: MIXED
    support_class: STRONG_GENERALIZATION
    maturity: CANDIDATE_POLICY
    epistemic_status: ANALYTICAL_INFERENCE
    occurrences:
      - Y2V01 first response to the bounty, reported
      - Y3V05 Nanase
    evidence:
      - COTE:Y2V04:spine17:para0388
      - COTE:Y3V05:spine14:para0245 to COTE:Y3V05:spine14:para0277
    counterevidence:
      - COTE:Y2V04:spine17:para0389 to COTE:Y2V04:spine17:para0391
    disconfirmed_by: He takes up a stranger's cause out of interest
    span:
      valid_from: Y2V01
      valid_until: null
      closed_by: null
      evidence_through: Y3V05
    tests: []
  - id: R03
    revises: null
    trigger: A person he guards insists on a dangerous plan
    appraisal: I can neither forbid it nor leave it
    competing_priorities:
      - their choice
      - their safety
    winning_priority: Their safety
    response_family:
      - asks or objects once or twice
      - stays close
      - works around the plan
      - sets a narrow limit to his own part
    excludes:
      - walking away
      - breaking off the friendship
    counterconditions:
      - He has not yet lost anyone (April of Year 2)
      - The danger is slight
    alternatives:
      - Obedience to Tsubaki
      - Yagami's manipulation
    characteristic_error: Overrides the person in secret and seeks help from the wrong ally
    relationship_scope: general
    mode: MIXED
    support_class: STRONG_GENERALIZATION
    maturity: CANDIDATE_POLICY
    epistemic_status: ANALYTICAL_INFERENCE
    occurrences:
      - Y2V04 Tsubaki
      - Y3V05 Kuze
    evidence:
      - COTE:Y2V04:spine17:para0384 to COTE:Y2V04:spine17:para0411
      - COTE:Y2V04:spine17:para1099 to COTE:Y2V04:spine17:para1117
      - COTE:Y2V04.5:spine16:para0708 to COTE:Y2V04.5:spine16:para0709
      - COTE:Y3V05:spine14:para0289 to COTE:Y3V05:spine14:para0310
    counterevidence:
      - COTE:Y2V04:spine17:para0391 to COTE:Y2V04:spine17:para0392
    disconfirmed_by: He leaves such a person to it
    span:
      valid_from: Y2V04
      valid_until: null
      closed_by: null
      evidence_through: Y3V05
    tests: []
  - id: R04
    revises: null
    trigger: Someone he trusts or fears touches a secret
    appraisal: Give little and end the subject
    competing_priorities:
      - honesty
      - the secret
    winning_priority: The secret
    response_family:
      - self-belittling answer
      - appeal to mutual privacy
      - '"何の話だ"'
      - asks where it was heard
      - a prepared cover story with practical reasons (COTE:Y2V01:spine15:para0787 to COTE:Y2V01:spine15:para0835, COTE:Y2V04:spine17:para1104)
    excludes:
      - a fluent answer to a question he has not prepared for
      - anger at the question
    counterconditions:
      - 'The other proves to know: he concedes and bargains'
    alternatives:
      - Modesty
      - Shame
    characteristic_error: Hesitation gives him away
    relationship_scope: general
    mode: MIXED
    support_class: DEMONSTRATED
    maturity: CANDIDATE_POLICY
    epistemic_status: ANALYTICAL_INFERENCE
    occurrences:
      - Y2V04 Tsubaki, twice
      - Y3V05 Nanase
    evidence:
      - COTE:Y2V04:spine17:para0407 to COTE:Y2V04:spine17:para0411
      - COTE:Y2V04:spine17:para1105 to COTE:Y2V04:spine17:para1108
      - COTE:Y3V05:spine14:para0242 to COTE:Y3V05:spine14:para0260
    counterevidence:
      - COTE:Y2V01:spine15:para0831
      - COTE:Y2V02:spine14:para0618 to COTE:Y2V02:spine14:para0625
    disconfirmed_by: He volunteers the secret, or is shown to have lied smoothly; his ready assurance in Y2V02 that the bounty was given up may already be such a lie
    span:
      valid_from: Y2V01
      valid_until: null
      closed_by: null
      evidence_through: Y3V05
    tests: []
  - id: R05
    revises: null
    trigger: Force is useful to those he serves but the target has done nothing to him
    appraisal: Regrettable and necessary
    competing_priorities:
      - decency
      - the plan
    winning_priority: The plan
    response_family:
      - says he is sorry and does it (Yagami)
      - threatens, then tightens the hold until the other gives in (Yagami)
      - bars the way and strikes first (Kitō)
      - stops when the aim is reached
    excludes:
      - enjoyment
    counterconditions:
      - He is asked to harm a friend
    alternatives:
      - Hidden distrust of the target
      - Against Kitō, protection of Tsubaki or of his secret understanding with Yagami
    characteristic_error: Treats regret as sufficient excuse for coercion
    relationship_scope: general
    mode: STRATEGIC_DOMINANT
    support_class: STRONG_GENERALIZATION
    maturity: CANDIDATE_POLICY
    epistemic_status: ANALYTICAL_INFERENCE
    occurrences:
      - Y2V03 Yagami
      - Y2V04 Kitō
    evidence:
      - COTE:Y2V03:spine19:para0143 to COTE:Y2V03:spine19:para0163
      - COTE:Y2V04:spine17:para1060 to COTE:Y2V04:spine17:para1081
      - COTE:Y2V04:spine17:para0398 to COTE:Y2V04:spine17:para0400
    counterevidence:
      - COTE:Y2V02:spine14:para0093 to COTE:Y2V02:spine14:para0095
    disconfirmed_by: He refuses Tsubaki such a service
    span:
      valid_from: Y2V03
      valid_until: null
      closed_by: null
      evidence_through: Y2V04
    tests: []
knowledge:
  - id: K01
    proposition: Hōsen had Hatano expelled
    state: believed, corrected by Y2V07
    route: inference from manner; corrected when Yagami was named
    from: UNKNOWN informant
    false_belief: true
    evidence:
      - COTE:Y2V02:spine14:para0098 to COTE:Y2V02:spine14:para0102
      - COTE:Y2V07:spine18:para0295
    span:
      valid_from: Y2V02
      valid_until: Y2V07
      closed_by: Y2V07
      evidence_through: Y2V07
  - id: K02
    proposition: Yagami is an ally for protecting Tsubaki
    state: believed
    route: approach by Yagami, not shown
    from: Yagami Takuya
    false_belief: true
    evidence:
      - COTE:Y2V04:spine17:para1113 to COTE:Y2V04:spine17:para1116
      - COTE:Y2V04.5:spine16:para0708 to COTE:Y2V04.5:spine16:para0709
    span:
      valid_from: Y2V04
      valid_until: Y2V07
      closed_by: Y2V07
      evidence_through: Y2V04.5
  - id: K03
    proposition: Identity of the caller whose call he passed to Kiyotaka
    state: UNKNOWN
    route: number withheld; Kiyotaka thinks it was hidden from Utomiya too
    from: none
    false_belief: false
    evidence:
      - COTE:Y2V07:spine18:para0258 to COTE:Y2V07:spine18:para0262
      - COTE:Y2V07:spine18:para0291 to COTE:Y2V07:spine18:para0292
      - COTE:Y3V05:spine14:para0170
    span:
      valid_from: Y2V07
      valid_until: null
      closed_by: null
      evidence_through: Y3V05
  - id: K04
    proposition: Kiyotaka is no ordinary student
    state: knows
    route: own dealings; stated in Y3V05
    from: own observation
    false_belief: false
    evidence:
      - COTE:Y3V05:spine14:para0223 to COTE:Y3V05:spine14:para0228
    span:
      valid_from: Y2V01
      valid_until: null
      closed_by: null
      evidence_through: Y3V05
  - id: K05
    proposition: Nanase means to have Ishigami expelled to protect Kiyotaka
    state: knows
    route: she tells him
    from: Nanase Tsubasa
    false_belief: false
    evidence:
      - COTE:Y3V05:spine14:para0237
    span:
      valid_from: Y3V05
      valid_until: null
      closed_by: null
      evidence_through: Y3V05
relationships:
  - id: D01
    toward: COTE_CHAR_TSUBAKI_SAKURAKO
    trust: High; follows her plans
    leverage_and_dependence: She directs; in Y2V04 he thwarts her once
    disclosure: Hides his origin (disclosed in Y3V05) and, from Y2V04, the contact with Yagami
    refusal_capacity: 'Y2V01: dislikes the bounty and proposes staying out, is persuaded, agrees not to ask her reasons and accepts that she will be expelled (COTE:Y2V04:spine17:para0388 to COTE:Y2V04:spine17:para0392); from Y2V04: weak in the open, real in secret; Y2V07: asks her openly not to leave'
    modifies:
      - R03
      - R04
    evidence:
      - COTE:Y2V04:spine17:para0257 to COTE:Y2V04:spine17:para0411
      - COTE:Y2V04:spine17:para1104 to COTE:Y2V04:spine17:para1117
      - COTE:Y2V07:spine18:para0298
      - COTE:Y3V01:spine20:para0043 to COTE:Y3V01:spine20:para0045
    span:
      valid_from: Y2V01
      valid_until: null
      closed_by: null
      evidence_through: Y3V05
  - id: D02
    toward: COTE_CHAR_KUZE_NAGI
    trust: Exasperated guardianship; first-name terms
    leverage_and_dependence: Cannot make her obey
    disclosure: Shared origin
    refusal_capacity: Weak
    modifies:
      - R03
    evidence:
      - COTE:Y3V05:spine14:para0181 to COTE:Y3V05:spine14:para0216
      - COTE:Y3V05:spine14:para0288 to COTE:Y3V05:spine14:para0310
    span:
      valid_from: Y3V05
      valid_until: null
      closed_by: null
      evidence_through: Y3V05
  - id: D03
    toward: COTE_CHAR_HOSEN_KAZUOMI
    trust: None
    leverage_and_dependence: Able to resist him physically
    disclosure: Open hostility
    refusal_capacity: Full
    modifies:
      - R01
    evidence:
      - COTE:Y2V02:spine14:para0076 to COTE:Y2V02:spine14:para0112
      - COTE:Y2V04:spine17:para0085 to COTE:Y2V04:spine17:para0100
      - COTE:Y2V11:spine16:para0311 to COTE:Y2V11:spine16:para0331
      - COTE:Y3V02:spine14:para0183 to COTE:Y3V02:spine14:para0184
    span:
      valid_from: Y2V02
      valid_until: null
      closed_by: null
      evidence_through: Y3V02
  - id: D04
    toward: COTE_CHAR_YAGAMI_TAKUYA
    trust: Says once that he does not dislike him; cooperates while openly suspecting him (COTE:Y2V04:spine17:para0287 to COTE:Y2V04:spine17:para0298); is deceived about Hatano (disclosed in Y2V04.5)
    leverage_and_dependence: Used through his wish to protect
    disclosure: Curt
    refusal_capacity: Uncertain
    modifies:
      - R05
    evidence:
      - COTE:Y2V02:spine14:para0031
      - COTE:Y2V03:spine19:para0146
      - COTE:Y2V04:spine17:para1113 to COTE:Y2V04:spine17:para1117
      - COTE:Y2V04.5:spine16:para0709
    span:
      valid_from: Y2V02
      valid_until: Y2V07
      closed_by: Y2V07
      evidence_through: Y2V04.5
  - id: D05
    toward: COTE_CHAR_AYANOKOJI_KIYOTAKA
    trust: Wary, incurious
    leverage_and_dependence: Has asked (Y2V02) and given (Y2V07) help against others
    disclosure: Partial
    refusal_capacity: Full
    modifies:
      - R04
    evidence:
      - COTE:Y2V01:spine15:para0831
      - COTE:Y2V02:spine14:para0557 to COTE:Y2V02:spine14:para0625
      - COTE:Y2V07:spine18:para0259 to COTE:Y2V07:spine18:para0303
      - COTE:Y3V02:spine18:para0092 to COTE:Y3V02:spine18:para0103
      - COTE:Y3V05:spine14:para0225 to COTE:Y3V05:spine14:para0228
    span:
      valid_from: Y2V01
      valid_until: null
      closed_by: null
      evidence_through: Y3V05
  - id: D06
    toward: COTE_CHAR_NANASE_TSUBASA
    trust: None yet; hears her out
    leverage_and_dependence: She knows his origin
    disclosure: Concedes what she knows
    refusal_capacity: Full; declines to act against Ishigami
    modifies:
      - R02
    evidence:
      - COTE:Y3V05:spine14:para0133 to COTE:Y3V05:spine14:para0312
    span:
      valid_from: Y3V05
      valid_until: null
      closed_by: null
      evidence_through: Y3V05
ordinary_life:
  - id: P01
    item: Staying out of the public eye
    category: REPEATED_VOLUNTARY_CHOICE
    audience_and_constraint: Partly required by being a representative (disclosed in Y3V05)
    occurrences: 2
    evidence:
      - COTE:Y2V02:spine14:para0016
      - COTE:Y3V05:spine14:para0271
    span:
      valid_from: Y2V02
      valid_until: null
      closed_by: null
      evidence_through: Y3V05
  - id: P02
    item: Visits to the gym
    category: SITUATIONAL_CHOICE
    audience_and_constraint: Apparently for a first-year girl he brought; not a stated taste
    occurrences: 1
    evidence:
      - COTE:Y3V02:spine18:para0092 to COTE:Y3V02:spine18:para0119
    span:
      valid_from: Y3V02
      valid_until: null
      closed_by: null
      evidence_through: Y3V02
  - id: P03
    item: Food, reading, music, leisure
    category: UNKNOWN
    audience_and_constraint: Never shown
    occurrences: 0
    evidence: []
    span:
      valid_from: Y2V01
      valid_until: null
      closed_by: null
      evidence_through: Y3V05
written_speech:
  - id: V01
    recipient_or_mode: Seniors
    self_reference: 俺
    address: Surname with 先輩
    register: です/ます, with plain endings corrected a beat late
    under_stress: Polite forms vanish
    would_be_wrong:
      - smooth, elegant courtesy
      - slang, except a crude word thrown back in anger (COTE:Y2V11:spine16:para0319)
      - mocking titles
    voice_coverage: unprofiled
    voice_permission: VOICE_PARAPHRASE_ONLY
    evidence:
      - COTE:Y2V01:spine15:para0787 to COTE:Y2V01:spine15:para0859
      - COTE:Y2V02:spine14:para0569 to COTE:Y2V02:spine14:para0625
      - COTE:Y2V07:spine18:para0302 to COTE:Y2V07:spine18:para0303
      - COTE:Y2V11:spine16:para0316 to COTE:Y2V11:spine16:para0323
      - COTE:Y3V02:spine18:para0094 to COTE:Y3V02:spine18:para0101
    span:
      valid_from: Y2V01
      valid_until: null
      closed_by: null
      evidence_through: Y3V02
  - id: V02
    recipient_or_mode: His year and juniors
    self_reference: 俺
    address: おまえ; 椿, 凪 (Y3V05); 貴様 to Hōsen in anger
    register: Blunt, short, earnest
    under_stress: Shorter, a threat stated as a condition
    would_be_wrong:
      - teasing
      - long self-explanation
      - pleasantries
    voice_coverage: unprofiled
    voice_permission: VOICE_PARAPHRASE_ONLY
    evidence:
      - COTE:Y2V02:spine14:para0078 to COTE:Y2V02:spine14:para0110
      - COTE:Y2V04:spine17:para0384 to COTE:Y2V04:spine17:para0410
      - COTE:Y3V05:spine14:para0181 to COTE:Y3V05:spine14:para0310
    span:
      valid_from: Y2V02
      valid_until: null
      closed_by: null
      evidence_through: Y3V05
abilities:
  - id: A01
    capacity: Fighting strength
    demonstrated: true
    shown_in: Stops Hōsen's arm (Y2V02), holds Yagami (Y2V03), strikes at Kitō and evades his grip (Y2V04); remembered by Hōsen (Y3V05)
    limits: Claim that he could beat Kiyotaka is untested; the clash with Kitō is not fought out
    willingness: For others, on condition, or first when someone must be kept away
    evidence:
      - COTE:Y2V04:spine17:para1060 to COTE:Y2V04:spine17:para1081
      - COTE:Y2V02:spine14:para0087 to COTE:Y2V02:spine14:para0089
      - COTE:Y2V03:spine19:para0143 to COTE:Y2V03:spine19:para0157
      - COTE:Y2V04:spine17:para0398
      - COTE:Y3V05:spine14:para0104
    span:
      valid_from: Y2V02
      valid_until: null
      closed_by: null
      evidence_through: Y3V05
  - id: A02
    capacity: Arguing a class's interest
    demonstrated: true
    shown_in: Council; contribution grade B
    limits: Gives way to a majority
    willingness: Reluctant
    evidence:
      - COTE:Y2V02:spine14:para0016 to COTE:Y2V02:spine14:para0017
      - COTE:Y2V02:spine14:para0132 to COTE:Y2V02:spine14:para0176
    span:
      valid_from: Y2V02
      valid_until: null
      closed_by: null
      evidence_through: Y2V02
  - id: A03
    capacity: Judging hidden enemies
    demonstrated: false
    shown_in: UNKNOWN
    limits: 'LIMITATION: wrong about Hōsen as culprit (Y2V02) and about Yagami as ally (Y2V04, disclosed in Y2V04.5)'
    willingness: Confident
    evidence:
      - COTE:Y2V02:spine14:para0098 to COTE:Y2V02:spine14:para0102
      - COTE:Y2V04.5:spine16:para0708 to COTE:Y2V04.5:spine16:para0709
    span:
      valid_from: Y2V02
      valid_until: null
      closed_by: null
      evidence_through: Y2V04.5
  - id: A04
    capacity: Concealment
    demonstrated: true
    shown_in: Blank face before Nanase (Y3V05)
    limits: Hesitates before Tsubaki (Y2V04)
    willingness: When his people or origin are at stake
    evidence:
      - COTE:Y2V01:spine15:para0787 to COTE:Y2V01:spine15:para0835
      - COTE:Y3V05:spine14:para0242 to COTE:Y3V05:spine14:para0253
      - COTE:Y2V04:spine17:para1105 to COTE:Y2V04:spine17:para1108
    span:
      valid_from: Y2V01
      valid_until: null
      closed_by: null
      evidence_through: Y3V05
stress:
  - id: T01
    load: Ryūen hurts a group member
    observed_change: Polite speech collapses; ready to fight
    recovery: At once composed enough to cover for all before third-years
    singular: false
    evidence:
      - COTE:Y2V11:spine16:para0316 to COTE:Y2V11:spine16:para0349
    span:
      valid_from: Y2V11
      valid_until: null
      closed_by: null
      evidence_through: Y2V11
  - id: T02
    load: Tsubaki asks whether the idea was his own
    observed_change: Silence, broken answer
    recovery: Ends the call and carries on
    singular: true
    evidence:
      - COTE:Y2V04:spine17:para1105 to COTE:Y2V04:spine17:para1112
    span:
      valid_from: Y2V04
      valid_until: null
      closed_by: null
      evidence_through: Y2V04
  - id: T03
    load: His former school is named
    observed_change: Expression goes blank
    recovery: Moves to bargaining and refusal
    singular: true
    evidence:
      - COTE:Y3V05:spine14:para0242 to COTE:Y3V05:spine14:para0273
    span:
      valid_from: Y3V05
      valid_until: null
      closed_by: null
      evidence_through: Y3V05
negative_constraints:
  - id: N01
    unlikely: Treating violence as a game
    basis: AVERSION
    scope: Hōsen
    evidence:
      - COTE:Y2V02:spine14:para0093 to COTE:Y2V02:spine14:para0095
    span:
      valid_from: Y2V02
      valid_until: null
      closed_by: null
      evidence_through: Y2V02
  - id: N02
    unlikely: Joining a move to expel Ishigami or act on Kiyotaka
    basis: REFUSAL
    scope: Nanase's request; he only agrees to listen
    evidence:
      - COTE:Y3V05:spine14:para0273
      - COTE:Y3V05:spine14:para0302 to COTE:Y3V05:spine14:para0310
    span:
      valid_from: Y3V05
      valid_until: null
      closed_by: null
      evidence_through: Y3V05
  - id: N03
    unlikely: Pressing a friend for reasons she withholds
    basis: REPEATED_CHOICE_AGAINST
    scope: Tsubaki
    evidence:
      - COTE:Y2V04:spine17:para0392 to COTE:Y2V04:spine17:para0397
      - COTE:Y3V01:spine20:para0044 to COTE:Y3V01:spine20:para0045
    span:
      valid_from: Y2V01
      valid_until: null
      closed_by: null
      evidence_through: Y3V01
counterexamples:
  - id: X01
    against: R03
    conduct: Accepts in April that Tsubaki will be expelled for the class
    resolution: Came before Hatano's loss and before he knew her well; this is inference
    evidence:
      - COTE:Y2V04:spine17:para0389 to COTE:Y2V04:spine17:para0392
    span:
      valid_from: Y2V01
      valid_until: null
      closed_by: null
      evidence_through: Y2V04
  - id: X04
    against: R03
    conduct: After Hatano's loss, hears that Tsubaki means to be expelled for the attack and says that he has no right to stop her
    resolution: Open consent and secret resistance; the second is known only from the call to Yagami days later
    evidence:
      - COTE:Y2V04:spine17:para0211 to COTE:Y2V04:spine17:para0221
    span:
      valid_from: Y2V04
      valid_until: null
      closed_by: null
      evidence_through: Y2V04
  - id: X02
    against: R04
    conduct: Corrects his own misleading phrase to Kiyotaka
    resolution: What does not touch the secret he puts right at once, with an apology and his practical reasons, so R04's hesitation does not apply; the larger thing he keeps. In the same talk he falters only where the cover story is tested
    evidence:
      - "COTE:Y2V01:spine15:para0813 to COTE:Y2V01:spine15:para0814"
      - "COTE:Y2V01:spine15:para0831 to COTE:Y2V01:spine15:para0835"
      - COTE:Y2V01:spine15:para0831 to COTE:Y2V01:spine15:para0837
    span:
      valid_from: Y2V01
      valid_until: null
      closed_by: null
      evidence_through: Y2V01
  - id: X03
    against: R02
    conduct: Asks Kiyotaka to help expel Hōsen
    resolution: Hatano made it his affair
    evidence:
      - COTE:Y2V02:spine14:para0557 to COTE:Y2V02:spine14:para0625
    span:
      valid_from: Y2V02
      valid_until: null
      closed_by: null
      evidence_through: Y2V02
scenario_permissions:
  - id: Q01
    domain: Canonical encounters with Tsubaki, Hōsen, Kuze
    permission: CONTEXT_ANCHORED
    voice_permission: VOICE_PARAPHRASE_ONLY
    reason: Few but full scenes; keep his secrets closed
    span:
      valid_from: Y3V05
      valid_until: null
      closed_by: null
      evidence_through: Y3V05
  - id: Q02
    domain: Ordinary social scene
    permission: STRUCTURAL_ONLY
    voice_permission: VOICE_REGISTER_ONLY
    reason: Tastes unknown
    span:
      valid_from: Y3V05
      valid_until: null
      closed_by: null
      evidence_through: Y3V05
  - id: Q03
    domain: High-stakes strategy
    permission: CONTEXT_ANCHORED
    voice_permission: VOICE_PARAPHRASE_ONLY
    reason: As protector or executor, not as planner of the whole
    span:
      valid_from: Y3V05
      valid_until: null
      closed_by: null
      evidence_through: Y3V05
  - id: Q04
    domain: Intimate or romantic scene
    permission: ABSTAIN_CHARACTER_SPECIFIC
    voice_permission: VOICE_ABSTAIN
    reason: Others joke; nothing depicted; no sexual scenarios
    span:
      valid_from: Y3V05
      valid_until: null
      closed_by: null
      evidence_through: Y3V05
  - id: Q05
    domain: Transfer to another setting
    permission: STRUCTURAL_ONLY
    voice_permission: VOICE_REGISTER_ONLY
    reason: R01 and R03 may travel; the purpose of his former school may not be invented
    span:
      valid_from: Y3V05
      valid_until: null
      closed_by: null
      evidence_through: Y3V05
abstention:
  - id: B01
    question: What is his former school and what are representatives for?
    missing_evidence: Nanase says that notable people are involved; he says only that representatives are to live as ordinary students and not stand out (M03). Who runs the school and why it sends them is not said
    gate: null
    would_resolve: An account by Shiraishi, Kuze or him
    span:
      valid_from: Y3V05
      valid_until: null
      closed_by: null
      evidence_through: Y3V05
  - id: B02
    question: How did he take the news about Yagami?
    missing_evidence: No reaction shown
    gate: null
    would_resolve: Any scene between learning it and Y2V07
    span:
      valid_from: Y2V07
      valid_until: null
      closed_by: null
      evidence_through: Y3V05
  - id: B03
    question: Does Tsubaki know that he thwarted her?
    missing_evidence: Only her silence after his stumble
    gate: null
    would_resolve: A conversation about the island
    span:
      valid_from: Y2V04
      valid_until: null
      closed_by: null
      evidence_through: Y3V05
  - id: B05
    question: Did he offer Kurachi money to feign an attack on Kiyotaka before the island exam?
    missing_evidence: Kurachi says so under pressure and Nanase believes him (COTE:Y2V04.5:spine15:para0503 to COTE:Y2V04.5:spine15:para0532); Yagami says that he himself sent Kurachi (COTE:Y2V04.5:spine16:para0679). Whether Utomiya was go-between or was only named is not said
    gate: null
    would_resolve: An account by Utomiya or Yagami of who approached Kurachi
    span:
      valid_from: Y2V04.5
      valid_until: null
      closed_by: null
      evidence_through: Y3V05
  - id: B04
    question: Which of Tsubaki and Kuze would he put first?
    missing_evidence: They are never in danger together
    gate: null
    would_resolve: A scene that sets them against each other
    span:
      valid_from: Y3V05
      valid_until: null
      closed_by: null
      evidence_through: Y3V05
```
