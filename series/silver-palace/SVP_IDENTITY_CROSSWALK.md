---
title: "Silver Palace, identity crosswalk"
artifact_id: SVP_IDENTITY_CROSSWALK
artifact_type: identity_and_join_crosswalk
series: silver-palace
version: "1.0"
generation: INITIAL_BOOTSTRAP
status: canonical
scope: "Template slots, speakers, joins and duplicates"
authority_scope: source_bounded_initial_design_only
source_boundary: "Reported extraction figures only, with partial text; no source bound, accepted or admitted; no narrative, audio or runtime inspection"
canonical_home: series/silver-palace/SVP_IDENTITY_CROSSWALK.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Silver Palace, identity crosswalk

The reported extraction has many provisional speakers, and template slots that different people may fill. This file records how each is resolved, one occurrence at a time. It is not a cast list. **Decisions recorded: none.**

## 1. Speaker status

| Status | Use it when | What the line may support |
|---|---|---|
| `RESOLVED` | A stored field in this occurrence identifies the speaker, and the field is named | Claims about that person |
| `TEMPLATE_SLOT` | The speaker is a slot whose fill here is not established | What the role says |
| `AMBIGUOUS` | There are named candidates and no decision | Following events |
| `UNBOUND` | There is no candidate | Following events |
| `COMPOUND` | The game presents several people as speaking or acting as one | A joint act, no individual share |
| `GENERIC` | A role label, meant by the game to stay unnamed | The view from that role. Two such speakers with one label are not one person |
| `HIDDEN` | The game itself conceals the speaker | What is known at this point. The concealment is a fact of disclosure |

The last three are valid results and not failed identities. Each needs stored or textual evidence that the game presents the speaker that way. A name missing from the extraction is `UNBOUND`, not `HIDDEN`. "Provisional" is the source agent's word; here such a label becomes `AMBIGUOUS` or `UNBOUND`. A display name that matches a roster entry is a candidate and not a decision.

## 2. Slots

A **slot row (`SVP-Tnnn`)** describes one template: template key and slot; source class; the stored rule that fills it, with its field and table; the values it can take; what happens when the rule finds no value; scenes that use it; how the rule was tested; status `PROVEN`, `CANDIDATE` or `UNKNOWN`; reviewer.

An **occurrence row (`SVP-Unnn`)** describes one use: scene, line keys, slot row, value found in the context, route condition, resulting speaker, status and reviewer.

1. A proven rule resolves an occurrence only when the context supplies the value it needs.
2. A slot may be filled differently on another route, in another scene or for another player. The occurrence row says which.
3. If the rule admits several people, their shared line is counted once, as the slot's line. It says nothing about any one of them unless the text differs by person.
4. A failure to resolve is recorded, and the line is kept.

## 3. Other rows

| Row | Fields |
|---|---|
| Identity (`SVP-Innn`) | Alias and scope; stored key and field; label by language; status; candidates; evidence for and against; where it holds (scene, route, version); frame or form, if the source shows one (dream, simulation, performance, alternate form), otherwise `ORDINARY`; the point at which a player can know it; name forms with source; reviewer; earlier decision; successor |
| Join (`SVP-Jnnn`) | The two keys and tables; the rule; how many candidates it gives; the independent check used, or that there was none; result; errors found; claims and states that depend on it |
| Duplicate (`SVP-Dnnn`) | One stored text and every place that shows it, with the reason: shared template, branch, recap or copy. It is counted once |

A line join and a speaker join are separate rows. A line can have the right text and the wrong speaker, and the reverse.

A revealed identity has two rows, one for what could be known before the disclosure and one for after. A reader at the earlier point receives only the first, and that row does not say that a second exists.

## 4. Storage, release and person

These are three separate facts, each with its own field. **A record exists**: a roster row, model or profile shows storage and nothing else. **It is released**: this has the release status and basis of the [source register](SVP_SOURCE_AND_INTAKE.md), and unreleased or test records support no identity. **A person appears**: only the text or image of an accepted scene shows this. Being playable is a fact about the product and ranks nobody.

## 5. Merges, splits and updating

Two keys become one person only on evidence from the fiction. A shared label, voice, portrait or model is a lead. One key can also cover two people. When rows are merged or split, the old rows stay readable, and everything that used them is marked for retest. When a decisive speaker is a slot, ambiguous or unbound, the block is not admitted; when the doubt appears later, reading stops under [method section 2](SVP_ANALYTICAL_METHOD.md).

Current rows: none. Open obligation: SVP-6, the slot table with its filling rules. No slot can be resolved before it.

| Date | Change |
|---|---|
| 2026-12-31 | First version. No rows |
