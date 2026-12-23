---
title: "Hashimoto Masayoshi: reconstruction model through Year 3 Volume 5"
series: "Classroom of the Elite / ようこそ実力至上主義の教室へ"
artifact_type: character_reconstruction_model
status: active_provisional
authority_state: accepted_at_boundary_Y3V05
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
character_id: COTE_CHAR_HASHIMOTO_MASAYOSHI
source_boundary: Y3V05
model_version: '1.0'
basis_commit: 7e748fb0688baec7d2b4a1b2f84ee46babbae1cb
calibration: NOT_CALIBRATED_BEYOND_Y2SL
validation_status: "Reviewed against the source by a non-author; sealed probe results and limits in COTE_CHARACTER_VALIDATION_RECORD.md"
do_not_use_as_literary_evidence: true
created_at: '2026-12-22'
---

# Hashimoto Masayoshi: operational model

Hashimoto Masayoshi is the go-between of the class first ruled by Sakayanagi Arisu and, from Year 3, led by Ayanokōji Kiyotaka. The main selector is whether he still holds an exit. With an exit (`@Y1`, `@Y2`) disappointment leads to hedging and secret action. Without one (`@Y3V04`, `@Y3V05`) it leads to open questioning of the leader. His skill as a host runs through all periods and must not be modelled as a cover for the hedging.

```yaml
identity:
  character_id: COTE_CHAR_HASHIMOTO_MASAYOSHI
  names: {ja: "橋本正義", romanized: "Hashimoto Masayoshi", aliases: ["橋本", "橋本くん", "まさよし"]}
  registry_entity_id: null
  monograph: "../../05 Character Monographs/COTE_CHAR_MONOGRAPH_HASHIMOTO_MASAYOSHI_THROUGH_Y3V05.md"
source_boundary:
  admitted_through: Y3V05
  excluded: ["Y1FF and Y2SL guidebooks: not in the text set and not used"]
  inspection_lanes: [TEXT]
  interior_access: "First person in Y2V10 spines 10 and 15; close third person in Y1V09 spine 16, Y2V10 spine 17, Y2V12 spine 20 and Y3V03 spine 20; otherwise Ayanokōji's narration"
  analyst_exposure: "Text searched by name through Y3V05; main scenes read"
envelope:
  behavioral_breadth: robust
  temporal_continuity: robust
  relationship_coverage: diverse
  motive_access: direct
  ordinary_life: present
  stress: robust
  written_voice: B
  negative_constraints: strong
states:
- id: S-Y1
  selector: "@Y1"
  polity: "POLITY-SAKAYANAGI (Class A)"
  role: "Sakayanagi's messenger and scout; private contact of Ryūen and of a student near Ichinose"
  self_conception: "A man whose one talent is getting along in the world"
  dominant_tensions: ["Service to the present leader against readiness to sell her", "Ease with people against coldness he feels in himself"]
  changes_from_prior: []
  span: {valid_from: "Y1V05", valid_until: "Y1V11.5", closed_by: "Y2V01", evidence_through: "Y1V11.5"}
- id: S-Y2
  selector: "@Y2"
  polity: "POLITY-SAKAYANAGI (Class A until the end of the year)"
  role: "Aide who from Y2V10 becomes the hidden, then suspected, traitor"
  self_conception: "One who trusts nobody and acts for himself alone; also one who is trying to make his class win"
  dominant_tensions: ["Wish to win with this class against conviction that its leader will not", "Liking for Kamuro against accepting an expulsion (Y2V10)"]
  changes_from_prior:
  - {what: "Decides Ayanokōji cannot be beaten and must be recruited", change_cause: KNOWLEDGE, evidence: ["COTE:Y2V10:spine17:para0399 to COTE:Y2V10:spine17:para0410"]}
  - {what: "Moves from hedging to an actual betrayal", change_cause: CONTEXT, evidence: ["COTE:Y2V10:spine17:para0389 to COTE:Y2V10:spine17:para0406"]}
  - {what: "Being chased and hiding at an earlier school becomes known", change_cause: REVEALED_NOT_NEW, evidence: ["COTE:Y2V12:spine20:para0133 to COTE:Y2V12:spine20:para0147"]}
  span: {valid_from: "Y2V01", valid_until: "Y2V12.5", closed_by: "Y3V01", evidence_through: "Y2V12.5"}
- id: S-Y3V04
  selector: "@Y3V04"
  polity: "POLITY-AYANOKOJI (class ranked C, provisionally D before the Volume 4 exam)"
  role: "Largest investor, self-appointed adviser, guard and messenger; distrusted by classmates"
  self_conception: "Betting everything on Ayanokōji; knows he is not trusted"
  dominant_tensions: ["Decision to believe against habit of checking", "Wish to help openly against the damage his reputation does"]
  changes_from_prior:
  - {what: "Pays away his transfer savings", change_cause: RESOURCE, evidence: ["COTE:Y3V01:spine14:para0187 to COTE:Y3V01:spine14:para0229"]}
  - {what: "Stops answering Kaneda", change_cause: RELATIONSHIP, evidence: ["COTE:Y3V02:spine16:para0386 to COTE:Y3V02:spine16:para0394"]}
  - {what: "States that he is not trusted and that he wants to help", change_cause: DEVELOPMENT, evidence: ["COTE:Y3V02:spine16:para0215 to COTE:Y3V02:spine16:para0227"]}
  span: {valid_from: "Y3V01", valid_until: "Y3V04", closed_by: "Y3V05", evidence_through: "Y3V04"}
- id: S-Y3V05
  selector: "@Y3V05"
  polity: "POLITY-AYANOKOJI"
  role: "Supporter with a live reservation about Shiina"
  self_conception: "Someone who has trouble swallowing the last decision and stays"
  dominant_tensions: ["Need for Ayanokōji to win against his choice of Shiina over the class"]
  changes_from_prior:
  - {what: "Disappointment is negotiated aloud, not acted on in secret", change_cause: RELATIONSHIP, evidence: ["COTE:Y3V05:spine12:para0416 to COTE:Y3V05:spine12:para0435"]}
  span: {valid_from: "Y3V05", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
history:
- {id: H01, event: "Plays football for a nationally competing school as a regular; feels outside; smokes secretly; quits", occurred: "before Y1", disclosed: "Y1V08, self-report", known_to_character: "knows", evidence: ["COTE:Y1V08:spine15:para0522 to COTE:Y1V08:spine15:para0534"], span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y1V08"}}
- {id: H02, event: "Is often chased by people who dislike him and hides in a dirty lavatory at an earlier school", occurred: "before Y1, date open", disclosed: "Y2V12, self-report", known_to_character: "knows", evidence: ["COTE:Y2V12:spine20:para0145"], span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y2V12"}}
- {id: H03, event: "Takes Ryūen's kick for Sakayanagi and says he fell", occurred: "Y1V07", disclosed: "Y1V07", known_to_character: "knows", evidence: ["COTE:Y1V07:spine26:para0197 to COTE:Y1V07:spine26:para0207"], span: {valid_from: "Y1V07", valid_until: null, closed_by: null, evidence_through: "Y1V07"}}
- {id: H04, event: "Leaks his class's information; Kamuro is expelled by lot", occurred: "Y2V10", disclosed: "Y2V10", known_to_character: "knows", evidence: ["COTE:Y2V10:spine17:para0308 to COTE:Y2V10:spine17:para0406"], span: {valid_from: "Y2V10", valid_until: null, closed_by: null, evidence_through: "Y2V10"}}
- {id: H05, event: "Maezono, whom he dates for information, is expelled for leaking to him", occurred: "Y2V12", disclosed: "Y2V12", known_to_character: "later response not shown", evidence: ["COTE:Y2V12:spine18:para0194 to COTE:Y2V12:spine18:para0229"], span: {valid_from: "Y2V12", valid_until: null, closed_by: null, evidence_through: "Y2V12"}}
- {id: H06, event: "Weeps before Sakayanagi without knowing why; she stops his last answer, declares that he is not the traitor and so gives up the match on purpose", occurred: "Y2V12", disclosed: "Y2V12", known_to_character: "knows the event and that she called it the message from Ayanokōji and nothing more; her full reason is not shown to reach him", evidence: ["COTE:Y2V12:spine20:para0163 to COTE:Y2V12:spine20:para0274"], span: {valid_from: "Y2V12", valid_until: null, closed_by: null, evidence_through: "Y2V12"}}
- {id: H08, event: "Sakayanagi leaves the school; before going she explains the message to Ryūen, not to him", occurred: "Y2V12.5", disclosed: "Y2V12.5", known_to_character: "the explanation is not shown to reach him", evidence: ["COTE:Y2V12.5:spine13:para0084 to COTE:Y2V12.5:spine13:para0096", "COTE:Y2V12.5:spine17:para0120 to COTE:Y2V12.5:spine17:para0130"], span: {valid_from: "Y2V12.5", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}}
- {id: H07, event: "Gives most of his savings to bring in Ayanokōji", occurred: "end of Y2", disclosed: "Y2V12.5, Y3V01", known_to_character: "knows", evidence: ["COTE:Y2V12.5:spine22:para0077", "COTE:Y3V01:spine14:para0187 to COTE:Y3V01:spine14:para0226"], span: {valid_from: "Y2V12.5", valid_until: null, closed_by: null, evidence_through: "Y3V01"}}
motives:
- id: M01
  motive: "Graduate from Class A"
  protected_interest: "Proof before those who betrayed or despised him"
  basis: SELF_REPORT
  yields_to: []
  span: {valid_from: "Y1V08", valid_until: null, closed_by: null, evidence_through: "Y2V12"}
  evidence: ["COTE:Y1V08:spine16:para0279 to COTE:Y1V08:spine16:para0282", "COTE:Y2V10:spine10:para0023 to COTE:Y2V10:spine10:para0026", "COTE:Y2V12:spine20:para0154"]
- id: M02
  motive: "Never be the one who is betrayed"
  protected_interest: "Not being caught without an exit"
  basis: SELF_REPORT
  yields_to: ["From Y3V01, the judgment that only Ayanokōji offers a real chance"]
  span: {valid_from: "Y1V09", valid_until: null, closed_by: null, evidence_through: "Y3V01"}
  evidence: ["COTE:Y2V10:spine10:para0002 to COTE:Y2V10:spine10:para0011", "COTE:Y1V09:spine16:para0005 to COTE:Y1V09:spine16:para0010", "COTE:Y3V01:spine14:para0187 to COTE:Y3V01:spine14:para0226"]
- id: M03
  motive: "Keep a group from falling apart or shutting somebody out"
  protected_interest: "A place where people, himself included, can stay"
  basis: ENACTED
  yields_to: ["M01 when an exam is decided by sacrifice"]
  span: {valid_from: "Y1V08", valid_until: null, closed_by: null, evidence_through: "Y3V03"}
  evidence: ["COTE:Y1V08:spine15:para0522 to COTE:Y1V08:spine15:para0545", "COTE:Y2V09.5:spine17:para0274", "COTE:Y2V11:spine13:para0288 to COTE:Y2V11:spine13:para0321", "COTE:Y3V03:spine16:para0373 to COTE:Y3V03:spine16:para0388"]
- id: M04
  motive: "Be believed by the one person he has chosen"
  protected_interest: "The bond with Ayanokōji"
  basis: INFERRED
  yields_to: ["M01 is not shown to be given up for it"]
  span: {valid_from: "Y3V01", valid_until: null, closed_by: null, evidence_through: "Y3V02"}
  evidence: ["COTE:Y3V01:spine14:para0234", "COTE:Y3V02:spine16:para0215 to COTE:Y3V02:spine16:para0227"]
rules:
- id: R01
  revises: null
  trigger: "A mixed or losing group turns silent, hostile or leaderless"
  appraisal: "Somebody has to start, and he can"
  competing_priorities: ["Own rest", "Gathering information"]
  winning_priority: "Keep people talking and the work moving"
  response_family: ["offers a small story about himself", "jokes, suggests a meal or game", "takes the dull task", "calms the angry party and learns the reason"]
  excludes: ["sulking apart", "a grave speech about unity", "public scolding"]
  counterconditions: ["He is himself the accused", "Talk is overtaken by a leader's decision"]
  alternatives: ["Collecting contacts and information", "Fear of being the one left out"]
  characteristic_error: "Assumes lightness will be welcome; the first Y3V03 attempt sounds half like provocation"
  relationship_scope: general
  mode: ORDINARY_DOMINANT
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y1V08 dormitory", "Y2V11 lunch and the angry senior", "Y3V03 tent"]
  evidence: ["COTE:Y1V08:spine15:para0522 to COTE:Y1V08:spine15:para0545", "COTE:Y2V11:spine13:para0288 to COTE:Y2V11:spine13:para0344", "COTE:Y2V11:spine14:para0286 to COTE:Y2V11:spine14:para0297", "COTE:Y3V03:spine16:para0373 to COTE:Y3V03:spine16:para0393"]
  counterevidence: ["COTE:Y2V11:spine16:para0592 to COTE:Y2V11:spine16:para0606"]
  disconfirmed_by: "A leaderless group he sits among idly, with no danger to himself"
  span: {valid_from: "Y1V08", valid_until: null, closed_by: null, evidence_through: "Y3V03"}
  tests: []
- id: R02
  revises: null
  trigger: "He thinks Class A may not hold under the present leader and he still has other options; refused advice turns the standing hedge into an actual leak"
  appraisal: "Year 1: solid for now, but it could sway with her whims, so keep a hand in every class; Year 2: the ship is sinking and nobody at the helm cares"
  competing_priorities: ["Loyalty to classmates", "Personal safety"]
  winning_priority: "Force the outcome or secure an exit"
  response_family: ["warns more than once", "sells or trades information", "takes a security against his own buyer", "hides the act behind helpfulness"]
  excludes: ["open resignation", "betrayal out of mere spite", "acting without protection for himself"]
  counterconditions: ["His exits are spent (Year 3)", "The leader takes up his proposal"]
  alternatives: ["A paid transfer contract inferred by Ayanokōji", "Resentment of Sakayanagi's contempt", "Knowledge of the wager (K02): one leader would be expelled, so he had to be on the winner's side; Ryūen had promised to take him and Ayanokōji (COTE:Y2V11:spine20:para0133 to COTE:Y2V11:spine20:para0184)", "Standing insurance with no refusal behind it, as in the Y1V08 offer"]
  characteristic_error: "Tells nobody whose correction would help; counts classmates' loss as acceptable"
  relationship_scope: [COTE_CHAR_SAKAYANAGI_ARISU, COTE_CHAR_RYUEN_KAKERU]
  mode: STRATEGIC_DOMINANT
  support_class: STRONG_GENERALIZATION
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y1V08 offer to Ryūen, hedge only", "Y1V11.5 lavatory meeting that links Ryūen and Kanzaki, hedge only", "Y2V09 advice refused at lunch, then exchange with Kaneda", "Y2V10 advice refused by telephone, then the leak"]
  evidence: ["COTE:Y1V08:spine16:para0277 to COTE:Y1V08:spine16:para0289", "COTE:Y1V11.5:spine14:para0702 to COTE:Y1V11.5:spine14:para0706", "COTE:Y1V11.5:spine14:para0743 to COTE:Y1V11.5:spine14:para0757", "COTE:Y2V09:spine16:para0205 to COTE:Y2V09:spine16:para0222", "COTE:Y2V10:spine15:para0453 to COTE:Y2V10:spine15:para0477", "COTE:Y2V10:spine17:para0342 to COTE:Y2V10:spine17:para0410"]
  counterevidence: []
  disconfirmed_by: "A safe exit offered in Year 2 and refused for the class's sake"
  span: {valid_from: "Y1V08", valid_until: "Y2V12.5", closed_by: "Y3V01", evidence_through: "Y2V12.5"}
  tests: []
- id: R03
  revises: R02
  trigger: "Ayanokōji does something that seems to put the class second"
  appraisal: "My whole stake is at risk, but he is the only way"
  competing_priorities: ["M01", "M04"]
  winning_priority: "Stay, and obtain a clearer assurance"
  response_family: ["raises it to his face, often apart", "names the person or risk concerned", "asks whether he may trust him", "restates the answer as a narrower commitment", "lets the matter rest"]
  excludes: ["leading a revolt", "secret dealings with Ryūen", "letting the matter pass with no question at all"]
  counterconditions: ["A second loss of the same kind", "A credible exit appears"]
  alternatives: ["No other option", "Guarding an investment"]
  characteristic_error: "Accepts a verbal yes that Ayanokōji does not mean"
  relationship_scope: [COTE_CHAR_AYANOKOJI_KIYOTAKA]
  mode: MIXED
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y3V02 warning about Shiina", "Y3V03 doubt about the alliance", "Y3V04 question after the rescue", "Y3V05 pool"]
  evidence: ["COTE:Y3V02:spine17:para0387 to COTE:Y3V02:spine17:para0457", "COTE:Y3V03:spine18:para0031 to COTE:Y3V03:spine18:para0039", "COTE:Y3V04:spine20:para0014 to COTE:Y3V04:spine20:para0022", "COTE:Y3V05:spine12:para0416 to COTE:Y3V05:spine12:para0435"]
  counterevidence: []
  disconfirmed_by: "Hidden contact with another class, or silence after a loss he resents"
  span: {valid_from: "Y3V02", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
  tests: []
- id: R04
  revises: null
  trigger: "Someone offers trust, mercy or alliance without a guarantee"
  appraisal: "It will be broken; I am being softened up"
  competing_priorities: ["Wish to believe"]
  winning_priority: "Look for the guarantee"
  response_family: ["asks what secures it", "imagines the moment of betrayal aloud", "concedes a likely good faith and keeps the reservation"]
  excludes: ["simple gratitude", "taking the offer at its word", "contempt for the person offering"]
  counterconditions: ["The offer passes through Ayanokōji and he has decided"]
  alternatives: ["Sound strategic caution"]
  characteristic_error: "Treats motives other than gain as unintelligible"
  relationship_scope: general
  mode: MIXED
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y2V12 Sakayanagi's offer", "Y3V01 Ichinose's alliance"]
  evidence: ["COTE:Y2V12:spine20:para0166 to COTE:Y2V12:spine20:para0179", "COTE:Y3V01:spine14:para0356 to COTE:Y3V01:spine14:para0379"]
  counterevidence: ["COTE:Y3V01:spine14:para0225 to COTE:Y3V01:spine14:para0229"]
  disconfirmed_by: "Prompt, unqualified acceptance from a stranger"
  span: {valid_from: "Y2V12", valid_until: null, closed_by: null, evidence_through: "Y3V01"}
  tests: []
- id: R05
  revises: null
  trigger: "He is accused of treachery"
  appraisal: "Expected; manage it"
  competing_priorities: ["Being believed", "Safety"]
  winning_priority: "Keep the charge from becoming proof"
  response_family: ["theatrical injury", "argues that the obvious suspect would not do it", "offers to help find the culprit", "yields quickly once proof is shown"]
  excludes: ["real rage", "tearful protest meant seriously", "counter-accusing at random"]
  counterconditions: ["The speaker touches his childhood (Y2V12)", "The speaker is Ayanokōji in Year 3, when he is alarmed"]
  alternatives: ["Genuine indifference to reputation"]
  characteristic_error: "So fluent that later honesty is not believed"
  relationship_scope: general
  mode: MIXED
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y2V10 classroom", "Y2V11 lobby with Morishita", "Y3V01 joking suspicion from Ayanokōji"]
  evidence: ["COTE:Y2V10:spine17:para0308 to COTE:Y2V10:spine17:para0344", "COTE:Y2V11:spine12:para0324 to COTE:Y2V11:spine12:para0366", "COTE:Y3V01:spine14:para0230 to COTE:Y3V01:spine14:para0234"]
  counterevidence: ["COTE:Y2V12:spine20:para0148 to COTE:Y2V12:spine20:para0155"]
  disconfirmed_by: "An unguarded confession volunteered before evidence"
  span: {valid_from: "Y2V10", valid_until: null, closed_by: null, evidence_through: "Y3V01"}
  tests: []
- id: R06
  revises: null
  trigger: "Physical force threatens the person he serves"
  appraisal: "That is my place"
  competing_priorities: ["Own safety", "Avoiding a penalty"]
  winning_priority: "Put his body or voice between"
  response_family: ["steps in the way", "talks the aggressor down", "takes the hit and plays it down"]
  excludes: ["striking first", "boasting of it afterwards"]
  counterconditions: ["The leader waves him off"]
  alternatives: ["Protecting his investment", "Obeying a role under Sakayanagi"]
  characteristic_error: "Hesitates at the point where force would be needed and is pushed aside"
  relationship_scope: [COTE_CHAR_SAKAYANAGI_ARISU, COTE_CHAR_AYANOKOJI_KIYOTAKA]
  mode: ACUTE_STRESS
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y1V07 kick", "Y3V01 classroom", "Y3V03 unarmed walk"]
  evidence: ["COTE:Y1V07:spine26:para0197 to COTE:Y1V07:spine26:para0207", "COTE:Y3V01:spine18:para0437 to COTE:Y3V01:spine18:para0448", "COTE:Y3V03:spine18:para0043 to COTE:Y3V03:spine18:para0045"]
  counterevidence: []
  disconfirmed_by: "Leaving the person he serves exposed when he could step in"
  span: {valid_from: "Y1V07", valid_until: null, closed_by: null, evidence_through: "Y3V03"}
  tests: []
- id: R07
  revises: null
  trigger: "A person can yield information or a reaction and is outside his circle"
  appraisal: "A thread worth holding or pulling"
  competing_priorities: ["Decency toward them"]
  winning_priority: "The information"
  response_family: ["charm and quick intimacy", "keeps an unwanted admirer hopeful", "dates for access", "presses on a sore point", "once, corners a girl bodily against a wall with an unwanted proposal until she shoves him off (Y1V09)"]
  excludes: ["cruelty for its own sake", "admitting the use to the person used"]
  counterconditions: ["Strong refusal: he withdraws", "The person's anger would cost the class"]
  alternatives: ["Ordinary flirtation"]
  characteristic_error: "Underrates the damage: Maezono is expelled in Y2V12, Hirata nearly fires again in Y3V03"
  relationship_scope: general
  mode: STRATEGIC_DOMINANT
  support_class: STRONG_GENERALIZATION
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y1V09 Motodoi", "Y1V09 Karuizawa", "Y2V10 to Y2V12 Maezono", "Y3V03 Hirata"]
  evidence: ["COTE:Y1V09:spine16:para0023 to COTE:Y1V09:spine16:para0031", "COTE:Y1V09:spine16:para0207 to COTE:Y1V09:spine16:para0220", "COTE:Y2V10:spine15:para0445 to COTE:Y2V10:spine15:para0447", "COTE:Y3V03:spine20:para0355 to COTE:Y3V03:spine20:para0362"]
  counterevidence: ["COTE:Y1V08:spine15:para0188 to COTE:Y1V08:spine15:para0192"]
  disconfirmed_by: "Dropping a useful source out of concern for that person"
  span: {valid_from: "Y1V09", valid_until: null, closed_by: null, evidence_through: "Y3V03"}
  tests: []
knowledge:
- {id: K01, proposition: "Ayanokōji is stronger than Sakayanagi and Ryūen", state: "holds as conviction", route: "observation, Maezono's recording, Sakayanagi's angry reaction", from: "own inquiry", false_belief: false, evidence: ["COTE:Y2V10:spine17:para0408 to COTE:Y2V10:spine17:para0433"], span: {valid_from: "Y2V10", valid_until: null, closed_by: null, evidence_through: "Y2V10"}}
- {id: K02, proposition: "The loser between Sakayanagi and Ryūen will leave school", state: "knew for months (about half a year by Ayanokōji's reckoning) and told nobody until Y2V11", route: "Ryūen told him", from: "Ryūen Kakeru; told to the reader in Y2V11", false_belief: false, evidence: ["COTE:Y2V11:spine20:para0154 to COTE:Y2V11:spine20:para0160"], span: {valid_from: "Y2V05", valid_until: "Y2V12.5", closed_by: "Y3V01", evidence_through: "Y2V11"}}
- {id: K03, proposition: "He carried a hidden message from Ayanokōji to Sakayanagi", state: "told by Sakayanagi that it was a message; content not shown to reach him", route: "exam dialogue", from: "Sakayanagi Arisu", false_belief: false, evidence: ["COTE:Y2V12:spine20:para0106 to COTE:Y2V12:spine20:para0113", "COTE:Y2V12:spine20:para0273", "COTE:Y2V12:spine20:para0218"], span: {valid_from: "Y2V12", valid_until: null, closed_by: null, evidence_through: "Y2V12"}}
- {id: K04, proposition: "Sakayanagi left the final judgment of him to Ayanokōji", state: "not shown to know", route: "none", from: null, false_belief: false, evidence: ["COTE:Y2V12.5:spine17:para0122 to COTE:Y2V12.5:spine17:para0129"], span: {valid_from: "Y2V12.5", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}}
- {id: K05, proposition: "Ayanokōji let the island ambush succeed", state: "not shown to know", route: "none", from: null, false_belief: false, evidence: ["COTE:Y3V03:spine21:para0264 to COTE:Y3V03:spine21:para0271"], span: {valid_from: "Y3V03", valid_until: null, closed_by: null, evidence_through: "Y3V03"}}
- {id: K06, proposition: "Ayanokōji will not go further with Shiina", state: "accepted a verbal assurance in Y3V02; doubts it by Y3V04", route: "Ayanokōji's word", from: "Ayanokōji Kiyotaka", false_belief: true, evidence: ["COTE:Y3V02:spine17:para0456 to COTE:Y3V02:spine17:para0463", "COTE:Y3V04:spine20:para0016"], span: {valid_from: "Y3V02", valid_until: "Y3V03", closed_by: "Y3V04", evidence_through: "Y3V04"}}
relationships:
- id: D01
  toward: COTE_CHAR_AYANOKOJI_KIYOTAKA
  trust: "By Y2V11 great confidence in ability; from Y3V01 intentions still audited"
  leverage_and_dependence: "Fully dependent since the savings were spent in Y3V01; no leverage but usefulness"
  disclosure: "From Y3V01 doubts, hurt pride and even the regret about the money"
  refusal_capacity: "From Y3V02 objects freely, then follows"
  modifies: [R03, R05, R06]
  span: {valid_from: "Y1V09", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
  evidence: ["COTE:Y1V09:spine16:para0035", "COTE:Y2V11:spine13:para0647", "COTE:Y3V01:spine14:para0187 to COTE:Y3V01:spine14:para0234", "COTE:Y3V02:spine17:para0389 to COTE:Y3V02:spine17:para0457", "COTE:Y3V05:spine12:para0416 to COTE:Y3V05:spine12:para0435"]
- id: D02
  toward: COTE_CHAR_SAKAYANAGI_ARISU
  trust: "Confidence in her skill; from Y2V10 none in her aim or her mercy"
  leverage_and_dependence: "Subordinate with inside knowledge until Y2V12.5; at her mercy in Y2V12"
  disclosure: "Advice in plenty; his past only when cornered in Y2V12"
  refusal_capacity: "Rebels covertly in Y2V10, then to her face in Y2V12"
  modifies: [R02, R04]
  span: {valid_from: "Y1V07", valid_until: null, closed_by: null, evidence_through: "Y3V02"}
  evidence: ["COTE:Y1V07:spine26:para0197 to COTE:Y1V07:spine26:para0207", "COTE:Y2V10:spine15:para0459 to COTE:Y2V10:spine15:para0476", "COTE:Y2V10:spine17:para0389 to COTE:Y2V10:spine17:para0458", "COTE:Y2V12:spine20:para0133 to COTE:Y2V12:spine20:para0179", "COTE:Y3V02:spine15:para0050 to COTE:Y3V02:spine15:para0055"]
- id: D03
  toward: COTE_CHAR_KAMURO_MASUMI
  trust: "Values her bluntness; does not confide the betrayal"
  leverage_and_dependence: "Needs her access; she sets the terms"
  disclosure: "Partial"
  refusal_capacity: "Accepts her refusals with a joke"
  modifies: [R02]
  span: {valid_from: "Y2V09.5", valid_until: "Y2V10", closed_by: "Y2V10", evidence_through: "Y2V10"}
  evidence: ["COTE:Y2V09.5:spine14:para0330 to COTE:Y2V09.5:spine14:para0335", "COTE:Y2V09.5:spine14:para0470 to COTE:Y2V09.5:spine14:para0491", "COTE:Y2V10:spine17:para0297 to COTE:Y2V10:spine17:para0302"]
- id: D04
  toward: COTE_CHAR_RYUEN_KAKERU
  trust: "None without a security"
  leverage_and_dependence: "Supplier in Years 1 and 2; opponent in Year 3"
  disclosure: "Business only"
  refusal_capacity: "Bargains; in Y3V01 stands in his way"
  modifies: [R02, R06]
  span: {valid_from: "Y1V08", valid_until: null, closed_by: null, evidence_through: "Y3V01"}
  evidence: ["COTE:Y1V08:spine16:para0276 to COTE:Y1V08:spine16:para0291", "COTE:Y2V06:spine16:para0305 to COTE:Y2V06:spine16:para0306", "COTE:Y2V10:spine17:para0342 to COTE:Y2V10:spine17:para0354", "COTE:Y3V01:spine18:para0437 to COTE:Y3V01:spine18:para0448"]
- id: D05
  toward: COTE_CHAR_MORISHITA_AI
  trust: "Takes her words at a discount, her warnings half seriously"
  leverage_and_dependence: "None; she needles him at will"
  disclosure: "Incidental"
  refusal_capacity: "Complains and complies"
  modifies: [R05]
  span: {valid_from: "Y3V01", valid_until: null, closed_by: null, evidence_through: "Y3V01"}
  evidence: ["COTE:Y3V01:spine14:para0169", "COTE:Y3V01:spine14:para0495", "COTE:Y3V01:spine20:para0179 to COTE:Y3V01:spine20:para0207", "COTE:Y3V01:spine20:para0244 to COTE:Y3V01:spine20:para0248"]
- id: D06
  toward: COTE_CHAR_SHIINA_HIYORI
  trust: "No complaint against her as a person is shown"
  leverage_and_dependence: "From Y2V10 sees her as the weak point of Ayanokōji, his leader from Y3V01"
  disclosure: "None"
  refusal_capacity: UNKNOWN
  modifies: [R03]
  span: {valid_from: "Y2V09.5", valid_until: null, closed_by: null, evidence_through: "Y3V02"}
  evidence: ["COTE:Y2V09.5:spine17:para0276", "COTE:Y2V10:spine17:para0009 to COTE:Y2V10:spine17:para0014", "COTE:Y3V02:spine17:para0451 to COTE:Y3V02:spine17:para0453"]
- id: D07
  toward: COTE_CHAR_YAMAMURA_MIKI
  trust: "Friendly presumption; overlooks her"
  leverage_and_dependence: "She once shadowed him for Sakayanagi, as he learns in Y2V12"
  disclosure: "None"
  refusal_capacity: UNKNOWN
  modifies: []
  span: {valid_from: "Y2V11", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
  evidence: ["COTE:Y2V11:spine13:para0243 to COTE:Y2V11:spine13:para0249", "COTE:Y2V12:spine20:para0137", "COTE:Y3V02:spine16:para0199 to COTE:Y3V02:spine16:para0208", "COTE:Y3V05:spine12:para0330 to COTE:Y3V05:spine12:para0334"]
ordinary_life:
- {id: P01, item: "Cooks his own meals; good with a frying pan", category: REPEATED_VOLUNTARY_CHOICE, audience_and_constraint: "Shown on kitchen duty; habit is self-report", occurrences: ["Y1V08"], evidence: ["COTE:Y1V08:spine13:para0025 to COTE:Y1V08:spine13:para0028"], span: {valid_from: "Y1V08", valid_until: null, closed_by: null, evidence_through: "Y1V08"}}
- {id: P02, item: "Skips the tennis club", category: REPEATED_VOLUNTARY_CHOICE, audience_and_constraint: "Admitted to a clubmate", occurrences: ["Y1V09"], evidence: ["COTE:Y1V09:spine16:para0013 to COTE:Y1V09:spine16:para0026"], span: {valid_from: "Y1V09", valid_until: null, closed_by: null, evidence_through: "Y1V09"}}
- {id: P03, item: "Shuts himself in a lavatory cubicle to think when troubled", category: REPEATED_VOLUNTARY_CHOICE, audience_and_constraint: "Private; discovered by Yamamura's watching", occurrences: ["reported Y2V12"], evidence: ["COTE:Y2V12:spine20:para0133 to COTE:Y2V12:spine20:para0145"], span: {valid_from: "Y2V12", valid_until: null, closed_by: null, evidence_through: "Y2V12"}}
- {id: P04, item: "Football: says he did not much like it, regrets it at times", category: UNKNOWN, audience_and_constraint: "Told to a dark dormitory", occurrences: ["Y1V08"], evidence: ["COTE:Y1V08:spine15:para0531 to COTE:Y1V08:spine15:para0534"], span: {valid_from: "Y1V08", valid_until: null, closed_by: null, evidence_through: "Y1V08"}}
- {id: P05, item: "Tells funny stories to a group", category: REPEATED_VOLUNTARY_CHOICE, audience_and_constraint: "Also serves morale", occurrences: ["Y1V08", "Y3V03"], evidence: ["COTE:Y3V03:spine16:para0387 to COTE:Y3V03:spine16:para0408"], span: {valid_from: "Y1V08", valid_until: null, closed_by: null, evidence_through: "Y3V03"}}
- {id: P06, item: "Buying Morishita an expensive drink", category: ACCOMMODATION, audience_and_constraint: "Price of her silence; money is short", occurrences: ["Y3V02"], evidence: ["COTE:Y3V02:spine15:para0156 to COTE:Y3V02:spine15:para0162"], span: {valid_from: "Y3V02", valid_until: null, closed_by: null, evidence_through: "Y3V02"}}
written_speech:
- id: V01
  recipient_or_mode: "Classmates and peers"
  self_reference: "俺"
  address: "おまえ; surname; first names or くん/ちゃん when teasing; 姫さん for Sakayanagi in Y2 until the break, then 坂柳 and あんた (COTE:Y2V12:spine20:para0073 to COTE:Y2V12:spine20:para0076)"
  register: "Loose and sociable, with ぜ, だろ, って, かねえ; mock complaint"
  under_stress: "Jokes stop, dots precede the true answer"
  would_be_wrong: ["です・ます to a peer, except in a staged answer before witnesses (COTE:Y1V07:spine26:para0207)", "solemn vows", "gloating villainy", "unbroken self-analysis"]
  written_voice: B
  voice_permission: VOICE_REALIZATION_BOUNDED
  evidence: ["COTE:Y1V05:spine28:para0271 to COTE:Y1V05:spine28:para0289", "COTE:Y3V01:spine14:para0228 to COTE:Y3V01:spine14:para0234", "COTE:Y3V02:spine16:para0215 to COTE:Y3V02:spine16:para0227"]
  span: {valid_from: "Y1V05", valid_until: null, closed_by: null, evidence_through: "Y3V02"}
- id: V02
  recipient_or_mode: "Seniors and teachers"
  self_reference: UNKNOWN
  address: "先輩"
  register: "Light politeness, soothing"
  under_stress: UNKNOWN
  would_be_wrong: ["stiff honorifics"]
  written_voice: C
  voice_permission: VOICE_REGISTER_ONLY
  evidence: ["COTE:Y2V11:spine13:para0288", "COTE:Y2V11:spine14:para0286", "COTE:Y2V06:spine16:para0299"]
  span: {valid_from: "Y2V06", valid_until: null, closed_by: null, evidence_through: "Y2V11"}
- id: V03
  recipient_or_mode: "Interior"
  self_reference: "俺"
  address: "Surnames"
  register: "Dry maxims, bitterness, business terms"
  under_stress: "Short orders to himself to stay calm"
  would_be_wrong: ["the cheerful manner of his speech", "sentimental regret stated outright"]
  written_voice: B
  voice_permission: VOICE_REGISTER_ONLY
  evidence: ["COTE:Y1V09:spine16:para0002 to COTE:Y1V09:spine16:para0031", "COTE:Y2V10:spine10:para0002 to COTE:Y2V10:spine10:para0031", "COTE:Y2V10:spine15:para0446 to COTE:Y2V10:spine15:para0477"]
  span: {valid_from: "Y1V09", valid_until: null, closed_by: null, evidence_through: "Y2V10"}
abilities:
- {id: A01, capacity: "Connecting people, drawing out the shy, calming the angry", demonstrated: "Camps of Y1 and Y2, sports festival, island tent", limits: "By Y3V03 reputation closes doors in his own class", willingness: "High, unprompted", evidence: ["COTE:Y1V08:spine15:para0163 to COTE:Y1V08:spine15:para0170", "COTE:Y2V06:spine16:para0266 to COTE:Y2V06:spine16:para0302", "COTE:Y2V11:spine13:para0319 to COTE:Y2V11:spine13:para0321", "COTE:Y3V03:spine16:para0386 to COTE:Y3V03:spine16:para0388"], span: {valid_from: "Y1V08", valid_until: null, closed_by: null, evidence_through: "Y3V03"}}
- {id: A02, capacity: "Gathering and trading information", demonstrated: "Contacts in every class by Year 1", limits: "Seen through by Sakayanagi and Ayanokōji", willingness: "High; sources in Ryūen's class dropped from Y3", evidence: ["COTE:Y1V09:spine16:para0005 to COTE:Y1V09:spine16:para0010", "COTE:Y2V10:spine17:para0364 to COTE:Y2V10:spine17:para0375", "COTE:Y3V02:spine16:para0389"], span: {valid_from: "Y1V09", valid_until: null, closed_by: null, evidence_through: "Y3V02"}}
- {id: A03, capacity: "Lying under questioning", demonstrated: "Holds out until payment records are asked for", limits: "Weak against Sakayanagi; habit is known", willingness: "High in Y2; toward Ayanokōji in Y3 no lie is shown", evidence: ["COTE:Y2V10:spine17:para0310 to COTE:Y2V10:spine17:para0345", "COTE:Y2V12:spine13:para0592 to COTE:Y2V12:spine13:para0601"], span: {valid_from: "Y2V10", valid_until: null, closed_by: null, evidence_through: "Y2V12"}}
- {id: A04, capacity: "Strategic judgment", demonstrated: "Reads Sakayanagi's lack of zeal; argues the penalty exam soundly", limits: "Outclassed by top planners; panics into chains of suspicion", willingness: "Speaks up early", evidence: ["COTE:Y2V10:spine17:para0408 to COTE:Y2V10:spine17:para0437", "COTE:Y3V01:spine16:para0352 to COTE:Y3V01:spine16:para0366", "COTE:Y2V11:spine16:para0594 to COTE:Y2V11:spine16:para0609"], span: {valid_from: "Y2V10", valid_until: null, closed_by: null, evidence_through: "Y3V01"}}
stress:
- {load: "Fear of Sakayanagi's revenge at the camp", observed_change: "Keeps smiling while suspicions multiply", recovery: "Catches himself, breathes out, goes to the lavatory", singular: false, evidence: ["COTE:Y2V11:spine16:para0592 to COTE:Y2V11:spine16:para0612"], span: {valid_from: "Y2V11", valid_until: null, closed_by: null, evidence_through: "Y2V11"}}
- {load: "Being understood and offered a way back", observed_change: "Anger, then tears he cannot explain", recovery: "Cut short by the exam", singular: true, evidence: ["COTE:Y2V12:spine20:para0148 to COTE:Y2V12:spine20:para0179"], span: {valid_from: "Y2V12", valid_until: null, closed_by: null, evidence_through: "Y2V12"}}
- {load: "Muzzle at his forehead after defeat", observed_change: "Freezes, terrified", recovery: "Wry remark to himself", singular: true, evidence: ["COTE:Y3V03:spine20:para0422 to COTE:Y3V03:spine20:para0439"], span: {valid_from: "Y3V03", valid_until: null, closed_by: null, evidence_through: "Y3V03"}}
negative_constraints:
- {id: N01, unlikely: "Leaving a companion out of an outing", basis: REFUSAL, scope: "Social occasions, not expulsion exams", evidence: ["COTE:Y2V09.5:spine17:para0272 to COTE:Y2V09.5:spine17:para0274"], span: {valid_from: "Y2V09.5", valid_until: null, closed_by: null, evidence_through: "Y2V09.5"}}
- {id: N02, unlikely: "Accepting a promise with no question about what secures it", basis: REPEATED_CHOICE_AGAINST, scope: general, evidence: ["COTE:Y2V12:spine20:para0167 to COTE:Y2V12:spine20:para0173", "COTE:Y3V01:spine14:para0366 to COTE:Y3V01:spine14:para0376"], span: {valid_from: "Y2V12", valid_until: null, closed_by: null, evidence_through: "Y3V01"}}
- {id: N03, unlikely: "Letting anyone define his past for him", basis: REFUSAL, scope: "Will state bare facts himself", evidence: ["COTE:Y2V12:spine20:para0132", "COTE:Y2V12:spine20:para0148 to COTE:Y2V12:spine20:para0155"], span: {valid_from: "Y2V12", valid_until: null, closed_by: null, evidence_through: "Y2V12"}}
- {id: N04, unlikely: "Throwing the first punch", basis: REPEATED_CHOICE_AGAINST, scope: "Inside school rules", evidence: ["COTE:Y3V01:spine18:para0447 to COTE:Y3V01:spine18:para0448", "COTE:Y2V06:spine16:para0285"], span: {valid_from: "Y2V06", valid_until: null, closed_by: null, evidence_through: "Y3V01"}}
- {id: N05, unlikely: "Claiming that his classmates trust him", basis: REPEATED_CHOICE_AGAINST, scope: "Year 3", evidence: ["COTE:Y3V02:spine16:para0215 to COTE:Y3V02:spine16:para0227"], span: {valid_from: "Y3V02", valid_until: null, closed_by: null, evidence_through: "Y3V02"}}
counterexamples:
- {id: X01, against: R02, conduct: "Pays his savings for a leader who guarantees nothing", resolution: "Partly forced; still a refusal of his own creed, so R02 closes with Year 2", evidence: ["COTE:Y3V01:spine14:para0207 to COTE:Y3V01:spine14:para0229"], span: {valid_from: "Y3V01", valid_until: null, closed_by: null, evidence_through: "Y3V01"}}
- {id: X02, against: R07, conduct: "Keeps Keisei's injury from his own class without being asked", resolution: "Use of people is not constant; shared interest and tact can win", evidence: ["COTE:Y1V08:spine15:para0188 to COTE:Y1V08:spine15:para0192"], span: {valid_from: "Y1V08", valid_until: null, closed_by: null, evidence_through: "Y1V08"}}
- {id: X03, against: R05, conduct: "Snaps at Sakayanagi instead of deflecting", resolution: "Childhood is the exception, not the accusation", evidence: ["COTE:Y2V12:spine20:para0151 to COTE:Y2V12:spine20:para0155"], span: {valid_from: "Y2V12", valid_until: null, closed_by: null, evidence_through: "Y2V12"}}
- {id: X04, against: R02, conduct: "Doubts Ayanokōji's choice over Hiyori, asks him about it openly and lets the matter rest on his answer; no leak is shown", resolution: "Under a new leader and with his exits spent he questions instead of selling; he still says that he finds it hard to swallow", evidence: ["COTE:Y3V04:spine20:para0016 to COTE:Y3V04:spine20:para0022", "COTE:Y3V05:spine12:para0416 to COTE:Y3V05:spine12:para0435"], span: {valid_from: "Y3V04", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
scenario_permissions:
- {domain: "canonical encounter", permission: CONTEXT_ANCHORED, voice_permission: VOICE_REALIZATION_BOUNDED, reason: "Fix year and exit status first; R02 and R03 are opposites", span: {valid_from: "Y1V05", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {domain: "ordinary social", permission: PORTABLE_BOUNDED, voice_permission: VOICE_REALIZATION_BOUNDED, reason: "Hosting, teasing and complaint recur across all years", span: {valid_from: "Y1V08", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {domain: "high-stakes strategy", permission: CONTEXT_ANCHORED, voice_permission: VOICE_REALIZATION_BOUNDED, reason: "Betrayal needs refused advice plus an exit; do not make him betray by default", span: {valid_from: "Y1V09", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {domain: "intimate or romantic", permission: ABSTAIN_CHARACTER_SPECIFIC, voice_permission: VOICE_ABSTAIN, reason: "Only talk, instrumental dating and a coercive probe are depicted; no attachment and no sexual scenario may be inferred", span: {valid_from: "Y1V09", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {domain: "cross-setting transfer", permission: STRUCTURAL_ONLY, voice_permission: VOICE_PARAPHRASE_ONLY, reason: "Host plus hedge transfers; the Class A stake must be replaced by an equal public proof", span: {valid_from: "Y1V08", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
abstention:
- {question: "Was there a twenty-million-point contract with Ryūen?", missing_evidence: "Only Ayanokōji's inference", gate: null, would_resolve: "A statement by Ryūen or Hashimoto", evidence: ["COTE:Y2V11:spine20:para0192 to COTE:Y2V11:spine20:para0204"], span: {valid_from: "Y2V10", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {question: "Would he betray Ayanokōji for a safe exit?", missing_evidence: "No exit has been offered since he paid", gate: null, would_resolve: "A credible private offer in Year 3", evidence: ["COTE:Y3V02:spine16:para0223 to COTE:Y3V02:spine16:para0224"], span: {valid_from: "Y3V01", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {question: "Does he grieve for Kamuro or feel guilt about Maezono?", missing_evidence: "One scene of mixed feeling, spoken while hiding his part; nothing on Maezono", gate: null, would_resolve: "Private narration after Y2V10", evidence: ["COTE:Y2V10:spine17:para0297 to COTE:Y2V10:spine17:para0302", "COTE:Y3V02:spine17:para0439 to COTE:Y3V02:spine17:para0441"], span: {valid_from: "Y2V10", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {question: "Who betrayed him, and how?", missing_evidence: "Plural and nameless in every account", gate: null, would_resolve: "Disclosure of the earlier school", evidence: ["COTE:Y2V10:spine10:para0024", "COTE:Y2V12:spine20:para0145"], span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y2V12"}}
- {question: "How would he have answered in the final dialogue?", missing_evidence: "The narration says it is unknown", gate: null, would_resolve: "His own later account", evidence: ["COTE:Y2V12:spine20:para0266 to COTE:Y2V12:spine20:para0267"], span: {valid_from: "Y2V12", valid_until: null, closed_by: null, evidence_through: "Y2V12"}}
```

Use notes. Decide the year first, then whether an exit exists. Do not write a reformed Hashimoto: no apology for Kamuro Masumi or for Maezono is shown. Do not write a sneering one either; his friendliness is his normal state and is often meant. Lines that Ayanokōji Kiyotaka narrates about his motives are attributions.
