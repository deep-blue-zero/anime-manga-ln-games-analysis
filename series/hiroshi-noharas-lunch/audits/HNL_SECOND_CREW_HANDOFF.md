---
title: "Style of Hiroshi Nohara's Lunch — handoff to the second crew"
series: hiroshi-noharas-lunch
artifact_id: HNL_SECOND_CREW_HANDOFF
artifact_type: handoff
generation: HNL-G1
version: "1.1"
status: canonical
authority_scope: "For the owner, and for the second crew after its blind freeze: order of reading, freeze and comparison, what may be opened when, what is in dispute, and what the first crew owes; no new finding"
run_id: HNL-RUN-20261228-V01-V15
source_boundary: "HNL-JP-V01-W01 through HNL-JP-V15-W01, chapters 1 to 135; the end of the supply and not of the work"
basis_commit: "af4bb69e1cf61984ae132a98a33674604b608174"
canonical_home: series/hiroshi-noharas-lunch/audits/HNL_SECOND_CREW_HANDOFF.md
created: 2026-12-30
last_updated: 2026-12-30
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
do_not_use_as_literary_evidence: true
recommended_reasoning_class: DEEP_SYNTHESIS
---

# Handoff to the second crew

**NOT TO BE OPENED BY THE BLIND CREW.** Whoever is to read the fifteen volumes independently stops here. This page names people, events and disputed readings. The crew receives a copy of the text of the [neutral baseline](HNL_BLIND_CREW_BASELINE.md) and opens this page only when its own reading is frozen. Until then the page is for the owner.

## 1. Start here

**Purpose.** A second crew reads the fifteen volumes on its own, freezes the result, compares it with the products of the first crew, proposes corrections and writes the final versions.

**Producer and receiver.** The producer is the first crew: a principal who opened every page, and separate contexts, that is separate runs of the model with their own instructions and material, for specialist reading, review, checkpoints, studies, portraits, synthesis, models and test, all of one model family. The receiver is a second crew of the owner's choice. Readers of another kind, or a person who reads Japanese, would test more than a crew of the same kind can.

**Entrypoint.** [Current state and corpus map](../CURRENT_STATE_AND_CORPUS_MAP.md), after the freeze.

**Next authorized action.** None follows from this page. The branch has been pushed, and pull request 1277 is open. After its merge the owner appoints the crew and hands over the neutral material, once it has passed the check that the [baseline](HNL_BLIND_CREW_BASELINE.md#what-the-crew-starts-from) prescribes. By 2026-12-30 the first crew had handed nothing over, and nothing in its records shows a second crew. The packages themselves are not handed over, because the navigation lists inside them print the titles of all chapters. The page images have been taken out and digested by script; all 2,484 are the images that the first crew read.

```yaml
handoff_id: HNL-HANDOFF-20261230-FIRST-PASS
handoff_version: "1"
stage_id: HNL-RUN-20261228-V01-V15-CLOSEOUT
stage_state: READY_FOR_HANDOFF
execution_topology: HYBRID_STAGED
project_root: series/hiroshi-noharas-lunch
canonical_entrypoint: series/hiroshi-noharas-lunch/CURRENT_STATE_AND_CORPUS_MAP.md
owner_authorization:
  instruction_reference: "Owner's instruction of 2026-12-28, named in the entrypoint"
  approved_operation: "Continuous reading of V01 to V15, first-pass closeout, handoff to a second crew"
  source_boundary: "HNL-JP-V01-W01 to HNL-JP-V15-W01"
  permitted_write_paths: [series/hiroshi-noharas-lunch/]
  continuation_mode: continuous_sequential
  terminal_boundary: V15
base_snapshot:
  repository: deep-blue-zero/anime-manga-ln-games-analysis
  branch: series/hiroshi-noharas-lunch
  commit: "af4bb69e1cf61984ae132a98a33674604b608174"
  neutral_material_for_blind_reading: "The sixteen files listed with commit, path and SHA-256 in HNL_BLIND_CREW_BASELINE.md, version 1.1, and nothing else of the repository"
  source_inventory_reference: HNL_SOURCE_INVENTORY.md
  source_inventory_revision_or_hash: "Version and digest at the frozen commit: HNL_EVIDENCE_MANIFEST.md"
  governing_method: "HNL_ANALYTICAL_METHOD.md, version 1.4"
  governing_architecture: "HNL_SYNTHESIS_ARCHITECTURE.md, version 1.7"
  policy_references:
    - governance/source-policies/MANGA_ANIME_ANALYTICAL_HANDOFF_AND_INTEGRATION_CONTRACT.md
    - governance/source-policies/MANGA_ANIME_EXECUTION_TOPOLOGY_AND_CAPABILITY_ROUTING_POLICY.md
    - governance/source-policies/MANGA_ANIME_PROJECT_INITIATION_AND_ARCHITECTURE_POLICY.md
producer:
  role: "Principal and integrators of the first crew"
  surface: "Command-line agent with separate contexts"
  tool_runtime_location: "owner-controlled workstation"
  model_label_observed: "claude-opus-5-6 for the integrating contexts; the settings of the others were not observed"
  reasoning_control_observed: null
receiver:
  role: "Second crew: independent reading, comparison, final versions"
  repository_operator: null
  remaining_required_capabilities:
    - "Still images at native size"
    - "Japanese with vertical lettering, furigana and hand lettering"
    - "Private access to the page images of the fifteen packages, supplied by the owner"
```

### What is opened when

| Stage | The crew has | It does not have |
|---|---|---|
| 1. Preparation | The text of the neutral baseline, the folder with the sixteen files on its list, the page images with the list of their digests, the assignment; the folder and the images have passed the check of the baseline immediately before the handover | Everything else of this project |
| 2. Blind reading | The volumes in order, the story pages of all fifteen before any apparatus, and its own records. If it wants to test models of its own, it decides before V01 which volumes and chapters stay closed to their authors, by number and not by content | The same |
| 3. First freeze | Its readings, its list of qualified people and its general findings, in one commit whose identifier and date it reports to the owner | The same |
| 4. Second freeze, if the crew means to write portraits, studies or a synthesis of its own | These products, committed in the same way | The same. The stage may be left out, but once stage 5 has begun it cannot be made up for |
| 5. Opening | This page, the [closeout](HNL_FIRST_PASS_CLOSEOUT.md), the [manifest](HNL_EVIDENCE_MANIFEST.md); then checkpoints, readings and ledgers | Portraits, studies and synthesis, until the readings have been compared |
| 6. Comparison | Everything tracked. The first crew's private notes on request to the owner | Nothing |
| 7. Final versions | The comparison, both sets of products, the pages | A volume after V15, unless the owner authorizes it |

Whoever has read the synthesis will look for its question on every page. A crew that wants to compare the readings without it leaves out sections 6 to 8 below, and sections 2, 3 and 12 of the semantic checkpoint after V15, until that is done. The crew cannot see this table before stage 5. What it has to know of stages 2 to 4 stands in the last section of the [neutral baseline](HNL_BLIND_CREW_BASELINE.md#what-the-crew-is-asked-for).

**Rule of the comparison.** Each disagreement is settled on the printed page, opened at native size by somebody who has written neither version. That two crews agree is weak evidence if they are of one kind. Where both readings remain possible the point stays open, and both are recorded.

## 2. Source and knowledge boundary

The fifteen witnesses are the Japanese digital editions of V01 to V15. The story in the supply ends at V15 i0154. A sixteenth volume is announced and has not been seen. All contexts of the first crew had a general awareness of クレヨンしんちゃん ("Crayon Shin-chan"), some also of an animated version of this work, and wrote down what they remembered. Names of the family, its dog and its town were known before a page gave them. None of it was used as evidence; an expectation that it raised cannot be excluded.

A second crew writes down before V01 what it knows of that work, of this one and of the dishes and chains that such a comic may show.

## 3. Input and coverage

| Input | Path | State | Limit |
|---|---|---|---|
| Frozen products | [Manifest](HNL_EVIDENCE_MANIFEST.md) | Every file with version, bytes, Git blob and SHA-256 at the frozen commit | Later changes are drift and are looked at first |
| Neutral material | [Baseline](HNL_BLIND_CREW_BASELINE.md) | Sixteen listed files from two commits; the first is on `main`, the second on the pushed branch of the series. The project files were checked for neutrality by a reader who had taken no part. Version 1.0 of the page also handed over the whole of `governance/` and `tools/`, against its own rule, and allowed the present `AGENTS.md` and `governance/` to be added; version 1.1 corrects this. The first crew handed nothing over by the older one | The crew receives a folder and no history. Both crews start from the same method and questions, so that a common question is no independent finding |
| Witnesses | [Source inventory](../HNL_SOURCE_INVENTORY.md) | Bound to private digests; order of the spine, chapter and page maps for all volumes | Supplied by the owner only |
| Pages read | [Closeout, sections 3 and 4](HNL_FIRST_PASS_CLOSEOUT.md#3-sources-and-scope) | 2,484 images by the principal; 1,559 of the 2,160 story pages by a second reader as well | [601 with one reader](HNL_FIRST_PASS_CLOSEOUT.md#annex-story-pages-with-one-reader) |
| Notes, reviews, material of the test | Private evidence | One copy | To be secured by the owner |

## 4. Artifacts

**Delivered.** Fifteen readings with entering states and checkpoints, three semantic checkpoints, nine ledgers, three portraits, one study, one analysis, one synthesis, and for three people an evidence map, a model, a register of predictions and a validation record. Verdicts and limits stand in the [closeout, section 8](HNL_FIRST_PASS_CLOSEOUT.md#8-products-and-acceptance). Their status is that of accepted products of a first pass; the models are not current.

**Expected.**

| Product of the second crew | Content |
|---|---|
| Frozen reading | Fifteen volumes, with exposure, open points and pages opened |
| Comparison | Agreement, difference and gap, each with page, decision and ground; what either crew missed; what changes in claims, portraits, studies and synthesis |
| Corrected or new final versions | With their own acceptance. Accepted readings and checkpoints of the first pass receive errata and stay as history |
| Decision on the models | Whether a new version is worth writing, and on which unseen chapters it could be tested |

## 5. Evidence channels

| Channel | Requirement | State in the first pass |
|---|---|---|
| Page image at native size | REQUIRED | COMPLETE_FOR_DECLARED_SCOPE for the principal, PARTIAL for a second reader |
| Japanese text on the page, with lettering and ruby | REQUIRED | COMPLETE_FOR_DECLARED_SCOPE; read from the images; no person has checked it |
| Covers, contents, end matter | REQUIRED, apart from the story | COMPLETE_FOR_DECLARED_SCOPE; kept as paratext |
| Printed copy, first printing of the reprinted volumes | OPTIONAL | UNAVAILABLE |
| Sound, movement, adaptation, real restaurants and dishes | OUT_OF_SCOPE | NOT_APPLICABLE |

## 6. What the first pass holds, and what is in dispute

**From here on the page tells the story.**

**Do not redo without need:** the binding of the files, the map of images and chapters, the classes of apparatus, the check of quotations by script.

**Preserve unless a page speaks against it:** the order of authority (page, last revision row, semantic checkpoint after V15, reading, volume checkpoint), the numbers of claims and rows, the frozen forecasts and registers with their failures, and the strongest rival beside each finding.

### 6.1 What is at stake

| Finding | Where | Standing | What a second reading could overturn |
|---|---|---|---|
| Hiroshi drops a mistaken picture of somebody and does not say that he had it | [Checkpoint after V15, section 3.3](../checkpoints/HNL_SEMANTIC_CHECKPOINT_V15.md#33-the-twenty-chapters-of-hnl-c0003); [portrait](../studies/HNL_HIROSHI_NOHARA_MONOGRAPH.md), section 5 | Tendency: nineteen of twenty chapters; against it 112 | The crew's own list of misjudgements, made before it opens ours; a wider rule that counts what he admits about things as well |
| His "way" is no code; what returns are tastes, places and people | Portrait, section 4 | Tendency; against it 132 | A principle that is acted on in a later chapter and named there |
| In five chapters a meal is meant for somebody's mood, and he does not say so | Portrait, section 6 (21, 28, 61, 72, 78) | Hypothesis, LOW as a trait; none after 78 | A page in one of the five that prints another motive, or a sixth case |
| With Kawaguchi the teaching thins out and one grievance lasts | [Study](../studies/HNL_HIROSHI_KAWAGUCHI_RELATIONSHIP_STUDY.md) | That the teaching thins out may be chance (a general rule in seven of eight chapters up to V05, in five of eleven afterwards); that the old grievance has a part in 135 is MODERATE; three of the four links between chapters stand in V15 | A second coding of the general rules offered to juniors |
| At home the affection is certain and its occasion mostly untold | [Synthesis](../studies/HNL_INTEGRATED_SERIES_SYNTHESIS.md) | HIGH for the first half, MODERATE for the second; against it 131 | The crew's own list of the calls and evenings at home |
| The hour settles an appetite, a mood, a doubt about a dish and a bill; what it brings to light between people is settled less often, and the page leaves it with the reader | [Synthesis](../studies/HNL_INTEGRATED_SERIES_SYNTHESIS.md), sections 1, 4, 7 and 11 | Tendency (MODERATE), resting on 28, 68, 75, 84 and less clearly 101; that the series has an interest of its own in the difference is an inference (MODERATE); against it 112 and 122 | The crew's own account of what returns from one chapter to another, and a sorting by a second hand of the chapters in which the correction is known, unflattering or harmless |

### 6.2 The rivals

1. **It is the form.** Hardly anybody's thoughts but his are printed, and each chapter starts afresh and ends on a joke. This explains why he looks like the one person with a second account and why little is taken up again. The closing joke explains little of his silence, since in sixteen of the twenty chapters he speaks to the person again.
2. **It is ordinary manners.** People pass over small mistakes, and tact explains why an unflattering belief is kept back. This is the rival that the first crew itself says survives, and it needs no theory of the man. In seven of the twenty the other person knows what he had supposed; in seven more the belief was unflattering, hostile or a mere fear. The first crew rests its statement about him on the few cases in which a word would have helped (28, 68, 75, 84, less clearly 101).
3. **He lacks the occasion.** The analysis of expression answers this with a count: in sixteen of the twenty chapters he speaks to the person again.

### 6.3 Disputed or open passages

A crew that has settled one of these before it opens this page has done more for the comparison than one that settles it afterwards.

| Passage | Readings | First pass |
|---|---|---|
| 28, V04 i0020 | He keeps silent from tact, from embarrassment, or because she sends him away | Not decided |
| 69, V08 i0092 | Kawaguchi's first printed thought: a change in him, or only in what the reader is shown | The second; a change is not shown |
| 78, V09 i0101 | Whether Hiroshi's praise of Kawaguchi is meant or a means | Begins in real surprise and is used; kept divided |
| 100, V12 i0019–i0020, with 112, V13 i0061 | He sings of not going under because he has lost the project, or because it is his favourite song | Not decided; LOW to MODERATE for the first |
| 103, V12 i0070, and 131, V15 i0088 | Whether Misae sees through what he leaves out | Not shown |
| 119, V14 i0036, and 122, V14 i0088 | Whether the man without a name is Kawaguchi | Very probably in both, by the drawing (HIGH); not counted among his thirty-eight chapters |
| 130, V15 i0069 | Whether Kawaguchi understands what the quarrel was about | Not shown; in 135 he suspects the grudge |
| 134, V15 i0138 | He runs to Kawaguchi from warmth or because the department head has called | Obedience is shown, warmth possible |
| 135, V15 i0153 | Whether the words of praise begin something | One event at the end of the supply |

**Known weaknesses.** The [closeout, section 11](HNL_FIRST_PASS_CLOSEOUT.md#11-defects-and-limits), lists them. For the comparison four weigh most: the pages with one reader, the counts by one coder, the settled answers of V11 to V15 that follow the principal, and the working day after chapter 90.

## 7. Claims

No claim is changed by this handoff. Four movements deserve attention first:

| Claim | Earlier | Transition | Now |
|---|---|---|---|
| HNL-C0003, a corrected mistake about a person is not told | Worded after V10 as a rule without an exception, and held through V12 | REVISE after 112: the rule becomes a tendency | Tendency |
| HNL-C0001, no rule is mentioned later as one already held | Without an exception up to V14 | REVISE after 132; lowered to a tendency by the checkpoint after V15 | Tendency |
| HNL-C0015, the aim of a meal is not told | Wider wording in V02 | REVISE in V03 and V04; REVISE in V05 to a wider sentence that took in two other claims; REVISE after V10, limited to the aim of a meal or gift; after V15 the wording was kept and the standing lowered to a hypothesis | Five chapters, LOW as a trait |
| HNL-C0021, a printed ground of silence that names another person | Claim of V06 | DOWNGRADE to V06 after V07, merged into HNL-C0015 after V10 | Retired |

The transitions stand as revision rows in the three claim ledgers ([V01 to V05](../HNL_CLAIM_REVISION_LEDGER.md), [V06 to V10](../HNL_CLAIM_REVISION_LEDGER_V06_V10.md), [V11 to V15](../HNL_CLAIM_REVISION_LEDGER_V11_V15.md)).

## 8. Obligations and questions

**A choice that the owner may still change.** The [baseline](HNL_BLIND_CREW_BASELINE.md) asks the crew to read the story pages of all fifteen volumes first and every apparatus afterwards. The end matter of each volume contains a preview of the next, and the contents page prints all chapter titles. The order protects the crew from both without telling it what the first crew found there. The contents page is i0004 in every volume and faces the first story page, so that the crew is asked to open i0005 alone. The owner chose this order for another series on 2026-12-29; here it is a recommendation.

**What the comparison should answer.**

| No. | Question | Pages | Accepted when |
|---|---|---|---|
| H1 | Do the 601 pages with one reader show what the readings say? | [Annex of the closeout](HNL_FIRST_PASS_CLOSEOUT.md#annex-story-pages-with-one-reader) | Differences are listed page by page |
| H2 | Does the crew's own list of misjudgements contain the same twenty chapters? | A list drawn from its frozen chapter readings by somebody who has opened neither section 6 of this page nor section 3 of the checkpoint after V15 | Both lists stand side by side with their rules |
| H3 | Which people does the crew hold ready for a portrait? | Its first freeze | The differences from three and thirteen are explained |
| H4 | How does his working day after chapter 90 look to a reader who does not know ours? | 100, 101, 105, 119, 120, 123, 134 | Agreement is counted and each difference explained |
| H5 | Is the English of load-bearing quotations right? | The quotations of the synthesis and the portraits | Checked by a person who reads Japanese |
| H6 | Would a reader's own knowledge of a person have done better in the situations of the test? | The situations without their outcomes, from the private material of the test, on request to the owner. The [validation records](../reconstruction/HNL_HIROSHI_VALIDATION.md) print the outcomes and stay closed until then | The answers come from somebody who has not read 56, 78, 81, 122 and 127 to 135, and are frozen before the results are read. If the crew has no such reader, the question is left out |

**Not to be claimed before that:** that two crews agree; that a model foretells conduct; that he hides something on purpose or is more reserved than other people; how the work ends.

**The evaluation hold.** The [entrypoint](../CURRENT_STATE_AND_CORPUS_MAP.md) asks the agents that grade reconstructions and ethical evidence to wait (`character_evaluation`, `state: HOLD`). The hold stays when the first pass is published and its run is closed. It is cleared only in the transaction that records the final acceptance: the blind second reading and its comparison with the first are accepted as the independent audit, its material corrections are made, and the final products and the character evidence that depends on them are accepted and integrated into `main`.

**Needs a new authorization:** V16 or any later volume, any adaptation or translation, any comparison with the parent work.

## 9. Producer closeout

- [x] The documents exist and were read back from the frozen commit by script.
- [x] The manifest was made from that commit, and each row was compared with it.
- [x] Source boundary and coverage are stated as observed.
- [x] Names, locators and quotations were checked by script and by reviewers, as each record says.
- [x] The editorial check of the [contract](../../../governance/source-policies/MANGA_ANIME_ANALYTICAL_HANDOFF_AND_INTEGRATION_CONTRACT.md), section 15.6, was made; its scope follows.
- [x] Unresolved work and its owners are named ([closeout, section 12](HNL_FIRST_PASS_CLOSEOUT.md#12-debts)).
- [x] No statement about publication or tests goes beyond what was observed.

**Scope of the editorial check.** Each reading, checkpoint, study and portrait and the synthesis were checked by their author and their reviewer, and the results stand in the checkpoints and the acceptance record. For the four records of the freeze the whole text was read for names, references, attribution, language and register. An independent reader compared the closeout and this page with the accepted texts and the working files. Of its twenty-eight findings nine were material, among them a wrong chapter number in section 6.3, a wrong history of HNL-C0015 in section 7 and the wrong choice of the strongest rival in section 6.2; all are corrected. Another reader examined the baseline for anything that could steer a blind crew.

**Material findings.** Descriptions that stand for names are kept where the page gives no name (SOURCE_REQUIRED_ANONYMITY) or where the role is the point (JUSTIFIED_ROLE_REFERENCE). None is open.

**Scope of completion.** First pass V01 to V15 with closeout. Not included: publication, repository audit, a check by a person, grading.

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
  retained_provenance_location: "Private, with the owner: packages, digests, page notes, reviews, material of the test"
```

The review named by `semantic_acceptance` is that of the receiver. The acceptance within the first pass stands in the [closeout](HNL_FIRST_PASS_CLOSEOUT.md) and does not replace it.
