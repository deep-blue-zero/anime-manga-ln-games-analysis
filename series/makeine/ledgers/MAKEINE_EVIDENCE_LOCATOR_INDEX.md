---
title: "Makeine — Evidence and locator index"
artifact_id: MAKEINE_EVIDENCE_LOCATOR_INDEX
artifact_type: evidence_locator_index
series: makeine
version: "1.0"
status: canonical
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
do_not_use_as_literary_evidence: true
authority_generation: MAKEINE-INITIAL
source_boundary: "NONE; bootstrap architecture and metadata reconnaissance only"
canonical_home: series/makeine/ledgers/MAKEINE_EVIDENCE_LOCATOR_INDEX.md
created: 2026-12-01
last_updated: 2026-12-01
recommended_reasoning_class: BOUNDED_STANDARD
---

# Makeine — Evidence and locator index

## Responsibility and present state

This is the cumulative route from an analytical claim to a retained source component. The [source register](../source-inventory/MAKEINE_SOURCE_REGISTER.md) owns package holdings and source-lock requirements. This index owns actual inspection coverage, stable observation locators, work/witness relationships and outstanding evidence obligations once a run begins. **Observation records: 0. Admitted source units: 0.** The schema is operational infrastructure, not a source-inspection claim.

## Observation schema

| Field | Required meaning |
| --- | --- |
| `evidence_id` | Stable `MK-EV-000001` sequence; never renumber an existing record |
| `source_stream` | `NOVEL`, `ANIME` or `PARATEXT`; comparative claims cite component IDs from their actual streams |
| `work_id`, `witness_id`, `package_key` | Separate narrative identity, edition identity and container; retain constituent-story identity |
| `unit`, `component`, `admission_boundary` | Exact permitted source portion, its role and the frontier at inspection |
| `locator` | Human-readable chapter/section plus EPUB spine/member and paragraph/anchor; stable hash-qualified image index; later anime edition-qualified interval/cue/frame |
| `inspection_lane` | Actual `TEXT`, `STILL_IMAGE`, `BUNDLE_MEDIATED` or `CONTINUOUS_AV`; channel coverage and limitations explicitly recorded |
| `observation` | Concise paraphrase or brief diagnostic Japanese anchor; speaker, addressee and focalizer when relevant |
| `evidence_class` | Depicted event, narrated assertion, character report, paratext assertion or another explicit class; interpretation links separately |
| `story_time`, `disclosure_order` | Occurrence and disclosure, each unresolved when the witness does not settle it |
| `duplicate_or_variant_group` | Same-work reprint/alternate witness relationship; status and verification basis |
| `supports`, `pressures` | Existing claim IDs supported or challenged; no automatic conversion of repetition into corroboration |
| `inspection_record`, `acceptance` | Retrievable transaction, actual participant coverage and accepted/pending state |

## Coverage schema

For each admitted unit record the locked component list, required/optional/out-of-scope channels, inspected ranges, missing or unreadable ranges, actual principal and independent coverage, reading/checkpoint route and acceptance state. Hash verification, text extraction and visual inspection are separate facts. A complete ZIP or a successful parser is not complete source inspection.

Reflowed EPUB page numbers are not print pagination. A locator must survive display settings and identify the verified bytes. Illustrations require a direct image route. If a derivative changes, retain the old locator mapping and create the new witness relationship rather than silently shifting existing anchors.

## Evidence-obligation schema

Each open obligation records its ID, source/interval, required channel, affected claim(s), missing observation, consequence, next responsible role and acceptance condition. An optional enrichment is distinct from evidence necessary for an asserted conclusion. Unavailable required evidence blocks the corresponding acceptance claim.

Private object maps, raw text, image/audio/video payloads, extraction caches, complete transcripts and acquisition metadata remain outside Git. Public records use safe aliases and enough structural coordinates to retrieve the retained witness through the governed evidence route.

## Update rule

The principal/integrator adds or amends records during the [unit transaction](../integration/MAKEINE_READING_TRANSACTION_PROTOCOL.md), preserves previous source identities, and synchronizes references in the other ledgers. An equivalent story in another package is a witness relationship, not a new narrative occurrence. Material content changes route through the claim ledger. Current records remain empty until actual authorized inspection.
