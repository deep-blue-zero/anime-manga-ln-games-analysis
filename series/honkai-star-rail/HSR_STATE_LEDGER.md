---
title: "Honkai: Star Rail — Temporal, branch and relationship states"
artifact_id: HSR_STATE_LEDGER
artifact_type: game_longitudinal_state_ledger
series: honkai-star-rail
version: "1.1"
generation: INITIAL_BOOTSTRAP
status: canonical
scope: "Temporal, branch and relationship states"
authority_scope: source_bounded_initial_design_only
source_boundary: "Historical target-projection metadata, plus an unverified report of a later 4.7.0 extraction; native source lock unbound; no narrative or AV inspection and no admitted units"
canonical_home: series/honkai-star-rail/HSR_STATE_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Honkai: Star Rail — state ledger

This required cumulative home preserves independently changing states. No narrative has been read; all analytical rows are absent by design. A schema or package count is not evidence of a state.

**Row unit:** one event-grounded transition or diagnostic stability case for a named actor, directional relationship, knowledge proposition, group or institution, world rule, world situation, branch or narrative frame. Required fields: `HSR-Snnn`; row kind; analytical identity/crosswalk; subject and directional target; prior state; observed action/report; inferred interpretation and rival; new state; native locators and full reading heading; source lock/build/language; originating reading or study and its horizon; release and disclosure frontier, given as `disclosed_at`; depicted time/uncertainty; continuity/era; route and choice; variant/form; unlock condition; frame and role; validity period; counterevidence; successor and uncertainty limits.

`disclosed_at` names the block in which a player following the ordinary route can first know the content of the row. Where a mission, an archive unlock or the first appearance of a form decides when it can be known, write that condition beside the block, or `UNKNOWN`. A correction or a later explanation is a new row whose `disclosed_at` is the latest block it rests on. Rows a reader may see, here and in the claims register and crosswalk, never hold later knowledge: no description of what was seen by accident, no note added to an earlier row, no identity the story still hides and no character claim ID. Rows are appended as they are posted. A launch packet is built by selecting rows from this ledger, the crosswalk and the claims register, never by taking any of them up to a point: story rows whose `disclosed_at` is a block the reader has finished. Rows from a character study and rows with `disclosed_at: UNKNOWN` are left out. The copy in a packet leaves out `successor`, `last_retested` and pending source impact.

Character rows separate habit, immediate stress, disguise/performance, developmental change and self-description. Ordinary-life opportunities and failed predictions remain retrievable. Knowledge rows add knower/proposition/acquisition route and `KNOWS/BELIEVES/SUSPECTS/MISUNDERSTANDS/UNKNOWN`, distinguished from player/reader knowledge. Relationship rows keep A→B and B→A independent; mentions, co-presence or scene sharing never stand in for a relationship conclusion. Group rows track membership, roles, incentives and constraints only when source-established.

Institution rows (row kind `INSTITUTION`) extend group rows for any body that holds or claims authority. They add: aliases; authority claimed and its basis; leadership; internal divisions; resources; coercive capacity; legitimacy and who disputes it; public narrative and who speaks it; directed relations with other bodies; and evidence type (`SHOWN`, `REPORTED_BY_A_CHARACTER` or `OFFICIAL_STATEMENT`).

World-rule rows (row kind `WORLD_RULE`) add: the rule as shown or stated; who states it and with what interest; demonstrated instances; exceptions; cost; and conflict with other rows. A rule stated in an archive entry or readable is a stated rule; it becomes a shown one only when a scene demonstrates it.

Branch rows add common entering state, choice group and all options, shared outcome, option-specific outcome, independent versus duplicated evidence, invariant scope and biography safety (`YES/CONDITIONAL/INVARIANTS_ONLY/NO`). Do not union exclusive routes. Frame rows add enclosing frame, depicted-role identity, controlled figure, canonical correspondence and confidence; embedded events remain inside that frame.

**Update trigger:** a complete admitted block, or an accepted character or relationship study, changes or constrains one of these dimensions. Append transitions, keep older states and source horizons; update a current pointer only after history is recorded. If no material change is supported, the unit transaction records the reviewed scope, not a fabricated state row. Absence claims require an inspected opportunity set; missing extraction is not behaviorally negative evidence.

**End-of-block contract:** world/situation, institution, world rule, character, directional relationships, knowledge, group, open/advanced/closed threads, branch/frame scope, revisions and gaps each receive an explicit disposition. Link exact Claims and coverage transactions. A finished prose reading with unfinished state integration is incomplete.

Current state/branch/frame rows: **none**. `story_current` and `character_current` are `EMPTY` (together, the older `ANALYSIS_CURRENT`). No chronology or character-state ordering inferred from source coordinates.

**History.** 2026-12-31, version 1.1: added institution and world-rule fields, `disclosed_at` and the originating artifact; the row-ID form is unchanged and no row existed to migrate. No earlier rule was narrowed: the row kind "group/world constraint" is now written as group or institution, world rule and world situation.
