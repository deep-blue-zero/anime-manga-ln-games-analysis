---
series: WUWA
artifact_type: analytical_method
scope: TITLE_WIDE
source_boundary: "Versioned Wuthering Waves game evidence; current bootstrap anchored to source 3.6.0"
generation: V0.3
status: canonical
release_state: mutable_active
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Wuthering Waves analytical method

## Purpose

This method governs literary, character, relational, institutional, audiovisual, and longitudinal analysis of *Wuthering Waves*. It is designed for a live-service game whose evidence is distributed across story flow, profile/archive material, messages, localization witnesses, voice performances, audiovisual staging, patch chronology, and technical identity systems.

It does not require every analytical operation to produce the same artifact set. It requires every claim to have a clear scope, source boundary, authority state, evidentiary route, and revision behavior.

The project has a story mission and a character mission. The story mission reads the game in order and asks what the work does. The character mission studies people across a stated horizon and builds bounded models from accepted analysis. This method governs both. The [longitudinal architecture](WUWA_LONGITUDINAL_STORY_ANALYSIS_ARCHITECTURE.md#two-missions-one-evidence-base) states how they share evidence, what each may claim and how a finding passes from one to the other. Work in one does not count as coverage in the other.

## Core commitments

### 1. Source before archetype

Public summaries, fandom labels, promotional shorthand, and genre expectations may nominate questions. They do not settle characterization. Start from the pinned source/evidence release and distinguish direct evidence from inference.

### 2. Identity must be adjudicated, not name-matched

A displayed name, technical speaker ID, role ID, alternate form, compound speaker, hidden generic ID, message ID, or runtime voice object is not automatically the same analytical person. Use the evidence bridge's identity crosswalk and exact occurrence decisions.

Global mapping of generic IDs is prohibited unless the source proves it. Ambiguous and compound occurrences remain typed as such.

### 3. State selection precedes personality prediction

A live-service character may differ materially across developmental periods, personas, alternate forms, operational contexts, memory states, public roles, or relationship states. Every reconstruction or prediction must select a state slice—or abstain.

Operational context is not automatically a developmental state. Temporary disguise, mission role, combat condition, or tactical secrecy should not be promoted into personality development without evidence.

### 4. Ordinary life is analytically material

Food, drink, rest, hobbies, leisure, crowds, solitude, practical skills, embarrassment, humor, aesthetic taste, routine, gifting, learning behavior, and low-stakes frustration are not decorative trivia. They often supply the strongest evidence for how a character behaves when crisis ethics are not controlling the scene.

These facts must still carry limits. A favorite food does not determine every restaurant choice; one childhood prank does not prove identical adult conduct; affinity-gated material does not define every relationship state.

### 5. Claims require counterevidence

Every major interpretive claim should record:

- supporting evidence;
- counterevidence or a falsifying condition;
- state and situation scope;
- relationship scope where relevant;
- confidence/epistemic status;
- alternative reading;
- extrapolation limit.

A contradiction is often the most useful modeling fact. Do not "solve" it by deleting one side.

### 6. Multilingual witnesses are distinct

`zh-Hans` is the current semantic anchor for the pinned normalized source. Japanese, Korean, and English are official localization and performance witnesses. Agreement across them can strengthen a semantic claim; divergence may reveal localization or performance choices.

No localization witness automatically replaces the semantic anchor. No dub automatically defines the universal character.

### 7. Machine measurement and human interpretation are complementary

Comprehensive machine analysis may process the complete usable voice corpus and discover distributions, contrasts, clusters, and outliers. It may not convert acoustic proxies into emotions or acting motives by itself.

Human review should interrogate machine findings, listen to selected exemplars and counterexamples, and record whether a proposed interpretation is preserved, strengthened, revised, downgraded, rejected, or left open.

### 8. Visual evidence must be directly reviewed

Dialogue and subtitles do not prove camera placement, gaze, blocking, animation, gesture, lighting, editing rhythm, or musical emphasis. Claiming those requires a bounded audiovisual witness and direct observation.

### 9. Live-service chronology is versioned

Distinguish:

- release chronology;
- diegetic chronology;
- epistemic chronology for the player;
- what the character knows at a given time;
- archive/profile unlock order;
- retellings, summaries, and retrospective framing.

A later patch may revise the current analytical model, but it does not erase the earlier source-bounded state.

### 10. Git and Drive have different responsibilities

Drive stores primary and deterministic derived evidence. Git stores analysis. Large evidence ledgers, raw flow states, normalized corpora, voice objects, and video do not migrate into Git merely because they are convenient.

Git artifacts should preserve exact evidence IDs, text keys, source locators, Drive routes, and source-generation identifiers sufficient to retrieve the underlying evidence.

## Analytical workflow

1. Resolve the WUWA current-state map and source boundary.
2. Choose a bounded analytical unit: a causal story block, character, relationship, institution, motif, performance question, or longitudinal claim. A story block is chosen from the structure of the story and must be closed under the [narrative protocol](WUWA_NARRATIVE_DEEP_READING_PROTOCOL.md#story-unit-the-causal-block). A character unit is the set of contexts for one person at a stated horizon; a pair uses one set for each person.
3. Route through the narrowest Drive evidence package capable of supporting the work. For a first sequential reading of a story block the order is reversed: read the complete accepted source of the block, and leave Git syntheses, claim ledgers and character bridges [closed](WUWA_NARRATIVE_DEEP_READING_PROTOCOL.md#withheld-material-and-exposure).
4. Audit identity and chronology before interpreting behavior.
5. Read the relevant source sequence in context, not as isolated quotations.
6. Separate source finding, machine measurement, human observation, inference, and speculation.
7. Draft claims with counterevidence and extrapolation limits.
8. Update the canonical topical home instead of creating a near-duplicate synthesis. A story block writes its results to the story ledger first.
9. Update required indexes, ledgers, current-state records, and revision controls in the same Git change, as listed for that kind of work in the [update transactions](WUWA_LONGITUDINAL_STORY_ANALYSIS_ARCHITECTURE.md#update-transactions). A story block leaves the five title ledgers and the packets to the next checkpoint.
10. Run a rival-reading check before accepting an interpretation, and a named class of [check or test](WUWA_CHARACTER_RECONSTRUCTION_PROTOCOL.md#phase-13--checking-and-testing) other than `integrity_check` before calling a reconstruction usable.

## Authority states

- `canonical`: current governing method or accepted analytical authority for its declared scope.
- `active_provisional`: current but still open to material revision.
- `superseded`: replaced by a named successor; retained for provenance.
- `historical_legacy`: historically meaningful but not current authority.

Source freeze and analytical authority are separate. A source generation can be frozen while analysis over it remains provisional. Current `active_provisional` authority also remains separate from modality completion: accepted comprehensive character packets are current within their declared text/audio scope while AV-dependent claims remain open. Use the complete authority quartet with veto=false. Neither a `PRE_AV` filename nor pending AV alone justifies `draft_noncurrent`; see the character reconstruction protocol for generation and completion rules.

## Revision vocabulary

Use the following transitions for material reinterpretation:

- `PRESERVE`
- `STRENGTHEN`
- `REVISE`
- `DOWNGRADE`
- `REJECT`
- `OPEN`

Git history records that wording changed. A claim-revision ledger records why the interpretation changed.

## Proportionality rule

Architecture follows recurring analytical need. Do not make every character imitate Cartethyia's artifact count. Split a responsibility into a standalone document only when it accumulates enough evidence, supports repeated retrieval, or benefits from independent revision.

## Revision history

- 2026-12-31: V0.3. Named the two missions. Defined the story unit by reference to the narrative protocol, reversed the reading order for a first story reading, and tied same-change updates to the kind of work.
