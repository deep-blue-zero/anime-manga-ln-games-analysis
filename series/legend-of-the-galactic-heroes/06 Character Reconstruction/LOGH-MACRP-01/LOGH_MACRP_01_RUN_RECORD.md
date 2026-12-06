---
title: "Legend of the Galactic Heroes MACRP run LOGH-MACRP-01"
artifact_id: "LOGH-MACRP-01"
artifact_type: macrp_run_record
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
macrp_protocol_version: "1.0"
---

# Legend of the Galactic Heroes MACRP run LOGH-MACRP-01

This is operational provenance only. It is never character evidence, never a second entrypoint, and confers no authority on anything it lists (protocol Section 13.2). The project's canonical entrypoint remains `05 Final Release/00_README.md`.

## 1. Start here

**Current stage and state:** Stage 1 (configuration and baseline) published; Stage 2 (independent findings) IN_PROGRESS.

**Next authorized action:** collect the thirteen specialists' frozen finding records; check each inspection log against the reread test; commit the records unaltered except for sanitization (tranche 2). Then reconcile and draft (tranche 3). The sealed probe set is not to be opened by any reviser before the revised artifacts are frozen.

**Open blockers and holds:**

| Hold | Why | Next owner |
|---|---|---|
| H1. Entrypoint registration of this run | Protocol Section 13.2 requires the canonical entrypoint to record the run. The entrypoint belongs to the final release, which is analytically immutable (not byte-locked). Recording the run there is administrative maintenance through a reviewed governance change (AGENT_ROUTING Section 8.2). This run prepares the exact proposed patch as a draft and does not apply it. | Owner / CI agent |
| H2. Promotion route for new or successor homes | Promotion would add homes to a frozen architecture and corpus map, and would introduce successors to frozen documents 02/03 and others. That needs the owner-reviewed governance route. All outputs of this run stay `draft_noncurrent` until then. | Owner |

Neither hold blocks independent analytical work, which continues as noncurrent drafts (protocol Section 15, "Stops").

```yaml
macrp_run:
  run_id: LOGH-MACRP-01
  modes:                      # per subject; per-deficiency R/T split in Section 2 and Appendix A
    default_for_all_targets: "MACRP-T (with MACRP-R components)"
    targets: see Section 2 (52 subjects)
  pass_state: active
  accepted_subjects: []
  next_stage: "Stage 2: freeze independent findings (tranche 2)"
  project_root: series/legend-of-the-galactic-heroes
  canonical_entrypoint: "series/legend-of-the-galactic-heroes/05 Final Release/00_README.md"
  run_record_path: "series/legend-of-the-galactic-heroes/06 Character Reconstruction/LOGH-MACRP-01/LOGH_MACRP_01_RUN_RECORD.md"
  held_artifacts: []          # the run holds no baseline artifact; it writes only new draft files under its own folder
  governing_method: "series/legend-of-the-galactic-heroes/00 Frameworks/LOGH_Full_Series_Analytical_Method_v1.md (v1.0, legacy mature route)"
  governing_architecture: "series/legend-of-the-galactic-heroes/00 Frameworks/LOGH_Multi_Document_Synthesis_Architecture_v1.md (v1.0)"
  reconstruction_method: "governance generic character-reconstruction method, as composed by the MACRP protocol v1.0"
  baseline_commit: 247ccac4c19ccb38e81359bfd8c22e8809a06a3b
  publication_branch: series/legend-of-the-galactic-heroes
  pull_request: null
  last_audited_head: null
  last_verified_checkpoint: null
```

## 2. Authorization and scope

| Item | Value |
|---|---|
| Owner instruction | The owner's instruction "Legend of the Galactic Heroes — Multi-Agent Character Reconstruction Pass" (sections 1–10), delivered in the Claude Code session that executes this run on 2026-12-05. It was preceded by the owner's request to verify access to the owner's Drive source folder and that the ebooks can be downloaded; both were verified. Recoverable constraints are listed below the table. |
| Configure only, or execute | **Execute.** "Proceed with configuration and execution under this authorization." |
| Mode per subject, and the reason | MACRP-R and MACRP-T are authorized per subject and per deficiency, starting with the cheapest adequate mode. **MACRP-F is not authorized and is not used.** Each target carries at least one deficiency whose discriminating evidence was never captured (D02–D06, D09, D10, D12), so each target runs as MACRP-T with MACRP-R components (D01, D07, D08, D11, D13). See Appendix A. |
| Target subjects | 52 subjects, listed under "Declared targets" below with each eligibility outcome. No discovery `analysis_subject_id` exists except the two registry rows (`reinhard-von-lohengramm@original-novels`, `yang-wen-li@original-novels`); every other subject uses the project's stable name identity. No discovery identity is invented. |
| States in scope | Each subject across all admitted states, `Name@M01`–`Name@M10` and gaiden states labeled by internal chronology (for example `Kircheis@G03(pre-M01)`). |
| Source and continuity boundary | M01–M10 and G01–G05, original Japanese text only. G05-INTERVIEW is paratext only. No adaptation material (OVA, Die Neue These, manga, games) and no translation. |
| Diagnostic units or selection rule (MACRP-T), and the reread test | Query-driven passage selection. See Section 4 and Appendix A §5. Reread test result: pending per specialist, at the tranche-2 check. |
| MACRP-F gate route | Not applicable; not authorized. |
| Workstreams in scope | All twelve (Section 5). |
| Write paths inside the project root | `series/legend-of-the-galactic-heroes/06 Character Reconstruction/LOGH-MACRP-01/` only. |
| Artifacts held as mutable owner | None of the baseline. Only the run's own new draft files. |
| Run-specific acceptance criteria | Appendix A §8. |
| Stop conditions | Appendix A §8. |

**Recoverable constraints from the owner instruction** (quoted verbatim where marked):
- "MACRP-F is not authorized."
- "Do not introduce characterization, dialogue, performance, visual presentation, or adaptation-specific events from the OVA, Die Neue These, manga, games, or other adaptations."
- "Do not invent personal details to satisfy coverage requirements."
- "Do not simulate independent agents through multiple personas within a single context."
- "Do not modify frozen analytical content or establish competing current authorities."
- "Do not treat plausible generated dialogue, agent consensus, or appealing fictional scenes as source evidence."
- "Do not assign or predict global reconstruction capability grades."
- "Do not edit global character registries, generated indexes, repository controls, or unrelated projects. Do not admit additional sources or reopen sequential analysis."
- Push without force, verify the exact-head "Repository integration audit", and leave integration to the authorized CI agent or owner.
- "Do not silently reduce the declared scope or report incomplete work as completed."
- The cast is inventoried cast-wide. The owner's groups A–E are guidance, not a fixed list. Ineligible characters receive ordinary analytical or discovery leads. No arbitrary character-count target. Inference is not to be concentrated on Reinhard and Yang.
- Reasoning: "Reserve the strongest available reasoning for ambiguous characterization, mechanism construction, adversarial interpretation, Japanese linguistic adjudication, and synthesis. Use less expensive configurations for deterministic retrieval, indexing, and other bounded work where policy permits."

**Declared targets** (fixed before any specialist was launched; the working-plane freeze digest is in Section 6):

| Eligibility | Targets |
|---|---|
| ELIGIBLE | Reinhard, Yang, Kircheis, Hilda, Annerose, Julian, Frederica, Mittermeyer, Reuenthal, Oberstein, Müller, Bittenfeld, Kessler, Heydrich Lang, Schönkopf, Attenborough, Cazellnu, Bucock, Merkatz (Imperial and Alliance states), Trunicht, Rubinsky |
| ELIGIBLE_WITH_LIMITS (compact, narrower models in the workstreams the source supports) | Kempf, Mecklinger, Wahlen, Lutz, Eisenach, Fahrenheit, Lennenkamp, Lichtenlade, Franz von Mariendorf, Evangeline Mittermeyer, Braunschweig, Littenheim, Countess Benemünde, Erwin Josef II, Poplin, Dwight Greenhill, Bagdash, Andrew Fork, Murai, Patrichev, Fischer, Ivan Konev, Mashengo, Boris Konev, Jessica Edwards, Karin (Katerose von Kreutzer), Lebello, Kesselring, Boltik, Dominique, Kümmel |

**Not targets; leads only** (with the reason; no tier):

| Reason | Figures |
|---|---|
| Substantive story-time presence in the source; no dedicated or substantial baseline analysis (protocol Section 2.2, criterion 4) | Steinmetz, Streit, Kissling, Ferner, Emil von Selle, Ansbach, Elfriede von Kohlrausch, de Villiers, the Grand Bishop, Degsby, Friedrich IV, Chung Wu-cheng, Huang, Lynch, Islands, Sitolet, Lobos, Lap, Schneider, Linz, Bluemhardt, Grillparzer, Knappstein, Bayerlein, Bergengrün, Silverberg, Miriam Rosas |
| Baseline analysis exists, but the figure acts in one work only or only in recalled past | Lüneburg, Grimmelshausen, Ashbey, Lin Pao, Klopstock, Flegel |

**Scope changes:** none since the declared-scope freeze. The probe sample's E/G-only list was corrected once, before revision, to exclude non-targets; this is recorded as Amendment 1 in the probe-designer packet. It is a sampling correction within scope, not a scope reduction.

## 3. Baseline and eligibility

**Baseline:** `baseline_commit` 247ccac4c19ccb38e81359bfd8c22e8809a06a3b (`main`), frozen on 2026-12-05. The local branch `series/legend-of-the-galactic-heroes` was created at this commit. The remote branch of that name did not exist and is created by this run's first push, as the repository's routing requires. Drift check at execution start: the run was configured and executed in one instruction, so the configuration-to-execution drift check is not applicable. A pre-push comparison against current `origin/main` is recorded at each tranche in Section 14.

**Baseline artifacts at `baseline_commit`** (git blob / SHA-256):

| Artifact | Path (project-relative) | Role and authority state | Freeze state |
|---|---|---|---|
| Entrypoint 00 | `05 Final Release/00_README.md` (blob b90e0b94311353396d0b91735d76c3c7b1cc324e; sha256 2a8652e0ee7a74019e09bc83571fb0353acb4c220e915b620436d7513122ac8b) | canonical entrypoint, v1.0 | final release: analytically immutable; no byte lock declared |
| Method | `00 Frameworks/LOGH_Full_Series_Analytical_Method_v1.md` (472b944f17727d7e1d22c19addf830f43c3c7b21; 9a89b12833e74f0d37d8fefbb61b7c4784d0cd656ee47365393957f9b12fd800) | governing method, canonical | frozen with the release |
| Architecture | `00 Frameworks/LOGH_Multi_Document_Synthesis_Architecture_v1.md` (bbe88ea80901d1ef65918d17f61ba8ac161ad320; 7046ef226b5d739775e4be42aff1123b7d58f1f7bd766690bd8551b027b5f02d) | governing architecture, canonical | frozen with the release |
| 01 Series architecture | `04 Specialist Synthesis/01_…` (bacfb87066f9a24ef8449a45023a74d093d84aed; 40efff6360c9de893878180adc852bc5c012bfdaca283209fed08de98cb6298f) | specialist synthesis, canonical | frozen with the release |
| 02 Reinhard (monograph) | `04 Specialist Synthesis/02_…` (4710df3bd140f7fc8585b45c7e49fd8abdf97025; ec5482bf193c90daaa344770b9eeebb3e8c48653bbf7c29ffce0f0a29801fcba) | character monograph, canonical | frozen with the release |
| 03 Yang (monograph) | `04 Specialist Synthesis/03_…` (85ed721f572479fedb50919cbc7823650e75eaa4; 24fbb3ea9579f19de1b535ad044d154cf5d17f1cdb403217dfdd8ee83e1ec0fc) | character monograph, canonical | frozen with the release |
| 04 Relationships | `04 Specialist Synthesis/04_…` (867d1a436f1c31a1dc918213e8a463bb32aa23ce; bb4db9bf3e83753f223fac62e1d5d53ddf807cf49fdb610ed1755064e7d53420) | relationship synthesis, canonical | frozen with the release |
| 05 Imperial ensemble | `04 Specialist Synthesis/05_…` (49ae0a798f00d2659b324137c9658f26391320bc; 04298cd962effeb6a0cae05149cf52d2829f3ac5aa86a917884bee1e9f2285fe) | ensemble synthesis, canonical | frozen with the release |
| 06 Republican ensemble | `04 Specialist Synthesis/06_…` (6b31d334034452a54571c637aa08ce20ff5d21b2; bbd39b2fb5f9e734b7b2df142869456571b64f554fc39bd259eec6f5e46fa832) | ensemble synthesis, canonical | frozen with the release |
| 07 Fezzan, Earth, third forces | `04 Specialist Synthesis/07_…` (c5bf207a44717c7533338eee5a05aadb4d846d48; 952edba01f0c5639165b93b28ca77206295d0ddb4ce1d2db3b11684fa93688d5) | ensemble synthesis, canonical | frozen with the release |
| 08 Regimes | `04 Specialist Synthesis/08_…` (e1a88ce34ce952737bc2f490e2190e32d013f800; e0c4f819e636a2bc6e9d48fcc55cb80f02780a78f9f991c0c83d261bfe5c253d) | thematic synthesis, canonical | frozen with the release |
| 09 War and command | `04 Specialist Synthesis/09_…` (ddfa06b3f5126d25e46c800b11b7bc28e83bce0b; af16b21abf5af06f5a98694627ce9d8bc60809046c91d53ec70d391d1653b590) | thematic synthesis (command profiles), canonical | frozen with the release |
| 10 Ethics | `04 Specialist Synthesis/10_…` (1c7c106f2504b60bd39254c199d23243719069a5; 5d3c7480a57fe996242a346c0891c200ec61c92f9870edc52631ed55d89cfed2) | thematic synthesis, canonical | frozen with the release |
| 11 Historiography and language | `04 Specialist Synthesis/11_…` (34618106609b3f020f2ebb61dfd2bc95bc1c6b91; 73a4d6ed3fb975b41639097aa7c5cf74db3070d437bc87a190a1bcfb8fab22e0) | thematic synthesis (voice and register §VII), canonical | frozen with the release |
| 12 Gaiden | `04 Specialist Synthesis/12_…` (ebf813bc37cad3a1dc4b157656b52116e257eba4; 080d8d3bbd13ec1894532fe9ff3902e4d21d6f32bef63aeb80c9c9b184f1368f) | gaiden synthesis, canonical | frozen with the release |
| 13 Matrices | `04 Specialist Synthesis/13_…` (d5705c589974c4966b26c5e7c4796d09aa3f3946; 03eeb2ae47cba49e911a8a9c70e6bb970cf8fcdc89f5fb819d538cd03272e934) | comparative matrices, canonical | frozen with the release |
| 14 Evidence ledger | `03 Evidence and Crosswalk/14_…` (b86bee8bcedb5dcd9c80ba96aff93ff47cb00690; 1aa4d893e52ef9542d627c28128859f04f353442d6bd3e84d3f724a3790d6a7c) | volume-by-volume evidence ledger, canonical | frozen with the release |
| 15 Japanese index | `03 Evidence and Crosswalk/15_…` (228f615749594aa474cec76d85e2b657289b5487; 6a93ff0130da6b48ba143aa7946a58f509a8bd262d125552451308e1de5ca304) | terminology and passage index, canonical | frozen with the release |
| Release package digest | `05 Final Release/LOGH_Definitive_Full_Series_Synthesis_v1.zip.sha256` (ece321b793bc1e70eac8a62fdb33b56788b65eab) | hash record of the release package | recorded hash, not a byte lock on the Markdown files |
| Drive mirror status | `LOGH_DRIVE_MIRROR_STATUS.md` (b8448c67b3ad04c6489d1426f43a846d413ea59b) | `historical_legacy` | historical |

Character-layer records outside the project root, read only and not edited:
- `characters/registry/legend-of-the-galactic-heroes.jsonl`: 2 rows, Reinhard and Yang, `@original-novels`.
- `yang-wen-li@original-novels`: capability record, marked STALE.

**Eligibility outcome: ELIGIBLE_WITH_LIMITS.** Against protocol Section 2.2:

| Criterion | Holds? | Basis |
|---|---|---|
| (1) Registry entrypoint verified | Yes | The registry row is `PRESENT_VERIFIED` and the entrypoint was read in full by the principal |
| (2) Governing method and architecture | Yes | The root keeps its legacy mature route; method and architecture are frozen v1.0 |
| (3) Source boundary recorded | Yes | Recorded in entrypoint 00 and in the source audit package's corpus inventory and locator map |
| (4) Substantial baseline analysis per target | Applied per subject | Yields the target and lead lists in Section 2 |
| (5) Authority and freeze states | Yes | No target artifact has UNRESOLVED authority. The freeze state is recorded above: final release, analytically immutable, no byte lock |
| (6) Mutable ownership | Yes | No other mutable owner holds a target artifact; the release is final |
| (7) Execution environment | Yes | Independent contexts and the TEXT lane are verified (Section 4) |

**Limits:**
- In-place revision of any baseline document is prohibited. Revised outputs are new-home or successor drafts, `draft_noncurrent`.
- Promotion and entrypoint registration require the owner-reviewed governance route (holds H1, H2).
- Thinly analyzed targets get compact models only.

**Baseline assessment.**
- *Analytical maturity:* complete coverage of M01–M10 and G01–G05 in a frozen v1 multi-document synthesis.
  - Two dedicated character monographs: 02 Reinhard and 03 Yang.
  - Ensemble and relationship syntheses: 04, 05, 06, 07.
  - Thematic syntheses: 08–12.
  - Matrices: 13. Evidence ledger: 14. Japanese terminology and passage index: 15.
  - The character layer is concentrated in the two monographs. The rest is distributed function-level analysis.
- *Source availability:* the 15 EPUBs were retrieved on 2026-12-05 from the owner's Drive folder. Their SHA-256 values match the baseline's recorded `SOURCE_CHECKSUMS.txt` (from the Drive `LOGH_Source_Audits_v1` package) for all 15. The principal extracted the text to one UTF-8 file per chapter, with filenames equal to locators (149 files), on the working plane outside Git.
- *Qualification record (initiation Section 5.5.1):* none exists for this legacy release. Every target is unassessed for monograph qualification. This run records qualification outcomes as drafts (tranche 3).
- *Validation history:* no earlier probes, predictions or reconstruction audits exist for this project in Git. The STALE Yang capability record is evaluator output, not a validation of a model version.
- *Continuity and chronology:*
  - Most gaiden precede M01 internally: G01 and G03 are Reinhard/Kircheis prehistory; G04 is Yang's earlier career; G02 is Julian on Iserlohn during the M01–M02 period; the G05 pieces vary.
  - Publication order, internal chronology and character knowledge are kept apart in every packet.
  - Narration is retrospective and historiographic. Narrator and historian verdicts are `SOURCE_ATTRIBUTED`.
- *Execution capability:* Section 4.

**Current-state consistency findings** (integration findings, to be resolved within scope through drafts and errata, never by trusting either side unchecked):

| ID | Finding |
|---|---|
| CS1 | Homes 02, 03, 04 and 06 still call later documents "planned" or "forthcoming". Doc 04's front matter says "Completed third-tranche" while its related-documents list calls 05, 06, 08, 10 and 15 forthcoming. Doc 06 calls Doc 10 "forthcoming". |
| CS2 | Doc 13 conflicts with its homes: Yang's risk profile (03 VIII.7 vs 13 IV); the Reinhard/Kircheis capacity to contradict (13 V vs 02 V.2/XI.2); and Annerose's "approval enables Hilda" (13), which has no basis in 02. |
| CS3 | Locators disagree across documents for the same event. Examples: Westerland (14/08/04 give C07; 15 P05 gives C06/C08); Oberstein's clearing (01 gives M08-C03; 14 gives C05, which is correct); 宙域管制 (01/14 give M07-C04; 15 gives M02-C07). |
| CS4 | Doc 08 contains duplicated end sequences (§XIII–§XVI). |
| CS5 | The character registry lists only Reinhard and Yang, and the Yang capability record is STALE. This is a discovery and evaluation lag, outside this run's write scope; it yields leads only. |

**Limitation diagnosis.** Thirteen deficiency classes, D01–D13, are set out with evidence in Appendix A §2 (the declared-scope freeze). Their basis is five baseline inventories, each written by an independent packet-only context, each reading its assigned documents in full and spot-checking against the source:

| Inventory | Documents | Appendix |
|---|---|---|
| BL1 | 02, 03, 13 | `baseline_assessment/LOGH_MACRP_01_BL1_DOCS_02_03_13.md` |
| BL2 | 04, 12 | `baseline_assessment/LOGH_MACRP_01_BL2_DOCS_04_12.md` |
| BL3 | 05, 07 | `baseline_assessment/LOGH_MACRP_01_BL3_DOCS_05_07.md` |
| BL4 | 06, 10 | `baseline_assessment/LOGH_MACRP_01_BL4_DOCS_06_10.md` |
| BL5 | 01, 08, 09, 11, 14, 15 | `baseline_assessment/LOGH_MACRP_01_BL5_DOCS_01_08_09_11_14_15.md` |

In summary:

| Principal limitation (protocol §2.4) | Deficiencies | Work |
|---|---|---|
| Inadequate source verification | D01: systematic, mostly +1 chapter errors, about half the checked locators across 01–09, 12 and 14 and the method's own example; no locators in 11 §VII and 15 §IV. D11: misattributions and misreadings | MACRP-R decisive-passage verification and a draft locator erratum register |
| Evidence present but not extracted | D03 ordinary life, D04 Japanese linguistic behavior, D05 humor, D06 directed relationship conduct, D09 gaiden at chapter level, D10 discrimination below the top tier, D12 longitudinal states | MACRP-T |
| Extracted but not integrated | D08 | MACRP-R |
| Insufficiently specific mechanisms | D02: no conditional mechanism for any character except near-mechanisms for Reinhard→Kircheis and Yang | MACRP-T where the discriminating evidence was not captured; MACRP-R otherwise |
| Narrator verdicts treated as interior fact | D07 | MACRP-R verification plus MACRP-T |
| Missing operational artifacts | D13: no model, state record, voice profile or abstention boundary for anyone | MACRP-R, built from the evidence captured |

**MACRP-F assessment (presented separately, per the owner instruction).**
- *The case for it:* the omissions in workstreams 5–8 are pervasive across subjects. Locator unreliability is corpus-wide, and the baseline's capture method did not record source-language register or ordinary life.
- *Why it is not requested at configuration:* query-driven retrieval can localize the evidence for these dimensions without rereading units. Names, address forms and lexicons are retrievable, and locator verification is passage-level.
- *Where a reread may still be needed:* where the lexicon is open-ended, retrieval may under-capture. Examples are minor behavioral habits and unmarked tonal shifts, and longitudinal drift for the wider ensemble.
- *Next step:* the completion record will report whether the targeted capture proved sufficient. Any residual case for MACRP-F will be stated there for an owner decision. This is not a request for MACRP-F authorization.

## 4. Source inventory and inspection lanes

| Source or tranche | Admitted? | Requirement | Inspection state | Lane | Route and limits |
|---|---|---|---|---|---|
| M01–M10 main novels (Japanese EPUB) | yes | REQUIRED | PARTIAL (targeted, query-driven; Stage 2 in progress) | TEXT | Owner Drive folder → Drive connector download → local working plane; EPUB → plain text per chapter by the principal's extraction script (toc.ncx chapter map; kanji chapter numerals). Known artifact: ruby readings dropped (base text kept; empty parentheses remain where readings stood). |
| G01–G04 gaiden novels | yes | REQUIRED | PARTIAL | TEXT | Same |
| G05 short stories (DAGON, SILVER, GOLDEN, MORNING, DISHONOR) | yes | REQUIRED | PARTIAL | TEXT | Same |
| G05-INTERVIEW | yes, paratext only | OPTIONAL | Per participant receipts | TEXT | Never establishes fictional events or interiority |
| `*-CAST` front matter | publisher paratext | OPTIONAL | Used only for role identification | TEXT | Not narrative evidence |
| Adaptations, translations | no | OUT_OF_SCOPE | NOT_APPLICABLE | — | — |

**Diagnostic selection (MACRP-T):**
- *Units:* passages, not chapters.
- *Rule:* lexical queries over the admitted boundary, for names, address and pronoun forms, and workstream lexicons such as food, drink, laughter, apology and refusal forms. Local windows are read around the hits and expanded to the full scene where the situation requires it.
- *Whole chapters* may be read only where one scene spans the chapter, and the reader must declare it.
- *Prohibited:* sequential volume reading and per-unit records.
- *Logging:* each specialist logs its queries and the number of windows it inspected per volume.
- *Adverse units:* each specialist must include passages the baseline does not cite, and must search for counterexamples.
- *What this cannot show:* behavior not reachable by any query, such as unmarked tone or habits described without recurring lexis. Such cases are recorded as limits of the targeted capture.

**Uncited-source search:**
- Every specialist draws passages independently of baseline citations. The baseline is read only after the specialist's own observations, at a marked point.
- Reviewer B performs a separate uncited search over its own sample at Stage 4.

**Working-plane retrieval aids** (outside Git; never cited as evidence):
- A name-density table.
- A heuristic speech-attribution concordance. It is noisy, and every use must be verified in the passage.
- A quotation-length checker used for sanitization.

```yaml
execution_profile:
  product_surface: "Claude desktop app, Code tab (Claude Code / Agent SDK harness)"
  tool_runtime_location: "local Windows 11 workstation (owner's machine)"
  observation_date: "2026-12-05/06"
  capability_scope: "principal context plus separately spawned subagent contexts (Agent tool, general-purpose type, fresh context per participant, no shared conversation history)"
  source_transport: "Google Drive connector (owner's folder) -> local scratch working plane; EPUB checksums verified against baseline SOURCE_CHECKSUMS.txt"
  filesystem_read: "VERIFIED"
  filesystem_write: "VERIFIED"
  image_inspection: "UNVERIFIED (not required: text-only medium)"
  audio_content_inspection: "UNAVAILABLE (not required)"
  continuous_av_inspection: "UNAVAILABLE (not required)"
  git_write: "VERIFIED (principal only)"
  inspection_method: "Japanese plain text per chapter, extracted from the EPUBs; grep and windowed reading"
  inspection_lanes: [TEXT]
  independent_contexts: "VERIFIED"
```

## 5. Configuration, roster and workstream ownership

**Configuration: Dense.** The corpus is long and analytically dense, with many central subjects across three political systems. Specialists are split by subject group and workstream so that no context must hold more than it can inspect (protocol Section 5.3).

**Planned roster:**

| Role | Context type and runtime | Split | Independence notes | Requested reasoning (policy class → setting) |
|---|---|---|---|---|
| Principal | This session's main context (model `claude-opus-5-5`, exposed in the principal's own runtime) | Baseline, eligibility, diagnosis, assignments, occurrence and reconciliation registers, integration, completion | Writes Git; never answers or judges probes | DEEP_SYNTHESIS |
| Baseline inventory BL1–BL5 | Separate subagent contexts, packet-only | Documents as listed in Section 3 | No diagnosis seen; wrote the inventories that ground the diagnosis | SUBSTANTIVE_ANALYSIS → runtime default |
| Specialist S01 | Separate subagent context, packet-only | Reinhard, Kircheis, Annerose, Hilda; ws 1, 2, 3, 9, 10, 11 | Frozen before reconciliation; baseline read only after own observations | DEEP_SYNTHESIS → `xhigh` |
| Specialist S02 | Same | Yang, Julian, Frederica; ws 1, 2, 3, 9, 10, 11 | Same | DEEP_SYNTHESIS → `xhigh` |
| Specialist S03 | Same | The seven principals; ws 4, 5, 7 | Same | DEEP_SYNTHESIS → `high` |
| Specialist S04 | Same | Mittermeyer, Reuenthal, Oberstein, Müller; ws 1, 2, 3, 4, 9, 10, 11 | Same | DEEP_SYNTHESIS → `high` |
| Specialist S05 | Same | Imperial wider targets (and lead notes); ws 1, 2, 4, 9, 10, (11) | Same | DEEP_SYNTHESIS → `high` |
| Specialist S06 | Same | Imperial ensemble; ws 4, 5, 7 | Same | DEEP_SYNTHESIS → `high` |
| Specialist S07 | Same | Schönkopf, Attenborough, Poplin, Cazellnu, Merkatz (Alliance); ws 1, 2, 3, 4, 9, 10, 11 | Same | DEEP_SYNTHESIS → `high` |
| Specialist S08 | Same | Republican wider targets (and lead notes); ws 1, 2, 4, 9, 10, (11) | Same | DEEP_SYNTHESIS → `high` |
| Specialist S09 | Same | Republican ensemble incl. G02; ws 4, 5, 7 | Same | DEEP_SYNTHESIS → `high` |
| Specialist S10 | Same | Political actors and antagonists (and lead notes); all applicable ws | Same | DEEP_SYNTHESIS → `high` |
| Specialist S11 | Same | Japanese linguistic behavior, Imperial and third-force speakers; ws 6 (+7 verbal) | Same | PREMIUM_QUALITY_FIRST (owner-named: Japanese linguistic adjudication) → `max` |
| Specialist S12 | Same | Japanese linguistic behavior, Alliance and republican speakers; ws 6 (+7 verbal) | Same | PREMIUM_QUALITY_FIRST → `max` |
| Specialist S13 | Same | Directed relationship conditioning, cast-wide; ws 8 | Same | DEEP_SYNTHESIS → `xhigh` |
| Reviewer A | Separate context(s), planned for Stage 4 | Source fidelity, attribution, locators, epistemic labels; own sample | Never a reviser or a specialist | PREMIUM_QUALITY_FIRST → `xhigh` (planned) |
| Reviewer B (owns ws 12) | Separate context(s), planned for Stage 4 | Rival readings, counterexamples, overreach, caricature risk; uncited search | Same | PREMIUM_QUALITY_FIRST → `xhigh` (planned) |
| Probe designer | Separate subagent context, packet-only | Writes and seals the probe set; custodian of the sealed file | Never a reviser; does not see the diagnosis or any draft | PREMIUM_QUALITY_FIRST (adversarial design) → `xhigh` |
| Probe respondents | Fresh contexts, one per arm and batch, planned | Baseline, revised and control arms | Receive only the arm's model text and the conditions | BOUNDED_STANDARD → `medium` (planned) |
| Probe judges | Separate contexts, planned | Judge against source and sealed basis; blinded to arm where practicable | Never respondents, never authors | DEEP_SYNTHESIS → `high` (planned) |

The reasoning settings are what the principal requested through the runtime's effort parameter. Each subagent's actual model identity is recorded only where its own receipt observes it. No override of the model was requested, so subagents use the runtime default for spawned agents, which the principal cannot observe directly. Mapping: High → `high`; "consider Maximum" → `xhigh`; owner-named strongest reasoning for linguistic adjudication → `max`.

| Workstream | Owner role | Applicable? |
|---|---|---|
| 1 Psychology | S01, S02, S04, S07; S05, S08, S10 for the wider cast | yes |
| 2 Cognition | Same | yes |
| 3 Interiority | S01, S02, S04, S07, S10 | yes |
| 4 Behavioral microanalysis | S03, S06, S09; also S04, S05, S07, S08, S10 | yes |
| 5 Ordinary life | S03, S06, S09; S10 for its subjects | yes |
| 6 Linguistic behavior | S11, S12 | yes |
| 7 Humor and play | S03, S06, S09; verbal side S11, S12 | yes |
| 8 Relationship conditioning | S13 | yes |
| 9 Ethics and conflict | S01, S02, S04, S05, S07, S08, S10 | yes |
| 10 Competence and agency | Same | yes |
| 11 Longitudinal development | S01, S02, S04, S07; S05, S08, S10 where states differ | yes |
| 12 Adversarial evidence | Reviewer B, with every specialist reporting adverse evidence | yes |

## 6. Assignment packets and participation receipts

**Assignment packets.** They are committed in `packets/`, unaltered except that the local working-plane path prefix is redacted to `<scratchpad>/`.
- **Specialists:** `SPECIALIST_COMMON.md` gives:
  - the boundary, chronology and knowledge rules;
  - the reread-test discipline;
  - the observation, mechanism and preference forms;
  - sanitization (Japanese anchors of at most 25 characters);
  - prohibitions, front matter and receipt.

  `assignments/S01.md`–`S13.md` and `assignments/LING_COMMON.md` give each specialist's subjects, workstreams and baseline-reading order.
- **Baseline inventory:** `BL_COMMON.md`.
- **Probe designer:** `PROBE_DESIGNER_PACKET.md`. It contains the designer's instructions, sample, comparison groups and Amendment 1. It contains no probe content.
- **What packets withheld:** the principal's diagnosis (from specialists and the probe designer), other participants' findings, the sealed probe set, every repository file outside the packet, and git history.
- **Declared-scope freeze:** `DECLARED_SCOPE.md`, the declared scope as fixed before specialist launch.

**Pre-launch digests** (working-plane originals, SHA-256, recorded at 2026-12-06T02:22:42Z before any specialist was launched):

| File | SHA-256 |
|---|---|
| DECLARED_SCOPE.md | eb682ac16aa98df69436c3235035b7db86da8a7cf2d77cc3c7a3828ec827a171 |
| SPECIALIST_COMMON.md | db6dbb5f8010fed74e92a5fe09572b676cd16ba4d24a304297e48c9f05274475 |
| LING_COMMON.md | 4f5519737db55053fac6acf3c1c399eeaba2ff1255675fc1e4362d10c10edaff |
| S01 | 0e43d8f2e5c26a59e1f62148be40bea11e73d413e3fc7dfe636e441501568271 |
| S02 | e749c1721ad04d7b83988a64239fa3186948114462723147ec12f2ad4ad2c2e7 |
| S03 | e598fb01cf87b85c57d195d7c86c9d7f81bb174465fa546cf9783ba9377b5f14 |
| S04 | 5f216835c6286482ab16fea63db3fcb8742d4786188d57c9bf641f155669942a |
| S05 | 054f9d4b405f29090bdbfc80e282e9c635dd0bb7c82c1ba89e1b25be1aaa1857 |
| S06 | 83053306b7228b46470083c7fcbf08ee98d3dce27d86d2bfdf1d7189c71e2f27 |
| S07 | 649017ea606bdd7f2fd6ee5e96c76203086aedcaf3b098a1fb1f7dbdff1bc8ed |
| S08 | 7c2195d739ac0efc0caa64f22690bb921ba56de01e460d61659d816dccf9f4b6 |
| S09 | a45b7ad22590e6c6aa166900e1bf28ed87b690b5ecae7a2de97b4b1198453e4d |
| S10 | 5d29774440b90d5e5869243a899031ee46b8d77ee6355c786e3c057a9ddbbea3 |
| S11 | 47fea86dcab37077e4e6964a7c533062e9f15e0767060bb316452a5dcb39c564 |
| S12 | 3a4f52c0126ca45340088c98408a9e3397001485877c1aa2071160370d2762cc |
| S13 | 885264e6468d609c83f4ad22010f828b406c595a1d56a6a3dfa8464887aa3e22 |
| PROBE_DESIGNER_PACKET.md (with Amendment 1) | 3cb6d79ea003140557392b3dad6f0e000a68e43b7a0f51efcbded3178d92f2fa |

**Receipts** (observed facts only; the specialists' receipts are added at tranche 2):

| Participant | Context separation | Material actually inspected | Saw baseline, draft or probe material? | Auto-loaded instructions | Latent knowledge | Frozen findings | Observed model or settings |
|---|---|---|---|---|---|---|---|
| BL1 (baseline inventory: 02, 03, 13) | Separate subagent context | 02, 03 and 13 in full; locator spot-checks in the chapter texts (appendix header and §0) | Baseline: yes, by design. Draft: no. Probe: no | Not stated in its appendix | Recognized the work (stated in its reply); judgments rest on packet checks | `baseline_assessment/…BL1…` | Not exposed |
| BL2 (04, 12) | Same | 04 and 12 in full; source spot-checks as listed in its §9 | Same | the workspace-level `AGENTS.md` (outside this repository) (audiovisual routing note; not acted on) | Recognized; no judgment relies on it | `…BL2…` | Not exposed |
| BL3 (05, 07) | Same | 05 and 07 in full; spot-checks as listed in its §H | Same | Same AGENTS.md | Recognized; used only to choose search names | `…BL3…` | Not exposed |
| BL4 (06, 10) | Same | 06 and 10 in full; spot-checks as listed in its reply | Same | Same AGENTS.md | Recognized; used only to choose search names | `…BL4…` | Not exposed |
| BL5 (01, 08, 09, 11, 14, 15) | Same | 11, 14 and 15 in full; 01, 08 and 09 in part with searches; searches in 02–07, 10, 12, 13; source excerpts as listed | Same | Same AGENTS.md, plus a git attribution reminder and a task-list hook note (ignored) | Recognized; prompted checks only | `…BL5…` | Not exposed |
| Probe designer | Separate subagent context | Pending (its receipt is returned with the digest) | Baseline: permitted, for Test F design. Draft: no | Pending | Pending | Sealed set (custodian: probe designer's output file) | Pending |

**Exposure incidents:**
- **BL4 write-rule breach:** BL4 reported creating temporary helper scripts and count files in a scratch folder against its "write nothing except the output file" rule, and deleted them before finishing. No exposure resulted: the files held only counts over the source text.
- **Probe-designer amendment:** after launch, the probe designer received one message correcting the E/G-only sample. It contained subject names only and no diagnosis.

## 7. Observations, occurrences and frozen findings

Pending (tranche 2: frozen finding records under `findings/`; tranche 3: occurrence register).

## 8. Reconciliation register

Pending (tranche 3).

## 9. Planned and delivered outputs

| Output | Subject and state | Home | Draft path (tranche 3) | Kind | Authority at acceptance |
|---|---|---|---|---|---|
| Per-subject reconstruction models | each target, all states | New home in this run folder, pending holds H1/H2 | `drafts/models/` | new (no baseline model exists) | `draft_noncurrent` until owner route |
| Compact models | ELIGIBLE_WITH_LIMITS targets | Same | `drafts/models/` | new | Same |
| Cross-character discrimination matrix | comparison groups | Same | `drafts/` | new | Same |
| Directed relationship conditioning table | prioritized dyads | Same | `drafts/` | new | Same |
| Japanese register matrices | targets with sufficient speech | Same | `drafts/` | new | Same |
| Locator erratum register | baseline documents | Proposed erratum route for the frozen release | `drafts/` | erratum draft | Same |
| Monograph qualification record | all targets | Same | `drafts/` | new | Same |
| Successor-monograph decision for 02/03 | Reinhard, Yang | Successor route only if warranted | decided at Stage 3 | successor or none | Same |
| Owner-route patch proposals | entrypoint run registration; architecture and corpus-map extension | Owner-reviewed governance change | `drafts/governance_proposals/` | proposal | Not applied by this run |

## 10. Test strategy and results

**Strategy:** Appendix A §7 and the probe-designer packet.
- **Stratified sample**, fixed before revision:
  - **Full battery** (A or B, C coverage, E, G): 21 subjects.
  - **E and G only:** 11 subjects.
  - **Composition:** at least four C probes over CG1–CG6, at least two D probes, F for Reinhard and Yang plus a reserve, and at least six untargeted probes.
- **Arms:** baseline (the subject's baseline home sections); revised (the revised model); control for A and C probes (no model: name and conditions only).
- **Exposure:** outcome exposure is at best MASKED for source encounters. Latent knowledge is CANNOT_BE_EXCLUDED.

**Probe set:**
- Designer: an independent subagent context.
- Custodian: the probe designer's sealed output file on the working plane. It is not to be opened by the principal or any reviser before the revised artifacts are frozen.
- Sealed digest: pending; to be recorded here in a commit before revision begins.
- Full set: to be committed after the revised artifacts are frozen.
- Probe exposure: SEALED_FROM_REVISERS by procedure. Note: the principal has technical file-system access; sealing is procedural and is recorded as such.

## 11. Baseline comparison

Pending (Stage 4).

## 12. Acceptance

Pending (Stage 4).

## 13. Completion, remaining gaps and leads

Pending.

## 14. Checkpoints and resumption

| Stage | Stage state | Commit | Audit (head and result) | Verified by | Next authorized action |
|---|---|---|---|---|---|
| 1 Configuration and baseline | READY_FOR_HANDOFF (this commit) | recorded after push | pending | principal | Stage 2 |
| 2 Independent findings frozen | IN_PROGRESS (13 specialists running in separate contexts) | — | — | — | Commit frozen records |
| 3 Drafts | PLANNED | — | — | — | — |
| 4 Acceptance and completion | PLANNED | — | — | — | — |

**Resumption.** Recover from this record, the branch and `main`. The working plane is outside Git and holds:
- the source text;
- the specialists' outputs before commit;
- the sealed probe set.

A lost working plane does not invalidate committed records. A specialist context lost before its record is committed is rerun fresh with a new receipt.

## Appendix A — declared scope

The declared scope, diagnosis D01–D13 with evidence pointers, eligibility, modes, selection rule, outputs, test strategy, acceptance criteria and stop conditions are in `packets/DECLARED_SCOPE.md`. It is the pre-launch freeze; the digest is in Section 6.
