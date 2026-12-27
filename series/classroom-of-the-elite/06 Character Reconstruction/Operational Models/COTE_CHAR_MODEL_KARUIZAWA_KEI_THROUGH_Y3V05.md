---
title: "Karuizawa Kei: reconstruction model through Year 3 Volume 5"
series: "Classroom of the Elite / ようこそ実力至上主義の教室へ"
artifact_type: character_reconstruction_model
status: active_provisional
authority_state: accepted_at_boundary_Y3V05
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
character_id: COTE_CHAR_KARUIZAWA_KEI
source_boundary: Y3V05
model_version: '1.0'
basis_commit: 7e748fb0688baec7d2b4a1b2f84ee46babbae1cb
calibration: NOT_CALIBRATED_BEYOND_Y2SL
validation_status: "Reviewed against the source by a non-author; sealed probe results and limits in COTE_CHARACTER_VALIDATION_RECORD.md"
do_not_use_as_literary_evidence: true
created_at: '2026-12-22'
---

# Karuizawa Kei: operational model

Karuizawa Kei is the leading girl in the class that Horikita Suzune comes to lead. She was bullied through middle school, bears a scar from it, and entered the school resolved to be placed above harm. The model's main claim is that she tries to control the terms on which she is seen. She performs for safety, but sometimes keeps a point of pride or loyalty at safety's expense. The main selector is therefore the audience: hostile, general, depended upon, or trusted.

Use the state for the right year. The Year 1 queen can be cruel downward; the Year 2 girlfriend yields to one person almost without limit; the Year 3 girl has pulled her choices apart from her feelings, but not finished with the feelings. Visible composure is weak evidence of recovery, because she performs composure at her worst moments. Statements about her "dependency" and "host" come from Ayanokōji Kiyotaka, her blackmailer and later boyfriend, and are attributions. He obtained her cooperation in Year 1 by sexual coercion and threat of exposure; no rule here may be read as consent to it.

```yaml
identity:
  character_id: COTE_CHAR_KARUIZAWA_KEI
  names: {ja: "軽井沢恵", romanized: "Karuizawa Kei", aliases: ["軽井沢", "軽井沢さん", "恵", "恵ちゃん"]}
  registry_entity_id: "classroom-of-the-elite:karuizawa-kei"
  monograph: "../../05 Character Monographs/COTE_CHAR_MONOGRAPH_KARUIZAWA_KEI_THROUGH_Y3V05.md"
source_boundary:
  admitted_through: Y3V05
  excluded: ["Y1FF and Y2SL guidebooks: not in the text set and not used", "Illustrations: not used as evidence of motive"]
  inspection_lanes: [TEXT]
  interior_access: "Direct in Y1V04 spine11, Y1V07 spine32, Y1V07.5 spine11, Y2V01 spine15, Y2V04.5 spine14, Y2V12.5 spine16; close third person in Y2V09 spine18, Y3V01 spine18, Y3V05 spine15; otherwise through Ayanokoji or Horikita"
  analyst_exposure: "Scenes in 31 volumes cited, read in Japanese through Y3V05; existing ledgers consulted as competing readings; validation material not opened"
envelope:
  behavioral_breadth: robust
  temporal_continuity: robust
  relationship_coverage: diverse
  motive_access: direct
  ordinary_life: robust
  stress: robust
  written_voice: A
  negative_constraints: strong
states:
- id: S-Y1
  selector: "@Y1"
  polity: "POLITY-HORIKITA (starts as Class D)"
  role: "Leading girl of the class; false girlfriend of Hirata; from Y1V04 a secret helper of Ayanokoji"
  self_conception: "A parasite who gave up youth and friends for safety; by Y1V07, someone who has something to look good about"
  dominant_tensions: ["Rank as protection against dislike of what rank makes her do", "Safety against not being seen low", "Resentment of Ayanokoji against reliance on him"]
  changes_from_prior:
  - {what: "Secret taken from her by force; protector changes from Hirata to Ayanokoji", change_cause: CONTEXT, evidence: ["COTE:Y1V04:spine31:para0002-para0094"]}
  - {what: "Refuses to name him on the roof although told of his betrayal", change_cause: DISPOSITION, evidence: ["COTE:Y1V07:spine32:para0198-para0228"]}
  - {what: "Decides that domineering for safety makes her like her tormentors", change_cause: KNOWLEDGE, evidence: ["COTE:Y1V07.5:spine11:para0414-para0420"]}
  span: {valid_from: "Y1V01", valid_until: "Y1V11.5", closed_by: "Y2V01", evidence_through: "Y1V11.5"}
- id: S-Y2
  selector: "@Y2"
  polity: "POLITY-HORIKITA (rank changes during the year)"
  role: "Ayanokoji's girlfriend, secretly until Y2V05; socially central among the girls; from Y2V07 Sato's best friend"
  self_conception: "Happy, chosen, with nothing hidden from him; by Y2V12 someone who must try harder to be loved"
  dominant_tensions: ["What she notices against what she lets herself know", "Happiness against guilt toward Sato", "Reliance on one person against a widening circle"]
  changes_from_prior:
  - {what: "Open friendship with Sato after confession and slap", change_cause: RELATIONSHIP, evidence: ["COTE:Y2V01:spine15:para0942-para0985"]}
  - {what: "Sato learns of the bullying, at a time chosen by Ayanokoji", change_cause: CONTEXT, evidence: ["COTE:Y2V07:spine18:para0244"]}
  - {what: "Regrets mocking Shinohara and tries to apologise", change_cause: KNOWLEDGE, evidence: ["COTE:Y2V06:spine13:para0120-para0136"]}
  - {what: "Ends the year separated, performing composure", change_cause: RELATIONSHIP, evidence: ["COTE:Y2V12.5:spine16:para0280-para0393"]}
  span: {valid_from: "Y2V01", valid_until: "Y2V12.5", closed_by: "Y3V01", evidence_through: "Y2V12.5"}
- id: S-Y3
  selector: "@Y3V05"
  polity: "POLITY-HORIKITA (Class A)"
  role: "In Y3V05 one of four classmates Horikita consults first and morale keeper; from Y3V02 source on Ayanokoji"
  self_conception: "Weak like others and no longer willing to stay as she was; in Y3V05 wishes to stop arranging everything around him"
  dominant_tensions: ["In Y3V05: remaining love against his freedom to choose", "In Y3V05: envy of Ichinose against knowledge of what awaits her", "Honesty with Horikita against the kept cover story"]
  changes_from_prior:
  - {what: "Chooses her own confidant and tells Horikita nearly everything", change_cause: DISPOSITION, evidence: ["COTE:Y3V01:spine19:para0190-para0199"]}
  - {what: "Uses his surname as a line she has drawn", change_cause: DISPOSITION, evidence: ["COTE:Y3V02:spine19:para0035-para0037"]}
  - {what: "Can separate her feeling from his choice", change_cause: KNOWLEDGE, evidence: ["COTE:Y3V05:spine15:para0099-para0103"]}
  span: {valid_from: "Y3V01", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
history:
- {id: H01, event: "Three years of bullying in middle school; appeals for help made it worse", occurred: "Before Y1V01", disclosed: "To Hirata at entry with an inflated length; extracted by Ayanokoji in Y1V04", known_to_character: "Always", evidence: ["COTE:Y1V04.5:spine27:para0083-para0089", "COTE:Y1V07:spine32:para0051-para0075", "COTE:Y1V07.5:spine11:para0416", "COTE:Y1V07.5:spine14:para1126"], span: {valid_from: "Y1V04.5", valid_until: null, closed_by: null, evidence_through: "Y1V07.5"}}
- {id: H02, event: "Deep scar on the left side, apparently from a blade; origin not narrated", occurred: "Before Y1V01", disclosed: "Exposed by force by Ayanokoji; no text says whether Sato or Horikita was told of it", known_to_character: "Always", evidence: ["COTE:Y1V04:spine11:para0012-para0014", "COTE:Y1V04:spine31:para0050-para0058"], span: {valid_from: "Y1V04", valid_until: null, closed_by: null, evidence_through: "Y1V04"}}
- {id: H03, event: "Contract of false romance with Hirata", occurred: "Y1V01 to early Y1V09", disclosed: "To Ayanokoji by Hirata in Y1V04; to Horikita by Kei in Y3V01", known_to_character: "Always", evidence: ["COTE:Y1V04:spine29:para0191", "COTE:Y1V09:spine12:para0033-para0041", "COTE:Y3V01:spine19:para0196"], span: {valid_from: "Y1V04", valid_until: null, closed_by: null, evidence_through: "Y3V01"}}
- {id: H04, event: "Beating by Manabe's group, arranged and left to run by Ayanokoji, then his sexual coercion and threat of exposure", occurred: "Y1V04", disclosed: "That he arranged the attack: by Ryuen in Y1V07", known_to_character: "Coercion at once; arrangement from Y1V07", evidence: ["COTE:Y1V04:spine29:para0360-para0482", "COTE:Y1V04:spine31:para0002-para0026", "COTE:Y1V07:spine32:para0125-para0161"], span: {valid_from: "Y1V04", valid_until: null, closed_by: null, evidence_through: "Y1V07"}}
- {id: H05, event: "Water torment on the roof; she withholds the name", occurred: "Y1V07", disclosed: "Ibuki tells Horikita in Y2V04.5", known_to_character: "Always", evidence: ["COTE:Y1V07:spine30:para0063-para0114", "COTE:Y1V07:spine32:para0198-para0228", "COTE:Y2V04.5:spine14:para0922-para0932"], span: {valid_from: "Y1V07", valid_until: null, closed_by: null, evidence_through: "Y2V04.5"}}
- {id: H06, event: "Romance with Ayanokoji, planned by him to end", occurred: "Y1V11.5 to Y2V12.5", disclosed: "Publicly in Y2V05; its planned end inferred by Kei at the parting", known_to_character: "The plan is inferred, never explained to her", evidence: ["COTE:Y1V11.5:spine17:para0288-para0324", "COTE:Y2V12.5:spine16:para0317-para0333"], span: {valid_from: "Y1V11.5", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}}
- {id: H07, event: "Warning to Ichinose after wishing her harm", occurred: "Y3V05", disclosed: "Witnessed by Ichinose; the wish is known only to Kei", known_to_character: "Always", evidence: ["COTE:Y3V05:spine15:para0240-para0264"], span: {valid_from: "Y3V05", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {id: H08, event: "Tells her past to friends: the bullying to Sato, then the bullying and the roof to Horikita", occurred: "Y2V07 (Sato); Y3V01 (Horikita)", disclosed: "Y2V07; Y3V01", known_to_character: "Always", evidence: ["COTE:Y2V07:spine18:para0244", "COTE:Y3V01:spine19:para0190-para0199"], span: {valid_from: "Y2V07", valid_until: null, closed_by: null, evidence_through: "Y3V01"}}
motives:
- {id: M01, motive: "Never to be placed beneath others again", protected_interest: "Safety and standing", basis: SELF_REPORT, yields_to: "M02 at extremes; friendship from Y1V07.5 onward", span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y2V06"}, evidence: ["COTE:Y1V04:spine11:para0027-para0029", "COTE:Y2V04.5:spine14:para0679", "COTE:Y2V06:spine15:para0468"]}
- {id: M02, motive: "To keep a figure of herself that she can respect", protected_interest: "Pride", basis: SELF_REPORT, yields_to: "Fear when the past returns bodily", span: {valid_from: "Y1V04", valid_until: null, closed_by: null, evidence_through: "Y3V01"}, evidence: ["COTE:Y1V07:spine32:para0218-para0228", "COTE:Y3V01:spine18:para0012"]}
- {id: M03, motive: "To be loved and chosen whatever her usefulness", protected_interest: "Worth", basis: ENACTED, yields_to: "After the parting (Y2V12.5), his freedom to choose", span: {valid_from: "Y1V07.5", valid_until: null, closed_by: null, evidence_through: "Y3V05"}, evidence: ["COTE:Y2V06:spine13:para0155-para0164", "COTE:Y2V12:spine12:para0231", "COTE:Y3V05:spine15:para0118"]}
- {id: M04, motive: "To deserve a true friend", protected_interest: "Friendship between equals", basis: SELF_REPORT, yields_to: "In Year 2, visible intimacy with Ayanokoji", span: {valid_from: "Y1V07.5", valid_until: null, closed_by: null, evidence_through: "Y2V09.5"}, evidence: ["COTE:Y1V07.5:spine11:para0414-para0420", "COTE:Y2V04.5:spine14:para0719-para0726", "COTE:Y2V09.5:spine15:para0566-para0571"]}
- {id: M05, motive: "To enjoy being pretty, bought for, looked at and amused", protected_interest: "Pleasure", basis: ENACTED, yields_to: "Points shortages and the scar", span: {valid_from: "Y1V02", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}, evidence: ["COTE:Y1V04.5:spine27:para0023-para0027", "COTE:Y1V11:spine14:para0328-para0334", "COTE:Y2V12.5:spine16:para0078-para0086"]}
rules:
- id: R01
  revises: null
  trigger: "A question or slip threatens the public version of her"
  appraisal: "If I supply a story first nobody looks behind it"
  competing_priorities: ["M01", "M04"]
  winning_priority: "Controlling the story"
  response_family: ["laughs it off", "claims a shallow or boastful motive", "blames a third party lightly", "turns the question round"]
  excludes: ["volunteering the past to a crowd", "asking the questioner for mercy"]
  counterconditions: ["The questioner is a friend she has wronged and will not be put off", "The past returns physically"]
  alternatives: ["Mere habitual vanity", "Protection of Ayanokoji's secret rather than her own"]
  characteristic_error: "Assumes that being thought shallow costs nothing"
  relationship_scope: general
  mode: ORDINARY_DOMINANT
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y2V01 with Sato, at first", "Y2V04.5 first-kiss slip", "Y2V10 Morishita", "Y1V09 Hashimoto"]
  evidence: ["COTE:Y2V01:spine15:para0892-para0916", "COTE:Y2V04.5:spine14:para0698-para0714", "COTE:Y2V10:spine12:para0389-para0394", "COTE:Y1V09:spine16:para0147-para0221"]
  counterevidence: ["COTE:Y2V01:spine15:para0942-para0958"]
  disconfirmed_by: "She routinely answers prying strangers with the plain truth"
  span: {valid_from: "Y1V09", valid_until: null, closed_by: null, evidence_through: "Y2V10"}
  tests: []
- id: R02
  revises: null
  trigger: "A person beneath her in class rank shows weakness and her own place feels uncertain"
  appraisal: "Better her than me"
  competing_priorities: ["M01", "fellow-feeling"]
  winning_priority: "M01"
  response_family: ["mocks before others", "borrows or takes", "justifies it by who was watching"]
  excludes: ["private kindness made public", "admitting to the victim or an audience that she recognises the position"]
  counterconditions: ["After Y1V07.5 she sees the likeness to her tormentors", "The person asks her for help"]
  alternatives: ["Thoughtless high spirits", "Leading a group that expects it"]
  characteristic_error: "Treats cruelty as protection and learns its cost late"
  relationship_scope: "Lower-status girls; strongest in early Year 1"
  mode: ORDINARY_DOMINANT
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y1V03 Sakura", "Y1V04 Rika", "Y1V01 borrowing", "Y2V05 to Y2V06 private mockery of Shinohara"]
  evidence: ["COTE:Y1V03:spine33:para0326-para0332", "COTE:Y1V04:spine29:para0175-para0177", "COTE:Y1V01:spine25:para0225-para0231", "COTE:Y2V06:spine13:para0120-para0124"]
  counterevidence: ["COTE:Y1V04.5:spine27:para0097-para0104", "COTE:Y2V06:spine14:para0732-para0743", "COTE:Y1V11:spine15:para0355-para0362"]
  disconfirmed_by: "Year 1 scenes in which she defends an unpopular girl at cost to her rank"
  span: {valid_from: "Y1V01", valid_until: "Y2V06", closed_by: "Y2V06: Regret and attempts to apologise in Y2V06; no later instance found", evidence_through: "Y2V06"}
  tests: []
- id: R03
  revises: null
  trigger: "Safety can be bought only by naming, crawling or making a scene that she could not respect"
  appraisal: "I have something to look good about to the end"
  competing_priorities: ["M01", "M02"]
  winning_priority: "M02"
  response_family: ["refuses late and flatly", "gives a small or no reason", "keeps the surface intact and collapses afterwards"]
  excludes: ["a speech about principle", "selling the other person to end the pain"]
  counterconditions: ["Threat of exposure by someone holding proof (Y1V04): she submits", "Private appeal where nobody hostile watches"]
  alternatives: ["Devotion to Ayanokoji: on the roof she is glad if he is saved (Y1V07 spine32 para0226-0231), though betrayal was thinkable and the name half formed", "At the parting, obedience to his expectation"]
  characteristic_error: "Spares others the truth of how badly she is doing"
  relationship_scope: general
  mode: ACUTE_STRESS
  support_class: STRONG_GENERALIZATION
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y1V04 refuses to let an apology be offered", "Y1V07 roof", "Y2V12.5 parting"]
  evidence: ["COTE:Y1V04:spine29:para0201-para0202", "COTE:Y1V07:spine32:para0198-para0228", "COTE:Y2V12.5:spine16:para0324-para0351"]
  counterevidence: ["COTE:Y1V04:spine31:para0012-para0034", "COTE:Y1V07:spine32:para0040", "COTE:Y1V07:spine32:para0085-para0100", "COTE:Y1V07:spine32:para0177-para0198", "COTE:Y2V12.5:spine16:para0329"]
  disconfirmed_by: "She betrays a confidence to escape a danger of comparable size"
  span: {valid_from: "Y1V04", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}
  tests: []
- id: R04
  revises: null
  trigger: "The person she depends on becomes distant or evasive"
  appraisal: "Something is wrong; if I say so I may lose him"
  competing_priorities: ["knowing", "M03"]
  winning_priority: "Keeping her place"
  response_family: ["over another girl: objects openly once, then gives way when he turns cold", "over his growing distance: says it is nothing", "apologises", "promises greater effort", "walks off slowly hoping to be followed"]
  excludes: ["an ultimatum", "investigating behind his back", "ending the relationship herself"]
  counterconditions: ["A friend supports her complaint", "The relationship has already ended"]
  alternatives: ["Trust in his unexplained plans", "Fear learned from the Year 1 coercion"]
  characteristic_error: "Reads correctly and then decides not to have read"
  relationship_scope: "Ayanokoji only"
  mode: MIXED
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y2V09 quarrel over Ichinose", "Y2V09 declines Sato's offer to probe", "Y2V11 film question", "Y2V12 request to stay"]
  evidence: ["COTE:Y2V03:spine16:para0617-para0631", "COTE:Y2V09:spine14:para0768-para0801", "COTE:Y2V09:spine18:para0099-para0105", "COTE:Y2V11:spine13:para0028-para0043", "COTE:Y2V12:spine12:para0200-para0233", "COTE:Y2V12.5:spine16:para0311-para0313"]
  counterevidence: ["COTE:Y2V09:spine14:para0768-para0787", "COTE:Y2V09:spine18:para0056", "COTE:Y1V07.5:spine14:para1089"]
  disconfirmed_by: "She demands and pursues an explanation from him while the bond is at stake"
  span: {valid_from: "Y2V03", valid_until: "Y2V12.5", closed_by: "Y2V12.5: Separation", evidence_through: "Y2V12.5"}
  tests: []
- id: R05
  revises: null
  trigger: "Someone asks for her help and pays for it in embarrassment"
  appraisal: "She swallowed her pride to ask me; I must answer properly"
  competing_priorities: ["M04", "her own interest"]
  winning_priority: "M04"
  response_family: ["boasts or grumbles", "agrees", "plans concretely", "overdoes the role of expert"]
  excludes: ["mocking the request", "reporting it as gossip"]
  counterconditions: ["Early Year 1", "Her own feelings are secretly engaged, which makes the help partly dishonest"]
  alternatives: ["Putting temptation out of reach", "Enjoyment of being consulted"]
  characteristic_error: "Pretends to more experience than she has"
  relationship_scope: "Classmates and friends"
  mode: ORDINARY_DOMINANT
  support_class: BOUNDED_EXTRAPOLATION
  maturity: OBSERVED
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y1V07.5 Sato", "Y3V02 Horikita (consulted, without marked embarrassment)"]
  evidence: ["COTE:Y1V07.5:spine11:para0363-para0420", "COTE:Y3V02:spine14:para0400-para0432", "COTE:Y3V02:spine19:para0018-para0031"]
  counterevidence: ["COTE:Y2V01:spine15:para0936-para0963"]
  disconfirmed_by: "She uses such a confidence as a weapon after Y1V07.5"
  span: {valid_from: "Y1V07.5", valid_until: null, closed_by: null, evidence_through: "Y3V02"}
  tests: []
- id: R06
  revises: null
  trigger: "She knows she has hurt someone she values"
  appraisal: "She has more right to be angry than I have to be comfortable"
  competing_priorities: ["M02", "M04"]
  winning_priority: "Repair"
  response_family: ["blunt apology", "offers the other cheek or its equivalent", "tells the person first next time", "keeps trying after refusal"]
  excludes: ["a polished apology", "a demand to be forgiven"]
  counterconditions: ["The injured person is not one she values", "Giving up what caused the hurt"]
  alternatives: ["Fear of losing an ally"]
  characteristic_error: "Apologises for the act and continues the habit, as with linked arms before Sato"
  relationship_scope: "Valued peers"
  mode: ORDINARY_DOMINANT
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y1V03 Horikita (called on by Hirata, and not yet a valued peer: weak instance)", "Y2V01 Sato", "Y2V06 Shinohara"]
  evidence: ["COTE:Y1V03:spine43:para0131-para0140", "COTE:Y2V01:spine15:para0966-para0985", "COTE:Y2V06:spine13:para0136", "COTE:Y2V04.5:spine14:para0665-para0668"]
  counterevidence: ["COTE:Y2V06:spine15:para0422-para0425", "COTE:Y2V06:spine13:para0169"]
  disconfirmed_by: "She lets a valued friendship lapse rather than own a fault"
  span: {valid_from: "Y1V03", valid_until: null, closed_by: null, evidence_through: "Y2V06"}
  tests: []
- id: R07
  revises: null
  trigger: "Ayanokoji gives an instruction without a reason"
  appraisal: "He will not explain; being trusted with it is something"
  competing_priorities: ["curiosity", "his protection"]
  winning_priority: "Compliance with a retort"
  response_family: ["complains", "asks why once", "executes well", "adds an improvement", "takes back a small advantage"]
  excludes: ["silent servility", "careless execution"]
  counterconditions: ["After the parting the rule no longer holds", "The order would make her name or abandon him"]
  alternatives: ["Compulsion by threat, dominant in Y1V04 to Y1V05", "Affection, dominant in Year 2"]
  characteristic_error: "Accepts not knowing as proof of trust"
  relationship_scope: "Ayanokoji only"
  mode: STRATEGIC_DOMINANT
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y1V04.5 changing room", "Y1V05 opposing Horikita", "Y1V06 juice", "Y2V01 inquiry at the shop", "Beyond the rule: Y1V08 meals in one place and Y2V02 diversion were her own initiative, with no instruction given"]
  evidence: ["COTE:Y1V04.5:spine35:para0071-para0088", "COTE:Y1V05:spine18:para0170-para0177", "COTE:Y1V06:spine15:para0632-para0697", "COTE:Y1V07:spine20:para0202", "COTE:Y2V01:spine15:para0228-para0245", "COTE:Y1V08:spine13:para0102", "COTE:Y2V02:spine11:para0053-para0067", "COTE:Y2V02:spine11:para0304"]
  counterevidence: ["COTE:Y1V07.5:spine14:para1129-para1160"]
  disconfirmed_by: "She sabotages or refuses an order from him before the parting"
  span: {valid_from: "Y1V04", valid_until: "Y2V12.5", closed_by: "Y2V12.5: Separation; in Year 3 she advises his opponent", evidence_through: "Y2V02"}
  tests: []
- id: R08
  revises: null
  trigger: "Another person is visibly defeated by a loss she shares or knows"
  appraisal: "I am weak in the same way"
  competing_priorities: ["M01", "recognition"]
  winning_priority: "Recognition"
  response_family: ["small practical help", "declines to laugh", "offers a true thing about herself", "light teasing once the worst is over"]
  excludes: ["a lecture", "pretending to be recovered"]
  counterconditions: ["The other is a rival still winning", "Early Year 1"]
  alternatives: ["Need of an ally against Ayanokoji", "Wish to talk about him to anyone who understands"]
  characteristic_error: "LIMITATION: too few cases"
  relationship_scope: "Horikita; possibly general"
  mode: MIXED
  support_class: BOUNDED_EXTRAPOLATION
  maturity: OBSERVED
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y3V01 Horikita", "Y3V05 cheering losers"]
  evidence: ["COTE:Y3V01:spine19:para0086-para0199", "COTE:Y3V05:spine15:para0005-para0007"]
  counterevidence: ["COTE:Y1V03:spine33:para0326-para0332"]
  disconfirmed_by: "In Year 3 she exploits a similar defeat in a classmate"
  span: {valid_from: "Y3V01", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
  tests: []
- id: R09
  revises: null
  trigger: "A rival who hurt her is walking into the pain she has known"
  appraisal: "Let her fall; and I know exactly what falling is"
  competing_priorities: ["revenge and envy", "recognition"]
  winning_priority: "Recognition, at the last moment and against her judgment"
  response_family: ["tests the rival's claims with questions", "wishes her harm inwardly", "blurts a warning", "lets the tear be seen"]
  excludes: ["claiming to be free of jealousy", "warning in a calm and generous speech", "attacking the third girl"]
  counterconditions: ["Raw grief (Y3V01): the warning fails and is partly meant to discourage", "The rival gives her no opening"]
  alternatives: ["Wish to remove a competitor", "Indirect speech to her earlier self"]
  characteristic_error: "Speaks when the hearer has already turned away"
  relationship_scope: "Ichinose"
  mode: ACUTE_STRESS
  support_class: BOUNDED_EXTRAPOLATION
  maturity: OBSERVED
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y3V05 shouted warning"]
  evidence: ["COTE:Y3V05:spine15:para0240-para0264"]
  counterevidence: ["COTE:Y3V01:spine18:para0110-para0118"]
  disconfirmed_by: "In a like case she stays silent and enjoys the result"
  span: {valid_from: "Y3V05", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
  tests: []
- id: R10
  revises: null
  trigger: "News that Ayanokoji has favoured another girl, after the separation"
  appraisal: "It bothers me, and it is his to decide"
  competing_priorities: ["M03", "the line she has drawn"]
  winning_priority: "His freedom to choose"
  response_family: ["admits being bothered", "declines to complain to him or the girl", "says probably when asked if she loves him", "seeks to talk with someone who shares it"]
  excludes: ["claiming indifference", "confronting Shiina", "asking him to return"]
  counterconditions: ["Direct contact with him, which the text has not tested", "Early Y3V01"]
  alternatives: ["A creditable pose before a rival"]
  characteristic_error: "UNKNOWN"
  relationship_scope: "Ayanokoji and girls near him"
  mode: MIXED
  support_class: BOUNDED_EXTRAPOLATION
  maturity: OBSERVED
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y3V05 conversation with Ichinose"]
  evidence: ["COTE:Y3V05:spine15:para0097-para0118"]
  counterevidence: ["COTE:Y3V01:spine18:para0064-para0097", "COTE:Y3V05:spine15:para0172-para0177"]
  disconfirmed_by: "She intervenes between him and another girl for her own sake"
  span: {valid_from: "Y3V05", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
  tests: []
- id: R11
  revises: null
  trigger: "Relaxed time with a trusted person, a gift, food, or a small success"
  appraisal: "I am liked, so I may be impossible"
  competing_priorities: ["M05", "showing gratitude"]
  winning_priority: "Play"
  response_family: ["mock grandeur", "scores or quizzes the other", "asks for more", "mixes up an idiom", "says that she is happy, then is embarrassed"]
  excludes: ["solemn thanks at length", "false modesty about her looks"]
  counterconditions: ["She has recently hurt the person", "Ayanokoji's silence is unexplained"]
  alternatives: ["Covering embarrassment"]
  characteristic_error: "Hides real gratitude too well"
  relationship_scope: "Ayanokoji, Sato, from Y3V02 Horikita"
  mode: ORDINARY_DOMINANT
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y1V09 Valentine quiz", "Y1V11 necklace", "Y2V01 capable remark", "Y3V02 adviser remark"]
  evidence: ["COTE:Y1V09:spine15:para0235-para0264", "COTE:Y1V11:spine14:para0285-para0334", "COTE:Y2V01:spine15:para0245", "COTE:Y3V02:spine14:para0412"]
  counterevidence: ["COTE:Y2V09.5:spine16:para0109"]
  disconfirmed_by: "A run of relaxed scenes in which she is grave and self-effacing"
  span: {valid_from: "Y1V09", valid_until: null, closed_by: null, evidence_through: "Y3V02"}
  tests: []
- id: R12
  revises: null
  trigger: "Water, cornering, blows or a raised phone recall the bullying"
  appraisal: "It has come back"
  competing_priorities: ["M01", "M02"]
  winning_priority: "None at first; the body decides"
  response_family: ["breath fails", "slaps away help", "brief fight, then surrender", "hides it from friends afterwards"]
  excludes: ["composed negotiation at the peak", "explaining to onlookers why it strikes her so hard"]
  counterconditions: ["She has had time to reason beforehand (Y1V07 spine28)", "After Y2V07 the reaction may be weaker; not tested"]
  alternatives: ["Ordinary fear of violence"]
  characteristic_error: "Rejects the person trying to help"
  relationship_scope: general
  mode: ACUTE_STRESS
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y1V04 stairwell", "Y1V04 deck", "Y1V07 roof"]
  evidence: ["COTE:Y1V04:spine29:para0001-para0035", "COTE:Y1V04:spine29:para0421-para0482", "COTE:Y1V07:spine30:para0063-para0114"]
  counterevidence: ["COTE:Y1V07:spine28:para0273-para0283", "COTE:Y1V04:spine19:para0340-para0343", "COTE:Y1V04:spine29:para0011", "COTE:Y2V07:spine18:para0244"]
  disconfirmed_by: "The same stimulus is met calmly without preparation in Year 1"
  span: {valid_from: "Y1V04", valid_until: null, closed_by: null, evidence_through: "Y2V07"}
  tests: []
knowledge:
- {id: K01, proposition: "Ayanokoji arranged the attack on the ship", state: knows, route: "Ryuen on the roof; confirmed by Ayanokoji", from: "Y1V07", false_belief: "Until Y1V07 she thought that he had only exploited it", evidence: ["COTE:Y1V07:spine32:para0125-para0161", "COTE:Y1V07:spine39:para0012-para0026"], span: {valid_from: "Y1V07", valid_until: null, closed_by: null, evidence_through: "Y1V07"}}
- {id: K02, proposition: "He treats people as tools", state: knows, route: "Observation and experience", from: "Y1V07.5", false_belief: null, evidence: ["COTE:Y1V07.5:spine14:para1089"], span: {valid_from: "Y1V07.5", valid_until: null, closed_by: null, evidence_through: "Y1V07.5"}}
- {id: K03, proposition: "The romance was planned to end and served his purposes too", state: infers, route: "Her own inference at the parting", from: "Y2V12.5", false_belief: "During Year 2 she hoped that effort would secure his love", evidence: ["COTE:Y2V12.5:spine16:para0311-para0323"], span: {valid_from: "Y2V12.5", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}}
- {id: K04, proposition: "His origin and upbringing", state: does_not_know, route: "She asked and got no straight answer", from: "Y3V02", false_belief: null, evidence: ["COTE:Y3V02:spine19:para0039-para0041", "COTE:Y2V06:spine15:para0409-para0412"], span: {valid_from: "Y2V06", valid_until: null, closed_by: null, evidence_through: "Y3V02"}}
- {id: K05, proposition: "He encouraged Sato to be her support after the parting", state: does_not_know, route: "No disclosure found", from: "Y2V09.5", false_belief: null, evidence: ["COTE:Y2V09.5:spine15:para0733-para0770"], span: {valid_from: "Y2V09.5", valid_until: null, closed_by: null, evidence_through: "Y2V09.5"}}
- {id: K06, proposition: "He loves Shiina Hiyori", state: believes, route: "Inference from the risk he took in Y3V05", from: "Y3V05", false_belief: "UNKNOWN: unverified at the boundary", evidence: ["COTE:Y3V05:spine15:para0172-para0177"], span: {valid_from: "Y3V05", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {id: K07, proposition: "Ichinose loves Ayanokoji and, from Y3V05, wants to be chosen", state: knows, route: "Ichinose tells her", from: "Y3V01", false_belief: null, evidence: ["COTE:Y3V01:spine18:para0136-para0137", "COTE:Y3V05:spine15:para0193-para0199"], span: {valid_from: "Y3V01", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {id: K08, proposition: "Ayanokoji helps Ichinose's class against her own", state: infers, route: "Her reading of results and of him", from: "Y3V02", false_belief: null, evidence: ["COTE:Y3V02:spine14:para0428-para0445"], span: {valid_from: "Y3V02", valid_until: null, closed_by: null, evidence_through: "Y3V02"}}
relationships:
- {id: D01, toward: COTE_CHAR_AYANOKOJI_KIYOTAKA, trust: "Fear and forced reliance from Y1V04; near-total trust in Year 2; from Y3V01 love with a boundary", leverage_and_dependence: "Until Y2V12.5: he held her secret and her safety; she held his identity and knew him best", disclosure: "Until Y2V12.5: she tells nearly all; he tells almost nothing", refusal_capacity: "Low while together; not tested face to face since", modifies: [R03, R04, R07, R10], span: {valid_from: "Y1V04", valid_until: null, closed_by: null, evidence_through: "Y3V05"}, evidence: ["COTE:Y1V04:spine31:para0002-para0094", "COTE:Y2V06:spine15:para0405-para0412", "COTE:Y2V12.5:spine16:para0324-para0393", "COTE:Y3V05:spine15:para0097-para0118"]}
- {id: D02, toward: COTE_CHAR_SATO_MAYA, trust: "High", leverage_and_dependence: "Mutual; Kei feels she receives more", disclosure: "Told of the romance in Y2V01, of the past in Y2V07; not told all of Ayanokoji's secrets", refusal_capacity: "Normal; Kei can decline her offers", modifies: [R01, R05, R06], span: {valid_from: "Y1V07.5", valid_until: null, closed_by: null, evidence_through: "Y3V01"}, evidence: ["COTE:Y2V01:spine15:para0942-para0985", "COTE:Y2V07:spine18:para0244", "COTE:Y2V09.5:spine15:para0566-para0571", "COTE:Y3V01:spine19:para0190"]}
- {id: D03, toward: COTE_CHAR_HIRATA_YOSUKE, trust: "Trusts his goodness, not his willingness to fight for her alone", leverage_and_dependence: "Contract of protection in Year 1, goodwill by Y2V08", disclosure: "First told of the bullying, with an inflated length", refusal_capacity: "High; she ends the arrangement in anger once", modifies: [R01], span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y2V08"}, evidence: ["COTE:Y1V03:spine33:para0255", "COTE:Y1V04:spine29:para0181-para0213", "COTE:Y1V07.5:spine14:para1126", "COTE:Y2V08:spine13:para0054-para0055"]}
- {id: D04, toward: COTE_CHAR_HORIKITA_SUZUNE, trust: "Rivalry in Y1V03; chosen confidence from Y3V01", leverage_and_dependence: "From Y3V01: balanced; shared loss and shared opponent", disclosure: "From Y3V01: past, false romance and Ayanokoji's arrangement told; who ended the romance withheld in words only", refusal_capacity: "High; she says when she cannot answer", modifies: [R05, R08, R11], span: {valid_from: "Y1V03", valid_until: null, closed_by: null, evidence_through: "Y3V03"}, evidence: ["COTE:Y1V03:spine43:para0131-para0140", "COTE:Y3V01:spine19:para0126-para0199", "COTE:Y3V02:spine14:para0398-para0452", "COTE:Y3V03:spine19:para0319-para0347"]}
- {id: D05, toward: COTE_CHAR_ICHINOSE_HONAMI, trust: "Respects her honesty; does not trust her calm", leverage_and_dependence: "None formal; Ichinose refused her help in Y3V01", disclosure: "In Y3V05 admits lingering love; does not say she was the one left", refusal_capacity: "High", modifies: [R09, R10], span: {valid_from: "Y2V09", valid_until: null, closed_by: null, evidence_through: "Y3V05"}, evidence: ["COTE:Y2V10:spine17:para0192-para0212", "COTE:Y3V01:spine18:para0060-para0175", "COTE:Y3V05:spine15:para0095-para0264"]}
- {id: D06, toward: COTE_CHAR_SHINOHARA_SATSUKI, trust: "Companionable; from Y2V05 damaged by Kei's mockery", leverage_and_dependence: "Peer", disclosure: "None", refusal_capacity: "Normal", modifies: [R02, R06], span: {valid_from: "Y1V01", valid_until: "Y3V04", closed_by: "Y3V04: Shinohara's expulsion", evidence_through: "Y3V05"}, evidence: ["COTE:Y2V06:spine13:para0120-para0136", "COTE:Y2V07:spine11:para0446", "COTE:Y3V05:spine13:para0027-para0034"]}
- {id: D07, toward: COTE_CHAR_KUSHIDA_KIKYO, trust: "Easy early, broken by the leak in Y2V05, workable in Year 3", leverage_and_dependence: "Kushida once held gossip about her", disclosure: "None shown since", refusal_capacity: "High", modifies: [R02], span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y3V05"}, evidence: ["COTE:Y1V01:spine25:para0225-para0231", "COTE:Y2V06:spine13:para0169", "COTE:Y3V05:spine13:para0118-para0132"]}
- {id: D08, toward: COTE_CHAR_RYUEN_KAKERU, trust: "None; wary", leverage_and_dependence: "He knows her past", disclosure: "Extracted", refusal_capacity: "Proved on the roof", modifies: [R03, R12], span: {valid_from: "Y1V07", valid_until: null, closed_by: null, evidence_through: "Y1V08"}, evidence: ["COTE:Y1V07:spine32:para0198-para0228", "COTE:Y1V08:spine13:para0129-para0135"]}
- {id: D09, toward: COTE_CHAR_ISHIZAKI_DAICHI, trust: "Low; blame ended without forgiveness", leverage_and_dependence: "Tolerated as Ayanokoji's friend", disclosure: "None", refusal_capacity: "High", modifies: [R06], span: {valid_from: "Y2V06", valid_until: null, closed_by: null, evidence_through: "Y2V07"}, evidence: ["COTE:Y2V06:spine15:para0428-para0478", "COTE:Y2V07:spine14:para0280-para0286"]}
ordinary_life:
- {id: P01, item: "Clothes, accessories, looks", category: EXPLICIT_PREFERENCE, audience_and_constraint: "Kept up alone as well as in company", occurrences: ["Y1V01", "Y1V02", "Y1V04.5", "Y1V11", "Y2V09.5"], evidence: ["COTE:Y1V02:spine22:para0019-para0022", "COTE:Y1V04.5:spine27:para0014-para0027"], span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y2V09.5"}}
- {id: P02, item: "Bread over rice", category: EXPLICIT_PREFERENCE, audience_and_constraint: "Casual talk with Ayanokoji, Hirata and others", occurrences: ["Y2V05"], evidence: ["COTE:Y2V05:spine12:para0478-para0481"], span: {valid_from: "Y2V05", valid_until: null, closed_by: null, evidence_through: "Y2V05"}}
- {id: P03, item: "Popcorn half salt, half caramel; middle seats; arriving early", category: SITUATIONAL_CHOICE, audience_and_constraint: "Date with Ayanokoji", occurrences: ["Y2V12.5"], evidence: ["COTE:Y2V12.5:spine16:para0011-para0014", "COTE:Y2V12.5:spine16:para0078-para0086"], span: {valid_from: "Y2V12.5", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}}
- {id: P04, item: "Omelette rice with much ketchup; rarely cooks", category: SITUATIONAL_CHOICE, audience_and_constraint: "Ayanokoji cooks", occurrences: ["Y2V06"], evidence: ["COTE:Y2V06:spine13:para0075-para0080"], span: {valid_from: "Y2V06", valid_until: null, closed_by: null, evidence_through: "Y2V06"}}
- {id: P05, item: "Avoids swimming and shared changing rooms", category: IMPOSED_CONDUCT, audience_and_constraint: "The scar; relaxed by Y2V08", occurrences: ["Y1V04.5 park bench", "Y1V04.5 pool"], evidence: ["COTE:Y1V04.5:spine27:para0060-para0065", "COTE:Y1V04.5:spine29:para0397-para0403", "COTE:Y2V08:spine14:para0795-para0796"], span: {valid_from: "Y1V01", valid_until: "Y2V08", closed_by: "Y2V08: Bathes with other girls", evidence_through: "Y2V08"}}
- {id: P06, item: "Study", category: ACCOMMODATION, audience_and_constraint: "To avoid expulsion and to be with Ayanokoji", occurrences: ["Y1V09", "Y2V01", "Y2V08", "Y2V09"], evidence: ["COTE:Y1V09:spine15:para0192-para0205", "COTE:Y2V01:spine15:para0536-para0585", "COTE:Y2V08:spine12:para0056"], span: {valid_from: "Y1V09", valid_until: null, closed_by: null, evidence_through: "Y2V09"}}
- {id: P07, item: "Quizzes, spying games, teasing by score", category: REPEATED_VOLUNTARY_CHOICE, audience_and_constraint: "People she likes", occurrences: ["Y1V09", "Y1V11", "Y2V09", "Y3V02"], evidence: ["COTE:Y1V09:spine15:para0235-para0264", "COTE:Y1V11:spine14:para0320-para0330", "COTE:Y2V09:spine14:para0717-para0729", "COTE:Y3V02:spine19:para0057-para0059"], span: {valid_from: "Y1V09", valid_until: null, closed_by: null, evidence_through: "Y3V02"}}
- {id: P08, item: "Outings with girlfriends, karaoke, shopping mall", category: REPEATED_VOLUNTARY_CHOICE, audience_and_constraint: "Points permitting", occurrences: ["Y1V06", "Y2V07", "Y2V09.5"], evidence: ["COTE:Y1V06:spine15:para0599-para0625", "COTE:Y2V07:spine12:para0013-para0019", "COTE:Y2V09.5:spine15:para0264-para0286"], span: {valid_from: "Y1V06", valid_until: null, closed_by: null, evidence_through: "Y2V09.5"}}
- {id: P09, item: "Books, temples and cultural sights", category: EXPLICIT_PREFERENCE, audience_and_constraint: "Dislike, stated without embarrassment", occurrences: ["Y2V08", "Y2V09.5"], evidence: ["COTE:Y2V08:spine12:para0015-para0018", "COTE:Y2V09.5:spine17:para0025"], span: {valid_from: "Y2V08", valid_until: null, closed_by: null, evidence_through: "Y2V09.5"}}
written_speech:
- {id: V01, recipient_or_mode: "Friends and classmates", self_reference: "あたし", address: "Surname with さん or くん; given name with ちゃん for Sato from Y2V07", register: "Quick, colloquial, contracted; questions as objections", under_stress: "Laughs, gets lighter", would_be_wrong: ["Formal explanation", "Learned vocabulary", "Correct classical idioms every time"], voice_coverage: A, voice_permission: VOICE_REALIZATION_BOUNDED, evidence: ["COTE:Y1V06:spine15:para0599-para0607", "COTE:Y2V04.5:spine14:para0640-para0749", "COTE:Y3V02:spine19:para0018-para0059"], span: {valid_from: "Y1V06", valid_until: null, closed_by: null, evidence_through: "Y3V02"}}
- {id: V02, recipient_or_mode: "Ayanokoji, Year 1 to Year 2", self_reference: "あたし", address: "あんた, then 清隆, with あんた returning in irritation or affection", register: "Retort, mock grandeur, sudden plain affection", under_stress: "Stammers, repeats, asks to be reassured", would_be_wrong: ["綾小路くん in private during the romance", "Calm ultimatum"], voice_coverage: A, voice_permission: VOICE_REALIZATION_BOUNDED, evidence: ["COTE:Y1V04.5:spine27:para0043-para0052", "COTE:Y1V07:spine20:para0237", "COTE:Y2V04.5:spine16:para0137", "COTE:Y2V06:spine13:para0164", "COTE:Y2V12:spine12:para0200-para0233"], span: {valid_from: "Y1V04.5", valid_until: "Y2V12.5", closed_by: "Y2V12.5: Separation", evidence_through: "Y2V12"}}
- {id: V03, recipient_or_mode: "Speaking of him in Year 3", self_reference: "あたし", address: "綾小路くん, with slips corrected", register: "Plain, slightly halting, honest about limits", under_stress: "Trailing sentences", would_be_wrong: ["Unmarked use of 清隆", "Claims to be over him"], voice_coverage: A, voice_permission: VOICE_REALIZATION_BOUNDED, evidence: ["COTE:Y3V01:spine19:para0187", "COTE:Y3V02:spine19:para0035-para0037", "COTE:Y3V05:spine15:para0097-para0118"], span: {valid_from: "Y3V01", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {id: V04, recipient_or_mode: "Enemies", self_reference: "あたし", address: "あんた", register: "Logical, clipped, scornful", under_stress: "Speech breaks off when the past is touched", would_be_wrong: ["Pleading early", "Philosophical defiance"], voice_coverage: B, voice_permission: VOICE_REALIZATION_BOUNDED, evidence: ["COTE:Y1V07:spine28:para0263-para0283", "COTE:Y1V07:spine32:para0198-para0218"], span: {valid_from: "Y1V07", valid_until: null, closed_by: null, evidence_through: "Y1V07"}}
- {id: V05, recipient_or_mode: "Interior", self_reference: "あたし; 私 in the Y1V04 monologue and once on the roof", address: "Given names or あいつ for Ayanokoji", register: "Self-interrupting, quick to accuse herself", under_stress: "Short sentences, bodily sensation", would_be_wrong: ["Long abstract analysis"], voice_coverage: A, voice_permission: VOICE_REALIZATION_BOUNDED, evidence: ["COTE:Y1V04:spine11:para0006-para0029", "COTE:Y1V07:spine32:para0224", "COTE:Y1V07.5:spine11:para0040-para0060", "COTE:Y2V12.5:spine16:para0305-para0393"], span: {valid_from: "Y1V04", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}}
abilities:
- {id: A01, capacity: "Reading moods, relations and motives", demonstrated: "Recites class relations, reads a glance, names Horikita's and Ichinose's hidden feelings", limits: "Discounts readings that threaten her own happiness", willingness: "On request in Years 1 and 2; volunteered in Year 3", evidence: ["COTE:Y1V05:spine18:para0163-para0206", "COTE:Y1V11:spine14:para0224-para0229", "COTE:Y3V01:spine19:para0162-para0176", "COTE:Y3V05:spine15:para0213-para0227"], span: {valid_from: "Y1V05", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {id: A02, capacity: "Social staging and improvised deception", demonstrated: "Changing-room operation, classroom diversion, lie to Hashimoto", limits: "Fails with Sato and under bodily reminder of the past", willingness: "High when she trusts the person who asks", evidence: ["COTE:Y1V04.5:spine35:para0062-para0088", "COTE:Y2V02:spine11:para0053-para0067", "COTE:Y1V09:spine16:para0147-para0221"], span: {valid_from: "Y1V04.5", valid_until: null, closed_by: null, evidence_through: "Y2V02"}}
- {id: A03, capacity: "Practical inference", demonstrated: "Argument with Ryuen, expulsion of Maezono, link between two classes", limits: "Calls it guesswork; no command of overall strategy shown", willingness: "Hesitant until invited", evidence: ["COTE:Y1V07:spine28:para0273-para0283", "COTE:Y2V12.5:spine16:para0107-para0120", "COTE:Y3V02:spine14:para0428-para0448"], span: {valid_from: "Y1V07", valid_until: null, closed_by: null, evidence_through: "Y3V02"}}
- {id: A04, capacity: "Study and sport", demonstrated: "Very low in study in Y1V11; about average by Y2V08", limits: "Says that she is good at neither", willingness: "Low unless in company or danger", evidence: ["COTE:Y1V11:spine14:para0239", "COTE:Y2V01:spine15:para0589-para0593", "COTE:Y2V08:spine12:para0056"], span: {valid_from: "Y1V11", valid_until: null, closed_by: null, evidence_through: "Y2V08"}}
stress:
- {load: "Physical recall of bullying", observed_change: "Breathing fails, pushes help away, then submits", recovery: "Bravado within a short time; true relief only with a trusted person", singular: false, evidence: ["COTE:Y1V04:spine29:para0001-para0035", "COTE:Y1V07:spine39:para0014-para0016"], span: {valid_from: "Y1V04", valid_until: null, closed_by: null, evidence_through: "Y1V07"}}
- {load: "Being named repeatedly by Ichinose's class in the Y2V10 exam", observed_change: "Cries out before her class that she is being targeted, looks away from the screen, repeats that she does not understand why", recovery: "Brief relief at a correct answer; otherwise carried by Horikita's protection", singular: true, evidence: ["COTE:Y2V10:spine16:para0759-para0765", "COTE:Y2V10:spine16:para0778-para0779", "COTE:Y2V10:spine16:para1052-para1068"], span: {valid_from: "Y2V10", valid_until: null, closed_by: null, evidence_through: "Y2V10"}}
- {load: "Estrangement from Ayanokoji in Y2V09", observed_change: "Low spirits, self-blame, still studies and socialises", recovery: "Sato's care, then his apology", singular: true, evidence: ["COTE:Y2V09:spine18:para0050-para0105", "COTE:Y2V09.5:spine15:para0264-para0286", "COTE:Y2V09.5:spine16:para0081-para0126"], span: {valid_from: "Y2V09", valid_until: null, closed_by: null, evidence_through: "Y2V09.5"}}
- {load: "Separation", observed_change: "Composure before him at the parting, collapse alone, weeks without laughter, nausea; in early Y3V01 the sight of him halts her, she wants to pass with a light greeting and cannot bring herself to it, and she reads in his eyes that he has no regret", recovery: "Partial, supported by companions according to the narrator, with Horikita the first shown; feeling remains in Y3V05", singular: true, evidence: ["COTE:Y3V05:spine15:para0033", "COTE:Y2V12.5:spine16:para0333-para0393", "COTE:Y3V01:spine18:para0009-para0012", "COTE:Y3V01:spine18:para0180-para0181", "COTE:Y3V05:spine15:para0102-para0118", "COTE:Y3V01:spine18:para0013 to COTE:Y3V01:spine18:para0022"], span: {valid_from: "Y2V12.5", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
negative_constraints:
- {id: N01, unlikely: "Reveals another's secret to an enemy to save herself", basis: REFUSAL, scope: "Demonstrated for Ayanokoji", evidence: ["COTE:Y1V07:spine32:para0198-para0228"], span: {valid_from: "Y1V07", valid_until: null, closed_by: null, evidence_through: "Y1V07"}}
- {id: N02, unlikely: "Accepts an apology simply because it is offered", basis: REFUSAL, scope: "Those who tormented her", evidence: ["COTE:Y2V06:spine15:para0460-para0478"], span: {valid_from: "Y2V06", valid_until: null, closed_by: null, evidence_through: "Y2V06"}}
- {id: N03, unlikely: "Displays or jokes about the scar", basis: AVERSION, scope: "All audiences", evidence: ["COTE:Y1V04.5:spine27:para0072-para0074", "COTE:Y1V04.5:spine29:para0397-para0403"], span: {valid_from: "Y1V04.5", valid_until: null, closed_by: null, evidence_through: "Y1V04.5"}}
- {id: N04, unlikely: "Bows to people who are bullying her to calm the matter", basis: REFUSAL, scope: "Year 1, before violence begins; once it does she begs (Y1V04 spine29 para0471-0474, Y1V07 spine32 para0040)", evidence: ["COTE:Y1V04:spine29:para0201-para0202"], span: {valid_from: "Y1V04", valid_until: "Y1V11.5", closed_by: "Y1V11.5: Year 1 scope; not tested later", evidence_through: "Y1V07"}}
- {id: N05, unlikely: "Attacks a girl Ayanokoji favours after the separation", basis: REFUSAL, scope: "Y3V05, stated of Shiina", evidence: ["COTE:Y3V05:spine15:para0099"], span: {valid_from: "Y3V05", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {id: N06, unlikely: "Tells classmates in general that he left her", basis: REPEATED_CHOICE_AGAINST, scope: "Year 3; Horikita guesses", evidence: ["COTE:Y3V01:spine18:para0109-para0110", "COTE:Y3V01:spine19:para0143"], span: {valid_from: "Y3V01", valid_until: null, closed_by: null, evidence_through: "Y3V01"}}
- {id: N07, unlikely: "Lets peers see her in a dowdy but safe outfit; she may wear one and hide it", basis: AVERSION, scope: "When seen by peers", evidence: ["COTE:Y1V04.5:spine29:para0401-para0403", "COTE:Y1V04.5:spine31:para0015-para0018"], span: {valid_from: "Y1V04.5", valid_until: null, closed_by: null, evidence_through: "Y1V04.5"}}
counterexamples:
- {id: X01, against: R03, conduct: "Submits completely to Ayanokoji's threat", resolution: "He already held the proof and she was broken from the attack; pride needs some secret left to keep", evidence: ["COTE:Y1V04:spine31:para0012-para0034"], span: {valid_from: "Y1V04", valid_until: "Y1V04", closed_by: "Y1V04: Single event", evidence_through: "Y1V04"}}
- {id: X02, against: R01, conduct: "Tells Sato the truth when asked directly", resolution: "Friendship outranks the mask when the friend refuses the lie", evidence: ["COTE:Y2V01:spine15:para0942-para0958"], span: {valid_from: "Y2V01", valid_until: null, closed_by: null, evidence_through: "Y2V01"}}
- {id: X03, against: "Control of being seen", conduct: "Flaunts the romance and weeps openly over a gift", resolution: "When she feels chosen she wants to be seen", evidence: ["COTE:Y2V05:spine12:para0229-para0246", "COTE:Y2V09.5:spine16:para0109"], span: {valid_from: "Y2V05", valid_until: null, closed_by: null, evidence_through: "Y2V09.5"}}
- {id: X04, against: "Growth in fellow-feeling", conduct: "Accepts Sakura's expulsion because Ayanokoji cannot be wrong", resolution: "Unresolved; loyalty to him suspends judgment", evidence: ["COTE:Y2V06:spine13:para0169"], span: {valid_from: "Y2V06", valid_until: null, closed_by: null, evidence_through: "Y2V06"}}
- {id: X05, against: "Recovered independence", conduct: "Keeps his cover story as the meaning of her existence; cries over him in Y3V05", resolution: "Recovery is partial and must not be announced", evidence: ["COTE:Y3V01:spine19:para0143", "COTE:Y3V05:spine15:para0172-para0177"], span: {valid_from: "Y3V01", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
scenario_permissions:
- {domain: "Canonical encounter through Y3V05", permission: PORTABLE_BOUNDED, voice_permission: VOICE_REALIZATION_BOUNDED, reason: "Broad scenes, direct interior and distinct voice", span: {valid_from: "Y3V05", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {domain: "Ordinary social life", permission: PORTABLE_BOUNDED, voice_permission: VOICE_REALIZATION_BOUNDED, reason: "Many low-stakes scenes with several partners", span: {valid_from: "Y3V05", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {domain: "High-stakes strategy", permission: CONTEXT_ANCHORED, voice_permission: VOICE_REGISTER_ONLY, reason: "Strong as agent and reader of people; untested as planner", span: {valid_from: "Y3V05", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {domain: "Friendship and conflict among girls", permission: PORTABLE_BOUNDED, voice_permission: VOICE_REALIZATION_BOUNDED, reason: "Sato, Shinohara, Horikita and Ichinose give varied cases", span: {valid_from: "Y3V05", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {domain: "Intimate or romantic", permission: STRUCTURAL_ONLY, voice_permission: VOICE_PARAPHRASE_ONLY, reason: "Students; depicted boundary only. The Y1V04 coercion is never to be recast as romance", span: {valid_from: "Y3V05", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {domain: "Reunion with Ayanokoji after Y3V05", permission: ABSTAIN_CHARACTER_SPECIFIC, voice_permission: VOICE_ABSTAIN, reason: "No direct conversation between them after the parting gives evidence of how she would act", span: {valid_from: "Y3V05", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {domain: "Cross-setting transfer", permission: CONTEXT_ANCHORED, voice_permission: VOICE_PARAPHRASE_ONLY, reason: "Needs an equivalent of rank, exposure and a trusted audience", span: {valid_from: "Y3V05", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
abstention:
- {question: "How she received the scar and from whom", missing_evidence: "Never narrated", gate: null, would_resolve: "Her own account", span: {valid_from: "Y3V05", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {question: "What her parents are like and what they knew", missing_evidence: "One passing mention at Y2V06", gate: null, would_resolve: "A family scene", span: {valid_from: "Y3V05", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {question: "What she now thinks of the Year 1 coercion", missing_evidence: "She forgives him in thought after the roof but never discusses the ship corridor", gate: null, would_resolve: "Direct reflection on that event", span: {valid_from: "Y3V05", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {question: "Whether she would take him back", missing_evidence: "Love remains; no offer has been made", gate: null, would_resolve: "A direct meeting", span: {valid_from: "Y3V05", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {question: "How much of her Year 3 composure is recovery", missing_evidence: "Performance and recovery look alike from outside", gate: null, would_resolve: "Interior evidence while alone after Y3V05", span: {valid_from: "Y3V05", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {question: "What Shinohara's expulsion meant to her", missing_evidence: "Only collective silence is reported", gate: null, would_resolve: "Her interior or a talk with Matsushita", span: {valid_from: "Y3V05", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {question: "Her plans after graduation", missing_evidence: "None found", gate: null, would_resolve: "A statement of aims", span: {valid_from: "Y3V05", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
```

The rules are inferences from the scenes cited, and none has been tested outside them. R09 and R10 rest on one scene each. A strong rival holds that R03 at the parting and much of Year 3 are still performances for Ayanokōji; the monograph sets out that case and the reasons for not adopting it whole.
