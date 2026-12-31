---
title: "Genshin Impact: series ledger"
artifact_id: GENSHIN_SERIES_LEDGER
artifact_type: project_state_claims_and_reconciliation_ledger
series: GENSHIN
version: "1.0"
generation: SERIES_INITIAL
status: canonical
scope: "Series-level state, claims and reconciliation rows for both missions; Furina V1 keeps its nine ledgers"
authority_scope: source_bounded_initial_design_only
source_boundary: "No source accepted or admitted at series level; Furina V1 locked at 7.0.0; a later 7.2.0 extraction is reported only"
canonical_home: "series/genshin-impact/03 Longitudinal Ledgers/GENSHIN_SERIES_LEDGER.md"
created: 2026-12-31
last_updated: 2026-12-31
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Genshin Impact: series ledger

## 1. What is recorded here

This ledger keeps what accepted series-level readings and studies establish. Both missions write to it, through the integrator.

| Part | ID | Records | Rows today |
|---|---|---|---|
| State | `GEN-S<nnn>` | How a person, relationship, institution, rule or state of knowledge stands at a point in the story | 0 |
| Claims | `GEN-C<nnn>` | Interpretations with their evidence, rivals and history; themes; forecasts | 0 |
| Reconciliation | `GEN-X<nnn>` | Disagreements between accepted results, and how each was settled | 0 |

**Accepted story blocks: 0. Accepted studies: 0.** State and claim rows are written only in the transaction that accepts a reading or study, or that applies a reconciliation decision. Reconciliation rows follow the acceptance.

Furina V1's nine ledgers in this folder keep their own IDs and are not merged, extended or copied here.

**Who may open this file.** The reading team does not. It works from packets built by selecting rows ([architecture, Section 5](../00%20Frameworks%20and%20Methods/GENSHIN_SERIES_SYNTHESIS_ARCHITECTURE.md#5-who-reads-who-reviews-who-may-know)).

**No row holds later knowledge.** A state or claim row from a story reading never names an identity the story still hides, a character claim ID, or anything seen by accident. A later block that explains an earlier event adds a new row. The earlier row is not changed and carries no pointer to the new one.

## 2. Fields common to all rows

| Field | Content |
|---|---|
| `id`, `kind`, `date` | Stable ID, never reused; kind as listed below; date of the transaction |
| `from` | The accepted reading or study that supports the row, which of the two it is, and its horizon |
| `witness` | Source alias, language and locators |
| `provenance` | The weakest provenance among the layers used |
| `disclosed_at` | The latest block on which the row rests, where a player on the ordinary route can first know it, or `UNKNOWN` |
| `in_world_time` | Position in the world's history and how secure it is, or `UNKNOWN` |
| `selectors` | Choice or ending, unlock condition, event window, region, frame (dream, performance, embedded story). `NONE` if the statement holds on every route. `OPTIONAL_ONLY` if it is known only from optional material |
| `evidence_type` | `SHOWN`, `REPORTED` with the speaker, or `INSTITUTIONAL_STATEMENT` |
| `validated_through`, `last_retested` | The release up to which the row was checked against accepted source, and the date |
| `replaces` | The earlier row that this one corrects or withdraws, or `NONE` |

Rows are added oldest first. The row that no later row replaces is the current one. For a packet, a replacement that the reader may not yet see does not count, unless the old row was an error. The integrator works this out when selecting rows. A retest that changes nothing updates only `validated_through` and `last_retested`.

## 3. State rows

| Kind | Fields in addition to Section 2 |
|---|---|
| `CHARACTER` | Person; condition before and after; the act or event that changed it; goal; constraint; ordinary or crisis setting; the moment in which the trait could have shown |
| `RELATION` | From A to B, one direction for each row; knowledge, trust, dependence, power, conflict, affection or care, what A expects of B, form of address, and others the evidence calls for; what changed |
| `KNOWLEDGE` | Who knows, believes or conceals what, from when, and by what means |
| `INSTITUTION` | Name and aliases; authority claimed and its basis; leadership; members and internal divisions; resources; means of force; who disputes its legitimacy; its public account and who speaks it; directed relations with other bodies; rival reading |
| `WORLD_RULE` | The rule as shown or stated; who states it and with what interest; instances; exceptions; cost; conflict with other rows |
| `CHRONOLOGY` | Two events, their relation in time, the basis and its security |

A change of role, knowledge or relationship is not by itself a change of character. Each is recorded in its own row. A row that says a person changed meets the rule in the [contract, Section 4.5](../00%20Frameworks%20and%20Methods/GENSHIN_SERIES_CHARACTER_AND_RECONSTRUCTION_CONTRACT.md#45-claims-about-change) and lists the missing main-story sequences.

## 4. Claims

| Kind | Fields in addition to Section 2 |
|---|---|
| `CLAIM` | The proposition; type of statement ([method, Section 9](../00%20Frameworks%20and%20Methods/GENSHIN_SERIES_ANALYTICAL_METHOD.md#9-judging-evidence)); support; strongest contrary evidence; best rival reading; what would decide; limits; `depends_on_character`; story question addressed |
| `THEME` | A proposition, not a single word; instances; what each instance changes; a counter-instance; formal means; strongest rival |
| `FORM` | A wording or design feature and what it does; language and witness; what the other official versions show |
| `FORECAST` | Expectation, conditions, when it was frozen, exposure of the person who made it, and later outcome: `SUPPORTED`, `PARTLY_SUPPORTED`, `CONTRADICTED`, `NO_DIAGNOSTIC_OPPORTUNITY`, `CONFOUNDED` or `UNRESOLVED`. Entered only after the block's freeze |

**`depends_on_character`** is `NONE`, or `UNASSESSED` together with the motive that the claim assumes. When a character finding later bears on that motive, the link between the two claims is made in a reconciliation row.

**Revision.** A claim changes only through a new entry with one of these results: `PRESERVE`, `STRENGTHEN`, `REVISE`, `DOWNGRADE`, `REJECT`, `OPEN`. The entry gives the evidence and the earlier wording. `STRENGTHEN` needs evidence independent of what the claim already rests on. A second rendering of the same scene, a rerun or an unchanged line in a new release is not independent.

## 5. Reconciliation and contradictions

A row is opened when two accepted results disagree, when two sources inside the work contradict each other in a way that affects a claim, or when a series result bears on Furina V1. The procedure is in the [architecture, Section 6.2](../00%20Frameworks%20and%20Methods/GENSHIN_SERIES_SYNTHESIS_ARCHITECTURE.md#62-reconciliation). These rows are closed to every reading team.

| Field | Content |
|---|---|
| `direction` | `STORY_TO_CHARACTER`, `CHARACTER_TO_STORY`, `SOURCE_CONFLICT`, `RELEASE_CHANGE` or `SERIES_TO_FURINA_V1` |
| `between` | Both artifacts, their horizons and the claim IDs concerned |
| `source_check` | Passages read again, including the strongest contrary case |
| `cause` | Source revision, identity or join error, chronology, branch or unlock, perspective, localization, or real disagreement |
| `decision` | One of the six results in Section 4, with the reason. `OPEN` keeps both accounts, each with the evidence that would decide it |
| `applied_to` | Rows and documents updated; documents, models, tests and assessments marked stale; errata that wait because they rest on later material |
| `withhold_until` | The block before which the outcome must not reach a story reader |
| `decided_by`, `closed_by` | Integrator, and a reviewer who did not make the decision |

## 6. Transactions

One line for each accepted reading or study and each applied reconciliation decision: date; artifact; rows added; state fields advanced; integrator; reviewer. None recorded.

## 7. History

| Date | Version | Change |
|---|---|---|
| 2026-12-31 | 1.0 | Ledger created with row definitions and no rows |
