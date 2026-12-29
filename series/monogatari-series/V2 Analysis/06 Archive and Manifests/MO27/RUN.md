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

The [first source reviews](#6-packets-and-receipts) cover all 32 independent records. Their 103 numbered exceptions and qualifications enter reconciliation before rule construction. Use [LOC](LOC.md) for direct coverage and [WORDS](WORDS.md) for passage checks. Six evaluation packets remain sealed. No portrait or model has passed acceptance.

```yaml
macrp_run:
  run_id: MO27
  modes:
    monogatari-series:araragi-koyomi@original-light-novels: MACRP-T
    monogatari-series:senjogahara-hitagi@original-light-novels: MACRP-T
    monogatari-series:shinobu-oshino@original-light-novels: MACRP-R
    monogatari-series:hanekawa-tsubasa@original-light-novels: MACRP-T
    monogatari-series:sengoku-nadeko@original-light-novels: MACRP-R
    Hachikuji Mayoi: MACRP-R
    Kanbaru Suruga: MACRP-R
    Oikura Sodachi: MACRP-T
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
  next_stage: Resolve source review exceptions, integrate evidence and test adverse cases. Record occurrence, coverage, dependency and subject decisions.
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
  pull_request: https://github.com/deep-blue-zero/anime-manga-ln-games-analysis/pull/1122
  last_audited_head: ad087760a9eb857ca67c08b733c70bead5df6074
  last_verified_checkpoint: independent_source_reviews_preserved
```

## 2. Authorization and scope

The owner requested execution of MONOGATARI_CODEX_VOLUME_AUDIT_AND_MACRP_PROMPT.md (SHA-256 b94d1522cc67d6aedd3c072d4edca3b641305e671c4bc3bc80c0d1e3a2098b3a) on 27 December 2026 UTC. Audit each V2 analysis in full against risk-selected Japanese passages, test the downstream syntheses, execute R for every eligible subject with T only for localized capture gaps, build the missing joins and submit a source-free draft PR. No merge, admission, sequential restart, global evaluation or adaptation work.

Every subject runs through R. T in the roster denotes an additional diagnostic for the named participants in section 4 only. Screen all substantial distributed portraits, including single-arc figures and constructed agents. Varying conduct across interlocutors or situations with a discriminating countercondition qualifies a portrait. Operational use also needs state separation, mundane and stress evidence, directed written voice, exceptions and a defensible limit on transfer. Partial states remain explicit. A lack of independent narration alone does not disqualify a subject.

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
| MO27-T2 | V16 §§9, 11 and 15, C233 and L07 531–32 compare injury, protection and treatment. Their account lacks a consequential intervention in the same case, identified by an adverse check on the comparison at Lost §008. Determine the division of knowledge, initiative and effects locally. |

Historical verification on 27 December used the crosswalk's 80 file identifiers. All 80 Drive names, sizes and SHA-256 values agreed with the migration source fields. The map and eight historical V2 folders yielded no additional analytical targets. A search for the missing appendix names and the earlier V1 synthesis located no usable successor. A local copy of the legacy V1 transcript also matched the historical digest 2076d53381aa886af9c139c5fb309ba426aac6be069d9d3fd126b8f397411639. This establishes lineage only. The cleaned Git transcript remains the historical reference.

The versioned chronology closes Final at C344, Off at C444, Monster at C686, Family at C729, H at C741 and M at C764. Publication append IDs are independent of story time. Preserve the four numbered checkpoints and supplementary integration freeze, placement controls, all sequential artifacts and package history. L01–L09 are cumulative current inputs by map section 6. Their historical rows remain untouched. No final Phase 9 release or byte lock on the map was identified. No claim changes on the strength of a migration digest alone.

## 4. Inspection contract

TEXT is REQUIRED. Identity and structural traversal are COMPLETE_FOR_DECLARED_SCOPE. Semantic checks are PARTIAL. The scenario book permits topic-level conversational evidence. The shorts permit historical local states with independent release horizons. Guide witnesses control release-local wording only. Numbered prose controls material conflicts over hard plot, durable mechanics and mature states. No audio, video, translations or franchise extensions (OUT_OF_SCOPE, zero). Image-only claims require direct STILL_IMAGE review if adjudicated.

T1 selects only V08, the domestic food exchange and immediate response, by kitchen, meal and seasoning terms near E08-017. Test whether Hanekawa expresses a choice, complies with a host or is characterized by Hitagi, and whether reciprocal humor changes the decision. Include contrary turns, identify speaker, audience, exact Japanese and opportunity. Close when the local contrast supports a conditional rule or a documented abstention. Exclude other meals, the tiger climax and later travel because they change the situation and cannot establish what this guest chose here. One exchange, no general reading or advancement. Other ordinary searches verify existing rules and look for exceptions. Volume auditors choose ordinary and consequential samples before consulting each old reading. Reviewer B independently searches beyond cited examples.

At 05:11 UTC on 27 December 2026, before dispatch of T2, the principal recorded an additional diagnostic under the owner's express request for bounded T on independently identified deficiencies. Workstreams 4, 6 and 8–10 for Koyomi, Sodachi and Tsubasa at V16 Lost §008. Search only the visit from entry through the first sustained proposal to talk, using the cheek, document, blood and tea as retrieval cues. Does the text support describing the encounter solely as helping an injured person? Check initiators, bodily constraints, tacit cooperation, response, interest and competing interpretations. Close at a directed account of treatment and knowledge or explicit uncertainty in those dimensions. Do not reopen the whole quarrel, the family reconstruction, other vampire cases or subsequent illness. Those cannot settle what anyone agreed to here. Use one separate source-first specialist, principal and later separate source-aware critical review as for T1. Both T diagnostics concern single encounters, with no run of units, independent deep reading or advance. The T specialist's finding record is provenance. The integrated evidence record carries the targeted scope, observations, decisions and acceptance review.

```yaml
execution_profile:
  product_surface: Codex
  tool_runtime_location: owner Windows workstation
  observation_date: "2026-12-27"
  capability_scope: Japanese EPUB, OPF and ruby, Git and separate packet contexts
  source_transport: owner local edition checked by SHA-256
  filesystem_read: VERIFIED
  filesystem_write: VERIFIED
  image_inspection: VERIFIED
  audio_content_inspection: UNVERIFIED
  continuous_av_inspection: UNVERIFIED
  git_write: VERIFIED
  independent_contexts: VERIFIED
  inspection_method: in-memory ZIP and XML inspection, selected original passages read in context
  inspection_lanes: [TEXT, STILL_IMAGE]
```

## 5. Owners

LOCAL_ONLY refers to tool access. Direct local source comparison and owner-requested Git execution favor this arrangement. CPU ZIP and XML processing is small, deterministic and I/O bound. No ML inference or media decoding is involved. MACRP 1.1, runbook 1.0, reasoning 2.5, topology 1.5, long-series 1.3, initiation 1.13, handoff 1.6 and archive 1.0 apply at the baseline. Runtime model identifiers, reasoning controls and cost are unknown unless independently exposed. The principal recognizes the series. No exclusion of latent knowledge.

Dense responsibilities split by tranche in successive detached contexts. Volume specialists own psychology, cognition, interiority, microbehavior, ordinary conduct, language, humor, relationships, ethics, competence and temporal change (1–11) within their samples. Character specialists revisit those dimensions across volumes. A distinct T specialist covers 4–8 for T1. Reviewer A checks source fidelity and attribution and Reviewer B owns 12, including uncited adverse cases. Both inspect Japanese independently. The principal owns identity, synthesis, source adjudication, all Git writes and shared state. A separate designer holds the sealed set, with fresh respondents by condition and a distinct source-aware judge. Use SUBSTANTIVE_ANALYSIS for bounded observations, DEEP_SYNTHESIS for modeling and adjudication, PREMIUM_QUALITY_FIRST for cross-model reconciliation because a single misassigned voice can propagate across every later state. Test that risk through changed-recipient and knowledge probes. The working estimate is 32 long analytical readings plus five checkpoints and downstream review. Reserve separate cycles for correction, retesting and publication.

## 6. Packets and receipts

VA assignments supply only the allocated Japanese source route, edition key, locator grammar, handoff section 15 and the corresponding prior reading after source selection. No model, probe or principal diagnosis. Participants report actual exposure, material inspected, counterevidence and precise block ranges in their own source-free records. No participant operates Git. Later packets follow the same separation and restrict respondents to assigned inputs. Preserve individual records before reconciliation.

The six independent audits below cover all thirty prior numbered readings. Their 540 numbered submissions include confirmations, alternative readings, additions, proposed errors and editorial notes. Local labels belong to the submitting auditor until adjudication. All have POST_REVEAL exposure. Each began with an empty conversation history apart from the runtime, assignment and listed inputs. Earlier assignments in a block could inform later judgments. Selection within a block proceeded by supplied order. Concurrent work in other blocks gives no reader a prospective claim. Use the receipts for precise exposure and COVER intervals.

| Contributor | Prior readings | Rows | Japanese blocks |
|---|---|---:|---:|
| [VA01](VA01.md) | V01–V07 | 80 | 7,371 |
| [VA08](VA08.md) | V08–V13 | 76 | 7,335 |
| [VA14](VA14.md) | V14–V19 | 114 | 7,068 |
| [VA20](VA20.md) | V20–V23 | 114 | 6,830 |
| [VA24](VA24.md) | V24–V27 | 90 | 6,071 |
| [VA28](VA28.md) | V28–V30 | 66 | 4,395 |

Total prior lines 44,716 including trailing empty lines in V09, V10, V14 and V23. The authors variously stop at final prose or include the last blank. Across the six records 39,070 of 130,839 distinct numbered blocks were viewed in full, excluding previews. This count excludes other roles and V21's nine image pages, p007 through p015, each viewed by both VA20 and the principal. The pointer in VA28-029 extends seven blocks before the reported V29 range. Those seven receive no VA28 coverage credit and require separate checking. Review the wording, narrative frame and literal mechanism independently of these totals.

| Contributor | Prior evidence | Rows | Japanese blocks |
|---|---|---:|---:|
| [VAS](VAS.md) | H, M and common placement in full including the five guide pairs | 102 | 736 H, 2,179 M and 164 G |
| [T1](T1.md) | One V08 guest and host exchange, targeted V08, D05 and D07 comparison | 11 | 201 V08 |

VAS examined 3,197 prior lines including 545 in the placement audit. Its 3,079 inspected blocks come from 4,635 available blocks. The 164 guide blocks add a wording channel only. T1 is separately sampled and overlaps VA08. The principal will count the union across roles and keep the exchange in one occurrence. The roles' receipts identify initial access, subsequent comparisons and outstanding questions.

| Contributor | Primary prior readings in full | Rows | Japanese blocks |
|---|---|---:|---:|
| [R1](R1.md) | D04–D05 | 98 | 4,281 |
| [R2](R2.md) | D06–D07 | 93 | 7,215 |
| [R3](R3.md) | D08 | 112 | 7,714 |
| [R4](R4.md) | D09 | 108 | 6,887 |
| [R5](R5.md) | D10 | 62 | 5,707 |
| [R6](R6.md) | D11 | 46 | 3,479 |

These are per-reader counts. One occurrence can inform several roles, one claim can have several manifestations and one reader's submission can be rejected. Preserve the individual judgments as submitted. Each detached R context had access to the admitted Japanese and to the assigned synthesis and its named dependencies after initial selection. They had no model drafts or evaluation material. Use each receipt for the narrower actual access and any passages first read after the synthesis.

| Contributor | Primary prior coverage | Rows | Japanese blocks |
|---|---|---:|---:|
| [T2](T2.md) | One intervention within V16, targeted comparison | 14 | 133 |
| [S1](S1.md) | D01–D03 | 29 | 1,582 |
| [S2](S2.md) | D12–D14 | 54 | 3,575 |
| [S3](S3.md) | D15–D17 | 52 | 3,613 |
| [S4](S4.md) | D18–D20 | 41 | 2,214 |
| [S5](S5.md) | D21 and continuous synthesis | 48 | 3,467 |
| [S6](S6.md) | Final and Off checkpoints | 39 | 2,153 |
| [S7](S7.md) | Monster, supplied Family and supplementary integration checkpoints | 39 | 2,659 |

The synthesis review includes the full assigned files with stratified tracing into dependencies. Counts here and above are separate-context receipts. They overlap substantially. They measure selected Japanese blocks read, excluding structure and search previews. Unique coverage, uninspected blocks and the accepted claim register require separate accounting. No proposed judgment at this stage licenses model use. T1 and T2 are local evidence checks, each with its own independent specialist. The principal also examined embedded characters where plain-text retrieval can lose a word or mistake a reply for silence. Full occurrence routes will accompany reconciliation.

| Contributor | Primary prior coverage | Rows | Japanese blocks |
|---|---|---:|---:|
| [J1](J1.md) | L01–L03 | 28 | 2,402 |
| [J2](J2.md) | L04–L06 | 27 | 2,623 |
| [J3](J3.md) | L07–L09 | 33 | 2,344 |
| [J4](J4.md) | Historical and Phase 0 controls, provenance, V19 handoff | 22 | 2,776 |
| [K1](K1.md) | Early cast and continuations, including the school meeting | 86 | 4,589 |
| [K2](K2.md) | Sports, school, drawn figures, hospital | 64 | 4,741 |
| [K3](K3.md) | Adult and professional roles including V23 and V30 | 31 | 2,952 |
| [K7](K7.md) | University cases | 27 | 4,066 |
| [K8](K8.md) | Vampires, hunters, later conflicts, Black and Kako | 41 | 5,572 |
| [K9](K9.md) | Households, alternative appearances and omission checks | 60 | 5,890 |

The J readers audit the longitudinal and historical layer. The K readers test person-level sufficiency across existing homes. Their judgments about qualification, severity and independence of a state can conflict. Do not count a vote or convert every proposed model addition into a fault in the original reading. A runtime interruption ended K4–K6 before delivery. K7–K9 repeated the assignments in fresh contexts without access to those fragments. The principal had seen beginnings of the interrupted files including preliminary family proposals. Exclude all three fragments from the evidence, coverage and review counts. The principal has both baseline and specialist exposure.

Reviewer A began source-fidelity review against the unaltered records. The first assignments split the numbered and supplementary findings between AV1 and AV2 and the first character returns to AR1. This preliminary review neither certifies later products nor replaces review of the publication head.

Independent source review extends to every assignment group. Separate B contexts began looking for adverse examples through Japanese before consulting analysis. The first assignments concern Koyomi and Hitagi, vampires and origin testimony, and Tsubasa and the beings associated with her.

[LOC](LOC.md) fixes the principal's inspection snapshot at 73,627 distinct edition blocks. This number excludes independent readers and additional review after the table was made. Structural parsing and preview-only searches do not count toward it. [WORDS](WORDS.md) distinguishes wording, locators, turn attribution and consequences. The records use the original reading IDs. Neither file supplies final D23 or independent acceptance.

### Source verification before integration

Nine separate Reviewer A contexts received the original submissions and source routes. Each reviewed its assigned records in full. Each had exposure to at least the assignment, and often the receipt or findings, before source selection. These are independent checks of prior claims. No reviewer had the principal’s proposed corrections or sealed evaluations as inputs. See the individual declarations for order, familiarity, interrupted displays and verification limits. The principal read these returns and compared named exceptions with source and earlier checks. Their positions remain attributable to the reviewers pending integration.

| Reviewer | Inputs | Whole blocks | Numbered notes | SHA-256 |
|---|---|---:|---:|---|
| [AV1](AV1.md) | VA01, VA08, VA14, T1, T2 | 2,318 | 11 | `d71f85cb8d8af5b3057ce71dbe3c9c1cfdccd1a6d361af8abe7c57acf3eb420e` |
| [AV2](AV2.md) | VA20, VA24, VA28, VAS | 2,925 | 7 | `1381801ddbc19ec6e12d87e6c220965a01023b82ea4afd0a000a30f317368837` |
| [AR1](AR1.md) | R1–R3 | 2,922 | 13 | `20df1f5bb28ea6bc606b7b1709028d7bfb25cbc1158930f09f02302329ae7465` |
| [AR2](AR2.md) | R4–R6 | 2,608 | 14 | `ca60320e878a718864f12d812d3ce3af9bf97f2a213d7f30387627bb4b1bceaf` |
| [AS1](AS1.md) | S1–S4 | 2,606 | 14 | `0c555990745fe2fdc502e34deb953f136de28f417bf54881b590ff4764239e87` |
| [AS2](AS2.md) | S5–S7, J4 | 2,330 | 12 | `31ba269e30f1636bc6b459e355e609e8f1abb2a2c633602b936a5742fb7ede3e` |
| [AJ](AJ.md) | J1–J3 | 2,193 | 5 | `52590a7a76052d98fb4f8ff242373c4e590b85c39228aa373823b787ea8d9c64` |
| [AK1](AK1.md) | K1–K3 | 2,376 | 15 | `7c96b0b640b324db92060db8f1b984aaad470b10e7973033257ef051266375a9` |
| [AK2](AK2.md) | K7–K9 | 3,388 | 12 | `a11c5354d0dfd906088de41b5ac47c83e9bd01a72d87d36ccf0a936cbd71098c` |

The union across these nine registers is 16,520 distinct edition blocks. AV2 also checked V21 p007–015. Unions keep G and M separate for inspection and paired for occurrences. Repeated inspections do not multiply events or witnesses. The 103 notes include matters of exposure, transcription and interpretation. They are neither 103 additional baseline errors nor a denominator for accuracy.

AV2-03 and AK1-01 identify explicit citation intervals that exceed VA28 and K2 credit. The omitted V29 blocks and V16 block 625 have separate evidence from the reviewers and principal. AK2-02 identifies 57 broad K8 scene ranges containing gaps. Retain only the inspected parts as K8 evidence. AR2-02 requires the explicit R6 initial list for phase attribution. AS2-11 distinguishes historical digest assertions from independent access to the old files. Remaining qualifications must travel with any reuse, including unresolved ones. Independent B searches continue. This tranche carries no acceptance judgment.

## 7–9. Occurrences, reconciliation and outputs

Use the MO27 directory for run records, findings, coverage, review, errata and working candidates. Reconcile by fictional occurrence, including paired witnesses, flashbacks and re-presentations. Follow section 8.1 dispositions separately from PRESERVE, STRENGTHEN, REVISE, DOWNGRADE, REJECT and OPEN. TF records presentation, NR and CD attribute accounts, SI and IT mark inference and interpretation, UA preserves alternatives, RC dates a later correction and VJ requires a stated standard. No unsupported claim receives a fact label.

D22–D25 target the four filenames in architecture IV under 04 Specialist Synthesis after review. Drafts stay under MO27 until eligible. D24 must substantially resolve selection before D25 compilation. Route new conclusions to an upstream correction first. No reciprocal links on drafts. Frozen successors need the section 9.5 owner transaction, with a separate approved routing solution for byte locks. The qualification assessment belongs with the run until a standing home is adopted.

## 10–11. Tests and comparison

Seal definitions, withheld outcomes and independent grading grounds before model revision. Retain only the digest here until draft freeze. Run E and G on every changed subject, A or B and individuation on a stratified sample spanning focalizers, professional and domestic roles, early and late states. Include ordinary, exceptional, false-knowledge and supplementary traps, D for extended interaction and F for central monographs. Compare with matched unaided answers and available monograph-only controls. There is no old D25 arm. Blind by neutral labels and equal response bounds. Record outcome, latent and reviser exposure separately, confidence, D0–D3, calibration, abstentions and exclusions. No prospective credit from retrospective material. Keep failed tests and label exposed reruns.

PD received the test assignment, method extracts, source-handling contract, baseline identity, subject names, state targets and Japanese retrieval route. No analytical artifact was assigned. On 27 December 2026 at 04:05 UTC the detached designer returned only the private filename and SHA-256. The integrator independently matched the exact bytes using SHA-256 without viewing the content. The sealed digest is `1f6d51a19533993eb97d1bc22e84f6b84e22f16e55fd212c2b82c0ad5b7979c3`. Candidate revisions had not begun. This is a seal on test definitions, with author and respondent outcome exposure still to be assessed separately. Keep the packet outside all reviser inputs through draft freeze.

Additional independent seals on 27 December 2026 UTC followed the same byte-only check. These assignments gave subject and sampling criteria to separate designers. The principal has seen neither questions nor keys. They remain excluded from all draft inputs.

| Designer | Assignment | SHA-256 |
|---|---|---|
| PDH | Later numbered encounters with a separate V01–V13 input condition | `cc5cd76cdc6e17b56bbb112fcbb20e4584952a76fc5d389324aff85ad45211e3` |
| PD2 | Further portrait and comparative checks | `07567774b134aea4221e40336e7c4e9173b44ac0e6cd15d86675532dffb2dd90` |
| PD3 | Supporting roles and represented selves | `01683e5eb00eb95dbcd835f0e5d8d77abd081c540d090c4a2af3a7b992a56374` |
| PD4 | Additional supporting cases | `b40eaa4df905ef59b03a059f140f54755e53d75c751a353f81a2073327975dfb` |

AX1 and AX2 have independent assignments to derive a limited comparison input for eight people directly from V01–V13. No later Japanese, analytical material or test content was assigned. This condition tests information limits. Its authors do not supply the main candidate revisions. Prior familiarity remains a separate risk.

PD5 sealed additional family, school and related cases separately. The principal verified `4b39b35539d2b9d6f9758ec489a9a7955bb9a2a4c44b1674e9ea4a45e26c2a64` without reading the content. The six seals exclude both prompts and scoring material through the full draft freeze.

The experimental inputs are fixed for later comparison. Each author received a deliberately limited source reader permitting only V01–V13. Both report prior familiarity, with no specific subsequent event deliberately recalled or used. Both read in publication sequence. No baseline interpretations, probe content or peer findings were assigned or reported seen. The principal read both records after return and already knows later sources. Do not treat the principal or the full reconstruction as unexposed. These records are neither qualifying monographs nor votes on the baseline. Count overlaps only once for source inspection. Keep any later assessment of their errors outside the inputs.

| Input | People | Local observations | Whole blocks | SHA-256 |
|---|---|---:|---:|---|
| [AX1](AX1.md) | Koyomi, Suruga, Shinobu, Mayoi | 32 | 2,699 | `33814edcab0c7c9175e42cf919627f32722ce306d04e5fc73a58625b05eceb07` |
| [AX2](AX2.md) | Hitagi, Tsubasa, Nadeko, Kaiki | 49 | 3,478 | `29c35739863717c24994d5703068011d81c5eba99613b58e1d5508213db7ff23` |

## 12–14. Acceptance and recovery

All fifteen criteria and additional owner conditions remain under review. No discovery or evaluation change is asserted. Resume from the latest verified commit, check governing inputs and target drift, preserve independent receipts and verify each publication head before the next push. Required checkpoints are configuration, frozen findings, reconciled drafts and acceptance. The PR records its own final head and audit to avoid a self-referential hash.

### Publication checkpoints

- Configuration ad9f6aa2a076bf343726424c950b8f78dc350dfe passed the author preflight and push identity check. [Repository integration audit](https://github.com/deep-blue-zero/anime-manga-ln-games-analysis/actions/runs/52049700359) passed 609 checks, none skipped.
- First independent records c0b1b3146bc887b75ad2fd40bc257f1c78fc4c43 passed the author preflight and push identity check. [Repository integration audit](https://github.com/deep-blue-zero/anime-manga-ln-games-analysis/actions/runs/52051855734) passed 609 checks, none skipped. The fetched publication head and main still matched the expected heads at this checkpoint.

- Numbered returns through V30 at b324c681f4f7e20da37a3a797937ec5e93442f6e passed author preflight and push identity checks. [Repository integration audit](https://github.com/deep-blue-zero/anime-manga-ln-games-analysis/actions/runs/52053960496) passed 609 checks, none skipped.

- Supplementary findings and T1 at dde63aca3be2a98525ba46b68718d49d7e2b6fb9 passed author preflight and push identity checks. [Repository integration audit](https://github.com/deep-blue-zero/anime-manga-ln-games-analysis/actions/runs/52056176489) passed 609 checks, none skipped.
- D04–D08 returns at 762fd01cedbb1ebf55a7872355abb1837cbb7fd7 passed author preflight and push identity checks. [Repository integration audit](https://github.com/deep-blue-zero/anime-manga-ln-games-analysis/actions/runs/52059401054) passed 609 checks, none skipped.

During the independent evidence tranche, the fetched main advanced to 2160b36249167ac409ef0c02c360358c1b399019. No drift in this series or its controls was found. Refresh main before the reconciliation tranche.

- D09–D11 at 5200dfca53fa48904a798669d64a77ad3689c333 passed author preflight and push identity checks. [Repository integration audit](https://github.com/deep-blue-zero/anime-manga-ln-games-analysis/actions/runs/52062540088) passed 609 checks, none skipped.
- D01–D03, D12–D20 and T2 at e0ad0dc1f6790ca50b5257b73ca4dcf203242c9b passed author preflight and push identity checks. [Repository integration audit](https://github.com/deep-blue-zero/anime-manga-ln-games-analysis/actions/runs/52066295289) passed 609 checks, none skipped.

At the checkpoint and continuous synthesis return, the remote publication head still matched the verified head. Fetched main a159592bc7c1ff1e21e91b83a96cc7cbd9dbd258 showed no intervening changes to this series, repository instructions, governance or validation tools.

- D21, continuous and checkpoint findings at e77fdd0f3d63d8b87ef8ac3dde12f8efefbba027 passed author preflight and push identity checks. [Repository integration audit](https://github.com/deep-blue-zero/anime-manga-ln-games-analysis/actions/runs/52069665555) passed 609 checks, none skipped.
- Longitudinal and provenance findings at adc46cc9f6eacbf1a7444cccdeccd95624407ff5 passed author preflight and push identity checks. [Repository integration audit](https://github.com/deep-blue-zero/anime-manga-ln-games-analysis/actions/runs/52072222935) passed 609 checks, none skipped.
- First supporting returns at c481260f52d70677ae25910ed0fdde3a8619975f passed author preflight and push identity checks. [Repository integration audit](https://github.com/deep-blue-zero/anime-manga-ln-games-analysis/actions/runs/52074891792) passed 609 checks, none skipped.

Through 08:33 UTC on 27 December the branch incorporated main through 163f918d26f853d283331d91b41045cc96ba868e. Changes were outside this series and its governing inputs. The baseline remains fixed. Local integration parent b53fe3a94cd1e507289b44a625db2e830fe6ddc0 carries no remote check claim.

- Complete independent proposal set at 03d48d45ae166f0734985ff5d3c29589326512a4 passed author preflight and push identity checks. [Repository integration audit](https://github.com/deep-blue-zero/anime-manga-ln-games-analysis/actions/runs/52082755513) passed 609 checks, none skipped.

Reconciliation at 08:52 UTC brought in unrelated series work through c0762cd3adc083a423da4f4e31eefec9d7bbb1d8. No shared governing or series inputs changed. Local parent c7378528a9e332708e6ef8d7d1bae40c3929a6c6 has no separate remote certification.

- Early comparison inputs at 85e4e300ebfbef88b3d341098ea5d2584cadffbf passed author preflight and push identity checks. [Repository integration audit](https://github.com/deep-blue-zero/anime-manga-ln-games-analysis/actions/runs/52085037425) passed 609 checks, none skipped.

At 09:32 UTC the publication branch incorporated main through 5d26c91d482469471faeaf3159d2b61d08d7df84. Intervening changes concerned unrelated series. No remote check is assigned to the local merge f9cbe56966960677ec613f529f8fb68f1bdcc2d4.

- Evidence register and wording review at ad087760a9eb857ca67c08b733c70bead5df6074 passed author preflight and push identity checks. [Repository integration audit](https://github.com/deep-blue-zero/anime-manga-ln-games-analysis/actions/runs/52090256613) passed 609 checks, none skipped.

At 09:57 UTC the branch incorporated main through a391583f6389e39f8408e322f90d0b32ba048198. The changes concerned discovery outputs for unrelated series. The local merge fb5e6d61d2e3181a3ab71ee0922d173c1a6285bf has no separate remote audit claim.

Each publication SHA is recorded after observation. The principal verifies byte identity of independent returns, publication scope and the integrated working tree. A repository check does not supply literary acceptance.
