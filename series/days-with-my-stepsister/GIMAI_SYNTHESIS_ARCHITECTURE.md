---
title: "Days with My Stepsister — Synthesis and Corpus Architecture"
artifact_id: GIMAI_SYNTHESIS_ARCHITECTURE
artifact_type: synthesis_architecture
version: "1.6"
status: canonical
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
authority_generation: GIMAI-INITIAL
authority_scope: "Rules for accumulating, reviewing, revising and synthesizing readings; no literary findings"
source_boundary: "Japanese light-novel main volumes V01-V18 and the side volume another days (AD); anime, manga, web and YouTube material, translations and external commentary excluded; the author's essays in AD are a separate creator-statement lane, never evidence about a character"
created: 2026-12-22
last_updated: 2026-12-24
architecture_lifecycle: INITIAL
do_not_use_as_literary_evidence: true
---


# Days with My Stepsister: synthesis and corpus architecture

## 1. Purpose and authority

This document says what corpus the readings build and how it is kept honest. It depends on the [analytical method](GIMAI_ANALYTICAL_METHOD.md) and is governed by the [initiation](../../governance/source-policies/MANGA_ANIME_PROJECT_INITIATION_AND_ARCHITECTURE_POLICY.md), [continuation](../../governance/source-policies/MANGA_ANIME_SEQUENTIAL_EXECUTION_SCOPE_AND_CONTINUATION_POLICY.md), [topology](../../governance/source-policies/MANGA_ANIME_EXECUTION_TOPOLOGY_AND_CAPABILITY_ROUTING_POLICY.md) and archive policies. No earlier architecture exists. Lock and run state are stated only in the [entrypoint](CURRENT_STATE_AND_CORPUS_MAP.md).

The central design problem is to keep several people's partial accounts of the same shared days separate while still building a cumulative understanding of each person and of what they work out between them.

## 2. Source model

| Lane | Contents | Rule |
|---|---|---|
| Main | V01–V18, Japanese EPUB, one volume per atomic transaction, in numeric order | The only lane that advances the high-water mark |
| Volume bonus | The digital bonus story inside each EPUB | Part of that volume's witness, read last and kept under its own heading |
| Side volume | AD, *another days*, divided into sixteen neutrally numbered items | The two stories are admitted at the points fixed in the source lock, inside the transaction of the main volume each follows, after that volume's reading is frozen. The author's essays in the same volume are creator commentary and are read together after V18 |
| Apparatus | Afterwords, previews, notices, colophon, covers | Inventoried; creator statements stay creator statements |
| Excluded | Anime, manga, web and YouTube material, translations, external commentary | Admitted only by an owner-authorized revision of this section and the source lock |

The side volume was issued after most of the main volumes, so its stories may have been written with later knowledge. Story time decides where a story is considered; the latest event or disclosure it presupposes can only move that point later, never earlier. A story whose place cannot be established is read after V18. Evidence from AD is always cited as AD and never backdated into a frozen volume reading. If a story contradicts a main volume, record both and open a `CONTRADICTION` claim.

A later adaptation lane would get its own witness identities, readings and state records. It would be compared with the prose corpus, not merged into one continuity.

## 3. Artifacts

| Artifact | Responsibility | State |
|---|---|---|
| [Entrypoint](CURRENT_STATE_AND_CORPUS_MAP.md) | Present authority, lock, run, next operation | Mutable |
| [Source inventory and lock](GIMAI_SOURCE_INVENTORY_AND_LOCK.md) | Witness identity, hashes, coverage classes, AD admission table, locator rules | Mutable; receipts append-only |
| [Chronology and knowledge ledger](GIMAI_CHRONOLOGY_AND_KNOWLEDGE_LEDGER.md) | Story calendar, narrating positions, overlapping accounts, who knows what and when | Mutable |
| [Character, relationship and voice ledger](GIMAI_CHARACTER_RELATIONSHIP_AND_VOICE_LEDGER.md) | People, directed ties, agreements, ordinary life, voice, monograph qualification | Mutable |
| [Row history of the character ledger](GIMAI_CHARACTER_LEDGER_ROW_HISTORY.md) | Replaced cells of that ledger, kept as they stood; divided from it on 2026-12-23 for size | Append-only |
| Row history of the claim register ([part 1](GIMAI_CLAIM_REGISTER_ROW_HISTORY_01.md)) and of the chronology ledger ([part 1](GIMAI_CHRONOLOGY_LEDGER_ROW_HISTORY_01.md)) | Replaced cells of these two, divided from them on 2026-12-24 for size | Append-only |
| [Claim, evidence and forecast register](GIMAI_CLAIM_EVIDENCE_AND_FORECAST_REGISTER.md) | Cross-volume claims, revisions, counterevidence, themes, prospective forecasts and outcomes | Mutable; history append-only |
| [Transaction and readiness register](GIMAI_TRANSACTION_AND_READINESS_REGISTER.md) | Bootstrap record, gate decisions, one row per transaction, checkpoints, open obligations | Append-only rows |
| `readings/GIMAI_Vnn_DEEP_READING.md` | The integrated volume reading | Frozen at acceptance |
| `readings/GIMAI_AD_Snn_SUPPLEMENTAL_READING.md` | The reading of one side story, or of adjoining stories sharing an admission point | Frozen at acceptance |
| `readings/GIMAI_AD_CREATOR_COMMENTARY.md` | Analysis of the author's essays after V18, compared with the readings | Frozen at acceptance |
| `transactions/GIMAI_TX_Vnn.md` | Participants, exposure, independent findings, review, reconciliation, limits | Frozen at acceptance |
| [`transactions/GIMAI_SYNTHESIS_RUN_01.md`](transactions/GIMAI_SYNTHESIS_RUN_01.md) | Scope, evidence basis, topology, gates and state of the post-sequential run | Mutable until the run closes |
| `transactions/GIMAI_SYN_REVIEW_<PHASE>.md` | Reviews of the later artifacts, dispositions, tests of monographs and models | Append-only |
| `audits/GIMAI_SYNTHESIS_READINESS_AUDIT.md` | Independent audit of the evidence before synthesis | Frozen at acceptance |
| `specialists/GIMAI_SPECIALIST_<TOPIC>.md` | Cross-volume studies | Current until superseded |
| `monographs/GIMAI_<PERSON>_CHARACTER_MONOGRAPH.md` | Self-contained portraits | Current until superseded |
| `relationships/GIMAI_REL_<TIE>.md` | Studies of a tie or of the household | Current until superseded |
| `synthesis/GIMAI_FULL_SERIES_SYNTHESIS.md` | The integrated interpretation | Current until superseded |
| `reconstruction/GIMAI_<PERSON>_RECONSTRUCTION_MODEL.md` | Operational models, indexed by story time | Current until superseded |

Classes named by a path pattern come into being only with real content. Volume readings use `artifact_type: deep_reading`; side-story readings and the creator commentary use `canonical_chronological_supplemental_reading`.

## 4. Responsibility matrix

| Dimension | Captured in each reading | Cumulative home | Final destination | State |
|---|---|---|---|---|
| Focalization, overlapping accounts | Yes | Chronology and knowledge ledger | Narration specialist | Initialized |
| Story calendar and disclosure order | Yes | Chronology and knowledge ledger | Full synthesis | Initialized |
| Character state and development | Yes | Character ledger | Monographs | Initialized |
| Directed relationships and agreements | Yes | Character ledger | Relationship specialist, monographs | Initialized |
| Ordinary life and preferences | Yes, always | Character ledger | Monographs, ordinary-life specialist | Initialized |
| Japanese voice | Yes | Character ledger | Voice specialist, monographs | Initialized |
| Family, school, work and money as settings | When present | Character ledger; claims if cross-volume | Social-setting section of synthesis | Initialized |
| Themes | Yes | Claim register | Full synthesis | Initialized |
| Claims, revisions, counterevidence | Yes | Claim register | All later work | Initialized |
| Forecasts and outcomes | Yes | Claim register | Method review | Initialized |
| Illustrations | When inspected | Reading only, unless a claim needs them | Local evidence | Local |
| Coverage and reconstruction readiness | Yes | Transaction register; character ledger | Readiness audits | Initialized |

Story-time state and disclosure-time knowledge are separate columns in the ledgers. A fact revealed in V06 about an event in V02 is entered with both positions.

## 5. Multi-agent reading configuration

This is the standing configuration required by topology section 4.1. Roles are not tied to a provider. Every participant works in a separately initialized context with its own access to the source.

| Role | Work in each volume |
|---|---|
| Principal and integrator | Reads the entire admitted volume and opens its illustrations; writes first-pass notes before seeing other contributions; writes the integrated reading; reconciles every contribution and review finding; is the only analyst who writes shared ledgers |
| Character and relationship specialist | Characterization, cognition, action, directed relationships, negotiations, ordinary conduct, secondary characters, counterexamples |
| Narration, chronology and Japanese specialist | Focalization, differing accounts, knowledge boundaries, dates and elapsed time, form, original wording |
| Independent critical reviewer | Chooses and records diagnostic passages from the source before seeing the draft; then tests material claims, locators, attribution, chronology, coverage, missing ordinary-life evidence and unresolved ambiguity |
| Coordinator | Admission, assignments, mechanical checks of quotations and locators, repository validation, commits and the entrypoint. Contributes no interpretation |

Side stories: an AD story of about ten thousand characters or fewer is a bounded unit eligible for the reduced configuration, a principal plus one independent participant who contributes and reviews. Longer side stories, and the creator commentary taken as a whole, use the full configuration. Main volumes never use the reduced one.

Participants receive the current source unit, the governing pair and the accepted ledgers up to the previous unit. From V03 they may also make targeted searches in the source of admitted earlier units, to test a comparison, a count or a claim that something is new; what was searched, and why, is stated in the transaction record. They are not given later units, and the coordinator does not describe them.

## 6. Atomic transaction

1. Recover the high-water mark and entering freeze; admit exactly one volume.
2. Independent first passes by principal and specialists; source-first selection by the reviewer. From V13 each of the four also writes a score sheet before anyone compares: for every rule that is due, the result, the passage and the words of the rule that decide it, from the live row alone. The four sheets go unchanged into one table of the transaction record. In a side story each participant of its configuration writes one, for the rules that reach that text. Whoever changes a result afterward quotes the words of the rule that require the change.
3. Integrated reading by the principal, using the specialists' contributions. Before review the principal tests every sentence that says something is first, only or new, and every sentence that states a cause or motive, against the source including admitted earlier units, then keeps, narrows or labels it. Before a new or changed ledger row is frozen, the admitted volumes are searched backward for passages that contradict it, and located sentences of the reading that no ledger row covers are listed and given a home or a reason. A forecast that a subject will merely not be spoken of is not made: it is met whenever the subject does not come up.
4. Review of the candidate, then a recorded disposition of every finding: adopted, qualified, rejected with reason, or open. Corrected wording is new text: it is checked against its passage and a likely counterexample, and no forecast may be capable of being both met and defeated by the same event. The reviewer then rechecks the corrections and lists any remaining conditions.
5. Mechanical check of quotations, locators and spine coverage.
6. Name-and-reference check, ledger updates, exit freeze.
7. Side stories assigned to this point are admitted only after step 6, so the main volume's exit freeze stays as it was. Each is its own bounded unit within the transaction: confirmation of the placement as the source lock requires; independent contribution and review in the configuration that applies, with the reason recorded when it is the reduced one; mechanical and name checks; a separate frozen reading; and an explicit outcome in the ledgers and forecasts, marked with the item's own identifier. The next main volume opens from the ledgers as they stand after the story.
8. Preflight, one commit for the whole transaction, and advance of the high-water mark and both next-operation fields.

A unit is marked accepted only when the conditions of the recheck are closed. A transaction that fails step 4 or 5 does not advance. A disagreement that the evidence does not settle is recorded as open, not averaged.

## 7. Claims, corrections and conflicting sources

Claims have stable identifiers `GC-nnn`; forecasts `GF-nnn`; chronology entries `GK-nnn`; people `GP-nnn`; directed ties `GR-nnn`; agreements `GA-nnn`; open questions `GQ-nnn`; ordinary-life rows `GL-nnn`; voice rows `GV-nnn`. Identifiers are never reused. A frozen reading is corrected by a dated entry in the claim register, or by an attributable erratum, never by editing it. One exception was made, by the owner's instruction of 2026-12-23: the wording of the twenty-one accepted readings was repaired once, without a change to any claim ([record and bounds](GIMAI_TRANSACTION_AND_READINESS_REGISTER.md#editorial-repair-register-of-the-readings)). Current interpretation is the latest state in the register, with the earlier wording kept.

From V03 a ledger row states the current position, with at most three locators in a cell. A cell may hold four or five where each carries something the others do not: a different person, date or half of a claim, an exception, or a passage restored at a review. A cell that would need more is split or folded. A volume adds to an existing row only when its state, its confidence or its strongest rival changes, or when a fact in it does. Wording and evidence that are replaced move unchanged to the dated history of the same file. Ordinary-life and voice rows are kept one to a person and subject, and secondary people receive such rows, and tie rows, whenever a reading develops them. Longer rows from V01 and V02 are folded in this way at V06, V12 and V18 at the latest. Since 2026-12-24 the limit on locators no longer applies: the audit before the synthesis found that folding had left true clauses without a passage in the live row. Every clause that states a fact has its locator beside it; a locator that no clause needs is left out.

From V07 a registered weakening condition is treated as a test, like a frozen forecast. For every live claim a volume bears on, the result is entered against the wording as registered: met, partly met, not met or not testable; a rule that counts says "not scored" where its number is not reached. A result that is met bears on the claim's state and confidence. Only then may a better condition be registered, dated and in force from the next unit. A condition is never dropped or reworded because it turned out to be met.

From V13 four further rules hold. (1) Every live condition gets its own result line in the transaction record. For an older condition without an end the line names the nearest passage in the volume, or says "nothing". (2) A rule that counts states the order of looking: what one event decides alone, what two decide, and when it is not scored; it is tried on exactly one event for and one against. A gap found later is closed by a dated sentence after the registered words, in force from a unit that nobody has opened. (3) A result supports a claim only if the test could still have failed when it ran and a passage is named that could have made it fail. When a condition is met, what remains of the claim keeps only the confidence that its own evidence gives it. When a rule is renewed with a longer window, the record says whether that makes the claim easier or harder to keep. (4) `OPEN` means that a claim can be revised, not that a test is running; the register says which claims have a live test, and the list is brought up to date with every volume that closes or registers one.

The governing argument of a volume stays in its reading. It receives a claim row only if it says something that a later volume could contradict and that no live claim says already.

A question the evidence leaves open, and which a later volume could settle, is entered under open questions in the claim register, with where it opened, the evidence so far, what would settle it, and its state.

Contradictions are classified before they are resolved: difference of viewpoint, ignorance, concealment, error of memory, later textual change, side-story retrospection, or genuine inconsistency.

## 8. People, monographs and reconstruction

Person-level synthesis is within scope. The [self-contained monograph standard](../../governance/source-policies/MANGA_ANIME_PROJECT_INITIATION_AND_ARCHITECTURE_POLICY.md#self-contained-character-monograph-standard) applies. Qualification decisions are recorded in the character ledger with the standard outcome vocabulary, at checkpoints and no later than specialist readiness. Any person with differentiated evidence is assessed, including parents, friends, colleagues and teachers. Monographs will live at `monographs/GIMAI_<PERSON>_CHARACTER_MONOGRAPH.md`. They draw on the ledgers and must return to the source for load-bearing claims.

Relationship studies are written when a tie raises questions no single portrait answers. Their unit is the tie or the household, not either person. Machine-facing reconstruction material comes after the monographs, is time-indexed, states what is unknown, and claims no capability grade. Neither kind is produced during sequential admission.

An operational model follows the [generic character reconstruction method](../../governance/analytical-methods/GENERIC_CHARACTER_RECONSTRUCTION_METHOD.md). It gives, for each state of story time, what the person knows, whom they are tied to and how they act, and it keeps later knowledge out of earlier states. One person has one model with dated states, unless the evidence requires a division. Each model is tested by a reviewer on situations the reviewer has drawn from the source; a fit to known scenes is reported as retrospective.

## 9. Checkpoints

A review follows V02, to test whether the method and ledgers capture what the source offers. Checkpoints follow V06, V12 and V18. Each asks whether evidence is reaching its home, whether claims rest on one viewpoint only, whether secondary people and ordinary life are being lost, and whether a ledger or specialist is needed or unneeded. The outcome is a row in the transaction register and, from the checkpoint after V12, a public record beside the transaction records. A review can lead to a dated amendment here; it does not stop the run unless it finds a blocker.

## 10. Order of later work and completion gates

1. **Sequential completion:** V18, both side stories and the creator commentary closed.
2. **Ledger reconciliation:** claims, chronology and open obligations audited.
3. **Specialist readiness:** qualification recorded for every person with differentiated evidence, and role gaps named.
4. **Specialists and monographs:** anticipated topics are narration and differing accounts; negotiation, family and care; Japanese voice; ordinary life. Each may be confirmed, merged or dropped on the evidence.
5. **Full synthesis readiness:** specialists reconciled, no qualified person without a monograph unless listed as outstanding.
6. **Validation and release:** self-containment and fidelity reviews, then any freeze.

Reaching V18 authorizes none of the later stages by itself. The owner authorized stages 2 to 6 and the operational models on 2026-12-24, as run [`GIMAI-SYN-01`](transactions/GIMAI_SYNTHESIS_RUN_01.md). In that run an independent audit of the evidence comes first and is a gate: no study, monograph or model is written before it is accepted. The four studies come before or beside the monographs, the relationship studies after the monographs they rest on, the full synthesis after all of these, and the models last. A frozen evidence snapshot is handed to a fresh synthesis session under the [handoff contract](../../governance/source-policies/MANGA_ANIME_ANALYTICAL_HANDOFF_AND_INTEGRATION_CONTRACT.md).

## 11. Reasoning classes and ownership

Volume and side-story readings and their review: `SUBSTANTIVE_ANALYSIS`. Checkpoints, monographs and specialists: `DEEP_SYNTHESIS`. Full synthesis and architecture review: `PREMIUM_QUALITY_FIRST`. Hashing, extraction and checks: `ROUTINE_FAST`. Sequential work runs locally beside the sources; retrospective synthesis may move to a fresh session anywhere the evidence can be read.

## 12. Amendment

A ledger or specialist is added when a dimension recurs, accumulates evidence of its own and has no adequate home. The change is dated here and noted in the transaction register. Earlier volumes are re-read only when a material gap cannot be repaired from the readings and targeted source checks.

## Revision history

- 1.0, 2026-12-22: initial architecture.
- 1.1, 2026-12-22: amendments from the review after V02 to sections 5 (targeted searches of admitted units), 6 (tests before review, recheck of corrections, condition for acceptance) and 7 (open questions, new identifiers, length and history of ledger rows). In force from V03. The method is unchanged. Section 6, step 7 now sets out how a side story is closed, and section 2 excludes external commentary only, following a review of the published foundation.
- 1.2, 2026-12-23: amendments from the checkpoint after V06 to section 7 (results of registered weakening conditions) and section 6, step 3 (search backward before a row is frozen; forecasts that a subject will not come up). In force from V07. The method is unchanged.
- 1.3, 2026-12-23: section 7 allows four or five locators in a cell under a stated condition. When the rows were folded after V06, 29 cells kept four or five so that no support was lost; the rule had no such exception.
- 1.4, 2026-12-23: amendments from the [checkpoint after V12](transactions/GIMAI_CHECKPOINT_V12.md) to section 6, step 2 (score sheets written before any comparison), section 7 (a result line for every live condition, order of looking, what a result can support, meaning of `OPEN`, no automatic claim row for the argument of a volume) and section 9 (a public record of the checkpoint). In force from V13. The method is unchanged.
- 1.5, 2026-12-23: section 7 names the one exception to the freezing of readings, the editorial repair that the owner authorized. The rule itself is unchanged.
- 1.6, 2026-12-24: sections 3, 8 and 10 provide for the later stages, which the owner has now authorized: homes for the audit, the studies, the relationship studies, the synthesis, the models and the reviews; the audit as a gate; rules for operational models. Section 7 lifts the limit on locators in a cell. The row histories stand in files of their own, one series for each ledger; a new numbered part is opened before a file reaches the size the repository admits. The rules for readings are unchanged.
