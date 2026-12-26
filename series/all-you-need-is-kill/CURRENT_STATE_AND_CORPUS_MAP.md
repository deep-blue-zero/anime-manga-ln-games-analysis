---
title: "All You Need Is Kill — current state"
series: all-you-need-is-kill
artifact_id: CURRENT_STATE_AND_CORPUS_MAP
artifact_type: current_state_and_corpus_map
generation: AYNIK-G1
version: "1.3"
status: canonical
authority_scope: "INITIAL shared setup for two independent novel readings and a quarantined independent manga stage; no accepted narrative findings"
source_boundary: "AYNIK-LN-JP-W01, LN-T01 through LN-T15. MG 01-02 mapped, MG-T01 through MG-T08, for independent noncurrent reading only."
canonical_home: series/all-you-need-is-kill/CURRENT_STATE_AND_CORPUS_MAP.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
project_initialization:
  status: canonical
  architecture_lifecycle: INITIAL
  governing_method: AYNIK_ANALYTICAL_METHOD.md
  method_status: canonical
  synthesis_architecture: AYNIK_SYNTHESIS_ARCHITECTURE.md
  architecture_status: canonical
  source_reconnaissance_complete: true
  required_day_one_infrastructure_initialized: true
  required_day_one_infrastructure:
    - AYNIK_SOURCE_INVENTORY.md
    - AYNIK_PERSON_RELATIONSHIP_LEDGER.md
    - AYNIK_LOOP_BATTLE_AND_WORLD_LEDGER.md
    - AYNIK_NARRATION_TEXT_AND_PAGE_FORM_LEDGER.md
    - AYNIK_CLAIM_REVISION_LEDGER.md
  sequential_analysis_lock: open
  next_permitted_operation: LN-T01
sequential_execution:
  mode: continuous_sequential
  unit_type: chapter_tranche
  authorized_start: LN-T01
  terminal_boundary: LN-T15
  committed_high_water_mark: NONE
  next_candidate_operation: LN-T01
  confirmation_between_units: false
  run_state: active
---

# All You Need Is Kill — current state

**SEQUENTIAL_ANALYSIS_LOCK = OPEN** for the Japanese novel and, separately and under quarantine, for the [independent manga stage](AYNIK_SYNTHESIS_ARCHITECTURE.md#independent-manga-stage). The owner authorized two independent continuous readings and their shared setup on 2026-12-21. The first unit awaiting canonical acceptance is **LN-T01**, chapter 1 section 1 with bounded front matter. The narrative ends at LN-T14. LN-T15 closes the [mapped apparatus](AYNIK_SOURCE_INVENTORY.md#tranches). No canonical unit has been accepted in either lane. The run-state fields above describe the novel lane only.

**Independent Astra reading · frozen 2026-12-22.** [AYNIK-LN-ASTRA63-HIGH](independent/AYNIK-LN-ASTRA63-HIGH/HANDOFF.md) covers W01 through LN-T15, including the apparatus. The 23 files retain `draft_noncurrent` status. Tag `AYNIK-LN-ASTRA63-HIGH-freeze` identifies the source commit `fad27152ce0e7835fc83dc13b77f05237819beb1` on `agent/aynik-ln-astra63`. Consult the [run manifest](independent/AYNIK-LN-ASTRA63-HIGH/RUN_MANIFEST.md) and [closing corrections](independent/AYNIK-LN-ASTRA63-HIGH/audits/AYNIK_LN_CLOSING_REVIEW.md#corrections-to-frozen-readings) together. Publication preserves the independent record without advancing the shared ledgers or authorizing comparison.

Canonical root `series/all-you-need-is-kill/`; identity All You Need Is Kill. The Japanese package title is itself the Latin-script "All You Need Is Kill"; no Japanese-script title is recorded. One work is supplied in two media in two primary-source folders. The novel lane holds one unnumbered light-novel volume, creator metadata 桜坂　洋, publisher metadata 株式会社 集英社; no illustrator, label or date is recorded in the import metadata. The manga lane holds two volumes of a manga adaptation with the same title, creator metadata 桜坂洋, 竹内良輔, 安倍吉俊 and 小畑健 joined in one string, publisher metadata 集英社. Creator roles are not recorded and are not assigned here.

AYNIK-G1 remains INITIAL. The setup operator, independent of the bootstrap producer, reviewed the method, architecture, source controls, producer review and all four schemas. They preserve separate presentation and placement, memory and depiction, stated and verified counts, practice and disposition, disclosure and change, and directed knowledge and relationship states. The review aligned the loop ledger with the claim ledger's exclusion of adaptation knowledge, moved live lock status out of the method and clarified [independent progress and closure](AYNIK_SYNTHESIS_ARCHITECTURE.md#independent-novel-stage). No premise, iteration, person, rule or ending has been established. Retain possible prior exposure as a risk at every frontier.

| Home | Responsibility |
|---|---|
| [Method](AYNIK_ANALYTICAL_METHOD.md) | Prospective light-novel reading with optional chapter-bounded tranches, death, reset and iterations, memory, foreknowledge and practised skill, divergence, battle, war and military institutions, narration and temporal stance, Latin script, loanwords and military terms, Japanese register, manga-lane reading |
| [Architecture](AYNIK_SYNTHESIS_ARCHITECTURE.md) | Sixteen duties, two lanes, iteration-placement and adaptation-correspondence gates, distinct gates, reconstruction §7 and ownership |
| [Source inventory](AYNIK_SOURCE_INVENTORY.md) | Three witness rows, edition, lane and exclusion controls, gaps |
| [People/relationships](AYNIK_PERSON_RELATIONSHIP_LEDGER.md) | Typed identity, iteration-tagged state, knowledge and memory, directed-edge, address, expression and qualification schemas; zero findings |
| [Loops, battles and world](AYNIK_LOOP_BATTLE_AND_WORLD_LEDGER.md) | Iteration, iteration-block, death-and-reset, memory-account, divergence, foreknowledge-and-practice, repetition-rule, battle, chronology and war/military-institution schemas; zero records |
| [Narration, text and page form](AYNIK_NARRATION_TEXT_AND_PAGE_FORM_LEDGER.md) | Focalization and temporal stance, script/ruby/gloss, typography, military terms, illustration, manga page-form, battle choreography, lettering and sensitive-framing schemas; zero observations |
| [Claims/revisions](AYNIK_CLAIM_REVISION_LEDGER.md) | History, disclosure, iteration-placement, adaptation-correspondence, question and prediction schemas; zero claims |
| [Producer review](AYNIK_BOOTSTRAP_REVIEW.md) | Transfer and receiving obligations |

The 2014 live-action film adaptation, any other adaptation that may exist, translations, other editions and fan reference sites are excluded. The film is widely known and has its own names, setting, characters and resolution, so it is the main contamination risk, followed by fan summaries of the premise, loop counts and English terminology; that risk is disclosed and tested at each unit and checkpoint. Manga-lane evidence never supplies, corrects or overrides novel-lane evidence. A narrator's summary or count of iterations is that narrator's presentation, and a character's recollection of an earlier iteration is that character's account, not an established event. No canonical readings, dossiers, models, syntheses or simulations exist; reconstruction is NOT_READY.

Use the same AYNIK-LN-MAP-1 receipt and setup revision for both campaigns. The setup operator checked the bound source, structural map, Japanese title page and one isolated image glyph. No narrative was read. Before releasing a tranche, verify the owner's bounded instruction, exact witness, entering freeze, participant capabilities, independence and spend controls. The shared lock alone cannot release evidence.

For `AYNIK-LN-ASTRA63-HIGH` and `AYNIK-LN-OPUS56-HIGH`, use the [standing configuration](AYNIK_SYNTHESIS_ARCHITECTURE.md#independent-loop-and-battle-reading) in separate sessions and worktrees. Each principal advances only the committed manifest, freezes and ledger projections in that campaign's own `independent/` namespace. Recover the next release from that manifest after checking the shared bounds. Keep all independent outputs noncurrent. Do not exchange findings or inspect the other campaign. Canonical acceptance awaits both freezes and separate owner authorization for reconciliation.

The owner authorized one manga-only independent reading, `AYNIK-MG-OPUS56-HIGH`, on 2026-12-21, ahead of the novel's canonical completion. It ran outside this repository before this setup recorded the lane, and is reported complete and frozen; it is not on `main` and nothing in it is accepted here. This setup records the [manga map](AYNIK_SOURCE_INVENTORY.md#manga-map-aynik-mg-map-1) and the [conditions of the stage](AYNIK_SYNTHESIS_ARCHITECTURE.md#independent-manga-stage). It does not admit that run after the fact. Its publication needs a separate owner-merged binding, and any further manga reading needs its own bounded owner instruction. The novel campaigns keep the setup revision they pinned: no novel rule, map or release changes here.

Resume through the method and architecture pair, source controls, the relevant ledgers and live governance. Future novel inspection requires verified Japanese TEXT with ruby and script forms preserved plus STILL_IMAGE for any illustrations and image-rendered text; the manga lane requires STILL_IMAGE plus Japanese TEXT. Only metadata access was used at bootstrap. Reasoning classes and execution ownership are in the architecture.
