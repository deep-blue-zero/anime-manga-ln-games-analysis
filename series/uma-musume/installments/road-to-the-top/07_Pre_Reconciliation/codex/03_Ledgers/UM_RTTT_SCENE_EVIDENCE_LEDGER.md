---
title: "ROAD TO THE TOP — Codex scene and evidence ledger"
artifact_id: UM_RTTT_SCENE_EVIDENCE_LEDGER_CX
artifact_type: scene_evidence_ledger
series: uma-musume
installment: road-to-the-top
generation: V1
team_owner: codex
team_namespace: CX
schema_only: false
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: false
created: 2026-12-04
version: "1.1"
analytical_basis_commit: d0a35726dd0662b13cb68d8efc002166bec87afd
source_boundary: "RTTT_FILM_BD only; bounded TEXT/STILL observations and interpretations; no accepted canonical records"
stage_state: INTERNALLY_RECONCILED_WITH_REQUIRED_GAPS
---

# Populated team-local scene and evidence ledger

Principal/integrator owns this mutable counterpart. Canonical accepted scenes/observations remain zero. New ledger extractions OBS0113–0165 join the immutable P0001–0112, L-suffix0001–0051, V-suffix0001–0083 and R-suffix0001–0030 contribution observations without renumbering or equating them. Original contribution clusters can contain interpretation; the factual extractions below separate their bounded caption and static-image evidence from linked claims. The original files remain the full record, including adverse and ordinary details not duplicated here.

## Joined common envelope

Every record below inherits this explicit source/inspection/lineage envelope. Per-record values override it; discontinued cue sets are not continuous scene coverage. DISPLAY clocks are exact caption boundaries or approximate scene navigation bounds as labelled. Neutral anchor tuple is source SHA, streams0/1, integer interval and listed cues; original crop hashes resolve external derivatives. Raw transcripts/images are excluded from Git.

```json
{
  "source_unit": "RTTT_FILM_BD",
  "source_id": "UM-RTTT-2024-FILM-BD-W01",
  "source_sha256": "6c4a9bae6c515790f3ce00b95b982d82700a7749d5f31c289825a0fcccf0bd5f",
  "edition": "SUPPLIED_BLU_RAY_THEATRICAL_FILM",
  "selected_streams": {
    "video": 0,
    "audio": 1,
    "subtitle": 2
  },
  "source_clock": "SOURCE_PRESENTATION_TIME_ZERO",
  "analytical_basis_commit": "d0a35726dd0662b13cb68d8efc002166bec87afd",
  "japanese_language_witness_ref": "literal-pgs-ocr-cues.json sha256:48ab87f073caa5164730c14b5db5a86196200d91f3a064c582f41fc45b2c2f1a; original PGS selectively checked",
  "capability_receipt_ref": "05_Run_State operational source/coverage records; original frozen contributions",
  "clock_mapping_ref": "original-PTS ordinal map ad8b4be49e9539d48665907b6bb5ecdfe1f3decee6a24b637d19605be863fb12; selected JPEG clock nominal; no pixel equivalence certification",
  "inspection_coverage_ref": "UM_RTTT_CX_P_OBSERVATION_FREEZE.json and attributed L/V/R originals",
  "canonical_acceptance": "PENDING_CROSS_MODEL_RECONCILIATION",
  "later_reconciliation_mapping_ref": "UNASSIGNED",
  "record_state": "DRAFT",
  "team_review_state": "QUALIFIED",
  "record_revision": 1,
  "author_role": "CX-P principal/integrator; post-independent-freeze internal integration",
  "critical_review_and_reconciliation_ref": "06_Review/UM_RTTT_CX_INTERNAL_RECONCILIATION.md",
  "observed_audio_details": "NOT_INSPECTED",
  "external_context_ids": [],
  "source_limitations": [
    "No native audio or synchronized continuous AV",
    "OCR not globally authenticated",
    "Selected stills do not establish movement or duration",
    "Character statement is not objective truth of its content"
  ]
}
```

## Dramatic-situation chronology

Approximate navigation groups, not measured cuts or exhaustive shot segmentation. Grouped aftermath/flashback is explicit; adjacent rows need not be contiguous. Every boundary is within one substantive film unit.

| ID | Source ms / display | Situation | Subjects / knowledge horizon | Consequence / limitation | Original captures |
|---|---|---|---|---|---|
| RTTT-BD-CX-SC001 | [58000,148000); 00:00:58.000–00:02:28.000; APPROXIMATE | Yayoi Sho race and immediate turf aftermath | Top Road, Vega; race commentary | Top Road win precedes the central losing sequence | P0001; V0003–0006 |
| RTTT-BD-CX-SC002 | [352602,365740); 00:05:52.602–00:06:05.740; APPROXIMATE | School work exchange | Top Road and classmates | Practical help precedes reciprocal banner support | P0002; L0004 |
| RTTT-BD-CX-SC003 | [386052,478520); 00:06:26.052–00:07:58.520; APPROXIMATE | Corridor injury/rival exchange | Top Road → Vega; Vega → Top Road | Care and competitive reserve coexist; no symmetry assumed | P0003; L0005 |
| RTTT-BD-CX-SC004 | [516641,714297); 00:08:36.641–00:11:54.297; APPROXIMATE | Recollected recruitment situation | Young Top Road, father, Okita | Recollection distinguishes early recognition from present expectation; ends amid next media introduction | P0003; R0005 |
| RTTT-BD-CX-SC005 | [786202,884675); 00:13:06.202–00:14:44.675; APPROXIMATE | Opera O practice / stopwatch exchange | Opera O, Doto | Training and practical reassurance complicate effortless persona | P0003–0004; L0009 |
| RTTT-BD-CX-SC006 | [916999,984317); 00:15:16.999–00:16:24.317; APPROXIMATE | Cafeteria encounter | Opera O, Oguri Cap | Fatigue and endorsement are explicit; hidden doubt unproved | P0004; L0010 |
| RTTT-BD-CX-SC007 | [1233691,1523022); 00:20:33.691–00:25:23.022; APPROXIMATE | Satsuki race and turf reactions | Three leads, Okita, supporters | Opera O wins; reactions/illness report remain differentiated | P0005–0006; V0022–0028 |
| RTTT-BD-CX-SC008 | [1812811,2072000); 00:30:12.811–00:34:32.000; APPROXIMATE | Vega private camping / sister-addressed account | Vega and represented sister addressee | Reported history and conviction; rival appraisals privately available to viewer | P0007; L0018–0020 |
| RTTT-BD-CX-SC009 | [2076449,2171252); 00:34:36.449–00:36:11.252; APPROXIMATE | Neighborhood/supporters and encouragement objects | Top Road and supporters | Continued care includes absolute future hopes | P0007; L0021 |
| RTTT-BD-CX-SC010 | [2236484,2384257); 00:37:16.484–00:39:44.257; APPROXIMATE | Rival invitation and withdrawal | Opera O, Top Road, Vega | Shared enjoyment offered; solitude asserted | P0008; L0023 |
| RTTT-BD-CX-SC011 | [2515930,2884548); 00:41:55.930–00:48:04.548; APPROXIMATE | Derby race / turf aftermath | Three leads, Okita, spectators | Vega wins; Top Road effort not equated with result | P0009–0010; V0033–0036 |
| RTTT-BD-CX-SC012 | [2900564,2951157); 00:48:20.564–00:49:11.157; APPROXIMATE | Sister representation and waking/private guilt | Vega, sister-labelled figure | Joy becomes apology; sister’s own complete wish not yet disclosed | P0010; L0026 |
| RTTT-BD-CX-SC013 | [2989153,3053551); 00:49:49.153–00:50:53.551; APPROXIMATE | Beach practice consultation | Top Road, Okita | Offered play/rest versus strained extra practice | P0010; L0028 |
| RTTT-BD-CX-SC014 | [3067231,3091088); 00:51:07.231–00:51:31.088; APPROXIMATE | Sunset photo invitation | カレンチャン, Vega | Invitation/refusal; phone-fall force not inspected | P0010; V0040 |
| RTTT-BD-CX-SC015 | [3130169,3194733); 00:52:10.169–00:53:14.733; APPROXIMATE | Lodging corridor/banner exchange | Top Road, classmates | Voluntary reciprocal care; received as further effort | P0010; L0029 |
| RTTT-BD-CX-SC016 | [3262760,3318649); 00:54:22.760–00:55:18.649; APPROXIMATE | Festival return / fireworks invitation | Top Road, Rice Shower, Haru Urara | Leisure offered and declined; self-devaluation challenged | P0011; L0030 |
| RTTT-BD-CX-SC017 | [3506128,3609272); 00:58:26.128–01:00:09.272; APPROXIMATE | One-day children’s coaching | Top Road, children, Okita | Present competence transmitted; not a cure in isolation | P0011; L0033 |
| RTTT-BD-CX-SC018 | [3613151,3814185); 01:00:13.151–01:03:34.185; APPROXIMATE | Shore disclosure and reassurance | Top Road ↔ Okita | Fear/worthiness admitted; support through losing with persistence norm | P0012; L0034–0035 |
| RTTT-BD-CX-SC019 | [3842297,3969466); 01:04:02.297–01:06:09.466; APPROXIMATE | Community gathering and ensuing room/window reflection | Top Road, supporters, friends, Okita | Care materialized; future competition retained | P0012; V0049–0051 |
| RTTT-BD-CX-SC020 | [3976347,4045667); 01:06:16.347–01:07:25.667; APPROXIMATE | Vega sister/leg account | Vega, sister-labelled figure | Deadline unfinished; break/punishment supplied by Vega | P0012–0013; R0021 |
| RTTT-BD-CX-SC021 | [4053258,4170124); 01:07:33.258–01:09:30.124; APPROXIMATE | Intermediate Kyoto race and tunnel | Top Road, Vega, Okita | Repeated loss; changed Top Road response; Vega refuses | P0013; V0053–0055 |
| RTTT-BD-CX-SC022 | [4177423,4274896); 01:09:37.423–01:11:14.896; APPROXIMATE | Broadcast interview | Three leads, interviewer | Common victory language diverges in meaning | P0013; L0039–0040 |
| RTTT-BD-CX-SC023 | [4280985,4348219); 01:11:20.985–01:12:28.219; APPROXIMATE | Autumn practice / tactic consultation | Okita, Top Road | Sustained-pace plan versus personally recognizable running | P0013; R0023 |
| RTTT-BD-CX-SC024 | [4350054,4473094); 01:12:30.054–01:14:33.094; APPROXIMATE | Vending-machine conversation | Opera O → Top Road | Drink and path-oriented answer lead to later consultation | P0013–0014; L0039 |
| RTTT-BD-CX-SC025 | [4558387,4708495); 01:15:58.387–01:18:28.495; APPROXIMATE | Courtyard rival encounter | Top Road ↔ Vega | Foremost rival desired; explicit refusal/persistence; viewer knows more | P0014; R0025 |
| RTTT-BD-CX-SC026 | [4753332,4877956); 01:19:13.332–01:21:17.956; APPROXIMATE | Kikuka private preparation / recalled office request / tunnel | Top Road, Okita, Opera O, Vega | Personal choice disclosed; full contest invited | P0014–0015; V0062–0065 |
| RTTT-BD-CX-SC027 | [4938767,5428173); 01:22:18.767–01:30:28.173; APPROXIMATE | Kikuka race / winner’s address | Runners, spectators, Okita; Vega’s subjective sister passage | Waiting/obstruction/continuation; Top Road wins; internal time not measured | P0015–0016; V0066–0075 |
| RTTT-BD-CX-SC028 | [5438934,5485730); 01:30:38.934–01:31:25.730; APPROXIMATE | Rivals’ aftermath / shared photo | Three leads, カレンチャン; Oguri and Doto cutaway | Remembrance and public company; cue1489 speaker unresolved | P0016; R0028 |
| RTTT-BD-CX-SC029 | [5496491,5572650); 01:31:36.491–01:32:52.650; APPROXIMATE | Backstage preparation | Three leads | Further contests and joint fists; staged ending begins | P0016–0017; V0078 |
| RTTT-BD-CX-SC030 | [5573276,5687891); 01:32:53.276–01:34:47.891; APPROXIMATE | Three-lead stage performance | Three leads and audience | Individual emphasis and shared spectacle; no heard music/choreography claim | P0017; V0079–0081 |
| RTTT-BD-CX-SC031 | [5691644,5948485); 01:34:51.644–01:39:08.485; APPROXIMATE | Credits and final legal/copyright tail | Production credits; no new named narrative subjects observed | Sampled ending through last decoded frame; continuous sound remains unseen/unheard | P0017; V0082; R0030 |
| RTTT-BD-CX-SC032 | [505880,514764); 00:08:25.880–00:08:34.764; APPROXIMATE | Vega alone after corridor encounter | Vega addresses an unspecified absent addressee | Older-sister self-reference without identity/history disclosure at this horizon | P0003 OBS0017 |
| RTTT-BD-CX-SC033 | [709542,743619); 00:11:49.542–00:12:23.619; APPROXIMATE | Opera O public media introduction | Opera O and public report | Earlier successful race depicted through circulation; not a complete tactical sequence | P0003 OBS0021; V0015 |
| RTTT-BD-CX-SC034 | [743701,778195); 00:12:23.701–00:12:58.195; APPROXIMATE | Opera O private nighttime view | Opera O | Open eyes/droplets and clock/calendar; cause remains open | P0003 OBS0022; L0053-L |

## Bounded factual observations

Source-caption statements are direct evidence that a statement is represented, not objective certification of its content. Subject/speaker assignment follows checked labels/context; cue1489 is deliberately excluded as a settled speaker fact.

```json
{
  "observation_id": "RTTT-BD-CX-OBS0113",
  "source_interval_ms": {
    "start": 50008,
    "end": 57057,
    "precision": "EXACT_PGS_BOUNDARIES; discontinuous cue set where listed"
  },
  "display_clock": "[00:00:50.008,00:00:57.057)",
  "cue_or_frame_ref": [
    "PGS6",
    "PGS7"
  ],
  "derivative_refs": [
    {
      "pgs_cue": 6,
      "crop_sha256": "ee59676c8e85170fbc6decfbedb81a6039c667e40da34971922f2d33d82535c7"
    },
    {
      "pgs_cue": 7,
      "crop_sha256": "0a557205fa7fcc2c16e00187568e7a749cf917b4f0effed82538ece3ab4b9b0e"
    }
  ],
  "sequence_checkpoint_ids": [
    "UM_RTTT_CX_P_OBSERVATIONS_0001"
  ],
  "speaker_or_subjects": "Narrator",
  "observation_kind": "DIALOGUE_OR_CAPTION",
  "inspection_lane": "TEXT; original PGS checks attributed in originals",
  "japanese_locator_gloss_not_quotation": "まだ 誰にも分からない",
  "gloss_status": "ANALYST_SHORT_LEXICAL_GLOSS; exact checked quotations belong to cited original PGS records and L anchor table",
  "translation_and_bounded_observation": "The opening captions state future race results are still unknown to anyone.",
  "epistemic_state": "PRIMARY_SOURCE_OBSERVATION",
  "statement_truth_boundary": "Wording/represented attribution only; underlying belief not certified",
  "evidentiary_strength": "MODERATE",
  "strength_scope": "Mixed original-PGS checks and OCR navigation; exact checked cues/attribution in cited frozen records. Locator gloss is not a quotation.",
  "observed_visual_details": "Refer separately to frozen STILL observations; not inferred from caption",
  "independent_contribution_ref": "P:0001;R:0001;V:0001–0002",
  "related_claim_ids": [
    "RTTT-BD-CX-CLM0001",
    "RTTT-BD-CX-CLM0016"
  ],
  "lineage": "POST_FREEZE ledger extraction from original independent observations; no newly independent corroboration claimed",
  "scene_ids": [],
  "scene_join_note": "Per-selected-cue/frame overlap only; enclosing discontinuous min/max span never joins intervening scenes. Unmatched selected cues remain authoritative unassigned locators.",
  "unassigned_selected_intervals": [
    {
      "start": 50008,
      "end": 54638
    },
    {
      "start": 54721,
      "end": 57057
    }
  ],
  "team_review_state": "QUALIFIED"
}
```

```json
{
  "observation_id": "RTTT-BD-CX-OBS0114",
  "source_interval_ms": {
    "start": 120370,
    "end": 124166,
    "precision": "EXACT_PGS_BOUNDARIES; discontinuous cue set where listed"
  },
  "display_clock": "[00:02:00.370,00:02:04.166)",
  "cue_or_frame_ref": [
    "PGS31",
    "PGS32"
  ],
  "derivative_refs": [
    {
      "pgs_cue": 31,
      "crop_sha256": "ee89c7903f8997f5e986fa7867f89b33fd60febf98f636fbfa4e66c0296e1f85"
    },
    {
      "pgs_cue": 32,
      "crop_sha256": "4047264f95ac4c835dabed574339b4356a55f624f08b6d2c9b34e87993ed4d45"
    }
  ],
  "sequence_checkpoint_ids": [
    "UM_RTTT_CX_P_OBSERVATIONS_0001"
  ],
  "speaker_or_subjects": "Race commentary",
  "observation_kind": "DIALOGUE_OR_CAPTION",
  "inspection_lane": "TEXT; original PGS checks attributed in originals",
  "japanese_locator_gloss_not_quotation": "ナリタトップロード",
  "gloss_status": "ANALYST_SHORT_LEXICAL_GLOSS; exact checked quotations belong to cited original PGS records and L anchor table",
  "translation_and_bounded_observation": "The opening result captions identify Top Road as winner.",
  "epistemic_state": "PRIMARY_SOURCE_OBSERVATION",
  "statement_truth_boundary": "Wording/represented attribution only; underlying belief not certified",
  "evidentiary_strength": "MODERATE",
  "strength_scope": "Mixed original-PGS checks and OCR navigation; exact checked cues/attribution in cited frozen records. Locator gloss is not a quotation.",
  "observed_visual_details": "Refer separately to frozen STILL observations; not inferred from caption",
  "independent_contribution_ref": "P:0003–0008;V:0003–0006,0083",
  "related_claim_ids": [
    "RTTT-BD-CX-CLM0002",
    "RTTT-BD-CX-CLM0018"
  ],
  "lineage": "POST_FREEZE ledger extraction from original independent observations; no newly independent corroboration claimed",
  "scene_ids": [
    "RTTT-BD-CX-SC001"
  ],
  "scene_join_note": "Per-selected-cue/frame overlap only; enclosing discontinuous min/max span never joins intervening scenes. Unmatched selected cues remain authoritative unassigned locators.",
  "unassigned_selected_intervals": [],
  "team_review_state": "QUALIFIED"
}
```

```json
{
  "observation_id": "RTTT-BD-CX-OBS0115",
  "source_interval_ms": {
    "start": 315941,
    "end": 318235,
    "precision": "EXACT_PGS_BOUNDARIES; discontinuous cue set where listed"
  },
  "display_clock": "[00:05:15.941,00:05:18.235)",
  "cue_or_frame_ref": [
    "PGS93"
  ],
  "derivative_refs": [
    {
      "pgs_cue": 93,
      "crop_sha256": "afe4809f30750bace3c1adf4079003a84f84c6416bd5ad76d95c9bd0b2ea1f77"
    }
  ],
  "sequence_checkpoint_ids": [
    "UM_RTTT_CX_P_OBSERVATIONS_0002"
  ],
  "speaker_or_subjects": "Narita Top Road → Okita",
  "observation_kind": "DIALOGUE_OR_CAPTION",
  "inspection_lane": "TEXT; original PGS checks attributed in originals",
  "japanese_locator_gloss_not_quotation": "恩返しの番",
  "gloss_status": "ANALYST_SHORT_LEXICAL_GLOSS; exact checked quotations belong to cited original PGS records and L anchor table",
  "translation_and_bounded_observation": "Top Road calls the next step her turn to repay kindness.",
  "epistemic_state": "PRIMARY_SOURCE_OBSERVATION",
  "statement_truth_boundary": "Wording/represented attribution only; underlying belief not certified",
  "evidentiary_strength": "MODERATE",
  "strength_scope": "Mixed original-PGS checks and OCR navigation; exact checked cues/attribution in cited frozen records. Locator gloss is not a quotation.",
  "observed_visual_details": "Refer separately to frozen STILL observations; not inferred from caption",
  "independent_contribution_ref": "P:0009–0015;L:0003;R:0002",
  "related_claim_ids": [
    "RTTT-BD-CX-CLM0001",
    "RTTT-BD-CX-CLM0003",
    "RTTT-BD-CX-CLM0004"
  ],
  "lineage": "POST_FREEZE ledger extraction from original independent observations; no newly independent corroboration claimed",
  "scene_ids": [],
  "scene_join_note": "Per-selected-cue/frame overlap only; enclosing discontinuous min/max span never joins intervening scenes. Unmatched selected cues remain authoritative unassigned locators.",
  "unassigned_selected_intervals": [
    {
      "start": 315941,
      "end": 318235
    }
  ],
  "team_review_state": "QUALIFIED"
}
```

```json
{
  "observation_id": "RTTT-BD-CX-OBS0116",
  "source_interval_ms": {
    "start": 392559,
    "end": 403320,
    "precision": "EXACT_PGS_BOUNDARIES; discontinuous cue set where listed"
  },
  "display_clock": "[00:06:32.559,00:06:43.320)",
  "cue_or_frame_ref": [
    "PGS122",
    "PGS125"
  ],
  "derivative_refs": [
    {
      "pgs_cue": 122,
      "crop_sha256": "1eeebb510e7a3dc351a9e82943cf46ce286ab64d135cad81e399a3b62be3f539"
    },
    {
      "pgs_cue": 125,
      "crop_sha256": "38bc57809392e7f34727bb308c380b8f3b65b9b2d54cdafaeecffdbb9cc14215"
    }
  ],
  "sequence_checkpoint_ids": [
    "UM_RTTT_CX_P_OBSERVATIONS_0003"
  ],
  "speaker_or_subjects": "Admire Vega → Narita Top Road",
  "observation_kind": "DIALOGUE_OR_CAPTION",
  "inspection_lane": "TEXT; original PGS checks attributed in originals",
  "japanese_locator_gloss_not_quotation": "放っておくと",
  "gloss_status": "ANALYST_SHORT_LEXICAL_GLOSS; exact checked quotations belong to cited original PGS records and L anchor table",
  "translation_and_bounded_observation": "The corridor captions direct attention to treating the scrape; original frozen still records show bandage care.",
  "epistemic_state": "PRIMARY_SOURCE_OBSERVATION",
  "statement_truth_boundary": "Wording/represented attribution only; underlying belief not certified",
  "evidentiary_strength": "MODERATE",
  "strength_scope": "Mixed original-PGS checks and OCR navigation; exact checked cues/attribution in cited frozen records. Locator gloss is not a quotation.",
  "observed_visual_details": "Refer separately to frozen STILL observations; not inferred from caption",
  "independent_contribution_ref": "P:0016–0024;L:0005;R:0003",
  "related_claim_ids": [
    "RTTT-BD-CX-CLM0013",
    "RTTT-BD-CX-CLM0015"
  ],
  "lineage": "POST_FREEZE ledger extraction from original independent observations; no newly independent corroboration claimed",
  "scene_ids": [
    "RTTT-BD-CX-SC003"
  ],
  "scene_join_note": "Per-selected-cue/frame overlap only; enclosing discontinuous min/max span never joins intervening scenes. Unmatched selected cues remain authoritative unassigned locators.",
  "unassigned_selected_intervals": [],
  "team_review_state": "QUALIFIED"
}
```

```json
{
  "observation_id": "RTTT-BD-CX-OBS0117",
  "source_interval_ms": {
    "start": 655029,
    "end": 672672,
    "precision": "EXACT_PGS_BOUNDARIES; discontinuous cue set where listed"
  },
  "display_clock": "[00:10:55.029,00:11:12.672)",
  "cue_or_frame_ref": [
    "PGS203",
    "PGS208"
  ],
  "derivative_refs": [
    {
      "pgs_cue": 203,
      "crop_sha256": "7bd3d5137717ed27b4dc6b7abae3cb1b49e64cea1c8c6d5626e8f7bf529bd8aa"
    },
    {
      "pgs_cue": 208,
      "crop_sha256": "9ffa17335b56a1851fdc62eb322d48e30b0f0d9e01684895cb45c8156a20dc1e"
    }
  ],
  "sequence_checkpoint_ids": [
    "UM_RTTT_CX_P_OBSERVATIONS_0003"
  ],
  "speaker_or_subjects": "Okita → Narita Top Road",
  "observation_kind": "DIALOGUE_OR_CAPTION",
  "inspection_lane": "TEXT; original PGS checks attributed in originals",
  "japanese_locator_gloss_not_quotation": "逃げねえ",
  "gloss_status": "ANALYST_SHORT_LEXICAL_GLOSS; exact checked quotations belong to cited original PGS records and L anchor table",
  "translation_and_bounded_observation": "The recollected trainer account values entering races despite nervousness and connects that conduct to support.",
  "epistemic_state": "PRIMARY_SOURCE_OBSERVATION",
  "statement_truth_boundary": "Wording/represented attribution only; underlying belief not certified",
  "evidentiary_strength": "MODERATE",
  "strength_scope": "Mixed original-PGS checks and OCR navigation; exact checked cues/attribution in cited frozen records. Locator gloss is not a quotation.",
  "observed_visual_details": "Refer separately to frozen STILL observations; not inferred from caption",
  "independent_contribution_ref": "P:0020–0024;R:0005",
  "related_claim_ids": [
    "RTTT-BD-CX-CLM0003",
    "RTTT-BD-CX-CLM0005"
  ],
  "lineage": "POST_FREEZE ledger extraction from original independent observations; no newly independent corroboration claimed",
  "scene_ids": [
    "RTTT-BD-CX-SC004"
  ],
  "scene_join_note": "Per-selected-cue/frame overlap only; enclosing discontinuous min/max span never joins intervening scenes. Unmatched selected cues remain authoritative unassigned locators.",
  "unassigned_selected_intervals": [],
  "team_review_state": "QUALIFIED"
}
```

```json
{
  "observation_id": "RTTT-BD-CX-OBS0118",
  "source_interval_ms": {
    "start": 959667,
    "end": 984317,
    "precision": "EXACT_PGS_BOUNDARIES; discontinuous cue set where listed"
  },
  "display_clock": "[00:15:59.667,00:16:24.317)",
  "cue_or_frame_ref": [
    "PGS289",
    "PGS297"
  ],
  "derivative_refs": [
    {
      "pgs_cue": 289,
      "crop_sha256": "050414eeabd93e7133a28a4d31b30930d0a62e50e50db2a42f612a899b412a32"
    },
    {
      "pgs_cue": 297,
      "crop_sha256": "51d55b8393bb988825bcd5e531945c5acaa3e504b4e216a7fe1f2a28241b7499"
    }
  ],
  "sequence_checkpoint_ids": [
    "UM_RTTT_CX_P_OBSERVATIONS_0004"
  ],
  "speaker_or_subjects": "T.M. Opera O / Oguri Cap context",
  "observation_kind": "DIALOGUE_OR_CAPTION",
  "inspection_lane": "TEXT; original PGS checks attributed in originals",
  "japanese_locator_gloss_not_quotation": "疲労でボロボロ",
  "gloss_status": "ANALYST_SHORT_LEXICAL_GLOSS; exact checked quotations belong to cited original PGS records and L anchor table",
  "translation_and_bounded_observation": "Opera O reports fatigue and later credits another runner’s words with changing confidence into conviction.",
  "epistemic_state": "PRIMARY_SOURCE_OBSERVATION",
  "statement_truth_boundary": "Wording/represented attribution only; underlying belief not certified",
  "evidentiary_strength": "MODERATE",
  "strength_scope": "Mixed original-PGS checks and OCR navigation; exact checked cues/attribution in cited frozen records. Locator gloss is not a quotation.",
  "observed_visual_details": "Refer separately to frozen STILL observations; not inferred from caption",
  "independent_contribution_ref": "P:0025–0029;L:0010;R:0006",
  "related_claim_ids": [
    "RTTT-BD-CX-CLM0012"
  ],
  "lineage": "POST_FREEZE ledger extraction from original independent observations; no newly independent corroboration claimed",
  "scene_ids": [
    "RTTT-BD-CX-SC006"
  ],
  "scene_join_note": "Per-selected-cue/frame overlap only; enclosing discontinuous min/max span never joins intervening scenes. Unmatched selected cues remain authoritative unassigned locators.",
  "unassigned_selected_intervals": [],
  "team_review_state": "QUALIFIED"
}
```

```json
{
  "observation_id": "RTTT-BD-CX-OBS0119",
  "source_interval_ms": {
    "start": 1034992,
    "end": 1038621,
    "precision": "EXACT_PGS_BOUNDARIES; discontinuous cue set where listed"
  },
  "display_clock": "[00:17:14.992,00:17:18.621)",
  "cue_or_frame_ref": [
    "PGS307"
  ],
  "derivative_refs": [
    {
      "pgs_cue": 307,
      "crop_sha256": "1f75f8cd6420ea977a1402d03e753c9b4bede8cbe2c889ea229c9b39a1ae4825"
    }
  ],
  "sequence_checkpoint_ids": [
    "UM_RTTT_CX_P_OBSERVATIONS_0004"
  ],
  "speaker_or_subjects": "Admire Vega → sister-addressed addressee",
  "observation_kind": "DIALOGUE_OR_CAPTION",
  "inspection_lane": "TEXT; original PGS checks attributed in originals",
  "japanese_locator_gloss_not_quotation": "償えない",
  "gloss_status": "ANALYST_SHORT_LEXICAL_GLOSS; exact checked quotations belong to cited original PGS records and L anchor table",
  "translation_and_bounded_observation": "Vega frames victory as the only means of making amends to the addressee.",
  "epistemic_state": "PRIMARY_SOURCE_OBSERVATION",
  "statement_truth_boundary": "Wording/represented attribution only; underlying belief not certified",
  "evidentiary_strength": "MODERATE",
  "strength_scope": "Mixed original-PGS checks and OCR navigation; exact checked cues/attribution in cited frozen records. Locator gloss is not a quotation.",
  "observed_visual_details": "Refer separately to frozen STILL observations; not inferred from caption",
  "independent_contribution_ref": "P:0029;L:0011",
  "related_claim_ids": [
    "RTTT-BD-CX-CLM0008",
    "RTTT-BD-CX-CLM0009"
  ],
  "lineage": "POST_FREEZE ledger extraction from original independent observations; no newly independent corroboration claimed",
  "scene_ids": [],
  "scene_join_note": "Per-selected-cue/frame overlap only; enclosing discontinuous min/max span never joins intervening scenes. Unmatched selected cues remain authoritative unassigned locators.",
  "unassigned_selected_intervals": [
    {
      "start": 1034992,
      "end": 1038621
    }
  ],
  "team_review_state": "QUALIFIED"
}
```

```json
{
  "observation_id": "RTTT-BD-CX-OBS0120",
  "source_interval_ms": {
    "start": 1388178,
    "end": 1395686,
    "precision": "EXACT_PGS_BOUNDARIES; discontinuous cue set where listed"
  },
  "display_clock": "[00:23:08.178,00:23:15.686)",
  "cue_or_frame_ref": [
    "PGS406",
    "PGS407",
    "PGS408"
  ],
  "derivative_refs": [
    {
      "pgs_cue": 406,
      "crop_sha256": "f76d84203fe9e4cbd4017b498ddc14fa0f1665a204a88e43d196e190d3be5a1e"
    },
    {
      "pgs_cue": 407,
      "crop_sha256": "2464363aee839a8b3a136f60c741c57386f09e62dbc789dff1c3e577041e04c2"
    },
    {
      "pgs_cue": 408,
      "crop_sha256": "bf377fc76b06a6cb15ed06f3ac5e2ea2d2d94e48f8062800c2a43154a379492d"
    }
  ],
  "sequence_checkpoint_ids": [
    "UM_RTTT_CX_P_OBSERVATIONS_0005"
  ],
  "speaker_or_subjects": "Satsuki commentary",
  "observation_kind": "DIALOGUE_OR_CAPTION",
  "inspection_lane": "TEXT; original PGS checks attributed in originals",
  "japanese_locator_gloss_not_quotation": "テイエムオペラオー",
  "gloss_status": "ANALYST_SHORT_LEXICAL_GLOSS; exact checked quotations belong to cited original PGS records and L anchor table",
  "translation_and_bounded_observation": "The Satsuki result captions identify Opera O as winner.",
  "epistemic_state": "PRIMARY_SOURCE_OBSERVATION",
  "statement_truth_boundary": "Wording/represented attribution only; underlying belief not certified",
  "evidentiary_strength": "MODERATE",
  "strength_scope": "Mixed original-PGS checks and OCR navigation; exact checked cues/attribution in cited frozen records. Locator gloss is not a quotation.",
  "observed_visual_details": "Refer separately to frozen STILL observations; not inferred from caption",
  "independent_contribution_ref": "P:0030–0038;V:0022–0028",
  "related_claim_ids": [
    "RTTT-BD-CX-CLM0002",
    "RTTT-BD-CX-CLM0018"
  ],
  "lineage": "POST_FREEZE ledger extraction from original independent observations; no newly independent corroboration claimed",
  "scene_ids": [
    "RTTT-BD-CX-SC007"
  ],
  "scene_join_note": "Per-selected-cue/frame overlap only; enclosing discontinuous min/max span never joins intervening scenes. Unmatched selected cues remain authoritative unassigned locators.",
  "unassigned_selected_intervals": [],
  "team_review_state": "QUALIFIED"
}
```

```json
{
  "observation_id": "RTTT-BD-CX-OBS0121",
  "source_interval_ms": {
    "start": 1642975,
    "end": 1646270,
    "precision": "EXACT_PGS_BOUNDARIES; discontinuous cue set where listed"
  },
  "display_clock": "[00:27:22.975,00:27:26.270)",
  "cue_or_frame_ref": [
    "PGS477"
  ],
  "derivative_refs": [
    {
      "pgs_cue": 477,
      "crop_sha256": "4c56c2435db84af5b587c8a0dd8e9d3760345ca9112c3bdd97700a2c143cf417"
    }
  ],
  "sequence_checkpoint_ids": [
    "UM_RTTT_CX_P_OBSERVATIONS_0006"
  ],
  "speaker_or_subjects": "Okita → cheering classmates",
  "observation_kind": "DIALOGUE_OR_CAPTION",
  "inspection_lane": "TEXT; original PGS checks attributed in originals",
  "japanese_locator_gloss_not_quotation": "プレッシャー",
  "gloss_status": "ANALYST_SHORT_LEXICAL_GLOSS; exact checked quotations belong to cited original PGS records and L anchor table",
  "translation_and_bounded_observation": "Okita asks others not to put too much pressure on Top Road.",
  "epistemic_state": "PRIMARY_SOURCE_OBSERVATION",
  "statement_truth_boundary": "Wording/represented attribution only; underlying belief not certified",
  "evidentiary_strength": "MODERATE",
  "strength_scope": "Mixed original-PGS checks and OCR navigation; exact checked cues/attribution in cited frozen records. Locator gloss is not a quotation.",
  "observed_visual_details": "Refer separately to frozen STILL observations; not inferred from caption",
  "independent_contribution_ref": "P:0039–0040;R:0008",
  "related_claim_ids": [
    "RTTT-BD-CX-CLM0004",
    "RTTT-BD-CX-CLM0005"
  ],
  "lineage": "POST_FREEZE ledger extraction from original independent observations; no newly independent corroboration claimed",
  "scene_ids": [],
  "scene_join_note": "Per-selected-cue/frame overlap only; enclosing discontinuous min/max span never joins intervening scenes. Unmatched selected cues remain authoritative unassigned locators.",
  "unassigned_selected_intervals": [
    {
      "start": 1642975,
      "end": 1646270
    }
  ],
  "team_review_state": "QUALIFIED"
}
```

```json
{
  "observation_id": "RTTT-BD-CX-OBS0122",
  "source_interval_ms": {
    "start": 1738237,
    "end": 1746995,
    "precision": "EXACT_PGS_BOUNDARIES; discontinuous cue set where listed"
  },
  "display_clock": "[00:28:58.237,00:29:06.995)",
  "cue_or_frame_ref": [
    "PGS505",
    "PGS506",
    "PGS507"
  ],
  "derivative_refs": [
    {
      "pgs_cue": 505,
      "crop_sha256": "e2e6c3b38db858c331d64fd23b266cb8c5efc5207b57188d9c654e7f1a40b51a"
    },
    {
      "pgs_cue": 506,
      "crop_sha256": "750086381e5ffc6b3dd535c3ed5069a378d9f803141333f09efea927dff9f7cf"
    },
    {
      "pgs_cue": 507,
      "crop_sha256": "81cd69bf49070a91b8bbb3756da96c3152c3cad494ba4f06d3abbc170a0aa152"
    }
  ],
  "sequence_checkpoint_ids": [
    "UM_RTTT_CX_P_OBSERVATIONS_0006"
  ],
  "speaker_or_subjects": "T.M. Opera O → Meisho Doto",
  "observation_kind": "DIALOGUE_OR_CAPTION",
  "inspection_lane": "TEXT; original PGS checks attributed in originals",
  "japanese_locator_gloss_not_quotation": "君もいずれ",
  "gloss_status": "ANALYST_SHORT_LEXICAL_GLOSS; exact checked quotations belong to cited original PGS records and L anchor table",
  "translation_and_bounded_observation": "Opera O predicts Doto will receive public expectations and joy in her own future.",
  "epistemic_state": "PRIMARY_SOURCE_OBSERVATION",
  "statement_truth_boundary": "Wording/represented attribution only; underlying belief not certified",
  "evidentiary_strength": "MODERATE",
  "strength_scope": "Mixed original-PGS checks and OCR navigation; exact checked cues/attribution in cited frozen records. Locator gloss is not a quotation.",
  "observed_visual_details": "Refer separately to frozen STILL observations; not inferred from caption",
  "independent_contribution_ref": "P:0039–0044;L:0017;R:0009",
  "related_claim_ids": [
    "RTTT-BD-CX-CLM0012",
    "RTTT-BD-CX-CLM0015"
  ],
  "lineage": "POST_FREEZE ledger extraction from original independent observations; no newly independent corroboration claimed",
  "scene_ids": [],
  "scene_join_note": "Per-selected-cue/frame overlap only; enclosing discontinuous min/max span never joins intervening scenes. Unmatched selected cues remain authoritative unassigned locators.",
  "unassigned_selected_intervals": [
    {
      "start": 1738237,
      "end": 1741114
    },
    {
      "start": 1741198,
      "end": 1744326
    },
    {
      "start": 1744409,
      "end": 1746995
    }
  ],
  "team_review_state": "QUALIFIED"
}
```

```json
{
  "observation_id": "RTTT-BD-CX-OBS0123",
  "source_interval_ms": {
    "start": 1863653,
    "end": 1894935,
    "precision": "EXACT_PGS_BOUNDARIES; discontinuous cue set where listed"
  },
  "display_clock": "[00:31:03.653,00:31:34.935)",
  "cue_or_frame_ref": [
    "PGS528",
    "PGS533",
    "PGS535"
  ],
  "derivative_refs": [
    {
      "pgs_cue": 528,
      "crop_sha256": "b2c4e362d188f5cb71580b9258c0615fadd52ef4554934471e15f18ededae48c"
    },
    {
      "pgs_cue": 533,
      "crop_sha256": "09482baaf714afdddccf998f43aae754adc578f84cc78014aed385698209e8d4"
    },
    {
      "pgs_cue": 535,
      "crop_sha256": "fd4ef698ead8f1d77dece971feafd03d515439fe65ce5d69f2369c62372f8bc6"
    }
  ],
  "sequence_checkpoint_ids": [
    "UM_RTTT_CX_P_OBSERVATIONS_0006"
  ],
  "speaker_or_subjects": "Admire Vega’s private account",
  "observation_kind": "DIALOGUE_OR_CAPTION",
  "inspection_lane": "TEXT; original PGS checks attributed in originals",
  "japanese_locator_gloss_not_quotation": "確信した",
  "gloss_status": "ANALYST_SHORT_LEXICAL_GLOSS; exact checked quotations belong to cited original PGS records and L anchor table",
  "translation_and_bounded_observation": "Vega distinguishes later-told family history from certainty about the sister’s presence/sacrifice.",
  "epistemic_state": "PRIMARY_SOURCE_OBSERVATION",
  "statement_truth_boundary": "Wording/represented attribution only; underlying belief not certified",
  "evidentiary_strength": "MODERATE",
  "strength_scope": "Mixed original-PGS checks and OCR navigation; exact checked cues/attribution in cited frozen records. Locator gloss is not a quotation.",
  "observed_visual_details": "Refer separately to frozen STILL observations; not inferred from caption",
  "independent_contribution_ref": "P:0039–0044;L:0018;R:0010",
  "related_claim_ids": [
    "RTTT-BD-CX-CLM0008",
    "RTTT-BD-CX-CLM0010"
  ],
  "lineage": "POST_FREEZE ledger extraction from original independent observations; no newly independent corroboration claimed",
  "scene_ids": [
    "RTTT-BD-CX-SC008"
  ],
  "scene_join_note": "Per-selected-cue/frame overlap only; enclosing discontinuous min/max span never joins intervening scenes. Unmatched selected cues remain authoritative unassigned locators.",
  "unassigned_selected_intervals": [],
  "team_review_state": "QUALIFIED"
}
```

```json
{
  "observation_id": "RTTT-BD-CX-OBS0124",
  "source_interval_ms": {
    "start": 1979603,
    "end": 1989905,
    "precision": "EXACT_PGS_BOUNDARIES; discontinuous cue set where listed"
  },
  "display_clock": "[00:32:59.603,00:33:09.905)",
  "cue_or_frame_ref": [
    "PGS555",
    "PGS556"
  ],
  "derivative_refs": [
    {
      "pgs_cue": 555,
      "crop_sha256": "2c0c719404a066d5b80b24c18b7b756a28e81188adf7cd4e923ec737939afaa5"
    },
    {
      "pgs_cue": 556,
      "crop_sha256": "b7d7d32e3353f95b78215ad97431a63040e318ccb604985bd9836b01c9b67d79"
    }
  ],
  "sequence_checkpoint_ids": [
    "UM_RTTT_CX_P_OBSERVATIONS_0006"
  ],
  "speaker_or_subjects": "Admire Vega’s private appraisal",
  "observation_kind": "DIALOGUE_OR_CAPTION",
  "inspection_lane": "TEXT; original PGS checks attributed in originals",
  "japanese_locator_gloss_not_quotation": "まぶしい",
  "gloss_status": "ANALYST_SHORT_LEXICAL_GLOSS; exact checked quotations belong to cited original PGS records and L anchor table",
  "translation_and_bounded_observation": "Vega describes Top Road as straightforward and somewhat dazzling while wanting not to lose to the two.",
  "epistemic_state": "PRIMARY_SOURCE_OBSERVATION",
  "statement_truth_boundary": "Wording/represented attribution only; underlying belief not certified",
  "evidentiary_strength": "MODERATE",
  "strength_scope": "Mixed original-PGS checks and OCR navigation; exact checked cues/attribution in cited frozen records. Locator gloss is not a quotation.",
  "observed_visual_details": "Refer separately to frozen STILL observations; not inferred from caption",
  "independent_contribution_ref": "P:0042;L:0019;R:0011",
  "related_claim_ids": [
    "RTTT-BD-CX-CLM0009",
    "RTTT-BD-CX-CLM0013"
  ],
  "lineage": "POST_FREEZE ledger extraction from original independent observations; no newly independent corroboration claimed",
  "scene_ids": [
    "RTTT-BD-CX-SC008"
  ],
  "scene_join_note": "Per-selected-cue/frame overlap only; enclosing discontinuous min/max span never joins intervening scenes. Unmatched selected cues remain authoritative unassigned locators.",
  "unassigned_selected_intervals": [],
  "team_review_state": "QUALIFIED"
}
```

```json
{
  "observation_id": "RTTT-BD-CX-OBS0125",
  "source_interval_ms": {
    "start": 2368408,
    "end": 2384257,
    "precision": "EXACT_PGS_BOUNDARIES; discontinuous cue set where listed"
  },
  "display_clock": "[00:39:28.408,00:39:44.257)",
  "cue_or_frame_ref": [
    "PGS658",
    "PGS659"
  ],
  "derivative_refs": [
    {
      "pgs_cue": 658,
      "crop_sha256": "4d03f2f5a8d5648f88d32579695a40d902dbf30df91ad7b2ba6189ed4f71d467"
    },
    {
      "pgs_cue": 659,
      "crop_sha256": "6d02556c80c48a3c3c9c80b72b751acc10899f01ce765161dd36c445df4a1c9b"
    }
  ],
  "sequence_checkpoint_ids": [
    "UM_RTTT_CX_P_OBSERVATIONS_0008"
  ],
  "speaker_or_subjects": "Admire Vega",
  "observation_kind": "DIALOGUE_OR_CAPTION",
  "inspection_lane": "TEXT; original PGS checks attributed in originals",
  "japanese_locator_gloss_not_quotation": "独りがいい",
  "gloss_status": "ANALYST_SHORT_LEXICAL_GLOSS; exact checked quotations belong to cited original PGS records and L anchor table",
  "translation_and_bounded_observation": "Vega moves from solitude being sufficient to asserting solitude as preferable.",
  "epistemic_state": "PRIMARY_SOURCE_OBSERVATION",
  "statement_truth_boundary": "Wording/represented attribution only; underlying belief not certified",
  "evidentiary_strength": "MODERATE",
  "strength_scope": "Mixed original-PGS checks and OCR navigation; exact checked cues/attribution in cited frozen records. Locator gloss is not a quotation.",
  "observed_visual_details": "Refer separately to frozen STILL observations; not inferred from caption",
  "independent_contribution_ref": "P:0060;L:0023;R:0013",
  "related_claim_ids": [
    "RTTT-BD-CX-CLM0013",
    "RTTT-BD-CX-CLM0016"
  ],
  "lineage": "POST_FREEZE ledger extraction from original independent observations; no newly independent corroboration claimed",
  "scene_ids": [
    "RTTT-BD-CX-SC010"
  ],
  "scene_join_note": "Per-selected-cue/frame overlap only; enclosing discontinuous min/max span never joins intervening scenes. Unmatched selected cues remain authoritative unassigned locators.",
  "unassigned_selected_intervals": [],
  "team_review_state": "QUALIFIED"
}
```

```json
{
  "observation_id": "RTTT-BD-CX-OBS0126",
  "source_interval_ms": {
    "start": 2450448,
    "end": 2456287,
    "precision": "EXACT_PGS_BOUNDARIES; discontinuous cue set where listed"
  },
  "display_clock": "[00:40:50.448,00:40:56.287)",
  "cue_or_frame_ref": [
    "PGS675",
    "PGS676"
  ],
  "derivative_refs": [
    {
      "pgs_cue": 675,
      "crop_sha256": "4cad308b6af60167fe8b841559a67a706290b720f02bd3f3471470247c450140"
    },
    {
      "pgs_cue": 676,
      "crop_sha256": "2bb208fcd116b29c588d7d074e08985458d8ebc3f8c53c7aba297f568b90fe11"
    }
  ],
  "sequence_checkpoint_ids": [
    "UM_RTTT_CX_P_OBSERVATIONS_0009"
  ],
  "speaker_or_subjects": "Derby introduction",
  "observation_kind": "DIALOGUE_OR_CAPTION",
  "inspection_lane": "TEXT; original PGS checks attributed in originals",
  "japanese_locator_gloss_not_quotation": "皐月賞３着",
  "gloss_status": "ANALYST_SHORT_LEXICAL_GLOSS; exact checked quotations belong to cited original PGS records and L anchor table",
  "translation_and_bounded_observation": "The Derby entry explicitly calls Top Road third at Satsuki and first favorite now.",
  "epistemic_state": "PRIMARY_SOURCE_OBSERVATION",
  "statement_truth_boundary": "Wording/represented attribution only; underlying belief not certified",
  "evidentiary_strength": "MODERATE",
  "strength_scope": "Mixed original-PGS checks and OCR navigation; exact checked cues/attribution in cited frozen records. Locator gloss is not a quotation.",
  "observed_visual_details": "Refer separately to frozen STILL observations; not inferred from caption",
  "independent_contribution_ref": "P:0061",
  "related_claim_ids": [
    "RTTT-BD-CX-CLM0002",
    "RTTT-BD-CX-CLM0018"
  ],
  "lineage": "POST_FREEZE ledger extraction from original independent observations; no newly independent corroboration claimed",
  "scene_ids": [],
  "scene_join_note": "Per-selected-cue/frame overlap only; enclosing discontinuous min/max span never joins intervening scenes. Unmatched selected cues remain authoritative unassigned locators.",
  "unassigned_selected_intervals": [
    {
      "start": 2450448,
      "end": 2452367
    },
    {
      "start": 2452450,
      "end": 2456287
    }
  ],
  "team_review_state": "QUALIFIED"
}
```

```json
{
  "observation_id": "RTTT-BD-CX-OBS0127",
  "source_interval_ms": {
    "start": 2661534,
    "end": 2665454,
    "precision": "EXACT_PGS_BOUNDARIES; discontinuous cue set where listed"
  },
  "display_clock": "[00:44:21.534,00:44:25.454)",
  "cue_or_frame_ref": [
    "PGS729",
    "PGS730"
  ],
  "derivative_refs": [
    {
      "pgs_cue": 729,
      "crop_sha256": "169f94bb135fef7bbfff887ce83a187bdb5b04be7883a9634181ee81fa268c31"
    },
    {
      "pgs_cue": 730,
      "crop_sha256": "eed53e5cc4ffcabc8c863a4658c44f43ef49e2f61bfddeb0e333657f438136e1"
    }
  ],
  "sequence_checkpoint_ids": [
    "UM_RTTT_CX_P_OBSERVATIONS_0009"
  ],
  "speaker_or_subjects": "Admire Vega’s captioned thought",
  "observation_kind": "DIALOGUE_OR_CAPTION",
  "inspection_lane": "TEXT; original PGS checks attributed in originals",
  "japanese_locator_gloss_not_quotation": "勝ちたい！ この２人に",
  "gloss_status": "ANALYST_SHORT_LEXICAL_GLOSS; exact checked quotations belong to cited original PGS records and L anchor table",
  "translation_and_bounded_observation": "Vega’s Derby wording changes from having to win to wanting to beat these particular two.",
  "epistemic_state": "PRIMARY_SOURCE_OBSERVATION",
  "statement_truth_boundary": "Wording/represented attribution only; underlying belief not certified",
  "evidentiary_strength": "MODERATE",
  "strength_scope": "Mixed original-PGS checks and OCR navigation; exact checked cues/attribution in cited frozen records. Locator gloss is not a quotation.",
  "observed_visual_details": "Refer separately to frozen STILL observations; not inferred from caption",
  "independent_contribution_ref": "P:0063;L:0024;R:0014",
  "related_claim_ids": [
    "RTTT-BD-CX-CLM0001",
    "RTTT-BD-CX-CLM0009",
    "RTTT-BD-CX-CLM0013"
  ],
  "lineage": "POST_FREEZE ledger extraction from original independent observations; no newly independent corroboration claimed",
  "scene_ids": [
    "RTTT-BD-CX-SC011"
  ],
  "scene_join_note": "Per-selected-cue/frame overlap only; enclosing discontinuous min/max span never joins intervening scenes. Unmatched selected cues remain authoritative unassigned locators.",
  "unassigned_selected_intervals": [],
  "team_review_state": "QUALIFIED"
}
```

```json
{
  "observation_id": "RTTT-BD-CX-OBS0128",
  "source_interval_ms": {
    "start": 2765554,
    "end": 2799213,
    "precision": "EXACT_PGS_BOUNDARIES; discontinuous cue set where listed"
  },
  "display_clock": "[00:46:05.554,00:46:39.213)",
  "cue_or_frame_ref": [
    "PGS761",
    "PGS762",
    "PGS765"
  ],
  "derivative_refs": [
    {
      "pgs_cue": 761,
      "crop_sha256": "017ae693a8cb66c2956261362d1733b88a71aeac0757f92244f831323375be23"
    },
    {
      "pgs_cue": 762,
      "crop_sha256": "366fcc8334ffcd48b3a98e4c68ad5c10518c9d9c01a970788a9461619888a2f2"
    },
    {
      "pgs_cue": 765,
      "crop_sha256": "03318ecfe04f4a6967ece5c3e9f225d29f60d774001c3789c8f71d9bff0cb189"
    }
  ],
  "sequence_checkpoint_ids": [
    "UM_RTTT_CX_P_OBSERVATIONS_0009"
  ],
  "speaker_or_subjects": "Derby commentary / Vega",
  "observation_kind": "DIALOGUE_OR_CAPTION",
  "inspection_lane": "TEXT; original PGS checks attributed in originals",
  "japanese_locator_gloss_not_quotation": "勝った… 勝てた",
  "gloss_status": "ANALYST_SHORT_LEXICAL_GLOSS; exact checked quotations belong to cited original PGS records and L anchor table",
  "translation_and_bounded_observation": "The commentary identifies Vega as Derby winner; Vega recognizes having won.",
  "epistemic_state": "PRIMARY_SOURCE_OBSERVATION",
  "statement_truth_boundary": "Wording/represented attribution only; underlying belief not certified",
  "evidentiary_strength": "MODERATE",
  "strength_scope": "Mixed original-PGS checks and OCR navigation; exact checked cues/attribution in cited frozen records. Locator gloss is not a quotation.",
  "observed_visual_details": "Refer separately to frozen STILL observations; not inferred from caption",
  "independent_contribution_ref": "P:0065;V:0035–0037",
  "related_claim_ids": [
    "RTTT-BD-CX-CLM0009",
    "RTTT-BD-CX-CLM0018"
  ],
  "lineage": "POST_FREEZE ledger extraction from original independent observations; no newly independent corroboration claimed",
  "scene_ids": [
    "RTTT-BD-CX-SC011"
  ],
  "scene_join_note": "Per-selected-cue/frame overlap only; enclosing discontinuous min/max span never joins intervening scenes. Unmatched selected cues remain authoritative unassigned locators.",
  "unassigned_selected_intervals": [],
  "team_review_state": "QUALIFIED"
}
```

```json
{
  "observation_id": "RTTT-BD-CX-OBS0129",
  "source_interval_ms": {
    "start": 2829201,
    "end": 2880503,
    "precision": "EXACT_PGS_BOUNDARIES; discontinuous cue set where listed"
  },
  "display_clock": "[00:47:09.201,00:48:00.503)",
  "cue_or_frame_ref": [
    "PGS768",
    "PGS769",
    "PGS776"
  ],
  "derivative_refs": [
    {
      "pgs_cue": 768,
      "crop_sha256": "bfde3aeee9e595952d2c43cee0f31e0ecdab04ea7d89aa22a42ed8c8e75ce142"
    },
    {
      "pgs_cue": 769,
      "crop_sha256": "00feff183502da6ba09116de14332878454ceef815dce4257aa5d758cd01b0a8"
    },
    {
      "pgs_cue": 776,
      "crop_sha256": "874f7f094b4122ac30dc7a2e6b65fde4f21384ff9ba31434534a0dd4c55f0aa5"
    }
  ],
  "sequence_checkpoint_ids": [
    "UM_RTTT_CX_P_OBSERVATIONS_0010"
  ],
  "speaker_or_subjects": "Top Road / Okita",
  "observation_kind": "DIALOGUE_OR_CAPTION",
  "inspection_lane": "TEXT; original PGS checks attributed in originals",
  "japanese_locator_gloss_not_quotation": "全力を出せた",
  "gloss_status": "ANALYST_SHORT_LEXICAL_GLOSS; exact checked quotations belong to cited original PGS records and L anchor table",
  "translation_and_bounded_observation": "Top Road says she gave everything; Okita affirms expenditure of strength after the loss.",
  "epistemic_state": "PRIMARY_SOURCE_OBSERVATION",
  "statement_truth_boundary": "Wording/represented attribution only; underlying belief not certified",
  "evidentiary_strength": "MODERATE",
  "strength_scope": "Mixed original-PGS checks and OCR navigation; exact checked cues/attribution in cited frozen records. Locator gloss is not a quotation.",
  "observed_visual_details": "Refer separately to frozen STILL observations; not inferred from caption",
  "independent_contribution_ref": "P:0067–0068;L:0025;R:0015",
  "related_claim_ids": [
    "RTTT-BD-CX-CLM0004",
    "RTTT-BD-CX-CLM0005"
  ],
  "lineage": "POST_FREEZE ledger extraction from original independent observations; no newly independent corroboration claimed",
  "scene_ids": [
    "RTTT-BD-CX-SC011"
  ],
  "scene_join_note": "Per-selected-cue/frame overlap only; enclosing discontinuous min/max span never joins intervening scenes. Unmatched selected cues remain authoritative unassigned locators.",
  "unassigned_selected_intervals": [],
  "team_review_state": "QUALIFIED"
}
```

```json
{
  "observation_id": "RTTT-BD-CX-OBS0130",
  "source_interval_ms": {
    "start": 2930052,
    "end": 2951157,
    "precision": "EXACT_PGS_BOUNDARIES; discontinuous cue set where listed"
  },
  "display_clock": "[00:48:50.052,00:49:11.157)",
  "cue_or_frame_ref": [
    "PGS788",
    "PGS789",
    "PGS791"
  ],
  "derivative_refs": [
    {
      "pgs_cue": 788,
      "crop_sha256": "35aa02ff7d7c796b06b0b347bcab96cdfc34739c2083b2eb0f3532c222b27922"
    },
    {
      "pgs_cue": 789,
      "crop_sha256": "8aadaf5fc6630d0126d35075e05b5e87c6b528cbe66e34a878533c000c446731"
    },
    {
      "pgs_cue": 791,
      "crop_sha256": "e46ff4746b660f5e058b315707ce537af42e8478b6abc3a59f29b68537ba64e9"
    }
  ],
  "sequence_checkpoint_ids": [
    "UM_RTTT_CX_P_OBSERVATIONS_0010"
  ],
  "speaker_or_subjects": "Admire Vega → sister",
  "observation_kind": "DIALOGUE_OR_CAPTION",
  "inspection_lane": "TEXT; original PGS checks attributed in originals",
  "japanese_locator_gloss_not_quotation": "楽しんだ 喜んだ",
  "gloss_status": "ANALYST_SHORT_LEXICAL_GLOSS; exact checked quotations belong to cited original PGS records and L anchor table",
  "translation_and_bounded_observation": "Vega acknowledges enjoying the race with the two and forgetting the sister.",
  "epistemic_state": "PRIMARY_SOURCE_OBSERVATION",
  "statement_truth_boundary": "Wording/represented attribution only; underlying belief not certified",
  "evidentiary_strength": "MODERATE",
  "strength_scope": "Mixed original-PGS checks and OCR navigation; exact checked cues/attribution in cited frozen records. Locator gloss is not a quotation.",
  "observed_visual_details": "Refer separately to frozen STILL observations; not inferred from caption",
  "independent_contribution_ref": "P:0069;L:0026",
  "related_claim_ids": [
    "RTTT-BD-CX-CLM0009",
    "RTTT-BD-CX-CLM0010"
  ],
  "lineage": "POST_FREEZE ledger extraction from original independent observations; no newly independent corroboration claimed",
  "scene_ids": [
    "RTTT-BD-CX-SC012"
  ],
  "scene_join_note": "Per-selected-cue/frame overlap only; enclosing discontinuous min/max span never joins intervening scenes. Unmatched selected cues remain authoritative unassigned locators.",
  "unassigned_selected_intervals": [],
  "team_review_state": "QUALIFIED"
}
```

```json
{
  "observation_id": "RTTT-BD-CX-OBS0131",
  "source_interval_ms": {
    "start": 3036158,
    "end": 3222678,
    "precision": "EXACT_PGS_BOUNDARIES; discontinuous cue set where listed"
  },
  "display_clock": "[00:50:36.158,00:53:42.678)",
  "cue_or_frame_ref": [
    "PGS814",
    "PGS866",
    "PGS868"
  ],
  "derivative_refs": [
    {
      "pgs_cue": 814,
      "crop_sha256": "2b52ae94f03aac55136041b998dfe5f435ee2b85587b9d8ec01f8b2c729c9491"
    },
    {
      "pgs_cue": 866,
      "crop_sha256": "5838ee4ca3096be48b6844a4d828d1a8e8e5f92985a433070a87c479d3e01ac2"
    },
    {
      "pgs_cue": 868,
      "crop_sha256": "0e7d40c811aea340dc119e752974983d77509166446403544ea81de527fac16a"
    }
  ],
  "sequence_checkpoint_ids": [
    "UM_RTTT_CX_P_OBSERVATIONS_0010",
    "UM_RTTT_CX_P_OBSERVATIONS_0011"
  ],
  "speaker_or_subjects": "Okita / Top Road",
  "observation_kind": "DIALOGUE_OR_CAPTION",
  "inspection_lane": "TEXT; original PGS checks attributed in originals",
  "japanese_locator_gloss_not_quotation": "休めって",
  "gloss_status": "ANALYST_SHORT_LEXICAL_GLOSS; exact checked quotations belong to cited original PGS records and L anchor table",
  "translation_and_bounded_observation": "Okita warns forcing practice risks injury; Top Road acknowledges rest instructions but says she must work harder.",
  "epistemic_state": "PRIMARY_SOURCE_OBSERVATION",
  "statement_truth_boundary": "Wording/represented attribution only; underlying belief not certified",
  "evidentiary_strength": "MODERATE",
  "strength_scope": "Mixed original-PGS checks and OCR navigation; exact checked cues/attribution in cited frozen records. Locator gloss is not a quotation.",
  "observed_visual_details": "Refer separately to frozen STILL observations; not inferred from caption",
  "independent_contribution_ref": "P:0070,0073;L:0028;R:0017",
  "related_claim_ids": [
    "RTTT-BD-CX-CLM0004",
    "RTTT-BD-CX-CLM0005"
  ],
  "lineage": "POST_FREEZE ledger extraction from original independent observations; no newly independent corroboration claimed",
  "scene_ids": [
    "RTTT-BD-CX-SC013"
  ],
  "scene_join_note": "Per-selected-cue/frame overlap only; enclosing discontinuous min/max span never joins intervening scenes. Unmatched selected cues remain authoritative unassigned locators.",
  "unassigned_selected_intervals": [
    {
      "start": 3217089,
      "end": 3218340
    },
    {
      "start": 3220092,
      "end": 3222678
    }
  ],
  "team_review_state": "QUALIFIED"
}
```

```json
{
  "observation_id": "RTTT-BD-CX-OBS0132",
  "source_interval_ms": {
    "start": 3152775,
    "end": 3170000,
    "precision": "EXACT_PGS_BOUNDARIES; discontinuous cue set where listed"
  },
  "display_clock": "[00:52:32.775,00:52:50.000)",
  "cue_or_frame_ref": [
    "PGS848",
    "PGS849",
    "PGS852",
    "PGS853"
  ],
  "derivative_refs": [
    {
      "pgs_cue": 848,
      "crop_sha256": "10ef4e6d1c53324aa5f58979ceeec890efb4a2224c661cd891d258cece02d091"
    },
    {
      "pgs_cue": 849,
      "crop_sha256": "eb1f3b1ff0b09a653e2bd7f6f55f5ca2cb11c9179250d1f0534c2bc3d20449f8"
    },
    {
      "pgs_cue": 852,
      "crop_sha256": "62c02a68bb59eb3eab5b14d7f3875a723e581d47017e13ee45ee98b15a2591ea"
    },
    {
      "pgs_cue": 853,
      "crop_sha256": "4bfc6235f83a697e33e74e8cce55fefb24a2da2b6b27558e71db31f8133be100"
    }
  ],
  "sequence_checkpoint_ids": [
    "UM_RTTT_CX_P_OBSERVATIONS_0010"
  ],
  "speaker_or_subjects": "Classmates → Top Road",
  "observation_kind": "DIALOGUE_OR_CAPTION",
  "inspection_lane": "TEXT; original PGS checks attributed in originals",
  "japanese_locator_gloss_not_quotation": "勝手にやってる",
  "gloss_status": "ANALYST_SHORT_LEXICAL_GLOSS; exact checked quotations belong to cited original PGS records and L anchor table",
  "translation_and_bounded_observation": "Classmates remake the banner voluntarily and refer to her prior help with notes.",
  "epistemic_state": "PRIMARY_SOURCE_OBSERVATION",
  "statement_truth_boundary": "Wording/represented attribution only; underlying belief not certified",
  "evidentiary_strength": "MODERATE",
  "strength_scope": "Mixed original-PGS checks and OCR navigation; exact checked cues/attribution in cited frozen records. Locator gloss is not a quotation.",
  "observed_visual_details": "Refer separately to frozen STILL observations; not inferred from caption",
  "independent_contribution_ref": "P:0072;L:0029;R:0016",
  "related_claim_ids": [
    "RTTT-BD-CX-CLM0003",
    "RTTT-BD-CX-CLM0004",
    "RTTT-BD-CX-CLM0015"
  ],
  "lineage": "POST_FREEZE ledger extraction from original independent observations; no newly independent corroboration claimed",
  "scene_ids": [
    "RTTT-BD-CX-SC015"
  ],
  "scene_join_note": "Per-selected-cue/frame overlap only; enclosing discontinuous min/max span never joins intervening scenes. Unmatched selected cues remain authoritative unassigned locators.",
  "unassigned_selected_intervals": [],
  "team_review_state": "QUALIFIED"
}
```

```json
{
  "observation_id": "RTTT-BD-CX-OBS0133",
  "source_interval_ms": {
    "start": 3326198,
    "end": 3338836,
    "precision": "EXACT_PGS_BOUNDARIES; discontinuous cue set where listed"
  },
  "display_clock": "[00:55:26.198,00:55:38.836)",
  "cue_or_frame_ref": [
    "PGS899",
    "PGS902"
  ],
  "derivative_refs": [
    {
      "pgs_cue": 899,
      "crop_sha256": "10096cbf05537dc2aeafd4e48fefe56f26d40ba6dd8c2412ef0692aee6d057a6"
    },
    {
      "pgs_cue": 902,
      "crop_sha256": "97934b4c781bb55b82948057b701e5fb4d26644cc023b1d0bfdc5d38cdbce2fd"
    }
  ],
  "sequence_checkpoint_ids": [
    "UM_RTTT_CX_P_OBSERVATIONS_0011"
  ],
  "speaker_or_subjects": "カレンチャン about Vega",
  "observation_kind": "DIALOGUE_OR_CAPTION",
  "inspection_lane": "TEXT; original PGS checks attributed in originals",
  "japanese_locator_gloss_not_quotation": "壊れちゃう",
  "gloss_status": "ANALYST_SHORT_LEXICAL_GLOSS; exact checked quotations belong to cited original PGS records and L anchor table",
  "translation_and_bounded_observation": "カレンチャン notices another night away and fears Vega will break.",
  "epistemic_state": "PRIMARY_SOURCE_OBSERVATION",
  "statement_truth_boundary": "Wording/represented attribution only; underlying belief not certified",
  "evidentiary_strength": "MODERATE",
  "strength_scope": "Mixed original-PGS checks and OCR navigation; exact checked cues/attribution in cited frozen records. Locator gloss is not a quotation.",
  "observed_visual_details": "Refer separately to frozen STILL observations; not inferred from caption",
  "independent_contribution_ref": "P:0074;L:0030–0031",
  "related_claim_ids": [
    "RTTT-BD-CX-CLM0013",
    "RTTT-BD-CX-CLM0015"
  ],
  "lineage": "POST_FREEZE ledger extraction from original independent observations; no newly independent corroboration claimed",
  "scene_ids": [],
  "scene_join_note": "Per-selected-cue/frame overlap only; enclosing discontinuous min/max span never joins intervening scenes. Unmatched selected cues remain authoritative unassigned locators.",
  "unassigned_selected_intervals": [
    {
      "start": 3326198,
      "end": 3329743
    },
    {
      "start": 3335833,
      "end": 3338836
    }
  ],
  "team_review_state": "QUALIFIED"
}
```

```json
{
  "observation_id": "RTTT-BD-CX-OBS0134",
  "source_interval_ms": {
    "start": 3361358,
    "end": 3986399,
    "precision": "EXACT_PGS_BOUNDARIES; discontinuous cue set where listed"
  },
  "display_clock": "[00:56:01.358,01:06:26.399)",
  "cue_or_frame_ref": [
    "PGS909",
    "PGS913",
    "PGS1085",
    "PGS1086"
  ],
  "derivative_refs": [
    {
      "pgs_cue": 909,
      "crop_sha256": "8c899d58b323d6689ee33ec524837d67cd3ad88954f130077d0a7f09e4a01c08"
    },
    {
      "pgs_cue": 913,
      "crop_sha256": "fa4dd8a99f49db8cac56025772ba4a024f78e3d47812a241d9bbf947643d8fbe"
    },
    {
      "pgs_cue": 1085,
      "crop_sha256": "4f50ebaa8fd74542ec6760584d003188be6db9873ba9aa3eec30b8df7176b15f"
    },
    {
      "pgs_cue": 1086,
      "crop_sha256": "a410c076b06a66fb90d6c56b274f57cc9280705ef6c978351d35adaf15a560b5"
    }
  ],
  "sequence_checkpoint_ids": [
    "UM_RTTT_CX_P_OBSERVATIONS_0011",
    "UM_RTTT_CX_P_OBSERVATIONS_0012"
  ],
  "speaker_or_subjects": "Sister-labelled captions / Vega",
  "observation_kind": "DIALOGUE_OR_CAPTION",
  "inspection_lane": "TEXT; original PGS checks attributed in originals",
  "japanese_locator_gloss_not_quotation": "謝らなくていい",
  "gloss_status": "ANALYST_SHORT_LEXICAL_GLOSS; exact checked quotations belong to cited original PGS records and L anchor table",
  "translation_and_bounded_observation": "The sister-labelled content approves happiness and says repeated apology is unnecessary; Vega promises not to err again.",
  "epistemic_state": "PRIMARY_SOURCE_OBSERVATION",
  "statement_truth_boundary": "Wording/represented attribution only; underlying belief not certified",
  "evidentiary_strength": "MODERATE",
  "strength_scope": "Mixed original-PGS checks and OCR navigation; exact checked cues/attribution in cited frozen records. Locator gloss is not a quotation.",
  "observed_visual_details": "Refer separately to frozen STILL observations; not inferred from caption",
  "independent_contribution_ref": "P:0075,0084;L:0031,0037;R:0018",
  "related_claim_ids": [
    "RTTT-BD-CX-CLM0010"
  ],
  "lineage": "POST_FREEZE ledger extraction from original independent observations; no newly independent corroboration claimed",
  "scene_ids": [
    "RTTT-BD-CX-SC020"
  ],
  "scene_join_note": "Per-selected-cue/frame overlap only; enclosing discontinuous min/max span never joins intervening scenes. Unmatched selected cues remain authoritative unassigned locators.",
  "unassigned_selected_intervals": [
    {
      "start": 3361358,
      "end": 3364319
    },
    {
      "start": 3376623,
      "end": 3380836
    }
  ],
  "team_review_state": "QUALIFIED"
}
```

```json
{
  "observation_id": "RTTT-BD-CX-OBS0135",
  "source_interval_ms": {
    "start": 3569775,
    "end": 3572861,
    "precision": "EXACT_PGS_BOUNDARIES; discontinuous cue set where listed"
  },
  "display_clock": "[00:59:29.775,00:59:32.861)",
  "cue_or_frame_ref": [
    "PGS964"
  ],
  "derivative_refs": [
    {
      "pgs_cue": 964,
      "crop_sha256": "846c74f42c73c16aba554e861c79ac59da7e803974db1956458617d20daa371b"
    }
  ],
  "sequence_checkpoint_ids": [
    "UM_RTTT_CX_P_OBSERVATIONS_0011"
  ],
  "speaker_or_subjects": "Top Road → children",
  "observation_kind": "DIALOGUE_OR_CAPTION",
  "inspection_lane": "TEXT; original PGS checks attributed in originals",
  "japanese_locator_gloss_not_quotation": "ぎゅーんの練習",
  "gloss_status": "ANALYST_SHORT_LEXICAL_GLOSS; exact checked quotations belong to cited original PGS records and L anchor table",
  "translation_and_bounded_observation": "Top Road adopts the children’s expression to propose shared running practice.",
  "epistemic_state": "PRIMARY_SOURCE_OBSERVATION",
  "statement_truth_boundary": "Wording/represented attribution only; underlying belief not certified",
  "evidentiary_strength": "MODERATE",
  "strength_scope": "Mixed original-PGS checks and OCR navigation; exact checked cues/attribution in cited frozen records. Locator gloss is not a quotation.",
  "observed_visual_details": "Refer separately to frozen STILL observations; not inferred from caption",
  "independent_contribution_ref": "P:0078;L:0033;R:0019",
  "related_claim_ids": [
    "RTTT-BD-CX-CLM0003",
    "RTTT-BD-CX-CLM0015"
  ],
  "lineage": "POST_FREEZE ledger extraction from original independent observations; no newly independent corroboration claimed",
  "scene_ids": [
    "RTTT-BD-CX-SC017"
  ],
  "scene_join_note": "Per-selected-cue/frame overlap only; enclosing discontinuous min/max span never joins intervening scenes. Unmatched selected cues remain authoritative unassigned locators.",
  "unassigned_selected_intervals": [],
  "team_review_state": "QUALIFIED"
}
```

```json
{
  "observation_id": "RTTT-BD-CX-OBS0136",
  "source_interval_ms": {
    "start": 3679509,
    "end": 3738568,
    "precision": "EXACT_PGS_BOUNDARIES; discontinuous cue set where listed"
  },
  "display_clock": "[01:01:19.509,01:02:18.568)",
  "cue_or_frame_ref": [
    "PGS989",
    "PGS992",
    "PGS993",
    "PGS1006"
  ],
  "derivative_refs": [
    {
      "pgs_cue": 989,
      "crop_sha256": "84c590b0fa75df2442afbcb6df9759aa75863a94acab6b80bf7069ca2afdcd0c"
    },
    {
      "pgs_cue": 992,
      "crop_sha256": "0a1a54c2043036f5b6f286522e70db1f320557d00071d60dd1a67ff4fb7eb223"
    },
    {
      "pgs_cue": 993,
      "crop_sha256": "7e0ea00e18acb2f82393d57e3027e955369eeecc7a6d54ae7af051de4949fb5b"
    },
    {
      "pgs_cue": 1006,
      "crop_sha256": "eee38ed226bd42c6de86de07429331d4a835b90c4a979929f51e66bb9e147d4d"
    }
  ],
  "sequence_checkpoint_ids": [
    "UM_RTTT_CX_P_OBSERVATIONS_0012"
  ],
  "speaker_or_subjects": "Okita / Top Road",
  "observation_kind": "DIALOGUE_OR_CAPTION",
  "inspection_lane": "TEXT; original PGS checks attributed in originals",
  "japanese_locator_gloss_not_quotation": "応援してもらう資格",
  "gloss_status": "ANALYST_SHORT_LEXICAL_GLOSS; exact checked quotations belong to cited original PGS records and L anchor table",
  "translation_and_bounded_observation": "Okita permits worry; Top Road fears betraying expectations and denies weak herself qualification to receive support.",
  "epistemic_state": "PRIMARY_SOURCE_OBSERVATION",
  "statement_truth_boundary": "Wording/represented attribution only; underlying belief not certified",
  "evidentiary_strength": "MODERATE",
  "strength_scope": "Mixed original-PGS checks and OCR navigation; exact checked cues/attribution in cited frozen records. Locator gloss is not a quotation.",
  "observed_visual_details": "Refer separately to frozen STILL observations; not inferred from caption",
  "independent_contribution_ref": "P:0079–0080;L:0034–0035;R:0020",
  "related_claim_ids": [
    "RTTT-BD-CX-CLM0001",
    "RTTT-BD-CX-CLM0004",
    "RTTT-BD-CX-CLM0005"
  ],
  "lineage": "POST_FREEZE ledger extraction from original independent observations; no newly independent corroboration claimed",
  "scene_ids": [
    "RTTT-BD-CX-SC018"
  ],
  "scene_join_note": "Per-selected-cue/frame overlap only; enclosing discontinuous min/max span never joins intervening scenes. Unmatched selected cues remain authoritative unassigned locators.",
  "unassigned_selected_intervals": [],
  "team_review_state": "QUALIFIED"
}
```

```json
{
  "observation_id": "RTTT-BD-CX-OBS0137",
  "source_interval_ms": {
    "start": 3769307,
    "end": 3791621,
    "precision": "EXACT_PGS_BOUNDARIES; discontinuous cue set where listed"
  },
  "display_clock": "[01:02:49.307,01:03:11.621)",
  "cue_or_frame_ref": [
    "PGS1015",
    "PGS1020",
    "PGS1021",
    "PGS1022"
  ],
  "derivative_refs": [
    {
      "pgs_cue": 1015,
      "crop_sha256": "d3d8bf42bffcdbbacb047b6b83ab125ddb310bd29bc2ca0fd56cf5a7617daa6e"
    },
    {
      "pgs_cue": 1020,
      "crop_sha256": "dc0e0636ee7f2cdcd88064fcf59d2c00277ecbce63bb6cf1dbd01d6147b84711"
    },
    {
      "pgs_cue": 1021,
      "crop_sha256": "0d03e7e9e32464586224a2d2c6d55d1dc4b7eded6632799fa3ebedd34a31c46c"
    },
    {
      "pgs_cue": 1022,
      "crop_sha256": "fb46bbb2ec231017529655ca593689f489ea9004a3455b8a234b966d7c4b1c8f"
    }
  ],
  "sequence_checkpoint_ids": [
    "UM_RTTT_CX_P_OBSERVATIONS_0012"
  ],
  "speaker_or_subjects": "Okita → Top Road",
  "observation_kind": "DIALOGUE_OR_CAPTION",
  "inspection_lane": "TEXT; original PGS checks attributed in originals",
  "japanese_locator_gloss_not_quotation": "戦い続けるから",
  "gloss_status": "ANALYST_SHORT_LEXICAL_GLOSS; exact checked quotations belong to cited original PGS records and L anchor table",
  "translation_and_bounded_observation": "Okita promises support through losing and explains it through her identity and continuing fight.",
  "epistemic_state": "PRIMARY_SOURCE_OBSERVATION",
  "statement_truth_boundary": "Wording/represented attribution only; underlying belief not certified",
  "evidentiary_strength": "MODERATE",
  "strength_scope": "Mixed original-PGS checks and OCR navigation; exact checked cues/attribution in cited frozen records. Locator gloss is not a quotation.",
  "observed_visual_details": "Refer separately to frozen STILL observations; not inferred from caption",
  "independent_contribution_ref": "P:0081;L:0035",
  "related_claim_ids": [
    "RTTT-BD-CX-CLM0005"
  ],
  "lineage": "POST_FREEZE ledger extraction from original independent observations; no newly independent corroboration claimed",
  "scene_ids": [
    "RTTT-BD-CX-SC018"
  ],
  "scene_join_note": "Per-selected-cue/frame overlap only; enclosing discontinuous min/max span never joins intervening scenes. Unmatched selected cues remain authoritative unassigned locators.",
  "unassigned_selected_intervals": [],
  "team_review_state": "QUALIFIED"
}
```

```json
{
  "observation_id": "RTTT-BD-CX-OBS0138",
  "source_interval_ms": {
    "start": 3918706,
    "end": 3934597,
    "precision": "EXACT_PGS_BOUNDARIES; discontinuous cue set where listed"
  },
  "display_clock": "[01:05:18.706,01:05:34.597)",
  "cue_or_frame_ref": [
    "PGS1066",
    "PGS1067",
    "PGS1071"
  ],
  "derivative_refs": [
    {
      "pgs_cue": 1066,
      "crop_sha256": "52fbd886bae6e5450946ccb2cdee0781b66634be282b4f59af2f147cada0b652"
    },
    {
      "pgs_cue": 1067,
      "crop_sha256": "2c8c8f70b029395cafd2e62f28b5bde0d10036c95f0e746e2921e4b156573a17"
    },
    {
      "pgs_cue": 1071,
      "crop_sha256": "c640229b6b3aec505b716fbcc19ee041954190467cfdcb21bc95fc484b47d392"
    }
  ],
  "sequence_checkpoint_ids": [
    "UM_RTTT_CX_P_OBSERVATIONS_0012"
  ],
  "speaker_or_subjects": "Community / Top Road",
  "observation_kind": "DIALOGUE_OR_CAPTION",
  "inspection_lane": "TEXT; original PGS checks attributed in originals",
  "japanese_locator_gloss_not_quotation": "ただトプロが好き",
  "gloss_status": "ANALYST_SHORT_LEXICAL_GLOSS; exact checked quotations belong to cited original PGS records and L anchor table",
  "translation_and_bounded_observation": "A supporter says thanks are unnecessary and they simply like Top Road; Top Road says she need not have feared.",
  "epistemic_state": "PRIMARY_SOURCE_OBSERVATION",
  "statement_truth_boundary": "Wording/represented attribution only; underlying belief not certified",
  "evidentiary_strength": "MODERATE",
  "strength_scope": "Mixed original-PGS checks and OCR navigation; exact checked cues/attribution in cited frozen records. Locator gloss is not a quotation.",
  "observed_visual_details": "Refer separately to frozen STILL observations; not inferred from caption",
  "independent_contribution_ref": "P:0082;L:0036;R:0020",
  "related_claim_ids": [
    "RTTT-BD-CX-CLM0004",
    "RTTT-BD-CX-CLM0006",
    "RTTT-BD-CX-CLM0015"
  ],
  "lineage": "POST_FREEZE ledger extraction from original independent observations; no newly independent corroboration claimed",
  "scene_ids": [
    "RTTT-BD-CX-SC019"
  ],
  "scene_join_note": "Per-selected-cue/frame overlap only; enclosing discontinuous min/max span never joins intervening scenes. Unmatched selected cues remain authoritative unassigned locators.",
  "unassigned_selected_intervals": [],
  "team_review_state": "QUALIFIED"
}
```

```json
{
  "observation_id": "RTTT-BD-CX-OBS0139",
  "source_interval_ms": {
    "start": 3990361,
    "end": 4030068,
    "precision": "EXACT_PGS_BOUNDARIES; discontinuous cue set where listed"
  },
  "display_clock": "[01:06:30.361,01:07:10.068)",
  "cue_or_frame_ref": [
    "PGS1089",
    "PGS1091",
    "PGS1093",
    "PGS1096",
    "PGS1097"
  ],
  "derivative_refs": [
    {
      "pgs_cue": 1089,
      "crop_sha256": "2e0f8fb7017d404da17624f0b1a778b478cafceeeaaea91a6223eb618da36f78"
    },
    {
      "pgs_cue": 1091,
      "crop_sha256": "247ecd3b4f7e0c6c6b731e4195fdc6956e7e76ea6752b6afe96b37ee4754b3d4"
    },
    {
      "pgs_cue": 1093,
      "crop_sha256": "2e291b826f5936969c052e2d45ad4d119dc50230429fa1ed94d4bc32a2874ed9"
    },
    {
      "pgs_cue": 1096,
      "crop_sha256": "60c6505ac3f5e2688effbf68ad9a250f218429c3f13630a8cc2d28fdbe3ca8af"
    },
    {
      "pgs_cue": 1097,
      "crop_sha256": "9b1172605548dabb9a65feb122b0512c471b3c5c8c7d2de9eed3c92fa9b50d47"
    }
  ],
  "sequence_checkpoint_ids": [
    "UM_RTTT_CX_P_OBSERVATIONS_0012",
    "UM_RTTT_CX_P_OBSERVATIONS_0013"
  ],
  "speaker_or_subjects": "Sister-labelled / Vega",
  "observation_kind": "DIALOGUE_OR_CAPTION",
  "inspection_lane": "TEXT; original PGS checks attributed in originals",
  "japanese_locator_gloss_not_quotation": "ちゃんと罰が",
  "gloss_status": "ANALYST_SHORT_LEXICAL_GLOSS; exact checked quotations belong to cited original PGS records and L anchor table",
  "translation_and_bounded_observation": "An unfinished leg deadline prompts Vega’s question about breaking, report of negative examination and interpretation as punishment.",
  "epistemic_state": "PRIMARY_SOURCE_OBSERVATION",
  "statement_truth_boundary": "Wording/represented attribution only; underlying belief not certified",
  "evidentiary_strength": "MODERATE",
  "strength_scope": "Mixed original-PGS checks and OCR navigation; exact checked cues/attribution in cited frozen records. Locator gloss is not a quotation.",
  "observed_visual_details": "Refer separately to frozen STILL observations; not inferred from caption",
  "independent_contribution_ref": "P:0084–0085;L:0037;R:0021;V:0052",
  "related_claim_ids": [
    "RTTT-BD-CX-CLM0008",
    "RTTT-BD-CX-CLM0010",
    "RTTT-BD-CX-CLM0011"
  ],
  "lineage": "POST_FREEZE ledger extraction from original independent observations; no newly independent corroboration claimed",
  "scene_ids": [
    "RTTT-BD-CX-SC020"
  ],
  "scene_join_note": "Per-selected-cue/frame overlap only; enclosing discontinuous min/max span never joins intervening scenes. Unmatched selected cues remain authoritative unassigned locators.",
  "unassigned_selected_intervals": [],
  "team_review_state": "QUALIFIED"
}
```

```json
{
  "observation_id": "RTTT-BD-CX-OBS0140",
  "source_interval_ms": {
    "start": 4098636,
    "end": 4229809,
    "precision": "EXACT_PGS_BOUNDARIES; discontinuous cue set where listed"
  },
  "display_clock": "[01:08:18.636,01:10:29.809)",
  "cue_or_frame_ref": [
    "PGS1119",
    "PGS1127",
    "PGS1134",
    "PGS1156"
  ],
  "derivative_refs": [
    {
      "pgs_cue": 1119,
      "crop_sha256": "7d5b11999ed9d504fa13d2715248d47efdf40bd2ecea3c82e8f33931e1f6531d"
    },
    {
      "pgs_cue": 1127,
      "crop_sha256": "697089812d11f152270fcddc25edd019f61f0039724bfdf5bc280b617abcb906"
    },
    {
      "pgs_cue": 1134,
      "crop_sha256": "4ea10d4cc2b99dd5b47da6ed2d42d6fb8cfdec032bc95f0d7bb6b2d8c0fbd87d"
    },
    {
      "pgs_cue": 1156,
      "crop_sha256": "a9c360d01b6b65a20d1c6438c8edb448bdc81d0b40e1a6c00d0b1d02659af040"
    }
  ],
  "sequence_checkpoint_ids": [
    "UM_RTTT_CX_P_OBSERVATIONS_0013"
  ],
  "speaker_or_subjects": "GII commentary / Top Road / interviewer",
  "observation_kind": "DIALOGUE_OR_CAPTION",
  "inspection_lane": "TEXT; original PGS checks attributed in originals",
  "japanese_locator_gloss_not_quotation": "また勝負がしたい",
  "gloss_status": "ANALYST_SHORT_LEXICAL_GLOSS; exact checked quotations belong to cited original PGS records and L anchor table",
  "translation_and_bounded_observation": "Vega wins again; Top Road plans to discuss causes and seeks another contest; later text identifies the intervening race as GII.",
  "epistemic_state": "PRIMARY_SOURCE_OBSERVATION",
  "statement_truth_boundary": "Wording/represented attribution only; underlying belief not certified",
  "evidentiary_strength": "MODERATE",
  "strength_scope": "Mixed original-PGS checks and OCR navigation; exact checked cues/attribution in cited frozen records. Locator gloss is not a quotation.",
  "observed_visual_details": "Refer separately to frozen STILL observations; not inferred from caption",
  "independent_contribution_ref": "P:0086;L:0038;R:0022;V:0053–0055",
  "related_claim_ids": [
    "RTTT-BD-CX-CLM0006",
    "RTTT-BD-CX-CLM0018"
  ],
  "lineage": "POST_FREEZE ledger extraction from original independent observations; no newly independent corroboration claimed",
  "scene_ids": [
    "RTTT-BD-CX-SC021",
    "RTTT-BD-CX-SC022"
  ],
  "scene_join_note": "Per-selected-cue/frame overlap only; enclosing discontinuous min/max span never joins intervening scenes. Unmatched selected cues remain authoritative unassigned locators.",
  "unassigned_selected_intervals": [],
  "team_review_state": "QUALIFIED"
}
```

```json
{
  "observation_id": "RTTT-BD-CX-OBS0141",
  "source_interval_ms": {
    "start": 4306093,
    "end": 4334413,
    "precision": "EXACT_PGS_BOUNDARIES; discontinuous cue set where listed"
  },
  "display_clock": "[01:11:46.093,01:12:14.413)",
  "cue_or_frame_ref": [
    "PGS1176",
    "PGS1177",
    "PGS1178",
    "PGS1179",
    "PGS1180"
  ],
  "derivative_refs": [
    {
      "pgs_cue": 1176,
      "crop_sha256": "e3d6ec4e238fb70676d499afd43178bbe7552540d9c8c81f1f05a4e0965e16a4"
    },
    {
      "pgs_cue": 1177,
      "crop_sha256": "047c8f589c96dff75457c0b60d3c10cc9728b58a36b96363629c67e1ac3699ac"
    },
    {
      "pgs_cue": 1178,
      "crop_sha256": "571d733885eaab953b097f901751fb42d324677ea1a70e654f1421eb506ef766"
    },
    {
      "pgs_cue": 1179,
      "crop_sha256": "2af5febfc183e771b70e9faaccd216f0acddde5207adfc51a3c932b9b8f98dde"
    },
    {
      "pgs_cue": 1180,
      "crop_sha256": "2c2d3dfd08b151795ebbe72af921856c78e65b8bdbd35d8250b814fa87950f08"
    }
  ],
  "sequence_checkpoint_ids": [
    "UM_RTTT_CX_P_OBSERVATIONS_0013"
  ],
  "speaker_or_subjects": "Okita / Top Road",
  "observation_kind": "DIALOGUE_OR_CAPTION",
  "inspection_lane": "TEXT; original PGS checks attributed in originals",
  "japanese_locator_gloss_not_quotation": "ロングスパート",
  "gloss_status": "ANALYST_SHORT_LEXICAL_GLOSS; exact checked quotations belong to cited original PGS records and L anchor table",
  "translation_and_bounded_observation": "Okita proposes taking the pace and sustained strength rather than another late-speed contest; Top Road understands its rival-limiting aim.",
  "epistemic_state": "PRIMARY_SOURCE_OBSERVATION",
  "statement_truth_boundary": "Wording/represented attribution only; underlying belief not certified",
  "evidentiary_strength": "MODERATE",
  "strength_scope": "Mixed original-PGS checks and OCR navigation; exact checked cues/attribution in cited frozen records. Locator gloss is not a quotation.",
  "observed_visual_details": "Refer separately to frozen STILL observations; not inferred from caption",
  "independent_contribution_ref": "P:0089;L:0040;R:0023",
  "related_claim_ids": [
    "RTTT-BD-CX-CLM0007",
    "RTTT-BD-CX-CLM0018"
  ],
  "lineage": "POST_FREEZE ledger extraction from original independent observations; no newly independent corroboration claimed",
  "scene_ids": [
    "RTTT-BD-CX-SC023"
  ],
  "scene_join_note": "Per-selected-cue/frame overlap only; enclosing discontinuous min/max span never joins intervening scenes. Unmatched selected cues remain authoritative unassigned locators.",
  "unassigned_selected_intervals": [],
  "team_review_state": "QUALIFIED"
}
```

```json
{
  "observation_id": "RTTT-BD-CX-OBS0142",
  "source_interval_ms": {
    "start": 4446108,
    "end": 4471050,
    "precision": "EXACT_PGS_BOUNDARIES; discontinuous cue set where listed"
  },
  "display_clock": "[01:14:06.108,01:14:31.050)",
  "cue_or_frame_ref": [
    "PGS1211",
    "PGS1214",
    "PGS1218"
  ],
  "derivative_refs": [
    {
      "pgs_cue": 1211,
      "crop_sha256": "900656c25e0f32327fa2bf3079eb6aa4322e292bd5c87ef74b721f708e84ee96"
    },
    {
      "pgs_cue": 1214,
      "crop_sha256": "48e623c73848928c181d60d1c55e22f3fc5439fe735dc6422abffca381eaee72"
    },
    {
      "pgs_cue": 1218,
      "crop_sha256": "a48ee8d9ae8128aeff02f6a2bc92ad9f97586c249ef22be52d6e459ca5db23cd"
    }
  ],
  "sequence_checkpoint_ids": [
    "UM_RTTT_CX_P_OBSERVATIONS_0013",
    "UM_RTTT_CX_P_OBSERVATIONS_0014"
  ],
  "speaker_or_subjects": "Opera O → Top Road",
  "observation_kind": "DIALOGUE_OR_CAPTION",
  "inspection_lane": "TEXT; original PGS checks attributed in originals",
  "japanese_locator_gloss_not_quotation": "覇王への道",
  "gloss_status": "ANALYST_SHORT_LEXICAL_GLOSS; exact checked quotations belong to cited original PGS records and L anchor table",
  "translation_and_bounded_observation": "Opera O denies doubt and describes an extending road, asking whether Top Road sees her own.",
  "epistemic_state": "PRIMARY_SOURCE_OBSERVATION",
  "statement_truth_boundary": "Wording/represented attribution only; underlying belief not certified",
  "evidentiary_strength": "MODERATE",
  "strength_scope": "Mixed original-PGS checks and OCR navigation; exact checked cues/attribution in cited frozen records. Locator gloss is not a quotation.",
  "observed_visual_details": "Refer separately to frozen STILL observations; not inferred from caption",
  "independent_contribution_ref": "P:0090–0091;L:0039;R:0024",
  "related_claim_ids": [
    "RTTT-BD-CX-CLM0007",
    "RTTT-BD-CX-CLM0012"
  ],
  "lineage": "POST_FREEZE ledger extraction from original independent observations; no newly independent corroboration claimed",
  "scene_ids": [
    "RTTT-BD-CX-SC024"
  ],
  "scene_join_note": "Per-selected-cue/frame overlap only; enclosing discontinuous min/max span never joins intervening scenes. Unmatched selected cues remain authoritative unassigned locators.",
  "unassigned_selected_intervals": [],
  "team_review_state": "QUALIFIED"
}
```

```json
{
  "observation_id": "RTTT-BD-CX-OBS0143",
  "source_interval_ms": {
    "start": 4586290,
    "end": 4628124,
    "precision": "EXACT_PGS_BOUNDARIES; discontinuous cue set where listed"
  },
  "display_clock": "[01:16:26.290,01:17:08.124)",
  "cue_or_frame_ref": [
    "PGS1252",
    "PGS1255",
    "PGS1260",
    "PGS1261",
    "PGS1263"
  ],
  "derivative_refs": [
    {
      "pgs_cue": 1252,
      "crop_sha256": "09d238bd74f991f3bdbc4ee9450e496531a5b6085c6e1baa0e06932561cbfbcb"
    },
    {
      "pgs_cue": 1255,
      "crop_sha256": "de4de96fae4852129fdeb2599e101e184db7e67d23630f927d4e437f06feb9f9"
    },
    {
      "pgs_cue": 1260,
      "crop_sha256": "40eb6bf39316a5e85caa69278ee4631cb38084fc3ed78f965aaef2dd9f8c847b"
    },
    {
      "pgs_cue": 1261,
      "crop_sha256": "ac8158572185bcfc743be90875ea299f3400013421eed429dc7f5598115ec206"
    },
    {
      "pgs_cue": 1263,
      "crop_sha256": "2657b9233658034f480ac83d01633df12d67c966b4f80685f100cd43e0750d94"
    }
  ],
  "sequence_checkpoint_ids": [
    "UM_RTTT_CX_P_OBSERVATIONS_0014"
  ],
  "speaker_or_subjects": "Top Road ↔ Vega",
  "observation_kind": "DIALOGUE_OR_CAPTION",
  "inspection_lane": "TEXT; original PGS checks attributed in originals",
  "japanese_locator_gloss_not_quotation": "星が見えなく",
  "gloss_status": "ANALYST_SHORT_LEXICAL_GLOSS; exact checked quotations belong to cited original PGS records and L anchor table",
  "translation_and_bounded_observation": "Top Road declares her rival/goal; Vega calls her too dazzling, obscuring stars, and asks for no further involvement.",
  "epistemic_state": "PRIMARY_SOURCE_OBSERVATION",
  "statement_truth_boundary": "Wording/represented attribution only; underlying belief not certified",
  "evidentiary_strength": "MODERATE",
  "strength_scope": "Mixed original-PGS checks and OCR navigation; exact checked cues/attribution in cited frozen records. Locator gloss is not a quotation.",
  "observed_visual_details": "Refer separately to frozen STILL observations; not inferred from caption",
  "independent_contribution_ref": "P:0093–0094;L:0041;R:0025",
  "related_claim_ids": [
    "RTTT-BD-CX-CLM0013",
    "RTTT-BD-CX-CLM0014",
    "RTTT-BD-CX-CLM0017"
  ],
  "lineage": "POST_FREEZE ledger extraction from original independent observations; no newly independent corroboration claimed",
  "scene_ids": [
    "RTTT-BD-CX-SC025"
  ],
  "scene_join_note": "Per-selected-cue/frame overlap only; enclosing discontinuous min/max span never joins intervening scenes. Unmatched selected cues remain authoritative unassigned locators.",
  "unassigned_selected_intervals": [],
  "team_review_state": "QUALIFIED"
}
```

```json
{
  "observation_id": "RTTT-BD-CX-OBS0144",
  "source_interval_ms": {
    "start": 4639718,
    "end": 4706619,
    "precision": "EXACT_PGS_BOUNDARIES; discontinuous cue set where listed"
  },
  "display_clock": "[01:17:19.718,01:18:26.619)",
  "cue_or_frame_ref": [
    "PGS1267",
    "PGS1269",
    "PGS1277",
    "PGS1281",
    "PGS1282",
    "PGS1283"
  ],
  "derivative_refs": [
    {
      "pgs_cue": 1267,
      "crop_sha256": "9a82b4df2282ba7c93c05fdb94b4e62cf29913ba7f4add3aeae3bfc534ae1647"
    },
    {
      "pgs_cue": 1269,
      "crop_sha256": "a902a73c85707eec19c1669fc6e1c699967dd71c0ab98700e841bc42fc13c0d6"
    },
    {
      "pgs_cue": 1277,
      "crop_sha256": "bc5c2aeb0758626edc5318cab495bba22d64a2f66ed891b8b460c7c2720017af"
    },
    {
      "pgs_cue": 1281,
      "crop_sha256": "472953c01ed6806b7c7b52d9f461f7657d46c3bf0e0fc65cf136b7f90ca9ff0b"
    },
    {
      "pgs_cue": 1282,
      "crop_sha256": "fcfe4434b88fd57a7b66c1bde6fe2f382fda2c450d5ca676c572020076c332d1"
    },
    {
      "pgs_cue": 1283,
      "crop_sha256": "7954c2a7af98903da6aa3c3c9ab3456ca274eb989e026b8d1c393cc0b6c93c5d"
    }
  ],
  "sequence_checkpoint_ids": [
    "UM_RTTT_CX_P_OBSERVATIONS_0014"
  ],
  "speaker_or_subjects": "Top Road ↔ Vega",
  "observation_kind": "DIALOGUE_OR_CAPTION",
  "inspection_lane": "TEXT; original PGS checks attributed in originals",
  "japanese_locator_gloss_not_quotation": "一番のライバル",
  "gloss_status": "ANALYST_SHORT_LEXICAL_GLOSS; exact checked quotations belong to cited original PGS records and L anchor table",
  "translation_and_bounded_observation": "Top Road enjoys racing Vega and seeks foremost rivalry; Vega refuses its necessity and Top Road persists.",
  "epistemic_state": "PRIMARY_SOURCE_OBSERVATION",
  "statement_truth_boundary": "Wording/represented attribution only; underlying belief not certified",
  "evidentiary_strength": "MODERATE",
  "strength_scope": "Mixed original-PGS checks and OCR navigation; exact checked cues/attribution in cited frozen records. Locator gloss is not a quotation.",
  "observed_visual_details": "Refer separately to frozen STILL observations; not inferred from caption",
  "independent_contribution_ref": "P:0093–0094;L:0042;R:0025",
  "related_claim_ids": [
    "RTTT-BD-CX-CLM0013",
    "RTTT-BD-CX-CLM0014"
  ],
  "lineage": "POST_FREEZE ledger extraction from original independent observations; no newly independent corroboration claimed",
  "scene_ids": [
    "RTTT-BD-CX-SC025"
  ],
  "scene_join_note": "Per-selected-cue/frame overlap only; enclosing discontinuous min/max span never joins intervening scenes. Unmatched selected cues remain authoritative unassigned locators.",
  "unassigned_selected_intervals": [],
  "team_review_state": "QUALIFIED"
}
```

```json
{
  "observation_id": "RTTT-BD-CX-OBS0145",
  "source_interval_ms": {
    "start": 4757211,
    "end": 4803507,
    "precision": "EXACT_PGS_BOUNDARIES; discontinuous cue set where listed"
  },
  "display_clock": "[01:19:17.211,01:20:03.507)",
  "cue_or_frame_ref": [
    "PGS1291",
    "PGS1301",
    "PGS1305"
  ],
  "derivative_refs": [
    {
      "pgs_cue": 1291,
      "crop_sha256": "db9b705e7ba59a259506e0f628dce6959264dbe9ca95118e2f664c94ad99dd63"
    },
    {
      "pgs_cue": 1301,
      "crop_sha256": "fd08064b282f8609e04023fd9035ec8a6e39995bc513e773c719ccb8ab246099"
    },
    {
      "pgs_cue": 1305,
      "crop_sha256": "ef98395fc417256d27d60623bd6f926477988ad84f3447806f6d2fadc981283b"
    }
  ],
  "sequence_checkpoint_ids": [
    "UM_RTTT_CX_P_OBSERVATIONS_0014"
  ],
  "speaker_or_subjects": "Okita / Top Road",
  "observation_kind": "DIALOGUE_OR_CAPTION",
  "inspection_lane": "TEXT; original PGS checks attributed in originals",
  "japanese_locator_gloss_not_quotation": "私自身が信じて",
  "gloss_status": "ANALYST_SHORT_LEXICAL_GLOSS; exact checked quotations belong to cited original PGS records and L anchor table",
  "translation_and_bounded_observation": "Okita locates final agency in the runner; Top Road asks to trust her own recognizable running.",
  "epistemic_state": "PRIMARY_SOURCE_OBSERVATION",
  "statement_truth_boundary": "Wording/represented attribution only; underlying belief not certified",
  "evidentiary_strength": "MODERATE",
  "strength_scope": "Mixed original-PGS checks and OCR navigation; exact checked cues/attribution in cited frozen records. Locator gloss is not a quotation.",
  "observed_visual_details": "Refer separately to frozen STILL observations; not inferred from caption",
  "independent_contribution_ref": "P:0095;L:0043–0044;R:0023",
  "related_claim_ids": [
    "RTTT-BD-CX-CLM0007"
  ],
  "lineage": "POST_FREEZE ledger extraction from original independent observations; no newly independent corroboration claimed",
  "scene_ids": [
    "RTTT-BD-CX-SC026"
  ],
  "scene_join_note": "Per-selected-cue/frame overlap only; enclosing discontinuous min/max span never joins intervening scenes. Unmatched selected cues remain authoritative unassigned locators.",
  "unassigned_selected_intervals": [],
  "team_review_state": "QUALIFIED"
}
```

```json
{
  "observation_id": "RTTT-BD-CX-OBS0146",
  "source_interval_ms": {
    "start": 4851680,
    "end": 4856685,
    "precision": "EXACT_PGS_BOUNDARIES; discontinuous cue set where listed"
  },
  "display_clock": "[01:20:51.680,01:20:56.685)",
  "cue_or_frame_ref": [
    "PGS1320",
    "PGS1321"
  ],
  "derivative_refs": [
    {
      "pgs_cue": 1320,
      "crop_sha256": "35cf4126683a3170a3d9f6a12fe110ff34444617d41c61d797f165212d6c17e3"
    },
    {
      "pgs_cue": 1321,
      "crop_sha256": "582ab4e23063ba4049a39224730bbdddbf3dbc20b1bc42d2777659a5b8bc05f7"
    }
  ],
  "sequence_checkpoint_ids": [
    "UM_RTTT_CX_P_OBSERVATIONS_0015"
  ],
  "speaker_or_subjects": "Opera O → Top Road",
  "observation_kind": "DIALOGUE_OR_CAPTION",
  "inspection_lane": "TEXT; original PGS checks attributed in originals",
  "japanese_locator_gloss_not_quotation": "いつもの走り",
  "gloss_status": "ANALYST_SHORT_LEXICAL_GLOSS; exact checked quotations belong to cited original PGS records and L anchor table",
  "translation_and_bounded_observation": "Opera O does not want tension to explain failure to run normally.",
  "epistemic_state": "PRIMARY_SOURCE_OBSERVATION",
  "statement_truth_boundary": "Wording/represented attribution only; underlying belief not certified",
  "evidentiary_strength": "MODERATE",
  "strength_scope": "Mixed original-PGS checks and OCR navigation; exact checked cues/attribution in cited frozen records. Locator gloss is not a quotation.",
  "observed_visual_details": "Refer separately to frozen STILL observations; not inferred from caption",
  "independent_contribution_ref": "P:0097;L:0045",
  "related_claim_ids": [
    "RTTT-BD-CX-CLM0012",
    "RTTT-BD-CX-CLM0013"
  ],
  "lineage": "POST_FREEZE ledger extraction from original independent observations; no newly independent corroboration claimed",
  "scene_ids": [
    "RTTT-BD-CX-SC026"
  ],
  "scene_join_note": "Per-selected-cue/frame overlap only; enclosing discontinuous min/max span never joins intervening scenes. Unmatched selected cues remain authoritative unassigned locators.",
  "unassigned_selected_intervals": [],
  "team_review_state": "QUALIFIED"
}
```

```json
{
  "observation_id": "RTTT-BD-CX-OBS0147",
  "source_interval_ms": {
    "start": 4946024,
    "end": 5165994,
    "precision": "EXACT_PGS_BOUNDARIES; discontinuous cue set where listed"
  },
  "display_clock": "[01:22:26.024,01:26:05.994)",
  "cue_or_frame_ref": [
    "PGS1342",
    "PGS1350",
    "PGS1363",
    "PGS1392",
    "PGS1397",
    "PGS1410",
    "PGS1413"
  ],
  "derivative_refs": [
    {
      "pgs_cue": 1342,
      "crop_sha256": "d3eb4346ea6b90d625a9e4eeee06b7cac4fc1fb9c8fdaeb1f200c6a5edf98413"
    },
    {
      "pgs_cue": 1350,
      "crop_sha256": "abd67e012fdaecdffdea40b7b2aa44a71a9b20c6582b336d0c13b65197db8917"
    },
    {
      "pgs_cue": 1363,
      "crop_sha256": "045963a79474af5955ff1c16b2a951a81bf39db3c377edf163ffb2e7cc87e965"
    },
    {
      "pgs_cue": 1392,
      "crop_sha256": "587adecd0a6483a2e4170c25eafbe7c94009b6798aebb9c1ea6c6370a7e0a650"
    },
    {
      "pgs_cue": 1397,
      "crop_sha256": "cfd3481a367b009841895acd42374c8a532dff563c660a27e0ce8b1c3cc53360"
    },
    {
      "pgs_cue": 1410,
      "crop_sha256": "743abc2ab0eae4f7d1e8762d96ed50171e78c4a5e4862bb3bd13d8807c7380c8"
    },
    {
      "pgs_cue": 1413,
      "crop_sha256": "95eda3070b35cf491da311a4428d616012185d29aeb3022c98a4a19b71809abe"
    }
  ],
  "sequence_checkpoint_ids": [
    "UM_RTTT_CX_P_OBSERVATIONS_0015"
  ],
  "speaker_or_subjects": "Kikuka commentators / spectator / Top Road",
  "observation_kind": "DIALOGUE_OR_CAPTION",
  "inspection_lane": "TEXT; original PGS checks attributed in originals",
  "japanese_locator_gloss_not_quotation": "身動きが取れない",
  "gloss_status": "ANALYST_SHORT_LEXICAL_GLOSS; exact checked quotations belong to cited original PGS records and L anchor table",
  "translation_and_bounded_observation": "Captions distinguish middle-group Vega, inside third Top Road, spectator expectation, blocked Opera O and later Top Road lead.",
  "epistemic_state": "PRIMARY_SOURCE_OBSERVATION",
  "statement_truth_boundary": "Wording/represented attribution only; underlying belief not certified",
  "evidentiary_strength": "MODERATE",
  "strength_scope": "Mixed original-PGS checks and OCR navigation; exact checked cues/attribution in cited frozen records. Locator gloss is not a quotation.",
  "observed_visual_details": "Refer separately to frozen STILL observations; not inferred from caption",
  "independent_contribution_ref": "P:0098–0100;V:0066–0071",
  "related_claim_ids": [
    "RTTT-BD-CX-CLM0007",
    "RTTT-BD-CX-CLM0018"
  ],
  "lineage": "POST_FREEZE ledger extraction from original independent observations; no newly independent corroboration claimed",
  "scene_ids": [
    "RTTT-BD-CX-SC027"
  ],
  "scene_join_note": "Per-selected-cue/frame overlap only; enclosing discontinuous min/max span never joins intervening scenes. Unmatched selected cues remain authoritative unassigned locators.",
  "unassigned_selected_intervals": [],
  "team_review_state": "QUALIFIED"
}
```

```json
{
  "observation_id": "RTTT-BD-CX-OBS0148",
  "source_interval_ms": {
    "start": 5185597,
    "end": 5236648,
    "precision": "EXACT_PGS_BOUNDARIES; discontinuous cue set where listed"
  },
  "display_clock": "[01:26:25.597,01:27:16.648)",
  "cue_or_frame_ref": [
    "PGS1420",
    "PGS1421",
    "PGS1429",
    "PGS1430",
    "PGS1431"
  ],
  "derivative_refs": [
    {
      "pgs_cue": 1420,
      "crop_sha256": "82f66b3baf31c010afb496fd1358042e25dd8624ac3c7cae12b8a075320ae389"
    },
    {
      "pgs_cue": 1421,
      "crop_sha256": "70a9a94eaf628ceef7564357fd0d0f86d21ff686e136b019d6a5458d68b14638"
    },
    {
      "pgs_cue": 1429,
      "crop_sha256": "58cfca36a9fdc97f1d51e16c3220b3a26a937da879fbd7a7463ee467d04206c7"
    },
    {
      "pgs_cue": 1430,
      "crop_sha256": "2169060147fb8017a3cf54c3c167a04c1bdfd4428daf2d69f197cad6825b5c29"
    },
    {
      "pgs_cue": 1431,
      "crop_sha256": "f9de3fc681f388ba1dfba854cc4254b1cf03d7db90592327567bb47ab59b5904"
    }
  ],
  "sequence_checkpoint_ids": [
    "UM_RTTT_CX_P_OBSERVATIONS_0015",
    "UM_RTTT_CX_P_OBSERVATIONS_0016"
  ],
  "speaker_or_subjects": "Vega / sister-labelled response",
  "observation_kind": "DIALOGUE_OR_CAPTION",
  "inspection_lane": "TEXT; original PGS checks attributed in originals",
  "japanese_locator_gloss_not_quotation": "まだ…走り…たい",
  "gloss_status": "ANALYST_SHORT_LEXICAL_GLOSS; exact checked quotations belong to cited original PGS records and L anchor table",
  "translation_and_bounded_observation": "Vega wants to continue; sister-labelled speech approves enjoyment and says she will take fate while Vega enjoys her own races.",
  "epistemic_state": "PRIMARY_SOURCE_OBSERVATION",
  "statement_truth_boundary": "Wording/represented attribution only; underlying belief not certified",
  "evidentiary_strength": "MODERATE",
  "strength_scope": "Mixed original-PGS checks and OCR navigation; exact checked cues/attribution in cited frozen records. Locator gloss is not a quotation.",
  "observed_visual_details": "Refer separately to frozen STILL observations; not inferred from caption",
  "independent_contribution_ref": "P:0101–0103;L:0046;R:0026;V:0071–0073",
  "related_claim_ids": [
    "RTTT-BD-CX-CLM0009",
    "RTTT-BD-CX-CLM0010",
    "RTTT-BD-CX-CLM0011"
  ],
  "lineage": "POST_FREEZE ledger extraction from original independent observations; no newly independent corroboration claimed",
  "scene_ids": [
    "RTTT-BD-CX-SC027"
  ],
  "scene_join_note": "Per-selected-cue/frame overlap only; enclosing discontinuous min/max span never joins intervening scenes. Unmatched selected cues remain authoritative unassigned locators.",
  "unassigned_selected_intervals": [],
  "team_review_state": "QUALIFIED"
}
```

```json
{
  "observation_id": "RTTT-BD-CX-OBS0149",
  "source_interval_ms": {
    "start": 5342546,
    "end": 5419623,
    "precision": "EXACT_PGS_BOUNDARIES; discontinuous cue set where listed"
  },
  "display_clock": "[01:29:02.546,01:30:19.623)",
  "cue_or_frame_ref": [
    "PGS1461",
    "PGS1465",
    "PGS1466",
    "PGS1468",
    "PGS1472",
    "PGS1484"
  ],
  "derivative_refs": [
    {
      "pgs_cue": 1461,
      "crop_sha256": "50bee0465834ab00be2fbdf878cdef44260b8fc4969238a4408e2db64a2dfda8"
    },
    {
      "pgs_cue": 1465,
      "crop_sha256": "5cf797a061eb6ee0b7554ba1e90cd64c5d68508e5c4820e5a3140b22928d1cd0"
    },
    {
      "pgs_cue": 1466,
      "crop_sha256": "81f194836919d9bd31b8aef1b3aec785bd1c2879e9bf0aa437410a4974527af6"
    },
    {
      "pgs_cue": 1468,
      "crop_sha256": "cfff55a8e53de1cb44380dd6102dea96f8d5c936f7dfdb03c972a2ab98a4ac6f"
    },
    {
      "pgs_cue": 1472,
      "crop_sha256": "4707d39dc4919355d283ca70ead2d319327d8ea005e385db4605ce7b5a91f985"
    },
    {
      "pgs_cue": 1484,
      "crop_sha256": "58d20cb5ab8d473612f2a80bcbed7d126ae1a913aed225a5a6454afd390b6e9d"
    }
  ],
  "sequence_checkpoint_ids": [
    "UM_RTTT_CX_P_OBSERVATIONS_0016"
  ],
  "speaker_or_subjects": "Top Road / commentary",
  "observation_kind": "DIALOGUE_OR_CAPTION",
  "inspection_lane": "TEXT; original PGS checks attributed in originals",
  "japanese_locator_gloss_not_quotation": "私の道",
  "gloss_status": "ANALYST_SHORT_LEXICAL_GLOSS; exact checked quotations belong to cited original PGS records and L anchor table",
  "translation_and_bounded_observation": "Top Road names herself/path believed in by others; result and thanks establish the culminating win.",
  "epistemic_state": "PRIMARY_SOURCE_OBSERVATION",
  "statement_truth_boundary": "Wording/represented attribution only; underlying belief not certified",
  "evidentiary_strength": "MODERATE",
  "strength_scope": "Mixed original-PGS checks and OCR navigation; exact checked cues/attribution in cited frozen records. Locator gloss is not a quotation.",
  "observed_visual_details": "Refer separately to frozen STILL observations; not inferred from caption",
  "independent_contribution_ref": "P:0105–0106;V:0074–0075",
  "related_claim_ids": [
    "RTTT-BD-CX-CLM0006",
    "RTTT-BD-CX-CLM0007",
    "RTTT-BD-CX-CLM0018"
  ],
  "lineage": "POST_FREEZE ledger extraction from original independent observations; no newly independent corroboration claimed",
  "scene_ids": [
    "RTTT-BD-CX-SC027"
  ],
  "scene_join_note": "Per-selected-cue/frame overlap only; enclosing discontinuous min/max span never joins intervening scenes. Unmatched selected cues remain authoritative unassigned locators.",
  "unassigned_selected_intervals": [],
  "team_review_state": "QUALIFIED"
}
```

```json
{
  "observation_id": "RTTT-BD-CX-OBS0150",
  "source_interval_ms": {
    "start": 5438934,
    "end": 5556092,
    "precision": "EXACT_PGS_BOUNDARIES; discontinuous cue set where listed"
  },
  "display_clock": "[01:30:38.934,01:32:36.092)",
  "cue_or_frame_ref": [
    "PGS1486",
    "PGS1487",
    "PGS1488",
    "PGS1510",
    "PGS1513",
    "PGS1517",
    "PGS1518"
  ],
  "derivative_refs": [
    {
      "pgs_cue": 1486,
      "crop_sha256": "ceee95eea697c009949a3aa231736a85a6ee45e44a279826412de79c0df8948b"
    },
    {
      "pgs_cue": 1487,
      "crop_sha256": "e9b8e6924e12a16f3feeaa3a93cb60228e9c9052d439b43f16ff95ab3a045e71"
    },
    {
      "pgs_cue": 1488,
      "crop_sha256": "da59ad8780b946a63ccdefb107a3d89be6182fdbebee637aae68ed8536eded1a"
    },
    {
      "pgs_cue": 1510,
      "crop_sha256": "0350c6b2cb2c8be7bf8104b1465c8b2bc8a8727b76b40e1b28443307e2d46095"
    },
    {
      "pgs_cue": 1513,
      "crop_sha256": "912db5c3c073d5a1ab55f49ca509e35e8df89c55f80d273234c89a524ff56b40"
    },
    {
      "pgs_cue": 1517,
      "crop_sha256": "b1dd9e0d2a2d127516e7774277e801a5c3c933fd6001a04bd0ecfedb279f5c56"
    },
    {
      "pgs_cue": 1518,
      "crop_sha256": "04f453aa0325ec6466ffe4585a35379bd92a91a7f62fbb80bdeabbe9b4d5883c"
    }
  ],
  "sequence_checkpoint_ids": [
    "UM_RTTT_CX_P_OBSERVATIONS_0016"
  ],
  "speaker_or_subjects": "Vega / Opera O / Top Road",
  "observation_kind": "DIALOGUE_OR_CAPTION",
  "inspection_lane": "TEXT; original PGS checks attributed in originals",
  "japanese_locator_gloss_not_quotation": "私だって",
  "gloss_status": "ANALYST_SHORT_LEXICAL_GLOSS; exact checked quotations belong to cited original PGS records and L anchor table",
  "translation_and_bounded_observation": "Vega retains thankful address and future effort; trio projects further contests and Vega adds her competitive me-too.",
  "epistemic_state": "PRIMARY_SOURCE_OBSERVATION",
  "statement_truth_boundary": "Wording/represented attribution only; underlying belief not certified",
  "evidentiary_strength": "MODERATE",
  "strength_scope": "Mixed original-PGS checks and OCR navigation; exact checked cues/attribution in cited frozen records. Locator gloss is not a quotation.",
  "observed_visual_details": "Refer separately to frozen STILL observations; not inferred from caption",
  "independent_contribution_ref": "P:0104,0108;L:0048–0049;R:0027",
  "related_claim_ids": [
    "RTTT-BD-CX-CLM0011",
    "RTTT-BD-CX-CLM0012",
    "RTTT-BD-CX-CLM0013",
    "RTTT-BD-CX-CLM0019"
  ],
  "lineage": "POST_FREEZE ledger extraction from original independent observations; no newly independent corroboration claimed",
  "scene_ids": [
    "RTTT-BD-CX-SC028",
    "RTTT-BD-CX-SC029"
  ],
  "scene_join_note": "Per-selected-cue/frame overlap only; enclosing discontinuous min/max span never joins intervening scenes. Unmatched selected cues remain authoritative unassigned locators.",
  "unassigned_selected_intervals": [],
  "team_review_state": "QUALIFIED"
}
```

```json
{
  "observation_id": "RTTT-BD-CX-OBS0151",
  "source_interval_ms": {
    "start": 5606351,
    "end": 5660446,
    "precision": "EXACT_PGS_BOUNDARIES; discontinuous cue set where listed"
  },
  "display_clock": "[01:33:26.351,01:34:20.446)",
  "cue_or_frame_ref": [
    "PGS1527",
    "PGS1530",
    "PGS1531",
    "PGS1533",
    "PGS1539"
  ],
  "derivative_refs": [
    {
      "pgs_cue": 1527,
      "crop_sha256": "b49c69595621a1b121375e91f80b04d320c37179f9b49347fece6dd77d7b286c"
    },
    {
      "pgs_cue": 1530,
      "crop_sha256": "6953e00de9df4b6fe1b2c220ee54f8b34edf4f39f5f8910cbe31e1de88f28e78"
    },
    {
      "pgs_cue": 1531,
      "crop_sha256": "d89c76c6c43b108b622830776af92ebd863e2df6436219c6f1dab04c0ae3b438"
    },
    {
      "pgs_cue": 1533,
      "crop_sha256": "fdb1193baff299e3f2fc0222662886ec53e5dc507f9a33d47e67ac1b55d91bca"
    },
    {
      "pgs_cue": 1539,
      "crop_sha256": "c007bc1d4df073907124d33ac34bace5846f8a14c826a9ea0d2a2ac5251c6d04"
    }
  ],
  "sequence_checkpoint_ids": [
    "UM_RTTT_CX_P_OBSERVATIONS_0017"
  ],
  "speaker_or_subjects": "Printed lyric captions; singer assignment unavailable",
  "observation_kind": "DIALOGUE_OR_CAPTION",
  "inspection_lane": "TEXT; original PGS checks attributed in originals",
  "japanese_locator_gloss_not_quotation": "自分らしい",
  "gloss_status": "ANALYST_SHORT_LEXICAL_GLOSS; exact checked quotations belong to cited original PGS records and L anchor table",
  "translation_and_bounded_observation": "Checked lyric text includes selfhood, dedication, opera/applause, wounds/guidance and a shared starry prospect.",
  "epistemic_state": "PRIMARY_SOURCE_OBSERVATION",
  "statement_truth_boundary": "Wording/represented attribution only; underlying belief not certified",
  "evidentiary_strength": "MODERATE",
  "strength_scope": "Mixed original-PGS checks and OCR navigation; exact checked cues/attribution in cited frozen records. Locator gloss is not a quotation.",
  "observed_visual_details": "Refer separately to frozen STILL observations; not inferred from caption",
  "independent_contribution_ref": "P:0110",
  "related_claim_ids": [
    "RTTT-BD-CX-CLM0019",
    "RTTT-BD-CX-CLM0020"
  ],
  "lineage": "POST_FREEZE ledger extraction from original independent observations; no newly independent corroboration claimed",
  "scene_ids": [
    "RTTT-BD-CX-SC030"
  ],
  "scene_join_note": "Per-selected-cue/frame overlap only; enclosing discontinuous min/max span never joins intervening scenes. Unmatched selected cues remain authoritative unassigned locators.",
  "unassigned_selected_intervals": [],
  "team_review_state": "QUALIFIED"
}
```

```json
{
  "observation_id": "RTTT-BD-CX-OBS0152",
  "source_interval_ms": {
    "start": 5844172,
    "end": 5939183,
    "precision": "EXACT_PGS_BOUNDARIES; discontinuous cue set where listed"
  },
  "display_clock": "[01:37:24.172,01:38:59.183)",
  "cue_or_frame_ref": [
    "PGS1624",
    "PGS1664"
  ],
  "derivative_refs": [
    {
      "pgs_cue": 1624,
      "crop_sha256": "fd252856208a96fe2575306495807733b50af397c2b82a1a4c447063c0c373cc"
    },
    {
      "pgs_cue": 1664,
      "crop_sha256": "d893c58599d7dceeede3f5bb7228ce43203386d74e79c3437eb510e868b7dc8f"
    }
  ],
  "sequence_checkpoint_ids": [
    "UM_RTTT_CX_P_OBSERVATIONS_0017"
  ],
  "speaker_or_subjects": "Printed lyric captions",
  "observation_kind": "DIALOGUE_OR_CAPTION",
  "inspection_lane": "TEXT; original PGS checks attributed in originals",
  "japanese_locator_gloss_not_quotation": "３ ２ １",
  "gloss_status": "ANALYST_SHORT_LEXICAL_GLOSS; exact checked quotations belong to cited original PGS records and L anchor table",
  "translation_and_bounded_observation": "The apparent OCR date is a countdown/exclamation; final caption remains lyric content.",
  "epistemic_state": "PRIMARY_SOURCE_OBSERVATION",
  "statement_truth_boundary": "Wording/represented attribution only; underlying belief not certified",
  "evidentiary_strength": "MODERATE",
  "strength_scope": "Mixed original-PGS checks and OCR navigation; exact checked cues/attribution in cited frozen records. Locator gloss is not a quotation.",
  "observed_visual_details": "Refer separately to frozen STILL observations; not inferred from caption",
  "independent_contribution_ref": "P:0110–0112",
  "related_claim_ids": [
    "RTTT-BD-CX-CLM0016",
    "RTTT-BD-CX-CLM0020"
  ],
  "lineage": "POST_FREEZE ledger extraction from original independent observations; no newly independent corroboration claimed",
  "scene_ids": [
    "RTTT-BD-CX-SC031"
  ],
  "scene_join_note": "Per-selected-cue/frame overlap only; enclosing discontinuous min/max span never joins intervening scenes. Unmatched selected cues remain authoritative unassigned locators.",
  "unassigned_selected_intervals": [],
  "team_review_state": "QUALIFIED"
}
```

```json
{
  "observation_id": "RTTT-BD-CX-OBS0153",
  "source_interval_ms": {
    "start": 3248000,
    "end": 3248001,
    "precision": "NOMINAL_REQUESTED_FRAME; NOT_INTERVAL_COVERAGE"
  },
  "display_clock": "00:54:08.000",
  "cue_or_frame_ref": "RTTT_FILM_BD-RAW-002718",
  "derivative_refs": [
    {
      "sha256": "921b1de1afd68600483cdbe247d09fbada8110386cc693af12f9a7918bb2b875",
      "width": 1920,
      "height": 1080,
      "format": "JPEG",
      "selected_decode_frame_index": 77874
    }
  ],
  "speaker_or_subjects": "Top Road",
  "observation_kind": "STATIC_VISUAL_ARRANGEMENT",
  "inspection_lane": "STILL_IMAGE; principal native1920x1080 view",
  "observed_visual_details": "A runner in tracksuit is tethered to a very large tire on sunset beach.",
  "observed_audio_details": "NOT_INSPECTED",
  "brief_japanese_anchor": "NOT_APPLICABLE; paired captions separately indexed",
  "epistemic_state": "PRIMARY_SOURCE_OBSERVATION",
  "evidentiary_strength": "HIGH",
  "strength_scope": "Visible static arrangement only; color descriptive/unqualified",
  "independent_contribution_ref": "P:0073",
  "related_claim_ids": [
    "RTTT-BD-CX-CLM0004",
    "RTTT-BD-CX-CLM0015"
  ],
  "lineage": "POST_FREEZE factual extraction of already-inspected native still; no new independent exposure",
  "scene_ids": [],
  "scene_join_note": "Per-selected-cue/frame overlap only; enclosing discontinuous min/max span never joins intervening scenes. Unmatched selected cues remain authoritative unassigned locators.",
  "unassigned_selected_intervals": [
    {
      "start": 3248000,
      "end": 3248001
    }
  ],
  "sequence_checkpoint_ids": [
    "UM_RTTT_CX_P_OBSERVATIONS_0011"
  ],
  "team_review_state": "QUALIFIED"
}
```

```json
{
  "observation_id": "RTTT-BD-CX-OBS0154",
  "source_interval_ms": {
    "start": 3668623,
    "end": 3668624,
    "precision": "NOMINAL_REQUESTED_FRAME; NOT_INTERVAL_COVERAGE"
  },
  "display_clock": "01:01:08.623",
  "cue_or_frame_ref": "RTTT_FILM_BD-RAW-003017",
  "derivative_refs": [
    {
      "sha256": "abf28c00626cc0daed17d75f83be5b300732a58d789bbbdba9cc7ce498262823",
      "width": 1920,
      "height": 1080,
      "format": "JPEG",
      "selected_decode_frame_index": 87959
    }
  ],
  "speaker_or_subjects": "Top Road / Okita",
  "observation_kind": "STATIC_VISUAL_ARRANGEMENT",
  "inspection_lane": "STILL_IMAGE; principal native1920x1080 view",
  "observed_visual_details": "Top Road faces the trainer with lowered troubled posture on reflective sunset shore.",
  "observed_audio_details": "NOT_INSPECTED",
  "brief_japanese_anchor": "NOT_APPLICABLE; paired captions separately indexed",
  "epistemic_state": "PRIMARY_SOURCE_OBSERVATION",
  "evidentiary_strength": "HIGH",
  "strength_scope": "Visible static arrangement only; color descriptive/unqualified",
  "independent_contribution_ref": "P:0079",
  "related_claim_ids": [
    "RTTT-BD-CX-CLM0005",
    "RTTT-BD-CX-CLM0016",
    "RTTT-BD-CX-CLM0017"
  ],
  "lineage": "POST_FREEZE factual extraction of already-inspected native still; no new independent exposure",
  "scene_ids": [
    "RTTT-BD-CX-SC018"
  ],
  "scene_join_note": "Per-selected-cue/frame overlap only; enclosing discontinuous min/max span never joins intervening scenes. Unmatched selected cues remain authoritative unassigned locators.",
  "unassigned_selected_intervals": [],
  "sequence_checkpoint_ids": [
    "UM_RTTT_CX_P_OBSERVATIONS_0012"
  ],
  "team_review_state": "QUALIFIED"
}
```

```json
{
  "observation_id": "RTTT-BD-CX-OBS0155",
  "source_interval_ms": {
    "start": 3787700,
    "end": 3787701,
    "precision": "NOMINAL_REQUESTED_FRAME; NOT_INTERVAL_COVERAGE"
  },
  "display_clock": "01:03:07.700",
  "cue_or_frame_ref": "RTTT_FILM_BD-RAW-003084",
  "derivative_refs": [
    {
      "sha256": "43bb5565d2d502ce4e571bdf3839d0e9ce346ae2909f5aeea446aa2d356cf2c8",
      "width": 1920,
      "height": 1080,
      "format": "JPEG",
      "selected_decode_frame_index": 90814
    }
  ],
  "speaker_or_subjects": "Okita",
  "observation_kind": "STATIC_VISUAL_ARRANGEMENT",
  "inspection_lane": "STILL_IMAGE; principal native1920x1080 view",
  "observed_visual_details": "The trainer appears in an earnest smiling close view at the shore conversation.",
  "observed_audio_details": "NOT_INSPECTED",
  "brief_japanese_anchor": "NOT_APPLICABLE; paired captions separately indexed",
  "epistemic_state": "PRIMARY_SOURCE_OBSERVATION",
  "evidentiary_strength": "HIGH",
  "strength_scope": "Visible static arrangement only; color descriptive/unqualified",
  "independent_contribution_ref": "P:0081",
  "related_claim_ids": [
    "RTTT-BD-CX-CLM0005",
    "RTTT-BD-CX-CLM0014"
  ],
  "lineage": "POST_FREEZE factual extraction of already-inspected native still; no new independent exposure",
  "scene_ids": [
    "RTTT-BD-CX-SC018"
  ],
  "scene_join_note": "Per-selected-cue/frame overlap only; enclosing discontinuous min/max span never joins intervening scenes. Unmatched selected cues remain authoritative unassigned locators.",
  "unassigned_selected_intervals": [],
  "sequence_checkpoint_ids": [
    "UM_RTTT_CX_P_OBSERVATIONS_0012"
  ],
  "team_review_state": "QUALIFIED"
}
```

```json
{
  "observation_id": "RTTT-BD-CX-OBS0156",
  "source_interval_ms": {
    "start": 4163700,
    "end": 4163701,
    "precision": "NOMINAL_REQUESTED_FRAME; NOT_INTERVAL_COVERAGE"
  },
  "display_clock": "01:09:23.700",
  "cue_or_frame_ref": "RTTT_FILM_BD-RAW-003412",
  "derivative_refs": [
    {
      "sha256": "e4cb491386c6c7e6dcc20ce04e453c0719bd74484baa027fd18069e2e791628b",
      "width": 1920,
      "height": 1080,
      "format": "JPEG",
      "selected_decode_frame_index": 99829
    }
  ],
  "speaker_or_subjects": "Vega / Top Road",
  "observation_kind": "STATIC_VISUAL_ARRANGEMENT",
  "inspection_lane": "STILL_IMAGE; principal native1920x1080 view",
  "observed_visual_details": "Vega occupies dark tunnel foreground; Top Road is small against the bright opening.",
  "observed_audio_details": "NOT_INSPECTED",
  "brief_japanese_anchor": "NOT_APPLICABLE; paired captions separately indexed",
  "epistemic_state": "PRIMARY_SOURCE_OBSERVATION",
  "evidentiary_strength": "HIGH",
  "strength_scope": "Visible static arrangement only; color descriptive/unqualified",
  "independent_contribution_ref": "P:0087",
  "related_claim_ids": [
    "RTTT-BD-CX-CLM0013",
    "RTTT-BD-CX-CLM0016",
    "RTTT-BD-CX-CLM0017"
  ],
  "lineage": "POST_FREEZE factual extraction of already-inspected native still; no new independent exposure",
  "scene_ids": [
    "RTTT-BD-CX-SC021"
  ],
  "scene_join_note": "Per-selected-cue/frame overlap only; enclosing discontinuous min/max span never joins intervening scenes. Unmatched selected cues remain authoritative unassigned locators.",
  "unassigned_selected_intervals": [],
  "sequence_checkpoint_ids": [
    "UM_RTTT_CX_P_OBSERVATIONS_0013"
  ],
  "team_review_state": "QUALIFIED"
}
```

```json
{
  "observation_id": "RTTT-BD-CX-OBS0157",
  "source_interval_ms": {
    "start": 4709809,
    "end": 4709810,
    "precision": "NOMINAL_REQUESTED_FRAME; NOT_INTERVAL_COVERAGE"
  },
  "display_clock": "01:18:29.809",
  "cue_or_frame_ref": "RTTT_FILM_BD-RAW-003802",
  "derivative_refs": [
    {
      "sha256": "ee1e8027893edb22395fc3ca39cacebbabc17d958a0fdcac2f6f9826a4398675",
      "width": 1920,
      "height": 1080,
      "format": "JPEG",
      "selected_decode_frame_index": 112923
    }
  ],
  "speaker_or_subjects": "Top Road / Vega",
  "observation_kind": "STATIC_VISUAL_ARRANGEMENT",
  "inspection_lane": "STILL_IMAGE; principal native1920x1080 view",
  "observed_visual_details": "One bare hand is held between two bare hands in close view. Refusal is established separately by captions.",
  "observed_audio_details": "NOT_INSPECTED",
  "brief_japanese_anchor": "NOT_APPLICABLE; paired captions separately indexed",
  "epistemic_state": "PRIMARY_SOURCE_OBSERVATION",
  "evidentiary_strength": "HIGH",
  "strength_scope": "Visible static arrangement only; color descriptive/unqualified",
  "independent_contribution_ref": "P:0094,0096",
  "related_claim_ids": [
    "RTTT-BD-CX-CLM0013",
    "RTTT-BD-CX-CLM0014"
  ],
  "lineage": "POST_FREEZE factual extraction of already-inspected native still; no new independent exposure",
  "scene_ids": [],
  "scene_join_note": "Per-selected-cue/frame overlap only; enclosing discontinuous min/max span never joins intervening scenes. Unmatched selected cues remain authoritative unassigned locators.",
  "unassigned_selected_intervals": [
    {
      "start": 4709809,
      "end": 4709810
    }
  ],
  "sequence_checkpoint_ids": [
    "UM_RTTT_CX_P_OBSERVATIONS_0014"
  ],
  "team_review_state": "QUALIFIED"
}
```

```json
{
  "observation_id": "RTTT-BD-CX-OBS0158",
  "source_interval_ms": {
    "start": 5089834,
    "end": 5089835,
    "precision": "NOMINAL_REQUESTED_FRAME; NOT_INTERVAL_COVERAGE"
  },
  "display_clock": "01:24:49.834",
  "cue_or_frame_ref": "RTTT_FILM_BD-RAW-004193",
  "derivative_refs": [
    {
      "sha256": "090e5627de1ad4793f21d9e362514f175a6b9ba945018c8ff092a06f272761cd",
      "width": 1920,
      "height": 1080,
      "format": "JPEG",
      "selected_decode_frame_index": 122034
    }
  ],
  "speaker_or_subjects": "Vega and competitors",
  "observation_kind": "STATIC_VISUAL_ARRANGEMENT",
  "inspection_lane": "STILL_IMAGE; principal native1920x1080 view",
  "observed_visual_details": "Vega has open mouth and obscured eyes amid the racing group; no speed/diagnosis follows.",
  "observed_audio_details": "NOT_INSPECTED",
  "brief_japanese_anchor": "NOT_APPLICABLE; paired captions separately indexed",
  "epistemic_state": "PRIMARY_SOURCE_OBSERVATION",
  "evidentiary_strength": "HIGH",
  "strength_scope": "Visible static arrangement only; color descriptive/unqualified",
  "independent_contribution_ref": "P:0099",
  "related_claim_ids": [
    "RTTT-BD-CX-CLM0018"
  ],
  "lineage": "POST_FREEZE factual extraction of already-inspected native still; no new independent exposure",
  "scene_ids": [
    "RTTT-BD-CX-SC027"
  ],
  "scene_join_note": "Per-selected-cue/frame overlap only; enclosing discontinuous min/max span never joins intervening scenes. Unmatched selected cues remain authoritative unassigned locators.",
  "unassigned_selected_intervals": [],
  "sequence_checkpoint_ids": [
    "UM_RTTT_CX_P_OBSERVATIONS_0015"
  ],
  "team_review_state": "QUALIFIED"
}
```

```json
{
  "observation_id": "RTTT-BD-CX-OBS0159",
  "source_interval_ms": {
    "start": 5176000,
    "end": 5176001,
    "precision": "NOMINAL_REQUESTED_FRAME; NOT_INTERVAL_COVERAGE"
  },
  "display_clock": "01:26:16.000",
  "cue_or_frame_ref": "RTTT_FILM_BD-RAW-004295",
  "derivative_refs": [
    {
      "sha256": "43788ff03ae9e84b187f0576b20bfd2b5ed2637ce997b69b8df8e5a3f6089102",
      "width": 1920,
      "height": 1080,
      "format": "JPEG",
      "selected_decode_frame_index": 124100
    }
  ],
  "speaker_or_subjects": "Vega",
  "observation_kind": "STATIC_VISUAL_ARRANGEMENT",
  "inspection_lane": "STILL_IMAGE; principal native1920x1080 view",
  "observed_visual_details": "A red-rendered extreme face/eye view contains visible wetness/tears.",
  "observed_audio_details": "NOT_INSPECTED",
  "brief_japanese_anchor": "NOT_APPLICABLE; paired captions separately indexed",
  "epistemic_state": "PRIMARY_SOURCE_OBSERVATION",
  "evidentiary_strength": "HIGH",
  "strength_scope": "Visible static arrangement only; color descriptive/unqualified",
  "independent_contribution_ref": "P:0101",
  "related_claim_ids": [
    "RTTT-BD-CX-CLM0010",
    "RTTT-BD-CX-CLM0017"
  ],
  "lineage": "POST_FREEZE factual extraction of already-inspected native still; no new independent exposure",
  "scene_ids": [
    "RTTT-BD-CX-SC027"
  ],
  "scene_join_note": "Per-selected-cue/frame overlap only; enclosing discontinuous min/max span never joins intervening scenes. Unmatched selected cues remain authoritative unassigned locators.",
  "unassigned_selected_intervals": [],
  "sequence_checkpoint_ids": [
    "UM_RTTT_CX_P_OBSERVATIONS_0015"
  ],
  "team_review_state": "QUALIFIED"
}
```

```json
{
  "observation_id": "RTTT-BD-CX-OBS0160",
  "source_interval_ms": {
    "start": 5232227,
    "end": 5232228,
    "precision": "NOMINAL_REQUESTED_FRAME; NOT_INTERVAL_COVERAGE"
  },
  "display_clock": "01:27:12.227",
  "cue_or_frame_ref": "RTTT_FILM_BD-RAW-004323",
  "derivative_refs": [
    {
      "sha256": "d97acf32aae9ad1e76a6aa2eb7b43b7e929395a6e07d6c873dc2cd301884105d",
      "width": 1920,
      "height": 1080,
      "format": "JPEG",
      "selected_decode_frame_index": 125448
    }
  ],
  "speaker_or_subjects": "Vega / sister-representation",
  "observation_kind": "STATIC_VISUAL_ARRANGEMENT",
  "inspection_lane": "STILL_IMAGE; principal native1920x1080 view",
  "observed_visual_details": "Facing figures bring palms/fingertips together in a sunset setting; Vega’s face is wet-eyed.",
  "observed_audio_details": "NOT_INSPECTED",
  "brief_japanese_anchor": "NOT_APPLICABLE; paired captions separately indexed",
  "epistemic_state": "PRIMARY_SOURCE_OBSERVATION",
  "evidentiary_strength": "HIGH",
  "strength_scope": "Visible static arrangement only; color descriptive/unqualified",
  "independent_contribution_ref": "P:0103",
  "related_claim_ids": [
    "RTTT-BD-CX-CLM0010",
    "RTTT-BD-CX-CLM0011",
    "RTTT-BD-CX-CLM0014",
    "RTTT-BD-CX-CLM0017"
  ],
  "lineage": "POST_FREEZE factual extraction of already-inspected native still; no new independent exposure",
  "scene_ids": [
    "RTTT-BD-CX-SC027"
  ],
  "scene_join_note": "Per-selected-cue/frame overlap only; enclosing discontinuous min/max span never joins intervening scenes. Unmatched selected cues remain authoritative unassigned locators.",
  "unassigned_selected_intervals": [],
  "sequence_checkpoint_ids": [
    "UM_RTTT_CX_P_OBSERVATIONS_0016"
  ],
  "team_review_state": "QUALIFIED"
}
```

```json
{
  "observation_id": "RTTT-BD-CX-OBS0161",
  "source_interval_ms": {
    "start": 5278770,
    "end": 5278771,
    "precision": "NOMINAL_REQUESTED_FRAME; NOT_INTERVAL_COVERAGE"
  },
  "display_clock": "01:27:58.770",
  "cue_or_frame_ref": "RTTT_FILM_BD-RAW-004371",
  "derivative_refs": [
    {
      "sha256": "b926ed696920f6110708fe177ef60133db5b9adafa915bbccf3aa5dca37756d4",
      "width": 1920,
      "height": 1080,
      "format": "JPEG",
      "selected_decode_frame_index": 126564
    }
  ],
  "speaker_or_subjects": "Vega",
  "observation_kind": "STATIC_VISUAL_ARRANGEMENT",
  "inspection_lane": "STILL_IMAGE; principal native1920x1080 view",
  "observed_visual_details": "Vega is pictured in a running pose against a star-filled course-like setting.",
  "observed_audio_details": "NOT_INSPECTED",
  "brief_japanese_anchor": "NOT_APPLICABLE; paired captions separately indexed",
  "epistemic_state": "PRIMARY_SOURCE_OBSERVATION",
  "evidentiary_strength": "HIGH",
  "strength_scope": "Visible static arrangement only; color descriptive/unqualified",
  "independent_contribution_ref": "P:0104",
  "related_claim_ids": [
    "RTTT-BD-CX-CLM0011",
    "RTTT-BD-CX-CLM0017"
  ],
  "lineage": "POST_FREEZE factual extraction of already-inspected native still; no new independent exposure",
  "scene_ids": [
    "RTTT-BD-CX-SC027"
  ],
  "scene_join_note": "Per-selected-cue/frame overlap only; enclosing discontinuous min/max span never joins intervening scenes. Unmatched selected cues remain authoritative unassigned locators.",
  "unassigned_selected_intervals": [],
  "sequence_checkpoint_ids": [
    "UM_RTTT_CX_P_OBSERVATIONS_0016"
  ],
  "team_review_state": "QUALIFIED"
}
```

```json
{
  "observation_id": "RTTT-BD-CX-OBS0162",
  "source_interval_ms": {
    "start": 5561181,
    "end": 5561182,
    "precision": "NOMINAL_REQUESTED_FRAME; NOT_INTERVAL_COVERAGE"
  },
  "display_clock": "01:32:41.181",
  "cue_or_frame_ref": "RTTT_FILM_BD-RAW-004608",
  "derivative_refs": [
    {
      "sha256": "9869bb7943049b6615abd58a42ba97a1f8691ea81e59e9fd1d4682138d580cbb",
      "width": 1920,
      "height": 1080,
      "format": "JPEG",
      "selected_decode_frame_index": 133335
    }
  ],
  "speaker_or_subjects": "Three leads",
  "observation_kind": "STATIC_VISUAL_ARRANGEMENT",
  "inspection_lane": "STILL_IMAGE; principal native1920x1080 view",
  "observed_visual_details": "Three distinct costumed fists meet in close view backstage.",
  "observed_audio_details": "NOT_INSPECTED",
  "brief_japanese_anchor": "NOT_APPLICABLE; paired captions separately indexed",
  "epistemic_state": "PRIMARY_SOURCE_OBSERVATION",
  "evidentiary_strength": "HIGH",
  "strength_scope": "Visible static arrangement only; color descriptive/unqualified",
  "independent_contribution_ref": "P:0109",
  "related_claim_ids": [
    "RTTT-BD-CX-CLM0013",
    "RTTT-BD-CX-CLM0014",
    "RTTT-BD-CX-CLM0019"
  ],
  "lineage": "POST_FREEZE factual extraction of already-inspected native still; no new independent exposure",
  "scene_ids": [
    "RTTT-BD-CX-SC029"
  ],
  "scene_join_note": "Per-selected-cue/frame overlap only; enclosing discontinuous min/max span never joins intervening scenes. Unmatched selected cues remain authoritative unassigned locators.",
  "unassigned_selected_intervals": [],
  "sequence_checkpoint_ids": [
    "UM_RTTT_CX_P_OBSERVATIONS_0017"
  ],
  "team_review_state": "QUALIFIED"
}
```

```json
{
  "observation_id": "RTTT-BD-CX-OBS0163",
  "source_interval_ms": {
    "start": 5602000,
    "end": 5602001,
    "precision": "NOMINAL_REQUESTED_FRAME; NOT_INTERVAL_COVERAGE"
  },
  "display_clock": "01:33:22.000",
  "cue_or_frame_ref": "RTTT_FILM_BD-RAW-004658",
  "derivative_refs": [
    {
      "sha256": "b44ab463f95b9c0a4e35d200834893dc11bbb3e43b24abd29459768348035079",
      "width": 1920,
      "height": 1080,
      "format": "JPEG",
      "selected_decode_frame_index": 134314
    }
  ],
  "speaker_or_subjects": "Top Road",
  "observation_kind": "STATIC_VISUAL_ARRANGEMENT",
  "inspection_lane": "STILL_IMAGE; principal native1920x1080 view",
  "observed_visual_details": "Top Road has a front-facing open-mouth stage close view under colored lighting.",
  "observed_audio_details": "NOT_INSPECTED",
  "brief_japanese_anchor": "NOT_APPLICABLE; paired captions separately indexed",
  "epistemic_state": "PRIMARY_SOURCE_OBSERVATION",
  "evidentiary_strength": "HIGH",
  "strength_scope": "Visible static arrangement only; color descriptive/unqualified",
  "independent_contribution_ref": "P:0109",
  "related_claim_ids": [
    "RTTT-BD-CX-CLM0019"
  ],
  "lineage": "POST_FREEZE factual extraction of already-inspected native still; no new independent exposure",
  "scene_ids": [
    "RTTT-BD-CX-SC030"
  ],
  "scene_join_note": "Per-selected-cue/frame overlap only; enclosing discontinuous min/max span never joins intervening scenes. Unmatched selected cues remain authoritative unassigned locators.",
  "unassigned_selected_intervals": [],
  "sequence_checkpoint_ids": [
    "UM_RTTT_CX_P_OBSERVATIONS_0017"
  ],
  "team_review_state": "QUALIFIED"
}
```

```json
{
  "observation_id": "RTTT-BD-CX-OBS0164",
  "source_interval_ms": {
    "start": 5628000,
    "end": 5628001,
    "precision": "NOMINAL_REQUESTED_FRAME; NOT_INTERVAL_COVERAGE"
  },
  "display_clock": "01:33:48.000",
  "cue_or_frame_ref": "RTTT_FILM_BD-RAW-004699",
  "derivative_refs": [
    {
      "sha256": "ef31e3a38f5be0f7e04555da912da581584ce43003f3a051d9c5e169887fe1ba",
      "width": 1920,
      "height": 1080,
      "format": "JPEG",
      "selected_decode_frame_index": 134937
    }
  ],
  "speaker_or_subjects": "Vega",
  "observation_kind": "STATIC_VISUAL_ARRANGEMENT",
  "inspection_lane": "STILL_IMAGE; principal native1920x1080 view",
  "observed_visual_details": "Vega has an expressive open-mouth face and hand near chest onstage.",
  "observed_audio_details": "NOT_INSPECTED",
  "brief_japanese_anchor": "NOT_APPLICABLE; paired captions separately indexed",
  "epistemic_state": "PRIMARY_SOURCE_OBSERVATION",
  "evidentiary_strength": "HIGH",
  "strength_scope": "Visible static arrangement only; color descriptive/unqualified",
  "independent_contribution_ref": "P:0109",
  "related_claim_ids": [
    "RTTT-BD-CX-CLM0019"
  ],
  "lineage": "POST_FREEZE factual extraction of already-inspected native still; no new independent exposure",
  "scene_ids": [
    "RTTT-BD-CX-SC030"
  ],
  "scene_join_note": "Per-selected-cue/frame overlap only; enclosing discontinuous min/max span never joins intervening scenes. Unmatched selected cues remain authoritative unassigned locators.",
  "unassigned_selected_intervals": [],
  "sequence_checkpoint_ids": [
    "UM_RTTT_CX_P_OBSERVATIONS_0017"
  ],
  "team_review_state": "QUALIFIED"
}
```

```json
{
  "observation_id": "RTTT-BD-CX-OBS0165",
  "source_interval_ms": {
    "start": 5660000,
    "end": 5660001,
    "precision": "NOMINAL_REQUESTED_FRAME; NOT_INTERVAL_COVERAGE"
  },
  "display_clock": "01:34:20.000",
  "cue_or_frame_ref": "RTTT_FILM_BD-RAW-004739",
  "derivative_refs": [
    {
      "sha256": "51ffb3f143b6c061000194d36f52d71f7a277550d058a533bb690359d952f2c1",
      "width": 1920,
      "height": 1080,
      "format": "JPEG",
      "selected_decode_frame_index": 135704
    }
  ],
  "speaker_or_subjects": "Three leads",
  "observation_kind": "STATIC_VISUAL_ARRANGEMENT",
  "inspection_lane": "STILL_IMAGE; principal native1920x1080 view",
  "observed_visual_details": "Top Road is central with Vega and Opera O at sides against dense manufactured star graphics.",
  "observed_audio_details": "NOT_INSPECTED",
  "brief_japanese_anchor": "NOT_APPLICABLE; paired captions separately indexed",
  "epistemic_state": "PRIMARY_SOURCE_OBSERVATION",
  "evidentiary_strength": "HIGH",
  "strength_scope": "Visible static arrangement only; color descriptive/unqualified",
  "independent_contribution_ref": "P:0109,0111",
  "related_claim_ids": [
    "RTTT-BD-CX-CLM0017",
    "RTTT-BD-CX-CLM0019"
  ],
  "lineage": "POST_FREEZE factual extraction of already-inspected native still; no new independent exposure",
  "scene_ids": [
    "RTTT-BD-CX-SC030"
  ],
  "scene_join_note": "Per-selected-cue/frame overlap only; enclosing discontinuous min/max span never joins intervening scenes. Unmatched selected cues remain authoritative unassigned locators.",
  "unassigned_selected_intervals": [],
  "sequence_checkpoint_ids": [
    "UM_RTTT_CX_P_OBSERVATIONS_0017"
  ],
  "team_review_state": "QUALIFIED"
}
```

## Frozen lineage and correction policy

The full principal17-capture manifest and L/V/R original receipts retain independent source horizons. These ledger extractions are later internal work and receive no prospective credit. Review may qualify/revise a claim without changing original bytes. Corrections are additive with old/new formulation, reason and downstream CLM/state/race/AV links. REQUIRED sound, motion, timing and synchronization gaps remain open; no canonical ACCEPTED state is used.
