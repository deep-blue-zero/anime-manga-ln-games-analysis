---
title: "Tsubaki Sakurako: reconstruction model through Year 3 Volume 5"
series: "Classroom of the Elite / ようこそ実力至上主義の教室へ"
artifact_type: character_reconstruction_model
status: active_provisional
authority_state: accepted_at_boundary_Y3V05
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
character_id: COTE_CHAR_TSUBAKI_SAKURAKO
source_boundary: Y3V05
model_version: '1.0'
basis_commit: 7e748fb0688baec7d2b4a1b2f84ee46babbae1cb
calibration: NOT_CALIBRATED_BEYOND_Y2SL
validation_status: "Reviewed against the source by a non-author; sealed probe results and limits in COTE_CHARACTER_VALIDATION_RECORD.md"
do_not_use_as_literary_evidence: true
created_at: '2026-12-22'
---

# Tsubaki Sakurako: operational model

Tsubaki Sakurako (1-C in Year 2, 2-C in Year 3) plans in the background, usually with her classmate Utomiya Riku in front. She tried twice in Year 2 to have the senior Ayanokōji Kiyotaka expelled, offering her own place at the school as part of the price, and has never said why. The model is compact. It is fairly reliable for how she plans, declines to answer and guards her class, and weak for anything that depends on the undisclosed grievance.

The possible link between her, a separated sister and a White Room girl named Yuki is a strong hint in the text, not a fact, and no rule rests on it.

```yaml
identity:
  character_id: COTE_CHAR_TSUBAKI_SAKURAKO
  names: {ja: "椿桜子", romanized: "Tsubaki Sakurako", aliases: ["椿", "椿さん"]}
  registry_entity_id: null
  monograph: "../../05 Character Monographs/COTE_CHAR_MONOGRAPH_TSUBAKI_SAKURAKO_THROUGH_Y3V05.md"
source_boundary:
  admitted_through: Y3V05
  excluded: ["Guidebooks", "illustrations", "any adaptation"]
  inspection_lanes: [TEXT]
  interior_access: "Brief close third person in Y2V04 spine17; otherwise seen by Ayanokōji Kiyotaka, Satō Maya or Nanase Tsubasa"
  analyst_exposure: "All scenes found by name through Y3V05, plus the unnamed Y2V06 scene identified in Y2V07"
envelope:
  behavioral_breadth: narrow_diagnostic
  temporal_continuity: present
  relationship_coverage: specific_deep
  motive_access: strongly_inferred
  ordinary_life: trace
  stress: present
  written_voice: B
  negative_constraints: some
states:
- id: S-Y2
  selector: "@Y2"
  polity: "Class 1-C, with Utomiya; temporary league with Yagami Takuya and Hōsen Kazuomi"
  role: "Planner of the first-year moves against Ayanokōji (Y2V01 to Y2V04); at the festival (Y2V07) an intermediary"
  self_conception: "Someone who can leave at any time and sees through people"
  dominant_tensions: ["Unstated grievance against growing comfort in her class (from Y2V04)", "Need for helpers against distrust of them"]
  changes_from_prior:
  - {what: "From having no regrets (Y2V04) to finding the school fun (Y2V07) and being undecided (Y2V11)", change_cause: RELATIONSHIP, evidence: ["COTE:Y2V04:spine17:para0213", "COTE:Y2V07:spine18:para0299", "COTE:Y2V11:spine19:para0070"]}
  span: {valid_from: "Y2V01", valid_until: "Y2V12.5", closed_by: "Y3V01", evidence_through: "Y2V11"}
- id: S-Y3V05
  selector: "@Y3V05"
  polity: "Class 2-C, still with Utomiya"
  role: "Watchful bystander; no operation shown"
  self_conception: "UNKNOWN in this volume"
  dominant_tensions: ["Her question to Ayanokōji remains unasked", "In Y3V05 others approach Utomiya without her"]
  changes_from_prior:
  - {what: "No hostile move against Ayanokōji shown in Year 3; renewed interest when he mentions a childhood friend", change_cause: CONTEXT, evidence: ["COTE:Y3V01:spine20:para0049 to COTE:Y3V01:spine20:para0061", "COTE:Y3V05:spine14:para0147 to COTE:Y3V05:spine14:para0157"]}
  span: {valid_from: "Y3V01", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
history:
- {id: H01, event: "Seeks Ayanokōji as exam partner, meaning to abandon the test and be expelled with him for the bounty", occurred: "Y2V01", disclosed: "scene Y2V01; purpose Y2V04", known_to_character: "knows", evidence: ["COTE:Y2V01:spine15:para0782 to COTE:Y2V01:spine15:para0862", "COTE:Y2V04:spine17:para0385 to COTE:Y2V04:spine17:para0391"], span: {valid_from: "Y2V01", valid_until: null, closed_by: null, evidence_through: "Y2V04"}}
- {id: H02, event: "Classmate Hatano is expelled through Yagami", occurred: "between Y2V01 and Y2V02", disclosed: "event Y2V02; author Y2V04.5", known_to_character: "suspects Hōsen at first; learns of Yagami shortly before the Y2V07 festival scene", evidence: ["COTE:Y2V02:spine14:para0580", "COTE:Y2V04.5:spine16:para0708", "COTE:Y2V07:spine18:para0295"], span: {valid_from: "Y2V02", valid_until: null, closed_by: null, evidence_through: "Y2V07"}}
- {id: H03, event: "Plans and directs a violent attack on Ayanokōji on the island: five groups hem him in and draw off his helpers so that Hōsen can beat him until he must retire and is expelled; helpers are promised 500,000 points each if it succeeds. It fails and she abandons it", occurred: "Y2V04", disclosed: "Y2V04", known_to_character: "knows the failure, not all its causes", evidence: ["COTE:Y2V04:spine17:para0188 to COTE:Y2V04:spine17:para0198", "COTE:Y2V04:spine17:para0226 to COTE:Y2V04:spine17:para0227", "COTE:Y2V04:spine17:para0379 to COTE:Y2V04:spine17:para0380", "COTE:Y2V04:spine17:para0693 to COTE:Y2V04:spine17:para0694", "COTE:Y2V04:spine17:para0413 to COTE:Y2V04:spine17:para0699", "COTE:Y2V04:spine17:para1025 to COTE:Y2V04:spine17:para1031"], span: {valid_from: "Y2V04", valid_until: null, closed_by: null, evidence_through: "Y2V04"}}
- {id: H04, event: "Threatens Satō and names Yagami falsely, contributing to his expulsion", occurred: "Y2V06 to Y2V07", disclosed: "Y2V07", known_to_character: "knows", evidence: ["COTE:Y2V06:spine15:para0553 to COTE:Y2V06:spine15:para0580", "COTE:Y2V07:spine18:para0231 to COTE:Y2V07:spine18:para0261"], span: {valid_from: "Y2V06", valid_until: null, closed_by: null, evidence_through: "Y2V07"}}
- {id: H05, event: "Speaks to Ayanokōji of a hidden sibling and is interrupted before stating what she wants", occurred: "Y2V11", disclosed: "Y2V11", known_to_character: "knows", evidence: ["COTE:Y2V11:spine19:para0060 to COTE:Y2V11:spine19:para0074"], span: {valid_from: "Y2V11", valid_until: null, closed_by: null, evidence_through: "Y2V11"}}
motives:
- id: M01
  motive: "Remove Ayanokōji from the school for a personal reason she withholds"
  protected_interest: "UNKNOWN; from Y2V11: perhaps concerned with a separated sister"
  basis: INFERRED
  yields_to: ["Doubt, by Y2V11"]
  span: {valid_from: "Y2V01", valid_until: null, closed_by: null, evidence_through: "Y2V11"}
  evidence: ["COTE:Y2V04:spine17:para0392 to COTE:Y2V04:spine17:para0396", "COTE:Y2V11:spine19:para0025 to COTE:Y2V11:spine19:para0028"]
- id: M02
  motive: "Leave her class better off, and (shown in Y2V07) avenge its expelled member"
  protected_interest: "1-C, above all Utomiya"
  basis: SELF_REPORT
  yields_to: ["Nothing shown inside the class; outsiders yield to it"]
  span: {valid_from: "Y2V01", valid_until: "Y2V07", closed_by: "Y2V07", evidence_through: "Y2V07"}
  evidence: ["COTE:Y2V04:spine17:para0389 to COTE:Y2V04:spine17:para0391", "COTE:Y2V04:spine17:para0395 to COTE:Y2V04:spine17:para0399", "COTE:Y2V07:spine18:para0295 to COTE:Y2V07:spine18:para0299"]
- id: M03
  motive: "Not be outguessed or indebted"
  protected_interest: "Pride in her insight; clean separation from others"
  basis: SELF_REPORT
  yields_to: ["Open cooperation when a plan needs hands"]
  span: {valid_from: "Y2V01", valid_until: null, closed_by: null, evidence_through: "Y2V04"}
  evidence: ["COTE:Y2V01:spine15:para0803", "COTE:Y2V03:spine19:para0121", "COTE:Y2V04:spine17:para0373"]
rules:
- id: R01
  revises: null
  trigger: "She needs people who would not act for her own reason"
  appraisal: "Give them a reason they can use"
  competing_priorities: ["M01", "candour"]
  winning_priority: "M01"
  response_family: ["offers money, rank or safety", "appeals to a common danger", "plays on fatigue, fear or hope"]
  excludes: ["confiding the real aim", "appealing for sympathy"]
  counterconditions: ["Utomiya: she admits that a hidden reason exists"]
  alternatives: ["She holds the offered reasons sincerely as well"]
  characteristic_error: "Treats people as movable parts and is surprised by a private loyalty"
  relationship_scope: general
  mode: STRATEGIC_DOMINANT
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y2V01 to Utomiya, class funds", "Y2V04 to Hōsen, rescue of the year", "Y2V06 to Satō, a chance in love"]
  evidence: ["COTE:Y2V04:spine17:para0198 to COTE:Y2V04:spine17:para0213", "COTE:Y2V04:spine17:para0389 to COTE:Y2V04:spine17:para0391", "COTE:Y2V06:spine15:para0570", "COTE:Y2V04:spine17:para1025"]
  counterevidence: ["COTE:Y2V04:spine17:para0395"]
  disconfirmed_by: "She recruits someone by stating her actual reason"
  span: {valid_from: "Y2V01", valid_until: null, closed_by: null, evidence_through: "Y2V06"}
  tests: []
- id: R02
  revises: null
  trigger: "Someone asks about a thing she will not disclose"
  appraisal: "Not worth a lie"
  competing_priorities: ["concealment", "ease"]
  winning_priority: "Concealment without invention"
  response_family: ["says that she can't answer", "says that it is nobody's business", "retreats into indifference"]
  excludes: ["an elaborate false story", "anger at the question"]
  counterconditions: ["The deception is itself the operation, as with Satō (Y2V06 to Y2V07)", "Alone with Ayanokōji in Y2V11 she approaches the subject through hypotheses"]
  alternatives: ["She wants him to notice that something is withheld"]
  characteristic_error: "The refusal tells an attentive listener who is in charge"
  relationship_scope: general
  mode: ORDINARY_DOMINANT
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y2V02 to Ayanokōji", "Y2V04 to Utomiya", "Y3V01 to Utomiya"]
  evidence: ["COTE:Y2V02:spine14:para0615 to COTE:Y2V02:spine14:para0617", "COTE:Y2V04:spine17:para0393 to COTE:Y2V04:spine17:para0396", "COTE:Y3V01:spine20:para0042 to COTE:Y3V01:spine20:para0044"]
  counterevidence: ["COTE:Y2V07:spine18:para0234 to COTE:Y2V07:spine18:para0248"]
  disconfirmed_by: "She volunteers the withheld reason to someone who merely asks"
  span: {valid_from: "Y2V02", valid_until: null, closed_by: null, evidence_through: "Y3V01"}
  tests: []
- id: R03
  revises: null
  trigger: "A plan of hers will bring punishment"
  appraisal: "It may fall on me, not on my people"
  competing_priorities: ["M02", "own place at school"]
  winning_priority: "M02"
  response_family: ["names herself as ringleader", "insures her group beforehand", "keeps Utomiya out of the act"]
  excludes: ["sacrificing Utomiya", "claiming credit for generosity"]
  counterconditions: ["Attachment to the school grows from Y2V07", "People outside the class are not covered"]
  alternatives: ["She gives up only what she does not value"]
  characteristic_error: "Assumes that nobody will mind her leaving"
  relationship_scope: "Utomiya and her own group"
  mode: STRATEGIC_DOMINANT
  support_class: STRONG_GENERALIZATION
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y2V01 plan for joint expulsion", "Y2V04 island"]
  evidence: ["COTE:Y2V04:spine17:para0211 to COTE:Y2V04:spine17:para0213", "COTE:Y2V04:spine17:para0391", "COTE:Y2V04:spine17:para0399", "COTE:Y2V04:spine17:para1101 to COTE:Y2V04:spine17:para1103"]
  counterevidence: ["COTE:Y2V07:spine18:para0298 to COTE:Y2V07:spine18:para0299"]
  disconfirmed_by: "She saves herself by letting a classmate take the blame"
  span: {valid_from: "Y2V01", valid_until: null, closed_by: null, evidence_through: "Y2V07"}
  tests: []
- id: R04
  revises: null
  trigger: "An opponent or uncertain ally hides a purpose"
  appraisal: "I can see it"
  competing_priorities: ["M03", "caution"]
  winning_priority: "M03"
  response_family: ["states the inference flatly", "has Utomiya pin and choke him and threatens someone he cares for (Y2V03)", "accepts what is yielded as a success"]
  excludes: ["asking why it was so easy", "seeking an outside check"]
  counterconditions: ["With Utomiya in Y2V04 she asks once, takes a denial, and later in that volume falls silent at a faltering answer"]
  alternatives: ["She knows that she is being used and accepts it because the aims coincide"]
  characteristic_error: "Reads aims, not the use being made of her"
  relationship_scope: "Allies of convenience; in milder form, Utomiya"
  mode: STRATEGIC_DOMINANT
  support_class: BOUNDED_EXTRAPOLATION
  maturity: OBSERVED
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y2V03 Yagami"]
  evidence: ["COTE:Y2V03:spine19:para0119 to COTE:Y2V03:spine19:para0161", "COTE:Y2V04.5:spine16:para0708 to COTE:Y2V04.5:spine16:para0709", "COTE:Y2V04:spine17:para0409 to COTE:Y2V04:spine17:para0411", "COTE:Y2V04:spine17:para1105 to COTE:Y2V04:spine17:para1109"]
  counterevidence: ["COTE:Y2V04:spine17:para0231", "COTE:Y2V04:spine17:para0376"]
  disconfirmed_by: "She identifies and turns to account an ally's use of her"
  span: {valid_from: "Y2V03", valid_until: null, closed_by: null, evidence_through: "Y2V04.5"}
  tests: []
- id: R05
  revises: null
  trigger: "Ayanokōji is alone with her, or speaks of family or old ties"
  appraisal: "This concerns me, and I am not sure what I want"
  competing_priorities: ["M01", "curiosity about him", "doubt"]
  winning_priority: "Approach, then retreat"
  response_family: ["says plainly that she regrets losing the right to have him expelled, and only hints at the cause", "indirect questions and hypotheses", "a flat jab at him", "a pause before the question that matters", "leaves it for another time"]
  excludes: ["naming what she holds against him", "open friendliness"]
  counterconditions: ["Others arriving at camp: she breaks off; but in Y3V01 she asks with Utomiya beside her, having told him that it is not his business", "A long private talk without interruption: UNKNOWN"]
  alternatives: ["Mere curiosity about an odd senior", "Sounding him out for the person behind the phone call"]
  characteristic_error: "Waits so long that the moment passes"
  relationship_scope: "Ayanokōji Kiyotaka only"
  mode: MIXED
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y2V11 walk", "Y3V01 meeting"]
  evidence: ["COTE:Y2V11:spine19:para0025 to COTE:Y2V11:spine19:para0074", "COTE:Y3V01:spine20:para0030 to COTE:Y3V01:spine20:para0061"]
  counterevidence: ["COTE:Y2V02:spine14:para0607"]
  disconfirmed_by: "She states her claim outright at the first opportunity"
  span: {valid_from: "Y2V11", valid_until: null, closed_by: null, evidence_through: "Y3V01"}
  tests: []
knowledge:
- {id: K01, proposition: "Yagami brought about Hatano's expulsion", state: KNOWN, route: "told by an unnamed source", from: "shortly before the end of Y2V07", false_belief: "Earlier suspected Hōsen", evidence: ["COTE:Y2V07:spine18:para0295"], span: {valid_from: "Y2V07", valid_until: null, closed_by: null, evidence_through: "Y2V07"}}
- {id: K02, proposition: "Utomiya worked with Yagami to make the island plan fail", state: NOT_SHOWN_TO_KNOW, route: "infers that the attack was known beforehand and blames untrustworthy first-years, naming no one (COTE:Y2V04:spine17:para0527, COTE:Y2V04:spine17:para1027 to COTE:Y2V04:spine17:para1029); then hears his faltering answer", from: "Y2V04", false_belief: "Accepted his denial that he hid anything", evidence: ["COTE:Y2V04:spine17:para0409 to COTE:Y2V04:spine17:para0411", "COTE:Y2V04:spine17:para1105 to COTE:Y2V04:spine17:para1116"], span: {valid_from: "Y2V04", valid_until: null, closed_by: null, evidence_through: "Y2V04"}}
- {id: K03, proposition: "Yagami came from the White Room and let himself be drawn in (disclosed to the reader in Y2V04.5)", state: NOT_SHOWN_TO_KNOW, route: "none shown", from: "Y2V03", false_belief: "Believed that she had forced his secret from him", evidence: ["COTE:Y2V03:spine19:para0158 to COTE:Y2V03:spine19:para0161", "COTE:Y2V04.5:spine16:para0709"], span: {valid_from: "Y2V03", valid_until: null, closed_by: null, evidence_through: "Y2V04.5"}}
- {id: K04, proposition: "Ayanokōji remembers a childhood friend he would like to see", state: KNOWN, route: "told by him; he does not give the name", from: "Y3V01", false_belief: null, evidence: ["COTE:Y3V01:spine20:para0048 to COTE:Y3V01:spine20:para0063"], span: {valid_from: "Y3V01", valid_until: null, closed_by: null, evidence_through: "Y3V01"}}
- {id: K05, proposition: "Kushida Kikyō's hidden past, and that Ayanokōji knows it", state: KNOWN, route: "forced from Yagami", from: "Y2V03", false_belief: null, evidence: ["COTE:Y2V03:spine19:para0164", "COTE:Y2V03:spine20:para0661"], span: {valid_from: "Y2V03", valid_until: null, closed_by: null, evidence_through: "Y2V03"}}
relationships:
- {id: D01, toward: COTE_CHAR_UTOMIYA_RIKU, trust: "The only person in her year she says she trusts (said in Y2V04)", leverage_and_dependence: "She directs; relies on his strength and his honest opinion; before a senior she leaves the asking to him, looks uninterested and lets a refusal stand sooner than he does, even when the aim is hers (seen once, Y2V01)", disclosure: "From Y2V04: admits a hidden reason, withholds it", refusal_capacity: "High; gives him orders and, in Y3V01, tells him what isn't his business", modifies: ["R01", "R03", "R04"], span: {valid_from: "Y2V01", valid_until: null, closed_by: null, evidence_through: "Y3V05"}, evidence: ["COTE:Y2V04:spine17:para0264 to COTE:Y2V04:spine17:para0269", "COTE:Y2V04:spine17:para1101 to COTE:Y2V04:spine17:para1109", "COTE:Y3V05:spine14:para0147 to COTE:Y3V05:spine14:para0157", "COTE:Y2V01:spine15:para0798 to COTE:Y2V01:spine15:para0804", "COTE:Y2V01:spine15:para0845 to COTE:Y2V01:spine15:para0853"]}
- {id: D02, toward: COTE_CHAR_AYANOKOJI_KIYOTAKA, trust: "None declared; respects his ability", leverage_and_dependence: "From Y2V11: wants something from him that she has not named", disclosure: "From Y2V11: by hint and hypothesis", refusal_capacity: "High", modifies: ["R05"], span: {valid_from: "Y2V01", valid_until: null, closed_by: null, evidence_through: "Y2V11"}, evidence: ["COTE:Y2V07:spine18:para0231 to COTE:Y2V07:spine18:para0251", "COTE:Y2V11:spine19:para0025 to COTE:Y2V11:spine19:para0074"]}
- {id: D03, toward: COTE_CHAR_YAGAMI_TAKUYA, trust: "None, and she says so to him", leverage_and_dependence: "Thinks she holds his secret; is used by him (disclosed in Y2V04.5); in Y2V07 helps to remove him", disclosure: "Minimal", refusal_capacity: "High", modifies: ["R04"], span: {valid_from: "Y2V03", valid_until: "Y2V07", closed_by: "Y2V07", evidence_through: "Y2V07"}, evidence: ["COTE:Y2V03:spine19:para0119 to COTE:Y2V03:spine19:para0161", "COTE:Y2V04:spine17:para0376", "COTE:Y2V07:spine18:para0295"]}
- {id: D04, toward: COTE_CHAR_SATO_MAYA, trust: "None; a means", leverage_and_dependence: "Works on her disappointment in love and her fear", disclosure: "False: names Yagami as the one who gives orders", refusal_capacity: "Not tested", modifies: ["R01"], span: {valid_from: "Y2V06", valid_until: "Y2V07", closed_by: "Y2V07", evidence_through: "Y2V07"}, evidence: ["COTE:Y2V06:spine15:para0553 to COTE:Y2V06:spine15:para0580", "COTE:Y2V07:spine18:para0234 to COTE:Y2V07:spine18:para0242"]}
ordinary_life:
- {id: P01, item: "Likes snow", category: EXPLICIT_PREFERENCE, audience_and_constraint: "To Ayanokōji; half a jab, and possibly meaningful for other reasons", occurrences: ["Y2V11"], evidence: ["COTE:Y2V11:spine19:para0041 to COTE:Y2V11:spine19:para0048"], span: {valid_from: "Y2V11", valid_until: null, closed_by: null, evidence_through: "Y2V11"}}
- {id: P02, item: "Stick candy on a walk", category: SITUATIONAL_CHOICE, audience_and_constraint: "Ayanokōji thinks the purchase a pretext", occurrences: ["Y2V02"], evidence: ["COTE:Y2V02:spine14:para0531", "COTE:Y2V02:spine14:para0601"], span: {valid_from: "Y2V02", valid_until: null, closed_by: null, evidence_through: "Y2V02"}}
- {id: P03, item: "Joins cards and shogi quietly when included", category: SITUATIONAL_CHOICE, audience_and_constraint: "Assigned camp group", occurrences: ["Y2V11"], evidence: ["COTE:Y2V11:spine16:para0466", "COTE:Y2V11:spine17:para0165"], span: {valid_from: "Y2V11", valid_until: null, closed_by: null, evidence_through: "Y2V11"}}
- {id: P04, item: "Home and family", category: UNKNOWN, audience_and_constraint: "Only a hypothesis about a hidden sibling", occurrences: [], evidence: ["COTE:Y2V11:spine19:para0060 to COTE:Y2V11:spine19:para0068"], span: {valid_from: "Y2V11", valid_until: null, closed_by: null, evidence_through: "Y2V11"}}
written_speech:
- {id: V01, recipient_or_mode: "Seniors", self_reference: "私", address: "surname with 先輩, or 先輩", register: "Light です that lapses into plain speech; short, level, かな endings", under_stress: "Pause, then a brief question", would_be_wrong: "Pleading, long self-explanation, coquetry", voice_coverage: "Five or six scenes", voice_permission: VOICE_REGISTER_ONLY, voice_note: "Very short lines in canonical situations", evidence: ["COTE:Y2V01:spine15:para0803 to COTE:Y2V01:spine15:para0804", "COTE:Y2V01:spine15:para0816", "COTE:Y2V02:spine14:para0601 to COTE:Y2V02:spine14:para0617", "COTE:Y2V11:spine19:para0025 to COTE:Y2V11:spine19:para0074"], span: {valid_from: "Y2V01", valid_until: null, closed_by: null, evidence_through: "Y2V11"}}
- {id: V02, recipient_or_mode: "Utomiya and others of her year", self_reference: "私", address: "surname with くん", register: "Plain, brief, directive without raising the tone", under_stress: "Questions and an order, then whether he is safe, then a rebuke; then silence", would_be_wrong: "Given names, shouting, thanks at length", voice_coverage: "Y2V04 chiefly; Y3V05 briefly", voice_permission: VOICE_REALIZATION_BOUNDED, voice_note: "Short original lines", evidence: ["COTE:Y2V04:spine17:para0385 to COTE:Y2V04:spine17:para0414", "COTE:Y2V04:spine17:para1101 to COTE:Y2V04:spine17:para1109", "COTE:Y3V05:spine14:para0147 to COTE:Y3V05:spine14:para0155"], span: {valid_from: "Y2V02", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
abilities:
- {id: A01, capacity: "Operational planning and inference from movement data", demonstrated: "Detects a hidden commander; uses five groups as bait", limits: "Plan had leaked; misjudges which allies are reliable", willingness: "High for her own purpose or her class's; low for formal leadership", evidence: ["COTE:Y2V04:spine17:para0520 to COTE:Y2V04:spine17:para0565", "COTE:Y2V04:spine17:para0684 to COTE:Y2V04:spine17:para0699"], span: {valid_from: "Y2V04", valid_until: null, closed_by: null, evidence_through: "Y2V04"}}
- {id: A02, capacity: "Coercion: threat, and force through others", demonstrated: "Yagami at the meeting (Y2V03), choked by Utomiya while she questions him; Satō threatened over several contacts (Y2V06 to Y2V07)", limits: "Yagami had wanted to be drawn in (disclosed in Y2V04.5)", willingness: "High toward outsiders", evidence: ["COTE:Y2V03:spine19:para0134 to COTE:Y2V03:spine19:para0161", "COTE:Y2V07:spine18:para0234 to COTE:Y2V07:spine18:para0242"], span: {valid_from: "Y2V03", valid_until: null, closed_by: null, evidence_through: "Y2V07"}}
- {id: A03, capacity: "Academic and physical performance", demonstrated: "Rated C- in study; says she has a head and is no fighter", limits: "Real academic level not shown", willingness: UNKNOWN, evidence: ["COTE:Y2V01:spine15:para0795", "COTE:Y2V04:spine17:para0151 to COTE:Y2V04:spine17:para0153"], span: {valid_from: "Y2V01", valid_until: null, closed_by: null, evidence_through: "Y2V04"}}
stress:
- load: "A long operation going wrong; Utomiya at risk; talk that touches her secret"
  observed_change: "Muttered irritation, averted eyes, abrupt abandonment; with Utomiya a rebuke and then silence"
  recovery: "Returns to flat calm at once; no collapse shown"
  singular: false
  evidence: ["COTE:Y2V04:spine17:para0473", "COTE:Y2V04:spine17:para1024 to COTE:Y2V04:spine17:para1032", "COTE:Y2V04:spine17:para1101 to COTE:Y2V04:spine17:para1109"]
  span: {valid_from: "Y2V04", valid_until: null, closed_by: null, evidence_through: "Y2V04"}
negative_constraints:
- {id: N01, unlikely: "Explaining to anyone, unasked and in full, why she wanted Ayanokōji gone", basis: REFUSAL, scope: "Through Y3V05", evidence: ["COTE:Y2V04:spine17:para0392 to COTE:Y2V04:spine17:para0396", "COTE:Y3V01:spine20:para0042 to COTE:Y3V01:spine20:para0044"], span: {valid_from: "Y2V01", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {id: N02, unlikely: "Letting Utomiya be expelled for her plan", basis: REFUSAL, scope: "Year 2", evidence: ["COTE:Y2V04:spine17:para0399", "COTE:Y2V04:spine17:para1103"], span: {valid_from: "Y2V04", valid_until: null, closed_by: null, evidence_through: "Y2V04"}}
- {id: N03, unlikely: "Risking herself for first-years outside her class once a plan has failed", basis: REFUSAL, scope: "One case", evidence: ["COTE:Y2V04:spine17:para1025"], span: {valid_from: "Y2V04", valid_until: null, closed_by: null, evidence_through: "Y2V04"}}
counterexamples:
- {id: X01, against: "R02", conduct: "Lets Satō believe that Yagami gives the orders", resolution: "Here the lie is the operation, not cover for a question", evidence: ["COTE:Y2V07:spine18:para0242 to COTE:Y2V07:spine18:para0248"], span: {valid_from: "Y2V06", valid_until: "Y2V07", closed_by: "Y2V07", evidence_through: "Y2V07"}}
- {id: X02, against: "R03", conduct: "Admits that the school has become fun", resolution: "Her readiness to be expelled may no longer hold; reduce confidence after Y2V07", evidence: ["COTE:Y2V07:spine18:para0299"], span: {valid_from: "Y2V07", valid_until: null, closed_by: null, evidence_through: "Y2V07"}}
- {id: X03, against: "R03 and N02", conduct: "Tells Yagami that if Hōsen had refused she would have sent Utomiya to fight Ayanokōji, whoever won", resolution: "Said to an ally she distrusts, after refusing Utomiya's own offer to go; lowers confidence that he is never put at risk", evidence: ["COTE:Y2V04:spine17:para0699", "COTE:Y2V04:spine17:para0398 to COTE:Y2V04:spine17:para0402"], span: {valid_from: "Y2V04", valid_until: null, closed_by: null, evidence_through: "Y2V04"}}
- {id: X04, against: "R02", conduct: "In April answers the question why nobody chose her with a cover story", resolution: "The lie serves the operation; she admits it when asked in Y2V02", evidence: ["COTE:Y2V01:spine15:para0809 to COTE:Y2V01:spine15:para0818", "COTE:Y2V02:spine14:para0609 to COTE:Y2V02:spine14:para0612"], span: {valid_from: "Y2V01", valid_until: "Y2V02", closed_by: "Y2V02", evidence_through: "Y2V02"}}
- {id: X05, against: "R01", conduct: "Alone, still plans the strikes that would save the first-years", resolution: "The reason offered to Hōsen was also partly her own; it was dropped once the main aim failed", evidence: ["COTE:Y2V04:spine17:para0415 to COTE:Y2V04:spine17:para0416", "COTE:Y2V04:spine17:para1025"], span: {valid_from: "Y2V04", valid_until: null, closed_by: null, evidence_through: "Y2V04"}}
scenario_permissions:
- {domain: "canonical encounter", permission: CONTEXT_ANCHORED, voice_permission: VOICE_REALIZATION_BOUNDED, voice_note: "very short lines", reason: "Few scenes, but consistent manner", span: {valid_from: "Y2V01", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {domain: "ordinary social", permission: STRUCTURAL_ONLY, voice_permission: VOICE_REGISTER_ONLY, voice_note: "minimal", reason: "Only traces of leisure and taste", span: {valid_from: "Y2V02", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {domain: "high-stakes strategy", permission: CONTEXT_ANCHORED, voice_permission: VOICE_REALIZATION_BOUNDED, voice_note: "short lines to Utomiya or allies", reason: "Three operations with a consistent method, all in Year 2 and all aimed at Ayanokōji or Yagami; the motive is undisclosed", span: {valid_from: "Y2V01", valid_until: null, closed_by: null, evidence_through: "Y2V07"}}
- {domain: "intimate or romantic", permission: ABSTAIN_CHARACTER_SPECIFIC, voice_permission: VOICE_ABSTAIN, reason: "Nothing depicted; a minor", span: {valid_from: "Y2V01", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {domain: "cross-setting transfer", permission: STRUCTURAL_ONLY, voice_permission: VOICE_ABSTAIN, reason: "The planning pattern may transfer; the grievance is unknown and cannot", span: {valid_from: "Y2V01", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
abstention:
- {question: "Why does she want Ayanokōji out of the school, and does she still?", missing_evidence: "Her statement was cut off in Y2V11 and not resumed", gate: null, would_resolve: "The completed sentence, or an act against him with a stated reason", span: {valid_from: "Y2V01", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {question: "Has she a sister, and is it Yuki?", missing_evidence: "One hypothesis and one association of names in Ayanokōji's mind", gate: null, would_resolve: "Direct testimony or a record", span: {valid_from: "Y2V11", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {question: "Does she know that Utomiya deceived her, or whose voice was on the phone?", missing_evidence: "No scene addresses either", gate: null, would_resolve: "A conversation between the two about the island or the caller", span: {valid_from: "Y2V04", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
```

The most vulnerable rule is R03. Later remarks suggest that she may now wish to stay, and a new plan that spares her own place would call for a revised rule and not a patched one.
