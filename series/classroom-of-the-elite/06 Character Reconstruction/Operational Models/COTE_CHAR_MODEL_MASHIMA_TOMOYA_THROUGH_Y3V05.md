---
title: "Mashima Tomoya: reconstruction model through Year 3 Volume 5"
series: "Classroom of the Elite / ようこそ実力至上主義の教室へ"
artifact_type: character_reconstruction_model
status: active_provisional
authority_state: accepted_at_boundary_Y3V05
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
character_id: COTE_CHAR_MASHIMA_TOMOYA
source_boundary: Y3V05
model_version: '1.0'
basis_commit: 7e748fb0688baec7d2b4a1b2f84ee46babbae1cb
calibration: NOT_CALIBRATED_BEYOND_Y2SL
validation_status: "Reviewed against the source by a non-author; sealed probe results and limits in COTE_CHARACTER_VALIDATION_RECORD.md"
do_not_use_as_literary_evidence: true
created_at: '2026-12-22'
---

# Mashima Tomoya: operational model

Mashima Tomoya is homeroom teacher of the class that begins as Class A and that Ayanokōji Kiyotaka joins in Year 3. Before using any rule, decide three things: whether the matter is danger or fraud, whether a valid approval already exists, and whether an old friend is the offender. The office speaks in rules, the person in small care and occasional slips. The gym scenes come through a comic narrator and should be weighted accordingly.

```yaml
identity:
  character_id: COTE_CHAR_MASHIMA_TOMOYA
  names:
    ja: 真嶋智也
    romanized: Mashima Tomoya
    aliases:
    - 真嶋
    - 真嶋先生
    - 真嶋くん
  given_name_status: not attested in the 35 source texts; carried from the repository registry
  registry_entity_id: null
  monograph: "../../05 Character Monographs/COTE_CHAR_MONOGRAPH_MASHIMA_TOMOYA_THROUGH_Y3V05.md"
source_boundary:
  admitted_through: Y3V05
  excluded:
  - 'Y1FF and Y2SL guidebooks: not used'
  inspection_lanes:
  - TEXT
  interior_access: A few sentences in Y1V10 spine18, Y1V11 spine12, Y1V11.5 spine12 and Y2V04.5 spine16; close outside view in Y2V11 spine20; otherwise the narration of Ayanokōji Kiyotaka
  analyst_exposure: All 35 texts searched by surname; the main scenes read in full, rule explanations sampled
envelope:
  behavioral_breadth: narrow_diagnostic
  temporal_continuity: robust
  relationship_coverage: specific_deep
  motive_access: direct
  ordinary_life: present
  stress: present
  written_voice: unprofiled
  negative_constraints: some
states:
- id: S-Y1
  selector: '@Y1'
  polity: Homeroom teacher of first-year Class A
  role: Teacher, exam announcer, coordinator of the year
  self_conception: A teacher who must keep what he teaches
  dominant_tensions:
  - Protection of students against rules he must execute
  - Proper distance against curiosity
  changes_from_prior: []
  span:
    valid_from: Y1V03
    valid_until: Y1V11.5
    closed_by: Y2V01
    evidence_through: Y1V11.5
- id: S-Y2
  selector: '@Y2'
  polity: Homeroom teacher of second-year Class A, which falls at the end of the year
  role: Teacher; until Y2V04 quiet ally against Tsukishiro; in Y2V11 witness of the wager
  self_conception: Someone leaving an inadequate self behind to become a fine teacher (disclosed in Y2V09.5)
  dominant_tensions:
  - Loyalty to two estranged friends against fairness
  - From Y2V09.5 private attraction against his rule of distance
  changes_from_prior:
  - what: Supplies Ayanokōji with information against Tsukishiro
    change_cause: RELATIONSHIP
    evidence:
    - COTE:Y1V11.5:spine12:para0783
    - COTE:Y2V03:spine18:para0298 to COTE:Y2V03:spine18:para0319
  - what: Private life and self-doubt become visible
    change_cause: REVEALED_NOT_NEW
    evidence:
    - COTE:Y2V09.5:spine12:para0205
    - COTE:Y2V09.5:spine12:para0258 to COTE:Y2V09.5:spine12:para0289
  - what: Class demoted and its leader gone
    change_cause: CONTEXT
    evidence:
    - COTE:Y2V12.5:spine16:para0127 to COTE:Y2V12.5:spine16:para0129
  span:
    valid_from: Y2V01
    valid_until: Y2V12.5
    closed_by: Y3V01
    evidence_through: Y2V12.5
- id: S-Y3V04
  selector: '@Y3V04'
  polity: Homeroom teacher of the class Ayanokōji joins
  role: Teacher and exam announcer
  self_conception: UNKNOWN
  dominant_tensions:
  - Student initiative against what the rules allow him to accept (Y3V03)
  changes_from_prior:
  - what: Ayanokōji becomes his own pupil
    change_cause: ROLE
    evidence:
    - COTE:Y3V01:spine14:para0004 to COTE:Y3V01:spine14:para0053
  span:
    valid_from: Y3V01
    valid_until: Y3V04
    closed_by: Y3V05
    evidence_through: Y3V03
- id: S-Y3V05
  selector: '@Y3V05'
  polity: Homeroom teacher of third-year Class C
  role: Executes Ayanokōji's isolation and looks after him in it
  self_conception: UNKNOWN
  dominant_tensions:
  - Exact execution against considerateness
  changes_from_prior:
  - what: 'LIMITATION: no change of character shown, only a new occasion'
    change_cause: CONTEXT
    evidence:
    - COTE:Y3V05:spine12:para0953 to COTE:Y3V05:spine12:para0961
    - COTE:Y3V05:spine15:para0429 to COTE:Y3V05:spine15:para0500
  span:
    valid_from: Y3V05
    valid_until: null
    closed_by: null
    evidence_through: Y3V05
history:
- id: H01
  event: Attends this school with Chabashira and Hoshinomiya and sits the exam that divided them
  occurred: about eleven years before Y2V04.5
  disclosed: Y1V04, Y2V04.5
  known_to_character: knows
  evidence:
  - COTE:Y1V04:spine23:para0009
  - COTE:Y2V04.5:spine16:para0270
  - COTE:Y2V04.5:spine16:para0339
  span:
    valid_from: about eleven years before Y2V04.5
    valid_until: null
    closed_by: null
    evidence_through: Y2V04.5
- id: H02
  event: Protests alone against the forced vote, loses, then announces its result to his class
  occurred: Y1V11 spine12 (earlier in time), Y1V10
  disclosed: Y1V10, Y1V11
  known_to_character: knows
  evidence:
  - COTE:Y1V11:spine12:para0014 to COTE:Y1V11:spine12:para0058
  - COTE:Y1V10:spine18:para0095 to COTE:Y1V10:spine18:para0162
  span:
    valid_from: Y1V11 spine12 (earlier in time), Y1V10
    valid_until: null
    closed_by: null
    evidence_through: Y1V11
- id: H03
  event: Declares a judo bout forfeit to avoid danger; his pay is cut
  occurred: Y1V11
  disclosed: Y1V11, Y1V11.5
  known_to_character: knows; will not tell the students
  evidence:
  - COTE:Y1V11:spine19:para0065 to COTE:Y1V11:spine19:para0067
  - COTE:Y1V11.5:spine12:para0784 to COTE:Y1V11.5:spine12:para0801
  span:
    valid_from: Y1V11
    valid_until: null
    closed_by: null
    evidence_through: Y1V11.5
- id: H04
  event: Agrees to act against Tsukishiro and in Y2V04 comes to the beach
  occurred: Y1V11.5 to Y2V04
  disclosed: Y1V11.5 to Y2V04
  known_to_character: knows; not told everything about Ayanokōji
  evidence:
  - COTE:Y1V11.5:spine12:para0762 to COTE:Y1V11.5:spine12:para0804
  - COTE:Y2V04:spine18:para1229 to COTE:Y2V04:spine18:para1277
  span:
    valid_from: Y1V11.5 to Y2V04
    valid_until: null
    closed_by: null
    evidence_through: Y2V04
- id: H05
  event: Steps between Yagami and Ryūen and is beaten down; accepts the outsiders' silence order
  occurred: Y2V07
  disclosed: Y2V07
  known_to_character: knows
  evidence:
  - COTE:Y2V07:spine17:para0437 to COTE:Y2V07:spine17:para0474
  span:
    valid_from: Y2V07
    valid_until: null
    closed_by: null
    evidence_through: Y2V07
- id: H06
  event: Asks Ayanokōji to find out about Akiyama
  occurred: Y2V09.5
  disclosed: Y2V09.5
  known_to_character: knows
  evidence:
  - COTE:Y2V09.5:spine12:para0258 to COTE:Y2V09.5:spine12:para0300
  span:
    valid_from: Y2V09.5
    valid_until: null
    closed_by: null
    evidence_through: Y2V09.5
- id: H07
  event: Witnesses the expulsion wager and reports it to the chairman
  occurred: Y2V11, before the final exam
  disclosed: Y2V11, Y2V12.5
  known_to_character: knows
  evidence:
  - COTE:Y2V11:spine20:para0278 to COTE:Y2V11:spine20:para0313
  - COTE:Y2V12.5:spine17:para0016
  span:
    valid_from: Y2V11, before the final exam
    valid_until: null
    closed_by: null
    evidence_through: Y2V12.5
- id: H08
  event: Hears Hoshinomiya's offence and proposes delay
  occurred: Y2V12.5
  disclosed: Y2V12.5
  known_to_character: knows
  evidence:
  - COTE:Y2V12.5:spine15:para0278 to COTE:Y2V12.5:spine15:para0292
  - COTE:Y2V12.5:spine15:para0343 to COTE:Y2V12.5:spine15:para0348
  - COTE:Y2V12.5:spine15:para0430 to COTE:Y2V12.5:spine15:para0434
  span:
    valid_from: Y2V12.5
    valid_until: null
    closed_by: null
    evidence_through: Y2V12.5
- id: H09
  event: Carries out Ayanokōji's isolation and brings him dinner
  occurred: Y3V05
  disclosed: Y3V05
  known_to_character: knows
  evidence:
  - COTE:Y3V05:spine12:para0953 to COTE:Y3V05:spine12:para1008
  - COTE:Y3V05:spine15:para0429 to COTE:Y3V05:spine15:para0500
  - COTE:Y3V05:spine18:para0027 to COTE:Y3V05:spine18:para0036
  span:
    valid_from: Y3V05
    valid_until: null
    closed_by: null
    evidence_through: Y3V05
motives:
- id: M01
  motive: Stop danger to students and correct fraud
  protected_interest: Student safety; honest examination
  basis: SELF_REPORT
  yields_to:
  - Duly authorised measures, after objection
  span:
    valid_from: Y1V11
    valid_until: null
    closed_by: null
    evidence_through: Y1V11.5
  evidence:
  - COTE:Y1V11.5:spine12:para0783
  - COTE:Y1V11.5:spine12:para0801
  - COTE:Y1V11:spine19:para0065 to COTE:Y1V11:spine19:para0067
- id: M02
  motive: Keep a proper distance
  protected_interest: Fairness, and protection from his own involvement
  basis: SELF_REPORT
  yields_to:
  - Curiosity
  - Consideration
  - M04 (from Y2V09.5)
  span:
    valid_from: Y1V11.5
    valid_until: null
    closed_by: null
    evidence_through: Y2V12.5
  evidence:
  - COTE:Y1V11.5:spine12:para0892
  - COTE:Y2V07:spine12:para0051
  - COTE:Y2V12.5:spine15:para0241
- id: M03
  motive: Keep peace with and between two old friends
  protected_interest: The friendship and the running of the school
  basis: ENACTED
  yields_to:
  - Explicit fraud, as far as naming it (Y2V12.5)
  span:
    valid_from: Y1V04
    valid_until: null
    closed_by: null
    evidence_through: Y2V12.5
  evidence:
  - COTE:Y1V04:spine23:para0032
  - COTE:Y1V11:spine12:para0109 to COTE:Y1V11:spine12:para0114
  - COTE:Y2V09.5:spine12:para0289
  - COTE:Y2V12.5:spine15:para0287
  - COTE:Y2V12.5:spine15:para0434
- id: M04
  motive: Be liked by Akiyama
  protected_interest: A private hope
  basis: SELF_REPORT
  yields_to:
  - Secrecy before colleagues
  span:
    valid_from: Y2V09.5
    valid_until: null
    closed_by: null
    evidence_through: Y2V12.5
  evidence:
  - COTE:Y2V09.5:spine12:para0263 to COTE:Y2V09.5:spine12:para0268
  - COTE:Y2V12.5:spine15:para0245 to COTE:Y2V12.5:spine15:para0252
- id: M05
  motive: Become a better teacher than he feels he has been
  protected_interest: Self-respect
  basis: SELF_REPORT
  yields_to: []
  span:
    valid_from: Y2V09.5
    valid_until: null
    closed_by: null
    evidence_through: Y2V09.5
  evidence:
  - COTE:Y2V09.5:spine12:para0205
rules:
- id: R01
  revises: null
  trigger: A student is in physical danger, or an exam is said to be falsified
  appraisal: This is what a teacher is for
  competing_priorities:
  - M01
  - own position
  winning_priority: M01
  response_family:
  - asks for proof where there is time
  - intervenes in person or by ruling
  - accepts the penalty without telling students
  excludes:
  - ignoring it to protect his salary
  - advertising the sacrifice
  counterconditions:
  - No proof is offered
  - A lawful superior takes the matter over
  alternatives:
  - Rigid moral habit
  - Loyalty to his year
  characteristic_error: May press further than his position can bear
  relationship_scope: general
  mode: ACUTE_STRESS
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences:
  - Y1V11 forfeit
  - Y1V11.5 alliance
  - Y2V07 intervention
  evidence:
  - COTE:Y1V11:spine19:para0065 to COTE:Y1V11:spine19:para0067
  - COTE:Y1V11.5:spine12:para0690 to COTE:Y1V11.5:spine12:para0707
  - COTE:Y1V11.5:spine12:para0783 to COTE:Y1V11.5:spine12:para0804
  - COTE:Y2V07:spine17:para0437 to COTE:Y2V07:spine17:para0443
  counterevidence:
  - COTE:Y2V07:spine17:para0470 to COTE:Y2V07:spine17:para0474
  disconfirmed_by: He sees clear physical danger to a student and stands by
  span:
    valid_from: Y1V11
    valid_until: null
    closed_by: null
    evidence_through: Y2V07
  tests: []
- id: R02
  revises: null
  trigger: A harsh measure has been validly approved
  appraisal: I may object, I may not undo it
  competing_priorities:
  - M01
  - office
  winning_priority: Office
  response_family:
  - questions or protests if there is someone to address, on the ground that the measure is unfair to students or breaks with the school's practice
  - when a decision surprises him, asks whether its content was checked and properly approved, and drops his objection if it was
  - checks that everyone understands
  - executes to the letter
  - adds a small practical kindness
  excludes:
  - sabotage
  - pretending there is hope
  - open criticism of the measure to students
  counterconditions:
  - 'Someone above him may still listen: he reports (Y2V11)'
  alternatives:
  - Resignation
  - Belief that rules protect students in the long run
  characteristic_error: Treats a valid procedure as the end of his responsibility
  relationship_scope: general
  mode: ORDINARY_DOMINANT
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences:
  - Y1V10 vote result
  - Y2V11 wager
  - Y3V04 token exam, no objection shown
  - Y3V05 isolation
  evidence:
  - "COTE:Y1V11:spine12:para0023 to COTE:Y1V11:spine12:para0045"
  - "COTE:Y3V05:spine12:para0946 to COTE:Y3V05:spine12:para0956"
  - COTE:Y3V04:spine12:para0053 to COTE:Y3V04:spine12:para0056
  - COTE:Y1V11:spine12:para0033 to COTE:Y1V11:spine12:para0058
  - COTE:Y1V10:spine18:para0099 to COTE:Y1V10:spine18:para0162
  - COTE:Y2V11:spine20:para0290 to COTE:Y2V11:spine20:para0313
  - COTE:Y3V05:spine12:para0953 to COTE:Y3V05:spine12:para1006
  - COTE:Y3V05:spine15:para0432 to COTE:Y3V05:spine15:para0448
  counterevidence:
  - COTE:Y1V11:spine19:para0065 to COTE:Y1V11:spine19:para0067
  disconfirmed_by: He refuses to execute a validly approved measure that involves no danger or fraud
  span:
    valid_from: Y1V10
    valid_until: null
    closed_by: null
    evidence_through: Y3V05
  tests: []
- id: R03
  revises: null
  trigger: Chabashira or Hoshinomiya breaks decency or a rule
  appraisal: A failure I would rather not have to report
  competing_priorities:
  - M01
  - M03
  winning_priority: Containment
  response_family:
  - warns her
  - keeps it among those present
  - shifts to polite official speech
  - proposes time
  excludes:
  - denouncing her at once
  - taking one friend's side against the other
  counterconditions:
  - Outsiders such as Sakagami press for proof
  alternatives:
  - Ordinary collegial discretion
  - A sound judgment that pressure would harden her
  characteristic_error: Mistakes a pause for a solution
  relationship_scope: COTE_CHAR_CHABASHIRA_SAE; COTE_CHAR_HOSHINOMIYA_CHIE
  mode: MIXED
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences:
  - Y1V04 group placement
  - Y1V11 quarrel
  - Y2V12.5 interference
  evidence:
  - COTE:Y1V04:spine23:para0032
  - COTE:Y1V11:spine12:para0109 to COTE:Y1V11:spine12:para0131
  - COTE:Y2V12.5:spine15:para0283 to COTE:Y2V12.5:spine15:para0292
  - COTE:Y2V12.5:spine15:para0430 to COTE:Y2V12.5:spine15:para0434
  counterevidence:
  - COTE:Y2V12.5:spine15:para0343 to COTE:Y2V12.5:spine15:para0348
  disconfirmed_by: He reports one of them without first offering a way back
  span:
    valid_from: Y1V04
    valid_until: null
    closed_by: null
    evidence_through: Y2V12.5
  tests: []
- id: R04
  revises: null
  trigger: He is alone with a student he trusts and the business is nearly done
  appraisal: Here is a person, not only a pupil
  competing_priorities:
  - M02
  - curiosity or care
  winning_priority: Curiosity or care for a moment, then M02
  response_family:
  - asks or mentions something outside his office
  - notices
  - withdraws it with a brief formula
  excludes:
  - pressing after he has withdrawn
  - leaking something decisive by accident
  counterconditions:
  - Other teachers or students are present
  - He is asked directly for restricted information
  alternatives:
  - A deliberate hint disguised as a slip
  characteristic_error: Lets the information out before the rule catches it
  relationship_scope: COTE_CHAR_AYANOKOJI_KIYOTAKA
  mode: ORDINARY_DOMINANT
  support_class: STRONG_GENERALIZATION
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences:
  - Y2V07 question about Chabashira
  - Y3V05 one evening visit, two slips (a disagreement; the class deputy)
  evidence:
  - COTE:Y2V07:spine12:para0076 to COTE:Y2V07:spine12:para0082
  - COTE:Y3V05:spine15:para0462 to COTE:Y3V05:spine15:para0467
  - COTE:Y3V05:spine15:para0480 to COTE:Y3V05:spine15:para0484
  counterevidence:
  - COTE:Y3V03:spine14:para0347
  - COTE:Y3V05:spine18:para0031 to COTE:Y3V05:spine18:para0032
  disconfirmed_by: Repeated long private talks with no such lapse, or proof that the slips were planned
  span:
    valid_from: Y2V07
    valid_until: null
    closed_by: null
    evidence_through: Y3V05
  tests: []
- id: R05
  revises: null
  trigger: A student brings a rule question or asks him to accept something
  appraisal: Answer what the rule allows, neither more nor less
  competing_priorities:
  - student's wish
  - rule
  winning_priority: Rule
  response_family:
  - asks whether he is serious
  - grants a reasoned point
  - states the limit
  - leaves the decision to the students
  excludes:
  - bending an exam rule as a favour
  - mocking a reasoned request
  counterconditions:
  - The request touches safety
  alternatives:
  - Self-protection by procedure
  characteristic_error: Can sound indifferent when he is not
  relationship_scope: students
  mode: ORDINARY_DOMINANT
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences:
  - Y1V03 objection granted
  - Y2V07 festival rule
  - Y3V03 refusal
  evidence:
  - COTE:Y1V03:spine15:para0061 to COTE:Y1V03:spine15:para0065
  - COTE:Y2V07:spine12:para0047 to COTE:Y2V07:spine12:para0073
  - COTE:Y3V03:spine14:para0343 to COTE:Y3V03:spine14:para0353
  counterevidence:
  - COTE:Y1V11:spine19:para0065 to COTE:Y1V11:spine19:para0067
  - COTE:Y3V02:spine13:para0036 to COTE:Y3V02:spine13:para0048
  disconfirmed_by: He fixes an outcome for a student against the current rule
  span:
    valid_from: Y1V03
    valid_until: null
    closed_by: null
    evidence_through: Y3V03
  tests: []
- id: R06
  revises: null
  trigger: Akiyama is mentioned or present
  appraisal: An exception to my own principle
  competing_priorities:
  - M02
  - M04
  winning_priority: M04
  response_family:
  - stiff candour
  - delegates inquiry to a trusted student
  - drops a reprimand
  - covers it before colleagues
  excludes:
  - easy flirtation
  - discussing it with the other teachers
  counterconditions:
  - The occasion is grave or crowded
  alternatives:
  - Comic exaggeration by the narrator
  - 'Special to Akiyama, not inexperience in general: in Y1V04 Hoshinomiya says he was seen on a date, asks about a new girlfriend and calls him fickle; he gives no answer (COTE:Y1V04:spine23:para0011)'
  characteristic_error: Places himself in a student's debt
  relationship_scope: Akiyama (gym staff); COTE_CHAR_AYANOKOJI_KIYOTAKA
  mode: MIXED
  support_class: BOUNDED_EXTRAPOLATION
  maturity: OBSERVED
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences:
  - Y2V09.5 request
  - Y2V12.5 dropped lecture
  evidence:
  - COTE:Y2V09.5:spine12:para0245 to COTE:Y2V09.5:spine12:para0300
  - COTE:Y2V12.5:spine15:para0241 to COTE:Y2V12.5:spine15:para0252
  counterevidence:
  - COTE:Y2V12.5:spine15:para0447
  disconfirmed_by: He refuses the information on principle
  span:
    valid_from: Y2V09.5
    valid_until: null
    closed_by: null
    evidence_through: Y2V12.5
  tests: []
knowledge:
- id: K01
  proposition: Tsukishiro interferes with examinations to expel Ayanokōji
  state: half believes in Y1V11.5; by Y2V03 acts on it
  route: the reception-room talk, in Y2V04 the beach
  from: Ayanokōji, Sakayanagi Arisu, Chairman Sakayanagi
  false_belief: false
  evidence:
  - COTE:Y1V11.5:spine12:para0783
  - COTE:Y1V11.5:spine12:para0879
  - COTE:Y2V04:spine18:para1247 to COTE:Y2V04:spine18:para1277
  span:
    valid_from: Y1V11.5
    valid_until: null
    closed_by: null
    evidence_through: Y2V04
- id: K02
  proposition: Ayanokōji's background
  state: knows that he has not been told everything
  route: inference
  from: own judgment
  false_belief: false
  evidence:
  - COTE:Y1V11.5:spine12:para0709
  - COTE:Y1V11.5:spine12:para0762
  span:
    valid_from: Y1V11.5
    valid_until: null
    closed_by: null
    evidence_through: Y1V11.5
- id: K03
  proposition: What changed Chabashira in the unanimous vote exam
  state: does not know; asks and withdraws
  route: own observation of her
  from: colleagues' talk
  false_belief: false
  evidence:
  - COTE:Y2V07:spine12:para0076 to COTE:Y2V07:spine12:para0082
  span:
    valid_from: Y2V07
    valid_until: null
    closed_by: null
    evidence_through: Y2V07
- id: K04
  proposition: Hoshinomiya tried to use a student against Chabashira's class
  state: heard it himself
  route: telephone line kept open
  from: Ayanokōji's arrangement
  false_belief: false
  evidence:
  - COTE:Y2V12.5:spine15:para0312 to COTE:Y2V12.5:spine15:para0316
  - COTE:Y2V12.5:spine15:para0343 to COTE:Y2V12.5:spine15:para0348
  span:
    valid_from: Y2V12.5
    valid_until: null
    closed_by: null
    evidence_through: Y2V12.5
- id: K05
  proposition: How Akiyama feels about him
  state: not shown to know
  route: none
  from: none
  false_belief: false
  evidence:
  - COTE:Y3V02:spine18:para0135 to COTE:Y3V02:spine18:para0138
  span:
    valid_from: Y3V02
    valid_until: null
    closed_by: null
    evidence_through: Y3V02
relationships:
- id: D01
  toward: COTE_CHAR_AYANOKOJI_KIYOTAKA
  trust: Trusts his discretion; in Y1V11.5 only half believes his case
  leverage_and_dependence: 'Mashima holds office over him; from Y2V09.5 Ayanokōji also holds his confidence about Akiyama'
  disclosure: Unusually high for a teacher
  refusal_capacity: Refuses rule-breaking requests plainly
  modifies:
  - R04
  - R06
  span:
    valid_from: Y1V11.5
    valid_until: null
    closed_by: null
    evidence_through: Y3V05
  evidence:
  - COTE:Y1V11.5:spine12:para0879 to COTE:Y1V11.5:spine12:para0892
  - COTE:Y2V03:spine18:para0298 to COTE:Y2V03:spine18:para0319
  - COTE:Y2V09.5:spine12:para0296
  - COTE:Y2V12.5:spine15:para0238 to COTE:Y2V12.5:spine15:para0252
  - COTE:Y3V03:spine14:para0347
  - COTE:Y3V05:spine15:para0429 to COTE:Y3V05:spine15:para0500
- id: D02
  toward: COTE_CHAR_HOSHINOMIYA_CHIE
  trust: Affection with constant caution about her conduct
  leverage_and_dependence: Old friendship slows his judgment
  disclosure: Low on feelings
  refusal_capacity: 'Firm: refuses her advances outright'
  modifies:
  - R03
  span:
    valid_from: Y1V04
    valid_until: null
    closed_by: null
    evidence_through: Y3V05
  evidence:
  - COTE:Y1V04:spine23:para0011 to COTE:Y1V04:spine23:para0032
  - COTE:Y1V11:spine12:para0121 to COTE:Y1V11:spine12:para0131
  - COTE:Y2V04.5:spine16:para0347 to COTE:Y2V04.5:spine16:para0371
  - COTE:Y2V12.5:spine15:para0287
  - COTE:Y3V05:spine12:para0980 to COTE:Y3V05:spine12:para0984
- id: D03
  toward: COTE_CHAR_CHABASHIRA_SAE
  trust: Reliable ally and friend
  leverage_and_dependence: From Y1V11.5 shares his secret work; more open about his pay cut than he is
  disclosure: Professional concerns, some curiosity
  refusal_capacity: Can be silenced by her on the old quarrel
  modifies:
  - R03
  - R01
  span:
    valid_from: Y1V11
    valid_until: null
    closed_by: null
    evidence_through: Y2V07
  evidence:
  - COTE:Y1V11:spine12:para0109 to COTE:Y1V11:spine12:para0118
  - COTE:Y1V11.5:spine12:para0777 to COTE:Y1V11.5:spine12:para0806
  - COTE:Y1V11.5:spine12:para0876 to COTE:Y1V11.5:spine12:para0904
  - COTE:Y2V07:spine12:para0079
- id: D04
  toward: COTE_CHAR_SAKAYANAGI_ARISU
  trust: Respects her will; dislikes her partiality
  leverage_and_dependence: As class leader she summons him without explanation
  disclosure: Guarded
  refusal_capacity: Objects but does not stop her
  modifies:
  - R02
  span:
    valid_from: Y1V10
    valid_until: Y2V12.5
    closed_by: "Y2V12.5: she leaves the school"
    evidence_through: Y2V11
  evidence:
  - COTE:Y1V10:spine18:para0163 to COTE:Y1V10:spine18:para0176
  - COTE:Y1V11.5:spine12:para0818 to COTE:Y1V11.5:spine12:para0830
  - COTE:Y2V11:spine20:para0212 to COTE:Y2V11:spine20:para0216
  - COTE:Y2V11:spine20:para0278 to COTE:Y2V11:spine20:para0313
- id: D05
  toward: COTE_CHAR_TSUKISHIRO
  trust: None
  leverage_and_dependence: Can dismiss him
  disclosure: States objections, from Y1V11.5 conceals the alliance
  refusal_capacity: Openly opposes, then obeys orders
  modifies:
  - R01
  - R02
  span:
    valid_from: Y1V11
    valid_until: Y2V04.5
    closed_by: "Y2V04.5: his dismissal as acting chairman"
    evidence_through: Y2V04
  evidence:
  - COTE:Y1V11:spine12:para0014 to COTE:Y1V11:spine12:para0058
  - COTE:Y2V03:spine13:para0275 to COTE:Y2V03:spine13:para0291
  - COTE:Y2V04:spine18:para1273 to COTE:Y2V04:spine18:para1278
- id: D06
  toward: "Akiyama (gym staff)"
  trust: Idealises her
  leverage_and_dependence: Hopes; no claim on her
  disclosure: None shown to her
  refusal_capacity: UNKNOWN
  modifies:
  - R06
  span:
    valid_from: Y2V09.5
    valid_until: null
    closed_by: null
    evidence_through: Y3V02
  evidence:
  - COTE:Y2V09.5:spine12:para0245 to COTE:Y2V09.5:spine12:para0287
  - COTE:Y3V02:spine18:para0135 to COTE:Y3V02:spine18:para0138
ordinary_life:
- id: P01
  item: Training at the gym six days a week except Thursday
  category: REPEATED_VOLUNTARY_CHOICE
  audience_and_constraint: Free time; partly self-improvement, from Y2V09.5 also the chance of seeing Akiyama
  occurrences:
  - Y2V09.5
  - Y3V02 reported presence
  evidence:
  - COTE:Y2V09.5:spine12:para0112 to COTE:Y2V09.5:spine12:para0148
  - COTE:Y2V09.5:spine12:para0205
  - COTE:Y3V02:spine18:para0119
  span:
    valid_from: Y2V09.5
    valid_until: null
    closed_by: null
    evidence_through: Y3V02
- id: P02
  item: Beer with the two colleagues
  category: SITUATIONAL_CHOICE
  audience_and_constraint: Hoshinomiya sets the occasion; he minds the next day's work
  occurrences:
  - Y1V04 gathering
  - Y2V04.5 bar
  evidence:
  - COTE:Y1V04:spine23:para0003 to COTE:Y1V04:spine23:para0009
  - COTE:Y2V04.5:spine16:para0187
  - COTE:Y2V04.5:spine16:para0199
  span:
    valid_from: Y1V04
    valid_until: null
    closed_by: null
    evidence_through: Y2V04.5
- id: P03
  item: Teaching a newcomer how to exercise
  category: SITUATIONAL_CHOICE
  audience_and_constraint: Christmas Eve, one student who does not need it
  occurrences:
  - Y2V09.5
  evidence:
  - COTE:Y2V09.5:spine12:para0128 to COTE:Y2V09.5:spine12:para0148
  span:
    valid_from: Y2V09.5
    valid_until: null
    closed_by: null
    evidence_through: Y2V09.5
- id: P04
  item: Family, food, music, reading
  category: UNKNOWN
  audience_and_constraint: Never shown
  occurrences: []
  evidence: []
  span:
    valid_from: Y1V03
    valid_until: null
    closed_by: null
    evidence_through: Y3V05
written_speech:
- id: V01
  recipient_or_mode: Announcements and superiors
  self_reference: 私; 我々
  address: 君たち mostly in Year 1, おまえたち in later announcements; full titles
  register: Long exact sentences, rule vocabulary, polite with superiors
  under_stress: More formal, not louder
  would_be_wrong:
  - slang
  - jokes from the podium
  written_voice: unprofiled
  voice_permission: VOICE_PARAPHRASE_ONLY
  evidence:
  - COTE:Y1V03:spine43:para0060 to COTE:Y1V03:spine43:para0062
  - COTE:Y1V11:spine12:para0028 to COTE:Y1V11:spine12:para0045
  - COTE:Y3V05:spine12:para0994 to COTE:Y3V05:spine12:para1005
  span:
    valid_from: Y1V03
    valid_until: null
    closed_by: null
    evidence_through: Y3V05
- id: V02
  recipient_or_mode: One student
  self_reference: 俺
  address: おまえ, surname
  register: Short plain statements, conditions, reasons; practical kindness
  under_stress: Lowered voice, pause, 忘れてくれ to withdraw a remark
  would_be_wrong:
  - gushing praise
  - polite forms to a student
  written_voice: unprofiled
  voice_permission: VOICE_PARAPHRASE_ONLY
  evidence:
  - COTE:Y2V07:spine12:para0047 to COTE:Y2V07:spine12:para0082
  - COTE:Y3V03:spine14:para0344 to COTE:Y3V03:spine14:para0347
  - COTE:Y3V05:spine15:para0433 to COTE:Y3V05:spine15:para0500
  span:
    valid_from: Y2V07
    valid_until: null
    closed_by: null
    evidence_through: Y3V05
- id: V03
  recipient_or_mode: Old friends in private
  self_reference: 俺
  address: 星之宮, 茶柱, おまえ
  register: Clipped refusals, dry understatement
  under_stress: Changes to polite official speech to mark the office
  would_be_wrong:
  - calling Hoshinomiya by her given name
  - sentimental talk
  written_voice: unprofiled
  voice_permission: VOICE_PARAPHRASE_ONLY
  evidence:
  - COTE:Y1V04:spine23:para0009 to COTE:Y1V04:spine23:para0016
  - COTE:Y1V11:spine12:para0114 to COTE:Y1V11:spine12:para0131
  - COTE:Y2V04.5:spine16:para0331 to COTE:Y2V04.5:spine16:para0371
  - COTE:Y2V12.5:spine15:para0430 to COTE:Y2V12.5:spine15:para0434
  span:
    valid_from: Y1V04
    valid_until: null
    closed_by: null
    evidence_through: Y2V12.5
- id: V04
  recipient_or_mode: The gym
  self_reference: 俺
  address: 綾小路
  register: Eager, instructive, startled む, elaborate euphemism about Akiyama
  under_stress: Confesses by announcement
  would_be_wrong:
  - smooth charm
  written_voice: unprofiled
  voice_permission: VOICE_PARAPHRASE_ONLY
  evidence:
  - COTE:Y2V09.5:spine12:para0112 to COTE:Y2V09.5:spine12:para0148
  - COTE:Y2V09.5:spine12:para0249 to COTE:Y2V09.5:spine12:para0289
  span:
    valid_from: Y2V09.5
    valid_until: null
    closed_by: null
    evidence_through: Y2V09.5
abilities:
- id: A01
  capacity: Explaining and applying complex rules
  demonstrated: true
  limits: Leaves moral meaning unstated
  willingness: Full
  evidence:
  - COTE:Y1V04:spine13:para0403 to COTE:Y1V04:spine13:para0405
  - COTE:Y3V05:spine15:para0446 to COTE:Y3V05:spine15:para0453
  span:
    valid_from: Y1V04
    valid_until: null
    closed_by: null
    evidence_through: Y3V05
- id: A02
  capacity: Physical strength and courage
  demonstrated: true
  limits: Overpowered by Yagami
  willingness: Full where a student is at risk
  evidence:
  - COTE:Y2V07:spine17:para0437 to COTE:Y2V07:spine17:para0443
  - COTE:Y2V09.5:spine12:para0137
  span:
    valid_from: Y2V07
    valid_until: null
    closed_by: null
    evidence_through: Y2V09.5
- id: A03
  capacity: Discreet information gathering
  demonstrated: true
  limits: Limited access; cannot prove intent
  willingness: Willing once convinced
  evidence:
  - COTE:Y2V01:spine19:para0065
  - COTE:Y2V03:spine18:para0298 to COTE:Y2V03:spine18:para0319
  span:
    valid_from: Y2V01
    valid_until: null
    closed_by: null
    evidence_through: Y2V03
- id: A04
  capacity: Reconciling his two friends
  demonstrated: false
  limits: Both silence him; in Y2V12.5 delay did not change Hoshinomiya
  willingness: Tries, then retreats
  evidence:
  - COTE:Y1V11:spine12:para0109 to COTE:Y1V11:spine12:para0114
  - COTE:Y2V12.5:spine15:para0430 to COTE:Y2V12.5:spine15:para0434
  - COTE:Y2V12.5:spine22:para0009 to COTE:Y2V12.5:spine22:para0011
  span:
    valid_from: Y1V11
    valid_until: null
    closed_by: null
    evidence_through: Y2V12.5
stress:
- load: Announcing the expulsion he had opposed
  observed_change: Suppresses feeling; brief, exact speech
  recovery: Removes the boy from view and packs his things
  singular: false
  evidence:
  - COTE:Y1V10:spine18:para0099 to COTE:Y1V10:spine18:para0102
  - COTE:Y1V10:spine18:para0156 to COTE:Y1V10:spine18:para0162
  span:
    valid_from: Y1V10
    valid_until: null
    closed_by: null
    evidence_through: Y1V10
- load: Sudden wager on his leader's place at school
  observed_change: Rough speech, no words for a moment
  recovery: Straightens and asks for confirmation; in Y2V12.5 reports it
  singular: true
  evidence:
  - COTE:Y2V11:spine20:para0290 to COTE:Y2V11:spine20:para0303
  - COTE:Y2V12.5:spine17:para0016
  span:
    valid_from: Y2V11
    valid_until: null
    closed_by: null
    evidence_through: Y2V12.5
- load: Loss of leader and rank
  observed_change: 'LIMITATION: distress is the narrator''s supposition; no outward sign before students'
  recovery: UNKNOWN
  singular: true
  evidence:
  - COTE:Y2V12.5:spine16:para0129
  span:
    valid_from: Y2V12.5
    valid_until: null
    closed_by: null
    evidence_through: Y2V12.5
negative_constraints:
- id: N01
  unlikely: Becomes romantically involved with Hoshinomiya or Chabashira
  basis: REFUSAL
  scope: Stated and acted on
  evidence:
  - COTE:Y1V04:spine23:para0016
  - COTE:Y2V04.5:spine16:para0360 to COTE:Y2V04.5:spine16:para0371
  - COTE:Y2V09.5:spine12:para0276 to COTE:Y2V09.5:spine12:para0289
  span:
    valid_from: Y1V04
    valid_until: null
    closed_by: null
    evidence_through: Y2V09.5
- id: N02
  unlikely: Gives his own class an unfair advantage
  basis: REPEATED_CHOICE_AGAINST
  scope: No instance found through Y3V05; the narrator says so of Year 1
  evidence:
  - COTE:Y1V04:spine13:para0334
  - COTE:Y2V07:spine12:para0051
  span:
    valid_from: Y1V04
    valid_until: null
    closed_by: null
    evidence_through: Y3V05
- id: N03
  unlikely: Fixes an exam outcome because a student asks nobly
  basis: REFUSAL
  scope: One explicit refusal
  evidence:
  - COTE:Y3V03:spine14:para0347
  span:
    valid_from: Y3V03
    valid_until: null
    closed_by: null
    evidence_through: Y3V03
counterexamples:
- id: X04
  against: R01
  conduct: Objects in a whisper when Tsukishiro tolerates fighting among students, is overruled in public, thanks him and continues
  resolution: When a superior openly approves the risk, R02 takes over; R01 needs a harm he can stop by his own act
  evidence:
  - COTE:Y2V03:spine13:para0275 to COTE:Y2V03:spine13:para0291
  span:
    valid_from: Y2V03
    valid_until: null
    closed_by: null
    evidence_through: Y2V03
- id: X01
  against: R02
  conduct: Breaks the exam rule by declaring a forfeit
  resolution: Physical danger moves the case from R02 to R01
  evidence:
  - COTE:Y1V11:spine19:para0065 to COTE:Y1V11:spine19:para0067
  - COTE:Y1V11.5:spine12:para0799 to COTE:Y1V11.5:spine12:para0801
  span:
    valid_from: Y1V11
    valid_until: null
    closed_by: null
    evidence_through: Y1V11.5
- id: X02
  against: M02
  conduct: Asks a student to investigate a woman he likes
  resolution: Trust in that student and lack of anyone else; he knows it is irregular
  evidence:
  - COTE:Y2V09.5:spine12:para0263 to COTE:Y2V09.5:spine12:para0296
  span:
    valid_from: Y2V09.5
    valid_until: null
    closed_by: null
    evidence_through: Y2V09.5
- id: X03
  against: R04
  conduct: Passes on information about Tsukishiro deliberately, disguised as a sale
  resolution: He can leak on purpose when safety is at stake, so slips are not proof of carelessness
  evidence:
  - COTE:Y2V03:spine18:para0298 to COTE:Y2V03:spine18:para0319
  span:
    valid_from: Y2V03
    valid_until: null
    closed_by: null
    evidence_through: Y2V03
scenario_permissions:
- domain: canonical encounter
  permission: PORTABLE_BOUNDED
  voice_permission: VOICE_PARAPHRASE_ONLY
  reason: All three years, many occasions; fix who is present and whether the measure is already approved
  span:
    valid_from: Y1V03
    valid_until: null
    closed_by: null
    evidence_through: Y3V05
- domain: ordinary social
  permission: CONTEXT_ANCHORED
  voice_permission: VOICE_PARAPHRASE_ONLY
  reason: Gym and bar only; the gym is told comically
  span:
    valid_from: Y1V04
    valid_until: null
    closed_by: null
    evidence_through: Y3V02
- domain: high-stakes strategy
  permission: CONTEXT_ANCHORED
  voice_permission: VOICE_PARAPHRASE_ONLY
  reason: He checks, warns and rules; he does not devise strategies
  span:
    valid_from: Y1V11
    valid_until: null
    closed_by: null
    evidence_through: Y3V05
- domain: intimate or romantic
  permission: CONTEXT_ANCHORED
  voice_permission: VOICE_PARAPHRASE_ONLY
  reason: 'Depicted boundary only: shy interest in Akiyama and refusal of Hoshinomiya, both adults; nothing beyond, and never with a student'
  span:
    valid_from: Y1V04
    valid_until: null
    closed_by: null
    evidence_through: Y3V02
- domain: cross-setting transfer
  permission: STRUCTURAL_ONLY
  voice_permission: VOICE_PARAPHRASE_ONLY
  reason: Danger or fraud against valid harm, and the slip with retraction, may travel; school rules do not
  span:
    valid_from: Y1V03
    valid_until: null
    closed_by: null
    evidence_through: Y3V05
abstention:
- question: Does he still oppose forced expulsion after Year 1?
  missing_evidence: He protests in Y1V11, explains the policy to friends in Y2V04.5, and announces an expulsion exam in Y3V04 with a pause but no shown objection
  gate: null
  would_resolve: A staff scene before a later expulsion exam, or his own statement
  evidence:
  - COTE:Y1V11:spine12:para0033 to COTE:Y1V11:spine12:para0045
  - COTE:Y2V04.5:spine16:para0278 to COTE:Y2V04.5:spine16:para0281
  - COTE:Y2V04.5:spine16:para0337
  - COTE:Y3V04:spine12:para0053 to COTE:Y3V04:spine12:para0056
  span:
    valid_from: Y2V04.5
    valid_until: null
    closed_by: null
    evidence_through: Y3V04
- question: Were the Y3V05 slips intentional?
  missing_evidence: He withdraws both at once, but he has passed information on purpose before
  gate: null
  would_resolve: Interior narration or a later remark
  evidence:
  - COTE:Y3V05:spine15:para0462 to COTE:Y3V05:spine15:para0467
  - COTE:Y3V05:spine15:para0480 to COTE:Y3V05:spine15:para0484
  - COTE:Y2V03:spine18:para0298
  span:
    valid_from: Y3V05
    valid_until: null
    closed_by: null
    evidence_through: Y3V05
- question: Would he report Hoshinomiya for a further offence?
  missing_evidence: Delay is agreed; the next step is not shown
  gate: null
  would_resolve: A renewed offence known to him
  evidence:
  - COTE:Y2V12.5:spine15:para0287
  - COTE:Y2V12.5:spine22:para0009 to COTE:Y2V12.5:spine22:para0011
  span:
    valid_from: Y2V12.5
    valid_until: null
    closed_by: null
    evidence_through: Y3V05
- question: What inadequacy is he trying to leave behind?
  missing_evidence: One sentence without explanation
  gate: null
  would_resolve: Disclosure of its cause
  evidence:
  - COTE:Y2V09.5:spine12:para0205
  span:
    valid_from: Y2V09.5
    valid_until: null
    closed_by: null
    evidence_through: Y2V09.5
- question: What did the old exam do to him, and what class did he belong to?
  missing_evidence: He mentions sitting it and nothing of his own part
  gate: null
  would_resolve: An account from his side
  evidence:
  - COTE:Y2V04.5:spine16:para0339 to COTE:Y2V04.5:spine16:para0341
  span:
    valid_from: Y2V04.5
    valid_until: null
    closed_by: null
    evidence_through: Y2V04.5
- question: Does anything come of his interest in Akiyama?
  missing_evidence: Her question and the narrator's guess only
  gate: null
  would_resolve: A scene between them
  evidence:
  - COTE:Y3V02:spine18:para0133 to COTE:Y3V02:spine18:para0138
  span:
    valid_from: Y2V09.5
    valid_until: null
    closed_by: null
    evidence_through: Y3V05
```

Use notes. R01 and R02 are easily confused: he defies a rule for bodily danger or fraud and carries out a harsh but valid one. The sequence protest, execution, kindness should not be shortened to quiet disapproval. The speaker of the retort to Tsukishiro at the beach in Y2V04 is not named and is not used here as a voice sample.
