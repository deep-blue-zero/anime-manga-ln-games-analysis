---
title: "Makeine — PR #777 reconciliation record (MAKEINE-NOVEL-RECONCILIATION-01)"
artifact_id: MAKEINE_PR777_RECONCILIATION_RECORD
artifact_type: reconciliation_audit
series: makeine
source_stream: NOVEL
version: "1.0"
status: canonical
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
do_not_use_as_literary_evidence: true
authority_generation: MAKEINE-NOVEL-RECONCILIATION-01
source_boundary: "MK-NOVEL-RUN-01 COMPLETE (V01-BW_V09)"
canonical_home: series/makeine/audits/MAKEINE_PR777_RECONCILIATION/MAKEINE_PR777_RECONCILIATION_RECORD.md
created: 2026-12-06
last_updated: 2026-12-06
recommended_reasoning_class: PREMIUM_QUALITY_FIRST
---

# Makeine — PR #777 reconciliation record (MAKEINE-NOVEL-RECONCILIATION-01)

## 0. Provenance and conventions

This record documents how the canonical Makeine novel corpus from PR #777 was reconciled with two independent readings of the same source boundary. It records method, counts, decisions and corrections. It is not literary evidence. Literary findings live in the adjudication table and in the revised or successor artifacts that cite it.

This record was drafted during Phase V and completed after the acceptance reviews, the model validations and the final content-boundary sweep (§8.2, §8.3, §8.5). §8.4 reports the Phase VI audit. The auditors read this record with §8.4 not yet written, so that section is not itself audited.

**Companion files in this directory**

| File | Content |
|---|---|
| `MAKEINE_PR777_RECONCILIATION_CROSSWALK.tsv` | 518 crosswalk rows (`RC-XW-<DOMAIN>-NNN`) |
| `MAKEINE_PR777_RECONCILIATION_ADJUDICATIONS.tsv` | 193 adjudication records (`RC-ADJ-Bxx-yy`) in their frozen, consolidated and post-freeze-corrected form |
| `MAKEINE_PR777_QUALIFICATION_DECISIONS.tsv` | 72 subject decisions |
| `MAKEINE_NOVEL_READING_ERRATA.md` | Corrections to the byte-immutable readings and frozen records |
| `MAKEINE_PR777_RECONCILIATION_EXECUTION_MANIFEST.tsv` | One row per subagent: stage, role, requested model and reasoning control, configuration basis, outcome |

**Locators.** All locators use the repository convention, for example `V09 [s029:p0664]`, with 1-based spine and paragraph indices. Crew A's frozen package uses a 0-based form. Every Crew A locator cited here was converted with the reconciliation's deterministic locator crosswalk, never by arithmetic. The published tables have four exceptions (§7.6):
- the crosswalk table's `gemini` and `crew_a` columns keep each crew's original locator form, 0-based for Crew A;
- a token that the locator crosswalk cannot map is kept as written and marked `[Crew A form]`. A range whose end the crosswalk cannot map is kept whole in Crew A form, with the mark. Bare locators with no volume key keep the same mark, although some of them are in Gemini's own form;
- a Crew A locator that the text itself labels as Crew A's, to state its one-spine offset from Gemini's numbering, is kept as written and marked `[Crew A form]`. One working packet's locator, quoted in RC-ADJ-B05-02 and read there as Gemini-numbered, is kept as written;
- Crew B's own locators are kept as written and labelled `[Crew B form]`.

Identifier, code and status columns are also published as recorded; they hold no locators. So are the qualification table's `prior_*` columns, which quote each body's recorded position. The six locators in its `transition_*` columns were recorded in the 0-based working form and are published in repository form.

**Identifiers**

| Identifier | Meaning |
|---|---|
| `CA-DX-NNN` | Crew A cross-unit register |
| `CB-NNN` | Crew B |
| `MK-CL-…`, `MK-PRED-…` | Gemini claim ledger and forecast register |
| `D-nn` | Coordinator decisions |
| `REV-n` | Phase IV reviewers |
| `PFC-nn` | Post-freeze corrections |
| `RC-REV-Bxx-yy` | The Phase IV reviewer amendment to `RC-ADJ-Bxx-yy` (D-06) |

**Content boundary.** D-04, D-04a, D-07 and D-08 bind this record. It states narrated events only in non-graphic, functional terms. Where an earlier formulation was withdrawn under those decisions, the record says so and does not restate it.

## 1. Purpose, authority and boundary

### 1.1 Inputs

**The Gemini corpus** is PR #777, run MK-NOVEL-RUN-01, produced by Gemini 4 Neon and canonical at the boundary V01–BW_V09. Its PR head was `68ec7f02`; it merged as `23816420` on 2026-12-04. It contains:
- 16 readings;
- 5 cumulative ledgers (claim and disclosure, evidence locator index, character state, relationship, narrative and language);
- a source register;
- 20 character monographs;
- 3 domain syntheses and an integrated synthesis;
- 10 reconstruction models with 101 rules;
- 10 validation records;
- 44 registered forecasts (`MK-PRED-*`).

**Crew A** is PR #805, an independent reading by Claude Opus 5.5 with 40 subagents. It is noncanonical, and it was frozen before any exposure to the Gemini corpus. Its PR head was `d426514d`; it merged to `series/makeine` as `c67265a8` on 2026-12-05 and reached `main` through PR #809. It contains:
- 12 unit records;
- the cross-unit layers C (longitudinal synthesis), D (character records) and E (register `CA-DX-001…141`, 140 active);
- a synthesis review;
- the errata ER-01…08.

The package is published, untouched, at `audits/MAKEINE_PR777_CREW_A_INDEPENDENT_READING/`.

**Crew B** is a fresh Gemini 4 Neon adversarial audit of the Gemini corpus. It was frozen locally at 2026-12-05T02:01Z. D-01 admits it as a reconciliation input, and it is cited by record ID only (`CB-001…053`). None of its files is published.

### 1.2 What this record does

- It records the method, topology and integrity controls of the reconciliation (§2).
- It records the counts and decisions of Phases 0–V, each computed from the published tables or the frozen working records, with a note on how (§3–§8).
- It records the Phase IV amendments, the freeze-table defect and its consolidation, and the post-freeze corrections (§7).
- It gives a comparative assessment of Gemini and Crew A for this exercise only (§9), and states the limits of that comparison.

### 1.3 What this record does not do

- **No new admission.** The source boundary stays MK-NOVEL-RUN-01 COMPLETE (V01–BW_V09). No new source, witness or volume was admitted.
- **No anime.** The anime stream is out of scope.
- **No global registries or grades.** The record edits no global discovery or capability registry. It assigns no grade or readiness label to any character, model or body. Modelling coverage is described in words (§6.4).
- **No edits to frozen records.** The 16 readings, the checkpoints, the completion audit, the preparation receipt, the bootstrap manifest and the Crew A package are not edited. Their corrections live in `MAKEINE_NOVEL_READING_ERRATA.md` (§8).

### 1.4 Authority

The owner instructed that existing work be reconciled. For each existing artifact, the reconciliation was to decide whether to preserve it, revise it through targeted correction, or supersede it through an attributable successor. It was also to produce successor artifacts, monographs and reconstruction revisions.

The coordinator's decisions D-01 to D-08 apply that instruction:

| Decision | Subject |
|---|---|
| D-01 | Crew B admissibility |
| D-02 | Artifact routes |
| D-03 | Publication branch |
| D-04, D-04a, D-07 | Content boundary for minor characters |
| D-05 | Phase III outcomes |
| D-06 | Amendment citation forms |
| D-08 | No alternative-owner rival for one V09 mark is carried forward (content boundary) |

Revised and successor artifacts carry `authority_generation: MAKEINE-NOVEL-RECONCILIATION-01`.

## 2. Method and topology

### 2.1 Phases

| Phase | Purpose | Main output |
|---|---|---|
| 0 | Verify every input against its pinned hashes and commits; admit Crew B | Input verification (§3) |
| I | Crosswalk all propositions of the three bodies by domain; classify relation and consequence; build the adjudication queue | 518 crosswalk rows (§4) |
| II | Two-stage adjudication against the source, in 22 thematic bundles | 193 adjudication records (§5) |
| III | Subject qualification and modelling coverage | 72 subject decisions (§6) |
| IV | Independent freeze review, amendment, freeze and consolidation | Frozen adjudications, 37 amendments, 37 consolidations (§7) |
| V | Revise, supersede or create artifacts per D-02; acceptance review | Monographs, `_V2` syntheses and models, ledger edits, errata, this record (§8) |
| VI | Final semantic audit of the published set by fresh auditors; corrections; re-audit | Audit verdicts and corrections (§8.4) |

### 2.2 Coordinator and subagents

A single coordinator ran every phase: the parent session, running Claude Opus 5.5 in the Claude Code desktop app. It is not a row in the counts below.

The companion execution manifest (`MAKEINE_PR777_RECONCILIATION_EXECUTION_MANIFEST.tsv`) lists every subagent with its stage, role, requested model, configuration basis, requested reasoning control and outcome. The model and effort are requested configurations. The subagent model actually served was not exposed to the coordinator, so the manifest records it as UNKNOWN. A participant resumed with a later instruction (for example a sweep editor given a new addendum) remains one row.

| Phase | Roles | Participants | xhigh | Default effort |
|---|---|---|---|---|
| I | Governance digest (GOV); domain crosswalk agents XW-… (12) | 13 | 0 | 13 |
| II | Packet builder (PKT); packet neutrality checker (NCHK); bundle adjudicators ADJ-B01…B22 | 24 | 19 | 5 |
| III | Qualification assessor QA-01 | 1 | 1 | 0 |
| IV | Freeze reviewers REV-1…3 | 3 | 3 | 0 |
| IV (post) | Amendment consolidator CONS-01 | 1 | 0 | 1 |
| V | Monograph authors M01–M12; synthesis authors S01–S04; ledger maintainers L01–L02; ledger content-boundary pass D04-L; errata author ERR-01; model builders R01a, R01b, R02a, R02b, R03a, R03b; record drafter RR-01 | 27 | 24 | 3 |
| V (acceptance) | Fidelity reviewers FI-01…12; synthesis-semantic reviewers SR-01…04; self-containment reviewers SC-A…G | 23 | 16 | 7 |
| V (validation) | Validators V-HIB, V-KAZ, V-TIA, V-YAK, V-KOM, V-KAJ, V-YAN, V-SAK, V-SHI, V-RIK | 10 | 10 | 0 |
| V (sweep) | Sweep editors SW-A…SW-I | 9 | 0 | 9 |
| VI | Final auditors VI-A1…A9 | 9 | 9 | 0 |
| VI (corrections) | Correction editors FX-A1…A9; re-audit correction editors FX-R1, FX-R2, FX-R5…R9 | 16 | 16 | 0 |
| VI (re-audit) | Re-auditors VI-R1…R9 | 9 | 9 | 0 |
| **Total** | | **145** | **107** | **38** |

*How computed:* rows of the execution manifest grouped by stage and requested reasoning control. Every row requests Claude Opus 5.5: 75 through the Agent tool's model parameter and 70 by inheritance from the coordinator session.

### 2.3 Model families and what agreement means

| Body | Model | Provider |
|---|---|---|
| Gemini corpus | Gemini 4 Neon | Google |
| Crew B | Gemini 4 Neon | Google |
| Crew A | Claude Opus 5.5 | Anthropic |
| Coordinator and every reconciliation subagent | Claude Opus 5.5 | Anthropic |

The reconciliation crew and Crew A are the same model family, Claude Opus 5.5. When a reconciliation adjudicator agrees with Crew A, that is same-model agreement. It is not cross-provider corroboration. The same holds for Crew B and the Gemini corpus: both are Gemini 4 Neon, so Crew B upholding a Gemini position is also same-model agreement.

Only two kinds of agreement cross providers:
- Crew B agreeing with Crew A;
- a reconciliation adjudicator agreeing with Gemini or Crew B.

### 2.4 Mitigations

- **Neutral questions.** Phase II questions were written from crosswalk rows as neutral source questions. A separate neutrality checker reworded 123 of the 193 questions, in all 22 bundles, and 4 bundle orientations (B07, B13, B14, B21), to remove cues to any body's answer. 70 questions were unchanged.
- **Agreement checks.** Thirteen crosswalk rows outside the queue were phrased as neutral questions and placed in the bundles, so that rows the queue left out were also tested against the source.
- **Stage-1 freeze before exposure.** Each adjudicator answered from the source alone (Stage 1). Every Stage-1 answer was hashed before any body's position was revealed (Stage 2), and all 22 Stage-1 freezes verified. Each record carries an exposure effect: UNCHANGED, REFINED or CHANGED.
- **Integrity log.** Twelve Stage-2 scope slips were logged. All were either after the freeze or at filename level. REV-2 confirmed that the one contested B11 exposure (05:45:44Z) came after that bundle's Stage-1 freeze (05:40:57Z).
- **Cross-provider input.** Crew B was admitted (D-01), so at least one non-Claude adversarial reading bears on the Gemini corpus.
- **Independent freeze review.** Three reviewers who did not adjudicate reviewed 152 of the 193 records, plus three crosswalk rows. Every amendment was dispositioned by the coordinator (§7).
- **Split acceptance.** Phase V acceptance separates self-containment, fidelity and synthesis-semantic review. Each is done by agents who did not author the artifact.
- **Explicit labelling.** Records state where an agreement is same-model, for example RC-ADJ-B22-01: "same-model agreement, not cross-provider".
- **Deterministic tooling and registered corrections.** Locators and counts come from deterministic tooling. Post-freeze changes are registered as PFC entries (§7.5), never made as silent edits.

These measures reduce the same-model risk; they do not remove it (§9.4).

## 3. Phase 0: input verification and Crew B

| Input or check | Result |
|---|---|
| PR #777 | Head `68ec7f02…`; merged `23816420…` (2026-12-04) |
| PR #805 | Head `d426514d…`; merged to `series/makeine` as `c67265a8…` (2026-12-05); PR #809 `series/makeine` → `main` (2026-12-05) |
| `origin/main` at start | `247ccac4` |
| Gemini corpus | 79 files hashed; byte-identical to `main` |
| Crew A freeze manifest | sha256 `827b12c1…f75b` |
| Crew A workspace | 1605 of 1605 files match the manifest |
| Crew A publication map | 110 of 110 rows match. 109 are frozen files whose hashes match the manifest; the 110th is the manifest itself, whose recorded hash equals `827b12c1…f75b` |
| Crew B package | Frozen 2026-12-05T02:01Z; 57 of 57 frozen hashes verified; freeze record sha256 `3f10f8b1…` |
| Source EPUB packages | 26 of 26 match |
| Locator crosswalk (Crew A form to repository form) | Every text paragraph matched; the only unmatched entries are image placeholders |

**Crew B.** Crew B's package records 53 findings, `CB-001…053`, against the Gemini corpus:

| Category | Count |
|---|---|
| Confirmed defects | 38 (3 CRITICAL, 26 MAJOR, 9 MINOR) |
| INFO | 3 |
| Historical | 2 |
| Positive | 10 |

Crew B audited the Gemini corpus, not Crew A's package. It refers to Crew A under an incorrect provider name; the reconciliation corrects the attribution, and Crew A is a Claude Opus 5.5 crew.

D-01 admits Crew B for three reasons:
- the package was completed and frozen for independent adjudication;
- the owner's Crew A assignment anticipated reconciliation against "a separate adversarial audit crew";
- all 57 of its frozen hashes verified.

*How computed:* the Phase 0 verification record and the pinned checkpoint values. The Crew B category counts are taken from the crew brief's summary of the Crew B package. They were not recounted from the package itself.

## 4. Phase I: crosswalk

Twelve domain agents read the Gemini corpus, the Crew A package and the Crew B package against one another. They produced 518 crosswalk rows with 0 invalid rows.

| Source | Covered |
|---|---|
| Crew A cross-unit register | 141 of 141 `CA-DX` |
| Crew B records | 53 of 53 `CB` |
| Gemini claim-ledger rows in scope | 167 of 167 `MK-CL` |
| Gemini forecasts | 44 of 44 `MK-PRED` |

The roster domain listed 72 subjects; the bodies disagreed about 40 of them.

### 4.1 By domain

| Domain | Scope | Rows | HIGH | MEDIUM | LOW | Queued | Cited by a record | Cited, not queued |
|---|---|---|---|---|---|---|---|---|
| CHAR | Character psychology and conduct | 40 | 5 | 22 | 13 | 14 | 20 | 6 |
| CLAIM | Claims, predictions, errata | 75 | 15 | 25 | 35 | 30 | 37 | 7 |
| FIDA | Crew A fidelity to the source | 12 | 2 | 4 | 6 | 6 | 6 | 0 |
| FIDG | Gemini fidelity to the source | 24 | 11 | 9 | 4 | 2 | 6 | 4 |
| GEN | Over-broad or absolute claims | 50 | 9 | 22 | 19 | 34 | 34 | 0 |
| LANG | Address, register, lexical counts | 44 | 10 | 21 | 13 | 24 | 26 | 2 |
| LIT | Form, narration, focalization, disclosure, comedy, illustration | 51 | 16 | 27 | 8 | 35 | 40 | 5 |
| ORD | Ordinary life | 48 | 3 | 17 | 28 | 14 | 16 | 2 |
| RECON | Reconstruction models and validation | 40 | 13 | 20 | 7 | 30 | 30 | 0 |
| ROM | Romance and directed relationships | 51 | 16 | 26 | 9 | 30 | 38 | 8 |
| ROSTER | Qualification roster | 28 | 14 | 7 | 7 | 21 | 23 | 2 |
| SRC | Sources, witnesses, slips, segmentation | 55 | 6 | 16 | 33 | 11 | 13 | 2 |
| **Total** | | **518** | **120** | **216** | **182** | **251** | **289** | **38** |

### 4.2 By relation

| Relation | Rows | HIGH | MEDIUM | LOW | Queued | Cited by a record |
|---|---|---|---|---|---|---|
| AGREE_STATUS_DIFF | 102 | 31 | 46 | 25 | 58 | 68 |
| AGREE | 78 | 3 | 23 | 52 | 15 | 31 |
| COMPATIBLE_COMPETING | 49 | 7 | 32 | 10 | 34 | 35 |
| UNSUPPORTED_GENERALIZATION | 49 | 13 | 30 | 6 | 34 | 35 |
| UNIQUE_GEMINI | 44 | 0 | 16 | 28 | 13 | 13 |
| UNIQUE_CREW_A | 37 | 1 | 12 | 24 | 13 | 13 |
| CONTRADICTION_FACT | 31 | 12 | 11 | 8 | 8 | 9 |
| OMISSION | 26 | 9 | 12 | 5 | 16 | 16 |
| CONTRADICTION_ATTRIBUTION | 20 | 13 | 4 | 3 | 12 | 15 |
| PROPAGATED_ERROR | 19 | 13 | 4 | 2 | 9 | 11 |
| QUALIFICATION_THRESHOLD | 19 | 13 | 6 | 0 | 19 | 19 |
| UNIQUE_CREW_B | 18 | 1 | 8 | 9 | 6 | 6 |
| TERMINOLOGY_OR_SEGMENTATION | 14 | 2 | 4 | 8 | 2 | 6 |
| SHARED_BLIND_SPOT | 12 | 2 | 8 | 2 | 12 | 12 |

### 4.3 Queue and linkage

**Queue.** 251 rows were queued for adjudication:

| Consequence | Queued |
|---|---|
| HIGH | 104 of 120 |
| MEDIUM | 124 of 216 |
| LOW | 23 of 182 |

All 34 HIGH-consequence agreement rows were queued: 3 AGREE and 31 AGREE_STATUS_DIFF.

**Linkage.** 289 rows are cited by at least one adjudication record. That is all 251 queued rows plus 38 rows outside the queue. Of the 289, 252 are cited by one record and 37 by two or more. The other 229 rows are cited by no record.

The linkage field records citation, not adjudication. The tooling does not distinguish a record that adjudicates a row from one that only cites it, as REV-3 noted.

*How computed (§4.1–§4.3):*
- Rows of the published crosswalk table counted by `domain`, `relation`, `consequence` and `adjudication_needed`.
- "Cited by a record" means the row's ID appears in the `xw_ids` field of at least one published adjudication record.

### 4.4 Quotation triage

| Body | Checked | Not found | Defects | Root causes or other result |
|---|---|---|---|---|
| Gemini (current-authority quotations) | 12,874 | 583 | 37 defect spans: 6.3% of not-found, 0.29% of checked | 9 root causes |
| Crew A (triaged spans) | 175 | — | 5 defective (2.9%) | 0 fabricated; attribution sample flagged 2 of 58 |

The other 546 Gemini not-found results were triaged as non-defects. Phase I also reported four Gemini attribution clusters (CONTRADICTION_ATTRIBUTION) touching about 66 downstream loci. Those loci are attribution errors, not quotation errors, and lie outside the quotation sweep.

### 4.5 Crosswalk errata and uncited rows

**Crosswalk errata** found in adjudication:
- RC-XW-CLAIM-008: label (B08).
- RC-XW-ORD-020: misreads Gemini's position (B07).
- RC-XW-ROM-020: its "not found" is wrong (B07).
- RC-XW-ROSTER-011: off by one spine (B13).

**Uncited rows with dispositions:**
- REV-3 amended three uncited rows: RC-XW-LIT-040 (MEDIUM), RC-XW-SRC-009 (LOW) and RC-XW-LIT-051 (LOW). They are carried as dispositions (§7.2).
- Five uncited rows were assigned for verification at authorship: RC-XW-LIT-038, RC-XW-SRC-024, RC-XW-SRC-049, RC-XW-CLAIM-046 and RC-XW-CLAIM-063. The synthesis authors checked them at source and cite them as "verified at authorship":
  - RC-XW-LIT-038 (integrated synthesis): the contrast does not hold, because Nagi says ママ (V08_5 [s023:p0030]);
  - RC-XW-SRC-024 and RC-XW-CLAIM-046 (narration synthesis, slip #15): part (a) is doubtful and part (b) holds;
  - RC-XW-SRC-049 (narration synthesis): the early-summer setting of an SSS story strains V01's July start;
  - RC-XW-CLAIM-063 (narration synthesis and errata): the slips marked "verified" hold. The rest of the slip register was not re-verified.

## 5. Phase II: adjudication

### 5.1 Design

**Packets.** A packet builder grouped the 251 queued rows and 13 agreement checks into 22 bundles of 4–12 neutral questions: 193 questions in all. Each question produced one record.

**Stage 1.** Each bundle adjudicator answered from the admitted source only, with a confidence level, and froze the answers.

**Stage 2.** The adjudicator then read the three bodies' positions. For each record it set out:
- a final formulation and evidentiary status;
- a transition code for each body: PRESERVE, STRENGTHEN, REVISE, DOWNGRADE, REJECT, OPEN or n/a;
- the exposure effect;
- whether the record is a new finding, that is, a finding none of the three bodies stated.

**Stage-1 confidence:** HIGH 148, MODERATE 41, LOW 4. This comes from the adjudicators' merged Stage-1 output.

### 5.2 Exposure effect and new findings

| Exposure effect | Meaning | Records |
|---|---|---|
| UNCHANGED | The Stage-2 conclusion equals the frozen Stage-1 answer | 102 |
| REFINED | Stage 2 narrowed, qualified or extended Stage 1 without reversing it | 84 |
| CHANGED | Stage 2 substantively altered a Stage-1 conclusion after exposure | 7 |

The seven CHANGED records are RC-ADJ-B02-07, B08-05, B14-03, B14-11, B19-05, B19-07 and B19-11.

RC-ADJ-B13-03 is published as REFINED. Under the coordinator's disposition of REV-2's flag, its Konuki premise counts as CHANGED (§7.3).

68 of the 193 records are new findings.

### 5.3 Transitions by body

| Body | PRESERVE | STRENGTHEN | REVISE | DOWNGRADE | REJECT | OPEN | n/a | Assessed | Corrected (REVISE+DOWNGRADE+REJECT) | Of which DOWNGRADE+REJECT |
|---|---|---|---|---|---|---|---|---|---|---|
| Gemini | 34 | 0 | 115 | 18 | 20 | 0 | 6 | 187 | 153 (81.8%) | 38 (20.3%) |
| Crew A | 88 | 8 | 76 | 0 | 4 | 0 | 17 | 176 | 80 (45.5%) | 4 (2.3%) |
| Crew B | 77 | 4 | 13 | 4 | 0 | 0 | 95 | 98 | 17 (17.3%) | 4 (4.1%) |

*How computed:*
- Each body's transition field was counted over the 193 published adjudication records.
- "Assessed" excludes n/a. Percentages are of assessed records.
- The Crew A code of RC-ADJ-B12-06 is counted as amended by REV-2, from REJECT to REVISE (§7.2). The published table applies it as a field edit (`formulation_source`: `field_edits transitions.crew_a`). Without the amendment, Crew A's counts would be REVISE 75 and REJECT 5. The corrected total, 80, is the same either way.

### 5.4 Gemini and Crew A on the same records

Both bodies were assessed on 171 records.

| Outcome | Records |
|---|---|
| Gemini corrected, Crew A stands | 79 |
| Crew A corrected, Gemini stands | 18 |
| Both corrected | 59 |
| Both stand | 15 |

Within these:
- Gemini was downgraded or rejected while Crew A stood in 25 records.
- Crew A was rejected while Gemini stood in 0 records.

Of the other 22 records, 16 were assessed for Gemini only, 5 for Crew A only, and 1 for neither.

*How computed:*
- "Stands" means PRESERVE or STRENGTHEN.
- "Corrected" means REVISE, DOWNGRADE or REJECT.

### 5.5 Bundles

| Bundle | Subject | Records | New findings | UNCHANGED / REFINED / CHANGED | Gemini corrected / assessed | Crew A corrected / assessed |
|---|---|---|---|---|---|---|
| B01 | Yanami Anna and Nukumizu Kazuhiko, V08.5–V09 | 12 | 6 | 9 / 3 / 0 | 10 / 10 | 4 / 10 |
| B02 | Yanami Anna and Nukumizu Kazuhiko, V01–V08; the Yanami household | 12 | 6 | 2 / 9 / 1 | 10 / 12 | 5 / 12 |
| B03 | Basori Tiara and Nukumizu Kazuhiko: confession, reply and deferral, V08–V09 and bonus stories | 9 | 2 | 4 / 5 / 0 | 9 / 9 | 3 / 9 |
| B04 | Sakurai Hiroto, Houkobaru Hibari and Mizushima Koharu (V09): events, speech and the adults | 8 | 2 | 7 / 1 / 0 | 7 / 8 | 1 / 6 |
| B05 | Sakurai, Houkobaru and Mizushima (V09): the night in the hut, the declaration line, the closing section, and the narrator's access | 4 | 2 | 1 / 3 / 0 | 4 / 4 | 2 / 4 |
| B06 | Nukumizu Kaju | 12 | 5 | 7 / 5 / 0 | 10 / 12 | 7 / 11 |
| B07 | Komari Chika, with Yakishio Lemon in V06 s023: feelings and signals | 8 | 2 | 4 / 4 / 0 | 8 / 8 | 3 / 8 |
| B08 | Komari Chika: conduct, plans, club and speech | 8 | 2 | 6 / 1 / 1 | 6 / 7 | 1 / 8 |
| B09 | Yakishio Lemon | 10 | 2 | 4 / 6 / 0 | 7 / 9 | 4 / 9 |
| B10 | Shikiya Yumeko; the student-council events of V04 and V08 | 8 | 1 | 5 / 3 / 0 | 7 / 8 | 3 / 8 |
| B11 | Shiratama Riko | 10 | 3 | 8 / 2 / 0 | 6 / 10 | 6 / 10 |
| B12 | Supporting cast and adults | 7 | 3 | 1 / 6 / 0 | 7 / 7 | 2 / 5 |
| B13 | Qualification I: criteria and student subjects | 12 | 2 | 10 / 2 / 0 | 5 / 12 | 11 / 12 |
| B14 | Qualification II: adults, minor figures, records and modelling readiness | 11 | 3 | 7 / 2 / 2 | 10 / 11 | 8 / 11 |
| B15 | Narration and focalization | 8 | 3 | 1 / 7 / 0 | 5 / 7 | 4 / 8 |
| B16 | Literary patterns: endings, comedy, the 負けヒロイン label, self-image, privacy, serial form | 6 | 4 | 1 / 5 / 0 | 6 / 6 | 5 / 6 |
| B17 | Disclosure, withheld information and embedded texts | 6 | 4 | 2 / 4 / 0 | 6 / 6 | 1 / 6 |
| B18 | Corpus sweep III: self-reference, register, dialect and lexical censuses | 10 | 3 | 7 / 3 / 0 | 9 / 10 | 3 / 6 |
| B19 | Source witnesses, illustrations, continuity and calendar | 11 | 5 | 6 / 2 / 3 | 7 / 10 | 4 / 9 |
| B20 | Opened threads, the state at the end of V09, and two method questions | 8 | 3 | 4 / 4 / 0 | 7 / 8 | 0 / 6 |
| B21 | Corpus sweep I: interior access | 6 | 3 | 4 / 2 / 0 | 2 / 6 | 3 / 6 |
| B22 | Corpus sweep II: declarations, forms of address and first occurrences | 7 | 2 | 2 / 5 / 0 | 5 / 7 | 0 / 6 |
| **Total** | | **193** | **68** | **102 / 84 / 7** | **153 / 187** | **80 / 176** |

*How computed:*
- Records of the published adjudication table grouped by `bundle`.
- Bundle subjects come from the packet index.
- Each bundle's record count equals its question count.

### 5.6 Cross-references

The records cite:
- 34 distinct Crew B records;
- 65 distinct Crew A cross-unit records (`CA-DX`).

63 records draw on crosswalk rows from more than one domain; 130 draw on one domain only.

*How computed:* distinct IDs in the `crew_b_ids` and `crew_a_ids` fields, and distinct domains of each record's `xw_ids`.

## 6. Phase III: qualification

### 6.1 Outcomes

QA-01 assessed all 72 roster subjects against the Bundle B13 and B14 records. D-05 adopted its decisions, subject to the Phase IV amendments.

| Outcome | Subjects |
|---|---|
| QUALIFIED_MONOGRAPH | 17 |
| QUALIFIED_NARROW_SCOPE | 4 |
| DEFERRED (ledger: DEFERRED_EVIDENCE) | 14 |
| NOT_ASSESSED (not recorded as a ledger outcome) | 37 |

**Monograph subjects (21).**
- *Full monographs (17):* Nukumizu Kazuhiko, Yanami Anna, Yakishio Lemon, Komari Chika, Nukumizu Kaju, Shikiya Yumeko, Basori Tiara, Shiratama Riko, Houkobaru Hibari, Sakurai Hiroto, Tsukinoki Koto, Asagumo Chihaya, Mizushima Koharu, Gondou Asami, Amanatsu Konami, Konuki Sayo and Himemiya Karen.
- *Narrow scope (4):* Tamaki Shintarou, Ayano Mitsuki and Koikawa Tsukushi, whose monographs are narrowed in place, and Hakamada Sousuke, who receives a new narrow-scope monograph.

The 20 subjects of the existing monographs all remain monograph subjects.

**Deferred (14):** Tanaka Yuuji; Shiratama (Tanaka) Minori; Kurata Ritsuko; Niina Sanae; Tachibana Satoshi; Komari Susumu; Komari Hina; Yakishio Yuuko; Yakishio Nagi; Houkobaru Natsumi; Houkobaru Hibari's father; Sakurai Hiroto's father; Basori Takashi; Hakamada Mikoto.

**Ledger state.** In the character-state ledger, the 21 monograph subjects are COMPLETE_AT_BOUNDARY since their acceptance on 2026-12-06 (§8.2). Under D-05 they were held at REASSESS_AFTER_REVISION until then.

### 6.2 Transitions against the prior positions

| Subject set | Gemini | Crew A |
|---|---|---|
| All 72 | REVISE 49, DOWNGRADE 3, REJECT 1, PRESERVE 3, n/a 16 | REVISE 30, REJECT 10, PRESERVE 9, STRENGTHEN 4, n/a 19 |
| The 21 monograph subjects | REVISE 17, DOWNGRADE 3, REJECT 1 | PRESERVE 7, STRENGTHEN 4, REJECT 10 |

The prior positions for the 21 monograph subjects were:

| Body | Prior position | Subjects |
|---|---|---|
| Gemini | COMPLETE_AT_BOUNDARY | 20 |
| Gemini | DEFERRED_EVIDENCE | 1 (Hakamada Sousuke) |
| Crew A | QUALIFIED_PENDING | 11 |
| Crew A | DEFERRED_EVIDENCE | 9 |
| Crew A | NOT_QUALIFIED_AT_BOUNDARY | 1 (Koikawa Tsukushi) |

What the transitions mean:

**Gemini**
- REVISE (17): the subject stays qualified, but the monograph needs revision before it is complete.
- DOWNGRADE (3): Tamaki, Ayano and Koikawa, narrowed in scope.
- REJECT (1): Gemini's deferral of Hakamada Sousuke.

**Crew A**
- PRESERVE or STRENGTHEN (11): its 11 pending qualifications are confirmed.
- REJECT (10): its 9 deferrals and its 1 not-qualified finding among the 21 do not stand.

*How computed:*
- Rows of the published qualification table, counted on the leading code of `transition_gemini` and `transition_crew_a`.
- Priors come from `prior_gemini` and `prior_crew_a`.

### 6.3 Divergences resolved

QA-01 resolved these divergences among the bundle recommendations and the two bodies:
- **Amanatsu Konami and Konuki Sayo:** full monograph qualification. The B13 recommendation had been narrow scope.
- **Shiratama Riko:** full monograph qualification, with limited model coverage. Crew A had proposed narrow scope.
- **Niina Sanae, Hakamada Mikoto and the two fathers:** DEFERRED.

### 6.4 Model coverage

All ten subjects of Gemini's reconstruction models keep model coverage, within the limits below. Coverage is stated in words, with no label or grade.

| Subject | What a model may cover |
|---|---|
| Nukumizu Kazuhiko | His state at the end of BW_V09, with time-indexed earlier states. It abstains on his unarticulated romantic preference. |
| Yanami Anna | Her state at the end of BW_V09. It abstains on her directed romantic interior toward Nukumizu. |
| Komari Chika | Her state at the end of BW_V09. It abstains on romantic attachment. |
| Nukumizu Kaju | Her state at the end of BW_V09. The romantic-axis label is lowered to a hypothesis with a rival. |
| Basori Tiara | Her state at the end of BW_V09. It abstains on the motive of her V09 gestures. |
| Houkobaru Hibari | Her state at the end of BW_V09, indexed by state: a public-role state through V08, then the V09 state. |
| Sakurai Hiroto | His state at the end of BW_V09. Evidence for V04–V07 is thin. |
| Yakishio Lemon | One fixed state, V08.5, her latest well-evidenced state. A label at BW_V09 requires declared extrapolation. |
| Shikiya Yumeko | Limited to conduct and voice. It abstains on inner states after V01. |
| Shiratama Riko | Limited to conduct and voice, at her V07–V09 state. |
| Tsukinoki Koto | The evidence would support a model fixed at her V06 graduation. No model was created: D-05 records this as an observation for a future, separately authorised modelling assignment. |
| The other 10 monograph subjects | Not assessed for modelling. No model exists or is planned in this reconciliation. |

No validation record contains an out-of-sample test (RC-ADJ-B20-08). Every `_V2` model therefore needs fresh validation, and the predecessor validation records do not carry over.

*How computed:* the `model_coverage` field of the published qualification table, restated in plain words.

## 7. Phase IV: freeze review, amendments and post-freeze corrections

### 7.1 Reviewer verdicts

| Reviewer | Bundles | Records | Reviewed | CONFIRM | AMEND | FLAG | Not sampled |
|---|---|---|---|---|---|---|---|
| REV-1 | B01–B07 | 65 | 55 | 44 | 10 | 1 | 10 |
| REV-2 | B08–B14 | 66 | 41 | 30 | 10 | 1 | 25 |
| REV-3 | B15–B22 | 62 | 56 | 43 | 13, plus 3 crosswalk-row amendments | 0 | 6 |
| **Total** | | **193** | **152** | **117** | **33 + 3** | **2** | **41** |

In total there were 155 reviews: 117 CONFIRM, 36 AMEND and 2 FLAG. No reviewer overturned a record.

*How computed:* the `freeze_review` field of the published adjudication table, plus the freeze review files for the three crosswalk rows.

### 7.2 The amendments (34 to records, 3 to crosswalk rows)

There are 37 amendments in total:
- **34 to adjudication records:** the 33 AMEND verdicts, plus REV-1's flag on RC-ADJ-B03-08, which was resolved by modification under D-04a.
- **3 to crosswalk rows:** RC-XW-LIT-040 (MEDIUM), RC-XW-SRC-009 (LOW) and RC-XW-LIT-051 (LOW).

The 34 record amendments break down by severity as HIGH 2, MEDIUM 10 and LOW 22.

**HIGH 1: RC-ADJ-B05-02 (REV-1).** This rewrites the record's account of one V09 night scene. The amended text states only what is narrated, the locators, and the point at which the narration breaks off. It does not characterise what follows (D-04). It also corrects the stated cause of a physical reaction to the cause the narration gives.

**HIGH 2: RC-ADJ-B13-10 (REV-2).** Ayano Mitsuki does have sparse, momentary interior access in V02 [s035], for example V02 [s035:p0221]. The record's earlier "no interior" position is therefore contradicted. Ayano's status changes, Gemini's element is preserved, and Crew A's transition becomes REVISE. The narrow-scope basis stands.

**Field-level amendments to transitions:**
- RC-ADJ-B05-02: the Crew A note.
- RC-ADJ-B10-02: the Gemini note.
- RC-ADJ-B12-06: the Crew A code, REJECT → REVISE. Crew A's "never threatened" holds after V02 and fails only within V02.
- RC-ADJ-B13-10: both notes.

### 7.3 Flags

- **RC-ADJ-B03-08 (REV-1): MODIFY under D-04a.** The record now describes the scene at a functional level and ranks no motive.
- **RC-ADJ-B13-03 (REV-2): ACCEPT.** The Stage-1 premise that Konuki Sayo has no focal access is superseded by a Konuki-focal intermission at V01 [s027]. Under the strict convention, the exposure effect for that element counts as CHANGED. No record may state that Konuki has no focal access. QA-01's decision already reflects the focal access.

### 7.4 The freeze-table defect and its consolidation

The freeze-table builder copied each amendment's text verbatim into the frozen final-formulation field. For amended records, that field therefore held an edit instruction or a fragment rather than a complete formulation.

The coordinator did not edit the hashed freeze files; their 12 hashes are unchanged. Authors were instructed to read the Phase II formulation together with the amendment.

CONS-01 then wrote one consolidated formulation for each of the 37 amendments, all with status OK:

| Amendment form | Adjudication records | Crosswalk rows |
|---|---|---|
| Edit instruction applied to the Phase II text | 21 | 0 |
| Component replacement | 7 | 0 |
| Full replacement | 6 | 3 |

**D-06 citation forms.** Authors cited amended records in three forms, all accepted:
- "RC-ADJ-Bxx-yy (as amended by REV-n)";
- "RC-ADJ-Bxx-yy (amended)";
- "RC-REV-Bxx-yy", meaning the Phase IV reviewer amendment to RC-ADJ-Bxx-yy.

In the published table the final formulation is the amended text, and `formulation_source` records where each formulation came from:

| `formulation_source` | Records | Notes |
|---|---|---|
| phase_ii | 148 | |
| consolidated | 31 | |
| amended | 1 | RC-ADJ-B13-03, whose text equals the Phase II text |
| phase_ii with a post-freeze correction | 10 | RC-ADJ-B03-03, B09-10, B11-09, B12-05, B13-06, B17-04, B18-06, B19-06, B22-02, B22-03 |
| consolidated with a post-freeze correction | 3 | RC-ADJ-B01-07, B13-10, B22-07 |

### 7.5 Post-freeze corrections

Twenty-one corrections were made after the freeze: PFC-01 to PFC-10 before Phase VI, and PFC-11 to PFC-21 in the Phase VI corrections. Each rests on a source check by at least two participants; PFC-02 is the consequence of PFC-01 and rests on its check. Fifteen correct the adjudication table (PFC-01 to PFC-05, PFC-11 to PFC-18, PFC-20 and PFC-21); six correct the qualification table (PFC-06 to PFC-10 and PFC-19). PFC-21 supersedes PFC-05: both stay in the register, and the publisher applies corrections to the same field in register order. They are applied only in the published tables; the frozen working files stay byte-identical.

| PFC | Record and field | Correction | Basis and participants |
|---|---|---|---|
| PFC-01 | RC-ADJ-B22-02, final formulation | The claim that Tiara objects to being addressed as 天愛星さん "only to him" is unsupported. She makes the objection to him straight after his own spoken use in 16 of 17 instances, and in the playful variant. The V06 instance is narrated as her answer to Hibari, following Nukumizu's third-person use (V06 [s033:p0086–p0089]). Her only other objection addressed to someone else is the public-assembly rebuke of Shikiya (V08 [s035:p0005]). | Dissent upheld. Raised by S03 and M05; adjudicated by FI-05; independently found by SR-02. |
| PFC-02 | RC-ADJ-B22-03, final formulation | The rider is qualified as a consequence of PFC-01. The 18-of-19 count stands. | FI-05 |
| PFC-03, PFC-04 | RC-ADJ-B19-06, final formulation and key locators | Locator one paragraph early. BW_V08 [s002:p0122] becomes BW_V08 [s002:p0123]. Substance unchanged. | Found independently by S01, L01, L02 and ERR-01 |
| PFC-05 | RC-ADJ-B18-06, final formulation | Census restated in passages and voicings, on the premise that two lines were said in unison. Excluding the two echo questions (V01 [s030:p0130]; V02 [s033:p0083]) leaves 51 passages. Superseded by PFC-21, which corrects the premise. | SR-04 found that the per-speaker table summed to 54; S04 recounted independently |
| PFC-06 | Qualification decision for Gondou Asami, scope note | Her Mikawa dialect is largely absent from her focal thought, with one exception found by a pattern search: an unquoted focal line with じゃんね at V04 [s017:p0048]. | M10's freeze dissent (a), upheld by FI-10 at source |
| PFC-07 | Qualification decision for Yakishio Lemon, basis | The focal coda is V08_5 [s013:p0046–p0058], the Yakishio-focal close of the chapter that opens at V08_5 s011. The earlier locator named a section narrated in the first person throughout. | Flagged by the model builder R02a; checked at source by the coordinator |
| PFC-08, PFC-09 | Qualification decision for Ayano Mitsuki, scope note and basis | "Sparse solo interiority" is restated as: no Ayano-focal section, and momentary free indirect access inside the third-person V02 schoolyard passage at V02 [s035:p0212], [s035:p0221] and [s035:p0224–p0227] (RC-ADJ-B13-10 as amended). | Raised by M11; FI-11 ruling 1, at source |
| PFC-10 | Qualification decision for Himemiya Karen, basis | Her offer of friendship (V03 [s018:p0081]) is addressed to Nukumizu Kazuhiko on a two-person walk, together with Hakamada Sousuke; まとめて takes up his remark at V03 [s018:p0080]. Komari Chika is absent from the section, so the earlier gloss naming her is withdrawn. | Raised by M11; FI-11 ruling 2, at source |
| PFC-11 | RC-ADJ-B09-10, final formulation | Locator: Yakishio's murmured line to Nukumizu is at V08_5 [s036:p0119]. The earlier locator pointed to V09 [s027:p0119], a different line. Substance unchanged. | Found by VI-A8; checked at source by FX-A9 |
| PFC-12 | RC-ADJ-B01-07, final formulation | Tiara's two feeding gestures are on spine s035: the spoon at V09 [s035:p0077–p0078], intercepted at [s035:p0081], and the lozenge at [s035:p0237–p0243]. The earlier locators pointed to spine s029, and the section label was in Crew A form. Substance unchanged. | Raised by VI-A1; checked at source by FX-A9 |
| PFC-13 | RC-ADJ-B22-07, final formulation | The narration's 嫉妬 labels that turn to envy of another girl are at V06 [s029:p0051] and V07 [s017:p0384]. V09 [s029:p0682] carries only the narration's denial of any claim on him. | Raised by VI-A1; checked at source by FX-A9 |
| PFC-14 | RC-ADJ-B12-05, final formulation | The gloss on Koto's line after Shikiya's kiss is withdrawn. Her reaction to the kiss is shock and protest (V04 [s028:p0161–p0166]); the exchange that follows is a gag (V04 [s028:p0168–p0171]). The quotation is withheld by a publication redaction (§7.6). | Raised by VI-A3 at source; checked at source by FX-A9 |
| PFC-15 | RC-ADJ-B11-09, final formulation | The eight uses of 和彦さん alone with Nukumizu and the two lines that justify them are V08_5 [s024] loci (V08_5 [s024:p0150]–[p0285]). The earlier labels pointed to V09 [s017]. Counts unchanged. | Raised by VI-A3; checked at source by FX-A9 |
| PFC-16 | RC-ADJ-B17-04, final formulation | Item (3) loci are V08_5 [s045:p0298], [s045:p0304], [s045:p0316] and [s045:p0321]; item (4) loci are V03 [s038:p0023–p0025]. The earlier labels pointed to V05 [s001]. The four item labels are restated in repository form (V09 [s013], V05 [s001], V08_5 [s045], V03 [s038]). | Item (3) raised by VI-A3; items (1), (2) and (4) found and all four checked at source by FX-A9 |
| PFC-17 | RC-ADJ-B13-10, final formulation | V02 [s035:p0206] is removed from Ayano's free indirect loci. It is external narration of action, as PFC-08, PFC-09 and FI-11 ruling 1 already hold. | Raised by VI-A4; checked at source by FX-A9 |
| PFC-18 | RC-ADJ-B13-06, final formulation | "Loneliness" is withdrawn as a constraint. The text shows a club with one active member (V08_5 [s041:p0040–p0041]) and narrates no loneliness of hers, consistent with RC-ADJ-B12-01. | Raised by VI-A4; checked at source by FX-A9 |
| PFC-19 | Qualification decision for Numata Ritsuko, basis | V09 [s025] is mostly external third-person narration with brief Asagumo free indirect lines (V09 [s025:p0158–p0160], [s025:p0177]), not an Asagumo-focal passage. | Raised by VI-A4; checked at source by FX-A9 |
| PFC-20 | RC-ADJ-B03-03, final formulation | The trio and the refusal of stasis are at V09 [s040:p0122–p0123]. The earlier locator pointed to V08_5 [s045:p0122–p0123], a different scene. Substance unchanged. | Raised by FX-A2; checked at source by FX-A9 |
| PFC-21 | RC-ADJ-B18-06, final formulation | Census restated as 53 passages and 54 voicings. Only the V09 line (V09 [s029:p0700]) is double-bracketed, and it counts once for Yanami and once for Koharu; Komari has 3 voicings. V04 [s025:p0187] and [s025:p0188] are two lines said in turn (V04 [s025:p0189]), not a unison. Supersedes PFC-05. | FX-A1 dissent; source check by the coordinator; re-checked by FX-A9 |

### 7.6 Publication redactions

137 spans in the published tables are withheld or reworded: 68 in the crosswalk table, 66 in the adjudication table and 3 in the qualification table. 25 replacements carry the marker `[wording withheld under D-04a]` (one in the extended form `[wording withheld under D-04a; see RC-ADJ-B03-09]`); the other 112 substitute neutral wording. 23 were registered at drafting, 5 during the final content-boundary sweep (§8.5) and 109 in the Phase VI corrections. A further 89 rows change only how locators are presented ("Locator presentation" below): 11 from the Phase VI corrections and 78 from the FX-R8 check of contextual conversions. They are counted separately.

The register also holds five rows that match nothing. They are kept for provenance and are not counted above. The drafting row for RC-ADJ-B03-09 (evidentiary status) targets wording that no longer occurs, because the consolidated formulation replaced that field. Four Phase VI rows (RC-XW-LIT-006, RC-XW-LIT-008 and RC-XW-LIT-036 in the `gemini` column; RC-XW-RECON-015 in the `crew_a` column) were written against converted locators. Those columns are now published unconverted (see "Generation changes" below), so a later row restates each one for the original text, and the restated rows are counted.

Drafting and final sweep (28):

| Basis | Redactions |
|---|---|
| D-07 §6 (third-party wording withheld) | 8 |
| D-04a (framing or motive not restated; includes CONS-01 flags) | 7 |
| D-04 / D-04a (rival not carried forward) | 3 |
| D-07 §2 (vocabulary) | 2 |
| D-07 standard 1 and Addenda 2 and 5 (appearance, clothing and pairing-role wording; final sweep) | 5 |
| D-04 (no presumption of an unstated act) | 1 |
| D-05 (no readiness labels in repository artifacts) | 1 |
| D-08 (no alternative-owner rival) | 1 |

Phase VI corrections (109):

| Basis | Redactions |
|---|---|
| SWEEP Addendum 6 §1 and D-08 (the V09 neck mark: stated as narrated, as a separate item not grouped with other events, with no label of our own and no origin reasoning) | 21 |
| SWEEP Addendum 7 §4 (illustration items: subjects, held objects and printed text only) | 14 |
| SWEEP Addendum 7 §1 (the V09 hut scene in one wording; the plea and the cause phrase cited by locator only) | 13 |
| SWEEP Addendum 7 §2 (garments and garment design of minors outside identification records) | 10 |
| SWEEP Addendum 3 and D-07 standard 1 (a clothing detail in RC-ADJ-B07-08 and RC-XW-ROM-020; functional wording) | 8 |
| SWEEP Addendum 6 §4 (no description of how anyone smells; a remark is cited by locator and function) | 8 |
| D-05 (readiness labels) | 7 |
| The V04 gag (V04 [s028:p0168]–p0171), cited by locator and function only (D-07 §5) | 6 |
| D-07 §2 (vocabulary) | 5 |
| D-07 §2 (vocabulary) in quoted predecessor wording, withheld with the marker (sweep standard 7) | 3 |
| D-07 standard 1 (height and weight of minors) | 3 |
| D-04 (the `V09 [s029]` episode named by its locus, not its setting, and the narrated act stated as narrated; one quoted predecessor label withheld with the marker under D-07 §6) | 3 |
| No global grading (Crew B letter grades) | 2 |
| D-07 standard 1 and Addendum 2 (photos of students; an appearance label) | 2 |
| SWEEP Addendum 6 §2 and §7 (nightwear; a bath named only as a setting) | 2 |
| D-04a (a minor's interior) | 1 |
| SWEEP Addendum 4 (the paper's student popularity poll, named by function) | 1 |

Under D-07, no redaction changes an evidentiary fact, a locator or an adjudicated outcome.

Locator presentation (90): these rows change no wording. They correct how the publisher presented a locator, and each was checked at source with `rc_g2a.py`, `rc_a2g.py` and `rc_ctx.py`. The first three groups (11 rows) come from the Phase VI corrections, the next 78 rows from FX-R8, and the last row from VI-R9.

| Change | Rows |
|---|---|
| A token already in repository form, published without the `[Crew A form]` mark (RC-ADJ-B10-07, 2 rows; RC-XW-RECON-012, whose second Gemini-numbered locator had also been converted as if it were Crew A's) | 3 |
| Crew B's own locators, published as written and labelled `[Crew B form]`; some had been converted as if they were Crew A's (RC-XW-FIDG-018, RC-ADJ-B14-06) | 2 |
| RC-ADJ-B07-06: a doubled key removed in two places (1 row); six Crew A-form `V09 s039` paragraphs restored to `V09` after the running context had read them under another key (5 rows) | 6 |
| FX-R8: a Crew A locator that the running context had read under another key or spine, restored (13 records, 8 rows in RC-ADJ-B12-01); this group includes one bare locator in RC-ADJ-B15-04, converted once the cell's volume was read | 26 |
| FX-R8: a question window that runs past the last paragraph of its spine, published to that paragraph instead of `(end unmapped)` (15 records) | 17 |
| FX-R8: a Crew A spine label or range end that the publisher did not read and had left unconverted and unmarked (8 records) | 15 |
| FX-R8: a range that ends in an image-only spine and had been half-converted, now published whole in Crew A form with the mark (RC-ADJ-B12-05, 3 rows, one of whose ends had been converted under another key; RC-ADJ-B20-01) | 4 |
| FX-R8: another body's locator that had been converted as if it were Crew A's, now published as written: Gemini's own (RC-ADJ-B11-09, RC-ADJ-B21-03), Gemini's and Crew B's (RC-ADJ-B14-04) and a working packet's (RC-ADJ-B05-02). Also locators that the text labels as Crew A's, kept as written and marked: RC-ADJ-B03-08 (which also loses a doubled key), RC-ADJ-B05-02, and RC-XW-CLAIM-036, RC-XW-CLAIM-040, RC-XW-CLAIM-046 and RC-XW-LANG-009, where the Gemini side is also published as written | 10 |
| FX-R8: the six `transition_*` locators of the qualification table, recorded in the 0-based working form, published in repository form (Amanatsu Konami 2, Hakamada Sousuke 2, Shiratama Minori 1, Yakishio Yuuko 1) | 6 |
| VI-R9: a Crew A paragraph written back by a redaction replacement after conversion (RC-ADJ-B03-08) | 1 |

**Contextual conversions (FX-R8).** The publisher converts a locator that lacks its own volume key or spine (a bare paragraph, a bare spine, or a spine and paragraph) under the key and spine last named in the same text. Failing that, it uses the record's key locators or the preceding field. That context can cross volumes. FX-R8 replayed the publisher with every conversion logged; the replay's tables are byte-identical to the published ones. It then checked all 1,222 contextual conversions in the published tables: 1,110 in the adjudication table (6 of them by the nearest-key rule), 74 in the qualification table and 38 in the crosswalk table.
- 715 were accepted because the record's own key locators cover the same volume, spine and paragraph, with no other volume, repository-form token or other body's locator in between. A sample of 30 of these was checked at source and found correct.
- The other 507 were checked at source with `rc_ctx.py`.
- 41 were wrong; 14 of these had already been corrected by the Phase VI rows. 17 converted only the start of a window that runs past its spine. One range end lies in an image-only spine and cannot be mapped. 11 were read under the wrong key but map to the same repository spine, so their output is correct.

The check also covered 118 locators that carry their own key but stand near another body's name, the 34 tokens the publisher left unconverted, and text it does not read as a locator. It found:
- 13 locators that quote another body or are labelled as Crew A's, converted as if they were Crew A's;
- 15 Crew A spine labels and range ends left unconverted and unmarked;
- three further ranges that end in an image-only spine;
- among the unconverted tokens, one that can be converted once its cell's volume is read, and one that belongs to Gemini's own quoted range.

The 78 FX-R8 rows correct the other 27 wrong conversions, the 17 windows, the unmappable range end, every item in the list above and the six transition locators. Each corrected locator was obtained with `rc_a2g.py` and checked at source; none was converted by arithmetic. A window that runs past its spine is published to the spine's last paragraph, which covers the same text.

**Generation changes.** Since Phase VI the publisher also:
- removes 54 citations of unpublished working files from the qualification table (17 in Gemini transition notes, 37 in the scope notes of subjects with no recorded outcome);
- appends the acceptance outcome to the reconciled outcome of the 21 qualified subjects ("accepted 2026-12-06, now COMPLETE_AT_BOUNDARY"), leaving the Phase III decision text otherwise unchanged (§10.7);
- flags readiness labels, letter grades and the reconciliation's working-directory names in all three tables. Its final scan reports none;
- publishes the crosswalk table's `characters` column last, after `adjudicated_in` and `notes`. That column is never empty (`[]` when no character is named), so no row ends in an empty field. Rows whose `adjudicated_in` or `notes` is empty had ended in trailing tabs, which the repository audit's whitespace check rejects. Each row keeps its 12 fields and its empty fields, and every row parses to the same values by column name;
- publishes the crosswalk table's `gemini` and `crew_a` columns without locator conversion. They reproduce each crew's own locators: Gemini's in the repository form, Crew A's in its original 0-based form. Where a crosswalk author gave an equivalent, both forms appear. Earlier builds converted these two columns as if every locator in them were Crew A's, which could shift a Gemini locator by one spine (for example the V02 plate in RC-XW-LIT-006);
- in all other text columns, reads a Crew A locator written with a space after its key as one locator. It also converts a remaining spine or spine-and-paragraph token when the key named nearest before it in the same cell maps it in the locator crosswalk; a bare spine is converted only when that mapping is unique. This converted 7 tokens (RC-ADJ-B07-07 and RC-ADJ-B15-05) and removed a doubled key in four places (RC-ADJ-B07-03, RC-ADJ-B07-06 and RC-ADJ-B07-07). Two further doubled keys in RC-ADJ-B07-06 come from a source form that this rule does not read; a register row removes them ("Locator presentation" above). The publisher's scan counts marks before the register is applied. On that count, tokens marked `[Crew A form]` fall from 33 to 26 in the adjudication table and from 53 to 8 in the crosswalk table, where 45 of the 53 were in the two provenance columns.

**The mark as published.** The locator-presentation rows then change those 34 marks. The Phase VI rows remove 12:
- 5 on tokens already in repository form (RC-ADJ-B10-07, RC-XW-RECON-012);
- 7 on Crew B's own locators, which are labelled `[Crew B form]` instead, once after the list in RC-XW-FIDG-018 and once in RC-ADJ-B14-06. These are the only two `[Crew B form]` labels in the tables.

The FX-R8 rows remove 2 marks and add 8:
- they remove the mark from the bare locator in RC-ADJ-B15-04, now converted, and from the start of Gemini's own range in RC-ADJ-B21-03, now quoted as written;
- they add 1 on a range in RC-ADJ-B12-05 that ends in an image-only spine and had been half-converted under another key;
- they add 7 on locators that the text labels as Crew A's (RC-ADJ-B03-08; RC-ADJ-B05-02, twice; RC-XW-CLAIM-036, RC-XW-CLAIM-040, RC-XW-CLAIM-046 and RC-XW-LANG-009).

Three other half-converted ranges keep one mark each, now on the whole range.

The published tables carry 28 `[Crew A form]` marks, 24 in the adjudication table and 4 in the crosswalk table:
- 15 are Crew A locators that cannot be converted unambiguously: illustration plates with no paragraph mapping, ranges that end in an image-only spine, and spines without a unique mapping;
- 7 are Crew A locators that the text labels as Crew A's to state the one-spine offset from Gemini's numbering. Converted, the comparison would read as false;
- 6 are bare locators with no volume key, some in Gemini's own form, which the adjudication notes may quote. For these the mark means only that the token was not converted.

The crosswalk table's 4 marks are in its `notes` column; its provenance columns keep each crew's own form unmarked. The qualification table carries no marks.

**Columns published as recorded.** As before Phase VI, the following columns pass through without locator conversion. Redaction still applies to them, and in the qualification table so does the removal of working-file citations.
- Adjudication table: the identifier, bundle, transition, exposure, new-finding, freeze-review and formulation-source columns; none holds a locator.
- Crosswalk table: the identifier, domain, relation, consequence, character and status columns; none holds a locator.
- Qualification table: the subject, slug and reference columns, the reconciled outcome (with the acceptance suffix), and the `prior_gemini`, `prior_crew_a`, `transition_gemini` and `transition_crew_a` columns. The `prior_*` columns quote each body's recorded position and hold no locators. The `transition_*` columns record the reconciliation's ruling on that position. Their six locators, in four subject rows (Amanatsu Konami, Hakamada Sousuke, Shiratama Minori, Yakishio Yuuko), were recorded in the 0-based working form, including the three in `transition_gemini`. Six locator-presentation rows publish them in repository form ("Locator presentation" above).

*How computed:* rows of the publication redaction register grouped by target table, stage and basis, with the 90 locator-presentation rows grouped apart; the marker count is the number of replacements containing it; applied counts from the publisher's scan, which applies each counted row and each locator-presentation row exactly once and the five uncounted rows noted above not at all; marks before redaction from the publisher's scan; marks and labels as published counted in the generated tables; the six working-form locators found by reading the four qualification columns and checked with `rc_a2g.py`; contextual conversions counted and classified from the instrumented replay, each correction checked with `rc_a2g.py` and `rc_ctx.py`.

### 7.7 Systemic findings of the reviewers

**REV-1**
- D-04 had to be applied retroactively to records written before it existed, and its scope needed the D-04a clarification.
- Some records state intent as observation.
- Exclusivity wording ("only", "never") outruns the sweep behind it.
- Related records were not always consistent with one another.

**REV-2**
- Absence claims inherit the limits of the search filter that produced them.
- Attribution otherwise held up in its sample.
- It found one clear blind spot shared by Crew A and the adjudicator: Ayano's interior (RC-ADJ-B13-10). It found a second gap at B13 Stage 1: the missed Konuki-focal section.

**REV-3**
- It found three contradictory record pairs:
  - RC-ADJ-B15-08 / B22-06;
  - RC-ADJ-B16-03 / B16-04;
  - RC-ADJ-B20-06 / B17-03.

  In two of the three pairs, the record that failed was the one favouring Crew A.
- Crosswalk notes propagate into records unchecked.
- Speaker presence is not always checked.
- Small samples are extrapolated.

## 8. Phase V: products

### 8.1 Artifacts and routes (D-02)

Paths are relative to `series/makeine/`.

| Artifact class | Route | Phase V output |
|---|---|---|
| 16 readings | Untouched. Corrected through a new errata artifact. | `audits/MAKEINE_PR777_RECONCILIATION/MAKEINE_NOVEL_READING_ERRATA.md` (ERR-01). See the errata note below. |
| Checkpoints, completion audit, preparation receipt, bootstrap manifest | Untouched. Corrections recorded in the errata artifact. | Covered by the same errata artifact |
| Crew A package | Untouched | `audits/MAKEINE_PR777_CREW_A_INDEPENDENT_READING/`, unchanged |
| 5 cumulative ledgers and the source register | Targeted edits that preserve prior formulations, with transition codes. D-07 content-boundary wording pass. | L01: claim and disclosure ledger, evidence locator index, source register. L02: character-state, relationship, and narrative and language ledgers. D04-L: content-boundary sweep of the ledgers. |
| 20 existing monographs | Revised in place: same path, version bump, revision record, and an acceptance record with separate self-containment and fidelity results | `characters/<subject>/MAKEINE_<SUBJECT>_NOVEL_V09_CHARACTER_MONOGRAPH.md`, revised by M01–M12. Tamaki, Ayano and Koikawa are narrowed in scope. |
| Newly qualified subject | New monograph at the architecture path | `characters/hakamada-sousuke/MAKEINE_HAKAMADA_SOUSUKE_NOVEL_V09_CHARACTER_MONOGRAPH.md` (M12) |
| 3 domain syntheses and the integrated synthesis | Attributable `_V2` successors. Each predecessor receives a front-matter-only supersession edit. | `synthesis/…_SYNTHESIS_V2.md`, four files (S01–S04) |
| 10 reconstruction models | `_V2` successors where materially affected | `reconstruction/…_RECONSTRUCTION_MODEL_V2.md`. All ten written: Basori Tiara, Houkobaru Hibari, Komari Chika, Nukumizu Kaju, Nukumizu Kazuhiko, Yakishio Lemon and Yanami Anna by R01a–R02b; Sakurai Hiroto by R03a; Shikiya Yumeko and Shiratama Riko by R03b. Each predecessor received a front-matter-only supersession edit. |
| 10 validation records | Preserved as historical validation of the predecessor models. New `_V2` validation records for the successor models. | Ten `_V2` validation records by ten fresh validators (§8.3). Each predecessor record received a front-matter-only supersession edit pointing to its successor. |
| Reconciliation record | New directory `audits/MAKEINE_PR777_RECONCILIATION/` | This record, the three companion tables and the errata |
| Entrypoint | Targeted edits; operational fields unchanged | `CURRENT_STATE_AND_CORPUS_MAP.md`: a reconciliation paragraph and scope row, routes to this package and to Crew A's package, links to the current `_V2` syntheses and models, and the character-state tally |

**Errata.** The errata artifact records:
- 75 errata: 68 ERROR_AT_RECORDING and 7 AUTHORITY_SUPERSEDED;
- 4 SUPERSEDED_BY_LATER_EVIDENCE notes.

The 75 errata fall on these files:

| File | Errata |
|---|---|
| Readings | 56, on 15 of the 16 readings (none on BW_V07) |
| SSS checkpoint | 2 |
| Boundary checkpoint | 11 |
| Completion audit | 6 |

*How computed:*
- Routes come from D-02.
- Outputs come from the repository working tree and the authors' and builders' hand-backs.
- Errata counts come from the errata artifact.

**Architecture.** `framework/MAKEINE_SYNTHESIS_ARCHITECTURE.md` (version 1.0) was not revised in this reconciliation. Its section 10 calls for a review at the finite novel closeout, among other points, and before specialist convergence or release; no such review is recorded here. The reconciliation applied the D-02 routes instead: in-place revision of the 20 existing monographs to version 2.0, a new version-1.0 monograph for Hakamada Sousuke, attributable `_V2` successors for the syntheses, the models and their validation records, and the reading errata in this audit package. The section 10 review remains open and is outside this reconciliation's assignment.

### 8.2 Acceptance results

Every monograph and synthesis was reviewed by fresh agents who did not author it.
- **Monographs** had two separate reviews:
  - self-containment, by SC-A to SC-G, at default effort;
  - fidelity at source, by FI-01 to FI-12, at xhigh.
- **Syntheses** had a synthesis-semantic review by SR-01 to SR-04, at xhigh.

Each author applied the corrections, or answered a correction with a dissent backed by a locator. Each dissent was ruled on.

The self-containment review included the name-and-reference check of the governance handoff (§15.6). Each reviewer sampled the introduction, at least one middle section and the conclusion of each monograph in its set. It classified each material finding with one of the six codes: `JUSTIFIED_ROLE_REFERENCE`, `SOURCE_REQUIRED_ANONYMITY`, `KNOWLEDGE_BOUNDARY_REQUIRED`, `UNNECESSARY_GENERICIZATION`, `AMBIGUOUS_REFERENT` or `INCORRECT_IDENTITY_OR_ATTRIBUTION`. Only the last three were treated as defects, and the authors repaired them with the other corrections. The check covered sampled sections, not every reference. The Phase VI audits repeated it on the current files (§8.4).

All 21 monographs and all four syntheses ended at `ACCEPT_WITH_CORRECTIONS`, with the corrections applied. Under D-05, all 21 monograph subjects then moved from `REASSESS_AFTER_REVISION` to `COMPLETE_AT_BOUNDARY` in the character-state ledger.

| Subject | Package | Self-containment (HIGH) | Fidelity (HIGH) | SC result | FI result | Dissents, rulings and notable corrections |
|---|---|---|---|---|---|---|
| Yanami Anna | M01 | SC-D (2) | FI-01 (2) | `ACCEPT_WITH_CORRECTIONS` | `ACCEPT_WITH_CORRECTIONS` | One LOW dissent to each review. A line at V08_5 [s045:p0413] is reattributed to Kazuhiko. |
| Nukumizu Kazuhiko | M02 | SC-B (3) | FI-02 (0) | `ACCEPT_WITH_CORRECTIONS` | `ACCEPT_WITH_CORRECTIONS` | SC item 21 dissent adapted. SC item 24 ruled no change. One LOW FI dissent. D-08 applied. |
| Komari Chika | M03 | SC-E (1) | FI-03 (2) | `ACCEPT_WITH_CORRECTIONS` | `ACCEPT_WITH_CORRECTIONS` | Two positions corrected against the author's own source checks. One LOW FI dissent. |
| Yakishio Lemon | M04 | SC-A (0) | FI-04 (1) | `ACCEPT_WITH_CORRECTIONS` | `ACCEPT_WITH_CORRECTIONS` | The SSS file goes to Kazuhiko: Yakishio hands it to him (SSS [s081:p0025]); the earlier text named Ayano as taking it. |
| Basori Tiara | M05 | SC-B (0) | FI-05 (0) | `ACCEPT_WITH_CORRECTIONS` | `ACCEPT_WITH_CORRECTIONS` | SC item 27 dissent upheld. FI-05 upheld the author's dissent on RC-ADJ-B22-02 (PFC-01). |
| Nukumizu Kaju | M06 | SC-B (0) | FI-06 (0) | `ACCEPT_WITH_CORRECTIONS` | `ACCEPT_WITH_CORRECTIONS` | D-08 applied. |
| Houkobaru Hibari | M07 | SC-A (0) | FI-07 (1) | `ACCEPT_WITH_CORRECTIONS` | `ACCEPT_WITH_CORRECTIONS` | The addressee at V09 [s021:p0495–p0499] is Nukumizu. |
| Sakurai Hiroto | M08 | SC-A (1) | FI-08 (0) | `ACCEPT_WITH_CORRECTIONS` | `ACCEPT_WITH_CORRECTIONS` | One LOW SC dissent. |
| Shikiya Yumeko | M09 | SC-F (1) | FI-09 (0) | `ACCEPT_WITH_CORRECTIONS` | `ACCEPT_WITH_CORRECTIONS` | A place corrected to the bridge (V08 [s040:p0279]). |
| Shiratama Riko | M09 | SC-F (1) | FI-09 (0) | `ACCEPT_WITH_CORRECTIONS` | `ACCEPT_WITH_CORRECTIONS` | Her class at V07 [s013:p0210] against V09 [s017:p0097] is left unresolved. |
| Tsukinoki Koto | M09 | SC-F (0) | FI-09 (0) | `ACCEPT_WITH_CORRECTIONS` | `ACCEPT_WITH_CORRECTIONS` | The author's dissent to SC-F upheld (V04 [s028:p0185]). |
| Mizushima Koharu | M10 | SC-C (6) | FI-10 (4) | `ACCEPT_WITH_CORRECTIONS` | `ACCEPT_WITH_CORRECTIONS` | The SC HIGH items were restatements of withdrawn framings in revision records (D-07). |
| Tamaki Shintarou | M10 | SC-C (3) | FI-10 (0) | `ACCEPT_WITH_CORRECTIONS` | `ACCEPT_WITH_CORRECTIONS` | As for Koharu. |
| Gondou Asami | M10 | SC-C (0) | FI-10 (0) | `ACCEPT_WITH_CORRECTIONS` | `ACCEPT_WITH_CORRECTIONS` | The author's freeze dissent (a) upheld (PFC-06). |
| Asagumo Chihaya | M11 | SC-G (0; see note) | FI-11 (1) | `ACCEPT_WITH_CORRECTIONS` | `ACCEPT_WITH_CORRECTIONS` | A line at V06 [s040:p0071] is reattributed to Kaju. |
| Ayano Mitsuki | M11 | SC-G (0; see note) | FI-11 (0) | `ACCEPT_WITH_CORRECTIONS` | `ACCEPT_WITH_CORRECTIONS` | PFC-08, PFC-09. |
| Himemiya Karen | M11 | SC-G (0; see note) | FI-11 (0) | `ACCEPT_WITH_CORRECTIONS` | `ACCEPT_WITH_CORRECTIONS` | PFC-10. |
| Koikawa Tsukushi | M11 | SC-G (0; see note) | FI-11 (0) | `ACCEPT_WITH_CORRECTIONS` | `ACCEPT_WITH_CORRECTIONS` | |
| Amanatsu Konami | M12 | SC-D (0) | FI-12 (0) | `ACCEPT_WITH_CORRECTIONS` | `ACCEPT_WITH_CORRECTIONS` | |
| Konuki Sayo | M12 | SC-D (1) | FI-12 (0) | `ACCEPT_WITH_CORRECTIONS` | `ACCEPT_WITH_CORRECTIONS` | |
| Hakamada Sousuke (new) | M12 | SC-D (1) | FI-12 (0) | `ACCEPT_WITH_CORRECTIONS` | `ACCEPT_WITH_CORRECTIONS` | The year of V08_5 [s032] is left undetermined (RC-ADJ-B19-11). |

*Note:* the coordinator raised SC-G's appearance-ranking and photo-sales items to HIGH under D-04a, and the M11 author applied them.

| Synthesis (`_V2`) | Reviewer (HIGH) | Notes |
|---|---|---|
| Integrated (S01) | SR-01 (1) | The HIGH item concerned a V02 confession status (V02 [s035:p0382]). |
| Directed relationships and romantic psychology (S02) | SR-02 (0) | PFC-01 applied; RC-ADJ-B16-06 added. |
| Narration, language and multimodal (S03) | SR-03 (2) | 14 version-1 loci are reproduced and marked "carried from version 1; not re-verified". A restatement of withdrawn content was removed. |
| Ordinary life, regional ecology and comedy (S04) | SR-04 (0) | One LOW dissent. SR-04's recount led to PFC-05, since superseded by PFC-21 (§7.5). |

*How computed:* the coordinator's acceptance register. HIGH counts are as each review reported them, before any escalation.

### 8.3 Validation results

Each `_V2` model was validated by a fresh xhigh validator under one procedure:
1. The validator chose 12 to 16 tests from the model's rules. At least 8 were out-of-citation scenes; the others were an ordinary-life control, an interlocutor substitution, a one-condition perturbation, a decoy baseline, a negative control and a voice falsification.
2. The validator read each scene's setup only up to the decision point.
3. The validator wrote a prediction for each test into a register.
4. The validator froze the register with a SHA-256 hash.
5. Only then did the validator read each continuation and score the test.

The whole boundary had already been read by the builders, and validators and builders share a model family, so every test is labelled RETROSPECTIVE.

The coordinator checked, for every record:
- that the register's modification time precedes the adjudication's;
- that the reproduced register matches its hash.

The builders then applied each validator's corrections at source. They recorded any disagreement as a `VALIDATOR-DISSENT` with locators, and listed the changes in each model as untested by its record.

| Model (`_V2`) | Validator | Tests | MATCH / PARTIAL / MISS / UNSCORABLE | Conclusion | Builder dissent |
|---|---|---|---|---|---|
| Houkobaru Hibari | V-HIB | 13 | 9 / 3 / 0 / 1 | `PASS_WITH_BOUND` | None |
| Nukumizu Kazuhiko | V-KAZ | 13 | 10 / 2 / 0 / 1 | `PASS_WITH_BOUND` | None. One year-one dating was omitted as unverified. |
| Basori Tiara | V-TIA | 12 | 6 / 2 / 1 / 3 | `PASS_WITH_BOUND` | On wording: her `私` is unattested toward a neighbour (V08 [s017:p0263]–[p0276]), and Nukumizu proposes moving first (V08 [s021:p0034]); and Nukumizu, not she, raises the concern about onlookers (V08 [s021:p0046]), which she answers by saying they cannot be heard ([s021:p0047]). One test was withdrawn under D-04a. |
| Yakishio Lemon | V-YAK | 12 | 7 / 2 / 1 / 2 | `PASS_WITH_BOUND` | Her self-reference to a senior is `あたし` (V06 [s021:p0832]; V08_5 [s023:p0108]). |
| Komari Chika | V-KOM | 12 | 8 / 3 / 0 / 1 | `PASS_WITH_BOUND` | None |
| Nukumizu Kaju | V-KAJ | 13 | 8 / 4 / 0 / 1 | `PASS_WITH_BOUND` | None |
| Yanami Anna | V-YAN | 13 | 8 / 5 / 0 / 0 | `PASS_WITH_BOUND` | The V01 voicing is kept: V01 [s038:p0028] is her account of turning him down. The coordinator upheld this dissent. |
| Sakurai Hiroto | V-SAK | 13 | 10 / 3 / 0 / 0 | `PASS_WITH_BOUND` | Source order kept: V09 [s021:p0673], [s035:p0291]–[p0299] and [s037:p0026]–[p0038] come before [s037:p0056]. |
| Shikiya Yumeko | V-SHI | 13 | 10 / 1 / 1 / 1 | `PASS_WITH_BOUND` | None |
| Shiratama Riko | V-RIK | 12 | 7 / 5 / 0 / 0 | `PASS_WITH_BOUND` | None |

Each record states its bound in words: the uses, the rules and the states its tests support, and those they do not. A `PASS_WITH_BOUND` conclusion is a statement of retrospective fit within that bound. It is not a measure of predictive accuracy. No record gives a rate.

*How computed:* the coordinator's validation register and the ten records.

### 8.4 Phase VI final semantic audit

After acceptance, validation and the sweep, nine fresh auditors (VI-A1 to VI-A9) read every current artifact against the admitted sources. None of them had authored, reviewed, validated or swept any file in its scope. Each audit sampled claims for fidelity at source, checked the content boundary and current-state text, and reported defects as HIGH, MED or LOW. A correction editor (FX-A1 to FX-A9) then applied each audit to its own set of files. Fresh re-auditors (VI-R1 to VI-R7) then checked each set of corrections, and further editors (FX-R1, FX-R2, FX-R5 to FX-R7) applied what remained open. A closing re-auditor (VI-R8) checked those second-round edits and the coordinator's own, and FX-R9 applied its findings. FX-R8 corrected a locator-conversion fault in the published tables (§7.6), and VI-R9 checked that work at source. The coordinator applied the remaining items itself and recorded them in the changed files' revision rows.

| Audit | Scope | HIGH | MED |
|---|---|---|---|
| VI-A1 | Monographs: Yanami, Kazuhiko, Komari, Yakishio | 2 | 9 |
| VI-A2 | Monographs: Tiara, Kaju, Hibari, Sakurai | 0 | 1 |
| VI-A3 | Monographs: Shikiya, Riko, Koto, Koharu, Tamaki, Gondou | 7 | 22 |
| VI-A4 | Monographs: Asagumo, Ayano, Himemiya, Koikawa, Amanatsu, Konuki, Hakamada | 9 | 8 |
| VI-A5 | The four `_V2` syntheses | 3 | 7 |
| VI-A6 | The five ledgers, the reading errata and the source register | 17 | 5 |
| VI-A7 | Models and validation records: Tiara, Hibari, Komari, Kaju, Kazuhiko | 3 | 4 |
| VI-A8 | Models and validation records: Sakurai, Shikiya, Riko, Yakishio, Yanami | 0 | 5 |
| VI-A9 | Architecture, corpus map, this audit package, supersession and obligation coverage, and a cross-artifact sample | 6 | 9 |
| **Total** | | **47** | **70** |

*How computed:* HIGH and MED rows in each audit's defect tables, before correction. LOW defects are not counted here.

**What the audits found.** Recurring defect classes were:
- locators one paragraph or one section away from the passage they cite;
- counts that disagreed between files;
- current-state text that still described the acceptance review as pending;
- content-boundary residue that the sweep had not reached;
- working-file paths cited in published files.

The most consequential finding concerned the dual-chorus census (RC-ADJ-B18-06). VI-A1 and VI-A5 applied PFC-05, which treated `V04 [s025:p0187]` as a unison line, and so reported files that gave Komari 3 voicings as defective. A correction editor's dissent was upheld at source, and PFC-21 now supersedes PFC-05: 53 passages, 54 voicings, Komari 3, and the only unison line at `V09 [s029:p0700]`. Every file that states the census was brought into line.

**Sweep addendum 7.** After VI-A2's audit the coordinator issued a seventh sweep addendum, and extended it as later audits and corrections reported. It fixes one wording for the `V09` hut scene; every file that states the scene now uses that wording or states less. It also tightens attire outside identification records, limits identification descriptors to colour and garment type, and limits illustration items to their subjects and held objects or printed text. Its clarifications permit hair remarks, emotional bodily reactions and the disownment setting line.

**Corrections and dissents.** The correction editors applied most defects as written and adapted some for grammar, locator precision or the content boundary. Six dissents were lodged, each with a deciding locator:
- three by FX-A1, one census finding at three loci (the census dissent above), upheld by VI-R2 and, at the synthesis locus, by VI-R3;
- one by FX-A2, rejected by VI-R1; FX-R1 then applied the defect;
- two by FX-A9 on conventions (the `artifact_id` form and the README authority quartet), both upheld by VI-R7.

No editor of the second round (FX-R1, FX-R2, FX-R5 to FX-R9) lodged a dissent.

Publication-side corrections went through the post-freeze correction route (PFC-11 to PFC-21, §7.5) and the redaction route (§7.6). No frozen record was rewritten.

**Re-audits.**

| Re-audit | Corrections checked | Outcome |
|---|---|---|
| VI-R1 | FX-A2, FX-A4, two routed items and coordinator items C8 and C17 (11 monographs) | 53 resolved, 3 not resolved, 1 dissent rejected; 2 new HIGH, 1 new MED; FX-R1 applied 16 items |
| VI-R2 | FX-A1 and coordinator items C12-C15 (4 monographs) | 28 resolved, 3 dissents upheld; 1 new MED; FX-R2 applied 6 defects at 9 loci |
| VI-R3 | FX-A5 (4 syntheses) | 33 resolved, 3 not resolved, 1 dissent upheld; the coordinator applied the rest |
| VI-R4 | FX-A7, FX-A8 and coordinator items C1, C3, C4 (models and records) | 50 resolved; 9 new items (2 HIGH), applied by the coordinator |
| VI-R5 | FX-A3 (6 monographs) and a second Tamaki fidelity pass | 28 of 28 HIGH and MED resolved; 1 routed item not resolved; 6 new MED; FX-R5 applied 38 items |
| VI-R6 | FX-A6 (ledgers, errata, register) | 52 resolved, 1 not resolved, 0 dissents; 3 new HIGH, 2 new MED, 4 new LOW; FX-R6 applied 19 items and 12 follow-up edits, and the coordinator applied the same corrections outside the ledgers (C24 to C26) |
| VI-R7 | FX-A9 (this audit package) | 40 resolved, 2 dissents upheld, 0 not resolved; 1 new MED, 4 new LOW; FX-R7 applied 9 items; FX-R8 then corrected the contextual locator conversions (§7.6) |
| VI-R8 | FX-R1, FX-R2, FX-R5, FX-R6 and the coordinator's edits (C16, C19, C21 to C26) | 108 rulings: 101 resolved, 2 not resolved, 5 with new defects; 9 new defects in all (1 HIGH, 8 LOW); FX-R9 applied 20 items, and the coordinator extended one further range |
| VI-R9 | FX-R8 (78 locator rows in the published tables) and the counts in §0, §7.5, §7.6 and §8.4 | 78 of 78 rows resolved; a sample of 45 accepted conversions all correct; publisher rerun byte-identical; 1 new MED (a locator written back by a redaction replacement) and 3 record discrepancies, applied by the coordinator |

The second Tamaki pass found 6 defects in 49 fresh claims, against 16 in 38 at the first audit.

One re-audit finding was itself wrong at source. VI-R5 reported that `V03 s024` gives no time of 7 AM. In fact the source prints the time in full-width digits at `V03 [s024:p0141]`, which its search pattern did not match. The coordinator ruled the "7 AM" wording in the Asagumo and Yakishio monographs supported. FX-R5 had already removed the time from the Koto monograph; that edit leaves the text accurate, and it was kept.

**Coordinator items.** The coordinator kept a list of 28 cross-family items (C1 to C28). Examples are front-matter sentences in two models, a locator in the Yanami model, a range in the Riko model, census figures in three syntheses, and the treatment of loci withdrawn in one family but cited in another. Each was applied by the coordinator, routed to an editor, or settled by a ruling or a note. Applied changes are recorded in the changed files' revision rows; those in the published tables are recorded in §7.5 and §7.6.

**Process note.** One correction editor (FX-A8) ran a single read-only `git` query, contrary to its brief. It changed nothing. No other Phase VI participant reported running `git`; a Phase V instance is recorded in §10.15.

**Left in place.** Frozen files and superseded predecessors were not edited when an audit hit fell inside them. They are listed in §10.13 and §10.16.

### 8.5 Final content-boundary sweep

After acceptance and validation, nine sweep editors (SW-A to SW-I) passed over every current artifact. Their brief applied D-04, D-04a, D-07 and D-08, and the coordinator issued seven addenda as cases arose:
1. who counts as a minor;
2. appearance rankings and photo sales;
3. fandom set pieces and nightwear;
4. the student popularity poll;
5. BL pairing-role jargon about students;
6. residual rulings on D-08 links, attire in identification records, body marks, gestures, innuendo and settings;
7. Phase VI rulings on the `V09` hut scene, garments outside identification records, identification descriptors and illustration items, issued during the Phase VI audit (§8.4).

Each changed file records the number of sweep edits without listing what was removed. Five further spans in the published tables were reworded (§7.6).

The sweep did not touch:
- frozen files;
- superseded predecessors;
- the frozen validation registers.

Hits found there are left in place (§10).

## 9. Comparative assessment: Gemini (PR #777) and Crew A (PR #805)

This assessment covers this exercise only. It describes what the adjudication found about each body's positions on the questions that were adjudicated. It does not rank the bodies, and its rates do not estimate corpus-wide error. §9.4 sets out why the figures cannot be read as a comparison of underlying quality.

### 9.1 Error types and rates by domain

| Domain | Records | Gemini assessed | Gemini stands | Gemini REVISE | Gemini DOWNGRADE+REJECT | Gemini corrected | Crew A assessed | Crew A stands | Crew A REVISE | Crew A REJECT | Crew A corrected |
|---|---|---|---|---|---|---|---|---|---|---|---|
| CHAR | 19 | 18 | 6 | 8 | 4 | 12 (66.7%) | 18 | 10 | 7 | 1 | 8 (44.4%) |
| CLAIM | 43 | 41 | 8 | 24 | 9 | 33 (80.5%) | 40 | 29 | 11 | 0 | 11 (27.5%) |
| FIDA | 6 | 6 | 2 | 3 | 1 | 4 (66.7%) | 6 | 2 | 4 | 0 | 4 (66.7%) |
| FIDG | 6 | 6 | 0 | 3 | 3 | 6 (100%) | 6 | 4 | 2 | 0 | 2 (33.3%) |
| GEN | 35 | 34 | 5 | 22 | 7 | 29 (85.3%) | 33 | 18 | 14 | 1 | 15 (45.5%) |
| LANG | 26 | 26 | 6 | 16 | 4 | 20 (76.9%) | 22 | 10 | 11 | 1 | 12 (54.5%) |
| LIT | 40 | 39 | 5 | 31 | 3 | 34 (87.2%) | 39 | 21 | 18 | 0 | 18 (46.2%) |
| ORD | 13 | 13 | 1 | 9 | 3 | 12 (92.3%) | 12 | 8 | 4 | 0 | 4 (33.3%) |
| RECON | 31 | 31 | 0 | 17 | 14 | 31 (100%) | 29 | 22 | 7 | 0 | 7 (24.1%) |
| ROM | 37 | 36 | 3 | 24 | 9 | 33 (91.7%) | 34 | 24 | 10 | 0 | 10 (29.4%) |
| ROSTER | 21 | 21 | 8 | 10 | 3 | 13 (61.9%) | 21 | 2 | 17 | 2 | 19 (90.5%) |
| SRC | 12 | 12 | 4 | 7 | 1 | 8 (66.7%) | 10 | 4 | 6 | 0 | 6 (60.0%) |

*How computed:*
- A record counts once in each distinct domain of the crosswalk rows in its `xw_ids`. 63 records span more than one domain, so the rows of the table do not sum to 193.
- "Stands" means PRESERVE or STRENGTHEN. "Corrected" means REVISE, DOWNGRADE or REJECT, as a share of assessed records.
- Crew A has no DOWNGRADE in any domain.
- The RC-ADJ-B12-06 amendment is applied (GEN; see §5.3).

**By error type.** The crosswalk relation of a record's rows indicates the kind of disagreement that brought it to adjudication. Counted the same way:

| Relation | Records | Gemini assessed | Gemini stands | Gemini REVISE | Gemini DOWNGRADE+REJECT | Crew A assessed | Crew A stands | Crew A REVISE | Crew A REJECT |
|---|---|---|---|---|---|---|---|---|---|
| CONTRADICTION_ATTRIBUTION | 17 | 17 | 0 | 8 | 9 | 17 | 11 | 6 | 0 |
| PROPAGATED_ERROR | 19 | 19 | 1 | 7 | 11 | 17 | 15 | 2 | 0 |
| CONTRADICTION_FACT | 10 | 10 | 1 | 7 | 2 | 10 | 5 | 5 | 0 |
| UNSUPPORTED_GENERALIZATION | 40 | 39 | 3 | 26 | 10 | 36 | 18 | 17 | 1 |
| AGREE_STATUS_DIFF | 62 | 62 | 9 | 41 | 12 | 62 | 37 | 25 | 0 |
| OMISSION | 14 | 14 | 0 | 13 | 1 | 14 | 8 | 5 | 1 |
| SHARED_BLIND_SPOT | 17 | 15 | 3 | 10 | 2 | 13 | 3 | 10 | 0 |
| QUALIFICATION_THRESHOLD | 19 | 19 | 6 | 9 | 4 | 19 | 2 | 15 | 2 |
| COMPATIBLE_COMPETING | 34 | 34 | 5 | 21 | 8 | 34 | 21 | 13 | 0 |
| AGREE | 27 | 27 | 16 | 11 | 0 | 26 | 18 | 8 | 0 |
| UNIQUE_GEMINI | 13 | 13 | 2 | 10 | 1 | 10 | 7 | 3 | 0 |
| UNIQUE_CREW_A | 13 | 10 | 2 | 8 | 0 | 13 | 5 | 7 | 1 |
| UNIQUE_CREW_B | 7 | 7 | 0 | 6 | 1 | 3 | 3 | 0 | 0 |
| TERMINOLOGY_OR_SEGMENTATION | 6 | 6 | 0 | 3 | 3 | 5 | 4 | 1 | 0 |

**Quotation fidelity (§4.4).**
- Gemini: 37 defective spans among 12,874 checked quotations (0.29%), reducing to 9 root causes. Adjudication separately found a fabricated quotation in an accepted Gemini monograph, which a second monograph repeats (RC-ADJ-B14-01, B14-02).
- Crew A: 5 defective spans among 175 triaged (2.9%), none fabricated.

**Crew B.**
- Crew B's own positions were corrected in 17 of the 98 records where it had one.
- Crew B independently reached the same corrections of Gemini as Crew A in several GEN rows: CB-006, CB-014, CB-020, CB-022 and CB-035. This is the cross-provider support available for those corrections.
- In the LANG domain, Crew B repeats one Gemini error, a dash-line reading. Agreement between those two bodies there is not independent.

### 9.2 Strengths

**Gemini**
- *Coverage.* It read the whole corpus and swept it for whole-corpus patterns. Several of those sweeps were upheld as stated:
  - interior access for Riko, Shikiya and Sakurai (RC-ADJ-B21-03, B21-04, B21-05);
  - that no section outside embedded fiction, club writings and afterwords has a first-person narrator other than Nukumizu (B21-06);
  - who says, in words, that they love Nukumizu (B22-01).
- *Source and illustration work.* It got right:
  - the age slip for Amanatsu Konami (B19-04);
  - the illustration and multimodal-channel analysis, with one identity downgraded from fact to probable (B19-07);
  - the narration counts for SSS, V08.5 and the bonus stories (B15-05).
- *Scene readings that held.* Riko's mask framing and one attribution (B11-02, B11-04), and Yakishio's setting details (B09-07).
- *Breadth of qualification.* All 20 of Gemini's monograph subjects remain monograph subjects (§6.2). Three are narrowed in scope.

**Crew A**
- *Attribution and channel separation.* It keeps spoken, narrated and thought channels apart. On CONTRADICTION_ATTRIBUTION records Crew A stood in 11 of 17, and it stood in every record listed under §9.3 Gemini (a).
- *Calibrated status.* It held rivals open where the text leaves them open. On AGREE_STATUS_DIFF records, where both bodies agreed on content but not status, Crew A's status stood in 37 of 62 and Gemini's in 9 of 62.
- *Propagation resistance.* On PROPAGATED_ERROR records, Crew A stood in 15 of 17.
- *Quotation fidelity.* It fabricated no quotation (§4.4).
- *Blind independence.* It was frozen before any exposure to the Gemini corpus, so its agreements with Gemini are independent of Gemini's text, although not of the source.

### 9.3 Failure modes

Each failure mode is followed by records that show it.

**Gemini**
- **(a) Attribution and channel errors propagated across layers.** One misattribution in a reading was carried into ledgers, monographs, models and syntheses: RC-ADJ-B01-01, B02-08, B04-04, B08-08, B02-10. For example, one word (介錯) is attributed to the wrong speaker across two monographs, a model and two syntheses (B04-04).
- **(b) Counts, exclusivity and first-occurrence claims.** "Only", "always", "never" or a count was stated beyond what was swept: RC-ADJ-B22-06, B11-09, B06-10, B06-08, B18-06.
- **(c) Inference stated as observation.** A mental state, motive or causation that no narration renders was asserted with a confirmed status: RC-ADJ-B07-05, B21-01, B06-02, B04-01, B11-10.
- **(d) Validation and forecast governance.** Four kinds of problem:
  - validation that tests coverage, not prediction (RC-ADJ-B20-08);
  - a forecast falsified inside its own window (B20-02);
  - forecast tests restated after the fact (B22-07);
  - a model rule anchored on a misattributed line and recorded as verified (B04-02).
- **(e) Quotation fidelity in monographs.** A fabricated quotation and an inverted scene in accepted monographs (RC-ADJ-B14-01, B14-02), and verified monograph defects for a narrow-scope subject (B13-06).

**Crew A**
- **(a) Compression drift from unit records into the cross-unit layers.** The unit record was right and the cross-unit summary was not:
  - RC-ADJ-B05-03: the coda speaker in CA-DX-081;
  - B06-01: CA-DX-098;
  - B02-03: the referent in CA-DX-072;
  - B12-01: the referent in CA-DX-110;
  - B19-04: CA-DX-136 calls a figure unlocated that Crew A's own unit record locates at V03 [s040:p0008].
- **(b) Unswept universal or corrective claims.** "Only", "never", "without exception" or a corrective count was stated without a corpus-wide sweep:
  - RC-ADJ-B03-06: CA-DX-141, contradicted at V09 [s035:p0234–p0243];
  - B03-07: CA-DX-031;
  - B11-09;
  - B12-06;
  - B21-01: literal failure at BW_V07 [s002:p0094–p0095].
- **(c) Qualification standard not applied.** Deferrals rested on interior-access or density conditions that the qualification standard does not impose: RC-ADJ-B13-01, B13-04, B13-10, B14-01, B14-02.
- **(d) Counts and lexical absolutes.** RC-ADJ-B11-01 (a token count of 3 corrected to 6), B06-10 (two instances, not one), B09-04 ("never" a form of address, narrowed), B18-01 (an omitted instance).

### 9.4 Limits of this comparison

1. **Queue selection.** Records exist where the bodies disagreed or the consequence was high. The 229 uncited crosswalk rows are mostly agreements and low-consequence unique items, and they are not in the rates. Every percentage in this section is conditional on selection. None is a corpus-wide error rate for either body.
2. **Exposure asymmetry.**
   - The Gemini corpus was examined from more directions: by Crew B, which is cross-provider to the crew; by both crosswalk directions, with 24 Gemini-fidelity rows against 12 Crew A-fidelity rows; and by the adjudicators.
   - Crew A was examined only by agents of its own model family. No cross-provider audit of Crew A exists.
3. **Different reading conditions.**
   - Crew A read blind to Gemini, in units, and froze before exposure.
   - Gemini worked through the whole corpus with its own earlier layers in view. Its forecasts were declared non-blind, so they are not tests of prediction.
4. **Different scope and surface.**
   - Gemini produced reconstruction models (101 rules), 44 forecasts, 20 monographs and many counts. Crew A produced none of these artifacts.
   - Errors on that larger operational surface propagate across layers. PROPAGATED_ERROR touched 19 records, and Gemini was corrected in 18 of them.
   - The RECON and ROSTER domains therefore measure different things for the two bodies.
5. **Same model family.**
   - The adjudicators, reviewers and authors are Claude Opus 5.5, as is Crew A. Agreement between them is same-model agreement.
   - The verification standard used in Phase II mirrors Crew A's own method: separate channels, keep rivals, scope every claim. Status disputes therefore tend to resolve toward Crew A by construction. On AGREE_STATUS_DIFF records, Gemini was corrected in 53 of 62 and Crew A in 25 of 62.
6. **Adjudicators not neutral to Crew A's model family.**
   - REV-3 found that in two of three contradictory record pairs, the failing record favoured Crew A.
   - REV-2 found a blind spot shared by Crew A and the adjudicator (RC-ADJ-B13-10).
   - These were corrected. The 41 unsampled records may contain similar cases.
7. **Same-provider support for Gemini.** Crew B and the Gemini corpus are one model. Crew B's 77 PRESERVE and 4 STRENGTHEN transitions are same-model upholdings of Gemini. They are not independent confirmation.

## 10. Limitations and open questions

1. **Rates are conditional.** All transition rates are over adjudicated records, which were selected for disagreement or consequence (§9.4).
2. **Uncited crosswalk rows.** 229 rows are cited by no record. Three uncited rows carry Phase IV amendments as dispositions. Five were verified at authorship (§4.5). The linkage field does not distinguish adjudicating a row from citing it.
3. **Unsampled records.** 41 of the 193 records were not sampled in Phase IV: 10 in B01–B07, 25 in B08–B14 and 6 in B15–B22.
4. **Same-model risk.** It is mitigated, not removed (§2.4, §9.4). A cross-provider review of the Phase II records, or of Crew A's package, would test it.
5. **Validation.** No predecessor validation record contains an out-of-sample test (RC-ADJ-B20-08). The ten `_V2` records are retrospective as well (§8.3): the builders had read the whole boundary, and the validators share their model family. `PASS_WITH_BOUND` states fit within a bound, not predictive accuracy. Corrections applied after validation are listed in each model as untested by its record.
6. **Acceptance is same-family review.** Every author, reviewer, validator and sweep editor in Phase V was a Claude Opus 5.5 subagent. Their agreement is same-model agreement (§2.3).
7. **Ledger state for Hakamada Sousuke.** QA-01's ledger mapping proposed QUALIFIED_PENDING for the newly qualified subject. D-05 placed all 21 monograph subjects in REASSESS_AFTER_REVISION until acceptance; all 21 are now COMPLETE_AT_BOUNDARY (§8.2). The published qualification table keeps the Phase III decision text, which states that conditional route; since Phase VI the publisher appends the outcome to each of the 21 reconciled outcomes ("accepted 2026-12-06, now COMPLETE_AT_BOUNDARY"). Two adjudication records, RC-ADJ-B14-01 and RC-ADJ-B14-02, likewise keep their Phase II recommendation to hold the subject at REASSESS_AFTER_REVISION until correction; both subjects were accepted on 2026-12-06. Both recommendations are kept as history, which the coordinator ruled acceptable.
8. **Content boundary.** Under D-04, D-04a, D-07 and D-08, some questions are left OPEN or unranked by decision rather than for lack of evidence. One element of B05 is an example. Those are content-boundary decisions, not evidentiary findings.
9. **Tsukinoki Koto.** Her evidence would support a fixed-state model at V06 graduation. No model was created (D-05). Any future modelling assignment needs its own authorisation.
10. **Gemini attribution clusters.** The four clusters touch about 66 downstream loci, as Phase I reported. Those loci lie outside the quotation sweep. Whether every downstream locus has been corrected is a question for the Phase VI audit.
11. **Crew B composition.** The Crew B category counts in §3 come from the crew brief's summary, not from a recount of the package.
12. **Where the content-boundary line was drawn.** Addendum 6 of the sweep brief allows four things:
    - neutral garment-type names and hair or eye colour in illustration-audit and identification records;
    - a bath named only as the setting of a conversation, or a bare event such as using a shower (Addendum 6 §7);
    - Kaju's perfume-tracking gag, named as a gag;
    - a predecessor's label for the V09 mark, kept where a cell quotes it as that predecessor's wording (Addendum 6 §1, as ruled for the published tables).

    A stricter reader could draw the line elsewhere. No allowance extends to body, fit, exposure, nightwear, swimwear, underwear or innuendo.
13. **Files deliberately not edited.** The sweep found content-boundary hits that it left in place:
    - in superseded predecessors, for example the version-1 integrated synthesis and the version-1 Yanami model, which keep their supersession history;
    - inside frozen validation registers, which keep their hashes;
    - in a frozen reading and a superseded synthesis that cite the V04 gag (V04 [s028:p0168]–p0171) with a reading the Phase VI audit withdrew: `readings/novel/MAKEINE_V04_DEEP_READING.md` about L188 (frozen) and the version-1 directed-relationships synthesis `synthesis/MAKEINE_NOVEL_DIRECTED_RELATIONSHIPS_AND_ROMANTIC_PSYCHOLOGY_SYNTHESIS.md` about L226 (superseded). Neither is edited. The V04 reading stays canonical and byte-immutable; a correction to it belongs in the reading errata.

    The superseded predecessors are not current authority. The register hits sit inside section 4 of three current `_V2` validation records (Nukumizu Kaju, Basori Tiara, Shikiya Yumeko), which reproduce the frozen registers unedited so that their hashes hold; the coordinator ruled that they mention narrated events only.
14. **Carried loci.** The narration synthesis (S03) reproduces 14 version-1 loci marked "carried from version 1; not re-verified".
15. **Exposure disclosures.**
    - One self-containment reviewer (SC-G) incidentally saw the governance and decisions files while reading.
    - One validator (V-SAK) ran one read-only `git status`.

    Both are recorded here; neither edited anything outside its brief.
16. **Frozen text left with Phase VI audit hits.** The Phase VI correction editors reported these hits and did not edit them:
    - the frozen V04 reading and the superseded version-1 directed-relationships synthesis, which cite `V04 [s028:p0171]` (about L188 and L226; item 13);
    - the Location fields of reading errata MK-ERR-007 and MK-ERR-055, which quote the frozen wording each erratum locates: a focalization-table label in the V03 reading (Addendum 7 §3 class) and a plate description (Addendum 7 §4 class).

    - the frozen V04 reading and the superseded version-1 Kaju model, which go beyond Kazuhiko's unconfirmed wondering at `V04 [s034:p0058]`–`p0059` (VI-R8 ND-1; coordinator item C27).

    Each is the frozen record's own wording, not the reconciliation's. A correction to a frozen reading belongs in the reading errata.

## 11. Revision record

- **2026-12-06 — Phase VI re-audit corrections (VI-R7; coordinator rulings on the FX-A9 log; coordinator item C20) applied 2026-12-06: 7 applied, 2 adapted, 0 dissents.** Also §8.4 written from the coordinator's draft with its figures checked against the Phase VI audit files, the seventh addendum added to §8.5, and §10 item 16 added. §0 and §7.6 now name four locator exceptions; §7.6 counts 137 redactions and 11 locator-presentation rows.
- **2026-12-06 — FX-R8 check of contextual locator conversions applied 2026-12-06: 78 locator-presentation rows added, no publisher change.** §0 now lists locators labelled as Crew A's among the four exceptions, in place of the qualification `transition_*` columns, whose six locators are now published in repository form. §7.6 counts 137 redactions, 89 locator-presentation rows and 28 `[Crew A form]` marks, and describes the check.
- **2026-12-06 — Closing checks (VI-R8, FX-R9, VI-R9) and coordinator follow-up.** §8.2 gains the name-and-reference paragraph. §8.4 is complete: VI-R6, VI-R8 and VI-R9 rows; second-round editors and dissents; coordinator items C1 to C28. §7.6 gains one locator-presentation row (RC-ADJ-B03-08, VI-R9 ND-1), and its counts are updated. §10 item 16 gains the `V04 [s034:p0058]`–`p0059` hits.
- **2026-12-06 — Integration audit follow-up.** The first exact-head repository audit of this package failed on trailing tabs in eight crosswalk rows. The publisher now writes the crosswalk's `characters` column last (§7.6, generation changes). No value changed: all 518 rows parse to the same values by column name, and the other three tables are byte-identical.
