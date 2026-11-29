---
title: Manga / Anime Multi-Agent Compute Allocation Guide
artifact_id: MANGA_ANIME_COMPUTE_ALLOCATION_GUIDE
artifact_type: execution_allocation_guide
version: "1.0"
status: canonical
scope: practical role-based compute allocation through existing project and execution records
created: 2026-11-28
last_updated: 2026-11-28
do_not_use_as_current_authority: false
do_not_use_as_literary_evidence: true
canonical_home: governance/source-policies/templates/MANGA_ANIME_COMPUTE_ALLOCATION_GUIDE.md
drafted_against_commit: 08da738a70cc3207b6727a82d766e3c61c433ccc
supersedes: null
superseded_by: null
---

# Multi-Agent Compute Allocation Guide

Use this guide when planning or revising a substantial multi-agent run. The [reasoning policy](../MANGA_ANIME_REASONING_AND_MODEL_ROUTING_POLICY.md) owns class, model, effort and calibration; the [topology policy](../MANGA_ANIME_EXECUTION_TOPOLOGY_AND_CAPABILITY_ROUTING_POLICY.md) owns participation and capabilities; the [inspection-lane policy](../MANGA_ANIME_MEDIUM_AND_INSPECTION_LANE_ROUTING_POLICY.md) owns evidence fidelity and claim permissions. Their requirements govern. This guide adds no approval, initiation lock, schema, separate record or standing calibration campaign.

## 1. Preflight in the existing architecture or execution record

Reuse already-established decisions and record only material changes. Before an expensive run, resolve:

1. **Responsibilities and outputs.** Name the principal, specialist dimensions, independent reviewer and integration owner; separate routine coordination from substantive decisions. Do not add a specialist solely to raise agent count.
2. **Classes.** Assign each responsibility one of the five stable reasoning classes. A short output may still require substantive or deep work.
3. **Configurations.** Resolve model and effort separately from actual available controls. Use reasoning Section 13.1 as provisional candidates, preserving successful standing configurations until a supported change is made.
4. **Evidence capability and delivery.** Verify the necessary language and inspection lanes with the real source type. Choose adequate ordinary views and a route to diagnostic detail and surrounding context.
5. **Coverage and independence.** Keep complete required principal inspection. Give other participants meaningful bounded assignments, independent contexts, source access and an expansion route. A structural index is a navigation aid; semantic relevance remains open to challenge.
6. **Context and artifacts.** Provide the governing state and assignment-relevant evidence routes. Keep routine status traffic separate from bulk source ingestion; preserve material findings in existing ledgers and checkpoints.
7. **Escalation and acceptance.** State what triggers better evidence, independent reinspection, a different model or more effort, and what remains unresolved if evidence cannot decide it. Preserve unit-close review and the existing acceptance standard.
8. **Calibration basis.** Distinguish a proposed configuration from one tested for this role and source pipeline. Name the relevant comparison and its limits when one exists; do not imply that a transcription test qualifies interpretation.
9. **Resources and checkpoints.** Use a rough estimate where possible, retaining capacity for review, integration and rework. Choose coherent checkpoints and a recovery route; do not impose arbitrary page, token or output ceilings.
10. **Observed execution.** Record actual settings and available usage measurements with their basis and scope. Keep requested settings, active context, cumulative tokens, cached tokens and allowance changes distinct. Unknowns remain unknown.

## 2. Compact profile example

This is illustrative documentation, not an executable schema or a required file. Put equivalent information in the project's existing architecture, run record or handoff. The role matrix in the reasoning policy remains the single home of the shared allocation defaults.

```yaml
compute_allocation:
  policy_version: "2.4"
  configuration_status: PROVISIONAL
  basis: "Responsibility-level candidates; no project comparison yet"
  principal:
    reasoning_class: SUBSTANTIVE_ANALYSIS
    model_candidate: Frontier
    effort_candidate: Medium
    coverage: "Complete required inspection of the admitted unit"
    escalation: "Illegible evidence, attribution uncertainty, dense chronology or interacting claims"
  independent_specialist:
    responsibility: "Character behavior, relationships and ordinary-life evidence"
    reasoning_class: SUBSTANTIVE_ANALYSIS
    model_candidate: Frontier
    effort_candidate: High
    coverage: "Assigned dimension, with independent selection and expansion access"
  independent_reviewer:
    reasoning_class: SUBSTANTIVE_ANALYSIS
    model_candidate: "Source-capable configuration adequate for the reviewed claims"
    effort_candidate: High
    review: "Diagnostic source evidence before interpretation; omissions and counterexamples included"
  coordination:
    reasoning_class: BOUNDED_STANDARD
    context: "Assignments, status, artifact references and blockers"
  integration:
    responsibility: "Ordinary reconciliation within the source unit"
    reasoning_class: SUBSTANTIVE_ANALYSIS
    model_candidate: Frontier
    effort_candidate: High
    owner: "Principal unless another integrator is explicitly assigned"
  closeout: "Required independent contributions reconciled before unit closure"
```

Resolve every candidate to an actual authorized configuration before execution and record requested versus observed settings under reasoning Section 12. A role can change class when its real responsibility changes: ordinary unit reconciliation inherits the reading workload, difficult cross-document reconciliation may require deep synthesis, and a purely mechanical ledger merge can use a lower class. Medium is not established as sufficient for every principal reading.

## 3. Bounded calibration before broader adoption

Select a representative unit or claim set within the authorized source boundary. Freeze the input and acceptance criteria, include known errors and correctly handled controls, and retain unseen cases. Verify reference judgments from source and preserve ambiguity. Keep the candidate blind to expected answers and assess it independently.

Compare source perception, grounded interpretation, uncertainty, counterevidence, omissions and ordinary-life detail, plus review and rework through acceptance. Where practical, vary one allocation dimension at a time. A combined change tests the route as a whole. A successful repair on an exposed case does not demonstrate generalization to unseen material.

Adopt an improvement only for comparable future assignments supported by the result; retain an adequate fallback and revalidate after material changes. A manga-page result does not establish adequacy for performed voice, AV timing, prose interpretation or character reconstruction. Do not reopen completed readings or edit historical provenance to populate a calibration record.

## 4. During the run

At a coherent checkpoint, examine substantive defects, lost coverage, repeated source loading, coordination traffic and available usage observations. Fix orchestration waste before altering the analytical contract. Do not ask readers to save tokens by suppressing required evidence or making unsupported claims concise.

When quality fails, diagnose evidence, perception, context and reasoning separately, following reasoning Section 8. When resources are insufficient, preserve completed work and recoverable state and pause through the governing continuation route. An incomplete unit remains incomplete. Series-wide synthesis or a final audit supplements the required review at each unit's close.

## 5. Report what the change demonstrated

State the tested role and source scope, configuration and delivery conditions, observed quality differences, resource measurement basis, rework and remaining limitations. Separate a measured saving from a forecast, a source-verified correction from an interpretation, and a hypothesis about the cause from a controlled comparison.

Use existing records and sanitized findings. Raw source pages, private execution logs and account details remain in their authorized evidence or working surfaces. This guide establishes no automatic validator that equates a model label, effort setting or role count with analytical quality.
