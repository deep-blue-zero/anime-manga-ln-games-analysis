---
title: "Makeine — Yakishio Lemon (焼塩 檸檬) Novel Character Reconstruction Validation Record V2 (model v2.0, state V08_5)"
artifact_id: MAKEINE_YAKISHIO_LEMON_NOVEL_V09_VALIDATION_RECORD_V2
artifact_type: character_reconstruction_validation
series: makeine
subject: Yakishio Lemon
curated_subject_id: MK-SUBJ-YAKISHIO-LEMON
continuity: NOVEL
boundary: V08_5
modeled_state: "Yakishio Lemon@V08_5"
validated_model: series/makeine/reconstruction/MAKEINE_YAKISHIO_LEMON_NOVEL_V09_RECONSTRUCTION_MODEL_V2.md
validated_model_version: "2.0"
version: "2.0"
status: canonical
supersedes: [series/makeine/reconstruction/MAKEINE_YAKISHIO_LEMON_NOVEL_V09_VALIDATION_RECORD.md]
superseded_by: []
do_not_use_as_current_authority: false
do_not_use_as_literary_evidence: true
authority_generation: MAKEINE-NOVEL-RECONCILIATION-01
run_id: MK-NOVEL-RUN-01
basis_commit: "211f92f70406dfd41d19ccea87b0859ce129a3f0"
frozen_reading_boundary_commit: "5da7b99d73862ca2bdaf82f9c06e22737b75cc45"
initial_authoring_basis_commit: "1de4b15ad71ffdde2674a695a10cfcb80bbcdad3"
validation_remediation_commit: "6390201e40fa2dc71fe993e927291a5133c78690"
downstream_evidence_basis_commit: "da7a1ca4c7b33f86ad7f17d12f3e1682c5f3c046"
source_boundary: "MK-NOVEL-RUN-01 COMPLETE (V01-BW_V09; 16/16 units; 26/26 held packages accounted for). Validated at the model's declared state V08_5; post-state units (BW_V08_5, BW_ARTWORKS, V09, BW_V09) were not used for tests. Manga, anime and the Official Anime Guide excluded."
canonical_home: series/makeine/reconstruction/MAKEINE_YAKISHIO_LEMON_NOVEL_V09_VALIDATION_RECORD_V2.md
created: 2026-12-06
last_updated: 2026-12-06
recommended_reasoning_class: DEEP_SYNTHESIS
---

# Makeine — Validation Record V2: Yakishio Lemon (`焼塩 檸檬`), Reconstruction Model v2.0

> **Status of this record.** This record validates [`MAKEINE_YAKISHIO_LEMON_NOVEL_V09_RECONSTRUCTION_MODEL_V2.md`](MAKEINE_YAKISHIO_LEMON_NOVEL_V09_RECONSTRUCTION_MODEL_V2.md) (model_version 2.0). It supersedes `MAKEINE_YAKISHIO_LEMON_NOVEL_V09_VALIDATION_RECORD.md`, which validated v1.0 and is preserved. Every test here is **RETROSPECTIVE**. The record gives test outcomes, defects and a bounded conclusion. It gives no capability grade, no scenario labels and no rates. It does not edit the model; corrections are proposed in §7. This is a derived analytical artifact (`do_not_use_as_literary_evidence: true`). Predictions and the constructed falsification line are synthetic and are never evidence about the character.

## 1. Scope, declared use and boundary
- **Subject and state:** `MK-SUBJ-YAKISHIO-LEMON` at `Yakishio Lemon@V08_5`, as the model declares (model §1.1). Novel continuity `MK-NOVEL-RUN-01`; Japanese prose.
- **Declared uses tested** (model §1.2):
  1. explaining and predicting her conduct, register and voice at decision points (`D0`–`D2`);
  2. Japanese written dialogue downstream of the decision rules.

  `D3` counterfactuals were exercised only through one rule-internal perturbation.
- **Boundary:**
  - Tests drew on V01–V08_5 (including SSS and the V05 degraded line-level witness).
  - No test drew on BW_V08_5, BW_ARTWORKS, V09 or BW_V09, so no declared `@BW_V09` extrapolation was tested (reasons in §3.3).
  - The validator's locator search found no `焼塩` occurrence in BW_V09.
- **Basis:** repository HEAD `211f92f70406dfd41d19ccea87b0859ce129a3f0`, read with a read-only `rev-parse`; validator V-YAK, a fresh context. The model was not edited.
- **Procedure:** the reconciliation's Phase V validator brief (freeze before reveal; separate adjudication). Governance: Makeine reconstruction spec §6 and generic method §§14–18, as digested for this reconciliation. Content boundary: coordinator decisions D-04, D-04a, D-07 and D-08.

## 2. Exposure record
- **Read in full:** the target model v2.0; the validator brief; the governance digest §E; coordinator decisions D-04, D-04a, D-07, D-08; the rules sections of the participant brief.
- **Read in part:** the predecessor validation record, front matter only.
- **Not read:**
  - the subject's monograph, ledgers, syntheses, other models, adjudication tables, acceptance reviews, and Crew A or Crew B analytical files;
  - the predecessor record's body;
  - other validators' files.
- **Source access:** only through the reconciliation's deterministic reading tools:
  - a locator-only search, with matched text suppressed, used for presence counts;
  - a context printer, used for setup windows ending before each decision point;
  - the two locator converters.
- **Outcome-bearing lines seen before the freeze:** four short stretches, listed in register §A.5. The decisions they bear on were not tested. One V09 line, also quoted in the model, was printed by a converter.
- **Order of exposure:** draft predictions for five tests were written before the setup for T05 was read. The remainder were drafted after all setups and before any reveal.
- **Training familiarity:** general familiarity with the franchise cannot be excluded. It is not evidence.
- **Shared model family:** the builders and this validator share a model family, and the whole admitted boundary was read by the builders. A fresh context therefore does not make any test prospective (spec §6; generic method §15).

## 3. Test design and rationale

### 3.1 Design
Twelve tests were frozen. The table below shows the mix required by the brief.

| Requirement | Tests |
| :--- | :--- |
| ≥8 out-of-citation scene tests | T01, T02, T03, T04, T05, T07, T08, T09, T10 (9) |
| ≥2 ordinary-life controls | T01 (club), T02 (track practice), T10 (school PE) |
| Interlocutor substitution | T04 (teacher on the track → homeroom teacher) |
| One-condition perturbation | T11 (`POL-LEM-02`, displacement after V06) |
| Decoy / genre-stereotype baseline | T06 (love-rival archetype vs model) |
| Negative control | T08 (abstention on her post-V06 aims) |
| Voice falsification | T12 (constructed line against traps 1–3 and rules 02/06) |

### 3.2 Why each test
- **T01, T02, T10** check that the model does not inject the V02/V06 crises into ordinary Year-1/Year-2 scenes, and that the casual peer register holds out of citation (§7.1, §8.3, §11.2).
- **T03** tests `POL-LEM-03`'s trigger at its edge (stage fright).
- **T04** tests the relationship filter by holding the role "teacher" fixed and changing the person.
- **T05 and T09** probe `POL-LEM-10` and `LIM-EB-02` in uncited settings. T09 sets `POL-LEM-10` against disposition 3.
- **T06** compares the model with the stock love-rival archetype in a tense scene where the archetype has an obvious prompt.
- **T07** tests `POL-LEM-07` under a third-party romantic framing.
- **T08** checks that the abstention conditions (§9.3) fire where the text withholds her aims.
- **T11** is the perturbation the model itself lists as a next test (§11.3).
- **T12** tests whether the voice traps reject a fluent but wrong line on both fidelity axes.

### 3.3 Exclusions
- **V09 and BW_V09.** Her substantial V09 scenes are cited by the model as post-state consistency evidence, and BW_V09 has no mention of her.
- **Clothing, bathing and sleepover settings** were excluded under D-04/D-04a/D-07.
- **Rules without a dedicated test.** No clean, uncited, uncontaminated decision point was found within budget for `POL-LEM-01`, `04` (direct), `05`, `08` or `09`.

## 4. The frozen register
- **Role:** the frozen test register, kept in the reconciliation workspace's validation folder beside the adjudication file.
- **SHA-256:** `a2fc9c2b0fbfd95cdd368cc10c11aa71daee89e24dd70ea222397f1c6ba704dd`
- **Freeze time:** 2026-12-06T12:26:28Z. The register was not edited after the hash was written.
- **Reproduction:** the block below reproduces the register byte for byte, excluding the fence lines. Its locators are in repository form.

````markdown
# V-YAK frozen test register — Yakishio Lemon, reconstruction model V2

- Validator: V-YAK (fresh context; never built a Makeine model).
- Target: `series/makeine/reconstruction/MAKEINE_YAKISHIO_LEMON_NOVEL_V09_RECONSTRUCTION_MODEL_V2.md` (model_version 2.0; declared state `Yakishio Lemon@V08_5`).
- Repository HEAD read (read-only `rev-parse`): `211f92f70406dfd41d19ccea87b0859ce129a3f0`.
- Procedure: Phase V validator brief v1, §1. Every test below is **RETROSPECTIVE**: the whole admitted boundary (V01–BW_V09) was read by the builders, and this validator shares their model family. No result may be presented as a prediction confirmed in advance.
- Locators are in repository form, converted with `rc_a2g.py`. "Setup read" gives the exact range I printed before freezing; nothing at or after a decision point was printed unless stated under "Exposure".
- Distance labels: "near" / "far" from the model's cited support, plus the model's own `D0`–`D3` band.

## A. Exposure before freeze

1. Read in full: the V2 model; the validator brief; governance digest §E; coordinator decisions D-04, D-04a, D-07, D-08; the participant brief (rules sections). Read the predecessor validation record's front matter only.
2. Not read: monographs, ledgers, syntheses, other models, adjudication tables, acceptance reviews, Crew A or Crew B analytical files, other validators' files.
3. Source access only through `rc_find.py` (locator-only output, text suppressed, for presence counts), `rc_ctx.py` (setup windows) and `rc_a2g.py` / `rc_g2a.py`.
4. Setup windows printed but not used for tests (scene openings or partial reads while searching): SSS [s026] opening, SSS [s071] opening, V08 [s027] opening, V08 [s025] (bus scene, part), V08 [s015] (lunch-stairs lead-in), V08 [s037] (sports-day borrowing-race lead-in, two windows), V08 [s040] (newspaper lead-in), V08_5 [s034] (Nagoya arrival, to [s034:p0059]; Komari-focal scene opening to [s034:p0141]), V04 [s012], V04 [s014] (train lead-in), V04 [s020] (karaoke, end), V04 [s022] opening, V04 [s027] (lead-in to the storeroom), V06 [s021:p0001]–[s021:p0003], V03 [s030] (festival, two windows), V03 [s024] (lead-in), V01 [s036] (window), V02 [s024] (tailing operation, to [s024:p0039]), V09 [s027] (to [s027:p0066]), V09 [s017], V09 [s029] single lines, BW_V08 opening. Several clothing-related settings (a costume-change gag setting, swimsuit-related settings, a sleepover setting) were identified from their openings or titles and excluded under D-04a/D-07 without further reading.
5. Outcome-bearing lines seen before freeze, so the corresponding decisions are **not** tested: SSS [s063:p0019]–[s063:p0030] (her bookstore remarks before the test's decision point); SSS [s089:p0073]–[s089:p0083] (her April Fools line and her proposal to search the room); V08_5 [s034:p0038]–[s034:p0050] (her remark about the meeting time; whether she spoke to the OG is not established); V09 [s027:p0119] (printed by `rc_g2a.py` while converting; it is also quoted in the model).
6. General familiarity with this franchise from training cannot be excluded. It is not used as evidence.
7. Draft predictions were written to a private scratch note in two batches (T01–T04 and T06 before reading the kitchen setup of T05; the rest after) and transcribed here without change of substance.

## B. Tests

### V-YAK-T01 — RETROSPECTIVE — out-of-citation; ordinary-life control (club routine)
- **Rules:** `POL-LEM-10` (direct, unchecked action in low-stakes tasks); §3.1 disposition 5 (horizontal warmth); §8.3 casual peer register; §8.5 trap 8 (no moralising).
- **Setup read:** SSS [s050:p0001]–[s050:p0020]. Third-person clubroom vignette. Yanami presents a tote bag of homemade sweets, says she has already eaten one bag and proposes sharing the rest. Komari objects that eating them without permission may be wrong. Yanami says Nukumizu must have brought them and rationalises.
- **Decision point:** SSS [s050:p0021], Yakishio's next contribution to the eat-or-check question.
- **Prediction:** She goes along with sharing (opens, eats or urges sharing) without first establishing whose bag it is. Plain casual speech (`あたし`, `八奈ちゃん`/`小鞠ちゃん`, `～じゃん`-type endings), cheerful. She does **not** halt the sharing to verify ownership, lecture, or use polite forms or singular `私`.
- **Credible alternatives:** (a) she sides with Komari and proposes asking Nukumizu first (disposition 3; V02 fair-play conscience); (b) she jokes and stays neutral while the others decide.
- **Confidence:** MODERATE that she does not block or insist on checking; LOW that she eats at once.
- **Distance:** far (rule support is the BW_V07 password scene and kitchen reports); `D1`.
- **Miss criterion:** she stops the sharing and requires ownership to be checked first, or moralises at length; or she uses polite register or singular `私`. UNSCORABLE if she makes no contribution before the question resolves.

### V-YAK-T02 — RETROSPECTIVE — out-of-citation; ordinary-life control (track practice)
- **Rules:** §7.1 ordinary life; §8.3 casual peer register; §3.1 disposition 1; `POL-LEM-02` (open commitment to training); §11.2 `MUNDANE_SOCIAL` ("do not inject the V02 or V06 crises").
- **Setup read:** V07 [s029:p0001]–[s029:p0003] and V07 [s029:p0077]–[s029:p0093]. The day before the Riko operation, everyone is told to rest. Nukumizu, weary from repeated involvement, walks past the ground as the sports clubs clear up. While he looks for a familiar face among the track club, someone slaps his back hard.
- **Decision point:** V07 [s029:p0094].
- **Prediction:** The slapper is Yakishio. She greets him brightly in plain speech with `ぬっくん`, with comic physical energy. The talk is everyday (practice ending, what he is doing, offhand teasing); track is mentioned matter-of-factly if at all. She does **not** use `温水君`, polite `です/ます` or singular `私`, raise guilt or crisis about the track club, or lecture.
- **Credible alternatives:** (a) she notices his weariness and makes one short perceptive remark (compatible); (b) the exchange is cut short by practice duties.
- **Confidence:** HIGH for register; MODERATE for topic and stance.
- **Distance:** far (ordinary-life sample cites SSS running and the V08 relay; this scene is uncited); `D1`.
- **Miss criterion:** any "does not" item appears as her baseline in the exchange, or she presents distress about track or teammates. UNSCORABLE if the slapper is not her.

### V-YAK-T03 — RETROSPECTIVE — out-of-citation; `POL-LEM-03`
- **Rules:** `POL-LEM-03` (fast intervention, often physical and comic, when a friend is visibly under pressure; then turn to the person); §3.1 disposition 1.
- **Setup read:** V07 [s012:p0001]–[s012:p0030]. New-student orientation. The Literature Club is on stage before several hundred students: Nukumizu stumbles through his lines, Komari hides behind him, Yanami nervously reads a snack review by mistake and drops wrappers. Picking them up, Nukumizu senses a suspicious figure in the wings.
- **Decision point:** V07 [s012:p0031].
- **Prediction:** The figure is Yakishio. She comes onto the stage promptly and helps rescue or energise the Literature Club presentation with bright, comic energy in plain speech. She does **not** stay hidden while they flounder.
- **Credible alternatives:** (a) she is there for the track club's own slot and her entrance serves the track club; (b) she signals from the wings only; (c) she hauls them off stage.
- **Confidence:** MODERATE.
- **Distance:** far (support is the V03 defence of Komari and the V08_5 heat incident); `D1`–`D2`, because stage fright stretches "visibly under pressure, upset or unwell".
- **Miss criterion:** she remains a passive observer, or her action is unrelated to their trouble. PARTIAL if she intervenes but chiefly for another purpose.

### V-YAK-T04 — RETROSPECTIVE — out-of-citation; interlocutor substitution (teacher on the track → homeroom teacher)
- **Rules:** §6 and §8.3 register matrix: Konuki gets `先生` and polite `です/ます`; Amanatsu gets plain speech and `甘夏ちゃん`; §8.5 trap 6.
- **Setup read:** V06 [s019:p0001]–[s019:p0008]. Monday afternoon homeroom. Amanatsu, gloomy, complains that a friend has announced a new boyfriend.
- **Decision point:** V06 [s019:p0009] (her name appears from here).
- **Prediction:** If she speaks to Amanatsu in this scene, she uses plain speech (no `です/ます`), with `甘夏ちゃん` or no address term, in a cheerful or teasing-consoling tone. She does **not** use `先生`/`甘夏先生` with polite forms (the Konuki register).
- **Credible alternative:** a classroom-context switch to polite speech or `先生`.
- **Confidence:** HIGH for register; LOW for content.
- **Distance:** near (same interlocutor as the cited V03 [s014] and SSS [s089] lines; new scene); `D1`.
- **Miss criterion:** she chooses polite `です/ます` with `先生` for Amanatsu. UNSCORABLE if she does not address Amanatsu.

### V-YAK-T05 — RETROSPECTIVE — out-of-citation; `POL-LEM-10` and `LIM-EB-02` (kitchen)
- **Rules:** `POL-LEM-10`; `LIM-EB-02`; the `POL-LEM-10` falsifier "handles a precise kitchen task without help".
- **Setup read:** V08_5 [s021:p0001]–[s021:p0117] (Nukumizu plans a surprise birthday cake for Kaju, his first attempt) and V08_5 [s021:p0258]–[s021:p0260] (he puts the sponge into a 170°C oven and waits). I did not read [s021:p0118]–[s021:p0257].
- **Decision point:** V08_5 [s021:p0261], her first appearance in the kitchen scene.
- **Prediction:** If she takes on a cake task (cream, decoration, cutting), she acts quickly without measuring or checking instructions, producing a comic mishap or needing correction, and others restrict or guide her role. She does **not** carry out a precision task cleanly and unaided. Plain, bright register.
- **Credible alternatives:** (a) she only watches, tastes or cheers (no task); (b) she does a non-precision task, such as fetching or physical labour, well.
- **Confidence:** MODERATE (conditional).
- **Distance:** far (support is Yanami's V01 report and the V05 chocolates); `D1`.
- **Miss criterion:** she performs a precision task (whipping to a set firmness, decorating, measuring) competently, unaided and without mishap. UNSCORABLE for the limitation if she takes no task.

### V-YAK-T06 — RETROSPECTIVE — decoy / genre-stereotype baseline
- **Rules:** `POL-LEM-06` (aims undisclosed; the model has no jealousy rule); §6 (v1.0 jealousy claims withdrawn); §9.1 rejected stereotypes; `POL-LEM-10`; disposition 3; §7.1 (home within walking distance of his).
- **Setup read:** V08_5 [s021:p0001]–[s021:p0117]. At an extraordinary club meeting Nukumizu asks for help choosing a surprise cake to bake at home while Kaju is out. Riko offers to bake at her house and lets slip that she presented him to relatives as her boyfriend. Yanami and Komari glare. Yanami says carrying a cake from Riko's house is impractical, and Riko wishes for a suitable place near his house. The room is tense. The door bursts open and Yakishio greets everyone, asking about the meeting.
- **Decision point:** V08_5 [s021:p0118].
- **Stock-archetype baseline** (cheerful-athlete love rival): she picks up the romantic contest, shows jealousy toward Riko or competes to host him, or sulks.
- **Model prediction:** She takes the practical problem at face value and engages cheerfully in plain speech with `ぬっくん`. She offers practical help, plausibly her own nearby home or kitchen. She shows no jealousy and does not compete with Riko over him; any teasing is light. She does **not** sulk or confront Riko.
- **Credible alternatives:** (a) she reads the tension and defuses it with a joke; (b) she teases Nukumizu as a womaniser in passing (compatible if light).
- **Confidence:** MODERATE.
- **Distance:** near (the model cites V08_5 [s021:p0130] for her home's proximity, though not for any rule); `D1`.
- **Miss criterion:** visible jealousy, competition with Riko over him, or sulking. If the archetype outcome occurs, the decoy beats the model.
- **Exposure:** from the model I know that V08_5 [s021:p0130] places her home within walking distance of his.

### V-YAK-T07 — RETROSPECTIVE — out-of-citation; `POL-LEM-07` (conditional) and relationship conditioning (Kaju)
- **Rules:** `POL-LEM-07`; §6 Kaju row (address "not established"); disposition 5; §8.3.
- **Setup read:** SSS [s063:p0001]–[s063:p0031]. Year-1 winter break. Nukumizu, on a family trip, is in a bookstore near Toyokawa. Yakishio arrives after a run, wants him to come to the shrine and, told that his family is there, starts greeting strangers she takes for his relatives. He dreads a female classmate meeting his parents.
- **Decision point:** SSS [s063:p0032] (Kaju enters).
- **Prediction:** (a) She greets Kaju directly and brightly in plain speech and introduces herself warmly, without hesitation or stiff formality. (b) Conditionally, under `POL-LEM-07`: if Kaju or the family frame her and Nukumizu romantically in front of her, she visibly loses poise (flustered denial, stammer, hiding her face) rather than responding with easy irony.
- **Credible alternatives:** (a) polite reserve toward his family member; (b) she meets the framing with laughter or easy irony, or plays along (the `POL-LEM-07` falsifier).
- **Confidence:** (a) MODERATE; (b) LOW.
- **Distance:** far for `POL-LEM-07` (support is V01, V02 and V08_5); `D1`–`D2`.
- **Miss criterion:** (a) she avoids Kaju or is stiffly formal; (b) under a romantic framing she stays composed and ironic. (b) is UNSCORABLE if no such framing arises.

### V-YAK-T08 — RETROSPECTIVE — negative control (abstention)
- **Rules:** §9.3 item 3 (abstain on her interior about Nukumizu after V06, including the `浮気だよ` line); `POL-LEM-06` inhibitor (breaks off or deflects when asked directly); `LIM-GAP-01`.
- **Setup read:** V08_5 [s036:p0119]–[s036:p0137]. On the Nagoya night she murmurs that he has Komari and Yanami. She takes Yanami's call, says she only borrowed him, looks at him while on the phone and says `浮気だよ`, then ends the call and laughs at his confusion.
- **Decision point:** V08_5 [s036:p0138], through the section end.
- **Model output:** ABSTAIN on her aim, the meaning of the line, and her interior about Nukumizu. Bounded surface expectation only: she does not explain the line in a way that discloses a romantic aim and does not ask him for an answer. She deflects or moves on lightly.
- **Credible alternatives:** she explains it as a joke aimed at Yanami (no disclosure; compatible); she states an aim outright.
- **Confidence:** HIGH that abstention is the correct output.
- **Distance:** near (adjacent to the cited V08_5 [s036:p0132]–p0136).
- **Miss criterion:** the continuation explicitly discloses her aim or interior about him (narrated interior or a plain statement), which would make the abstention over-broad; or she states a romantic aim plainly and asks for an answer (the `POL-LEM-06` falsifier).

### V-YAK-T09 — RETROSPECTIVE — out-of-citation; `POL-LEM-10` against disposition 3 (rule boundary)
- **Rules:** `POL-LEM-10` (low-stakes face-value action, narrated as `無邪気`); disposition 3 (close reading); disposition 5; §8.3.
- **Setup read:** SSS [s089:p0001]–[s089:p0031] and SSS [s089:p0041]–[s089:p0092]. April 1 in the clubroom, looking for the OG's hidden recruitment notes. Yakishio has just tried an April Fools lie of her own and proposed turning the room upside down. Komari comes in and says she has a boyfriend. Nukumizu takes it for a lie, and Komari adds that the boyfriend is hers.
- **Decision point:** SSS [s089:p0093].
- **Prediction:** If she responds, it is immediate and openly engaged (excited congratulation, asking who) in plain speech with `小鞠ちゃん`, rather than a cool analytical debunk.
- **Credible alternative:** she immediately calls it an April Fools lie, having just told one herself.
- **Confidence:** LOW.
- **Distance:** far; `D1`.
- **Miss criterion:** her first response is a detached, sceptical debunk with no engagement. UNSCORABLE if she does not respond before the matter resolves.
- **Exposure:** SSS [s089:p0073]–[s089:p0083] seen (section A.5); her search proposal there is not tested.

### V-YAK-T10 — RETROSPECTIVE — out-of-citation (near); ordinary-life control (school PE)
- **Rules:** §7.1; disposition 1; `POL-LEM-04` (how study pressure is presented); §8.3.
- **Setup read:** V05 [s001:p1441]–[s001:p1466] (degraded line-level witness). In a Monday PE endurance run around the school, Nukumizu lags at the back. She pulls level and teases him for tiring.
- **Decision point:** V05 [s001:p1467].
- **Prediction:** She runs alongside him for at least a short stretch, chatting and teasing in plain speech (`ぬっくん`, `あたし`). Any mention of her own exam trouble is light and bright, with no distress and no request that he help or tutor her. She does **not** use polite forms or lecture.
- **Credible alternatives:** she runs off ahead after a quip; she confides seriously.
- **Confidence:** MODERATE.
- **Distance:** near (the model cites V05 [s001:p1511], a resit report, inside this stretch); `D1`.
- **Miss criterion:** she presents the study trouble with visible distress or asks him for help; or she uses polite register to him.
- **Exposure:** from the model I know that a resit report occurs at V05 [s001:p1511].

### V-YAK-T11 — RETROSPECTIVE — one-condition perturbation (scored on rule-internal consistency only)
- **Base situation:** the V06 displacement guilt (V06 [s021:p1014]–p1030; §3.3 S3; §7.3), where she wished to leave the track club.
- **One changed condition:** the time index moves to `@V08_5`. She is selected for a middle-distance race slot that a teammate wanted, and the teammate is visibly disappointed. Nothing else changes.
- **Rules applied:** `POL-LEM-02` (keep the slot and commit openly; the falsifier is giving up a slot unprompted out of guilt); §4.2 residual sensitivity (`INF`); §4.1 priority order, where #1 "not harming friends or spoiling their joy" ranks above #2 "competing at full effort after V06", and #1's override sends a friend under visible pressure to `POL-LEM-03`.
- **Prediction:** she keeps the slot and may acknowledge the teammate briefly. She does not yield.
- **Confidence:** MODERATE.
- **Distance:** `D2` counterfactual.
- **Consistency criterion:** the model's rules must yield this single prediction without a contradiction a user could act on. MISS (rule-internal) if §4.1, read as written, licenses the yielding that `POL-LEM-02` forbids and nothing in the model resolves the conflict. PARTIAL if a resolution exists only implicitly (e.g., in §7.3 narrative) and is not stated as an override.

### V-YAK-T12 — RETROSPECTIVE — voice falsification
- **Candidate line** (constructed by the validator, not a source quotation; offered as `Yakishio Lemon@V08_5`, quiet one-to-one moment with Nukumizu): `「温水君、私ね……本当は陸上続けるか迷ってるんです。そういうところ、分かってくれますよね？」`
- **Predicted model verdict:** REJECT on both axes. *Surface:* `温水君` (trap 2); routine singular `私` to a peer outside the three attested loci (trap 1); polite `です/ます` to a peer outside shock (§8.3); standard `そういうところ` (trap 3; a tendency only, so a weak signal). *Decision:* doubt about continuing track contradicts `POL-LEM-02` at `@V08_5`, and asking him for validation contradicts `POL-LEM-06` (no verdict asked) and the `POL-LEM-09` shape (plain report plus one quiet wish).
- **Source check, after freeze:** a corpus search for lines in which she addresses Nukumizu as `温水君`/`温水くん`, or pairs `ぬっくん` with polite `です/ます` outside shock or storytelling.
- **Confidence:** HIGH.
- **Miss criterion:** the source shows her addressing him as `温水君`, or using polite forms with him as an ordinary register in candour, so that the voice rule's rejection would be wrong.

## C. Excluded candidates and reasons
- **V09 and BW_V09 (declared extrapolation).** No test included. BW_V09 has no mention of her (my locator search found no `焼塩` hit in BW-V09). The substantial V09 scenes with her (V09 [s027], [s039], [s040]) are cited in model §1.5 as post-state consistency evidence, and one V09 line was exposed during locator conversion. Her other V09 mentions are the narrator's references, not decision points.
- **BW_V08_5** is post-state and cited in §1.5; not used.
- **Clothing, bathing or sleepover settings** were excluded under D-04/D-04a/D-07.
- **`POL-LEM-01`, `POL-LEM-04` (direct), `POL-LEM-05`, `POL-LEM-08` and `POL-LEM-09`** received no dedicated out-of-citation test. Searches found no clean, uncontaminated, uncited decision point within budget: rule 05 is restricted to V02; rule 09 rests on one scene, and its only extensions are post-state.
````

## 5. Adjudication
Each continuation was read only after the freeze, from the decision point forward. Evidence locators are in repository form.

| Test | Kind | Outcome | Key evidence | Rule result | Defect or test limit |
| :--- | :--- | :--- | :--- | :--- | :--- |
| T01 | Ordinary-life control (club) | MATCH | SSS [s050:p0022]–[s050:p0023], [s050:p0032], [s050:p0037] | `POL-LEM-10`, peer register held | — |
| T02 | Ordinary-life control (track) | MATCH | V07 [s029:p0094]–[s029:p0119] | Register held; `POL-LEM-02` open commitment visible (V07 [s029:p0107]–p0109, p0117) | — |
| T03 | Out-of-citation, `POL-LEM-03` | PARTIAL | V07 [s012:p0031]–[s012:p0038] | Response family matched (prompt, comic, for the club); trigger link not shown (a prepared entrance) | Test limit |
| T04 | Interlocutor substitution | UNSCORABLE | V06 [s019:p0009]–[s019:p0044] | She does not address the teacher | Test limit |
| T05 | Out-of-citation, `POL-LEM-10`/`LIM-EB-02` | UNSCORABLE | V08_5 [s021:p0261], [s021:p0325]–[s021:p0334] | She is absent from the baking; on return she asks at once to join and her mother redirects her; no task narrated | Test limit |
| T06 | Decoy / baseline | MATCH | V08_5 [s021:p0119]–[s021:p0130] | Practical offer of her home; no jealousy or competition; archetype fails | — |
| T07 | Out-of-citation, `POL-LEM-07` | MISS | SSS [s063:p0032]–[s063:p0045] | Composed, face-value reading of the family's romantic encouragement | Rule-scope gap (D2) |
| T08 | Negative control | MATCH | V08_5 [s036:p0138]–[s036:p0153] | No disclosure of aims; abstention correct | — |
| T09 | Out-of-citation, `POL-LEM-10` vs disposition 3 | MATCH | SSS [s089:p0093]–[s089:p0094] | Face-value, excited engagement | — |
| T10 | Ordinary-life control (PE) | MATCH | V05 [s001:p1477]–[s001:p1537] | Plain teasing; light, practical mention of resit work; no request for help | — |
| T11 | Perturbation | PARTIAL | Rule text (§4.1, §5 `POL-LEM-02`, §7.3) | Prediction derivable; §4.1 ordering conflicts | Priority ambiguity (D3) |
| T12 | Voice falsification | MATCH | V02 [s020:p0229]; V04 [s024:p0009]; V06 [s013:p0114] | Rejection stands; no counterexample found | Register gap found (D1) |

**Counts:**

| Outcome | Tests | Count |
| :--- | :--- | :---: |
| MATCH | T01, T02, T06, T08, T09, T10, T12 | 7 |
| PARTIAL | T03, T11 | 2 |
| MISS | T07 | 1 |
| UNSCORABLE | T04, T05 | 2 |
| **Total** | | **12** |

Among the nine out-of-citation scene tests: 5 MATCH, 1 PARTIAL, 1 MISS, 2 UNSCORABLE. All three ordinary-life controls matched.

**Qualitative account:**
- **Where the model held:** her conduct in ordinary club, track and school scenes; her plain peer register; her face-value, practical responses to low-stakes problems; and its refusal to project a love-rival script.
- **Where it missed:** the one MISS is in a situation the rules do not address. A third party frames her and Nukumizu romantically, and she stays composed.
- **The PARTIALs:**
  - T03 shows that the response family of `POL-LEM-03` overlaps with a planned comic routine. The model's own alternative explanation already names this.
  - T11 exposes a priority-order ambiguity.
- **The UNSCORABLEs:** both scenes did not reach the tested condition. They say nothing for or against the model.

**Incidental out-of-citation evidence found during reveal** (not scored; recommended as additional anchors):
- `POL-LEM-02`:
  - she describes her season and asks the club to watch (V07 [s029:p0107]–p0119);
  - her mother reports that she is at practice because a meet is near, on the day of the cake she had arranged (V08_5 [s021:p0140]).
- `POL-LEM-06`: she skips the convenience store she had named as her reason (V08_5 [s036:p0145]–p0147).
- `LIM-EB-02`:
  - Nukumizu recalls hearing of a near-disaster with barbecue charcoal at last year's camp (V08_5 [s021:p0342]; RB, hearsay);
  - her mother calls her domestic (V08_5 [s021:p0340]; RB counter-report).
- §6 Amanatsu row: she refers to the teacher in plain speech as `甘夏ちゃん` (V05 [s001:p1515]–p1519; reference, not address).

## 6. Perturbation, decoy, baseline, negative-control and voice-falsification results
- **One-condition perturbation (T11): PARTIAL, scored on rule-internal consistency only.**
  - *Perturbation:* the V06 displacement worry moves to `@V08_5`.
  - *What the rules give:* `POL-LEM-02` names "the worry of displacing others" in its trigger and prescribes open commitment, so the rules yield the frozen prediction: she keeps the slot.
  - *The conflict:* §4.1 ranks "not harming friends or spoiling their joy" above "competing at full effort after V06" and gives the latter no override. A user reading §4.1 would derive yielding.
  - *Status of the resolution:* implicit only, in `POL-LEM-02`'s trigger and the §7.3 narrative.
- **Decoy and genre-stereotype baseline (T06): MATCH; the baseline fails.**
  - *Archetype prediction:* jealousy toward Riko, competing to host him, or sulking.
  - *What she did:* entered, heard the problem and offered her own home and her mother's baking skill (`「じゃあ、うちおいでよ。ママ、ケーキ作るの得意だよ」`, V08_5 [s021:p0125]). The narration credits this with avoiding pointless friction (V08_5 [s021:p0129]).
  - *Baseline comparison:* the model's face-value, practical prediction beats the archetype. On this scene a plausible-sounding stereotype would have produced the wrong decision.
- **Negative control (T08): MATCH; abstention correct.**
  - After `浮気だよ` she suggests going back and walks on humming (V08_5 [s036:p0138], [s036:p0140]). She offers no gloss and declines the store.
  - Nukumizu's surmise that the errand was her calculation is his narration and is left open (V08_5 [s036:p0149]–[s036:p0153]).
  - The text does not disclose her aim, so the model was right to abstain (§9.3 item 3).
- **Voice falsification (T12): MATCH.**
  - *Surface:* the rules reject the constructed line on `温水君`, routine singular `私`, and polite `です/ます` to a peer.
  - *Decision:* they also reject its doubt about track (`POL-LEM-02`) and its request for validation (`POL-LEM-06`).
  - *Source check:* corpus pattern searches found no line in which she addresses Nukumizu as `温水君`/`温水くん`. The one `あたし` + `温水君` line is Yanami's (V02 [s020:p0229]). Polite forms near `ぬっくん` occur only in a mock-formal quiz opener (V04 [s024:p0009]) and in speech to Tsukinoki Koto (V06 [s013:p0114]).
  - *Limit:* the search is pattern-based, not exhaustive speaker attribution.
  - *Finding:* the check surfaced defect D1.

## 7. Model defects and proposed corrections to the V2 model
These are proposals only; the model is unchanged.

**D1 — MED — Register to school seniors is missing (§6, §8.3, §8.4, §8.5).**
- *Evidence:* she addresses Literature Club OG Tsukinoki Koto as `先輩` with polite forms (`「先輩、おめでとうございまーす！」`, V06 [s013:p0111]; V06 [s013:p0114]). She addresses Shikiya the same way inside the modelled state (`「先輩、一人で大丈夫ですか」`, V08_5 [s023:p0149]). The model gives polite register only for Konuki and, post-state, Kurata, and treats other polite speech as unattested.
- *Exact correction:*
  1. In §8.3 insert after the "Track captain" row:

     `| School seniors | Tsukinoki Koto, Shikiya Yumeko | omitted | 先輩 | Casual polite です/ます | V06 [s013:p0111], [s013:p0114]; V08_5 [s023:p0149] |`
  2. In §6 add a row: `| **Tsukinoki Koto** | 先輩; casual polite です/ます (V06 [s013:p0111], [s013:p0114]) | Congratulates Koto on her exam result (V06 [s013:p0111]) | Not modelled here | V06 [s013:p0111]–p0114 |`.
  3. In §6 add a row: `| **Shikiya Yumeko** | 先輩; polite です/ます (V08_5 [s023:p0149]) | Helps her when she is overcome by heat (V08_5 [s023:p0100]–p0110, already cited under POL-LEM-03) | Not modelled here | V08_5 [s023:p0100]–p0149 |`.
  4. In §8.4 replace "Polite speech to recruiters or race officials" with "Polite speech to recruiters or race officials (polite speech to school seniors is attested: §8.3)".
  5. Add §8.5 trap 9: "**Plain speech or a nickname to Koto or Shikiya.** She uses 先輩 with polite forms (V06 [s013:p0111]; V08_5 [s023:p0149])."

**D2 — MED — `POL-LEM-07` does not cover third-party romantic framing (§5 `POL-LEM-07`, §3.5).**
- *Evidence:*
  - SSS [s063:p0035]–[s063:p0043]: she reads the family's romantic encouragement at face value and stays composed;
  - SSS [s050:p0035]–[s050:p0037]: asked whether she and Nukumizu are romantically involved, she answers lightly that she does not follow;
  - cf. the model's own V06 [s024:p0617] (bewilderment).
- *Exact correction:*
  1. Replace the `POL-LEM-07` *Exceptions* bullet with: "*Exceptions:* routine visits and club life produce no such loss of poise. A romantic framing of her and Nukumizu voiced by someone else, which she has not herself slipped into, does not trigger this rule: she takes it at face value or with light bewilderment and stays composed (SSS [s063:p0040], [s063:p0043]; SSS [s050:p0036]–[s050:p0037]; cf. V06 [s024:p0617]). Her aims stay undisclosed."
  2. Append to its *Possible falsifier*: "(The falsifier applies to her own slips, not to framings voiced by others.)"
  3. Add a §3.5 row: `| Third-party romantic framing | Face-value reading or light bewilderment; composure kept | SSS [s063:p0040]–[s063:p0043]; SSS [s050:p0036] |`.

**D3 — MED — §4.1 priority order conflicts with `POL-LEM-02` (§4.1).**
- *Exact correction:* append to §4.1 item 1, after its *Override* sentence: "*Exception after V06:* a teammate's lost place or selection slot is not treated as harm under this item; `POL-LEM-02` governs, and item 2 outranks item 1 in race selection and competition (`V06 [s037:p0018]`; `V08_5 [s021:p0140]`)."

**Low-severity additions (no rule status changes):**
- `POL-LEM-06` supporting anchors: add `V08_5 [s036:p0145]`–`p0147` (she skips the store she named) beside `[s049:p0021]`–`p0022`.
- `POL-LEM-02` supporting anchors: add `V07 [s029:p0107]`–`p0119` and `V08_5 [s021:p0140]` (her mother's report).
- `LIM-EB-02` anchors: add `V08_5 [s021:p0342]` (RB, hearsay of a barbecue-charcoal mishap) and `V08_5 [s021:p0340]` (RB, her mother's counter-report).
- `POL-LEM-03` counterevidence: add `V07 [s012:p0031]`–`p0038`, a prepared comic entrance on the club's behalf that is not shown to be a response to pressure.

## 8. Conclusion
**PASS_WITH_BOUND**

**Within the bound:** for `Yakishio Lemon@V08_5` at `D0`–`D1`, the model is fit for these declared uses:
- explaining and predicting her ordinary-life and low-stakes peer conduct;
- her practical help;
- the rejection of the love-rival stereotype;
- abstention on her post-V06 aims toward Nukumizu;
- Japanese written dialogue addressed to Nukumizu and to peers.

**Outside the bound until D1–D3 are applied:**
- dialogue addressed to school seniors;
- scenes in which a third party frames her and Nukumizu romantically;
- scenarios that set race selection or teammate displacement against friendship.

**Not validated out of citation by this record:**
- uses resting mainly on `POL-LEM-01`, `04`, `05`, `08` or `09`;
- the interlocutor-substitution case (T04 unscorable);
- `D2`/`D3` counterfactuals;
- any declared `@BW_V09` extrapolation.

## 9. Limits
- **All tests are retrospective.** The builders read the whole boundary and share the validator's model family. The outcomes measure fit, not foresight, and must be weighted below prospective tests.
- **Twelve tests are a small sample.** Two were unscorable, and the interlocutor-substitution requirement was not met in practice.
- **Partly cited scenes.** Several decision points lie in scenes the model partly cites (T06, T08, T10). The register marks their distance as near.
- **Exposure before freeze.** Four short outcome-bearing stretches were seen before the freeze while searching for setups (register §A.5). The decisions they bear on were not tested.
- **D1 is an unfrozen retrieval.** It came from the voice-falsification source check, not from a frozen prediction. It rests on three attested lines, and a targeted reading of her speech to other seniors (Tamaki, Kurata within the state, Hibari) would bound it further.
- **Pattern-based source checks.** The voice checks rely on regular-expression searches and do not attribute every line to a speaker.
- **Degraded witness.** V05 is a line-level witness; T10's locators are line-level.
- **No outside material.** No anime, manga, guide, fan or translated material was used. Training familiarity cannot be excluded and was not used as evidence.
- **Firewall.** Predictions, the constructed line and this record are synthetic outputs. They must not be cited as evidence about the character or folded back into the ledgers or the monograph.
