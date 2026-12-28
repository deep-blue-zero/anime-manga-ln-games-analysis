---
title: "Style of Hiroshi Nohara's Lunch — current state"
series: hiroshi-noharas-lunch
artifact_id: CURRENT_STATE_AND_CORPUS_MAP
artifact_type: current_state_and_corpus_map
generation: HNL-G1
version: "1.9"
status: canonical
authority_scope: "Single one-lane manga route and current run state"
source_boundary: "HNL-JP-V01-W01 through HNL-JP-V15-W01 identity-bound; narrative admission advances one volume at a time and is stated below"
canonical_home: series/hiroshi-noharas-lunch/CURRENT_STATE_AND_CORPUS_MAP.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
project_initialization:
  status: canonical
  architecture_lifecycle: EVOLVING
  governing_method: HNL_ANALYTICAL_METHOD.md
  method_status: canonical
  synthesis_architecture: HNL_SYNTHESIS_ARCHITECTURE.md
  architecture_status: canonical
  source_reconnaissance_complete: true
  required_day_one_infrastructure_initialized: true
  required_day_one_infrastructure:
    - HNL_SOURCE_INVENTORY.md
    - HNL_PERSON_RELATIONSHIP_LEDGER.md
    - HNL_MEAL_VENUE_AND_PAGE_FORM_LEDGER.md
    - HNL_CLAIM_REVISION_LEDGER.md
  sequential_analysis_lock: open
  next_permitted_operation: V07
sequential_execution:
  run_id: HNL-RUN-20261228-V01-V15
  mode: continuous_sequential
  unit_type: volume
  authorized_start: V01
  terminal_boundary: V15
  committed_high_water_mark: V06
  next_candidate_operation: V07
  confirmation_between_units: false
  run_state: active
---

# Style of Hiroshi Nohara's Lunch — current state

**SEQUENTIAL_ANALYSIS_LOCK = OPEN.** On 2026-12-28 the owner authorized run `HNL-RUN-20261228-V01-V15`: `continuous_sequential` reading of the fifteen Japanese collected volumes in order, one volume per atomic transaction, with no confirmation between volumes, followed by first-pass closeout, synthesis, monographs and reconstruction models. Verified committed high-water mark: **V06**. Next operation: **V07**. V07 is admitted after the image-count check, which the integrating session makes: the volumes from V07 have 168 images, those before it 162, and the cause is classified first (HNL-SRC-04). The [semantic checkpoint after V05](checkpoints/HNL_SEMANTIC_CHECKPOINT_V05.md) has passed; its wording of the claims and its record rules apply from V06. The [foundation review](audits/HNL_FOUNDATION_REVIEW.md) records the first-start verification.

Canonical root `series/hiroshi-noharas-lunch/`; identity Style of Hiroshi Nohara's Lunch / 野原ひろし 昼メシの流儀, creator metadata 塚原洋一 and 臼井儀人 (order and separator vary between packages; the metadata states no roles). Package metadata and the inspected V01 title page name 双葉社 (Futabasha) as publisher; the V01 cover credits 臼井儀人 with キャラクター原作 (original characters) and 塚原洋一 with 漫画 (manga). One source lane exists. The [first-volume architecture review](audits/HNL_V01_ARCHITECTURE_REVIEW.md) passed with amendments. HNL-G1 is EVOLVING, and V02 to V05 were read under method and architecture 1.2, V06 was read under 1.3, and later volumes are read under 1.3. The V02 transaction also carried the V01 backfill and the independent test of the two rebuilt claims that the review lists under [deferred items](audits/HNL_V01_ARCHITECTURE_REVIEW.md#deferred-items); their results are in the ledgers.

Fifteen Japanese EPUBs (volumes 01–15) are bound to their witness aliases by digest and spine order; admission proceeds one volume at a time. Volumes 01–06 report 162 spine images each and volumes 07–15 report 168; the cause of the change is checked before V07 is admitted. The work is bibliographically a spin-off of クレヨンしんちゃん centred on lunches eaten out. V01 to V06 confirm that premise for their fifty-four chapters: sixteen story pages each, one lunch away from home, told largely through private monologue, in black and white after a colour cover; in chapter 54 the lunch and the thoughts are Haruka's. V07–V15 remain unread. Witness binding, right-to-left spine order, facing-page metadata and the image and Japanese-text inspection route are verified; chapter and page maps are confirmed volume by volume. Fifteen supplied volumes are not a claim that the series is complete.

| Home | Responsibility |
|---|---|
| [Method](HNL_ANALYTICAL_METHOD.md) | Prospective episodic manga reading, choice and consequence, stated principles against conduct, depicted food and venues, named evidence layers, Japanese register and locators |
| [Architecture](HNL_SYNTHESIS_ARCHITECTURE.md) | Sixteen duties, one lane, a parent-work boundary, reading roles and spoiler control, semantic checkpoints, distinct gates, reconstruction §7 and ownership |
| [Source inventory](HNL_SOURCE_INVENTORY.md) | Fifteen witness rows, edition and exclusion controls, gaps |
| [People/relationships](HNL_PERSON_RELATIONSHIP_LEDGER.md) | Typed state, knowledge, directed-edge, expression and qualification schemas; eleven people and their records for V01 to V05, closed |
| [Meals, venues and page form](HNL_MEAL_VENUE_AND_PAGE_FORM_LEDGER.md) | Meal rows and chapter comparison for every chapter; depicted-food, venue, stated-principle, form and pattern rows where they reach beyond one meal; forty-five meals, the first nine under the first schemas with a later comparison block; for V01 to V05, closed |
| [Claims/revisions](HNL_CLAIM_REVISION_LEDGER.md) | History, intertext, question and prediction schemas; twenty claims, eighteen questions and forty-three forecasts, the last of them judged in V06; for V01 to V05, closed |
| [People/relationships, V06 to V10](HNL_PERSON_RELATIONSHIP_LEDGER_V06_V10.md) | Person, state, knowledge, directed-edge, expression and qualification records for V06 to V10, with the schemas and the state in force at the end of V05; V06 entered, twelve people in all |
| [Meals, venues and page form, V06 to V10](HNL_MEAL_VENUE_AND_PAGE_FORM_LEDGER_V06_V10.md) | Meal, comparison, venue, principle, page-form and pattern records and cumulative tables for V06 to V10, with the schemas and the state in force at the end of V05; V06 entered, fifty-four meals in all |
| [Claims/revisions, V06 to V10](HNL_CLAIM_REVISION_LEDGER_V06_V10.md) | Claims, revisions, questions and forecasts for V06 to V10, with the schemas and the state in force at the end of V05; V06 entered, twenty-one claims, eighteen questions and forty-three forecasts in all, no forecast open |
| [Producer review](HNL_BOOTSTRAP_REVIEW.md) | Transfer and receiving obligations |
| [V01 deep reading](readings/HNL_V01_DEEP_READING.md) | Canonical reading of the first volume, chapters 1–9 |
| [V01 checkpoint](checkpoints/HNL_V01_CHECKPOINT.md) | Participation, exposure, dispositions, ledger manifest and exit freeze |
| [V01 entering state](checkpoints/HNL_V01_ENTERING_STATE.md) | Historical pre-exposure freeze for V01 |
| [V02 deep reading](readings/HNL_V02_DEEP_READING.md) | Canonical reading of the second volume, chapters 10–18 |
| [V02 checkpoint](checkpoints/HNL_V02_CHECKPOINT.md) | Participation, exposure, dispositions, forecast judgements, ledger manifest and exit freeze |
| [V02 entering state](checkpoints/HNL_V02_ENTERING_STATE.md) | Historical pre-exposure freeze for V02 |
| [V03 deep reading](readings/HNL_V03_DEEP_READING.md) | Canonical reading of the third volume, chapters 19–27 |
| [V03 checkpoint](checkpoints/HNL_V03_CHECKPOINT.md) | Participation, exposure, dispositions, forecast judgements, ledger manifest and exit freeze |
| [V03 entering state](checkpoints/HNL_V03_ENTERING_STATE.md) | Historical pre-exposure freeze for V03 |
| [V04 deep reading](readings/HNL_V04_DEEP_READING.md) | Canonical reading of the fourth volume, chapters 28–36 |
| [V04 checkpoint](checkpoints/HNL_V04_CHECKPOINT.md) | Participation, exposure, dispositions, forecast judgements, ledger manifest and exit freeze |
| [V04 entering state](checkpoints/HNL_V04_ENTERING_STATE.md) | Historical pre-exposure freeze for V04 |
| [V05 deep reading](readings/HNL_V05_DEEP_READING.md) | Canonical reading of the fifth volume, chapters 37–45 |
| [V05 checkpoint](checkpoints/HNL_V05_CHECKPOINT.md) | Participation, exposure, dispositions, forecast judgements, ledger manifest and exit freeze |
| [V05 entering state](checkpoints/HNL_V05_ENTERING_STATE.md) | Historical pre-exposure freeze for V05 |
| [Semantic checkpoint after V05](checkpoints/HNL_SEMANTIC_CHECKPOINT_V05.md) | Claims, counts, people, principles and records reviewed over V01 to V05; wording in force; qualification; amendments |
| [V06 deep reading](readings/HNL_V06_DEEP_READING.md) | Canonical reading of the sixth volume, chapters 46–54 |
| [V06 checkpoint](checkpoints/HNL_V06_CHECKPOINT.md) | Participation, exposure, dispositions, forecast judgement, ledger manifest and exit freeze |
| [V06 entering state](checkpoints/HNL_V06_ENTERING_STATE.md) | Historical pre-exposure freeze for V06; the semantic checkpoint prevailed where they differed |
| [V07 entering state](checkpoints/HNL_V07_ENTERING_STATE.md) | Pre-exposure freeze for the next unit |
| [First-volume architecture review](audits/HNL_V01_ARCHITECTURE_REVIEW.md) | Decisions on the initial method, homes, schemas and transaction; V01 backfill and other deferred items with their triggers |
| [Foundation review](audits/HNL_FOUNDATION_REVIEW.md) | Receiver review of the bootstrap, first-start verification, execution profile and exposure record |

The parent manga クレヨンしんちゃん, its television anime and films, other spin-offs, any adaptation of this work (whether one exists was not checked), translations and serialization are excluded. No クレヨンしんちゃん root exists in this repository; if one is created it is related context only, never a source. Memory of the parent work and its anime is the main contamination risk, followed by outside knowledge of real restaurants, chains, products and dishes; both are disclosed and tested at every unit and checkpoint. Real establishments and foods that the pages name or show are page evidence only. Six readings exist, for V01 to V06. Three people are qualified for a later portrait (Hiroshi Nohara, Kawaguchi and Haruka) and nine are deferred. No dossiers, models, syntheses or simulations exist; reconstruction is NOT_READY.

V06 adds a finding of its own. Where Hiroshi's displeasure or judgement could be felt as criticism by somebody present, he does not voice it, and nobody is shown noticing it; V06 has four such cases (47, 48, 49, 53). In two of them he gives, for the first time in the volumes read, a reason that names the other people: a preference is nothing to force on others (47), and a coat or a mask would look like a reproach (48). He keeps to this at a cost, while in the same volume a plan and a budget for his own lunch give way easily (V06 i0098 P2, V06 i0115 P2; HNL-C0021). It is an INFERENCE of MODERATE confidence for 47 and 48 and LOW for the volume and as a trait; ordinary good manners explain all four silences and are its strongest rival.

One finding joins the theses of the first five volumes, and V06 leaves it unchanged in substance. The pages give the reader the history of Hiroshi Nohara's lunches, while other people usually receive the result: he tells them a pleasure, a wish, a decision or thanks, and seldom the whole of what led to it. Of thirty-one chapters with such words he gives the whole ground in two or three, and in thirteen, at most nineteen, the other person's answer shows that something is missing (HNL-C0015, which now includes HNL-C0016 and HNL-C0020). The claim is held with MODERATE confidence as a description and LOW confidence as a disposition, because the comic prints his thoughts and hardly anyone else's. No rule stated at one lunch is mentioned at a later one as a rule that he already holds; his claim to be a professional at lunch returns by name, and a vow to leave nothing returns as if new (HNL-C0001). A lunch mostly passes the test that he has named beforehand, but sound judgement is not claimed as the cause (HNL-C0013). Six claims are tested in every volume: HNL-C0003, HNL-C0004, HNL-C0005, HNL-C0010, HNL-C0015 and HNL-C0017. HNL-C0021 has its own conditions of failure and is looked at when a later volume meets them. The other fourteen are closed to routine testing, each with the event that would reopen it. The wording in force is in [the claims ledger for V06 to V10](HNL_CLAIM_REVISION_LEDGER_V06_V10.md#claims-in-force-at-the-end-of-v05), with the [totals revised by V06](HNL_CLAIM_REVISION_LEDGER_V06_V10.md#v06-revisions). HNL-Q0009 is the main question, and HNL-Q0008, HNL-Q0016 and HNL-Q0018 name what else later volumes can decide about him and the people he meets.

The run stops only at V15, on an owner instruction, or at a genuine blocker. Each volume closes with its reading, transaction record, ledgers and this entrypoint before the next is admitted; after V05, V10 and V15 the semantic checkpoint stands in between.

For every volume, the [standing configuration](HNL_SYNTHESIS_ARCHITECTURE.md#independent-meal-and-page-reading) assigns independent specialist work, critical review and reconciliation within one transaction record. The V01 specialist took the meal sequence, the V02 specialist stated principles against conduct, the V03 specialist Japanese expression, the V04 specialist directed relationships and the V05 specialist the working day, which completes the first rotation of the five dimensions. V06 took a second look at stated principles against conduct. V07 takes the meal sequence together with page form; the plan for V08 to V10 is in the [architecture](HNL_SYNTHESIS_ARCHITECTURE.md#independent-meal-and-page-reading).

Resume through the method and architecture pair, source controls, the relevant ledgers and live governance. Inspection uses the verified STILL_IMAGE and Japanese TEXT lanes. Each execution context opens at most about sixteen page images, so every role works through [successive sessions](HNL_SYNTHESIS_ARCHITECTURE.md#independent-meal-and-page-reading) with durable notes. Reasoning classes and execution ownership are in the architecture.
