---
title: "Makeine — Character Reconstruction Model v2.0: Yanami Anna (Novel Boundary V01–BW_V09)"
artifact_id: MAKEINE_YANAMI_ANNA_NOVEL_V09_RECONSTRUCTION_MODEL_V2
artifact_type: character_reconstruction_model
series: makeine
subject_id: MK-SUBJ-YANAMI-ANNA
state: "Yanami Anna@BW_V09"
continuity: "NOVEL (Japanese original light novels; MK-NOVEL-RUN-01)"
source_stream: NOVEL
source_boundary: "MK-NOVEL-RUN-01 COMPLETE (V01-BW_V09; 16/16 units; 26/26 held packages accounted for); Official Anime Guide withheld"
temporal_boundary: "V01 through BW_V09 (July of school year 1 to the start of the summer holidays of school year 2, plus verified retrospective disclosures; the text fixes no calendar year, RC-ADJ-B19-11)"
basis_commit: "211f92f70406dfd41d19ccea87b0859ce129a3f0"
frozen_reading_boundary_commit: "5da7b99d73862ca2bdaf82f9c06e22737b75cc45"
downstream_evidence_basis_commit: "211f92f70406dfd41d19ccea87b0859ce129a3f0"
version: "2.0"
model_version: "2.0"
status: canonical
supersedes: [series/makeine/reconstruction/MAKEINE_YANAMI_ANNA_NOVEL_V09_RECONSTRUCTION_MODEL.md]
superseded_by: []
do_not_use_as_current_authority: false
do_not_use_as_literary_evidence: true
authority_generation: MAKEINE-NOVEL-RECONCILIATION-01
run_id: MK-NOVEL-RUN-01
inspection_lanes: ["JAPANESE_PROSE_PRIMARY"]
excluded_evidence: "Anime episodes and audiovisual performances; withheld Official Anime Guide; manga adaptation; audio dramas; post-V09/BW_V09 releases; illustration observations (not re-inspected for v2.0; carried only as recorded in the v2.0 monograph); Crew B local package paths and prose (cited by CB-ID only, D-01); formulations rejected or not carried forward by MAKEINE-NOVEL-RECONCILIATION-01 (see revision record); characterisation of sexual or intimate matters involving minor characters, and body-focused framing of minors (D-04/D-04a/D-07)"
canonical_home: series/makeine/reconstruction/MAKEINE_YANAMI_ANNA_NOVEL_V09_RECONSTRUCTION_MODEL_V2.md
created: 2026-12-06
last_updated: 2026-12-06
recommended_reasoning_class: DEEP_SYNTHESIS
---

# Makeine — Character Reconstruction Model v2.0: Yanami Anna (`八奈見 杏菜`) at `Yanami Anna@BW_V09`

> **Version 2.0 notice.** This model is the attributable successor to version 1.0 ([`MAKEINE_YANAMI_ANNA_NOVEL_V09_RECONSTRUCTION_MODEL.md`](MAKEINE_YANAMI_ANNA_NOVEL_V09_RECONSTRUCTION_MODEL.md)), revised under `MAKEINE-NOVEL-RECONCILIATION-01`. It is a derived, conditional reconstruction governed by [`MAKEINE_CHARACTER_RECONSTRUCTION_SPEC.md`](../framework/MAKEINE_CHARACTER_RECONSTRUCTION_SPEC.md) and [`GENERIC_CHARACTER_RECONSTRUCTION_METHOD.md`](../../../governance/analytical-methods/GENERIC_CHARACTER_RECONSTRUCTION_METHOD.md). It follows the literary portrait in the version 2.0 monograph [`MAKEINE_YANAMI_ANNA_NOVEL_V09_CHARACTER_MONOGRAPH.md`](../characters/yanami-anna/MAKEINE_YANAMI_ANNA_NOVEL_V09_CHARACTER_MONOGRAPH.md) and the Japanese text. Where the model and the monograph or the text disagree, the monograph and the text govern; the points where this model departs from the monograph's current wording are listed in the revision record. The model is not literary evidence (`do_not_use_as_literary_evidence: true`). Generated dialogue, simulated scenes, counterfactual responses and model predictions never travel back into readings, ledgers or monographs as evidence about Anna. No rule is `PROMOTED_POLICY`, because no earlier validation tested any rule out of sample (RC-ADJ-B20-08). The model assigns no capability tier, no dimension or scenario grade, no readiness label and no probability or accuracy figure.

---

## 0. Status of Version 2.0: Validation, Coverage, Limits and Abstention

**Validation record v2.0** ([`MAKEINE_YANAMI_ANNA_NOVEL_V09_VALIDATION_RECORD_V2.md`](MAKEINE_YANAMI_ANNA_NOVEL_V09_VALIDATION_RECORD_V2.md)). A fresh validator who did not build this model tested version 2.0 and concluded **`PASS_WITH_BOUND`**. The bound, in words: at near distance (`D0`–`D1`) the model's forecasts held, and it may be used at its stated confidence, for everyday clubroom, food and small-talk scenes, quick retorts to ego bruises, face management when an excuse is exposed in public, vanity and its deflation, status denials, and the address and attribution voice rules. In `D2` situations — `YA-POL-01` with a new interlocutor, Priority 1 against friction when the other girl is a close friend, and the prank-stop threshold — it is to be used only with the record's corrections MD-2, MD-5 and MD-6 and at reduced confidence. Disposition 5's self-account is to be used only as corrected in MD-1. The abstentions on her romantic interior and on the off-page talk with Koharu remain mandatory. Every result is retrospective, from one validator of the builders' model family; the results describe fit, not prediction, and do not by themselves justify promoting any rule. The record's corrections were applied after its test register was frozen and are not covered by its tests (see "Post-validation corrections (2026-12-06)" at the end of the revision record).

**Version 1.0 validation.** The version 1.0 validation record ([`MAKEINE_YANAMI_ANNA_NOVEL_V09_VALIDATION_RECORD.md`](MAKEINE_YANAMI_ANNA_NOVEL_V09_VALIDATION_RECORD.md)) is preserved as the record of version 1.0. It contained no out-of-sample test; its outcomes establish internal coverage and consistency only (RC-ADJ-B20-08), and none of them transfers to this version. Two of its outcomes rested on premises the reconciliation found false or unsupported: its T3 ratified the claim that Anna calls Kazuhiko `ぬるま湯くん` (RC-ADJ-B02-10), and its T7 scored a threshold-fear axis against an anchor that does not support it (RC-ADJ-B01-10; on the `あたし` surface axis, RC-ADJ-B18-03). Every analyst involved has read the whole admitted boundary, so any test of this model inside `MK-NOVEL-RUN-01` will be retrospective unless a validator works from a bounded packet that withholds the test passages and records its own exposure.

**What the model covers.** Anna's conduct, decisions and written Japanese speech at the `BW_V09` boundary, with earlier states indexed in §3.2. Evidence for everyday conduct, food talk, peer loyalty, rivalry and friction around Kazuhiko is dense across `V01`–`BW_V09`. The model has eleven active rules: five `CANDIDATE_POLICY` and six `OBSERVED`. One version 1.0 rule (`YA-POL-03`) is withdrawn.

**Main limits.**
- Most scenes reach us through Nukumizu Kazuhiko's first-person narration. He is a reliable recorder of events and speech; his glosses on feelings directed at himself are the least reliable layer (RC-ADJ-B15-01 (as amended)).
- Direct access to Anna's interior is confined to the channels in §1.2. Outside them her feelings are inferred and labelled `INF`.
- **Mandatory abstention:** the model does not state, rank or forecast Anna's directed romantic interior toward Kazuhiko. Her friction around other girls is explicit; its romantic meaning is unestablished, and the question stays open (`MK-PRED-0006`; RC-ADJ-B22-07 (as amended)). Any generated output that requires that interior must present the rival readings in §9.3 rather than choose one.
- She has no stated plan for after high school (RC-ADJ-B01-12 (as amended)), and the household's finances are only partly described (RC-ADJ-B02-12).
- Written register only; performed voice is outside the boundary.

---

## 1. Subject, Continuity, Temporal & Evidence-Basis Contract

### 1.1 Subject & State Binding
| Contract Field | Canonical Binding |
| :--- | :--- |
| **Subject / Curated ID** | `八奈見 杏菜` (Yanami Anna) / `MK-SUBJ-YANAMI-ANNA` |
| **Modeled State** | **`Yanami Anna@BW_V09`** — the end of the first term of school year 2 (late July), across all `16 / 16` accepted sequential novel units (`V01`–`V09`, `V08_5`, `SSS`, `BW_V07`, `BW_V08`, `BW_V08_5`, `BW_ARTWORKS`, `BW_V09`). Calendar years and weekdays in earlier repository text are calendar inferences, not text (RC-ADJ-B19-11). |
| **Diegetic Chronology Guardrail** | **`V09`** supplies the latest emotional and relational frontier: the Hida-Takayama trip, the confrontation outside Toyohashi West Station, and the fireworks display on the second day of the Toyohashi Gion festival (`V09 [s033:p0022]`). **`BW_V09`**, though released with `V09`, sits diegetically in the post-`V08` / pre-summer-break window. Year-1 stories in **`SSS`** and the **`V08_5` `s029`–`s031`** analepsis (May of her first high-school year, before `V01`) enter only as dated history or **`REVEALED_NOT_NEW`**. |
| **Continuity & Witnesses** | `NOVEL` — Japanese original Gagaga Bunko light novels (`V01`–`V09`, `V08_5`, `SSS`) plus Japanese BOOKWALKER exclusive short stories (`BW_V07`, `BW_V08`, `BW_V08_5`, `BW_ARTWORKS`, `BW_V09`), read in Japanese prose (`26 / 26` held packages accounted for). Illustration facts are carried only as the v2.0 monograph records them. |
| **Evidence Basis** | Downstream evidence basis `211f92f70406dfd41d19ccea87b0859ce129a3f0`; frozen sequential reading boundary `5da7b99d73862ca2bdaf82f9c06e22737b75cc45`. Literary authority: the v2.0 monograph. Reconciliation inputs: the frozen `MAKEINE-NOVEL-RECONCILIATION-01` adjudications cited by `RC-ADJ` ID (amended adjudications cited as "as amended" or `RC-REV`), Crew A by `CA-` ID, Crew B by `CB-` ID only. |
| **Excluded Evidence** | Anime adaptation and all audiovisual or voice-acting performances (`PF` excluded); withheld Official Anime Guide; manga adaptation; audio dramas; all post-`V09`/`BW_V09` releases; formulations withdrawn by the reconciliation. |
| **Declared Operational Uses** | (1) Explaining source-attested decisions, tensions and counterexamples at `D0`/`D1`; (2) bounded conditional behavioural forecasts in comparable high-school / Toyohashi interpersonal contexts (`D1`/`D2`, or `D3` only under an explicit scenario contract); (3) bounded **Japanese written-register** dialogue generated downstream of pragmatic appraisal; (4) exposing evidence coverage and limits for independent validation. |

### 1.2 Evidence Route Taxonomy & Interiority Access
All rules and behavioural claims keep these evidence routes separate:
- **`DS` (Direct Speech):** Japanese dialogue spoken by Anna, bound to speaker, addressee, situation and state.
- **`DB` (Directly Presented Behavior):** actions, visible tells (trembling `V01 [s014:p0083]`, a shaking phone `V08 [s026:p0054]`–`p0056`, crunching ice `V05 [s003:p1709]`–`p1710`, a morning blush `V09 [s023:p0097]`) and social choices narrated as occurring.
- **`NI` (Narrated Interiority):** thought or feeling given directly in a passage focalized through Anna.
- **`WT` (Written Text):** her `文芸部活動報告` columns and written report. These are texts in her voice, not interior access.
- **`RB` (Reported Behavior / Other-Report):** claims about Anna made by another character, treated as that witness's report.
- **`OS` (Observer / Institutional / Paratext):** school rankings (`135 / 228`), club enrolment, the paper's student popularity poll (`BW_V09`), segregated paratext (`SSS s029` profile card).
- **`INF` (Analytical Inference):** structure inferred across verified observations, always paired with counterevidence and rival explanations.
- **`PF` (Performed Audio/AV):** unavailable and excluded at the novel boundary.

**Interiority access.** Across `16 / 16` units Anna is observed mainly from the outside, through Kazuhiko's first-person `俺` narration. His record of events and speech is reliable; his misreadings concentrate on feelings directed at himself, hers included (RC-ADJ-B15-01 (as amended)). External lenses — Himemiya Karen (`V08 s026`), Niina Sanae (`V08_5 s014`–`s016`), Koikawa Tsukushi (`BW_V08_5`), Asagumo Chihaya (`V09 [s025:p0158]`–`p0160`) — triangulate without exposing Anna's mind.

Direct access to Anna's interior is confined to these channels (as re-specified in the v2.0 monograph; RC-ADJ-B17-02):
1. **`V01 s019` (Intermission 1):** free indirect thought (`[s019:p0003]`–`p0020`), including `あの男` for Kazuhiko (`[s019:p0008]`).
2. **The close of the third-person Anna–Karen section (`V05 [s003:p1705]`–`p1711`).**
3. **Third-person `SSS` vignettes** (e.g. `s033`, `s044`, `s050`).
4. **`V08_5 s014`/`s016`**, a third-person outing shared with Niina Sanae, whose thought is also rendered (Niina's unspoken, unfinished `そんなこと言ってるとまた──。` `V08_5 [s016:p0044]`–`p0045` is hers, not Anna's).
5. **The year-1 analepsis `V08_5 s029`–`s031`**, mixed focal (`s029` opens on Hakamada Sousuke; Anna's thought at `[s031:p0155]`–`p0159`).
6. **The Yanami-focal `V08_5 s047`–`s049`.**
7. **The `V09` women's bath:** Anna-focal at `V09 [s021:p0684]`–`p0696` and `p0720`–`p0723`, interrupted by a Houkobaru Hibari–focal stretch (`p0697`–`p0719`).

Her columns are `WT`, not interior access: six are reproduced (`V02`–`V06`, `V08`), and the `V01` piece is known only through Kazuhiko's summary (`V01 [s030:p0421]`). Outside the channels above, every claim about Anna's private feelings is labelled **`INF`** and kept beside rival explanations. Across the Kazuhiko dyad the poles are **`H1`** (best-friend territoriality, habit, pride, fear of losing her main companion) and **`H2`** (romantic attachment). Possessiveness alone does not decide between them.

---

## 2. Evidence Retrieval Map & Knowledge Boundary at `Yanami Anna@BW_V09`

### 2.1 Corpus Retrieval Index
All claims route to the frozen corpus by artifact, section and `[sNNN:pPPPP]` locator:

| Corpus Layer | Canonical Artifact Link | Primary Anchor Scope for `MK-SUBJ-YANAMI-ANNA` |
| :--- | :--- | :--- |
| **Canonical Monograph** | [`MAKEINE_YANAMI_ANNA_NOVEL_V09_CHARACTER_MONOGRAPH.md`](../characters/yanami-anna/MAKEINE_YANAMI_ANNA_NOVEL_V09_CHARACTER_MONOGRAPH.md) | Version 2.0 (revised under `MAKEINE-NOVEL-RECONCILIATION-01`), the literary authority for this model. Its acceptance is recorded separately; the character-state ledger carries the subject as `COMPLETE_AT_BOUNDARY` since its acceptance on 2026-12-06, held at `REASSESS_AFTER_REVISION` under D-05 until then. |
| **Character-State Ledger** | [`MAKEINE_CHARACTER_STATE_LEDGER.md`](../ledgers/MAKEINE_CHARACTER_STATE_LEDGER.md) | `MK-SUBJ-YANAMI-ANNA` longitudinal rows (`V01`–`BW_V09`). |
| **Relationship Ledger** | [`MAKEINE_RELATIONSHIP_LEDGER.md`](../ledgers/MAKEINE_RELATIONSHIP_LEDGER.md) | `MK-REL-001`, `002`, `009`, `010`, `011`, `017`, `025`, `028`, `031`, `032`, `040`, `047`, `058`, `059`, `063`, `067`, `068`, `078`, `079`, `084`, `087`, `088`, `095`, `097`, `098`, `101`, `102`, `110`, `115`, `116`, `123`, `124`, `125`, `133`, `134`, `140`, `143`. |
| **Claim & Disclosure Ledger** | [`MAKEINE_CLAIM_AND_DISCLOSURE_LEDGER.md`](../ledgers/MAKEINE_CLAIM_AND_DISCLOSURE_LEDGER.md) | `MK-CL-000005`–`000006`, `000013`, `000015`, `000024`, `000029`, `000032`, `000036`, `000044`, `000046`, `000052`, `000058`, `000067`, `000074`, `000081`, `000087`, `000096`, `000107`, `000124`, `000130`, `000132`, `000138`, `000140`, `000145`, `000147`, `000149`–`000151`, `000159`, `000162`, `000165`–`000166`; forecasts `MK-PRED-0001`, `0006`, `0013`, `0023`, `0035`, `0036`, `0037`, `0044` (statuses as recorded in the ledger after its reconciliation update). |
| **Narrative & Language Ledger** | [`MAKEINE_NARRATIVE_AND_LANGUAGE_LEDGER.md`](../ledgers/MAKEINE_NARRATIVE_AND_LANGUAGE_LEDGER.md) | `MK-NL-0001`, `0004`–`0006`, `0008`, `0014`, `0018`, `0024`, `0030`–`0031`, `0038`, `0041`–`0042`, `0044`, `0051`–`0052`, `0058`–`0060`, `0064`, `0073`–`0074`, `0093`, `0097`, `0099`–`0101`, `0104`, `0106`, `0108`, `0111`, `0113`–`0115`, `0117`, `0119`–`0120`, `0123`, `0128`, `0130`, `0132`–`0134`, `0141`, `0143`, `0148`. |
| **Evidence Locator Index** | [`MAKEINE_EVIDENCE_LOCATOR_INDEX.md`](../ledgers/MAKEINE_EVIDENCE_LOCATOR_INDEX.md) | Witness IDs `MK-EV-000001`–`MK-EV-000292`, mapped unit by unit in the monograph's traceability section. |
| **Cross-Volume Syntheses** | The current `_V2` successors of the directed-relationships, narration-and-language and ordinary-life syntheses under `../synthesis/` | Corpus-wide `H1`/`H2` calibration, register continuity, foodway ecology. |
| **Unit Deep Readings (`16 / 16`)** | [`V01`](../readings/novel/MAKEINE_V01_DEEP_READING.md), [`V02`](../readings/novel/MAKEINE_V02_DEEP_READING.md), [`V03`](../readings/novel/MAKEINE_V03_DEEP_READING.md), [`V04`](../readings/novel/MAKEINE_V04_DEEP_READING.md), [`V05`](../readings/novel/MAKEINE_V05_DEEP_READING.md), [`V06`](../readings/novel/MAKEINE_V06_DEEP_READING.md), [`SSS`](../readings/novel/MAKEINE_SSS_DEEP_READING.md), [`V07`](../readings/novel/MAKEINE_V07_DEEP_READING.md), [`BW_V07`](../readings/novel/MAKEINE_BW_V07_DEEP_READING.md), [`V08`](../readings/novel/MAKEINE_V08_DEEP_READING.md), [`BW_V08`](../readings/novel/MAKEINE_BW_V08_DEEP_READING.md), [`V08_5`](../readings/novel/MAKEINE_V08_5_DEEP_READING.md), [`BW_V08_5`](../readings/novel/MAKEINE_BW_V08_5_DEEP_READING.md), [`BW_ARTWORKS`](../readings/novel/MAKEINE_BW_ARTWORKS_DEEP_READING.md), [`V09`](../readings/novel/MAKEINE_V09_DEEP_READING.md), [`BW_V09`](../readings/novel/MAKEINE_BW_V09_DEEP_READING.md) | Unit-verified locators. The readings are byte-immutable; where a reconciliation adjudication corrects a reading, the adjudicated formulation governs this model. |

### 2.2 Epistemic State Inventory at `Yanami Anna@BW_V09`
To prevent later-knowledge or omniscient-narrator leakage, reconstruction binds what Anna **knows**, **believes or suspects**, and **does not know** at the boundary:
- **Knows (`KNOWS`):**
  - Sousuke and Karen are together and settled (`V06 [s029:p0098]`, `BW_V09 [s002:p0016]`), and she has told Kazuhiko she has made her peace with it (`私は納得してるし、後悔なんてしてないから` `V07 [s027:p0303]`).
  - Basori Tiara won the student-council presidency (`V08`), let Kazuhiko use her given name in Anna's presence (`V08 [s040:p0208]`, `[s040:p0218]`), and has confessed to Kazuhiko, who has not yet answered (`V09`; his answer is pending, `V09 [s015:p0209]`).
  - Yakishio Lemon told her `……だからさ。あとになって慌てても知らないよ` (`V08_5 [s049:p0010]`). The warning names no object (RC-ADJ-B09-10).
  - In her own focal section, Kazuhiko gave her, covertly, a share of his family's Nagoya souvenir (`鯱もなか`), saying he brought only one (`V08_5 [s049:p0104]`–`p0106`, `[s049:p0117]`). Her conclusion that he chose it for her and brought it to her alone is her inference, neither confirmed nor contradicted (`[s049:p0118]`–`p0120`; RC-ADJ-B01-11, RC-ADJ-B02-11).
  - On the `V09` trip he guided her over a ditch by the hand and forgot to let go (`V09 [s021:p0745]`–`p0764`). In the shared inn room that night, after she asked for the night light and described a recurring dream, he told her `今日は……八奈見さん一人じゃないから` (`V09 [s023:p0063]`–`p0073`). No hand-holding is narrated that night.
  - Outside West Station she confronted Koharu and claimed him as hers (`V09 [s029:p0664]`–`p0727`; §5, `YA-POL-02`, `YA-POL-12`).
  - Koharu and Sakurai separated on the fireworks night; Anna and Tiara went after Koharu together (`V09 [s037:p0006]`–`p0008`). What passed between them off-page is not shown.
  - She keeps a loose sweets-and-gossip understanding with Shiratama Riko (`V08 [s040:p0156]`–`p0163`) and has said `生徒会には白玉ちゃんを送りこんだし` (`V08 [s040:p0274]`), refusing to explain it (`[s040:p0276]`). In the same scene Tiara says she asked Riko to join the council (`[s040:p0201]`). Anna's remark is unexplained (RC-ADJ-B11-08).
  - Household (all largely by her own report, comic in register): her mother works at a city hall (`市役所` `V05 [s003:p1625]`; the city is not stated); her father's income is irregular; a past `印鑑` episode is mentioned (`V08 [s013:p0065]`), its consequences unstated. No debt is shown (RC-ADJ-B02-12).
- **Does not know (`DOES NOT KNOW`):**
  - Niina Sanae's unspoken, unfinished thought about her (`V08_5 [s016:p0044]`–`p0045`).
  - The figure (`人影`) that Kazuhiko's recollection links to the moment he was about to answer `はい` to Tiara (`V08 [s040:p0280]`–`p0283`). It is unnamed, and the text does not say it stopped him (RC-ADJ-B03-04 (as amended)). Anna was present, her face hidden from him (`[s040:p0278]`).
  - His door glance and unexplained tension over her LINE during karaoke (`V09 [s017:p0024]`–`p0026`), and his epilogue thought `このままじゃいけないよな……` beside an image of Tiara (`V09 [s040:p0124]`–`p0125`; referent not stated, RC-ADJ-B20-06 (as amended)).
  - Chihaya's private view, in Chihaya-focal narration, that the closeness between Kazuhiko and Anna was unexpected, with Lemon as her close friend in mind (`V09 [s025:p0158]`–`p0160`). (Separately, Anna installed Chihaya's comic Lemon-locating app on her own phone despite Kazuhiko and Komari trying to stop her, `V08_5 [s011:p0180]`–`p0189`; what she understands of it is not shown.)
  - Kaju's praise of her to Asami as a candidate for her brother (`V07 [s042:p0026]`), and whose surname unlocked Kazuhiko's USB drive (`BW_V07 [s002:p0092]`).

---

## 3. Stable Dispositions vs. Developmental State & Situational Deltas

### 3.1 Stable Dispositions (Cross-Context)
| Disposition | Recurrence Evidence (`V01`–`BW_V09`) | Strongest Counterexamples / Scope Limits |
| :--- | :--- | :--- |
| **1. Dual-layer face management & delayed somatic grief** | Keeps a bright public face while visibly trembling (`V01 [s014:p0083]`); articulates the lag (`頭じゃ分かってたんだよ。でもね、身体が分かってなかったんだろーね` `V01 [s018:p0415]`); hides heartbreak from her mother (`V01 [s018:p0031]`); crunches ice (`V05 [s003:p1709]`); her phone shakes at Karen's question about Kazuhiko's visit to Basori's house (`V08 [s026:p0054]`–`p0056`); a stapler click (`カチン` `V08 [s040:p0188]`); a morning blush (`V09 [s023:p0097]`). | The face fails under calm, unanswerable hits to her pride, collapsing into silent "white ash" (`V07 s024`; the `V08` gossip article, `V08 [s026:p0057]`–`p0069`). She described a recurring dream once, at night in a shared room (`V09 [s023:p0063]`–`p0067`); one disclosure does not establish a condition. |
| **2. Horizontal peer loyalty & reciprocal agency ethic** | Shields Lemon (`V02 [s024:p0045]`); demands `コンセンサス` (`V01 [s036:p0015]`); builds a covert Komari rescue LINE (`V03 [s024:p0265]`); cancels plans with Karen and Sousuke to counsel Kazuhiko honestly (`V03 [s036:p0284]`, `p0347`, `p0374`); diets and gives up her disguise for Riko (`V07 [s033:p0119]`, `[s035:p0108]`); halts a USB wipe (`BW_V07 [s002:p0156]`); goes with Tiara after Koharu (`V09 [s037:p0006]`). | Coexists with day-to-day freeloading, monitoring of others' outings framed as club rules (`V06 [s018:p0038]`–`p0054`; `V07 [s019:p0176]`), and early-`V01` private resentment toward Karen (`V01 [s014:p0004]`, `[s014:p0166]`). |
| **3. Status denial, deferral and comic reframing around perceived romance** *(revised; the v1.0 "threshold-fear paralysis" disposition is withdrawn, RC-ADJ-B01-10)* | Pre-empts a perceived confession by refusal (`V01 [s038:p0005]`), postpones on timing or venue (`V03 [s028:p0014]`; `V08 [s031:p0176]`), reads a gesture comically as a confession (`V08_5 [s040:p0088]`), and denies dating status when others insinuate it (`V08 [s026:p0048]`; `V09 [s013:p0090]`–`p0091`; `V09 [s029:p0664]`, `p0693`, `p0727`). | The pattern has no attested fear-of-change mechanism: `……変わるのは怖い。` (`V08_5 [s031:p0155]`) is an earring-stall thought in her first year, about piercing and, figuratively, Sousuke; her next thought counters it (`[s031:p0156]`), and she was then actively approaching Sousuke (`[s031:p0101]`–`p0103`). Denials do not retract a claim she has already made (`V09 [s029:p0677]`; RC-ADJ-B01-01, RC-ADJ-B01-08). |
| **4. Hedonic culinary orientation & food as social currency** | Eating as joy and social glue across units (`V01` bentos; hugging the gift `『食肉大全』` `SSS s064`; `V06` yokan trade; `はい、これ美味しいよ` `V08 [s040:p0247]`; `八奈見のお菓子袋` `BW_V09 [s002:p0229]`). The food channel runs both ways: Kazuhiko offers her food with `お食べ` (`V05 [s001:p0951]`–`p0952`, `V09 [s021:p0182]`), and she uses `お食べ` toward him (`V05 [s003:p0404]`, `V08 [s031:p0140]`, `V09 [s035:p0088]`) (RC-ADJ-B01-09). | Separate from cash-short improvisations (`素麵チャンプルー`, `小麦粉焼き`, a sauce strongly implied to be past its date, RC-ADJ-B02-02). Real aversions: mint tea (`V01 [s014:p0020]`), sensitive teeth (`V01 [s019:p0020]`). |
| **5. Social fluency paired with defensive vanity** | Popular, part of the Yanami–Himemiya pair (`V03 s019`), included in the paper's student popularity poll (`BW_V09 [s002:p0010]`–`p0012`), photo-filter vanity (`BW_V07 [s002:p0166]`), mock-grandiose boasting (`BW_V09 [s002:p0219]`, `[s002:p0276]`). The recurring self-account that she was the one who turned Kazuhiko down, not the reverse, voiced in `V01`, `V04`, `V06` and `V08` in near-verbatim wording (`V01 [s038:p0023]`, `[s038:p0028]`; `V04 [s037:p0054]`; `V06 [s019:p0090]`, `[s021:p0008]`–`p0010`; `V08 [s026:p0039]`). In company it answers a rumour, a friend's pity or a newspaper item (`V04 [s037:p0051]`; `V06 [s019:p0084]`; `V08 [s026:p0036]`–`p0039`); in `V01` and once in `V06` she says it to him directly. It rests on her `V01` refusal formula to his friendship request, which she took for a confession, with no confession shown (`V01 [s038:p0005]`; RC-ADJ-B02-06). | Stage fright in a formal solo role (`V07 [s012:p0028]`, Kazuhiko's narration); quick deflation when Kazuhiko deadpans past her praise-fishing (`BW_V09 [s002:p0257]`–`p0258`). |

### 3.2 Time-Indexed Developmental States (`valid_from` / `valid_until` & Change-Cause Tags)
School years are counted from `V01` (year 1) and `V07` (year 2). No calendar year is textual.

| State Window | `valid_from` → `valid_until` | Active State Profile | Change-Cause Tags |
| :--- | :--- | :--- | :--- |
| **S0: Pre-series baseline** *(retrospective `V08_5 s029`–`s031`)* | Pre-series → May of year 1 (before Karen's transfer) | Long neighbour friendship with Sousuke; by her own report she was approaching him and being dodged (`なんか、アプローチするとかわされるっていうか` `V08_5 [s031:p0103]`); hesitates over earrings and is stopped by Sousuke (`[s031:p0155]`–`p0159`). Her later account: she did not risk a confession (`V07 [s027:p0301]`). | **`REVEALED_NOT_NEW`** |
| **S1: Heartbreak & autonomy reclamation** (`V01`) | July of year 1 | Sends Sousuke after Karen by silently setting her bicycle key on the table (`[s012:p0029]`); the bento tab with Kazuhiko, later written off by him after the gossip (`[s034:p0095]`–`p0104`; `¥0` at `[s034:p0204]`); joins the Literature Club (`[s024:p0203]`); releases Sousuke (`[s036:p0001]`–`p0005`) and demands consensus from Kazuhiko (`[s036:p0015]`); refuses a perceived confession (`[s038:p0005]`), then ratifies `振られ仲間` (`[s038:p0042]`, `[s038:p0059]`). | `CONTEXT`, `ROLE`, `RELATIONSHIP` |
| **S2: Active grief & club anchoring** (`V02`–`V03`, year-1 `SSS`) | August → 29 November of year 1 (`SSS s064`) | Sousuke grief (prime numbers `V02`), Lemon loyalty, restored `親友` warmth with Karen (`V03 s019`). Club stewardship (`食と文学`, covert Komari LINE). Postpones a perceived confession (`学園祭マジックにはまだ早いって！　明日！` `V03 [s028:p0014]`); `××君` enters her serial (`V03 [s036:p0303]`; a reader-facing parallel to Kazuhiko, unestablished in-world, RC-ADJ-B17-01 (as amended)); sixteenth birthday, `『食肉大全』` (`SSS [s064:p0187]`–`p0197`). | `RELATIONSHIP`, `ROLE`, `KNOWLEDGE` |
| **S3: Grief tail & rising friction** (`V04`–`V06`) | December of year 1 → end of year 1 | Sousuke pain (pi table `V04`; the `縁切り` visit, object withheld, `V05`, RC-ADJ-B17-04; freeze at Karen's overnight plan, partner unnamed, `V05 [s003:p1689]`–`p1698`) alongside friction around Kazuhiko (the `抜け駆け禁止` tug `V04`; the `V05` `女子力` thought about an unnamed `ヤツ` `[s003:p1706]`–`p1711`; Gamagori monitoring, where she ascribes the wrecking aim to Kaju and limits her own to watching, `V06 [s018:p0038]`–`p0054`, RC-ADJ-B02-08). Ends with the `1-C` reflection (`V06 [s029:p0070]`, `p0098`) and `君に決めた` closing `○○君`'s store (`[s037:p0063]`–`p0066`). | `DISPOSITION`, `RELATIONSHIP`, `CONTEXT` |
| **S4: Senpai stewardship & spoken Sousuke closure** (`V07`, `BW_V07`) | April → May of year 2 | Class `2-C`; stage fright at orientation (`[s012:p0028]`); spoken closure (`V07 [s027:p0303]`); sees her year-1 self in Riko (`一年前の私を見てるみたい` `[s027:p0293]`), diets and gives up her disguise for her (`[s033:p0119]`, `[s035:p0108]`); hovers twice over `Y` on Kazuhiko's USB yet refuses the wipe (`BW_V07 [s002:p0109]`, `[s002:p0140]`, `[s002:p0156]`). | `ROLE`, `DISPOSITION`, `KNOWLEDGE` |
| **S5: Election & `洗濯天国`** (`V08`, `BW_V08_5`, `BW_V09` window) | May → late June of year 2 | Backs Sakurai; three accounts of her motive exist (to Kazuhiko, to Karen, and second-hand via Sakurai), true motive unstated (RC-ADJ-B17-05); delivers the `白米`/`ごま塩君` speech (`V08 [s031:p0262]`); phone shake at Karen's question, then a freeze at the gossip article casting her as `Ａ子` displaced by `転校生Ｋ` (`V08 [s026:p0054]`–`p0069`, RC-ADJ-B02-06); resolves her serial into `洗濯天国` (`V08 [s040:p0066]`); stapler click and first-name jab at Tiara (`[s040:p0188]`, `[s040:p0218]`); unexplained Riko remark (`[s040:p0274]`). | `CONTEXT`, `DISPOSITION`, `UNRESOLVED` (`MK-PRED-0037`) |
| **S6: Terminal state `Yanami Anna@BW_V09`** (`V08_5` post-`V08` → `V09`) | Late June → late July of year 2 *(active boundary)* | Hears Lemon's warning (`V08_5 [s049:p0010]`); the comic ramen line `温水君、私のこと好きなの……？` (`[s040:p0088]`); conditional non-interference at 2:00 AM (`[s045:p0401]`) and her check-back `……馬剃さんとは友達、なんだよね` (`[s045:p0423]`); pockets the `鯱もなか` share (`[s049:p0104]`–`p0121`). In `V09`: the ditch crossing (`[s021:p0745]`–`p0764`); the dream disclosure (`[s023:p0063]`–`p0067`, `REVEALED_NOT_NEW` as to the dream's recurrence); the claim `「温水君は私のなんですけどっ?!」` (`[s029:p0673]`), disclaimed as to sense (`[s029:p0677]`) but not withdrawn; the unison `「「そういうとこだよ温水君！」」` with Koharu (`[s029:p0700]`); kicks and needling around Tiara alongside the joint search for Koharu (`[s033:p0028]`–`p0091`, `[s035:p0254]`, `[s037:p0006]`). | `KNOWLEDGE`, `RELATIONSHIP`, `UNRESOLVED` (`MK-PRED-0006`, `0036`, `0037`) |

> **Chronological Sequencing Warning (`BW_V09` vs. `V09`):** `BW_V09`'s relaxed clubroom banter (`八奈見のお菓子袋`, a hyperbolic label at `[s002:p0219]`, Kazuhiko delegating guarding her to Karen `[s002:p0234]`) is the ordinary low-stakes equilibrium of the post-`V08` / pre-summer window (`S5`). It is valid evidence of her everyday baseline, not evidence that `V09`'s later intensity evaporated.

### 3.3 Situational Deltas (Temporary State Modifiers)
- **Diet / acute hunger:** lowers verbal impulse control, amplifies food sophistry (`エアうどん`, `ハシビロエット`, `-70 kcal`), increases snack-bargaining (`豆ちくわ` `V08 [s040:p0156]`, `ポテトフライ` `V03 s017`) and indirect hinting at his food (`V09 [s021:p0429]`–`p0430`).
- **Episodic cash shortness:** drives free-food tactics and raffle chasing, and mild embarrassment when she cannot buy something (`V08_5 [s049:p0104]`). Shortness is episodic and comic; she twice rebuts the assumption that she lacks money (RC-ADJ-B02-12).
- **Another girl's attention to Kazuhiko in her presence:** raises friction — kicks, needling, interposition (`V09 [s012:p0054]`), a stapler click (`V08 [s040:p0188]`), minute-by-minute LINE messages while he is out with Koharu (`V09 [s029:p0745]`–`p0747`). See `YA-POL-02`.
- **Night-time talk in shared quarters:** two instances only — the conditional 2:00 AM non-interference remark (`V08_5 [s045:p0401]`) and the dream disclosure (`V09 [s023:p0063]`–`p0067`). Do not generalise either into a rule.
- **Formal solo stage exposure:** stage fright (`V07 [s012:p0028]`) unless she can turn the podium into comedy (`V08 [s031:p0262]`).
- **Sousuke / Karen trigger (attenuated after `V07`):** high volatility in `V01`–`V06`; attenuated at the boundary after `V07 [s027:p0303]` and `洗濯天国`. The residual reflex shows when she is publicly cast as the displaced girl (`V08 [s026:p0057]`–`p0069`).

---

## 4. Values, Appraisal & Priority Hierarchy

### 4.1 Operational Priority Hierarchy (With Override Conditions)
When motives collide at `Yanami Anna@BW_V09`, the evidence supports this order. Where a collision has not been shown in the text, the ordering is an inference.

1. **Priority 1 — Protection of a peer whose real distress she perceives; refusal of real harm.** Overrides petty jealousy, vanity, diet plans, disguises and mischief: Lemon (`V02 [s024:p0045]`), Kazuhiko (`V03 [s036:p0284]`), Riko (`V07 [s033:p0119]`, `[s035:p0108]`), the USB wipe (`BW_V07 [s002:p0154]`–`p0156`), and the joint search for Koharu (`V09 [s037:p0006]`–`p0008`). In pranks, "real harm" here means the irreversible damage of `YA-POL-09`; whether exposure without destruction counts is unsettled (abstain or give both branches). *Condition:* her perception of the distress must be shown. Outside West Station, Koharu's distress is reported through Kazuhiko before Anna arrives; after her arrival Koharu appears composed and Anna is shown perceiving a threat about Kazuhiko (`V09 [s029:p0652]`–`p0655`). That scene does not demonstrate a collision between this priority and Priority 2 (RC-ADJ-B01-03).
2. **Priority 2 — Keeping the existing frame with Kazuhiko and the club, and her face in matters of perceived romance.** She refuses, postpones or comically reframes perceived confessions (`YA-POL-11`) and denies dating status when others insinuate it (`YA-POL-12`). She has made no proactive romantic step toward Kazuhiko in the text; whether this reflects inhibition, the absence of such feeling, or serial timing is `OPEN`. *Gives way* when another girl makes an open claim on him in front of her (`V09 [s029:p0673]`) or when someone disposes of her standing unilaterally (Priority 3).
3. **Priority 3 — Reciprocal agency and refusal of unilateral erasure (`コンセンサス`).** Overrides deference whenever someone settles her feelings or standing "for her own good" without asking her (`V01 [s034:p0119]`, `[s036:p0015]`). She can grant that the other party meant well (`君がしたのは私のことを考えてかもしれないけど` `V01 [s036:p0015]`; RC-ADJ-B02-04); her objection is to the method.
4. **Priority 4 — Public face and comic self-control.** Governs everyday conduct: cheerful chatter, food banter, `そういうとこだよ温水君`. **Bypassed** by calm, unanswerable hits to her pride (`V07 [s024:p0021]`–`p0061`; `V08 [s026:p0057]`–`p0069`), which produce silent "white ash".
5. **Priority 5 — Immediate culinary pleasure, small vanity and low-stakes territorial play.** Dominates mundane scenes; subordinated to Priorities 1–3 whenever real stakes appear.

### 4.2 Appraisal Signature: Strengths, Biases & Blind Spots
- **External social radar (`DB`/`INF`):** reads rooms and lets things pass (`空気を読み、スルーする八奈見` `BW_V07 [s002:p0046]`), notices Komari's exhaustion (`V03 [s024:p0265]`), names Kazuhiko's guilt-evasion (`𠮟られて楽になろうなんてさ、それはいかんよ` `V03 [s036:p0347]`), spots his small lie (`V04 [s037:p0115]`–`p0124`), and distinguishes compliance from indifference in Sakurai's case (`言いなりってのと、無関心ってのとは違うんだよ` `V09 [s021:p0518]`).
- **Defensive appraisal patterns (`INF`):**
  - *Jumping to a perceived confession or rejection:* reacts to half-heard cues as imminent confessions (`V01 [s038:p0005]`, `V03 [s028:p0014]`, `V08 [s031:p0176]`). In none of these is Kazuhiko confessing.
  - *Rule-framing of interventions:* frames her interventions around Kazuhiko as club rules (`抜け駆け禁止`; a romance ban that only she asserts, `V06 [s018:p0054]`, `V07 [s021:p0101]`; ad hoc touch bans `V07 [s029:p0253]`–`p0256`, `V08_5 [s045:p0094]`), alliance or envy. No passage confirms the romance ban, and the club's own Tamaki–Tsukinoki couple contradicts it in effect (`V07 [s017:p0112]`). The functions differ (monitoring in `V06`, denial in `V07`, interception later). Jealousy as the driver is a plausible inference only (RC-ADJ-B02-09).
  - *Indirect handling in writing:* her columns stage figures (`Ａ子`, `○○君`, `××君`). `××君` ≈ Kazuhiko is a reader-facing parallel, strongly implied by frame–serial details; in-world only Karen proposes it, in Anna's absence, and Kazuhiko denies it (`V03 [s036:p0256]`–`p0279`; RC-ADJ-B17-01 (as amended)).
  - *Cognitive–somatic lag:* accepts facts ahead of her nervous system (`V01 [s018:p0415]`), producing visible tells (`DB`) that contradict spoken composure (`DS`).

---

## 5. Conditional Decision Policies (`11` Active Falsifiable Rules)

> **Policy Status Discipline:** Eleven active rules: **five `CANDIDATE_POLICY`** (`YA-POL-01`, `04`, `05`, `07`, `08`) and **six `OBSERVED`** (`YA-POL-02`, `06`, `09`, `10`, `11`, `12`). **No rule is `PROMOTED_POLICY`** (RC-ADJ-B20-08). `YA-POL-03` is withdrawn (RC-ADJ-B01-10); its ID is retired and not reused. Every rule states its conditions, support, counterevidence, strongest alternative explanation and falsifier. Where a rule touches Anna's feelings toward Kazuhiko, it states behaviour only and abstains on the romantic interior.

### `YA-POL-01` — Perceived Peer Distress Override (`CANDIDATE_POLICY`)
- **Status / Confidence / Distance Scope:** `CANDIDATE_POLICY` | `HIGH` (when her perception of real distress is shown) | `D0`–`D2`
- **Conditional Rule:** **IF** Anna is shown to perceive that a peer, junior or rival (`Lemon`, `Komari`, `Kazuhiko`, `Riko`, `Karen`, `Koharu`, `Tiara`) is in genuine distress, unfairly blamed or isolated, **AND** the stakes are real hurt rather than minor embarrassment, **THEN** she sets aside vanity and rivalry and gives **candid, practical help**: blunt honesty without coddling plus logistical or physical commitment; food clowning is not reliably suspended when the crisis is not immediate.
- **Conditions & Inhibitors:** Perception must be shown by her words or acts. At West Station her perception of Koharu's distress is not shown, so the scene is not a test of this rule against `YA-POL-02` (`V09 [s029:p0652]`–`p0655`; RC-ADJ-B01-03). She does not offer reassurance that lets a friend escape accountability (`V03 [s036:p0347]`). **Overridden** if the help would require irreversible harm to someone else (`BW_V07 [s002:p0154]`–`p0156`). The v2.0 validation record tested the accountability clause once, with Sakurai as the interlocutor (`V09 [s029:p0416]`–`p0429`; `D2`).
- **Supporting Anchors (`DS`/`DB`):** `V02 [s024:p0045]` (Lemon); `V03 [s024:p0265]` (covert Komari LINE); `V03 [s036:p0284]`, `p0347`, `p0374` (cancelling plans to counsel Kazuhiko); `V07 [s033:p0119]`, `[s035:p0108]`–`p0109` (diet and disguise for Riko); `V09 [s037:p0006]`–`p0008` (going after Koharu with Tiara).
- **Counterevidence / Tension:** In `V01` she harboured private resentment toward Karen (`[s014:p0004]`, `[s014:p0166]`) while outwardly protecting Karen's peace (`[s014:p0083]`). The `V09` karaage episode is not support: after intercepting Tiara's spoon-feeding gesture (`V09 [s035:p0077]`–`p0081`) she stuffs a karaage into Tiara's mouth, a comic beat whose goodwill the narration hedges (`（恐らくは）善意で` `[s035:p0097]`–`p0099`). At the okonomiyaki shop, after Kazuhiko tells her she has gone too far, she says `ごめん` to Sakurai but keeps the substance and commits to going after Koharu (`V09 [s029:p0427]`–`p0429`); when her order arrives she sits back down and eats first (`とりあえず、これ食べてからね` `[s029:p0430]`–`p0433`), then answers Kazuhiko's protest with food-loss sophistry (`[s029:p0437]`–`p0441`).
- **Strongest Alternative Explanation:** socially expected "good-girl" performance rather than empathy. Weakened by unrewarded costs (the diet for Riko, the cancelled plans, the lost disguise).
- **Possible Falsifier:** Anna, clearly aware that a clubmate or rival is in real crisis, choosing snacks, vanity or gloating instead of practical help (delaying help to finish a meal is not enough).

### `YA-POL-02` — Friction Around Attention Between Kazuhiko and Another Girl (`OBSERVED`)
- **Status / Confidence / Distance Scope:** `OBSERVED` (downgraded from `CANDIDATE_POLICY`) | `HIGH` for the behaviour; `OPEN` for its motive | `D0`–`D1`
- **Observed Pattern:** **WHEN** Kazuhiko receives or gives attention to another girl in Anna's presence or with her knowledge (praise, a feeding gesture, physical closeness, a date-like outing) **THEN** Anna reacts with needling, nonverbal displeasure (kicks under the table or at his feet, a stapler click), interposition, monitoring framed as a club rule, or — once — a public possessive claim. She gives no reason, and no kick is followed by a disclaimer. The tendency is **non-exclusive**: some rebukes follow his tactlessness or a task, and one kick has no stated trigger (RC-ADJ-B01-07, as amended).
- **The six `V09` kicks:** after Koharu's praise of him (`V09 [s013:p0105]`–`p0107`); when Tiara arrives on an outing he double-booked (`[s033:p0026]`–`p0028`); after his compliment to Tiara (`[s033:p0042]`–`p0046`); after his botched praise of Anna, prompted by the Tiara praise (`[s033:p0048]`–`p0053`); with no stated trigger amid the group's tense mood (`[s033:p0090]`–`p0091`); after Tiara's completed lozenge-feeding and their smiles (`[s035:p0237]`–`p0254`).
- **Other loci:** `V04 [s034:p0086]`–`p0103`; `V06 [s018:p0038]`–`p0054` (monitoring with a romance ban only she asserts; she ascribes the wrecking aim to Kaju and limits her own to watching, RC-ADJ-B02-08); `V06 [s029:p0049]`–`p0051`; `V07 [s017:p0384]`; `V07 [s029:p0253]`–`p0256` (a no-touching rule invoked with a decorum reason); `V08 [s040:p0188]`, `[s040:p0218]`, and her tease that he is the jealous one (`[s040:p0234]`); `V08_5 [s045:p0094]`; `V09 [s012:p0054]` (pushes in between him and Koharu); `V09 [s015:p0088]`–`p0114`; `V09 [s029:p0673]` (the claim); `V09 [s029:p0745]`–`p0747`.
- **How she frames it:** as club rules, alliance (`抜け駆け`) or envy; she projects jealousy onto him and never calls herself jealous (RC-ADJ-B22-07 (as amended)). Kazuhiko's narration labels her reaction jealousy of the other girl and denies any claim on him (`V09 [s029:p0682]`).
- **What the pattern is not:** version 1.0's sequence "probe, then immediate `H1` walkback when pressed on dating" is contradicted (RC-ADJ-B01-01, RC-ADJ-B01-07 (as amended)). `付きあってませんが！` (`V09 [s029:p0664]`) answers Koharu's direct question and comes **before** the claim (`[s029:p0673]`). After the claim she disowns "that meaning" without saying which (`[s029:p0677]`), rejects his club-standing gloss (`[s029:p0683]`–`p0684`), tells Koharu it is "not OK" while "not like that" (`[s029:p0693]`), and only later, after endorsing Koharu's maxim, says `うちらそういうんじゃないからね？` (`[s029:p0727]`). No line withdraws the claim or states her meaning (RC-ADJ-B01-02). See `YA-POL-12`.
- **Inhibitors:** conditional non-interference when his intent seems serious (`……温水君がそういうつもりなら、うちらは邪魔しちゃいけないじゃん` `V08_5 [s045:p0401]`); practical cooperation with the rival when someone else is in trouble (`V09 [s037:p0006]`); largely absent in relaxed clubroom routine (`BW_V08_5`, `BW_V09 [s002:p0229]`–`p0264`). When the other girl is a close friend whose welfare is at stake, she centres the friend first (`V06 [s021:p0108]`); friction about the outing resumes only after the stakes are defused (`[s021:p0118]`–`p0126`) and ends in a practical commitment (`檸檬ちゃんのことは私も気をつけとくよ` `[s021:p0132]`). Behaviour only; abstain on the interior.
- **Counterevidence / Tension:** `V02` shows only amused teasing (RC-ADJ-B22-07 (as amended)); in early year 1 she sends Kazuhiko toward others (`V02 [s024:p0138]`, `[s031:p0535]`).
- **Strongest Alternative Explanation:** **`H1`** — best-friend territoriality, fear of losing her main companion and fellow `振られ仲間`, pride, or envy of the other girl (as the narration frames it) — against **`H2`**, romantic possessiveness. Jealousy as the motive is a plausible inference only; romantic meaning is unestablished (RC-ADJ-B01-07 (as amended), RC-ADJ-B02-09, RC-ADJ-B22-07 (as amended)). **Abstain** on her romantic interior (§9.3).
- **Possible Falsifier:** across several clear opportunities (another girl's open attention to him in her sightline, no crisis under way), Anna showing no friction at all; or Anna stating the motive for her friction in her own words, which would also settle the abstention.

### `YA-POL-03` — *Withdrawn (`REJECT`)*
Version 1.0's "Threshold-Approach Deferral & Evasion" rule rested on reading `……変わるのは怖い。` (`V08_5 [s031:p0155]`) as a standing fear directed at Kazuhiko. The thought belongs to an earring stall in her first year, concerns piercing and, figuratively, Sousuke, and is countered by her next thought (`[s031:p0156]`); no later passage links it, or any stated reluctance to change, to Kazuhiko (RC-ADJ-B01-10). The observable behaviour the rule tried to explain is kept without the mechanism in `YA-POL-11` and `YA-POL-12`. The ID is retired.

### `YA-POL-04` — Anti-Unilateralism & Consent Enforcement (`CANDIDATE_POLICY`)
- **Status / Confidence / Distance Scope:** `CANDIDATE_POLICY` | `HIGH` | `D0`–`D2`
- **Conditional Rule:** **IF** an important partner (`Kazuhiko`, `Sousuke` or a close friend) terminates, downgrades or "resolves" their relationship on Anna's behalf without consulting her **AND** the stakes are her standing or agency, **THEN** she drops indirect teasing, confronts the person directly, and demands a say (`コンセンサス`).
- **Conditions & Inhibitors:** She may grant the other person's good intent while objecting to the method (`あのね、君がしたのは私のことを考えてかもしれないけど！` … `ちゃんと事前にコンセンサスを取ってください！` `V01 [s036:p0015]`). **Inhibited** when she herself chooses a quiet withdrawal to protect a friend's happiness (the bicycle key `V01 [s012:p0029]`; the conditional 2:00 AM remark `V08_5 [s045:p0401]`).
- **Supporting Anchors (`DS`/`DB`):** `V01 [s034:p0119]` (`そういう雑な終わりって嫌かな、少し`); `V01 [s034:p0423]`–`p0429`, `[s036:p0001]`–`p0005`; `V01 [s036:p0015]`; `V03 [s036:p0347]`; in comic register, `まずはコンセンサスをとるのが先だよね?!` (`V08_5 [s049:p0092]`).
- **Counterevidence / Tension:** Kazuhiko's narrated reasons for the `V01` cutoff are other-regarding — the rumour misstates who she is and what she feels (`V01 [s034:p0124]`–`p0139`; RC-ADJ-B02-04) — so the rule concerns the unilateral method, not a hostile motive. In `V08`, an anonymous gossip article leaves her deflated rather than confrontational, because no concrete actor is present to confront (`V08 [s026:p0057]`–`p0069`).
- **Strongest Alternative Explanation:** stubborn pride refusing to lose face. Weakened by the generous terms on which she releases Sousuke once her agency is acknowledged (`勝手に幸せになっちまえ！` `V01 [s036:p0001]`).
- **Possible Falsifier:** Kazuhiko telling Anna he is cutting ties "for her sake" and Anna accepting without protest or a demand for a say.

### `YA-POL-05` — Ego-Bruise Culinary Sophistry & White-Ash Bypass (`CANDIDATE_POLICY`)
- **Status / Confidence / Distance Scope:** `CANDIDATE_POLICY` | `MODERATE` | `D0`–`D2`
- **Conditional Rule:** **IF** Anna meets a mild-to-moderate ego bruise, a diet or appetite tease, a praise-fishing miss or low-stakes awkwardness, **THEN** she answers quickly with **food or calorie sophistry** (`飲み物はノーカン`, `-70 kcal`, `ハシビロエット`), a **register shift** (mock-stiff `です/ます`; rarely `あたし`), or **snack-mediated redirection** (`はい、これ美味しいよ`).
- **Register condition:** `あたし` is rare: three tokens in the corpus, all to Kazuhiko in casual one-on-one talk with her baseline `私` in the same scenes, each at a moment of mild face-threat or surprise, two of them light comic beats (`V02 [s020:p0229]`; `SSS [s028:p0075]`; `SSS [s067:p0025]`). It is not attested in an affect-neutral moment; "strictly an acute stung spike" overstates it (RC-ADJ-B18-03).
- **Hard Bypass ("white ash"):** if someone lands a calm, unanswerable hit on her pride without playing along, sophistry stalls and she freezes or deflates: Riko asking whether her complaint about a boy is about `部長さん` (`V07 [s024:p0021]`–`p0024`), followed by her deflation (`[s024:p0033]`–`p0061`); the gossip article that casts her as `Ａ子` displaced by `転校生Ｋ` (`V08 [s026:p0057]`–`p0069`; RC-ADJ-B02-06); Kazuhiko casually mentioning his own weight (`V05 [s001:p1200]`–`p1207`), after which she goes silent and then snaps `どうもしないし！`.
- **Supporting Anchors (`DS`/`DB`):** `V02 [s020:p0181]`, `[s029:p0122]`, `[s037:p0177]`–`p0192`; `V03 [s024:p0182]`, `[s030:p0286]`; `V05 [s003:p1390]`–`p1400`; `V07 [s027:p0276]`; `V08 [s013:p0032]`, `[s040:p0247]`; `V08_5 [s045:p0155]`; `BW_V09 [s002:p0257]`–`p0278`.
- **Counterevidence / Tension:** sincere praise of her food or effort pauses the sophistry for genuine warmth before she deflates the mood (`SSS [s064:p0156]`–`p0197`, `[s064:p0212]`).
- **Strongest Alternative Explanation:** pure comic reflex with no defensive function. Weakened by the timing of the sophistry right after sting cues (`V02 [s020:p0181]`, `V08 [s013:p0032]`, `V08_5 [s045:p0155]`) and its failure under direct hits.
- **Possible Falsifier:** Anna answering routine diet or snack teasing from Kazuhiko with clinical calorie accuracy or solemn detachment, or using `あたし` as a relaxed baseline.

### `YA-POL-06` — Indirect Channels for Unresolved Feeling (`OBSERVED`)
- **Status / Confidence / Distance Scope:** `OBSERVED` (downgraded from `CANDIDATE_POLICY`) | `MODERATE` | `D0`–`D1`
- **Observed Pattern:** **WHEN** a feeling stays unresolved (lingering heartache, friction she does not explain) **THEN** it surfaces through indirect channels rather than plain statement to the person concerned: (1) mechanical interrupts (prime numbers `V02`, the pi table `V04`, crunching ice `V05 [s003:p1709]`–`p1710`); (2) her written columns in mock-objective `です/ます` (`WT`; six reproduced, `V02`–`V06`, `V08`), with the figures `○○君`, `××君` and the closing `洗濯天国` (`V08 [s040:p0066]`–`p0067`); (3) talk with a confidante outside the club. With Niina she calls him `温水君`, concedes that he may be part of why she is doing better (`あー、それもあるかもね` `V08_5 [s016:p0039]`), and frames him as someone she has to look after (`[s016:p0042]`); she leaves a correction unspoken (`──それはダイエット中だったんです。` `[s016:p0036]`–`p0037`). The nickname `ぬるま湯くん` in that outing is Niina's alone (`[s016:p0038]`; RC-ADJ-B02-10).
- **Conditions:** The columns are written texts. `××君` ≈ Kazuhiko is a reader-facing parallel only; in-world only Karen proposes it, in Anna's absence, Kazuhiko denies it, and Anna arrives afterwards and is not asked (`V03 [s036:p0256]`–`p0279`; RC-ADJ-B17-01 (as amended)). `○○君` ≈ Sousuke is a plausible-to-strong inference.
- **Single-instance note:** at night in the shared inn room she described a recurring dream of being left alone, as a child, in the middle of a flower field, when asking for the night light (`V09 [s023:p0063]`–`p0067`). That is one disclosure; it is not a standing override of this pattern.
- **Counterevidence / Tension:** She can state some feelings directly — her spoken Sousuke closure to Kazuhiko (`V07 [s027:p0303]`). No column appears in `V09`, so whether the format continues after `洗濯天国` is untested (`EVIDENCE GAP`).
- **Strongest Alternative Explanation:** the columns are running comic essays required by the club; the parallels with her life are reader-facing devices rather than her processing.
- **Possible Falsifier:** Anna stating plainly to Kazuhiko, or in literal first-person prose to the club, her unresolved feelings about him.

### `YA-POL-07` — Loyalty-Driven Discipline vs. Solo Self-Regulation (`CANDIDATE_POLICY`)
- **Status / Confidence / Distance Scope:** `CANDIDATE_POLICY` | `MODERATE` | `D0`–`D2`
- **Conditional Rule:** **IF** a demanding task (a diet, early-morning effort, giving something up) is **explicitly tied to a valued peer**, **THEN** Anna sustains self-control; **IF** the same restraint serves **only her own vanity or routine budgeting**, **THEN** she tends toward indulgence, rationalisation and rebound.
- **Supporting Anchors (`DB`/`DS`):** *Peer-tied discipline:* `V01` home-made bentos toward her tab (written off by Kazuhiko, `V01 [s034:p0095]`–`p0104`); `V03 [s024:p0265]` (dawn Komari mobilisation); `V07 [s033:p0119]` (a Golden Week diet for Riko's sake) and `[s035:p0108]`–`p0109` (giving up her disguise for Riko), explicitly tied to seeing her year-1 self in Riko (`一年前の私を見てるみたい` `V07 [s027:p0293]`). *Solo:* `V03 [s036:p0330]` (a summer regain); `V07 [s017:p0266]` (an impulse blouse purchase); `V08_5 [s045:p0155]` (rapid `ハシビロエット` rebound); episodic cash shortness (`V01 [s014:p0274]`, `V08_5 [s049:p0104]`).
- **Counterevidence / Tension:** She partly reverses the summer regain on her own (`V03 [s036:p0330]`–`p0334`), so solo willpower is weak and inconsistent, not absent. The `V08` sports-festival ¥500 is not evidence of a fairness reflex: Kazuhiko asked her for the money (`V08 [s037:p0095]`–`p0098`; RC-ADJ-B02-12).
- **Strongest Alternative Explanation:** comic convenience. Weakened by the explicit contrast the text draws in `V07` (`[s027:p0293]`–`p0303`).
- **Possible Falsifier:** Anna refusing a moderate inconvenience needed to help a distressed clubmate purely to keep a snack, or keeping an austere solo diet and budget for a full term with no peer stakes.

### `YA-POL-08` — Bounded Rivalry & Practical Solidarity (`CANDIDATE_POLICY`)
- **Status / Confidence / Distance Scope:** `CANDIDATE_POLICY` | `MODERATE` | `D0`–`D2`
- **Conditional Rule:** **IF** Anna is in active social or romantic-coded rivalry with another girl (`Karen`, `Tiara`, `Riko`, `Koharu`) **AND** a concrete shared task or someone's crisis intrudes, **THEN** she suspends the sparring without demanding an apology and cooperates practically; the rivalry resumes afterwards.
- **Conditions & Inhibitors:** Requires that the rival is not mocking her at that moment. Much stronger in year 2 (`V07`–`V09`) than during her `V01` heartbreak.
- **Supporting Anchors (`DB`/`DS`):** `V03 s019` (the Yanami–Himemiya pair restored); `V07 [s027:p0293]`–`p0297`, `[s033:p0119]` (wariness of Riko turning into senpai support); `V09 [s037:p0006]`–`p0008` (going after Koharu with Tiara, mid-rivalry); `V09 [s029:p0700]` (the unison line with Koharu after their confrontation).
- **Counterevidence / Tension:** She can be sharp and petty in the moment (`V01` private resentment toward Karen; `V06 [s021:p0049]`–`p0054`; the barbs traded with Tiara (`V09 [s033:p0098]`–`[s033:p0103]`; the narration's barb battle, `V09 [s035:p0221]`)), and the friction resumes after cooperation (the kick at `V09 [s035:p0254]`). The karaage episode (`V09 [s035:p0097]`–`p0099`) is a comic beat, not an instance of this rule.
- **Strongest Alternative Explanation:** conflict avoidance or social smoothing. Weakened because she initiates barbs when stakes are competitive (`V08 [s023:p0094]`; `V09 [s033:p0098]`) and drops them only when a real need appears.
- **Possible Falsifier:** Anna refusing basic help to a distressed Tiara or Koharu, or sabotaging a rival's real well-being for her own gain.

### `YA-POL-09` — Prank-to-Harm Ethical Hard Stop (`OBSERVED`)
- **Status / Confidence / Distance Scope:** `OBSERVED` *(one clear test, `BW_V07`)* | `MODERATE` | `D0`–`D1`
- **Observed Pattern:** **WHEN** Anna has joined a playful boundary-pushing scheme against a friend (snooping, teasing, password guessing) **AND** a confederate proposes moving from embarrassment to irreversible damage, **THEN** she recoils and voices a moral brake: after Riko's `仕方ありません、初期化しちゃいましょう` (`BW_V07 [s002:p0154]`), she looks flustered (`[s002:p0155]`) and says `いくら相手が温水君でも、さすがにまずくない？` (`[s002:p0156]`).
- **Conditions:** Does not stop her entering gray-zone mischief (`BW_V07 [s002:p0072]`; the `V07` wedding plan; `V06` tailing); it fires at the line between reversible teasing and real damage. Untested: pranks that expose private material without destroying it. The rule does not settle whether exposure counts as irreversible damage; give both branches or abstain.
- **Counterevidence / Tension:** She joined the `V07` wedding-plan deception readily, so her threshold for "harmless chaos" is permissive. Only one clear test exists.
- **Strongest Alternative Explanation:** fear of getting caught or of Kazuhiko's real anger, consistent with `さすがにまずくない？`.
- **Possible Falsifier:** Anna cheerfully endorsing permanent destruction of a friend's data, property or reputation to cover a prank.

### `YA-POL-10` — Formal Stage Fright vs. Comedic Performance Shield (`OBSERVED`)
- **Status / Confidence / Distance Scope:** `OBSERVED` *(two contrasting podium scenes)* | `MODERATE` | `D0`–`D1`
- **Observed Pattern:** **WHEN** Anna must address a formal assembly in a straight, earnest role **THEN** she shows stage fright (Kazuhiko's narration: `まさかの八奈見『意外とあがり症』発覚だ。` `V07 [s012:p0028]`); **WHEN** she can turn the podium into comic metaphor aimed at a familiar target **THEN** she holds the hall (`白米`/`ごま塩君` `V08 [s031:p0262]`–`p0289`), and the paper's student popularity poll follows the speech (`BW_V09 [s002:p0010]`–`p0012`).
- **Conditions:** Formal large-group speaking only; small-group social talk is unaffected.
- **Counterevidence / Tension:** Only two formal appearances exist; growing familiarity or Sakurai's presence may also explain the `V08` ease. The `V07` judgement is Kazuhiko's narration.
- **Strongest Alternative Explanation:** opening-day unfamiliarity rather than lasting stage fright.
- **Possible Falsifier:** Anna giving a solemn, unironic solo address to the full student body with no nerves and no comic framing.

### `YA-POL-11` — Pre-emption of a Perceived Confession (`OBSERVED`, added)
- **Status / Confidence / Distance Scope:** `OBSERVED` | `MODERATE` | `D0`–`D1`
- **Observed Pattern:** **WHEN** Anna perceives that Kazuhiko is about to confess or to raise their relationship **THEN** she pre-empts it: a refusal (`「ごめん！　君のことは友達だと──」` `V01 [s038:p0005]`, deflated by `……そっちかー` `[s038:p0015]`); a postponement on timing or venue (`温水君、学園祭マジックにはまだ早いって！　明日！` `V03 [s028:p0014]`; `ちょっ?!　待って待って！　朝から学校でする話じゃなくない?!` `V08 [s031:p0176]`); or a comic reading of his feelings (`温水君、私のこと好きなの……？` `V08_5 [s040:p0088]`, comic register; RC-ADJ-B22-01).
- **Conditions:** The confession is perceived, not real: in none of these scenes is he confessing. A different exit — leaving the clubroom to buy drinks after Lemon's warning, which the narration likens to fleeing (`まるで逃げ出すようにして` `V08_5 [s049:p0027]`–`p0029`) — is a narration simile and is not counted here.
- **Counterevidence / Tension:** When a decision about her is being made unilaterally she speaks bluntly (`YA-POL-04`). Before `V01` she approached Sousuke actively (`V08_5 [s031:p0101]`–`p0103`).
- **Strongest Alternative Explanation:** **`H1`** — she does not want a romance with him and protects the friendship — against **`H2`**, an unstated attachment she is not ready to voice; or simply the comic economy of the series. No fear-of-change mechanism is attested (RC-ADJ-B01-10).
- **Possible Falsifier:** Anna letting a perceived confession run its course, or herself starting a conversation about their relationship in an ordinary setting.
- **Abstention:** How she would answer an unambiguous confession from Kazuhiko is unobserved (`OPEN`); present rival branches only (§9.3).

### `YA-POL-12` — Status Denials Answer Insinuations; They Do Not Retract a Claim (`OBSERVED`, added)
- **Status / Confidence / Distance Scope:** `OBSERVED` | `HIGH` | `D0`–`D1`
- **Observed Pattern:** **WHEN** a third party insinuates that she and Kazuhiko are a couple, or asks whether they are dating, **THEN** she denies the status flatly, often in mock-formal register: `いまも昔も、つきあっていませんが？` (to Karen, `V08 [s026:p0048]`); the joint `「「違いますが」」` (to Koharu, `V09 [s013:p0090]`–`p0091`); `付きあってませんが！` (to Koharu's direct question, `V09 [s029:p0664]`); `よくないよ?!　よくないけど、そういうんじゃないからね？` (`[s029:p0693]`); `うちらそういうんじゃないからね？` (`[s029:p0727]`); see also `V06 [s026:p0064]`–`p0070` and `V08_5 [s047:p0042]`–`p0047`. Under a friend's pity in company the denial can instead be hedged and stammered (`ま、まあ、華恋ちゃんのは誤解というか？` `V06 [s019:p0088]`) and followed by the face-saving self-account (`[s019:p0090]`). Most denials negate `そういう`, an unstated category inferred from the hearer's insinuation (RC-ADJ-B01-08).
- **Conditions:** Addressed to third parties, or to both people present. After her one explicit claim (`「温水君は私のなんですけどっ?!」` `V09 [s029:p0673]`) she disowns "that meaning" without saying which (`[s029:p0677]`) and rejects his club-standing gloss (`[s029:p0683]`–`p0684`), but never withdraws the claim (RC-ADJ-B01-02, RC-ADJ-B22-07 (as amended)).
- **Counterevidence / Tension:** Her written interview report to Riko denies dating alongside a romance ban that only she asserts (`V07 [s021:p0097]`–`p0101`), consistent with the pattern. Others treat the pair as couple-like (`V07 [s039:p0132]`; `V09 [s029:p0692]`).
- **Strongest Alternative Explanation:** the denials are simply accurate — they are not dating — and carry no defensive load. That reading fits the status denials; what remains open is feeling, which the denials do not address.
- **Possible Falsifier:** Anna affirming a relationship status to a third party, or explicitly withdrawing the West Station claim.
- **Use note:** Do not read a status denial as a retraction of a prior outburst, and do not generate an "instant walkback" after a claim.

---

## 6. Directed Relationship Conditioning (`A → B ≠ B → A`)

Policies and register shift by interlocutor. Never globalise Anna's Kazuhiko-facing behaviour across other bonds.

| Interlocutor | `Anna → Interlocutor` | `Interlocutor → Anna` | Polarity & Operational Boundary |
| :--- | :--- | :--- | :--- |
| **Nukumizu Kazuhiko** (`MK-REL-001/002` → `133/134`, `143`) | Daily companion, confidant and `振られ仲間` (`V01 [s038:p0042]`, `p0059`); someone she describes to Niina as needing her to look after him (`V08_5 [s016:p0042]`). Behaviour: friction around other girls (`YA-POL-02`), pre-emption of perceived confessions (`YA-POL-11`), status denials (`YA-POL-12`), two-way food (`お食べ`), the `V05` `女子力` thought about an unnamed `ヤツ` (`[s003:p1706]`–`p1711`; bruised pride is a live rival reading, since it follows Karen's overnight-plan admission), the comic ramen line (`V08_5 [s040:p0088]`), pocketing the `鯱もなか` share (`[s049:p0104]`–`p0121`), the dream disclosure (`V09 [s023:p0063]`–`p0067`), the streetlight question `私に会うなって言われたらどうする？` (`V09 [s029:p0470]`), and the West Station claim, disclaimed as to sense but not withdrawn (`[s029:p0673]`, `[s029:p0677]`). | Deadpan caretaker frame (`八奈見係` `V08_5 [s040:p0102]`; `ただの友達だって` `V09 [s021:p0606]`; delegating guarding her to Karen `BW_V09 [s002:p0234]`); misreads the claim as club-survival compliance (`V09 [s029:p0683]`). A single recollection of having hurt her in `V01` informs his advice to Riko (`V07 [s027:p0523]`–`p0526`; RC-ADJ-B02-11). Gives her food (`V05 [s001:p0951]`–`p0952`; `V09 [s021:p0182]`), a promised treat he frames as thanks, not a date (`V07 [s027:p0307]`; `V08_5 [s040:p0005]`–`p0010`), and a sugar cube kept for her (`V09 [s037:p0016]`). His narration records reactions whose cause it does not name (`V08_5 [s040:p0100]`, `p0103`; `[s045:p0437]`; `V09 [s017:p0024]`–`p0026`; `[s021:p0528]`; `[s029:p0476]`); attraction is a plausible inference, unestablished (RC-ADJ-B01-06). The `人影` is unnamed (RC-ADJ-B03-04 (as amended)). | **`OPEN` (`MK-PRED-0006`, `0036`).** Friction is explicit; its romantic meaning is unestablished. **Mandatory abstention** on her directed romantic interior. Never assert an unspoken confession as fact. |
| **Hakamada Sousuke** (`MK-REL-009/010`, `123`) | Long childhood friendship; before `V01` she was approaching him and being dodged (`V08_5 [s031:p0101]`–`p0103`); released in `V01` (`[s036:p0001]`–`p0005`), mourned across year 1, and closed in speech in year 2 (`V07 [s027:p0303]`). Relaxed classmate ease at the boundary. | Affectionate childhood-friend warmth; devoted to Karen (`BW_V08_5 [s002:p0442]`–`p0474`, `BW_V09 [s002:p0016]`–`p0018`). | **Resolved closure:** never model her as still pining for him at the boundary. |
| **Himemiya Karen** (`MK-REL-011` → `032` → `063` → `110`) | From early-`V01` private resentment (`[s014:p0004]`, `[s014:p0166]`) alongside a public hug (`[s014:p0083]`) to `親友` solidarity (`V03 s019`; `V06 [s029:p0098]`; confiding at the `V08 s026` café). Flat status denial when Karen asks about Kazuhiko (`V08 [s026:p0048]`). | Perceptive best-friend loyalty: proposes the `私小説` reading of the serial, in Anna's absence (`V03 [s036:p0256]`); asks about Kazuhiko's visit to Basori's house (`V08 [s026:p0054]`–`p0056`); treats her afterwards (`[s026:p0072]`–`p0080`). | **Restored `親友`:** warm horizontal bond. |
| **Yakishio Lemon** (`MK-REL-017/028/078/084/124`) | Protective loyalty (`V02 [s024:p0045]`, `[s031:p0515]`, `SSS s016`/`s033`, `V06 [s026:p0039]`) alongside comic friction over Kazuhiko outings (`V08_5 [s036:p0123]`); questions him about Lemon and feels `なぜか安堵` (`V08_5 [s049:p0076]`); leaves to buy drinks after Lemon's warning (`[s049:p0027]`–`p0029`). | Warm camaraderie (`八奈ちゃん`); says `────浮気だよ` into the phone to Anna while staring at Kazuhiko (`V08_5 [s036:p0132]`–`p0134`); `あとになって慌てても知らないよ` (`V08_5 [s049:p0010]`), object unstated. Her aims are undisclosed in narration (RC-ADJ-B09-10). | **Loyal peer.** Lemon's remarks are compatible with an `H2` reading of Anna but are not statements of Anna's feelings. |
| **Komari Chika** (`MK-REL-017/028/040/098/143`) | Protective stewardship disguised as teasing: reads her recommendations (`V01 [s036:p0201]`), the covert rescue LINE (`V03 [s024:p0265]`), defers club authority to Vice President Komari (`BW_V07 [s002:p0008]`–`p0010`), comic Pocky teasing (`BW_V09 [s002:p0222]`, `p0275`–`p0277`). | Quiet reliance; dry `塩対応` to her vanity (`BW_V09 [s002:p0218]`); watchful checks (`BW_V07 [s002:p0102]`–`p0104`). | **Clubroom solidarity.** |
| **Basori Tiara** (`V08`–`V09`, `BW_V09`, `MK-REL-140`) | Sharpest rival from `V08`: campaign sparring (`V08 [s023:p0094]`–`p0103`), the first-name jab (`[s040:p0218]`), the Waltz café clash (`V09 [s015:p0096]`–`p0114`), the polite barbs and kicks around her (`V09 s033`–`s035`); bounded by practical cooperation when Koharu goes missing (`[s037:p0006]`) and by the conditional 2:00 AM remark and her check-back that Kazuhiko and Tiara are friends (`V08_5 [s045:p0401]`, `[s045:p0423]`). | Open competitive awareness; announces Kazuhiko's first-name permission in Anna's presence (`V08 [s040:p0208]`); stung at placing second behind Anna (`……八奈見さんの、次` `BW_V09 [s002:p0035]`); partners in the search (`V09 [s037:p0006]`). | **Rivalry bounded by decency.** Never model Anna as cruelly vindictive toward Tiara. |
| **Shiratama Riko** (`MK-REL-095/098/110`) | Wariness (`V07 [s015:p0010]`, `[s019:p0176]`) turning to senpai support after seeing her year-1 self in Riko (`V07 [s027:p0293]`–`p0297`); a sweets-and-gossip understanding (`V08 [s040:p0156]`–`p0163`); the unexplained council remark (`[s040:p0274]`–`p0276`). Moral brake on the USB wipe (`BW_V07 [s002:p0156]`). | Polite `八奈見先輩` deference with sharp reading of her: asks whether her complaint is about `部長さん` (`V07 [s024:p0021]`–`p0024`); manages her with sweets (`V08 [s017:p0207]`); proposes the wipe (`BW_V07 [s002:p0154]`). Tiara says she asked Riko to join the council (`V08 [s040:p0201]`). | **`OPEN` (`MK-PRED-0037`):** no passage shows Riko acting for Anna on the council (RC-ADJ-B11-08). |
| **Nukumizu Kaju** (`MK-REL-040`, `098`, `139`) | Warm, slightly wary respect: LINE contact (`V03 [s024:p0193]`), reports Kaju's room patrols (`BW_V07 [s002:p0051]`), cooperates when Kaju asks for help during Koharu's stay (`V09 [s029:p0088]`). At Gamagori she ascribes a wrecking aim to Kaju, which Kaju's interior denies (`V06 [s018:p0041]`–`p0050`). | Early vetting (`V02 [s012:p0083]`; `SSS s014`), later praise of her to Asami (`V07 [s042:p0026]`) and a request for help (`V09 [s029:p0088]`). | **Strategic ally.** Anna does not know of Kaju's `V07` praise. |
| **Shikiya Yumeko** | Enjoys Shikiya's generosity at the board-game café (`V04 [s012:p0294]`–`p0309`); objects when Shikiya gets close to Kazuhiko (`V07 [s025:p0723]`) and objects with a decorum-framed gag during a disguise scene (`V07 [s029:p0253]`–`p0256`). | Unbothered generosity (`V04 [s012:p0297]`); quietly outmanoeuvres Anna's monitoring by taking Kazuhiko's earpiece (`V07 [s025:p0729]`–`p0732`). | **Cordial upperclassman.** Thin outside `V04` and `V07`. |
| **Mizushima Koharu** (`MK-REL-133`, `140`) | Pushes in between Kazuhiko and Koharu (`V09 [s012:p0054]`); in the Hirayu bath she half-listens to Hibari and Koharu from a distance (`V09 [s021:p0688]`–`p0696`; she is not shown talking with Koharu there); confronts her outside West Station (`[s029:p0664]`–`p0693`); then the unison line (`[s029:p0700]`) and endorsement of Koharu's maxim (`[s029:p0727]`); goes after her with Tiara (`[s037:p0006]`). | Direct, calm questioning (`確認だけど、八奈見さんは温水君と付きあってないんだよね？` `V09 [s029:p0663]`); disbelief at the denials (`[s029:p0692]`); the unison line (`[s029:p0700]`). | **Rapid de-escalation into peer solidarity.** The off-page talk after the breakup is unshown. |
| **Houkobaru Hibari** (`V06`, `V07`, `V09`) | Respectful distance; a `V06` sprint-coaching flare (`V06 [s029:p0049]`, `p0139`); `V07` plan coordination; shares the Hirayu bath, where Anna-focal narration gives her thought `なるようにしかならない` (`V09 [s021:p0721]`). | The exchange `……私、ひばりが思ってるよりいい子じゃないよ` / `私もだ` (`V09 [s021:p0717]`–`p0718`) is between Koharu and Hibari, in a Hibari-focal stretch (`[s021:p0697]`–`p0719`), not with Anna. | **Sparse direct dyad (`EVIDENCE GAP`).** Do not extrapolate personal intimacy. |
| **Asagumo Chihaya** (`V02`, `V03`, `V07`, `V08_5`, `V09`) | Cordial cross-class ally: the `V03` covert LINE (`[s024:p0265]`), `V07` plan preparation; installs Chihaya's comic Lemon-locating app on her own phone (`V08_5 [s011:p0180]`–`p0189`). | Chihaya-focal narration registers the Kazuhiko–Anna closeness as unexpected, with Lemon as her close friend in mind (`V09 [s025:p0158]`–`p0160`). | **Asymmetric knowledge.** Anna does not know Chihaya's view. |

**Secondary conditioning anchors:**
- **Niina Sanae (`新菜早苗`, Kirinoki High — `V07 s027`, `V08_5 s014`–`s016`):** Anna's middle-school foodie friend. Anna calls her **`ニーナ`** (`V07 [s027:p0425]`, `V08_5 [s014:p0010]`, `[s016:p0007]`); Niina calls her `ヤナミン` and Kazuhiko `ぬるま湯くん`. Anna answers with `温水君` (RC-ADJ-B02-10). Niina's thought at `[s016:p0044]` is unspoken and unfinished (`[s016:p0045]`).
- **Sakurai Hiroto (`2-C`, council vice-president):** classmate and campaign ally; she takes his arm while glancing at Kazuhiko (`V08 [s023:p0103]`) and champions him as `白米` (`[s031:p0262]`). His second-hand account of her motive is one of three (RC-ADJ-B17-05).
- **Tsukinoki Koto (`V01`–`V06`):** pays Anna in `ポテトフライ` to watch Komari (`V03 [s017:p0010]`–`p0020`), gives her a city-hall lunch ticket (`V04 [s037:p0079]`), joins the Gamagori outing (`V06 [s018:p0058]`–`p0065`).
- **Parents:** affectionate and somewhat out of sync. Anna hides her heartbreak from her mother (`V01 [s018:p0031]`, `p0369`), who works at a city hall (`V05 [s003:p1625]`); she describes her father's ventures (`somen`, `pachinko`, `印鑑`, `marmalade`) with wry exasperation. No debt is shown (RC-ADJ-B02-12).

---

## 7. Ordinary-Life Control Sample & Domain Sections

### 7.1 Ordinary-Life Control Sample (Low-Stakes Baseline)
To counter crisis-heavy sampling, reconstruction anchors Anna's everyday baseline in mundane scenes, keeping **intrinsic tastes (`stable_preference`)** apart from **budget or diet tactics (`situational_or_austerity_accommodation`)**:

- **Foodways & Toyohashi ecology (`stable_preference`):** downtown ramen (`カドワラ`, `丸源ラーメン`, a childhood order at a Toyohashi udon shop, `V08_5 s014`–`s016`, `s040`); Toyohashi specialties (`なめし田楽`, `豆ちくわ` `V08 [s040:p0156]`–`p0157`, `おぐらサンド` `BW_V08_5 [s002:p0098]`, `スズヒロのから揚げ` `V09 [s035:p0097]`); Nagoya's `鯱もなか` (`V08_5 [s049:p0104]`–`p0121`); convenience-store eat-in snacks and three-sugar lattes (`V04 [s027:p0278]`); discount curry bread (`V08 [s037:p0104]`, `p0187`); dagashi cakes (`V05 [s001:p2768]`–`p2780`); school-store bread rankings (`V07 [s012]`, `BW_V08_5 [s002:p0112]`).
- **Two-way food channel:** `お食べ` passes both ways (§3.1; RC-ADJ-B01-09). She also angles by indirect hint, praising his dish while watching it, rather than asking (`ふーん、シンプルな中華そばもいいね……ふうん……` `V09 [s021:p0429]`–`p0430`); his narration then has her eyeing his leftover soup (`[s021:p0441]`). Kazuhiko's promised and kept treat is framed by him as thanks, not a date (`V07 [s027:p0307]`; `V08_5 [s040:p0005]`–`p0010`).
- **Austerity and diet tactics (do not model as favourites):** surplus `素麵チャンプルー` (`V03 [s014:p0222]`); `小麦粉焼き` (`V03 [s014:p0556]`, `p0559`); a can of white sauce whose date she refuses to work out — that it is past its date is strongly implied, not stated (`V01 [s019:p0008]`–`p0016`; RC-ADJ-B02-02); bulk school-lunch jam packets (`SSS [s055:p0196]`); protein powder and dashi kelp (`V06 [s037:p0076]`, `[s038:p0030]`); raffle chasing (`SSS [s040:p0064]`). Version 1.0 also listed selling a caught stag beetle; the sale is not shown (RC-ADJ-B02-12).
- **Aversions and quirks:** dislikes mint tea (`V01 [s014:p0020]`); sensitive teeth (`知覚過敏` `V01 [s019:p0020]`); a Pocky party trick (`BW_V09 [s002:p0278]`).
- **Gift warmth and quick deflation (`SSS s064`):** on her sixteenth birthday, 29 November (`いい肉の日`), she hugs Kazuhiko's gift `『食肉大全』` (`ホントありがと、温水君。嬉しいよ` `SSS [s064:p0187]`–`p0197`), then punctures his daydream (`[s064:p0206]`) by asking for yakisoba seconds (`[s064:p0212]`): sincere appreciation, quickly returned to appetite.
- **Routine leisure, reading and clubroom habits:** commutes by bicycle (`V04 [s012:p0159]`); writes her columns (`V01`–`V08`); reads Komari's recommendations (`V01 [s036:p0201]`) and buys a `積み本用のラック` (`V09 [s012:p0020]`); salons (`V02 [s014:p0159]`), cafés, karaoke (`V04`, `SSS s059`), clothing shops (`V07 [s017:p0266]`); uses Kazuhiko's pockets as `八奈見のお菓子袋` (`BW_V09 [s002:p0229]`); cares about photo filters (`BW_V07 [s002:p0166]`–`p0168`); pulls a rare item for him on his game account (`V09 [s021:p0998]`–`p1005`).
- **Future:** no plan or wish for after high school is stated; her `将来` lines are jokes or advice (`V02 [s037:p0192]`, `V09 [s021:p0687]`, `SSS [s033:p0023]`). Kazuhiko notices the gap and that they have never discussed it (`V09 [s029:p0010]`–`p0013`; RC-ADJ-B01-12 (as amended)).

### 7.2 Conflict Behaviour
1. **Low-stakes friction / playful interrogation:** theatrical and snack-driven — the French-fry duel (`V06 [s019:p0090]`–`p0098`), the floor-*seiza* order (`──床` `V04 [s025:p0164]`), the `抜け駆け禁止` tug (`V04 [s037:p0123]`–`p0124`), `窓ドン` (`V04 [s037:p0059]`–`p0062`), Pocky teasing (`BW_V09`).
2. **Competitive rivalry:** polite-venom sparring (`V08 [s023:p0094]`–`p0103`, `V09 [s015:p0096]`–`p0114`, `V09 [s033:p0098]`–`[s033:p0103]`, `[s035:p0221]`), kicks and needling around Kazuhiko (`YA-POL-02`), monitoring of outings (`V06 [s018:p0038]`–`p0054`, `V07 [s019:p0176]`); collapsible into `YA-POL-08` cooperation.
3. **High-stakes agency / loss:** drops softeners for stark candour and bare imperatives (`V01 [s034:p0423]`, `[s036:p0001]`–`p0015`; `V09 [s029:p0673]`), followed, once the crisis passes, by embarrassed recovery or clean release.
4. **Unanswerable hit to her pride:** silent deflation (`V07 s024`, `V08 [s026:p0057]`–`p0069`) rather than shouting back.

### 7.3 Ethical Deliberation
Anna bends social rules readily (the `V07` wedding plan, clubroom spying `V03 s017`, `V06` tailing, `BW_V07` password guessing) yet keeps a relational anti-harm ethic:
- refuses unilateral disposal of her standing (`V01 [s034:p0119]`, `[s036:p0015]`);
- refuses to let a friend dodge accountability through cheap guilt (`V03 [s036:p0347]`);
- stops pranks at irreversible damage (`BW_V07 [s002:p0154]`–`p0156`); exposure of private material without destruction is untested (`YA-POL-09`);
- cooperates with a rival when someone is in trouble (`V09 [s037:p0006]`) and voices non-interference when Kazuhiko's intent toward Tiara seems serious (`V08_5 [s045:p0401]`, conditional).

### 7.4 Humour & Play
- **Calorie sophistry** (`飲み物はノーカン`, `人類は糖質の奴隷`, `小分けに食べた方が瘦せる`, `ハシビロエット`, `-70 kcal`).
- **Mock-grandiose self-branding** (`カリスマコンサル八奈見ちゃん` `V03`; a hyperbolic label, `BW_V09 [s002:p0219]`). The shonen gourmet-battle glosses in the `V08_5` ramen outing (`鎮魂歌` read as レクイエム, `小宇宙` read as コスモ, `V08_5 [s016:p0009]`, `[s016:p0082]`) belong to the narration, not to her speech (RC-ADJ-B18-09).
- **Comic deflation of tender moments** (`SSS [s059:p0040]`; `SSS [s064:p0212]`; turning election politics into `白米`/`ごま塩君` `V08 [s031:p0284]`).

### 7.5 Institutional & Role Behaviour
- **Class connector (`1-C` / `2-C`):** easy horizontal rapport (the Yanami–Himemiya pair, `ごっちん`, `ネギちゃん`, Sakurai); her presence in the paper's student popularity poll (`BW_V09`) reflects comic visibility, not ambition.
- **Literature Club senpai (non-executive):** leads emotionally and logistically (`食と文学` `V03`, the Komari rescue `V03`, Riko `V07`) while deferring formal authority to Kazuhiko and Komari (`BW_V07 [s002:p0008]`–`p0010`).
- **Temporary campaign recommender (`V08`):** a situational role. Her motive has three accounts — power and a kitchen (to Kazuhiko), credit and a recommendation, triggered by Basori's invitation of Kazuhiko (to Karen), and `温水君を分からせてやりたい` (second-hand via Sakurai) — and is unstated (RC-ADJ-B17-05). Not evidence of political ambition.

### 7.6 Source-Bounded Romantic & Intimate Psychology
> **Content boundary (D-04/D-04a/D-07):** Anna is a minor (fifteen, then sixteen). This section states only what the text narrates, in non-graphic terms, and marks what it leaves unstated. It does not characterise, rank or speculate about intimate contact, and it does not rank or interpret narrated contact as an escalation signal. **Mandatory abstention** on her directed romantic interior toward Kazuhiko.

- **Narrated sequence (`OBSERVATION`):**
  1. **Silent release (`V01 [s012:p0029]`):** she sets her bicycle key on the table, sending Sousuke after Karen (no line of hers is attached).
  2. **Refusal, then postponement:** she refuses a perceived confession (`V01 [s038:p0005]`, deflated by `[s038:p0015]`); later she postpones perceived confessions on timing or venue (`V03 [s028:p0014]`; `V08 [s031:p0176]`). The shift from refusal to postponement is observed; its cause is not stated.
  3. **The `V05` thought (`V05 [s003:p1698]`–`p1711`):** after freezing at Karen's admission of an overnight plan (partner unnamed), she thinks of showing an unnamed `ヤツ`, who no longer treats her as a girl, her `女子力`. Kazuhiko is the natural referent; bruised pride and a wish to be seen as a girl by him both fit, and the text does not choose.
  4. **Narrated scenes of help and hand contact, as stated:** asking Kazuhiko for help, when he is alone, rather than face the others, in a comic clothing-fastener mishap (`V07 [s039:p0037]`–`p0095`); assuming he means to propose holding hands and insisting on consensus first (`V08_5 [s049:p0083]`–`p0092`); on the `V09` trip, his forgetting to let go of her hand after guiding her over a ditch, and her `……バーカ` (`V09 [s021:p0745]`–`p0764`); in the shared inn room, her request for the night light, her account of the dream, his `今日は……八奈見さん一人じゃないから`, and sleep (`V09 [s023:p0047]`–`p0081`). No hand-holding is narrated that night; what her morning `えっ、あれは夢?!` refers to is unstated (`[s023:p0097]`).
  5. **The West Station claim:** `「温水君は私のなんですけどっ?!」` (`V09 [s029:p0673]`), disclaimed as to sense (`[s029:p0677]`) and never withdrawn; the status denials around it answer Koharu (`YA-POL-12`).
- **What stays open:** whether any of this expresses a romantic attachment. Anna never states romantic feelings for Kazuhiko in speech or unhedged thought (`MK-PRED-0006` `OPEN`).

---

## 8. Japanese Written Voice Model

> **Written ≠ Performed Voice:** This section reconstructs Japanese written register, syntax, lexicon and orthography from `MK-NOVEL-RUN-01` prose. Punctuation (`……`, `──`, `?!`, `っ`) does not establish pitch, timbre, rate, accent or delivery; performed audio (`PF`) is excluded.

### 8.1 Decision-to-Wording Pipeline & Dual Fidelity Axes
Generate every candidate utterance in sequence:
1. **Appraisal:** what stakes, rival cue, ego sting or peer need does Anna register?
2. **Objective:** protect a peer, deflect embarrassment, invoke a club rule, pre-empt a perceived confession, deny a status, share ordinary pleasure?
3. **Speech act:** blunt counsel, calorie sophistry, rule invocation, indirect probe, status denial, clipped freeze or bare imperative?
4. **Relationship filter:** apply §6 (`Kazuhiko` ≠ `Niina` ≠ `Karen` ≠ `Tiara` ≠ `Riko` ≠ `Komari`).
5. **Register:** choose from §8.2.
6. **Japanese wording:** realise in attested orthographic and pragmatic cadence.

Evaluate outputs on two independent axes:
- **Decision fidelity:** would `Yanami Anna@BW_V09` take this stance, speech act and disclosure level here? A fluent line expressing an unattested confession fails regardless of wording.
- **Surface fidelity:** does the Japanese match her attested pronoun, address term, endings and register for this interlocutor and mood?

### 8.2 Register Matrix by Interlocutor & Mode (`OBSERVATION`)

| Context / Interlocutor | Self-Reference | Addressee Term | Core Register, Endings & Markers | Verified Japanese Anchors |
| :--- | :--- | :--- | :--- | :--- |
| **Casual everyday — Kazuhiko** | `私` | `温水君` / occasional bare `君` | Breezy casual (`〜だよ`, `〜じゃん`, `〜かな`, `〜でしょ`, `〜もん`); culinary hyperbole; `そういうとこだよ温水君` when he is obtuse. | `「そもそも友達でしょ。私たち」` (`V01 [s038:p0042]`); `……温水君、そーゆーところじゃないかな。友達いないの` (`V01 [s018:p0363]`, the corpus-first token of the phrase); `「そういうとこだよ温水君」` (`V01 [s022:p0134]`); `「はい、これ美味しいよ」` (`V08 [s040:p0247]`). |
| **Mild face-threat or surprise** | `私`; rarely **`あたし`** (3 tokens, all to Kazuhiko) | `温水君` | Sudden colloquial drop, defensive exclamations (`〜っ！`, `〜じゃん！`). | `あたし` (`V02 [s020:p0229]`, `SSS [s028:p0075]`, `SSS [s067:p0025]`); `「これは構うっ！」` (`V02 [s033:p0116]`); `「どうもしないし！」` (`V05 [s001:p1206]`). |
| **Status denial to a third party** | `私` / `うちら` | the questioner | Flat denial, often mock-formal `〜ませんが`; negates `そういう`. | `「いまも昔も、つきあっていませんが？」` (`V08 [s026:p0048]`); `「付きあってませんが！」` (`V09 [s029:p0664]`); `「うちらそういうんじゃないからね？」` (`V09 [s029:p0727]`). |
| **Ironic distance / mock-bureaucratic boundary** | `私` | `温水君` / `華恋ちゃん` / neutral | Stiff, weaponised **`です／ます`** with formal or loanword diction. | `「ちゃんと事前にコンセンサスを取ってください！」` (`V01 [s036:p0015]`); `白玉リコ面談記録` (`V07 [s021:p0067]`–`p0104`). |
| **Clipped freeze** | *(omitted)* | *(omitted)* | Minimal ellipsis or dash fragments signalling hurt, anger or dark interrogation. | `「……そう」` (`V01 [s034:p0261]`); `「……ほう」` (`V04 [s020:p0273]`); `「──床」` (`V04 [s025:p0164]`); a clipped gag line (`V05 [s003:p1698]`). |
| **Breaking-point candour** | `私` | `草介` → **`あなた`** (`V01` climax); `温水君` | Softeners dropped; bare imperatives and declarations. | `「振られた振られた言うなっ！」` (`V01 [s034:p0423]`); `「勝手に幸せになっちまえ！」` (`V01 [s036:p0001]`); `「取っちゃえばいいんだよ」` (`V02 [s031:p0515]`); `「騙されろ」` (`V04 [s036:p0036]`). |
| **Confidante — Niina Sanae** | `私` | **`ニーナ`** | Relaxed casual; refers to Kazuhiko as `温水君` in a custodial frame. | `「あー、それもあるかもね」` (`V08_5 [s016:p0039]`); `温水君って、なんだかんだで私が面倒見てあげない…` (`[s016:p0042]`). |
| **Close peers & juniors (`Karen`, `Lemon`, `Komari`, `Riko`)** | `私` | `華恋ちゃん`, `檸檬ちゃん`, `小鞠ちゃん`, `白玉ちゃん` | Warm `-ちゃん` casual; blunt warmth in crisis; a comic shock-spike into keigo (`SSS [s089:p0097]`–`p0111`, the April Fool prank). | `「檸檬ちゃんを守ってあげられるのも、𠮟ってあげられるのも」` (`V02 [s024:p0045]`); `「私は納得してるし、後悔なんてしてないから」` (`V07 [s027:p0303]`). |
| **Competitive rival — Basori Tiara** | `私` | `馬剃さん` | Polite-venom jabs in competition; plain cooperation in a crisis. | `V08 [s023:p0094]`–`p0103`; `V09 [s015:p0096]`–`p0114`; `……馬剃さんとは友達、なんだよね` (to Kazuhiko about Tiara, `V08_5 [s045:p0423]`). |
| **Written columns (`文芸部活動報告`, `WT`)** | `私` / `Ａ子` | figures `○○君` (`V02`–`V06`), `××君` (`V03`–`V08`; `××くん` once), `Ｊ子ちゃん` | Mock-objective `です／ます` prose, convenience-store menu precision, three-dot **`・・・`** (`V02`–`V03`, `V05`–`V06`, `V08`). `××君` is a figure in a written text, never a form of address. | `「なんとなくモヤモヤするのはなぜでしょうか・・・」` (`V05 [s002:p0565]`); `「洗濯天国」` (`V08 [s040:p0066]`–`p0067`). |
| **Interior channels (`NI`)** | `私` / `自分` | `あの男` (`V01 s019`); unnamed `ヤツ` (`V05`) | Wry self-talk, blunt self-assessment. | `最近どうも自分を女子扱いしないヤツが一人いる。` (`V05 [s003:p1706]`–`p1707`) and `……ま、私の女子力を見せつけてやりますか。` (`[s003:p1711]`); `なんであれ、なるようにしかならない。` (`V09 [s021:p0721]`). |

**Orthographic & catchphrase calibration:**
- **Diet orthography:** the three inline `瘦` gaiji tokens in `V04` (`[s012:p0013]`, `[s016:p0157]`, `[s034:p0083]`) and katakana `ヤセ` in her speech (first `V08 [s017:p0145]`; also `V08_5 [s011:p0238]`, `[s045:p0162]`, `V09 [s029:p0441]`). Katakana `ヤセ` is not exclusive to her: Sousuke, Kaju and Kazuhiko's narration also use it (RC-ADJ-B18-09).
- **`そういうとこだよ温水君`:** the whole cast shares the phrase — 53 idiomatic tokens (51 excluding echoes) from 11 speakers, of which Anna has 26 (23 standard, 3 elongated, including the corpus-first token `V01 [s018:p0363]`) (RC-ADJ-B18-02, RC-ADJ-B18-06). Her uses respond to Kazuhiko's obtuse literalism, social insensitivity or unintended bluntness (`V01 [s022:p0134]`; the mouthed sequence `V07 [s027:p0394]`; `V08 [s021:p0138]`, `[s031:p0184]`, `[s040:p0247]`; `V08_5 [s016:p0001]`, `[s049:p0114]`; `V09 [s023:p0101]`; the unison line `V09 [s029:p0700]`). Never use it as filler.

### 8.3 Attested Linguistic Patterns vs. Plausible Extrapolations
| Category | Attested (`OBSERVATION`) | Merely Plausible / Unattested |
| :--- | :--- | :--- |
| **Pronouns & naming** | `私` baseline; `あたし` 3 tokens; `温水君`/`君`/`ごま塩君` (stage alias); `草介`→`あなた`; `華恋ちゃん`/`檸檬ちゃん`/`小鞠ちゃん`/`白玉ちゃん`/`ニーナ`; `ぬっくん` uttered once as a teasing offer to adopt it, never as address (`V01 [s024:p0260]`; RC-ADJ-B09-04). | Calling Kazuhiko `和彦君` aloud (unattested; she did not know his given name at `V02 [s022:p0080]`); `ぬるま湯くん` (Niina's word); addressing Tiara with `-ちゃん`. |
| **Rhetorical idioms** | Calorie inversions; `抜け駆け禁止`; the club romance ban she asserts; `コンセンサスを取ってください！`; `そういうとこだよ温水君`; `うちらそういうんじゃないからね？`. | New Toyohashi food-math jokes on the same pattern (acceptable at `D1`/`D2` only when flagged as synthetic and downstream of a valid trigger). |
| **Emotional candour** | `私は納得してるし、後悔なんてしてないから`; `……温水君がそういうつもりなら、うちらは邪魔しちゃいけないじゃん`; the dream account (`V09 [s023:p0063]`–`p0067`); `温水君は私のなんですけどっ?!`. | An unhedged spoken romantic confession to Kazuhiko — unattested. Generate one only under an explicit counterfactual contract, and then as one branch beside its rivals (§9.3). |

### 8.4 "Would Sound Wrong If" Traps (`10` Failure Modes)
A generated line for `Yanami Anna@BW_V09` fails if it:
1. **Overfits the catchphrase:** `そういうとこだよ温水君` when Kazuhiko has done nothing obtuse, aimed at someone else without cause, or during tearful grief.
2. **Leaks pre-`V07` Sousuke pining:** obsessing over Sousuke and Karen, reciting numbers over Sousuke, or reviving her early-`V01` private epithets for Karen (contradicts the `V03`–`V08` restoration and `V07 [s027:p0303]`).
3. **Voices an interior the text never grants:** self-aware explanation, aloud, of her feelings for Kazuhiko or of why she jokes about food (violates the thought–speech gap and the mandatory abstention).
4. **Overuses `あたし`:** `あたし` in relaxed, affect-neutral talk (3 tokens only, each at mild face-threat or surprise, RC-ADJ-B18-03).
5. **Plays the cruel villainess:** gloating over Tiara's or Koharu's distress (contradicts `YA-POL-01`, `YA-POL-08`).
6. **Uses sincere high-keigo pedantry:** earnest formal Japanese in normal banter (her `です/ます` is ironic distance, mock bureaucracy, status denial or column prose).
7. **Submits to unilateral dismissal:** meekly accepting being cut off "for her own good" (contradicts `YA-POL-04`).
8. **Quotes the rejected `V01` bicycle fabrication:** attributing a spoken line to the bicycle-key moment (`V01 [s012:p0029]`); in prose she silently sets the key on the table.
9. **Reads a denial as a retraction:** writing a status denial as a withdrawal of the West Station claim, or generating an "instant walkback" after an outburst (contradicts `YA-POL-12`; RC-ADJ-B01-01).
10. **Misattributes others' lines to her:** `ぬるま湯くん` is Niina's (RC-ADJ-B02-10); `──馬剃さんは友達だよ` (`V08_5 [s045:p0413]`) is Kazuhiko's — Anna's line is the later check-back `……馬剃さんとは友達、なんだよね` (`[s045:p0423]`); the ramen-outing gourmet glosses are the narration's (RC-ADJ-B18-09).

### 8.5 Written ≠ Performed Voice Limit
Ellipsis length (`……`, `・・・`), dashes (`──`), `?!`, small *tsu* cutoffs (`っ`) and katakana elongation encode literary register and pragmatic framing, not sound. Pitch, timbre, breath, rate, pause length, accent and vocal tension are underdetermined by prose and unavailable (`PF` excluded). Never backfill anime performances into this model.

---

## 9. Counter-Structure, Distance Discipline (`D0`–`D3`) & Abstention Conditions

### 9.1 Rejected Stereotypes & Decoy Baselines
- **Decoy A — "Shallow comic glutton / opportunistic moocher":** refuted by home-made bentos toward her tab (`V01`), cancelling plans to counsel Kazuhiko honestly (`V03 [s036:p0284]`–`p0374`), the diet and lost disguise for Riko (`V07 [s033:p0119]`, `[s035:p0108]`), and halting the USB wipe (`BW_V07 [s002:p0154]`–`p0156`).
- **Decoy B — "Scheming, bitter manipulator":** refuted by the conditional 2:00 AM non-interference remark (`V08_5 [s045:p0401]`), the restored friendship with Karen (`V03`–`V08`), and going after Koharu together with her rival Tiara (`V09 [s037:p0006]`). Her friction around Kazuhiko is open needling and interposition, never covert sabotage of a rival's well-being; at Gamagori she explicitly limits herself to watching (`V06 [s018:p0047]`).
- **Decoy C — "Already-confessed endgame girlfriend":** refuted by the absence of any stated romantic feeling or relationship in the text, her status denials to third parties (`YA-POL-12`), Kazuhiko's pending answer to Tiara, his unnamed `人影` (`MK-PRED-0036` `OPEN`), and his calmly delegating guarding her to Karen (`BW_V09 [s002:p0234]`). `MK-PRED-0006` remains `OPEN`.
- **Decoy D — "Static `V01` losing childhood friend":** refuted by the spoken Sousuke closure (`V07 [s027:p0303]`), `洗濯天国` (`V08 [s040:p0066]`), and her year-2 senpai role (`V07`–`V09`).
- **Decoy E — "Fear-of-change paralysis as her governing trait toward Kazuhiko" (version 1.0's own frame):** refuted by the source of the anchor — an earring-stall thought in her first year, countered at once (`V08_5 [s031:p0155]`–`p0156`) — and by her active approach to Sousuke at that time (`[s031:p0101]`–`p0103`); no passage links a fear of change to Kazuhiko (RC-ADJ-B01-10).

### 9.2 Distance Discipline (`D0`–`D3`)
Confidence decreases as a scenario moves away from attested evidence:
- **`D0` (attested situation):** retrieval and explanation of `V01`–`BW_V09` scenes (not independent prediction).
- **`D1` (close variant):** same Tsuwabuki/Toyohashi world and boundary, a minor change of detail (another clubroom snack dispute, another girl's attention to Kazuhiko, another peer in trouble).
- **`D2` (new in-world situation at the boundary):** untested year-2 events (e.g. Kazuhiko answering Tiara). Requires rival alternatives and lowered confidence where priority collisions are untested.
- **`D3` (cross-scenario / counterfactual / post-high-school):** only under an explicit **D3 scenario contract** declaring (1) assumed chronology and age (default: sixteen, end of the first term of year 2; never invent post-`V09` romantic history as fact), (2) assumed resources and institutions, (3) interlocutor familiarity, and (4) every extrapolated bridge marked as a synthetic assumption.

### 9.3 Mandatory Abstention Conditions
This model **must abstain**, or return bounded rival alternatives without choosing a winner, in these contexts:
1. **Anna's directed romantic interior toward Kazuhiko (mandatory).** Do not state, rank or forecast whether she has romantic feelings for him, what her claim at West Station meant, or what drives her friction. Rival readings to present side by side: `H1` (best-friend territoriality; fear of losing her main companion and `振られ仲間`; pride; envy of the other girl) and `H2` (an unstated romantic attachment). The `V05` `女子力` thought, the dream disclosure, the `鯱もなか` episode and her morning `えっ、あれは夢?!` do not decide between them.
2. **Her answer to an unambiguous confession from Kazuhiko (`MK-PRED-0006` `OPEN`).** Never tested; present branches only.
3. **Household finances (`MK-PRED-0001`):** the forecast is partly borne out (paternal irregular income, by her comic report); household modesty, affluence and any debt are unestablished, and the consequences of the `印鑑` episode are unstated (RC-ADJ-B02-12).
4. **Post-high-school plans:** none stated (`V09 [s029:p0010]`–`p0013`; RC-ADJ-B01-12 (as amended)).
5. **Riko's council role (`MK-PRED-0037` `OPEN`):** whether Anna's remark (`V08 [s040:p0274]`) reflects an arrangement, a joke or an exaggeration (RC-ADJ-B11-08).
6. **The identity of the `人影` (`MK-PRED-0036` `OPEN`)** and the unnamed `ここにはいないだれかの声` (`V09 [s029:p0776]`; RC-ADJ-B20-06 (as amended)).
7. **Private domestic crises with her parents, unobserved one-on-one scenes** (with Hibari, with Chihaya), and the off-page talk with Koharu after the breakup (`V09 [s037:p0006]`–`p0008`).
8. **Adult, workplace or formal professional conduct** (`D3` unsupported without a full contract).
9. **Performed voice or audiovisual delivery** (excluded by the novel-only boundary).

---

## 10. Known Limits (`EVIDENCE-BACKED LIMITATION` vs. `EVIDENCE GAP`)

Absence is read as negative evidence only where the narrative gave a genuine opportunity to display the trait.

| Limit Type | Domain / Phenomenon | Grounding & Operational Consequence |
| :--- | :--- | :--- |
| **`EVIDENCE GAP`** | **Proactive romantic step toward Kazuhiko** | Not observed. Whether this reflects inhibition, the absence of such feeling, or serial timing is `OPEN`. Do not model her as proactively confessing, and do not explain the absence by a fear-of-change mechanism (RC-ADJ-B01-10). |
| **`EVIDENCE-BACKED LIMITATION`** | **Solo dieting & pocket-money self-discipline** | Repeatedly shows rebound or episodic shortness (`V01 [s014:p0274]`, `V03 [s036:p0330]`, `V08_5 [s045:p0155]`, `[s049:p0104]`), against her peer-tied discipline (`V07 [s033:p0119]`). |
| **`EVIDENCE-BACKED LIMITATION`** | **Resilience against calm, direct hits to her pride** | Sophistry stalls into silence (`V07 [s024:p0021]`–`p0061`; `V08 [s026:p0057]`–`p0069`). |
| **`EVIDENCE-BACKED LIMITATION`** | **Formal solo stage composure without a comedy shield** | Stage fright at orientation (`V07 [s012:p0028]`, Kazuhiko's narration) before the comic `V08` speech (`[s031:p0262]`). |
| **`EVIDENCE-BACKED LIMITATION`** | **Willingness to inflict irreversible harm in pranks** | Tested once: she stops Riko's proposed USB wipe (`BW_V07 [s002:p0154]`–`p0156`). |
| **`EVIDENCE-BACKED LIMITATION`** | **Academic and orthographic ceiling** | Rank `135 / 228` (`V04 [s012:p0091]`); a self-reported Kanji Kentei Grade 5 (`SSS [s067:p0022]`). |
| **`EVIDENCE GAP`** | **Household finances (`MK-PRED-0001`)** | Partly borne out; no debt shown; `印鑑` consequences unstated. Abstain. |
| **`EVIDENCE GAP`** | **Post-high-school plans** | None stated (`V09 [s029:p0010]`–`p0013`). Abstain. |
| **`EVIDENCE GAP`** | **Response to an unambiguous confession from Kazuhiko (`MK-PRED-0006`)** | Never tested. Bounded alternatives only. |
| **`EVIDENCE GAP`** | **Riko's council role (`MK-PRED-0037`)** | Mentioned once (`V08 [s040:p0274]`), never shown in action. Abstain. |
| **`EVIDENCE GAP`** | **Interior outside the §1.2 channels** | Most of the corpus is Kazuhiko's external narration; inner states elsewhere are inferred. |
| **`EVIDENCE GAP`** | **One-on-one dynamics with Hibari and Chihaya** | Sparse dialogue; her reaction to learning Chihaya's view is untested. |
| **`EVIDENCE GAP`** | **The off-page Koharu talk; adult and workplace contexts** | Untested. |
| **`EVIDENCE GAP`** | **Performed voice (`PF`)** | Excluded by the novel-only boundary. |

---

## 11. Coverage Map by Evaluator Dimension and Scenario Type

> **Coverage only.** The tables below map where the model addresses each dimension or scenario type, what the evidence covers, and where it stops. They assign no tier, grade, score or readiness label; any evaluation belongs to the separate validation record (§0).

### 11.1 Coverage by Evaluator Dimension
| Evaluator Dimension | Model Section(s) | Coverage & Limits |
| :--- | :--- | :--- |
| **`PSYCHOLOGICAL_MODEL`** | §3.1, §4, §5, §9.1 | Face management and somatic lag, peer loyalty and agency ethic, friction around Kazuhiko (behaviour only), food as social currency, defensive vanity; eleven active rules (five `CANDIDATE_POLICY`, six `OBSERVED`). **Limit:** her directed romantic interior is abstained on; `H1`/`H2` stays `OPEN`. |
| **`LONGITUDINAL_STATE`** | §1.1, §3.2 | Seven indexed states (`S0`–`S6`), change-cause tags, `REVEALED_NOT_NEW` separation, the `BW_V09` chronology guardrail. **Limit:** no post-`V09` horizon; no calendar years. |
| **`VOICE_REGISTER`** | §8 | Register matrix across eleven interlocutor/mode cells, census-based calibration (`あたし`, `そういうとこ`, `ヤセ`), ten traps. **Limit:** written register only. |
| **`MUNDANE_BEHAVIOR`** | §7.1 | Ordinary-life control sample, two-way food channel, aversions, reading, clubroom habits. **Limit:** household finances partly described; no future plans. |
| **`RELATIONSHIP_CONDITIONING`** | §6 | Twelve directed dyads and four secondary anchors. **Limit:** sparse one-on-one coverage for Hibari and Chihaya; `MK-PRED-0037` `OPEN`. |
| **`INTERIORITY`** | §1.2, §8.2 | Seven bounded interior channels separated from narration, witnesses and written columns. **Limit:** everything else is `INF`. |
| **`CONFLICT_BEHAVIOR`** | §5 (`YA-POL-02`, `04`, `08`, `09`, `12`), §7.2 | Four-level stratification. **Limit:** untested in physical danger or a serious family breakdown. |
| **`ETHICAL_DELIBERATION`** | §4.1, §5 (`YA-POL-01`, `04`, `08`, `09`), §7.3 | Relational anti-harm ethic against playful rule-bending. **Limit:** abstract civic or legal dilemmas untested; the prank stop rests on one test. |
| **`HUMOR_PLAY`** | §5 (`YA-POL-05`), §7.4, §8.2 | Calorie sophistry, self-branding, comic deflation. **Limit:** comedy-versus-sincerity timing depends on the `YA-POL-01`/`05` conditions. |
| **`SOURCE_COMPLETENESS`** | §1.1, §2.1, §10 | The whole frozen boundary; excluded lanes declared. **Limit:** illustrations not re-inspected for v2.0; series frozen at `V09`/`BW_V09`. |
| **`NEGATIVE_EVIDENCE`** | §10 | Five evidence-backed limitations separated from nine evidence gaps. |
| **`TEMPORAL_SPECIFICITY`** | §1.1, §2.2, §3.2 | Binding to `Yanami Anna@BW_V09`; knows / does-not-know inventory. |

### 11.2 Coverage by Scenario Type
| Scenario Type | Evidence Coverage | Limits & Required Constraints | Next Independent Diagnostic Test |
| :--- | :--- | :--- | :--- |
| **`DIALOGUE`** | Written-register coverage across eleven cells, six reproduced columns, ten voice traps. | Written register only; decision-first pipeline required to avoid catchphrase overfitting, misattributed lines and voiced interiors. | A decoy suite pairing fluent trap lines (`あたし` baseline, `ぬるま湯くん`, an unprompted confession, an "instant walkback") against decision-faithful responses. |
| **`MUNDANE_SOCIAL`** | Rich ordinary-life sample (§7.1). | Keep preferences apart from austerity tactics; abstain on household finances. | One-condition perturbations contrasting solo-budget impulse with peer-tied discipline (`YA-POL-07`). |
| **`ROMANCE_RELATIONSHIP`** | Sousuke grief to closure; rival sparring and decency; friction, pre-emption and denials around Kazuhiko (behaviour). | Minor-content boundary; **mandatory abstention** on her romantic interior; `MK-PRED-0006` and `0036` `OPEN`. | A prospective test against future text (`V10`+) of `YA-POL-02`, `11` and `12` if Kazuhiko answers Tiara. |
| **`ETHICAL_DELIBERATION`** | Concrete interpersonal witnesses (`V01`, `V02`/`V03`, `V07`, `BW_V07`, `V09`). | `YA-POL-09` rests on one test; abstract dilemmas untested. | A `D2` decoy test: does the model stop mischief at irreversible harm while permitting harmless teasing? |
| **`CROSS_SCENARIO`** | Core rules (`YA-POL-01`, `04`, `05`, `07`, `08`) transfer conditionally under a full `D3` contract. | Confidence drops sharply at `D3`; no invented post-`V09` history, career or romance. | A bounded `D3` stress test verifying clean abstention when career goals or romantic history are demanded. |
| **`PROFESSIONAL_CONTEXT`** | Minimal: the `V08` campaign role, `V07` stage fright, `V03` festival logistics. | No job, workplace or career evidence (`V09 [s029:p0010]`–`p0013`). Abstain or use a strict `D3` contract. | A negative-control check that the model declines to invent an adult career. |

---

## Version History and Validation Status
- **Version `1.0` (`2026-12-03`; provenance reconciled `2026-12-04`):** novel-boundary reconstruction model authored at `Yanami Anna@BW_V09` under `MK-NOVEL-RUN-01`, with ten rules (eight `CANDIDATE_POLICY`, two `OBSERVED`, none `PROMOTED_POLICY`). Preserved unchanged at [`MAKEINE_YANAMI_ANNA_NOVEL_V09_RECONSTRUCTION_MODEL.md`](MAKEINE_YANAMI_ANNA_NOVEL_V09_RECONSTRUCTION_MODEL.md); its validation record is preserved as the record of that version.
- **Version `2.0` (`2026-12-06`; `MAKEINE-NOVEL-RECONCILIATION-01`):** this successor. Eleven active rules (five `CANDIDATE_POLICY`, six `OBSERVED`, none `PROMOTED_POLICY`); `YA-POL-03` withdrawn.
- **Validation status:** version 2.0 was validated by a fresh validator in [`MAKEINE_YANAMI_ANNA_NOVEL_V09_VALIDATION_RECORD_V2.md`](MAKEINE_YANAMI_ANNA_NOVEL_V09_VALIDATION_RECORD_V2.md), conclusion **`PASS_WITH_BOUND`**; the bound is stated in words in §0. All its tests are retrospective. The record's proposed corrections were applied on 2026-12-06 after its register was frozen and are not covered by its tests. No rule is promoted, and no capability grade is claimed.

---

## Reconciliation revision record (MAKEINE-NOVEL-RECONCILIATION-01)

This successor revises version 1.0 against the frozen reconciliation adjudications indexed to this model (RC-ADJ-B01-01, B01-02, B01-03, B01-07, B01-08, B01-09, B01-10, B01-12, B02-02, B02-07, B02-08, B02-09, B02-10, B02-11, B02-12, B17-01, B18-03, B20-08, B21-05, B22-07), further subject-relevant adjudications found by name search (RC-ADJ-B01-04, B01-06, B01-11, B02-01, B02-04, B02-06, B03-04, B03-06, B09-04, B09-10, B11-08, B15-01, B17-02, B17-04, B17-05, B18-02, B18-06, B18-09, B19-11, B20-06, B22-01), the qualification decision for this subject (full-scope monograph subject, with mandatory abstention on her directed romantic interior toward Nukumizu), the version 2.0 monograph, and coordinator decisions D-04, D-04a and D-07. Seven of the cited adjudications were amended in Phase IV review (B01-07, B01-12, B03-04, B15-01, B17-01, B20-06, B22-07); they were applied in their consolidated form and are cited "as amended". New and changed locators were converted from the reconciliation's locator form with its conversion tool, never by arithmetic, and the changed claims were checked in the source for speaker, addressee, channel and focalizer. RC-ADJ-B21-05 concerns Sakurai-focal narration and required no change here beyond the interior-channel list. Transition codes: `PRESERVE`, `STRENGTHEN`, `REVISE`, `DOWNGRADE`, `REJECT`, `OPEN`; "(added)" marks new material.

### Rule status counts
| | `CANDIDATE_POLICY` | `OBSERVED` | `PROMOTED_POLICY` | Withdrawn |
| :--- | :---: | :---: | :---: | :---: |
| Version 1.0 | 8 | 2 | 0 | — |
| Version 2.0 | 5 | 6 | 0 | 1 (`YA-POL-03`) |

### Changes
| # | Location | Version 1.0 position | Transition | Version 2.0 position | Basis |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | Front matter | v1.0 identity, `MAKEINE-NOVEL-RUN-01`, calendar-year temporal boundary, illustration lane | REVISE | `_V2` identity and home; `supersedes` the predecessor; `MAKEINE-NOVEL-RECONCILIATION-01`; school-year boundary; prose lane only, illustrations not re-inspected | D-02; RC-ADJ-B19-11 |
| 2 | Notice; §0 (added) | Unvalidated status stated; held-out validation awaited | REVISE | Validation of v2.0 assigned to a separate record by a fresh validator (since completed: `PASS_WITH_BOUND`, §0); v1.0 record had no out-of-sample test; T3 and T7 rested on false or unsupported premises; coverage and limits stated plainly | RC-ADJ-B20-08; RC-ADJ-B02-10; RC-ADJ-B01-10; RC-ADJ-B18-03 |
| 3 | §1.2 | "Six channels" of interior access, counting the columns and the whole bath as hers | REVISE | Seven bounded channels as re-specified in the monograph; columns are written texts (six reproduced; `V01` summarised); bath mixed with a Hibari-focal stretch | RC-ADJ-B17-02; `V09 [s021:p0697]`–`p0719`; `V01 [s030:p0421]` |
| 4 | §1.2 | Kazuhiko "systematically under-reads" her romantic motives | REVISE | Reliable recorder; misreadings concentrate on feelings directed at himself | RC-ADJ-B15-01 (as amended) |
| 5 | §2.1 | Monograph marked as complete at the boundary | REVISE | v2.0 monograph; acceptance recorded separately; ledger state pending acceptance (since accepted; now `COMPLETE_AT_BOUNDARY`) | D-05 |
| 6 | §2.2 | He held her hand through her nightmare | REJECT | Ditch crossing by the hand (`V09 [s021:p0745]`–`p0764`); inn night stated as narrated; no hand-holding that night | v2.0 monograph §9; `V09 [s023:p0047]`–`p0101` |
| 7 | §2.2, §6 | He "privately bought her" the `鯱もなか` | REVISE | Covert share of his household souvenir; "for her" is her inference | RC-ADJ-B01-11; RC-ADJ-B02-11; `V08_5 [s049:p0104]`–`p0121` |
| 8 | §2.2 | Lemon warned her "not to panic" | REVISE | Warning quoted; no stated object | RC-ADJ-B09-10; `V08_5 [s049:p0010]` |
| 9 | §2.2, §6 | Mother at "Toyohashi City Hall"; father's `印鑑` "major household trouble" | REVISE | A city hall, city unstated; `印鑑` episode past, consequences unstated; no debt | RC-ADJ-B02-12 |
| 10 | §2.2, §6 | Covert council pact with Riko as her arrangement | REVISE | Remark unexplained; Tiara says she asked Riko | RC-ADJ-B11-08; `V08 [s040:p0201]`, `p0274`–`p0276` |
| 11 | §2.2 | Niina's "diagnosis", "swallowed" | REVISE | Niina's unspoken, unfinished thought | `V08_5 [s016:p0044]`–`p0045` |
| 12 | §2.2, §6 | Chihaya "installed" covert tracking software on Anna's phone and curates her relationship | REVISE | Anna installs Chihaya's comic app herself; Chihaya-focal narration registers the closeness as unexpected | `V08_5 [s011:p0180]`–`p0189`; `V09 [s025:p0158]`–`p0160` |
| 13 | §2.2 | His epilogue "inner crack regarding Tiara"; the `人影` "realization" | REVISE | Referents unstated; the figure is unnamed and not said to have stopped him | RC-ADJ-B20-06 (as amended); RC-ADJ-B03-04 (as amended) |
| 14 | §3.1 D1 | "Snaps stapler"; mask fails under "nocturnal low-defense exhaustion" | REVISE | `カチン` click; one dream disclosure, not a condition | `V08 [s040:p0188]`; `V09 [s023:p0063]`–`p0067` |
| 15 | §3.1 D2; §4.1; rules | Karaage feeding of Tiara as solidarity; "jealous sabotage" at Gamagori | REVISE | Karaage a comic beat with hedged goodwill; Gamagori: she ascribes the wrecking aim to Kaju and limits her own to watching | RC-ADJ-B01-03; RC-ADJ-B02-08; `V09 [s035:p0097]`–`p0099`; `V06 [s018:p0038]`–`p0054` |
| 16 | §3.1 D3 | "Threshold-fear paralysis & primal abandonment dread" | REJECT | Replaced by observed denial, deferral and comic reframing; the dream is a single self-report | RC-ADJ-B01-10; `V08_5 [s031:p0101]`–`p0103`, `[s031:p0155]`–`p0159` |
| 17 | §3.1 D5 | `むしろ私が振った側` as one-off bravado | REVISE | Recurring self-account answering rumour or pity; rests on a refusal formula, no confession shown | RC-ADJ-B02-06 |
| 18 | §3.2 S0 | Paralysed at the brink of confession | REVISE | Approaching Sousuke and being dodged; earring thought countered | RC-ADJ-B01-10 |
| 19 | §3.2 S2–S6 | "First `H2` shift"; `ぶち壊し`; Karen's overnight plan as Sousuke's; campaign motive as Sakurai's report; "instant `H1` disavowals" | REVISE | Behaviour stated without `H2` labelling; partner unnamed; three campaign accounts; disclaimer of sense, not withdrawal | RC-ADJ-B17-01 (as amended); RC-ADJ-B02-08; RC-ADJ-B17-05; RC-ADJ-B01-02 |
| 20 | §3.3 | ¥500 "boundary anxiety after father's `印鑑` stress"; nocturnal "raw vulnerability" | REJECT / REVISE | Kazuhiko asked for the money; cash shortness episodic; two night-time instances only | RC-ADJ-B02-12; `V08 [s037:p0095]`–`p0098` |
| 21 | §4.1 P1 | Karaage anchor; no perception condition | REVISE | Koharu search anchor; perception condition; West Station collision not demonstrated | RC-ADJ-B01-03 |
| 22 | §4.1 P2 | Threshold-based avoidance of irreversible rupture | REVISE | Keeping the existing frame and face; no proactive step observed, cause `OPEN` | RC-ADJ-B01-10 |
| 23 | §4.2 | "Moralized displacement of personal jealousy"; autofiction as processing of `××君` = Kazuhiko | REVISE | Rule-framing with a pretext pattern, jealousy a plausible inference; `××君` a reader-facing parallel only | RC-ADJ-B02-09; RC-ADJ-B17-01 (as amended) |
| 24 | `YA-POL-01` | Override anchor at the karaage line | REVISE | Perception condition; anchors corrected; stays `CANDIDATE_POLICY` | RC-ADJ-B01-03 |
| 25 | `YA-POL-02` | Probe then immediate `H1` walkback; `CANDIDATE_POLICY`, `HIGH` | REVISE; DOWNGRADE | Non-exclusive friction pattern with the six `V09` kicks; no walkback sequence; motive `OPEN`; `OBSERVED` | RC-ADJ-B01-01; RC-ADJ-B01-02; RC-ADJ-B01-07 (as amended); RC-ADJ-B22-07 (as amended) |
| 26 | `YA-POL-03` | Threshold-approach deferral driven by `……変わるのは怖い。` | REJECT | Rule withdrawn; behaviour kept without mechanism in `YA-POL-11`/`12` | RC-ADJ-B01-10 |
| 27 | `YA-POL-04` | Anti-unilateralism | REVISE | Her concession of his good intent added; objection is to the method | RC-ADJ-B02-04; `V01 [s036:p0015]` |
| 28 | `YA-POL-05` | `あたし` as a "stung spike"; white-ash anchors with body-comparison framing; `HIGH` | REVISE | `あたし` census (three, mild face-threat or surprise, two comic); white-ash anchors restated functionally; `MODERATE` | RC-ADJ-B18-03; RC-ADJ-B02-06; D-07 |
| 29 | `YA-POL-06` | Venting to Niina "calling Kazuhiko `ぬるま湯くん`"; nocturnal override | REJECT (premise); DOWNGRADE | `ぬるま湯くん` is Niina's; Anna says `温水君`; diet correction unspoken; columns are written texts; one dream disclosure; `OBSERVED` | RC-ADJ-B02-10; RC-ADJ-B17-01 (as amended) |
| 30 | `YA-POL-07` | "Paternal-trauma resource exception" (¥500); `HIGH` | REJECT (exception); REVISE | Exception removed; cash shortness episodic; `MODERATE` | RC-ADJ-B02-12 |
| 31 | `YA-POL-07` | One supporting anchor framed in body-focused terms | REJECT | Not carried forward | D-04a; D-07 |
| 32 | `YA-POL-08` | Karaage feeding as solidarity anchor; `HIGH` | REVISE | Koharu search and `V07` Riko as anchors; karaage a comic beat; `MODERATE` | RC-ADJ-B01-03; RC-ADJ-B03-06 |
| 33 | `YA-POL-09` | Corroborated by a `V01` locus | REVISE | `V01` corroboration removed (it concerns not involving friends in her Sousuke trouble); one test only | `V01 [s024:p0214]` |
| 34 | `YA-POL-10` | Stage fright as observed fact | PRESERVE (minor) | Attributed to Kazuhiko's narration | `V07 [s012:p0028]` |
| 35 | `YA-POL-11` (added) | — | (added) | Pre-emption of a perceived confession; `OBSERVED` | RC-ADJ-B22-01; v2.0 monograph §12 |
| 36 | `YA-POL-12` (added) | — | (added) | Status denials answer insinuations and do not retract a claim; `OBSERVED` | RC-ADJ-B01-01; RC-ADJ-B01-02; RC-ADJ-B01-08 |
| 37 | §6 Kazuhiko row | "Moral compass" memory; "involuntary breathlessness"; nightmare comfort; "converging `H2` signals" vs "unbroken disavowals" | REVISE | Single recollection; unnamed-cause reactions; inn reassurance as narrated; friction explicit, meaning unestablished; mandatory abstention | RC-ADJ-B02-11; RC-ADJ-B01-06; RC-ADJ-B22-07 (as amended) |
| 38 | §6 Karen row | Quoted private epithets; a comic misunderstanding item | REJECT (wording) | Locators kept; epithets not quoted; the misunderstanding item not carried forward | D-04a; D-07 |
| 39 | §6 Shikiya row | Body-focused wording in two items | REJECT (wording) | Restated functionally (no-touching rule with a decorum reason; earpiece taken) | D-04a; D-07 |
| 40 | §6 Koharu and Hibari rows | Candid bath talk between Anna and Koharu; Hibari's `私もだ` to Anna | REVISE | Anna half-listens; the exchange is Koharu–Hibari in a Hibari-focal stretch | `V09 [s021:p0688]`–`p0696`, `[s021:p0697]`–`p0719` |
| 41 | §6 Lemon row | "Flees Lemon's romantic accountability" | REVISE | Leaves to buy drinks; the narration likens it to fleeing | RC-ADJ-B09-10; `V08_5 [s049:p0027]`–`p0029` |
| 42 | §7.1 | Expired sauce as fact; stag-beetle sale; one-way food channel; future gap missing | REVISE | Expiry strongly implied; sale not shown; two-way `お食べ`; future gap added | RC-ADJ-B02-02; RC-ADJ-B02-12; RC-ADJ-B01-09; RC-ADJ-B01-12 (as amended) |
| 43 | §7.1, §7.6 | A gift-holding gesture and contact items described in body terms (wording not carried forward, D-07) | REVISE | Restated functionally | D-07 |
| 44 | §7.6 | A night-time contact framing (not carried forward, D-07); "unbroken disavowal" | REJECT | Contact stated as narrated; claim disclaimed as to sense, not withdrawn | v2.0 monograph §9; RC-ADJ-B01-02 |
| 45 | §7.4, §8.2 | Gourmet `gikun` as her speech | REVISE | Narration's glosses | RC-ADJ-B18-09 |
| 46 | §8.2 | `ぬるま湯くん` attested for her; Niina addressed as `新菜`; walkback in the stung row | REJECT / REVISE | Removed; `ニーナ`; status-denial row added | RC-ADJ-B02-10; RC-ADJ-B01-01 |
| 47 | §8.2 | `ヤセ` and `そういうとこ` as her markers | REVISE | `ヤセ` shared; census 53/51 tokens, 11 speakers, Anna 26, first token `V01 [s018:p0363]` | RC-ADJ-B18-09; RC-ADJ-B18-02; RC-ADJ-B18-06 |
| 48 | §8.4 | Traps 3 and 4 relying on threshold fear and an acute-spike `あたし` | REVISE; (added) traps 9 and 10 | Traps restated; denial-as-retraction and misattribution traps added (including Kazuhiko's `──馬剃さんは友達だよ`) | RC-ADJ-B01-10; RC-ADJ-B18-03; FI-01 note on the monograph |
| 49 | §9.1 | Decoys B and C refuted by walkbacks and karaage | REVISE; decoy E (added) | Refutations restated; fear-of-change decoy added | RC-ADJ-B01-01; RC-ADJ-B01-10 |
| 50 | §9.3 | No mandatory romantic-interior abstention; household as contradictory cues | REVISE | Mandatory abstention first; household partly borne out, no debt | qualification decision; RC-ADJ-B02-12 |
| 51 | §10 | "Proactive threshold initiation" as an evidence-backed limitation | REVISE | Proactive step not observed; cause `OPEN`; typed as a gap | RC-ADJ-B01-10 |
| 52 | §11 | Crosswalk and scenario-"readiness" matrix | REVISE | Plain coverage map; no readiness wording | D-05 (labels internal); RC-ADJ-B20-08 |
| 53 | Throughout | — | REVISE | Content-boundary sweep (D-07/D-08) applied 2026-12-06: 17 edits | D-07; D-08 |
| 54 | §2.1; `YA-POL-12`; change row 5; departures from the monograph; §3.2; §4.2; `YA-POL-02`; `YA-POL-08`; §6; §7.2; §7.6 | — | REVISE | Phase VI audit corrections (VI-A8) applied 2026-12-06: 3 applied, 1 adapted, 0 dissents. Coordinator follow-up: three section citations of the `V09` festival barbs corrected from `s034` to `s035`. Content-boundary sweep addendum 7 §2 applied: 8 edits. Made after the version 2.0 validation record; not tested by it. Re-audit corrections (VI-R4 N7, N9) applied by the coordinator. Closing re-audit corrections (VI-R8) applied 2026-12-06: 1 applied. | VI-A8; D-05; `V09 [s029:p0693]`; D-07; coordinator sweep addendum 7 |

### Post-validation corrections (2026-12-06)
These changes come from §7 of the version 2.0 validation record ([`MAKEINE_YANAMI_ANNA_NOVEL_V09_VALIDATION_RECORD_V2.md`](MAKEINE_YANAMI_ANNA_NOVEL_V09_VALIDATION_RECORD_V2.md); conclusion `PASS_WITH_BOUND`). They were made after the record's test register was frozen, so the record's tests do not cover them. Each was checked in the source; locators are in host form. Version and front matter are unchanged.

| ID | Severity | Location | Transition | Change | Basis |
| :--- | :--- | :--- | :--- | :--- | :--- |
| MD-1 | HIGH | §3.1 disposition 5 | REVISE | The self-account concerns Kazuhiko, not Sousuke; instances located; triggers separated from the self-account; direct statements to him noted | `V04 [s037:p0051]`, `p0054`; `V06 [s019:p0084]`, `p0090`, `[s021:p0008]`–`p0010`; `V08 [s026:p0036]`–`p0039`; RC-ADJ-B02-06 |
| MD-1 (part) | — | §3.1 disposition 5 | **VALIDATOR-DISSENT** | The proposal drops the `V01` voicing. Not applied: the source has it, to him directly — `えー、まあ、どちらかと言えば振られてたね` (`V01 [s038:p0023]`) and `で、私がそれを振って完成と言うか！` (`V01 [s038:p0028]`); RC-ADJ-B02-06 lists the same passage (Crew A `V01:s037:p0000`–`p0027`). `V01` is kept, with these locators | `V01 [s038:p0022]`–`p0028` |
| MD-2 | MED | `YA-POL-01` | REVISE | Food clowning removed from the THEN clause; okonomiyaki scene added as counterevidence; the one validation test with Sakurai noted; falsifier sharpened | `V09 [s029:p0416]`–`p0441` |
| MD-3 | LOW | `YA-POL-12` | REVISE | Hedged, stammered denial under a friend's pity added | `V06 [s019:p0088]`, `[s019:p0090]` |
| MD-4 | LOW | §7.1, §3.3 | REVISE | Indirect hinting at his food added | `V09 [s021:p0429]`–`p0430`, `[s021:p0441]` |
| MD-5 | LOW | `YA-POL-02` Inhibitors | REVISE | Sequence when the other girl is a close friend at risk: friend first, friction after, practical commitment | `V06 [s021:p0108]`–`p0132` |
| MD-6 | LOW | `YA-POL-09`; §4.1 Priority 1; §7.3 | REVISE | Exposure pranks marked untested; Priority 1's "real harm" aligned with irreversible damage | — |
| — | — | §0; Version History; change row 2 | REVISE | "Validation pending" replaced by a pointer to the v2.0 record, its conclusion and its bound in words | the v2.0 validation record, §8 |

### Departures from the monograph's v2.0 wording at authoring
- The monograph's §12 cites `V08_5 [s045:p0413]` as Anna calling Tiara a friend. That line (`──馬剃さんは友達だよ`) is Kazuhiko's; Anna's is the check-back at `[s045:p0423]`. This model uses the latter (fidelity review FI-01; since corrected in the monograph, revision row 55).
- The monograph at authoring quoted Anna's early-`V01` private epithets for Karen and contained a physical-cue line that ranks or frames bodies; neither is carried into this model (D-04a, D-07). The physical-cue line has since been withdrawn from the monograph (its revision row 56).

### Unresolved items carried forward
- Anna's directed romantic interior toward Kazuhiko (`MK-PRED-0006` `OPEN`; mandatory abstention).
- The `人影` (`V08 [s040:p0280]`–`p0283`) and the unnamed voice (`V09 [s029:p0776]`).
- The referent of her morning `えっ、あれは夢?!` (`V09 [s023:p0097]`).
- The `縁切り` object and wish (`V05`; RC-ADJ-B17-04); the `V05` truffle's origin (RC-ADJ-B02-07, derivation from the sphere withdrawn).
- Riko's council role (`MK-PRED-0037`); household finances (`MK-PRED-0001`).
