---
title: "Arknights: Endfield, claims and form"
artifact_id: END_CLAIMS_AND_FORM
artifact_type: claims_and_form_register
series: arknights-endfield
version: "1.0"
generation: INITIAL_BOOTSTRAP
status: canonical
scope: "Claims, themes, questions, forecasts, form and reconciliation"
authority_scope: source_bounded_initial_design_only
source_boundary: "Reported extraction figures only; no source bound, accepted or admitted; no narrative, audio or runtime inspection"
canonical_home: series/arknights-endfield/END_CLAIMS_AND_FORM.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Arknights: Endfield, claims and form

The register keeps each interpretation retrievable, with its evidence, its rival and its history. The argument itself stays in the reading or study. **Rows recorded: none.** A gap in the source belongs in the source register. It is not a question about the story.

## Claim rows (`END-Cnnn`)

| Kind | Content |
|---|---|
| `CLAIM` | One bounded proposition |
| `THEME` | A proposition, never a single noun; its instances with locators; what each instance changes; a counter-instance; the formal means. A motif seen in one block stays in that reading |
| `QUESTION` | What is open, first raised where, and which passage would settle it |
| `FORECAST` | Proposition; reason; confidence; what would contradict it; where it should be decided; exposure class; prospective record; outcome ([architecture section 6](END_SYNTHESIS_ARCHITECTURE.md#reading-roles)) |

Every row carries: evidence class; who says it, if it is attributed; alias, languages and scope; option path and unlock state; `disclosed_at`, by the rule in the [state ledger](END_STATE_LEDGER.md); document and heading of the full argument; all locators needed; counterevidence; strongest rival; deciding passage; limits of extension; the two dependencies below; transition and predecessor; `validated_through`; `last_retested`; pending source changes.

- **`depends_on_bridge`**: a bridge ID or `NONE`. A claim that joins a mission to a message fails if the bridge fails. Without an accepted bridge it may be recorded only as a question.
- **`depends_on_character`**: claim IDs, `NONE`, or `UNASSESSED` with the motive stated. While a reader may still open the row, it says `UNASSESSED`, and the claim ID stands in the reconciliation row alone.

Transitions are `PRESERVE`, `STRENGTHEN`, `REVISE`, `DOWNGRADE`, `REJECT` and `OPEN`. A change is a new row, and the earlier wording is kept. `validated_through` advances only after the affected evidence was read again.

### Kinds of conflict

Before a conflict is resolved it is classified:

- source revision, or a change in the extraction;
- wrong join or wrong identity;
- **mission state against message state**: a message assumes an event, an option or an unlock that differs from the mission route being read;
- order: disclosure, unlock or story-world time;
- route or option;
- perspective: a mistaken, interested or dishonest speaker, or an institution's public account against what is shown;
- frame or form: a dream, simulation or performance taken for ordinary events;
- localization or performance;
- outside reference: the conflict exists only if another Arknights work is assumed;
- a genuine inconsistency, which stays visible.

## Form rows (`END-Fnnn`)

One inspected instance, or a pattern whose cases are listed: locator; speaker, account and recipient with status; mission or thread, with its type; option path; channel inspected; anchor wording and working translation where needed; official wording in other languages; what is observed and what is inferred; recurrence, counted without duplicates; counter-instance; the document that uses it.

Points of form to look for, none of them established: who may start an exchange; what the offered options allow the player to say; address and register by who can read along; retelling of a mission event in a message; objective and interface text against dialogue. Written register is not performed voice. No recording has been heard.

<a id="reconciliation-rows"></a>

## Reconciliation rows (`END-Xnnn`)

One row for each result that one mission's accepted work changes, narrows or contradicts in the other, by the procedure in [architecture section 7](END_SYNTHESIS_ARCHITECTURE.md#reconciliation). The integrator writes it. It is closed to anyone who still has a block to read inside the boundary.

Fields: direction `STORY_TO_CHARACTER` or `CHARACTER_TO_STORY`; both artifacts with versions and horizons; claim, state and rule IDs; decisive and contrary passages; cause; decision and reason; surviving rival and what would decide; files changed; tests and records made stale; who must not see it, and until when; independent closer; status.

| Date | Change |
|---|---|
| 2026-12-31 | First version. No rows |
