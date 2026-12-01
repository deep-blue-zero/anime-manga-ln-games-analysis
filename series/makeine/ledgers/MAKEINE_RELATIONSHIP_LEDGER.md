---
title: "Makeine — Directed relationships"
artifact_id: MAKEINE_RELATIONSHIP_LEDGER
artifact_type: relationship_ledger
series: makeine
version: "1.0"
status: canonical
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
do_not_use_as_literary_evidence: true
authority_generation: MAKEINE-INITIAL
source_boundary: "NONE; bootstrap architecture and metadata reconnaissance only"
canonical_home: series/makeine/ledgers/MAKEINE_RELATIONSHIP_LEDGER.md
created: 2026-12-01
last_updated: 2026-12-01
recommended_reasoning_class: SUBSTANTIVE_ANALYSIS
---

# Makeine — Directed relationships

## Responsibility and present state

Preserve how one named person treats another, what each can know and how their conduct changes. **Relationship records: 0.** No romantic pairing, mutual attachment, rivalry or group hierarchy is asserted at bootstrap.

## Relationship-record schema

| Field | Required meaning |
| --- | --- |
| `relationship_id`, `source_stream` | Stable dyad/group identity and separately scoped novel/anime evidence |
| `actor`, `recipient`, `observers` | Directional agency, addressee and other participants; never assume reciprocity |
| `source_boundary`, `story_time` | When the conduct occurs and what has been admitted |
| `public_label`, `private_account` | Source-used relationship terms and reported self-understanding, with speaker attribution |
| `conduct` | Concrete help, avoidance, teasing, disclosure, initiative, conflict, repair or other observed interaction |
| `trust_and_access` | What is entrusted, disclosed, withheld or misunderstood; distinguish access from inferred intimacy |
| `obligation_and_power` | Constraints, dependency, asymmetry and practical stakes when supported |
| `affect_and_attachment` | Supported interpretations of comfort, attraction, disappointment or jealousy; alternatives remain explicit |
| `change`, `counterconditions` | What changed, contextual exceptions, opportunity to observe and rival causal explanations |
| `epistemic_status` | Depicted conduct, report, narratorial framing, analytical inference or hypothesis |
| `evidence_ids`, `claim_ids`, `transaction` | Exact source observations, current claim/revision state and acceptance record |

## Interpretation and preservation

Separate A's belief about B, B's stated view, observable behavior, the narrator's reading and the analyst's inference. A mutual relationship claim needs support for both directions. Treat a failure to say something differently from a source-established absence of feeling.

Romantic, friendly, habitual, situational and performative explanations can compete. Record what evidence would distinguish them, not only the interpretation currently favored. Narrative framing can invite a reading without establishing a person's conscious motive. A later episode's staging cannot decide what happened inside a novel character's mind.

Retain ordinary interactions as well as crises: who initiates, accommodates, listens, interrupts, invites, jokes or withdraws, and under what conditions. Do not reduce a person to a relational role. Keep the record's detail sufficient for portraits to reconstruct how this person behaves differently with different people.

The integrator closes updates with the [reading transaction](../integration/MAKEINE_READING_TRANSACTION_PROTOCOL.md), cross-links person-specific consequences to the [character ledger](MAKEINE_CHARACTER_STATE_LEDGER.md), and routes revisions through the [claim ledger](MAKEINE_CLAIM_AND_DISCLOSURE_LEDGER.md). No relationship record exists before source admission.
