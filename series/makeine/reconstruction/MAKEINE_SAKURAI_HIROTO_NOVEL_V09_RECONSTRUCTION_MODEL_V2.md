---
title: "Makeine — Character Reconstruction Model v2.0: Sakurai Hiroto (Novel Boundary V01–BW_V09)"
artifact_id: MAKEINE_SAKURAI_HIROTO_NOVEL_V09_RECONSTRUCTION_MODEL_V2
artifact_type: character_reconstruction_model
series: makeine
subject_id: MK-SUBJ-SAKURAI-HIROTO
state: "Sakurai Hiroto@BW_V09"
continuity: "NOVEL (Japanese original light novels; MK-NOVEL-RUN-01)"
source_stream: NOVEL
source_boundary: "MK-NOVEL-RUN-01 COMPLETE (V01-BW_V09; 16/16 units; 26/26 held packages accounted for); Official Anime Guide withheld"
temporal_boundary: "V04 through BW_V09 (from Sakurai's first appearance in his first school year at Tsuwabuki High to the start of the summer holidays of his second, plus verified retrospective disclosures reaching back to his childhood with Houkobaru Hibari and Mizushima Koharu; the text fixes no calendar year, RC-ADJ-B19-09)"
basis_commit: "211f92f70406dfd41d19ccea87b0859ce129a3f0"
frozen_reading_boundary_commit: "5da7b99d73862ca2bdaf82f9c06e22737b75cc45"
downstream_evidence_basis_commit: "211f92f70406dfd41d19ccea87b0859ce129a3f0"
version: "2.0"
model_version: "2.0"
status: canonical
supersedes: [series/makeine/reconstruction/MAKEINE_SAKURAI_HIROTO_NOVEL_V09_RECONSTRUCTION_MODEL.md]
superseded_by: []
do_not_use_as_current_authority: false
do_not_use_as_literary_evidence: true
authority_generation: MAKEINE-NOVEL-RECONCILIATION-01
run_id: MK-NOVEL-RUN-01
inspection_lanes: ["JAPANESE_PROSE_PRIMARY"]
excluded_evidence: "Anime episodes and audiovisual performances; withheld Official Anime Guide; manga adaptation; audio dramas; post-V09/BW_V09 releases; illustration observations (not re-inspected for v2.0 and not relied on); Crew B local package paths and prose (cited by CB-ID only, D-01); formulations rejected or not carried forward by MAKEINE-NOVEL-RECONCILIATION-01 (see revision record); characterisation of sexual or intimate matters involving minor characters, including anything beyond the narrated acts of the V09 hut night and any characterisation of what passes between Sakurai and Hibari after the scene break at V09 [s039:p0033] beyond what the text narrates (D-04/D-04a)"
canonical_home: series/makeine/reconstruction/MAKEINE_SAKURAI_HIROTO_NOVEL_V09_RECONSTRUCTION_MODEL_V2.md
created: 2026-12-06
last_updated: 2026-12-06
recommended_reasoning_class: DEEP_SYNTHESIS
---

# Makeine — Character Reconstruction Model v2.0: Sakurai Hiroto (`桜井 弘人`) at `Sakurai Hiroto@BW_V09`

> **Version 2.0 notice.** This model is the attributable successor to version 1.0 ([`MAKEINE_SAKURAI_HIROTO_NOVEL_V09_RECONSTRUCTION_MODEL.md`](MAKEINE_SAKURAI_HIROTO_NOVEL_V09_RECONSTRUCTION_MODEL.md)), revised under `MAKEINE-NOVEL-RECONCILIATION-01`. It is a derived, conditional reconstruction governed by [`MAKEINE_CHARACTER_RECONSTRUCTION_SPEC.md`](../framework/MAKEINE_CHARACTER_RECONSTRUCTION_SPEC.md) and [`GENERIC_CHARACTER_RECONSTRUCTION_METHOD.md`](../../../governance/analytical-methods/GENERIC_CHARACTER_RECONSTRUCTION_METHOD.md). It follows the literary portrait in the version 2.0 monograph [`MAKEINE_SAKURAI_HIROTO_NOVEL_V09_CHARACTER_MONOGRAPH.md`](../characters/sakurai-hiroto/MAKEINE_SAKURAI_HIROTO_NOVEL_V09_CHARACTER_MONOGRAPH.md). Where this model and the monograph or the Japanese text disagree, the monograph and the text govern, and the disagreement is recorded in §13. The model is not literary evidence. Generated dialogue, counterfactual scenes and model predictions never travel back into readings, ledgers or monographs as evidence about the character. No rule is `PROMOTED_POLICY`, because no earlier validation tested any rule out of sample (RC-ADJ-B20-08).

---

## 0. Status of version 2.0: validation, coverage, limits and abstention

**Validation.** **Validation record for version 2.0:** [`MAKEINE_SAKURAI_HIROTO_NOVEL_V09_VALIDATION_RECORD_V2.md`](MAKEINE_SAKURAI_HIROTO_NOVEL_V09_VALIDATION_RECORD_V2.md), written by a fresh validator who did not build this model. Its conclusion is `PASS_WITH_BOUND`. The bound, in words: on retrospective evidence only, the model is fit for explaining Sakurai's attested decisions and for reconstructing his conditional conduct and written Japanese register at `D0`–`D1`, in school, class, council and friendship settings with Nukumizu, Hibari, Ayano and Tiara, and in the `S3` Hibari–Koharu collision as narrated. Use at `D2`–`D3` is not established, so the `D2` scopes given in §5 and §9.2 are untested. The single- or few-instance rules (SH-R03, SH-R04, SH-R07, SH-R09, SH-R10, SH-R11) remain so. Without specific information, SH-R03 yields bounded alternatives only. `S4` conduct is supported only by the scenes this model cites. Under pressure from a close party his manner may be more visibly affected than the register entries state, though his decisions held. The veranda-night abstention applies as narrowed in §9.3. D-04, D-04a, D-07 and D-08 apply throughout. The version 1.0 validation record is preserved as the record of version 1.0; it contained no out-of-sample test (RC-ADJ-B20-08), and none of its outcomes transfers to this version. The corrections made after this validation are listed in §13 ("Post-validation corrections (2026-12-06)"); the record's frozen tests do not cover them.

**What the model covers.** Sakurai's conduct, decisions and written Japanese speech at the `BW_V09` boundary, with earlier states indexed in §3.2. The evidence is uneven. His material is concentrated in third-person passages that centre on him: the `V05` intermission vignette, which shows him from outside without rendering his thought; the Sakurai-focal sections of `V08` (`s020`, the post-afterword `s042`); and many sections of `V09`, which also disclose his childhood in retrospect. It is thin in `V04`–`V07`, where he is a background council member seen almost entirely through Nukumizu Kazuhiko's narration and no passage renders his thought. The model has eleven rules: five `CANDIDATE_POLICY` and six `OBSERVED`.

**Main limits.**
- Several version 1.0 claims are not supported by the text and have been removed or rewritten. The most consequential: version 1.0 read `V09 [s021:p0664]` as Sakurai dreading or avoiding *initiating* a breakup. The construction is passive: he tells Nukumizu he was afraid Koharu would raise a breakup (「──怖かったんだ。別れ話でも切りだされるんじゃないかって」), and Nukumizu concludes that he did not want to break up (`[s021:p0670]`). Every rule and section that depended on the misreading is corrected (§13). Also removed or rewritten: 今度は僕の番 as an anchor for protective deterrence (it refers to deceiving Koharu to get a talk with her, RC-ADJ-B04-02); a vow to "remain in Toyohashi" (his plan is university, then a return, RC-ADJ-B04-03); exile "out of Toyohashi" (RC-ADJ-B04-05); his detecting a listening device (RC-ADJ-B15-01); nightly calls to Hibari (the calls go to Nukumizu); and the rest listed in §13.
- The `V09` reckoning, the plan he tells Hibari and the veranda scene are each attested once. The rules built on them are state-indexed and have few independent instances.
- His inner states before `V08` are not rendered anywhere. Early-state rules rest on outward conduct only.
- Nothing tests him after the `V09` epilogue: Hibari's departure, his university, any later contact with Koharu, or his relations with his parents after the childhood crisis.
- The model reconstructs written register only; performed voice is outside the medium.

**When to abstain** (details in §9.3): anything about the `V09` hut night beyond the narrated acts and the characters' stated beliefs; anything between Sakurai and Hibari after the scene break at `V09 [s039:p0033]` beyond what the text narrates; whether the childhood transfer was carried out; the order of the childhood events and the content of Koharu's cut-off remark; the identity of his informant; the strap's provenance; his university; his inner states in `V04`–`V07`; and any sexual or intimate characterisation of Sakurai or other minors (D-04/D-04a).

---

## 1. Subject, Continuity, Temporal & Evidence-Basis Contract

### 1.1 Subject & Boundary Binding

| Contract Field | Bound Specification |
| :--- | :--- |
| **Canonical Subject** | Sakurai Hiroto (`桜井 弘人`). Curated Subject ID `MK-SUBJ-SAKURAI-HIROTO`. |
| **Modeled State** | `Sakurai Hiroto@BW_V09`: second-year student in class 2-C at Tsuwabuki High (homeroom teacher Amanatsu Konami, `V07 [s013:p0033]`; classmates `V07 [s013:p0014]`); vice-president of the student council under president Basori Tiara (副会長の桜井君, `V08_5 [s024:p0005]`; roster line `BW_ARTWORKS [s002:p0006]`), formerly its treasurer (`V04 [s014:p0084]`). Younger cousin of Houkobaru Hibari (`従姉弟`, `V04 [s016:p0255]`). Koharu has ended their relationship (`V09 [s035:p0382]`); he has told Hibari his plan for the future (`V09 [s037:p0226]`–`[s037:p0247]`); she has declared her feelings (`[s037:p0250]`–`[s037:p0254]`) and he has answered with an unquoted line (`V09 [s039:p0032]`). His focal narration counts his life as 自分が生きてきた１６年 (`V09 [s035:p0268]`). Nukumizu reports that he and Hibari attended the same middle school (同じ中学だったらしい, `V06 [s033:p0049]`); the school's name is attested for Hibari, not stated for him. |
| **Continuity & Witness Scope** | `NOVEL`: the Japanese light-novel ebook witnesses admitted by `MK-NOVEL-RUN-01` (`V01`–`V09`, `V08_5`, `SSS`, `BW_V07`, `BW_V08`, `BW_V08_5`, `BW_ARTWORKS`, `BW_V09`). He has prose presence in `V04`, `V05`, `V06`, `V07`, `V08`, `V08_5` and `V09`. Elsewhere he is named only: in `SSS` (Tiara names a room as 温水さんと桜井君の部屋; he is not present in the scene, `SSS [s085:p0042]`); in a narration roster line (`BW_ARTWORKS [s002:p0006]`); and in one narration line of `BW_V09`, where he arrives late and stops a commotion among three council members (`BW_V09 [s002:p0212]`). A corpus search (rc_find for 桜井, 弘人, ヒロくん) finds no occurrence in `V01`–`V03`, `BW_V07`, `BW_V08` or `BW_V08_5`. |
| **Story-Time & Disclosure Split** | Present-time story runs from his first school year (`V04`–`V06`) to the start of the summer holidays of his second (`V07`–`V09`; 高２の夏, `V09 [s035:p0122]`). `V09` discloses earlier events in retrospect (`REVEALED_NOT_NEW`): the hut he and Hibari shared, the rainy night there when he was in primary school (`V09 [s035:p0139]`), the crisis between the families, Koharu's intervention, and his request to Koharu in junior high (`V09 [s042]`). The text fixes no calendar year (RC-ADJ-B19-09); this model uses school years and seasons only. |
| **Immutable Evidence Basis** | Authored against branch head `211f92f70406dfd41d19ccea87b0859ce129a3f0`. The frozen readings at `5da7b99d73862ca2bdaf82f9c06e22737b75cc45` are unchanged. The literary authority is the version 2.0 monograph together with the reconciliation's frozen adjudications (cited as `RC-ADJ-…`; reconciliation record at `audits/MAKEINE_PR777_RECONCILIATION/`). Version 1.0's commit pins remain on the predecessor. |
| **Inspection Lanes Used** | `JAPANESE_PROSE_PRIMARY`. Every new or changed load-bearing anchor was checked in context in the reconciliation's deterministic reading copies, and locators were converted with the reconciliation tools, not by arithmetic. Version 1.0 also listed `IN_VOLUME_STILL_IMAGE_PARATEXT`. Version 2.0 did not re-inspect images and relies on no illustration observation. |
| **Excluded Evidence** | Anime episodes and performed voice or acting; the withheld Official Anime Guide; the manga adaptation; audio dramas; fan translations; post-`V09`/`BW_V09` releases; illustration observations; Crew B package paths and prose (Crew B is cited by record ID only, D-01); formulations rejected or not carried forward by the reconciliation (§13); and any sexual or intimate characterisation of minor characters (D-04/D-04a). |
| **Declared Uses** | (1) Explaining source-attested decisions (`D0`). (2) Predicting conditional responses within the same story world (`D1`–`D2`). (3) Generating bounded **written Japanese dialogue**, evaluated separately for decision fidelity and surface/register fidelity. (4) Bounded counterfactual modelling (`D3`) only under an explicit scenario contract (§9.2). |
| **Polarity Discipline** | **`H1`** = platonic, friendship, collegial or family reading; **`H2`** = romantic or possessive reading. `Sakurai ↔ Nukumizu`, `Sakurai ↔ Tiara` and `Sakurai ↔ Ayano` are `H1` on all evidence. His relationship with Koharu is stated in the text (彼女, `V08_5 [s033:p0055]`). Hibari's declaration to him is quoted speech (`OBSERVATION`); his reply is unbracketed, dash-led narration whose utterance and hearing are strongly implied, not quoted (RC-ADJ-B05-01). |

### 1.2 Evidence Routes & Interiority Access

The model labels each observation by route: `DS` direct speech; `DB` directly presented behaviour; `NI` narrated interiority (focalised narration, free indirect thought); `RB` behaviour reported by another character; `OS` observer or institutional statement; `INF` inference across observations. Performance evidence (`PF`) is excluded. It keeps the thought–speech gap: a thought shown in `NI` is evidence of that thought, not of anything he says. Spoken lines remain `DS` even when they disclose feeling: his 「──怖かったんだ。別れ話でも切りだされるんじゃないかって」 (`V09 [s021:p0664]`) is speech to Nukumizu, not narrated interiority.

1. **`V04`–`V07`: outside views only.** No passage before `V08` renders his thought. Most scenes come through Nukumizu's first-person narration (`V04`, `V06`, `V07`). The `V05` intermission (`V05 [s001:p1305]`–`[s001:p1448]`) is third-person ensemble narration that refers to him as 桜井君 and reports his speech and actions (a sigh, `[s001:p1425]`; pressing his stomach, `[s001:p1443]`) without rendering any thought.
2. **Sakurai-focal third-person passages (`NI`; RC-ADJ-B21-05).**
   - `V08 [s020:p0018]`–`[s020:p0054]`: the clean-up after Hibari's retirement, his resolve not to stay on the council, the phone call he puts off, and the file.
   - `V08 s042` (post-afterword): class 2-C with Ayano Mitsuki after the cheering contest.
   - `V08_5 s042` (weakly): Hibari-focal, with his conduct and his apology seen from her side.
   - `V09 s018`, `s020`: the uniform scene, with silence and embarrassment and no feeling named.
   - `V09 [s021:p0535]`–`[s021:p0580]`: a flashback to his first months of high school with Koharu (shading into Koharu's view at the end).
   - `V09 [s021:p0784]`–`[s021:p0842]`: the staged arrangement on the trip and his thoughts on the bus.
   - `V09 s024`: the hut, shared with Hibari.
   - `V09 s035`: the rainy night at the hut (`[s035:p0135]`–`[s035:p0208]`); the fireworks with Koharu (`[s035:p0258]`–`[s035:p0302]`); the childhood crisis (`[s035:p0331]`–`[s035:p0369]`, partly Koharu-focal).
   - Slivers of `V09 s037` and `s039` (the veranda, after Hibari's view), and the post-afterword `V09 s042` (junior high).
3. **Nukumizu-narrated present-time scenes in `V09`.** The bath conversation (`V09 [s021:p0655]`–`[s021:p0676]`), the Ayame High visit (`V09 [s029:p0150]`–`[s029:p0260]`), the okonomiyaki shop (`V09 [s029:p0340]`–`[s029:p0412]`), and the talk after the breakup (`V09 [s037:p0018]`–`[s037:p0066]`). Nukumizu records words and gestures well and often concludes less than they show (RC-ADJ-B15-01).
4. **Channel rules for the key `V09` lines.** In `V09 s042` the request to Koharu is speech (`[s042:p0039]`); 始まりがウソだって、本当になればそれでいい。 is unspoken thought (`[s042:p0048]`); 「……これでいいんだよね、ひば姉」 is a spoken soliloquy that reached no one (`[s042:p0049]`–`[s042:p0050]`). On the veranda, `──ずっと好きだった、ひばり。` (`V09 [s039:p0032]`) is unquoted, dash-led narration; the preceding lines strongly imply that he said it and she heard it (`[s039:p0030]`–`[s039:p0031]`) (RC-ADJ-B05-01).

---

## 2. Evidence Retrieval Map

*(Routes to canonical files, primary `[sNNN:pPPPP]` locators and frozen ledger IDs. Ledger statuses are given as recorded unless a reconciliation adjudication changes them.)*

| Modeling Layer | Primary Canonical Sources | Key Ledger & Prediction Anchors |
| :--- | :--- | :--- |
| **Literary authority** | [`MAKEINE_SAKURAI_HIROTO_NOVEL_V09_CHARACTER_MONOGRAPH.md`](../characters/sakurai-hiroto/MAKEINE_SAKURAI_HIROTO_NOVEL_V09_CHARACTER_MONOGRAPH.md) version 2.0 (§§1–14 and its reconciliation revision record); [`MAKEINE_CHARACTER_STATE_LEDGER.md`](../ledgers/MAKEINE_CHARACTER_STATE_LEDGER.md) (`MK-SUBJ-SAKURAI-HIROTO`) | Qualification `QUALIFIED_MONOGRAPH`, full scope `V04`–`BW_V09` with depth in `V08`–`V09` (D-05); ledger state `COMPLETE_AT_BOUNDARY` since the monograph's acceptance on 2026-12-06, held at `REASSESS_AFTER_REVISION` under D-05 until then |
| **Reconciliation basis** | Reconciliation record `audits/MAKEINE_PR777_RECONCILIATION/` (adjudication freeze, downstream impact, qualification decisions) | Downstream impact on version 1.0: RC-ADJ-B01-04, B04-01, B04-02, B04-03, B04-05, B05-01, B05-02, B05-03, B15-01, B15-06, B17-03, B18-08, B21-05, B22-03 (with its post-freeze correction). Also applied: RC-ADJ-B04-04, B04-07, B04-08, B05-04, B10-06, B12-02, B13-02, B14-05, B15-08, B17-05, B18-04, B18-06 (with its post-freeze correction), B19-09, B20-08, B22-06 |
| **Childhood and junior high (`REVEALED_NOT_NEW`)** | [`MAKEINE_V09_DEEP_READING.md`](../readings/novel/MAKEINE_V09_DEEP_READING.md) (`s018`, `s020`, `s024`, `s030`, `s035`, `s037`, `s042`) | `MK-EV-000280`–`000283`, `000285`, `000287` / `MK-CL-000155`, `000158`, `000162` |
| **Council work, ordinary life, peers** | [`MAKEINE_V04_DEEP_READING.md`](../readings/novel/MAKEINE_V04_DEEP_READING.md) (`s014`, `s016`, `s027`); [`MAKEINE_V05_DEEP_READING.md`](../readings/novel/MAKEINE_V05_DEEP_READING.md) (`s001`); [`MAKEINE_V06_DEEP_READING.md`](../readings/novel/MAKEINE_V06_DEEP_READING.md) (`s024`, `s029`, `s033`); [`MAKEINE_V07_DEEP_READING.md`](../readings/novel/MAKEINE_V07_DEEP_READING.md) (`s013`, `s025`); [`MAKEINE_V08_5_DEEP_READING.md`](../readings/novel/MAKEINE_V08_5_DEEP_READING.md) (`s024`, `s033`, `s042`) | `MK-EV-000091`, `000094`, `000097`, `000104`, `000125`, `000164`, `000168`–`000170`, `000197`, `000201`–`000203`, `000209`, `000211`, `000262`, `000265` / `MK-CL-000055`, `000063`, `000070`, `000085`, `000104`, `000109` |
| **Election, vice-presidency, restraint** | [`MAKEINE_V08_DEEP_READING.md`](../readings/novel/MAKEINE_V08_DEEP_READING.md) (`s013`, `s020`, `s023`, `s025`, `s029`, `s031`, `s033`, `s035`–`s037`, `s042`); [`MAKEINE_BW_ARTWORKS_DEEP_READING.md`](../readings/novel/MAKEINE_BW_ARTWORKS_DEEP_READING.md) (`s002`); [`MAKEINE_BW_V09_DEEP_READING.md`](../readings/novel/MAKEINE_BW_V09_DEEP_READING.md) (`s002`) | `MK-EV-000232`, `000234`–`000235`, `000239`–`000242`, `000245`, `000276`, `000291`, `000293` / `MK-CL-000119`–`000120`, `000128`, `000132`, `000154`, `000166` / `MK-PRED-0037`, `0040` (`OPEN`; RC-ADJ-B12-02) |
| **Directed relationships, Ayame visit, breakup and veranda** | [`MAKEINE_RELATIONSHIP_LEDGER.md`](../ledgers/MAKEINE_RELATIONSHIP_LEDGER.md); [`MAKEINE_V09_DEEP_READING.md`](../readings/novel/MAKEINE_V09_DEEP_READING.md) (`s017`, `s021`, `s029`, `s031`, `s035`, `s037`, `s039`, `s040`) | `MK-REL-050`, `064`, `074`, `096`, `107`–`110`, `122`, `130`–`132`, `137`, `140`, `142` / `MK-CL-000158`, `000161`–`000163` |
| **Written voice and witness hygiene** | [`MAKEINE_NARRATIVE_AND_LANGUAGE_LEDGER.md`](../ledgers/MAKEINE_NARRATIVE_AND_LANGUAGE_LEDGER.md); [`MAKEINE_CLAIM_AND_DISCLOSURE_LEDGER.md`](../ledgers/MAKEINE_CLAIM_AND_DISCLOSURE_LEDGER.md); [`MAKEINE_EVIDENCE_LOCATOR_INDEX.md`](../ledgers/MAKEINE_EVIDENCE_LOCATOR_INDEX.md) | `MK-NL-0050`, `0066`, `0105`, `0112`, `0115`, `0139`, `0141`, `0142`, `0145`, `0146`, `0149`; address forms per RC-ADJ-B05-01; dialect per RC-ADJ-B18-04; まだも per RC-ADJ-B18-08 |

---

## 3. Stable Dispositions, Developmental State & Situational Deltas

### 3.1 Stable Dispositions (Recurrent Across Contexts & States)

| Disposition | Recurrence Evidence | Strongest Counterexample / Generalization Limit |
| :--- | :--- | :--- |
| **1. Practical caretaking and quiet clean-up** | Offers to clean up after Hibari's tea mishap (「掃除は後で僕がするから」, `V04 [s014:p0094]`); redirects her (「音楽室は逆方向だよ。さあ、急いで」, `V04 [s027:p0125]`); serves tea and clears a broken pot, pressing his stomach (`V05 [s001:p1371]`, `[s001:p1441]`–`[s001:p1445]`); calms Tiara's panic over arrangements at the camp (`V06 [s033:p0021]`–`[s033:p0032]`); cooks for Hibari (`V07 [s025:p0012]`, Nukumizu's report; `V08 [s013:p0166]`–`[s013:p0171]`); stops a council-room commotion (`BW_V09 [s002:p0212]`). | Nearly all of it is seen from outside, and most of it concerns Hibari. He calls the tie 「従姉弟だし腐れ縁だからね」 (`V06 [s033:p0070]`), so family obligation is a rival to a general disposition. |
| **2. A divided commitment** | Sincere attachment to Koharu (「こう見えても僕、小春のこと本当に好きなんだよ」, `V09 [s021:p0673]`; `[s035:p0291]`–`[s035:p0299]`; `[s037:p0035]`) alongside an unspoken attachment to Hibari (the junior-high soliloquy, `V09 [s042:p0049]`; the veranda line, `[s039:p0032]`). | His motive for the junior-high request is not settled by the text: gratitude for Koharu's rescue, a shield for the tie with Hibari, growing attachment, or a mix (monograph §13.2 item 9). |
| **3. Restraint in speech** | Keeps an opinion to himself (桜井弘人は大人なのだ, `V08 [s042:p0014]`); gives a safe general answer (`[s042:p0021]`–`[s042:p0023]`); starts to speak and holds back (`[s042:p0049]`); checks a sarcastic remark (ときに言葉は人を傷つける, `V09 [s021:p0813]`). | The content of the thoughts he withholds is mostly unstated (RC-ADJ-B15-01). He does speak when he holds information and a stake (`V09 [s029:p0197]`–`[s029:p0214]`). |
| **4. Persistence and tactical sharpness once committed** | 「──自分でも、こんなにあきらめが悪いなんて思わなかったよ」 (`V08 [s023:p0066]`); 「ごめんね、今回は勝ちにいかせてもらうよ」 (`V08 [s031:p0249]`); a campaign speech that presents his opponent's record and states his own role plainly (`V08 [s033:p0024]`–`[s033:p0037]`); the Ayame High exchange (`V09 [s029:p0197]`–`[s029:p0214]`). | Few instances; outside the election and one outsider scene it is untested. |
| **5. Council work tied to people, not standing** | 彼女のいない生徒会には興味はない── (thought, `V08 [s020:p0021]`); accepts the vice-presidency under the winner (`V08 [s036:p0039]`–`[s036:p0041]`; `V08_5 [s024:p0005]`); recommended Tiara for the council (`V08 [s033:p0161]`–`[s033:p0165]`). | Why he decided to run is unstated beyond his own words of surprise at his persistence and self-opacity (`V08 [s023:p0064]`–`[s023:p0066]`). |
| **6. Ambivalent attachment to Toyohashi** | 「僕はこの町も、ここを取り巻くなにもかもが嫌いだ」 / 「──だけど同じくらい、ここが好きなんだ」 (`V09 [s037:p0230]`, `[s037:p0233]`); plan to return after university and watch over the place (`[s037:p0236]`, `[s037:p0240]`). | One speech, to one listener. |
| **7. An ordinary self behind a composed presentation** | To Hibari: 「僕は、つまんないやつだ。それっぽく装っているだけだよ」 (`V09 [s021:p0363]`); the narration calls the smile he gives her 磨きあげてきた笑顔 (`V09 [s037:p0246]`); Yanami tells Nukumizu he sometimes has a 透明な目 (`V09 [s021:p0523]`). | Self-description and others' impressions, not a demonstrated pattern of concealment. |

### 3.2 Time-Indexed Developmental States (`valid_from` / `valid_until` & Change-Cause Tags)

| State Window | Story-Time Interval | `valid_from` → `valid_until` | Change-Cause Tags | Verified State Architecture |
| :--- | :--- | :--- | :--- | :--- |
| **`S0` — Childhood and the junior-high choice** | Childhood to junior high (disclosed in `V09`) | Before `V04` → `V04 [s014:p0065]` | **`REVEALED_NOT_NEW`** | The uniform scene: asked for his opinion, he nods after a silence and later cannot look away, with no feeling named (`V09 [s018:p0075]`–`[s018:p0076]`; `[s020:p0010]`). The hut as their place (`V09 [s024:p0005]`–`[s024:p0036]`; 半年にも満たない間, `[s037:p0225]`). The rainy night at the hut, recorded only as narrated (§7.6), ending in a scene break (`V09 [s035:p0209]`). His father's anger and the order of a transfer and a room at the grandfather's station-front flat (`V09 [s035:p0342]`–`[s035:p0360]`; `[s037:p0094]`, `[s037:p0096]`); child Koharu's resolve to stop it (`[s035:p0369]`) and her intervention before the adults (`[s037:p0118]`). Koharu's cut-off remark to his father (`V09 [s030:p0019]`–`[s030:p0026]`): its content is not narrated and its place in the sequence is unestablished (RC-ADJ-B04-01). Whether the transfer was carried out is never stated (RC-ADJ-B04-05). In junior high he asks Koharu to stay his girlfriend (`V09 [s042:p0039]`), with the unspoken thought 始まりがウソだって、本当になればそれでいい。 (`[s042:p0048]`) and a soliloquy that reaches no one (`[s042:p0049]`–`[s042:p0050]`). |
| **`S1` — First-year treasurer** | First school year at Tsuwabuki (`V04`–`V06`) | `V04 [s014:p0065]` → `V07 [s013:p0013]` | `ROLE` · `CONTEXT` | Treasurer who skips meetings (「人前が苦手で会議には出ないから」, `V04 [s014:p0084]`); fetches Shikiya from the Literature Club and offers to speak to Tiara (`V04 [s016:p0219]`–`[s016:p0284]`); tea and clean-up (`V05 [s001:p1371]`–`[s001:p1445]`); stopwatch duty and the camp (`V06 [s024:p0397]`–`[s024:p0406]`; `V06 [s033:p0021]`–`[s033:p0079]`). Outside views only. |
| **`S2` — Second year: 2-C, candidacy, vice-president** | Spring to early summer of the second year (`V07`–`V08`) | `V07 [s013:p0013]` → `V08_5 [s033:p0013]` | `ROLE` · `CONTEXT` · `RELATIONSHIP` | Class 2-C (`V07 [s013:p0013]`–`[s013:p0014]`, `[s013:p0033]`); nightly calls to Nukumizu about Hibari (`V07 [s025:p0763]`–`[s025:p0766]`); cooking for Hibari (`V08 [s013:p0166]`–`[s013:p0171]`); first focal access: the resolve not to stay on the council, the call he puts off, the file (`V08 [s020:p0018]`–`[s020:p0054]`); candidacy, speech and defeat (`V08 [s031:p0249]`; `[s033:p0015]`–`[s033:p0037]`; `[s035:p0009]`); vice-presidency reported (`V08 [s036:p0039]`–`[s036:p0041]`); restraint with Ayano (`V08 [s042:p0002]`–`[s042:p0053]`). |
| **`S3` — Koharu disclosed; the collision before the breakup** | Early summer to the fireworks (`V08_5`–`V09` before the breakup) | `V08_5 [s033:p0013]` → `V09 [s035:p0381]` | `ROLE` · `KNOWLEDGE` · `RELATIONSHIP` · `CONTEXT` | Koharu named to classmates (`V08_5 [s033:p0051]`–`[s033:p0078]`); apology to Hibari when Koharu is coming (`V08_5 [s042:p0016]`–`[s042:p0023]`); Hibari's criticism on the bench (`V09 [s021:p0352]`–`[s021:p0368]`); the bath disclosure that he feared Koharu would raise a breakup (`V09 [s021:p0661]`–`[s021:p0675]`); the staged arrangement and the bus (`[s021:p0784]`–`[s021:p0843]`); the Ayame visit and 今度は僕の番 (`V09 [s029:p0178]`–`[s029:p0259]`); at the okonomiyaki shop he asks Koharu for time and, asked to stop seeing Hibari, asks to keep watching over her (`V09 [s029:p0379]`, `[s029:p0401]`–`[s029:p0406]`); at the fireworks he asks for another chance (`V09 [s035:p0291]`–`[s035:p0299]`). |
| **`S4` — `Sakurai Hiroto@BW_V09` (target state)** | From the fireworks to the end of the `V09` epilogue | `V09 [s035:p0382]` → `BW_V09` boundary | `RELATIONSHIP` · `KNOWLEDGE` · `UNRESOLVED` | Koharu ends the relationship and he only nods (`V09 [s035:p0382]`–`[s035:p0388]`); with Nukumizu he declines to follow her and states his feeling and his uncertainty (`V09 [s037:p0026]`–`[s037:p0038]`); Nukumizu's push (`[s037:p0050]`–`[s037:p0056]`); he tells Hibari the breakup was a joint decision and tells her his plan, first to anyone (`[s037:p0203]`–`[s037:p0247]`); her declaration (`[s037:p0250]`–`[s037:p0254]`); the veranda and the scene break (`V09 [s039:p0012]`–`[s039:p0033]`). Abstain on what passes between them after the break. The `BW_V09` bonus story shows him at council (`BW_V09 [s002:p0212]`); its placement relative to the `V09` climax is not fixed here. |

### 3.3 Situational Deltas (Temporary Modifiers)

- **Caretaker strain:** repeated mishaps do not raise his voice; the strain shows physically (pressing his stomach, `V05 [s001:p1443]`; a long sigh, `[s001:p1425]`) while his speech stays mild.
- **Smile-off under the collision (`S2`–`S3` only):** when Koharu and Hibari meet in one situation, his smile drops and his tone flattens (`V08 [s020:p0044]`–`[s020:p0048]`; 抑揚のない口調, `[s020:p0048]`), or he apologises to Hibari (「ひば姉──ごめん」, `V08_5 [s042:p0023]`). Closed by the breakup.
- **Veiled pressure in polite form (only when he holds specific information; `SH-R03`):** facing an outsider's familiarity with Koharu, gentle talk becomes pointed and specific while staying polite and quiet (`V09 [s029:p0197]`–`[s029:p0214]`), then turns sympathetic (`[s029:p0235]`–`[s029:p0237]`).
- **Formal stage vs. peer ease:** formal register with 私 on the podium (`V08 [s033:p0015]`–`[s033:p0021]`); relaxed plain speech and dry humour with Nukumizu (`V06 [s033:p0073]`–`[s033:p0079]`; `V09 [s037:p0060]`).
- **Plain speech after a clear decision:** once Koharu decides (`V09 [s035:p0382]`) and Nukumizu urges him on (`[s037:p0056]`), he speaks plainly to Nukumizu and to Hibari (`[s037:p0026]`–`[s037:p0038]`; `[s037:p0203]`–`[s037:p0247]`).

---

## 4. Values, Appraisal & Priority Hierarchy

### 4.1 Priority Stack & Override Architecture (`Sakurai Hiroto@BW_V09`)

1. **Hibari's welfare and her plan.** He worries aloud about her conduct and workload (`V07 [s025:p0763]`–`[s025:p0766]`), reports her plans protectively (`V09 [s017:p0246]`–`[s017:p0254]`), and at the boundary asks her to leave everything to him and pursue her goal (`V09 [s037:p0244]`–`[s037:p0247]`). Before the breakup this priority competed with Koharu: asked to stop seeing Hibari, he asked to keep watching over her (`V09 [s029:p0406]`).
2. **Keeping faith with Koharu while the relationship lasts.** He tells Nukumizu he truly loves her (`V09 [s021:p0673]`) and asks Koharu for another chance (`V09 [s035:p0299]`). His fear of losing her, not of hurting her by leaving, drives his avoidance: he dodged serious talk because he was afraid she would raise a breakup (`V09 [s021:p0661]`–`[s021:p0664]`).
3. **Not hurting people with words.** He checks a sarcastic remark (`V09 [s021:p0811]`–`[s021:p0814]`), offers a safe general answer where a frank one could cause trouble (`V08 [s042:p0021]`–`[s042:p0023]`), and declines to pry (`[s042:p0052]`).
4. **Council work tied to people.** He recommended Tiara for what he saw her do (`V08 [s037:p0283]`–`[s037:p0287]`), ran a pointed but honest campaign (`V08 [s033:p0024]`–`[s033:p0037]`), and serves under her (`V08_5 [s024:p0005]`).
5. **Personal standing and attention (lowest).** He explains away attention from girls (`V08 [s013:p0193]`, `[s013:p0225]`) and concedes defeat readily (`V08_5 [s033:p0013]`).

**Override.** A clear decision by the other party ends deferral: after Koharu's 「別れよう！」 (`V09 [s035:p0382]`) he speaks plainly (§3.3). Version 1.0 placed a "fear of inflicting pain" at item 3; the text gives fear of Koharu raising a breakup (§13).

### 4.2 Appraisal Patterns & Information Constraints at `Sakurai Hiroto@BW_V09`

- **What he reads accurately (`OBSERVATION`):** a staged arrangement around him (everyone moving at exact five-minute intervals, `V09 [s021:p0802]`–`[s021:p0804]`); Koharu's leaving home as a message to him (「僕に対するメッセージだと思わないほど鈍感じゃない」, `V09 [s029:p0361]`); a junior's integrity (`V08 [s037:p0283]`–`[s037:p0287]`); a conversational topic that could cause trouble, sometimes without knowing why (`V08 [s042:p0021]`, `[s042:p0032]`, `[s042:p0036]`).
- **Self-opacity (`DS`):** 「どうだろうね。気持ちって、本人が一番分からないとこがあるから」 (`V08 [s023:p0064]`); on whether his feeling matches Koharu's, 「僕には分からない」 (`V09 [s037:p0038]`); on Yanami's reason for backing him, 「僕にもよく分からないんだ」 (`V08_5 [s033:p0023]`).
- **Blind spots and limits:** Hibari tells him to let Koharu know him; he answers 「……知ってどうするんだよ」 and calls himself 「つまんないやつ」 (`V09 [s021:p0352]`–`[s021:p0363]`), and misses Koharu waving (`[s021:p0367]`). His reading of the staged arrangement does not reach its second layer: the bus passes the stop where he expects Nukumizu (`V09 [s021:p0843]`). Before the bath, others took him to want a breakup (「やっぱそう思われてたんだ」, `V09 [s021:p0671]`).
- **What he is not shown to know:** Hibari's parlour self-reproach is her thought (`V09 [s037:p0103]`–`[s037:p0105]`); Koharu's cut-off remark to his father is narrated from her side, and the text does not show him learning of it (`V09 [s030:p0019]`–`[s030:p0026]`); his junior-high thought and soliloquy reached no one (`V09 [s042:p0048]`–`[s042:p0050]`). Nukumizu's surmise that he means to study in the prefecture (`V09 [s029:p0007]`) is Nukumizu's; Sakurai tells his plan to Hibari first (`V09 [s037:p0228]`; RC-ADJ-B04-03). Nukumizu's casting of his own role as 介錯 is Nukumizu's narration (`V09 [s031:p0070]`; RC-ADJ-B04-04). When Yanami breaks off a sentence about Sakurai, the completion is Nukumizu's narration, not her speech (`V09 [s029:p0493]`–`[s029:p0495]`; RC-ADJ-B01-04). After the veranda, Nukumizu assumes Sakurai wants to be left alone (`V09 [s039:p0036]`); the reader has seen him go to Hibari.

---

## 5. Conditional Decision Policies (`11` Rules)

*(Every rule follows `trigger + perceived stakes + current state → likely response family`, with conditions, inhibitors and overrides. Each keeps support, counterevidence, an alternative explanation and a falsifier. No rule is `PROMOTED_POLICY` (RC-ADJ-B20-08).)*

### `SH-R01` — Quiet Clean-Up and De-Escalation in Colleagues' Mishaps
- **Status:** `CANDIDATE_POLICY` | **Confidence:** `MODERATE` | **Distance Scope:** `D0`–`D2`
- **Rule:** **Trigger** a mishap, misdirection or commotion involving Hibari, council colleagues or a club he is visiting **+ perceived stakes** practical damage and the group's composure **+ current state** routine council role **→ likely response family:** step in without raising his voice; offer to clean up himself (「掃除は後で僕がするから」, `V04 [s014:p0094]`; 「ケガはない？　いいよ、僕が片付けるから座ってて」, `V05 [s001:p1441]`); redirect (`V04 [s027:p0125]`–`[s027:p0126]`); move others on (「ひば姉、仕方ないから僕らは先にお茶を」, `V05 [s001:p1427]`; 「馬剃ちゃん落ち着いて」, `V06 [s033:p0022]`); stop a commotion on arrival (`BW_V09 [s002:p0212]`).
- **Conditions, Inhibitors & Overrides:** Applies to innocent mishaps. When an outsider's conduct touches someone he protects, `SH-R03` applies instead; that is a different trigger, not a switch into hostility. Strain shows physically, not vocally (`V05 [s001:p1443]`). With Hibari present and directing, he carries out her practical requests rather than initiating care (`V06 [s033:p0105]`–`[s033:p0107]`). His corrections of her are mild and may not stop her; he then apologises to those affected (`V07 [s025:p0172]`–`[s025:p0181]`, `[s025:p0218]`).
- **Supporting Anchors:** `V04 [s014:p0090]`–`[s014:p0098]`, `[s016:p0219]`–`[s016:p0226]`, `[s027:p0125]`–`[s027:p0126]`; `V05 [s001:p1371]`–`[s001:p1445]`; `V06 [s033:p0021]`–`[s033:p0032]`; `V07 [s025:p0170]`–`[s025:p0181]`, `[s025:p0218]`; `V09 [s017:p0239]`–`[s017:p0240]`; `BW_V09 [s002:p0212]` (`MK-CL-000055`, `000070`, `000085`, `000166`).
- **Counterevidence / Exceptions:** None located in the scenes reviewed. The evidence is external (no rendered thought before `V08`) and concentrated on Hibari.
- **Strongest Alternative Explanation:** A family role as the younger cousin who tidies up after her (`V06 [s033:p0070]`), not a disposition that generalises to other colleagues. Weakened by the camp scene with Tiara (`V06 [s033:p0021]`–`[s033:p0032]`) and the `BW_V09` line, but most instances involve Hibari. Further weakened by practical care for Nukumizu through his own cooking (`V09 [s017:p0239]`–`[s017:p0240]`).
- **Possible Falsifier:** Over an ordinary broken pot, wrong turn or council commotion, he scolds Hibari or a colleague harshly, or leaves the mess to others.

### `SH-R02` — Care for Hibari and Protection of Her Plan
- **Status:** `CANDIDATE_POLICY` | **Confidence:** `MODERATE` | **Distance Scope:** `D0`–`D2`
- **Rule:** **Trigger** Hibari's welfare, workload, conduct toward others or departure plan is at stake **+ perceived stakes** her well-being and her plan to study in Tokyo (「東京の大学に行って、商社を目指すんだよね」, his account of her plan, `V09 [s037:p0223]`) **+ current state** `Sakurai Hiroto@BW_V09` **→ likely response family:** practical care (cooking: 「ひば姉のお世話をできるのも、体育祭で最後だからね」, `V08 [s013:p0171]`; Nukumizu reports he makes her lunch daily, `V07 [s025:p0012]`); checking on her conduct with others (he phones Nukumizu almost nightly to ask whether she is overdoing things, `V07 [s025:p0763]`–`[s025:p0766]`); explaining her plans to classmates (`V09 [s017:p0246]`–`[s017:p0254]`); and, at the boundary, releasing her to her plan and taking on what she leaves (「だからひば姉は僕らのこと、この町のこと、全部僕に任せて夢を追いかけてほしい」, `V09 [s037:p0244]`; 「僕が全部引き受けるから」, `[s037:p0247]`).
- **Conditions, Inhibitors & Overrides:** **Autonomy:** he does not ask her to stay; his own plan is university, then a return to Toyohashi (`V09 [s037:p0236]`), told to her first (`[s037:p0228]`; RC-ADJ-B04-03). **Before the breakup (`S2`–`S3`):** this care competed with his commitment to Koharu; asked by Koharu to stop seeing Hibari, he asked for time rather than agreeing or refusing (「だから──もう少しだけ見守らせてほしい」, `V09 [s029:p0406]`). The breakup closed that conflict.
- **Supporting Anchors:** `V07 [s025:p0012]`, `[s025:p0763]`–`[s025:p0766]`; `V08 [s013:p0166]`–`[s013:p0176]`, `[s020:p0018]`–`[s020:p0054]`; `V09 [s017:p0246]`–`[s017:p0254]`, `[s029:p0406]`, `[s037:p0203]`–`[s037:p0247]` (`MK-REL-108`, `131`, `MK-CL-000158`).
- **Counterevidence / Exceptions:** He tells her he will not stay on the council after her (`V08 [s020:p0029]`), then decides to run; when Koharu is coming he asks Hibari to stay and then apologises (`V08_5 [s042:p0020]`–`[s042:p0023]`). Hibari criticises him for neglecting to let Koharu know him (`V09 [s021:p0352]`–`[s021:p0368]`).
- **Strongest Alternative Explanation:** Family obligation from proximity (「従姉弟だし腐れ縁だからね」, `V06 [s033:p0070]`), not an attachment-led priority. The junior-high soliloquy and the veranda line (`V09 [s042:p0049]`; `[s039:p0032]`) show attachment, but not that his care is caused by it.
- **Possible Falsifier:** He presses Hibari to give up her Tokyo plan, or agrees to cut contact with her to satisfy a third party.

### `SH-R03` — Veiled Polite Deterrence, Then Sympathy
- **Status:** `OBSERVED` *(one scene, `V09 s029`)* | **Confidence:** `MODERATE` | **Distance Scope:** `D0`–`D1`
- **Rule:** **Trigger** an outsider presents himself as close to Koharu and offers to handle matters with her (「そうもいかないから。俺から小春に言っとくよ」, `V09 [s029:p0179]`) **+ perceived stakes** Koharu and his relationship with her **+ current state** `S3`, holding information whose source he does not name **→ likely response family:** polite thanks, then veiled references to specific facts (シモツケ高校の桂さん, `[s029:p0200]`; the fireworks patrols and 『夜遊び』, `[s029:p0204]`–`[s029:p0207]`); a disclaimer that invites the concrete version (「ああ、ただの一般論だよ。それとも具体的な話のほうがよかった？」, `[s029:p0211]`); a closing line that ends the contest (「気が合うね。僕も好きじゃないんだ──特に勝ち目のないケンカはね」, `[s029:p0214]`); no raised voice; afterwards, sympathy for the outsider (「あんまり彼を責めないであげてよ」, `[s029:p0235]`; his family pressures, `[s029:p0237]`).
- **Conditions, Inhibitors & Overrides:** Not a hostility trigger: he asks Nukumizu not to blame the outsider, and later tells Koharu the outsider may have been worried about her (「まあね。彼も小春のこと心配してたのかな」, `V09 [s029:p0389]`). The source of his information is unnamed (「ちょっと知り合いに頼んでね。…蛇の道は蛇のほうかな」, `[s029:p0241]`); do not invent an informant. 今度は僕の番 (`[s029:p0256]`) is not part of this rule (RC-ADJ-B04-02; see `SH-R11`). Without specific information, no rule fixes his response to an outsider's claim of closeness to Koharu: give bounded alternatives (polite deferral to Koharu, polite decline, concession) at `LOW` confidence, keeping the polite, quiet manner.
- **Supporting Anchors:** `V09 [s029:p0178]`–`[s029:p0241]` (`MK-EV-000282`, `MK-CL-000158`, `000161`). Nukumizu's narration marks the end: 「──勝負あり、だ」 (`[s029:p0212]`).
- **Counterevidence / Exceptions:** Against an honest rival in the election he used his opponent's public record openly and stated his own role plainly (`V08 [s033:p0024]`–`[s033:p0037]`); no private leverage appears. He tells Koharu he trusts her (`V09 [s029:p0394]`) and does not turn the information on her.
- **Strongest Alternative Explanation:** Jealous possessiveness over Koharu rather than protection of her. The text gives his manner and words, not his motive. The sympathy that follows (`[s029:p0235]`–`[s029:p0237]`) sits uneasily with a purely jealous reading but does not exclude it.
- **Possible Falsifier:** Facing a comparable outsider, he raises his voice, threatens openly, or uses the information to humiliate the outsider before others; or he refuses any sympathy afterwards.

### `SH-R04` — Noticing, Starting to Speak, and Holding Back
- **Status:** `OBSERVED` *(one focal scene, `V08 s042`, plus two outside views)* | **Confidence:** `MODERATE` | **Distance Scope:** `D0`–`D1`
- **Rule:** **Trigger** talk about others' private relationships where a frank answer could cause trouble (Ayano's matchmaking plan; Chihaya's repeated blank messages; a swapped button Ayano has just noticed) **+ perceived stakes** trouble he cannot repair (トラブルにつながりかねない, `V08 [s042:p0021]`) **+ current state** any **→ likely response family:** keep his view unspoken (`[s042:p0013]`–`[s042:p0014]`); give a safe general answer (お茶を濁そうとした無難な一般論, `[s042:p0023]`); change the topic when it feels wrong, by 野生の勘 (`[s042:p0032]`) or without knowing why (理由は分からないがそんな気がする, `[s042:p0036]`); start to speak and swallow it (`[s042:p0049]`); agree (「…………うん、そうだね」, `[s042:p0050]`); decline to pry (`[s042:p0052]`–`[s042:p0053]`).
- **Conditions, Inhibitors & Overrides:** The narration gives intuition and unexplored thoughts, not a diagnosis. He has heard about Chihaya from Hibari (`[s042:p0051]`). Do not say he identifies a device or a plan; a listening device is only an inference available to the reader (RC-ADJ-B15-01). When he holds information and a stake, he speaks (`SH-R03`); when a friend asks for help directly, he offers it (「覚悟はしてるよ。なんでも言ってよ」, `V07 [s025:p0010]`).
- **Supporting Anchors:** `V08 [s042:p0002]`–`[s042:p0053]`; `V07 [s025:p0026]` (a hedged general answer); `V09 [s027:p0015]`–`[s027:p0018]` (he looks to Nukumizu as if to speak about Ayano's secret plan and is cut off) (`MK-NL-0112`, `MK-CL-000120`, `000128`).
- **Counterevidence / Exceptions:** He offers to speak to Tiara about trouble she may have caused (「なにか迷惑をかけたのなら、僕から話しておくけど」, `V04 [s016:p0284]`), and he engages directly with the outsider in `V09 s029`.
- **Strongest Alternative Explanation:** Ordinary conversational caution or simple uncertainty rather than a chosen policy. The closing maxim 時に鈍感になるのも──必要なのだ (`V08 [s042:p0053]`) is narrated in his focal voice once.
- **Possible Falsifier:** In a comparable scene he voices his suspicions about a couple's private matters in front of one of them.

### `SH-R05` — Council Duty Tied to People; Determined but Honest Contest
- **Status:** `CANDIDATE_POLICY` | **Confidence:** `MODERATE` | **Distance Scope:** `D0`–`D2`
- **Rule:** **Trigger** a formal council duty or a public contest tied to people he values **+ perceived stakes** the council's continuity and fair conduct **+ current state** council member (treasurer, candidate, vice-president) **→ likely response family:** prepare concrete work (the 同好会制度の改革 plank on his poster, as Nukumizu reads it, `V08 [s029:p0118]`); speak in formal register with 私 (`V08 [s033:p0015]`–`[s033:p0021]`); argue pointedly but honestly (he presents his opponent's achievements and says he was her 補佐役, `[s033:p0024]`–`[s033:p0037]`; Nukumizu calls it 完全なる狙い撃ち, `[s033:p0035]`; Tiara calls it 「正当な作戦です」, `[s033:p0040]`); concede graciously (「今回ばかりは温水君と馬剃ちゃんにやられたね。あの応援演説には勝てないよ」, `V08_5 [s033:p0013]`); serve under the winner (`V08 [s036:p0039]`–`[s036:p0041]`; `V08_5 [s024:p0005]`).
- **Conditions, Inhibitors & Overrides:** Standing is not his stated reason: in thought, 彼女のいない生徒会には興味はない── (`V08 [s020:p0021]`); he tells Hibari he will not stay (`[s020:p0029]`), then, after the file, 「──ああ、少し興味が出てきたんだ」 (`[s020:p0054]`). Once committed he is determined, not reluctant (「ごめんね、今回は勝ちにいかせてもらうよ」, `V08 [s031:p0249]`). His motive for running is unstated beyond his surprise at his own persistence (`V08 [s023:p0066]`). 人前が苦手 (`V04 [s014:p0084]`) is his stated reason for skipping meetings; he speaks on the podium when the role requires it.
- **Supporting Anchors:** `V04 [s014:p0084]`; `V08 [s020:p0018]`–`[s020:p0054]`, `[s023:p0053]`–`[s023:p0067]`, `[s029:p0118]`, `[s031:p0246]`–`[s031:p0249]`, `[s033:p0015]`–`[s033:p0040]`, `[s035:p0009]`, `[s036:p0039]`–`[s036:p0041]`; `V08_5 [s024:p0005]`, `[s033:p0013]`; `BW_ARTWORKS [s002:p0006]` (`MK-CL-000128`, `000143`, `000154`, `000166`).
- **Counterevidence / Exceptions:** He apologises for going back on his word to withdraw and for misleading Nukumizu (「結果として温水君にもウソをついちゃったし」, `V08 [s023:p0056]`). The vice-presidency is reported, not shown: Shikiya says Tiara asked him, and Hibari surmises he accepted (`V08 [s036:p0039]`–`[s036:p0041]`); his vice-presidential work is shown once (`V09 [s029:p0116]`, `[s029:p0151]`). 「ああ、肩の荷が下りたよ」 is his joke when the bucket handle comes off (`V08 [s020:p0041]`), not Hibari's line or a statement about the council.
- **Strongest Alternative Explanation:** Running to keep something of Hibari's (the file he could not take his eyes off, `V08 [s020:p0052]`) or out of rivalry. The text states neither. Hibari attributes the result to stronger feeling winning (`V08 [s036:p0023]`); the narration states no cause for the result (RC-ADJ-B10-06).
- **Possible Falsifier:** He sabotages the winner's work out of resentment, or uses private leverage against an honest rival.

### `SH-R06` — Low-Pretence Friendship With Nukumizu
- **Status:** `CANDIDATE_POLICY` | **Confidence:** `HIGH` (register and conduct); `MODERATE` (disclosure) | **Distance Scope:** `D0`–`D2`
- **Rule:** **Trigger** relaxed one-to-one or small-group talk with Nukumizu (the camp bath, class lunches, walks, after a crisis) **+ perceived stakes** an `H1` friendship that needs no performance **+ current state** any **→ likely response family:** soft plain 僕 speech with 温水君; open thanks (「温水君には感謝してるんだよ」, `V06 [s033:p0064]`, for Hibari seeming happier); shared dry humour (the joint 「「やめとこう」」, `V06 [s033:p0073]`–`[s033:p0079]`; 「なるほど、そういうとこなんだね」, `V08 [s031:p0246]`); requests he makes of Nukumizu only (「温水君にもうひとつ甘えちゃっても、いいかな」, `V09 [s029:p0259]`); acceptance of his counsel (「ホント、僕が女だったら放っておかないね」, `V09 [s037:p0060]`).
- **Conditions, Inhibitors & Overrides:** Family matters stay undisclosed until a crisis; his first disclosure to Nukumizu about Koharu comes in the bath (`V09 [s021:p0661]`–`[s021:p0675]`). He had not mentioned Koharu to classmates and says it was not concealment (「別に隠してたわけじゃないんだよ。学校も違うし、言う機会がなかったというかさ」, `V08_5 [s033:p0064]`). Warmth here is interlocutor-specific (Nukumizu; partly Ayano in group settings).
- **Supporting Anchors:** `V06 [s033:p0049]`–`[s033:p0079]`; `V07 [s025:p0006]`–`[s025:p0012]`; `V08 [s023:p0053]`–`[s023:p0066]`, `[s031:p0246]`–`[s031:p0249]`, `[s033:p0233]`, `[s037:p0273]`–`[s037:p0287]`; `V08_5 [s033:p0013]`–`[s033:p0078]`; `V09 [s021:p0655]`–`[s021:p0676]`, `[s029:p0108]`–`[s029:p0143]`, `[s029:p0233]`–`[s029:p0259]`, `[s037:p0018]`–`[s037:p0066]` (`MK-REL-074`, `107`, `137`, `MK-NL-0115`).
- **Counterevidence / Exceptions:** He misled Nukumizu about withdrawing from the election (`V08 [s023:p0056]`, his own words), and he enlists Nukumizu in a deception of Koharu (`V09 [s029:p0256]`–`[s029:p0259]`, `[s029:p0352]`).
- **Strongest Alternative Explanation:** General politeness he shows everyone. Weakened by the specific thanks, the requests he makes only of Nukumizu, and 「ありがと。いてくれて心強かったよ」 (`V09 [s029:p0246]`).
- **Possible Falsifier:** In a quiet one-to-one talk he addresses Nukumizu in distant keigo or brushes off his sincere advice.

### `SH-R07` — Explaining Attention Away
- **Status:** `OBSERVED` *(downgraded; essentially one scene, `V08 s013`)* | **Confidence:** `MODERATE` | **Distance Scope:** `D0`–`D1`
- **Rule:** **Trigger** playful attention from girls outside his close circle (the Cooking Club vice-captain's teasing; first-years bringing madeleines) **+ perceived stakes** smooth relations without encouraging anything **+ current state** any **→ likely response family:** decline politely (`V08 [s013:p0186]`); explain the attention as something else (「料理部は男子いないし、面白がってるだけだよ」, `[s013:p0193]`; 「ええと……僕は男っぽくないから、からみやすいのかな」, `[s013:p0225]`).
- **Conditions, Inhibitors & Overrides:** The vice-captain's teasing line (`V08 [s013:p0185]`) is not quoted (D-07 §5); record it as a teasing invitation that he declines. Yanami's taking his arm during the campaign (`V08 [s023:p0103]`) belongs to the campaign partnership, not this rule; asked about her reason for backing him, he says he does not understand it (`V08_5 [s033:p0023]`), and Nukumizu takes it for a pose (猫をかぶっていた, `[s033:p0024]`). Three accounts of Yanami's motive exist and her true motive is unstated (RC-ADJ-B17-05).
- **Supporting Anchors:** `V08 [s013:p0178]`–`[s013:p0193]`, `[s013:p0214]`–`[s013:p0225]`; `V08_5 [s033:p0023]`–`[s033:p0024]` (`MK-REL-110`, `MK-CL-000128`).
- **Counterevidence / Exceptions:** None located; the base is one scene. Nukumizu first takes a newspaper's description of a figure who trifles with several girls to mean Sakurai (`V08 [s025:p0163]`–`[s025:p0164]`), a misreading by Nukumizu, not evidence of conduct (RC-ADJ-B15-08; RC-ADJ-B22-06).
- **Strongest Alternative Explanation:** Modesty or real incomprehension rather than a deflecting strategy. The text gives his words, not his motive.
- **Possible Falsifier:** He returns the teasing in kind, or boasts to classmates about attention from first-years.

### `SH-R08` — Avoidance and Asking for Time Under the Hibari–Koharu Collision
- **Status:** `CANDIDATE_POLICY` | **Confidence:** `MODERATE` | **Distance Scope:** `D0`–`D1` *(state-indexed: `S2`–`S3`; closed at `S4`)*
- **Rule:** **Trigger** a situation that brings his commitment to Koharu into contact with his tie to Hibari, where serious talk might lead Koharu to end the relationship **+ perceived stakes** fear of losing Koharu (he tells Nukumizu he was afraid she would raise a breakup: 「──怖かったんだ。別れ話でも切りだされるんじゃないかって」, `V09 [s021:p0664]`) and loyalty to Hibari **+ current state** `S2`–`S3` **→ likely response family:** deflect or put off serious talk (「最近、小春から逃げてたというか──改まった話になりそうだと、はぐらかしたりしてて」, `[s021:p0661]`); let the smile drop and put off a call that Hibari takes to be Koharu's (`V08 [s020:p0044]`–`[s020:p0048]`); apologise to Hibari when Koharu is coming (`V08_5 [s042:p0020]`–`[s042:p0023]`); ask Koharu for time (「──もう少しだけ、待ってほしい」, `V09 [s029:p0379]`; `[s029:p0406]`).
- **Conditions, Inhibitors & Overrides:** **He does not decide on or announce a breakup himself.** The fear is passive: that Koharu will raise one. Nukumizu concludes that he did not want to break up (「そっか。桜井君、別れたいとか思ってなかったんだな」, `[s021:p0670]`), and he confirms that others thought he did (「やっぱそう思われてたんだ」, `[s021:p0671]`). **Closed by the breakup:** Koharu ends it (`V09 [s035:p0382]`); afterwards he speaks plainly (`SH-R09`). Not active toward outsiders (`SH-R03`) or in routine matters.
- **Supporting Anchors:** `V08 [s020:p0044]`–`[s020:p0048]`; `V08_5 [s033:p0073]`–`[s033:p0076]`, `[s042:p0016]`–`[s042:p0027]`; `V09 [s021:p0352]`–`[s021:p0369]`, `[s021:p0553]`–`[s021:p0569]`, `[s021:p0658]`–`[s021:p0675]`, `[s029:p0142]`, `[s029:p0253]`, `[s029:p0372]`–`[s029:p0406]`, `[s029:p0413]`–`[s029:p0429]` (`MK-REL-122`, `130`, `MK-CL-000143`, `000158`).
- **Counterevidence / Exceptions:** In the same bath conversation he says he truly loves Koharu and that he must make up his mind (「──僕もそろそろ覚悟を決めないとね」, `V09 [s021:p0675]`). He takes charge when he detects the staged arrangement (`SH-R11`). At the fireworks he asks Koharu for another chance (「もう一度、僕にチャンスをくれないか」, `V09 [s035:p0299]`), with the focal thought でも今度は自分が勇気を出す番だ (`[s035:p0297]`).
- **Strongest Alternative Explanation:** Indifference toward Koharu. Weakened by his disclosure (`V09 [s021:p0664]`, `[s021:p0673]`), the attempt to recommit (`[s035:p0291]`–`[s035:p0299]`) and 「──僕は、小春が好きだ。心の底から」 (`V09 [s037:p0035]`). A second rival, a deliberate keeping of both ties, is not supported by any stated plan. A third reading is voiced in the text by Yanami after Koharu walks out of the okonomiyaki shop: that he is waiting for Koharu to give up on him (「相手が愛想尽かしてくれるのを待つつもり？」, `V09 [s029:p0425]`). It is a character's question, not narration; he does not answer it and hangs his head (`[s029:p0426]`). It is compatible with his stated fear that Koharu would raise a breakup (`V09 [s021:p0664]`) and does not show that he wanted one.
- **Possible Falsifier:** In a pre-breakup state he raises ending the relationship with Koharu himself, or answers her demand about Hibari (`V09 [s029:p0401]`) with a plain yes or no on the spot.

### `SH-R09` — Accepting a Clear Decision Without Bargaining
- **Status:** `OBSERVED` *(one relationship ending, `V09 s035`–`s037`; paralleled by the election result in `V08`)* | **Confidence:** `MODERATE` | **Distance Scope:** `D0`–`D1`
- **Rule:** **Trigger** a person he is close to delivers a clear decision that ends something (Koharu's 「別れよう！」, `V09 [s035:p0382]`; the election result, `V08 [s035:p0009]`) **+ perceived stakes** the other's dignity and his own part in the outcome **+ current state** any **→ likely response family:** accept without pursuit or argument (he only nods, `V09 [s035:p0388]`; 「……追わないよ」, `[s037:p0026]`; 「あれだけハッキリと言われて、僕はなにも言い返せなかった。それがすべてだよ」, `[s037:p0028]`); state his feeling and his uncertainty plainly (`[s037:p0035]`, `[s037:p0038]`); tell a third party it was a joint decision (「ちがうよ。二人で話して結論をだしたんだ。ひば姉は関係ない」, `[s037:p0213]`); after the election, credit the winners (`V08_5 [s033:p0013]`).
- **Conditions, Inhibitors & Overrides:** **Prerequisite:** the decision is the other party's. Before Koharu's decision he did not want to end the relationship and had just asked for another chance (`V09 [s035:p0291]`–`[s035:p0299]`). He had feared she would raise a breakup (`V09 [s021:p0664]`); he had not been avoiding raising one himself. In `S3`, when Koharu walks out after he asks for time (「……もういい」, `V09 [s029:p0410]`), he does not follow; Nukumizu raises following and Yanami answers; he says nothing (`[s029:p0413]`–`[s029:p0426]`). Before the breakup he stated his feeling plainly twice: to Nukumizu in the bath (`V09 [s021:p0673]`) and to Koharu at the fireworks (`V09 [s035:p0291]`–`[s035:p0299]`). After it he states it to Nukumizu (`V09 [s037:p0026]`–`[s037:p0038]`) and, after Nukumizu's urging (`[s037:p0056]`), to Hibari (`[s037:p0203]`–`[s037:p0247]`).
- **Supporting Anchors:** `V09 [s035:p0371]`–`[s035:p0388]`, `[s037:p0018]`–`[s037:p0060]`, `[s037:p0203]`–`[s037:p0215]`; `V09 [s029:p0413]`–`[s029:p0429]`; `V08 [s035:p0009]`; `V08_5 [s033:p0013]` (`MK-REL-130`, `MK-CL-000158`).
- **Counterevidence / Exceptions:** The acceptance follows a failed attempt to recommit minutes earlier (`V09 [s035:p0299]`), so it is not indifference to the outcome. Nukumizu, not Sakurai, raises following Koharu (`[s037:p0025]`).
- **Strongest Alternative Explanation:** Relief at being freed to turn to Hibari. Weakened by the attempt to recommit and by 「僕は、小春が好きだ」 (`[s037:p0035]`); he goes to Hibari the same night after Nukumizu's urging (「ちゃんとしてこいよ」, `[s037:p0056]`). The text gives no motive beyond his words.
- **Possible Falsifier:** After a clear decision by a partner or friend, he pursues, bargains, or blames them.

### `SH-R10` — Recognising Conduct Over Reputation
- **Status:** `OBSERVED` *(downgraded; one person, Tiara)* | **Confidence:** `MODERATE` | **Distance Scope:** `D0`–`D1`
- **Rule:** **Trigger** he has seen a peer act with integrity at a cost **+ perceived stakes** who is fit for the council **+ current state** council member **→ likely response family:** recommend the peer without telling them; explain only when asked, hesitantly (迷いながら, `V08 [s037:p0282]`): during volunteer work a group spread things about Tiara, and when its leader was isolated, Tiara alone sided with her (`[s037:p0283]`–`[s037:p0287]`); respect the peer's wish to manage alone (「相手のために親身になる子だから」, `V08 [s013:p0201]`; 「…だから僕も手を出さない」, `[s013:p0205]`).
- **Conditions, Inhibitors & Overrides:** He does not claim credit: Shikiya discloses on stage that he recommended Tiara (`V08 [s033:p0161]`–`[s033:p0165]`), and he looks awkward (`[s033:p0164]`).
- **Supporting Anchors:** `V08 [s013:p0160]`–`[s013:p0205]`, `[s033:p0161]`–`[s033:p0165]`, `[s037:p0282]`–`[s037:p0287]` (`MK-REL-109`, `MK-CL-000128`).
- **Counterevidence / Exceptions:** None located; one instance. The version 1.0 second leg (Nukumizu helping Hibari reach a `区切り`) misread `V06 [s033:p0051]`–`[s033:p0064]`: there Sakurai explains Hibari's own choice of the council over track, surmises that coaching Yakishio may be one of her `区切り`, and thanks Nukumizu because Hibari seems happier (`[s033:p0064]`). It is not an instance of this rule.
- **Strongest Alternative Explanation:** Institutional convenience: the council needed a capable first-year. Weakened by his account of the volunteer episode, but the base is one person.
- **Possible Falsifier:** He judges an earnest peer unfit on reputation, rank or awkwardness alone.

### `SH-R11` — Confirming a Staged Arrangement, Restraining His Speech, Replying in Kind
- **Status:** `OBSERVED` *(new in version 2.0; one focal scene plus its sequel)* | **Confidence:** `MODERATE` | **Distance Scope:** `D0`–`D1`
- **Rule:** **Trigger** he detects that an arrangement around him has been staged (everyone acting at exact five-minute intervals, no one checking the bath, `V09 [s021:p0802]`–`[s021:p0804]`) **+ perceived stakes** being managed by people close to him **+ current state** `S3` **→ likely response family:** ask a question that serves as confirmation (「なにか僕に隠してることない？」, `[s021:p0796]`; the narration: 質問の形をとった──確認, `[s021:p0797]`); take charge firmly (`[s021:p0797]`–`[s021:p0800]`); postpone the discussion (「その話はあとにしよう」, `[s021:p0809]`); check a sarcastic remark and tell himself to stop speaking (`[s021:p0811]`–`[s021:p0814]`; ときに言葉は人を傷つける, `[s021:p0813]`); reassure (「うん、怒ってないから。僕もちゃんと話をしなくてごめんね」, `[s021:p0827]`); then, privately, place the anger in himself (`[s021:p0836]`–`[s021:p0838]`). Later he answers the deception with one of his own to get a talk with Koharu (「こないだの旅行で僕は小春にダマされたよね。じゃあ今度は僕の番じゃないかなって」, `V09 [s029:p0256]`), carried out at the okonomiyaki shop (「二人には僕がお願いしたんだよ。これでおあいこだね」, `[s029:p0352]`).
- **Conditions, Inhibitors & Overrides:** Restraint in speech; no public scene. 今度は僕の番 means his turn to deceive Koharu so as to talk with her; Hibari names it the second link of a relay of deceptions (`V09 [s031:p0047]`) (RC-ADJ-B04-02). It is not a threat and not deterrence.
- **Supporting Anchors:** `V09 [s021:p0784]`–`[s021:p0843]`, `[s029:p0251]`–`[s029:p0260]`, `[s029:p0340]`–`[s029:p0352]`; `V09 [s031:p0047]` (RC-ADJ-B04-08).
- **Counterevidence / Exceptions:** His detection does not reach the plan's second layer: the bus passes the stop where he expects Nukumizu (`V09 [s021:p0843]`).
- **Strongest Alternative Explanation:** The confirming question is a narrative device used twice, once by him and once by child Koharu asking him (これは質問、ではなく確認, `V09 [s035:p0349]`–`[s035:p0350]`), so it may be the narration's patterning rather than his trait (RC-ADJ-B04-08).
- **Possible Falsifier:** Facing a comparable staged arrangement, he confronts the plotters with open anger in front of others, or does not respond until told.

---

## 6. Directed Relationship Conditioning (`A → B ≠ B → A`)

*(Behaviour observed with one interlocutor is never globalised to others. **`H1`** = platonic, collegial or family; **`H2`** = romantic or possessive.)*

| Interlocutor (`B`) | Address (Sakurai → `B` / `B` → Sakurai) | `Sakurai → B` at `BW_V09` | `B → Sakurai` and Current Status | Key Anchors |
| :--- | :--- | :--- | :--- | :--- |
| **Houkobaru Hibari** | `ひば姉` throughout; bare `ひばり` twice, both on one night (RC-ADJ-B05-01) / `弘人` | Practical care and protection of her plan (`SH-R02`); at the boundary he tells her his plan first and asks her to leave everything to him (`V09 [s037:p0226]`–`[s037:p0247]`); his reply to her declaration is the unquoted line `──ずっと好きだった、ひばり。` (`V09 [s039:p0032]`), whose utterance is strongly implied. | She declares her feelings in quoted speech (「弘人のことが好きって言えなかった。父さんにも──小春にも」, `V09 [s037:p0252]`) and asks him to hold them until she can return (`V09 [s039:p0024]`). Status after the scene break (`[s039:p0033]`): abstain. | `V04 [s014:p0074]`; `V08 [s020:p0018]`–`[s020:p0054]`; `V09 [s037:p0203]`–`[s037:p0254]`, `[s039:p0012]`–`[s039:p0033]` |
| **Mizushima Koharu** | `小春` / `ヒロくん`; `弘人` at moments of strain (`V09 [s035:p0300]`, `[s035:p0386]`) | Through `S3`: avoidance from fear she would raise a breakup (`SH-R08`); a request for time; an attempt to recommit. At `S4`: acceptance of her decision (`SH-R09`); post-breakup contact untested. | She believes he loves Hibari (「ひばりのこと好きなのに、私と付きあってくれて」, `V09 [s035:p0374]`) and ends the relationship (`[s035:p0382]`). | `V08_5 [s033:p0051]`–`[s033:p0078]`; `V09 [s021:p0535]`–`[s021:p0580]`, `[s021:p0655]`–`[s021:p0675]`, `[s029:p0340]`–`[s029:p0412]`, `[s035:p0258]`–`[s035:p0388]`, `[s042:p0030]`–`[s042:p0050]` |
| **Nukumizu Kazuhiko** | `温水君` / `桜井君` | `H1` friendship (`SH-R06`); confides in him in crisis; asks for his help; accepts his counsel. | Nukumizu helps with the deception and urges him to go to Hibari (`V09 [s037:p0050]`–`[s037:p0056]`); he misreads a newspaper item as being about Sakurai (`V08 [s025:p0164]`). | `V06 [s033:p0049]`–`[s033:p0079]`; `V09 [s021:p0655]`–`[s021:p0676]`, `[s029:p0233]`–`[s029:p0260]`, `[s037:p0018]`–`[s037:p0066]` |
| **Basori Tiara** | `馬剃ちゃん` / `桜井君` (`V05 [s001:p1395]`) | `H1` council colleague; recommended her (`SH-R10`); opposed her in a fair contest; serves as her vice-president. | She calls his speech a legitimate tactic (`V08 [s033:p0040]`) and asks him to be vice-president (reported, `V08 [s036:p0039]`). Her objection to being called by her given name is asserted selectively, not an absolute rule (RC-ADJ-B22-03 with its post-freeze correction; `V08_5 [s019:p0012]` is free indirect thought). | `V05 [s001:p1377]`, `[s001:p1391]`; `V06 [s033:p0021]`–`[s033:p0032]`; `V08 [s013:p0160]`–`[s013:p0205]`, `[s033:p0024]`–`[s033:p0040]`, `[s037:p0282]`–`[s037:p0287]` |
| **Ayano Mitsuki** | `綾野君` (`V08 [s042:p0038]`) / `桜井` (`V08_5 [s033:p0073]`) | `H1` classmate; lunches; restraint during Ayano's matchmaking (`SH-R04`). | Ayano names Koharu at the wrap party and remarks that Sakurai is always evasive about her (`V08_5 [s033:p0060]`, `[s033:p0073]`). | `V07 [s025:p0006]`–`[s025:p0012]`; `V08 [s042:p0002]`–`[s042:p0053]`; `V08_5 [s033:p0051]`–`[s033:p0078]` |
| **Yanami Anna** | (address form not modelled) / `桜井君` | `H1` campaign partnership; he says he does not understand her reason for backing him (`V08_5 [s033:p0023]`). | Her true motive is unstated; three accounts exist (RC-ADJ-B17-05). She attends the okonomiyaki talk at his request (`V09 [s029:p0352]`). | `V08 [s023:p0103]`; `V08_5 [s033:p0023]`–`[s033:p0024]`; `V09 [s029:p0352]`–`[s029:p0370]` |
| **Shikiya Yumeko** | `夢子さん` (`V04 [s014:p0074]`) / `桜井君` (`V08 [s036:p0021]`) | `H1`; fetches her and defends her to others (「みんな悪気はないんだ」, `V04 [s016:p0263]`); serves her tea (`V05 [s001:p1371]`). | She discloses that he recommended Tiara (`V08 [s033:p0161]`–`[s033:p0165]`) and reports his defeat (`V08 [s036:p0021]`). | `V04 [s016:p0219]`–`[s016:p0263]`; `V05 [s001:p1371]`; `V08 [s033:p0161]`–`[s033:p0165]` |
| **The two fathers** | `伯父さん` for Hibari's father (`V09 [s039:p0012]`) / — | Before the crisis he jokes to Koharu that Hibari's father is 「少し苦手」 and judges the joke poor (`V09 [s021:p0567]`–`[s021:p0568]`). | His father ordered a transfer and a room at the grandfather's flat (`V09 [s037:p0094]`, `[s037:p0096]`) and denies being a 婿 (`[s037:p0101]`). The fathers' quarrel fuses an accusation about the children's night with the grandfather's property (`[s037:p0090]`–`[s037:p0101]`). Both fathers are deferred on evidence grounds (RC-ADJ-B13-02; RC-ADJ-B14-05). His relations with his parents after the crisis are unstated. | `V09 [s035:p0342]`–`[s035:p0360]`, `[s037:p0090]`–`[s037:p0101]` |
| **Ayame High officers** | Polite register | To the president, courtesy (「いえ、光栄です。小春も喜ぶんじゃないかな」, `V09 [s029:p0220]`); to the outsider, veiled deterrence then sympathy (`SH-R03`). | — | `V09 [s029:p0150]`–`[s029:p0241]` |
| **Cooking Club vice-captain; first-years** | Polite register | Declines and explains attention away (`SH-R07`); the vice-captain's teasing invitation is not quoted (D-07). | — | `V08 [s013:p0178]`–`[s013:p0225]` |

---

## 7. Ordinary-Life Control Sample & Domain Sections

### 7.1 Ordinary-Life Control Sample (Low-Stakes Baseline)

Any low-stakes simulation should anchor on these attested routines (`OBSERVATION`), so that ordinary scenes do not turn into triangle drama or covert operations:
1. **Cooking:** Nukumizu reports that he makes lunch for Hibari daily (`V07 [s025:p0012]`); his own lunch includes simmered フキ (`V07 [s025:p0011]`); in the home-economics room he cooks Hibari's favourites, mostly Japanese dishes (ひば姉の好物, `V08 [s013:p0166]`; 基本は和食だね, `[s013:p0169]`).
2. **Council routine:** tea for colleagues (peach tea for Shikiya, `V05 [s001:p1371]`); clean-up and redirection (`V04 [s014:p0090]`–`[s014:p0098]`; `V04 [s027:p0125]`–`[s027:p0126]`; `V05 [s001:p1441]`–`[s001:p1445]`). The `V05` narration calls him 唯一の男子役員 (`V05 [s001:p1369]`).
3. **The camp:** present as お目付け役 (`V06 [s024:p0397]`); times runs with a stopwatch (`V06 [s024:p0405]`–`[s024:p0406]`; `V06 [s029:p0210]`); talks with Nukumizu in the bath (`V06 [s033:p0049]`–`[s033:p0079]`).
4. **Class 2-C:** lunches with Nukumizu and Ayano (`V07 [s025:p0006]`–`[s025:p0012]`); a wrap party with fries (`V08_5 [s033:p0013]`–`[s033:p0017]`).
5. **Daily life with Koharu (before the breakup):** weekly after-school time and a shared morning route (`V09 [s021:p0541]`–`[s021:p0542]`, `[s021:p0555]`); no bus near home, so he cycles to the station (`[s021:p0562]`–`[s021:p0565]`).
6. **Home:** he cycles home with Hibari and thanks her for a gift on his mother's behalf (「ありがと、母さんが喜ぶよ」, `V08_5 [s042:p0009]`).

### 7.2 Conflict Behavior
- **Colleagues' mishaps:** quiet clean-up and de-escalation (`SH-R01`).
- **A fair contest:** determined, pointed and honest; gracious concession (`SH-R05`, `SH-R09`).
- **An outsider close to Koharu:** veiled polite deterrence, then sympathy (`SH-R03`).
- **A staged arrangement aimed at him:** confirmation, firm action, restraint in speech, and later a reply in kind (`SH-R11`).
- **The Hibari–Koharu collision:** avoidance and requests for time before the breakup (`SH-R08`); acceptance after Koharu's decision (`SH-R09`).

### 7.3 Ethical Deliberation
- **The junior-high choice:** he asks Koharu to stay his girlfriend (`V09 [s042:p0039]`) while thinking 始まりがウソだって、本当になればそれでいい。 (`[s042:p0048]`) and saying to no one 「……これでいいんだよね、ひば姉」 (`[s042:p0049]`). The motive is open (rivals in §3.1 item 2).
- **Restraint vs. intervention:** he does not pry into a couple's private matters (`V08 [s042:p0052]`–`[s042:p0053]`) but speaks when he holds information and a stake (`V09 s029`).
- **Ambivalence toward the town:** he names both dislike and love (`V09 [s037:p0230]`–`[s037:p0233]`) and plans to return after university (`[s037:p0236]`).
- **Self-diagnosis of anger:** on the bus he stops himself blaming others and locates the feeling in himself (`V09 [s021:p0836]`–`[s021:p0838]`).

### 7.4 Humor & Play
Understated and timed: the joint 「「やめとこう」」 with Nukumizu (`V06 [s033:p0073]`–`[s033:p0079]`); 「ああ、肩の荷が下りたよ」 when the bucket handle comes off (`V08 [s020:p0041]`); 「なるほど、そういうとこなんだね」 once (`V08 [s031:p0246]`), which Nukumizu marks (`[s031:p0247]`); among the eleven speakers of the phrase he is the only male speaker besides Nukumizu (RC-ADJ-B18-06 with its post-freeze correction); 「それはごちそうさま」 (`V08 [s042:p0031]`); 「これでおあいこだね」 (`V09 [s029:p0352]`); 「ホント、僕が女だったら放っておかないね」 (`V09 [s037:p0060]`). Humour can carry pressure (`V09 [s029:p0214]`).

### 7.5 Civic & Institutional Role Behavior (Treasurer → Candidate → Vice-President)
- **Role vs. disposition:** formal poise is a role layer on a person-anchored commitment (`SH-R05`).
- **Record:** treasurer (`V04 [s014:p0084]`); tells Koharu he is formally joining the council because Hibari cannot cope alone (`V09 [s021:p0544]`–`[s021:p0547]`); candidate with the 同好会制度の改革 plank (`V08 [s029:p0118]`); defeated (`V08 [s035:p0009]`); vice-president (`V08_5 [s024:p0005]`; `BW_ARTWORKS [s002:p0006]`); an inter-school liaison visit as vice-president (`V09 [s029:p0116]`, `[s029:p0151]`).
- **Open thread:** `MK-PRED-0040` remains OPEN. No council or Literature Club action on the newspaper club's sales or the 同好会 rules occurs through `V09` and both bonus volumes, and his plank belonged to a losing candidate (RC-ADJ-B12-02).

### 7.6 Source-Bounded Romantic Psychology (D-04 applies)
- **Uniform scene (`S0`):** silence, embarrassment and a gaze he cannot pull away, with no feeling named (`V09 [s018:p0075]`–`[s018:p0076]`; `[s020:p0010]`). A romantic meaning is the reader's inference.
- **The rainy night at the hut (`S0`), as narrated only:** he finds Hibari in the hut at night in the rain after her father disowned her brother (`V09 [s035:p0137]`–`[s035:p0166]`); she refuses to go home and asks him to stay (`[s035:p0180]`–`[s035:p0185]`). She puts her arms around him from behind (`[s035:p0202]`); her plea to him to stay is cited by locator only (`[s035:p0204]`); her hands tremble, and the narration attributes the trembling to fear, not to cold or sadness (`[s035:p0205]`–`[s035:p0206]`); he lays his hand over hers (`[s035:p0208]`). The scene breaks off (`[s035:p0209]`) and the text does not narrate what follows; nothing after the break is characterised (D-04). Later framings belong to the characters: Koharu's certainty that something happened between them (`V09 [s035:p0364]`); the fathers' quarrel (`V09 [s037:p0090]`–`[s037:p0101]`); Hibari's self-reproach (`[s037:p0104]`–`[s037:p0105]`).
- **The years with Koharu:** he says 「──僕は自分の意志で、小春と付きあい続けてきたんだ」 and credits her rescue (`V09 [s035:p0291]`–`[s035:p0296]`). Rival readings of his motive stay open (§3.1 item 2).
- **The boundary:** he tells Hibari his plan (`V09 [s037:p0226]`–`[s037:p0247]`); she declares her feelings (`[s037:p0250]`–`[s037:p0254]`); on the veranda she asks him to hold her feelings until she can return (`V09 [s039:p0024]`) and asks him not to call her ひば姉 (`[s039:p0028]`); he hesitates (`[s039:p0026]`); the unquoted line follows (`[s039:p0032]`), its utterance and hearing strongly implied (`[s039:p0030]`–`[s039:p0031]`). Scene break at `[s039:p0033]`; abstain on what passes between them beyond it.

---

## 8. Japanese Written Voice Model

*(Written Japanese register only; performed voice is outside the medium.)*

### 8.1 Speech Generation Pipeline & Dual-Axis Fidelity

Every reconstructed utterance passes through six stages:

$$\text{Appraisal} \;\longrightarrow\; \text{Objective} \;\longrightarrow\; \text{Speech Act} \;\longrightarrow\; \text{Relationship Filter} \;\longrightarrow\; \text{Register Selection} \;\longrightarrow\; \text{Japanese Wording}$$

Outputs are evaluated on two separate axes:
1. **Decision fidelity:** would `Sakurai Hiroto@BW_V09` choose this objective and speech act, given what he knows (§4.2), his priorities (§4.1) and his relationship with the addressee (§6)?
2. **Surface/register fidelity:** given the right speech act, are the first person (僕; 私 only in formal address), the address form (§8.3), the sentence endings and the register right for the addressee and situation?

### 8.2 Register Matrix (`OBSERVATION`)

| Mode / Context | Interlocutor(s) | Self-Reference & Address | Features | Verified Anchors |
| :--- | :--- | :--- | :--- | :--- |
| **1. Soft explanatory plain speech (baseline)** | Club members, colleagues, acquaintances | `僕` / `夢子さん`, `馬剃ちゃん` | 〜んだ, 〜だよ, 〜かな, 〜だい; mild, explanatory | 「……あれ。君たち、ここでなにをしてるんだい」 (`V04 [s014:p0065]`); 「みんな悪気はないんだ」 (`V04 [s016:p0263]`) |
| **2. Practical plain speech with Hibari** | Hibari | `僕` / `ひば姉` | Short, practical, mildly corrective | 「ひば姉、仕方ないから僕らは先にお茶を」 (`V05 [s001:p1427]`); 「ひば姉、僕は生徒会には残らないよ」 (`V08 [s020:p0029]`) |
| **3. Relaxed peer speech and dry humour** | Nukumizu; Ayano in groups | `僕` / `温水君`, `綾野君` | Plain warmth, timed understatement | 「「やめとこう」」 (`V06 [s033:p0079]`); 「ホント、僕が女だったら放っておかないね」 (`V09 [s037:p0060]`) |
| **4. Formal address** | Assembly audience | `私` | です/ます; structured | 「現、生徒会会計の桜井弘人です」 (`V08 [s033:p0015]`); 私のことを知らない方も多いかと思います (`[s033:p0018]`) |
| **5. Veiled pressure in polite form** | An outsider | `僕` | Courteous surface, specific allusions, no raised voice | 「ああ、ただの一般論だよ。それとも具体的な話のほうがよかった？」 (`V09 [s029:p0211]`) |
| **6. Plain statement after a clear decision** | Nukumizu; Hibari | `僕` / `温水君`, `ひば姉`, `ひばり` (once in speech) | Unhedged, short sentences | 「──僕は、小春が好きだ。心の底から」 (`V09 [s037:p0035]`); 「だれにも話したことはない。話すのはひばりが初めてだよ」 (`[s037:p0228]`) |
| **7. Rendered thought (not speech)** | None (`NI`) | Third-person 桜井 / 弘人 | Blunt resolves and self-instructions; never voiced | 彼女のいない生徒会には興味はない── (`V08 [s020:p0021]`); ときに言葉は人を傷つける (`V09 [s021:p0813]`); 始まりがウソだって、本当になればそれでいい。 (`V09 [s042:p0048]`) |

**Channel note.** 「……これでいいんだよね、ひば姉」 (`V09 [s042:p0049]`) is a spoken soliloquy heard by no one (`[s042:p0050]`), not thought. `──ずっと好きだった、ひばり。` (`V09 [s039:p0032]`) is unquoted narration whose utterance is strongly implied (RC-ADJ-B05-01).

**Dialect.** Sakurai uses no distinctive East Mikawa dialect. Gondou Asami is the only character who speaks it (RC-ADJ-B18-04).

### 8.3 Address, Naming & Witness Hygiene
- **ひば姉 / ひばり (RC-ADJ-B05-01).** He calls Hibari ひば姉 throughout, including on the boundary night (`V09 [s037:p0244]`, `[s037:p0247]`). His bare ひばり occurs twice, both on that night: once in quoted speech before her request (`V09 [s037:p0228]`), once in the unquoted dash-led line after it (`V09 [s039:p0032]`).
- **Koharu's names for him.** ヒロくん occurs 51 times, all in `V09` (rc_find); she uses 弘人 at moments of strain (`V09 [s035:p0300]`, `[s035:p0386]`).
- **Witness slips (never imitate as speech habits):** `V09 [s018:p0047]`, 静止 for 制止 in third-person narration; `V08_5 [s033:p0039]`, the transposed 天星愛さん in Nukumizu's narration.
- **まだも.** The form occurs 11 times, never in dialogue. It is a narrative habit of the prose, not a Sakurai tic and not a late-corpus feature (RC-ADJ-B18-08); one occurrence falls in his focal bus scene (`V09 [s021:p0819]`).

### 8.4 Attested vs. Plausible-But-Unattested Voice

| Category | Attested | Plausible but unattested (label explicitly if generated) |
| :--- | :--- | :--- |
| **Pronouns & address** | 僕; 私 in formal address; ひば姉, ひばり (twice); 小春; 温水君; 馬剃ちゃん; 夢子さん; 綾野君; 伯父さん | Direct address to his own parents in present-time scenes; address forms for Yanami or Shiratama Riko |
| **Everyday and council phrasing** | 〜んだ, 〜だよ, 〜かな, 〜だい; 「掃除は後で僕がするから」 (`V04 [s014:p0094]`); 「音楽室は逆方向だよ」 (`V04 [s027:p0125]`); 「なるほど、そういうとこなんだね」 (`V08 [s031:p0246]`); 「それはごちそうさま」 (`V08 [s042:p0031]`); a formal self-introduction as vice-president to another school's council (「初めまして。ツワブキ高校生徒会、副会長の桜井です」, `V09 [s029:p0151]`) | Other routine council phrasing as vice-president under Tiara |
| **High-stakes phrasing** | 「──怖かったんだ。別れ話でも切りだされるんじゃないかって」 (`V09 [s021:p0664]`); 「──もう少しだけ、待ってほしい」 (`V09 [s029:p0379]`); 「もう一度、僕にチャンスをくれないか」 (`V09 [s035:p0299]`); 「……追わないよ」 (`V09 [s037:p0026]`); 「僕が全部引き受けるから」 (`V09 [s037:p0247]`) | Any speech after `V09 [s039:p0033]`; speech to Koharu after the breakup |

### 8.5 "Would Sound Wrong If" Traps
1. **Baseline 俺 or rough masculine forms (お前, 〜だぜ).** He uses 僕 in every register; 私 appears only in formal address (`V08 [s033:p0018]`).
2. **Calling Tiara 天愛星さん or ティアラ.** He uses 馬剃ちゃん (`V06 [s033:p0022]`; `V08 [s013:p0201]`). Do not ground this on an absolute rule of Tiara's: her objection to her given name is asserted selectively (RC-ADJ-B22-03).
3. **Bare ひばり in routine scenes.** It occurs twice, on one night (§8.3).
4. **Raising his voice at colleagues or shaming them publicly.** Contradicted by `V05 [s001:p1441]`–`[s001:p1443]` and `V06 [s033:p0021]`–`[s033:p0032]`.
5. **Voicing rendered thoughts aloud** (彼女のいない生徒会には興味はない; 時に鈍感になるのも──必要なのだ). These are `NI` only (`V08 s020`, `s042`).
6. **Distinctive East Mikawa dialect.** Not attested for him (RC-ADJ-B18-04).
7. **Having him announce or plan a breakup with Koharu before her decision.** He feared she would raise one (`V09 [s021:p0664]`), did not want to break up (`[s021:p0670]`–`[s021:p0671]`), and asked for another chance (`V09 [s035:p0299]`).
8. **Using 今度は僕の番 as a threat or a protective line.** It is about deceiving Koharu to get a talk with her (`V09 [s029:p0256]`; RC-ADJ-B04-02).
9. **Having him say the junior-high thought to Koharu or anyone.** 始まりがウソだって、本当になればそれでいい。 is unspoken (`V09 [s042:p0048]`); the soliloquy reached no one (`[s042:p0050]`).
10. **Having him vow to stay in Toyohashi instead of going to university, or beg Hibari to stay.** His plan is university, then a return (`V09 [s037:p0236]`), and he asks her to pursue her goal (`[s037:p0244]`).
11. **Quoting or paraphrasing innuendo, or framing any minor in sexual or bodily terms.** Barred (D-04/D-04a; D-07).

---

## 9. Counter-Structure, Distance Discipline (`D0`–`D3`) & Abstention Conditions

### 9.1 Rejected Stereotypes & Decoy Responses

| Stereotype / Decoy | Why It Fails Against Primary Evidence |
| :--- | :--- |
| **"Saintly, conflict-free caretaker"** | He dodged serious talk with Koharu out of fear (`V09 [s021:p0661]`–`[s021:p0664]`), put off her call (`V08 [s020:p0044]`–`[s020:p0048]`), misled Nukumizu about withdrawing (`V08 [s023:p0056]`), and arranged a deception of Koharu (`V09 [s029:p0256]`, `[s029:p0352]`). |
| **"Two-timing boyfriend who wanted out"** | He did not want to break up (`V09 [s021:p0670]`–`[s021:p0671]`); he says he truly loves Koharu (`[s021:p0673]`), asks for another chance (`V09 [s035:p0299]`), and accepts her decision without bargaining (`V09 [s037:p0026]`–`[s037:p0038]`). Yanami's unanswered question at `V09 [s029:p0425]` voices a passive variant (waiting for Koharu to give up on him); it is her challenge, not evidence that he wanted out. |
| **"Passive sidekick with no backbone"** | 「ごめんね、今回は勝ちにいかせてもらうよ」 (`V08 [s031:p0249]`); a pointed campaign speech (`V08 [s033:p0024]`–`[s033:p0037]`); the Ayame exchange (`V09 [s029:p0197]`–`[s029:p0214]`). |
| **"Oblivious nice guy who misses subtext"** | He reads a staged arrangement (`V09 [s021:p0802]`–`[s021:p0804]`) and Koharu's message in leaving home (`V09 [s029:p0361]`); in `V08 s042` he senses risky topics and holds back. He does not diagnose a device or a plan (RC-ADJ-B15-01). |
| **"Cool covert operator"** | One scene of veiled pressure, followed by sympathy (`V09 [s029:p0235]`–`[s029:p0237]`); his source is unnamed and no network is shown (`[s029:p0241]`). |

### 9.2 Distance Discipline (`D0`–`D3`) & `D3` Scenario Contract

| Distance Band | Meaning & Permitted Model Claim | Confidence Ceiling |
| :--- | :--- | :--- |
| **`D0`** | A situation attested in `V04`–`BW_V09` (retrieval and causal explanation only, never claimed as prediction). | As high as the route allows (`DS`/`DB`/`NI`) |
| **`D1`** | A close variation of an observed situation at `Sakurai Hiroto@BW_V09` with one changed parameter (another council mishap under Tiara; another class lunch with Nukumizu and Ayano). | `MODERATE` for `CANDIDATE_POLICY` rules; `LOW`–`MODERATE` for `OBSERVED` rules |
| **`D2`** | A new situation in the same school and town at the same state, without breaching §4.2 (a council budget discussion with Tiara and Riko; a class dispute). | `LOW`–`MODERATE` |
| **`D3`** | Counterfactual, altered timeline, adult or post-graduation setting. The user must declare as external assumptions (1) age and chronology, (2) institutional and economic setting, (3) which relationship states hold, and (4) that the scenario is not source evidence. | `LOW`; label every output as a `D3` construct |

### 9.3 Mandatory Abstention Conditions (Negative Controls)

The model abstains, or gives bounded competing possibilities with no single confident prediction, whenever a prompt requires deciding:
1. **The `V09` hut night beyond the narrated acts** (§7.6), or what passes between them after the scene break at `V09 [s035:p0209]` beyond what the text narrates (D-04/D-04a).
2. **Anything between Sakurai and Hibari after the veranda scene break at `V09 [s039:p0033]` beyond what the text narrates** (D-04). Later narrated material (`V09 [s039:p0036]`, `V09 [s040]`, the `BW_V09` bonus story) is used only as narrated, under the same content boundary.
3. **Whether the childhood transfer was carried out.** It was ordered (`V09 [s037:p0094]`, `[s037:p0096]`); the outcome is never stated (RC-ADJ-B04-05); later details are compatible with its not having happened (`V09 [s021:p0562]`–`[s021:p0563]`; `V06 [s033:p0049]`).
4. **The order of the childhood events, the content of Koharu's cut-off remark** (`V09 [s030:p0023]`), and how the fathers learned of the night (RC-ADJ-B04-01; RC-ADJ-B05-02; RC-ADJ-B17-03).
5. **The identity of his informant** (`V09 [s029:p0241]`).
6. **The strap's provenance** (`V09 [s042:p0035]`–`[s042:p0037]`; `[s021:p0346]`–`[s021:p0347]`; `[s037:p0063]`–`[s037:p0066]`).
7. **His home life and relations with his parents after the crisis.**
8. **His university and field.** The plan is stated (university, then a return to Toyohashi, `V09 [s037:p0236]`); the institution and field are not.
9. **Any future with Hibari or Koharu after `V09`.**
10. **His inner states in `V04`–`V07`.** No passage renders them.
11. **The motive for his junior-high request and for running in the election.** Rivals are listed (§3.1, `SH-R05`); the text settles neither.
12. **Performed voice.** Outside the medium.
13. **Any sexual or intimate characterisation of Sakurai or other minors** (D-04/D-04a; D-07).

---

## 10. Known Limits (`EVIDENCE-BACKED LIMITATION` vs. `EVIDENCE GAP`)

| Limit Type | Domain / Item | Source Grounding & Operational Consequence |
| :--- | :--- | :--- |
| **`EVIDENCE-BACKED LIMITATION`** | **Serious talk with Koharu while the collision lasted** | Before the breakup he deflected and postponed serious talk because he feared she would raise a breakup (`V09 [s021:p0661]`–`[s021:p0664]`; `V08 [s020:p0044]`–`[s020:p0048]`; `V09 [s029:p0379]`, `[s029:p0406]`). The limitation is state-indexed (`S2`–`S3`) and was broken by his own attempt to recommit (`V09 [s035:p0291]`–`[s035:p0299]`) and closed by her decision. It is not an inability to end a relationship. |
| **`EVIDENCE-BACKED LIMITATION`** | **Raising his voice under caretaker strain** | Across repeated mishaps the strain shows physically, not vocally (`V04 [s014:p0090]`–`[s014:p0098]`; `V05 [s001:p1441]`–`[s001:p1445]`; `V06 [s033:p0021]`–`[s033:p0032]`). |
| **`EVIDENCE-BACKED LIMITATION`** | **Crowd comfort** | He skips meetings, citing 人前が苦手 (`V04 [s014:p0084]`), and speaks on the podium when the role requires (`V08 [s033:p0015]`–`[s033:p0037]`). |
| **`EVIDENCE-BACKED LIMITATION`** | **Dialect and rough self-reference** | No distinctive East Mikawa dialect (RC-ADJ-B18-04); 僕 throughout, 私 in formal address. |
| **`EVIDENCE GAP`** | **Inner states before `V08`** | No focal passage in `V04`–`V07`; the `V05` intermission is an outside view. |
| **`EVIDENCE GAP`** | **Why he ran for president** | He gives surprise at his own persistence and self-opacity (`V08 [s023:p0064]`–`[s023:p0066]`), not a reason. Version 1.0's "zero status-seeking" limitation is reframed: standing is not his stated reason (`V08 [s020:p0021]`), but no scene tests an offer of standing for its own sake. |
| **`EVIDENCE GAP`** | **Between them after `V09 [s039:p0033]`** | Not narrated; abstain. Later narrated scenes are used only as narrated. |
| **`EVIDENCE GAP`** | **The informant** | Unnamed (`V09 [s029:p0241]`). |
| **`EVIDENCE GAP`** | **Parents after the crisis** | His father appears only in the childhood crisis (`V09 s030`, `s035`, `s037`); a remark about his mother is reported once (`V08_5 [s042:p0009]`). |
| **`EVIDENCE GAP`** | **University institution and field** | His plan is stated (`V09 [s037:p0236]`); only the institution and field are missing. His class rank and track are not stated. |
| **`EVIDENCE GAP`** | **Post-breakup contact with Koharu; council action on the 同好会 rules** | Not on the page by the boundary; `MK-PRED-0040` and `MK-PRED-0037` remain OPEN (RC-ADJ-B12-02). |
| **`EVIDENCE GAP`** | **Performed voice** | Outside `NOVEL` continuity. |

---

## 11. Evaluator Crosswalk & Scenario Coverage and Limits

> No capability tier, dimension or scenario grade, readiness label or numeric figure is assigned or implied in this section.

### 11.1 12-Dimension Evaluator Crosswalk (where addressed)

| Evaluator Dimension | Model Section(s) | Coverage and Bounds, in Plain Words |
| :--- | :--- | :--- |
| **`PSYCHOLOGICAL_MODEL`** | §3.1, §4, §5 | Built from outside views (`V04`–`V07`) and his own focal passages in `V08` and `V09`. Motives for the junior-high request and the candidacy stay open. |
| **`LONGITUDINAL_STATE`** | §3.2 | `S0` is disclosed, not lived on the page; `S1`–`S4` are present-time. The order of some `S0` events is unresolved. No calendar years. |
| **`VOICE_REGISTER`** | §8 | Register by addressee and situation; 私 only in formal address; no dialect; written register only. |
| **`MUNDANE_BEHAVIOR`** | §7.1, `SH-R01` | Cooking, council tea and clean-up, the camp, class lunches. Few scenes outside school. |
| **`RELATIONSHIP_CONDITIONING`** | §6 | Ten directed rows; his parents, Yanami and Riko are thinly evidenced. |
| **`INTERIORITY`** | §1.2, §4.2 | Focal access in `V08 s020`, `s042` and many `V09` sections (RC-ADJ-B21-05); none before `V08`. Access limits for Nukumizu and for Sakurai himself are listed. |
| **`CONFLICT_BEHAVIOR`** | §7.2, `SH-R01`, `SH-R03`, `SH-R08`, `SH-R09`, `SH-R11` | Mishaps, a fair contest, one outsider scene, one staged arrangement, the collision and its end. No family confrontation after childhood. |
| **`ETHICAL_DELIBERATION`** | §7.3, `SH-R04`, `SH-R10` | The junior-high choice; restraint; recognition of a junior's integrity; deception answered by deception. |
| **`HUMOR_PLAY`** | §7.4, `SH-R06` | Dry, timed understatement, mostly with Nukumizu. |
| **`SOURCE_COMPLETENESS`** | §1.1, §2, §10 | All admitted units searched for his presence; illustration lane not re-inspected. |
| **`NEGATIVE_EVIDENCE`** | §5 falsifiers, §8.5, §9, §10 | Limits separated from gaps; eleven voice traps. |
| **`TEMPORAL_SPECIFICITY`** | §3.2, §4.2 | Target state pinned to the `V09` epilogue; earlier states indexed; the `BW_V09` story's placement left open. |

### 11.2 Scenario Coverage and Limits

| Scenario Type | What the Evidence Covers | Main Limits |
| :--- | :--- | :--- |
| **`DIALOGUE`** | Many lines across the registers of §8.2, with addressee-dependent choice. | Written register only; check §4.2 before every line; never voice `NI`. |
| **`CROSS_SCENARIO`** | Dispositions (§3.1) separated from states (§3.2). | `D3` only under the contract in §9.2. |
| **`MUNDANE_SOCIAL`** | Cooking, council routine, the camp, class lunches, the wrap party. | Few scenes outside school; early scenes are outside views. |
| **`ETHICAL_DELIBERATION`** | The junior-high choice, restraint, the election, the Ayame visit, the deception relay. | Each is one or two scenes. |
| **`ROMANCE_RELATIONSHIP`** | The `V08_5`–`V09` arc as narrated, to the break at `V09 [s039:p0033]`, with disclosed childhood scenes. | Abstain on the hut night beyond the narrated acts and on what passes between them after the break (D-04). |
| **`PROFESSIONAL_CONTEXT`** (council office) | Treasurer, candidate, vice-president. | Vice-presidential work is shown once, in an inter-school liaison visit (`V09 [s029:p0116]`, `[s029:p0124]`, `[s029:p0151]`), and in one `BW_V09` line (`BW_V09 [s002:p0212]`); otherwise it is reported. Adult work is untested. |

---

## 12. Model Provenance & Authoritative Links

- **Governing specifications:** [`MAKEINE_CHARACTER_RECONSTRUCTION_SPEC.md`](../framework/MAKEINE_CHARACTER_RECONSTRUCTION_SPEC.md) · [`GENERIC_CHARACTER_RECONSTRUCTION_METHOD.md`](../../../governance/analytical-methods/GENERIC_CHARACTER_RECONSTRUCTION_METHOD.md) · [`MAKEINE_SYNTHESIS_ARCHITECTURE.md`](../framework/MAKEINE_SYNTHESIS_ARCHITECTURE.md)
- **Literary authority:** [`MAKEINE_SAKURAI_HIROTO_NOVEL_V09_CHARACTER_MONOGRAPH.md`](../characters/sakurai-hiroto/MAKEINE_SAKURAI_HIROTO_NOVEL_V09_CHARACTER_MONOGRAPH.md) (version 2.0)
- **Predecessor (preserved, superseded):** [`MAKEINE_SAKURAI_HIROTO_NOVEL_V09_RECONSTRUCTION_MODEL.md`](MAKEINE_SAKURAI_HIROTO_NOVEL_V09_RECONSTRUCTION_MODEL.md) and its version 1.0 validation record [`MAKEINE_SAKURAI_HIROTO_NOVEL_V09_VALIDATION_RECORD.md`](MAKEINE_SAKURAI_HIROTO_NOVEL_V09_VALIDATION_RECORD.md)
- **Validation record for this version:** [`MAKEINE_SAKURAI_HIROTO_NOVEL_V09_VALIDATION_RECORD_V2.md`](MAKEINE_SAKURAI_HIROTO_NOVEL_V09_VALIDATION_RECORD_V2.md) (fresh validator; conclusion `PASS_WITH_BOUND`; bound: retrospective evidence only; `D0`–`D1` in school, class, council and friendship settings with Nukumizu, Hibari, Ayano and Tiara and in the `S3` collision as narrated; `D2`–`D3` not established; full bound in §0)
- **Frozen ledgers (`MK-NOVEL-RUN-01`):** [`MAKEINE_CHARACTER_STATE_LEDGER.md`](../ledgers/MAKEINE_CHARACTER_STATE_LEDGER.md) · [`MAKEINE_RELATIONSHIP_LEDGER.md`](../ledgers/MAKEINE_RELATIONSHIP_LEDGER.md) · [`MAKEINE_NARRATIVE_AND_LANGUAGE_LEDGER.md`](../ledgers/MAKEINE_NARRATIVE_AND_LANGUAGE_LEDGER.md) · [`MAKEINE_CLAIM_AND_DISCLOSURE_LEDGER.md`](../ledgers/MAKEINE_CLAIM_AND_DISCLOSURE_LEDGER.md) · [`MAKEINE_EVIDENCE_LOCATOR_INDEX.md`](../ledgers/MAKEINE_EVIDENCE_LOCATOR_INDEX.md)
- **Deep readings:** [`MAKEINE_V04_DEEP_READING.md`](../readings/novel/MAKEINE_V04_DEEP_READING.md) · [`MAKEINE_V05_DEEP_READING.md`](../readings/novel/MAKEINE_V05_DEEP_READING.md) · [`MAKEINE_V06_DEEP_READING.md`](../readings/novel/MAKEINE_V06_DEEP_READING.md) · [`MAKEINE_SSS_DEEP_READING.md`](../readings/novel/MAKEINE_SSS_DEEP_READING.md) · [`MAKEINE_V07_DEEP_READING.md`](../readings/novel/MAKEINE_V07_DEEP_READING.md) · [`MAKEINE_V08_DEEP_READING.md`](../readings/novel/MAKEINE_V08_DEEP_READING.md) · [`MAKEINE_V08_5_DEEP_READING.md`](../readings/novel/MAKEINE_V08_5_DEEP_READING.md) · [`MAKEINE_BW_ARTWORKS_DEEP_READING.md`](../readings/novel/MAKEINE_BW_ARTWORKS_DEEP_READING.md) · [`MAKEINE_V09_DEEP_READING.md`](../readings/novel/MAKEINE_V09_DEEP_READING.md) · [`MAKEINE_BW_V09_DEEP_READING.md`](../readings/novel/MAKEINE_BW_V09_DEEP_READING.md)
- **Reconciliation record:** `audits/MAKEINE_PR777_RECONCILIATION/` (adjudication freeze, downstream impact, qualification decisions; RC-ADJ IDs as cited)

---

## 13. Reconstruction model revision record (MAKEINE-NOVEL-RECONCILIATION-01)

**Scope.** This revision rebuilds the Sakurai Hiroto model on the version 2.0 monograph and on every reconciliation adjudication indexed to this model or found by a subject search of the freeze. The indexed records are RC-ADJ-B01-04, B04-01 (DOWNGRADE), B04-02 (REJECT), B04-03, B04-05 (REJECT), B05-01, B05-02, B05-03, B15-01 (DOWNGRADE), B15-06, B17-03, B18-08, B21-05 and B22-03 (with its post-freeze correction). The subject search added RC-ADJ-B04-04, B04-07, B04-08, B05-04, B10-06, B12-02, B13-02, B14-05, B15-08, B17-05, B18-04, B18-06 (with its post-freeze correction), B19-09, B20-08 and B22-06. It also corrects, at source, the version 1.0 reading of `V09 [s021:p0664]` and every rule, support line and example that depended on it, and applies the content boundary (D-04, D-04a, D-07, D-08). Every new or changed anchor was checked in the reading copies; locators were converted with the reconciliation tools.

**Rule status counts (version 1.0 → version 2.0):** `CANDIDATE_POLICY` 7 → 5; `OBSERVED` 3 → 6; `PROMOTED_POLICY` 0 → 0. Rules: 10 → 11 (one added, none removed).

| # | Rule / section | v1.0 formulation (brief) | Transition | v2.0 formulation (brief) | Basis |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | Front matter; notice; new §0 | v1.0 run authority; zero-grading notice; no validation statement | REVISE | v2.0; reconciliation generation; `supersedes` the predecessor; validation in a separate fresh-validator record (conclusion `PASS_WITH_BOUND`; bound in §0); coverage, limits and abstention in plain words | D-02; RC-ADJ-B20-08; qualification decision |
| 2 | `temporal_boundary`; §1.1; §3.2; §9–§11 | Calendar years and dates (2016–2021, a weekday date for the fireworks); "4.5 years" of divided sincerity or avoidance | REVISE | School years and seasons; no calendar year; the year counts removed | RC-ADJ-B19-09 |
| 3 | `inspection_lanes`; `excluded_evidence` | Prose and image lanes | REVISE | Prose lane only; no illustration observation relied on; reconciliation exclusions and D-04 added | AUTHOR_BRIEF §3; D-04/D-04a |
| 4 | §1.1 | "Sasayuri Middle School alumnus"; ten active units including `SSS`; a "mutual" spoken confession | REVISE | Same middle school as Hibari by Nukumizu's report, school unnamed for him; prose presence in seven units, name-only mentions in `SSS`, `BW_ARTWORKS`, `BW_V09`; her declaration quoted, his reply unquoted and strongly implied | `V06 [s033:p0049]`; `SSS [s085:p0042]`; rc_find; RC-ADJ-B05-01 |
| 5 | §1.2 | Interiority windows without a channel map; p0664 treated as `NI` | REVISE | Focal access per RC-ADJ-B21-05; `V05` intermission an outside view; channel rules for `s042` and the veranda; p0664 is speech | RC-ADJ-B21-05; RC-ADJ-B05-01; RC-ADJ-B05-03; `V09 [s021:p0664]` |
| 6 | §2 | Qualification `COMPLETE_AT_BOUNDARY`; slips `#35`, `#41` | REVISE | `QUALIFIED_MONOGRAPH`; `REASSESS_AFTER_REVISION` until acceptance (since accepted; ledger state now `COMPLETE_AT_BOUNDARY`); reconciliation row; two slips not re-verified and not carried | D-05; qualification decision |
| 7 | §3.1 | Shielding the Literature Club; rescuing camp dinners; "4.5-year" divided sincerity; joining the council "strictly" for Hibari; "weaponized" intel | REVISE | Offers to speak to Tiara; calms a panic at the camp; rivals for the junior-high motive kept open; his stated reason to Koharu (Hibari cannot cope alone); one scene of veiled pressure; new item on the ordinary self | `V04 [s016:p0284]`; `V06 [s033:p0021]`–`[s033:p0032]`; `V09 [s021:p0544]`–`[s021:p0547]`; monograph §13.2 |
| 8 | §3.2 `S0` | Calendar-dated backstory; father as a normally gentle `婿`; a transfer "out of" the area | REVISE / REJECT (components) | Undated; transfer and a room at the grandfather's flat; he denies being a 婿; outcome unstated; Koharu's remark: content not narrated, order unestablished | RC-ADJ-B04-05; RC-ADJ-B04-01; `V09 [s037:p0094]`–`[s037:p0101]`; `V09 [s030:p0023]` |
| 9 | §3.2 `S3` | "Dreads breakup"; refuses Koharu's ultimatum | REVISE | Fear that Koharu would raise a breakup; asks for time; asks to keep watching over Hibari | Source check `V09 [s021:p0661]`–`[s021:p0671]`; `[s029:p0379]`, `[s029:p0406]` |
| 10 | §3.2 `S4` | Begins at the headbutt; "4.5-year avoidance broken"; mutual confession; 肩の荷 framed as Hibari's | REVISE | Begins at Koharu's decision; plan told to Hibari; channel per RC-ADJ-B05-01; 肩の荷 is his joke | `V09 [s035:p0382]`; RC-ADJ-B05-01; `V08 [s020:p0041]` |
| 11 | §3.3 | 今度は僕の番 as the label of a "protective deterrence delta" | REJECT (component) | Delta renamed "veiled pressure in polite form", anchored to `V09 [s029:p0197]`–`[s029:p0214]` with sympathy | RC-ADJ-B04-02 |
| 12 | §4.1 item 3 | "Historically paralyzed by fear of inflicting pain" (p0664) | REJECT (component) → rewritten | Fear of Koharu raising a breakup now sits under item 2; item 3 is restraint in speech | Source check `V09 [s021:p0664]`, `[s021:p0670]`–`[s021:p0671]` |
| 13 | §4.1 item 1 | "Committing his adulthood to remaining in Toyohashi" | REVISE | University, then a return; told to Hibari first | RC-ADJ-B04-03; `V09 [s037:p0228]`, `[s037:p0236]` |
| 14 | §4.2 | "Epistemic seal" listing items not verifiable in the source, and one item not carried forward (D-04a); detection of "surveillance hardware" | REVISE / REJECT (components) | Verified access constraints only; no device detection; Nukumizu's surmise, 介錯 and Yanami's broken-off sentence attributed correctly | RC-ADJ-B15-01; RC-ADJ-B04-04; RC-ADJ-B01-04; D-07 |
| 15 | **SH-R01** | Hot-pot "rescue"; shielding the Literature Club; `BW_V09` wording not carried forward (D-04a); `HIGH` | REVISE + DOWNGRADE (confidence) | Calming a panic at the camp; offering to speak to Tiara; the `BW_V09` commotion stated neutrally; override re-qualified (SH-R03 is not malice-only); `MODERATE` | `V06 [s033:p0021]`–`[s033:p0032]`; `BW_V09 [s002:p0212]`; D-07; RC-ADJ-B04-02 |
| 16 | **SH-R02** | Calls to Hibari; vow to remain in Toyohashi; "refusing" Koharu's ultimatum; release anchored on `V09 [s040:p0081]`; `HIGH` | REVISE + DOWNGRADE (confidence) | Calls go to Nukumizu; university then return; he asks for time; release anchored on his own lines (`V09 [s040:p0081]` is Hibari's line to Nukumizu); `MODERATE` | `V07 [s025:p0763]`–`[s025:p0766]`; RC-ADJ-B04-03; `V09 [s029:p0406]`, `[s037:p0244]`–`[s037:p0247]`, `[s040:p0081]` |
| 17 | **SH-R03** | "Surgical backchannel deterrence against malicious outsiders"; 今度は僕の番 as reflective relish rhymed with Hibari | REJECT (component) + REVISE | "Veiled polite deterrence, then sympathy", re-anchored to `V09 [s029:p0197]`–`[s029:p0214]`, qualified by `[s029:p0235]`–`[s029:p0237]`; alternative rewritten; 今度は僕の番 moved to SH-R11 as deception | RC-ADJ-B04-02; `V09 [s029:p0178]`–`[s029:p0256]`, `[s029:p0389]` |
| 18 | **SH-R04** | "Strategic obtuseness"; real-time deduction of a hidden device | DOWNGRADE (claims) + REVISE | Noticing, starting to speak and holding back; topic changes by intuition; thoughts unstated; any device the reader's inference; matchmaking restraint added | RC-ADJ-B15-01; `V08 [s042:p0013]`–`[s042:p0053]` |
| 19 | **SH-R05** | Reluctant candidacy; "zero status-seeking" as an evidence-backed limitation; 肩の荷 as Hibari's moment; `HIGH` | REVISE + DOWNGRADE (confidence) | Determined once committed; 私 in the speech; pointed but honest; gracious concession; vice-presidency reported; motive unstated; 肩の荷 is his joke; `MODERATE` | `V08 [s031:p0249]`, `[s033:p0015]`–`[s033:p0040]`, `[s020:p0041]`, `[s036:p0039]`–`[s036:p0041]`; RC-ADJ-B10-06 |
| 20 | **SH-R06** | `SSS` scene as support; "concealed Koharu's existence" | REVISE | `SSS` removed (he is not present); his own words that it was not concealment | `SSS [s085:p0042]`; `V08_5 [s033:p0064]` |
| 21 | **SH-R07** | `CANDIDATE_POLICY` / `HIGH`; the vice-captain's line quoted, not carried forward (D-07 §5); "accurate read" of Yanami's motive | DOWNGRADE + REVISE | `OBSERVED` / `MODERATE` (one scene); invitation not quoted; he explains attention away; he says he does not understand Yanami's reason | D-07 §5; `V08 [s013:p0186]`–`[s013:p0225]`; `V08_5 [s033:p0023]`–`[s033:p0024]`; RC-ADJ-B17-05 |
| 22 | **SH-R08** | Trigger "aversion to initiating painful personal ruptures"; "NI dread of breakup" at p0664; `HIGH` | REJECT (component) → rewritten; DOWNGRADE (confidence) | Trigger is fear of losing Koharu (she might raise a breakup); p0664 is speech; recommit attempt and resolve added as counterevidence; ごめん is said to Hibari; the call is one Hibari takes to be Koharu's; `MODERATE`; state-indexed | Source check `V09 [s021:p0661]`–`[s021:p0675]`; `V09 [s035:p0291]`–`[s035:p0299]`; `V08 [s020:p0044]`–`[s020:p0048]`; `V08_5 [s042:p0023]` |
| 23 | **SH-R09** | Counterevidence "he hesitated to sever ties himself (p0664)"; prerequisite "struggled to initiate this step himself" | REJECT (component) → rewritten | He feared she would raise a breakup and had just asked for another chance; acceptance lines added; alternative weakened by the recommit attempt | Source check `V09 [s021:p0664]`; `V09 [s035:p0299]`; `[s037:p0026]`–`[s037:p0038]` |
| 24 | **SH-R10** | Two legs (Tiara; Nukumizu helping Hibari's 区切り); `CANDIDATE_POLICY` / `HIGH` | DOWNGRADE + REJECT (component) | `OBSERVED` / `MODERATE`; one person (Tiara) with the hesitant explanation; the 区切り leg removed as a misreading | Source check `V06 [s033:p0051]`–`[s033:p0064]`; `V08 [s037:p0282]`–`[s037:p0287]` |
| 25 | **SH-R11** (new) | — | STRENGTHEN (new rule) | Confirming question, firm action, restraint in speech, self-located anger, then a reciprocal deception to get a talk | RC-ADJ-B04-08; RC-ADJ-B04-02; `V09 [s021:p0784]`–`[s021:p0843]`; `[s029:p0256]`, `[s029:p0352]` |
| 26 | §6 | Calls and bentos as Hibari-directed conduct framed as triangulation; father as `婿`; Yanami's motive "grasped"; the vice-captain's line quoted; `BW_V09` and Cooking Club wording not carried forward (D-04a) | REVISE / REJECT (components) | Rows corrected per the monograph; fathers deferred; Tiara's given-name objection selective; D-07 wording | RC-ADJ-B04-05; RC-ADJ-B13-02; RC-ADJ-B14-05; RC-ADJ-B22-03; RC-ADJ-B17-05; D-07 |
| 27 | §7.1 | "6:30 AM across 17 days"; unverified place names; an unverified festival detail | REVISE / REJECT (components) | Stopwatch duty as narrated; unverified details removed | Source check `V06 [s024:p0405]`–`[s024:p0406]`; D-07 |
| 28 | §7.2–§7.3 | "Icy, surgical leverage"; loyalty-collision avoidance "2017–Jul 2021" | REVISE | Conflict families per the revised rules; undated | RC-ADJ-B04-02; RC-ADJ-B19-09 |
| 29 | §7.4 | "First non-Kazuhiko male speaker" of the catchphrase | REVISE | The only male speaker besides Nukumizu among eleven speakers | RC-ADJ-B18-06 (with its post-freeze correction) |
| 30 | §7.6 | Uniform-scene and hut-night wording, not carried forward (D-04a); "mutual confession" | REVISE | Narrated acts with locators, who believes what, and the scene breaks | D-04/D-04a; D-07; RC-ADJ-B05-02; RC-ADJ-B17-03; RC-ADJ-B05-01 |
| 31 | §8.2 | No 私; the soliloquy treated as interior; dialect count from a v1.0 ledger row | REVISE | 私 in formal address; soliloquy is speech heard by no one; dialect per RC-ADJ-B18-04 | `V08 [s033:p0018]`; RC-ADJ-B05-03; RC-ADJ-B18-04 |
| 32 | §8.3 | まだも as a late-corpus idiolect in his scenes; Tiara's "iron" given-name wall | REVISE | まだも an authorial narrative habit, never in dialogue; objection selective | RC-ADJ-B18-08; RC-ADJ-B22-03 |
| 33 | §8.5 | Trap 2 on the "iron wall"; trap 8 resting on `V09 [s040:p0081]` | REVISE + ADD | Traps 2 and 10 re-anchored; traps 7 (breakup), 8 (今度は僕の番), 9 (junior-high thought) and 11 (D-07) added | RC-ADJ-B22-03; RC-ADJ-B04-02; RC-ADJ-B05-03; RC-ADJ-B04-03 |
| 34 | §9.1 | Rebuttals resting on "4.5 years", device detection and covert intel | REVISE + ADD | Rebuttals re-anchored; new rows for the "wanted out" and "covert operator" decoys | RC-ADJ-B15-01; RC-ADJ-B04-02; source check `V09 [s021:p0670]` |
| 35 | §9.3 | Overnight abstention quoting the veranda lines; no transfer, order or motive abstentions | REVISE + ADD | Abstentions 1, 3, 4, 10, 11 and 13 added; D-04 phrasing | D-04; RC-ADJ-B04-05; RC-ADJ-B04-01; RC-ADJ-B21-05 |
| 36 | §10 | "Self-initiated romantic confrontation" limitation; "intrinsic ambition" limitation; university path a gap beyond "remaining in Toyohashi" | REVISE | Limitation rewritten as state-indexed deferral driven by fear of a breakup raised by Koharu; ambition reframed as a gap; only institution and field missing | Source check `V09 [s021:p0664]`; RC-ADJ-B04-03 |
| 37 | §11 | Counts and claims resting on rows above; "Scenario-Readiness" heading | REVISE | Plain coverage and limits; no labels | AUTHOR_BRIEF §2 rule 8; RC-ADJ-B20-08 |
| 38 | §12 | Links to the v1.0 monograph status | REVISE | v2.0 monograph; preserved predecessor; V2 validation record (`PASS_WITH_BOUND`); reconciliation record | D-02 |
| 39 | §7.6; §13 | — | REVISE | Content-boundary sweep (D-07/D-08) applied 2026-12-06: 3 edits | D-04; D-04a; D-07 |
| 40 | §2; §3.2 `S0`; `SH-R04`; §7.6; §13 row 6 | — | REVISE | Phase VI audit corrections (VI-A8) applied 2026-12-06: 1 applied, 1 adapted, 0 dissents. The §7.6 hut-night wording follows coordinator sweep addendum 7 §1 (narrated acts by locator; her plea and the narration's phrase not quoted); addendum 7 §2 applied: 2 edits. Made after the version 2.0 validation record; not tested by it. Re-audit corrections (VI-R4 N4, N7) applied by the coordinator. Closing re-audit corrections (VI-R8) applied 2026-12-06: 1 applied. | VI-A8; D-05; D-04; D-04a; RC-ADJ-B05-02; coordinator sweep addendum 7 |

**Removed rules and removed rule formulations.** No rule ID was removed; one rule was added (`SH-R11`). The following version 1.0 formulations were removed and replaced: 今度は僕の番 as an anchor and as "reflective relish" in SH-R03 and the §3.3 delta (REJECT; RC-ADJ-B04-02); the dependent misreadings of `V09 [s021:p0664]` as a dread or avoidance of *initiating* a breakup, in §3.2 `S3`, §4.1 item 3, SH-R08 (trigger, state clause, alternative), SH-R09 (prerequisite, counterevidence), §7.2 and §10 (REJECT on source check); the "out of Toyohashi" exile and the 婿 characterisation of his father (REJECT; RC-ADJ-B04-05); the vow to "remain in Toyohashi" (REVISE; RC-ADJ-B04-03); detection of a listening device (DOWNGRADE; RC-ADJ-B15-01); nightly calls to Hibari (source check); the release anchored on Hibari's line `V09 [s040:p0081]` (misattribution); SH-R10's 区切り leg (source check); the `SSS` support line (he is not present); "concealed Koharu's existence" (his own account); and the "epistemic seal" items not verifiable in the source.

**Neutralised under D-04/D-04a and D-07.** Version 1.0 passages in §3.2 `S0`, §6, §7.1, §7.6, SH-R01, SH-R07, §9.3 and the `BW_V09` and Cooking Club rows are not carried forward under D-04a. The hut night is recorded only by the narrated acts, the characters' stated beliefs and the scene break; nothing after either scene break is characterised. The vice-captain's line is cited by locator only.

**Monograph–model disagreements.** None that changes a rule; the model now follows the monograph wherever version 1.0 diverged. Three narrower points are recorded. (1) The assignment brief called Sakurai's `V05` material focal. The `V05` intermission (`V05 [s001:p1305]`–`[s001:p1448]`) is third-person ensemble narration that refers to him as 桜井君 and renders no thought of his; this model treats it as an outside view, consistent with the monograph's statement that his interior is unrendered before `V08`. (2) The monograph quotes Hibari's veranda request (`V09 [s039:p0028]`); this model cites it by locator and paraphrase only, as a stricter application of D-07, not a disagreement on substance. (3) Version 1.0 read Hibari's 「なるようになった。これで私も、心置きなく旅立てる」 (`V09 [s040:p0081]`) as his release of her; it is Hibari's line to Nukumizu, and the model now anchors the release on his own lines (`V09 [s037:p0244]`–`[s037:p0247]`).

**FREEZE-DISSENT.** None.

**Unresolved items carried forward.** The `V09` hut night beyond the narrated acts and what passes between Sakurai and Hibari after `V09 [s039:p0033]` that the text does not narrate (D-04; abstention); the order of the childhood events, the content of Koharu's cut-off remark (`V09 [s030:p0023]`) and how the fathers learned of the night (RC-ADJ-B04-01; RC-ADJ-B05-02; RC-ADJ-B17-03); whether the transfer was carried out (`V09 [s037:p0094]`, `[s037:p0096]`; RC-ADJ-B04-05); the informant (`V09 [s029:p0241]`); the strap's provenance (`V09 [s042:p0035]`–`[s042:p0037]`; `[s037:p0063]`–`[s037:p0066]`); his motive for the junior-high request (`V09 [s042:p0039]`–`[s042:p0048]`) and for running (`V08 [s023:p0064]`–`[s023:p0066]`); Yanami's motive (RC-ADJ-B17-05); his university and field; the placement of the `BW_V09` bonus story relative to the `V09` climax; whether the omission of the post-afterword stories from the tables of contents carries meaning (the house pattern from `V04` on; RC-ADJ-B15-06); and `MK-PRED-0037` and `MK-PRED-0040` (OPEN; RC-ADJ-B12-02).

**Validation.** **Validation record for version 2.0:** `series/makeine/reconstruction/MAKEINE_SAKURAI_HIROTO_NOVEL_V09_VALIDATION_RECORD_V2.md`, written by a fresh validator. Its conclusion is `PASS_WITH_BOUND`. Its bound, stated in words in §0: retrospective evidence only; fit at `D0`–`D1` for school, class, council and friendship settings with Nukumizu, Hibari, Ayano and Tiara and for the `S3` Hibari–Koharu collision as narrated; `D2`–`D3` not established; single- or few-instance rules remain so; SH-R03 without specific information yields bounded alternatives; `S4` supported only by the cited scenes; manner under pressure from a close party may be more visibly affected than the register entries state; the veranda-night abstention as narrowed; D-04, D-04a, D-07 and D-08 throughout. The corrections made after the validation are listed below and are not covered by its frozen tests.

Version 1.0 is preserved unchanged at `series/makeine/reconstruction/MAKEINE_SAKURAI_HIROTO_NOVEL_V09_RECONSTRUCTION_MODEL.md` and in Git history (PR #777 head `68ec7f02`).

### Post-validation corrections (2026-12-06)

These corrections come from the version 2.0 validation record, `series/makeine/reconstruction/MAKEINE_SAKURAI_HIROTO_NOVEL_V09_VALIDATION_RECORD_V2.md` (its §7, defects D1 to D6, and its §8 bound). They were made after that record's test register was frozen, and the record's frozen tests do not cover them. Each proposed correction was checked in context in the source before it was applied. The version, the rule statuses (`CANDIDATE_POLICY` 5; `OBSERVED` 6; `PROMOTED_POLICY` 0) and the front matter are unchanged; `last_updated` stays 2026-12-06.

| # | Severity | Location | Transition | Change | Basis |
| :--- | :--- | :--- | :--- | :--- | :--- |
| P1 | MED | SH-R08 alternative explanation and supporting anchors | ADD | Yanami's unanswered question after Koharu walks out is recorded as a reading a character voices, not as evidence of what he wanted; he does not answer and hangs his head | D1, corrections 1–2; `V09 [s029:p0413]`–`[s029:p0429]` |
| P2 | MED | §9.1, "wanted out" row | ADD | Her question voices a passive variant; it is her challenge, not evidence that he wanted out | D1, correction 3; `V09 [s029:p0425]` |
| P3 | MED | §0 "When to abstain"; §9.3 item 2; §3.2 `S4`; §7.6; §10; §11.2; §13 unresolved items (consequential) | REVISE (scope narrowed) | The abstention covers only what passes between Sakurai and Hibari after `V09 [s039:p0033]` beyond what the text narrates; later narrated material is used only as narrated; D-04 still binds | D2, corrections 2–5; D-04 |
| P4 | MED | §9.3 item 1 | REVISE (consequential) | The hut-night abstention after `V09 [s035:p0209]` is narrowed in the same way, so it no longer bars the later narrated `V09` material | D2; D-04/D-04a |
| P5 | MED | Front matter `excluded_evidence` | REVISE | Applied by the coordinator as proposed (D2, correction 1): the clause now covers only what passes between Sakurai and Hibari after the break beyond what the text narrates | D2, correction 1 |
| P6 | LOW | §11.2 `PROFESSIONAL_CONTEXT`; §8.4; §7.5; SH-R05 counterevidence | REVISE + ADD | Vice-presidential work is shown once, in an inter-school liaison visit, including a formal self-introduction as vice-president; otherwise reported | D3; `V09 [s029:p0116]`, `[s029:p0124]`, `[s029:p0151]`; `BW_V09 [s002:p0212]` |
| P7 | LOW | SH-R01 supporting anchors, conditions, alternative explanation | ADD | Care for Nukumizu through his own cooking; with Hibari present and directing he carries out her requests; mild corrections that may not stop her, then apologies to those affected | D4; `V06 [s033:p0105]`–`[s033:p0107]`; `V07 [s025:p0170]`–`[s025:p0181]`, `[s025:p0218]`; `V09 [s017:p0239]`–`[s017:p0240]` |
| P8 | LOW | §3.3 delta; SH-R03 conditions | ADD | Veiled pressure only when he holds specific information; without it, bounded alternatives at `LOW` confidence in the same polite, quiet manner | D5 |
| P9 | LOW | SH-R09 supporting anchors and conditions | ADD (second sentence revised) | When Koharu walks out after he asks for time, he does not follow and says nothing; his plain statements of feeling are placed in source order | D6, correction 1; `V09 [s029:p0410]`–`[s029:p0426]`; VALIDATOR-DISSENT below |
| P10 | LOW | SH-R04 supporting anchors; status note | ADD | A hedged general answer and an aborted remark about Ayano's secret plan; status stays `OBSERVED` (one focal scene plus two outside views) | D6, correction 2; `V07 [s025:p0026]`; `V09 [s027:p0015]`–`[s027:p0018]` |
| P11 | LOW | SH-R08 supporting anchors | ADD | His own naming of his indecision | D6, correction 3; `V09 [s029:p0142]` |
| P12 | LOW | SH-R06 supporting anchors | ADD | Apology, concern for Koharu and self-reproach toward Nukumizu while Koharu stays at Nukumizu's home | D6, correction 4; `V09 [s029:p0108]`–`[s029:p0143]` |
| P13 | — | §0 and §12 validation statements; the §13 validation paragraph; revision-table rows 1 and 38 | REVISE | Each statement that validation of version 2.0 was pending is replaced by a pointer to the version 2.0 validation record, with its conclusion, `PASS_WITH_BOUND`, and its bound in words | Coordinator instruction |

**VALIDATOR-DISSENT D6 (correction 1, second sentence).** The proposed sentence says his plain statements of feeling "come only after the fireworks and Nukumizu's urging". The source contradicts it. Before the breakup he states his feeling plainly to Nukumizu in the bath (`V09 [s021:p0673]`) and to Koharu at the fireworks (`V09 [s035:p0291]`–`[s035:p0299]`). After the breakup his statement to Nukumizu (`V09 [s037:p0026]`–`[s037:p0038]`) comes before Nukumizu's urging (`[s037:p0056]`). The sentence was replaced with these facts in source order; the first sentence of the correction was applied as proposed.
