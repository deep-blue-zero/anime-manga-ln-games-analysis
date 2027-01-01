---
title: "Agents of the Four Seasons — Current state and corpus map"
artifact_id: AFS_CURRENT_STATE_AND_CORPUS_MAP
artifact_type: current_state_and_corpus_map
series: agents-of-the-four-seasons
version: "3.2"
status: canonical
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
authority_generation: AFS-INITIAL
authority_scope: "Canonical routing, run state and corpus map"
source_boundary: "Eight verified Japanese Dengeki Bunko witnesses authorized in sequence from AFS-JP-SPR1-W01 through AFS-JP-TWILIGHT-W01; accepted through AFS-JP-TWILIGHT-W01"
canonical_home: series/agents-of-the-four-seasons/CURRENT_STATE_AND_CORPUS_MAP.md
created: 2026-11-15
last_updated: 2026-12-30
do_not_use_as_literary_evidence: true
recommended_reasoning_class: BOUNDED_STANDARD
project_initialization:
  status: canonical
  architecture_lifecycle: INITIAL
  governing_method: AFS_ANALYTICAL_METHOD.md
  method_status: canonical
  synthesis_architecture: AFS_SYNTHESIS_ARCHITECTURE.md
  architecture_status: canonical
  source_reconnaissance_complete: true
  required_day_one_infrastructure_initialized: true
  required_ledgers_initialized: true
  required_day_one_infrastructure:
    - AFS_SOURCE_REGISTER.md
    - AFS_OFFICE_AND_SEASON_LEDGER.md
    - AFS_BONDS_AND_DISCLOSURE_LEDGER.md
  sequential_analysis_lock: open
  next_permitted_operation: NONE_SEQUENTIAL_RUN_COMPLETE
sequential_execution:
  run_id: AFS-RUN-20261228-SPR1-TWILIGHT
  mode: continuous_sequential
  unit_type: book_part
  authorized_start: AFS-JP-SPR1-W01
  terminal_boundary: AFS-JP-TWILIGHT-W01
  committed_high_water_mark: AFS-JP-TWILIGHT-W01
  next_candidate_operation: NONE_SEQUENTIAL_RUN_COMPLETE
  confirmation_between_units: false
  run_state: completed
  evaluation_readiness: ACCEPTED
character_evaluation:
  state: HOLD
  reason: The blind rereading and comparative audit are complete. Character evaluation awaits acceptance and integration of the follow-up corrections and reconciliation of the affected discovery records on main, followed by the owner’s recorded decision on this hold in the corpus map.
  release_when: Independent audit, material corrections, final analytical products and dependent character evidence are accepted and integrated into main.
source_admission: ACCEPTED_THROUGH_AFS-JP-TWILIGHT-W01
run_authorization: OWNER_AUTHORIZED_20261228
execution_profile:
  product_surface: "Claude Code CLI with native subagents"
  tool_runtime_location: "owner-controlled workstation"
  observation_date: 2026-12-28
  capability_scope: "Japanese EPUB prose with ruby, and same-edition still images"
  inspection_lanes: [TEXT, STILL_IMAGE]
  filesystem_read: VERIFIED
  image_inspection: VERIFIED
  git_write: VERIFIED
  role_configuration_status: ADOPTED
---

# Agents of the Four Seasons — Current state and corpus map

Canonical root and continuing branch: `series/agents-of-the-four-seasons`. **春夏秋冬代行者** is the Japanese light-novel cycle by 暁佳奈. Available metadata covers the two parts of Spring, Summer and Autumn and the separately titled Archer of Dawn and Archer of Twilight. The Japanese novel editions govern this project independently of translations and adaptations.

**SEQUENTIAL_ANALYSIS_LOCK = OPEN.** The owner-authorized continuous run has reached its terminal boundary, **AFS-JP-TWILIGHT-W01**: all eight books are read and accepted, the sequential run is **completed**, and no further reading is authorized. The closeout that the same authorization covers is **complete**: every document that it was to produce exists and is linked under [Closeout](#closeout), and every analytical document among them was accepted after review by somebody who had not written it. A second crew independently completed all eight books, froze its evidence, compared the first release path by path and authored the adjudicated corpus. Its [receiver report](audits/AFS_INDEPENDENT_AUDIT_AND_FINAL_HANDOFF.md) gives the scope and limits of both readings. The front matter holds the exact start, terminal boundary and high-water mark.

The question that motivates this architecture is how a role that carries a season is exercised by a particular person and sustained by other people and institutions. The eight slots are named by book and part. Publisher release, story time, a focalizer's information, and approved admission each require their own mapping; neither directory order nor a familiar seasonal cycle determines them.

| Current document | Responsibility |
| --- | --- |
| [Governing method](AFS_ANALYTICAL_METHOD.md) | Source-facing inspection and evidence judgment |
| [Synthesis architecture](AFS_SYNTHESIS_ARCHITECTURE.md) | Cumulative retrieval, specialist and character work, and acceptance |
| [Source register](AFS_SOURCE_REGISTER.md) | Attributed metadata, verified witnesses, admission sequence, locators and exclusions |
| [Office and season ledger](AFS_OFFICE_AND_SEASON_LEDGER.md) | Separate claimed offices, powers, rites and institutional responses from the observed local and cumulative effects by person, place and clock. |
| [Bonds and disclosure ledger](AFS_BONDS_AND_DISCLOSURE_LEDGER.md) | Track directed protective bonds, person-level state, personal cost and discretion, separated disclosure histories, material claims and character qualification. |
| [Reconstruction specification](AFS_RECONSTRUCTION_SPECIFICATION.md) | How operational models of persons are built, tested and bounded |

## Closeout

| Document | State |
| --- | --- |
| [First-pass readiness audit](audits/AFS_CLOSEOUT_READINESS_AUDIT.md) | Completion of the run, third review of the architecture, audit of claims and evidence, errata to earlier documents |
| [Character qualification register](characters/AFS_CHARACTER_QUALIFICATION_REGISTER.md) | Which persons receive a portrait and a model, and why others do not |
| [Study of offices, cosmology and institutions](studies/AFS_OFFICES_COSMOLOGY_AND_INSTITUTIONS_STUDY.md) | What the offices do, by what rules and causes, and who in fact decides |
| [Study of protective and directed bonds](studies/AFS_PROTECTIVE_AND_DIRECTED_BONDS_STUDY.md) | Who protects whom, by what right, at what cost, and what the protected may refuse |
| [Study of chronology, disclosure and focalization](studies/AFS_CHRONOLOGY_DISCLOSURE_AND_FOCALIZATION_STUDY.md) | Story time, order of telling, who knows what and when, and the crosswalk from release to admission |
| [62 character monographs](characters/AFS_CHARACTER_QUALIFICATION_REGISTER.md#documents) | One self-contained portrait for each person who qualifies; the register links them all |
| [First-pass portrait acceptance](audits/AFS_PORTRAIT_ACCEPTANCE_RECORD.md) and [18 additional portraits](audits/AFS_ADDITIONAL_PORTRAIT_ACCEPTANCE.md) | Individual self-containment and fidelity results for all 62 portraits, with the scope and limits of each review |
| [27 reconstruction models](characters/AFS_CHARACTER_QUALIFICATION_REGISTER.md#documents) | For each person with enough attested conduct, rules of conduct with their occasions, exceptions and limits; the register links them all. They are ordered records, and no advantage in prediction has been shown |
| [First-pass model validation](audits/AFS_RECONSTRUCTION_VALIDATION.md) | The original tests and the seven unsuccessful model proposals at that time. A different, later construction qualified Evan Bell |
| [Convergence record](audits/AFS_CONVERGENCE_RECORD.md) | Contradictions between studies, monographs and models, how each was settled in the Japanese text, and what remains open |
| [Register of unresolved findings](audits/AFS_UNRESOLVED_FINDING_REGISTER.md) | The open questions of all eight readings with what later books say about them and what would decide them |
| [Integrated series synthesis](studies/AFS_INTEGRATED_SERIES_SYNTHESIS.md) | What the eight books, taken together, show and argue about people whose existence is a public service, with the rival overall readings and the limits of each |
| [Evidence manifest](audits/AFS_EVIDENCE_MANIFEST.md) | Digests of the eight source files and of every document at the frozen commit |
| [First-pass closeout report](audits/AFS_FIRST_PASS_CLOSEOUT_REPORT.md) | What was commissioned, what exists, how it was accepted, on what it depends, and what was not done |
| [Original handoff](audits/AFS_SECOND_CREW_HANDOFF.md) | Producer’s exact transfer. The separate final handoff records the receiver’s decision |
| [Neutral baseline](audits/AFS_BLIND_CREW_BASELINE.md) | Historical, spoiler-free reference to the foundation used for the independent reading |
| [Final handoff and release manifest](audits/AFS_INDEPENDENT_AUDIT_AND_FINAL_HANDOFF.md) | Publication scope, independent reading, freeze, verification, corrections and unresolved issues |
| [Artifact crosswalk](audits/AFS_CROSS_CREW_ARTIFACT_CROSSWALK.md) and [claim crosswalk](audits/AFS_CROSS_CREW_CLAIM_CROSSWALK.md) | All 116 original paths, their immutable blobs, and the 23 cumulative claims compared to primary evidence |
| [Correction overlay and findings](audits/AFS_CROSS_CREW_FINDINGS.md) | Dated errata and revision history, applicable also to the eight historical readings and sixteen checkpoint documents |
| [Individual qualification](characters/AFS_PERSON_QUALIFICATION_CONCORDANCE.md) and [current model review](audits/AFS_CROSS_CREW_MODEL_REVIEW.md) | 282 keys, the reasons for each disposition, all 219 original rule units and the new bounded model |

## Accepted units

| Unit | Reading | Checkpoints |
| --- | --- | --- |
| AFS-JP-SPR1-W01, 春の舞 上 | [Dance of Spring, Part 1](readings/AFS_SPR1_DEEP_READING.md), with an [erratum](audits/AFS_CLOSEOUT_READINESS_AUDIT.md#errata-to-the-accepted-readings-and-checkpoints) | [Entering state](checkpoints/AFS_SPR1_ENTERING_STATE.md), [checkpoint](checkpoints/AFS_SPR1_CHECKPOINT.md), with an [erratum on AFS-SPR1-T06](audits/AFS_CLOSEOUT_READINESS_AUDIT.md#errata-to-the-accepted-readings-and-checkpoints) |
| AFS-JP-SPR2-W01, 春の舞 下 | [Dance of Spring, Part 2](readings/AFS_SPR2_DEEP_READING.md), with an [erratum](audits/AFS_CLOSEOUT_READINESS_AUDIT.md#errata-to-the-accepted-readings-and-checkpoints) | [Entering state](checkpoints/AFS_SPR2_ENTERING_STATE.md), [checkpoint](checkpoints/AFS_SPR2_CHECKPOINT.md), with an [erratum on AFS-SPR2-T15](checkpoints/AFS_SUM1_CHECKPOINT.md#exit-state-for-the-next-unit) |
| AFS-JP-SUM1-W01, 夏の舞 上 | [Dance of Summer, Part 1](readings/AFS_SUM1_DEEP_READING.md), with an [erratum](audits/AFS_CLOSEOUT_READINESS_AUDIT.md#errata-to-the-accepted-readings-and-checkpoints) | [Entering state](checkpoints/AFS_SUM1_ENTERING_STATE.md), [checkpoint](checkpoints/AFS_SUM1_CHECKPOINT.md), with [errata on seven forecasts](checkpoints/AFS_SUM2_CHECKPOINT.md#effect-on-the-earlier-books-record); [one score corrected later](checkpoints/AFS_AUT1_CHECKPOINT.md#effect-on-the-earlier-books-record) |
| AFS-JP-SUM2-W01, 夏の舞 下 | [Dance of Summer, Part 2](readings/AFS_SUM2_DEEP_READING.md), with an [erratum](audits/AFS_CLOSEOUT_READINESS_AUDIT.md#errata-to-the-accepted-readings-and-checkpoints) | [Entering state](checkpoints/AFS_SUM2_ENTERING_STATE.md), [checkpoint](checkpoints/AFS_SUM2_CHECKPOINT.md), with [two clarifications](checkpoints/AFS_DAWN_CHECKPOINT.md#effect-on-the-earlier-books-record) |
| AFS-JP-DAWN-W01, 暁の射手 | [Archer of Dawn](readings/AFS_DAWN_DEEP_READING.md), with an [erratum](audits/AFS_CLOSEOUT_READINESS_AUDIT.md#errata-to-the-accepted-readings-and-checkpoints) | [Entering state](checkpoints/AFS_DAWN_ENTERING_STATE.md), [checkpoint](checkpoints/AFS_DAWN_CHECKPOINT.md), with [one corrected score](checkpoints/AFS_AUT1_CHECKPOINT.md#effect-on-the-earlier-books-record) |
| AFS-JP-AUT1-W01, 秋の舞 上 | [Dance of Autumn, Part 1](readings/AFS_AUT1_DEEP_READING.md), with an [erratum](audits/AFS_CLOSEOUT_READINESS_AUDIT.md#errata-to-the-accepted-readings-and-checkpoints) | [Entering state](checkpoints/AFS_AUT1_ENTERING_STATE.md), [checkpoint](checkpoints/AFS_AUT1_CHECKPOINT.md), with [errata and three clarifications](checkpoints/AFS_AUT2_CHECKPOINT.md#effect-on-the-earlier-books-record) |
| AFS-JP-AUT2-W01, 秋の舞 下 | [Dance of Autumn, Part 2](readings/AFS_AUT2_DEEP_READING.md), with [errata](audits/AFS_CLOSEOUT_READINESS_AUDIT.md#errata-to-the-accepted-readings-and-checkpoints) | [Entering state](checkpoints/AFS_AUT2_ENTERING_STATE.md), [checkpoint](checkpoints/AFS_AUT2_CHECKPOINT.md), with [errata and clarifications](checkpoints/AFS_TWILIGHT_CHECKPOINT.md#effect-on-the-earlier-books-record) |
| AFS-JP-TWILIGHT-W01, 黄昏の射手 | [Archer of Twilight](readings/AFS_TWILIGHT_DEEP_READING.md), with an [erratum](audits/AFS_CLOSEOUT_READINESS_AUDIT.md#errata-to-the-accepted-readings-and-checkpoints) | [Entering state](checkpoints/AFS_TWILIGHT_ENTERING_STATE.md), [checkpoint](checkpoints/AFS_TWILIGHT_CHECKPOINT.md), with an [erratum on AFS-TWILIGHT-F42](audits/AFS_CLOSEOUT_READINESS_AUDIT.md#errata-to-the-accepted-readings-and-checkpoints) |

The two ledgers carry the cumulative state through the eighth admission. When citing any original reading or checkpoint, apply the [later cross-crew corrections](audits/AFS_CROSS_CREW_FINDINGS.md#protected-readings-and-forecasts) alongside the unit-specific errata above. The blind reading, its original predictions and the first-pass candidate are preserved at the revisions in the [receiver report](audits/AFS_INDEPENDENT_AUDIT_AND_FINAL_HANDOFF.md).

## Run authorization

On 2026-12-28 the owner authorized one bounded `continuous_sequential` run over the eight main-series Japanese books, with no confirmation between ordinary units. The sequence is SPR1, SPR2, SUM1, SUM2, DAWN, AUT1, AUT2, TWILIGHT, as recorded in the [source register](AFS_SOURCE_REGISTER.md#run-activation-verification). The authorization also covers the first closeout: specialist and integrated syntheses, a character qualification register, monographs for qualified characters, and evidence-bounded reconstruction models. It covers no other book, bonus story, preview, translation or adaptation, and no merge to `main` by the authoring session. The subsequent authorization covered a blind rereading, audit and final authorship. The independent crew froze the eighth close before receiving the exact first-crew handoff.

The run stops early only for a missing or unverifiable witness, a source-boundary or authority conflict, loss of the required independent contexts, an unresolved concurrent change, a failed publication control, or an owner instruction. Completed units are preserved in each case.

**Gate review.** An independent context that did not write the framework tested it against the [initiation policy](../../governance/source-policies/MANGA_ANIME_PROJECT_INITIATION_AND_ARCHITECTURE_POLICY.md) before the lock opened. It judged the design sound and withheld approval until four gaps were closed: a home for person-level state, the order of the eight books, record paths and identifiers, and this start-gate record. All four are now closed. That context also confirmed readable Japanese text, ruby and a still image from the first witness. The principal separately confirmed both lanes on a notice page and the title page.

**First-crew roles for each unit** (the front-matter execution profile describes the first crew), under [topology §4.1](../../governance/source-policies/MANGA_ANIME_EXECUTION_TOPOLOGY_AND_CAPABILITY_ROUTING_POLICY.md#multi-agent-source-reading), each in its own context:

| Role | Responsibility |
| --- | --- |
| Principal and integrator | Reads the whole unit in both lanes, writes the reading, reconciles findings and alone edits shared records |
| Specialist A | Offices, enacted rules, rites, institutions, resources, causality and seasonal effects |
| Specialist B | Japanese narration, focalization, terminology, address, disclosure order and knowledge |
| Specialist C | Individual agency, directed bonds, ordinary life, speech, values and change |
| Critical reviewer | Inspects decisive and self-selected source evidence, then tests the candidate reading |

Each participant's actual exposure and coverage is recorded in the unit checkpoint. Model and effort settings are recorded only where observed.

The completed run has no next authorized sequential unit. The second crew’s independent high-water mark is also AFS-JP-TWILIGHT-W01. Current analytical retrieval starts with this entrypoint, the governing pair and the live source and claim records. The [local routing descriptor](.repository/series-registry.json) supplies catalog inputs; repository housekeeping owns the generated catalogs.
