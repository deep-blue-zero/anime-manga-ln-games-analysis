---
title: "Hōsen Kazuomi: reconstruction model through Year 3 Volume 5"
series: "Classroom of the Elite / ようこそ実力至上主義の教室へ"
artifact_type: character_reconstruction_model
status: active_provisional
authority_state: accepted_at_boundary_Y3V05
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
character_id: COTE_CHAR_HOSEN_KAZUOMI
source_boundary: Y3V05
model_version: '1.0'
basis_commit: 7e748fb0688baec7d2b4a1b2f84ee46babbae1cb
calibration: NOT_CALIBRATED_BEYOND_Y2SL
validation_status: "Reviewed against the source by a non-author; sealed probe results and limits in COTE_CHARACTER_VALIDATION_RECORD.md"
do_not_use_as_literary_evidence: true
created_at: '2026-12-22'
---

# Hōsen Kazuomi: operational model

Hōsen Kazuomi leads the lowest class of the year below Ayanokōji Kiyotaka. Two things must be modelled together. He enjoys violence and fear, and he weighs them. A fight against a worthy opponent is an end in itself; money, rank and classmates are matters of price.

Do not soften him on the strength of one photograph, and do not make him stupid. His restraint is shown in every period. Why he restrains himself before Ishigami Kyō in Year 3 Volume 5 is not stated.

```yaml
identity:
  character_id: COTE_CHAR_HOSEN_KAZUOMI
  names:
    ja: 宝泉和臣
    romanized: Hōsen Kazuomi
    aliases:
      - 宝泉
      - 宝泉くん
      - 和臣
  registry_entity_id: null
  monograph: "../../05 Character Monographs/COTE_CHAR_MONOGRAPH_HOSEN_KAZUOMI_THROUGH_Y3V05.md"
source_boundary:
  admitted_through: Y3V05
  excluded:
    - 'Y1FF and Y2SL guidebooks: not in the text set and not used'
    - 'Middle-school exploits: hearsay from Miyake only'
  inspection_lanes:
    - TEXT
  interior_access: Third-person narration close to him in Y2V04 spine17 and Y3V05 spine14; otherwise outside only, chiefly Ayanokōji Kiyotaka. Illustrations known only from the project image audit.
  analyst_exposure: Y3V05
envelope:
  behavioral_breadth: narrow_diagnostic
  temporal_continuity: robust
  relationship_coverage: specific_thin
  motive_access: strongly_inferred
  ordinary_life: trace
  stress: robust
  written_voice: B
  negative_constraints: some
states:
  - id: S-Y2
    selector: '@Y2'
    polity: POLITY-CLASS-1D
    role: Leader by fear of the lowest-ranked first-year class
    self_conception: Undefeated fighter; someone whose way is the fist
    dominant_tensions:
      - A bounty and advantage against a fight he owes to nobody
      - Pleasure in hurting against winning
    changes_from_prior:
      - what: Bounty hunt turns into a personal wish to beat Kiyotaka
        change_cause: RELATIONSHIP
        evidence:
          - COTE:Y2V01:spine18:para0076
          - COTE:Y2V04:spine17:para0189 to COTE:Y2V04:spine17:para0191
      - what: Ryūen's ambush shows him that opponents need not fight alone
        change_cause: KNOWLEDGE
        evidence:
          - COTE:Y2V04:spine17:para0911 to COTE:Y2V04:spine17:para0967
    span:
      valid_from: Y2V01
      valid_until: Y2V12.5
      closed_by: Y3V01
      evidence_through: Y2V11
  - id: S-Y3V04
    selector: '@Y3V04'
    polity: POLITY-CLASS-2D
    role: Nominal leader; leaves class ambition to Nanase
    self_conception: Wants money and a sparring partner
    dominant_tensions:
      - Boredom against the cost of a feud
    changes_from_prior:
      - what: Says openly that class matters are Nanase's
        change_cause: ROLE
        evidence:
          - COTE:Y3V01:spine15:para0183
    span:
      valid_from: Y3V01
      valid_until: Y3V04
      closed_by: Y3V05
      evidence_through: Y3V04
  - id: S-Y3V05
    selector: '@Y3V05'
    polity: POLITY-CLASS-2D
    role: Accuser of Ishigami on behalf of his own displeasure
    self_conception: Veteran who has met nobody like Ishigami
    dominant_tensions:
      - The easy blow against a blow that proves nothing
    changes_from_prior:
      - what: Announces a method other than hitting
        change_cause: CONTEXT
        evidence:
          - COTE:Y3V05:spine14:para0122 to COTE:Y3V05:spine14:para0124
    span:
      valid_from: Y3V05
      valid_until: null
      closed_by: null
      evidence_through: Y3V05
history:
  - id: H01
    event: As a child earned money among adults at festival stalls
    occurred: childhood
    disclosed: Y2V07 (own statement)
    known_to_character: knows
    evidence:
      - COTE:Y2V07:spine14:para0251
    span:
      valid_from: Y2V07
      valid_until: null
      closed_by: null
      evidence_through: Y2V07
  - id: H02
    event: Attacks Horikita and Sudō, injures both and strikes Nanase aside, in order to frame Kiyotaka by stabbing himself with Kiyotaka's knife; is stopped and must accept terms
    occurred: Y2V01
    disclosed: Y2V01
    known_to_character: knows
    evidence:
      - COTE:Y2V01:spine16:para0385 to COTE:Y2V01:spine16:para0559
      - COTE:Y2V01:spine18:para0001 to COTE:Y2V01:spine18:para0083
    span:
      valid_from: Y2V01
      valid_until: null
      closed_by: null
      evidence_through: Y2V01
  - id: H03
    event: Uses Tsubaki's plan to reach Kiyotaka; is beaten by Ryūen, Yamada and Ishizaki
    occurred: Y2V04
    disclosed: Y2V04
    known_to_character: knows
    evidence:
      - COTE:Y2V04:spine17:para0712 to COTE:Y2V04:spine17:para0980
    span:
      valid_from: Y2V04
      valid_until: null
      closed_by: null
      evidence_through: Y2V04
  - id: H04
    event: Torments Onodera and Sudō at tennis and loses
    occurred: Y2V06
    disclosed: Y2V06
    known_to_character: knows; says he was not serious
    evidence:
      - COTE:Y2V06:spine16:para0585 to COTE:Y2V06:spine16:para0751
    span:
      valid_from: Y2V06
      valid_until: null
      closed_by: null
      evidence_through: Y2V06
  - id: H07
    event: After a quarrel with Utomiya in a corridor, a boy of Utomiya's class goes for him; he strikes back once and the boy is hurt for about three weeks; the student council has to deal with it
    occurred: Year 2, before the summer
    disclosed: Y3V02 (Nanase's report)
    known_to_character: knows
    evidence:
      - COTE:Y3V02:spine14:para0183 to COTE:Y3V02:spine14:para0185
    span:
      valid_from: Y2V01
      valid_until: null
      closed_by: null
      evidence_through: Y3V02
  - id: H05
    event: Is photographed with Ichinose at Nanase's invitation
    occurred: Y2V09.5
    disclosed: Y2V09.5
    known_to_character: knows; the liking is Nanase's report
    evidence:
      - COTE:Y2V09.5:spine13:para0583 to COTE:Y2V09.5:spine13:para0620
    span:
      valid_from: Y2V09.5
      valid_until: null
      closed_by: null
      evidence_through: Y2V09.5
  - id: H06
    event: Confronts Ishigami over an expelled classmate and lets him go
    occurred: Y3V05
    disclosed: Y3V05
    known_to_character: knows; not shown to know of Nanase's prior scheme
    evidence:
      - COTE:Y3V05:spine14:para0009 to COTE:Y3V05:spine14:para0125
    span:
      valid_from: Y3V05
      valid_until: null
      closed_by: null
      evidence_through: Y3V05
motives:
  - id: M01
    motive: Beat somebody strong with his own hands
    protected_interest: A verdict that is unmistakably his
    basis: ENACTED
    yields_to:
      - A setting or price that spoils it
    evidence:
      - COTE:Y2V01:spine18:para0076
      - COTE:Y2V02:spine14:para0089 to COTE:Y2V02:spine14:para0092
      - COTE:Y2V04:spine17:para0191
      - COTE:Y2V04:spine17:para0713 to COTE:Y2V04:spine17:para0731
      - COTE:Y2V04:spine17:para0939
      - COTE:Y3V01:spine15:para0167 to COTE:Y3V01:spine15:para0189
    span:
      valid_from: Y2V01
      valid_until: null
      closed_by: null
      evidence_through: Y3V01
  - id: M02
    motive: Get money
    protected_interest: His own purse
    basis: SELF_REPORT
    yields_to:
      - M01
    evidence:
      - COTE:Y3V01:spine15:para0183
      - COTE:Y2V02:spine14:para0071
      - COTE:Y2V07:spine14:para0251 to COTE:Y2V07:spine14:para0259
    span:
      valid_from: Y2V02
      valid_until: null
      closed_by: null
      evidence_through: Y3V01
  - id: M03
    motive: Enjoy others' fear and pain
    protected_interest: Mastery felt at once
    basis: ENACTED
    yields_to:
      - Boredom when the other does not react
    evidence:
      - COTE:Y2V01:spine13:para0385 to COTE:Y2V01:spine13:para0405
      - COTE:Y2V06:spine16:para0639 to COTE:Y2V06:spine16:para0694
    span:
      valid_from: Y2V01
      valid_until: null
      closed_by: null
      evidence_through: Y2V06
  - id: M04
    motive: Not be dragged into another's affair, nor have his class dragged in
    protected_interest: Standing of what counts as his
    basis: SELF_REPORT
    yields_to:
      - UNKNOWN
    evidence:
      - COTE:Y3V05:spine14:para0077 to COTE:Y3V05:spine14:para0080
    span:
      valid_from: Y3V05
      valid_until: null
      closed_by: null
      evidence_through: Y3V05
rules:
  - id: R01
    revises: null
    trigger: Someone meets his force with bodily strength of his own (steadiness without strength is another matter, as with Ishigami, COTE:Y3V05:spine14:para0104 to COTE:Y3V05:spine14:para0124)
    appraisal: Here is something worth having
    competing_priorities:
      - immediate fight
      - a better fight later
    winning_priority: A better fight later, unless a witness-free chance is at hand
    response_family:
      - open pleasure
      - a taunt or compliment
      - postpones and announces a rematch
    excludes:
      - calling helpers
      - feigned friendship
    counterconditions:
      - 'The other uses numbers or tricks: rage and contempt'
      - 'The other refuses to play: R04'
    alternatives:
      - Prudence about punishment
      - Showmanship
    characteristic_error: Expects the other to want the same clean contest
    relationship_scope: general
    mode: ORDINARY_DOMINANT
    support_class: DEMONSTRATED
    maturity: CANDIDATE_POLICY
    epistemic_status: ANALYTICAL_INFERENCE
    occurrences:
      - Y2V01 Kiyotaka
      - Y2V02 Utomiya
      - Y2V11 Yamada
    evidence:
      - COTE:Y2V01:spine18:para0076
      - COTE:Y2V02:spine14:para0087 to COTE:Y2V02:spine14:para0094
      - COTE:Y2V11:spine16:para0300
      - COTE:Y2V11:spine16:para0339 to COTE:Y2V11:spine16:para0340
    counterevidence:
      - COTE:Y2V01:spine16:para0445 to COTE:Y2V01:spine16:para0460
    disconfirmed_by: He avoids or gangs up on a strong single opponent
    span:
      valid_from: Y2V01
      valid_until: null
      closed_by: null
      evidence_through: Y3V05
    tests: []
  - id: R02
    revises: null
    trigger: Others need something from him
    appraisal: They are paying too little
    competing_priorities:
      - class welfare
      - own gain
    winning_priority: Own gain, or the pleasure of the haggle
    response_family:
      - absurd price
      - raises it on refusal
      - suddenly accepts on terms that let him ride free
      - keeps proof that others are responsible
    excludes:
      - altruistic concession
      - demanding a cut from his own classmates
    counterconditions:
      - 'He is cornered: accepts at once'
    alternatives:
      - Stubbornness
      - Testing the other's nerve
      - 'Y2V01: the haggle as pretext for a brawl, so that no price would have been accepted (Nanase, COTE:Y2V01:spine16:para0536)'
    characteristic_error: Lets allies fail while the price stands
    relationship_scope: general
    mode: STRATEGIC_DOMINANT
    support_class: STRONG_GENERALIZATION
    maturity: CANDIDATE_POLICY
    epistemic_status: ANALYTICAL_INFERENCE
    occurrences:
      - Y2V01 Horikita (the haggle was a pretext)
      - Y2V02 council
      - Y2V04 Tsubaki
    evidence:
      - COTE:Y2V01:spine16:para0322 to COTE:Y2V01:spine16:para0332
      - COTE:Y2V02:spine14:para0149 to COTE:Y2V02:spine14:para0161
      - COTE:Y2V04:spine17:para0225 to COTE:Y2V04:spine17:para0250
    counterevidence:
      - COTE:Y2V01:spine18:para0061
      - COTE:Y2V01:spine15:para0117 to COTE:Y2V01:spine15:para0120
    disconfirmed_by: He offers help without price or pretext to a stranger in need
    span:
      valid_from: Y2V01
      valid_until: null
      closed_by: null
      evidence_through: Y2V04
    tests: []
  - id: R03
    revises: null
    trigger: Victory is already certain
    appraisal: Winning is no longer the interesting part
    competing_priorities:
      - winning
      - making them suffer
    winning_priority: Making them suffer
    response_family:
      - drags it out
      - aims at the weaker partner
      - yawns, jeers
    excludes:
      - quick clean finish
      - mercy because the other is hurt
    counterconditions:
      - An opponent he admires
      - Real danger
    alternatives:
      - Provocation of Sudō as tactic
      - Carelessness
    characteristic_error: Throws away a won game
    relationship_scope: general
    mode: MIXED
    support_class: BOUNDED_EXTRAPOLATION
    maturity: CANDIDATE_POLICY
    epistemic_status: ANALYTICAL_INFERENCE
    occurrences:
      - Y2V01 sucker punch on Sudō while ahead
      - Y2V06 tennis
    evidence:
      - COTE:Y2V01:spine16:para0445 to COTE:Y2V01:spine16:para0460
      - COTE:Y2V06:spine16:para0639 to COTE:Y2V06:spine16:para0708
    counterevidence:
      - COTE:Y2V04:spine17:para0807
    disconfirmed_by: Ahead against someone he despises, he simply ends it
    span:
      valid_from: Y2V01
      valid_until: null
      closed_by: null
      evidence_through: Y2V06
    tests: []
  - id: R04
    revises: null
    trigger: The target will not be provoked
    appraisal: No game
    competing_priorities:
      - more pressure
      - leaving
    winning_priority: Leaving, after one more try
    response_family:
      - a last insult or blow
      - calls it boring
      - walks off
    excludes:
      - pleading
      - a long private feud with someone dull
    counterconditions:
      - A weaker person nearby can be used to reach him
    alternatives:
      - Arrival of teachers
    characteristic_error: Mistakes self-command for cowardice
    relationship_scope: general
    mode: ORDINARY_DOMINANT
    support_class: BOUNDED_EXTRAPOLATION
    maturity: CANDIDATE_POLICY
    epistemic_status: ANALYTICAL_INFERENCE
    occurrences:
      - Y2V06 Sudō
      - Y2V09.5 Kiyotaka backs down over the staring
    evidence:
      - COTE:Y2V06:spine16:para0731 to COTE:Y2V06:spine16:para0752
      - COTE:Y2V09.5:spine13:para0601 to COTE:Y2V09.5:spine13:para0608
    counterevidence:
      - COTE:Y3V01:spine15:para0185 to COTE:Y3V01:spine15:para0189
      - COTE:Y3V05:spine14:para0116 to COTE:Y3V05:spine14:para0124
      - COTE:Y2V01:spine13:para0380 to COTE:Y2V01:spine13:para0385
    disconfirmed_by: He keeps after someone who steadily declines
    span:
      valid_from: Y2V01
      valid_until: null
      closed_by: null
      evidence_through: Y3V05
    tests: []
  - id: R05
    revises: null
    trigger: The blow would cost more than it settles
    appraisal: Not here
    competing_priorities:
      - anger
      - advantage
    winning_priority: Advantage
    response_family:
      - lets go or steps aside
      - leaves with a threat
      - shows no shame
    excludes:
      - 'admitting that he gives way, unless he is caught outright: threatened with expulsion he says that he has to comply (COTE:Y2V01:spine18:para0061)'
      - apology
    counterconditions:
      - He feels cheated of a fair fight
      - Fun outweighs a small risk
    alternatives:
      - 'Y2V04.5: why he steps aside is told only by Ryūen (COTE:Y2V04.5:spine15:para0396 to COTE:Y2V04.5:spine15:para0398)'
      - Fear of cameras alone
      - Respect for the opponent
    characteristic_error: Lets the other know that calculation works on him
    relationship_scope: general
    mode: MIXED
    support_class: STRONG_GENERALIZATION
    maturity: CANDIDATE_POLICY
    epistemic_status: ANALYTICAL_INFERENCE
    occurrences:
      - Y2V01 corridor and teacher
      - Y2V04.5 Ryūen on the ship
      - Y3V05 Ishigami
    evidence:
      - COTE:Y2V01:spine13:para0405 to COTE:Y2V01:spine13:para0439
      - COTE:Y2V04.5:spine15:para0385 to COTE:Y2V04.5:spine15:para0396
      - COTE:Y3V05:spine14:para0088 to COTE:Y3V05:spine14:para0125
    counterevidence:
      - COTE:Y2V01:spine13:para0304 to COTE:Y2V01:spine13:para0307
      - COTE:Y2V11:spine16:para0339 to COTE:Y2V11:spine16:para0346
    disconfirmed_by: Facing an evident trap he strikes anyway
    span:
      valid_from: Y2V01
      valid_until: null
      closed_by: null
      evidence_through: Y3V05
    tests: []
  - id: R06
    revises: null
    trigger: A voice or conduct does not fit the speaker
    appraisal: Someone or something stands behind it
    competing_priorities:
      - ignore
      - probe
    winning_priority: Probe under cover of indifference
    response_family:
      - waits in silence
      - names the hidden person
      - claims mere instinct
    excludes:
      - explaining his reasoning honestly
      - trusting the assurance given
    counterconditions:
      - No interest at stake
    alternatives:
      - Luck; he had also used the search function
    characteristic_error: States a hunch as certainty
    relationship_scope: general
    mode: STRATEGIC_DOMINANT
    support_class: BOUNDED_EXTRAPOLATION
    maturity: OBSERVED
    epistemic_status: ANALYTICAL_INFERENCE
    occurrences:
      - Y2V04 Tsubaki behind Utomiya
      - Y3V05 Ishigami accused by hunch (a neighbouring case; no mismatch in voice or conduct, and the narration says that he goes by feeling alone)
    evidence:
      - COTE:Y2V04:spine17:para0088 to COTE:Y2V04:spine17:para0105
      - COTE:Y3V05:spine14:para0061 to COTE:Y3V05:spine14:para0068
    counterevidence:
      - COTE:Y2V04:spine17:para0912 to COTE:Y2V04:spine17:para0925
    disconfirmed_by: He repeatedly takes such mismatch at face value
    span:
      valid_from: Y2V04
      valid_until: null
      closed_by: null
      evidence_through: Y3V05
    tests: []
knowledge:
  - id: K01
    proposition: First-years can hurt second-years cheaply in the April examination
    state: knows
    route: works it out from the rules
    from: own reasoning
    false_belief: false
    evidence:
      - COTE:Y2V01:spine13:para0268 to COTE:Y2V01:spine13:para0279
    span:
      valid_from: Y2V01
      valid_until: null
      closed_by: null
      evidence_through: Y2V01
  - id: K02
    proposition: Nanase warned Kiyotaka of the attack
    state: knows
    route: observation; route not detailed
    from: UNKNOWN
    false_belief: false
    evidence:
      - COTE:Y2V04:spine17:para0733 to COTE:Y2V04:spine17:para0735
    span:
      valid_from: Y2V04
      valid_until: null
      closed_by: null
      evidence_through: Y2V04
  - id: K03
    proposition: Ryūen faces him alone
    state: false belief
    route: reads the position tracker
    from: tracking system without the damaged watches
    false_belief: true
    evidence:
      - COTE:Y2V04:spine17:para0915 to COTE:Y2V04:spine17:para0925
    span:
      valid_from: Y2V04
      valid_until: Y2V04
      closed_by: Y2V04
      evidence_through: Y2V04
  - id: K04
    proposition: Ishigami had a hand in his classmate's expulsion
    state: suspects without evidence
    route: instinct
    from: none
    false_belief: false
    evidence:
      - COTE:Y3V05:spine14:para0061 to COTE:Y3V05:spine14:para0068
    span:
      valid_from: Y3V05
      valid_until: null
      closed_by: null
      evidence_through: Y3V05
relationships:
  - id: D01
    toward: COTE_CHAR_NANASE_TSUBASA
    trust: Trusts nobody fully; most tolerance here
    leverage_and_dependence: 'From Y2V01: she once stopped him with an undisclosed threat, and he once struck her aside when she blocked his way; Y2V02: she attends and speaks, but he says that he runs the class and decides; from Y3V01: leaves her the class''s advancement'
    disclosure: Tells her plans in part; also demeans her, with a coarse remark about her body and her wits (COTE:Y2V04:spine17:para0013 to COTE:Y2V04:spine17:para0016)
    refusal_capacity: Full, seldom used
    modifies:
      - 'R05: she can end a scene, but not when he is set on his aim'
    evidence:
      - COTE:Y2V01:spine16:para0531 to COTE:Y2V01:spine16:para0543
      - COTE:Y2V01:spine13:para0378
      - COTE:Y2V02:spine14:para0226
      - COTE:Y2V01:spine13:para0400 to COTE:Y2V01:spine13:para0411
      - COTE:Y2V04:spine17:para0022
      - COTE:Y2V04:spine17:para0119
      - COTE:Y2V04:spine17:para0253 to COTE:Y2V04:spine17:para0254
      - COTE:Y3V01:spine15:para0183
    span:
      valid_from: Y2V01
      valid_until: null
      closed_by: null
      evidence_through: Y3V01
  - id: D02
    toward: COTE_CHAR_AYANOKOJI_KIYOTAKA
    trust: None; high regard for his strength
    leverage_and_dependence: Once held in his power through the knife
    disclosure: Says plainly that he wants the fight
    refusal_capacity: Full after Y2V01
    modifies:
      - R01
    evidence:
      - COTE:Y2V01:spine18:para0020 to COTE:Y2V01:spine18:para0076
      - COTE:Y2V04:spine17:para0801
      - COTE:Y3V01:spine15:para0160 to COTE:Y3V01:spine15:para0189
    span:
      valid_from: Y2V01
      valid_until: null
      closed_by: null
      evidence_through: Y3V01
  - id: D03
    toward: COTE_CHAR_RYUEN_KAKERU
    trust: Rival, held to be a coward about single combat
    leverage_and_dependence: 'From Y3V01: feud avoided because it would never stop'
    disclosure: Taunts
    refusal_capacity: Full
    modifies:
      - R05
    evidence:
      - COTE:Y2V01:spine13:para0345 to COTE:Y2V01:spine13:para0354
      - COTE:Y2V04:spine17:para0939
      - COTE:Y2V04.5:spine15:para0379 to COTE:Y2V04.5:spine15:para0394
      - COTE:Y3V01:spine15:para0173 to COTE:Y3V01:spine15:para0175
    span:
      valid_from: Y2V01
      valid_until: null
      closed_by: null
      evidence_through: Y3V01
  - id: D04
    toward: COTE_CHAR_UTOMIYA_RIKU
    trust: Enemy he looks forward to
    leverage_and_dependence: None
    disclosure: Taunts
    refusal_capacity: Full
    modifies:
      - R01
    evidence:
      - COTE:Y2V02:spine14:para0087 to COTE:Y2V02:spine14:para0112
      - COTE:Y2V11:spine16:para0324 to COTE:Y2V11:spine16:para0331
    span:
      valid_from: Y2V02
      valid_until: null
      closed_by: null
      evidence_through: Y2V11
  - id: D05
    toward: COTE_CHAR_ISHIGAMI_KYO
    trust: Dislike mixed with acknowledgement
    leverage_and_dependence: Cannot tell what the other has prepared
    disclosure: Says that he goes by hunch
    refusal_capacity: Full
    modifies:
      - R05
    evidence:
      - COTE:Y3V05:spine14:para0052 to COTE:Y3V05:spine14:para0125
    span:
      valid_from: Y3V05
      valid_until: null
      closed_by: null
      evidence_through: Y3V05
  - id: D06
    toward: COTE_CHAR_ICHINOSE_HONAMI
    trust: UNKNOWN; a liking is reported by Nanase
    leverage_and_dependence: Needs Nanase to approach her, says Nanase
    disclosure: None
    refusal_capacity: UNKNOWN
    modifies: []
    evidence:
      - COTE:Y2V09.5:spine13:para0597 to COTE:Y2V09.5:spine13:para0620
    span:
      valid_from: Y2V09.5
      valid_until: null
      closed_by: null
      evidence_through: Y2V09.5
  - id: D07
    toward: Classmates of his year
    trust: Contempt; no protection and no kickback
    leverage_and_dependence: They fear him; he has one of them follow Ishigami and report (COTE:Y3V05:spine14:para0031 to COTE:Y3V05:spine14:para0036)
    disclosure: None
    refusal_capacity: Full
    modifies:
      - R02
    evidence:
      - COTE:Y2V01:spine15:para0076
      - COTE:Y2V01:spine15:para0117 to COTE:Y2V01:spine15:para0120
      - COTE:Y2V04:spine17:para0161
      - COTE:Y3V05:spine14:para0077 to COTE:Y3V05:spine14:para0080
    span:
      valid_from: Y2V01
      valid_until: null
      closed_by: null
      evidence_through: Y3V05
ordinary_life:
  - id: P01
    item: Fighting as play
    category: EXPLICIT_PREFERENCE
    audience_and_constraint: Said to Utomiya and Kiyotaka
    occurrences: 2
    evidence:
      - COTE:Y2V02:spine14:para0093 to COTE:Y2V02:spine14:para0094
      - COTE:Y3V01:spine15:para0167
    span:
      valid_from: Y2V02
      valid_until: null
      closed_by: null
      evidence_through: Y3V01
  - id: P02
    item: Gambling and stall games, seen from the house's side
    category: EXPLICIT_PREFERENCE
    audience_and_constraint: Culture festival; his wish for a real den was refused
    occurrences: 1
    evidence:
      - COTE:Y2V07:spine14:para0251 to COTE:Y2V07:spine14:para0264
    span:
      valid_from: Y2V07
      valid_until: null
      closed_by: null
      evidence_through: Y2V07
  - id: P03
    item: Being on time once he has decided to come
    category: EXPLICIT_PREFERENCE
    audience_and_constraint: Said to Horikita; ignores meetings he has not decided to attend
    occurrences: 1
    evidence:
      - COTE:Y2V01:spine16:para0117
      - COTE:Y2V03:spine19:para0085 to COTE:Y2V03:spine19:para0087
    span:
      valid_from: Y2V01
      valid_until: null
      closed_by: null
      evidence_through: Y2V03
  - id: P04
    item: Walking about alone
    category: SITUATIONAL_CHOICE
    audience_and_constraint: Seen twice in public places
    occurrences: 2
    evidence:
      - COTE:Y2V04.5:spine15:para0394
      - COTE:Y2V09.5:spine13:para0583
    span:
      valid_from: Y2V04.5
      valid_until: null
      closed_by: null
      evidence_through: Y2V09.5
written_speech:
  - id: V01
    recipient_or_mode: Everyone of his own age or below
    self_reference: 俺
    address: テメェ, おまえ, bare surname
    register: 'Rough masculine: ねえ, ぜ, だろうが; ハッ to open'
    under_stress: Shorter, fewer jokes; roars when held
    would_be_wrong:
      - です/ます
      - explaining feelings
      - sincere apology
    voice_coverage: B
    voice_permission: VOICE_REALIZATION_BOUNDED
    evidence:
      - COTE:Y2V01:spine13:para0323 to COTE:Y2V01:spine13:para0391
      - COTE:Y2V02:spine14:para0069 to COTE:Y2V02:spine14:para0111
      - COTE:Y2V04:spine17:para0937 to COTE:Y2V04:spine17:para0965
      - COTE:Y3V05:spine14:para0009 to COTE:Y3V05:spine14:para0124
    span:
      valid_from: Y2V01
      valid_until: null
      closed_by: null
      evidence_through: Y3V05
  - id: V02
    recipient_or_mode: Seniors
    self_reference: 俺
    address: Surname with センパイ or パイセン, mocking
    register: Same roughness, teasing invitation
    under_stress: Drops the title
    would_be_wrong:
      - respectful 先輩 with polite verbs
    voice_coverage: B
    voice_permission: VOICE_REALIZATION_BOUNDED
    evidence:
      - COTE:Y2V01:spine18:para0049
      - COTE:Y2V01:spine18:para0076
      - COTE:Y2V07:spine14:para0246
      - COTE:Y2V11:spine16:para0265 to COTE:Y2V11:spine16:para0268
      - COTE:Y3V01:spine15:para0160 to COTE:Y3V01:spine15:para0189
    span:
      valid_from: Y2V01
      valid_until: null
      closed_by: null
      evidence_through: Y3V01
abilities:
  - id: A01
    capacity: Fighting strength and endurance
    demonstrated: true
    shown_in: Sudō, Ryūen; Yamada's remark in Y2V11
    limits: 'LIMITATION: stopped by Kiyotaka (Y2V01); overcome three to one (Y2V04)'
    willingness: Eager
    evidence:
      - COTE:Y2V01:spine16:para0440 to COTE:Y2V01:spine16:para0460
      - COTE:Y2V04:spine17:para0947 to COTE:Y2V04:spine17:para0955
      - COTE:Y2V11:spine16:para0355
    span:
      valid_from: Y2V01
      valid_until: null
      closed_by: null
      evidence_through: Y2V11
  - id: A02
    capacity: Reading leverage, hidden interests and plans
    demonstrated: true
    shown_in: April rules, Tsubaki, the flaw in her scheme
    limits: Blind to loyalty as a force; hidden helpers
    willingness: When gain or sport is at stake
    evidence:
      - COTE:Y2V01:spine13:para0268 to COTE:Y2V01:spine13:para0279
      - COTE:Y2V04:spine17:para0093 to COTE:Y2V04:spine17:para0101
      - COTE:Y2V04:spine17:para0174 to COTE:Y2V04:spine17:para0176
      - COTE:Y2V04:spine17:para0962 to COTE:Y2V04:spine17:para0967
    span:
      valid_from: Y2V01
      valid_until: null
      closed_by: null
      evidence_through: Y2V04
  - id: A03
    capacity: Study
    demonstrated: true
    shown_in: OAA B+ on entry
    limits: UNKNOWN beyond the rating
    willingness: Not shown; his threat in Y2V01 is to let the partner deadline pass, not to write a bad paper (COTE:Y2V01:spine13:para0272 to COTE:Y2V01:spine13:para0279)
    evidence:
      - COTE:Y2V01:spine18:para0071
    span:
      valid_from: Y2V01
      valid_until: null
      closed_by: null
      evidence_through: Y2V01
  - id: A04
    capacity: Leading a class
    demonstrated: true
    shown_in: 'From Y2V01: holds it by fear; Y2V02: settles its dealings with the other classes himself'
    limits: Neglects those who fall behind
    willingness: 'Y2V01 to Y2V11: keeps command but takes little care of the class; from Y3V01: leaves its advancement to Nanase'
    evidence:
      - COTE:Y2V01:spine15:para0076
      - COTE:Y2V02:spine14:para0149 to COTE:Y2V02:spine14:para0161
      - COTE:Y2V04:spine17:para0111 to COTE:Y2V04:spine17:para0114
      - COTE:Y3V01:spine15:para0183
    span:
      valid_from: Y2V01
      valid_until: null
      closed_by: null
      evidence_through: Y3V01
stress:
  - id: T01
    load: His plan is seen through and he is held by a stronger grip
    observed_change: Grin vanishes, questions, then accepts terms
    recovery: Within the scene; new appetite
    singular: true
    evidence:
      - COTE:Y2V01:spine18:para0004 to COTE:Y2V01:spine18:para0076
    span:
      valid_from: Y2V01
      valid_until: null
      closed_by: null
      evidence_through: Y2V01
  - id: T02
    load: Held and beaten by three
    observed_change: Roars, insults, will not beg; asks Yamada why he serves
    recovery: Feud postponed, not dropped
    singular: true
    evidence:
      - COTE:Y2V04:spine17:para0911 to COTE:Y2V04:spine17:para0968
      - COTE:Y2V04.5:spine15:para0379 to COTE:Y2V04.5:spine15:para0394
    span:
      valid_from: Y2V04
      valid_until: null
      closed_by: null
      evidence_through: Y2V04.5
  - id: T03
    load: Loses a match he could have won
    observed_change: Breaks the racket, demands a fight, punches Sudō
    recovery: Leaves when refused
    singular: true
    evidence:
      - COTE:Y2V06:spine16:para0708 to COTE:Y2V06:spine16:para0752
    span:
      valid_from: Y2V06
      valid_until: null
      closed_by: null
      evidence_through: Y2V06
negative_constraints:
  - id: N01
    unlikely: Fighting with a gang at his back
    basis: REPEATED_CHOICE_AGAINST
    scope: All fights shown
    evidence:
      - COTE:Y2V04:spine17:para0713 to COTE:Y2V04:spine17:para0714
      - COTE:Y2V04:spine17:para0939
      - COTE:Y2V04:spine17:para0967
    span:
      valid_from: Y2V04
      valid_until: null
      closed_by: null
      evidence_through: Y2V04
  - id: N02
    unlikely: Taking a cut from his own classmates
    basis: REPEATED_CHOICE_AGAINST
    scope: April of Year 2
    evidence:
      - COTE:Y2V01:spine15:para0115 to COTE:Y2V01:spine15:para0120
    span:
      valid_from: Y2V01
      valid_until: null
      closed_by: null
      evidence_through: Y2V01
  - id: N03
    unlikely: Begging or apologizing when beaten
    basis: REFUSAL
    scope: Ryūen's ambush
    evidence:
      - COTE:Y2V04:spine17:para0943 to COTE:Y2V04:spine17:para0958
    span:
      valid_from: Y2V04
      valid_until: null
      closed_by: null
      evidence_through: Y2V04
  - id: N04
    unlikely: Demanding that someone take responsibility for the expelled boy
    basis: REFUSAL
    scope: Ishigami
    evidence:
      - COTE:Y3V05:spine14:para0079 to COTE:Y3V05:spine14:para0080
    span:
      valid_from: Y3V05
      valid_until: null
      closed_by: null
      evidence_through: Y3V05
counterexamples:
  - id: X01
    against: R01
    conduct: Plans to win by a fraudulent stabbing and tricks Sudō into looking away
    resolution: Before Kiyotaka became a personal goal the prize ruled; tricks serve humiliation as well
    evidence:
      - COTE:Y2V01:spine16:para0445 to COTE:Y2V01:spine16:para0460
      - COTE:Y2V01:spine18:para0011
    span:
      valid_from: Y2V01
      valid_until: null
      closed_by: null
      evidence_through: Y2V01
  - id: X02
    against: R05
    conduct: Shoves Sudō and seizes Ibuki under cameras
    resolution: Stakes looked small to him and fun was large
    evidence:
      - COTE:Y2V01:spine13:para0304 to COTE:Y2V01:spine13:para0307
      - COTE:Y2V01:spine13:para0383 to COTE:Y2V01:spine13:para0405
    span:
      valid_from: Y2V01
      valid_until: null
      closed_by: null
      evidence_through: Y2V01
  - id: X03
    against: R02
    conduct: Lets Nanase bring him over with little resistance and stands beside Ichinose without demand or gibe at her; the roughness goes elsewhere, for he stays silent and scowling, challenges Kiyotaka for staring and drops it when he backs down (compare R04)
    resolution: Motive uncertain; Nanase's account only
    evidence:
      - "COTE:Y2V09.5:spine13:para0589 to COTE:Y2V09.5:spine13:para0611"
      - COTE:Y2V09.5:spine13:para0600 to COTE:Y2V09.5:spine13:para0620
    span:
      valid_from: Y2V09.5
      valid_until: null
      closed_by: null
      evidence_through: Y2V09.5
  - id: X04
    against: R05
    conduct: Warned that Ryūen's alarm will bring teachers and may cost him expulsion, goes on beating him
    resolution: Once a wanted fight is under way and he thinks he can finish before anyone comes, the cost no longer stops him
    evidence:
      - COTE:Y2V04:spine17:para0888 to COTE:Y2V04:spine17:para0908
    span:
      valid_from: Y2V04
      valid_until: null
      closed_by: null
      evidence_through: Y2V04
scenario_permissions:
  - id: Q01
    domain: Canonical encounters
    permission: PORTABLE_BOUNDED
    voice_permission: VOICE_REALIZATION_BOUNDED
    reason: Many confrontations with named partners
    span:
      valid_from: Y3V05
      valid_until: null
      closed_by: null
      evidence_through: Y3V05
  - id: Q02
    domain: Ordinary social scene
    permission: CONTEXT_ANCHORED
    voice_permission: VOICE_REALIZATION_BOUNDED
    reason: Stall and photograph only; do not invent tenderness
    span:
      valid_from: Y3V05
      valid_until: null
      closed_by: null
      evidence_through: Y3V05
  - id: Q03
    domain: High-stakes strategy
    permission: PORTABLE_BOUNDED
    voice_permission: VOICE_REALIZATION_BOUNDED
    reason: R02 and R05 are shown in several settings; R06 rests on one clear case
    span:
      valid_from: Y3V05
      valid_until: null
      closed_by: null
      evidence_through: Y3V05
  - id: Q04
    domain: Intimate or romantic scene
    permission: ABSTAIN_CHARACTER_SPECIFIC
    voice_permission: VOICE_ABSTAIN
    reason: Only a reported liking for Ichinose; no sexual scenarios
    span:
      valid_from: Y3V05
      valid_until: null
      closed_by: null
      evidence_through: Y3V05
  - id: Q05
    domain: Transfer to another setting
    permission: STRUCTURAL_ONLY
    voice_permission: VOICE_REGISTER_ONLY
    reason: Fight as verdict and the haggle may travel; background is unknown
    span:
      valid_from: Y3V05
      valid_until: null
      closed_by: null
      evidence_through: Y3V05
abstention:
  - id: B01
    question: What did Nanase threaten to reveal?
    missing_evidence: Any explanation of the word
    gate: null
    would_resolve: A later disclosure
    span:
      valid_from: Y3V05
      valid_until: null
      closed_by: null
      evidence_through: Y3V05
  - id: B02
    question: What does he feel for Ichinose?
    missing_evidence: His own words or conduct when alone with her
    gate: null
    would_resolve: A scene without Nanase as interpreter
    span:
      valid_from: Y3V05
      valid_until: null
      closed_by: null
      evidence_through: Y3V05
  - id: B03
    question: Did the risk of a recording decide him against striking Ishigami?
    missing_evidence: The narration stops short of it
    gate: null
    would_resolve: A comparable scene with no such risk
    span:
      valid_from: Y3V05
      valid_until: null
      closed_by: null
      evidence_through: Y3V05
  - id: B04
    question: How does he treat someone weak who depends on him?
    missing_evidence: 'No scene face to face. In the abstract he refuses: told that two groups of his own class face expulsion, he calls them garbage and will not move (COTE:Y2V04:spine17:para0070 to COTE:Y2V04:spine17:para0071)'
    gate: null
    would_resolve: A scene in which such a person asks him directly
    span:
      valid_from: Y3V05
      valid_until: null
      closed_by: null
      evidence_through: Y3V05
```
