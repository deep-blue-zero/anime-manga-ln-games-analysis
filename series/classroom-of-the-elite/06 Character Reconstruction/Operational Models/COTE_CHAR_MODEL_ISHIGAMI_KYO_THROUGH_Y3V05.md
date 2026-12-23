---
title: "Ishigami Kyō: reconstruction model through Year 3 Volume 5"
series: "Classroom of the Elite / ようこそ実力至上主義の教室へ"
artifact_type: character_reconstruction_model
status: active_provisional
authority_state: accepted_at_boundary_Y3V05
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
character_id: COTE_CHAR_ISHIGAMI_KYO
source_boundary: Y3V05
model_version: '1.0'
basis_commit: 7e748fb0688baec7d2b4a1b2f84ee46babbae1cb
calibration: NOT_CALIBRATED_BEYOND_Y2SL
validation_status: "Reviewed against the source by a non-author; sealed probe results and limits in COTE_CHARACTER_VALIDATION_RECORD.md"
do_not_use_as_literary_evidence: true
created_at: '2026-12-22'
---

# Ishigami Kyō: operational model

Ishigami Kyō is a second-year of Class A, one year below Ayanokōji Kiyotaka, and a devotee of Kiyotaka's father Ayanokōji Atsuomi by the account of people who know him. The model describes a method, not a motive. He arranges the conditions under which someone else will act. What he wants is not given, and generated scenes must leave it open.

Accounts of him by Amasawa Ichika, Nanase Tsubasa, Hōsen Kazuomi and the narration differ and are kept apart. He is not to be written as a copy, heir or pupil of Kiyotaka. The childhood state is disclosed in Volume 0 and so carries the selector @V00; it lies years before the school. There is no @Y1 state: his one act in that year is a night call in Y1V09 in which he says only Kiyotaka's name, identified as his in Y2V08.

```yaml
identity:
  character_id: COTE_CHAR_ISHIGAMI_KYO
  names:
    ja: 石上京
    romanized: Ishigami Kyō
    aliases:
      - 石上
      - 石上くん
      - 京
  registry_entity_id: null
  monograph: "../../05 Character Monographs/COTE_CHAR_MONOGRAPH_ISHIGAMI_KYO_THROUGH_Y3V05.md"
source_boundary:
  admitted_through: Y3V05
  excluded:
    - 'Y1FF and Y2SL guidebooks: not in the text set and not used'
    - 石神京 in Y2V02 is a misprint for this person, corrected in the Y2V08 afterword
  inspection_lanes:
    - TEXT
  interior_access: 'None. Every scene is focalized by someone else: Ayanokōji Atsuomi (V00), Ayanokōji Kiyotaka, Horikita Suzune, Amasawa Ichika, or a third-person narration close to Hōsen Kazuomi or Nanase Tsubasa. Illustrations known only from the project image audit.'
  analyst_exposure: Y3V05
envelope:
  behavioral_breadth: narrow_diagnostic
  temporal_continuity: robust
  relationship_coverage: specific_deep
  motive_access: strongly_inferred
  ordinary_life: trace
  stress: present
  written_voice: unprofiled
  negative_constraints: some
states:
  - id: S-CHILD
    selector: '@V00'
    polity: 'None: childhood, years before the school'
    role: Son of the chairman of a business group
    self_conception: Someone who does not waste anger on low-level people but helps a dear friend by any means
    dominant_tensions:
      - Indifference to most things against total commitment to a friend
    changes_from_prior: []
    span:
      valid_from: V00
      valid_until: V00
      closed_by: "V00: entry to the school"
      evidence_through: V00
  - id: S-Y2
    selector: '@Y2'
    polity: POLITY-CLASS-1A (first-years of Year 2)
    role: 'Reputed staff officer of his class; anonymous caller to Kiyotaka (identity disclosed in Y2V08). In talks between classes Takahashi speaks for 1-A (COTE:Y2V02:spine14:para0048 to COTE:Y2V02:spine14:para0051), and Ishigami avoids contact with Sakayanagi (COTE:Y2V08:spine16:para0427, COTE:Y2V08:spine16:para0466)'
    self_conception: Says he is not one who stands out and came to live as an ordinary student
    dominant_tensions:
      - Ordinary school life against conditional obedience to Atsuomi
      - Keeping out of sight against acting when his year is harmed
    changes_from_prior:
      - what: The unknown caller and the polite first-year prove to be one person
        change_cause: REVEALED_NOT_NEW
        evidence:
          - COTE:Y2V08:spine16:para0459 to COTE:Y2V08:spine16:para0463
    span:
      valid_from: Y2V02
      valid_until: Y2V12.5
      closed_by: Y3V01
      evidence_through: Y2V12
  - id: S-Y3V04
    selector: '@Y3V04'
    polity: POLITY-CLASS-2A
    role: 'In Y3V04: named by Nanase as Atsuomi''s watcher; target of her failed expulsion plan'
    self_conception: UNKNOWN
    dominant_tensions:
      - 'LIMITATION: known here only through Nanase'
    changes_from_prior:
      - what: Watcher's role and wish for recognition alleged
        change_cause: REVEALED_NOT_NEW
        evidence:
          - COTE:Y3V04:spine15:para0123 to COTE:Y3V04:spine15:para0146
    span:
      valid_from: Y3V01
      valid_until: Y3V04
      closed_by: Y3V05
      evidence_through: Y3V04
  - id: S-Y3V05
    selector: '@Y3V05'
    polity: POLITY-CLASS-2A
    role: Proposer of the handicap that isolates Kiyotaka
    self_conception: UNKNOWN; he states what he did, not what he is for
    dominant_tensions:
      - Open about method and authorship against closed about purpose
    changes_from_prior:
      - what: Works in public view and lets opponents know his part
        change_cause: CONTEXT
        evidence:
          - COTE:Y3V05:spine16:para0262 to COTE:Y3V05:spine16:para0266
          - COTE:Y3V05:spine17:para0043 to COTE:Y3V05:spine17:para0065
    span:
      valid_from: Y3V05
      valid_until: null
      closed_by: null
      evidence_through: Y3V05
history:
  - id: H01
    event: Defends Fuji before three boys, has himself seized by the collar and calls adults
    occurred: childhood
    disclosed: V00
    known_to_character: knows
    evidence:
      - COTE:V00:spine56:para0073 to COTE:V00:spine56:para0152
    span:
      valid_from: V00
      valid_until: null
      closed_by: null
      evidence_through: V00
  - id: H02
    event: Approached Atsuomi on his own initiative; entered the school on his recommendation
    occurred: before Y2V01
    disclosed: Y2V08 (Kanzaki; himself); Y3V04 (Nanase's file, with more)
    known_to_character: knows; the watcher's role is alleged by others
    evidence:
      - COTE:Y2V08:spine16:para0422
      - COTE:Y2V08:spine16:para0470
      - COTE:Y3V04:spine15:para0126 to COTE:Y3V04:spine15:para0131
    span:
      valid_from: Y2V01
      valid_until: null
      closed_by: null
      evidence_through: Y3V04
  - id: H03
    event: Calls Kiyotaka anonymously, warns him at his door, uses him against Yagami, then ends contact
    occurred: Y1 to Y2V07
    disclosed: Y2V06, Y2V07, Y2V08
    known_to_character: knows; admits he used him
    evidence:
      - COTE:Y2V06:spine17:para0247 to COTE:Y2V06:spine17:para0271
      - COTE:Y2V07:spine18:para0261 to COTE:Y2V07:spine18:para0290
    span:
      valid_from: Y2V06
      valid_until: null
      closed_by: null
      evidence_through: Y2V08
  - id: H04
    event: Gives Horikita the name of Nanase on condition of anonymity
    occurred: Y3V02
    disclosed: Y3V02
    known_to_character: knows
    evidence:
      - COTE:Y3V02:spine19:para0127 to COTE:Y3V02:spine19:para0221
    span:
      valid_from: Y3V02
      valid_until: null
      closed_by: null
      evidence_through: Y3V02
  - id: H05
    event: A 2-D pupil is expelled after Nanase's attempt on him; she says he caused it as a warning
    occurred: before Y3V04
    disclosed: Y3V04 (Nanase's claim)
    known_to_character: accused by Hōsen on a hunch; asks for grounds, objects to an accusation from imagination, then stops arguing without a plain denial
    evidence:
      - COTE:Y3V04:spine15:para0051 to COTE:Y3V04:spine15:para0055
      - COTE:Y3V05:spine14:para0058 to COTE:Y3V05:spine14:para0075
    span:
      valid_from: Y3V04
      valid_until: null
      closed_by: null
      evidence_through: Y3V05
  - id: H06
    event: Has Kiyotaka isolated for two days, talks with Hiyori, and says things to Nanase after which she breaks the isolation; that he intended this is her conclusion
    occurred: Y3V05
    disclosed: Y3V05
    known_to_character: knows; purpose beyond the isolation itself not stated
    evidence:
      - COTE:Y3V05:spine16:para0262 to COTE:Y3V05:spine16:para0271
      - COTE:Y3V05:spine16:para0770 to COTE:Y3V05:spine16:para0912
      - COTE:Y3V05:spine17:para0005 to COTE:Y3V05:spine17:para0116
    span:
      valid_from: Y3V05
      valid_until: null
      closed_by: null
      evidence_through: Y3V05
motives:
  - id: M01
    motive: 'In childhood (disclosed V00): help a dear friend by any means'
    protected_interest: A person he counts as his
    basis: SELF_REPORT
    yields_to:
      - Not shown
    evidence:
      - COTE:V00:spine56:para0102
      - COTE:V00:spine56:para0152
    span:
      valid_from: V00
      valid_until: null
      closed_by: null
      evidence_through: V00
  - id: M02
    motive: Live as an ordinary student
    protected_interest: His own school life
    basis: SELF_REPORT
    yields_to:
      - M03, by his own statement
    evidence:
      - COTE:Y2V08:spine16:para0470
      - COTE:Y2V07:spine18:para0289
    span:
      valid_from: Y2V07
      valid_until: null
      closed_by: null
      evidence_through: Y2V08
  - id: M03
    motive: Comply if Atsuomi gives an instruction
    protected_interest: Standing with a man he reveres
    basis: SELF_REPORT
    yields_to:
      - 'UNKNOWN: no order is shown'
    evidence:
      - COTE:Y2V08:spine16:para0474
    span:
      valid_from: Y2V08
      valid_until: null
      closed_by: null
      evidence_through: Y2V08
  - id: M04
    motive: Win Atsuomi's recognition; dislike of the son's higher rating
    protected_interest: Standing with Atsuomi
    basis: ATTRIBUTED_BY_OTHER
    yields_to:
      - His orders, according to Nanase
    evidence:
      - COTE:Y3V04:spine15:para0128 to COTE:Y3V04:spine15:para0132
    span:
      valid_from: Y3V04
      valid_until: null
      closed_by: null
      evidence_through: Y3V04
  - id: M05
    motive: Prevent further harm to his year-mates
    protected_interest: First-years who suffer from the hunt for Kiyotaka
    basis: SELF_REPORT
    yields_to:
      - His own economy of effort
    evidence:
      - COTE:Y2V06:spine17:para0270
      - COTE:Y2V07:spine18:para0263 to COTE:Y2V07:spine18:para0265
    span:
      valid_from: Y2V06
      valid_until: null
      closed_by: null
      evidence_through: Y2V07
  - id: M06
    motive: Interest in Hiyori, admitted because Kiyotaka put her above victory; he puts into words Nanase's suspicion that he isolated Kiyotaka to study her, and answers that isolation was not needed for that
    protected_interest: UNKNOWN
    basis: SELF_REPORT
    yields_to:
      - UNKNOWN
    evidence:
      - "COTE:Y3V05:spine17:para0055"
      - "COTE:Y3V05:spine17:para0060 to COTE:Y3V05:spine17:para0062"
    span:
      valid_from: Y3V05
      valid_until: null
      closed_by: null
      evidence_through: Y3V05
rules:
  - id: R01
    revises: null
    trigger: An insult or threat touches only himself
    appraisal: Not worth the effort
    competing_priorities:
      - pride
      - economy of effort
    winning_priority: Economy of effort
    response_family:
      - lets it pass
      - asks for grounds once
      - stops arguing
    excludes:
      - hitting back
      - pleading
      - showing hurt
    counterconditions:
      - A person he protects is involved
    alternatives:
      - Fear well hidden
      - Contempt
    characteristic_error: Leaves accusations standing that he might have answered
    relationship_scope: general
    mode: ORDINARY_DOMINANT
    support_class: STRONG_GENERALIZATION
    maturity: CANDIDATE_POLICY
    epistemic_status: ANALYTICAL_INFERENCE
    occurrences:
      - V00 cram school, reported
      - Y3V05 with Hōsen
    evidence:
      - COTE:V00:spine56:para0101 to COTE:V00:spine56:para0102
      - COTE:Y3V05:spine14:para0062 to COTE:Y3V05:spine14:para0075
      - COTE:Y3V05:spine14:para0083 to COTE:Y3V05:spine14:para0086
    counterevidence:
      - COTE:V00:spine56:para0073 to COTE:V00:spine56:para0081
    disconfirmed_by: He retaliates for an offence that concerns him alone
    span:
      valid_from: V00
      valid_until: null
      closed_by: null
      evidence_through: Y3V05
    tests: []
  - id: R02
    revises: null
    trigger: Someone stronger is about to use force on him
    appraisal: Force has a meaning that the setting can change
    competing_priorities:
      - safety
      - control of the outcome
    winning_priority: Control of the outcome
    response_family:
      - chooses or uses the place
      - lets himself be held
      - states the cost of the next step
      - invites the other to try
    excludes:
      - matching strength
      - running away
      - bluffing about his own fighting ability
    counterconditions:
      - The opponent does not care about consequences
      - 'Certainty that nothing is recorded: untested; in Y3V05 no witness or camera is in sight and he leaves open whether one exists'
    alternatives:
      - Real evidence prepared beforehand
      - Pure nerve
    characteristic_error: Stakes his body on the other's calculation
    relationship_scope: general
    mode: STRATEGIC_DOMINANT
    support_class: STRONG_GENERALIZATION
    maturity: CANDIDATE_POLICY
    epistemic_status: ANALYTICAL_INFERENCE
    occurrences:
      - V00 Nogi
      - Y3V05 Hōsen
    evidence:
      - COTE:V00:spine56:para0112 to COTE:V00:spine56:para0137
      - COTE:Y3V05:spine14:para0045 to COTE:Y3V05:spine14:para0115
    counterevidence:
      - COTE:V00:spine56:para0154
    disconfirmed_by: Faced with superior force he fights, flees or begs
    span:
      valid_from: V00
      valid_until: null
      closed_by: null
      evidence_through: Y3V05
    tests: []
  - id: R03
    revises: null
    trigger: He wants contact or information from someone who does not know him
    appraisal: Haste would show the intent
    competing_priorities:
      - speed
      - naturalness
    winning_priority: Naturalness
    response_family:
      - finds a true common ground
      - opens with a practical question
      - lets silences stand
      - delays the sharp question until the other relaxes
    excludes:
      - flattery
      - pressing before the other has relaxed
      - announcing the purpose
    counterconditions:
      - 'The other is already an informed opponent: he goes straight to the matter'
    alternatives:
      - Plain good manners
      - Shyness
    characteristic_error: Leaves an attentive observer able to see the design
    relationship_scope: general
    mode: MIXED
    support_class: BOUNDED_EXTRAPOLATION
    maturity: CANDIDATE_POLICY
    epistemic_status: ANALYTICAL_INFERENCE
    occurrences:
      - Y2V04.5 Horikita
      - Y3V05 Hiyori
    evidence:
      - COTE:Y2V04.5:spine16:para0455 to COTE:Y2V04.5:spine16:para0476
      - COTE:Y3V05:spine16:para0774 to COTE:Y3V05:spine16:para0912
    counterevidence:
      - COTE:Y3V02:spine19:para0127 to COTE:Y3V02:spine19:para0146
    disconfirmed_by: He opens with his real question to a stranger
    span:
      valid_from: Y2V04.5
      valid_until: null
      closed_by: null
      evidence_through: Y3V05
    tests: []
  - id: R04
    revises: null
    trigger: An opponent or useful person cares strongly for someone
    appraisal: That care makes the next act predictable
    competing_priorities:
      - direct action
      - letting the other act
    winning_priority: Letting the other act
    response_family:
      - supplies a warning or doubt that cannot be checked
      - names the choice as theirs
      - shows a true fact at the right moment
      - 'accepts harm to those used: Satō is threatened and lied to by Tsubaki in a plan that Kiyotaka ascribes to him (COTE:Y2V07:spine18:para0238 to COTE:Y2V07:spine18:para0256), Nanase is brought close to expulsion (Y3V05)'
    excludes:
      - ordering the target to act
      - asserting the feared thing as fact in his own words
    counterconditions:
      - A third party reads the bare situation
      - Speed of the other's reaction outruns the plan
    alternatives:
      - Coincidence read as design by Nanase and Kiyotaka
      - Direction from Atsuomi
    characteristic_error: Underrates the third person who interferes
    relationship_scope: general
    mode: STRATEGIC_DOMINANT
    support_class: STRONG_GENERALIZATION
    maturity: CANDIDATE_POLICY
    epistemic_status: ANALYTICAL_INFERENCE
    occurrences:
      - Y2V07 Kiyotaka against Yagami
      - Y3V05 Nanase
    evidence:
      - COTE:Y2V07:spine18:para0265 to COTE:Y2V07:spine18:para0270
      - COTE:Y3V05:spine17:para0065 to COTE:Y3V05:spine17:para0114
      - COTE:Y3V05:spine17:para0284
    counterevidence:
      - COTE:Y3V05:spine17:para0288 to COTE:Y3V05:spine17:para0289
      - COTE:Y2V07:spine18:para0234 to COTE:Y2V07:spine18:para0242
      - COTE:Y2V08:spine16:para0477 to COTE:Y2V08:spine16:para0478
    disconfirmed_by: He obtains such an act by command or open threat
    span:
      valid_from: Y2V07
      valid_until: null
      closed_by: null
      evidence_through: Y3V05
    tests: []
  - id: R05
    revises: null
    trigger: Someone asks for his purpose or his part
    appraisal: They are measuring what he knows
    competing_priorities:
      - frankness
      - control of knowledge
    winning_priority: Control of knowledge
    response_family:
      - returns a question
      - grants a part that costs nothing
      - '"さあな" or "そうかもな"'
      - withdraws a suggestion after making it
    excludes:
      - full confession
      - heated denial
    counterconditions:
      - Telling moves the other person as he wishes
      - 'Exposure would follow: he may mislead outright (Y3V02)'
    alternatives:
      - Habitual reserve
      - Instruction to keep silent
    characteristic_error: Partial truths make every later truth doubtful
    relationship_scope: general
    mode: MIXED
    support_class: DEMONSTRATED
    maturity: CANDIDATE_POLICY
    epistemic_status: ANALYTICAL_INFERENCE
    occurrences:
      - Y2V06 door
      - Y2V08 Sakayanagi
      - Y3V05 Hōsen
      - Y3V05 Nanase
    evidence:
      - COTE:Y2V06:spine17:para0260
      - COTE:Y2V08:spine16:para0466 to COTE:Y2V08:spine16:para0479
      - COTE:Y3V05:spine14:para0091 to COTE:Y3V05:spine14:para0100
      - COTE:Y3V05:spine17:para0074 to COTE:Y3V05:spine17:para0084
    counterevidence:
      - COTE:Y3V05:spine17:para0060 to COTE:Y3V05:spine17:para0065
    disconfirmed_by: He volunteers his whole purpose without gain
    span:
      valid_from: Y2V06
      valid_until: null
      closed_by: null
      evidence_through: Y3V05
    tests: []
  - id: R06
    revises: null
    trigger: He is invited into a public post or club
    appraisal: No interest
    competing_priorities:
      - reputation
      - free time
    winning_priority: Free time
    response_family:
      - declines at once and politely
      - returns to his friends
    excludes:
      - weighing it aloud
      - false promises to think about it
    counterconditions:
      - The matter affects his class or year and he can act behind others
    alternatives:
      - Concealment ordered or prudent
    characteristic_error: Leaves others to guess why
    relationship_scope: general
    mode: ORDINARY_DOMINANT
    support_class: BOUNDED_EXTRAPOLATION
    maturity: OBSERVED
    epistemic_status: ANALYTICAL_INFERENCE
    occurrences:
      - Y2V09
    evidence:
      - COTE:Y2V09:spine13:para0400 to COTE:Y2V09:spine13:para0415
    counterevidence:
      - COTE:Y3V05:spine16:para0262 to COTE:Y3V05:spine16:para0266
    disconfirmed_by: He accepts office for its own sake
    span:
      valid_from: Y2V09
      valid_until: null
      closed_by: null
      evidence_through: Y3V05
    tests: []
knowledge:
  - id: K01
    proposition: Kiyotaka is Atsuomi's son and the White Room students were sent against him
    state: knows
    route: UNKNOWN; close to Atsuomi
    from: UNKNOWN
    false_belief: false
    evidence:
      - COTE:Y2V06:spine17:para0262
      - COTE:Y2V07:spine18:para0265
      - COTE:Y2V08:spine16:para0470 to COTE:Y2V08:spine16:para0474
    span:
      valid_from: Y2V06
      valid_until: null
      closed_by: null
      evidence_through: Y2V08
  - id: K02
    proposition: Yagami caused the expulsion of a 1-C pupil
    state: knows
    route: UNKNOWN
    from: UNKNOWN
    false_belief: false
    evidence:
      - COTE:Y2V07:spine18:para0261
    span:
      valid_from: Y2V07
      valid_until: null
      closed_by: null
      evidence_through: Y2V07
  - id: K03
    proposition: Nanase tried to have him expelled and acts for Kiyotaka's sake
    state: knows
    route: says he inferred it from watching his year and from her plan
    from: own observation, by his account; Nanase doubts it
    false_belief: false
    evidence:
      - COTE:Y3V05:spine17:para0030 to COTE:Y3V05:spine17:para0037
    span:
      valid_from: Y3V05
      valid_until: null
      closed_by: null
      evidence_through: Y3V05
  - id: K04
    proposition: A small staff boat will leave shortly before the examination ends
    state: knows
    route: asked the school
    from: school staff
    false_belief: false
    evidence:
      - COTE:Y3V05:spine17:para0085 to COTE:Y3V05:spine17:para0094
      - COTE:Y3V05:spine17:para0103
    span:
      valid_from: Y3V05
      valid_until: null
      closed_by: null
      evidence_through: Y3V05
  - id: K05
    proposition: Kiyotaka hid Nanase's second telephone
    state: UNKNOWN
    route: not shown
    from: none
    false_belief: false
    evidence:
      - COTE:Y3V05:spine17:para0231 to COTE:Y3V05:spine17:para0236
    span:
      valid_from: Y3V05
      valid_until: null
      closed_by: null
      evidence_through: Y3V05
  - id: K06
    proposition: Six first-years were offered twenty million points for the expulsion of Kiyotaka
    state: knows
    route: Present at the meeting in the council room, according to Yagami
    from: Nagumo Miyabi
    false_belief: false
    evidence:
      - COTE:Y2V02:spine14:para0405 to COTE:Y2V02:spine14:para0415
    span:
      valid_from: Y2V02
      valid_until: null
      closed_by: null
      evidence_through: Y2V02
relationships:
  - id: D01
    toward: COTE_CHAR_AYANOKOJI_ATSUOMI
    trust: In Y2V08 devotion according to Kanzaki; as a child (V00) he judged him no sure ally
    leverage_and_dependence: Would follow an instruction, he says; none shown
    disclosure: Speaks of him as 先生
    refusal_capacity: 'UNKNOWN: untested'
    modifies:
      - M02
    evidence:
      - COTE:V00:spine56:para0182 to COTE:V00:spine56:para0184
      - COTE:Y2V08:spine16:para0422
      - COTE:Y2V08:spine16:para0470 to COTE:Y2V08:spine16:para0476
    span:
      valid_from: V00
      valid_until: null
      closed_by: null
      evidence_through: V00
  - id: D02
    toward: COTE_CHAR_AYANOKOJI_KIYOTAKA
    trust: Says neither enemy nor ally
    leverage_and_dependence: Has used him (Y2V07); has isolated him (Y3V05)
    disclosure: Plain in private, blank in public
    refusal_capacity: Full
    modifies:
      - R04
      - R05
    evidence:
      - COTE:Y2V06:spine17:para0260 to COTE:Y2V06:spine17:para0270
      - COTE:Y2V07:spine18:para0261 to COTE:Y2V07:spine18:para0289
      - COTE:Y2V09:spine13:para0395 to COTE:Y2V09:spine13:para0397
      - COTE:Y3V05:spine17:para0043 to COTE:Y3V05:spine17:para0065
    span:
      valid_from: Y2V06
      valid_until: null
      closed_by: null
      evidence_through: Y3V05
  - id: D03
    toward: COTE_CHAR_NANASE_TSUBASA
    trust: Opponent he takes seriously
    leverage_and_dependence: Knows what she will do for Kiyotaka
    disclosure: Tells her more than anyone, never the end of it
    refusal_capacity: Full
    modifies:
      - R04
    evidence:
      - COTE:Y3V05:spine17:para0025 to COTE:Y3V05:spine17:para0114
    span:
      valid_from: Y3V05
      valid_until: null
      closed_by: null
      evidence_through: Y3V05
  - id: D04
    toward: COTE_CHAR_SHIINA_HIYORI
    trust: Courteous interest; she counts him a new friend
    leverage_and_dependence: Knows more of her than she of him
    disclosure: Tastes yes, purpose no
    refusal_capacity: Full
    modifies:
      - R03
    evidence:
      - COTE:Y3V05:spine16:para0793 to COTE:Y3V05:spine16:para0912
      - COTE:Y3V05:spine18:para0124 to COTE:Y3V05:spine18:para0130
    span:
      valid_from: Y3V05
      valid_until: null
      closed_by: null
      evidence_through: Y3V05
  - id: D05
    toward: COTE_CHAR_HOSEN_KAZUOMI
    trust: None; impatience
    leverage_and_dependence: Weaker in body, freer in choice of ground
    disclosure: Grants his strength, nothing else
    refusal_capacity: Full
    modifies:
      - R01
      - R02
    evidence:
      - COTE:Y3V05:spine14:para0015 to COTE:Y3V05:spine14:para0119
      - COTE:Y3V02:spine19:para0214
    span:
      valid_from: Y3V02
      valid_until: null
      closed_by: null
      evidence_through: Y3V05
  - id: D06
    toward: COTE_CHAR_HORIKITA_SUZUNE
    trust: Polite, testing
    leverage_and_dependence: 'From Y3V02: holds her promise of anonymity'
    disclosure: Selective, once at least misleading
    refusal_capacity: Full
    modifies:
      - R03
      - R05
    evidence:
      - COTE:Y2V04.5:spine16:para0444 to COTE:Y2V04.5:spine16:para0485
      - COTE:Y3V02:spine19:para0127 to COTE:Y3V02:spine19:para0221
    span:
      valid_from: Y2V04.5
      valid_until: null
      closed_by: null
      evidence_through: Y3V02
  - id: D07
    toward: Classmates of 2-A and Fuji
    trust: Relied on by them; Fuji a dear friend in childhood
    leverage_and_dependence: They carry him, says Hōsen (Y3V05)
    disclosure: UNKNOWN
    refusal_capacity: UNKNOWN
    modifies:
      - M01
    evidence:
      - COTE:V00:spine56:para0084 to COTE:V00:spine56:para0086
      - COTE:V00:spine56:para0152
      - COTE:Y2V09:spine13:para0392 to COTE:Y2V09:spine13:para0404
      - COTE:Y3V05:spine14:para0052
    span:
      valid_from: V00
      valid_until: null
      closed_by: null
      evidence_through: Y3V05
ordinary_life:
  - id: P01
    item: Mystery novels whose logic holds to the end
    category: EXPLICIT_PREFERENCE
    audience_and_constraint: Said to Hiyori while approaching her on purpose; Amasawa judges it genuine
    occurrences: 1
    evidence:
      - COTE:Y3V05:spine16:para0820
      - COTE:Y3V05:spine16:para0848
      - COTE:Y3V05:spine16:para0896
    span:
      valid_from: Y3V05
      valid_until: null
      closed_by: null
      evidence_through: Y3V05
  - id: P02
    item: Hardly ever recommends books
    category: EXPLICIT_PREFERENCE
    audience_and_constraint: Said to Hiyori
    occurrences: 1
    evidence:
      - COTE:Y3V05:spine16:para0875
    span:
      valid_from: Y3V05
      valid_until: null
      closed_by: null
      evidence_through: Y3V05
  - id: P03
    item: Time with a small group of boys
    category: REPEATED_VOLUNTARY_CHOICE
    audience_and_constraint: Seen only in passing
    occurrences: 2
    evidence:
      - COTE:Y2V04.5:spine16:para0432
      - COTE:Y2V09:spine13:para0392 to COTE:Y2V09:spine13:para0404
    span:
      valid_from: Y2V04.5
      valid_until: null
      closed_by: null
      evidence_through: Y2V09
  - id: P04
    item: No training of the body, clubs or student council
    category: EXPLICIT_PREFERENCE
    audience_and_constraint: Said to Horikita and Hōsen
    occurrences: 2
    evidence:
      - COTE:Y2V09:spine13:para0411 to COTE:Y2V09:spine13:para0414
      - COTE:Y3V05:spine14:para0085
    span:
      valid_from: Y2V09
      valid_until: null
      closed_by: null
      evidence_through: Y3V05
  - id: P05
    item: Interest in politics as a child
    category: UNKNOWN
    audience_and_constraint: His father's report
    occurrences: 1
    evidence:
      - COTE:V00:spine56:para0209
    span:
      valid_from: V00
      valid_until: null
      closed_by: null
      evidence_through: V00
written_speech:
  - id: V01
    recipient_or_mode: Seniors face to face
    self_reference: 俺
    address: Surname with 先輩; 堀北生徒会長
    register: です/ます, even and short
    under_stress: No change seen
    would_be_wrong:
      - effusive thanks
      - slang
      - 僕 after childhood
    voice_coverage: unprofiled; two scenes with Horikita, one with Hiyori
    voice_permission: VOICE_PARAPHRASE_ONLY
    evidence:
      - COTE:Y2V04.5:spine16:para0444 to COTE:Y2V04.5:spine16:para0483
      - COTE:Y3V02:spine19:para0134 to COTE:Y3V02:spine19:para0221
      - COTE:Y3V05:spine16:para0793 to COTE:Y3V05:spine16:para0908
    span:
      valid_from: Y2V04.5
      valid_until: null
      closed_by: null
      evidence_through: Y3V05
  - id: V02
    recipient_or_mode: Opponents and the telephone
    self_reference: 俺
    address: おまえ; bare surname
    register: Plain, declarative, instructive; returns questions
    under_stress: Same sentences, no louder
    would_be_wrong:
      - swearing
      - shouting
      - boasts of strength
    voice_coverage: unprofiled; Kiyotaka, Sakayanagi, Hōsen, Nanase
    voice_permission: VOICE_PARAPHRASE_ONLY
    evidence:
      - COTE:Y2V06:spine17:para0249 to COTE:Y2V06:spine17:para0270
      - COTE:Y2V07:spine18:para0261 to COTE:Y2V07:spine18:para0289
      - COTE:Y2V08:spine16:para0459 to COTE:Y2V08:spine16:para0479
      - COTE:Y3V05:spine14:para0015 to COTE:Y3V05:spine14:para0119
      - COTE:Y3V05:spine17:para0008 to COTE:Y3V05:spine17:para0114
    span:
      valid_from: Y2V06
      valid_until: null
      closed_by: null
      evidence_through: Y3V05
  - id: V03
    recipient_or_mode: As a child
    self_reference: 僕
    address: 君; 神崎くん; 父さん
    register: Reasoning, a little superior
    under_stress: A calculated scream for help
    would_be_wrong:
      - 俺
    voice_coverage: unprofiled; one scene
    voice_permission: VOICE_PARAPHRASE_ONLY
    evidence:
      - COTE:V00:spine56:para0073 to COTE:V00:spine56:para0191
    span:
      valid_from: V00
      valid_until: V00
      closed_by: "V00: Entry to the school"
      evidence_through: V00
abilities:
  - id: A01
    capacity: Foreseeing how a person acts on what they care for
    demonstrated: true
    shown_in: Nogi, Kiyotaka against Yagami, Nanase
    limits: Interference by a third mind; speed
    willingness: High when a matter concerns him
    evidence:
      - COTE:V00:spine56:para0121 to COTE:V00:spine56:para0137
      - COTE:Y2V07:spine18:para0268 to COTE:Y2V07:spine18:para0270
      - COTE:Y3V05:spine17:para0081
      - COTE:Y3V05:spine17:para0288 to COTE:Y3V05:spine17:para0289
    span:
      valid_from: V00
      valid_until: null
      closed_by: null
      evidence_through: Y3V05
  - id: A02
    capacity: Persuasion across eight classes
    demonstrated: true
    shown_in: The handicap was accepted; the talks are not shown
    limits: UNKNOWN
    willingness: Late and selective
    evidence:
      - COTE:Y3V05:spine16:para0262 to COTE:Y3V05:spine16:para0271
    span:
      valid_from: Y3V05
      valid_until: null
      closed_by: null
      evidence_through: Y3V05
  - id: A03
    capacity: Study
    demonstrated: true
    shown_in: OAA academic A
    limits: UNKNOWN
    willingness: Does not display it
    evidence:
      - COTE:Y2V04.5:spine16:para0546 to COTE:Y2V04.5:spine16:para0548
      - COTE:Y2V09:spine13:para0408
    span:
      valid_from: Y2V04.5
      valid_until: null
      closed_by: null
      evidence_through: Y2V09
  - id: A04
    capacity: Physical strength
    demonstrated: true
    shown_in: OAA physical D-; body firmer than Hōsen expected
    limits: 'LIMITATION: far below fighters'
    willingness: 'None: no taste for it'
    evidence:
      - COTE:Y2V04.5:spine16:para0546 to COTE:Y2V04.5:spine16:para0548
      - COTE:Y3V05:spine14:para0085
      - COTE:Y3V05:spine14:para0104
    span:
      valid_from: Y2V04.5
      valid_until: null
      closed_by: null
      evidence_through: Y3V05
  - id: A05
    capacity: Noticing observers
    demonstrated: true
    shown_in: Atsuomi, Horikita, Hōsen's classmate
    limits: Does not visibly notice Amasawa in the library
    willingness: Constant
    evidence:
      - COTE:V00:spine56:para0179 to COTE:V00:spine56:para0184
      - COTE:Y2V04.5:spine16:para0461 to COTE:Y2V04.5:spine16:para0472
      - COTE:Y3V05:spine14:para0031
    span:
      valid_from: V00
      valid_until: null
      closed_by: null
      evidence_through: Y3V05
stress:
  - id: T01
    load: Held by the collar by a much stronger boy
    observed_change: None in voice, gaze or argument
    recovery: Straightens his collar and answers the last remark
    singular: false
    evidence:
      - COTE:V00:spine56:para0122 to COTE:V00:spine56:para0134
      - COTE:Y3V05:spine14:para0082 to COTE:Y3V05:spine14:para0119
    span:
      valid_from: V00
      valid_until: null
      closed_by: null
      evidence_through: Y3V05
  - id: T02
    load: Outcome faster than planned
    observed_change: Admits surprise in one sentence
    recovery: Immediate
    singular: true
    evidence:
      - COTE:Y2V07:spine18:para0270
    span:
      valid_from: Y2V07
      valid_until: null
      closed_by: null
      evidence_through: Y2V07
negative_constraints:
  - id: N01
    unlikely: Returning violence
    basis: REFUSAL
    scope: Threat to himself
    evidence:
      - COTE:Y3V05:spine14:para0085
      - COTE:V00:spine56:para0118
    span:
      valid_from: V00
      valid_until: null
      closed_by: null
      evidence_through: Y3V05
  - id: N02
    unlikely: Taking a public office for its own sake
    basis: REFUSAL
    scope: Student council and clubs
    evidence:
      - COTE:Y2V09:spine13:para0411 to COTE:Y2V09:spine13:para0414
    span:
      valid_from: Y2V09
      valid_until: null
      closed_by: null
      evidence_through: Y2V09
  - id: N03
    unlikely: Arguing with someone whose mind is made up
    basis: AVERSION
    scope: Hōsen
    evidence:
      - COTE:Y3V05:spine14:para0074
    span:
      valid_from: Y3V05
      valid_until: null
      closed_by: null
      evidence_through: Y3V05
  - id: N04
    unlikely: Appealing to family rank
    basis: REFUSAL
    scope: Childhood quarrel
    evidence:
      - COTE:V00:spine56:para0105 to COTE:V00:spine56:para0107
    span:
      valid_from: V00
      valid_until: null
      closed_by: null
      evidence_through: V00
counterexamples:
  - id: X01
    against: R05
    conduct: Tells Horikita he has never spoken directly with Kiyotaka and has no information about him
    resolution: Counts against any claim that he never states falsehood; he had spoken with Kiyotaka at Y2V06 and Y2V07
    evidence:
      - COTE:Y3V02:spine19:para0163 to COTE:Y3V02:spine19:para0175
      - COTE:Y2V08:spine16:para0470 to COTE:Y2V08:spine16:para0479
    span:
      valid_from: Y3V02
      valid_until: null
      closed_by: null
      evidence_through: Y3V02
  - id: X04
    against: R05
    conduct: Gives Hiyori a feigned pretext about the book
    resolution: Counts against any claim that he never states falsehood; he calls the library meeting a feigned coincidence
    evidence:
      - COTE:Y3V05:spine17:para0062
    span:
      valid_from: Y3V05
      valid_until: null
      closed_by: null
      evidence_through: Y3V05
  - id: X02
    against: M05
    conduct: Nanase says he drove an uninvolved pupil to expulsion
    resolution: Unproven; if true, care for his year is limited or gone
    evidence:
      - COTE:Y3V04:spine15:para0055
    span:
      valid_from: Y3V04
      valid_until: null
      closed_by: null
      evidence_through: Y3V04
  - id: X03
    against: R03
    conduct: Summons Horikita by anonymous message, then admits it at once
    resolution: Indirect approach, direct once face to face
    evidence:
      - COTE:Y3V02:spine19:para0127 to COTE:Y3V02:spine19:para0134
    span:
      valid_from: Y3V02
      valid_until: null
      closed_by: null
      evidence_through: Y3V02
scenario_permissions:
  - id: Q01
    domain: Canonical encounters with Horikita, Hiyori, Hōsen, Nanase
    permission: PORTABLE_BOUNDED
    voice_permission: VOICE_PARAPHRASE_ONLY
    reason: Several full dialogues; purpose must stay unstated
    span:
      valid_from: Y3V05
      valid_until: null
      closed_by: null
      evidence_through: Y3V05
  - id: Q02
    domain: Ordinary social scene with friends
    permission: CONTEXT_ANCHORED
    voice_permission: VOICE_REGISTER_ONLY
    reason: Only glimpses; no friend is characterized
    span:
      valid_from: Y3V05
      valid_until: null
      closed_by: null
      evidence_through: Y3V05
  - id: Q03
    domain: High-stakes strategy
    permission: PORTABLE_BOUNDED
    voice_permission: VOICE_PARAPHRASE_ONLY
    reason: R02 and R04 shown twice each; do not supply Atsuomi's orders
    span:
      valid_from: Y3V05
      valid_until: null
      closed_by: null
      evidence_through: Y3V05
  - id: Q04
    domain: Intimate or romantic scene
    permission: ABSTAIN_CHARACTER_SPECIFIC
    voice_permission: VOICE_ABSTAIN
    reason: Nothing depicted; no sexual scenarios; his interest in Hiyori is explained through Kiyotaka
    span:
      valid_from: Y3V05
      valid_until: null
      closed_by: null
      evidence_through: Y3V05
  - id: Q05
    domain: Transfer to another setting
    permission: STRUCTURAL_ONLY
    voice_permission: VOICE_REGISTER_ONLY
    reason: Method transfers; motive is not known
    span:
      valid_from: Y3V05
      valid_until: null
      closed_by: null
      evidence_through: Y3V05
abstention:
  - id: B01
    question: What does he want with Kiyotaka?
    missing_evidence: Any interior or unforced statement
    gate: null
    would_resolve: A scene from his viewpoint or with Atsuomi
    span:
      valid_from: Y3V05
      valid_until: null
      closed_by: null
      evidence_through: Y3V05
  - id: B02
    question: What did he want to learn about Hiyori?
    missing_evidence: His conclusion from the talk
    gate: null
    would_resolve: A later use of what he learned
    span:
      valid_from: Y3V05
      valid_until: null
      closed_by: null
      evidence_through: Y3V05
  - id: B03
    question: Did he cause the 2-D expulsion?
    missing_evidence: Any account other than Nanase's
    gate: null
    would_resolve: Testimony of the expelled boy or his own
    span:
      valid_from: Y3V05
      valid_until: null
      closed_by: null
      evidence_through: Y3V05
  - id: B04
    question: Whom would he choose if Atsuomi and his school life collided?
    missing_evidence: An actual order
    gate: null
    would_resolve: A scene of instruction and response
    span:
      valid_from: Y3V05
      valid_until: null
      closed_by: null
      evidence_through: Y3V05
```
