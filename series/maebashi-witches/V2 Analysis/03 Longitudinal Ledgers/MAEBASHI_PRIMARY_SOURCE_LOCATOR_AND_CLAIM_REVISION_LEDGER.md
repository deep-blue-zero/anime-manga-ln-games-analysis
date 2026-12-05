---
series: MAEBASHI
artifact_type: locator_claim_revision_ledger
scope: V2 source locators, material claims, hypotheses, and revision history
generation: V2
status: canonical
source_boundary: "Initialized infrastructure for the intended television Episodes 01–12 reread and later V1 reconciliation; no V2 primary-source findings admitted."
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Maebashi Witches — primary-source locator and claim-revision ledger

## Responsibility and initial state

This is the common evidence and revision contract for the V2 cumulative homes. It makes a mature claim retrievable through the specific source object, inspected interval, observation, interpretation, and acceptance decision that support it. A source locator proves where to look; it does not establish that a claim is true.

**Initialization: no source locators, observations, accepted V2 claims, prospective hypotheses, or V1 reconciliation decisions have been entered.** The document is canonical as infrastructure. It does not supersede V1 analysis or establish an audiovisual finding.

Start with the [current map](../../MAEBASHI_CURRENT_STATE_AND_CORPUS_MAP.md), [method](../00%20Frameworks/MAEBASHI_ANALYTICAL_METHOD_V2.md), and [architecture](../00%20Frameworks/MAEBASHI_SYNTHESIS_ARCHITECTURE_V2.md). The [source manifest](../01%20Source%20Lock%20and%20Inventory/MAEBASHI_V2_SOURCE_MANIFEST.md) owns source identities. The [AV index](../07%20Audits%20and%20Manifests/MAEBASHI_AV_COVERAGE_AND_RECONCILIATION_INDEX.md) owns coverage, capability, exposure, calibration, and unit acceptance records. The [reconciliation profile](../00%20Frameworks/MAEBASHI_AV_RECONCILIATION_PROFILE_V2.md) governs V1 comparisons.

## State separation and writing ownership

The designated integrator is the sole writer of this ledger. Specialists submit independently frozen contributions; they do not concurrently edit shared state. During MAEBASHI-V2-IND-AV-01, observations, prospective hypotheses, and cumulative deltas use this schema in the run-local artifacts specified by the execution plan. Those artifacts remain draft_noncurrent with a true current-authority veto and empty supersession arrays. They may support the same run's next episode after its unit transaction closes; they do not update reconciled current V2 findings here.

The planned cumulative home is V2 Analysis/03 Longitudinal Ledgers/Independent AV/MAEBASHI_V2_INDEPENDENT_STATE.md. It contains separate sections matching the six ledgers and the magic/customer/ethics home. Per-unit frozen contributions and deltas belong in V2 Analysis/07 Audits and Manifests/Independent AV/MAEBASHI_V2_E##_UNIT_TRANSACTION.md. These are future paths, not existing or completed artifacts. Each accepted unit updates its own-run state before the next unit starts.

The entire independent reading run and its retrospective must freeze before V1 is released. Only an accepted reconciliation transaction under MAEBASHI-V2-V1-REC-01 can promote its bounded findings into the current ledgers. Preserve candidate IDs and link the original frozen records. Never add a V1-derived conclusion to the blind state, even if V1 labels it a correction. Freeze is evidence of historical state, not semantic acceptance.

## Identifiers and common record envelope

Identifiers are immutable within their namespace. Allocate them when a real record exists; never prepopulate invented observations. Domain records add the fields required by their own ledger.

| Object | Identifier form | Meaning |
|---|---|---|
| Source object | Manifest-assigned source ID | Exact episode/edition/track or derivative; never an inferred file |
| Locator | MAEBASHI-V2-LOC-E##_#### | Source interval or text/frame reference |
| Observation | MAEBASHI-V2-OBS-E##_#### | One recoverable perceptual or textual observation |
| Material claim | MAEBASHI-V2-CLM-#### | One proposition with a stable revision chain |
| Prospective hypothesis | MAEBASHI-V2-HYP-#### | A genuinely recorded prediction or unresolved causal explanation |
| Revision | MAEBASHI-V2-REV-#### | Attributable disposition affecting one or more claims |

The forms above are specifications, not allocated records. If two workers allocate temporary identifiers, the integrator resolves collisions with a recorded crosswalk and retains each original identifier in the contribution.

| Field | Required meaning |
|---|---|
| record_id; record_type; run_id | Stable identity, evidence/claim/domain role, and actual producing run |
| source_unit; source_id; locator_ids | Episode and manifest-bound source; precise intervals or text/frame positions |
| observation_ids; claim_ids | Underlying observations and propositions; use only IDs that actually resolve |
| story_time; disclosed_at; admissible_horizon | Depicted time, episode of disclosure, and latest source available when the judgment was made |
| evidence_class | Direct observation, source self-report, other-character report, text record, inference, hypothesis, value judgment, or unknown; split mixed propositions |
| inspection_lane; inspected_channels | TEXT, STILL_IMAGE, BUNDLE_MEDIATED, or CONTINUOUS_AV and the channels actually inspected |
| observation_status | REPORTED or ANCHORED under the companion/profile; neither is a confidence score |
| worker_id; exposure_record; contribution_path | Actual producing worker, its knowledge/exposure declaration, and recoverable independent contribution |
| proposition; reasoning | Concrete statement, distinguishing what was seen/heard/read from the interpretation drawn |
| support; counterevidence; alternatives | Positive evidence, material conflicting evidence, and credible competing explanations |
| likelihood; confidence; limitations | Likelihood only when relevant; analytical confidence with reasons; missing evidence and measurement limits |
| acceptance_record; record_state | Accepted-current or unresolved after a valid transaction; candidate status remains in the run-local homes |
| superseded_record; revision_ids; dependent_paths | Earlier record if any, revision history, and known propagation destinations |

UNKNOWN means the field was considered but not established. NOT_INSPECTED identifies an omitted channel or interval. NOT_APPLICABLE requires a reason. NONE is used only when the relevant scope was examined and none was found. An empty cell never silently means absence.

## Locator contract

A locator records source ID, episode, source-clock start/end, the surrounding contextual interval, and why that context is sufficient. Add source-language cue/line identifiers and a brief wording anchor when lexical meaning matters; add frame/shot references when relevant. A word claim requires a checked text basis or an explicitly uncertain listening transcription.

Record derivative-clock offsets and calibration references when using a clip, transcode, bundle, subtitle track, or contact sheet. Source-clock navigation and measurement precision are different. Do not infer subsecond coordination from coarse sampling, rounded timestamps, or a navigation tolerance. Record actual visual sampling or UNKNOWN and any transformation that might affect motion, color, timing, or sound. Link unresolved source problems to the [anomaly ledger](../01%20Source%20Lock%20and%20Inventory/MAEBASHI_SOURCE_ANOMALY_LEDGER.md).

Two derivative presentations of the same source are not independent source provenance. Complementary channels, an adequately independent inspection, or deterministic measurement may corroborate an observation while retaining that shared-source limitation. A receiving analyst records another worker's account as reported evidence and verifies its anchoring through the required inspection or acceptance route; do not pretend the receiver personally perceived an unavailable channel. A recognizable voice, camera focus, lyric pronoun, or subtitle position alone does not settle speaker, singer, addressee, or motive.

## Material claims and prospective hypotheses

Create a claim record when a proposition materially supports a character model, causal account, specialist synthesis, disputed quotation, or correction. Local observations may remain in their reading with a locator; do not atomize every sentence.

A prospective hypothesis preserves its original formulation, entering horizon, supporting evidence, plausible alternatives, and observable indicators that would strengthen, weaken, or invalidate it. Subsequent episodes append adjudications; they never rewrite the original prediction. A retrospective explanation first formed after Episode 12 is labeled retrospective, even when it concerns Episode 01.

Each V1 audit intake identifies the exact artifact and section, its frozen comparison basis, the original proposition, and every applicable later correction already present in V1. Separate audit coverage from outcome: UNREVIEWED, IN_REVIEW, and ADJUDICATED describe work performed, not whether a claim survived. A rediscovered V1 correction is not a newly discovered V2 correction. Track a corrected claim's downstream dependents that may still rely on its earlier form.

## Revision and propagation contract

| Disposition | Use |
|---|---|
| PRESERVE | Existing proposition survives the tested evidence at its stated boundary |
| STRENGTHEN | New adequate evidence improves support without changing the proposition |
| REVISE | Wording, scope, causal account, or interpretation changes materially |
| DOWNGRADE | Support or confidence is weaker than previously represented |
| REJECT | The proposition is contradicted or its essential asserted basis fails |
| OPEN | Available evidence does not resolve the material dispute |

A revision records the before and after formulations; source locators; independent contributions; counterevidence; decision and rationale; remaining uncertainty; integrator; acceptance boundary; and all affected ledger, synthesis, or monograph paths. The disposition itself is not authority promotion. A newly discovered finding without a V1 equivalent is recorded as a new claim, not forced into PRESERVE or REVISE.

Append revision events and preserve prior formulations. A current projection may be updated by a targeted edit once the event is recorded, but frozen episode readings, prospective states, independent contributions, and V1 prose remain untouched. If a material dependent document has not yet been repaired, keep its exact defect and blocker visible in the current map or audit home. Do not mark the revision integrated while a dependent current claim still presents the rejected formulation without qualification.

When the first accepted records are added, update each affected home's initialization statement and source-boundary metadata to reflect its actual accepted scope. Retain the historical bootstrap state in the bootstrap manifest and Git history.

## Current locator register

No locators are admitted.

| Locator ID | Episode and source ID | Source interval / text basis | Coverage and calibration reference | Linked observations |
|---|---|---|---|---|

## Current claim register

No V2 claims are accepted.

| Claim ID | Proposition and horizon | Evidence and counterevidence | Confidence and limits | Acceptance / revision reference |
|---|---|---|---|---|

## Prospective hypothesis history

No hypotheses have been recorded.

| Hypothesis ID | Original proposition and horizon | Discriminating indicators | Later adjudication and source | Original freeze reference |
|---|---|---|---|---|

## Revision history

No V1 claim audit or V2 revision has occurred.

| Revision ID | Claims and prior formulations | Disposition and source basis | Accepted result / unresolved limits | Propagation and acceptance record |
|---|---|---|---|---|
