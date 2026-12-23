---
title: "Hasebe Haruka: Reconstruction Model through Year 3 Volume 5"
series: "Classroom of the Elite / ようこそ実力至上主義の教室へ"
artifact_type: character_reconstruction_model
status: active_provisional
authority_state: accepted_at_boundary_Y3V05
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
character_id: COTE_CHAR_HASEBE_HARUKA
source_boundary: Y3V05
model_version: '1.0'
basis_commit: 7e748fb0688baec7d2b4a1b2f84ee46babbae1cb
calibration: NOT_CALIBRATED_BEYOND_Y2SL
validation_status: "Reviewed against the source by a non-author; sealed probe results and limits in COTE_CHARACTER_VALIDATION_RECORD.md"
do_not_use_as_literary_evidence: true
created_at: '2026-12-22'
---

# Hasebe Haruka: operational model

Haruka (長谷部波瑠加) needs three different settings, and choosing the wrong one gives a wrong person. Before Y2V05 she is relaxed, teasing and selective. From the vote until the festival in Y2V07 she is in acute grief, and R04 replaces most of her ordinary conduct. After the festival she is cooperative and unforgiving at once, and cautious with Kiyotaka. Retrieve the state first, then the listener. The poolside meeting in Y3V05 may be used only as an observed summons; its subject is `UNKNOWN`.

```yaml
identity:
  character_id: COTE_CHAR_HASEBE_HARUKA
  names: {ja: "長谷部波瑠加", romanized: "Hasebe Haruka", aliases: ["Haruka", "波瑠加", "長谷部"]}
  registry_entity_id: null
  monograph: "../../05 Character Monographs/COTE_CHAR_MONOGRAPH_HASEBE_HARUKA_THROUGH_Y3V05.md"
source_boundary:
  admitted_through: Y3V05
  excluded: []
  inspection_lanes: [TEXT]
  interior_access: "Own monologue in Y2V07; Akito's monologue about her in Y2V06; close narration at moments of the Y2V07 bench scene; otherwise Kiyotaka's narration. In Y3 outside view only, partly through Akito's report."
  analyst_exposure: Y3V05
envelope:
  behavioral_breadth: robust
  temporal_continuity: present
  relationship_coverage: specific_deep
  motive_access: direct
  ordinary_life: present
  stress: robust
  written_voice: unprofiled
  negative_constraints: strong
states:
- id: S-Y1
  selector: "@Y1"
  polity: "POLITY-HORIKITA (class D at entry; class C during Y1V09-Y1V11)"
  role: "Self-described loner who becomes the social founder of the Ayanokoji group in Y1V06."
  self_conception: "Someone who does not flock and is close to nobody, with a few exceptions she is pleased about."
  dominant_tensions: ["liking these people against disliking obligation", "curiosity about others against reserve about herself"]
  changes_from_prior:
  - {what: "Finds that a small group suits her and proposes to keep it.", change_cause: RELATIONSHIP, evidence: ["COTE:Y1V06:spine15:para0289-0301"]}
  span: {valid_from: Y1V01, valid_until: Y1V11.5, closed_by: null, evidence_through: Y1V11}
- id: S-Y2
  selector: "@Y2"
  polity: "POLITY-HORIKITA (class D at the start of the year; competing for class A by its end)"
  role: "Airi's closest friend and sponsor; from Y2V05 bereaved dissenter; from the end of Y2V07 returning classmate in a trio with Akito and Keisei."
  self_conception: "From Y2V07: a person with a bad past who had recovered her youth, lost it, and at last cannot forgive herself."
  dominant_tensions: ["protecting Airi against hearing her", "grievance against staying (from Y2V05)", "revenge against sparing Akito (Y2V06 to Y2V07)"]
  changes_from_prior:
  - {what: "From Y2V06: withdraws and isolates herself after Airi's expulsion; gives up the thought of wrecking everything and announces a single act of revenge without saying what it is.", change_cause: CONTEXT, evidence: ["COTE:Y2V06:spine14:para1191-1198", "COTE:Y2V06:spine18:para0010-0025"]}
  - {what: "From Y2V07: the revenge is disclosed as leaving the school after the festival, at the cost of the class's points.", change_cause: REVELATION_OF_PRIOR_STATE, evidence: ["COTE:Y2V07:spine16:para0130-0134", "COTE:Y2V07:spine18:para0025-0031"]}
  - {what: "Discloses that she had resolved to make no high-school friends because of an unnamed past.", change_cause: REVELATION_OF_PRIOR_STATE, evidence: ["COTE:Y2V07:spine10:para0002-0015"]}
  - {what: "Learns that Airi is working again and gives up the plan.", change_cause: KNOWLEDGE, evidence: ["COTE:Y2V07:spine16:para0360-0378", "COTE:Y2V07:spine18:para0021-0034"]}
  span: {valid_from: Y2V01, valid_until: Y2V12.5, closed_by: null, evidence_through: Y2V12}
- id: S-Y3V04
  selector: "@Y3V04"
  polity: "POLITY-HORIKITA (class A)"
  role: "Class member who privately advised (Y3V04) and befriends (from Y3V02) the leader of a rival class."
  self_conception: "Someone without a right to resentment, who from Y3V04 measures her recovery by whether she can use an old nickname."
  dominant_tensions: ["class loyalty against not losing Kiyotaka to expulsion (Y3V04)", "wish for closeness against fear of being a burden"]
  changes_from_prior:
  - {what: "Reads Kiyotaka's class change as possibly her fault, is told otherwise, and accepts a more distant friendship.", change_cause: KNOWLEDGE, evidence: ["COTE:Y3V01:spine14:para0541-0544", "COTE:Y3V02:spine16:para0300-0307"]}
  - {what: "Speaks of Airi as a success to be shared.", change_cause: DEVELOPMENT, evidence: ["COTE:Y3V02:spine16:para0313", "COTE:Y3V02:spine16:para0331-0341"]}
  - {what: "Asks to use the nickname again and invites him out.", change_cause: RELATIONSHIP, evidence: ["COTE:Y3V04:spine16:para0160-0168"]}
  span: {valid_from: Y3V01, valid_until: Y3V04, closed_by: null, evidence_through: Y3V04}
- id: S-Y3V05
  selector: "@Y3V05"
  polity: "POLITY-HORIKITA (class A)"
  role: "Summons Kiyotaka discreetly by the ship's pool; content withheld."
  self_conception: "UNKNOWN beyond the prior state"
  dominant_tensions: ["UNKNOWN"]
  changes_from_prior: []
  span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}
history:
- {id: H01, event: "Something in her past for which she calls herself a bad person; distance from former friends follows.", occurred: "before high school", disclosed: "Y2V07, to the reader, unnamed", known_to_character: "always", evidence: ["COTE:Y2V07:spine10:para0002-0015"], span: {valid_from: pre-Y1, valid_until: null, closed_by: null, evidence_through: Y2V07}}
- {id: H02, event: "Confides a serious private matter, apparently touching her family, to Kushida.", occurred: "by Y2V05, exact time UNKNOWN", disclosed: "threat in Y2V05; hint in Y2V07", known_to_character: "yes; learns in Y2V05 that Kushida will use it", evidence: ["COTE:Y1V06:spine15:para0250", "COTE:Y2V05:spine17:para0721-0723", "COTE:Y2V07:spine16:para0305-0309"], span: {valid_from: Y1V06, valid_until: null, closed_by: null, evidence_through: Y2V07}}
- {id: H03, event: "Founds the five-person group and its naming rule.", occurred: "Y1V06", disclosed: "Y1V06", known_to_character: "yes", evidence: ["COTE:Y1V06:spine15:para0289-0322", "COTE:Y1V06:spine15:para0407-0440"], span: {valid_from: Y1V06, valid_until: Y2V05, closed_by: null, evidence_through: Y1V06}}
- {id: H04, event: "Offers to be expelled in Airi's place, then votes for Airi's expulsion in the final round.", occurred: "Y2V05", disclosed: "Y2V05", known_to_character: "yes", evidence: ["COTE:Y2V05:spine17:para0910-0921", "COTE:Y2V05:spine17:para1008-1020"], span: {valid_from: Y2V05, valid_until: null, closed_by: null, evidence_through: Y2V05}}
- {id: H05, event: "Is absent for about a week, confronts Horikita with Kiyotaka present, and later tells Akito that she will take revenge once and by herself; the means is not said.", occurred: "Y2V06", disclosed: "Y2V06, to Akito only", known_to_character: "yes", evidence: ["COTE:Y2V06:spine14:para1191-1253", "COTE:Y2V06:spine18:para0014-0025"], span: {valid_from: Y2V06, valid_until: Y2V07, closed_by: Y2V07, evidence_through: Y2V06}}
- {id: H08, event: "Carries a withdrawal letter and means to leave after the festival, Akito with her; gives it up the same day.", occurred: "Y2V07", disclosed: "Y2V07, to Kiyotaka and then to the class", known_to_character: "yes", evidence: ["COTE:Y2V07:spine16:para0130-0134", "COTE:Y2V07:spine18:para0025-0032"], span: {valid_from: Y2V07, valid_until: Y2V07, closed_by: Y2V07, evidence_through: Y2V07}}
- {id: H09, event: "Speaks to Kiyotaka alone in the shopping mall for the first time since the festival: starts on the old nickname and corrects it to 綾小路くん, says that she has lately been able to smile a little more and does not know whether that comes from accepting what happened to Airi or from time passing, and haltingly begins to ask him to join her, Akito and Keisei. Amasawa interrupts and she leaves.", occurred: "Y2V12", disclosed: "Y2V12", known_to_character: "yes, except that he signalled for the interruption", evidence: ["COTE:Y2V12:spine13:para0278-0311"], span: {valid_from: Y2V12, valid_until: null, closed_by: null, evidence_through: Y2V12}}
- {id: H06, event: "Gives Kiyotaka advice that he says helped him avoid a responsibility expulsion.", occurred: "before or during Y3V04", disclosed: "Y3V04, content unstated", known_to_character: "yes", evidence: ["COTE:Y3V04:spine16:para0152-0158"], span: {valid_from: Y3V04, valid_until: null, closed_by: null, evidence_through: Y3V04}}
- {id: H07, event: "Beckons Kiyotaka from the poolside; the talk is cut.", occurred: "Y3V05", disclosed: "gesture only", known_to_character: "yes", evidence: ["COTE:Y3V05:spine12:para0598-0611"], span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
motives:
- id: M01
  motive: "To have friends who may come, refuse and keep their secrets."
  protected_interest: "Freedom from obligation and from questions about her past."
  basis: SELF_REPORT
  yields_to: ["M02 in a crisis"]
  span: {valid_from: Y1V06, valid_until: null, closed_by: null, evidence_through: Y2V07}
  evidence: ["COTE:Y1V06:spine15:para0232", "COTE:Y1V06:spine15:para0289-0301", "COTE:Y1V07.5:spine12:para0948", "COTE:Y1V08:spine15:para0213", "COTE:Y2V07:spine10:para0013-0019"]
- id: M02
  motive: "To keep the few people she has chosen from being expelled or hurt."
  protected_interest: "The circle as such, and Airi within it."
  basis: ENACTED
  yields_to: ["The friend's own decision, once it reaches her unmistakably"]
  span: {valid_from: Y1V06, valid_until: null, closed_by: null, evidence_through: Y3V04}
  evidence: ["COTE:Y1V06:spine14:para0501", "COTE:Y1V10:spine16:para0587", "COTE:Y2V05:spine17:para0910-0921", "COTE:Y3V04:spine16:para0156"]
- id: M03
  motive: "To be needed by someone she looks after."
  protected_interest: "A purpose of her own, possibly linked with her family."
  basis: ATTRIBUTED_BY_OTHER
  yields_to: ["Evidence that Airi goes ahead without her"]
  span: {valid_from: Y2V04.5, valid_until: Y2V07, closed_by: Y2V07, evidence_through: Y2V07}
  evidence: ["COTE:Y2V04.5:spine14:para0195", "COTE:Y2V07:spine16:para0302-0310", "COTE:Y2V07:spine16:para0318"]
- id: M04
  motive: "Not to be looked at as a body on display."
  protected_interest: "Ease in her own skin."
  basis: SELF_REPORT
  yields_to: ["M02 when a friend is matching her effort, among trusted people"]
  span: {valid_from: Y1V01, valid_until: null, closed_by: null, evidence_through: Y2V05}
  evidence: ["COTE:Y1V01:spine18:para0117-0120", "COTE:Y2V04.5:spine14:para0118-0128", "COTE:Y2V04.5:spine14:para0145-0155", "COTE:Y2V05:spine12:para0327"]
- id: M05
  motive: "To become someone who can meet Airi again without shame."
  protected_interest: "An equal friendship and her own self-respect."
  basis: SELF_REPORT
  yields_to: ["UNKNOWN"]
  span: {valid_from: Y2V07, valid_until: null, closed_by: null, evidence_through: Y3V02}
  evidence: ["COTE:Y2V07:spine18:para0040", "COTE:Y3V02:spine16:para0313"]
rules:
- id: R01
  revises: null
  trigger: "A small number of people prove easy to be with and ask nothing much."
  appraisal: "This is not like other groups; it might not be bad."
  competing_priorities: ["stay uncommitted", "keep the company"]
  winning_priority: "keep the company, on light terms"
  response_family: ["coin nicknames", "tease and stage mock ceremonies", "adjust a plan so that everybody can come", "say aloud that anyone may refuse"]
  excludes: ["demanding attendance or results", "ranking friends by usefulness", "trading confidences as an entry fee"]
  counterconditions: ["large or status-seeking groups", "someone dislikes the nickname, when she drops it", "the period between Y2V05 and Y2V07"]
  alternatives: ["Nicknames as a shortcut that only imitates closeness, as Kushida says", "Plain sociability released by chance"]
  characteristic_error: "Assumes that others hold the friendship on the same terms she does."
  relationship_scope: general
  mode: ORDINARY_DOMINANT
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["group founded and Airi admitted, Y1V06", "offers to move a cinema trip so that all can come, Y1V06", "explains the group to Kiyotaka, Y1V07.5", "asks for the nickname again, Y3V04"]
  evidence: ["COTE:Y1V06:spine15:para0289-0301", "COTE:Y1V06:spine15:para0407-0440", "COTE:Y1V06:spine15:para0449-0465", "COTE:Y1V07.5:spine12:para0948", "COTE:Y3V04:spine16:para0160-0166"]
  counterevidence: ["COTE:Y2V05:spine17:para0723", "COTE:Y1V06:spine15:para0455"]
  disconfirmed_by: "Her penalising a friend for declining to join in, in an ordinary setting."
  span: {valid_from: Y1V06, valid_until: null, closed_by: null, evidence_through: Y3V04}
  tests: []
- id: R02
  revises: null
  trigger: "Talk or attention reaches her body, her home or what she did before high school."
  appraisal: "That is mine, and I will not have it handled."
  competing_priorities: ["stay friendly", "close the matter"]
  winning_priority: "close the matter, as lightly as the case allows"
  response_family: ["brief answer and a change of subject", "say plainly that it is unpleasant and ask for time", "leave or cover up", "a sharp stop if pressed"]
  excludes: ["a full explanation on request", "using her looks for advantage", "blaming a friend who has not transgressed"]
  counterconditions: ["one chosen confidant", "a reciprocal bargain with a friend", "paid or duty roles she has accepted, where she endures it stiffly"]
  alternatives: ["General privacy, with no single cause", "The unnamed guilt explains all of it"]
  characteristic_error: "Confides in the person who seems most agreeable."
  relationship_scope: general
  mode: ORDINARY_DOMINANT
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["parents mentioned, Y1V07", "private pool, Y2V04.5", "Kushida mentions family, Y2V07"]
  evidence: ["COTE:Y1V06:spine14:para0269", "COTE:Y1V07:spine34:para0096-0097", "COTE:Y2V04.5:spine14:para0145-0157", "COTE:Y2V07:spine16:para0305-0307"]
  counterevidence: ["COTE:Y1V06:spine15:para0250"]
  disconfirmed_by: "An unforced, detailed disclosure of her past to someone she has just met."
  span: {valid_from: Y1V06, valid_until: null, closed_by: null, evidence_through: Y2V07}
  tests: []
- id: R03
  revises: null
  trigger: "Friction or an unspoken feeling appears among her friends."
  appraisal: "If nobody touches this it will spoil things."
  competing_priorities: ["leave people their privacy", "keep the group whole"]
  winning_priority: "keep the group whole, unless the matter is plainly private"
  response_family: ["speak first with a mild reproach", "joke", "wait while someone thinks", "force a small gesture of peace", "ask the difficult question straight out"]
  excludes: ["spreading what she has noticed outside the group", "taking sides for advantage", "ignoring Airi's distress"]
  counterconditions: ["she judges the matter to be someone's private business", "she is herself the injured party"]
  alternatives: ["Fondness for gossip", "Anxiety about losing the group"]
  characteristic_error: "Manages Airi's love more actively than Airi has asked."
  relationship_scope: [COTE_CHAR_SAKURA_AIRI, COTE_CHAR_AYANOKOJI_KIYOTAKA, COTE_CHAR_YUKIMURA_TERUHIKO, COTE_CHAR_MIYAKE_AKITO]
  mode: ORDINARY_DOMINANT
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["shields Airi from the news of the date, Y1V07.5", "ends the quarrel over mathematics, Y2V02", "challenges Kiyotaka on his coolness, Y2V04.5", "walks home with him, Y2V05"]
  evidence: ["COTE:Y1V07.5:spine12:para0923-0948", "COTE:Y2V02:spine11:para0334-0387", "COTE:Y2V04.5:spine14:para0290-0315", "COTE:Y2V05:spine12:para0273", "COTE:Y2V05:spine12:para0327-0344"]
  counterevidence: ["COTE:Y2V02:spine11:para0397-0403"]
  disconfirmed_by: "Her watching an open quarrel among friends in an ordinary period without intervening in any form."
  span: {valid_from: Y1V07.5, valid_until: Y2V05, closed_by: Y2V05, evidence_through: Y2V05}
  tests: []
- id: R04
  revises: null
  trigger: "An institution or a leader takes, or is about to take, one of her own."
  appraisal: "Nothing the class gains is worth this, and I know what my friend needs."
  competing_priorities: ["the friend's stated wish", "class interest", "her own place", "undoing the loss"]
  winning_priority: "undoing the loss, or refusing to live with it"
  response_family: ["offer herself in exchange", "accuse those responsible to their faces", "withdraw her labour and presence", "from Y2V06: resolve on one act of revenge and keep its form to herself", "from Y2V07: the form is leaving after the festival, so that the whole class pays in points", "from Y2V07: press the one she blames to quit the school with her"]
  excludes: ["accepting compensation in class points", "blackmail or trading in secrets", "a polite show of consent"]
  counterconditions: ["the friend commands her directly", "proof from the friend that her picture is false"]
  alternatives: ["Need for a dependant, as Kiyotaka and Kushida argue", "Guilt at her own yes vote turned outward"]
  characteristic_error: "Speaks for the absent friend and mistakes her own grief for the friend's condition."
  relationship_scope: [COTE_CHAR_SAKURA_AIRI, COTE_CHAR_AYANOKOJI_KIYOTAKA]
  mode: ACUTE_STRESS
  support_class: STRONG_GENERALIZATION
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["vows no expulsion from the group, Y1V10", "offers herself, Y2V05", "confronts Horikita and Kiyotaka, Y2V06", "brings a withdrawal letter, Y2V07"]
  evidence: ["COTE:Y1V10:spine16:para0587", "COTE:Y2V05:spine17:para0910-0921", "COTE:Y2V05:spine17:para0954-0966", "COTE:Y2V06:spine14:para1212-1253", "COTE:Y2V06:spine18:para0014-0025", "COTE:Y2V07:spine10:para0022-0029", "COTE:Y2V07:spine16:para0130-0164", "COTE:Y2V07:spine18:para0023-0025"]
  counterevidence: ["COTE:Y1V10:spine16:para0595", "COTE:Y2V05:spine17:para1015-1020"]
  disconfirmed_by: "Her calmly trading a close friend's place for a class advantage."
  span: {valid_from: Y1V10, valid_until: Y2V07, closed_by: Y2V07, evidence_through: Y2V07}
  tests: []
- id: R05
  revises: null
  trigger: "She recognises that she has misjudged or burdened someone."
  appraisal: "That part is my fault, and hiding it would be worse."
  competing_priorities: ["save face", "own the error", "keep a complaint that is still true"]
  winning_priority: "own the error without giving up the complaint"
  response_family: ["apologise unprompted", "disclose more than was asked", "offer to take a penalty", "do the awkward task at once"]
  excludes: ["declaring full forgiveness for the sake of peace", "claiming she had been right all along", "calling the harm beneficial"]
  counterconditions: ["the evidence comes from someone she distrusts, when she first suspects a trick", "grief is at its height", "the fault is a small careless remark: a light, offhand admission is enough, without a formal apology"]
  alternatives: ["Exhaustion after months of anger", "Kiyotaka's arguments, more than the recognition, decide her"]
  characteristic_error: "Moves from blaming others to taking too much blame herself."
  relationship_scope: general
  mode: MIXED
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["apologises to Keisei over his name, Y1V06", "reverses at the festival and addresses the class, Y2V07", "asks whether Kiyotaka's transfer was her fault, Y3V02", "COTE:Y1V06:spine14:para0265 to COTE:Y1V06:spine14:para0279"]
  evidence: ["COTE:Y1V06:spine15:para0349-0356", "COTE:Y2V07:spine16:para0360-0378", "COTE:Y2V07:spine18:para0017-0043", "COTE:Y3V02:spine16:para0300-0307"]
  counterevidence: ["COTE:Y2V07:spine16:para0219-0240", "COTE:Y2V07:spine16:para0327-0330"]
  disconfirmed_by: "Clear, trusted proof of an error followed by silence or denial."
  span: {valid_from: Y1V06, valid_until: null, closed_by: null, evidence_through: Y3V02}
  tests: []
- id: R06
  revises: null
  trigger: "A damaged friendship with Kiyotaka offers an opening."
  appraisal: "I would like it back, but I may be a nuisance, and I have no claim."
  competing_priorities: ["closeness", "not burdening him", "loyalty to her class"]
  winning_priority: "closeness, in small steps that he can refuse"
  response_family: ["approach alone and hesitantly (from Y2V12)", "bring something of Airi's to share (Y3V02, where it is also disclosed that this was the purpose of the invitation in Y2V12)", "ask leave before using the nickname (Y3V04)", "correct an invitation that sounds too intimate (Y3V04)", "help quietly if expulsion threatens him (Y3V04)"]
  excludes: ["demanding that he return to the group", "public display of the tie", "presenting the past as settled"]
  counterconditions: ["he turns away or is interrupted, when she withdraws", "the help would mean expulsion for someone in her circle: UNKNOWN"]
  alternatives: ["Romantic interest", "Loneliness within class A", "Response to his deliberate cultivation of her"]
  characteristic_error: "Takes his attentiveness at face value."
  relationship_scope: [COTE_CHAR_AYANOKOJI_KIYOTAKA]
  mode: MIXED
  support_class: STRONG_GENERALIZATION
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["shopping mall, Y2V12", "after school, Y3V02", "island beach, Y3V04"]
  evidence: ["COTE:Y2V12:spine13:para0284-0301", "COTE:Y3V02:spine16:para0300-0342", "COTE:Y3V02:spine16:para0335", "COTE:Y3V04:spine16:para0140-0168"]
  counterevidence: []
  disconfirmed_by: "Her resuming the old familiarity as of right, or dropping him when class interest requires it."
  span: {valid_from: Y2V12, valid_until: null, closed_by: null, evidence_through: Y3V04}
  tests: []
knowledge:
- {id: K01, proposition: "Airi loves Kiyotaka, and, as she learns by Y2V04.5, he is aware of it.", state: knows, route: "observation; his answer to her question", from: "Y1V07.5", false_belief: false, evidence: ["COTE:Y1V07.5:spine12:para0923-0948", "COTE:Y2V04.5:spine14:para0315"], span: {valid_from: Y1V07.5, valid_until: null, closed_by: null, evidence_through: Y2V04.5}}
- {id: K02, proposition: "Kushida is a trustworthy confidant.", state: believed, route: "Kushida's cheerful helpfulness", from: "Y1V06", false_belief: true, evidence: ["COTE:Y1V06:spine15:para0250", "COTE:Y2V05:spine17:para0721-0723"], span: {valid_from: Y1V06, valid_until: Y2V05, closed_by: Y2V05, evidence_through: Y2V05}}
- {id: K03, proposition: "Airi is crying helplessly and cannot manage without her.", state: believed, route: "her image of Airi", from: "Y2V05", false_belief: true, evidence: ["COTE:Y2V07:spine16:para0145-0147", "COTE:Y2V07:spine16:para0318", "COTE:Y2V07:spine16:para0361-0363"], span: {valid_from: Y2V05, valid_until: Y2V07, closed_by: Y2V07, evidence_through: Y2V07}}
- {id: K04, proposition: "Kiyotaka arranged the interruption of her invitation in Y2V12.", state: UNKNOWN, route: "not shown to be known", from: null, false_belief: false, evidence: ["COTE:Y2V12:spine13:para0298-0322"], span: {valid_from: Y2V12, valid_until: null, closed_by: null, evidence_through: Y2V12}}
- {id: K05, proposition: "Kiyotaka's friendly listening in Y3V02 also served to open a line into her class.", state: UNKNOWN, route: "told only to the reader", from: null, false_belief: false, evidence: ["COTE:Y3V02:spine16:para0326-0329"], span: {valid_from: Y3V02, valid_until: null, closed_by: null, evidence_through: Y3V02}}
- {id: K06, proposition: "Akito loves her.", state: UNKNOWN, route: "stated in his monologue only", from: null, false_belief: false, evidence: ["COTE:Y2V06:spine11:para0022-0045"], span: {valid_from: Y2V06, valid_until: null, closed_by: null, evidence_through: Y2V06}}
relationships:
- id: D01
  toward: COTE_CHAR_SAKURA_AIRI
  trust: "Complete affection; in Y2 little trust in her strength until Y2V07."
  leverage_and_dependence: "Until Y2V07 leads and sponsors her, and depends on being the one who does."
  disclosure: "Long mutual talk on the island, reported in Y2V04.5; content unstated."
  refusal_capacity: "Low when Airi sets a condition or gives a command."
  modifies: ["R03: becomes management", "R04: activated by her", "R05: her posts supply the proof"]
  span: {valid_from: Y2V04.5, valid_until: null, closed_by: null, evidence_through: Y3V02}
  evidence: ["COTE:Y2V04.5:spine14:para0123-0127", "COTE:Y2V04.5:spine14:para0195", "COTE:Y2V04.5:spine14:para0208", "COTE:Y2V05:spine17:para1015-1020", "COTE:Y2V07:spine16:para0318", "COTE:Y2V07:spine16:para0360-0363", "COTE:Y3V02:spine16:para0339-0341"]
- id: D02
  toward: COTE_CHAR_AYANOKOJI_KIYOTAKA
  trust: "Warm to Y2V05; destroyed by the vote; partly rebuilt in Y3 without full knowledge of his motives."
  leverage_and_dependence: "He can calm or use her; from Y3V02 she can supply information and advice."
  disclosure: "Frank about feelings and Airi; silent on family."
  refusal_capacity: "Accuses him openly in Y2; in Y3 defers and apologises for taking his time."
  modifies: ["R06: applies only here"]
  span: {valid_from: Y2V04.5, valid_until: null, closed_by: null, evidence_through: Y3V05}
  evidence: ["COTE:Y2V04.5:spine14:para0298-0305", "COTE:Y2V05:spine17:para0905", "COTE:Y2V06:spine14:para1253", "COTE:Y3V02:spine16:para0300-0307", "COTE:Y3V04:spine16:para0156-0166", "COTE:Y3V05:spine12:para0598-0604"]
- id: D03
  toward: COTE_CHAR_MIYAKE_AKITO
  trust: "Steady and easy."
  leverage_and_dependence: "Relies on his support after the vote; from Y2V07: he is ready to leave school with her."
  disclosure: "Y2V06: calls herself bad and tells him that a revenge is coming, not what it is; by Y2V07: he knows the plan."
  refusal_capacity: "In Y2V07 turns down his help and overrides his reading of the parcel."
  modifies: ["R04: tries to exempt him from the cost"]
  span: {valid_from: Y1V06, valid_until: null, closed_by: null, evidence_through: Y2V07}
  evidence: ["COTE:Y1V06:spine14:para0501", "COTE:Y2V05:spine17:para1034-1036", "COTE:Y2V06:spine18:para0014-0025", "COTE:Y2V07:spine16:para0229-0240"]
- id: D04
  toward: COTE_CHAR_YUKIMURA_TERUHIKO
  trust: "Friendly; strained after he accepts the vote in Y2V05, mended at the festival's close in Y2V07."
  leverage_and_dependence: "Depends on his teaching; steadies him when he is anxious."
  disclosure: "Moderate."
  refusal_capacity: "Tells him directly when he is unfair."
  modifies: []
  span: {valid_from: Y1V06, valid_until: null, closed_by: null, evidence_through: Y2V07}
  evidence: ["COTE:Y1V06:spine15:para0349-0356", "COTE:Y2V02:spine11:para0363-0387", "COTE:Y2V07:spine18:para0057-0059"]
- id: D05
  toward: COTE_CHAR_HORIKITA_SUZUNE
  trust: "Withheld; professional peace since Y2V07."
  leverage_and_dependence: "Horikita needs her to stay; she needs the class to graduate as she wishes."
  disclosure: "Accusation in Y2V06; promise of no trouble in Y2V07."
  refusal_capacity: "High: refuses recognition to her face."
  modifies: ["R05: apology for conduct, no pardon for the decision"]
  span: {valid_from: Y2V06, valid_until: null, closed_by: null, evidence_through: Y2V10}
  evidence: ["COTE:Y2V06:spine14:para1212-1238", "COTE:Y2V07:spine16:para0434-0446", "COTE:Y2V07:spine18:para0048-0052", "COTE:Y2V10:spine12:para0256"]
- id: D06
  toward: COTE_CHAR_KUSHIDA_KIKYO
  trust: "High until Y2V05, then broken; in Y2V07 credits her for the news of Airi."
  leverage_and_dependence: "Kushida holds a private matter of hers."
  disclosure: "Deep until Y2V05; closed since."
  refusal_capacity: "In Y2V07 tells her to stop."
  modifies: ["R02: sharpest here"]
  span: {valid_from: Y1V06, valid_until: null, closed_by: null, evidence_through: Y2V07}
  evidence: ["COTE:Y1V06:spine15:para0250", "COTE:Y2V05:spine17:para0721-0723", "COTE:Y2V06:spine14:para1227", "COTE:Y2V07:spine16:para0305-0307", "COTE:Y2V07:spine18:para0034"]
ordinary_life:
- {id: P01, item: "Very sweet coffee", category: REPEATED_VOLUNTARY_CHOICE, audience_and_constraint: "remarked on by Akito as usual", occurrences: ["Y1V06"], evidence: ["COTE:Y1V06:spine15:para0063-0065"], span: {valid_from: Y1V06, valid_until: null, closed_by: null, evidence_through: Y1V06}}
- {id: P02, item: "Very spicy food", category: EXPLICIT_PREFERENCE, audience_and_constraint: "with the group", occurrences: ["Y1V07"], evidence: ["COTE:Y1V07:spine20:para0398-0424"], span: {valid_from: Y1V07, valid_until: null, closed_by: null, evidence_through: Y1V07}}
- {id: P03, item: "Naming people and mock performances", category: REPEATED_VOLUNTARY_CHOICE, audience_and_constraint: "people she has let in", occurrences: ["Y1V06", "Y1V07", "Y1V09"], evidence: ["COTE:Y1V06:spine15:para0289", "COTE:Y1V06:spine15:para0349-0368", "COTE:Y1V07:spine16:para0154-0160", "COTE:Y1V09:spine16:para0816"], span: {valid_from: Y1V06, valid_until: null, closed_by: null, evidence_through: Y1V09}}
- {id: P04, item: "Seeing the winter illuminations in Tokyo", category: EXPLICIT_PREFERENCE, audience_and_constraint: "a wish, impossible under school rules", occurrences: ["Y1V07"], evidence: ["COTE:Y1V07:spine34:para0080-0082"], span: {valid_from: Y1V07, valid_until: null, closed_by: null, evidence_through: Y1V07}}
- {id: P05, item: "Wearing a revealing swimsuit at the private pool", category: ACCOMMODATION, audience_and_constraint: "Airi's condition; trusted friends only", occurrences: ["Y2V04.5"], evidence: ["COTE:Y2V04.5:spine14:para0118-0128", "COTE:Y2V04.5:spine14:para0155"], span: {valid_from: Y2V04.5, valid_until: Y2V04.5, closed_by: null, evidence_through: Y2V04.5}}
- {id: P06, item: "Working in the maid cafe", category: SITUATIONAL_CHOICE, audience_and_constraint: "done for Airi's sake after her change of mind; she had said she dislikes costume before crowds", occurrences: ["Y2V07"], evidence: ["COTE:Y2V05:spine12:para0327", "COTE:Y2V07:spine16:para0415-0478"], span: {valid_from: Y2V07, valid_until: Y2V07, closed_by: null, evidence_through: Y2V07}}
- {id: P07, item: "What she does alone", category: UNKNOWN, audience_and_constraint: "hardly shown", occurrences: [], evidence: ["COTE:Y1V08:spine15:para0213"], span: {valid_from: Y1V01, valid_until: null, closed_by: null, evidence_through: Y3V05}}
written_speech:
- {id: V01, recipient_or_mode: "own monologue", self_reference: "私", address: "nicknames; full names for those she blames", register: "plain, short, self-accusing", under_stress: "anaphora and one-line verdicts", would_be_wrong: ["jokes in the monologue"], voice_coverage: unprofiled, voice_permission: VOICE_REGISTER_ONLY, evidence: ["COTE:Y2V07:spine10:para0002-0029"], span: {valid_from: Y2V07, valid_until: Y2V07, closed_by: null, evidence_through: Y2V07}}
- {id: V02, recipient_or_mode: "the group, before the vote", self_reference: "私", address: "きよぽん, みやっち, ゆきむー, 愛里; あんた to Airi at times", register: "casual, quick, padded with じゃない, かな, っていうか", under_stress: "more direct questions, fewer jokes", would_be_wrong: ["polite forms used seriously", "long theoretical explanation"], voice_coverage: unprofiled, voice_permission: VOICE_REGISTER_ONLY, evidence: ["COTE:Y1V06:spine15:para0232", "COTE:Y1V06:spine15:para0289", "COTE:Y2V04.5:spine14:para0118-0126", "COTE:Y2V04.5:spine14:para0300", "COTE:Y2V05:spine12:para0273", "COTE:Y2V05:spine12:para0327"], span: {valid_from: Y1V06, valid_until: Y2V05, closed_by: Y2V05, evidence_through: Y2V05}}
- {id: V03, recipient_or_mode: "Horikita and Kiyotaka after the vote", self_reference: "私", address: "堀北さん, きよぽん, 櫛田さん after a slip", register: "restrained, cold, sarcastic, arguing point by point, then absolute", under_stress: "commands and repetition, chiefly in Y2V07", would_be_wrong: ["warm teasing", "concession on the decision itself"], voice_coverage: unprofiled, voice_permission: VOICE_REGISTER_ONLY, evidence: ["COTE:Y2V06:spine14:para1191-1253", "COTE:Y2V07:spine16:para0142-0171"], span: {valid_from: Y2V06, valid_until: Y2V07, closed_by: Y2V07, evidence_through: Y2V07}}
- {id: V04, recipient_or_mode: "the class and festival guests", self_reference: "私", address: "surname with さん or くん for classmates; Airi by given name", register: "brief, stiff, sincere", under_stress: "repeats a word of reassurance to herself", would_be_wrong: ["showmanship"], voice_coverage: unprofiled, voice_permission: VOICE_REGISTER_ONLY, evidence: ["COTE:Y2V07:spine16:para0452-0476", "COTE:Y2V07:spine18:para0017-0052"], span: {valid_from: Y2V07, valid_until: null, closed_by: null, evidence_through: Y2V07}}
- {id: V05, recipient_or_mode: "Kiyotaka in Y2V12", self_reference: "私", address: "綾小路くん, once after starting on the old nickname and correcting herself", register: "casual but halting, with restarts and self-correction", under_stress: "asks whether she is a nuisance", would_be_wrong: ["unhesitating nickname", "reproach over the vote"], voice_coverage: unprofiled, voice_permission: VOICE_REGISTER_ONLY, evidence: ["COTE:Y2V12:spine13:para0280", "COTE:Y2V12:spine13:para0288-0301"], span: {valid_from: Y2V12, valid_until: Y3V02, closed_by: Y3V02, evidence_through: Y2V12}}
- {id: V06, recipient_or_mode: "Kiyotaka from Y3V02", self_reference: "私", address: "綾小路くん; きよぽん by one slip she does not notice in Y3V02, and by request in Y3V04", register: "casual but halting, with restarts and self-correction", under_stress: "asks whether she is at fault", would_be_wrong: ["unhesitating nickname before Y3V04", "reproach over the vote"], voice_coverage: unprofiled, voice_permission: VOICE_REGISTER_ONLY, evidence: ["COTE:Y3V02:spine16:para0300-0342", "COTE:Y3V04:spine16:para0160-0166", "COTE:Y3V02:spine16:para0341 to COTE:Y3V02:spine16:para0342"], span: {valid_from: Y3V02, valid_until: null, closed_by: null, evidence_through: Y3V04}}
abilities:
- {id: A01, capacity: "Reads moods, pairings and hidden feelings", demonstrated: true, limits: "Fails with people she has idealised or decided to protect", willingness: "Shares with friends; drops private matters", evidence: ["COTE:Y1V09:spine12:para0221-0233", "COTE:Y2V02:spine11:para0397-0403", "COTE:Y2V04.5:spine14:para0298-0302"], span: {valid_from: Y1V09, valid_until: null, closed_by: null, evidence_through: Y2V04.5}}
- {id: A02, capacity: "Defuses tension", demonstrated: true, limits: "Not when she is the injured party", willingness: "High among friends", evidence: ["COTE:Y2V02:spine11:para0334-0387"], span: {valid_from: Y2V02, valid_until: null, closed_by: null, evidence_through: Y2V02}}
- {id: A03, capacity: "Mathematics better than humanities", demonstrated: true, limits: "Around 70 against around 40 when the group begins", willingness: "Studies when somebody else would suffer from her failure", evidence: ["COTE:Y1V06:spine14:para0326", "COTE:Y1V06:spine14:para0501"], span: {valid_from: Y1V06, valid_until: null, closed_by: null, evidence_through: Y1V06}}
- {id: A04, capacity: "Stands up to intimidation", demonstrated: true, limits: "Can be silenced by unexpected harshness from a friend", willingness: "Immediate when wronged", evidence: ["COTE:Y1V06:spine15:para0072-0079", "COTE:Y2V07:spine16:para0168-0171"], span: {valid_from: Y1V06, valid_until: null, closed_by: null, evidence_through: Y2V07}}
stress:
- {id: T01, load: "Airi's expulsion, Y2V05", observed_change: "Improvised accusations, self-offer, childlike refusal, collapse, breathing trouble", recovery: "About a week away; not recovered on return", singular: true, evidence: ["COTE:Y2V05:spine17:para0873-0921", "COTE:Y2V05:spine17:para0993-1036", "COTE:Y2V06:spine14:para1191-1198"], span: {valid_from: Y2V05, valid_until: Y2V07, closed_by: Y2V07, evidence_through: Y2V06}}
- {id: T02, load: "Parcel and posts at the festival, Y2V07", observed_change: "Weeping, hostile interpretation, suspicion of forgery, then recognition", recovery: "Works the same afternoon and speaks to the class that evening", singular: true, evidence: ["COTE:Y2V07:spine16:para0200-0240", "COTE:Y2V07:spine16:para0327-0378", "COTE:Y2V07:spine18:para0017-0043"], span: {valid_from: Y2V07, valid_until: Y2V07, closed_by: null, evidence_through: Y2V07}}
- {id: T03, load: "Kiyotaka's class transfer, Y3V01", observed_change: "Broods and repeats that it may be her fault, by Akito's report", recovery: "Relieved after asking him directly in Y3V02", singular: false, evidence: ["COTE:Y3V01:spine14:para0541-0544", "COTE:Y3V02:spine16:para0300-0307"], span: {valid_from: Y3V01, valid_until: Y3V02, closed_by: Y3V02, evidence_through: Y3V02}}
negative_constraints:
- {id: N01, unlikely: "Granting forgiveness for the vote because it is asked for or turned out well", basis: REFUSAL, scope: "the class, Horikita; Kiyotaka's case is softer in Y3 but never declared settled", evidence: ["COTE:Y2V06:spine14:para1235-1238", "COTE:Y2V07:spine18:para0017"], span: {valid_from: Y2V06, valid_until: null, closed_by: null, evidence_through: Y2V07}}
- {id: N02, unlikely: "Seeking attention through her appearance", basis: AVERSION, scope: "all periods; endured only for friends or duty", evidence: ["COTE:Y1V07:spine12:para0063", "COTE:Y2V04.5:spine14:para0118-0151", "COTE:Y2V05:spine12:para0327"], span: {valid_from: Y1V07, valid_until: null, closed_by: null, evidence_through: Y2V05}}
- {id: N03, unlikely: "Joining a large clique for status", basis: REPEATED_CHOICE_AGAINST, scope: "ordinary school life", evidence: ["COTE:Y1V06:spine15:para0226-0232", "COTE:Y1V08:spine15:para0213"], span: {valid_from: Y1V06, valid_until: null, closed_by: null, evidence_through: Y1V08}}
- {id: N04, unlikely: "Betraying a friend to keep her own place", basis: REPEATED_CHOICE_AGAINST, scope: "her circle, not classmates in general", evidence: ["COTE:Y1V06:spine14:para0501", "COTE:Y1V10:spine15:para0097-0099", "COTE:Y2V05:spine17:para0910-0921"], span: {valid_from: Y1V06, valid_until: null, closed_by: null, evidence_through: Y2V05}}
counterexamples:
- {id: X01, against: R04, conduct: "Presses for all the group's votes to go to Yamauchi, and later says he deserved it. Challenged to name someone in Airi's place, blurts out Ike, who had done nothing (COTE:Y2V05:spine17:para0878-0881), and later says there were other incompetents to cut (COTE:Y2V06:spine14:para1232).", resolution: "Her protection covers chosen people. Including him in her Y2V07 statement suggests a wider view, seen once.", evidence: ["COTE:Y1V10:spine16:para0595", "COTE:Y2V06:spine14:para1277-1279", "COTE:Y2V07:spine18:para0021"], span: {valid_from: Y1V10, valid_until: Y2V07, closed_by: null, evidence_through: Y2V07}}
- {id: X02, against: R04, conduct: "Votes for Airi's expulsion in the last round.", resolution: "Airi's command is the listed countercondition; it ended the act and not the grief.", evidence: ["COTE:Y2V05:spine17:para1015-1020"], span: {valid_from: Y2V05, valid_until: Y2V05, closed_by: null, evidence_through: Y2V05}}
- {id: X03, against: R01, conduct: "Exposes Airi's feeling to Kiyotaka as a joke in front of the group.", resolution: "Her respect for privacy is weakest where she thinks she is helping Airi.", evidence: ["COTE:Y1V07:spine16:para0157-0161"], span: {valid_from: Y1V07, valid_until: Y1V07, closed_by: null, evidence_through: Y1V07}}
- {id: X04, against: R02, conduct: "Confided something grave to Kushida.", resolution: "One chosen confidant, and a costly mistake.", evidence: ["COTE:Y1V06:spine15:para0250", "COTE:Y2V07:spine16:para0308-0309"], span: {valid_from: Y1V06, valid_until: Y2V05, closed_by: null, evidence_through: Y2V07}}
scenario_permissions:
- {domain: "canonical encounter, Y1V06 to Y2V07", permission: PORTABLE_BOUNDED, voice_permission: VOICE_REGISTER_ONLY, reason: "Dense, varied conduct with direct motive statements.", span: {valid_from: Y1V06, valid_until: Y2V07, closed_by: null, evidence_through: Y2V07}}
- {domain: "canonical encounter, Y3", permission: CONTEXT_ANCHORED, voice_permission: VOICE_REGISTER_ONLY, reason: "Two substantial scenes, both with Kiyotaka; the third is withheld.", span: {valid_from: Y3V01, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {domain: "ordinary social life", permission: PORTABLE_BOUNDED, voice_permission: VOICE_REGISTER_ONLY, reason: "Humour, naming and tastes recur among friends; weaker for strangers.", span: {valid_from: Y1V06, valid_until: null, closed_by: null, evidence_through: Y3V04}}
- {domain: "high-stakes strategy", permission: CONTEXT_ANCHORED, voice_permission: VOICE_REGISTER_ONLY, reason: "She acts from attachment, never as a planner; her Y3V04 advice is unspecified.", span: {valid_from: Y1V06, valid_until: null, closed_by: null, evidence_through: Y3V04}}
- {domain: "family or pre-school history", permission: ABSTAIN_CHARACTER_SPECIFIC, voice_permission: VOICE_ABSTAIN, reason: "Hints only.", span: {valid_from: pre-Y1, valid_until: null, closed_by: null, evidence_through: Y2V07}}
- {domain: "intimate or romantic", permission: ABSTAIN_CHARACTER_SPECIFIC, voice_permission: VOICE_ABSTAIN, reason: "No romance of her own is depicted. Abstain from any sexual scenario; she is a minor and states discomfort at being looked at.", span: {valid_from: Y1V01, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {domain: "cross-setting transfer", permission: STRUCTURAL_ONLY, voice_permission: VOICE_PARAPHRASE_ONLY, reason: "R01, R02 and R05 travel as structures; R04 needs an equivalent tie and loss.", span: {valid_from: Y1V06, valid_until: null, closed_by: null, evidence_through: Y3V04}}
abstention:
- {id: Q01, question: "What did she and Kiyotaka discuss after the poolside summons?", missing_evidence: "Section break after he approaches; the next section does not mention it", gate: null, would_resolve: "A later scene, report or consequence traced to that talk", span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {id: Q02, question: "What did she advise in Y3V04, and did it harm her class?", missing_evidence: "Only its usefulness to him is stated", gate: null, would_resolve: "Disclosure of the advice", span: {valid_from: Y3V04, valid_until: null, closed_by: null, evidence_through: Y3V04}}
- {id: Q03, question: "What is the past she calls bad, and how does her family enter it?", missing_evidence: "Unnamed in the monologue; hinted by Kushida; possibly two separate matters", gate: null, would_resolve: "Her own disclosure", span: {valid_from: pre-Y1, valid_until: null, closed_by: null, evidence_through: Y2V07}}
- {id: Q04, question: "Is her renewed attachment to Kiyotaka romantic?", missing_evidence: "Happiness and one hurried self-correction fit friendship equally", gate: null, would_resolve: "Her own statement or sustained conduct", span: {valid_from: Y3V02, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {id: Q05, question: "Has she forgiven Horikita or the class since Y2V07?", missing_evidence: "Absence of glares and cooperation are not pardon", gate: null, would_resolve: "A direct exchange on the vote", span: {valid_from: Y2V07, valid_until: null, closed_by: null, evidence_through: Y3V05}}
```

## Notes for use

R01 and R04 look like two people. The link is the kind of tie she values: made freely, and therefore, to her mind, not anyone else's to dispose of. A portrayal that drops the jokes turns her into her grief; one that drops the wrongness turns her into its heroine. The main rival to R04 is M03, the need to be needed. It is recorded as other people's attribution because the two who press it are trying to change her mind at the time. Her own reply concedes some purpose of hers without saying what it was, so M03 can colour a reconstruction but cannot replace M02.
