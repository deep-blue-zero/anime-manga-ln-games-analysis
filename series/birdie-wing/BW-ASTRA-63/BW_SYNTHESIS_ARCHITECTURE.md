---
title: "Birdie Wing — Synthesis and Corpus Architecture"
artifact_id: BW_SYNTHESIS_ARCHITECTURE
artifact_type: synthesis_architecture
series: birdie-wing
version: "1.0.1"
status: draft_noncurrent
authority_generation: BW-ASTRA-63
authority_scope: "Operational architecture for this provisional private run only"
source_boundary: "Original foundation and private amendment through BW-E13"
created: 2026-12-11
last_updated: 2026-12-14
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
---

# Birdie Wing — Synthesis and Corpus Architecture

This INITIAL foundation governs the prospective and retrospective study of the 25 television episodes specified in the [source register](BW_SOURCE_REGISTER.md), using the [analytical method](BW_ANALYTICAL_METHOD.md). Start at the [current-state and corpus map](CURRENT_STATE_AND_CORPUS_MAP.md) for the admitted frontier and next operation. The episode sequence is the primary continuity. Candidate encodes and derivatives have separate witness identities. A subtitle variation, different cut or edition is a witness question until its relationship to continuity is established. Commentary, promotional material and spinoffs are outside the narrative scope.

## Cumulative responsibilities

| Dimension | Capture during each affected episode | Canonical home | Synthesis destination |
| --- | --- | --- | --- |
| Competition and access | Match and shot state, conditions and costs of named techniques, entry and sanctions, control of resources | [Competitive state ledger](BW_COMPETITIVE_STATE_LEDGER.md) | Golf as dramatic action, skill and opportunity |
| Character and relations | Directed changes in conduct, knowledge, promises, dependence, cooperation and rivalry | [Character and relationship ledger](BW_CHARACTER_AND_RELATIONSHIP_LEDGER.md) | Character monographs, Eve–Aoi relationship study and supported ensemble analysis |
| Material claims and evidence | Locators, opening/closing knowledge, alternative readings, later revisions, AV claims and inspection obligations | [Evidence and claim ledger](BW_EVIDENCE_AND_CLAIM_LEDGER.md), with per-episode checkpoints for freezes | All syntheses, including formal analysis |
| Episode-local detail | Scene sequence, individual word choices and one-off formal observations | Episode reading, indexed when diagnostic | Local evidence. Accumulate independently if recurrence and retrieval needs warrant it |
| Witnesses and clocks | Admission, components, audio/text identity, derivative mappings and gaps | [Source register](BW_SOURCE_REGISTER.md), narrowed in each episode checkpoint | Reproducible source access across specialists |

The three linked ledgers are initialized for day one. A single episode transaction will use `episodes/eNN/BW_ENN_DEEP_READING.md` and `episodes/eNN/BW_ENN_CHECKPOINT.md` (overall numbers). Preserve the pre-exposure freeze as a separately attributable record under the same episode folder, `BW_ENN_ENTERING_FREEZE.md`. The reading carries the source-bounded synopsis and original observations. The checkpoint carries coverage, evidence obligations, derivation and participation, adopted or open findings, and the exit state. Advance relevant ledger state and the corpus map when the transaction is accepted.

Use stable evidence references in the readings and ledgers with episode, clock and exact witness/derivative anchors. Store detail where it is first examined, including Japanese wording notes in the reading and the frame, cue or sample identity in the locator. The claim ledger records the current formulation and an append-only sequence of dispositions `PRESERVE`, `STRENGTHEN`, `REVISE`, `DOWNGRADE`, `REJECT` or `OPEN`. Later narration, a flashback or witness disagreement may change the current claim. Keep prior wording, horizons and evidence recoverable. Record whether a change concerns story time, date of disclosure to the viewer, or what each named character could know at that point. Escalate material witness/clock conflicts to the source register and material interpretive contradictions to the claim ledger. Open an evidence matrix only if linked claim records cease to support reliable retrieval.

## Ownership and reading configuration

The local analytical principal owns the canonical episode reading and ledger reconciliation. Each normal episode also has at least one independent, source-aware specialist and a distinct independent critical reviewer. Assign specialist work according to the actual scene density, starting with match conditions and visual causality, character and directed relationship evidence, or Japanese speech and audiovisual delivery when decisive. The reviewer directly examines diagnostic source intervals and tests attribution, causality, timing, counterexamples and unsupported conclusions. Standard television episodes use the full configuration. Any exceptionally bounded separately authorized unit would require a documented reason and the reduced configuration permitted by [topology Section 4.1](../../../governance/source-policies/MANGA_ANIME_EXECUTION_TOPOLOGY_AND_CAPABILITY_ROUTING_POLICY.md#multi-agent-source-reading).

Keep independent contexts within the same authorized source frontier and record their exposure before any sharing of conclusions. The checkpoint records roles, boundaries, inspected intervals/channels, material contributions and the principal's adjudication. Local orchestration owns evidence completion, including routing any required synchronized AV review to a capability-verified specialist. The repository author owns publication of the reconciled branch and the CI agent owns integration under repository controls.

Use `BOUNDED_STANDARD` for reproducible inventory and deterministic locator joins, `SUBSTANTIVE_ANALYSIS` for the episode transaction and independent review, and `DEEP_SYNTHESIS` for difficult cross-episode adjudication, monographs and convergence. The [long-series protocol](../../../governance/source-policies/MANGA_ANIME_LONG_SERIES_HYBRID_EXECUTION_PROTOCOL.md) routes retrospective synthesis to a fresh, scoped synthesis context by default. Hand over a frozen, retrievable evidence boundary with method, reading index, ledger snapshot, open issues, required channel debts and named targets. The local integrator verifies source fidelity and reconciliation on return under the [handoff contract](../../../governance/source-policies/MANGA_ANIME_ANALYTICAL_HANDOFF_AND_INTEGRATION_CONTRACT.md).

## Synthesis and completion

Anticipate two specialist workstreams. Competitive access and golf dramaturgy will ask how rules, resources, bodily limits and audiovisual presentation make play possible or foreclose it. The Eve–Aoi study will test how rivalry, attachment, mutual influence and asymmetrical options develop across settings and disclosures. In both cases record examples that cut against the dominant pattern. Review whether voice, music, stylized shot sequences or another formal dimension has independent weight at the season boundary. If independently recurrent, the required specialist convergence moves from the evidence ledger to a dedicated study.

Person-level synthesis is in scope. Use evidence of choices under differing constraints, ordinary conduct, Japanese address/speech, directed relationships, embodied performance and meaningful counterexamples from the episode reads and character ledger. At specialist readiness assess all evidenced subjects under [initiation Section 5.5.1](../../../governance/source-policies/MANGA_ANIME_PROJECT_INITIATION_AND_ARCHITECTURE_POLICY.md#self-contained-character-monograph-standard). Record the assessment boundary, outcome, rationale, gaps and review trigger in the character ledger's qualification section. Qualified subjects get a self-contained `synthesis/characters/BW_<SUBJECT_KEY>_CHARACTER_MONOGRAPH.md` with separate recorded self-containment and fidelity acceptance. A relationship receives an independent home when an evidenced sequence of reciprocal or asymmetric changes raises a question beyond the individual portraits. Formal reconstruction models and capability evaluation are deferred to separately scoped work.

1. **Sequential completion.** Every unit within the authorized bound has an accepted reading, checkpoint, ledger update and synchronized high-water mark. A completed run records its actual boundary. Full-series coverage additionally requires the entire planned episode sequence.
2. **Longitudinal reconciliation.** Resolve disordered match states, changes in knowledge, claim lineage and any gaps that would undermine dependent conclusions. Preserve material disputes with the actual unresolved evidence boundary.
3. **Specialist readiness.** Audit role gaps and confirm that each task has retrievable evidence, counterexamples, sufficient inspected channels and recorded monograph qualification decisions. Dispatch against the same scoped evidence snapshot.
4. **Full-series synthesis readiness.** Reconcile specialist premises and conclusions across both seasons. Finish required monographs and channel debts, and review how disciplinary or edition limitations constrain the integrated argument.
5. **Validation.** Review load-bearing claims against source, locators, Japanese/name accuracy and relevant counterevidence. Record semantic acceptance separately from Git preflight and exact-head audit.
6. **Frozen release.** Record the accepted boundaries and release contents, ready for byte-preserving retrieval. Correct accepted frozen checkpoints through errata or successors. Update mutable ledgers and the current map through targeted changes with traceable history.

Review this design when the first authorized run closes, at the season boundary and before specialist dispatch. Add a responsibility when recurring evidence or separate retrieval justifies it. Record a material amendment through a versioned architecture revision and the corpus map. Backfill only material gaps that existing readings and retained evidence cannot repair.

## Season 1 amendment · BW-ASTRA-63 · EVOLVING

Effective upon local adoption of BW-E13_ARCHITECTURE_REVIEW against 821f7ee826df61ef212178e890deb0ce21800694, after BW-E13. This adds a responsibility and a dependency to the INITIAL design in this generation only. The three ledger homes, prospective freezes, episode roles, other specialist questions, routing and completion gates remain in force.

**A dedicated formal study is required at specialist synthesis.** Ask how much of an action is available to the player, a witness in the scene and the viewer, and when each can understand it. Trace image scale and viewpoint, reprise, withheld movement, screen and score graphics, Japanese voice and address, musical entrances and withdrawals, effects and the placing of reactions. Include ordinary exchanges, remembered and imagined acts, broadcasts and returns across credits as well as golf. Test each proposed recurrence against a different function and at least the strongest nearby contrary account. A repeated sound may accompany one replayed action (BW-E01-EV-002, BW-E13-EV-038). Separate attacks may mark distinct contacts within a stroke (BW-E08-EV-034). New access to an earlier event can revise spectator judgment without revising anyone’s score (BW-E04-EV-002, BW-E04-EV-005, BW-E04-EV-007). A reaction or inward answer across a cut need not reach the other speaker (BW-E05-EV-033, BW-E07-EV-026, BW-E13-EV-032, BW-E13-EV-043).

**Capture and dependencies.** For consequential cases keep the source interval, evidence reference, formal action, plausible alternative, attribution and effect on the affected claim in the existing evidence and claim system, linked to competition and directed knowledge where they change. Preserve fuller Japanese, image and sound argument in the reading. When a later example changes an earlier comparison, link the prior instance and append its disposition. A new formal ledger is unwarranted while these joins work. Do not assign narrative status to recurring credit art by default.

At authorized specialist readiness give the formal analyst a common frozen evidence boundary including channel limits, negative cases and unsettled identities. Stabilize load-bearing action counts, voice assignments and disclosure boundaries before dependent conclusions on competition, relationships or individual conduct are accepted. Other studies may investigate concurrently. Where form leaves alternatives viable, carry both and delimit their effects downstream. Competition and access still owns rules, technique, opportunity and costs across household, patron and school. The Eve–Aoi study owns their reciprocal and asymmetric development. Portraits explain each person’s own decisions, including conduct with different audiences. Return contested premises to the principal for source adjudication before convergence.

**Individual assessments.** The first set at BW-E13 creates outstanding obligations in the character ledger. At an intervening episode that materially changes the evidence for a person, append that individual’s new six-field decision there, including newly evidenced subjects when differentiation becomes testable. Preserve the previous assessment and distinguish revised evidence from changed behavior. Reconsider the full field at sequential closeout and specialist readiness, including people first found outside indexed subjects. Each qualified subject requires a standalone portrait and distinct self-containment and fidelity decisions. This amendment grants no production, dispatch, publication or further source access.

[Evidence and decision](BW_ASTRA_63_SEASON_1_ARCHITECTURE_REVIEW.md) · [Private map](CURRENT_STATE_AND_CORPUS_MAP.md)
