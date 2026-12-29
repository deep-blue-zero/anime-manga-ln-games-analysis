---
title: "Yamamura Miki: reconstruction model through Year 3 Volume 5"
series: "Classroom of the Elite / ようこそ実力至上主義の教室へ"
artifact_type: character_reconstruction_model
status: active_provisional
authority_state: accepted_at_boundary_Y3V05
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
character_id: COTE_CHAR_YAMAMURA_MIKI
source_boundary: Y3V05
model_version: '1.0'
basis_commit: 7e748fb0688baec7d2b4a1b2f84ee46babbae1cb
calibration: NOT_CALIBRATED_BEYOND_Y2SL
validation_status: "Reviewed against the source by a non-author; sealed probe results and limits in COTE_CHARACTER_VALIDATION_RECORD.md"
do_not_use_as_literary_evidence: true
created_at: '2026-12-22'
---

# Yamamura Miki: operational model

Yamamura Miki was the hidden informant of Sakayanagi Arisu, leader of Class A in Years 1 and 2, and now belongs to the same class under Ayanokōji Kiyotaka. The main selector is the form of the pressure on her: she tends to give way to insistence that looks like friendship, and has once flatly refused a crude order (Y2V08), though under open threat she freezes or apologises. The second is the state of her tie to Sakayanagi. Do not reset her to silence after her Year 2 and Year 3 expressions, and do not equate her growth with loudness.

```yaml
identity:
  character_id: COTE_CHAR_YAMAMURA_MIKI
  names:
    ja: 山村美紀
    romanized: Yamamura Miki
    aliases: [山村, 山村さん, 美紀ちゃん (Hashimoto only), '薄葉紙 (Morishita, unwelcome)']
  registry_entity_id: null
  monograph: "../../05 Character Monographs/COTE_CHAR_MONOGRAPH_YAMAMURA_MIKI_THROUGH_Y3V05.md"
source_boundary:
  admitted_through: Y3V05
  excluded: ['Y1FF and Y2SL guidebooks: not in the text set and not used', 'The self-mocking line quoted by Morishita in Y3V01 spine16: her invention']
  inspection_lanes: [TEXT]
  interior_access: One first-person passage (Y2V11 spine11); otherwise her speech and the narration of Ayanokōji Kiyotaka, with a third-person section in Y2V10 spine17
  analyst_exposure: All named scenes read, including the Y3V05 pool scene; project audit used for one illustration
envelope: {behavioral_breadth: narrow_diagnostic, temporal_continuity: robust, relationship_coverage: specific_deep, motive_access: direct, ordinary_life: present, stress: robust, written_voice: A_B, negative_constraints: strong}
states:
- id: S-Y1
  selector: '@Y1'
  polity: POLITY-SAKAYANAGI (Class A)
  role: UNKNOWN; one place on a mathematics team
  self_conception: By her account in Y2V11, already alone and telling herself it was a good point
  dominant_tensions: ['LIMITATION: no Year 1 scene']
  changes_from_prior: []
  span: {valid_from: Y1V01, valid_until: Y1V11.5, closed_by: Y2V01, evidence_through: Y2V11}
- id: S-Y2
  selector: '@Y2'
  polity: POLITY-SAKAYANAGI (Class A)
  role: Secret informant of Sakayanagi Arisu, by Y2V12 her friend
  self_conception: Without merit except for going unnoticed; from Y2V11 someone whose existence she wants acknowledged
  dominant_tensions: [Safety of not being known against the wish to matter, Hurt at being cut away against loyalty to the one who did it (from Y2V10)]
  changes_from_prior:
  - what: Tie to Sakayanagi shown to be already running
    change_cause: REVEALED_NOT_NEW
    evidence: ['COTE:Y2V04.5:spine13:para0317 to COTE:Y2V04.5:spine13:para0320']
  - what: Feels properly seen by three girls of her travel group and tries a joke
    change_cause: RELATIONSHIP
    evidence: ['COTE:Y2V08:spine16:para0088 to COTE:Y2V08:spine16:para0100']
  - what: Learns how quickly she could be discarded
    change_cause: KNOWLEDGE
    evidence: ['COTE:Y2V10:spine17:para0141 to COTE:Y2V10:spine17:para0146', 'COTE:Y2V11:spine18:para0122 to COTE:Y2V11:spine18:para0129']
  - what: Speaks of a private hurt to another person, with no earlier experience of doing so
    change_cause: DEVELOPMENT
    evidence: ['COTE:Y2V11:spine18:para0077 to COTE:Y2V11:spine18:para0078', 'COTE:Y2V11:spine18:para0110 to COTE:Y2V11:spine18:para0129']
  span: {valid_from: Y2V01, valid_until: Y2V12.5, closed_by: Y3V01, evidence_through: Y2V12.5}
- id: S-Y3V04
  selector: '@Y3V04'
  polity: POLITY-AYANOKOJI (Class C)
  role: Assigned to look into a classmate (Y3V02); guard (護衛) in the survival exam, one of the last alive (Y3V03)
  self_conception: From Y3V02 someone who wants to change and believes there may be something only she can do
  dominant_tensions: [Wish for confidence against seeking it through usefulness, Trust in Ayanokōji against a doubt she has noticed (Y3V03)]
  changes_from_prior:
  - what: Asks for change and for work on her own initiative
    change_cause: DEVELOPMENT
    evidence: ['COTE:Y3V02:spine16:para0144 to COTE:Y3V02:spine16:para0153']
  - what: Questions a leader about a decision
    change_cause: DEVELOPMENT
    evidence: ['COTE:Y3V03:spine17:para0461 to COTE:Y3V03:spine17:para0468']
  - what: Loses Sakayanagi, the main tie of Year 2
    change_cause: CONTEXT
    evidence: ['COTE:Y2V12.5:spine17:para0157 to COTE:Y2V12.5:spine17:para0159']
  span: {valid_from: Y3V01, valid_until: Y3V04, closed_by: Y3V05, evidence_through: Y3V03}
- id: S-Y3V05
  selector: '@Y3V05'
  polity: POLITY-AYANOKOJI (Class C)
  role: No exam role shown
  self_conception: UNKNOWN
  dominant_tensions: [Objects more openly; the objection is still overridden]
  changes_from_prior:
  - what: Answers back to Morishita where the narrator thinks she would once have shrunk
    change_cause: DEVELOPMENT
    evidence: ['COTE:Y3V05:spine12:para0276 to COTE:Y3V05:spine12:para0286']
  span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}
history:
- id: H01
  event: No real friends from kindergarten to high school
  occurred: before Y1V01
  disclosed: Y2V11
  known_to_character: knows
  evidence: ['COTE:Y2V11:spine11:para0002 to COTE:Y2V11:spine11:para0014']
  span: {valid_from: Y1V01, valid_until: null, closed_by: null, evidence_through: Y2V11}
- id: H02
  event: Works unseen for Sakayanagi
  occurred: begins at an undisclosed date before Y2V04.5
  disclosed: Y2V04.5 to reader; inferred by Ayanokōji and Kushida in Y2V08 (spine13 para0450 to para0457); Y2V09.5 to Ryūen and Katsuragi; Y2V10 to others
  known_to_character: knows
  evidence: ['COTE:Y2V04.5:spine13:para0317 to COTE:Y2V04.5:spine13:para0320', 'COTE:Y2V09.5:spine15:para0365 to COTE:Y2V09.5:spine15:para0384', 'COTE:Y2V10:spine16:para0642 to COTE:Y2V10:spine16:para0660']
  span: {valid_from: Y2V04.5, valid_until: null, closed_by: null, evidence_through: Y2V10}
- id: H03
  event: Found out by Ryūen; hides it, lies about it, then reports it
  occurred: Y2V09.5
  disclosed: Y2V09.5
  known_to_character: knows; Sakayanagi's reply is not shown
  evidence: ['COTE:Y2V09.5:spine15:para0321 to COTE:Y2V09.5:spine15:para0427', 'COTE:Y2V09.5:spine15:para0629 to COTE:Y2V09.5:spine15:para0657']
  span: {valid_from: Y2V09.5, valid_until: null, closed_by: null, evidence_through: Y2V09.5}
- id: H04
  event: Freezes in the expulsion lottery; Sakayanagi rules she must go; Kamuro forces a joint draw and loses
  occurred: Y2V10
  disclosed: Y2V10
  known_to_character: knows
  evidence: ['COTE:Y2V10:spine17:para0126 to COTE:Y2V10:spine17:para0171']
  span: {valid_from: Y2V10, valid_until: null, closed_by: null, evidence_through: Y2V10}
- id: H05
  event: Private talk with Sakayanagi, then friendship and farewell
  occurred: Y2V11 to Y2V12.5
  disclosed: content of the talk never disclosed
  known_to_character: knows
  evidence: ['COTE:Y2V11:spine19:para0234 to COTE:Y2V11:spine19:para0238', 'COTE:Y2V12:spine13:para0427', 'COTE:Y2V12.5:spine17:para0157 to COTE:Y2V12.5:spine17:para0159']
  span: {valid_from: Y2V11, valid_until: null, closed_by: null, evidence_through: Y2V12.5}
- id: H06
  event: Backs the transfer plan as Sakayanagi's parting advice
  occurred: Y2V12.5
  disclosed: 'Y2V12.5 (reader only: the attribution is false)'
  known_to_character: does not know it is false
  evidence: ['COTE:Y2V12.5:spine17:para0163 to COTE:Y2V12.5:spine17:para0199']
  span: {valid_from: Y2V12.5, valid_until: null, closed_by: null, evidence_through: Y2V12.5}
- id: H07
  event: Made to appear in a swimsuit as a forfeit she objected to
  occurred: Y3V05
  disclosed: Y3V05
  known_to_character: knows
  evidence: ['COTE:Y3V05:spine12:para0231 to COTE:Y3V05:spine12:para0313']
  span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}
motives:
- id: M01
  motive: That her existence weigh with someone
  protected_interest: Not being a thing that can be cut away at once
  basis: SELF_REPORT
  yields_to: [Fear of being refused a hearing]
  span: {valid_from: Y2V11, valid_until: null, closed_by: null, evidence_through: Y2V11}
  evidence: ['COTE:Y2V11:spine11:para0015', 'COTE:Y2V11:spine18:para0129', 'COTE:Y2V11:spine18:para0162 to COTE:Y2V11:spine18:para0169']
- id: M02
  motive: Keep her place by being useful
  protected_interest: Her one recognized talent
  basis: SELF_REPORT
  yields_to: ['Honesty, when a patient listener urges it']
  span: {valid_from: Y2V09.5, valid_until: null, closed_by: null, evidence_through: Y3V03}
  evidence: ['COTE:Y2V09.5:spine15:para0633 to COTE:Y2V09.5:spine15:para0640', 'COTE:Y3V02:spine16:para0151 to COTE:Y3V02:spine16:para0153', 'COTE:Y3V03:spine16:para0140 to COTE:Y3V03:spine16:para0145']
- id: M03
  motive: Sakayanagi should not lose
  protected_interest: Loyalty to the first person who valued her
  basis: SELF_REPORT
  yields_to: [UNKNOWN after the departure in Y2V12.5]
  span: {valid_from: Y2V11, valid_until: null, closed_by: null, evidence_through: Y2V12}
  evidence: ['COTE:Y2V11:spine18:para0164', 'COTE:Y2V12:spine13:para0445']
- id: M04
  motive: Become confident and able to laugh in front of others
  protected_interest: A self she could like
  basis: SELF_REPORT
  yields_to: [Panic at sudden exposure]
  span: {valid_from: Y3V02, valid_until: null, closed_by: null, evidence_through: Y3V02}
  evidence: ['COTE:Y3V02:spine16:para0146', 'COTE:Y2V08:spine14:para0255 to COTE:Y2V08:spine14:para0256']
- id: M05
  motive: Not to impose on or contaminate others
  protected_interest: Being tolerated
  basis: ENACTED
  yields_to: [A direct order she dislikes]
  span: {valid_from: Y2V08, valid_until: null, closed_by: null, evidence_through: Y2V11}
  evidence: ['COTE:Y2V08:spine14:para0211 to COTE:Y2V08:spine14:para0221', 'COTE:Y2V11:spine13:para0249 to COTE:Y2V11:spine13:para0250']
rules:
- id: R01
  revises: null
  trigger: A blunt demand on her body, privacy or loyalty
  appraisal: An order can simply be disliked; it asks for no friendship
  competing_priorities: [M05, avoiding trouble]
  winning_priority: Her own no
  response_family: [short flat refusal in a small voice, thin practical reason, refusal to promise silence]
  excludes: [angry argument, elaborate excuse, a promise she does not mean to keep]
  counterconditions: [Physical force follows, The speaker controls her place in the class, 'Several hostile people at once, or a threat to her survival: she freezes, nods or repeats an apology (COTE:Y2V08:spine14:para0547 to COTE:Y2V08:spine14:para0548, COTE:Y2V09.5:spine15:para0420 to COTE:Y2V09.5:spine15:para0430)']
  alternatives: [Reflex of cold and fear rather than judgment, Obedience to Sakayanagi only]
  characteristic_error: Gives a thin reason that force can brush aside
  relationship_scope: Ryūen Kakeru; wider scope unproven
  mode: ORDINARY_DOMINANT
  support_class: BOUNDED_EXTRAPOLATION
  maturity: OBSERVED
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ['Y2V08 hands', 'Y2V09.5 no promise to Ayanokōji (friendly talk, not a command; supporting only)']
  evidence: ['COTE:Y2V08:spine14:para0161 to COTE:Y2V08:spine14:para0171', 'COTE:Y2V09.5:spine15:para0624 to COTE:Y2V09.5:spine15:para0626']
  counterevidence: ['COTE:Y2V09.5:spine15:para0418 to COTE:Y2V09.5:spine15:para0428']
  disconfirmed_by: She meekly complies with a crude order when she had room to refuse
  span: {valid_from: Y2V08, valid_until: null, closed_by: null, evidence_through: Y2V09.5}
  tests: []
- id: R02
  revises: null
  trigger: Insistence offered as company or fun
  appraisal: Refusing would hurt or lose someone who wants her there
  competing_priorities: [M01, M05, her discomfort]
  winning_priority: Keeping the company
  response_family: [weak or broken-off no, going along, 'visible unease, later withdrawal']
  excludes: [walking out at the first push, public complaint, cheerful consent]
  counterconditions: ['A plain optional invitation, which she declines easily', 'She has an exit, as at the end of the pool scene', 'Y3V05 pool scene is not an instance of yielding: she refuses in words and resists, and is pulled out by the arm (COTE:Y3V05:spine12:para0241 to COTE:Y3V05:spine12:para0247); never write it as consent']
  alternatives: [She partly enjoys it, General inability to refuse anyone]
  characteristic_error: Treats a person who overrides her as a person she must not disappoint
  relationship_scope: Morishita above all; Shiina Hiyori; travel companions
  mode: MIXED
  support_class: STRONG_GENERALIZATION
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: [Y2V11 shopping basket, Y2V11 card game, Y2V12.5 insect watching]
  evidence: ['COTE:Y2V11:spine12:para0447 to COTE:Y2V11:spine12:para0466', 'COTE:Y2V11:spine16:para0534 to COTE:Y2V11:spine16:para0538', 'COTE:Y2V12.5:spine14:para0059 to COTE:Y2V12.5:spine14:para0060']
  counterevidence: ['COTE:Y2V08:spine14:para0060 to COTE:Y2V08:spine14:para0061', 'COTE:Y2V12.5:spine14:para0141', 'COTE:Y3V05:spine12:para0241 to COTE:Y3V05:spine12:para0271']
  disconfirmed_by: She stops Morishita with an unassisted refusal that is respected
  span: {valid_from: Y2V11, valid_until: null, closed_by: null, evidence_through: Y3V05}
  tests: []
- id: R03
  revises: null
  trigger: A failure that would show her as useless
  appraisal: Being found out means being discarded
  competing_priorities: [M02, honesty]
  winning_priority: Delay first, then confession
  response_family: [conceals or lies briefly, argues for waiting, confesses suddenly and removes her own retreat]
  excludes: [blaming another person, using the lie for profit, calm damage control]
  counterconditions: [No trusted listener is present, The leader already knows]
  alternatives: ['She obeys Ayanokōji''s advice, and no more', Guilt rather than fear leads]
  characteristic_error: Clings to an enemy's offer because it postpones the end
  relationship_scope: Sakayanagi; by extension a leader who employs her
  mode: ACUTE_STRESS
  support_class: BOUNDED_EXTRAPOLATION
  maturity: OBSERVED
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: [Y2V09.5]
  evidence: ['COTE:Y2V09.5:spine15:para0509 to COTE:Y2V09.5:spine15:para0512', 'COTE:Y2V09.5:spine15:para0629 to COTE:Y2V09.5:spine15:para0657']
  counterevidence: []
  disconfirmed_by: She hides a serious failure to the end despite an open invitation to tell
  span: {valid_from: Y2V09.5, valid_until: null, closed_by: null, evidence_through: Y2V09.5}
  tests: []
- id: R04
  revises: null
  trigger: Someone she values is in trouble or out of reach
  appraisal: She has no right to approach, but can watch
  competing_priorities: [M01, M03, fear of refusal]
  winning_priority: Watching over them
  response_family: [stays near unseen, collects what happens around them, waits to be approached, speaks only if a third person opens the way]
  excludes: [walking up uninvited, resentful sabotage, denouncing them to others]
  counterconditions: [An intermediary arranges the meeting, The person approaches first]
  alternatives: [Habit of surveillance, Anxiety about her own status only]
  characteristic_error: Mistakes silence from the other side for a verdict
  relationship_scope: Sakayanagi; perhaps Morishita
  mode: MIXED
  support_class: BOUNDED_EXTRAPOLATION
  maturity: OBSERVED
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: [Y2V11 after the lottery, 'Y3V01 glances at Morishita (impression of Ayanokōji; supporting only)']
  evidence: ['COTE:Y2V11:spine18:para0137 to COTE:Y2V11:spine18:para0165', 'COTE:Y3V01:spine16:para0303']
  counterevidence: ['COTE:Y3V02:spine16:para0014 to COTE:Y3V02:spine16:para0057']
  disconfirmed_by: She directly confronts a valued person without help or delay
  span: {valid_from: Y2V11, valid_until: null, closed_by: null, evidence_through: Y3V02}
  tests: []
- id: R05
  revises: null
  trigger: She doubts a decision by someone she depends on
  appraisal: The doubt is real and saying it is dangerous
  competing_priorities: [her judgment, M02, M05]
  winning_priority: A cushioned question, if invited
  response_family: [silence with a visible look, 'agreement first, then the point', apology and retreat, unresolved gloom]
  excludes: [accusation before others, claiming certainty, 'real relief at the answer (in words she agrees and apologises, while her face darkens)']
  counterconditions: [No one asks what she thinks, Exhaustion]
  alternatives: [Worry about survival rather than criticism, A wish to be reassured]
  characteristic_error: Withdraws a sound question by apologizing for it
  relationship_scope: Ayanokōji Kiyotaka
  mode: MIXED
  support_class: BOUNDED_EXTRAPOLATION
  maturity: OBSERVED
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: [Y3V03 late alliance]
  evidence: ['COTE:Y3V03:spine17:para0459 to COTE:Y3V03:spine17:para0468']
  counterevidence: ['COTE:Y2V12.5:spine17:para0163 to COTE:Y2V12.5:spine17:para0199']
  disconfirmed_by: She accepts a dubious explanation from him with evident relief
  span: {valid_from: Y3V03, valid_until: null, closed_by: null, evidence_through: Y3V03}
  tests: []
- id: R06
  revises: null
  trigger: At ease beside someone who treats her normally, watching or hiding together
  appraisal: For once her place at the edge is shared
  competing_priorities: [caution, curiosity]
  winning_priority: Curiosity and ease
  response_family: [practised control of the situation, dry teasing, persistent personal question]
  excludes: [stammering helplessness, strategic lecture]
  counterconditions: [A third person appears, She suddenly notices how close they are]
  alternatives: [Relief after danger, Information gathering]
  characteristic_error: Forgets herself, then flees when she notices
  relationship_scope: Ayanokōji; possible with others, untested
  mode: ORDINARY_DOMINANT
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: [Y2V08 last day, Y2V09.5 hiding place]
  evidence: ['COTE:Y2V08:spine16:para0084 to COTE:Y2V08:spine16:para0106', 'COTE:Y2V09.5:spine15:para0596 to COTE:Y2V09.5:spine15:para0623']
  counterevidence: ['COTE:Y2V08:spine16:para0095 to COTE:Y2V08:spine16:para0097']
  disconfirmed_by: Ease and privacy repeatedly produce only silence
  span: {valid_from: Y2V08, valid_until: null, closed_by: null, evidence_through: Y2V09.5}
  tests: []
knowledge:
- id: K01
  proposition: The farewell plan was Sakayanagi's advice
  state: believes
  route: told by Ayanokōji
  from: Ayanokōji Kiyotaka
  false_belief: true
  evidence: ['COTE:Y2V12.5:spine17:para0163 to COTE:Y2V12.5:spine17:para0173', 'COTE:Y2V12.5:spine17:para0199']
  span: {valid_from: Y2V12.5, valid_until: null, closed_by: null, evidence_through: Y2V12.5}
- id: K02
  proposition: Ayanokōji means to raise her into a more convenient instrument
  state: does not know
  route: narration only
  from: null
  false_belief: false
  evidence: ['COTE:Y3V01:spine16:para0298 to COTE:Y3V01:spine16:para0299']
  span: {valid_from: Y3V01, valid_until: null, closed_by: null, evidence_through: Y3V01}
- id: K03
  proposition: What Sakayanagi thought of her at the lottery
  state: asked to know; whether answered is not shown
  route: private meeting
  from: Sakayanagi Arisu
  false_belief: UNKNOWN
  evidence: ['COTE:Y2V11:spine18:para0162', 'COTE:Y2V11:spine19:para0234 to COTE:Y2V11:spine19:para0238']
  span: {valid_from: Y2V11, valid_until: null, closed_by: null, evidence_through: Y2V11}
- id: K04
  proposition: Morishita shielded her from the shot
  state: believes
  route: direct experience
  from: Morishita Ai
  false_belief: possibly; the narrator doubts it
  evidence: ['COTE:Y3V03:spine17:para0388 to COTE:Y3V03:spine17:para0398']
  span: {valid_from: Y3V03, valid_until: null, closed_by: null, evidence_through: Y3V03}
relationships:
- id: D01
  toward: COTE_CHAR_SAKAYANAGI_ARISU
  trust: Loyal through injury (Y2V10); repaired after the meeting (Y2V11)
  leverage_and_dependence: Employed and valued by her, nearly cut away in Y2V10
  disclosure: Hides the tie from others; in Y2V11 tells Ayanokōji the hurt before telling her
  refusal_capacity: Low during service
  modifies: [R03, R04]
  span: {valid_from: Y2V04.5, valid_until: null, closed_by: null, evidence_through: Y2V12.5}
  evidence: ['COTE:Y2V11:spine18:para0122 to COTE:Y2V11:spine18:para0165', 'COTE:Y2V12:spine13:para0427', 'COTE:Y2V12:spine13:para0445', 'COTE:Y2V12.5:spine17:para0157 to COTE:Y2V12.5:spine17:para0159']
- id: D02
  toward: COTE_CHAR_AYANOKOJI_KIYOTAKA
  trust: High, with an unspoken doubt since Y3V03
  leverage_and_dependence: Past help; from Y3V01 class leadership and assignments, and he plans her use
  disclosure: More than to anyone else shown
  refusal_capacity: 'Moderate: refuses a promise (Y2V09.5), questions a decision (Y3V03)'
  modifies: [R05, R06]
  span: {valid_from: Y2V08, valid_until: null, closed_by: null, evidence_through: Y3V03}
  evidence: ['COTE:Y2V08:spine14:para0207 to COTE:Y2V08:spine14:para0256', 'COTE:Y2V09.5:spine15:para0625', 'COTE:Y2V11:spine18:para0110 to COTE:Y2V11:spine18:para0165', 'COTE:Y3V02:spine16:para0144 to COTE:Y3V02:spine16:para0172', 'COTE:Y3V03:spine17:para0461 to COTE:Y3V03:spine17:para0468']
- id: D03
  toward: COTE_CHAR_MORISHITA_AI
  trust: Fond and wary; reads her kindly
  leverage_and_dependence: Morishita initiates and overrides; also opens doors for her
  disclosure: Low
  refusal_capacity: Present in words, weak in effect
  modifies: [R02]
  span: {valid_from: Y2V11, valid_until: null, closed_by: null, evidence_through: Y3V05}
  evidence: ['COTE:Y2V11:spine12:para0453 to COTE:Y2V11:spine12:para0466', 'COTE:Y2V12.5:spine14:para0190 to COTE:Y2V12.5:spine14:para0205', 'COTE:Y3V02:spine16:para0123 to COTE:Y3V02:spine16:para0145', 'COTE:Y3V03:spine17:para0388 to COTE:Y3V03:spine17:para0402', 'COTE:Y3V05:spine12:para0241 to COTE:Y3V05:spine12:para0313']
- id: D04
  toward: COTE_CHAR_KAMURO_MASUMI
  trust: UNKNOWN
  leverage_and_dependence: Survived because Kamuro forced the joint draw
  disclosure: None shown
  refusal_capacity: None in the moment
  modifies: []
  span: {valid_from: Y2V10, valid_until: null, closed_by: null, evidence_through: Y2V11}
  evidence: ['COTE:Y2V10:spine17:para0149 to COTE:Y2V10:spine17:para0171', 'COTE:Y2V11:spine18:para0129']
- id: D05
  toward: COTE_CHAR_HASHIMOTO_MASAYOSHI
  trust: Suspicion; long under her watch
  leverage_and_dependence: He knows and probes
  disclosure: Evades
  refusal_capacity: Leaves without a sound
  modifies: []
  span: {valid_from: Y2V11, valid_until: null, closed_by: null, evidence_through: Y3V02}
  evidence: ['COTE:Y2V11:spine12:para0431 to COTE:Y2V11:spine12:para0446', 'COTE:Y2V12:spine20:para0137 to COTE:Y2V12:spine20:para0140', 'COTE:Y3V02:spine16:para0199 to COTE:Y3V02:spine16:para0208']
- id: D06
  toward: COTE_CHAR_RYUEN_KAKERU
  trust: Fear, yet can refuse him
  leverage_and_dependence: From Y2V09.5 he could expose her and offered silence
  disclosure: Denies poorly
  refusal_capacity: Verbal refusal, overridden by force
  modifies: [R01]
  span: {valid_from: Y2V08, valid_until: null, closed_by: null, evidence_through: Y2V09.5}
  evidence: ['COTE:Y2V08:spine14:para0161 to COTE:Y2V08:spine14:para0171', 'COTE:Y2V09.5:spine15:para0365 to COTE:Y2V09.5:spine15:para0428']
ordinary_life:
- id: P01
  item: Sitting beside vending machines for the hum
  category: EXPLICIT_PREFERENCE
  audience_and_constraint: Alone; calms her
  occurrences: [Y2V09.5, Y2V11, Y2V12]
  evidence: ['COTE:Y2V09.5:spine15:para0490 to COTE:Y2V09.5:spine15:para0495', 'COTE:Y2V11:spine18:para0062 to COTE:Y2V11:spine18:para0065', 'COTE:Y2V12:spine13:para0427 to COTE:Y2V12:spine13:para0429']
  span: {valid_from: Y2V09.5, valid_until: null, closed_by: null, evidence_through: Y2V12}
- id: P02
  item: Says she uses the convenience store once or twice a week, unnoticed
  category: SITUATIONAL_CHOICE
  audience_and_constraint: Her own statement, while shadowing Hashimoto
  occurrences: [Y2V11]
  evidence: ['COTE:Y2V11:spine12:para0437']
  span: {valid_from: Y2V11, valid_until: null, closed_by: null, evidence_through: Y2V11}
- id: P03
  item: Watching others play in snow; would have liked to hit someone when made to join
  category: SITUATIONAL_CHOICE
  audience_and_constraint: Entered in the fight without being asked
  occurrences: [Y2V08]
  evidence: ['COTE:Y2V08:spine16:para0084 to COTE:Y2V08:spine16:para0086', 'COTE:Y2V08:spine16:para0236 to COTE:Y2V08:spine16:para0240']
  span: {valid_from: Y2V08, valid_until: null, closed_by: null, evidence_through: Y2V08}
- id: P04
  item: Half an hour of insect watching
  category: ACCOMMODATION
  audience_and_constraint: Kept company with Morishita, sighing
  occurrences: [Y2V12.5]
  evidence: ['COTE:Y2V12.5:spine14:para0059 to COTE:Y2V12.5:spine14:para0060']
  span: {valid_from: Y2V12.5, valid_until: null, closed_by: null, evidence_through: Y2V12.5}
- id: P05
  item: Swimsuit forfeit at the pool
  category: IMPOSED_CONDUCT
  audience_and_constraint: Not evidence of taste, consent or display
  occurrences: [Y3V05]
  evidence: ['COTE:Y3V05:spine12:para0250 to COTE:Y3V05:spine12:para0256']
  span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}
- id: P06
  item: Favourite food, music, reading, family, plans after school
  category: UNKNOWN
  audience_and_constraint: Never shown
  occurrences: []
  evidence: []
  span: {valid_from: Y2V04.5, valid_until: null, closed_by: null, evidence_through: Y3V05}
written_speech:
- id: V01
  recipient_or_mode: Classmates and acquaintances
  self_reference: 私
  address: Surname with さん or くん
  register: です／ます; false starts; key word after a pause; すみません as entry and exit
  under_stress: Repeated syllables, unfinished sentences, then flight
  would_be_wrong: [given names for others, sarcastic monologue, stammering in every line, loud self-assertion as proof of growth]
  voice_coverage: A_B
  voice_permission: VOICE_REALIZATION_BOUNDED
  evidence: ['COTE:Y2V08:spine14:para0211 to COTE:Y2V08:spine14:para0221', 'COTE:Y2V11:spine13:para0255 to COTE:Y2V11:spine13:para0267', 'COTE:Y3V02:spine16:para0099 to COTE:Y3V02:spine16:para0118', 'COTE:Y3V03:spine17:para0462 to COTE:Y3V03:spine17:para0464']
  span: {valid_from: Y2V08, valid_until: null, closed_by: null, evidence_through: Y3V03}
- id: V02
  recipient_or_mode: Ayanokōji when at ease
  self_reference: 私
  address: 綾小路くん
  register: Even, short, dry; questions that return to the point
  under_stress: Notices herself and withdraws
  would_be_wrong: [flirtation, strategic jargon]
  voice_coverage: A_B
  voice_permission: VOICE_REALIZATION_BOUNDED
  evidence: ['COTE:Y2V08:spine16:para0084 to COTE:Y2V08:spine16:para0114', 'COTE:Y2V09.5:spine15:para0598 to COTE:Y2V09.5:spine15:para0625']
  span: {valid_from: Y2V08, valid_until: null, closed_by: null, evidence_through: Y2V09.5}
- id: V03
  recipient_or_mode: Interior
  self_reference: 私
  address: none
  register: Plain, unhesitating short declaratives with repetition and self-correction
  under_stress: Admits not knowing the feeling
  would_be_wrong: [stammer inside her head, self-pitying ornament]
  voice_coverage: A_B
  voice_permission: VOICE_REGISTER_ONLY
  evidence: ['COTE:Y2V11:spine11:para0002 to COTE:Y2V11:spine11:para0022']
  span: {valid_from: Y2V11, valid_until: null, closed_by: null, evidence_through: Y2V11}
abilities:
- id: A01
  capacity: Following and filming unnoticed
  demonstrated: true
  limits: Has been detected (Y2V09.5); lies badly under direct accusation, though one quiet lie to Ayanokōji passed; hears less than she sees
  willingness: For Sakayanagi; for Ayanokōji after asking whom it serves (Y2V12); by request in Year 3 (Y3V02)
  evidence: ['COTE:Y2V04.5:spine13:para0317 to COTE:Y2V04.5:spine13:para0320', 'COTE:Y2V12:spine13:para0445 to COTE:Y2V12:spine13:para0459', 'COTE:Y2V11:spine18:para0140 to COTE:Y2V11:spine18:para0152', 'COTE:Y2V09.5:spine15:para0321 to COTE:Y2V09.5:spine15:para0329', 'COTE:Y2V09.5:spine15:para0369 to COTE:Y2V09.5:spine15:para0370']
  span: {valid_from: Y2V04.5, valid_until: null, closed_by: null, evidence_through: Y3V02}
- id: A02
  capacity: Schoolwork
  demonstrated: true
  limits: Reported by rating and narrator; no scene of study
  willingness: Serves when chosen
  evidence: ['COTE:Y2V08:spine13:para0438', 'COTE:Y1V11:spine18:para0380']
  span: {valid_from: Y1V11, valid_until: null, closed_by: null, evidence_through: Y2V08}
- id: A03
  capacity: Physical contest
  demonstrated: false
  limits: Low ability; throws badly; outlasts by not being found (Y3V03)
  willingness: Reluctant
  evidence: ['COTE:Y2V08:spine13:para0438', 'COTE:Y2V08:spine16:para0236 to COTE:Y2V08:spine16:para0240', 'COTE:Y3V03:spine21:para0014 to COTE:Y3V03:spine21:para0024']
  span: {valid_from: Y2V08, valid_until: null, closed_by: null, evidence_through: Y3V03}
- id: A04
  capacity: Drawing strategy from what she observes
  demonstrated: false
  limits: Offers perceptions and raw material; no plan of hers is shown
  willingness: UNKNOWN
  evidence: ['COTE:Y2V12:spine13:para0452', 'COTE:Y2V12.5:spine14:para0207']
  span: {valid_from: Y2V12, valid_until: null, closed_by: null, evidence_through: Y2V12.5}
stress:
- load: Even chance of expulsion
  observed_change: Frozen legs, broken speech, only nodding
  recovery: None by herself; Kamuro moves her
  singular: true
  evidence: ['COTE:Y2V10:spine17:para0128 to COTE:Y2V10:spine17:para0160']
  span: {valid_from: Y2V10, valid_until: null, closed_by: null, evidence_through: Y2V10}
- load: Being discarded by Sakayanagi, unspoken for weeks
  observed_change: Darker, absent, slips out at night, the usual hum no longer works
  recovery: Tells Ayanokōji; meeting; friendship
  singular: true
  evidence: ['COTE:Y2V11:spine16:para0530 to COTE:Y2V11:spine16:para0533', 'COTE:Y2V11:spine18:para0064 to COTE:Y2V11:spine18:para0070', 'COTE:Y2V12:spine13:para0427']
  span: {valid_from: Y2V10, valid_until: null, closed_by: null, evidence_through: Y2V12}
- load: Enforced bodily exposure
  observed_change: Hides, pleads, covers herself, raises her voice, shuts her eyes
  recovery: Leaves at once when released; aftermath not shown
  singular: true
  evidence: ['COTE:Y3V05:spine12:para0231 to COTE:Y3V05:spine12:para0313']
  span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}
negative_constraints:
- id: N01
  unlikely: Publicly accuses someone who has hurt her
  basis: REPEATED_CHOICE_AGAINST
  scope: Sakayanagi after the lottery; not Morishita, at whom she protests aloud in Y3V05
  evidence: ['COTE:Y2V11:spine18:para0129', 'COTE:Y2V11:spine18:para0135 to COTE:Y2V11:spine18:para0139']
  span: {valid_from: Y2V10, valid_until: null, closed_by: null, evidence_through: Y3V05}
- id: N02
  unlikely: Gives information without wondering whom it may harm, when Sakayanagi is concerned
  basis: REPEATED_CHOICE_AGAINST
  scope: While Sakayanagi was at school
  evidence: ['COTE:Y2V12:spine13:para0438 to COTE:Y2V12:spine13:para0447', 'COTE:Y2V09.5:spine15:para0624 to COTE:Y2V09.5:spine15:para0625']
  span: {valid_from: Y2V09.5, valid_until: Y2V12.5, closed_by: Y2V12.5, evidence_through: Y2V12}
- id: N03
  unlikely: Seeks out boys for company
  basis: AVERSION
  scope: Year 2 statement and reflex
  evidence: ['COTE:Y2V08:spine16:para0138 to COTE:Y2V08:spine16:para0139', 'COTE:Y2V08:spine13:para0887 to COTE:Y2V08:spine13:para0889']
  span: {valid_from: Y2V08, valid_until: null, closed_by: null, evidence_through: Y2V08}
- id: N04
  unlikely: Willingly displays herself for attention
  basis: REFUSAL
  scope: Explicit and repeated at the pool
  evidence: ['COTE:Y3V05:spine12:para0244', 'COTE:Y3V05:spine12:para0251 to COTE:Y3V05:spine12:para0256', 'COTE:Y3V05:spine12:para0290']
  span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}
counterexamples:
- id: X01
  against: R02
  conduct: Declines the snowman, the girls' gathering, the card game twice and pet shrimp
  resolution: These were optional invitations without pressure; the rule needs insistence
  evidence: ['COTE:Y2V08:spine14:para0060 to COTE:Y2V08:spine14:para0061', 'COTE:Y2V08:spine13:para0838 to COTE:Y2V08:spine13:para0839', 'COTE:Y2V11:spine16:para0467 to COTE:Y2V11:spine16:para0471', 'COTE:Y2V11:spine16:para0530']
  span: {valid_from: Y2V08, valid_until: null, closed_by: null, evidence_through: Y2V12.5}
- id: X02
  against: R04
  conduct: Arranges the Year 3 meeting with Ayanokōji and speaks for herself
  resolution: He is not in trouble, and Morishita carries the message; still a real increase in initiative
  evidence: ['COTE:Y3V02:spine16:para0014 to COTE:Y3V02:spine16:para0057', 'COTE:Y3V02:spine16:para0144 to COTE:Y3V02:spine16:para0153']
  span: {valid_from: Y3V02, valid_until: null, closed_by: null, evidence_through: Y3V02}
- id: X03
  against: R01
  conduct: Accepts Ryūen's offer of silence for a time
  resolution: It was bait and not a demand, and touched her survival
  evidence: ['COTE:Y2V09.5:spine15:para0423 to COTE:Y2V09.5:spine15:para0428', 'COTE:Y2V09.5:spine15:para0638 to COTE:Y2V09.5:spine15:para0642']
  span: {valid_from: Y2V09.5, valid_until: null, closed_by: null, evidence_through: Y2V09.5}
scenario_permissions:
- domain: canonical encounter
  permission: CONTEXT_ANCHORED
  voice_permission: VOICE_REALIZATION_BOUNDED
  reason: Named partners and dated states only; fix whether Sakayanagi is present, estranged, reconciled or gone
  span: {valid_from: Y2V08, valid_until: null, closed_by: null, evidence_through: Y3V05}
- domain: ordinary social
  permission: CONTEXT_ANCHORED
  voice_permission: VOICE_REALIZATION_BOUNDED
  reason: Small groups, shops, vending machines and trips are evidenced; tastes mostly are not
  span: {valid_from: Y2V08, valid_until: null, closed_by: null, evidence_through: Y3V05}
- domain: high-stakes strategy
  permission: STRUCTURAL_ONLY
  voice_permission: VOICE_PARAPHRASE_ONLY
  reason: She gathers and asks; do not turn observation into a planner
  span: {valid_from: Y2V04.5, valid_until: null, closed_by: null, evidence_through: Y3V03}
- domain: intimate or romantic
  permission: ABSTAIN_CHARACTER_SPECIFIC
  voice_permission: VOICE_ABSTAIN
  reason: Nothing depicted; the pool scene is non-consensual exposure, not material for one; no sexual scenarios
  span: {valid_from: Y2V04.5, valid_until: null, closed_by: null, evidence_through: Y3V05}
- domain: cross-setting transfer
  permission: STRUCTURAL_ONLY
  voice_permission: VOICE_REGISTER_ONLY
  reason: The contrast between crude orders and friendly pressure may travel, without borrowed plot
  span: {valid_from: Y2V08, valid_until: null, closed_by: null, evidence_through: Y3V05}
abstention:
- question: What did she and Sakayanagi say at the camp?
  missing_evidence: The narration leaves before they speak
  gate: null
  would_resolve: Either woman's later account
  evidence: ['COTE:Y2V11:spine19:para0234 to COTE:Y2V11:spine19:para0238']
  span: {valid_from: Y2V11, valid_until: null, closed_by: null, evidence_through: Y2V12.5}
- question: What does she feel about Kamuro's expulsion in her place?
  missing_evidence: Only a comparison of worth
  gate: null
  would_resolve: A scene addressing the debt
  evidence: ['COTE:Y2V11:spine18:para0129']
  span: {valid_from: Y2V10, valid_until: null, closed_by: null, evidence_through: Y3V05}
- question: How would she react to learning that the farewell advice was false?
  missing_evidence: She has not learned it
  gate: null
  would_resolve: Disclosure by Ayanokōji, Morishita or Sakayanagi
  evidence: ['COTE:Y2V12.5:spine17:para0173']
  span: {valid_from: Y2V12.5, valid_until: null, closed_by: null, evidence_through: Y3V05}
- question: What did she find about Shiraishi Asuka?
  missing_evidence: No report shown
  gate: null
  would_resolve: A Year 3 scene returning to the assignment
  evidence: ['COTE:Y3V02:spine16:para0157 to COTE:Y3V02:spine16:para0172']
  span: {valid_from: Y3V02, valid_until: null, closed_by: null, evidence_through: Y3V05}
- question: Does she forgive, resent or excuse Morishita after the pool?
  missing_evidence: She leaves and is not seen again
  gate: null
  would_resolve: A later meeting of the two
  evidence: ['COTE:Y3V05:spine12:para0312 to COTE:Y3V05:spine12:para0326']
  span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}
- question: Why did friendlessness begin; what is her family like?
  missing_evidence: Only the bare fact
  gate: null
  would_resolve: Disclosure of childhood
  evidence: ['COTE:Y2V11:spine11:para0002 to COTE:Y2V11:spine11:para0011']
  span: {valid_from: Y1V01, valid_until: null, closed_by: null, evidence_through: Y2V11}
```

Use notes. Choose the state first, since hurt, loyalty and freedom to speak differ before the lottery, after it, after the reconciliation and after the departure. Her objections count as refusals even where a scene is played for comedy or they are ignored. The Year 2 protocol's `CONTEXT_ANCHORED` permission and A/B voice are kept.
