---
title: "Makeine — Character Reconstruction Model v2.0: Shiratama Riko (Novel Boundary V01–BW_V09)"
artifact_id: MAKEINE_SHIRATAMA_RIKO_NOVEL_V09_RECONSTRUCTION_MODEL_V2
artifact_type: character_reconstruction_model
series: makeine
subject_id: MK-SUBJ-SHIRATAMA-RIKO
state: "Shiratama Riko@V07-V09"
continuity: "NOVEL (Japanese original light novels; MK-NOVEL-RUN-01)"
source_stream: NOVEL
source_boundary: "MK-NOVEL-RUN-01 COMPLETE (V01-BW_V09; 16/16 units)"
temporal_boundary: "V07 through V09 (first-year April to late July, plus retrospective disclosures; the text fixes no calendar year, RC-ADJ-B19-10); absent from BW_V09"
model_scope: "Conduct and voice only: observable conduct, speech register and address forms. Abstains on feelings, motives and romantic interior."
basis_commit: "da7a1ca4c7b33f86ad7f17d12f3e1682c5f3c046"
frozen_reading_boundary_commit: "5da7b99d73862ca2bdaf82f9c06e22737b75cc45"
initial_authoring_basis_commit: "1de4b15ad71ffdde2674a695a10cfcb80bbcdad3"
validation_remediation_commit: "6390201e40fa2dc71fe993e927291a5133c78690"
downstream_evidence_basis_commit: "da7a1ca4c7b33f86ad7f17d12f3e1682c5f3c046"
version: "2.0"
model_version: "2.0"
status: canonical
supersedes: [series/makeine/reconstruction/MAKEINE_SHIRATAMA_RIKO_NOVEL_V09_RECONSTRUCTION_MODEL.md]
superseded_by: []
do_not_use_as_current_authority: false
do_not_use_as_literary_evidence: true
authority_generation: MAKEINE-NOVEL-RECONCILIATION-01
run_id: MK-NOVEL-RUN-01
validation_status: "Validated retrospectively by a fresh validator in MAKEINE_SHIRATAMA_RIKO_NOVEL_V09_VALIDATION_RECORD_V2.md: PASS_WITH_BOUND, with the bound stated in that record. Post-validation corrections listed in this model are not tested by that record."
inspection_lanes: ["JAPANESE_PROSE_PRIMARY", "IN_VOLUME_STILL_IMAGE_PARATEXT (not used for any rule)", "FROZEN_RECONCILIATION_ADJUDICATIONS (MAKEINE-NOVEL-RECONCILIATION-01)"]
excluded_evidence: "Anime episodes and audiovisual performances; withheld Official Anime Guide; manga adaptation; audio dramas; post-V09/BW_V09 releases; body, clothing, scent, eating and innuendo detail withdrawn under coordinator decisions D-04, D-04a and D-07; quotation of embedded fiction (described by function only); v1.0 validation outcomes as evidence of predictive accuracy (RC-ADJ-B20-08)"
canonical_home: series/makeine/reconstruction/MAKEINE_SHIRATAMA_RIKO_NOVEL_V09_RECONSTRUCTION_MODEL_V2.md
created: 2026-12-06
last_updated: 2026-12-06
recommended_reasoning_class: DEEP_SYNTHESIS
---

# Makeine — Character Reconstruction Model v2.0: Shiratama Riko (`白玉 リコ`) at `Shiratama Riko@V07-V09`

> **Scope of this model (read first).**
> - **Conduct and voice only.** The rules below predict observable conduct, speech register and address forms. They do not predict feelings, motives or romantic interior, and the model abstains on all inner states.
> - **Why.** Shiratama Riko is never a focal character. No passage renders her thoughts in free indirect or reported form; the closest approaches are narrators' attributions of pretence, a narrator's surmise and one weak psycho-narration verb (RC-ADJ-B21-03). Everything about her inner life is inference, and this model leaves it out.
> - **Performativity discount.** Much of her speech is framed for an audience: a deceived family, a rival, an interviewer (RC-ADJ-B11-05; RC-ADJ-B11-10). Her statements are therefore treated as speech acts addressed to someone, not as reports of her views. Where she gives a reason, the model records it as her stated reason, not as a verified cause.
> - **State window.** The model is indexed to `V07`–`V09`. She does not appear in `BW_V09` (§1.1), so the state label is `Shiratama Riko@V07-V09`, not `@BW_V09`.
> - **Authority.** The Japanese source text governs. The literary authority is the revised v2.0 monograph, [`MAKEINE_SHIRATAMA_RIKO_NOVEL_V09_CHARACTER_MONOGRAPH.md`](../characters/shiratama-riko/MAKEINE_SHIRATAMA_RIKO_NOVEL_V09_CHARACTER_MONOGRAPH.md), whose acceptance is recorded. Where this model and the monograph differ, the model follows the source and notes the difference (§12.2).
> - **Not literary evidence.** This is a derived, conditional reconstruction. Generated dialogue and predictions never feed back into readings, ledgers or monographs.
> - **Rule status.** Every rule is `OBSERVED` or `CANDIDATE_POLICY`. None is `PROMOTED_POLICY` (RC-ADJ-B20-08).
> - **Validation.** Version 2.0 has been validated, after it was written, in a separate record by a fresh validator who did not build this model: [`MAKEINE_SHIRATAMA_RIKO_NOVEL_V09_VALIDATION_RECORD_V2.md`](MAKEINE_SHIRATAMA_RIKO_NOVEL_V09_VALIDATION_RECORD_V2.md). Its conclusion is `PASS_WITH_BOUND`. The bound, in words: in the uncited scenes tried, the model is supported for explaining attested conduct and predicting observable conduct, register and address at `D1`–`D2` in school-world situations at `Shiratama Riko@V07-V09`: her polite register toward Nukumizu, seniors and the council; her plain, smiling sparring with Kaju; `部長さん` as her default address; her preparation and calm practical moves; her withdrawal of bids into deniability; and the abstentions on her inner states and on the bouquet's route. Reliance on her register in family scenes, her address to Tiara, and her choice between `和彦さん` and `部長さん` before Kaju or club members waited on corrections 1, 2 and 4, now applied (§13.3). SR-R11 is a single observation, not a predictive trigger. Outside the bound: inner states, motives and romantic interior; counterfactual `D3` use; anything after `V09`. All support is retrospective. The post-validation corrections are not covered by the record's frozen tests. The validation records of version 1.0 contained no out-of-sample test: they show internal coverage and consistency only, at most a retrospective consistency check (RC-ADJ-B20-08).
> - **Content boundary (coordinator decisions D-04, D-04a, D-07, D-08).** Riko is a first-year high-school student. The model gives no body, clothing, scent or eating detail, uses no innuendo vocabulary and quotes no innuendo or double-meaning lines. Her embedded fiction and comic set pieces are described by their function. Physical acts are stated as narrated (who, where, locator), never characterised or ranked.
> - **Locators** are in repository form, `KEY [sNNN:pNNNN]`, converted from the reconciliation reading copies through the locator crosswalk, never by arithmetic.

---

## 1. Subject, Boundary and Evidence Contract

### 1.1 Subject and boundary

| Field | Specification |
| :--- | :--- |
| **Subject** | Shiratama Riko (`白玉 リコ`), `MK-SUBJ-SHIRATAMA-RIKO`. Called `玉ちゃん` by Yakishio Lemon (`V07 [s015:p0136]`). |
| **Modelled state** | `Shiratama Riko@V07-V09`: a first-year at Tsuwabuki; the Literature Club's fifth member (`V07 [s040:p0023]`); student-council secretary under Basori Tiara and Sakurai Hiroto (`V08_5 [s024:p0005]`; `BW_ARTWORKS [s002:p0006]`). Her class is given as both `1-E` (her own introduction, `V07 [s013:p0210]`) and `1-F` across `V07`–`V09`; no passage acknowledges the difference, and neither class is settled (RC-ADJ-B11-01, which reports the inventory and its search). |
| **Witness scope** | Frozen `MK-NOVEL-RUN-01`. She appears in `V07`, `BW_V07`, `V08`, `V08_5`, `BW_V08_5` and `V09`, and is named once off-page in `BW_ARTWORKS` (`BW_ARTWORKS [s002:p0006]`). A search for `白玉` or `リコ` in `V01`–`V06`, `SSS`, `BW_V08` and `BW_V09` returns four matches, all in other words (`コリコリ`, `リコーダー`); none refers to her. |
| **Story-time notes** | `BW_V07` sits in the post-`V07` interval when the club is suspended. `V08_5` collects non-linear stories; two of them conflict with `V08` (Slips `#17` and `#18`, §8.4). |
| **Declared uses** | (1) explaining attested conduct (`D0`); (2) predicting observable responses in close or novel school-world situations (`D1`–`D2`); (3) generating written Japanese dialogue, judged separately for decision fidelity and register fidelity; (4) counterfactual use (`D3`) only under an explicit scenario contract (§9.2). |
| **Excluded evidence** | Anime and performed voice; the withheld Official Anime Guide; manga; audio dramas; post-boundary releases; content withdrawn under D-04, D-04a and D-07. |

### 1.2 Channels and evidence classes

Each observation is typed by route: `DS` (her direct speech), `DB` (conduct narrated on page), `RB` (another character's report), `NP` (a narrator's construal), `INF` (inference across observations). There is no `NI` class for her: she has no narrated interiority (RC-ADJ-B21-03). Performance evidence is excluded.

1. **Nukumizu Kazuhiko's first-person narration** carries most of her scenes. His construals are his: `すべて計算づく` (`V07 [s040:p0141]`), `ただの後輩ジョーク` (`V07 [s039:p0015]`), `ほんの気まぐれ` (`V07 [s039:p0124]`), `年相応の傷付きやすい女の子` (`V08_5 [s024:p0248]`). None is evidence of what she felt.
2. **Other narrators** attribute pretence to her manner: the `BW_V07` narrator (`無邪気を装い`, `BW_V07 [s002:p0105]`) and the Kaju-focal narration in `V08_5` (her not noticing Kaju's freeze is feigned, `V08_5 [s037:p0072]`). These are narrators' attributions, recorded as such.
3. **Her own statements** are speech acts addressed to someone (performativity discount above). Her `形から入る` statement is aimed at Kaju and differs from her answer to Koikawa Tsukushi (RC-ADJ-B11-10).
4. **Her embedded fiction** (`V07 [s040:p0055]`–`p0131`) is fiction. Nukumizu's narration states its model (`V08 [s037:p0251]`); further mappings are inference (RC-ADJ-B17-02). The model draws no rule from its content.
5. **What the channels give, in plain words.** What she says and does is shown directly. Why she does it is shown only through her own statements, which are framed for their listeners, and through narrators' construals. The rules therefore predict what she is likely to say and do, and to whom; they leave motives open.

---

## 2. Evidence Retrieval Map

| Layer | Primary sources | Ledger anchors |
| :--- | :--- | :--- |
| Literary portrait (v2.0) | [`MAKEINE_SHIRATAMA_RIKO_NOVEL_V09_CHARACTER_MONOGRAPH.md`](../characters/shiratama-riko/MAKEINE_SHIRATAMA_RIKO_NOVEL_V09_CHARACTER_MONOGRAPH.md) | [`MAKEINE_CHARACTER_STATE_LEDGER.md`](../ledgers/MAKEINE_CHARACTER_STATE_LEDGER.md) (`MK-SUBJ-SHIRATAMA-RIKO`) |
| `V07`: arrival, the wedding, the epilogue | [`MAKEINE_V07_DEEP_READING.md`](../readings/novel/MAKEINE_V07_DEEP_READING.md) | `MK-REL-085`, `086`, `092`–`095`; `MK-NL-0096`, `0099`–`0101`, `0103` |
| `BW_V07`: the clubroom afternoon at Nukumizu's house | [`MAKEINE_BW_V07_DEEP_READING.md`](../readings/novel/MAKEINE_BW_V07_DEEP_READING.md) | `MK-REL-097`, `098`; `MK-NL-0109`–`0111` |
| `V08`: festival signal, Nagoya, the council | [`MAKEINE_V08_DEEP_READING.md`](../readings/novel/MAKEINE_V08_DEEP_READING.md) | `MK-REL-105`, `110`, `111`; `MK-PRED-0037` (`OPEN`) |
| `V08_5`, `BW_V08_5`, `BW_ARTWORKS` | [`MAKEINE_V08_5_DEEP_READING.md`](../readings/novel/MAKEINE_V08_5_DEEP_READING.md); [`MAKEINE_BW_V08_5_DEEP_READING.md`](../readings/novel/MAKEINE_BW_V08_5_DEEP_READING.md); [`MAKEINE_BW_ARTWORKS_DEEP_READING.md`](../readings/novel/MAKEINE_BW_ARTWORKS_DEEP_READING.md) | `MK-REL-119`, `121`, `126`; `MK-NL-0130`, `0131` |
| `V09` | [`MAKEINE_V09_DEEP_READING.md`](../readings/novel/MAKEINE_V09_DEEP_READING.md); [`MAKEINE_BW_V09_DEEP_READING.md`](../readings/novel/MAKEINE_BW_V09_DEEP_READING.md) (no reference to her) | `MK-REL-138`–`140`; `MK-NL-0142`, `0144` |
| Reconciliation adjudications applied | Japanese source text re-read for each change | RC-ADJ-B11-01 to RC-ADJ-B11-10; RC-ADJ-B12-05; RC-ADJ-B14-03; RC-ADJ-B17-02; RC-ADJ-B17-04; RC-ADJ-B18-06; RC-ADJ-B19-11; RC-ADJ-B21-03; RC-ADJ-B02-09; RC-ADJ-B20-08; quote triage QT-445 |

---

## 3. Observable Patterns, States and Situational Deltas

### 3.1 Recurrent observable patterns

| Pattern | Recurrence | Limit or counterexample |
| :--- | :--- | :--- |
| **1. Polished polite register with teasing she can withdraw** | Polite `です/ます`, `──` pauses, katakana stress and teasing lines whose meaning she can retract, toward Nukumizu, seniors, the council and an interviewer (`V07 [s021:p0245]`; `V08 [s037:p0126]`; `BW_V07 [s002:p0170]`–`p0178`; `BW_V08_5 [s002:p0411]`–`p0419`; `V09 [s017:p0118]`) | Breaks into childlike grammar once, in grief (`V07 [s019:p0161]`–`p0163`); drops into plain candour in a few private scenes (`V07 [s035:p0021]`; `V08_5 [s024:p0246]`) |
| **2. Preparation in advance** | A savings card brought to the planning (`V07 [s025:p0128]`–`p0129`); a card matching the planner's (`V07 [s027:p0073]`); a bouquet built to fold (`V07 [s027:p0505]`); a seal already made (`V07 [s029:p0081]`); tickets arranged in haste (`V08 [s017:p0173]`–`p0184`); a reserve box of biscuits (`V08_5 [s037:p0087]`) | At news of Kaju's room checks she goes straight-faced for a moment (`BW_V07 [s002:p0052]`–`p0054`) |
| **3. Calm pivot when a plan goes wrong** | Takes Nukumizu's arm and announces they are dating when meeting her sister and Tanaka Yuuji (`V07 [s017:p0511]`–`p0512`); proposes wiping a locked drive, then filling it with the group's photos (`BW_V07 [s002:p0154]`–`p0159`) | Yanami Anna's objection does not stop the proposal (`BW_V07 [s002:p0155]`–`p0156`) |
| **4. Plain-form, smiling sparring with Kaju** | `佳樹ちゃん` and plain speech, polite on the surface (`V07 [s040:p0193]`; `V08_5 [s037:p0064]`; `V09 [s040:p0052]`–`p0054`) | The straight face at the room checks (`BW_V07 [s002:p0053]`) |
| **5. Statements shaped for an audience** | `和彦さん` before her family (§5, SR-R12); a whisper to Nukumizu after a glance toward Kaju (`V07 [s040:p0149]`–`p0150`); a statement about love after a look at Kaju (`V08_5 [s037:p0058]`–`p0061`) | Retreats to `部長さん` when he objects at school (`V09 [s017:p0091]`–`p0092`) |
| **6. Divided reception at school** | Sakurai reports the boys' clubs' cooperation and girls' complaints (`V08_5 [s033:p0035]`–`p0039`); a `1-F` girl tuts (`V09 [s017:p0087]`); Koikawa's private verdict (`BW_V08_5 [s002:p0425]`) | Her view of the resentment is not narrated |

### 3.2 Time-indexed states

| State | Story time | `valid_from` → `valid_until` | Change tags | Observable architecture |
| :--- | :--- | :--- | :--- | :--- |
| **S0 — revealed background** | before `V07`; disclosed in `V07` | before `V07` → `V07 [s013:p0140]` | `REVEALED_NOT_NEW` | Her sister Minori's long relationship with Tanaka; her own account of how she has referred to him (`V07 [s019:p0099]`–`p0103`); savings from gifts (`V07 [s025:p0128]`–`p0129`); hobbies as given in her profile: sewing, sweets, early walks (`V07 [s013:p0234]`); a disciplinary record (`V07 [s025:p0024]`–`p0027`). |
| **S1 — new member and the wedding** | mid-April to mid-May (first year) | `V07 [s013:p0140]` → `V07 [s040:p0211]` | `ROLE` · `RELATIONSHIP` | Referred to the club through the school nurse Konuki Sayo (`V07 [s013:p0140]`–`p0149`); the staged announcement (`V07 [s017:p0511]`–`p0512`); the grief scene (`V07 [s019:p0111]`–`p0163`); Nukumizu refuses to let her withdraw (`V07 [s021:p0258]`–`p0262`); the wedding day and her stated intention to wait (`V07 [s035:p0015]`–`p0053`); the kiss offer and his refusal (`V07 [s037:p0052]`–`[s039:p0021]`); induction (`V07 [s040:p0023]`); the bouquet photo (`V07 [s040:p0159]`–`p0165`). |
| **S2 — the club afternoon** | the post-`V07` interval | `BW_V07 [s002:p0006]` → `BW_V07 [s002:p0178]` | `RELATIONSHIP` | From diffident newcomer (`BW_V07 [s002:p0006]`–`p0017`) to leading the seniors through the drive episode (`BW_V07 [s002:p0057]`–`p0178`). |
| **S3 — council entry** | late May to late June (first year) | `V08 [s012:p0034]` → `V08 [s040:p0276]` | `ROLE` · `RELATIONSHIP` | A near-daily presence in the club, by Nukumizu's answer to Komari (`V08 [s012:p0034]`); tea and a blank vote when Tiara seeks Nukumizu's help (`V08 [s013:p0045]`; `V08 [s013:p0147]`); the tickets for Yanami and the claimed contact exchange (`V08 [s017:p0173]`–`p0196`); Nagoya (`V08 [s027:p0058]`–`p0065`; `V08 [s029:p0078]`–`p0084`); the festival signal (`V08 [s037:p0126]`; `V08 [s037:p0241]`); joins the council at Tiara's request (`V08 [s040:p0196]`; `V08 [s040:p0201]`). |
| **S4 — `Shiratama Riko@V07-V09` (modelled state)** | late June to late July (first year) | `V08 [s040:p0276]` → end of `V09` | `ROLE` · `RELATIONSHIP` · `UNRESOLVED` | Council secretary (`V08_5 [s024:p0005]`); the staged visit to her home (`V08_5 [s024:p0059]`–`p0287`); the `形から入る` statement to Kaju (`V08_5 [s037:p0056]`–`p0072`); the interview with Koikawa (`BW_V08_5 [s002:p0395]`–`p0425`); the `1-F` door and the dinner (`V09 [s017:p0082]`–`p0230`); tea and the exchange with Kaju (`V09 [s040:p0043]`–`p0054`). Not present in `BW_V09`. Open items in §9.3. |

Story time uses school years; the text fixes no calendar year (RC-ADJ-B19-10).

### 3.3 Situational deltas

- **After a long performance before her family.** Alone with Nukumizu after the staged visit, she says she is a little tired of being the good girl before her sister and brother-in-law (`V08_5 [s024:p0246]`). One instance.
- **Grief at the marriage, unbuffered.** Once, in private with Nukumizu, her speech breaks into `わたし` and `だもん` (`V07 [s019:p0161]`–`p0163`). The wedding-day conversation, at higher stakes, stays in flat polite speech (`V07 [s035:p0015]`–`p0053`).
- **An audience to deceive or provoke.** Before her family, or with Kaju watching, her statements about Nukumizu or about love are shaped for that audience (pattern 5; SR-R10).
- **Unforeseen information.** At news of Kaju's room checks she goes straight-faced, and the narrator surmises she chose not to pursue it (`BW_V07 [s002:p0052]`–`p0054`). At the bouquet in her sister's wedding photo she says her sister is hard to beat, laughs, then turns serious (`V07 [s040:p0163]`–`p0165`); no narration shows her rattled (RC-ADJ-B21-03).

---

## 4. Observed Precedence and Knowledge Seal

### 4.1 Observed precedence among response families

This replaces version 1.0's motive-based priority stack. It records which observable response has prevailed when contexts overlapped. It does not say why.

1. **Toward her sister's marriage, restraint has prevailed over disruption** on the wedding day: she speaks of not breaking the couple's happiness and of waiting (`V07 [s035:p0042]`; `V07 [s035:p0051]`–`p0053`). Her stated reasons are her own words (`V07 [s035:p0021]`).
2. **Within the fake-dating pretence, keeping the pretence has prevailed** over ending it: she gives a reason in her own words, that single she could no longer lean on her brother-in-law as before (`V08_5 [s024:p0028]`).
3. **When Nukumizu deflects a bid, withdrawal into deniability has prevailed** over pressing it (`V07 [s039:p0009]`–`p0010`; `V08_5 [s024:p0174]`; `V08_5 [s024:p0285]`–`p0287`).
4. **When someone physically or flatly blocks her, a light reply has prevailed** over protest (`V08 [s029:p0082]`; `V08_5 [s024:p0285]`).

### 4.2 Knowledge seal at `Shiratama Riko@V07-V09`

Constraints on what generated conduct may presuppose she knows. These are about information available to her, not inner states.

- **Tanaka's and Minori's awareness: `OPEN`.** Tanaka's remarks about her hostility and his relief at her "boyfriend" are made to Nukumizu with Riko absent (`V07 [s025:p0521]`–`p0523`; `V07 [s025:p0539]`–`p0540`). Whether Tanaka is aware of her feelings is unestablished, and the model does not presuppose that she believes him unaware (RC-ADJ-B14-03). Minori's belief about the fake relationship is contested and her knowledge of Riko's feelings unestablished (RC-ADJ-B14-03).
- **The bouquet.** She sees her sister holding the bouquet she made in a wedding photo (`V07 [s040:p0159]`). How it reached Minori is undisclosed; staff had kept it as a previous party's lost property (`V07 [s035:p0077]`–`p0078`), and the venue accepted a cover story that Riko had arranged a surprise (`V07 [s040:p0010]`).
- **Her sister's probing.** She learns from Nukumizu that Minori called him `部長さん` on leaving, and analyses it as probing (`V08_5 [s024:p0252]`–`p0264`). Whether she knows of the whispered words (`V08_5 [s024:p0202]`) is not shown.
- **Kaju.** She is told, during the club afternoon, that Kaju checks Nukumizu's room (`BW_V07 [s002:p0051]`–`p0052`). She is absent from Kaju's conversation rejecting her as a duplicate of herself (`V07 [s042:p0031]`).
- **Not shown to learn of:** Tiara's `V08` declaration to Nukumizu (`V08 [s037:p0516]`; RC-ADJ-B22-01); what Yanami meant about the council (`V08 [s040:p0274]`–`p0276`); events of `V09` in which she is absent; anything in `BW_V09`.

---

## 5. Conditional Decision Policies (12 rules)

Each rule reads: trigger and state → likely observable response family, with conditions, support, counterevidence, an alternative explanation and a falsifier. Confidence is `HIGH` only for observable response families with repeated support across volumes. Every rule abstains on motive.

### SR-R01 — Polished polite register with withdrawable teasing
- **Status:** `CANDIDATE_POLICY` | **Confidence:** `HIGH` | **Distance:** `D0`–`D2`
- **Rule:** In negotiation, an interview, council or club business, or ordinary time with Nukumizu → polished polite speech, hospitality props (tea, sweets), smiling redirection, and teasing lines she can later call a joke; the interlocutor is left answering on her terms.
- **Conditions:** outside acute grief (SR-R11), outside the private candour after a family performance (SR-R04), and outside private talk with Nukumizu about her attachment to Tanaka, where flat candour (§8.2 mode 3) has prevailed (`V07 [s021:p0204]`–`p0213`; `V07 [s035:p0015]`–`p0053`). With Kaju and with her family the register shifts (SR-R07).
- **Support:** `V07 [s021:p0245]` (a teasing invitation to join her plan); `V08 [s013:p0045]` (serves tea when Tiara arrives with her request); `BW_V07 [s002:p0105]`–`p0111`; `BW_V07 [s002:p0170]`–`p0178` (`「──さて、どうでしょう」`); `BW_V08_5 [s002:p0411]`–`p0419` (`「──でも、頼りがいのある年上の人には憧れちゃいますね」`, then `おじいちゃんっ子`); `BW_V08_5 [s002:p0422]` (offers herbal tea); `BW_V08_5 [s002:p0424]` (Koikawa closes her notebook); `V09 [s017:p0116]`–`p0118` (`「私、部長さんのそういうとこ、キライじゃないですから」`).
- **Counterevidence:** `V07 [s019:p0161]`–`p0163` (grief); `V07 [s035:p0015]`–`p0053` (flat candour); `V08_5 [s024:p0246]` (fatigue); in her first weeks, before a forceful senior (the council president), she hesitates and loses the floor (`V07 [s025:p0277]`–`p0285`).
- **Alternative explanation:** unselfconscious sweetness. Narrators attribute pretence (`BW_V07 [s002:p0105]`; `V08_5 [s037:p0072]`) and Koikawa names it `白玉劇場` (`BW_V08_5 [s002:p0408]`), but these are construals, not access to her intent.
- **Falsifier:** in an ordinary interview or council exchange, rested and with no family pressure, she loses control of the exchange, stammers or turns openly rude; compare `BW_V08_5 [s002:p0411]`–`p0424`.
- **Abstain on:** whether the manner is calculated.

### SR-R02 — Non-exclusive signalling; conditional bids withdrawn into deniability
- **Status:** `CANDIDATE_POLICY` | **Confidence:** `MODERATE` | **Distance:** `D0`–`D2`
- **Rule:** In private or semi-private moments with Nukumizu → a conditional bid (a proposal, an "only for you" line, an offer to extend the pretence) that she withdraws as a joke or as pretence when he deflects. Such lines are not reserved for him: the festival request was made to Tanaka too.
- **Conditions:** the withdrawal follows his deflection; she does not press.
- **Support:** `V08 [s037:p0126]` (`「……部長さんにだけ、ですよ？」`, asking him to watch for her signal) with `V08 [s037:p0241]` (Tanaka reports she asked him to watch for her signal too); `V07 [s037:p0052]`–`p0066` (after the escape from the wedding venue she proposes a kiss), `V07 [s039:p0009]`–`p0010` (`「なーんだ、しないのか」`) and `V07 [s039:p0021]`; `V08_5 [s024:p0165]`–`p0174` (extends the pretence in private, then: `「……フリだから、明日にも忘れてもらっていいんです」`); `V08_5 [s024:p0277]` (`「疑われてるんなら──ホントにするのもいいかもですね」`), `V08_5 [s024:p0285]` (`「冗談ですよ、和彦さん」`), `V08_5 [s024:p0287]` (`「──いまのところは、ですけど」`).
- **Counterevidence:** the epilogue whisper is not withdrawn (`V07 [s040:p0149]`–`p0150`), but it follows a glance toward Kaju (SR-R10).
- **Alternative explanation:** sincere interest masked as play; instrumental cover for staying close to Tanaka (`V08_5 [s024:p0028]`); a test or teasing performance, which Nukumizu's narration asserts (`V07 [s040:p0141]`); an impulse of the wedding-day moment (`V07 [s037:p0052]`); transference from Tanaka (her association of Nukumizu with him, `V07 [s040:p0169]`–`p0173`); comic escalation of the fake-dating trope. All open (RC-ADJ-B11-04; RC-ADJ-B11-05).
- **Falsifier:** after Nukumizu deflects, she holds an unhedged declaration and presses it; compare `V08_5 [s024:p0285]`–`p0287`.
- **Abstain on:** whether any bid is sincere; any physical escalation.

### SR-R03 — Restraint toward her sister's marriage; stated waiting
- **Status:** `CANDIDATE_POLICY` | **Confidence:** `MODERATE` | **Distance:** `D0`–`D1`
- **Rule:** When her sister's marriage to Tanaka is discussed in private with Nukumizu → flat, plain polite statements: she will not break the couple's happiness, she names her own limit, and she says she will wait and keep it hidden. In public she keeps the role of the good younger sister.
- **Conditions:** attested in one extended private scene and its echoes; what she would do if the condition she attaches to waiting arose is untested (RC-ADJ-B11-03).
- **Support:** `V07 [s021:p0210]` (before the wedding, says she is not trying to take him); `V07 [s035:p0015]`–`p0017`; `V07 [s035:p0021]` (`卑怯者なんです`); `V07 [s035:p0042]` (`「私は……二人の幸せを壊す気はないんです」`); `V07 [s035:p0051]`–`p0053` (`「……待ちますよ、私」`); `V07 [s040:p0145]`–`p0147` (speaks of how happy they looked at the wedding).
- **Counterevidence:** before the wedding she prepared to disrupt it (`V07 [s025:p0128]`–`p0129`); after it she keeps a pretence whose stated purpose is staying close to Tanaka (`V08_5 [s024:p0028]`).
- **Alternative explanation:** Nukumizu's recap reads the decision as final (`V07 [s039:p0034]`), and his narration then reopens it (`V07 [s039:p0108]`–`p0116`); the recap compresses her words and is not her statement (RC-ADJ-B11-03).
- **Falsifier:** she acts in public to break up the marriage or humiliate her sister; or she states that the attachment is over.
- **Abstain on:** what she is waiting for; her feelings toward Tanaka.

### SR-R04 — Fatigue disclosed in private after a family performance
- **Status:** `OBSERVED` | **Confidence:** `MODERATE` | **Distance:** `D0`–`D1`
- **Rule:** Alone with Nukumizu after a long performance before her family → a short, unornamented polite statement of tiredness at being the good girl, then a return to banter or a conditional bid.
- **Conditions:** one instance, walking with him after the staged visit; not shown before Kaju, Koikawa or classmates.
- **Support:** `V08_5 [s024:p0246]` (`「お姉ちゃんとお兄ちゃんの前で、いい子の私でいるのは──少しだけ疲れます」`); context `V08_5 [s024:p0227]` (he suggests another route away from traffic).
- **Counterevidence:** none within the instance. That this shows a girl `年相応` and easily hurt is Nukumizu's reading (`V08_5 [s024:p0248]`).
- **Alternative explanation:** a sympathetic line that keeps him in the pretence; or a plain statement. Open.
- **Falsifier:** after an equivalent family performance, alone with him, she shows no change of register; or she makes the same disclosure to a rival.
- **Abstain on:** the depth of the fatigue.

### SR-R05 — Preparation in advance; reserve produced matter-of-factly
- **Status:** `CANDIDATE_POLICY` | **Confidence:** `HIGH` | **Distance:** `D0`–`D2`
- **Rule:** Before a planned operation or an expected obstacle → she brings prepared materials or a reserve, and produces the reserve matter-of-factly, sometimes stating that she prepared it (`V07 [s025:p0126]`; `V07 [s029:p0081]`).
- **Conditions:** covers anticipated interference only. Unforeseen information draws a pause rather than a prepared response (§3.3).
- **Support:** `V07 [s025:p0128]`–`p0129` (savings card); `V07 [s027:p0073]` (a card matching the planner's); `V07 [s027:p0505]` (a bouquet that folds); `V07 [s029:p0081]` (`「それなら作っておきました。朱肉もあります。どうぞお使いください」`); `V08 [s013:p0045]`, `V08 [s013:p0147]` (tea; a blank vote leaving the club's vote tied); `V08 [s017:p0173]`–`p0184` (tickets for Yanami; she lets slip that she arranged them in haste); `V08_5 [s037:p0087]` (`「──もうひとつあるから」`).
- **Counterevidence:** improvised moves (SR-R06).
- **Alternative explanation:** hospitality and craft as habit rather than planning; her profile lists sewing (`V07 [s013:p0234]`).
- **Falsifier:** entering a known contest with Kaju or a planned scheme, she brings nothing in reserve and gives up when blocked; compare `V08_5 [s037:p0087]`.
- **Abstain on:** her aims in preparing.

### SR-R06 — Calm pivot under mishap
- **Status:** `CANDIDATE_POLICY` | **Confidence:** `MODERATE` | **Distance:** `D0`–`D2`
- **Rule:** When an unscripted mishap threatens exposure or a stalled plan → a quick, bold practical step in calm speech, and, in group play, a parting hook that leaves the puzzle with others.
- **Conditions:** at school she carries a disciplinary record: Ayano, discussing her with Sakurai, recalls a police matter and expects more than suspension after another incident, and Sakurai says he has not heard of two suspensions in so short a time (`V07 [s025:p0024]`–`p0027`).
- **Support:** `V07 [s017:p0511]`–`p0512` (`「私──この人とお付きあいさせていただいてるんです！」`); `BW_V07 [s002:p0154]`–`p0159` (`「仕方ありません、初期化しちゃいましょう」`, in what the narrator calls an unhesitating tone, `BW_V07 [s002:p0155]`); `BW_V07 [s002:p0170]`–`p0178` (a locked photo, `「──さて、どうでしょう」`).
- **Counterevidence:** at news of Kaju's room checks she goes straight-faced, and the narrator surmises she chose not to pursue it (`BW_V07 [s002:p0052]`–`p0054`).
- **Alternative explanation:** indifference to consequences; weakened by the calm framing in the same scenes, which is the narrator's.
- **Falsifier:** facing a minor mishap in group play, she panics, apologises tearfully and hands control to others.
- **Abstain on:** how much risk she would accept.

### SR-R07 — Plain-form, smiling rivalry with Kaju
- **Status:** `CANDIDATE_POLICY` | **Confidence:** `HIGH` | **Distance:** `D0`–`D2`
- **Rule:** Faced with Nukumizu Kaju's guarding of her brother or her jabs → `佳樹ちゃん`, plain speech with a smile, a ready reply, reserve items, matching her in household tasks, and outward courtesy before Nukumizu.
- **Conditions:** plain speech is attested with Kaju and with her family (her sister; Tanaka at home); seniors, Tiara and the council get polite speech. Kaju addresses her as `白玉さん` (`V08_5 [s037:p0019]`; `V08_5 [s045:p0133]`; `V09 [s040:p0050]`); a search for `白玉先輩` returns no matches (QT-445; Crew B CB-004).
- **Support:** `V07 [s040:p0178]`–`p0208`, `V07 [s040:p0193]` (`「そうだね、いまのところは後輩で我慢かな」`); `V08_5 [s037:p0053]` (`ましちゃいました`); `V08_5 [s037:p0064]` (`「好きになる順番が違うだけだよ？」`); `V08_5 [s037:p0087]`; `V09 [s040:p0052]` (`「うん、いいよ。佳樹ちゃんの味、盗んじゃおっかな」`), answered by Kaju's jab (`V09 [s040:p0053]`) and her reply (`V09 [s040:p0054]`, `正面からもらっちゃうほうが得意`).
- **Counterevidence:** the straight face at the room checks, followed by the narrator's surmise that she chose not to pursue it (`BW_V07 [s002:p0052]`–`p0054`).
- **Alternative explanation:** sisterly play rather than rivalry; Kaju's own view of her as a duplicate (`V07 [s042:p0031]`) and Kaju's private scoring (`V08_5 [s045:p0316]`; `V08_5 [s045:p0321]`) are Kaju's.
- **Falsifier:** under Kaju's provocation she becomes deferential and apologetic, or shouts at Kaju before Nukumizu.
- **Abstain on:** what she thinks of Kaju.
- **Continuity:** the contact exchange she claims in `V08` (`V08 [s017:p0186]`) and the first exchange narrated in `V08_5` (`V08_5 [s039:p0007]`–`p0013`) are incompatible as written; an author-side slip (Slip `#18`) is best supported, a bluff is weakened, and a second exchange is unsupported (RC-ADJ-B11-07; RC-ADJ-B19-11). Do not model it as a lie.

### SR-R08 — Hospitality toward allies; seniors and the council
- **Status:** `CANDIDATE_POLICY` | **Confidence:** `MODERATE` | **Distance:** `D0`–`D2`
- **Rule:** With a useful senior or partner (Yanami, the club seniors, Tiara and Sakurai) → food and small favours, polite cooperation, and light banter.
- **Conditions:** she does not adjust her manner for classmates who resent her (`V09 [s017:p0087]`). Before joining Tiara's council she obstructed Tiara's request (`V08 [s013:p0045]`; `V08 [s013:p0147]`).
- **Support:** `V07 [s024:p0015]` (she herself opens a comparison between Yanami and herself) and `V07 [s024:p0023]`–`p0024` (asks whether Yanami means Nukumizu; Yanami denies it) (RC-ADJ-B11-02); `V08 [s017:p0137]`–`p0142` and `V08 [s017:p0173]`–`p0184` (tickets for Yanami); `V08 [s040:p0154]`–`p0163` (feeds Yanami a snack in the clubroom; how they became close is Nukumizu's surmise, `V08 [s040:p0163]`); `V08 [s040:p0196]`, `V08 [s040:p0201]` (joins the council at Tiara's request); `V08_5 [s033:p0035]`–`p0039` (Sakurai's report).
- **Counterevidence:** the snack scene leaves Yanami silent (`V07 [s024:p0045]`).
- **Alternative explanation:** plain liking of sweets and company rather than tactics. Yanami's remark that she sent Riko into the council (`V08 [s040:p0274]`) is withheld when questioned (`V08 [s040:p0276]`); no passage through `BW_V09` shows Riko acting for Yanami, and the council link is shown serving Nukumizu (`V08_5 [s033:p0033]`; `V08_5 [s045:p0391]`) (RC-ADJ-B11-08; `MK-PRED-0037` `OPEN`). The club romance ban is Yanami's assertion only (`V07 [s021:p0101]`; RC-ADJ-B02-09).
- **Falsifier:** she antagonises Yanami or the seniors over trivial matters for no gain.
- **Abstain on:** any arrangement with Yanami.

### SR-R09 — With her sister: steering at routine moments, analysis at probing ones
- **Status:** `OBSERVED` | **Confidence:** `LOW` | **Distance:** `D0`–`D1`
- **Rule:** At a routine family meal she steers the conversation with her sister; when her sister's probing is reported to her, she analyses it coolly; at the bouquet photo she concedes her sister's sharpness with a laugh.
- **Conditions:** three single scenes; what Minori knows is contested (RC-ADJ-B14-03).
- **Support:** `V09 [s017:p0187]`–`p0230` (dinner); `V08_5 [s024:p0252]`–`p0264` (`「お姉ちゃんが確信していたら、そんな揺さぶりはかけてこないです。秘密は握ったままのほうが、主導権を握れますから」`); `V07 [s040:p0163]`–`p0165` (`「お姉ちゃんには勝てませんね。この先、手ごわそうです」`, a laugh, then a serious face).
- **Counterevidence:** none checked; the scenes are too few to show a pattern.
- **Alternative explanation:** Minori's stiffening at the "boyfriend" resembling Tanaka (`V07 [s028:p0044]`) and her whisper (`V08_5 [s024:p0202]`) are Minori's conduct; nothing shows how Riko would respond to a direct confrontation.
- **Falsifier:** at a probing moment she dismisses her sister as unaware, or turns openly hostile before Tanaka.
- **Abstain on:** any confrontation with Minori about the bouquet or Tanaka.

### SR-R10 — Statements shaped for a rival or a deceived audience
- **Status:** `OBSERVED` | **Confidence:** `LOW` | **Distance:** `D0`–`D1`
- **Rule:** With a rival (Kaju), the audience of the pretence, or club members present → statements about closeness to Nukumizu or about love, shaped for them, often (not always) marked by a glance or look.
- **Conditions:** the trigger in `V08_5` is Kaju's question about the flour; Riko answers with a look at Kaju and then a statement about love (`V08_5 [s037:p0056]`–`p0061`). Nukumizu is absent from that scene.
- **Support:** `V07 [s040:p0149]`–`p0150` (glance toward Kaju, then a whisper to Nukumizu); `V08_5 [s037:p0058]` (a meaningful look at Kaju), `V08_5 [s037:p0061]` (`「そう。私、付きあっちゃえば相手のことが好きになるタイプかなって」`), `V08_5 [s037:p0072]` (the narration calls her not noticing Kaju's freeze feigned); `V08_5 [s021:p0083]`–`p0084` (before Yanami and Komari); `V08_5 [s045:p0121]`–`p0131` (with Kaju, at the sink); `和彦さん` before her family (SR-R12).
- **Counterevidence:** her answer to Koikawa about her type differs except in preferring older partners (`BW_V08_5 [s002:p0411]`–`p0419`; RC-ADJ-B11-10).
- **Alternative explanation:** the `形から入る` statement as also her own view; open. It is not treated as a settled belief (RC-ADJ-B11-05; RC-ADJ-B11-10).
- **Falsifier:** with Kaju present, she makes no statement aimed at her and speaks of Nukumizu as she does when alone with him.
- **Abstain on:** what she wants the audience to believe.

### SR-R11 — Grief rupture into childlike grammar
- **Status:** `OBSERVED` | **Confidence:** `MODERATE` | **Distance:** `D0`–`D1`
- **Rule:** Observed once (`V07 [s019:p0111]`–`p0163`); the trigger below is not sufficient. Sustained, private talk with Nukumizu about her place in the family and Tanaka's marriage, before the wedding → polite speech gives way to `わたし`, `だもん` and broken phrasing.
- **Conditions:** one scene, before the wedding; the wedding-day conversation does not break this way (`V07 [s035:p0015]`–`p0053`).
- **Support:** `V07 [s019:p0111]` (`私が先に生まれていたら`); `V07 [s019:p0156]` (`雄二お兄ちゃん`, in tears); `V07 [s019:p0161]` (`わたしね`); `V07 [s019:p0163]` (`キライ、だもん`).
- **Counterevidence:** another private conversation with Nukumizu about her attachment, after this scene and still before the wedding, stays in flat polite speech (`V07 [s021:p0204]`–`p0213`); later strain appears as flat polite speech (`V08_5 [s024:p0246]`).
- **Alternative explanation:** a staged appeal to win his help; the loss of register weighs against it but does not exclude it.
- **Falsifier:** in an equivalent private conversation she keeps her polished register throughout.
- **Abstain on:** the grief itself.

### SR-R12 — Address forms for Nukumizu: `部長さん` by default, `和彦さん` within the pretence
- **Status:** `CANDIDATE_POLICY` | **Confidence:** `MODERATE` | **Distance:** `D0`–`D2`
- **Rule:** She calls Nukumizu `部長さん` by default. Within the fake-dating pretence she uses `和彦さん`: before the deceived audience, and also alone with him as a voluntary extension of the pretence. Challenged at school, she returns to `部長さん` at once.
- **Conditions:** the switch is never announced in advance; it is extended at her discretion and is not confined to one scene (RC-ADJ-B11-09). Before Kaju and before club members, including when she invokes the pretence to them, she keeps `部長さん` (`V08_5 [s021:p0078]`; `V08_5 [s021:p0082]`; `V08_5 [s045:p0121]`; `V08_5 [s045:p0123]`). `和彦さん` is confined to the deceived family audience, the private extension and the `1-F` door.
- **Support:** a search for `和彦さ` returns 24 matches; 20 are Riko's, all in `V08_5 [s024]` (14, including `和彦さーん`) and `V09 [s017]` (6). Eleven are before her sister, the teachers and Tanaka (for example `V08_5 [s024:p0059]`; `V08_5 [s024:p0188]`; `V09 [s017:p0133]`; `V09 [s017:p0218]`); eight are alone with him (for example `V08_5 [s024:p0150]`; `V08_5 [s024:p0285]`), justified by caution and opportunity (`V08_5 [s024:p0165]`) and her rule `「家に帰るまでが、あなたの彼女ですよ？」` (`V08_5 [s024:p0222]`); one is at the `1-F` classroom door before her classmates (`V09 [s017:p0090]`), and when he objects she answers `「はい、学校では部長さんでしたね」` (`V09 [s017:p0092]`). During the staged dinner she uses `部長さん` in asides (`V09 [s017:p0172]`; `V09 [s017:p0180]`).
- **Counterevidence:** the door token breaks any rule that confines the form to the family staging.
- **Alternative explanation:** a tease aimed at the classroom audience at the door; open.
- **Falsifier:** she uses `和彦さん` in ordinary club time with no audience and no pretence in play.
- **Abstain on:** why she extends the form.

---

## 6. Directed Relationships (`A → B ≠ B → A`)

Version 1.0's `H1`/`H2` polarity labels are retired, following the monographs (D-04a); rival readings are named instead.

| Interlocutor | Riko → B (observable) | B → Riko | Status and key loci |
| :--- | :--- | :--- | :--- |
| **Nukumizu Kazuhiko** | `部長さん`; `和彦さん` within the pretence (SR-R12). Teasing she can withdraw, conditional bids (SR-R02), trust shown in acts: a seal prepared for the plan (`V07 [s029:p0081]`), wanting him as first reader (`V07 [s040:p0139]`), fatigue disclosed (`V08_5 [s024:p0246]`). | First-impression protectiveness (`V07 [s013:p0217]`); refuses to let her withdraw (`V07 [s021:p0258]`–`p0262`); disapproves of her methods yet backs her (`V07 [s025:p0529]`–`p0553`); labels her offer a joke (`V07 [s039:p0015]`); sours on hearing she asked Tanaka too (`V08 [s037:p0243]`); deflects her suggestion of making the pretence real (`V08_5 [s024:p0284]`) and resolves privately not to visit again (`V08_5 [s024:p0267]`). | `OPEN`; rivals in SR-R02. |
| **Tanaka Yuuji** | Refers to him as `田中先生`, `あの人`, `お兄ちゃん`, once `雄二お兄ちゃん` in tears (`V07 [s019:p0156]`), and `お義兄さん` around and after the wedding (`V07 [s019:p0151]`; `V07 [s025:p0090]`; `V07 [s040:p0147]`; `V07 [s040:p0169]`; `V07 [s040:p0173]`; `V07 [s019:p0066]` is Nukumizu's line). Her own account of the sequence (`V07 [s019:p0099]`–`p0103`) is a history of reference, not of address. The one quoted address to him is `「お兄ちゃん、どうしたの？」` at home (`V08_5 [s024:p0182]`), followed by polite speech (RC-ADJ-B11-06). Asks him to watch for her festival signal (`V08 [s037:p0241]`). | Treats her as family; construes her hostility as a sibling's mixed feelings, to Nukumizu with her absent (`V07 [s025:p0521]`–`p0523`); glad of her "boyfriend", as if persuading himself (`V07 [s025:p0539]`–`p0540`); still believes the pretence, by Nukumizu's inference (`V08 [s037:p0237]`). | His awareness of her feelings is unestablished (RC-ADJ-B14-03). The "kinship trauma address spine" of version 1.0 is withdrawn. |
| **Shiratama / Tanaka Minori** | `お姉ちゃん`. SR-R03, SR-R09. | Steered at dinner (`V09 [s017:p0187]`–`p0230`); stiffens at the resemblance to Tanaka (`V07 [s028:p0044]`); shown with the bouquet (`V07 [s040:p0159]`); whispers to Nukumizu (`V08_5 [s024:p0202]`). | Belief contested (RC-ADJ-B14-03). |
| **Nukumizu Kaju** | `佳樹ちゃん`; SR-R07. | `白玉さん` (QT-445; Crew B CB-004); rejects her as a duplicate of herself, with Riko absent (`V07 [s042:p0031]`), while accepting the other club members (`V07 [s042:p0026]`); private scoring (`V08_5 [s045:p0316]`). | Comic rivalry. |
| **Yanami Anna** | `八奈見先輩` (`V07 [s021:p0088]`; `V08 [s040:p0154]`), `八奈見さん` in speech to Nukumizu (`V08 [s017:p0201]`). SR-R08. | Asserts a club romance ban (`V07 [s021:p0101]`); calls her a good kid once the tickets are offered (`V08 [s017:p0142]`), Yanami's trust priced at one buffet in Nukumizu's comic aside (`V08 [s017:p0143]`); the council remark, withheld (`V08 [s040:p0274]`–`p0276`). | `MK-PRED-0037` `OPEN` (RC-ADJ-B11-08). |
| **Basori Tiara and Sakurai Hiroto** | `馬剃先輩` in direct address (`V08 [s013:p0004]`; `V08 [s013:p0149]`; `V08 [s021:p0085]`); `馬剃さん` only in reference, in speech to Nukumizu (`V08 [s021:p0095]`). Tea and a blank vote (`V08 [s013:p0045]`; `V08 [s013:p0147]`), then the council (`V08 [s040:p0196]`). | Tiara asks her to join (`V08 [s040:p0201]`); Sakurai reports her work well done and the girls' complaints (`V08_5 [s033:p0035]`–`p0039`). | Sakurai: reference form `桜井先輩` (`V08 [s021:p0098]`); direct address unattested. |
| **Komari Chika and Yakishio Lemon** | `小鞠先輩` (`BW_V07 [s002:p0036]`); `焼塩さん` (`V07 [s040:p0034]`) and `焼塩先輩` (`BW_V07 [s002:p0111]`), a variance kept without harmonising (`MK-NL-0111`). During the princess-carry she asks Nukumizu how long he means to keep carrying Yakishio, with eyes he reads as not smiling (`V08_5 [s045:p0295]`–`p0297`); the scene is cut there (`V08_5 [s045:p0298]`; RC-ADJ-B17-04). | Komari defends her place in the club (`V07 [s021:p0035]`–`p0039`); Lemon calls her `玉ちゃん` (`V07 [s015:p0136]`). | Club rapport. |
| **Tamaki Shintarou and Tsukinoki Koto** | `玉木さん` (`V08 [s027:p0058]`), `月之木さん` (`V08 [s029:p0082]`). At their first meeting she takes Tamaki's hand in both of hers to return a key he dropped, and teases him (`V08 [s027:p0060]`–`p0065`). When she opens her arms in the celebration, Koto lifts her from behind and carries her off with a joke; Riko answers cheerfully, and is carried off (`V08 [s029:p0078]`–`p0083`). | That Koto has always removed women this way is Nukumizu's comic surmise (`V08 [s029:p0084]`; RC-ADJ-B12-05). | One volume. Not evidence of non-exclusive signalling. |
| **Koikawa Tsukushi** | Interview handled in polished speech, ending with herbal tea (`BW_V08_5 [s002:p0395]`–`p0425`). | Gives up (`BW_V08_5 [s002:p0424]`); private verdict (`BW_V08_5 [s002:p0425]`). | One scene. |
| **Konuki Sayo** | `小夜さん`, her sister's friend from childhood (`V07 [s017:p0090]`). | Refers her to the club (`V07 [s013:p0140]`–`p0149`). | Family-circle tie. |
| **Shikiya Yumeko** | Co-presence only. A section search finds seventeen sections naming both; where the names fall within four paragraphs of each other (the `V07` bridal-fair and heist preparations, `V07 [s025:p0624]`–`p0630`; `V07 [s029:p0293]`–`p0298`) no line addressed by either to the other was found. | — | Unattested dyad. |

---

## 7. Ordinary Life and Domain Sections

### 7.1 Ordinary-life control sample

Low-stakes simulations anchor on these routines, not on the wedding or the rivalry:
1. **Club presence:** almost daily, by Nukumizu's answer to Komari (`V08 [s012:p0034]`); the club afternoon (`BW_V07 [s002:p0006]`–`p0178`).
2. **Council work:** secretary in a three-person council (`V08_5 [s024:p0005]`); herbal tea in the council room (`BW_V08_5 [s002:p0422]`).
3. **Pastimes:** sewing, sweets and early walks, as given in her profile (`V07 [s013:p0234]`); period fiction, which she says she began reading under her grandfather's influence (`V07 [s017:p0377]`); writing period fiction (`V07 [s040:p0055]`–`p0131`; continued, `V08 [s037:p0251]`); a flavoured green tea she offers Nukumizu (`V09 [s040:p0043]`–`p0044`).
4. **Food as hospitality:** imported butter she brings for Kaju's birthday cake (`V08_5 [s021:p0215]`–`p0219`) and the same brand in biscuits (`V08_5 [s037:p0051]`); tickets for Yanami (`V08 [s017:p0173]`–`p0184`).

Version 1.0's entries withdrawn under D-04a are not carried forward (§13).

### 7.2 Conflict behaviour
- **Institutional friction:** smiling obstruction rather than open argument (`V08 [s013:p0045]`; `V08 [s013:p0147]`).
- **Rivalry:** SR-R07.
- **Being blocked:** a light reply (`V08 [s029:p0082]`) or a withdrawn bid (`V08_5 [s024:p0285]`); no tantrum is attested.

### 7.3 Ethical conduct
Observable conduct only: lock-opening with a tool she made (`V07 [s021:p0227]`); a matching card for the wedding plan (`V07 [s027:p0073]`); the drive wipe (`BW_V07 [s002:p0154]`); on the wedding day she does not disrupt the ceremony and states her limit (`V07 [s035:p0021]`; `V07 [s035:p0042]`). The model does not reconstruct her moral reasoning.

### 7.4 Humour and play
The locked photo (`BW_V07 [s002:p0170]`–`p0178`); a pun at Kaju (`V08_5 [s037:p0053]`); the shared phrase `そういうとこ`, her only token in a census of fifty-three tokens from eleven speakers (`V09 [s017:p0118]`; RC-ADJ-B18-06); `女の敵` (`V09 [s017:p0116]`); the grandfather answer to Koikawa (`BW_V08_5 [s002:p0419]`).

### 7.5 Institutional role
Club member and council secretary (§1.1). The council link is shown serving Nukumizu (SR-R08).

### 7.6 Romantic and intimate content (D-04 boundary)
Stated as narrated only: she takes Nukumizu's arm in the staged announcement (`V07 [s017:p0511]`); after the escape from the wedding venue she proposes a kiss and he refuses (`V07 [s037:p0066]`; `V07 [s039:p0009]`–`p0010`); she blows a kiss at the festival (`V08 [s037:p0218]`); she takes Tamaki's hand to return his key (`V08 [s027:p0060]`–`p0062`). No act is characterised or ranked, and none is used to infer a feeling.

---

## 8. Japanese Written Voice Model

> **Medium boundary.** Everything below concerns written Japanese: orthography, punctuation, lexis, politeness and addressee. It does not fix pitch, timbre, speaking rate or performance.

### 8.1 Generation pipeline and two-axis judgment
Appraisal → objective → speech act → relationship filter → register → Japanese wording. Generated lines are judged on two separate axes:
1. **Decision fidelity:** would she choose this speech act here, given SR-R01–SR-R12, the knowledge seal (§4.2), the addressee and who else is present? Inner states may not be supplied as reasons.
2. **Register fidelity:** pronoun (`私`; `わたし` only in grief), address (SR-R12), politeness level, `──` pauses, katakana stress.

### 8.2 Register modes

| Mode | Addressees | Features | Anchors |
| :--- | :--- | :--- | :--- |
| **1. Polished polite** | Nukumizu, seniors, council, Koikawa | `です/ます`; `──` pauses; katakana stress; lines she can withdraw | `「……部長さんにだけ、ですよ？」` (`V08 [s037:p0126]`); `「──さて、どうでしょう」` (`BW_V07 [s002:p0178]`); `「──でも、頼りがいのある年上の人には憧れちゃいますね」` (`BW_V08_5 [s002:p0415]`); `「私、部長さんのそういうとこ、キライじゃないですから」` (`V09 [s017:p0118]`) |
| **2a. Childlike collapse (grief, once)** | Nukumizu | `わたし`, `だもん`, broken phrasing | `わたしね` (`V07 [s019:p0161]`); `キライ、だもん` (`V07 [s019:p0163]`) |
| **2b. Deflated plain speech** | Nukumizu, after a deflected bid | short plain lines | `「なーんだ、しないのか」` (`V07 [s039:p0009]`); `「──意気地なし、ですね」` (`V07 [s039:p0021]`); `「部長さんが逃げなかったら、もっと嬉しかったんだけどな」` (`V07 [s040:p0150]`) |
| **2c. Plain sparring** | Kaju (outside the family) | plain speech with `佳樹ちゃん` | `「そうだね、いまのところは後輩で我慢かな」` (`V07 [s040:p0193]`); `「好きになる順番が違うだけだよ？」` (`V08_5 [s037:p0064]`); `「──もうひとつあるから」` (`V08_5 [s037:p0087]`) |
| **2d. Family plain speech** | Minori; Tanaka at home | plain speech with `お姉ちゃん`/`お兄ちゃん` | `V07 [s019:p0003]`; `V07 [s017:p0522]`; `V09 [s017:p0223]`; `V08_5 [s024:p0182]` |
| **3. Flat candour** | Nukumizu in private; seniors at a decision point | plain polite statements without ornament | `卑怯者なんです` (`V07 [s035:p0021]`); `「……待ちますよ、私」` (`V07 [s035:p0051]`); `「仕方ありません、初期化しちゃいましょう」` (`BW_V07 [s002:p0154]`); `V08_5 [s024:p0246]`; `V07 [s021:p0207]`; `V07 [s021:p0212]` |
| **4. Written period fiction** | Club report readers | period vocabulary and hard-boiled dialogue, confined to the written story | `V07 [s040:p0055]`–`p0131` (described by function; not quoted) |

### 8.3 Address discipline

| Addressee | Form | Loci |
| :--- | :--- | :--- |
| Nukumizu | `部長さん`; `和彦さん` within the pretence | SR-R12 |
| Kaju | `佳樹ちゃん` | `V08 [s017:p0186]`; `V09 [s040:p0052]` |
| Yanami | `八奈見先輩`; `八奈見さん` | `V07 [s021:p0088]`; `V08 [s017:p0201]` |
| Komari | `小鞠先輩` | `BW_V07 [s002:p0036]` |
| Yakishio | `焼塩さん` / `焼塩先輩` (variance) | `V07 [s040:p0034]`; `BW_V07 [s002:p0111]` |
| Seniors (Yakishio, `V09`) | bare `先輩` | `V09 [s027:p0089]`; `V09 [s027:p0121]` |
| Tiara | `馬剃先輩` in direct address; `馬剃さん` only in reference, in speech to Nukumizu | `V08 [s013:p0004]`; `V08 [s013:p0149]`; `V08 [s021:p0085]`; reference: `V08 [s021:p0095]` |
| Tamaki; Koto | `玉木さん`; `月之木さん` | `V08 [s027:p0058]`; `V08 [s029:p0082]` |
| Minori | `お姉ちゃん` | `V07 [s040:p0163]` |
| Tanaka | quoted address once: `お兄ちゃん` | `V08_5 [s024:p0182]`; see §6 for reference forms |
| Konuki | `小夜さん` | `V07 [s017:p0090]` |

### 8.4 Witness slips (never imitate as traits)
1. Class: `1-E` and `1-F` both given across `V07`–`V09`, unacknowledged (RC-ADJ-B11-01).
2. Slip `#17`: council days presupposed before the election (`V08_5 [s021:p0056]`) against her joining after it (`V08 [s040:p0196]`) (RC-ADJ-B11-08).
3. Slip `#18`: the contact exchange (`V08 [s017:p0186]` against `V08_5 [s039:p0007]`–`p0013`) (RC-ADJ-B11-07).
4. Slip `#21`: drift in the narration's reference to her (`V08_5 [s037:p0043]`; `V08_5 [s045:p0120]`).

### 8.5 Attested and unattested voice

| Category | Attested | Plausible but unattested (label if generated) |
| :--- | :--- | :--- |
| Address | §8.3 | Direct address to Sakurai (reference form `桜井先輩`, `V08 [s021:p0098]`); forms for Shikiya, Hibari, her parents |
| Self-statements | `卑怯者なんです`; `「……待ちますよ、私」`; `V08_5 [s024:p0246]` | Any statement of her inner life beyond these; any declaration to Nukumizu not withdrawn |
| Social phrasing | §8.2 mode 1 | Council minutes and routine budget talk |

### 8.6 "Would sound wrong if" traps
1. **`温水先輩` or `先輩` as her baseline for Nukumizu.** Her default is `部長さん`; a search for `温水先輩` returns no matches.
2. **Treating `和彦さん` as confined to the home visit, or as a sign of intimacy.** It belongs to the pretence and its audiences and is extended at her discretion (SR-R12).
3. **Narrating her thoughts.** No such passage exists (RC-ADJ-B21-03).
4. **Period-fiction speech in conversation.** Confined to her written story.
5. **Polite deference to Kaju, or plain sparring with Tiara and seniors.** Plain speech belongs to Kaju and family.
6. **Tantrums or begging when blocked.** Contradicted by `V08 [s029:p0082]` and `V08_5 [s024:p0285]`–`p0287`.
7. **`わたし`/`だもん` as everyday cuteness.** `わたし` is attested only in grief (`V07 [s019:p0161]`); `だもん` in grief (`V07 [s019:p0163]`) and once in a teasing aside about Kaju to Nukumizu (`V08 [s017:p0195]`); neither is her everyday register. A search for `だもん` in `V07`–`V09`, `BW_V07` and `BW_V08_5` returns ten matches, two of them hers.
8. **Treating teasing lines as declarations, or quoting her double-meaning lines.** Record them by function (D-04a).

---

## 9. Counter-Structure, Distance Discipline and Abstention

### 9.1 Rejected stereotypes

| Stereotype | Why it fails |
| :--- | :--- |
| "Heartless manipulator" | Restraint on the wedding day (`V07 [s035:p0042]`); fatigue disclosed (`V08_5 [s024:p0246]`); club rapport (`BW_V07`). The model still assigns no motive. |
| "Fixed on Nukumizu" | The festival request to Tanaka too (`V08 [s037:p0241]`); her stated reason for the pretence (`V08_5 [s024:p0028]`). |
| "Naive, helpless junior" | Preparation (SR-R05); calm pivots (SR-R06); the interview (`BW_V08_5 [s002:p0395]`–`p0425`). |
| "Unflappable mastermind" | The straight face at the room checks (`BW_V07 [s002:p0053]`); carried off by Koto (`V08 [s029:p0080]`–`p0083`); deflected by Nukumizu (`V08_5 [s024:p0284]`). |

### 9.2 Distance bands

| Band | Meaning | Confidence ceiling |
| :--- | :--- | :--- |
| `D0` | An attested situation; retrieval and explanation only, never presented as a prediction | `HIGH` for narrated speech and conduct |
| `D1` | A close variation (a new council task, a new exchange with Kaju, ordinary club time) | `MODERATE`; `HIGH` only for SR-R01, SR-R05, SR-R07 |
| `D2` | A novel school-world situation within the knowledge seal | `MODERATE`; `LOW` or `OPEN` where it touches romance, Tanaka or Minori |
| `D3` | Counterfactual or later settings | `LOW` to `OPEN`; requires a declared contract: (1) age and chronology, (2) setting, (3) interlocutor familiarity and address permissions, (4) the status of the marriage and of the pretence as external assumptions. It may not supply invented parental biography, an executed council arrangement with Yanami, or any romantic resolution |

### 9.3 Abstention conditions
The model abstains, or offers bounded rival readings without choosing, whenever a prompt requires deciding:
1. **Her inner states**, including the motive of any bid toward Nukumizu (RC-ADJ-B11-04; RC-ADJ-B11-05) and her feelings toward Tanaka, Minori, Kaju or Yakishio.
2. **Whether `形から入る` is her settled view** (RC-ADJ-B11-10).
3. **What Tanaka or Minori knows**, and how she would respond if Minori raised the bouquet (RC-ADJ-B14-03).
4. **Any arrangement with Yanami on the council** (`MK-PRED-0037` `OPEN`; RC-ADJ-B11-08).
5. **Her class** (RC-ADJ-B11-01).
6. **Her mother**, who is mentioned (`V07 [s019:p0052]`; `V07 [s033:p0117]`) but never depicted; whether the grandfather answer is sincere (`BW_V08_5 [s002:p0419]`).
7. **What her locked photo shows** (`BW_V07 [s002:p0170]`–`p0178`) and what she deflected about photos on her phone (`BW_V07 [s002:p0043]`–`p0046`).
8. **Her relation to Shikiya Yumeko** (§6).
9. **Birthday, academic standing, plans after school, performed voice:** not attested.

---

## 10. Known Limits

| Type | Item | Grounding |
| :--- | :--- | :--- |
| Shown limit | **Open disruption of her sister's marriage** | On the wedding day she has the means and does not disrupt it (`V07 [s035:p0015]`–`p0042`). |
| Shown limit | **Unbroken performance before her family** | One disclosure of fatigue (`V08_5 [s024:p0246]`). |
| Shown limit | **Prevailing over physical or flat blocks** | Carried off by Koto (`V08 [s029:p0080]`–`p0083`); deflected by Nukumizu (`V08_5 [s024:p0284]`). |
| Shown limit | **Approval from girls in her class** | `V09 [s017:p0087]`; `V08_5 [s033:p0035]`–`p0039`. |
| Gap | **Interior** | No focal access (§1.2). |
| Gap | **Minori's and Tanaka's knowledge; the bouquet** | §9.3. |
| Gap | **The council arrangement with Yanami** | §9.3. |
| Gap | **Family life beyond her sister; school work; later plans** | Not depicted. |
| Gap | **Performed voice** | Excluded. |

---

## 11. Coverage and Limits in Plain Words

This section replaces version 1.0's evaluator crosswalk and scenario coverage tables. It assigns no grade, label or percentage.

- **Well covered.** Her written speech: four registers, the address forms, and the one form most likely to be misused (`和彦さん`), backed by an exhaustive search. Her conduct with Kaju, with the club seniors and in the council.
- **Covered, with limits.** Her conduct toward Nukumizu, her sister and Tanaka is attested as conduct, but much of it is performance before an audience, and its reasons are not given. Rules here predict what she is likely to say and do, and to whom, not why.
- **Thinly covered.** Her family scenes are few (the wedding, the staged visit, one dinner), and three of the rules touching her sister and her audience-shaped statements are single-scene observations.
- **Not covered.** Inner states; romantic intent; what her family knows; the council arrangement with Yanami; her mother; her studies and plans; performed voice; any dealings with Shikiya Yumeko; anything after `V09` (she is absent from `BW_V09`).
- **Validation.** Version 2.0 has been validated in a separate record by a fresh validator, [`MAKEINE_SHIRATAMA_RIKO_NOVEL_V09_VALIDATION_RECORD_V2.md`](MAKEINE_SHIRATAMA_RIKO_NOVEL_V09_VALIDATION_RECORD_V2.md), with the conclusion `PASS_WITH_BOUND`. The bound, in words: in the uncited scenes tried, the model is supported for explaining attested conduct and predicting observable conduct, register and address at `D1`–`D2` in school-world situations at `Shiratama Riko@V07-V09`: her polite register toward Nukumizu, seniors and the council; her plain, smiling sparring with Kaju; `部長さん` as her default address; her preparation and calm practical moves; her withdrawal of bids into deniability; and the abstentions on her inner states and on the bouquet's route. Reliance on her register in family scenes, her address to Tiara, and her choice between `和彦さん` and `部長さん` before Kaju or club members waited on corrections 1, 2 and 4, now applied (§13.3). SR-R11 is a single observation, not a predictive trigger. Outside the bound: inner states, motives and romantic interior; counterfactual `D3` use; anything after `V09`. All support is retrospective. A prospective test against passages withheld from the build, or against pre-fixed outputs, has not been run (RC-ADJ-B20-08). The post-validation corrections (§13.3) are not covered by its tests.

---

## 12. Provenance and Relation to the Monograph

### 12.1 Links
- **Specifications:** [`MAKEINE_CHARACTER_RECONSTRUCTION_SPEC.md`](../framework/MAKEINE_CHARACTER_RECONSTRUCTION_SPEC.md) · [`GENERIC_CHARACTER_RECONSTRUCTION_METHOD.md`](../../../governance/analytical-methods/GENERIC_CHARACTER_RECONSTRUCTION_METHOD.md) · [`MAKEINE_SYNTHESIS_ARCHITECTURE.md`](../framework/MAKEINE_SYNTHESIS_ARCHITECTURE.md)
- **Literary authority (v2.0):** [`MAKEINE_SHIRATAMA_RIKO_NOVEL_V09_CHARACTER_MONOGRAPH.md`](../characters/shiratama-riko/MAKEINE_SHIRATAMA_RIKO_NOVEL_V09_CHARACTER_MONOGRAPH.md)
- **Ledgers:** [`MAKEINE_CHARACTER_STATE_LEDGER.md`](../ledgers/MAKEINE_CHARACTER_STATE_LEDGER.md) · [`MAKEINE_RELATIONSHIP_LEDGER.md`](../ledgers/MAKEINE_RELATIONSHIP_LEDGER.md) · [`MAKEINE_NARRATIVE_AND_LANGUAGE_LEDGER.md`](../ledgers/MAKEINE_NARRATIVE_AND_LANGUAGE_LEDGER.md) · [`MAKEINE_CLAIM_AND_DISCLOSURE_LEDGER.md`](../ledgers/MAKEINE_CLAIM_AND_DISCLOSURE_LEDGER.md) · [`MAKEINE_EVIDENCE_LOCATOR_INDEX.md`](../ledgers/MAKEINE_EVIDENCE_LOCATOR_INDEX.md)
- **Predecessor:** [`MAKEINE_SHIRATAMA_RIKO_NOVEL_V09_RECONSTRUCTION_MODEL.md`](MAKEINE_SHIRATAMA_RIKO_NOVEL_V09_RECONSTRUCTION_MODEL.md) (v1.0, superseded by this file)

### 12.2 Differences from the monograph (source followed)
1. **The sweets buffet.** The monograph cites `V08 [s017:p0207]` for clearing Yanami with a sweets buffet. That locus is a whispered teasing line at the bookstore; the tickets and Yanami's departure are at `V08 [s017:p0137]`–`p0142` and `V08 [s017:p0173]`–`p0184`. This model cites the latter.
2. **Disciplinary margin.** The monograph says her suspension leaves her one major infraction from expulsion (`V07 [s025:p0026]`–`p0027`). The passage has Ayano expecting more than suspension after another incident and Sakurai saying he has not heard of two suspensions in so short a time (`V07 [s025:p0024]`–`p0027`); "one infraction" is an inference. This model states what the passage says.
3. **Koto's removal.** The monograph cites both `V08 [s029:p0077]`–`p0084` and `V08 [s029:p0080]`–`p0083`. This model cites `V08 [s029:p0078]`–`p0083` for the act and `V08 [s029:p0084]` for Nukumizu's surmise, and does not quote the line at `V08 [s029:p0077]`.
4. **Omissions.** The monograph's notes withdrawn under D-04a and D-07, and its quotations from her teasing lines and her period fiction, are omitted here; no rule needs them.

---

## 13. Revision Record (v1.0 → v2.0, MAKEINE-NOVEL-RECONCILIATION-01)

### 13.1 Rule changes

| Rule | v1.0 | v2.0 | Change | Basis |
| :--- | :--- | :--- | :--- | :--- |
| SR-R01 | `CANDIDATE_POLICY`, `HIGH`; "Koto hoisting her off Tamaki" as a hard-wall failure; airhead alternative "directly falsified" by narrators' attributions | `CANDIDATE_POLICY`, `HIGH`; Koto's act corrected and moved to §6; narrators' attributions labelled as construals | REVISE | RC-ADJ-B12-05; RC-ADJ-B11-02; RC-ADJ-B21-03; `V08 [s029:p0078]`–`p0084` |
| SR-R02 | `CANDIDATE_POLICY`, `HIGH`; supported by a Tamaki "hand-clasp", an "identical special sign" to Tanaka, and material withdrawn under D-04a; `H1`/`H2` balance | `CANDIDATE_POLICY`, `MODERATE`; the hand-clasp was a key return; Tanaka reports only a request to watch for her signal; withdrawn material removed; rival readings named | DOWNGRADE (confidence); support corrected | RC-ADJ-B11-05; RC-ADJ-B12-05; RC-ADJ-B11-04; `V08 [s027:p0060]`–`p0062`; `V08 [s037:p0241]`; D-04a |
| SR-R03 | `CANDIDATE_POLICY`, `HIGH`; "sisterly moral ceiling"; fiction as "sublimated elimination wishes"; love as observation | `CANDIDATE_POLICY`, `MODERATE`; her statements on the wedding day; Nukumizu's recap as compression; fiction not used | REVISE | RC-ADJ-B11-03; RC-ADJ-B17-02; RC-ADJ-B21-03 |
| SR-R04 | `OBSERVED`, `MODERATE`; "genuine 15-year-old weariness"; `H1`/`H2` rivals | `OBSERVED`, `MODERATE`; `年相応` is Nukumizu's reading; rivals named | REVISE | RC-ADJ-B21-03; `V08_5 [s024:p0248]` |
| SR-R05 | `CANDIDATE_POLICY`, `HIGH`; the bouquet photo "freezes" her | `CANDIDATE_POLICY`, `HIGH`; at the photo she laughs, then turns serious; the straight face at the room checks, with the narrator's surmise | REVISE | RC-ADJ-B21-03; `V07 [s040:p0163]`–`p0165`; `BW_V07 [s002:p0052]`–`p0054` |
| SR-R06 | `CANDIDATE_POLICY`, `MODERATE`; "one strike from expulsion" | `CANDIDATE_POLICY`, `MODERATE`; the disciplinary passage stated as written | REVISE | `V07 [s025:p0024]`–`p0027` |
| SR-R07 | `CANDIDATE_POLICY`, `HIGH`; Kaju's address `白玉先輩`; the contact exchange as a tactic | `CANDIDATE_POLICY`, `HIGH`; Kaju says `白玉さん`; the exchange as Slip `#18` | REVISE | QT-445; Crew B CB-004; RC-ADJ-B11-07; RC-ADJ-B19-11 |
| SR-R08 | `CANDIDATE_POLICY`, `HIGH`; "decoding" Yanami's subtext; material withdrawn under D-04a; Yanami's pact as a mandatory abstention only | `CANDIDATE_POLICY`, `MODERATE`; she asks and Yanami denies; she opens the comparison herself; withdrawn material removed; the council link shown serving Nukumizu | DOWNGRADE (confidence) | RC-ADJ-B11-02; RC-ADJ-B11-08; RC-ADJ-B02-09; D-04a |
| SR-R09 | `CANDIDATE_POLICY`, `MODERATE`; Minori "reading" and "surgical warnings" as known to Riko | `OBSERVED`, `LOW`; three single scenes; Minori's belief contested | DOWNGRADE | RC-ADJ-B14-03; RC-ADJ-B21-03 |
| SR-R10 | `CANDIDATE_POLICY`, `MODERATE`; "form-first romantic pragmatism" as her creed, triggered by Kaju challenging her attachment | `OBSERVED`, `LOW`; statements shaped for a rival or deceived audience; trigger corrected (Kaju asks about the flour; Riko looks at her) | DOWNGRADE; REVISE | RC-ADJ-B11-10; RC-ADJ-B11-05; `V08_5 [s037:p0056]`–`p0061` |
| SR-R11 | `OBSERVED`, `MODERATE`; "crocodile tears" alternative weakened by later confessions | `OBSERVED`, `MODERATE`; alternative stated neutrally | REVISE | RC-ADJ-B21-03 |
| SR-R12 | — | `CANDIDATE_POLICY`, `MODERATE`; `部長さん` by default, `和彦さん` within the pretence, extended at her discretion | NEW | RC-ADJ-B11-09; Crew B CB-014 |

**Counts:** v1.0 had 9 `CANDIDATE_POLICY`, 2 `OBSERVED`, 0 `PROMOTED_POLICY` (11 rules). v2.0 has 8 `CANDIDATE_POLICY`, 4 `OBSERVED`, 0 `PROMOTED_POLICY` (12 rules). No rule was removed outright; one invariant (the single-window `和彦さん` rule) was rejected and replaced by SR-R12.

### 13.2 Other changes

| # | Section | v1.0 (brief) | Change | v2.0 (brief) | Basis |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | Front matter; scope box | `@BW_V09`; v1.0; polarity discipline | REVISE | `@V07-V09` (absent from `BW_V09`); v2.0; conduct-and-voice scope; performativity discount; validation in a separate record (§11; §13.3) | Assignment; RC-ADJ-B20-08; RC-ADJ-B11-05 |
| 2 | §6, §8.3, §8.6 | `和彦さん` used "exclusively" or "strictly" inside the `V08_5` home visit | REJECT | Twenty uses in two volumes; eleven before the deceived audience, eight alone, one at the `1-F` door | RC-ADJ-B11-09 |
| 3 | §6, §8.3 | Tanaka "kinship trauma address spine" | REJECT | Reference forms and her own account; one quoted address | RC-ADJ-B11-06 |
| 4 | §4.2 | Riko "KNOWS" Tanaka is "utterly oblivious" | REJECT | `OPEN`; the locus is Tanaka speaking with Riko absent | RC-ADJ-B14-03 |
| 5 | §6 (Kaju) | Kaju addresses her as `白玉先輩` | REJECT | `白玉さん`; search for `白玉先輩` returns no matches | QT-445; Crew B CB-004 |
| 6 | §1.2, §3.1, §5, §6, §8.5, §9.1, §10 | Koto "lifting her off Tamaki"; a Tamaki "hand-clasp" as flirtation | REVISE | She returns a dropped key; Koto carries her off from the celebration with a joke | RC-ADJ-B12-05 |
| 7 | §1.2, §3.2, §4.2, §5, §8.5, §9.1, §10 | An "identical special sign" to Tanaka | REVISE | Tanaka reports a request to watch for her signal | `V08 [s037:p0241]` |
| 8 | §3.2, §3.3, §4.2, §6, §7.6 | Bouquet photo "rattles" or "freezes" her | REVISE | She laughs, then turns serious; no narration shows her rattled | RC-ADJ-B21-03 |
| 9 | §1.2 | Kirinoki labels presented as her offer's character | REVISE | Labels are Nukumizu's | RC-ADJ-B11-04 |
| 10 | §4.1, §6, §9.3 | Yanami's council pact as a live arrangement | REVISE | Remark withheld; no execution shown; council link serving Nukumizu | RC-ADJ-B11-08 |
| 11 | §8.4 | Slip `#18` and Slip `#17` | REVISE | Stated with their adjudicated readings | RC-ADJ-B11-07; RC-ADJ-B11-08; RC-ADJ-B19-11 |
| 12 | §1.1, §8.4, §9.3 | Class "locked" as an oscillation with counts | REVISE | Both classes given, unacknowledged; neither settled | RC-ADJ-B11-01 |
| 13 | §9.3, §10 | Mother "never mentioned (0 hits)" | REVISE | Mentioned, never depicted | `V07 [s019:p0052]`; `V07 [s033:p0117]` |
| 14 | §4.1 | Motive-based priority stack | REVISE | Observed precedence of response families | RC-ADJ-B21-03 |
| 15 | §6 (Yanami) | Romance ban treated as a club rule | REVISE | Yanami's assertion only | RC-ADJ-B02-09 |
| 16 | §6 (Shikiya) | Not addressed | NEW | Co-presence only, with the search reported | Section search for `志喜屋` or `夢子` with `白玉` or `リコ` |
| 17 | §6, §7.6 | `H1`/`H2` polarity labels | REVISE | Retired; rival readings named | Monograph v2.0; D-04a |
| 18 | §11 | Evaluator crosswalk and scenario coverage matrix | REVISE | Plain-words coverage; no grades or labels | Assignment; RC-ADJ-B20-08 |
| 19 | §3.1, §3.2, §7.1, §8.2, §8.4, §8.5 | Content at `V07 [s024:p0033]`–`p0044`, `V07 [s025:p0264]`, `V08_5 [s045:p0233]`, `V09 [s040:p0045]`–`p0047` and `V07 [s019:p0161]` | WITHDRAW | Not carried forward (D-04a) | D-04; D-04a; D-07 |
| 20 | §3.2, §6, §7.6, §8.2, §8.4, §8.5 | Quoted teasing lines at `V07 [s017:p0168]`, `V07 [s021:p0245]`, `V07 [s025:p0268]`, `V08 [s017:p0207]`, `V07 [s037:p0066]` | WITHDRAW | Not carried forward (D-04a) | D-04a; D-07 |
| 21 | §1.2, §3.1, §4.1, §7.4, §8.2 | Quotations from her period fiction at `V07 [s040:p0087]`, `V07 [s040:p0105]`, `V07 [s040:p0114]`, `V07 [s040:p0119]`, `V07 [s040:p0127]`, and readings of it as her wishes | WITHDRAW | Not carried forward (D-04a) | D-04a; RC-ADJ-B17-02 |
| 22 | §3.3, §5, §6 | Unsmiling-eyes cue read as a friction or jealousy signal | REVISE | Nukumizu's reading of her eyes while she asks a question; scene cut | RC-ADJ-B17-04; RC-ADJ-B21-03 |
| 23 | §9.2, §5 | `HIGH` permitted across `D0`–`D1` for rules with interior premises | REVISE | `HIGH` only for observable families (SR-R01, SR-R05, SR-R07) | RC-ADJ-B14-11 |
| 24 | Body | — | REVISE | Content-boundary sweep (D-07/D-08) applied 2026-12-06: 11 edits | D-04; D-04a; D-07; D-08; coordinator sweep addenda 1–6 |
| 25 | Front matter (`temporal_boundary`); scope box; §2; §3.2; §12.1 | — | REVISE | Phase VI audit corrections (VI-A8) applied 2026-12-06: 3 applied, 1 adapted, 0 dissents. Coordinator follow-up: the post-validation note's statement about the front matter now matches the front matter. Story time in school years, no calendar year. Content-boundary sweep addendum 7: no edits needed. Re-audit correction (VI-R4 N8) applied by the coordinator. Re-audit routing (VI-R5 §8) applied by the coordinator: the carried-off range in §6 and §9.1 now ends at `V08 [s029:p0083]`. Closing re-audit corrections (VI-R8) applied 2026-12-06: 1 applied. The same range in §10 was then extended by the coordinator. | VI-A8; RC-ADJ-B19-10; `V07 [s013:p0210]`; coordinator sweep addendum 7 |

### 13.3 Post-validation corrections (2026-12-06)

These corrections come from the version 2.0 validation record, [`MAKEINE_SHIRATAMA_RIKO_NOVEL_V09_VALIDATION_RECORD_V2.md`](MAKEINE_SHIRATAMA_RIKO_NOVEL_V09_VALIDATION_RECORD_V2.md) (its §7, corrections 1 to 10, and its §8 bound; conclusion `PASS_WITH_BOUND`). They were made after that record's test register was frozen, and the record's frozen tests do not cover them. Each proposed correction was checked in context in the source before it was applied; none was contradicted, so no VALIDATOR-DISSENT is recorded. One wording was placed in source order (P3). The rule statuses (`CANDIDATE_POLICY` 8; `OBSERVED` 4; `PROMOTED_POLICY` 0) are unchanged. These corrections changed no front-matter field other than `last_updated`, which stays 2026-12-06; the `validation_status` field was later updated and now points to the version 2.0 validation record (`PASS_WITH_BOUND`) and states that post-validation corrections are untested.

| # | Severity | Location | Transition | Change | Basis |
| :--- | :--- | :--- | :--- | :--- | :--- |
| P1 | MED | SR-R07 Conditions; §8.2 (mode 2c; new mode 2d); §8.6 trap 5; SR-R01 Conditions (consequential) | REVISE + ADD | Plain speech is attested with Kaju and with her family (her sister; Tanaka at home); a family plain-speech mode is added | Correction 1; `V07 [s019:p0003]`; `V07 [s017:p0522]`; `V09 [s017:p0223]`; `V08_5 [s024:p0182]` |
| P2 | MED | §8.3 Tiara row; §6 Tiara and Sakurai row; §8.5 | REVISE | `馬剃先輩` in direct address; `馬剃さん` only in reference to Nukumizu; Sakurai's reference form `桜井先輩`, direct address unattested | Correction 2; `V08 [s013:p0004]`; `V08 [s013:p0149]`; `V08 [s021:p0085]`; `V08 [s021:p0095]`; `V08 [s021:p0098]` |
| P3 | MED | SR-R01 Conditions; SR-R11 Rule and Counterevidence; SR-R03 Support; §8.2 mode 3 | REVISE + ADD | Private talk about her attachment stays in flat candour; SR-R11 marked as observed once, its trigger not sufficient; the counterexample is placed after the grief scene and before the wedding, in source order | Correction 3; `V07 [s021:p0204]`–`p0213`; `V07 [s021:p0207]`; `V07 [s021:p0210]`; `V07 [s021:p0212]`; `V07 [s019:p0111]`–`p0163` |
| P4 | MED | SR-R12 Conditions | ADD | Before Kaju and club members she keeps `部長さん`, even when invoking the pretence; `和彦さん` is confined to the family audience, the private extension and the `1-F` door | Correction 4; `V08_5 [s021:p0078]`; `V08_5 [s021:p0082]`; `V08_5 [s045:p0121]`; `V08_5 [s045:p0123]` |
| P5 | LOW | SR-R05 title and Rule | REVISE | The reserve is produced matter-of-factly, sometimes with a statement that she prepared it | Correction 5; `V07 [s025:p0126]`; `V07 [s029:p0081]` |
| P6 | LOW | §8.6 trap 7 | REVISE | `わたし` only in grief; `だもん` in grief and once in a teasing aside; search reported | Correction 6; `V07 [s019:p0161]`; `V07 [s019:p0163]`; `V08 [s017:p0195]` |
| P7 | LOW | §8.3 | ADD | Bare `先輩` to a senior (Yakishio) | Correction 7; `V09 [s027:p0089]`; `V09 [s027:p0121]` |
| P8 | LOW | SR-R10 Rule and Support | REVISE + ADD | Club members added to the audiences; the glance or look is often, not always, narrated | Correction 8; `V08_5 [s021:p0083]`–`p0084`; `V08_5 [s045:p0121]`–`p0131` |
| P9 | LOW | SR-R01 Counterevidence | ADD | Before a forceful senior in her first weeks she hesitates and loses the floor | Correction 9; `V07 [s025:p0277]`–`p0285` |
| P10 | LOW | §7.1 item 3 | ADD | Reading period fiction, begun by her account under her grandfather's influence | Correction 10; `V07 [s017:p0377]` |
| P11 | — | Scope box; §11; §13.2 row 1 | REVISE | Each statement that validation of version 2.0 was pending is replaced by a pointer to the version 2.0 validation record, with its conclusion, `PASS_WITH_BOUND`, and its bound in words | Coordinator instruction |

Version 1.0 is preserved in Git history and at its own path with its own front matter.
