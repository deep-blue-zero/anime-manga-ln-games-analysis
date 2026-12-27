---
title: "Satō Maya: reconstruction model through Year 3 Volume 5"
series: "Classroom of the Elite / ようこそ実力至上主義の教室へ"
artifact_type: character_reconstruction_model
status: active_provisional
authority_state: accepted_at_boundary_Y3V05
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
character_id: COTE_CHAR_SATO_MAYA
source_boundary: Y3V05
model_version: '1.0'
basis_commit: 7e748fb0688baec7d2b4a1b2f84ee46babbae1cb
calibration: NOT_CALIBRATED_BEYOND_Y2SL
validation_status: "Reviewed against the source by a non-author; sealed probe results and limits in COTE_CHARACTER_VALIDATION_RECORD.md"
do_not_use_as_literary_evidence: true
created_at: '2026-12-22'
---

# Satō Maya: operational model

Satō Maya is a classmate of Horikita Suzune and the best friend of Karuizawa Kei; in Year 1 she confessed to Ayanokōji Kiyotaka and was refused. The model's main switch is *whose secret it is*. When something hidden lies between her and a friend, she forces it into the open and settles it. When the hidden thing is her own unwelcome wish, or a threat built on it, she flees or stores it. A second switch is the standing of the other person: equals she can confront, a powerful stranger silences her. Most of the evidence about her feelings comes from Year 1 and Year 2. For `@Y3V05` there is one conversation, overheard by Horikita, and no interior narration.

```yaml
identity:
  character_id: COTE_CHAR_SATO_MAYA
  names: {ja: "佐藤麻耶", romanized: "Satō Maya", aliases: ["佐藤", "佐藤さん", "麻耶ちゃん"]}
  registry_entity_id: null
  monograph: "../../05 Character Monographs/COTE_CHAR_MONOGRAPH_SATO_MAYA_THROUGH_Y3V05.md"
source_boundary:
  admitted_through: Y3V05
  excluded: ["Y1FF and Y2SL guidebooks: not used", "Prediction registers and validation material: not used"]
  inspection_lanes: [TEXT]
  interior_access: "Close third person in Y2V06 spine15, Y2V09 spine18 and Y2V09.5 spine15; otherwise speech and conduct as narrated by Ayanokōji Kiyotaka, Karuizawa Kei, Matsushita Chiaki and Horikita Suzune"
  analyst_exposure: "Y3V05 read. While searching repository returns, a text search displayed isolated lines about this character from a predictions file and a validation ledger; the files were not opened and the lines were not used"
envelope:
  behavioral_breadth: narrow_diagnostic
  temporal_continuity: robust
  relationship_coverage: specific_deep
  motive_access: direct
  ordinary_life: present
  stress: robust
  written_voice: C
  negative_constraints: some
states:
- id: S-Y1
  selector: "@Y1"
  polity: "POLITY-HORIKITA (Class D)"
  role: "Sociable, low-scoring member of the visible girls' group"
  self_conception: "Presents as experienced; privately embarrassed at never having dated"
  dominant_tensions: ["Wanting someone openly against fear of looking uncool", "A cruelty toward Horikita (Y1V01) she has not forgotten (owned in Y1V07.5)"]
  changes_from_prior: []
  span: {valid_from: "Y1V01", valid_until: "Y1V11.5", closed_by: "Y2V01", evidence_through: "Y1V11.5"}
- id: S-Y2
  selector: "@Y2"
  polity: "POLITY-HORIKITA (rising through the year)"
  role: "Kei's best friend (from Y2V07); originator and mainstay of the maid café (from Y2V05)"
  self_conception: "Someone who usually loses in love and wonders what use she is to the class"
  dominant_tensions: ["Lingering love against loyalty to Kei", "Low ability against the wish not to be a burden"]
  changes_from_prior:
  - {what: "Learns that Kei is dating Ayanokōji, has it out, stays a friend", change_cause: KNOWLEDGE, evidence: ["COTE:Y2V01:spine15:para0919 to COTE:Y2V01:spine15:para0989"]}
  - {what: "Best friendship after Kei discloses her past", change_cause: RELATIONSHIP, evidence: ["COTE:Y2V07:spine18:para0244"]}
  - {what: "Takes practical initiative for the class", change_cause: ROLE, evidence: ["COTE:Y2V05:spine11:para0149 to COTE:Y2V05:spine11:para0235"]}
  span: {valid_from: "Y2V01", valid_until: "Y2V12.5", closed_by: "Y3V01", evidence_through: "Y2V07"}
- id: S-Y3V04
  selector: "@Y3V04"
  polity: "POLITY-HORIKITA (Class A at the start of Year 3; last in the survival game, Y3V03)"
  role: "Kei's supporter; one of three VIPs in the survival game (Y3V03)"
  self_conception: UNKNOWN
  dominant_tensions: ["Fear under fire (Y3V03) against the class's interest"]
  changes_from_prior:
  - {what: "Offers to be left behind so that other VIPs can be protected", change_cause: CONTEXT, evidence: ["COTE:Y3V03:spine20:para0307"]}
  span: {valid_from: "Y3V01", valid_until: "Y3V04", closed_by: "Y3V05", evidence_through: "Y3V03"}
- id: S-Y3V05
  selector: "@Y3V05"
  polity: "POLITY-HORIKITA (no longer Ayanokōji's class)"
  role: "Ordinary member; comforter in a grieving circle"
  self_conception: UNKNOWN
  dominant_tensions: ["Resentment on Kei's behalf after Ayanokōji's visible devotion to another girl", "Grief for Shinohara against the need to go on"]
  changes_from_prior:
  - {what: "Openly calls Ayanokōji unfair", change_cause: KNOWLEDGE, evidence: ["COTE:Y3V05:spine13:para0201 to COTE:Y3V05:spine13:para0208"]}
  span: {valid_from: "Y3V05", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
history:
- {id: H01, event: "Proposes in a group chat to bully Horikita, by her own later admission; the chat talks of ignoring her, making her cry and hiding her shoes, and which unlabelled lines are hers is inference; nothing is done", occurred: "Y1V01", disclosed: "Y1V01; owned by her in Y1V07.5", known_to_character: "knows, and is ashamed", evidence: ["COTE:Y1V01:spine30:para0059 to COTE:Y1V01:spine30:para0071", "COTE:Y1V07.5:spine14:para0825 to COTE:Y1V07.5:spine14:para0826"], span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y1V07.5"}}
- {id: H02, event: "Confesses to Ayanokōji after a staged double date; is refused; leaves with thanks and tears", occurred: "Y1V07.5", disclosed: "Y1V07.5", known_to_character: "knows his stated reason only", evidence: ["COTE:Y1V07.5:spine14:para0859 to COTE:Y1V07.5:spine14:para0920"], span: {valid_from: "Y1V07.5", valid_until: null, closed_by: null, evidence_through: "Y1V07.5"}}
- {id: H03, event: "Confronts Kei, slaps her once, calls it even", occurred: "Y2V01", disclosed: "Y2V01", known_to_character: "knows", evidence: ["COTE:Y2V01:spine15:para0904 to COTE:Y2V01:spine15:para0989"], span: {valid_from: "Y2V01", valid_until: null, closed_by: null, evidence_through: "Y2V01"}}
- {id: H04, event: "Pitches and helps run the winning maid café", occurred: "Y2V05 to Y2V07", disclosed: "Y2V05 to Y2V07", known_to_character: "knows; told afterwards that Horikita withheld part of the plan", evidence: ["COTE:Y2V05:spine11:para0149 to COTE:Y2V05:spine11:para0235", "COTE:Y2V07:spine16:para0007", "COTE:Y2V07:spine18:para0142"], span: {valid_from: "Y2V05", valid_until: null, closed_by: null, evidence_through: "Y2V07"}}
- {id: H05, event: "Tempted and then threatened by Tsubaki Sakurako; keeps it secret, does not comply, finally tells Ayanokōji", occurred: "Y2V06 to Y2V07", disclosed: "Y2V06, Y2V07", known_to_character: "knows the pressure; not shown to know its purpose or Ayanokōji's use of it", evidence: ["COTE:Y2V06:spine15:para0554 to COTE:Y2V06:spine15:para0582", "COTE:Y2V07:spine18:para0234 to COTE:Y2V07:spine18:para0244"], span: {valid_from: "Y2V06", valid_until: null, closed_by: null, evidence_through: "Y2V07"}}
- {id: H06, event: "Is promised by Ayanokōji that he will protect Kei if she cannot", occurred: "Y2V09.5", disclosed: "Y2V09.5", known_to_character: "knows the promise; not that it was insincere", evidence: ["COTE:Y2V09.5:spine15:para0742 to COTE:Y2V09.5:spine15:para0753"], span: {valid_from: "Y2V09.5", valid_until: null, closed_by: null, evidence_through: "Y2V09.5"}}
- {id: H07, event: "Protests the break-up, helps fetch Kei's belongings, treats Ayanokōji coldly", occurred: "Y2V12.5", disclosed: "Y2V12.5", known_to_character: "doubts the official version that Kei ended it", evidence: ["COTE:Y2V12.5:spine17:para0002 to COTE:Y2V12.5:spine17:para0004", "COTE:Y2V12.5:spine19:para0014 to COTE:Y2V12.5:spine19:para0017", "COTE:Y2V12.5:spine21:para0004 to COTE:Y2V12.5:spine21:para0011"], span: {valid_from: "Y2V12.5", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}}
- {id: H08, event: "Is hunted as a VIP, tells Sudō to leave her; her class is wiped out", occurred: "Y3V03", disclosed: "Y3V03", known_to_character: "suspects the VIPs were identified during Ayanokōji's visit", evidence: ["COTE:Y3V03:spine20:para0277 to COTE:Y3V03:spine20:para0311", "COTE:Y3V03:spine20:para0454 to COTE:Y3V03:spine20:para0464", "COTE:Y3V03:spine21:para0288"], span: {valid_from: "Y3V03", valid_until: null, closed_by: null, evidence_through: "Y3V03"}}
motives:
- {id: M01, motive: "Have nothing false standing between herself and a friend", protected_interest: "Self-respect; a friendship she can go on seeing as one", basis: ENACTED, yields_to: ["Shame when the hidden thing is her own wish (Y2V06)"], span: {valid_from: "Y2V01", valid_until: null, closed_by: null, evidence_through: "Y2V06"}, evidence: ["COTE:Y2V01:spine15:para0939 to COTE:Y2V01:spine15:para0942", "COTE:Y2V01:spine15:para0965 to COTE:Y2V01:spine15:para0968"]}
- {id: M02, motive: "See Kei cared for", protected_interest: "Kei's happiness and dignity", basis: SELF_REPORT, yields_to: ["Kei's own wish for quiet"], span: {valid_from: "Y2V09", valid_until: null, closed_by: null, evidence_through: "Y3V05"}, evidence: ["COTE:Y2V09:spine18:para0087 to COTE:Y2V09:spine18:para0089", "COTE:Y2V09.5:spine15:para0742 to COTE:Y2V09.5:spine15:para0743", "COTE:Y3V05:spine13:para0206"]}
- {id: M03, motive: "Be loved by the person she likes", protected_interest: "An ordinary happy romance", basis: SELF_REPORT, yields_to: ["M02"], span: {valid_from: "Y1V06", valid_until: "Y2V06", closed_by: null, evidence_through: "Y2V06"}, evidence: ["COTE:Y1V06:spine14:para0650", "COTE:Y1V07.5:spine11:para0387", "COTE:Y1V11.5:spine16:para0261", "COTE:Y2V04.5:spine14:para0730", "COTE:Y2V06:spine15:para0571 to COTE:Y2V06:spine15:para0582"]}
- {id: M04, motive: "Be of use to the class and not come last", protected_interest: "Standing and belonging", basis: SELF_REPORT, yields_to: ["Fear of expulsion"], span: {valid_from: "Y2V04.5", valid_until: null, closed_by: null, evidence_through: "Y2V05"}, evidence: ["COTE:Y2V04.5:spine15:para0570 to COTE:Y2V04.5:spine15:para0597", "COTE:Y2V05:spine11:para0155"]}
rules:
- id: R01
  revises: null
  trigger: "She becomes sure that a friend is hiding something that concerns them both"
  appraisal: "If this stays unsaid we are no longer friends"
  competing_priorities: ["Keeping the peace", "Fear of the answer"]
  winning_priority: "The answer"
  response_family: ["finds a private place", "hedges, then asks the exact question", "admits her own share first", "in the one full case slaps the friend without warning, only then calls it even, and apologises for the blow"]
  excludes: ["spreading it as revenge", "breaking off without asking", "a long campaign of coldness toward the friend"]
  counterconditions: ["The hidden matter is her own guilty wish: R02 applies", "The other person outranks her and is a stranger: R05 applies"]
  alternatives: ["Fear of losing her place in the group", "Jealousy seeking relief"]
  characteristic_error: "Acts on a small audience of confidantes before asking the person herself"
  relationship_scope: "Friends; a milder form with Ayanokōji"
  mode: MIXED
  support_class: BOUNDED_EXTRAPOLATION
  maturity: OBSERVED
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y2V01 confronts Kei; weaker echoes, not the same trigger: Y1V07.5 raises her own old cruelty, Y2V09.5 telephones Ayanokōji about Kei"]
  evidence: ["COTE:Y1V07.5:spine14:para0818 to COTE:Y1V07.5:spine14:para0840", "COTE:Y2V01:spine15:para0904 to COTE:Y2V01:spine15:para0989", "COTE:Y2V09.5:spine15:para0704 to COTE:Y2V09.5:spine15:para0748"]
  counterevidence: ["COTE:Y1V07.5:spine11:para0439 to COTE:Y1V07.5:spine11:para0453", "COTE:Y1V06:spine16:para0229"]
  disconfirmed_by: "She knowingly lets a serious concealment by Kei pass without ever raising it"
  span: {valid_from: "Y1V07.5", valid_until: null, closed_by: null, evidence_through: "Y2V09.5"}
  tests: []
- id: R02
  revises: null
  trigger: "Her own wish for Ayanokōji is stirred, or someone uses it against Kei"
  appraisal: "I should not be feeling this"
  competing_priorities: ["M03", "M02"]
  winning_priority: "Not harming Kei, at her own expense"
  response_family: ["bolts with a joke", "blames herself", "goes absent-minded and says nothing", "goes to hear the tempter out, by Ayanokōji's later account, but does not take the offer", "tells one person when she can bear no more"]
  excludes: ["helping to have Kei expelled", "asking Kei to give him up"]
  counterconditions: ["A calm setting and a joking tone: she can admit the feeling outright"]
  alternatives: ["Fear of the person threatening her", "Shock without any real temptation"]
  characteristic_error: "Hides the pressure so long that others decide how it is resolved"
  relationship_scope: "Kei and Ayanokōji"
  mode: ACUTE_STRESS
  support_class: BOUNDED_EXTRAPOLATION
  maturity: OBSERVED
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y2V06 to Y2V07, one connected episode"]
  evidence: ["COTE:Y2V06:spine15:para0416 to COTE:Y2V06:spine15:para0418", "COTE:Y2V06:spine15:para0545 to COTE:Y2V06:spine15:para0582", "COTE:Y2V07:spine11:para0192 to COTE:Y2V07:spine11:para0205", "COTE:Y2V07:spine18:para0237 to COTE:Y2V07:spine18:para0244"]
  counterevidence: ["COTE:Y2V04.5:spine14:para0727 to COTE:Y2V04.5:spine14:para0730"]
  disconfirmed_by: "She accepts an advantage gained at Kei's cost"
  span: {valid_from: "Y2V06", valid_until: null, closed_by: null, evidence_through: "Y2V07"}
  tests: []
- id: R03
  revises: null
  trigger: "Kei is hurt or cannot speak for herself"
  appraisal: "She is not to blame; somebody has to say it"
  competing_priorities: ["Politeness", "Her own feeling for Ayanokōji"]
  winning_priority: "Kei's side"
  response_family: ["gives a loud plain verdict", "asks the third party directly, more than once", "steps bodily in between", "brings food, answers messages, fetches belongings"]
  excludes: ["balanced arbitration", "telling Kei to put up with it", "excusing him because she once loved him"]
  counterconditions: ["A class celebration: cold looks only", "Kei asks for quiet"]
  alternatives: ["A way of staying close to Ayanokōji's affairs", "Enjoyment of drama"]
  characteristic_error: "Takes a promise or an arranged meeting for a repaired relationship"
  relationship_scope: "Kei"
  mode: ORDINARY_DOMINANT
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y2V09 bench and Ichinose", "Y2V09.5 illness and call", "Y2V10 stands in front of Kei", "Y2V12.5 break-up", "Y3V05 ship"]
  evidence: ["COTE:Y2V09:spine18:para0069 to COTE:Y2V09:spine18:para0089", "COTE:Y2V09:spine18:para0152 to COTE:Y2V09:spine18:para0161", "COTE:Y2V09.5:spine15:para0213 to COTE:Y2V09.5:spine15:para0216", "COTE:Y2V10:spine17:para0195 to COTE:Y2V10:spine17:para0196", "COTE:Y2V12.5:spine19:para0014 to COTE:Y2V12.5:spine19:para0017", "COTE:Y3V05:spine13:para0201 to COTE:Y3V05:spine13:para0208"]
  counterevidence: ["COTE:Y2V09:spine18:para0096 to COTE:Y2V09:spine18:para0098"]
  disconfirmed_by: "She sides with Ayanokōji against Kei on a matter of how Kei was treated"
  span: {valid_from: "Y2V09", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
  tests: []
- id: R04
  revises: null
  trigger: "She has an idea she believes in, or a task she has taken on"
  appraisal: "This can win; let me show you"
  competing_priorities: ["Shyness toward stronger classmates", "Fear of failing"]
  winning_priority: "Making it happen"
  response_family: ["stages a demonstration", "shares the cost and the paperwork with friends", "defends the price", "steadies herself with a slap on the cheeks and works"]
  excludes: ["claiming sole credit", "lecturing on strategy", "sulking over being kept uninformed once it has succeeded"]
  counterconditions: ["Abstract study or puzzles: she looks for help", "A blunt refusal by someone stronger: she hangs her head"]
  alternatives: ["Wish for the promised reward", "Pleasure in dressing up with friends"]
  characteristic_error: "Relies on enthusiasm where the other person needs leverage"
  relationship_scope: "Class projects"
  mode: ORDINARY_DOMINANT
  support_class: BOUNDED_EXTRAPOLATION
  maturity: OBSERVED
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y2V05 to Y2V07, one project"]
  evidence: ["COTE:Y2V05:spine11:para0149 to COTE:Y2V05:spine11:para0235", "COTE:Y2V07:spine14:para0019 to COTE:Y2V07:spine14:para0043", "COTE:Y2V07:spine15:para0068 to COTE:Y2V07:spine15:para0072", "COTE:Y2V07:spine18:para0142"]
  counterevidence: ["COTE:Y2V05:spine13:para0333"]
  disconfirmed_by: "Given an open call for ideas in her own field, she stays passive"
  span: {valid_from: "Y2V05", valid_until: null, closed_by: null, evidence_through: "Y2V07"}
  tests: []
- id: R05
  revises: null
  trigger: "A powerful or violent presence arrives without warning"
  appraisal: "This is beyond me"
  competing_priorities: ["Standing by her companions"]
  winning_priority: "Making herself small"
  response_family: ["goes silent or hides", "talks excitedly once it is over", "with time to think, may put the group's interest first"]
  excludes: ["quick-witted intervention", "bargaining with the threat"]
  counterconditions: ["The newcomer is a girl of her own year and Kei is the target: she steps forward"]
  alternatives: ["Ordinary deference to a senior", "Sensible caution of a protected role in the game"]
  characteristic_error: "Leaves the first move to others"
  relationship_scope: "Strangers with power; attackers"
  mode: ACUTE_STRESS
  support_class: BOUNDED_EXTRAPOLATION
  maturity: OBSERVED
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y1V07.5 Nagumo", "Y3V03 hides in the tent, while also holding a protected role"]
  evidence: ["COTE:Y1V07.5:spine14:para0453", "COTE:Y1V07.5:spine14:para0515 to COTE:Y1V07.5:spine14:para0516", "COTE:Y3V03:spine20:para0304"]
  counterevidence: ["COTE:Y2V10:spine17:para0195 to COTE:Y2V10:spine17:para0196", "COTE:Y3V03:spine20:para0307"]
  disconfirmed_by: "She promptly confronts a powerful stranger on her own initiative"
  span: {valid_from: "Y1V07.5", valid_until: null, closed_by: null, evidence_through: "Y3V03"}
  tests: []
- id: R06
  revises: null
  trigger: "Someone near her is grieving or blaming herself"
  appraisal: "She should not carry this alone"
  competing_priorities: ["Her own sadness", "Practical talk"]
  winning_priority: "Comfort"
  response_family: ["short reassurance", "touch of the hand", "lets the person leave when she wants to"]
  excludes: ["arguing about who was right", "using the grief to make a point"]
  counterconditions: ["The grief is Kei's and long: she over-organises cheer, touches the sore spot by accident and hurries to another subject, and hopes to see the couple reconciled while they are still together"]
  alternatives: ["Discomfort with silence"]
  characteristic_error: "Believes that company and fun can heal what they cannot"
  relationship_scope: "Friends"
  mode: ORDINARY_DOMINANT
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y2V09.5 outing with Kei", "Y3V01 efforts to cheer Kei", "Y3V05 Wang Mei-Yu", "COTE:Y2V09.5:spine15:para0223 to COTE:Y2V09.5:spine15:para0256"]
  evidence: ["COTE:Y2V09.5:spine15:para0263 to COTE:Y2V09.5:spine15:para0286", "COTE:Y3V01:spine18:para0011", "COTE:Y3V05:spine13:para0264 to COTE:Y3V05:spine13:para0275", "COTE:Y3V05:spine13:para0291 to COTE:Y3V05:spine13:para0292"]
  counterevidence: []
  disconfirmed_by: "She repeatedly meets a friend's distress with impatience"
  span: {valid_from: "Y2V09.5", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
  tests: []
knowledge:
- {id: K01, proposition: "Ayanokōji refused her because he does not love anyone yet", state: "was told so; accepts it, in Y1V11.5 adds her own guess about Kei", route: "his statement, then observation", from: "Ayanokōji", false_belief: "partial: his narration gives Kei's usefulness as the chief reason", evidence: ["COTE:Y1V07.5:spine14:para0874 to COTE:Y1V07.5:spine14:para0884", "COTE:Y1V07.5:spine14:para1064 to COTE:Y1V07.5:spine14:para1068", "COTE:Y1V11.5:spine16:para0231 to COTE:Y1V11.5:spine16:para0246"], span: {valid_from: "Y1V07.5", valid_until: null, closed_by: null, evidence_through: "Y1V11.5"}}
- {id: K02, proposition: "Kei overheard the confession", state: "not shown to know", route: "narration only", from: null, false_belief: false, evidence: ["COTE:Y1V07.5:spine14:para0862"], span: {valid_from: "Y1V07.5", valid_until: null, closed_by: null, evidence_through: "Y1V07.5"}}
- {id: K03, proposition: "Kei and Ayanokōji love each other", state: "infers it (Y1V11.5), then knows they are dating (Y2V01)", route: "watching him; Kei's admission", from: "Karuizawa Kei", false_belief: false, evidence: ["COTE:Y1V11.5:spine16:para0246 to COTE:Y1V11.5:spine16:para0256", "COTE:Y2V01:spine15:para0950 to COTE:Y2V01:spine15:para0958"], span: {valid_from: "Y1V11.5", valid_until: null, closed_by: null, evidence_through: "Y2V01"}}
- {id: K04, proposition: "Kei was bullied before this school", state: "told nearly everything; some secret with Ayanokōji is still kept from her", route: "disclosure arranged by Ayanokōji", from: "Karuizawa Kei", false_belief: false, evidence: ["COTE:Y2V07:spine18:para0244", "COTE:Y3V01:spine19:para0190"], span: {valid_from: "Y2V07", valid_until: null, closed_by: null, evidence_through: "Y3V01"}}
- {id: K05, proposition: "Ayanokōji will protect Kei if Satō cannot", state: "believed", route: "his promise by telephone", from: "Ayanokōji", false_belief: true, evidence: ["COTE:Y2V09.5:spine15:para0747 to COTE:Y2V09.5:spine15:para0753"], span: {valid_from: "Y2V09.5", valid_until: "Y2V12.5", closed_by: "Y2V12.5", evidence_through: "Y2V09.5"}}
- {id: K06, proposition: "Kei was the one who ended the relationship", state: "rejects it, correctly", route: "knowledge of Kei", from: "official account", false_belief: false, evidence: ["COTE:Y2V12.5:spine17:para0002 to COTE:Y2V12.5:spine17:para0003", "COTE:Y2V12.5:spine19:para0016 to COTE:Y2V12.5:spine19:para0017"], span: {valid_from: "Y2V12.5", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}}
relationships:
- {id: D01, toward: COTE_CHAR_KARUIZAWA_KEI, trust: "Very high; tested by one betrayal and restored (Y2V01)", leverage_and_dependence: "Mutual support; she needed Kei's experience in Y1V07.5, from Y2V09 Kei leans on her", disclosure: "High both ways, except Tsubaki's pressure while it lasted (Y2V06 to Y2V07)", refusal_capacity: "Real: she made the friendship conditional on the truth (Y2V01)", modifies: ["R01", "R03", "R06"], span: {valid_from: "Y1V07.5", valid_until: null, closed_by: null, evidence_through: "Y3V05"}, evidence: ["COTE:Y1V07.5:spine11:para0367 to COTE:Y1V07.5:spine11:para0371", "COTE:Y2V01:spine15:para0942", "COTE:Y2V09.5:spine15:para0571 to COTE:Y2V09.5:spine15:para0576", "COTE:Y3V05:spine13:para0206"]}
- {id: D02, toward: COTE_CHAR_AYANOKOJI_KIYOTAKA, trust: "Y1V07.5: 'surely kind'; Y2V09.5: believes his promise to protect Kei; Y2V12.5: cool after the break-up; Y3V05: 'unfair' and cold", leverage_and_dependence: "He managed her affection and her loyalty; she never saw it", disclosure: "Frank about feelings and doubts", refusal_capacity: "Grows: teases (Y2V04.5), questions (Y2V09.5), then judges him (Y3V05)", modifies: ["R02", "R03"], span: {valid_from: "Y1V07.5", valid_until: null, closed_by: null, evidence_through: "Y3V05"}, evidence: ["COTE:Y1V07.5:spine14:para0299", "COTE:Y2V09.5:spine15:para0748 to COTE:Y2V09.5:spine15:para0753", "COTE:Y2V12.5:spine21:para0011", "COTE:Y3V05:spine13:para0206 to COTE:Y3V05:spine13:para0208"]}
- {id: D03, toward: COTE_CHAR_MATSUSHITA_CHIAKI, trust: "Confides in her", leverage_and_dependence: "Unaware of being steered; Matsushita also intercedes for her", disclosure: "The refusal, her guesses; not Tsubaki", refusal_capacity: "Seldom tested; playfully claims a partner back from her", modifies: ["R04"], span: {valid_from: "Y1V11.5", valid_until: null, closed_by: null, evidence_through: "Y2V07"}, evidence: ["COTE:Y1V11.5:spine16:para0148 to COTE:Y1V11.5:spine16:para0152", "COTE:Y2V04.5:spine15:para0245", "COTE:Y2V07:spine11:para0194 to COTE:Y2V07:spine11:para0208", "COTE:Y2V07:spine14:para0043 to COTE:Y2V07:spine14:para0045"]}
- {id: D04, toward: COTE_CHAR_HORIKITA_SUZUNE, trust: "From target of spite (Y1V01) to accepted leader (by Y2V04.5)", leverage_and_dependence: "Needs her approval and tuition (from Y2V04.5)", disclosure: "Practical only", refusal_capacity: "Argues a point of price (Y2V05)", modifies: ["R04"], span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y2V07"}, evidence: ["COTE:Y1V01:spine30:para0062", "COTE:Y2V04.5:spine15:para0589 to COTE:Y2V04.5:spine15:para0599", "COTE:Y2V05:spine11:para0225", "COTE:Y2V07:spine18:para0142"]}
- {id: D05, toward: COTE_CHAR_ONODERA_KAYANO, trust: "Low", leverage_and_dependence: "None seen", disclosure: "Dislike known through others", refusal_capacity: "Avoids her", modifies: [], span: {valid_from: "Y1V09", valid_until: null, closed_by: null, evidence_through: "Y3V05"}, evidence: ["COTE:Y1V09:spine16:para0393 to COTE:Y1V09:spine16:para0398", "COTE:Y2V11:spine16:para0391 to COTE:Y2V11:spine16:para0399", "COTE:Y3V05:spine13:para0160"]}
ordinary_life:
- {id: P01, item: "Fashion design; browses it alone, imagines a career", category: EXPLICIT_PREFERENCE, audience_and_constraint: "Said on a date, on being asked", occurrences: ["Y1V07.5"], evidence: ["COTE:Y1V07.5:spine14:para0749 to COTE:Y1V07.5:spine14:para0755"], span: {valid_from: "Y1V07.5", valid_until: null, closed_by: null, evidence_through: "Y1V07.5"}}
- {id: P02, item: "A large girl-idol group; a song from an animated love film", category: EXPLICIT_PREFERENCE, audience_and_constraint: "Volunteered on the date", occurrences: ["Y1V07.5"], evidence: ["COTE:Y1V07.5:spine14:para0257 to COTE:Y1V07.5:spine14:para0262", "COTE:Y1V07.5:spine14:para0277 to COTE:Y1V07.5:spine14:para0281"], span: {valid_from: "Y1V07.5", valid_until: null, closed_by: null, evidence_through: "Y1V07.5"}}
- {id: P03, item: "Misses her cat at home", category: EXPLICIT_PREFERENCE, audience_and_constraint: "Answer to a question after thought", occurrences: ["Y1V07.5"], evidence: ["COTE:Y1V07.5:spine14:para0319"], span: {valid_from: "Y1V07.5", valid_until: null, closed_by: null, evidence_through: "Y1V07.5"}}
- {id: P04, item: "Company of friends in free time", category: REPEATED_VOLUNTARY_CHOICE, audience_and_constraint: "Alone is boring, she says", occurrences: ["Y1V07.5", "Y1V11.5", "Y2V09.5"], evidence: ["COTE:Y1V07.5:spine14:para0747", "COTE:Y1V11.5:spine16:para0125", "COTE:Y2V09.5:spine15:para0286"], span: {valid_from: "Y1V07.5", valid_until: null, closed_by: null, evidence_through: "Y2V09.5"}}
- {id: P05, item: "Studying", category: ACCOMMODATION, audience_and_constraint: "For a partner, then from fear of last place", occurrences: ["Y1V06", "Y2V04.5"], evidence: ["COTE:Y1V06:spine14:para0594", "COTE:Y1V06:spine16:para0220", "COTE:Y1V07.5:spine14:para0762", "COTE:Y2V04.5:spine15:para0597"], span: {valid_from: "Y1V06", valid_until: null, closed_by: null, evidence_through: "Y2V04.5"}}
- {id: P06, item: "Food, daily routine, family beyond a mother and a cat", category: UNKNOWN, audience_and_constraint: "Not shown", occurrences: [], evidence: [], span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
written_speech:
- {id: V01, recipient_or_mode: "Friends, girls", self_reference: "私", address: "軽井沢さん to Kei's face until November of Year 2, then 恵ちゃん (of Kei to Ayanokōji, both forms already in Y2V04.5); 松下さん, みーちゃん", register: "Quick, casual, youthful; teasing; exclamations", under_stress: "Hedge, false starts, then an exact question; anger is short and without slang", would_be_wrong: "Icy sarcasm, long smooth argument, crude abuse to a friend's face", voice_coverage: C, voice_permission: VOICE_PARAPHRASE_ONLY, evidence: ["COTE:Y1V11.5:spine16:para0213", "COTE:Y1V11.5:spine16:para0259 to COTE:Y1V11.5:spine16:para0261", "COTE:Y2V01:spine15:para0904 to COTE:Y2V01:spine15:para0976", "COTE:Y2V04.5:spine14:para0690 to COTE:Y2V04.5:spine14:para0749", "COTE:Y2V04.5:spine15:para0140 to COTE:Y2V04.5:spine15:para0147", "COTE:Y2V04.5:spine15:para0587", "COTE:Y2V07:spine11:para0442 to COTE:Y2V07:spine11:para0446", "COTE:Y2V09:spine18:para0017 to COTE:Y2V09:spine18:para0089"], span: {valid_from: "Y1V11.5", valid_until: null, closed_by: null, evidence_through: "Y2V09"}}
- {id: V02, recipient_or_mode: "Ayanokōji", self_reference: "私", address: "綾小路くん", register: "In Year 1 flustered when alone and serious with him, but forward in company: claims the seat beside him, flatters him, takes his arm and keeps hold when told to stop; easy and joking in Year 2", under_stress: "Repeats the opening syllable, laughs, leaves quickly", would_be_wrong: "Seductive poise; using his first name", voice_coverage: C, voice_permission: VOICE_PARAPHRASE_ONLY, evidence: ["COTE:Y1V06:spine11:para0078 to COTE:Y1V06:spine11:para0105", "COTE:Y1V06:spine14:para0650 to COTE:Y1V06:spine14:para0688", "COTE:Y1V06:spine15:para0547 to COTE:Y1V06:spine15:para0552", "COTE:Y1V07.5:spine14:para0859 to COTE:Y1V07.5:spine14:para0920", "COTE:Y2V10:spine11:para0059 to COTE:Y2V10:spine11:para0061", "COTE:Y2V11:spine16:para0375 to COTE:Y2V11:spine16:para0382"], span: {valid_from: "Y1V06", valid_until: null, closed_by: null, evidence_through: "Y2V11"}}
- {id: V03, recipient_or_mode: "Mixed circle of classmates", self_reference: "私", address: "surname with さん or くん; みーちゃん, 恵ちゃん", register: "Subdued, trailing endings, sentences completed by feeling", under_stress: "A burst of what she had held back, then gentleness", would_be_wrong: "Rhetorical denunciation", voice_coverage: C, voice_permission: VOICE_PARAPHRASE_ONLY, evidence: ["COTE:Y3V05:spine13:para0187 to COTE:Y3V05:spine13:para0292"], span: {valid_from: "Y3V05", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
abilities:
- {id: A01, capacity: "Reading the feelings of people she loves", demonstrated: true, limits: "Sees that something is wrong, often not why; reassures herself too fast", willingness: High, evidence: ["COTE:Y1V11.5:spine16:para0246 to COTE:Y1V11.5:spine16:para0253", "COTE:Y2V04.5:spine14:para0626 to COTE:Y2V04.5:spine14:para0628", "COTE:Y2V09:spine18:para0008 to COTE:Y2V09:spine18:para0009", "COTE:Y2V09.5:spine15:para0226 to COTE:Y2V09.5:spine15:para0229"], span: {valid_from: "Y1V11.5", valid_until: null, closed_by: null, evidence_through: "Y2V09.5"}}
- {id: A02, capacity: "Starting and staffing a class project; warmth with guests", demonstrated: true, limits: "Stiff at first; cannot compel a reluctant stronger classmate", willingness: "High when the idea is hers", evidence: ["COTE:Y2V05:spine11:para0149 to COTE:Y2V05:spine11:para0235", "COTE:Y2V07:spine15:para0102 to COTE:Y2V07:spine15:para0108", "COTE:Y2V07:spine16:para0464"], span: {valid_from: "Y2V05", valid_until: null, closed_by: null, evidence_through: "Y2V07"}}
- {id: A03, capacity: "Schoolwork and abstract reasoning", demonstrated: true, limits: "Near the bottom in Year 1; loses the thread of a logical explanation. LIMITATION, not unwillingness alone", willingness: "Rises from fear of being last (Y2V04.5)", evidence: ["COTE:Y1V10:spine12:para0049", "COTE:Y2V04.5:spine15:para0263 to COTE:Y2V04.5:spine15:para0277", "COTE:Y2V04.5:spine15:para0570 to COTE:Y2V04.5:spine15:para0599"], span: {valid_from: "Y1V10", valid_until: null, closed_by: null, evidence_through: "Y2V04.5"}}
- {id: A04, capacity: "Keeping a dangerous confidence", demonstrated: UNKNOWN, limits: "Shared a suspicion about Kei with friends; no leak of Kei's past is shown", willingness: "Appears high after November of Year 2", evidence: ["COTE:Y2V01:spine15:para0939", "COTE:Y2V07:spine18:para0244"], span: {valid_from: "Y2V01", valid_until: null, closed_by: null, evidence_through: "Y2V07"}}
stress:
- {load: "Refusal by the person she loves", observed_change: "Forced smile, thanks, tears, runs home", recovery: "Tells friends calmly by spring; eyes still follow him", singular: true, evidence: ["COTE:Y1V07.5:spine14:para0869 to COTE:Y1V07.5:spine14:para0920", "COTE:Y1V11.5:spine16:para0222 to COTE:Y1V11.5:spine16:para0224", "COTE:Y1V11.5:spine16:para0261"], span: {valid_from: "Y1V07.5", valid_until: null, closed_by: null, evidence_through: "Y1V11.5"}}
- {load: "Seeing the couple; secret threats", observed_change: "Flight, crouching, weeks of absent-mindedness", recovery: "Tells Ayanokōji; Kei's disclosure; back to work", singular: true, evidence: ["COTE:Y2V06:spine15:para0416 to COTE:Y2V06:spine15:para0418", "COTE:Y2V06:spine15:para0545 to COTE:Y2V06:spine15:para0582", "COTE:Y2V07:spine11:para0192 to COTE:Y2V07:spine11:para0205", "COTE:Y2V07:spine18:para0240 to COTE:Y2V07:spine18:para0244"], span: {valid_from: "Y2V06", valid_until: null, closed_by: null, evidence_through: "Y2V07"}}
- {load: "Being hunted in the survival game", observed_change: "Hid earlier; under fire speaks haltingly but reasons for the class", recovery: "Not shown", singular: true, evidence: ["COTE:Y3V03:spine20:para0281 to COTE:Y3V03:spine20:para0307"], span: {valid_from: "Y3V03", valid_until: null, closed_by: null, evidence_through: "Y3V03"}}
negative_constraints:
- {id: N01, unlikely: "Gains by Kei's expulsion or humiliation", basis: REFUSAL, scope: "Tested by temptation and threat", evidence: ["COTE:Y2V07:spine18:para0240", "COTE:Y2V07:spine18:para0244"], span: {valid_from: "Y2V07", valid_until: null, closed_by: null, evidence_through: "Y2V07"}}
- {id: N02, unlikely: "Abuses or blackmails someone who has refused her", basis: REPEATED_CHOICE_AGAINST, scope: "Ayanokōji after the refusal", evidence: ["COTE:Y1V07.5:spine14:para0884 to COTE:Y1V07.5:spine14:para0908", "COTE:Y1V11.5:spine16:para0236", "COTE:Y1V11.5:spine16:para0280 to COTE:Y1V11.5:spine16:para0288"], span: {valid_from: "Y1V07.5", valid_until: null, closed_by: null, evidence_through: "Y1V11.5"}}
- {id: N03, unlikely: "Carries on a settled quarrel with a friend", basis: REPEATED_CHOICE_AGAINST, scope: "Kei after the slap", evidence: ["COTE:Y2V01:spine15:para0974 to COTE:Y2V01:spine15:para0989", "COTE:Y2V04.5:spine14:para0745 to COTE:Y2V04.5:spine14:para0749"], span: {valid_from: "Y2V01", valid_until: null, closed_by: null, evidence_through: "Y2V04.5"}}
- {id: N04, unlikely: "Turns a class occasion into a personal scene", basis: REPEATED_CHOICE_AGAINST, scope: "One party; similar restraint in Y3V05", evidence: ["COTE:Y2V12.5:spine21:para0004", "COTE:Y3V05:spine13:para0207 to COTE:Y3V05:spine13:para0208"], span: {valid_from: "Y2V12.5", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
counterexamples:
- {id: X01, against: R01, conduct: "Disguises the double date as chance; tells Kei she met Ayanokōji by accident", resolution: "Embarrassment about how much she wants something; no friend's interest was at stake as far as she knew", evidence: ["COTE:Y1V07.5:spine11:para0439 to COTE:Y1V07.5:spine11:para0453", "COTE:Y1V06:spine16:para0229"], span: {valid_from: "Y1V06", valid_until: null, closed_by: null, evidence_through: "Y1V07.5"}}
- {id: X02, against: R01, conduct: "Does not tell Kei or Matsushita about Tsubaki", resolution: "Bound by R02: the matter exposed her own wish", evidence: ["COTE:Y2V07:spine11:para0200 to COTE:Y2V07:spine11:para0205", "COTE:Y2V07:spine18:para0240"], span: {valid_from: "Y2V07", valid_until: null, closed_by: null, evidence_through: "Y2V07"}}
- {id: X03, against: R05, conduct: "Slides in front of Kei when Ichinose enters", resolution: "A peer, not a stranger with power; possibly growth", evidence: ["COTE:Y2V10:spine17:para0195 to COTE:Y2V10:spine17:para0196"], span: {valid_from: "Y2V10", valid_until: null, closed_by: null, evidence_through: "Y2V10"}}
- {id: X04, against: M04, conduct: "Will not say that she would sacrifice herself; objects to a rule that costs low scorers money", resolution: "Real expulsion and real money; the offer of Y3V03 was made inside a game", evidence: ["COTE:Y2V05:spine17:para0973 to COTE:Y2V05:spine17:para0974", "COTE:Y2V05:spine13:para0333", "COTE:Y3V03:spine20:para0307"], span: {valid_from: "Y2V05", valid_until: null, closed_by: null, evidence_through: "Y3V03"}}
scenario_permissions:
- {domain: "canonical encounter", permission: CONTEXT_ANCHORED, voice_permission: VOICE_PARAPHRASE_ONLY, reason: "Well evidenced with Kei and Ayanokōji; Year 3 attitudes rest on one conversation", span: {valid_from: "Y1V06", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {domain: "ordinary social", permission: PORTABLE_BOUNDED, voice_permission: VOICE_PARAPHRASE_ONLY, reason: "Outings, teasing, comfort and errands recur across two years; tastes rest on one date", span: {valid_from: "Y1V06", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {domain: "high-stakes strategy", permission: STRUCTURAL_ONLY, voice_permission: VOICE_PARAPHRASE_ONLY, reason: "She executes, worries and sometimes offers herself; no strategic planning beyond the festival", span: {valid_from: "Y2V05", valid_until: null, closed_by: null, evidence_through: "Y3V03"}}
- {domain: "intimate or romantic", permission: ABSTAIN_CHARACTER_SPECIFIC, voice_permission: VOICE_ABSTAIN, reason: "Only the depicted date, confession and jealousy may be described; she is a minor and there is no sexual content", span: {valid_from: "Y1V06", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {domain: "cross-setting transfer", permission: STRUCTURAL_ONLY, voice_permission: VOICE_PARAPHRASE_ONLY, reason: "Settling accounts with friends, and hiding a shameful wish, could travel as patterns without detail", span: {valid_from: "Y1V07.5", valid_until: null, closed_by: null, evidence_through: "Y2V09.5"}}
abstention:
- {question: "Does she still love Ayanokōji in Year 3?", missing_evidence: "Last explicit evidence is autumn of Year 2; anger on Kei's behalf fits either answer", gate: null, would_resolve: "Interior narration or a direct statement", span: {valid_from: "Y2V08", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {question: "What has Kei not told her?", missing_evidence: "Kei says a secret with Ayanokōji remains and then tells Horikita the whole story; which part Satō lacks is not marked", gate: null, would_resolve: "Kei or Satō naming it", span: {valid_from: "Y2V07", valid_until: null, closed_by: null, evidence_through: "Y3V01"}}
- {question: "Does she know the promise about Kei was insincere?", missing_evidence: "She is angry about how Kei was treated but never mentions the promise", gate: null, would_resolve: "A conversation with Ayanokōji", span: {valid_from: "Y2V12.5", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {question: "Why does she dislike Onodera?", missing_evidence: "No reason is ever given", gate: null, would_resolve: "Any account by either", span: {valid_from: "Y1V09", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {question: "How would she vote if a close friend's expulsion were proposed?", missing_evidence: "Her Y2V05 answers concern herself and an unnamed target", gate: null, would_resolve: "A recorded vote or argument", span: {valid_from: "Y2V05", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
```
