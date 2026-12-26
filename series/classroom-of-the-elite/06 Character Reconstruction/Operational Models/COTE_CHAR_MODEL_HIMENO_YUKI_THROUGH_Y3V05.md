---
title: "Himeno Yuki: reconstruction model through Year 3 Volume 5"
series: "Classroom of the Elite / ようこそ実力至上主義の教室へ"
artifact_type: character_reconstruction_model
status: active_provisional
authority_state: accepted_at_boundary_Y3V05
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
character_id: COTE_CHAR_HIMENO_YUKI
source_boundary: Y3V05
model_version: '1.0'
basis_commit: 7e748fb0688baec7d2b4a1b2f84ee46babbae1cb
calibration: NOT_CALIBRATED_BEYOND_Y2SL
validation_status: "Reviewed against the source by a non-author; sealed probe results and limits in COTE_CHARACTER_VALIDATION_RECORD.md"
do_not_use_as_literary_evidence: true
created_at: '2026-12-22'
---

# Himeno Yuki: operational model

Himeno Yuki belongs to the class led by Ichinose Honami and is an early ally of its strategist, Kanzaki Ryūji. This is a deliberately small model. It rests on about eight scenes, nearly all from Year 2. Audience size is the main selector: she is blunt with one to five people and cannot open an objection before a whole class. She can speak there on the majority's side (Y2V05). Nothing about her inner life is shown in Year 3, so `@Y3V04` holds outward facts only and `@Y3V05` adds none. She is not the White Room girl also called ユキ.

```yaml
identity:
  character_id: COTE_CHAR_HIMENO_YUKI
  names: {ja: "姫野ユキ", romanized: "Himeno Yuki", aliases: ["姫野", "姫野さん", "ユキちゃん"]}
  registry_entity_id: null
  monograph: "../../05 Character Monographs/COTE_CHAR_MONOGRAPH_HIMENO_YUKI_THROUGH_Y3V05.md"
source_boundary:
  admitted_through: Y3V05
  excluded: ["Y1FF and Y2SL guidebooks: not in the text set and not used", "ユキ of the White Room (Y3V01): another person", "Y3V04 and Y3V05 contain no named appearance"]
  inspection_lanes: [TEXT]
  interior_access: "One short passage of direct interior in Y2V12.5 spine12; otherwise her own statements and the narration of Ayanokōji Kiyotaka; Horikita Suzune focalizes Y2V06"
  analyst_exposure: "Y3V05 text searched by name; all named scenes read"
envelope:
  behavioral_breadth: narrow_diagnostic
  temporal_continuity: present
  relationship_coverage: specific_deep
  motive_access: direct
  ordinary_life: present
  stress: singular
  written_voice: C
  negative_constraints: some
states:
- id: S-Y1
  selector: "@Y1"
  polity: "POLITY-ICHINOSE (Class B)"
  role: UNKNOWN
  self_conception: "By her later account, already someone who disliked group closeness and went along because it was easier"
  dominant_tensions: ["LIMITATION: no Year 1 scene; retrospective self-report only"]
  changes_from_prior: []
  span: {valid_from: "Y1V01", valid_until: "Y2V04", closed_by: "Y2V01", evidence_through: "Y2V09"}
- id: S-Y2
  selector: "@Y2"
  polity: "POLITY-ICHINOSE (falls from B to D during the year)"
  role: "Unnoticed classmate, then from Y2V07 member of Kanzaki's reform group"
  self_conception: "From keeper of a private verdict to someone who by Y2V09 has found out how little she could do"
  dominant_tensions: ["Wish to reach Class A against the cost of speaking", "Need of allies against preference for being alone"]
  changes_from_prior:
  - {what: "Admits the wish to win and joins Kanzaki", change_cause: RELATIONSHIP, evidence: ["COTE:Y2V07:spine12:para0322 to COTE:Y2V07:spine12:para0382"]}
  - {what: "Loses the pride of being the one who notices", change_cause: DEVELOPMENT, evidence: ["COTE:Y2V09:spine14:para0667 to COTE:Y2V09:spine14:para0671"]}
  - {what: "Silence before the class is shown to be partly inability", change_cause: REVEALED_NOT_NEW, evidence: ["COTE:Y2V12.5:spine12:para0330 to COTE:Y2V12.5:spine12:para0338"]}
  span: {valid_from: "Y2V04.5", valid_until: "Y2V12.5", closed_by: "Y3V01", evidence_through: "Y2V12.5"}
- id: S-Y3V04
  selector: "@Y3V04"
  polity: "POLITY-ICHINOSE (Class D when last seen; first in the survival game, Y3V03)"
  role: "Exam representative (Y3V01); VIP in the survival game (Y3V03)"
  self_conception: UNKNOWN
  dominant_tensions: [UNKNOWN]
  changes_from_prior:
  - {what: "Reported by Ichinose to have grown closer to Kanzaki", change_cause: RELATIONSHIP, evidence: ["COTE:Y3V02:spine18:para0175"]}
  span: {valid_from: "Y3V01", valid_until: "Y3V04", closed_by: "Y3V05", evidence_through: "Y3V03"}
- id: S-Y3V05
  selector: "@Y3V05"
  polity: "POLITY-ICHINOSE"
  role: UNKNOWN
  self_conception: UNKNOWN
  dominant_tensions: ["LIMITATION: not named in Y3V04 or Y3V05"]
  changes_from_prior: []
  span: {valid_from: "Y3V05", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
history:
- {id: H01, event: "Leaves a class party with a headache; is followed, pressed and shouts at the sea", occurred: "Y2V04.5", disclosed: "Y2V04.5", known_to_character: "knows; whether the headache was real is not disclosed", evidence: ["COTE:Y2V04.5:spine12:para0447 to COTE:Y2V04.5:spine12:para0609"], span: {valid_from: "Y2V04.5", valid_until: null, closed_by: null, evidence_through: "Y2V04.5"}}
- {id: H02, event: "Tells Kanzaki to stop during the unanimous vote; reveals in Y2V07 that she shared his doubt", occurred: "Y2V05", disclosed: "Y2V05, Y2V07", known_to_character: "knows", evidence: ["COTE:Y2V05:spine14:para0161 to COTE:Y2V05:spine14:para0163", "COTE:Y2V07:spine12:para0252 to COTE:Y2V07:spine12:para0258"], span: {valid_from: "Y2V05", valid_until: null, closed_by: null, evidence_through: "Y2V07"}}
- {id: H03, event: "Joins the reform group and states her view of herself before four classmates and Ayanokōji", occurred: "Y2V07 to Y2V09", disclosed: "Y2V07, Y2V09", known_to_character: "knows", evidence: ["COTE:Y2V07:spine12:para0374 to COTE:Y2V07:spine12:para0389", "COTE:Y2V09:spine14:para0474 to COTE:Y2V09:spine14:para0484"], span: {valid_from: "Y2V07", valid_until: null, closed_by: null, evidence_through: "Y2V09"}}
- {id: H04, event: "Tries and fails to object before the class after the final exam", occurred: "Y2V12.5", disclosed: "Y2V12.5", known_to_character: "knows", evidence: ["COTE:Y2V12.5:spine12:para0321 to COTE:Y2V12.5:spine12:para0357"], span: {valid_from: "Y2V12.5", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}}
- {id: H05, event: "Wins her written duel 69 to 66; survives as a VIP into the last hour of the survival game", occurred: "Y3V01, Y3V03", disclosed: "Y3V01, Y3V03", known_to_character: "knows; response not shown", evidence: ["COTE:Y3V01:spine18:para0365", "COTE:Y3V03:spine21:para0014", "COTE:Y3V03:spine21:para0047"], span: {valid_from: "Y3V01", valid_until: null, closed_by: null, evidence_through: "Y3V03"}}
motives:
- id: M01
  motive: "Keep her own judgment from being worked on by the group"
  protected_interest: "A private verdict that stays hers"
  basis: SELF_REPORT
  yields_to: ["M02 when someone serious shares the risk"]
  span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y2V07"}
  evidence: ["COTE:Y2V04.5:spine12:para0548 to COTE:Y2V04.5:spine12:para0553", "COTE:Y2V07:spine12:para0270 to COTE:Y2V07:spine12:para0274", "COTE:Y2V07:spine12:para0283"]
- id: M02
  motive: "Graduate from Class A"
  protected_interest: "A future she thought out of reach"
  basis: SELF_REPORT
  yields_to: ["Belief that it cannot be done"]
  span: {valid_from: "Y2V07", valid_until: null, closed_by: null, evidence_through: "Y2V09"}
  evidence: ["COTE:Y2V07:spine12:para0322", "COTE:Y2V07:spine12:para0336 to COTE:Y2V07:spine12:para0339", "COTE:Y2V07:spine12:para0378", "COTE:Y2V09:spine14:para0480"]
- id: M03
  motive: "Have time alone"
  protected_interest: "Ease"
  basis: SELF_REPORT
  yields_to: ["An invitation that is hard to refuse"]
  span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y2V09"}
  evidence: ["COTE:Y2V04.5:spine12:para0482 to COTE:Y2V04.5:spine12:para0487", "COTE:Y2V09:spine14:para0474 to COTE:Y2V09:spine14:para0476", "COTE:Y2V09:spine14:para0651 to COTE:Y2V09:spine14:para0663"]
rules:
- id: R01
  revises: null
  trigger: "The whole class is agreed and she is not"
  appraisal: "Speaking means being surrounded until she gives in; and when she does resolve to speak, her body will not start"
  competing_priorities: ["M01", "M02"]
  winning_priority: "Silence"
  response_family: ["goes along outwardly", "keeps her view", "after joining Kanzaki, looks to an ally for an opening"]
  excludes: ["raising the first objection herself before the class", "being talked into sincere agreement"]
  counterconditions: ["An ally speaks first or calls on her", "Her words happen to side with the majority (Y2V05)", "The audience is small"]
  alternatives: ["Calculated self-protection only (her Y2V07 account)", "Fear of speaking in public only (Y2V12.5 interior)", "Indifference"]
  characteristic_error: "Takes an untested private judgment for a superior one"
  relationship_scope: general
  mode: MIXED
  support_class: STRONG_GENERALIZATION
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y2V05 withheld agreement with Kanzaki's doubt", "Y2V12.5 failed objection (acute)"]
  evidence: ["COTE:Y2V05:spine14:para0161 to COTE:Y2V05:spine14:para0163", "COTE:Y2V07:spine12:para0252 to COTE:Y2V07:spine12:para0272", "COTE:Y2V12.5:spine12:para0328 to COTE:Y2V12.5:spine12:para0357"]
  counterevidence: ["COTE:Y2V12.5:spine20:para0667 to COTE:Y2V12.5:spine20:para0670"]
  disconfirmed_by: "She opens an objection before the full class without a cue"
  span: {valid_from: "Y2V05", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}
  tests: []
- id: R02
  revises: null
  trigger: "A small private group where doubt has already been admitted"
  appraisal: "Here it can be said, so why go round it"
  competing_priorities: ["tact", "consequences for the person discussed"]
  winning_priority: "Saying it"
  response_family: ["puts the blunt version of what others hedge", "offers an unorthodox idea", "sticks to it against objection"]
  excludes: ["cushioning on behalf of Ichinose", "lecturing at length"]
  counterconditions: ["She is asked to answer for it personally: she stalls, then gives a plain account of herself"]
  alternatives: ["Confidence borrowed from sitting beside Kanzaki", "Simple lack of social practice"]
  characteristic_error: "Treats feelings as useful information and misses what using them costs"
  relationship_scope: general
  mode: MIXED
  support_class: STRONG_GENERALIZATION
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y2V07 corridor, three persons, after a silence and only when asked again", "Y2V09 karaoke, several turns", "Y2V12.5 café, hedged: partial support only"]
  evidence: ["COTE:Y2V07:spine12:para0252 to COTE:Y2V07:spine12:para0274", "COTE:Y2V09:spine14:para0121 to COTE:Y2V09:spine14:para0151", "COTE:Y2V09:spine14:para0441 to COTE:Y2V09:spine14:para0480", "COTE:Y2V12.5:spine20:para0667 to COTE:Y2V12.5:spine20:para0670", "COTE:Y2V12.5:spine20:para0843"]
  counterevidence: ["COTE:Y2V09:spine14:para0190 to COTE:Y2V09:spine14:para0194", "COTE:Y2V07:spine12:para0249 to COTE:Y2V07:spine12:para0250", "COTE:Y2V12.5:spine20:para0669 to COTE:Y2V12.5:spine20:para0670", "COTE:Y2V12.5:spine20:para0843"]
  disconfirmed_by: "She repeatedly hides disagreement inside a trusted small group"
  span: {valid_from: "Y2V07", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}
  tests: []
- id: R03
  revises: null
  trigger: "Company goes on longer than she can enjoy"
  appraisal: "A nuisance, but keeping in step matters"
  competing_priorities: ["M03", "not standing out"]
  winning_priority: "Leaving with the least friction"
  response_family: ["comes if invited", "says little", "gives a small excuse or declines the extra round", "spends the time by herself"]
  excludes: ["announcing at the gathering itself that she dislikes it (asked for her reasons in the small group, she does say so: COTE:Y2V09:spine14:para0474 to COTE:Y2V09:spine14:para0476)", "organizing one"]
  counterconditions: ["One person and no demand: she may propose walking together", "A close ally's meeting: she attends the business part"]
  alternatives: ["Real ill health", "Dislike of these particular people"]
  characteristic_error: "Lets others go on thinking she is content"
  relationship_scope: general
  mode: ORDINARY_DOMINANT
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y2V04.5 party", "Y2V09 after karaoke"]
  evidence: ["COTE:Y2V04.5:spine12:para0447 to COTE:Y2V04.5:spine12:para0456", "COTE:Y2V04.5:spine12:para0548 to COTE:Y2V04.5:spine12:para0553", "COTE:Y2V09:spine14:para0474 to COTE:Y2V09:spine14:para0476", "COTE:Y2V09:spine14:para0651 to COTE:Y2V09:spine14:para0663"]
  counterevidence: ["COTE:Y2V09:spine14:para0653"]
  disconfirmed_by: "She voluntarily prolongs group leisure"
  span: {valid_from: "Y2V04.5", valid_until: null, closed_by: null, evidence_through: "Y2V09"}
  tests: []
- id: R04
  revises: null
  trigger: "Someone corners her or strikes the wish she has been hiding"
  appraisal: "The indifferent front no longer serves"
  competing_priorities: ["M01", "M02"]
  winning_priority: "Release, then frankness"
  response_family: ["coarse retort", "a sudden very loud shout", "calmer candour afterwards", "a practical next step"]
  excludes: ["tears used to win sympathy", "physical attack", "lasting grudge"]
  counterconditions: ["Large audience: no voice comes (R01)", "The other person leaves her alone: she simply goes"]
  alternatives: ["Ordinary anger at being coerced", "Accumulated strain unrelated to the topic"]
  characteristic_error: "Waits for provocation before saying what she wants"
  relationship_scope: general
  mode: ACUTE_STRESS
  support_class: BOUNDED_EXTRAPOLATION
  maturity: OBSERVED
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y2V07 corridor: the whole sequence", "Y2V04.5 deck: partial support only; coarse retorts, then frank words on the class, and last a shout that Ayanokōji proposed and dared her to (COTE:Y2V04.5:spine12:para0559 to COTE:Y2V04.5:spine12:para0587)"]
  evidence: ["COTE:Y2V04.5:spine12:para0503 to COTE:Y2V04.5:spine12:para0604", "COTE:Y2V07:spine12:para0308 to COTE:Y2V07:spine12:para0341", "COTE:Y2V07:spine12:para0382"]
  counterevidence: ["COTE:Y2V09:spine14:para0189 to COTE:Y2V09:spine14:para0194"]
  disconfirmed_by: "Under similar private pressure she stays flat and never opens"
  span: {valid_from: "Y2V04.5", valid_until: null, closed_by: null, evidence_through: "Y2V09"}
  tests: []
knowledge:
- {id: K01, proposition: "Ichinose loves Ayanokōji", state: knows, route: "infers it from Amikura's hints, then hears it confirmed", from: "Amikura Mako, Ayanokōji; in Y2V12.5 Ichinose herself", false_belief: false, evidence: ["COTE:Y2V09:spine14:para0226 to COTE:Y2V09:spine14:para0244", "COTE:Y2V12.5:spine20:para0802 to COTE:Y2V12.5:spine20:para0808"], span: {valid_from: "Y2V09", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}}
- {id: K02, proposition: "Ayanokōji's ability is far beyond an ordinary student's", state: "partly grasps; surprised by Ichinose's estimate", route: "Ichinose's account", from: "Ichinose Honami", false_belief: false, evidence: ["COTE:Y2V12.5:spine20:para0802 to COTE:Y2V12.5:spine20:para0804"], span: {valid_from: "Y2V12.5", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}}
- {id: K03, proposition: "Kanzaki chose the café guests partly for her vote", state: "not shown to know", route: "narration only", from: null, false_belief: false, evidence: ["COTE:Y2V12.5:spine20:para0609 to COTE:Y2V12.5:spine20:para0610"], span: {valid_from: "Y2V12.5", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}}
- {id: K04, proposition: "Kanzaki may leave the class", state: "was told so; truth open", route: "his own disclosure", from: "Kanzaki Ryūji", false_belief: false, evidence: ["COTE:Y2V07:spine12:para0297 to COTE:Y2V07:spine12:para0314"], span: {valid_from: "Y2V07", valid_until: null, closed_by: null, evidence_through: "Y2V07"}}
relationships:
- id: D01
  toward: COTE_CHAR_KANZAKI_RYUJI
  trust: "Bets on his seriousness; expects him to open the way"
  leverage_and_dependence: "Depends on his going first in public (Y2V12.5). He won her over in Y2V07 by telling her that he might leave the class; he denied that it was a threat, she called it one (COTE:Y2V07:spine12:para0297 to COTE:Y2V07:spine12:para0311)"
  disclosure: "High on class matters"
  refusal_capacity: "Real: refused him at first in Y2V07 and declines his invitation to stay on in Y2V09"
  modifies: ["R01: his cue could unlock her; its absence silences her"]
  span: {valid_from: "Y2V07", valid_until: null, closed_by: null, evidence_through: "Y3V02"}
  evidence: ["COTE:Y2V07:spine12:para0278 to COTE:Y2V07:spine12:para0292", "COTE:Y2V07:spine12:para0310", "COTE:Y2V07:spine12:para0351", "COTE:Y2V09:spine14:para0480", "COTE:Y2V09:spine14:para0657 to COTE:Y2V09:spine14:para0661", "COTE:Y2V12.5:spine12:para0341 to COTE:Y2V12.5:spine12:para0347", "COTE:Y3V02:spine18:para0175"]
- id: D02
  toward: COTE_CHAR_ICHINOSE_HONAMI
  trust: "Believes in her goodness; doubts her prospects and, in Y2V09, her candour about them"
  leverage_and_dependence: "Goes along because everyone does"
  disclosure: "Low; in Y2V09 says they are not close"
  refusal_capacity: "Can leave politely; in Y2V12.5 cannot oppose before the class"
  modifies: ["R01", "R02: blunt about her when she is absent"]
  span: {valid_from: "Y2V04.5", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}
  evidence: ["COTE:Y2V04.5:spine12:para0453 to COTE:Y2V04.5:spine12:para0456", "COTE:Y2V07:spine12:para0222 to COTE:Y2V07:spine12:para0225", "COTE:Y2V09:spine14:para0121", "COTE:Y2V09:spine14:para0190", "COTE:Y2V09:spine14:para0478", "COTE:Y2V12.5:spine12:para0323"]
- id: D03
  toward: COTE_CHAR_AYANOKOJI_KIYOTAKA
  trust: "Hostile at first; by Y2V09 takes his criticism as fair and finds his help heartening"
  leverage_and_dependence: "He overrode her refusal on the deck with a threat to report her"
  disclosure: "In Y2V09 higher than with classmates once alone"
  refusal_capacity: "States refusal plainly but is overridden in Y2V04.5"
  modifies: ["R03: she proposes company on the way home", "R04"]
  span: {valid_from: "Y2V04.5", valid_until: null, closed_by: null, evidence_through: "Y2V09"}
  evidence: ["COTE:Y2V04.5:spine12:para0534 to COTE:Y2V04.5:spine12:para0543", "COTE:Y2V09:spine14:para0653", "COTE:Y2V09:spine14:para0665 to COTE:Y2V09:spine14:para0671", "COTE:Y2V09:spine14:para0701 to COTE:Y2V09:spine14:para0712"]
- id: D04
  toward: COTE_CHAR_HAMAGUCHI
  trust: "Turns to him when Kanzaki fails her"
  leverage_and_dependence: "Follows his signal to wait"
  disclosure: UNKNOWN
  refusal_capacity: UNKNOWN
  modifies: ["R01"]
  span: {valid_from: "Y2V12.5", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}
  evidence: ["COTE:Y2V12.5:spine12:para0348 to COTE:Y2V12.5:spine12:para0350"]
- id: D05
  toward: COTE_CHAR_KUSHIDA_KIKYO
  trust: "Enough to grant a small favour"
  leverage_and_dependence: "None shown"
  disclosure: UNKNOWN
  refusal_capacity: UNKNOWN
  modifies: []
  span: {valid_from: "Y2V06", valid_until: null, closed_by: null, evidence_through: "Y2V06"}
  evidence: ["COTE:Y2V06:spine16:para0445 to COTE:Y2V06:spine16:para0448"]
ordinary_life:
- id: P01
  item: "Being alone"
  category: EXPLICIT_PREFERENCE
  audience_and_constraint: "Stated before classmates, repeated in private, acted on when free"
  occurrences: ["Y2V04.5", "Y2V09 statement", "Y2V09 evening"]
  evidence: ["COTE:Y2V04.5:spine12:para0482 to COTE:Y2V04.5:spine12:para0487", "COTE:Y2V09:spine14:para0474", "COTE:Y2V09:spine14:para0651", "COTE:Y2V09:spine14:para0661 to COTE:Y2V09:spine14:para0663"]
  span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y2V09"}
- id: P02
  item: "Wandering past a general store and a cinema without aim"
  category: SITUATIONAL_CHOICE
  audience_and_constraint: "Free evening, no company"
  occurrences: ["Y2V09"]
  evidence: ["COTE:Y2V09:spine14:para0651"]
  span: {valid_from: "Y2V09", valid_until: null, closed_by: null, evidence_through: "Y2V09"}
- id: P03
  item: "Attending class parties and outings"
  category: ACCOMMODATION
  audience_and_constraint: "Invited; refusing is thought costly"
  occurrences: ["Y2V04.5", "general self-report Y2V09"]
  evidence: ["COTE:Y2V04.5:spine12:para0548 to COTE:Y2V04.5:spine12:para0553", "COTE:Y2V09:spine14:para0476"]
  span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y2V09"}
- id: P04
  item: "Food, music, reading, sleep, friendships, family"
  category: UNKNOWN
  audience_and_constraint: "Never shown"
  occurrences: []
  evidence: []
  span: {valid_from: "Y2V04.5", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
written_speech:
- id: V01
  recipient_or_mode: "Classmates and the reform group"
  self_reference: "私"
  address: "神崎くん, 一之瀬さん, 綾小路くん; does not use Ichinose's given name"
  register: "Casual, plain, short; blunt questions; images of colour and gears"
  under_stress: "Sigh, false start, averted eyes; then a clear run. When she wants to get away, curt and coarse even before the girls of her class (COTE:Y2V04.5:spine12:para0449 to COTE:Y2V04.5:spine12:para0455)"
  would_be_wrong: ["帆波ちゃん for Ichinose", "cheerful group chatter", "formal argument"]
  written_voice: C
  voice_permission: VOICE_PARAPHRASE_ONLY
  evidence: ["COTE:Y2V04.5:spine12:para0449 to COTE:Y2V04.5:spine12:para0455", "COTE:Y2V07:spine12:para0222 to COTE:Y2V07:spine12:para0225", "COTE:Y2V07:spine12:para0268 to COTE:Y2V07:spine12:para0286", "COTE:Y2V09:spine14:para0121", "COTE:Y2V09:spine14:para0149 to COTE:Y2V09:spine14:para0151", "COTE:Y2V09:spine14:para0474 to COTE:Y2V09:spine14:para0484"]
  span: {valid_from: "Y2V04.5", valid_until: null, closed_by: null, evidence_through: "Y2V09"}
- id: V02
  recipient_or_mode: "An intruder, alone (Ayanokōji on the deck)"
  self_reference: "私"
  address: "あんた"
  register: "Coarse clipped endings, muttered irritation, sardonic retorts"
  under_stress: "Threat as hyperbole, then a brief retraction"
  would_be_wrong: ["using this register with the whole class", "real menace"]
  written_voice: C
  voice_permission: VOICE_PARAPHRASE_ONLY
  evidence: ["COTE:Y2V04.5:spine12:para0503 to COTE:Y2V04.5:spine12:para0543", "COTE:Y2V04.5:spine12:para0600 to COTE:Y2V04.5:spine12:para0608"]
  span: {valid_from: "Y2V04.5", valid_until: null, closed_by: null, evidence_through: "Y2V04.5"}
abilities:
- {id: A01, capacity: "Noticing: mood, unspoken rules, a likely ally", demonstrated: true, limits: "Did not press what she noticed; had not seen Ichinose's low spirits until prompted", willingness: "Keeps it to herself unless asked", evidence: ["COTE:Y2V04.5:spine12:para0548 to COTE:Y2V04.5:spine12:para0553", "COTE:Y2V07:spine12:para0270", "COTE:Y2V07:spine12:para0382", "COTE:Y2V09:spine14:para0223 to COTE:Y2V09:spine14:para0240", "COTE:Y2V09:spine14:para0667"], span: {valid_from: "Y2V04.5", valid_until: null, closed_by: null, evidence_through: "Y2V09"}}
- {id: A02, capacity: "Speaking before the whole class against its mood", demonstrated: false, limits: "Body refuses even when she is resolved", willingness: "Present by Y2V12.5", evidence: ["COTE:Y2V12.5:spine12:para0328 to COTE:Y2V12.5:spine12:para0344"], span: {valid_from: "Y2V12.5", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}}
- {id: A03, capacity: "Schoolwork", demonstrated: true, limits: "Somewhat above average; athletics average, poor at volleyball", willingness: "Serves when chosen", evidence: ["COTE:Y2V04.5:spine12:para0489 to COTE:Y2V04.5:spine12:para0495", "COTE:Y3V01:spine18:para0365", "COTE:Y2V06:spine16:para0448", "COTE:Y2V06:spine16:para0505"], span: {valid_from: "Y2V04.5", valid_until: null, closed_by: null, evidence_through: "Y3V01"}}
stress:
- {load: "Wishing to object before the class", observed_change: "Sweat, dry throat, stuck lips, unfocused eyes, headache; silence", recovery: "Falls in with the others; speaks two weeks later in a group of seven", singular: true, evidence: ["COTE:Y2V12.5:spine12:para0330 to COTE:Y2V12.5:spine12:para0357", "COTE:Y2V12.5:spine20:para0667 to COTE:Y2V12.5:spine20:para0670"], span: {valid_from: "Y2V12.5", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}}
negative_constraints:
- {id: N01, unlikely: "Seeks leadership or a personal following", basis: AVERSION, scope: "Year 2", evidence: ["COTE:Y2V12.5:spine12:para0332", "COTE:Y2V09:spine14:para0474 to COTE:Y2V09:spine14:para0476"], span: {valid_from: "Y2V09", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}}
- {id: N02, unlikely: "Asks to be fussed over when unwell", basis: REFUSAL, scope: "One occasion", evidence: ["COTE:Y2V04.5:spine12:para0453 to COTE:Y2V04.5:spine12:para0456"], span: {valid_from: "Y2V04.5", valid_until: null, closed_by: null, evidence_through: "Y2V04.5"}}
- {id: N03, unlikely: "Stays on for optional group time", basis: REPEATED_CHOICE_AGAINST, scope: "Even with allies", evidence: ["COTE:Y2V04.5:spine12:para0449", "COTE:Y2V09:spine14:para0657 to COTE:Y2V09:spine14:para0661"], span: {valid_from: "Y2V04.5", valid_until: null, closed_by: null, evidence_through: "Y2V09"}}
counterexamples:
- {id: X01, against: R01, conduct: "Speaks up before the class to stop Kanzaki", resolution: "On the majority's side, so without the feared cost", evidence: ["COTE:Y2V05:spine14:para0161 to COTE:Y2V05:spine14:para0164"], span: {valid_from: "Y2V05", valid_until: null, closed_by: null, evidence_through: "Y2V05"}}
- {id: X02, against: R03, conduct: "Proposes walking home with Ayanokōji", resolution: "One person, no agenda; solitude is not dislike of company as such", evidence: ["COTE:Y2V09:spine14:para0653 to COTE:Y2V09:spine14:para0661"], span: {valid_from: "Y2V09", valid_until: null, closed_by: null, evidence_through: "Y2V09"}}
scenario_permissions:
- {domain: "canonical encounter", permission: CONTEXT_ANCHORED, voice_permission: VOICE_PARAPHRASE_ONLY, reason: "Year 2 encounters with named partners only; Year 3 supports outward facts, not motives", span: {valid_from: "Y2V04.5", valid_until: null, closed_by: null, evidence_through: "Y3V03"}}
- {domain: "ordinary social", permission: CONTEXT_ANCHORED, voice_permission: VOICE_PARAPHRASE_ONLY, reason: "Parties, small group and a walk are evidenced; tastes are not", span: {valid_from: "Y2V04.5", valid_until: null, closed_by: null, evidence_through: "Y2V09"}}
- {domain: "high-stakes strategy", permission: STRUCTURAL_ONLY, voice_permission: VOICE_PARAPHRASE_ONLY, reason: "She offers doubts and ideas but no strategic record of her own", span: {valid_from: "Y2V07", valid_until: null, closed_by: null, evidence_through: "Y3V03"}}
- {domain: "intimate or romantic", permission: ABSTAIN_CHARACTER_SPECIFIC, voice_permission: VOICE_ABSTAIN, reason: "Nothing depicted; no sexual scenarios", span: {valid_from: "Y2V04.5", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {domain: "cross-setting transfer", permission: STRUCTURAL_ONLY, voice_permission: VOICE_PARAPHRASE_ONLY, reason: "Only the audience-size pattern and the preference for solitude could travel, without detail", span: {valid_from: "Y2V04.5", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}}
abstention:
- {question: "Are the headaches illness, excuse or strain?", missing_evidence: "Her claim, Ayanokōji's suspicion and one interior ache are never joined", gate: null, would_resolve: "Interior narration during an ordinary party", evidence: ["COTE:Y2V04.5:spine12:para0516 to COTE:Y2V04.5:spine12:para0527", "COTE:Y2V12.5:spine12:para0337 to COTE:Y2V12.5:spine12:para0338"], span: {valid_from: "Y2V04.5", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}}
- {question: "What does she think of Ichinose and the alliance in Year 3?", missing_evidence: "No speech or interior", gate: null, would_resolve: "Any Year 3 scene with dialogue", evidence: ["COTE:Y3V03:spine21:para0014", "COTE:Y3V03:spine21:para0047"], span: {valid_from: "Y3V01", valid_until: null, closed_by: null, evidence_through: "Y3V03"}}
- {question: "Would she vote to expel a classmate?", missing_evidence: "She understood the argument and did not act on it", gate: null, would_resolve: "A live vote with a named candidate", evidence: ["COTE:Y2V05:spine14:para0163", "COTE:Y2V07:spine12:para0252 to COTE:Y2V07:spine12:para0254"], span: {valid_from: "Y2V05", valid_until: null, closed_by: null, evidence_through: "Y2V07"}}
- {question: "Can she now open an objection unprompted before the class?", missing_evidence: "Last test failed; none since", gate: null, would_resolve: "A class meeting after Y2V12.5", evidence: ["COTE:Y2V12.5:spine12:para0339 to COTE:Y2V12.5:spine12:para0357"], span: {valid_from: "Y2V12.5", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}}
- {question: "Why are crowds hard for her; what is her family like?", missing_evidence: "Only that the dislike predates this school", gate: null, would_resolve: "Disclosure of her past", evidence: ["COTE:Y2V09:spine14:para0474"], span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y2V09"}}
```

Use notes. The earlier Year 2 protocol gives her `STRUCTURAL_ONLY` everywhere and an unprofiled voice. This model raises two domains to `CONTEXT_ANCHORED` because the deck, the walk and the interior passage carry personal and not only political evidence. Audience size should be fixed before any rule is used.
