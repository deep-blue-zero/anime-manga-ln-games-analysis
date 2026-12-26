---
title: "The Apothecary Diaries — Checkpoint and Integration Ledger"
artifact_id: AP_CHECKPOINT_LEDGER
artifact_type: checkpoint_integration_ledger
version: "1.2"
status: canonical
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
authority_generation: AP-INITIAL
authority_scope: "Accepted INITIAL checkpoint and integration ledger (G0/G1 passed; active AP-RUN-20261226-V01-V16 authorized for V01–V16; zero narrative units closed yet)"
source_boundary: "Verified local inventory: Japanese volumes 01–16 (AP-WV-0001–0016, authorized unadmitted at G1) and separate excluded simplified Chinese volume 15 (AP-WV-ZH15, NOT_ADMITTED)"
created: 2026-11-07
last_updated: 2026-12-26
---

# Checkpoint and integration ledger

## Responsibility

This register prevents source closure, ledger synchronization, synthesis readiness and reconstruction acceptance from collapsing into one “done” state. No analytical checkpoint, run, release or accepted source frontier exists at INITIAL. A bootstrap schema is not an authorization receipt.

## Operational schemas

| Register / ID | Required fields |
|---|---|
| Unit transaction `AP-TX-nnnn` | Authorized run/operation; witness and exact unit; entering/exit frontier; full reading path; component coverage; evidence/claim/serial/character/register changes or scoped no-change findings; retrieval and modality debt; reviewer; disposition; next authorized operation or NONE |
| Checkpoint freeze `AP-CP-nn` | Selected admitted boundary; exact input file set/digests and authority; preserved prospective claims/predictions; chronology and knowledge states; full reconciliation report; contradictions; role gaps; remaining source and inspection debts; release limits |
| Dependency `AP-DEP-nnnn` | Upstream witness/evidence/claim/version; downstream state/study/model/synthesis; change trigger; required review; owner; OPEN/RESOLVED_WITH_ROUTE/ACCEPTED_LIMITATION; resolution evidence |
| Role-gap `AP-RG-nnnn` | Required analytical responsibility; observed coverage; missing situations/relationships/language/forms; effect on synthesis; targeted evidence return or specialist; owner and completion criterion |
| Handoff `AP-HO-nnnn` | Base snapshot; full input/output paths/digests; witness/admission/knowledge boundary; authority generation; assigned responsibility; owners; complete transfer receipt; returned changes/limits; base-candidate-current drift result; acceptance and unresolved dependencies |
| Gate review `AP-GR-nnnn` | Architecture gate G0–G12; evidence examined; independent reviewer when required; deficiencies; pass/hold/bounded acceptance; exact accepted boundary; next permitted action |

For an authorized volume, the `AP-TX` receipt identifies independent contexts, assignments, exposure, inspected ranges, significant findings and their locators, rival explanations, critical findings, and the principal’s dispositions and outstanding obligations. Link to the sustained argument and affected claim versions. A role list alone cannot establish closure.

The scope of a no-change finding is explicit. Missing ledger rows, missing images or untested locators cannot be silently treated as “no change” or “not applicable.” Handoff fields are filled only from actual observed values; unknown model settings, hashes, authorization or review outcomes remain unknown.

## Closeout and preservation

Future closeout accepts the complete reading and synchronized registers atomically. Verify source identity and full-component coverage; retrieve central evidence; inspect strong counterreadings and ordinary-life controls; confirm no prospective leakage; verify the exact allowed next operation. If any mandatory piece is absent, leave the transaction open with a precise owner and resume instruction.

At a checkpoint, preserve full readings and a frozen claim/state view, not just a narrative summary. Establish role gaps and their effect before commissioning monographs or specialists. Later interpretive changes use the claim ledger. Frozen bytes and historic knowledge boundaries remain recoverable.

A cross-session handoff follows the [full-output contract](../../governance/source-policies/MANGA_ANIME_ANALYTICAL_HANDOFF_AND_INTEGRATION_CONTRACT.md). The receiver reads the full governing and analytical inputs. A returning draft includes complete files and change/evidence routes. The integrator compares the handed-off base, returned candidate and current target before acceptance; branch movement is a reason for reconciliation, never blind replacement or loss of prior argument.

## Current gate state

| Gate / obligation | Current state | Required evidence |
|---|---|---|
| G0 foundation semantic review | `PASSED` (`AP-GR-0001`, 2026-12-26) | Independent read-only review (`ap_foundation_reviewer`, requested `Gemini Neon (XHigh)`) verified all 16 duties (§5.1–§5.16), §5.3 synopsis, §5.5.1 monograph qualification route, root uniqueness, and targeted v1.3 live-governance amendments (`AP_ANALYTICAL_METHOD.md` v1.3, `AP_SYNTHESIS_ARCHITECTURE.md` v1.3, `CHARACTER_RELATIONSHIP_AND_REGISTER_LEDGER.md` v1.1). |
| G1 source admission/run | `PASSED` (`AP-GR-0002`, 2026-12-26); `SEQUENTIAL_ANALYSIS_LOCK = OPEN` | Explicit owner authorization for `AP-RUN-20261226-V01-V16` (`continuous_sequential`, Japanese V01–V16, `AP-ZH-HANS-V15` excluded), independent verification of all 17 local EPUB digests/CRCs/OPF/images/script ratios (`ap-epub-v1.0`), V15 UUID-collision lock, V12–V16 direct untouched parse, and direct `TEXT` + `STILL_IMAGE` capability probe (`V01 S00-I01`). Next operation: `V01`. |
| G2 sequential closure | `IN_PROGRESS` (`0/16` closed; next `V01`) | Actual inspected units (`AP-JP-V01`–`V16`) and accepted atomic `AP-TX` transactions |
| G3 longitudinal reconciliation | NOT_STARTED (scheduled checkpoints `AP_CP01`–`AP_CP04`, cadence `<= 4` volumes) | Cross-unit state and contradictory evidence reconciled at a frozen boundary |
| G4 claim stabilization | NOT_STARTED | Tested locators, retained alternatives and propagated revisions |
| G5 character/specialist readiness | NOT_STARTED | Role-gap and context-coverage review; source-complete is not synthesis-ready |
| G6 specialists/monographs | NOT_STARTED (outside `AP-RUN-20261226-V01-V16` publication scope) | Complete scope-specific arguments and evidence |
| G7 specialist convergence | NOT_STARTED (outside run scope) | Cross-specialist reconciliation, or explicit evidence-based rationale for no independent specialists |
| G8 integrated synthesis readiness | NOT_STARTED (outside run scope) | Complete adequate inputs and resolved/bounded dependencies |
| G9 continuous synthesis acceptance | NOT_STARTED (outside run scope) | Sustained integrated argument retaining causal, language and relationship detail |
| G10 reconstruction evaluation | NOT_ASSESSED | Independent, exposure-controlled held-out assessment; exposed tests labeled RETROSPECTIVE_CONSISTENCY_TEST |
| G11 final validation | NOT_ASSESSED | Actual-file authority, retrieval, depth and name/reference checks |
| G12 release/freeze | NOT_ASSESSED | Frozen defined corpus, limits, authority review and designated integration checks |

## Gate review records (`AP-GR`)

| Gate Review ID | Gate & Date | Evidence examined | Independent reviewer & runtime provenance | Deficiencies / targeted actions | Verdict & exact accepted boundary | Next permitted action |
|---|---|---|---|---|---|---|
| `AP-GR-0001` | G0 Foundation Semantic Review (`2026-12-26`) | All 9 tracked files in `series/the-apothecary-diaries/`, live Initiation Policy v1.13, Topology v1.5, Continuation v1.4, Handoff Contract v1.6, Long-Series v1.3, Reasoning v2.5, Medium/Lane v1.2, `project-initiation-gate.json`, and corpus registries | Independent read-only subagent `ap_foundation_reviewer` (requested `Gemini Neon (XHigh)`; isolated context separate from parent; internal model ID and reasoning control not exposed by runtime and recorded `UNKNOWN`; `PRETRAINING_FAMILIARITY_QUARANTINED`; zero narrative read) | Foundation sound across all 16 duties, §5.3 synopsis, and §5.5.1 monograph route; identified 3 targeted prospective live-governance alignments applied in activation commit (`AP_ANALYTICAL_METHOD.md` v1.3 for handoff §15.2/§15.6–§15.9 and `artifact_type`; `AP_SYNTHESIS_ARCHITECTURE.md` v1.3 for standing 3-specialist + 2-pass critic topology and pre-dispatch §15 duty; `CHARACTER_RELATIONSHIP_AND_REGISTER_LEDGER.md` v1.1 for `AP-SUB-nnn` §15.2 name fields) | `PASS`; accepted INITIAL foundation (`AP-INITIAL`) for `series/the-apothecary-diaries/` with targeted prospective v1.3/v1.1 amendments | Proceed to G1 (`AP-GR-0002`) |
| `AP-GR-0002` | G1 Witness, Capability, & Run-Authorization Gate (`2026-12-26`) | Explicit owner authorization for `AP-RUN-20261226-V01-V16` (`V01`–`V16` Japanese only, `AP-ZH-HANS-V15` excluded), non-narrative 17-EPUB verification receipt (`ap-epub-v1.0`: `112,908,520` B JP + `11,003,624` B ZH, 17/17 SHA-256 match to 2026-10-24 audit, `0` CRC errors, `873/873` JP spine & `336/336` JP image decodes, V15 UUID collision & script separation, V12–V16 untouched direct parse), and direct `STILL_IMAGE` + Japanese `TEXT` probe on `AP-JP-V01` non-narrative cover `S00-I01` (`1768x2560` JPEG, verified title 「薬屋のひとりごと」 / `Kusuriya no Hitorigoto`, author `Natsu Hyuuga` / 「日向夏」, illustrator 「しのとうこ」, imprint 「ヒーロー文庫」) | Independent read-only subagent `ap_foundation_reviewer` (same isolated context, requested `Gemini Neon (XHigh)`, `TEXT` = `VERIFIED`, `STILL_IMAGE` = `VERIFIED`, `audio/continuous_av` = `NOT_APPLICABLE`, zero narrative prose read) + integrator direct verification of `V01 S00-I01` | None blocking; `AP-SG-001` narrowed to prospective per-volume component maps, `AP-SG-002` standing guardrail verified, `AP-SG-003` local pipeline verified (`mimetype` note retained), `AP-SG-004` remote Drive checksum limitation & prospective per-volume interior illustration QA bounded open, `AP-SG-005` official series-completion boundary bounded open | `PASS`; `SEQUENTIAL_ANALYSIS_LOCK = OPEN` for bounded continuous sequential run `AP-RUN-20261226-V01-V16` (`V01`–`V16` Japanese only; `committed_high_water_mark: NONE`) | Publish reviewed foundation on `series/the-apothecary-diaries` and begin atomic reading `V01` (`AP-JP-V01` / `AP-WV-0001`) |

## Initialized dependency obligations

| ID | Upstream issue | Downstream risk | State / resolution |
|---|---|---|---|
| AP-DEP-A001 | AP-SG-001 witness-byte binding vs. prospective per-volume spine-component maps | Deterministic evidence routes and reading receipts | `PARTIALLY_RESOLVED_AT_G1`: immutable byte/SHA-256 witness binding (`AP-WV-0001`–`0016`, `AP-WV-ZH15`) complete; per-volume chapter/component maps (`AP-COV-nnnn`) resolve prospectively as each unit `V01`–`V16` opens |
| AP-DEP-A002 | AP-SG-002 V15 UUID collision (`urn:uuid:38b29e0c-035b-4c10-85f2-dda3fd9204ca`) | Japanese versus Chinese claims, voice and any model | `RESOLVED_WITH_ROUTE` (standing guardrail active): distinct SHA-256 digests and scripts verified; `AP-ZH-HANS-V15` locked `NOT_ADMITTED` / excluded for `AP-RUN-20261226-V01-V16` |
| AP-DEP-A003 | No inspected narrative and no subject coverage yet (`0/16` volumes admitted) | Monographs, specialists, continuous synthesis and reconstruction | `OPEN`; resolved progressively through V01–V16 atomic readings and checkpoints `AP_CP01`–`AP_CP04` |
| AP-DEP-A004 | AP-SG-003/004 packaging, remote replication metadata, and visual QA limitations | Processing success, illustration claims and full coverage statements | `PARTIALLY_RESOLVED_AT_G1`: local untouched V12–V16 Python parsing (`0` errors), full image decode (`336/336` JP), and `STILL_IMAGE` inspection route verified; remote Drive checksums remain `ACCEPTED_LIMITATION` for local run; per-volume interior illustration inspection closes per unit |

## Update and history

The active integration owner updates this register when a real operation completes or a material dependency changes. Preserve prior review outcomes with their input boundary; a later pass does not erase an earlier hold. Do not put volatile publication IDs or commit-history narrative into the current entrypoint. Exact audit/publication receipts belong to Git/workflow and governed execution records.

| History ID | Date | Operation | Result |
|---|---|---|---|
| AP-INT-H001 | 2026-11-07 | Initialized transaction, dependency, role-gap, handoff and gate schemas | CLOSED bootstrap; all substantive analytical gates unstarted |
| AP-INT-H002 | 2026-12-26 | Completed independent G0 (`AP-GR-0001`) and G1 (`AP-GR-0002`) gate reviews, bound all 17 local witnesses (`ap-epub-v1.0`), verified `TEXT` and `STILL_IMAGE` capabilities, applied targeted live-governance amendments, and opened `SEQUENTIAL_ANALYSIS_LOCK = OPEN` for `AP-RUN-20261226-V01-V16` | Run active (`V01`–`V16` Japanese only; `AP-ZH-HANS-V15` excluded; `committed_high_water_mark: NONE`; next `V01`) |
