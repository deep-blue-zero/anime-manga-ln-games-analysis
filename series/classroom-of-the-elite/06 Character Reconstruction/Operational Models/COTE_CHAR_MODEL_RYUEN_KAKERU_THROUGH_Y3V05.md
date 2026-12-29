---
title: "Ryūen Kakeru: reconstruction model through Year 3 Volume 5"
series: "Classroom of the Elite / ようこそ実力至上主義の教室へ"
artifact_type: character_reconstruction_model
status: active_provisional
authority_state: accepted_at_boundary_Y3V05
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
character_id: COTE_CHAR_RYUEN_KAKERU
source_boundary: Y3V05
model_version: '1.0'
basis_commit: 7e748fb0688baec7d2b4a1b2f84ee46babbae1cb
calibration: NOT_CALIBRATED_BEYOND_Y2SL
validation_status: "Reviewed against the source by a non-author; sealed probe results and limits in COTE_CHARACTER_VALIDATION_RECORD.md"
do_not_use_as_literary_evidence: true
created_at: '2026-12-22'
---

# Ryūen Kakeru: operational model

Ryūen Kakeru leads the class that is C at enrolment and B in Year 3. The model turns on one tension: he makes people give way, and he takes an interest only in those who do not. Choose the selector first. Before the roof (Y1V07) he uses followers as disposable pieces. From the return to the end of Year 2 he keeps named critics and takes the last bill himself. In Year 3 his fixation on Ayanokōji Kiyotaka competes with the class, and R05 (he pays) is closed at Y2V12.5 because the Y3V04 bait plan put Shiina Hiyori, not himself, at risk.

Two cautions. His stated motives are unreliable in a known direction, toward selfishness (R06), so a denial is weak evidence either way. And his respect for someone is not protection (N06). The conception of the bait plan is assigned to him on Y3V04's narration; what Hiyori asked for is left open.

```yaml
identity:
  character_id: COTE_CHAR_RYUEN_KAKERU
  names:
    ja: 龍園翔
    romanized: Ryūen Kakeru
    aliases: [龍園, 龍園くん, 龍園さん, 龍園氏]
  registry_entity_id: classroom-of-the-elite:ryuen-kakeru
  monograph: "../../05 Character Monographs/COTE_CHAR_MONOGRAPH_RYUEN_KAKERU_THROUGH_Y3V05.md"
source_boundary:
  admitted_through: Y3V05
  excluded: ['Y1FF and Y2SL guidebooks: not in the text set, not used', 'The letter accusing Ichinose (Y1V06) signed with his name: forged by X, not his act (COTE:Y1V06:spine16:para0541 to COTE:Y1V06:spine16:para0547)']
  inspection_lanes: [TEXT]
  interior_access: Own first person in Y1V07 spines 10, 28, 30, 41. Close third person in Y2V04, Y2V10, Y2V12, Y2V12.5, Y3V01, Y3V03, Y3V04. Y3V05 is outside view only. Elsewhere mostly Ayanokōji Kiyotaka's narration, treated as attribution
  analyst_exposure: Read through Y3V05 before any rule was written; no rule here is a prediction
envelope: {behavioral_breadth: robust, temporal_continuity: robust, relationship_coverage: diverse, motive_access: direct, ordinary_life: present, stress: robust, written_voice: A, negative_constraints: strong}
states:
- id: S-Y1
  selector: '@Y1'
  polity: POLITY-RYUEN (Class C, then D after the winter)
  role: Tyrant of the class to December; no office from the roof (Y1V07) to the last exam (Y1V11); then commander of that exam
  self_conception: 'Without fear; everything is a game played for pleasure. After the roof (Y1V07): a tyrant whose power has stopped meaning anything'
  dominant_tensions: [Pleasure in another's yielding against boredom once they have, Private hunt for X against the interest of the class]
  changes_from_prior:
  - what: Loses certainty that no one can shake him; gives up office
    change_cause: REVERSAL
    evidence: ['COTE:Y1V07:spine39:para0081 to COTE:Y1V07:spine39:para0093', 'COTE:Y1V07:spine41:para0002 to COTE:Y1V07:spine41:para0013', COTE:Y1V07.5:spine13:para0032 to COTE:Y1V07.5:spine13:para0034]
  - what: Treats the withdrawal as real in the winter holiday; declines to fight or to direct others from behind, offers at most one recommendation and only for a price, and leaves decisions to Kaneda and Hiyori, who he expects will run the class
    change_cause: REVERSAL
    evidence: ['COTE:Y1V07.5:spine13:para0150', 'COTE:Y1V07.5:spine13:para0207 to COTE:Y1V07.5:spine13:para0216']
  - what: A plan to buy the whole class into Class A is found in his phone
    change_cause: REVEALED_NOT_NEW
    evidence: ['COTE:Y1V07:spine41:para0062 to COTE:Y1V07:spine41:para0068']
  span: {valid_from: Y1V01, valid_until: Y1V11.5, closed_by: Y2V01, evidence_through: Y1V11}
- id: S-Y2
  selector: '@Y2'
  polity: POLITY-RYUEN (Class B in the spring and at the vote; the letter shifts with later exams)
  role: Sole ruler who tolerates named critics
  self_conception: Someone who has lost to Ayanokōji Kiyotaka and will win at the end
  dominant_tensions: [Use for people who contradict him against wish to rule alone, Winning by any means against wanting this particular win to count]
  changes_from_prior:
  - what: Lets an adviser stop him; buys Katsuragi for that quality
    change_cause: RELATIONSHIP
    evidence: ['COTE:Y2V02:spine15:para0180 to COTE:Y2V02:spine15:para0230', 'COTE:Y2V03:spine18:para0041 to COTE:Y2V03:spine18:para0044']
  - what: Says openly that he was beaten
    change_cause: DEVELOPMENT
    evidence: ['COTE:Y2V02:spine15:para0140 to COTE:Y2V02:spine15:para0145', 'COTE:Y2V11:spine20:para0268']
  - what: A victory handed to him leaves him dissatisfied
    change_cause: DEVELOPMENT
    evidence: ['COTE:Y2V12.5:spine13:para0058', 'COTE:Y2V12.5:spine13:para0168 to COTE:Y2V12.5:spine13:para0169']
  span: {valid_from: Y2V01, valid_until: Y2V12.5, closed_by: Y3V01, evidence_through: Y2V12.5}
- id: S-Y3V04
  selector: '@Y3V04'
  polity: POLITY-RYUEN (Class B; letters provisional after the Y3V03 exam)
  role: Ruler with a small standing council
  self_conception: Doubts that he can win alone (from Y3V01); resolves to show no mercy (from Y3V03)
  dominant_tensions: [Class victory against beating Ayanokōji himself, Resolve to be ruthless against hesitation over Shiina Hiyori (Y3V04)]
  changes_from_prior:
  - what: Creed that the last win is the one that counts begins to sway
    change_cause: REVERSAL
    evidence: ['COTE:Y3V01:spine18:para0586 to COTE:Y3V01:spine18:para0597']
  - what: Stakes a trusted follower instead of himself
    change_cause: CONTEXT
    evidence: ['COTE:Y3V04:spine18:para0157 to COTE:Y3V04:spine18:para0176', 'COTE:Y3V04:spine18:para0234']
  span: {valid_from: Y3V01, valid_until: Y3V04, closed_by: Y3V05, evidence_through: Y3V04}
- id: S-Y3V05
  selector: '@Y3V05'
  polity: POLITY-RYUEN
  role: One of four class leaders; enters only the last event of the contest
  self_conception: 'UNKNOWN: no interior passage in this volume'
  dominant_tensions: ['UNKNOWN: whether the Y3V04 result satisfied him']
  changes_from_prior:
  - what: Hiyori publicly describes her part in the bait as her own request
    change_cause: KNOWLEDGE
    evidence: ['COTE:Y3V05:spine16:para0611 to COTE:Y3V05:spine16:para0634']
  span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}
history:
- id: H01
  event: Kills a large snake with a stone on a school outing and discovers the thrill of the other side yielding
  occurred: Shortly after entering primary school
  disclosed: Y1V07
  known_to_character: Own memory
  evidence: ['COTE:Y1V07:spine10:para0002 to COTE:Y1V07:spine10:para0023']
  span: {valid_from: pre-Y1V01, valid_until: null, closed_by: null, evidence_through: Y1V07}
- id: H02
  event: Is surrounded and beaten more than once, returns, and finally subdues everyone around him
  occurred: Between primary school and enrolment; undated
  disclosed: Y1V07
  known_to_character: Own summary
  evidence: ['COTE:Y1V07:spine10:para0024 to COTE:Y1V07:spine10:para0035']
  span: {valid_from: pre-Y1V01, valid_until: null, closed_by: null, evidence_through: Y1V07}
- id: H03
  event: Has Kinoshita stage a collision with Horikita Suzune, then injures Kinoshita himself
  occurred: Y1V05
  disclosed: Y1V05, by his own account
  known_to_character: Direct
  evidence: ['COTE:Y1V05:spine46:para0037 to COTE:Y1V05:spine46:para0045']
  span: {valid_from: Y1V05, valid_until: null, closed_by: null, evidence_through: Y1V05}
- id: H04
  event: Has Karuizawa Kei doused repeatedly on a winter roof, and is beaten by Ayanokōji
  occurred: Y1V07
  disclosed: Y1V07
  known_to_character: Direct
  evidence: ['COTE:Y1V07:spine30:para0069 to COTE:Y1V07:spine30:para0125', 'COTE:Y1V07:spine36:para0440 to COTE:Y1V07:spine36:para0459']
  span: {valid_from: Y1V07, valid_until: null, closed_by: null, evidence_through: Y1V07}
- id: H05
  event: Claims sole blame, tries to leave school, and stops when Ishizaki Daichi and Yamada Albert would leave too
  occurred: Y1V07
  disclosed: Y1V07
  known_to_character: Direct
  evidence: ['COTE:Y1V07:spine39:para0081 to COTE:Y1V07:spine39:para0106', 'COTE:Y1V07:spine41:para0118 to COTE:Y1V07:spine41:para0174']
  span: {valid_from: Y1V07, valid_until: null, closed_by: null, evidence_through: Y1V07}
- id: H06
  event: Beats Sakayanagi Arisu only because a message from Ayanokōji makes her let the match go
  occurred: Y2V12
  disclosed: Y2V12
  known_to_character: Learns the cause at the time and discusses it in Y2V12.5
  evidence: ['COTE:Y2V12:spine19:para0423', 'COTE:Y2V12:spine20:para0213 to COTE:Y2V12:spine20:para0281', 'COTE:Y2V12.5:spine13:para0111 to COTE:Y2V12.5:spine13:para0113']
  span: {valid_from: Y2V12, valid_until: null, closed_by: null, evidence_through: Y2V12.5}
- id: H07
  event: Uses Shiina Hiyori as bait to pull Ayanokōji from the goal
  occurred: Y3V04
  disclosed: Y3V04; her account in Y3V05
  known_to_character: Direct; her Y3V05 statement is made to others and his knowledge of it is not shown
  evidence: ['COTE:Y3V04:spine18:para0157 to COTE:Y3V04:spine18:para0286', 'COTE:Y3V05:spine16:para0604 to COTE:Y3V05:spine16:para0634']
  span: {valid_from: Y3V04, valid_until: null, closed_by: null, evidence_through: Y3V05}
- id: H08
  event: 'Lets the school believe that Ishizaki Daichi and Yamada Albert drove him from the leadership. Asked by Hashimoto on the last night of the camp, he keeps to it: Albert is hard to face head-on, he is tired of holding together people who rebel, and while the payments from Class A continue he is safe and owes them no rescue. He does not say that Ayanokōji beat him. The wish to stay out is real: he has told Ayanokōji that he does not intend to fight and that being alone suits him'
  occurred: Y1V07 to Y1V08
  disclosed: Y1V07 to Y1V08
  known_to_character: Direct
  evidence: ['COTE:Y1V07:spine41:para0176 to COTE:Y1V07:spine41:para0180', 'COTE:Y1V07.5:spine13:para0150', 'COTE:Y1V07.5:spine13:para0331', 'COTE:Y1V08:spine16:para0266 to COTE:Y1V08:spine16:para0274']
  span: {valid_from: Y1V07, valid_until: Y1V11, closed_by: "Y1V11: Returns to command the class in the last examination of Year 1", evidence_through: Y1V08}
motives:
- id: M01
  motive: Meet something that answers back
  protected_interest: Escape from boredom; a victory that is worth having
  basis: SELF_REPORT
  yields_to: [M03 when his people would be punished with him (Y1V07)]
  span: {valid_from: Y1V07, valid_until: null, closed_by: null, evidence_through: Y3V03}
  evidence: ['COTE:Y1V07:spine10:para0035 to COTE:Y1V07:spine10:para0038', 'COTE:Y1V07:spine28:para0044 to COTE:Y1V07:spine28:para0052', 'COTE:Y3V03:spine21:para0157 to COTE:Y3V03:spine21:para0168']
- id: M02
  motive: Beat Ayanokōji by his own strength
  protected_interest: The belief that no defeat is final; from Y3V01 a win over Ayanokōji acting openly in his own person, since one over a proxy would not satisfy him
  basis: SELF_REPORT
  yields_to: ['A calculation that a direct win is impossible: he turns to indirect pressure (Y3V04)']
  span: {valid_from: Y1V11.5, valid_until: null, closed_by: null, evidence_through: Y3V04}
  evidence: ['COTE:Y1V11.5:spine14:para0907', 'COTE:Y2V10:spine16:para0841 to COTE:Y2V10:spine16:para0863', 'COTE:Y2V11:spine20:para0268 to COTE:Y2V11:spine20:para0271', 'COTE:Y3V03:spine19:para0066 to COTE:Y3V03:spine19:para0069', 'COTE:Y3V03:spine19:para0098', COTE:Y3V01:spine16:para0480 to COTE:Y3V01:spine16:para0482, COTE:Y3V01:spine16:para0488]
- id: M03
  motive: Take the whole class to Class A, and answer for it himself
  protected_interest: A class that is his work
  basis: ENACTED
  yields_to: ['M02 in Y3V03, by his own admission']
  span: {valid_from: Y1V07, valid_until: null, closed_by: null, evidence_through: Y3V03}
  evidence: ['COTE:Y1V07:spine41:para0062 to COTE:Y1V07:spine41:para0068', 'COTE:Y2V02:spine15:para0214', 'COTE:Y2V08:spine14:para0441', 'COTE:Y2V08:spine14:para0472', 'COTE:Y3V03:spine21:para0281']
- id: M04
  motive: Not be seen giving or needing kindness
  protected_interest: Standing; freedom from thanks
  basis: INFERRED
  yields_to: ['A departing equal, once (Y2V12.5)']
  span: {valid_from: Y1V07, valid_until: null, closed_by: null, evidence_through: Y2V12.5}
  evidence: ['COTE:Y1V07:spine41:para0068', 'COTE:Y1V10:spine18:para0829', 'COTE:Y2V05:spine15:para0461 to COTE:Y2V05:spine15:para0467', 'COTE:Y2V12.5:spine13:para0029 to COTE:Y2V12.5:spine13:para0032']
- id: M05
  motive: Enjoy the moment another person yields
  protected_interest: Pleasure
  basis: SELF_REPORT
  yields_to: [Loss of interest once the yielding is complete]
  span: {valid_from: Y1V07, valid_until: null, closed_by: null, evidence_through: Y1V07}
  evidence: ['COTE:Y1V07:spine10:para0017 to COTE:Y1V07:spine10:para0023', 'COTE:Y1V07:spine30:para0119 to COTE:Y1V07:spine30:para0121', 'COTE:Y1V07:spine36:para0149']
rules:
- id: R01
  revises: null
  trigger: Someone beneath him refuses to his face
  appraisal: This one is worth a look
  competing_priorities: [M05, M03]
  winning_priority: M01
  response_family: [taunts and probes for how far the refusal goes, tests with threat or a blow, keeps the person near and may grant the point while denying it is a concession]
  excludes: [quietly dropping them, punishing the refusal and forgetting it, praising the courage without a dare or a threat attached]
  counterconditions: ['The refusal obstructs an operation already running: he overrides by force', 'The person folds under the probe: interest ends']
  alternatives: [He simply values useful people, He fears a rebellion and manages it]
  characteristic_error: Mistakes people who endure in silence for people who have given in
  relationship_scope: general
  mode: MIXED
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: [Y1V06 Nishino's phone, Y2V05 Tokitō and the vote, Y2V11 Tokitō beaten and dared, Y3V01 Ibuki in council, Y3V04 Kaneda takes his collar]
  evidence: ['COTE:Y1V06:spine13:para0071 to COTE:Y1V06:spine13:para0096', 'COTE:Y2V05:spine15:para0292 to COTE:Y2V05:spine15:para0296', 'COTE:Y2V05:spine15:para0457', 'COTE:Y2V11:spine16:para0243 to COTE:Y2V11:spine16:para0258', 'COTE:Y3V01:spine16:para0715 to COTE:Y3V01:spine16:para0719', 'COTE:Y3V04:spine18:para0246 to COTE:Y3V04:spine18:para0285']
  counterevidence: ['COTE:Y1V07:spine28:para0302 to COTE:Y1V07:spine28:para0312', 'COTE:Y1V07:spine36:para0146 to COTE:Y1V07:spine36:para0149']
  disconfirmed_by: He expels or permanently freezes out an open dissenter whom he could have kept
  span: {valid_from: Y1V06, valid_until: null, closed_by: null, evidence_through: Y3V04}
  tests: []
- id: R02
  revises: null
  trigger: A person or class has visibly given way
  appraisal: Finished; now a tool or nothing
  competing_priorities: [M03]
  winning_priority: Turning to something else
  response_family: [uses them from above, forgives them as a favour, drops the hold when it no longer serves]
  excludes: [continuing to court their fear for its own sake once nothing depends on it, asking what they think]
  counterconditions: [They still hold information, They surprise him later]
  alternatives: ['Efficiency, not boredom', Mercy]
  characteristic_error: Underrates those he has filed as beaten
  relationship_scope: general
  mode: MIXED
  support_class: STRONG_GENERALIZATION
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: [Y1V06 Manabe forgiven, Y1V07 loses interest in Karuizawa once the name is out, Y2V09 Ichinose underrated]
  evidence: ['COTE:Y1V06:spine13:para0199 to COTE:Y1V06:spine13:para0205', 'COTE:Y1V07:spine36:para0126', 'COTE:Y2V09:spine18:para0222 to COTE:Y2V09:spine18:para0244']
  counterevidence: ['COTE:Y2V09.5:spine15:para0420 to COTE:Y2V09.5:spine15:para0429', 'COTE:Y1V07:spine30:para0087 to COTE:Y1V07:spine30:para0090']
  disconfirmed_by: He keeps tormenting someone who has yielded and has nothing left to give
  span: {valid_from: Y1V06, valid_until: null, closed_by: null, evidence_through: Y2V09.5}
  tests: []
- id: R03
  revises: null
  trigger: An ordinary defeat with the opponent still in reach
  appraisal: Not over yet
  competing_priorities: [M04]
  winning_priority: M02 or the next attempt
  response_family: [laughs or goes silent briefly, names the opponent's good move, may belittle the exam or his class's general ability (Y2V09), prepares an improved version of the same idea]
  excludes: [naming a follower as the cause, moral reflection]
  counterconditions: [R04 applies when the loss shows he was wholly foreseen or that he was not answered]
  alternatives: [Bravado covering distress, Indifference to losses that do not touch the main opponent]
  characteristic_error: Repairs the execution and leaves the premise alone
  relationship_scope: general
  mode: STRATEGIC_DOMINANT
  support_class: STRONG_GENERALIZATION
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: [Y1V04 after the island, Y1V05 recording, Y1V11.5 after the reproof, Y2V09 to Ichinose, Y3V03 after the duel]
  evidence: ['COTE:Y1V04:spine19:para0026 to COTE:Y1V04:spine19:para0028', 'COTE:Y1V05:spine46:para0096', 'COTE:Y1V11.5:spine14:para0906 to COTE:Y1V11.5:spine14:para0915', 'COTE:Y2V09:spine18:para0223 to COTE:Y2V09:spine18:para0242', 'COTE:Y3V03:spine21:para0281 to COTE:Y3V03:spine21:para0283']
  counterevidence: ['COTE:Y1V03:spine43:para0086 to COTE:Y1V03:spine43:para0104']
  disconfirmed_by: A normal loss leads him to abandon the aim or blame a subordinate
  span: {valid_from: Y1V03, valid_until: null, closed_by: null, evidence_through: Y3V03}
  tests: []
- id: R04
  revises: null
  trigger: A loss that shows he was fully foreseen, that the other side never really engaged, or that seems to end the contest for good (Y2V12)
  appraisal: The creed itself may be false
  competing_priorities: [M02]
  winning_priority: UNKNOWN
  response_family: [goes still, strikes himself or a wall, withdraws and thinks alone, asks whether he can win at all]
  excludes: [taking it out on followers at once, asking them for comfort, public breakdown]
  counterconditions: ['Someone he counts as an equal gives him a hard answer (Y2V12.5): he recovers faster']
  alternatives: [Exhaustion, Wounded vanity only]
  characteristic_error: Concludes that he needs a purer duel with the same man
  relationship_scope: general
  mode: ACUTE_STRESS
  support_class: STRONG_GENERALIZATION
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: [Y1V07 the morning after, Y2V12 punches his knee, Y2V12.5 farewell, Y3V01 corridor]
  evidence: ['COTE:Y1V07:spine41:para0002 to COTE:Y1V07:spine41:para0013', 'COTE:Y2V12:spine19:para0513 to COTE:Y2V12:spine19:para0519', 'COTE:Y2V12.5:spine13:para0150 to COTE:Y2V12.5:spine13:para0169', 'COTE:Y3V01:spine18:para0579 to COTE:Y3V01:spine18:para0597']
  counterevidence: []
  disconfirmed_by: Such a loss leaves him cheerful and unchanged, or he turns on his people
  span: {valid_from: Y1V07, valid_until: null, closed_by: null, evidence_through: Y3V01}
  tests: []
- id: R05
  revises: null
  trigger: A plan of his has exposed followers to punishment, or may
  appraisal: My bill
  competing_priorities: [M02, self-preservation]
  winning_priority: M03
  response_family: [claims every offence, lies or hits to make the claim hold, disposes of his money and authority briskly]
  excludes: [bargaining a share of the blame, explaining that he is protecting them, leaving them to it]
  counterconditions: [The plan itself uses one of them as the stake (Y3V04), 'His sacrifice would be pointless: he stops (Y1V07)']
  alternatives: [Pride in ending on his own terms, Class interest only, 'Tactics: in Y2V04 the narration says he keeps them unhurt so that the fight stays a one-on-one brawl, and retires to keep Hōsen away from Ayanokōji (COTE:Y2V04:spine17:para0991; COTE:Y2V04:spine17:para1000 to COTE:Y2V04:spine17:para1003)']
  characteristic_error: Forgets that the followers may refuse to be spared
  relationship_scope: general
  mode: ACUTE_STRESS
  support_class: STRONG_GENERALIZATION
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: [Y1V07 roof and staff room, Y1V11 promises to carry the guilt for the laxative, Y2V04 retires with Hōsen and sends the others back]
  evidence: ['COTE:Y1V07:spine39:para0086 to COTE:Y1V07:spine39:para0106', 'COTE:Y1V07:spine41:para0118 to COTE:Y1V07:spine41:para0134', 'COTE:Y1V11:spine19:para0336', 'COTE:Y2V04:spine17:para0986 to COTE:Y2V04:spine17:para1012']
  counterevidence: ['COTE:Y3V04:spine18:para0234', 'COTE:Y3V04:spine18:para0174 to COTE:Y3V04:spine18:para0176']
  disconfirmed_by: He lets a follower take blame for his failed plan when he could have prevented it
  span: {valid_from: Y1V07, valid_until: Y2V12.5, closed_by: Y3V04 leaves its later validity open, evidence_through: Y3V04}
  tests: []
- id: R06
  revises: null
  trigger: He has done something considerate and it may be noticed
  appraisal: Exposure
  competing_priorities: [M03]
  winning_priority: M04
  response_family: [denies it, gives a selfish reason, insults the person helped, leaves]
  excludes: [accepting thanks, naming the feeling]
  counterconditions: ['Alone with an equal who is leaving, he comes near saying it (Y2V12.5)']
  alternatives: [The selfish reason is simply true, Ayanokōji and Katsuragi read kindness into tactics]
  characteristic_error: Leaves people unsure whether they matter
  relationship_scope: general
  mode: ORDINARY_DOMINANT
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: [Y1V07 plan called scribble, Y2V05 after the vote, Y2V08 gloves, Y2V08 sits with Katsuragi, Y2V12.5 denies the grace period, Y3V02 answers Hiyori]
  evidence: ['COTE:Y1V07:spine41:para0068', 'COTE:Y2V05:spine15:para0461 to COTE:Y2V05:spine15:para0467', 'COTE:Y2V08:spine14:para0177 to COTE:Y2V08:spine14:para0190', 'COTE:Y2V08:spine15:para0322 to COTE:Y2V08:spine15:para0341', 'COTE:Y2V12.5:spine13:para0029 to COTE:Y2V12.5:spine13:para0032', 'COTE:Y3V02:spine16:para0452 to COTE:Y3V02:spine16:para0459']
  counterevidence: ['COTE:Y2V04:spine17:para0986', 'COTE:Y2V12.5:spine13:para0103 to COTE:Y2V12.5:spine13:para0104', 'COTE:Y2V09.5:spine15:para0423 to COTE:Y2V09.5:spine15:para0425']
  disconfirmed_by: He openly claims a kindness or accepts gratitude without a jeer
  span: {valid_from: Y1V07, valid_until: null, closed_by: null, evidence_through: Y3V02}
  tests: []
- id: R07
  revises: null
  trigger: Ayanokōji is within reach and a safer route to a class win exists
  appraisal: The safer route is not a win
  competing_priorities: [M03]
  winning_priority: M02
  response_family: [chooses the encounter, overrides advisers, may delay the last stroke to see an escape]
  excludes: [trading the encounter for points, letting someone else finish it]
  counterconditions: ['He judges direct victory impossible: pressure on what Ayanokōji values (R08)', 'Time to plan before a paper exam: he can hold back (Y3V01)']
  alternatives: [Tactical belief that this man is the real threat, Compulsion after defeat]
  characteristic_error: Prefers the interesting line to the winning one
  relationship_scope: [COTE_CHAR_AYANOKOJI_KIYOTAKA]
  mode: STRATEGIC_DOMINANT
  support_class: BOUNDED_EXTRAPOLATION
  maturity: OBSERVED
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: [Y3V03 opening attack and duel]
  evidence: ['COTE:Y3V03:spine17:para0029', 'COTE:Y3V03:spine19:para0057 to COTE:Y3V03:spine19:para0069', 'COTE:Y3V03:spine21:para0154 to COTE:Y3V03:spine21:para0170', 'COTE:Y3V03:spine21:para0281']
  counterevidence: ['COTE:Y3V01:spine18:para0204 to COTE:Y3V01:spine18:para0222', 'COTE:Y3V04:spine18:para0123 to COTE:Y3V04:spine18:para0128']
  disconfirmed_by: Given both, he takes the class win and lets the duel go
  span: {valid_from: Y3V01, valid_until: null, closed_by: null, evidence_through: Y3V04}
  tests: []
- id: R08
  revises: null
  trigger: He cannot win inside the rules and time is short
  appraisal: Fight outside the arena
  competing_priorities: [The harm to those used, Risk of discovery]
  winning_priority: Stopping the opponent
  response_family: ['pressure, money, staging or sabotage before the event', a hostage to what the opponent values, chooses means by effect and cost]
  excludes: [accepting an honourable narrow loss, asking his class for honest extra work as the main answer]
  counterconditions: [He has given his word to fight fairly (Y2V12), Advisers and allies refuse a means (Y2V06), 'The loss is small and he has no answer to Ayanokōji yet: he gives the exam up and studies the opponent (Y3V01; COTE:Y3V01:spine18:para0204 to COTE:Y3V01:spine18:para0223)']
  alternatives: [Contempt for his class's ability, Enjoyment of cruelty]
  characteristic_error: Assumes that visible distress means the pressure worked
  relationship_scope: general
  mode: STRATEGIC_DOMINANT
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: [Y1V05 collision, Y1V11 stalking and laxative, Y2V09 sabotage and bribes, Y3V04 bait]
  evidence: ['COTE:Y1V05:spine46:para0037 to COTE:Y1V05:spine46:para0045', 'COTE:Y1V11:spine19:para0312 to COTE:Y1V11:spine19:para0341', 'COTE:Y2V09:spine18:para0209 to COTE:Y2V09:spine18:para0242', 'COTE:Y3V04:spine18:para0123 to COTE:Y3V04:spine18:para0176']
  counterevidence: ['COTE:Y2V12:spine13:para0399 to COTE:Y2V12:spine13:para0405', 'COTE:Y2V12:spine19:para0508']
  disconfirmed_by: In a losing position with a usable foul means he repeatedly declines it
  span: {valid_from: Y1V05, valid_until: null, closed_by: null, evidence_through: Y3V04}
  tests: []
- id: R09
  revises: null
  trigger: A trusted adviser objects to a plan with a reason
  appraisal: Perhaps useful
  competing_priorities: [Command, M02]
  winning_priority: 'UNKNOWN: depends on the target'
  response_family: ['grumbles, laughs, lets the argument run', yields on means and on pace, keeps the decision and credits no one]
  excludes: [changing course because the plan is cruel, admitting on the spot that the adviser persuaded him]
  counterconditions: ['The target is Ayanokōji: overrides them in Y3V03 and Y3V04, but withdraws his plan in Y3V01', The plan is already in motion]
  alternatives: [He had doubts and wanted them voiced (Y3V01), Katsuragi's skill at phrasing]
  characteristic_error: Hears the objection as tactical and misses the moral part
  relationship_scope: [COTE_CHAR_KATSURAGI_KOHEI, COTE_CHAR_IBUKI_MIO, Kaneda]
  mode: MIXED
  support_class: STRONG_GENERALIZATION
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: [Y1V06 Kaneda, Y2V03 island pace, Y2V06 shaming plan and Ayanokōji's proposal, Y3V01 council]
  evidence: ['COTE:Y1V06:spine13:para0250 to COTE:Y1V06:spine13:para0254', 'COTE:Y2V03:spine18:para0041 to COTE:Y2V03:spine18:para0044', 'COTE:Y2V06:spine15:para0273 to COTE:Y2V06:spine15:para0277', 'COTE:Y2V06:spine15:para0307 to COTE:Y2V06:spine15:para0317', 'COTE:Y3V01:spine16:para0715 to COTE:Y3V01:spine16:para0760']
  counterevidence: ['COTE:Y3V04:spine18:para0239 to COTE:Y3V04:spine18:para0256', 'COTE:Y3V03:spine21:para0281']
  disconfirmed_by: He drops a promising plan because an adviser calls it wrong
  span: {valid_from: Y1V06, valid_until: null, closed_by: null, evidence_through: Y3V04}
  tests: []
- id: R10
  revises: null
  trigger: Someone has attacked people of his class
  appraisal: They touched what is mine
  competing_priorities: [Concentrating on the class contest]
  winning_priority: Settling it himself
  response_family: [smile stops, visits the injured with snacks and questions them, tracks the culprit for months through others, offers his body in the confrontation, may let expulsion stand in for revenge when teachers are present (Y2V07)]
  excludes: [dropping it because the school finds no proof, consoling the victims in words]
  counterconditions: [A larger exam plan needs the injured person, He caused the injury himself]
  alternatives: [Reputation, Curiosity about a strong opponent, 'They still have a use, as he says himself (COTE:Y2V03:spine18:para0086)']
  characteristic_error: Sees no contradiction with injuries he inflicted
  relationship_scope: general
  mode: MIXED
  support_class: STRONG_GENERALIZATION
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: [Y2V01 goes in when Hōsen holds Ibuki, Y2V03 to Y2V07 Komiya and Kinoshita, Y2V08 strangers in the food court]
  evidence: ['COTE:Y2V01:spine13:para0389 to COTE:Y2V01:spine13:para0393', 'COTE:Y2V03:spine18:para0060 to COTE:Y2V03:spine18:para0075', 'COTE:Y2V04.5:spine11:para0306 to COTE:Y2V04.5:spine11:para0342', 'COTE:Y2V04.5:spine15:para0405 to COTE:Y2V04.5:spine15:para0470', 'COTE:Y2V07:spine17:para0363 to COTE:Y2V07:spine17:para0377', 'COTE:Y2V08:spine14:para0558 to COTE:Y2V08:spine14:para0586']
  counterevidence: ['COTE:Y1V05:spine46:para0041 to COTE:Y1V05:spine46:para0045']
  disconfirmed_by: He learns who hurt a classmate and lets it pass for no gain
  span: {valid_from: Y2V01, valid_until: null, closed_by: null, evidence_through: Y2V08}
  tests: []
- id: R11
  revises: null
  trigger: Unstructured time, a trip, a meeting he did not call
  appraisal: Dull unless there is a match in it
  competing_priorities: [Courtesy]
  winning_priority: His own comfort
  response_family: [comes late or last, has others fetch and carry, picks a contest with the strongest person present, reads or sits alone if there is none]
  excludes: [thanking anyone for service, organising harmless group fun, small talk to fill silence]
  counterconditions: ['A majority costs him more by resisting: he goes along with a sneer (Y2V08)', 'Shiina Hiyori asks him a real question: he answers it']
  alternatives: [Deliberate display of rank, Shyness about joining]
  characteristic_error: Lets people who like him believe that he does not like them
  relationship_scope: general
  mode: ORDINARY_DOMINANT
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: [Y1V08 bath and bet, Y1V11 late to karaoke, 'Y2V08 pillow fight, skiing', Y2V09.5 hamburger, Y3V05 last to arrive]
  evidence: ['COTE:Y1V08:spine13:para0462 to COTE:Y1V08:spine13:para0504', 'COTE:Y1V11:spine19:para0222 to COTE:Y1V11:spine19:para0232', 'COTE:Y2V08:spine13:para0958 to COTE:Y2V08:spine13:para1000', 'COTE:Y2V08:spine14:para0324 to COTE:Y2V08:spine14:para0363', 'COTE:Y2V08:spine15:para0200 to COTE:Y2V08:spine15:para0203', 'COTE:Y2V09.5:spine15:para0104 to COTE:Y2V09.5:spine15:para0113', 'COTE:Y3V05:spine12:para0816 to COTE:Y3V05:spine12:para0818']
  counterevidence: ['COTE:Y3V03:spine19:para0079 to COTE:Y3V03:spine19:para0089']
  disconfirmed_by: He is seen arranging a gathering for others' pleasure or serving someone unasked
  span: {valid_from: Y1V08, valid_until: null, closed_by: null, evidence_through: Y3V05}
  tests: []
- id: R12
  revises: null
  trigger: Class victory over Ayanokōji seems to need a trusted follower as the stake
  appraisal: No mercy, as resolved
  competing_priorities: [M03, Reluctance over Shiina Hiyori, R05]
  winning_priority: M02 joined to the class result
  response_family: [hesitates briefly, lets her readiness close the gap, gives the order and forbids discussion, leaves the outcome to the opponent]
  excludes: [offering himself as the guarantor, claiming it was her idea, telling the opponent it is a bluff]
  counterconditions: [No opponent who values the person, She refuses]
  alternatives: [Pure calculation without cost to him, Shared plan in which she was an equal author (her Y3V05 wording)]
  characteristic_error: Treats consent given in advance by a subordinate as settling the matter
  relationship_scope: [COTE_CHAR_SHIINA_HIYORI, COTE_CHAR_AYANOKOJI_KIYOTAKA]
  mode: ACUTE_STRESS
  support_class: BOUNDED_EXTRAPOLATION
  maturity: OBSERVED
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: [Y3V04 bait; Y3V03 beach question as preparation]
  evidence: ['COTE:Y3V03:spine19:para0100 to COTE:Y3V03:spine19:para0107', 'COTE:Y3V04:spine18:para0157 to COTE:Y3V04:spine18:para0176', 'COTE:Y3V04:spine18:para0234 to COTE:Y3V04:spine18:para0285']
  counterevidence: ['COTE:Y3V05:spine16:para0611 to COTE:Y3V05:spine16:para0631']
  disconfirmed_by: A source passage showing that she devised the plan and he only assented, or a like case in which he puts himself up instead
  span: {valid_from: Y3V03, valid_until: null, closed_by: null, evidence_through: Y3V05}
  tests: []
knowledge:
- id: K01
  proposition: Ayanokōji is X, the hidden strategist, and stronger than he is
  state: knows
  route: Direct encounter
  from: Y1V07
  false_belief: false
  evidence: ['COTE:Y1V07:spine36:para0127', 'COTE:Y2V10:spine16:para0850 to COTE:Y2V10:spine16:para0854']
  span: {valid_from: Y1V07, valid_until: null, closed_by: null, evidence_through: Y2V10}
- id: K02
  proposition: Karuizawa Kei was bullied severely in the past
  state: knows
  route: Deduction from Manabe's group, then confrontation
  from: Y1V06
  false_belief: false
  evidence: ['COTE:Y1V07:spine30:para0094 to COTE:Y1V07:spine30:para0100']
  span: {valid_from: Y1V06, valid_until: null, closed_by: null, evidence_through: Y1V07}
- id: K03
  proposition: Ayanokōji's upbringing
  state: 'partial: knows that Sakayanagi claims to have known him as a child; no scene read shows him learning of the White Room'
  route: Sakayanagi's remark
  from: Y2V11
  false_belief: false
  evidence: ['COTE:Y2V11:spine20:para0262 to COTE:Y2V11:spine20:para0268', 'COTE:Y2V12:spine19:para0028']
  span: {valid_from: Y2V11, valid_until: null, closed_by: null, evidence_through: Y2V12}
- id: K04
  proposition: Yagami Takuya injured Komiya and Kinoshita
  state: concludes
  route: Own inquiry and records
  from: Y2V07
  false_belief: false
  evidence: ['COTE:Y2V07:spine17:para0363 to COTE:Y2V07:spine17:para0377']
  span: {valid_from: Y2V07, valid_until: null, closed_by: null, evidence_through: Y2V07}
- id: K05
  proposition: Sakayanagi let the match go because of the message he carried
  state: knows
  route: Present at the match; discusses it with her
  from: Y2V12
  false_belief: false
  evidence: ['COTE:Y2V12.5:spine13:para0111 to COTE:Y2V12.5:spine13:para0113']
  span: {valid_from: Y2V12, valid_until: null, closed_by: null, evidence_through: Y2V12.5}
- id: K06
  proposition: Hiyori's feeling for Ayanokōji is more than friendship
  state: knows
  route: Observation
  from: Y3V02
  false_belief: false
  evidence: ['COTE:Y3V02:spine16:para0411 to COTE:Y3V02:spine16:para0412', 'COTE:Y3V02:spine16:para0457 to COTE:Y3V02:spine16:para0460']
  span: {valid_from: Y3V02, valid_until: null, closed_by: null, evidence_through: Y3V02}
- id: K07
  proposition: Ayanokōji would give up a result to save Hiyori
  state: believes; confirmed by the outcome
  route: Watching his gaze; inference
  from: Y3V04
  false_belief: false
  evidence: ['COTE:Y3V04:spine12:para0430 to COTE:Y3V04:spine12:para0436', 'COTE:Y3V04:spine18:para0212', 'COTE:Y3V04:spine18:para0275 to COTE:Y3V04:spine18:para0281']
  span: {valid_from: Y3V04, valid_until: null, closed_by: null, evidence_through: Y3V04}
- id: K08
  proposition: Ichinose's class was collapsing under his sabotage in the Y2V09 exam
  state: believed, then corrected
  route: Reports from Ishizaki and others
  from: Y2V09
  false_belief: true
  evidence: ['COTE:Y2V09:spine18:para0224 to COTE:Y2V09:spine18:para0227']
  span: {valid_from: Y2V09, valid_until: Y2V09, closed_by: "Y2V09: Ichinose's result and their meeting", evidence_through: Y2V09}
relationships:
- id: D01
  toward: COTE_CHAR_AYANOKOJI_KIYOTAKA
  trust: Trusts his ability completely and his words very little
  leverage_and_dependence: Needs him as the opponent who makes a win worth having; carries his messages against his own interest once (Y2V12)
  disclosure: Admits the defeat openly; hides hesitation behind orders to fetch water (Y2V08)
  refusal_capacity: In Y2V08 ends their old bargain so as to be free to fight
  modifies: ['R07: overrides advisers (Y3V03)', R03 becomes R04 when he is foreseen]
  span: {valid_from: Y1V07, valid_until: null, closed_by: null, evidence_through: Y3V03}
  evidence: ['COTE:Y1V07:spine36:para0127', 'COTE:Y1V11.5:spine14:para0829 to COTE:Y1V11.5:spine14:para0834', 'COTE:Y2V08:spine14:para0457 to COTE:Y2V08:spine14:para0480', 'COTE:Y2V08:spine15:para0334', 'COTE:Y2V10:spine16:para0841 to COTE:Y2V10:spine16:para0863']
- id: D02
  toward: COTE_CHAR_SHIINA_HIYORI
  trust: High; relies on her judgment and nerve
  leverage_and_dependence: Her willingness is his resource, and he uses it (Y3V04); she has no veto
  disclosure: Does not press her about Ayanokōji; whether from consideration or because he already knows is left open (Y3V02)
  refusal_capacity: He does not refuse her terms in Y3V04
  modifies: ['R06: more careful with her than with others', R12]
  span: {valid_from: Y1V07, valid_until: null, closed_by: null, evidence_through: Y3V04}
  evidence: ['COTE:Y1V07:spine28:para0056 to COTE:Y1V07:spine28:para0076', 'COTE:Y3V02:spine16:para0411 to COTE:Y3V02:spine16:para0461', 'COTE:Y3V03:spine19:para0079 to COTE:Y3V03:spine19:para0107', 'COTE:Y3V04:spine18:para0162 to COTE:Y3V04:spine18:para0176']
- id: D03
  toward: COTE_CHAR_IBUKI_MIO
  trust: Trusts her hatred and her honesty
  leverage_and_dependence: Uses her fighting; hits her in Y1; gives her his money as someone who will not be sentimental (Y1V10)
  disclosure: Banter; tells Ayanokōji and not her that she was right (Y3V03)
  refusal_capacity: Overrules her at will and hears her out by Y3
  modifies: ['R01: standing licence to object']
  span: {valid_from: Y1V03, valid_until: null, closed_by: null, evidence_through: Y3V03}
  evidence: ['COTE:Y1V03:spine37:para0222 to COTE:Y1V03:spine37:para0224', 'COTE:Y1V07:spine36:para0146 to COTE:Y1V07:spine36:para0149', 'COTE:Y1V10:spine17:para0128 to COTE:Y1V10:spine17:para0155', 'COTE:Y3V01:spine16:para0717 to COTE:Y3V01:spine16:para0719', 'COTE:Y3V03:spine21:para0281']
- id: D04
  toward: COTE_CHAR_ISHIZAKI_DAICHI
  trust: Trusts his loyalty, not his judgment
  leverage_and_dependence: Constant use as legs and voice; Ishizaki's refusal to be spared once kept him in school (Y1V07)
  disclosure: Orders and jeers; thanks nearly absent
  refusal_capacity: Complete, except that he could not make him stay out of the withdrawal (Y1V07)
  modifies: ['R05: hits him to shield him', 'R11: service expected']
  span: {valid_from: Y1V07, valid_until: null, closed_by: null, evidence_through: Y3V02}
  evidence: ['COTE:Y1V07:spine41:para0124 to COTE:Y1V07:spine41:para0134', 'COTE:Y1V07:spine41:para0161 to COTE:Y1V07:spine41:para0174', 'COTE:Y2V04.5:spine11:para0131 to COTE:Y2V04.5:spine11:para0136', 'COTE:Y3V02:spine16:para0419 to COTE:Y3V02:spine16:para0422']
- id: D05
  toward: COTE_CHAR_YAMADA_ALBERT
  trust: High
  leverage_and_dependence: Knows Albert could beat him and serves by choice
  disclosure: Plain about Albert's strength
  refusal_capacity: No refusal by either is shown after Y1
  modifies: [Less taunting than with others]
  span: {valid_from: Y1V06, valid_until: null, closed_by: null, evidence_through: Y2V04}
  evidence: ['COTE:Y1V06:spine13:para0183 to COTE:Y1V06:spine13:para0185', 'COTE:Y2V04:spine17:para0964 to COTE:Y2V04:spine17:para0970']
- id: D06
  toward: COTE_CHAR_KATSURAGI_KOHEI
  trust: High for judgment and good faith
  leverage_and_dependence: Paid twenty million points for him, largely other people's; leaves the class to him when he retires (Y2V04)
  disclosure: Shares the truth about Ayanokōji and secret plans
  refusal_capacity: Can be stopped by him on pace and means
  modifies: ['R09: main addressee', 'R06: mocks him while keeping him company']
  span: {valid_from: Y2V02, valid_until: null, closed_by: null, evidence_through: Y2V08}
  evidence: ['COTE:Y2V02:spine15:para0180 to COTE:Y2V02:spine15:para0230', 'COTE:Y2V03:spine18:para0041 to COTE:Y2V03:spine18:para0053', 'COTE:Y2V04.5:spine14:para0599 to COTE:Y2V04.5:spine14:para0601', 'COTE:Y2V08:spine15:para0322 to COTE:Y2V08:spine15:para0344']
- id: D07
  toward: COTE_CHAR_HORIKITA_SUZUNE
  trust: From Y2V06 limited, contractual, growing
  leverage_and_dependence: Tried to break her in Y1; staged a public break with her in Y2V07
  disclosure: Withholds his reason for accepting her pact (Y2V06)
  refusal_capacity: Refuses freely; accepts when the idea is hers
  modifies: [Uses her given name without leave]
  span: {valid_from: Y1V04, valid_until: null, closed_by: null, evidence_through: Y2V07}
  evidence: ['COTE:Y1V04:spine19:para0034 to COTE:Y1V04:spine19:para0041', 'COTE:Y1V05:spine46:para0034 to COTE:Y1V05:spine46:para0045', 'COTE:Y2V06:spine15:para0226 to COTE:Y2V06:spine15:para0240', 'COTE:Y2V07:spine18:para0117 to COTE:Y2V07:spine18:para0133']
- id: D08
  toward: COTE_CHAR_SAKAYANAGI_ARISU
  trust: None as an ally; full as a judge of him (Y2V12.5)
  leverage_and_dependence: Saved up as the last treat in Y1; loses to her in all but result (Y2V12)
  disclosure: Brings her the confusion he shows no one else (Y2V12.5)
  refusal_capacity: Declines her first answers, takes her advice (Y2V12.5)
  modifies: ['R04: recovers through her', R06 loosens]
  span: {valid_from: Y1V04, valid_until: Y2V12.5, closed_by: "Y2V12.5: She leaves the school", evidence_through: Y2V12.5}
  evidence: ['COTE:Y1V04:spine19:para0047 to COTE:Y1V04:spine19:para0048', 'COTE:Y2V12:spine19:para0401 to COTE:Y2V12:spine19:para0423', 'COTE:Y2V12.5:spine13:para0103 to COTE:Y2V12.5:spine13:para0184', 'COTE:Y2V12.5:spine13:para0235 to COTE:Y2V12.5:spine13:para0238']
- id: D09
  toward: COTE_CHAR_ICHINOSE_HONAMI
  trust: None
  leverage_and_dependence: Prey until Y2V09; then something he would sooner not be drawn against
  disclosure: Threatens openly
  refusal_capacity: UNKNOWN
  modifies: [R02 corrected by her resistance (Y2V09)]
  span: {valid_from: Y1V11, valid_until: null, closed_by: null, evidence_through: Y2V09}
  evidence: ['COTE:Y1V11:spine19:para0273 to COTE:Y1V11:spine19:para0275', 'COTE:Y2V09:spine18:para0244', 'COTE:Y2V09:spine18:para0280 to COTE:Y2V09:spine18:para0321']
- id: D10
  toward: COTE_CHAR_KARUIZAWA_KEI
  trust: None
  leverage_and_dependence: Victim of his interrogation; she asks for an apology in Y2V06 and he refuses (Y2V07)
  disclosure: Tells her during it that he is impressed
  refusal_capacity: Her refusal defeats his method
  modifies: [R01 without any protective effect]
  span: {valid_from: Y1V07, valid_until: null, closed_by: null, evidence_through: Y2V07}
  evidence: ['COTE:Y1V07:spine30:para0069 to COTE:Y1V07:spine30:para0125', 'COTE:Y1V07:spine32:para0171 to COTE:Y1V07:spine32:para0200', 'COTE:Y2V06:spine15:para0497 to COTE:Y2V06:spine15:para0503', 'COTE:Y2V07:spine14:para0280 to COTE:Y2V07:spine14:para0284']
- id: D11
  toward: COTE_CHAR_KUSHIDA_KIKYO
  trust: None
  leverage_and_dependence: Holds her secret as a weapon; shelves it in Y2V08 because Ayanokōji has a counter ready, not from mercy
  disclosure: Not interested in her past
  refusal_capacity: UNKNOWN
  modifies: ['R02 does not cover Y2V08: she resists, and he drops the threat only because Ayanokōji blocks it', 'Address is no signal: 櫛田 also occurs in Y1V05 and earlier in Y2V08']
  span: {valid_from: Y1V05, valid_until: null, closed_by: null, evidence_through: Y2V08}
  evidence: ['COTE:Y1V06:spine16:para0501', 'COTE:Y1V06:spine16:para0552', 'COTE:Y2V08:spine15:para0415 to COTE:Y2V08:spine15:para0419']
- id: D12
  toward: COTE_CHAR_SUDO_KEN
  trust: None
  leverage_and_dependence: Baits and injures him to disrupt Horikita's class
  disclosure: None
  refusal_capacity: UNKNOWN
  modifies: []
  span: {valid_from: Y1V05, valid_until: null, closed_by: null, evidence_through: Y1V05}
  evidence: ['COTE:Y1V05:spine28:para0214 to COTE:Y1V05:spine28:para0225']
- id: D13
  toward: COTE_CHAR_HASHIMOTO_MASAYOSHI
  trust: None; finds him neither likeable nor hateful
  leverage_and_dependence: Mutual use
  disclosure: Lets him talk; laughs at his double dealing
  refusal_capacity: Shoves him aside in Y3
  modifies: []
  span: {valid_from: Y1V08, valid_until: null, closed_by: null, evidence_through: Y3V01}
  evidence: ['COTE:Y1V08:spine16:para0274 to COTE:Y1V08:spine16:para0288', 'COTE:Y1V11.5:spine14:para0676 to COTE:Y1V11.5:spine14:para0680', 'COTE:Y3V01:spine18:para0446 to COTE:Y3V01:spine18:para0447']
ordinary_life:
- id: P01
  item: Arrives late, or last
  category: REPEATED_VOLUNTARY_CHOICE
  audience_and_constraint: Followers and rivals alike
  occurrences: [Y1V11 karaoke, Y2V06 meeting, Y2V09.5 New Year, 'Y3V05 café, last though on time']
  evidence: ['COTE:Y1V11:spine19:para0211 to COTE:Y1V11:spine19:para0226', 'COTE:Y2V06:spine15:para0032', 'COTE:Y2V09.5:spine15:para0104 to COTE:Y2V09.5:spine15:para0107', 'COTE:Y3V05:spine12:para0816 to COTE:Y3V05:spine12:para0818']
  span: {valid_from: Y1V11, valid_until: null, closed_by: null, evidence_through: Y3V05}
- id: P02
  item: Cold or sparkling water, brought by someone else
  category: REPEATED_VOLUNTARY_CHOICE
  audience_and_constraint: Orders or a glance; followers and rivals
  occurrences: [Y1V03, Y1V11, Y2V01, Y2V08, Y2V12]
  evidence: ['COTE:Y1V03:spine21:para0167 to COTE:Y1V03:spine21:para0177', 'COTE:Y1V11:spine19:para0232', 'COTE:Y2V01:spine14:para0694', 'COTE:Y2V08:spine15:para0334', 'COTE:Y2V12:spine19:para0329 to COTE:Y2V12:spine19:para0330']
  span: {valid_from: Y1V03, valid_until: null, closed_by: null, evidence_through: Y2V12}
- id: P03
  item: 'Books when idle: browsing the scholarly shelves, reading a literary novel from the library'
  category: REPEATED_VOLUNTARY_CHOICE
  audience_and_constraint: Alone; two sightings during his months without office; no title or verdict given
  occurrences: [Y1V07.5 bookshop, Y1V10 café]
  evidence: ['COTE:Y1V07.5:spine12:para0797 to COTE:Y1V07.5:spine12:para0806', 'COTE:Y1V10:spine13:para0536 to COTE:Y1V10:spine13:para0539']
  span: {valid_from: Y1V07.5, valid_until: null, closed_by: null, evidence_through: Y1V10}
- id: P04
  item: Does not like stories with gloomy openings
  category: EXPLICIT_PREFERENCE
  audience_and_constraint: Said to Shiina Hiyori, who asked
  occurrences: [Y3V03]
  evidence: ['COTE:Y3V03:spine19:para0086 to COTE:Y3V03:spine19:para0089']
  span: {valid_from: Y3V03, valid_until: null, closed_by: null, evidence_through: Y3V03}
- id: P05
  item: Karaoke rooms as council chamber
  category: REPEATED_VOLUNTARY_CHOICE
  audience_and_constraint: Privacy; no scene read shows him singing
  occurrences: [Y1V11, Y2V01, Y2V06, Y3V01, Y3V02]
  evidence: ['COTE:Y3V01:spine16:para0638 to COTE:Y3V01:spine16:para0640', 'COTE:Y3V02:spine16:para0385']
  span: {valid_from: Y1V11, valid_until: null, closed_by: null, evidence_through: Y3V02}
- id: P06
  item: Baths
  category: SITUATIONAL_CHOICE
  audience_and_constraint: Shared facilities on camp and trip; also at home before Ibuki's visit
  occurrences: [Y1V08, Y1V10, Y2V08]
  evidence: ['COTE:Y1V08:spine13:para0462', 'COTE:Y1V10:spine17:para0118 to COTE:Y1V10:spine17:para0122', 'COTE:Y2V08:spine13:para0482']
  span: {valid_from: Y1V08, valid_until: null, closed_by: null, evidence_through: Y2V08}
- id: P07
  item: 'Physical contests for their own sake: skiing, pillow fight'
  category: REPEATED_VOLUNTARY_CHOICE
  audience_and_constraint: With Kitō Hayato of Class A, assigned to the same group
  occurrences: [Y2V08 twice]
  evidence: ['COTE:Y2V08:spine13:para0958 to COTE:Y2V08:spine13:para1000', 'COTE:Y2V08:spine14:para0324 to COTE:Y2V08:spine14:para0363']
  span: {valid_from: Y2V08, valid_until: null, closed_by: null, evidence_through: Y2V08}
- id: P08
  item: Hamburgers
  category: SITUATIONAL_CHOICE
  audience_and_constraint: What was at hand
  occurrences: [Y2V08, Y2V09.5]
  evidence: ['COTE:Y2V08:spine14:para0401', 'COTE:Y2V09.5:spine15:para0104 to COTE:Y2V09.5:spine15:para0113']
  span: {valid_from: Y2V08, valid_until: null, closed_by: null, evidence_through: Y2V09.5}
- id: P09
  item: Spends little on himself
  category: REPEATED_VOLUNTARY_CHOICE
  audience_and_constraint: Inferred from a few days when he expected to be expelled
  occurrences: [Y1V10]
  evidence: ['COTE:Y1V10:spine17:para0138 to COTE:Y1V10:spine17:para0139']
  span: {valid_from: Y1V10, valid_until: null, closed_by: null, evidence_through: Y1V10}
- id: P10
  item: Various small objects in his room
  category: UNKNOWN
  audience_and_constraint: Seen by Ibuki once; kind and meaning not stated
  occurrences: [Y1V10]
  evidence: ['COTE:Y1V10:spine17:para0125']
  span: {valid_from: Y1V10, valid_until: null, closed_by: null, evidence_through: Y1V10}
- id: P11
  item: Goes along with sightseeing
  category: ACCOMMODATION
  audience_and_constraint: Outvoted, with a study day as the alternative
  occurrences: [Y2V08]
  evidence: ['COTE:Y2V08:spine15:para0191 to COTE:Y2V08:spine15:para0206']
  span: {valid_from: Y2V08, valid_until: null, closed_by: null, evidence_through: Y2V08}
written_speech:
- id: V01
  recipient_or_mode: Followers
  self_reference: 俺
  address: おまえ, テメェ, おまえら; surname
  register: Lazy command, mock favour (〜てやる), rough contractions; laugh written クク
  under_stress: Shorter; bare orders
  would_be_wrong: [plain thanks, polite forms, long pep talk]
  voice_coverage: A
  voice_permission: VOICE_REALIZATION_BOUNDED
  voice_note: "Bounded new dialogue in ordinary and strategic scenes"
  evidence: ['COTE:Y1V03:spine21:para0167', 'COTE:Y1V05:spine28:para0334', 'COTE:Y2V04:spine17:para0986', 'COTE:Y3V01:spine16:para0719']
  span: {valid_from: Y1V03, valid_until: null, closed_by: null, evidence_through: Y3V01}
- id: V02
  recipient_or_mode: Shiina Hiyori
  self_reference: 俺
  address: ひより in Y1V06 and Y1V07; 椎名 from Y1V11 onward in the address found; おまえ
  register: Same roughness, slower, answers questions
  under_stress: Breaks off, then a clipped order
  would_be_wrong: [ひより in Year 3, tender phrasing, apology]
  voice_coverage: B
  voice_permission: VOICE_REALIZATION_BOUNDED
  voice_note: "Bounded; paraphrase the unprinted instructions of Y3V04"
  evidence: ['COTE:Y1V06:spine15:para0103', 'COTE:Y1V11:spine19:para0269', 'COTE:Y3V03:spine19:para0073 to COTE:Y3V03:spine19:para0107', 'COTE:Y3V04:spine18:para0165 to COTE:Y3V04:spine18:para0176']
  span: {valid_from: Y1V06, valid_until: null, closed_by: null, evidence_through: Y3V04}
- id: V03
  recipient_or_mode: Horikita Suzune
  self_reference: 俺
  address: 鈴音; sarcastic talk of dates in Y2V06
  register: Leering provocation; business terms when a deal is real
  under_stress: Goes flat and demands an answer
  would_be_wrong: [堀北さん, open approval]
  voice_coverage: A
  voice_permission: VOICE_REALIZATION_BOUNDED
  evidence: ['COTE:Y1V04:spine19:para0037 to COTE:Y1V04:spine19:para0041', 'COTE:Y2V06:spine15:para0032', 'COTE:Y2V06:spine15:para0226 to COTE:Y2V06:spine15:para0239']
  span: {valid_from: Y1V04, valid_until: null, closed_by: null, evidence_through: Y2V06}
- id: V04
  recipient_or_mode: Ayanokōji
  self_reference: 俺
  address: 綾小路; おまえ as the usual second person, テメェ when jeering or pressing him; 金魚の糞 in public in Y1
  register: Amused aggression; more candid than with anyone else in school
  under_stress: Smile stops; accuses or confesses in one line
  would_be_wrong: [fear stated plainly, friendship named]
  voice_coverage: A
  voice_permission: VOICE_REALIZATION_BOUNDED
  evidence: ['COTE:Y1V07:spine39:para0065 to COTE:Y1V07:spine39:para0081', 'COTE:Y1V10:spine13:para0538', 'COTE:Y2V08:spine14:para0457', 'COTE:Y3V03:spine21:para0154 to COTE:Y3V03:spine21:para0168', 'COTE:Y3V03:spine21:para0281 to COTE:Y3V03:spine21:para0283', COTE:Y1V07.5:spine13:para0105, COTE:Y1V07.5:spine13:para0109, COTE:Y2V08:spine14:para0190 to COTE:Y2V08:spine14:para0194, COTE:Y2V08:spine14:para0457, COTE:Y3V01:spine16:para0480, COTE:Y3V01:spine16:para0488, COTE:Y3V03:spine21:para0154, COTE:Y3V03:spine21:para0283]
  span: {valid_from: Y1V07, valid_until: null, closed_by: null, evidence_through: Y3V03}
- id: V05
  recipient_or_mode: Teachers and seniors
  self_reference: 俺
  address: 坂上, センコー; 堀北『先輩』 in mockery
  register: No honorific in earnest
  under_stress: Same
  would_be_wrong: [です・ます in earnest]
  voice_coverage: B
  voice_permission: VOICE_REALIZATION_BOUNDED
  evidence: ['COTE:Y1V07:spine41:para0089', 'COTE:Y1V07.5:spine13:para0291', 'COTE:Y2V07:spine17:para0377']
  span: {valid_from: Y1V07, valid_until: null, closed_by: null, evidence_through: Y2V07}
- id: V06
  recipient_or_mode: Interior
  self_reference: 俺 in his own narration (one オレ in print)
  address: Others by surname; コマ for useful people
  register: Dry, reflective, definitional; from Y2V10 self-interrupting with いや
  under_stress: Questions without answers
  would_be_wrong: [gloating to himself at length, therapeutic vocabulary]
  voice_coverage: A
  voice_permission: VOICE_PARAPHRASE_ONLY
  voice_note: "Close paraphrase preferred"
  evidence: ['COTE:Y1V07:spine10:para0002 to COTE:Y1V07:spine10:para0038', 'COTE:Y1V07:spine41:para0004 to COTE:Y1V07:spine41:para0013', 'COTE:Y2V10:spine16:para0841 to COTE:Y2V10:spine16:para0863', 'COTE:Y3V03:spine19:para0066 to COTE:Y3V03:spine19:para0069']
  span: {valid_from: Y1V07, valid_until: null, closed_by: null, evidence_through: Y3V03}
abilities:
- id: A01
  capacity: Reads fear, pride and small resistances quickly
  demonstrated: true
  limits: Poor with people who hide distress or its absence
  willingness: Always
  evidence: ['COTE:Y1V06:spine13:para0199 to COTE:Y1V06:spine13:para0201', 'COTE:Y2V02:spine15:para0176 to COTE:Y2V02:spine15:para0183', 'COTE:Y2V09:spine18:para0222 to COTE:Y2V09:spine18:para0227']
  span: {valid_from: Y1V06, valid_until: null, closed_by: null, evidence_through: Y2V09}
- id: A02
  capacity: Endures pain and hardship
  demonstrated: true
  limits: 'Not the strongest fighter: Albert, Hōsen and Ayanokōji are stronger'
  willingness: Spends himself readily
  evidence: ['COTE:Y1V03:spine43:para0046', 'COTE:Y2V04:spine17:para0877 to COTE:Y2V04:spine17:para0881', 'COTE:Y2V04:spine17:para0964']
  span: {valid_from: Y1V03, valid_until: null, closed_by: null, evidence_through: Y2V04}
- id: A03
  capacity: Fraud, staging and indirect pressure
  demonstrated: true
  limits: Can be foreseen by Ayanokōji and Sakayanagi
  willingness: High; suspended by his own vow in Y2V12
  evidence: ['COTE:Y1V03:spine37:para0220 to COTE:Y1V03:spine37:para0224', 'COTE:Y1V05:spine46:para0037 to COTE:Y1V05:spine46:para0045', 'COTE:Y2V07:spine18:para0117 to COTE:Y2V07:spine18:para0133', 'COTE:Y3V01:spine18:para0579 to COTE:Y3V01:spine18:para0581']
  span: {valid_from: Y1V03, valid_until: null, closed_by: null, evidence_through: Y3V01}
- id: A04
  capacity: Commands and lifts a class at short notice
  demonstrated: true
  limits: Leaves its general ability little improved; study is resisted by him in Y1 and Y2
  willingness: Willing to order, reluctant to teach
  evidence: ['COTE:Y1V05:spine28:para0309 to COTE:Y1V05:spine28:para0335', 'COTE:Y2V10:spine17:para0252 to COTE:Y2V10:spine17:para0259']
  span: {valid_from: Y1V05, valid_until: null, closed_by: null, evidence_through: Y2V10}
- id: A05
  capacity: Gathers and bargains with large sums
  demonstrated: true
  limits: Others in the class supply part of it
  willingness: Spends without attachment
  evidence: ['COTE:Y1V07.5:spine13:para0166 to COTE:Y1V07.5:spine13:para0190', 'COTE:Y2V02:spine15:para0195 to COTE:Y2V02:spine15:para0216']
  span: {valid_from: Y1V07.5, valid_until: null, closed_by: null, evidence_through: Y2V02}
stress:
- load: Total defeat by an opponent who feels nothing
  observed_change: Face contorts; then silence, calculation, surrender of office
  recovery: About three months apart, then return for the last exam of Y1
  singular: true
  evidence: ['COTE:Y1V07:spine36:para0447 to COTE:Y1V07:spine36:para0459', 'COTE:Y1V07:spine39:para0067 to COTE:Y1V07:spine39:para0106', 'COTE:Y1V11:spine18:para0065 to COTE:Y1V11:spine18:para0095']
  span: {valid_from: Y1V07, valid_until: null, closed_by: null, evidence_through: Y1V11}
- load: A win he did not earn
  observed_change: Cannot find words; praises his opponent over himself
  recovery: Hard advice from Sakayanagi; leaves with a one-year aim
  singular: true
  evidence: ['COTE:Y2V12.5:spine13:para0043 to COTE:Y2V12.5:spine13:para0184', 'COTE:Y2V12.5:spine13:para0232 to COTE:Y2V12.5:spine13:para0239']
  span: {valid_from: Y2V12.5, valid_until: null, closed_by: null, evidence_through: Y2V12.5}
- load: Being foreseen after he thought he had learned restraint
  observed_change: Punches a wall; doubts he can win alone
  recovery: 'Partial: keeps planning, consults more, fixation grows'
  singular: false
  evidence: ['COTE:Y3V01:spine18:para0579 to COTE:Y3V01:spine18:para0597', 'COTE:Y3V03:spine19:para0054 to COTE:Y3V03:spine19:para0069']
  span: {valid_from: Y3V01, valid_until: null, closed_by: null, evidence_through: Y3V03}
- load: Ordering Hiyori to stand as bait
  observed_change: Words catch; a broken-off sentence
  recovery: Immediate, by giving the order; aftermath not shown
  singular: true
  evidence: ['COTE:Y3V04:spine18:para0162 to COTE:Y3V04:spine18:para0171']
  span: {valid_from: Y3V04, valid_until: null, closed_by: null, evidence_through: Y3V04}
negative_constraints:
- id: N01
  unlikely: Shifting blame for his failed plan to a follower
  basis: REPEATED_CHOICE_AGAINST
  scope: Y1 and Y2; not tested by failure in Y3
  evidence: ['COTE:Y1V07:spine41:para0118 to COTE:Y1V07:spine41:para0134', 'COTE:Y1V11:spine19:para0336', 'COTE:Y2V04:spine17:para0986 to COTE:Y2V04:spine17:para1012']
  span: {valid_from: Y1V07, valid_until: null, closed_by: null, evidence_through: Y2V04}
- id: N02
  unlikely: Accepting thanks or claiming a good deed
  basis: AVERSION
  scope: General
  evidence: ['COTE:Y1V10:spine18:para0829', 'COTE:Y2V05:spine15:para0461 to COTE:Y2V05:spine15:para0467', 'COTE:Y2V12.5:spine13:para0029 to COTE:Y2V12.5:spine13:para0032']
  span: {valid_from: Y1V10, valid_until: null, closed_by: null, evidence_through: Y2V12.5}
- id: N03
  unlikely: Begging to be spared, or asking for votes
  basis: REPEATED_CHOICE_AGAINST
  scope: Expulsion vote of Y1V10
  evidence: ['COTE:Y1V10:spine13:para0544 to COTE:Y1V10:spine13:para0547', 'COTE:Y1V10:spine17:para0138', 'COTE:Y1V10:spine18:para0829']
  span: {valid_from: Y1V10, valid_until: null, closed_by: null, evidence_through: Y1V10}
- id: N04
  unlikely: Sincere apology
  basis: AVERSION
  scope: Followers' settled expectation, and one demand from a victim refused with a kick to the messenger
  evidence: ['COTE:Y2V06:spine15:para0497 to COTE:Y2V06:spine15:para0503', 'COTE:Y2V07:spine14:para0282 to COTE:Y2V07:spine14:para0284']
  span: {valid_from: Y2V06, valid_until: null, closed_by: null, evidence_through: Y2V07}
- id: N05
  unlikely: Expelling Tokitō when he could
  basis: REPEATED_CHOICE_AGAINST
  scope: Tokitō; Y2
  evidence: ['COTE:Y2V05:spine15:para0408 to COTE:Y2V05:spine15:para0424', 'COTE:Y2V12:spine19:para0296 to COTE:Y2V12:spine19:para0300']
  span: {valid_from: Y2V05, valid_until: null, closed_by: null, evidence_through: Y2V12}
- id: N06
  unlikely: Easing off because a victim has earned his respect
  basis: REPEATED_CHOICE_AGAINST
  scope: Operations in progress
  evidence: ['COTE:Y1V07:spine30:para0094 to COTE:Y1V07:spine30:para0121', 'COTE:Y2V11:spine16:para0222 to COTE:Y2V11:spine16:para0226']
  span: {valid_from: Y1V07, valid_until: null, closed_by: null, evidence_through: Y2V11}
- id: N07
  unlikely: Explaining a brutal order to those who object
  basis: REFUSAL
  scope: Y3V04; Kaneda and Hirata
  evidence: ['COTE:Y3V04:spine18:para0244 to COTE:Y3V04:spine18:para0256', 'COTE:Y3V04:spine18:para0277 to COTE:Y3V04:spine18:para0278']
  span: {valid_from: Y3V04, valid_until: null, closed_by: null, evidence_through: Y3V04}
counterexamples:
- id: X01
  against: R01
  conduct: Ishizaki seldom resists, yet he likes and keeps him close
  resolution: Ordinary attachment that the main thesis does not generate; recorded, not explained away
  evidence: ['COTE:Y1V11.5:spine14:para0678', 'COTE:Y3V02:spine16:para0419 to COTE:Y3V02:spine16:para0422']
  span: {valid_from: Y1V11.5, valid_until: null, closed_by: null, evidence_through: Y3V02}
- id: X02
  against: R05
  conduct: In Y3V04 the stake is Hiyori, not himself
  resolution: Rule closed at Y2V12.5 pending a failed plan in Y3
  evidence: ['COTE:Y3V04:spine18:para0234', 'COTE:Y3V04:spine18:para0280 to COTE:Y3V04:spine18:para0281']
  span: {valid_from: Y3V04, valid_until: null, closed_by: null, evidence_through: Y3V04}
- id: X03
  against: R08
  conduct: Vows to beat Sakayanagi fairly and keeps to it
  resolution: One-off; tied to wanting this win to count
  evidence: ['COTE:Y2V12:spine13:para0399 to COTE:Y2V12:spine13:para0405', 'COTE:Y2V12:spine19:para0508']
  span: {valid_from: Y2V12, valid_until: null, closed_by: null, evidence_through: Y2V12}
- id: X04
  against: R10
  conduct: He injured Kinoshita himself, and in Y2V07 pursues the person who injured her
  resolution: He objects to others' claim on his people more than to the injury; inference
  evidence: ['COTE:Y1V05:spine46:para0041 to COTE:Y1V05:spine46:para0045', 'COTE:Y2V07:spine17:para0377']
  span: {valid_from: Y1V05, valid_until: null, closed_by: null, evidence_through: Y2V07}
- id: X05
  against: R07
  conduct: Throws the first exam against Ayanokōji's class rather than fight it out
  resolution: A deliberate new restraint, foreseen by Ayanokōji and followed by relapse
  evidence: ['COTE:Y3V01:spine18:para0204 to COTE:Y3V01:spine18:para0222']
  span: {valid_from: Y3V01, valid_until: null, closed_by: null, evidence_through: Y3V01}
- id: X06
  against: R06
  conduct: Tells Ishizaki and Albert they did well
  resolution: Nearest thing to open thanks; phrased from above
  evidence: ['COTE:Y2V04:spine17:para0986']
  span: {valid_from: Y2V04, valid_until: null, closed_by: null, evidence_through: Y2V04}
scenario_permissions:
- domain: Canonical encounter
  permission: CONTEXT_ANCHORED
  voice_permission: VOICE_REALIZATION_BOUNDED
  voice_note: "Bounded new dialogue with a named selector"
  reason: Voice is dense in all three years; conduct differs before the roof, after it, and in Y3
  span: {valid_from: Y1V03, valid_until: null, closed_by: null, evidence_through: Y3V05}
- domain: Ordinary social
  permission: PORTABLE_BOUNDED
  voice_permission: VOICE_REALIZATION_BOUNDED
  reason: Repeated habits of lateness, service, contests and concealed attention
  span: {valid_from: Y1V03, valid_until: null, closed_by: null, evidence_through: Y3V05}
- domain: High-stakes strategy
  permission: CONTEXT_ANCHORED
  voice_permission: VOICE_REALIZATION_BOUNDED
  reason: Means and advisers well shown; behaviour when a trusted follower is actually lost is unknown
  span: {valid_from: Y1V03, valid_until: null, closed_by: null, evidence_through: Y3V05}
- domain: Follower's loss through his plan
  permission: ABSTAIN_CHARACTER_SPECIFIC
  voice_permission: VOICE_ABSTAIN
  voice_note: "None"
  reason: Never tested; Y3V04 ended in rescue
  span: {valid_from: Y1V03, valid_until: null, closed_by: null, evidence_through: Y3V05}
- domain: Intimate or romantic
  permission: ABSTAIN_CHARACTER_SPECIFIC
  voice_permission: VOICE_ABSTAIN
  voice_note: "None"
  reason: No romance depicted; sexual scenarios with students are refused outright
  span: {valid_from: Y1V03, valid_until: null, closed_by: null, evidence_through: Y3V05}
- domain: Cross-setting transfer
  permission: STRUCTURAL_ONLY
  voice_permission: VOICE_PARAPHRASE_ONLY
  voice_note: "Paraphrase only"
  reason: Life outside the school rests on a childhood summary and one brawl
  span: {valid_from: Y1V03, valid_until: null, closed_by: null, evidence_through: Y3V05}
abstention:
- question: What exactly did Hiyori ask for, and when, in the Y3V04 bait?
  missing_evidence: The instructions are elided; he refuses to date his decision; her Y3V05 wording fits plan, role or terms
  gate: null
  would_resolve: A narrated version of the call or of an earlier talk
  span: {valid_from: Y1V01, valid_until: null, closed_by: null, evidence_through: Y3V05}
- question: Did the Y3V04 result satisfy him, and does he regret it?
  missing_evidence: No interior passage in Y3V05
  gate: null
  would_resolve: His own view of it, or conduct toward Hiyori afterwards
  span: {valid_from: Y1V01, valid_until: null, closed_by: null, evidence_through: Y3V05}
- question: Would he have let Hiyori be expelled?
  missing_evidence: He says so and agreed not to pay; the case did not arise
  gate: null
  would_resolve: A comparable plan that fails
  span: {valid_from: Y1V01, valid_until: null, closed_by: null, evidence_through: Y3V05}
- question: What is his family, and was he hurt at home?
  missing_evidence: One flippant remark on upbringing (COTE:Y1V07:spine26:para0025)
  gate: null
  would_resolve: Any scene or statement about home
  span: {valid_from: Y1V01, valid_until: null, closed_by: null, evidence_through: Y3V05}
- question: What does he want after beating Ayanokōji?
  missing_evidence: He says in Y1 that he had not thought beyond the meeting, and never says later
  gate: null
  would_resolve: A stated aim beyond the match
  span: {valid_from: Y1V01, valid_until: null, closed_by: null, evidence_through: Y3V05}
- question: Has he ever acknowledged Kinoshita's injury to her?
  missing_evidence: No scene read
  gate: null
  would_resolve: A scene between them
  span: {valid_from: Y1V01, valid_until: null, closed_by: null, evidence_through: Y3V05}
```

Evidence strings of the form "X to Y" are inclusive paragraph ranges. Rules are analytical inferences, not findings of the source, and none has been tested prospectively.
