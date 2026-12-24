---
title: "Days with My Stepsister — Synthesis run GIMAI-SYN-01"
artifact_id: GIMAI_SYNTHESIS_RUN_01
artifact_type: transaction_record
version: "0.7"
status: canonical
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
authority_generation: GIMAI-INITIAL
authority_scope: "Scope, evidence basis, topology, gates and state of the post-sequential run; no literary findings"
source_boundary: "Japanese light-novel main volumes V01-V18 and the side volume another days (AD); anime, manga, web and YouTube material, translations and external commentary excluded; the author's essays in AD are a separate creator-statement lane, never evidence about a character"
created: 2026-12-24
last_updated: 2026-12-24
do_not_use_as_literary_evidence: true
---

# Synthesis run GIMAI-SYN-01

The owner authorized this run by a written assignment on 2026-12-24. It turns the closed sequential corpus into an audit of the evidence, specialist studies, character monographs, relationship studies, a full synthesis and operational models. It admits no source, reopens no volume and does not move the high-water mark, which stays V18. The sequential runs `GIMAI-RUN-01` and `GIMAI-RUN-02` are completed.

## Evidence basis

| Item | Value |
|---|---|
| Evidence snapshot named by the [checkpoint after V18](GIMAI_CHECKPOINT_V18.md#the-evidence-snapshot) | `ebd1b5116a8b834b3809489e00a15ab6808b8ff9` |
| Admitted after the snapshot | The rewording of the twenty-one readings (`9a089f7fe`, `525546046`; no claim changed), the participants' notes (merge `aa2cd8f56`), the closing of `GIMAI-RUN-02` (`ec5106faf`) |
| Audited state | `ec5106faf`; its ledgers and claim register are those of the snapshot |
| Basis for authorship | The ledgers and the claim register in the commit that adds the accepted [readiness audit](../audits/GIMAI_SYNTHESIS_READINESS_AUDIT.md), with the bounds stated there |
| Source witnesses | The nineteen EPUBs of the [source lock](../GIMAI_SOURCE_INVENTORY_AND_LOCK.md). All nineteen SHA-256 values were recomputed on 2026-12-24 and agree with it |
| Method and architecture | [Method](../GIMAI_ANALYTICAL_METHOD.md) 1.4; [architecture](../GIMAI_SYNTHESIS_ARCHITECTURE.md) 1.6 |
| Governance | `main` at `5ef05f4a5`: handoff contract 1.5 with the impersonal analytical voice (pull request 1076, merged 2026-12-24), initiation policy 1.13 with the monograph standard, generic character reconstruction method |
| Not canonical | Pull request 1059, the unified format for character models, is an unmerged draft. Models follow the reconstruction method on `main`; what a later conversion would need is noted with them |

## Topology and exposure

Every participant works in a separately initialized context of one model family, Claude (the coordinator observes Opus 5.6; participants report what they can observe). Fresh contexts are not independent model families, and no human reader and no other model family has taken part. Reasoning settings are recorded only as far as they can be observed.

| Role | Rule in this run |
|---|---|
| Coordinator | Scope, scheduling, evidence routing, mechanical checks, state, repository. Authors no study, monograph or model |
| Evidence auditors | Eleven lanes, none of which authors a later artifact. Blind source packets precede the wording of the claims they test |
| Evidence integrators | Three, each for its own rows, and a second reader for what they had left open; they hand in exact replacements, which one script enters |
| Authors | One accountable author for each artifact, working from the source and the audited ledgers |
| Reviewers | One independent reviewer for each artifact, who chooses diagnostic passages and rival readings from the source before opening the draft |
| Synthesis principal | A fresh context that has written none of the preceding artifacts |

Authors and reviewers propose ledger changes; only the integrator of a phase enters them. The author's essays stay a separate lane throughout.

## Gates

1. *Audit gate.* No substantive authorship before the [readiness audit](../audits/GIMAI_SYNTHESIS_READINESS_AUDIT.md) is accepted by a reviewer who took no part in it. An issue that stays open can block one artifact without blocking the others; the block is entered below.
2. *Artifact gate.* An artifact is `ACCEPTED` when an independent review has been answered finding by finding (adopted, adopted with qualification, rejected with evidence, unresolved), material corrections have been rechecked, quotations and locators pass the mechanical check, and the editorial check of contract section 15.6 is recorded. A monograph also passes the separate tests of self-containment and fidelity.
3. *Order.* Studies and monographs follow the audit gate; relationship studies use the accepted monographs; the full synthesis follows all of them; models follow the monographs and studies they rest on.
4. *Models.* An accepted monograph does not establish readiness for a model. A model claims no capability grade; that assessment belongs to a separate role.

## State

`PLANNED`, `DRAFTED`, `IN_REVIEW`, `ACCEPTED`, `DEFERRED`. Outcomes on persons use the vocabulary of the [character ledger](../GIMAI_CHARACTER_RELATIONSHIP_AND_VOICE_LEDGER.md#monograph-qualification).

| Phase | Artifact | State | Notes |
|---|---|---|---|
| I | Readiness audit | ACCEPTED | Eleven lanes, integration, second reading and two independent reviews, 2026-12-24 ([review](GIMAI_SYN_REVIEW_PHASE_I.md)) |
| II | [Narration, focalization and epistemic asymmetry](../specialists/GIMAI_SPECIALIST_NARRATION_FOCALIZATION_AND_EPISTEMIC_ASYMMETRY.md) | ACCEPTED | Version 1.5, 2026-12-24 ([review](GIMAI_SYN_REVIEW_PHASE_II.md); corrected in [phase IV](GIMAI_SYN_REVIEW_PHASE_IV.md)) |
| II | [Negotiation, family, intimacy and care](../specialists/GIMAI_SPECIALIST_NEGOTIATION_FAMILY_INTIMACY_AND_CARE.md) | ACCEPTED | Version 1.4, 2026-12-24 ([review](GIMAI_SYN_REVIEW_PHASE_II.md); corrected in [phase III](GIMAI_SYN_REVIEW_PHASE_III.md)) |
| II | [Japanese voice and linguistic characterization](../specialists/GIMAI_SPECIALIST_JAPANESE_VOICE_AND_LINGUISTIC_CHARACTERIZATION.md) | ACCEPTED | Version 1.3, 2026-12-24 ([review](GIMAI_SYN_REVIEW_PHASE_II.md); corrected in phases [III](GIMAI_SYN_REVIEW_PHASE_III.md) and [IV](GIMAI_SYN_REVIEW_PHASE_IV.md)). No native reader has judged the statements on register |
| II | [Ordinary life, material conditions and social institutions](../specialists/GIMAI_SPECIALIST_ORDINARY_LIFE_MATERIAL_CONDITIONS_AND_INSTITUTIONS.md) | ACCEPTED | Version 1.1, 2026-12-24 ([review](GIMAI_SYN_REVIEW_PHASE_II.md)) |
| III | Monographs: Yuta, Saki, Akiko, Taichi, Maaya, Maru, Shiori, Kozono, Kudo, Ruka, Melissa, Fujinami, Mayu, Kikuchi | ACCEPTED | The fourteen of the assignment, 2026-12-24 ([review](GIMAI_SYN_REVIEW_PHASE_III.md)); paths and subjects in the [entry page](../CURRENT_STATE_AND_CORPUS_MAP.md#accepted-character-monographs) |
| III | Monographs added: Kyoka, Yoshida, Nakamura | ACCEPTED | Raised at the audit gate; an expansion of the plan, 2026-12-24 ([review](GIMAI_SYN_REVIEW_PHASE_III.md)) |
| IV | Yuta and Saki; Akiko and Taichi; the household; Maaya and Maru; other attachments and boundaries | ACCEPTED | 2026-12-24 ([review](GIMAI_SYN_REVIEW_PHASE_IV.md)); paths in the [entry page](../CURRENT_STATE_AND_CORPUS_MAP.md#accepted-relationship-studies) |
| V | [Full series synthesis](../synthesis/GIMAI_SERIES_SYNTHESIS.md) | ACCEPTED | 2026-12-24 ([review](GIMAI_SYN_REVIEW_PHASE_V.md)) |
| VI | Models: [Yuta](../reconstruction/GIMAI_MODEL_YUTA.md), [Akiko](../reconstruction/GIMAI_MODEL_AKIKO.md), [Taichi](../reconstruction/GIMAI_MODEL_TAICHI.md) | ACCEPTED | Version 1.2 each, 2026-12-24 ([tests](GIMAI_SYN_REVIEW_PHASE_VI.md)) |
| VI | Model: Saki | IN_REVIEW | First test done; under revision |
| VI | Models: Maaya, Maru, Shiori; others only where the evidence supports use | PLANNED | |

## Deviations from the assignment

| Date | Deviation | Ground |
|---|---|---|
| 2026-12-24 | Seventeen monographs in place of fourteen, and thirty-four artifacts in place of thirty-one | The audit and its review raised Kyoka, Yoshida and Nakamura ([decision](GIMAI_SYN_REVIEW_PHASE_I.md#qualification)) |
| 2026-12-24 | The row histories of the claim register and the chronology ledger were divided from them | Size limit of the repository; the owner agreed |

## Resuming

An interrupted run resumes from the table above and from the last commit on `series/days-with-my-stepsister` that changes this file. Working files, briefs and unreviewed drafts stay outside Git.
