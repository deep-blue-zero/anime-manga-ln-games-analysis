---
title: "Amasawa Ichika: reconstruction model through Year 3 Volume 5"
series: "Classroom of the Elite / ようこそ実力至上主義の教室へ"
artifact_type: character_reconstruction_model
status: active_provisional
authority_state: accepted_at_boundary_Y3V05
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
character_id: COTE_CHAR_AMASAWA_ICHIKA
source_boundary: Y3V05
model_version: '1.0'
basis_commit: 7e748fb0688baec7d2b4a1b2f84ee46babbae1cb
calibration: NOT_CALIBRATED_BEYOND_Y2SL
validation_status: "Reviewed against the source by a non-author; sealed probe results and limits in COTE_CHARACTER_VALIDATION_RECORD.md"
do_not_use_as_literary_evidence: true
created_at: '2026-12-22'
---

# Amasawa Ichika: operational model

Amasawa Ichika (class 1-A in Year 2, 2-A in Year 3) was raised in the White Room, the secret training institution of Ayanokōji Atsuomi, and sent to the school to help expel his son, Ayanokōji Kiyotaka, whom she secretly admired. The model's centre is watching: she tests people for amusement and information, intervenes sideways, and avoids choosing between attachments. Its open question is whether the small claim to self-decision that ends her Year 3 Volume 5 monologue will ever become an act.

Use it with the monograph. What she says of herself is SELF_REPORT; what Ayanokōji, Horikita Suzune or Nanase Tsubasa says of her is attribution. Everything about her father's present plans is Nanase's report.

```yaml
identity:
  character_id: COTE_CHAR_AMASAWA_ICHIKA
  names: {ja: "天沢一夏", romanized: "Amasawa Ichika", aliases: ["天沢", "天沢さん", "一夏", "一夏ちゃん"]}
  registry_entity_id: null
  monograph: "../../05 Character Monographs/COTE_CHAR_MONOGRAPH_AMASAWA_ICHIKA_THROUGH_Y3V05.md"
source_boundary:
  admitted_through: Y3V05
  excluded: ["Y1FF and Y2SL guidebooks", "illustrations", "any adaptation"]
  inspection_lanes: [TEXT]
  interior_access: "First person in Y2V04 spine12, Y3V05 spine11 and spine16; close third person in Y2V04.5 spine13 and spine16, Y3V01 spine15, Y3V04 spine15"
  analyst_exposure: "All named scenes through Y3V05 located by name search; principal scenes read at source"
envelope:
  behavioral_breadth: robust
  temporal_continuity: robust
  relationship_coverage: diverse
  motive_access: direct
  ordinary_life: present
  stress: robust
  written_voice: A
  negative_constraints: strong
states:
- id: S-Y2
  selector: "@Y2"
  polity: "Class 1-A; nominally an agent of the White Room until struck off in Y2V04"
  role: "Covert agent who works against her own mission; after Y2V07 a student without a purpose"
  self_conception: "An experiment who always doubted the experimenters; from Y2V11, someone without value"
  dominant_tensions: ["Admired senior against companion of her own cohort", "Pleasure in school against having no place outside it"]
  changes_from_prior: []
  span: {valid_from: "Y2V01", valid_until: "Y2V12.5", closed_by: "Y3V01", evidence_through: "Y2V12"}
- id: S-Y3V04
  selector: "@Y3V04"
  polity: "Class 2-A, unattached to its affairs"
  role: "In Y3V04: informal investigator of Nanase for Ayanokōji; object of Nanase's recruitment"
  self_conception: "In Y3V04: a failed but proud White Room student who still has regrets"
  dominant_tensions: ["Y3V04: dream of returning at his side against knowing it cannot happen", "Y3V04: an unverifiable threat to her future"]
  changes_from_prior:
  - {what: "White Room spoken of as pride and lost home, no longer mainly as a cage", change_cause: CONTEXT, evidence: ["COTE:Y3V04:spine15:para0174 to COTE:Y3V04:spine15:para0175", "COTE:Y3V04:spine15:para0203"]}
  - {what: "Hears that her father means to sell her", change_cause: KNOWLEDGE, evidence: ["COTE:Y3V04:spine15:para0215 to COTE:Y3V04:spine15:para0231"]}
  span: {valid_from: "Y3V01", valid_until: "Y3V04", closed_by: "Y3V05", evidence_through: "Y3V04"}
- id: S-Y3V05
  selector: "@Y3V05"
  polity: "Class 2-A; expressly on neither Nanase's side nor Ishigami's"
  role: "Observer who has agreed to attend Nanase's disclosure and reports selectively"
  self_conception: "Unsure whether she is free; claims at least the right not to wait to be handed over"
  dominant_tensions: ["Wants him to stay against thinking the choice is his", "Neutrality against her own threatened future"]
  changes_from_prior:
  - {what: "Restraint toward him now has a stated reason that could cover others: choosing for someone's sake may not differ from controlling him", change_cause: KNOWLEDGE, evidence: ["COTE:Y3V05:spine11:para0043 to COTE:Y3V05:spine11:para0050"]}
  span: {valid_from: "Y3V05", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
history:
- {id: H01, event: "Conceived outside the body and raised in the White Room, fifth generation; never met her parents", occurred: "before Y1V01", disclosed: "Y2V04", known_to_character: "In Y2V04 says inwardly that she has never seen their faces, does not know where they are or why she was put in the White Room, was only told that both were extremely able, and is, put bluntly, not interested", evidence: ["COTE:Y2V04:spine12:para0002 to COTE:Y2V04:spine12:para0015", "COTE:Y2V04:spine13:para0175"], span: {valid_from: "before Y1V01", valid_until: null, closed_by: null, evidence_through: "Y2V04"}}
- {id: H02, event: "A rich patron, 天沢社長, lets Atsuomi do as he likes with his first daughter, a test-tube child he has never visited; identity with Ichika is a strong inference (same title in COTE:Y3V04:spine15:para0230). His second child, not yet born, is someone else", occurred: "V00", disclosed: "V00", known_to_character: "not shown to know", evidence: ["COTE:V00:spine55:para0052", "COTE:V00:spine55:para0079 to COTE:V00:spine55:para0086"], span: {valid_from: "V00", valid_until: null, closed_by: null, evidence_through: "Y3V04"}}
- {id: H03, event: "Improves Hōsen Kazuomi's knife plan against Ayanokōji and, on his reading, leaves him the clues", occurred: "Y2V01", disclosed: "Y2V01, Y2V02", known_to_character: "knows; admits it", evidence: ["COTE:Y2V01:spine18:para0042 to COTE:Y2V01:spine18:para0048", "COTE:Y2V02:spine12:para0520 to COTE:Y2V02:spine12:para0557"], span: {valid_from: "Y2V01", valid_until: null, closed_by: null, evidence_through: "Y2V02"}}
- {id: H04, event: "Beats Kushida; holds off Horikita and Ibuki while already bruised by an adult's punishment; is struck off by the White Room", occurred: "Y2V03 to Y2V04", disclosed: "Y2V03, Y2V04, Y2V04.5", known_to_character: "knows", evidence: ["COTE:Y2V03:spine20:para0494 to COTE:Y2V03:spine20:para0582", "COTE:Y2V04:spine18:para0888 to COTE:Y2V04:spine18:para0899", "COTE:Y2V04:spine18:para1265", "COTE:Y2V04.5:spine16:para0743"], span: {valid_from: "Y2V03", valid_until: null, closed_by: null, evidence_through: "Y2V04.5"}}
- {id: H05, event: "Tries to stop Yagami Takuya in the council room and leaves at his side when adults remove him", occurred: "Y2V07", disclosed: "Y2V07", known_to_character: "knows", evidence: ["COTE:Y2V07:spine17:para0444 to COTE:Y2V07:spine17:para0469"], span: {valid_from: "Y2V07", valid_until: null, closed_by: null, evidence_through: "Y2V07"}}
- {id: H06, event: "Plans to injure Nagumo Miyabi; is stopped by Ayanokōji's message that she still has value", occurred: "Y2V11", disclosed: "Y2V11", known_to_character: "knows", evidence: ["COTE:Y2V11:spine18:para0192 to COTE:Y2V11:spine18:para0285"], span: {valid_from: "Y2V11", valid_until: null, closed_by: null, evidence_through: "Y2V11"}}
- {id: H07, event: "Told by Nanase of a father who is arranging to sell her", occurred: "alleged for Y3V04", disclosed: "Y3V04", known_to_character: "has heard it; doubts it may be inflated", evidence: ["COTE:Y3V04:spine15:para0213 to COTE:Y3V04:spine15:para0241", "COTE:Y3V05:spine11:para0009 to COTE:Y3V05:spine11:para0021"], span: {valid_from: "Y3V04", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
motives:
- id: M01
  motive: "See for herself and enjoy it"
  protected_interest: "The one activity that was never assigned to her"
  basis: SELF_REPORT
  yields_to: ["A request from Ayanokōji", "M03 at breaking point"]
  span: {valid_from: "Y2V01", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
  evidence: ["COTE:Y2V01:spine13:para0896", "COTE:Y3V05:spine11:para0051 to COTE:Y3V05:spine11:para0055"]
- id: M02
  motive: "Keep Ayanokōji Kiyotaka undamaged and stay near him"
  protected_interest: "The person she measured herself against and approved"
  basis: SELF_REPORT
  yields_to: ["Her view that the last choice is his (from Y3V05)", "His fondness for Shiina Hiyori (from Y3V05)"]
  span: {valid_from: "Y2V04", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
  evidence: ["COTE:Y2V04:spine13:para0158 to COTE:Y2V04:spine13:para0188", "COTE:Y3V05:spine11:para0046", "COTE:Y3V05:spine12:para0691 to COTE:Y3V05:spine12:para0693"]
- id: M03
  motive: "Loyalty to Yagami Takuya and, after Y2V07, to his memory"
  protected_interest: "The only long companionship she has had"
  basis: SELF_REPORT
  yields_to: ["Nothing cleanly; she balances it against M02 until Y2V07"]
  span: {valid_from: "before Y1V01", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
  evidence: ["COTE:Y2V04:spine12:para0030 to COTE:Y2V04:spine12:para0033", "COTE:Y2V11:spine18:para0236 to COTE:Y2V11:spine18:para0239", "COTE:Y3V05:spine11:para0026 to COTE:Y3V05:spine11:para0030"]
- id: M04
  motive: "Have some say in what becomes of her"
  protected_interest: "From Y2V04: a freer life than one spent shut in the White Room and staked on its ideal, which she calls an unhappy thing; from Y3V05: not being handed over"
  basis: SELF_REPORT
  yields_to: ["From Y3V04: doubt that she is free or worth protecting"]
  span: {valid_from: "Y2V04", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
  evidence: ["COTE:Y2V04:spine12:para0022 to COTE:Y2V04:spine12:para0023", "COTE:Y3V05:spine11:para0056 to COTE:Y3V05:spine11:para0060", "COTE:Y3V04:spine15:para0238 to COTE:Y3V04:spine15:para0241"]
rules:
- id: R01
  revises: null
  trigger: "Someone new, or newly important to Ayanokōji, comes within reach"
  appraisal: "Something to be tried out"
  competing_priorities: ["M01", "discretion"]
  winning_priority: "M01"
  response_family: ["sets a frivolous condition and changes it", "asks an indecent or impossible question to see the reaction", "invites herself along"]
  excludes: ["stating plainly what she wants to learn", "polite small talk for its own sake"]
  counterconditions: ["The other person hits on her origin: she freezes, then drops the act", "Ayanokōji tells her to stop"]
  alternatives: ["Pure malice", "Jealousy alone"]
  characteristic_error: "Underrates people from outside the White Room until they surprise her"
  relationship_scope: general
  mode: ORDINARY_DOMINANT
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y2V01 strength test, then cooking test", "Y2V09 Kushida", "Y3V01 Ichinose"]
  evidence: ["COTE:Y2V01:spine13:para0799 to COTE:Y2V01:spine13:para0896", "COTE:Y2V09:spine13:para0148 to COTE:Y2V09:spine13:para0198", "COTE:Y3V01:spine15:para0299 to COTE:Y3V01:spine15:para0301"]
  counterevidence: ["COTE:Y3V02:spine19:para0065 to COTE:Y3V02:spine19:para0066"]
  disconfirmed_by: "She meets someone who matters to him and lets the person pass without a probe or a look"
  span: {valid_from: "Y2V01", valid_until: null, closed_by: null, evidence_through: "Y3V02"}
  tests: []
- id: R02
  revises: null
  trigger: "Someone other than Yagami is about to damage Ayanokōji"
  appraisal: "Mine to stop, and not worth asking about"
  competing_priorities: ["her own safety", "the victim's safety", "M02"]
  winning_priority: "M02"
  response_family: ["intercepts in person", "threatens or strikes when a joke fails", "stops exactly when the need ends"]
  excludes: ["regret for the person hurt", "a full report to him"]
  counterconditions: ["He forbids it or is present and stronger", "Year 3: she talks and delays instead of striking"]
  alternatives: ["Enjoyment of fighting", "Covering for Yagami rather than protecting Ayanokōji"]
  characteristic_error: "Treats what others suffer as a matter of their nerve"
  relationship_scope: "on behalf of Ayanokōji Kiyotaka"
  mode: ACUTE_STRESS
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y2V03 Kushida", "Y2V04 club taken from an attacker, by inference", "Y3V05 deflects Nanase's disclosure by talk"]
  evidence: ["COTE:Y2V03:spine20:para0494 to COTE:Y2V03:spine20:para0554", "COTE:Y2V04.5:spine16:para0679 to COTE:Y2V04.5:spine16:para0680", "COTE:Y2V04:spine13:para0240 to COTE:Y2V04:spine13:para0262", "COTE:Y3V05:spine16:para0293 to COTE:Y3V05:spine16:para0332"]
  counterevidence: ["COTE:Y2V01:spine18:para0042 to COTE:Y2V01:spine18:para0048"]
  disconfirmed_by: "She knowingly leaves a real threat to him unhindered, though she could stop it and has no rival loyalty"
  span: {valid_from: "Y2V03", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
  tests: []
- id: R03
  revises: null
  trigger: "Two attachments, or two camps she half understands, pull in opposite directions"
  appraisal: "They cannot be weighed against each other"
  competing_priorities: ["M02", "M03", "M01"]
  winning_priority: "Not choosing"
  response_family: ["announces that she will watch", "spoils small moves on both sides", "tells each less than she knows"]
  excludes: ["declaring for one side", "warning the third parties who will be hurt"]
  counterconditions: ["One of the two is already breaking down in front of her: she steps in, late", "She offers someone else the means to decide it"]
  alternatives: ["Deference to Ayanokōji presented as neutrality", "Simple amusement"]
  characteristic_error: "Takes abstention for harmlessness"
  relationship_scope: general
  mode: STRATEGIC_DOMINANT
  support_class: STRONG_GENERALIZATION
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y2V04.5 between Yagami and Ayanokōji", "Y3V05 between Nanase and Ishigami"]
  evidence: ["COTE:Y2V04:spine12:para0030 to COTE:Y2V04:spine12:para0034", "COTE:Y2V04.5:spine16:para0744 to COTE:Y2V04.5:spine16:para0746", "COTE:Y3V05:spine11:para0049 to COTE:Y3V05:spine11:para0050", "COTE:Y3V05:spine16:para0230"]
  counterevidence: ["COTE:Y2V07:spine15:para0446 to COTE:Y2V07:spine15:para0473", "COTE:Y2V06:spine14:para0922 to COTE:Y2V06:spine14:para0926", "COTE:Y2V07:spine17:para0455 to COTE:Y2V07:spine17:para0457"]
  disconfirmed_by: "She openly joins one camp before events force her"
  span: {valid_from: "Y2V04", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
  tests: []
- id: R04
  revises: null
  trigger: "Ayanokōji asks something of her or shows that he has thought of her"
  appraisal: "He noticed me"
  competing_priorities: ["pride", "grievance over Yagami", "M02"]
  winning_priority: "M02"
  response_family: ["agrees at once", "sees his motive and lets it stand", "thanks him lightly"]
  excludes: ["bargaining for a return", "vengeance on him for Yagami"]
  counterconditions: ["UNKNOWN in Year 3: a request that would cost her the right to decide her own future"]
  alternatives: ["Fear of him after Y2V07", "Trained obedience transferred to him"]
  characteristic_error: "Lets his regard stand for her own worth"
  relationship_scope: "Ayanokōji Kiyotaka only"
  mode: MIXED
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y2V07 goes to watch the council room, but shows herself although he told her not to", "Y2V08 would leave at his word", "Y2V11 message", "Y2V12 errand"]
  evidence: ["COTE:Y2V08:spine12:para0440 to COTE:Y2V08:spine12:para0449", "COTE:Y2V11:spine18:para0273 to COTE:Y2V11:spine18:para0277", "COTE:Y2V12:spine13:para0333 to COTE:Y2V12:spine13:para0351"]
  counterevidence: ["COTE:Y2V04:spine12:para0030 to COTE:Y2V04:spine12:para0032", "COTE:Y2V07:spine15:para0506", "COTE:Y2V07:spine17:para0444 to COTE:Y2V07:spine17:para0457"]
  disconfirmed_by: "She refuses him, or acts on a grudge against him"
  span: {valid_from: "Y2V07", valid_until: null, closed_by: null, evidence_through: "Y2V12"}
  tests: []
- id: R05
  revises: null
  trigger: "Someone offers to secure his future, or hers, on condition of her help"
  appraisal: "A sale, perhaps honest; and is it ours to decide?"
  competing_priorities: ["M02", "M04", "M01"]
  winning_priority: "Reserve"
  response_family: ["laughs, probes, asks for time", "promises nothing", "helps as far as curiosity goes and holds back part of what she learned"]
  excludes: ["enlisting out of fear", "denouncing the recruiter", "steering him for his own good"]
  counterconditions: ["A chance to hear facts about him that she lacks: she asks to be included", "Proof that the threat to her is real: UNKNOWN"]
  alternatives: ["Worship: she wants what he wants, and expects him to choose the White Room", "Low estimate of her own market value"]
  characteristic_error: "Leaves the person being used uninformed"
  relationship_scope: "Nanase Tsubasa chiefly"
  mode: STRATEGIC_DOMINANT
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y3V04 pool", "Y3V05 café and library"]
  evidence: ["COTE:Y3V04:spine15:para0203 to COTE:Y3V04:spine15:para0241", "COTE:Y3V05:spine11:para0043 to COTE:Y3V05:spine11:para0050", "COTE:Y3V05:spine16:para0424 to COTE:Y3V05:spine16:para0441", "COTE:Y3V05:spine17:para0050"]
  counterevidence: ["COTE:Y3V05:spine16:para0413"]
  disconfirmed_by: "She commits to Nanase's plan, or tries to push him toward a future, without a request from him"
  span: {valid_from: "Y3V04", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
  tests: []
- id: R06
  revises: null
  trigger: "She wants to know something and has time"
  appraisal: "Follow and see; do not jump at the first pattern"
  competing_priorities: ["M01", "official duties"]
  winning_priority: "M01"
  response_family: ["tails unseen", "eavesdrops", "builds a guess, objects to it, checks again", "admits what she cannot see"]
  excludes: ["asking the person watched", "claiming certainty about a hidden purpose"]
  counterconditions: ["Jealousy colours the question; she notices this herself"]
  alternatives: ["Trained reflex without pleasure"]
  characteristic_error: "Sees a harm coming and goes on observing"
  relationship_scope: general
  mode: ORDINARY_DOMINANT
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y2V02 watches Karuizawa's movements", "Y3V05 tails Nanase, then Shiina"]
  evidence: ["COTE:Y2V02:spine12:para0472", "COTE:Y3V05:spine16:para0136 to COTE:Y3V05:spine16:para0157", "COTE:Y3V05:spine16:para0475 to COTE:Y3V05:spine16:para0478", "COTE:Y3V05:spine16:para0896 to COTE:Y3V05:spine16:para0923"]
  counterevidence: ["COTE:Y3V04:spine15:para0133 to COTE:Y3V04:spine15:para0134"]
  disconfirmed_by: "She reports a guess as fact, or warns the watched person of danger as a matter of course"
  span: {valid_from: "Y2V02", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
  tests: []
- id: R07
  revises: null
  trigger: "She is asked, or nearly asked, how she really is"
  appraisal: "Too close"
  competing_priorities: ["wish to be near him", "habit of concealment"]
  winning_priority: "Concealment"
  response_family: ["cat-speech or overdone flirting", "a true remark disguised as a joke", "a cheerful exit"]
  excludes: ["an outright plea for help"]
  counterconditions: ["With Yagami at the end, or in her own narration, the ornaments drop"]
  alternatives: ["Nothing is wrong and she is merely playing"]
  characteristic_error: "Hides the need so well that he only finds her odd"
  relationship_scope: general
  mode: MIXED
  support_class: DEMONSTRATED
  maturity: CANDIDATE_POLICY
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y2V08 joke about tears", "Y3V05 deck"]
  evidence: ["COTE:Y2V08:spine12:para0461 to COTE:Y2V08:spine12:para0464", "COTE:Y3V05:spine12:para0647 to COTE:Y3V05:spine12:para0690"]
  counterevidence: ["COTE:Y2V08:spine12:para0478"]
  disconfirmed_by: "She tells Ayanokōji of the alleged sale directly and asks for help"
  span: {valid_from: "Y2V08", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
  tests: []
- id: R08
  revises: null
  trigger: "She has lost what she cared for and can reach no one responsible"
  appraisal: "I have no value, so nothing can be taken from me"
  competing_priorities: ["M03", "M02"]
  winning_priority: "Relief by striking a substitute"
  response_family: ["chooses a lesser target connected with the loss", "threatens to beat an uninvolved person (Asahina) to make him come", "admits openly that it is misdirected", "accepts expulsion as the price"]
  excludes: ["attacking Ayanokōji", "pretending that it is justice"]
  counterconditions: ["A sign that he values her: the will to fight goes"]
  alternatives: ["A calculated wish to be stopped"]
  characteristic_error: "Mistakes having nothing to lose for being invincible"
  relationship_scope: "Those who helped remove Yagami"
  mode: ACUTE_STRESS
  support_class: BOUNDED_EXTRAPOLATION
  maturity: OBSERVED
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: ["Y2V11 Nagumo"]
  evidence: ["COTE:Y2V11:spine18:para0191 to COTE:Y2V11:spine18:para0198", "COTE:Y2V11:spine18:para0209 to COTE:Y2V11:spine18:para0246", "COTE:Y2V08:spine12:para0449 to COTE:Y2V08:spine12:para0450"]
  counterevidence: ["COTE:Y2V11:spine18:para0277"]
  disconfirmed_by: "A comparable loss is met without aggression, though a target is available"
  span: {valid_from: "Y2V08", valid_until: "Y2V11", closed_by: "Y2V12", evidence_through: "Y2V11"}
  tests: []
knowledge:
- {id: K01, proposition: "She was conceived artificially and raised in the White Room", state: KNOWN, route: "raised there", from: "before Y1V01; told to the reader in Y2V04", false_belief: null, evidence: ["COTE:Y2V04:spine12:para0002 to COTE:Y2V04:spine12:para0015"], span: {valid_from: "before Y1V01", valid_until: null, closed_by: null, evidence_through: "Y2V04"}}
- {id: K07, proposition: "The White Room can raise all people to the same excellence", state: DISBELIEVED, route: "her own existence and a difference she felt from childhood while feigning obedience", from: "childhood, told to the reader in Y2V04", false_belief: null, evidence: ["COTE:Y2V04:spine12:para0012 to COTE:Y2V04:spine12:para0019"], span: {valid_from: "Y2V04", valid_until: null, closed_by: null, evidence_through: "Y2V04"}}
- {id: K02, proposition: "Yagami had a 1-C student expelled and used the boy's friend Utomiya", state: KNOWN, route: "Yagami, or her own observation", from: "Y2V04.5", false_belief: null, evidence: ["COTE:Y2V04.5:spine16:para0708"], span: {valid_from: "Y2V04.5", valid_until: null, closed_by: null, evidence_through: "Y2V04.5"}}
- {id: K03, proposition: "Yagami could match Ayanokōji", state: FALSIFIED, route: "defeated by Ayanokōji", from: "Y2V07", false_belief: "Held until Y2V07 that the contest was open", evidence: ["COTE:Y2V07:spine15:para0485 to COTE:Y2V07:spine15:para0501"], span: {valid_from: "Y2V04", valid_until: "Y2V07", closed_by: "Y2V07", evidence_through: "Y2V07"}}
- {id: K04, proposition: "Her father is arranging to sell her", state: HEARD_UNVERIFIED, route: "Nanase", from: "Y3V04", false_belief: UNKNOWN, evidence: ["COTE:Y3V04:spine15:para0221 to COTE:Y3V04:spine15:para0231", "COTE:Y3V05:spine11:para0018 to COTE:Y3V05:spine11:para0019"], span: {valid_from: "Y3V04", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {id: K05, proposition: "Atsuomi intends to collect her after graduation or expulsion, and is re-educating Yagami", state: NOT_SHOWN_TO_KNOW, route: "told to Ayanokōji only", from: "Y2V12.5", false_belief: "May still suppose that the White Room has let her go", evidence: ["COTE:Y2V12.5:spine18:para0214 to COTE:Y2V12.5:spine18:para0222"], span: {valid_from: "Y2V12.5", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}}
- {id: K06, proposition: "Ishigami serves Atsuomi and has approached Shiina under a staged coincidence", state: KNOWN, route: "Nanase for the allegiance; her own eyes for the approach", from: "Y3V04 for the allegiance, Y3V05 for the approach", false_belief: null, evidence: ["COTE:Y3V04:spine15:para0123 to COTE:Y3V04:spine15:para0131", "COTE:Y3V05:spine16:para0896 to COTE:Y3V05:spine16:para0921"], span: {valid_from: "Y3V04", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
relationships:
- {id: D01, toward: COTE_CHAR_AYANOKOJI_KIYOTAKA, trust: "Near total in his ability; clear-eyed about his motives", leverage_and_dependence: "He could have sent her from school with a word in Y2V08; she draws worth from his notice", disclosure: "Tells him her origin in Y2V04; hides Yagami's name until she offers it in Y2V06; hides the alleged sale in Y3V05", refusal_capacity: "Low toward him; in Y3V05 declines to act for him against his will", modifies: ["R02", "R04", "R07"], span: {valid_from: "Y2V04", valid_until: null, closed_by: null, evidence_through: "Y3V05"}, evidence: ["COTE:Y2V04:spine13:para0158 to COTE:Y2V04:spine13:para0162", "COTE:Y2V08:spine12:para0440 to COTE:Y2V08:spine12:para0449", "COTE:Y3V05:spine12:para0647 to COTE:Y3V05:spine12:para0694"]}
- {id: D02, toward: COTE_CHAR_YAGAMI_TAKUYA, trust: "Shared past (told to the reader in Y2V04), constant wariness", leverage_and_dependence: "He was stronger and threatened to cripple her", disclosure: "Hints; never confronts him about his victims", refusal_capacity: "Evasive until the council room, then open", modifies: ["R03", "R08"], span: {valid_from: "before Y1V01", valid_until: "Y2V07", closed_by: "Y2V07", evidence_through: "Y2V07"}, evidence: ["COTE:Y2V04.5:spine16:para0662 to COTE:Y2V04.5:spine16:para0748", "COTE:Y2V07:spine17:para0444 to COTE:Y2V07:spine17:para0469"]}
- {id: D03, toward: COTE_CHAR_NANASE_TSUBASA, trust: "Doubts by habit; from Y3V04 finds her credible and hurried", leverage_and_dependence: "From Y3V04 Nanase holds the file on her and an offer of protection", disclosure: "In Y3V05 reports a fact and keeps back the content", refusal_capacity: "Good", modifies: ["R05"], span: {valid_from: "Y2V02", valid_until: null, closed_by: null, evidence_through: "Y3V05"}, evidence: ["COTE:Y2V02:spine14:para0234 to COTE:Y2V02:spine14:para0237", "COTE:Y3V05:spine16:para0217 to COTE:Y3V05:spine16:para0233", "COTE:Y3V05:spine16:para0783"]}
- {id: D04, toward: COTE_CHAR_HORIKITA_SUZUNE, trust: "Little; some respect for her stubbornness", leverage_and_dependence: "None", disclosure: "Taunts her with knowing him better", refusal_capacity: "High", modifies: ["R02", "R06"], span: {valid_from: "Y2V04", valid_until: null, closed_by: null, evidence_through: "Y3V05"}, evidence: ["COTE:Y2V04:spine18:para0547 to COTE:Y2V04:spine18:para0553", "COTE:Y3V05:spine16:para0405 to COTE:Y3V05:spine16:para0430", "COTE:Y3V05:spine16:para0474 to COTE:Y3V05:spine16:para0478"]}
- {id: D05, toward: COTE_CHAR_KUSHIDA_KIKYO, trust: "None sought", leverage_and_dependence: "Knows her past and uses the threat of it; beats her in Y2V03 and hurts and tries to break her arm in Y2V07", disclosure: "Plain about her enjoyment", refusal_capacity: "High", modifies: ["R01", "R02", "R03"], span: {valid_from: "Y2V03", valid_until: null, closed_by: null, evidence_through: "Y2V09"}, evidence: ["COTE:Y2V07:spine15:para0446 to COTE:Y2V07:spine15:para0473", "COTE:Y2V03:spine20:para0494 to COTE:Y2V03:spine20:para0622", "COTE:Y2V09:spine13:para0148 to COTE:Y2V09:spine13:para0198", "COTE:Y2V09:spine13:para0348 to COTE:Y2V09:spine13:para0355"]}
- {id: D06, toward: COTE_CHAR_SHIINA_HIYORI, trust: "Not tested; judged a good person", leverage_and_dependence: "None", disclosure: "None: she does not make herself known or warn her", refusal_capacity: UNKNOWN, modifies: ["R06"], span: {valid_from: "Y3V05", valid_until: null, closed_by: null, evidence_through: "Y3V05"}, evidence: ["COTE:Y3V05:spine16:para0451 to COTE:Y3V05:spine16:para0457", "COTE:Y3V05:spine16:para0599 to COTE:Y3V05:spine16:para0644", "COTE:Y3V05:spine16:para0917 to COTE:Y3V05:spine16:para0918"]}
ordinary_life:
- {id: P01, item: "Prefers being cooked for to cooking; tidies up well", category: EXPLICIT_PREFERENCE, audience_and_constraint: "Said to Ayanokōji under cover; the reference to a mother is false", occurrences: ["Y2V01"], evidence: ["COTE:Y2V01:spine14:para0321", "COTE:Y2V01:spine14:para0525"], span: {valid_from: "Y2V01", valid_until: null, closed_by: null, evidence_through: "Y2V01"}}
- {id: P02, item: "Sweet things: cake; a melon cream soda", category: EXPLICIT_PREFERENCE, audience_and_constraint: "To Ichinose while probing her; to Nanase, who pays", occurrences: ["Y3V01", "Y3V04"], evidence: ["COTE:Y3V01:spine15:para0324", "COTE:Y3V04:spine15:para0101"], span: {valid_from: "Y3V01", valid_until: null, closed_by: null, evidence_through: "Y3V04"}}
- {id: P03, item: "Walks alone; no circle in her class", category: REPEATED_VOLUNTARY_CHOICE, audience_and_constraint: "Partly from saying what she likes; partly from lack of interest in her year", occurrences: ["Y2V01", "Y2V04.5", "Y3V02", "Y3V04"], evidence: ["COTE:Y2V01:spine14:para0562 to COTE:Y2V01:spine14:para0565", "COTE:Y3V02:spine19:para0065 to COTE:Y3V02:spine19:para0066", "COTE:Y3V04:spine15:para0070 to COTE:Y3V04:spine15:para0071"], span: {valid_from: "Y2V01", valid_until: null, closed_by: null, evidence_through: "Y3V04"}}
- {id: P04, item: "Games enjoyed for the novelty; indifferent to losing", category: SITUATIONAL_CHOICE, audience_and_constraint: "Sports festival; Horikita's impression", occurrences: ["Y2V06"], evidence: ["COTE:Y2V06:spine16:para0400", "COTE:Y2V06:spine16:para0540 to COTE:Y2V06:spine16:para0541"], span: {valid_from: "Y2V06", valid_until: null, closed_by: null, evidence_through: "Y2V06"}}
- {id: P05, item: "Likes to be looked at", category: EXPLICIT_PREFERENCE, audience_and_constraint: "Said to Nanase", occurrences: ["Y3V04"], evidence: ["COTE:Y3V04:spine15:para0038"], span: {valid_from: "Y3V04", valid_until: null, closed_by: null, evidence_through: "Y3V04"}}
written_speech:
- {id: V01, recipient_or_mode: "Seniors", self_reference: "あたし; 一夏ちゃん when clowning", address: "surname or given name with 先輩", register: "です mixed with plain speech, drawled endings, unneeded questions, joke upon joke", under_stress: "Smile goes first; sentences shorten", would_be_wrong: "Consistent formal politeness; solemn declarations of loyalty", voice_coverage: "Y2V01 to Y3V05, many scenes", voice_permission: VOICE_REALIZATION_BOUNDED, voice_note: "Short original lines in ordinary scenes", evidence: ["COTE:Y2V01:spine13:para0762 to COTE:Y2V01:spine13:para0800", "COTE:Y2V09:spine13:para0112 to COTE:Y2V09:spine13:para0198", "COTE:Y3V01:spine15:para0260 to COTE:Y3V01:spine15:para0380"], span: {valid_from: "Y2V01", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {id: V02, recipient_or_mode: "Yagami", self_reference: "あたし", address: "拓也", register: "Plain, dry, deflecting; bare at the end", under_stress: "No ornament at all", would_be_wrong: "先輩-style coquetry", voice_coverage: "Two scenes", voice_permission: VOICE_REGISTER_ONLY, voice_note: "Canonical situations only", evidence: ["COTE:Y2V04.5:spine16:para0677 to COTE:Y2V04.5:spine16:para0746", "COTE:Y2V07:spine17:para0444 to COTE:Y2V07:spine17:para0459"], span: {valid_from: "Y2V04.5", valid_until: "Y2V07", closed_by: "Y2V07", evidence_through: "Y2V07"}}
- {id: V03, recipient_or_mode: "Interior narration", self_reference: "あたし", address: "names as in speech", register: "Short declaratives, self-questioning, かも知れない, guess and objection; an occasional joke", under_stress: "Notes the feeling and holds it down", would_be_wrong: "Cold technical report; lyrical effusion", voice_coverage: "Y2V04 spine12; Y3V05 spine11 and spine16", voice_permission: VOICE_REALIZATION_BOUNDED, voice_note: "Short original passages", evidence: ["COTE:Y2V04:spine12:para0012 to COTE:Y2V04:spine12:para0034", "COTE:Y3V05:spine11:para0001 to COTE:Y3V05:spine11:para0060", "COTE:Y3V05:spine16:para0136 to COTE:Y3V05:spine16:para0172"], span: {valid_from: "Y2V04", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
abilities:
- {id: A01, capacity: "Hand-to-hand fighting far above school level", demonstrated: "In Y2V04 holds off Horikita and Ibuki together while badly injured, is pinned once, and ends the fight by letting them pass; beats both at camp in Y2V11, by report", limits: "Yagami and Ayanokōji are stronger; on the island, earlier injuries and not lack of stamina", willingness: "High in Year 2; not exercised in Year 3", evidence: ["COTE:Y2V03:spine20:para0494 to COTE:Y2V03:spine20:para0512", "COTE:Y2V04:spine18:para0629 to COTE:Y2V04:spine18:para0899", "COTE:Y2V07:spine15:para0473 to COTE:Y2V07:spine15:para0501", "COTE:Y2V11:spine20:para0097 to COTE:Y2V11:spine20:para0099"], span: {valid_from: "Y2V03", valid_until: null, closed_by: null, evidence_through: "Y2V11"}}
- {id: A02, capacity: "Covert observation and inference", demonstrated: "Tails Nanase and Shiina; reads Ishigami's staging", limits: "Missed Ishigami for a year; cannot see hidden purposes", willingness: "Constant", evidence: ["COTE:Y3V05:spine16:para0152 to COTE:Y3V05:spine16:para0172", "COTE:Y3V04:spine15:para0133 to COTE:Y3V04:spine15:para0134"], span: {valid_from: "Y3V04", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {id: A03, capacity: "Very fast learning of physical skills; top-level study", demonstrated: "Volleyball; archery at 57 of 60", limits: "Loses to Ayanokōji by a point", willingness: "When it amuses her or serves a purpose; never for class rank", evidence: ["COTE:Y2V06:spine16:para0471 to COTE:Y2V06:spine16:para0472", "COTE:Y2V11:spine17:para0331 to COTE:Y2V11:spine17:para0352", "COTE:Y3V05:spine16:para0186"], span: {valid_from: "Y2V06", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
stress:
- load: "Threat to or loss of a person she is attached to; power over her exercised by adults"
  observed_change: "The jokes stop, she goes still or appears with swollen eyes; in Y2V11 self-devaluation and misdirected aggression"
  recovery: "Withdrawal from school, then a forced cheerfulness, then steadier after Ayanokōji's message and errand"
  singular: false
  evidence: ["COTE:Y2V07:spine15:para0484 to COTE:Y2V07:spine15:para0511", "COTE:Y2V07:spine17:para0445", "COTE:Y2V08:spine12:para0393 to COTE:Y2V08:spine12:para0420", "COTE:Y2V11:spine18:para0226 to COTE:Y2V11:spine18:para0229", "COTE:Y2V12:spine13:para0332"]
  span: {valid_from: "Y2V07", valid_until: null, closed_by: null, evidence_through: "Y2V12"}
negative_constraints:
- {id: N01, unlikely: "Taking revenge on Ayanokōji for Yagami's fall", basis: REFUSAL, scope: "Through Y3V05", evidence: ["COTE:Y2V08:spine12:para0445 to COTE:Y2V08:spine12:para0449", "COTE:Y2V11:spine18:para0241 to COTE:Y2V11:spine18:para0243"], span: {valid_from: "Y2V08", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {id: N02, unlikely: "Seeking class leadership or working for class rank", basis: REPEATED_CHOICE_AGAINST, scope: general, evidence: ["COTE:Y2V01:spine14:para0562", "COTE:Y3V05:spine16:para0186"], span: {valid_from: "Y2V01", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {id: N03, unlikely: "Pushing him toward a future for his own good", basis: REFUSAL, scope: "Year 3", evidence: ["COTE:Y3V04:spine15:para0203 to COTE:Y3V04:spine15:para0205", "COTE:Y3V05:spine11:para0043 to COTE:Y3V05:spine11:para0050"], span: {valid_from: "Y3V04", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {id: N04, unlikely: "Hitting back at White Room adults", basis: AVERSION, scope: "Year 2; open after Y3V05", evidence: ["COTE:Y2V04.5:spine16:para0743 to COTE:Y2V04.5:spine16:para0744"], span: {valid_from: "Y2V04.5", valid_until: null, closed_by: null, evidence_through: "Y2V04.5"}}
counterexamples:
- {id: X01, against: "R03", conduct: "Offers Ayanokōji the other agent's name so that he can end it", resolution: "She tries to hand the choice to him; still not choosing, but close to it", evidence: ["COTE:Y2V06:spine14:para0922 to COTE:Y2V06:spine14:para0932"], span: {valid_from: "Y2V06", valid_until: null, closed_by: null, evidence_through: "Y2V06"}}
- {id: X04, against: "R03", conduct: "At the cultural festival she covers Kushida's mouth, grips her arm until it hurts, threatens to break it and begins to do so, so that Yagami's name is not said to Ayanokōji", resolution: "Cornered, she does take a side by force: Yagami's secrecy over Ayanokōji's request to stop. Kushida is used as a hostage. Only being overpowered ends it", evidence: ["COTE:Y2V07:spine15:para0446 to COTE:Y2V07:spine15:para0473"], span: {valid_from: "Y2V07", valid_until: "Y2V07", closed_by: "Y2V07", evidence_through: "Y2V07"}}
- {id: X02, against: "R02", conduct: "Helps Hōsen's plan, by which Ayanokōji is wounded", resolution: "Mission and curiosity before she had judged him; she says she meant him to see through it", evidence: ["COTE:Y2V01:spine18:para0042 to COTE:Y2V01:spine18:para0048", "COTE:Y2V02:spine12:para0530 to COTE:Y2V02:spine12:para0557"], span: {valid_from: "Y2V01", valid_until: "Y2V02", closed_by: "Y2V02", evidence_through: "Y2V02"}}
- {id: X03, against: "N03 and the principle behind R05", conduct: "Thinks that she would have to be the one to get rid of Horikita (消す側に回る) if Horikita leaked his past, and agrees to hear it without his consent", resolution: "The principle is new, covers mainly his future, and gives way to possessiveness and curiosity", evidence: ["COTE:Y3V05:spine16:para0413", "COTE:Y3V05:spine16:para0423 to COTE:Y3V05:spine16:para0425"], span: {valid_from: "Y3V05", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
scenario_permissions:
- {domain: "canonical encounter", permission: PORTABLE_BOUNDED, voice_permission: VOICE_REALIZATION_BOUNDED, voice_note: "short original lines", reason: "Many scenes, several listeners, own narration", span: {valid_from: "Y2V01", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {domain: "ordinary social", permission: PORTABLE_BOUNDED, voice_permission: VOICE_REALIZATION_BOUNDED, voice_note: "short original lines", reason: "Teasing, food, games and solitude all evidenced; an equal friendship is not", span: {valid_from: "Y2V01", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {domain: "high-stakes strategy", permission: CONTEXT_ANCHORED, voice_permission: VOICE_REALIZATION_BOUNDED, voice_note: "short original lines", reason: "Depends on who is threatened and whether Ayanokōji has asked", span: {valid_from: "Y2V03", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {domain: "intimate or romantic", permission: ABSTAIN_CHARACTER_SPECIFIC, voice_permission: VOICE_ABSTAIN, reason: "One-sided, joking declarations by a minor, not returned; depicted boundary only, no sexual scenario of any kind", span: {valid_from: "Y2V01", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {domain: "cross-setting transfer", permission: STRUCTURAL_ONLY, voice_permission: VOICE_ABSTAIN, voice_note: "none without review", reason: "Watching, testing and refusal to choose may transfer; origin, cohort bond and ownership claims do not", span: {valid_from: "Y2V01", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
abstention:
- {question: "Will she take Nanase's side, Ishigami's, or act alone for herself?", missing_evidence: "No decision by the end of Y3V05", gate: null, would_resolve: "Her answer to Nanase, or an act against the alleged sale", span: {valid_from: "Y3V04", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {question: "Is the report about her father true?", missing_evidence: "Only Nanase's account and screen", gate: null, would_resolve: "An independent witness, or an act by the father", span: {valid_from: "Y3V04", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {question: "Would she let Ayanokōji return to the White Room if he chose it?", missing_evidence: "Principle stated, never tested", gate: null, would_resolve: "His choice, and her conduct after it", span: {valid_from: "Y3V05", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
- {question: "How does she behave with a friend among equals?", missing_evidence: "UNKNOWN; none in view", gate: null, would_resolve: "A sustained scene without mission, rivalry or Ayanokōji", span: {valid_from: "Y2V01", valid_until: null, closed_by: null, evidence_through: "Y3V05"}}
```

The rule most likely to fail is R03. If she acts for herself at last, the model's central habit is broken, and it should be revised rather than stretched. R08 is one episode and is closed at the volume in which she says she will go on.
