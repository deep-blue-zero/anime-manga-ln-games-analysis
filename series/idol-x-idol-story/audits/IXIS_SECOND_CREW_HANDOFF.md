---
title: "IDOL x IDOL STORY! — Handoff to the second crew"
series: idol-x-idol-story
artifact_id: IXIS_SECOND_CREW_HANDOFF
artifact_type: handoff
generation: IXIS-G1
version: "1.1"
status: canonical
authority_scope: "For the owner, and for the second crew after its blind freeze: order of reading, freeze and comparison, what may be opened when, what is in dispute, and what the first crew owes; no new finding"
run_id: IXIS-RUN-20261228-V01-V12
source_boundary: "Japanese collected volumes V01 to V12 (IXIS-JP-V01-W01 to IXIS-JP-V12-W01), the assigned corpus; the end of the supply and not of the work"
basis_commit: "e295e56a387847d5f0b8dbf74bd17bb812c31cb0"
canonical_home: series/idol-x-idol-story/audits/IXIS_SECOND_CREW_HANDOFF.md
created: 2026-12-29
last_updated: 2026-12-29
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
do_not_use_as_literary_evidence: true
recommended_reasoning_class: DEEP_SYNTHESIS
---

# Handoff to the second crew

**NOT TO BE OPENED BY THE BLIND CREW.** Whoever is to read the twelve volumes independently stops here. This page names persons, events and disputed readings. The crew receives a copy of the text of the [neutral baseline](IXIS_BLIND_CREW_BASELINE.md) and opens this page only when its own reading is frozen. Until then the page is for the owner.

## 1. Start here

**Purpose.** A second crew reads the twelve volumes on its own, freezes the result, compares it with the products of the first crew, proposes corrections and writes the final versions.

**Producer and receiver.** The producer is the first crew: a principal who read every page, and separate contexts for specialist reading, review, portraits, studies, synthesis, models, tests and validation, all of one model family. The receiver is a second crew of the owner's choice. Readers of another kind, or a person who reads Japanese, would test more than a crew of the same kind can.

**Entrypoint.** [Current state and corpus map](../CURRENT_STATE_AND_CORPUS_MAP.md), after the freeze.

**Next authorized action.** None follows from this page. The owner appoints the crew and hands over the neutral material. The question of the order of opening is answered ([§8](#s8)).

```yaml
handoff_id: IXIS-HANDOFF-20261229-FIRST-PASS
handoff_version: "1"
stage_id: IXIS-RUN-20261228-V01-V12-CLOSEOUT
stage_state: READY_FOR_HANDOFF
execution_topology: HYBRID_STAGED
project_root: series/idol-x-idol-story
canonical_entrypoint: series/idol-x-idol-story/CURRENT_STATE_AND_CORPUS_MAP.md
owner_authorization:
  instruction_reference: "Owner's instruction of 2026-12-28, named in the entrypoint"
  approved_operation: "Continuous reading of V01 to V12, first-pass closeout, handoff to a second crew"
  source_boundary: "IXIS-JP-V01-W01 to IXIS-JP-V12-W01"
  permitted_write_paths: [series/idol-x-idol-story/]
  continuation_mode: continuous_sequential
  terminal_boundary: V12
base_snapshot:
  repository: deep-blue-zero/anime-manga-ln-games-analysis
  branch: series/idol-x-idol-story
  commit: "e295e56a387847d5f0b8dbf74bd17bb812c31cb0"
  neutral_commit_for_blind_reading: 9eb67bb6658418caf072941785c9e7ce7da2e19a
  source_inventory_reference: IXIS_SOURCE_INVENTORY.md
  source_inventory_revision_or_hash: "Version and digest at the frozen commit: IXIS_EVIDENCE_MANIFEST.md"
  governing_method: IXIS_ANALYTICAL_METHOD.md
  governing_architecture: IXIS_SYNTHESIS_ARCHITECTURE.md
  policy_references:
    - governance/source-policies/MANGA_ANIME_ANALYTICAL_HANDOFF_AND_INTEGRATION_CONTRACT.md
    - governance/source-policies/MANGA_ANIME_EXECUTION_TOPOLOGY_AND_CAPABILITY_ROUTING_POLICY.md
    - governance/source-policies/MANGA_ANIME_PROJECT_INITIATION_AND_ARCHITECTURE_POLICY.md
producer:
  role: "Principal and integrators of the first crew"
  surface: "Command-line agent with separate contexts"
  tool_runtime_location: "owner-controlled workstation"
  model_label_observed: "claude-opus-5-6 for the closing contexts; the settings of the others were not observed"
  reasoning_control_observed: null
receiver:
  role: "Second crew: independent reading, comparison, final versions"
  repository_operator: null
  remaining_required_capabilities:
    - "Still images at native size"
    - "Japanese with vertical lettering and furigana"
    - "Private access to the twelve packages, supplied by the owner"
```

### What is opened when

| Stage | The crew has | It does not have |
| --- | --- | --- |
| 1. Preparation | The text of the neutral baseline, the unpacked neutral commit, the packages and their digests, the assignment, the general rules of the repository | Everything else of this project |
| 2. Blind reading | The volumes, in order, the story pages of all twelve before any apparatus, and its own records. If it wants to test models of its own, it writes the forecasts at the end of V10 and commits them before it opens V11 | The same |
| 3. First freeze | Its readings, its list of qualified persons and its general findings, in one commit whose identifier and date it reports to the owner | The same |
| 4. Second freeze, if the crew means to write portraits, studies or a synthesis of its own | These products, committed in the same way | The same. This stage may be left out, but once stage 5 has begun it cannot be made up for |
| 5. Opening | This page, the [closeout](IXIS_FIRST_PASS_CLOSEOUT.md), the [manifest](IXIS_EVIDENCE_MANIFEST.md); then checkpoints, readings and ledgers | The portraits, studies and synthesis, until the readings have been compared |
| 6. Comparison | Everything tracked. The first crew's raw notes on request to the owner | Nothing |
| 7. Final versions | The comparison, both sets of products, the pages | A volume after V12, unless the owner authorizes it |

The order of stages 5 and 6 matters, because whoever has read the synthesis will find its two questions on every page. [§6](#s6) below names them. A crew that wants to compare the readings without them leaves out §§6 to 8 until that is done.

**Rule of the comparison.** Each disagreement is settled on the printed page, opened at native size by somebody who has not written either version. That two crews agree is weak evidence if they are of one kind. Where both readings remain possible the point stays open, and both are recorded.

## 2. Source and knowledge boundary

The twelve witnesses are the Japanese digital editions of V01 to V12. The story in the supply ends at V12 i0197. By its own account the first crew connected the title vaguely with an audition and knew no person, event or outcome; what the model may have met in training cannot be tested. It used no adaptation, translation, serial version, summary or later volume, and did not check whether they exist.

A second crew writes down before V01 what it knows of the author, the work and other idol series.

## 3. Input manifest and reading coverage

| Input | Path | State | Limit |
| --- | --- | --- | --- |
| Frozen products | [Manifest](IXIS_EVIDENCE_MANIFEST.md) | Every file with version, bytes, Git blob and SHA-256 at the frozen commit | Later changes are drift and are looked at first |
| Neutral commit | [Baseline](IXIS_BLIND_CREW_BASELINE.md) | On `main`; nine files of this project | Its index line in `governance/` was older than the project's own files |
| Witnesses | [Source inventory](../IXIS_SOURCE_INVENTORY.md) | Bound to private digests | Supplied by the owner only |
| Pages read | [Source-completion audit](IXIS_SOURCE_COMPLETION_AUDIT.md), [final validation, §6](IXIS_FINAL_VALIDATION.md#s6) | 2,450 images by the principal; by the strict count 941 of the 2,270 story pages by a second reader as well | 1,299 with one reader, 30 seen by a second at half size |
| Raw notes, reviews, logs | Private evidence plane | One copy | To be secured by the owner |

## 4. Artifacts

**Delivered.** Twelve readings and checkpoints, the reconciliation, four ledgers, five audits, twenty-one portraits, four studies, one synthesis, eighteen sets of register, evidence map, model and validation record, and the coverage record. Paths and digests stand in the manifest, verdicts and limits in the [closeout, §8](IXIS_FIRST_PASS_CLOSEOUT.md#s8). Their status is that of accepted products of a first pass whose evaluation readiness is PENDING_AUDIT.

**Expected.**

| Product of the second crew | Content |
| --- | --- |
| Frozen reading | Twelve volumes, with exposure, forecasts, open points and pages opened |
| Comparison | Agreement, difference and gap, each with page, decision and ground; what either crew missed; what changes in claims, portraits, studies, synthesis and models |
| Corrected or new final versions | With their own acceptance. Accepted readings and checkpoints of the first pass receive errata and stay as history |
| Decision on readiness | A proposal to the owner for the field `evaluation_readiness` |

## 5. Evidence channels

| Channel | Requirement | State in the first pass |
| --- | --- | --- |
| Page image at native size | REQUIRED | COMPLETE_FOR_DECLARED_SCOPE for the principal, PARTIAL for a second reader |
| Japanese text on the page | REQUIRED | COMPLETE_FOR_DECLARED_SCOPE; read from the images; no person has checked it |
| Covers, charts, sheets, afterwords, colophons | REQUIRED, apart from the story | COMPLETE_FOR_DECLARED_SCOPE; kept as paratext |
| Printed copy, second digital edition | OPTIONAL | UNAVAILABLE |
| Sound, movement, adaptation | OUT_OF_SCOPE | NOT_APPLICABLE. Nothing in the products says how a song sounds |

<a id="s6"></a>

## 6. What the first pass holds, and what is in dispute

**From here on the page tells the story.**

**Do not redo without need:** the binding of the files, the map of images and chapters, the classes of apparatus, the count of the orders of rank, the check of quotations by script.

**Preserve unless a page speaks against it:** the order of authority (page, last revision row, reconciliation, reading, checkpoint), the numbers of claims and rows, the frozen forecasts and registers with their failures, and the strongest rival beside each thesis.

### 6.1 What is at stake

| Finding | Where | Standing | What a second reading could overturn |
| --- | --- | --- | --- |
| How good somebody is and what she wants are two questions, and an answer to one does not turn into an answer to the other | [Synthesis](../studies/IXIS_SERIES_SYNTHESIS.md), §§3 and 13 | INFERENCE, MODERATE to HIGH | If the crew's own list of turning points has several that consist in a higher estimate of one's worth, the thesis has to be cut down |
| The contest runs in the open beside interests that the entrants do not know | [Reconciliation, §11](../checkpoints/IXIS_LONGITUDINAL_RECONCILIATION.md#11-general-findings); [study of the audition](../studies/IXIS_AUDITION_INSTITUTION_AND_KNOWLEDGE.md) | The best supported general finding | An entrant who is told and was overlooked; a result that a secret act did change |
| Strained words about a relationship are mostly not said to the person concerned while the strain lasts; of feelings in general this is not true | [Study of relationships](../studies/IXIS_DIRECTED_RELATIONSHIPS.md), §3 | 125 occasions coded once: 58 to the face, 23 only to others; of 38 strained ones 11 to the face | A second coding |
| Of the thirteen who remain four have changed the difficulty with which they came, three in part, six are not shown to have done so | [Convergence record, §5](IXIS_CONVERGENCE_RECORD.md) | INFERENCE, LOW to MODERATE; one coder | A second coding; another statement of what each one's difficulty is |
| A page shows a song by its hearers, by lettering and by posture, and never vouches for its quality | [Study of page form](../studies/IXIS_PAGE_FORM_AND_DEPICTED_PERFORMANCE.md) | OBSERVATION as searched | A narration in its own voice that calls a performance good |

### 6.2 The rivals to the main thesis

1. **There is one question only, to be found worthy.** The strongest. Karin wants her mother's acknowledgement, Tsubasa his father's, Mimi wants to be told that she sings well. Test it on V08 i0191–i0192 (Mimi and Anon on the beach), V10 i0104 and V11 i0081 (Tsubasa).
2. **Defeat opens the mouth.** Test it on the steps of Karin and Hibana.
3. **It is the manner of serials** that wounds stay open and heroines are modest. The first crew could not refute this from twelve volumes; its reply rests on one clear case among the entrants, Karin at V05 i0100, and is LOW.

### 6.3 Disputed or open passages

A crew that has settled one of these before it opens this page has done more for the comparison than one that settles it afterwards.

| Passage | Readings | First pass |
| --- | --- | --- |
| V05 i0183–i0193: does Mimi know that the silent girl in glasses was Ibuki? | She has guessed it and lets it rest; she tells an innocent memory to the one whom it concerns | UNRESOLVED |
| V06 i0058–i0059: how Yuri comes by her place in the fourth bout | Won from Mimi; given to her | UNRESOLVED |
| V06 i0137 P1 | A line of the song; Michiru's own voice or thought | UNRESOLVED |
| V06 i0181–i0184: Aria speaks for Yuri before the judges | Yuri hears it; only the table and the reader do | Not shown |
| V05: Karin breaks down | A rumour had undermined her; Aria broke her on purpose | Both facts stand, the shares are UNRESOLVED |
| V08 i0010–i0014: Kaede's pact | A feint; a mother's bargain | The feint, MODERATE |
| V09 i0147–i0155: what frees Karin's singing, and does she hear Michiru or only see her fist? | Three accounts, one of them Aria's | Kept apart; the hearing UNRESOLVED (IXIS-C0111) |
| V09 and V10: does Tsubasa's mark favour Mimi's team, and is Aria partial to Mimi? | He had announced a favour to Aria as a taunt; the mark may be an honest one | OPEN (IXIS-C0110) |
| V10 i0166–i0185: Suzu goes on in the power cut | Her own step; Shuri carries her | Open |
| V12 i0018–i0027: where Aria comes from | One man names a mother and hints at a father | His word only |
| V12 i0160 P5: 「ミュートしてた」 ("I'd muted it"), Ritsu | What she had muted | The page names no object |
| The kind of Ibuki's attachment to Mimi, V01 to V12 | Friendship, admiration, love | AMBIGUOUS, as a finding |

Four further points concern only what a page shows: the figure with cat's ears at V01 i0149 P2, the speaker of V06 i0127 P1, the person against whom Karin's "I won't lose!" is meant (V05 i0100), and a balloon's tail at V09 i0191 P4.

**Known weaknesses.** The [closeout, §12](IXIS_FIRST_PASS_CLOSEOUT.md#s12), lists them, among them the last corrections and the records of the freeze, which nobody has read independently. For the comparison three weigh most: the pages with one reader, the counts by one coder, and the models' authors who knew three facts about V11 and V12.

## 7. Claims

No claim is changed by this handoff. The transitions made during the closeout stand as rows IXIS-CR-0340 to the last in the [claim ledger](../IXIS_CLAIM_REVISION_LEDGER.md), and its section "Reconciliation at V12" gives for each of the 147 claims the accepted wording and whether a synthesis may use it. Four movements deserve attention first:

| Finding | Earlier | Transition | Now |
| --- | --- | --- | --- |
| What concerns a person is told elsewhere than to her | A general rule | DOWNGRADE | A tendency for strained words |
| Few of the thirteen have left their difficulty, and mostly the hearer or the purpose has changed | Fifth general statement | REVISE | Four, three and six; the second half dropped |
| These persons are moved by being addressed | First thesis of the synthesis. It had asked that a call come first in half of the steps | REJECT | A call comes first in eighteen of forty-four. The present thesis replaced it ([synthesis, §5.1](../studies/IXIS_SERIES_SYNTHESIS.md)) |
| Reply to the rival of the serial | MODERATE | DOWNGRADE | LOW |

<a id="s8"></a>

## 8. Obligations and questions

**A question that only the owner could answer. Answered on 2026-12-29: a general order, the story first and the apparatus afterwards.** V02 i0192–i0212 follow the last story page: an afterword (i0192–i0195), a page with the logo (i0196) and sixteen character sheets that exist only in the digital edition (i0197–i0212). The sheets name traits of the entrants which later volumes bring out. The first crew opened them after the story of V02 and gave less credit to forecasts that touch them. These were the choices.

| Choice | For it | Against it |
| --- | --- | --- |
| A bare order: "V02 i0192 to i0212, and in every volume all apparatus after the story, are opened after the story pages" | The crew's forecasts stay clean | It gives no content, but shows that the first crew found something in these images |
| A general order for all volumes, without numbers: "the story pages first, all apparatus afterwards" | The same protection; the inventory of the neutral commit already asks that profiles and afterwords be kept apart | The crew must recognize the apparatus by itself |
| No word | No trace of the first crew | The crew meets the sheets unwarned, on the way to V03 |

The first crew had recommended the second, and the owner chose it. The [baseline](IXIS_BLIND_CREW_BASELINE.md) carries it from version 1.1 on, for all twelve volumes and without a number: the story pages of every volume come before any apparatus. Whoever hands over the text adds nothing about V02. The baseline, this page, the closeout and the entrypoint were changed for this after the closing commit; the [manifest](IXIS_EVIDENCE_MANIFEST.md) gives their state at that commit.

**What the comparison should answer.**

| No. | Question | Pages | Accepted when |
| --- | --- | --- | --- |
| H1 | Do the 1,299 pages with one reader show what the readings say? | Listed in the [closeout, annex](IXIS_FIRST_PASS_CLOSEOUT.md#annex) | Differences are listed page by page |
| H2 | Does the main thesis survive a list of turning points made without it? | The crew's own list | Both lists stand side by side |
| H3 | Do a second coding of the 125 statements and of the thirteen agree with the first? | [Study 1](../studies/IXIS_DIRECTED_RELATIONSHIPS.md), [convergence record, §5](IXIS_CONVERGENCE_RECORD.md) | The agreement is counted and each difference is explained |
| H4 | Which persons does the crew hold ready for a portrait, without the first list? | Its first freeze | The differences from the 21 and 17 are explained |
| H5 | Is the English of load-bearing quotations right? | The quotations of synthesis and portraits | Checked by a person who reads Japanese |
| H6 | Which rules of the models does the crew's own knowledge of a person contradict? | [Coverage record, §3](../reconstruction/IXIS_RECONSTRUCTION_COVERAGE.md) | Contradictions are entered as findings; a rule is changed only in a new version |

**Not to be claimed before that:** that two crews agree; that a model foretells conduct; that the pages lack something, beyond the statement that it was not found; how the story ends.

**Needs a new authorization:** V13 or any later volume, any adaptation or translation, any comparison with another work.

## 9. Producer closeout

- [x] The documents exist and were read back from the frozen commit by script.
- [x] The manifest was made from that commit, and each row was compared with it.
- [x] Source boundary and coverage are stated as observed.
- [x] Names, locators and quotations were checked by script and by reviewers, as each record says.
- [x] The editorial check of the [contract](../../../governance/source-policies/MANGA_ANIME_ANALYTICAL_HANDOFF_AND_INTEGRATION_CONTRACT.md), section 15.6, was made; its scope follows.
- [x] Unresolved work and its owners are named ([closeout, §13](IXIS_FIRST_PASS_CLOSEOUT.md#s13)).
- [x] No statement about publication or tests goes beyond what was observed.

**Scope of the editorial check.** Each reading, portrait, study, the synthesis and each model was checked by its author and its reviewer, and the results stand in the checkpoints, the acceptance record and the validation records. The final validator read the synthesis in full and twelve sections of other documents as a sample. For the four records of the freeze the whole text was read for names, references, attribution, language and register.

**Material findings.** In the products: one error of attribution met by the final validator, repaired (INCORRECT_IDENTITY_OR_ATTRIBUTION; the wording on hoarseness in V12 i0111 P4 had been given to the doctor). Descriptions that stand for names are kept where the role matters or no name is given (JUSTIFIED_ROLE_REFERENCE, SOURCE_REQUIRED_ANONYMITY). In the records of the freeze: none open.

**Scope of completion.** First pass V01 to V12 with closeout. Not included: publication, repository audit, a check by a person, grading.

```yaml
producer_closeout:
  stage_state: READY_FOR_HANDOFF
  repository_checks: "Author preflight, prepare_commit --check and git diff --cached --check passed on the staged index"
  repository_integration_audit: NOT_RUN
  published_commit: null
```

## 10. Receiver acceptance and drift check

To be filled in by the receiver after its own freeze.

**Transfer verified:** not yet
**Current target commit:** not yet
**Base drift:** not yet
**Decision on receipt:** not yet
**Permitted next action:** not yet

## 11. Integration receipt

```yaml
integration_receipt:
  accepted_outputs: []
  rejected_or_deferred_outputs: []
  material_claim_revisions: []
  remaining_required_obligations: [independent_second_reading, comparison, final_versions]
  semantic_review_scope: null
  semantic_acceptance: NOT_REVIEWED
  accepted_scope: null
  blocking_findings: []
  repository_checks: NOT_RUN
  published_branch: null
  published_commit: null
  remote_readback: NOT_PERFORMED
  main_integration_commit: null
  authority_promotion: NOT_PERFORMED
  retained_provenance_location: "Private, with the owner: packages, digests, page notes, reviews, logs"
```

The review named by `semantic_acceptance` is that of the receiver. The acceptance within the first pass stands in the [closeout](IXIS_FIRST_PASS_CLOSEOUT.md) and does not replace it.
