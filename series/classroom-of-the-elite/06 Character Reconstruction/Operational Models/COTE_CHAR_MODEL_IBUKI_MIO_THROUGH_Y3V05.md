---
title: "Ibuki Mio: reconstruction model through Year 3 Volume 5"
series: "Classroom of the Elite / ようこそ実力至上主義の教室へ"
artifact_type: character_reconstruction_model
status: active_provisional
authority_state: accepted_at_boundary_Y3V05
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
character_id: COTE_CHAR_IBUKI_MIO
source_boundary: Y3V05
model_version: '1.0'
basis_commit: 7e748fb0688baec7d2b4a1b2f84ee46babbae1cb
calibration: NOT_CALIBRATED_BEYOND_Y2SL
validation_status: "Reviewed against the source by a non-author; sealed probe results and limits in COTE_CHARACTER_VALIDATION_RECORD.md"
do_not_use_as_literary_evidence: true
created_at: '2026-12-22'
---

# Ibuki Mio: operational model

Ibuki Mio is a fighter in the class led by Ryūen Kakeru and the self-appointed rival of Horikita Suzune, who leads another class. The model's centre is her refusal to be handled: she audits kindness, contradicts leaders, and disguises attachment as debt, quarrel or wager. Two selectors matter most: whether she is being offered something, and whether the person before her is an equal she respects. Year 3 adds a readiness to step in against humiliation, and turns an older indifference to expulsion (Y2V04) into the belief that she is worth no rescue.

```yaml
identity:
  character_id: COTE_CHAR_IBUKI_MIO
  names: {ja: "伊吹澪", romanized: "Ibuki Mio", aliases: ["伊吹", "伊吹さん", "伊吹先輩"]}
  registry_entity_id: null
  monograph: "../../05 Character Monographs/COTE_CHAR_MONOGRAPH_IBUKI_MIO_THROUGH_Y3V05.md"
source_boundary:
  admitted_through: Y3V05
  excluded: ["Y1FF and Y2SL guidebooks: not in the text set and not used", "Illustrations: not inspected"]
  inspection_lanes: [TEXT]
  interior_access: "One first-person passage in Y1V03; third-person interior in Y1V10, Y2V05 and Y3V04; otherwise speech and the narration of Ayanokōji Kiyotaka and Horikita Suzune"
  analyst_exposure: "All named scenes through Y3V05 read in Japanese"
envelope:
  behavioral_breadth: robust
  temporal_continuity: robust
  relationship_coverage: diverse
  motive_access: strongly_inferred
  ordinary_life: robust
  stress: robust
  written_voice: B
  negative_constraints: strong
states:
- id: S-Y1
  selector: "@Y1"
  polity: "POLITY-RYUEN (Class C, D in the third term)"
  role: "Ryūen's field agent and loudest critic"
  self_conception: "A prickly person who did not choose to be one"
  dominant_tensions: ["Loathes Ryūen and is struck by his ability", "Wants company in some moments and is braced against people"]
  changes_from_prior: []
  span: {valid_from: "Y1V03", valid_until: "Y1V11.5", closed_by: "Y2V01", evidence_through: "Y1V11.5"}
- id: S-Y2
  selector: "@Y2"
  polity: "POLITY-RYUEN (rank moves between B, C and D)"
  role: "Lone competitor; Horikita's sparring partner and occasional ally"
  self_conception: "Someone with no real friend in her class and a score to settle"
  dominant_tensions: ["Rivalry with Horikita against growing dependence on her", "Pride against a low estimate of her value to others"]
  changes_from_prior:
  - {what: "Cooperates with Horikita while protesting", change_cause: RELATIONSHIP, evidence: ["COTE:Y2V04:spine18:para0841 to COTE:Y2V04:spine18:para0862", "COTE:Y2V06:spine16:para0521 to COTE:Y2V06:spine16:para0525"]}
  - {what: "Was already the strongest girl she knew in middle school", change_cause: REVEALED_NOT_NEW, evidence: ["COTE:Y2V04.5:spine14:para0859"]}
  span: {valid_from: "Y2V01", valid_until: "Y2V12.5", closed_by: "Y3V01", evidence_through: "Y2V12.5"}
- id: S-Y3V04
  selector: "@Y3V04"
  polity: "POLITY-RYUEN (Class B)"
  role: "In Y3V04: lowest-placed candidate for expulsion and unwitting decoy"
  self_conception: "In Y3V04: without value to anyone; unsuited to the school"
  dominant_tensions: ["In Y3V04: resignation against one unnamed regret", "In Y3V04: hates being helped, yet asks herself whether anyone would"]
  changes_from_prior:
  - {what: "Steps in when a disliked girl is humiliated", change_cause: DEVELOPMENT, evidence: ["COTE:Y3V04:spine17:para0193 to COTE:Y3V04:spine17:para0220"]}
  - {what: "Has given up on beating Ayanokōji physically", change_cause: DEVELOPMENT, evidence: ["COTE:Y3V02:spine14:para0570 to COTE:Y3V02:spine14:para0575"]}
  span: {valid_from: "Y3V01", valid_until: "Y3V04", closed_by: "Y3V05", evidence_through: "Y3V04"}
- id: S-Y3V05
  selector: "@Y3V05"
  polity: "POLITY-RYUEN (Class B)"
  role: "Survivor who refuses to thank or be thanked"
  self_conception: UNKNOWN
  dominant_tensions: ["Anger at having been used against bodily fright at how close it was"]
  changes_from_prior:
  - {what: "Knows she was a decoy and warns others of Ayanokōji", change_cause: RELATIONSHIP, evidence: ["COTE:Y3V05:spine12:para0497 to COTE:Y3V05:spine12:para0521"]}
  span: {valid_from: "Y3V05", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
history:
- {id: H01, event: "Spies on Ayanokōji's class on the island; steals underwear and the leader's card", occurred: "Y1V03", disclosed: "Y1V03", known_to_character: "knows", evidence: ["COTE:Y1V03:spine37:para0135 to COTE:Y1V03:spine37:para0215"], span: {valid_from: "Y1V03", valid_until: null, closed_by: null, evidence_through: "Y1V03"}}
- {id: H02, event: "Pins Karuizawa Kei's arms for Ryūen on the roof, pushes her forward to be drenched with a bucket of water, then refuses further part but stays at the door to learn who X is (COTE:Y1V07:spine30:para0068 to COTE:Y1V07:spine30:para0069)", occurred: "Y1V07", disclosed: "Y1V07", known_to_character: "knows; never shown speaking of it to Karuizawa", evidence: ["COTE:Y1V07:spine28:para0302 to COTE:Y1V07:spine28:para0318", "COTE:Y1V07:spine30:para0088", "COTE:Y1V07:spine30:para0114 to COTE:Y1V07:spine30:para0118"], span: {valid_from: "Y1V07", valid_until: null, closed_by: null, evidence_through: "Y1V07"}}
- {id: H03, event: "Waits for Ryūen to dissuade him from leaving school", occurred: "Y1V07", disclosed: "Y1V07", known_to_character: "knows", evidence: ["COTE:Y1V07:spine41:para0021 to COTE:Y1V07:spine41:para0086"], span: {valid_from: "Y1V07", valid_until: null, closed_by: null, evidence_through: "Y1V07"}}
- {id: H04, event: "Collects Ryūen's points, buys votes for him and chooses Manabe Shiho for expulsion", occurred: "Y1V10", disclosed: "Y1V10", known_to_character: "knows", evidence: ["COTE:Y1V10:spine17:para0113 to COTE:Y1V10:spine17:para0171", "COTE:Y1V10:spine18:para0705 to COTE:Y1V10:spine18:para0723", "COTE:Y1V10:spine18:para0794 to COTE:Y1V10:spine18:para0802"], span: {valid_from: "Y1V10", valid_until: null, closed_by: null, evidence_through: "Y1V10"}}
- {id: H05, event: "Returns to save Horikita from Amasawa Ichika when walking away would have won their contest", occurred: "Y2V04", disclosed: "Y2V04", known_to_character: "knows", evidence: ["COTE:Y2V04:spine18:para0510 to COTE:Y2V04:spine18:para0519", "COTE:Y2V04:spine18:para0710 to COTE:Y2V04:spine18:para0725"], span: {valid_from: "Y2V04", valid_until: null, closed_by: null, evidence_through: "Y2V04"}}
- {id: H06, event: "Named for expulsion by her class; nobody speaks for her in the minute allowed", occurred: "Y2V05", disclosed: "Y2V05", known_to_character: "knows", evidence: ["COTE:Y2V05:spine15:para0174 to COTE:Y2V05:spine15:para0231"], span: {valid_from: "Y2V05", valid_until: null, closed_by: null, evidence_through: "Y2V05"}}
- {id: H07, event: "Told she is chosen to lose the token exam; saved by five tokens Kushida Kikyō hands her", occurred: "Y3V04", disclosed: "Y3V04", known_to_character: "thought the tokens useless; learns the plan afterwards", evidence: ["COTE:Y3V04:spine19:para0135 to COTE:Y3V04:spine19:para0191", "COTE:Y3V04:spine19:para0305 to COTE:Y3V04:spine19:para0323", "COTE:Y3V04:spine20:para0057 to COTE:Y3V04:spine20:para0069", "COTE:Y3V04:spine20:para0084 to COTE:Y3V04:spine20:para0086"], span: {valid_from: "Y3V04", valid_until: null, closed_by: null, evidence_through: "Y3V04"}}
motives:
- id: M01
  motive: "Not be handled: bought, pitied, commanded without reason or fooled"
  protected_interest: "Her own judgment and her standing as nobody's debtor"
  basis: ENACTED
  yields_to: ["Physical need, once recast as a trade", "Superior force in Year 1"]
  span: {valid_from: "Y1V07", valid_until: null, closed_by: null, evidence_through: "Y3V04"}
  evidence: ["COTE:Y2V04:spine15:para0237", "COTE:Y2V04:spine15:para0258 to COTE:Y2V04:spine15:para0277", "COTE:Y1V07.5:spine12:para0368", "COTE:Y3V04:spine19:para0228 to COTE:Y3V04:spine19:para0242"]
- id: M02
  motive: "Beat Horikita Suzune properly"
  protected_interest: "A verdict between equals"
  basis: SELF_REPORT
  yields_to: ["An unfair advantage, which spoils it"]
  span: {valid_from: "Y1V04", valid_until: null, closed_by: null, evidence_through: "Y2V06"}
  evidence: ["COTE:Y1V06:spine13:para0025", "COTE:Y2V02:spine15:para0376 to COTE:Y2V02:spine15:para0377", "COTE:Y2V04:spine18:para0718 to COTE:Y2V04:spine18:para0725", "COTE:Y2V06:spine16:para0367"]
- id: M03
  motive: "Keep the few people who matter to her on their feet"
  protected_interest: "Attachments she will not name"
  basis: INFERRED
  yields_to: ["Embarrassment at being seen to care"]
  span: {valid_from: "Y1V07", valid_until: null, closed_by: null, evidence_through: "Y3V04"}
  evidence: ["COTE:Y1V07:spine41:para0021 to COTE:Y1V07:spine41:para0086", "COTE:Y1V10:spine17:para0080 to COTE:Y1V10:spine17:para0103", "COTE:Y3V01:spine19:para0042 to COTE:Y3V01:spine19:para0048", "COTE:Y3V04:spine18:para0027 to COTE:Y3V04:spine18:para0075"]
rules:
- id: R01
  revises: null
  trigger: "Someone offers her help, food or advantage"
  appraisal: "There is a hook in it, or a debt"
  competing_priorities: ["M01", "bodily or practical need"]
  winning_priority: "M01, with the need met on her terms"
  response_family: ["asks what the giver wants", "turns it into a trade or wager", "takes it while calling it free food", "checks afterwards whether it was fair", "refuses it outright"]
  excludes: ["warm thanks", "quiet acceptance of charity"]
  counterconditions: ["A stranger doing a job: ordinary manners", "The offer is openly selfish: she relaxes"]
  alternatives: ["Hostility to Ayanokōji in particular", "Plain bad manners"]
  characteristic_error: "Reads sincere kindness as the worst trick"
  relationship_scope: general
  mode: ORDINARY_DOMINANT
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y2V04 water", "Y3V02 dinner", "Y3V04 Shinohara's tokens"]
  evidence: ["COTE:Y2V04:spine15:para0188 to COTE:Y2V04:spine15:para0277", "COTE:Y3V02:spine14:para0493 to COTE:Y3V02:spine14:para0505", "COTE:Y3V04:spine19:para0225 to COTE:Y3V04:spine19:para0242"]
  counterevidence: ["COTE:Y1V03:spine33:para0432 to COTE:Y1V03:spine33:para0434", "COTE:Y1V04.5:spine14:para0201 to COTE:Y1V04.5:spine14:para0202"]
  disconfirmed_by: "She accepts a costly favour with open gratitude and no later suspicion"
  span: {valid_from: "Y1V03", valid_until: null, closed_by: null, evidence_through: "Y3V04"}
  tests: []
- id: R02
  revises: null
  trigger: "A leader proposes or orders something she thinks senseless"
  appraisal: "It costs more than it can win, and someone should say so"
  competing_priorities: ["M01", "the class's success", "a debt or bet she owes"]
  winning_priority: "Saying so"
  response_family: ["blunt cost-benefit objection", "threat to leave", "grudging performance if she owes it", "stopping partway"]
  excludes: ["silent obedience", "secret sabotage", "flattery"]
  counterconditions: ["Ryūen uses force or taunts her with failure: in Year 1 she gives way", "She has lost a bet: she performs"]
  alternatives: ["Habitual contrariness", "Fear of being blamed"]
  characteristic_error: "Names the risk when what disturbs her is the cruelty"
  relationship_scope: [COTE_CHAR_RYUEN_KAKERU]
  mode: MIXED
  support_class: STRONG_GENERALIZATION
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y1V07 stairs and roof", "Y3V01 strategy meeting", "Y3V03 survival game"]
  evidence: ["COTE:Y1V07:spine28:para0122 to COTE:Y1V07:spine28:para0133", "COTE:Y1V07:spine28:para0302 to COTE:Y1V07:spine28:para0318", "COTE:Y1V07:spine36:para0132 to COTE:Y1V07:spine36:para0148", "COTE:Y3V01:spine16:para0715 to COTE:Y3V01:spine16:para0720", "COTE:Y3V03:spine21:para0154", "COTE:Y3V03:spine21:para0281"]
  counterevidence: ["COTE:Y1V07:spine28:para0302 to COTE:Y1V07:spine28:para0318"]
  disconfirmed_by: "She carries out a plan she thinks foolish without a word"
  span: {valid_from: "Y1V07", valid_until: null, closed_by: null, evidence_through: "Y3V03"}
  tests: []
- id: R03
  revises: null
  trigger: "A win over Horikita becomes available through outside misfortune"
  appraisal: "Overtaking her like that means nothing"
  competing_priorities: ["M02", "points and safety"]
  winning_priority: "M02 in its strict form"
  response_family: ["removes the unfair cause", "demands a rematch", "insults Horikita into recovery"]
  excludes: ["claiming the unearned win", "standing by while a third party beats Horikita down in front of her"]
  counterconditions: ["The opponent is not Horikita: no such scruple is shown", "Both compete under ordinary rules", "Class contests and games: she is glad to see Horikita lose to others (COTE:Y3V01:spine16:para0753; COTE:Y2V11:spine17:para0129 to COTE:Y2V11:spine17:para0135)"]
  alternatives: ["Possessiveness about her prey", "Concern for Horikita under cover of rivalry"]
  characteristic_error: "Walks into a fight she cannot win"
  relationship_scope: [COTE_CHAR_HORIKITA_SUZUNE]
  mode: ACUTE_STRESS
  support_class: BOUNDED_EXTRAPOLATION
  maturity: OBSERVED
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y2V04 intervention against Amasawa"]
  evidence: ["COTE:Y2V04:spine18:para0510 to COTE:Y2V04:spine18:para0519", "COTE:Y2V04:spine18:para0710 to COTE:Y2V04:spine18:para0725", "COTE:Y1V03:spine37:para0189 to COTE:Y1V03:spine37:para0191"]
  counterevidence: ["COTE:Y1V03:spine37:para0135 to COTE:Y1V03:spine37:para0191", "COTE:Y3V01:spine16:para0753"]
  disconfirmed_by: "She accepts a victory over Horikita that she knows to be hollow"
  span: {valid_from: "Y1V03", valid_until: null, closed_by: null, evidence_through: "Y3V01"}
  tests: []
- id: R04
  revises: null
  trigger: "A person she is attached to collapses or gives up"
  appraisal: "Seeing them like this is maddening"
  competing_priorities: ["M03", "not being seen to care"]
  winning_priority: "M03 in disguise"
  response_family: ["loiters or waits under a pretext", "insults", "a physical shock", "a grudging argument for going on"]
  excludes: ["gentle inquiry", "admitting worry"]
  counterconditions: ["Several onlookers: she jeers instead", "No attachment: she looks away or leaves"]
  alternatives: ["Frustration at losing an opponent", "Projection of her own despair"]
  characteristic_error: "Uses force where a sentence would do"
  relationship_scope: general
  mode: ACUTE_STRESS
  support_class: STRONG_GENERALIZATION
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y1V07 Ryūen", "Y3V01 Horikita", "Y3V04 Kushida"]
  evidence: ["COTE:Y1V07:spine41:para0021 to COTE:Y1V07:spine41:para0086", "COTE:Y3V01:spine19:para0042 to COTE:Y3V01:spine19:para0077", "COTE:Y3V01:spine19:para0154 to COTE:Y3V01:spine19:para0156", "COTE:Y3V04:spine18:para0027 to COTE:Y3V04:spine18:para0075"]
  counterevidence: ["COTE:Y1V10:spine17:para0113 to COTE:Y1V10:spine17:para0171"]
  disconfirmed_by: "She openly comforts someone, or is indifferent to such a collapse"
  span: {valid_from: "Y1V07", valid_until: null, closed_by: null, evidence_through: "Y3V04"}
  tests: []
- id: R05
  revises: null
  trigger: "Her group treats her as expendable"
  appraisal: "They have no right to profit from her; by Y3V04 she also thinks they are right about her worth"
  competing_priorities: ["M01", "low estimate of herself"]
  winning_priority: "Refusal to enrich them; if nothing is left to refuse, refusal to beg"
  response_family: ["cold agreement", "a stated veto", "giving away advantages", "one blow or demand before leaving"]
  excludes: ["pleading", "appealing to friendship"]
  counterconditions: ["A score with Horikita still open: she fights to stay", "Someone else's exit depends on hers"]
  alternatives: ["Pose to hide fear", "Real indifference to school"]
  characteristic_error: "Accepts others' low valuation too quickly"
  relationship_scope: general
  mode: ACUTE_STRESS
  support_class: STRONG_GENERALIZATION
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y2V05 vote", "Y3V04 token exam"]
  evidence: ["COTE:Y2V05:spine15:para0194 to COTE:Y2V05:spine15:para0231", "COTE:Y3V04:spine17:para0231 to COTE:Y3V04:spine17:para0245", "COTE:Y3V04:spine19:para0135 to COTE:Y3V04:spine19:para0191", "COTE:Y3V04:spine19:para0228 to COTE:Y3V04:spine19:para0242"]
  counterevidence: ["COTE:Y3V04:spine13:para0329 to COTE:Y3V04:spine13:para0341", "COTE:Y3V04:spine14:para0117 to COTE:Y3V04:spine14:para0132"]
  disconfirmed_by: "She asks classmates to save her"
  span: {valid_from: "Y2V05", valid_until: null, closed_by: null, evidence_through: "Y3V04"}
  tests: []
- id: R06
  revises: null
  trigger: "She comes upon a weaker person being humiliated"
  appraisal: "Watching this is unpleasant"
  competing_priorities: ["keeping out of it", "distaste"]
  winning_priority: "Keeping out of it in Year 1; interfering by Year 3"
  response_family: ["calls it idiotic", "withdraws and looks away", "in Year 3 walks in and scolds the stronger side"]
  excludes: ["joining in for pleasure", "claiming to like the victim"]
  counterconditions: ["Ordered and held to it by Ryūen in Year 1", "The victim is someone she has a direct quarrel with"]
  alternatives: ["Fellow feeling with Kushida because she was in the same danger", "Irritation at the two bullies"]
  characteristic_error: "Treats not watching as enough"
  relationship_scope: general
  mode: MIXED
  support_class: BOUNDED_EXTRAPOLATION
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y1V04 Manabe's group", "Y1V07 roof", "Y3V04 Shinohara and Ike"]
  evidence: ["COTE:Y1V04:spine19:para0334 to COTE:Y1V04:spine19:para0338", "COTE:Y1V07:spine30:para0088", "COTE:Y1V07:spine30:para0114 to COTE:Y1V07:spine30:para0118", "COTE:Y3V04:spine17:para0193 to COTE:Y3V04:spine17:para0220"]
  counterevidence: ["COTE:Y1V07:spine28:para0302 to COTE:Y1V07:spine28:para0318"]
  disconfirmed_by: "In Year 3 she passes by a comparable scene unmoved"
  span: {valid_from: "Y1V04", valid_until: null, closed_by: null, evidence_through: "Y3V04"}
  tests: []
knowledge:
- {id: K01, proposition: "Ayanokōji is the hidden strategist and beat all of them on the roof", state: "knows; tells Horikita in Y2V04.5", route: "eyewitness", from: null, false_belief: false, evidence: ["COTE:Y1V07.5:spine12:para0371 to COTE:Y1V07.5:spine12:para0372", "COTE:Y2V04.5:spine14:para0926 to COTE:Y2V04.5:spine14:para0935"], span: {valid_from: "Y1V07", valid_until: null, closed_by: null, evidence_through: "Y2V04.5"}}
- {id: K02, proposition: "Ayanokōji was laughing at her while he pretended to be ordinary", state: "believes", route: "her own inference", from: null, false_belief: "Not supported by his narration: he had thought her of no account, and did not laugh at her", evidence: ["COTE:Y1V07.5:spine12:para0284", "COTE:Y1V07.5:spine12:para0298 to COTE:Y1V07.5:spine12:para0300", "COTE:Y1V07.5:spine12:para0368"], span: {valid_from: "Y1V07.5", valid_until: null, closed_by: null, evidence_through: "Y1V07.5"}}
- {id: K03, proposition: "Ryūen meant to take the whole class to the top", state: "infers from the plans on his phone; he denies it", route: "reads his phone", from: "Ryūen's notes", false_belief: UNKNOWN, evidence: ["COTE:Y1V07:spine41:para0048 to COTE:Y1V07:spine41:para0086"], span: {valid_from: "Y1V07", valid_until: null, closed_by: null, evidence_through: "Y1V07"}}
- {id: K04, proposition: "The token exam was arranged so that she drew attention from the real target", state: "did not know during it; knows the day after", route: "events and explanation", from: "Ayanokōji's side", false_belief: "expected her own expulsion until the count", evidence: ["COTE:Y3V04:spine19:para0135 to COTE:Y3V04:spine19:para0191", "COTE:Y3V04:spine20:para0057 to COTE:Y3V04:spine20:para0069", "COTE:Y3V05:spine12:para0497 to COTE:Y3V05:spine12:para0521"], span: {valid_from: "Y3V04", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
relationships:
- id: D01
  toward: COTE_CHAR_RYUEN_KAKERU
  trust: "In his capacity, not his care for her"
  leverage_and_dependence: "Needs him as the class's chance; he values her because she does not flatter"
  disclosure: "Contradiction in full; feeling only by accident, with her back turned"
  refusal_capacity: "Broken by force in Year 1; verbal and effective by Year 3"
  modifies: ["R02", "R04"]
  span: {valid_from: "Y1V03", valid_until: null, closed_by: null, evidence_through: "Y3V01"}
  evidence: ["COTE:Y1V03:spine37:para0200 to COTE:Y1V03:spine37:para0213", "COTE:Y1V07:spine36:para0132 to COTE:Y1V07:spine36:para0148", "COTE:Y1V07:spine41:para0021 to COTE:Y1V07:spine41:para0086", "COTE:Y1V10:spine17:para0113 to COTE:Y1V10:spine17:para0171", "COTE:Y2V05:spine15:para0207", "COTE:Y3V01:spine16:para0715 to COTE:Y3V01:spine16:para0720"]
- id: D02
  toward: COTE_CHAR_HORIKITA_SUZUNE
  trust: "High in her strength and fairness"
  leverage_and_dependence: "Needs her as measure; from Y2V10 eats her cooking"
  disclosure: "Denied in words, plain in conduct"
  refusal_capacity: "Protests, then usually joins if there is a contest in it"
  modifies: ["R01: food is accepted as free", "R03", "R04"]
  span: {valid_from: "Y2V02", valid_until: null, closed_by: null, evidence_through: "Y3V02"}
  evidence: ["COTE:Y2V02:spine15:para0376 to COTE:Y2V02:spine15:para0377", "COTE:Y2V04:spine18:para0841 to COTE:Y2V04:spine18:para0862", "COTE:Y2V10:spine11:para0176 to COTE:Y2V10:spine11:para0184", "COTE:Y3V01:spine19:para0042 to COTE:Y3V01:spine19:para0077", "COTE:Y3V02:spine14:para0493 to COTE:Y3V02:spine14:para0505"]
- id: D03
  toward: COTE_CHAR_AYANOKOJI_KIYOTAKA
  trust: "In his superiority; none in his benevolence"
  leverage_and_dependence: "He has twice arranged her survival or supply (Y2V04, Y3V04); she resents it"
  disclosure: "Said more to him about herself in Y1V04.5 than to anyone since: talking to people makes her tense, tension makes her sharp, she dislikes this and did not choose it; then broke off, annoyed at having said it"
  refusal_capacity: "Refuses thanks; obeys practical instruction when useful"
  modifies: ["R01 at its strictest"]
  span: {valid_from: "Y1V04.5", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
  evidence: ["COTE:Y1V04.5:spine14:para0030 to COTE:Y1V04.5:spine14:para0045", "COTE:Y2V04:spine15:para0188 to COTE:Y2V04:spine15:para0277", "COTE:Y2V11:spine19:para0140", "COTE:Y3V04:spine19:para0172 to COTE:Y3V04:spine19:para0191", "COTE:Y3V05:spine12:para0521", "COTE:Y1V04.5:spine14:para0030", "COTE:Y1V04.5:spine14:para0034", "COTE:Y1V04.5:spine14:para0037", "COTE:Y1V04.5:spine14:para0041", "COTE:Y1V04.5:spine14:para0045", "COTE:Y1V04.5:spine14:para0046"]
- id: D04
  toward: COTE_CHAR_KUSHIDA_KIKYO
  trust: "Prefers her undisguised selfishness"
  leverage_and_dependence: "From Y2V10: fellow regular at Horikita's; from Y3V04: owes her survival partly to her"
  disclosure: "Insult as candour"
  refusal_capacity: "Full"
  modifies: ["R04", "R06"]
  span: {valid_from: "Y2V06", valid_until: null, closed_by: null, evidence_through: "Y3V04"}
  evidence: ["COTE:Y2V06:spine14:para0350", "COTE:Y2V10:spine11:para0240 to COTE:Y2V10:spine11:para0242", "COTE:Y3V04:spine17:para0193 to COTE:Y3V04:spine17:para0220", "COTE:Y3V04:spine18:para0027 to COTE:Y3V04:spine18:para0075", "COTE:Y3V04:spine19:para0313 to COTE:Y3V04:spine19:para0323"]
- id: D05
  toward: COTE_CHAR_ISHIZAKI_DAICHI
  trust: "Easy, unceremonious"
  leverage_and_dependence: "Goes along with his appeals for Ryūen's sake"
  disclosure: "Told him that her feeling about Ryūen was the same as his"
  refusal_capacity: "Full; backed by kicks"
  modifies: ["R02"]
  span: {valid_from: "Y1V07.5", valid_until: null, closed_by: null, evidence_through: "Y3V01"}
  evidence: ["COTE:Y1V07.5:spine12:para0457 to COTE:Y1V07.5:spine12:para0464", "COTE:Y1V10:spine17:para0080 to COTE:Y1V10:spine17:para0103", "COTE:Y3V01:spine18:para0566 to COTE:Y3V01:spine18:para0568"]
- id: D06
  toward: COTE_CHAR_SHIINA_HIYORI
  trust: "Disarmed by her evident pleasure in company"
  leverage_and_dependence: "None shown"
  disclosure: "Low"
  refusal_capacity: "Weak: sits back down"
  modifies: ["R01: suspicion lapses"]
  span: {valid_from: "Y1V11", valid_until: null, closed_by: null, evidence_through: "Y1V11"}
  evidence: ["COTE:Y1V11:spine19:para0202 to COTE:Y1V11:spine19:para0213"]
ordinary_life:
- id: P01
  item: "Seeing every film the school shows, alone"
  category: EXPLICIT_PREFERENCE
  audience_and_constraint: "Stated to Ayanokōji; acted on in Year 2"
  occurrences: ["Y1V07.5", "Y2V12.5"]
  evidence: ["COTE:Y1V07.5:spine12:para0402 to COTE:Y1V07.5:spine12:para0406", "COTE:Y2V12.5:spine16:para0145 to COTE:Y2V12.5:spine16:para0161"]
  span: {valid_from: "Y1V07.5", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}
- id: P02
  item: "Fortune-telling, without full belief"
  category: EXPLICIT_PREFERENCE
  audience_and_constraint: "Needs a partner for the pair stall"
  occurrences: ["Y1V04.5"]
  evidence: ["COTE:Y1V04.5:spine14:para0012 to COTE:Y1V04.5:spine14:para0045", "COTE:Y1V04.5:spine14:para0122 to COTE:Y1V04.5:spine14:para0132"]
  span: {valid_from: "Y1V04.5", valid_until: null, closed_by: null, evidence_through: "Y1V04.5"}
- id: P03
  item: "Dinner at Horikita's"
  category: REPEATED_VOLUNTARY_CHOICE
  audience_and_constraint: "Explained as saving money"
  occurrences: ["Y2V10", "Y3V01, turned away", "Y3V02"]
  evidence: ["COTE:Y2V10:spine11:para0176 to COTE:Y2V10:spine11:para0190", "COTE:Y3V01:spine16:para0750 to COTE:Y3V01:spine16:para0755", "COTE:Y3V02:spine14:para0493 to COTE:Y3V02:spine14:para0505", "COTE:Y3V02:spine14:para0771 to COTE:Y3V02:spine14:para0774"]
  span: {valid_from: "Y2V10", valid_until: null, closed_by: null, evidence_through: "Y3V02"}
- id: P04
  item: "Handing out flyers in Japanese dress at the festival"
  category: IMPOSED_CONDUCT
  audience_and_constraint: "Lost bet; done with resentment"
  occurrences: ["Y2V07"]
  evidence: ["COTE:Y2V07:spine15:para0296 to COTE:Y2V07:spine15:para0315"]
  span: {valid_from: "Y2V07", valid_until: null, closed_by: null, evidence_through: "Y2V07"}
- id: P05
  item: "Strawberries, named after swallowing another word"
  category: UNKNOWN
  audience_and_constraint: "Asked what she likes; the first answer was suppressed"
  occurrences: ["Y2V06"]
  evidence: ["COTE:Y2V06:spine14:para0220 to COTE:Y2V06:spine14:para0225"]
  span: {valid_from: "Y2V06", valid_until: null, closed_by: null, evidence_through: "Y2V06"}
- id: P06
  item: "Karaoke"
  category: SITUATIONAL_CHOICE
  audience_and_constraint: "Kept there by Hiyori's pleasure; then sings ten songs"
  occurrences: ["Y1V11"]
  evidence: ["COTE:Y1V11:spine19:para0202 to COTE:Y1V11:spine19:para0213"]
  span: {valid_from: "Y1V11", valid_until: null, closed_by: null, evidence_through: "Y1V11"}
written_speech:
- id: V01
  recipient_or_mode: "Peers and Ryūen"
  self_reference: "私 (あたし in the Y1V04.5 summer volume)"
  address: "あんた; bare surnames"
  register: "Curt colloquial; わけ, っての, でしょ, し; insult as humour"
  under_stress: "Hurt shortens her to あ、そ or っそ; rage turns to bare imperatives"
  would_be_wrong: ["さん or polite verbs with peers", "unprompted thanks", "tearful confession", "long abstract argument"]
  written_voice: B
  voice_permission: VOICE_REALIZATION_BOUNDED
  evidence: ["COTE:Y1V04.5:spine14:para0030 to COTE:Y1V04.5:spine14:para0045", "COTE:Y2V05:spine15:para0194 to COTE:Y2V05:spine15:para0231", "COTE:Y3V01:spine16:para0715 to COTE:Y3V01:spine16:para0755", "COTE:Y3V04:spine19:para0172 to COTE:Y3V04:spine19:para0191"]
  span: {valid_from: "Y1V04.5", valid_until: null, closed_by: null, evidence_through: "Y3V04"}
- id: V02
  recipient_or_mode: "All her speech in Y1V03, under cover and to Ryūen alike"
  self_reference: "私"
  address: "おまえ"
  register: "More mannish: だ, だろ"
  under_stress: "Checks the listener's eyes"
  would_be_wrong: ["using this register after Y1V03 as her default"]
  written_voice: C
  voice_permission: VOICE_REGISTER_ONLY
  evidence: ["COTE:Y1V03:spine19:para0223 to COTE:Y1V03:spine19:para0259", "COTE:Y1V03:spine33:para0421 to COTE:Y1V03:spine33:para0434"]
  span: {valid_from: "Y1V03", valid_until: "Y1V03", closed_by: "Y1V04", evidence_through: "Y1V03"}
- id: V03
  recipient_or_mode: "Interior narration"
  self_reference: "私"
  address: "Surnames"
  register: "Quieter, exact, hard on herself"
  under_stress: "Asks herself a question and answers no"
  would_be_wrong: ["bravado carried over from speech", "self-pity at length"]
  written_voice: C
  voice_permission: VOICE_PARAPHRASE_ONLY
  evidence: ["COTE:Y1V03:spine37:para0187 to COTE:Y1V03:spine37:para0215", "COTE:Y1V10:spine17:para0080 to COTE:Y1V10:spine17:para0103", "COTE:Y3V04:spine17:para0231 to COTE:Y3V04:spine17:para0245"]
  span: {valid_from: "Y1V03", valid_until: null, closed_by: null, evidence_through: "Y3V04"}
abilities:
- {id: A01, capacity: "Unarmed fighting", demonstrated: true, limits: "Loses to Ayanokōji (Y1V07) and, with Horikita, to Amasawa (Y2V04); about level with Horikita", willingness: "Eager", evidence: ["COTE:Y1V03:spine37:para0135 to COTE:Y1V03:spine37:para0191", "COTE:Y2V04:spine18:para0841 to COTE:Y2V04:spine18:para0856", "COTE:Y2V11:spine20:para0097 to COTE:Y2V11:spine20:para0103"], span: {valid_from: "Y1V03", valid_until: null, closed_by: null, evidence_through: "Y2V11"}}
- {id: A02, capacity: "Reading rules and costs quickly", demonstrated: true, limits: "Offers it as complaint, so it is easily ignored", willingness: "Speaks when asked or annoyed", evidence: ["COTE:Y1V07:spine28:para0122 to COTE:Y1V07:spine28:para0133", "COTE:Y3V01:spine16:para0715 to COTE:Y3V01:spine16:para0720", "COTE:Y3V03:spine21:para0154", "COTE:Y3V03:spine21:para0281", "COTE:Y3V04:spine13:para0018 to COTE:Y3V04:spine13:para0019"], span: {valid_from: "Y1V07", valid_until: null, closed_by: null, evidence_through: "Y3V04"}}
- {id: A03, capacity: "Schoolwork", demonstrated: true, limits: "Poor by Year 3, near Ishizaki's level", willingness: "Low", evidence: ["COTE:Y3V01:spine18:para0197"], span: {valid_from: "Y2V01", valid_until: null, closed_by: null, evidence_through: "Y3V01"}}
- {id: A04, capacity: "Acting a part", demonstrated: true, limits: "Holds a cover story; fails at staged illness", willingness: "For a mission or a bet", evidence: ["COTE:Y1V03:spine19:para0223 to COTE:Y1V03:spine19:para0259", "COTE:Y1V03:spine33:para0413 to COTE:Y1V03:spine33:para0434", "COTE:Y2V06:spine14:para0292 to COTE:Y2V06:spine14:para0347"], span: {valid_from: "Y1V03", valid_until: null, closed_by: null, evidence_through: "Y2V06"}}
- {id: A05, capacity: "Teamwork", demonstrated: true, limits: "Needs a direct partner and a strong enemy; will not recruit a team", willingness: "Under protest", evidence: ["COTE:Y2V06:spine16:para0360", "COTE:Y2V06:spine16:para0521 to COTE:Y2V06:spine16:para0525", "COTE:Y2V04:spine18:para0856 to COTE:Y2V04:spine18:para0862", "COTE:Y1V04:spine17:para0106", "COTE:Y1V04:spine17:para0110", "COTE:Y1V04:spine17:para0111"], span: {valid_from: "Y2V04", valid_until: null, closed_by: null, evidence_through: "Y2V06"}}
stress:
- {load: "Horikita calls her the weaker", observed_change: "Closes in and demands a rematch on the spot", recovery: "Stops short of the blow when a sanction is certain or Ryūen is present; the score stays open", singular: true, evidence: ["COTE:Y1V04:spine17:para0104 to COTE:Y1V04:spine17:para0112"], span: {valid_from: "Y1V04", valid_until: null, closed_by: null, evidence_through: "Y1V04"}}
- {load: "Ryūen crosses what she thought was the bargain", observed_change: "Steps up to his face, speaks her reason, is slapped and falls silent", recovery: "Vigil next morning", singular: false, evidence: ["COTE:Y1V07:spine36:para0132 to COTE:Y1V07:spine36:para0148", "COTE:Y1V07:spine41:para0021 to COTE:Y1V07:spine41:para0086"], span: {valid_from: "Y1V07", valid_until: null, closed_by: null, evidence_through: "Y1V07"}}
- {load: "Learns that nobody will vouch for her", observed_change: "Begins to give up, stops herself", recovery: "Declares a standing veto within the same exchange", singular: false, evidence: ["COTE:Y2V05:spine15:para0218 to COTE:Y2V05:spine15:para0231"], span: {valid_from: "Y2V05", valid_until: null, closed_by: null, evidence_through: "Y2V05"}}
- {load: "She takes a third party for a liar or a danger", observed_change: "Uses her hands before there is proof: kicks at Hashimoto and at the peacemaker Miyake over the rumours; pins Yagami, who has touched nobody, says aloud what Horikita told her in confidence and will not let go when Horikita asks", recovery: "Stops when Hiyori argues against it or the council president walks in; no apology shown", singular: false, evidence: ["COTE:Y1V09:spine16:para0634 to COTE:Y1V09:spine16:para0643", "COTE:Y1V09:spine16:para0677", "COTE:Y1V09:spine16:para0708", "COTE:Y1V09:spine16:para0744 to COTE:Y1V09:spine16:para0752", "COTE:Y2V07:spine17:para0116 to COTE:Y2V07:spine17:para0130", "COTE:Y2V07:spine17:para0163 to COTE:Y2V07:spine17:para0190"], span: {valid_from: "Y1V09", valid_until: null, closed_by: null, evidence_through: "Y2V07"}}
- {load: "Near-certain expulsion", observed_change: "Night walk, anger at herself, sense of slow poison", recovery: "Laughter after soaking Kushida; lighter step, unchanged resignation", singular: false, evidence: ["COTE:Y3V04:spine17:para0231 to COTE:Y3V04:spine17:para0245", "COTE:Y3V04:spine18:para0027 to COTE:Y3V04:spine18:para0089"], span: {valid_from: "Y3V04", valid_until: null, closed_by: null, evidence_through: "Y3V04"}}
negative_constraints:
- {id: N01, unlikely: "Thanks Ayanokōji for real help", basis: REFUSAL, scope: "After Y1V07; one thanks inside her Y1V03 cover", evidence: ["COTE:Y2V04:spine15:para0237", "COTE:Y2V11:spine19:para0140", "COTE:Y3V05:spine12:para0497 to COTE:Y3V05:spine12:para0521"], span: {valid_from: "Y1V07", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {id: N02, unlikely: "Begs classmates to spare her", basis: REFUSAL, scope: "Two expulsion threats", evidence: ["COTE:Y2V05:spine15:para0194 to COTE:Y2V05:spine15:para0231", "COTE:Y3V04:spine19:para0135 to COTE:Y3V04:spine19:para0191"], span: {valid_from: "Y2V05", valid_until: null, closed_by: null, evidence_through: "Y3V04"}}
- {id: N03, unlikely: "Uses the word friend for Horikita", basis: REPEATED_CHOICE_AGAINST, scope: "When others tease", evidence: ["COTE:Y2V10:spine11:para0240 to COTE:Y2V10:spine11:para0242", "COTE:Y3V01:spine16:para0755"], span: {valid_from: "Y2V10", valid_until: null, closed_by: null, evidence_through: "Y3V01"}}
- {id: N04, unlikely: "Breaks a lost bet", basis: REPEATED_CHOICE_AGAINST, scope: "Contests she agreed to", evidence: ["COTE:Y2V07:spine15:para0296 to COTE:Y2V07:spine15:para0315"], span: {valid_from: "Y2V07", valid_until: null, closed_by: null, evidence_through: "Y2V07"}}
counterexamples:
- {id: X01, against: R02, conduct: "Holds Karuizawa after saying she will not take part", resolution: "Force, taunt and habit of service in Year 1, and her own wish to see X unmasked; the refusal was real and too weak, and she does nothing to stop the assault", evidence: ["COTE:Y1V07:spine28:para0302 to COTE:Y1V07:spine28:para0318", "COTE:Y1V07:spine30:para0068 to COTE:Y1V07:spine30:para0069", "COTE:Y1V07:spine30:para0114 to COTE:Y1V07:spine30:para0118"], span: {valid_from: "Y1V07", valid_until: null, closed_by: null, evidence_through: "Y1V07"}}
- {id: X02, against: R06, conduct: "Has Manabe expelled out of dislike", resolution: "R06 concerns watching humiliation, not fairness in choosing a victim", evidence: ["COTE:Y1V10:spine18:para0705 to COTE:Y1V10:spine18:para0712"], span: {valid_from: "Y1V10", valid_until: null, closed_by: null, evidence_through: "Y1V10"}}
- {id: X03, against: R05, conduct: "Bargains hard for tokens early in the exam", resolution: "While a fair share is still owed she claims it; resignation comes later", evidence: ["COTE:Y3V04:spine13:para0329 to COTE:Y3V04:spine13:para0341", "COTE:Y3V04:spine14:para0117 to COTE:Y3V04:spine14:para0132"], span: {valid_from: "Y3V04", valid_until: null, closed_by: null, evidence_through: "Y3V04"}}
- {id: X04, against: R01, conduct: "Believes the tokens Kushida gives her are a joke and keeps them", resolution: "The gift was wrapped as mockery, the one form she accepts", evidence: ["COTE:Y3V04:spine19:para0313 to COTE:Y3V04:spine19:para0323"], span: {valid_from: "Y3V04", valid_until: null, closed_by: null, evidence_through: "Y3V04"}}
scenario_permissions:
- {domain: "canonical encounter", permission: CONTEXT_ANCHORED, voice_permission: VOICE_REALIZATION_BOUNDED, reason: "Dense scenes with Horikita, Ryūen, Ayanokōji, Kushida and Ishizaki; fix the volume, since attachment and resignation differ", span: {valid_from: "Y1V03", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {domain: "ordinary social", permission: PORTABLE_BOUNDED, voice_permission: VOICE_REALIZATION_BOUNDED, reason: "Meals, films, outings and offers of help are well shown", span: {valid_from: "Y1V04.5", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {domain: "high-stakes strategy", permission: CONTEXT_ANCHORED, voice_permission: VOICE_REGISTER_ONLY, reason: "Supports criticism, a mission or a fight, not authorship of a plan", span: {valid_from: "Y1V03", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {domain: "intimate or romantic", permission: ABSTAIN_CHARACTER_SPECIFIC, voice_permission: VOICE_ABSTAIN, reason: "Only a crude refusal of two names is shown; no sexual scenarios", span: {valid_from: "Y1V03", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {domain: "cross-setting transfer", permission: STRUCTURAL_ONLY, voice_permission: VOICE_PARAPHRASE_ONLY, reason: "Suspicion of favours and the wish for a fair verdict could travel; points, bets and class politics could not", span: {valid_from: "Y1V03", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
abstention:
- {question: "What is the one regret she would leave behind?", missing_evidence: "The sentence is left open", gate: null, would_resolve: "Interior narration or a statement naming it", evidence: ["COTE:Y3V04:spine18:para0086 to COTE:Y3V04:spine18:para0089"], span: {valid_from: "Y3V04", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {question: "What does she feel about what was done to Karuizawa?", missing_evidence: "Disgust on the day; later only avoidance in a cinema", gate: null, would_resolve: "Any exchange between the two about the roof", evidence: ["COTE:Y1V07:spine30:para0114 to COTE:Y1V07:spine30:para0118", "COTE:Y2V12.5:spine16:para0153 to COTE:Y2V12.5:spine16:para0166"], span: {valid_from: "Y1V07", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {question: "What is her family like?", missing_evidence: "Never mentioned", gate: null, would_resolve: "Any disclosure", evidence: ["COTE:Y2V04.5:spine14:para0859"], span: {valid_from: "Y1V03", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {question: "Would she stop a humiliation if Ryūen ordered it now?", missing_evidence: "The Year 3 case involved another class", gate: null, would_resolve: "A comparable order in Year 3", evidence: ["COTE:Y3V04:spine17:para0193 to COTE:Y3V04:spine17:para0220"], span: {valid_from: "Y3V04", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {question: "Will she keep fighting to stay at the school after Y3V05?", missing_evidence: "Only a start of fright is shown", gate: null, would_resolve: "Her next real threat", evidence: ["COTE:Y3V05:spine12:para0543 to COTE:Y3V05:spine12:para0544"], span: {valid_from: "Y3V05", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
```

Use notes. Set the volume and the relationship first. An Ibuki from the first winter gives way when seized; one from Year 3 interferes unasked. Never resolve a scene by having her say what she feels: let the pretext stand, and let someone else guess.
