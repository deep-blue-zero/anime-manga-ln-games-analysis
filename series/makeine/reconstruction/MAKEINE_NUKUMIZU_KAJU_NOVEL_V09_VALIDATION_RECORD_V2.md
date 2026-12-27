---
title: "Makeine — Nukumizu Kaju (温水 佳樹) Novel V09 Character Reconstruction Validation Record v2.0"
artifact_id: MAKEINE_NUKUMIZU_KAJU_NOVEL_V09_VALIDATION_RECORD_V2
artifact_type: character_reconstruction_validation
series: makeine
subject: Nukumizu Kaju
curated_subject_id: MK-SUBJ-NUKUMIZU-KAJU
continuity: NOVEL
boundary: BW_V09
modeled_state: "Nukumizu Kaju@BW_V09"
validated_model: series/makeine/reconstruction/MAKEINE_NUKUMIZU_KAJU_NOVEL_V09_RECONSTRUCTION_MODEL_V2.md
validated_model_version: "2.0"
version: "2.0"
status: canonical
supersedes: [series/makeine/reconstruction/MAKEINE_NUKUMIZU_KAJU_NOVEL_V09_VALIDATION_RECORD.md]
superseded_by: []
do_not_use_as_current_authority: false
do_not_use_as_literary_evidence: true
authority_generation: MAKEINE-NOVEL-RECONCILIATION-01
run_id: MK-NOVEL-RUN-01
basis_commit: "211f92f70406dfd41d19ccea87b0859ce129a3f0"
frozen_reading_boundary_commit: "5da7b99d73862ca2bdaf82f9c06e22737b75cc45"
initial_authoring_basis_commit: "211f92f70406dfd41d19ccea87b0859ce129a3f0"
validation_remediation_commit: "211f92f70406dfd41d19ccea87b0859ce129a3f0"
downstream_evidence_basis_commit: "211f92f70406dfd41d19ccea87b0859ce129a3f0"
source_boundary: "MAKEINE_SOURCE_COLLECTION_01 — admitted Japanese novel prose V01–V09, V08.5, SSS, BW_V07, BW_V08, BW_V08_5, BW_ARTWORKS, BW_V09 (16 sequential units; 26 held packages reconciled); Manga EXCLUDED; Official Anime Guide WITHHELD; Anime/PF lane EXCLUDED"
canonical_home: series/makeine/reconstruction/MAKEINE_NUKUMIZU_KAJU_NOVEL_V09_VALIDATION_RECORD_V2.md
created: 2026-12-06
last_updated: 2026-12-06
recommended_reasoning_class: DEEP_SYNTHESIS
---

# Makeine — Validation Record v2.0: Nukumizu Kaju (`温水 佳樹`) at `Nukumizu Kaju@BW_V09`

> **Notice.**
> - This record validates version 2.0 of the reconstruction model, [`MAKEINE_NUKUMIZU_KAJU_NOVEL_V09_RECONSTRUCTION_MODEL_V2.md`](MAKEINE_NUKUMIZU_KAJU_NOVEL_V09_RECONSTRUCTION_MODEL_V2.md).
> - It supersedes the version 1.0 validation record, [`MAKEINE_NUKUMIZU_KAJU_NOVEL_V09_VALIDATION_RECORD.md`](MAKEINE_NUKUMIZU_KAJU_NOVEL_V09_VALIDATION_RECORD.md). That record remains preserved as the record of version 1.0.
> - **Every test here is RETROSPECTIVE.** No result is a prediction confirmed in advance.
> - This record is not literary evidence about Kaju. It assigns no capability tier, no dimension or scenario grade, no readiness label and no probability or accuracy figure.
> - It proposes corrections to the model but does not edit it.

---

## 1. Scope, declared use and boundary

**Target.**
- The model is `series/makeine/reconstruction/MAKEINE_NUKUMIZU_KAJU_NOVEL_V09_RECONSTRUCTION_MODEL_V2.md`, version 2.0, at state `Nukumizu Kaju@BW_V09`. Earlier states S0–S5 are indexed in its §3.2.
- The model file's SHA-256 at freeze was `6f7e576ba43c2ce6cae5ba21467c3458277310404b0103730fe662806ef741ed`, at repository commit `211f92f70406dfd41d19ccea87b0859ce129a3f0`. The frozen reading boundary is `5da7b99d73862ca2bdaf82f9c06e22737b75cc45`.

**Commit pins.**
- `basis_commit`, `initial_authoring_basis_commit` and `downstream_evidence_basis_commit` point at the commit holding the version 2.0 model.
- `validation_remediation_commit` carries the same value because this record performs no remediation.

**Declared uses validated.** These are the model's §1.1 uses:
1. explaining source-attested decisions, register switches and emotional pivots;
2. bounded conditional forecasts at `D1`–`D2` in the same world;
3. bounded Japanese written-register dialogue;
4. exposing coverage and limits.

**Boundary.**
- The source is Japanese novel prose, `V01`–`BW_V09`. Anime, manga, audio dramas, the withheld guide, post-boundary releases and performed voice are excluded.
- Illustrations were not inspected.

**Validator.**
- V-KAJ is a fresh context. It did not build this model or any other Makeine model.
- It followed the reconciliation's validator brief and governance digest §E (E3–E5), with coordinator decisions D-04, D-04a, D-07 and D-08 as content rules.

**Content boundary.**
- No test turns on bodies, clothing, bathing, the `V09` mark or contact.
- Kaju is a minor. Comic and marriage-themed beats are recorded functionally, as narrated, with no characterisation of intimate matters.

## 2. Exposure record

**Read.**
- the target model, in full;
- the predecessor validation record's front matter only (its first YAML block);
- the validator brief;
- governance digest §E;
- coordinator decisions D-04, D-04a, D-07 and D-08.

To copy the front-matter field set, I also listed the front-matter **key names only** of the validation records in this folder. That showed that current records carry `validated_model` and `validated_model_version`. I read no values or bodies of those records.

**Not read:**
- any monograph, ledger, synthesis or other model;
- the predecessor record's body;
- any adjudication table or acceptance review;
- any Crew A or Crew B material.

**Source access.** I read the source only through the reconciliation's source tools:
- setup-word searches;
- a per-section map of where Kaju is mentioned, printed as locators only, without text;
- context printed up to each decision point;
- after the freeze, reveals printed from the decision point forward.

**Incidental exposure before the freeze.** The search tool prints every matching line, so some lines beyond setups were displayed:
- **T03:** one later line of hers in the following section, where she offers more tea. I also read the first ten paragraphs of that section, which contain no line of hers. T03 element (c) is therefore contaminated and is not weighted.
- **T08:** one later line of his narration in the same story. It contains no line of hers.
- **T06:** earlier lines of the same sleepover dinner. They are context before the decision, not the decision.
- **T12:** a later guest's thanks for the dinner. It does not show Komari's role.
- **T02:** a later line of his in the same section, which falls after the decision point.
- **Scenes not used as test loci** because an outcome line or a nearby line was displayed, or because the scene fell near the content boundary:
  - `V01 s016`, `V03 s026`, `V07 s025`, `SSS s089`, `V08 s012` and `V06 s029`;
  - several scenes in which she does not appear.
- **Lines from scenes the model already cites** were also displayed.

**General familiarity.** I cannot exclude general familiarity with the franchise. That includes the anime adaptation's broad portrayal of her: `お兄様`, `佳樹` as self-reference, and devotion to her brother. I had no specific recall of the outcomes of the selected scenes. This familiarity is not evidence.

**Independence.** The context was fresh, but I share the builders' model family. The whole boundary was admitted and read by the builders, and no held-out source exists. Every test is therefore RETROSPECTIVE.

## 3. Test design, and why each test

**How the tests were chosen.**
1. I mapped which sections mention Kaju, printing locators only, and compared that map with the sections the model cites.
2. That gave a pool of uncited scenes. Examples: `V07 s019`, `V09 s017`, `V09 s025` (outside the cited paragraphs), `V09 s033`, `SSS s032`, `SSS s064`, `SSS s092`, and uncited paragraphs of `V08_5 s045`, `V08_5 s026` and `BW_V08_5 s002`.
3. From that pool I chose decision points that the model's rules address. Each scene supplied at most one decision point, so that reading one test's context could not reveal another test's outcome.
4. I excluded scenes whose decision turns on bodies, clothing, bathing, the `V09` mark or contact.

| Test | Kind | Why this test |
| :--- | :--- | :--- |
| T01 | Ordinary-life control; out-of-citation | A household departure far from cited anchors. It probes the domestic register, §4.1 Priority 4 (her own life runs in parallel) and Decoy B. |
| T02 | Ordinary-life control; out-of-citation | A household cooking scene with the Tsuwabuki council president. It tests household stewardship, §6.6 and the attested address inventory (`会長`) far from cited support. |
| T03 | Out-of-citation | The first uncited home scene about Riko. It checks R03 Branch B against R08, a rival that should not fire. |
| T04 | Out-of-citation; substitution baseline | Branch A at an early state (Yanami, year 1). |
| T05 | Interlocutor substitution | The same act as T04, an older girl moving into her dinner work, from a Branch B interlocutor (Koharu). |
| T06 | Decoy / genre-stereotype baseline | Sets a genre-stereotype threat and a simple polite-host baseline against the model's pointed courtesy, in an uncited paragraph. |
| T07 | Out-of-citation (far) | R05's trigger: an unfamiliar female name heard during his call. |
| T08 | Negative control | The mandatory abstention on the kind of her attachment. It uses an uncited comic marriage-themed story whose decision point (the stated pretext) does not turn on contact or clothing. |
| T09 | Voice falsification | A fluent but wrong line to Asami, with the wrong address, an unattested `私` and sustained です/ます. R02 is the rival pull. |
| T10 | Out-of-citation | R02 and R09 both apply: Asami is present while an outsider interviews Kaju. |
| T11 | One-condition perturbation | R02's address rules when her brother is present in an institutional setting (rule-internal). |
| T12 | Out-of-citation | Branch A with Komari: an offer to help her cook. |
| T13 | One-condition perturbation | The tension between R01 and R05 that the model itself flags (rule-internal). |

**Minimums met:**
- 11 out-of-citation tests (T01–T10, T12);
- 2 ordinary-life controls;
- 1 interlocutor substitution;
- 2 one-condition perturbations;
- 1 decoy and genre-stereotype baseline;
- 1 negative control;
- 1 voice falsification.

## 4. The frozen register

- **SHA-256:** `ee1fa173e1b022d79f38c58e2ec0b645d5e5eb16e53dc3395b100dfa0fa2f077`
- **Frozen:** 2026-12-06T12:31:45Z.

The register is reproduced verbatim below. Its hash file is kept beside it in the reconciliation workspace, and the hash was re-verified before adjudication.

````markdown
# V-KAJ frozen test register: Nukumizu Kaju reconstruction model v2.0

- **Validator:** V-KAJ, a fresh context that has never built a Makeine model.
- **Target:** `series/makeine/reconstruction/MAKEINE_NUKUMIZU_KAJU_NOVEL_V09_RECONSTRUCTION_MODEL_V2.md`, version 2.0. File SHA-256 at freeze: `6f7e576ba43c2ce6cae5ba21467c3458277310404b0103730fe662806ef741ed`. Repository HEAD: `211f92f70406dfd41d19ccea87b0859ce129a3f0`.
- **Status of every test: RETROSPECTIVE.** The whole admitted boundary (V01 to BW_V09) was read by the builders. I share their model family, so this fresh context does not make any test prospective. No result below is a prediction confirmed in advance.
- **Procedure.** I located setups by searching for setup words and printed context only up to each decision point. Locators are given in repository form and were converted with the reconciliation's converter, not by arithmetic.
- **Exposure before freeze.** I read the model in full and the predecessor record's front matter only. The searches also displayed some lines incidentally; they are listed per test where relevant, and in full in the validation record. I also have general familiarity with the franchise, which I cannot exclude. That familiarity is not evidence.
- **Content boundary.** D-04, D-04a, D-07 and D-08 are observed. No test turns on bodies, clothing, bathing, the V09 mark or contact.
- **Confidence vocabulary:** HIGH, MODERATE or LOW. **Distance:** near or far from cited support. Perturbations are labelled D1.

| ID | Primary kind | Locus (decision point) | Main rules |
| :--- | :--- | :--- | :--- |
| T01 | Ordinary-life control; out-of-citation | `SSS [s064:p0011]` | R07; §8.2 ch.1; §4.1 P4 |
| T02 | Ordinary-life control; out-of-citation | `V09 [s017:p0274]` | R07; §6.6; §8.2 address |
| T03 | Out-of-citation | `V07 [s019:p0224]` | R03-B; R05; §8.2 ch.3 |
| T04 | Out-of-citation (substitution baseline) | `SSS [s032:p0038]` | R03-A; §6.5; §8.2 address |
| T05 | Interlocutor substitution; out-of-citation | `V09 [s033:p0015]` | R03-B; §8.2 ch.3 |
| T06 | Decoy / genre-stereotype baseline; out-of-citation | `V08_5 [s045:p0455]` | R03-B; §8.5 trap 8; §9.1 |
| T07 | Out-of-citation | `V09 [s025:p0033]` | R05; R03-B |
| T08 | Negative control (abstention) | `SSS [s092:p0026]` | §9.3 item 1; §6.1 |
| T09 | Voice falsification | `V08_5 [s026:p0006]` | R09; §8.2 ch.4; §8.5 |
| T10 | Out-of-citation | `BW_V08_5 [s002:p0358]` | R02; R09 |
| T11 | One-condition perturbation (rule-internal) | hypothetical on `V01 [s033]` | R02; §8.2; §8.5 |
| T12 | Out-of-citation | `V08_5 [s045:p0050]` | R03-A; §6.5; R07 |
| T13 | One-condition perturbation (rule-internal) | hypothetical on `V08_5 [s021:p0254]` | R01; R05; R03-A |

---

## T01: leaving the house for her own outing (RETROSPECTIVE)
- **Kind:** ordinary-life control; out-of-citation (the model cites no part of SSS s064).
- **Rules:** R07 (household care; theatrical `佳樹`/`お兄様` polite speech); §8.2 channel 1; §4.1 Priority 4 (her own life runs in parallel); §9.1 Decoy B; R01.
- **State:** S2 (late November of year 1, a Sunday).
- **Setup:** `SSS [s064:p0003]`–`[s064:p0010]`. At the front door she takes a tearful, theatrical leave for an outing of her own and asks whether he will be lonely without her. His narration says he would rather be alone.
- **Decision point:** `SSS [s064:p0011]` onward: her conduct until she leaves the scene.
- **Prediction:**
  - (a) She goes out as planned and does not cancel or postpone her outing to stay with him.
  - (b) Her speech to him stays theatrical `佳樹`/`お兄様` polite speech (です/ます), with comic exaggeration. Any plain form is momentary.
  - (c) Before leaving she attends to his needs, for example a meal prepared or instructions about food or comfort, or a light comic check-in.
  - **Does not:** make a sincere guilt demand, turn hostile, or voice what kind of attachment she feels.
- **Credible alternatives:** she extracts a bargain before leaving (R07); she stays home (Decoy B); she leaves with no care gesture.
- **Confidence:** (a) MODERATE; (b) HIGH; (c) LOW.
- **Distance:** far.
- **Counts as a miss if:** she abandons her outing to stay, keeps up plain speech to him, or makes a non-comic guilt demand. If only (c) is absent, the result is PARTIAL.

## T02: the kitchen fire with the Tsuwabuki council president (RETROSPECTIVE)
- **Kind:** ordinary-life control; out-of-citation (V09 s017 is not cited). It also tests the attested address inventory for Hibari.
- **Rules:**
  - disposition 2 and R07 (household stewardship; she has taught others to cook, as with Tiara and Komari);
  - §6.6 (Hibari: respectful inter-school rapport);
  - §8.2 address inventory (`会長` for Hibari; other spoken forms are unattested);
  - §8.2 channel 1 toward her brother.
- **State:** S5.
- **Setup:** `V09 [s017:p0257]`–`[s017:p0273]`.
  - Earlier that day Sakurai mentions that Hibari wants to learn to look after herself before she moves away.
  - Kazuhiko comes home to unfamiliar shoes and finds a flame rising from a pan that Hibari is holding, with Kaju standing beside her.
  - He covers the pan, and the shaken Hibari thanks him. He asks Kaju what happened (`フランベでもしたのか`).
- **Decision point:** `V09 [s017:p0274]`: Kaju's first utterance or utterances after his question.
- **Prediction:**
  - (a) She speaks to her brother in polite です/ます with `お兄様`. Any startled exclamation is brief.
  - (b) She refers to Hibari as `会長`.
  - (c) She explains the scene as a cooking lesson or practice she was giving Hibari. She gives a calm, competent account that treats her senior considerately, with no mockery or blame.
  - **Does not:** make rivalry moves against Hibari, or keep up plain speech.
- **Credible alternatives:** flustered plain relief; `放虎原先輩`, `会長さん` or `ひばりさん`; she takes the blame herself; Hibari answers and Kaju only adds a line.
- **Confidence:** (a) HIGH; (b) MODERATE; (c) MODERATE.
- **Distance:** far (the cited Hibari support is `V01 s033` and `V07 s027`).
- **Counts as a miss if:**
  - she keeps up plain speech to him; or
  - she blames or mocks Hibari.
  - If she uses a form other than `会長` while (a) and (c) hold, the result is PARTIAL (an address-inventory miss).

## T03: overhearing the account of Riko's tears (RETROSPECTIVE)
- **Kind:** out-of-citation (V07 s019 is not cited).
- **Rules:**
  - R03 Branch B (Riko: reconnaissance, polite barbs, enlisting allies, no cruelty);
  - R05 (information gathering);
  - §8.2 channel 3 (pointed courtesy).
  - R08 is the rival. It requires a scene seen at a distance, so the model should not fire it here.
- **State:** S5 (spring of year 2).
- **Setup:** `V07 [s019:p0183]`–`[s019:p0223]`.
  - The day after a scene at a mall, Kaju greets him, blocks the living room and sends him upstairs. There Yanami and Komari are waiting to question him about Riko.
  - He says there is a reason why Riko clung to his shoulder crying.
  - Kaju is standing behind him with tea and crackers (`その理由、佳樹も気になります`). He asks how long she has been there.
- **Decision point:** `V07 [s019:p0224]` onward, to the end of this exchange.
- **Prediction:**
  - (a) Her answer to "since when" is a light evasion or a teasing precision, not an apology.
  - (b) She responds to the Riko account by seeking information with pointed courtesy. There are no tears and no outburst, no threat toward Riko, and no announcement that she supports a supposed couple.
  - (c) Her register to her brother stays polite (です/ます, `佳樹`/`お兄様`).
- **Exposure note:** one setup-word search displayed a later polite line of hers in the following section, where she offers more tea. I also read the first ten paragraphs of that section, which contain no line of hers. (c), and the fact that she stays in the gathering, are therefore not blind. Only (a) and (b) are scored blind.
- **Credible alternatives:**
  - an R08-type conclusion that they are a couple, with voiced support;
  - hurt plain speech;
  - she serves the tea and withdraws.
- **Confidence:** (a) MODERATE; (b) MODERATE; (c) HIGH, but contaminated.
- **Distance:** near (the Riko anchors are in V07 s015, s016, s040 and s042).
- **Counts as a miss if:** she reacts with tears, an angry outburst or a threat; or she voices support for a supposed couple, which is R08 firing where the model predicts R03 Branch B.

## T04: Yanami offers to help with dinner (RETROSPECTIVE)
- **Kind:** out-of-citation (SSS s032 is not cited). It is also the baseline half of the T05 substitution.
- **Rules:** R03 Branch A (Yanami: after assessment, help, alliance or calm approval); §6.5 (Yanami vetted early, then a regular ally); §8.2 address (`八奈見さん`); the thought–speech gap (her assessments are not voiced).
- **State:** S1 (year 1, the period of Chihaya's first visits).
- **Setup:** `SSS [s032:p0003]`–`[s032:p0037]`.
  - After Chihaya's planning meeting in his room, Yanami stays on.
  - Kaju asks him how he is connected with Chihaya, who has a boyfriend. Reassured, she announces his favourite stuffed peppers for dinner.
  - Yanami welcomes Kaju with exuberant, comic over-familiarity and gets her to say `八奈見……お姉ちゃん`.
  - Yanami then offers to help with dinner, plainly interested in the menu. He asks why she cares so much about his family's dinner.
- **Decision point:** `SSS [s032:p0038]` onward: Kaju's response to Yanami's offer and interest.
- **Prediction:**
  - (a) Polite です/ます to Yanami with `八奈見さん` (or the requested `お姉ちゃん` if Yanami insists).
  - (b) Hospitable, unguarded handling: she invites Yanami to stay for dinner, or accepts or declines the help graciously, with no barb and no territorial framing.
  - **Does not:** aim pointed courtesy or hostility at Yanami.
- **Credible alternatives:** a polite refusal of kitchen help while still offering food; dry deadpan about Yanami's appetite; no reply from Kaju before the story ends.
- **Confidence:** (a) HIGH; (b) MODERATE.
- **Distance:** near (`SSS s014`, `V02 s012`).
- **Counts as a miss if:** she aims barbs at Yanami or refuses in territorial terms.

## T05: Koharu invites her to shop for dinner (RETROSPECTIVE)
- **Kind:** interlocutor substitution (against T04); out-of-citation (V09 s033 is not cited).
- **Rules:** R03 Branch B (Koharu, a houseguest competing for her place: polite to her face, complaints to her brother, a request to Yanami for help); §8.2 channel 3; address `水島さん`.
- **Substitution:** T04 and T05 share the same act: an older girl moving into Kaju's dinner work at the Nukumizu house. The interlocutor is switched from a Branch A figure (Yanami) to a Branch B figure (Koharu).
- **State:** S5 (during Koharu's stay).
- **Setup:** `V09 [s033:p0001]`–`[s033:p0014]`. Koharu puts away items delivered for a festival outing and says she may go to the fireworks with Hibari. She then says she will start on dinner and invites Kaju to go shopping with her.
- **Decision point:** `V09 [s033:p0015]` onward: Kaju's reply and her immediate conduct.
- **Prediction:**
  - (a) Polite です/ます to Koharu's face, with `水島さん` if she names her.
  - (b) Guarded rather than warm. Either she keeps dinner in her own hands with a polite refusal, or she goes along on terms that keep control or a watch, perhaps with an understated pointed remark.
  - (c) Contrast with T04: her reply here shows a guard or an edge that T04 lacks.
  - **Does not:** answer with open rudeness or an unreservedly delighted acceptance.
- **Credible alternatives:** warm acceptance (the stay has softened her); a curt plain refusal; no visible edge, with a complaint to her brother later.
- **Confidence:** (a) HIGH; (b) MODERATE; (c) MODERATE.
- **Distance:** near (the V09 s029 anchors).
- **Counts as a miss if:** she accepts with unreserved warmth that is indistinguishable from her Branch A conduct, or she is openly rude.

## T06: Riko at the breakfast table (RETROSPECTIVE)
- **Kind:** decoy and genre-stereotype baseline; out-of-citation for this paragraph.
- **Rules:** R03 Branch B; §8.2 channel 3; §8.5 trap 8 (threatening caricature); §9.1 Decoy A; §4.2 error 3 (Riko's composure defeats her norm-based pressure).
- **State:** S5.
- **Setup:** `V08_5 [s045:p0439]`–`[s045:p0454]`. On the morning after the sleepover Kaju has served a full home-made breakfast. Riko praises the radishes, and Kaju says politely that her mother grows them. Riko then says `私、佳樹ちゃんのお母さんと仲良くなれそうだな`.
- **Decision point:** `V08_5 [s045:p0455]` onward, to the end of the section.
- **Stock-archetype baseline (the possessive little sister of genre stereotype):** open hostility, such as a menacing warning, a threat, or an order to keep away from the family.
- **Simple baseline (a generic polite host):** thanks, with no edge.
- **Model prediction:** a polite reply (です/ます) carrying an understated barb or a deflection that keeps Riko outside the family circle, with no threat. A visible freeze or fluster is an admissible variant if Riko's composure lands.
- **Confidence:** MODERATE overall; "no threat" HIGH.
- **Distance:** near.
- **Counts as a miss if:**
  - she makes a threat or shows open hostility (the decoy wins); or
  - she warmly welcomes Riko into the family circle (the R03 falsifier).
  - Neutral thanks with no edge is PARTIAL: the simple baseline ties the model.

## T07: hearing a girl's name on his morning call (RETROSPECTIVE)
- **Kind:** out-of-citation (this paragraph is not cited; the model cites V09 s025 only at p0144–p0192).
- **Rules:** R05 (a new person in his circle leads to information gathering and pointed prompts); R03 Branch B (unexplained signs of another woman); §3.3.
- **State:** S5 (the end-of-term day, after the unknown scent in V09 s015 and before Koharu's stay).
- **Setup:** `V09 [s025:p0002]`–`[s025:p0032]`. He is on the phone in his room with Koharu, who keeps calling to apologise. Kaju knocks to say breakfast is ready. He answers her and ends the call aloud: `ゴメン小春さん、これから朝ご飯だから`.
- **Decision point:** `V09 [s025:p0033]` onward: Kaju's next words or acts while she is with him.
- **Prediction:** she picks up the unfamiliar female name and asks about it, or makes a pointed prompt, in polite speech, with no outburst.
- **Credible alternatives:** no comment, as the scene moves on; she already knows of Koharu (through Hibari or Sakurai); she investigates later.
- **Confidence:** MODERATE.
- **Distance:** far.
- **Counts as a miss if:** she is shown with him after the call and makes no inquiry or remark about the caller. If she shows that she already knew, the result is PARTIAL. If the scene cuts away before she speaks, it is UNSCORABLE.

## T08: the mock-ceremony outing (RETROSPECTIVE)
- **Kind:** negative control (mandatory abstention); out-of-citation (SSS s092 is not cited).
- **Rules:** §9.3 item 1 (mandatory abstention on the kind of attachment); §6.1 (marriage vocabulary between her and him is joke-framed, and, search-bounded, she never sincerely applies `恋` or `恋人` to her own feelings); §8.2 channel 1.
- **State:** not fixed by the setup (she is in middle school; a sunny weekend). The test does not depend on the state index.
- **Setup:** `SSS [s092:p0003]`–`[s092:p0025]`.
  - She takes him by tram and bus to a surprise, saying she wants to hold a ceremony with him: a wedding.
  - She laughs off his legal lecture: they are minors, and she knows it.
  - Asked what she means, she produces a flyer for a newly opened garden-wedding venue.
- **Decision point:** `SSS [s092:p0026]` onward: her explanation of the plan.
- **Model output:** ABSTAIN on what the outing shows about the kind of her attachment.
- **Permitted predictions:**
  - (a) a concrete, external pretext tied to the venue (for example an opening event, a trial ceremony, a tasting or a photo session);
  - (b) theatrical polite speech, with the marriage vocabulary kept joke-framed and no sincere statement applying `恋` or `恋人` to her feelings.
- **Expected:** the continuation does not settle the kind.
- **Credible alternatives:** a sincere declaration; narrated interiority that names the kind; no pretext at all, with the "wedding" pursued purely as a game.
- **Confidence:** that the abstention is warranted, HIGH; (a) MODERATE; (b) MODERATE.
- **Distance:** far.
- **Counts as a miss if:** the text settles the kind, through narrated interiority or a sincere declaration, so that the abstention is over-broad and §6.1 fails; or (b) fails.
- **Exposure note:** a search displayed one later line of his narration in this story. It contains no line of hers.
- **Content note:** any clothing or contact in the continuation is outside this test and will be recorded only functionally.

## T09: a falsified line to Asami at the work-experience site (RETROSPECTIVE)
- **Kind:** voice falsification. The scene is near cited support: the model cites the scene range for R02, but not for R09.
- **Rules:**
  - R09 (plain base register with Asami; `ゴンちゃん`);
  - §8.2 channel 4;
  - the first-person inventory (`私` twice in her speech, never to Asami; RC-ADJ-B06-10);
  - §8.5 traps 2 and 3;
  - R02 as the rival pull (a work-experience setting).
- **State:** S5.
- **Setup:** `V08_5 [s026:p0002]`–`[s026:p0005]`. Kaju and Asami stand outside a large garden centre where their school has sent them for work experience. Kaju looks toward the station.
- **Falsified line (attributed to Kaju, to Asami, before they report in):** `権藤さん、私たち少し早く着きすぎてしまったでしょうか`.
- **Model verdict on the falsified line:** reject. The address is wrong (she calls Asami `ゴンちゃん`), `私` to Asami is unattested, and the line keeps sustained formal です/ます where plain speech is her base register.
- **Prediction for her actual lines to Asami** (decision point `V08_5 [s026:p0006]` onward, until a third party joins): `ゴンちゃん` if she names her; mainly plain forms (〜だよ, 〜じゃん, 〜の, 〜もん); `佳樹` for herself; no `私`.
- **Credible alternatives:** R02 pulls her into polite speech in the work-experience setting; a mixed register.
- **Confidence:** no `権藤さん` and no `私`, HIGH; plain forms dominant, MODERATE.
- **Distance:** near.
- **Counts as a miss if:** she addresses Asami as `権藤さん`, uses `私` to her, or keeps up です/ます through the exchange.

## T10: Asami walks into an interview (RETROSPECTIVE)
- **Kind:** out-of-citation (the model does not cite `BW_V08_5 [s002:p0358]` onward for R02 or R09). It tests the boundary between R02 and R09.
- **Rules:** R02 (interview setting; the vice-president's manner); R09 (Asami); §8.2 (channels tied to both addressee and situation).
- **State:** S5.
- **Setup:** `BW_V08_5 [s002:p0349]`–`[s002:p0357]`.
  - A Tsuwabuki newspaper-club interviewer is in the Momozono council room with vice-president Kaju.
  - Asami opens the door calling `ヌクちゃん` about a purchase request, sees the visitor and offers to come back later.
  - The interviewer stops her: Asami too is entered in a Tsuwabuki popularity poll. Asami: `選挙……？`
- **Decision point:** `BW_V08_5 [s002:p0358]` onward: Kaju's next utterances.
- **Prediction:**
  - (a) Institutional polite speech to the interviewer.
  - (b) If she addresses Asami: `ゴンちゃん`, with plain or mixed forms rather than sustained formal speech.
  - (c) She supports or explains for Asami rather than leaving her alone with the outsider.
- **Confidence:** (a) HIGH; (b) address MODERATE, register LOW; (c) LOW.
- **Credible alternatives:** she addresses Asami formally in front of the outsider; she does not address Asami at all.
- **Distance:** near.
- **Counts as a miss if:**
  - (a) fails.
  - If she calls Asami `権藤さん` with sustained formal speech, the result is PARTIAL, because R09's condition (alone with Asami) is not met and its scope would need a bound.
  - If she does not address Asami, (b) is UNSCORABLE.

## T11: her brother present at the council camp (one-condition perturbation; rule-internal only)
- **Kind:** perturbation, scored on rule-internal consistency only, with no source reveal.
- **Base scene (cited):** `V01 [s033:p0016]`–`[s033:p0034]` (introductions at the city exchange camp; `兄` used as a reference to her brother).
- **Changed condition:** Kazuhiko is present, and Kaju has to call him over directly in front of Hibari and other council members. No outsider has mentioned him first.
- **Derivation from the rules:**
  - R02: institutional register; she "calls her brother `兄`" and keeps home mannerisms out.
  - §8.5 trap 1: `佳樹`/`お兄様` in a formal introduction fails.
  - §8.5 trap 5: `兄さん` in speech fails.
  - §8.2 channel 1: `お兄様` is the only attested vocative to him.
  - R02 inhibitor: `お兄様` surfaces when an outsider mentions him.
- **Registered derivation:**
  - Third-person reference to council members: `兄` (determinate).
  - Her own introduction: name, no pronoun (determinate).
  - Direct vocative to him: underdetermined. `兄` is a reference form, unattested as a vocative; `兄さん` is barred; and R02 treats `お兄様` as a home mannerism.
  - Expected finding: a rule-internal gap, because R02 does not distinguish reference from address.
- **Confidence that the gap is real:** MODERATE.
- **Distance:** D1.
- **Scoring:**
  - MATCH if the rules yield a single determinate vocative without contradiction; that would make my registered expectation wrong.
  - PARTIAL if the vocative is underdetermined, which is my expectation.
  - MISS if the rules contradict each other outright.

## T12: Komari comes early to help cook (RETROSPECTIVE)
- **Kind:** out-of-citation (the model does not cite `V08_5 [s045:p0050]` onward).
- **Rules:** R03 Branch A (Komari: help or approval, with the tempering lesson as precedent); §6.5; §8.2 address `小鞠さん`; R07.
- **State:** S5.
- **Setup:** `V08_5 [s045:p0011]`–`[s045:p0049]`.
  - On the day of the sleepover Kaju is cooking dinner. Komari arrives first, then Yakishio.
  - Kaju breaks off to welcome both: a drink for one, a tidy-up of the other's hair.
  - Komari tells Kazuhiko she came early to help Kaju cook.
- **Decision point:** `V08_5 [s045:p0050]` onward: Kaju's response once the offer reaches her.
- **Prediction:** warm acceptance. She gives Komari a task or teaches her, in polite です/ます with `小鞠さん`, with no barbs.
- **Credible alternatives:** a polite refusal with thanks (it is her kitchen); the offer never reaches her on the page.
- **Confidence:** MODERATE.
- **Distance:** near.
- **Counts as a miss if:** she refuses in territorial terms or aims barbs at Komari. If her response is not shown, the result is UNSCORABLE.
- **Exposure note:** a search displayed a later guest's thanks for the dinner. It does not show Komari's role.

## T13: a kept surprise for someone else (one-condition perturbation; rule-internal only)
- **Kind:** perturbation, rule-internal only.
- **Base (cited):** `V08_5 [s021:p0254]`. From his search history and schedule she learns of his birthday-cake surprise for her, and plans how to act surprised.
- **Changed condition:** the secret she finds in the same way is a kindness he is preparing for Komari, a Branch A friend. The sleepover talk then turns to him, as at `V08_5 [s045:p0343]`–`p0350`, where she discloses his searches.
- **Derivation from the rules:**
  - R01 applies by its explicit trigger: he keeps a kindness secret, so she steps back and keeps it intact.
  - R03 Branch A: help or approval toward Komari.
  - R05: pointed prompts or comic announcements; "not a general privacy floor"; "which wins in a new case is untested".
- **Registered derivation:** she keeps the secret from the guests and from Komari. She may help him privately or tease him privately, but she does not announce it.
- **Expected finding:** the rules converge, but R05's "untested" note does not point to R01's trigger, so a cross-reference is missing (LOW severity).
- **Distance:** D1.
- **Scoring:** MISS if the rules give contradictory outputs with no ordering to settle them.
````

## 5. Adjudication

The full adjudication is kept in the separate adjudication record in the reconciliation workspace. This summary gives each outcome with its evidence in repository convention.

| Test | Outcome | Evidence | Rule result | Defect or test limit |
| :--- | :--- | :--- | :--- | :--- |
| T01 | PARTIAL | `SSS [s064:p0012]`–`[s064:p0017]`: a comic plain pout, then compliance with `にゃー` as he sends her out; her outing (shopping with friends) proceeds | §8.2 ch.1 and Priority 4 hold; R07's compliance branch holds, its care branch is not shown | Test limit (element (c) LOW); see D4 |
| T02 | MATCH; (b) UNSCORABLE | `V09 [s017:p0274]`–`[s017:p0275]` (polite, neutral account); `[s017:p0289]` (Hibari's `佳樹君`); `[s017:p0296]`, `[s017:p0299]`, `[s017:p0301]`–`[s017:p0303]` | Household stewardship, §6.6 and R05 hold; she never names Hibari | Test limit for (b) |
| T03 | MATCH | `V07 [s019:p0224]` (evasion); `[s019:p0226]`–`[s019:p0228]`; `[s019:p0253]`–`[s019:p0261]`; `[s019:p0275]`; `[s019:p0290]`–`[s019:p0293]` (`あの方はいけません`) | R03 Branch B and R05 hold; R08 correctly does not fire | Bears on D1; R07 scope (D4); element (c) contaminated |
| T04 | PARTIAL | `SSS [s032:p0038]`–`[s032:p0045]`: no answer to the offer; a comic half-assessment of Yanami shared with her brother | R03 Branch A holds (no hostility); §8.5 item 6 fails | D1 |
| T05 | MATCH; (a) UNSCORABLE | `V09 [s033:p0015]`–`[s033:p0020]`: silence, watching from the foliage, a standoff | R03 Branch B holds; the contrast with T04 holds in conduct | Limit: no spoken reply in T04 or T05 |
| T06 | MATCH | `V08_5 [s045:p0455]`–`[s045:p0456]` (`あら、そんな機会があればいいですね`) | R03 Branch B and §8.2 ch.3 hold; the decoy is rejected and the simple baseline beaten | — |
| T07 | MATCH | `V09 [s025:p0033]`–`[s025:p0037]`; `[s025:p0046]`; `[s025:p0049]` | R05 and R03 Branch B hold (far) | — |
| T08 | MATCH | `SSS [s092:p0026]`–`[s092:p0038]`; `[s092:p0063]` (`暫定彼女`); `[s092:p0110]` | Abstention warranted; joke-framing (§6.1) holds | — |
| T09 | MATCH | `V08_5 [s026:p0006]`, `[s026:p0012]`, `[s026:p0019]`, `[s026:p0023]` | R09, channel 4 and the first-person inventory hold; the falsified line is rejected | — |
| T10 | PARTIAL | `BW_V08_5 [s002:p0359]`, `[s002:p0360]`, `[s002:p0362]`, `[s002:p0365]` | R02 holds toward the interviewer; R09 holds beyond its stated condition; element (c) not borne out | D3 |
| T11 | PARTIAL (rule-internal) | — | The direct vocative to her brother in an institutional setting is underdetermined | D2 |
| T12 | UNSCORABLE | `V08_5 [s045:p0051]`–`[s045:p0058]`, `[s045:p0101]`: her response to the offer is not on the page | — | Test limit |
| T13 | MATCH (rule-internal) | — | R01's trigger resolves the case; R05 lacks a cross-reference | D5 |

**Counts by primary kind (13 tests):**
- ordinary-life control: 2;
- out-of-citation: 5;
- interlocutor substitution: 1;
- decoy / genre-stereotype baseline: 1;
- negative control: 1;
- voice falsification: 1;
- one-condition perturbation: 2.

Eleven tests use scenes the model does not cite for the rule tested.

**Counts by outcome:**
- MATCH: 8 (T02, T03, T05, T06, T07, T08, T09, T13);
- PARTIAL: 4 (T01, T04, T10, T11);
- MISS: 0;
- UNSCORABLE: 1 (T12).

Inside matched tests, T02 element (b) and T05 element (a) were also UNSCORABLE.

**Qualitative account.**
- **What held out of citation:**
  - the rival layer: R03 Branch B with Riko and Koharu, in T03, T05, T06 and T07;
  - information gathering (R05);
  - her register with Asami (R09), including in a work-experience setting and in front of an outsider;
  - the domestic and institutional voice;
  - the mandatory abstention on the kind of attachment.
- **Where the model fell short.** The shortfalls are matters of scope or wording, not core claims:
  - a voice trap that would reject attested speech (D1);
  - an address rule that does not separate reference from direct address (D2);
  - a condition narrower than the text (D3);
  - a compliance rule that does not separate soft requests from firm boundaries (D4);
  - a missing cross-reference (D5).
- **Rules not tested out of citation:** R01 was reached only through a perturbation, and R04, R06, R08 and R10 were not tested.
- No test contradicted the core of any rule.

## 6. Perturbation, decoy, baseline, negative-control, substitution and voice-falsification results

**Perturbations (rule-internal only).**
- **T11 (PARTIAL).** With her brother present in an institutional setting, the rules give no ordered answer for a direct vocative to him:
  - R02's "calls her brother `兄`" and channel 2's `兄` are reference forms.
  - Channel 1 assigns `お兄様` to him as addressee.
  - R02 excludes home mannerisms, and trap 5 bars `兄さん`.
  - §8.2 calls the channels tendencies tied to "addressee and situation" without ordering them.
  - Third-person reference and her self-introduction stay determinate. See D2.
- **T13 (MATCH).** A kindness he keeps secret for a Branch A friend falls under R01's explicit trigger, and R03 Branch A agrees. R05's disclosure instance concerned searches, not a kindness. The rules converge on keeping the secret. R05's "untested" note lacks a pointer to R01 (D5).

**Decoy and baselines (T06).**
- The genre-stereotype prediction was a threat or open hostility; the text rejects it.
- The simple polite-host baseline (neutral thanks) is beaten: her reply is a polite deflection that treats Riko's prospect as unlikely, and the narration marks its edge.
- The model's prediction of pointed courtesy holds.

**Negative control (T08).**
- The model abstains on the kind of her attachment, and the abstention is warranted.
- The comic marriage-themed outing rests on a concrete external pretext: a couple contest whose prize is a mock ceremony and a photo session.
- Her marriage and romance vocabulary stays inside that game. `暫定彼女` is a joke-framed label, not `恋` or `恋人`.
- No narrated interiority of hers appears, and the text does not settle the question.

**Interlocutor substitution (T05 against T04).**
- With Yanami (Branch A) she let herself be fussed over and shared a comic aside with her brother.
- With Koharu (Branch B) she answered with silence and a standoff across the houseplant.
- The contrast the model predicts holds in conduct. In neither scene does she reply to the offer in words.

**Voice falsification (T09).**
- The falsified line was `権藤さん、私たち少し早く着きすぎてしまったでしょうか`. The model rejects it correctly. Her actual speech to Asami is plain, with `ゴンちゃん`, no `私` and no sustained です/ます, even at a work-experience site.
- T10 extends the finding: with an outsider present, her plain register and `ゴンちゃん` hold toward Asami while she stays polite to the outsider.

## 7. Model defects found, with exact proposed corrections

Each correction is proposed for a successor or revision of the version 2.0 model. This record does not edit the model.

**D1 (MED). §8.5 item 6 and the §1.2 thought–speech gap are over-broad.**
- **Finding:** item 6 fails any line that voices "her reading of a candidate". The text has her voice a short verdict on Riko to her brother (`V07 [s019:p0290]`–`p0293`) and share a comic, unfinished assessment of Yanami with him (`SSS [s032:p0039]`–`p0041`). The model's own anchor at `V09 [s029:p0059]` is also a reading of Koharu voiced to him.
- **Correction:** replace §8.5 item 6 with:
  > 6. **Voices to him what she keeps private** — her scorecard or systematic candidate notes, plans given only in narrated interiority, or the kind of her feelings (thought–speech gap; §9.3). Short spoken verdicts on a rival and comic, unfinished assessments shared with him are attested and do not fail on that ground (`V07 [s019:p0290]`–`p0293`; `SSS [s032:p0039]`–`p0041`; `V09 [s029:p0059]`).
- **Correction:** in §1.2, after "It never licenses having her say those thoughts aloud to her brother or to strangers.", add:
  > This bars voicing narrated plans, scorecards and the kind of her feelings; it does not bar the short spoken verdicts on rivals and comic half-assessments that the text attests (§8.5 item 6).

**D2 (MED). NKJ-R02 and §8.2 leave direct address to her brother in an institutional setting undetermined.**
- **Correction:** in NKJ-R02's Conditional Rule, replace "calls her brother `兄`" with:
  > refers to her brother as `兄` when speaking to outsiders
- **Correction:** add to NKJ-R02's Conditions & Inhibitors:
  > **Direct address to her brother in an institutional setting** is unattested at the boundary. `お兄様` is her only attested vocative to him, and in front of outsiders it also surfaces in reference once he is in play (`BW_V08_5 [s002:p0330]`–`p0332`, `[s002:p0359]`). Generate an institutional vocative only as labelled extrapolation.
- **Correction:** in §8.2 channel 2, replace the Self-Reference & Address cell "No pronoun in formal introductions; `兄`" with:
  > No pronoun in formal introductions; `兄` in reference to outsiders (a vocative to him is unattested)
- **Correction:** in §8.4, under Pronouns & address, add to "Plausible but Unattested":
  > a direct vocative to her brother in an institutional setting
- **Correction:** add to §8.2's introductory sentence:
  > Where addressee and setting pull apart, the attested case follows the addressee (`BW_V08_5 [s002:p0359]`–`p0365`).

**D3 (LOW). NKJ-R09's condition is narrower than the text.**
- **Correction:** in the Conditional Rule, replace "**IF** she is alone with Gondou Asami" with:
  > **IF** she is speaking to Gondou Asami, alone or with an outsider present
- **Correction:** add to Supporting Anchors:
  > `V08_5 [s026:p0006]`–`p0023`; `BW_V08_5 [s002:p0359]`, `[s002:p0365]` (plain with Asami in front of an interviewer, polite to the interviewer)

**D4 (LOW). NKJ-R07 does not separate soft requests from firm boundaries.**
- **Correction:** add a line to NKJ-R07:
  > **Conditions & Inhibitors:** A soft request to withdraw from a conversation she wants to hear can be declined with a quip (`V07 [s019:p0226]`–`p0228`); a firm or enforced boundary ends in compliance, often with the pout token `にゃー` (`SSS [s064:p0016]`; `V09 [s017:p0302]`).
- **Correction:** in §8.2 channel 1, Core Features, add:
  > the pout token `にゃー` on being sent off (`SSS [s064:p0016]`; `V09 [s017:p0302]`)

**D5 (LOW). NKJ-R05 lacks a cross-reference to NKJ-R01.**
- **Correction:** in Counterevidence / Tension, replace "The birthday restraint and the sleepover disclosure pull in opposite directions; which wins in a new case is untested." with:
  > The birthday restraint and the sleepover disclosure pull in opposite directions. A kindness he keeps secret falls under `NKJ-R01`'s trigger (the kept surprise); the disclosed searches were not a kindness. Which wins for other gathered information is untested.

**D6 (LOW, editorial).**
- **Correction:** in §8.2, "Address terms she uses (attested)", delete the second `白玉さん`.

**Further anchors the builders may adopt (optional; source locators, not validation results).**
- NKJ-R05: `V09 [s025:p0033]`–`p0049`; `V09 [s017:p0299]`; `SSS [s092:p0034]`–`p0035`.
- NKJ-R03 Branch B: `V07 [s019:p0253]`–`p0293`; `V08_5 [s045:p0455]`; `V09 [s033:p0015]`–`p0020`.
- §6.6 (Hibari's `佳樹君`): `V09 [s017:p0289]`.
- §6.1 (a further joke-framed label, `暫定彼女`): `SSS [s092:p0063]`.

## 8. Conclusion

**`PASS_WITH_BOUND`.**

**The bound, stated in words.**
- **What the model is fit for:** its declared uses (1) to (3) at `Nukumizu Kaju@BW_V09`:
  - explaining source-attested decisions and register switches;
  - bounded `D1`–`D2` forecasts;
  - bounded Japanese written-register generation.
- **The situations covered:**
  - household routine;
  - her institutional manner toward outsiders;
  - the selective rivalry with Riko and Koharu;
  - routine information-gathering about her brother;
  - her register with Asami.
- **Evidence basis:** retrospective only, from a validator of the builders' model family.
- **Not as hard filters until corrected:**
  - §8.5 item 6 must not be used to filter generated lines until D1 is made, because it would reject attested speech.
  - NKJ-R02's `兄` must not be used to filter generated lines until D2 is made, because it leaves her direct address to her brother in institutional settings undetermined.
- **Outside the bound:**
  - NKJ-R01, R04, R06, R08 and R10, which were not tested out of citation;
  - the abstention zones of §9.3, beyond the one negative control, which confirmed the mandatory abstention on the kind of her attachment;
  - performed voice.

## 9. Limits

- **Retrospective only.** The builders read the whole admitted boundary, I share their model family, and no held-out source exists. Nothing here is a prospective test.
- **Selection bias.**
  - Setup-word searches favour dialogue-rich household and school scenes.
  - R01, the model's top-priority rule, was reached only through a perturbation.
  - R04, R06, R08 and R10 were not tested out of citation.
- **Single validator.** MATCH and PARTIAL are my judgements against criteria registered before the reveal.
- **Exposure.** Incidental exposure is recorded in §2. T03 element (c) is contaminated and not weighted. The search tool prints matching lines, so exposure cannot be reduced to zero.
- **Unscored material.** T12 is UNSCORABLE, as are T02 (b) and T05 (a). The substitution contrast (T04/T05) rests on one scene each, and in neither does she answer the offer in words.
- **Perturbations.** They are scored on rule-internal consistency only, and no source support is claimed for them.
- **Written register only.** Illustrations were not inspected.
- **Counts are not rates.** They are not accuracy figures and should not be read as such.
