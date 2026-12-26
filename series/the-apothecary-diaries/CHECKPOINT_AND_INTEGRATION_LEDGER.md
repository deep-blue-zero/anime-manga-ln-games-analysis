---
title: "The Apothecary Diaries — Checkpoint and Integration Ledger"
artifact_id: AP_CHECKPOINT_LEDGER
artifact_type: checkpoint_integration_ledger
version: "1.4"
status: canonical
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
authority_generation: AP-INITIAL
authority_scope: "Accepted INITIAL checkpoint and integration ledger (G0/G1 passed; active AP-RUN-20261226-V01-V16; 2/16 units closed: AP-TX-0001 V01 & AP-TX-0002 V02 accepted; next V03)"
source_boundary: "Admitted: Japanese V01–V02 (AP-WV-0001–0002, complete); authorized unadmitted: Japanese V03–V16 (AP-WV-0003–0016); separate simplified Chinese V15 (AP-WV-ZH15) strictly NOT_ADMITTED"
created: 2026-11-07
last_updated: 2026-12-26
---

# Checkpoint and integration ledger

## Responsibility

This register prevents source closure, ledger synchronization, synthesis readiness and reconstruction acceptance from collapsing into one “done” state. No analytical checkpoint, run, release or accepted source frontier existed at initialization (2026-11-07); the current gate state and unit transactions are recorded below. A bootstrap schema is not an authorization receipt.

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

Future closeout accepts the complete reading and synchronized registers atomically. Verify source identity and full-component coverage; retrieve central evidence; inspect strong counterreadings and ordinary-life controls; check recorded source access and exposure for prospective leakage, without claiming that latent familiarity had no effect; verify the exact allowed next operation. If any mandatory piece is absent, leave the transaction open with a precise owner and resume instruction.

At a checkpoint, preserve full readings and a frozen claim/state view, not just a narrative summary. Establish role gaps and their effect before commissioning monographs or specialists. Later interpretive changes use the claim ledger. Frozen bytes and historic knowledge boundaries remain recoverable.

A cross-session handoff follows the [full-output contract](../../governance/source-policies/MANGA_ANIME_ANALYTICAL_HANDOFF_AND_INTEGRATION_CONTRACT.md). The receiver reads the full governing and analytical inputs. A returning draft includes complete files and change/evidence routes. The integrator compares the handed-off base, returned candidate and current target before acceptance; branch movement is a reason for reconciliation, never blind replacement or loss of prior argument.

## Current gate state

| Gate / obligation | Current state | Required evidence |
|---|---|---|
| G0 foundation semantic review | `PASSED` (`AP-GR-0001`, 2026-12-26) | Independent read-only review (`ap_foundation_reviewer`, requested `Gemini Neon (XHigh)`) verified all 16 duties (§5.1–§5.16), §5.3 synopsis, §5.5.1 monograph qualification route, root uniqueness, and targeted v1.3 live-governance amendments (`AP_ANALYTICAL_METHOD.md` v1.3, `AP_SYNTHESIS_ARCHITECTURE.md` v1.3, `CHARACTER_RELATIONSHIP_AND_REGISTER_LEDGER.md` v1.1). |
| G1 source admission/run | `PASSED` (`AP-GR-0002`, 2026-12-26); `SEQUENTIAL_ANALYSIS_LOCK = OPEN` | Explicit owner authorization for `AP-RUN-20261226-V01-V16` (`continuous_sequential`, Japanese V01–V16, `AP-ZH-HANS-V15` excluded), independent verification of all 17 local EPUB digests/CRCs/OPF/images/script ratios (`ap-epub-v1.0`), V15 UUID-collision lock, V12–V16 direct untouched parse, and direct `TEXT` + `STILL_IMAGE` capability probe (`V01 S00-I01`). Next operation at G1 acceptance: `V01`; the G2 row records the current next operation. |
| G2 sequential closure | `IN_PROGRESS` (`2/16` closed: `AP-TX-0001` `V01` & `AP-TX-0002` `V02` accepted; next `V03`) | Actual inspected units (`AP-JP-V01`–`V16`) and accepted atomic `AP-TX` transactions |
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

## Unit transaction records (`AP-TX`)

### `AP-TX-0001` — Volume 01 (`AP-JP-V01` / `AP-WV-0001`, Closed `2026-12-26`)

| Field | Verified record |
|---|---|
| Authorized run & unit | `AP-RUN-20261226-V01-V16`; `AP-JP-V01` (`AP-WV-0001`, `3,264,945` B, SHA-256 `7fb8cdb5bd800f499d8c42cce5924286340477b7fbc785e6dd8091bc0dcc468a`) |
| Entering → exit frontier | `NONE` → `V01` (`1/16` admitted Japanese volumes closed; `V02`–`V16` and `AP-ZH-HANS-V15` strictly unadmitted) |
| Canonical full reading | [AP_JP_V01_READING.md](readings/AP_JP_V01_READING.md) (`v1.0`, `artifact_type: deep_reading`) |
| Component & modality coverage | `62/62` spine members (`3,767/3,767` blocks) verbatim `TEXT` + `17/17` high-res `STILL_IMAGE` inspected post-prose (`AP-COV-0001`–`0008`); `0` excluded preview/ad spines; `0` modality debt; deterministic `ap-epub-v1.0 verify-markdown` `100%` locator & prose-quote round-trip `PASS` (`2026-12-26`) |
| Intra-volume freezes | 4 freezes sealed strictly pre-batch (`S19 P0094`, `S33 P0086`, `S40 P0204`, `S54 P0085`) and audited in [V01 §1.3](readings/AP_JP_V01_READING.md) |
| Independent multi-agent participation | 5 isolated read-only subagents (requested `Gemini Neon (XHigh)`; observed internal model ID & reasoning control `UNKNOWN`; `PRETRAINING_FAMILIARITY_QUARANTINED`; strictly V01-only exposure): (1) Principal Analyst (`TEXT` `100%` + `STILL_IMAGE` `17/17`, Pass 1 + Pass 2 reconciliation); (2) Causal/Technical Specialist (17 cases, 5-way separation, skipped links, rivals); (3) Institutions & Social Specialist (institutional cartography, `AP-I-001`–`012`); (4) Character/Relationships/Ordinary-Life/Voice Specialist (§15.2 21-subject registry, `NO-01`–`09`, zero `［傍点：…］`, 17 shifts + 4 intrusions, Jinshi non-naming of `猫猫`); (5) Distinct 2-pass Independent Critical Reviewer (Pass A pre-draft 14-trap challenge matrix + `17/17` `STILL_IMAGE` audit; Pass B post-draft adversarial + §15.6 editorial check across 7 primary `TEXT` windows including 4 out-of-list windows and 4 high-res `STILL_IMAGE` checks) |
| Synchronized ledger changes | Source map: `AP-JP-V01` `ADMITTED`/`ACCEPTED_AT_BOUNDARY`, `AP-COV-0001`–`0008`, `AP-SH-003`. Claim ledger: closed `AP-CA-001`, added `AP-E-0001`–`0025`, `AP-C-0001.v1`–`0012.v1`, `AP-P-0001`–`0005` (frozen pre-V02), `AP-D-0001`–`0006`, `AP-CH-003`. Serial ledger: closed `AP-SA-001`/`002` (V01), added `AP-T-0001`–`0012`, `AP-K-0001`–`0012`, `AP-M-0001`–`0010`, `AP-I-001`–`012`, `AP-SD-0001`–`0004`, `AP-SL-H002`. Character ledger: closed `AP-CRA-001`/`002`, updated `AP-CRA-003`, added `AP-SUB-001`–`021` (+ unnamed roster), `AP-CS-0001`–`0012`, `AP-REL-0001`–`0016`, `AP-L-0001`–`0012`, `AP-O-0001`–`0009`, `AP-RC-0001`–`0005`, `AP-CR-H004`. |
| Pass A / Pass B findings & dispositions | Pass A traps (Jinshi eunuch/rank non-overclaiming, external medical terminology purge, Emperor/taster/Fengming counterexamples, missed `家主` referent, `S06-I01` paratext segregation) resolved in Pass 2 reconciliation ([V01 §8](readings/AP_JP_V01_READING.md)). Pass B verdict `ACCEPT_WITH_TARGETED_REPAIRS` raised 6 bounded repairs (`AP-REV-V01-01`–`06`): removed subagent relay strings (`01`), replaced `Salt Ageusia` heading with `Selective Salt-Taste Loss` (`02`), fixed `S05-I01` `いいだろ` quote & `S04-I01` folded-fan/omitted-jar/Lingli visual audit verified directly by integrator (`03`), supplied missing §15.7–§15.8 parenthetical English glosses + full `AP-E-0004` translation (`04`), added Maomao’s cool non-rage brothel-style intimidation `S33 P0027`–`P0029`, Ch. 9 unnamed-maid disclosure note, Hongniang age shift `S40 P0046`, and Kounen dual `武人`/`官僚` role (`05`), and aligned Table 4C header & final clearance fields (`06`). All 6 applied and verified. |
| Handoff Contract §15.6 editorial check | Sampled across Sec. 2 synopsis, Sec. 4 Movements III–IV, Sec. 5, Sec. 9–10 exit state, and 6 major relationship pairs: §15.1–§15.4 `PASS` (`0` `UNNECESSARY_GENERICIZATION`, `0` `AMBIGUOUS_REFERENT`, `0` `INCORRECT_IDENTITY_OR_ATTRIBUTION`; `SOURCE_REQUIRED_ANONYMITY` and `KNOWLEDGE_BOUNDARY_REQUIRED` strictly honored); §15.2 `PASS` (`21/21` named subjects match primary ruby and carry `transliterated` status); §15.7–§15.8 `PASS` post-repairs (`AP-REV-V01-02`–`04`); §15.9 `PASS` (`0` first-person analyst pronouns outside translated Japanese quotes). |
| Early-checkpoint trigger | `NOT_TRIGGERED` (initial baseline; next scheduled checkpoint `AP_CP01` at `V04`). |
| Disposition & next operation | **`ACCEPTED_AT_BOUNDARY`** (`V01`); next authorized operation: **`V02`** (`AP-JP-V02` / `AP-WV-0002`). |

### Errata to `AP-TX-0001` and the V01 reading (2026-12-26)

These entries correct the [V01 reading](readings/AP_JP_V01_READING.md), whose text stays as accepted, and record the earlier wording of corrected ledger rows. They rest on committed records; no source page was reinspected.

| Record corrected | Correction | State |
|---|---|---|
| V01 reading §1.1, image timing | The non-narrative cover `S00-I01` was viewed in the G1 capability probe (`AP-GR-0002`) before prose reading. “Strictly after” applies to the V01 reading inspection, not to that earlier probe. | RESOLVED |
| V01 reading §1.3 (Freeze 4 audit), §2.2, §4 (Ch. 3–5, 27–29), §9.1 | “Ah-Duo’s baby/infant/son” means the child recorded as and believed to be hers. Biological identity stays open under `AP-D-0002`; see `AP-R-0001`. The original forecast wording is unchanged. | RESOLVED |
| V01 reading §4, Ch. 16–20 | The minister’s collapse verifies toxicity, not lethality; `AP-E-0014` attests numbness only. | RESOLVED |
| V01 reading §2.1, §4, §7.1 | “Supreme rank” for the qilin hairpin exceeds `AP-E-0016` (“correspondingly exalted rank”). Jinshi’s rank stays open under `AP-D-0001`. | RESOLVED |
| V01 reading §6.4, §8 | The closing narrator intrusion is `S58 P0120`–`P0121`; `P0122` is the non-diegetic continuation line (`AP-COV-0005`). The count of four is unchanged. | RESOLVED |
| `AP-K-0001`, `AP-M-0001`, `AP-T-0006`, `AP-T-0010`, the rank wording in the serial ledger, `AP-REL-0002` | Corrected in place to match the reading. Earlier wording: “sun-drying”; placenta and nursing listed as established routes; no Jinshi shift in Ch. 8; “reconstructs Ch. 23 murder”; “supreme-rank clues”; the honey ambush (`S53`) placed before the jealous shock (`S46`). | RESOLVED |
| `AP-TX-0001`, intra-volume freezes | Audit of the isolated read-only V01 Principal Analyst session transcript (`2026-12-26`) confirms all seven prose batches were opened strictly one batch at a time in disclosure order, with each of the four intra-volume prospective freezes recorded in the turn immediately preceding the `read_file` call opening the next batch (`18:57:14Z` pre-batch 2 `S20`, `18:57:41Z` pre-batch 4 `S34`, `18:58:04Z` pre-batch 5 `S41`, `18:58:38Z` pre-batch 7 `S55` UTC). | RESOLVED |

### `AP-TX-0002` — Volume 02 (`AP-JP-V02` / `AP-WV-0002`, Closed `2026-12-26`)

| Field | Verified record |
|---|---|
| Authorized run & unit | `AP-RUN-20261226-V01-V16`; `AP-JP-V02` (`AP-WV-0002`, `3,138,198` B, SHA-256 `c06f18af948476e17d73ed65c9cb691c105c6e124c1c89ec0d1e88218c6c0fa7`) |
| Entering → exit frontier | `V01` → `V02` (`2/16` admitted Japanese volumes closed; `V03`–`V16` and `AP-ZH-HANS-V15` strictly unadmitted) |
| Canonical full reading | [AP_JP_V02_READING.md](readings/AP_JP_V02_READING.md) (`v1.0`, `artifact_type: deep_reading`) |
| Component & modality coverage | `55/55` spine members (`3,961/3,961` blocks) verbatim `TEXT` + `22/22` spine-referenced (`20/20` unique manifest) high-res `STILL_IMAGE` inspected strictly post-prose (`AP-COV-0009`–`0016`); `0` excluded preview/ad spines; `0` modality debt; deterministic `ap-epub-v1.0 verify-markdown` `100%` V02 locator & prose-quote round-trip `PASS` (`2026-12-26`) |
| Intra-volume freezes | 4 freezes sealed strictly pre-batch (`V02-PF01` post-`S21`, `V02-PF02` post-`S34`, `V02-PF03` post-`S44`, `V02-PF04` post-`S48`) and audited in [V02 §1.3](readings/AP_JP_V02_READING.md) |
| Independent multi-agent participation | 5 fresh isolated read-only subagents (requested `Gemini Neon (XHigh)`; observed internal model ID & reasoning control `UNKNOWN`; `PRETRAINING_FAMILIARITY_QUARANTINED`; strictly V01–V02 exposure): (1) Principal Analyst (`TEXT` `100%` + `STILL_IMAGE` `22/22`, Pass 1 + Pass 2 cross-agent reconciliation); (2) Causal/Technical Specialist (13 cases, 5-way separation, 7 skipped links, 3 rival models, `AP-T`/`K`/`M`/`SD`); (3) Institutions & Social Specialist (Outer Court/military/ritual/brothel/craft cartography, `AP-I-001`–`021`); (4) Character/Relationships/Ordinary-Life/Voice Specialist (`AP-SUB-022`–`028`, `NO-10`–`18`, `15` `［傍点：…］`, `0` spoken `猫猫` by Jinshi, `11` shifts + `6` intrusions); (5) Distinct 2-pass Independent Critical Reviewer (Pass A pre-draft trap & terminology-hygiene matrix + `22/22` `STILL_IMAGE` audit; Pass B post-draft adversarial + §15.6 audit across 7 primary `TEXT` windows incl. 4 out-of-list windows and 5 high-res `STILL_IMAGE` checks) |
| Synchronized ledger changes | Source map: `AP-JP-V02` `ADMITTED`/`ACCEPTED_AT_BOUNDARY`, `AP-COV-0009`–`0016`, `AP-SH-004`. Claim ledger: `AP-E-0026`–`0055`, `AP-R-0002`–`0010` (reconciled post-upstream `AP-R-0001`), `.v2` revisions (`0001`–`0003`, `0006`–`0010`, `0012`), preserved `0004.v2` & `.v1` (`0005`, `0011`), `AP-C-0013.v1`–`0018.v1`, `AP-P-0001`–`0005` adjudicated, `AP-P-0006`–`0011` sealed pre-V03, `AP-D-0001`–`0011`, `AP-CH-005`. Serial ledger: `AP-T-0013`–`0026`, `AP-K-0013`–`0026`, `AP-M-0011`–`0021`, `AP-I-001`–`021`, `AP-SD-0001` + `0005`–`0009`, `AP-SL-H003`. Character ledger: `AP-SUB-022`–`028` (+ updates & unnamed roster), `AP-CS-0013`–`0024`, `AP-REL-0017`–`0032` (+ 5 V01 edge updates), `AP-L-0013`–`0022`, `AP-O-0010`–`0018`, `AP-RC-0001`–`0010`, `AP-CR-H005`. |
| Pass A / Pass B findings & dispositions | Pass A reconciliations (`Lakan` standardization + `Rakan` alternate, exact `15` `［傍点：…］` count, complete biomedical/chemical/botanical terminology hygiene, Jinshi `OBSERVATION` vs. `皇弟` `HIGH_CONFIDENCE_INFERENCE`, Two Empress Dowagers separation, `S05-I01` paratext segregation, `焊`/`妈` inline gaiji) integrated cleanly in Pass 2 ([V02 §8](readings/AP_JP_V02_READING.md)). Pass B verdict `ACCEPT_WITH_TARGETED_REPAIRS` raised 5 bounded repairs (`AP-REV-V02-01`–`05`): corrected `S48 P0263` attribution (`誰なのかしっかりわかる` vs. perceptual modality, `01`), removed authorship over-specification on `薔薇を入れた箱に入った文` (`S48 P0280`) & literalized `先の皇帝以来` (`S13 P0033`) in `AP-E-0028` (`02`), corrected `S05-I01` middle-dot punctuation `主人公・猫猫《マオマオ》` & single-bracket captions (`03`), completed §15.7–§15.8 parenthetical English translation sweep across reading & ledgers (`04`), and added §6.1/§6.4/image-count/closeout precision notes (`05`). All 5 applied and verified. |
| Handoff Contract §15.6 editorial check | Sampled across Synopsis (§2), Mov. I–V (§4), Characters/Relations (§5), Exit (§9–§10), ledgers, and 7 major dyads: §15.1–§15.4 `PASS` post-`01`/`02a` (`0` `UNNECESSARY_GENERICIZATION`, `0` remaining `AMBIGUOUS_REFERENT` / `INCORRECT_IDENTITY_OR_ATTRIBUTION`; `SOURCE_REQUIRED_ANONYMITY` & `KNOWLEDGE_BOUNDARY_REQUIRED` strictly honored); §15.2 `PASS` (`7/7` new subjects + `Jinka` + `貴《グイ》園《エン》` + uniform `Lakan` verified `transliterated`); §15.7–§15.8 `PASS` post-`02b`/`04` (`0` unattested external biomedical leaks); §15.9 `PASS` (`0` first-person analyst pronouns outside translated quotes). |
| Early-checkpoint trigger | **`NOT_TRIGGERED`** (unanimous across Principal, Specialist 1, and Critical Reviewer Pass A; maintain scheduled `AP_CP01` at `V04`, re-evaluating after `V03`). |
| Disposition & next operation | **`ACCEPTED_AT_BOUNDARY`** (`V02`); next authorized operation: **`V03`** (`AP-JP-V03` / `AP-WV-0003`). |

### Errata to `AP-TX-0002` and the V02 reading (2026-12-26)

These entries reconcile the accepted [V02 reading](readings/AP_JP_V02_READING.md), whose text stays untouched, with upstream V01 qualification `AP-R-0001` (`AP-C-0004.v1` → `.v2`) merged from `main`.

| Record corrected | Correction | State |
|---|---|---|
| V02 reading §9.1, §9.3, §10 (`AP-R-0001`–`0009` & `AP-CH-004`) | Following upstream merge of `AP-R-0001` (`AP-C-0004.v1` → `.v2`) and `AP-CH-004`, V02’s nine claim revisions and claim-ledger history entry map `1:1` to `AP-R-0002`–`0010` and `AP-CH-005` in the cumulative claim ledger without altering any substantive V02 reasoning. | RESOLVED |
| V02 reading §9.1, §10 (`AP-C-0004.v1` preserved) | The preserved V01 cosmetic-vs.-honey claim stands at qualified version `AP-C-0004.v2` (`10` `.v2` + `2` preserved `.v1` + `6` new V02 `.v1` = `18` active claims). | RESOLVED |

## Dependency obligations (`AP-DEP`)

| ID | Upstream issue | Downstream risk | State / resolution |
|---|---|---|---|
| AP-DEP-A001 | AP-SG-001 witness-byte binding vs. prospective per-volume spine-component maps | Deterministic evidence routes and reading receipts | `IN_PROGRESS_PER_VOLUME`: immutable byte/SHA-256 witness binding complete; `V01`–`V02` component maps (`AP-COV-0001`–`0016`) resolved; `V03`–`V16` resolve prospectively |
| AP-DEP-A002 | AP-SG-002 V15 UUID collision (`urn:uuid:38b29e0c-035b-4c10-85f2-dda3fd9204ca`) | Japanese versus Chinese claims, voice and any model | `RESOLVED_WITH_ROUTE` (standing guardrail active): distinct SHA-256 digests and scripts verified; `AP-ZH-HANS-V15` locked `NOT_ADMITTED` / excluded for `AP-RUN-20261226-V01-V16` |
| AP-DEP-A003 | Progressive narrative and subject coverage (`2/16` volumes admitted) | Monographs, specialists, continuous synthesis and reconstruction | `OPEN`; `V01`–`V02` closed (`AP-TX-0001`–`0002`); resolves progressively through `V03`–`V16` and checkpoints `AP_CP01`–`AP_CP04` |
| AP-DEP-A004 | AP-SG-003/004 packaging, remote replication metadata, and visual QA limitations | Processing success, illustration claims and full coverage statements | `IN_PROGRESS_PER_VOLUME`: local untouched V12–V16 parse, `V01` `17/17`, and `V02` `22/22` image-asset QA closed (including interior narrative inserts); remote Drive checksums remain `ACCEPTED_LIMITATION`; `V03`–`V16` visual QA closes per unit |
| AP-DEP-0001 | `AP-D-0001` / `AP-P-0003` (Jinshi’s concealed status, Qilin insignia, age friction `AP-SD-0001`) | `AP-C-0003.v2`, `AP-C-0017.v1`, `AP-SUB-002`, `AP-I-010` | `PARTIALLY_RESOLVED_OPEN`: intact physiology & age `19` resolved at V02; personal name, verbatim `皇弟` title, wager terms, & `19`-vs.-`16` friction open for `V03`+ / `AP_CP01` |
| AP-DEP-0002 | `AP-D-0002` / `AP-P-0004` (baby-swap conjecture, Luomen’s past, Maomao’s biological parentage) | `AP-C-0004.v2`, `AP-C-0006.v2`, `AP-C-0011.v1`, `AP-SUB-021`, `AP-RC-0001` | `PARTIALLY_RESOLVED_OPEN`: biological parents Lakan & Fengxian + Luomen’s Western study/surgery/kinship resolved at V02; `AP-D-0002` swap & unmerged Luomen record in Jinshi’s mind remain open |
| AP-DEP-0003 | `AP-P-0001` / `AP-P-0002` (post-buyout Maomao placement, `冬虫夏草` naming, replacement `淑妃` Loulan) | `AP-C-0001.v2`, `AP-SUB-001`, `AP-SUB-023` | `PARTIALLY_RESOLVED_OPEN`: `AP-P-0001` & `冬虫夏草` closed at V02; Loulan’s standalone arc under `AP-P-0002` stays open through `V04` |
| AP-DEP-0004 | `AP-D-0003`–`0006` (bound-foot moat rivals, Fengming flame-cipher, Garden Party toxin, cacao/Fuyou, Ch. 23 & Kounen) | `AP-C-0005.v1`, `AP-C-0011.v1`, `AP-SD-0002`–`0004` | `OPEN`; Kounen escalated into `AP-D-0007`; monitor retroactively across `V03`–`V16` |
| AP-DEP-0005 | `AP-D-0007` / `AP-P-0006` (fugitive Suirei, unseen Middle Rite backers, `曼荼羅華` fake-death network) | `AP-C-0013.v1`, `AP-SUB-026`, `AP-RC-0006` | `OPEN`; target review `V03`+ / `AP_CP01` |
| AP-DEP-0006 | `AP-P-0007` / `AP-P-0008` (Gyokuyou’s confirmed second pregnancy, Loulan’s disguises, Shishou’s power) | `AP-C-0001.v2`, `AP-C-0016.v1`, `AP-SUB-003`, `023`, `027`, `AP-RC-0007` | `OPEN`; target review `V03`–`V04` / `AP_CP01` |
| AP-DEP-0007 | `AP-D-0008` / `AP-SD-0007` (unverified cattle-saliva papermaking fix & V02 technical skipped links) | `AP-C-0010.v2`, `AP-M-0011`–`0013`, `0019`, `AP-RC-0010` | `OPEN`; monitor `V03`+ / `AP_CP01` |
| AP-DEP-0008 | `AP-D-0009` / `AP-D-0011` / `AP-P-0010`–`0011` (19-vs.-16 chronology, Luomen’s banishment/unmerged identity, Lakan/Fengxian/nephew trajectory) | `AP-C-0006.v2`, `0014.v1`, `0017.v1`, `AP-SUB-021`, `024`, `028`, `AP-RC-0008` | `OPEN`; target review `V03`+ / `AP_CP01` |
| AP-DEP-0009 | `AP-D-0010` / `AP-P-0009` (Madam-signed contract, Emperor wager, street-inn contact, timber-ban rationale, two unsolved Lingli-pregnancy poisonings, `官奴婢`/`奴婢` wording) | `AP-C-0003.v2`, `0007.v2`, `0018.v1`, `AP-I-013`, `019`, `AP-RC-0010` | `OPEN`; target review `V03`+ / `AP_CP01` |

## Update and history

The active integration owner updates this register when a real operation completes or a material dependency changes. Preserve prior review outcomes with their input boundary; a later pass does not erase an earlier hold. Do not put volatile publication IDs or commit-history narrative into the current entrypoint. Exact audit/publication receipts belong to Git/workflow and governed execution records.

| History ID | Date | Operation | Result |
|---|---|---|---|
| AP-INT-H001 | 2026-11-07 | Initialized transaction, dependency, role-gap, handoff and gate schemas | CLOSED bootstrap; all substantive analytical gates unstarted |
| AP-INT-H002 | 2026-12-26 | Completed independent G0 (`AP-GR-0001`) and G1 (`AP-GR-0002`) gate reviews, bound all 17 local witnesses (`ap-epub-v1.0`), verified `TEXT` and `STILL_IMAGE` capabilities, applied targeted live-governance amendments, and opened `SEQUENTIAL_ANALYSIS_LOCK = OPEN` for `AP-RUN-20261226-V01-V16` | Run active (`V01`–`V16` Japanese only; `AP-ZH-HANS-V15` excluded; `committed_high_water_mark: NONE`; next `V01`) |
| AP-INT-H003 | 2026-12-26 | Closed atomic Volume 01 transaction `AP-TX-0001` (`AP-JP-V01` / `AP-WV-0001`, 5-subagent topology + Pass B clearance with all 6 targeted repairs verified + deterministic `verify-markdown` round-trip pass) | Committed `readings/AP_JP_V01_READING.md` and synchronized all five cumulative ledgers; `committed_high_water_mark: V01`; next permitted operation `V02` |
| AP-INT-H004 | 2026-12-26 | Closed atomic Volume 02 transaction `AP-TX-0002` (`AP-JP-V02` / `AP-WV-0002`, 5-subagent topology + Pass B clearance with all 5 targeted repairs verified + deterministic `verify-markdown` round-trip pass; reconciled with upstream `AP-R-0001` merge) | Committed `readings/AP_JP_V02_READING.md` and synchronized all five cumulative ledgers (`AP-R-0002`–`0010`, `AP-C-0013.v1`–`0018.v1`); early checkpoint `NOT_TRIGGERED`; `committed_high_water_mark: V02`; next permitted operation `V03` |
