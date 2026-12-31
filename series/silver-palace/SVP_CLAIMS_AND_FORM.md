---
title: "Silver Palace, claims and form"
artifact_id: SVP_CLAIMS_AND_FORM
artifact_type: claims_and_form_register
series: silver-palace
version: "1.0"
generation: INITIAL_BOOTSTRAP
status: canonical
scope: "Claims, forecasts, form and reconciliation"
authority_scope: source_bounded_initial_design_only
source_boundary: "Reported extraction figures only, with partial text; no source bound, accepted or admitted; no narrative, audio or runtime inspection"
canonical_home: series/silver-palace/SVP_CLAIMS_AND_FORM.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Silver Palace, claims and form

This register keeps each claim with the limits under which it was made. The full argument stays in its reading or study. **Rows recorded: none.** Missing text is a gap row in the source register, not a question about the story.

## 1. Claims (`SVP-Cnnn`)

| Kind | What it holds |
|---|---|
| `CLAIM` | One bounded proposition |
| `THEME` | A proposition with instances, what each changes, a counter-instance and the formal means. One instance makes a local observation and not a theme |
| `QUESTION` | What is open, where it arose, and the passage or export that would settle it |
| `FORECAST` | Proposition; reason; confidence; what would contradict it; where it should be decided; exposure class; prospective record; outcome ([architecture section 6](SVP_SYNTHESIS_ARCHITECTURE.md#reading-roles)) |

Every row carries three limits. A row without them is not posted.

- **`scope`**: alias and scope IDs. The proposition itself repeats the limit in words.
- **`exposed_to_gaps`**: the gap IDs near its evidence, and what content in them would overturn it, or `NONE` with the closure state of the block.
- **`speaker_basis`**: the status of every speaker the claim depends on.

It also carries: evidence class; attributed speaker; languages; option path; `disclosed_at` ([state ledger](SVP_STATE_LEDGER.md)); document and heading of the full argument; all locators; counterevidence; strongest rival; deciding passage; limits of extension; `depends_on_character`; transition and predecessor; `validated_through`; `last_retested`; pending source changes.

`depends_on_character` holds claim IDs, `NONE`, or `UNASSESSED` with the motive stated. While a reader may still open the row, it says `UNASSESSED`, and the claim ID stands in the reconciliation row alone.

**No row is title-wide.** A claim drawn from two scopes lists both, with the recorded relation between them and the reviewer who checked each passage. The words "always", "never", "only" and "typical" need a named, complete set of cases inside the scope.

Transitions are `PRESERVE`, `STRENGTHEN`, `REVISE`, `DOWNGRADE`, `REJECT` and `OPEN`. A change is a new row, and the earlier wording is kept. Finding that a missing line does not contradict a claim removes one exposure and does not strengthen it.

### Kinds of conflict

Causes in the source are tested first, in this order:

1. wrong join: the text belongs to another line;
2. wrong speaker, or a slot filled by someone else;
3. a missing line or branch that would explain the difference;
4. unreleased, test or superseded material;
5. order assumed without a link;
6. **different text coverage by language**, taken for a difference in meaning;
7. better extraction taken for a changed story.

After these come causes in the work: route or option; a mistaken, interested or dishonest speaker; a dream, simulation or performance taken for ordinary events; story-world time; localization; and a genuine inconsistency, which stays visible.

## 2. Form and wording (`SVP-Fnnn`)

One row holds one inspected instance, or a pattern whose cases are listed: scope and locator; source class; speaker status, recipient; template and slot, if any; option path; channel inspected; text status in each language compared; anchor wording with working translation where needed; what is observed and what is inferred; recurrence without duplicates; counter-instance; the document that uses it.

- A pattern names the number of lines examined and the number without text in the same material. A template line repeated in many scenes is one instance.
- A formal effect such as a pause, an interruption or an abrupt ending may be produced by the extraction. It is recorded only after the stored records show no missing line at that point.
- Written register is not performed voice. No recording has been heard.

<a id="reconciliation-rows"></a>

## 3. Reconciliation (`SVP-Xnnn`)

A row is opened when accepted work in one mission changes, narrows or contradicts a result in the other, by the procedure in [architecture section 7](SVP_SYNTHESIS_ARCHITECTURE.md#reconciliation). The integrator writes it. It is closed to anyone who still has a block to read inside the boundary.

Fields: direction `STORY_TO_CHARACTER` or `CHARACTER_TO_STORY`; both artifacts with version, scopes and horizon; claim, state and rule IDs; decisive and contrary passages; **result of the source test**, for each cause 1 to 7 above; cause; decision and reason; surviving rival and what would decide; files changed; tests and records made stale; whether the scope's acceptance is under review; who must not see it, and until when; independent closer; status.

When a gap closes, every row naming it in `exposed_to_gaps` is retested and dated.

| Date | Change |
|---|---|
| 2026-12-31 | First version. No rows |
