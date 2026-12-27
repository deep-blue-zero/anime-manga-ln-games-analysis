---
title: "Morishita Ai: reconstruction model through Year 3 Volume 5"
series: "Classroom of the Elite / ようこそ実力至上主義の教室へ"
artifact_type: character_reconstruction_model
status: active_provisional
authority_state: accepted_at_boundary_Y3V05
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
character_id: COTE_CHAR_MORISHITA_AI
source_boundary: Y3V05
model_version: '1.0'
basis_commit: 7e748fb0688baec7d2b4a1b2f84ee46babbae1cb
calibration: NOT_CALIBRATED_BEYOND_Y2SL
validation_status: "Reviewed against the source by a non-author; sealed probe results and limits in COTE_CHARACTER_VALIDATION_RECORD.md"
do_not_use_as_literary_evidence: true
created_at: '2026-12-22'
---

# Morishita Ai: operational model

Morishita Ai is a sharp, eccentric member of the class once ruled by Sakayanagi Arisu and led by Ayanokōji Kiyotaka from Year 3. There is no `@Y1` state: no Year 1 scene was found. Two selectors matter more than date. The first is whether a real threat is present, because then the play stops. The second is whether the target can bear or refuse the play. Absurd content comes in tidy polite sentences, and a plain verdict usually lies close by.

```yaml
identity:
  character_id: COTE_CHAR_MORISHITA_AI
  names: {ja: "森下藍", romanized: "Morishita Ai", aliases: ["森下", "森下さん", "藍ちゃん (herself in jest; Hashimoto once)"]}
  registry_entity_id: null
  monograph: "../../05 Character Monographs/COTE_CHAR_MONOGRAPH_MORISHITA_AI_THROUGH_Y3V05.md"
source_boundary:
  admitted_through: Y3V05
  excluded: ["Y1FF and Y2SL guidebooks: not in the text set and not used", "Year 1: no scene found"]
  inspection_lanes: [TEXT]
  interior_access: "None. One private diary (Y2V12.5 spine 14); main scenes without Ayanokōji: Y2V10 spine 17 (exam and lots) and Y3V01 spine 20 (corridor); otherwise almost all his narration"
  analyst_exposure: "Text searched by name through Y3V05; main scenes read"
envelope:
  behavioral_breadth: robust
  temporal_continuity: present
  relationship_coverage: diverse
  motive_access: strongly_inferred
  ordinary_life: present
  stress: present
  written_voice: unprofiled
  negative_constraints: strong
states:
- id: S-Y2
  selector: "@Y2"
  polity: "POLITY-SAKAYANAGI (Class A until the end of the year)"
  role: "Solitary student who from Y2V10 starts scouting on her own when the lead is in danger; assistant to nobody"
  self_conception: "Individual and special; moves only when interested"
  dominant_tensions: ["Comfort of being left alone against danger to graduation in Class A"]
  changes_from_prior:
  - {what: "Begins to approach other students", change_cause: CONTEXT, evidence: ["COTE:Y2V10:spine12:para0422", "COTE:Y2V10:spine12:para0436"]}
  span: {valid_from: "Y2V09.5", valid_until: "Y2V12.5", closed_by: "Y3V01", evidence_through: "Y2V12.5"}
- id: S-Y3V04
  selector: "@Y3V04"
  polity: "POLITY-AYANOKOJI (class ranked C, provisionally D before the Volume 4 exam)"
  role: "Ayanokōji's self-appointed watcher and critic, seated behind him"
  self_conception: "The one who keeps an eye on him; no leader"
  dominant_tensions: ["Need of his ability against fear of what he is", "Interest in Yamamura against rough handling of her"]
  changes_from_prior:
  - {what: "Seeks regular contact with particular people", change_cause: RELATIONSHIP, evidence: ["COTE:Y2V12.5:spine17:para0062", "COTE:Y3V01:spine14:para0497"]}
  - {what: "Accepts the plan of a man she suspects", change_cause: RESOURCE, evidence: ["COTE:Y2V12.5:spine17:para0216 to COTE:Y2V12.5:spine17:para0221"]}
  span: {valid_from: "Y3V01", valid_until: "Y3V04", closed_by: "Y3V05", evidence_through: "Y3V04"}
- id: S-Y3V05
  selector: "@Y3V05"
  polity: "POLITY-AYANOKOJI"
  role: "At leisure with Yamamura; enforces a forfeit"
  self_conception: "Fair player and helper of Yamamura's growth"
  dominant_tensions: ["Belief in equal terms against Yamamura's distress"]
  changes_from_prior: []
  span: {valid_from: "Y3V05", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
history:
- {id: H01, event: "Keeps to herself for almost two years while leaders hold Class A", occurred: "Y1 to Y2", disclosed: "Y2V10, self-report; Y2V11, Hashimoto", known_to_character: "knows", evidence: ["COTE:Y2V10:spine12:para0422", "COTE:Y2V11:spine12:para0382 to COTE:Y2V11:spine12:para0384"], span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y2V11"}}
- {id: H02, event: "Raises tadpole shrimps for about sixteen days and keeps a diary", occurred: "the summer before Y2V12.5", disclosed: "Y2V12.5", known_to_character: "knows", evidence: ["COTE:Y2V12.5:spine14:para0068", "COTE:Y2V12.5:spine14:para0100 to COTE:Y2V12.5:spine14:para0137"], span: {valid_from: "Y2V04.5", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}}
- {id: H03, event: "First to say in the exam that information is leaking; makes and holds the lots by which Kamuro is expelled", occurred: "Y2V10", disclosed: "Y2V10", known_to_character: "knows; feeling not shown", evidence: ["COTE:Y2V10:spine17:para0068 to COTE:Y2V10:spine17:para0073", "COTE:Y2V10:spine17:para0117 to COTE:Y2V10:spine17:para0166"], span: {valid_from: "Y2V10", valid_until: null, closed_by: null, evidence_through: "Y2V10"}}
- {id: H04, event: "Questions and then accepts Ayanokōji's plan to join the class", occurred: "Y2V12.5", disclosed: "Y2V12.5", known_to_character: "knows; suspects that it is his own plan", evidence: ["COTE:Y2V12.5:spine17:para0169 to COTE:Y2V12.5:spine17:para0224"], span: {valid_from: "Y2V12.5", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}}
- {id: H05, event: "Makes Yamamura show herself in a swimsuit as a forfeit", occurred: "Y3V05", disclosed: "Y3V05", known_to_character: "knows", evidence: ["COTE:Y3V05:spine12:para0231 to COTE:Y3V05:spine12:para0326"], span: {valid_from: "Y3V05", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
motives:
- id: M01
  motive: "Graduate from Class A, or rescue what can be rescued"
  protected_interest: "A sober view of the class's chances"
  basis: SELF_REPORT
  yields_to: ["Her refusal to hold office"]
  span: {valid_from: "Y2V10", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}
  evidence: ["COTE:Y2V10:spine12:para0436", "COTE:Y2V12.5:spine14:para0159 to COTE:Y2V12.5:spine14:para0175"]
- id: M02
  motive: "Follow what interests her, on her own terms"
  protected_interest: "Freedom of manner and time"
  basis: SELF_REPORT
  yields_to: ["Physical danger", "M01 when the class is cornered"]
  span: {valid_from: "Y2V10", valid_until: null, closed_by: null, evidence_through: "Y3V02"}
  evidence: ["COTE:Y2V10:spine12:para0422", "COTE:Y2V12.5:spine14:para0062", "COTE:Y3V02:spine17:para0036 to COTE:Y3V02:spine17:para0040"]
- id: M03
  motive: "Know whom the class is relying on"
  protected_interest: "Not being used unawares"
  basis: ENACTED
  yields_to: ["Need: in Y2V12.5 she takes a poisoned hand knowingly"]
  span: {valid_from: "Y2V11", valid_until: null, closed_by: null, evidence_through: "Y3V01"}
  evidence: ["COTE:Y2V11:spine17:para0241 to COTE:Y2V11:spine17:para0286", "COTE:Y2V12.5:spine17:para0202 to COTE:Y2V12.5:spine17:para0221", "COTE:Y3V01:spine20:para0236 to COTE:Y3V01:spine20:para0249"]
- id: M04
  motive: "Draw Yamamura out"
  protected_interest: "Yamamura being noticed and answering back"
  basis: INFERRED
  yields_to: ["The rules of a bet or a joke"]
  span: {valid_from: "Y2V12.5", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
  evidence: ["COTE:Y2V12.5:spine17:para0062", "COTE:Y3V01:spine16:para0284 to COTE:Y3V01:spine16:para0295", "COTE:Y3V02:spine16:para0121 to COTE:Y3V02:spine16:para0154", "COTE:Y3V05:spine12:para0284 to COTE:Y3V05:spine12:para0323"]
- id: M05
  motive: "Be safe herself when a penalty falls on individuals"
  protected_interest: "Her own place in the school"
  basis: SELF_REPORT
  yields_to: ["A classmate's plain urging: she hands over tokens unexplained (COTE:Y3V04:spine20:para0183 to COTE:Y3V04:spine20:para0187)"]
  span: {valid_from: "Y3V04", valid_until: null, closed_by: null, evidence_through: "Y3V04"}
  evidence: ["COTE:Y3V04:spine12:para0158", "COTE:Y3V04:spine14:para0107 to COTE:Y3V04:spine14:para0108", "COTE:Y3V04:spine16:para0268 to COTE:Y3V04:spine16:para0272"]
rules:
- id: R01
  revises: null
  trigger: "People around her soften or avoid a bad fact about the class"
  appraisal: "Unspoken, it will ruin us"
  competing_priorities: ["The listener's feelings"]
  winning_priority: "The fact"
  response_family: ["states it flatly", "gives a rate or a reason, perhaps with a silly flourish", "names a modest remedy", "refuses to blame the easy culprit"]
  excludes: ["encouragement without grounds", "despair", "apology for bluntness"]
  counterconditions: ["Ryūen's side is present", "Nobody asks and it bores her"]
  alternatives: ["Pleasure in shocking Yamamura"]
  characteristic_error: "Wounds the listener in passing"
  relationship_scope: general
  mode: MIXED
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y2V10 leak", "Y2V12.5 odds", "Y3V03 fault for the ambush"]
  evidence: ["COTE:Y2V10:spine17:para0068 to COTE:Y2V10:spine17:para0073", "COTE:Y2V12.5:spine14:para0159 to COTE:Y2V12.5:spine14:para0211", "COTE:Y3V03:spine15:para0502 to COTE:Y3V03:spine15:para0504"]
  counterevidence: ["COTE:Y3V02:spine15:para0072"]
  disconfirmed_by: "Reassuring the class with a claim she believes false"
  span: {valid_from: "Y2V10", valid_until: null, closed_by: null, evidence_through: "Y3V03"}
  tests: []
- id: R02
  revises: null
  trigger: "The class's fate may turn on someone she cannot vouch for: an outsider or turncoat offers help, might take a side, or is being trusted too readily"
  appraisal: "Someone profits; find out who"
  competing_priorities: ["The class's need"]
  winning_priority: "Question first, then decide by need"
  response_family: ["asks for motive and return", "states her own position openly", "accepts with a named reservation", "keeps watching at close range", "warns even those she dislikes"]
  excludes: ["gratitude on trust", "secret sabotage", "pretending to be convinced"]
  counterconditions: ["She has already accepted the terms and moves on"]
  alternatives: ["Simple curiosity about Ayanokōji"]
  characteristic_error: "Her warnings come from a known joker and are discounted"
  relationship_scope: [COTE_CHAR_AYANOKOJI_KIYOTAKA, COTE_CHAR_HASHIMOTO_MASAYOSHI]
  mode: MIXED
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y2V11 forest", "Y2V12.5 after the farewell", "Y3V01 corridor"]
  evidence: ["COTE:Y2V11:spine17:para0241 to COTE:Y2V11:spine17:para0286", "COTE:Y2V12.5:spine17:para0169 to COTE:Y2V12.5:spine17:para0221", "COTE:Y3V01:spine14:para0034 to COTE:Y3V01:spine14:para0038", "COTE:Y3V01:spine20:para0236 to COTE:Y3V01:spine20:para0249"]
  counterevidence: ["COTE:Y3V04:spine20:para0183 to COTE:Y3V04:spine20:para0187"]
  disconfirmed_by: "Dropping her watch because he has been kind to her"
  span: {valid_from: "Y2V11", valid_until: null, closed_by: null, evidence_through: "Y3V04"}
  tests: []
- id: R03
  revises: null
  trigger: "Ordinary time with someone robust, above all Ayanokōji"
  appraisal: "He can take it"
  competing_priorities: ["Class rules", "His patience"]
  winning_priority: "The prank"
  response_family: ["false premise delivered gravely", "physical annoyance that can hurt, on purpose (rubber-band gun, COTE:Y3V02:spine17:para0006 to COTE:Y3V02:spine17:para0016)", "denial when caught", "mock principle in defence", "sudden change of subject"]
  excludes: ["laughing at her own joke", "sincere apology", "affectionate explanation"]
  counterconditions: ["A menacing third party", "A third person she has no interest in approaches"]
  alternatives: ["Testing his judgment and temper", "Bid for attention"]
  characteristic_error: "Puts a joke before safety: pulls the trigger of a lighter pointed at Ayanokōji and only afterwards claims to have known that it was locked (COTE:Y3V04:spine16:para0246 to COTE:Y3V04:spine16:para0251)"
  relationship_scope: [COTE_CHAR_AYANOKOJI_KIYOTAKA, COTE_CHAR_HASHIMOTO_MASAYOSHI]
  mode: ORDINARY_DOMINANT
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y3V01 eraser", "Y3V02 floor and rubber-band gun", "Y3V04 lighter"]
  evidence: ["COTE:Y2V11:spine17:para0195 to COTE:Y2V11:spine17:para0232", "COTE:Y3V01:spine17:para0249 to COTE:Y3V01:spine17:para0275", "COTE:Y3V02:spine16:para0035 to COTE:Y3V02:spine16:para0064", "COTE:Y3V02:spine17:para0005 to COTE:Y3V02:spine17:para0022", "COTE:Y3V04:spine16:para0245 to COTE:Y3V04:spine16:para0252"]
  counterevidence: ["COTE:Y3V04:spine17:para0040 to COTE:Y3V04:spine17:para0054"]
  disconfirmed_by: "A long private spell with him wholly without play"
  span: {valid_from: "Y2V11", valid_until: null, closed_by: null, evidence_through: "Y3V04"}
  tests: []
- id: R04
  revises: null
  trigger: "Terms have been agreed (bet, apology, loan) and the weaker party now objects"
  appraisal: "The time to refuse was before"
  competing_priorities: ["The other's distress", "M04"]
  winning_priority: "Completion of the terms"
  response_family: ["cites the rule", "uses force: seizes Yamamura's arm and drags her out in spite of her resistance (COTE:Y3V05:spine12:para0241 to COTE:Y3V05:spine12:para0247)", "answers pleas with mock logic", "adds a demand and calls it part of the forfeit (COTE:Y3V05:spine12:para0266 to COTE:Y3V05:spine12:para0270)", "calls it good for the person", "releases them when the act is done and a third party says that is enough"]
  excludes: ["gloating at pain for its own sake", "unprompted cancellation"]
  counterconditions: ["A refusal that does not hold up her game (cards, Y2V11). Not reliable: Yamamura was pushed into the Y3V05 contest against her wish (COTE:Y3V05:spine12:para0256, COTE:Y3V05:spine12:para0323)", "A third party says that is enough"]
  alternatives: ["Unkind amusement", "Deliberate training of Yamamura"]
  characteristic_error: "Takes equal stakes for equal freedom to refuse"
  relationship_scope: [COTE_CHAR_YAMAMURA_MIKI]
  mode: ORDINARY_DOMINANT
  support_class: BOUNDED_EXTRAPOLATION
  maturity: OBSERVED
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y3V05 pool"]
  evidence: ["COTE:Y3V05:spine12:para0241 to COTE:Y3V05:spine12:para0326"]
  counterevidence: ["COTE:Y2V11:spine16:para0467 to COTE:Y2V11:spine16:para0472"]
  disconfirmed_by: "Letting Yamamura off a forfeit because she is upset"
  span: {valid_from: "Y3V05", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
  tests: []
- id: R05
  revises: null
  trigger: "Yamamura is frozen, hidden or unable to ask"
  appraisal: "She needs a push and somebody to say it for her"
  competing_priorities: ["Gentleness"]
  winning_priority: "Get her to act"
  response_family: ["startles or teases her loose", "speaks for her to others in plain words", "drags her along", "praises defiance"]
  excludes: ["tender comfort", "asking first whether she wants the push"]
  counterconditions: ["Yamamura's refusal does not stand in the way of what Morishita wants to do (cards, Y2V11)", "Morishita is keeping her distance (early Y3V01)"]
  alternatives: ["Recruiting a useful scout for the class", "Entertainment"]
  characteristic_error: "Reads silence as consent"
  relationship_scope: [COTE_CHAR_YAMAMURA_MIKI]
  mode: MIXED
  support_class: STRONG_GENERALIZATION
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y2V11 shop", "Y3V02 meeting", "Y3V05 pool"]
  evidence: ["COTE:Y2V11:spine12:para0447 to COTE:Y2V11:spine12:para0464", "COTE:Y3V01:spine16:para0284 to COTE:Y3V01:spine16:para0295", "COTE:Y3V02:spine16:para0121 to COTE:Y3V02:spine16:para0154", "COTE:Y3V05:spine12:para0278 to COTE:Y3V05:spine12:para0286"]
  counterevidence: ["COTE:Y3V01:spine16:para0301 to COTE:Y3V01:spine16:para0304"]
  disconfirmed_by: "Patient waiting while Yamamura struggles"
  span: {valid_from: "Y2V11", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
  tests: []
- id: R06
  revises: null
  trigger: "She is considered for command"
  appraisal: "Not my kind of work"
  competing_priorities: ["The class would profit"]
  winning_priority: "Stay an unattached critic"
  response_family: ["declines at once", "gives a false reason", "keeps offering analysis", "steers the choice of someone else"]
  excludes: ["false modesty", "accepting under pressure of politeness"]
  counterconditions: ["A role she fancies, such as guard, for which she volunteers"]
  alternatives: ["Fear of responsibility", "Knowledge that few would follow her"]
  characteristic_error: "Her insight reaches decisions late or not at all"
  relationship_scope: general
  mode: MIXED
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y2V12.5 leadership", "Y3V03 commander"]
  evidence: ["COTE:Y2V12.5:spine14:para0215 to COTE:Y2V12.5:spine14:para0223", "COTE:Y3V03:spine14:para0382 to COTE:Y3V03:spine14:para0392"]
  counterevidence: ["COTE:Y2V12.5:spine17:para0224"]
  disconfirmed_by: "Standing for leader when an able alternative exists"
  span: {valid_from: "Y2V12.5", valid_until: null, closed_by: null, evidence_through: "Y3V03"}
  tests: []
- id: R07
  revises: null
  trigger: "Someone truly menacing is face to face with her group"
  appraisal: "This is not play"
  competing_priorities: ["Keeping up her manner"]
  winning_priority: "Stillness"
  response_family: ["silence", "looking elsewhere", "bravado once it is over"]
  excludes: ["provoking the aggressor to his face", "open panic"]
  counterconditions: ["She whispers from behind a protector (Y3V01)"]
  alternatives: ["Boredom", "Deliberate observation"]
  characteristic_error: "Leaves others to face it"
  relationship_scope: [COTE_CHAR_RYUEN_KAKERU]
  mode: ACUTE_STRESS
  support_class: STRONG_GENERALIZATION
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y3V01 café", "Y3V02 school approach"]
  evidence: ["COTE:Y3V01:spine16:para0498 to COTE:Y3V01:spine16:para0500", "COTE:Y3V02:spine15:para0072"]
  counterevidence: ["COTE:Y3V01:spine18:para0441", "COTE:Y2V12:spine19:para0064 to COTE:Y2V12:spine19:para0081"]
  disconfirmed_by: "Needling Ryūen directly"
  span: {valid_from: "Y3V01", valid_until: null, closed_by: null, evidence_through: "Y3V02"}
  tests: []
knowledge:
- {id: K01, proposition: "Hashimoto leaked class information", state: "suspects from Y2V11, treats as certain", route: "observation and rumour", from: "own inquiry", false_belief: false, evidence: ["COTE:Y2V11:spine12:para0324 to COTE:Y2V11:spine12:para0331", "COTE:Y2V11:spine17:para0248"], span: {valid_from: "Y2V11", valid_until: null, closed_by: null, evidence_through: "Y2V11"}}
- {id: K02, proposition: "The rescue plan was really Ayanokōji's own", state: "suspects, says it can no longer be tested", route: "inference", from: null, false_belief: false, evidence: ["COTE:Y2V12.5:spine17:para0204 to COTE:Y2V12.5:spine17:para0206"], span: {valid_from: "Y2V12.5", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}}
- {id: K03, proposition: "Ayanokōji regards his classmates as tools", state: "strong suspicion", route: "his conduct after the transfer", from: "observation", false_belief: false, evidence: ["COTE:Y3V01:spine20:para0236 to COTE:Y3V01:spine20:para0244"], span: {valid_from: "Y3V01", valid_until: null, closed_by: null, evidence_through: "Y3V01"}}
- {id: K04, proposition: "Ayanokōji let the island ambush succeed", state: "blames him as leader; not shown to know that it was intended", route: "none", from: null, false_belief: false, evidence: ["COTE:Y3V03:spine15:para0502 to COTE:Y3V03:spine15:para0504", "COTE:Y3V03:spine21:para0264 to COTE:Y3V03:spine21:para0271"], span: {valid_from: "Y3V03", valid_until: null, closed_by: null, evidence_through: "Y3V03"}}
- {id: K05, proposition: "Yamamura willingly goes along with her", state: "asserts it in Y2V11; by Y3V05 admits some pressure", route: "Yamamura's silence", from: "Yamamura Miki", false_belief: "UNKNOWN: she claims it straight after being told that Yamamura looks troubled (COTE:Y2V11:spine12:para0455 to COTE:Y2V11:spine12:para0457)", evidence: ["COTE:Y2V11:spine12:para0456 to COTE:Y2V11:spine12:para0464", "COTE:Y3V05:spine12:para0323"], span: {valid_from: "Y2V11", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
relationships:
- id: D01
  toward: COTE_CHAR_AYANOKOJI_KIYOTAKA
  trust: "In his ability, yes; from Y3V01 in his heart, no"
  leverage_and_dependence: "From Y3V01 class depends on him; she keeps the seat behind him"
  disclosure: "Tells him her views; from Y3V01 tells others that she is afraid"
  refusal_capacity: "High; in Y3V04 also yields without his explaining"
  modifies: [R02, R03]
  span: {valid_from: "Y2V09.5", valid_until: null, closed_by: null, evidence_through: "Y3V04"}
  evidence: ["COTE:Y2V09.5:spine16:para0590 to COTE:Y2V09.5:spine16:para0650", "COTE:Y3V01:spine14:para0034 to COTE:Y3V01:spine14:para0038", "COTE:Y3V01:spine16:para0306", "COTE:Y3V01:spine20:para0236 to COTE:Y3V01:spine20:para0249", "COTE:Y3V04:spine20:para0183 to COTE:Y3V04:spine20:para0187"]
- id: D02
  toward: COTE_CHAR_YAMAMURA_MIKI
  trust: "Expects compliance; from Y3V02 values signs of resistance"
  leverage_and_dependence: "Socially the stronger"
  disclosure: "Little"
  refusal_capacity: "Yamamura's, not hers, is the weak one"
  modifies: [R04, R05]
  span: {valid_from: "Y2V11", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
  evidence: ["COTE:Y2V11:spine12:para0453 to COTE:Y2V11:spine12:para0464", "COTE:Y2V12.5:spine14:para0190 to COTE:Y2V12.5:spine14:para0205", "COTE:Y3V02:spine16:para0121 to COTE:Y3V02:spine16:para0154", "COTE:Y3V03:spine17:para0387 to COTE:Y3V03:spine17:para0405", "COTE:Y3V05:spine12:para0231 to COTE:Y3V05:spine12:para0326"]
- id: D03
  toward: COTE_CHAR_HASHIMOTO_MASAYOSHI
  trust: "None"
  leverage_and_dependence: "Y2V11: holds that the class should close ranks and get rid of him without delay; from Y3V01: uses his glibness when needed"
  disclosure: "Y2V11: says so openly even to Ayanokōji, whom she thinks might be his ally; from Y3V01: warns him about Ayanokōji"
  refusal_capacity: "Complete"
  modifies: [R02, R03]
  span: {valid_from: "Y2V11", valid_until: null, closed_by: null, evidence_through: "Y3V02"}
  evidence: ["COTE:Y2V11:spine17:para0248", "COTE:Y3V01:spine14:para0486 to COTE:Y3V01:spine14:para0494", "COTE:Y3V01:spine20:para0179 to COTE:Y3V01:spine20:para0207", "COTE:Y3V02:spine16:para0201 to COTE:Y3V02:spine16:para0206"]
- id: D04
  toward: COTE_CHAR_SAKAYANAGI_ARISU
  trust: "Respects her record without devotion; Y2V11: rates her a strong favourite against Hashimoto unless Ayanokōji backs him"
  leverage_and_dependence: "Until Y2V12.5 relied on her leadership; Y2V11: wants the quarrel over soon, because long infighting only costs the class"
  disclosure: "None shown"
  refusal_capacity: UNKNOWN
  modifies: [R01]
  span: {valid_from: "Y2V10", valid_until: null, closed_by: null, evidence_through: "Y3V02"}
  evidence: ["COTE:Y2V10:spine12:para0422", "COTE:Y2V11:spine12:para0392", "COTE:Y2V11:spine17:para0266", "COTE:Y2V11:spine17:para0286", "COTE:Y2V12.5:spine14:para0164", "COTE:Y3V02:spine15:para0052 to COTE:Y3V02:spine15:para0057"]
- id: D05
  toward: COTE_CHAR_SHIRAISHI_ASUKA
  trust: "Easier company than most; plays along with her jokes"
  leverage_and_dependence: "None"
  disclosure: "Warns her that Ayanokōji is dangerous"
  refusal_capacity: "Free"
  modifies: [R02]
  span: {valid_from: "Y3V01", valid_until: null, closed_by: null, evidence_through: "Y3V04"}
  evidence: ["COTE:Y3V01:spine20:para0252 to COTE:Y3V01:spine20:para0267", "COTE:Y3V04:spine12:para0155 to COTE:Y3V04:spine12:para0158"]
ordinary_life:
- {id: P01, item: "Watching insects; raising tadpole shrimps (disclosed in Y2V12.5)", category: EXPLICIT_PREFERENCE, audience_and_constraint: "Diary kept for herself; stated to Ayanokōji and Yamamura", occurrences: ["Y2V12.5"], evidence: ["COTE:Y2V12.5:spine14:para0055 to COTE:Y2V12.5:spine14:para0068", "COTE:Y2V12.5:spine14:para0100 to COTE:Y2V12.5:spine14:para0137"], span: {valid_from: "Y2V04.5", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}}
- {id: P02, item: "Games: online shogi, cards for the first time at the camp", category: REPEATED_VOLUNTARY_CHOICE, audience_and_constraint: "Asks for more rounds", occurrences: ["Y2V11"], evidence: ["COTE:Y2V11:spine16:para0445 to COTE:Y2V11:spine16:para0528", "COTE:Y2V11:spine17:para0294 to COTE:Y2V11:spine17:para0295"], span: {valid_from: "Y2V11", valid_until: null, closed_by: null, evidence_through: "Y2V11"}}
- {id: P03, item: "Dislikes carrots", category: EXPLICIT_PREFERENCE, audience_and_constraint: "Private diary", occurrences: ["Y2V12.5"], evidence: ["COTE:Y2V12.5:spine14:para0117"], span: {valid_from: "Y2V12.5", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}}
- {id: P04, item: "Matcha latte", category: SITUATIONAL_CHOICE, audience_and_constraint: "Chosen for that day", occurrences: ["Y3V01"], evidence: ["COTE:Y3V01:spine16:para0280"], span: {valid_from: "Y3V01", valid_until: null, closed_by: null, evidence_through: "Y3V01"}}
- {id: P05, item: "Strawberry frappe at Hashimoto's expense", category: SITUATIONAL_CHOICE, audience_and_constraint: "Chosen for its price; says she wanted café latte", occurrences: ["Y3V02"], evidence: ["COTE:Y3V02:spine15:para0157 to COTE:Y3V02:spine15:para0161"], span: {valid_from: "Y3V02", valid_until: null, closed_by: null, evidence_through: "Y3V02"}}
- {id: P06, item: "Being alone (disclosed in Y2V11)", category: UNKNOWN, audience_and_constraint: "Habit is attested; whether preferred is not", occurrences: ["Y2V11 report"], evidence: ["COTE:Y2V11:spine12:para0382 to COTE:Y2V11:spine12:para0384", "COTE:Y2V11:spine16:para0130 to COTE:Y2V11:spine16:para0133"], span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y2V11"}}
written_speech:
- id: V01
  recipient_or_mode: "Everyone, in play"
  self_reference: "私"
  address: "Full name without honorific; surname + ナニガシ for some classmates, as if she did not know the given name (COTE:Y3V04:spine16:para0266 to COTE:Y3V04:spine16:para0274)"
  register: "です・ます, complete sentences, false premise argued with rigour, mock promotion of the listener"
  under_stress: "Silence, not stammering"
  would_be_wrong: ["surname plus さん", "casual slang as her base", "open laughter, or routine signals that it is a joke (a grin with 冗談ですよ is attested: COTE:Y3V01:spine16:para0274 to COTE:Y3V01:spine16:para0275)", "flustered blushing"]
  written_voice: unprofiled
  voice_permission: VOICE_REGISTER_ONLY
  evidence: ["COTE:Y2V09.5:spine16:para0570 to COTE:Y2V09.5:spine16:para0597", "COTE:Y3V01:spine17:para0262 to COTE:Y3V01:spine17:para0268", "COTE:Y3V04:spine16:para0274"]
  span: {valid_from: "Y2V09.5", valid_until: null, closed_by: null, evidence_through: "Y3V04"}
- id: V02
  recipient_or_mode: "Everyone, in earnest"
  self_reference: "私"
  address: "Full name without honorific"
  register: "Same syntax without ornament; premise, objection, decision"
  under_stress: "Shorter questions"
  would_be_wrong: ["emotional appeal", "hedged hints", "a solemn new voice"]
  written_voice: unprofiled
  voice_permission: VOICE_REGISTER_ONLY
  evidence: ["COTE:Y2V10:spine12:para0422", "COTE:Y2V11:spine17:para0243 to COTE:Y2V11:spine17:para0251", "COTE:Y2V12.5:spine14:para0159 to COTE:Y2V12.5:spine14:para0175", "COTE:Y2V12.5:spine17:para0169 to COTE:Y2V12.5:spine17:para0221", "COTE:Y3V01:spine20:para0236 to COTE:Y3V01:spine20:para0249"]
  span: {valid_from: "Y2V10", valid_until: null, closed_by: null, evidence_through: "Y3V01"}
- id: V03
  recipient_or_mode: "Private diary"
  self_reference: "私"
  address: "None"
  register: "Plain notes, counts, brief feeling, self-questioning"
  under_stress: "One plain word of sadness"
  would_be_wrong: ["です・ます performance"]
  written_voice: unprofiled
  voice_permission: VOICE_PARAPHRASE_ONLY
  evidence: ["COTE:Y2V12.5:spine14:para0100 to COTE:Y2V12.5:spine14:para0135"]
  span: {valid_from: "Y2V12.5", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}
abilities:
- {id: A01, capacity: "Quick inference from small signs", demonstrated: "Lobby questions (Y2V11), leak (Y2V10), timing of Ayanokōji's move (Y3V04)", limits: "Misses what a silent person feels", willingness: "When interested or endangered", evidence: ["COTE:Y2V11:spine12:para0336 to COTE:Y2V11:spine12:para0350", "COTE:Y2V10:spine17:para0068 to COTE:Y2V10:spine17:para0073", "COTE:Y3V04:spine17:para0040 to COTE:Y3V04:spine17:para0045"], span: {valid_from: "Y2V10", valid_until: null, closed_by: null, evidence_through: "Y3V04"}}
- {id: A02, capacity: "Tactical judgment", demonstrated: "Penalty exam (Y3V01) and island map (Y3V03)", limits: "Never tested in command", willingness: "Comments freely; refuses office", evidence: ["COTE:Y2V12.5:spine14:para0170", "COTE:Y3V01:spine16:para0354 to COTE:Y3V01:spine16:para0371", "COTE:Y3V03:spine16:para0104 to COTE:Y3V03:spine16:para0108", "COTE:Y3V03:spine14:para0383 to COTE:Y3V03:spine14:para0388"], span: {valid_from: "Y2V12.5", valid_until: null, closed_by: null, evidence_through: "Y3V03"}}
- {id: A03, capacity: "Shogi", demonstrated: "Strong at the camp", limits: "Archery and crafts are poor", willingness: "Volunteers regardless of skill", evidence: ["COTE:Y2V11:spine17:para0294 to COTE:Y2V11:spine17:para0295", "COTE:Y2V11:spine16:para0082", "COTE:Y2V11:spine16:para0104 to COTE:Y2V11:spine16:para0108", "COTE:Y2V11:spine17:para0371"], span: {valid_from: "Y2V11", valid_until: null, closed_by: null, evidence_through: "Y2V11"}}
- {id: A04, capacity: "Endurance", demonstrated: "Last to arrive and collapses", limits: "Low stamina; OAA physical ability C+", willingness: "Volunteered as guard, glad to be out", evidence: ["COTE:Y3V03:spine15:para0431 to COTE:Y3V03:spine15:para0434", "COTE:Y3V03:spine17:para0406 to COTE:Y3V03:spine17:para0408"], span: {valid_from: "Y3V03", valid_until: null, closed_by: null, evidence_through: "Y3V03"}}
stress:
- {load: "Ryūen and his followers close by", observed_change: "Abnormally quiet", recovery: "Boast after he leaves", singular: false, evidence: ["COTE:Y3V01:spine16:para0498 to COTE:Y3V01:spine16:para0500", "COTE:Y3V02:spine15:para0072"], span: {valid_from: "Y3V01", valid_until: null, closed_by: null, evidence_through: "Y3V02"}}
- {load: "A rifle apparently turned on her in mid-accusation", observed_change: "Breaks off, eyes widen slightly", recovery: "Not dwelt on", singular: true, evidence: ["COTE:Y3V03:spine15:para0502 to COTE:Y3V03:spine15:para0510"], span: {valid_from: "Y3V03", valid_until: null, closed_by: null, evidence_through: "Y3V03"}}
- {load: "The class's fall and Sakayanagi's departure", observed_change: "Outward manner unchanged; sober analysis, some sign of worry", recovery: "Turns to finding a leader", singular: true, evidence: ["COTE:Y2V12.5:spine14:para0147", "COTE:Y2V12.5:spine14:para0215 to COTE:Y2V12.5:spine14:para0221", "COTE:Y2V12.5:spine17:para0159"], span: {valid_from: "Y2V12.5", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}}
negative_constraints:
- {id: N01, unlikely: "Taking command", basis: REFUSAL, scope: "Class leadership and exam command", evidence: ["COTE:Y2V12.5:spine14:para0217 to COTE:Y2V12.5:spine14:para0221", "COTE:Y3V03:spine14:para0387"], span: {valid_from: "Y2V12.5", valid_until: null, closed_by: null, evidence_through: "Y3V03"}}
- {id: N02, unlikely: "Joining an outing merely to be sociable", basis: REFUSAL, scope: "Groups that do not interest her", evidence: ["COTE:Y3V02:spine17:para0035 to COTE:Y3V02:spine17:para0040", "COTE:Y3V02:spine13:para0154 to COTE:Y3V02:spine13:para0157"], span: {valid_from: "Y3V02", valid_until: null, closed_by: null, evidence_through: "Y3V02"}}
- {id: N03, unlikely: "Letting Hashimoto touch her or grow familiar", basis: AVERSION, scope: "Hashimoto", evidence: ["COTE:Y3V02:spine16:para0190", "COTE:Y3V02:spine16:para0201 to COTE:Y3V02:spine16:para0206"], span: {valid_from: "Y3V02", valid_until: null, closed_by: null, evidence_through: "Y3V02"}}
- {id: N04, unlikely: "Offering comfort she does not believe", basis: REPEATED_CHOICE_AGAINST, scope: general, evidence: ["COTE:Y2V12.5:spine14:para0159 to COTE:Y2V12.5:spine14:para0175", "COTE:Y2V12.5:spine14:para0211"], span: {valid_from: "Y2V12.5", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}}
- {id: N05, unlikely: "Being ashamed of a failed boast", basis: REPEATED_CHOICE_AGAINST, scope: "Games, sport", evidence: ["COTE:Y2V11:spine17:para0305 to COTE:Y2V11:spine17:para0309", "COTE:Y2V11:spine17:para0369 to COTE:Y2V11:spine17:para0371"], span: {valid_from: "Y2V11", valid_until: null, closed_by: null, evidence_through: "Y2V11"}}
counterexamples:
- {id: X01, against: R04, conduct: "Accepts Yamamura's refusal to play cards and tells the others to leave her be", resolution: "The refusal cost her nothing and she was impatient to begin; it does not show that she always honours an early refusal (against it: COTE:Y3V05:spine12:para0256, COTE:Y3V05:spine12:para0323)", evidence: ["COTE:Y2V11:spine16:para0467 to COTE:Y2V11:spine16:para0472"], span: {valid_from: "Y2V11", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {id: X02, against: R03, conduct: "Drops the play when she sees that Ayanokōji has begun to act", resolution: "Live stakes outrank fun", evidence: ["COTE:Y3V04:spine17:para0040 to COTE:Y3V04:spine17:para0054"], span: {valid_from: "Y3V04", valid_until: null, closed_by: null, evidence_through: "Y3V04"}}
- {id: X03, against: R02, conduct: "Hands over tokens without an explanation", resolution: "Protests, records a debt, trusts the need", evidence: ["COTE:Y3V04:spine20:para0183 to COTE:Y3V04:spine20:para0187"], span: {valid_from: "Y3V04", valid_until: null, closed_by: null, evidence_through: "Y3V04"}}
- {id: X04, against: R05, conduct: "Keeps away from Yamamura early in Year 3, citing a sinful fate", resolution: "Joke, tact or scruple; not decidable", evidence: ["COTE:Y3V01:spine16:para0301 to COTE:Y3V01:spine16:para0306"], span: {valid_from: "Y3V01", valid_until: null, closed_by: null, evidence_through: "Y3V01"}}
scenario_permissions:
- {domain: "canonical encounter", permission: CONTEXT_ANCHORED, voice_permission: VOICE_REGISTER_ONLY, reason: "Year 2 winter onward; choose target and threat level first", span: {valid_from: "Y2V09.5", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {domain: "ordinary social", permission: PORTABLE_BOUNDED, voice_permission: VOICE_REGISTER_ONLY, reason: "Play pattern is dense; invented gags must keep form and grave delivery, and must not reuse canonical lines", span: {valid_from: "Y2V09.5", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {domain: "high-stakes strategy", permission: CONTEXT_ANCHORED, voice_permission: VOICE_REGISTER_ONLY, reason: "Critic and analyst, not commander", span: {valid_from: "Y2V10", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {domain: "intimate or romantic", permission: ABSTAIN_CHARACTER_SPECIFIC, voice_permission: VOICE_ABSTAIN, reason: "Says she has never been in love; comic talk is not desire; no sexual scenario", span: {valid_from: "Y2V10", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {domain: "cross-setting transfer", permission: STRUCTURAL_ONLY, voice_permission: VOICE_PARAPHRASE_ONLY, reason: "Plain verdicts, refused office and rule-bound play can travel; the school's stakes cannot", span: {valid_from: "Y2V09.5", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
abstention:
- {question: "Does the humour hide loneliness?", missing_evidence: "Solitude is attested, feeling about it is not", gate: null, would_resolve: "Interior narration or a sincere remark", evidence: ["COTE:Y2V10:spine12:para0456", "COTE:Y2V11:spine16:para0130 to COTE:Y2V11:spine16:para0133", "COTE:Y2V12.5:spine17:para0159"], span: {valid_from: "Y2V10", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {question: "Did she shield Yamamura or use her as a shield?", missing_evidence: "Yamamura and Ayanokōji read it differently; she jokes", gate: null, would_resolve: "Her own unguarded account", evidence: ["COTE:Y3V03:spine17:para0387 to COTE:Y3V03:spine17:para0405"], span: {valid_from: "Y3V03", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {question: "What does she feel about having held Kamuro's lot?", missing_evidence: "No reaction shown", gate: null, would_resolve: "Any later mention", evidence: ["COTE:Y2V10:spine17:para0158 to COTE:Y2V10:spine17:para0166"], span: {valid_from: "Y2V10", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {question: "What would she do if Ayanokōji plainly sacrificed the class?", missing_evidence: "No comment by her in the Y3V05 pool scene on the Shiina decision", gate: null, would_resolve: "A class meeting after Y3V05", evidence: ["COTE:Y3V05:spine12:para0338 to COTE:Y3V05:spine12:para0340"], span: {valid_from: "Y3V05", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {question: "What is her family like?", missing_evidence: "One line about her mother, probably invented", gate: null, would_resolve: "Disclosure", evidence: ["COTE:Y3V02:spine15:para0158 to COTE:Y3V02:spine15:para0159"], span: {valid_from: "Y2V09.5", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
```

Use notes. Keep three questions apart whenever Yamamura Miki is involved: what was agreed, whether she could have said no, and whether she can now leave. Morishita usually sees only the first. Her comic accusations about men are not beliefs to be acted on. If a scene needs her to be wise, let her be brief; if it needs her to be funny, let her be exact.
