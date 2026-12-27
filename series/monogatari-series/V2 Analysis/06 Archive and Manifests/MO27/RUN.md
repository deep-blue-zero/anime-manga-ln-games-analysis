---
title: Monogatari retrospective audit and reconstruction run MO27
artifact_id: MO27
artifact_type: macrp_run_record
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
macrp_protocol_version: "1.1"
---

# Monogatari V2 retrospective audit and reconstruction

## 1. Start here

Configuration IN_PROGRESS. The independent volume audit precedes reconciliation. After configuration passes its repository audit, seal the test set and freeze specialist findings before drafting. No subject has been accepted. No known conflicting owner.

```yaml
macrp_run:
  run_id: MO27
  modes:
    monogatari-series:araragi-koyomi@original-light-novels: MACRP-R
    monogatari-series:senjogahara-hitagi@original-light-novels: MACRP-T
    monogatari-series:shinobu-oshino@original-light-novels: MACRP-R
    monogatari-series:hanekawa-tsubasa@original-light-novels: MACRP-T
    monogatari-series:sengoku-nadeko@original-light-novels: MACRP-R
    Hachikuji Mayoi: MACRP-R
    Kanbaru Suruga: MACRP-R
    Oikura Sodachi: MACRP-R
    Araragi Karen: MACRP-R
    Araragi Tsukihi: MACRP-R
    Oshino Meme: MACRP-R
    Kaiki Deishuu: MACRP-R
    Gaen Izuko: MACRP-R
    Kagenui Yozuru: MACRP-R
    Oshino Ougi: MACRP-R
    Ononoki Yotsugi: MACRP-R
    additional_subjects_selected_by_section_2: MACRP-R
  pass_state: active
  accepted_subjects: []
  next_stage: Freeze independent findings and seal probes before revising models.
  project_root: series/monogatari-series
  canonical_entrypoint: series/monogatari-series/V2 Analysis/CURRENT_STATE_AND_CORPUS_MAP.md
  run_record_path: series/monogatari-series/V2 Analysis/06 Archive and Manifests/MO27/RUN.md
  held_artifacts:
    - series/monogatari-series/V2 Analysis/CURRENT_STATE_AND_CORPUS_MAP.md
    - series/monogatari-series/V2 Analysis/06 Archive and Manifests/MO27/
  governing_method: 00 Frameworks/MONOGATARI_V2_ANALYTICAL_METHOD.md v2.0
  governing_architecture: 00 Frameworks/MONOGATARI_V2_MULTI_DOCUMENT_SYNTHESIS_ARCHITECTURE.md v2.1
  reconstruction_method: governance/analytical-methods/GENERIC_CHARACTER_RECONSTRUCTION_METHOD.md v1.3 under local architecture IV and phase 5.5
  baseline_commit: b865496c145ba2cf513299324df78ea26c6e7736
  publication_branch: series/monogatari-series
  pull_request: null
  last_audited_head: null
  last_verified_checkpoint: null
```

## 2. Authorization and scope

The owner requested execution of MONOGATARI_CODEX_VOLUME_AUDIT_AND_MACRP_PROMPT.md (SHA-256 b94d1522cc67d6aedd3c072d4edca3b641305e671c4bc3bc80c0d1e3a2098b3a) on 27 December 2026 UTC. Audit each V2 analysis in full against risk-selected Japanese passages, test the downstream syntheses, execute R for every eligible subject with T only for localized capture gaps, build the missing joins and submit a source-free draft PR. No merge, admission, sequential restart, global evaluation or adaptation work.

Every subject runs through R. T in the roster denotes an additional diagnostic for the named pair only. Screen all substantial distributed portraits, including single-arc figures and constructed agents. Varying conduct across interlocutors or situations with a discriminating countercondition qualifies a portrait. Operational use also needs state separation, mundane and stress evidence, directed written voice, exceptions and a defensible limit on transfer. Partial states remain explicit. A lack of independent narration alone does not disqualify a subject.

Bounds are first depicted through last supported state, within V01–V30 and locally placed supplements. Compare Koyomi@V04 and @V01 with @V23 and @V30, Hitagi@V01 with @V08, @V18 and @V30, Shinobu@V21 origin with @V04, diminished @V01, renewed @V18 and household @V30, Tsubasa@V04–V08 with travel and mediated @V23, Nadeko@V02, @V11, @V13, @V22 and @V29–V30. Separate Black Hanekawa and the represented Nadekos by controller. For D09–D11 and distributed candidates compare each first, changed and last evidenced state, splitting within units. Unknown intervals stay open. No off-page biography. All observers are retrospective.

All twelve workstreams and protocol section 12.1 are REQUIRED. Also require an artifact and attachment coverage matrix, structural and semantic denominators, migration exceptions, severity and disposition ledger, dependencies through the continuous argument, immutable-history checks, explicit Japanese source and speaker routes, earlier versus latest tests, and independent exact-head review. Stop affected work on unresolved authority, unavailable evidence or independent capacity, material drift, conflict, scope expansion or a reread requirement. Preserve other work. No scope reduction by omission.

## 3. Frozen inputs and diagnosis

[Baseline concordance](BASE.md) identifies all 80 inputs and 33 editions. The registry row is PRESENT_VERIFIED, PRESENT_REVIEWED and GIT_PRIMARY. The full v1.42 map routes this mature imported corpus under initiation 3.9.2. Its Phase 0 decisions v1.0 and inventory v1.33 govern the supplied Japanese spine. No opt-in restart, project closure, competing branch, series PR or previous local pass found at freeze. The six open branches at inspection concerned discovery, reconstruction evaluation, Haikyu, Oregairu, PACTRIH and governance. The existing shared main checkout was dirty and behind. The isolated worktree started clean at the fetched main SHA. No target drift observed at setup.

**ELIGIBLE_WITH_LIMITS.** D04–D08 supply five curated portraits. D09–D11 contain ensemble, professional and constructed-person treatments. Their substantial distributed analysis supports review without assuming standalone completion. No separate qualification register or operational model was found. The November compatibility report simulated configuration only. The November Hitagi and Hanekawa capability records assessed D05 and D07 respectively, with no D25 or direct source battery to inherit. Their locator, interiority and ordinary-life concerns are leads only. No earlier sealed prediction results located in the series tree.

| Finding | Diagnosis and handling |
|---|---|
| MO27-R1 | Minor routing failure. Map section 1 retained a fourteen-document count and section 10 item 21 stopped at D02. Sections 35–54 and the files establish D01–D21 and the continuous synthesis. Correct the live routing lines only. |
| MO27-R2 | Editorial legacy status. The proposed label on method 2.0 coexists with adoption by architecture 2.1 and map section 3. Retain the imported file and state the mature retrospective route in the map. This does not open a prospective gate. |
| MO27-R3 | Historical references. Crosswalk checks matched all 80 Git hashes, comprising 24 exact copies, 55 authority normalizations and one transcript publication repair. Historical Drive hashes identify earlier bytes. The V19 handoff is the sole baseline archive-directory file. The package ZIPs remain external and the V1 synthesis text is pointer-only. No archive copy substitutes for Git. |
| MO27-R4 | Major operational gap across subjects, not a refutation of the essays. D21 routes evidence but D22–D25 do not exist. Build bounded candidates in order from L03/D03, L08/D18, L01–L09/D12 and the relevant portraits. D20 and the continuous synthesis cannot originate claims. |
| MO27-T1 | D07 section 8.3, D05 relationship treatment and E08-017 compress an ordinary exchange into a claim about the ability to prefer. The operational distinction between observed selection, accommodation, a speaker's inference and a stable aversion requires renewed capture. See section 4. |

The versioned chronology closes Final at C344, Off at C444, Monster at C686, Family at C729, H at C741 and M at C764. Publication append IDs are independent of story time. Preserve the four numbered checkpoints and supplementary integration freeze, placement controls, all sequential artifacts and package history. L01–L09 are cumulative current inputs by map section 6. Their historical rows remain untouched. No final Phase 9 release or byte lock on the map was identified. No claim changes on the strength of a migration digest alone.

## 4. Inspection contract

TEXT is REQUIRED. Identity and structural traversal are COMPLETE_FOR_DECLARED_SCOPE. Semantic checks are PARTIAL. The scenario book permits topic-level conversational evidence. The shorts permit historical local states with independent release horizons. Guide witnesses control release-local wording only. Numbered prose controls material conflicts over hard plot, durable mechanics and mature states. No audio, video, translations or franchise extensions (OUT_OF_SCOPE, zero). Image-only claims require direct STILL_IMAGE review if adjudicated.

T1 selects only V08, the domestic food exchange and immediate response, by kitchen, meal and seasoning terms near E08-017. Test whether Hanekawa expresses a choice, complies with a host or is characterized by Hitagi, and whether reciprocal humor changes the decision. Include contrary turns, identify speaker, audience, exact Japanese and opportunity. Close when the local contrast supports a conditional rule or a documented abstention. Exclude other meals, the tiger climax and later travel because they change the situation and cannot establish what this guest chose here. One exchange, no general reading or advancement. Other ordinary searches verify existing rules and look for exceptions. Volume auditors choose ordinary and consequential samples before consulting each old reading. Reviewer B independently searches beyond cited examples.

```yaml
execution_profile:
  product_surface: Codex
  tool_runtime_location: owner Windows workstation
  observation_date: "2026-12-27"
  capability_scope: Japanese EPUB, OPF and ruby, Git and separate packet contexts
  source_transport: owner local edition checked by SHA-256
  filesystem_read: VERIFIED
  filesystem_write: VERIFIED
  image_inspection: UNVERIFIED
  audio_content_inspection: UNVERIFIED
  continuous_av_inspection: UNVERIFIED
  git_write: VERIFIED
  independent_contexts: VERIFIED
  inspection_method: in-memory ZIP and XML inspection, selected original passages read in context
  inspection_lanes: [TEXT]
```

## 5. Owners

LOCAL_ONLY refers to tool access. Direct local source comparison and owner-requested Git execution favor this arrangement. CPU ZIP and XML processing is small, deterministic and I/O bound. No ML inference or media decoding is involved. MACRP 1.1, runbook 1.0, reasoning 2.5, topology 1.5, long-series 1.3, initiation 1.13, handoff 1.6 and archive 1.0 apply at the baseline. Runtime model identifiers, reasoning controls and cost are unknown unless independently exposed. The principal recognizes the series. No exclusion of latent knowledge.

Dense responsibilities split by tranche in successive detached contexts. Volume specialists own psychology, cognition, interiority, microbehavior, ordinary conduct, language, humor, relationships, ethics, competence and temporal change (1–11) within their samples. Character specialists revisit those dimensions across volumes. A distinct T specialist covers 4–8 for T1. Reviewer A checks source fidelity and attribution and Reviewer B owns 12, including uncited adverse cases. Both inspect Japanese independently. The principal owns identity, synthesis, source adjudication, all Git writes and shared state. A separate designer holds the sealed set, with fresh respondents by condition and a distinct source-aware judge. Use SUBSTANTIVE_ANALYSIS for bounded observations, DEEP_SYNTHESIS for modeling and adjudication, PREMIUM_QUALITY_FIRST for cross-model reconciliation because a single misassigned voice can propagate across every later state. Test that risk through changed-recipient and knowledge probes. The working estimate is 32 long analytical readings plus five checkpoints and downstream review. Reserve separate cycles for correction, retesting and publication.

## 6. Packets and receipts

VA assignments supply only the allocated Japanese source route, edition key, locator grammar, handoff section 15 and the corresponding prior reading after source selection. No model, probe or principal diagnosis. Participants report actual exposure, material inspected, counterevidence and precise block ranges in their own source-free records. No participant operates Git. Later packets follow the same separation and restrict respondents to assigned inputs. Preserve individual records before reconciliation.

## 7–9. Occurrences, reconciliation and outputs

Use the MO27 directory for run records, findings, coverage, review, errata and working candidates. Reconcile by fictional occurrence, including paired witnesses, flashbacks and re-presentations. Follow section 8.1 dispositions separately from PRESERVE, STRENGTHEN, REVISE, DOWNGRADE, REJECT and OPEN. TF records presentation, NR and CD attribute accounts, SI and IT mark inference and interpretation, UA preserves alternatives, RC dates a later correction and VJ requires a stated standard. No unsupported claim receives a fact label.

D22–D25 target the four filenames in architecture IV under 04 Specialist Synthesis after review. Drafts stay under MO27 until eligible. D24 must substantially resolve selection before D25 compilation. Route new conclusions to an upstream correction first. No reciprocal links on drafts. Frozen successors need the section 9.5 owner transaction, with a separate approved routing solution for byte locks. The qualification assessment belongs with the run until a standing home is adopted.

## 10–11. Tests and comparison

Seal definitions, withheld outcomes and independent grading grounds before model revision. Retain only the digest here until draft freeze. Run E and G on every changed subject, A or B and individuation on a stratified sample spanning focalizers, professional and domestic roles, early and late states. Include ordinary, exceptional, false-knowledge and supplementary traps, D for extended interaction and F for central monographs. Compare with matched unaided answers and available monograph-only controls. There is no old D25 arm. Blind by neutral labels and equal response bounds. Record outcome, latent and reviser exposure separately, confidence, D0–D3, calibration, abstentions and exclusions. No prospective credit from retrospective material. Keep failed tests and label exposed reruns.

## 12–14. Acceptance and recovery

All fifteen criteria and additional owner conditions remain under review. No discovery or evaluation change is asserted. Resume from the latest verified commit, check governing inputs and target drift, preserve independent receipts and verify each publication head before the next push. Required checkpoints are configuration, frozen findings, reconciled drafts and acceptance. The PR records its own final head and audit to avoid a self-referential hash.
