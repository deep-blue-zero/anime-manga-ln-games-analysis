---
title: "Watanabe Norihito: conditional reconstruction model through Year 3 Volume 5"
series: "Classroom of the Elite / ようこそ実力至上主義の教室へ"
artifact_type: character_reconstruction_model
status: active_provisional
authority_state: accepted_at_boundary_Y3V05
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
character_id: COTE_CHAR_WATANABE_NORIHITO
source_boundary: Y3V05
model_version: '1.0'
basis_commit: 7e748fb0688baec7d2b4a1b2f84ee46babbae1cb
calibration: NOT_CALIBRATED_BEYOND_Y2SL
validation_status: "Reviewed against the source by a non-author; sealed probe results and limits in COTE_CHARACTER_VALIDATION_RECORD.md"
do_not_use_as_literary_evidence: true
created_at: '2026-12-22'
---

# Watanabe Norihito: model

The portrait is in the monograph named below. This file states only conditional expectations. The rules differ from those for a generic friendly student in one respect that should be checked first: the threat of force silences him at once, while disagreement usually takes two rebuffs; and in the one full instance of serious fault he repaid with a cost of his own. Speaker attributions that rest on context are marked in the items.

```yaml
identity:
  character_id: COTE_CHAR_WATANABE_NORIHITO
  names: {ja: "渡辺紀仁", romanized: "Watanabe Norihito", aliases: ["渡辺", "渡辺くん", "渡辺先輩"]}
  registry_entity_id: null
  monograph: "../../05 Character Monographs/COTE_CHAR_MONOGRAPH_WATANABE_NORIHITO_THROUGH_Y3V05.md"
source_boundary:
  admitted_through: Y3V05
  excluded: ["anything after Y3V05", "anime and manga", "Y1 and Y2 guidebooks (not consulted)"]
  inspection_lanes: [TEXT]
  interior_access: "Almost none direct; one narrated reaction in Y2V12.5. Motives come mainly from his own talk."
  analyst_exposure: "Read all named scenes through Y3V05 before writing; not a blind forecast."
envelope:
  behavioral_breadth: narrow_diagnostic
  temporal_continuity: present
  relationship_coverage: specific_deep
  motive_access: direct
  ordinary_life: present
  stress: present
  written_voice: unprofiled
  negative_constraints: some
states:
  - id: S-Y1
    selector: "@Y1"
    polity: "POLITY-ICHINOSE (Class B)"
    role: "Named class member; one of three chosen for karate."
    self_conception: "Not shown."
    dominant_tensions: ["Unknown; do not build a Year 1 personality from later scenes"]
    changes_from_prior: []
    span: {valid_from: "Y1V04", valid_until: "Y2V07", closed_by: "Y2V08", evidence_through: "Y1V11"}
  - id: S-Y2
    selector: "@Y2"
    polity: "POLITY-ICHINOSE (Class D in Y2V08 and Y2V09, C in Y2V10, D in Y2V12)"
    role: "Easygoing member; accidental hearer (Y2V09), then critic (Y2V12.5), of Kanzaki's reform circle; Ayanokōji's friend."
    self_conception: "A coward in love with little talent for girls and no plan for later life."
    dominant_tensions: ["wish for closeness against fear of refusal", "peacekeeping against fear of violent boys", "loyalty to Ichinose against openness to her critics"]
    changes_from_prior:
      - {what: "Becomes friends with Ayanokōji on the school trip", change_cause: RELATIONSHIP, evidence: ["COTE:Y2V08:spine13:para0578", "COTE:Y3V05:spine16:para0072"]}
      - {what: "Middle-school heartbreak is disclosed", change_cause: REVEALED_NOT_NEW, evidence: ["COTE:Y2V10:spine15:para0333 to COTE:Y2V10:spine15:para0359"]}
    span: {valid_from: "Y2V08", valid_until: "Y3V01", closed_by: "Y3V02", evidence_through: "Y2V12.5"}
  - id: S-Y3V04
    selector: "@Y3V04"
    polity: "POLITY-ICHINOSE (Class D)"
    role: "Ordinary member; suitor who has enlisted Ayanokōji's cover; practical helper."
    self_conception: "A beginner who has never left the first village."
    dominant_tensions: ["hope of nearness to Amikura against fear of being obvious"]
    changes_from_prior:
      - {what: "Ayanokōji is now in another class; the friendship continues", change_cause: CONTEXT, evidence: ["COTE:Y3V02:spine18:para0058"]}
    span: {valid_from: "Y3V02", valid_until: "Y3V04", closed_by: "Y3V05", evidence_through: "Y3V03"}
  - id: S-Y3V05
    selector: "@Y3V05"
    polity: "POLITY-ICHINOSE (Class D)"
    role: "Unused entrant; companion of Amikura; reassuring senior to two first-years."
    self_conception: "Has no unbeatable skill and no right to talk big before he has competed."
    dominant_tensions: ["wants to be of use but has no event", "singled out by praise, then folded back into everyone"]
    changes_from_prior:
      - {what: "Notices glare and offers shade, where on the trip he missed that girls had no seats; growth or special attention to Amikura, undecided", change_cause: CONTEXT, evidence: ["COTE:Y3V05:spine16:para0045 to COTE:Y3V05:spine16:para0053", "COTE:Y2V08:spine13:para0846 to COTE:Y2V08:spine13:para0856"]}
    span: {valid_from: "Y3V05", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
history:
  - id: H01
    event: "In middle school a girl who had been left by another boy became his secret girlfriend, then left him for his friend from primary school."
    occurred: "Second and third year of middle school"
    disclosed: Y2V10
    known_to_character: "Throughout; that she had been left before him he learned later"
    evidence: ["COTE:Y2V10:spine15:para0333 to COTE:Y2V10:spine15:para0354"]
    span: {valid_from: "pre-Y1", valid_until: null, closed_by: null, evidence_through: "Y2V10"}
  - id: H02
    event: "The friend, probably unaware, later told him laughing that he had dumped her."
    occurred: "Some months after the breakup"
    disclosed: Y2V10
    known_to_character: "Throughout; that the friend was unaware is Ayanokōji's reasoning"
    evidence: ["COTE:Y2V10:spine15:para0356 to COTE:Y2V10:spine15:para0357"]
    span: {valid_from: "pre-Y1", valid_until: null, closed_by: null, evidence_through: "Y2V10"}
  - id: H03
    event: "He resolved not to fall in love again and did so soon after entering the school."
    occurred: "Start of Year 1"
    disclosed: Y2V10
    known_to_character: "Yes"
    evidence: ["COTE:Y2V10:spine15:para0359"]
    span: {valid_from: "Y1V01", valid_until: null, closed_by: null, evidence_through: "Y2V10"}
motives:
  - id: M01
    motive: "To grow close to Amikura Mako without risking an outright refusal."
    protected_interest: "Hope, and safety from repeated humiliation"
    basis: SELF_REPORT
    yields_to: ["a friend's secret", "Amikura's wish not to speak"]
    evidence: ["COTE:Y2V09:spine14:para0537 to COTE:Y2V09:spine14:para0562", "COTE:Y2V10:spine15:para0359", "COTE:Y3V05:spine16:para0125 to COTE:Y3V05:spine16:para0128"]
    span: {valid_from: "Y2V09", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
  - id: M02
    motive: "To keep the people around him on tolerable terms."
    protected_interest: "A shared time worth having"
    basis: ENACTED
    yields_to: ["fear of violent people"]
    evidence: ["COTE:Y2V08:spine13:para0927 to COTE:Y2V08:spine13:para0930", "COTE:Y2V08:spine15:para0113 to COTE:Y2V08:spine15:para0117", "COTE:Y2V09:spine14:para0195 to COTE:Y2V09:spine14:para0198"]
    span: {valid_from: "Y2V08", valid_until: null, closed_by: null, evidence_through: "Y2V09"}
  - id: M03
    motive: "To be trusted by people whose confidence he has stumbled on."
    protected_interest: "Friendship and his own sense of fairness"
    basis: SELF_REPORT
    yields_to: []
    evidence: ["COTE:Y2V10:spine15:para0361", "COTE:Y2V09:spine14:para0367"]
    span: {valid_from: "Y2V09", valid_until: null, closed_by: null, evidence_through: "Y2V10"}
rules:
  - id: R01
    revises: null
    trigger: "An intimidating peer imposes a chore or takes the better place."
    appraisal: "Refusing could turn violent; the cost is only mine."
    competing_priorities: ["dignity", "safety", "group peace"]
    winning_priority: "safety and peace"
    response_family: ["complies with a weak smile", "calls it his job and declines to pass it on", "jokes about it afterwards out of earshot"]
    excludes: ["solo open refusal"]
    counterconditions: ["others refuse alongside him", "the cost lands on someone else"]
    alternatives: ["asks a third person to object"]
    characteristic_error: "Treats an imposition as an obligation."
    relationship_scope: "Ryūen, on the school trip of Y2V08; other threatening boys untested"
    mode: ORDINARY_DOMINANT
    support_class: STRONG_GENERALIZATION
    maturity: CANDIDATE_POLICY
    epistemic_status: ANALYTICAL_INFERENCE
    occurrences: ["COTE:Y2V08:spine13:para0483 to COTE:Y2V08:spine13:para0491", "COTE:Y2V08:spine14:para0401", "COTE:Y2V08:spine13:para0913 to COTE:Y2V08:spine13:para0915"]
    evidence: ["COTE:Y2V08:spine13:para0483 to COTE:Y2V08:spine13:para0491", "COTE:Y2V08:spine14:para0401", "COTE:Y2V08:spine13:para0913 to COTE:Y2V08:spine13:para0915"]
    counterevidence: ["COTE:Y2V08:spine15:para0192"]
    disconfirmed_by: "He flatly refuses such a demand alone without a change in the threat."
    span: {valid_from: "Y2V08", valid_until: null, closed_by: null, evidence_through: "Y2V08"}
    tests: []
  - id: R02
    revises: null
    trigger: "Two forceful people are about to fight in his presence."
    appraisal: "Everyone will lose; one of them might listen."
    competing_priorities: ["fairness", "ending the danger", "self-protection"]
    winning_priority: "ending the danger"
    response_family: ["small plea for calm", "asks the less aggressive party to give way", "delegates the harder approach"]
    excludes: ["joining the fight", "ordering the aggressor to stop"]
    counterconditions: ["a stronger person has the matter in hand"]
    alternatives: ["keeps behind a friend"]
    characteristic_error: "Buys peace from the party with the better claim."
    relationship_scope: "Kitō and Ryūen, on the school trip of Y2V08; one of the three pleas is too quiet for them to hear"
    mode: ACUTE_STRESS
    support_class: STRONG_GENERALIZATION
    maturity: CANDIDATE_POLICY
    epistemic_status: ANALYTICAL_INFERENCE
    occurrences: ["COTE:Y2V08:spine13:para0927 to COTE:Y2V08:spine13:para0930", "COTE:Y2V08:spine14:para0019 to COTE:Y2V08:spine14:para0021", "COTE:Y2V08:spine15:para0113 to COTE:Y2V08:spine15:para0118"]
    evidence: ["COTE:Y2V08:spine13:para0927 to COTE:Y2V08:spine13:para0930", "COTE:Y2V08:spine14:para0019 to COTE:Y2V08:spine14:para0021", "COTE:Y2V08:spine15:para0113 to COTE:Y2V08:spine15:para0118"]
    counterevidence: ["COTE:Y2V08:spine15:para0661"]
    disconfirmed_by: "He confronts the aggressor directly while the threat is live."
    span: {valid_from: "Y2V08", valid_until: null, closed_by: null, evidence_through: "Y2V08"}
    tests: []
  - id: R03
    revises: null
    trigger: "In talk among peers someone is put down, or the plan discards friends."
    appraisal: "That is no way to treat people; others will stop speaking."
    competing_priorities: ["harmony", "deference to cleverer classmates", "fair treatment"]
    winning_priority: "fair treatment"
    response_family: ["softened but plain objection", "defends even those who were criticising him", "tries once more after being hushed"]
    excludes: ["insult", "a worked-out rival strategy"]
    counterconditions: ["physical menace", "a firmer speaker talks over him, as Kanzaki does in Y2V12.5"]
    alternatives: ["falls silent after a second rebuff"]
    characteristic_error: "Argues from decency and does not count what the alternative costs."
    relationship_scope: "Kanzaki and Ayanokōji"
    mode: ORDINARY_DOMINANT
    support_class: DEMONSTRATED
    maturity: CANDIDATE_POLICY
    epistemic_status: ANALYTICAL_INFERENCE
    occurrences: ["COTE:Y2V09:spine14:para0195 to COTE:Y2V09:spine14:para0198", "COTE:Y2V09:spine14:para0424 to COTE:Y2V09:spine14:para0426", "COTE:Y2V12.5:spine20:para0821 to COTE:Y2V12.5:spine20:para0836"]
    evidence: ["COTE:Y2V09:spine14:para0195 to COTE:Y2V09:spine14:para0198", "COTE:Y2V09:spine14:para0424 to COTE:Y2V09:spine14:para0426", "COTE:Y2V12.5:spine20:para0721 to COTE:Y2V12.5:spine20:para0722", "COTE:Y2V12.5:spine20:para0821 to COTE:Y2V12.5:spine20:para0836"]
    counterevidence: ["COTE:Y2V12.5:spine20:para0839"]
    disconfirmed_by: "He lets a non-violent put-down of a third person pass when he could safely speak."
    span: {valid_from: "Y2V09", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}
    tests: []
  - id: R04
    revises: null
    trigger: "He has intruded on or endangered a friend's private matter."
    appraisal: "The fault is mine and they have only my word."
    competing_priorities: ["escape", "keeping his own shame hidden", "restoring trust"]
    winning_priority: "restoring trust"
    response_family: ["first tries to flee", "called back and shut in, submits in over-formal speech", "once calmer takes the blame", "offers the most painful secret he has", "keeps silent afterwards, with a reason of his own once Ichinose offers help with Amikura"]
    excludes: ["bargaining with what he saw"]
    counterconditions: ["the parties are not friends", "a third person would be harmed by silence (untested)", "do not read the silence as pure conscience: Ichinose secures it with an offer he wants, on Ayanokōji's reading"]
    alternatives: ["simple promise of secrecy"]
    characteristic_error: "Overpays, giving others a hold on him."
    relationship_scope: "Ayanokōji and Ichinose"
    mode: ACUTE_STRESS
    support_class: BOUNDED_EXTRAPOLATION
    maturity: OBSERVED
    epistemic_status: ANALYTICAL_INFERENCE
    occurrences: ["COTE:Y2V10:spine15:para0264 to COTE:Y2V10:spine15:para0361"]
    evidence: ["COTE:Y2V10:spine15:para0282 to COTE:Y2V10:spine15:para0307", "COTE:Y2V10:spine15:para0324 to COTE:Y2V10:spine15:para0363", "COTE:Y2V10:spine15:para0381 to COTE:Y2V10:spine15:para0397", "COTE:Y2V12.5:spine20:para0810 to COTE:Y2V12.5:spine20:para0811"]
    counterevidence: ["COTE:Y2V08:spine13:para0581 to COTE:Y2V08:spine13:para0590"]
    disconfirmed_by: "He uses or leaks the secret for advantage."
    span: {valid_from: "Y2V10", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}
    tests: []
  - id: R05
    revises: null
    trigger: "An opening to be alone with or approach Amikura."
    appraisal: "She may be bored, or notice too much."
    competing_priorities: ["closeness", "protection from refusal"]
    winning_priority: "protection from refusal, without giving up"
    response_family: ["prepares and circles", "asks a friend for information or cover", "pulls others in when talk dies", "small unprompted services"]
    excludes: ["pressing her", "claiming credit"]
    counterconditions: ["credible sign that she returns the feeling", "she needs practical help now"]
    alternatives: ["speaks naturally when others are near"]
    characteristic_error: "Assumes her boredom and so ends his own chance."
    relationship_scope: "Amikura only"
    mode: ORDINARY_DOMINANT
    support_class: DEMONSTRATED
    maturity: CANDIDATE_POLICY
    epistemic_status: ANALYTICAL_INFERENCE
    occurrences: ["COTE:Y2V09:spine14:para0537 to COTE:Y2V09:spine14:para0562", "COTE:Y3V02:spine18:para0026 to COTE:Y3V02:spine18:para0047", "COTE:Y3V05:spine16:para0045 to COTE:Y3V05:spine16:para0053"]
    evidence: ["COTE:Y2V09:spine14:para0537 to COTE:Y2V09:spine14:para0562", "COTE:Y3V02:spine18:para0026 to COTE:Y3V02:spine18:para0047", "COTE:Y3V05:spine16:para0045 to COTE:Y3V05:spine16:para0053"]
    counterevidence: ["COTE:Y3V05:spine16:para0045 to COTE:Y3V05:spine16:para0053"]
    disconfirmed_by: "He confesses plainly with no change in encouragement."
    span: {valid_from: "Y2V09", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
    tests: []
  - id: R06
    revises: null
    trigger: "He holds a fact that would hurt or expose someone if spoken."
    appraisal: "They should not have to face this in public."
    competing_priorities: ["candour with friends", "protection of the absent person"]
    winning_priority: "protection of the absent person"
    response_family: ["lowers his voice", "gives a harmless substitute reason", "declines to certify hearsay", "leaves a silence alone"]
    excludes: ["gossip for effect"]
    counterconditions: ["he is flustered and the fact slips out"]
    alternatives: ["directs the asker to the person concerned"]
    characteristic_error: "Leaves a friend uninformed of something relevant."
    relationship_scope: "Friends and classmates"
    mode: ORDINARY_DOMINANT
    support_class: BOUNDED_EXTRAPOLATION
    maturity: OBSERVED
    epistemic_status: ANALYTICAL_INFERENCE
    occurrences: ["COTE:Y2V08:spine14:para0392 to COTE:Y2V08:spine14:para0396", "COTE:Y3V02:spine18:para0059 to COTE:Y3V02:spine18:para0066", "COTE:Y3V05:spine16:para0104 to COTE:Y3V05:spine16:para0128"]
    evidence: ["COTE:Y2V08:spine14:para0392 to COTE:Y2V08:spine14:para0396", "COTE:Y3V02:spine18:para0059 to COTE:Y3V02:spine18:para0066", "COTE:Y3V05:spine16:para0104 to COTE:Y3V05:spine16:para0128"]
    counterevidence: ["COTE:Y2V08:spine13:para0581 to COTE:Y2V08:spine13:para0590"]
    disconfirmed_by: "He tells a painful secret to entertain or to win favour."
    span: {valid_from: "Y2V08", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
    tests: []
knowledge:
  - id: K01
    proposition: "Ichinose and Ayanokōji have been physically close while he had a girlfriend."
    state: KNOWS
    route: "Opened the door on them"
    from: Y2V10
    false_belief: false
    evidence: ["COTE:Y2V10:spine15:para0264 to COTE:Y2V10:spine15:para0273"]
    span: {valid_from: "Y2V10", valid_until: null, closed_by: null, evidence_through: "Y2V10"}
  - id: K02
    proposition: "Amikura still likes a boy from middle school."
    state: TOLD
    route: "Ichinose"
    from: Y2V10
    false_belief: false
    evidence: ["COTE:Y2V10:spine15:para0381"]
    span: {valid_from: "Y2V10", valid_until: null, closed_by: null, evidence_through: "Y2V10"}
  - id: K03
    proposition: "Ayanokōji has wider purposes for the gym arrangement."
    state: NOT_SHOWN_TO_KNOW
    route: "Ayanokōji omits it"
    from: Y3V02
    false_belief: false
    evidence: ["COTE:Y3V02:spine18:para0080 to COTE:Y3V02:spine18:para0087"]
    span: {valid_from: "Y3V02", valid_until: null, closed_by: null, evidence_through: "Y3V02"}
  - id: K04
    proposition: "What truly happened in the rescue of Hiyori."
    state: HEARSAY_ONLY
    route: "Rumour"
    from: Y3V05
    false_belief: false
    evidence: ["COTE:Y3V05:spine16:para0104 to COTE:Y3V05:spine16:para0106"]
    span: {valid_from: "Y3V05", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
relationships:
  - id: D01
    toward: COTE_CHAR_AMIKURA
    trust: "High, mixed with awe"
    leverage_and_dependence: "Her opinion of him weighs more than she knows"
    disclosure: "Hides the feeling, with visible leaks"
    refusal_capacity: "Low; none is tested"
    modifies: [R03, R05, R06]
    evidence: ["COTE:Y2V09:spine14:para0424 to COTE:Y2V09:spine14:para0426", "COTE:Y2V09:spine14:para0532 to COTE:Y2V09:spine14:para0562", "COTE:Y3V05:spine16:para0027 to COTE:Y3V05:spine16:para0053"]
    span: {valid_from: "Y2V09", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
  - id: D02
    toward: COTE_CHAR_AYANOKOJI_KIYOTAKA
    trust: "Warm; modest about how close they are"
    leverage_and_dependence: "From Y2V09 uses him as go-between; from Y3V02 is used without knowing how far"
    disclosure: "Most open with him"
    refusal_capacity: "Can contradict him on behalf of others"
    modifies: [R03, R04, R05]
    evidence: ["COTE:Y2V08:spine13:para0578", "COTE:Y2V10:spine15:para0364 to COTE:Y2V10:spine15:para0365", "COTE:Y3V05:spine16:para0069 to COTE:Y3V05:spine16:para0082"]
    span: {valid_from: "Y2V08", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
  - id: D03
    toward: COTE_CHAR_ICHINOSE_HONAMI
    trust: "Loyal; intimidated within the Y2V10 scene, no lasting fear shown"
    leverage_and_dependence: "He holds hers; she holds his and has tied his hopes of Amikura to her goodwill, which Ayanokōji reads as bringing him under her control and away from Kanzaki's side"
    disclosure: "Has told her his history"
    refusal_capacity: "Not shown"
    modifies: [R04]
    evidence: ["COTE:Y2V10:spine15:para0304 to COTE:Y2V10:spine15:para0311", "COTE:Y2V10:spine15:para0376 to COTE:Y2V10:spine15:para0388"]
    span: {valid_from: "Y2V10", valid_until: null, closed_by: null, evidence_through: "Y2V10"}
  - id: D04
    toward: COTE_CHAR_KANZAKI_RYUJI
    trust: "Credits his good intent, dislikes his manner"
    leverage_and_dependence: "Kanzaki can close a discussion on him"
    disclosure: "Frank"
    refusal_capacity: "Moderate; repeats an objection once"
    modifies: [R03]
    evidence: ["COTE:Y2V09:spine14:para0370 to COTE:Y2V09:spine14:para0371", "COTE:Y2V12.5:spine20:para0821 to COTE:Y2V12.5:spine20:para0839"]
    span: {valid_from: "Y2V09", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}
  - id: D05
    toward: COTE_CHAR_KITO_HAYATO
    trust: "Fear softened into respect"
    leverage_and_dependence: "None lasting shown"
    disclosure: "Admits having no aim of his own"
    refusal_capacity: "Low under a glare"
    modifies: [R02]
    evidence: ["COTE:Y2V08:spine13:para0927 to COTE:Y2V08:spine13:para0930", "COTE:Y2V08:spine15:para0648 to COTE:Y2V08:spine15:para0673"]
    span: {valid_from: "Y2V08", valid_until: null, closed_by: null, evidence_through: "Y2V08"}
ordinary_life:
  - id: P01
    item: "Prefers enjoying a trip to chasing its point reward."
    category: EXPLICIT_PREFERENCE
    audience_and_constraint: "Said in the group discussion"
    occurrences: 1
    evidence: ["COTE:Y2V08:spine15:para0048 to COTE:Y2V08:spine15:para0052"]
    span: {valid_from: "Y2V08", valid_until: null, closed_by: null, evidence_through: "Y2V08"}
  - id: P02
    item: "Karaoke clowning with a microphone."
    category: SITUATIONAL_CHOICE
    audience_and_constraint: "Trying to lift a stiff room"
    occurrences: 1
    evidence: ["COTE:Y2V09:spine14:para0062 to COTE:Y2V09:spine14:para0067"]
    span: {valid_from: "Y2V09", valid_until: null, closed_by: null, evidence_through: "Y2V09"}
  - id: P03
    item: "The gym: partly a leaner body, chiefly nearness to Amikura; joining is not shown."
    category: SITUATIONAL_CHOICE
    audience_and_constraint: "Tells Ayanokōji"
    occurrences: 1
    evidence: ["COTE:Y3V02:spine18:para0026 to COTE:Y3V02:spine18:para0033"]
    span: {valid_from: "Y3V02", valid_until: null, closed_by: null, evidence_through: "Y3V02"}
  - id: P04
    item: "Food, music, reading, home life."
    category: UNKNOWN
    audience_and_constraint: "Never treated"
    occurrences: 0
    evidence: []
    span: {valid_from: "Y1V04", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
written_speech:
  - id: V01
    recipient_or_mode: "Peers and friends"
    self_reference: "俺"
    address: "おまえ or bare surname; 櫛田ちゃん for Kushida; bare surnames for Ichinose and Amikura"
    register: "Casual, seeking agreement, self-belittling jokes, softeners before disagreement"
    under_stress: "Stammering denial when teased"
    would_be_wrong: ["swagger", "cold sarcasm", "long strategic exposition", "habitual polite speech to classmates"]
    voice_coverage: unprofiled
    voice_permission: VOICE_PARAPHRASE_ONLY
    evidence: ["COTE:Y2V08:spine13:para0489 to COTE:Y2V08:spine13:para0502", "COTE:Y2V09:spine14:para0195 to COTE:Y2V09:spine14:para0198", "COTE:Y3V02:spine18:para0041 to COTE:Y3V02:spine18:para0060"]
    span: {valid_from: "Y2V08", valid_until: null, closed_by: null, evidence_through: "Y3V02"}
  - id: V02
    recipient_or_mode: "Caught out or lost for an answer (not under plain menace, where he stays casual)"
    self_reference: "俺"
    address: "Sudden honorifics"
    register: "Exaggerated politeness"
    under_stress: "The form itself is the stress sign"
    would_be_wrong: ["defiance", "composed formality as his ordinary manner"]
    voice_coverage: unprofiled
    voice_permission: VOICE_PARAPHRASE_ONLY
    evidence: ["COTE:Y2V10:spine15:para0286 to COTE:Y2V10:spine15:para0308", "COTE:Y2V08:spine15:para0657"]
    span: {valid_from: "Y2V08", valid_until: null, closed_by: null, evidence_through: "Y2V10"}
  - id: V03
    recipient_or_mode: "First-year students"
    self_reference: "俺"
    address: "Plain"
    register: "Unhurried reassurance, admits what he does not know"
    under_stress: "Not shown"
    would_be_wrong: ["lecturing", "claiming inside knowledge"]
    voice_coverage: unprofiled
    voice_permission: VOICE_PARAPHRASE_ONLY
    evidence: ["COTE:Y3V05:spine16:para0061 to COTE:Y3V05:spine16:para0115"]
    span: {valid_from: "Y3V05", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
abilities:
  - id: A01
    capacity: "Keeping company comfortable and talk going"
    demonstrated: "A mixed evening (Y2V10); two nervous first-years (Y3V05)"
    limits: "Fails alone with Amikura (Y2V09)"
    willingness: "High"
    evidence: ["COTE:Y2V08:spine15:para0648 to COTE:Y2V08:spine15:para0657", "COTE:Y2V10:spine15:para0187", "COTE:Y3V05:spine16:para0061 to COTE:Y3V05:spine16:para0067", "COTE:Y2V09:spine14:para0539"]
    span: {valid_from: "Y2V08", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
  - id: A02
    capacity: "Slightly above-average study and athletics; adequate beginner skier"
    demonstrated: "Ayanokōji cites his school ratings"
    limits: "Picked in Y2V10 by Horikita's side among the academically weaker of his class; no special skill by his own account (Y3V05)"
    willingness: "Would like an event in which to help (Y3V05)"
    evidence: ["COTE:Y2V08:spine13:para0603", "COTE:Y2V08:spine14:para0392 to COTE:Y2V08:spine14:para0393", "COTE:Y2V10:spine16:para0061 to COTE:Y2V10:spine16:para0072", "COTE:Y3V05:spine16:para0017 to COTE:Y3V05:spine16:para0022"]
    span: {valid_from: "Y2V08", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
  - id: A03
    capacity: "Noticing visible small discomfort"
    demonstrated: "Yamamura's lack of progress (Y2V08); Amikura's eyes in the sun (Y3V05)"
    limits: "Missed the girls' seating and Yamamura beside him (Y2V08) and Ichinose's low spirits (Y2V09)"
    willingness: "Acts once he notices"
    evidence: ["COTE:Y2V08:spine14:para0392 to COTE:Y2V08:spine14:para0396", "COTE:Y3V05:spine16:para0045 to COTE:Y3V05:spine16:para0053", "COTE:Y2V09:spine14:para0221", "COTE:Y2V08:spine13:para0846 to COTE:Y2V08:spine13:para0889"]
    span: {valid_from: "Y2V08", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
stress:
  - id: T01
    load: "Physical menace in close quarters"
    observed_change: "Shrinks, whispers, hides behind a friend, still tries small pleas"
    recovery: "Jokes soon after; by the third night asks Kitō a personal question"
    singular: false
    evidence: ["COTE:Y2V08:spine14:para0004 to COTE:Y2V08:spine14:para0021", "COTE:Y2V08:spine15:para0651 to COTE:Y2V08:spine15:para0652"]
    span: {valid_from: "Y2V08", valid_until: null, closed_by: null, evidence_through: "Y2V08"}
  - id: T02
    load: "Discovery of a dangerous secret"
    observed_change: "Flight, formal submission, then self-blame and confession"
    recovery: "Within the scene, once trust is given"
    singular: true
    evidence: ["COTE:Y2V10:spine15:para0264 to COTE:Y2V10:spine15:para0390"]
    span: {valid_from: "Y2V10", valid_until: null, closed_by: null, evidence_through: "Y2V10"}
negative_constraints:
  - id: N01
    unlikely: "Using a friend's secret as leverage"
    basis: REPEATED_CHOICE_AGAINST
    scope: "Ichinose and Ayanokōji through Y2V12.5"
    evidence: ["COTE:Y2V10:spine15:para0361", "COTE:Y2V12.5:spine20:para0810 to COTE:Y2V12.5:spine20:para0811"]
    span: {valid_from: "Y2V10", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}
  - id: N02
    unlikely: "Boasting of a skill or of inside knowledge"
    basis: REPEATED_CHOICE_AGAINST
    scope: "Y3V05 talk with Amikura and first-years; slight showing off in manner is allowed"
    evidence: ["COTE:Y3V05:spine16:para0015 to COTE:Y3V05:spine16:para0022", "COTE:Y3V05:spine16:para0104 to COTE:Y3V05:spine16:para0106"]
    span: {valid_from: "Y3V05", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
  - id: N03
    unlikely: "Endorsing a class plan that writes off most members"
    basis: REFUSAL
    scope: "Kanzaki's proposal"
    evidence: ["COTE:Y2V12.5:spine20:para0821 to COTE:Y2V12.5:spine20:para0836"]
    span: {valid_from: "Y2V12.5", valid_until: null, closed_by: null, evidence_through: "Y2V12.5"}
counterexamples:
  - id: X01
    against: R06
    conduct: "Blurts out Ichinose's feeling for Ayanokōji on the first evening of the trip"
    resolution: "Flustered slip, retracted; discretion is weaker when he is chatting happily"
    evidence: ["COTE:Y2V08:spine13:para0581 to COTE:Y2V08:spine13:para0590"]
    span: {valid_from: "Y2V08", valid_until: null, closed_by: null, evidence_through: "Y2V08"}
  - id: X02
    against: "The disinterested reading of his kindness"
    conduct: "Seeks advantage with girls and accepts Ichinose's help with Amikura"
    resolution: "Interest and kindness coexist; the offer came after his pledge"
    evidence: ["COTE:Y2V08:spine13:para0601", "COTE:Y2V10:spine15:para0376 to COTE:Y2V10:spine15:para0390"]
    span: {valid_from: "Y2V08", valid_until: null, closed_by: null, evidence_through: "Y2V10"}
  - id: X04
    against: "Timidity before menace"
    conduct: "Proposes going to help when five strangers surround Nishino and Yamamura (untagged line, probably his)"
    resolution: "Need of a companion can outrun fear; he was told to stay, so it is untested"
    evidence: ["COTE:Y2V08:spine14:para0535 to COTE:Y2V08:spine14:para0540"]
    span: {valid_from: "Y2V08", valid_until: null, closed_by: null, evidence_through: "Y2V08"}
  - id: X03
    against: R01
    conduct: "Agrees with four others to refuse Ryūen's plan"
    resolution: "Collective cover changes the appraisal"
    evidence: ["COTE:Y2V08:spine15:para0192"]
    span: {valid_from: "Y2V08", valid_until: null, closed_by: null, evidence_through: "Y2V08"}
scenario_permissions:
  - domain: "canonical encounter"
    permission: CONTEXT_ANCHORED
    voice_permission: VOICE_PARAPHRASE_ONLY
    reason: "Several detailed scenes with known partners"
    span: {valid_from: "Y2V08", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
  - domain: "ordinary social"
    permission: CONTEXT_ANCHORED
    voice_permission: VOICE_PARAPHRASE_ONLY
    reason: "Conduct is consistent across friends, juniors and strangers met at school"
    span: {valid_from: "Y2V08", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
  - domain: "high-stakes strategy"
    permission: STRUCTURAL_ONLY
    voice_permission: VOICE_PARAPHRASE_ONLY
    reason: "He objects to plans but has never made one"
    span: {valid_from: "Y2V09", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
  - domain: "intimate or romantic"
    permission: ABSTAIN_CHARACTER_SPECIFIC
    voice_permission: VOICE_ABSTAIN
    reason: "Only the depicted shyness and past may be described; no sexual scenarios"
    span: {valid_from: "Y2V09", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
  - domain: "cross-setting transfer"
    permission: ABSTAIN_CHARACTER_SPECIFIC
    voice_permission: VOICE_ABSTAIN
    reason: "Family, home and life outside school are unknown"
    span: {valid_from: "Y1V04", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
abstention:
  - question: "How would he take a refusal from Amikura?"
    missing_evidence: "She has not been asked"
    gate: null
    would_resolve: "A confession and its aftermath"
    evidence: ["COTE:Y3V05:spine16:para0031 to COTE:Y3V05:spine16:para0055"]
    span: {valid_from: "Y3V05", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
  - question: "Whom would he choose if Ichinose and Ayanokōji were enemies?"
    missing_evidence: "The loyalties have not collided on the page"
    gate: null
    would_resolve: "A demand by one that harms the other"
    evidence: ["COTE:Y2V10:spine15:para0399", "COTE:Y3V02:spine18:para0058"]
    span: {valid_from: "Y2V10", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
  - question: "Did he join the gym?"
    missing_evidence: "Not shown"
    gate: null
    would_resolve: "Any scene placing him there"
    evidence: ["COTE:Y3V02:spine18:para0089"]
    span: {valid_from: "Y3V02", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
```
