---
title: "Kōenji Rokusuke: reconstruction model through Year 3 Volume 5"
series: "Classroom of the Elite / ようこそ実力至上主義の教室へ"
artifact_type: character_reconstruction_model
status: active_provisional
authority_state: accepted_at_boundary_Y3V05
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
character_id: COTE_CHAR_KOENJI_ROKUSUKE
source_boundary: Y3V05
model_version: '1.0'
basis_commit: 7e748fb0688baec7d2b4a1b2f84ee46babbae1cb
calibration: NOT_CALIBRATED_BEYOND_Y2SL
validation_status: "Reviewed against the source by a non-author; sealed probe results and limits in COTE_CHARACTER_VALIDATION_RECORD.md"
do_not_use_as_literary_evidence: true
created_at: '2026-12-22'
---

# Kōenji Rokusuke: operational model

Kōenji Rokusuke is the gifted heir in the class led by Horikita Suzune. To predict him, ask first what kind of claim is being made on him. An assumed duty is refused; a stated bargain may be accepted and will be kept to the letter; a threat is answered with a warning; a danger to Wang Mei-Yu is met with quiet help. Then choose the surface: amusement, ornament, a frivolous reason. Do not let the surface choose the act. His own explanations are evidence of what he wants to be asked no further about. Any scene that needs his private feelings should abstain, and no scene may assume that he has received his father's condition.

```yaml
identity:
  character_id: COTE_CHAR_KOENJI_ROKUSUKE
  names: {ja: "高円寺六助", romanized: "Kōenji Rokusuke", aliases: ["高円寺", "高円寺くん", "六助"]}
  registry_entity_id: "classroom-of-the-elite:koenji-rokusuke"
  monograph: "../../05 Character Monographs/COTE_CHAR_MONOGRAPH_KOENJI_ROKUSUKE_THROUGH_Y3V05.md"
source_boundary:
  admitted_through: Y3V05
  excluded: ["Y1FF and Y2SL guidebooks: not in the text set and not used"]
  inspection_lanes: [TEXT]
  interior_access: "No sustained interior; brief third-person remarks in Y2V04 spine16, Y3V03 spine17 and Y3V05 spine15; otherwise his own statements, some admitted to be false, and the narration of Ayanokōji Kiyotaka and Horikita Suzune"
  analyst_exposure: "All volumes searched by name; major scenes read in Japanese; minor mentions sampled"
envelope:
  behavioral_breadth: robust
  temporal_continuity: robust
  relationship_coverage: specific_deep
  motive_access: strongly_inferred
  ordinary_life: present
  stress: present
  written_voice: A
  negative_constraints: strong
states:
- id: S-Y1
  selector: "@Y1"
  polity: "POLITY-HORIKITA (Class D at entry)"
  role: "Unused talent; irritant"
  self_conception: "Already complete; the school's grade cannot measure him"
  dominant_tensions: ["Freedom from the class against risk of expulsion by it", "Sees much against wish not to be involved"]
  changes_from_prior:
  - {what: "Admits a lie and a private route to Class A", change_cause: REVEALED_NOT_NEW, evidence: ["COTE:Y1V08:spine11:para0807", "COTE:Y1V08:spine11:para0820 to COTE:Y1V08:spine11:para0834"]}
  - {what: "Class vote makes him vulnerable; briefly supports Horikita", change_cause: CONTEXT, evidence: ["COTE:Y1V10:spine16:para0361 to COTE:Y1V10:spine16:para0374", "COTE:Y1V10:spine18:para0382"]}
  span: {valid_from: "Y1V01", valid_until: "Y1V11.5", closed_by: "Y2V01", evidence_through: "Y1V10"}
- id: S-Y2
  selector: "@Y2"
  polity: "POLITY-HORIKITA (Class D in spring, B by autumn, A by the start of Year 3)"
  role: "From Y2V04 contract holder: free until graduation, protected by the leader"
  self_conception: "Self-sufficient; adaptable to any environment"
  dominant_tensions: ["From Y2V04 dependence on Horikita's word against refusal to entrust himself to anyone", "Market dealing against unbought gratitude (disclosed in Y2V10)"]
  changes_from_prior:
  - {what: "Exchanges first place on the island for freedom and protection", change_cause: RELATIONSHIP, evidence: ["COTE:Y2V02:spine16:para0051 to COTE:Y2V02:spine16:para0088", "COTE:Y2V04:spine19:para0088 to COTE:Y2V04:spine19:para0097"]}
  - {what: "Debt to Wang Mei-Yu becomes known", change_cause: REVEALED_NOT_NEW, evidence: ["COTE:Y2V10:spine13:para0420 to COTE:Y2V10:spine13:para0440"]}
  - {what: "Father's condition shown to the reader", change_cause: REVEALED_NOT_NEW, evidence: ["COTE:Y2V12.5:spine18:para0529 to COTE:Y2V12.5:spine18:para0531"]}
  span: {valid_from: "Y2V01", valid_until: "Y2V12.5", closed_by: "Y3V01", evidence_through: "Y2V12.5"}
- id: S-Y3V04
  selector: "@Y3V04"
  polity: "POLITY-HORIKITA (Class A)"
  role: "Free neutral; occasional seller (Y3V02); helper of Wang (Y3V04)"
  self_conception: "Neutral, not to be made an enemy"
  dominant_tensions: ["Pressure from others to feel danger against his independence", "UNKNOWN whether his father's order has reached him"]
  changes_from_prior:
  - {what: "Warns Horikita with open irritation", change_cause: CONTEXT, evidence: ["COTE:Y3V02:spine14:para0126 to COTE:Y3V02:spine14:para0148"]}
  - {what: "Takes out nine opponents by chance encounter, spares the VIP, withdraws", change_cause: DISPOSITION, evidence: ["COTE:Y3V03:spine17:para0212 to COTE:Y3V03:spine17:para0238", "COTE:Y3V03:spine19:para0017"]}
  span: {valid_from: "Y3V01", valid_until: "Y3V04", closed_by: "Y3V05", evidence_through: "Y3V04"}
- id: S-Y3V05
  selector: "@Y3V05"
  polity: "POLITY-HORIKITA (Class A)"
  role: "Absent star of the shipboard contest"
  self_conception: "No worthy opponent, except by implication Ayanokōji"
  dominant_tensions: ["Appreciation of trained talent against a fixed view of men and women"]
  changes_from_prior:
  - {what: "Accepts a conditional challenge from the first-year Kuze", change_cause: RELATIONSHIP, evidence: ["COTE:Y3V05:spine15:para0388 to COTE:Y3V05:spine15:para0401"]}
  span: {valid_from: "Y3V05", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
history:
- {id: H01, event: "Only son and named successor of the Kōenji business group; physical and mental training in childhood by his own account", occurred: "before Y1V01", disclosed: "Y1V01, Y1V08", known_to_character: "knows", evidence: ["COTE:Y1V01:spine14:para0044", "COTE:Y1V01:spine25:para0098", "COTE:Y1V08:spine16:para0079"], span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y1V08"}}
- {id: H02, event: "Leaves the first island exam claiming illness; class loses thirty points", occurred: "Y1V03", disclosed: "Y1V03", known_to_character: "knows", evidence: ["COTE:Y1V03:spine43:para0106 to COTE:Y1V03:spine43:para0110"], span: {valid_from: "Y1V03", valid_until: null, closed_by: null, evidence_through: "Y1V03"}}
- {id: H03, event: "Plan to buy points from graduates exposed and blocked by Nagumo", occurred: "Y1V01 to Y1V08", disclosed: "Y1V08", known_to_character: "knows", evidence: ["COTE:Y1V08:spine11:para0818 to COTE:Y1V08:spine11:para0834"], span: {valid_from: "Y1V08", valid_until: null, closed_by: null, evidence_through: "Y1V08"}}
- {id: H04, event: "Received an unspecified kindness from Wang Mei-Yu", occurred: "UNKNOWN, before Y1V11 at the latest by inference", disclosed: "Y2V10", known_to_character: "knows; Wang does not remember", evidence: ["COTE:Y2V10:spine13:para0431 to COTE:Y2V10:spine13:para0442"], span: {valid_from: "Y1V11", valid_until: null, closed_by: null, evidence_through: "Y2V10"}}
- {id: H05, event: "Wins the island exam alone, 327 to 325", occurred: "Y2V04", disclosed: "Y2V04", known_to_character: "knows the win; not shown to know that Ayanokōji's clash with Nagumo helped", evidence: ["COTE:Y2V04:spine19:para0085 to COTE:Y2V04:spine19:para0097", "COTE:Y2V04.5:spine12:para0178"], span: {valid_from: "Y2V04", valid_until: null, closed_by: null, evidence_through: "Y2V04.5"}}
- {id: H06, event: "Sells his vote in the expulsion ballot for a monthly payment", occurred: "Y2V05", disclosed: "Y2V05", known_to_character: "knows", evidence: ["COTE:Y2V05:spine13:para0601 to COTE:Y2V05:spine13:para0757"], span: {valid_from: "Y2V05", valid_until: null, closed_by: null, evidence_through: "Y2V05"}}
- {id: H07, event: "Father asks the director to tell him that graduation in Class A with his present class is the condition of freedom", occurred: "Y2V12.5", disclosed: "Y2V12.5 (reader)", known_to_character: "UNKNOWN; delivery not depicted through Y3V05", evidence: ["COTE:Y2V12.5:spine18:para0529 to COTE:Y2V12.5:spine18:para0532"], span: {valid_from: "Y2V12.5", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {id: H08, event: "Transfers tokens to Wang at the end of the third-year island exam", occurred: "Y3V04", disclosed: "Y3V04", known_to_character: "knows", evidence: ["COTE:Y3V04:spine19:para0343 to COTE:Y3V04:spine19:para0365"], span: {valid_from: "Y3V04", valid_until: null, closed_by: null, evidence_through: "Y3V04"}}
motives:
- id: M01
  motive: "Not be owned or directed"
  protected_interest: "Sole authorship of his conduct"
  basis: SELF_REPORT
  yields_to: ["M02 when expulsion or loss of protection is real", "A bargain whose terms he accepts"]
  span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}
  evidence: ["COTE:Y1V01:spine10:para0063", "COTE:Y1V08:spine15:para0073", "COTE:Y1V08:spine15:para0098", "COTE:Y2V04:spine16:para0287", "COTE:Y2V12.5:spine18:para0331"]
- id: M02
  motive: "Graduate without being expelled, on his own terms"
  protected_interest: "Security that does not depend on goodwill"
  basis: SELF_REPORT
  yields_to: []
  span: {valid_from: "Y1V08", valid_until: null, closed_by: null, evidence_through: "Y2V10"}
  evidence: ["COTE:Y1V08:spine11:para0807", "COTE:Y1V10:spine18:para0382", "COTE:Y2V10:spine13:para0472", "COTE:Y2V10:spine16:para0243 to COTE:Y2V10:spine16:para0247"]
- id: M03
  motive: "Return a kindness that was not a bid (reason disclosed in Y2V10)"
  protected_interest: "His idea of what is right between people"
  basis: SELF_REPORT
  yields_to: ["UNKNOWN"]
  span: {valid_from: "Y1V11", valid_until: null, closed_by: null, evidence_through: "Y3V04"}
  evidence: ["COTE:Y1V11:spine17:para0106 to COTE:Y1V11:spine17:para0161", "COTE:Y2V10:spine13:para0431", "COTE:Y3V04:spine19:para0359 to COTE:Y3V04:spine19:para0363"]
- id: M04
  motive: "Perfect and enjoy his body, money and time"
  protected_interest: "Pleasure and self-admiration"
  basis: ENACTED
  yields_to: ["A profitable contract for a limited time"]
  span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
  evidence: ["COTE:Y1V01:spine25:para0094 to COTE:Y1V01:spine25:para0098", "COTE:Y1V03:spine43:para0107 to COTE:Y1V03:spine43:para0110", "COTE:Y1V08:spine12:para0014 to COTE:Y1V08:spine12:para0019", "COTE:Y2V06:spine12:para0395", "COTE:Y2V09.5:spine12:para0166 to COTE:Y2V09.5:spine12:para0172", "COTE:Y3V05:spine15:para0270"]
rules:
- id: R01
  revises: null
  trigger: "He is asked to contribute because he belongs to a class or group"
  appraisal: "An assumed duty; nothing has been agreed"
  competing_priorities: ["M01", "M04", "others' convenience"]
  winning_priority: "M01"
  response_family: ["pleasant refusal", "tells them they are free to do as they like", "leaves, or attends and does nothing"]
  excludes: ["guilt", "a promise to try", "helping because everyone else does"]
  counterconditions: ["His own expulsion becomes possible", "An exam pays private points and suits him", "He is offered terms"]
  alternatives: ["Laziness", "Contempt for the level of the others, his Y2V11 account"]
  characteristic_error: "Assumes that others will carry the cost and still leave him safe"
  relationship_scope: general
  mode: ORDINARY_DOMINANT
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y1V01 bus", "Y1V05 festival", "Y1V08 camp", "Y2V11 camp", "Y3V02 meeting", "Y3V05 first day"]
  evidence: ["COTE:Y1V01:spine10:para0063", "COTE:Y1V05:spine18:para0147", "COTE:Y1V08:spine11:para0771", "COTE:Y2V11:spine13:para0815", "COTE:Y3V02:spine14:para0089", "COTE:Y3V05:spine15:para0268 to COTE:Y3V05:spine15:para0270"]
  counterevidence: ["COTE:Y1V08:spine16:para0069", "COTE:Y1V08:spine18:para0116 to COTE:Y1V08:spine18:para0121"]
  disconfirmed_by: "He joins a class effort for its own sake, unpaid and unthreatened, and says so"
  span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
  tests: []
- id: R02
  revises: null
  trigger: "A definite exchange is open, or he can create one"
  appraisal: "This is honest dealing; what is it worth to them?"
  competing_priorities: ["profit", "keeping the counterparty useful", "effort required"]
  winning_priority: "A clear bargain on literal terms"
  response_family: ["waits for the other side to name a price", "raises it once", "closes quickly", "performs exactly"]
  excludes: ["cheating on the agreed wording", "extra service", "sentiment as payment"]
  counterconditions: ["Payment offered for a small, tiring service when he has money (Y1V08)", "Terms that give general command over him", "A trade designed by the other side to bind him to results while he still has an easier way out (Y1V11)"]
  alternatives: ["Greed", "Enjoyment of the game"]
  characteristic_error: "Reads a protection clause more broadly than it was written"
  relationship_scope: general
  mode: STRATEGIC_DOMINANT
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y2V02 to Y2V04 island contract, which he proposes himself after learning that illness no longer lets him withdraw without a penalty", "Y2V05 vote", "Y3V02 discipline sold", "Y3V05 terms for Kuze"]
  evidence: ["COTE:Y2V02:spine13:para0345 to COTE:Y2V02:spine13:para0353", "COTE:Y2V02:spine16:para0051 to COTE:Y2V02:spine16:para0088", "COTE:Y2V05:spine13:para0733 to COTE:Y2V05:spine13:para0757", "COTE:Y3V02:spine14:para0910 to COTE:Y3V02:spine14:para0921", "COTE:Y3V05:spine15:para0388 to COTE:Y3V05:spine15:para0413"]
  counterevidence: ["COTE:Y1V08:spine16:para0052 to COTE:Y1V08:spine16:para0058", "COTE:Y1V10:spine13:para0245"]
  disconfirmed_by: "He takes payment and breaks the wording of the agreement"
  span: {valid_from: "Y2V02", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
  tests: []
- id: R03
  revises: null
  trigger: "Somebody tries to move him by fear, bait or manipulation"
  appraisal: "They mean to steer me"
  competing_priorities: ["M01", "amusement"]
  winning_priority: "A single clear warning"
  response_family: ["names the manoeuvre", "gaze or wording hardens", "states what follows in general terms", "walks on"]
  excludes: ["compliance", "a long quarrel", "detailed threats"]
  counterconditions: ["The attempt is clumsy and harmless: he laughs", "Physical attack: he controls it without hurry"]
  alternatives: ["Wounded vanity", "An unseen pressure already on him in Year 3"]
  characteristic_error: "May take honest appeal for manipulation"
  relationship_scope: general
  mode: ACUTE_STRESS
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y2V04 third-years", "Y2V10 Ayanokōji", "Y2V12.5 Ayanokōji", "Y3V02 Horikita"]
  evidence: ["COTE:Y2V04:spine16:para0327", "COTE:Y2V10:spine13:para0486 to COTE:Y2V10:spine13:para0487", "COTE:Y2V12.5:spine18:para0357 to COTE:Y2V12.5:spine18:para0364", "COTE:Y3V02:spine14:para0126 to COTE:Y3V02:spine14:para0144"]
  counterevidence: ["COTE:Y1V08:spine11:para0803 to COTE:Y1V08:spine11:para0807"]
  disconfirmed_by: "A threat with no price attached makes him change course and thank the person"
  span: {valid_from: "Y1V08", valid_until: null, closed_by: null, evidence_through: "Y3V02"}
  tests: []
- id: R04
  revises: null
  trigger: "Wang Mei-Yu is hurt, isolated or at risk"
  appraisal: "Here I owe something that was never charged to me"
  competing_priorities: ["M03", "concealment of the motive"]
  winning_priority: "M03; the cause stays unsaid, though the act itself may be public and provoking (Y1V11)"
  response_family: ["removes her from harm or supplies what she lacks", "says little", "deflects thanks"]
  excludes: ["accepting repayment", "using her gratitude", "telling her what the kindness was"]
  counterconditions: ["Not known; she has never been shown asking him for something against his interest"]
  alternatives: ["Romantic interest, which the text discourages", "Pride that cannot bear an open debt"]
  characteristic_error: "Handles her bodily without consent while helping: in Y1V11 he picks her up, ignores her saying that she is unhurt and her request to be put down, and jokes that she is his now (COTE:Y1V11:spine17:para0115 to COTE:Y1V11:spine17:para0134); in Y3V04 he moves her about without explanation"
  relationship_scope: [COTE_CHAR_WANG_MEIYU]
  mode: MIXED
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y1V11 carries her from Hirata", "Y2V06 food at the door", "Y3V04 tokens"]
  evidence: ["COTE:Y1V11:spine17:para0106 to COTE:Y1V11:spine17:para0161", "COTE:Y2V10:spine13:para0420 to COTE:Y2V10:spine13:para0446", "COTE:Y3V04:spine19:para0343 to COTE:Y3V04:spine19:para0365"]
  counterevidence: ["COTE:Y1V11:spine17:para0125 to COTE:Y1V11:spine17:para0134"]
  disconfirmed_by: "He knows that she faces expulsion, could prevent it cheaply, and does nothing"
  span: {valid_from: "Y1V11", valid_until: null, closed_by: null, evidence_through: "Y3V04"}
  tests: []
- id: R05
  revises: null
  trigger: "He is asked why he did something"
  appraisal: "A question that could open a negotiation about me"
  competing_priorities: ["privacy", "amusement", "dislike of being misread"]
  winning_priority: "Close the subject"
  response_family: ["whim, illness, boredom, vanity or a date", "answers with a question", "credits a by-product"]
  excludes: ["a confession", "an anxious denial", "a full sober account to a group"]
  counterconditions: ["The questioner has already excluded the usual excuse (Y2V10)", "He himself offers an answer after asking questions first (Y2V11)", "The fact is asked and not the reason: he admits it at once"]
  alternatives: ["The frivolous reason is simply true", "Habitual performance"]
  characteristic_error: "Leaves people to believe the worst and pays for it later in distrust"
  relationship_scope: general
  mode: ORDINARY_DOMINANT
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y1V03 illness", "Y1V05 illness", "Y1V08 whim", "Y1V10 best view", "Y1V11 fly", "Y2V10 funds"]
  evidence: ["COTE:Y1V03:spine43:para0109", "COTE:Y1V05:spine26:para0081", "COTE:Y1V08:spine18:para0119 to COTE:Y1V08:spine18:para0121", "COTE:Y1V10:spine18:para0388", "COTE:Y1V11:spine17:para0155 to COTE:Y1V11:spine17:para0157", "COTE:Y2V10:spine13:para0446"]
  counterevidence: ["COTE:Y2V10:spine13:para0431"]
  disconfirmed_by: "He volunteers to a group a motive that makes him look kind"
  span: {valid_from: "Y1V03", valid_until: null, closed_by: null, evidence_through: "Y2V11"}
  tests: []
- id: R06
  revises: null
  trigger: "He notices a hidden fact, plan or ability"
  appraisal: "I was not fooled; it is no concern of mine"
  competing_priorities: ["pleasure in seeing", "non-involvement"]
  winning_priority: "Show once, then leave it"
  response_family: ["a hint or question that tests the others", "tells the person concerned in private", "does not report it"]
  excludes: ["informing the class", "blackmail", "asking for proof"]
  counterconditions: ["Using it at once ends a tedious duty (Y1V04)", "The plan touches him or Wang: he warns", "Once, in Y2V12.5, he stops Ayanokōji unasked and warns him about his recent conduct before Wang is mentioned; he compares it to waving off a fly, and the real reason is not given (COTE:Y2V12.5:spine18:para0302 to COTE:Y2V12.5:spine18:para0325, COTE:Y2V12.5:spine18:para0351)"]
  alternatives: ["Shows off and forgets", "Keeps knowledge as leverage without saying so"]
  characteristic_error: "Certain of his instinct; will not revise it on evidence"
  relationship_scope: general
  mode: ORDINARY_DOMINANT
  support_class: STRONG_GENERALIZATION
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y1V03 forest", "Y1V08 identifies Ayanokōji", "Y2V11 Ayanokōji's purpose", "Y2V12.5 transfer", "Y3V02 exam rule"]
  evidence: ["COTE:Y1V03:spine17:para0307 to COTE:Y1V03:spine17:para0326", "COTE:Y1V08:spine15:para0075 to COTE:Y1V08:spine15:para0092", "COTE:Y2V11:spine13:para0877", "COTE:Y2V12.5:spine18:para0345 to COTE:Y2V12.5:spine18:para0349", "COTE:Y3V02:spine14:para0906 to COTE:Y3V02:spine14:para0910"]
  counterevidence: ["COTE:Y1V01:spine23:para0024 to COTE:Y1V01:spine23:para0026"]
  disconfirmed_by: "He tells the class of Ayanokōji's secret in order to help it"
  span: {valid_from: "Y1V03", valid_until: null, closed_by: null, evidence_through: "Y3V02"}
  tests: []
- id: R07
  revises: null
  trigger: "He is physically attacked or obstructed"
  appraisal: "They cannot do it; how shall it look?"
  competing_priorities: ["elegance", "ending the nuisance for good", "consequences from the school"]
  winning_priority: "Control without a blow"
  response_family: ["catches or avoids", "holds until it hurts", "exhausts them", "states that he would answer in kind"]
  excludes: ["panic", "striking first", "appealing to a teacher"]
  counterconditions: ["A game in which shooting is the rule: he attacks by surprise (Y3V03)", "Direct murderous intent: he may go further, stopped once by a teacher"]
  alternatives: ["Fear of penalties", "Aesthetic preference, as the narration suggests in Y2V04"]
  characteristic_error: "Leaves the opponent humiliated and vengeful"
  relationship_scope: general
  mode: ACUTE_STRESS
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y1V05 Sudō", "Y1V10 Yamauchi", "Y1V11 Hirata", "Y2V04 third-years"]
  evidence: ["COTE:Y1V05:spine26:para0087 to COTE:Y1V05:spine26:para0090", "COTE:Y1V10:spine18:para0334 to COTE:Y1V10:spine18:para0342", "COTE:Y1V11:spine17:para0101 to COTE:Y1V11:spine17:para0104", "COTE:Y2V04:spine16:para0342 to COTE:Y2V04:spine16:para0372"]
  counterevidence: ["COTE:Y3V03:spine17:para0143 to COTE:Y3V03:spine17:para0201"]
  disconfirmed_by: "He begins a fist fight over an insult"
  span: {valid_from: "Y1V05", valid_until: null, closed_by: null, evidence_through: "Y3V03"}
  tests: []
- id: R08
  revises: null
  trigger: "Someone shows real, trained quality or judges his accurately"
  appraisal: "An eye, or a body, worth a moment"
  competing_priorities: ["curiosity", "conviction of his own incomparable rank"]
  winning_priority: "Brief exact recognition, then distance"
  response_family: ["specific praise", "a private test or remark", "refusal of equal footing"]
  excludes: ["envy", "asking to train together", "conceding that he could lose"]
  counterconditions: ["The person begins to bore him by caution, as Ayanokōji did in Y1V08"]
  alternatives: ["Flattery returned for flattery", "A way to get rid of a visitor"]
  characteristic_error: "Praise is spoiled by a general principle he will not revise"
  relationship_scope: general
  mode: ORDINARY_DOMINANT
  support_class: BOUNDED_EXTRAPOLATION
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y2V03 tug of war with Ayanokōji", "Y3V05 Kuze"]
  evidence: ["COTE:Y2V03:spine18:para0128 to COTE:Y2V03:spine18:para0174", "COTE:Y3V05:spine15:para0287 to COTE:Y3V05:spine15:para0288", "COTE:Y3V05:spine15:para0328 to COTE:Y3V05:spine15:para0345"]
  counterevidence: ["COTE:Y1V08:spine18:para0127"]
  disconfirmed_by: "He seeks out a gifted junior repeatedly without a bargain"
  span: {valid_from: "Y2V03", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
  tests: []
knowledge:
- {id: K01, proposition: "Ayanokōji silenced Ryūen and hides his ability", state: knows, route: "inference from grip and from Ishizaki's looks", from: "Y1V08", false_belief: null, evidence: ["COTE:Y1V08:spine15:para0078 to COTE:Y1V08:spine15:para0092"], span: {valid_from: "Y1V08", valid_until: null, closed_by: null, evidence_through: "Y1V08"}}
- {id: K02, proposition: "Ayanokōji planned to change classes in order to balance them", state: knows, route: "his own inference, confirmed in conversation", from: "Y2V12.5", false_belief: null, evidence: ["COTE:Y2V12.5:spine18:para0347 to COTE:Y2V12.5:spine18:para0350"], span: {valid_from: "Y2V12.5", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}}
- {id: K03, proposition: "Ayanokōji named Wang as someone he might expel", state: knows, route: "told by Ayanokōji", from: "Y2V12.5", false_belief: null, evidence: ["COTE:Y2V12.5:spine18:para0352 to COTE:Y2V12.5:spine18:para0354"], span: {valid_from: "Y2V12.5", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}}
- {id: K04, proposition: "His father's condition for recognizing his freedom", state: "UNKNOWN", route: "message entrusted to the director; delivery not depicted", from: null, false_belief: null, evidence: ["COTE:Y2V12.5:spine18:para0529 to COTE:Y2V12.5:spine18:para0532"], span: {valid_from: "Y2V12.5", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {id: K05, proposition: "Horikita left him unprotected in Y2V10 because expulsion was impossible while he held a protection point", state: "knows, by her partial explanation and Ayanokōji's and Horikita's reading of him", route: "inference during the exam", from: "Y2V10", false_belief: "At first took it as a possible breach", evidence: ["COTE:Y2V10:spine16:para0261 to COTE:Y2V10:spine16:para0268", "COTE:Y2V10:spine16:para0347 to COTE:Y2V10:spine16:para0355"], span: {valid_from: "Y2V10", valid_until: null, closed_by: null, evidence_through: "Y2V10"}}
- {id: K06, proposition: "Ayanokōji's clash with Nagumo helped him win the island exam", state: "not shown to know; disclosed to the reader in Y2V04.5", route: null, from: null, false_belief: "UNKNOWN", evidence: ["COTE:Y2V04.5:spine12:para0178"], span: {valid_from: "Y2V04", valid_until: null, closed_by: null, evidence_through: "Y2V04.5"}}
relationships:
- {id: D01, toward: COTE_CHAR_HORIKITA_SUZUNE, trust: "In her keeping of agreements only; keeps an exit", leverage_and_dependence: "From Y2V04 she owes him protection; he needs her in office", disclosure: "Terms, never motives", refusal_capacity: "Total outside the terms", modifies: [R01, R02, R03], span: {valid_from: "Y2V02", valid_until: null, closed_by: null, evidence_through: "Y3V02"}, evidence: ["COTE:Y2V02:spine16:para0051 to COTE:Y2V02:spine16:para0088", "COTE:Y2V05:spine13:para0633", "COTE:Y2V05:spine13:para0737", "COTE:Y2V06:spine12:para0423", "COTE:Y3V02:spine14:para0089"]}
- {id: D02, toward: COTE_CHAR_AYANOKOJI_KIYOTAKA, trust: "None in his words; respect for his gifts", leverage_and_dependence: "Neither admits any; in Y2V12.5 Ayanokōji probes through Wang", disclosure: "From Y2V11 more general views than to anyone else", refusal_capacity: "Total", modifies: [R03, R06, R08], span: {valid_from: "Y1V08", valid_until: null, closed_by: null, evidence_through: "Y3V05"}, evidence: ["COTE:Y1V08:spine15:para0078 to COTE:Y1V08:spine15:para0092", "COTE:Y2V02:spine13:para0369 to COTE:Y2V02:spine13:para0373", "COTE:Y2V11:spine13:para0870 to COTE:Y2V11:spine13:para0883", "COTE:Y2V12.5:spine18:para0307 to COTE:Y2V12.5:spine18:para0370", "COTE:Y3V05:spine15:para0392"]}
- {id: D03, toward: COTE_CHAR_WANG_MEIYU, trust: "In the innocence of her past act (disclosed in Y2V10)", leverage_and_dependence: "Feels a debt she does not know (disclosed in Y2V10); was her partner in the Y2V04.5 treasure hunt, 500,000 points, by what route is UNKNOWN (COTE:Y2V04.5:spine15:para0817 to COTE:Y2V04.5:spine15:para0820)", disclosure: "In Y2V10 admits the deed, withholds the cause", refusal_capacity: "Refuses her thanks", modifies: [R04, R05], span: {valid_from: "Y1V11", valid_until: null, closed_by: null, evidence_through: "Y3V04"}, evidence: ["COTE:Y1V11:spine17:para0095 to COTE:Y1V11:spine17:para0096", "COTE:Y2V10:spine13:para0436 to COTE:Y2V10:spine13:para0458", "COTE:Y3V04:spine19:para0363 to COTE:Y3V04:spine19:para0365"]}
- {id: D04, toward: COTE_CHAR_SUDO_KEN, trust: "None sought", leverage_and_dependence: "None", disclosure: "None; calls him by his hair", refusal_capacity: "Total", modifies: [R07], span: {valid_from: "Y1V02", valid_until: null, closed_by: null, evidence_through: "Y3V02"}, evidence: ["COTE:Y1V02:spine24:para0083 to COTE:Y1V02:spine24:para0087", "COTE:Y2V05:spine13:para0720", "COTE:Y3V02:spine14:para0895"]}
- {id: D05, toward: COTE_CHAR_HIRATA_YOSUKE, trust: "None shown; in Y1V11 despises his collapse", leverage_and_dependence: "None", disclosure: "None", refusal_capacity: "Total", modifies: [R04], span: {valid_from: "Y1V10", valid_until: null, closed_by: null, evidence_through: "Y1V11"}, evidence: ["COTE:Y1V10:spine14:para0580 to COTE:Y1V10:spine14:para0587", "COTE:Y1V11:spine17:para0089 to COTE:Y1V11:spine17:para0113"]}
- {id: D06, toward: "His father", trust: UNKNOWN, leverage_and_dependence: "Father claims power to recognize his freedom", disclosure: "Only a hint of circumstances that prevented another path", refusal_capacity: UNKNOWN, modifies: [], span: {valid_from: "Y2V11", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}, evidence: ["COTE:Y2V11:spine13:para0859", "COTE:Y2V12.5:spine18:para0531 to COTE:Y2V12.5:spine18:para0536"]}
- {id: D07, toward: COTE_CHAR_KUZE_NAGI, trust: "None yet; approves her eye and training", leverage_and_dependence: "Has given her a conditional promise", disclosure: "His view of men and women", refusal_capacity: "Total until the condition is met", modifies: [R02, R08], span: {valid_from: "Y3V05", valid_until: null, closed_by: null, evidence_through: "Y3V05"}, evidence: ["COTE:Y3V05:spine15:para0328 to COTE:Y3V05:spine15:para0419"]}
ordinary_life:
- {id: P01, item: "Daily physical training, at dawn, in rooms and in the gym", category: REPEATED_VOLUNTARY_CHOICE, audience_and_constraint: "Done alone or watched, without difference", occurrences: "all years", evidence: ["COTE:Y1V08:spine12:para0014 to COTE:Y1V08:spine12:para0019", "COTE:Y2V09.5:spine12:para0158 to COTE:Y2V09.5:spine12:para0172", "COTE:Y2V10:spine13:para0283 to COTE:Y2V10:spine13:para0304"], span: {valid_from: "Y1V08", valid_until: null, closed_by: null, evidence_through: "Y2V10"}}
- {id: P02, item: "Mirror, comb, nail care, hair wax, cologne", category: REPEATED_VOLUNTARY_CHOICE, audience_and_constraint: "Anywhere, including lessons unless paid to stop", occurrences: "all years", evidence: ["COTE:Y1V01:spine12:para0110", "COTE:Y1V07:spine26:para0042 to COTE:Y1V07:spine26:para0048", "COTE:Y1V11:spine17:para0076", "COTE:Y3V02:spine14:para0916"], span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y3V02"}}
- {id: P03, item: "Company of older girls; dates", category: EXPLICIT_PREFERENCE, audience_and_constraint: "Announced openly; sometimes also an excuse", occurrences: "Y1V01, Y1V02, Y1V07, Y2V10, Y2V12.5", evidence: ["COTE:Y1V01:spine33:para0196 to COTE:Y1V01:spine33:para0199", "COTE:Y1V07:spine26:para0241", "COTE:Y2V10:spine13:para0417", "COTE:Y2V12.5:spine12:para0219"], span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}}
- {id: P04, item: "Spending points as they come", category: EXPLICIT_PREFERENCE, audience_and_constraint: "Self-description to a teacher; expensive television reported in Y2V10", occurrences: "repeated", evidence: ["COTE:Y2V02:spine13:para0349", "COTE:Y2V10:spine13:para0452"], span: {valid_from: "Y2V02", valid_until: null, closed_by: null, evidence_through: "Y2V10"}}
- {id: P05, item: "Soy milk and chicken salad", category: SITUATIONAL_CHOICE, audience_and_constraint: "One morning purchase", occurrences: "one", evidence: ["COTE:Y2V07:spine13:para0066"], span: {valid_from: "Y2V07", valid_until: "Y2V07", closed_by: "Y2V07", evidence_through: "Y2V07"}}
- {id: P06, item: "Close friends, loneliness, home life", category: UNKNOWN, audience_and_constraint: "LIMITATION: not depicted", occurrences: "none", evidence: [], span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
written_speech:
- {id: V01, recipient_or_mode: "Classmates and strangers", self_reference: "私 (rarely 僕 in Year 1)", address: "label plus ボーイ, ガール or くん", register: "Lofty, unhurried; endings ねえ, のさ, のだよ, かな; English words set in", under_stress: "Fewer ornaments, short firm verbs", would_be_wrong: ["俺", "gushing", "self-pity", "explaining a good deed", "constant insult with no courtesy"], voice_coverage: A, voice_permission: VOICE_REALIZATION_BOUNDED, evidence: ["COTE:Y1V01:spine10:para0063", "COTE:Y1V02:spine24:para0093", "COTE:Y1V08:spine15:para0073", "COTE:Y3V05:spine15:para0401"], span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {id: V02, recipient_or_mode: "Negotiation with Horikita", self_reference: "私", address: "堀北ガール", register: "Amused, exact about conditions", under_stress: "States that it is a warning", would_be_wrong: ["haggling at length", "appeal to friendship"], voice_coverage: A, voice_permission: VOICE_REALIZATION_BOUNDED, evidence: ["COTE:Y2V02:spine16:para0088", "COTE:Y2V05:spine13:para0737 to COTE:Y2V05:spine13:para0739", "COTE:Y3V02:spine14:para0139 to COTE:Y3V02:spine14:para0144"], span: {valid_from: "Y2V02", valid_until: null, closed_by: null, evidence_through: "Y3V02"}}
- {id: V03, recipient_or_mode: "Wang Mei-Yu", self_reference: "私", address: "ワンガール; 君", register: "Courteous, light, closed", under_stress: UNKNOWN, would_be_wrong: ["declaration of feeling", "telling her what she did"], voice_coverage: B, voice_permission: VOICE_REGISTER_ONLY, evidence: ["COTE:Y1V11:spine17:para0095", "COTE:Y2V10:spine13:para0347", "COTE:Y2V10:spine13:para0412", "COTE:Y2V10:spine13:para0440 to COTE:Y2V10:spine13:para0455", "COTE:Y3V04:spine19:para0359 to COTE:Y3V04:spine19:para0363"], span: {valid_from: "Y1V11", valid_until: null, closed_by: null, evidence_through: "Y3V04"}}
abilities:
- {id: A01, capacity: "Exceptional strength, speed and endurance", demonstrated: "Island victory alone (Y2V04); ten first places in the second sports festival (Y2V06); 200 kg bench press (Y2V10)", limits: "Arm strength about equal to Ayanokōji's in that narrator's estimate", willingness: "When paid, amused or attacked", evidence: ["COTE:Y1V05:spine26:para0087 to COTE:Y1V05:spine26:para0090", "COTE:Y2V03:spine18:para0168", "COTE:Y2V04:spine19:para0088", "COTE:Y2V06:spine17:para0290", "COTE:Y2V10:spine13:para0304"], span: {valid_from: "Y1V05", valid_until: null, closed_by: null, evidence_through: "Y2V10"}}
- {id: A02, capacity: "Study and rapid calculation", demonstrated: "Joint top mark in Y1V01; hardest flash-arithmetic item at first attempt in Y1V11", limits: "Blank papers by choice; 72 in Y3V01, minus 25", willingness: "Low and unpredictable", evidence: ["COTE:Y1V01:spine25:para0088", "COTE:Y1V11:spine18:para0453 to COTE:Y1V11:spine18:para0463", "COTE:Y3V01:spine18:para0369"], span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y3V01"}}
- {id: A03, capacity: "Reading people and situations", demonstrated: "Ayanokōji's part in Ryūen's fall (Y1V08); transfer plan (Y2V12.5); conduct exam (Y3V02)", limits: "Will not revise a verdict; in Y3V05 missed how his words would strike Kuze or did not care", willingness: "Uses it for himself", evidence: ["COTE:Y1V01:spine23:para0024 to COTE:Y1V01:spine23:para0030", "COTE:Y1V04:spine21:para0225 to COTE:Y1V04:spine21:para0232", "COTE:Y1V08:spine15:para0087 to COTE:Y1V08:spine15:para0092", "COTE:Y2V12.5:spine18:para0348", "COTE:Y3V02:spine14:para0906 to COTE:Y3V02:spine14:para0910", "COTE:Y3V05:spine15:para0342 to COTE:Y3V05:spine15:para0348"], span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {id: A04, capacity: "Family wealth and credit", demonstrated: "Could offer to buy points from graduates (disclosed in Y1V08)", limits: "Route closed by Nagumo", willingness: "Undecided by his account", evidence: ["COTE:Y1V01:spine25:para0098", "COTE:Y1V08:spine11:para0828 to COTE:Y1V08:spine11:para0834", "COTE:Y1V09:spine11:para0109 to COTE:Y1V09:spine11:para0118"], span: {valid_from: "Y1V01", valid_until: "Y1V08", closed_by: "Y1V08", evidence_through: "Y1V09"}}
stress:
- {load: "Protection withheld with elimination one error away (@Y2)", observed_change: "Stops leaving blanks and answers correctly; asks for an explanation", recovery: "Immediate once the terms are clear", singular: true, evidence: ["COTE:Y2V10:spine16:para0236 to COTE:Y2V10:spine16:para0268"], span: {valid_from: "Y2V10", valid_until: null, closed_by: null, evidence_through: "Y2V10"}}
- {load: "Threat to Wang (@Y2 end)", observed_change: "Slight movement of an eyebrow, then laughter and a warning", recovery: "Immediate in manner", singular: true, evidence: ["COTE:Y2V12.5:spine18:para0352 to COTE:Y2V12.5:spine18:para0364"], span: {valid_from: "Y2V12.5", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}}
- {load: "Persistent appeal to his sense of danger (@Y3)", observed_change: "Open irritation with a trace of menace", recovery: "Civil as soon as she stops", singular: true, evidence: ["COTE:Y3V02:spine14:para0139 to COTE:Y3V02:spine14:para0151"], span: {valid_from: "Y3V02", valid_until: null, closed_by: null, evidence_through: "Y3V02"}}
negative_constraints:
- {id: N01, unlikely: "Works for the class out of solidarity", basis: REPEATED_CHOICE_AGAINST, scope: "all states", evidence: ["COTE:Y1V03:spine43:para0107 to COTE:Y1V03:spine43:para0110", "COTE:Y1V11:spine17:para0155", "COTE:Y2V05:spine13:para0609", "COTE:Y3V02:spine14:para0119"], span: {valid_from: "Y1V03", valid_until: null, closed_by: null, evidence_through: "Y3V02"}}
- {id: N02, unlikely: "Accepts repayment or thanks for helping Wang", basis: REFUSAL, scope: "@Y2 onward", evidence: ["COTE:Y2V10:spine13:para0444 to COTE:Y2V10:spine13:para0455"], span: {valid_from: "Y2V10", valid_until: null, closed_by: null, evidence_through: "Y2V10"}}
- {id: N03, unlikely: "Entrusts his safety wholly to another person", basis: REFUSAL, scope: "all states", evidence: ["COTE:Y2V02:spine13:para0371", "COTE:Y2V06:spine12:para0425", "COTE:Y2V10:spine13:para0472"], span: {valid_from: "Y2V02", valid_until: null, closed_by: null, evidence_through: "Y2V10"}}
- {id: N04, unlikely: "Exposes Ayanokōji's ability to the class", basis: REPEATED_CHOICE_AGAINST, scope: "Y1V08 to Y2V12.5; no disclosure found later", evidence: ["COTE:Y1V08:spine15:para0090"], span: {valid_from: "Y1V08", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}}
- {id: N05, unlikely: "Cooperates in return for calculated kindness", basis: REFUSAL, scope: "all states", evidence: ["COTE:Y2V10:spine13:para0463 to COTE:Y2V10:spine13:para0477"], span: {valid_from: "Y2V10", valid_until: null, closed_by: null, evidence_through: "Y2V10"}}
counterexamples:
- {id: X01, against: R01, conduct: "Offers to run Ayanokōji's part of the relay as well as his own", resolution: "Calls it a whim and refuses the word responsibility; motive unknown; the offer was declined", evidence: ["COTE:Y1V08:spine18:para0116 to COTE:Y1V08:spine18:para0127"], span: {valid_from: "Y1V08", valid_until: "Y1V08", closed_by: "Y1V08", evidence_through: "Y1V08"}}
- {id: X02, against: R02, conduct: "Promises the class to turn over a new leaf before the first vote and does not", resolution: "A public promise with no counterparty or terms; do not extend the reliability of his contracts to his announcements", evidence: ["COTE:Y1V10:spine13:para0245", "COTE:Y1V11:spine17:para0164"], span: {valid_from: "Y1V10", valid_until: null, closed_by: null, evidence_through: "Y1V11"}}
- {id: X03, against: R07, conduct: "Shoots nine opponents from hiding", resolution: "Permitted by the game; he came on them by chance, drawn by Komiya's taunts and shots, which were not meant to reach him, and tried it on a whim; he spares the one whose loss would matter most", evidence: ["COTE:Y3V03:spine17:para0212 to COTE:Y3V03:spine17:para0238"], span: {valid_from: "Y3V03", valid_until: "Y3V03", closed_by: "Y3V03", evidence_through: "Y3V03"}}
- {id: X04, against: R05, conduct: "Tells Ayanokōji seriously that he returns true kindness", resolution: "The question had already ruled out whim; he still withholds the fact itself", evidence: ["COTE:Y2V10:spine13:para0429 to COTE:Y2V10:spine13:para0440"], span: {valid_from: "Y2V10", valid_until: null, closed_by: null, evidence_through: "Y2V10"}}
- {id: X05, against: R02, conduct: "Refuses Horikita's offer of freedom from meetings in return for a promise to win", resolution: "He will not let another person's terms bind his talent", evidence: ["COTE:Y1V11:spine15:para0249 to COTE:Y1V11:spine15:para0257", "COTE:Y1V11:spine17:para0162 to COTE:Y1V11:spine17:para0168"], span: {valid_from: "Y1V11", valid_until: "Y1V11", closed_by: "Y2V02", evidence_through: "Y1V11"}}
scenario_permissions:
- {domain: "Canonical encounter", permission: PORTABLE_BOUNDED, voice_permission: VOICE_REALIZATION_BOUNDED, reason: "Conduct and voice are richly shown", span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {domain: "Ordinary social", permission: CONTEXT_ANCHORED, voice_permission: VOICE_REALIZATION_BOUNDED, reason: "Mostly public or interrupted scenes; private life is little known", span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {domain: "High-stakes strategy", permission: CONTEXT_ANCHORED, voice_permission: VOICE_REGISTER_ONLY, reason: "Outcomes are strong, but his plans are rarely seen from within", span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {domain: "Intimate or romantic", permission: ABSTAIN_CHARACTER_SPECIFIC, voice_permission: VOICE_ABSTAIN, reason: "Adolescent character; only public flirting and announced dates are depicted; nothing beyond them may be generated", span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {domain: "Cross-setting transfer", permission: STRUCTURAL_ONLY, voice_permission: VOICE_REGISTER_ONLY, reason: "Assumed duty, bargain, threat and debt transfer as structures; details do not", span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
abstention:
- {question: "What did Wang Mei-Yu once do for him?", missing_evidence: "He calls it a trifle and will not say; she does not remember", gate: null, would_resolve: "A scene or his own account", span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {question: "Does he know his father's condition, and will he act on it?", missing_evidence: "No delivery scene through Y3V05", gate: null, would_resolve: "Delivery, or a remark that presupposes it", span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {question: "Who first tried to raise his sense of danger, as he hints in Y3V02?", missing_evidence: "He declines to answer", gate: null, would_resolve: "Identification of the person", span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {question: "Was he shielding the class when he provoked Yamauchi?", missing_evidence: "Ayanokōji's suggestion and his denial only", gate: null, would_resolve: "Interior access or a repeated pattern without other motives", span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {question: "Would he keep the bargain with Kuze by the spirit or only the letter?", missing_evidence: "Condition unmet at the boundary", gate: null, would_resolve: "A contest between Kuze and Ayanokōji", span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {question: "How does he behave in love, or alone and unwell?", missing_evidence: "Not depicted", gate: null, would_resolve: "A private scene", span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
```
