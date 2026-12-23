---
title: Hazama Mio reconstruction model, through V4
artifact_id: SYNTH_MIO_THROUGH_V4
artifact_type: character_reconstruction_model
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
canonical_home: governance/analytical-methods/UNIFIED_CHARACTER_RECONSTRUCTION_MODEL_EXAMPLE_MIO.md
ucrm_schema_version: "ucrm/1.0"
ucrm_conformance: NATIVE
ucrm_conformance_checked_by: MANUAL
---

# Hazama Mio through volume 4

This model covers Hazama Mio in the invented novel *The Lantern Post* from volume 1 through volume 4. Mio, Ren and Oda are fictional examples. The [scenario walkthrough](UNIFIED_CHARACTER_RECONSTRUCTION_MODEL_EXAMPLES.md) shows what a reader can receive at earlier cutoffs.

## Character profile

<a id="profile-a"></a>

When the light flickers, Mio feels responsible. On the pier and at her market stall, she goes to inspect the lamp alone.

<a id="profile-b"></a>

When Ren finds Mio at the ladder, she tells him what is wrong with the wick and asks him to hold the ladder. Earlier, when Oda asked about the lamp, she assured him it was fine before she had looked.

<a id="profile-c"></a>

As a child, Mio warned the adults that the lamp was out. Nobody came. That memory may help explain why she later checks the lamp herself.

<a id="profile-d"></a>

On a foggy evening Mio rings for help before inspecting the lamp. One evening leaves open whether she would do the same in clear weather.

### Central tensions

<a id="tension-a"></a>

Mio feels responsible for the lamp, yet she reassures Oda before she checks it.

## Reconstruction records

### Identity, scope and coverage

```yaml ucrm
schema_version: "ucrm/1.0"
identity:
  model_id: SYNTH_MIO_THROUGH_V4
  subject_id: null
  display_name: Hazama Mio
  continuity: synthetic-novel
  state: Hazama Mio@V4
  model_version: "1.2"
  basis_commit: null
  medium_extensions: [prose]
source_boundary:
  admitted: [V1, V2, V3, V4]
  excluded:
    - {what: "Stage adaptation", why: "Separate continuity"}
  temporal: {from: V1, through: V4}
  witness_register: {absent: NOT_APPLICABLE, note: "Synthetic work"}
declarations:
  orders:
    disclosure: {basis: "Volume order, with V3 divided by chapter", positions: [V1, V2, V3-1, V3-2, V3-3, V4]}
    story: {basis: "The same with one childhood scene", positions: [P0, V1, V2, V3-1, V3-2, V3-3, V4]}
  persons:
    - {ref: PERSON-ren, name: "Tachibana Ren", subject_id: null}
    - {ref: PERSON-oda, name: "Oda (the harbor master)", subject_id: null}
  domains:
    - {ref: lamp-duty, meaning: "Keeping the landing lamp lit"}
    - {ref: friendship, meaning: "Time with people she likes"}
    - {ref: market, meaning: "Her stall and everyday purchases"}
evidence_basis:
  lanes_of_evidence: [TEXT]
  lanes_inspected: [TEXT]
  analyst_exposure: {read_through: V4, note: "The author knew the whole work before writing"}
  ordinary_life_sample: Two market scenes, V1 and V2
  source_language: Synthetic English
  evidence_home: "#evidence-navigation"
  claim_home: {absent: NOT_APPLICABLE, note: "Synthetic work"}
  validation_home: "UNIFIED_CHARACTER_RECONSTRUCTION_MODEL_EXAMPLES.md#5-validation-records"
coverage:
  personal_history: {state: PARTIAL, note: "One childhood scene"}
  knowledge_and_beliefs: {state: PARTIAL, note: "Only the belief about Ren"}
  stable_dispositions: {state: UNKNOWN, note: "Recurrence across states was not assessed"}
  motives_and_values: {state: PARTIAL, note: "One occasion shows which motive wins"}
  appraisal_mechanisms: {state: COVERED}
  decision_rules: {state: PARTIAL, note: "Lamp duty only"}
  directed_relationships: {state: PARTIAL, note: "Ren only. Conduct toward Oda is in RULE-02"}
  ordinary_life_preferences: {state: PARTIAL, note: "One preference"}
  abilities_and_willingness: {state: PARTIAL, note: "Trimming the lamp wick"}
  stress_responses: {state: PARTIAL, note: "One injury"}
  communication_profiles: {state: PARTIAL, note: "Written speech to two people"}
executive_profile:
  - key: a
    records: [APPR-01, RULE-01]
    evidence: [EV-01, EV-03, EV-04]
  - key: b
    records: [RULE-02, REL-01]
    evidence: [EV-02, EV-05]
  - key: c
    records: [HIST-01]
    evidence: [EV-06]
  - key: d
    records: [CTR-01, ABST-01]
    evidence: [EV-11]
central_tensions:
  - key: a
    records: [MOT-01, RULE-02]
    evidence: [EV-02, EV-04]
```

### Developmental states and transitions

<a id="STATE-01"></a>
#### STATE-01: Keeping it to herself

```yaml ucrm
developmental_states:
  - id: STATE-01
    title: Keeping it to herself
    status: ANALYTICAL_INFERENCE
    summary: She keeps doubts about the lamp to herself until she has looked.
    span: {valid_from: V1, valid_until: V4, closed_by: [EV-09, EV-10]}
    evidence: [EV-01, EV-02, EV-03]
    wording_needs: [EV-01, EV-02]
```

<a id="STATE-02"></a>
#### STATE-02: After Oda's account

Oda’s account changes what Mio knows. The model records her actions that evening and leaves the question of a lasting habit open.

```yaml ucrm
developmental_states:
  - id: STATE-02
    rev: "2"
    title: After Oda's account
    status: DIRECT_OBSERVATION
    summary: She knows that Ren did not report her, and has asked him for help in words.
    span: {valid_from: V4, valid_until: null}
    evidence: [EV-09, EV-10]
    changes:
      - key: a
        text: She learns that her reason for avoiding Ren was mistaken.
        cause: KNOWLEDGE
        evidence: [EV-09]
      - key: b
        text: Whether she now expects a warning to be answered is not settled by one bell.
        cause: UNRESOLVED
        status: UNRESOLVED
        evidence: [EV-11]
    revises: {record: STATE-01, kind: SUCCESSOR_STATE, evidence: [EV-09]}
```

<a id="HIST-01"></a>
#### HIST-01: A childhood evening at the landing

Mio remembers the warning in V3. The reader first encounters the childhood scene there.

```yaml ucrm
personal_history:
  - id: HIST-01
    rev: "2"
    title: A childhood evening at the landing
    status: SOURCE_ATTRIBUTED
    event: As a child she told the adults that the lamp was out. No one came, and a boat struck the pier.
    meaning_to_character: {text: "The unanswered warning may help explain why Mio later checks the lamp herself.", status: HYPOTHESIS, evidence: [EV-06]}
    span: {valid_from: P0, valid_until: null}
    evidence: [EV-06]
```

<a id="KNOW-01"></a>
#### KNOW-01: Who told Oda

Mio forms this belief in V3, chapter 2. Oda gives his account in V4.

```yaml ucrm
knowledge_and_beliefs:
  - id: KNOW-01
    rev: "2"
    title: Who told Oda
    status: DIRECT_OBSERVATION
    proposition: Ren told Oda that she had left the lamp unwatched.
    stance: BELIEVES
    story_truth: "FALSE"
    accessibility: ACCESSIBLE
    acquired_by: Her own guess, after Oda mentioned the lamp
    reader_learns: [EV-09]
    withheld_from: [PERSON-ren]
    span: {valid_from: V3-2, valid_until: V4, closed_by: [EV-09]}
    evidence: [EV-07]
```

### Cognitive and motivational architecture

```yaml ucrm
motives_and_values:
  - id: MOT-01
    rev: "2"
    status: ANALYTICAL_INFERENCE
    statement: {text: "Mio feels responsible for keeping the lamp lit.", status: ANALYTICAL_INFERENCE, evidence: [EV-03, EV-04]}
    yields_to:
      - {record: MOT-03, when: {text: "There is fog, and someone is out on the river.", status: ANALYTICAL_INFERENCE, evidence: [EV-11]}}
    span: {valid_from: V2, valid_until: null}
    evidence: [EV-03, EV-04]
  - id: MOT-02
    rev: "2"
    status: HYPOTHESIS
    statement: {text: "She wants Oda to think her reliable.", status: HYPOTHESIS, evidence: [EV-02]}
    span: {valid_from: V1, valid_until: null}
    evidence: [EV-02]
  - id: MOT-03
    status: HYPOTHESIS
    statement: {text: "She wants nobody on the river to be hurt.", status: HYPOTHESIS, evidence: [EV-06, EV-11], wording_needs: [EV-11]}
    span: {valid_from: V4, valid_until: null}
    evidence: [EV-06, EV-11]
    wording_needs: [EV-11]
appraisal_mechanisms:
  - id: APPR-01
    status: ANALYTICAL_INFERENCE
    notices: A change in the light, even while she is busy with something else.
    reads_as: {text: "Something she has failed to do.", status: SOURCE_ATTRIBUTED, evidence: [EV-04]}
    span: {valid_from: V2, valid_until: null}
    evidence: [EV-03, EV-04]
```

### Decision mechanisms

<a id="RULE-01"></a>
#### RULE-01: Checks alone before telling anyone

On the pier in V1 and at the market in V2, Mio goes to inspect the light before reporting a fault. When Ren finds her at the ladder, she tells him what is wrong. The V3 repair shows how long she keeps working alone. In V4 she rings for help first. Both the fog and Oda’s recent account might explain the change in that sequence. See [Mio’s conduct toward Ren](#REL-01) and [the evening in fog](#CTR-01).

```yaml ucrm
decision_rules:
  - id: RULE-01
    rev: "2"
    title: Checks alone before telling anyone
    status: ANALYTICAL_INFERENCE
    summary: {text: "When she suspects a fault in the lamp, she goes to look by herself before she tells anyone.", evidence: [EV-01, EV-03], wording_needs: [EV-01]}
    wording_needs: [EV-01]
    applicability: {states: [STATE-01], domains: [lamp-duty], toward: [GENERAL], setting: "At or near the landing"}
    trigger:
      perceives: The light changes, or she thinks it may have.
      requires_knowledge: []
    appraisal: {text: "If the lamp fails, it is her doing.", status: SOURCE_ATTRIBUTED, evidence: [EV-04], records: [APPR-01]}
    priorities: {favors: [MOT-01], over: [], when: {absent: UNKNOWN, note: "Whether MOT-02 also drives this is not shown"}}
    response:
      likely:
        - {key: a, text: "She walks out and inspects the lamp herself.", evidence: [EV-01, EV-03], wording_needs: [EV-01]}
      also_plausible:
        - {key: b, text: "She leaves what she is doing without giving a reason.", evidence: [EV-03]}
      unlikely:
        - {key: c, text: "She first reports a possible fault to Oda.", evidence: [EV-01, EV-02]}
    counterconditions:
      - {key: d, text: "In thick fog, with someone on the water, she rang for help first.", status: DIRECT_OBSERVATION, evidence: [EV-11]}
    characteristic_errors:
      - {key: e, text: "Once she worked on alone until she was hurt.", status: DIRECT_OBSERVATION, evidence: [EV-08]}
    rivals:
      - key: f
        explanation: She is simply following an apprentice's routine.
        predicts_differently: She would report as soon as she had looked, whatever she found.
        would_decide: A fault she cannot mend, with Oda close by.
        evidence: [EV-01]
    disconfirmed_by:
      - She suspects a fault and tells someone before looking.
    maturity: CANDIDATE_POLICY
    support:
      - {distance: D1, confidence: HIGH, part: "Going to look herself"}
      - {distance: D1, confidence: MODERATE, part: "Telling no one first"}
      - {distance: D2, confidence: LOW, note: "Duties other than the lamp are not shown"}
    span: {valid_from: V1, valid_until: null}
    evidence: [EV-01, EV-03, EV-08, EV-14]
    counterevidence: [EV-11]
```

<a id="RULE-02"></a>
#### RULE-02: Reassures Oda before she knows

This observation covers one exchange with Oda.

```yaml ucrm
decision_rules:
  - id: RULE-02
    rev: "3"
    title: Reassures Oda before she knows
    status: ANALYTICAL_INFERENCE
    summary: Asked by Oda about a lamp she has not checked, she says that it is fine.
    applicability: {states: [STATE-01], domains: [lamp-duty], toward: [PERSON-oda], setting: "Asked directly"}
    trigger: {perceives: "Oda asks about the lamp and she does not know the answer.", requires_knowledge: []}
    response:
      likely: [{key: a, text: "She says the lamp is fine, then goes to look.", evidence: [EV-01, EV-02]}]
    rivals:
      - key: b
        explanation: She thinks that it is fine and is only being brief.
        predicts_differently: She would not go to look straight afterward.
        would_decide: A thought given at the moment she answers.
        evidence: [EV-02]
        against: [EV-01]
    disconfirmed_by:
      - She tells Oda that she has not looked yet.
    maturity: OBSERVED
    support: [{distance: D1, confidence: LOW, part: "The whole response"}]
    span: {valid_from: V1, valid_until: null}
    evidence: [EV-01, EV-02]
```

```yaml ucrm
rule_interactions:
  - id: INT-01
    status: UNRESOLVED
    rules: [RULE-01, RULE-02]
    when: Ren and Oda are both present and ask about the lamp.
    outcome: UNRESOLVED
    note: {text: "She is frank with one and reassuring to the other. No scene puts them together.", wording_needs: [BOUNDARY]}
    span: {valid_from: V1, valid_until: null}
    evidence: [EV-02, EV-05]
```

### Directed relationships

<a id="REL-01"></a>
#### REL-01: Toward Ren, at the lamp

```yaml ucrm
directed_relationships:
  - id: REL-01
    title: Toward Ren, at the lamp
    status: ANALYTICAL_INFERENCE
    toward: PERSON-ren
    summary: She lets Ren help with the lamp and tells him what is wrong with it.
    disclosure: {text: "Practical faults, said plainly. Nothing about why it matters to her.", status: ANALYTICAL_INFERENCE, evidence: [EV-05]}
    rule_modifiers:
      - rule: RULE-01
        operation: MODIFY_RESPONSE
        effect: {text: "She names the fault and asks him to hold the ladder.", status: DIRECT_OBSERVATION, evidence: [EV-05]}
        when: {text: "He has already found her at the lamp.", status: DIRECT_OBSERVATION, evidence: [EV-05]}
        mediated_by: []
    span: {valid_from: V2, valid_until: V3-3, closed_by: [EV-08]}
    evidence: [EV-05]
```

<a id="REL-02"></a>
#### REL-02: Toward Ren, at a distance

```yaml ucrm
directed_relationships:
  - id: REL-02
    title: Toward Ren, at a distance
    status: ANALYTICAL_INFERENCE
    toward: PERSON-ren
    summary: She avoids Ren and gives him no reason.
    trust: {text: "Withdrawn. She thinks that he reported her.", status: ANALYTICAL_INFERENCE, evidence: [EV-07]}
    rule_modifiers:
      - rule: RULE-01
        operation: SHIFT_THRESHOLD
        effect: {text: "She works alone with him in reach and does not ask.", status: DIRECT_OBSERVATION, evidence: [EV-08]}
        when: {text: "She believes that he reported her (KNOW-01).", status: ANALYTICAL_INFERENCE, evidence: [EV-07]}
        mediated_by: []
    span: {valid_from: V3-3, valid_until: V4, closed_by: [EV-10]}
    evidence: [EV-07, EV-08]
    depends_on: [KNOW-01]
    revises: {record: REL-01, kind: SUCCESSOR_STATE, evidence: [EV-08]}
```

### Communication and performance

<a id="VOICE-01"></a>
#### VOICE-01: Written speech

The two exchanges show what Mio communicates. The evidence entries paraphrase her words.

```yaml ucrm
communication_profiles:
  - id: VOICE-01
    rev: "2"
    title: Written speech
    status: ANALYTICAL_INFERENCE
    layer: WRITTEN_SPEECH
    language_basis: ORIGINAL
    linguistic_identity: In V1 Mio reassures Oda about the lamp. At the ladder in V2 she names the fault and asks Ren for help.
    recipient_profiles:
      - {toward: PERSON-oda, address: {absent: UNKNOWN, note: "The paraphrase gives no form of address."}, register: "Reassuring", features: {text: "She says the lamp is fine.", evidence: [EV-02]}}
      - {toward: PERSON-ren, during: [REL-01], address: {absent: UNKNOWN, note: "The paraphrase gives no form of address."}, register: Plain, features: {text: "She says what is broken and what to hold.", evidence: [EV-05]}}
    situational_modifiers: {absent: UNOBSERVED, note: "No heated exchange is shown"}
    negative_constraints:
      - {key: a, text: "A childhood confession to Oda would go beyond the exchange shown.", status: ANALYTICAL_INFERENCE, evidence: [EV-02, EV-06]}
    reading_cautions:
      - {key: b, text: "Mio reassures Oda before inspecting the lamp.", evidence: [EV-02]}
    span: {valid_from: V1, valid_until: null}
    wording_needs: [EV-02, EV-05]
    evidence: [EV-02, EV-04, EV-05, EV-06]
    extensions:
      prose: {thought_speech_gap: "Her worry in V2 is narrated and never spoken"}
```

### Ordinary life and personal preferences

```yaml ucrm
ordinary_life_preferences:
  - id: LIFE-01
    rev: "2"
    status: DIRECT_OBSERVATION
    statement: Mio buys barley tea after closing her stall.
    category: REPEATED_VOLUNTARY_CHOICE
    audience: Alone
    span: {valid_from: V1, valid_until: null}
    evidence: [EV-12, EV-13]
```

### Competencies, limits and willingness

```yaml ucrm
abilities_and_willingness:
  - id: ABIL-01
    rev: "2"
    status: DIRECT_OBSERVATION
    ability: Mio can trim a wick.
    shown: SHOWN
    limits: {absent: UNOBSERVED, note: "No scene shows her repairing the lamp housing"}
    willingness: {text: "She does it unasked.", status: DIRECT_OBSERVATION, evidence: [EV-03]}
    span: {valid_from: V2, valid_until: null}
    evidence: [EV-03, EV-05]
```

### Stress, conflict and recovery

```yaml ucrm
stress_responses:
  - id: STRESS-01
    status: DIRECT_OBSERVATION
    conduct: {text: "She works alone until she sprains her wrist.", evidence: [EV-08]}
    onset: {text: "She believes that Ren has reported her.", status: ANALYTICAL_INFERENCE, evidence: [EV-07]}
    recovery:
      conditions: {text: "Oda tells her what he saw.", evidence: [EV-09]}
      helped_by: [PERSON-oda]
      afterwards: {text: "She apologizes to Ren.", evidence: [EV-10]}
    span: {valid_from: V3-3, valid_until: V4, closed_by: [EV-10]}
    wording_needs: [EV-08]
    evidence: [EV-07, EV-08, EV-09, EV-10]
```

### Scenario application

```yaml ucrm
domain_transfer:
  - id: XFER-01
    status: HYPOTHESIS
    source_rules: [RULE-01]
    target: {domains: [market], conditions: "Something at her own stall seems wrong"}
    bridge: {text: "She may treat her stall as she treats the lamp, as something to see to herself first.", status: HYPOTHESIS}
    supported: She checks the stall herself before asking anyone.
    unsupported: That she would hide the fault or blame herself for it.
    rivals:
      - key: a
        explanation: The lamp matters to her because of what depends on it, and nothing depends on a stall.
        predicts_differently: She would simply ask a neighbor.
        would_decide: Something broken at the stall on a busy day.
        evidence: [EV-04]
    support: [{distance: D2, confidence: LOW, part: "The whole transfer"}]
    span: {valid_from: V2, valid_until: null}
    evidence: [EV-03]
```

```yaml ucrm
scenario_permissions:
  - id: PERM-01
    scope: {domains: [lamp-duty], toward: [GENERAL], distance_through: D2}
    behavior: CONTEXT_ANCHORED
    voice: VOICE_REGISTER_ONLY
    reason: The evidence is concentrated in one duty at one place.
    records: [RULE-01, RULE-02]
abstention_conditions:
  - id: ABST-01
    question: After V4, does she call for help first as a matter of course?
    why: One foggy evening cannot separate a new habit from an unusual danger.
    missing: A later clear evening with a suspected fault.
    would_resolve: Two such evenings, or a stated resolve and one kept occasion.
    scope: {states: [STATE-02], domains: [lamp-duty]}
    records: [CTR-01, STATE-02]
```

### Counterexamples and limitations

<a id="CTR-01"></a>

```yaml ucrm
counterexamples:
  - id: CTR-01
    status: DIRECT_OBSERVATION
    against: [RULE-01]
    what_happened: In fog, with a boat on the river, she rang the bell before going to the lamp.
    effect: BOUNDS
    span: {valid_from: V4, valid_until: null}
    evidence: [EV-11]
negative_constraints:
  - id: LIMIT-01
    status: ANALYTICAL_INFERENCE
    kind: CARICATURE_GUARD
    statement: Do not write her as a loner who dislikes help.
    applies_to: [RULE-01]
    span: {valid_from: V2, valid_until: null}
    evidence: [EV-05]
  - id: LIMIT-02
    status: ANALYTICAL_INFERENCE
    kind: EVIDENCE_GAP
    statement: {text: "No scene shows how she handles responsibility away from the landing.", wording_needs: [BOUNDARY]}
    applies_to: [lamp-duty]
    span: {valid_from: V1, valid_until: null}
interpretation_history:
  - id: READ-01
    status: HYPOTHESIS
    reading: She checks alone out of pride in her work.
    disposition: DOWNGRADE
    reason: The childhood scene supplies a different ground. Pride is not excluded.
    replaced_by: [HIST-01]
    claim_record: {absent: NOT_APPLICABLE, note: "Synthetic work"}
    span: {valid_from: V1, valid_until: null}
    evidence: [EV-01, EV-06]
```

<a id="NOTE-01"></a>
#### NOTE-01: The order in which she acts

Mio trims the wick when she reaches the lamp. When Ren joins her, she names the fault and asks him to hold the ladder. Her decision to go alone tells us when she speaks. It gives little reason to think she resists help once it arrives.

```yaml ucrm
analytical_notes:
  - id: NOTE-01
    rev: "2"
    title: The order in which she acts
    status: ANALYTICAL_INFERENCE
    records: [RULE-01]
    bearing: QUALIFIES
    span: {valid_from: V2, valid_until: null}
    evidence: [EV-03, EV-05]
```

### Evidence navigation

The first thirteen entries point to scenes. EV-14 points to a reviewed claim about two of those scenes.

```yaml ucrm
evidence_references:
  - id: EV-01
    kind: OCCURRENCE
    project_ref: SYN-V1-010
    source_id: SYN-NOVEL
    continuity: synthetic-novel
    source_type: main text
    edition_or_build: Synthetic first edition
    locator: "V1, ch. 2, lamp scene"
    position: V1
    route: DB
    lane: TEXT
    inspection: SOURCE_OPENED
    observation: "The light dips. She walks down the pier and inspects the lamp by herself."
  - id: EV-02
    kind: OCCURRENCE
    project_ref: SYN-V1-009
    source_id: SYN-NOVEL
    continuity: synthetic-novel
    source_type: main text
    edition_or_build: Synthetic first edition
    locator: "V1, ch. 2, office scene"
    position: V1
    route: DS
    source_voice: Hazama Mio
    lane: TEXT
    inspection: SOURCE_OPENED
    observation: "Oda asks about the lamp. She says it is fine before she has looked."
  - id: EV-03
    kind: OCCURRENCE
    project_ref: SYN-V2-004
    source_id: SYN-NOVEL
    continuity: synthetic-novel
    source_type: main text
    edition_or_build: Synthetic first edition
    locator: "V2, ch. 1, market"
    position: V2
    route: DB
    lane: TEXT
    inspection: SOURCE_OPENED
    observation: "She sees the lamp flicker from her stall, leaves and trims the wick."
  - id: EV-04
    kind: OCCURRENCE
    project_ref: SYN-V2-005
    source_id: SYN-NOVEL
    continuity: synthetic-novel
    source_type: main text
    edition_or_build: Synthetic first edition
    locator: "V2, ch. 1, on the pier"
    position: V2
    route: NI
    source_voice: Third-person narrator
    lane: TEXT
    inspection: SOURCE_OPENED
    observation: "She thinks that if it goes out it will be because of her."
  - id: EV-05
    kind: OCCURRENCE
    project_ref: SYN-V2-006
    source_id: SYN-NOVEL
    continuity: synthetic-novel
    source_type: main text
    edition_or_build: Synthetic first edition
    locator: "V2, ch. 1, ladder"
    position: V2
    route: DB
    lane: TEXT
    inspection: SOURCE_OPENED
    observation: "Ren finds her. She tells him that the wick is bad and has him hold the ladder."
  - id: EV-06
    kind: OCCURRENCE
    project_ref: SYN-V3-002
    source_id: SYN-NOVEL
    continuity: synthetic-novel
    source_type: main text
    edition_or_build: Synthetic first edition
    locator: "V3, ch. 1, flashback"
    position: V3-1
    story_position: P0
    route: NI
    source_voice: "Third-person narrator, Mio's memory"
    lane: TEXT
    inspection: SOURCE_OPENED
    observation: "As a child she reports the lamp out. No one comes. A boat hits the pier."
  - id: EV-07
    kind: OCCURRENCE
    project_ref: SYN-V3-005
    source_id: SYN-NOVEL
    continuity: synthetic-novel
    source_type: main text
    edition_or_build: Synthetic first edition
    locator: "V3, ch. 2, stairs"
    position: V3-2
    route: NI
    source_voice: Third-person narrator
    lane: TEXT
    inspection: SOURCE_OPENED
    observation: "She decides that Ren must have told Oda."
  - id: EV-08
    kind: OCCURRENCE
    project_ref: SYN-V3-007
    source_id: SYN-NOVEL
    continuity: synthetic-novel
    source_type: main text
    edition_or_build: Synthetic first edition
    locator: "V3, ch. 3, repair"
    position: V3-3
    route: DB
    lane: TEXT
    inspection: SOURCE_OPENED
    observation: "She passes Ren without speaking, works on the lamp alone and sprains her wrist."
  - id: EV-09
    kind: OCCURRENCE
    project_ref: SYN-V4-001
    source_id: SYN-NOVEL
    continuity: synthetic-novel
    source_type: main text
    edition_or_build: Synthetic first edition
    locator: "V4, ch. 1, office"
    position: V4
    route: DS
    source_voice: Oda
    lane: TEXT
    inspection: SOURCE_OPENED
    observation: "Oda says he saw the unwatched lamp from his window. Ren had told him nothing."
  - id: EV-10
    kind: OCCURRENCE
    project_ref: SYN-V4-003
    source_id: SYN-NOVEL
    continuity: synthetic-novel
    source_type: main text
    edition_or_build: Synthetic first edition
    locator: "V4, ch. 2, boathouse"
    position: V4
    route: DS
    source_voice: Hazama Mio
    lane: TEXT
    inspection: SOURCE_OPENED
    observation: "She apologizes to Ren and asks him to help with the housing."
  - id: EV-11
    kind: OCCURRENCE
    project_ref: SYN-V4-006
    source_id: SYN-NOVEL
    continuity: synthetic-novel
    source_type: main text
    edition_or_build: Synthetic first edition
    locator: "V4, ch. 3, fog"
    position: V4
    route: DB
    lane: TEXT
    inspection: SOURCE_OPENED
    observation: "Fog, a boat on the river. She rings the bell, then goes to the lamp."
  - id: EV-12
    kind: OCCURRENCE
    project_ref: SYN-V1-003
    source_id: SYN-NOVEL
    continuity: synthetic-novel
    source_type: main text
    edition_or_build: Synthetic first edition
    locator: "V1, ch. 1, closing up"
    position: V1
    route: DB
    lane: TEXT
    inspection: SOURCE_OPENED
    observation: "She buys barley tea after closing the stall."
  - id: EV-13
    kind: OCCURRENCE
    project_ref: SYN-V2-002
    source_id: SYN-NOVEL
    continuity: synthetic-novel
    source_type: main text
    edition_or_build: Synthetic first edition
    locator: "V2, ch. 1, closing up"
    position: V2
    route: DB
    lane: TEXT
    inspection: SOURCE_OPENED
    observation: "Offered plum water, she buys barley tea again."
  - id: EV-14
    kind: CLAIM
    project_ref: SYN-CLAIM-03
    source_id: SYN-READING-V2
    continuity: synthetic-novel
    source_type: project reading
    edition_or_build: {absent: NOT_APPLICABLE, note: "Analytical record"}
    locator: Claim SYN-CLAIM-03
    position: V2
    route: INF
    lane: TEXT
    inspection: PROJECT_RECORD
    rests_on: [EV-01, EV-03]
    observation: "Twice she inspects before she reports."
    record: {path: "synthetic/readings/V2.md", commit: {absent: NOT_APPLICABLE, note: "Synthetic work"}, anchor: SYN-CLAIM-03}
```

### Validation and revision history

The [validation examples](UNIFIED_CHARACTER_RECONSTRUCTION_MODEL_EXAMPLES.md#5-validation-records) distinguish the earlier structural check from a proposed operational test.

```yaml ucrm
revision_history:
  - id: REV-01
    model_version: "1.0"
    date: "2026-12-22"
    kind: INITIAL
    records: [ALL]
    what: First version
    why: Example
  - id: REV-02
    model_version: "1.1"
    date: "2026-12-22"
    kind: NARROWED
    records: [RULE-02, MOT-02]
    what: "Was: she tells people that things are fine before she knows. Now limited to Oda asking about the lamp. MOT-02 rests on the same scene and was lowered to HYPOTHESIS."
    why: One occurrence, one listener. The earlier wording was a disposition built on a single scene.
    evidence: [EV-02]
    claim_record: {absent: NOT_APPLICABLE, note: "Synthetic work"}
    also_reviewed:
      - {record: STATE-01, conclusion: "Shares EV-02; the summary claims no reason, unchanged"}
      - {record: RULE-01, conclusion: "Shares EV-02 for the unlikely response only, unchanged"}
      - {record: PERM-01, conclusion: "Names RULE-02; the bound was already narrow, unchanged"}
      - {record: VOICE-01, conclusion: "Shares EV-02; wording already limited to Oda, unchanged"}
      - {record: INT-01, conclusion: "Shares EV-02; unchanged"}
  - id: REV-03
    model_version: "1.2"
    date: "2026-12-23"
    kind: NARROWED
    records: [HIST-01, MOT-01, NOTE-01, ABIL-01, STATE-02, KNOW-01, RULE-01, RULE-02, VOICE-01, LIFE-01]
    what: The model treats the childhood explanation as a hypothesis and limits Mio’s demonstrated skill to trimming the wick. The profile follows those bounds. The tea and speech records omit details absent from the cited scenes.
    why: The childhood scene gives no direct account of what lesson Mio took from it. The repair shows trimming, the two market purchases establish barley tea, and the speech entries give paraphrases.
    evidence: [EV-02, EV-03, EV-04, EV-05, EV-06, EV-12, EV-13]
    claim_record: {absent: NOT_APPLICABLE, note: "Synthetic example."}
    also_reviewed:
      - {record: STATE-01, conclusion: "The state describes when Mio checks the lamp."}
      - {record: MOT-02, conclusion: "A motive for reassuring Oda remains hypothetical."}
      - {record: APPR-01, conclusion: "EV-04 supports Mio’s feeling of responsibility."}
      - {record: REL-01, conclusion: "The request for Ren’s help is explicit in EV-05."}
      - {record: MOT-03, conclusion: "The suggested motive remains a hypothesis."}
      - {record: INT-01, conclusion: "The joint situation remains unresolved."}
      - {record: LIMIT-01, conclusion: "EV-05 still supports the caution about refusing help."}
      - {record: READ-01, conclusion: "The childhood scene offers a possible rival to pride."}
      - {record: XFER-01, conclusion: "The market transfer remains hypothetical."}
      - {record: PERM-01, conclusion: "The change gives no grounds to widen the permission."}
```
