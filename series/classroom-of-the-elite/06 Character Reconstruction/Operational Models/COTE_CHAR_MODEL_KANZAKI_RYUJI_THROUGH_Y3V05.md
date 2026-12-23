---
title: "Kanzaki Ryūji: reconstruction model through Year 3 Volume 5"
series: "Classroom of the Elite / ようこそ実力至上主義の教室へ"
artifact_type: character_reconstruction_model
status: active_provisional
authority_state: accepted_at_boundary_Y3V05
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
character_id: COTE_CHAR_KANZAKI_RYUJI
source_boundary: Y3V05
model_version: '1.0'
basis_commit: 7e748fb0688baec7d2b4a1b2f84ee46babbae1cb
calibration: NOT_CALIBRATED_BEYOND_Y2SL
validation_status: "Reviewed against the source by a non-author; sealed probe results and limits in COTE_CHARACTER_VALIDATION_RECORD.md"
do_not_use_as_literary_evidence: true
created_at: '2026-12-22'
---

# Kanzaki Ryūji: operational model

Kanzaki Ryūji is the strategist of the class led by Ichinose Honami. The model turns on two forces that pull against each other: an appraisal that settles early when the odds look lost (R01), and an adopted duty to step in (R02). His usual failure lies between them: he looks for a lever instead of bringing people along (R03). Evidence ends at Y3V03. `@Y3V05` returns the last known state with nothing added; it is not an observed state. Read the companion monograph for the argument; this file is for bounded inference only.

```yaml
identity:
  character_id: COTE_CHAR_KANZAKI_RYUJI
  names: {ja: "神崎隆二", romanized: "Kanzaki Ryūji", aliases: ["神崎", "神崎くん", "隆二"]}
  registry_entity_id: null
  monograph: "../../05 Character Monographs/COTE_CHAR_MONOGRAPH_KANZAKI_RYUJI_THROUGH_Y3V05.md"
source_boundary:
  admitted_through: Y3V05
  excluded: ["Y1FF and Y2SL guidebooks: not in the text set and not used", "Y3V04 and Y3V05 contain no named appearance"]
  inspection_lanes: [TEXT]
  interior_access: "Own monologue Y2V08 spine11; close third person Y2V05 spine14, Y2V12.5 spine20, Y3V03 spine17 (brief). Otherwise outside view, chiefly the narration of Ayanokōji Kiyotaka; Horikita Suzune focalizes Y2V04.5 spine16 and Y2V12 spine17; Ayanokōji Atsuomi focalizes V00."
  analyst_exposure: "Y3V05 text searched by name; all named scenes through Y3V03 read"
envelope:
  behavioral_breadth: robust
  temporal_continuity: robust
  relationship_coverage: specific_deep
  motive_access: direct
  ordinary_life: trace
  stress: present
  written_voice: B
  negative_constraints: strong
states:
- id: S-Y1
  selector: "@Y1"
  polity: "POLITY-ICHINOSE (Class B)"
  role: "Trusted right hand and staff officer; in Y1V10 takes on the critic's role in the class vote"
  self_conception: "Supports Ichinose for her command and teamwork; the one who must stop dirty tactics"
  dominant_tensions: ["To Y1V11: trust in the leader against the need to ask her the awkward questions; from Y1V11.5: trust against doubt, voiced to Ryūen and not to her, that she can avoid crises or cut anyone loose"]
  changes_from_prior:
  - {what: "Y1V10: when she promises that nobody will be expelled, tests the promise and the money behind it aloud for the others while already handing over his points; puts a classmate above any rate of interest", change_cause: CONTEXT, evidence: ["COTE:Y1V10:spine17:para0201 to COTE:Y1V10:spine17:para0243"]}
  - {what: "Y1V11.5: first says that being unable to abandon the weak is a great weakness in her", change_cause: CONTEXT, evidence: ["COTE:Y1V11.5:spine14:para0786"]}
  - {what: "Moves from childhood distance to chosen involvement with others", change_cause: DEVELOPMENT, evidence: ["COTE:Y2V08:spine11:para0045 to COTE:Y2V08:spine11:para0047"]}
  span: {valid_from: "Y1V02", valid_until: "Y2V01", closed_by: "Y2V02", evidence_through: "Y2V08"}
- id: S-Y2
  selector: "@Y2"
  polity: "POLITY-ICHINOSE (falls from B to D during the year)"
  role: "In Y2V05 lone dissenter; from Y2V07 organizer of a small reform group; in Y2V12.5 demoralized representative"
  self_conception: "Someone who must act though unsuited to it; after the Y2V05 vote, someone without the ability to change the class"
  dominant_tensions: ["Class A against a class that will not discuss sacrifice", "Need for allies against habit of deciding first", "Debt to Ayanokōji Kiyotaka against his being the enemy"]
  changes_from_prior:
  - {what: "Private doubt becomes public dissent", change_cause: CONTEXT, evidence: ["COTE:Y1V11.5:spine14:para0786", "COTE:Y2V05:spine14:para0019 to COTE:Y2V05:spine14:para0028"]}
  - {what: "Learns that others share his doubt and begins to recruit and accept correction", change_cause: DEVELOPMENT, evidence: ["COTE:Y2V07:spine12:para0352 to COTE:Y2V07:spine12:para0383", "COTE:Y2V09:spine14:para0424 to COTE:Y2V09:spine14:para0434"]}
  - {what: "Origin of the maxim about unused power is disclosed; it was already in use in Year 1", change_cause: REVEALED_NOT_NEW, evidence: ["COTE:Y1V10:spine17:para0207", "COTE:Y2V08:spine11:para0035 to COTE:Y2V08:spine11:para0044"]}
  - {what: "Returns to managed votes and silencing after the final-exam defeat", change_cause: REVERSAL, evidence: ["COTE:Y2V12.5:spine20:para0604 to COTE:Y2V12.5:spine20:para0611", "COTE:Y2V12.5:spine20:para0822"]}
  span: {valid_from: "Y2V02", valid_until: "Y2V12.5", closed_by: "Y3V01", evidence_through: "Y2V12.5"}
- id: S-Y3V04
  selector: "@Y3V04"
  polity: "POLITY-ICHINOSE (Class D when last seen; first in the survival game)"
  role: "In Y3V03: field organizer under Ichinose's remote command and Ayanokōji's delegated command; last guard"
  self_conception: "In Y3V03 says nobody in the class argues with the leader any more; feels Class A still out of reach"
  dominant_tensions: ["Compliance against unanswered doubt about the alliance"]
  changes_from_prior:
  - {what: "Open opposition gives way to question-then-comply; cause among trust, fear and fatigue not disclosed", change_cause: RELATIONSHIP, evidence: ["COTE:Y2V12.5:spine20:para0903 to COTE:Y2V12.5:spine20:para0907", "COTE:Y3V03:spine18:para0133", "COTE:Y3V03:spine18:para0173"]}
  span: {valid_from: "Y3V01", valid_until: null, closed_by: null, evidence_through: "Y3V03"}
- id: S-Y3V05
  selector: "@Y3V05"
  polity: "POLITY-ICHINOSE"
  role: UNKNOWN
  self_conception: UNKNOWN
  dominant_tensions: ["LIMITATION: not named in Y3V04 or Y3V05; carry forward S-Y3V04 as last known only"]
  changes_from_prior: []
  span: {valid_from: "Y3V05", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
history:
- {id: H01, event: "As a child, judges a cornered boy to be lying, urges him to apologize or kneel, and does not intervene; Ishigami rescues the boy by calling adults", occurred: "childhood, before enrolment", disclosed: "Y2V08 (own account), V00 (scene)", known_to_character: "knows; his account omits Ishigami's name and rebuke", evidence: ["COTE:Y2V08:spine11:para0008 to COTE:Y2V08:spine11:para0031", "COTE:V00:spine56:para0042 to COTE:V00:spine56:para0167"], span: {valid_from: "childhood", valid_until: null, closed_by: null, evidence_through: "V00"}}
- {id: H02, event: "Ayanokōji Atsuomi tells him that having power and not using it is folly", occurred: "same day as H01", disclosed: "Y2V08, V00; quoted back by Ichinose in Y1V10", known_to_character: "knows the words; does not know they were said to secure his father's investment", evidence: ["COTE:V00:spine59:para0004 to COTE:V00:spine59:para0013", "COTE:Y2V08:spine11:para0035 to COTE:Y2V08:spine11:para0044", "COTE:Y1V10:spine17:para0207"], span: {valid_from: "childhood", valid_until: null, closed_by: null, evidence_through: "V00"}}
- {id: H03, event: "Takes on the role of class critic (offered or asked: not told), receives the votes, is expelled and bought back as planned", occurred: "Y1V10", disclosed: "Y1V10", known_to_character: "knows", evidence: ["COTE:Y1V10:spine18:para0844"], span: {valid_from: "Y1V10", valid_until: null, closed_by: null, evidence_through: "Y1V10"}}
- {id: H04, event: "Votes alone for expulsion over nine ballots, offers himself, yields", occurred: "Y2V05", disclosed: "Y2V05", known_to_character: "knows", evidence: ["COTE:Y2V05:spine14:para0005 to COTE:Y2V05:spine14:para0177"], span: {valid_from: "Y2V05", valid_until: null, closed_by: null, evidence_through: "Y2V05"}}
- {id: H05, event: "Finds in Himeno Yuki a fellow doubter and starts a reform group", occurred: "Y2V07 to Y2V09", disclosed: "Y2V07, Y2V09", known_to_character: "knows", evidence: ["COTE:Y2V07:spine12:para0322 to COTE:Y2V07:spine12:para0388", "COTE:Y2V09:spine14:para0312 to COTE:Y2V09:spine14:para0316"], span: {valid_from: "Y2V07", valid_until: null, closed_by: null, evidence_through: "Y2V09"}}
- {id: H06, event: "Begs Horikita Suzune for the final-exam win and loses", occurred: "Y2V12", disclosed: "Y2V12", known_to_character: "knows; first conceals it from classmates; Ichinose finds out", evidence: ["COTE:Y2V12:spine17:para0069 to COTE:Y2V12:spine17:para0163", "COTE:Y2V12.5:spine20:para0884 to COTE:Y2V12.5:spine20:para0901"], span: {valid_from: "Y2V12", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}}
- {id: H07, event: "Accepts the alliance under Ayanokōji's command and survives as last guard; class finishes first", occurred: "Y3V03", disclosed: "Y3V03, Y3V04", known_to_character: "knows the alliance; not shown to know that Ayanokōji invited the ambush that made it necessary", evidence: ["COTE:Y3V03:spine18:para0085 to COTE:Y3V03:spine18:para0091", "COTE:Y3V03:spine18:para0171 to COTE:Y3V03:spine18:para0196", "COTE:Y3V03:spine21:para0014", "COTE:Y3V03:spine21:para0265 to COTE:Y3V03:spine21:para0267", "COTE:Y3V04:spine12:para0149"], span: {valid_from: "Y3V03", valid_until: null, closed_by: null, evidence_through: "Y3V04"}}
motives:
- id: M01
  motive: "Bring the class to Class A"
  protected_interest: "The class's future; not being beaten"
  basis: SELF_REPORT
  yields_to: ["R01 when he judges the odds gone: then rescue of as many individuals as possible"]
  span: {valid_from: "Y2V07", valid_until: null, closed_by: null, evidence_through: "Y2V12"}
  evidence: ["COTE:Y2V07:spine12:para0342", "COTE:Y2V07:spine12:para0380", "COTE:Y2V12:spine17:para0117"]
- id: M02
  motive: "Not to be the one who had the power and did nothing"
  protected_interest: "Self-respect founded on the maxim"
  basis: SELF_REPORT
  yields_to: ["Exhaustion of hope (Y2V12.5 classroom silence)"]
  span: {valid_from: "childhood", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}
  evidence: ["COTE:Y2V08:spine11:para0036 to COTE:Y2V08:spine11:para0047", "COTE:Y1V10:spine17:para0207", "COTE:Y2V12.5:spine12:para0346 to COTE:Y2V12.5:spine12:para0347"]
- id: M03
  motive: "Support Ichinose Honami, and shield her from outsiders"
  protected_interest: "The leader and the order she created"
  basis: ENACTED
  yields_to: ["Belief that her course is losing: he then works around her, though not against her person"]
  span: {valid_from: "Y1V02", valid_until: null, closed_by: null, evidence_through: "Y2V09"}
  evidence: ["COTE:Y1V09:spine16:para0896", "COTE:Y2V08:spine11:para0047", "COTE:Y2V09:spine16:para0097 to COTE:Y2V09:spine16:para0105"]
- id: M04
  motive: "To have doubt treated as normal"
  protected_interest: "Judgment that is not suppressed by goodwill"
  basis: SELF_REPORT
  yields_to: ["Y3V03: accepts that opposition has ended"]
  span: {valid_from: "Y2V05", valid_until: null, closed_by: null, evidence_through: "Y3V03"}
  evidence: ["COTE:Y2V05:spine14:para0028", "COTE:Y2V05:spine14:para0043", "COTE:Y2V09:spine14:para0140", "COTE:Y2V09:spine14:para0312", "COTE:Y3V03:spine18:para0173"]
rules:
- id: R01
  revises: null
  trigger: "He sees a side, usually his own or one he is helping, that he expects to lose"
  appraisal: "The loss is visible, so pay early while paying still buys something"
  competing_priorities: ["M01", "M02", "pride"]
  winning_priority: "Limiting the loss, unless M02 forces a last attempt"
  response_family: ["states the odds, sometimes as a ratio", "urges compromise or apology", "proposes saving part (points, transfer)", "asks for a concession and bows"]
  excludes: ["cheering people on without grounds", "bluffing confidence to classmates about winning", "prolonging a fight for honour alone"]
  counterconditions: ["An ally shares the risk (Y2V07)", "He believes shock can still change the group (Y2V05)", "A dated concrete alternative is offered (Y2V12.5)"]
  alternatives: ["Simple pessimism", "A strategist's ordinary risk control", "Avoidance of conflict carried over from childhood"]
  characteristic_error: "Treats a probable loss as certain, and underrates the people who would fight it"
  relationship_scope: general
  mode: MIXED
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["V00 advice to kneel early", "Y1V02 advice to accept compromise", "Y2V07 transfer plan", "Y2V12 plea to Horikita", "Y2V12.5 points plan"]
  evidence: ["COTE:V00:spine56:para0046", "COTE:V00:spine56:para0066", "COTE:Y1V02:spine38:para0231 to COTE:Y1V02:spine38:para0232", "COTE:Y2V07:spine11:para0806 to COTE:Y2V07:spine11:para0810", "COTE:Y2V12:spine17:para0069 to COTE:Y2V12:spine17:para0095", "COTE:Y2V12.5:spine20:para0818 to COTE:Y2V12.5:spine20:para0820"]
  counterevidence: ["COTE:Y2V05:spine14:para0086 to COTE:Y2V05:spine14:para0132", "COTE:Y1V02:spine38:para0248 to COTE:Y1V02:spine38:para0249", "COTE:Y1V10:spine17:para0238", "COTE:Y1V11:spine16:para0090", "COTE:Y2V09:spine16:para0105"]
  disconfirmed_by: "Scenes where he judges the odds lost and, without an ally or alternative, publicly insists on fighting on"
  span: {valid_from: "childhood", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}
  tests: []
- id: R02
  revises: null
  trigger: "A wrong or danger he thinks he could affect, where standing aside would be easy"
  appraisal: "Having the ability and not using it is folly"
  competing_priorities: ["old preference for distance", "R01"]
  winning_priority: "Stepping in, in a limited and practical form"
  response_family: ["does unasked legwork", "steps physically or verbally between people", "confronts the source alone, after tracing the matter himself; sets out the evidence, does not let a vague denial pass, and asks who gave the order", "takes the unpopular role himself"]
  excludes: ["claiming that it does not concern him, as he did in childhood", "advertising his help"]
  counterconditions: ["The risk belongs to another class (Ryūen at the camp, Y1V08)", "Hope is spent (Y2V12.5 classroom)", "Ishigami is involved: he keeps away"]
  alternatives: ["Loyalty to Ichinose explains the Year 1 cases without the maxim", "Duty of a class officer"]
  characteristic_error: "Turns helping a person into controlling a situation"
  relationship_scope: general
  mode: MIXED
  support_class: STRONG_GENERALIZATION
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y1V02 posters and evidence search", "Y1V04 intervention against Katsuragi", "Y1V09 confronting Hashimoto", "Y1V10 taking on the critic's role", "Y2V09 stepping before Ryūen"]
  evidence: ["COTE:Y1V02:spine28:para0024 to COTE:Y1V02:spine28:para0025", "COTE:Y1V04:spine13:para0604 to COTE:Y1V04:spine13:para0606", "COTE:Y1V09:spine12:para0392 to COTE:Y1V09:spine12:para0416", "COTE:Y1V09:spine12:para0419 to COTE:Y1V09:spine12:para0443", "COTE:Y1V10:spine18:para0844", "COTE:Y2V09:spine16:para0097 to COTE:Y2V09:spine16:para0105", "COTE:Y2V08:spine11:para0037 to COTE:Y2V08:spine11:para0046"]
  counterevidence: ["COTE:V00:spine56:para0044", "COTE:V00:spine56:para0142", "COTE:Y1V08:spine11:para0581", "COTE:Y2V12.5:spine12:para0346 to COTE:Y2V12.5:spine12:para0347"]
  disconfirmed_by: "Repeated indifference after Year 1 to wrongs within easy reach, with hope intact"
  span: {valid_from: "Y1V02", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}
  tests: []
- id: R03
  revises: null
  trigger: "The group or leader will not move, and he does not expect his own words to move them"
  appraisal: "There must be one point that moves everything"
  competing_priorities: ["openness toward Ichinose", "patient persuasion"]
  winning_priority: "Finding and pulling the lever"
  response_family: ["asks a trusted outsider to speak", "uses a veto or deadline", "discloses something costly as pressure, which can amount to a threat (Himeno calls it one in Y2V07 and he does not deny it)", "arranges who will be in the room"]
  excludes: ["a slow campaign of personal warmth", "slander or physical coercion", "admitting beforehand that a meeting or an audience has been arranged (his veto in Y2V05, by contrast, is declared openly)"]
  counterconditions: ["Hamaguchi or Watanabe objects: he usually yields to the correction", "Hope lost entirely: he goes silent instead"]
  alternatives: ["Lack of practice in speaking (Ayanokōji's reading)", "Realistic assessment of a class that always follows Ichinose"]
  characteristic_error: "Has decided before he asks, so invitations sound like tests"
  relationship_scope: general
  mode: STRATEGIC_DOMINANT
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y2V02 request to Ayanokōji", "Y2V05 veto and self-expulsion offer", "Y2V07 disclosure to Himeno", "Y2V10 objection timed for Ayanokōji's room", "Y2V12.5 selected meeting"]
  evidence: ["COTE:Y2V02:spine15:para0034 to COTE:Y2V02:spine15:para0047", "COTE:Y2V05:spine14:para0086 to COTE:Y2V05:spine14:para0117", "COTE:Y2V07:spine12:para0297 to COTE:Y2V07:spine12:para0314", "COTE:Y2V10:spine15:para0155 to COTE:Y2V10:spine15:para0164", "COTE:Y2V12.5:spine20:para0604 to COTE:Y2V12.5:spine20:para0611"]
  counterevidence: ["COTE:Y2V09:spine14:para0424 to COTE:Y2V09:spine14:para0434", "COTE:Y2V09:spine14:para0469 to COTE:Y2V09:spine14:para0473", "COTE:Y2V10:spine15:para0155 to COTE:Y2V10:spine15:para0161"]
  disconfirmed_by: "He raises a serious disagreement with Ichinose first, directly and without prior arrangement, as his normal course"
  span: {valid_from: "Y2V02", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}
  tests: []
- id: R04
  revises: null
  trigger: "A sacrifice seems necessary to change or save the group"
  appraisal: "He may not ask of others what he will not put up himself"
  competing_priorities: ["own standing", "own place at the school"]
  winning_priority: "Offering his own position, reputation or dignity"
  response_family: ["takes on the hated role (Y1V10, with the buy-back already arranged; whether he offered or was asked is not told)", "names himself for expulsion", "humiliates himself to ask"]
  excludes: ["naming a particular weaker classmate for expulsion", "saving only himself"]
  counterconditions: ["He asks Ichinose whether she would accept a useful expulsion (Y2V12.5): under despair he does test someone else"]
  alternatives: ["Pressure tactic: the class could never choose a victim, so the offer forces its hand", "Low value placed on his own standing"]
  characteristic_error: "Offers what is his and then also what is not, such as Ichinose's credit"
  relationship_scope: general
  mode: ACUTE_STRESS
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y1V10", "Y2V05", "Y2V12"]
  evidence: ["COTE:Y1V10:spine18:para0844", "COTE:Y2V05:spine14:para0113 to COTE:Y2V05:spine14:para0117", "COTE:Y2V12:spine17:para0080 to COTE:Y2V12:spine17:para0088", "COTE:Y2V12:spine17:para0117"]
  counterevidence: ["COTE:Y2V07:spine12:para0299 to COTE:Y2V07:spine12:para0302", "COTE:Y2V12.5:spine20:para0725"]
  disconfirmed_by: "He nominates a specific classmate while keeping himself out of the pool"
  span: {valid_from: "Y1V10", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}
  tests: []
- id: R05
  revises: null
  trigger: "Someone shows him he has overstepped, startled or used them"
  appraisal: "The criticism is a fact like any other"
  competing_priorities: ["pride", "the argument he was making"]
  winning_priority: "Acknowledging it"
  response_family: ["short apology, often with a bow", "names the fault in himself", "withdraws or lets the talk go on"]
  excludes: ["sulking retaliation", "long self-justification to a friend"]
  counterconditions: ["Class morale or his own humiliation is at stake: he first conceals or explains (Y2V12.5 corridor)", "In despair he overrides the objector (Watanabe, Y2V12.5)"]
  alternatives: ["Courtesy learned in a business family", "A way of ending an uncomfortable talk"]
  characteristic_error: "Apologizes for the manner and repeats the method"
  relationship_scope: general
  mode: ORDINARY_DOMINANT
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y1V03 camp visit", "Y1V04.5 pool", "Y2V02 mall and store", "Y2V10 room", "Y2V12 gym", "Y2V12.5 corridor"]
  evidence: ["COTE:Y1V03:spine21:para0058", "COTE:Y1V04.5:spine29:para0067", "COTE:Y2V02:spine11:para0465", "COTE:Y2V02:spine15:para0045 to COTE:Y2V02:spine15:para0047", "COTE:Y2V10:spine15:para0175", "COTE:Y2V12:spine13:para0705 to COTE:Y2V12:spine13:para0709", "COTE:Y2V12.5:spine20:para0901"]
  counterevidence: ["COTE:Y2V12.5:spine20:para0822", "COTE:Y2V12.5:spine20:para0885 to COTE:Y2V12.5:spine20:para0895"]
  disconfirmed_by: "Repeated refusal to concede a clear fault to someone he respects"
  span: {valid_from: "Y1V03", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}
  tests: []
- id: R06
  revises: null
  trigger: "At Y3: Ichinose has decided a course he doubts"
  appraisal: "She is the leader; resistance no longer has a place, but the reason should still be known"
  competing_priorities: ["M04", "wariness of her since the corridor"]
  winning_priority: UNKNOWN
  response_family: ["sends or asks one pointed question", "complies and works conscientiously", "asks the outsider privately why"]
  excludes: ["open revolt before the class", "careless or token execution"]
  counterconditions: ["UNKNOWN: no Y3 case where compliance visibly fails"]
  alternatives: ["Restored trust", "Fear after Y2V12.5", "Resignation", "Confidence in Ayanokōji's ability"]
  characteristic_error: "Settles for a partial answer"
  relationship_scope: [COTE_CHAR_ICHINOSE_HONAMI, COTE_CHAR_AYANOKOJI_KIYOTAKA]
  mode: STRATEGIC_DOMINANT
  support_class: BOUNDED_EXTRAPOLATION
  maturity: OBSERVED
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y3V03 alliance"]
  evidence: ["COTE:Y3V03:spine18:para0085 to COTE:Y3V03:spine18:para0094", "COTE:Y3V03:spine18:para0133", "COTE:Y3V03:spine18:para0173 to COTE:Y3V03:spine18:para0196", "COTE:Y3V03:spine20:para0317 to COTE:Y3V03:spine20:para0319"]
  counterevidence: []
  disconfirmed_by: "He organizes against an Ichinose decision in Year 3, or states plainly why he stopped"
  span: {valid_from: "Y3V03", valid_until: null, closed_by: null, evidence_through: "Y3V03"}
  tests: []
- id: R07
  revises: null
  trigger: "Unknown people or intentions close to something he must protect"
  appraisal: "Good faith has to be tested before it is relied on"
  competing_priorities: ["courtesy", "need for allies"]
  winning_priority: "Testing, then trusting once a condition is met"
  response_family: ["lists ways it could be a trap", "asks for a pledge", "states his doubt to the person's face"]
  excludes: ["pretending to trust", "deceiving them about his doubt"]
  counterconditions: ["Ichinose herself is the one in doubt from outside attack: he chooses belief (Y1V09)", "An order from Ichinose settles it (Y3V03)"]
  alternatives: ["Ordinary staff-officer caution"]
  characteristic_error: "Offends the people he is trying to recruit"
  relationship_scope: general
  mode: STRATEGIC_DOMINANT
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y1V11.5 Hashimoto", "Y2V02 Ayanokōji", "Y2V09 secrecy pledge", "Y3V03 approach of Class C (real doubt, but the threat to shoot is a bluff: Ichinose had already told him not to fire first, COTE:Y3V03:spine18:para0094)"]
  evidence: ["COTE:Y1V11.5:spine14:para0748", "COTE:Y2V02:spine11:para0452 to COTE:Y2V02:spine11:para0457", "COTE:Y2V09:spine14:para0074 to COTE:Y2V09:spine14:para0100", "COTE:Y3V03:spine18:para0062 to COTE:Y3V03:spine18:para0085"]
  counterevidence: ["COTE:Y1V09:spine12:para0398 to COTE:Y1V09:spine12:para0400"]
  disconfirmed_by: "He repeatedly takes strangers at their word on class matters"
  span: {valid_from: "Y1V11.5", valid_until: null, closed_by: null, evidence_through: "Y3V03"}
  tests: []
knowledge:
- {id: K01, proposition: "Ayanokōji Kiyotaka is the son of Ayanokōji Atsuomi", state: knows, route: "told and confirmed in a meeting", from: "Sakayanagi Arisu", false_belief: false, evidence: ["COTE:Y2V08:spine16:para0408 to COTE:Y2V08:spine16:para0417"], span: {valid_from: "Y2V08", valid_until: null, closed_by: null, evidence_through: "Y2V08"}}
- {id: K02, proposition: "Atsuomi spoke to him out of concern for his growth", state: believes, route: "own childhood impression", from: "Ayanokōji Atsuomi", false_belief: true, evidence: ["COTE:V00:spine59:para0009 to COTE:V00:spine59:para0013", "COTE:Y2V08:spine11:para0044"], span: {valid_from: "childhood", valid_until: null, closed_by: null, evidence_through: "V00"}}
- {id: K03, proposition: "Ichinose was unhappy over love for Ayanokōji", state: knows, route: "karaoke meeting; had not noticed", from: "Himeno, Amikura Mako, Ayanokōji", false_belief: false, evidence: ["COTE:Y2V09:spine14:para0222", "COTE:Y2V09:spine14:para0237 to COTE:Y2V09:spine14:para0260"], span: {valid_from: "Y2V09", valid_until: null, closed_by: null, evidence_through: "Y2V09"}}
- {id: K04, proposition: "The White Room exists and what it is", state: UNKNOWN, route: "Sakayanagi leaves it out when she speaks to him", from: null, false_belief: false, evidence: ["COTE:Y2V08:spine16:para0410", "COTE:Y2V08:spine16:para0437"], span: {valid_from: "Y2V08", valid_until: null, closed_by: null, evidence_through: "Y2V08"}}
- {id: K05, proposition: "Ayanokōji let his class be ambushed in order to force the alliance", state: "not shown to know; suspects the stated gain is insufficient", route: "own reasoning", from: null, false_belief: false, evidence: ["COTE:Y3V03:spine18:para0181 to COTE:Y3V03:spine18:para0183", "COTE:Y3V03:spine21:para0265 to COTE:Y3V03:spine21:para0267"], span: {valid_from: "Y3V03", valid_until: null, closed_by: null, evidence_through: "Y3V03"}}
relationships:
- id: D01
  toward: COTE_CHAR_ICHINOSE_HONAMI
  trust: "High in her person and command; low in her prospects during Y2; after Y2V12.5 mixed with fear"
  leverage_and_dependence: "The class follows her, so he depends on her agreement"
  disclosure: "Argues policy with her openly; withholds his despair and his plans to organise, and takes those to others first; fully direct in Y2V12.5"
  refusal_capacity: "Can be stopped by a word from her in public"
  modifies: ["R07: he chooses belief when outsiders attack her", "R03: she is the usual target of the lever", "R06"]
  span: {valid_from: "Y1V09", valid_until: null, closed_by: null, evidence_through: "Y3V03"}
  evidence: ["COTE:Y1V09:spine12:para0396 to COTE:Y1V09:spine12:para0400", "COTE:Y2V02:spine11:para0463 to COTE:Y2V02:spine11:para0466", "COTE:Y2V10:spine15:para0161", "COTE:Y2V12.5:spine20:para0884 to COTE:Y2V12.5:spine20:para0907", "COTE:Y3V03:spine18:para0173"]
- id: D02
  toward: COTE_CHAR_AYANOKOJI_KIYOTAKA
  trust: "Suspicion in Y2V02, gratitude in Y2V08, enmity in Y2V12.5; high regard for ability throughout Y2 and Y3"
  leverage_and_dependence: "Repeatedly asks him for help or restraint; owes him"
  disclosure: "Unusually open"
  refusal_capacity: "Accepts refusals with an apology"
  modifies: ["R01: his presence alone makes the odds look lost", "R05"]
  span: {valid_from: "Y2V02", valid_until: null, closed_by: null, evidence_through: "Y3V03"}
  evidence: ["COTE:Y2V07:spine11:para0815 to COTE:Y2V07:spine11:para0824", "COTE:Y2V08:spine11:para0049", "COTE:Y2V08:spine16:para0411 to COTE:Y2V08:spine16:para0417", "COTE:Y2V12:spine17:para0091 to COTE:Y2V12:spine17:para0095", "COTE:Y2V12.5:spine20:para0763 to COTE:Y2V12.5:spine20:para0770", "COTE:Y3V03:spine18:para0186"]
- id: D03
  toward: COTE_CHAR_HIMENO_YUKI
  trust: "Ordinary classmate until Y2V07; counted ally from Y2V09"
  leverage_and_dependence: "Needs her as proof that he is not alone; in Y2V12.5 counts on her vote"
  disclosure: "Told her he might leave the class"
  refusal_capacity: "Accepts her declining company"
  modifies: ["R03: tends to answer for her"]
  span: {valid_from: "Y2V07", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}
  evidence: ["COTE:Y2V07:spine12:para0199", "COTE:Y2V07:spine12:para0297 to COTE:Y2V07:spine12:para0388", "COTE:Y2V09:spine14:para0470 to COTE:Y2V09:spine14:para0472", "COTE:Y2V09:spine14:para0657 to COTE:Y2V09:spine14:para0659", "COTE:Y2V12.5:spine12:para0341 to COTE:Y2V12.5:spine12:para0347", "COTE:Y2V12.5:spine20:para0609"]
- id: D04
  toward: COTE_CHAR_HAMAGUCHI
  trust: "High from Y2V09, when Kanzaki says that Hamaguchi had privately kept an eye on him during his isolation at the unanimous vote of Y2V05"
  leverage_and_dependence: "Accepts his correction"
  disclosure: "Open on class matters"
  refusal_capacity: "Yields when stopped"
  modifies: ["R03 and R05: correction works"]
  span: {valid_from: "Y2V09", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}
  evidence: ["COTE:Y2V09:spine14:para0358", "COTE:Y2V09:spine14:para0428 to COTE:Y2V09:spine14:para0434", "COTE:Y2V09:spine14:para0471 to COTE:Y2V09:spine14:para0473", "COTE:Y2V12.5:spine20:para0609"]
- id: D05
  toward: "Shibata Sō"
  trust: "Ordinary comradeship; no confidence in his judgment"
  leverage_and_dependence: "None evident"
  disclosure: "Low"
  refusal_capacity: "In Y2V12.5 overrides him when frightened"
  modifies: ["R05 weakens"]
  span: {valid_from: "Y1V04.5", valid_until: null, closed_by: null, evidence_through: "Y3V03"}
  evidence: ["COTE:Y1V08:spine13:para0254 to COTE:Y1V08:spine13:para0259", "COTE:Y2V05:spine14:para0016 to COTE:Y2V05:spine14:para0027", "COTE:Y2V12.5:spine20:para0640 to COTE:Y2V12.5:spine20:para0662", "COTE:Y3V03:spine18:para0166"]
- id: D06
  toward: COTE_CHAR_ISHIGAMI_KYO
  trust: "Respects genius, dislikes and avoids him"
  leverage_and_dependence: "Feels never to have been noticed"
  disclosure: "Hides how he knows him"
  refusal_capacity: "Refuses involvement outright"
  modifies: ["R02: does not step in"]
  span: {valid_from: "childhood", valid_until: null, closed_by: null, evidence_through: "V00"}
  evidence: ["COTE:V00:spine56:para0088 to COTE:V00:spine56:para0152", "COTE:Y2V04.5:spine16:para0537", "COTE:Y2V04.5:spine16:para0582 to COTE:Y2V04.5:spine16:para0607", "COTE:Y2V08:spine16:para0432 to COTE:Y2V08:spine16:para0448"]
- id: D07
  toward: COTE_CHAR_AYANOKOJI_ATSUOMI
  trust: "Reverent, from one real conversation"
  leverage_and_dependence: "Source of his guiding maxim"
  disclosure: "UNKNOWN beyond the childhood exchange"
  refusal_capacity: UNKNOWN
  modifies: ["R02 origin"]
  span: {valid_from: "childhood", valid_until: null, closed_by: null, evidence_through: "Y3V03"}
  evidence: ["COTE:V00:spine59:para0012 to COTE:V00:spine59:para0013", "COTE:Y2V08:spine16:para0411 to COTE:Y2V08:spine16:para0422", "COTE:Y3V03:spine18:para0184 to COTE:Y3V03:spine18:para0186"]
- id: D08
  toward: COTE_CHAR_RYUEN_KAKERU
  trust: "None"
  leverage_and_dependence: "Opponent whose methods he will not call victory"
  disclosure: "States his contempt"
  refusal_capacity: "Stands up to him"
  modifies: ["R02 strengthened"]
  span: {valid_from: "Y1V03", valid_until: null, closed_by: null, evidence_through: "Y2V09"}
  evidence: ["COTE:Y1V03:spine31:para0092", "COTE:Y1V11.5:spine14:para0765 to COTE:Y1V11.5:spine14:para0793", "COTE:Y2V09:spine16:para0098 to COTE:Y2V09:spine16:para0105"]
ordinary_life:
- id: P01
  item: "Quiet over noise"
  category: EXPLICIT_PREFERENCE
  audience_and_constraint: "Said to Ayanokōji on a group outing; borne out when he leaves the bath contest"
  occurrences: ["Y1V04.5", "Y1V08"]
  evidence: ["COTE:Y1V04.5:spine29:para0073", "COTE:Y1V08:spine13:para0254 to COTE:Y1V08:spine13:para0259"]
  span: {valid_from: "Y1V04.5", valid_until: null, closed_by: null, evidence_through: "Y1V08"}
- id: P02
  item: "Joins classmates' leisure when included"
  category: ACCOMMODATION
  audience_and_constraint: "Pool with Ichinose and Shibata; lunch at her invitation"
  occurrences: ["Y1V04.5", "Y1V11"]
  evidence: ["COTE:Y1V04.5:spine29:para0066 to COTE:Y1V04.5:spine29:para0070", "COTE:Y1V11:spine16:para0028 to COTE:Y1V11:spine16:para0033"]
  span: {valid_from: "Y1V04.5", valid_until: null, closed_by: null, evidence_through: "Y1V11"}
- id: P03
  item: "Takes the lead in serving a shared camp meal"
  category: SITUATIONAL_CHOICE
  audience_and_constraint: "Survival exam with an allied class"
  occurrences: ["Y3V03"]
  evidence: ["COTE:Y3V03:spine18:para0167"]
  span: {valid_from: "Y3V03", valid_until: null, closed_by: null, evidence_through: "Y3V03"}
- id: P04
  item: "Food tastes, hobbies, sleep, present family contact"
  category: UNKNOWN
  audience_and_constraint: "Never shown"
  occurrences: []
  evidence: []
  span: {valid_from: "Y1V02", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
written_speech:
- id: V01
  recipient_or_mode: "Peers, ordinary and strategic"
  self_reference: "俺"
  address: "Bare surname; おまえ"
  register: "Plain, complete, declarative; concession (確かに, もちろん) then turn (だが, しかし); 悪いが before a refusal; ratios for likelihood"
  under_stress: "Shorter clauses, hesitation dots, repetition; one shouted exception"
  would_be_wrong: ["given names", "slang or teasing at length", "flattery", "ready comforting phrases", "polite です/ます to classmates"]
  written_voice: B
  voice_permission: VOICE_REGISTER_ONLY
  evidence: ["COTE:Y1V02:spine30:para0016", "COTE:Y2V09:spine14:para0074", "COTE:Y2V09:spine14:para0140", "COTE:Y2V09:spine14:para0145", "COTE:Y2V12.5:spine20:para0737", "COTE:Y2V12.5:spine20:para0859", "COTE:Y3V03:spine18:para0166", "COTE:Y3V03:spine18:para0181 to COTE:Y3V03:spine18:para0195", "COTE:Y2V07:spine12:para0342"]
  span: {valid_from: "Y1V02", valid_until: null, closed_by: null, evidence_through: "Y3V03"}
- id: V02
  recipient_or_mode: "Admired adult, in childhood"
  self_reference: "僕"
  address: "In Y2V08 refers to him as 綾小路先生"
  register: "Polite, brief, hesitant"
  under_stress: "Averts his eyes"
  would_be_wrong: ["俺 to Atsuomi in the childhood scene"]
  written_voice: C
  voice_permission: VOICE_PARAPHRASE_ONLY
  evidence: ["COTE:V00:spine59:para0004 to COTE:V00:spine59:para0012", "COTE:Y2V08:spine16:para0413"]
  span: {valid_from: "childhood", valid_until: null, closed_by: null, evidence_through: "V00"}
- id: V03
  recipient_or_mode: "Interior monologue"
  self_reference: "俺"
  address: "None"
  register: "Spare short sentences; harsher judgments than he speaks aloud"
  under_stress: UNKNOWN
  would_be_wrong: ["naming his feeling as guilt", "naming Ishigami in the memory"]
  written_voice: C
  voice_permission: VOICE_PARAPHRASE_ONLY
  evidence: ["COTE:Y2V08:spine11:para0002 to COTE:Y2V08:spine11:para0050"]
  span: {valid_from: "Y2V08", valid_until: null, closed_by: null, evidence_through: "Y2V08"}
abilities:
- {id: A01, capacity: "Inference from incomplete reports; positional and risk judgment", demonstrated: true, limits: "Overrates certainty of loss; outreasoned by Ayanokōji", willingness: "Uses it readily", evidence: ["COTE:Y1V02:spine30:para0012 to COTE:Y1V02:spine30:para0016", "COTE:Y1V03:spine31:para0083", "COTE:Y1V03:spine31:para0104", "COTE:Y3V03:spine19:para0202 to COTE:Y3V03:spine19:para0207"], span: {valid_from: "Y1V02", valid_until: null, closed_by: null, evidence_through: "Y3V03"}}
- {id: A02, capacity: "Academic and athletic strength", demonstrated: true, limits: "Fighting skill rests on his father's boast and is never shown in use", willingness: "Rejects hitting as a solution", evidence: ["COTE:Y1V05:spine26:para0045", "COTE:Y2V11:spine13:para0124 to COTE:Y2V11:spine13:para0125", "COTE:Y3V01:spine18:para0366", "COTE:V00:spine56:para0142", "COTE:V00:spine57:para0017 to COTE:V00:spine57:para0019"], span: {valid_from: "Y1V05", valid_until: null, closed_by: null, evidence_through: "Y3V01"}}
- {id: A03, capacity: "Persuading a group", demonstrated: false, limits: "Speech lags thought; leaves openings; tone provokes", willingness: "Tries from duty, knowing it does not suit him", evidence: ["COTE:Y2V05:spine14:para0031", "COTE:Y2V05:spine14:para0085", "COTE:Y2V09:spine14:para0164 to COTE:Y2V09:spine14:para0166", "COTE:Y2V10:spine15:para0175"], span: {valid_from: "Y2V05", valid_until: null, closed_by: null, evidence_through: "Y2V10"}}
- {id: A04, capacity: "Reading others' feelings", demonstrated: false, limits: "Misses Ichinose's low spirits and Himeno's doubt until told", willingness: "Interested once it bears on the class", evidence: ["COTE:Y2V07:spine12:para0352", "COTE:Y2V09:spine14:para0222 to COTE:Y2V09:spine14:para0242"], span: {valid_from: "Y2V07", valid_until: null, closed_by: null, evidence_through: "Y2V09"}}
stress:
- {load: "Unmoved class in the unanimous vote", observed_change: "Anger, threats against the clock, then silence and yielding", recovery: "About two volumes; begins with Himeno's outburst", singular: false, evidence: ["COTE:Y2V05:spine14:para0019 to COTE:Y2V05:spine14:para0028", "COTE:Y2V05:spine14:para0086", "COTE:Y2V05:spine14:para0132", "COTE:Y2V05:spine14:para0172 to COTE:Y2V05:spine14:para0175", "COTE:Y2V07:spine12:para0388"], span: {valid_from: "Y2V05", valid_until: "Y2V07", closed_by: "Y2V07", evidence_through: "Y2V07"}}
- {load: "Final exam judged lost because Ayanokōji is waiting", observed_change: "Begs, passes his turns, does not hear the result", recovery: "Not in that exam; numb in class, angry two weeks later", singular: true, evidence: ["COTE:Y2V12:spine17:para0069 to COTE:Y2V12:spine17:para0095", "COTE:Y2V12:spine17:para0155 to COTE:Y2V12:spine17:para0163", "COTE:Y2V12.5:spine12:para0346 to COTE:Y2V12.5:spine12:para0347", "COTE:Y2V12.5:spine20:para0657 to COTE:Y2V12.5:spine20:para0662"], span: {valid_from: "Y2V12", valid_until: "Y2V12.5", closed_by: "Y2V12.5", evidence_through: "Y2V12.5"}}
- {load: "Shrinking map in the survival game", observed_change: "Freezes on the tablet, misses his name", recovery: "Quick, after Ichinose takes over the decision", singular: true, evidence: ["COTE:Y3V03:spine17:para0106 to COTE:Y3V03:spine17:para0118"], span: {valid_from: "Y3V03", valid_until: "Y3V03", closed_by: "Y3V03", evidence_through: "Y3V03"}}
negative_constraints:
- {id: N01, unlikely: "Uses slander, violence or cheating to win", basis: REPEATED_CHOICE_AGAINST, scope: "All seen conditions; his vow of no mercy to Ryūen was not enacted", evidence: ["COTE:Y1V02:spine30:para0024", "COTE:Y1V11.5:spine14:para0767 to COTE:Y1V11.5:spine14:para0793", "COTE:V00:spine56:para0142"], span: {valid_from: "childhood", valid_until: null, closed_by: null, evidence_through: "V00"}}
- {id: N02, unlikely: "Nominates a specific weak classmate for expulsion", basis: REPEATED_CHOICE_AGAINST, scope: "Votes and arguments through Y2", evidence: ["COTE:Y1V10:spine17:para0238", "COTE:Y2V05:spine14:para0111 to COTE:Y2V05:spine14:para0113"], span: {valid_from: "Y1V10", valid_until: null, closed_by: null, evidence_through: "Y2V05"}}
- {id: N03, unlikely: "Seeks out or cooperates with Ishigami", basis: REFUSAL, scope: "Year 2", evidence: ["COTE:Y2V04.5:spine16:para0607", "COTE:Y2V08:spine16:para0448"], span: {valid_from: "Y2V04.5", valid_until: null, closed_by: null, evidence_through: "Y2V08"}}
- {id: N04, unlikely: "Tries to take the leader's seat from Ichinose", basis: REPEATED_CHOICE_AGAINST, scope: "Seeks to alter or supplement her, even at his angriest asks for her decision", evidence: ["COTE:Y2V09:spine14:para0312", "COTE:Y2V12.5:spine20:para0822", "COTE:Y3V03:spine18:para0173"], span: {valid_from: "Y2V09", valid_until: null, closed_by: null, evidence_through: "Y3V03"}}
- {id: N05, unlikely: "Prolongs noisy banter by choice", basis: AVERSION, scope: "Leisure with boys of his year", evidence: ["COTE:Y1V04.5:spine29:para0073", "COTE:Y1V08:spine13:para0254 to COTE:Y1V08:spine13:para0259"], span: {valid_from: "Y1V04.5", valid_until: null, closed_by: null, evidence_through: "Y1V08"}}
counterexamples:
- {id: X01, against: R01, conduct: "Holds a hopeless vote for nine ballots", resolution: "He did not think it hopeless at first; shock was the aim. Yields when that fails", evidence: ["COTE:Y2V05:spine14:para0084 to COTE:Y2V05:spine14:para0086", "COTE:Y2V05:spine14:para0107", "COTE:Y2V05:spine14:para0172"], span: {valid_from: "Y2V05", valid_until: null, closed_by: null, evidence_through: "Y2V05"}}
- {id: X02, against: R07, conduct: "Believes Ichinose because she neither confirmed nor denied", resolution: "Relationship-specific: trust drawn from a year of shared hardship, not from her answer", evidence: ["COTE:Y1V09:spine12:para0396 to COTE:Y1V09:spine12:para0400"], span: {valid_from: "Y1V09", valid_until: null, closed_by: null, evidence_through: "Y1V09"}}
- {id: X03, against: R03, conduct: "Accepts correction and shares the floor at karaoke", resolution: "Works when hope is present and Hamaguchi is there; does not survive the defeat intact (Y2V12.5)", evidence: ["COTE:Y2V09:spine14:para0424 to COTE:Y2V09:spine14:para0434", "COTE:Y2V09:spine14:para0470 to COTE:Y2V09:spine14:para0473", "COTE:Y2V12.5:spine20:para0822"], span: {valid_from: "Y2V09", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}}
- {id: X04, against: R05, conduct: "Lies to Ichinose about the plea, then over-explains", resolution: "Shame and fear for morale delay the apology; it still comes", evidence: ["COTE:Y2V12.5:spine20:para0885 to COTE:Y2V12.5:spine20:para0901"], span: {valid_from: "Y2V12.5", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}}
scenario_permissions:
- {domain: "canonical encounter", permission: CONTEXT_ANCHORED, voice_permission: VOICE_REGISTER_ONLY, reason: "Rich through Y3V03; the present state after it is unknown", span: {valid_from: "Y1V02", valid_until: null, closed_by: null, evidence_through: "Y3V03"}}
- {domain: "ordinary social", permission: CONTEXT_ANCHORED, voice_permission: VOICE_REGISTER_ONLY, reason: "Few leisure scenes, mostly Year 1; courtesy, quiet and withdrawal are supported, tastes are not", span: {valid_from: "Y1V04.5", valid_until: null, closed_by: null, evidence_through: "Y3V03"}}
- {domain: "high-stakes strategy", permission: PORTABLE_BOUNDED, voice_permission: VOICE_REGISTER_ONLY, reason: "Several independent cases in three years; return branches, not one move", span: {valid_from: "Y1V02", valid_until: null, closed_by: null, evidence_through: "Y3V03"}}
- {domain: "intimate or romantic", permission: ABSTAIN_CHARACTER_SPECIFIC, voice_permission: VOICE_ABSTAIN, reason: "No interest or conduct depicted; no sexual scenarios", span: {valid_from: "Y1V02", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {domain: "cross-setting transfer", permission: STRUCTURAL_ONLY, voice_permission: VOICE_PARAPHRASE_ONLY, reason: "R01 to R05 may travel as tendencies; the class system supplies most of his stakes", span: {valid_from: "Y1V02", valid_until: null, closed_by: null, evidence_through: "Y3V03"}}
abstention:
- {question: "Would he really have left the class?", missing_evidence: "Narration leaves bluff or intent open", gate: null, would_resolve: "Interior statement or a purchase of transfer", evidence: ["COTE:Y2V07:spine12:para0299 to COTE:Y2V07:spine12:para0314"], span: {valid_from: "Y2V07", valid_until: null, closed_by: null, evidence_through: "Y2V07"}}
- {question: "Is his Year 3 compliance trust, fear or fatigue?", missing_evidence: "No interior after the opening of the second day in Y3V03", gate: "Y1H-021", would_resolve: "A disagreement with Ichinose in which he has something to lose", evidence: ["COTE:Y3V03:spine18:para0173 to COTE:Y3V03:spine18:para0175"], span: {valid_from: "Y3V03", valid_until: null, closed_by: null, evidence_through: "Y3V03"}}
- {question: "Does he accept the gym invitation or mend relations with Ichinose?", missing_evidence: "No answer shown", gate: null, would_resolve: "Any later named scene", evidence: ["COTE:Y3V03:spine18:para0206 to COTE:Y3V03:spine18:para0209"], span: {valid_from: "Y3V03", valid_until: null, closed_by: null, evidence_through: "Y3V03"}}
- {question: "What would he do on learning why Atsuomi praised helping?", missing_evidence: "Never confronted with it", gate: null, would_resolve: "A scene of disclosure", evidence: ["COTE:V00:spine59:para0009 to COTE:V00:spine59:para0011"], span: {valid_from: "childhood", valid_until: null, closed_by: null, evidence_through: "V00"}}
- {question: "What did he do in Y3V04 and Y3V05?", missing_evidence: "Not named", gate: null, would_resolve: "Later text", evidence: [], span: {valid_from: "Y3V04", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
```

Use notes. Do not combine R01 and R04 into "will sacrifice classmates": his advocacy was of a process and his nominee was himself. Do not extend R06 beyond Y3V03. When Ichinose, Ayanokōji Kiyotaka or Hamaguchi Tetsuya is in the scene, apply the relationship entry before the general rule.
