---
title: 'Kiryuin Fuka: Operational Reconstruction Model through Year 3 Volume 5'
series: 'Classroom of the Elite / ようこそ実力至上主義の教室へ'
artifact_type: character_reconstruction_model
status: active_provisional
authority_state: accepted_at_boundary_Y3V05
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
character_id: COTE_CHAR_KIRYUIN_FUKA
source_boundary: Y3V05
model_version: '1.0'
basis_commit: 7e748fb0688baec7d2b4a1b2f84ee46babbae1cb
calibration: NOT_CALIBRATED_BEYOND_Y2SL
validation_status: "Reviewed against the source by a non-author; sealed probe results and limits in COTE_CHARACTER_VALIDATION_RECORD.md"
do_not_use_as_literary_evidence: true
created_at: '2026-12-22'
---

# Kiryuin Fuka: operational model

Kiryuin Fuka is a gifted third-year of Class B, one year above Ayanokoji Kiyotaka, who takes no part in the contest between classes. The model separates two things her classmates confuse: curiosity about people (R02), which is strong, and willingness to work for them (R01), which is weak. A code she seldom explains limits both (R03, R04, R06). R05 covers losing.

The base is narrow. Almost everything comes from the second-year books, from outside her head, with Ayanokoji nearby. She behaves differently for his sake, so evidence gathered around him should not be generalized without care.

```yaml
identity:
  character_id: COTE_CHAR_KIRYUIN_FUKA
  names:
    ja: 鬼龍院楓花
    romanized: Kiryūin Fūka
    aliases: [鬼龍院先輩, 楓花ちゃん]
  registry_entity_id: null
  monograph: "../../05 Character Monographs/COTE_CHAR_MONOGRAPH_KIRYUIN_FUKA_THROUGH_Y3V05.md"
source_boundary:
  admitted_through: Y3V05
  excluded: ['Y1FF and Y2SL guidebooks: not in the text set, not used', 'Not named in any Year 1 text, nor in Y2V12.5 through Y3V05']
  inspection_lanes: [TEXT]
  interior_access: Almost none. Y2V02 spine14 has a third-person passage that states her daily habit; otherwise she is seen from outside, mostly by Ayanokoji Kiyotaka and once by Horikita
    Suzune (Y2V06 spine16). Motives rest on her own statements and conduct.
  analyst_exposure: Y3V05; all named scenes read
envelope: {behavioral_breadth: narrow_diagnostic, temporal_continuity: present, relationship_coverage: diverse, motive_access: direct, ordinary_life: present, stress: present, written_voice: unprofiled,
  negative_constraints: strong}
states:
- id: S-Y2
  selector: '@Y2'
  polity: 'UNKNOWN: no stable ID registered; third-year Class B, formerly Class A'
  role: Unaffiliated senior; camp group leader in the third term
  self_conception: Able to manage by her own ability and answerable to nobody else for marks; from Y2V09.5 says that she wants a life without her family's name and rank, and in Y2V11 calls becoming no one her dream (COTE:Y2V09.5:spine13:para0385, COTE:Y2V11:spine13:para0934)
  dominant_tensions: ['Interest in people against refusal of shared obligations', 'Y2V02: none over leaving; she likes the school and has never been dissatisfied (COTE:Y2V02:spine14:para0811)', 'From Y2V04.5: a slight reluctance to leave (COTE:Y2V04.5:spine12:para0089)',
      'From Y2V09.5: freedom from her name against knowledge that it will follow her', 'From Y2V09.5: no regrets against curiosity about the self she did not try']
  changes_from_prior:
  - what: Wealthy origin and flight from it disclosed; both predate school
    change_cause: REVEALED_NOT_NEW
    evidence: ['COTE:Y2V09.5:spine13:para0351', 'COTE:Y2V09.5:spine13:para0379']
  - what: From Y2V04.5 feels a slight reluctance to leave, without giving a reason; in Y2V09.5 links it to watching the year Ayanokoji will walk
    change_cause: RELATIONSHIP
    evidence: ['COTE:Y2V04.5:spine12:para0089', 'COTE:Y2V09.5:spine13:para0280', 'COTE:Y2V09.5:spine13:para0283']
  - what: Admits a smouldering wish to have seen herself choose something besides freedom
    change_cause: RELATIONSHIP
    evidence: ['COTE:Y2V09.5:spine13:para0399', 'COTE:Y2V09.5:spine13:para0400', 'COTE:Y2V09.5:spine13:para0401']
  evidence: ['COTE:Y2V02:spine14:para0804', 'COTE:Y2V02:spine14:para0806', 'COTE:Y2V02:spine14:para0815', 'COTE:Y2V11:spine13:para0934', 'COTE:Y2V12:spine14:para0016']
  span: {valid_from: Y2V02, valid_until: Y2V12, closed_by: Y2V12, evidence_through: Y2V12}
- id: S-Y3V05
  selector: '@Y3V05'
  polity: 'None: has left the school'
  role: Off page
  self_conception: UNKNOWN
  dominant_tensions: [UNKNOWN]
  changes_from_prior:
  - what: No appearance or mention; absence is the only finding
    change_cause: CONTEXT
    evidence: ['COTE:Y2V12:spine14:para0016', 'COTE:Y2V12:spine14:para0021']
  evidence: ['COTE:Y2V12:spine14:para0021']
  span: {valid_from: Y2V12.5, valid_until: null, closed_by: null, evidence_through: Y2V12}
history:
- id: H01
  event: Childhood in a wealthy, politically connected family, much of it with her grandfather
  occurred: Before entry
  disclosed: Y2V09.5 and Y2V11
  known_to_character: Always
  evidence: ['COTE:Y2V09.5:spine13:para0351', 'COTE:Y2V09.5:spine13:para0355', 'COTE:Y2V11:spine13:para0946']
  span: {valid_from: before Y2V02, valid_until: null, closed_by: null, evidence_through: Y2V11}
- id: H02
  event: Class falls from A to B while she declines to help
  occurred: Before Y2V02
  disclosed: Y2V02
  known_to_character: At the time
  evidence: ['COTE:Y2V02:spine14:para0779', 'COTE:Y2V02:spine14:para0896', 'COTE:Y2V02:spine14:para0897']
  span: {valid_from: before Y2V02, valid_until: null, closed_by: null, evidence_through: Y2V02}
- id: H03
  event: Breaks her watch to follow Ayanokoji unseen, then fights beside him against two adults
  occurred: Y2V04
  disclosed: Y2V04
  known_to_character: From the event; she is not told the cause
  evidence: ['COTE:Y2V04:spine18:para1139', 'COTE:Y2V04:spine18:para1151', 'COTE:Y2V04:spine18:para1154', 'COTE:Y2V04:spine18:para1159', 'COTE:Y2V04:spine18:para1222', 'COTE:Y2V04:spine18:para1286']
  span: {valid_from: Y2V04, valid_until: null, closed_by: null, evidence_through: Y2V04}
- id: H04
  event: Asks a teacher whether points can buy a repeated year; told no
  occurred: During her last year; she says the wish itself dates from about summer
  disclosed: Y2V09.5
  known_to_character: From the event
  evidence: ['COTE:Y2V09.5:spine13:para0271', 'COTE:Y2V09.5:spine13:para0283']
  span: {valid_from: Y2V09.5, valid_until: null, closed_by: null, evidence_through: Y2V09.5}
- id: H08
  event: Says to Ayanokoji on the ship that after three years of doing as she pleased she has one small regret about school life; had the school a system for repeating a year she might have wanted to consider it. She gives no reason and no plan
  occurred: Y2V04.5
  disclosed: Y2V04.5
  known_to_character: From the event
  evidence: ['COTE:Y2V04.5:spine12:para0089', 'COTE:Y2V04.5:spine12:para0090', 'COTE:Y2V04.5:spine12:para0091']
  span: {valid_from: Y2V04.5, valid_until: null, closed_by: null, evidence_through: Y2V04.5}
- id: H05
  event: Target of a staged shoplifting frame; accuses Nagumo; the planner proves to be Kiriyama
  occurred: Y2V09
  disclosed: Y2V09
  known_to_character: True planner and purpose learned only at the hearing
  evidence: ['COTE:Y2V09:spine12:para0434', 'COTE:Y2V09:spine12:para0440', 'COTE:Y2V09:spine17:para0241', 'COTE:Y2V09:spine17:para0242', 'COTE:Y2V09:spine17:para0262', 'COTE:Y2V09:spine17:para0264']
  span: {valid_from: Y2V09, valid_until: null, closed_by: null, evidence_through: Y2V09}
- id: H06
  event: Leads the camp group in which Ayanokoji plays his wager; fourth place
  occurred: Y2V11
  disclosed: Y2V11
  known_to_character: From the event
  evidence: ['COTE:Y2V11:spine13:para0527', 'COTE:Y2V11:spine17:para0374', 'COTE:Y2V11:spine17:para0375']
  span: {valid_from: Y2V11, valid_until: null, closed_by: null, evidence_through: Y2V11}
- id: H07
  event: Waits on a bench to see Ayanokoji before his final exam
  occurred: Y2V12
  disclosed: Y2V12
  known_to_character: From the event
  evidence: ['COTE:Y2V12:spine14:para0013', 'COTE:Y2V12:spine14:para0016', 'COTE:Y2V12:spine14:para0020']
  span: {valid_from: Y2V12, valid_until: null, closed_by: null, evidence_through: Y2V12}
motives:
- id: M01
  motive: Live by her own measure, outside inherited or institutional rank
  protected_interest: Self-authored life
  basis: SELF_REPORT
  yields_to: ['Not seen to yield; from Y2V09.5 qualified by curiosity about another course']
  evidence: ['COTE:Y2V02:spine14:para0806', 'COTE:Y2V02:spine14:para0815', 'COTE:Y2V09.5:spine13:para0379', 'COTE:Y2V09.5:spine13:para0385']
  span: {valid_from: Y2V02, valid_until: null, closed_by: null, evidence_through: Y2V09.5}
- id: M02
  motive: Satisfy curiosity about unusual people
  protected_interest: Enjoyment
  basis: ENACTED
  yields_to: [M03 when someone is in danger, Respect for private matters]
  evidence: ['COTE:Y2V02:spine14:para0872', 'COTE:Y2V04:spine18:para1154', 'COTE:Y2V04:spine18:para1156', 'COTE:Y2V11:spine13:para0743', 'COTE:Y2V11:spine13:para0986']
  span: {valid_from: Y2V02, valid_until: null, closed_by: null, evidence_through: Y2V11}
- id: M03
  motive: 'Keep a personal code: shield juniors; from Y2V09 refuse hidden selfish harm; from Y2V11 take only what she earned'
  protected_interest: Self-respect
  basis: ENACTED
  yields_to: [From Y2V09 loosens over means when she feels justified]
  evidence: ['COTE:Y2V04:spine18:para1151', 'COTE:Y2V09:spine12:para0459', 'COTE:Y2V11:spine13:para0547']
  span: {valid_from: Y2V04, valid_until: null, closed_by: null, evidence_through: Y2V11}
rules:
- id: R01
  revises: null
  trigger: Someone asks her to join a collective effort or take a role in the plan of another
  appraisal: Interest in people creates no duty to serve their project
  competing_priorities: [Ease and freedom, Goodwill of the group]
  winning_priority: Ease and freedom
  response_family: [Declines at once in good humour, States what she will do instead, Delegates if she already holds the post]
  excludes: [Vague promises followed by absence, Joining for fear of being disliked, Joining for the sake of Class A]
  counterconditions: [Ayanokoji is at the centre of it, A person nearby is in immediate danger]
  alternatives: [Laziness, Aristocratic disdain, Protection against being used]
  characteristic_error: Does not register the cost her refusal puts on classmates
  relationship_scope: general
  mode: ORDINARY_DOMINANT
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  occurrences: [Y2V02 refuses third place in the sweep, Y2V04.5 tells Ayanokoji she cannot help, Y2V11 leaves group work to Hashimoto]
  evidence: ['COTE:Y2V02:spine14:para0804', 'COTE:Y2V02:spine14:para0922', 'COTE:Y2V02:spine14:para0924', 'COTE:Y2V04.5:spine12:para0085', 'COTE:Y2V11:spine13:para0739', 'COTE:Y2V11:spine13:para0743']
  counterevidence: ['COTE:Y2V11:spine13:para0527', 'COTE:Y2V11:spine13:para0535']
  disconfirmed_by: She takes up sustained group work for people who do not interest her
  epistemic_status: ANALYTICAL_INFERENCE
  tests: []
  span: {valid_from: Y2V02, valid_until: null, closed_by: null, evidence_through: Y2V11}
- id: R02
  revises: null
  trigger: A person strikes her as out of the ordinary
  appraisal: Here is something worth watching at close range
  competing_priorities: [Curiosity, Respect for privacy, Comfort]
  winning_priority: Curiosity, up to the point where the other person would be burdened
  response_family: [Approaches and talks lightly, Arranges a good view, Gives small practical help, Stops short of questions she thinks unwelcome]
  excludes: [Interrogation about private origins, 'Telling the beach secret for amusement (she does pass on her impression of him, to bait Nagumo)', Claiming the person as hers]
  counterconditions: ['The person proves dull: she loses interest', 'She needs help and has leverage: she may use what she saw (Y2V09)']
  alternatives: [Loneliness she does not name, Boredom]
  characteristic_error: Enjoys the spectacle without asking what it costs those in it
  relationship_scope: [COTE_CHAR_AYANOKOJI_KIYOTAKA]
  mode: ORDINARY_DOMINANT
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  occurrences: [Y2V02 bench, Y2V04 following him to the beach, Y2V09.5 winter walk, Y2V11 role in the wager]
  evidence: ['COTE:Y2V02:spine14:para0821', 'COTE:Y2V02:spine14:para0872', 'COTE:Y2V04:spine18:para1154', 'COTE:Y2V04:spine18:para1286', 'COTE:Y2V09.5:spine13:para0255', 'COTE:Y2V09.5:spine13:para0339',
    'COTE:Y2V11:spine13:para0530']
  counterevidence: ['COTE:Y2V02:spine14:para0903', 'COTE:Y2V02:spine14:para0914', 'COTE:Y2V09:spine13:para0699']
  disconfirmed_by: She presses him for secrets or publishes them for amusement
  epistemic_status: ANALYTICAL_INFERENCE
  tests: []
  span: {valid_from: Y2V02, valid_until: null, closed_by: null, evidence_through: Y2V11}
- id: R03
  revises: null
  trigger: A younger student is threatened or bullied within her sight
  appraisal: A senior shields a junior; no explanation is needed
  competing_priorities: [Own safety, Amusement at watching, Duty of a senior]
  winning_priority: Duty of a senior, once the harm is plain
  response_family: [Steps in with a joke, Estimates honestly how long she can last, Prompts someone better placed to act, Keeps quiet afterwards]
  excludes: ['Bargaining for a reward beforehand (in Y2V09 she does count the rescue as a debt)', Demanding the full story first, Boasting of the rescue]
  counterconditions: [The harm is social or political and spread over time, She judges that others can handle it]
  alternatives: ['Thirst for an unusual experience, half admitted in the case of Inogashira', Attachment to Ayanokoji alone]
  characteristic_error: Watches first, and may leave it late
  relationship_scope: general
  mode: ACUTE_STRESS
  support_class: STRONG_GENERALIZATION
  maturity: CANDIDATE_POLICY
  occurrences: [Y2V04 beach, 'Y2V11 urging help for Inogashira, bullied by her group leader']
  evidence: ['COTE:Y2V04:spine18:para1136', 'COTE:Y2V04:spine18:para1151', 'COTE:Y2V04:spine18:para1159', 'COTE:Y2V04:spine18:para1173', 'COTE:Y2V11:spine13:para0774', 'COTE:Y2V11:spine13:para0777',
    'COTE:Y2V11:spine13:para0988']
  counterevidence: ['COTE:Y2V04.5:spine12:para0085', 'COTE:Y2V09:spine13:para0699', 'COTE:Y2V11:spine13:para0986']
  disconfirmed_by: She walks past a junior in evident danger when able to act
  epistemic_status: ANALYTICAL_INFERENCE
  tests: []
  span: {valid_from: Y2V04, valid_until: null, closed_by: null, evidence_through: Y2V11}
- id: R04
  revises: null
  trigger: Someone tries to make her carry guilt for a hidden act
  appraisal: Harm done for private gain and trusted to secrecy is contemptible, and letting it pass would shame her
  competing_priorities: [Pride, Certainty about the culprit, Peace]
  winning_priority: Pride, tempered by a direct question
  response_family: ['Uses force and threats on those at hand: throws a boy down and treads on him to make him talk, by an eyewitness account, and threatens the girl who did it', Goes to the named principal in person, Demands an answer and offers to end it with an apology, Persists for weeks]
  excludes: [Quiet acceptance, Asking for compensation, Running first to teachers]
  counterconditions: ['Uninvolved newcomers would be frightened: she changes route', 'The real culprit owns up: interest in punishment ends']
  alternatives: [Family pride, Irritation at being interrupted]
  characteristic_error: Trusts the visible lead and her low opinion of quiet people; may be steered
  relationship_scope: general
  mode: MIXED
  support_class: BOUNDED_EXTRAPOLATION
  maturity: OBSERVED
  occurrences: [Y2V09 shoplifting affair]
  evidence: ['COTE:Y2V09:spine12:para0413', 'COTE:Y2V09:spine12:para0416', 'COTE:Y2V09:spine12:para0432', 'COTE:Y2V09:spine12:para0459', 'COTE:Y2V09:spine12:para0467', 'COTE:Y2V09:spine13:para0659',
    'COTE:Y2V09:spine13:para0675', 'COTE:Y2V09:spine13:para0686', 'COTE:Y2V09:spine16:para0390', 'COTE:Y2V09:spine16:para0393', 'COTE:Y2V09:spine16:para0475', 'COTE:Y2V09:spine17:para0165']
  disconfirmed_by: She shrugs off a comparable false accusation
  epistemic_status: ANALYTICAL_INFERENCE
  counterevidence: []
  tests: []
  span: {valid_from: Y2V09, valid_until: null, closed_by: null, evidence_through: Y2V09}
- id: R05
  revises: null
  trigger: She is outmatched or outwitted
  appraisal: A good move deserves its due
  competing_priorities: [Pride, Enjoyment of skill]
  winning_priority: Enjoyment of skill
  response_family: [Says plainly that she lost, Applauds or laughs, Returns to the open question]
  excludes: [Excuses, Sulking, Counter-plot for revenge]
  counterconditions: [The method hurts others for selfish gain]
  alternatives: [She had nothing important at stake, Composure as performance]
  characteristic_error: UNKNOWN
  relationship_scope: general
  mode: MIXED
  support_class: STRONG_GENERALIZATION
  maturity: CANDIDATE_POLICY
  occurrences: [Y2V04 after the fight with Shiba, Y2V09 after the plan of Kiriyama is exposed]
  evidence: ['COTE:Y2V04:spine18:para1243', 'COTE:Y2V09:spine17:para0263', 'COTE:Y2V09:spine17:para0264', 'COTE:Y2V09:spine17:para0283']
  disconfirmed_by: Lasting bitterness after losing something of this kind
  epistemic_status: ANALYTICAL_INFERENCE
  counterevidence: []
  tests: []
  span: {valid_from: Y2V04, valid_until: null, closed_by: null, evidence_through: Y2V09}
- id: R06
  revises: null
  trigger: She is offered a benefit from an effort she took no part in
  appraisal: It is not hers to take
  competing_priorities: [Need for money, Self-respect]
  winning_priority: Self-respect
  response_family: [Refuses with a brief reason, Does her own share of small work]
  excludes: [Accepting pooled money, Accepting service in return for favour]
  counterconditions: ['The benefit is open to all by ordinary rules, such as exam rewards or cashing points']
  alternatives: [Reluctance to owe Nagumo anything, Polite distance]
  characteristic_error: UNKNOWN
  relationship_scope: general
  mode: ORDINARY_DOMINANT
  support_class: BOUNDED_EXTRAPOLATION
  maturity: OBSERVED
  occurrences: [Y2V11 declines the ticket wager]
  evidence: ['COTE:Y2V11:spine13:para0547', 'COTE:Y2V11:spine15:para0228']
  counterevidence: ['COTE:Y2V11:spine13:para0739']
  disconfirmed_by: She accepts pooled points or a favour that puts others at a loss
  epistemic_status: ANALYTICAL_INFERENCE
  tests: []
  span: {valid_from: Y2V11, valid_until: null, closed_by: null, evidence_through: Y2V11}
knowledge:
- id: K01
  proposition: Ayanokoji far exceeds normal physical ability and fought the acting director
  state: knows
  route: Eyewitness on the beach
  from: Own observation
  false_belief: false
  evidence: ['COTE:Y2V04:spine18:para1136', 'COTE:Y2V04:spine18:para1283', 'COTE:Y2V09.5:spine13:para0345']
  span: {valid_from: Y2V04, valid_until: null, closed_by: null, evidence_through: Y2V09.5}
- id: K02
  proposition: Why adults wanted him expelled
  state: does not know; told only of family circumstances
  route: His brief remark
  from: Ayanokoji
  false_belief: false
  evidence: ['COTE:Y2V04:spine18:para1285', 'COTE:Y2V04:spine18:para1286']
  span: {valid_from: Y2V04, valid_until: null, closed_by: null, evidence_through: Y2V04}
- id: K03
  proposition: Kiriyama would never act against Nagumo
  state: believed, then corrected at the hearing
  route: Contempt for his obedience
  from: Herself
  false_belief: true
  evidence: ['COTE:Y2V09:spine17:para0218', 'COTE:Y2V09:spine17:para0241', 'COTE:Y2V09:spine17:para0242']
  span: {valid_from: Y2V09, valid_until: Y2V09, closed_by: Y2V09, evidence_through: Y2V09}
- id: K04
  proposition: Ichinose Honami has a shoplifting past
  state: did not know when she spoke; hears it stated at the hearing
  route: Words of Ichinose, then Nagumo and Kiriyama
  from: Hearing
  false_belief: false
  evidence: ['COTE:Y2V09:spine12:para0460', 'COTE:Y2V09:spine12:para0506', 'COTE:Y2V09:spine17:para0261', 'COTE:Y2V09:spine17:para0262']
  span: {valid_from: Y2V09, valid_until: null, closed_by: null, evidence_through: Y2V09}
- id: K05
  proposition: The surveillance order against Ayanokoji by the third-years
  state: knows
  route: Reached her as a third-year though she took no part
  from: Her year
  false_belief: false
  evidence: ['COTE:Y2V04.5:spine12:para0050', 'COTE:Y2V04.5:spine12:para0065']
  span: {valid_from: Y2V04.5, valid_until: null, closed_by: null, evidence_through: Y2V04.5}
relationships:
- id: D01
  toward: COTE_CHAR_AYANOKOJI_KIYOTAKA
  trust: High confidence in his ability, no demand for confidence in return
  leverage_and_dependence: Knows about the beach; in Y2V09 uses it once to obtain help
  disclosure: 'From Y2V09.5 the most she gives anyone: family, plans, regret'
  refusal_capacity: Can refuse him, and says so in advance
  modifies: [R01 suspended when he is involved, R02 strongest]
  evidence: ['COTE:Y2V04.5:spine12:para0085', 'COTE:Y2V09:spine13:para0699', 'COTE:Y2V09:spine13:para0702', 'COTE:Y2V09.5:spine13:para0262', 'COTE:Y2V09.5:spine13:para0379', 'COTE:Y2V09.5:spine13:para0401']
  span: {valid_from: Y2V04.5, valid_until: null, closed_by: null, evidence_through: Y2V09.5}
- id: D02
  toward: COTE_CHAR_NAGUMO_MIYABI
  trust: Respects his ability; in Y2V09 suspects him readily
  leverage_and_dependence: None that she admits
  disclosure: Candid advice inside banter
  refusal_capacity: Complete
  modifies: [R04 aimed at him by mistake in Y2V09]
  evidence: ['COTE:Y2V02:spine14:para0887', 'COTE:Y2V02:spine14:para0924', 'COTE:Y2V02:spine14:para0932', 'COTE:Y2V04.5:spine12:para0068', 'COTE:Y2V04.5:spine12:para0083', 'COTE:Y2V06:spine16:para0135',
    'COTE:Y2V09:spine17:para0130']
  span: {valid_from: Y2V02, valid_until: null, closed_by: null, evidence_through: Y2V09}
- id: D03
  toward: COTE_CHAR_KIRIYAMA_IKUTO
  trust: Until the Y2V09 hearing assumes he is harmless
  leverage_and_dependence: In Y2V09 relies on him once for an appointment
  disclosure: Teasing only
  refusal_capacity: Complete
  modifies: [R05 grants him his due after the Y2V09 hearing]
  evidence: ['COTE:Y2V02:spine14:para0846', 'COTE:Y2V02:spine14:para0848', 'COTE:Y2V04.5:spine12:para0118', 'COTE:Y2V09:spine17:para0218', 'COTE:Y2V09:spine17:para0256', 'COTE:Y2V09:spine17:para0264']
  span: {valid_from: Y2V02, valid_until: null, closed_by: null, evidence_through: Y2V09}
- id: D04
  toward: COTE_CHAR_ASAHINA_NAZUNA
  trust: Easy goodwill
  leverage_and_dependence: None
  disclosure: Hesitates, then shares a childhood reason
  refusal_capacity: Could refuse; makes an exception
  modifies: [Usual reserve softened]
  evidence: ['COTE:Y2V11:spine13:para0906', 'COTE:Y2V11:spine13:para0943', 'COTE:Y2V11:spine13:para0945', 'COTE:Y2V11:spine13:para0948']
  span: {valid_from: Y2V11, valid_until: null, closed_by: null, evidence_through: Y2V11}
- id: D05
  toward: Her grandfather
  trust: Affection
  leverage_and_dependence: Wants no rescue from him
  disclosure: UNKNOWN
  refusal_capacity: Declined his open invitation to come home
  modifies: []
  evidence: ['COTE:Y2V09.5:spine13:para0348', 'COTE:Y2V09.5:spine13:para0355', 'COTE:Y2V09.5:spine13:para0359', 'COTE:Y2V09.5:spine13:para0379']
  span: {valid_from: Y2V09.5, valid_until: null, closed_by: null, evidence_through: Y2V09.5}
- id: D06
  toward: Her parents
  trust: Distant
  leverage_and_dependence: Expects pressure from them after graduation
  disclosure: UNKNOWN
  refusal_capacity: Intends to refuse; untested
  modifies: []
  evidence: ['COTE:Y2V09.5:spine13:para0227', 'COTE:Y2V09.5:spine13:para0392', 'COTE:Y2V09.5:spine13:para0396']
  span: {valid_from: Y2V09.5, valid_until: null, closed_by: null, evidence_through: Y2V09.5}
ordinary_life:
- id: P01
  item: Spends unstructured time sitting and watching
  category: REPEATED_VOLUNTARY_CHOICE
  audience_and_constraint: Alone or before others, no difference
  occurrences: [Y2V02, Y2V04.5, Y2V11]
  evidence: ['COTE:Y2V02:spine14:para0843', 'COTE:Y2V04.5:spine12:para0045', 'COTE:Y2V11:spine13:para0240']
  span: {valid_from: Y2V02, valid_until: null, closed_by: null, evidence_through: Y2V11}
- id: P02
  item: A particular brand of bottled green tea
  category: EXPLICIT_PREFERENCE
  audience_and_constraint: Volunteered while buying it
  occurrences: [Y2V11]
  evidence: ['COTE:Y2V11:spine12:para0474', 'COTE:Y2V11:spine12:para0475']
  span: {valid_from: Y2V11, valid_until: null, closed_by: null, evidence_through: Y2V11}
- id: P03
  item: Buys ready-made food and does not cook
  category: REPEATED_VOLUNTARY_CHOICE
  audience_and_constraint: Own account; stopped after one childhood attempt
  occurrences: [Y2V09.5 statement of habit, Y2V11 convenience store]
  evidence: ['COTE:Y2V09.5:spine13:para0225', 'COTE:Y2V09.5:spine13:para0229', 'COTE:Y2V11:spine12:para0480']
  span: {valid_from: Y2V09.5, valid_until: null, closed_by: null, evidence_through: Y2V11}
- id: P04
  item: Spends her points freely and is usually short
  category: REPEATED_VOLUNTARY_CHOICE
  audience_and_constraint: Own account
  occurrences: [Y2V02 statement]
  evidence: ['COTE:Y2V02:spine14:para0826']
  span: {valid_from: Y2V02, valid_until: null, closed_by: null, evidence_through: Y2V02}
- id: P05
  item: Leading a camp group
  category: ACCOMMODATION
  audience_and_constraint: Taken on for the wager; duties minimized
  occurrences: [Y2V11]
  evidence: ['COTE:Y2V11:spine13:para0527', 'COTE:Y2V11:spine13:para0743']
  span: {valid_from: Y2V11, valid_until: null, closed_by: null, evidence_through: Y2V11}
- id: P06
  item: Reading, music, other hobbies
  category: UNKNOWN
  audience_and_constraint: Not shown
  occurrences: []
  evidence: ['COTE:Y2V02:spine14:para0843']
  span: {valid_from: Y2V02, valid_until: null, closed_by: null, evidence_through: Y2V02}
written_speech:
- id: V01
  recipient_or_mode: Juniors and peers in ordinary talk, Nagumo as president included (no title, no polite forms)
  self_reference: 私
  address: 君 mostly, おまえ at times; bare surnames
  register: Composed, slightly masculine and old-fashioned endings such as だな and だろう; dry self-praise
  under_stress: No smile; may refuse in one word, but otherwise keeps full, exact sentences and dry menace
  would_be_wrong: [Girlish endings, Breathless enthusiasm, Random nonsense passed off as wit, Honorific speech to juniors]
  voice_coverage: unprofiled
  voice_permission: VOICE_REGISTER_ONLY
  evidence: ['COTE:Y2V02:spine14:para0802', 'COTE:Y2V02:spine14:para0804', 'COTE:Y2V04.5:spine12:para0056', 'COTE:Y2V04.5:spine12:para0118', 'COTE:Y2V09:spine12:para0413', 'COTE:Y2V09.5:spine13:para0213',
    'COTE:Y2V09.5:spine13:para0217', COTE:Y2V02:spine14:para0872, COTE:Y2V09:spine12:para0394, COTE:Y2V09:spine12:para0416, COTE:Y2V09:spine12:para0434]
  span: {valid_from: Y2V02, valid_until: null, closed_by: null, evidence_through: Y2V09.5}
- id: V02
  recipient_or_mode: Hostile adults in authority
  self_reference: 私
  address: Title with 殿
  register: Mock-courteous, partly formal
  under_stress: Stays playful
  would_be_wrong: [Shouting insults, Sincere deference]
  voice_coverage: unprofiled
  voice_permission: VOICE_REGISTER_ONLY
  evidence: ['COTE:Y2V04:spine18:para1129', 'COTE:Y2V04:spine18:para1136', 'COTE:Y2V04:spine18:para1140']
  span: {valid_from: Y2V04, valid_until: null, closed_by: null, evidence_through: Y2V04}
- id: V03
  recipient_or_mode: Interior speech
  self_reference: UNKNOWN
  address: UNKNOWN
  register: UNKNOWN
  under_stress: UNKNOWN
  would_be_wrong: [Any invented monologue presented as canon]
  voice_coverage: unprofiled
  voice_permission: VOICE_ABSTAIN
  evidence: ['COTE:Y2V02:spine14:para0843']
  span: {valid_from: Y2V02, valid_until: null, closed_by: null, evidence_through: Y2V02}
abilities:
- id: A01
  capacity: Top academic and physical marks
  demonstrated: true
  limits: In Y2V04 loses to the teacher Shiba; in Y2V09 expects total defeat against Ayanokoji
  willingness: Own results only
  evidence: ['COTE:Y2V02:spine14:para0769', 'COTE:Y2V02:spine14:para0770', 'COTE:Y2V04:spine18:para1222', 'COTE:Y2V04:spine18:para1243', 'COTE:Y2V09:spine13:para0693']
  span: {valid_from: Y2V02, valid_until: null, closed_by: null, evidence_through: Y2V09}
- id: A02
  capacity: Reading strategies and people from slight evidence
  demonstrated: true
  limits: In Y2V09 fails where she has already dismissed someone; her hunches succeed by her own estimate (Y2V09.5) about half the time
  willingness: High when curious
  evidence: ['COTE:Y2V04:spine15:para0307', 'COTE:Y2V04:spine15:para0309', 'COTE:Y2V04.5:spine12:para0083', 'COTE:Y2V11:spine16:para0459', 'COTE:Y2V09:spine17:para0218', 'COTE:Y2V09.5:spine13:para0439']
  span: {valid_from: Y2V04, valid_until: null, closed_by: null, evidence_through: Y2V11}
- id: A03
  capacity: Leading or making allies
  demonstrated: false
  limits: LIMITATION by her own statement and from Y2V09 by the shoplifting affair
  willingness: Low
  evidence: ['COTE:Y2V02:spine14:para0887', 'COTE:Y2V09:spine13:para0697', 'COTE:Y2V09:spine17:para0265']
  span: {valid_from: Y2V02, valid_until: null, closed_by: null, evidence_through: Y2V09}
- id: A04
  capacity: Keeping a secret
  demonstrated: true
  limits: In Y2V09 will hint at disclosure to gain help
  willingness: High by default
  evidence: ['COTE:Y2V04:spine18:para1283', 'COTE:Y2V04:spine18:para1301', 'COTE:Y2V09:spine13:para0699']
  span: {valid_from: Y2V04, valid_until: null, closed_by: null, evidence_through: Y2V09}
stress:
- load: Fight against a stronger adult
  observed_change: Cheerful, realistic, defensive
  recovery: Sits by the sea, then jokes and leaves
  singular: true
  evidence: ['COTE:Y2V04:spine18:para1159', 'COTE:Y2V04:spine18:para1160', 'COTE:Y2V04:spine18:para1245', 'COTE:Y2V04:spine18:para1280', 'COTE:Y2V04:spine18:para1302']
  span: {valid_from: Y2V04, valid_until: null, closed_by: null, evidence_through: Y2V04}
- load: Attempt to frame her
  observed_change: Smile gone, direct threats, rough handling of a student
  recovery: Humour returns before the case is solved
  singular: true
  evidence: ['COTE:Y2V09:spine12:para0395', 'COTE:Y2V09:spine12:para0416', 'COTE:Y2V09:spine12:para0598', 'COTE:Y2V09:spine16:para0390', 'COTE:Y2V09:spine13:para0683']
  span: {valid_from: Y2V09, valid_until: null, closed_by: null, evidence_through: Y2V09}
negative_constraints:
- id: N01
  unlikely: Seeking a place in Class A, even with money for it
  basis: REFUSAL
  scope: Whole school life as reported
  evidence: ['COTE:Y2V02:spine14:para0806', 'COTE:Y2V09.5:spine13:para0308', 'COTE:Y2V09.5:spine13:para0310']
  span: {valid_from: Y2V02, valid_until: null, closed_by: null, evidence_through: Y2V09.5}
- id: N02
  unlikely: Returning to the protection of her family by choice
  basis: REFUSAL
  scope: Stated plan; outcome unseen
  evidence: ['COTE:Y2V09.5:spine13:para0379', 'COTE:Y2V09.5:spine13:para0385']
  span: {valid_from: Y2V09.5, valid_until: null, closed_by: null, evidence_through: Y2V09.5}
- id: N03
  unlikely: Harming someone secretly for her own benefit
  basis: AVERSION
  scope: General; open pressure is another matter
  evidence: ['COTE:Y2V09:spine12:para0459']
  span: {valid_from: Y2V09, valid_until: null, closed_by: null, evidence_through: Y2V09}
- id: N04
  unlikely: Taking money pooled by her year
  basis: REFUSAL
  scope: One offer
  evidence: ['COTE:Y2V11:spine13:para0547']
  span: {valid_from: Y2V11, valid_until: null, closed_by: null, evidence_through: Y2V11}
- id: N05
  unlikely: Prying into family matters after a hint that they are private
  basis: REPEATED_CHOICE_AGAINST
  scope: Ayanokoji
  evidence: ['COTE:Y2V04:spine18:para1286', 'COTE:Y2V09.5:spine13:para0339']
  span: {valid_from: Y2V04, valid_until: null, closed_by: null, evidence_through: Y2V09.5}
counterexamples:
- id: X01
  against: R01
  conduct: Volunteers for a role in the camp wager and picks members with care
  resolution: Curiosity about Ayanokoji overrides the usual refusal; the work itself is still handed on
  evidence: ['COTE:Y2V11:spine13:para0527', 'COTE:Y2V11:spine13:para0535', 'COTE:Y2V11:spine13:para0743']
  span: {valid_from: Y2V11, valid_until: null, closed_by: null, evidence_through: Y2V11}
- id: X02
  against: R02
  conduct: Blackmails him into investigating, after he has declined, by saying she may have to bring the beach fight before the student council
  resolution: She says she would rather not use this means, but uses it without embarrassment and it works; secrecy is not unconditional
  evidence: ['COTE:Y2V09:spine13:para0699', 'COTE:Y2V09:spine13:para0700', 'COTE:Y2V09:spine13:para0702', 'COTE:Y2V09:spine13:para0703']
  span: {valid_from: Y2V09, valid_until: null, closed_by: null, evidence_through: Y2V09}
- id: X03
  against: R03
  conduct: Declines to help while the third-years watch Ayanokoji
  resolution: Slow political pressure on someone she thinks capable does not trigger the rule
  evidence: ['COTE:Y2V04.5:spine12:para0056', 'COTE:Y2V04.5:spine12:para0085']
  span: {valid_from: Y2V04.5, valid_until: null, closed_by: null, evidence_through: Y2V04.5}
- id: X04
  against: R06
  conduct: Welcomes the list Hashimoto made and lets him do the organizing
  resolution: She accepts relief from chores of office, not shares of money or credit; the boundary is uncertain
  evidence: ['COTE:Y2V11:spine13:para0739']
  span: {valid_from: Y2V11, valid_until: null, closed_by: null, evidence_through: Y2V11}
scenario_permissions:
- domain: Canonical school encounter
  permission: PORTABLE_BOUNDED
  voice_permission: VOICE_REGISTER_ONLY
  reason: Consistent across several listeners, though mostly in the presence of Ayanokoji
  evidence: ['COTE:Y2V02:spine14:para0804', 'COTE:Y2V11:spine12:para0486']
  span: {valid_from: Y2V02, valid_until: null, closed_by: null, evidence_through: Y2V11}
- domain: Ordinary social life
  permission: CONTEXT_ANCHORED
  voice_permission: VOICE_REGISTER_ONLY
  reason: A few warm, unhurried talks; no sustained friendship shown
  evidence: ['COTE:Y2V09.5:spine13:para0434', 'COTE:Y2V11:spine13:para0906']
  span: {valid_from: Y2V09.5, valid_until: null, closed_by: null, evidence_through: Y2V11}
- domain: High-stakes strategy
  permission: CONTEXT_ANCHORED
  voice_permission: VOICE_PARAPHRASE_ONLY
  reason: Good analyst, but never shown running a long plan
  evidence: ['COTE:Y2V04:spine15:para0309', 'COTE:Y2V11:spine13:para0743']
  span: {valid_from: Y2V04, valid_until: null, closed_by: null, evidence_through: Y2V11}
- domain: Intimate or romantic
  permission: ABSTAIN_CHARACTER_SPECIFIC
  voice_permission: VOICE_ABSTAIN
  reason: She reports no experience and no attachment of this kind is established. She is a student and sexual content is excluded outright
  evidence: ['COTE:Y2V02:spine14:para0876']
  span: {valid_from: Y2V02, valid_until: null, closed_by: null, evidence_through: Y2V02}
- domain: Transfer to another setting
  permission: STRUCTURAL_ONLY
  voice_permission: VOICE_PARAPHRASE_ONLY
  reason: Creed and refusals may transfer; behaviour under family or work authority is unseen
  evidence: ['COTE:Y2V09.5:spine13:para0385', 'COTE:Y2V09.5:spine13:para0392']
  span: {valid_from: Y2V09.5, valid_until: null, closed_by: null, evidence_through: Y2V09.5}
abstention:
- question: Did she reach an ordinary life away from her family?
  missing_evidence: No report after the bench scene
  gate: null
  would_resolve: A later dated sighting
  evidence: ['COTE:Y2V12:spine14:para0016', 'COTE:Y2V12:spine14:para0021']
  span: {valid_from: Y2V12, valid_until: null, closed_by: null, evidence_through: Y2V12}
- question: How does she act when she loses something she values?
  missing_evidence: Every shown loss costs her little
  gate: null
  would_resolve: A scene with real loss
  evidence: ['COTE:Y2V09:spine17:para0264']
  span: {valid_from: Y2V09, valid_until: null, closed_by: null, evidence_through: Y2V09}
- question: Did she pass on the hint about the third-term exam by request, by choice or by chance?
  missing_evidence: Only a guess by Ayanokoji
  gate: null
  would_resolve: Her own or a staff statement
  evidence: ['COTE:Y2V09.5:spine13:para0414', 'COTE:Y2V09.5:spine13:para0417', 'COTE:Y2V09.5:spine13:para0421', 'COTE:Y2V09.5:spine15:para0153']
  span: {valid_from: Y2V09.5, valid_until: null, closed_by: null, evidence_through: Y2V09.5}
- question: Does she understand what her words did to Ichinose?
  missing_evidence: No reaction toward Ichinose is shown after the hearing explains it
  gate: null
  would_resolve: A meeting between them or her comment
  evidence: ['COTE:Y2V09:spine17:para0262', 'COTE:Y2V09:spine17:para0263']
  span: {valid_from: Y2V09, valid_until: null, closed_by: null, evidence_through: Y2V09}
- question: Is her fascination with Ayanokoji romantic?
  missing_evidence: Jokes and admiration only; no interior access
  gate: null
  would_resolve: Direct self-report
  evidence: ['COTE:Y2V04.5:spine12:para0115', 'COTE:Y2V04.5:spine12:para0118', 'COTE:Y2V09.5:spine13:para0262']
  span: {valid_from: Y2V04.5, valid_until: null, closed_by: null, evidence_through: Y2V09.5}
```

## Notes for use

Whimsy alone will produce a false Kiryuin. Each eccentric act shown has a reason she can state, and she usually states it. Unbroken nobility is equally false: she trampled a student to get an answer, and her wit toward Kiriyama is careless of his position.

R04 rests on a single affair and should be used only for close analogues. The voice permission is limited to register because the repository holds no dedicated voice profile for her.
