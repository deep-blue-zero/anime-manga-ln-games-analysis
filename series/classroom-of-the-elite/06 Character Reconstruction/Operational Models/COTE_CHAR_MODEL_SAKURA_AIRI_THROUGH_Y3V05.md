---
title: "Sakura Airi: Reconstruction Model through Year 3 Volume 5"
series: "Classroom of the Elite / ようこそ実力至上主義の教室へ"
artifact_type: character_reconstruction_model
status: active_provisional
authority_state: accepted_at_boundary_Y3V05
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
character_id: COTE_CHAR_SAKURA_AIRI
source_boundary: Y3V05
model_version: '1.0'
basis_commit: 7e748fb0688baec7d2b4a1b2f84ee46babbae1cb
calibration: NOT_CALIBRATED_BEYOND_Y2SL
validation_status: "Reviewed against the source by a non-author; sealed probe results and limits in COTE_CHARACTER_VALIDATION_RECORD.md"
do_not_use_as_literary_evidence: true
created_at: '2026-12-22'
---

# Sakura Airi: operational model

Use `@Y1` or `@Y2` for any scene in which Airi (佐倉愛里) is present; her on-page conduct ends with the unanimous vote in Y2V05. `@Y3V05` holds only her own posts from Y2V07 and other people's reports. No rule below may be extended to her off-campus life except as a stated extrapolation. Kiyotaka's estimates of her worth and growth are attributions, never inputs to a rule. The rules describe what she tends to do when frightened, asked, or priced; none of them says that expulsion helped her.

```yaml
identity:
  character_id: COTE_CHAR_SAKURA_AIRI
  names: {ja: "佐倉愛里", romanized: "Sakura Airi", aliases: ["Airi", "愛里", "佐倉", "雫", "Shizuku"]}
  registry_entity_id: null
  monograph: "../../05 Character Monographs/COTE_CHAR_MONOGRAPH_SAKURA_AIRI_THROUGH_Y3V05.md"
source_boundary:
  admitted_through: Y3V05
  excluded: []
  inspection_lanes: [TEXT]
  interior_access: "Own narration only in the Y1V02 opening monologue; own written posts in Y2V07; otherwise Kiyotaka's narration, one Ichinose-side scene in Y1V04.5, and reports by Haruka and Kushida."
  analyst_exposure: Y3V05
envelope:
  behavioral_breadth: robust
  temporal_continuity: robust
  relationship_coverage: specific_deep
  motive_access: direct
  ordinary_life: robust
  stress: robust
  written_voice: unprofiled
  negative_constraints: strong
states:
- id: S-Y1
  selector: "@Y1"
  polity: "POLITY-HORIKITA (class D at entry; class C during Y1V09-Y1V11)"
  role: "Isolated classmate and secret former magazine model; from Y1V06 the fifth member of the Ayanokoji study group."
  self_conception: "Bad with people, useless to the class, yet unable to live alone."
  dominant_tensions: ["wish for company against dread of being looked at", "duty to speak against dread of standing out", "wanting to refuse against doubting her right to refuse"]
  changes_from_prior:
  - {what: "Isolation gives way to a chosen group of friends.", change_cause: DEVELOPMENT, evidence: ["COTE:Y1V06:spine15:para0387", "COTE:Y1V06:spine15:para0394", "COTE:Y1V06:spine15:para0440", "COTE:Y1V07:spine12:para0299-0302"]}
  - {what: "Classmates and reader learn of the modelling work begun in middle school.", change_cause: REVELATION_OF_PRIOR_STATE, evidence: ["COTE:Y1V02:spine34:para0054-0060", "COTE:Y1V02:spine40:para0331-0340"]}
  span: {valid_from: Y1V01, valid_until: Y1V11.5, closed_by: null, evidence_through: Y1V11}
- id: S-Y2
  selector: "@Y2"
  polity: "POLITY-HORIKITA (class D at the start of the year)"
  role: "Lowest-rated member, tied and then alone (Y2V05); Haruka's closest friend; intended festival server; expelled by unanimous vote in Y2V05."
  self_conception: "From Y2V04.5, someone who must change now, starting with what she can alter; at the vote in Y2V05, the person who is not needed."
  dominant_tensions: ["self-chosen change against Haruka's pace and costume", "from Y2V05, love for Kiyotaka against his relationship with Karuizawa", "in Y2V05, Haruka's sacrifice against her own low estimate of herself"]
  changes_from_prior:
  - {what: "States an intention to change appearance and study, and asks how learning works.", change_cause: DEVELOPMENT, evidence: ["COTE:Y2V04.5:spine14:para0210-0217", "COTE:Y2V04.5:spine14:para0252"]}
  - {what: "Learns that Kiyotaka is dating Karuizawa.", change_cause: KNOWLEDGE, evidence: ["COTE:Y2V05:spine12:para0240-0243", "COTE:Y2V05:spine12:para0257"]}
  - {what: "Comforts, instructs and commands Haruka in place of being protected.", change_cause: RELATIONSHIP, evidence: ["COTE:Y2V05:spine17:para0957-0967", "COTE:Y2V05:spine17:para1000-1017"]}
  span: {valid_from: Y2V01, valid_until: Y2V06, closed_by: Y2V05, evidence_through: Y2V05}
- id: S-Y3V04
  selector: "@Y3V04"
  polity: "none (outside the school)"
  role: "Performer under the name Shizuku, known through posts and Haruka's report."
  self_conception: "In Y2V07 posts: a person doing what she can in order not to be ashamed before her best friend. Later self-conception UNKNOWN."
  dominant_tensions: ["UNKNOWN"]
  changes_from_prior:
  - {what: "Removed from the school; resumes public work and passes an audition.", change_cause: CONTEXT, evidence: ["COTE:Y2V07:spine16:para0326-0343", "COTE:Y3V02:spine16:para0331-0333"]}
  span: {valid_from: Y2V07, valid_until: null, closed_by: null, evidence_through: Y3V02}
- id: S-Y3V05
  selector: "@Y3V05"
  polity: "none (outside the school)"
  role: "Named only, as one of those Kiyotaka chose to remove."
  self_conception: "UNKNOWN"
  dominant_tensions: ["UNKNOWN"]
  changes_from_prior: []
  span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}
history:
- {id: H01, event: "Receives a camera from her father and comes to love photography.", occurred: "shortly before middle school", disclosed: "Y1V02, to Kushida and Kiyotaka", known_to_character: "from the event", evidence: ["COTE:Y1V02:spine26:para0090"], span: {valid_from: pre-Y1, valid_until: null, closed_by: null, evidence_through: Y1V02}}
- {id: H02, event: "Models as Shizuku and keeps a daily blog, answering most comments until school entry.", occurred: "from second year of middle school", disclosed: "Y1V02, found by classmates; confirmed with her nod to Ichinose", known_to_character: "from the event", evidence: ["COTE:Y1V02:spine34:para0054-0060", "COTE:Y1V02:spine40:para0329-0334", "COTE:Y1V03:spine27:para0043-0046"], span: {valid_from: pre-Y1, valid_until: Y1V02, closed_by: null, evidence_through: Y1V03}}
- {id: H03, event: "Is stalked by an electronics-shop clerk, confronts him alone, is seized and rescued.", occurred: "letters from soon after entry (Kiyotaka's inference); confrontation in Y1V02", disclosed: "Y1V02", known_to_character: "throughout, concealed", evidence: ["COTE:Y1V02:spine26:para0070-0075", "COTE:Y1V02:spine40:para0276-0292", "COTE:Y1V03:spine27:para0035-0041"], span: {valid_from: Y1V02, valid_until: Y1V03, closed_by: null, evidence_through: Y1V03}}
- {id: H04, event: "Testifies for Sudo and surrenders dated self-portraits as proof.", occurred: "Y1V02", disclosed: "Y1V02", known_to_character: "yes", evidence: ["COTE:Y1V02:spine36:para0200-0203", "COTE:Y1V02:spine38:para0019-0031"], span: {valid_from: Y1V02, valid_until: null, closed_by: null, evidence_through: Y1V02}}
- {id: H05, event: "Refuses Yamauchi's confession in person. Kiyotaka had supplied the letter's wording.", occurred: "Y1V04.5", disclosed: "Y1V04.5, to the reader", known_to_character: "the refusal yes; Kiyotaka's authorship not shown as known", evidence: ["COTE:Y1V04.5:spine26:para0031", "COTE:Y1V04.5:spine26:para0161-0165", "COTE:Y1V04.5:spine26:para0200-0203"], span: {valid_from: Y1V04.5, valid_until: null, closed_by: null, evidence_through: Y1V04.5}}
- {id: H06, event: "Is expelled 38 to 0 after asking the class and Haruka to vote for it.", occurred: "Y2V05", disclosed: "Y2V05", known_to_character: "yes; Kiyotaka's calculation of her character is told only to Chabashira", evidence: ["COTE:Y2V05:spine17:para0987", "COTE:Y2V05:spine17:para1003-1022", "COTE:Y2V05:spine18:para0102-0106"], span: {valid_from: Y2V05, valid_until: null, closed_by: null, evidence_through: Y2V05}}
- {id: H07, event: "Uses about five thousand points before removal to order a maid costume addressed to Kiyotaka.", occurred: "day of the Y2V05 vote", disclosed: "expenditure in Y2V06, contents in Y2V07", known_to_character: "yes; purpose never stated by her", evidence: ["COTE:Y2V06:spine12:para0587-0589", "COTE:Y2V07:spine16:para0196-0208"], span: {valid_from: Y2V05, valid_until: null, closed_by: null, evidence_through: Y2V07}}
motives:
- id: M01
  motive: "To settle for herself when, by whom and in what form she is seen."
  protected_interest: "A self that can appear without being seized by other people's looking."
  basis: ENACTED
  yields_to: ["M02 when silence would injure someone and the proof is hers alone"]
  span: {valid_from: Y1V02, valid_until: null, closed_by: null, evidence_through: Y2V05}
  evidence: ["COTE:Y1V02:spine10:para0008-0010", "COTE:Y1V02:spine26:para0139", "COTE:Y1V03:spine27:para0043-0046", "COTE:Y2V05:spine17:para1088-1092"]
- id: M02
  motive: "Not to regret having kept silent or having cost other people something."
  protected_interest: "A bearable conscience."
  basis: SELF_REPORT
  yields_to: ["UNKNOWN"]
  span: {valid_from: Y1V02, valid_until: null, closed_by: null, evidence_through: Y2V05}
  evidence: ["COTE:Y1V02:spine26:para0178", "COTE:Y1V02:spine36:para0008", "COTE:Y2V05:spine17:para0965-0967"]
- id: M03
  motive: "To have ordinary company without having to earn it."
  protected_interest: "The study group and its pointless conversation."
  basis: SELF_REPORT
  yields_to: ["M02 at the vote (Y2V05)"]
  span: {valid_from: Y1V06, valid_until: Y2V05, closed_by: null, evidence_through: Y2V05}
  evidence: ["COTE:Y1V06:spine15:para0394", "COTE:Y1V07:spine12:para0299-0302"]
- id: M04
  motive: "To be near Kiyotaka and matter to him."
  protected_interest: "An attachment she never declares."
  basis: ENACTED
  yields_to: ["M02; also continues, without confession, after she learns he is dating (Y2V05)"]
  span: {valid_from: Y1V03, valid_until: Y2V05, closed_by: null, evidence_through: Y2V05}
  evidence: ["COTE:Y1V03:spine17:para0256-0258", "COTE:Y1V07.5:spine13:para0675", "COTE:Y2V05:spine13:para0126-0133", "COTE:Y2V05:spine17:para1088-1096"]
- id: M05
  motive: "To become someone who need not be ashamed before Haruka, and to make her voice heard."
  protected_interest: "The friendship as an equal one."
  basis: SELF_REPORT
  yields_to: ["UNKNOWN"]
  span: {valid_from: Y2V07, valid_until: null, closed_by: null, evidence_through: Y2V07}
  evidence: ["COTE:Y2V07:spine16:para0336", "COTE:Y2V07:spine16:para0341-0342"]
rules:
- id: R01
  revises: null
  trigger: "Several people look at or question her when she has not chosen it."
  appraisal: "I will be exposed, and whatever I say will be judged."
  competing_priorities: ["be polite", "get away", "keep the truth to herself"]
  winning_priority: "get away without a quarrel"
  response_family: ["lower eyes and give a short polite denial", "apologise or blame herself", "invoke an errand and leave", "run if laughed at"]
  excludes: ["retorting to the mocker", "appealing to the crowd", "staying to win the exchange"]
  counterconditions: ["someone she cares about is being wronged in front of her", "the exchange is written", "she has already decided on the disclosure"]
  alternatives: ["Mere shyness, with no control over what is hidden", "In Y1V02, specific fear of the clerk coming out as general avoidance"]
  characteristic_error: "Her retreat makes her look as if she is hiding guilt, or leaves a falsehood standing."
  relationship_scope: general
  mode: ORDINARY_DOMINANT
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Kushida questions her in class, Y1V02", "Karuizawa's group laughs, Y1V03", "Kushida appears on the ship, Y1V04", "Ichinose in the changing room, Y1V04.5"]
  evidence: ["COTE:Y1V02:spine24:para0007", "COTE:Y1V02:spine24:para0025", "COTE:Y1V02:spine24:para0039", "COTE:Y1V02:spine24:para0049", "COTE:Y1V03:spine33:para0324-0331", "COTE:Y1V04:spine13:para0232-0235", "COTE:Y1V04.5:spine35:para0019-0033"]
  counterevidence: ["COTE:Y1V03:spine33:para0310-0318", "COTE:Y1V09:spine16:para0726"]
  disconfirmed_by: "Repeated scenes at the same boundary in which strangers' attention leaves her talkative and at ease."
  span: {valid_from: Y1V02, valid_until: Y2V05, closed_by: null, evidence_through: Y1V09}
  tests: []
- id: R02
  revises: null
  trigger: "She alone holds testimony, an answer or a request that nobody else can properly deliver."
  appraisal: "If I let this pass I will regret it; it has to come from me."
  competing_priorities: ["avoid notice", "avoid regret"]
  winning_priority: "avoid regret, after delay"
  response_family: ["hesitate past the comfortable moment, then speak", "decline an offered messenger", "ask one trusted person to stay nearby", "repeat the point once if it is brushed aside"]
  excludes: ["sending a proxy with the answer", "bargaining for a reward", "withdrawing for good after the first refusal"]
  counterconditions: ["no trusted face is present and the audience laughs", "the matter is only a hint that others can overlook"]
  alternatives: ["Kiyotaka's prompting produces the act", "She acts to please him, not to satisfy herself"]
  characteristic_error: "Decides on the act and gives no thought to the other party's next move."
  relationship_scope: general
  mode: MIXED
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["offers testimony, Y1V02", "speaks after dismissal at the hearing, Y1V02", "refuses Yamauchi, Y1V04.5", "asks into the group after Keisei's no, Y1V06"]
  evidence: ["COTE:Y1V02:spine26:para0163-0178", "COTE:Y1V02:spine36:para0182-0203", "COTE:Y1V04.5:spine26:para0161-0179", "COTE:Y1V04.5:spine26:para0200-0203", "COTE:Y1V06:spine15:para0387-0394"]
  counterevidence: ["COTE:Y1V02:spine26:para0228-0234", "COTE:Y1V06:spine14:para0386-0419"]
  disconfirmed_by: "A comparable decision in which she knowingly lets a proxy speak for her and is content."
  span: {valid_from: Y1V02, valid_until: Y2V05, closed_by: null, evidence_through: Y1V06}
  tests: []
- id: R03
  revises: null
  trigger: "A danger or burden seems to belong to her own unfinished life."
  appraisal: "This is what I must do to go forward, and telling someone would hand it over."
  competing_priorities: ["safety", "ownership of the step"]
  winning_priority: "ownership of the step"
  response_family: ["act cheerful or say she has plans", "go alone", "tell the truth only when asked afterwards"]
  excludes: ["announcing a plan and asking for a rescue party", "presenting herself afterwards as a heroine"]
  counterconditions: ["the task requires words before a third party, where she asks for a companion", "a direct question from a trusted person that names the danger"]
  alternatives: ["Shame about the letters explains the silence", "She did hint, and gave up when he did not understand"]
  characteristic_error: "Treats asking for protection as a failure of growth."
  relationship_scope: general
  mode: ACUTE_STRESS
  support_class: BOUNDED_EXTRAPOLATION
  maturity: OBSERVED
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["confronts the clerk, Y1V02"]
  evidence: ["COTE:Y1V02:spine40:para0079-0085", "COTE:Y1V02:spine40:para0276-0292", "COTE:Y1V02:spine40:para0323"]
  counterevidence: ["COTE:Y1V04.5:spine26:para0177-0179"]
  disconfirmed_by: "An equally personal danger in which she discloses the plan beforehand without being discovered."
  span: {valid_from: Y1V02, valid_until: Y1V02, closed_by: null, evidence_through: Y1V04.5}
  tests: []
- id: R04
  revises: null
  trigger: "Worth is measured by contribution and somebody has to be ranked last."
  appraisal: "By that measure the one who is not needed is probably me."
  competing_priorities: ["stay", "be fair by the stated measure", "not be a burden"]
  winning_priority: "not be a burden"
  response_family: ["say aloud that she is of no use", "defend a stronger but disliked candidate", "accept the verdict and thank people, shown only at the Y2V05 vote, after she had been publicly singled out and her friend had offered to go in her place"]
  excludes: ["nominating a substitute", "disputing the measure itself", "asking the class to spare her"]
  counterconditions: ["the measure is unstated and only a rumour or taste is at issue", "her acceptance would directly harm Haruka"]
  alternatives: ["Fear of being resented, not agreement", "Kiyotaka's voice in particular makes the verdict final", "Consent extracted: public ranking, a show of hands, a deadline and a friend held hostage to the outcome left no answer she could bear"]
  characteristic_error: "Takes a present score for a truth about the person."
  relationship_scope: general
  mode: ACUTE_STRESS
  support_class: STRONG_GENERALIZATION
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["fears criticism votes and defends Koenji, Y1V10", "asks to be voted out, Y2V05"]
  evidence: ["COTE:Y1V03:spine27:para0025", "COTE:Y1V10:spine13:para0401", "COTE:Y1V10:spine13:para0447-0449", "COTE:Y2V05:spine17:para0871-0887", "COTE:Y2V05:spine17:para0910", "COTE:Y2V05:spine17:para0947-0950", "COTE:Y2V05:spine17:para0960-0965", "COTE:Y2V05:spine17:para0987", "COTE:Y2V05:spine18:para0104-0106"]
  counterevidence: ["COTE:Y2V04.5:spine14:para0210-0212", "COTE:Y2V07:spine16:para0336"]
  disconfirmed_by: "Her contesting a ranking on her own behalf, at the same boundary."
  span: {valid_from: Y1V03, valid_until: Y2V05, closed_by: null, evidence_through: Y2V07}
  tests: []
- id: R05
  revises: null
  trigger: "A friend is about to be harmed or to give something up for her sake."
  appraisal: "I cannot live with being saved like that."
  competing_priorities: ["own survival", "friend's survival", "friend's wishes"]
  winning_priority: "friend's survival, against the friend's wishes if necessary"
  response_family: ["refuse openly", "thank and hold the friend", "give a direct instruction", "raise her voice once"]
  excludes: ["accepting the sacrifice with tears", "staying silent to spare feelings", "reproaching the friend for past pushing"]
  counterconditions: ["the cost to the friend is trivial or mutual, where she lets herself be helped or teased"]
  alternatives: ["Guilt toward the whole class, with Haruka as the occasion", "Exhaustion under the time limit"]
  characteristic_error: "Leaves the friend with the act she has asked for and only a silent parcel to explain it."
  relationship_scope: [COTE_CHAR_HASEBE_HARUKA, COTE_CHAR_AYANOKOJI_KIYOTAKA]
  mode: ACUTE_STRESS
  support_class: STRONG_GENERALIZATION
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["speaks up for Kiyotaka when he is accused, Y1V03", "votes against Haruka's expulsion, then ends the deadlock, Y2V05"]
  evidence: ["COTE:Y1V03:spine33:para0310-0318", "COTE:Y2V05:spine17:para0913", "COTE:Y2V05:spine17:para0919", "COTE:Y2V05:spine17:para0929-0931", "COTE:Y2V05:spine17:para1001-1017"]
  counterevidence: []
  disconfirmed_by: "Her allowing a close friend to take a severe penalty for her while knowing she could prevent it."
  span: {valid_from: Y1V03, valid_until: Y2V05, closed_by: null, evidence_through: Y2V05}
  tests: []
- id: R06
  revises: null
  trigger: "A trusted friend pushes her into a visible change."
  appraisal: "I want the change, but not all of what you have chosen."
  competing_priorities: ["change", "modesty", "loyalty"]
  winning_priority: "change, with a condition attached"
  response_family: ["protest noisily", "set a reciprocal condition", "go through with it slowly", "say afterwards that it was fun"]
  excludes: ["flat refusal after agreeing", "silent resentment", "enjoying the display as a triumph"]
  counterconditions: ["strangers are present", "the friend breaks a confidence, when she objects outright"]
  alternatives: ["Simple compliance with the stronger personality", "The condition was meant as an escape and failed, as Kiyotaka reads it"]
  characteristic_error: "Underestimates how much a clever condition commits her."
  relationship_scope: [COTE_CHAR_HASEBE_HARUKA]
  mode: ORDINARY_DOMINANT
  support_class: BOUNDED_EXTRAPOLATION
  maturity: OBSERVED
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["private pool, Y2V04.5"]
  evidence: ["COTE:Y2V04.5:spine14:para0041", "COTE:Y2V04.5:spine14:para0052", "COTE:Y2V04.5:spine14:para0104", "COTE:Y2V04.5:spine14:para0123-0127", "COTE:Y2V04.5:spine14:para0202-0205", "COTE:Y2V04.5:spine14:para0370"]
  counterevidence: ["COTE:Y1V07:spine16:para0161", "COTE:Y2V05:spine13:para0124-0131"]
  disconfirmed_by: "Scenes in which she adopts Haruka's plans whole, without protest or terms."
  span: {valid_from: Y2V04.5, valid_until: Y2V05, closed_by: null, evidence_through: Y2V05}
  tests: []
knowledge:
- {id: K01, proposition: "Boys in the class have discovered that she is Shizuku.", state: knows, route: "reads their looks", from: "Y1V02", false_belief: false, evidence: ["COTE:Y1V02:spine36:para0013-0017"], span: {valid_from: Y1V02, valid_until: null, closed_by: null, evidence_through: Y1V02}}
- {id: K02, proposition: "Kiyotaka may be the strategist behind Horikita.", state: suspects, route: "inference from his calm and helpfulness", from: "Y1V07", false_belief: false, evidence: ["COTE:Y1V07:spine16:para0278-0286"], span: {valid_from: Y1V07, valid_until: null, closed_by: null, evidence_through: Y1V07}}
- {id: K03, proposition: "Kiyotaka is safe because his eyes are not frightening.", state: believes, route: "her own reading of eyes", from: "Y1V02", false_belief: "partly: right about predation, silent on his readiness to rank her", evidence: ["COTE:Y1V02:spine32:para0178-0184", "COTE:Y2V05:spine17:para0871-0872"], span: {valid_from: Y1V02, valid_until: null, closed_by: null, evidence_through: Y2V05}}
- {id: K04, proposition: "Kiyotaka wrote the content of Yamauchi's letter.", state: UNKNOWN, route: "never shown to be told", from: null, false_belief: false, evidence: ["COTE:Y1V04.5:spine26:para0031"], span: {valid_from: Y1V04.5, valid_until: null, closed_by: null, evidence_through: Y1V04.5}}
- {id: K05, proposition: "Kiyotaka counted on her character to bring about consent.", state: UNKNOWN, route: "told to Chabashira after she left", from: null, false_belief: false, evidence: ["COTE:Y2V05:spine18:para0102-0106"], span: {valid_from: Y2V05, valid_until: null, closed_by: null, evidence_through: Y2V05}}
relationships:
- id: D01
  toward: COTE_CHAR_AYANOKOJI_KIYOTAKA
  trust: "High from Y1V02, grounded in how he looks at her; not visibly withdrawn at farewell (Y2V05)."
  leverage_and_dependence: "She relies on his presence to speak; he can make a judgement of her worth feel final (Y2V05)."
  disclosure: "Tells him more than anyone in Y1; never declares her attachment; hides the clerk plan (Y1V02)."
  refusal_capacity: "Can contradict and question him on small matters; does not contest his verdict in Y2V05."
  modifies: ["R02: his presence shortens the delay", "R04: his verdict removes resistance (Y2V05)"]
  span: {valid_from: Y1V02, valid_until: Y2V05, closed_by: null, evidence_through: Y2V05}
  evidence: ["COTE:Y1V02:spine32:para0178", "COTE:Y1V02:spine40:para0346-0349", "COTE:Y1V06:spine15:para0573", "COTE:Y1V06:spine15:para0588", "COTE:Y2V05:spine17:para0960", "COTE:Y2V05:spine17:para1088-1096"]
- id: D02
  toward: COTE_CHAR_HASEBE_HARUKA
  trust: "Very high; shared personal history on the island (told in Y2V04.5)."
  leverage_and_dependence: "Leans on her daily in Y2; at the vote (Y2V05) Haruka depends on her."
  disclosure: "Extensive but its content is not given."
  refusal_capacity: "Growing: bargains, disagrees, protests, finally commands (Y2V05)."
  modifies: ["R05: strongest here", "R06: applies to her alone on present evidence"]
  span: {valid_from: Y1V07, valid_until: null, closed_by: null, evidence_through: Y2V07}
  evidence: ["COTE:Y1V07:spine16:para0161", "COTE:Y1V08:spine15:para0214", "COTE:Y2V04.5:spine14:para0208", "COTE:Y2V05:spine17:para1001-1017", "COTE:Y2V07:spine16:para0336"]
- id: D03
  toward: COTE_CHAR_KUSHIDA_KIKYO
  trust: "Owes her an apology in Y1V02; avoids her by Y1V04; reason unstated."
  leverage_and_dependence: "None shown."
  disclosure: "Minimal."
  refusal_capacity: "Leaves."
  modifies: ["R01: triggered by her arrival alone"]
  span: {valid_from: Y1V02, valid_until: Y1V04, closed_by: null, evidence_through: Y1V04}
  evidence: ["COTE:Y1V02:spine32:para0269", "COTE:Y1V04:spine13:para0230-0235"]
- id: D04
  toward: COTE_CHAR_YUKIMURA_TERUHIKO
  trust: "Grateful for teaching."
  leverage_and_dependence: "Depends on his tutoring."
  disclosure: "Limited to test worries."
  refusal_capacity: "Persisted against his first no (Y1V06); proposes his reconciliation with Kiyotaka once the danger passes (Y2V02)."
  modifies: []
  span: {valid_from: Y1V06, valid_until: Y2V05, closed_by: null, evidence_through: Y2V02}
  evidence: ["COTE:Y1V06:spine15:para0392-0394", "COTE:Y1V09:spine16:para0811", "COTE:Y2V02:spine11:para0377-0378"]
- id: D05
  toward: COTE_CHAR_YAMAUCHI_HARUKI
  trust: "None; unease she reproaches herself for."
  leverage_and_dependence: "None."
  disclosure: "Asks why it is her; states the refusal."
  refusal_capacity: "Demonstrated."
  modifies: ["R02: needed a witness"]
  span: {valid_from: Y1V04.5, valid_until: Y1V10, closed_by: null, evidence_through: Y1V04.5}
  evidence: ["COTE:Y1V04.5:spine26:para0077-0087", "COTE:Y1V04.5:spine26:para0189-0203"]
ordinary_life:
- {id: P01, item: "Photography, including views from windows and self-portraits taken alone", category: EXPLICIT_PREFERENCE, audience_and_constraint: "alone; embarrassed when asked about portraits; disclosed Y1V02", occurrences: ["Y1V02", "Y1V03"], evidence: ["COTE:Y1V02:spine24:para0240-0245", "COTE:Y1V02:spine26:para0090-0099", "COTE:Y1V03:spine27:para0070"], span: {valid_from: pre-Y1, valid_until: null, closed_by: null, evidence_through: Y1V03}}
- {id: P02, item: "Aimless talk with friends", category: EXPLICIT_PREFERENCE, audience_and_constraint: "the group of five", occurrences: ["Y1V07"], evidence: ["COTE:Y1V07:spine12:para0295-0302"], span: {valid_from: Y1V07, valid_until: null, closed_by: null, evidence_through: Y1V07}}
- {id: P03, item: "Ice cream, almost any kind", category: EXPLICIT_PREFERENCE, audience_and_constraint: "said to Kiyotaka at the shop", occurrences: ["Y1V04.5"], evidence: ["COTE:Y1V04.5:spine31:para0048"], span: {valid_from: Y1V04.5, valid_until: null, closed_by: null, evidence_through: Y1V04.5}}
- {id: P04, item: "Buying the same soft-serve as Kiyotaka", category: ACCOMMODATION, audience_and_constraint: "hurried by waiting classmates", occurrences: ["Y1V04.5"], evidence: ["COTE:Y1V04.5:spine31:para0051-0059"], span: {valid_from: Y1V04.5, valid_until: Y1V04.5, closed_by: null, evidence_through: Y1V04.5}}
- {id: P05, item: "Choosing small presents from what she has noticed", category: SITUATIONAL_CHOICE, audience_and_constraint: "Christmas gifts for the group, gloves for Kiyotaka", occurrences: ["Y1V07.5"], evidence: ["COTE:Y1V07.5:spine13:para0667-0675"], span: {valid_from: Y1V07.5, valid_until: null, closed_by: null, evidence_through: Y1V07.5}}
- {id: P06, item: "Karaoke, where she sings well by Haruka's account", category: SITUATIONAL_CHOICE, audience_and_constraint: "first time, embarrassed, with friends", occurrences: ["Y1V07"], evidence: ["COTE:Y1V07:spine20:para0426-0429"], span: {valid_from: Y1V07, valid_until: null, closed_by: null, evidence_through: Y1V07}}
- {id: P07, item: "Glasses, plain hair and rounded posture", category: REPEATED_VOLUNTARY_CHOICE, audience_and_constraint: "worn to avoid notice; dropped with friends in Y2V04.5 and at her farewell (Y2V05)", occurrences: ["Y1V02", "Y2V04.5"], evidence: ["COTE:Y1V02:spine40:para0350", "COTE:Y2V04.5:spine14:para0217"], span: {valid_from: Y1V02, valid_until: Y2V05, closed_by: null, evidence_through: Y2V05}}
- {id: P08, item: "Daily life outside the school", category: UNKNOWN, audience_and_constraint: "only posts (from Y2V07) and reports (Y3V02)", occurrences: [], evidence: ["COTE:Y3V02:spine16:para0331-0333"], span: {valid_from: Y2V07, valid_until: null, closed_by: null, evidence_through: Y3V02}}
written_speech:
- {id: V01, recipient_or_mode: "own monologue", self_reference: "私", address: "none", register: "plain, short declaratives without stammer", under_stress: "UNKNOWN", would_be_wrong: ["polite trailing speech in the monologue"], voice_coverage: unprofiled, voice_permission: VOICE_REGISTER_ONLY, evidence: ["COTE:Y1V02:spine10:para0002-0010"], span: {valid_from: Y1V02, valid_until: Y1V02, closed_by: null, evidence_through: Y1V02}}
- {id: V02, recipient_or_mode: "strangers, rivals, early classmates", self_reference: "私", address: "surname with くん or さん", register: "polite, broken, apologetic", under_stress: "shorter and more polite; then flight", would_be_wrong: ["sarcasm", "slang toward strangers", "commands"], voice_coverage: unprofiled, voice_permission: VOICE_REGISTER_ONLY, evidence: ["COTE:Y1V02:spine24:para0007-0049", "COTE:Y1V04.5:spine35:para0019-0023", "COTE:Y1V09:spine16:para0726"], span: {valid_from: Y1V02, valid_until: Y2V05, closed_by: null, evidence_through: Y1V09}}
- {id: V03, recipient_or_mode: "the group", self_reference: "私", address: "清隆くん, 啓誠くん, 明人くん, 波瑠加ちゃん", register: "plain, hesitant, warm, trailing けど and から", under_stress: "doubled syllables, odd cries, hides face", would_be_wrong: ["nicknames of Haruka's coinage", "calling friends without a suffix"], voice_coverage: unprofiled, voice_permission: VOICE_REGISTER_ONLY, evidence: ["COTE:Y1V06:spine15:para0422-0438", "COTE:Y1V07:spine16:para0278-0286", "COTE:Y2V05:spine17:para0957-0967"], span: {valid_from: Y1V06, valid_until: Y2V05, closed_by: null, evidence_through: Y2V05}}
- {id: V04, recipient_or_mode: "after a decision is made", self_reference: "私", address: "as the recipient requires", register: "one or two complete sentences, usually polite", under_stress: "louder than anyone expects", would_be_wrong: ["long argument", "rhetorical flourish"], voice_coverage: unprofiled, voice_permission: VOICE_REGISTER_ONLY, evidence: ["COTE:Y1V02:spine36:para0200-0203", "COTE:Y1V02:spine40:para0283", "COTE:Y2V05:spine17:para1005", "COTE:Y2V05:spine17:para1015-1016"], span: {valid_from: Y1V02, valid_until: Y2V05, closed_by: null, evidence_through: Y2V05}}
- {id: V05, recipient_or_mode: "messages and public posts", self_reference: "私", address: "unnamed reader in posts", register: "fluent; posts in です and ます", under_stress: "UNKNOWN", would_be_wrong: ["stammering in text"], voice_coverage: unprofiled, voice_permission: VOICE_PARAPHRASE_ONLY, evidence: ["COTE:Y1V04.5:spine23:para0256-0263", "COTE:Y2V07:spine16:para0331-0342"], span: {valid_from: Y1V04.5, valid_until: null, closed_by: null, evidence_through: Y2V07}}
abilities:
- {id: A01, capacity: "Reads eyes, wants and small changes in others", demonstrated: true, limits: "Doubts herself and seldom presses the reading", willingness: "Shares it with friends, with an apology", evidence: ["COTE:Y1V02:spine36:para0015-0017", "COTE:Y1V07:spine16:para0278-0286", "COTE:Y1V07.5:spine13:para0675", "COTE:Y1V11:spine16:para0131-0133"], span: {valid_from: Y1V02, valid_until: Y2V05, closed_by: null, evidence_through: Y1V11}}
- {id: A02, capacity: "Self-directed photography and sustained contact with an audience in writing", demonstrated: true, limits: "Posed shoots were slow, endured by emptying herself, and given up when she reached her limit", willingness: "High when alone; page paused after the stalking (Y1V03); resumed after leaving (Y2V07); disclosed Y1V02", evidence: ["COTE:Y1V02:spine34:para0054-0060", "COTE:Y1V03:spine27:para0040-0046", "COTE:Y2V07:spine16:para0331-0342"], span: {valid_from: pre-Y1, valid_until: null, closed_by: null, evidence_through: Y2V07}}
- {id: A03, capacity: "Academic and athletic performance", demonstrated: true, limits: "Lowest combined rating at the vote; slow, limited stamina", willingness: "Trains and studies more than her results show", evidence: ["COTE:Y1V03:spine27:para0025", "COTE:Y1V05:spine20:para0061-0066", "COTE:Y1V09:spine16:para0807-0811", "COTE:Y2V01:spine12:para0175-0176", "COTE:Y2V05:spine17:para0869-0871"], span: {valid_from: Y1V03, valid_until: Y2V05, closed_by: null, evidence_through: Y2V05}}
stress:
- {id: T01, load: "Hearing before the student council, Y1V02", observed_change: "Ten to twenty seconds of silence, then an unexpectedly loud statement and evidence", recovery: "Cries with guilt outside, then says she is glad she found courage", singular: false, evidence: ["COTE:Y1V02:spine36:para0182-0203", "COTE:Y1V02:spine38:para0133-0143", "COTE:Y1V02:spine38:para0206"], span: {valid_from: Y1V02, valid_until: Y1V02, closed_by: null, evidence_through: Y1V02}}
- {id: T02, load: "Physical seizure by the stalker, Y1V02", observed_change: "Shouts refusals; rescued", recovery: "Laughs with tears and admits fear; pauses her message board", singular: true, evidence: ["COTE:Y1V02:spine40:para0286-0292", "COTE:Y1V02:spine40:para0343-0345", "COTE:Y1V03:spine27:para0040"], span: {valid_from: Y1V02, valid_until: Y1V03, closed_by: null, evidence_through: Y1V03}}
- {id: T03, load: "Expulsion vote, Y2V05", observed_change: "Shaking voice, then calm instruction, one shout, upright bearing", recovery: "Shows her new appearance, smiles, then cries while walking away", singular: true, evidence: ["COTE:Y2V05:spine17:para0957-0967", "COTE:Y2V05:spine17:para1015-1022", "COTE:Y2V05:spine17:para1091-1100"], span: {valid_from: Y2V05, valid_until: Y2V05, closed_by: null, evidence_through: Y2V05}}
negative_constraints:
- {id: N01, unlikely: "Naming another person to be expelled in her place", basis: REPEATED_CHOICE_AGAINST, scope: "Koenji discussion in Y1V10 and Y2V05 vote; not shown for Yamauchi, whom the group chose in COTE:Y1V10:spine16:para0595-0597 without recorded objection from her", evidence: ["COTE:Y1V07:spine12:para0014", "COTE:Y1V10:spine13:para0447-0452", "COTE:Y2V05:spine17:para0960-0967"], span: {valid_from: Y1V07, valid_until: Y2V05, closed_by: null, evidence_through: Y2V05}}
- {id: N02, unlikely: "Letting a messenger deliver an intimate refusal", basis: REFUSAL, scope: "personal decisions", evidence: ["COTE:Y1V04.5:spine26:para0161-0165"], span: {valid_from: Y1V04.5, valid_until: Y2V05, closed_by: null, evidence_through: Y1V04.5}}
- {id: N03, unlikely: "Seeking a crowd's attention for its own sake", basis: AVERSION, scope: "in-person audiences while at school; posts are different", evidence: ["COTE:Y1V02:spine26:para0178", "COTE:Y2V04.5:spine14:para0216-0217"], span: {valid_from: Y1V02, valid_until: Y2V05, closed_by: null, evidence_through: Y2V04.5}}
- {id: N04, unlikely: "Declaring her love to Kiyotaka outright", basis: REPEATED_CHOICE_AGAINST, scope: "all depicted scenes, including the farewell", evidence: ["COTE:Y1V04.5:spine26:para0038-0040", "COTE:Y2V05:spine17:para1088-1096"], span: {valid_from: Y1V04.5, valid_until: Y2V05, closed_by: null, evidence_through: Y2V05}}
counterexamples:
- {id: X01, against: R01, conduct: "Defends Kiyotaka in front of a hostile group of girls.", resolution: "Loyalty overrides retreat briefly; ridicule about love then restores it.", evidence: ["COTE:Y1V03:spine33:para0310-0331"], span: {valid_from: Y1V03, valid_until: Y1V03, closed_by: null, evidence_through: Y1V03}}
- {id: X02, against: R02, conduct: "Hints at the clerk by telephone and lets it drop.", resolution: "An indirect hint does not carry R02; the later confrontation was direct.", evidence: ["COTE:Y1V02:spine26:para0228-0234"], span: {valid_from: Y1V02, valid_until: Y1V02, closed_by: null, evidence_through: Y1V02}}
- {id: X03, against: R04, conduct: "Her later posts speak of doing what she can and of not being ashamed.", resolution: "Possible change after leaving; one source, publicly addressed, so the rule stays closed at Y2V05.", evidence: ["COTE:Y2V07:spine16:para0336", "COTE:Y2V07:spine16:para0341-0342"], span: {valid_from: Y2V07, valid_until: null, closed_by: null, evidence_through: Y2V07}}
scenario_permissions:
- {domain: "canonical encounter, Y1V02 to Y2V05", permission: PORTABLE_BOUNDED, voice_permission: VOICE_REGISTER_ONLY, reason: "Many varied scenes with direct motive statements.", span: {valid_from: Y1V02, valid_until: Y2V05, closed_by: null, evidence_through: Y2V05}}
- {domain: "ordinary social life with the group", permission: PORTABLE_BOUNDED, voice_permission: VOICE_REGISTER_ONLY, reason: "Repeated voluntary meetings, tastes and jokes.", span: {valid_from: Y1V06, valid_until: Y2V05, closed_by: null, evidence_through: Y2V05}}
- {domain: "high-stakes strategy", permission: CONTEXT_ANCHORED, voice_permission: VOICE_REGISTER_ONLY, reason: "She is a witness, voter and target, never a planner; use only R02, R04 and R05.", span: {valid_from: Y1V02, valid_until: Y2V05, closed_by: null, evidence_through: Y2V05}}
- {domain: "life after expulsion", permission: STRUCTURAL_ONLY, voice_permission: VOICE_PARAPHRASE_ONLY, reason: "Posts and reports only.", span: {valid_from: Y2V07, valid_until: null, closed_by: null, evidence_through: Y3V02}}
- {domain: "intimate or romantic", permission: CONTEXT_ANCHORED, voice_permission: VOICE_PARAPHRASE_ONLY, reason: "Only the depicted undeclared attachment and refusal. Abstain from any sexual scenario: she is a minor and a victim of stalking.", span: {valid_from: Y1V03, valid_until: Y2V05, closed_by: null, evidence_through: Y2V05}}
- {domain: "cross-setting transfer", permission: STRUCTURAL_ONLY, voice_permission: VOICE_ABSTAIN, reason: "R01, R02 and R05 may travel as structures; voice is ungraded.", span: {valid_from: Y1V02, valid_until: Y2V05, closed_by: null, evidence_through: Y2V05}}
abstention:
- {id: Q01, question: "Does she forgive Kiyotaka, Horikita or the class?", missing_evidence: "No statement by her on responsibility for the vote", gate: null, would_resolve: "Her own speech, writing or conduct toward one of them", span: {valid_from: Y2V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {id: Q02, question: "Why did she send the costume to Kiyotaka?", missing_evidence: "No note; three rival explanations in the scene", gate: null, would_resolve: "Her own explanation", span: {valid_from: Y2V05, valid_until: null, closed_by: null, evidence_through: Y2V07}}
- {id: Q03, question: "What began her fear of people?", missing_evidence: "She says she does not remember", gate: null, would_resolve: "Disclosure of childhood or middle-school events", span: {valid_from: Y1V02, valid_until: null, closed_by: null, evidence_through: Y2V04.5}}
- {id: Q04, question: "Is she well, and what does her work cost her?", missing_evidence: "Reports of appearances are not evidence of happiness", gate: null, would_resolve: "A scene or private statement from outside the school", span: {valid_from: Y2V07, valid_until: null, closed_by: null, evidence_through: Y3V02}}
```

## Notes for use

R01 and R02 are both true of her, and a scenario needs to say which side of the decision she is on. Before it she looks evasive; after it she is brief and firm. R04 is a hazard to portray, not a virtue: a reconstruction that has her agree she is worthless should show what the agreement costs and who benefits. The strongest objection to this model is that Kiyotaka's prompting explains R02. The clerk confrontation, which she concealed from him, is the main evidence against that objection, and it is a single event.
