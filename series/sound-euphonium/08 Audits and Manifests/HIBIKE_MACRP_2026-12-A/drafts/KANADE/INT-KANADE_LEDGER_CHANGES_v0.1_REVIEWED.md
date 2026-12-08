---
title: "INT-KANADE ledger change set — Hisaishi Kanade (久石奏)"
artifact_id: INT-KANADE-LEDGER-CHANGES
artifact_type: macrp_ledger_change_set
run_id: HIBIKE-MACRP-2026-12-A
series: HIBIKE
character: Hisaishi Kanade
character_japanese: 久石奏
author_role: INT-KANADE (wave-2 integration author)
created: '2026-12-06'
updated: '2026-12-06'
reconciliation_record: drafts/KANADE/INT-KANADE_RECONCILIATION.md
target_ledgers:
  - 03 Longitudinal Ledgers/HIBIKE_CHARACTER_STATE_LEDGER.md
  - 03 Longitudinal Ledgers/HIBIKE_RELATIONSHIP_STATE_LEDGER.md
  - 03 Longitudinal Ledgers/HIBIKE_VOICE_REGISTER_LEDGER.md
  - 03 Longitudinal Ledgers/HIBIKE_BEHAVIOR_GESTURE_LEDGER.md
  - 03 Longitudinal Ledgers/HIBIKE_MUSIC_PEDAGOGY_PERFORMANCE_LEDGER.md
  - 03 Longitudinal Ledgers/HIBIKE_INSTITUTIONAL_STATE_LEDGER.md
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
---

# INT-KANADE ledger change set — Hisaishi Kanade (久石奏)

## 0. How to use this change set

**These are proposals only.** No ledger has been edited.

**Separability.** Every entry is separable and can be accepted, revised or rejected on its own. Dependencies are named where they exist.

**Fields in each entry:**
- **Target:** the ledger file, section and state block or row.
- **Operation:**
  - ADD (new text);
  - REVISE (replace the quoted current text);
  - LOCATOR (correct or add locators only);
  - ANNOTATE (append a qualification to existing text).
- **Current:** the existing ledger text being changed, abbreviated where long.
- **Proposed:** text in the target ledger's own style, ready to paste.
- **Locators:** `HIBIKE-VXX / SNN / P####` in full on first use within an entry, then shortened as the ledger does.
- **Status:**
  - [A] direct;
  - [B] Kanade's self-report;
  - [C] another character's perception;
  - [D]/[E] inference;
  - [G] unresolved;
  - HYPOTHESIS.
- **Rows:** the reconciliation-register rows (R-NN) and errata (E-NN) in the reconciliation record.
- **Check:**
  - V = paragraphs displayed by the integration author;
  - S = specialist-inspected only (lower weight; check before applying where load-bearing).

**State addressing.**
- The ledgers index Kanade by volume (`KANADE@V08` …). The draft monograph indexes her by story time (`KANADE@Y1_ENTRY` … `KANADE@Y2_HANDOFF`). CS-11 gives the mapping.
- V14/S01, S06 and the S10 recollection are published in V14 but narrate Kanade's second-year spring and summer in time. Entries placed in V14 sections label them so.
- There is no V13 Kanade and no Kanade state after V14/S15. No entry proposes any.

**Frozen artifacts.** Errata in frozen readings and checkpoints (E-01 to E-08) go to the run's erratum register, not to these ledgers. Where a ledger repeats a faulty locator, the correction is proposed here.

## 1. HIBIKE_CHARACTER_STATE_LEDGER.md

### CS-01 — `KANADE@V08`, row "Repair" (REVISE)
- **Target:** `## HIBIKE-V08 character-state update — second-year institutional reproduction` → `### Hisaishi Kanade — \`KANADE@V08\`` → row `Repair`.
- **Current:** "Specific recognition of her own effort causes tears/clinging; Natsuki's goodness becomes harder to deny | `S04 / P1265-P1283`".
- **Proposed row:**

| Dimension | V08 state | Evidence | Modeling consequence |
|---|---|---|---|
| Repair | Three conditions co-occur: Natsuki refuses an A place bought by the misses and threatens to withdraw; Kumiko reframes the present as Kitauji, not middle school; Kumiko's specific recognition of her effort (`奏ちゃんは、頑張ってるよ`) then produces tears/clinging. Minimal apology under teasing pressure; first `夏紀先輩` arrives inside a complaint | `S04 / P1229-P1231`; `S04 / P1263-P1271`; `S04 / P1279-P1281` | Generic niceness insufficient. Do not model recognition alone as sufficient: refusal of the gift plus discriminating recognition repaired her |

- **Status:** [A] conduct and speech (Kumiko-focalized). The weighting of the three conditions is [D].
- **Rows:** R-55, R-31, R-05.
- **Check:** V.

### CS-02 — `KANADE@V08`, rows "Threat model" and "Break behavior" (ANNOTATE)
- **Target:** same block, rows `Threat model` and `Break behavior`.
- **Current (Threat model):** "Beloved visibly hardworking senior loses to efficient first-year → first-year becomes enemy | `S04 / P1244-P1253`".
- **Append to Threat model, Evidence and consequence:**
  - `S03 / P0887-P0891`.
  - "History: in middle school she was passed over for a visibly hard-working, less efficient player. The rival's seniority is unstated. The resentment fear at `S04 / P1248` is a forecast about Natsuki, not a recalled event."
- **Current (Break behavior):** "Deliberately underperforms audition to control social outcome | `S04 / P1141-P1213`; `P1244-P1253` | Self-sabotage is a high-threat strategy, not performance anxiety alone".
- **Append to Break behavior, Modeling consequence:** "Motive: her explicit account is self-protection and denies acting for Natsuki's sake (`S04 / P1248`). A mixed motive (also sparing Natsuki) stays a rival reading. It rests on her flight from and freeze at Natsuki's grief (`S04 / P0963`; `P0986`) and on others' readings (`P1061`, `P1227`, `P1261`). UNRESOLVED_CONFLICT. Valid until `S04 / P1284`; never recurs."
- **Status:** [B] self-report (P1248); [C] Kumiko's and Natsuki's readings; [D] the rival reading.
- **Rows:** R-24, R-25.
- **Check:** V.

### CS-03 — `KANADE@V08`, row "Default strategy" (LOCATOR, additive)
- **Target:** same block, row `Default strategy`.
- **Current Evidence:** `S02 / P0650-P0710`; `S03 / P0690-P0720`.
- **Proposed Evidence:** `S02 / P0466-P0484`; `S02 / P0650-P0710`; `S03 / P0690-P0720`. Add the first meeting: `黄前先輩` address and ideal-junior approach, with knowledge of the band from its nationals DVD.
- The existing S02 range is not shown to be wrong for this row. It is the arrival/Asuka claim in the frozen V08 reading that carries the faulty locator (E-01).
- **Status:** [A].
- **Rows:** R-12, R-05.
- **Check:** V (P0466-0484); S (P0650-0710).

### CS-04 — `KANADE@V09` (ADD bullets)
- **Target:** `### Hisaishi Kanade — \`KANADE@V09\``, after the existing two bullets.
- **Proposed:**
  - Technical help flows from Kanade to Natsuki (embouchure, breath support) — `HIBIKE-V09 / S02 / P0005-P0012`. When Kanade playfully asks to be taught, help still ends up flowing to Natsuki — `S05 / P0132-P0141`. Her V08 norm that she could never ask a junior (`HIBIKE-V08 / S04 / P1045`) is not tested from the other side.
  - Received gratitude breaks composure (covered mouth, wavering eyes at Natsuki's thanks) — `S04 / P1420-P1428`.
  - Collective loss is shown openly, not masked, when the season ends — `S04 / P1484-P1494`. Do not generalize her later concealment of personal disappointment to group losses.
- **Status:** [A].
- **Rows:** R-27, R-31, R-23.
- **Check:** V.

### CS-05 — `KANADE@V11` (REVISE one bullet; ADD one)
- **Target:** `### Hisaishi Kanade — \`KANADE@V11\``.
- **Current:** "Maintains `Kuroe-senpai` / senior-directed formal distance rather than granting immediate intimacy."
- **Proposed replacement:** "Proposes `黒江先輩` herself, as a permission question, on day 0 — `HIBIKE-V11 / S02 / P0811`. She later declines Mayu's invitation to use her given name — `S03 / P0243-P0250`. The formal distance is self-authored, not merely withheld intimacy."
- **Proposed addition:** "Day-0 contact with Mayu is probing, not avoidance — `S02 / P0800-P0834`. Contrast the next day's non-inquiry in her own interior (`HIBIKE-V14 / S01 / P0004-P0020`; see CS-08)."
- **Status:** [A].
- **Rows:** R-06, R-03.
- **Check:** V.

### CS-06 — new block `KANADE@V12` (ADD)
- **Target:** `## HIBIKE-V12 character-state additions`, new block after `KUMIKO@V12`. The ledger currently has no Kanade V12 state.
- **Proposed:**

```markdown
### Hisaishi Kanade - `KANADE@V12`

- **Kansai non-selection:** not in A; answers Kumiko with `わかってましたから` and gives Taki an expressionless look; no complaint - `HIBIKE-V12 / S03 / P0403-P0415`; `S03/P0458-P0466`.
- **Merit against self-interest:** endorses two euphoniums in the band, the structure that excludes her - `S03/P0566`; explains the change by ensemble balance, not by the rival - `S03/P0574`.
- **Advocacy for Kumiko:** argues Kumiko and Mayu differ only in taste, so Kumiko's office and service should decide, and appeals to club cohesion - `S03/P0582`; suspects seniority favouritism without evidence - `S03/P0584`; calls the seniors' trust blind faith - `S03/P0588`.
- **Friction ethic (before office):** relations that forbid collision are warped - `S03/P1016-P1018`. Tension with the cohesion appeal at P0582 is unresolved.
- **Alliance and display:** declares herself Kumiko's ally, reads Kumiko's self-concealment as lying, and closes in for the photograph before Mayu can be invited - `S03/P1211-P1236`.
- **Surveillance and anger:** tails Mayu - `S04/P0398-P0399`; tears of anger that Mayu's withdrawal offers insult Kitauji - `S04/P0419-P0420`; separates not liking Mayu from not recognizing her - `S04/P0431-P0433`; states fear that Mayu meant to take Kumiko's place - `S04/P0436-P0440`.
- **Self-flagged bias:** says she cannot tell whether affection for Kumiko clouds her judgement (plain-form disclosure) - `S04/P0447`.
- **Nationals non-selection:** not in A again; contained stare; Kumiko looks away to spare her - `S04/P0864-P0869`.
- **Tokens:** photo note asking whether Kumiko is fine without her beside her, given as an amulet - `S04/P1091-P1097`; hand contact and `北宇治の百パーセント` before the performance - `S04/P1134-P1138`.
- **Ordinary contact with the graduated Natsuki:** cites a diet, then eats the ice cream Natsuki pushes on her; denies enjoying the attention - `S02/P0341-P0349`.
- **Knowledge boundary:** Kumiko learns the replacement fear and the bias doubt (P0440, P0447). Kanade does not learn Kumiko's unacknowledged hostility toward Mayu (`S04/P0441`, Kumiko's interior).
- **Model delta:** V12 is where the ability rule and attachment to Kumiko visibly compete. Do not model V12 Kanade as either a neutral meritocrat or a simple partisan.
```

- **Notes:**
  - The monograph's story-time states covering this block are `KANADE@Y2_SPRING_THREAT` (to `S03/P0403`) and `KANADE@Y2_DEMOTED` (from `S03/P0403`).
  - Do not cite `S04/P0711-P0715` for Kanade's replacement fear. That range is Kumiko's notebook (E-05).
- **Status:** [A] conduct and speech; [B] fear and bias statements; [D] the P0584 suspicion and the model delta; [G] cohesion vs friction.
- **Rows:** R-16, R-15, R-17, R-18, R-19, R-20, R-21, R-41, R-43; erratum E-05, E-08.
- **Check:** V.

### CS-07 — `KANADE@V14`, bullet "Support identity" (REVISE: delete the contrast clause)
- **Target:** `### Hisaishi Kanade - \`KANADE@V14\`` → `Support identity`.
- **Current:** "**Support identity:** explicitly names herself Ririka's right arm - `S14/P0562-P0564`; accepts vice-president as authored role rather than consolation."
- **Proposed replacement:**

```markdown
- **Support identity:** accepts the vice-presidency with a joke and an "if you insist", after mock hurt at being passed over and a probe whether Kumiko thinks she cannot be president - `S12/P0043-P0050`; later names herself Ririka's `右腕` - `S14/P0563`. Whether the post carried consolation is OPEN: on her Kansai results night she privately wished to be asked to take an office (`S06/P0018-P0022`), and she never learns Kumiko's private rationale (`S13/P0076`, `P0086`).
```

- **Status:** [A] conduct; [B] interior wish. The "rather than consolation" clause is REJECTED_INFERENCE.
- **Rows:** R-34, R-35, R-48; erratum E-09.
- **Check:** V.

### CS-08 — `KANADE@V14`, bullet "Pre-conflict threat" (REVISE: date and qualify)
- **Target:** same block → `Pre-conflict threat`.
- **Current:** "Mayu triggers deliberate avoidance even though Kanade usually treats information as a weapon; Mayu is immediately classified as a superior player and possible `上位互換` to Kumiko - `HIBIKE-V14 / S01 / P0011-P0020`."
- **Proposed replacement:**

```markdown
- **Pre-conflict threat (second-year, in time: the day after the first-years join):** classifies Mayu at once as the superior player and a possible `上位互換` to Kumiko; does not want to know about her personally, and finds that odd given that information is her weapon - `HIBIKE-V14 / S01 / P0004-P0020`. The non-inquiry covers personal knowledge only: she had probed Mayu on day 0 (`HIBIKE-V11 / S02 / P0800-P0834`), tails her in summer (`HIBIKE-V12 / S04 / P0398-P0399`) and questions her motive at camp (`S06/P0082-P0086`). Not a retrospective or third-year state.
```

- **Status:** [A] (Kanade-focalized interior).
- **Rows:** R-02, R-03, R-01; erratum E-06.
- **Check:** V.

### CS-09 — `KANADE@V14`: second-year in-time interiors (ADD bullets; ANNOTATE "Mayu revision")
- **Target:** same block, after `Pre-conflict threat`.
- **Proposed additions:**

```markdown
- **Kansai results night (second-year summer, in time):** deflects Ririka's comfort in mock-formal register and says she had been ready since spring; privately would be pleased to be asked to take an office - `S06/P0001-P0036`. Privately rates Kumiko and Mayu as hard to tell apart - `S06/P0052`. Likes closing distance but not being closed upon - `S06/P0056-P0063`.
- **Interrogation (after the national-audition result, before Nationals; recollected in S10):** questions Mayu's motive and demands that she win gold so Kumiko is rewarded - `S10/P0016-P0062`.
- **Gold day:** hides a clenched fist and a resolve for next year while joining the celebration - `S10/P0001-P0022`.
```

- **Append to the existing `Mayu revision` bullet:** "The stated warrant is the result: Mayu, keeping to her own way, got everything she wanted (`S10/P0076-P0077`). It is not doctrinal agreement and not a judgement that Mayu plays better. The apology is framed as a ritual (`S10/P0078-P0081`)."
- **Status:** [A] interior and conduct.
- **Rows:** R-01, R-21, R-30, R-37, R-38, R-48.
- **Check:** V.

### CS-10 — `KANADE@V14`, bullet "Institutional philosophy" (ANNOTATE: valid_from)
- **Target:** same block → `Institutional philosophy`.
- **Append:** "First observed before office: `HIBIKE-V12 / S03 / P1016-P1018`. valid_from V12, not V14."
- **Status:** [B].
- **Rows:** R-20.
- **Check:** V.
- **Depends on:** consistent with CS-06 and IN-04.

### CS-11 — Kanade state-addressing note (ADD)
- **Target:** directly under `### Hisaishi Kanade — \`KANADE@V08\``, before the table.
- **Proposed:**

```markdown
**State addressing (Kanade):** ledger volume states map to story time as follows. `KANADE@V08` = Y1 April–July (`Y1_ENTRY` to `Y1_REPAIRED`, switch points `S03/P0697` and `S04/P1254-P1255`); `KANADE@V09` = Y1 summer–autumn (`Y1_REPAIRED`); `KANADE@V10` = Y1 winter (`Y1_WINTER`); `KANADE@V11` + `KANADE@V12` = Y2 April to the gold day (`Y2_SPRING_THREAT`, `Y2_DEMOTED`; no later Kanade state is recorded in V12); `KANADE@V14` mixes second-year in-time interior (S01, S06, the S10 recollection) with the October-to-March end state (`Y2_POST_NATIONALS`, `Y2_VP`, `Y2_HANDOFF`). No Kanade in V01-V07 or V13; no state after `HIBIKE-V14 / S15 / P0090`. Never backport V14/S10 onward into V11-V12.
```

- **Status:** [D] (dating from verified time cues: `HIBIKE-V14 / S01 / P0004`; `S06/P0008`, `P0022`; `S10/P0016`, `P0020`).
- **Rows:** R-01, R-54.
- **Check:** V.

## 2. HIBIKE_RELATIONSHIP_STATE_LEDGER.md

### RS-01 — `KUMIKO_KANADE@V08` (ADD bullets)
- **Target:** `### Kumiko ↔ Kanade — \`KUMIKO_KANADE@V08\``, after the first bullet.
- **Proposed:**
  - Kanade switches to `久美子先輩` inside the proximity test, before the forced-choice question and its outcome — `HIBIKE-V08 / S03 / P0697` (question `P0701`; refusal `P0708-P0710`). The address change is self-timed staging, not a reward for passing.
  - Kumiko learns Kanade's middle-school wound — `S03 / P0887-P0894`.
  - The repair also needed Natsuki's refusal and Kumiko's "this is not middle school" reframe — `S04 / P1229-P1231`; `S04 / P1263`.
- **Status:** [A].
- **Rows:** R-04, R-55.
- **Check:** V.

### RS-02 — `KANADE_NATSUKI@V08` (REVISE: attribute the causal clause; ANNOTATE the help-request bullet)
- **Target:** `### Kanade ↔ Natsuki — \`KANADE_NATSUKI@V08\``.
- **Current:** "Kanade is unusually aggressive toward Natsuki because Natsuki's goodness/status/visible effort make her both socially threatening and difficult to morally dismiss."
- **Proposed replacement:** "Kanade is unusually aggressive toward Natsuki. Her own accounts differ:
  - to Ririka, she dismisses Natsuki as a senior there is no need to mind — `HIBIKE-V08 / S04 / P0677`;
  - in the stairwell, she cites Natsuki's third-year standing and her own wish not to make enemies, and denies acting for Natsuki's sake — `S04 / P1244-P1248`;
  - in her second-year interior, she admits she slighted Natsuki for weak playing — `HIBIKE-V14 / S01 / P0014`.

  The 'goodness/visible effort' mechanism is analytical inference [D]. Its nearest source is Kumiko's reading that Kanade is trying, and failing, to dislike Natsuki — `S04 / P1057-P1068` [C]."
- **Append to the bullet "Natsuki openly asks Kanade for technical help…":** "Kanade's objection is a stated pride norm: she could never ask a junior — `S04 / P1045` [B]."
- **Status:** [B] Kanade's accounts; [C] Kumiko's reading; [D] the ledger's mechanism.
- **Rows:** R-26, R-27; erratum E-11.
- **Check:** V.

### RS-03 — new `KANADE_NATSUKI@V09` (ADD)
- **Target:** `## HIBIKE-V09 relationship-state update`, new block.
- **Proposed:**

```markdown
### Kanade ↔ Natsuki — `KANADE_NATSUKI@V09`

- Technical help flows from junior to senior: Kanade corrects Natsuki's embouchure and breath support — `HIBIKE-V09 / S02 / P0005-P0012`; a playful "teach me" from Kanade still ends with help flowing to Natsuki — `S05 / P0132-P0141`.
- Natsuki's thanks breaks Kanade's composure (covered mouth, wavering eyes) — `S04 / P1420-P1428`.
- Address stays `夏紀先輩` from `HIBIKE-V08 / S04 / P1281`.
- **State:** repaired, teasing, corrective; Kanade's pleasure in the relation is attributed by others, never self-confirmed.
```

- **Status:** [A]; [C] for attributed pleasure.
- **Rows:** R-27, R-31, R-05.
- **Check:** V.

### RS-04 — new V12 `Kumiko <-> Kanade` (ADD)
- **Target:** `## HIBIKE-V12 relationship-state additions`, new block.
- **Proposed:**

```markdown
### Kumiko <-> Kanade

**V12 movement:** advocacy -> alliance claim -> tokens; Kumiko resists the alliance frame.

- Kanade argues taste-level parity between Kumiko and Mayu, with Kumiko's office and service as tiebreak - `HIBIKE-V12 / S03 / P0582`; she never says Kumiko is clearly better (her private view is also parity: `HIBIKE-V14 / S06 / P0052`).
- Kanade declares herself Kumiko's ally; Kumiko pushes back and rejects the alliance frame; Kanade reads Kumiko's concealment as lying - `S03/P1211-P1236`.
- Kanade tells Kumiko she fears Mayu meant to take Kumiko's place, and that affection may cloud her own judgement - `S04/P0436-P0447`.
- Kumiko looks away to spare Kanade at her Nationals non-selection - `S04/P0864-P0869`.
- Photo note and `百パーセント` tokens before Nationals - `S04/P1091-P1097`; `S04/P1134-P1138`.
- **Knowledge asymmetry:** Kumiko's own hostility toward Mayu stays in Kumiko's interior (`S04/P0441`).
- **State:** high attachment expressed as teasing, advocacy and tokens inside unchanged keigo; jealousy displayed, not demanded.
```

- **Status:** [A]; [B] fear and bias statements.
- **Rows:** R-18, R-16, R-44, R-07.
- **Check:** V.

### RS-05 — new V12 `Kanade <-> Mayu` (ADD)
- **Target:** `## HIBIKE-V12 relationship-state additions`, new block.
- **Proposed:**

```markdown
### Kanade <-> Mayu

- Kanade tails Mayu - `HIBIKE-V12 / S04 / P0398-P0399`.
- To Kumiko, with tears of anger, she condemns Mayu's withdrawal offers as insulting Kitauji - `S04/P0419-P0420`.
- She separates not liking Mayu from not recognizing her, and accepts the musical verdict without blaming her - `S04/P0431-P0433`.
- Ririka's report of a silent gold-day handshake between them is hearsay (`らしい`) - `S04/P1215`. The focalized depiction in V14 includes an apology dialogue (`HIBIKE-V14 / S10 / P0063-P0087`). UNRESOLVED_CONFLICT: do not cite P1215 as Kanade's conduct.
- **State:** Mayu recognized as the stronger player; aversion grounded in Kumiko's place; no repair yet.
```

- **Status:** [A]; [C] hearsay.
- **Rows:** R-16, R-03, R-40.
- **Check:** V.

### RS-06 — new V12 `Kanade <-> Natsuki` (post-graduation) (ADD)
- **Target:** `## HIBIKE-V12 relationship-state additions`, new block.
- **Proposed:**

```markdown
### Kanade <-> Natsuki (post-graduation)

- On Natsuki's visit, Kanade cites a diet, then eats the ice cream Natsuki pushes on her, and denies enjoying the attention; others read attention-seeking [C] - `HIBIKE-V12 / S02 / P0341-P0349`.
```

- **Status:** [A]; [C].
- **Rows:** R-41, R-43.
- **Check:** V.

### RS-07 — `Ririka <-> Kanade - SUCCESSOR_EXECUTIVE`, 右腕 bullet (LOCATOR + REVISE)
- **Target:** `### Ririka <-> Kanade - \`SUCCESSOR_EXECUTIVE\``.
- **Current:** "Kanade explicitly accepts vice-president as Ririka's `右腕` - `S14/P0562-P0564`."
- **Proposed replacement:** "Kanade accepts the vice-presidency at Kumiko's request, joking after mock hurt at being passed over - `S12/P0043-P0050`. She later names herself Ririka's `右腕` - `S14/P0563`."
- **Status:** [A].
- **Rows:** R-35; erratum E-10.
- **Check:** V.

### RS-08 — `Ririka <-> Kanade` continuity (ADD)
- **Target:** same block, new bullet after the friendship bullet.
- **Proposed:** "Continuity: Kanade's declared `いちばん` is Ririka, in Kansai banter - `HIBIKE-V09 / S03 / P0075`. Her jealousy around Kumiko's other ties is displayed, not demanded (`HIBIKE-V12 / S03 / P1213`, `P1235`; `HIBIKE-V14 / S06 / P0048`). Ririka sees through her comfort-deflection without rupture - `S06/P0031-P0035`."
- **Status:** [A].
- **Rows:** R-44, R-30.
- **Check:** V.

### RS-09 — `Kanade <-> Mayu - V14` (REVISE first bullet; ADD; ANNOTATE third bullet)
- **Target:** `### Kanade <-> Mayu - \`V14\``.
- **Current (first bullet):** "Early Kanade deliberately avoids Mayu and conceptualizes functional replacement threat around Kumiko - `HIBIKE-V14 / S01 / P0011-P0020`."
- **Proposed replacement:** "Second-year Kanade, the day after the first-years join, does not want to know Mayu personally and frames her as a possible functional replacement for Kumiko - `HIBIKE-V14 / S01 / P0004-P0020`. Day-0 contact had been probing, not avoidance (`HIBIKE-V11 / S02 / P0800-P0834`)."
- **Proposed addition (before the third bullet):** "Before Nationals, Kanade questions Mayu's motive and demands she win gold so Kumiko is rewarded - `S10/P0016-P0062`."
- **Append to the third bullet:** "Stated warrant: the result. Mayu, keeping to her own way, got what she wanted - `S10/P0076-P0077`."
- **Status:** [A] (Kanade-focalized).
- **Rows:** R-02, R-03, R-37, R-38.
- **Check:** V.

### RS-10 — V14 Kumiko ↔ Kanade succession: knowledge asymmetries (ADD)
- **Target:** `## HIBIKE-V14 relationship-state additions …`, the Kumiko successor-trust bullets (after "Kumiko initially tries to solve successor conflict…").
- **Proposed:**
  - Kumiko publicly gives Kanade's support value as the vice-president rationale (`S12/P0046`). Privately she judges Kanade unsuited to be president and in need of Ririka to hold her reins (`S13/P0076`, `P0086`). She denies this when Kanade probes (`S12/P0048-P0049`). Kanade never learns the private verdict.
  - Kumiko does not notice Kanade's switch to `真由先輩`. Kanade says it dates from before - `S14/P0271-P0272`.
  - Kumiko's counter-teasing now succeeds, and Kanade blushes - `S14/P0565-P0568`; `S15/P0077-P0079`.
- **Status:** [A]; Kumiko's interior at S13 is Kumiko-focalized [A] for Kumiko and a knowledge lock for Kanade.
- **Rows:** R-45, R-46, R-36.
- **Check:** V.

## 3. HIBIKE_VOICE_REGISTER_LEDGER.md

### VR-01 — V08 table: address-change row (ADD) and default-row locator (LOCATOR, additive)
- **Target:** `## HIBIKE-V08 voice expansion — newcomer/senior register differentiation` table.
- **Proposed new row:**

| Speaker / context | V08 voice behavior | Locator | Modeling consequence |
|---|---|---|---|
| Kanade, address change to Kumiko | `黄前先輩` at first meeting; syllabified `久美子先輩` introduced mid-test, before the forced-choice question | `S02 / P0466-P0484`; `S03 / P0697` (question `P0701`) | Self-timed staging, not a pass reward. For Natsuki (`S04 / P1281`) and later Mayu the change follows recognition. Do not use `久美子先輩` before P0697 |

- **Annotate the row "Kanade, senior/default":** add `S02 / P0466-P0484` before the existing locator.
- **Status:** [A].
- **Rows:** R-04, R-05, R-12.
- **Check:** V.

### VR-02 — V08 table: row "Kanade, threat/collapse" (REVISE)
- **Target:** same table.
- **Current:** "argumentative directness → `誰も私を望んでくれない` → tears/silence/clinging | `S04 / P1244-P1283` | Register disintegrates under belonging threat; do not preserve cute-politeness in crisis".
- **Proposed row:**

| Speaker / context | V08 voice behavior | Locator | Modeling consequence |
|---|---|---|---|
| Kanade, threat/collapse | Polite frame held through the confrontation (です/ます at `P1194`, `P1196`); `あなた` replaces name + 先輩; plain predicates surface only inside self-disclosure (`P1246`, `P1253`), with narrated artificial sweetness just before the second (`P1250`); polite forms return within turns (`P1258`, `P1274`, `P1276`); then tears/silence/clinging | `S04 / P1186-P1283` | Hostility is rhetorical and lexical, not morphological. Cute affect drops at disclosure; the polite frame does not. Do not write a plain-form tirade. Same pattern in V12: polite anger at `HIBIKE-V12 / S04 / P0419`, plain disclosure at `P0447` |

- **Status:** [A].
- **Rows:** R-07; erratum E-12.
- **Check:** V.

### VR-03 — V08 table: Reina's arrival (ADD row)
- **Target:** same table.
- **Proposed row:**

| Speaker / context | V08 voice behavior | Locator | Modeling consequence |
|---|---|---|---|
| Kanade, Reina's arrival | Narration states she switches to the perfect-kouhai surface when Reina appears | `S04 / P0690` | The senior-facing surface is addressee-triggered. The next greeting (`P0691`) has no speaker tag; do not cite it as her line |

- **Status:** [C] (Kumiko's narration).
- **Rows:** R-08; erratum E-07 (refinement).
- **Check:** V.

### VR-04 — V08 table: row "Kanade, peer register" (REVISE)
- **Target:** same table.
- **Current:** "casual/dry/teasing with Ririka and Mirei | `S04 / P0625-P0690` | Selected peers receive substantially lowered formality".
- **Proposed row:**

| Speaker / context | V08 voice behavior | Locator | Modeling consequence |
|---|---|---|---|
| Kanade, peer register | Plain speech with Kansai finals mainly with Ririka; plain standard with Mirei (one early Kansai turn); plain with Satsuki by explicit agreement; `さん` + polite for non-intimate peers; Kansai never in her own voice to Kumiko or any senior, including in anger | `S04 / P0625-P0690`; `S03 / P0522-P0539`; `HIBIKE-V09 / S03 / P0075` | Kansai is addressee-indexed intimacy, not a crisis register |

- **Status:** [A]. Distribution counts are a specialist concordance not re-run.
- **Rows:** R-09.
- **Check:** V (V09/S03/P0075; the polite Kumiko turns in S04/P0674-0697); S (S03/P0522-0539; counts).

### VR-05 — V11 `### Kanade`: ironic praise formula (ADD)
- **Target:** `## HIBIKE-V11 voice/register additions` → `### Kanade`.
- **Proposed:** "Ironic praise formula: `さすが` + addressee + an extravagant virtue (`お心が広い`, `器が大きい`, `姿勢が素敵です`) marks irony. It is often followed by a mock-sincere disclaimer - `HIBIKE-V08 / S03 / P0716`; `HIBIKE-V10 / S12 / P0768`; `HIBIKE-V11 / S03 / P1125-P1127`. Plain `さすが` can be sincere; do not read every instance as irony."
- **Status:** [A].
- **Rows:** R-10.
- **Check:** V for the three cited; S for further instances (e.g. `S04 / P0558`).

### VR-06 — V11 `### Kanade`: irony toward Mayu, locator (ADD)
- **Target:** same block.
- **Proposed:** "Irony toward Mayu: Mayu's sympathy for unrewarded hard workers draws `温情？`, then praise of her 'wonderful character' - `HIBIKE-V11 / S04 / P0770-P0775` (cue `P0773`). Do not cite `S04 / P0500-P0565` for this line."
- **Status:** [A]. The link to her middle-school wound is HYPOTHESIS and stays out of the ledger.
- **Rows:** R-11, R-51; erratum E-04.
- **Check:** V.

### VR-07 — new V12 `### Kanade` (ADD)
- **Target:** `## HIBIKE-V12 voice/register additions`, new block.
- **Proposed:**

```markdown
### Kanade

- **Pre-emptive acceptance:** `わかってましたから` closes a consolation opening - `HIBIKE-V12 / S03 / P0464`.
- **Argument register with Kumiko:** analytic vocabulary (`判断基準`, `媚びる`, `盲信`) inside polite form; criticism of Taki goes to Kumiko, not to Taki - `S03/P0557-P0588`.
- **Evasion:** `黙秘権を主張します` - `S04/P0425`.
- **Crisis without register break:** tears of anger in polite form (`S04/P0419`); the bias admission is plain and unhedged (`S04/P0447`).
- **Written voice (n = 1):** the photo note `隣に私がいなくて大丈夫です？` keeps her ordinary teasing key - `S04/P1094`. The V10 letter principle does not transfer to her as a rule.
- **Sincere unhedged line:** `北宇治の百パーセント` - `S04/P1137`.
```

- **Status:** [A].
- **Rows:** R-16, R-07, R-21, R-42.
- **Check:** V.

### VR-08 — V14 `### Kanade`: address trajectory, reckoning pronoun, ceremonial apology (ADD)
- **Target:** `## HIBIKE-V14 voice/register additions …` → `### Kanade`.
- **Proposed:**
  - Address trajectory: `黄前先輩`→`久美子先輩` (`HIBIKE-V08 / S03 / P0697`); `中川先輩`→`夏紀先輩` (`HIBIKE-V08 / S04 / P1281`); `黒江先輩`→`真由先輩` (`S10/P0085`). She denies the last is recent: `前からですよ` (`S14/P0271-P0272`). Midori's address alternates within `HIBIKE-V09 / S04` (`緑先輩` `P0062`; `川島先輩` `P1217`), so address is not a one-way ratchet.
  - Reckoning pronoun: `貴方` to Mayu in the interrogation and concession - `S10/P0035`; `S10/P0068-P0076`. Never to Kumiko or Ririka.
  - Ceremonial apology, framed as a ritual: `非礼をお詫びします` - `S10/P0078-P0081`. No `ごめん` anywhere in her speech.
- **Status:** [A]. The "never" claims rest on the specialist concordance.
- **Rows:** R-05, R-07.
- **Check:** V; S for V09/S04/P0062 attribution and the concordance.

## 4. HIBIKE_BEHAVIOR_GESTURE_LEDGER.md

### BG-01 — V08 `### Kanade` (ADD bullets)
- **Target:** `## HIBIKE-V08 embodiment and ordinary-behavior update` → `### Kanade`.
- **Proposed:**
  - Proximity is direction-sensitive from Y1. She initiates arm-to-arm contact and finger-stroking (`HIBIKE-V08 / S03 / P0686-P0719`) but frowns at Ririka's hug (`S04 / P0639`). It is the policy her own interior states later (`HIBIKE-V14 / S06 / P0056-P0063`).
  - Middle-school memory body: stamping, trembling fist, abrupt head shake — `S03 / P0886-P0893`.
- **Status:** [A].
- **Rows:** R-30, R-25.
- **Check:** V; S for S04/P0639.

### BG-02 — V10 row "Kanade / domestic time" (REVISE)
- **Target:** `## HIBIKE-V10 behavior/gesture calibration …` table.
- **Current:** "Cooks, attends to clothing/aesthetics, and participates in consciously charming play with Ririka | … | S05".
- **Proposed row:**

| Character / context | Behavior / gesture | Modeling significance | Evidence |
|---|---|---|---|
| Kanade / domestic time | Assists and comments while Ririka leads the sweets-making at Ririka's home; attends to clothing/aesthetics (a skirt her mother bought); consciously charming play with Ririka | Ordinary-state model includes aesthetic self-styling and paired domestic leisure. Independent cooking skill is not shown in V10 (V14 adds baking together in Kanade's kitchen, `HIBIKE-V14 / S02 / P0029-P0030`) | `S05 / P0001-P0004`; `S05 / P0035-P0048` |

- **Status:** [A].
- **Rows:** R-41.
- **Check:** V (V10); S (V14/S02).

### BG-03 — V12 additions: Kanade (ADD bullets)
- **Target:** `## HIBIKE-V12 behavior/gesture additions`.
- **Proposed:**

```markdown
- **Kanade after non-selection:** expressionless stare at Taki; no complaint - `HIBIKE-V12 / S03 / P0411`; `S04/P0868`.
- **Kanade possessive positioning:** appears beside Kumiko unannounced, clings, and closes in for the photograph before Mayu can be invited - `S03/P1211-P1235`.
- **Kanade surveillance:** tails Mayu - `S04/P0398-P0399`.
- **Kanade anger on Kumiko's behalf:** tears of anger - `S04/P0419-P0420`.
- **Kanade tokens:** photo note given as an amulet; hand contact before the performance - `S04/P1091-P1097`; `S04/P1134-P1138`.
```

- **Status:** [A].
- **Rows:** R-21, R-16, R-03.
- **Check:** V.

### BG-04 — V14 row "Kanade / Mayu threat" (REVISE)
- **Target:** `## HIBIKE-V14 behavior/gesture additions …` table.
- **Current:** "Deliberately avoids gathering information about Mayu despite normal information-seeking habit | avoidance is a high-threat variant, not low curiosity | `HIBIKE-V14 / S01 / P0011-P0020`".
- **Proposed row:**

| Character / context | Behavior / gesture | Modeling significance | Evidence |
|---|---|---|---|
| Kanade / Mayu threat (second-year, the day after the first-years join) | Does not want to know about Mayu personally despite her information habit. Contact itself is not avoided: probing on day 0, tailing in summer, motive questions at camp | The inversion is limited to personal knowledge and to early spring; do not generalize to contact avoidance | `HIBIKE-V14 / S01 / P0004-P0020`; `HIBIKE-V11 / S02 / P0800-P0834`; `HIBIKE-V12 / S04 / P0398-P0399`; `S06/P0082-P0086` |

- **Status:** [A].
- **Rows:** R-03, R-02.
- **Check:** V.

### BG-05 — V09: Kanade (ADD bullets)
- **Target:** `## HIBIKE-V09 behavior/gesture update`.
- **Proposed:**
  - **Kanade, received gratitude:** covered mouth, wavering eyes at Natsuki's thanks — `HIBIKE-V09 / S04 / P1420-P1428`.
  - **Kanade, collective loss:** open distress when the season ends; not masked — `S04 / P1484-P1494`.
- **Status:** [A].
- **Rows:** R-31, R-23.
- **Check:** V.

### BG-06 — V14 row "Kanade / private disappointment" (ANNOTATE)
- **Target:** `## HIBIKE-V14 behavior/gesture additions …` table, row `Kanade / private disappointment`.
- **Append to Modeling significance:** "Same containment at both V12 non-selections (`HIBIKE-V12 / S03 / P0411`, `P0464`; `HIBIKE-V12 / S04 / P0868`) and on the Kansai results night (`S06/P0031-P0034`). Contrast open display at collective loss (BG-05)."
- **Status:** [A].
- **Rows:** R-21, R-23.
- **Check:** V.

## 5. HIBIKE_MUSIC_PEDAGOGY_PERFORMANCE_LEDGER.md

### MP-01 — V09 table: Kanade→Natsuki peer pedagogy (ADD row)
- **Target:** `## HIBIKE-V09 music/pedagogy/performance update` table.
- **Proposed row:**

| Topic | V09 evidence | Analytical significance | Locator(s) |
|---|---|---|---|
| Kanade→Natsuki peer pedagogy | Junior diagnoses the senior's embouchure and breath support directly; help keeps flowing junior→senior even when the junior jokingly asks to be taught | Instructional direction can invert seniority once ability ranking is accepted. Kanade's V08 norm (never ask a junior, `HIBIKE-V08 / S04 / P1045`) is untested in her own second year | `HIBIKE-V09 / S02 / P0005-P0012`; `S05 / P0132-P0141` |

- **Status:** [A].
- **Rows:** R-27.
- **Check:** V.

### MP-02 — V12: Kanade's non-selections and selection critique (ADD)
- **Target:** `## HIBIKE-V12 music/pedagogy/performance additions`, new subsection.
- **Proposed:**

```markdown
### Accepting a selection while disputing the criteria (Kanade)

- Not selected for A at Kansai or at Nationals - `HIBIKE-V12 / S03 / P0403-P0415`; `S04/P0864-P0869`.
- Endorses two euphoniums in the band, the structure that excludes her, rather than lobbying for her own seat - `S03/P0566`; explains the change by ensemble balance - `S03/P0574`; judges Asuka outstanding - `S03/P0572`.
- Criticizes wavering criteria and contest-pandering, to Kumiko - `S03/P0557-P0564`; her seniority-favouritism suspicion is inference without evidence - `S03/P0584`.
- **Analytical rule:** a player can accept a selection against herself and still dispute the decision-maker's criteria; acceptance and critique are separate variables.
```

- **Status:** [A]; [D] for P0584.
- **Rows:** R-16, R-17, R-19, R-29.
- **Check:** V.

### MP-03 — V11 table: Kanade skill vector (ADD row)
- **Target:** `## HIBIKE-V11 music/pedagogy/performance additions` table (after the Kumiko/Kanade correction row).
- **Proposed row:** "| Kanade skill vector | Kumiko-perceived: precise fast passage (`HIBIKE-V08 / S04 / P0609`), unsmooth legato from over-guarding high notes (`HIBIKE-V08 / S04 / P0600`), slight rushing (`HIBIKE-V09 / S04 / P0035`), compressed triplet corrected (`S04 / P0546-P0552`). Kanade ranks Mayu above herself (`HIBIKE-V14 / S01 / P0016`). Kumiko privately rates herself technically above Kanade (`HIBIKE-V10 / S12 / P0622`). Small n, mostly [C]: model as below Kumiko and Mayu, not soloist level |"
- **Status:** [C] mostly; [A] for her own ranking.
- **Rows:** R-49, R-29.
- **Check:** S for V08/S04/P0600-0609, V09/S04/P0035 and V11/S04/P0546-0552; V for V14/S01/P0016 and V10/S12/P0622.

## 6. HIBIKE_INSTITUTIONAL_STATE_LEDGER.md

### IN-01 — V08 table: rows "Procedural legitimacy" and "Epistemic legitimacy" (LOCATOR)
- **Target:** `## HIBIKE-V08 institutional update — reproducing a successful culture` table.
- **Current (Procedural legitimacy):** "Newcomers explicitly ask whether seniority/relationships affect auditions; current rule is ability/current need | `S02 / P0506-P0536`".
- **Proposed Evidence for Procedural legitimacy:** `S03 / P0117-P0131` (Mirei's question and Kanade's reframe, `P0123`).
  - Keep `S02 / P0506-P0536` only if a separate newcomer question there is verified.
  - A keyword check of that range found no Kanade, Mirei or seniority terms (text not displayed), so another newcomer question there cannot be excluded.
- **Proposed Evidence for Epistemic legitimacy:** add `S03 / P0117-P0131` before "newcomer questions + eventual selection results…".
- **Status:** [A].
- **Rows:** R-13; errata E-02, E-13.
- **Check:** V (S03); keyword check only (S02).

### IN-02 — V12: member-level critique and the friction ethic (ADD)
- **Target:** `## HIBIKE-V12 institutional-state additions`, new subsection after `### Painful legitimacy`.
- **Proposed:**

```markdown
### Member-level critique without public challenge

- A non-selected second-year (Kanade) critiques Taki's criteria to the president in private, never to Taki, and calls the seniors' trust blind faith - `HIBIKE-V12 / S03 / P0557-P0588`.
- **Friction ethic before office:** relations that forbid collision are warped - `S03/P1016-P1018`.
- The same member appeals to club cohesion when advocating Kumiko - `S03/P0582`; whether this is rhetorical expedience or a real value conflict is unresolved.
- **Institutional rule:** accepted results and disputed criteria can coexist; private critique is routed through the president.
```

- **Status:** [A]; [B] friction ethic; [G] the cohesion tension.
- **Rows:** R-20, R-16, R-18.
- **Check:** V.

### IN-03 — V14 `### Distributed successor architecture`, Kanade clause (REVISE)
- **Target:** the bullet "Ririka = president …; Kanade = vice for support/strategic regulation; Mirei = drum major … - `S12/P0024-P0083`; `S13/P0012-P0089`."
- **Current Kanade clause:** "Kanade = vice for support/strategic regulation".
- **Proposed Kanade clause:** "Kanade = vice. Public rationale: excellent as support for Ririka (`S12/P0046`). Kumiko's private rationale reverses the direction: Kanade works best from behind others, and only Ririka can hold her reins (`S13/P0076`, `P0086`). Reina favoured Kanade for skill and was overruled (`S13/P0078-P0081`)."
- **Proposed added bullet:** "Kumiko conceals the private verdict and denies it when Kanade probes - `S12/P0048-P0049`. Regulation runs partly on Kanade, not only by her."
- **Status:** [A] (Ririka- and Kumiko-focalized).
- **Rows:** R-36, R-45, R-34.
- **Check:** V.

### IN-04 — V14 `### Conflict-policy pluralism`, Kanade bullet (ANNOTATE)
- **Target:** "Kanade explicitly rejects a zero-conflict health model; some collision can be productive - `S14/P0560-P0563`."
- **Append:** "First stated before office: `HIBIKE-V12 / S03 / P1016-P1018`."
- **Status:** [B].
- **Rows:** R-20.
- **Check:** V.
- **Depends on:** consistent with CS-10 and IN-02.

## 7. Entries considered and not proposed

- **No V13 entries.** Kanade does not appear in V13 (R-54).
- **No entry beyond V14/S15.** No Kanade state after the handoff is evidenced (R-54).
- **No change to the V08 institutional "Social legitimacy" row.** It is supported as written (`S04 / P1244-P1253`). The middle-school background is carried by CS-02.
- **No ledger entry for the Mirei-intervention range** (V08/S03/P0768-0800). It is specialist-only and is routed as a candidate reading erratum (E-03) pending verification (R-14).
- **No ledger entry for the 「非常に頑──いえ」 reading** (V14/S10/P0053, R-39) or the V08 mixed motive beyond CS-02's annotation. Both stay open questions in the monograph.
- **No ledger entry for the roster census** (R-56). It is context only.
