---
series: GENSHIN
artifact_type: corpus_map
scope: GENSHIN_SERIES_WITH_FURINA_MONOGRAPH_V1
generation: SERIES_INITIAL
status: canonical
source_boundary: "Series: no source accepted or admitted. Furina V1: Genshin Impact 7.0.0 Tier-A normalized corpus; Furina V1 layered source lock"
last_updated: 2026-12-31
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
contained_generation:
  scope: FURINA_MONOGRAPH_V1
  generation: V1
  source_boundary: Genshin Impact 7.0.0 Tier-A normalized corpus; Furina V1 layered source lock
  authority: active_provisional
project_initialization:
  status: canonical
  architecture_lifecycle: INITIAL
  governing_method: 00 Frameworks and Methods/GENSHIN_SERIES_ANALYTICAL_METHOD.md
  method_status: canonical
  synthesis_architecture: 00 Frameworks and Methods/GENSHIN_SERIES_SYNTHESIS_ARCHITECTURE.md
  architecture_status: canonical
  source_reconnaissance_complete: true
  required_day_one_infrastructure_initialized: true
  required_day_one_infrastructure:
    - 01 Source Lock and Inventory/GENSHIN_SERIES_SOURCE_AND_INTAKE.md
    - 03 Longitudinal Ledgers/GENSHIN_SERIES_LEDGER.md
    - 00 Frameworks and Methods/GENSHIN_SERIES_CHARACTER_AND_RECONSTRUCTION_CONTRACT.md
  sequential_analysis_lock: closed
  next_permitted_operation: NONE_AWAITING_RUN_AUTHORIZATION
---

# Genshin Impact: current state and corpus map

This root holds two independent things, and this page keeps them apart.

- **Part 1, the series missions.** A project about the whole game, with a story mission and a character mission. It has rules and empty records, and has read nothing yet.
- **Part 2, Furina V1.** A finished corpus about one person, current at game version 7.0.0. It stands on its own.

This page and V1's file names reveal how parts of the story end. Anyone who will read a story block works from a packet and does not open them ([architecture, Section 5](00%20Frameworks%20and%20Methods/GENSHIN_SERIES_SYNTHESIS_ARCHITECTURE.md#5-who-reads-who-reviews-who-may-know)).

## Where to start

| Question | Go to |
|---|---|
| Who is Furina, according to the completed analysis? | [Part 2](#part-2-furina-v1) and its reading routes |
| How would work on Furina continue? | The [revision policy](#revision-policy-for-furina-v1) in Part 2. Later releases start a new generation under Part 1 |
| What is the state of the series project, and what may be done next? | [Part 1](#part-1-the-series-missions) |
| How would a story block or a character study be read? | [Series method](00%20Frameworks%20and%20Methods/GENSHIN_SERIES_ANALYTICAL_METHOD.md), then the [contract](00%20Frameworks%20and%20Methods/GENSHIN_SERIES_CHARACTER_AND_RECONSTRUCTION_CONTRACT.md) for character work |
| Where does a result go, and who decides that it is finished? | [Series architecture](00%20Frameworks%20and%20Methods/GENSHIN_SERIES_SYNTHESIS_ARCHITECTURE.md), which also lists the files, and the [series ledger](03%20Longitudinal%20Ledgers/GENSHIN_SERIES_LEDGER.md), which has no rows |
| Which extraction of the game may be used? | [Series source register](01%20Source%20Lock%20and%20Inventory/GENSHIN_SERIES_SOURCE_AND_INTAKE.md) |

## Scope and authority

| Work | Governing method and architecture | Current authority |
|---|---|---|
| Furina V1, including updates that use only its own 7.0.0 snapshot | [Furina method](00%20Frameworks%20and%20Methods/GENSHIN_FURINA_ANALYTICAL_METHOD.md) and [Furina architecture](00%20Frameworks%20and%20Methods/GENSHIN_FURINA_SYNTHESIS_ARCHITECTURE.md), for Furina V1 only | The Furina monograph and the hierarchy in Part 2, at 7.0.0 |
| Everything else, and every new generation, including later work on Furina that is not an update of V1 | [Series method](00%20Frameworks%20and%20Methods/GENSHIN_SERIES_ANALYTICAL_METHOD.md) and [series architecture](00%20Frameworks%20and%20Methods/GENSHIN_SERIES_SYNTHESIS_ARCHITECTURE.md) | No findings exist |

Neither pair replaces the other, and nothing in this root is superseded. What V1 says about anyone else is part of its account of Furina. It is not a portrait of that person, and a study of them does not start from it.

# Part 1. The series missions

## Series state

**SEQUENTIAL_ANALYSIS_LOCK = CLOSED.** The next permitted operation is `NONE_AWAITING_RUN_AUTHORIZATION`. No run has been authorized, no source has been accepted or admitted, and no story unit has been read at series level. Only the owner opens the lock, in the way described in the [architecture](00%20Frameworks%20and%20Methods/GENSHIN_SERIES_SYNTHESIS_ARCHITECTURE.md#9-authorizing-work).

The source reconnaissance covered Furina V1's source lock and evidence indexes, the kinds of material the game uses, and a statement by the source agent about a later extraction. It examined no native data, dialogue, recording or gameplay.

The two missions are equal in standing, and neither waits for the other to cover the whole game.

### Current state by scope

Each field has its own condition for advancing, and none advances another. A result stays valid at its own version. It becomes stale only when evidence it uses at that version proves wrong. A change in a later version is a new question, not a fault in the result.

| Scope | `source_current` | `story_current` | `character_current` | `reconstruction_current` | `validation` | `modality` | Pending |
|---|---|---|---|---|---|---|---|
| Series, whole game | `EMPTY`. A 7.2.0 extraction is `REPORTED`, which does not move this field | `EMPTY` | `EMPTY` | `EMPTY` | `NONE` | None inspected | Source tasks below |
| Furina, `genshin-impact:furina@game` | 7.0.0, by Furina V1's own lock. Valid at 7.0.0, not stale | `EMPTY` | Furina V1 monograph at 7.0.0, active-provisional | Part of the monograph, at the same boundary; no separate model | `NONE`, no test of any class | Text only; performance `NOT_READY` | `GEN-1` |

**Furina V1 gives no story coverage.** Its readings `TR01` to `TR09` were built from scenes chosen because they concern Furina. They do not account for the rest of the quests they draw on, and those quests count as unread in Part 1. This is a limit of scope and not of quality: within the scenes it selected, V1 read forward and recorded what was known at each point. Anyone who has read Furina V1 already knows the outcome of that material and can later read it only retrospectively.

## What is missing, and who acts next

**The central problem is the tie between dialogue records and their text.** A large part of the later extraction is reported to lack a reliable one, and some ties depend on a mirror. No scope can be accepted until it passes the [register's tests](01%20Source%20Lock%20and%20Inventory/GENSHIN_SERIES_SOURCE_AND_INTAKE.md#6-tests-before-a-scope-can-be-accepted). They cover these ties, the branches of each scene, and evidence that each part was released to players.

1. **The owner names a source reviewer** who did not produce the extraction and will not read the scope. The name is recorded in the register.
2. **The source agent binds the later release** (`GEN-0`), and the source reviewer recomputes the hashes.
3. **The remaining source tasks** follow as listed in the [register](01%20Source%20Lock%20and%20Inventory/GENSHIN_SERIES_SOURCE_AND_INTAKE.md#7-open-gaps-and-source-tasks), beginning with `GEN-1`, which compares the later release with the positions that V1 cites. `GEN-6` prepares one act and `GEN-8` one person's scenes. Neither waits for the other. For `GEN-8` the owner first names the person and the horizon.
4. **The owner decides on a first scope** for either mission, once one is accepted, by an instruction that names it.

This list ranks work. It authorizes none of it, including preparation, and no first unit is named.

**Admission queue:** empty. It orders story blocks and ranges. A character study needs its own owner instruction.

# Part 2. Furina V1

Everything in Part 2 concerns Furina V1 only. Files named `GENSHIN_SERIES_*` belong to Part 1.

## Current state

The Furina V1 monograph corpus is **complete as an active-provisional analytical generation**.

It contains:

- source lock and method;
- corrected corpus/chronology crosswalk;
- nine sequential deep readings;
- nine longitudinal ledgers;
- dedicated profile, third-party, and relationship passes;
- five specialist syntheses;
- claim-revision and evidence infrastructure;
- a reader-facing character monograph;
- open-evidence and completion audits;
- manifest and checksums.

The monograph is the current reader-facing integrated authority for Furina at game version 7.0.0. It is not frozen definitive authority because Genshin main-story structure and cross-surface chronology remain partial and no Furina acoustic-performance corpus is currently approved.

## Canonical roots

### Former analytical root (Drive)

- **Series root:** `Genshin Impact`
- **Drive ID:** `16IIE1HwlXw36leQYqdK2Dbh53xeFgEgY`
- **Role:** former Drive home of this corpus, kept as provenance. The current home is `series/genshin-impact/` on `main`

### Normalized primary-source root

- **HoYoverse corpus root:** `1_CPeMe9iXCWyRZ1KCBlDTyS25KOfSBvU`
- **Furina package:** `GENSHIN/characters/furina/`
- **Raw reconstruction authority:** Tier-A snapshot `GENSHIN:26df1dfbdf05`
- **Text carrier used:** package build `GENSHIN_2026-08-23_fe06a14ba6`
- **Corrected structural authority:** controlled-scale build `GENSHIN_2026-08-23_3f0cd906c8`

The two builds use the same Tier-A source snapshot. The later controlled-scale build governs corrected path-qualified Talk scene identity and current StoryUnit/counterpart structure.

## Current authority hierarchy

This order applies inside Furina V1.

1. `GENSHIN_FURINA_CHARACTER_MONOGRAPH.md` — reader-facing integrated character authority.
2. Specialist syntheses — current topical formulations.
3. Longitudinal ledgers — state, revision, and evidence accumulation.
4. Sequential readings — prospective scene/tranche authority.
5. Locator index and evidence matrix — primary-evidence routing.
6. Source lock and normalized machine evidence — reconstruction boundary.

For exact wording, escalate to the normalized source via the locator index.

## Recommended reading routes

### Fast character understanding

1. `05 Character Monographs/GENSHIN_FURINA_CHARACTER_MONOGRAPH.md`
2. `06 Evidence and Indexes/GENSHIN_FURINA_OPEN_EVIDENCE_BOUNDARY.md`

### Performance and identity

1. `04 Specialist Synthesis/GENSHIN_FURINA_PERFORMANCE_IDENTITY_AND_SELF_AUTHORSHIP_SPECIALIST_SYNTHESIS.md`
2. `03 Longitudinal Ledgers/GENSHIN_FURINA_PUBLIC_PRIVATE_SELF_LEDGER.md`
3. TR05–TR09

### Duty, philosophy, and ethics

1. `04 Specialist Synthesis/GENSHIN_FURINA_DUTY_AGENCY_JUSTICE_AND_SECRECY_SPECIALIST_SYNTHESIS.md`
2. `03 Longitudinal Ledgers/GENSHIN_FURINA_AGENCY_DUTY_AND_CONSTRAINT_LEDGER.md`
3. `03 Longitudinal Ledgers/GENSHIN_FURINA_VALUES_AND_DECISION_RULES_LEDGER.md`
4. TR04–TR07

### Speech reconstruction

1. `04 Specialist Synthesis/GENSHIN_FURINA_SPEECH_REGISTER_AND_SOCIAL_ADAPTATION_SPECIALIST_SYNTHESIS.md`
2. `03 Longitudinal Ledgers/GENSHIN_FURINA_SPEECH_REGISTER_LEDGER.md`
3. source package `07_SPEECH_AND_AUDIO_LOCATOR_INDEX.md`

### Behavioral reconstruction

1. `04 Specialist Synthesis/GENSHIN_FURINA_BEHAVIORAL_RECONSTRUCTION_AND_LONGITUDINAL_CHANGE_SPECIALIST_SYNTHESIS.md`
2. `03 Longitudinal Ledgers/GENSHIN_FURINA_CHARACTER_STATE_LEDGER.md`
3. `03 Longitudinal Ledgers/GENSHIN_FURINA_SELF_EVALUATION_AND_REGULATION_LEDGER.md`
4. monograph Appendices A–D

### Relationships

1. `04 Specialist Synthesis/GENSHIN_FURINA_RELATIONSHIP_CONSOLIDATION.md`
2. `04 Specialist Synthesis/GENSHIN_FURINA_RELATIONAL_PSYCHOLOGY_AND_RECIPROCITY_SPECIALIST_SYNTHESIS.md`
3. `03 Longitudinal Ledgers/GENSHIN_FURINA_RELATIONSHIP_STATE_LEDGER.md`

### Interpretation change over time

1. `03 Longitudinal Ledgers/GENSHIN_FURINA_CLAIM_REVISION_LEDGER.md`
2. TR01–TR09
3. `06 Evidence and Indexes/GENSHIN_FURINA_CLAIM_EVIDENCE_MATRIX.md`

## Directory map

### 00 Frameworks and Methods

- `GENSHIN_FURINA_ANALYTICAL_METHOD.md`
- `GENSHIN_FURINA_SYNTHESIS_ARCHITECTURE.md`

### 01 Source Lock and Inventory

- `GENSHIN_FURINA_SOURCE_LOCK.md`
- `GENSHIN_FURINA_CORPUS_CHRONOLOGY_CROSSWALK.md`

### 02 Sequential Readings

- `GENSHIN_FURINA_TR01_FONTAINE_ARRIVAL_AND_PUBLIC_AUTHORITY_DEEP_READING.md`
- `GENSHIN_FURINA_TR02_LYNEY_TRIAL_DEEP_READING.md`
- `GENSHIN_FURINA_TR03_VACHER_NAVIA_CASE_DEEP_READING.md`
- `GENSHIN_FURINA_TR04_PROPHECY_ARLECCHINO_PRESSURE_DEEP_READING.md`
- `GENSHIN_FURINA_TR05_POISSON_AND_TRIAL_DEEP_READING.md`
- `GENSHIN_FURINA_TR06_FIVE_CENTURY_INTERIOR_HISTORY_DEEP_READING.md`
- `GENSHIN_FURINA_TR07_STORY_QUEST_RECLAMATION_DEEP_READING.md`
- `GENSHIN_FURINA_TR08_TABLETOP_ROLEPLAY_REINTEGRATION_DEEP_READING.md`
- `GENSHIN_FURINA_TR09_POST_ROLE_ARTISTIC_REPERTOIRE_DEEP_READING.md`

### 03 Longitudinal Ledgers

- `GENSHIN_FURINA_CHARACTER_STATE_LEDGER.md`
- `GENSHIN_FURINA_PUBLIC_PRIVATE_SELF_LEDGER.md`
- `GENSHIN_FURINA_SPEECH_REGISTER_LEDGER.md`
- `GENSHIN_FURINA_VALUES_AND_DECISION_RULES_LEDGER.md`
- `GENSHIN_FURINA_RELATIONSHIP_STATE_LEDGER.md`
- `GENSHIN_FURINA_AGENCY_DUTY_AND_CONSTRAINT_LEDGER.md`
- `GENSHIN_FURINA_SELF_EVALUATION_AND_REGULATION_LEDGER.md`
- `GENSHIN_FURINA_THIRD_PARTY_CHARACTERIZATION_LEDGER.md`
- `GENSHIN_FURINA_CLAIM_REVISION_LEDGER.md`

### 04 Specialist Synthesis

- `GENSHIN_FURINA_PROFILE_SELF_DESCRIPTION_PASS.md`
- `GENSHIN_FURINA_THIRD_PARTY_EVIDENCE_PASS.md`
- `GENSHIN_FURINA_RELATIONSHIP_CONSOLIDATION.md`
- `GENSHIN_FURINA_PERFORMANCE_IDENTITY_AND_SELF_AUTHORSHIP_SPECIALIST_SYNTHESIS.md`
- `GENSHIN_FURINA_DUTY_AGENCY_JUSTICE_AND_SECRECY_SPECIALIST_SYNTHESIS.md`
- `GENSHIN_FURINA_SPEECH_REGISTER_AND_SOCIAL_ADAPTATION_SPECIALIST_SYNTHESIS.md`
- `GENSHIN_FURINA_RELATIONAL_PSYCHOLOGY_AND_RECIPROCITY_SPECIALIST_SYNTHESIS.md`
- `GENSHIN_FURINA_BEHAVIORAL_RECONSTRUCTION_AND_LONGITUDINAL_CHANGE_SPECIALIST_SYNTHESIS.md`

### 05 Character Monographs

- `GENSHIN_FURINA_CHARACTER_MONOGRAPH.md`

### 06 Evidence and Indexes

- `GENSHIN_FURINA_LOCATOR_INDEX.md`
- `GENSHIN_FURINA_CLAIM_EVIDENCE_MATRIX.md`
- `GENSHIN_FURINA_OPEN_EVIDENCE_BOUNDARY.md`

### 08 Audits and Manifests

- `GENSHIN_FURINA_CONTINUOUS_PASS_COMPLETION_AUDIT.md`
- `GENSHIN_FURINA_CORPUS_MANIFEST.md`
- `GENSHIN_FURINA_CORPUS_MANIFEST.json`
- `SHA256SUMS.txt`

`SHA256SUMS.txt` describes the 37 listed files as first imported; a migration repair on the same day changed one line in each, so none of its entries matches the current files, and it is kept as an import record. The current files are anchored by Git and by the [migration crosswalk](../../crosswalk/drive-to-git.jsonl), whose hashes matched all 39 of them on 2026-12-31, before this page was amended. The hashes in both corpus manifests are out of date for the same reason.

## Current thesis

Furina is a socially intelligent, pride-sensitive, fear-aware, morally serious person whose five-century compulsory performance transformed adaptive theatricality into embodied identity. Her recovery is not mask removal. It is the recovery of jurisdiction over the skills, traits, relationships, and obligations formed inside captivity.

## Current open blockers

- partial main-story parent/index joins;
- incomplete cross-surface chronology;
- unresolved full-build TextMap/continuation findings;
- no approved Furina audio/performance corpus;
- incomplete pair-specific relationship chronology;
- no final endpoint for long-term post-crisis recovery.

## Revision policy for Furina V1

**V1's own policy, as written:**

This active corpus may be updated in place until explicitly frozen. New evidence must route through the source lock, affected tranches, ledgers, claim-revision state, specialist synthesis, and monograph. A new chat does not create a new root or generation.

**Narrower rule, added 2026-12-31. The owner has not yet confirmed it.** It is followed until the owner decides, because it keeps evidence from two releases apart and can be lifted later without loss. The decision is recorded here in the owner's words. If the owner declines, V1's own policy above applies again.

1. **Evidence.** Furina V1 uses evidence from snapshot `GENSHIN:26df1dfbdf05` and from nothing else. An update corrects an error, or adds something that was missed, in that snapshot. Evidence from any other release never enters V1's source lock, readings, ledgers, syntheses or monograph, even as an addendum. It is accepted and admitted under the series register, and work on Furina that uses it is a new generation under the series method, contract and paths. A later game version does not make V1 stale.
2. **Permission and review.** No update is authorized or pending. An update needs the owner's instruction and a reviewer who did not make the change. If it reads source again, it also needs an independent specialist. A general revision of the monograph needs the two reviews in the contract, Section 5.
3. **Errors that another release reveals.** A reconciliation row is opened in the series ledger, and the "Pending" cell of the Furina row in Part 1 names it. An authorized update may then mark the claim `OPEN` in V1's claim revision ledger, with a pointer to that row. The other release's text is not copied into V1.
4. **A new generation.** The trigger list in `06 Evidence and Indexes/GENSHIN_FURINA_OPEN_EVIDENCE_BOUNDARY.md` says when one is worth proposing. Its route diagram stays as V1's own record and does not decide where the results go.

**The repository check.** This describes a tool and holds whatever the owner decides. The check treats a changed `TR01` to `TR09`, or a changed profile self-description pass, as a new sequential reading. It refuses the change unless the series lock is OPEN and a run is active, and during an active run for something else it would let the change through. This began when the lock was added on 2026-12-31. These ten files are therefore not edited in place in any lock state. A correction is recorded in V1's claim revision ledger and carried into its other ledgers, syntheses and monograph, which the check does not refuse. Replacing one of the ten needs an owner instruction that names the file.

# History of this page

| Date | Change |
|---|---|
| 2026-12-31 | Page widened from Furina V1 to the whole series; Part 1, the authority table and the initialization block added with the lock CLOSED. A narrower revision rule added beside V1's own, awaiting the owner's confirmation |

# Design review

On 2026-12-31 a reviewer who had not written the files read the series design twice: the five `GENSHIN_SERIES_*` files, the routing descriptor and the changes to this page. The first reading found 1 critical, 8 major and 13 minor points, and the files were revised. The second, of the revised text, found the critical point resolved, with the narrower rule for Furina V1 still awaiting the owner, and 3 major and 10 minor points. These were then corrected. The coordinating agent checks that last round; no independent reader has read it. No game data was seen: the reviewer examined no extraction, and no game text beyond what Furina V1 quotes. The review accepts no source, confirms no finding about the game and does not open the lock.
