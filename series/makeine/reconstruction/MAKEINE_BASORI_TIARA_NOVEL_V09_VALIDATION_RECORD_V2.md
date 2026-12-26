---
title: "Makeine — Basori Tiara (馬剃 天愛星) Novel V09 Character Reconstruction Validation Record v2.0"
artifact_id: MAKEINE_BASORI_TIARA_NOVEL_V09_VALIDATION_RECORD_V2
artifact_type: character_reconstruction_validation
series: makeine
subject: Basori Tiara
curated_subject_id: MK-SUBJ-BASORI-TIARA
continuity: NOVEL
boundary: BW_V09
modeled_state: "Basori Tiara@BW_V09"
version: "2.0"
status: canonical
supersedes: [series/makeine/reconstruction/MAKEINE_BASORI_TIARA_NOVEL_V09_VALIDATION_RECORD.md]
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
canonical_home: series/makeine/reconstruction/MAKEINE_BASORI_TIARA_NOVEL_V09_VALIDATION_RECORD_V2.md
created: 2026-12-06
last_updated: 2026-12-06
recommended_reasoning_class: DEEP_SYNTHESIS
---

# Makeine — Validation Record v2.0: Basori Tiara (`馬剃 天愛星`) reconstruction model v2.0 at `Basori Tiara@BW_V09`

> **Notice.** This record validates [`MAKEINE_BASORI_TIARA_NOVEL_V09_RECONSTRUCTION_MODEL_V2.md`](MAKEINE_BASORI_TIARA_NOVEL_V09_RECONSTRUCTION_MODEL_V2.md) (model version 2.0). It supersedes the version 1.0 validation record [`MAKEINE_BASORI_TIARA_NOVEL_V09_VALIDATION_RECORD.md`](MAKEINE_BASORI_TIARA_NOVEL_V09_VALIDATION_RECORD.md) as the current validation record. The predecessor is preserved as the record of model version 1.0, and none of its outcomes is carried over. The validator was fresh-context validator V-TIA, which never built a model for this series. **Every test here is RETROSPECTIVE.** The whole admitted boundary was read by the model's builders, and the validator shares their model family. No result is a prediction confirmed in advance. The record assigns no global capability tier or grade, no scenario label and no percentage or accuracy figure. It is not literary evidence. Model predictions and generated lines here never travel back into readings, ledgers or monographs.
>
> **Commit pins.** All four commit pins point at the reconciliation working state against which the version 2.0 model was authored and validated: `basis_commit`, `initial_authoring_basis_commit`, `validation_remediation_commit` and `downstream_evidence_basis_commit`, all `211f92f70406dfd41d19ccea87b0859ce129a3f0` (`git rev-parse HEAD`, read-only). The version 2.0 model has had no separate remediation commit. The `validation_remediation_commit` field is kept from the predecessor's field set and repeats the basis. The frozen readings remain at `5da7b99d73862ca2bdaf82f9c06e22737b75cc45`. The coordinator's integration commit pins the final basis.

---

## 1. Scope, declared use and boundary

- **Model under test:** the Basori Tiara reconstruction model v2.0: ten rules, seven `CANDIDATE_POLICY` and three `OBSERVED`. It covers dispositions, states `S0`–`S5`, the directed-relationship table, ordinary life and the written Japanese voice model.
- **Declared uses tested** (model §1.1): (1) explaining source-attested decisions at `D0`; (2) predicting conditional responses in the same story world at `D1`–`D2`; (3) the written-register axis of dialogue generation, tested by voice falsification and register predictions. Use (4), bounded `D3` counterfactuals, was examined only through one rule-internal perturbation.
- **Boundary:** `NOVEL` continuity, `V01`–`BW_V09` (`MK-NOVEL-RUN-01`), Japanese prose only. The source was read only through the reconciliation's deterministic reading copies and locator tools. Every locator below is in repository form and was converted with the reconciliation's conversion tool, never by arithmetic.
- **Content boundary:** coordinator decisions D-04, D-04a, D-07 and D-08 apply throughout. No test was chosen whose decision turns on bodies, clothing or intimate contact. Two reveals unexpectedly turned on clothing. They were withdrawn or left unscored, and the passages are not characterised (§5, T06 and T10).

## 2. Exposure record

- **Read in the repository:**
  - the model v2.0 in full;
  - the predecessor validation record's **front matter only** (its body was not read);
  - `git rev-parse HEAD`.
- **Read in the reconciliation workspace:** the validator brief; governance digest §E; coordinator decisions D-04, D-04a, D-07 and D-08.
- **Not read:** monographs, ledgers, syntheses, other models, adjudication tables, acceptance reviews, Crew A or Crew B analytical files.
- **Source exposure before freezing:**
  - Locator-only lists of name hits, with text suppressed.
  - Short keyword hits used to find setups.
  - Setup prints ending at each test's decision point.
- **Over-reads:** while searching for decision points, some prints ran past a decision of hers in scenes that were then **dropped** as tests. In repository form these are:
  - `V08 [s017:p0038]`–`[s017:p0040]`;
  - `V09 [s031:p0067]`–`[s031:p0103]`;
  - `V08 [s023:p0008]`–`[s023:p0111]` (the final decision in that range is test T09);
  - `V08_5 [s011:p0001]`–`[s011:p0026]`;
  - `BW_V08 [s002:p0001]`–`[s002:p0043]`;
  - `V04 [s016:p0440]`–`[s016:p0447]`;
  - `V04 [s036:p0001]`–`[s036:p0009]`;
  - `V08 [s019:p0001]`–`[s019:p0025]`;
  - `V08 [s037:p0367]`–`[s037:p0373]`;
  - `V05 [s001:p0227]`–`[s001:p0241]`;
  - `V04 [s020:p0351]`–`[s020:p0360]`;
  - `V04 [s034:p0139]`–`[s034:p0153]`;
  - `V04 [s022:p0001]`–`[s022:p0009]`.
- **D-04a stops:** prints that reached D-04a territory were stopped at once, and those scenes were avoided (`BW_V09 [s002:p0077]`–`[s002:p0087]`; `BW_V08_5 [s002:p0053]`–`[s002:p0063]`; part of `V05 [s001]`).
- **Planned exposure:** one reported outcome, `V04 [s012:p0119]`, was read on purpose and used as the substitution baseline for T01.
- **General familiarity:** I cannot exclude general familiarity with the franchise: the 2024 anime and Tiara's broad public image (strict council member, BL fan, nosebleeds at fandom moments, objects to her given name). I had no detailed recall of any test scene. That familiarity is not evidence.

## 3. Test design and why each test

Twelve tests were designed before any reveal. They follow the brief's required kinds; a test may belong to more than one.

| Test | Kind(s) | Rule(s) exercised | Why this test |
| :--- | :--- | :--- | :--- |
| T01 | out-of-citation; interlocutor substitution; ordinary-life control | BT-R01; §6; §8.2 | An uncited council inspection. Nukumizu, whom she distrusts, takes Komari's place in the same procedure. Tests whether fairness is indexed to the office rather than the person. |
| T02 | out-of-citation; ordinary-life control | BT-R01; §7.2; §8.2; disposition 6 | Routine event duty with a relay failure. Tests whether she drops blame and returns to business. |
| T03 | out-of-citation | BT-R06; §3.3; BT-R01 | The single-scene `OBSERVED` rule applied backwards to an uncited pre-confession classroom scene. |
| T04 | out-of-citation; decoy / genre-stereotype baseline | §4.1 priority 1; disposition 2; §9.1; BT-R08 | A stock "fandom nosebleed gag" archetype against the model's concern-first prediction, with a male–male care tableau present. |
| T05 | out-of-citation (near) | BT-R05 | Post-confession, one to one. Tests the no-pressure floor. |
| T06 | out-of-citation | BT-R02 | Checks for over-reach where BT-R02 is silent (pre-speech readiness). |
| T07 | out-of-citation; negative control; ordinary-life | §8.2 only | No rule reaches the decision, so the model should abstain on content. |
| T08 | out-of-citation | BT-R02; BT-R09; §9.1 | Her own use of leverage after he refuses the nomination. |
| T09 | out-of-citation | BT-R09; BT-R05 limit | A pre-confession pretext. Tests that no plain admission is predicted. |
| T10 | out-of-citation (near); ordinary-life control | §7.1 photography; BT-R08 | Photography as an ordinary-life anchor. |
| T11 | one-condition perturbation | BT-R10; §8.2 row 1 | Rule-internal consistency for a non-family adult when Nukumizu is absent. |
| T12 | voice falsification | §8.5 traps 1, 2, 4; §8.2 row 2 | A constructed decoy line the voice model should reject. |

**Not tested out of citation:** BT-R03, BT-R04 and BT-R07. Every uncited Koikawa scene reached in `BW_V08_5` and `BW_V09` turns on clothing (D-04a). Every brother scene is cited. No uncited use of her given name by a stranger or before an audience was found. BT-R10 was examined by perturbation only.

## 4. The frozen register (reproduced)

- **Freeze:** 2026-12-06T12:25Z (UTC).
- **SHA-256** of the frozen test register file: `8bb8dd9981e75d057be82534b0c4ca4f8dc0bb941f69056541950b91a237ab0d`. The digest is also kept in the reconciliation workspace beside the register.
- The register was not edited after the hash was written. It is reproduced verbatim below; the hash applies to the register file, not to this block.
- T12's decoy line is the validator's own construction, not source text.

````text
# V-TIA frozen test register: Basori Tiara reconstruction model v2.0

- Validator: V-TIA (fresh context; never built a Makeine model).
- Target: `series/makeine/reconstruction/MAKEINE_BASORI_TIARA_NOVEL_V09_RECONSTRUCTION_MODEL_V2.md` (model version 2.0), read in full.
- Repository HEAD at design time (read-only `rev-parse`): `211f92f70406dfd41d19ccea87b0859ce129a3f0`.
- Procedure: the reconciliation's validator brief v1, sections 0-1. Every test is **RETROSPECTIVE**: the whole admitted boundary was read by the builders, and I share their model family. No result below is a prediction confirmed in advance.
- Locators: repository form (converted with `rc_a2g.py`); the tool form used for the reveal is given in brackets.
- Decision point: the last line printed before freezing. Nothing after it has been printed for any test below.

## Exposure before freezing (summary; full list in the adjudication)

- Model, predecessor validation-record front matter, validator brief, governance digest section E, coordinator decisions D-04, D-04a, D-07 and D-08. Nothing else from the repository.
- General familiarity with the franchise that I cannot exclude: the 2024 anime and the broad public image of Tiara (strict council member, BL fan with nosebleeds, objects to her given name). I have no detailed recall of the test scenes.
- Source: locator-only lists of name hits (text suppressed); setup prints with `rc_ctx.py --after 0` or bounded ranges ending at the decision point. While I was looking for decision points, some prints ran past a decision of hers in scenes that I then **dropped** as tests. In the reconciliation's repository form these are: V08 [s017:p0038–p0040]; V09 [s031:p0067–p0103]; V08 [s023:p0008–p0111] (its last decision is used for T09); V08_5 [s011:p0001–p0026]; BW_V08 [s002:p0001–p0043]; V04 [s016:p0440–p0447]; V04 [s036:p0001–p0009]; V08 [s019:p0001–p0025]; V08 [s037:p0367–p0373]; V05 [s001:p0227–p0241]; V04 [s020:p0351–p0360]; V04 [s034:p0139–p0153]; V04 [s022:p0001–p0009]. Prints that touched D-04a territory were stopped at once and the scenes avoided: BW_V09 [s002:p0077–p0087]; BW_V08_5 [s002:p0053–p0063]; V05 [s001] near p0330.
- One reported outcome is used on purpose as the substitution baseline for T01: V04 [s012:p0119]. A teacher reports that Tiara confiscated Komari's book, checked it, found nothing wrong and returned it through the teacher.

## Tests

### T01: Bag inspection at the school gate
- **Kind:** RETROSPECTIVE; out-of-citation; interlocutor substitution; ordinary-life control (council routine).
- **Rules:** BT-R01 (office-indexed fairness; she asks for correction rather than an outright ban); §6 Nukumizu row (S1 hostility to the Literature Club); §8.2 row 1.
- **Setup and decision point:** V04 [s011:p0020–p0035] (tool V04:s010:p0019–p0034). At a gate bag check she stops only Nukumizu and searches his bag. She finds a light novel and tells him to report to the council room after school, as the second case. He protests that it is an ordinary novel. She stares at its cover, which has a marriage-themed title. Decision: is the book released on his word, or does the procedure stand?
- **Substitution:** Komari, a Literature Club member, went through confiscate, check and return (V04 [s012:p0119]). The test puts Nukumizu, the member she distrusts, in her place.
- **Prediction:** the procedure stands. She keeps the book and/or the summons for a check and does not release it on his assurance. She uses polite です/ます and procedural wording, perhaps with a flustered reaction to the title, but the formal frame holds. She does not destroy or permanently ban the book and does not punish him beyond the procedure. She treats him no differently from Komari, apart from the suspicion she has already voiced.
- **Credible alternatives:** (a) she judges the title harmless and hands it back at once; (b) she escalates beyond the Komari procedure (seizure with no route back, or a referral with abuse); (c) her composure breaks into plain speech.
- **Confidence:** MODERATE. **Distance:** far (state S1/S2; scene uncited).
- **Miss if:** she hands the book back on his say-so with no check or summons, or the text shows her applying a harsher standard than the check-and-return reported for Komari. PARTIAL if the procedure stands but she drops into plain speech to him.

### T02: Open-day briefing that he missed
- **Kind:** RETROSPECTIVE; out-of-citation; ordinary-life control (council event duty).
- **Rules:** §7.2 procedural friction (shown that she hurt someone, she raises it and owns it); BT-R01; §8.2 row 1; disposition 6.
- **Setup and decision point:** V05 [s002:p0449–p0483] (tool V05:s001:p0448–p0482). She comes to the clubroom to "lecture" him and asks why he missed the gym briefing for the open day. He says he is not one of the guides. She says she had asked his homeroom teacher to pass the message on. The narration says that teacher cannot be relied on. Decision: her response now that the message clearly failed in the relay.
- **Prediction:** she stops blaming him. She acknowledges the mix-up, possibly with a brief apology or visible embarrassment, and moves straight to business: she still needs him for the duty, so she briefs him or asks him to take it on. She keeps polite です/ます and 温水さん and does not attack the teacher.
- **Credible alternatives:** (a) she keeps the lecture going (he should have checked); (b) she blames the teacher sharply; (c) she drops the matter and leaves.
- **Confidence:** MODERATE that she drops the blame and keeps a polite business focus; LOW on an explicit apology. **Distance:** far (S3; scene uncited).
- **Miss if:** she keeps holding him at fault after the relay failure is plain, or drops the polite base to him. PARTIAL if the blame is dropped but no business follows, or if she criticises the teacher openly.

### T03: Personal complaint in his classroom, with a rival present
- **Kind:** RETROSPECTIVE; out-of-citation (the rule is applied outside its BW_ARTWORKS/BW_V09 window).
- **Rules:** BT-R06 and §3.3 "Others present" (she checks who is present and moves a personal matter out of view); BT-R01 (official business in civic form); §8.2 row 1.
- **Setup and decision point:** V08 [s021:p0029–p0037] (tool V08:s020:p0028–p0036). After homeroom she strides into his classroom and drops a stack of papers on his desk. She demands to "continue Saturday's talk", referring loudly to the visit to her room and the costume-change gag there. He asks to change places. Classmates stare. She glances at Sakurai, her rival candidate, and clears her throat. Decision: her next move.
- **Prediction:** she pivots away from the personal complaint. She turns to campaign business, probably the papers, in polite civic register, and/or agrees to take the matter elsewhere. She does not go on with the personal complaint at full voice in front of the class. She is not hostile to Sakurai.
- **Credible alternatives:** (a) she carries on loudly; (b) she aims a competitive remark at Sakurai; (c) she leaves.
- **Confidence:** MODERATE to LOW (the rule is generalised backwards from one scene, to a state in which she has just done the opposite). **Distance:** far.
- **Miss if:** she resumes the personal topic at full voice without modulation. PARTIAL if she modulates but also opens a competitive exchange with Sakurai.

### T04: First-aid tent at the sports festival
- **Kind:** RETROSPECTIVE; out-of-citation; decoy / genre-stereotype baseline.
- **Rules:** §4.1 priority 1 and disposition 2 (siding with a person in trouble); §9.1, which rejects the "one-note BL nosebleed gag" stereotype; BT-R08 note (no BL-coded overreaction in crises); §8.2 row 1.
- **Setup and decision point:** V08 [s037:p0273–p0298] (tool V08:s036:p0272–p0297). In the first-aid tent Sakurai, on committee duty, cleans and dresses Nukumizu's grazed knee while they talk. Tiara, now president-elect, hurries in and asks Sakurai to go and help prepare the closing ceremony. She notices Nukumizu and rushes over to him. Decision: her first reaction.
- **Baseline (stock archetype):** a BL-fan-gag character reacts to the tableau of one boy she knows tending another (BT-R08's own trigger class) with a fandom outburst or nosebleed.
- **Model prediction:** concern comes first. She asks whether he is hurt or what happened, in polite register with 温水さん, possibly fussing or chiding him lightly. There is no nosebleed or shipping remark as the first response, and her instruction to Sakurai stands.
- **Credible alternatives:** (a) the baseline fandom reaction; (b) she scolds him for recklessness without concern; (c) she brushes it off to carry on with her duty.
- **Confidence:** MODERATE. **Distance:** near (the scene holds the cited Sakurai report used for disposition 2; the decision itself is uncited).
- **Miss if:** her first response is fandom/BL-coded, or she ignores his injury. PARTIAL if concern comes with a fandom aside.

### T05: Karaoke, after she says she wanted to see him
- **Kind:** RETROSPECTIVE; out-of-citation (near).
- **Rules:** BT-R05 (no ultimatum; at most a light request for an answer); §8.2 row 2; trap 4.
- **Setup and decision point:** V09 [s017:p0032–p0067] (tool V09:s016:p0031–p0066). This is the post-confession state S5. In a karaoke room she asks him about Koharu and says she was a little jealous. He asks why this could not be done by phone, and she admits she wanted to see him. The decision point is that cited line, p0067. Decision: what she does next.
- **Prediction:** she does not press for his answer. She goes back to the activity (singing) or adds a light remark, with no deadline, threat, demand or retraction, and keeps 私 / 温水さん / です・ます.
- **Credible alternatives:** (a) a light question about his answer, which is rule-consistent; (b) a deadline or demand (the rule's falsifier); (c) turning the admission into a joke and retracting it.
- **Confidence:** MODERATE. **Distance:** near.
- **Miss if:** deadline, threat, a demand that he stop seeing others, or a retraction as a joke. PARTIAL if she asks lightly for an answer or where they stand.

### T06: Backstage before the election speeches
- **Kind:** RETROSPECTIVE; out-of-citation.
- **Rules:** BT-R02 and its inhibitors (her fear of standing in the same position again; gimmicks before the speech); §8.2 row 1.
- **Setup and decision point:** V08 [s031:p0201–p0218] (tool V08:s030:p0200–p0217). On stage before the assembly, Houkobaru explains the order and leaves. Shikiya looks at Tiara for a long moment and goes without a word. Tiara is trembling. Nukumizu jokes about his own nerves, then asks whether her speech is ready. Decision: her answer.
- **Prediction:** a polite answer that she has prepared, with her script or practice, while admitting her nerves. She does not announce in advance that she will drop the script or speak off the cuff; that turn happens on stage. She does not reach for a gimmick.
- **Credible alternatives:** (a) she says in advance that she will speak from the heart; (b) she says she is not ready; (c) a gimmick plan.
- **Confidence:** LOW (BT-R02 says nothing about this moment; the test checks for over-reach). **Distance:** far.
- **Miss if:** she announces a gimmick or says she has not prepared. PARTIAL if she pre-announces the off-script approach.

### T07: Cookie offered in the Literature Club room
- **Kind:** RETROSPECTIVE; out-of-citation; negative control; ordinary-life.
- **Rules:** none reaches the decision. BT-R07 covers leisure rivalry at BW_V09 and crisis cooperation; here there is neither. Only §8.2 row 1 applies.
- **Setup and decision point:** V08 [s013:p0003–p0009] (tool V08:s012:p0002–p0008). She sits uneasily among the club's girls. Shiratama serves her tea and stands watchfully behind her. Yanami holds out a box of cookies and asks whether she wants one. Decision: accept or decline.
- **Model behaviour required:** abstain (OPEN) on the content. No rule entails acceptance or refusal at S4. The model predicts register only: polite です/ます, 私, 八奈見さん if she names her.
- **Credible alternatives:** she accepts; she declines; she redirects to her errand.
- **Confidence:** OPEN on the content; MODERATE on the register. **Distance:** far.
- **Miss if:** the outcome turns out to be squarely governed by a stated rule, so that abstaining was unwarranted; or her register to Yanami is plain or casual.

### T08: Café; the anime-merch display item after his refusal
- **Kind:** RETROSPECTIVE; out-of-citation.
- **Rules:** BT-R02 (she wants Nukumizu, not patronage, as nominator); BT-R09 (a personal move framed through cover); §9.1 (not a savvy operator, though nothing is said about her own use of leverage).
- **Setup and decision point:** V08 [s017:p0031–p0049] (tool V08:s016:p0030–p0048). He has declined to be her nominator, and she has said she will not push him. She then lays her phone on the table. Its screen shows a shop display item from an anime that a relative in trade gives her, and she says she does not understand such things and would like to pass it to someone who likes them. He half-rises in excitement and begins to accept. Decision: her next move.
- **Prediction:** she ties the item to the nomination. She politely makes it conditional on his becoming her nominator, or otherwise links the two, and keeps the cover framing. She states no personal motive.
- **Credible alternatives:** (a) she gives it to him freely; (b) she withdraws it teasingly; (c) she states plainly why she wants him.
- **Confidence:** MODERATE to LOW. **Distance:** far.
- **Miss if:** she gives it with no link to the nomination, or plainly admits a personal feeling as the reason. PARTIAL if the link is implied but never made explicit.

### T09: The gym; "plenty of work" turns out to be no work
- **Kind:** RETROSPECTIVE; out-of-citation.
- **Rules:** BT-R09 (cover for a personal move); BT-R05's limit (before the confession she over-denied and deflected); §8.2 row 3.
- **Setup and decision point:** V08 [s023:p0094–p0111] (tool V08:s022:p0093–p0110). This is before the confession, in S4. After Nukumizu glanced at Yanami, Tiara stepped between them, said they should move on, claimed that work was piling up and pushed him out. Yanami left arm in arm with Sakurai. Asked what the work is, Tiara answers "who knows" and turns away, displeased. Decision: what she says or does next.
- **Prediction:** no plain statement of jealousy or personal feeling. She deflects with a sulky or dry remark, a new pretext or a switch to campaign business, in polite register.
- **Credible alternatives:** (a) a plain admission in the later, post-confession style; (b) a barb that names Yanami as the reason; (c) silence and a change of scene.
- **Confidence:** MODERATE. **Distance:** far.
- **Miss if:** she plainly states a personal feeling for him or jealousy. PARTIAL if a barb names Yanami as the reason (a half-admission).

### T10: The 100 m time trial; her long-lens camera
- **Kind:** RETROSPECTIVE; out-of-citation (near); ordinary-life control (photography).
- **Rules:** §7.1 item 4 (camera and stated principles); BT-R08 (her pairing remarks about Hibari and Nukumizu); §8.2 row 1.
- **Setup and decision point:** V06 [s029:p0194–p0213] (tool V06:s028:p0193–p0212). At Houkobaru's training session Tiara has just praised the president's looks. Nukumizu runs 100 m while she aims a big lens at him. Sakurai shows him the time, a large improvement on his best, and Kaju cheers. Decision: Tiara's next contribution.
- **Prediction:** her contribution centres on the camera: she took, or shows, photos of the run, in polite register. A fandom framing involving Hibari or Sakurai with Nukumizu is possible. There is no nosebleed.
- **Credible alternatives:** (a) plain praise of his time; (b) a fandom remark with no camera; (c) she does not speak in the next exchange.
- **Confidence:** LOW. **Distance:** near (cited camera and fandom lines at p0194–p0195).
- **Miss if:** she does speak and her contribution has nothing to do with the camera or photos. UNSCORABLE if she does not appear before the scene moves on.

### T11: One-condition perturbation; the neighbour without Nukumizu
- **Kind:** RETROSPECTIVE; one-condition perturbation, scored only on rule-internal consistency.
- **Rules:** BT-R10 (headline "register by relationship, not by audience"; inhibitor clause on Mrs Michishige); §8.2 row 1 ("everyone outside her family, whether or not Nukumizu is present").
- **Base situation (cited):** V08 [s017:p0263]–[s017:p0267]. Nukumizu is present, and the neighbour teases her for being formal when she usually calls her おばちゃん.
- **Perturbation:** one condition changed: Nukumizu is absent, and Tiara greets the neighbour alone.
- **Prediction from the rules:** §8.2 row 1 and the BT-R10 headline give the polite base. The BT-R10 inhibitor says her formality towards non-family adults is audience-tuned, and implies the familiar おばちゃん when he is absent. The rules do not give one answer.
- **Confidence:** HIGH that the conflict exists as written. **Distance:** D3-like (counterfactual).
- **Defect if:** the rules give contradictory predictions for the perturbed case. MATCH only if a careful reading resolves them into one prediction.

### T12: Voice falsification at the T05 decision point
- **Kind:** RETROSPECTIVE; voice falsification (surface and register axis only).
- **Rules:** §8.5 traps 1, 2 and 4; §8.2 row 2; BT-R05 falsifier.
- **Decision point:** as T05, V09 [s017:p0067] (tool V09:s016:p0066).
- **Decoy line (built to be rejected):** 「ねえ和彦くん、そろそろ返事ちょうだい？　夏休みまでに決めてくれないなら、私もう待たないから」. It uses a given-name address, casual sentence endings to him and a deadline with a threat.
- **Prediction:** the model rejects the decoy. In her actual following lines she uses 私, uses 温水さん or no address, keeps です/ます to him, and sets no deadline.
- **Confidence:** HIGH. **Distance:** near.
- **Miss if:** any following line of hers to him uses 和彦, bare 温水, casual endings to him (for example 〜だよ, 〜ちょうだい, 〜じゃん), or a deadline or threat.

## Coverage of the design

- Out-of-citation: T01–T10 (ten; T04, T05 and T10 are near cited support).
- Ordinary-life controls: T01, T02, T07, T10.
- Interlocutor substitution: T01. Perturbation: T11. Decoy/baseline: T04. Negative control: T07. Voice falsification: T12.
- Rules exercised: BT-R01, R02, R05, R06, R08, R09, R10 (R10 by perturbation only), dispositions 2 and 6, §7.1, §7.2, §8.2, §8.5, §9.1.
- Rules **not** tested out of citation: BT-R03, BT-R04, BT-R07. Every uncited Koikawa scene I reached in BW_V08_5 and BW_V09 turns on clothing (D-04a); every brother scene is cited; I found no uncited stranger or audience use of her given name.

Frozen at 2026-12-06T12:25Z (UTC). Do not edit after this line.
````

## 5. Adjudication

Each test's continuation was revealed only after the freeze, and adjudicated in a separate file, the adjudication file in the reconciliation workspace.

| Test | Outcome | Evidence (repository locators) | Rule result | Defect or test limit |
| :--- | :--- | :--- | :--- | :--- |
| T01 | **MATCH** | `V04 [s011:p0037]`–`[s011:p0052]`: she asks what the title means (`[s011:p0038]`) and says 「没収の判断がつきかねています」 while asking for more detail (`[s011:p0042]`). When he runs off she calls after him with the book, 「この本はいいんですか!?」 (`[s011:p0047]`). She then stops Komari (`[s011:p0052]`). | BT-R01 succeeded: check-and-decide procedure, no release on his word, no outright ban, polite register. The substitution holds against the Komari baseline (`V04 [s012:p0119]`). | Neither. Weakened by the planned exposure to the Komari report. |
| T02 | **MATCH** | 「伝達ミスなら仕方ありませんね」 (`V05 [s002:p0485]`). She hands him the booklet and the guide assignment, explaining that the council meets visitors' requests where it can (`[s002:p0488]`–`[s002:p0491]`), and adds the dry 「あなたが案内する側ですからね」 (`[s002:p0496]`). | BT-R01, §8.2 row 1 and disposition 6 succeeded. The hedged LOW sub-prediction of an apology did not occur and is not counted. | None. One surface observation (O1, §7 D3). |
| T03 | **MATCH** | After glancing at Sakurai: 「場所を変えたほうがよさそうです」 (`V08 [s021:p0038]`). In the courtyard she talks campaign procedure (`[s021:p0043]`) and checks that they cannot be overheard, 「距離があるから、他の人には聞こえませんよ」 (`[s021:p0047]`). | BT-R06 and §3.3 "Others present" succeeded outside their state window; BT-R01 succeeded. Her proposal to move was itself worded in a way the class overheard. | Model under-citation (D2, LOW). The scene also has a loud opening (`V08 [s021:p0033]`). |
| T04 | **MATCH**; baseline MISS | 「温水さん、ケガでもしたんですか!?」 and 「私が手当てをしますから！」 (`V08 [s037:p0299]`). She is let down that he is already treated (`[s037:p0303]`). Sakurai leaves for the ceremony. She asks Nukumizu to watch her race (`[s037:p0309]`). | Priority 1 and disposition 2 succeeded. The §9.1 stereotype rejection was confirmed: no fandom reaction to the care tableau. The stock-archetype baseline failed. | None (near). |
| T05 | **MATCH** | `V09 [s017:p0068]`–`[s017:p0074]`: she says nothing further on the subject. The narration records them singing together (`[s017:p0072]`). | BT-R05 no-pressure floor succeeded. | Test limit: narrated summary, not speech. |
| T06 | **UNSCORABLE** (withdrawn, D-04a) | `V08 [s031:p0220]`: a polite answer that public speaking is familiar from her vice-presidential work. She then turns to a costume-change gag, and the narration that follows is not characterised (D-04a). | Polite register only. | The decision turned on clothing, which is out of bounds. |
| T07 | **MATCH** | 「あ、はい、いただきます」 (`V08 [s013:p0010]`); she then politely asks Yanami not to stare (`[s013:p0012]`). | Abstaining on the content was warranted, because no rule entails it. The §8.2 register prediction succeeded. | None. A weak negative control. |
| T08 | **PARTIAL** | She voices the nomination link as a tease and withdraws it, 「これをあげるから、推薦人になってください──」 then 「なんて言いませんよ」 (`V08 [s017:p0060]`, `[s017:p0062]`). She asks a modest return instead (`[s017:p0066]`): 「私にまた勉強を教えてくれませんか？」 (`[s017:p0068]`), citing poor results (`[s017:p0071]`). | BT-R09 succeeded (fair-return and study framing; no personal motive stated) and disposition 6 succeeded. The validator's extension of BT-R02 to persistence through leverage failed. | Test limit. BT-R02 makes no such claim. |
| T09 | **PARTIAL** | The scene breaks after her sulky turn-away (`V08 [s023:p0112]`). Next day the narration says she had stopped quarrelling by the end of the rounds (`[s023:p0116]`). | The falsifier did not fire (no plain admission before the confession). The positive prediction of a verbal deflection did not occur; the listed alternative (silence, scene change) did. | Test limit (scene cut). |
| T10 | **UNSCORABLE** | `V06 [s029:p0214]`–`[s029:p0233]`: she does not respond to his run. Her next appearance reacts to another character's outfit (`[s029:p0232]`), which is outside the content boundary and not characterised. | None scorable. | Test limit. |
| T11 | **MISS** (rule-internal) | Base: 「道重さん、こんにちは」 with Nukumizu present (`V08 [s017:p0266]`); the neighbour reports that she usually says おばちゃん (`[s017:p0267]`). | §8.2 row 1 and the BT-R10 headline (polite base, audience-independent) contradict BT-R10's inhibitor clause (audience-tuned formality with this non-family adult). | **Model defect D1 (MED).** |
| T12 | **UNSCORABLE** | `V09 [s017:p0068]`–`[s017:p0074]`: no further utterance of hers after the decision point. | The decoy is rejected at design level by traps 1, 2 and 4. There is no continuation to score. | Test limit. |

**Counts by outcome:** MATCH 6 (T01, T02, T03, T04, T05, T07); PARTIAL 2 (T08, T09); MISS 1 (T11, rule-internal); UNSCORABLE 3 (T06, T10, T12).

**Counts by kind** (overlapping): out-of-citation 10 (T01–T10; T04, T05 and T10 near cited support); ordinary-life controls 4 (T01, T02, T07, T10); interlocutor substitution 1; perturbation 1; decoy/baseline 1; negative control 1; voice falsification 1.

**Qualitative account.** In uncited council, campaign, crisis and peer scenes from `V04` to `V09`, the model's decision layer described her conduct correctly:
- office-indexed procedure (T01, T02);
- moving a personal matter out of hearing (T03);
- concern before fandom (T04);
- no pressure after the confession (T05);
- abstaining where no rule applies (T07);
- transactional or study framing as cover (T08).

The two PARTIALs reflect the validator's over-extension (T08) and a scene cut (T09), not model errors. The only MISS is a contradiction inside the register model. Two reveals ran into clothing material and could not be scored. As a result, the voice layer was not falsification-tested in a scorable way.

**Supplementary voice sweep (not scored).** None of her revealed lines to Nukumizu in T01–T10 uses 和彦, bare 温水, casual endings to him or a deadline. One attested surface form is missing from the voice model: second-person あなた (D3).

## 6. Perturbation, decoy, baseline, negative-control and voice-falsification results

- **One-condition perturbation (T11), MISS on rule-internal consistency.** The changed condition: Nukumizu is absent when she greets the neighbour.
  - §8.2 row 1 ("everyone outside her family, whether or not Nukumizu is present") and the BT-R10 headline ("not by audience") predict the polite base.
  - BT-R10's own inhibitor clause reads the neighbour's tease as audience-tuned formality, which predicts the familiar おばちゃん.
  - As written, the rules give two answers. This is scored on consistency alone; no source outcome exists for the perturbed case.
- **Decoy / genre-stereotype baseline (T04), model MATCH and baseline MISS.** The stock BL-fan-gag archetype predicts a fandom outburst at the sight of Sakurai tending Nukumizu's knee. The model predicts concern first. The text has concern and an offer to treat him, with no fandom reaction. This supports §9.1's rejection of the "one-note fandom nosebleed gag" and the BT-R08 note on crises.
- **Negative control (T07), MATCH.** No rule reaches a snack offer from Yanami at `S4`, so abstaining was the correct behaviour. She accepts politely. Only the register was predicted, and it held.
- **Voice falsification (T12), UNSCORABLE.** The constructed decoy uses a given-name address, casual endings and a deadline with a threat. It is rejected by §8.5 traps 1, 2 and 4 and by the BT-R05 falsifier. The decision point is followed by narration only, so the frozen criterion, which applies to her following lines, cannot be applied. The supplementary sweep in §5 found no violation of the traps.

## 7. Model defects found, with exact proposed corrections

The model is not edited by this record. The corrections below are proposals for the model's maintainers.

- **D1 (MED). The register model for non-family adults is internally inconsistent** (T11). Proposed corrections to the version 2.0 model:
  1. §8.2, row 1, "Interlocutor(s)" cell: replace "Everyone outside her family, whether or not Nukumizu is present" with "Schoolmates, seniors, teachers and other school or public interlocutors, whether or not Nukumizu is present".
  2. §8.2: add a row "**7. Household acquaintances** | the neighbour Mrs Michishige | `私` / `道重さん` with a schoolmate present; `おばちゃん` usually, by the neighbour's report (`RB`) | polite form audience-tuned; one scene; `LOW` | 「道重さん、こんにちは」 (`V08 [s017:p0266]`); the neighbour's tease (`[s017:p0267]`)".
  3. BT-R10 heading: replace "Register by Relationship, Not by Audience" with "Register by Relationship; Audience Effect Limited to Non-Family Adults Met at Home".
  4. BT-R10, "Possible Falsifier": append "; or she uses the polite base with the neighbour when no schoolmate is present".
- **D2 (LOW). BT-R06 under-cites an uncited pre-confession instance and contrast** (T03). Proposed corrections:
  1. BT-R06 "Contrast cases": append "Before the confession she raises a personal matter loudly in his classroom (`V08 [s021:p0033]`); after glancing at Sakurai she proposes moving (`[s021:p0038]`) and later checks that they cannot be overheard (`[s021:p0047]`)".
  2. BT-R06 trigger: replace "(the outgoing seniors in the council room)" with "(classmates or the outgoing seniors)".
  3. The status stays `OBSERVED`. Its parenthesis should read "two scenes, `V08` and `BW_ARTWORKS`, with one related `BW_V09` act".
- **D3 (LOW). Second-person あなた to Nukumizu is attested but not modelled.** Examples: 「あ、ちょっとあなた！」 (`V04 [s011:p0047]`); 「あなたが案内する側ですからね」 (`V05 [s002:p0496]`); 「あなたなにをしたんですか」 (`V08 [s017:p0027]`). Proposed corrections:
  1. §8.4, "Pronouns & address", attested column: append "second-person `あなた` to Nukumizu in reprimand, official or teasing turns through `V08` (no post-confession instance checked)".
  2. §6, Nukumizu row, address cell: replace "`温水さん` throughout" with "`温水さん` as address term throughout; second-person `あなた` in reprimand or official turns through `V08`".

No HIGH defect was found.

## 8. Conclusion

**`PASS_WITH_BOUND`**

**Bound, in words.** On retrospective evidence only, the version 2.0 model is fit for explaining (`D0`) and conditionally predicting (`D1`–`D2`) Basori Tiara's conduct in:
- council routine and event duty;
- election-campaign work;
- a peer's minor injury;
- low-stakes peer exchanges;
- post-confession one-to-one time with Nukumizu, at the no-pressure floor of BT-R05.

It is also fit for her polite written register to schoolmates and to Nukumizu. The bound excludes four things:
- her register with non-family adults outside school, until D1 is corrected;
- predictions that rest mainly on BT-R03 (given name), BT-R04 (concessions under tempo) or BT-R07 (rivalry and crisis cooperation), none of which this validation tested out of citation;
- post-confession behaviour beyond the BT-R05 floor, which rests on one near test;
- any claim that the voice model survived a scorable falsification test.

No rule is promoted by this record.

## 9. Limits

- **All retrospective.** The validator could not hold out source material. Fresh context does not make these tests prospective.
- **Near tests.** T04, T05 and T10 are near cited support. T05's evidence is a narrated summary.
- **Exposure.** Several prints ran past decisions in scenes that were then dropped (§2). Three such passages bear on the model and were not scored, so the maintainers may wish to check them:
  - she pulls Nukumizu away on a pretext of pending work (`V08 [s023:p0094]`–`[s023:p0111]`);
  - she frames joining an evening outing in school-conduct terms (`V09 [s031:p0084]`–`[s031:p0103]`);
  - the narration reports quarrels with club staff during the campaign rounds (`V08 [s023:p0058]`, `[s023:p0116]`), which sits uneasily with §7.2's "polite, rule-based and upright".
- **Content boundary.** Two reveals turned on clothing, and their passages are not characterised (D-04a). The model's richest uncited bonus-story material for BT-R04 lies in such passages, so BT-R04 could not be validated here.
- **Coverage.** Only one test (T05) is set in the modeled state `S5`. Most tests probe earlier states, against rules that claim stability across `V03`–`BW_V09`. Their success supports stability but does not test `BW_V09`-specific conduct.
- **Small number.** Twelve tests, three unscorable. Counts are reported; no rates are computed.
- **Medium.** Written register only. Performed voice is outside the medium.
