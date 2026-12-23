---
title: 'Horikita Manabu: Operational Reconstruction Model through Year 3 Volume 5'
series: 'Classroom of the Elite / ようこそ実力至上主義の教室へ'
artifact_type: character_reconstruction_model
status: active_provisional
authority_state: accepted_at_boundary_Y3V05
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
character_id: COTE_CHAR_HORIKITA_MANABU
source_boundary: Y3V05
model_version: '1.0'
basis_commit: 7e748fb0688baec7d2b4a1b2f84ee46babbae1cb
calibration: NOT_CALIBRATED_BEYOND_Y2SL
validation_status: "Reviewed against the source by a non-author; sealed probe results and limits in COTE_CHARACTER_VALIDATION_RECORD.md"
do_not_use_as_literary_evidence: true
created_at: '2026-12-22'
---

# Horikita Manabu: operational model

Horikita Manabu is the older brother of Horikita Suzune and the student council president of Year 1. The model turns on one habit with two faces. He judges by rule and leaves people their own decisions (R01, R02), which makes him fair in office and ruinously silent toward those he loves. R03 holds the violence of the first scene and stays narrow: it is one narrated event, neither excused nor generalised. R05 is what the same man does when someone in his care is about to be destroyed. His own conduct ends with Y1V11.5; every later selector returns abstention about the present.

```yaml
identity:
  character_id: COTE_CHAR_HORIKITA_MANABU
  names:
    ja: 堀北学
    romanized: Horikita Manabu
    aliases:
    - 堀北兄
    - 兄さん
    - 兄貴
    - 堀北先輩
    - 生徒会長
    - 元生徒会長
  registry_entity_id: null
  monograph: "../../05 Character Monographs/COTE_CHAR_MONOGRAPH_HORIKITA_MANABU_THROUGH_Y3V05.md"
source_boundary:
  admitted_through: Y3V05
  excluded:
  - 'Y1FF and Y2SL guidebooks: not in the text set and not used'
  - Y2 and Y3 mentions are reports by others and never evidence of his own conduct
  inspection_lanes:
  - TEXT
  interior_access: One page of own monologue (Y1V08 spine10); a few lines of close narration in Y1V10 spine16. Otherwise outside view, chiefly the narration of Ayanokōji
    Kiyotaka; Horikita Suzune narrates Y1V05 spine34.
  analyst_exposure: All scenes with him read through Y1V11.5; later volumes searched by name through Y3V05
envelope:
  behavioral_breadth: robust
  temporal_continuity: robust
  relationship_coverage: specific_deep
  motive_access: strongly_inferred
  ordinary_life: trace
  stress: present
  written_voice: unprofiled
  negative_constraints: strong
states:
- id: S-Y1
  selector: '@Y1'
  polity: 'UNKNOWN: no stable ID registered for the class; third-year Class A'
  role: Student council president until the autumn of Year 1, then former president and Class A leader until graduation in March
  self_conception: A sample and a model (見本, 模範) who judges by rule; says in Y1V08 that he drifted toward excellence without a destination
  dominant_tensions:
  - Respect for another person's decision against the wish to help
  - Public correctness against private care that he does not voice
  - Defence of the school's tradition against admitting that change may be natural
  changes_from_prior:
  - what: From giving up on action against Nagumo to working indirectly through Ayanokōji
    change_cause: CONTEXT
    evidence:
    - COTE:Y1V08:spine10:para0013
    - COTE:Y1V07:spine20:para0353 to COTE:Y1V07:spine20:para0359
  - what: From verdicts to open questions and explanation toward Suzune
    change_cause: RELATIONSHIP
    evidence:
    - COTE:Y1V10:spine16:para0118 to COTE:Y1V10:spine16:para0140
    - COTE:Y1V11.5:spine15:para0374 to COTE:Y1V11.5:spine15:para0420
  - what: He cared for Suzune and expected much of her throughout; disclosed in March
    change_cause: REVEALED_NOT_NEW
    evidence:
    - COTE:Y1V11:spine16:para0436 to COTE:Y1V11:spine16:para0442
    - COTE:Y1V11.5:spine15:para0382 to COTE:Y1V11.5:spine15:para0388
  span:
    valid_from: Y1V01
    valid_until: Y1V11.5
    closed_by: "Y1V11.5: graduation and departure on 31 March"
    evidence_through: Y1V11.5
- id: S-Y2
  selector: '@Y2'
  polity: 'None: has left the school'
  role: Absent; at a university, by Asahina Nazuna's report
  self_conception: UNKNOWN
  dominant_tensions:
  - UNKNOWN
  changes_from_prior:
  - what: Left the school; seen only through others' memories and one report
    change_cause: CONTEXT
    evidence:
    - COTE:Y1V11.5:spine15:para0437
    - COTE:Y2V11:spine13:para0418
  span:
    valid_from: Y1V11.5
    valid_until: Y2V12.5
    closed_by: Y3V01
    evidence_through: Y2V11
- id: S-Y3V05
  selector: '@Y3V05'
  polity: 'None: has left the school'
  role: A remembered standard for presidents
  self_conception: UNKNOWN
  dominant_tensions:
  - UNKNOWN
  changes_from_prior: []
  span:
    valid_from: Y3V01
    valid_until: null
    closed_by: null
    evidence_through: Y3V05
history:
- id: H01
  event: Pushes Suzune away when he chooses the school; does not expect her to follow
  occurred: about three years before Y1V10
  disclosed: Y1V10
  known_to_character: own act
  evidence:
  - COTE:Y1V10:spine16:para0092 to COTE:Y1V10:spine16:para0094
  span:
    valid_from: before Y1V01
    valid_until: null
    closed_by: null
    evidence_through: Y1V10
- id: H02
  event: Tells the young Suzune he likes long hair, a lie meant to test whether she would give up her own taste
  occurred: childhood
  disclosed: Y1V11.5
  known_to_character: own act, kept to himself for years
  evidence:
  - COTE:Y1V11.5:spine15:para0409 to COTE:Y1V11.5:spine15:para0418
  span:
    valid_from: before Y1V01
    valid_until: null
    closed_by: null
    evidence_through: Y1V11.5
- id: H03
  event: Pins Suzune to a wall by the wrist, threatens to hurt her as in the old days, tells her to leave; attacks Ayanokōji when he intervenes
  occurred: Y1V01, May
  disclosed: Y1V01
  known_to_character: own act
  evidence:
  - COTE:Y1V01:spine30:para0107 to COTE:Y1V01:spine30:para0134
  span:
    valid_from: Y1V01
    valid_until: null
    closed_by: null
    evidence_through: Y1V01
- id: H04
  event: Hurt Suzune at some earlier time; implied only by his own threat
  occurred: before enrolment
  disclosed: Y1V01
  known_to_character: implied; details never given
  evidence:
  - COTE:Y1V01:spine30:para0118
  span:
    valid_from: before Y1V01
    valid_until: null
    closed_by: null
    evidence_through: Y1V01
- id: H05
  event: Nagumo turns their personal contest into a trap for Tachibana; Manabu pays to cancel her expulsion
  occurred: Y1V08
  disclosed: Y1V08
  known_to_character: knows
  evidence:
  - COTE:Y1V08:spine18:para0299 to COTE:Y1V08:spine18:para0350
  - COTE:Y1V08:spine18:para0396
  span:
    valid_from: Y1V08
    valid_until: null
    closed_by: null
    evidence_through: Y1V08
- id: H06
  event: Explains himself to Suzune, admits he was the main cause of their estrangement, apologises for the hair lie, embraces her and leaves
  occurred: Y1V11.5, 31 March
  disclosed: Y1V11.5
  known_to_character: own act
  evidence:
  - COTE:Y1V11.5:spine15:para0374 to COTE:Y1V11.5:spine15:para0437
  span:
    valid_from: Y1V11.5
    valid_until: null
    closed_by: null
    evidence_through: Y1V11.5
- id: H07
  event: Is at a university that Nagumo will also attend
  occurred: after Y1V11.5
  disclosed: Y2V11, by Asahina
  known_to_character: own life
  evidence:
  - COTE:Y2V11:spine13:para0418
  span:
    valid_from: after Y1V11.5
    valid_until: null
    closed_by: null
    evidence_through: Y2V11
motives:
- id: M01
  motive: To be a correct example
  protected_interest: The legitimacy of rules and office
  basis: SELF_REPORT
  yields_to:
  - M03 when someone in his care is about to be destroyed
  span:
    valid_from: Y1V01
    valid_until: Y1V11.5
    closed_by: "Y1V11.5: graduation; no later own conduct"
    evidence_through: Y1V08
  evidence:
  - COTE:Y1V08:spine10:para0008 to COTE:Y1V08:spine10:para0010
  - COTE:Y1V07:spine20:para0348
- id: M02
  motive: That people decide and grow by themselves
  protected_interest: The other person's authorship of their choices
  basis: ENACTED
  yields_to:
  - partly to the wish to explain, only at the very end
  span:
    valid_from: Y1V06
    valid_until: Y1V11.5
    closed_by: "Y1V11.5: graduation; no later own conduct"
    evidence_through: Y1V11.5
  evidence:
  - COTE:Y1V06:spine14:para0896 to COTE:Y1V06:spine14:para0898
  - COTE:Y1V09:spine14:para0354
  - COTE:Y1V09:spine14:para0371
  - COTE:Y1V10:spine15:para0220
  - COTE:Y1V11.5:spine15:para0172 to COTE:Y1V11.5:spine15:para0174
- id: M03
  motive: That those in his charge reach graduation
  protected_interest: His class and, as an ideal, the whole year
  basis: ENACTED
  yields_to:
  - 'rules: he accepts that failure can cost a place'
  span:
    valid_from: Y1V07.5
    valid_until: Y1V11.5
    closed_by: "Y1V11.5: graduation; no later own conduct"
    evidence_through: Y1V08
  evidence:
  - COTE:Y1V07.5:spine13:para0314 to COTE:Y1V07.5:spine13:para0316
  - COTE:Y1V08:spine18:para0346 to COTE:Y1V08:spine18:para0350
- id: M04
  motive: That Suzune stop imitating him and surpass him
  protected_interest: Her independence
  basis: SELF_REPORT
  yields_to:
  - UNKNOWN
  span:
    valid_from: Y1V11
    valid_until: Y1V11.5
    closed_by: "Y1V11.5: graduation; no later own conduct"
    evidence_through: Y1V11.5
  evidence:
  - COTE:Y1V11:spine16:para0468 to COTE:Y1V11:spine16:para0470
  - COTE:Y1V11.5:spine15:para0385 to COTE:Y1V11.5:spine15:para0388
- id: M05
  motive: Not to be shamed by a sister in the lowest class
  protected_interest: His own standing
  basis: SELF_REPORT
  yields_to:
  - not stated again after the first scene
  span:
    valid_from: Y1V01
    valid_until: Y1V01
    closed_by: "Y1V01: not stated again after the first scene"
    evidence_through: Y1V01
  evidence:
  - COTE:Y1V01:spine30:para0116
- id: M06
  motive: To leave something accomplished behind him
  protected_interest: Meaning of his three years
  basis: SELF_REPORT
  yields_to:
  - UNKNOWN
  span:
    valid_from: Y1V11.5
    valid_until: null
    closed_by: null
    evidence_through: Y1V11.5
  evidence:
  - COTE:Y1V11.5:spine15:para0199 to COTE:Y1V11.5:spine15:para0201
rules:
- id: R01
  revises: null
  trigger: A person brings him a grievance, petition or defence in his office
  appraisal: What does the rule say and what has been shown?
  competing_priorities:
  - fairness between parties
  - sympathy
  - protection of the institution
  winning_priority: What the rule and the proof support
  response_family:
  - hears it fully
  - states the rule or the gap in proof without consolation
  - grants exactly the procedural room the argument has earned
  - declines to look into what he need not know
  excludes:
  - a private favour through his office
  - comforting a petitioner in place of an answer
  - pretending that a rule forbids more than it does when asked directly
  counterconditions:
  - 'someone in his own charge faces ruin: R05'
  - 'the matter is a personal contest: R04'
  alternatives:
  - simple conservatism about rules
  - protecting his image as a neutral judge
  characteristic_error: Treats a true principle as a sufficient answer to a person in distress
  relationship_scope: general
  mode: MIXED
  support_class: STRONG_GENERALIZATION
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences:
  - brawl hearing and remark to Sakura (Y1V02)
  - settlement of the case (Y1V02)
  - Katsuragi's petition (Y1V04.5)
  evidence:
  - COTE:Y1V02:spine38:para0112 to COTE:Y1V02:spine38:para0121
  - COTE:Y1V02:spine38:para0163 to COTE:Y1V02:spine38:para0168
  - COTE:Y1V02:spine40:para0456 to COTE:Y1V02:spine40:para0468
  - COTE:Y1V04.5:spine19:para0123 to COTE:Y1V04.5:spine19:para0136
  - COTE:Y1V04.5:spine19:para0157 to COTE:Y1V04.5:spine19:para0171
  counterevidence:
  - COTE:Y1V04.5:spine19:para0169 to COTE:Y1V04.5:spine19:para0171
  disconfirmed_by: He uses office to help or harm a petitioner on personal grounds and conceals it
  span:
    valid_from: Y1V02
    valid_until: Y1V06
    closed_by: "Y1V06: end of his presidency"
    evidence_through: Y1V04.5
  tests: []
- id: R02
  revises: null
  trigger: Someone he values is, in his eyes, going wrong or in danger by her own choices
  appraisal: She must see it and act for herself; if I help or explain I will stunt her
  competing_priorities:
  - concern
  - respect for her decision
  - his own disappointment
  winning_priority: Not intervening directly
  response_family:
  - cold verdict without the reason
  - silence or そうか when his concern is named
  - telling a third party more than he tells her
  - leaving a way open for her to come
  excludes:
  - an unprompted declaration of worry to the person
  - pleading
  - 'a direct order to a protector to save her; only at the gate, before she arrives, does he ask Ayanokōji to take charge of her (COTE:Y1V11.5:spine15:para0286)'
  counterconditions:
  - 'she comes with a purpose of her own: he lends his name as witness without comment (Y1V06, COTE:Y1V06:spine14:para0884 to COTE:Y1V06:spine14:para0909); later he asks and teaches (Y1V10)'
  - 'he may stop and put one bare question to her about her class, without comfort (Y1V05, COTE:Y1V05:spine34:para0126 to COTE:Y1V05:spine34:para0131)'
  - 'she has already shown the change he was waiting for: he explains and apologises (Y1V11.5)'
  - 'a third party asks him and supplies a pretext: he makes the first contact himself, coldly and without giving the reason (Y1V10, COTE:Y1V10:spine16:para0040 to COTE:Y1V10:spine16:para0080)'
  alternatives:
  - shame at an embarrassing relative
  - control through secret tests
  characteristic_error: Takes withheld explanation for respect; the other person learns only contempt
  relationship_scope:
  - COTE_CHAR_HORIKITA_SUZUNE
  mode: ORDINARY_DOMINANT
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences:
  - summer talk (Y1V04.5)
  - winter meeting (Y1V07.5)
  - call about Kushida (Y1V09)
  - gate, before she arrives (Y1V11.5)
  evidence:
  - COTE:Y1V04.5:spine17:para0230
  - COTE:Y1V04.5:spine17:para0260 to COTE:Y1V04.5:spine17:para0261
  - COTE:Y1V07.5:spine13:para0419 to COTE:Y1V07.5:spine13:para0423
  - COTE:Y1V09:spine14:para0329
  - COTE:Y1V09:spine14:para0353 to COTE:Y1V09:spine14:para0354
  - COTE:Y1V09:spine14:para0371
  - COTE:Y1V11.5:spine15:para0172 to COTE:Y1V11.5:spine15:para0177
  counterevidence:
  - COTE:Y1V10:spine16:para0118 to COTE:Y1V10:spine16:para0165
  - COTE:Y1V11.5:spine15:para0374 to COTE:Y1V11.5:spine15:para0420
  disconfirmed_by: He tells her unprompted, before Y1V10, what he hopes for her
  span:
    valid_from: Y1V04.5
    valid_until: Y1V11.5
    closed_by: "Y1V11.5: his own explanation to Suzune"
    evidence_through: Y1V11.5
  tests: []
- id: R03
  revises: null
  trigger: Suzune appears before him, clinging and refusing to go, in the first weeks
  appraisal: She has not changed; she will shame me and cannot succeed
  competing_priorities:
  - his standing
  - his disappointment
  winning_priority: Driving her away; no concern for her safety is shown
  response_family:
  - insult to her ability
  - pins her by the wrist, threatens pain, and begins to throw her over concrete until he is stopped (COTE:Y1V01:spine30:para0115 to COTE:Y1V01:spine30:para0127)
  - an order to leave the school
  excludes:
  - concern for bystanders' opinion of the violence
  - an explanation of what he hopes for
  counterconditions:
  - 'public setting: he ignores her'
  - she has a purpose of her own (Y1V10)
  alternatives:
  - a test of whether she will break
  - habitual violence at home, implied by his threat but not shown
  characteristic_error: Uses pain and contempt to end a dependence that pain and contempt feed
  relationship_scope:
  - COTE_CHAR_HORIKITA_SUZUNE
  mode: ACUTE_STRESS
  support_class: BOUNDED_EXTRAPOLATION
  maturity: OBSERVED
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences:
  - behind the dormitory (Y1V01)
  evidence:
  - COTE:Y1V01:spine30:para0107 to COTE:Y1V01:spine30:para0121
  counterevidence:
  - COTE:Y1V07.5:spine13:para0275 to COTE:Y1V07.5:spine13:para0293
  disconfirmed_by: A source passage showing the scene was staged without intent to hurt or drive her out
  span:
    valid_from: Y1V01
    valid_until: Y1V10
    closed_by: "Y1V10: later meetings show no violence; cause of the change not stated"
    evidence_through: Y1V07.5
  tests: []
- id: R04
  revises: null
  trigger: A rival proposes a contest
  appraisal: Is it bounded, fair and harmless to others?
  competing_priorities:
  - curiosity
  - protection of third parties
  - dislike of pointless strife
  winning_priority: Protection of third parties
  response_family:
  - refusal of loose or harmful terms
  - explicit conditions that void the contest if broken
  - straight competition once agreed
  excludes:
  - wagering other students
  - cheating or pre-emptive sabotage
  - refusing out of fear
  counterconditions:
  - 'the rival has already betrayed him: he expects attack and moves first through others (Y1V09)'
  - 'no trust exists: R01'
  alternatives:
  - wish to end Nagumo's pestering before graduation
  characteristic_error: Relies on a rival's record of keeping promises, even when uneasy (COTE:Y1V08:spine13:para0586 to COTE:Y1V08:spine13:para0604)
  relationship_scope:
  - COTE_CHAR_NAGUMO_MIYABI
  - COTE_CHAR_AYANOKOJI_KIYOTAKA
  mode: STRATEGIC_DOMINANT
  support_class: BOUNDED_EXTRAPOLATION
  maturity: OBSERVED
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences:
  - camp contest with Nagumo (Y1V08)
  evidence:
  - COTE:Y1V08:spine11:para0684 to COTE:Y1V08:spine11:para0717
  - COTE:Y1V08:spine18:para0322
  counterevidence:
  - COTE:Y1V09:spine14:para0337
  disconfirmed_by: He accepts a contest whose cost falls on others
  span:
    valid_from: Y1V08
    valid_until: Y1V08
    closed_by: "Y1V08: trust in Nagumo broken by the attack on Tachibana"
    evidence_through: Y1V09
  tests: []
- id: R05
  revises: null
  trigger: A person under his protection is about to be expelled by a rival's scheme
  appraisal: This is the price of keeping people; the loss can be earned back
  competing_priorities:
  - class lead
  - her wish not to be a burden
  - the rival's taunts
  winning_priority: Saving the person
  response_family:
  - speaks to her before the enemy
  - asks why she did not tell him
  - pays the full price openly
  - accepts the class's assent when Fujimaki and the others offer it
  - names the breach of trust without rage
  excludes:
  - blaming her
  - retaliating on the spot
  - hiding the cost
  - abandoning her because she asks to be abandoned
  counterconditions:
  - no resources left (he tells Suzune in Y1V10 that his are spent)
  - 'the person faces expulsion through her own class''s judgment: R02'
  alternatives:
  - protecting the reputation of his class
  - refusing Nagumo a victory
  characteristic_error: Notices the strain on her only after it is nearly too late
  relationship_scope: general
  mode: ACUTE_STRESS
  support_class: BOUNDED_EXTRAPOLATION
  maturity: OBSERVED
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences:
  - Tachibana (Y1V08); Tachibana also reports earlier sacrifices for classmates
  evidence:
  - COTE:Y1V08:spine18:para0299 to COTE:Y1V08:spine18:para0350
  - COTE:Y1V08:spine18:para0396
  - COTE:Y1V08:spine16:para0220
  counterevidence:
  - COTE:Y1V09:spine14:para0354
  disconfirmed_by: He lets a classmate in his charge be expelled by a trap when he could pay
  span:
    valid_from: Y1V08
    valid_until: Y1V11.5
    closed_by: "Y1V11.5: graduation; no later own conduct"
    evidence_through: Y1V10
  tests: []
- id: R06
  revises: null
  trigger: He meets unusual ability that hides itself
  appraisal: Interesting; what is he, and could he serve the school?
  competing_priorities:
  - his own placing
  - neutrality
  - curiosity
  winning_priority: Curiosity
  response_family:
  - tests or questions
  - offers a post or a task
  - gives up an advantage to see more
  - accepts refusal and stays in touch
  - dry teasing
  excludes:
  - coercing him by exposure
  - resentment at being matched
  - flattery without a purpose
  counterconditions:
  - ability joined to harm of others, as with Nagumo
  - 'the person is Suzune: he hides his esteem (R02)'
  alternatives:
  - recruiting a tool against Nagumo
  - seeking a guardian for Suzune
  characteristic_error: Gives his plan to someone who never committed to it
  relationship_scope:
  - COTE_CHAR_AYANOKOJI_KIYOTAKA
  mode: MIXED
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences:
  - after the first clash (Y1V01)
  - secretary offer (Y1V02)
  - vice-presidency offer (Y1V04.5)
  - relay (Y1V05)
  evidence:
  - COTE:Y1V01:spine32:para0004 to COTE:Y1V01:spine32:para0013
  - COTE:Y1V02:spine40:para0581 to COTE:Y1V02:spine40:para0603
  - COTE:Y1V04.5:spine17:para0238 to COTE:Y1V04.5:spine17:para0263
  - COTE:Y1V05:spine44:para0039 to COTE:Y1V05:spine44:para0045
  counterevidence:
  - COTE:Y1V07.5:spine13:para0389
  disconfirmed_by: He exposes or punishes Ayanokōji for refusing
  span:
    valid_from: Y1V01
    valid_until: Y1V11.5
    closed_by: "Y1V11.5: graduation; no later own conduct"
    evidence_through: Y1V07.5
  tests: []
knowledge:
- id: K01
  proposition: Suzune is in Class D and depends on his image
  state: knows
  route: school information and own observation
  from: self
  false_belief: false
  evidence:
  - COTE:Y1V01:spine30:para0107
  - COTE:Y1V11:spine16:para0450 to COTE:Y1V11:spine16:para0457
  span:
    valid_from: Y1V01
    valid_until: Y1V11.5
    closed_by: "Y1V11.5: graduation; no later own conduct"
    evidence_through: Y1V11
- id: K02
  proposition: Ayanokōji hides exceptional ability
  state: knows
  route: clash behind the dormitory, results, relay
  from: self
  false_belief: false
  evidence:
  - COTE:Y1V01:spine32:para0004
  - COTE:Y1V04.5:spine17:para0230 to COTE:Y1V04.5:spine17:para0235
  - COTE:Y1V05:spine44:para0039
  span:
    valid_from: Y1V01
    valid_until: Y1V11.5
    closed_by: "Y1V11.5: graduation; no later own conduct"
    evidence_through: Y1V05
- id: K03
  proposition: Nagumo would respect the terms of the contest
  state: believed until the camp ended
  route: two years together on the council, in which Nagumo never broke a promise (COTE:Y1V08:spine13:para0601)
  from: self
  false_belief: true
  evidence:
  - COTE:Y1V08:spine18:para0322
  span:
    valid_from: Y1V08
    valid_until: Y1V08
    closed_by: "Y1V08: the attack on Tachibana"
    evidence_through: Y1V08
- id: K04
  proposition: Kushida asked Nagumo for help to expel Suzune
  state: knows
  route: report
  from: Kiriyama Ikuto
  false_belief: false
  evidence:
  - COTE:Y1V09:spine14:para0333 to COTE:Y1V09:spine14:para0345
  span:
    valid_from: Y1V09
    valid_until: Y1V11.5
    closed_by: "Y1V11.5: graduation; no later own conduct"
    evidence_through: Y1V09
- id: K05
  proposition: What becomes of Suzune, Ayanokōji and Nagumo after March of Year 1
  state: UNKNOWN
  route: none shown
  from: none
  false_belief: false
  evidence:
  - COTE:Y2V11:spine13:para0418
  span:
    valid_from: Y1V11.5
    valid_until: null
    closed_by: null
    evidence_through: Y2V11
relationships:
- id: D01
  toward: COTE_CHAR_HORIKITA_SUZUNE
  trust: Low in her judgment until March, high in her potential
  leverage_and_dependence: She depends on his recognition; he holds the explanation she needs
  disclosure: Withheld until the last day; then motive, the hair lie and his share of blame, but not the violence
  refusal_capacity: Full; he can refuse her even a farewell call
  modifies:
  - R02 and R03 apply to her
  - R06 is hidden from her
  span:
    valid_from: Y1V01
    valid_until: Y1V11.5
    closed_by: "Y1V11.5: graduation; no later own conduct"
    evidence_through: Y1V11.5
  evidence:
  - COTE:Y1V01:spine30:para0107 to COTE:Y1V01:spine30:para0121
  - COTE:Y1V10:spine16:para0118 to COTE:Y1V10:spine16:para0165
  - COTE:Y1V11.5:spine15:para0374 to COTE:Y1V11.5:spine15:para0420
- id: D02
  toward: COTE_CHAR_AYANOKOJI_KIYOTAKA
  trust: High, given early and knowingly without control
  leverage_and_dependence: Uses him against Nagumo and as Suzune's helper; in turn owes and pays favours
  disclosure: 'More open than with anyone else: failures, fears for the school, his sister'
  refusal_capacity: Refuses favours that need his office; keeps an informant's name back
  modifies:
  - R06 applies to him
  - 'R02: he is the third party who hears the truth'
  span:
    valid_from: Y1V07
    valid_until: Y1V11.5
    closed_by: "Y1V11.5: graduation; no later own conduct"
    evidence_through: Y1V11.5
  evidence:
  - COTE:Y1V07:spine20:para0348 to COTE:Y1V07:spine20:para0364
  - COTE:Y1V07.5:spine13:para0339
  - COTE:Y1V07.5:spine13:para0358 to COTE:Y1V07.5:spine13:para0360
  - COTE:Y1V07.5:spine13:para0389 to COTE:Y1V07.5:spine13:para0407
  - COTE:Y1V11:spine16:para0423 to COTE:Y1V11:spine16:para0503
  - COTE:Y1V11.5:spine15:para0131 to COTE:Y1V11.5:spine15:para0151
  - COTE:Y1V11.5:spine15:para0286 to COTE:Y1V11.5:spine15:para0288
- id: D03
  toward: COTE_CHAR_NAGUMO_MIYABI
  trust: Trust in his straightness until the camp in Y1V08; afterwards respect without trust
  leverage_and_dependence: Nagumo wants his attention; Manabu has no office after autumn
  disclosure: States diagnosis plainly; conceals his interest in Ayanokōji and denies that Suzune is a lever
  refusal_capacity: Repeatedly refuses contests, accepts one on terms
  modifies:
  - R04 applies
  span:
    valid_from: Y1V08
    valid_until: Y1V11.5
    closed_by: "Y1V11.5: graduation; no later own conduct"
    evidence_through: Y1V11.5
  evidence:
  - COTE:Y1V08:spine11:para0684 to COTE:Y1V08:spine11:para0717
  - COTE:Y1V08:spine16:para0348
  - COTE:Y1V08:spine16:para0366
  - COTE:Y1V08:spine18:para0319 to COTE:Y1V08:spine18:para0333
  - COTE:Y1V10:spine12:para0160 to COTE:Y1V10:spine12:para0168
  - COTE:Y1V11.5:spine12:para0983 to COTE:Y1V11.5:spine12:para1000
- id: D04
  toward: COTE_CHAR_TACHIBANA_AKANE
  trust: Complete in her service
  leverage_and_dependence: Relies on her daily; she hides trouble so as not to burden him
  disclosure: Little about himself; stops her apologies
  refusal_capacity: She yields to him; in Y1V08 he overrides her plea not to be saved
  modifies:
  - R05 applies
  span:
    valid_from: Y1V04.5
    valid_until: Y1V11.5
    closed_by: "Y1V11.5: graduation; no later own conduct"
    evidence_through: Y1V11
  evidence:
  - COTE:Y1V04.5:spine17:para0200
  - COTE:Y1V08:spine18:para0301 to COTE:Y1V08:spine18:para0303
  - COTE:Y1V08:spine18:para0339 to COTE:Y1V08:spine18:para0343
  - COTE:Y1V10:spine15:para0203 to COTE:Y1V10:spine15:para0207
  - COTE:Y1V11:spine16:para0491 to COTE:Y1V11:spine16:para0495
- id: D05
  toward: COTE_CHAR_KATSURAGI_KOHEI
  trust: Thinks him able and honest
  leverage_and_dependence: President over petitioner
  disclosure: Tells Ayanokōji, not Katsuragi, that he was rejected to keep him from Nagumo
  refusal_capacity: Refuses him twice
  modifies:
  - R01 applies
  span:
    valid_from: Y1V04.5
    valid_until: Y1V11.5
    closed_by: "Y1V11.5: graduation; no later own conduct"
    evidence_through: Y1V07
  evidence:
  - COTE:Y1V04.5:spine19:para0099
  - COTE:Y1V04.5:spine19:para0123 to COTE:Y1V04.5:spine19:para0136
  - COTE:Y1V04.5:spine19:para0157 to COTE:Y1V04.5:spine19:para0171
  - COTE:Y1V07:spine20:para0357
ordinary_life:
- id: P01
  item: Does his own washing up
  category: SITUATIONAL_CHOICE
  audience_and_constraint: alone in his room
  occurrences:
  - one phone call
  evidence:
  - COTE:Y1V10:spine15:para0313 to COTE:Y1V10:spine15:para0315
  span:
    valid_from: Y1V10
    valid_until: null
    closed_by: null
    evidence_through: Y1V10
- id: P02
  item: Liking for long hair
  category: UNKNOWN
  audience_and_constraint: told to Suzune as a test; in Y1V11.5 he calls it a careless lie
  occurrences:
  - disclosed once
  evidence:
  - COTE:Y1V11.5:spine15:para0409 to COTE:Y1V11.5:spine15:para0412
  span:
    valid_from: before Y1V01
    valid_until: null
    closed_by: null
    evidence_through: Y1V11.5
- id: P03
  item: Has favourite foods, drinks and colours that Suzune copied; none is named
  category: UNKNOWN
  audience_and_constraint: his report to Ayanokōji in Y1V11
  occurrences:
  - one report
  evidence:
  - COTE:Y1V11:spine16:para0452
  span:
    valid_from: before Y1V01
    valid_until: null
    closed_by: null
    evidence_through: Y1V11
- id: P04
  item: A race with Ayanokōji in the relay, taken up with 面白い
  category: SITUATIONAL_CHOICE
  audience_and_constraint: before the whole school, at the cost of a possible second place
  occurrences:
  - one race
  evidence:
  - COTE:Y1V05:spine44:para0040 to COTE:Y1V05:spine44:para0045
  span:
    valid_from: Y1V05
    valid_until: null
    closed_by: null
    evidence_through: Y1V05
written_speech:
- id: V01
  recipient_or_mode: Public address and hearings
  self_reference: 私 in public address
  address: names and class designations
  register: Polite opening, then plain authoritative statements and rulings; at graduation in Y1V11.5 polite forms throughout, slow and warm
  under_stress: Unchanged; shorter
  would_be_wrong:
  - jokes at length
  - appeals to emotion while in office
  written_voice: unprofiled
  voice_permission: VOICE_REGISTER_ONLY
  evidence:
  - COTE:Y1V11.5:spine12:para0161 to COTE:Y1V11.5:spine12:para0191
  - COTE:Y1V01:spine15:para0225 to COTE:Y1V01:spine15:para0230
  - COTE:Y1V02:spine38:para0112 to COTE:Y1V02:spine38:para0121
  span:
    valid_from: Y1V01
    valid_until: Y1V11.5
    closed_by: "Y1V11.5: graduation; no later own conduct"
    evidence_through: Y1V11.5
- id: V02
  recipient_or_mode: Juniors and rivals in private
  self_reference: 俺
  address: お前 or おまえ; surnames
  register: Short declaratives, conditional concessions, dry remarks set beside the other's boast
  under_stress: Fewer words; questions without adjectives
  would_be_wrong:
  - swearing
  - pleading
  - long explanations of feeling
  written_voice: unprofiled
  voice_permission: VOICE_REGISTER_ONLY
  evidence:
  - COTE:Y1V01:spine32:para0004 to COTE:Y1V01:spine32:para0015
  - COTE:Y1V07:spine20:para0348 to COTE:Y1V07:spine20:para0364
  - COTE:Y1V07.5:spine13:para0268 to COTE:Y1V07.5:spine13:para0293
  - COTE:Y1V08:spine18:para0319 to COTE:Y1V08:spine18:para0333
  span:
    valid_from: Y1V01
    valid_until: Y1V11.5
    closed_by: "Y1V11.5: graduation; no later own conduct"
    evidence_through: Y1V08
- id: V03
  recipient_or_mode: Suzune
  self_reference: 俺
  address: 鈴音, おまえ
  register: Verdicts in level syntax until March; then questions, 許せ, plain affection
  under_stress: Insult and threat in the same level syntax (first scene)
  would_be_wrong:
  - warmth before Y1V10
  - coldness restored after the farewell without cause
  written_voice: unprofiled
  voice_permission: VOICE_REGISTER_ONLY
  evidence:
  - COTE:Y1V01:spine30:para0107 to COTE:Y1V01:spine30:para0120
  - COTE:Y1V10:spine16:para0118 to COTE:Y1V10:spine16:para0140
  - COTE:Y1V11.5:spine15:para0382 to COTE:Y1V11.5:spine15:para0418
  span:
    valid_from: Y1V01
    valid_until: Y1V11.5
    closed_by: "Y1V11.5: graduation; no later own conduct"
    evidence_through: Y1V11.5
- id: V04
  recipient_or_mode: Own interior
  self_reference: 俺
  address: none
  register: Tentative self-assessment, unlike his speech
  under_stress: UNKNOWN
  would_be_wrong:
  - confident self-praise
  written_voice: unprofiled
  voice_permission: VOICE_PARAPHRASE_ONLY
  evidence:
  - COTE:Y1V08:spine10:para0002 to COTE:Y1V08:spine10:para0017
  span:
    valid_from: Y1V08
    valid_until: Y1V11.5
    closed_by: "Y1V11.5: graduation; no later own conduct"
    evidence_through: Y1V08
abilities:
- id: A01
  capacity: Commands silence and attention by presence
  demonstrated: true
  limits: UNKNOWN
  willingness: Uses it in office
  evidence:
  - COTE:Y1V01:spine15:para0219 to COTE:Y1V01:spine15:para0232
  span:
    valid_from: Y1V01
    valid_until: Y1V11.5
    closed_by: "Y1V11.5: graduation; no later own conduct"
    evidence_through: Y1V01
- id: A02
  capacity: Fights with great speed; fifth dan karate and fourth dan aikido by Suzune's statement
  demonstrated: true
  limits: Evaded by Ayanokōji
  willingness: Declines an open invitation from Ryūen; used force in the first scene
  evidence:
  - COTE:Y1V01:spine30:para0134
  - COTE:Y1V01:spine32:para0021
  - COTE:Y1V07.5:spine13:para0275 to COTE:Y1V07.5:spine13:para0288
  span:
    valid_from: Y1V01
    valid_until: Y1V11.5
    closed_by: "Y1V11.5: graduation; no later own conduct"
    evidence_through: Y1V07.5
- id: A03
  capacity: Reads motives and stratagems in hearings and meetings
  demonstrated: true
  limits: Missed the scheme against Tachibana and her distress
  willingness: High
  evidence:
  - COTE:Y1V02:spine40:para0581 to COTE:Y1V02:spine40:para0603
  - COTE:Y1V08:spine18:para0302 to COTE:Y1V08:spine18:para0322
  span:
    valid_from: Y1V02
    valid_until: Y1V11.5
    closed_by: "Y1V11.5: graduation; no later own conduct"
    evidence_through: Y1V08
- id: A04
  capacity: Explains his feelings
  demonstrated: true
  limits: Late and partial
  willingness: Unwilling until the final day
  evidence:
  - COTE:Y1V10:spine16:para0098
  - COTE:Y1V11.5:spine15:para0374 to COTE:Y1V11.5:spine15:para0420
  span:
    valid_from: Y1V10
    valid_until: Y1V11.5
    closed_by: "Y1V11.5: graduation; no later own conduct"
    evidence_through: Y1V11.5
stress:
- load: Suzune arrives and refuses to leave
  observed_change: Coercion, threat, then an attack on the person who intervenes
  recovery: Curiosity about Ayanokōji within minutes; no regret shown
  singular: true
  evidence:
  - COTE:Y1V01:spine30:para0112 to COTE:Y1V01:spine30:para0134
  - COTE:Y1V01:spine32:para0004 to COTE:Y1V01:spine32:para0013
  span:
    valid_from: Y1V01
    valid_until: null
    closed_by: null
    evidence_through: Y1V01
- load: Tachibana is about to be expelled through a rival's trap
  observed_change: Becomes quieter and more exact; acts at once
  recovery: Speaks of winning the lead back; shakes hands with Nagumo at graduation
  singular: true
  evidence:
  - COTE:Y1V08:spine18:para0299 to COTE:Y1V08:spine18:para0350
  - COTE:Y1V11.5:spine12:para0990 to COTE:Y1V11.5:spine12:para1000
  span:
    valid_from: Y1V08
    valid_until: null
    closed_by: null
    evidence_through: Y1V11.5
negative_constraints:
- id: N01
  unlikely: Bending his office to a private favour
  basis: REFUSAL
  scope: while president
  evidence:
  - COTE:Y1V04.5:spine19:para0123 to COTE:Y1V04.5:spine19:para0136
  - COTE:Y1V04.5:spine19:para0159
  span:
    valid_from: Y1V04.5
    valid_until: Y1V06
    closed_by: "Y1V06: end of his presidency"
    evidence_through: Y1V04.5
- id: N02
  unlikely: Fighting because he is provoked by a stranger
  basis: REFUSAL
  scope: one invitation and one assault by Ryūen
  evidence:
  - COTE:Y1V07.5:spine13:para0273 to COTE:Y1V07.5:spine13:para0288
  span:
    valid_from: Y1V07.5
    valid_until: Y1V11.5
    closed_by: "Y1V11.5: graduation; no later own conduct"
    evidence_through: Y1V07.5
- id: N03
  unlikely: Accepting a contest that risks other students
  basis: REFUSAL
  scope: Nagumo's proposals
  evidence:
  - COTE:Y1V08:spine11:para0690 to COTE:Y1V08:spine11:para0717
  span:
    valid_from: Y1V08
    valid_until: Y1V11.5
    closed_by: "Y1V11.5: graduation; no later own conduct"
    evidence_through: Y1V08
- id: N04
  unlikely: Making Suzune's choice for her, or telling her openly that he wants to see her
  basis: REPEATED_CHOICE_AGAINST
  scope: Y1V09, Y1V10 and the last day; in Y1V10, prompted by Ayanokōji, he does send the first message, without saying why (COTE:Y1V10:spine16:para0040 to COTE:Y1V10:spine16:para0080)
  evidence:
  - COTE:Y1V09:spine14:para0354
  - COTE:Y1V10:spine15:para0209 to COTE:Y1V10:spine15:para0220
  - COTE:Y1V11.5:spine15:para0029 to COTE:Y1V11.5:spine15:para0034
  - COTE:Y1V11.5:spine15:para0172 to COTE:Y1V11.5:spine15:para0174
  span:
    valid_from: Y1V09
    valid_until: Y1V11.5
    closed_by: "Y1V11.5: graduation; no later own conduct"
    evidence_through: Y1V11.5
- id: N05
  unlikely: Revealing an informant or a rule-breaker he has chosen not to pursue
  basis: REFUSAL
  scope: Kiriyama's name; Katsuragi's parcel
  evidence:
  - COTE:Y1V07.5:spine13:para0358 to COTE:Y1V07.5:spine13:para0360
  - COTE:Y1V04.5:spine19:para0169 to COTE:Y1V04.5:spine19:para0171
  span:
    valid_from: Y1V04.5
    valid_until: Y1V11.5
    closed_by: "Y1V11.5: graduation; no later own conduct"
    evidence_through: Y1V07.5
counterexamples:
- id: X01
  against: R01
  conduct: Tells Ayanokōji he will not look into the parcel, and so lets a breach pass
  resolution: He separates refusing to take part from hunting; kept as a bound on R01
  evidence:
  - COTE:Y1V04.5:spine19:para0157 to COTE:Y1V04.5:spine19:para0171
  span:
    valid_from: Y1V04.5
    valid_until: null
    closed_by: null
    evidence_through: Y1V04.5
- id: X02
  against: R02
  conduct: Asks Suzune whether school is fun and takes a step toward her
  resolution: Marks the beginning of the change that closes R02
  evidence:
  - COTE:Y1V10:spine16:para0118 to COTE:Y1V10:spine16:para0165
  span:
    valid_from: Y1V10
    valid_until: null
    closed_by: null
    evidence_through: Y1V10
- id: X03
  against: R03
  conduct: Blocks Ryūen's surprise punch and does not strike back
  resolution: His violence is not a general response to provocation
  evidence:
  - COTE:Y1V07.5:spine13:para0279 to COTE:Y1V07.5:spine13:para0293
  span:
    valid_from: Y1V07.5
    valid_until: null
    closed_by: null
    evidence_through: Y1V07.5
scenario_permissions:
- domain: canonical encounter (Year 1)
  permission: PORTABLE_BOUNDED
  voice_permission: VOICE_REGISTER_ONLY
  reason: Repeated conduct in office and with four people; keep the state before or after Y1V10 explicit
  span:
    valid_from: Y1V01
    valid_until: Y1V11.5
    closed_by: "Y1V11.5: graduation; no later own conduct"
    evidence_through: Y1V11.5
- domain: ordinary social
  permission: CONTEXT_ANCHORED
  voice_permission: VOICE_REGISTER_ONLY
  reason: Trace evidence; only talk with Ayanokōji and Tachibana is shown
  span:
    valid_from: Y1V04.5
    valid_until: Y1V11.5
    closed_by: "Y1V11.5: graduation; no later own conduct"
    evidence_through: Y1V11.5
- domain: high-stakes strategy
  permission: PORTABLE_BOUNDED
  voice_permission: VOICE_REGISTER_ONLY
  reason: R04 and R05, each from one main event, with the trust error stated
  span:
    valid_from: Y1V08
    valid_until: null
    closed_by: null
    evidence_through: Y1V09
- domain: violence toward Suzune
  permission: CONTEXT_ANCHORED
  voice_permission: VOICE_PARAPHRASE_ONLY
  reason: One narrated scene and one implied past; must be shown as harm, not romanticised or repeated as habit
  span:
    valid_from: Y1V01
    valid_until: null
    closed_by: null
    evidence_through: Y1V01
- domain: intimate or romantic
  permission: ABSTAIN_CHARACTER_SPECIFIC
  voice_permission: VOICE_ABSTAIN
  reason: Only his denial of dating Tachibana is depicted; no sexual scenario with a student under any framing
  span:
    valid_from: Y1V11
    valid_until: null
    closed_by: null
    evidence_through: Y1V11
- domain: Years 2 and 3, life after graduation
  permission: ABSTAIN_CHARACTER_SPECIFIC
  voice_permission: VOICE_ABSTAIN
  reason: Reports by others only
  span:
    valid_from: Y1V11.5
    valid_until: null
    closed_by: null
    evidence_through: Y3V05
- domain: cross-setting transfer
  permission: STRUCTURAL_ONLY
  voice_permission: VOICE_PARAPHRASE_ONLY
  reason: 'R01, R02 and R05 as structures: judge by rule, withhold care, pay for one''s own'
  span:
    valid_from: Y1V01
    valid_until: Y1V11.5
    closed_by: "Y1V11.5: graduation; no later own conduct"
    evidence_through: Y1V11.5
abstention:
- question: What are his parents and home like?
  missing_evidence: Never described; Ayanokōji's guess of an ordinary home is not confirmed
  gate: null
  would_resolve: A scene or his own statement
  span:
    valid_from: Y1V01
    valid_until: null
    closed_by: null
    evidence_through: Y3V05
- question: Did he regret the violence behind the dormitory?
  missing_evidence: His apology names the hair lie and the estrangement, not the violence
  gate: null
  would_resolve: His own statement about that night or earlier hurting
  span:
    valid_from: Y1V01
    valid_until: null
    closed_by: null
    evidence_through: Y3V05
- question: What does he feel for Tachibana?
  missing_evidence: A denial of dating and no interior passage
  gate: null
  would_resolve: Interior passage or later conduct
  span:
    valid_from: Y1V11
    valid_until: null
    closed_by: null
    evidence_through: Y3V05
- question: What does he do and think after graduation, and how would he meet Suzune again?
  missing_evidence: One report that he attends a university
  gate: null
  would_resolve: A post-graduation appearance
  span:
    valid_from: Y1V11.5
    valid_until: null
    closed_by: null
    evidence_through: Y3V05
```

## Use

Choose the state first. Before Y1V10 he gives Suzune verdicts, or in Y1V06 his bare presence as a witness, and tells others the reasons. After it he asks her questions. After Y1V11.5 there is no conduct to reconstruct. A scene that makes him only cold must account for R05 and R06; a scene that makes him only kind must account for R03. The weakest rules are R04 and R05, each built on one main event.
