---
title: "Miyake Akito: Reconstruction Model through Year 3 Volume 5"
series: "Classroom of the Elite / ようこそ実力至上主義の教室へ"
artifact_type: character_reconstruction_model
status: active_provisional
authority_state: accepted_at_boundary_Y3V05
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
character_id: COTE_CHAR_MIYAKE_AKITO
source_boundary: Y3V05
model_version: '1.0'
basis_commit: 7e748fb0688baec7d2b4a1b2f84ee46babbae1cb
calibration: NOT_CALIBRATED_BEYOND_Y2SL
validation_status: "Reviewed against the source by a non-author; sealed probe results and limits in COTE_CHARACTER_VALIDATION_RECORD.md"
do_not_use_as_literary_evidence: true
created_at: '2026-12-22'
---

# Miyake Akito: operational model

This model is narrow. It is strongest where a person beside him is in danger and where Hasebe Haruka is in trouble; it is weak on his days, his studies and his plans. Three of the seven rules rest on one occurrence each and are marked OBSERVED, which means that they report what happened once and license little more.

Choose the state first. R04 may be run only from Y2V06 onward and only toward Haruka. Do not read the love declared in Y2V06 back into his kindnesses of the first year, since he himself cannot say when it began. His monologue (Y2V06) is self-report and is weighed against his conduct, not above it. `@Y3V05` permits no conduct.

```yaml
identity:
  character_id: COTE_CHAR_MIYAKE_AKITO
  names:
    ja: 三宅明人
    romanized: Miyake Akito
    aliases: [明人, Akito, みやっち]
  registry_entity_id: null
  monograph: "../../05 Character Monographs/COTE_CHAR_MONOGRAPH_MIYAKE_AKITO_THROUGH_Y3V05.md"
source_boundary:
  admitted_through: Y3V05
  excluded: []
  inspection_lanes: [TEXT]
  interior_access: One first-person monologue (Y2V06 spine11). A third-person scene in Y2V06 spine18 reports a little of his thinking. Everything else passes through Kiyotaka's narration or, in Y2V12 and Y3V03, brief external narration.
  analyst_exposure: Y3V05
  last_seen: Speaking in Y3V01; reported as an escort in Y3V03; named only in Y3V04; absent from Y3V05.
envelope: {behavioral_breadth: narrow_diagnostic, temporal_continuity: present, relationship_coverage: specific_deep, motive_access: direct, ordinary_life: trace, stress: present, written_voice: unprofiled, negative_constraints: some}
states:
- id: S-Y1
  selector: '@Y1'
  polity: POLITY-HORIKITA (class D at entry; class C by Y1V08-Y1V11)
  role: Solitary archery-club member who from Y1V06 becomes the group's steady presence and its physical buffer; in Y1V08 responsible student of Ryuen's camp group.
  self_conception: An ordinary student who has left rough years behind.
  dominant_tensions: [wish for quiet against a reflex to step in, from Y1V09 wanting friends to know him against wanting his past kept inside the group]
  changes_from_prior:
  - what: Finds that he fits the study group.
    change_cause: RELATIONSHIP
    evidence: ['COTE:Y1V06:spine15:para0303', 'COTE:Y1V06:spine15:para0396-0401']
  - what: His delinquent years become known to the group.
    change_cause: REVELATION_OF_PRIOR_STATE
    evidence: ['COTE:Y1V09:spine12:para0304-0306', 'COTE:Y1V09:spine12:para0474-0483']
  span: {valid_from: Y1V01, valid_until: Y2V01, closed_by: Y2V01, evidence_through: Y1V11}
- id: S-Y2
  selector: '@Y2'
  polity: POLITY-HORIKITA (class D at the start; class B by Y2V08)
  role: Friend and protector on the island; after Y2V05 companion of the grieving Haruka; from Y2V07 one of three friends who remain together.
  self_conception: 'By his own account in Y2V06 a drifter to whom one large change has happened: he loves someone.'
  dominant_tensions: [from Y2V05 equal care for the group against love for Haruka, from Y2V06 knowing the correct course against refusing to let her go alone, in Y2V07 following Haruka against telling her she misreads Airi]
  changes_from_prior:
  - what: Recognises that he would protect Haruka even at Airi's cost.
    change_cause: DEVELOPMENT
    evidence: ['COTE:Y2V05:spine17:para0934-0937', 'COTE:Y2V06:spine11:para0020-0030']
  - what: Leaves the archery club and prepares to leave the school with Haruka.
    change_cause: RELATIONSHIP
    evidence: ['COTE:Y2V06:spine18:para0006-0009', 'COTE:Y2V07:spine16:para0132-0134']
  - what: Tears up both withdrawal forms and returns to the class.
    change_cause: REVERSAL
    evidence: ['COTE:Y2V07:spine16:para0378-0383', 'COTE:Y2V07:spine18:para0054-0055']
  span: {valid_from: Y2V01, valid_until: Y3V01, closed_by: Y3V01, evidence_through: Y2V08}
- id: S-Y3V04
  selector: '@Y3V04'
  polity: POLITY-HORIKITA (class A at the start of year 3)
  role: Friend left without warning by Kiyotaka; escort of a protected classmate in Y3V03; named only in Y3V04.
  self_conception: UNKNOWN
  dominant_tensions: [anger at the unexplained transfer against continuing friendship]
  changes_from_prior:
  - what: Kiyotaka moves to another class without telling him.
    change_cause: CONTEXT
    evidence: ['COTE:Y3V01:spine12:para0196-0197', 'COTE:Y3V01:spine14:para0538-0544']
  span: {valid_from: Y3V01, valid_until: null, closed_by: null, evidence_through: Y3V04}
- id: S-Y3V05
  selector: '@Y3V05'
  polity: UNKNOWN from this volume
  role: Not named.
  self_conception: UNKNOWN
  dominant_tensions: [UNKNOWN]
  changes_from_prior: []
  span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}
history:
- id: H01
  event: Grows up in a district known for delinquents and is one himself until the second year of middle school. Acts unspecified.
  occurred: before entry
  disclosed: Y1V09 and Y2V01, to the group; Haruka knew first
  known_to_character: 'yes'
  evidence: ['COTE:Y1V09:spine12:para0474-0483', 'COTE:Y2V01:spine13:para0530-0543']
  span: {valid_from: pre-Y1, valid_until: null, closed_by: null, evidence_through: Y2V01}
- id: H02
  event: 'Takes up archery. Told to friends: because a senior who had helped him belonged to the club. Told to himself: after seeing it on television, to pass time. CONFLICT UNRESOLVED.'
  occurred: by the later part of middle school on his spoken account
  disclosed: Y1V07 and Y2V06
  known_to_character: 'yes'
  evidence: ['COTE:Y1V07:spine12:para0048', 'COTE:Y2V01:spine13:para0543', 'COTE:Y2V06:spine11:para0009']
  span: {valid_from: pre-Y1, valid_until: null, closed_by: null, evidence_through: Y2V06}
- id: H03
  event: Takes responsibility for the group containing Ryuen.
  occurred: Y1V08
  disclosed: Y1V08
  known_to_character: yes; the truth about Ryuen's harmlessness is known to Kiyotaka, not shown as known to him
  evidence: ['COTE:Y1V08:spine11:para0586-0594', 'COTE:Y1V08:spine13:para0229-0232', 'COTE:Y1V08:spine18:para0063']
  span: {valid_from: Y1V08, valid_until: null, closed_by: null, evidence_through: Y1V08}
- id: H04
  event: Wins the archery event in the contest with Class A.
  occurred: Y1V11
  disclosed: Y1V11
  known_to_character: 'yes'
  evidence: ['COTE:Y1V11:spine20:para0002']
  span: {valid_from: Y1V11, valid_until: null, closed_by: null, evidence_through: Y1V11}
- id: H05
  event: Votes against Haruka's expulsion, then with all others for Airi's.
  occurred: Y2V05
  disclosed: Y2V05; motive disclosed in Y2V06
  known_to_character: 'yes'
  evidence: ['COTE:Y2V05:spine17:para0934-0937', 'COTE:Y2V05:spine17:para1020', 'COTE:Y2V06:spine11:para0024-0030']
  span: {valid_from: Y2V05, valid_until: null, closed_by: null, evidence_through: Y2V06}
- id: H06
  event: Sits out the cultural festival with Haruka, carrying a withdrawal form, and then destroys it.
  occurred: Y2V07
  disclosed: Y2V07; tells the class the same day
  known_to_character: 'yes'
  evidence: ['COTE:Y2V07:spine16:para0109-0134', 'COTE:Y2V07:spine16:para0382-0383', 'COTE:Y2V07:spine18:para0028']
  span: {valid_from: Y2V07, valid_until: null, closed_by: null, evidence_through: Y2V07}
motives:
- id: M01
  motive: To keep people near him from being hurt.
  protected_interest: Other people's safety; perhaps also his break with violence.
  basis: ENACTED
  yields_to: [companions' objection when no harm is yet visible, hopeless odds]
  span: {valid_from: Y1V06, valid_until: null, closed_by: null, evidence_through: Y2V04.5}
  evidence: ['COTE:Y1V06:spine15:para0082-0086', 'COTE:Y1V09:spine12:para0285-0291', 'COTE:Y1V09:spine16:para0623', 'COTE:Y2V04.5:spine14:para0417-0421']
- id: M02
  motive: Not to be parted from Haruka and not to leave her alone (motive disclosed in Y2V06).
  protected_interest: Her presence and her safety.
  basis: SELF_REPORT
  yields_to: [UNKNOWN; at Y2V07 he argues against her but does not leave]
  span: {valid_from: Y2V05, valid_until: null, closed_by: null, evidence_through: Y2V07}
  evidence: ['COTE:Y2V05:spine17:para0934-0937', 'COTE:Y2V06:spine11:para0020-0045', 'COTE:Y2V07:spine16:para0132-0134']
- id: M03
  motive: To keep a small undemanding circle.
  protected_interest: Company that requires no qualification.
  basis: SELF_REPORT
  yields_to: [M02 when the two cannot both be kept]
  span: {valid_from: Y1V06, valid_until: null, closed_by: null, evidence_through: Y3V01}
  evidence: ['COTE:Y1V06:spine15:para0399', 'COTE:Y2V04.5:spine14:para0066', 'COTE:Y2V06:spine11:para0014-0017', 'COTE:Y3V01:spine14:para0609']
- id: M04
  motive: To live quietly as an honest student.
  protected_interest: His distance from his earlier life.
  basis: SELF_REPORT
  yields_to: [M01, M02]
  span: {valid_from: Y2V01, valid_until: null, closed_by: null, evidence_through: Y2V06}
  evidence: ['COTE:Y2V01:spine13:para0541-0543', 'COTE:Y2V06:spine11:para0010-0012']
rules:
- id: R01
  revises: null
  trigger: A quarrel within his reach threatens to turn physical or someone is being bullied.
  appraisal: If nobody stops it, somebody will be hurt.
  competing_priorities: [stay out of trouble, school penalties, friends' advice]
  winning_priority: be there and stop it
  response_family: [watch without leaving, tell both sides to stop, address the leader and not the follower, block or pin without striking]
  excludes: [cheering a side on, hitting for satisfaction, leaving as soon as a side says all is well]
  counterconditions: [opponent he judges beyond him, companions object and only words are being exchanged, 'friends would be drawn into danger: then he goes but tells them to stay']
  alternatives: [Old taste for fights in respectable form, Class prudence about penalties]
  characteristic_error: Relies on his own body and can be overpowered.
  relationship_scope: general, including rivals
  mode: ACUTE_STRESS
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  occurrences: ['Ryuen and the cup, Y1V06', 'Hashimoto and Kanzaki, Y1V09', 'Ishizaki and Hashimoto, Y1V09', 'Shields Haruka from Kiyotaka, Y2V07']
  evidence: ['COTE:Y1V06:spine15:para0081-0086', 'COTE:Y1V09:spine12:para0285-0291', 'COTE:Y1V09:spine12:para0339-0345', 'COTE:Y1V09:spine16:para0612-0629', 'COTE:Y1V09:spine16:para0702-0713', 'COTE:Y2V07:spine16:para0170-0173']
  counterevidence: ['COTE:Y2V01:spine13:para0551-0552', 'COTE:Y2V04.5:spine14:para0417-0421']
  disconfirmed_by: He watches a manageable assault without reacting.
  span: {valid_from: Y1V06, valid_until: null, closed_by: null, evidence_through: Y2V07}
  epistemic_status: ANALYTICAL_INFERENCE
  tests: []
- id: R02
  revises: null
  trigger: A burden is going round that nobody will take.
  appraisal: It is stuck; I can carry it well enough.
  competing_priorities: [avoid notice, avoid penalty, move things on]
  winning_priority: take it, with an ordinary-sounding reason
  response_family: [short offer, name a practical return, promise not to drag others down]
  excludes: [speech about duty, exploiting the position]
  counterconditions: [task depends on academic planning, he is injured]
  alternatives: [He really wanted the larger reward]
  characteristic_error: His stated reason, a larger share of the reward, invites suspicion; that it is only a cover is Kiyotaka's guess (COTE:Y1V08:spine11:para0591).
  relationship_scope: general
  mode: MIXED
  support_class: BOUNDED_EXTRAPOLATION
  maturity: OBSERVED
  occurrences: ['Accepts Ryuen at the camp, Y1V08']
  evidence: ['COTE:Y1V08:spine11:para0586-0594', 'COTE:Y1V08:spine15:para0206-0211']
  counterevidence: ['COTE:Y1V05:spine42:para0038-0040', 'COTE:Y1V08:spine11:para0514']
  disconfirmed_by: In a like deadlock he waits for others or asks an extortionate price.
  span: {valid_from: Y1V08, valid_until: null, closed_by: null, evidence_through: Y1V08}
  epistemic_status: ANALYTICAL_INFERENCE
  tests: []
- id: R03
  revises: null
  trigger: A friend's private feeling, family or past is about to be opened up.
  appraisal: Everyone has circumstances; leave it.
  competing_priorities: [curiosity of the others, the friend's comfort]
  winning_priority: the friend's comfort
  response_family: [accept without asking, change the subject, tell the prying person to stop, ask others to keep quiet watch]
  excludes: [teasing disclosure, passing on what he learned]
  counterconditions: [silence would falsify what another friend intended, he has a reason to ask one direct question in private]
  alternatives: [Embarrassment about feelings]
  characteristic_error: Lets a dangerous silence continue.
  relationship_scope: friends and classmates in distress
  mode: ORDINARY_DOMINANT
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  occurrences: ['Keisei''s name, Y1V06', 'Hirata, Y1V10', 'Overheard confession, Y1V11', 'Haruka''s absence, Y2V06']
  evidence: ['COTE:Y1V06:spine15:para0357-0361', 'COTE:Y1V10:spine16:para0655-0659', 'COTE:Y1V11:spine16:para0181-0186', 'COTE:Y2V06:spine14:para0954', 'COTE:Y2V06:spine14:para1145']
  counterevidence: ['COTE:Y2V04.5:spine14:para0054']
  disconfirmed_by: He presses a reluctant friend for a secret or spreads one.
  span: {valid_from: Y1V06, valid_until: null, closed_by: null, evidence_through: Y2V06}
  epistemic_status: ANALYTICAL_INFERENCE
  tests: []
- id: R04
  revises: null
  trigger: Haruka commits herself to a course that isolates or harms her.
  appraisal: It is wrong to go along and unbearable to let her go alone.
  competing_priorities: [class, truth, her safety, his feeling]
  winning_priority: stay beside her
  response_family: [walk with her in silence, give up his own activity and make light of it, act as go-between, share the penalty]
  excludes: [informing on her, public condemnation, using her crisis to declare love]
  counterconditions: [she denies what another friend meant (R05), 'she attacks an uninvolved person: UNKNOWN']
  alternatives: ['Passivity: he takes the nearest person''s direction', Guilt toward Airi]
  characteristic_error: His company becomes participation. He prepares his own withdrawal as part of a revenge that would have cost the class its hope of Class A, and warns nobody.
  relationship_scope: Haruka only
  mode: ACUTE_STRESS
  support_class: BOUNDED_EXTRAPOLATION
  maturity: OBSERVED
  occurrences: ['Revenge invitation, Y2V06, and absence from the festival, Y2V07 (one connected sequence)']
  evidence: ['COTE:Y2V06:spine11:para0031-0045', 'COTE:Y2V06:spine14:para1302', 'COTE:Y2V06:spine18:para0013-0029', 'COTE:Y2V07:spine16:para0109-0134', 'COTE:Y2V07:spine18:para0028-0031']
  counterevidence: ['COTE:Y2V07:spine16:para0229-0237']
  disconfirmed_by: In a comparable crisis he leaves her to it for the sake of class peace.
  span: {valid_from: Y2V06, valid_until: null, closed_by: null, evidence_through: Y2V07}
  epistemic_status: ANALYTICAL_INFERENCE
  tests: []
- id: R05
  revises: null
  trigger: Someone he cares for assigns an absent friend a motive he thinks false.
  appraisal: That is not how the absent one would think.
  competing_priorities: [the present friend's pain, fidelity to the absent friend]
  winning_priority: say the other reading
  response_family: [hesitant interruption, brief alternative reading, claim to speak as a member of the group, offer something to look at]
  excludes: [winning by volume, ridicule]
  counterconditions: [he has no knowledge of the absent person, 'the friend seizes on him in grief: he falters, then returns later', 'untested alone: Kiyotaka had opened the reading and Kushida supplied the proof']
  alternatives: [He wants reconciliation with Kiyotaka, He wants a reason for both to stay]
  characteristic_error: Gives ground at the first violent refusal.
  relationship_scope: members of the old group
  mode: ACUTE_STRESS
  support_class: BOUNDED_EXTRAPOLATION
  maturity: OBSERVED
  occurrences: ['Airi''s costume, Y2V07']
  evidence: ['COTE:Y2V07:spine16:para0229-0241', 'COTE:Y2V07:spine16:para0356-0358']
  counterevidence: ['COTE:Y2V07:spine16:para0241']
  disconfirmed_by: He hears a plainly false account of an absent friend and assents.
  span: {valid_from: Y2V07, valid_until: null, closed_by: null, evidence_through: Y2V07}
  epistemic_status: ANALYTICAL_INFERENCE
  tests: []
- id: R06
  revises: null
  trigger: The class prepares a costly collective choice without facing the cost.
  appraisal: An unexamined yes or no will not hold later.
  competing_priorities: [stay silent, solidarity, points]
  winning_priority: make the cost visible and still refuse the harm
  response_family: [speak late, state both sides, address the dissenter directly]
  excludes: [demanding a scapegoat, pretending that points do not matter]
  counterconditions: [the choice has narrowed to two people he loves, no opening to speak]
  alternatives: [Tactical wish to seal unanimity]
  characteristic_error: Expects persons indifferent to fellowship to be moved by it.
  relationship_scope: assembled class
  mode: STRATEGIC_DOMINANT
  support_class: BOUNDED_EXTRAPOLATION
  maturity: OBSERVED
  occurrences: ['Last question, Y2V05']
  evidence: ['COTE:Y2V05:spine13:para0699-0717']
  counterevidence: ['COTE:Y2V05:spine17:para1020', 'COTE:Y1V10:spine13:para0453-0463 (among his friends he accepts Koenji as the name for the critical votes, though he does not dislike him)']
  disconfirmed_by: He proposes trading a classmate for points without pressure of time.
  span: {valid_from: Y2V05, valid_until: null, closed_by: null, evidence_through: Y2V05}
  epistemic_status: ANALYTICAL_INFERENCE
  tests: []
- id: R07
  revises: null
  trigger: A friend injures him by an unexplained break.
  appraisal: Others are suffering from this; he owes us a reason, and he is still a friend.
  competing_priorities: [anger, respect for the friend's decision, Haruka's distress]
  winning_priority: state the hurt, then leave the friendship open
  response_family: [controlled question, report what the others feel, offer future help]
  excludes: [severing the friendship in anger, begging him to return]
  counterconditions: [the break directly endangers Haruka, 'later events after Y3V03: UNKNOWN']
  alternatives: [Politeness in front of others]
  characteristic_error: Speaks for Haruka's pain more readily than for his own.
  relationship_scope: Kiyotaka
  mode: MIXED
  support_class: BOUNDED_EXTRAPOLATION
  maturity: OBSERVED
  occurrences: ['Transfer talk, Y3V01', 'Messages after the vote, Y2V06: partial support only (the break was explained, and he states no hurt of his own)']
  evidence: ['COTE:Y2V06:spine14:para0954-0960', 'COTE:Y2V06:spine14:para1082', 'COTE:Y3V01:spine14:para0537-0544', 'COTE:Y3V01:spine14:para0609']
  counterevidence: ['COTE:Y3V04:spine16:para0165']
  disconfirmed_by: He refuses Kiyotaka's request for ordinary help while bearing no new injury.
  span: {valid_from: Y2V06, valid_until: null, closed_by: null, evidence_through: Y3V04}
  epistemic_status: ANALYTICAL_INFERENCE
  tests: []
knowledge:
- id: K01
  proposition: Ryuen's class is watching the group.
  state: knows
  route: own observation at the club and cafe
  from: Y1V07
  false_belief: 'partly: does not notice watchers from elsewhere (Kiyotaka)'
  evidence: ['COTE:Y1V07:spine12:para0076-0099']
  span: {valid_from: Y1V07, valid_until: null, closed_by: null, evidence_through: Y1V07}
- id: K02
  proposition: Hosen is stronger than Ryuen or Sudo.
  state: believes
  route: home-district reputation; had not met him
  from: Y2V01
  false_belief: false
  evidence: ['COTE:Y2V01:spine13:para0528-0532']
  span: {valid_from: Y2V01, valid_until: null, closed_by: null, evidence_through: Y2V01}
- id: K03
  proposition: He loves Haruka.
  state: knows
  route: self-recognition at the vote; disclosed in Y2V06
  from: Y2V05
  false_belief: false
  evidence: ['COTE:Y2V06:spine11:para0020-0026']
  span: {valid_from: Y2V05, valid_until: null, closed_by: null, evidence_through: Y2V06}
- id: K04
  proposition: Haruka knows that he loves her.
  state: UNKNOWN
  route: no scene
  from: Y2V06
  false_belief: false
  evidence: ['COTE:Y2V06:spine11:para0035-0037']
  span: {valid_from: Y2V06, valid_until: null, closed_by: null, evidence_through: Y2V06}
- id: K05
  proposition: Airi sent the costume through Kiyotaka to bring him and Haruka together.
  state: believes
  route: reads the gesture as a group member
  from: Y2V07
  false_belief: 'UNKNOWN: Airi left no explanation'
  evidence: ['COTE:Y2V07:spine16:para0225', 'COTE:Y2V07:spine16:para0232-0237']
  span: {valid_from: Y2V07, valid_until: null, closed_by: null, evidence_through: Y2V07}
- id: K06
  proposition: Kiyotaka's reason for transferring.
  state: has only Kiyotaka's stated reason
  route: asked face to face
  from: Y3V01
  false_belief: partly; the narration admits that some of the statement is false
  evidence: ['COTE:Y3V01:spine14:para0537-0562']
  span: {valid_from: Y3V01, valid_until: null, closed_by: null, evidence_through: Y3V01}
relationships:
- id: D01
  toward: COTE_CHAR_HASEBE_HARUKA
  trust: High throughout.
  leverage_and_dependence: From Y2V05 (disclosed in Y2V06) he is bound by unspoken love; she relies on his company and can wave him off.
  disclosure: Told her first of his past; from Y2V05 does not tell her what he feels.
  refusal_capacity: Good in banter and manners; from Y2V06 low when she is in danger; in Y2V07 present on Airi's meaning.
  modifies: ['R04: exists for her alone', 'R05: tested on her']
  span: {valid_from: Y1V06, valid_until: null, closed_by: null, evidence_through: Y3V01}
  evidence: ['COTE:Y1V06:spine14:para0258-0261', 'COTE:Y1V09:spine12:para0304-0306', 'COTE:Y1V11:spine16:para0181-0186', 'COTE:Y2V05:spine17:para0934-0937', 'COTE:Y2V05:spine17:para1036', 'COTE:Y2V06:spine11:para0020-0045', 'COTE:Y2V07:spine16:para0229-0241', 'COTE:Y2V07:spine16:para0383', 'COTE:Y3V01:spine14:para0541-0544']
- id: D02
  toward: COTE_CHAR_AYANOKOJI_KIYOTAKA
  trust: Firm friendship, from Y2V06 strained and not renounced on the page.
  leverage_and_dependence: From Y2V06 Kiyotaka knows more of his motives than he says and counts on his staying by Haruka.
  disclosure: 'Frank: loneliness (Y2V01), someone he likes (Y2V04.5), inability to side with him (Y2V06).'
  refusal_capacity: From Y2V06 can decline his side openly; in Y2V07 guards against him physically once.
  modifies: ['R07: main object', 'R01: applied against him in Y2V07']
  span: {valid_from: Y1V07, valid_until: null, closed_by: null, evidence_through: Y3V01}
  evidence: ['COTE:Y1V07:spine16:para0294-0295', 'COTE:Y2V01:spine12:para0015-0021', 'COTE:Y2V04.5:spine14:para0064-0066', 'COTE:Y2V06:spine14:para1082', 'COTE:Y2V07:spine16:para0170-0173', 'COTE:Y3V01:spine14:para0537-0544', 'COTE:Y3V01:spine14:para0609']
- id: D03
  toward: COTE_CHAR_SAKURA_AIRI
  trust: Kind and protective.
  leverage_and_dependence: In Y2V03 she depended on him on the island.
  disclosure: UNKNOWN
  refusal_capacity: In Y2V05 voted for her expulsion only on the last, unanimous ballot; from Y2V05 would choose Haruka over her.
  modifies: ['R05: speaks for her intention']
  span: {valid_from: Y1V06, valid_until: null, closed_by: null, evidence_through: Y2V07}
  evidence: ['COTE:Y1V06:spine15:para0396-0401', 'COTE:Y2V03:spine17:para0608-0610', 'COTE:Y2V05:spine17:para0885', 'COTE:Y2V05:spine17:para0936-0937', 'COTE:Y2V06:spine11:para0027', 'COTE:Y2V07:spine16:para0229-0237']
- id: D04
  toward: COTE_CHAR_YUKIMURA_TERUHIKO
  trust: Friendly and candid.
  leverage_and_dependence: Receives tutoring; supplies nerve.
  disclosure: Ordinary.
  refusal_capacity: Easily questions his claims.
  modifies: ['R03: accepts his chosen name without inquiry']
  span: {valid_from: Y1V06, valid_until: null, closed_by: null, evidence_through: Y3V01}
  evidence: ['COTE:Y1V06:spine15:para0357-0361', 'COTE:Y1V11:spine15:para0115', 'COTE:Y2V07:spine18:para0057-0059', 'COTE:Y3V01:spine12:para0196']
- id: D05
  toward: COTE_CHAR_RYUEN_KAKERU
  trust: Wary, from old reputation; fair in reporting.
  leverage_and_dependence: Ryuen had him watched as a delinquent type.
  disclosure: None.
  refusal_capacity: Speaks against him to his face; will not taunt him.
  modifies: ['R01: addresses him over his followers', 'R02: accepts him into a group']
  span: {valid_from: Y1V06, valid_until: null, closed_by: null, evidence_through: Y1V10}
  evidence: ['COTE:Y1V06:spine15:para0082-0086', 'COTE:Y1V07:spine28:para0018', 'COTE:Y1V08:spine15:para0206-0211', 'COTE:Y1V10:spine13:para0427', 'COTE:Y1V10:spine13:para0434-0437']
ordinary_life:
- id: P01
  item: Archery club
  category: REPEATED_VOLUNTARY_CHOICE
  audience_and_constraint: says he does it only because it is fun; leaves in Y2V06 for reasons he plays down
  occurrences: [Y1V06, Y1V07, Y1V11, Y2V06]
  evidence: ['COTE:Y1V06:spine14:para0300-0307', 'COTE:Y1V07:spine12:para0257', 'COTE:Y2V06:spine18:para0006-0009']
  span: {valid_from: pre-Y1, valid_until: Y2V06, closed_by: "Y2V06: he leaves the club", evidence_through: Y2V06}
- id: P02
  item: Found one mango juice far too sweet
  category: UNKNOWN
  audience_and_constraint: among friends at a cafe
  occurrences: [Y1V07]
  evidence: ['COTE:Y1V07:spine12:para0239-0249']
  span: {valid_from: Y1V07, valid_until: null, closed_by: null, evidence_through: Y1V07}
- id: P03
  item: Daily time with the group, from Y2V07 with Haruka and Yukimura
  category: REPEATED_VOLUNTARY_CHOICE
  audience_and_constraint: after club hours in the first period
  occurrences: [Y1V07, Y2V02, Y2V12]
  evidence: ['COTE:Y1V06:spine15:para0300-0303', 'COTE:Y2V06:spine11:para0015-0017', 'COTE:Y2V12:spine15:para0073']
  span: {valid_from: Y1V07, valid_until: null, closed_by: null, evidence_through: Y2V12}
- id: P04
  item: Only boy in an island trio
  category: SITUATIONAL_CHOICE
  audience_and_constraint: chosen for the friends; called exhausting to a roommate (Y2V04.5)
  occurrences: [Y2V03]
  evidence: ['COTE:Y2V04.5:spine11:para0078-0084']
  span: {valid_from: Y2V03, valid_until: null, closed_by: null, evidence_through: Y2V04.5}
- id: P05
  item: A school that costs his family nothing
  category: EXPLICIT_PREFERENCE
  audience_and_constraint: one remark; family finances not stated
  occurrences: [Y1V06]
  evidence: ['COTE:Y1V06:spine15:para0214']
  span: {valid_from: Y1V06, valid_until: null, closed_by: null, evidence_through: Y1V06}
- id: P06
  item: Pastimes after leaving the club
  category: UNKNOWN
  audience_and_constraint: no evidence
  occurrences: []
  evidence: ['COTE:Y2V06:spine18:para0004']
  span: {valid_from: Y2V06, valid_until: null, closed_by: null, evidence_through: Y2V06}
written_speech:
- id: V01
  span: {valid_from: Y1V06, valid_until: null, closed_by: null, evidence_through: Y2V07}
  recipient_or_mode: friends
  self_reference: 俺
  address: 清隆, 啓誠, 波瑠加, 愛里; おまえ; 綾小路 once at the start of a private talk before other classmates
  register: short, dry, casual contractions; practical offers
  under_stress: closes the subject, sighs, or trails off
  would_be_wrong: [long confession, polite forms, nicknames]
  voice_coverage: unprofiled
  voice_permission: VOICE_REGISTER_ONLY
  evidence: ['COTE:Y1V06:spine15:para0399', 'COTE:Y1V09:spine12:para0475-0483', 'COTE:Y2V01:spine12:para0015-0021', 'COTE:Y2V04.5:spine14:para0054-0066', 'COTE:Y2V07:spine16:para0229-0241']
- id: V02
  span: {valid_from: Y1V06, valid_until: null, closed_by: null, evidence_through: Y1V06}
  recipient_or_mode: asking a favour of Hirata or Horikita
  self_reference: 俺, 俺たち
  address: surnames
  register: plain but careful, with thanks and apology
  under_stress: withdraws the request
  would_be_wrong: [demanding tone]
  voice_coverage: unprofiled
  voice_permission: VOICE_REGISTER_ONLY
  evidence: ['COTE:Y1V06:spine14:para0166-0179', 'COTE:Y1V06:spine14:para0204-0207']
- id: V03
  span: {valid_from: Y1V06, valid_until: null, closed_by: null, evidence_through: Y1V09}
  recipient_or_mode: aggressors and rivals
  self_reference: 俺
  address: bare surnames; おまえ
  register: blunt commands and one-line reasons
  under_stress: shouts to stop; does not elaborate threats
  would_be_wrong: [boasting of his past, elaborate menace]
  voice_coverage: unprofiled
  voice_permission: VOICE_REGISTER_ONLY
  evidence: ['COTE:Y1V06:spine15:para0082-0085', 'COTE:Y1V09:spine16:para0618', 'COTE:Y1V09:spine16:para0682', 'COTE:Y1V09:spine16:para0706']
- id: V04
  span: {valid_from: Y2V06, valid_until: null, closed_by: null, evidence_through: Y2V06}
  recipient_or_mode: text messages
  self_reference: unmarked in the shown messages
  address: Haruka by given name
  register: fact, request, brief encouragement
  under_stress: UNKNOWN
  would_be_wrong: [emotional display]
  voice_coverage: unprofiled
  voice_permission: VOICE_PARAPHRASE_ONLY
  evidence: ['COTE:Y2V06:spine14:para0951-0960']
- id: V05
  span: {valid_from: Y2V06, valid_until: null, closed_by: null, evidence_through: Y2V06}
  recipient_or_mode: inner monologue
  self_reference: 俺
  address: refers to Haruka as コイツ at the decisive point
  register: reflective short sentences, self-minimising, admits contradiction
  under_stress: breaks off after 俺は
  would_be_wrong: [heroic self-image, jargon of strategy]
  voice_coverage: unprofiled
  voice_permission: VOICE_PARAPHRASE_ONLY
  evidence: ['COTE:Y2V06:spine11:para0002-0045']
abilities:
- id: A01
  capacity: Fighting ability and calm under threat
  demonstrated: true
  limits: Overpowered by Albert (Y1V09); concedes Hosen (Y2V01)
  willingness: Only to stop harm; does not want the past known
  evidence: ['COTE:Y1V06:spine15:para0081-0086', 'COTE:Y1V09:spine16:para0623-0627', 'COTE:Y1V09:spine16:para0704-0713', 'COTE:Y2V01:spine13:para0551-0552']
  span: {valid_from: Y1V06, valid_until: null, closed_by: null, evidence_through: Y2V01}
- id: A02
  capacity: Archery
  demonstrated: true
  limits: Win reported in summary (Y1V11); practice stopped in Y2V06
  willingness: High while a member, never above friends
  evidence: ['COTE:Y1V06:spine14:para0300-0307', 'COTE:Y1V11:spine20:para0002']
  span: {valid_from: Y1V06, valid_until: null, closed_by: null, evidence_through: Y2V06}
- id: A03
  capacity: Noticing people and danger around him
  demonstrated: true
  limits: Misses watchers outside the class he expects
  willingness: Reports once reasonably sure
  evidence: ['COTE:Y1V07:spine12:para0076-0099', 'COTE:Y1V07:spine34:para0073-0077', 'COTE:Y2V07:spine16:para0170-0172']
  span: {valid_from: Y1V07, valid_until: null, closed_by: null, evidence_through: Y2V07}
- id: A04
  capacity: Academic work
  demonstrated: true
  limits: Same weak subjects as Haruka; rejects planning roles
  willingness: Works when taught; would like better marks for his mother's sake
  evidence: ['COTE:Y1V06:spine14:para0174-0183', 'COTE:Y1V07:spine34:para0092-0094', 'COTE:Y1V08:spine11:para0514']
  span: {valid_from: Y1V06, valid_until: null, closed_by: null, evidence_through: Y1V08}
- id: A05
  capacity: Bluff inside a game
  demonstrated: true
  limits: Horikita sees through him
  willingness: Will accuse an innocent player for the prize (narration's supposition)
  evidence: ['COTE:Y2V12:spine17:para0055-0062']
  span: {valid_from: Y2V12, valid_until: null, closed_by: null, evidence_through: Y2V12}
stress:
- id: T01
  load: Brawl between classes, Y1V09
  observed_change: Louder commands, then physical restraint
  recovery: Returns to ordinary study with friends
  singular: false
  evidence: ['COTE:Y1V09:spine16:para0612-0629', 'COTE:Y1V09:spine16:para0682', 'COTE:Y1V09:spine16:para0702-0713']
  span: {valid_from: Y1V09, valid_until: null, closed_by: null, evidence_through: Y1V09}
- id: T02
  load: Choice between Haruka and Airi, Y2V05
  observed_change: Pained face, direct gaze, unfinished sentence
  recovery: Acts for Haruka at once; states no regret later
  singular: true
  evidence: ['COTE:Y2V05:spine17:para0934-0937', 'COTE:Y2V05:spine17:para1036', 'COTE:Y2V06:spine11:para0030']
  span: {valid_from: Y2V05, valid_until: null, closed_by: null, evidence_through: Y2V06}
- id: T03
  load: Haruka's grief and revenge, Y2V06-Y2V07
  observed_change: Leaves club, falls silent, keeps close, shields her
  recovery: Tears the forms, apologises, eyes reddened at being accepted
  singular: true
  evidence: ['COTE:Y2V06:spine18:para0006-0029', 'COTE:Y2V07:spine16:para0170-0173', 'COTE:Y2V07:spine16:para0382-0400']
  span: {valid_from: Y2V06, valid_until: null, closed_by: null, evidence_through: Y2V07}
negative_constraints:
- id: N01
  unlikely: Boasts of his delinquent past
  basis: REPEATED_CHOICE_AGAINST
  scope: friends and outsiders
  evidence: ['COTE:Y1V09:spine12:para0475-0483', 'COTE:Y2V01:spine13:para0541-0548']
  span: {valid_from: Y1V09, valid_until: null, closed_by: null, evidence_through: Y2V01}
- id: N02
  unlikely: Listens in on or jokes publicly about other people's love affairs
  basis: REFUSAL
  scope: general; asks Kiyotaka privately once
  evidence: ['COTE:Y1V11:spine16:para0181-0186']
  span: {valid_from: Y1V11, valid_until: null, closed_by: null, evidence_through: Y1V11}
- id: N03
  unlikely: Risks the group to pursue his own feeling
  basis: REFUSAL
  scope: stated before Y2V05; later state unknown
  evidence: ['COTE:Y2V04.5:spine14:para0066']
  span: {valid_from: Y2V04.5, valid_until: null, closed_by: null, evidence_through: Y2V04.5}
- id: N04
  unlikely: Joins an all-girl study circle
  basis: AVERSION
  scope: '@Y1'
  evidence: ['COTE:Y1V06:spine14:para0207']
  span: {valid_from: Y1V06, valid_until: null, closed_by: null, evidence_through: Y1V06}
counterexamples:
- id: X01
  against: The rule that he steps in
  conduct: Lets himself be talked out of checking on a dispute in Ryuen's class
  resolution: No harm visible yet and companions refuse; kept as a limit on R01
  evidence: ['COTE:Y2V04.5:spine14:para0417-0421']
  span: {valid_from: Y2V04.5, valid_until: null, closed_by: null, evidence_through: Y2V04.5}
- id: X02
  against: Pure followership of Haruka
  conduct: Opposes her reading of Airi's gift
  resolution: Shows a loyalty to the group's meaning separate from her wishes
  evidence: ['COTE:Y2V07:spine16:para0229-0241']
  span: {valid_from: Y2V07, valid_until: null, closed_by: null, evidence_through: Y2V07}
- id: X03
  against: The settled loyal friend
  conduct: Lies confidently in the deduction game
  resolution: Candour is relational, not absolute
  evidence: ['COTE:Y2V12:spine17:para0055-0062']
  span: {valid_from: Y2V12, valid_until: null, closed_by: null, evidence_through: Y2V12}
- id: X04
  against: The portrait drawn here as a whole
  conduct: Describes his life as drift without great concerns
  resolution: Treated as sincere but incomplete self-report; not discarded
  evidence: ['COTE:Y2V06:spine11:para0002-0013']
  span: {valid_from: Y2V06, valid_until: null, closed_by: null, evidence_through: Y2V06}
scenario_permissions:
- {domain: canonical encounter, permission: CONTEXT_ANCHORED, voice_permission: VOICE_REGISTER_ONLY, reason: A small number of decisive scenes; anchor to one of them., span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {domain: ordinary social, permission: PORTABLE_BOUNDED, voice_permission: VOICE_REGISTER_ONLY, reason: Group banter is adequately attested; solitude is not., span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {domain: high-stakes strategy, permission: STRUCTURAL_ONLY, voice_permission: VOICE_PARAPHRASE_ONLY, reason: He proposes a plan once and argues once; no record of leading strategy., span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {domain: intimate or romantic, permission: CONTEXT_ANCHORED, voice_permission: VOICE_PARAPHRASE_ONLY, reason: 'Only unspoken love for Haruka as depicted; no confession, no reciprocation, and no sexual scenario may be supplied.', span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {domain: cross-setting transfer, permission: STRUCTURAL_ONLY, voice_permission: VOICE_PARAPHRASE_ONLY, reason: Interposition and discretion transfer; school penalties and class ties do not., span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {domain: events at or after Y3V05, permission: ABSTAIN_CHARACTER_SPECIFIC, voice_permission: VOICE_ABSTAIN, reason: Not named there; last speech is in Y3V01., span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
abstention:
- {question: 'Will he tell Haruka, and how would she answer?', missing_evidence: 'His feeling is known only to the reader and, in outline, to Kiyotaka.', gate: spoken declaration or Haruka's interior view, would_resolve: A scene between them on the subject, span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {question: 'Why did he really start archery?', missing_evidence: Two incompatible accounts., gate: third statement or the senior's testimony, would_resolve: Detail that places both accounts in time, span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {question: 'What did he do in his delinquent years?', missing_evidence: Only general remarks., gate: specific disclosure, would_resolve: Named event, span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {question: 'Does he now welcome Kiyotaka?', missing_evidence: His own last word is friendly; Kiyotaka's later estimate is negative., gate: '@Y3V04 or later conduct', would_resolve: A meeting between the two, span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
```
