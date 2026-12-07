---
title: "Makeine — Character Reconstruction Model v2.0: Shikiya Yumeko (Novel Boundary V01–BW_V09)"
artifact_id: MAKEINE_SHIKIYA_YUMEKO_NOVEL_V09_RECONSTRUCTION_MODEL_V2
artifact_type: character_reconstruction_model
series: makeine
subject_id: MK-SUBJ-SHIKIYA-YUMEKO
state: "Shikiya Yumeko@BW_V09"
continuity: "NOVEL (Japanese original light novels; MK-NOVEL-RUN-01)"
source_stream: NOVEL
source_boundary: "MK-NOVEL-RUN-01 COMPLETE (V01-BW_V09; 16/16 units)"
temporal_boundary: "V01 through BW_V09 (second-year summer to third-year late July, plus retrospective disclosures; the text fixes no calendar year, RC-ADJ-B19-10)"
model_scope: "Conduct and voice only: observable conduct, speech register and address forms. Abstains on feelings, motives and romantic interior."
basis_commit: "da7a1ca4c7b33f86ad7f17d12f3e1682c5f3c046"
frozen_reading_boundary_commit: "5da7b99d73862ca2bdaf82f9c06e22737b75cc45"
initial_authoring_basis_commit: "1de4b15ad71ffdde2674a695a10cfcb80bbcdad3"
validation_remediation_commit: "6390201e40fa2dc71fe993e927291a5133c78690"
downstream_evidence_basis_commit: "da7a1ca4c7b33f86ad7f17d12f3e1682c5f3c046"
version: "2.0"
model_version: "2.0"
status: canonical
supersedes: [series/makeine/reconstruction/MAKEINE_SHIKIYA_YUMEKO_NOVEL_V09_RECONSTRUCTION_MODEL.md]
superseded_by: []
do_not_use_as_current_authority: false
do_not_use_as_literary_evidence: true
authority_generation: MAKEINE-NOVEL-RECONCILIATION-01
run_id: MK-NOVEL-RUN-01
validation_status: "Validated retrospectively by a fresh validator in MAKEINE_SHIKIYA_YUMEKO_NOVEL_V09_VALIDATION_RECORD_V2.md: PASS_WITH_BOUND, with the bound stated in that record. Post-validation corrections listed in this model are not tested by that record."
inspection_lanes: ["JAPANESE_PROSE_PRIMARY", "IN_VOLUME_STILL_IMAGE_PARATEXT (identity cues and plate-prose slips only)", "FROZEN_RECONCILIATION_ADJUDICATIONS (MAKEINE-NOVEL-RECONCILIATION-01)"]
excluded_evidence: "Anime episodes and audiovisual performances; withheld Official Anime Guide; manga adaptation; audio dramas; post-V09/BW_V09 releases; body, clothing, scent and innuendo detail withdrawn under coordinator decisions D-04, D-04a and D-07; any reasoning about the origin or owner of the V09 neck mark (D-08); v1.0 validation outcomes as evidence of predictive accuracy (RC-ADJ-B20-08)"
canonical_home: series/makeine/reconstruction/MAKEINE_SHIKIYA_YUMEKO_NOVEL_V09_RECONSTRUCTION_MODEL_V2.md
created: 2026-12-06
last_updated: 2026-12-06
recommended_reasoning_class: DEEP_SYNTHESIS
---

# Makeine — Character Reconstruction Model v2.0: Shikiya Yumeko (`志喜屋 夢子`) at `Shikiya Yumeko@BW_V09`

> **Scope of this model (read first).**
> - **Conduct and voice only.** The rules below predict observable conduct, speech register and address forms. They do not predict feelings, motives or romantic interior, and the model abstains on all inner states.
> - **Why.** Shikiya Yumeko's only focal passage in the corpus is the `V01` intermission, `V01 [s033:p0001]`–`p0034`. No other section reports her thoughts from her perspective or renders them in free indirect form (RC-ADJ-B21-04). Every interior claim about her after `V01` is therefore an inference, and this model labels it as one or leaves it out. Where she states a reason in speech, the model records it as her stated reason, not as a verified cause.
> - **Authority.** The Japanese source text governs. The literary authority is the revised v2.0 monograph, [`MAKEINE_SHIKIYA_YUMEKO_NOVEL_V09_CHARACTER_MONOGRAPH.md`](../characters/shikiya-yumeko/MAKEINE_SHIKIYA_YUMEKO_NOVEL_V09_CHARACTER_MONOGRAPH.md), whose acceptance is recorded. Where this model and the monograph differ, the model follows the source and notes the difference (§12.2).
> - **Not literary evidence.** This is a derived, conditional reconstruction. Generated dialogue and predictions never feed back into readings, ledgers or monographs.
> - **Rule status.** Every rule is `OBSERVED` or `CANDIDATE_POLICY`. None is `PROMOTED_POLICY` (RC-ADJ-B20-08).
> - **Validation.** Version 2.0 has been validated, after it was written, in a separate record by a fresh validator who did not build this model: [`MAKEINE_SHIKIYA_YUMEKO_NOVEL_V09_VALIDATION_RECORD_V2.md`](MAKEINE_SHIKIYA_YUMEKO_NOVEL_V09_VALIDATION_RECORD_V2.md). Its conclusion is `PASS_WITH_BOUND`. The bound, in words: retrospective support for predicting her observable conduct and written Japanese register at `D1`–`D2`, in school-world and ordinary-life situations (council business, school routine, leisure, a family-business workplace), with Nukumizu, Koto, Tiara, Kaju and unfamiliar juniors, for states from `V01` to `V08_5`. Not covered: heat and cold (SY-R01), comic teasing (SY-R04) and arranged returns (SY-R05), which were untested; the post-retirement bonus-story register and the `V09` fireworks; counterfactual use (`D3`) beyond rule-internal consistency; and inner states, romantic intent and `V09` matters, on which the model abstains. All support is retrospective fit by a validator of the same model family and weighs below a prospective test. The record's three conditions concern its defects DEF-1 to DEF-3, which are now applied (§13.3); its frozen tests do not cover those changes. The validation records of version 1.0 contained no out-of-sample test: they show internal coverage and consistency only, at most a retrospective consistency check (RC-ADJ-B20-08). Any test of this model against passages it was built from is retrospective.
> - **Content boundary (coordinator decisions D-04, D-04a, D-07, D-08).** Shikiya and almost everyone she deals with are high-school students. The model gives no body or clothing detail, uses no innuendo vocabulary and quotes no innuendo lines. Comic set pieces and embedded fiction are described by their function. Physical acts are stated as narrated (who, where, locator), never characterised or ranked. The model does not reason about the origin or owner of any mark.
> - **Locators** are in repository form, `KEY [sNNN:pNNNN]`, converted from the reconciliation reading copies through the locator crosswalk, never by arithmetic.

---

## 1. Subject, Boundary and Evidence Contract

### 1.1 Subject and boundary

| Field | Specification |
| :--- | :--- |
| **Subject** | Shikiya Yumeko (`志喜屋 夢子`), `MK-SUBJ-SHIKIYA-YUMEKO`. Cover name in the `V07` bridal-fair role-play: `吉田夢子`, opposite Nukumizu Kazuhiko's `新橋和彦` (`V07 [s025:p0583]`). The male secretary `志喜屋夢路` in Tsukinoki Koto's spoof story (`V04 [s036:p0123]`) is in-world fiction and is excluded from her biography. |
| **Modelled state** | `Shikiya Yumeko@BW_V09`: a third-year in Class 3-E (`V08 [s033:p0117]`); former student-council secretary after the `V08` election (`元生徒会書記`, `BW_V08_5 [s002:p0253]`; `元生徒会役員`, `V09 [s035:p0025]`; `前生徒会役員`, `BW_V09 [s002:p0201]`). |
| **Witness scope** | Frozen `MK-NOVEL-RUN-01` (`V01`–`V09`, `V08_5`, `SSS`, `BW_V07`, `BW_V08`, `BW_V08_5`, `BW_ARTWORKS`, `BW_V09`). She is named in fifteen of the sixteen units; in `BW_V08` only in one passing comparison (`BW_V08 [s002:p0116]`); a search of `BW_V07` for `志喜屋` and for `夢子` returns no hits. |
| **State windows after `V08`** | Her last weeks inside the boundary rest on `V08_5` (two scenes, one told through Yakishio Lemon and one through Nukumizu Kaju), the `V09` fireworks, and three bonus stories in a broad comic register (`BW_V08_5`, `BW_ARTWORKS`, `BW_V09`). A rival design, a model indexed to her `V04`–`V08` state, would rest on denser main-line evidence. |
| **Declared uses** | (1) explaining attested conduct (`D0`); (2) predicting observable responses in close or novel school-world situations (`D1`–`D2`); (3) generating written Japanese dialogue, judged separately for decision fidelity and register fidelity; (4) counterfactual use (`D3`) only under an explicit scenario contract (§9.2). |
| **Excluded evidence** | Anime and performed voice; the withheld Official Anime Guide; manga; audio dramas; post-boundary releases; content withdrawn under D-04, D-04a, D-07 and D-08. |

### 1.2 Channels and evidence classes

Each observation is typed by route: `DS` (her direct speech), `DB` (conduct narrated on page), `NI` (narrated interiority, `V01` only), `RB` (another character's report), `NP` (a narrator's construal, usually Nukumizu's first-person narration), `INF` (inference across observations). Performance evidence is excluded.

1. **The `V01` focal passage (`V01 [s033:p0001]`–`p0034`; RC-ADJ-B10-02).** The narration is the narrator's, with Shikiya as focal observer. A junior-high volunteer (Kaju, not yet named to her) seems to give boys larger portions (`V01 [s033:p0009]`); Shikiya picks up a boy's plate and smiles involuntarily (`V01 [s033:p0010]`). The next lines, of which the first opens with `……`, may render her realisation in free indirect style: the portions are equal, and the girls' plates are shaped to look smaller (`V01 [s033:p0011]`–`p0012`). She says `「君……よく働く……」` (`V01 [s033:p0014]`). To Kaju's muttered reaction she answers `「……え……なに……？」` (`V01 [s033:p0017]`); whether she heard it is unestablished. The passage ends with Hibari beckoning from a table (`V01 [s033:p0026]`) and draws no link between Kaju and Hibari. It shows quick perception through what she does. It does not show that her inner thought is fluent or free of ellipsis, and no rule here depends on such a contrast.
2. **After `V01` (RC-ADJ-B21-04).** Her central self-account (`V04 [s028:p0112]`–`p0118`) is speech inside Koto's focal section. Everything else reaches the reader as her speech and conduct, mostly through Nukumizu's narration, and occasionally through sections focalised on Koto, Kaju, Yakishio or Koikawa Tsukushi, or told in the third person.
3. **What the channels give (RC-ADJ-B14-11, in plain words).** What she chooses is nearly always shown directly in her speech or action. Why she chooses it is stated in her own speech or shown in her action about half the time; the `V01` passage adds a little, and only perception and evaluation; the rest is other people's inference or is not stated. The `V01` passage gives no motive for any later decision. This is why the rules predict response families and leave motives open.

---

## 2. Evidence Retrieval Map

| Layer | Primary sources | Ledger anchors |
| :--- | :--- | :--- |
| Literary portrait (v2.0) | [`MAKEINE_SHIKIYA_YUMEKO_NOVEL_V09_CHARACTER_MONOGRAPH.md`](../characters/shikiya-yumeko/MAKEINE_SHIKIYA_YUMEKO_NOVEL_V09_CHARACTER_MONOGRAPH.md) | [`MAKEINE_CHARACTER_STATE_LEDGER.md`](../ledgers/MAKEINE_CHARACTER_STATE_LEDGER.md) (`MK-SUBJ-SHIKIYA-YUMEKO`) |
| `V01`–`V03`: focal passage, council work, help for the Literature Club | [`MAKEINE_V01_DEEP_READING.md`](../readings/novel/MAKEINE_V01_DEEP_READING.md); [`MAKEINE_V02_DEEP_READING.md`](../readings/novel/MAKEINE_V02_DEEP_READING.md); [`MAKEINE_V03_DEEP_READING.md`](../readings/novel/MAKEINE_V03_DEEP_READING.md) | `MK-EV-000020`, `MK-NL-0011` |
| `V04`: report-card plan, Koto, Christmas Eve, the gym | [`MAKEINE_V04_DEEP_READING.md`](../readings/novel/MAKEINE_V04_DEEP_READING.md) | `MK-REL-041`–`044`, `MK-NL-0050` |
| `V05`–`V07`, `SSS` | [`MAKEINE_V05_DEEP_READING.md`](../readings/novel/MAKEINE_V05_DEEP_READING.md); [`MAKEINE_V06_DEEP_READING.md`](../readings/novel/MAKEINE_V06_DEEP_READING.md); [`MAKEINE_SSS_DEEP_READING.md`](../readings/novel/MAKEINE_SSS_DEEP_READING.md); [`MAKEINE_V07_DEEP_READING.md`](../readings/novel/MAKEINE_V07_DEEP_READING.md) | `MK-REL-082`, `MK-REL-090` |
| `V08`: café, June 20, the speech, retirement | [`MAKEINE_V08_DEEP_READING.md`](../readings/novel/MAKEINE_V08_DEEP_READING.md); [`MAKEINE_BW_V08_DEEP_READING.md`](../readings/novel/MAKEINE_BW_V08_DEEP_READING.md) | `MK-REL-106`, `108`, `109`; `MK-NL-0117` |
| `V08_5`–`BW_V09` | [`MAKEINE_V08_5_DEEP_READING.md`](../readings/novel/MAKEINE_V08_5_DEEP_READING.md); [`MAKEINE_BW_V08_5_DEEP_READING.md`](../readings/novel/MAKEINE_BW_V08_5_DEEP_READING.md); [`MAKEINE_BW_ARTWORKS_DEEP_READING.md`](../readings/novel/MAKEINE_BW_ARTWORKS_DEEP_READING.md); [`MAKEINE_V09_DEEP_READING.md`](../readings/novel/MAKEINE_V09_DEEP_READING.md); [`MAKEINE_BW_V09_DEEP_READING.md`](../readings/novel/MAKEINE_BW_V09_DEEP_READING.md) | `MK-REL-120`, `126`, `129`, `138`, `142`; `MK-NL-0130`, `0138`, `0149` |
| Reconciliation adjudications applied | Japanese source text re-read for each change | RC-ADJ-B06-06, B10-01, B10-02, B10-04, B10-05, B10-06, B10-07 (as amended), B10-08, B14-11, B21-04, B22-04, B22-06, B20-08; also B03-04, B06-04, B10-03 (as amended), B17-05, B20-01, B20-02, B20-03, B22-01, B22-03 |

The predecessor's ledger anchors `MK-CL-000049`, `MK-CL-000151` and `MK-CL-000160` are not used as authority here: the first stated a "sealed" non-romantic Tamaki reading that the text leaves open (§6), and the other two framed the `BW_V08_5` and `V09` scenes in terms this model does not carry (§9.3).

---

## 3. Observable Patterns, States and Situational Deltas

### 3.1 Recurrent observable patterns

| Pattern | Recurrence | Limit or counterexample |
| :--- | :--- | :--- |
| **1. Quick perception shown in action** | Sees through the portioning (`V01 [s033:p0009]`–`p0012`); finds a stray hair on Nukumizu and apologises (`V02 [s037:p0130]`–`p0134`); knows Basori Tiara's grades and steers the report-card plan (`V04 [s014:p0219]`–`p0228`); remarks on Kaju's likeness to her brother (`V05 [s003:p0038]`) | In some scenes she acts on a surface answer and leaves (`V04 [s034:p0132]`–`p0136`; `V06 [s033:p0221]`–`p0229`); what she made of the answer is not stated |
| **2. Segmented speech; effortful deliberate smiling** | Lines cut by `……` across all units (§8.2). She says she cannot laugh or smile (`V04 [s028:p0112]`); she tries a deliberate smile and cancels it (`V04 [s030:p0002]`–`p0005`) | Involuntary smiles occur (`V01 [s033:p0010]`); Koto says her feelings show (`V04 [s028:p0132]`); Nukumizu tells her she smiles in atmosphere (`V04 [s030:p0016]`–`p0020`). Incapacity is not established (RC-ADJ-B10-01) |
| **3. Low baseline effort, targeted intervention** | Leaves routine energy to others; acts at chosen points: speaks for Komari Chika (`V03 [s036:p0545]`), proposes the report-card plan (`V04 [s012:p0393]`), summons Tiara (`V08 [s015:p0181]`), takes the podium (`V08 [s033:p0114]`–`p0117`) | Execution can overrun (`V08 [s033:p0166]`–`p0174`) |
| **4. Comic teasing, with stops** | Teasing of flusterable juniors, mostly Tiara, recorded here only at a functional level (`V03 [s030:p0192]`; `BW_ARTWORKS [s002:p0022]`; `BW_V09 [s002:p0205]`–`p0209`) | Stops when a privacy cue appears or a third party arrives (`V02 [s037:p0130]`–`p0133`; `V08_5 [s023:p0141]`–`p0148`); stops her hand before Nukumizu's face (`V08 [s031:p0072]`–`p0073`) |
| **5. Leaving after a check, and claiming** | Leaves or falls silent after a warning or denial (`V04 [s022:p0152]`; `V04 [s034:p0136]`–`p0137`; `V06 [s033:p0229]`) | Turns at once to play or reopens contact later (`V04 [s034:p0147]`–`p0151`; `V05 [s002:p1716]`–`p1720`; `V09 [s035:p0043]`–`p0046`). No single rule predicts which |
| **6. Practical competence** | Plants and the family garden center (`SSS [s076:p0044]`; `V08_5 [s028:p0058]`–`p0062`); board games (`V04 [s012:p0294]`–`p0297`; `V08 [s015:p0105]`); practising buses, trains and a bicycle (`V08 [s031:p0020]`–`p0056`) | Taxis and family pickup continue (`V08 [s031:p0022]`–`p0023`; `V08_5 [s023:p0150]`) |

### 3.2 Time-indexed states

| State | Story time | `valid_from` → `valid_until` | Change tags | Observable architecture |
| :--- | :--- | :--- | :--- | :--- |
| **S0 — revealed background** | before `V01`; disclosed in `V04`, `V08`, `V08_5` | before `V01` → `V01 [s016:p0063]` | `REVEALED_NOT_NEW` | Family wealth and the parents' garden-center company (`V04 [s012:p0297]`; `V08_5 [s028:p0006]`). First-year attachment to Koto. The clubroom incident with Tamaki Shintarou, known from his report (`V04 [s027:p0333]`–`p0341`) and her account to Koto (`V04 [s028:p0092]`–`p0101`); asked whether she liked him, she says she does not know (`V04 [s028:p0085]`). The bond with Koto was broken for about a year (`一年越しの答え`, `V04 [s028:p0093]`). She recruited Tiara after Sakurai Hiroto pointed her out (`V08 [s033:p0161]`). |
| **S1 — second-year secretary** | second-year July to mid-December | `V01 [s016:p0063]` → `V04 [s022:p0086]` | `ROLE` · `CONTEXT` | Council work (`V01 [s022:p0356]`); the `V01` focal passage; the `V02` heat episode (`V02 [s014:p0208]`–`[s016:p0030]`); help for Koto's club juniors (`V03 [s014:p0015]`–`p0038`); the report-card plan (`V04 [s012:p0369]`–`p0395`). |
| **S2 — Christmas Eve** | December 20–25 (second year) | `V04 [s022:p0086]` → `V04 [s034:p0151]` | `RELATIONSHIP` · `KNOWLEDGE` | Koto's warning and her departure (`V04 [s022:p0086]`–`p0152`); her request under the eaves (`V04 [s022:p0183]`); the reconciliation in Koto's focal section (`V04 [s028:p0083]`–`p0161`); the café smile (`V04 [s030:p0002]`); the gym question and `間違えた` (`V04 [s034:p0128]`–`p0136`). |
| **S3 — small initiatives** | January–May (second year into third) | `V05 [s002:p1704]` → `V07 [s025:p0758]` | `RELATIONSHIP` · `CONTEXT` | Photo and selfie (`V05 [s002:p1704]`–`p1720`); the two-player game plan, proposed aloud by Nukumizu after her cue (`V05 [s003:p0017]`–`p0028`; RC-ADJ-B20-03); Koto's graduation (`V06 [s022:p0054]`–`p0062`); the night beach (`V06 [s033:p0199]`–`p0240`); the role-play chapel (`V07 [s025:p0729]`–`p0758`). |
| **S4 — third-year retirement** | late May to June 21 (third year) | `V08 [s015:p0101]` → `V08 [s036:p0074]` | `ROLE` (retiring) · `RESOURCE` (transit practice) · `RELATIONSHIP` | The café with Tiara summoned (`V08 [s015:p0101]`–`p0183`); June 20 (`V08 [s031:p0017]`–`p0125`); the support speech (`V08 [s033:p0114]`–`p0182`); retirement with Hibari (`V08 [s036:p0011]`–`p0074`). |
| **S5 — `Shikiya Yumeko@BW_V09` (modelled state)** | late June to late July (third year) | `V08 [s036:p0074]` → `BW_V09` boundary | `ROLE` (former officer) · `CONTEXT` · `UNRESOLVED` | The heat episode with Yakishio (`V08_5 [s023:p0101]`–`p0151`); the garden center with Kaju (`V08_5 [s028:p0024]`–`p0062`); return visits to the council room in bonus stories (`BW_ARTWORKS [s002:p0022]`–`p0068`; `BW_V09 [s002:p0200]`–`p0209`); the `V09` fireworks (`V09 [s035:p0025]`–`p0061`). Open items in §9.3. |

Story time uses school years; the text fixes no calendar year (RC-ADJ-B19-10).

### 3.3 Situational deltas

- **Heat and cold.** Heat brings collapse (`V02 [s014:p0208]`–`[s016:p0030]`; `V08_5 [s023:p0103]`); cold weather slows her (`V03 [s012:p0030]`–`p0031`; `V04 [s012:p0284]`–`p0292`). The "below 12°C" threshold is Nukumizu's mock field-notebook joke (`V04 [s012:p0277]`–`p0281`), not a measurement; no exact threshold is attested (RC-ADJ-B14-11).
- **Bonus-story register.** `BW_V08_5`, `BW_ARTWORKS` and `BW_V09` place her in broad farce. They are canonical, but they are weighted below main-line scenes as evidence of conduct and given no weight as evidence of inner life.
- **Task activation.** Given a concrete task (garden center, the `V08` speech, the `V04` plan), drift gives way to short, decisive action.
- **Being seen herself.** When she is the one looked at or talked about (without her contacts on the night beach, `V06 [s033:p0206]`; asking Kaju what her brother says, `V08_5 [s028:p0048]`–`p0049`), her conduct is reticent: averted eyes, short questions.

---

## 4. Observed Precedence and Knowledge Seal

### 4.1 Observed precedence among response families

This replaces version 1.0's motive-based priority stack. It records which observable response has prevailed when contexts overlap. It does not say why.

1. **A turning point for a junior, club or council she has backed** has displaced low-effort drift in `V03`, `V04` and `V08` (SY-R02). Her stated reasons, where given: `「だって、月之木先輩……君たち……可愛がってる……から？」` (`V03 [s014:p0038]`); `「二人とも……可愛い……あんまりバチバチするの……ヤダ……」` (`V08 [s036:p0017]`).
   - **1a.** A backed junior's turning point has prevailed over Hibari's signal to stop (`V08 [s033:p0123]`–`p0124`); one instance (SY-R02; SY-R10).
2. **A third party's arrival or a privacy cue** has ended comic teasing (SY-R04).
3. **Balance toward a rival junior** has accompanied advocacy: she closes the `V08` speech even-handedly and apologises to Sakurai for his loss (`V08 [s033:p0180]`–`p0182`; `V08 [s036:p0019]`–`p0021`).
4. **Default leisure** (board games, plants, peach drinks) fills low-stakes time (§7.1).

### 4.2 Knowledge seal at `BW_V09`

Constraints on what generated conduct may presuppose she knows. These are about information available to her, not about inner states.

- She is not shown to learn of Tiara's `V08` declaration to Nukumizu, the only sincere explicit declaration of love addressed to him in the corpus (RC-ADJ-B22-01). Her earlier conduct (`V04 [s034:p0147]`–`p0151`; `V05 [s002:p1704]`) is compatible with awareness of Tiara's interest in him; what she knows is not stated.
- She does not hear Nukumizu's unvoiced wish at the fireworks (`V09 [s035:p0060]`).
- She is not present when Kaju notices the mark on her brother's neck (`V09 [s039:p0049]`–`p0054`). Her knowledge of the mark is not shown (RC-ADJ-B06-06).
- Kaju's revised "bride candidates" map is Kaju's belief in Kaju's focal narration (`V08_5 [s028:p0054]`–`p0055`), not shown to her.
- Yanami Anna's claim about the council (`V08 [s040:p0274]`) is not shown to reach her.
- She is not shown to learn of Hibari's admission to Sakurai in `V09` (`V09 [s037:p0252]`) or of Komari's plan to leave for Tokyo (`V08_5 [s034:p0173]`).
- She does know that Nukumizu never learned what passed between her and Koto on Christmas Eve: she answers his question with `「……秘密」` (`V04 [s030:p0054]`), and his narration says he has no way of knowing (`V04 [s030:p0040]`).

---

## 5. Conditional Decision Policies (11 rules)

Each rule reads: trigger and state → likely observable response family, with conditions, support, counterevidence, an alternative explanation and a falsifier. Confidence is `HIGH` only for observable response families with repeated main-line support; rules that rest on another character's report or on a joke-framed observation are at most `MODERATE` (RC-ADJ-B14-11). Every rule abstains on motive.

### SY-R01 — Heat and cold: slowing, collapse, accepting care
- **Status:** `CANDIDATE_POLICY` | **Confidence:** `MODERATE` | **Distance:** `D0`–`D2`
- **Rule:** Outdoor heat, or cold weather outdoors → she slows, sits or collapses, speaks in shorter fragments, and accepts practical care (a drink, being carried) without refusing it; she recovers once helped.
- **Conditions:** observed outdoors with a helper present. Indoors, two comic beats fit the same family: exhaustion after climbing stairs, with help accepted (`V04 [s020:p0063]`–`p0066`), and tiredness attributed by the narrator during a council visit (`V01 [s016:p0072]`); the rule's "outdoors" is narrow rather than wrong. When a third party arrives during the care, she climbs down and leaves (`V08_5 [s023:p0141]`–`p0151`). No exact temperature is attested.
- **Support:** `V02 [s014:p0208]`–`[s016:p0030]` (heat, recovers with Nukumizu's help); `V03 [s012:p0030]`–`p0031` (cold); `V04 [s012:p0284]`–`p0292` (sits in the sun until he brings a hot milk tea); `V08_5 [s023:p0101]`–`p0151` (heat; Yakishio carries her; a scene told through Yakishio, without Nukumizu).
- **Counterevidence:** the "below 12°C" figure is Nukumizu's notebook joke (`V04 [s012:p0277]`–`p0281`); recovery is quick once warmed (`V04 [s012:p0292]`).
- **Alternative explanation:** some of the drift is comic exaggeration in Nukumizu's narration (the notebook framing, `V04 [s012:p0277]`); this does not cover the heat episode in a section without him (`V08_5 [s023:p0101]`–`p0103`).
- **Falsifier:** an outdoor heat scene in which she shows no slowing and turns down offered help; compare `V08_5 [s023:p0103]`.
- **Abstain on:** thresholds; whether she exaggerates.

### SY-R02 — Targeted intervention at a turning point
- **Status:** `CANDIDATE_POLICY` | **Confidence:** `MODERATE` | **Distance:** `D0`–`D2`
- **Rule:** A club, council matter or junior she has repeatedly backed (Koto's club juniors, Tiara, the council) reaches a turning point she can affect → she drops low-effort drift and takes one short, decisive step: a plan put in few words, a summons, a substitute speech, speaking for someone who freezes. Afterward she credits others and closes even-handedly.
- **Conditions:** after the `V08` election she holds no office; post-retirement interventions are untested in the main line.
- **Support:** `V03 [s036:p0545]` (speaks for Komari); `V04 [s012:p0393]`–`p0395` and `V04 [s014:p0219]`–`p0228` (proposes and steers the report-card plan; RC-ADJ-B10-03 as amended); `V08 [s015:p0181]` (summons Tiara); `V08 [s033:p0114]`–`p0117` (takes the podium, `「３年Ｅ組……志喜屋夢子……選手……交代……」`); `V08 [s033:p0123]`–`p0124` (continues when Hibari, from the opposite wing, shakes her head and beckons her off); `V08 [s033:p0161]` (credits Sakurai with discovering Tiara); `V08 [s033:p0180]`–`p0182` (asks everyone to think before voting).
- **Counterevidence:** her praise overruns into remarks that embarrass Tiara (`V08 [s033:p0166]`–`p0174`; not restated, D-04a); asked whether she foresaw the report-card find, she evades (`V04 [s014:p0232]`–`p0240`).
- **Alternative explanation:** matchmaking for Tiara and Nukumizu (the `V04` plan; the `V08` café summons) rather than protection; council duty; play. Her stated reasons are given in §4.1 and are not verified causes. The narration gives no cause for the lighting failure during the speech and does not say that she controlled it (`V08 [s033:p0118]`–`p0119`; RC-ADJ-B10-06); the school newspaper's claim that Nukumizu orchestrated the intrusion is called a false rumour (`V08 [s040:p0102]`).
- **Falsifier:** when Tiara or the council faces a turning point she is placed to affect, as in `V08 [s033:p0114]`, she stays idle without a stated reason.
- **Abstain on:** her motive beyond what she says; the cause of the vote.

### SY-R03 — After a warning, refusal or denial: leaving, or reopening
- **Status:** `OBSERVED` | **Confidence:** `LOW` | **Distance:** `D0`–`D1`
- **Rule:** After a warning, refusal or denial from someone she has approached, she has either (a) left or fallen silent in short plain speech, or (b) turned at once to play, or reopened contact later on her own initiative. The text does not let the model predict which.
- **Conditions:** (a) has followed direct, face-to-face checks; (b) has followed in the same scene (`V04` gym) and across volumes.
- **Support:** (a) `V04 [s022:p0152]` (`「おうち……帰る……」` after Koto's warning); `V04 [s034:p0136]`–`p0137` (`「……そっか……間違えた……」`, then silence); `V06 [s033:p0229]` (says she will go home). (b) `V04 [s034:p0147]`–`p0151` (turns to tease Tiara); `V05 [s002:p1716]`–`p1720` (photo and selfie); `V08 [s031:p0118]`–`p0125` (a light punch and a parting word); `V09 [s035:p0043]`–`p0046` (states that she was not invited and is dissatisfied).
- **Counterevidence:** the pattern is mixed by construction; each branch is a counterexample to the other.
- **Alternative explanation:** `間違えた` is best read as a misjudgment of his intent, with misattribution of whose feelings were in play, a mis-said line, an imitated script, a staged prompt for Tiara, masked disappointment and a comic beat all open (RC-ADJ-B10-04). The `V08` parting word was faint and nearly drowned by traffic; the reader knows only that Nukumizu heard `──女の敵` (`V08 [s031:p0122]`–`p0125`; RC-ADJ-B10-05). Nukumizu's step back at the crossing comes right after the truck rescue, with a practical reason in the narration, the green light (`V08 [s031:p0112]`–`p0113`; RC-ADJ-B10-07). Tiara's remark that Shikiya habitually gives up what she values (`V08 [s033:p0142]`–`p0149`) is Tiara's report, with mixed support; it is not used as a trigger (RC-ADJ-B10-06).
- **Falsifier:** after a direct refusal she argues at length to reverse it, or cuts the person off for good; compare `V04 [s034:p0136]` and `V05 [s002:p1716]`.
- **Abstain on:** what she feels at the moment of refusal.

### SY-R04 — Comic teasing, stopped by a third party or a privacy cue
- **Status:** `CANDIDATE_POLICY` | **Confidence:** `MODERATE` | **Distance:** `D0`–`D1`
- **Rule:** In comic scenes with a junior who is easily flustered (mostly Tiara), she teases in deadpan lines and play, recorded here only by function. When a third party arrives, a privacy cue appears, or the target withdraws, she stops, apologises or climbs down, without protest.
- **Conditions:** most instances are in bonus stories or comic beats; generated scenes stay at the level of function (D-04a).
- **Support:** `V03 [s030:p0192]` (`チョロ可愛い`); `BW_ARTWORKS [s002:p0022]` (a teasing line); `BW_ARTWORKS [s002:p0058]`–`p0059` (a prank proposal aimed at Tiara, which Nukumizu declines); `BW_V09 [s002:p0205]`–`p0209`; `V08_5 [s023:p0101]`–`p0137` (teasing while Yakishio carries her). Stops: `V02 [s037:p0130]`–`p0133` (apologises and withdraws after the stray-hair discovery); `V08_5 [s023:p0141]`–`p0148` (climbs down when Yakishio's younger sister Nagi arrives, with `「教育上……いくない……」`; the remark answers Nagi's arrival and is not a spontaneous self-check); `V08 [s031:p0072]`–`p0073` (stops her hand before his face).
- **Counterevidence:** in the `BW_V08_5` scene with Koikawa (`BW_V08_5 [s002:p0251]`–`p0282`) the scene cuts before anything is narrated; this model draws no rule from it and does not characterise it.
- **Alternative explanation:** play as plain affection; the farce register of the bonus stories; habit. No motive is assigned (D-04a).
- **Falsifier:** in a main-line scene she continues after a third party arrives or the target withdraws; compare `V08_5 [s023:p0147]`.
- **Abstain on:** any motive for the teasing.

### SY-R05 — An arrangement labelled as a return
- **Status:** `OBSERVED` | **Confidence:** `LOW` | **Distance:** `D0`–`D1`
- **Rule:** After Nukumizu arranged the Christmas Eve meeting (`V04 [s027:p0313]`–`p0326`), she later set up a meeting that brought Tiara to him and sent a two-word label for it rather than speaking thanks. One instance.
- **Conditions:** a written channel; minimal wording (§8.3, mode 6).
- **Support:** `V08 [s015:p0181]` (`「私が……呼びだしたから……」`); `V08 [s017:p0021]` (`──クリスマスのお返し`).
- **Counterevidence:** that the message repays the Christmas Eve meeting is Nukumizu's reading (`V08 [s017:p0023]`–`p0024`). Whether the `V08` café meeting fulfils the `V05` two-player plan is unstated (RC-ADJ-B20-03); the plan was not followed up in `V06`–`V07` (RC-ADJ-B20-02). The handkerchief she left with him never recurs (`V02 [s037:p0137]`; RC-ADJ-B20-01).
- **Alternative explanation:** matchmaking for Tiara, consistent with the `V04` plan (`V04 [s012:p0369]`); the label as a joke.
- **Falsifier:** after notable help she gives an extended spoken thanks and arranges nothing; compare `V08 [s017:p0021]`.
- **Abstain on:** whether she keeps any account of favours.

### SY-R06 — Literal questions and concrete trials
- **Status:** `CANDIDATE_POLICY` | **Confidence:** `MODERATE` | **Distance:** `D0`–`D2`
- **Rule:** When talk turns to feelings or relationships that concern her, she asks a short literal question or tries something concrete, rather than discussing feelings in the abstract.
- **Conditions:** her one description of this method is in Koto's focal section; treating imitation as a general method is an interpretation.
- **Support:** `V04 [s028:p0099]`–`p0101` (she thought liking the person Koto liked would let her understand Koto); `V04 [s028:p0140]`–`p0147` (copies Koto's smile; proposes a finger heart); `V04 [s030:p0002]` (`「笑って……みた……」`); `V04 [s034:p0128]` (`「君は私と……付き合いたいの……？」`); `V06 [s033:p0216]` (asks whether he likes Yakishio); `V07 [s025:p0730]` and `V07 [s025:p0739]` (the literal question in the role-play chapel, dropped at his answer about registration: `「行政には……勝てない……」`); `V08_5 [s028:p0048]`–`p0049` (asks Kaju what her brother says about her).
- **Counterevidence:** she can name a state plainly: `「それは分かる……けど……不満……」` (`V09 [s035:p0046]`); `「私……まだ子供だよ……？」` (`V08 [s031:p0071]`); `「私……構いすぎて……嫌われた……」` (`V08 [s015:p0152]`).
- **Alternative explanation:** literal questions as deadpan comedy or teasing; the chapel question as part of the role-play.
- **Falsifier:** she gives an extended, abstract spoken analysis of her own feelings; compare the short, segmented self-account at `V04 [s028:p0112]`–`p0118`.
- **Abstain on:** what the questions are meant to find out.

### SY-R07 — Private moments with Nukumizu
- **Status:** `CANDIDATE_POLICY` | **Confidence:** `MODERATE` | **Distance:** `D0`–`D2`
- **Rule:** Alone or nearly alone with Nukumizu → literal questions, small claims on his time, closeness as narrated, and plain complaint when left out. She stops short of any declaration, stops before touching his face, and in `V08` ties her requests to Tiara's interests.
- **Conditions:** with third parties present, she brings or returns to them (`V08 [s015:p0181]`; `V09 [s035:p0058]`). The one question about his view of her is put to Kaju, not to him (`V08_5 [s028:p0048]`–`p0049`). Address follows SY-R11.
- **Support:** `V04 [s034:p0123]`–`p0128`; `V05 [s002:p1716]`–`p1720` (leans against him for the selfie and sends it to him); `V06 [s033:p0216]`–`p0229`; `V07 [s025:p0729]`–`p0739` (removes his earpiece and keeps it, cutting off Yanami's radio commentary); `V08 [s015:p0108]` and `V08 [s015:p0183]` (chooses the café; `「私と遊ぶの……イヤ……？」`); `V08 [s031:p0069]`–`p0073`; `V08 [s031:p0094]` (asks him to make Tiara win); `V09 [s035:p0038]`–`p0047` (asks whom he came with, says she was not invited, and leans on his shoulder, as narrated).
- **Counterevidence:** she leaves after his answer on the beach (`V06 [s033:p0229]`); her outings with him in `V08_5` are known only from her report to Kaju (`V08_5 [s028:p0037]`–`p0044`).
- **Alternative explanation:** a romantic reading draws on `V04`, `V05`–`V06`, `V08_5` and `V09`; rival readings remain open: playful senior teasing, curiosity or testing, and wingwoman conduct for Tiara (the `V04` plan, the `V08` café, the `V08` speech). His responses to her initiated contact are freezing, passivity, partial withdrawal or deflection in the scenes checked (RC-ADJ-B10-07).
- **Falsifier:** in an ordinary school scene she declares feelings or demands that he keep away from Tiara or Yanami; compare `V09 [s035:p0043]`–`p0046`, complaint without demand.
- **Abstain on:** romantic intent; the `V09` mark (§9.3).

### SY-R08 — One short probe, then deference
- **Status:** `CANDIDATE_POLICY` | **Confidence:** `MODERATE` | **Distance:** `D0`–`D2`
- **Rule:** When she notices something a companion has not said, she makes one short remark or asks one short question, and accepts the reply or a cutoff without pressing.
- **Conditions:** private or small-group settings. The one-probe pattern concerns things a companion has left unsaid; in a council inquiry she asks a run of short literal questions (`V01 [s016:p0071]`–`p0083`), which this rule does not cover.
- **Support:** `V02 [s037:p0130]`–`p0134` (the stray hair; she apologises); `V05 [s003:p0038]` (the likeness remark); `V06 [s033:p0216]`–`p0229` (asks about Yakishio, then leaves after his answer); `V08 [s036:p0027]`–`p0030` (redirects Hibari with `「そっちじゃ……なくて……」` and accepts `「とうの昔にすんだ話だ」`; the referent is unstated).
- **Counterevidence:** in public advocacy she discloses Sakurai's part in recruiting Tiara (`V08 [s033:p0161]`) and personal remarks about Tiara (`V08 [s033:p0166]`–`p0174`; not restated, D-04a).
- **Alternative explanation:** teasing or idle curiosity rather than concern. Whether she heard Kaju's muttered reaction in `V01` is unestablished (`V01 [s033:p0017]`; RC-ADJ-B10-02), so `V01` is not used as support for tact.
- **Falsifier:** after a cutoff like Hibari's (`V08 [s036:p0030]`) she keeps pressing or repeats the matter to others.
- **Abstain on:** what she inferred.

### SY-R09 — Practical competence; transit practice alongside old arrangements
- **Status:** `CANDIDATE_POLICY` | **Confidence:** `MODERATE` | **Distance:** `D0`–`D2`
- **Rule:** In plant work, garden-center tasks and board games she acts calmly and competently and answers practical questions in short segmented lines. For transport she practises buses, trains and a bicycle while still using taxis and family pickup.
- **Conditions:** when the talk turns to herself, she becomes reticent (`V08_5 [s028:p0048]`–`p0049`). Her reason for helping at the family business is unstated (RC-ADJ-B04-07).
- **Support:** `SSS [s076:p0044]` (`「雑草なんて……植物は……ないんだよ……？」`); `V08 [s033:p0135]`–`p0138` (her first-year flowerbed); `V08_5 [s028:p0015]`; `V08_5 [s028:p0052]`; `V08_5 [s028:p0058]`–`p0062`; `V08_5 [s028:p0067]`–`p0069`; `V04 [s012:p0294]`–`p0297`; `V08 [s031:p0020]`–`p0025`; `V08 [s031:p0053]`–`p0056` (`「できること……少しずつ増えて……楽しい……」`).
- **Counterevidence:** `V08 [s031:p0022]`–`p0023` (family pickup; avoids buses); `V08_5 [s023:p0150]` (calls a taxi); `V04 [s027:p0316]` (taxi on Christmas Eve).
- **Alternative explanation:** the garden-center competence is shown only in a Kaju-focal section and could be a family-business routine rather than broad skill; the narration does not settle it.
- **Falsifier:** in a garden or practical task she cannot act and defers wholly to others; compare `V08_5 [s028:p0058]`–`p0062`.
- **Abstain on:** post-graduation plans.

### SY-R10 — Closeness with Koto and Hibari; accepting their limits
- **Status:** `OBSERVED` | **Confidence:** `MODERATE` | **Distance:** `D0`–`D1`
- **Rule:** With Koto (after `V04`) and Hibari (at retirement) she makes plain requests for company or closeness; when either sets a limit, she accepts it with at most a short protest.
- **Conditions:** only these two cases are attested. The attested acceptances are of limits on her own requests (company, visits, the request at `V08 [s036:p0072]`–`p0073`). The one Hibari check during an intervention for a junior she has backed was not accepted (`V08 [s033:p0123]`–`p0124`).
- **Support:** `V04 [s028:p0159]` (she kisses Koto, as narrated in Koto's focal section; no characterisation, D-04a); `V04 [s028:p0194]` (`「お魚食べたい……」`); `V06 [s022:p0054]`–`p0062` (proposes staying with Koto in Nagoya; Koto offers to book her a hotel; `「……いけず」`); `V08 [s036:p0054]` (a playful personal question to Hibari); `V08 [s036:p0072]`–`p0073` (asks whether she may kiss Hibari's cheek; Hibari declines, `「ダメだ。いざというときにとっておけ」`).
- **Counterevidence:** before Christmas Eve, Koto's warning sends her away (`V04 [s022:p0086]`–`p0152`); during the `V08` speech she ignores Hibari's signal to come off (`V08 [s033:p0123]`–`p0124`).
- **Alternative explanation:** parting rituals or play rather than any particular kind of attachment; the text does not say, and the model assigns no type.
- **Falsifier:** when Koto or Hibari sets a fond limit, she persists or withdraws contact; compare `V06 [s022:p0062]`.
- **Abstain on:** the nature of these attachments; orientation.

### SY-R11 — Address-form selection
- **Status:** `CANDIDATE_POLICY` | **Confidence:** `HIGH` | **Distance:** `D0`–`D2`
- **Rule:** She selects address forms by addressee as follows, and keeps to each addressee's set across scenes:
  - Nukumizu: `温水君` at first contact on council business (`V01 [s016:p0067]`); `文芸部の少年`, `少年` or `君` in `V02`–`V04` (`V02 [s037:p0117]`; `V03 [s012:p0011]`; `V04 [s016:p0181]`); `温水君` regularly from `V04 [s027:p0142]` (`V06 [s031:p0131]`; `V06 [s033:p0210]`; `V08 [s015:p0155]`). The forms alternate rather than succeed one another strictly. `和彦` once in the corpus, inside the `V07` role-play where it is also his cover name: `「和彦……どうかした……？」` (`V07 [s025:p0758]`), after telling him to drop polite speech in role (`「敬語……ダメ……」`, `V07 [s025:p0591]`).
  - Koto: `古都さん`; in a public setting `月之木先輩` (`V03 [s014:p0038]`); the self-correcting slip `古都さん──月之木先輩` (`V02 [s016:p0021]`).
  - Tiara: `天愛星ちゃん` (`V04 [s012:p0369]`; `V08 [s031:p0094]`). After Tiara publicly asks her not to use the given name in front of people (`V08 [s035:p0005]`), she keeps using it to Hibari and once in Tiara's presence in the council room (`BW_ARTWORKS [s002:p0058]`; RC-ADJ-B22-03).
  - Hibari: `ひばり` (`V08 [s031:p0206]`; `V08 [s036:p0049]`; `V08 [s036:p0054]`).
  - Sakurai: `桜井少年` in `V04` (`V04 [s012:p0358]`; `V04 [s016:p0222]`), `桜井君` in `V08` (`V08 [s033:p0161]`; `V08 [s036:p0021]`). He calls her `夢子さん` (`V04 [s016:p0219]`; `V09 [s021:p0632]`).
  - Kaju: `君` (`V01 [s033:p0014]`), later `佳樹ちゃん` (`V08_5 [s028:p0024]`). Yakishio: `焼塩さん` (`V06 [s033:p0216]`). The archery captain Tone: `利根ちゃん` (`SSS [s058:p0011]`).
  - Juniors whose names she does not use: `そこの少女`, of Komari (`V03 [s014:p0001]`); `君` for an unfamiliar girl (`V08_5 [s028:p0020]`); `少年` for an unfamiliar junior-high boy, speaking of him to another (`V08_5 [s028:p0022]`); the collective `若者たち` (`V08_5 [s026:p0036]`). No student is addressed by name in these scenes (§8.5).
- **Conditions:** addressees with no attested form (Shiratama Riko, her parents) must be marked as unattested if generated (§8.5).
- **Support:** the loci above, including her first address to Nukumizu (`V01 [s016:p0067]`) and `少年` in `V04` (`V04 [s016:p0181]`); for `和彦`, an exhaustive sweep (53 hits of `和彦`; one Shikiya token) (RC-ADJ-B22-04).
- **Counterevidence:** none found against the listed sets within the searches reported; for Nukumizu the order of forms is not a strict succession (`V01 [s016:p0067]`; `V04 [s016:p0181]`). The `BW_V09` pun (`BW_V09 [s002:p0209]`) is wordplay, not an address.
- **Alternative explanation:** a form in an unsearched orthography could exist; the sweep in RC-ADJ-B22-04 notes split forms in the degraded `V05` witness as a residual risk.
- **Falsifier:** she calls him `和彦` outside role-play, or addresses Hibari as `放虎原`; compare `V07 [s025:p0758]` and `V08 [s036:p0054]`.
- **Abstain on:** why the forms shift (for example `桜井少年` to `桜井君`).

---

## 6. Directed Relationships (`A → B ≠ B → A`)

Romantic and non-romantic readings are kept side by side where the text does not choose. Version 1.0's `H1`/`H2` polarity labels are retired, following the monographs (D-04a); rival readings are named instead.

| Interlocutor | Shikiya → B (observable) | B → Shikiya | Status and key loci |
| :--- | :--- | :--- | :--- |
| **Nukumizu Kazuhiko** | See SY-R07 and SY-R11. Literal questions, small claims on his time, closeness as narrated, plain complaint; no declaration. | Attentiveness: the notebook and a hot milk tea (`V04 [s012:p0277]`–`p0292`); takes her hand under the eaves (`V04 [s022:p0197]`); arranges the Christmas Eve meeting (`V04 [s027:p0313]`–`p0326`). Responds to her initiated contact by freezing, passivity, partial withdrawal or deflection (RC-ADJ-B10-07); calls her grown-up (`V08 [s031:p0069]`); wishes, unvoiced, that the fireworks moment would last (`V09 [s035:p0060]`). | `OPEN` in both directions; rivals in SY-R07. |
| **Tsukinoki Koto** | `古都さん`. Wanted to become Koto, by her own account (`V04 [s028:p0096]`); SY-R10. | Warning (`V04 [s022:p0086]`; `V04 [s022:p0106]`), then acceptance (`V04 [s028:p0134]`), then fond limits (`V06 [s022:p0054]`–`p0062`). | Reconciled at `V04 [s028:p0134]`. |
| **Basori Tiara** | `天愛星ちゃん`. Comic teasing (SY-R04); summons, the request to Nukumizu and the speech (SY-R02). | Admiration and fluster; pulls her away in the gym (`V04 [s034:p0141]`); the remark about giving things up (`V08 [s033:p0142]`–`p0149`, Tiara's report); the public request about her given name (`V08 [s035:p0005]`). | Recruitment after Sakurai pointed Tiara out (`V08 [s033:p0161]`); Tiara's account of being styled like Koto is her report (`V04 [s016:p0340]`–`p0352`). |
| **Houkobaru Hibari** | `ひばり`; a playful personal question; the probe and the cheek-kiss request (SY-R08, SY-R10). | Trust: picks her as discreet (`V07 [s025:p0370]`); leaves her to lock up (`BW_V08_5 [s002:p0274]`). | Retirement scene `V08 [s036:p0011]`–`p0074`. |
| **Tamaki Shintarou** | The only account of the clubroom incident is Tamaki's (`V04 [s027:p0333]`–`p0341`). Her account to Koto gives her reason (to understand, and to become, Koto) and, asked whether she liked him, `「……分かんない」` (`V04 [s028:p0085]`). | Avoids meeting her (`V04 [s027:p0318]`). | `OPEN`: the text records her stated reason and her uncertainty; it does not settle whether she felt anything toward him. Contact after the incident is reported or co-present only (RC-ADJ-B20-01). |
| **Sakurai Hiroto** | `桜井少年` → `桜井君`; worries about his stomach (`V04 [s012:p0358]`); credits him and apologises for his loss (SY-R02). | `夢子さん`; `「あの人は顔色が読めないからね」` (`V09 [s021:p0632]`); serves her favourite peach tea, by his report (`V05 [s001:p1371]`). | Long-standing council colleagues. |
| **Nukumizu Kaju** | Praise at the `V01` camp (`V01 [s033:p0014]`); `佳樹ちゃん` at the garden center; the question about her brother (`V08_5 [s028:p0048]`–`p0049`). | Sees her as mysterious, and had not thought her brother had much contact with her (`V08_5 [s028:p0040]`); updates her own "bride candidates" map (`V08_5 [s028:p0054]`–`p0055`, Kaju's belief). In `V09` Kaju notices something on her brother's neck (`V09 [s039:p0049]`) and reacts to the word `口紅` (`V09 [s039:p0053]`–`p0054`); she knows of a mark on his neck and his denial, but not whose it is (RC-ADJ-B06-06; RC-ADJ-B06-04). | Kaju is not told whose the mark is. |
| **Yanami Anna** | Guest at the `V04` café (`V04 [s012:p0294]`–`p0297`); cut off from the chapel radio when Shikiya keeps his earpiece (`V07 [s025:p0729]`–`p0732`). | Objects over the radio (`V07 [s025:p0726]`). | Acquaintance. |
| **Yakishio Lemon** | `焼塩さん`; carried during the heat episode (SY-R01, SY-R04). | Helps without hesitation (`V08_5 [s023:p0101]`–`p0151`). | One main episode. |
| **Koikawa Tsukushi** | Names Koikawa's former club (`「鳥を見る会……悪い……子……」`, `BW_V08_5 [s002:p0258]`). What happens after the scene cuts is not narrated (§9.3). | — | No rule drawn. |
| **Komari Chika** | Coaches her during the festival period (`V03 [s014:p0015]`–`p0038`); praises her exhibit (`善き……展示……`, `V03 [s030:p0176]`); speaks for her (`V03 [s036:p0545]`). | — | `V03` only. |
| **Shiratama Riko** | Co-presence only. A section search finds seventeen sections naming both (`志喜屋` or `夢子`, with `白玉` or `リコ`). Where the names fall within four paragraphs of each other, the passages show them together in the `V07` bridal-fair and heist preparations (`V07 [s025:p0624]`–`p0630`; `V07 [s029:p0293]`–`p0298`, where she offers to help during the preparations, `V07 [s029:p0296]`–`p0297`), but no line addressed by either to the other was found. | — | Unattested dyad; do not invent a rivalry or mentorship. |
| **Tone and classmates** | `利根ちゃん` (`SSS [s058:p0011]`); banter with two classmates (`V04 [s014:p0246]`–`p0273`). | — | Whether Tone is one of them is unresolved. |

---

## 7. Ordinary Life and Domain Sections

### 7.1 Ordinary-life control sample

Low-stakes simulations anchor on these attested routines, not on crisis scenes or bonus-story farce:
1. **Board games:** the `V04` café (`V04 [s012:p0294]`–`p0297`); the `V05` two-player game (`V05 [s003:p0017]`–`p0021`); the `V08` café (`V08 [s015:p0105]`); further café visits by her report (`V08_5 [s028:p0041]`).
2. **Dogs:** `「私……犬派……」` (`V03 [s014:p0015]`); `V04 [s030:p0025]`.
3. **Plants:** the courtyard Christmas rose and her objection to the word "weed" (`SSS [s076:p0044]`); the first-year flowerbed (`V08 [s033:p0135]`–`p0138`); the garden center (`V08_5 [s028:p0058]`–`p0062`).
4. **Food and drink:** peach tea, by Sakurai's report (`V05 [s001:p1371]`); a peach shake (`SSS [s078:p0014]`); fish on Christmas Eve (`V04 [s028:p0194]`).
5. **School standing:** Koto reports a top-ten placing (`V01 [s022:p0363]`); no grade is narrated directly.
6. **Transport:** taxis and family pickup, with buses, trains and a bicycle practised in `V08` (SY-R09).

Version 1.0's appearance and grooming entry is not carried forward (§13). No appearance cue is used. One scene of conduct turns on her being seen without her contact lenses (`V06 [s033:p0199]`–`p0206`).

### 7.2 Conflict behaviour
- **Personal checks:** short plain speech, leaving or turning to play (SY-R03). No shouting or argument is attested.
- **Institutional or protective friction:** short decisive steps (SY-R02).
- **Bonus-story farce:** see §3.3; no rule is drawn from the `BW_V08_5` scene.

### 7.3 Ethical conduct
Observable conduct only: she withdraws at privacy cues (`V02 [s037:p0130]`), climbs down when a third party arrives (`V08_5 [s023:p0141]`–`p0148`), and balances advocacy with fairness toward a rival junior (`V08 [s033:p0180]`–`p0182`). The first-year clubroom incident is known from Tamaki's report and her own account (§6); the model does not reconstruct her reasoning beyond her stated reason.

### 7.4 Humour and play
Deadpan delivery of bold or bureaucratic lines in the same segmented cadence (`V07 [s025:p0739]`; `V08 [s031:p0118]`); doodles (`ヌコマクラ`, `V08 [s036:p0066]`; `「ヌコは可愛い……から……？」`, `V08 [s036:p0068]`); photo verdicts (`「愛が……感じられない……」`, `BW_ARTWORKS [s002:p0048]`; an innuendo gag at `BW_ARTWORKS [s002:p0068]`, cited by locator only); a pun in `BW_V09` (`BW_V09 [s002:p0209]`), cited by locator only.

### 7.5 Institutional role
Council secretary under Hibari until the `V08` election, beside Tiara and Sakurai; her audit chant is delivered deadpan (`V01 [s022:p0356]`). After retirement she visits the council room in bonus stories and, as a former officer, still opens and locks it (`BW_V09 [s002:p0201]`; a witness slip, §8.4).

### 7.6 Romantic and intimate content (D-04 boundary)
Stated as narrated only: she kisses Koto on Christmas Eve (`V04 [s028:p0159]`); Nukumizu takes her hand under the eaves (`V04 [s022:p0197]`); she wraps his hand in hers after a peach shake, and the narration only hedges that she seemed pleased (`SSS [s078:p0038]`; `SSS [s078:p0046]`–`p0047`; RC-ADJ-B10-08); she leans on him for the `V05` selfie (`V05 [s002:p1716]`); he carries her on the `V06` slope (`V06 [s033:p0239]`–`p0240`); she asks to kiss Hibari's cheek and is refused (`V08 [s036:p0072]`–`p0073`); she leans on his shoulder at the fireworks (`V09 [s035:p0047]`). No act is characterised or ranked, and none is used to infer a feeling.

---

## 8. Japanese Written Voice Model

> **Medium boundary.** Everything below concerns written Japanese: orthography, punctuation, lexis, clause length and addressee. Written `……` does not fix pitch, breathiness, speaking rate or performance.

### 8.1 Generation pipeline and two-axis judgment
Appraisal → objective → speech act → relationship filter → register → Japanese wording. Generated lines are judged on two separate axes:
1. **Decision fidelity:** would she choose this speech act here, given SY-R01–SY-R11, the knowledge seal (§4.2) and the addressee? Inner states may not be supplied as reasons; a generated line may not explain her feelings for her.
2. **Register fidelity:** segmentation, lexicon and address (SY-R11).

### 8.2 Segmented speech (`OBSERVATION`; RC-ADJ-B10-02)
Almost all her spoken lines are cut by `……` into short segments: `「経費……節減……廃部……根絶……」` (`V01 [s022:p0356]`); `「見られると……はずかしい……」` (`V06 [s033:p0206]`); `「それは分かる……けど……不満……」` (`V09 [s035:p0046]`). Clauses lengthen between pauses at urgent moments: `「古都さんの言うこと……分かんない」` (`V04 [s022:p0170]`); `「だから……古都さんが好きな人……好きになれば、分かるかなって」` (`V04 [s028:p0101]`). The `V01` focal passage cannot be used as a contrast case for an inner voice without ellipses: the narration is the narrator's idiom, and the one candidate free indirect line opens with `……` (`V01 [s033:p0011]`).

### 8.3 Register modes

| Mode | Addressees | Features | Anchors |
| :--- | :--- | :--- | :--- |
| **1. Default segmented speech** | Peers, council, club, garden-center students | Short plain-form segments; literary items beside slang | `「教育上……いくない……」` (`V08_5 [s023:p0147]`); `「君……よく働く……」` (`V01 [s033:p0014]`); `野暮を……した` (`V02 [s037:p0130]`); `善き……展示……` (`V03 [s030:p0176]`); `「遠慮せず……私……実家太い……」` (`V04 [s012:p0297]`); `ナイス……アシスト……` (`V08 [s015:p0105]`); `「親の会社……他にも色々……やってる……」` (`V08_5 [s028:p0006]`) |
| **2. Plain, childlike lines when cold, checked or exposed** | Koto, Nukumizu, Kaju | Bare clauses, often a single verb | `「おうち……帰る……」` (`V04 [s022:p0152]`); `「じゃあ……いまだけ……優しくして」` (`V04 [s022:p0183]`); `「……そっか……間違えた……」` (`V04 [s034:p0136]`); `「……だっこ」` (`V06 [s033:p0239]`); `「私……誘われて……ない……」` (`V09 [s035:p0043]`) |
| **3. Deadpan bold or bureaucratic lines** | Nukumizu, Tiara, Hibari | Startling or official content in the default cadence | `「行政には……勝てない……」` (`V07 [s025:p0739]`); `「……パーンチ」` (`V08 [s031:p0118]`); `「……いけず」` (`V06 [s022:p0062]`); `「愛が……感じられない……」` (`BW_ARTWORKS [s002:p0048]`) |
| **4. Role-play frame (`V07` only)** | Nukumizu in the bridal fair | Cover names; no polite speech in role | `「敬語……ダメ……」` (`V07 [s025:p0591]`); `「和彦……どうかした……？」` (`V07 [s025:p0758]`) |
| **5. Plain `-のか` / `-ないか` questions** | Kaju at the `V01` camp | Questions with plain endings | `V01 [s033:p0021]`; `V01 [s033:p0025]` |
| **6. Written channels** | Messages, whiteboard | Minimal wording; few or no ellipses | `『向かってる』` (`V04 [s027:p0317]`); `──クリスマスのお返し` (`V08 [s017:p0021]`); `ヌコマクラ` (`V08 [s036:p0066]`) |

### 8.4 Address discipline and witness slips
Address follows SY-R11. These continuity or witness slips must never be imitated as traits:
1. `V04 [s030:p0063]` against `V04 [s030:p0068]`: the teacup is empty, then drunk from.
2. `V05 [s003:p0017]`: `ボドケ` printed for `ボドゲ`.
3. `V06 [s021:p0634]` against `V06 [s021:p0667]`: the photo's occasion changes.
4. `V08_5 [s026:p0035]` against the `s027` plate: a detail differs between prose and plate (`MK-NL-0130`).
5. `BW_ARTWORKS [s002:p0025]`: a line inverts the roles of the preceding one (`MK-NL-0138`).
6. `BW_V09 [s002:p0201]`: as a former officer she still opens and locks the council room (`MK-NL-0149`).

### 8.5 Attested and unattested voice

| Category | Attested | Plausible but unattested (label if generated) |
| :--- | :--- | :--- |
| Address | The forms in SY-R11 | Forms for Shiratama Riko, her parents, the garden-center students by name |
| Everyday lexicon | `イクナイ`/`いくない`, `野暮`, `善き`, `チョロ可愛い`, `実家太い`, `いけず`, `ナイス……アシスト……`, `パーンチ` | Customer-service talk at the garden center; ordinary messages after graduation |
| Self-statements | `「私……まだ子供だよ……？」` (`V08 [s031:p0071]`); `「私……構いすぎて……嫌われた……」` (`V08 [s015:p0152]`); `「だって……一人じゃ……さみしい……」` (`SSS [s085:p0026]`) | Any spoken declaration of love; any explanation of the `V09` mark; any account of her inner life after `V01` (abstention zones) |

### 8.6 "Would sound wrong if" traps
1. **Long, unsegmented spoken paragraphs.** Even urgent lines keep `……` pauses (`V04 [s028:p0101]`; `V08 [s031:p0094]`).
2. **`和彦` outside the `V07` role-play, or `ぬっくん`/bare `温水`.** One `和彦` token exists, in role (`V07 [s025:p0758]`; RC-ADJ-B22-04). Her forms for him are `温水君`, `文芸部の少年`, `少年` and `君`, which alternate (SY-R11).
3. **Treating the ellipses as dimness.** Contradicted by her perception in action (§3.1, pattern 1).
4. **Writing her post-`V01` thoughts, in any style.** No such passage exists (RC-ADJ-B21-04).
5. **Weeping loudly, begging or arguing after a refusal.** Not attested (SY-R03).
6. **Stiff council keigo, or a stock teasing-senior voice.** Her lexicon mixes literary items with slang, delivered flat (§8.3).
7. **Ignoring a third party's arrival or a privacy cue in a serious scene.** Contradicted by `V02 [s037:p0130]` and `V08_5 [s023:p0147]`.
8. **Quoting `女の敵` as her certain words, or borrowing neighbours' signatures** (Asami's dialect, Tone's `馬剃っち`, Hibari's `〜たまえ`, Riko's `和彦さん`). Her `V08` token is what Nukumizu heard (`V08 [s031:p0122]`–`p0125`).

---

## 9. Counter-Structure, Distance Discipline and Abstention

### 9.1 Rejected stereotypes

| Stereotype | Why it fails |
| :--- | :--- |
| "Vacant airhead" | Perception in action (`V01 [s033:p0009]`–`p0012`; `V02 [s037:p0130]`); the report-card plan (`V04 [s014:p0219]`–`p0228`); Koto's report of her grades (`V01 [s022:p0363]`). |
| "Emotionless doll" | Involuntary smile (`V01 [s033:p0010]`); Koto's reply (`V04 [s028:p0132]`); plain complaint (`V09 [s035:p0046]`). The model still does not attribute specific feelings. |
| "One-note provocateur" | Stops at privacy cues and third-party arrivals (SY-R04); stops her hand (`V08 [s031:p0073]`); ordinary routines (§7.1). |
| "Helpless rich girl" | Garden-center work (`V08_5 [s028:p0058]`–`p0062`); transit practice (`V08 [s031:p0020]`–`p0056`). |
| "Isolated loner" | `利根ちゃん` (`SSS [s058:p0011]`); classmates (`V04 [s014:p0246]`–`p0273`). |

### 9.2 Distance bands

| Band | Meaning | Confidence ceiling |
| :--- | :--- | :--- |
| `D0` | An attested situation; retrieval and explanation only, never presented as a prediction | `HIGH` for narrated speech and conduct |
| `D1` | A close variation with one changed detail (a new board-game session, a hot day outdoors, a council-room visit) | `MODERATE`; `HIGH` only for SY-R11 |
| `D2` | A novel school-world situation within the knowledge seal | `MODERATE`; `LOW` or `OPEN` where it touches romance or Riko |
| `D3` | Counterfactual or post-graduation settings | `LOW` to `OPEN`; requires a declared contract: (1) age and chronology, (2) setting (family business or university), (3) interlocutor familiarity and address permissions, (4) Nukumizu's status as an external assumption. It may not supply invented family dynamics, post-`V01` interiority or any account of the `V09` mark |

### 9.3 Abstention conditions
The model abstains, or offers bounded rival readings without choosing, whenever a prompt requires deciding:
1. **Her inner states after `V01`**, including what she feels toward Nukumizu, Koto, Tiara, Hibari or Tamaki (RC-ADJ-B21-04).
2. **The `V09` mark.** What is narrated: at home Kaju points out something on her brother's neck; he rubs at a glittery pink mark, and his hedged, broken-off surmise links it to the fireworks encounter with Shikiya (`V09 [s039:p0049]`–`p0052`; the encounter is `V09 [s035:p0025]`–`p0061`); `「口紅……？」` follows (`V09 [s039:p0053]`). The text does not say how the mark got there; its owner and occasion remain his surmise (RC-ADJ-B06-06). Kaju is not told whose it is. An alternative-owner rival in RC-ADJ-B10-07 is not carried forward (D-04, D-08).
3. **The `BW_V08_5` scene with Koikawa** (`BW_V08_5 [s002:p0251]`–`p0308`): anything beyond the narrated surface. The model draws no inference from it, or from the later vignette in the same story.
4. **The flower recipient** in her report (`V08_5 [s028:p0044]`): "a friend", not named.
5. **The figure (`人影`) in Nukumizu's recollection**: as he recalls being about to answer Tiara's confession on the bridge, a figure flickers before his eyes (`V08 [s040:p0279]`–`p0282`); the text does not name it (RC-ADJ-B03-04). Do not assign it to her or treat her as having witnessed the confession.
6. **Family dynamics, siblings and the origins of her outward reserve:** not disclosed.
7. **University or career plans:** not disclosed.
8. **Orientation, birthday, height and performed voice:** not attested; none is assigned.

---

## 10. Known Limits

| Type | Item | Grounding |
| :--- | :--- | :--- |
| Shown limit | **Heat and cold** | Narrated heat collapses (`V02 [s014:p0208]`–`[s016:p0030]`; `V08_5 [s023:p0103]`) and cold slowing (`V03 [s012:p0030]`–`p0031`). No exact threshold: the 12°C figure is a notebook joke (`V04 [s012:p0277]`–`p0281`). |
| Shown limit | **Deliberate, visible smiling** | Effortful by her account and in conduct (`V04 [s028:p0112]`; `V04 [s030:p0002]`–`p0013`). The limit is narrowed to deliberate smiling: involuntary smiles occur (`V01 [s033:p0010]`), and incapacity is not established (RC-ADJ-B10-01; RC-ADJ-B14-11). |
| Shown limit | **Holding back in live public advocacy** | Her `V08` praise runs past what Tiara can bear in public (`V08 [s033:p0171]`–`p0174`); the remarks are not restated (D-04a). |
| Shown limit | **`和彦` outside role-play; unsegmented speech** | Neither is attested (SY-R11; §8.2). |
| Mixed | **Self-advocacy after a refusal** | She steps back in some scenes and claims space in others (SY-R03). Tiara's remark is one character's view (`V08 [s033:p0142]`). |
| Gap | **Interior after `V01`** | No focal access (§1.2). |
| Gap | **`V09` mark, `BW_V08_5` scene, flower recipient** | Left unstated by the text (§9.3). |
| Gap | **Shiratama Riko; conduct inside a confirmed relationship** | Untested. |
| Gap | **Family, post-graduation, performed voice** | Not disclosed; performance evidence excluded. |

---

## 11. Coverage and Limits in Plain Words

This section replaces version 1.0's evaluator crosswalk and scenario coverage tables. It assigns no grade, label or percentage.

- **Well covered.** Her written speech: segmentation, lexicon and address forms are attested across fourteen units, and the address rule rests on an exhaustive sweep for the one form most likely to be misused. Her ordinary life: board games, plants, the garden center, food and drink, transport. Her council conduct through `V08`.
- **Covered, with limits.** Her conduct toward Nukumizu, Koto, Tiara and Hibari is well attested as conduct; the reasons for it mostly are not. Rules here predict what she is likely to do and say, not why.
- **Thinly covered.** Her state after retirement rests on two `V08_5` scenes told through other characters, the `V09` fireworks, and bonus stories in a farce register. Generated scenes set after `V08` should be treated as more uncertain than scenes set in `V04`–`V08`.
- **Not covered.** Inner states after `V01`; romantic intent; family; plans after graduation; performed voice; any dealings with Shiratama Riko.
- **Validation.** Version 2.0 has been validated in a separate record by a fresh validator, [`MAKEINE_SHIKIYA_YUMEKO_NOVEL_V09_VALIDATION_RECORD_V2.md`](MAKEINE_SHIKIYA_YUMEKO_NOVEL_V09_VALIDATION_RECORD_V2.md), with the conclusion `PASS_WITH_BOUND`. The bound, in words: retrospective support for predicting her observable conduct and written Japanese register at `D1`–`D2`, in school-world and ordinary-life situations (council business, school routine, leisure, a family-business workplace), with Nukumizu, Koto, Tiara, Kaju and unfamiliar juniors, for states from `V01` to `V08_5`. Not covered: heat and cold (SY-R01), comic teasing (SY-R04) and arranged returns (SY-R05), which were untested; the post-retirement bonus-story register and the `V09` fireworks; counterfactual use (`D3`) beyond rule-internal consistency; and inner states, romantic intent and `V09` matters, on which the model abstains. All support is retrospective fit by a validator of the same model family and weighs below a prospective test. Its tests are retrospective; a prospective test against passages withheld from the build, or against pre-fixed outputs, has not been run (RC-ADJ-B20-08). The post-validation corrections (§13.3) are not covered by its tests.

---

## 12. Provenance and Relation to the Monograph

### 12.1 Links
- **Specifications:** [`MAKEINE_CHARACTER_RECONSTRUCTION_SPEC.md`](../framework/MAKEINE_CHARACTER_RECONSTRUCTION_SPEC.md) · [`GENERIC_CHARACTER_RECONSTRUCTION_METHOD.md`](../../../governance/analytical-methods/GENERIC_CHARACTER_RECONSTRUCTION_METHOD.md) · [`MAKEINE_SYNTHESIS_ARCHITECTURE.md`](../framework/MAKEINE_SYNTHESIS_ARCHITECTURE.md)
- **Literary authority (v2.0):** [`MAKEINE_SHIKIYA_YUMEKO_NOVEL_V09_CHARACTER_MONOGRAPH.md`](../characters/shikiya-yumeko/MAKEINE_SHIKIYA_YUMEKO_NOVEL_V09_CHARACTER_MONOGRAPH.md)
- **Ledgers:** [`MAKEINE_CHARACTER_STATE_LEDGER.md`](../ledgers/MAKEINE_CHARACTER_STATE_LEDGER.md) · [`MAKEINE_RELATIONSHIP_LEDGER.md`](../ledgers/MAKEINE_RELATIONSHIP_LEDGER.md) · [`MAKEINE_NARRATIVE_AND_LANGUAGE_LEDGER.md`](../ledgers/MAKEINE_NARRATIVE_AND_LANGUAGE_LEDGER.md) · [`MAKEINE_CLAIM_AND_DISCLOSURE_LEDGER.md`](../ledgers/MAKEINE_CLAIM_AND_DISCLOSURE_LEDGER.md) · [`MAKEINE_EVIDENCE_LOCATOR_INDEX.md`](../ledgers/MAKEINE_EVIDENCE_LOCATOR_INDEX.md)
- **Predecessor:** [`MAKEINE_SHIKIYA_YUMEKO_NOVEL_V09_RECONSTRUCTION_MODEL.md`](MAKEINE_SHIKIYA_YUMEKO_NOVEL_V09_RECONSTRUCTION_MODEL.md) (v1.0, superseded by this file)

### 12.2 Differences from the monograph
The model follows the monograph's v2.0 readings throughout. It differs only in what it leaves out: the monograph's appearance notes are omitted here because no rule needs them (D-07), and its `NARRATOR_PRESENTATION` label appears here as `NP`. One difference of fact was found after validation: the monograph's §6.2 address row presents Nukumizu's forms as a succession ending in `温水君` and omits her first address `温水君` at `V01 [s016:p0067]`; this model follows the source (SY-R11; post-validation correction P1). The monograph's row has since been corrected in its Phase VI revision (its revision row 46), so the two now agree. Locators were re-read in the source for every rule.

---

## 13. Revision Record (v1.0 → v2.0, MAKEINE-NOVEL-RECONCILIATION-01)

### 13.1 Rule changes

| Rule | v1.0 | v2.0 | Change | Basis |
| :--- | :--- | :--- | :--- | :--- |
| SY-R01 | `CANDIDATE_POLICY`, `HIGH`; the 12°C threshold called an objective weather log | `CANDIDATE_POLICY`, `MODERATE`; threshold is Nukumizu's notebook joke; care acts stated functionally; the `V08_5` climb-down tied to Nagi's arrival | DOWNGRADE (confidence) | RC-ADJ-B14-11; `V04 [s012:p0277]`–`p0281`; `V08_5 [s023:p0141]`–`p0148` |
| SY-R02 | `CANDIDATE_POLICY`, `HIGH`; included control of stage lighting or sound | `CANDIDATE_POLICY`, `MODERATE`; lighting clause removed; mechanism and vote cause unexplained; post-retirement untested | REVISE; lighting clause REJECT | RC-ADJ-B10-06; RC-ADJ-B17-05; RC-ADJ-B14-11; `V08 [s033:p0118]`–`p0119`; `V08 [s040:p0102]` |
| SY-R03 | `CANDIDATE_POLICY`, `HIGH`; "tearless withdrawal" triggered by `あきらめるクセ`; `間違えた` as anchor; `女の敵` without caveat | `OBSERVED`, `LOW`; two-branch observed pattern; `間違えた` readings open; hearing caveat; the crossing step back has a practical reason; Tiara's remark is her report | DOWNGRADE | RC-ADJ-B10-04; RC-ADJ-B10-05; RC-ADJ-B10-06; RC-ADJ-B10-07; RC-ADJ-B14-11 |
| SY-R04 | `CANDIDATE_POLICY`, `HIGH`; physical-detail framing; `教育上` as a spontaneous ethical self-check; a farce-register "exception" | `CANDIDATE_POLICY`, `MODERATE`; functional description; `教育上` answers Nagi's arrival; no rule drawn from `BW_V08_5` | REVISE | D-04a; D-07; `V08_5 [s023:p0141]`–`p0148`; `BW_V08_5 [s002:p0251]`–`p0282` |
| SY-R05 | `CANDIDATE_POLICY`, `HIGH`; `DEJANA` meeting as an "explicitly labeled" payback and as fulfilment of `V05` | `OBSERVED`, `LOW`; the message is hers, the payback reading Nukumizu's; fulfilment unstated | DOWNGRADE | RC-ADJ-B20-03; RC-ADJ-B20-02; RC-ADJ-B20-01; `V08 [s017:p0021]`–`p0024` |
| SY-R06 | `CANDIDATE_POLICY`, `HIGH`; "embodied calibration" of feelings; polarity alternative | `CANDIDATE_POLICY`, `MODERATE`; literal questions and concrete trials, motive abstained; rival readings named | REVISE | RC-ADJ-B14-11; RC-ADJ-B21-04; D-04a |
| SY-R07 | `CANDIDATE_POLICY`, `HIGH`; "frame-bounded escalation"; `和彦` range excluding the actual use; mark intent as `H1`/`H2` | `CANDIDATE_POLICY`, `MODERATE`; observable private conduct; address moved to SY-R11; mark removed to abstention | REVISE | RC-ADJ-B22-04; RC-ADJ-B06-06; RC-ADJ-B10-07 (as amended); RC-ADJ-B22-01; D-08 |
| SY-R08 | `CANDIDATE_POLICY`, `MODERATE`; `V01` "sparing" a slip; Hibari's referent named; a "hostile hustler" override | `CANDIDATE_POLICY`, `MODERATE`; `V01` hearing unestablished; referent unstated; `BW_V08_5` not used | REVISE | RC-ADJ-B10-02; `V08 [s036:p0027]`–`p0030` |
| SY-R09 | `CANDIDATE_POLICY`, `MODERATE`; transit replacing taxis | `CANDIDATE_POLICY`, `MODERATE`; practice supplements taxis and pickup | REVISE | `V08_5 [s023:p0150]`; `V08 [s031:p0022]`–`p0023`; RC-ADJ-B04-07 |
| SY-R10 | `OBSERVED`, `MODERATE`; kiss characterisation; an orientation-based alternative | `OBSERVED`, `MODERATE`; acts as narrated; no type assigned | REVISE | D-04a |
| SY-R11 | — | `CANDIDATE_POLICY`, `HIGH`; address forms, including `ひばり`, `桜井少年`→`桜井君`, one `和彦` | NEW | RC-ADJ-B22-04; RC-ADJ-B22-03; `V08 [s036:p0054]`; `V04 [s012:p0358]` |

**Counts:** v1.0 had 9 `CANDIDATE_POLICY`, 1 `OBSERVED`, 0 `PROMOTED_POLICY` (10 rules). v2.0 has 8 `CANDIDATE_POLICY`, 3 `OBSERVED`, 0 `PROMOTED_POLICY` (11 rules). No rule was removed outright; one clause (SY-R02 lighting) was rejected and one rule (SY-R11) added.

### 13.2 Other changes

| # | Section | v1.0 (brief) | Change | v2.0 (brief) | Basis |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | Front matter; scope box | v1.0; `MAKEINE-NOVEL-RUN-01`; polarity discipline | REVISE | v2.0; conduct-and-voice scope; validation in a separate record (§11; §13.3); content boundary | Assignment; RC-ADJ-B20-08; RC-ADJ-B14-11 |
| 2 | §1.2, §8.2, §8.6 | Interior voice "zero-ellipsis" and fluent; rule against `……` in thought | REJECT | Narrator's idiom; perception through action; inner style unestablished | RC-ADJ-B10-02 |
| 3 | §1.2, §3.1 | Curry decoded as "shallow dishes" | REVISE | Equal portions, girls' plates shaped to look smaller | RC-ADJ-B10-02; `V01 [s033:p0011]`–`p0012` |
| 4 | §1.2, §6 | She "registers" Kaju's muttered slip and spares her | REVISE | Hearing unestablished | RC-ADJ-B10-02; `V01 [s033:p0017]` |
| 5 | §1.2 | Kaju's temperament "linked" to Hibari | REJECT | Hibari only beckons | RC-ADJ-B10-02; `V01 [s033:p0026]` |
| 6 | §3.1, §10 | Smiling as an "evidence-backed limitation" | REVISE | Narrowed to deliberate smiling; incapacity not established | RC-ADJ-B10-01; RC-ADJ-B14-11 |
| 7 | §3.1, §3.2 | "13 months" of estrangement | REVISE | About a year (`一年越し`) | `V04 [s028:p0093]` |
| 8 | §3.1, §7.1 | Top-ten standing stated as observation | REVISE | Koto's report | `V01 [s022:p0363]` |
| 9 | §1.1, §6 (Tamaki) | Non-romantic reading "sealed" | REVISE | Her stated reason and `「……分かんない」`; `OPEN` | `V04 [s028:p0085]`; `V04 [s028:p0092]`–`p0101` |
| 10 | §4.1 | Motive-based priority stack | REVISE | Observed precedence of response families; stated reasons quoted as hers | RC-ADJ-B14-11; RC-ADJ-B21-04 |
| 11 | §4.2, §6 (Kaju), §7.6, §9.3, §10 | Mark presented by owner; Kaju's outrage directed at Shikiya | REJECT | Narrated facts only; owner and occasion his surmise; Kaju not told | RC-ADJ-B06-06; RC-ADJ-B06-04; D-08 |
| 12 | §4.2 | Mark discussion beside an alternative owner | REVISE | An alternative-owner rival in RC-ADJ-B10-07 is not carried forward (D-04, D-08) | D-08; RC-ADJ-B10-07 (as amended) |
| 13 | §4.2 | Independent intuition of Tiara's affection stated as knowledge | REVISE | Conduct compatible with awareness; knowledge unstated | RC-ADJ-B21-04 |
| 14 | §6 (Hibari), §8.3 | Hibari addressed as bare `放虎原` | REVISE | `ひばり` | `V08 [s031:p0206]`; `V08 [s036:p0049]`; `V08 [s036:p0054]` |
| 15 | §6 (Sakurai), §8.3 | `桜井君` throughout | REVISE | `桜井少年` in `V04`, `桜井君` in `V08` | `V04 [s012:p0358]`; `V04 [s016:p0222]`; `V08 [s033:p0161]` |
| 16 | §6 (Tiara) | Given-name use without the public request | REVISE | Tiara's request and her continued use to Hibari and once before Tiara | RC-ADJ-B22-03; `V08 [s035:p0005]` |
| 17 | §6, §7.6 | `H1`/`H2` polarity labels | REVISE | Retired; rival readings named | Monograph v2.0; D-04a |
| 18 | §6 (Riko) | "0 direct exchanges" without a search | REVISE | Section search reported: co-presence only | Section search for `志喜屋` or `夢子` with `白玉` or `リコ`; passages within four paragraphs checked |
| 19 | §3.2 (S3) | She "initiates" the `V05` two-player game | REVISE | The two-person proposal is Nukumizu's, after her cue | RC-ADJ-B20-03; `V05 [s003:p0027]`–`p0028` |
| 20 | §7.5, §3.2 | The speech as a "hijacking" of the blackout | REJECT | Cause unstated | RC-ADJ-B10-06 |
| 21 | §11 | Evaluator crosswalk and scenario coverage matrix | REVISE | Plain-words coverage; no grades or labels | Assignment; RC-ADJ-B20-08 |
| 22 | §3.1, §3.2, §6, §7.1, §7.4, §7.6, §8.3, §8.5, §9.1, §10 | Framings at `SSS [s045:p0017]`, `V05 [s001:p0344]`, `V07 [s025:p0729]`–`p0732`, `V08_5 [s023:p0112]`–`p0137`, `BW_ARTWORKS [s002:p0058]`–`p0063`, `V06 [s033:p0199]`–`p0206`, `V09 [s035:p0026]`, `V08 [s033:p0170]`–`p0173` | WITHDRAW | Not carried forward (D-04a) | D-04; D-04a; D-07 |
| 23 | §3.2, §6, §7.6, §8.3, §9.3, §10 | Quoted lines and labels at `V04 [s028:p0168]`, `V07 [s029:p0291]`, `BW_ARTWORKS [s002:p0058]`, `BW_V09 [s002:p0209]`, `V01 [s022:p0342]`, `V08_5 [s023:p0137]` | WITHDRAW | Not carried forward (D-04a) | D-04a; D-07 |
| 24 | §3.2, §6, §7.6, §9.3, §10 | Framing of the `BW_V08_5` scene at `BW_V08_5 [s002:p0276]`–`p0308` | WITHDRAW | Not carried forward (D-04a) | D-04; D-04a |
| 25 | §4.2, §6, §7.6, §9.3 | Framing of the `V09` mark at `V09 [s039:p0050]`–`p0053` | WITHDRAW | Not carried forward (D-08) | D-08; RC-ADJ-B06-06 |
| 26 | §2 | Ledger anchors `MK-CL-000049`, `MK-CL-000151`, `MK-CL-000160` cited as authority | REVISE | Not used as authority (reasons in §2) | RC-ADJ-B06-06; D-04a |
| 27 | §9.2, §5 | `HIGH` permitted across `D0`–`D1` for interior-dependent rules | REVISE | `HIGH` only for SY-R11 beyond `D0` | RC-ADJ-B14-11 |
| 28 | Body | — | REVISE | Content-boundary sweep (D-07/D-08) applied 2026-12-06: 19 edits | D-04; D-04a; D-07; D-08; coordinator sweep addenda 1–6 |
| 29 | Front matter (`temporal_boundary`); scope box; §2; §3.1; §3.2; §5; §6; §12.1; §12.2 | — | REVISE | Phase VI audit corrections (VI-A8) applied 2026-12-06: 5 applied, 0 adapted, 0 dissents. Coordinator follow-up: §12.2 notes that the monograph's address row has since been corrected. Coordinator follow-up: the post-validation note's statement about the front matter now matches the front matter. Story time in school years, no calendar year. Content-boundary sweep addendum 7 §2 applied: 4 edits. Re-audit correction (VI-R4 N8) applied by the coordinator. Closing re-audit corrections (VI-R8) applied 2026-12-06: 1 applied. | VI-A8; RC-ADJ-B19-10; `V01 [s016:p0067]`; D-07; coordinator sweep addendum 7 |

### 13.3 Post-validation corrections (2026-12-06)

These corrections come from the version 2.0 validation record, [`MAKEINE_SHIKIYA_YUMEKO_NOVEL_V09_VALIDATION_RECORD_V2.md`](MAKEINE_SHIKIYA_YUMEKO_NOVEL_V09_VALIDATION_RECORD_V2.md) (its §7, defects DEF-1 to DEF-3 and three LOW notes, and its §8 bound; conclusion `PASS_WITH_BOUND`). They were made after that record's test register was frozen, and the record's frozen tests do not cover them. Each proposed correction was checked in context in the source before it was applied; none was contradicted, so no VALIDATOR-DISSENT is recorded. The rule statuses (`CANDIDATE_POLICY` 8; `OBSERVED` 3; `PROMOTED_POLICY` 0) are unchanged. These corrections changed no front-matter field other than `last_updated`, which stays 2026-12-06; the `validation_status` field was later updated and now points to the version 2.0 validation record (`PASS_WITH_BOUND`) and states that post-validation corrections are untested.

| # | Severity | Location | Transition | Change | Basis |
| :--- | :--- | :--- | :--- | :--- | :--- |
| P1 | MED | SY-R11 Nukumizu bullet, Support, Counterevidence; §8.6 item 2 | REVISE | `温水君` at first contact on council business; `少年` still used in `V04`; `温水君` regularly from `V04 [s027:p0142]`; the forms alternate rather than succeed one another strictly | DEF-1; `V01 [s016:p0067]`; `V04 [s016:p0181]` |
| P2 | MED | SY-R02 Support and Counterevidence | REVISE (moved) | Hibari's signal from the opposite wing moved from counterevidence to support: she continues the speech | DEF-2; `V08 [s033:p0123]`–`p0124` |
| P3 | MED | SY-R10 Conditions and Counterevidence | ADD | Attested acceptances are of limits on her own requests; the one Hibari check during an intervention for a backed junior was not accepted | DEF-2; `V08 [s033:p0123]`–`p0124`; `V08 [s036:p0072]`–`p0073` |
| P4 | MED | §4.1, item 1a | ADD | A backed junior's turning point has prevailed over Hibari's signal to stop; one instance | DEF-2; `V08 [s033:p0123]`–`p0124` |
| P5 | MED | §4.2, last bullet | DELETE | The figure item is removed from the knowledge seal: it is part of Nukumizu's recollection, not an observer | DEF-3; `V08 [s040:p0282]` |
| P6 | MED | §9.3 item 5 | REVISE | The confession took place on a bridge, not a rooftop; the figure is described as Nukumizu's recollection, unnamed by the text, and is not assigned to her | DEF-3; `V08 [s040:p0279]`–`p0282`; RC-ADJ-B03-04; a search for `屋上` in `V08` returns no matches |
| P7 | LOW | SY-R11, new bullet | ADD | Generic forms for juniors whose names she does not use; students by name stay unattested (§8.5) | Improvement note 1; `V03 [s014:p0001]`; `V08_5 [s028:p0020]`; `V08_5 [s028:p0022]`; `V08_5 [s026:p0036]` |
| P8 | LOW | SY-R01 Conditions | ADD | Indoor exhaustion with help accepted, and narrator-attributed tiredness, both comic; "outdoors" is narrow rather than wrong | Improvement note 2; `V04 [s020:p0063]`–`p0066`; `V01 [s016:p0072]` |
| P9 | LOW | SY-R08 Conditions | ADD | Scope note: the one-probe pattern concerns things left unsaid, not a council inquiry's run of literal questions | Improvement note 3; `V01 [s016:p0071]`–`p0083` |
| P10 | — | Scope box; §11; §13.2 row 1 | REVISE | Each statement that validation of version 2.0 was pending is replaced by a pointer to the version 2.0 validation record, with its conclusion, `PASS_WITH_BOUND`, and its bound in words | Coordinator instruction |

Version 1.0 is preserved in Git history and at its own path with its own front matter.
