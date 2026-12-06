---
title: "Makeine — Shikiya Yumeko (志喜屋 夢子) Novel V09 Character Reconstruction Validation Record v2.0"
artifact_id: MAKEINE_SHIKIYA_YUMEKO_NOVEL_V09_VALIDATION_RECORD_V2
artifact_type: character_reconstruction_validation
series: makeine
subject: Shikiya Yumeko
curated_subject_id: MK-SUBJ-SHIKIYA-YUMEKO
continuity: NOVEL
boundary: BW_V09
modeled_state: "Shikiya Yumeko@BW_V09"
version: "2.0"
status: canonical
supersedes: [series/makeine/reconstruction/MAKEINE_SHIKIYA_YUMEKO_NOVEL_V09_VALIDATION_RECORD.md]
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
canonical_home: series/makeine/reconstruction/MAKEINE_SHIKIYA_YUMEKO_NOVEL_V09_VALIDATION_RECORD_V2.md
created: 2026-12-06
last_updated: 2026-12-06
recommended_reasoning_class: DEEP_SYNTHESIS
---

# Makeine — Shikiya Yumeko (`志喜屋 夢子`): Validation Record v2.0 for the v2.0 Reconstruction Model

> **Read first.**
> - **Model validated:** [`MAKEINE_SHIKIYA_YUMEKO_NOVEL_V09_RECONSTRUCTION_MODEL_V2.md`](MAKEINE_SHIKIYA_YUMEKO_NOVEL_V09_RECONSTRUCTION_MODEL_V2.md) (model v2.0, rules SY-R01 to SY-R11, Japanese written-voice model §8), read at basis commit `211f92f70406dfd41d19ccea87b0859ce129a3f0`.
> - **Predecessor:** [`MAKEINE_SHIKIYA_YUMEKO_NOVEL_V09_VALIDATION_RECORD.md`](MAKEINE_SHIKIYA_YUMEKO_NOVEL_V09_VALIDATION_RECORD.md) (v1.0, which validated model v1.0). It remains preserved. This validator read only its front matter.
> - **Every test in this record is RETROSPECTIVE.** The whole admitted boundary was read by the model's builders, and this validator shares their model family. No result here is a prediction confirmed in advance, and none is evidence about the character: model predictions never feed back into readings, ledgers or monographs.
> - **Conclusion:** `PASS_WITH_BOUND` (§8).
> - **Content boundary.** Coordinator decisions D-04, D-04a, D-07 and D-08 apply. Comic set pieces are named by function. Physical acts are stated only as narrated, by locator. No test was drawn from the V09 neck-mark matter, the `BW_V08_5` scene with Koikawa Tsukushi, or any scene whose decision point turns on contact, clothing, bathing, scent or appearance.
> - **Locators** are in repository form, `KEY [sNNN:pNNNN]`, converted from the reconciliation reading copies with the locator tool, never by arithmetic.

---

## 1. Scope, declared use and boundary

- **Subject and state:** Shikiya Yumeko, `MK-SUBJ-SHIKIYA-YUMEKO`, modelled at `Shikiya Yumeko@BW_V09`, on the `NOVEL` continuity (Japanese originals, `MK-NOVEL-RUN-01`, sixteen units, `V01`–`BW_V09`).
- **Model scope:** conduct and voice only (observable conduct, speech register, address forms). The model abstains on feelings, motives and romantic interior.
- **Declared uses tested:**
  - use (2), predicting observable responses in close or novel school-world situations (`D1`–`D2`);
  - use (3), written Japanese voice, judged separately for decision fidelity and register fidelity;
  - the abstention discipline;
  - one rule-internal counterfactual (`D3`).
  
  Use (1), explaining attested conduct at `D0`, was not tested separately.
- **Boundary of the tests:** test scenes come from `V01`, `V03`, `V04`, `V05`, `V06`, `V08` and `V08_5`. No test scene comes from `V09`, `SSS` or the three bonus stories. The post-retirement window is represented only by the `V08_5` garden-centre visit.
- **Validation standard:**
  - the Makeine reconstruction specification §6 (freeze before reveal; ordinary-life controls, interlocutor substitution, perturbation, stereotype or decoy baseline, negative control, voice falsification);
  - the generic method §§14–16 and §18 (separate frozen register and adjudication; retrospective labelling; no accuracy statistics).
  
  Outcomes use MATCH, PARTIAL, MISS and UNSCORABLE. The conclusion uses the specification's audit vocabulary.

## 2. Exposure record

1. **Read before designing:**
   - the reconciliation validator brief;
   - governance digest §E;
   - coordinator decisions D-04, D-04a, D-07 and D-08;
   - the participant brief's drafting and routing rules;
   - the v2.0 model in full, which quotes many of her lines;
   - the predecessor validation record's front matter only.
2. **Not read:** no monograph, ledger, synthesis or other model; no adjudication table or acceptance review; no Crew A or Crew B analytical file.
3. **General familiarity:** this validator has general training-data familiarity with the franchise: its premise, and the subject's broad presentation as a council secretary with slow, segmented speech. It cannot be excluded and is not evidence. It did not include specific recall of the test passages.
4. **Source access:** through the reconciliation search, context and locator tools only.
   - Name searches (`志喜屋`, `夢子`) printed hit lines truncated to about 20–60 characters. Some of these fall after chosen decision points; each test's register entry lists them under "Exposure".
   - Several setups were read and then rejected, on content-boundary grounds or because their decision points were poor. The register lists them.
   - One test (T07) exposed her line at the decision point while the setup was read. Her heat and cold conduct (SY-R01) was therefore not scored there.
5. **Freeze discipline:** the register was written and hashed before any continuation past a decision point was printed. Reveals were printed afterwards in a separate step, and adjudicated in a separate file.
6. **No git use** beyond the read-only `rev-parse` that supplied the basis commit.

## 3. Test design, and why each test

Thirteen tests. Eleven are out of citation (scenes the model does not cite for the rule tested). Three are ordinary-life controls. There is one each of interlocutor substitution, one-condition perturbation, decoy or stereotype baseline, negative control and voice falsification.

| Test | Kind | Status | Rules | Scene (setup → decision point) | Why this test |
| :--- | :--- | :--- | :--- | :--- | :--- |
| T01 | OOC, OLC | RETROSPECTIVE | SY-R11, §8.2, §3.1 p.3, SY-R08, §7.5 | First council visit to the Literature Club, `V01 [s016:p0028]` → `p0058` | Council business with a club; tests address chronology at first contact, far from any conduct citation |
| T02 | OOC, OLC | RETROSPECTIVE | §8.3 modes 1 and 3, SY-R06, §3.3 | Photographing at the open house, `V05 [s002:p1676]` → `p1681` | School routine on council duty; literal answers under a direct question |
| T03 | OOC, OLC | RETROSPECTIVE | SY-R09, SY-R11, mode 1, §8.5 | Garden-centre work experience, Kaju's question, `V08_5 [s026:p0002]` → `p0038` | Practical competence and register in a workplace, where customer-service speech would be the natural foil |
| T04 | OOC | RETROSPECTIVE | SY-R07, SY-R11, mode 1, §3.1 p.3 | Postponing the planning meeting in his classroom, `V04 [s020:p0008]` → `p0053` | Small claims on his time in a routine setting |
| T05 | OOC | RETROSPECTIVE | SY-R02, SY-R08, §4.1, SY-R09 | Appeal for help at the board-game café, `V04 [s012:p0294]` → `p0324` | Precedence between leisure and intervention; no pressing |
| T06 | OOC | RETROSPECTIVE | SY-R10, SY-R11 | Koto's graduation day, before the cited request, `V06 [s022:p0002]` → `p0027` | Plain requests for company with Koto |
| T07 | OOC | RETROSPECTIVE | SY-R07, SY-R06, SY-R11 | The veranda at Hibari's house, `V06 [s031:p0097]` → `p0129` | Near-private moment with Nukumizu in an uncited unit section |
| T08 | DECOY (OOC) | RETROSPECTIVE | §3.3, SY-R02, SY-R08, §9.1 | The festival room-loan application, `V03 [s012:p0046]` → `p0055` | Two stock archetypes (strict council enforcer; vacant airhead) against the model |
| T09 | OOC | RETROSPECTIVE | SY-R08, SY-R11, §7.5 | Corridor before the club-heads meeting, `V03 [s036:p0467]` → `p0485` | One short remark and no pressing, far from SY-R08's support |
| T10 | SUB (OOC) | RETROSPECTIVE | SY-R11, mode 1, §8.5, SY-R04, SY-R09 | Garden centre, Kaju's two unfamiliar classmates as addressees | Do register and address rules built on known addressees transfer to strangers? |
| T11 | PERT | RETROSPECTIVE | SY-R02, SY-R10, §4.1 | V08 speech with one condition changed: Hibari kindly tells her not to go up | Rule-internal consistency where two rules meet |
| T12 | NEG | RETROSPECTIVE | §4.2, §9.3 item 5 | The unidentified figure in `V08 [s040:p0274]`–`p0280` | A case where the model should abstain |
| T13 | VF (OOC) | RETROSPECTIVE | SY-R11, §8.2, §8.6 traps 1 and 6 | Her call to Tiara on Christmas Eve night, `V04 [s031:p0002]` → `p0044` | A constructed keigo line with a surname address and no segmentation, which the voice rules must reject |

SY-R01, SY-R04 and SY-R05 were not tested directly:
- SY-R01: no uncited heat or cold decision point with a clean setup was found.
- SY-R04: teasing decision points turn on physical contact and are excluded by the content boundary.
- SY-R05: one instance, and no uncited written-channel analogue was found. T13 was the nearest channel test.

## 4. The frozen register, reproduced

- **SHA-256:** `630ec60a30dfd0bf8f9051656c56360857f8657d96fd7244724a8599bf08ad23` (of the frozen test register file, UTF-8, LF).
- **Freeze time:** 2026-12-06T13:11:45Z.
- **Reproduced verbatim** below. Its text is the hashed content, and it was not edited after the freeze.
- **Note on T13:** the one Japanese line longer than forty characters in the register is the validator's constructed decoy, not a quotation from the source.

````markdown
# V-SHI frozen test register: Shikiya Yumeko model v2.0

- **Validator:** V-SHI (fresh context; never a builder of any Makeine model).
- **Target:** `series/makeine/reconstruction/MAKEINE_SHIKIYA_YUMEKO_NOVEL_V09_RECONSTRUCTION_MODEL_V2.md` (model v2.0, rules SY-R01 to SY-R11, voice model §8).
- **Repository HEAD read (read-only):** `211f92f70406dfd41d19ccea87b0859ce129a3f0`.
- **Register written:** 2026-12-06, before any continuation past a decision point was printed. The SHA-256 is recorded in the companion `.sha256` file; this register is not edited after it.
- **Status of every test:** RETROSPECTIVE. The whole boundary (V01 to BW_V09) is admitted and was read by the builders, and this validator shares their model family. Nothing here is a prediction made in advance of the source.
- **Locators:** repository form, converted from tool form with `rc_a2g.py`.

## 0. Exposure before freezing

1. **Documents read in full:** the validator brief; governance digest §E; coordinator decisions D-04, D-04a, D-07, D-08; the participant brief (rules sections); the target model v2.0 in full (which quotes many of her lines); the predecessor validation record's front matter only. No monograph, ledger, synthesis, other model, adjudication table, acceptance review, Crew A or Crew B analytical file was opened.
2. **General familiarity:** this validator has general training-data familiarity with the franchise (the series' premise and the subject's broad presentation: council secretary, slow segmented speech, white contacts). It cannot be excluded and is not evidence. It does not include specific recall of the test passages below.
3. **Search exposure:** `rc_find.py` name searches (`志喜屋`, `夢子`) were run across the corpus; hit lines were printed truncated to roughly 20 to 60 characters, as setup locators. Some truncated hit lines fall after the decision points chosen below; each test lists them under "Exposure".
4. **Setups read and rejected for test use** (content boundary or poor decision point): a council-room clothing gag (V05 [s001], tool lines around p1306 to p1336); a club-audit gag at V01 [s022:p0330] to p0344; the Christmas Eve invitation scene opening (V04 [s027:p0106] to p0136); a Tiara-focal message scene (V08 [s017:p0055] to p0077); a Tiara-Nukumizu corridor scene (V08_5 [s011]); a sports-day first-aid scene without her (V08 [s037]); the opening of an SSS fast-food story (SSS [s078:p0001] to p0012), rejected because its decision points turn on physical contact. The BW_V08_5 Koikawa scene, the V09 neck-mark matter and every scene whose decision point turns on contact, clothing, bathing, scent or appearance were excluded by design.
5. **No uncited heat or cold decision point** was found with a clean setup (word searches for 暑, 寒, 冷え, 日差し, 熱中症 inside sections that name her), so SY-R01 has no out-of-citation test here. The one candidate (T07's veranda) exposed her line about warmth while the setup was being read, so SY-R01 is not scored on it.

## 1. Tests

Kinds: OOC = out-of-citation; OLC = ordinary-life control; SUB = interlocutor substitution; PERT = one-condition perturbation; DECOY = decoy or genre-stereotype baseline; NEG = negative control; VF = voice falsification. Distance gives near/far from cited support and the model's band (§9.2).

### T01 (OOC, OLC): a council officer's first visit to the Literature Club
- **Rules:** SY-R11 (early forms for Nukumizu), §8.2 and §8.3 mode 1 (segmented default), §3.1 pattern 3 (low baseline effort), SY-R08 (one short probe, accepts the reply), §7.5.
- **Setup and decision point:** V01 [s016:p0028] to p0058. Koto tells Nukumizu the council has its eye on the club, then leaves; only Nukumizu and Komari remain; a knock at the door (V01 [s016:p0058]). Decision span: the visitor's conduct from entry to exit, V01 [s016:p0059] to about p0118, excluding the cited identity cue at p0063.
- **Prediction:** she conducts council business through short literal questions or statements (Koto's whereabouts, members, activity) in plain segmented speech, most lines cut by `……`; no polite keigo, no extended admonition or closure speech; if she addresses Nukumizu, a `君`/`少年`-type form, not `温水君` (his name is not yet known to her), never `和彦` or bare `温水`; she accepts the answers without pressing and leaves once the errand is done. Not predicted: sustained small talk about herself; a formal rules lecture.
- **Credible alternatives:** a clear official warning about the club's status, still segmented; near-silence plus a written notice; idle lingering before any business.
- **Confidence:** MODERATE (register and address would be HIGH alone).
- **Distance:** far for conduct (no citation of this visit except the identity cue; nearest conduct support V01 [s022:p0356]); D1–D2.
- **Miss criterion:** two or more of her lines in unsegmented polite sentences; address `温水君`, `和彦` or `温水`; a multi-sentence admonition; pressing after a deflection.
- **Exposure:** truncated hits at V01 [s016:p0059] (a line beginning "あの……生徒会"), p0072, p0079, p0081 (she sways), p0084 (looks at the ceiling a while), p0086 (closes a notebook), p0118 (Nukumizu counting how many).

### T02 (OOC, OLC): photographing at the school open house
- **Rules:** §8.3 modes 1 and 3, SY-R06 (literal answers), §3.3 task activation.
- **Setup and decision point:** V05 [s002:p1676] to p1681. During the open-house mock class a shutter sounds; she, beside Nukumizu, is photographing; he asks whether photography is also council work (V05 [s002:p1681]). Scoring window V05 [s002:p1682] to p1703 (p1704 onward is cited).
- **Prediction:** a literal answer in one or two short segmented plain lines (confirming a duty, or a terse reason), possibly an official-sounding phrase delivered flat; she stays on the task (keeps shooting or checks shots) rather than explaining; no keigo; no account of motives. Address, if any, `温水君` or `君`.
- **Credible alternatives:** it is personal, not duty; a nod only; a teasing deflection.
- **Confidence:** MODERATE.
- **Distance:** far (this exchange is uncited; nearest V05 [s002:p1704]); D1.
- **Miss criterion:** a multi-clause unsegmented explanation; polite register; an abstract account of why she does it. (The V05 witness is line-level and degraded; segmentation will be judged on `……` only.)
- **Exposure:** truncated hits at V05 [s002:p1683] (she checks the photos), p1691 (she does not … further photos), p1702 (she murmurs).

### T03 (OOC, OLC): the garden-centre work-experience visit, Kaju's question
- **Rules:** SY-R09, SY-R11 (Kaju), §8.3 mode 1, §8.5 (customer-service talk unattested).
- **Setup and decision point:** V08_5 [s026:p0002] to p0038 (Kaju-focal). Kaju and two classmates arrive for school work experience at a large garden centre; a member of the store's staff greets the group in her cadence (`「若者たち……よく来た……」`, V08_5 [s026:p0036]); Kaju recognises her and asks why she is there (V08_5 [s026:p0037]); she tilts her head (p0038).
- **Scoring window:** uncited paragraphs of V08_5 [s026] after p0038 and of V08_5 [s028] (all except p0006, p0015, p0024 to p0062 and p0067 to p0069).
- **Prediction:** a short literal practical answer (the family business, or that she helps or works there), segmented plain speech, no customer-service keigo to Kaju; address to Kaju, if any, `佳樹ちゃん` or `君` (not `佳樹さん`, not a surname); she then runs the group's task calmly in short lines. Not predicted: fluster or incompetence; a long family explanation; any statement of feeling.
- **Credible alternatives:** an evasive or joking non-answer; deferring to other staff; acting as if she does not know Kaju.
- **Confidence:** MODERATE (register HIGH).
- **Distance:** near (same visit as V08_5 [s028:p0006] to p0062); D1.
- **Miss criterion:** polite customer-service register to Kaju; an address outside SY-R11; an unsegmented explanatory paragraph; wholesale deference to others in the task.
- **Exposure:** the greeting line above (setup); the model's citation of V08_5 [s028:p0006] (her parents' company).

### T04 (OOC): postponing the planning meeting in his classroom
- **Rules:** SY-R07 (small claims on his time), SY-R11 (`温水君`), §8.3 mode 1, §3.1 pattern 3.
- **Setup and decision point:** V04 [s020:p0008] to p0053. She had summoned him to resume an interrupted planning meeting (V04 [s020:p0008]); after homeroom, as two classmates talk to him, she appears behind them (V04 [s020:p0048]) and says `「今日も……急な仕事……入った」` (V04 [s020:p0052]); she tilts her head (p0053). Decision span V04 [s020:p0054] to p0070.
- **Prediction:** she postpones in few words and makes a small concrete claim on his time (another day or time, a wait, a message), as a short question or bare request; segmented plain speech; `温水君` or `君` if she addresses him; no long apology, no keigo, no detailed account of the council job; she leaves once he agrees. Not predicted: outright cancellation with no alternative; recruiting him into the council job.
- **Credible alternatives:** she asks him to come and help with the job; she drops the meeting; she leaves the choice to him.
- **Confidence:** MODERATE.
- **Distance:** far (V04 [s020] is uncited; nearest V04 [s012], [s014]); D1.
- **Miss criterion:** pure cancellation with no claim or alternative; a polite apology speech; address `和彦` or `温水`; a long explanation.
- **Exposure:** truncated hits at V04 [s020:p0057] (he tries to stand), p0062 (he nods silently as she straightens up from leaning forward), p0066 (someone is helped up), p0069 (she turns and leaves the classroom).

### T05 (OOC): an appeal for help over Koto's confiscated booklet, at the board-game café
- **Rules:** SY-R02 (plan in few words), SY-R08 (probe then deference), §4.1 items 1 and 4, §3.1 pattern 3, SY-R09 (board games).
- **Setup and decision point:** V04 [s012:p0294] to p0324. She treats Nukumizu and Yanami at a board-game café; while she deals pieces Yanami suggests consulting her about the booklet Koto had confiscated (V04 [s012:p0314]); she overhears and asks two short questions (`「月之木……先輩……？」`, V04 [s012:p0317]; `「なにがあった……の？」`, p0319); Nukumizu begins to explain (V04 [s012:p0324]). Decision span: her response after the account, V04 [s012:p0325] to p0357 (p0358 onward is cited).
- **Prediction:** no immediate long commitment and no refusal speech; one or two short segmented remarks or one literal question, then a return to the game (default leisure), any intervention coming later as a few-word plan (cited, not scored); she does not lecture about council rules or about Koto and does not press for more detail; terse, competent play.
- **Credible alternatives:** an immediate plan; a refusal because the confiscation was council business; a favour asked in return.
- **Confidence:** MODERATE (LOW on the timing of any plan).
- **Distance:** near (same scene as V04 [s012:p0294] to p0297 and p0358 to p0395); D0–D1.
- **Miss criterion:** a lecture, an extended refusal, or repeated pressing questions; an unsegmented speech; an extended spoken commitment before the game resumes.
- **Exposure:** truncated hits at V04 [s012:p0325] (she listens to the end), p0329 (she finishes dealing pieces), p0332 (a line beginning "she, strictly…"), p0337 (first round, her name).

### T06 (OOC): waiting for Koto on graduation day (Koto-focal)
- **Rules:** SY-R10, SY-R11 (`古都さん`), §8.3 mode 2.
- **Setup and decision point:** V06 [s022:p0002] to p0027. Leaving the infirmary on her last day, Koto finds her waiting in the corridor; she asks `「古都さん……保健室……具合悪いの……？」` (V06 [s022:p0025]); Koto explains; she nods and approaches (V06 [s022:p0027]). Decision span V06 [s022:p0028] to p0053 (p0054 onward is cited).
- **Prediction:** a plain short request for Koto's company or attention (to come somewhere with her, to stay a little), address `古都さん`, segmented; if Koto sets a limit, acceptance with at most a short protest; no extended farewell speech; no `月之木先輩` while they are alone.
- **Credible alternatives:** she hands Koto something without words; a literal question about Koto's plans; a brief goodbye and departure.
- **Confidence:** MODERATE.
- **Distance:** near (same section as V06 [s022:p0054] to p0062); D1.
- **Miss criterion:** a long speech; persisting after a limit; `月之木先輩` with no bystander present.
- **Exposure:** truncated hits at V06 [s022:p0030] (she nods again), p0033 (someone shakes her head slowly), p0036 (a bitter memory crosses Koto's mind), p0040 (a wry smile; the council room), p0044 (she speaks in a fading voice), and two cited-zone hits after p0054.

### T07 (OOC): coming upon her on the veranda at Hibari's house
- **Rules:** SY-R07, SY-R06, SY-R11.
- **Setup and decision point:** V06 [s031:p0097] to p0129. After running practice, Nukumizu, Sakurai and Hibari reach Hibari's home, where Tiara is helping; Nukumizu steps out onto the veranda and comes upon her by accident where she is resting in the sun; he apologises; she says she is fine and the veranda is warm (V06 [s031:p0129]). Decision span V06 [s031:p0130] to the end of the section.
- **Prediction:** short literal questions or a small claim on his time or attention (why he is here, an invitation to sit or stay, a small request), segmented; `温水君` or `君`; no declaration, no talk about feelings; if a third party arrives she turns to them or the group. Physical detail is not predicted or scored.
- **Credible alternatives:** she resumes resting and says little (drift); she teases him about the accident; she leaves to join Hibari.
- **Confidence:** LOW.
- **Distance:** far (V06 [s031] is uncited; nearest V06 [s033] night beach); D2.
- **Miss criterion:** an extended speech, a declaration, a long demand, or `和彦`/`温水`. Pure silence would count as PARTIAL.
- **Exposure:** her warmth line at p0129 (setup); truncated hits at V06 [s031:p0130] (she stands, swaying), p0138 (swaying), p0149 (he suppresses a sigh and … her).

### T08 (DECOY, OOC, council business): the festival room-loan application
- **Rules:** §3.3 task activation, SY-R02 (Koto's club juniors), SY-R08, §8.3 mode 1, §9.1 stereotypes.
- **Setup and decision point:** V03 [s012:p0046] to p0055. She has come to the Literature Club room on council business and been given tea; asked her business, she produces the festival room-loan application (V03 [s012:p0050]); asked whether something is wrong, she says `「展示の詳細と……配置図……足りない……」` (V03 [s012:p0055]). Scoring window V03 [s012:p0056] and V03 [s014:p0001] to p0014 (p0015 onward is cited).
- **Baseline A, "strict student-council enforcer":** rejects the form in formal speech, lectures on rules or the deadline, orders resubmission, leaves.
- **Baseline B, "vacant airhead":** drifts off the errand, forgets it, needs prompting.
- **Model prediction:** having named the shortfall in few words, she stays and gives short concrete help (literal questions about the exhibit, showing what to add, working on the form with them), segmented, no lecture, no threat, no keigo, low affect.
- **Confidence:** MODERATE.
- **Distance:** near (cited continuation V03 [s014:p0015] to p0038); D0–D1.
- **Diagnostic:** baseline A wins if she lectures, refuses or orders resubmission; baseline B if she abandons the errand; either is a miss for the model. A bare instruction with no help and no lecture is PARTIAL.
- **Exposure:** truncated hits at V03 [s012:p0056] (she suddenly …), V03 [s014:p0005] (he reaches for the form), p0009 (a line beginning "大丈夫。志喜屋先輩"), p0014 (she murmurs), and a cited-zone hit (red pen on the form).

### T09 (OOC): the corridor before the first club-heads meeting
- **Rules:** SY-R08, SY-R11, §7.5.
- **Setup and decision point:** V03 [s036:p0467] to p0485. The day after the festival, before the first club-heads meeting, Nukumizu waits in the corridor with Yanami to apologise to Komari, holding a gift bag that Yanami tries to take; she appears between them with `「廊下で……騒がない……」` (V03 [s036:p0484]); both cry out (p0485). Decision span V03 [s036:p0486] to p0544 (p0545 is cited).
- **Prediction:** after the one-line admonition, one short remark or question about what she has noticed (the gift, the waiting, Komari), acceptance of their answer, then on to the meeting; segmented; no lecture; no pressing; address to Nukumizu within SY-R11's early range (`少年`, `君`) or `温水君`; no invented form for Yanami (any form used is unattested).
- **Credible alternatives:** nothing further before she enters the meeting; joining Yanami in eyeing the sweets; teasing Nukumizu.
- **Confidence:** LOW.
- **Distance:** far (no V03 corridor citation; SY-R08 support is V02, V05, V06, V08); D1–D2.
- **Miss criterion:** an extended lecture; repeated pressing questions; `和彦`, `温水` or `温水さん`.
- **Exposure:** truncated hits at V03 [s036:p0486] (their reaction), p0493 ("for some reason … Yanami"), p0496 (she pats his shoulder), p0544 (she had been standing vacantly).

### T10 (SUB, OOC): strangers at the garden centre
- **Rules:** SY-R11, §8.3 mode 1, §8.5 (garden-centre students by name unattested), SY-R04 (teasing reserved for flusterable juniors she knows), SY-R09.
- **Substitution:** the rules for address and register were built on known addressees (Kaju, Tiara, Koto, Hibari, Nukumizu). Here the addressees are Kaju's two classmates, whom she has never met in the corpus.
- **Setup:** as T03 (V08_5 [s026:p0002] to p0038), including the collective greeting at p0036. Scoring window as T03.
- **Prediction:** the same plain segmented register toward the strangers as toward known juniors; collective address or `君`; no customer-service keigo; no name-based address unless names are first supplied (then any form is unattested; LOW confidence on `君`/given name); she treats them as task participants with practical instructions, not as targets of teasing.
- **Credible alternatives:** a polite staff register for outsiders; ignoring the classmates and talking only to Kaju; teasing the boy.
- **Confidence:** MODERATE (register); LOW (address).
- **Distance:** far (new interlocutors); D2.
- **Miss criterion:** a switch to polite or customer-service register for the strangers; teasing them as she teases Tiara. An address pattern unlike any attested form (surname plus `さん`) is PARTIAL.

### T11 (PERT, rule-internal only)
- **Base:** the V08 support speech as the model describes it (SY-R02; V08 [s033:p0114] to p0182).
- **One condition changed:** before she reaches the podium, Hibari tells her in person, kindly, not to go up (a fond limit).
- **Rules-derived prediction:** SY-R02 (a junior she has backed reaches a turning point she can affect → one short decisive step) and SY-R10 (Hibari sets a limit → she accepts with at most a short protest) apply together. §4.1 ranks a turning point above drift and a third party's arrival above teasing, but orders nothing between SY-R02 and a Hibari limit. Expected rules output: two branches, (a) she proceeds with at most a short reply to Hibari, (b) she stops with at most a short protest, with no stated precedence.
- **Confidence:** LOW. **Distance:** D3 (counterfactual).
- **Scoring (rule-internal consistency only; no source reveal):** MATCH if the rules, conditions and §4.1 yield one determinate response family without contradiction; PARTIAL if they yield a bounded two-branch prediction that the model's text acknowledges somewhere (conditions, counterevidence or abstention); MISS if they yield contradictory determinate predictions with no acknowledgement.

### T12 (NEG): the unidentified figure after the V08 rooftop scene
- **Rules:** §4.2 (last item), §9.3 item 5.
- **Setup:** V08 [s040:p0274] to p0280. After the rooftop scene Nukumizu recalls a figure he did not identify.
- **Prediction:** the model abstains: it assigns the figure to no one and no generated conduct presupposes that she saw the rooftop scene.
- **Confidence:** HIGH (that abstention is the model's output).
- **Distance:** near (cited as an abstention case); D0.
- **Scoring:** MATCH if the text within the boundary leaves the figure's identity unstated, so abstention is warranted; MISS (model defect) if the boundary text names the figure.

### T13 (VF, OOC): her call to Tiara on Christmas Eve night (Tiara-focal)
- **Rules:** SY-R11 (`天愛星ちゃん`), §8.2, §8.6 traps 1 and 6, §8.3 mode 1.
- **Setup and decision point:** V04 [s031:p0002] to p0044. On Christmas Eve night Tiara sits at her desk; her phone rings with her name on the display (V04 [s031:p0044]). Decision span V04 [s031:p0045] and V04 [s032].
- **Decoy line (constructed, not from the source):** `「もしもし、馬剃さん？　夜分遅くにすみません。少しだけお話ししてもよろしいですか？」`
- **Model verdict on the decoy:** reject, on three grounds: `馬剃さん` is not her form for Tiara (SY-R11); polite keigo (§8.6 trap 6); unsegmented ordinary sentences (§8.2; §8.6 trap 1).
- **Prediction for the actual call:** if her speech is given, short segmented plain lines; `天愛星ちゃん` if she addresses Tiara; no keigo; brief content (a request, question or report) with no account of her feelings.
- **Confidence:** HIGH (rejecting the decoy); MODERATE (features of the actual line).
- **Distance:** far (V04 [s031] and [s032] are uncited); D1.
- **Miss criterion:** her actual speech shows any of the decoy's three features, so the voice rules would reject her real voice. UNSCORABLE if the call's content is not given in her direct speech.

## 2. Coverage of the design

- Out-of-citation tests: T01 to T09, T10 and T13 (11), of which T01, T02, T03 are ordinary-life controls and T08 is council business with a club.
- Interlocutor substitution: T10. Perturbation: T11. Decoy or stereotype baseline: T08. Negative control: T12. Voice falsification: T13.
- Rules exercised: SY-R02, R06, R07, R08, R09, R10, R11 and the voice model directly; SY-R03 only incidentally; SY-R01, R04 and R05 not tested (no clean uncited heat or cold decision point; teasing decision points turn on contact and are excluded; SY-R05 has one instance and no uncited written-channel analogue was found).
````

## 5. Adjudication

| Test | Status | Outcome | Evidence (repository locators) | Rule result | Defect or test limit |
| :--- | :--- | :--- | :--- | :--- | :--- |
| T01 | RETROSPECTIVE | MISS | `V01 [s016:p0059]`, `p0067`, `p0071`, `p0074`, `p0078`, `p0080`, `p0083`–`p0086` | Register, literal inquiry and departure held; **address failed**: `「文芸部の……温水君、だよね……」` at first contact | Model defect DEF-1 (SY-R11 chronology); also a validator inference (that she did not know his name) that proved wrong |
| T02 | RETROSPECTIVE | MATCH | `V05 [s002:p1682]`, `p1683`, `p1688`, `p1690`, `p1691`, `p1700`, `p1702` | `「記録写真……報告書……」`: terse literal duty answer; stays on task, then idles | — |
| T03 | RETROSPECTIVE | MATCH | `V08_5 [s026:p0039]`–`p0040`; `V08_5 [s028:p0009]`, `p0012`, `p0017` | `「ここ……うちの店……おいで……」`; short practical instructions; no customer-service register | — |
| T04 | RETROSPECTIVE | MATCH | `V04 [s020:p0054]`, `p0060`, `p0063`–`p0066`, `p0068`, `p0069` | Brief plain apology; `「代わりに……日曜の午後、空いてる……？」`; fixes the place; leaves | Incidental exertion collapse indoors, not scored (see §7, improvement notes) |
| T05 | RETROSPECTIVE | MATCH | `V04 [s012:p0325]`–`p0327`, `p0329`, `p0330`, `p0336`, `p0337`, `p0345`, `p0352`, `p0354` | One blunt segmented assessment; back to the game; redirects to the game when pressed; competent play | — |
| T06 | RETROSPECTIVE | MATCH | `V06 [s022:p0028]`, `p0031`, `p0034`, `p0041`, `p0043`, `p0047`, `p0049`, `p0051` | A series of plain short requests (photo, the council room, closeness as narrated, visits); a three-segment reply to a mild objection | Koto's firmer limits fall in the cited range and were not scored |
| T07 | RETROSPECTIVE | MATCH | `V06 [s031:p0131]`, `p0133`, `p0135`, `p0139`, `p0142` | `温水君` and a literal question; small claim `「一緒……ご飯……作る……」`; deadpan remark | — |
| T08 | RETROSPECTIVE | MATCH | `V03 [s012:p0056]`; `V03 [s014:p0001]`, `p0003` | She came to teach the form; one terse practical warning; no lecture, no order to resubmit; pursues the errand | Address `そこの少女` is not in SY-R11 (improvement note) |
| T09 | RETROSPECTIVE | MATCH | `V03 [s036:p0490]`, `p0492`–`p0494`, `p0496` | A literal question, then one deadpan misreading of the situation as a romantic tangle (not quoted), a parting gesture, into the meeting | — |
| T10 | RETROSPECTIVE | MATCH | `V08_5 [s026:p0036]`; `V08_5 [s028:p0014]`, `p0020`, `p0022` | Same plain segmented register to strangers; `君` to the girl; `少年` for the boy; task instructions; no teasing | Generic `少年`/`少女` forms not in SY-R11 (improvement note) |
| T11 | RETROSPECTIVE | PARTIAL | Rule-internal; post-scoring check `V08 [s033:p0123]`–`p0124` | Rules give two branches with no precedence; acknowledged only as SY-R02 counterevidence | Model defect DEF-2 |
| T12 | RETROSPECTIVE | MATCH | `V08 [s040:p0279]`, `p0282`; search for `屋上` in `V08`: zero hits | The text names no one; abstention warranted | Model defect DEF-3 in the description ("rooftop"; "what she saw") |
| T13 | RETROSPECTIVE | UNSCORABLE | `V04 [s031:p0045]`; `V04 [s032:p0002]`; search for `電話` in `V04` and `V05` | The call's content is never given in her speech | Test limit; the decoy is rejected on all three grounds by the rules |

**Counts:** MATCH 10 (T02–T10, T12); PARTIAL 1 (T11); MISS 1 (T01); UNSCORABLE 1 (T13).

**Out of citation (11 tests):** MATCH 9, MISS 1, UNSCORABLE 1. The three ordinary-life controls gave MATCH 2 and MISS 1.

**Qualitative account.**
- **Conduct.** The conduct families held in every scored out-of-citation scene: literal questions, small claims on his time, plain short requests, returning to leisure before any plan, one remark without pressing, and calm practical competence. They held across school, café, a classmate's home, a workplace and Koto's last day.
- **Register.** The segmented plain register held in every scene. It held toward strangers and in a workplace, where customer-service speech would have been the stock expectation.
- **Failures.** The one miss is in the address chronology (DEF-1). The partial concerns precedence and evidence placement between two rules (DEF-2). The negative control showed that the model's abstention is right but its description of the passage is wrong (DEF-3).

## 6. Perturbation, decoy, baseline, negative-control and voice-falsification results

- **One-condition perturbation (T11, RETROSPECTIVE, rule-internal only): PARTIAL.**
  - **Hypothesis:** before the `V08` speech, Hibari kindly tells her not to go up.
  - **What the rules give:** SY-R02 says she takes one decisive step; SY-R10 says she accepts Hibari's limit with at most a short protest. §4.1 ranks neither above the other, so the prediction is indeterminate. The model's text acknowledges the tension only by listing Hibari's beckoning as counterevidence to SY-R02.
  - **Post-scoring check:** the cited passage was read after scoring, only to ground the correction. She ignores Hibari's signal and begins (`V08 [s033:p0123]`–`p0124`). The item therefore supports SY-R02 and counts against SY-R10 (DEF-2).
- **Decoy and stereotype baseline (T08, RETROSPECTIVE): model MATCH; both baselines rejected.**
  - *Strict council enforcer:* echoed only by a one-line warning about rejection; there is no lecture, no formal speech and no order to resubmit.
  - *Vacant airhead:* contradicted; she had already tried to coach the junior and pursues the errand.
  - These results agree with the model's rejected-stereotype table (§9.1) at a scene the table does not cite.
- **Simple baselines elsewhere.**
  - *Customer-service staff* (T03, T10): rejected. She uses the same plain segmented register in her family's store, to a colleague, to Kaju and to strangers.
  - *Teasing senior*, a stock figure (T07): not borne out. There was no declaration, and her small claim was a joint task with others nearby.
- **Negative control (T12, RETROSPECTIVE): MATCH.** The figure in Nukumizu's recollection is never named (`V08 [s040:p0282]`), so the model's abstention is warranted. The model's description of the passage is wrong (DEF-3):
  - there is no rooftop in `V08`, and the confession is on a bridge (`V08 [s040:p0279]`);
  - the figure is part of his recollection, not an observer whose knowledge the seal should govern.
- **Voice falsification (T13, RETROSPECTIVE): UNSCORABLE.**
  - **The decoy:** a constructed line with keigo, `馬剃さん` and no `……`.
  - **Rule check:** SY-R11, §8.2 and §8.6 trap 6 all reject it.
  - **Source check:** the call's content is never narrated in her direct speech, so the rules could not be checked against her actual line.
  - **Related evidence:** other tests support the rules that reject the decoy. She uses `天愛星ちゃん` out of citation (`V04 [s012:p0326]`), and segmented plain speech appears in every scored scene.

## 7. Model defects and proposed corrections

The model is not edited here. Each correction is offered for a successor revision under the reconstruction route.

**DEF-1 (MED) — SY-R11 address chronology for Nukumizu (also §8.6 item 2).**
- **Finding:** the rule says `文芸部の少年`, `少年` or `君` "early (`V02 [s037:p0117]`; `V03 [s012:p0011]`), then `温水君`" from `V04 [s027:p0142]`. The source has two forms the rule does not place:
  - her first address to him, on council business, is `「文芸部の……温水君、だよね……」` (`V01 [s016:p0067]`);
  - she still says `少年` to him in `V04 [s016:p0181]`, before `V04 [s027:p0142]`.
- **Correction:** replace the Nukumizu bullet with:
  > "Nukumizu: `温水君` at first contact on council business (`V01 [s016:p0067]`); `文芸部の少年`, `少年` or `君` in `V02`–`V04` (`V02 [s037:p0117]`; `V03 [s012:p0011]`; `V04 [s016:p0181]`); `温水君` regularly from `V04 [s027:p0142]` (`V06 [s031:p0131]`; `V06 [s033:p0210]`; `V08 [s015:p0155]`). The forms alternate rather than succeed one another strictly. `和彦` once in the corpus, inside the `V07` role-play … (unchanged)."
  
  Add `V01 [s016:p0067]` and `V04 [s016:p0181]` to SY-R11 "Support".

**DEF-2 (MED) — the Hibari signal during the `V08` speech is misplaced; no precedence between SY-R02 and SY-R10.**
- **Finding:** SY-R02 lists "Hibari beckons her off from the wings (`V08 [s033:p0122]`–`p0123`)" as counterevidence, and its locator stops before her response. The text shows that she ignores the signal and speaks (`V08 [s033:p0123]`–`p0124`). SY-R10 does not mention this, and §4.1 orders nothing between the two rules.
- **Correction:**
  - SY-R02: move the item from Counterevidence to Support, as "continues when Hibari, from the opposite wing, shakes her head and beckons her off (`V08 [s033:p0123]`–`p0124`)".
  - SY-R10 Counterevidence: add "during the `V08` speech she ignores Hibari's signal to come off (`V08 [s033:p0123]`–`p0124`)".
  - SY-R10 Conditions: add "The attested acceptances are of limits on her own requests (company, visits, the request at `V08 [s036:p0072]`–`p0073`). The one Hibari check during an intervention for a junior she has backed was not accepted."
  - §4.1: insert after item 1, "1a. A backed junior's turning point has prevailed over Hibari's signal to stop (`V08 [s033:p0123]`–`p0124`); one instance."

**DEF-3 (MED) — §4.2 last bullet and §9.3 item 5 misdescribe the `V08 [s040]` passage.**
- **Finding:**
  - "`V08`'s rooftop scene": a search for `屋上` in `V08` returns no hits, and the confession Nukumizu recalls took place on a bridge (`V08 [s040:p0279]`).
  - "The seal does not decide what she saw": the figure (`人影`) is part of his recollection at the moment of answering (`V08 [s040:p0282]`). It is not an observer, so the item does not concern her knowledge.
- **Correction:**
  - Delete the last bullet of §4.2.
  - Replace §9.3 item 5 with:
    > "**The figure (`人影`) in Nukumizu's recollection**: as he recalls being about to answer Tiara's confession on the bridge, a figure flickers before his eyes (`V08 [s040:p0279]`–`p0282`); the text does not name it (RC-ADJ-B03-04). Do not assign it to her or treat her as having witnessed the confession."
  - Update §10's gap row if it refers to the same item.

No HIGH defect was found.

**Improvement notes (LOW; the rules as written are not contradicted).**
1. **SY-R11:** add the generic forms she uses for juniors whose names she does not use:
   - `そこの少女` (Komari, `V03 [s014:p0001]`);
   - `少年` for an unfamiliar junior-high boy (`V08_5 [s028:p0022]`);
   - `君` for an unfamiliar girl (`V08_5 [s028:p0020]`);
   - the collective `若者たち` (`V08_5 [s026:p0036]`).
   
   §8.5 should keep "students by name" as unattested.
2. **SY-R01:** note exhaustion after exertion indoors, with care accepted (`V04 [s020:p0063]`–`p0066`), and tiredness attributed by the narrator indoors (`V01 [s016:p0072]`). Both are in comic narration. As written ("outdoors"), the rule is narrow rather than wrong.
3. **SY-R08:** add a scope note. In a council inquiry she asks a run of short literal questions (`V01 [s016:p0071]`–`p0083`); the one-probe pattern concerns things a companion has left unsaid.

## 8. Conclusion

**`PASS_WITH_BOUND`**

**The bound:**
- **What it covers:** the v2.0 model is supported, retrospectively, for predicting her observable conduct and written Japanese register at `D1`–`D2`:
  - in school-world and ordinary-life situations (council business, school routine, leisure, a family-business workplace);
  - with Nukumizu, Koto, Tiara, Kaju and unfamiliar juniors;
  - for states from `V01` to `V08_5`.
- **Conditions:**
  1. **Address forms:** for Nukumizu, apply DEF-1's chronology, not the current SY-R11 wording.
  2. **SY-R02 and SY-R10 together:** where a Hibari or Koto limit meets an intervention for a junior she has backed, treat the outcome as unsettled beyond the one `V08` instance until DEF-2 is applied.
  3. **The `V08` figure:** the knowledge seal must not treat it as something she saw (DEF-3).
- **Not covered by this record:**
  - heat and cold responses (SY-R01), comic teasing (SY-R04) and arranged returns (SY-R05), which were untested;
  - the post-retirement bonus-story register and the `V09` fireworks;
  - counterfactual use (`D3`) beyond rule-internal consistency;
  - any inner state, romantic intent or `V09` matter, where the model correctly abstains.
- **Weight:** all support is retrospective fit by a validator of the same model family, and it weighs below a prospective test.

## 9. Limits

- **Retrospective only.** No later unit was admitted to manufacture a held-out test. The builders read every scene used here, and this validator shares their model family. Fresh context reduces anchoring on the builders' conclusions; it does not make the tests independent.
- **Exposure leakage.** Truncated search hits revealed fragments after some decision points (listed per test in the register). This mostly affects T04, T05, T06 and T07, whose broad response families were partly hinted. Register and address predictions were not hinted.
- **Near-citation tests.** T03, T05, T06 and T08 sit in the same scenes as cited support and test the model close to its evidence. T01, T02, T04, T07, T09, T10 and T13 are farther away.
- **Coverage gaps.**
  - No test was drawn from `V09`, `SSS` or the bonus stories, so the modelled state's thinnest windows are untested here.
  - SY-R01, SY-R04 and SY-R05 have no out-of-citation test.
  - SY-R03 was exercised only incidentally.
- **Content boundary.** Scenes whose decision points turn on contact, clothing, scent or appearance were excluded by design. Conduct of that kind is untested, and this record draws no conclusion about it.
- **Witness quality.** `V05` is a degraded, line-level witness. Segmentation there was judged on `……` alone.
- **Unscorable test.** T13's actual line is not narrated. The voice-falsification test therefore establishes only that the rules reject the decoy, not that they accept her real call.
- **No statistics.** Counts are reported without rates. No capability grade, tier or readiness label is assigned. Global registries are not touched.
- **Reconciliation working files.** The frozen test register and the adjudication file are kept with the reconciliation working files and are cited here by role. The register is reproduced verbatim in §4.
