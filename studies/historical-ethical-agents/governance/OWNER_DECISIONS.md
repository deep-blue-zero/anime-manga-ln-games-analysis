---
study_id: historical-ethical-agents
artifact_id: HEA-OWNER-DECISIONS
artifact_type: decision_requests
scope: OWNER_ONLY_DECISIONS
generation: HEA-V1
status: active_provisional
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
do_not_use_as_literary_evidence: true
canonical_home: studies/historical-ethical-agents/governance/OWNER_DECISIONS.md
---

# Decisions for the owner

Research, audits and monographs continue while these are open. Scoring does not. Nothing here has been decided unless its status says so.

| ID | Decision | Status | Blocks |
| --- | --- | --- | --- |
| D1 | Accept a separate study root and its slug | `OPEN` | Pushing and merging the study |
| D2 | Adopt the historical assessment protocol | `OPEN` | Any screening or score |
| D3 | Authorize the record and release changes | `OPEN` | Formal records and score releases |
| D4 | Authorize publishing the branch | `OPEN` | Review on GitHub |
| D5 | Keep the character agents out of this root | `OPEN` | Nothing yet |

## D1. Home and slug

**Recommended:** register `studies/historical-ethical-agents/` with branch `studies/historical-ethical-agents`. The [architecture](../HISTORICAL_SYNTHESIS_ARCHITECTURE.md#1-purpose-and-boundary) gives the reasons. The routing descriptor in `.repository/` is the proposal. Links inside the study are relative, so another slug costs one rename.

**Alternative:** a `historical/` folder in the PACTRIH study. It needs no registry row. It would occupy the branch that the recurring assessor uses, and it could not carry its own evaluation hold.

## D2. The assessment protocol

**Recommended:** review [the draft](../HISTORICAL_ASSESSMENT_PROTOCOL.md) after the pilot dossiers are audited, then adopt it as `PACTRIH-HISTORICAL-1.0`, with any changes. Adoption permits screening and blind scoring of eligible profiles. It publishes nothing.

Two of its rules are judgment calls that the owner may want to change:

- **Retention (Section 6).** An inherited value stays if the sealed judgment still found it credible, even when another value was preferred. The stricter alternative replaces the value whenever the new best reading differs. That would produce more changes on weaker grounds.
- **Phases (Section 1).** Only the broad-period unit replaces an inherited row. A phase profile, such as Johnson's presidency, would be a new row.

## D3. Records and release

Sections 8 and 9 of the draft list five changes to schemas and tools (A1–A5). They touch guardrail paths, so they belong in their own tranche on `agent/tooling`, with tests and the full gate. **Recommended:** authorize that work together with D2. Without it, judgments can be prepared and sealed as noncurrent candidates, and no inherited row can be corrected.

## D4. Publication

Work is committed locally on `pactrih-historical-analysis`. **Recommended:** after D1, publish it as `studies/historical-ethical-agents` and open one PR for the method and pilot, then one PR for each later tranche. None of these carries a score.

## D5. Character agents

The evaluation hold in the entrypoint keeps the PACTRIH assessor and the reconstruction evaluator away. It does not bind the discovery agent, which scans `studies/` for character analysis. **Recommended:** add one line to the discovery policy excluding this root, because its subjects are real people. If the discovery agent enrolled one first, the row would have to be withdrawn.
