---
title: "Ishizaki Daichi: reconstruction model through Year 3 Volume 5"
series: "Classroom of the Elite / ようこそ実力至上主義の教室へ"
artifact_type: character_reconstruction_model
status: active_provisional
authority_state: accepted_at_boundary_Y3V05
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
character_id: COTE_CHAR_ISHIZAKI_DAICHI
source_boundary: Y3V05
model_version: '1.0'
basis_commit: 7e748fb0688baec7d2b4a1b2f84ee46babbae1cb
calibration: NOT_CALIBRATED_BEYOND_Y2SL
validation_status: "Reviewed against the source by a non-author; sealed probe results and limits in COTE_CHARACTER_VALIDATION_RECORD.md"
do_not_use_as_literary_evidence: true
created_at: '2026-12-22'
---

# Ishizaki Daichi: operational model

Ishizaki Daichi serves Ryūen Kakeru, leader of his class, and is the self-declared friend of Ayanokōji Kiyotaka, who leads another. The model turns on two facts: his loyalties add up instead of replacing one another, and his hands move before his conscience. Ask first whether Ryūen has given an order. Without one he is generous, noisy and quick to repair; with one he obeys. When a girl was to be hurt (Y1V07) he voiced one doubt first; for tricks against rivals he voices none. How he would act if an order fell on a friend in Year 3 is not known.

```yaml
identity:
  character_id: COTE_CHAR_ISHIZAKI_DAICHI
  names: {ja: "石崎大地", romanized: "Ishizaki Daichi", aliases: ["石崎", "石崎くん", "石崎先輩", "石崎氏"]}
  registry_entity_id: null
  monograph: "../../05 Character Monographs/COTE_CHAR_MONOGRAPH_ISHIZAKI_DAICHI_THROUGH_Y3V05.md"
source_boundary:
  admitted_through: Y3V05
  excluded: ["Y1FF and Y2SL guidebooks: not in the text set and not used", "Illustrations: not inspected", "Message-board rumour of juvenile detention (Y1V09): stated to be a lie"]
  inspection_lanes: [TEXT]
  interior_access: "Brief third-person interior in Y1V10 and Y1V11; otherwise speech, Ayanokōji's narration, and a first-year girl's narration in Y3V05"
  analyst_exposure: "All named scenes through Y3V05 read in Japanese"
envelope:
  behavioral_breadth: robust
  temporal_continuity: robust
  relationship_coverage: diverse
  motive_access: strongly_inferred
  ordinary_life: present
  stress: present
  written_voice: B
  negative_constraints: some
states:
- id: S-Y1
  selector: "@Y1"
  polity: "POLITY-RYUEN (Class C, D in the third term)"
  role: "Enforcer; from Y1V07.5, as a cover story, the boy who overthrew Ryūen"
  self_conception: "First a beaten subordinate, by Y1V11 a follower by decision"
  dominant_tensions: ["Fear of Ryūen and wish for his return", "Public hero, private penitent"]
  changes_from_prior:
  - {what: "Service begun in defeat is restated as a choice", change_cause: DEVELOPMENT, evidence: ["COTE:Y1V06:spine13:para0182 to COTE:Y1V06:spine13:para0185", "COTE:Y1V11:spine19:para0246 to COTE:Y1V11:spine19:para0249"]}
  - {what: "Learns to see a rival's burden and share it", change_cause: RELATIONSHIP, evidence: ["COTE:Y1V08:spine15:para0556 to COTE:Y1V08:spine15:para0565", "COTE:Y1V08:spine16:para0086 to COTE:Y1V08:spine16:para0105"]}
  span: {valid_from: "Y1V02", valid_until: "Y1V11.5", closed_by: "Y2V01", evidence_through: "Y1V11.5"}
- id: S-Y2
  selector: "@Y2"
  polity: "POLITY-RYUEN (rank moves between B, C and D)"
  role: "Ryūen's runner; open friend of Ayanokōji"
  self_conception: "A friend first, not a recruiter"
  dominant_tensions: ["Ryūen's dirty work against ordinary decency", "Hope of having all his people in one class"]
  changes_from_prior:
  - {what: "Apologizes to Karuizawa ten months late", change_cause: DEVELOPMENT, evidence: ["COTE:Y2V06:spine15:para0445 to COTE:Y2V06:spine15:para0482"]}
  - {what: "Cheerful nature had been suppressed at entry, in Ayanokōji's view", change_cause: REVEALED_NOT_NEW, evidence: ["COTE:Y2V08:spine15:para0237 to COTE:Y2V08:spine15:para0241"]}
  span: {valid_from: "Y2V01", valid_until: "Y2V12.5", closed_by: "Y3V01", evidence_through: "Y2V12.5"}
- id: S-Y3V04
  selector: "@Y3V04"
  polity: "POLITY-RYUEN (Class B)"
  role: "Front-line fighter and greeter; weak at written contests"
  self_conception: "Ryūen's man, let down by Ayanokōji's choice of class but not estranged"
  dominant_tensions: ["From Y3V01 Ayanokōji leads an opposing class", "LIMITATION: only mentioned, not shown, in Y3V04"]
  changes_from_prior:
  - {what: "Loses the hope of a shared class", change_cause: RELATIONSHIP, evidence: ["COTE:Y3V01:spine16:para0455 to COTE:Y3V01:spine16:para0493"]}
  span: {valid_from: "Y3V01", valid_until: "Y3V04", closed_by: "Y3V05", evidence_through: "Y3V04"}
- id: S-Y3V05
  selector: "@Y3V05"
  polity: "POLITY-RYUEN (Class B)"
  role: "Exam participant; escort and well-wisher of Shiina Hiyori"
  self_conception: "Wants all his people kept"
  dominant_tensions: ["Trust in Ryūen against dislike of the risk Hiyori ran"]
  changes_from_prior:
  - {what: "States his position on divided loyalty", change_cause: DEVELOPMENT, evidence: ["COTE:Y3V05:spine16:para0651 to COTE:Y3V05:spine16:para0677"]}
  - {what: "Moderates voice and pressure around Hiyori when prompted", change_cause: DEVELOPMENT, evidence: ["COTE:Y3V05:spine16:para0550 to COTE:Y3V05:spine16:para0552", "COTE:Y3V05:spine16:para0578 to COTE:Y3V05:spine16:para0581"]}
  span: {valid_from: "Y3V05", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
history:
- {id: H01, event: "Accuses Sudō Ken of assault and withdraws under a bluff", occurred: "Y1V02", disclosed: "Y1V02", known_to_character: "knows", evidence: ["COTE:Y1V02:spine40:para0190 to COTE:Y1V02:spine40:para0222"], span: {valid_from: "Y1V02", valid_until: null, closed_by: null, evidence_through: "Y1V02"}}
- {id: H02, event: "Resisted Ryūen after entry and was beaten", occurred: "before Y1V02", disclosed: "Y1V06", known_to_character: "knows; reminded of it by Ryūen before the class in Y1V06 he shivers slightly and stammers assent; reminded by Ibuki in Y1V11 that he used to hate Ryūen, he tells her, flustered, not to bring it up", evidence: ["COTE:Y1V06:spine13:para0182 to COTE:Y1V06:spine13:para0185", "COTE:Y1V11:spine19:para0246 to COTE:Y1V11:spine19:para0249"], span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y1V11"}}
- {id: H03, event: "Pours water on Karuizawa Kei by order; is beaten by Ayanokōji", occurred: "Y1V07", disclosed: "Y1V07", known_to_character: "knows", evidence: ["COTE:Y1V07:spine30:para0066 to COTE:Y1V07:spine30:para0071", "COTE:Y1V07:spine30:para0106 to COTE:Y1V07:spine30:para0108", "COTE:Y1V07:spine36:para0200 to COTE:Y1V07:spine36:para0254"], span: {valid_from: "Y1V07", valid_until: null, closed_by: null, evidence_through: "Y1V07"}}
- {id: H04, event: "With Yamada Albert, says he will leave school if Ryūen does", occurred: "Y1V07", disclosed: "Y1V07", known_to_character: "knows", evidence: ["COTE:Y1V07:spine41:para0101 to COTE:Y1V07:spine41:para0125", "COTE:Y1V07:spine41:para0160 to COTE:Y1V07:spine41:para0164"], span: {valid_from: "Y1V07", valid_until: null, closed_by: null, evidence_through: "Y1V07"}}
- {id: H05, event: "Begs Ayanokōji for a way to save Ryūen and helps steer votes onto Manabe Shiho", occurred: "Y1V10", disclosed: "Y1V10", known_to_character: "knows", evidence: ["COTE:Y1V10:spine18:para0484 to COTE:Y1V10:spine18:para0577", "COTE:Y1V10:spine18:para0688 to COTE:Y1V10:spine18:para0717"], span: {valid_from: "Y1V10", valid_until: null, closed_by: null, evidence_through: "Y1V10"}}
- {id: H06, event: "Hesitates to vouch for Ibuki Mio until time runs out", occurred: "Y2V05", disclosed: "Y2V05", known_to_character: "knows", evidence: ["COTE:Y2V05:spine15:para0210 to COTE:Y2V05:spine15:para0218"], span: {valid_from: "Y2V05", valid_until: null, closed_by: null, evidence_through: "Y2V05"}}
- {id: H07, event: "Apologizes to Karuizawa; proposes a joint birthday party; is kicked for asking Ryūen", occurred: "Y2V06 to Y2V07", disclosed: "Y2V06, Y2V07", known_to_character: "knows", evidence: ["COTE:Y2V06:spine15:para0445 to COTE:Y2V06:spine15:para0509", "COTE:Y2V07:spine14:para0282 to COTE:Y2V07:spine14:para0285"], span: {valid_from: "Y2V06", valid_until: null, closed_by: null, evidence_through: "Y2V07"}}
motives:
- id: M01
  motive: "See Ryūen win, at his side"
  protected_interest: "The class's chance and a loyalty he chose"
  basis: SELF_REPORT
  yields_to: ["In public, his own safety and the cover story (Y1V10)"]
  span: {valid_from: "Y1V07", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
  evidence: ["COTE:Y1V07:spine28:para0131", "COTE:Y1V07:spine41:para0163", "COTE:Y1V10:spine17:para0062 to COTE:Y1V10:spine17:para0071", "COTE:Y1V11:spine19:para0247", "COTE:Y3V05:spine16:para0651", "COTE:Y3V05:spine16:para0677"]
- id: M02
  motive: "Keep and help the people he has taken to, whatever their class"
  protected_interest: "Friendship without exclusions"
  basis: SELF_REPORT
  yields_to: ["M01 inside a class contest", "A direct order"]
  span: {valid_from: "Y1V08", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
  evidence: ["COTE:Y1V08:spine16:para0086 to COTE:Y1V08:spine16:para0105", "COTE:Y2V02:spine13:para0999 to COTE:Y2V02:spine13:para1004", "COTE:Y2V04.5:spine11:para0227", "COTE:Y2V12.5:spine20:para0107 to COTE:Y2V12.5:spine20:para0109", "COTE:Y3V05:spine16:para0665 to COTE:Y3V05:spine16:para0677"]
- id: M03
  motive: "Put right what he has done wrong"
  protected_interest: "Being able to face the person"
  basis: ENACTED
  yields_to: ["Obliviousness, until reminded"]
  span: {valid_from: "Y1V08", valid_until: null, closed_by: null, evidence_through: "Y2V06"}
  evidence: ["COTE:Y1V08:spine15:para0560 to COTE:Y1V08:spine15:para0565", "COTE:Y1V08:spine16:para0086 to COTE:Y1V08:spine16:para0091", "COTE:Y2V06:spine15:para0445 to COTE:Y2V06:spine15:para0482"]
rules:
- id: R01
  revises: null
  trigger: "Ryūen orders something that troubles him"
  appraisal: "This is reckless and may get us caught, perhaps wrong too, but he has decided"
  competing_priorities: ["M01", "fear", "his own scruple"]
  winning_priority: "M01 with fear"
  response_family: ["one spoken doubt when someone is to be hurt (Y1V07 only); none for a dirty trick or a nuisance", "quick assent", "performance, sometimes half-hearted", "a word of excuse to the victim"]
  excludes: ["open refusal", "informing on Ryūen"]
  counterconditions: ["Ryūen himself is the one endangered: he acts against his wishes", "The victim is a present friend: untested", "An order for ordinary dirty tricks against rivals (faked injury in Y2V06, break-in on Ichinose's class in Y2V09): he plays his part without scruple"]
  alternatives: ["Pure fear", "Lack of thought about victims"]
  characteristic_error: "Lets one protest, or none, be the end of it"
  relationship_scope: [COTE_CHAR_RYUEN_KAKERU]
  mode: ACUTE_STRESS
  support_class: STRONG_GENERALIZATION
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y1V07 roof: water and attack, one evening", "Y2V07 leak against Ayanokōji's class: tense, no protest; the quarrel was staged and he had not been told", "Y2V06 feigned injury against class A: no doubt voiced", "Y2V09 harassment of Ichinose's class: embarrassed, no doubt voiced"]
  evidence: ["COTE:Y1V07:spine28:para0126 to COTE:Y1V07:spine28:para0131", "COTE:Y1V07:spine28:para0320 to COTE:Y1V07:spine28:para0322", "COTE:Y1V07:spine30:para0066 to COTE:Y1V07:spine30:para0071", "COTE:Y1V07:spine36:para0177 to COTE:Y1V07:spine36:para0200", "COTE:Y2V06:spine16:para0208 to COTE:Y2V06:spine16:para0226", "COTE:Y2V06:spine16:para0289 to COTE:Y2V06:spine16:para0291", "COTE:Y2V09:spine14:para0378 to COTE:Y2V09:spine14:para0409", "COTE:Y2V07:spine11:para0462 to COTE:Y2V07:spine11:para0493", "COTE:Y2V07:spine18:para0131 to COTE:Y2V07:spine18:para0133"]
  counterevidence: ["COTE:Y1V07:spine41:para0101 to COTE:Y1V07:spine41:para0125", "COTE:Y2V06:spine15:para0473", "COTE:Y2V11:spine16:para0203 to COTE:Y2V11:spine16:para0204", "COTE:Y2V11:spine16:para0362"]
  disconfirmed_by: "He refuses, or stops partway, when ordered to harm someone"
  span: {valid_from: "Y1V07", valid_until: null, closed_by: null, evidence_through: "Y2V11"}
  tests: []
- id: R02
  revises: null
  trigger: "He sees that he has hurt or misjudged someone"
  appraisal: "That was my fault"
  competing_priorities: ["pride", "M03"]
  winning_priority: "M03"
  response_family: ["breaks off and names his fault", "hits his own head or knee", "loud apology", "offers labour or an extravagant plan"]
  excludes: ["self-justification beyond a stammer", "lasting resentment of the accuser"]
  counterconditions: ["Nobody has reminded him: he may not notice", "Ryūen's plan was the cause: he defends the plan while regretting the harm"]
  alternatives: ["Deference to the stronger side (Karuizawa's view)", "Wish to be liked"]
  characteristic_error: "Hurries the injured person towards celebration"
  relationship_scope: general
  mode: ORDINARY_DOMINANT
  support_class: STRONG_GENERALIZATION
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y1V08 Keisei", "Y2V06 Karuizawa"]
  evidence: ["COTE:Y1V08:spine15:para0556 to COTE:Y1V08:spine15:para0565", "COTE:Y1V08:spine16:para0086 to COTE:Y1V08:spine16:para0091", "COTE:Y2V06:spine15:para0445 to COTE:Y2V06:spine15:para0509"]
  counterevidence: ["COTE:Y2V12.5:spine20:para0123 to COTE:Y2V12.5:spine20:para0154", "COTE:Y3V05:spine16:para0496 to COTE:Y3V05:spine16:para0498"]
  disconfirmed_by: "Shown plain harm he did, he shrugs it off"
  span: {valid_from: "Y1V08", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
  tests: []
- id: R03
  revises: null
  trigger: "Someone near him is alone, short of help or in trouble"
  appraisal: "This is my business"
  competing_priorities: ["M02", "class advantage"]
  winning_priority: "M02"
  response_family: ["sweeps them into company", "asks around on their behalf", "offers help and refuses payment", "tactless remark along the way"]
  excludes: ["calculating the return", "waiting to be asked politely"]
  counterconditions: ["Ryūen has marked the person", "A sensible friend tells him to stop", "He is himself wretched, as early in the Y1V08 camp"]
  alternatives: ["Ordinary sociability", "Building goodwill for the class"]
  characteristic_error: "Decides for people what will please them"
  relationship_scope: general
  mode: ORDINARY_DOMINANT
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y2V01 Sudō", "Y2V02 Nishino, Ibuki and Ayanokōji", "Y2V08 dinner", "Y3V05 Hiyori"]
  evidence: ["COTE:Y1V08:spine16:para0086 to COTE:Y1V08:spine16:para0105", "COTE:Y2V01:spine13:para0317 to COTE:Y2V01:spine13:para0332", "COTE:Y2V02:spine13:para0996 to COTE:Y2V02:spine13:para1004", "COTE:Y2V02:spine15:para0257 to COTE:Y2V02:spine15:para0275", "COTE:Y2V08:spine15:para0222 to COTE:Y2V08:spine15:para0248", "COTE:Y3V05:spine16:para0535 to COTE:Y3V05:spine16:para0543"]
  counterevidence: ["COTE:Y1V08:spine15:para0296 to COTE:Y1V08:spine15:para0321", "COTE:Y2V05:spine15:para0210 to COTE:Y2V05:spine15:para0218"]
  disconfirmed_by: "He leaves a stranded friend alone though nothing prevents him"
  span: {valid_from: "Y1V08", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
  tests: []
- id: R04
  revises: null
  trigger: "Two of his loyalties are set against each other"
  appraisal: "There is no need to give either up"
  competing_priorities: ["M01", "M02"]
  winning_priority: "M01 inside the contest, M02 everywhere else"
  response_family: ["wishes both well", "says he backs Ryūen when classes fight", "tries to bring the parties together, without leave and ready to be hit by Ryūen for it", "names his own standing doubt"]
  excludes: ["renouncing the friend to prove loyalty", "changing sides"]
  counterconditions: ["A real cost to one party forces a choice: not yet shown"]
  alternatives: ["Not having thought it through", "Keeping in with two strong men"]
  characteristic_error: "Tells the friend what troubles him and not the leader"
  relationship_scope: general
  mode: MIXED
  support_class: STRONG_GENERALIZATION
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y2V02 group proposal behind Ryūen's back", "Y2V12.5 invitation", "Y3V05 conversation"]
  evidence: ["COTE:Y2V02:spine13:para0645 to COTE:Y2V02:spine13:para0651", "COTE:Y2V12.5:spine20:para0106 to COTE:Y2V12.5:spine20:para0110", "COTE:Y3V05:spine16:para0651 to COTE:Y3V05:spine16:para0677"]
  counterevidence: ["COTE:Y3V03:spine16:para0049 to COTE:Y3V03:spine16:para0070"]
  disconfirmed_by: "He breaks with Ayanokōji at Ryūen's wish, or acts against Ryūen for him"
  span: {valid_from: "Y2V02", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
  tests: []
- id: R05
  revises: null
  trigger: "A friend refuses him or disappoints his hopes"
  appraisal: "It hurts, and it can't be helped"
  competing_priorities: ["M02", "disappointment"]
  winning_priority: "M02"
  response_family: ["shout and broken sentence", "brief dismay", "return to chatter", "a plan for next time"]
  excludes: ["sulking", "reproach held over"]
  counterconditions: ["Ryūen silences him: he apologizes at once"]
  alternatives: ["Shallow feeling", "Cover for hurt, as Ayanokōji suspects on the ship"]
  characteristic_error: "Hides how much it cost him"
  relationship_scope: general
  mode: ORDINARY_DOMINANT
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y2V07 party refused", "Y2V12.5 invitation refused", "Y3V01 change of class"]
  evidence: ["COTE:Y2V07:spine14:para0282 to COTE:Y2V07:spine14:para0285", "COTE:Y2V12.5:spine20:para0189", "COTE:Y3V01:spine16:para0455 to COTE:Y3V01:spine16:para0493", "COTE:Y2V04.5:spine11:para0168 to COTE:Y2V04.5:spine11:para0170"]
  counterevidence: ["COTE:Y1V08:spine13:para0010 to COTE:Y1V08:spine13:para0022"]
  disconfirmed_by: "He nurses a grievance against a friend over time"
  span: {valid_from: "Y2V04.5", valid_until: null, closed_by: null, evidence_through: "Y3V01"}
  tests: []
- id: R06
  revises: null
  trigger: "A classmate's place is at stake and someone must step forward"
  appraisal: "I ought to, and I am afraid of what it means"
  competing_priorities: ["M02", "class policy", "his own safety"]
  winning_priority: "Varies: action for Ryūen, delay for Ibuki"
  response_family: ["trembles and starts to speak", "seeks someone cleverer to find a way", "asks whether nobody need go"]
  excludes: ["naming a victim with relish"]
  counterconditions: ["Ryūen is the one at stake: he presses on", "Someone sensible restrains him: he is held"]
  alternatives: ["Loyalty reserved for Ryūen", "Slowness alone"]
  characteristic_error: "Reaches his decision after the time is up"
  relationship_scope: general
  mode: ACUTE_STRESS
  support_class: BOUNDED_EXTRAPOLATION
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y1V10 Ryūen", "Y2V05 Ibuki"]
  evidence: ["COTE:Y1V10:spine17:para0047 to COTE:Y1V10:spine17:para0071", "COTE:Y1V10:spine18:para0484 to COTE:Y1V10:spine18:para0600", "COTE:Y2V05:spine15:para0210 to COTE:Y2V05:spine15:para0218"]
  counterevidence: ["COTE:Y1V10:spine18:para0710 to COTE:Y1V10:spine18:para0717"]
  disconfirmed_by: "He stakes his place for a classmate promptly, or shows no unease at an expulsion"
  span: {valid_from: "Y1V10", valid_until: null, closed_by: null, evidence_through: "Y2V05"}
  tests: []
knowledge:
- {id: K01, proposition: "Ayanokōji defeated Ryūen, Albert, Ibuki and himself", state: "knows; keeps it from classmates", route: "eyewitness", from: null, false_belief: false, evidence: ["COTE:Y1V07:spine36:para0200 to COTE:Y1V07:spine36:para0254", "COTE:Y1V07.5:spine12:para0437 to COTE:Y1V07.5:spine12:para0439", "COTE:Y1V07.5:spine12:para0472 to COTE:Y1V07.5:spine12:para0476"], span: {valid_from: "Y1V07", valid_until: null, closed_by: null, evidence_through: "Y1V07.5"}}
- {id: K02, proposition: "Hiyori cares for Ayanokōji", state: "takes it as settled", route: "observation", from: null, false_belief: false, evidence: ["COTE:Y2V12.5:spine20:para0123", "COTE:Y3V02:spine16:para0404 to COTE:Y3V02:spine16:para0410", "COTE:Y3V05:spine16:para0537 to COTE:Y3V05:spine16:para0543"], span: {valid_from: "Y2V12.5", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {id: K03, proposition: "Hiyori risked expulsion in the Y3V04 token exam", state: "learned only afterwards", route: "was told later", from: "not named", false_belief: false, evidence: ["COTE:Y3V05:spine16:para0645 to COTE:Y3V05:spine16:para0656"], span: {valid_from: "Y3V05", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {id: K04, proposition: "Ayanokōji counts him as a friend", state: "hopes; says he does not know", route: "Hiyori reassures him", from: "Shiina Hiyori", false_belief: UNKNOWN, evidence: ["COTE:Y3V05:spine16:para0665 to COTE:Y3V05:spine16:para0668"], span: {valid_from: "Y3V05", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
relationships:
- id: D01
  toward: COTE_CHAR_RYUEN_KAKERU
  trust: "Until the roof in Y1V07 obedience from fear after his defeat (COTE:Y1V06:spine13:para0184), with a doubt spoken once; after it a loyalty he chooses, and near total trust in his judgment of how to win"
  leverage_and_dependence: "Dependent; endures kicks; has little hold over him beyond devotion"
  disclosure: "Reports, questions and praise; private unease is told to others"
  refusal_capacity: "Very low to his face; can act for him against his stated wish"
  modifies: ["R01", "R04", "R06"]
  span: {valid_from: "Y1V02", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
  evidence: ["COTE:Y1V07:spine28:para0126 to COTE:Y1V07:spine28:para0131", "COTE:Y1V07:spine41:para0101 to COTE:Y1V07:spine41:para0125", "COTE:Y1V11:spine19:para0089 to COTE:Y1V11:spine19:para0114", "COTE:Y1V11:spine19:para0247", "COTE:Y2V07:spine14:para0282", "COTE:Y3V05:spine16:para0645 to COTE:Y3V05:spine16:para0653"]
- id: D02
  toward: COTE_CHAR_AYANOKOJI_KIYOTAKA
  trust: "Terror in Y1V07, still shown in Y1V08; great trust from Y2V02: admires strength and likes the person"
  leverage_and_dependence: "Seeks his advice; offers help without price"
  disclosure: "Unguarded affection; hides some hurt"
  refusal_capacity: "Rarely wishes to; opposes him in class contests"
  modifies: ["R03", "R04", "R05"]
  span: {valid_from: "Y1V07", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
  evidence: ["COTE:Y1V08:spine11:para0866 to COTE:Y1V08:spine11:para0871", "COTE:Y2V02:spine13:para0626", "COTE:Y2V02:spine13:para0999 to COTE:Y2V02:spine13:para1004", "COTE:Y2V04.5:spine11:para0168 to COTE:Y2V04.5:spine11:para0170", "COTE:Y2V04.5:spine11:para0227 to COTE:Y2V04.5:spine11:para0230", "COTE:Y3V05:spine16:para0665 to COTE:Y3V05:spine16:para0677"]
- id: D03
  toward: COTE_CHAR_SHIINA_HIYORI
  trust: "Respects her judgment; she can check his temper"
  leverage_and_dependence: "From Y2V12.5: tries to serve her feelings for Ayanokōji"
  disclosure: "In Y3V05: says plainly he would have hated to lose her"
  refusal_capacity: "Yields to her request"
  modifies: ["R03: overbearing in Y2V12.5, milder in Y3V05"]
  span: {valid_from: "Y1V09", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
  evidence: ["COTE:Y1V09:spine16:para0744 to COTE:Y1V09:spine16:para0750", "COTE:Y2V12.5:spine20:para0123 to COTE:Y2V12.5:spine20:para0154", "COTE:Y3V05:spine16:para0537 to COTE:Y3V05:spine16:para0552", "COTE:Y3V05:spine16:para0645 to COTE:Y3V05:spine16:para0656"]
- id: D04
  toward: COTE_CHAR_KARUIZAWA_KEI
  trust: "None claimed; from Y2V06 knows himself in debt"
  leverage_and_dependence: "From Y2V06: she holds the moral advantage"
  disclosure: "Full apology in Y2V06"
  refusal_capacity: "In Y2V06: accepts her terms at once"
  modifies: ["R02"]
  span: {valid_from: "Y1V07", valid_until: null, closed_by: null, evidence_through: "Y2V06"}
  evidence: ["COTE:Y1V07:spine30:para0066 to COTE:Y1V07:spine30:para0071", "COTE:Y2V06:spine15:para0445 to COTE:Y2V06:spine15:para0509"]
- id: D05
  toward: COTE_CHAR_IBUKI_MIO
  trust: "Takes her for one of his own"
  leverage_and_dependence: "Leans on her to come along; is hit for it"
  disclosure: "Open"
  refusal_capacity: "Argues back"
  modifies: ["R06: the failed minute"]
  span: {valid_from: "Y1V10", valid_until: null, closed_by: null, evidence_through: "Y3V01"}
  evidence: ["COTE:Y1V10:spine17:para0047 to COTE:Y1V10:spine17:para0060", "COTE:Y1V10:spine18:para0497 to COTE:Y1V10:spine18:para0516", "COTE:Y2V02:spine15:para0268 to COTE:Y2V02:spine15:para0275", "COTE:Y2V05:spine15:para0210 to COTE:Y2V05:spine15:para0218", "COTE:Y3V01:spine18:para0453 to COTE:Y3V01:spine18:para0457"]
- id: D06
  toward: COTE_CHAR_NISHINO_TAKEKO
  trust: "Takes her corrections, complaining"
  leverage_and_dependence: "Found her a group; she curbs him"
  disclosure: "Easy"
  refusal_capacity: "Protests, then complies"
  modifies: ["R03", "R06: she held him back"]
  span: {valid_from: "Y1V10", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
  evidence: ["COTE:Y1V10:spine18:para0691", "COTE:Y2V02:spine13:para0941 to COTE:Y2V02:spine13:para0948", "COTE:Y2V02:spine15:para0261 to COTE:Y2V02:spine15:para0267", "COTE:Y2V05:spine15:para0212", "COTE:Y3V05:spine16:para0578 to COTE:Y3V05:spine16:para0581", "COTE:Y3V05:spine16:para0680 to COTE:Y3V05:spine16:para0696"]
- id: D07
  toward: COTE_CHAR_YAMADA_ALBERT
  trust: "Best friend"
  leverage_and_dependence: "Speaks for him"
  disclosure: "Assumed, seldom shown"
  refusal_capacity: UNKNOWN
  modifies: ["R03"]
  span: {valid_from: "Y1V07", valid_until: null, closed_by: null, evidence_through: "Y2V04.5"}
  evidence: ["COTE:Y1V07:spine41:para0101 to COTE:Y1V07:spine41:para0125", "COTE:Y1V11.5:spine14:para0149 to COTE:Y1V11.5:spine14:para0157", "COTE:Y2V04.5:spine11:para0150 to COTE:Y2V04.5:spine11:para0156"]
ordinary_life:
- id: P01
  item: "New films on opening day"
  category: EXPLICIT_PREFERENCE
  audience_and_constraint: "Told to Ayanokōji"
  occurrences: ["Y2V04.5"]
  evidence: ["COTE:Y2V04.5:spine11:para0126 to COTE:Y2V04.5:spine11:para0129"]
  span: {valid_from: "Y2V04.5", valid_until: null, closed_by: null, evidence_through: "Y2V04.5"}
- id: P02
  item: "Collecting national flags"
  category: EXPLICIT_PREFERENCE
  audience_and_constraint: "Caught from Albert's collection"
  occurrences: ["Y2V04.5"]
  evidence: ["COTE:Y2V02:spine13:para0573 to COTE:Y2V02:spine13:para0575", "COTE:Y2V04.5:spine11:para0150 to COTE:Y2V04.5:spine11:para0152"]
  span: {valid_from: "Y2V04.5", valid_until: null, closed_by: null, evidence_through: "Y2V04.5"}
- id: P03
  item: "Eating with others, and eating a great deal"
  category: REPEATED_VOLUNTARY_CHOICE
  audience_and_constraint: "Calls people to his table; crab in Hokkaido"
  occurrences: ["Y2V08", "Y3V01 fried pasta"]
  evidence: ["COTE:Y2V08:spine15:para0222 to COTE:Y2V08:spine15:para0248", "COTE:Y3V01:spine16:para0642 to COTE:Y3V01:spine16:para0645"]
  span: {valid_from: "Y2V08", valid_until: null, closed_by: null, evidence_through: "Y3V01"}
- id: P04
  item: "A festival stall devised with Albert"
  category: SITUATIONAL_CHOICE
  audience_and_constraint: "Paid from his own points, with Ryūen's leave"
  occurrences: ["Y2V07"]
  evidence: ["COTE:Y2V07:spine14:para0338 to COTE:Y2V07:spine14:para0349"]
  span: {valid_from: "Y2V07", valid_until: null, closed_by: null, evidence_through: "Y2V07"}
- id: P05
  item: "Singing at karaoke"
  category: SITUATIONAL_CHOICE
  audience_and_constraint: "Told by Ryūen to sing; does it with pride"
  occurrences: ["Y3V02"]
  evidence: ["COTE:Y3V02:spine16:para0419 to COTE:Y3V02:spine16:para0423"]
  span: {valid_from: "Y3V02", valid_until: null, closed_by: null, evidence_through: "Y3V02"}
- id: P06
  item: "Manga"
  category: SITUATIONAL_CHOICE
  audience_and_constraint: "Defends it as reading when teased"
  occurrences: ["Y3V05"]
  evidence: ["COTE:Y3V05:spine16:para0517 to COTE:Y3V05:spine16:para0519"]
  span: {valid_from: "Y3V05", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
- id: P07
  item: "Schoolwork"
  category: IMPOSED_CONDUCT
  audience_and_constraint: "Does the minimum; ignores Katsuragi's assignments"
  occurrences: ["Y3V01"]
  evidence: ["COTE:Y3V01:spine16:para0661 to COTE:Y3V01:spine16:para0665"]
  span: {valid_from: "Y3V01", valid_until: null, closed_by: null, evidence_through: "Y3V01"}
written_speech:
- id: V01
  recipient_or_mode: "Friends and rivals of his year"
  self_reference: "俺"
  address: "おまえ; bare surnames, shouted"
  register: "Loud, plain, friendly-rough; ぜ, だろ, じゃん, んだよ"
  under_stress: "Breaks off before the object of the sentence; curses himself"
  would_be_wrong: ["irony", "cold threat", "neat analysis", "long-held grudge"]
  written_voice: B
  voice_permission: VOICE_REALIZATION_BOUNDED
  evidence: ["COTE:Y1V08:spine16:para0086 to COTE:Y1V08:spine16:para0105", "COTE:Y1V11.5:spine14:para0103 to COTE:Y1V11.5:spine14:para0157", "COTE:Y2V04.5:spine11:para0126 to COTE:Y2V04.5:spine11:para0230", "COTE:Y2V12.5:spine20:para0076 to COTE:Y2V12.5:spine20:para0143", "COTE:Y3V05:spine16:para0645 to COTE:Y3V05:spine16:para0722"]
  span: {valid_from: "Y1V08", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
- id: V02
  recipient_or_mode: "Ryūen"
  self_reference: "俺"
  address: "龍園さん, never without さん except when acting his overthrower"
  register: "です, ます clipped to っす; うす"
  under_stress: "Hurried assent: は、はいっ; すんません"
  would_be_wrong: ["おまえ or a bare 龍園 in earnest", "dry contradiction"]
  written_voice: B
  voice_permission: VOICE_REALIZATION_BOUNDED
  evidence: ["COTE:Y1V07:spine28:para0126 to COTE:Y1V07:spine28:para0131", "COTE:Y1V07.5:spine12:para0439", "COTE:Y2V06:spine16:para0226", "COTE:Y2V11:spine16:para0285 to COTE:Y2V11:spine16:para0289", "COTE:Y3V03:spine16:para0049 to COTE:Y3V03:spine16:para0069"]
  span: {valid_from: "Y1V06", valid_until: null, closed_by: null, evidence_through: "Y3V03"}
- id: V03
  recipient_or_mode: "Hostile front, Year 1"
  self_reference: "俺"
  address: "おまえ, おまえら, こいつ"
  register: "Sneering and abusive, with sudden stops"
  under_stress: "って、 turning on himself"
  would_be_wrong: ["using it as his normal Year 3 manner"]
  written_voice: C
  voice_permission: VOICE_REGISTER_ONLY
  evidence: ["COTE:Y1V02:spine40:para0194 to COTE:Y1V02:spine40:para0222", "COTE:Y1V08:spine13:para0010 to COTE:Y1V08:spine13:para0022", "COTE:Y1V08:spine15:para0296 to COTE:Y1V08:spine15:para0321", "COTE:Y1V08:spine15:para0560"]
  span: {valid_from: "Y1V02", valid_until: "Y1V09", closed_by: "Y1V11", evidence_through: "Y1V08"}
abilities:
- {id: A01, capacity: "Physical strength, stamina and recovery", demonstrated: true, limits: "Average agility in Ayanokōji's view; outclassed by Ryūen, Hōsen and Ayanokōji", willingness: "High", evidence: ["COTE:Y1V08:spine16:para0023 to COTE:Y1V08:spine16:para0024", "COTE:Y1V08:spine18:para0161 to COTE:Y1V08:spine18:para0166", "COTE:Y2V04:spine17:para0917 to COTE:Y2V04:spine17:para0919", "COTE:Y2V04.5:spine11:para0143"], span: {valid_from: "Y1V08", valid_until: null, closed_by: null, evidence_through: "Y2V04.5"}}
- {id: A02, capacity: "Seeing one good practical point", demonstrated: true, limits: "Does not follow it to the next step", willingness: "Blurts it", evidence: ["COTE:Y1V02:spine40:para0194", "COTE:Y1V10:spine18:para0715 to COTE:Y1V10:spine18:para0717", "COTE:Y2V12.5:spine20:para0088 to COTE:Y2V12.5:spine20:para0090", "COTE:Y2V11:spine16:para0285 to COTE:Y2V11:spine16:para0289"], span: {valid_from: "Y1V02", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}}
- {id: A03, capacity: "Respecting others' worth and holding a group together from below", demonstrated: true, limits: "Not a leader or strategist, by Ayanokōji's judgment", willingness: "High once won over", evidence: ["COTE:Y1V08:spine12:para0139", "COTE:Y1V08:spine16:para0005", "COTE:Y1V08:spine16:para0086 to COTE:Y1V08:spine16:para0105"], span: {valid_from: "Y1V08", valid_until: null, closed_by: null, evidence_through: "Y1V08"}}
- {id: A04, capacity: "Keeping secrets", demonstrated: true, limits: "Kept the roof secret; leaks small things and confidences", willingness: "Sincere", evidence: ["COTE:Y1V07.5:spine12:para0439", "COTE:Y1V07.5:spine12:para0475", "COTE:Y1V11.5:spine14:para0117 to COTE:Y1V11.5:spine14:para0119", "COTE:Y2V02:spine13:para1025 to COTE:Y2V02:spine13:para1028"], span: {valid_from: "Y1V07.5", valid_until: null, closed_by: null, evidence_through: "Y2V02"}}
- {id: A05, capacity: "Schoolwork", demonstrated: true, limits: "Among the weakest; first of his class out in the Y2V10 quiz", willingness: "Low", evidence: ["COTE:Y2V10:spine16:para0284", "COTE:Y3V01:spine16:para0661 to COTE:Y3V01:spine16:para0665"], span: {valid_from: "Y2V10", valid_until: null, closed_by: null, evidence_through: "Y3V01"}}
stress:
- {load: "Obeying against scruple on the roof", observed_change: "Hesitation, a muttered excuse, a careless blow; then furious attack", recovery: "Next morning refuses to let Ryūen go alone", singular: false, evidence: ["COTE:Y1V07:spine28:para0320 to COTE:Y1V07:spine28:para0322", "COTE:Y1V07:spine36:para0177 to COTE:Y1V07:spine36:para0254", "COTE:Y1V07:spine41:para0101 to COTE:Y1V07:spine41:para0125"], span: {valid_from: "Y1V07", valid_until: null, closed_by: null, evidence_through: "Y1V07"}}
- {load: "False credit for beating Ryūen", observed_change: "Aggressive and careless with weaker boys, timid before Ayanokōji", recovery: "Keisei's night apology", singular: true, evidence: ["COTE:Y1V08:spine11:para0866 to COTE:Y1V08:spine11:para0871", "COTE:Y1V08:spine12:para0139", "COTE:Y1V08:spine15:para0296 to COTE:Y1V08:spine15:para0321", "COTE:Y1V08:spine15:para0556 to COTE:Y1V08:spine15:para0565"], span: {valid_from: "Y1V07.5", valid_until: null, closed_by: null, evidence_through: "Y1V08"}}
- {load: "Goaded, or sees a schoolmate or Ryūen slighted", observed_change: "Flares at once: shouts, closes in, reaches for the collar, without weighing the penalty", recovery: "Stops unwillingly when someone he heeds checks him (Ryūen, Hiyori) or a stronger hand holds him (Katsuragi)", singular: false, evidence: ["COTE:Y1V09:spine16:para0603 to COTE:Y1V09:spine16:para0614", "COTE:Y1V09:spine16:para0744 to COTE:Y1V09:spine16:para0750", "COTE:Y2V01:spine13:para0318 to COTE:Y2V01:spine13:para0332", "COTE:Y2V05:spine15:para0298 to COTE:Y2V05:spine15:para0302"], span: {valid_from: "Y1V09", valid_until: null, closed_by: null, evidence_through: "Y2V05"}}
- {load: "One minute to vouch for Ibuki", observed_change: "Fine trembling, unfinished sentence", recovery: "Not shown", singular: false, evidence: ["COTE:Y2V05:spine15:para0210 to COTE:Y2V05:spine15:para0218"], span: {valid_from: "Y2V05", valid_until: null, closed_by: null, evidence_through: "Y2V05"}}
negative_constraints:
- {id: N01, unlikely: "Speaks slightingly of Ryūen in earnest", basis: REPEATED_CHOICE_AGAINST, scope: "Since Y1V07; cover story excepted", evidence: ["COTE:Y1V07.5:spine12:para0439", "COTE:Y3V05:spine16:para0645 to COTE:Y3V05:spine16:para0651"], span: {valid_from: "Y1V07", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {id: N02, unlikely: "Asks payment for helping a friend", basis: REFUSAL, scope: "Year 2, twice in one matter", evidence: ["COTE:Y2V02:spine13:para1003 to COTE:Y2V02:spine13:para1004", "COTE:Y2V02:spine13:para1035"], span: {valid_from: "Y2V02", valid_until: null, closed_by: null, evidence_through: "Y2V02"}}
- {id: N03, unlikely: "Hates someone because he is an opponent", basis: REFUSAL, scope: "Ayanokōji; stated in principle", evidence: ["COTE:Y3V05:spine16:para0677"], span: {valid_from: "Y3V05", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {id: N04, unlikely: "Talks about his childhood when asked", basis: REFUSAL, scope: "One occasion; a passing remark about his father in Y3V01", evidence: ["COTE:Y1V08:spine15:para0536 to COTE:Y1V08:spine15:para0540", "COTE:Y3V01:spine16:para0645"], span: {valid_from: "Y1V08", valid_until: null, closed_by: null, evidence_through: "Y3V01"}}
counterexamples:
- {id: X01, against: R01, conduct: "Goes behind Ryūen's back to save him and to propose a group with Ayanokōji", resolution: "He disobeys for Ryūen or in Ryūen's ignorance, not to his face over a victim", evidence: ["COTE:Y1V10:spine18:para0484 to COTE:Y1V10:spine18:para0499", "COTE:Y2V02:spine13:para0645 to COTE:Y2V02:spine13:para0651"], span: {valid_from: "Y1V10", valid_until: null, closed_by: null, evidence_through: "Y2V02"}}
- {id: X02, against: R03, conduct: "Leads Tokitō into Ryūen's hands and tells him to give in", resolution: "The marked dissident falls outside his help; he thinks submission is good advice", evidence: ["COTE:Y2V11:spine16:para0158 to COTE:Y2V11:spine16:para0204"], span: {valid_from: "Y2V11", valid_until: null, closed_by: null, evidence_through: "Y2V11"}}
- {id: X03, against: R02, conduct: "Does not notice Hiyori's discomfort while he holds her hand", resolution: "Repair needs recognition, and he often lacks it unaided", evidence: ["COTE:Y2V12.5:spine20:para0123 to COTE:Y2V12.5:spine20:para0154"], span: {valid_from: "Y2V12.5", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}}
- {id: X04, against: R06, conduct: "Accepts Ibuki's choice of Manabe and plans the votes", resolution: "He balks at choosing, not at carrying out, when Ryūen's stay depends on it", evidence: ["COTE:Y1V10:spine18:para0710 to COTE:Y1V10:spine18:para0717"], span: {valid_from: "Y1V10", valid_until: null, closed_by: null, evidence_through: "Y1V10"}}
scenario_permissions:
- {domain: "canonical encounter", permission: CONTEXT_ANCHORED, voice_permission: VOICE_REALIZATION_BOUNDED, reason: "Well shown with Ryūen, Ayanokōji, Ibuki, Hiyori, Nishino; fix the volume and whether an order exists", span: {valid_from: "Y1V02", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {domain: "ordinary social", permission: PORTABLE_BOUNDED, voice_permission: VOICE_REALIZATION_BOUNDED, reason: "Meals, invitations, favours, apology and refusal recur", span: {valid_from: "Y1V08", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {domain: "high-stakes strategy", permission: CONTEXT_ANCHORED, voice_permission: VOICE_REGISTER_ONLY, reason: "Supports the runner, fighter or nervous questioner, not the planner", span: {valid_from: "Y1V02", valid_until: null, closed_by: null, evidence_through: "Y3V03"}}
- {domain: "intimate or romantic", permission: ABSTAIN_CHARACTER_SPECIFIC, voice_permission: VOICE_ABSTAIN, reason: "Only a general wish for a girlfriend is shown; no sexual scenarios", span: {valid_from: "Y1V02", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {domain: "cross-setting transfer", permission: STRUCTURAL_ONLY, voice_permission: VOICE_PARAPHRASE_ONLY, reason: "Additive loyalty and late repair could travel; Ryūen's hold on him is particular", span: {valid_from: "Y1V08", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
abstention:
- {question: "What would he do if Ryūen ordered harm to Hiyori or Ayanokōji in Year 3?", missing_evidence: "He learns of Hiyori's risk only afterwards", gate: null, would_resolve: "Such an order in his presence", evidence: ["COTE:Y2V06:spine15:para0473 to COTE:Y2V06:spine15:para0476", "COTE:Y3V05:spine16:para0645 to COTE:Y3V05:spine16:para0653"], span: {valid_from: "Y3V05", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {question: "Would he have raised his hand for Ibuki with more time?", missing_evidence: "The minute ends mid-sentence", gate: null, would_resolve: "His own later account", evidence: ["COTE:Y2V05:spine15:para0210 to COTE:Y2V05:spine15:para0218"], span: {valid_from: "Y2V05", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {question: "For whom was the same-day cake in Y1V06?", missing_evidence: "Recipient unstated; Ryūen's 20 October birthday is disclosed a year later", gate: null, would_resolve: "A statement by anyone present", evidence: ["COTE:Y1V06:spine14:para0338 to COTE:Y1V06:spine14:para0345", "COTE:Y2V06:spine15:para0485 to COTE:Y2V06:spine15:para0489"], span: {valid_from: "Y1V06", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {question: "What was his home and middle-school life?", missing_evidence: "Rumour, one refusal, one remark about his father", gate: null, would_resolve: "Direct disclosure", evidence: ["COTE:Y1V02:spine30:para0007", "COTE:Y1V08:spine15:para0536 to COTE:Y1V08:spine15:para0540", "COTE:Y3V01:spine16:para0645"], span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {question: "Does he feel anything about Manabe's expulsion?", missing_evidence: "No later reflection is shown", gate: null, would_resolve: "Any scene in which he speaks of her", evidence: ["COTE:Y1V10:spine18:para0710 to COTE:Y1V10:spine18:para0717"], span: {valid_from: "Y1V10", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
```

Use notes. The fear of Year 1 and the affection of Year 3 use the same words to Ryūen, so the register alone does not date a scene. Do not make him wise: he reaches the kind answer directly and the consequences late. Do not make him a fool either: give him the one good observation he usually has.
