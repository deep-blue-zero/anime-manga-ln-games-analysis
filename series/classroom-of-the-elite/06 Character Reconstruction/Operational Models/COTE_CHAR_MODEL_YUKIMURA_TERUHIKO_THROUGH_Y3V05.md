---
title: "Yukimura Teruhiko (Keisei): Reconstruction Model through Year 3 Volume 5"
series: "Classroom of the Elite / ようこそ実力至上主義の教室へ"
artifact_type: character_reconstruction_model
status: active_provisional
authority_state: accepted_at_boundary_Y3V05
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
character_id: COTE_CHAR_YUKIMURA_TERUHIKO
source_boundary: Y3V05
model_version: '1.0'
basis_commit: 7e748fb0688baec7d2b4a1b2f84ee46babbae1cb
calibration: NOT_CALIBRATED_BEYOND_Y2SL
validation_status: "Reviewed against the source by a non-author; sealed probe results and limits in COTE_CHARACTER_VALIDATION_RECORD.md"
do_not_use_as_literary_evidence: true
created_at: '2026-12-22'
---

# Yukimura Teruhiko (Keisei): operational model

Select a state before use. At `@Y1` before Y1V06 he ranks people by marks and none of the teaching or candour rules may be assumed; from Y1V06 they build up quickly. `@Y2` divides at Y2V05: before it contribution is mostly something offered, after it also something that keeps him safe. `@Y3V05` permits no conduct, since he is not named there.

Use Keisei (啓誠) only for people inside the old group; official contexts keep 幸村. Kiyotaka's judgements of him are attributions. The rules predict tendencies and not outcomes, and the vote in Y2V05 must never be generalized into a readiness to discard friends: it is a single event under a deadline, preceded by opposition and followed by confession.

```yaml
identity:
  character_id: COTE_CHAR_YUKIMURA_TERUHIKO
  names:
    ja: 幸村輝彦
    romanized: Yukimura Teruhiko
    aliases: [啓誠, Keisei, ゆきむー]
  registry_entity_id: null
  monograph: "../../05 Character Monographs/COTE_CHAR_MONOGRAPH_YUKIMURA_TERUHIKO_THROUGH_Y3V05.md"
source_boundary:
  admitted_through: Y3V05
  excluded: []
  inspection_lanes: [TEXT]
  interior_access: No first-person narration. Brief thought report in Y2V12 spine15; third-person focal scene around Hasebe in Y2V02 spine11; long self-explanations in Y1V06, Y1V08, Y1V11.5 and Y2V06; otherwise Kiyotaka's narration, which is ATTRIBUTED_BY_OTHER.
  analyst_exposure: Y3V05
  last_seen: Acting in Y3V03; named only in Y3V04; absent from Y3V05.
envelope: {behavioral_breadth: robust, temporal_continuity: robust, relationship_coverage: specific_deep, motive_access: strongly_inferred, ordinary_life: present, stress: robust, written_voice: unprofiled, negative_constraints: some}
states:
- id: S-Y1
  selector: '@Y1'
  polity: POLITY-HORIKITA (class D at entry; class C by Y1V08-Y1V11)
  role: Top written-test student; from Y1V06 tutor of the Ayanokoji study group; responsible student of a mixed camp group in Y1V08.
  self_conception: At entry, someone who belongs in Class A. By Y1V08, someone strong in one thing and humiliatingly weak in the rest who can still serve.
  dominant_tensions: [pride in marks against proofs of uselessness, wish to lead against thin authority, distaste for familiarity against pleasure in being included]
  changes_from_prior:
  - what: Stops treating study as the only real ability and offers to tutor.
    change_cause: DEVELOPMENT
    evidence: ['COTE:Y1V06:spine14:para0220-0231', 'COTE:Y1V06:spine14:para0368-0378', 'COTE:Y1V11.5:spine12:para0114-0118']
  - what: Family departure and self-chosen name become known to three friends.
    change_cause: REVELATION_OF_PRIOR_STATE
    evidence: ['COTE:Y1V06:spine15:para0336-0352']
  span: {valid_from: Y1V01, valid_until: Y2V01, closed_by: Y2V01, evidence_through: Y1V11.5}
- id: S-Y2
  selector: '@Y2'
  polity: POLITY-HORIKITA (class D at the start; class B by Y2V08)
  role: Leading student and teacher; in Y2V05 opponent of Airi's expulsion who then votes with the class; by Y2V12 one of three remaining friends.
  self_conception: A contributor who admits in Y2V06 that, at bottom, he wants to survive.
  dominant_tensions: [loyalty to friends against irreversible class loss (Y2V05), trust in Kiyotaka against repeated concealment (from Y2V02), contribution as gift against contribution as insurance (from Y2V06)]
  changes_from_prior:
  - what: Learns that Kiyotaka had concealed high ability while being tutored.
    change_cause: KNOWLEDGE
    evidence: ['COTE:Y2V02:spine11:para0339', 'COTE:Y2V02:spine11:para0355-0372']
  - what: Friendship with Haruka is strained by his vote, then partly repaired.
    change_cause: RELATIONSHIP
    evidence: ['COTE:Y2V05:spine17:para0940', 'COTE:Y2V06:spine18:para0012', 'COTE:Y2V07:spine18:para0057-0059']
  - what: Names the risk of being cut as a reason to work harder.
    change_cause: CONTEXT
    evidence: ['COTE:Y2V06:spine14:para1309']
  span: {valid_from: Y2V01, valid_until: Y3V01, closed_by: Y3V01, evidence_through: Y2V12}
- id: S-Y3V04
  selector: '@Y3V04'
  polity: POLITY-HORIKITA (class A at the start of year 3)
  role: Tactical contributor; protected VIP in Y3V03 who supplies others and is eliminated; named only in Y3V04.
  self_conception: UNKNOWN beyond confidence in his written ability.
  dominant_tensions: [wants a real explanation from Kiyotaka and receives none]
  changes_from_prior:
  - what: Kiyotaka leaves the class; Yukimura was told nothing.
    change_cause: CONTEXT
    evidence: ['COTE:Y3V01:spine12:para0195-0197', 'COTE:Y3V01:spine14:para0571-0573']
  span: {valid_from: Y3V01, valid_until: Y3V04, closed_by: Y3V05, evidence_through: Y3V04}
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
  event: Mother, who had given him the name Teruhiko, leaves him, his sister and his father; he cannot accept that name and begins to call himself Keisei, the name his father had wanted.
  occurred: early childhood
  disclosed: Y1V06, to Kiyotaka, Haruka and Akito
  known_to_character: 'yes'
  evidence: ['COTE:Y1V06:spine15:para0345-0352', COTE:Y1V06:spine15:para0339, COTE:Y1V06:spine15:para0345 to COTE:Y1V06:spine15:para0352]
  span: {valid_from: pre-Y1, valid_until: null, closed_by: null, evidence_through: Y1V06}
- id: H02
  event: Much older sister, training to teach, uses him as a pupil with very hard problems; he chooses to develop study and drop sport.
  occurred: from before or during primary school
  disclosed: Y1V08, in the dark dormitory
  known_to_character: 'yes'
  evidence: ['COTE:Y1V08:spine15:para0542-0545']
  span: {valid_from: pre-Y1, valid_until: null, closed_by: null, evidence_through: Y1V08}
- id: H03
  event: Tutors a middle-school classmate overnight and finds it unbearable.
  occurred: middle school
  disclosed: Y1V06, to Kiyotaka
  known_to_character: 'yes'
  evidence: ['COTE:Y1V06:spine14:para0366-0368']
  span: {valid_from: pre-Y1, valid_until: null, closed_by: null, evidence_through: Y1V06}
- id: H04
  event: 'Serves as an unwitting decoy in the ship exam: believes Kiyotaka holds the special role that is really Karuizawa''s.'
  occurred: Y1V04
  disclosed: Y1V04, to the reader
  known_to_character: No scene found in which he is told the truth
  evidence: ['COTE:Y1V04:spine37:para0057-0099', 'COTE:Y1V04:spine39:para0020', 'COTE:Y1V04:spine39:para0045']
  span: {valid_from: Y1V04, valid_until: null, closed_by: null, evidence_through: Y1V04}
- id: H05
  event: Hurts his ankle as responsible student and confesses humiliation to Ishizaki and the group.
  occurred: Y1V08
  disclosed: Y1V08
  known_to_character: 'yes'
  evidence: ['COTE:Y1V08:spine15:para0158-0192', 'COTE:Y1V08:spine15:para0548-0557']
  span: {valid_from: Y1V08, valid_until: null, closed_by: null, evidence_through: Y1V08}
- id: H06
  event: Votes for Haruka's expulsion on ballot 21 and says so; ballot 22 expels Airi unanimously.
  occurred: Y2V05
  disclosed: Y2V05
  known_to_character: 'yes'
  evidence: ['COTE:Y2V05:spine17:para0926', 'COTE:Y2V05:spine17:para0938-0941', 'COTE:Y2V05:spine17:para1020']
  span: {valid_from: Y2V05, valid_until: null, closed_by: null, evidence_through: Y2V05}
motives:
- id: M01
  motive: To hold a place he has earned by being useful.
  protected_interest: The right to respect his own conduct.
  basis: SELF_REPORT
  yields_to: [M03 when a large class loss is imminent]
  span: {valid_from: Y1V06, valid_until: null, closed_by: null, evidence_through: Y2V06}
  evidence: ['COTE:Y1V06:spine14:para0372-0376', 'COTE:Y1V09:spine16:para0812', 'COTE:Y2V06:spine14:para1309']
- id: M02
  motive: Not to resemble the parent who left.
  protected_interest: The family that remained, carried in the chosen name.
  basis: INFERRED
  yields_to: [M03 in Y2V05]
  span: {valid_from: Y1V06, valid_until: null, closed_by: null, evidence_through: Y2V05}
  evidence: ['COTE:Y1V06:spine14:para0378', 'COTE:Y1V06:spine15:para0345-0352']
- id: M03
  motive: To graduate from Class A and, from Y2V06, not be cut.
  protected_interest: His own future.
  basis: SELF_REPORT
  yields_to: ['conscience in small and medium matters: owns up, takes risks as responsible student']
  span: {valid_from: Y1V01, valid_until: null, closed_by: null, evidence_through: Y2V06}
  evidence: ['COTE:Y1V06:spine15:para0220', 'COTE:Y2V05:spine17:para0898', 'COTE:Y2V06:spine14:para1304-1309']
- id: M04
  motive: To be dealt with openly.
  protected_interest: His dignity as friend and teacher.
  basis: ENACTED
  yields_to: ['group peace, after a stated protest']
  span: {valid_from: Y1V06, valid_until: null, closed_by: null, evidence_through: Y3V01}
  evidence: ['COTE:Y1V06:spine14:para0319', 'COTE:Y2V02:spine11:para0339', 'COTE:Y3V01:spine14:para0571']
rules:
- id: R01
  revises: null
  trigger: A classmate or friend lacks academic ability but is willing to work.
  appraisal: This is a defined task that I can do better than others here.
  competing_priorities: [his own study time, dislike of careless learners]
  winning_priority: take responsibility for the result
  response_family: [test for weak points first, prepare materials, explain in ordered steps, 'check results, then prescribe rest']
  excludes: [mocking the learner, abandoning the task halfway]
  counterconditions: [learner will not concentrate, 'more learners than he thinks he can teach: he first refers Airi to Horikita''s group, Y1V06', first-year entry period before Y1V06]
  alternatives: [Raising the class average for his own graduation]
  characteristic_error: Lectures at greater length than the listener can use.
  relationship_scope: class, strongest with friends
  mode: ORDINARY_DOMINANT
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  occurrences: ['Tutors Haruka and Akito, Y1V06', 'Mock tests for the group, Y1V09', 'Explains learning to Airi, Y2V04.5', 'Assists weaker students, Y2V09']
  evidence: ['COTE:Y1V06:spine14:para0220-0231', 'COTE:Y1V09:spine16:para0800-0815', 'COTE:Y2V04.5:spine14:para0254-0269', 'COTE:Y2V09:spine17:para0004']
  counterevidence: ['COTE:Y1V06:spine14:para0366-0368', 'COTE:Y1V06:spine15:para0390-0393']
  disconfirmed_by: At @Y2 or later he refuses a willing learner while he has time.
  span: {valid_from: Y1V06, valid_until: null, closed_by: null, evidence_through: Y2V09}
  epistemic_status: ANALYTICAL_INFERENCE
  tests: []
- id: R02
  revises: null
  trigger: He discovers that a friend let him act on a false picture.
  appraisal: I was managed; my help was not needed or not trusted.
  competing_priorities: [keep the friendship, protect his dignity, avoid spoiling the group]
  winning_priority: demand the reason, then find terms on which to continue
  response_family: [airing the suspicion before others while unexplained, visible agitation while waiting, surname instead of given name, direct question about trust, accept a narrowed version and resume his role]
  excludes: [passing on what he is then told in confidence, revenge, pretending not to mind]
  counterconditions: [he does not learn of the deception, others are present whom the disclosure would harm]
  alternatives: ['Injured rank: the pupil outscored the teacher']
  characteristic_error: Limits the grievance to what can be repaired and leaves the rest unasked.
  relationship_scope: Kiyotaka; extension to others is untested
  mode: ACUTE_STRESS
  support_class: BOUNDED_EXTRAPOLATION
  maturity: OBSERVED
  occurrences: ['Perfect mathematics score, Y2V02', 'Unannounced transfer, Y3V01 (echo only: he asks once, is refused and does not press)']
  evidence: ['COTE:Y2V02:spine11:para0003-0010', 'COTE:Y2V02:spine11:para0036', 'COTE:Y2V02:spine11:para0220-0224', 'COTE:Y2V02:spine11:para0339', 'COTE:Y2V02:spine11:para0355-0372', 'COTE:Y3V01:spine12:para0195', 'COTE:Y3V01:spine14:para0571']
  counterevidence: ['COTE:Y3V01:spine14:para0595']
  disconfirmed_by: He meets a comparable concealment with indifference or lasting sabotage.
  span: {valid_from: Y2V02, valid_until: null, closed_by: null, evidence_through: Y3V01}
  epistemic_status: ANALYTICAL_INFERENCE
  tests: []
- id: R03
  revises: null
  trigger: A friend's place is set against a large and irreversible class loss.
  appraisal: Opposition is right between friends; the loss will ruin everyone, me included.
  competing_priorities: [friendship, Class A, own survival, fairness]
  winning_priority: avoid the loss
  response_family: [raise hand for the friend, say the cost aloud, deny having decided, vote with the class, confess and bow]
  excludes: [concealing his vote, claiming that the outcome was clean, leading the attack on the friend]
  counterconditions: [another candidate or a third option remains, loss is small or recoverable]
  alternatives: ['Pure self-preservation, which he himself names', Submission to Kiyotaka's authority]
  characteristic_error: Speaks his arithmetic at the worst moment for the friend.
  relationship_scope: close friends under a collective deadline
  mode: ACUTE_STRESS
  support_class: BOUNDED_EXTRAPOLATION
  maturity: OBSERVED
  occurrences: ['Ballots on Haruka and Airi, Y2V05']
  evidence: ['COTE:Y1V10:spine15:para0105', 'COTE:Y2V05:spine17:para0885', 'COTE:Y2V05:spine17:para0898-0905', 'COTE:Y2V05:spine17:para0938-0941']
  counterevidence: ['COTE:Y2V05:spine17:para0885', 'COTE:Y2V05:spine17:para1040']
  disconfirmed_by: Under an equal loss and no alternative he holds out for a friend to the deadline.
  span: {valid_from: Y2V05, valid_until: null, closed_by: null, evidence_through: Y2V05}
  epistemic_status: ANALYTICAL_INFERENCE
  tests: []
- id: R04
  revises: null
  trigger: He is physically failing while others depend on him.
  appraisal: I am lowering the group and should have been the example.
  competing_priorities: [hide it, keep working, ask for help]
  winning_priority: conceal and persist, until safety or kindness allows confession
  response_family: [self-reproach, ask that the injury stay quiet, continue despite pain, turn down help that a hostile member objects to so that the mood of the group does not worsen, apologise and offer compensation]
  excludes: [blaming the stronger members, using injury as an excuse to resign]
  counterconditions: [task is only his own, an organiser removes him from the event]
  alternatives: [Fear of the penalty for the responsible student]
  characteristic_error: Late disclosure deprives the group of time to adjust.
  relationship_scope: groups in which he holds responsibility
  mode: ACUTE_STRESS
  support_class: BOUNDED_EXTRAPOLATION
  maturity: OBSERVED
  occurrences: ['Sports festival placings, Y1V05 (worry for the class only; nothing hidden)', 'Camp run, cleaning, confession and offer of points, Y1V08 (one episode)']
  evidence: ['COTE:Y1V08:spine15:para0276-0288', 'COTE:Y1V05:spine28:para0098-0105', 'COTE:Y1V08:spine15:para0164', 'COTE:Y1V08:spine15:para0189-0192', 'COTE:Y1V08:spine15:para0553-0557', 'COTE:Y1V08:spine16:para0017', 'COTE:Y1V08:spine16:para0052']
  counterevidence: ['COTE:Y1V05:spine28:para0098-0101']
  disconfirmed_by: While responsible for others he blames them for his own physical failure.
  span: {valid_from: Y1V05, valid_until: null, closed_by: null, evidence_through: Y1V08}
  epistemic_status: ANALYTICAL_INFERENCE
  tests: []
- id: R05
  revises: null
  trigger: He disagrees with the class leader about strategy.
  appraisal: My reasoning may save the class; the leader can be wrong.
  competing_priorities: [class order, being heard, not losing time]
  winning_priority: put the argument forward with reasons
  response_family: [raise a hand or stand, state costs and benefits, support her where he judges her right]
  excludes: [factional sabotage, silent sulking as a settled policy]
  counterconditions: ['@Y1 before Y1V11.5: refusal by the leader leads him to act behind her back', crisis in which the leader has already bound the class]
  alternatives: [Seeks recognition as strategist]
  characteristic_error: Overrates a plan once it is his.
  relationship_scope: Horikita and the assembled class
  mode: STRATEGIC_DOMINANT
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  occurrences: ['Protect Point argument, Y2V05', 'Rejects losing 350 points for Horikita, Y2V05', 'Cautions against rating alone, Y3V01']
  evidence: ['COTE:Y1V11.5:spine12:para0126', 'COTE:Y2V05:spine13:para0394-0407', 'COTE:Y2V05:spine17:para0327-0330', 'COTE:Y3V01:spine16:para0200']
  counterevidence: ['COTE:Y1V11:spine16:para0641-0662']
  disconfirmed_by: After Y1V11.5 he again runs a secret negotiation against an explicit refusal.
  span: {valid_from: Y1V11.5, valid_until: null, closed_by: null, evidence_through: Y3V01}
  epistemic_status: ANALYTICAL_INFERENCE
  tests: []
- id: R06
  revises: null
  trigger: He realises that something he did or said was wrong or unauthorised.
  appraisal: I should bear this myself.
  competing_priorities: [avoid blame, keep a promise of secrecy, put it right]
  winning_priority: say it to the person concerned, sooner or later
  response_family: [plain apology, own the act without naming accomplices as authors, withdraw a sweeping judgement]
  excludes: [indefinite concealment, counter-accusation]
  counterconditions: [the matter is his family or his reason for applying, a friend asked him to wait]
  alternatives: ['Relief-seeking: he cannot stand carrying it']
  characteristic_error: Confession eases him without repairing the other person.
  relationship_scope: general
  mode: ORDINARY_DOMINANT
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  occurrences: ['Apologises for saying too much about his mother, Y1V06', 'Apologises over mocking a pastime, Y1V07', 'Tells Horikita of the approach to Katsuragi, Y1V11.5', 'Announces his vote, Y2V05', 'Apologises for a wrong answer, Y2V10']
  evidence: ['COTE:Y1V06:spine15:para0348', 'COTE:Y1V07:spine12:para0071-0072', 'COTE:Y1V11.5:spine12:para0086', 'COTE:Y2V05:spine17:para0938-0941', 'COTE:Y2V10:spine16:para0178']
  counterevidence: ['COTE:Y1V11:spine16:para0965-0966']
  disconfirmed_by: He is shown hiding a serious fault from the injured person over time with no intention of telling.
  span: {valid_from: Y1V06, valid_until: null, closed_by: null, evidence_through: Y2V10}
  epistemic_status: ANALYTICAL_INFERENCE
  tests: []
knowledge:
- id: K01
  proposition: Kiyotaka was the special role-holder in the rabbit group.
  state: believed
  route: shown a phone by Kiyotaka
  from: Y1V04
  false_belief: true
  evidence: ['COTE:Y1V04:spine39:para0045', 'COTE:Y1V04:spine37:para0064']
  span: {valid_from: Y1V04, valid_until: null, closed_by: null, evidence_through: Y1V04}
- id: K02
  proposition: Someone other than Horikita has been directing Class D's hidden strategies.
  state: suspected
  route: own reasoning
  from: Y1V07
  false_belief: false
  evidence: ['COTE:Y1V07:spine16:para0229-0260']
  span: {valid_from: Y1V07, valid_until: null, closed_by: null, evidence_through: Y1V07}
- id: K03
  proposition: Kiyotaka can score perfectly in mathematics and may hide more.
  state: knows, with extent unknown to him
  route: published results and Horikita's explanation
  from: Y2V02
  false_belief: 'partly: he resolves to treat the other subjects as really ordinary'
  evidence: ['COTE:Y2V02:spine11:para0359-0372']
  span: {valid_from: Y2V02, valid_until: null, closed_by: null, evidence_through: Y2V02}
- id: K04
  proposition: He himself could be the next student expelled.
  state: believes possible
  route: reasoning after Airi's expulsion
  from: Y2V06
  false_belief: false
  evidence: ['COTE:Y2V06:spine14:para1309']
  span: {valid_from: Y2V06, valid_until: null, closed_by: null, evidence_through: Y2V06}
- id: K05
  proposition: The full reason for Kiyotaka's transfer.
  state: UNKNOWN to him
  route: asked and refused
  from: Y3V01
  false_belief: false
  evidence: ['COTE:Y3V01:spine14:para0571-0573']
  span: {valid_from: Y3V01, valid_until: null, closed_by: null, evidence_through: Y3V01}
- id: K06
  proposition: Airi's work on television.
  state: UNKNOWN
  route: Haruka meant to tell Kiyotaka together with him; whether she told Yukimura is not stated
  from: Y3V02
  false_belief: false
  evidence: ['COTE:Y3V02:spine16:para0335']
  span: {valid_from: Y3V02, valid_until: null, closed_by: null, evidence_through: Y3V02}
relationships:
- id: D01
  toward: COTE_CHAR_AYANOKOJI_KIYOTAKA
  trust: Warm in Y1; damaged and rebuilt on narrower terms in Y2V02; unresolved after the transfer.
  leverage_and_dependence: Kiyotaka holds the facts and uses that; Yukimura gives tutoring and moral support.
  disclosure: Tells him family matters, ambition and doubt; receives little back.
  refusal_capacity: Can protest and question; finally yields to the version given.
  modifies: ['R02: main object', 'R06: the usual hearer of retracted confessions']
  span: {valid_from: Y1V04, valid_until: null, closed_by: null, evidence_through: Y3V01}
  evidence: ['COTE:Y1V06:spine14:para0366-0378', 'COTE:Y1V11.5:spine12:para0056-0065', 'COTE:Y2V02:spine11:para0355-0372', 'COTE:Y2V05:spine17:para1040', 'COTE:Y3V01:spine14:para0557-0573']
- id: D02
  toward: COTE_CHAR_HASEBE_HARUKA
  trust: Affection with exasperation; ashamed distance after his vote in Y2V05; renewed by Y2V12.
  leverage_and_dependence: She draws him into company; he teaches her.
  disclosure: Explains his name to her; does not plead his case after the vote.
  refusal_capacity: Low in teasing, firm in arithmetic.
  modifies: ['R03: he opposed, then voted for her expulsion']
  span: {valid_from: Y1V06, valid_until: null, closed_by: null, evidence_through: Y2V12}
  evidence: ['COTE:Y1V06:spine15:para0332-0359', 'COTE:Y2V02:spine11:para0382-0390', 'COTE:Y2V05:spine17:para0898-0941', 'COTE:Y2V06:spine14:para0985', 'COTE:Y2V06:spine18:para0012', 'COTE:Y2V07:spine18:para0057-0059', 'COTE:Y2V12:spine15:para0073']
- id: D03
  toward: COTE_CHAR_SAKURA_AIRI
  trust: Mild, considerate, not intimate.
  leverage_and_dependence: He can offer teaching; she asks little.
  disclosure: UNKNOWN
  refusal_capacity: Politely sets conditions at her entry.
  modifies: ['R01: offers to teach her, Y2V04.5', 'R03: final vote against her, Y2V05']
  span: {valid_from: Y1V06, valid_until: null, closed_by: null, evidence_through: Y2V05}
  evidence: ['COTE:Y1V06:spine15:para0390-0403', 'COTE:Y1V07:spine12:para0071-0072', 'COTE:Y2V04.5:spine14:para0254-0269', 'COTE:Y2V05:spine17:para0885', 'COTE:Y2V05:spine17:para1020']
- id: D04
  toward: COTE_CHAR_MIYAKE_AKITO
  trust: Easy and practical; first person he asks about the transfer in Y3V01.
  leverage_and_dependence: Relies on him where force or steadiness is needed; tutors him.
  disclosure: Ordinary; answers his hard questions honestly.
  refusal_capacity: Ordinary.
  modifies: ['R03: Akito''s question draws the forecast']
  span: {valid_from: Y1V06, valid_until: null, closed_by: null, evidence_through: Y3V01}
  evidence: ['COTE:Y1V06:spine15:para0359', 'COTE:Y1V09:spine16:para0832-0840', 'COTE:Y1V10:spine15:para0095-0105', 'COTE:Y3V01:spine12:para0195']
- id: D05
  toward: COTE_CHAR_HORIKITA_SUZUNE
  trust: Resentment of her manner until Y1V11.5; from then conditional confidence.
  leverage_and_dependence: Her leadership is his route to Class A.
  disclosure: Brings her ideas and faults.
  refusal_capacity: Reserves the right to oppose; in Y2V05 would have let her go rather than lose 350 points.
  modifies: ['R05: applies here']
  span: {valid_from: Y1V06, valid_until: null, closed_by: null, evidence_through: Y2V05}
  evidence: ['COTE:Y1V11.5:spine12:para0107-0126', 'COTE:Y2V05:spine13:para0401-0407', 'COTE:Y2V05:spine17:para0327-0330']
- id: D06
  toward: COTE_CHAR_ISHIZAKI_DAICHI
  trust: Hostility turned to mutual respect in one week.
  leverage_and_dependence: Needed his running; owed him an example.
  disclosure: Weeps and apologises in his presence.
  refusal_capacity: Holds rules against him as responsible student.
  modifies: ['R04: hearer of the confession']
  span: {valid_from: Y1V08, valid_until: null, closed_by: null, evidence_through: Y1V08}
  evidence: ['COTE:Y1V08:spine15:para0548-0566', 'COTE:Y1V08:spine16:para0052-0056']
ordinary_life:
- id: P01
  item: Organic food, attention to additives
  category: EXPLICIT_PREFERENCE
  audience_and_constraint: told to friends; began after illness following the island
  occurrences: [Y1V06]
  evidence: ['COTE:Y1V06:spine15:para0279-0282']
  span: {valid_from: Y1V03, valid_until: null, closed_by: null, evidence_through: Y1V06}
- id: P02
  item: Shopping where unit prices are lower
  category: EXPLICIT_PREFERENCE
  audience_and_constraint: advice to Haruka
  occurrences: [Y1V06]
  evidence: ['COTE:Y1V06:spine15:para0285']
  span: {valid_from: Y1V06, valid_until: null, closed_by: null, evidence_through: Y1V06}
- id: P03
  item: Ice cream outside the shop
  category: ACCOMMODATION
  audience_and_constraint: proposed by friends; calls it childish, seems pleased (Kiyotaka's reading)
  occurrences: [Y1V06]
  evidence: ['COTE:Y1V06:spine15:para0273-0276']
  span: {valid_from: Y1V06, valid_until: null, closed_by: null, evidence_through: Y1V06}
- id: P04
  item: Karaoke, five songs
  category: SITUATIONAL_CHOICE
  audience_and_constraint: with the group
  occurrences: [Y1V07]
  evidence: ['COTE:Y1V07:spine20:para0389-0408']
  span: {valid_from: Y1V07, valid_until: null, closed_by: null, evidence_through: Y1V07}
- id: P05
  item: Study during holidays
  category: REPEATED_VOLUNTARY_CHOICE
  audience_and_constraint: self-imposed and instrumental; pleasure not stated
  occurrences: [Y1V06, Y1V07]
  evidence: ['COTE:Y1V07:spine12:para0276-0280', 'COTE:Y1V06:spine15:para0203']
  span: {valid_from: Y1V06, valid_until: null, closed_by: null, evidence_through: Y1V07}
- id: P06
  item: School trip to Kyoto
  category: EXPLICIT_PREFERENCE
  audience_and_constraint: volunteers as captain and loses at once
  occurrences: [Y2V05]
  evidence: ['COTE:Y2V05:spine13:para0286-0291']
  span: {valid_from: Y2V05, valid_until: null, closed_by: null, evidence_through: Y2V05}
- id: P07
  item: Private leisure in years 2 and 3
  category: UNKNOWN
  audience_and_constraint: only that he spends time with Haruka and Akito
  occurrences: []
  evidence: ['COTE:Y2V12:spine15:para0073']
  span: {valid_from: Y2V12, valid_until: null, closed_by: null, evidence_through: Y2V12}
written_speech:
- id: V01
  span: {valid_from: Y1V06, valid_until: null, closed_by: null, evidence_through: Y2V05}
  recipient_or_mode: friends from Y1V06
  self_reference: 俺
  address: 清隆, 明人, 波瑠加, 愛里; おまえ
  register: 'plain, complete sentences: verdict, reasons, qualification'
  under_stress: restarts with いや and ただ; retracts with 忘れてくれ
  would_be_wrong: [honorifics to friends, ornate metaphor, using きよぽん]
  voice_coverage: unprofiled
  voice_permission: VOICE_REGISTER_ONLY
  evidence: ['COTE:Y1V06:spine15:para0359', 'COTE:Y1V06:spine15:para0371', 'COTE:Y2V02:spine11:para0366-0372', 'COTE:Y2V05:spine17:para1040']
- id: V02
  span: {valid_from: Y1V03, valid_until: null, closed_by: null, evidence_through: Y3V01}
  recipient_or_mode: class debate
  self_reference: 俺; in the island quarrel of Y1V03 also 僕 for himself and 僕ら for the boys
  address: surnames
  register: structured, costs and numbers, concedes in advance
  under_stress: louder, short curse; glasses pushed up
  would_be_wrong: [emotional appeal without reasons, mockery of weak students after Y1V06]
  voice_coverage: unprofiled
  voice_permission: VOICE_REGISTER_ONLY
  evidence: ['COTE:Y1V03:spine17:para0071', 'COTE:Y1V03:spine17:para0077', 'COTE:Y2V05:spine13:para0367-0407', 'COTE:Y2V05:spine17:para0327-0330', 'COTE:Y3V01:spine16:para0200']
- id: V03
  span: {valid_from: Y1V04, valid_until: null, closed_by: null, evidence_through: Y1V11}
  recipient_or_mode: rivals and other classes
  self_reference: 俺
  address: surname; 一之瀬さん in Y1V04; おまえ to Katsuragi
  register: formal effort that breaks into provocation
  under_stress: taunts poorly, then freezes
  would_be_wrong: [smooth persuasion, menace]
  voice_coverage: unprofiled
  voice_permission: VOICE_PARAPHRASE_ONLY
  evidence: ['COTE:Y1V04:spine33:para0014', 'COTE:Y1V11:spine16:para0900-0906']
- id: V04
  span: {valid_from: Y2V02, valid_until: null, closed_by: null, evidence_through: Y3V01}
  recipient_or_mode: anger at Kiyotaka
  self_reference: 俺
  address: 綾小路 in place of 清隆 when he is most hurt; 清隆 returns as he settles
  register: accusation framed as a question
  under_stress: pauses, looks away, long sigh
  would_be_wrong: [cold sarcasm, instant forgiveness]
  voice_coverage: unprofiled
  voice_permission: VOICE_REGISTER_ONLY
  evidence: ['COTE:Y2V02:spine11:para0036', 'COTE:Y2V02:spine11:para0339', 'COTE:Y3V01:spine12:para0195']
- id: V05
  span: {valid_from: Y2V12, valid_until: null, closed_by: null, evidence_through: Y2V12}
  recipient_or_mode: thought
  self_reference: UNKNOWN
  address: none
  register: 'brief third-person report only: irritation, self-steadying'
  under_stress: UNKNOWN
  would_be_wrong: [invented first-person monologue]
  voice_coverage: unprofiled
  voice_permission: VOICE_ABSTAIN
  evidence: ['COTE:Y2V12:spine15:para0070-0086']
abilities:
- id: A01
  capacity: Written examinations across subjects
  demonstrated: true
  limits: A recall failure under match pressure in Y2V10; penalties can beat him
  willingness: Very high
  evidence: ['COTE:Y1V01:spine25:para0088', 'COTE:Y2V07:spine11:para0095', 'COTE:Y2V08:spine12:para0064', 'COTE:Y2V10:spine16:para0166-0178', 'COTE:Y3V01:spine18:para0367']
  span: {valid_from: Y1V01, valid_until: null, closed_by: null, evidence_through: Y3V01}
- id: A02
  capacity: Diagnostic teaching
  demonstrated: true
  limits: In Y2V08 Kiyotaka rates Horikita above him as an educator
  willingness: High from Y1V06
  evidence: ['COTE:Y1V06:spine14:para0445-0480', 'COTE:Y1V09:spine16:para0800-0808', 'COTE:Y2V08:spine12:para0031']
  span: {valid_from: Y1V06, valid_until: null, closed_by: null, evidence_through: Y2V08}
- id: A03
  capacity: Stamina, running, sport
  demonstrated: true
  limits: Persistently weak
  willingness: Tries hard when others depend on him
  evidence: ['COTE:Y1V05:spine28:para0098-0106', 'COTE:Y1V08:spine15:para0545', 'COTE:Y1V08:spine15:para0158-0164']
  span: {valid_from: Y1V01, valid_until: null, closed_by: null, evidence_through: Y1V08}
- id: A04
  capacity: Persuasion by argument
  demonstrated: true
  limits: Good before an assembled class (Y2V05); poor in hostile bargaining (Y1V11)
  willingness: High
  evidence: ['COTE:Y2V05:spine13:para0404-0426', 'COTE:Y1V11:spine16:para0902-0906']
  span: {valid_from: Y1V11, valid_until: null, closed_by: null, evidence_through: Y2V05}
- id: A05
  capacity: Deception within a rule-bound game
  demonstrated: true
  limits: Misled his own representative too
  willingness: Uses it to break a stalemate
  evidence: ['COTE:Y2V12:spine15:para0176-0188']
  span: {valid_from: Y2V12, valid_until: null, closed_by: null, evidence_through: Y2V12}
stress:
- id: T01
  load: Class assignment and loss of guarantees, Y1V01
  observed_change: Shouts, sweats, nearly seizes Hirata
  recovery: Steps back when Kushida intervenes
  singular: false
  evidence: ['COTE:Y1V01:spine25:para0108-0109', 'COTE:Y1V01:spine25:para0119-0122']
  span: {valid_from: Y1V01, valid_until: null, closed_by: null, evidence_through: Y1V01}
- id: T02
  load: Injury and responsibility, Y1V08
  observed_change: Secrecy, overexertion, then tears in the dark
  recovery: Accepts help and thanks the group
  singular: false
  evidence: ['COTE:Y1V08:spine15:para0164-0192', 'COTE:Y1V08:spine15:para0553-0557', 'COTE:Y1V08:spine16:para0027-0028']
  span: {valid_from: Y1V08, valid_until: null, closed_by: null, evidence_through: Y1V08}
- id: T03
  load: Discovery of Kiyotaka's score, Y2V02
  observed_change: Leg-jiggling, pressing questions, urge to leave the group
  recovery: Sets terms for himself the same day
  singular: true
  evidence: ['COTE:Y2V02:spine11:para0003-0010', 'COTE:Y2V02:spine11:para0362-0372']
  span: {valid_from: Y2V02, valid_until: null, closed_by: null, evidence_through: Y2V02}
- id: T04
  load: Expulsion of Airi, Y2V05-Y2V06
  observed_change: Vacillation, confession, self-doubt, fear of being next
  recovery: 'Partial: resumes contact in Y2V07; inner settlement UNKNOWN'
  singular: true
  evidence: ['COTE:Y2V05:spine17:para0898-0941', 'COTE:Y2V05:spine17:para1040', 'COTE:Y2V06:spine14:para1304-1309', 'COTE:Y2V07:spine18:para0057-0059']
  span: {valid_from: Y2V05, valid_until: null, closed_by: null, evidence_through: Y2V07}
negative_constraints:
- id: N01
  unlikely: Accepts being called Teruhiko by friends
  basis: AVERSION
  scope: intimate address; official lists are tolerated
  evidence: ['COTE:Y1V06:spine15:para0336-0352']
  span: {valid_from: pre-Y1, valid_until: null, closed_by: null, evidence_through: Y1V06}
- id: N02
  unlikely: Uses Haruka's nickname for Kiyotaka
  basis: REFUSAL
  scope: group
  evidence: ['COTE:Y1V06:spine15:para0371']
  span: {valid_from: Y1V06, valid_until: null, closed_by: null, evidence_through: Y1V06}
- id: N03
  unlikely: Gives up a protection fairly won because others resent it
  basis: REFUSAL
  scope: stated conviction, not tested
  evidence: ['COTE:Y1V11:spine15:para0110-0112']
  span: {valid_from: Y1V11, valid_until: null, closed_by: null, evidence_through: Y1V11}
- id: N04
  unlikely: Explains to casual inquirers why he applied to the school
  basis: REFUSAL
  scope: '@Y1; later state unknown'
  evidence: ['COTE:Y1V06:spine15:para0211']
  span: {valid_from: Y1V06, valid_until: null, closed_by: null, evidence_through: Y1V06}
counterexamples:
- id: X01
  against: A purely class-minded or self-minded account
  conduct: Opens the stairway door for Karuizawa, whom he dislikes
  resolution: Moral impulse precedes calculation when harm is in front of him; he lacks the means to finish
  evidence: ['COTE:Y1V04:spine29:para0007-0019', 'COTE:Y1V04:spine29:para0029-0040']
  span: {valid_from: Y1V04, valid_until: null, closed_by: null, evidence_through: Y1V04}
- id: X02
  against: The settled contributor of R05
  conduct: Approaches Katsuragi after Horikita refuses
  resolution: Precedes the change stated in Y1V11.5; retained as a countercondition
  evidence: ['COTE:Y1V11:spine16:para0641-0662', 'COTE:Y1V11.5:spine12:para0086']
  span: {valid_from: Y1V11, valid_until: null, closed_by: null, evidence_through: Y1V11.5}
- id: X03
  against: The view that his old contempt is gone
  conduct: Privately ascribes dithering to women in Y2V12, then helps
  resolution: Prejudice persists as thought and is overruled in conduct
  evidence: ['COTE:Y2V12:spine15:para0070-0086', 'COTE:Y1V03:spine17:para0079']
  span: {valid_from: Y1V03, valid_until: null, closed_by: null, evidence_through: Y2V12}
scenario_permissions:
- {domain: canonical encounter, permission: PORTABLE_BOUNDED, voice_permission: VOICE_REGISTER_ONLY, reason: Dense outward evidence at stated selectors., span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {domain: ordinary social, permission: PORTABLE_BOUNDED, voice_permission: VOICE_REGISTER_ONLY, reason: Good for the group and study settings; thin for solitary leisure., span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {domain: high-stakes strategy, permission: CONTEXT_ANCHORED, voice_permission: VOICE_PARAPHRASE_ONLY, reason: Reliable on arguments and costs; R03 rests on one crisis., span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {domain: intimate or romantic, permission: ABSTAIN_CHARACTER_SPECIFIC, voice_permission: VOICE_ABSTAIN, reason: Only bashfulness and general remarks are depicted; no sexual scenario may be built for a student., span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {domain: cross-setting transfer, permission: STRUCTURAL_ONLY, voice_permission: VOICE_PARAPHRASE_ONLY, reason: Usefulness and candour transfer as structure; the school's expulsion economy does not., span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {domain: events at or after Y3V05, permission: ABSTAIN_CHARACTER_SPECIFIC, voice_permission: VOICE_ABSTAIN, reason: Not named there; last action is in Y3V03., span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
abstention:
- {question: 'Why did he apply to this school?', missing_evidence: He refuses to answer., gate: own statement, would_resolve: Explicit reason or family document, span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {question: 'Does he regret the final vote on Airi, and has Haruka forgiven him?', missing_evidence: 'Only a retracted question, relief and small smiles.', gate: direct exchange or interior passage, would_resolve: A scene in which the vote is discussed, span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {question: 'How does he now stand toward Kiyotaka?', missing_evidence: Y3V04 gives only Kiyotaka's estimate., gate: '@Y3V04 or later speech by Yukimura', would_resolve: Any direct meeting after the transfer talk, span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {question: 'Was he ever told how he was used on the ship?', missing_evidence: No disclosure found., gate: textual disclosure, would_resolve: Statement by Kiyotaka or Karuizawa, span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
```
