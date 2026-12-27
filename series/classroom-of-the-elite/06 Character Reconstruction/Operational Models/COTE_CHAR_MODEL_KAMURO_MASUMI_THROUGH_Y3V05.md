---
title: "Kamuro Masumi: reconstruction model through Year 3 Volume 5"
series: "Classroom of the Elite / ようこそ実力至上主義の教室へ"
artifact_type: character_reconstruction_model
status: active_provisional
authority_state: accepted_at_boundary_Y3V05
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
character_id: COTE_CHAR_KAMURO_MASUMI
source_boundary: Y3V05
model_version: '1.0'
basis_commit: 7e748fb0688baec7d2b4a1b2f84ee46babbae1cb
calibration: NOT_CALIBRATED_BEYOND_Y2SL
validation_status: "Reviewed against the source by a non-author; sealed probe results and limits in COTE_CHARACTER_VALIDATION_RECORD.md"
do_not_use_as_literary_evidence: true
created_at: '2026-12-22'
---

# Kamuro Masumi: reconstruction model

Kamuro Masumi was the aide of Sakayanagi Arisu, leader of the class that began as Class A, until a lottery expelled her in Year 2 Volume 10. That is the last time she is seen. There is no `@Y3V04` or `@Y3V05` state. The record is narrow: a few conversations, one first-person flashback and one decisive day. The rules below cover how she takes orders, threats, thanks and unfair advantages. They do not reach her family, her talents, or her life after school.

```yaml
identity:
  character_id: COTE_CHAR_KAMURO_MASUMI
  names: {ja: "神室真澄", romanized: "Kamuro Masumi", aliases: ["神室", "真澄さん", "真澄ちゃん", "神室ちゃん"]}
  registry_entity_id: null
  monograph: "../../05 Character Monographs/COTE_CHAR_MONOGRAPH_KAMURO_MASUMI_THROUGH_Y3V05.md"
source_boundary:
  admitted_through: Y3V05
  excluded: ["Y1FF and Y2SL guidebooks: not in the text set", "illustrations: not inspected for this model"]
  inspection_lanes: [TEXT]
  interior_access: "Own narration: Y1V09 spine14 flashback. Close third person: short passages in Y1V10, Y2V01, Y2V09.5 spine14. Otherwise outside only, mostly by Ayanokoji Kiyotaka."
  analyst_exposure: "Y3V05 (retrospective consistency only)"
envelope:
  behavioral_breadth: narrow_diagnostic
  temporal_continuity: robust
  relationship_coverage: specific_deep
  motive_access: direct
  ordinary_life: trace
  stress: present
  written_voice: unprofiled
  negative_constraints: strong
states:
- id: S-Y1
  selector: "@Y1"
  polity: "POLITY-SAKAYANAGI-ORIGIN (Class A)"
  role: "Sakayanagi's unwilling assistant: tailing, errands, escort, messenger"
  self_conception: "Habitual thief, indifferent to classmates, much the same bloodless sort as Sakayanagi"
  dominant_tensions: ["leverage against her unconcern about punishment", "professed dislike against practical care"]
  changes_from_prior: []
  span: {valid_from: Y1V01, valid_until: Y1V11.5, closed_by: "Y1V11.5: Y2 state", evidence_through: Y1V10}
  evidence: ["COTE:Y1V07:spine12:para0341–0367", "COTE:Y1V09:spine14:para0167–0263", "COTE:Y1V10:spine17:para0390–0395"]
- id: S-Y2
  selector: "@Y2"
  polity: "POLITY-SAKAYANAGI-ORIGIN (Class A)"
  role: "Close aide who may argue; expelled in Y2V10"
  self_conception: "Does not like Sakayanagi; does the minimum for the class; ready to leave at any time"
  dominant_tensions: ["denied loyalty against unasked-for protectiveness", "readiness to leave against anger at the traitor"]
  changes_from_prior:
  - {what: "Tells Ayanokoji that she watches him for the class's sake and because he affects Sakayanagi; not ordered by Sakayanagi, but agreed beforehand with Hashimoto, so the motive is mixed", change_cause: RELATIONSHIP, evidence: ["COTE:Y2V09.5:spine14:para0463–0494", "COTE:Y2V09.5:spine17:para0140–0153"]}
  - {what: "Leverage is no longer given as her reason", change_cause: CONTEXT, evidence: ["COTE:Y2V09.5:spine14:para0401–0403"]}
  - {what: "Unconcern about expulsion", change_cause: REVEALED_NOT_NEW, evidence: ["COTE:Y1V09:spine14:para0221–0226", "COTE:Y2V10:spine18:para0043"]}
  span: {valid_from: Y2V01, valid_until: Y2V10, closed_by: "Y2V10: Expulsion", evidence_through: Y2V10}
  evidence: ["COTE:Y2V09.5:spine14:para0401–0403", "COTE:Y2V09.5:spine14:para0468–0480", "COTE:Y2V10:spine17:para0126–0176", "COTE:Y2V10:spine18:para0017–0086"]
history:
- {id: H01, event: "Repeated shoplifting before and at the start of school", occurred: "Before entry and during the first week", disclosed: Y1V09, known_to_character: "Her own acts", evidence: ["COTE:Y1V09:spine14:para0206–0218", "COTE:Y1V09:spine14:para0243"], span: {valid_from: "before Y1V01", valid_until: Y1V01, closed_by: "Y1V01: No later theft shown", evidence_through: Y1V09}}
- {id: H02, event: "Caught by Sakayanagi; offers to report herself; is enlisted", occurred: "One week after entrance", disclosed: Y1V09, known_to_character: "From the event", evidence: ["COTE:Y1V09:spine14:para0167–0239"], span: {valid_from: Y1V01, valid_until: null, closed_by: null, evidence_through: Y1V09}}
- {id: H03, event: "Bargains with Ayanokoji after he catches her tailing him", occurred: Y1V07, disclosed: Y1V07, known_to_character: "From the event", evidence: ["COTE:Y1V07:spine12:para0316–0370"], span: {valid_from: Y1V07, valid_until: null, closed_by: null, evidence_through: Y1V07}}
- {id: H04, event: "Carries Ichinose's secret and a months-old can to Ayanokoji as part of Sakayanagi's plan", occurred: Y1V09, disclosed: "Y1V09, later chapter", known_to_character: "Inferred: she must have known that the can was not fresh; how much of the plan she knew is not stated", evidence: ["COTE:Y1V09:spine14:para0241–0317", "COTE:Y1V09:spine16:para1073–1090"], span: {valid_from: Y1V09, valid_until: null, closed_by: null, evidence_through: Y1V09}}
- {id: H05, event: "Eliminated in the first half of the special exam; when the class comes last, is one of the five eliminated pupils who must draw lots; refuses the escape offered to her, draws the losing slip, leaves", occurred: Y2V10, disclosed: Y2V10, known_to_character: "From the event", evidence: ["COTE:Y2V10:spine16:para0286", "COTE:Y2V10:spine17:para0103–0109", "COTE:Y2V10:spine17:para0126–0176", "COTE:Y2V10:spine18:para0017–0086"], span: {valid_from: Y2V10, valid_until: null, closed_by: null, evidence_through: Y2V10}}
motives:
- id: M01
  motive: "Owe nothing and be owned by nobody"
  protected_interest: "Her own say over what she gives"
  basis: ENACTED
  yields_to: ["Routine work for Sakayanagi, under protest"]
  span: {valid_from: Y1V01, valid_until: null, closed_by: null, evidence_through: Y2V10}
  evidence: ["COTE:Y1V09:spine14:para0225–0233", "COTE:Y2V09.5:spine14:para0401–0403", "COTE:Y2V10:spine17:para0147–0151"]
- id: M02
  motive: "Not to be bored or left empty"
  protected_interest: "Something to fill what stealing filled"
  basis: ATTRIBUTED_BY_OTHER
  yields_to: [UNKNOWN]
  span: {valid_from: Y1V01, valid_until: null, closed_by: null, evidence_through: Y1V09}
  evidence: ["COTE:Y1V09:spine14:para0218", "COTE:Y1V09:spine14:para0238", "COTE:Y1V09:spine14:para0246–0248"]
- id: M03
  motive: "Keep Sakayanagi, and through her the class, from harm"
  protected_interest: "A bond that she denies and a class to which she admits a minimal duty"
  basis: ENACTED
  yields_to: [M01]
  span: {valid_from: Y1V07.5, valid_until: Y2V10, closed_by: "Y2V10: Expulsion", evidence_through: Y2V10}
  evidence: ["COTE:Y1V07.5:spine12:para0113–0116", "COTE:Y2V06:spine15:para0362", "COTE:Y2V09.5:spine17:para0146–0152", "COTE:Y2V10:spine18:para0055–0057", "COTE:Y2V10:spine18:para0077"]
rules:
- id: R01
  revises: null
  trigger: "Someone threatens to expose her or to report her"
  appraisal: "The worst has been priced in; the threat gives the other person less than they think"
  competing_priorities: ["avoiding trouble", "not being owned"]
  winning_priority: "Not being owned, unless a fair trade is offered"
  response_family: ["tells them to go ahead", "reaches to report herself", "finds a counter-threat", "accepts an equal exchange and keeps it"]
  excludes: ["pleading", "tearful explanation", "offering more than was asked"]
  counterconditions: ["exposure would reach Sakayanagi's judgment of her work: she hesitates first", "the terms include something to do"]
  alternatives: ["Bravado: she trusts that nobody will act", "Low self-regard and not independence"]
  characteristic_error: "Gives away that a hold on her exists while denying it"
  relationship_scope: general
  mode: ACUTE_STRESS
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["First week, told in Y1V09", "Y1V07 mall"]
  evidence: ["COTE:Y1V09:spine14:para0202–0226", "COTE:Y1V07:spine12:para0334–0368"]
  counterevidence: ["COTE:Y1V07:spine12:para0336–0339"]
  disconfirmed_by: "She begs, or pays without a trade, to avoid punishment"
  span: {valid_from: Y1V01, valid_until: null, closed_by: null, evidence_through: Y1V09}
  tests: []
- id: R02
  revises: null
  trigger: "Sakayanagi gives an order or states a plan that seems to have no benefit"
  appraisal: "This is one of her games, and somebody should say so"
  competing_priorities: ["saying what she thinks", "getting it over with"]
  winning_priority: "Says it, usually briefly but at length when the class could lose, then does it"
  response_family: ["short objection", "a question about gain or odds", "sigh", "compliance with visible reluctance"]
  excludes: ["flattery", "silent resentment that turns to sabotage", "acting on a rival plan of her own"]
  counterconditions: ["judgment seems pointless or presumptuous: she breaks off", "the matter is private: she withholds and does not object"]
  alternatives: ["Mere sulking under coercion", "A device that lets the author explain plans"]
  characteristic_error: "Stops one question short of what she needs to know"
  relationship_scope: [COTE_CHAR_SAKAYANAGI_ARISU]
  mode: ORDINARY_DOMINANT
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y1V10 body check", "Y2V01 recruitment", "Y2V06 sports festival", "Y2V10 tea and lunch"]
  evidence: ["COTE:Y1V10:spine17:para0521–0525", "COTE:Y2V01:spine14:para0623–0679", "COTE:Y2V06:spine15:para0354–0365", "COTE:Y2V10:spine15:para0072", "COTE:Y2V10:spine16:para0544", "COTE:Y2V10:spine16:para0578–0580"]
  counterevidence: ["COTE:Y1V10:spine17:para0390–0395"]
  disconfirmed_by: "She praises a plan warmly, or drops an order in secret"
  span: {valid_from: Y1V10, valid_until: Y2V10, closed_by: "Y2V10: Expulsion", evidence_through: Y2V10}
  tests: []
- id: R03
  revises: null
  trigger: "Safety is offered to her openly at the expense of someone weaker"
  appraisal: "This is a favour in disguise, and the other girl cannot even defend herself"
  competing_priorities: ["staying in school", "not profiting this way"]
  winning_priority: "Not profiting"
  response_family: ["names the favour", "proposes equal terms", "moves the frightened person along by force", "calls it a whim"]
  excludes: ["standing still and letting the ruling work", "a speech about justice", "resentment of the one who is spared"]
  counterconditions: ["the harm to another does not benefit her: in Y1 she stands by", "the weaker party has wronged her or the class (conjecture; no scene tests it)"]
  alternatives: ["Impatience and indifference to the result", "Refusal of Sakayanagi's favour in particular, with Yamamura incidental"]
  characteristic_error: "Values her own place so little that generosity and carelessness look alike"
  relationship_scope: general
  mode: ACUTE_STRESS
  support_class: BOUNDED_EXTRAPOLATION
  maturity: OBSERVED
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y2V10 lottery"]
  evidence: ["COTE:Y2V10:spine17:para0141–0171"]
  counterevidence: ["COTE:Y1V09:spine16:para0951–0952", "COTE:Y2V10:spine17:para0129"]
  disconfirmed_by: "Source showing that she knew which slip was safe, or that she meant only to spite Sakayanagi"
  span: {valid_from: Y2V10, valid_until: null, closed_by: null, evidence_through: Y2V10}
  tests: []
- id: R04
  revises: null
  trigger: "Sakayanagi is in bodily difficulty or has gone off alone"
  appraisal: "She is overdoing it again, and nobody else is here"
  competing_priorities: ["irritation", "care"]
  winning_priority: "Care, in the form of irritation"
  response_family: ["scolds", "comes back", "lifts her and returns the cane", "asks if she is sure"]
  excludes: ["tender words", "walking on when she falls", "making the disability a joke for others"]
  counterconditions: ["no danger is present: she keeps her own pace and does not wait"]
  alternatives: ["Habit of a job"]
  characteristic_error: "Leaves the other person to guess that it is concern"
  relationship_scope: [COTE_CHAR_SAKAYANAGI_ARISU]
  mode: ORDINARY_DOMINANT
  support_class: STRONG_GENERALIZATION
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y1V07.5 meeting place", "Y2V06 question before the sports festival", "Y2V10 corridor"]
  evidence: ["COTE:Y1V07.5:spine12:para0113–0116", "COTE:Y2V06:spine15:para0362", "COTE:Y2V10:spine18:para0053–0063"]
  counterevidence: ["COTE:Y1V09:spine14:para0183", "COTE:Y2V10:spine18:para0085"]
  disconfirmed_by: "She sees Sakayanagi fall and does not turn back"
  span: {valid_from: Y1V07.5, valid_until: Y2V10, closed_by: "Y2V10: Expulsion", evidence_through: Y2V10}
  tests: []
- id: R05
  revises: null
  trigger: "She is thanked, apologised to, pitied, or asked how she feels"
  appraisal: "Embarrassing and of no use"
  competing_priorities: ["honesty", "privacy"]
  winning_priority: "Privacy, with a scrap of honesty if pressed"
  response_family: ["cuts it off", "denies a motive", "turns to a practical matter", "gives one plain sentence after a second request"]
  excludes: ["shared tears", "a list of grievances", "graceful acceptance"]
  counterconditions: ["she is asked twice and seriously: she makes a concrete demand instead"]
  alternatives: ["Nothing lies underneath and she means what she says"]
  characteristic_error: "Lets the other person leave without knowing that they mattered"
  relationship_scope: general
  mode: MIXED
  support_class: BOUNDED_EXTRAPOLATION
  maturity: OBSERVED
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y2V10 lottery reply", "Y2V10 apology outside the staff room (same day)"]
  evidence: ["COTE:Y2V10:spine17:para0155–0156", "COTE:Y2V10:spine18:para0040–0043", "COTE:Y2V10:spine18:para0048–0049", "COTE:Y2V10:spine18:para0065–0077"]
  counterevidence: ["COTE:Y1V09:spine14:para0241–0259"]
  disconfirmed_by: "She accepts an apology warmly or volunteers hurt"
  span: {valid_from: Y2V10, valid_until: null, closed_by: null, evidence_through: Y2V10}
  tests: []
- id: R06
  revises: null
  trigger: "Hashimoto or another peer presses familiarity, gossip or a scheme on her"
  appraisal: "A nuisance, possibly useful, never to be trusted"
  competing_priorities: ["getting away", "learning what matters to the class"]
  winning_priority: "Information on her own terms"
  response_family: ["refuses the nickname", "sets conditions", "goes alone", "a kick or a glare", "leaves"]
  excludes: ["backing the offers he makes on his own account", "flirting back", "pressing him on where he got his information (she asks once, then lets it drop)"]
  counterconditions: ["company is unavoidable: she vetoes until something harmless remains", "he turns up against her condition of going alone: she is angry, stays after a whispered word, and leaves only when he goes too far"]
  alternatives: ["She is fonder of the group than she shows"]
  characteristic_error: "Knows that he is under suspicion and has reported on him, yet treats his scheming as tiresome more than dangerous"
  relationship_scope: [COTE_CHAR_HASHIMOTO_MASAYOSHI, COTE_CHAR_KITO_HAYATO]
  mode: ORDINARY_DOMINANT
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y2V03 island", "Y2V09.5 December talk", "Y2V09.5 New Year outing", "Y2V10 tea"]
  evidence: ["COTE:Y2V03:spine16:para0374–0376", "COTE:Y2V09.5:spine14:para0325–0334", "COTE:Y2V09.5:spine14:para0426", "COTE:Y2V09.5:spine14:para0468–0490", "COTE:Y2V09.5:spine17:para0217–0272", "COTE:Y2V09.5:spine17:para0303–0309", "COTE:Y2V09.5:spine17:para0381–0395", "COTE:Y2V10:spine15:para0053–0058"]
  counterevidence: ["COTE:Y2V09.5:spine17:para0236–0237"]
  disconfirmed_by: "She lets him direct her, or joins a plan of his that would harm the class"
  span: {valid_from: Y2V03, valid_until: Y2V10, closed_by: "Y2V10: Expulsion", evidence_through: Y2V10}
  tests: []
knowledge:
- {id: K01, proposition: "Sakayanagi has a special interest in Ayanokoji", state: knows, route: "Was the only one ordered to watch him early in Y1", from: Y1V07, false_belief: false, evidence: ["COTE:Y1V07:spine12:para0353–0355", "COTE:Y1V10:spine14:para0400–0401", "COTE:Y2V09.5:spine14:para0451–0456"], span: {valid_from: Y1V07, valid_until: null, closed_by: null, evidence_through: Y2V09.5}}
- {id: K02, proposition: "Sakayanagi knew of Ayanokoji before school (told in Y1V10); that she already knew his ability is only suspected (Y2V09.5)", state: knows, route: "Told by Sakayanagi in Ayanokoji's presence; later her own reflection on the early order", from: Y1V10, false_belief: false, evidence: ["COTE:Y1V10:spine14:para0384–0391", "COTE:Y2V09.5:spine14:para0450–0456"], span: {valid_from: Y1V10, valid_until: null, closed_by: null, evidence_through: Y2V09.5}}
- {id: K03, proposition: "Yamamura works secretly for Sakayanagi", state: suspects, route: "Ryuen's taunt at lunch; Sakayanagi waves the question off", from: Y2V10, false_belief: false, evidence: ["COTE:Y2V10:spine16:para0642–0660"], span: {valid_from: Y2V10, valid_until: null, closed_by: null, evidence_through: Y2V10}}
- {id: K04, proposition: "Hashimoto was the traitor", state: UNKNOWN, route: "She speaks only of whoever betrayed the class", from: UNKNOWN, false_belief: false, evidence: ["COTE:Y2V10:spine18:para0077"], span: {valid_from: Y2V10, valid_until: null, closed_by: null, evidence_through: Y2V10}}
- {id: K05, proposition: "Sakayanagi has called her a friend and grieved for her", state: UNKNOWN, route: "Said to Ayanokoji after Kamuro had gone", from: UNKNOWN, false_belief: false, evidence: ["COTE:Y2V10:spine18:para0154–0165", "COTE:Y2V12.5:spine13:para0213"], span: {valid_from: Y2V10, valid_until: null, closed_by: null, evidence_through: Y2V12.5}}
relationships:
- {id: D01, toward: COTE_CHAR_SAKAYANAGI_ARISU, trust: "Trusts her to win; expects to be told little", leverage_and_dependence: "From Y1V01: the theft, the only reason she gives; by Y2V09.5: habit and some care for the class, though she still denies liking her", disclosure: "Opinions freely, feelings never; hid the bargain with Ayanokoji", refusal_capacity: "Real and used", modifies: ["R02", "R04", "R05: gives her a demand and no comfort"], span: {valid_from: Y1V01, valid_until: Y2V10, closed_by: "Y2V10: Expulsion", evidence_through: Y2V10}, evidence: ["COTE:Y1V07:spine12:para0341–0343", "COTE:Y1V07.5:spine12:para0172–0182", "COTE:Y2V09.5:spine14:para0401–0403", "COTE:Y2V09.5:spine17:para0152", "COTE:Y2V10:spine18:para0017–0086"]}
- {id: D02, toward: COTE_CHAR_AYANOKOJI_KIYOTAKA, trust: "Low; respects his ability", leverage_and_dependence: "Each once held something over the other", disclosure: "In Y1V09: her theft, as part of a staged appeal", refusal_capacity: "High", modifies: ["R01"], span: {valid_from: Y1V07, valid_until: Y2V10, closed_by: "Y2V10: Expulsion", evidence_through: Y2V10}, evidence: ["COTE:Y1V07:spine12:para0350–0368", "COTE:Y1V09:spine14:para0241–0317", "COTE:Y2V09.5:spine17:para0093–0168", "COTE:Y2V10:spine18:para0082–0084"]}
- {id: D03, toward: COTE_CHAR_HASHIMOTO_MASAYOSHI, trust: "None to speak of", leverage_and_dependence: "Shared duties", disclosure: "Dislike stated openly", refusal_capacity: "High", modifies: ["R06"], span: {valid_from: Y2V03, valid_until: Y2V10, closed_by: "Y2V10: Expulsion", evidence_through: Y2V10}, evidence: ["COTE:Y2V09.5:spine14:para0322–0494", "COTE:Y2V09.5:spine17:para0173–0396", "COTE:Y2V10:spine15:para0053–0058"]}
- {id: D04, toward: COTE_CHAR_YAMAMURA_MIKI, trust: "Barely acquainted", leverage_and_dependence: "None", disclosure: "None", refusal_capacity: "Not tested", modifies: ["R03"], span: {valid_from: Y2V10, valid_until: Y2V10, closed_by: "Y2V10: Expulsion", evidence_through: Y2V10}, evidence: ["COTE:Y2V10:spine16:para0656–0658", "COTE:Y2V10:spine17:para0132–0171"]}
- {id: D05, toward: COTE_CHAR_ICHINOSE_HONAMI, trust: "Refuses to take her at face value in Y1; in Y2V10 thinks her goodness pathological", leverage_and_dependence: "Same past offence", disclosure: "None shown to her directly", refusal_capacity: "Reported by Karuizawa to have refused Ichinose's class a place in the camp group", modifies: [], span: {valid_from: Y1V07.5, valid_until: Y2V10, closed_by: "Y2V10: Expulsion", evidence_through: Y2V10}, evidence: ["COTE:Y1V07.5:spine12:para0137", "COTE:Y1V07.5:spine12:para0157–0161", "COTE:Y1V08:spine13:para0180–0182", "COTE:Y1V09:spine14:para0259–0263", "COTE:Y2V10:spine16:para0681"]}
ordinary_life:
- {id: P01, item: "Avoids karaoke; said by Kito to be tone-deaf", category: SITUATIONAL_CHOICE, audience_and_constraint: "Before Ayanokoji and Shiina; furious at the disclosure", occurrences: ["Y2V09.5"], evidence: ["COTE:Y2V09.5:spine17:para0215–0234"], span: {valid_from: Y2V09.5, valid_until: null, closed_by: null, evidence_through: Y2V09.5}}
- {id: P02, item: "Keeps days off to herself", category: EXPLICIT_PREFERENCE, audience_and_constraint: "Complains when called out; on her last day speaks of having planned her next one", occurrences: ["Y2V09.5", "Y2V10"], evidence: ["COTE:Y2V09.5:spine14:para0325", "COTE:Y2V10:spine18:para0038"], span: {valid_from: Y2V09.5, valid_until: null, closed_by: null, evidence_through: Y2V10}}
- {id: P03, item: "Cocoa, cold hands, cannot drink hot things", category: UNKNOWN, audience_and_constraint: "Said during a staged visit; she never drank it", occurrences: ["Y1V09"], evidence: ["COTE:Y1V09:spine14:para0095", "COTE:Y1V09:spine14:para0107–0110", "COTE:Y1V09:spine14:para0147", "COTE:Y1V09:spine14:para0308"], span: {valid_from: Y1V09, valid_until: null, closed_by: null, evidence_through: Y1V09}}
- {id: P04, item: "Attending Sakayanagi's teas, lunches and karaoke-room meetings", category: ACCOMMODATION, audience_and_constraint: "Goes because asked", occurrences: ["Y1V10", "Y2V09", "Y2V10"], evidence: ["COTE:Y1V10:spine17:para0384–0387", "COTE:Y1V10:spine17:para0425–0426", "COTE:Y2V09:spine16:para0144–0165", "COTE:Y2V10:spine16:para0543–0544"], span: {valid_from: Y1V10, valid_until: Y2V10, closed_by: "Y2V10: Expulsion", evidence_through: Y2V10}}
- {id: P05, item: "Alcohol", category: EXPLICIT_PREFERENCE, audience_and_constraint: "Stole it; says that she has no interest in it", occurrences: ["Y1V09"], evidence: ["COTE:Y1V09:spine14:para0211–0217"], span: {valid_from: Y1V01, valid_until: null, closed_by: null, evidence_through: Y1V09}}
written_speech:
- id: V01
  recipient_or_mode: "Sakayanagi and peers"
  self_reference: "私 (once あたし, under threat)"
  address: "あんた, bare surnames"
  register: "Plain, clipped; 別に, さっさと, sighs; questions that contain the objection"
  under_stress: "Shorter and more practical"
  would_be_wrong: ["です/ます to Sakayanagi", "endearments", "long self-explanation", "calling anyone a friend"]
  written_voice: unprofiled
  voice_permission: VOICE_REGISTER_ONLY
  evidence: ["COTE:Y1V07:spine12:para0341–0360", "COTE:Y1V07.5:spine12:para0113–0116", "COTE:Y2V10:spine15:para0053–0072", "COTE:Y2V10:spine18:para0019–0077"]
  span: {valid_from: Y1V07, valid_until: null, closed_by: null, evidence_through: Y2V10}
- id: V02
  recipient_or_mode: "Own narration"
  self_reference: "私"
  address: "坂柳, 彼女"
  register: "Plain, brief, unfriendly, candid about guilt and silent about motive"
  under_stress: UNKNOWN
  would_be_wrong: ["lyrical confession", "a stated reason for the thefts"]
  written_voice: unprofiled
  voice_permission: VOICE_PARAPHRASE_ONLY
  evidence: ["COTE:Y1V09:spine14:para0167–0239"]
  span: {valid_from: Y1V01, valid_until: null, closed_by: null, evidence_through: Y1V09}
abilities:
- {id: A01, capacity: "Shoplifting unnoticed by staff", demonstrated: true, limits: "Seen by Sakayanagi", willingness: "None shown after the first week", evidence: ["COTE:Y1V09:spine14:para0197–0207"], span: {valid_from: "before Y1V01", valid_until: null, closed_by: null, evidence_through: Y1V09}}
- {id: A02, capacity: "Covert tailing", demonstrated: true, limits: "Photographed by Ayanokoji five times; noticed by Amasawa", willingness: "Under orders", evidence: ["COTE:Y1V07:spine12:para0324–0331", "COTE:Y2V04.5:spine13:para0286–0287", "COTE:Y2V04.5:spine13:para0312"], span: {valid_from: Y1V07, valid_until: null, closed_by: null, evidence_through: Y2V04.5}}
- {id: A03, capacity: "Running and stamina", demonstrated: true, limits: "Hates it", willingness: "When a task requires it", evidence: ["COTE:Y2V03:spine16:para0359–0376"], span: {valid_from: Y2V03, valid_until: null, closed_by: null, evidence_through: Y2V03}}
- {id: A04, capacity: "Sensing danger in people", demonstrated: true, limits: "Self-described vague sense, acquired from long company with Sakayanagi", willingness: "Says it unasked, in a sentence", evidence: ["COTE:Y2V04.5:spine13:para0305–0307", "COTE:Y2V09.5:spine14:para0426"], span: {valid_from: Y2V04.5, valid_until: null, closed_by: null, evidence_through: Y2V09.5}}
stress:
- {load: "Learning that Ichinose had done the same as she", observed_change: "Unusual urgency in her questions", recovery: "Falls silent; later carries the matter to Ayanokoji under Sakayanagi's plan", singular: true, evidence: ["COTE:Y1V07.5:spine12:para0157–0161", "COTE:Y1V09:spine14:para0259"], span: {valid_from: Y1V07.5, valid_until: Y1V09, closed_by: "Y1V09: Ichinose recovers", evidence_through: Y1V09}}
- {load: "Expulsion", observed_change: "Calm in class; called it strange; one demand for punishment of the traitor", recovery: "Had an onward school in mind the same evening", singular: true, evidence: ["COTE:Y2V10:spine17:para0175–0176", "COTE:Y2V10:spine18:para0038–0051", "COTE:Y2V10:spine18:para0075–0077"], span: {valid_from: Y2V10, valid_until: null, closed_by: null, evidence_through: Y2V10}}
negative_constraints:
- {id: N01, unlikely: "Begging to stay or blaming Sakayanagi", basis: REFUSAL, scope: "Invited twice to complain", evidence: ["COTE:Y2V10:spine18:para0043", "COTE:Y2V10:spine18:para0048–0049", "COTE:Y2V10:spine18:para0065–0073"], span: {valid_from: Y2V10, valid_until: null, closed_by: null, evidence_through: Y2V10}}
- {id: N02, unlikely: "Accepting the name Masumi-chan from Hashimoto", basis: REFUSAL, scope: "Hashimoto; Sakayanagi's polite use of her given name is tolerated", evidence: ["COTE:Y2V09.5:spine14:para0325", "COTE:Y2V09.5:spine14:para0470", "COTE:Y2V10:spine15:para0053–0057"], span: {valid_from: Y2V09.5, valid_until: Y2V10, closed_by: "Y2V10: Expulsion", evidence_through: Y2V10}}
- {id: N03, unlikely: "Agreeing that Sakayanagi is her friend", basis: REFUSAL, scope: "Every time the matter is raised on the page", evidence: ["COTE:Y1V09:spine14:para0231", "COTE:Y1V07:spine12:para0343", "COTE:Y2V09.5:spine17:para0152"], span: {valid_from: Y1V01, valid_until: null, closed_by: null, evidence_through: Y2V09.5}}
- {id: N04, unlikely: "Bearing Yamamura a grudge", basis: REFUSAL, scope: "One occasion, the lottery: says no hard feelings, then congratulates her", evidence: ["COTE:Y2V10:spine17:para0161", "COTE:Y2V10:spine17:para0169–0171"], span: {valid_from: Y2V10, valid_until: null, closed_by: null, evidence_through: Y2V10}}
counterexamples:
- {id: X01, against: R03, conduct: "Stands beside Sakayanagi while Ichinose is shamed for the offence they share", resolution: "No advantage to her was at stake, and she shows discomfort; the rule does not cover general rescue", evidence: ["COTE:Y1V09:spine16:para0951–0952", "COTE:Y1V09:spine16:para0996–0998"], span: {valid_from: Y1V09, valid_until: null, closed_by: null, evidence_through: Y1V09}}
- {id: X02, against: R05, conduct: "Tells Ayanokoji her own history at length", resolution: "Performed for a purpose set by Sakayanagi; its sincerity is unresolved", evidence: ["COTE:Y1V09:spine14:para0241–0263", "COTE:Y1V09:spine16:para1073–1090"], span: {valid_from: Y1V09, valid_until: null, closed_by: null, evidence_through: Y1V09}}
- {id: X03, against: R04, conduct: "Walks away while Sakayanagi is changing her shoes", resolution: "No danger, and the duty is over: she says that she is no longer a student there", evidence: ["COTE:Y2V10:spine18:para0084–0086"], span: {valid_from: Y2V10, valid_until: null, closed_by: null, evidence_through: Y2V10}}
scenario_permissions:
- {domain: "Canonical encounter, Y1 to Y2V10", permission: CONTEXT_ANCHORED, voice_permission: VOICE_REGISTER_ONLY, reason: "Reliable mainly beside Sakayanagi and her aides", span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {domain: "Any scene after her expulsion", permission: ABSTAIN_CHARACTER_SPECIFIC, voice_permission: VOICE_ABSTAIN, reason: "Not seen; new school, new company", span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {domain: "Ordinary social", permission: CONTEXT_ANCHORED, voice_permission: VOICE_REGISTER_ONLY, reason: "One extended outing and a few meals", span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {domain: "High-stakes strategy", permission: STRUCTURAL_ONLY, voice_permission: VOICE_PARAPHRASE_ONLY, reason: "She questions plans and carries them out; she is not shown making them", span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {domain: "Intimate or romantic", permission: ABSTAIN_CHARACTER_SPECIFIC, voice_permission: VOICE_ABSTAIN, reason: "Nothing depicted beyond refusing a joke. No sexual scenarios involving a minor under any setting", span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {domain: "Cross-setting transfer", permission: STRUCTURAL_ONLY, voice_permission: VOICE_ABSTAIN, reason: "R01 and R05 may be described abstractly; the rest depends on one relationship", span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
abstention:
- {question: "Why did she steal?", missing_evidence: "Only Sakayanagi's and Ayanokoji's theories", gate: null, would_resolve: "Her own statement", span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {question: "Was her plea for Ichinose sincere?", missing_evidence: "Staged visit, mixed signs", gate: null, would_resolve: "Her later account, or a statement of what Sakayanagi told her to say", span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {question: "Did she suspect Hashimoto when she asked that the traitor be punished?", missing_evidence: "She names nobody", gate: null, would_resolve: "A later scene", span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {question: "How would she receive Sakayanagi at her new school?", missing_evidence: "Only Sakayanagi's guess of a sigh", gate: null, would_resolve: "A depicted visit", span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {question: "What is her family life?", missing_evidence: "One line about finishing high school", gate: null, would_resolve: "Any scene at home", span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
```

## Notes for users

R03 is the rule that readers will most want to use and the one with the least support: one event, with a real rival explanation. Pair it always with X01. For Sakayanagi's side of the bond, use her own model; nothing in this file states what Sakayanagi felt except as something Kamuro did not hear.
