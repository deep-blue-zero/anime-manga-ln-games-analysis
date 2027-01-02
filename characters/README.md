# Character analytical discovery

The namespace partitions `characters/registry/<namespace>.jsonl` together form the canonical structured discovery registry and the source for the generated root `CHARACTER_ANALYSIS_INDEX.md` and its namespace pages under `characters/index/`. One JSONL line is one schema-v2 **analysis subject**. The Markdown index is a deterministic discovery view and must never be edited as independent authority. [Registry storage](#registry-storage) specifies the layout.

At the 2026-09-04 comprehensive audit checkpoint, the production discovery registry contained 162 reviewed subjects across 25 analytical series/study scopes; 120 had dedicated evidence and 42 qualified through distributed substantial analysis. That audit added 128 subjects after reviewing all 40 registered series roots, including previously undiscoverable character-profile, character-core, monograph, longitudinal-ledger, shared-monograph, and explicitly high-readiness distributed work. The complete per-series disposition and the deliberately excluded or blocked scopes are recorded in `governance/reports/CHARACTER_REGISTRY_COMPREHENSIVE_AUDIT_2026-09-04.md`. Those figures describe that checkpoint and are not maintained; the live population is the set of `INCLUDED` rows in the registry partitions, rendered by the generated `../CHARACTER_ANALYSIS_INDEX.md`. Reconstruction capability is a separate layer; its production registry is active but holds no published assessment.

## Maintenance ownership

The owner-authorized cloud curation agent exclusively curates this registry and invokes the deterministic generator for the root index. The daily main-only review, reusable `character-registry` branch, checked automatic integration, and coordinated pre-merge repairs are governed by [Character discovery maintenance](../governance/policies/CHARACTER_DISCOVERY_MAINTENANCE.md).

GitHub Actions independently validates the registry and the generated index. Global index housekeeping cannot write them or replay series-local character upserts. New discovery may lag until the next agent run; existing references and the generated index must remain valid at integration. The owner configures the scheduled task separately.

## What this registry answers

The discovery layer answers:

> Where does this repository contain reviewed, substantial analysis of this precisely scoped character subject?

It does not answer whether a character merely appears in source material, and it does not assign reconstruction or simulation capability. Cast lists, transcripts, source-text appearances, name counts, and incidental references do not qualify a record for inclusion.

Substantive monographs and analyses remain in their canonical homes:

```text
series-specific analysis                    -> series/<stable-slug>/
cross-series or taxonomy study              -> studies/<stable-slug>/
character discovery metadata                -> characters/registry/<namespace>.jsonl
reconstruction capability metadata          -> characters/reconstruction_capabilities/<namespace>/<subject>.jsonl
```

The `characters/` directory is global metadata and specification infrastructure, not a parallel home for analytical prose.

## Entity and analysis-subject identity

`character_entity_id` identifies the stable underlying character. `analysis_subject_id` identifies the exact continuity, incarnation, route, temporal state, player archetype, or approved composite being analyzed. Multiple subject rows may share one entity.

```text
character_entity_id = <namespace>:<entity-slug>
analysis_subject_id = <namespace>:<entity-slug>@<subject-slug>
```

All ontology IDs are lower-case ASCII. If `franchise_id` is non-null, it supplies the namespace; otherwise `series_id` does. The portion of `analysis_subject_id` before `@` must exactly equal `character_entity_id`.

The subject kinds are:

```text
SINGLE_CONTINUITY
ADAPTATION_INCARNATION
ALTERNATE_CONTINUITY
ROUTE_VARIANT
TEMPORAL_STATE
PLAYER_ARCHETYPE
COMPOSITE_MODEL
```

Temporary moods, costumes, ordinary chapter boundaries, and normal character development do not automatically create new subjects. Create a subject only when the evidence or analytical constraints require a stable, separately scoped model.

## Registry storage

The registry is one logical registry stored as one JSONL partition per ID namespace, with a generated view to match:

```text
characters/registry/<namespace>.jsonl   curated rows, one partition per namespace
CHARACTER_ANALYSIS_INDEX.md             generated root index, one table row per reviewed subject
characters/index/<namespace>.md         generated namespace page: aliases, scope, coverage and evidence
```

- A row's partition is fixed by its namespace, the part of `character_entity_id` before `:`. Every row of an entity, and every composite with its leaves, is therefore in the same partition, and each row has exactly one location. A franchise namespace holds every series in that franchise; for example, `the-idolmaster.jsonl` holds three series.
- Within a partition, rows are in strictly ascending ASCII `analysis_subject_id` order, one row per line, with no blank lines and a final LF. A partition left with no rows is deleted.
- Identity, alias, composite, evidence and coverage rules, and the uniqueness of `analysis_subject_id`, are validated over the whole logical registry, never one file at a time.
- A current snapshot has at least one partition. An absent registry is a missing input, never an empty registry; only a read of a commit from before the registry existed treats absence as no rows.
- `python tools/character_registry.py normalize` moves worktree rows into their partitions in canonical order without changing a byte of any row, then lists every registry path whose worktree differs from the Git index. That list, not the set of files it rewrote, is what to stage: a row revised in place or a new partition written already sorted needs no rewriting but still needs staging. `replay --base <commit> --head <commit>` applies the rows changed between two commits, in either layout, to the worktree partitions; the discovery policy uses it to carry curation across the migration. `python tools/character_registry.py export --snapshot index`, or `--snapshot commit --commit <sha>`, prints the whole logical registry as one JSONL stream for a consumer or a comparison. The export is a view and is never committed.
- Tools read the registry only through `read_discovery_registry` in `tools/character_index_core.py`.

The single file `characters/registry.jsonl` was retired on 2026-10-24 when it neared the 1 MiB review threshold; the migration moved every row byte for byte. Current snapshots reject that file. Commits from before the migration, such as reconstruction basis commits, are still read in the old layout. If one namespace partition ever approaches 1 MiB, splitting it further needs a reviewed tooling change; never raise the threshold or add a named size exception for a living registry file.

## Composite subjects

`COMPOSITE_MODEL` is an analytical aggregation, never a synthetic continuity.

- Its stored `continuity_id`, `incarnation_id`, and `state_id` are `null`.
- It has at least two unique `component_subject_ids`; non-composites prohibit that property.
- Every component shares the composite's `character_entity_id`.
- Recursive expansion must end in at least two distinct non-composite leaves without cycles, redundant branches, or duplicate leaf reachability.
- Every leaf has the same `series_id`, and the composite owns that same series. Cross-series composites are prohibited in schema v2, even when the analysis lives under `studies/`.
- `effective_continuity_ids` is derived from leaf continuities, deduplicated, and bytewise sorted. It is never stored.
- A composite does not inherit component aliases, evidence, dimensions, coverage, materialization, curation, or inclusion. It needs its own reviewed evidence.
- Composite coverage names one transitive leaf in `component_subject_id` and uses that leaf's continuity. Multi-leaf coverage uses multiple entries.

## Alias scope

The v1 `aliases` field is replaced by two required arrays using the same closed alias object:

- `entity_aliases` contains names intended to identify the underlying entity across all its subjects.
- `subject_aliases` contains adaptation-, continuity-, route-, incarnation-, state-, or archetype-specific names.

An alias object contains `value`, lower-case `language`, controlled `kind`, `ambiguous`, and nullable `note`. Values and notes must be strict UTF-8 and Unicode-15.0.0 NFC, contain no controls, and have no leading or trailing Unicode whitespace.

Within each scope, alias identity is the tuple `(folded NFC value, lower-case language, kind)`. The same normalized key cannot occur in both scopes of one row. `ambiguous` and `note` do not make an otherwise duplicate alias distinct.

Rows sharing one `character_entity_id` must agree exactly on `preferred_name`, the complete canonicalized `entity_aliases` set, `franchise_id`, and namespace. `subject_aliases` is deliberately row-local and is excluded from entity-drift checks.

### Name evidence and stable identifiers

Apply the [Japanese name evidence rule](../governance/source-policies/MANGA_ANIME_ANALYTICAL_HANDOFF_AND_INTEGRATION_CONTRACT.md#152-knowledge-boundaries-concealment-and-aliases) before new enrollment and when changing an existing record's preferred name, aliases or identity metadata. Use reviewed project name evidence, or independently verify an attributable official naming reference for the relevant continuity; record the actual source locator, edition/track or official URL and status in the existing alias `note`, row `notes` or reviewed project evidence note. A cast list, official profile or publisher listing may establish a naming fact, but cannot qualify analytical enrollment by itself or admit a new narrative source. Keep the original script, the verified kana reading where available, and the project's transliteration as applicable aliases, with adaptation-specific forms scoped to the relevant subject. Do not label a guessed reading, fan spelling or project romanization as official.

For a new permanent ID, prefer the verified official English or Latin-script name when available for the relevant continuity. Otherwise use a consistent, explicitly labeled transliteration of a verified reading. For a genuinely unnamed subject, or where the reading/spelling remains unresolved, use a stable, unambiguous descriptive ASCII slug only when the identity itself is established and the label will not collapse distinct people; otherwise defer enrollment and record the unresolved naming question. Preserve all source-script forms and supported conflicting variants with provenance and scope rather than inventing or conflating identities.

Do not rename or migrate an existing entity/subject ID solely because a better reading or official spelling is found. Use the existing canonicalized entity/subject alias rules to correct supported display metadata; any ID change or identity split/merge requires a separately authorized owner decision. Existing records are not subject to a mass audit or re-romanization: apply the check on new enrollment and substantive name/identity revisions, and surface material discrepancies encountered during ordinary review. No schema change or automated pronunciation inference is required.

## Repository materialization and curation

The durable repository field is:

```text
materialization_status = NOT_PRESENT | PRESENT_UNREVIEWED | PRESENT_REVIEWED
```

It is recomputed against the selected prospective Git index, tree, or commit:

- `NOT_PRESENT`: every declared evidence target is absent; the evidence array may be empty.
- `PRESENT_UNREVIEWED`: every target is present and at least one evidence item is `UNREVIEWED`.
- `PRESENT_REVIEWED`: every target is present and every evidence item is `REVIEWED`.
- Mixed present/absent evidence is invalid in the canonical registry and remains transient migration-ledger state.

Presence means an exact-case, tracked, regular, non-LFS-pointer blob. A worktree-only file, directory, symlink, submodule, unsafe path, or case-insensitive near-match is not present for this ontology.

Migration tooling may map old transient labels only after recomputation:

```text
NOT_YET_MIGRATED    -> NOT_PRESENT
MIGRATED_UNREVIEWED -> PRESENT_UNREVIEWED
MIGRATED_REVIEWED   -> PRESENT_REVIEWED
```

The canonical registry never stores `migration_status`.

`curation_status` is `CANDIDATE`, `INCLUDED`, or `EXCLUDED_REVIEWED`. Only `INCLUDED` rows appear in the generated index. Inclusion requires:

- `PRESENT_REVIEWED`;
- at least one reviewed, current-evidence-eligible target;
- `DEDICATED` or `DISTRIBUTED_SUBSTANTIAL` inclusion basis;
- support for every declared analytical dimension; and
- coverage references that resolve to reviewed evidence in the same row.

## Evidence and analytical coverage

Every evidence object has a stable local `evidence_id`, an exact repository path, human-readable label, optional verified anchor, review state, controlled analytical dimensions, and nullable provenance note. An omitted anchor has the same digest projection as `null`; migration tooling must not invent one. A reconstruction evidence reference is the exact concatenation:

```text
<analysis_subject_id>#<evidence_id>
```

`provenance_note` is informational and cannot override authority metadata. Migration tooling must not invent anchors. If heading-fragment equivalence cannot be verified robustly, only file existence and anchor syntax may be claimed as validated.

The discovery dimensions are fixed for schema v2:

```text
BEHAVIOR
PSYCHOLOGY
SPEECH
ETHICS
RELATIONSHIPS
IDEOLOGY
DECISION_MAKING
```

`analytical_coverage` describes where substantial analysis exists, not where the character appears. A coverage item is a structured `RANGE`, `DISCRETE`, or `DESCRIPTIVE` scope over an episode, chapter, volume, arc, route, quest, story chapter, or other bounded unit. Gaps use multiple entries rather than a misleading continuous range.

## Artifact authority

Present Markdown evidence is current-eligible only when its first byte begins a valid first YAML front-matter block containing the complete quartet:

```yaml
status: canonical
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
```

The exact status vocabulary is:

```text
canonical
active_provisional
draft_noncurrent
superseded
historical_legacy
```

`canonical` and `active_provisional` are current-eligible only with a false veto flag, no successor, and a valid bounded supersession component. Provisional current evidence remains visibly marked provisional. `superseded` and `historical_legacy` never qualify current evidence and require the veto flag to be true. Supersession pointers are reciprocal exact-case POSIX paths and form an acyclic predecessor-to-successor graph with exactly one current sink for a referenced superseded lineage.

A working draft that must not act as current authority uses the complete quartet:

```yaml
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
```

`draft_noncurrent` is valid but never current-eligible for character evidence, reconstruction, or a canonical registry entrypoint. Both supersession arrays must remain empty: a draft cannot supersede current work. Promote it only through an evidence-supported authority decision. Uppercase `PROVISIONAL` is not a recognized machine status; `active_provisional` means current-eligible provisional authority and must not be substituted for a noncurrent draft simply to pass validation.

For compatibility with imported legacy metadata, an incomplete or absent quartet is classified as `UNCLASSIFIED_LEGACY`: useful as provenance but ineligible for `INCLUDED` or reviewed reconstruction. Newly authored or deliberately revised authority metadata must supply all four fields. A complete but malformed, contradictory, dangling, or cyclic authority surface is invalid, not legacy. A missing target is `MISSING`, not unclassified. Free text, filenames, timestamps, and recency cannot override these outcomes, and a validator never silently substitutes a successor for the named evidence path.

### Literary-evidence marker

`do_not_use_as_literary_evidence: true` says what kind of file this is. It marks a file that applies, tests or manages analysis instead of making the literary observations: a reconstruction model, method, validation record, checkpoint, audit or entrypoint. It is separate from the authority quartet, so a `canonical` file can carry it.

The marker says nothing about whether a project is finished, and it holds nothing back. A project that wants scoring to wait uses an [evaluation hold](#evaluation-holds). A discovery row may cite a marked file if its provenance note says what the file is.

A monograph, close reading, relationship study or evidence ledger normally should not carry the marker, because it makes the observations that other files cite. Only its project can tell whether the marker is a mistake, so an agent that meets one records a lead for the project. It neither edits the marker nor ignores it.

### Evaluation holds

The reconstruction evaluator and the PACTRIH assessor bind each judgment to the exact bytes of its evidence. When a project is still writing that evidence, every new unit can cost a reassessment. An evaluation hold asks both agents to wait. Discovery is unaffected: it enrolls and extends characters as usual.

A project declares a hold in its canonical entrypoint, in the front matter or one fenced YAML block:

```yaml
character_evaluation:
  state: HOLD        # HOLD or OPEN
  reason: Independent Japanese reread in progress
  release_when: The reread is integrated and the character files are revised
  subjects:          # optional; without it the tag covers every subject
    - example:alice@original-light-novels
```

- **Default.** For a subject the tag does not cover, the current reading run (`sequential_execution.run_state`) or multi-agent character pass (`macrp_run.pass_state`) decides. Active, blocked, interrupted and paused unfinished runs hold. Historical pause records are not current runs. The completion of source reading alone is not acceptance of downstream analytical evidence.
- **Closeout receipt.** Set `evaluation_readiness` in the current `sequential_execution` or `macrp_run` block. The values are `PENDING_ANALYSIS` (including provisional synthesis or portrait work), `PENDING_AUDIT`, `PENDING_CORRECTIONS`, and `ACCEPTED`. The three pending values hold even when `run_state` or `pass_state` says completed. `ACCEPTED` does not override an unfinished current run. A changed or newly completed run must declare readiness; the repository integration audit checks the transition from the prior canonical entrypoint on main, including a relocated entrypoint. Already-completed legacy runs with the same run identity/boundary remain compatible. On any ongoing legacy audit/synthesis, the project's author must declare a pending readiness or explicit hold before new scoring; the queue does not guess status from prose or a draft PR.
- **When to set `HOLD`.** Use it for work that neither run block shows and that will revise existing character evidence, such as an audit or revision after a completed run. The agents read only `main`. If the work lives on an unmerged branch, land the tag on `main` first. `release_when` is a human-readable, scoped acceptance condition, not executable text.
- **When to set `OPEN`.** Use only for a deliberately bounded exception whose evidence is settled even though other work is unfinished; state the accepted evidence boundary and the reason, and list subject IDs when only those subjects qualify. It overrides ordinary run/readiness holds for its scope, not malformed declarations. `release_when` is then unnecessary.
- **Release on accepted closeout.** The author records `ACCEPTED` in the same canonical routing update that records accepted analytical completion, dependent evidence and discovery reconciliation and the required audit/owner decisions. Clear or narrow any explicit `HOLD` whose `release_when` condition is satisfied in that same transaction; do not wait for a later character-file change or keep a stale tag. The PR must pass the existing integration gate before the updated declaration becomes visible on main. Both queues reread main and restore affected subjects to their ordinary priorities without a new evidence edit. Neither a green mechanical audit by itself nor the end of the source reading establishes analytical acceptance. The receipt is not evidence, a grade, an authorization of further work or an automatic publication decision.
- **Who sets it.** The project's analysis author or the owner; not the scoring agents. Do not remove an unfinished current run or pending readiness declaration to release the hold; preserve it through accepted closeout, then it may be archived under the existing lifecycle.
- **Errors.** A malformed tag holds the whole project (`MALFORMED_TAG`). A malformed or unrecognized present run/receipt, including a nonmapping block, nonstring state or duplicate current declaration, holds as `UNREADABLE_RUN_STATE`. A scoped `OPEN` never masks either error. Correct the declaration, not the grade.

A hold stops new judgments. It withdraws nothing that is published or already in an open PR, and it does not stop the checks that keep published records truthful. The tag lives in the entrypoint and never in an evidence file, because changing an evidence file would itself make every assessment that cites it stale.

### Real people

Some studies are about real historical people. Automation made for fictional characters skips them altogether. `REAL_PEOPLE_ROOTS` in `tools/character_index_core.py` lists their folders, at present only `studies/historical-ethical-agents/`.

- **Discovery** enrolls nobody from a listed folder. Validation rejects any registry row that cites one of its files, whatever the row's status, and `evidence-gaps` does not list them.
- **Reconstruction** works only from discovery rows, so it has no subject there. Validation also rejects such a file in an evidence set.
- **PACTRIH assessment** does not list the files as unenrolled leads and cannot bind them as evidence. The rows on historical people published before this rule stay as they are.
- **Everything else applies as usual**, including authority metadata, routing, housekeeping, the repository audit and the merge gate.

The rule goes by folder and not by name. A character in a work of fiction who is based on a real person is still a character, and is enrolled from the analysis of that work.

This is not an evaluation hold. A hold asks scoring to wait, its project can lift it, and discovery ignores it. This list changes only through a reviewed tooling change that the owner merges. A new study of real people is added to it before the study reaches `main`.

## Deterministic generation

All v2 implementations use canonicalization profile `CHARACTER_INDEX_V2_C14N_1`:

- strict UTF-8;
- Unicode Character Database 15.0.0;
- stored strings already in NFC;
- full default, non-Turkic case folding for comparison only;
- no locale-sensitive sorting or implicit trimming; and
- UTF-8 without BOM and LF-only generated output.

Define `fold(s) = NFC(full-default-case-fold(NFC(s)))` and `sort_key(s) = (UTF8(fold(s)), UTF8(NFC(s)))`. Character rows sort by preferred name, subject label, then ASCII subject ID, both in the root index and within each namespace page. Alias, evidence, coverage, and diagnostic ordering is fixed in the schema specification and validator. The generator writes the root index and exactly one page per namespace with an `INCLUDED` row, and removes any other page. A mismatched Unicode-data version fails; it is never accepted silently.

## Illustrative identity excerpts

These deliberately incomplete excerpts explain identity only. They are not valid full registry rows and must not be copied into a registry partition without all required schema-v2 fields and review.

### 1. Ordinary single-continuity anime subject

```json
{
  "character_entity_id": "example:akari",
  "analysis_subject_id": "example:akari@anime",
  "series_id": "example",
  "franchise_id": null,
  "continuity_id": "anime",
  "incarnation_id": null,
  "state_id": null,
  "subject_kind": "SINGLE_CONTINUITY"
}
```

### 2. One entity with light-novel and anime subjects

```json
[
  {
    "character_entity_id": "example:mei",
    "analysis_subject_id": "example:mei@light-novel",
    "continuity_id": "light-novel",
    "incarnation_id": null,
    "subject_kind": "SINGLE_CONTINUITY"
  },
  {
    "character_entity_id": "example:mei",
    "analysis_subject_id": "example:mei@anime",
    "continuity_id": "anime",
    "incarnation_id": "television-adaptation",
    "subject_kind": "ADAPTATION_INCARNATION"
  }
]
```

Both rows share the same `preferred_name`, entity aliases, franchise, and namespace. Adaptation-only names belong in the anime row's `subject_aliases`.

### 3. Alternate continuity

```json
{
  "character_entity_id": "example:rin",
  "analysis_subject_id": "example:rin@reboot",
  "continuity_id": "reboot",
  "incarnation_id": null,
  "state_id": null,
  "subject_kind": "ALTERNATE_CONTINUITY"
}
```

### 4. Player-variable protagonist

```json
{
  "character_entity_id": "example:protagonist",
  "analysis_subject_id": "example:protagonist@player-variable",
  "continuity_id": "game",
  "incarnation_id": null,
  "state_id": "player-variable",
  "subject_kind": "PLAYER_ARCHETYPE"
}
```

### 5. Paragon/Renegade-style analytical archetypes

```json
[
  {
    "character_entity_id": "mass-effect:commander-shepard",
    "analysis_subject_id": "mass-effect:commander-shepard@paragon-player-archetype",
    "continuity_id": "mass-effect-trilogy-games",
    "state_id": "paragon",
    "subject_kind": "PLAYER_ARCHETYPE"
  },
  {
    "character_entity_id": "mass-effect:commander-shepard",
    "analysis_subject_id": "mass-effect:commander-shepard@renegade-player-archetype",
    "continuity_id": "mass-effect-trilogy-games",
    "state_id": "renegade",
    "subject_kind": "PLAYER_ARCHETYPE"
  }
]
```

These identifiers mirror the complete reviewed records in `registry/mass-effect.jsonl`; the records point to the Mass Effect comparative-study monographs and are Git-primary within authority epoch 1.

### 6. Same-series composite

```json
{
  "character_entity_id": "example:aya",
  "analysis_subject_id": "example:aya@cross-adaptation",
  "series_id": "example",
  "continuity_id": null,
  "incarnation_id": null,
  "state_id": null,
  "subject_kind": "COMPOSITE_MODEL",
  "component_subject_ids": [
    "example:aya@anime",
    "example:aya@light-novel"
  ]
}
```

If the two leaves have continuities `anime` and `light-novel`, the derived effective list is `["anime", "light-novel"]`. It is not stored. The composite must have its own evidence, and both leaves and the composite must have `series_id: example`.

## Separate reconstruction layer

Discovery says where substantial analysis exists. Reconstruction capability says what extrapolations an exact, commit-bound evidence set can responsibly support. The latter is defined in `RECONSTRUCTION_CAPABILITY_SPEC.md` and its schema; its production surfaces are:

```text
characters/reconstruction_capabilities/<namespace>/<subject>.jsonl   one partition per analysis subject
characters/CHARACTER_RECONSTRUCTION_INDEX.md                         generated root index
characters/reconstruction_index/<namespace>.md                       generated namespace page
```

Only the reconstruction evaluator writes them, under `../governance/policies/CHARACTER_RECONSTRUCTION_MAINTENANCE.md`, whose [Registry storage](../governance/policies/CHARACTER_RECONSTRUCTION_MAINTENANCE.md#registry-storage) section specifies the layout; the curation agent never does. The single file `characters/reconstruction_capabilities.jsonl` was retired on 2026-11-06 the same way as the discovery registry's single file. Discovery inclusion never implies a capability grade. A discovery change that makes an assessment stale needs no synchronous capability update; the evaluator reconciles it. Migration does not perform reconstruction assessment.
