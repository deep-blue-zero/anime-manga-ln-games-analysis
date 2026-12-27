---
title: "Horikita Suzune: reconstruction model through Year 3 Volume 5"
series: "Classroom of the Elite / ようこそ実力至上主義の教室へ"
artifact_type: character_reconstruction_model
status: active_provisional
authority_state: accepted_at_boundary_Y3V05
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
character_id: COTE_CHAR_HORIKITA_SUZUNE
source_boundary: Y3V05
model_version: '1.0'
basis_commit: 7e748fb0688baec7d2b4a1b2f84ee46babbae1cb
calibration: NOT_CALIBRATED_BEYOND_Y2SL
validation_status: "Reviewed against the source by a non-author; sealed probe results and limits in COTE_CHARACTER_VALIDATION_RECORD.md"
do_not_use_as_literary_evidence: true
created_at: '2026-12-22'
---

# Horikita Suzune: reconstruction model

Horikita Suzune leads the class that began as Class D and is Class A in her third year. She is also president of the student council. The model turns the companion monograph into dated rules. Its central claim is that she makes a bond bearable by giving it terms (debt, contract, penance, lesson, meal, promise), and that she tends to mistake a settled term, a checked fact or an accepted responsibility for a person who has been secured.

Choose the state before using a rule. The girl of April in Year 1 excludes people by these means, and the leader of Year 3 includes them. Do not give an earlier state the later explanations of Manabu's conduct, the origin of the long hair, or Ayanokōji's transfer. Names in the data block are written without macrons where they form identifiers.

```yaml
identity:
  character_id: COTE_CHAR_HORIKITA_SUZUNE
  names: {ja: "堀北鈴音", romanized: "Horikita Suzune", aliases: ["堀北", "鈴音", "堀北ガール", "堀北生徒会長"]}
  registry_entity_id: "classroom-of-the-elite:horikita-suzune"
  monograph: "../../05 Character Monographs/COTE_CHAR_MONOGRAPH_HORIKITA_SUZUNE_THROUGH_Y3V05.md"
source_boundary:
  admitted_through: Y3V05
  excluded: ["Y1FF and Y2SL guidebooks: used by no rule", "illustrations: not inspected for this model"]
  inspection_lanes: [TEXT]
  interior_access: "Own first-person narration in parts of Y1V05, Y1V08, Y1V11.5, Y2V04, Y2V04.5, Y2V05, Y2V06, Y2V07, Y2V12.5, Y3V01, Y3V02 and Y3V05 (spine 13). Close third person in Y2V08, Y2V12, Y3V01, Y3V03, Y3V04. Otherwise seen by others, chiefly Ayanokoji Kiyotaka."
  analyst_exposure: "Y3V05 (author has read past every state; retrospective consistency only)"
envelope:
  behavioral_breadth: robust
  temporal_continuity: robust
  relationship_coverage: diverse
  motive_access: direct
  ordinary_life: present
  stress: robust
  written_voice: A
  negative_constraints: strong
states:
- id: S-Y1
  selector: "@Y1"
  polity: "POLITY-HORIKITA (class letter at date; enters as Class D)"
  role: "Solitary top student, then reluctant organiser, then the student who names a classmate in public"
  self_conception: "April: self-sufficient and wrongly placed. March: weak, inferior to her brother and to Ayanokoji, and about to look for her own path"
  dominant_tensions: ["professed self-sufficiency against the need for her brother's recognition", "contempt for low ability against a strict sense of having been unjust"]
  changes_from_prior:
  - {what: "Gives up the belief that she need not understand others", change_cause: DISPOSITION, evidence: ["COTE:Y1V01:spine36:para0137–0149"]}
  - {what: "Accepts that she failed through thinking only of herself", change_cause: KNOWLEDGE, evidence: ["COTE:Y1V05:spine34:para0118–0122", "COTE:Y1V05:spine36:para0119–0148"]}
  - {what: "Reconciled with her brother and released from following him", change_cause: RELATIONSHIP, evidence: ["COTE:Y1V11.5:spine15:para0352–0424"]}
  - {what: "Her long hair answered a preference that her brother had invented as a test", change_cause: REVEALED_NOT_NEW, evidence: ["COTE:Y1V11.5:spine15:para0409–0418"]}
  span: {valid_from: Y1V01, valid_until: Y1V11.5, closed_by: "Y1V11.5: Start of Year 2", evidence_through: Y1V11.5}
  evidence: ["COTE:Y1V01:spine14:para0095–0103", "COTE:Y1V10:spine16:para0109–0165", "COTE:Y1V11.5:spine11:para0052–0071"]
- id: S-Y2
  selector: "@Y2"
  polity: "POLITY-HORIKITA (class letter at date)"
  role: "Acknowledged class leader; council member, then president from Y2V09"
  self_conception: "Responsible for judgements in her own name; still less able than Ayanokoji, and by Y2V10 unsure what way of fighting suits her"
  dominant_tensions: ["keeping everyone against taking the points", "independent verdicts against reliance on Ayanokoji that she does not measure", "liking for a rival against duty to her class"]
  changes_from_prior:
  - {what: "Joins the council after a lost bet and then owns the aim", change_cause: ROLE, evidence: ["COTE:Y2V01:spine12:para0421", "COTE:Y2V02:spine12:para0182–0198"]}
  - {what: "Comes to like Kushida once she knows the worst of her, and stakes herself on her", change_cause: KNOWLEDGE, evidence: ["COTE:Y2V05:spine17:para0746–0757", "COTE:Y2V05:spine17:para0793–0810"]}
  - {what: "Has ordinary company at her table", change_cause: RELATIONSHIP, evidence: ["COTE:Y2V10:spine11:para0361–0395"]}
  span: {valid_from: Y2V01, valid_until: Y2V12.5, closed_by: "Y2V12.5: Ayanokoji's transfer", evidence_through: Y2V12.5}
  evidence: ["COTE:Y2V05:spine17:para0777", "COTE:Y2V10:spine14:para0301–0346", "COTE:Y2V12.5:spine12:para0057", "COTE:Y2V12.5:spine19:para0113–0127"]
- id: S-Y3V04
  selector: "@Y3V04"
  polity: "POLITY-HORIKITA (Class A)"
  role: "Leader against her former partner; council president"
  self_conception: "A weak person who has noticed that she is not alone"
  dominant_tensions: ["wish to see Ayanokoji and speak with him against the need to beat him", "outward recovery against an unhealed wound"]
  changes_from_prior:
  - {what: "Loses Ayanokoji to a rival class without warning", change_cause: CONTEXT, evidence: ["COTE:Y3V01:spine12:para0150–0176"]}
  - {what: "Recognises how far he had been holding her up and how little she knew of him", change_cause: KNOWLEDGE, evidence: ["COTE:Y3V01:spine19:para0119–0124", "COTE:Y3V01:spine19:para0205–0215"]}
  - {what: "Finds a tie with Karuizawa that nobody has priced", change_cause: RELATIONSHIP, evidence: ["COTE:Y3V01:spine19:para0221–0246"]}
  span: {valid_from: Y3V01, valid_until: Y3V04, closed_by: "Y3V04: Shinohara's expulsion", evidence_through: Y3V04}
  evidence: ["COTE:Y3V02:spine14:para0514–0521", "COTE:Y3V03:spine19:para0409–0432", "COTE:Y3V04:spine19:para0104–0128"]
- id: S-Y3V05
  selector: "@Y3V05"
  polity: "POLITY-HORIKITA (Class A)"
  role: "Leader of a class that acts cheerful by instruction after losing Shinohara; council president"
  self_conception: "Partly to blame for the loss; does not know everything, and says so"
  dominant_tensions: ["preparing for the next contest against a hurt that no contest will mend", "wish to know Ayanokoji's past against the task in front of her"]
  changes_from_prior:
  - {what: "Learns that Ayanokoji had allowed for her warning", change_cause: KNOWLEDGE, evidence: ["COTE:Y3V05:spine12:para0543–0560"]}
  - {what: "Says 'I don't know' to a classmate and shares the question", change_cause: DISPOSITION, evidence: ["COTE:Y3V05:spine13:para0351–0370"]}
  - {what: "Learns that Nanase and Amasawa know of his origins; postpones hearing it", change_cause: KNOWLEDGE, evidence: ["COTE:Y3V05:spine16:para0363–0395"]}
  span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}
  evidence: ["COTE:Y3V05:spine13:para0028", "COTE:Y3V05:spine13:para0142–0149", "COTE:Y3V05:spine13:para0393–0396"]
history:
- {id: H01, event: "Rejection by her brother Manabu; treatment that included physical hurt", occurred: "Before Y1V01; repeated in Y1V01", disclosed: Y1V01, known_to_character: "The rejection from the start; his reason only in Y1V11.5", evidence: ["COTE:Y1V01:spine30:para0104–0127", "COTE:Y1V11.5:spine15:para0374–0388"], span: {valid_from: Y1V01, valid_until: null, closed_by: null, evidence_through: Y1V11.5}}
- {id: H02, event: "Same middle school as Kushida, whose class collapsed there", occurred: "Before Y1V01", disclosed: "In Y1; stated to the class in Y2V05", known_to_character: "Known by the time of her talk with Kushida in Y1V08", evidence: ["COTE:Y1V08:spine17:para0033–0037", "COTE:Y2V05:spine17:para0787"], span: {valid_from: Y1V08, valid_until: null, closed_by: null, evidence_through: Y2V05}}
- {id: H03, event: "Cooked dinners because both parents worked; cooked more when Manabu left for this school", occurred: "Before Y1V01", disclosed: Y1V11, known_to_character: "Own report", evidence: ["COTE:Y1V11:spine16:para0724–0728"], span: {valid_from: Y1V11, valid_until: null, closed_by: null, evidence_through: Y1V11}}
- {id: H04, event: "Wrote Manabu a letter that she never handed over", occurred: "Before he entered the school", disclosed: Y2V07, known_to_character: "Own memory", evidence: ["COTE:Y2V07:spine13:para0141–0159"], span: {valid_from: Y2V07, valid_until: null, closed_by: null, evidence_through: Y2V07}}
- {id: H05, event: "Names Yamauchi Haruki for expulsion", occurred: Y1V10, disclosed: Y1V10, known_to_character: "Told of the scheme by Manabu; works out Ayanokoji's part in Y1V11", evidence: ["COTE:Y1V10:spine16:para0246–0265", "COTE:Y1V11:spine16:para0825–0836"], span: {valid_from: Y1V10, valid_until: null, closed_by: null, evidence_through: Y1V11}}
- {id: H06, event: "Cuts her hair before the farewell, before she knows that the long hair answered a lie", occurred: Y1V11.5, disclosed: Y1V11.5, known_to_character: "The lie is told to her at the gate", evidence: ["COTE:Y1V11.5:spine15:para0398–0424", "COTE:Y1V11.5:spine15:para0487–0508"], span: {valid_from: Y1V11.5, valid_until: null, closed_by: null, evidence_through: Y1V11.5}}
- {id: H07, event: "Keeps Kushida in the unanimous-vote exam; Sakura Airi is expelled instead", occurred: Y2V05, disclosed: Y2V05, known_to_character: "She was ready to name someone and later says that she would choose Sakura again", evidence: ["COTE:Y2V05:spine17:para0777", "COTE:Y2V05:spine17:para0847–0872", "COTE:Y2V05:spine17:para1005–1025", "COTE:Y2V06:spine14:para1260"], span: {valid_from: Y2V05, valid_until: null, closed_by: null, evidence_through: Y2V06}}
- {id: H08, event: "Becomes council president when Ichinose withdraws", occurred: Y2V09, disclosed: Y2V09, known_to_character: "Yes", evidence: ["COTE:Y2V09:spine12:para0541–0545", "COTE:Y2V09:spine17:para0096–0102"], span: {valid_from: Y2V09, valid_until: null, closed_by: null, evidence_through: Y2V09}}
- {id: H09, event: "Ayanokoji transfers to a rival class", occurred: "Turn of Y2 to Y3", disclosed: Y3V01, known_to_character: "From the teacher's announcement", evidence: ["COTE:Y3V01:spine12:para0150–0176"], span: {valid_from: Y3V01, valid_until: null, closed_by: null, evidence_through: Y3V01}}
- {id: H10, event: "Shinohara Satsuki expelled despite Horikita's radio warning", occurred: Y3V04, disclosed: Y3V04, known_to_character: "Yes; learns in Y3V05 that the warning had been allowed for", evidence: ["COTE:Y3V04:spine20:para0087–0090", "COTE:Y3V05:spine12:para0543–0560"], span: {valid_from: Y3V04, valid_until: null, closed_by: null, evidence_through: Y3V05}}
motives:
- {id: M01, motive: "Be recognised by Manabu", protected_interest: "Worth in the eyes of the one judge she accepts; after the reconciliation of Y1V11.5 no longer imitation of him, but still the wish to be praised by him for bringing the class to A, which the narrator calls her greatest drive in Y2V12", basis: SELF_REPORT, yields_to: ["A decision to find her own path, from Y1V11.5, which ends the following and not the wish for his praise"], span: {valid_from: Y1V01, valid_until: Y2V12.5, closed_by: "Y2V12.5: Her own statement at the start of Y3 that Class A is neither for her brother nor for herself alone", evidence_through: Y3V01}, evidence: ["COTE:Y1V01:spine30:para0104", "COTE:Y1V03:spine39:para0021", "COTE:Y1V11.5:spine15:para0352", "COTE:Y2V12:spine17:para0170–0172", "COTE:Y3V01:spine11:para0024–0026"]}
- {id: M02, motive: "Graduate from Class A", protected_interest: "Vindication; in Y2 an unnamed dream (Y2V06) and above all Manabu's praise (Y2V12, see M01); from Y3V01 joy shared with the whole class", basis: SELF_REPORT, yields_to: ["Fairness to a person whom she has judged worth keeping"], span: {valid_from: Y1V03, valid_until: null, closed_by: null, evidence_through: Y3V01}, evidence: ["COTE:Y1V03:spine39:para0011–0017", "COTE:Y2V05:spine17:para0736–0757", "COTE:Y2V06:spine14:para0492", "COTE:Y2V12:spine17:para0170–0172", "COTE:Y3V01:spine11:para0024–0026", "COTE:Y3V01:spine19:para0233"]}
- {id: M03, motive: "Owe nothing that has not been named", protected_interest: "Self-respect", basis: ENACTED, yields_to: ["Exhaustion", "a helper who has already seen her fail"], span: {valid_from: Y1V04.5, valid_until: null, closed_by: null, evidence_through: Y2V11}, evidence: ["COTE:Y1V04.5:spine23:para0045", "COTE:Y1V11:spine16:para0765–0778", "COTE:Y2V11:spine14:para0196–0198"]}
- {id: M04, motive: "Correct an injustice, her own included", protected_interest: "Being just", basis: ENACTED, yields_to: ["The cost of a failed exam"], span: {valid_from: Y1V01, valid_until: null, closed_by: null, evidence_through: Y2V10}, evidence: ["COTE:Y1V01:spine36:para0137–0149", "COTE:Y2V05:spine17:para0766–0798", "COTE:Y2V10:spine14:para0134–0155"]}
- {id: M05, motive: "Know Ayanokoji and be of use to him; from Y3 make him turn round", protected_interest: "The person with whom she speaks most freely", basis: SELF_REPORT, yields_to: ["Her own class", "the exam in front of her"], span: {valid_from: Y2V04, valid_until: null, closed_by: null, evidence_through: Y3V05}, evidence: ["COTE:Y2V04:spine18:para0575–0585", "COTE:Y2V12.5:spine19:para0115–0127", "COTE:Y3V01:spine19:para0233", "COTE:Y3V05:spine12:para0531"]}
rules:
- id: R01
  revises: null
  trigger: "She needs help, information or company for herself"
  appraisal: "Need is a debt and an exposure"
  competing_priorities: ["get the help", "keep standing", "do not burden someone who has not agreed"]
  winning_priority: "Keep standing, then get the help on stated terms"
  response_family: ["understate or deny the need", "present it as the other's chance", "offer a meal, points or a named debt", "from Y3, ask plainly and give the reason"]
  excludes: ["pleading", "saying that she is hurt", "accepting help from someone she distrusts without comment"]
  counterconditions: ["she is exhausted", "the helper has already seen her at her worst"]
  alternatives: ["does without, at real cost"]
  characteristic_error: "Hides the need until it does harm, or leaves the giver unaware of having given"
  relationship_scope: general
  mode: ORDINARY_DOMINANT
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Flask, Y1V04.5", "Fever on the island, Y1V03", "Dinner and notebook, Y1V11", "Training request, Y2V11", "Beef dinner, Y3V02"]
  evidence: ["COTE:Y1V04.5:spine21:para0049–0100", "COTE:Y1V04.5:spine23:para0045–0054", "COTE:Y1V04.5:spine23:para0264–0277", "COTE:Y1V03:spine15:para0002–0011", "COTE:Y1V11:spine16:para0776–0778", "COTE:Y2V11:spine14:para0194–0198", "COTE:Y3V02:spine14:para0526–0560"]
  counterevidence: ["COTE:Y3V01:spine19:para0092–0101", "COTE:Y3V02:spine14:para0937–0943"]
  disconfirmed_by: "A run of scenes in which, rested and unobserved, she asks for comfort with no reason or return"
  span: {valid_from: Y1V03, valid_until: null, closed_by: null, evidence_through: Y3V02}
  tests: []
- id: R02
  revises: null
  trigger: "She finds that she has judged someone wrongly"
  appraisal: "A fault of hers that must be put on record"
  competing_priorities: ["pride", "accuracy", "the other's dignity"]
  winning_priority: "Accuracy"
  response_family: ["look into the matter first", "apologise with the fault stated exactly", "add a rule for herself", "leave or return to business"]
  excludes: ["a vague or tearful apology", "blaming the circumstances", "asking to be forgiven"]
  counterconditions: ["the harm cannot be undone and the injured person confronts her: see R04", "an apology is demanded as the price of cooperation while she still thinks she was right (@Y1): she does not give it, says openly that she dislikes the person, and offers a bargain of mutual interest with a worked-out plan"]
  alternatives: ["concedes in one dry sentence"]
  characteristic_error: "Takes the corrected record for a repaired relation"
  relationship_scope: general
  mode: ORDINARY_DOMINANT
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Sudo's dream, Y1V01", "Ike's plan, Y2V10", "Class meeting after the vote, Y2V06: only for the broken promise; she says in the same speech that the decision was right"]
  evidence: ["COTE:Y1V01:spine36:para0137–0149", "COTE:Y2V10:spine14:para0134–0155", "COTE:Y2V06:spine12:para0334–0338"]
  counterevidence: ["COTE:Y1V01:spine33:para0085–0124", "COTE:Y2V06:spine14:para1231"]
  disconfirmed_by: "She knows that she has wronged someone, has a safe chance to say so, and lets it pass without remark"
  span: {valid_from: Y1V01, valid_until: null, closed_by: null, evidence_through: Y2V10}
  tests: []
- id: R03
  revises: null
  trigger: "A person with real ability is about to be discarded by a group"
  appraisal: "The group is being unjust or wasteful, and its anger is not clean either"
  competing_priorities: ["class points", "class mood", "the person's worth"]
  winning_priority: "The person's worth, if she can state it as something they do"
  response_family: ["interrupt", "rebuke the attackers", "insult the person as well", "name their effort and gift", "stake herself on using it"]
  excludes: ["an appeal to pity", "claiming friendship as the reason", "hiding the person's faults"]
  counterconditions: ["no ability that she can name", "a betrayal that is proven and still going on, as with Yamauchi"]
  alternatives: ["accepts the loss if the arithmetic is plain and she sees no untested value"]
  characteristic_error: "Does not count the person who will bear the cost of the rescue"
  relationship_scope: general
  mode: ACUTE_STRESS
  support_class: BOUNDED_EXTRAPOLATION
  maturity: OBSERVED
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Kushida, Y2V05 (the only clear case; at Sudo's hearing, Y1V02, she argues his innocence, not his ability)"]
  evidence: ["COTE:Y2V05:spine17:para0746–0810", "COTE:Y1V02:spine38:para0098–0104", "COTE:Y1V02:spine38:para0264–0286"]
  counterevidence: ["COTE:Y1V10:spine16:para0246–0265", "COTE:Y2V05:spine17:para0847–0849"]
  disconfirmed_by: "She lets an able person go to a majority she thinks unjust, without speaking"
  span: {valid_from: Y1V02, valid_until: null, closed_by: null, evidence_through: Y2V05}
  tests: []
- id: R04
  revises: null
  trigger: "Someone she has injured wants what she cannot give back"
  appraisal: "A claim that she cannot meet, before which she must not look for relief"
  competing_priorities: ["own the responsibility", "defend the decision", "ease the other's grief"]
  winning_priority: "Own the responsibility and defend the decision"
  response_family: ["bow or accept blame", "say that she would do it again", "ask what penalty is wanted", "turn sharp when pressed"]
  excludes: ["denying responsibility", "putting the blame on Ayanokoji", "saying outright that she suffers over it"]
  counterconditions: ["the injured person brings a practical demand", "the talk is with Ayanokoji and not with the injured person"]
  alternatives: ["silence", "a promise to bring someone back"]
  characteristic_error: "Answers grief with consistency"
  relationship_scope: [COTE_CHAR_HASEBE_HARUKA, COTE_CHAR_AYANOKOJI_KIYOTAKA]
  mode: ACUTE_STRESS
  support_class: BOUNDED_EXTRAPOLATION
  maturity: OBSERVED
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Haruka in the cafe after Sakura Airi's expulsion, Y2V06; an easier version to Ayanokoji in the lobby"]
  evidence: ["COTE:Y2V06:spine12:para0099–0131", "COTE:Y2V06:spine14:para1231–1260", "COTE:Y2V09:spine13:para0012–0015"]
  counterevidence: ["COTE:Y3V05:spine13:para0351–0362", "COTE:Y2V07:spine16:para0427–0445", "COTE:Y2V07:spine18:para0042–0054"]
  disconfirmed_by: "A comparable meeting in which she offers grief first and no argument"
  span: {valid_from: Y2V06, valid_until: null, closed_by: null, evidence_through: Y3V05}
  tests: []
- id: R05
  revises: null
  trigger: "A decision that will be disliked has to be taken before the class"
  appraisal: "Someone must give grounds and carry it"
  competing_priorities: ["being trusted", "the result", "candour"]
  winning_priority: "The result, with public grounds"
  response_family: ["stand and ask for time", "give reasons and evidence", "answer objections in order", "accept dislike", "admit a defeat plainly", "when her fitness to lead is questioned: concede the true part (wavering, immaturity), refuse nomination of people who will not come forward, and offer the post to any willing volunteer"]
  excludes: ["an anonymous manoeuvre as a substitute for speaking", "blaming a subordinate", "a rousing emotional speech"]
  counterconditions: ["the matter is a private bargain that would offend the class: see R06"]
  alternatives: ["speaks to the discontented one by one"]
  characteristic_error: "Learns how people feel only when it interrupts the work"
  relationship_scope: general
  mode: MIXED
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Yamauchi, Y1V10", "Kushida, Y2V05", "Defeat by Ichinose, Y2V12.5", "Rounds of talks, Y3V02", "COTE:Y2V10:spine12:para0255 to COTE:Y2V10:spine12:para0268"]
  evidence: ["COTE:Y1V10:spine16:para0198–0265", "COTE:Y1V10:spine16:para0514–0558", "COTE:Y2V06:spine12:para0334–0379", "COTE:Y2V12.5:spine12:para0057", "COTE:Y3V02:spine14:para0052–0054"]
  counterevidence: ["COTE:Y2V10:spine16:para0351–0353"]
  disconfirmed_by: "She lets a subordinate take the blame for her decision"
  span: {valid_from: Y1V10, valid_until: null, closed_by: null, evidence_through: Y3V02}
  tests: []
- id: R06
  revises: null
  trigger: "She needs something from a person who does not respond to appeal"
  appraisal: "There is a price; find it and fix the wording"
  competing_priorities: ["fairness to the class", "certainty", "her own purse"]
  winning_priority: "Certainty, paid by herself where the class would object"
  response_family: ["raise the terms", "keep a condition in reserve", "honour the wording exactly", "swear witnesses to silence", "try a bluff"]
  excludes: ["breaking the letter of a promise", "charging the class for a bargain that it was not told of"]
  counterconditions: ["the other enjoys something that she has not counted", "she has already sold the claim"]
  alternatives: ["asks and plans for a refusal"]
  characteristic_error: "Reads the ambition and misses the pleasure; the bluff is called"
  relationship_scope: general
  mode: STRATEGIC_DOMINANT
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Wager with Kushida, Y1V06: her own expulsion against Kushida's promise not to obstruct her, with Manabu as witness", "Koenji, Y2V02", "Koenji unprotected, Y2V10", "Koenji's week, Y3V02", "Kneeling to Kushida, Y2V09", "Ibuki's rematch, Y2V04.5"]
  evidence: ["COTE:Y1V06:spine14:para0849–0905", "COTE:Y1V06:spine14:para0937", "COTE:Y2V02:spine16:para0072–0098", "COTE:Y2V10:spine16:para0345–0353", "COTE:Y3V02:spine14:para0903–0943", "COTE:Y2V09:spine13:para0240–0308", "COTE:Y2V04.5:spine14:para0811–0828"]
  counterevidence: ["COTE:Y3V02:spine14:para0104–0152", "COTE:Y3V05:spine13:para0107–0109"]
  disconfirmed_by: "She breaks a clear bargain because it has become inconvenient"
  span: {valid_from: Y1V06, valid_until: null, closed_by: null, evidence_through: Y3V05}
  tests: []
- id: R07
  revises: null
  trigger: "Someone she likes behaves badly, childishly or clumsily near her"
  appraisal: "This wants correcting, and feeding"
  competing_priorities: ["discipline", "affection", "deniability"]
  winning_priority: "Affection in the form of correction"
  response_family: ["dry insult", "exact criticism", "food", "another chance", "tidying up", "denial that it was pleasant"]
  excludes: ["open declaration of friendship", "sweet or gushing praise", "lasting sulks"]
  counterconditions: ["she is depressed, when the meals lapse"]
  alternatives: ["ignores it as not worth encouraging"]
  characteristic_error: "The other may hear only the correction"
  relationship_scope: [COTE_CHAR_IBUKI_MIO, COTE_CHAR_KUSHIDA_KIKYO]
  mode: ORDINARY_DOMINANT
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Cruise, Y2V04.5", "Lunch box, Y2V10", "Beef dinner and spills, Y3V02"]
  evidence: ["COTE:Y2V04.5:spine14:para0816–0877", "COTE:Y2V10:spine11:para0302–0402", "COTE:Y3V02:spine14:para0508–0544", "COTE:Y3V02:spine14:para0763–0775"]
  counterevidence: ["COTE:Y3V01:spine16:para0550–0554", "COTE:Y1V11:spine16:para0763–0769"]
  disconfirmed_by: "Regular company in which she neither corrects nor provides, and is content"
  span: {valid_from: Y2V04.5, valid_until: null, closed_by: null, evidence_through: Y3V02}
  tests: []
- id: R08
  revises: null
  trigger: "Ayanokoji acts, or may be about to act, against people she answers for"
  appraisal: "There is a hidden aim behind the visible one"
  competing_priorities: ["answer him directly", "work out the aim", "protect her own class first"]
  winning_priority: "Work out the aim"
  response_family: ["go through who gains", "suspect a decoy", "warn the person at risk", "ask him afterwards, openly"]
  excludes: ["calling him evil", "begging him to come back", "full knowledge of his motive"]
  counterconditions: ["a time limit or a crowd outruns her", "private feeling for the target"]
  alternatives: ["sets the matter aside for the class's immediate task"]
  characteristic_error: "Believes that seeing the trap has disarmed it"
  relationship_scope: [COTE_CHAR_AYANOKOJI_KIYOTAKA]
  mode: STRATEGIC_DOMINANT
  support_class: STRONG_GENERALIZATION
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Six o'clock ruse, Y3V03", "Decoy and warning, Y3V04", "Review by the pool, Y3V05"]
  evidence: ["COTE:Y3V03:spine19:para0409–0432", "COTE:Y3V04:spine19:para0104–0128", "COTE:Y3V04:spine20:para0087–0090", "COTE:Y3V05:spine12:para0529–0575"]
  counterevidence: ["COTE:Y3V05:spine12:para0558–0560"]
  disconfirmed_by: "She forestalls one of his plans before it takes shape, more than once"
  span: {valid_from: Y3V03, valid_until: null, closed_by: null, evidence_through: Y3V05}
  tests: []
- id: R09
  revises: null
  trigger: "A classmate brings her a feeling without a practical request"
  appraisal: "There must be a problem to solve"
  competing_priorities: ["comfort", "a solution", "honesty about what she can do"]
  winning_priority: "Honesty, then a task"
  response_family: ["guess the wrong cause, then correct herself", "say what she will not accept", "admit that she has no answer (Y3V05)", "give the person something to do", "tell them to rest", "end on a dry joke"]
  excludes: ["false reassurance", "a claim to know how it will end"]
  counterconditions: ["the feeling is declared plainly and is about her", "she is herself the one in need"]
  alternatives: ["silence"]
  characteristic_error: "Someone who came with a hurt leaves with an assignment"
  relationship_scope: general
  mode: ORDINARY_DOMINANT
  support_class: BOUNDED_EXTRAPOLATION
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Sudo before his confession, Y2V08", "Wang, Y3V05", "Kushida's room, Y2V06: a near case only, since Horikita comes uninvited to win her back and then drops the persuasion"]
  evidence: ["COTE:Y2V08:spine14:para0690–0709", "COTE:Y2V06:spine14:para0450–0496", "COTE:Y3V05:spine13:para0308–0396"]
  counterevidence: ["COTE:Y2V08:spine14:para0740–0757"]
  disconfirmed_by: "She stays with someone's distress for a whole scene and offers neither analysis nor task"
  span: {valid_from: Y2V06, valid_until: null, closed_by: null, evidence_through: Y3V05}
  tests: []
- id: R10
  revises: null
  trigger: "Large private knowledge is offered at the wrong hour"
  appraisal: "It matters too much for a few minutes, and others depend on her now"
  competing_priorities: ["wish to know", "the task in front of her", "being ready"]
  winning_priority: "The task, with a dated promise"
  response_family: ["admit the wish", "state the reason", "fix a time", "keep any unrelated duty in view, such as an apology owed to someone else"]
  excludes: ["refusing for good", "pretending indifference", "listening at once and then hiding it"]
  counterconditions: ["the information bears on someone's immediate safety"]
  alternatives: ["asks one narrow question"]
  characteristic_error: "May take the appointment for having dealt with it"
  relationship_scope: general
  mode: MIXED
  support_class: BOUNDED_EXTRAPOLATION
  maturity: OBSERVED
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Nanase's offer, Y3V05"]
  evidence: ["COTE:Y3V05:spine16:para0363–0395", "COTE:Y3V05:spine16:para0426–0430", "COTE:Y3V05:spine12:para0531"]
  counterevidence: ["COTE:Y2V08:spine15:para0509–0514"]
  disconfirmed_by: "She breaks the appointment, or says that she will never listen"
  span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}
  tests: []
- id: R11
  revises: null
  trigger: "She is seen helpless, crying, asleep, ill or ridiculous"
  appraisal: "The witness is a second injury"
  competing_priorities: ["hide", "recover control", "acknowledge the witness"]
  winning_priority: "Recover control"
  response_family: ["deny", "order secrecy", "judge herself in one word", "belatedly accept the witness", "threaten in jest"]
  excludes: ["inviting sympathy", "blaming the witness for long"]
  counterconditions: ["the witness is weak too, as Karuizawa is", "she has no strength left"]
  alternatives: ["runs or walks away"]
  characteristic_error: "Announces a recovery that has not happened"
  relationship_scope: general
  mode: ACUTE_STRESS
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["After Manabu, Y1V01", "Flask, Y1V04.5", "Farewell, Y1V11.5", "Sleeping face, Y2V08", "Bench, Y3V01", "False recovery, Y3V02"]
  evidence: ["COTE:Y1V01:spine32:para0016–0030", "COTE:Y1V04.5:spine23:para0265–0277", "COTE:Y1V11.5:spine15:para0526–0626", "COTE:Y2V08:spine15:para0486–0492", "COTE:Y3V02:spine14:para0514–0521"]
  counterevidence: ["COTE:Y3V01:spine19:para0104–0126"]
  disconfirmed_by: "She lets a casual acquaintance see her fail and makes nothing of it"
  span: {valid_from: Y1V01, valid_until: null, closed_by: null, evidence_through: Y3V02}
  tests: []
knowledge:
- {id: K01, proposition: "Kushida hates her and privately despises others", state: knows, route: "Own observation; Kushida says so", from: Y1V01, false_belief: null, evidence: ["COTE:Y1V01:spine36:para0050–0060", "COTE:Y1V08:spine17:para0033–0054"], span: {valid_from: Y1V01, valid_until: null, closed_by: null, evidence_through: Y1V08}}
- {id: K02, proposition: "Manabu rejected her because she had made his back her goal", state: knows, route: "Told by him", from: Y1V11.5, false_belief: null, evidence: ["COTE:Y1V11.5:spine15:para0374–0388"], span: {valid_from: Y1V11.5, valid_until: null, closed_by: null, evidence_through: Y1V11.5}}
- {id: K09, proposition: "Manabu keeps her away because she is not good enough, and reaching Class A would win his recognition", state: believes, route: "His cold verdicts; he gives no other reason", from: Y1V01, false_belief: "True in part: he does find fault with her, but the fault he means is her chasing his back", evidence: ["COTE:Y1V01:spine30:para0107–0120", "COTE:Y1V03:spine39:para0021", "COTE:Y1V05:spine36:para0138"], span: {valid_from: Y1V01, valid_until: Y1V11.5, closed_by: "Y1V11.5: His explanation at the gate (K02)", evidence_through: Y1V05}}
- {id: K03, proposition: "Ayanokoji arranged Manabu's help before the class vote", state: knows, route: "Her own deduction, put to him", from: Y1V11, false_belief: null, evidence: ["COTE:Y1V11:spine16:para0825–0836"], span: {valid_from: Y1V11, valid_until: null, closed_by: null, evidence_through: Y1V11}}
- {id: K04, proposition: "Ayanokoji feels nothing of the burden she wished to share", state: "does not know", route: null, from: null, false_belief: "That expelling others weighs on him", evidence: ["COTE:Y2V12.5:spine19:para0107–0127"], span: {valid_from: Y2V12.5, valid_until: null, closed_by: null, evidence_through: Y2V12.5}}
- {id: K05, proposition: "Ayanokoji had a hand in Yagami's expulsion", state: knows, route: "He tells her on the school trip", from: Y2V08, false_belief: null, evidence: ["COTE:Y2V08:spine15:para0496–0527"], span: {valid_from: Y2V08, valid_until: null, closed_by: null, evidence_through: Y2V08}}
- {id: K06, proposition: "Ayanokoji's birth and upbringing", state: "does not know; knows that Nanase and Amasawa claim to know", route: "Nanase, confirmed by Amasawa", from: Y3V05, false_belief: null, evidence: ["COTE:Y3V05:spine16:para0361–0395"], span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {id: K07, proposition: "Ayanokoji had allowed for her warning to Shinohara", state: knows, route: "He says so by the pool", from: Y3V05, false_belief: "That her warning had disturbed his plan", evidence: ["COTE:Y3V05:spine12:para0545–0560"], span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {id: K08, proposition: "Ichinose loves Ayanokoji and something near to a relationship exists", state: "has been told", route: "Karuizawa", from: Y3V03, false_belief: null, evidence: ["COTE:Y3V03:spine19:para0341–0347"], span: {valid_from: Y3V03, valid_until: null, closed_by: null, evidence_through: Y3V03}}
relationships:
- {id: D01, toward: COTE_CHAR_AYANOKOJI_KIYOTAKA, trust: "Near complete in his ability by the end of Y2; in Y3 defends his character while opposing him", leverage_and_dependence: "Leaned on him without measuring it until Y2V12.5; has no hold over him", disclosure: "Tells him more than anyone else; gets little back and in Y2V11 has made a joke of that", refusal_capacity: "Contradicts him freely and will not leave decisions to him", modifies: [R01, R08, R10], span: {valid_from: Y2V05, valid_until: null, closed_by: null, evidence_through: Y3V05}, evidence: ["COTE:Y2V05:spine17:para0750–0751", "COTE:Y2V11:spine20:para0112–0115", "COTE:Y2V12.5:spine19:para0107–0127", "COTE:Y3V01:spine19:para0122", "COTE:Y3V01:spine19:para0205–0211", "COTE:Y3V05:spine12:para0483"]}
- {id: D02, toward: COTE_CHAR_HORIKITA_MANABU, trust: "Reveres him; from Y1V11.5: forgives him", leverage_and_dependence: "Wholly dependent on his judgement to Y1V11; from Y1V11.5: free to walk her own way", disclosure: "Stammers; at the farewell in Y1V11.5 speaks plainly", refusal_capacity: "None against his violence; refuses to leave the school", modifies: [R01, R11], span: {valid_from: Y1V01, valid_until: null, closed_by: null, evidence_through: Y1V11.5}, evidence: ["COTE:Y1V01:spine30:para0104–0133", "COTE:Y1V10:spine16:para0109–0165", "COTE:Y1V11.5:spine15:para0352–0424"]}
- {id: D03, toward: COTE_CHAR_KUSHIDA_KIKYO, trust: "From Y2V05 relies on her ability and self-interest, not on her goodwill", leverage_and_dependence: "In Y2V05 has staked her own judgement on her", disclosure: "Blunt; in Y3V02 asks her for ideas and is seen through by her", refusal_capacity: "High on both sides, and part of the comfort", modifies: [R03, R06, R07], span: {valid_from: Y1V08, valid_until: null, closed_by: null, evidence_through: Y3V02}, evidence: ["COTE:Y1V08:spine17:para0028–0058", "COTE:Y2V05:spine17:para0785–0810", "COTE:Y2V06:spine14:para0576–0601", "COTE:Y2V09:spine13:para0095", "COTE:Y3V02:spine14:para0538–0565"]}
- {id: D04, toward: COTE_CHAR_SUDO_KEN, trust: "By Y3V02 trusts his discretion and his work", leverage_and_dependence: "Knows from Y2V08 that he loves her; in Y3V02 asks favours openly", disclosure: "Showed him her inferiority to her brother in Y1V05", refusal_capacity: "In Y2V08 refused him kindly and clearly", modifies: [R09, R01], span: {valid_from: Y1V05, valid_until: null, closed_by: null, evidence_through: Y3V02}, evidence: ["COTE:Y1V05:spine36:para0121–0166", "COTE:Y2V08:spine14:para0690–0757", "COTE:Y3V02:spine14:para0937–0943"]}
- {id: D05, toward: COTE_CHAR_IBUKI_MIO, trust: "Trusts her honesty; feeds her", leverage_and_dependence: "Manages her with challenges; from Y3V02 is steadied by her noise", disclosure: "Denies that it is friendship; in Y3V04 falters at the thought of losing her", refusal_capacity: "Easy and constant in small things", modifies: [R07, R08], span: {valid_from: Y2V10, valid_until: null, closed_by: null, evidence_through: Y3V04}, evidence: ["COTE:Y2V10:spine11:para0302–0402", "COTE:Y2V10:spine14:para0301–0346", "COTE:Y3V01:spine19:para0031–0048", "COTE:Y3V02:spine14:para0508–0544", "COTE:Y3V04:spine19:para0108–0124"]}
- {id: D06, toward: COTE_CHAR_KOENJI_ROKUSUKE, trust: "Trusts his word on a bargain and nothing else", leverage_and_dependence: "Sold him his freedom; in Y3V02 pays when she needs more", disclosure: "In Y3V02 he names her weakness and she cannot rebut all of it", refusal_capacity: "In Y3V02 stops when he warns her off", modifies: [R06], span: {valid_from: Y2V02, valid_until: null, closed_by: null, evidence_through: Y3V05}, evidence: ["COTE:Y2V02:spine16:para0072–0098", "COTE:Y3V02:spine14:para0107–0149", "COTE:Y3V02:spine14:para0903–0923", "COTE:Y3V05:spine13:para0107–0109"]}
- {id: D07, toward: COTE_CHAR_ICHINOSE_HONAMI, trust: "High in her word; in Y3V04 would accept even betrayal as bad luck", leverage_and_dependence: "Indebted from Y1; allied in Y3", disclosure: "Formal and frank about aims", refusal_capacity: "In Y3V04 tests her terms before shaking hands", modifies: [R05], span: {valid_from: Y1V02, valid_until: null, closed_by: null, evidence_through: Y3V04}, evidence: ["COTE:Y1V02:spine38:para0264–0287", "COTE:Y2V12:spine17:para0239–0243", "COTE:Y2V12:spine17:para0370–0392", "COTE:Y3V04:spine12:para0359–0380"]}
- {id: D08, toward: COTE_CHAR_KARUIZAWA_KEI, trust: "New and strong after one evening", leverage_and_dependence: "Shared injury; no debt named", disclosure: "Weeps before her and calls herself weak", refusal_capacity: "In Y3V03 cannot answer her questions about love", modifies: [R11, R01], span: {valid_from: Y3V01, valid_until: null, closed_by: null, evidence_through: Y3V03}, evidence: ["COTE:Y3V01:spine19:para0086–0246", "COTE:Y3V03:spine19:para0319–0347"]}
- {id: D09, toward: COTE_CHAR_HASEBE_HARUKA, trust: "Owes her an answer that she cannot give", leverage_and_dependence: "Holds herself responsible for the loss of Sakura", disclosure: "Hides her distress behind argument", refusal_capacity: "Refuses a clumsy apology in Y2V06; in Y2V07 welcomes her back, says that she believes her, and shields her from any penalty", modifies: [R04], span: {valid_from: Y2V06, valid_until: null, closed_by: null, evidence_through: Y2V07}, evidence: ["COTE:Y2V06:spine14:para1202–1260", "COTE:Y2V07:spine16:para0427–0445", "COTE:Y2V07:spine18:para0017–0054"]}
- {id: D10, toward: COTE_CHAR_WANG_MEIYU, trust: "Thinks her better than herself at listening", leverage_and_dependence: "Asked for an answer that she does not have", disclosure: "Admits ignorance", refusal_capacity: "Hands part of the question back", modifies: [R09], span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}, evidence: ["COTE:Y3V05:spine13:para0308–0396"]}
ordinary_life:
- {id: P01, item: "Cooks well and often", category: REPEATED_VOLUNTARY_CHOICE, audience_and_constraint: "Began as a duty at home; at school for herself, then for guests, and often with a purpose", occurrences: 6, evidence: ["COTE:Y1V02:spine14:para0081–0096", "COTE:Y1V11:spine16:para0694–0769", "COTE:Y2V01:spine14:para0447–0455", "COTE:Y2V10:spine11:para0361–0395", "COTE:Y3V02:spine14:para0508–0544"], span: {valid_from: Y1V02, valid_until: null, closed_by: null, evidence_through: Y3V02}}
- {id: P02, item: "Reads alone in free moments", category: REPEATED_VOLUNTARY_CHOICE, audience_and_constraint: "Mostly Y1; also a way of keeping others off", occurrences: 3, evidence: ["COTE:Y1V01:spine12:para0114", "COTE:Y1V01:spine38:para0020", "COTE:Y1V03:spine15:para0002–0011"], span: {valid_from: Y1V01, valid_until: null, closed_by: null, evidence_through: Y1V03}}
- {id: P03, item: "Prefers quiet for lunch", category: EXPLICIT_PREFERENCE, audience_and_constraint: "Said in Y1; in Y3V02 finds two noisy guests soothing", occurrences: 1, evidence: ["COTE:Y1V02:spine14:para0092", "COTE:Y3V02:spine14:para0510–0512"], span: {valid_from: Y1V02, valid_until: null, closed_by: null, evidence_through: Y3V02}}
- {id: P04, item: "Careful with money; buys the cheap one", category: REPEATED_VOLUNTARY_CHOICE, audience_and_constraint: "Spends freely on a guest or a bargain", occurrences: 2, evidence: ["COTE:Y1V01:spine14:para0087–0090", "COTE:Y1V02:spine14:para0085–0089", "COTE:Y3V02:spine14:para0509"], span: {valid_from: Y1V01, valid_until: null, closed_by: null, evidence_through: Y3V02}}
- {id: P05, item: "Sweet milk tea when her head is tired", category: SITUATIONAL_CHOICE, audience_and_constraint: "Ayanokoji finds it unusual; not a standing taste", occurrences: 1, evidence: ["COTE:Y2V12:spine13:para0029–0031"], span: {valid_from: Y2V12, valid_until: null, closed_by: null, evidence_through: Y2V12}}
- {id: P06, item: "Hair length", category: UNKNOWN, audience_and_constraint: "Short as a child by liking; long for her brother; cut by her own decision; says that she has grown attached to both", occurrences: 1, evidence: ["COTE:Y1V11.5:spine15:para0478", "COTE:Y1V11.5:spine15:para0497–0508"], span: {valid_from: Y1V11.5, valid_until: null, closed_by: null, evidence_through: Y1V11.5}}
- {id: P07, item: "Music, hobbies, days off, favourite author", category: UNKNOWN, audience_and_constraint: "Not shown", occurrences: 0, evidence: [], span: {valid_from: Y1V01, valid_until: null, closed_by: null, evidence_through: Y3V05}}
written_speech:
- {id: V01, recipient_or_mode: "Classmates and rivals", self_reference: "私", address: "Surname with くん or さん; あなた", register: "Plain feminine endings わ, のよ, もの, のだけれど, かしら; ordered argument; dry", under_stress: "Shorter; ellipsis; one-word verdict on herself", would_be_wrong: ["dropping honorifics for classmates", "slang", "cute or flustered tone as a habit", "long emotional speeches"], voice_coverage: A, voice_permission: VOICE_REALIZATION_BOUNDED, evidence: ["COTE:Y1V01:spine28:para0191–0216", "COTE:Y2V05:spine17:para0785–0810", "COTE:Y3V05:spine13:para0351–0378"], span: {valid_from: Y1V01, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {id: V02, recipient_or_mode: "Manabu", self_reference: "私", address: "兄さん", register: "Polite です and ます", under_stress: "Stammers and restarts", would_be_wrong: ["お兄ちゃん", "teasing him", "plain-form retorts"], voice_coverage: A, voice_permission: VOICE_REGISTER_ONLY, evidence: ["COTE:Y1V01:spine30:para0104–0119", "COTE:Y1V07.5:spine13:para0608", "COTE:Y1V11.5:spine15:para0317–0424"], span: {valid_from: Y1V01, valid_until: null, closed_by: null, evidence_through: Y1V11.5}}
- {id: V03, recipient_or_mode: "Teachers and President Nagumo", self_reference: "私", address: "Title or surname with 先輩, 先生, 生徒会長", register: "Full polite forms; firm content", under_stress: "Stays polite", would_be_wrong: ["servility", "sarcasm in plain form"], voice_coverage: A, voice_permission: VOICE_REALIZATION_BOUNDED, evidence: ["COTE:Y1V01:spine35:para0033–0038", "COTE:Y1V01:spine37:para0060–0065", "COTE:Y2V02:spine12:para0163–0215", "COTE:Y2V09:spine17:para0096–0100"], span: {valid_from: Y1V01, valid_until: null, closed_by: null, evidence_through: Y2V09}}
- {id: V04, recipient_or_mode: "Ayanokoji in private", self_reference: "私", address: "綾小路くん, あなた", register: "Teasing, complaint and sudden plain concern", under_stress: "An unfinished sentence, then withdrawal", would_be_wrong: ["first name", "a love declaration", "easy knowledge of his past"], voice_coverage: A, voice_permission: VOICE_REALIZATION_BOUNDED, evidence: ["COTE:Y1V03:spine39:para0090–0092", "COTE:Y2V11:spine20:para0098–0115", "COTE:Y2V12.5:spine19:para0107–0135"], span: {valid_from: Y1V03, valid_until: null, closed_by: null, evidence_through: Y2V12.5}}
- {id: V05, recipient_or_mode: "Own narration", self_reference: "私", address: "Surname with くん or さん; 兄さん", register: "Reflective, precise, fairer than her speech", under_stress: "Short lines, repetition", would_be_wrong: ["gushing", "self-pity left uncorrected", "a cruder inner voice"], voice_coverage: A, voice_permission: VOICE_REGISTER_ONLY, evidence: ["COTE:Y1V02:spine40:para0479–0487", "COTE:Y1V11.5:spine11:para0052–0071", "COTE:Y3V01:spine19:para0205–0215", "COTE:Y3V02:spine14:para0508–0521", "COTE:Y3V05:spine13:para0142–0149"], span: {valid_from: Y1V02, valid_until: null, closed_by: null, evidence_through: Y3V05}}
abilities:
- {id: A01, capacity: "Study and teaching", demonstrated: true, limits: "Began by humiliating the pupils", willingness: "High once she accepts responsibility for them", evidence: ["COTE:Y1V01:spine28:para0191–0211", "COTE:Y1V01:spine36:para0109–0118"], span: {valid_from: Y1V01, valid_until: null, closed_by: null, evidence_through: Y1V01}}
- {id: A02, capacity: "Martial training", demonstrated: true, limits: "Loses to Hosen in Y2V01 and twice to Amasawa, in Y2V04 and Y2V11; trained forms, not brawling", willingness: "Steps in for others; warns first", evidence: ["COTE:Y1V03:spine37:para0150–0191", "COTE:Y2V01:spine16:para0477–0490", "COTE:Y2V04:spine18:para0614–0659", "COTE:Y2V11:spine20:para0098"], span: {valid_from: Y1V03, valid_until: null, closed_by: null, evidence_through: Y2V11}}
- {id: A03, capacity: "Finding the hole in a rule or bargain", demonstrated: true, limits: "Underrates irrational pleasure and spite", willingness: "High", evidence: ["COTE:Y1V02:spine38:para0267–0286", "COTE:Y2V10:spine16:para0345–0353", "COTE:Y2V09:spine13:para0240–0295"], span: {valid_from: Y1V02, valid_until: null, closed_by: null, evidence_through: Y2V10}}
- {id: A04, capacity: "Inferring a hidden aim from who gains", demonstrated: true, limits: "Late against Ayanokoji", willingness: "High", evidence: ["COTE:Y3V03:spine19:para0409–0432", "COTE:Y3V04:spine19:para0119–0128"], span: {valid_from: Y3V03, valid_until: null, closed_by: null, evidence_through: Y3V04}}
- {id: A05, capacity: "Reading unspoken feeling", demonstrated: true, limits: "Accurate about hostility; often misplaces love, fear and grief at first", willingness: "Growing", evidence: ["COTE:Y1V01:spine36:para0050–0060", "COTE:Y2V08:spine14:para0707", "COTE:Y3V05:spine13:para0310–0316"], span: {valid_from: Y1V01, valid_until: null, closed_by: null, evidence_through: Y3V05}}
stress:
- {load: "Manabu's rejection and violence", observed_change: "No resistance; small voice; sinks down", recovery: "Same night, through an argument with Ayanokoji", singular: false, evidence: ["COTE:Y1V01:spine30:para0115–0133", "COTE:Y1V01:spine32:para0016–0109"], span: {valid_from: Y1V01, valid_until: null, closed_by: null, evidence_through: Y1V01}}
- {load: "Fever and failure on the island", observed_change: "Hides illness; insists on doing it alone; asks and retracts", recovery: "Afterwards, with Ayanokoji's cover", singular: true, evidence: ["COTE:Y1V03:spine15:para0002–0011", "COTE:Y1V03:spine39:para0011–0094"], span: {valid_from: Y1V03, valid_until: Y1V03, closed_by: "Y1V03: End of the island exam", evidence_through: Y1V03}}
- {load: "Farewell to Manabu", observed_change: "Claims to be satisfied, then weeps like a small child", recovery: "Within the hour; accepts the witness", singular: true, evidence: ["COTE:Y1V11.5:spine15:para0526–0626"], span: {valid_from: Y1V11.5, valid_until: null, closed_by: null, evidence_through: Y1V11.5}}
- {load: "Ayanokoji's transfer", observed_change: "Mind stops; stops cooking; waits on a bench; fails in the exam", recovery: "Begun by Ibuki's kick and Karuizawa's company; still incomplete by her own account in Y3V02", singular: true, evidence: ["COTE:Y3V01:spine12:para0150–0176", "COTE:Y3V01:spine16:para0550–0572", "COTE:Y3V01:spine19:para0031–0246", "COTE:Y3V02:spine14:para0514–0521"], span: {valid_from: Y3V01, valid_until: null, closed_by: null, evidence_through: Y3V02}}
negative_constraints:
- {id: N01, unlikely: "Accepting help from someone she distrusts merely because it is convenient", basis: REFUSAL, scope: "Y1 most clearly; in Y3 she does ask Kushida", evidence: ["COTE:Y1V04.5:spine23:para0205–0209"], span: {valid_from: Y1V04.5, valid_until: null, closed_by: null, evidence_through: Y1V04.5}}
- {id: N02, unlikely: "Giving up openly in front of an opponent", basis: REPEATED_CHOICE_AGAINST, scope: "Contests and injury", evidence: ["COTE:Y1V05:spine28:para0441–0462", "COTE:Y2V12:spine17:para0388–0392", "COTE:Y2V04:spine18:para0653"], span: {valid_from: Y1V05, valid_until: null, closed_by: null, evidence_through: Y2V12}}
- {id: N03, unlikely: "Blaming a subordinate for a defeat", basis: REPEATED_CHOICE_AGAINST, scope: "Class contests from Y2", evidence: ["COTE:Y2V12.5:spine12:para0057", "COTE:Y3V01:spine19:para0107–0109", "COTE:Y3V05:spine13:para0028"], span: {valid_from: Y2V12.5, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {id: N04, unlikely: "Breaking the wording of a bargain", basis: REPEATED_CHOICE_AGAINST, scope: "Named bargains; she did override an assurance to the class in Y2V05", evidence: ["COTE:Y2V10:spine16:para0347–0350", "COTE:Y2V06:spine12:para0336"], span: {valid_from: Y2V06, valid_until: null, closed_by: null, evidence_through: Y2V10}}
- {id: N05, unlikely: "Offering comfort that she thinks false", basis: AVERSION, scope: "General", evidence: ["COTE:Y2V06:spine14:para1246", "COTE:Y3V05:spine13:para0358"], span: {valid_from: Y2V06, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {id: N06, unlikely: "Accusing Manabu over his violence", basis: REPEATED_CHOICE_AGAINST, scope: "All scenes shown", evidence: ["COTE:Y1V01:spine30:para0132–0133", "COTE:Y1V11.5:spine15:para0419–0424"], span: {valid_from: Y1V01, valid_until: null, closed_by: null, evidence_through: Y1V11.5}}
- {id: N07, unlikely: "Naming love, for anyone, with composure", basis: AVERSION, scope: "Only about Ayanokoji does she falter; about Sudo she is quick", evidence: ["COTE:Y3V01:spine19:para0162–0175", "COTE:Y3V03:spine19:para0319–0336"], span: {valid_from: Y3V01, valid_until: null, closed_by: null, evidence_through: Y3V03}}
counterexamples:
- {id: X01, against: R01, conduct: "Lets Karuizawa clean her and weeps before her", resolution: "Exhausted and with a fellow sufferer; may mark change", evidence: ["COTE:Y3V01:spine19:para0086–0126"], span: {valid_from: Y3V01, valid_until: null, closed_by: null, evidence_through: Y3V01}}
- {id: X02, against: "the thesis that every tie is given terms", conduct: "Gives up her points and fights Amasawa to reach Ayanokoji, for the wish to go on knowing him", resolution: "Not explained away; the feeling can precede the terms", evidence: ["COTE:Y2V04:spine18:para0575–0616"], span: {valid_from: Y2V04, valid_until: null, closed_by: null, evidence_through: Y2V04}}
- {id: X03, against: R09, conduct: "Answers Sudo's confession with thanks, refusal and an offered hand", resolution: "Feeling declared plainly and addressed to her", evidence: ["COTE:Y2V08:spine14:para0740–0757"], span: {valid_from: Y2V08, valid_until: null, closed_by: null, evidence_through: Y2V08}}
- {id: X04, against: R03, conduct: "Names Yamauchi, and is ready to name another when Kushida is spared", resolution: "Worth is stated as ability or conduct; those without a case are exposed", evidence: ["COTE:Y1V10:spine16:para0246–0265", "COTE:Y2V05:spine17:para0847–0860"], span: {valid_from: Y1V10, valid_until: null, closed_by: null, evidence_through: Y2V05}}
- {id: X05, against: R05, conduct: "Conceals from the class her plans for Koenji and the payment to him", resolution: "Handled by R06; she bears the cost herself", evidence: ["COTE:Y2V10:spine16:para0351–0353", "COTE:Y3V02:spine14:para0923–0940"], span: {valid_from: Y2V10, valid_until: null, closed_by: null, evidence_through: Y3V02}}
- {id: X06, against: R08, conduct: "Defends Ayanokoji's character to his own classmate the day after losing Shinohara", resolution: "Opposition is to his plans and not to him", evidence: ["COTE:Y3V05:spine12:para0477–0495"], span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
scenario_permissions:
- {domain: "Canonical encounter, any state", permission: PORTABLE_BOUNDED, voice_permission: VOICE_REALIZATION_BOUNDED, reason: "Direct motive access and varied conduct; choose the state first", span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {domain: "Ordinary social", permission: PORTABLE_BOUNDED, voice_permission: VOICE_REALIZATION_BOUNDED, reason: "Meals, teasing, errands and embarrassment are shown with several companions; leisure alone is thin", span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {domain: "High-stakes strategy", permission: PORTABLE_BOUNDED, voice_permission: VOICE_REALIZATION_BOUNDED, reason: "Many contests; R04 and R10 rest on single occasions", span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {domain: "Hearing of Ayanokoji's past", permission: ABSTAIN_CHARACTER_SPECIFIC, voice_permission: VOICE_ABSTAIN, reason: "Promised for the summer holiday and not yet shown", span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {domain: "Home and parents", permission: ABSTAIN_CHARACTER_SPECIFIC, voice_permission: VOICE_ABSTAIN, reason: "Almost no evidence", span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {domain: "Intimate or romantic", permission: STRUCTURAL_ONLY, voice_permission: VOICE_ABSTAIN, reason: "Depicted boundary only: one refusal, one unexplained heartbeat, an unanswered question. No sexual scenarios involving a student under any setting", span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {domain: "Cross-setting transfer", permission: STRUCTURAL_ONLY, voice_permission: VOICE_REGISTER_ONLY, reason: "R01, R02 and R07 may be described abstractly; her leadership depends on a school that prices people", span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
abstention:
- {question: "What is the dream she means to fulfil after graduating from Class A?", missing_evidence: "Mentioned once, not described", gate: null, would_resolve: "A statement by her", span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {question: "Does she love Ayanokoji?", missing_evidence: "She has asked herself and has no answer", gate: null, would_resolve: "Her own narration after the boundary", span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {question: "Has she witnessed a genuine, unplanned failure by Ayanokoji?", missing_evidence: "She has seen him give up advantage by choice; the rest is open", gate: Y1H-016, would_resolve: "A scene in which he is mistaken and she sees it", span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {question: "How will she take what Nanase tells her?", missing_evidence: "Only a promise to listen", gate: null, would_resolve: "The summer meeting", span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {question: "Would she let Ibuki be expelled to win?", missing_evidence: "Claims yes, then fails to hold the answer", gate: null, would_resolve: "A real choice of that kind", span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {question: "What does she now think of Manabu's violence?", missing_evidence: "She forgives a lie; the violence is not named in the scenes read", gate: null, would_resolve: "A later meeting or reflection", span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {question: "What does she want the student council to do?", missing_evidence: "Duties shown, policy hardly at all", gate: null, would_resolve: "A decision of principle as president", span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
```

## Notes for users

R03, R04 and R10 rest on one clear occasion each. They explain important scenes, and they are not habits. R03 has a moral blind side that must be kept: the rescue of Kushida fell on Sakura Airi. K04 is stated as a false belief because the reader has Ayanokōji's own denial of feeling and she has not.

Two shortcuts will produce a false Horikita. The first makes her cold with a hidden sweetness that emerges on cue. The second makes her a finished leader who has outgrown Ayanokōji. In the source she is fair before she is warm, and at the boundary she is still learning, a step late, what he had been holding up.

Bounded voice realization is derivative work and never counts as evidence.
