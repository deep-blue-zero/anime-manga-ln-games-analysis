---
title: "Silver Palace, analytical method"
artifact_id: SVP_ANALYTICAL_METHOD
artifact_type: project_game_analytical_method
series: silver-palace
version: "1.0"
generation: INITIAL_BOOTSTRAP
status: canonical
scope: "Governing analytical method"
authority_scope: source_bounded_initial_design_only
source_boundary: "Reported extraction figures only, with partial text; no source bound, accepted or admitted; no narrative, audio or runtime inspection"
canonical_home: series/silver-palace/SVP_ANALYTICAL_METHOD.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Silver Palace, analytical method

## 1. The problem this method solves

The available text of this game has holes, and many of them would not be visible to a reader. A scene can lose three lines and still read smoothly. An option without text can vanish, and with it a whole branch, so that a conversation with a choice looks like one without. A template slot can make several people look like one speaker, or one person look like nobody. A wrong join puts a fluent line in the wrong mouth.

The method therefore asks of every passage what is there, what is known to be missing, and what the missing part could change, before it interprets anything. It adapts the [generic game method](../../governance/analytical-methods/GENERIC_GAME_ANALYTICAL_METHOD.md), the [generic novel method](../../governance/analytical-methods/GENERIC_NOVEL_ANALYTICAL_METHOD.md) for prose and dialogue, and the [inspection-lane policy](../../governance/source-policies/MANGA_ANIME_MEDIUM_AND_INSPECTION_LANE_ROUTING_POLICY.md). It is paired with the [synthesis architecture](SVP_SYNTHESIS_ARCHITECTURE.md). No reading is authorized.

## 2. The unit of reading

Work happens on a **causal block** inside an accepted scope: the smallest connected set of scenes with a recoverable entering state, at least one causal turn and a recoverable exiting state. It includes every option, response and rejoin on the routes offered, and every step without dialogue, listed in place. It is chosen from the stored structure, never because it contains a certain person or happens to be complete. A block is offered only after it passes the [admission test](SVP_SOURCE_AND_INTAKE.md#admission-test). One too large to read whole is split at a stored boundary, and each part is tested again.

Which kinds of block this game has is not known, and none is assumed until SVP-1 names the source classes. This section then states the block form for each.

**If a load-bearing gap appears during a reading**, reading stops at that point. The part before the gap may be proposed as a smaller block with its own test. The unread part is not summarized or guessed.

## 3. Reading beside a gap

The limits in the [entrypoint](CURRENT_STATE_AND_CORPUS_MAP.md#what-may-not-be-concluded) apply. The reading mentions a gap where it occurs and not only in a list at the end.

| Situation | What may be written |
|---|---|
| Missing line judged peripheral | The events around it, with the gap marked. What an official localization says there may be reported, named as such. No claim about anchor wording, or about the tone or completeness of that exchange |
| Fluent line that seems out of character or out of place | First hypothesis: a wrong join. It is checked by an independent signal before it is interpreted. If it cannot be checked, it stays out of the argument |
| Silence after a question | Nothing about silence, until the stored records show that no line is missing there |
| Summary, recap or codex text | A later account of events. It never stands in for a missing scene |

A claim that depends on the text near a gap records its **gap exposure**: which gap, and what content in it would overturn the claim. If ordinary content could overturn it, the claim is a question.

**The missing-line test.** At admission the source reviewer weighs each gap against the block. Before acceptance the critical reviewer weighs it again, against the finished argument: suppose that the nearest missing line contradicts the main claim, and that a nearby speaker without a settled identity turns out to be someone else. If the argument falls in either case, it is narrowed or withheld.

## 4. Order, branches and time

Order of play is claimed only along stored links, derived links that have passed SVP-7, or recorded play for that path. Elsewhere it is `UNKNOWN`. The scenes are then separate pieces: each may be examined whole, but nothing may be said about what came first, what led to what, or how anyone changed between them.

What appears on one option happened only for a player who chose it. Branches are never joined into one history, and a line reused on several of them is one observation. A choice whose options are only partly available is not read as a choice at all.

Release, order of play, unlock conditions, story-world time, the player's knowledge and each person's knowledge are recorded separately. An unlock or trust level is a condition, not a time. `disclosed_at` names the earliest point *in accepted scopes* at which a player can know something, which may not be the earliest in the game.

## 5. Speakers

Every line has a status before it is interpreted ([identity crosswalk](SVP_IDENTITY_CROSSWALK.md)).

- **A slot is a role until each occurrence is resolved.** Resolving it in one scene resolves nothing in the next. If the filling rule allows several people, the line describes what that role says, whoever fills it.
- **A provisional label is not a status.** It is recorded as `AMBIGUOUS` when there are candidates and as `UNBOUND` when there are none.

Each reading reports the share of its lines spoken by a slot, an ambiguous or an unbound speaker. Those lines support no claim about a person. A decisive act by such a speaker means the block should not have been admitted. A speaker the game itself conceals, merges or leaves unnamed is a fact of the work and may be interpreted.

The project does not name a player character until an accepted source does. The rule for one is in the [character contract](SVP_CHARACTER_AND_RECONSTRUCTION_CONTRACT.md#the-player-character).

## 6. Writing a reading

The principal reads the whole block in the anchor language, all offered routes included, and reconstructs events before interpreting them. The result is **an essay with a record attached**.

Two sentences first say where the block begins and what the reader already knows. A **synopsis** in connected prose follows: what happens, to whom and through which choices, up to the exit. It names the points where something is missing and does not write across them. It follows [initiation policy section 5.3](../../governance/source-policies/MANGA_ANIME_PROJECT_INITIATION_AND_ARCHITECTURE_POLICY.md#53-sequential-reading-contract) and is written after forecasts are frozen.

One paragraph then states the **thesis**: what this block does and what that means. The rest argues it, and a scene is narrated once. These topics are covered where the block supplies them, and they are not headings to be filled: cause, and the state each route leaves behind; disclosure, viewpoint, choice and form; world rules and institutions; ethics and theme; conduct and directed change among the people present, with the occasion and no general trait; ordinary life. The strongest rival reading, the result of the missing-line test and one paragraph on what the block does not show are always required.

A reviewer who has read only the essay must be able to state its thesis, its best evidence and the strongest objection to it. Caution about gaps does not excuse thin analysis. Within a closed block, the reading argues as fully as the text allows.

The **attached record** holds the receipt (release, scope, block, closure, languages, channels, exposure), the table of gaps with weight, the share of lines by text and speaker status, the entering state, where "not known" is a proper entry, forecast results, rows posted, channel questions, evidence passed to the character mission, and the [transaction record](SVP_SYNTHESIS_ARCHITECTURE.md#transaction-record).

A reading cites this block, accepted readings of blocks that stand earlier in the story, and rows disclosed at or before its entry. It never cites withheld or later material. Its prose follows [section 15 of the handoff contract](../../governance/source-policies/MANGA_ANIME_ANALYTICAL_HANDOFF_AND_INTEGRATION_CONTRACT.md#15-analytical-language-quotations-register-and-referential-clarity), and the section 15.6 check is recorded.

<a id="optional-material"></a>

## 7. Optional material

Once the source classes are named and tested, each optional surface receives one disposition per release: `READ_IN_BLOCK`, `OWN_BLOCK`, `ROUTED_TO_CHARACTER_MISSION`, `SCREENED_NO_STORY_FUNCTION`, `DEFERRED` with a trigger, `UNRESOLVED_PLACEMENT`, `UNREACHABLE_OR_UNRELEASED` or `OUT_OF_LOCK`.

Opening text to screen it is a reading operation. It needs an accepted scope and the owner's instruction. Until then the disposition is `DEFERRED`, and only counts, keys and source class are used. A surface in which many lines have no text stays `DEFERRED` with the task that would open it, because the part that was not available was not screened. Statistics, rarity, skill text and tutorials are not story facts unless the story makes them so.

## 8. Languages, image and sound

Simplified Chinese is the proposed anchor. The proposal rests on the Chinese title and holds only if the release header confirms that title and that text. That it has text for more lines than the others is convenient and is not a reason.

- A language is compared with another only for lines matched in both, counted as an intersection.
- "This version omits the line" is not a finding while the cause of missing text is unknown.
- Statements about wording quote the anchor with an English translation (handoff section 15.8). Where only a localization is available, it is named and the claim is limited to it.

A voice link, file or measurement never shows delivery. Delivery needs listening, and staging needs recorded play. The source agent works from data and cannot listen, so such questions go to the channel queue. The [audiovisual reconciliation protocol](../../governance/source-policies/MANGA_ANIME_AUDIOVISUAL_RECONCILIATION_PROTOCOL.md) governs later comparison. Direct listening and viewing so far: none.

Recorded play can also show that a route exists, that a scene is released, or that a line is spoken where the extraction has none. It proves this for the recorded path and build.

## 9. Locators

No locator form has been verified, and none is invented. A usable one carries alias, scope, source class, scene key, line key, language, text status and option path. When a slot is involved it also carries the **template key, the slot and the occurrence**, because the line key alone does not say who spoke. The source agent supplies one worked example for each class, one of them with a slot. The grammar and index base are then fixed together.

## 10. Claims

Evidence is labelled `SOURCE_FACT`, attributed report, `BOUNDED_INFERENCE`, `THEMATIC_INTERPRETATION`, `WORKING_HYPOTHESIS`, `VALUE_JUDGMENT` or `UNKNOWN`. The words "in this block" or "in this scope" belong in the claim itself, so that it keeps its limit when it is quoted elsewhere. The [claims register](SVP_CLAIMS_AND_FORM.md) lists what each claim must name and how it may change. No claim is title-wide.

## 11. Changing this method

An amendment names the evidence that prompted it, the rule it changes and the records to revisit. The first is expected after SVP-1, when the source classes can be named.

| Date | Version | Change |
|---|---|---|
| 2026-12-31 | 1.0 | First version |
