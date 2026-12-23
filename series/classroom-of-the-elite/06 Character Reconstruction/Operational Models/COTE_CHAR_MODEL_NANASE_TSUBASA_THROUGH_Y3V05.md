---
title: "Character Reconstruction Model: Nanase Tsubasa through Y3V05"
series: "Classroom of the Elite / ようこそ実力至上主義の教室へ"
artifact_type: character_reconstruction_model
status: active_provisional
authority_state: accepted_at_boundary_Y3V05
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
character_id: COTE_CHAR_NANASE_TSUBASA
source_boundary: Y3V05
model_version: '1.0'
basis_commit: 7e748fb0688baec7d2b4a1b2f84ee46babbae1cb
calibration: NOT_CALIBRATED_BEYOND_Y2SL
validation_status: "Reviewed against the source by a non-author; sealed probe results and limits in COTE_CHARACTER_VALIDATION_RECORD.md"
do_not_use_as_literary_evidence: true
created_at: '2026-12-22'
---

# Nanase Tsubasa: reconstruction model

This model compresses the monograph for bounded use. It is not evidence about the novels. It takes Nanase (七瀬翼) as a person whose remorse at not having noticed one collapse turns into guarding, watching and private decision. Her courtesy is ordinary conduct and also shelter for what she withholds. Use the Year 3 states only with knowledge she has at that point, and never let her know what Ishigami Kyō or Ayanokōji Kiyotaka thinks in private.

```yaml
identity:
  character_id: COTE_CHAR_NANASE_TSUBASA
  names: {ja: 七瀬翼, romanized: Nanase Tsubasa, aliases: []}
  registry_entity_id: null
  monograph: "../../05 Character Monographs/COTE_CHAR_MONOGRAPH_NANASE_TSUBASA_THROUGH_Y3V05.md"
source_boundary:
  admitted_through: Y3V05
  excluded: []
  inspection_lanes: [TEXT, STILL_IMAGE]
  interior_access: Two first-person monologues (Y2V03, Y3V02); close third person in Y2V04.5 and Y3V05; otherwise seen by Kiyotaka, Amasawa, Horikita and Shiraishi.
  analyst_exposure: Read through Y3V05; later disclosures were known while Year 2 states were written and are marked.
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
  - id: S-Y2A
    selector: '@Y2 before the mountain (Y2V01 to Y2V03)'
    polity: POLITY-CLASS-1D
    role: Hōsen's partner in Class 1-D; sent by Tsukishiro to have Kiyotaka expelled (disclosed Y2V03)
    self_conception: An avenger who needs a borrowed justice to act
    dominant_tensions: [revenge against fairness to a man who seems ordinary, dislike of violence against use of it]
    changes_from_prior: []
    span: {valid_from: Y2V01, valid_until: Y2V03, closed_by: "Y2V03: COTE:Y2V03:spine21:para0273", evidence_through: Y2V03}
  - id: S-Y2B
    selector: '@Y2 after the mountain (Y2V04 to Y2V12)'
    polity: POLITY-CLASS-1D
    role: Kiyotaka's volunteer guard; from Y2V09 student council secretary
    self_conception: Someone making up for a wrong
    dominant_tensions: [obedience to Kiyotaka against private estimate of his danger, frankness against undisclosed ties (disclosed Y3V01)]
    changes_from_prior:
      - {what: 'direction of the duty reversed, from expelling Kiyotaka to protecting him', change_cause: KNOWLEDGE, evidence: [COTE:Y2V03:spine21:para0242, COTE:Y2V03:spine21:para0273, COTE:Y2V03:spine21:para0276]}
      - {what: 'secret protective disobedience', change_cause: RELATIONSHIP, evidence: [COTE:Y2V04.5:spine15:para0457-para0459]}
    span: {valid_from: Y2V04, valid_until: Y2V12.5, closed_by: Y3V01, evidence_through: Y3V01}
  - id: S-Y3V04
    selector: '@Y3V04'
    polity: POLITY-CLASS-2D
    role: Secretary; agent in contact with Tsukishiro; organiser against Ishigami and Atsuomi
    self_conception: One who knows the danger and must therefore stop it
    dominant_tensions: [saving Kiyotaka against controlling him, need of allies against secrecy]
    changes_from_prior:
      - {what: 'contact with Tsukishiro and Eiichirō being alive become visible to the reader', change_cause: REVEALED_NOT_NEW, evidence: [COTE:Y3V01:spine20:para0310-para0312, COTE:Y3V02:spine11:para0005-para0008]}
      - {what: 'expulsion of a rival and use of a personal threat as argument', change_cause: CONTEXT, evidence: [COTE:Y3V04:spine15:para0053-para0056, COTE:Y3V04:spine15:para0215-para0226]}
    span: {valid_from: Y3V01, valid_until: Y3V04, closed_by: Y3V05, evidence_through: Y3V04}
  - id: S-Y3V05
    selector: '@Y3V05'
    polity: POLITY-CLASS-2D
    role: As before; at the end held by the school for a serious breach, punishment undecided
    self_conception: Out of time, still responsible
    dominant_tensions: [judgement that she may be walking into a trap against fear of being too late]
    changes_from_prior:
      - {what: 'haste; search for a person able to receive Kiyotaka''s past', change_cause: CONTEXT, evidence: [COTE:Y3V05:spine16:para0324-para0327, COTE:Y3V05:spine16:para0433, COTE:Y3V05:spine17:para0286]}
      - {what: 'second phone in Kiyotaka''s hands; school phone taken', change_cause: RESOURCE, evidence: [COTE:Y3V05:spine17:para0231-para0234, COTE:Y3V05:spine17:para0251-para0254, COTE:Y3V05:spine18:para0009-para0010]}
    span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}
history:
  - {id: H01, event: 'Eiichirō found in his flat on 14 February; survives with prolonged loss of consciousness', occurred: before Y2V01, disclosed: 'Y2V03 in part, Y3V02 in full', known_to_character: '@Y2 onward; not told to Kiyotaka that he lives', evidence: [COTE:Y2V03:spine21:para0222, COTE:Y2V03:spine12:para0004-para0006, COTE:Y3V02:spine11:para0003-para0008], span: {valid_from: Y2V01, valid_until: null, closed_by: null, evidence_through: Y3V02}}
  - {id: H02, event: 'Tsukishiro arranges care for Eiichirō and recruits her, advising her to hide lies in truth', occurred: before Y2V01, disclosed: Y3V02, known_to_character: '@Y2 onward', evidence: [COTE:Y3V02:spine11:para0014-para0023, COTE:Y3V02:spine11:para0042-para0047], span: {valid_from: Y2V01, valid_until: null, closed_by: null, evidence_through: Y3V02}}
  - {id: H03, event: 'Attacks Kiyotaka on the mountain, collapses, confesses, promises to help him', occurred: Y2V03, disclosed: Y2V03, known_to_character: '@Y2', evidence: [COTE:Y2V03:spine20:para0177-para0188, COTE:Y2V03:spine20:para0424, COTE:Y2V03:spine21:para0242, COTE:Y2V03:spine21:para0276], span: {valid_from: Y2V03, valid_until: null, closed_by: null, evidence_through: Y2V03}}
  - {id: H04, event: 'Tries to have Ishigami expelled and fails; another boy of her class is expelled', occurred: Y3V04, disclosed: Y3V04, known_to_character: '@Y3V04', evidence: [COTE:Y3V04:spine15:para0049-para0056, COTE:Y3V05:spine17:para0030, COTE:Y3V05:spine17:para0286], span: {valid_from: Y3V04, valid_until: null, closed_by: null, evidence_through: Y3V05}}
  - {id: H05, event: 'Enters the isolation area against orders and is caught', occurred: Y3V05, disclosed: Y3V05, known_to_character: '@Y3V05', evidence: [COTE:Y3V05:spine17:para0187-para0200, COTE:Y3V05:spine17:para0240-para0245], span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
motives:
  - {id: M01, motive: Never again to miss the collapse of someone she cares for (held from before Y2V01; disclosed Y3V02), protected_interest: 'the other person''s safety, and her own bearable conscience', basis: INFERRED, yields_to: UNKNOWN, evidence: [COTE:Y3V02:spine11:para0010, COTE:Y3V05:spine17:para0159, COTE:Y3V05:spine17:para0168], span: {valid_from: Y2V01, valid_until: null, closed_by: null, evidence_through: Y3V05}}
  - {id: M02, motive: 'Keep Kiyotaka from returning to his father and producing further victims', protected_interest: 'Kiyotaka, and people like Eiichirō', basis: SELF_REPORT, yields_to: 'nothing shown', evidence: [COTE:Y3V02:spine11:para0052-para0057, COTE:Y3V04:spine15:para0173, COTE:Y3V04:spine15:para0176], span: {valid_from: Y3V02, valid_until: null, closed_by: null, evidence_through: Y3V04}}
  - {id: M03, motive: Defeat Ayanokōji Atsuomi, protected_interest: justice for Eiichirō, basis: SELF_REPORT, yields_to: M02 (from Y3V02), evidence: [COTE:Y2V03:spine21:para0232, COTE:Y3V02:spine11:para0050, COTE:Y3V04:spine15:para0167], span: {valid_from: Y2V03, valid_until: null, closed_by: null, evidence_through: Y3V04}}
  - {id: M04, motive: 'To finish school safely and do useful work well', protected_interest: an ordinary life, basis: SELF_REPORT, yields_to: 'M01, M02', evidence: [COTE:Y3V01:spine20:para0286, COTE:Y2V02:spine13:para0081, COTE:Y3V02:spine14:para0206], span: {valid_from: Y2V02, valid_until: null, closed_by: null, evidence_through: Y3V02}}
rules:
  - id: R01
    revises: null
    trigger: A person she guards cannot be reached or confirmed safe, and delay may be irreversible
    appraisal: This is the moment before a loss; proof will come too late
    competing_priorities: [rules, her own enrolment, suspicion of a trap, reputation with her backers]
    winning_priority: direct sight of the person's safety
    response_family: [exhaust permitted enquiries, reshape the request, weigh the trap in her own mind, distract the guard with a false alarm, cross the line in person, accept the penalty]
    excludes: [sending another to take the risk, pretending she did not know the rule, blind panic without first trying permitted means]
    counterconditions: [credible confirmation from someone she trusts, being persuaded that her act harms him]
    alternatives: [alert her outside contact if evidence were firmer]
    characteristic_error: treats the possibility of trap as irrelevant to what she must do
    relationship_scope: [COTE_CHAR_AYANOKOJI_KIYOTAKA]
    mode: ACUTE_STRESS
    support_class: BOUNDED_EXTRAPOLATION
    maturity: OBSERVED
    epistemic_status: ANALYTICAL_INFERENCE
    occurrences: ['Y3V05 isolation area']
    evidence: [COTE:Y3V05:spine17:para0123-para0139, COTE:Y3V05:spine17:para0159-para0173, COTE:Y3V05:spine17:para0177-para0186, COTE:Y3V05:spine17:para0187-para0200, COTE:Y2V04:spine13:para0019-para0025]
    counterevidence: [COTE:Y2V04:spine13:para0553-para0558]
    disconfirmed_by: She calmly waits out an unverified threat to Kiyotaka with no reassurance and no restraint from him
    span: {valid_from: Y2V04, valid_until: null, closed_by: null, evidence_through: Y3V05}
    tests: []
  - id: R02
    revises: null
    trigger: The person she serves forbids or doubts a protective step, or she has found or planned something about his safety that he would question if told
    appraisal: He underrates his own danger, or would worry if told
    competing_priorities: [obedience, honesty, his safety]
    winning_priority: his safety as she judges it
    response_family: [assent outwardly, act alone, keep the finding, confess later with apology]
    excludes: [open quarrel, boasting of the disobedience]
    counterconditions: [he shares the relevant information, the act would visibly injure him]
    alternatives: [press the point politely several times]
    characteristic_error: believes that her watching goes unnoticed
    relationship_scope: [COTE_CHAR_AYANOKOJI_KIYOTAKA]
    mode: MIXED
    support_class: STRONG_GENERALIZATION
    maturity: CANDIDATE_POLICY
    epistemic_status: ANALYTICAL_INFERENCE
    occurrences: ['Y2V04 delayed report of Amasawa', 'Y2V04.5 secret position search and checks', 'Y3V02 to Y3V05 plans for him that he is not told']
    evidence: [COTE:Y2V04:spine13:para0039-para0046, COTE:Y2V04.5:spine15:para0457-para0459, COTE:Y2V04.5:spine15:para0549, COTE:Y3V04:spine15:para0153, COTE:Y3V05:spine16:para0321-para0327]
    counterevidence: [COTE:Y2V04.5:spine12:para0278]
    disconfirmed_by: She regularly reports breaches before acting on them
    span: {valid_from: Y2V04, valid_until: null, closed_by: null, evidence_through: Y3V05}
    tests: []
  - id: R03
    revises: null
    trigger: A question reaches something she must conceal
    appraisal: Lying is wrong, telling is impossible
    competing_priorities: [courtesy, secrecy, being believed]
    winning_priority: secrecy, kept as near to truth as she can
    response_family: [state that she cannot answer, apologise, give a true part, let a mistaken inference stand]
    excludes: [sustained invented life story, anger at the questioner]
    counterconditions: [the listener is one she has chosen to bring in]
    alternatives: [a flat denial of knowledge to a friend, a plausible claim of carelessness]
    characteristic_error: the precise omission is what gives her away
    relationship_scope: general
    mode: MIXED
    support_class: DEMONSTRATED
    maturity: CANDIDATE_POLICY
    epistemic_status: ANALYTICAL_INFERENCE
    occurrences: [Y2V01, Y2V08, Y3V05]
    evidence: [COTE:Y2V01:spine18:para0125-para0126, COTE:Y2V08:spine12:para0555, COTE:Y2V08:spine12:para0587, COTE:Y2V08:spine12:para0600, COTE:Y3V05:spine14:para0148, COTE:Y3V05:spine14:para0263]
    counterevidence: [COTE:Y3V02:spine19:para0193, COTE:Y2V04:spine17:para0021, COTE:Y2V01:spine15:para0385-para0433, COTE:Y2V04.5:spine15:para0495, COTE:Y2V04.5:spine15:para0519-para0521]
    disconfirmed_by: Fluent sustained fabrication under close questioning
    span: {valid_from: Y2V01, valid_until: null, closed_by: null, evidence_through: Y3V05}
    tests: []
  - id: R04
    revises: null
    trigger: Physical threat or intimidation; in milder form, companions, seniors included, who press or make light of someone in difficulty (there she only asks them to wait, politely, then more firmly with a reason)
    appraisal: Force is not an argument, and the person's difficulty matters more than the others' curiosity
    competing_priorities: [her safety, class interest]
    winning_priority: the principle, more strongly when another is threatened
    response_family: [formal protest, refusal with reasons, stepping between, readiness to fight back]
    excludes: [pleading, insult, submission through fear]
    counterconditions: [she has privately accepted the violent plan for a larger aim]
    alternatives: [use a secret as leverage to stop it]
    characteristic_error: intervenes late, after having helped the plan along
    relationship_scope: general
    mode: ACUTE_STRESS
    support_class: DEMONSTRATED
    maturity: CANDIDATE_POLICY
    epistemic_status: ANALYTICAL_INFERENCE
    occurrences: ['Y2V01 corridor', 'Y2V01 night', 'Y2V02 Amasawa', 'Y2V04.5 Ryūen', COTE:Y2V03:spine15:para0363 to COTE:Y2V03:spine15:para0364, COTE:Y2V03:spine15:para0376 to COTE:Y2V03:spine15:para0381]
    evidence: [COTE:Y2V01:spine13:para0400-para0413, COTE:Y2V01:spine16:para0531-para0541, COTE:Y2V04.5:spine15:para0423, COTE:Y2V04.5:spine15:para0452]
    counterevidence: [COTE:Y2V01:spine18:para0114-para0117, COTE:Y2V04.5:spine15:para0521-para0526]
    disconfirmed_by: She yields a principle because she is personally afraid
    span: {valid_from: Y2V01, valid_until: null, closed_by: null, evidence_through: Y2V04.5}
    tests: []
  - id: R05
    revises: null
    trigger: She needs an ally for the hidden contest
    appraisal: People join when they know and have a stake
    competing_priorities: [secrecy, speed, the other's freedom to refuse]
    winning_priority: recruitment
    response_family: [separate the person from company, show precise private knowledge, state her purpose, offer protection or time to decide, 'attach conditions: help for Amasawa if she joins, the secret film deleted only after she is heard']
    excludes: [demanding immediate trust, crude insult or flattery]
    counterconditions: [clear refusal, interruption by an exam or a third party]
    alternatives: [disclose something against herself to prove good faith]
    characteristic_error: 'uses pressure in the name of protection and calls it information; Shiraishi names it a threat, and Horikita agrees to listen while the deletion of the film is held back'
    relationship_scope: general
    mode: STRATEGIC_DOMINANT
    support_class: DEMONSTRATED
    maturity: CANDIDATE_POLICY
    epistemic_status: ANALYTICAL_INFERENCE
    occurrences: ['Y3V02 Shiraishi', 'Y3V04 Amasawa', 'Y3V05 Utomiya and Kuze', 'Y3V05 Horikita']
    evidence: [COTE:Y3V02:spine18:para0261-para0288, COTE:Y3V04:spine15:para0197-para0236, COTE:Y3V05:spine14:para0237-para0267, COTE:Y3V05:spine14:para0313, COTE:Y3V05:spine16:para0275-para0334, COTE:Y3V05:spine16:para0426]
    counterevidence: [COTE:Y3V05:spine16:para0387]
    disconfirmed_by: She asks for help while hiding that she has investigated the person
    span: {valid_from: Y3V02, valid_until: null, closed_by: null, evidence_through: Y3V05}
    tests: []
  - id: R06
    revises: null
    trigger: An unexplained harm or pressure near someone she protects
    appraisal: There is one hidden agent and she must find him
    competing_priorities: [accuracy, prevention]
    winning_priority: prevention
    response_family: [fix on a culprit, 'gather evidence alone, once by threatening a witness with other boys'' violence', warn repeatedly, try to remove the culprit]
    excludes: [indifference, waiting for the authorities]
    counterconditions: [correction from Kiyotaka, contrary physical evidence]
    alternatives: [turn the suspect into an ally]
    characteristic_error: assigns too much to the suspect already in view
    relationship_scope: general
    mode: STRATEGIC_DOMINANT
    support_class: STRONG_GENERALIZATION
    maturity: CANDIDATE_POLICY
    epistemic_status: ANALYTICAL_INFERENCE
    occurrences: ['Y2V04 Amasawa', 'Y3V04 and Y3V05 Ishigami']
    evidence: [COTE:Y2V04:spine13:para0208-para0230, COTE:Y2V04.5:spine15:para0498, COTE:Y2V04.5:spine15:para0519-para0543, COTE:Y3V04:spine15:para0065-para0073, COTE:Y3V05:spine16:para0433]
    counterevidence: [COTE:Y2V04.5:spine15:para0543-para0552, COTE:Y3V05:spine17:para0284-para0287]
    disconfirmed_by: She holds several suspects open for long without acting
    span: {valid_from: Y2V04, valid_until: null, closed_by: null, evidence_through: Y3V05}
    tests: []
  - id: R07
    revises: null
    trigger: She recognises that she has wronged someone
    appraisal: Wrong must be stated and paid for
    competing_priorities: [the task still unfinished, shame]
    winning_priority: acknowledgement, though the useful result may be kept first
    response_family: [plain admission, deep apology, offer of reparation]
    excludes: [blaming orders alone, minimising]
    counterconditions: [admission would expose the hidden contest]
    alternatives: [postponed amends with a stated condition]
    characteristic_error: apology arrives after the act has done its work
    relationship_scope: general
    mode: ORDINARY_DOMINANT
    support_class: DEMONSTRATED
    maturity: CANDIDATE_POLICY
    epistemic_status: ANALYTICAL_INFERENCE
    occurrences: ['Y2V02 blue sky', 'Y2V03 confession', 'Y3V05 recording']
    evidence: [COTE:Y2V02:spine13:para0029-para0032, COTE:Y2V03:spine21:para0242-para0257, COTE:Y3V05:spine16:para0308, COTE:Y3V05:spine16:para0426-para0428, COTE:Y3V05:spine17:para0242-para0243]
    counterevidence: [COTE:Y2V01:spine18:para0114-para0115, COTE:Y3V04:spine15:para0057]
    disconfirmed_by: She denies a proven wrong
    span: {valid_from: Y2V02, valid_until: null, closed_by: null, evidence_through: Y3V05}
    tests: []
knowledge:
  - {id: K01, proposition: Eiichirō is alive but unconscious, state: knows, route: presence at the bedside (disclosed to the reader in Y3V02), from: before Y2V01, false_belief: false, evidence: [COTE:Y3V02:spine11:para0003-para0008], span: {valid_from: Y2V01, valid_until: null, closed_by: null, evidence_through: Y3V02}}
  - {id: K02, proposition: 'Kiyotaka comes from the White Room, and his father persecuted the Matsuo family', state: knows, route: told by Tsukishiro and lived consequences (disclosed to the reader in Y2V03), from: before Y2V01, false_belief: false, evidence: [COTE:Y2V03:spine20:para0181, COTE:Y2V03:spine21:para0230], span: {valid_from: Y2V01, valid_until: null, closed_by: null, evidence_through: Y2V03}}
  - {id: K03, proposition: 'In Y2V03 she did not know who the White Room pupils were, and said she knew little of the place', state: 'professed ignorance; no contrary evidence for that date', route: own statement, from: Y2V03, false_belief: UNKNOWN, evidence: [COTE:Y2V03:spine21:para0237, COTE:Y2V04.5:spine15:para0548], span: {valid_from: Y2V03, valid_until: Y2V04.5, closed_by: "Y3V04: COTE:Y3V04:spine15:para0105", evidence_through: Y3V04}}
  - {id: K04, proposition: 'Ishigami is attached to Atsuomi and set to watch Kiyotaka', state: 'holds a file saying so', route: outside contact, from: Y3V04 at latest, false_belief: UNKNOWN, evidence: [COTE:Y3V04:spine15:para0123-para0131], span: {valid_from: Y3V04, valid_until: null, closed_by: null, evidence_through: Y3V04}}
  - {id: K05, proposition: Ishigami does not know about her, state: believed, route: assumption, from: Y3V04, false_belief: true, evidence: [COTE:Y3V04:spine15:para0137, COTE:Y3V05:spine17:para0027-para0030], span: {valid_from: Y3V04, valid_until: Y3V05, closed_by: "Y3V05: COTE:Y3V05:spine17:para0027", evidence_through: Y3V05}}
  - {id: K06, proposition: 'Kiyotaka considers her usable even if disposable, and in Y2V12 had Amasawa look into her', state: does not know, route: none, from: Y2V03, false_belief: false, evidence: [COTE:Y2V03:spine21:para0279-para0280, COTE:Y2V12:spine13:para0335], span: {valid_from: Y2V03, valid_until: null, closed_by: null, evidence_through: Y2V12}}
relationships:
  - {id: D01, toward: COTE_CHAR_AYANOKOJI_KIYOTAKA, trust: 'full in his ability; from Y3V02 little in his choice of future', leverage_and_dependence: 'She owes him pardon and, in Y3V05, probably her enrolment; he holds her second phone', disclosure: 'partial; does not tell him her plan (from Y3V02) or that Eiichirō lives (disclosed Y3V02)', refusal_capacity: 'can argue; disobeys silently more often than openly', modifies: [R01, R02], evidence: [COTE:Y2V03:spine21:para0270-para0276, COTE:Y3V04:spine15:para0153, COTE:Y3V05:spine17:para0225-para0234], span: {valid_from: Y2V03, valid_until: null, closed_by: null, evidence_through: Y3V05}}
  - {id: D02, toward: COTE_CHAR_TSUKISHIRO, trust: 'guarded, functional', leverage_and_dependence: 'Eiichirō''s place in care came through him (disclosed Y3V02); he supplies information and phone (disclosed Y3V01)', disclosure: reports, refusal_capacity: 'speaks as near equal in Year 3; limits UNKNOWN', modifies: [R05], evidence: [COTE:Y3V02:spine11:para0014-para0016, COTE:Y3V01:spine20:para0310-para0314], span: {valid_from: Y2V01, valid_until: null, closed_by: null, evidence_through: Y3V02}}
  - {id: D03, toward: COTE_CHAR_AYANOKOJI_ATSUOMI, trust: none, leverage_and_dependence: no direct contact, disclosure: none, refusal_capacity: 'not applicable', modifies: [R05], evidence: [COTE:Y2V03:spine21:para0232, COTE:Y3V02:spine11:para0050, COTE:Y3V04:spine15:para0167, COTE:Y3V04:spine15:para0176], span: {valid_from: Y2V03, valid_until: null, closed_by: null, evidence_through: Y3V04}}
  - {id: D04, toward: COTE_CHAR_AMASAWA_ICHIKA, trust: 'asserted; reassured more than felt', leverage_and_dependence: 'holds a file about Amasawa''s father; needs her as reserve', disclosure: large but selective, refusal_capacity: 'speaks as an equal', modifies: [R05], evidence: [COTE:Y3V04:spine15:para0197-para0236, COTE:Y3V05:spine16:para0217, COTE:Y3V05:spine16:para0425], span: {valid_from: Y3V04, valid_until: null, closed_by: null, evidence_through: Y3V05}}
  - {id: D05, toward: COTE_CHAR_HORIKITA_SUZUNE, trust: high personal regard, leverage_and_dependence: 'subordinate in council; has had her family examined (Y3V05)', disclosure: 'denied knowledge in Y3V02; in Y3V05 promises everything at the summer holiday', refusal_capacity: 'accepts delay', modifies: [R03, R05], evidence: [COTE:Y3V02:spine14:para0369-para0379, COTE:Y3V02:spine19:para0193, COTE:Y3V05:spine16:para0327, COTE:Y3V05:spine16:para0394-para0396], span: {valid_from: Y2V09, valid_until: null, closed_by: null, evidence_through: Y3V05}}
  - {id: D06, toward: COTE_CHAR_HOSEN_KAZUOMI, trust: 'practical; no fear', leverage_and_dependence: 'he leaves class standing to her', disclosure: withholds her errand, refusal_capacity: high, modifies: [R04], evidence: [COTE:Y2V01:spine13:para0413, COTE:Y3V01:spine15:para0183, COTE:Y2V09.5:spine13:para0594-para0614], span: {valid_from: Y2V01, valid_until: null, closed_by: null, evidence_through: Y3V01}}
  - {id: D07, toward: COTE_CHAR_ISHIGAMI_KYO, trust: none, leverage_and_dependence: 'he predicts her attachment correctly', disclosure: 'tries to give nothing away', refusal_capacity: 'withdraws from talk, not from the worry it plants', modifies: [R01, R06], evidence: [COTE:Y3V05:spine17:para0012-para0027, COTE:Y3V05:spine17:para0056-para0058, COTE:Y3V05:spine17:para0113-para0115], span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
  - {id: D08, toward: COTE_CHAR_SHIRAISHI_ASUKA, trust: 'none asked after refusal', leverage_and_dependence: 'Shiraishi knows her exposure and has quieted witnesses', disclosure: 'asked for help to have Kiyotaka expelled early', refusal_capacity: 'both sides decline civilly', modifies: [R05], evidence: [COTE:Y3V02:spine18:para0255-para0290], span: {valid_from: Y3V02, valid_until: null, closed_by: null, evidence_through: Y3V02}}
ordinary_life:
  - {id: P01, item: 'milk, with food or iced', category: REPEATED_VOLUNTARY_CHOICE, audience_and_constraint: 'alone, or at a clandestine meeting', occurrences: 2, evidence: [COTE:Y2V04.5:spine13:para0027-para0037, COTE:Y3V02:spine18:para0274], span: {valid_from: Y2V04.5, valid_until: null, closed_by: null, evidence_through: Y3V02}}
  - {id: P02, item: 'saving money, dislike of wasted food', category: EXPLICIT_PREFERENCE, audience_and_constraint: said to Amasawa, occurrences: 1, evidence: [COTE:Y3V04:spine15:para0013, COTE:Y3V04:spine15:para0015], span: {valid_from: Y3V04, valid_until: null, closed_by: null, evidence_through: Y3V04}}
  - {id: P03, item: 'council work and new contacts', category: REPEATED_VOLUNTARY_CHOICE, audience_and_constraint: 'willing; also useful to her errand', occurrences: 3, evidence: [COTE:Y2V09:spine13:para0467-para0471, COTE:Y2V09:spine17:para0074-para0077, COTE:Y3V02:spine14:para0369], span: {valid_from: Y2V09, valid_until: null, closed_by: null, evidence_through: Y3V02}}
  - {id: P04, item: bold swimwear, category: ACCOMMODATION, audience_and_constraint: 'copied from television in Y2V03; a classmate''s suggestion in Y3V04', occurrences: 2, evidence: [COTE:Y2V03:spine16:para0157-para0165, COTE:Y3V04:spine15:para0034], span: {valid_from: Y2V03, valid_until: null, closed_by: null, evidence_through: Y3V04}}
  - {id: P05, item: anime and similar entertainment, category: UNKNOWN, audience_and_constraint: 'has seen almost none; no dislike stated', occurrences: 1, evidence: [COTE:Y2V03:spine15:para0184-para0208], span: {valid_from: Y2V03, valid_until: null, closed_by: null, evidence_through: Y2V03}}
written_speech:
  - {id: V01, recipient_or_mode: general outward speech, self_reference: 私, address: '〜先輩, 〜くん, 〜さん', register: 'です・ます, full sentences, conditionals and apologies', under_stress: 'unfinished sentences with それは......; otherwise more formal, not less', would_be_wrong: [slang, sarcasm, 'dropped honorifics, except for Atsuomi, who is 綾小路篤臣 or あの男', boasting], voice_coverage: A, voice_permission: VOICE_REALIZATION_BOUNDED, voice_note: "may imitate briefly", evidence: [COTE:Y2V01:spine13:para0404-para0413, COTE:Y2V08:spine12:para0587, COTE:Y3V05:spine14:para0148, COTE:Y3V05:spine14:para0263], span: {valid_from: Y2V01, valid_until: null, closed_by: null, evidence_through: Y3V05}}
  - {id: V02, recipient_or_mode: borrowed stance on the mountain, self_reference: ボク, address: あなた / 綾小路先輩, register: 'plain forms mixed with polite ones, shouted', under_stress: insists on being Matsuo, would_be_wrong: ['use after Y2V03', 'treating it as a second person inside her'], voice_coverage: A, voice_permission: VOICE_REALIZATION_BOUNDED, voice_note: "only for that scene", evidence: [COTE:Y2V03:spine20:para0290, COTE:Y2V03:spine20:para0367-para0390], span: {valid_from: Y2V03, valid_until: Y2V03, closed_by: "Y2V03: COTE:Y2V03:spine20:para0424", evidence_through: Y2V03}}
  - {id: V03, recipient_or_mode: private monologue, self_reference: 私, address: 栄一郎くん, register: 'mixture of ます and plain statement; short lines', under_stress: repetition and self-correction, would_be_wrong: [cool detachment], voice_coverage: A_B, voice_permission: VOICE_REGISTER_ONLY, voice_note: "structure only", evidence: [COTE:Y2V03:spine12:para0002-para0020, COTE:Y3V02:spine11:para0010, COTE:Y3V02:spine11:para0049-para0058], span: {valid_from: Y2V03, valid_until: null, closed_by: null, evidence_through: Y3V02}}
  - {id: V04, recipient_or_mode: council in authority; Tsukishiro by phone, self_reference: 私, address: 月城さん, register: 'formal, clipped, cold; rules stated as conditions', under_stress: stable, would_be_wrong: [warm chatter], voice_coverage: A_B, voice_permission: VOICE_REALIZATION_BOUNDED, voice_note: "may imitate briefly", evidence: [COTE:Y3V02:spine14:para0244-para0251, COTE:Y3V01:spine20:para0310-para0312], span: {valid_from: Y3V01, valid_until: null, closed_by: null, evidence_through: Y3V02}}
abilities:
  - {id: A01, capacity: 'fighting and athletic skill', demonstrated: 'stops Amasawa''s hand; rated with Horikita or Ibuki', limits: 'far below Kiyotaka and White Room pupils', willingness: 'reluctant to strike first; needed a role to do so', evidence: [COTE:Y2V02:spine14:para0217-para0262, COTE:Y2V03:spine21:para0200-para0201], span: {valid_from: Y2V02, valid_until: null, closed_by: null, evidence_through: Y2V03}}
  - {id: A02, capacity: 'memory, observation, careful procedure', demonstrated: 'reconstructs scores; runs a hearing', limits: 'misses a skilled follower; assigns blame too soon', willingness: high, evidence: [COTE:Y2V04:spine13:para0400-para0404, COTE:Y3V02:spine14:para0223-para0272, COTE:Y3V05:spine16:para0213], span: {valid_from: Y2V04, valid_until: null, closed_by: null, evidence_through: Y3V05}}
  - {id: A03, capacity: 'concealment', demonstrated: 'months of undisclosed contact with Tsukishiro (disclosed Y3V01)', limits: 'overheard once (Y3V01); exposed by exact questions', willingness: 'omits readily, invents reluctantly', evidence: [COTE:Y2V01:spine18:para0125, COTE:Y3V01:spine20:para0310-para0318, COTE:Y3V02:spine18:para0255-para0256, COTE:Y2V08:spine12:para0587], span: {valid_from: Y2V01, valid_until: null, closed_by: null, evidence_through: Y3V02}}
stress:
  - {load: 'grief and moral conflict on the mountain', observed_change: 'takes on ボク, attacks past exhaustion, collapses, hides her face', recovery: 'within hours, by means of a new duty', singular: true, evidence: [COTE:Y2V03:spine20:para0290, COTE:Y2V03:spine20:para0378-para0424, COTE:Y2V03:spine21:para0248-para0276], span: {valid_from: Y2V03, valid_until: Y2V03, closed_by: null, evidence_through: Y2V03}}
  - {load: 'suspicion that Kiyotaka is being taken away', observed_change: 'faster pace, orderly reasoning, then a deliberate breach', recovery: 'relief on seeing him; composure before teachers; later analysis', singular: true, evidence: [COTE:Y3V05:spine17:para0118, COTE:Y3V05:spine17:para0155-para0173, COTE:Y3V05:spine17:para0206-para0208, COTE:Y3V05:spine17:para0242, COTE:Y3V05:spine17:para0284-para0287], span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
negative_constraints:
  - {id: N01, unlikely: 'frame an innocent man for sexual assault to win', basis: ATTRIBUTED_BY_OTHER, scope: 'Kiyotaka''s prediction on the mountain; she gives no answer. Not a general bar on false accusation: she kept watch for Hōsen''s staged stabbing in Y2V01', evidence: [COTE:Y2V03:spine20:para0420-para0422], span: {valid_from: Y2V03, valid_until: null, closed_by: null, evidence_through: Y2V03}}
  - {id: N02, unlikely: 'submit because of physical fear', basis: REPEATED_CHOICE_AGAINST, scope: general, evidence: [COTE:Y2V01:spine14:para0117, COTE:Y2V01:spine13:para0413, COTE:Y2V04.5:spine15:para0423], span: {valid_from: Y2V01, valid_until: null, closed_by: null, evidence_through: Y2V04.5}}
  - {id: N03, unlikely: 'willingly return Kiyotaka to his father', basis: AVERSION, scope: '@Y3V02 onward; reverse of her Y2V03 aim', evidence: [COTE:Y3V04:spine15:para0176-para0179], span: {valid_from: Y3V02, valid_until: null, closed_by: null, evidence_through: Y3V04}}
  - {id: N04, unlikely: 'deny a breach she was seen to commit', basis: REPEATED_CHOICE_AGAINST, scope: general, evidence: [COTE:Y2V01:spine18:para0114-para0117, COTE:Y3V05:spine16:para0308, COTE:Y3V05:spine17:para0242-para0243], span: {valid_from: Y2V01, valid_until: null, closed_by: null, evidence_through: Y3V05}}
counterexamples:
  - {id: X01, against: R01, conduct: 'Agrees to hold back when told that rashness would harm Kiyotaka', resolution: 'Her restraint also serves his safety; it does not last (Y2V04.5)', evidence: [COTE:Y2V04:spine13:para0553-para0558], span: {valid_from: Y2V04, valid_until: Y2V04.5, closed_by: null, evidence_through: Y2V04.5}}
  - {id: X02, against: R04, conduct: 'Helps Hōsen''s violent scheme and in Y2V04.5 uses his name as a threat', resolution: 'Class interest or protection can license violence at one remove', evidence: [COTE:Y2V01:spine18:para0131, COTE:Y2V04.5:spine15:para0521-para0526], span: {valid_from: Y2V01, valid_until: null, closed_by: null, evidence_through: Y2V04.5}}
  - {id: X03, against: R03, conduct: 'Tells Horikita she knows nothing of Kiyotaka''s past', resolution: 'A flat lie is possible, here to a trusting friend; reported by Horikita', evidence: [COTE:Y3V02:spine19:para0193], span: {valid_from: Y3V02, valid_until: null, closed_by: null, evidence_through: Y3V02}}
scenario_permissions:
  - {domain: canonical encounter with known people, permission: PORTABLE_BOUNDED, voice_permission: VOICE_REALIZATION_BOUNDED, voice_note: "short original lines in her register", reason: Long and varied evidence with interior access, span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
  - {domain: ordinary social life, permission: PORTABLE_BOUNDED, voice_permission: VOICE_REALIZATION_BOUNDED, voice_note: "short original lines", reason: 'Many small scenes; leisure when unburdened remains unknown', span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
  - {domain: high-stakes strategy, permission: PORTABLE_BOUNDED, voice_permission: VOICE_PARAPHRASE_ONLY, voice_note: "summary or short lines", reason: 'R01 to R06; state what she knows and which backers are unnamed', span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
  - {domain: consequences of the Y3V05 breach, permission: STRUCTURAL_ONLY, voice_permission: VOICE_ABSTAIN, reason: Punishment and next steps are not given, span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
  - {domain: intimate or romantic, permission: ABSTAIN_CHARACTER_SPECIFIC, voice_permission: VOICE_ABSTAIN, reason: 'A minor; only past devotion to Eiichirō is indicated and no romantic aim toward Kiyotaka is shown', span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
  - {domain: transfer to another setting, permission: CONTEXT_ANCHORED, voice_permission: VOICE_PARAPHRASE_ONLY, voice_note: "summary", reason: 'Needs an analogue of a missed collapse, an indebted allegiance and a person who refuses protection', span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
abstention:
  - {question: What are her 'camp' and Shirogane, missing_evidence: names and purpose of the principals, gate: null, would_resolve: Her promised disclosure to Horikita or Amasawa, span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
  - {question: Is her information about Amasawa's father accurate, missing_evidence: independent confirmation, gate: null, would_resolve: Any contact from the father or his company, span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
  - {question: 'Did she want Kiyotaka expelled in Y3V02, or say so to move Shiraishi', missing_evidence: interior access to that talk, gate: null, would_resolve: A later account by Nanase, span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
  - {question: 'How far was the ボク stance coached and how far needed', missing_evidence: her own view of Tsukishiro's advice, gate: null, would_resolve: Retrospective narration, span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
  - {question: Does she care for Kiyotaka romantically, missing_evidence: any statement or act that shows it, gate: null, would_resolve: Direct depiction, span: {valid_from: Y3V05, valid_until: null, closed_by: null, evidence_through: Y3V05}}
```

## Reading notes

R01 has its clearest instance in Y3V05, where the narrator follows her reasons step by step. That scene must not be simplified into "she was fooled": she names the possibility of a trap to herself. R02 and R05 describe care that repeats control. A user of this model should keep both halves, because removing the control makes her a loyal junior and removing the care makes her a plotter. Kiyotaka's judgement that she is clumsy, honest and manageable is his; the third-person passages support the honesty and complicate the rest.
