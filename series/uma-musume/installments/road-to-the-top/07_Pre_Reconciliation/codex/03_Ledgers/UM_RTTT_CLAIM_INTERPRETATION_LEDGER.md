---
title: "ROAD TO THE TOP — Codex claims and interpretations"
artifact_id: UM_RTTT_CLAIM_INTERPRETATION_LEDGER_CX
artifact_type: claim_interpretation_ledger
series: uma-musume
installment: road-to-the-top
generation: V1
team_owner: codex
team_namespace: CX
schema_only: false
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: false
created: 2026-12-04
version: "1.1"
analytical_basis_commit: d0a35726dd0662b13cb68d8efc002166bec87afd
source_boundary: "RTTT_FILM_BD only; bounded TEXT/STILL observations and interpretations; no accepted canonical records"
stage_state: INTERNALLY_RECONCILED_WITH_REQUIRED_GAPS
---

# Populated local claims

Twenty bounded claim records; zero canonical accepted interpretations. These formulations integrate independently frozen original contributions. Distinct critical review is complete; final internal dispositions are recorded separately and must be read with each record. Agreement is not additional primary evidence. Every record inherits the source/lineage envelope below and the linked evidence ledger’s per-observation clocks/cues/hashes.

```json
{
  "source_unit": "RTTT_FILM_BD",
  "source_id": "UM-RTTT-2024-FILM-BD-W01",
  "source_sha256": "6c4a9bae6c515790f3ce00b95b982d82700a7749d5f31c289825a0fcccf0bd5f",
  "edition": "SUPPLIED_BLU_RAY_THEATRICAL_FILM",
  "selected_streams": {
    "video": 0,
    "audio": 1,
    "subtitle": 2
  },
  "source_clock": "SOURCE_PRESENTATION_TIME_ZERO",
  "analytical_basis_commit": "d0a35726dd0662b13cb68d8efc002166bec87afd",
  "japanese_language_witness_ref": "literal-pgs-ocr-cues.json sha256:48ab87f073caa5164730c14b5db5a86196200d91f3a064c582f41fc45b2c2f1a; original PGS selectively checked",
  "capability_receipt_ref": "05_Run_State operational source/coverage records; original frozen contributions",
  "clock_mapping_ref": "original-PTS ordinal map ad8b4be49e9539d48665907b6bb5ecdfe1f3decee6a24b637d19605be863fb12; selected JPEG clock nominal; no pixel equivalence certification",
  "inspection_coverage_ref": "UM_RTTT_CX_P_OBSERVATION_FREEZE.json and attributed L/V/R originals",
  "canonical_acceptance": "PENDING_CROSS_MODEL_RECONCILIATION",
  "later_reconciliation_mapping_ref": "UNASSIGNED",
  "record_state": "DRAFT",
  "team_review_state": "QUALIFIED",
  "record_revision": 1,
  "author_role": "CX-P principal/integrator; post-independent-freeze internal integration",
  "critical_review_and_reconciliation_ref": "06_Review/UM_RTTT_CX_INTERNAL_RECONCILIATION.md",
  "observed_audio_details": "NOT_INSPECTED",
  "external_context_ids": [],
  "source_limitations": [
    "No native audio or synchronized continuous AV",
    "OCR not globally authenticated",
    "Selected stills do not establish movement or duration",
    "Character statement is not objective truth of its content"
  ]
}
```

```json
{
  "claim_id": "RTTT-BD-CX-CLM0001",
  "claim_version": 1,
  "proposition": "The film distinguishes relational support from a felt debt that can make one’s own desire illegitimate.",
  "epistemic_state": "GROUNDED_INTERPRETATION",
  "scope": "Whole RTTT_FILM_BD with local temporal/knowledge limits in supporting records",
  "supporting_observation_ids": [
    "RTTT-BD-CX-OBS0113",
    "RTTT-BD-CX-OBS0115",
    "RTTT-BD-CX-OBS0127",
    "RTTT-BD-CX-OBS0129",
    "RTTT-BD-CX-OBS0130",
    "RTTT-BD-CX-OBS0136",
    "RTTT-BD-CX-OBS0138",
    "RTTT-BD-CX-OBS0140",
    "RTTT-BD-CX-OBS0148",
    "RTTT-BD-CX-OBS0150"
  ],
  "reasoning_from_observation_to_interpretation": "The film distinguishes relational support from a felt debt that can make one’s own desire illegitimate. Source-specific argument and event order are developed in 01_Readings/UM_RTTT_CX_INTEGRATED_FILM_READING.md.",
  "counterevidence_and_rival": "The final win also fulfills sporting ambition; not all support is benignly received.",
  "strongest_alternative_readings": [
    "A conventional perseverance sports plot explains the result but not the opening win, distressed winner and post-recovery loss."
  ],
  "disconfirmation_test": "Test each runner separately and retain actual victory hopes; no universal doctrine inferred.",
  "confidence": "HIGH",
  "confidence_scope": "HIGH_FOR_TEXTUAL_DRAMATIC_ARGUMENT",
  "confidence_rationale": "Bounded convergence of checked source wording and attributed still observations; independence preserved, votes do not certify truth.",
  "shared_research_question_ids": [
    "RTTT-HYP0001",
    "RTTT-HYP0002",
    "RTTT-HYP0003",
    "RTTT-HYP0005",
    "RTTT-HYP0010",
    "RTTT-HYP0019",
    "RTTT-HYP0021"
  ],
  "independent_contribution_refs": [
    "P frozen17captures",
    "L full independent language/character contribution",
    "V full independent form/racing contribution",
    "R independent diagnostic observations"
  ],
  "critical_review_ref": "06_Review/UM_RTTT_CX_CRITICAL_REVIEW.md; internal reconciliation item map",
  "integrator_disposition_and_reason": "ADOPT_QUALIFIED for supported TEXT/STILL scope; distinct critic and integrator dispositions preserve rivals, corrections and required missing-channel obligations. CLM0020 remains OPEN for stronger AV completion.",
  "current_transition": "PRESERVE",
  "missing_evidence_and_channel_obligations": [
    "Qualified sound/voice/music and continuous AV for stronger performance/temporal assertions; see required queue"
  ],
  "affected_film_reading_or_synthesis_paths": [
    "01_Readings/UM_RTTT_CX_INTEGRATED_FILM_READING.md"
  ],
  "record_state": "DRAFT",
  "canonical_acceptance": "PENDING_CROSS_MODEL_RECONCILIATION",
  "team_review_state": "QUALIFIED"
}
```

```json
{
  "claim_id": "RTTT-BD-CX-CLM0002",
  "claim_version": 1,
  "proposition": "Top Road’s opening victory prevents describing her as an athlete who has never won.",
  "epistemic_state": "GROUNDED_INTERPRETATION",
  "scope": "Whole RTTT_FILM_BD with local temporal/knowledge limits in supporting records",
  "supporting_observation_ids": [
    "RTTT-BD-CX-OBS0114",
    "RTTT-BD-CX-OBS0120",
    "RTTT-BD-CX-OBS0126",
    "RTTT-BD-CX-OBS0128",
    "RTTT-BD-CX-OBS0140",
    "RTTT-BD-CX-OBS0149"
  ],
  "reasoning_from_observation_to_interpretation": "Top Road’s opening victory prevents describing her as an athlete who has never won. Source-specific argument and event order are developed in 01_Readings/UM_RTTT_CX_INTEGRATED_FILM_READING.md.",
  "counterevidence_and_rival": "The later first classic title remains a real unmet ambition.",
  "strongest_alternative_readings": [
    "A first-classic-victory arc is valid if distinguished from first-ever victory."
  ],
  "disconfirmation_test": "Disconfirm only with source identification error; history does not bind the film.",
  "confidence": "HIGH",
  "confidence_scope": "HIGH",
  "confidence_rationale": "Bounded convergence of checked source wording and attributed still observations; independence preserved, votes do not certify truth.",
  "shared_research_question_ids": [
    "RTTT-HYP0002",
    "RTTT-HYP0004",
    "RTTT-HYP0019"
  ],
  "independent_contribution_refs": [
    "P frozen17captures",
    "L full independent language/character contribution",
    "V full independent form/racing contribution",
    "R independent diagnostic observations"
  ],
  "critical_review_ref": "06_Review/UM_RTTT_CX_CRITICAL_REVIEW.md; internal reconciliation item map",
  "integrator_disposition_and_reason": "ADOPT_QUALIFIED for supported TEXT/STILL scope; distinct critic and integrator dispositions preserve rivals, corrections and required missing-channel obligations. CLM0020 remains OPEN for stronger AV completion.",
  "current_transition": "PRESERVE",
  "missing_evidence_and_channel_obligations": [
    "Qualified sound/voice/music and continuous AV for stronger performance/temporal assertions; see required queue"
  ],
  "affected_film_reading_or_synthesis_paths": [
    "01_Readings/UM_RTTT_CX_INTEGRATED_FILM_READING.md"
  ],
  "record_state": "DRAFT",
  "canonical_acceptance": "PENDING_CROSS_MODEL_RECONCILIATION",
  "team_review_state": "QUALIFIED"
}
```

```json
{
  "claim_id": "RTTT-BD-CX-CLM0003",
  "claim_version": 1,
  "proposition": "Top Road’s useful ordinary conduct and adaptive courtesy distinguish her beyond a victory/effort emblem.",
  "epistemic_state": "GROUNDED_INTERPRETATION",
  "scope": "Whole RTTT_FILM_BD with local temporal/knowledge limits in supporting records",
  "supporting_observation_ids": [
    "RTTT-BD-CX-OBS0115",
    "RTTT-BD-CX-OBS0116",
    "RTTT-BD-CX-OBS0117",
    "RTTT-BD-CX-OBS0132",
    "RTTT-BD-CX-OBS0135"
  ],
  "reasoning_from_observation_to_interpretation": "Top Road’s useful ordinary conduct and adaptive courtesy distinguish her beyond a victory/effort emblem. Source-specific argument and event order are developed in 01_Readings/UM_RTTT_CX_INTEGRATED_FILM_READING.md.",
  "counterevidence_and_rival": "A helpful act does not establish inability to refuse; role expectations also explain courtesy.",
  "strongest_alternative_readings": [
    "Situational school/coaching norms rather than a pervasive helping trait."
  ],
  "disconfirmation_test": "Seek contextual variation, refusal and address-specific forms; preserve one-act limits.",
  "confidence": "MODERATE",
  "confidence_scope": "MODERATE_FOR_GENERALIZATION_HIGH_FOR_ACTS",
  "confidence_rationale": "Bounded convergence of checked source wording and attributed still observations; independence preserved, votes do not certify truth.",
  "shared_research_question_ids": [
    "RTTT-HYP0003",
    "RTTT-HYP0023"
  ],
  "independent_contribution_refs": [
    "P frozen17captures",
    "L full independent language/character contribution",
    "V full independent form/racing contribution",
    "R independent diagnostic observations"
  ],
  "critical_review_ref": "06_Review/UM_RTTT_CX_CRITICAL_REVIEW.md; internal reconciliation item map",
  "integrator_disposition_and_reason": "ADOPT_QUALIFIED for supported TEXT/STILL scope; distinct critic and integrator dispositions preserve rivals, corrections and required missing-channel obligations. CLM0020 remains OPEN for stronger AV completion.",
  "current_transition": "PRESERVE",
  "missing_evidence_and_channel_obligations": [
    "Qualified sound/voice/music and continuous AV for stronger performance/temporal assertions; see required queue"
  ],
  "affected_film_reading_or_synthesis_paths": [
    "01_Readings/UM_RTTT_CX_INTEGRATED_FILM_READING.md"
  ],
  "record_state": "DRAFT",
  "canonical_acceptance": "PENDING_CROSS_MODEL_RECONCILIATION",
  "team_review_state": "QUALIFIED"
}
```

```json
{
  "claim_id": "RTTT-BD-CX-CLM0004",
  "claim_version": 1,
  "proposition": "Top Road’s felt requirement to repay support exceeds what particular supporters and Okita explicitly demand.",
  "epistemic_state": "GROUNDED_INTERPRETATION",
  "scope": "Whole RTTT_FILM_BD with local temporal/knowledge limits in supporting records",
  "supporting_observation_ids": [
    "RTTT-BD-CX-OBS0115",
    "RTTT-BD-CX-OBS0121",
    "RTTT-BD-CX-OBS0131",
    "RTTT-BD-CX-OBS0132",
    "RTTT-BD-CX-OBS0136",
    "RTTT-BD-CX-OBS0138",
    "RTTT-BD-CX-OBS0153"
  ],
  "reasoning_from_observation_to_interpretation": "Top Road’s felt requirement to repay support exceeds what particular supporters and Okita explicitly demand. Source-specific argument and event order are developed in 01_Readings/UM_RTTT_CX_INTEGRATED_FILM_READING.md.",
  "counterevidence_and_rival": "Actual absolute win predictions exist and can pressure; she desires titles herself.",
  "strongest_alternative_readings": [
    "A wholly external coercion account or an unrelated slump alone."
  ],
  "disconfirmation_test": "Compare her self-judgment with rest instructions, voluntary banner and regard after defeat.",
  "confidence": "HIGH",
  "confidence_scope": "HIGH_WITH_NAMED_INTERLOCUTOR_SCOPE",
  "confidence_rationale": "Bounded convergence of checked source wording and attributed still observations; independence preserved, votes do not certify truth.",
  "shared_research_question_ids": [
    "RTTT-HYP0003",
    "RTTT-HYP0004"
  ],
  "independent_contribution_refs": [
    "P frozen17captures",
    "L full independent language/character contribution",
    "V full independent form/racing contribution",
    "R independent diagnostic observations"
  ],
  "critical_review_ref": "06_Review/UM_RTTT_CX_CRITICAL_REVIEW.md; internal reconciliation item map",
  "integrator_disposition_and_reason": "ADOPT_QUALIFIED for supported TEXT/STILL scope; distinct critic and integrator dispositions preserve rivals, corrections and required missing-channel obligations. CLM0020 remains OPEN for stronger AV completion.",
  "current_transition": "PRESERVE",
  "missing_evidence_and_channel_obligations": [
    "Qualified sound/voice/music and continuous AV for stronger performance/temporal assertions; see required queue"
  ],
  "affected_film_reading_or_synthesis_paths": [
    "01_Readings/UM_RTTT_CX_INTEGRATED_FILM_READING.md"
  ],
  "record_state": "DRAFT",
  "canonical_acceptance": "PENDING_CROSS_MODEL_RECONCILIATION",
  "team_review_state": "QUALIFIED"
}
```

```json
{
  "claim_id": "RTTT-BD-CX-CLM0005",
  "claim_version": 1,
  "proposition": "Okita offers support through losing and explains his wish to support through identity and persistence.",
  "epistemic_state": "GROUNDED_INTERPRETATION",
  "scope": "Whole RTTT_FILM_BD with local temporal/knowledge limits in supporting records",
  "supporting_observation_ids": [
    "RTTT-BD-CX-OBS0117",
    "RTTT-BD-CX-OBS0129",
    "RTTT-BD-CX-OBS0136",
    "RTTT-BD-CX-OBS0137",
    "RTTT-BD-CX-OBS0154",
    "RTTT-BD-CX-OBS0155"
  ],
  "reasoning_from_observation_to_interpretation": "Okita offers support through losing and explains his wish to support through identity and persistence. Source-specific argument and event order are developed in 01_Readings/UM_RTTT_CX_INTEGRATED_FILM_READING.md.",
  "counterevidence_and_rival": "Neither unrestricted approval of every future choice nor threatened withdrawal if she stops is established; causal explanation is not an explicit eligibility condition.",
  "strongest_alternative_readings": [
    "Unconditional acceptance in all possible conduct, or simple authoritarian pressure."
  ],
  "disconfirmation_test": "Do not infer hidden withdrawal; keep identity and persistence clauses together.",
  "confidence": "HIGH",
  "confidence_scope": "HIGH_FOR_QUALIFIED_TEXTUAL_ACCOUNT",
  "confidence_rationale": "Bounded convergence of checked source wording and attributed still observations; independence preserved, votes do not certify truth.",
  "shared_research_question_ids": [
    "RTTT-HYP0003",
    "RTTT-HYP0004",
    "RTTT-HYP0009"
  ],
  "independent_contribution_refs": [
    "P frozen17captures",
    "L full independent language/character contribution",
    "V full independent form/racing contribution",
    "R independent diagnostic observations"
  ],
  "critical_review_ref": "06_Review/UM_RTTT_CX_CRITICAL_REVIEW.md; internal reconciliation item map",
  "integrator_disposition_and_reason": "ADOPT_QUALIFIED for supported TEXT/STILL scope; distinct critic and integrator dispositions preserve rivals, corrections and required missing-channel obligations. CLM0020 remains OPEN for stronger AV completion.",
  "current_transition": "PRESERVE",
  "missing_evidence_and_channel_obligations": [
    "Qualified sound/voice/music and continuous AV for stronger performance/temporal assertions; see required queue"
  ],
  "affected_film_reading_or_synthesis_paths": [
    "01_Readings/UM_RTTT_CX_INTEGRATED_FILM_READING.md"
  ],
  "record_state": "DRAFT",
  "canonical_acceptance": "PENDING_CROSS_MODEL_RECONCILIATION",
  "team_review_state": "QUALIFIED"
}
```

```json
{
  "claim_id": "RTTT-BD-CX-CLM0006",
  "claim_version": 1,
  "proposition": "Top Road’s changed response to an intervening loss is evidence of development before the culminating win.",
  "epistemic_state": "GROUNDED_INTERPRETATION",
  "scope": "Whole RTTT_FILM_BD with local temporal/knowledge limits in supporting records",
  "supporting_observation_ids": [
    "RTTT-BD-CX-OBS0138",
    "RTTT-BD-CX-OBS0140",
    "RTTT-BD-CX-OBS0149"
  ],
  "reasoning_from_observation_to_interpretation": "Top Road’s changed response to an intervening loss is evidence of development before the culminating win. Source-specific argument and event order are developed in 01_Readings/UM_RTTT_CX_INTEGRATED_FILM_READING.md.",
  "counterevidence_and_rival": "Frustration persists; no permanent cure or single causal intervention proven.",
  "strongest_alternative_readings": [
    "Recovery only exists because she later wins."
  ],
  "disconfirmation_test": "Test GII aftermath against Derby aftermath; reject immediate moral-cure-to-win causality.",
  "confidence": "HIGH",
  "confidence_scope": "HIGH_FOR_LOCAL_CHANGE",
  "confidence_rationale": "Bounded convergence of checked source wording and attributed still observations; independence preserved, votes do not certify truth.",
  "shared_research_question_ids": [
    "RTTT-HYP0002",
    "RTTT-HYP0003",
    "RTTT-HYP0004",
    "RTTT-HYP0019"
  ],
  "independent_contribution_refs": [
    "P frozen17captures",
    "L full independent language/character contribution",
    "V full independent form/racing contribution",
    "R independent diagnostic observations"
  ],
  "critical_review_ref": "06_Review/UM_RTTT_CX_CRITICAL_REVIEW.md; internal reconciliation item map",
  "integrator_disposition_and_reason": "ADOPT_QUALIFIED for supported TEXT/STILL scope; distinct critic and integrator dispositions preserve rivals, corrections and required missing-channel obligations. CLM0020 remains OPEN for stronger AV completion.",
  "current_transition": "PRESERVE",
  "missing_evidence_and_channel_obligations": [
    "Qualified sound/voice/music and continuous AV for stronger performance/temporal assertions; see required queue"
  ],
  "affected_film_reading_or_synthesis_paths": [
    "01_Readings/UM_RTTT_CX_INTEGRATED_FILM_READING.md"
  ],
  "record_state": "DRAFT",
  "canonical_acceptance": "PENDING_CROSS_MODEL_RECONCILIATION",
  "team_review_state": "QUALIFIED"
}
```

```json
{
  "claim_id": "RTTT-BD-CX-CLM0007",
  "claim_version": 1,
  "proposition": "Top Road appropriates personally recognizable running through consultation and timing, not rejection of all tactics or others.",
  "epistemic_state": "GROUNDED_INTERPRETATION",
  "scope": "Whole RTTT_FILM_BD with local temporal/knowledge limits in supporting records",
  "supporting_observation_ids": [
    "RTTT-BD-CX-OBS0141",
    "RTTT-BD-CX-OBS0142",
    "RTTT-BD-CX-OBS0145",
    "RTTT-BD-CX-OBS0147",
    "RTTT-BD-CX-OBS0149"
  ],
  "reasoning_from_observation_to_interpretation": "Top Road appropriates personally recognizable running through consultation and timing, not rejection of all tactics or others. Source-specific argument and event order are developed in 01_Readings/UM_RTTT_CX_INTEGRATED_FILM_READING.md.",
  "counterevidence_and_rival": "Okita’s alternative is reasoned; preferred style is not universally optimal.",
  "strongest_alternative_readings": [
    "Anti-tactical purity or passive compliance; either erases explicit negotiation."
  ],
  "disconfirmation_test": "Continuous race execution remains REQUIRED before biomechanical/tactical-success claims.",
  "confidence": "HIGH",
  "confidence_scope": "HIGH_FOR_DECLARED_CHOICE_MODERATE_FOR_FUNCTION",
  "confidence_rationale": "Bounded convergence of checked source wording and attributed still observations; independence preserved, votes do not certify truth.",
  "shared_research_question_ids": [
    "RTTT-HYP0001",
    "RTTT-HYP0002",
    "RTTT-HYP0012",
    "RTTT-HYP0019"
  ],
  "independent_contribution_refs": [
    "P frozen17captures",
    "L full independent language/character contribution",
    "V full independent form/racing contribution",
    "R independent diagnostic observations"
  ],
  "critical_review_ref": "06_Review/UM_RTTT_CX_CRITICAL_REVIEW.md; internal reconciliation item map",
  "integrator_disposition_and_reason": "ADOPT_QUALIFIED for supported TEXT/STILL scope; distinct critic and integrator dispositions preserve rivals, corrections and required missing-channel obligations. CLM0020 remains OPEN for stronger AV completion.",
  "current_transition": "PRESERVE",
  "missing_evidence_and_channel_obligations": [
    "Qualified sound/voice/music and continuous AV for stronger performance/temporal assertions; see required queue"
  ],
  "affected_film_reading_or_synthesis_paths": [
    "01_Readings/UM_RTTT_CX_INTEGRATED_FILM_READING.md"
  ],
  "record_state": "DRAFT",
  "canonical_acceptance": "PENDING_CROSS_MODEL_RECONCILIATION",
  "team_review_state": "QUALIFIED"
}
```

```json
{
  "claim_id": "RTTT-BD-CX-CLM0008",
  "claim_version": 1,
  "proposition": "Vega’s debt/sacrifice account is her represented certainty, not objective culpability or prenatal consent.",
  "epistemic_state": "GROUNDED_INTERPRETATION",
  "scope": "Whole RTTT_FILM_BD with local temporal/knowledge limits in supporting records",
  "supporting_observation_ids": [
    "RTTT-BD-CX-OBS0119",
    "RTTT-BD-CX-OBS0123",
    "RTTT-BD-CX-OBS0139"
  ],
  "reasoning_from_observation_to_interpretation": "Vega’s debt/sacrifice account is her represented certainty, not objective culpability or prenatal consent. Source-specific argument and event order are developed in 01_Readings/UM_RTTT_CX_INTEGRATED_FILM_READING.md.",
  "counterevidence_and_rival": "Stylized imagery gives the absent-other relation force; ontology cannot be dismissed.",
  "strongest_alternative_readings": [
    "A literal metaphysical world-rule or an externally imposed debt."
  ],
  "disconfirmation_test": "Seek explicit independent narrator confirmation; do not import franchise history or diagnosis.",
  "confidence": "HIGH",
  "confidence_scope": "HIGH_FOR_EPISTEMIC_BOUNDARY",
  "confidence_rationale": "Bounded convergence of checked source wording and attributed still observations; independence preserved, votes do not certify truth.",
  "shared_research_question_ids": [
    "RTTT-HYP0005",
    "RTTT-HYP0006",
    "RTTT-HYP0019"
  ],
  "independent_contribution_refs": [
    "P frozen17captures",
    "L full independent language/character contribution",
    "V full independent form/racing contribution",
    "R independent diagnostic observations"
  ],
  "critical_review_ref": "06_Review/UM_RTTT_CX_CRITICAL_REVIEW.md; internal reconciliation item map",
  "integrator_disposition_and_reason": "ADOPT_QUALIFIED for supported TEXT/STILL scope; distinct critic and integrator dispositions preserve rivals, corrections and required missing-channel obligations. CLM0020 remains OPEN for stronger AV completion.",
  "current_transition": "PRESERVE",
  "missing_evidence_and_channel_obligations": [
    "Qualified sound/voice/music and continuous AV for stronger performance/temporal assertions; see required queue"
  ],
  "affected_film_reading_or_synthesis_paths": [
    "01_Readings/UM_RTTT_CX_INTEGRATED_FILM_READING.md"
  ],
  "record_state": "DRAFT",
  "canonical_acceptance": "PENDING_CROSS_MODEL_RECONCILIATION",
  "team_review_state": "QUALIFIED"
}
```

```json
{
  "claim_id": "RTTT-BD-CX-CLM0009",
  "claim_version": 1,
  "proposition": "Vega experiences actual pleasure and particular rival-directed desire alongside atonement.",
  "epistemic_state": "GROUNDED_INTERPRETATION",
  "scope": "Whole RTTT_FILM_BD with local temporal/knowledge limits in supporting records",
  "supporting_observation_ids": [
    "RTTT-BD-CX-OBS0124",
    "RTTT-BD-CX-OBS0127",
    "RTTT-BD-CX-OBS0130",
    "RTTT-BD-CX-OBS0148"
  ],
  "reasoning_from_observation_to_interpretation": "Vega experiences actual pleasure and particular rival-directed desire alongside atonement. Source-specific argument and event order are developed in 01_Readings/UM_RTTT_CX_INTEGRATED_FILM_READING.md.",
  "counterevidence_and_rival": "Joy is later recoded as guilt; not an irreversible conversion.",
  "strongest_alternative_readings": [
    "She is incapable of enjoying racing, or winning automatically liberates her."
  ],
  "disconfirmation_test": "Compare must/want wording with postwin self-report and late wish to run.",
  "confidence": "HIGH",
  "confidence_scope": "HIGH",
  "confidence_rationale": "Bounded convergence of checked source wording and attributed still observations; independence preserved, votes do not certify truth.",
  "shared_research_question_ids": [
    "RTTT-HYP0001",
    "RTTT-HYP0002",
    "RTTT-HYP0005",
    "RTTT-HYP0007",
    "RTTT-HYP0010"
  ],
  "independent_contribution_refs": [
    "P frozen17captures",
    "L full independent language/character contribution",
    "V full independent form/racing contribution",
    "R independent diagnostic observations"
  ],
  "critical_review_ref": "06_Review/UM_RTTT_CX_CRITICAL_REVIEW.md; internal reconciliation item map",
  "integrator_disposition_and_reason": "ADOPT_QUALIFIED for supported TEXT/STILL scope; distinct critic and integrator dispositions preserve rivals, corrections and required missing-channel obligations. CLM0020 remains OPEN for stronger AV completion.",
  "current_transition": "PRESERVE",
  "missing_evidence_and_channel_obligations": [
    "Qualified sound/voice/music and continuous AV for stronger performance/temporal assertions; see required queue"
  ],
  "affected_film_reading_or_synthesis_paths": [
    "01_Readings/UM_RTTT_CX_INTEGRATED_FILM_READING.md"
  ],
  "record_state": "DRAFT",
  "canonical_acceptance": "PENDING_CROSS_MODEL_RECONCILIATION",
  "team_review_state": "QUALIFIED"
}
```

```json
{
  "claim_id": "RTTT-BD-CX-CLM0010",
  "claim_version": 1,
  "proposition": "Sister-labelled approval differs from Vega’s punitive interpretation of an unfinished leg deadline.",
  "epistemic_state": "GROUNDED_INTERPRETATION",
  "scope": "Whole RTTT_FILM_BD with local temporal/knowledge limits in supporting records",
  "supporting_observation_ids": [
    "RTTT-BD-CX-OBS0134",
    "RTTT-BD-CX-OBS0139",
    "RTTT-BD-CX-OBS0148",
    "RTTT-BD-CX-OBS0159",
    "RTTT-BD-CX-OBS0160"
  ],
  "reasoning_from_observation_to_interpretation": "Sister-labelled approval differs from Vega’s punitive interpretation of an unfinished leg deadline. Source-specific argument and event order are developed in 01_Readings/UM_RTTT_CX_INTEGRATED_FILM_READING.md.",
  "counterevidence_and_rival": "Pain remains real as self-report; negative exam does not diagnose or disprove it.",
  "strongest_alternative_readings": [
    "The sister simply demands self-destruction; or the scene proves medical cure."
  ],
  "disconfirmation_test": "Qualified AV needed for voice/overlap/ontology claims; preserve actual positive wording.",
  "confidence": "HIGH",
  "confidence_scope": "HIGH_FOR_WORDING_OPEN_FOR_ONTOLOGY",
  "confidence_rationale": "Bounded convergence of checked source wording and attributed still observations; independence preserved, votes do not certify truth.",
  "shared_research_question_ids": [
    "RTTT-HYP0005",
    "RTTT-HYP0006",
    "RTTT-HYP0014",
    "RTTT-HYP0019"
  ],
  "independent_contribution_refs": [
    "P frozen17captures",
    "L full independent language/character contribution",
    "V full independent form/racing contribution",
    "R independent diagnostic observations"
  ],
  "critical_review_ref": "06_Review/UM_RTTT_CX_CRITICAL_REVIEW.md; internal reconciliation item map",
  "integrator_disposition_and_reason": "ADOPT_QUALIFIED for supported TEXT/STILL scope; distinct critic and integrator dispositions preserve rivals, corrections and required missing-channel obligations. CLM0020 remains OPEN for stronger AV completion.",
  "current_transition": "PRESERVE",
  "missing_evidence_and_channel_obligations": [
    "Qualified sound/voice/music and continuous AV for stronger performance/temporal assertions; see required queue"
  ],
  "affected_film_reading_or_synthesis_paths": [
    "01_Readings/UM_RTTT_CX_INTEGRATED_FILM_READING.md"
  ],
  "record_state": "DRAFT",
  "canonical_acceptance": "PENDING_CROSS_MODEL_RECONCILIATION",
  "team_review_state": "QUALIFIED"
}
```

```json
{
  "claim_id": "RTTT-BD-CX-CLM0011",
  "claim_version": 1,
  "proposition": "Vega’s exit permits continuing races and remembered love to coexist without proving permanent healing.",
  "epistemic_state": "GROUNDED_INTERPRETATION",
  "scope": "Whole RTTT_FILM_BD with local temporal/knowledge limits in supporting records",
  "supporting_observation_ids": [
    "RTTT-BD-CX-OBS0148",
    "RTTT-BD-CX-OBS0150",
    "RTTT-BD-CX-OBS0160",
    "RTTT-BD-CX-OBS0161"
  ],
  "reasoning_from_observation_to_interpretation": "Vega’s exit permits continuing races and remembered love to coexist without proving permanent healing. Source-specific argument and event order are developed in 01_Readings/UM_RTTT_CX_INTEGRATED_FILM_READING.md.",
  "counterevidence_and_rival": "Address to sister remains; exact physical fate transaction is unresolved.",
  "strongest_alternative_readings": [
    "Recovery requires forgetting or is objectively repaired injury."
  ],
  "disconfirmation_test": "Track later gratitude/continuation; no later source or clinical prognosis imported.",
  "confidence": "MODERATE",
  "confidence_scope": "MODERATE_TO_HIGH_FOR_LOCAL_EXIT",
  "confidence_rationale": "Bounded convergence of checked source wording and attributed still observations; independence preserved, votes do not certify truth.",
  "shared_research_question_ids": [
    "RTTT-HYP0005",
    "RTTT-HYP0006",
    "RTTT-HYP0007"
  ],
  "independent_contribution_refs": [
    "P frozen17captures",
    "L full independent language/character contribution",
    "V full independent form/racing contribution",
    "R independent diagnostic observations"
  ],
  "critical_review_ref": "06_Review/UM_RTTT_CX_CRITICAL_REVIEW.md; internal reconciliation item map",
  "integrator_disposition_and_reason": "ADOPT_QUALIFIED for supported TEXT/STILL scope; distinct critic and integrator dispositions preserve rivals, corrections and required missing-channel obligations. CLM0020 remains OPEN for stronger AV completion.",
  "current_transition": "PRESERVE",
  "missing_evidence_and_channel_obligations": [
    "Qualified sound/voice/music and continuous AV for stronger performance/temporal assertions; see required queue"
  ],
  "affected_film_reading_or_synthesis_paths": [
    "01_Readings/UM_RTTT_CX_INTEGRATED_FILM_READING.md"
  ],
  "record_state": "DRAFT",
  "canonical_acceptance": "PENDING_CROSS_MODEL_RECONCILIATION",
  "team_review_state": "QUALIFIED"
}
```

```json
{
  "claim_id": "RTTT-BD-CX-CLM0012",
  "claim_version": 1,
  "proposition": "Opera O’s theatrical ambition includes practical consideration and worthy rivals without requiring a concealed wound.",
  "epistemic_state": "GROUNDED_INTERPRETATION",
  "scope": "Whole RTTT_FILM_BD with local temporal/knowledge limits in supporting records",
  "supporting_observation_ids": [
    "RTTT-BD-CX-OBS0118",
    "RTTT-BD-CX-OBS0122",
    "RTTT-BD-CX-OBS0142",
    "RTTT-BD-CX-OBS0146",
    "RTTT-BD-CX-OBS0150"
  ],
  "reasoning_from_observation_to_interpretation": "Opera O’s theatrical ambition includes practical consideration and worthy rivals without requiring a concealed wound. Source-specific argument and event order are developed in 01_Readings/UM_RTTT_CX_INTEGRATED_FILM_READING.md.",
  "counterevidence_and_rival": "Self-display/comedy and competitive interest remain; fatigue is not doubt. The private nighttime disturbance is a real counterexample to effortless invulnerability (P:0022; L:0053-L; CS0008-L), with cause and dream content unresolved.",
  "strongest_alternative_readings": [
    "Invulnerable self-sufficient narcissism or secret insecurity as necessary explanation."
  ],
  "disconfirmation_test": "Retain explicit denial of doubt; compare ordinary acts and addressed future for Doto.",
  "confidence": "HIGH",
  "confidence_scope": "HIGH_FOR_BEHAVIOR_MODERATE_FOR_FUNCTION",
  "confidence_rationale": "Bounded convergence of checked source wording and attributed still observations; independence preserved, votes do not certify truth.",
  "shared_research_question_ids": [
    "RTTT-HYP0001",
    "RTTT-HYP0008",
    "RTTT-HYP0009",
    "RTTT-HYP0023"
  ],
  "independent_contribution_refs": [
    "P frozen17captures",
    "L full independent language/character contribution",
    "V full independent form/racing contribution",
    "R independent diagnostic observations"
  ],
  "critical_review_ref": "06_Review/UM_RTTT_CX_CRITICAL_REVIEW.md; internal reconciliation item map",
  "integrator_disposition_and_reason": "ADOPT_QUALIFIED for supported TEXT/STILL scope; distinct critic and integrator dispositions preserve rivals, corrections and required missing-channel obligations. CLM0020 remains OPEN for stronger AV completion.",
  "current_transition": "PRESERVE",
  "missing_evidence_and_channel_obligations": [
    "Qualified sound/voice/music and continuous AV for stronger performance/temporal assertions; see required queue"
  ],
  "affected_film_reading_or_synthesis_paths": [
    "01_Readings/UM_RTTT_CX_INTEGRATED_FILM_READING.md"
  ],
  "record_state": "DRAFT",
  "canonical_acceptance": "PENDING_CROSS_MODEL_RECONCILIATION",
  "team_review_state": "QUALIFIED"
}
```

```json
{
  "claim_id": "RTTT-BD-CX-CLM0013",
  "claim_version": 1,
  "proposition": "The Top Road→Vega and Vega→Top Road relation develops asymmetrically; rivalry and recognition can coexist with refusal.",
  "epistemic_state": "GROUNDED_INTERPRETATION",
  "scope": "Whole RTTT_FILM_BD with local temporal/knowledge limits in supporting records",
  "supporting_observation_ids": [
    "RTTT-BD-CX-OBS0116",
    "RTTT-BD-CX-OBS0124",
    "RTTT-BD-CX-OBS0125",
    "RTTT-BD-CX-OBS0127",
    "RTTT-BD-CX-OBS0143",
    "RTTT-BD-CX-OBS0144",
    "RTTT-BD-CX-OBS0150",
    "RTTT-BD-CX-OBS0156",
    "RTTT-BD-CX-OBS0157",
    "RTTT-BD-CX-OBS0162"
  ],
  "reasoning_from_observation_to_interpretation": "The Top Road→Vega and Vega→Top Road relation develops asymmetrically; rivalry and recognition can coexist with refusal. Source-specific argument and event order are developed in 01_Readings/UM_RTTT_CX_INTEGRATED_FILM_READING.md.",
  "counterevidence_and_rival": "Vega genuinely refuses; pursuit after refusal is not agreement.",
  "strongest_alternative_readings": [
    "Automatic mutual friendship, romantic exclusivity or uninterrupted reciprocity."
  ],
  "disconfirmation_test": "Require directed evidence and horizon; special rivalry alone cannot identify romantic exclusivity.",
  "confidence": "HIGH",
  "confidence_scope": "HIGH_FOR_PROCESS_OPEN_FOR_ROMANTIC_CLASSIFICATION",
  "confidence_rationale": "Bounded convergence of checked source wording and attributed still observations; independence preserved, votes do not certify truth.",
  "shared_research_question_ids": [
    "RTTT-HYP0007",
    "RTTT-HYP0010",
    "RTTT-HYP0011"
  ],
  "independent_contribution_refs": [
    "P frozen17captures",
    "L full independent language/character contribution",
    "V full independent form/racing contribution",
    "R independent diagnostic observations"
  ],
  "critical_review_ref": "06_Review/UM_RTTT_CX_CRITICAL_REVIEW.md; internal reconciliation item map",
  "integrator_disposition_and_reason": "ADOPT_QUALIFIED for supported TEXT/STILL scope; distinct critic and integrator dispositions preserve rivals, corrections and required missing-channel obligations. CLM0020 remains OPEN for stronger AV completion.",
  "current_transition": "PRESERVE",
  "missing_evidence_and_channel_obligations": [
    "Qualified sound/voice/music and continuous AV for stronger performance/temporal assertions; see required queue"
  ],
  "affected_film_reading_or_synthesis_paths": [
    "01_Readings/UM_RTTT_CX_INTEGRATED_FILM_READING.md"
  ],
  "record_state": "DRAFT",
  "canonical_acceptance": "PENDING_CROSS_MODEL_RECONCILIATION",
  "team_review_state": "QUALIFIED"
}
```

```json
{
  "claim_id": "RTTT-BD-CX-CLM0014",
  "claim_version": 1,
  "proposition": "Repeated hands/contact form a revisable relational chain rather than proving acceptance whenever bodies touch.",
  "epistemic_state": "GROUNDED_INTERPRETATION",
  "scope": "Whole RTTT_FILM_BD with local temporal/knowledge limits in supporting records",
  "supporting_observation_ids": [
    "RTTT-BD-CX-OBS0116",
    "RTTT-BD-CX-OBS0132",
    "RTTT-BD-CX-OBS0137",
    "RTTT-BD-CX-OBS0143",
    "RTTT-BD-CX-OBS0144",
    "RTTT-BD-CX-OBS0148",
    "RTTT-BD-CX-OBS0150",
    "RTTT-BD-CX-OBS0155",
    "RTTT-BD-CX-OBS0157",
    "RTTT-BD-CX-OBS0160",
    "RTTT-BD-CX-OBS0162"
  ],
  "reasoning_from_observation_to_interpretation": "Repeated hands/contact form a revisable relational chain rather than proving acceptance whenever bodies touch. Source-specific argument and event order are developed in 01_Readings/UM_RTTT_CX_INTEGRATED_FILM_READING.md.",
  "counterevidence_and_rival": "Ordinary gesture legibility and common animation convention explain some recurrence.",
  "strongest_alternative_readings": [
    "Touch always equals cure/consent; fists always equal strain."
  ],
  "disconfirmation_test": "Actual gesture force/release/rhythm requires AV; include courtyard refusal as adverse case.",
  "confidence": "MODERATE",
  "confidence_scope": "MODERATE_FOR_MOTIF_HIGH_FOR_NEGATIVE_CASE",
  "confidence_rationale": "Bounded convergence of checked source wording and attributed still observations; independence preserved, votes do not certify truth.",
  "shared_research_question_ids": [
    "RTTT-HYP0010",
    "RTTT-HYP0011",
    "RTTT-HYP0016",
    "RTTT-HYP0022"
  ],
  "independent_contribution_refs": [
    "P frozen17captures",
    "L full independent language/character contribution",
    "V full independent form/racing contribution",
    "R independent diagnostic observations"
  ],
  "critical_review_ref": "06_Review/UM_RTTT_CX_CRITICAL_REVIEW.md; internal reconciliation item map",
  "integrator_disposition_and_reason": "ADOPT_QUALIFIED for supported TEXT/STILL scope; distinct critic and integrator dispositions preserve rivals, corrections and required missing-channel obligations. CLM0020 remains OPEN for stronger AV completion.",
  "current_transition": "PRESERVE",
  "missing_evidence_and_channel_obligations": [
    "Qualified sound/voice/music and continuous AV for stronger performance/temporal assertions; see required queue"
  ],
  "affected_film_reading_or_synthesis_paths": [
    "01_Readings/UM_RTTT_CX_INTEGRATED_FILM_READING.md"
  ],
  "record_state": "DRAFT",
  "canonical_acceptance": "PENDING_CROSS_MODEL_RECONCILIATION",
  "team_review_state": "QUALIFIED"
}
```

```json
{
  "claim_id": "RTTT-BD-CX-CLM0015",
  "claim_version": 1,
  "proposition": "Food, drink, notes, gifts, photographs and ordinary help give support practical texture, with bounded preference inference.",
  "epistemic_state": "GROUNDED_INTERPRETATION",
  "scope": "Whole RTTT_FILM_BD with local temporal/knowledge limits in supporting records",
  "supporting_observation_ids": [
    "RTTT-BD-CX-OBS0116",
    "RTTT-BD-CX-OBS0122",
    "RTTT-BD-CX-OBS0132",
    "RTTT-BD-CX-OBS0133",
    "RTTT-BD-CX-OBS0135",
    "RTTT-BD-CX-OBS0138",
    "RTTT-BD-CX-OBS0150",
    "RTTT-BD-CX-OBS0153"
  ],
  "reasoning_from_observation_to_interpretation": "Food, drink, notes, gifts, photographs and ordinary help give support practical texture, with bounded preference inference. Source-specific argument and event order are developed in 01_Readings/UM_RTTT_CX_INTEGRATED_FILM_READING.md.",
  "counterevidence_and_rival": "Food comedy and mundane prop use are real; isolated acts do not make stable traits.",
  "strongest_alternative_readings": [
    "Every object is a therapeutic symbol or every solitary act a symptom."
  ],
  "disconfirmation_test": "Check the eaten plate/one carrot, star-mug liquid unknown, failed/shared photo contexts.",
  "confidence": "MODERATE",
  "confidence_scope": "MODERATE_FOR_PATTERN_HIGH_FOR_LOCAL_ACTS",
  "confidence_rationale": "Bounded convergence of checked source wording and attributed still observations; independence preserved, votes do not certify truth.",
  "shared_research_question_ids": [
    "RTTT-HYP0003",
    "RTTT-HYP0016",
    "RTTT-HYP0023"
  ],
  "independent_contribution_refs": [
    "P frozen17captures",
    "L full independent language/character contribution",
    "V full independent form/racing contribution",
    "R independent diagnostic observations"
  ],
  "critical_review_ref": "06_Review/UM_RTTT_CX_CRITICAL_REVIEW.md; internal reconciliation item map",
  "integrator_disposition_and_reason": "ADOPT_QUALIFIED for supported TEXT/STILL scope; distinct critic and integrator dispositions preserve rivals, corrections and required missing-channel obligations. CLM0020 remains OPEN for stronger AV completion.",
  "current_transition": "PRESERVE",
  "missing_evidence_and_channel_obligations": [
    "Qualified sound/voice/music and continuous AV for stronger performance/temporal assertions; see required queue"
  ],
  "affected_film_reading_or_synthesis_paths": [
    "01_Readings/UM_RTTT_CX_INTEGRATED_FILM_READING.md"
  ],
  "record_state": "DRAFT",
  "canonical_acceptance": "PENDING_CROSS_MODEL_RECONCILIATION",
  "team_review_state": "QUALIFIED"
}
```

```json
{
  "claim_id": "RTTT-BD-CX-CLM0016",
  "claim_version": 1,
  "proposition": "Feature source order and unequal focal access recontextualize early beliefs without making characters omniscient.",
  "epistemic_state": "GROUNDED_INTERPRETATION",
  "scope": "Whole RTTT_FILM_BD with local temporal/knowledge limits in supporting records",
  "supporting_observation_ids": [
    "RTTT-BD-CX-OBS0113",
    "RTTT-BD-CX-OBS0123",
    "RTTT-BD-CX-OBS0134",
    "RTTT-BD-CX-OBS0139",
    "RTTT-BD-CX-OBS0141",
    "RTTT-BD-CX-OBS0145",
    "RTTT-BD-CX-OBS0151",
    "RTTT-BD-CX-OBS0152",
    "RTTT-BD-CX-OBS0154",
    "RTTT-BD-CX-OBS0156"
  ],
  "reasoning_from_observation_to_interpretation": "Feature source order and unequal focal access recontextualize early beliefs without making characters omniscient. Source-specific argument and event order are developed in 01_Readings/UM_RTTT_CX_INTEGRATED_FILM_READING.md.",
  "counterevidence_and_rival": "Retrospective reading can backfill knowledge; known history is quarantined.",
  "strongest_alternative_readings": [
    "Inherited episode divisions or a symmetrical three-trauma scheme."
  ],
  "disconfirmation_test": "Preserve frozen frontiers; check viewer versus rival access and withheld office request.",
  "confidence": "HIGH",
  "confidence_scope": "HIGH_FOR_SEQUENCE_ORDER_PARTIAL_FOR_EDITING",
  "confidence_rationale": "Bounded convergence of checked source wording and attributed still observations; independence preserved, votes do not certify truth.",
  "shared_research_question_ids": [
    "RTTT-HYP0019",
    "RTTT-HYP0021"
  ],
  "independent_contribution_refs": [
    "P frozen17captures",
    "L full independent language/character contribution",
    "V full independent form/racing contribution",
    "R independent diagnostic observations"
  ],
  "critical_review_ref": "06_Review/UM_RTTT_CX_CRITICAL_REVIEW.md; internal reconciliation item map",
  "integrator_disposition_and_reason": "ADOPT_QUALIFIED for supported TEXT/STILL scope; distinct critic and integrator dispositions preserve rivals, corrections and required missing-channel obligations. CLM0020 remains OPEN for stronger AV completion.",
  "current_transition": "PRESERVE",
  "missing_evidence_and_channel_obligations": [
    "Qualified sound/voice/music and continuous AV for stronger performance/temporal assertions; see required queue"
  ],
  "affected_film_reading_or_synthesis_paths": [
    "01_Readings/UM_RTTT_CX_INTEGRATED_FILM_READING.md"
  ],
  "record_state": "DRAFT",
  "canonical_acceptance": "PENDING_CROSS_MODEL_RECONCILIATION",
  "team_review_state": "QUALIFIED"
}
```

```json
{
  "claim_id": "RTTT-BD-CX-CLM0017",
  "claim_version": 1,
  "proposition": "Light, water and stars work through changing relations and counterexamples rather than a fixed death/life code.",
  "epistemic_state": "GROUNDED_INTERPRETATION",
  "scope": "Whole RTTT_FILM_BD with local temporal/knowledge limits in supporting records",
  "supporting_observation_ids": [
    "RTTT-BD-CX-OBS0124",
    "RTTT-BD-CX-OBS0143",
    "RTTT-BD-CX-OBS0148",
    "RTTT-BD-CX-OBS0151",
    "RTTT-BD-CX-OBS0154",
    "RTTT-BD-CX-OBS0156",
    "RTTT-BD-CX-OBS0159",
    "RTTT-BD-CX-OBS0160",
    "RTTT-BD-CX-OBS0161",
    "RTTT-BD-CX-OBS0165"
  ],
  "reasoning_from_observation_to_interpretation": "Light, water and stars work through changing relations and counterexamples rather than a fixed death/life code. Source-specific argument and event order are developed in 01_Readings/UM_RTTT_CX_INTEGRATED_FILM_READING.md.",
  "counterevidence_and_rival": "Bright beach extra practice, practical star stationery and manufactured stage stars oppose fixed coding.",
  "strongest_alternative_readings": [
    "Simple dark illness/bright healing dictionary; conventional scenic composition."
  ],
  "disconfirmation_test": "Exact color equivalence and transitions need verified rendering/AV; claim only available patterns.",
  "confidence": "MODERATE",
  "confidence_scope": "MODERATE",
  "confidence_rationale": "Bounded convergence of checked source wording and attributed still observations; independence preserved, votes do not certify truth.",
  "shared_research_question_ids": [
    "RTTT-HYP0006",
    "RTTT-HYP0016",
    "RTTT-HYP0022"
  ],
  "independent_contribution_refs": [
    "P frozen17captures",
    "L full independent language/character contribution",
    "V full independent form/racing contribution",
    "R independent diagnostic observations"
  ],
  "critical_review_ref": "06_Review/UM_RTTT_CX_CRITICAL_REVIEW.md; internal reconciliation item map",
  "integrator_disposition_and_reason": "ADOPT_QUALIFIED for supported TEXT/STILL scope; distinct critic and integrator dispositions preserve rivals, corrections and required missing-channel obligations. CLM0020 remains OPEN for stronger AV completion.",
  "current_transition": "PRESERVE",
  "missing_evidence_and_channel_obligations": [
    "Qualified sound/voice/music and continuous AV for stronger performance/temporal assertions; see required queue"
  ],
  "affected_film_reading_or_synthesis_paths": [
    "01_Readings/UM_RTTT_CX_INTEGRATED_FILM_READING.md"
  ],
  "record_state": "DRAFT",
  "canonical_acceptance": "PENDING_CROSS_MODEL_RECONCILIATION",
  "team_review_state": "QUALIFIED"
}
```

```json
{
  "claim_id": "RTTT-BD-CX-CLM0018",
  "claim_version": 1,
  "proposition": "Race dramaturgy combines chosen meanings with contingent positions, other challengers and reported obstruction.",
  "epistemic_state": "GROUNDED_INTERPRETATION",
  "scope": "Whole RTTT_FILM_BD with local temporal/knowledge limits in supporting records",
  "supporting_observation_ids": [
    "RTTT-BD-CX-OBS0114",
    "RTTT-BD-CX-OBS0120",
    "RTTT-BD-CX-OBS0126",
    "RTTT-BD-CX-OBS0128",
    "RTTT-BD-CX-OBS0140",
    "RTTT-BD-CX-OBS0141",
    "RTTT-BD-CX-OBS0147",
    "RTTT-BD-CX-OBS0149",
    "RTTT-BD-CX-OBS0158"
  ],
  "reasoning_from_observation_to_interpretation": "Race dramaturgy combines chosen meanings with contingent positions, other challengers and reported obstruction. Source-specific argument and event order are developed in 01_Readings/UM_RTTT_CX_INTEGRATED_FILM_READING.md.",
  "counterevidence_and_rival": "Commentary is not direct kinematic verification; full finishing orders often unresolved.",
  "strongest_alternative_readings": [
    "Results transparently rank emotional health or selfhood makes timing irrelevant."
  ],
  "disconfirmation_test": "Verify each race separately through continuous AV; preserve race-specific bib bindings.",
  "confidence": "HIGH",
  "confidence_scope": "HIGH_FOR_CAPTIONED_CONTINGENCY_PARTIAL_FOR_MOTION",
  "confidence_rationale": "Bounded convergence of checked source wording and attributed still observations; independence preserved, votes do not certify truth.",
  "shared_research_question_ids": [
    "RTTT-HYP0001",
    "RTTT-HYP0002",
    "RTTT-HYP0012",
    "RTTT-HYP0013",
    "RTTT-HYP0014",
    "RTTT-HYP0021"
  ],
  "independent_contribution_refs": [
    "P frozen17captures",
    "L full independent language/character contribution",
    "V full independent form/racing contribution",
    "R independent diagnostic observations"
  ],
  "critical_review_ref": "06_Review/UM_RTTT_CX_CRITICAL_REVIEW.md; internal reconciliation item map",
  "integrator_disposition_and_reason": "ADOPT_QUALIFIED for supported TEXT/STILL scope; distinct critic and integrator dispositions preserve rivals, corrections and required missing-channel obligations. CLM0020 remains OPEN for stronger AV completion.",
  "current_transition": "PRESERVE",
  "missing_evidence_and_channel_obligations": [
    "Qualified sound/voice/music and continuous AV for stronger performance/temporal assertions; see required queue"
  ],
  "affected_film_reading_or_synthesis_paths": [
    "01_Readings/UM_RTTT_CX_INTEGRATED_FILM_READING.md"
  ],
  "record_state": "DRAFT",
  "canonical_acceptance": "PENDING_CROSS_MODEL_RECONCILIATION",
  "team_review_state": "QUALIFIED"
}
```

```json
{
  "claim_id": "RTTT-BD-CX-CLM0019",
  "claim_version": 1,
  "proposition": "The ending extends beyond the win into individual presence within a shared future spectacle, retaining winner-centered asymmetry.",
  "epistemic_state": "GROUNDED_INTERPRETATION",
  "scope": "Whole RTTT_FILM_BD with local temporal/knowledge limits in supporting records",
  "supporting_observation_ids": [
    "RTTT-BD-CX-OBS0150",
    "RTTT-BD-CX-OBS0151",
    "RTTT-BD-CX-OBS0162",
    "RTTT-BD-CX-OBS0163",
    "RTTT-BD-CX-OBS0164",
    "RTTT-BD-CX-OBS0165"
  ],
  "reasoning_from_observation_to_interpretation": "The ending extends beyond the win into individual presence within a shared future spectacle, retaining winner-centered asymmetry. Source-specific argument and event order are developed in 01_Readings/UM_RTTT_CX_INTEGRATED_FILM_READING.md.",
  "counterevidence_and_rival": "Conventional performance coda/genre address competes with relational payoff; no equality of emphasis proved.",
  "strongest_alternative_readings": [
    "A purely private cure or a homogeneous trio; lyrics prove private thought."
  ],
  "disconfirmation_test": "Inspect stage framing and checked lexical resonance; singing/music/choreography stay REQUIRED gaps.",
  "confidence": "MODERATE",
  "confidence_scope": "MODERATE_FOR_FORM_HIGH_FOR_EVENT_ORDER",
  "confidence_rationale": "Bounded convergence of checked source wording and attributed still observations; independence preserved, votes do not certify truth.",
  "shared_research_question_ids": [
    "RTTT-HYP0010",
    "RTTT-HYP0016",
    "RTTT-HYP0017",
    "RTTT-HYP0021",
    "RTTT-HYP0022"
  ],
  "independent_contribution_refs": [
    "P frozen17captures",
    "L full independent language/character contribution",
    "V full independent form/racing contribution",
    "R independent diagnostic observations"
  ],
  "critical_review_ref": "06_Review/UM_RTTT_CX_CRITICAL_REVIEW.md; internal reconciliation item map",
  "integrator_disposition_and_reason": "ADOPT_QUALIFIED for supported TEXT/STILL scope; distinct critic and integrator dispositions preserve rivals, corrections and required missing-channel obligations. CLM0020 remains OPEN for stronger AV completion.",
  "current_transition": "PRESERVE",
  "missing_evidence_and_channel_obligations": [
    "Qualified sound/voice/music and continuous AV for stronger performance/temporal assertions; see required queue"
  ],
  "affected_film_reading_or_synthesis_paths": [
    "01_Readings/UM_RTTT_CX_INTEGRATED_FILM_READING.md"
  ],
  "record_state": "DRAFT",
  "canonical_acceptance": "PENDING_CROSS_MODEL_RECONCILIATION",
  "team_review_state": "QUALIFIED"
}
```

```json
{
  "claim_id": "RTTT-BD-CX-CLM0020",
  "claim_version": 1,
  "proposition": "This package’s supported text/still argument is materially incomplete for auditory, temporal and synchronized AV responsibilities.",
  "epistemic_state": "UNVERIFIED_UNAVAILABLE",
  "scope": "Whole RTTT_FILM_BD with local temporal/knowledge limits in supporting records",
  "supporting_observation_ids": [
    "RTTT-BD-CX-OBS0113",
    "RTTT-BD-CX-OBS0152"
  ],
  "reasoning_from_observation_to_interpretation": "This package’s supported text/still argument is materially incomplete for auditory, temporal and synchronized AV responsibilities. Source-specific argument and event order are developed in 01_Readings/UM_RTTT_CX_INTEGRATED_FILM_READING.md.",
  "counterevidence_and_rival": "All source-spanning thumbnail/text material and selected tail images were actually inspected.",
  "strongest_alternative_readings": [
    "Extraction/metadata/model identity or agreement certifies perception."
  ],
  "disconfirmation_test": "Require qualified natural Japanese/music/voice listening and continuous video evidence before stronger claims.",
  "confidence": "HIGH",
  "confidence_scope": "HIGH_FOR_DOCUMENTED_CAPABILITY_LIMIT",
  "confidence_rationale": "Bounded convergence of checked source wording and attributed still observations; independence preserved, votes do not certify truth.",
  "shared_research_question_ids": [
    "RTTT-HYP0012",
    "RTTT-HYP0013",
    "RTTT-HYP0014",
    "RTTT-HYP0015",
    "RTTT-HYP0017",
    "RTTT-HYP0022"
  ],
  "independent_contribution_refs": [
    "P frozen17captures",
    "L full independent language/character contribution",
    "V full independent form/racing contribution",
    "R independent diagnostic observations"
  ],
  "critical_review_ref": "06_Review/UM_RTTT_CX_CRITICAL_REVIEW.md; internal reconciliation item map",
  "integrator_disposition_and_reason": "ADOPT_QUALIFIED for supported TEXT/STILL scope; distinct critic and integrator dispositions preserve rivals, corrections and required missing-channel obligations. CLM0020 remains OPEN for stronger AV completion.",
  "current_transition": "OPEN",
  "missing_evidence_and_channel_obligations": [
    "Qualified sound/voice/music and continuous AV for stronger performance/temporal assertions; see required queue"
  ],
  "affected_film_reading_or_synthesis_paths": [
    "01_Readings/UM_RTTT_CX_INTEGRATED_FILM_READING.md"
  ],
  "record_state": "DRAFT",
  "canonical_acceptance": "PENDING_CROSS_MODEL_RECONCILIATION",
  "team_review_state": "OPEN"
}
```

## Rejected generalizations retained for audit

These are retrospective disconfirmation tests, not forecasts invented before source exposure: two consecutive Top Road second places (Satsuki is explicitly third); recovery causes the next victory (GII loss intervenes); all support is coercion; Opera O has no effort or need for others; sister objectively demands punishment; pain must be fabricated after a negative exam; joined hands prove consent; fixed light/dark code; romantic exclusivity established by foremost rivalry; all frame-derived race timing/music claims. Each is rejected or kept OPEN at its actual evidence threshold in the corresponding claim and review record. Original checkpoint hypotheses remain unchanged.
