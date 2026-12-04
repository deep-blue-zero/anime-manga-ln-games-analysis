---
title: ROAD TO THE TOP Character and Relationship State Ledger
artifact_id: UM_RTTT_CHARACTER_AND_RELATIONSHIP_STATE_LEDGER_GM
artifact_type: character_relationship_state_ledger
series: uma-musume
installment: road-to-the-top
generation: V1
team_owner: gemini
team_namespace: GM
schema_only: true
version: "1.1"
status: draft_noncurrent
scope: Evidence-bounded character states and directed interpersonal changes
source_boundary: "Blu-ray theatrical film only; independent team readings remain noncurrent; zero canonical narrative records"
created: 2026-12-04
last_updated: 2026-12-04
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
---

# Character and relationship state ledger

This ledger preserves what changes, for whom, under which conditions, and when that change becomes knowable. It implements the [analytical method](../../../00_Method/UM_RTTT_ANALYTICAL_METHOD.md) and routes interpretations through the [claim ledger](UM_RTTT_CLAIM_INTERPRETATION_LEDGER.md). **Accepted character states: 0. Accepted relationship states: 0.** A name in the roster is an identity reservation, not an observed trait or a monograph qualification.


## Team-local initialization

This is the Gemini team's initialized noncurrent working schema, derived from the shared canonical ledger of the same responsibility. **Working observations and analytical records: zero.** No source reading, observation freeze, review result or canonical acceptance is claimed. The shared [canonical schema](../../../03_Ledgers/UM_RTTT_CHARACTER_AND_RELATIONSHIP_STATE_LEDGER.md) retains its own empty accepted state.

Only this team's integrator writes this ledger. Keep the `GM` namespace on every allocated observation, state, claim, race and refined hypothesis. Use `team_review_state` for internal adopted/qualified/rejected/open findings while `record_state` remains `DRAFT`, `DISPUTED`, `CORRECTED` or `WITHDRAWN`; reserve canonical `ACCEPTED` for the later authorized canonical transaction. A team freeze does not change authority status or advance accepted high-water. The common schemas below retain canonical acceptance criteria for that later stage; they are not permission to promote this counterpart.

When real authorized reading begins, change `schema_only` to false, record the actual literary-evidence role and populate only source-grounded entries with capability and exposure limits. Preserve `draft_noncurrent`, empty supersession lists and `do_not_use_as_current_authority: true` through the independent package freeze and publication. Do not read or mutate the other team's analytical counterparts before the observation and interpretation freezes.

## Film scope and independent-team record envelope

The sole intended primary narrative corpus is the supplied Blu-ray theatrical film, source unit `RTTT_FILM_BD`, witness `UM-RTTT-2024-FILM-BD-W01`. The complete film is one substantive unit. Sequence checkpoints preserve chronological knowledge and resumability; they do not create independently admitted episodes. The original episodic schemas are historical; no episodic witness is presumed available or admitted.

During the independent readings, the shared canonical ledger retains **zero accepted records**. Each team writes only its own counterpart under `07_Pre_Reconciliation/codex/03_Ledgers/` or `07_Pre_Reconciliation/gemini/03_Ledgers/`, relative to the installment root. The [independent-team contract](../../../00_Method/UM_RTTT_INDEPENDENT_TEAM_CONTRACT.md) owns the common schema, namespace rules and later reconciliation mappings. Team-internal adoption is not canonical acceptance; no team observation or claim enters this accepted ledger before a separately authorized cross-model reconciliation and acceptance transaction.

Every film record carries this envelope in addition to the responsibility-specific schema below:

```yaml
source_unit: RTTT_FILM_BD
team_owner: gemini
team_namespace: GM
analytical_basis_commit: TEMPLATE_VERIFIED_INTEGRATED_ARCHITECTURE_COMMIT
sequence_checkpoint_ids: []
contributor_and_contribution_ref: TEMPLATE
observation_freeze_ref: TEMPLATE
source_id: UM-RTTT-2024-FILM-BD-W01
source_sha256: TEMPLATE_VERIFIED_MANIFEST_HASH
selected_streams: {video: TEMPLATE_ABSOLUTE_INDEX, audio: TEMPLATE_ABSOLUTE_INDEX, subtitle: TEMPLATE_ABSOLUTE_INDEX}
japanese_language_witness_ref: TEMPLATE
source_interval_ms: {start: TEMPLATE_INTEGER, end: TEMPLATE_INTEGER}
cue_or_frame_ref: TEMPLATE_OR_NOT_APPLICABLE
source_clock: SOURCE_PRESENTATION_TIME_ZERO
neutral_source_anchor: TEMPLATE_HASH_STREAMS_HALF_OPEN_MS_AND_CUE_OR_FRAME
inspection_coverage_ref: TEMPLATE_ACTUAL_CHANNELS_AND_INTERVALS
epistemic_basis: TEMPLATE_OBSERVATION_EXPLICIT_STATEMENT_INFERRED_STATE_INTERPRETATION_HYPOTHESIS
team_review_state: TEMPLATE_PENDING_ADOPTED_QUALIFIED_REJECTED_OPEN
canonical_acceptance: PENDING_CROSS_MODEL_RECONCILIATION
later_reconciliation_mapping_ref: UNASSIGNED
```

Use continuous `HH:MM:SS.mmm` source presentation time and half-open integer-millisecond intervals throughout; retain original PTS/time-base or sample positions for finer measurements. A neutral interval anchor identifies source material, not an agreed scene, observation or interpretation. Team IDs carry `RTTT-BD-CX-` or `RTTT-BD-GM-` before the object kind and monotonic counter. Never erase the team namespace or equate different observations merely because their intervals overlap. The common contract supplies stable later mappings without changing frozen IDs.

## Reserved identities

| Local key | Canonical Latin-script name | Japanese name | Narrative-state boundary |
|---|---|---|---|
| `NTR` | Narita Top Road | ナリタトップロード | Unobserved |
| `ADV` | Admire Vega | アドマイヤベガ | Unobserved |
| `TMO` | T.M. Opera O | テイエムオペラオー | Unobserved |

Add other characters only after identity and source appearance are established; retain the authoritative Japanese spelling and record aliases without conflating historical horse and fictional character. Trainer, teammate, supporter and rival are roles to investigate, not preloaded states. Do not infer anyone's behavior from a franchise profile or real horse biography.

## Character-state schema

Allocate `RTTT-BD-CX-CS0001` or `RTTT-BD-GM-CS0001` only after observing a film source interval. The following is an **unallocated template**.

```yaml
character_state_id: TEMPLATE_UNALLOCATED
character_key: TEMPLATE
source_unit: RTTT_FILM_BD
sequence_checkpoint_ids: []
source_id: TEMPLATE_MANIFEST_ID
source_interval: {start: TEMPLATE, end: TEMPLATE}
scene_id: TEMPLATE
observation_ids: []
entering_state_ref: TEMPLATE_OR_FIRST_OBSERVED
dramatic_time: TEMPLATE
disclosure_time: TEMPLATE
knowledge_boundary: TEMPLATE_FILM_CHECKPOINT_AND_INTERVAL
explicit_self_report: TEMPLATE_OR_NOT_EXPRESSED
other_character_attribution: TEMPLATE_OR_NONE
observed_actions_and_decisions: TEMPLATE
observed_expression_gesture_and_delivery: TEMPLATE_WITH_CHANNEL_LIMITS
stated_goal_or_obligation: TEMPLATE_OR_UNAVAILABLE
interpreted_emotional_psychological_motivational_state: TEMPLATE_OR_OPEN
public_presentation_vs_private_witness: TEMPLATE_OR_UNTESTED
trigger_and_response: TEMPLATE
consequence_and_exit_state: TEMPLATE_OR_UNRESOLVED
constraints_or_counterexamples: []
state_change_or_later_disclosure: TEMPLATE_CHANGE_DISCLOSURE_UNCERTAIN
claim_ids: []
alternative_explanations: []
evidentiary_strength: TEMPLATE_HIGH_MODERATE_LOW_UNASSESSABLE
critical_review_and_reconciliation_ref: TEMPLATE
record_state: DRAFT
```

Keep observation and interpretation visibly separate. A character saying she is confident supports a self-report; it does not by itself establish confidence. Distinguish outward performance, observed choices, interior speech and another character's attribution. Psychological descriptions remain evidence-bounded interpretations, never clinical diagnoses. A goal, fear or obligation not expressed or tested remains unknown.

## Directed relationship schema

Allocate `RTTT-BD-CX-RS0001` or `RTTT-BD-GM-RS0001`. A relationship state is directional: A's conduct toward B does not establish B's reciprocal feeling. Link two records when mutuality is actually supported. Use named participants rather than pronouns whose referent is unclear.

```yaml
relationship_state_id: TEMPLATE_UNALLOCATED
source_unit: RTTT_FILM_BD
sequence_checkpoint_ids: []
source_id: TEMPLATE_MANIFEST_ID
source_interval: {start: TEMPLATE, end: TEMPLATE}
from_character: TEMPLATE
to_character_or_group: TEMPLATE
scene_id: TEMPLATE
observation_ids: []
entering_relationship_ref: TEMPLATE_OR_FIRST_OBSERVED
interaction_and_context: TEMPLATE
verbal_address_and_register: TEMPLATE_OR_UNAVAILABLE
gesture_proximity_shared_activity: TEMPLATE_OR_NOT_OBSERVED
support_competition_disclosure_or_boundary: TEMPLATE
response_and_reciprocity: TEMPLATE_OR_UNKNOWN
interpreted_relationship_change: TEMPLATE_OR_OPEN
alternative_readings: []
counterevidence_and_asymmetry: []
knowledge_boundary: TEMPLATE
related_character_state_ids: []
claim_ids: []
evidentiary_strength: TEMPLATE
critical_review_and_reconciliation_ref: TEMPLATE
record_state: DRAFT
```

Consider friendship, admiration, rivalry, recognition, intimacy and romantic subtext as potentially different readings. Preserve alternatives when the source does not decide between them. Emotional intensity, physical closeness or a supportive gesture alone does not establish romantic intent. Negative evidence requires a real opportunity in the inspected source; a relationship dimension not tested is `UNTESTED`, not absent.

## Prospective and longitudinal discipline

At each sequence checkpoint's entering boundary, reference only earlier inspected film states in that team's own ledger. Record local events before adding a film-end retrospective interpretation. Preserve a pre-disclosure reading even if later film evidence changes it. Historical knowledge, original episodic material, games and other anime are excluded from the character's knowledge state unless this film itself establishes the information.

Track situational variation: conduct under pressure versus ordinary interaction, speech versus action, effort versus self-presentation, response to another's success versus one's own result, and what remains unknown. These are questions, not required traits for the three leads. A single action cannot establish a durable behavioral rule without a bounded rationale and a counterexample search.

## Qualification and portrait responsibility

This ledger supplies evidence for later character and relationship synthesis; it is not a substitute for a self-contained portrait. At specialist-synthesis readiness, assess every character for whom admitted evidence supports differentiation, including supporting characters. Record the decision in the project's readiness audit home with identity, boundary, evidence-based rationale, largest gaps, next trigger and a real monograph path once one exists. Outcomes follow the initiation policy: `QUALIFIED_PENDING`, `COMPLETE_AT_BOUNDARY`, `DEFERRED_EVIDENCE`, `REASSESS_AFTER_REVISION`. No outcomes are assigned at bootstrap, and no placeholder monographs are created.

## Append and revision rules

New observations create new state records; they do not silently replace an earlier state. Keep each record's film checkpoint, source interval and knowledge boundary immutable. An interpretation correction adds a dated entry referencing prior/new claim states and affected records. Use `DRAFT`, `ACCEPTED`, `DISPUTED`, `CORRECTED` or `WITHDRAWN`; retain withdrawn IDs. Preserve independent specialist contributions and the integrator's critical-review dispositions through the film transaction record. A claim revision may change the current interpretation of a state without rewriting the historical observation.

## Working states

None. Film state comparisons remain unavailable until independently source-grounded records exist and pass the later canonical acceptance gate.
