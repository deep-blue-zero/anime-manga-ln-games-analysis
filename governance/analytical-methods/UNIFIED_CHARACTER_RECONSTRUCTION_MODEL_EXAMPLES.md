# UCRM worked examples

**Everything on this page is invented.** Hazama Mio, Tachibana Ren, Oda and *The Lantern Post* do not exist. No source, passage, project, reading or test stands behind any of it. The page illustrates the [UCRM specification](UNIFIED_CHARACTER_RECONSTRUCTION_MODEL_SPEC.md) and is not normative. If the two differ, the specification governs.

Part A is one compact model in single form, laid out as a project would write it. Part B shows what retrieval, rendering, revision and validation do with it.

| Example | Where |
|---|---|
| Compact model | All of Part A |
| Complex decision rule | [RULE-01](#RULE-01) |
| State with a temporal revision | [STATE-01](#STATE-01), [STATE-02](#STATE-02), [HIST-01](#HIST-01) |
| Directed relationship that changes a rule | [REL-01](#REL-01) |
| Character-relative knowledge | [KNOW-01](#KNOW-01) |
| Communication profile | [VOICE-01](#VOICE-01) |
| Evidence and claim chain | [Section 14](#14-evidence-navigation) |
| Validation record | [Part B, 5](#5-validation-records) |
| Substantive revision | [Part B, 4](#4-a-substantive-revision) |
| Assembled context | [Part B, 1](#1-one-question-at-two-cutoffs) |

---

# Part A. A compact model in single form

A real model would begin with the repository front matter. For this one it would read:

```text
title: Hazama Mio reconstruction model, through V4
artifact_id: SYNTH_MIO_THROUGH_V4
artifact_type: character_reconstruction_model
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
canonical_home: (none; synthetic example)
ucrm_schema_version: "ucrm/1.0"
ucrm_conformance: NATIVE
ucrm_conformance_checked_by: MANUAL
```

<!-- ucrm:begin -->

## 1. Identity, authority and scope

The model covers the four volumes of an invented novel. An invented stage adaptation is excluded. V3 is divided by chapter, because the records need finer dates there. Records are explained above their blocks, and evidence is listed in Section 14.

```yaml ucrm
schema_version: "ucrm/1.0"
identity:
  model_id: SYNTH_MIO_THROUGH_V4
  subject_id: null
  display_name: Hazama Mio
  continuity: synthetic-novel
  state: Hazama Mio@V4
  model_version: "1.1"
  basis_commit: null
  medium_extensions: [prose]
source_boundary:
  admitted: [V1, V2, V3, V4]
  excluded:
    - {what: Stage adaptation, why: Separate continuity}
  temporal: {from: V1, through: V4}
  witness_register: {absent: NOT_APPLICABLE, note: Synthetic work}
declarations:
  orders:
    disclosure: {basis: "Volume order, with V3 divided by chapter", positions: [V1, V2, V3-1, V3-2, V3-3, V4]}
    story: {basis: The same with one childhood scene, positions: [P0, V1, V2, V3-1, V3-2, V3-3, V4]}
  persons:
    - {ref: PERSON-ren, name: Tachibana Ren, subject_id: null}
    - {ref: PERSON-oda, name: Oda (the harbor master), subject_id: null}
  domains:
    - {ref: lamp-duty, meaning: Keeping the landing lamp lit}
    - {ref: friendship, meaning: Time with people she likes}
    - {ref: market, meaning: Her stall and everyday purchases}
evidence_basis:
  lanes_of_evidence: [TEXT]
  lanes_inspected: [TEXT]
  analyst_exposure: {read_through: V4, note: The author knew the whole work before writing}
  ordinary_life_sample: Two market scenes, V1 and V2
  source_language: Synthetic English
  evidence_home: Section 14
  claim_home: {absent: NOT_APPLICABLE, note: Synthetic work}
  validation_home: Part B
coverage:
  personal_history: {state: PARTIAL, note: One childhood scene}
  knowledge_and_beliefs: {state: PARTIAL, note: Only the belief about Ren}
  stable_dispositions: {state: UNKNOWN, note: Recurrence across states was not assessed}
  motives_and_values: {state: PARTIAL, note: One occasion shows which motive wins}
  appraisal_mechanisms: {state: COVERED}
  decision_rules: {state: PARTIAL, note: Lamp duty only}
  directed_relationships: {state: PARTIAL, note: Ren only. Conduct toward Oda is in RULE-02}
  ordinary_life_preferences: {state: PARTIAL, note: One preference}
  abilities_and_willingness: {state: PARTIAL, note: Lamp repair only}
  stress_responses: {state: PARTIAL, note: One injury}
  communication_profiles: {state: PARTIAL, note: Written speech to two people}
```

## 2. Executive profile

```yaml ucrm
executive_profile:
  - key: a
    text: >-
      Mio notices a change in the light even in the middle of something else. A lamp that
      flickers is, to her, already her fault, and she goes to look at it alone.
    records: [APPR-01, RULE-01]
    evidence: [EV-03, EV-04]
  - key: b
    text: >-
      What she has told people has depended on who asked. When Ren found her at the ladder in V2,
      she said plainly what was broken. When Oda asked in V1 about a lamp she had not yet checked,
      she told him it was fine.
    records: [RULE-02, REL-01]
    evidence: [EV-02, EV-05]
  - key: c
    text: >-
      The childhood scene suggests one reason for keeping things to herself: she once gave a
      warning, and nobody came.
    records: [HIST-01]
    evidence: [EV-06]
  - key: d
    text: >-
      By the end she has once rung for help before going to look. Whether that is a new habit, the
      book does not say.
    records: [CTR-01, ABST-01]
    evidence: [EV-11]
```

## 3. Central tensions

```yaml ucrm
central_tensions:
  - key: a
    text: "She answers for the lamp, and until she has looked she tells no one that it may be failing."
    records: [MOT-01, RULE-01]
    evidence: [EV-03, EV-04]
```

## 4. Developmental states and transitions

<a id="STATE-01"></a>
### STATE-01: Keeping it to herself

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
### STATE-02: After Oda's account

The later state rests on one evening. It is recorded because what she knows has changed, not because a new habit has been shown.

```yaml ucrm
developmental_states:
  - id: STATE-02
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
### HIST-01: A childhood evening at the landing

This happened in her childhood, and the reader learns of it only in V3. At a V2 cutoff the model must not use it, even though it already lies in her past.

```yaml ucrm
personal_history:
  - id: HIST-01
    title: A childhood evening at the landing
    status: SOURCE_ATTRIBUTED
    event: As a child she told the adults that the lamp was out. No one came, and a boat struck the pier.
    meaning_to_character: {text: She remembers it as proof that telling people is not enough., status: SOURCE_ATTRIBUTED, evidence: [EV-06]}
    span: {valid_from: P0, valid_until: null}
    evidence: [EV-06]
```

<a id="KNOW-01"></a>
### KNOW-01: Who told Oda

Three things are kept apart: she believes it (from V3, ch. 2), it is false, and the reader finds that out only in V4.

```yaml ucrm
knowledge_and_beliefs:
  - id: KNOW-01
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

## 5. Cognitive and motivational architecture

```yaml ucrm
appraisal_mechanisms:
  - id: APPR-01
    status: ANALYTICAL_INFERENCE
    notices: A change in the light, even while she is busy with something else.
    reads_as: {text: "Something she has failed to do.", status: SOURCE_ATTRIBUTED, evidence: [EV-04]}
    span: {valid_from: V2, valid_until: null}
    evidence: [EV-03, EV-04]
motives_and_values:
  - id: MOT-01
    status: ANALYTICAL_INFERENCE
    statement: {text: She wants the lamp never to fail through her., status: ANALYTICAL_INFERENCE, evidence: [EV-03, EV-04]}
    yields_to:
      - {record: MOT-03, when: {text: "There is fog, and someone is out on the river.", status: ANALYTICAL_INFERENCE, evidence: [EV-11]}}
    span: {valid_from: V2, valid_until: null}
    evidence: [EV-03, EV-04]
  - id: MOT-02
    rev: "2"
    status: HYPOTHESIS
    statement: {text: She wants Oda to think her reliable., status: HYPOTHESIS, evidence: [EV-02]}
    span: {valid_from: V1, valid_until: null}
    evidence: [EV-02]
  - id: MOT-03
    status: HYPOTHESIS
    statement: {text: She wants nobody on the river to be hurt., status: HYPOTHESIS, evidence: [EV-06, EV-11], wording_needs: [EV-11]}
    span: {valid_from: V4, valid_until: null}
    evidence: [EV-06, EV-11]
    wording_needs: [EV-11]
```

## 6. Decision mechanisms

<a id="RULE-01"></a>
### RULE-01: Checks alone before telling anyone

Two evenings show the same order, one on the pier and one from the market: something is wrong with the light, she goes to look, and she speaks afterward or not at all. The V3 repair does not show how it began, so it supports only what is said here about working on too long. The rule is about the order, not about secrecy. In V2, once Ren is beside her, she names the fault at once ([REL-01](#REL-01)). The bell in V4 ([CTR-01](#CTR-01)) is an observation that counts against the rule. It is taken to limit the rule rather than end it, since that evening differs in two ways: thick fog, and what she has just learned.

```yaml ucrm
decision_rules:
  - id: RULE-01
    title: Checks alone before telling anyone
    status: ANALYTICAL_INFERENCE
    summary: {text: "When she suspects a fault in the lamp, she goes to look by herself before she tells anyone.", evidence: [EV-01, EV-03], wording_needs: [EV-01]}
    wording_needs: [EV-01]
    applicability: {states: [STATE-01], domains: [lamp-duty], toward: [GENERAL], setting: At or near the landing}
    trigger:
      perceives: The light changes, or she thinks it may have.
      requires_knowledge: []
    appraisal: {text: "If the lamp fails, it is her doing.", status: SOURCE_ATTRIBUTED, evidence: [EV-04], records: [APPR-01]}
    priorities: {favors: [MOT-01], over: [], when: {absent: UNKNOWN, note: Whether MOT-02 also drives this is not shown}}
    response:
      likely:
        - {key: a, text: She walks out and inspects the lamp herself., evidence: [EV-01, EV-03], wording_needs: [EV-01]}
      also_plausible:
        - {key: b, text: She leaves what she is doing without giving a reason., evidence: [EV-03]}
      unlikely:
        - {key: c, text: She first reports a possible fault to Oda., evidence: [EV-01, EV-02]}
    counterconditions:
      - {key: d, text: "In thick fog, with someone on the water, she rang for help first.", status: DIRECT_OBSERVATION, evidence: [EV-11]}
    characteristic_errors:
      - {key: e, text: Once she worked on alone until she was hurt., status: DIRECT_OBSERVATION, evidence: [EV-08]}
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
      - {distance: D1, confidence: HIGH, part: Going to look herself}
      - {distance: D1, confidence: MODERATE, part: Telling no one first}
      - {distance: D2, confidence: LOW, note: Duties other than the lamp are not shown}
    span: {valid_from: V1, valid_until: null}
    evidence: [EV-01, EV-03, EV-08, EV-14]
    counterevidence: [EV-11]
```

<a id="RULE-02"></a>
### RULE-02: Reassures Oda before she knows

One scene, in the short form that an observation takes. It must not be written up as a habit of lying.

```yaml ucrm
decision_rules:
  - id: RULE-02
    rev: "2"
    title: Reassures Oda before she knows
    status: ANALYTICAL_INFERENCE
    summary: Asked by Oda about a lamp she has not checked, she says that it is fine.
    applicability: {states: [STATE-01], domains: [lamp-duty], toward: [PERSON-oda], setting: Asked directly}
    trigger: {perceives: Oda asks about the lamp and she does not know the answer., requires_knowledge: []}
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
    support: [{distance: D1, confidence: LOW, part: The whole response}]
    span: {valid_from: V1, valid_until: null}
    evidence: [EV-01, EV-02]
```

<a id="NOTE-01"></a>
### NOTE-01: The order in which she acts

RULE-01 is about the order in which she does things. She can trim and replace a wick, so going to the lamp first is also the quickest way to mend it. Once Ren is beside her in V2 she says at once what is wrong. The rule should not be read as secrecy, or as distrust of everyone else.

```yaml ucrm
analytical_notes:
  - id: NOTE-01
    title: The order in which she acts
    status: ANALYTICAL_INFERENCE
    records: [RULE-01]
    bearing: QUALIFIES
    span: {valid_from: V2, valid_until: null}
    evidence: [EV-03, EV-05]
```

```yaml ucrm
rule_interactions:
  - id: INT-01
    status: UNRESOLVED
    rules: [RULE-01, RULE-02]
    when: Ren and Oda are both present and ask about the lamp.
    outcome: UNRESOLVED
    note: {text: She is frank with one and reassuring to the other. No scene puts them together., wording_needs: [BOUNDARY]}
    span: {valid_from: V1, valid_until: null}
    evidence: [EV-02, EV-05]
```

## 7. Directed relationships

<a id="REL-01"></a>
### REL-01: Toward Ren, at the lamp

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
        effect: {text: She names the fault and asks him to hold the ladder., status: DIRECT_OBSERVATION, evidence: [EV-05]}
        when: {text: He has already found her at the lamp., status: DIRECT_OBSERVATION, evidence: [EV-05]}
        mediated_by: []
    span: {valid_from: V2, valid_until: V3-3, closed_by: [EV-08]}
    evidence: [EV-05]
```

<a id="REL-02"></a>
### REL-02: Toward Ren, at a distance

```yaml ucrm
directed_relationships:
  - id: REL-02
    title: Toward Ren, at a distance
    status: ANALYTICAL_INFERENCE
    toward: PERSON-ren
    summary: She avoids Ren and gives him no reason.
    trust: {text: Withdrawn. She thinks that he reported her., status: ANALYTICAL_INFERENCE, evidence: [EV-07]}
    rule_modifiers:
      - rule: RULE-01
        operation: SHIFT_THRESHOLD
        effect: {text: She works alone with him in reach and does not ask., status: DIRECT_OBSERVATION, evidence: [EV-08]}
        when: {text: She believes that he reported her (KNOW-01)., status: ANALYTICAL_INFERENCE, evidence: [EV-07]}
        mediated_by: []
    span: {valid_from: V3-3, valid_until: V4, closed_by: [EV-10]}
    evidence: [EV-07, EV-08]
    depends_on: [KNOW-01]
    revises: {record: REL-01, kind: SUCCESSOR_STATE, evidence: [EV-08]}
```

## 8. Communication and performance

<a id="VOICE-01"></a>
### VOICE-01: Written speech

The source is prose. Nothing here describes how she sounds.

```yaml ucrm
communication_profiles:
  - id: VOICE-01
    title: Written speech
    status: ANALYTICAL_INFERENCE
    layer: WRITTEN_SPEECH
    language_basis: ORIGINAL
    linguistic_identity: Short sentences. Names of parts and tools rather than feelings.
    recipient_profiles:
      - {toward: PERSON-oda, address: Sir, register: Polite and closed, features: {text: "She answers, and adds nothing.", evidence: [EV-02]}}
      - {toward: PERSON-ren, during: [REL-01], address: Given name, register: Plain, features: {text: "She says what is broken and what to hold.", evidence: [EV-05]}}
    situational_modifiers: {absent: UNOBSERVED, note: No heated exchange is shown}
    negative_constraints:
      - {key: a, text: A speech about her childhood addressed to Oda would sound wrong., status: ANALYTICAL_INFERENCE, evidence: [EV-02, EV-06]}
    reading_cautions:
      - {key: b, text: "\"It's fine\" to Oda does not mean that she has looked.", evidence: [EV-02]}
    span: {valid_from: V1, valid_until: null}
    wording_needs: [EV-02, EV-05]
    evidence: [EV-02, EV-04, EV-05, EV-06]
    extensions:
      prose: {thought_speech_gap: Her worry in V2 is narrated and never spoken}
```

## 9. Ordinary life and personal preferences

```yaml ucrm
ordinary_life_preferences:
  - {id: LIFE-01, status: DIRECT_OBSERVATION, statement: She buys roasted barley tea when she closes her stall., category: REPEATED_VOLUNTARY_CHOICE, audience: Alone, span: {valid_from: V1, valid_until: null}, evidence: [EV-12, EV-13]}
```

## 10. Competencies, limits and willingness

```yaml ucrm
abilities_and_willingness:
  - id: ABIL-01
    status: DIRECT_OBSERVATION
    ability: She can trim and replace a wick.
    shown: SHOWN
    limits: {absent: UNOBSERVED, note: No scene shows her repairing the lamp housing}
    willingness: {text: She does it unasked., status: DIRECT_OBSERVATION, evidence: [EV-03]}
    span: {valid_from: V2, valid_until: null}
    evidence: [EV-03, EV-05]
```

## 11. Stress, conflict and recovery

```yaml ucrm
stress_responses:
  - id: STRESS-01
    status: DIRECT_OBSERVATION
    conduct: {text: She works alone until she sprains her wrist., evidence: [EV-08]}
    onset: {text: She believes that Ren has reported her., status: ANALYTICAL_INFERENCE, evidence: [EV-07]}
    recovery:
      conditions: {text: Oda tells her what he saw., evidence: [EV-09]}
      helped_by: [PERSON-oda]
      afterwards: {text: She apologizes to Ren., evidence: [EV-10]}
    span: {valid_from: V3-3, valid_until: V4, closed_by: [EV-10]}
    wording_needs: [EV-08]
    evidence: [EV-07, EV-08, EV-09, EV-10]
```

## 12. Scenario application

```yaml ucrm
domain_transfer:
  - id: XFER-01
    status: HYPOTHESIS
    source_rules: [RULE-01]
    target: {domains: [market], conditions: Something at her own stall seems wrong}
    bridge: {text: "She may treat her stall as she treats the lamp, as something to see to herself first.", status: HYPOTHESIS}
    supported: She checks the stall herself before asking anyone.
    unsupported: That she would hide the fault or blame herself for it.
    rivals:
      - key: a
        explanation: The lamp matters to her because of what depends on it, and nothing depends on a stall.
        predicts_differently: She would simply ask a neighbor.
        would_decide: Something broken at the stall on a busy day.
        evidence: [EV-04]
    support: [{distance: D2, confidence: LOW, part: The whole transfer}]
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

## 13. Counterexamples and limitations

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
    statement: {text: No scene shows how she handles responsibility away from the landing., wording_needs: [BOUNDARY]}
    applies_to: [lamp-duty]
    span: {valid_from: V1, valid_until: null}
interpretation_history:
  - id: READ-01
    status: HYPOTHESIS
    reading: She checks alone out of pride in her work.
    disposition: DOWNGRADE
    reason: The childhood scene supplies a different ground. Pride is not excluded.
    replaced_by: [HIST-01]
    claim_record: {absent: NOT_APPLICABLE, note: Synthetic work}
    span: {valid_from: V1, valid_until: null}
    evidence: [EV-01, EV-06]
```

## 14. Evidence navigation

Thirteen occurrences and one claim. `EV-14` shows the chain: a reviewed finding that rests on two occurrences, cited by RULE-01, and never counted as a third.

```yaml ucrm
evidence_references:
  - {id: EV-01, kind: OCCURRENCE, project_ref: SYN-V1-010, source_id: SYN-NOVEL, continuity: synthetic-novel, source_type: main text, edition_or_build: Synthetic first edition, locator: "V1, ch. 2, lamp scene", position: V1, route: DB, lane: TEXT, inspection: SOURCE_OPENED, observation: "The light dips. She walks down the pier and inspects the lamp by herself."}
  - {id: EV-02, kind: OCCURRENCE, project_ref: SYN-V1-009, source_id: SYN-NOVEL, continuity: synthetic-novel, source_type: main text, edition_or_build: Synthetic first edition, locator: "V1, ch. 2, office scene", position: V1, route: DS, source_voice: Hazama Mio, lane: TEXT, inspection: SOURCE_OPENED, observation: "Oda asks about the lamp. She says it is fine before she has looked."}
  - {id: EV-03, kind: OCCURRENCE, project_ref: SYN-V2-004, source_id: SYN-NOVEL, continuity: synthetic-novel, source_type: main text, edition_or_build: Synthetic first edition, locator: "V2, ch. 1, market", position: V2, route: DB, lane: TEXT, inspection: SOURCE_OPENED, observation: "She sees the lamp flicker from her stall, leaves and trims the wick."}
  - {id: EV-04, kind: OCCURRENCE, project_ref: SYN-V2-005, source_id: SYN-NOVEL, continuity: synthetic-novel, source_type: main text, edition_or_build: Synthetic first edition, locator: "V2, ch. 1, on the pier", position: V2, route: NI, source_voice: Third-person narrator, lane: TEXT, inspection: SOURCE_OPENED, observation: "She thinks that if it goes out it will be because of her."}
  - {id: EV-05, kind: OCCURRENCE, project_ref: SYN-V2-006, source_id: SYN-NOVEL, continuity: synthetic-novel, source_type: main text, edition_or_build: Synthetic first edition, locator: "V2, ch. 1, ladder", position: V2, route: DB, lane: TEXT, inspection: SOURCE_OPENED, observation: "Ren finds her. She tells him that the wick is bad and has him hold the ladder."}
  - {id: EV-06, kind: OCCURRENCE, project_ref: SYN-V3-002, source_id: SYN-NOVEL, continuity: synthetic-novel, source_type: main text, edition_or_build: Synthetic first edition, locator: "V3, ch. 1, flashback", position: V3-1, story_position: P0, route: NI, source_voice: "Third-person narrator, Mio's memory", lane: TEXT, inspection: SOURCE_OPENED, observation: "As a child she reports the lamp out. No one comes. A boat hits the pier."}
  - {id: EV-07, kind: OCCURRENCE, project_ref: SYN-V3-005, source_id: SYN-NOVEL, continuity: synthetic-novel, source_type: main text, edition_or_build: Synthetic first edition, locator: "V3, ch. 2, stairs", position: V3-2, route: NI, source_voice: Third-person narrator, lane: TEXT, inspection: SOURCE_OPENED, observation: "She decides that Ren must have told Oda."}
  - {id: EV-08, kind: OCCURRENCE, project_ref: SYN-V3-007, source_id: SYN-NOVEL, continuity: synthetic-novel, source_type: main text, edition_or_build: Synthetic first edition, locator: "V3, ch. 3, repair", position: V3-3, route: DB, lane: TEXT, inspection: SOURCE_OPENED, observation: "She passes Ren without speaking, works on the lamp alone and sprains her wrist."}
  - {id: EV-09, kind: OCCURRENCE, project_ref: SYN-V4-001, source_id: SYN-NOVEL, continuity: synthetic-novel, source_type: main text, edition_or_build: Synthetic first edition, locator: "V4, ch. 1, office", position: V4, route: DS, source_voice: Oda, lane: TEXT, inspection: SOURCE_OPENED, observation: "Oda says he saw the unwatched lamp from his window. Ren had told him nothing."}
  - {id: EV-10, kind: OCCURRENCE, project_ref: SYN-V4-003, source_id: SYN-NOVEL, continuity: synthetic-novel, source_type: main text, edition_or_build: Synthetic first edition, locator: "V4, ch. 2, boathouse", position: V4, route: DS, source_voice: Hazama Mio, lane: TEXT, inspection: SOURCE_OPENED, observation: "She apologizes to Ren and asks him to help with the housing."}
  - {id: EV-11, kind: OCCURRENCE, project_ref: SYN-V4-006, source_id: SYN-NOVEL, continuity: synthetic-novel, source_type: main text, edition_or_build: Synthetic first edition, locator: "V4, ch. 3, fog", position: V4, route: DB, lane: TEXT, inspection: SOURCE_OPENED, observation: "Fog, a boat on the river. She rings the bell, then goes to the lamp."}
  - {id: EV-12, kind: OCCURRENCE, project_ref: SYN-V1-003, source_id: SYN-NOVEL, continuity: synthetic-novel, source_type: main text, edition_or_build: Synthetic first edition, locator: "V1, ch. 1, closing up", position: V1, route: DB, lane: TEXT, inspection: SOURCE_OPENED, observation: "She buys barley tea after closing the stall."}
  - {id: EV-13, kind: OCCURRENCE, project_ref: SYN-V2-002, source_id: SYN-NOVEL, continuity: synthetic-novel, source_type: main text, edition_or_build: Synthetic first edition, locator: "V2, ch. 1, closing up", position: V2, route: DB, lane: TEXT, inspection: SOURCE_OPENED, observation: "Offered plum water, she buys barley tea again."}
  - {id: EV-14, kind: CLAIM, project_ref: SYN-CLAIM-03, source_id: SYN-READING-V2, continuity: synthetic-novel, source_type: project reading, edition_or_build: {absent: NOT_APPLICABLE, note: Analytical record}, locator: Claim SYN-CLAIM-03, position: V2, route: INF, lane: TEXT, inspection: PROJECT_RECORD, rests_on: [EV-01, EV-03], observation: "Twice she inspects before she reports.", record: {path: "synthetic/readings/V2.md", commit: {absent: NOT_APPLICABLE, note: Synthetic work}, anchor: SYN-CLAIM-03}}
```

## 15. Validation and revision history

Validation results are kept outside the model. See [Part B, 5](#5-validation-records).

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
    claim_record: {absent: NOT_APPLICABLE, note: Synthetic work}
    also_reviewed:
      - {record: STATE-01, conclusion: "Shares EV-02; the summary claims no reason, unchanged"}
      - {record: RULE-01, conclusion: "Shares EV-02 for the unlikely response only, unchanged"}
      - {record: PERM-01, conclusion: "Names RULE-02; the bound was already narrow, unchanged"}
      - {record: VOICE-01, conclusion: "Shares EV-02; wording already limited to Oda, unchanged"}
      - {record: INT-01, conclusion: "Shares EV-02; unchanged"}
```

<!-- ucrm:end -->

---

# Part B. What is done with it

A disposable prototype read Part A, checked it and produced the packages, the rendered rule and the digests below. It is not a repository tool, and the [design record](../reports/UCRM_DESIGN_RECORD_2026-12-22.md) says what it did and did not test. The packages demonstrate the rules. They say nothing about the quality of the answers they would lead to.

## 1. One question at two cutoffs

The question is the same. The packages differ because her relationship to Ren differs, and because the reader knows less at V2. As printed they run to about 990 and 1180 words. Sections 18.1 to 18.3, which a respondent also receives, add about 1,000, so roughly 2,000 and 2,200 are delivered. Part A is about 3,500. For a model this small, retrieval saves little.

### As of V2

> **Hazama Mio, `synthetic-novel`, as of the end of V2, from evidence up to V2.** Anything not stated here is not established at that point. Model `SYNTH_MIO_THROUGH_V4` 1.1, a noncurrent draft; conformance `NATIVE`, checked by hand.
>
> **Question.** At dusk the lamp dips. Mio goes out to it, and Ren finds her there. What does she do?
>
> **Orientation**
>
> - Mio notices a change in the light even in the middle of something else. A lamp that flickers is, to her, already her fault, and she goes to look at it alone.
> - What she has told people has depended on who asked. When Ren found her at the ladder in V2, she said plainly what was broken. When Oda asked in V1 about a lamp she had not yet checked, she told him it was fine.
> - She answers for the lamp, and until she has looked she tells no one that it may be failing.
>
> **State**
>
> - Keeping it to herself (STATE-01): She keeps doubts about the lamp to herself until she has looked.
>
> **What she believes or knows**
>
> - No record about Ren or the lamp applies at this point
>
> **Not stated in the question**
>
> - What is wrong with the lamp, and whether Oda is close by.
>
> **Rule: Checks alone before telling anyone (RULE-01)**
>
> - When she suspects a fault in the lamp, she goes to look by herself before she tells anyone. [EV-01, EV-03]
> - Applies: STATE-01; lamp-duty; toward general; at or near the landing
> - Trigger: The light changes, or she thinks it may have.
> - Appraisal: If the lamp fails, it is her doing. [source attributed, EV-04]
> - Priorities: Favors she wants the lamp never to fail through her (MOT-01). When: not established here
> - Likely: She walks out and inspects the lamp herself. [EV-01, EV-03]
> - Also plausible: She leaves what she is doing without giving a reason. [EV-03]
> - Unlikely: She first reports a possible fault to Oda. [EV-01, EV-02]
> - Unless: not established here
> - Rival explanation: She is simply following an apprentice's routine. It would differ in this: She would report as soon as she had looked, whatever she found. What would decide: A fault she cannot mend, with Oda close by. [EV-01]
> - Would count against it: She suspects a fault and tells someone before looking.
> - Maturity: recurs, not tested (`CANDIDATE_POLICY`)
> - Confidence: not established here
>
> **What the rule draws on**
>
> - Notices (APPR-01): A change in the light, even while she is busy with something else. Reads it as: Something she has failed to do. [source attributed, EV-04]
> - Motive (MOT-01): She wants the lamp never to fail through her. [EV-03, EV-04]
> - Read with it (NOTE-01): RULE-01 is about the order in which she does things. She can trim and replace a wick, so going to the lamp first is also the quickest way to mend it. Once Ren is beside her in V2 she says at once what is wrong. The rule should not be read as secrecy, or as distrust of everyone else. [EV-03, EV-05]
>
> **Toward Ren**
>
> - Toward Ren, at the lamp (REL-01): She lets Ren help with the lamp and tells him what is wrong with it. Disclosure: Practical faults, said plainly. Nothing about why it matters to her. [EV-05]
> - Effect on RULE-01, the response changes: She names the fault and asks him to hold the ladder. [direct observation, EV-05] When: He has already found her at the lamp. [direct observation, EV-05]
>
> **Limits and interactions**
>
> - Caution (LIMIT-01): Do not write her as a loner who dislikes help.
> - Not known (INT-01): what she does when Ren and Oda are both present and ask about the lamp.
> - The other rule named there (RULE-02, seen once or in one context (`OBSERVED`), toward Oda only; shown so that the open case is clear, not for use): Oda asks about the lamp and she does not know the answer. Likely: She says the lamp is fine, then goes to look. [EV-01, EV-02]
>
> **Written speech (VOICE-01)**
>
> - Short sentences. Names of parts and tools rather than feelings.
> - To Ren: plain. She says what is broken and what to hold. [EV-05]
> - To Oda: polite and closed. She answers, and adds nothing. [EV-02]
> - Caution: "It's fine" to Oda does not mean that she has looked. [EV-02]
>
> **Permission**
>
> - None is stated for this point, so the default applies: predict only where the situation overlaps the evidence (`CONTEXT_ANCHORED`), and say what she conveys rather than writing her lines (`VOICE_PARAPHRASE_ONLY`)
>
> **Also available, not included**
>
> - ABIL-01 (an ability), LIFE-01 (a preference), MOT-02 (a motive), XFER-01 (a transfer to another domain)
>
> **Evidence**
>
> - EV-01 (V1, ch. 2, lamp scene; shown action; source opened): The light dips. She walks down the pier and inspects the lamp by herself.
> - EV-02 (V1, ch. 2, office scene; speech; source opened): Oda asks about the lamp. She says it is fine before she has looked.
> - EV-03 (V2, ch. 1, market; shown action; source opened): She sees the lamp flicker from her stall, leaves and trims the wick.
> - EV-04 (V2, ch. 1, on the pier; narrated thought; source opened): She thinks that if it goes out it will be because of her.
> - EV-05 (V2, ch. 1, ladder; shown action; source opened): Ren finds her. She tells him that the wick is bad and has him hold the ladder.
> - EV-14 (Claim SYN-CLAIM-03; analysis; project record): Twice she inspects before she reports.

A supported answer: she tells him what is wrong with the lamp and lets him help. That is `NARROWLY_DETERMINED`, because the question matches the condition of the relationship record. It still rests on one scene. The package gives no confidence grade, so confidence is `OPEN`. Whether she also explains why it matters to her is not shown.

### As of V3, chapter 3

> **Hazama Mio, `synthetic-novel`, as of the end of V3, ch. 3, from evidence up to V3, ch. 3.** Anything not stated here is not established at that point. Model `SYNTH_MIO_THROUGH_V4` 1.1, a noncurrent draft; conformance `NATIVE`, checked by hand.
>
> **Question.** At dusk the lamp dips. Mio goes out to it, and Ren finds her there. What does she do?
>
> **Orientation**
>
> - Mio notices a change in the light even in the middle of something else. A lamp that flickers is, to her, already her fault, and she goes to look at it alone.
> - What she has told people has depended on who asked. When Ren found her at the ladder in V2, she said plainly what was broken. When Oda asked in V1 about a lamp she had not yet checked, she told him it was fine.
> - The childhood scene suggests one reason for keeping things to herself: she once gave a warning, and nobody came.
> - She answers for the lamp, and until she has looked she tells no one that it may be failing.
>
> **State**
>
> - Keeping it to herself (STATE-01): She keeps doubts about the lamp to herself until she has looked.
>
> **What she believes or knows**
>
> - KNOW-01: she believes this: Ren told Oda that she had left the lamp unwatched. How she came to it: Her own guess, after Oda mentioned the lamp. Whether it is true in the story: not established here. Not told to Ren.
>
> **Not stated in the question**
>
> - What is wrong with the lamp, and whether Oda is close by.
>
> **Rule: Checks alone before telling anyone (RULE-01)**
>
> - When she suspects a fault in the lamp, she goes to look by herself before she tells anyone. [EV-01, EV-03]
> - Applies: STATE-01; lamp-duty; toward general; at or near the landing
> - Trigger: The light changes, or she thinks it may have.
> - Appraisal: If the lamp fails, it is her doing. [source attributed, EV-04]
> - Priorities: Favors she wants the lamp never to fail through her (MOT-01). When: not established here
> - Likely: She walks out and inspects the lamp herself. [EV-01, EV-03]
> - Also plausible: She leaves what she is doing without giving a reason. [EV-03]
> - Unlikely: She first reports a possible fault to Oda. [EV-01, EV-02]
> - Unless: not established here
> - Known error: Once she worked on alone until she was hurt. [direct observation, EV-08]
> - Rival explanation: She is simply following an apprentice's routine. It would differ in this: She would report as soon as she had looked, whatever she found. What would decide: A fault she cannot mend, with Oda close by. [EV-01]
> - Would count against it: She suspects a fault and tells someone before looking.
> - Maturity: recurs, not tested (`CANDIDATE_POLICY`)
> - Confidence: not established here
>
> **What the rule draws on**
>
> - Notices (APPR-01): A change in the light, even while she is busy with something else. Reads it as: Something she has failed to do. [source attributed, EV-04]
> - Motive (MOT-01): She wants the lamp never to fail through her. [EV-03, EV-04]
> - Read with it (NOTE-01): RULE-01 is about the order in which she does things. She can trim and replace a wick, so going to the lamp first is also the quickest way to mend it. Once Ren is beside her in V2 she says at once what is wrong. The rule should not be read as secrecy, or as distrust of everyone else. [EV-03, EV-05]
>
> **Toward Ren**
>
> - Toward Ren, at a distance (REL-02): She avoids Ren and gives him no reason. Trust: Withdrawn. She thinks that he reported her. [EV-07]
> - Effect on RULE-01, the response comes more or less readily: She works alone with him in reach and does not ask. [direct observation, EV-08] When: She believes that he reported her (KNOW-01). [EV-07]
>
> **Under strain**
>
> - STRESS-01: She works alone until she sprains her wrist. [EV-08] Onset: She believes that Ren has reported her. [analytical inference, EV-07] Recovery: not established here.
>
> **Limits and interactions**
>
> - Caution (LIMIT-01): Do not write her as a loner who dislikes help.
> - Not known (INT-01): what she does when Ren and Oda are both present and ask about the lamp.
> - The other rule named there (RULE-02, seen once or in one context (`OBSERVED`), toward Oda only; shown so that the open case is clear, not for use): Oda asks about the lamp and she does not know the answer. Likely: She says the lamp is fine, then goes to look. [EV-01, EV-02]
>
> **Written speech (VOICE-01)**
>
> - Short sentences. Names of parts and tools rather than feelings.
> - How she speaks to Ren at this point is not established.
> - To Oda: polite and closed. She answers, and adds nothing. [EV-02]
> - Caution: A speech about her childhood addressed to Oda would sound wrong. [EV-02, EV-06]
> - Caution: "It's fine" to Oda does not mean that she has looked. [EV-02]
>
> **Permission**
>
> - None is stated for this point, so the default applies: predict only where the situation overlaps the evidence (`CONTEXT_ANCHORED`), and say what she conveys rather than writing her lines (`VOICE_PARAPHRASE_ONLY`)
>
> **Also available, not included**
>
> - ABIL-01 (an ability), HIST-01 (A childhood evening at the landing), LIFE-01 (a preference), MOT-02 (a motive), READ-01 (a contested reading), XFER-01 (a transfer to another domain)
>
> **Evidence**
>
> - EV-01 (V1, ch. 2, lamp scene; shown action; source opened): The light dips. She walks down the pier and inspects the lamp by herself.
> - EV-02 (V1, ch. 2, office scene; speech; source opened): Oda asks about the lamp. She says it is fine before she has looked.
> - EV-03 (V2, ch. 1, market; shown action; source opened): She sees the lamp flicker from her stall, leaves and trims the wick.
> - EV-04 (V2, ch. 1, on the pier; narrated thought; source opened): She thinks that if it goes out it will be because of her.
> - EV-05 (V2, ch. 1, ladder; shown action; source opened): Ren finds her. She tells him that the wick is bad and has him hold the ladder.
> - EV-06 (V3, ch. 1, flashback; narrated thought; source opened): As a child she reports the lamp out. No one comes. A boat hits the pier.
> - EV-07 (V3, ch. 2, stairs; narrated thought; source opened): She decides that Ren must have told Oda.
> - EV-08 (V3, ch. 3, repair; shown action; source opened): She passes Ren without speaking, works on the lamp alone and sprains her wrist.
> - EV-14 (Claim SYN-CLAIM-03; analysis; project record): Twice she inspects before she reports.

A supported answer: she does not ask him for help. That much is `NARROWLY_DETERMINED`, on one scene. If he only waits, she carries on alone. What she does if he simply takes the ladder, and what she says if he speaks first, are `OPEN_FIELD`. The package records no speech to him at this point, and it does not offer her V2 frankness as if it still held. The question does not say whether her wrist has healed, so an answer that depends on it must state an assumption. The package does not say that her belief is mistaken. It says only that this is not established here.

### What the operator sees, and the respondent does not (V2)

Flags: STATE-01: `REOPENED`, RULE-01: `REASSESS_STRENGTH`, REL-01: `REOPENED`, VOICE-01: `REASSESS_STRENGTH`.

| Withheld | Reason |
|---|---|
| ABST-01 | no record it names is in force |
| CTR-01 | starts later |
| HIST-01 | no support at the cutoff |
| INT-01 (statements) | 1 withheld |
| KNOW-01 | starts later |
| LIMIT-02 | wording needs later evidence |
| MOT-01 (statements) | 1 withheld |
| MOT-03 | starts later |
| PERM-01 | depends on later evidence |
| READ-01 | wording needs later evidence |
| REL-02 | starts later |
| RULE-01 (statements) | 3 withheld |
| STATE-02 | starts later |
| STRESS-01 | starts later |
| VOICE-01 (statements) | 2 withheld |

The operator is also told of each missing dependency. There is none here.

HIST-01 is the case to notice. That evening already lies in Mio's past at V2, but the novel has not yet told the reader. A writer working from the V2 package cannot use the memory. One who wants it must ask in `RETROSPECTIVE` mode and accept that it is later knowledge.

### The marks, and what they change

| Case | Mark on RULE-01 | What the respondent may say (Section 18.2) |
|---|---|---|
| V1, the same question | `BASIS_INCOMPLETE`, field `priorities.favors`: the motive had not yet been shown. Maturity is `OBSERVED`, since one occurrence is left | On the one occasion shown, she went to look by herself. Why is not established |
| V4, the same question | `OUTSIDE_STATED_STATE`: the state the rule was recorded for has ended | That she still checks alone is a hypothesis at most. The answer keeps the contrary family and rests on STATE-02. ABST-01 leaves open whether a new habit has formed |
| V2, something seems wrong at her market stall | None, because XFER-01 covers the market and joins the package | Looking first is a hypothesis with its rival, at D2 and low confidence. That she would hide the fault is not supported |

In each case the answer is narrower. In none is it empty.

### What the closure of RULE-01 contains

The static closure holds 15 of the model's 25 records other than evidence and revision entries: ABST-01, APPR-01, CTR-01, INT-01, KNOW-01, LIMIT-01, LIMIT-02, MOT-01, MOT-03, NOTE-01, PERM-01, REL-01, REL-02, RULE-01, STATE-01. RULE-02 is a stub, because the interaction is unresolved, and 12 evidence entries are hashed. MOT-03 is two steps away: the rule favors MOT-01, and MOT-01 gives way to MOT-03 in fog. A change to MOT-03 or to the scene beneath it therefore changes this rule's digest. LIFE-01, about her tea, is not reached, and a change to it does not.

This model is small and is nearly all about one lamp, so the proportion says nothing about real models. The pilot has to measure that.

## 2. Three modes at V2

| Mode | Records returned | Not returned |
|---|---|---|
| `AS_OF` V2 | ABIL-01, APPR-01, INT-01, LIFE-01, LIMIT-01, MOT-01, MOT-02, NOTE-01, REL-01, RULE-01, RULE-02, STATE-01, VOICE-01, XFER-01 | HIST-01, LIMIT-02, PERM-01, READ-01, and records that begin later |
| `FORECAST` V2 | ABIL-01, APPR-01, LIFE-01, LIMIT-01, MOT-02, NOTE-01, RULE-02 | Also INT-01, MOT-01, REL-01, RULE-01, STATE-01, VOICE-01, XFER-01: each cites, or was closed by, something after V2, or has lost its source rule (XFER-01) |
| `RETROSPECTIVE` V2, seen from V4 | ABIL-01, APPR-01, HIST-01, INT-01, LIFE-01, LIMIT-01, LIMIT-02, MOT-01, MOT-02, NOTE-01, PERM-01, READ-01, REL-01, RULE-01, RULE-02, STATE-01, VOICE-01, XFER-01 | Records whose period does not include V2 |

`FORECAST` loses the main rule, because the V3 repair is part of its evidence, and it loses the state, because a V4 event closed it. The package must then say that the state is not established. That is the price of a stricter filter, and the reason it is not the default.

The retrospective view returns RULE-01 with its fog exception and the profile passage about the bell. Both rest on V4 events, so both are labeled "later than S". The motive's link to MOT-03 is not yet in force at V2, so RULE-01 carries `BASIS_INCOMPLETE` for `MOT-01.yields_to`.

## 3. The same rule in a generated reading form

In package form RULE-01 would sit in `MODEL.yaml`. The renderer would print the authored explanation from Part A unchanged, followed by its fields:

**RULE-01. Checks alone before telling anyone.** When she suspects a fault in the lamp, she goes to look by herself before she tells anyone. [EV-01, EV-03]

| | |
|---|---|
| Applies | STATE-01; lamp-duty; toward general; at or near the landing |
| Trigger | The light changes, or she thinks it may have. |
| Appraisal | If the lamp fails, it is her doing. [source attributed, EV-04] |
| Priorities | Favors she wants the lamp never to fail through her (MOT-01). When: *unknown* (Whether MOT-02 also drives this is not shown) |
| Likely | She walks out and inspects the lamp herself. [EV-01, EV-03] |
| Also plausible | She leaves what she is doing without giving a reason. [EV-03] |
| Unlikely | She first reports a possible fault to Oda. [EV-01, EV-02] |
| Unless | In thick fog, with someone on the water, she rang for help first. [direct observation, EV-11] |
| Known error | Once she worked on alone until she was hurt. [direct observation, EV-08] |
| Rival explanation | She is simply following an apprentice's routine. It would differ in this: She would report as soon as she had looked, whatever she found. What would decide: A fault she cannot mend, with Oda close by. [EV-01] |
| Would count against it | She suspects a fault and tells someone before looking. |
| Maturity | recurs, not tested (`CANDIDATE_POLICY`) |
| Confidence | high for a close variant (D1), going to look herself; moderate for a close variant (D1), telling no one first; low for a new situation in the same world (D2) (Duties other than the lamp are not shown) |
| Evidence | EV-01, EV-03, EV-08, EV-14; against: EV-11 |

The generated file would open with front matter that repeats the quartet and adds:

```text
ucrm_schema_version: "ucrm/1.0"
ucrm_conformance: NATIVE
ucrm_conformance_checked_by: MANUAL
ucrm_renderer: none approved yet
ucrm_model_digest: 068ebaa4fa7b0ad94ab9975772bf74cc656817410a2a88c646608773c9ddc23a
```

## 4. A substantive revision

Version 1.0 of RULE-02 said that she "tells people that things are fine before she knows". The passage shows one listener, once.

| | |
|---|---|
| Kind | `NARROWED` (REV-02) |
| ID | Kept: the same scene and the same response, within narrower bounds |
| Claim transition | `DOWNGRADE` |
| Records sharing the evidence | MOT-02 lowered to `HYPOTHESIS`; VOICE-01 and INT-01 checked and unchanged |
| Earlier results | Any result for RULE-02 becomes `HISTORICAL`. So does one for RULE-01, whose closure includes RULE-02 as a stub. A result for LIFE-01 would be `CARRIED`, since nothing it depends on changed. A structural result never carries |

The fourth row is the one that is easy to skip. If only RULE-02 had been edited, MOT-02 would still have claimed the broader motive from the same scene.

## 5. Validation records

The first record is real. It reports what the prototype did to this page, and nothing more.

```yaml
- id: VAL-01
  layer: STRUCTURAL
  method: Disposable prototype, not an approved tool
  target:
    model_id: SYNTH_MIO_THROUGH_V4
    model_version: "1.1"
    commit: {absent: NOT_APPLICABLE, note: Checked before publication}
    file_digest: {absent: NOT_APPLICABLE, note: This page cannot contain its own digest. A real record is kept in the validation home}
    model_digest: 068ebaa4fa7b0ad94ab9975772bf74cc656817410a2a88c646608773c9ddc23a
    bound_to: [FILE]
    records: WHOLE_MODEL
  performed_by: {role: Specification author, relation: AUTHOR, had_seen: Everything}
  result: 41 records loaded, no errors
  validity: VALID
  limitations: Shows that the page is well-formed. Says nothing about whether the model is any good.
```

The second shows the shape of an operational record. **No such test was run**, so the result fields are left empty.

```yaml
- id: VAL-02
  layer: OPERATIONAL
  method: MACRP_TEST_B
  target:
    model_id: SYNTH_MIO_THROUGH_V4
    model_version: "1.1"
    commit: <full commit>
    file_digest: <digest>
    model_digest: 068ebaa4fa7b0ad94ab9975772bf74cc656817410a2a88c646608773c9ddc23a
    bound_to: [CLOSURE]
    records:
      - {id: RULE-01, closure_digest: 428c6a461d83be619cb6f35e92a4c100ea33a2985a3deed933b7c930f04fe9e4, maturity: CANDIDATE_POLICY}
      - <the same for each other starting record>
  delivery:
    contract: ucrm-retrieval/1.0
    assembler: <name and version, or BY_HAND>
    query: AS_OF V2 with PERSON-ren
    starting_records: [RULE-01, STATE-01, REL-01, VOICE-01]
    passages_digest: 478f635185110b66db93cb673e0143d7c68d5f4fc928826903dca4d4883a6bfb
    package_digest: <digest of the delivered text>
    delivered_text: <path and commit>
  performed_by: {role: <judge>, relation: NON_AUTHOR, had_seen: <inputs>}
  exposure: {outcome: NO_GROUND_TRUTH, latent: EXCLUDED_BY_DESIGN, probe: <value>}
  question: <link to the frozen question. Each delivery of a pair has its own record>
  result: <judgment in words>
  calibration: <value>
  validity: <value>
  scope: <what was sampled>
  exclusions: <what was left out>
  limitations: <what the result cannot show>
  record: <path, commit, anchor>
```
