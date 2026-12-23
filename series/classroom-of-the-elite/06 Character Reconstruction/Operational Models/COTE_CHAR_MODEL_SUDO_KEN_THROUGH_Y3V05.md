---
title: "Sudō Ken: reconstruction model through Year 3 Volume 5"
series: "Classroom of the Elite / ようこそ実力至上主義の教室へ"
artifact_type: character_reconstruction_model
status: active_provisional
authority_state: accepted_at_boundary_Y3V05
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
character_id: COTE_CHAR_SUDO_KEN
source_boundary: Y3V05
model_version: '1.0'
basis_commit: 7e748fb0688baec7d2b4a1b2f84ee46babbae1cb
calibration: NOT_CALIBRATED_BEYOND_Y2SL
validation_status: "Reviewed against the source by a non-author; sealed probe results and limits in COTE_CHARACTER_VALIDATION_RECORD.md"
do_not_use_as_literary_evidence: true
created_at: '2026-12-22'
---

# Sudō Ken: operational model

Sudō Ken is the basketball player of the class led by Horikita Suzune. The state selector matters more for him than for most characters: a response that is ordinary at @Y1 (a blow) is a serious anomaly at @Y3V05. In the later states use this order: a flash of anger, a check, then a plain statement or a physical act of support. The check is weakest when Horikita is under attack and when somebody refuses to be a comrade. His knowledge is limited in ways that matter: he does not know who paid for his English mark in Year 1, or that Ayanokōji Kiyotaka sent Horikita after him at the sports festival. The argument for all this is in the monograph; nothing here is literary evidence.

```yaml
identity:
  character_id: COTE_CHAR_SUDO_KEN
  names: {ja: "須藤健", romanized: "Sudō Ken", aliases: ["須藤", "須藤くん", "健", "レッドヘアーくん"]}
  registry_entity_id: null
  monograph: "../../05 Character Monographs/COTE_CHAR_MONOGRAPH_SUDO_KEN_THROUGH_Y3V05.md"
source_boundary:
  admitted_through: Y3V05
  excluded: ["Y1FF and Y2SL guidebooks: not in the text set and not used"]
  inspection_lanes: [TEXT]
  interior_access: "One first-person monologue (Y1V05 spine10); short focalized passages (Y2V06 spine16, Y3V03 spine20); otherwise his own speech and the narration of Ayanokōji Kiyotaka and Horikita Suzune"
  analyst_exposure: "All volumes searched by name; major scenes read in Japanese; minor mentions sampled"
envelope:
  behavioral_breadth: robust
  temporal_continuity: robust
  relationship_coverage: diverse
  motive_access: direct
  ordinary_life: present
  stress: robust
  written_voice: A_B
  negative_constraints: strong
states:
- id: S-Y1
  selector: "@Y1"
  polity: "POLITY-HORIKITA (Class D at entry)"
  role: "Best athlete and chief liability of the class"
  self_conception: "Trash born of trash parents, unless basketball proves otherwise"
  dominant_tensions: ["Wish for respect against conduct that drives people off", "Loyalty to friends against contempt for the weak", "From Y1V05, promise to Horikita against impulse"]
  changes_from_prior:
  - {what: "Accepts that study is practice and works for the first exam", change_cause: DEVELOPMENT, evidence: ["COTE:Y1V01:spine33:para0133 to COTE:Y1V01:spine33:para0134", "COTE:Y1V01:spine35:para0066 to COTE:Y1V01:spine35:para0077"]}
  - {what: "Apologizes to the class and accepts a ban on unjustified violence judged by others", change_cause: RELATIONSHIP, evidence: ["COTE:Y1V05:spine42:para0010 to COTE:Y1V05:spine42:para0016", "COTE:Y1V05:spine44:para0137 to COTE:Y1V05:spine44:para0140"]}
  - {what: "Family origin and self-verdict become visible", change_cause: REVEALED_NOT_NEW, evidence: ["COTE:Y1V05:spine10:para0002 to COTE:Y1V05:spine10:para0017"]}
  span: {valid_from: "Y1V01", valid_until: "Y1V11.5", closed_by: "Y2V01", evidence_through: "Y1V05"}
- id: S-Y2
  selector: "@Y2"
  polity: "POLITY-HORIKITA (Class D in spring, B by autumn, A by the start of Year 3)"
  role: "Athlete, rising student, club senior"
  self_conception: "Someone who started below zero and can change by his own effort"
  dominant_tensions: ["Study for Horikita against study for himself", "Temper against the wish not to be who he was", "Two loads against one body (Y2V10)"]
  changes_from_prior:
  - {what: "Studies alone and measures himself against himself", change_cause: DEVELOPMENT, evidence: ["COTE:Y2V01:spine12:para0448 to COTE:Y2V01:spine12:para0452", "COTE:Y2V02:spine11:para0616"]}
  - {what: "Delays anger by a learned count and absorbs a blow without answering", change_cause: DEVELOPMENT, evidence: ["COTE:Y2V06:spine16:para0682 to COTE:Y2V06:spine16:para0700", "COTE:Y2V06:spine16:para0740 to COTE:Y2V06:spine16:para0749"]}
  - {what: "Is refused by Horikita and declares study his own", change_cause: RELATIONSHIP, evidence: ["COTE:Y2V08:spine14:para0743 to COTE:Y2V08:spine14:para0754", "COTE:Y2V08:spine14:para0822"]}
  span: {valid_from: "Y2V01", valid_until: "Y2V12.5", closed_by: "Y3V01", evidence_through: "Y2V10"}
- id: S-Y3V04
  selector: "@Y3V04"
  polity: "POLITY-HORIKITA (Class A)"
  role: "Main fighter of the survival game (Y3V03); private helper of Horikita (from Y3V02)"
  self_conception: "From Y3V02: cannot replace Ayanokōji, will stay on Horikita's side"
  dominant_tensions: ["Loss of Ayanokōji", "Suspicion of a leak against need for unity"]
  changes_from_prior:
  - {what: "Ayanokōji becomes an opponent", change_cause: CONTEXT, evidence: ["COTE:Y3V01:spine14:para0592 to COTE:Y3V01:spine14:para0608"]}
  - {what: "Offers Horikita lasting support without a romantic claim", change_cause: DEVELOPMENT, evidence: ["COTE:Y3V02:spine14:para0952 to COTE:Y3V02:spine14:para0954"]}
  span: {valid_from: "Y3V01", valid_until: "Y3V04", closed_by: "Y3V05", evidence_through: "Y3V04"}
- id: S-Y3V05
  selector: "@Y3V05"
  polity: "POLITY-HORIKITA (Class A)"
  role: "One of the planners; watches the boys' condition with Hirata"
  self_conception: "Wiser than before; afraid he may have become cold"
  dominant_tensions: ["Accepting the rules of rivalry against minding a friend's loss", "Confidence against honest limits"]
  changes_from_prior:
  - {what: "Notices that he is getting used to expulsions", change_cause: CONTEXT, evidence: ["COTE:Y3V05:spine12:para0131"]}
  - {what: "Leads by stating where he may lose", change_cause: DEVELOPMENT, evidence: ["COTE:Y3V05:spine13:para0068 to COTE:Y3V05:spine13:para0072"]}
  span: {valid_from: "Y3V05", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
history:
- {id: H01, event: "Mother leaves; father works as a cleaner; a violent incident cancels a basketball recommendation", occurred: "before Y1V01", disclosed: "Y1V05 (reader); only the phrase about trash parents reaches Horikita", known_to_character: "knows", evidence: ["COTE:Y1V05:spine10:para0004 to COTE:Y1V05:spine10:para0017", "COTE:Y1V05:spine36:para0159"], span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y1V05"}}
- {id: H02, event: "Fails English by one point; Ayanokōji and Horikita buy the point", occurred: "Y1V01", disclosed: "Y1V01 (reader)", known_to_character: "not shown to learn of it", evidence: ["COTE:Y1V01:spine37:para0129 to COTE:Y1V01:spine37:para0145"], span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y1V01"}}
- {id: H03, event: "Injures boys of Ryūen's class who had called him out; school hearing", occurred: "Y1V02", disclosed: "Y1V02", known_to_character: "knows", evidence: ["COTE:Y1V02:spine14:para0231 to COTE:Y1V02:spine14:para0245", "COTE:Y1V02:spine36:para0123 to COTE:Y1V02:spine36:para0128"], span: {valid_from: "Y1V02", valid_until: null, closed_by: null, evidence_through: "Y1V02"}}
- {id: H04, event: "Hits Hirata at the sports festival, leaves, returns and apologizes", occurred: "Y1V05", disclosed: "Y1V05", known_to_character: "knows; not told that Ayanokōji prompted Horikita to come", evidence: ["COTE:Y1V05:spine30:para0221 to COTE:Y1V05:spine30:para0243", "COTE:Y1V05:spine36:para0125 to COTE:Y1V05:spine36:para0126", "COTE:Y1V05:spine42:para0010 to COTE:Y1V05:spine42:para0011"], span: {valid_from: "Y1V05", valid_until: null, closed_by: null, evidence_through: "Y1V05"}}
- {id: H05, event: "Fights Hōsen and is outclassed; sees Ayanokōji's ability", occurred: "Y2V01", disclosed: "Y2V01, Y2V02", known_to_character: "knows; keeps it secret", evidence: ["COTE:Y2V01:spine16:para0396 to COTE:Y2V01:spine16:para0440", "COTE:Y2V02:spine11:para0553 to COTE:Y2V02:spine11:para0628"], span: {valid_from: "Y2V01", valid_until: null, closed_by: null, evidence_through: "Y2V02"}}
- {id: H06, event: "Confesses to Horikita and is refused", occurred: "Y2V08", disclosed: "Y2V08", known_to_character: "knows, including her reason", evidence: ["COTE:Y2V08:spine14:para0683 to COTE:Y2V08:spine14:para0754"], span: {valid_from: "Y2V08", valid_until: null, closed_by: null, evidence_through: "Y2V08"}}
- {id: H07, event: "Shinohara is expelled through Ayanokōji's action; Ike collapses", occurred: "Y3V04 to Y3V05", disclosed: "Y3V05", known_to_character: "knows the act, says he does not know the reason", evidence: ["COTE:Y3V05:spine12:para0128 to COTE:Y3V05:spine12:para0137", "COTE:Y3V05:spine12:para0152"], span: {valid_from: "Y3V05", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
motives:
- id: M01
  motive: "Prove that he is not worthless by origin"
  protected_interest: "Respect, first from others and, by Y2V08, from himself"
  basis: SELF_REPORT
  yields_to: ["M02 when she is in danger", "M03 when a friend needs him"]
  span: {valid_from: "Y1V05", valid_until: null, closed_by: null, evidence_through: "Y2V08"}
  evidence: ["COTE:Y1V05:spine10:para0015", "COTE:Y1V05:spine36:para0132", "COTE:Y1V05:spine36:para0159", "COTE:Y2V08:spine14:para0683 to COTE:Y2V08:spine14:para0687"]
- id: M02
  motive: "Stand by Horikita"
  protected_interest: "Her safety and her leadership; before Y2V08 also her love"
  basis: SELF_REPORT
  yields_to: ["Her stated freedom to choose"]
  span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y3V02"}
  evidence: ["COTE:Y1V01:spine36:para0157", "COTE:Y2V02:spine11:para0651", "COTE:Y3V02:spine14:para0954"]
- id: M03
  motive: "Not leave friends or teammates alone in trouble"
  protected_interest: "Belonging"
  basis: ENACTED
  yields_to: ["Horikita's order", "Recognition that a class rival must be treated as one"]
  span: {valid_from: "Y1V04.5", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
  evidence: ["COTE:Y1V04.5:spine19:para0317 to COTE:Y1V04.5:spine19:para0318", "COTE:Y3V03:spine20:para0308", "COTE:Y3V05:spine13:para0133"]
- id: M04
  motive: "Become a professional player, and (from Y2V09) have a life if he does not"
  protected_interest: "A future of his own making"
  basis: SELF_REPORT
  yields_to: ["The need to stay enrolled"]
  span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y2V09"}
  evidence: ["COTE:Y1V01:spine36:para0146", "COTE:Y2V09:spine13:para0545 to COTE:Y2V09:spine13:para0549"]
rules:
- id: R01
  revises: null
  trigger: "His ability, effort or friends are ridiculed in front of others"
  appraisal: "I am being told that I am trash"
  competing_priorities: ["M01", "promise not to use violence", "class interest"]
  winning_priority: "@Y1 answering at once; from @Y2 usually the check"
  response_family: ["@Y1: seizes, shoves or hits", "@Y2 on: heat, rough words, a visible stop", "@Y3V05: no ridicule is depicted; when he speaks of Shinohara's expulsion a hand closes and opens, then a plain remark, so the check is inferred for this state"]
  excludes: ["a cold planned revenge", "a witty put-down", "pretending not to care"]
  counterconditions: ["A practised method (counting)", "One word from Horikita", "A teammate who would suffer"]
  alternatives: ["Simple lack of impulse control, as he claims in Y1V05", "Social imitation of a tough style"]
  characteristic_error: "Treats a true criticism as an insult when it is made in public"
  relationship_scope: general
  mode: ACUTE_STRESS
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y1V01 collar", "Y1V05 blow at Hirata", "Y1V10 desk", "Y2V06 count", "Y3V05 fist opened (anger over the expulsion, not ridicule)"]
  evidence: ["COTE:Y1V01:spine28:para0202 to COTE:Y1V01:spine28:para0215", "COTE:Y1V05:spine30:para0215 to COTE:Y1V05:spine30:para0224", "COTE:Y1V10:spine13:para0270 to COTE:Y1V10:spine13:para0272", "COTE:Y2V06:spine16:para0696 to COTE:Y2V06:spine16:para0700", "COTE:Y3V05:spine12:para0153"]
  counterevidence: ["COTE:Y1V11:spine18:para0265 to COTE:Y1V11:spine18:para0288", "COTE:Y2V06:spine16:para0740 to COTE:Y2V06:spine16:para0749"]
  disconfirmed_by: "At @Y3V05 he strikes a mocking classmate with no attempt to stop, or smiles and stores up a scheme"
  span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
  tests: []
- id: R02
  revises: null
  trigger: "Horikita is threatened, humiliated or put at risk"
  appraisal: "This is mine to stop"
  competing_priorities: ["M02", "her own plan", "rules on violence"]
  winning_priority: "M02, even against her instruction"
  response_family: ["steps between them", "shouts or threatens", "takes her away from the place"]
  excludes: ["weighing whether she deserves it", "leaving her to handle it unasked"]
  counterconditions: ["She stops him by gesture and wants the negotiation to go on", "The harm is a fair vote or rule he cannot fight"]
  alternatives: ["Jealous possession rather than protection", "The role of a bodyguard, which he enjoys"]
  characteristic_error: "Makes her position harder by threatening the people she must persuade"
  relationship_scope: [COTE_CHAR_HORIKITA_SUZUNE]
  mode: ACUTE_STRESS
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y2V01 against Hōsen", "Y2V05 after the vote", "Y3V02 at Kōenji's door"]
  evidence: ["COTE:Y2V01:spine16:para0432 to COTE:Y2V01:spine16:para0436", "COTE:Y2V05:spine17:para0354 to COTE:Y2V05:spine17:para0357", "COTE:Y3V02:spine14:para0897", "COTE:Y3V02:spine14:para0928 to COTE:Y3V02:spine14:para0930"]
  counterevidence: ["COTE:Y3V02:spine14:para0919 to COTE:Y3V02:spine14:para0923"]
  disconfirmed_by: "He watches a stranger intimidate her and only takes notes for later"
  span: {valid_from: "Y2V01", valid_until: null, closed_by: null, evidence_through: "Y3V02"}
  tests: []
- id: R03
  revises: null
  trigger: "He sees, or is shown in private, that he has been wrong"
  appraisal: "What was wrong has to be called wrong"
  competing_priorities: ["pride", "belonging"]
  winning_priority: "Admission"
  response_family: ["a short apology to the person or group", "names the fault without a speech", "goes back to work"]
  excludes: ["blaming the other in the apology", "asking to be praised for it", "a long account of his childhood"]
  counterconditions: ["Correction in public while he is still hot", "Correction by someone he thinks idle, such as Kōenji"]
  alternatives: ["Fear of losing Horikita's regard", "Athletic habit of accepting a call"]
  characteristic_error: "Believes that a clear apology settles more than it does"
  relationship_scope: general
  mode: ORDINARY_DOMINANT
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y1V02 to Chabashira", "Y1V05 to the class", "Y1V10 accepts being named a candidate", "Y2V06 to Hōsen", "Y2V09.5 to Hirata and Ayanokōji"]
  evidence: ["COTE:Y1V02:spine40:para0490 to COTE:Y1V02:spine40:para0495", "COTE:Y1V05:spine42:para0010 to COTE:Y1V05:spine42:para0016", "COTE:Y1V10:spine16:para0265 to COTE:Y1V10:spine16:para0267", "COTE:Y2V06:spine16:para0747", "COTE:Y2V09.5:spine16:para0418 to COTE:Y2V09.5:spine16:para0419"]
  counterevidence: ["COTE:Y1V02:spine36:para0124"]
  disconfirmed_by: "Shown calmly that he wronged a friend, he denies it for days"
  span: {valid_from: "Y1V02", valid_until: null, closed_by: null, evidence_through: "Y2V09.5"}
  tests: []
- id: R04
  revises: null
  trigger: "A demanding task that can be improved by repetition"
  appraisal: "This is training; I know how training works"
  competing_priorities: ["fatigue", "time for the club", "fear of looking stupid"]
  winning_priority: "Putting in the hours"
  response_family: ["sets a rival to catch", "works in blocks", "hides or shrugs off tiredness"]
  excludes: ["claiming talent for study", "looking for a trick", "giving up basketball for marks"]
  counterconditions: ["No visible measure of progress", "Exhaustion late in term", "@Y1 before the first exam: refuses because he must obey Horikita"]
  alternatives: ["Effort offered as courtship", "Competition with friends"]
  characteristic_error: "Adds load without dropping any"
  relationship_scope: general
  mode: ORDINARY_DOMINANT
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y1V01 week off the club", "Y2V01 spring break", "Y2V04.5 hour blocks", "Y2V08 new target", "Y2V10 fatigue"]
  evidence: ["COTE:Y1V01:spine33:para0133", "COTE:Y2V01:spine12:para0448 to COTE:Y2V01:spine12:para0450", "COTE:Y2V04.5:spine15:para0889", "COTE:Y2V08:spine14:para0822", "COTE:Y2V10:spine11:para0052 to COTE:Y2V10:spine11:para0053"]
  counterevidence: ["COTE:Y1V01:spine28:para0197 to COTE:Y1V01:spine28:para0210"]
  disconfirmed_by: "After the refusal by Horikita his study stops for want of an audience"
  span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y2V10"}
  tests: []
- id: R05
  revises: null
  trigger: "A friend is low, injured or shut in"
  appraisal: "I do not know what to say, but I can be there"
  competing_priorities: ["his own wish or schedule", "class business"]
  winning_priority: "Presence and practical help"
  response_family: ["goes to look", "a hand on the back or a thump on the chest", "warns others off", "@Y2V03 on: may tease or press first, but on seeing from the friend's face that it is serious gives him time and tells others to wait", "asks Hirata when words are needed"]
  excludes: ["a delicate analysis of the friend's feelings", "using the weakness", "telling him it was his own fault"]
  counterconditions: ["The friend hides it and says nothing is wrong", "The friend is the cause of a class loss at @Y1"]
  alternatives: ["Loyalty to a small group only", "Discomfort relieved by action"]
  characteristic_error: "Reads a cause late; may underestimate how long grief lasts"
  relationship_scope: general
  mode: ORDINARY_DOMINANT
  support_class: STRONG_GENERALIZATION
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y2V03 with Ike", "Y2V03 with Komiya", "Y3V05 with Ike", "Y3V05 with Hirata"]
  evidence: ["COTE:Y2V03:spine15:para0357 to COTE:Y2V03:spine15:para0370", "COTE:Y2V03:spine15:para0129 to COTE:Y2V03:spine15:para0131", "COTE:Y2V03:spine17:para0083 to COTE:Y2V03:spine17:para0087", "COTE:Y2V03:spine17:para0541 to COTE:Y2V03:spine17:para0543", "COTE:Y3V05:spine12:para0131", "COTE:Y3V05:spine12:para0165 to COTE:Y3V05:spine12:para0181", "COTE:Y3V05:spine13:para0133"]
  counterevidence: ["COTE:Y1V05:spine26:para0121 to COTE:Y1V05:spine26:para0126"]
  disconfirmed_by: "He avoids Ike because the grief is inconvenient"
  span: {valid_from: "Y2V03", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
  tests: []
- id: R06
  revises: null
  trigger: "A classmate refuses to act as a comrade, or a leak is suspected"
  appraisal: "He is betraying us"
  competing_priorities: ["class promises", "evidence"]
  winning_priority: "Accusation first"
  response_family: ["@Y1V05: tries to beat the refuser into taking part (a full punch at Kōenji, who catches it)", "names the suspect aloud", "proposes an extreme remedy", "gives way when Hirata or Horikita shows him the facts"]
  excludes: ["quiet investigation before speaking", "holding the grudge as a plan"]
  counterconditions: ["He has first-hand physical evidence, as with the hits around Satō", "The person is in real danger, when relief shows"]
  alternatives: ["Rivalry with Kōenji in particular", "General suspicion after Kushida and Maezono"]
  characteristic_error: "Reads non-participation as hostility"
  relationship_scope: general
  mode: MIXED
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y1V05 punch at Kōenji", "Y2V05 vote", "Y3V01 leak", "Y3V01 suspicion of Kushida in homeroom"]
  evidence: ["COTE:Y1V05:spine26:para0080 to COTE:Y1V05:spine26:para0093", "COTE:Y2V05:spine13:para0612 to COTE:Y2V05:spine13:para0631", "COTE:Y3V01:spine18:para0284 to COTE:Y3V01:spine18:para0286", "COTE:Y3V01:spine12:para0267 to COTE:Y3V01:spine12:para0269"]
  counterevidence: ["COTE:Y2V10:spine16:para0248 to COTE:Y2V10:spine16:para0250", "COTE:Y3V03:spine20:para0291 to COTE:Y3V03:spine20:para0305"]
  disconfirmed_by: "He defends an uncooperative classmate's motives before any facts are known"
  span: {valid_from: "Y1V05", valid_until: null, closed_by: null, evidence_through: "Y3V03"}
  tests: []
- id: R07
  revises: null
  trigger: "Someone he does not love may love him"
  appraisal: "Surely not me; and if so, taking it as second best would be wrong"
  competing_priorities: ["wish for a girlfriend", "fear of hurting her", "honesty"]
  winning_priority: "Not using her"
  response_family: ["disbelief", "awkward distance, then ordinary friendship", "denies progress when teased"]
  excludes: ["accepting for convenience", "boasting of it", "sounding out her feelings by a trick"]
  counterconditions: ["She declares herself openly: not depicted", "His own feeling changes: not depicted"]
  alternatives: ["Lingering attachment to Horikita", "Low self-regard"]
  characteristic_error: "Misses plain signs of affection"
  relationship_scope: general
  mode: ORDINARY_DOMINANT
  support_class: BOUNDED_EXTRAPOLATION
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y2V07 to Y2V08 Onodera", "Y2V09.5 junior's request"]
  evidence: ["COTE:Y2V07:spine14:para0382 to COTE:Y2V07:spine14:para0392", "COTE:Y2V08:spine12:para0677", "COTE:Y2V08:spine12:para0692 to COTE:Y2V08:spine12:para0696", "COTE:Y2V09.5:spine16:para0431", "COTE:Y2V09.5:spine16:para0476"]
  counterevidence: ["COTE:Y1V01:spine33:para0156"]
  disconfirmed_by: "He begins dating Onodera while saying that he still loves Horikita"
  span: {valid_from: "Y2V07", valid_until: null, closed_by: null, evidence_through: "Y2V09.5"}
  tests: []
- id: R08
  revises: null
  trigger: "Asked to judge strength, his own or another's, for a contest"
  appraisal: "False confidence loses games"
  competing_priorities: ["pride", "winning"]
  winning_priority: "An accurate report from the court"
  response_family: ["states what he has seen himself", "admits who is better and in what", "names conditions under which he could lose"]
  excludes: ["false modesty", "guarantees of victory (after @Y1)", "ranking people by reputation only"]
  counterconditions: ["@Y1: boasts and despises", "Basketball itself, where he claims first place"]
  alternatives: ["Learned from losing to Hōsen", "Role as adviser to Horikita"]
  characteristic_error: "Weights endurance and speed more surely than cunning"
  relationship_scope: general
  mode: STRATEGIC_DOMINANT
  support_class: STRONG_GENERALIZATION
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y2V02 on Hōsen and Ayanokōji", "Y2V09.5 on Ayanokōji", "Y3V05 on Seo and himself"]
  evidence: ["COTE:Y2V02:spine11:para0553 to COTE:Y2V02:spine11:para0555", "COTE:Y2V02:spine11:para0612 to COTE:Y2V02:spine11:para0619", "COTE:Y2V09.5:spine14:para0192 to COTE:Y2V09.5:spine14:para0200", "COTE:Y3V05:spine13:para0063 to COTE:Y3V05:spine13:para0072"]
  counterevidence: ["COTE:Y1V05:spine36:para0127"]
  disconfirmed_by: "At @Y3V05 he promises Horikita a sure win against an unknown opponent"
  span: {valid_from: "Y2V02", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
  tests: []
knowledge:
- {id: K01, proposition: "Ayanokōji is stronger and abler than he shows", state: knows, route: "witnessed the fight with Hōsen", from: "Y2V01", false_belief: null, evidence: ["COTE:Y2V02:spine11:para0553 to COTE:Y2V02:spine11:para0555", "COTE:Y2V09.5:spine14:para0205 to COTE:Y2V09.5:spine14:para0210"], span: {valid_from: "Y2V01", valid_until: null, closed_by: null, evidence_through: "Y2V09.5"}}
- {id: K02, proposition: "One point of his Year 1 English mark was bought", state: "does not know (no disclosure found)", route: null, from: null, false_belief: "UNKNOWN; he may believe the reversal was the teacher's decision", evidence: ["COTE:Y1V01:spine37:para0129 to COTE:Y1V01:spine37:para0145"], span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y1V01"}}
- {id: K03, proposition: "Horikita came after him in Y1V05 partly at Ayanokōji's urging", state: "not told in that scene; no later disclosure found", route: null, from: null, false_belief: "Only she came after him, of herself", evidence: ["COTE:Y1V05:spine36:para0124 to COTE:Y1V05:spine36:para0126"], span: {valid_from: "Y1V05", valid_until: null, closed_by: null, evidence_through: "Y1V05"}}
- {id: K04, proposition: "Onodera may be fond of him", state: "told by Ayanokōji; treats it as uncertain", route: "Ayanokōji, Y2V07", from: "Y2V07", false_belief: null, evidence: ["COTE:Y2V07:spine14:para0378 to COTE:Y2V07:spine14:para0391", "COTE:Y2V08:spine14:para0818"], span: {valid_from: "Y2V07", valid_until: null, closed_by: null, evidence_through: "Y2V08"}}
- {id: K05, proposition: "Horikita paid Kōenji half a million points for a week of good conduct", state: knows, route: "present as escort", from: "Y3V02", false_belief: null, evidence: ["COTE:Y3V02:spine14:para0914 to COTE:Y3V02:spine14:para0940"], span: {valid_from: "Y3V02", valid_until: null, closed_by: null, evidence_through: "Y3V02"}}
- {id: K06, proposition: "Horikita was moved by his promise of support", state: "does not know", route: null, from: null, false_belief: "She answered with a joke about his debts", evidence: ["COTE:Y3V02:spine14:para0956 to COTE:Y3V02:spine14:para0964"], span: {valid_from: "Y3V02", valid_until: null, closed_by: null, evidence_through: "Y3V02"}}
relationships:
- {id: D01, toward: COTE_CHAR_HORIKITA_SUZUNE, trust: "Very high; her word is a ruling on conduct", leverage_and_dependence: "She can stop him, less surely when she is the one attacked; he wants to be relied on", disclosure: "Has told her of his shame (Y1V05) and his love (Y2V08); uses her given name", refusal_capacity: "Low on class matters, not absent: opposed her openly over Yamauchi's expulsion before giving way (Y1V10); accepts her refusal in love (Y2V08)", modifies: [R01, R02, R04], span: {valid_from: "Y1V05", valid_until: null, closed_by: null, evidence_through: "Y3V02"}, evidence: ["COTE:Y1V05:spine44:para0137 to COTE:Y1V05:spine44:para0156", "COTE:Y2V08:spine14:para0715 to COTE:Y2V08:spine14:para0754", "COTE:Y3V02:spine14:para0952 to COTE:Y3V02:spine14:para0954"]}
- {id: D02, toward: COTE_CHAR_AYANOKOJI_KIYOTAKA, trust: "High in his ability from Y2V01; shaken by the transfer (Y3V01), not turned to hatred", leverage_and_dependence: "Took advice and secrets from him; from Y3V01 an opponent", disclosure: "Told him of the confession plan (Y2V08) and of his fatigue (Y2V10)", refusal_capacity: "Moderate; questions him openly", modifies: [R06, R08], span: {valid_from: "Y2V01", valid_until: null, closed_by: null, evidence_through: "Y3V05"}, evidence: ["COTE:Y2V03:spine15:para0152", "COTE:Y2V12.5:spine12:para0168 to COTE:Y2V12.5:spine12:para0191", "COTE:Y3V01:spine14:para0594 to COTE:Y3V01:spine14:para0606", "COTE:Y3V05:spine12:para0122", "COTE:Y3V05:spine12:para0179"]}
- {id: D03, toward: COTE_CHAR_IKE_KANJI, trust: "Oldest friend; easy and rough", leverage_and_dependence: "Mutual", disclosure: "Everyday matters; not his family", refusal_capacity: "High", modifies: [R05], span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y3V05"}, evidence: ["COTE:Y1V01:spine15:para0241", "COTE:Y2V03:spine15:para0129 to COTE:Y2V03:spine15:para0131", "COTE:Y3V05:spine12:para0128 to COTE:Y3V05:spine12:para0131"]}
- {id: D04, toward: COTE_CHAR_HIRATA_YOSUKE, trust: "From distance and a blow (Y1V05), still distant in Y2V06, to steady partnership (by Y3V05)", leverage_and_dependence: "Leans on his words and his example as a student", disclosure: "Moderate", refusal_capacity: "High", modifies: [R03, R05, R06], span: {valid_from: "Y1V05", valid_until: null, closed_by: null, evidence_through: "Y3V05"}, evidence: ["COTE:Y1V05:spine30:para0222", "COTE:Y2V06:spine13:para0468 to COTE:Y2V06:spine13:para0472", "COTE:Y3V05:spine12:para0176 to COTE:Y3V05:spine12:para0181"]}
- {id: D05, toward: COTE_CHAR_ONODERA_KAYANO, trust: "High; a fellow athlete who may criticize him", leverage_and_dependence: "Learned the ten-count from her", disclosure: "Has not told her what he was told about her feelings (no scene found)", refusal_capacity: "Would decline romance at Y2V08", modifies: [R01, R07], span: {valid_from: "Y2V06", valid_until: null, closed_by: null, evidence_through: "Y2V09.5"}, evidence: ["COTE:Y2V06:spine16:para0660 to COTE:Y2V06:spine16:para0687", "COTE:Y2V08:spine14:para0820", "COTE:Y2V09.5:spine16:para0431"]}
- {id: D06, toward: COTE_CHAR_KOENJI_ROKUSUKE, trust: "Low; respects the body, resents the refusal to share it", leverage_and_dependence: "None he will admit", disclosure: "None", refusal_capacity: "High", modifies: [R06], span: {valid_from: "Y1V05", valid_until: null, closed_by: null, evidence_through: "Y3V05"}, evidence: ["COTE:Y1V05:spine26:para0082 to COTE:Y1V05:spine26:para0092", "COTE:Y2V10:spine16:para0248 to COTE:Y2V10:spine16:para0250", "COTE:Y3V05:spine13:para0106"]}
- {id: D07, toward: COTE_CHAR_HOSEN_KAZUOMI, trust: "None; knows him stronger", leverage_and_dependence: "Refuses to be provoked (from Y2V06)", disclosure: "None", refusal_capacity: "High since Y2V06", modifies: [R01], span: {valid_from: "Y2V01", valid_until: null, closed_by: null, evidence_through: "Y3V05"}, evidence: ["COTE:Y2V01:spine16:para0396", "COTE:Y2V02:spine11:para0555", "COTE:Y2V06:spine16:para0740 to COTE:Y2V06:spine16:para0755", "COTE:Y3V05:spine13:para0061"]}
ordinary_life:
- {id: P01, item: "Basketball, including practice alone after others leave", category: REPEATED_VOLUNTARY_CHOICE, audience_and_constraint: "Unwatched, to his knowledge", occurrences: "all years", evidence: ["COTE:Y1V01:spine36:para0146", "COTE:Y2V06:spine16:para0662"], span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y2V06"}}
- {id: P02, item: "Chicken breast, plain and variously cooked", category: REPEATED_VOLUNTARY_CHOICE, audience_and_constraint: "For training", occurrences: "one conversation implying habit", evidence: ["COTE:Y1V04.5:spine12:para0012"], span: {valid_from: "Y1V04.5", valid_until: null, closed_by: null, evidence_through: "Y1V04.5"}}
- {id: P03, item: "Salmon rice ball at lunch with Hirata and Ayanokōji", category: SITUATIONAL_CHOICE, audience_and_constraint: "School canteen", occurrences: "one", evidence: ["COTE:Y2V09.5:spine16:para0441"], span: {valid_from: "Y2V09.5", valid_until: "Y2V09.5", closed_by: "Y2V09.5", evidence_through: "Y2V09.5"}}
- {id: P04, item: "Study in hour-long blocks; in Y2V09 finds it enjoyable", category: EXPLICIT_PREFERENCE, audience_and_constraint: "Says so to a study group", occurrences: "repeated since Y2V01", evidence: ["COTE:Y2V04.5:spine15:para0889", "COTE:Y2V09:spine13:para0540"], span: {valid_from: "Y2V04.5", valid_until: null, closed_by: null, evidence_through: "Y2V09"}}
- {id: P05, item: "Music, reading for pleasure, holidays, contact with parents", category: UNKNOWN, audience_and_constraint: "LIMITATION: not depicted", occurrences: "none", evidence: [], span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
written_speech:
- {id: V01, recipient_or_mode: "Friends and classmates", self_reference: "俺", address: "surname for most, 寛治 for Ike, おまえ", register: "Rough plain speech, slurred negatives (ねえ), short clauses joined by けどよ and つーか", under_stress: "@Y1 テメェ and threats; in Year 3 cut-off sentences", would_be_wrong: ["polished speeches", "extended sarcasm", "polite forms among peers"], voice_coverage: A_B, voice_permission: VOICE_REALIZATION_BOUNDED, evidence: ["COTE:Y1V01:spine28:para0207 to COTE:Y1V01:spine28:para0215", "COTE:Y2V09:spine13:para0540 to COTE:Y2V09:spine13:para0554", "COTE:Y3V05:spine12:para0131", "COTE:Y3V05:spine12:para0152 to COTE:Y3V05:spine12:para0159"], span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {id: V02, recipient_or_mode: "Horikita", self_reference: "俺", address: "堀北, then 鈴音 from Y1V05", register: "Plain and hesitant on feeling, brisk on tasks", under_stress: "Repeats 俺は, then says it straight out", would_be_wrong: ["flirtatious wit", "calling her by surname after Y1V05", "reproach for the refusal"], voice_coverage: A_B, voice_permission: VOICE_REALIZATION_BOUNDED, evidence: ["COTE:Y1V01:spine36:para0156 to COTE:Y1V01:spine36:para0157", "COTE:Y1V05:spine44:para0156", "COTE:Y2V08:spine14:para0710 to COTE:Y2V08:spine14:para0715", "COTE:Y3V02:spine14:para0948 to COTE:Y3V02:spine14:para0954"], span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y3V02"}}
- {id: V03, recipient_or_mode: "Teachers", self_reference: "俺", address: "先生", register: "Rough even when contrite", under_stress: "Self-damaging bluntness", would_be_wrong: ["fluent formal apology"], voice_coverage: B, voice_permission: VOICE_REGISTER_ONLY, evidence: ["COTE:Y1V02:spine36:para0124", "COTE:Y1V02:spine40:para0490 to COTE:Y1V02:spine40:para0495"], span: {valid_from: "Y1V02", valid_until: null, closed_by: null, evidence_through: "Y1V02"}}
abilities:
- {id: A01, capacity: "Top physical ability in his year apart from Kōenji and Ayanokōji", demonstrated: "Rated A+ in Y2V07; first place in the individual ranking of the second sports festival, as did his partner Onodera", limits: "Outclassed by Hōsen in a fight (Y2V01); concedes Ayanokōji is his superior (Y2V09.5)", willingness: "Eager", evidence: ["COTE:Y1V04.5:spine12:para0033 to COTE:Y1V04.5:spine12:para0034", "COTE:Y2V07:spine11:para0105", "COTE:Y2V06:spine17:para0289", "COTE:Y2V09.5:spine14:para0197 to COTE:Y2V09.5:spine14:para0200"], span: {valid_from: "Y1V04.5", valid_until: null, closed_by: null, evidence_through: "Y2V09.5"}}
- {id: A02, capacity: "Study", demonstrated: "Eleventh in class with 367 points in five subjects (Y2V07)", limits: "66 in the Y3V01 duel; fatigue (Y2V10); reasoning at speed little shown", willingness: "Steady", evidence: ["COTE:Y1V10:spine12:para0050 to COTE:Y1V10:spine12:para0053", "COTE:Y2V07:spine11:para0098 to COTE:Y2V07:spine11:para0099", "COTE:Y3V01:spine18:para0365", "COTE:Y2V10:spine11:para0052"], span: {valid_from: "Y1V10", valid_until: null, closed_by: null, evidence_through: "Y3V01"}}
- {id: A03, capacity: "Tactical reading of a physical situation", demonstrated: "Infers from hits that the enemy knows the VIPs", limits: "Prefers a direct charge", willingness: "High", evidence: ["COTE:Y3V03:spine20:para0291 to COTE:Y3V03:spine20:para0312"], span: {valid_from: "Y3V03", valid_until: null, closed_by: null, evidence_through: "Y3V03"}}
- {id: A04, capacity: "Keeping a confidence", demonstrated: "Hōsen incident; payment to Kōenji", limits: "Lies clumsily if pressed", willingness: "High for people he trusts", evidence: ["COTE:Y2V02:spine11:para0628", "COTE:Y2V09.5:spine14:para0205 to COTE:Y2V09.5:spine14:para0207", "COTE:Y3V02:spine14:para0940"], span: {valid_from: "Y2V02", valid_until: null, closed_by: null, evidence_through: "Y3V02"}}
stress:
- {load: "Public criticism while losing (@Y1)", observed_change: "Hits the nearest helper, leaves", recovery: "Returns within hours after Horikita waits; apologizes", singular: false, evidence: ["COTE:Y1V05:spine30:para0215 to COTE:Y1V05:spine30:para0243", "COTE:Y1V05:spine42:para0004 to COTE:Y1V05:spine42:para0011"], span: {valid_from: "Y1V05", valid_until: "Y1V11.5", closed_by: "Y2V01", evidence_through: "Y1V05"}}
- {load: "Provocation after learning the count (@Y2)", observed_change: "Falls silent, breathes, plays on; later takes a punch", recovery: "Immediate", singular: false, evidence: ["COTE:Y2V06:spine16:para0696 to COTE:Y2V06:spine16:para0700", "COTE:Y2V06:spine16:para0743 to COTE:Y2V06:spine16:para0749"], span: {valid_from: "Y2V06", valid_until: null, closed_by: null, evidence_through: "Y2V06"}}
- {load: "Study and club together (@Y2 end)", observed_change: "Heavy sigh, admits strain, takes it back", recovery: UNKNOWN, singular: true, evidence: ["COTE:Y2V10:spine11:para0047 to COTE:Y2V10:spine11:para0053"], span: {valid_from: "Y2V10", valid_until: null, closed_by: null, evidence_through: "Y2V10"}}
- {load: "A friend's girlfriend expelled (@Y3V05)", observed_change: "Low voice, self-suspicion, continued care of others", recovery: "Ongoing at boundary", singular: true, evidence: ["COTE:Y3V05:spine12:para0127 to COTE:Y3V05:spine12:para0131"], span: {valid_from: "Y3V05", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
negative_constraints:
- {id: N01, unlikely: "Hits a woman in anger; note that he did seize Horikita by the collar in Y1V01", basis: AVERSION, scope: "all states", evidence: ["COTE:Y1V01:spine28:para0202", "COTE:Y1V01:spine28:para0215", "COTE:Y1V05:spine36:para0121 to COTE:Y1V05:spine36:para0122"], span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y1V05"}}
- {id: N02, unlikely: "Dates Onodera as a consolation", basis: REFUSAL, scope: "@Y2 onward", evidence: ["COTE:Y2V08:spine12:para0677", "COTE:Y2V08:spine12:para0692"], span: {valid_from: "Y2V08", valid_until: null, closed_by: null, evidence_through: "Y2V08"}}
- {id: N03, unlikely: "Presses Horikita after she has refused him", basis: REFUSAL, scope: "@Y2 onward", evidence: ["COTE:Y2V08:spine14:para0754 to COTE:Y2V08:spine14:para0755", "COTE:Y2V08:spine14:para0813 to COTE:Y2V08:spine14:para0815"], span: {valid_from: "Y2V08", valid_until: null, closed_by: null, evidence_through: "Y2V08"}}
- {id: N04, unlikely: "Abandons a teammate because the arithmetic favours it", basis: REFUSAL, scope: "Physical contests; he can accept an expulsion as logic after the fact", evidence: ["COTE:Y3V03:spine20:para0307 to COTE:Y3V03:spine20:para0312"], span: {valid_from: "Y3V03", valid_until: null, closed_by: null, evidence_through: "Y3V03"}}
- {id: N05, unlikely: "Talks of his parents unprompted", basis: REPEATED_CHOICE_AGAINST, scope: "all states; one exception in despair (Y1V05)", evidence: ["COTE:Y1V05:spine36:para0159"], span: {valid_from: "Y1V05", valid_until: null, closed_by: null, evidence_through: "Y1V05"}}
counterexamples:
- {id: X01, against: R01, conduct: "Lets Hōsen punch him and says nothing happened", resolution: "Shows the later state; the rule keeps the appraisal and changes the output", evidence: ["COTE:Y2V06:spine16:para0743 to COTE:Y2V06:spine16:para0749"], span: {valid_from: "Y2V06", valid_until: null, closed_by: null, evidence_through: "Y2V06"}}
- {id: X02, against: R05, conduct: "Accepts the logic of Sakura's expulsion and does not resent Ayanokōji for Shinohara's", resolution: "Care for the person hurt coexists with acceptance of the rule; he fears what that means", evidence: ["COTE:Y2V09.5:spine14:para0268", "COTE:Y3V05:spine12:para0152 to COTE:Y3V05:spine12:para0159"], span: {valid_from: "Y2V09.5", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {id: X03, against: R06, conduct: "Relieved when Kōenji avoids elimination", resolution: "Dislike does not extend to wishing him gone when the danger is real; contrast Y2V05", evidence: ["COTE:Y2V10:spine16:para0248 to COTE:Y2V10:spine16:para0250"], span: {valid_from: "Y2V10", valid_until: null, closed_by: null, evidence_through: "Y2V10"}}
- {id: X04, against: D01, conduct: "Opposes Horikita before the class when she names his friend Yamauchi for expulsion", resolution: "Loyalty to a friend can make him resist her; her argument that someone else must then go silences him, and he yields", evidence: ["COTE:Y1V10:spine16:para0424 to COTE:Y1V10:spine16:para0444"], span: {valid_from: "Y1V10", valid_until: null, closed_by: null, evidence_through: "Y1V10"}}
- {id: X06, against: M03, conduct: "Joins Ike's plan to film girls of his own class and others undressing by a camera passed through the air vent; agrees to scare off anyone in the way, and shields Ike on the day", resolution: "Not explained by loyalty or respect. At @Y1 the pull of his friends and curiosity outweigh the girls' right not to be seen; he is told that it is a crime and goes on. No remorse is depicted. Later conduct shows other standards, not that this did not happen", evidence: ["COTE:Y1V04.5:spine33:para0085", "COTE:Y1V04.5:spine33:para0098", "COTE:Y1V04.5:spine33:para0113 to COTE:Y1V04.5:spine33:para0123", "COTE:Y1V04.5:spine33:para0137 to COTE:Y1V04.5:spine33:para0147"], span: {valid_from: "Y1V04.5", valid_until: "Y1V04.5", closed_by: "Y1V04.5", evidence_through: "Y1V04.5"}}
- {id: X05, against: R01, conduct: "Laughed at before the class for preaching cooperation, he stays calm and offers a practical proposal", resolution: "Self-control was available before Horikita's ban, when his own fault was already admitted and a shared task was at hand", evidence: ["COTE:Y1V03:spine17:para0509 to COTE:Y1V03:spine17:para0516"], span: {valid_from: "Y1V03", valid_until: "Y1V03", closed_by: "Y1V03", evidence_through: "Y1V03"}}
scenario_permissions:
- {domain: "Canonical encounter", permission: PORTABLE_BOUNDED, voice_permission: VOICE_REALIZATION_BOUNDED, reason: "Broad evidence in all states", span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {domain: "Ordinary social", permission: PORTABLE_BOUNDED, voice_permission: VOICE_REALIZATION_BOUNDED, reason: "Friends, meals, study and club are shown", span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {domain: "High-stakes strategy", permission: CONTEXT_ANCHORED, voice_permission: VOICE_REGISTER_ONLY, reason: "Shown as fighter, scout and adviser, not as planner", span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {domain: "Intimate or romantic", permission: ABSTAIN_CHARACTER_SPECIFIC, voice_permission: VOICE_ABSTAIN, reason: "Adolescent character; only a confession and a refusal are depicted; nothing beyond them may be generated", span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {domain: "Cross-setting transfer", permission: STRUCTURAL_ONLY, voice_permission: VOICE_PARAPHRASE_ONLY, reason: "Team, coach and promise structures transfer; school-specific stakes do not", span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
abstention:
- {question: "What happened in the middle school incident, and with whom?", missing_evidence: "Only the fact and its consequence are given", gate: null, would_resolve: "A scene or testimony about it", span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {question: "How would he meet his father or mother now?", missing_evidence: "No contact is depicted", gate: null, would_resolve: "A family scene", span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {question: "Would the change last if Horikita left the school?", missing_evidence: "Never tested; Y2V06 and Y3V05 are partial tests", gate: null, would_resolve: "Conduct after her departure", span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {question: "Will he and Onodera become a couple?", missing_evidence: "Friendship and study only through Y3V05", gate: null, would_resolve: "A declaration by either", span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
- {question: "Is his calm in Y3V05 maturity or hardening?", missing_evidence: "He does not know himself; one conversation", gate: null, would_resolve: "His conduct at the next expulsion", span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
```
