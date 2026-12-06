---
status: canonical
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Makeine: PR #777 analytical reconciliation (MAKEINE-NOVEL-RECONCILIATION-01)

This folder holds the audit package of the reconciliation for 負けヒロインが多すぎる！ (雨森たきび, Gagaga Bunko). The
reconciliation checked three bodies of work against the admitted Japanese primary sources (V01–BW_V09):
- the canonical Gemini novel corpus of PR #777;
- the frozen independent reading of Crew A (PR #805);
- the adversarial findings of Crew B.

None of the three was presumed correct. Where they disagreed, the source decided.

**Authority.** The record and the errata in this folder are canonical audit artifacts. They are not literary evidence.
Literary findings live in the revised and successor artifacts elsewhere under `series/makeine/`:
- monographs revised in place (version 2.0);
- syntheses and reconstruction models replaced by `_V2` successors;
- new validation records;
- targeted ledger edits.

Those artifacts cite the adjudication records here (`RC-ADJ-Bxx-yy`).

Coordinator and principal of record: Claude Opus 5.5 (`claude-opus-5-5`), in the Claude Code desktop app, working with
fresh-context Claude Opus 5.5 subagents. Agreement between agents of the same model family is **not** cross-provider
corroboration (record §2.3).

## Where to start

1. [MAKEINE_PR777_RECONCILIATION_RECORD.md](MAKEINE_PR777_RECONCILIATION_RECORD.md) covers the method, topology, counts, decisions, amendments, post-freeze
   corrections, acceptance and validation results, the final audit, the comparative assessment of Gemini and Crew A for
   this exercise only, and the limits.
2. [MAKEINE_PR777_RECONCILIATION_ADJUDICATIONS.tsv](MAKEINE_PR777_RECONCILIATION_ADJUDICATIONS.tsv) holds the 193 adjudication records in their final published form.
3. [MAKEINE_NOVEL_READING_ERRATA.md](MAKEINE_NOVEL_READING_ERRATA.md) holds the corrections to the byte-immutable frozen readings and records.

## Files

| File | Content |
|---|---|
| [MAKEINE_PR777_RECONCILIATION_RECORD.md](MAKEINE_PR777_RECONCILIATION_RECORD.md) | The reconciliation record |
| [MAKEINE_PR777_RECONCILIATION_CROSSWALK.tsv](MAKEINE_PR777_RECONCILIATION_CROSSWALK.tsv) | The 518-row bidirectional crosswalk (`RC-XW-<DOMAIN>-NNN`), with adjudication links |
| [MAKEINE_PR777_RECONCILIATION_ADJUDICATIONS.tsv](MAKEINE_PR777_RECONCILIATION_ADJUDICATIONS.tsv) | The 193 adjudication records (`RC-ADJ-Bxx-yy`): final formulation, evidentiary status, the transition for each body, key locators and uncertainty |
| [MAKEINE_PR777_QUALIFICATION_DECISIONS.tsv](MAKEINE_PR777_QUALIFICATION_DECISIONS.tsv) | The 72 Phase III character-qualification decisions, in repository vocabulary (no grades or readiness labels) |
| [MAKEINE_NOVEL_READING_ERRATA.md](MAKEINE_NOVEL_READING_ERRATA.md) | Errata to the frozen readings, checkpoints, completion audit, preparation receipt and bootstrap manifest |
| [MAKEINE_PR777_RECONCILIATION_EXECUTION_MANIFEST.tsv](MAKEINE_PR777_RECONCILIATION_EXECUTION_MANIFEST.tsv) | Every subagent of the reconciliation: stage, role, requested model and reasoning control, configuration basis and outcome. The served model was not exposed to the coordinator and is recorded as `UNKNOWN`. A participant resumed with a later instruction remains one row. |

## Reading the tables

- **Transitions.** Each earlier position moves to one of PRESERVE, STRENGTHEN, REVISE, DOWNGRADE, REJECT or OPEN.
  `n/a` means that body took no position.
- **`formulation_source`.** This column says where the published formulation comes from:
  - `phase_ii`: the Phase II formulation;
  - `amended`: amended in the Phase IV freeze review;
  - `consolidated`: consolidated after the freeze-table defect described in record §7.4.
  It also lists any `field_edits` and `post_freeze_correction` applied.
- **Crosswalk column order.** `characters` is the last column of the crosswalk table, after `adjudicated_in` and `notes`. It is never empty (`[]` when no character is named), so no row ends in a trailing tab. Read the tables by column name.
- **Amendments.** Phase IV reviewer amendments may be cited in any of three forms, all equivalent (decision D-06):
  "RC-ADJ-Bxx-yy (as amended by REV-n)", "RC-ADJ-Bxx-yy (amended)" or `RC-REV-Bxx-yy`.
- **Post-freeze corrections (`PFC-nn`).** These are source-verified corrections made after the freeze, each confirmed at
  source by at least two independent participants. They are applied in the published tables only. The frozen working
  files stay byte-identical. Record §7.5 lists each correction with its basis.
- **Locators** use the repository convention, e.g. `V09 [s029:p0664]` (1-based spine and paragraph). Crew A's
  published package uses a 0-based form. Every Crew A locator here was converted with a deterministic locator
  crosswalk, never by arithmetic. `BW_V0x` units are BOOKWALKER witness variants of stories collected in the SSS
  volume, inside the admitted boundary. Identifier, code and status columns are published as recorded; they hold no
  locators. So are the qualification table's `prior_*` columns. The six locators in its `transition_*` columns are
  published in repository form. The published tables have four exceptions (record §0 and §7.6):
  - the crosswalk table's `gemini` and `crew_a` columns keep each crew's original locator form (0-based for Crew A);
  - a token the locator crosswalk cannot map is kept as written and marked `[Crew A form]`. So is a range whose end
    it cannot map, and a bare locator with no volume key, which may be in Gemini's own form;
  - a Crew A locator that the text labels as Crew A's, to state its one-spine offset from Gemini's numbering, is kept
    as written and marked `[Crew A form]`;
  - Crew B's own locators are kept as written and labelled `[Crew B form]`.
- **Identifiers.**
  - Crew A's identifiers (`CA-…`) belong to its frozen package, `../MAKEINE_PR777_CREW_A_INDEPENDENT_READING/`.
  - Crew B is cited by record ID only (`CB-NNN`); none of its files is published.
  - `MK-CL-…` and `MK-PRED-…` are the Gemini corpus's claim and forecast identifiers.

## Content boundary

Four coordinator decisions bind everything in this folder and every artifact the reconciliation revised or created:
- **D-04 and D-04a:** no characterising, ranking or speculating about intimate contact involving minors, and no
  sexualised framing of minors.
- **D-07:** the wording standard that applies D-04 and D-04a. It allows no body or clothing detail of minors and no
  barred vocabulary. Withdrawn content is never restated. Embedded fiction and comic set pieces are named by function.
- **D-08:** no alternative owner of a mark narrated in V09 is carried forward. Only what is narrated is stated.

Where an earlier formulation was withdrawn under these decisions, the published text says so and does not restate it. A
few third-party strings in the tables are replaced by `[wording withheld under D-04a]`.

## What this reconciliation did not do

- It admitted no new source; the boundary remains MK-NOVEL-RUN-01 COMPLETE (V01–BW_V09).
- It did not begin anime analysis or adaptation comparison.
- It assigned no global capability grades and edited no global discovery or reconstruction registry.
- It did not edit Crew A's frozen package, the frozen readings, the checkpoints or the completion audit. Corrections
  to those are recorded as errata.
- It published no raw source text, images or restricted derivatives. Quotations are brief anchors.

## Revision record

- **2026-12-06 — Phase VI re-audit corrections (VI-R7; coordinator rulings on the FX-A9 log) applied 2026-12-06: 1 applied, 1 adapted, 0 dissents.** The Locators bullet names four exceptions: the qualification table's columns published as recorded (VI-R7 N-1, adapted to the form those columns actually hold) and Crew B's own locators labelled `[Crew B form]`.
- **2026-12-06 — FX-R8 check of contextual locator conversions applied 2026-12-06: 78 locator-presentation rows added, no publisher change.** The Locators bullet no longer excepts the qualification table's `transition_*` columns, whose six locators are now published in repository form. It names locators labelled as Crew A's as an exception instead.
- **2026-12-06 — Integration audit follow-up.** Crosswalk column order note added: `characters` is published last so that no row ends in a trailing tab. No value changed.
