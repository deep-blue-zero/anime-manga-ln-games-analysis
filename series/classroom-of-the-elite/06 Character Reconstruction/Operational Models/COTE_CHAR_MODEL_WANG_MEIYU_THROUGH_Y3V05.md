---
title: "Wang Mei-Yu: reconstruction model through Year 3 Volume 5"
series: "Classroom of the Elite / ようこそ実力至上主義の教室へ"
artifact_type: character_reconstruction_model
status: active_provisional
authority_state: accepted_at_boundary_Y3V05
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
character_id: COTE_CHAR_WANG_MEIYU
source_boundary: Y3V05
model_version: '1.0'
basis_commit: 7e748fb0688baec7d2b4a1b2f84ee46babbae1cb
calibration: NOT_CALIBRATED_BEYOND_Y2SL
validation_status: "Reviewed against the source by a non-author; sealed probe results and limits in COTE_CHARACTER_VALIDATION_RECORD.md"
do_not_use_as_literary_evidence: true
created_at: '2026-12-22'
---

# Wang Mei-Yu: operational model

Wang Mei-Yu, called Mii-chan, is a top student in the class led by Horikita Suzune. The main selector is where the pressure comes from. She goes towards a person who suffers, at real cost to herself. She falters before an aggressor from her own circle who might turn on her next. A second constant is that kindness received becomes a debt. Neither her nationality nor her love for Hirata Yōsuke should be used as a general explanation of what she does.

```yaml
identity:
  character_id: COTE_CHAR_WANG_MEIYU
  names:
    ja: 王美雨
    romanized: Wang Mei-Yu
    aliases: [みーちゃん, 王さん, ワンガール (Kōenji only)]
  registry_entity_id: null
  monograph: "../../05 Character Monographs/COTE_CHAR_MONOGRAPH_WANG_MEIYU_THROUGH_Y3V05.md"
source_boundary:
  admitted_through: Y3V05
  excluded: ['Y1FF and Y2SL guidebooks: not in the text set and not used', 'Hearsay that she came to Japan in elementary school (Y1V08), contradicted by her own account (Y1V09)']
  inspection_lanes: [TEXT]
  interior_access: One first-person section (Y2V06 spine14); otherwise her speech and the narration of Ayanokōji Kiyotaka; Horikita Suzune narrates Y3V05 spine13; third-person passages in Y3V04
  analyst_exposure: All substantial named scenes read, including Y3V05 spine13; project audit used for one illustration
envelope: {behavioral_breadth: narrow_diagnostic, temporal_continuity: robust, relationship_coverage: specific_deep, motive_access: direct, ordinary_life: present, stress: robust, written_voice: A_B, negative_constraints: strong}
states:
- id: S-Y1
  selector: '@Y1'
  polity: POLITY-HORIKITA (then Class D and C)
  role: Top student; in Y1V11 the last to keep approaching Hirata Yōsuke
  self_conception: Clumsy, inexperienced, not someone Hirata could choose
  dominant_tensions: [Fear of being disliked against the duty to go to someone in pain]
  changes_from_prior:
  - what: Defies Horikita before the class to follow Hirata; she had already cried out for him in Y1V10, so growth and occasion cannot be separated
    change_cause: CONTEXT
    evidence: ['COTE:Y1V10:spine18:para0058 to COTE:Y1V10:spine18:para0061', 'COTE:Y1V11:spine15:para0435 to COTE:Y1V11:spine15:para0449']
  span: {valid_from: Y1V08, valid_until: Y1V11.5, closed_by: Y1V11.5, evidence_through: Y1V11.5}
- id: S-Y2
  selector: '@Y2'
  polity: POLITY-HORIKITA
  role: Teacher of weaker classmates; planner (Y2V05) and server (Y2V07) in the maid café
  self_conception: Poor at smiling; from Y2V06 at fault for thinking of herself first
  dominant_tensions: [Shame against the wish to come back (Y2V06), Debt against dread of knowing the creditor (Y2V06 to Y2V10)]
  changes_from_prior:
  - what: Her love is made public and she stays away for five school days
    change_cause: CONTEXT
    evidence: ['COTE:Y2V05:spine17:para0715 to COTE:Y2V05:spine17:para0720', 'COTE:Y2V06:spine14:para0631 to COTE:Y2V06:spine14:para0658']
  - what: Returns after admitting she had looked away from Hirata's distress
    change_cause: DEVELOPMENT
    evidence: ['COTE:Y2V06:spine14:para0821 to COTE:Y2V06:spine14:para0841', 'COTE:Y2V06:spine14:para0974 to COTE:Y2V06:spine14:para0984']
  - what: Competitive schooling in China and loneliness at entrance
    change_cause: REVEALED_NOT_NEW
    evidence: ['COTE:Y2V06:spine14:para0637 to COTE:Y2V06:spine14:para0645']
  span: {valid_from: Y2V01, valid_until: Y2V12.5, closed_by: Y2V12.5, evidence_through: Y2V12.5}
- id: S-Y3V04
  selector: '@Y3V04'
  polity: POLITY-HORIKITA (Class A)
  role: In Y3V04 member of the four-person team dominated by Shinohara Satsuki
  self_conception: In Y3V04 will not become as unpleasant as someone who hurt her; afraid of being next
  dominant_tensions: [Concern for Kushida against fear of Shinohara (Y3V04), Loyalty to her class against appeal to a rival leader (Y3V04)]
  changes_from_prior:
  - what: Acts for a person she does not like and was hurt by
    change_cause: DEVELOPMENT
    evidence: ['COTE:Y3V04:spine16:para0024 to COTE:Y3V04:spine16:para0058']
  span: {valid_from: Y3V01, valid_until: Y3V04, closed_by: Y3V04, evidence_through: Y3V04}
- id: S-Y3V05
  selector: '@Y3V05'
  polity: POLITY-HORIKITA (Class A)
  role: Grieving classmate who asks how the class can live together afterwards
  self_conception: Was weak; might still be able to do something
  dominant_tensions: [Wish for repair against knowledge that an expulsion cannot be undone]
  changes_from_prior:
  - what: Names her fear of becoming a target as the reason she did not stop Shinohara
    change_cause: DEVELOPMENT
    evidence: ['COTE:Y3V05:spine13:para0255 to COTE:Y3V05:spine13:para0257']
  - what: Asks to think about the class together with Horikita
    change_cause: RELATIONSHIP
    evidence: ['COTE:Y3V05:spine13:para0366 to COTE:Y3V05:spine13:para0390']
  span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}
history:
- id: H01
  event: Moves to Japan with her family for her father's work, on entering middle school
  occurred: before Y1V01
  disclosed: Y1V09 (own account)
  known_to_character: knows
  evidence: ['COTE:Y1V09:spine13:para0113 to COTE:Y1V09:spine13:para0119']
  span: {valid_from: Y1V01, valid_until: null, closed_by: null, evidence_through: Y1V09}
- id: H02
  event: Pursues the withdrawn Hirata, is insulted and twice thrown off; he later apologizes
  occurred: Y1V11
  disclosed: Y1V11
  known_to_character: knows; does not know Ayanokōji expected her kindness to hasten the collapse
  evidence: ['COTE:Y1V11:spine15:para0341 to COTE:Y1V11:spine15:para0353', 'COTE:Y1V11:spine15:para0518 to COTE:Y1V11:spine15:para0528', 'COTE:Y1V11:spine17:para0032 to COTE:Y1V11:spine17:para0100', 'COTE:Y1V11:spine17:para0381 to COTE:Y1V11:spine17:para0388']
  span: {valid_from: Y1V11, valid_until: null, closed_by: null, evidence_through: Y1V11}
- id: H03
  event: Presses the button in favour of expulsion to end the vote; her love is exposed by Kushida
  occurred: Y2V05
  disclosed: Y2V05; the button and its motive in Y2V06
  known_to_character: knows
  evidence: ['COTE:Y2V05:spine17:para0715 to COTE:Y2V05:spine17:para0720', 'COTE:Y2V06:spine14:para0656 to COTE:Y2V06:spine14:para0657']
  span: {valid_from: Y2V05, valid_until: null, closed_by: null, evidence_through: Y2V06}
- id: H04
  event: Learns who fed her during her absence; Kōenji refuses thanks and money
  occurred: food in Y2V06; meeting in Y2V10
  disclosed: Y2V10
  known_to_character: knows the donor; not what she once did for him
  evidence: ['COTE:Y2V10:spine13:para0418 to COTE:Y2V10:spine13:para0457']
  span: {valid_from: Y2V06, valid_until: null, closed_by: null, evidence_through: Y2V10}
- id: H05
  event: Her friend Maezono is expelled by Ayanokōji's choice, which he explains as the way to win an exam and by her leak of the class plan to Hashimoto; Wang shyly admits she knew the two were dating (COTE:Y2V12.5:spine12:para0127 to COTE:Y2V12.5:spine12:para0144)
  occurred: Y2V12
  disclosed: Y2V12.5
  known_to_character: knows, including his role, which he explains to the class (Y2V12.5 spine12 para0065 to para0132)
  evidence: ['COTE:Y2V12.5:spine12:para0033 to COTE:Y2V12.5:spine12:para0035', 'COTE:Y2V12.5:spine15:para0006 to COTE:Y2V12.5:spine15:para0009']
  span: {valid_from: Y2V12.5, valid_until: null, closed_by: null, evidence_through: Y2V12.5}
- id: H06
  event: Tells Ayanokōji of the withheld tokens; keeps watch while Kushida is humiliated
  occurred: Y3V04
  disclosed: Y3V04
  known_to_character: knows her part; not shown learning that Kushida was accused of the leak
  evidence: ['COTE:Y3V04:spine16:para0024 to COTE:Y3V04:spine16:para0071', 'COTE:Y3V04:spine17:para0079 to COTE:Y3V04:spine17:para0121', 'COTE:Y3V04:spine17:para0161 to COTE:Y3V04:spine17:para0169', 'COTE:Y3V04:spine17:para0249 to COTE:Y3V04:spine17:para0252']
  span: {valid_from: Y3V04, valid_until: null, closed_by: null, evidence_through: Y3V04}
- id: H07
  event: Shinohara is expelled in an exam Ayanokōji steered; Wang grieves and speaks with Horikita
  occurred: Y3V04 to Y3V05
  disclosed: Y3V05
  known_to_character: knows that he was behind it; extent of her knowledge not shown
  evidence: ['COTE:Y3V05:spine13:para0243 to COTE:Y3V05:spine13:para0293', 'COTE:Y3V05:spine13:para0309 to COTE:Y3V05:spine13:para0391']
  span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}
motives:
- id: M01
  motive: Not leave a suffering person alone
  protected_interest: A community in which people answer one another
  basis: SELF_REPORT
  yields_to: [Fear of an aggressor inside her own circle (from Y3V04)]
  span: {valid_from: Y1V11, valid_until: null, closed_by: null, evidence_through: Y3V05}
  evidence: ['COTE:Y1V11:spine15:para0444 to COTE:Y1V11:spine15:para0448', 'COTE:Y1V11:spine15:para0508 to COTE:Y1V11:spine15:para0515']
- id: M02
  motive: Be near Hirata Yōsuke
  protected_interest: A love she did not expect to be returned
  basis: SELF_REPORT
  yields_to: [Not burdening him]
  span: {valid_from: Y1V01, valid_until: null, closed_by: null, evidence_through: Y2V06}
  evidence: ['COTE:Y1V09:spine13:para0096 to COTE:Y1V09:spine13:para0109', 'COTE:Y2V06:spine14:para0643 to COTE:Y2V06:spine14:para0648']
- id: M03
  motive: Repay what she has received
  protected_interest: A clear conscience
  basis: SELF_REPORT
  yields_to: ['Panic, for days']
  span: {valid_from: Y2V06, valid_until: null, closed_by: null, evidence_through: Y2V10}
  evidence: ['COTE:Y2V10:spine13:para0072', 'COTE:Y2V10:spine13:para0224 to COTE:Y2V10:spine13:para0226', 'COTE:Y2V10:spine13:para0335', 'COTE:Y2V10:spine13:para0454']
- id: M04
  motive: Not become cruel because someone was cruel
  protected_interest: The kind of person she is
  basis: SELF_REPORT
  yields_to: []
  span: {valid_from: Y3V04, valid_until: null, closed_by: null, evidence_through: Y3V04}
  evidence: ['COTE:Y3V04:spine16:para0053']
- id: M05
  motive: Not be singled out
  protected_interest: Safety and privacy
  basis: SELF_REPORT
  yields_to: [Open injustice in front of her (Y3V04), Shame at her own weakness]
  span: {valid_from: Y2V05, valid_until: null, closed_by: null, evidence_through: Y3V05}
  evidence: ['COTE:Y2V06:spine14:para0650 to COTE:Y2V06:spine14:para0654', 'COTE:Y3V05:spine13:para0257']
- id: M06
  motive: A class that can laugh together again
  protected_interest: Ordinary life with classmates
  basis: SELF_REPORT
  yields_to: []
  span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}
  evidence: ['COTE:Y3V05:spine13:para0341 to COTE:Y3V05:spine13:para0350']
rules:
- id: R01
  revises: null
  trigger: Someone she cares about is visibly suffering, most clearly when others advise leaving him or her alone
  appraisal: The bad time is the very time help is owed
  competing_priorities: [M01, M02, fear of being disliked]
  winning_priority: Going to the person
  response_family: ['small ordinary approaches, repeated', 'hesitates, then goes', holds on when told to let go, returns next day with a forced smile]
  excludes: [accepting "give it time", clever persuasion, answering insult with insult]
  counterconditions: [The person is not close to her (Yamauchi), She is herself in hiding]
  alternatives: [Love for Hirata alone, Inability to read rejection]
  characteristic_error: Offers faith where the other needs his guilt addressed
  relationship_scope: Hirata; briefly Kushida in tears; an unproven general scope
  mode: MIXED
  support_class: STRONG_GENERALIZATION
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: [Y1V11 repeated approaches, Y2V05 weeping Kushida]
  evidence: ['COTE:Y1V11:spine15:para0312 to COTE:Y1V11:spine15:para0315', 'COTE:Y1V11:spine15:para0435 to COTE:Y1V11:spine15:para0449', 'COTE:Y1V11:spine17:para0032 to COTE:Y1V11:spine17:para0100', 'COTE:Y2V05:spine17:para0263 to COTE:Y2V05:spine17:para0269']
  counterevidence: ['COTE:Y1V11:spine15:para0319 to COTE:Y1V11:spine15:para0325', 'COTE:Y1V11:spine15:para0388 to COTE:Y1V11:spine15:para0392', 'COTE:Y3V04:spine17:para0252']
  disconfirmed_by: She readily leaves a close person in visible collapse because others say to
  span: {valid_from: Y1V11, valid_until: null, closed_by: null, evidence_through: Y3V04}
  tests: []
- id: R02
  revises: null
  trigger: A kindness she cannot return
  appraisal: A debt becomes real once the giver has a name
  competing_priorities: [M03, embarrassment]
  winning_priority: Repayment after a delay
  response_family: [records it, 'flees at the decisive moment, then asks for company', overspends, presses for some form of payment]
  excludes: [treating it as luck, thanking casually and forgetting]
  counterconditions: [The giver refuses finally, The giver stays unknown]
  alternatives: [Good manners from home, Fear of a hidden motive]
  characteristic_error: Cannot accept that the account may already be even
  relationship_scope: classmates who have helped her (Kōenji Rokusuke, Ayanokōji Kiyotaka); wider scope unproven
  mode: ORDINARY_DOMINANT
  support_class: STRONG_GENERALIZATION
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: [Y2V06 to Y2V10 one debt to Kōenji, Y2V10 offer of separate thanks to Ayanokōji (para0255 to para0257)]
  evidence: ['COTE:Y2V06:spine14:para0771 to COTE:Y2V06:spine14:para0775', 'COTE:Y2V10:spine13:para0255 to COTE:Y2V10:spine13:para0257', 'COTE:Y2V10:spine13:para0034 to COTE:Y2V10:spine13:para0072', 'COTE:Y2V10:spine13:para0322 to COTE:Y2V10:spine13:para0335', 'COTE:Y2V10:spine13:para0442 to COTE:Y2V10:spine13:para0454']
  counterevidence: []
  disconfirmed_by: She learns of a costly favour and lets it pass untroubled
  span: {valid_from: Y2V06, valid_until: null, closed_by: null, evidence_through: Y2V10}
  tests: []
- id: R03
  revises: null
  trigger: A companion mistreats a third person and could turn on her
  appraisal: It is wrong, and she may be next
  competing_priorities: [M01, M04, M05]
  winning_priority: Self-protection in the open, help in secret
  response_family: [yields the first decision, starts an objection and lets it drop, confides in a capable outsider, obeys while signalling, regrets it]
  excludes: [joining in the cruelty, confronting the aggressor alone, pretending afterwards that she did enough]
  counterconditions: ['The act becomes sudden and public, when she cries out', Someone with authority stands beside her]
  alternatives: [General dislike of prominence, Calculated neutrality]
  characteristic_error: Acts too quietly or too late to stop the aggressor
  relationship_scope: Shinohara; probably any dominant friend
  mode: ACUTE_STRESS
  support_class: BOUNDED_EXTRAPOLATION
  maturity: OBSERVED
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: [Y3V04 throughout one exam]
  evidence: ['COTE:Y3V04:spine13:para0046 to COTE:Y3V04:spine13:para0059', 'COTE:Y3V04:spine16:para0024 to COTE:Y3V04:spine16:para0058', 'COTE:Y3V04:spine17:para0079 to COTE:Y3V04:spine17:para0092', 'COTE:Y3V04:spine17:para0249 to COTE:Y3V04:spine17:para0252', 'COTE:Y3V05:spine13:para0255 to COTE:Y3V05:spine13:para0257']
  counterevidence: ['COTE:Y3V04:spine19:para0214 to COTE:Y3V04:spine19:para0220']
  disconfirmed_by: She openly stops a dominant friend, alone and early
  span: {valid_from: Y3V04, valid_until: null, closed_by: null, evidence_through: Y3V05}
  tests: []
- id: R04
  revises: null
  trigger: Others want a verdict on who was to blame
  appraisal: Each person was more than the last thing they did
  competing_priorities: [fairness, ease of blaming, consideration for listeners]
  winning_priority: Leaving it unresolved
  response_family: [says she does not know, describes what each was like, turns to what she failed to do, asks how to go on]
  excludes: ['condemning a person outright (the act is another matter: she says the attempt to expel Kushida had to be stopped, COTE:Y3V05:spine13:para0255)', cold neutrality, defending herself]
  counterconditions: ['The accused is the person she loves, whom she declares blameless']
  alternatives: [Avoidance of conflict, Exhaustion]
  characteristic_error: Takes on more blame than is hers
  relationship_scope: classmates and Ayanokōji, after an expulsion
  mode: ORDINARY_DOMINANT
  support_class: BOUNDED_EXTRAPOLATION
  maturity: OBSERVED
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: [Y3V05 on Shinohara and Ayanokōji]
  evidence: ['COTE:Y3V04:spine16:para0053', 'COTE:Y3V05:spine13:para0249 to COTE:Y3V05:spine13:para0278', 'COTE:Y3V05:spine13:para0326 to COTE:Y3V05:spine13:para0329']
  counterevidence: ['COTE:Y1V11:spine17:para0093', 'COTE:Y3V04:spine16:para0042']
  disconfirmed_by: She names one culprit and is content
  span: {valid_from: Y3V04, valid_until: null, closed_by: null, evidence_through: Y3V05}
  tests: []
- id: R05
  revises: null
  trigger: Something private is laid open before many
  appraisal: Everyone knows; she cannot face them, nor the messages
  competing_priorities: [M05, guilt at absence]
  winning_priority: Withdrawal at first
  response_family: [tears, stays in her room and leaves messages unread, reproaches herself for others too, seeks one person who might have an answer]
  excludes: [laughing it off, retaliation, silent endurance as if nothing had happened]
  counterconditions: [She learns that her absence hurts someone else, A concrete day is fixed for return]
  alternatives: [Fear for Hirata's opinion only, Guilt over the vote as an equal cause]
  characteristic_error: Believes that hiding spares other people trouble
  relationship_scope: class
  mode: ACUTE_STRESS
  support_class: BOUNDED_EXTRAPOLATION
  maturity: OBSERVED
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: [Y2V05 to Y2V06]
  evidence: ['COTE:Y2V05:spine17:para0715 to COTE:Y2V05:spine17:para0720', 'COTE:Y2V06:spine14:para0632 to COTE:Y2V06:spine14:para0658', 'COTE:Y2V06:spine14:para0766', 'COTE:Y2V06:spine14:para0790 to COTE:Y2V06:spine14:para0841']
  counterevidence: []
  disconfirmed_by: Comparable exposure leaves her in class next morning
  span: {valid_from: Y2V05, valid_until: null, closed_by: null, evidence_through: Y2V06}
  tests: []
- id: R06
  revises: null
  trigger: A leader offers order for tomorrow but no answer for afterwards
  appraisal: Managing the day is not repair
  competing_priorities: [respect for the leader, M06]
  winning_priority: The further question
  response_family: [asks what comes after, apologizes for asking, listens seriously when the task is handed back, asks to work on it together]
  excludes: [taking command, being satisfied with a slogan, storming out as in Year 1]
  counterconditions: [The leader is impatient, She is overcome by fatigue]
  alternatives: [Wish to be comforted, Transfer of responsibility to Horikita]
  characteristic_error: Hopes that someone else already knows the way
  relationship_scope: Horikita Suzune
  mode: MIXED
  support_class: BOUNDED_EXTRAPOLATION
  maturity: OBSERVED
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ['Y3V05 "and after it ends?"']
  evidence: ['COTE:Y3V05:spine13:para0333 to COTE:Y3V05:spine13:para0350', 'COTE:Y3V05:spine13:para0355 to COTE:Y3V05:spine13:para0391']
  counterevidence: ['COTE:Y1V11:spine15:para0440 to COTE:Y1V11:spine15:para0449 (same kind of question in Year 1, but she walks out)']
  disconfirmed_by: After Y3V05 she is offered the shared task and lets it drop without strain
  span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}
  tests: []
knowledge:
- id: K01
  proposition: Hirata does not see the relation becoming love
  state: not shown to know
  route: he resolved to tell her; no scene
  from: Hirata Yōsuke
  false_belief: UNKNOWN
  evidence: ['COTE:Y1V11.5:spine12:para1218 to COTE:Y1V11.5:spine12:para1264']
  span: {valid_from: Y1V11.5, valid_until: null, closed_by: null, evidence_through: Y1V11.5}
- id: K02
  proposition: Ayanokōji judged that her kindness would hasten Hirata's collapse and said nothing
  state: does not know
  route: narration only
  from: null
  false_belief: she takes "you are right" at face value
  evidence: ['COTE:Y1V11:spine15:para0518 to COTE:Y1V11:spine15:para0528']
  span: {valid_from: Y1V11, valid_until: null, closed_by: null, evidence_through: Y1V11}
- id: K03
  proposition: Kushida was accused of the leak that Wang may have contributed to
  state: not shown to know
  route: spoken inside the tent area while she stood watch
  from: null
  false_belief: UNKNOWN
  evidence: ['COTE:Y3V04:spine17:para0111 to COTE:Y3V04:spine17:para0121', 'COTE:Y3V04:spine16:para0288 to COTE:Y3V04:spine16:para0289']
  span: {valid_from: Y3V04, valid_until: null, closed_by: null, evidence_through: Y3V04}
- id: K04
  proposition: Ayanokōji told Kōenji he would expel even her if necessary
  state: does not know
  route: private talk
  from: null
  false_belief: false
  evidence: ['COTE:Y2V12.5:spine18:para0352 to COTE:Y2V12.5:spine18:para0354']
  span: {valid_from: Y2V12.5, valid_until: null, closed_by: null, evidence_through: Y2V12.5}
- id: K05
  proposition: Ayanokōji has found another, unstated use for her
  state: not shown to know
  route: narration only
  from: null
  false_belief: UNKNOWN
  evidence: ['COTE:Y3V04:spine20:para0099 to COTE:Y3V04:spine20:para0101']
  span: {valid_from: Y3V04, valid_until: null, closed_by: null, evidence_through: Y3V04}
relationships:
- id: D01
  toward: COTE_CHAR_HIRATA_YOSUKE
  trust: Deep
  leverage_and_dependence: Her love; his calm in Year 1 was her first welcome
  disclosure: Asked to start as friends; the rest known through exposure in Y2V05
  refusal_capacity: Will not be sent away in Year 1
  modifies: [R01, R05]
  span: {valid_from: Y1V01, valid_until: null, closed_by: null, evidence_through: Y3V01}
  evidence: ['COTE:Y1V11:spine17:para0032 to COTE:Y1V11:spine17:para0100', 'COTE:Y1V11.5:spine12:para1218 to COTE:Y1V11.5:spine12:para1241', 'COTE:Y2V06:spine14:para0637 to COTE:Y2V06:spine14:para0648', 'COTE:Y3V01:spine19:para0344']
- id: D02
  toward: COTE_CHAR_HORIKITA_SUZUNE
  trust: Respect; open disagreement in Y1V11
  leverage_and_dependence: Leader; offers a share of the task in Y3V05
  disclosure: High in Y3V05
  refusal_capacity: Proven in Year 1
  modifies: [R06]
  span: {valid_from: Y1V11, valid_until: null, closed_by: null, evidence_through: Y3V05}
  evidence: ['COTE:Y1V11:spine15:para0440 to COTE:Y1V11:spine15:para0449', 'COTE:Y3V05:spine13:para0297 to COTE:Y3V05:spine13:para0391']
- id: D03
  toward: COTE_CHAR_AYANOKOJI_KIYOTAKA
  trust: High trust in his answers, from Y2V06 with some fear, through Y3V04; unsettled from Y3V05
  leverage_and_dependence: He has used her (Y1V11), helped her (Y2V06), and brought about the expulsion of two of her friends (Y2V12, Y3V04)
  disclosure: Tells him what she tells no one else
  refusal_capacity: Ends by thanking him (Y2V06); swallows one objection (Y2V10)
  modifies: [R03]
  span: {valid_from: Y1V09, valid_until: null, closed_by: null, evidence_through: Y3V05}
  evidence: ['COTE:Y1V09:spine13:para0141 to COTE:Y1V09:spine13:para0143', 'COTE:Y2V06:spine14:para0785', 'COTE:Y2V06:spine14:para0834 to COTE:Y2V06:spine14:para0841', 'COTE:Y2V10:spine13:para0499 to COTE:Y2V10:spine13:para0505', 'COTE:Y3V04:spine16:para0024 to COTE:Y3V04:spine16:para0071', 'COTE:Y3V05:spine13:para0249 to COTE:Y3V05:spine13:para0263']
- id: D04
  toward: COTE_CHAR_KUSHIDA_KIKYO
  trust: Broken in Y2V05; from Y3V04 guarded concern
  leverage_and_dependence: Exposed her secret; in Y3V04 Wang worries for her safety
  disclosure: Little; concern is not said to her
  refusal_capacity: Stiffens before her (Y2V06)
  modifies: [R03, R04]
  span: {valid_from: Y2V05, valid_until: null, closed_by: null, evidence_through: Y3V04}
  evidence: ['COTE:Y2V05:spine17:para0266 to COTE:Y2V05:spine17:para0269', 'COTE:Y2V05:spine17:para0715 to COTE:Y2V05:spine17:para0720', 'COTE:Y2V06:spine14:para1022 to COTE:Y2V06:spine14:para1034', 'COTE:Y3V04:spine16:para0051 to COTE:Y3V04:spine16:para0058', 'COTE:Y3V04:spine17:para0252']
- id: D05
  toward: COTE_CHAR_SHINOHARA_SATSUKI
  trust: Friend; from Y3V04 feared
  leverage_and_dependence: From Y3V04 dominates the team; could make her the next target
  disclosure: Does not tell her what she disclosed
  refusal_capacity: In Y3V04 low until one outcry
  modifies: [R03, R04]
  span: {valid_from: Y2V12.5, valid_until: null, closed_by: null, evidence_through: Y3V05}
  evidence: ['COTE:Y2V12.5:spine15:para0053', 'COTE:Y3V04:spine13:para0046 to COTE:Y3V04:spine13:para0059', 'COTE:Y3V04:spine17:para0089', 'COTE:Y3V04:spine19:para0214 to COTE:Y3V04:spine19:para0220', 'COTE:Y3V05:spine13:para0253 to COTE:Y3V05:spine13:para0278']
- id: D06
  toward: COTE_CHAR_KOENJI_ROKUSUKE
  trust: Bafflement; from Y2V10 also gratitude
  leverage_and_dependence: He protects her for a kindness she does not recall (disclosed in Y2V10)
  disclosure: Asks him directly
  refusal_capacity: Accepts tokens and escort in confusion (Y3V04)
  modifies: [R02]
  span: {valid_from: Y1V11, valid_until: null, closed_by: null, evidence_through: Y3V04}
  evidence: ['COTE:Y2V04.5:spine15:para0817 to COTE:Y2V04.5:spine15:para0818', 'COTE:Y2V10:spine13:para0418 to COTE:Y2V10:spine13:para0457', 'COTE:Y3V04:spine19:para0343 to COTE:Y3V04:spine19:para0365']
ordinary_life:
- id: P01
  item: Planning and costing the maid café
  category: REPEATED_VOLUNTARY_CHOICE
  audience_and_constraint: With three friends; shy in costume
  occurrences: [Y2V05, Y2V07]
  evidence: ['COTE:Y2V05:spine11:para0202', 'COTE:Y2V05:spine11:para0216 to COTE:Y2V05:spine11:para0220', 'COTE:Y2V07:spine11:para0183 to COTE:Y2V07:spine11:para0187']
  span: {valid_from: Y2V05, valid_until: null, closed_by: null, evidence_through: Y2V07}
- id: P02
  item: Teaching weaker classmates, softly encouraging
  category: REPEATED_VOLUNTARY_CHOICE
  audience_and_constraint: Class study sessions
  occurrences: [Y2V01, Y2V09]
  evidence: ['COTE:Y2V01:spine15:para0214', 'COTE:Y2V09:spine12:para0174', 'COTE:Y2V09:spine16:para0017 to COTE:Y2V09:spine16:para0018']
  span: {valid_from: Y2V01, valid_until: null, closed_by: null, evidence_through: Y2V09}
- id: P03
  item: The chicken salad left at her door was not quite to her taste
  category: SITUATIONAL_CHOICE
  audience_and_constraint: A private thought about a gift
  occurrences: [Y2V06]
  evidence: ['COTE:Y2V06:spine14:para0705 to COTE:Y2V06:spine14:para0706']
  span: {valid_from: Y2V06, valid_until: null, closed_by: null, evidence_through: Y2V06}
- id: P04
  item: Friendship across classes
  category: EXPLICIT_PREFERENCE
  audience_and_constraint: Said with Shiina Hiyori and Ayanokōji
  occurrences: [Y1V09]
  evidence: ['COTE:Y1V09:spine13:para0183']
  span: {valid_from: Y1V09, valid_until: null, closed_by: null, evidence_through: Y1V09}
- id: P05
  item: Hobbies, reading, music, faith, siblings, home city, plans after school
  category: UNKNOWN
  audience_and_constraint: Never shown
  occurrences: []
  evidence: []
  span: {valid_from: Y1V08, valid_until: null, closed_by: null, evidence_through: Y3V05}
written_speech:
- id: V01
  recipient_or_mode: Peers in Year 1
  self_reference: 私
  address: Surname with くん; ひよりちゃん for a close girl
  register: Casual, soft っ endings, sliding into です／ます when shy
  under_stress: Doubled syllables, protest in です／ます
  would_be_wrong: [foreigner Japanese, Chinese interjections or proverbs, brisk teasing]
  voice_coverage: A_B
  voice_permission: VOICE_REALIZATION_BOUNDED
  evidence: ['COTE:Y1V09:spine13:para0081 to COTE:Y1V09:spine13:para0109', 'COTE:Y1V09:spine13:para0149 to COTE:Y1V09:spine13:para0183']
  span: {valid_from: Y1V08, valid_until: Y1V11.5, closed_by: Y2V01, evidence_through: Y1V09}
- id: V02
  recipient_or_mode: Classmates and Ayanokōji from Year 2
  self_reference: 私
  address: Surname with くん or さん; Kushida is 桔梗ちゃん until the Y2V05 exposure and 櫛田さん after it
  register: Usually polite even with friends, with casual lapses to Kushida (Y2V05) and Hirata (Y2V06); thanks and apologies in full
  under_stress: Clustered apologies; short firm sentence when convinced
  would_be_wrong: [casual bluntness, sarcasm, ornate formality]
  voice_coverage: A_B
  voice_permission: VOICE_REALIZATION_BOUNDED
  evidence: ['COTE:Y2V06:spine14:para0762 to COTE:Y2V06:spine14:para0846', 'COTE:Y2V10:spine13:para0224 to COTE:Y2V10:spine13:para0255', 'COTE:Y3V04:spine13:para0420 to COTE:Y3V04:spine13:para0424']
  span: {valid_from: Y2V01, valid_until: null, closed_by: null, evidence_through: Y3V04}
- id: V03
  recipient_or_mode: Friends and Horikita after the expulsion
  self_reference: 私
  address: 堀北さん, 篠原さん, 綾小路くん
  register: Slow, searching, unfinished; plain questions that go to the core
  under_stress: Says she cannot put it well and continues
  would_be_wrong: [neat moral lecture, weeping collapse, leaderlike slogans]
  voice_coverage: A_B
  voice_permission: VOICE_REALIZATION_BOUNDED
  evidence: ['COTE:Y3V05:spine13:para0249 to COTE:Y3V05:spine13:para0278', 'COTE:Y3V05:spine13:para0309 to COTE:Y3V05:spine13:para0350']
  span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}
- id: V04
  recipient_or_mode: Interior
  self_reference: 私
  address: 平田くん, 綾小路くん
  register: Polite narration broken by plain endings; self-reproach; small comic observations
  under_stress: Loops of guilt
  would_be_wrong: [strategic analysis, irony at others' expense]
  voice_coverage: A_B
  voice_permission: VOICE_REGISTER_ONLY
  evidence: ['COTE:Y2V06:spine14:para0631 to COTE:Y2V06:spine14:para0747']
  span: {valid_from: Y2V06, valid_until: null, closed_by: null, evidence_through: Y2V06}
abilities:
- id: A01
  capacity: Schoolwork, above all English
  demonstrated: true
  limits: Steady rather than fast
  willingness: Teaches and competes when chosen
  evidence: ['COTE:Y1V11:spine15:para0568', 'COTE:Y3V04:spine14:para0083']
  span: {valid_from: Y1V08, valid_until: null, closed_by: null, evidence_through: Y3V04}
- id: A02
  capacity: Practical planning on paper
  demonstrated: true
  limits: Performance nerves; closed eyes in the photograph
  willingness: Glad to prepare, not to lead
  evidence: ['COTE:Y2V05:spine11:para0216 to COTE:Y2V05:spine11:para0220', 'COTE:Y2V07:spine15:para0172 to COTE:Y2V07:spine15:para0175']
  span: {valid_from: Y2V05, valid_until: null, closed_by: null, evidence_through: Y2V07}
- id: A03
  capacity: Bluff, secrecy of face, quick contests
  demonstrated: false
  limits: Hurried into errors; says it would show on her face
  willingness: Avoids
  evidence: ['COTE:Y3V04:spine13:para0892 to COTE:Y3V04:spine13:para0931', 'COTE:Y2V07:spine18:para0145 to COTE:Y2V07:spine18:para0146']
  span: {valid_from: Y2V07, valid_until: null, closed_by: null, evidence_through: Y3V04}
- id: A04
  capacity: Listening
  demonstrated: true
  limits: Horikita's estimate; no scene yet shows it mending a quarrel
  willingness: Uncertain, considering it
  evidence: ['COTE:Y3V05:spine13:para0373 to COTE:Y3V05:spine13:para0382']
  span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}
- id: A05
  capacity: Running and endurance
  demonstrated: false
  limits: Far last, near collapse, yet continues
  willingness: Tries
  evidence: ['COTE:Y1V08:spine13:para0049']
  span: {valid_from: Y1V08, valid_until: null, closed_by: null, evidence_through: Y1V08}
stress:
- load: Public exposure and guilt over the vote
  observed_change: Headache, five days' absence, unread messages
  recovery: One call, one visit, return on the fixed day
  singular: true
  evidence: ['COTE:Y2V06:spine14:para0631 to COTE:Y2V06:spine14:para0658', 'COTE:Y2V06:spine14:para0838 to COTE:Y2V06:spine14:para0841', 'COTE:Y2V06:spine14:para0974 to COTE:Y2V06:spine14:para0984']
  span: {valid_from: Y2V05, valid_until: null, closed_by: null, evidence_through: Y2V06}
- load: Rejection by Hirata
  observed_change: Smile breaks, sits down, loses nerve, resumes
  recovery: Finds her reason by saying it aloud
  singular: false
  evidence: ['COTE:Y1V11:spine15:para0350 to COTE:Y1V11:spine15:para0353', 'COTE:Y1V11:spine15:para0388 to COTE:Y1V11:spine15:para0392', 'COTE:Y1V11:spine15:para0500 to COTE:Y1V11:spine15:para0518']
  span: {valid_from: Y1V11, valid_until: null, closed_by: null, evidence_through: Y1V11}
- load: Shinohara's expulsion
  observed_change: Poor sleep, clenched hands, quiet self-blame
  recovery: Slightly eased by Horikita; not resolved
  singular: true
  evidence: ['COTE:Y3V05:spine13:para0248 to COTE:Y3V05:spine13:para0293', 'COTE:Y3V05:spine13:para0344', 'COTE:Y3V05:spine13:para0391 to COTE:Y3V05:spine13:para0392']
  span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}
negative_constraints:
- id: N01
  unlikely: Returns cruelty for cruelty, or rejoices in an enemy's fall
  basis: REFUSAL
  scope: Stated about Kushida; shown about Shinohara
  evidence: ['COTE:Y3V04:spine16:para0053', 'COTE:Y3V05:spine13:para0266 to COTE:Y3V05:spine13:para0268']
  span: {valid_from: Y3V04, valid_until: null, closed_by: null, evidence_through: Y3V05}
- id: N02
  unlikely: Regards physical fighting as a healthy outlet
  basis: AVERSION
  scope: Even in jest
  evidence: ['COTE:Y2V12.5:spine15:para0024 to COTE:Y2V12.5:spine15:para0028', 'COTE:Y2V12.5:spine15:para0042 to COTE:Y2V12.5:spine15:para0044']
  span: {valid_from: Y2V12.5, valid_until: null, closed_by: null, evidence_through: Y2V12.5}
- id: N03
  unlikely: Presses Hirata for an answer to her love in public
  basis: REPEATED_CHOICE_AGAINST
  scope: Before and after the exposure
  evidence: ['COTE:Y1V09:spine13:para0134', 'COTE:Y2V06:spine14:para0646 to COTE:Y2V06:spine14:para0648']
  span: {valid_from: Y1V09, valid_until: null, closed_by: null, evidence_through: Y2V06}
- id: N04
  unlikely: Claims leadership of a group
  basis: AVERSION
  scope: Leaves representation to Shinohara once; the narrator says she dislikes prominence
  evidence: ['COTE:Y3V04:spine13:para0046 to COTE:Y3V04:spine13:para0049']
  span: {valid_from: Y3V04, valid_until: null, closed_by: null, evidence_through: Y3V04}
counterexamples:
- id: X01
  against: R01
  conduct: Did not show Yamauchi the devotion she showed Hirata
  resolution: Closeness and love lower the threshold; the principle is wider than the practice
  evidence: ['COTE:Y1V11:spine15:para0319 to COTE:Y1V11:spine15:para0328']
  span: {valid_from: Y1V10, valid_until: null, closed_by: null, evidence_through: Y1V11}
- id: X02
  against: R03
  conduct: Cries out at Shinohara before several classes
  resolution: The threat of another person's expulsion was sudden and public
  evidence: ['COTE:Y3V04:spine19:para0214 to COTE:Y3V04:spine19:para0220']
  span: {valid_from: Y3V04, valid_until: null, closed_by: null, evidence_through: Y3V04}
- id: X03
  against: R04
  conduct: Blames Ike fully for neglecting Shinohara
  resolution: A judgment on conduct in love, made in passing before anyone was expelled
  evidence: ['COTE:Y3V04:spine16:para0040 to COTE:Y3V04:spine16:para0042']
  span: {valid_from: Y3V04, valid_until: null, closed_by: null, evidence_through: Y3V04}
- id: X04
  against: R01
  conduct: Pressed the button for expulsion so that the vote would end
  resolution: Under collective exhaustion she chose relief; she condemns it herself
  evidence: ['COTE:Y2V06:spine14:para0656 to COTE:Y2V06:spine14:para0657']
  span: {valid_from: Y2V05, valid_until: null, closed_by: null, evidence_through: Y2V06}
- id: X05
  against: R02
  conduct: Receives a large transfer of tokens from Kōenji in confusion and is led to the goal; no attempt to repay is shown
  resolution: The scene ends at once and he calls it his own insurance, so it leaves the rule untested
  evidence: ['COTE:Y3V04:spine19:para0360 to COTE:Y3V04:spine19:para0365']
  span: {valid_from: Y3V04, valid_until: null, closed_by: null, evidence_through: Y3V04}
scenario_permissions:
- domain: canonical encounter
  permission: CONTEXT_ANCHORED
  voice_permission: VOICE_REALIZATION_BOUNDED
  reason: Named partners and dated states; know what she has not been told
  span: {valid_from: Y1V09, valid_until: null, closed_by: null, evidence_through: Y3V05}
- domain: ordinary social
  permission: PORTABLE_BOUNDED
  voice_permission: VOICE_REALIZATION_BOUNDED
  reason: Study groups, shops, festival work and friendly talk are well evidenced; hobbies are not
  span: {valid_from: Y1V09, valid_until: null, closed_by: null, evidence_through: Y3V05}
- domain: high-stakes strategy
  permission: CONTEXT_ANCHORED
  voice_permission: VOICE_PARAPHRASE_ONLY
  reason: Sound reasoning from given facts and poor bluffing; no command role
  span: {valid_from: Y1V11, valid_until: null, closed_by: null, evidence_through: Y3V04}
- domain: intimate or romantic
  permission: ABSTAIN_CHARACTER_SPECIFIC
  voice_permission: VOICE_ABSTAIN
  reason: Only shy, unreturned love for Hirata is depicted; present state unknown; no sexual scenarios
  span: {valid_from: Y1V09, valid_until: null, closed_by: null, evidence_through: Y3V05}
- domain: cross-setting transfer
  permission: STRUCTURAL_ONLY
  voice_permission: VOICE_REGISTER_ONLY
  reason: Care for the withdrawn, debt after kindness and fear of a dominant friend may travel; nationality must not be used as a cause
  span: {valid_from: Y1V09, valid_until: null, closed_by: null, evidence_through: Y3V05}
abstention:
- question: Did Hirata tell her the truth, and does she still hope?
  missing_evidence: No scene after his resolve; Y2V06 leaves it open
  gate: null
  would_resolve: A direct conversation between them
  evidence: ['COTE:Y1V11.5:spine12:para1257 to COTE:Y1V11.5:spine12:para1263', 'COTE:Y2V06:spine14:para0981 to COTE:Y2V06:spine14:para0983']
  span: {valid_from: Y1V11.5, valid_until: null, closed_by: null, evidence_through: Y3V05}
- question: What does she now think of Ayanokōji?
  missing_evidence: She says she cannot judge whether he was right
  gate: null
  would_resolve: A meeting after Y3V05
  evidence: ['COTE:Y3V05:spine13:para0249 to COTE:Y3V05:spine13:para0263']
  span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}
- question: Why does she not mention that she had told him about the tokens?
  missing_evidence: Silence in one conversation
  gate: null
  would_resolve: Her own explanation
  evidence: ['COTE:Y3V05:spine13:para0251 to COTE:Y3V05:spine13:para0257']
  span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}
- question: Will she act as a mediator?
  missing_evidence: She has only promised to think
  gate: null
  would_resolve: Any class dispute after the exam
  evidence: ['COTE:Y3V05:spine13:para0366 to COTE:Y3V05:spine13:para0391']
  span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}
- question: What did she once do for Kōenji?
  missing_evidence: He declines to say and she does not remember
  gate: null
  would_resolve: Disclosure by Kōenji
  evidence: ['COTE:Y2V10:spine13:para0436 to COTE:Y2V10:spine13:para0455']
  span: {valid_from: Y2V10, valid_until: null, closed_by: null, evidence_through: Y3V05}
- question: How does being Chinese in this school matter to her?
  missing_evidence: Bare biography and one memory
  gate: null
  would_resolve: Her own reflection
  evidence: ['COTE:Y1V09:spine13:para0113 to COTE:Y1V09:spine13:para0119', 'COTE:Y2V06:spine14:para0641 to COTE:Y2V06:spine14:para0645']
  span: {valid_from: Y1V09, valid_until: null, closed_by: null, evidence_through: Y3V05}
```

Use notes. Fix the date, because her friends Maezono (end of Year 2) and Shinohara (end of the Year 3 island exam) are gone by `@Y3V05`. The voice is set at A/B: the eligibility review left it unprofiled, but there is interior narration in Year 2 and extended dialogue in all three years. Year 1 speech is more casual than later speech and the two should not be mixed.
