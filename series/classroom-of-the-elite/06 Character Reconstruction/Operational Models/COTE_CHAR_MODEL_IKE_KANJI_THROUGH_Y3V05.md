---
title: "Ike Kanji: reconstruction model through Year 3 Volume 5"
series: "Classroom of the Elite / ようこそ実力至上主義の教室へ"
artifact_type: character_reconstruction_model
status: active_provisional
authority_state: accepted_at_boundary_Y3V05
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
character_id: COTE_CHAR_IKE_KANJI
source_boundary: Y3V05
model_version: '1.0'
basis_commit: 7e748fb0688baec7d2b4a1b2f84ee46babbae1cb
calibration: NOT_CALIBRATED_BEYOND_Y2SL
validation_status: "Reviewed against the source by a non-author; sealed probe results and limits in COTE_CHARACTER_VALIDATION_RECORD.md"
do_not_use_as_literary_evidence: true
created_at: '2026-12-22'
---

# Ike Kanji: operational model

Ike Kanji is a student of the class led by Horikita Suzune and the boyfriend of Shinohara Satsuki from the summer of Year 2. The model's main selector is what is at stake for him. Where nothing depends on his words he talks at once; where something does, he jokes, insults, stalls or falls silent, and his care or skill shows first in action. A second selector is who is doing wrong: he fights outsiders and yields to those he loves. `@Y3V05` holds only reports about him.

```yaml
identity:
  character_id: COTE_CHAR_IKE_KANJI
  names: {ja: "池寛治", romanized: "Ike Kanji", aliases: ["池", "寛治", "池くん", "寛治くん"]}
  registry_entity_id: null
  monograph: "../../05 Character Monographs/COTE_CHAR_MONOGRAPH_IKE_KANJI_THROUGH_Y3V05.md"
source_boundary:
  admitted_through: Y3V05
  excluded: ["Y1FF and Y2SL guidebooks: not in the text set and not used", "池 as the noun 'pond' and inside words such as 電池", "Y3V05 contains reports about him and no scene of his"]
  inspection_lanes: [TEXT]
  interior_access: "Long self-disclosures in Y2V03 spine15 and Y1V11.5 spine13; brief narrated feeling in Y3V04 spine17; otherwise attribution, mostly by Ayanokōji Kiyotaka"
  analyst_exposure: "Y3V05 text searched by name; all named scenes read"
envelope:
  behavioral_breadth: robust
  temporal_continuity: robust
  relationship_coverage: specific_deep
  motive_access: direct
  ordinary_life: present
  stress: present
  written_voice: unprofiled
  negative_constraints: strong
states:
- id: S-Y1
  selector: "@Y1"
  polity: "POLITY-HORIKITA (Class D; the class before Horikita Suzune's leadership was settled)"
  role: "Loud member of the trio with Sudō Ken and Yamauchi Haruki; informal camping expert on the first island"
  self_conception: "A fun fellow who always scrapes through; by Y1V11.5, someone who may be expelled next"
  dominant_tensions: ["Wish for a girlfriend against hiding whom he likes", "Dislike of effort against fear of being left behind"]
  changes_from_prior:
  - {what: "Declares he will work harder after Yamauchi's expulsion and Sudō's progress", change_cause: CONTEXT, evidence: ["COTE:Y1V11.5:spine13:para0091 to COTE:Y1V11.5:spine13:para0108"]}
  span: {valid_from: "Y1V01", valid_until: "Y1V11.5", closed_by: "Y2V01", evidence_through: "Y1V11.5"}
- id: S-Y2
  selector: "@Y2"
  polity: "POLITY-HORIKITA (from Class D upward during the year)"
  role: "Shinohara Satsuki's boyfriend from the second island exam onward; popular low performer; in Y2V10 proposes an idea"
  self_conception: "In Y2V03: ashamed of having pretended; from Y2V04.5: a proud boyfriend and an unsteady student"
  dominant_tensions: ["Fear of answer against fear of losing her", "Wish to contribute against thin preparation"]
  changes_from_prior:
  - {what: "Admits his love to friends, then says to Shinohara that he does not want her expelled", change_cause: DEVELOPMENT, evidence: ["COTE:Y2V03:spine15:para0371 to COTE:Y2V03:spine15:para0407", "COTE:Y2V03:spine17:para0544 to COTE:Y2V03:spine17:para0555"]}
  - {what: "His old insults are shown to have been partly pretence", change_cause: REVEALED_NOT_NEW, evidence: ["COTE:Y2V03:spine15:para0389 to COTE:Y2V03:spine15:para0407"]}
  - {what: "Presents an exam strategy to classmates and takes its refutation without resentment", change_cause: DEVELOPMENT, evidence: ["COTE:Y2V10:spine14:para0062 to COTE:Y2V10:spine14:para0139"]}
  span: {valid_from: "Y2V01", valid_until: "Y2V12.5", closed_by: "Y3V01", evidence_through: "Y2V12.5"}
- id: S-Y3V04
  selector: "@Y3V04"
  polity: "POLITY-HORIKITA (Class A)"
  role: "In Y3V04: member of the mixed exam group with Shinohara, Kushida Kikyō and Wang Mei-Yu"
  self_conception: "In Y3V04: Satsuki's defender and a loyal Class A member; uneasy about what she does to Kushida"
  dominant_tensions: ["In Y3V04: loyalty to Shinohara against pity for and attraction to Kushida", "From Y3V02: resentment of Ayanokōji Kiyotaka against need to cooperate"]
  changes_from_prior:
  - {what: "Hostile and suspicious toward Ayanokōji after the transfer", change_cause: CONTEXT, evidence: ["COTE:Y3V02:spine15:para0249 to COTE:Y3V02:spine15:para0272"]}
  - {what: "Public loyalty and private objection to Shinohara diverge", change_cause: RELATIONSHIP, evidence: ["COTE:Y3V04:spine16:para0307", "COTE:Y3V04:spine17:para0187"]}
  span: {valid_from: "Y3V01", valid_until: "Y3V04", closed_by: "Y3V05", evidence_through: "Y3V04"}
- id: S-Y3V05
  selector: "@Y3V05"
  polity: "POLITY-HORIKITA (Class A)"
  role: "Absent; in bed with fever and exhaustion by others' report"
  self_conception: UNKNOWN
  dominant_tensions: ["LIMITATION: no speech or scene of his after Shinohara's expulsion"]
  changes_from_prior:
  - {what: "Collapse after Shinohara's expulsion, reported by Sudō", change_cause: CONTEXT, evidence: ["COTE:Y3V05:spine12:para0128"]}
  span: {valid_from: "Y3V05", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
history:
- {id: H01, event: "Childhood family camping, including misery at a dirty camp toilet", occurred: "before Y1V01", disclosed: "Y1V03", known_to_character: "throughout", evidence: ["COTE:Y1V03:spine17:para0526", "COTE:Y1V03:spine19:para0147"], span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y1V03"}}
- {id: H02, event: "Instigates filming of girls changing; recording obtained in part, foiled; no reckoning shown", occurred: "Y1V04.5", disclosed: "Y1V04.5", known_to_character: "Knows the attempt; not shown knowing who foiled it", evidence: ["COTE:Y1V04.5:spine33:para0028 to COTE:Y1V04.5:spine33:para0155"], span: {valid_from: "Y1V04.5", valid_until: null, closed_by: null, evidence_through: "Y1V04.5"}}
- {id: H03, event: "Yamauchi Haruki is expelled by class vote; Ike himself third in criticism votes", occurred: "Y1V10", disclosed: "Y1V10", known_to_character: "Y1V10", evidence: ["COTE:Y1V10:spine18:para0304 to COTE:Y1V10:spine18:para0313"], span: {valid_from: "Y1V10", valid_until: null, closed_by: null, evidence_through: "Y1V10"}}
- {id: H04, event: "Confesses to Shinohara on the way to the ship and is accepted; tells Komiya Kyōgo", occurred: "Y2V03-Y2V04.5", disclosed: "Y2V04.5", known_to_character: "as it happens", evidence: ["COTE:Y2V04.5:spine11:para0272 to COTE:Y2V04.5:spine11:para0290", "COTE:Y2V04.5:spine11:para0358 to COTE:Y2V04.5:spine11:para0396"], span: {valid_from: "Y2V04.5", valid_until: null, closed_by: null, evidence_through: "Y2V04.5"}}
- {id: H05, event: "Kushida publicly mocks Shinohara's looks and the couple", occurred: "Y2V05", disclosed: "Y2V05", known_to_character: "Y2V05", evidence: ["COTE:Y2V05:spine17:para0701 to COTE:Y2V05:spine17:para0712"], span: {valid_from: "Y2V05", valid_until: null, closed_by: null, evidence_through: "Y2V05"}}
- {id: H06, event: "Shinohara is expelled, falling just below him after dividing tokens with him", occurred: "Y3V04", disclosed: "Y3V04", known_to_character: "Knows the result; his understanding of the arithmetic is not shown", evidence: ["COTE:Y3V04:spine20:para0129 to COTE:Y3V04:spine20:para0135"], span: {valid_from: "Y3V04", valid_until: null, closed_by: null, evidence_through: "Y3V04"}}
motives:
- {id: M01, motive: "Keep Shinohara and be approved of by her", protected_interest: "The one person who chose him", basis: SELF_REPORT, yields_to: ["Momentary flattery by Kushida (Y3V04)", "Fear of saying it plainly"], span: {valid_from: "Y2V03", valid_until: null, closed_by: null, evidence_through: "Y3V04"}, evidence: ["COTE:Y2V03:spine15:para0371 to COTE:Y2V03:spine15:para0407", "COTE:Y2V03:spine17:para0553", "COTE:Y2V04.5:spine11:para0283", "COTE:Y3V04:spine14:para0172 to COTE:Y3V04:spine14:para0194"]}
- {id: M02, motive: "Have an easy, enjoyable life among friends", protected_interest: "Belonging without being tested", basis: ENACTED, yields_to: [M01, M03], span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y2V09.5"}, evidence: ["COTE:Y1V01:spine17:para0004 to COTE:Y1V01:spine17:para0008", "COTE:Y1V01:spine26:para0123 to COTE:Y1V01:spine26:para0129", "COTE:Y2V09.5:spine14:para0020 to COTE:Y2V09.5:spine14:para0029"]}
- {id: M03, motive: "Avoid expulsion and being left behind", protected_interest: "Place in school and beside Sudō", basis: SELF_REPORT, yields_to: ["Fatigue and boredom"], span: {valid_from: "Y1V11.5", valid_until: null, closed_by: null, evidence_through: "Y2V09.5"}, evidence: ["COTE:Y1V11.5:spine13:para0096 to COTE:Y1V11.5:spine13:para0108", "COTE:Y2V09.5:spine14:para0292"]}
- {id: M04, motive: "Be seen as considerate and capable by attractive girls, Kushida above all", protected_interest: "Vanity and wish to be liked", basis: ENACTED, yields_to: ["Shinohara's open anger"], span: {valid_from: "Y1V02", valid_until: null, closed_by: null, evidence_through: "Y3V04"}, evidence: ["COTE:Y1V03:spine13:para0066 to COTE:Y1V03:spine13:para0072", "COTE:Y3V04:spine14:para0172 to COTE:Y3V04:spine14:para0194", "COTE:Y3V04:spine17:para0282 to COTE:Y3V04:spine17:para0291"]}
rules:
- id: R01
  revises: null
  trigger: "A new rule, a teacher's announcement or an awkward group silence, including one that threatens his own place, as long as he need not admit a feeling or ask a favour of one person"
  appraisal: "Someone may as well say it; words are cheap"
  competing_priorities: [M02, "Not looking stupid"]
  winning_priority: M02
  response_family: ["Speaks first", "Complains of unfairness or danger", "Naive question or joke"]
  excludes: ["Silent note-taking and a prepared analysis", "Waiting for a leader to define the mood"]
  counterconditions: ["Just after a friend's expulsion, when he may be next: silent (one scene)", "He has prepared an idea with Shinohara (Y2V10): he makes a real proposal"]
  alternatives: ["Sudō or a teacher rebukes him and he subsides"]
  characteristic_error: "Takes a serious example lightly, or blurts what should be kept"
  relationship_scope: "Class, teachers, friends"
  mode: ORDINARY_DOMINANT
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y1V01", "Y1V08", "Y2V01", "Y2V05", "Y2V07"]
  evidence: ["COTE:Y1V01:spine25:para0031 to COTE:Y1V01:spine25:para0035", "COTE:Y1V08:spine11:para0034 to COTE:Y1V08:spine11:para0036", "COTE:Y2V01:spine12:para0199 to COTE:Y2V01:spine12:para0200", "COTE:Y2V05:spine12:para0008", "COTE:Y2V07:spine11:para0058 to COTE:Y2V07:spine11:para0061"]
  counterevidence: ["COTE:Y1V11:spine13:para0016 to COTE:Y1V11:spine13:para0018", "COTE:Y2V10:spine14:para0062"]
  disconfirmed_by: "A run of ordinary briefings in which he has concerns and does not voice them"
  span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y2V10"}
  tests: ["Homeroom announcement with an unclear penalty"]
- id: R02
  revises: null
  trigger: "Practical outdoor work that others are failing at"
  appraisal: "This is basic; why can they not do it"
  competing_priorities: ["Saving face after a quarrel", "Helping the group"]
  winning_priority: "Helping the group"
  response_family: ["Teases, then does it properly", "Explains patiently", "Minimizes the skill as something anyone can learn"]
  excludes: ["Withholding the know-how as leverage", "Claiming leadership because of it"]
  counterconditions: ["He has just been called disgusting or ignored: he sulks first and says telling them is useless"]
  alternatives: ["Trades fish or food for information"]
  characteristic_error: "Assumes everyone shares the experience and calls their fear laziness"
  relationship_scope: "Classmates and small groups"
  mode: ORDINARY_DOMINANT
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y1V03", "Y2V03"]
  evidence: ["COTE:Y1V03:spine19:para0099 to COTE:Y1V03:spine19:para0111", "COTE:Y1V03:spine19:para0132 to COTE:Y1V03:spine19:para0142", "COTE:Y2V03:spine16:para0546 to COTE:Y2V03:spine16:para0564"]
  counterevidence: ["COTE:Y1V03:spine17:para0531"]
  disconfirmed_by: "He lets a group go cold or hungry while knowing the remedy, without a quarrel to explain it"
  span: {valid_from: "Y1V03", valid_until: null, closed_by: null, evidence_through: "Y2V03"}
  tests: ["A camp task led by a nervous beginner"]
- id: R03
  revises: null
  trigger: "He must tell someone that they matter to him, or ask for something that could be refused"
  appraisal: "Said plainly it will be laughed at or refused"
  competing_priorities: [M01, "Protecting himself from ridicule"]
  winning_priority: "Self-protection at first; M01 if loss is imminent or a friend pushes"
  response_family: ["Disguises it as favour, joke or pretext", "Stalls with broken phrases", "At last one loud plain sentence"]
  excludes: ["A composed declaration at the first attempt", "Eloquent account of his feelings to the person herself"]
  counterconditions: ["Private talk with trusted friends allows long honesty", "Established couplehood: ordinary affection is easy"]
  alternatives: ["Runs off when others approach"]
  characteristic_error: "The disguise wounds the person he wants to keep"
  relationship_scope: "Shinohara before and at the confession; rivals and friends in delicate talks"
  mode: MIXED
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y1V04.5", "Y1V07.5", "Y1V11.5", "Y2V02", "Y2V03", "Y2V04.5"]
  evidence: ["COTE:Y1V04.5:spine15:para0073 to COTE:Y1V04.5:spine15:para0110", "COTE:Y1V07.5:spine12:para0871 to COTE:Y1V07.5:spine12:para0880", "COTE:Y1V11.5:spine13:para0123 to COTE:Y1V11.5:spine13:para0161", "COTE:Y2V02:spine13:para0732 to COTE:Y2V02:spine13:para0738", "COTE:Y2V03:spine17:para0520 to COTE:Y2V03:spine17:para0555", "COTE:Y2V04.5:spine11:para0358 to COTE:Y2V04.5:spine11:para0371"]
  counterevidence: ["COTE:Y1V03:spine19:para0145 to COTE:Y1V03:spine19:para0148"]
  disconfirmed_by: "Several unprompted, unhurried and direct declarations in high-risk situations"
  span: {valid_from: "Y1V04.5", valid_until: null, closed_by: null, evidence_through: "Y2V04.5"}
  tests: ["He must apologise to a friend he has wronged"]
- id: R04
  revises: null
  trigger: "Shinohara is accused, mocked or threatened by anyone, his own friends included"
  appraisal: "They would never do that"
  competing_priorities: [M01, "Own safety", "Checking the facts"]
  winning_priority: M01
  response_family: ["Steps in at once", "Flat denial on their behalf", "Anger that may need restraining"]
  excludes: ["Neutral request for both sides", "Staying out because the opponent has rank"]
  counterconditions: ["Kushida calms him", "In front of older students he can be tactical, using an insult and a teacher's presence as cover"]
  alternatives: ["Appeals to class or group interest"]
  characteristic_error: "Defends in public what he doubts in private"
  relationship_scope: "Shinohara. Not shown for male friends: he is first to complain about Sudō when another class accuses him (COTE:Y1V02:spine16:para0029 to COTE:Y1V02:spine16:para0031) and helps only after Kushida asks (COTE:Y1V02:spine16:para0073)"
  mode: ACUTE_STRESS
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y1V07.5", "Y1V09", "Y2V03", "Y3V04"]
  evidence: ["COTE:Y1V07.5:spine12:para0840 to COTE:Y1V07.5:spine12:para0866", "COTE:Y1V09:spine16:para0373 to COTE:Y1V09:spine16:para0381", "COTE:Y2V03:spine17:para0441 to COTE:Y2V03:spine17:para0453", "COTE:Y3V04:spine16:para0307 to COTE:Y3V04:spine16:para0308"]
  counterevidence: ["COTE:Y1V10:spine16:para0377 to COTE:Y1V10:spine16:para0387"]
  disconfirmed_by: "He stays silent while an outsider falsely accuses Shinohara and he could speak"
  span: {valid_from: "Y1V07.5", valid_until: null, closed_by: null, evidence_through: "Y3V04"}
  tests: ["A teacher doubts Shinohara's story"]
- id: R05
  revises: null
  trigger: "Shinohara herself treats a third person cruelly or unfairly"
  appraisal: "This is wrong and not like her, but if I press she will think I prefer the other"
  competing_priorities: [M01, "Pity and fairness", M04]
  winning_priority: M01
  response_family: ["Soft hedged objection", "Hand on her shoulder", "Goes along, denies it to witnesses and defends the withholding of tokens to other classes while keeping his own share (COTE:Y3V04:spine16:para0286, COTE:Y3V04:spine16:para0325, COTE:Y3V04:spine17:para0200)", "Private promise to the victim that he does not keep"]
  excludes: ["Exposing her to outsiders", "Taking the victim's side to the end", "Cheerful enjoyment of the cruelty"]
  counterconditions: ["A plain quarrel in which his own conduct is not at issue: he can calm her", "Outsiders arrive: the scene stops for other reasons"]
  alternatives: ["Changes the subject or leaves with her"]
  characteristic_error: "Promises the victim a firmness he does not show"
  relationship_scope: "Shinohara; do not extend to all friends"
  mode: ACUTE_STRESS
  support_class: BOUNDED_EXTRAPOLATION
  maturity: OBSERVED
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y3V04 tent"]
  evidence: ["COTE:Y3V04:spine17:para0116", "COTE:Y3V04:spine17:para0137 to COTE:Y3V04:spine17:para0140", "COTE:Y3V04:spine17:para0164", "COTE:Y3V04:spine17:para0187 to COTE:Y3V04:spine17:para0200", "COTE:Y3V04:spine17:para0282 to COTE:Y3V04:spine17:para0284", "COTE:Y3V04:spine19:para0256 to COTE:Y3V04:spine19:para0277"]
  counterevidence: ["COTE:Y2V06:spine14:para1112"]
  disconfirmed_by: "He stops her openly, at the price of a quarrel, while the victim is Kushida"
  span: {valid_from: "Y3V04", valid_until: null, closed_by: null, evidence_through: "Y3V04"}
  tests: ["Shinohara mocks a shy classmate who is not Kushida"]
- id: R06
  revises: null
  trigger: "Kushida asks, praises or looks to him for help"
  appraisal: "She is lovely and she needs me"
  competing_priorities: [M04, M01, "What he knows about her (from Y2V05)"]
  winning_priority: "M04 for the moment; M01 when Shinohara reacts"
  response_family: ["Reverses his stated view", "Blushes, slips into her given name", "Promises help"]
  excludes: ["Cold reminder of what she said about Shinohara (from Y2V05)", "Bargaining with her"]
  counterconditions: ["Shinohara visibly angry: hurried retreat to her side"]
  alternatives: ["Defends Kushida's proposal on plain practical grounds"]
  characteristic_error: "Does not see what this does to Shinohara"
  relationship_scope: "Kushida only at this strength"
  mode: ORDINARY_DOMINANT
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y1V02", "Y1V04.5", "Y1V10", "Y3V04"]
  evidence: ["COTE:Y1V02:spine16:para0072 to COTE:Y1V02:spine16:para0073", "COTE:Y1V04.5:spine17:para0054 to COTE:Y1V04.5:spine17:para0061", "COTE:Y1V10:spine16:para0314", "COTE:Y3V04:spine13:para0093 to COTE:Y3V04:spine13:para0103", "COTE:Y3V04:spine14:para0172 to COTE:Y3V04:spine14:para0194", "COTE:Y3V04:spine17:para0271 to COTE:Y3V04:spine17:para0289"]
  counterevidence: ["COTE:Y3V04:spine13:para0104 to COTE:Y3V04:spine13:para0106"]
  disconfirmed_by: "After Shinohara's expulsion he refuses Kushida's friendly approach; this would mark a new state"
  span: {valid_from: "Y1V02", valid_until: null, closed_by: null, evidence_through: "Y3V04"}
  tests: ["Kushida asks a small favour while Shinohara is absent, before the end of Y3V04"]
- id: R07
  revises: null
  trigger: "He has misjudged someone or been corrected by a person who respects him"
  appraisal: "I went too far, or I had not thought of that"
  competing_priorities: ["Pride", "Being on good terms"]
  winning_priority: "Being on good terms"
  response_family: ["Apologises without conditions", "Draws on his own memory of the other's position", "Looks away or laughs afterwards"]
  excludes: ["Long grudge over the correction", "Elaborate self-justification"]
  counterconditions: ["He is talked down to: he walks out", "The other mocks his apology: anger returns"]
  alternatives: ["Someone he trusts must prompt him"]
  characteristic_error: "Repairs the quarrel but does not examine the habit behind it"
  relationship_scope: "Shinohara, friends, Horikita, exam group"
  mode: ORDINARY_DOMINANT
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y1V03", "Y2V10", "Y3V04"]
  evidence: ["COTE:Y1V03:spine19:para0145 to COTE:Y1V03:spine19:para0151", "COTE:Y2V10:spine14:para0109 to COTE:Y2V10:spine14:para0139", "COTE:Y3V04:spine13:para0262 to COTE:Y3V04:spine13:para0272"]
  counterevidence: ["COTE:Y1V01:spine28:para0218"]
  disconfirmed_by: "Respectful correction repeatedly met with lasting resentment"
  span: {valid_from: "Y1V03", valid_until: null, closed_by: null, evidence_through: "Y3V04"}
  tests: ["Horikita explains courteously why his plan fails"]
knowledge:
- {id: K01, proposition: "Kushida despises classmates and mocked Shinohara", state: "Knows; does not let it govern how he treats Kushida", route: "Public exposure", from: "Y2V05", false_belief: false, evidence: ["COTE:Y2V05:spine17:para0701 to COTE:Y2V05:spine17:para0712", "COTE:Y3V04:spine17:para0131 to COTE:Y3V04:spine17:para0140"], span: {valid_from: "Y2V05", valid_until: null, closed_by: null, evidence_through: "Y3V04"}}
- {id: K02, proposition: "Ayanokōji intended the expulsions of Sakura and Maezono from the start", state: "Repeats as rumour; suspects Yamauchi's too", route: "Gossip", from: "Y3V02", false_belief: UNKNOWN, evidence: ["COTE:Y3V02:spine15:para0263"], span: {valid_from: "Y3V02", valid_until: null, closed_by: null, evidence_through: "Y3V02"}}
- {id: K03, proposition: "Ayanokōji may be after his expulsion in the group exam", state: "Suspects; he was one of two targets", route: "Inference from insults and betrayal", from: "Y3V04", false_belief: false, evidence: ["COTE:Y3V04:spine13:para0510 to COTE:Y3V04:spine13:para0518", "COTE:Y3V04:spine20:para0131"], span: {valid_from: "Y3V04", valid_until: null, closed_by: null, evidence_through: "Y3V04"}}
- {id: K04, proposition: "Horikita had warned Shinohara about Ibuki Mio's tokens", state: "Did not know until Shinohara said so at the goal", route: "Told aloud", from: "Y3V04", false_belief: false, evidence: ["COTE:Y3V04:spine19:para0197 to COTE:Y3V04:spine19:para0198"], span: {valid_from: "Y3V04", valid_until: null, closed_by: null, evidence_through: "Y3V04"}}
- {id: K05, proposition: "Shinohara paid Kushida only ten of thirty-four tokens", state: "UNKNOWN before Kushida said it aloud at the goal; his presence there suggests he could hear", route: UNKNOWN, from: "Y3V04", false_belief: UNKNOWN, evidence: ["COTE:Y3V04:spine19:para0277 to COTE:Y3V04:spine19:para0278", "COTE:Y3V04:spine19:para0315"], span: {valid_from: "Y3V04", valid_until: null, closed_by: null, evidence_through: "Y3V04"}}
relationships:
- {id: D01, toward: COTE_CHAR_SHINOHARA_SATSUKI, trust: "As a couple, from Y2V04.5: near total in public; in Y3V04: doubts voiced softly in private", leverage_and_dependence: "Depends on her approval; from Y2V04.5 on her guidance in study; in Y3V04 on her share of tokens", disclosure: "Hidden behind insults until Y2V03; open afterwards, except about Kushida", refusal_capacity: "Low when she is angry; can calm ordinary quarrels", modifies: [R03, R04, R05], span: {valid_from: "Y1V03", valid_until: "Y3V04", closed_by: "Y3V05", evidence_through: "Y3V04"}, evidence: ["COTE:Y2V03:spine17:para0553", "COTE:Y3V04:spine17:para0187 to COTE:Y3V04:spine17:para0216"]}
- {id: D02, toward: COTE_CHAR_KUSHIDA_KIKYO, trust: "Affectionate; from Y2V05 despite knowledge", leverage_and_dependence: "Her attention sways him", disclosure: "Eager, flattered", refusal_capacity: "Low; in Y3V04 low unless Shinohara intervenes", modifies: [R05, R06], span: {valid_from: "Y1V02", valid_until: "Y3V04", closed_by: "Y3V05", evidence_through: "Y3V04"}, evidence: ["COTE:Y1V03:spine13:para0066 to COTE:Y1V03:spine13:para0072", "COTE:Y3V04:spine13:para0093 to COTE:Y3V04:spine13:para0103", "COTE:Y3V04:spine17:para0271 to COTE:Y3V04:spine17:para0291"]}
- {id: D03, toward: COTE_CHAR_SUDO_KEN, trust: "High", leverage_and_dependence: "From Y1V11.5: measures himself against Sudō; is restrained and, in Y3V05, cared for by him", disclosure: "From Y2V03: can confess love and shame to him", refusal_capacity: "Moderate; teases and quarrels", modifies: [R01, R03], span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y3V05"}, evidence: ["COTE:Y1V11.5:spine13:para0096 to COTE:Y1V11.5:spine13:para0107", "COTE:Y2V03:spine15:para0371 to COTE:Y2V03:spine15:para0407", "COTE:Y3V05:spine12:para0128"]}
- {id: D04, toward: COTE_CHAR_YAMAUCHI_HARUKI, trust: "Accomplice's trust, broken by the Sakayanagi affair", leverage_and_dependence: "Mutual clowning", disclosure: "Free on girls and boasts, not on Shinohara", refusal_capacity: "High when Yamauchi insults Shinohara", modifies: [R04], span: {valid_from: "Y1V01", valid_until: "Y1V10", closed_by: "Y1V11", evidence_through: "Y1V10"}, evidence: ["COTE:Y1V09:spine16:para0373 to COTE:Y1V09:spine16:para0381", "COTE:Y1V10:spine16:para0386 to COTE:Y1V10:spine16:para0387"]}
- {id: D07, toward: COTE_CHAR_YAMAUCHI_HARUKI, trust: "After the expulsion: grief remains", leverage_and_dependence: "None; Yamauchi has left the school", disclosure: "Shouts his name in anger when Hashimoto does not remember him (Y3V02)", refusal_capacity: "UNKNOWN", modifies: [R04], span: {valid_from: "Y3V02", valid_until: null, closed_by: null, evidence_through: "Y3V02"}, evidence: ["COTE:Y3V02:spine15:para0267 to COTE:Y3V02:spine15:para0268"]}
- {id: D05, toward: COTE_CHAR_AYANOKOJI_KIYOTAKA, trust: "Easy goodwill, hostility from Y3V02, after the transfer", leverage_and_dependence: "Borrowed his company for the talk with Komiya (Y2V04.5); in Y3V04 his target", disclosure: "Free in Y1 and Y2; guarded in Y3", refusal_capacity: "Openly refuses his company in Y3V02; in Y3V04 offers a truce and then an apology, and turns hostile again when each is rebuffed", modifies: [R07], span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y3V04"}, evidence: ["COTE:Y3V04:spine12:para0216 to COTE:Y3V04:spine12:para0218", "COTE:Y3V04:spine12:para0242 to COTE:Y3V04:spine12:para0252", "COTE:Y3V04:spine13:para0270 to COTE:Y3V04:spine13:para0275", "COTE:Y1V01:spine17:para0004 to COTE:Y1V01:spine17:para0008", "COTE:Y2V04.5:spine11:para0264 to COTE:Y2V04.5:spine11:para0299", "COTE:Y3V04:spine13:para0508 to COTE:Y3V04:spine13:para0518"]}
- {id: D06, toward: COTE_CHAR_HORIKITA_SUZUNE, trust: "Resentment in Y1V01; accepts her judgment by Y2V10", leverage_and_dependence: "Study support and class leadership", disclosure: "Open about ideas and complaints", refusal_capacity: "Walks out if belittled; yields to respectful reasons", modifies: [R07], span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y2V10"}, evidence: ["COTE:Y1V01:spine28:para0218", "COTE:Y2V10:spine14:para0109 to COTE:Y2V10:spine14:para0139"]}
ordinary_life:
- {id: P01, item: "Chatting with anyone, including strangers", category: REPEATED_VOLUNTARY_CHOICE, audience_and_constraint: "Friends, other classes", occurrences: "Y1V01, Y1V02 and often after", evidence: ["COTE:Y1V02:spine22:para0118 to COTE:Y1V02:spine22:para0119", "COTE:Y1V02:spine32:para0271 to COTE:Y1V02:spine32:para0272"], span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y2V09.5"}}
- {id: P02, item: "Outdoor cooking, fishing, swimming in rivers", category: REPEATED_VOLUNTARY_CHOICE, audience_and_constraint: "Within camp exams; does it unasked, once to calm down and once with forced cheer", occurrences: "Y1V03, Y2V03", evidence: ["COTE:Y1V03:spine17:para0538", "COTE:Y2V03:spine16:para0560 to COTE:Y2V03:spine16:para0564"], span: {valid_from: "Y1V03", valid_until: null, closed_by: null, evidence_through: "Y2V03"}}
- {id: P03, item: "Films and karaoke with Shinohara", category: REPEATED_VOLUNTARY_CHOICE, audience_and_constraint: "As a couple; spending limited", occurrences: "Y2V08 to Y2V10", evidence: ["COTE:Y2V08:spine12:para0643", "COTE:Y2V09:spine18:para0019", "COTE:Y2V10:spine14:para0036 to COTE:Y2V10:spine14:para0038"], span: {valid_from: "Y2V08", valid_until: null, closed_by: null, evidence_through: "Y2V10"}}
- {id: P04, item: "Study groups", category: ACCOMMODATION, audience_and_constraint: "Fear of expulsion, friends and, from Y2V04.5, Shinohara keep him there; once, just after becoming a couple, he asked to join (Sudō's report)", occurrences: "Y1V01 onward", evidence: ["COTE:Y1V01:spine28:para0126", "COTE:Y1V01:spine28:para0218", "COTE:Y2V04.5:spine15:para0870 to COTE:Y2V04.5:spine15:para0876", "COTE:Y2V09:spine13:para0543", "COTE:Y2V09:spine16:para0027 to COTE:Y2V09:spine16:para0033"], span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y2V09"}}
written_speech:
- {id: V01, recipient_or_mode: "Friends and classmates", self_reference: "俺", address: "Given names or おまえ; 篠原, then さつき as a couple (from Y2V04.5); 桔梗ちゃん, 櫛田 when corrected", register: "Loose, piled-up, exclamatory; じゃん, マジ, っつの", under_stress: "Stubs and repetitions, then one short loud statement; denial when caught", would_be_wrong: ["Polished confession", "Dry irony", "Long abstract reasoning"], voice_coverage: "Broad across three years", voice_permission: VOICE_PARAPHRASE_ONLY, evidence: ["COTE:Y1V01:spine17:para0004 to COTE:Y1V01:spine17:para0008", "COTE:Y2V03:spine17:para0520 to COTE:Y2V03:spine17:para0553", "COTE:Y3V04:spine13:para0095"], span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y3V04"}}
- {id: V02, recipient_or_mode: "Teachers and older students", self_reference: "俺", address: "先生; 先輩", register: "Schoolboy half-politeness in っす; blurts", under_stress: "Drops politeness when Shinohara is doubted", would_be_wrong: ["Flawless formal Japanese", "Cowed silence while she is accused"], voice_coverage: "Moderate", voice_permission: VOICE_PARAPHRASE_ONLY, evidence: ["COTE:Y1V01:spine25:para0031 to COTE:Y1V01:spine25:para0032", "COTE:Y1V01:spine37:para0019 to COTE:Y1V01:spine37:para0020", "COTE:Y2V01:spine12:para0199", "COTE:Y2V03:spine17:para0441 to COTE:Y2V03:spine17:para0453"], span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y2V03"}}
- {id: V03, recipient_or_mode: "Speech after Shinohara's expulsion", self_reference: UNKNOWN, address: UNKNOWN, register: UNKNOWN, under_stress: UNKNOWN, would_be_wrong: ["Any invented vow, accusation or farewell"], voice_coverage: "None", voice_permission: VOICE_ABSTAIN, evidence: ["COTE:Y3V05:spine12:para0128"], span: {valid_from: "Y3V05", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
abilities:
- {id: A01, capacity: "Camp craft: fire, water, wild fruit, fishing", demonstrated: true, limits: "Boy Scout membership is affirmed by later narration and his own claim but sits badly with Y1V03 17:531 phrasing", willingness: "High once not insulted", evidence: ["COTE:Y1V03:spine17:para0531", "COTE:Y1V03:spine19:para0099 to COTE:Y1V03:spine19:para0142", "COTE:Y1V08:spine11:para0035", "COTE:Y2V02:spine13:para0734", "COTE:Y2V03:spine16:para0546 to COTE:Y2V03:spine16:para0564"], span: {valid_from: "Y1V03", valid_until: null, closed_by: null, evidence_through: "Y2V03"}}
- {id: A02, capacity: "Ease with strangers and a wide circle of goodwill", demonstrated: true, limits: "Loose tongue", willingness: "High", evidence: ["COTE:Y1V02:spine32:para0271 to COTE:Y1V02:spine32:para0272", "COTE:Y2V05:spine17:para0887 to COTE:Y2V05:spine17:para0890"], span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y2V05"}}
- {id: A03, capacity: "Occasional unorthodox idea that works out one side of a problem", demonstrated: true, limits: "Forgets that rivals can answer", willingness: "Rising after Y2V10", evidence: ["COTE:Y2V10:spine14:para0062 to COTE:Y2V10:spine14:para0128"], span: {valid_from: "Y2V10", valid_until: null, closed_by: null, evidence_through: "Y2V10"}}
- {id: A04, capacity: "Sustained academic work", demonstrated: false, limits: "Bottom range throughout, though he tries harder in Y3", willingness: "Uneven", evidence: ["COTE:Y1V01:spine26:para0123 to COTE:Y1V01:spine26:para0129", "COTE:Y2V01:spine12:para0175", "COTE:Y3V04:spine14:para0087 to COTE:Y3V04:spine14:para0088"], span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y3V04"}}
stress:
- {load: "Suspected of theft over the planted underwear", observed_change: "Panics, passes the object to Ayanokōji, runs", recovery: "Same day, once others cover it", singular: true, evidence: ["COTE:Y1V03:spine33:para0072 to COTE:Y1V03:spine33:para0128"], span: {valid_from: "Y1V03", valid_until: "Y1V03", closed_by: "Y1V04", evidence_through: "Y1V03"}}
- {load: "Yamauchi's expulsion", observed_change: "Unusual silence, then fear and resolve to work", recovery: "Within weeks outwardly; anger still quick in Y3V02", singular: false, evidence: ["COTE:Y1V11:spine13:para0016 to COTE:Y1V11:spine13:para0018", "COTE:Y1V11.5:spine13:para0096 to COTE:Y1V11.5:spine13:para0108", "COTE:Y3V02:spine15:para0267 to COTE:Y3V02:spine15:para0268"], span: {valid_from: "Y1V10", valid_until: null, closed_by: null, evidence_through: "Y3V02"}}
- {load: "Shinohara's expulsion", observed_change: "Loss of control at the result; fever, exhaustion, mental strain by report", recovery: "Not shown", singular: true, evidence: ["COTE:Y3V04:spine20:para0135", "COTE:Y3V05:spine12:para0128"], span: {valid_from: "Y3V04", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
negative_constraints:
- {id: N01, unlikely: "Coldly calculated betrayal of Shinohara", basis: REPEATED_CHOICE_AGAINST, scope: "Whole relationship; divided attention is a different matter", evidence: ["COTE:Y2V03:spine17:para0553 to COTE:Y2V03:spine17:para0561", "COTE:Y3V04:spine16:para0307"], span: {valid_from: "Y2V03", valid_until: null, closed_by: null, evidence_through: "Y3V04"}}
- {id: N02, unlikely: "Hoarding practical know-how in an emergency", basis: REPEATED_CHOICE_AGAINST, scope: "Camp settings", evidence: ["COTE:Y1V03:spine19:para0099 to COTE:Y1V03:spine19:para0142"], span: {valid_from: "Y1V03", valid_until: null, closed_by: null, evidence_through: "Y1V03"}}
- {id: N03, unlikely: "Accepting instruction from someone who belittles him", basis: REFUSAL, scope: "Horikita early in Y1; Ayanokōji in Y3V04", evidence: ["COTE:Y1V01:spine28:para0218", "COTE:Y3V04:spine13:para0257 to COTE:Y3V04:spine13:para0260"], span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y3V04"}}
- {id: N04, unlikely: "Confronting Shinohara firmly in front of Kushida", basis: REPEATED_CHOICE_AGAINST, scope: "Y3V04 only", evidence: ["COTE:Y3V04:spine17:para0137 to COTE:Y3V04:spine17:para0200", "COTE:Y3V04:spine19:para0256 to COTE:Y3V04:spine19:para0277"], span: {valid_from: "Y3V04", valid_until: null, closed_by: null, evidence_through: "Y3V04"}}
counterexamples:
- {id: X01, against: R03, conduct: "Apologises to Shinohara directly on the first island, before others, without disguise", resolution: "An apology for a wrong he understands is easier than a wish that may be refused", evidence: ["COTE:Y1V03:spine19:para0145 to COTE:Y1V03:spine19:para0148"], span: {valid_from: "Y1V03", valid_until: null, closed_by: null, evidence_through: "Y1V03"}}
- {id: X02, against: R05, conduct: "Calms Shinohara effectively at the meeting with the friends who mocked her", resolution: "He was fellow victim there; in Y3V04 his gaze at Kushida is part of the quarrel. Known only through Horikita's report", evidence: ["COTE:Y2V06:spine14:para1109 to COTE:Y2V06:spine14:para1113", "COTE:Y3V04:spine17:para0187 to COTE:Y3V04:spine17:para0216"], span: {valid_from: "Y2V06", valid_until: null, closed_by: null, evidence_through: "Y3V04"}}
- {id: X03, against: R04, conduct: "Turns contemptuous toward Yamauchi when the pact with Sakayanagi emerges", resolution: "Loyalty ends when a friend is shown to have sold others", evidence: ["COTE:Y1V10:spine16:para0377 to COTE:Y1V10:spine16:para0387"], span: {valid_from: "Y1V10", valid_until: null, closed_by: null, evidence_through: "Y1V10"}}
scenario_permissions:
- {domain: "canonical encounter", permission: PORTABLE_BOUNDED, voice_permission: VOICE_PARAPHRASE_ONLY, reason: "Many scenes with varied partners through Y3V04", span: {valid_from: "Y1V01", valid_until: "Y3V04", closed_by: "Y3V05", evidence_through: "Y3V04"}}
- {domain: "ordinary social", permission: PORTABLE_BOUNDED, voice_permission: VOICE_PARAPHRASE_ONLY, reason: "Broad evidence with friends and Shinohara", span: {valid_from: "Y1V01", valid_until: "Y3V04", closed_by: "Y3V05", evidence_through: "Y3V04"}}
- {domain: "high-stakes strategy", permission: CONTEXT_ANCHORED, voice_permission: VOICE_PARAPHRASE_ONLY, reason: "Usually follows others; one own strategy, one group exam under pressure", span: {valid_from: "Y1V03", valid_until: "Y3V04", closed_by: "Y3V05", evidence_through: "Y3V04"}}
- {domain: "intimate or romantic", permission: CONTEXT_ANCHORED, voice_permission: VOICE_PARAPHRASE_ONLY, reason: "Depicted boundary only: confession, holding hands, dates, jealousy. No sexual scenarios; students", span: {valid_from: "Y2V03", valid_until: "Y3V04", closed_by: "Y3V05", evidence_through: "Y3V04"}}
- {domain: "cross-setting transfer", permission: STRUCTURAL_ONLY, voice_permission: VOICE_ABSTAIN, reason: "R02, R03 and R05 may transfer as structure; threat of expulsion shapes most evidence", span: {valid_from: "Y1V01", valid_until: "Y3V04", closed_by: "Y3V05", evidence_through: "Y3V04"}}
- {domain: "conduct after Shinohara's expulsion", permission: ABSTAIN_CHARACTER_SPECIFIC, voice_permission: VOICE_ABSTAIN, reason: "Only reports of collapse and illness", span: {valid_from: "Y3V05", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
abstention:
- {question: "Will he leave school, seek revenge, or blame himself or Kushida?", missing_evidence: "No word of his after the result", gate: null, would_resolve: "Any scene of his own after Y3V04", evidence: ["COTE:Y3V05:spine12:para0128 to COTE:Y3V05:spine12:para0168", "COTE:Y3V05:spine13:para0347"], span: {valid_from: "Y3V05", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {question: "Was he formally a Boy Scout?", missing_evidence: "The first-island remark and later statements do not fit well", gate: null, would_resolve: "A clear account of his childhood", evidence: ["COTE:Y1V03:spine17:para0531", "COTE:Y1V08:spine11:para0035", "COTE:Y2V02:spine13:para0734"], span: {valid_from: "Y1V03", valid_until: null, closed_by: null, evidence_through: "Y2V02"}}
- {question: "Does he regret the filming plan?", missing_evidence: "Never raised again in his presence in the scenes read", gate: null, would_resolve: "A scene of disclosure or apology", evidence: ["COTE:Y1V04.5:spine33:para0101 to COTE:Y1V04.5:spine33:para0155"], span: {valid_from: "Y1V04.5", valid_until: null, closed_by: null, evidence_through: "Y1V04.5"}}
```

Use the rules by asking first what he stands to lose by speaking, and second whether the threat comes from outside or from someone he loves. Do not carry the Year 1 insults to Shinohara into Year 2 couplehood, and do not write him after the expulsion from these rules.
