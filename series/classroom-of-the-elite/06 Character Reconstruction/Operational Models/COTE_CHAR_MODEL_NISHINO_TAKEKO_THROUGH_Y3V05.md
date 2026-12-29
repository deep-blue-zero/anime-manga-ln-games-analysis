---
title: "Nishino Takeko: conditional reconstruction model through Year 3 Volume 5"
series: "Classroom of the Elite / ようこそ実力至上主義の教室へ"
artifact_type: character_reconstruction_model
status: active_provisional
authority_state: accepted_at_boundary_Y3V05
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
character_id: COTE_CHAR_NISHINO_TAKEKO
source_boundary: Y3V05
model_version: '1.0'
basis_commit: 7e748fb0688baec7d2b4a1b2f84ee46babbae1cb
calibration: NOT_CALIBRATED_BEYOND_Y2SL
validation_status: "Reviewed against the source by a non-author; sealed probe results and limits in COTE_CHARACTER_VALIDATION_RECORD.md"
do_not_use_as_literary_evidence: true
created_at: '2026-12-22'
---

# Nishino Takeko: model

This is a narrow model. It should separate Nishino from an ordinary sharp-tongued classmate at three points: she follows Ryūen while refusing what she finds unacceptable; she shows an unpopular position sooner than conceal it; and she is steady among rough people but lost on formal occasions. The third rests largely on one exam. Nothing here has been tested, and the portrait itself is in the monograph.

```yaml
identity:
  character_id: COTE_CHAR_NISHINO_TAKEKO
  names: {ja: "西野武子", romanized: "Nishino Takeko", aliases: ["西野", "西野さん", "西野先輩"]}
  registry_entity_id: null
  monograph: "../../05 Character Monographs/COTE_CHAR_MONOGRAPH_NISHINO_TAKEKO_THROUGH_Y3V05.md"
source_boundary:
  admitted_through: Y3V05
  excluded: ["anything after Y3V05", "anime and manga", "Y1 and Y2 guidebooks (not consulted)"]
  inspection_lanes: [TEXT, STILL_IMAGE]
  interior_access: "One sustained passage, in the Y2V12 exam; otherwise outside observers."
  analyst_exposure: "Read all named scenes through Y3V05 before writing; not a blind forecast."
envelope:
  behavioral_breadth: narrow_diagnostic
  temporal_continuity: present
  relationship_coverage: specific_thin
  motive_access: strongly_inferred
  ordinary_life: present
  stress: singular
  written_voice: unprofiled
  negative_constraints: some
states:
  - id: S-Y1
    selector: "@Y1"
    polity: "POLITY-RYUEN"
    role: "Marginal member, known as a problem girl; first to object to the telephone search."
    self_conception: "Follows Ryūen on the whole but not in everything."
    dominant_tensions: ["obedience against privacy", "fear of suspicion against saying so"]
    changes_from_prior: []
    span: {valid_from: "Y1V06", valid_until: "Y2V01", closed_by: "Y2V02", evidence_through: "Y1V10"}
  - id: S-Y2
    selector: "@Y2"
    polity: "POLITY-RYUEN"
    role: "Isolated but useful member; Ishizaki's companion and brake; surprise exam champion (Y2V12)."
    self_conception: "Not troubled by solitude; rough-mannered; claims always to have been outspoken."
    dominant_tensions: ["scorn for obedience against actual compliance", "winning as a class against feeling for one classmate", "nerve with people against panic on a formal stage"]
    changes_from_prior:
      - {what: "Speaks to Ryūen without the earlier caution; she denies any change", change_cause: DEVELOPMENT, evidence: ["COTE:Y1V06:spine13:para0078", "COTE:Y2V08:spine13:para0873 to COTE:Y2V08:spine13:para0879"]}
      - {what: "Her brother's delinquency is disclosed", change_cause: REVEALED_NOT_NEW, evidence: ["COTE:Y2V08:spine15:para0289 to COTE:Y2V08:spine15:para0295"]}
    span: {valid_from: "Y2V02", valid_until: "Y3V02", closed_by: "Y3V03", evidence_through: "Y2V12"}
  - id: S-Y3V04
    selector: "@Y3V04"
    polity: "POLITY-RYUEN (Class B)"
    role: "Rank-and-file participant in the survival game; says they cannot lose to one man, charges toward the unseen Kōenji and is shot out (COTE:Y3V03:spine17:para0189 to COTE:Y3V03:spine17:para0192)."
    self_conception: "Not shown."
    dominant_tensions: ["No scene of her own in Y3V04; carry only the Y3V03 state"]
    changes_from_prior: []
    span: {valid_from: "Y3V03", valid_until: "Y3V04", closed_by: "Y3V05", evidence_through: "Y3V03"}
  - id: S-Y3V05
    selector: "@Y3V05"
    polity: "POLITY-RYUEN (Class B)"
    role: "Unused entrant; friend who questions how Hiyori was used."
    self_conception: "Reluctantly in the same position as Ishizaki; not one to make a fuss."
    dominant_tensions: ["relief at a good outcome against distrust of the method"]
    changes_from_prior:
      - {what: "Voices concern for a classmate's exposure to expulsion, unlike the Y2V05 vote; growth or a steady principle about consent, undecided", change_cause: RELATIONSHIP, evidence: ["COTE:Y3V05:spine16:para0601 to COTE:Y3V05:spine16:para0606", "COTE:Y2V05:spine15:para0212 to COTE:Y2V05:spine15:para0216"]}
      - {what: "Learns Hiyori asked for the role", change_cause: KNOWLEDGE, evidence: ["COTE:Y3V05:spine16:para0611 to COTE:Y3V05:spine16:para0616"]}
    span: {valid_from: "Y3V05", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
history:
  - id: H01
    event: "Her elder brother, once a delinquent, left high school, could not find decent work, suffered, and now works hard for a local builder on low pay."
    occurred: "Before the story; the work continues"
    disclosed: Y2V08
    known_to_character: "Throughout"
    evidence: ["COTE:Y2V08:spine15:para0289 to COTE:Y2V08:spine15:para0295"]
    span: {valid_from: "Y2V08", valid_until: null, closed_by: null, evidence_through: "Y2V08"}
  - id: H02
    event: "Ishizaki named her as a possible person to expel in place of Ryūen."
    occurred: Y1V10
    disclosed: Y1V10
    known_to_character: "Not shown to know"
    evidence: ["COTE:Y1V10:spine18:para0691 to COTE:Y1V10:spine18:para0694"]
    span: {valid_from: "Y1V10", valid_until: null, closed_by: null, evidence_through: "Y1V10"}
motives:
  - id: M01
    motive: "To keep what is private private, and to be taken as she openly is."
    protected_interest: "Self-possession"
    basis: SELF_REPORT
    yields_to: ["a limited official check"]
    evidence: ["COTE:Y1V06:spine13:para0074 to COTE:Y1V06:spine13:para0085", "COTE:Y2V05:spine15:para0100 to COTE:Y2V05:spine15:para0101"]
    span: {valid_from: "Y1V06", valid_until: null, closed_by: null, evidence_through: "Y2V05"}
  - id: M02
    motive: "To see her class win without waste."
    protected_interest: "Class advantage"
    basis: SELF_REPORT
    yields_to: ["Ryūen's order", "doubt about risking a classmate's expulsion as a lure (Y3V05)"]
    evidence: ["COTE:Y2V05:spine15:para0100 to COTE:Y2V05:spine15:para0102", "COTE:Y2V05:spine15:para0212 to COTE:Y2V05:spine15:para0216", "COTE:Y3V05:spine16:para0606"]
    span: {valid_from: "Y2V05", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
  - id: M03
    motive: "To keep an individual near her out of harm or embarrassment."
    protected_interest: "The person's safety and room to choose"
    basis: INFERRED
    yields_to: ["class policy, in the case of Ibuki (Y2V05)"]
    evidence: ["COTE:Y2V08:spine14:para0543 to COTE:Y2V08:spine14:para0578", "COTE:Y2V04:spine16:para0535 to COTE:Y2V04:spine16:para0539", "COTE:Y3V05:spine16:para0601 to COTE:Y3V05:spine16:para0606"]
    span: {valid_from: "Y2V04", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
rules:
  - id: R01
    revises: null
    trigger: "Ryūen gives an order that is tiresome or against her opinion but does not open her private life."
    appraisal: "He leads; I need not like it."
    competing_priorities: ["own judgment", "class order"]
    winning_priority: "class order, with her view on record"
    response_family: ["complies", "states her disagreement", "presses him for a method"]
    excludes: ["covert sabotage", "flattery"]
    counterconditions: ["the order exposes her private matters"]
    alternatives: ["complains to Ishizaki instead"]
    characteristic_error: "Helps with a distasteful act without voicing anything."
    relationship_scope: "Ryūen"
    mode: MIXED
    support_class: BOUNDED_EXTRAPOLATION
    maturity: OBSERVED
    epistemic_status: ANALYTICAL_INFERENCE
    occurrences: ["COTE:Y2V04.5:spine15:para0402 to COTE:Y2V04.5:spine15:para0411", "COTE:Y2V05:spine15:para0138", "COTE:Y2V12:spine16:para0014"]
    evidence: ["COTE:Y1V06:spine13:para0077", "COTE:Y2V04.5:spine15:para0402 to COTE:Y2V04.5:spine15:para0411", "COTE:Y2V05:spine15:para0138"]
    counterevidence: ["COTE:Y1V06:spine13:para0070 to COTE:Y1V06:spine13:para0072", "COTE:Y2V08:spine15:para0284"]
    disconfirmed_by: "She secretly works against an order while professing to obey."
    span: {valid_from: "Y1V06", valid_until: null, closed_by: null, evidence_through: "Y2V12"}
    tests: []
  - id: R02
    revises: null
    trigger: "Authority demands access to something personal."
    appraisal: "This is a different thing from what I agreed to."
    competing_priorities: ["safety from suspicion", "privacy"]
    winning_priority: "privacy"
    response_family: ["objects aloud", "draws the exact line", "accepts looking suspicious"]
    excludes: ["silent evasion", "inventing a false excuse"]
    counterconditions: ["the check is narrow and official"]
    alternatives: ["yields under direct force (untested)"]
    characteristic_error: "Draws suspicion she could have avoided."
    relationship_scope: "Ryūen and class"
    mode: ACUTE_STRESS
    support_class: BOUNDED_EXTRAPOLATION
    maturity: OBSERVED
    epistemic_status: ANALYTICAL_INFERENCE
    occurrences: ["COTE:Y1V06:spine13:para0068 to COTE:Y1V06:spine13:para0085"]
    evidence: ["COTE:Y1V06:spine13:para0068 to COTE:Y1V06:spine13:para0085"]
    counterevidence: []
    disconfirmed_by: "She submits quietly to a comparable search."
    span: {valid_from: "Y1V06", valid_until: null, closed_by: null, evidence_through: "Y1V06"}
    tests: []
  - id: R03
    revises: null
    trigger: "People who hold an unpopular position are asked to identify themselves."
    appraisal: "Hiding is worse than being known."
    competing_priorities: ["self-protection", "openness"]
    winning_priority: "openness"
    response_family: ["raises her hand with apparent indifference", "gives a short practical reason"]
    excludes: ["denial", "moral self-justification"]
    counterconditions: ["disclosure would expose something private"]
    alternatives: ["changes vote on order but says her mind is unchanged"]
    characteristic_error: "Underrates the danger to herself."
    relationship_scope: "Own class"
    mode: ORDINARY_DOMINANT
    support_class: BOUNDED_EXTRAPOLATION
    maturity: OBSERVED
    epistemic_status: ANALYTICAL_INFERENCE
    occurrences: ["COTE:Y2V05:spine15:para0030 to COTE:Y2V05:spine15:para0138"]
    evidence: ["COTE:Y2V05:spine15:para0030", "COTE:Y2V05:spine15:para0089 to COTE:Y2V05:spine15:para0102", "COTE:Y2V05:spine15:para0138"]
    counterevidence: ["COTE:Y2V05:spine15:para0166 to COTE:Y2V05:spine15:para0168", "COTE:Y2V02:spine13:para1013"]
    disconfirmed_by: "She lets another be blamed for a position she knows is hers."
    span: {valid_from: "Y2V05", valid_until: null, closed_by: null, evidence_through: "Y2V05"}
    tests: []
  - id: R04
    revises: null
    trigger: "Outsiders bully a weaker companion in front of her."
    appraisal: "They are in the wrong and can be answered."
    competing_priorities: ["own safety", "companion's safety"]
    winning_priority: "companion's safety"
    response_family: ["steps in front", "talks back", "breaks free if held", "takes the companion away"]
    excludes: ["pleading", "leaving her behind"]
    counterconditions: ["class policy requires the sacrifice", "a warning gesture will serve better"]
    alternatives: ["lets stronger allies fight while she removes the victim"]
    characteristic_error: "Raises the temperature."
    relationship_scope: "Yamamura; extension to others bounded"
    mode: ACUTE_STRESS
    support_class: BOUNDED_EXTRAPOLATION
    maturity: OBSERVED
    epistemic_status: ANALYTICAL_INFERENCE
    occurrences: ["COTE:Y2V08:spine14:para0542 to COTE:Y2V08:spine14:para0578"]
    evidence: ["COTE:Y2V08:spine14:para0542 to COTE:Y2V08:spine14:para0553", "COTE:Y2V08:spine14:para0578"]
    counterevidence: ["COTE:Y2V05:spine15:para0212 to COTE:Y2V05:spine15:para0216"]
    disconfirmed_by: "She stands by silently in a comparable case with no class interest involved."
    span: {valid_from: "Y2V08", valid_until: null, closed_by: null, evidence_through: "Y2V08"}
    tests: []
  - id: R05
    revises: null
    trigger: "Ishizaki boasts, blunders into another's private matter or is about to endanger himself."
    appraisal: "Somebody has to stop him."
    competing_priorities: ["amusement", "others' privacy", "his safety"]
    winning_priority: "stopping him"
    response_family: ["dry deflation", "grabs or thumps him", "answers for the other person", "grants a small compliment and withdraws part of it"]
    excludes: ["unmixed praise", "admitting closeness"]
    counterconditions: ["she is curious about the same matter"]
    alternatives: ["asks the same question more quietly"]
    characteristic_error: "Hides concern so well that it reads as contempt."
    relationship_scope: "Ishizaki"
    mode: ORDINARY_DOMINANT
    support_class: DEMONSTRATED
    maturity: CANDIDATE_POLICY
    epistemic_status: ANALYTICAL_INFERENCE
    occurrences: ["COTE:Y2V04:spine16:para0535 to COTE:Y2V04:spine16:para0539", "COTE:Y2V05:spine15:para0212 to COTE:Y2V05:spine15:para0216", "COTE:Y3V05:spine16:para0578 to COTE:Y3V05:spine16:para0581"]
    evidence: ["COTE:Y2V04:spine16:para0535 to COTE:Y2V04:spine16:para0539", "COTE:Y2V05:spine15:para0212 to COTE:Y2V05:spine15:para0216", "COTE:Y3V05:spine16:para0493 to COTE:Y3V05:spine16:para0508", "COTE:Y3V05:spine16:para0676 to COTE:Y3V05:spine16:para0695"]
    counterevidence: ["COTE:Y2V02:spine13:para0998 to COTE:Y2V02:spine13:para1014"]
    disconfirmed_by: "She repeatedly eggs him on into another person's distress."
    span: {valid_from: "Y2V02", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
    tests: []
  - id: R06
    revises: null
    trigger: "She must represent others on a solemn, formal occasion of a kind she has no experience of."
    appraisal: "I am out of place and must do something."
    competing_priorities: ["patience", "relief from uncertainty"]
    winning_priority: "relief from uncertainty"
    response_family: ["freezes", "misses early information", "acts on a hunch", "turns anger on the task and herself"]
    excludes: ["composed waiting"]
    counterconditions: ["preparation, a partner or a verbal opponent (all untested)"]
    alternatives: ["passes when courage runs out"]
    characteristic_error: "Defeats herself by groundless guesses, the second prompted by her opponent's feint."
    relationship_scope: "Sanada and the exam setting"
    mode: ACUTE_STRESS
    support_class: BOUNDED_EXTRAPOLATION
    maturity: OBSERVED
    epistemic_status: ANALYTICAL_INFERENCE
    occurrences: ["COTE:Y2V12:spine16:para0012 to COTE:Y2V12:spine16:para0066"]
    evidence: ["COTE:Y2V12:spine16:para0012 to COTE:Y2V12:spine16:para0066"]
    counterevidence: []
    disconfirmed_by: "She handles a comparable solo task calmly."
    span: {valid_from: "Y2V12", valid_until: null, closed_by: null, evidence_through: "Y2V12"}
    tests: []
  - id: R07
    revises: null
    trigger: "Asked to confront someone, or tempted to, when it would change nothing."
    appraisal: "Easy to do and pointless."
    competing_priorities: ["candour", "economy"]
    winning_priority: "economy"
    response_family: ["declines with a reason", "signals others to keep out", "waits until a blunt word can work"]
    excludes: ["performing outrage on request"]
    counterconditions: ["the noise becomes a nuisance to everybody", "someone is being hurt"]
    alternatives: ["raises the matter with friends"]
    characteristic_error: "May let a grievance stay among friends."
    relationship_scope: "Ryūen and Kitō, one quarrel on the school trip"
    mode: ORDINARY_DOMINANT
    support_class: BOUNDED_EXTRAPOLATION
    maturity: OBSERVED
    epistemic_status: ANALYTICAL_INFERENCE
    occurrences: ["COTE:Y2V08:spine13:para0934", "COTE:Y2V08:spine15:para0118 to COTE:Y2V08:spine15:para0121"]
    evidence: ["COTE:Y2V08:spine13:para0934", "COTE:Y2V08:spine13:para1020 to COTE:Y2V08:spine13:para1027", "COTE:Y2V08:spine15:para0118 to COTE:Y2V08:spine15:para0121"]
    counterevidence: ["COTE:Y2V08:spine13:para0873 to COTE:Y2V08:spine13:para0879"]
    disconfirmed_by: "She routinely scolds without regard to effect."
    span: {valid_from: "Y2V08", valid_until: null, closed_by: null, evidence_through: "Y2V08"}
    tests: []
knowledge:
  - id: K01
    proposition: "Hiyori knowingly asked for the role that exposed her to expulsion."
    state: TOLD
    route: "Hiyori"
    from: Y3V05
    false_belief: "Before this she assumed Ryūen had simply used her"
    evidence: ["COTE:Y3V05:spine16:para0606 to COTE:Y3V05:spine16:para0616"]
    span: {valid_from: "Y3V05", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
  - id: K02
    proposition: "Why Ryūen chose her for the exam."
    state: DOES_NOT_KNOW
    route: "Never explained to her on the page"
    from: Y2V12
    false_belief: false
    evidence: ["COTE:Y2V12:spine16:para0014", "COTE:Y2V12:spine16:para0085 to COTE:Y2V12:spine16:para0087"]
    span: {valid_from: "Y2V12", valid_until: null, closed_by: null, evidence_through: "Y2V12"}
  - id: K03
    proposition: "Why Ryūen returned her telephone unread."
    state: TOLD_IN_PART
    route: "He declared her cleared before the class"
    from: Y1V06
    false_belief: false
    evidence: ["COTE:Y1V06:spine13:para0087 to COTE:Y1V06:spine13:para0099", "COTE:Y1V06:spine13:para0178"]
    span: {valid_from: "Y1V06", valid_until: null, closed_by: null, evidence_through: "Y1V06"}
relationships:
  - id: D01
    toward: COTE_CHAR_RYUEN_KAKERU
    trust: "Accepts his lead; distrusts some methods"
    leverage_and_dependence: "He commands; he uses her where a girl's presence is needed (Y2V04.5); why he chose her for the exam (Y2V12) is unknown"
    disclosure: "States views, not feelings"
    refusal_capacity: "Real but selective"
    modifies: [R01, R02, R07]
    evidence: ["COTE:Y1V06:spine13:para0077", "COTE:Y2V08:spine13:para0873 to COTE:Y2V08:spine13:para0879", "COTE:Y3V05:spine16:para0601 to COTE:Y3V05:spine16:para0606"]
    span: {valid_from: "Y1V06", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
  - id: D02
    toward: COTE_CHAR_ISHIZAKI_DAICHI
    trust: "Comfortable, denied"
    leverage_and_dependence: "He finds her company; she restrains him"
    disclosure: "Speaks of her brother in front of him, though in answer to Ayanokōji"
    refusal_capacity: "High in words; often ends up beside him anyway"
    modifies: [R05]
    evidence: ["COTE:Y2V02:spine15:para0262 to COTE:Y2V02:spine15:para0267", "COTE:Y2V08:spine15:para0225 to COTE:Y2V08:spine15:para0235", "COTE:Y2V08:spine15:para0288 to COTE:Y2V08:spine15:para0295", "COTE:Y3V05:spine16:para0689 to COTE:Y3V05:spine16:para0695"]
    span: {valid_from: "Y2V02", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
  - id: D03
    toward: COTE_CHAR_SHIINA_HIYORI
    trust: "Gentle and curious"
    leverage_and_dependence: "None shown"
    disclosure: "Shares her doubt about Ryūen (Y3V05)"
    refusal_capacity: "Lets the matter rest when corrected (Y3V05)"
    modifies: [R05]
    evidence: ["COTE:Y2V04:spine16:para0535 to COTE:Y2V04:spine16:para0539", "COTE:Y3V05:spine16:para0570 to COTE:Y3V05:spine16:para0573", "COTE:Y3V05:spine16:para0601 to COTE:Y3V05:spine16:para0637"]
    span: {valid_from: "Y2V04", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
  - id: D04
    toward: COTE_CHAR_YAMAMURA_MIKI
    trust: "Protective"
    leverage_and_dependence: "None"
    disclosure: "Little"
    refusal_capacity: "Not tested"
    modifies: [R04]
    evidence: ["COTE:Y2V08:spine14:para0542 to COTE:Y2V08:spine14:para0578", "COTE:Y2V08:spine16:para0100"]
    span: {valid_from: "Y2V08", valid_until: null, closed_by: null, evidence_through: "Y2V08"}
ordinary_life:
  - id: P01
    item: "Skiing; wanted more of it."
    category: EXPLICIT_PREFERENCE
    audience_and_constraint: "School-trip group"
    occurrences: 1
    evidence: ["COTE:Y2V08:spine13:para1039"]
    span: {valid_from: "Y2V08", valid_until: null, closed_by: null, evidence_through: "Y2V08"}
  - id: P02
    item: "Stayed on the beginners' slope although able to do more."
    category: ACCOMMODATION
    audience_and_constraint: "Two beginners would otherwise be left; she gives nerves as the reason"
    occurrences: 1
    evidence: ["COTE:Y2V08:spine14:para0277 to COTE:Y2V08:spine14:para0280"]
    span: {valid_from: "Y2V08", valid_until: null, closed_by: null, evidence_through: "Y2V08"}
  - id: P03
    item: "Solitary browsing and staying in."
    category: REPEATED_VOLUNTARY_CHOICE
    audience_and_constraint: "Free time on the trip; a persistent invitation can move her"
    occurrences: 2
    evidence: ["COTE:Y2V08:spine14:para0144", "COTE:Y2V08:spine16:para0050 to COTE:Y2V08:spine16:para0055"]
    span: {valid_from: "Y2V08", valid_until: null, closed_by: null, evidence_through: "Y2V08"}
  - id: P04
    item: "Dislikes running in heat and calls it a waste of stamina."
    category: EXPLICIT_PREFERENCE
    audience_and_constraint: "To Ishizaki during the island exam"
    occurrences: 1
    evidence: ["COTE:Y2V03:spine14:para0074 to COTE:Y2V03:spine14:para0083"]
    span: {valid_from: "Y2V03", valid_until: null, closed_by: null, evidence_through: "Y2V03"}
written_speech:
  - id: V01
    recipient_or_mode: "Ishizaki and familiar boys"
    self_reference: "私"
    address: "あんた; 石崎 bare; 小宮くん as an exception, though once bare 小宮; 綾小路くん in Y2V02, of him bare 綾小路 in Y3V05"
    register: "Casual, compact, deflating; short refusals and rhetorical questions"
    under_stress: "Speaks more plainly and slowly when a thing matters"
    would_be_wrong: ["gushing", "polite forms with peers", "long self-explanation"]
    voice_coverage: unprofiled
    voice_permission: VOICE_PARAPHRASE_ONLY
    evidence: ["COTE:Y2V02:spine13:para0998", "COTE:Y2V02:spine13:para1013", "COTE:Y3V05:spine16:para0586", "COTE:Y3V05:spine16:para0606", "COTE:Y2V02:spine13:para0936 to COTE:Y2V02:spine13:para0956", "COTE:Y2V03:spine14:para0074 to COTE:Y2V03:spine14:para0083", "COTE:Y3V05:spine16:para0493 to COTE:Y3V05:spine16:para0508"]
    span: {valid_from: "Y2V02", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
  - id: V02
    recipient_or_mode: "Ryūen"
    self_reference: "私"
    address: "龍園くん in Y1V06; from Y2V05 龍園 or あんた"
    register: "Direct challenge or grudging assent"
    under_stress: "In Y1V06 insistent and halting"
    would_be_wrong: ["くん after Year 2 begins without a reason", "deferential speech"]
    voice_coverage: unprofiled
    voice_permission: VOICE_PARAPHRASE_ONLY
    evidence: ["COTE:Y1V06:spine13:para0072 to COTE:Y1V06:spine13:para0077", "COTE:Y2V05:spine15:para0161 to COTE:Y2V05:spine15:para0168", "COTE:Y2V08:spine13:para0873 to COTE:Y2V08:spine13:para0879"]
    span: {valid_from: "Y1V06", valid_until: null, closed_by: null, evidence_through: "Y2V08"}
  - id: V03
    recipient_or_mode: "Hiyori"
    self_reference: "私"
    address: "椎名"
    register: "Quieter questions, light teasing, no scolding"
    under_stress: "Not shown"
    would_be_wrong: ["mockery of her feelings"]
    voice_coverage: unprofiled
    voice_permission: VOICE_PARAPHRASE_ONLY
    evidence: ["COTE:Y3V05:spine16:para0570 to COTE:Y3V05:spine16:para0573", "COTE:Y3V05:spine16:para0601 to COTE:Y3V05:spine16:para0606", "COTE:Y3V05:spine16:para0712 to COTE:Y3V05:spine16:para0716"]
    span: {valid_from: "Y3V05", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
abilities:
  - id: A01
    capacity: "Reading other people's feelings at close range"
    demonstrated: "Komiya's love (Y2V02); Ishizaki's low mood (Y3V05)"
    limits: "Useless to her when watching strangers on a screen (Y2V12)"
    willingness: "Curious, but guards the subject from ridicule"
    evidence: ["COTE:Y2V02:spine13:para0967 to COTE:Y2V02:spine13:para0969", "COTE:Y3V05:spine16:para0689", "COTE:Y2V12:spine16:para0022 to COTE:Y2V12:spine16:para0033"]
    span: {valid_from: "Y2V02", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
  - id: A02
    capacity: "Holding her ground in a face-to-face quarrel"
    demonstrated: "Five hostile boys (Y2V08); Ryūen"
    limits: "No fighting skill shown"
    willingness: "When it can do some good"
    evidence: ["COTE:Y1V06:spine13:para0077", "COTE:Y2V08:spine14:para0543 to COTE:Y2V08:spine14:para0553", "COTE:Y2V08:spine13:para0873 to COTE:Y2V08:spine13:para0879", "COTE:Y2V08:spine15:para0121"]
    span: {valid_from: "Y1V06", valid_until: null, closed_by: null, evidence_through: "Y2V08"}
  - id: A03
    capacity: "Intermediate skiing"
    demonstrated: "Self-described and seen on the trip"
    limits: "None stated beyond her claim of nerves"
    willingness: "Gives it up for beginners"
    evidence: ["COTE:Y2V08:spine13:para0229", "COTE:Y2V08:spine14:para0277 to COTE:Y2V08:spine14:para0280"]
    span: {valid_from: "Y2V08", valid_until: null, closed_by: null, evidence_through: "Y2V08"}
stress:
  - id: T01
    load: "Solo formal contest with opaque rules"
    observed_change: "Forgets to sit, loses minutes, guesses, falls into self-directed anger"
    recovery: "Not shown"
    singular: true
    evidence: ["COTE:Y2V12:spine16:para0012 to COTE:Y2V12:spine16:para0066"]
    span: {valid_from: "Y2V12", valid_until: null, closed_by: null, evidence_through: "Y2V12"}
  - id: T02
    load: "Being suspected before the class"
    observed_change: "Speech becomes insistent; position holds"
    recovery: "Cleared by Ryūen within the scene"
    singular: true
    evidence: ["COTE:Y1V06:spine13:para0070 to COTE:Y1V06:spine13:para0099"]
    span: {valid_from: "Y1V06", valid_until: null, closed_by: null, evidence_through: "Y1V06"}
negative_constraints:
  - id: N01
    unlikely: "Scolding someone merely because she is asked to"
    basis: REFUSAL
    scope: "Quarrel between Ryūen and Kitō"
    evidence: ["COTE:Y2V08:spine15:para0118 to COTE:Y2V08:spine15:para0121"]
    span: {valid_from: "Y2V08", valid_until: null, closed_by: null, evidence_through: "Y2V08"}
  - id: N02
    unlikely: "Concealing her part in an unpopular vote"
    basis: AVERSION
    scope: "Own class"
    evidence: ["COTE:Y2V05:spine15:para0089 to COTE:Y2V05:spine15:para0101"]
    span: {valid_from: "Y2V05", valid_until: null, closed_by: null, evidence_through: "Y2V05"}
  - id: N03
    unlikely: "Making sport of a quiet person's love affair"
    basis: REPEATED_CHOICE_AGAINST
    scope: "Hiyori; milder teasing is allowed"
    evidence: ["COTE:Y2V04:spine16:para0535 to COTE:Y2V04:spine16:para0539", "COTE:Y3V05:spine16:para0578 to COTE:Y3V05:spine16:para0581"]
    span: {valid_from: "Y2V04", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
counterexamples:
  - id: X01
    against: "Protector of the vulnerable"
    conduct: "Detains a junior girl, Nanase, until Ryūen comes, stays as the female presence that covers the men, and then helps lead away another junior's partner so that he can be questioned alone"
    resolution: "Class duty can override; no objection is on the page"
    evidence: ["COTE:Y2V04.5:spine15:para0402 to COTE:Y2V04.5:spine15:para0411", "COTE:Y2V04.5:spine15:para0474 to COTE:Y2V04.5:spine15:para0486"]
    span: {valid_from: "Y2V04.5", valid_until: null, closed_by: null, evidence_through: "Y2V04.5"}
  - id: X02
    against: R04
    conduct: "Stops Ishizaki from standing up for Ibuki"
    resolution: "Class interest, protection of Ishizaki, or both; unresolved"
    evidence: ["COTE:Y2V05:spine15:para0209 to COTE:Y2V05:spine15:para0216"]
    span: {valid_from: "Y2V05", valid_until: null, closed_by: null, evidence_through: "Y2V05"}
  - id: X03
    against: "Outsiders should keep out of love affairs"
    conduct: "Devises a pretext for questioning Komiya"
    resolution: "Unexplained; perhaps curiosity or helpfulness to Ishizaki. The pretext is also a small deception, and counts against R03"
    evidence: ["COTE:Y2V02:spine13:para0991", "COTE:Y2V02:spine13:para1012 to COTE:Y2V02:spine13:para1014"]
    span: {valid_from: "Y2V02", valid_until: null, closed_by: null, evidence_through: "Y2V02"}
scenario_permissions:
  - domain: "canonical encounter"
    permission: CONTEXT_ANCHORED
    voice_permission: VOICE_PARAPHRASE_ONLY
    reason: "Usable with Ishizaki, Ryūen, Hiyori and the trip group"
    span: {valid_from: "Y1V06", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
  - domain: "ordinary social"
    permission: CONTEXT_ANCHORED
    voice_permission: VOICE_PARAPHRASE_ONLY
    reason: "Trip and walking scenes give a consistent manner"
    span: {valid_from: "Y2V02", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
  - domain: "high-stakes strategy"
    permission: STRUCTURAL_ONLY
    voice_permission: VOICE_PARAPHRASE_ONLY
    reason: "One vote and one failed exam; no strategy of her own"
    span: {valid_from: "Y2V05", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
  - domain: "intimate or romantic"
    permission: ABSTAIN_CHARACTER_SPECIFIC
    voice_permission: VOICE_ABSTAIN
    reason: "Nothing evidenced for her; no romantic or sexual scenarios"
    span: {valid_from: "Y1V06", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
  - domain: "cross-setting transfer"
    permission: ABSTAIN_CHARACTER_SPECIFIC
    voice_permission: VOICE_ABSTAIN
    reason: "One brother is all that is known of life outside school"
    span: {valid_from: "Y1V06", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
abstention:
  - question: "Will she confront Ryūen about using Hiyori?"
    missing_evidence: "She has raised it only with friends, and Hiyori has since answered it"
    gate: null
    would_resolve: "A scene with Ryūen after Y3V05"
    evidence: ["COTE:Y3V05:spine16:para0601 to COTE:Y3V05:spine16:para0637"]
    span: {valid_from: "Y3V05", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
  - question: "Has she changed since the expulsion vote?"
    missing_evidence: "No second comparable vote"
    gate: null
    would_resolve: "A renewed choice between points and a classmate"
    evidence: ["COTE:Y2V05:spine15:para0100 to COTE:Y2V05:spine15:para0138", "COTE:Y3V05:spine16:para0606"]
    span: {valid_from: "Y2V05", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
  - question: "How did she take her exam defeat?"
    missing_evidence: "The narration leaves her at the door"
    gate: null
    would_resolve: "Any later mention by her"
    evidence: ["COTE:Y2V12:spine16:para0064 to COTE:Y2V12:spine16:para0066"]
    span: {valid_from: "Y2V12", valid_until: null, closed_by: null, evidence_through: "Y3V05"}
```
