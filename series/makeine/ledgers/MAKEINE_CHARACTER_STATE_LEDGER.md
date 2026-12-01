---
title: "Makeine — Character state and ordinary life"
artifact_id: MAKEINE_CHARACTER_STATE_LEDGER
artifact_type: character_state_ledger
series: makeine
version: "1.0"
status: canonical
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
do_not_use_as_literary_evidence: true
authority_generation: MAKEINE-INITIAL
source_boundary: "NONE; bootstrap architecture and metadata reconnaissance only"
canonical_home: series/makeine/ledgers/MAKEINE_CHARACTER_STATE_LEDGER.md
created: 2026-12-01
last_updated: 2026-12-01
recommended_reasoning_class: SUBSTANTIVE_ANALYSIS
---

# Makeine — Character state and ordinary life

## Responsibility and present state

Preserve person-specific evidence for literary portraits and bounded reconstruction, including ordinary conduct that can disappear from plot summaries. **Character records: 0. Qualification assessments: 0.** No roster, personality, preference, romantic outcome or readiness result is inferred from titles, illustrations, publicity or the initiating conversation.

## State-record schema

| Field | Required meaning |
| --- | --- |
| `subject_id`, `name_at_boundary` | Stable person identity with `NOVEL`/`ANIME` incarnation and known name/alias; no premature identity resolution |
| `source_boundary`, `story_time`, `knowledge_state` | Evidence horizon, depicted period and what the person knows then |
| `circumstances` | Source-supported background, roles, constraints and formative disclosures |
| `observation` | Concrete conduct, language, choice or self-report with evidence IDs |
| `context`, `interlocutor` | Trigger, social setting, audience, stakes and relevant relationship |
| `interpretation` | Labeled motive, value, coping pattern, cognition or vulnerability; confidence and alternatives |
| `ordinary_life` | Food, leisure, hobbies, routines, comforts, aversions, work/school habits and practical constraints when evidenced |
| `preference_basis` | Stable or repeated preference, single choice, constraint, accommodation, joke, report or unknown; distinguish liking from mere participation |
| `speech` | Japanese written register, address, humor, politeness and interior/outward difference; performed features only from admitted audio/AV |
| `capacity_and_willingness` | What the person can do versus chooses to do, including opportunity and limits |
| `counterexamples`, `unknowns` | Material exceptions and untested contexts; silence is not absence without opportunity |
| `change_kind` | Development, contextual variation, late disclosure of prior state, revised attribution or unresolved |
| `claim_ids`, `evidence_ids`, `transaction` | Recoverable support, revision state and accepted source transaction |

Do not make first-person access to one narrator a license to invent another character's interiority. Distinguish observation, self-report, another person's account and analytical inference. Person-level romantic or intimate psychology is limited to source-supported evidence; for minors keep it within what the source depicts. No untested biographical, diagnostic or intimate attributes are filled to complete a portrait template.

## Monograph qualification records

This section is the canonical home for the [architecture's qualification decisions](../framework/MAKEINE_SYNTHESIS_ARCHITECTURE.md#7-character-relationship-and-specialist-obligations). Assess every person whose admitted evidence could support a differentiated portrait, rather than a fixed cast list. Current assessments: **none**.

Each real assessment records subject ID; source and temporal boundary; `QUALIFIED_PENDING`, `COMPLETE_AT_BOUNDARY`, `DEFERRED_EVIDENCE` or `REASSESS_AFTER_REVISION`; source-grounded rationale and largest gaps; next review trigger; the portrait's actual path once it exists; and separate self-containment and fidelity acceptance results. Reassess by specialist readiness and after materially new evidence. An unassessed person is neither qualified nor rejected.

Qualifying evidence creates a portrait-production obligation under initiation §5.5.1. Keep pending obligations visible in synthesis/release audits. Do not create placeholder monographs, fictional qualification results or global capability entries. A completed portrait is not a validated reconstruction model.

## Update and retrieval

Append source-attributable state transitions; update the current bounded account without deleting its earlier evidence state. Keep novel and anime observations separately keyed. Use [relationship records](MAKEINE_RELATIONSHIP_LEDGER.md) for the interaction's directed structure and summarize its consequence for the person here. Changes in interpretation use the [claim ledger](MAKEINE_CLAIM_AND_DISCLOSURE_LEDGER.md). Future portraits must explain the person in their own prose; links to this ledger supply verification, not a substitute portrait.
