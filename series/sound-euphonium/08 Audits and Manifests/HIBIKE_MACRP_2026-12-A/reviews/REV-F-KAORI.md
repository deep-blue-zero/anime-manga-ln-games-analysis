---
title: "REV-F-KAORI — Reviewer A fidelity review of the Kaori Nakaseko monograph v0.2 draft"
artifact_id: REV-F-KAORI
artifact_type: macrp_fidelity_review
run_id: HIBIKE-MACRP-2026-12-A
participant_role: "Reviewer A — fidelity (MACRP protocol §10.1; initiation §5.5.1 acceptance item 2; generic method §17)"
subjects: [Nakaseko Kaori]
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
reviewed_artifact:
  path: "<working plane>/drafts/KAORI/HIBIKE_KAORI_CHARACTER_MONOGRAPH_v0.2_DRAFT.md"
  sha256: 010a692822856567173391ca8cfc570656ea014c048938d2d35c87272a13ca0a
companion_files_inspected:
  - path: "drafts/KAORI/INT-KAORI_RECONCILIATION.md"
    sha256: 5b76ecb06994f7f1cfb16221e5fd47f53d9f4c5313a5cd5f3a7a1e211ef06ec2
    extent: read in full
  - path: "drafts/KAORI/INT-KAORI_LEDGER_CHANGES.md"
    sha256: 234e6722837f864238d333445eb5ce6d9e88fb831b153c26d0afba2a5063cf33
    extent: keyword grep plus lines 84-111 only
created: '2026-12-06'
---

# REV-F-KAORI — fidelity review of `HIBIKE_KAORI_CHARACTER_MONOGRAPH_v0.2_DRAFT.md`

Notation follows the reviewed draft: [A] direct observation (focalizer named when not Kaori), [B] a focalizer's perception, [C] a character's theory or report, [C-self] Kaori's self-report, [D]/[E] inference, [G] unresolved. Locators use `HIBIKE-VXX / SNN / P####`; in tables the `HIBIKE-` prefix is dropped. Cues are kept to about 20 Japanese characters or fewer.

## 1. Receipt

**Role.** REV-F-KAORI, Reviewer A (fidelity) for the Kaori v0.2 draft, run HIBIKE-MACRP-2026-12-A. I did not write the draft or its companion files.

**Context separation.** I worked in my own subagent context. I received no messages from other participants. I never opened `coordinator/`, `probes_custody/`, any file under `findings/` (other than creating this one), any other draft or draft folder, the web, or git.

**Hashes verified before work (SHA-256, all matched).**

| File | SHA-256 |
|---|---|
| packets/COMMON_PACKET_W2.md | 40eb959347d989f75bea92e925353412934a20da9e76696c30d90a60dbe570c1 |
| packets/COMMON_PACKET.md | 52dc497c1b80969519d8c8f930ad84951478837869a4a3bc80642d4b8966d31b |
| packets/AMENDMENT_A3.md | f9b76c8a2267a8d80079a9f47c710012da460bcb9b84d7e63f88f1f26a12f642 |
| packets/AMENDMENT_A4.md | f4c38a14cb5e236693e550ec2b47ee1f2ae88b06f63c32d82a781808f9514fb8 |
| packets/REV-F-KAORI.md | 5edfc40c7dd238f4d8b1f24fddee16cd17c3cabe976791036716d7647c1a230e |
| drafts/KAORI/HIBIKE_KAORI_CHARACTER_MONOGRAPH_v0.2_DRAFT.md | 010a692822856567173391ca8cfc570656ea014c048938d2d35c87272a13ca0a |

**Inputs actually inspected.**
- Packets, read in full: COMMON_PACKET_W2, COMMON_PACKET, AMENDMENT_A3, AMENDMENT_A4, REV-F-KAORI. I also read `packets/AMENDMENT_A1.md`, because COMMON_PACKET_W2's preamble says it applies. It was not on the principal's hash list, so I did not verify it. I listed the file names in `packets/` once and opened no other packet.
- Reviewed draft: read in full.
- `INT-KAORI_RECONCILIATION.md`: read in full.
- `INT-KAORI_LEDGER_CHANGES.md`: a keyword grep (P0572, GRAD_TRIP, P0059, S13/P0002, P0099, P0047, 怖い, scarier) and lines 84–111 only.
- Governance: the section-heading list of the MACRP protocol and the generic method; protocol §7 (lines 289–375) and §10.1; generic method §17 and §19 (prose module).
- Baseline artifacts: **none opened.** I did not open the v0.1 monograph, any reading, any ledger or the Asuka monograph.

**Source ranges actually read.** Every window was opened with a logging helper in `_scratch/REV-F-KAORI/`. Each one is a cited, contested or name-located paragraph with about five paragraphs or fewer of context on each side. Where the draft cites many paragraphs close together, the A4 neighbourhoods run into each other, so some windows are longer than eleven paragraphs. Each such window is still the union of ±5 neighbourhoods around cited locators. **Disclosure:** in effect this covered three densely cited stretches nearly in full: V13/S02 P0513–0572, V10/S03 P0037–0118 (with gaps) and V01/S05 P0353–0381. I flag this as a possible strict-reading exceedance of A4's "no whole scenes" clause. I did not widen any window beyond a cited or located paragraph's neighbourhood.

- **V01** (179 paragraphs, 6.0%): S02 P0234–0237, P0327–0331; S03 P0131–0133, P0513–0527; S04 P0038–0047, P0376–0388, P0444–0447; S05 P0236–0240, P0248–0256, P0266–0275, P0353–0381, P0510–0519, P0572–0576, P0587–0604, P0631–0633, P0654–0662, P0666–0671, P0680–0696, P0749–0752.
- **V02** (52, 2.0%): S03 P0033–0035, P0048–0059, P0147–0150, P0265–0272, P0676–0680, P0685–0687, P0707–0711; S04 P0613–0621; S05 P0034–0036.
- **V03** (141, 4.6%): S02 P0470–0473, P0563–0566; S03 P0031–0040, P0704–0707, P0717–0723; S04 P0093–0117, P0119–0133, P0138–0150, P0166–0170, P0350–0353, P0368–0371, P0595–0598, P0656–0660, P0704–0708, P0717–0727, P1050–1053, P1109–1112, P1350–1354, P1377–1384.
- **V04** (57, 2.6%): S02 P0133–0136, P0155–0162, P0189–0195; S08 P0041–0045, P0052–0056; S09 P0041–0044; S10 P0038–0041; S11 P0146–0148, P0154–0160, P0237–0242; S14 P0046–0049.
- **V07** (81, 4.9%): S01 P0341, P0345, P0349–0351, P0370–0377, P0381–0384, P0388–0398, P0405–0413, P0444–0447, P0460–0467, P0970–0976, P1001–1004; S02 P0060–0063, P0188–0190, P0485–0490, P0549–0556.
- **V08** (12, 0.4%): S03 P0061–0067; S04 P0223–0227.
- **V09** (25, 0.8%): S04 P1366–1376, P1378–1381, P1389–1394, P1405–1408.
- **V10** (165, 7.0%): S03 P0001–0005, P0007–0011, P0017–0021, P0037–0052, P0064–0068, P0072–0080, P0084–0100, P0103–0118; S07 P0019–0024, P0028–0032, P0044–0060, P0066–0075, P0079–0105, P0121–0123, P0138–0141, P0149–0151, P0171–0175; S13 P0001–0007.
- **V11** (2): S02 P0600; S03 P1049.
- **V12** (121, 3.7%): S03 P0882–0885; S04 P0524–0538, P0545–0553, P0555–0567, P0568–0591, P0594–0600, P0606–0611, P0619–0634, P0650–0664, P0669–0672, P0689–0692, P0749–0752.
- **V13** (129, 4.7%): S02 P0470–0475, P0513–0572, P0578–0590, P0594–0598, P0607–0612, P0833–0840, P0900–0904; S04 P0060–0071, P0077–0079, P0322–0326, P0389–0391, P0526–0528.
- Not opened: V05, V06, V14.
- Whole-corpus aids: a per-volume count of 香織|中世古 (counts only), and per-volume lists of hit **paragraph IDs only, without text**, to choose my own sample.

**Order of work.**
1. Packets.
2. The draft, in full.
3. The reconciliation record.
4. Source verification of the draft's locators.
5. Governance sections.
6. Own sample, chosen from ID lists, then read.
7. A ledger-changes grep, to check whether errors were propagated.

Because I read the draft before the source, anchoring on its framing was possible. I limited it by checking the speaker, focalizer and chronology of each paragraph.

**Findings and drafts seen.** No finding records. Drafts: only the three KAORI files above. Other participants' content appears only where the reconciliation record quotes or summarises it.

**Probe material seen.** None.

**Amendment A3 disclosure.**
- (a) I never listed the runtime's shared scratchpad directory or any of its subfolders.
- (b) I never opened, read or ran any file there. I never saw `draw.py` or a `pd3` folder.
- My helper (`rd.py`) and its log (`readlog.txt`) are in `_scratch/REV-F-KAORI/` only.

**Auto-loaded instructions observed.**
- The workspace `AGENTS.md` (layout and version-control rules).
- The user's auto-memory index (`MEMORY.md`, index lines only).
- A git-status snapshot and a commit-attribution reminder (not acted on; no git run).
- An environment note naming the runtime model.
- A skills list and connector/server instructions (none used).

**Latent-knowledge statement.**
- I recognise the franchise and have general background familiarity with its characters and broad arcs, including adaptations. This **cannot be excluded**.
- I did not use recalled detail as evidence. Every finding below rests on a paragraph I opened, and every correction cites it.

**Observed model/effort settings.** The environment note names the model as [model identifier withheld: operator rule, no model identifiers in repository artifacts; as recorded by the participant; matches the owner-specified model: yes] Reasoning effort is UNKNOWN.

## 2. Sampled scope

**Checked against the source:**
- The circumstances block.
- The five ownership rules.
- All 12 state-table rows (dating and focalizer).
- The §3 generative-rule anchors and every corrected bullet.
- §4 stable and developmental claims.
- §5.1–§5.8.
- §6.
- All ten mechanisms, by their behaviour anchors, and the seven arbitration rows.
- §8 conflict and repair claims.
- §9.1–§9.4.
- §10 heuristics.
- §12 person reference, register, Kansai examples, finals, prohibitives, ちゃん forms and paralinguistic cues.
- Most §13 address-form rows.
- §14 rows: detour, chips, soft-serve, sugar, survey, Twinkle, costume, plush cats, sunflowers, matching items, flat-share, instrument, Kitauji music, uniform, alumna visits, bus.
- §15 locators.
- §16–§17 anchors.
- §19 and §19.1 locators.
- KC-04, KC-05, KC-13 to KC-16.
- U-01 to U-08 and U-13.

In all, about 170 distinct cited locators resolved to their paragraphs.

**Not checked, or only partly:**
- §22 rows not covered by the checks above.
- §23 scenario guidance, which I tested only through my own sample.
- §24–§25 history.
- §13 forms used by others toward Kaori: only 中世古先輩 at V13/S02/P0532 was checked. Yuuko's はる honorific was not checked.
- V13/S02 P0386–0512 (U-12): not read.
- V08/S02.
- V11 beyond two hit lines.
- The claim that "Kaori-focal interior exists only in V10/S03". This is a corpus-wide negative I cannot verify under A4.
- The ledger change set, beyond a grep.
- Anything on the Asuka side.

This is a sampled fidelity review. It does not imply exhaustive verification of every locator or claim.

## 3. Rule-by-rule table

Statuses: `PASS`, `PASS_WITH_BOUND` (bound stated), `NEEDS_TARGETED_SOURCE_REVIEW`, `INSUFFICIENT_EVIDENCE`. "RF" points to §6.

| # | Draft item | Locators checked | Finding | Status |
|---|---|---|---|---|
| 1 | Circumstances: part leader; nursing school 府内; flat-share | V01/S02/P0236; V10/S07/P0048; V12/S04/P0537 | All resolve. P0236 is public です/ます speech. P0048 is Haruka-focal narration, and its job-fit appraisal is Haruka's [B] | PASS |
| 2 | 407 paragraphs; none in V05/V06/V14 | per-volume counts | 86+27+56+38+28+13+9+77+2+33+38 = 407; zero in V05, V06, V14 | PASS |
| 3 | Ownership rule 1 (test theory is Kaori's) | V10/S03/P0074 | Kaori-focal 勝手に推測している | PASS |
| 4 | Ownership rule 2 (Asuka's 納得 vs Kumiko's 負けたかった) | V01/S05/P0589–0604, P0694–0695 | Both resolve. But Kumiko's conclusion is prompted by recalling Asuka's words (不意にあすかの声が、耳元で蘇る, P0695). It is distinct in content but not independent (RF-07) | PASS_WITH_BOUND |
| 5 | Ownership rule 3 (Natsuki's 自己肯定感, 天使のように) | V13/S02/P0521, P0568 | 自己肯定感 is at P0521; 天使のように is at **P0568** (RF-08) | PASS_WITH_BOUND |
| 6 | Ownership rule 4 (V12 P0584 is Kumiko's) | V12/S04/P0584 | 見える, Kumiko-focal | PASS |
| 7 | Ownership rule 5 (reports counted once per event) | V02/S03/P0686; V04/S10/P0039 | Two Yuuko reports of one event, correctly merged | PASS |
| 8 | State `KAORI@Y1` | V10/S03/P0017 | 一年目の秋 | PASS |
| 9 | State `KAORI@Y2` | V13/S02/P0474, P0588; V04/S10/P0040 | Y2 setting confirmed (Mizore-focal: トランペットの二年生) | PASS |
| 10 | States `Y3_PRE_SOLO`, `V01_SOLO`, `Y3_POST_CONCESSION`, `V03_ASUKA_CRISIS` | V01/S02–S05; V04/S02/P0133; V02/S03–S05; V03/S03–S04 | Dating and focalizers resolve. V04/S02 is pre-Sunfes (サンフェスの衣装, P0133) | PASS |
| 11 | State `KAORI@RETIRED` | V07/S01/P0341, P0345; V07/S02/P0189 | すでに引退; 引退式から…日はたって; 明日の卒業式 | PASS |
| 12 | State `KAORI@GRADUATION_LETTER` | V10/S03/P0002; V10/S13/P0002 | The letter is framed as written before the ceremony; Yuuko says it was written on graduation day. The draft's reconciliation of the two is acceptable | PASS |
| 13 | State `KAORI@GRAD_TRIP` "exact order relative to the ceremony [G]" | V10/S07/P0021; V10/S03/P0003 | **Contradicted.** P0021 places the trip after graduation in March (晴香たちは北宇治高等学校を卒業した). The letter anticipates it as future (卒業旅行でまた会えるとはいえ). Only the order relative to the joint concert stays open (RF-03) | INSUFFICIENT_EVIDENCE (for the [G]); correction required |
| 14 | States `POSTGRAD_MARCH`, `COLLEGE_1`, `COLLEGE_2` | V07/S02/P0489; V13/S04/P0061; V09/S04/P1370; V12/S04 | 卒業したいまも. V13/S04 is set as Yuuko and Natsuki's own graduation nears (卒業式近いから, P0061), which fits COLLEGE_1. V12 resolves | PASS |
| 15 | §3 generative rule anchors | V10/S03/P0104, P0116; V12/S04/P0588 | All resolve. P0104 is Kaori-focal thought; P0116 is the letter; P0588 is 無理やりお願いした | PASS |
| 16 | §3 bullet: Natsuki 辞めないでね; opinion not important | V13/S02/P0525, P0533 | Resolves. Natsuki also says she does not intend to quit (P0529) | PASS |
| 17 | §3 bullet: practice; re-audition on the day before | V01/S05/P0575, P0632, P0656–0661 | Resolves | PASS |
| 18 | §3 bullet: tries to stop Yuuko, fails; tears deepen sympathy | V01/S05/P0250–0251, P0270–0274 | 香織が制止する。しかし優子は止まらない. An earlier calming appeal at P0240 is not cited (OI-03) | PASS |
| 19 | §3 bullet: presses Asuka for a verdict; names the deflection | V01/S05/P0367–0375 | Resolves (overheard) | PASS |
| 20 | §3 bullet: V03 pursuit, guarding, pressing, embrace | V03/S04/P0093–0117, P0718–0727 | Resolves | PASS |
| 21 | §3 bullet: 好き, 私から; letter proposal | V10/S03/P0076–0080, P0115–0116 | Resolves. More exactly, Kaori tells Asuka that she is loved, and when asked by whom, answers 私から | PASS |
| 22 | §3 bullet: "corrects Asuka in front of juniors in Y2, in March of Y3, in V09 and in V12" | V13/S02/P0561, P0568; V10/S07/P0059; V09/S04/P1391; V12/S04/P0622–0625 | Y2 and V12 resolve. **March of Y3:** no junior is present; the bath holds three third-years, and the junior criticised (Natsuki) is absent. **V09:** Kaori calms Asuka for borrowing the club cheer (それはあすかの台詞じゃないでしょ); it does not protect a junior (RF-02) | NEEDS_TARGETED_SOURCE_REVIEW → corrected wording required |
| 23 | §4 stable: reputation; いい子ちゃん; kindness reports | V13/S02/P0474; V01/S03/P0131–0133; V04/S10/P0040; V08/S04/P0224–0225 | Resolve | PASS |
| 24 | §4 stable: accurate status perception | V01/S04/P0378–0381; V01/S05/P0692 | Resolves | PASS |
| 25 | §4 stable: retention advocacy "in Y3 with Hazuki" | V01/S02/P0329 | P0329 shows encouragement of a beginner who cannot yet produce a note. Retention is not at issue (RF-09) | PASS_WITH_BOUND |
| 26 | §4 stable: calling out deflection Y1 → V12 | V10/S03/P0043–0045; V01/S05/P0375; V10/S03/P0003; V12/S04/P0609 | Resolves. V12 P0609 calls out Asuka's offhand agreement (テキトーに相槌), a close cousin of deflection | PASS_WITH_BOUND |
| 27 | §4 developmental 1: Y1 "then gives a deeper reason, Asuka's existence itself" | V10/S03/P0090, P0098–0100 | 特別だから is speech (P0090). The "existence itself" reason at P0099 is **unspoken thought**: 即座に否定しなかった; うまく言葉が出なかった (P0100) (RF-04) | NEEDS_TARGETED_SOURCE_REVIEW → corrected wording required |
| 28 | §4 developmental 2: voicing critique Y1 → Y2 → Y3 → V12 | V10/S03/P0047–0052; V13/S02/P0544, P0588; V12/S04/P0566 | Resolves, apart from the 飼い殺し attribution (row 33) | PASS_WITH_BOUND |
| 29 | §4 "early trait revealed late" (directness) | V10/S03/P0076–0080 vs V01/V03 conduct | Consistent with protocol §7.4 REVEALED_NOT_NEW: there is earlier consistent conduct (V01 pressing; V03 pressing) | PASS |
| 30 | §5.1 continuity anchors | V10/S03/P0019, P0111–0112; V13/S02/P0525, P0528; V02/S03/P0686; V04/S10/P0039; V03/S03/P0035; V03/S04/P0109 | Resolve. P0109's イヤやな concerns the contest without Asuka | PASS |
| 31 | §5.2 integrity: first-person 胸を張れるのかな; hedges | V10/S03/P0050, P0052; V13/S02/P0544 | Resolves | PASS |
| 32 | §5.3 recognition and decisive answer; U-01 "triangulation" | V01/S05/P0367–0377, P0592–0604, P0695; V02/S04/P0617; V12/S04/P0563–0566 | Locators resolve. But P0563–0566 concern fear of the advocacy escalating beyond control, not the purpose of the re-audition. P0617 concerns accepting the outcome. Kumiko's reading derives from Asuka's (RF-07) | PASS_WITH_BOUND |
| 33 | §6 "structural account… (飼い殺し) [A, Kaori-focal] P0047" | V10/S03/P0047–0049 | **Speaker error.** Kaori leaves her clause unfinished (言い方は悪いかもしれないけど──). 飼い殺し is Asuka's completion (あすかが笑いながら引き取った, P0049), and Kaori frowns (RF-05) | NEEDS_TARGETED_SOURCE_REVIEW → correction required |
| 34 | §6 noticing Natsuki; seniority nuance; rumour rebuttal; Haruka's face; Kumiko's problem | V13/S02/P0514, P0540–0542; V10/S03/P0039; V10/S07/P0085–0087; V12/S04/P0557, P0561 | Resolve | PASS |
| 35 | §6 de-centring as CANDIDATE with three rivals | V13/S02/P0533 | Single occurrence, correctly downgraded | PASS |
| 36 | M-K1 persistence through procedure; concession | V01/S04/P0378–0381; V01/S05/P0575, P0632, P0656–0662, P0668–0670, P0681–0692 | All resolve. Taki puts the decision to her (あなたがソロを吹きますか, P0681) and she declines, which fits "concedes once decisive" | PASS |
| 37 | M-K2 retention advocacy | V13/S02/P0522–0552; V12/S04/P0629–0633 | Behaviour anchors resolve. **Errors field:** "Asuka later says Kaori is the scarier one [C Asuka] P0572" is wrong. P0572 is Natsuki's own interior, and her unease comes from Kaori's unconditional kindness (無条件の優しさ). P0531 (釘を刺されたのだろうか) is correctly [B] (RF-01). OCC-032 (Asuka, a peer) and Hazuki (encouragement) stretch the "juniors" scope (RF-09) | PASS_WITH_BOUND (after RF-01) |
| 38 | M-K3 protective correction (juniors present) | as row 22; V12/S04/P0623–0628 | Behaviour exists in V13 and V12. The trigger and inhibitor are **contradicted** by V10/S07/P0059: she corrects Asuka on behalf of an **absent** junior, so "with no junior present… rather than protecting anyone" is false. V09/P1391 is not protective (RF-02) | NEEDS_TARGETED_SOURCE_REVIEW → re-scope required |
| 39 | M-K4 pursuit under blocked access | V03/S03/P0035–0039, P0704–0706, P0718–0723; V03/S04/P0093–0150, P0597; V10/S03/P0110 | All resolve. Kaori named the operation (Natsuki report, P0706); the memo recommends 幸富堂 chestnut buns (P0723); Aoi's report is at P0597. "Intolerable" overstates イヤやな (P0109) | PASS_WITH_BOUND (wording) |
| 40 | M-K5 composure and leakage | V03/S04/P0659, P0706–0707; V01/S04/P0386–0387; V01/S05/P0270–0273; V03/S04/P0720 | Resolve. P0659 is narration after Yuuko's speech at P0658 | PASS |
| 41 | M-K6 direct ask with way out and reply demand | V10/S03/P0003, P0076–0080, P0104, P0106, P0112–0116; V12/S04/P0588–0590 | Resolve | PASS |
| 42 | M-K7 attempted de-escalation | V01/S05/P0250–0274, P0361; V07/S02/P0552; V10/S07/P0073 | Resolves. "She feels responsible, as shown by ごめん" is inference [E], not [A]; Asuka answers that it is not Kaori's fault (P0362) (RF-09) | PASS_WITH_BOUND |
| 43 | M-K8 regret avoidance (CANDIDATE) | V02/S04/P0620; V10/S03/P0005; V10/S13/P0002; V12/S04/P0629–0633 | V10/S13/**P0002** holds only the letter precedent. The regret advice (伝えておかないと後悔しちゃうよ) is at **P0004** (RF-06). The rest resolves | PASS_WITH_BOUND (locator fix) |
| 44 | M-K9 specialness frame | V10/S03/P0066–0067, P0090, P0098–0100; V12/S04/P0579–0583 | Resolve, subject to RF-04 on how P0099 is described | PASS_WITH_BOUND |
| 45 | M-K10 low-stakes mischief | V12/S04/P0533, P0565, P0657–0661; V10/S07/P0173–0174 | Resolve. いたずら成功 is the narrator's simile for a wink (とばかりに), not her words. The cookie-wrapping offer is made to Kumiko (P0661) (RF-08) | PASS_WITH_BOUND |
| 46 | Arbitration rows | as M-K rows | The M-K3 row ("correct when a junior is present") inherits RF-02. Other rows resolve | PASS_WITH_BOUND |
| 47 | §8 V12 "authoritative こら, which Asuka obeys (P0627)" | V12/S04/P0622–0628 | こら is at P0623. Asuka denies (いじめてないもーん, P0624) and protests (P0626), then complies with the cookie redirection (P0627–0628) (RF-08) | PASS_WITH_BOUND |
| 48 | §8 "Adverse note. Asuka says Natsuki should fear Kaori more [C Asuka] P0572" | V13/S02/P0553–0572 | **Misattributed** (RF-01). Asuka's only related line is the joking ちょっと香織、うちの後輩をいじめんとって… (P0553), which Kaori rebuts (P0555) | NEEDS_TARGETED_SOURCE_REVIEW → correction required |
| 49 | §8 repair list | V01/S05/P0268, P0361, P0692; V03/S04/P1352, P1378–1383 | Resolves. At P1352 Kumiko infers that the thanks rests on mistaking Reina's shout for encouragement (P1353) [B] (OI-04) | PASS |
| 50 | §9.1 care list | V13/S02/P0835; V08/S04/P0224; V01/S02/P0329; V04/S02/P0161; V03/S04/P1378–1379, P0168–0170; V12/S04/P0596 | Resolve. "Late at night" (V04/S02/P0161) is not established inside the A4 window (OI-07) | PASS_WITH_BOUND |
| 51 | §9.2 Yuuko devotion pleasing and troubling | V01/S05/P0355 | Resolves | PASS |
| 52 | §9.3 exclusivity, love, cohabitation; non-following counterexample | V10/S03/P0019; V12/S04/P0537; V10/S07/P0079–0103 | Resolve. Same trip: she deliberately sits beside Asuka first (わざわざあすかの隣から, V10/S07/P0029), which bounds the counterexample (OI-02) | PASS_WITH_BOUND |
| 53 | §9.4 intimacy facts; confession re-enactment; jealousy downgraded | V10/S03/P0007–0011, P0086, P0095; V02/S03/P0058; V03/S04/P0724; V07/S01/P0412, P0462; V09/S04/P1392; V07/S02/P0488–0489 | Resolve. P0462 is Kumiko's self-dismissed 剣呑 | PASS |
| 54 | §10 heuristics | V12/S04/P0566, P0583, P0589–0590; V10/S03/P0039, P0050, P0104; V10/S07/P0073; V13/S02/P0544 | Resolve | PASS |
| 55 | §11 blind spots | V10/S03/P0098–0100, P0110–0111; V12/S04/P0588 | Resolve, with RF-04 for P0099 | PASS_WITH_BOUND |
| 56 | §12 person reference (私; うち only as in-group possessive) | V01/S05/P0268; V10/S03/P0080; V12/S04/P0557; V13/S02/P0540; V04/S11/P0159 | Resolve. The うちの in V07/S01/P0463 near a Kaori scene is Haruka's (P0464), so it does not contradict. うちのクラス is grammatically first-person possessive; "in-group possessive" is a fair gloss | PASS_WITH_BOUND |
| 57 | §12 register (です/ます to Taki, public; letter mixed) | V01/S02/P0236; V01/S04/P0040; V01/S05/P0684–0686; V10/S03/P0116 | Resolve | PASS |
| 58 | §12 Kansai: frequent Y3; light later; "largely standard in Y1 memory speech and Y2" | Y3 forms listed; V07/S01/P0393; V10/S07/P0075, P0150; V12/S04/P0528, P0537; V10/S03/P0047; V13/S02 turns | Y3 and later examples resolve; V07/S01/P0393 is Kaori's (Kumiko turns to her at P0391). Y2 turns are standard. **Y1 has at least one Kansai copula:** 空気やからかなって (P0047). "Largely" survives (OI-08) | PASS_WITH_BOUND |
| 59 | §12 finals and prohibitives; ちゃん forms; ふふ; もう; unreadable laugh | V12/S04/P0599, P0623; V13/S02/P0561, P0568, P0545, P0555; V09/S04/P1391; V07/S01/P0350, P0407; V03/S04/P0107; V12/S04/P0546; V10/S07/P0051, P0173; V01/S05/P0356 | Resolve | PASS |
| 60 | §12 emotional variants table | V01/S05/P0272; V10/S03/P0106; V03/S04/P0111; V12/S04/P0533, P0622 | "corrective こら" is at P0623. "mischievous いたずら成功" is narration, not speech (RF-08) | PASS_WITH_BOUND |
| 61 | §13 address forms | V03/S04/P0099, P0120, P0145, P1352, P1383; V12/S04/P0526; V13/S02/P0519; V07/S01/P0407; V10/S07/P0092–0094, P0101; V01/S05/P0688; V04/S11/P0147 | Resolve. Some listed locators (V12 P0565, V13 P0525/P0550) carry no address form but support the "typical acts" column | PASS |
| 62 | §14 ordinary-life rows | see §2 | Resolve, except: pineapple is the shop staff's recommendation she relays (店員さんのおすすめ…らしいよ, V02/S03/P0055); the bus singing is on the way **to** the contest venue, and she joins after Asuka, 苦笑しながら (V01/S05/P0751–0752) (OI-05) | PASS_WITH_BOUND |
| 63 | §15 nonverbal locators | V10/S03/P0008; V01/S03/P0515, P0520–0525; V03/S02/P0565; V02/S05/P0035; V03/S04/P0146; V10/S07/P0102; V13/S02/P0552 | Puffed cheeks are at **P0008**, not P0011. The arm tug and release are at **P0520–P0523**, not P0525 (RF-08). "Relief" at V02/S05/P0035 is interpretive (OI-06) | PASS_WITH_BOUND |
| 64 | §16 musical claims | V01/S03/P0133; V08/S03/P0066; V01/S05/P0668–0670; V02/S04/P0615–0620; V07/S01/P0446 | Resolve. The V08/S03 speaker is not named in the window; she calls Kumiko 黄前ちゃん, which fits Tomoe | PASS_WITH_BOUND |
| 65 | §17 authority and institution | V10/S03/P0047–0050, P0066; V13/S02/P0540–0544, P0588, P0611; V08/S04/P0226; V03/S02/P0472; V03/S04/P1352; V07/S02/P0189; V13/S04/P0070; V09/S04/P1375; V11/S02/P0600; V11/S03/P1049; V08/S04/P0225; V10/S03/P0114; V12/S04/P0549–0552 | Resolve. The Y1 bullet inherits RF-05 | PASS_WITH_BOUND |
| 66 | §19 relationship rows (Reina, Kumiko, Natsuki, Haruka, Aoi, Mizore, network, Taki, family, Kitauji) | as above; V01/S04/P0046; V02/S03/P0034; V10/S03/P0004; V04/S02/P0133 | Resolve | PASS |
| 67 | §19.1 (ii) Asuka-owned "Kaori is scarier than Asuka (V13/S02/P0572)" | V13/S02/P0572 | Misattributed (RF-01) | NEEDS_TARGETED_SOURCE_REVIEW → correction required |
| 68 | §19.1 other items | V10/S03/P0073, P0084; V03/S04/P0150; V12/S04/P0628, P0630, P0662–0663; V01/S05/P0381; V10/S07/P0088, P0122; V13/S02/P0566; V09/S04/P1394 | Resolve | PASS |
| 69 | §19.2 "Y2: Asuka indifferent to Kaori's exclusion [A, Natsuki-focal] (P0585)" | V13/S02/P0585 | Natsuki reads Asuka's face [B] as wanting the confrontation over. It is not specifically about Kaori's exclusion (RF-09) | PASS_WITH_BOUND |
| 70 | KC-04, KC-05, KC-13, KC-14, KC-16 | as above | Supported | PASS |
| 71 | KC-15 "Edgeless softness… Asuka calls her the scarier one (P0572)" | V13/S02/P0531, P0551–0553, P0572 | Owner and meaning are both wrong (RF-01). The firm prohibitives support the constraint; P0572 does not | NEEDS_TARGETED_SOURCE_REVIEW → correction required |
| 72 | U-01 "Confidence: high" | as row 32 | Overstated. Two of the three legs are not independent of Asuka's account or not on point (RF-07) | PASS_WITH_BOUND (lower to moderate) |
| 73 | U-02 bounded between P0090 and P0099 | V10/S03/P0090, P0099 | Acceptable once P0099 is marked as unspoken thought (RF-04) | PASS_WITH_BOUND |
| 74 | U-03 to U-08, U-13 | as above | Supported | PASS |
| 75 | §2/§13 Natsuki's 中世古先輩 → 香織先輩 | V13/S02/P0532 | 中世古先輩 (Y1) confirmed; the later form was not checked | PASS_WITH_BOUND |
| 76 | Reread risk (task 1) | — | No claim needs a whole-volume reread. The V01, V03 and V13/S02 arcs are covered by targeted windows | PASS |
| 77 | Retellings not counted as independent | OCC-010 re-presentations; OCC-013; V13/S04/P0527 | Handled correctly. V13/S04/P0527 re-presents Yuuko's V10/S13 letter verbatim; the draft does not count it, which is correct | PASS |
| 78 | V11–V12 / V13 / V14 separation; no backporting | — | No V12 conduct is backported into Y3 states. V13 material is assigned to Y2 or COLLEGE_1 correctly. V14 has no Kaori paragraphs | PASS |
| 79 | Cue length | throughout | All cues sampled are 20 characters or fewer | PASS |

## 4. Own-sample results

**Rule.** I chose uncited Kaori name-hit paragraph IDs from the per-volume ID lists, spread across eight volumes and across ordinary life, retirement, travel, adult life, the Y2 regime and the V03 arc. I preferred occurrences with Kaori conduct, and also took three items the draft lists as unchecked limits. Each was read under the A4 bound. A2 (V01/S05/P0240) is extra context inside a cited occurrence and is not counted.

| # | Locator (focalizer) | What the source shows | Draft prediction tested | Result |
|---|---|---|---|---|
| S-01 | V01/S04/P0444–0447 (Kumiko) | Asuka says she is going to the festival with Kaori: 今日はデートやから [C Asuka] | §9.3/§14: voluntary shared time with Asuka; KC-10 keeps the label open | consistent (bounded: Asuka's framing; Kaori off-page) |
| S-02 | V01/S05/P0512–0519 (Kumiko) | First-years argue about factions. Hazuki likes Kaori but not the people around her [C Hazuki] | M-K7 / KC-04: Kaori is distinct from her advocates and has no control over them | consistent (other-owned) |
| S-03 | V02/S03/P0265–0270 (Kumiko) | After Taki notes Reina's off solo, Kaori watches Reina with a worried face [A] | Reina row: rival → care; post-concession state | consistent; also resolves the draft's unchecked limit on X's P0270 |
| S-04 | V03/S04/P0370 (Kumiko) | Kumiko judges the retrieval operation a failure at that point; Kaori's chestnut buns were eaten by Asuka and Kumiko | M-K4 errors; P0110 self-assessment kept separate | consistent (Kumiko's interim verdict) |
| S-05 | V07/S01/P0370–0383 (Kumiko) | Kaori laughs behind her hand at Asuka's feigned innocence, then deliberates over the survey (悩んじゃうなあ) while Asuka writes fast | RETIRED "constructive and light"; soft finals; light Kansai | consistent (standard speech in this turn) |
| S-06 | V07/S01/P0970–0975, P1003 (Kumiko) | At the regular concert, retired Kaori comes with Haruka to help (今日はお手伝いに来たの); Yuuko rushes to her; she smiles shyly, hand to cheek | §17 after retirement; Yuuko-embarrassment repertoire | consistent; NEW_EVIDENCE for RETIRED |
| S-07 | V07/S02/P0060–0062 (Kumiko) | Kaori attends joint-concert practice; Yuuko is the happiest about playing with her | §17; ordinary life | consistent (same habit as S02/P0189) |
| S-08 | V09/S04/P1367–1372 (Kumiko) | Kaori in a white dress matching Asuka's black one. Passing along the aisle, she is stopped and Kitauji is pointed out | §14 matching items (REPEATED_VOLUNTARY_CHOICE); "insisted on the visit" [C Asuka] | consistent with matching; bounded: the approach to the band in that moment is Asuka's initiative |
| S-09 | V10/S07/P0019–0032 (Haruka) | Kaori asks Asuka, head tilted, whether she dislikes skiing; blushes after sneezing when teased; deliberately enters the bath beside Asuka; laughs behind her hand | §9.3 attachment; §15 head tilt; KC-05 counterexample | consistent; **bounds KC-05**: proximity-seeking comes before the later non-following |
| S-10 | V10/S07/P0066–0069 (Haruka) | Kaori, looking worried (Haruka's perception), asks Asuka why she made Yuuko president | §19 Yuuko row: conduct-only; defends Yuuko (P0073) | consistent; NEW_EVIDENCE (she starts the topic) |
| S-11 | V12/S04/P0568–0576 (Kumiko) | Kaori asks about Reina, laughs behind her hand, says Reina must be glad to be with Kumiko, and tilts her head | Reina row (care); §15 | consistent |
| S-12 | V13/S02/P0594–0596 (Natsuki) | First-years say it is plainly wrong that Kaori is not an A member | Y2 reputation with first-years; "even when defended" (P0588) | consistent (other-owned) |
| S-13 | V04/S09/P0041–0044 (Midori-section) | Hazuki wants to be "ほわほわ系" like Kaori; Midori loves her | §19 network row: specialist report, unchecked | consistent; confirms the report (other-owned) |
| S-14 | V04/S11/P0237–0241 (Kumiko) | Kumiko and Shuuichi: Kaori wore the costume because she was 宣伝隊長; she is sometimes a little odd | §14 enthusiasm; M-K10 includes the V04 costume | consistent (other-owned) |
| S-15 | V12/S03/P0884 (Kumiko speaking) | Kumiko tells Reina that Kaori was good, and would have been outstanding without Reina | §17 institutional legacy as other-owned memory | consistent; resolves the draft's unchecked limit O-05 |

**Summary.** Of 15 occurrences, 15 are consistent (several with bounds) and none contradicts the draft. Two bound or refine claims: S-08 on the visit initiative, and S-09 on KC-05. Three recurrences the draft does not model surfaced:
- a hand-to-mouth laugh: V13/S02/P0545, V07/S01/P0371, V10/S07/P0031, V12/S04/P0572;
- a head tilt while waiting: V10/S07/P0019, V13/S02/P0549/P0552, V12/S04/P0576;
- active concern about Yuuko's welfare, initiated by Kaori: S-10.

Limit: only five items carry substantial Kaori conduct beyond a gesture (S-03, S-06, S-09, S-10, S-11). The sample is a consistency check, not a held-out test.

## 5. Reconciliation spot-check

| RR | Disposition in the record | Source check | Result |
|---|---|---|---|
| RR-01 | Practice labels: act [A]; memorisation [B]; secrecy and duration [C Asuka] | V01/S05/P0575, P0589–0590 | confirmed |
| RR-02 | V07 re-dating | V07/S01/P0341, P0345; S02/P0189, P0489 | confirmed |
| RR-03 | Jealousy downgraded; exclusivity anchors | V07/S01/P0462; V10/S03/P0019; V03/S04/P0104 | confirmed |
| RR-04 | V10/S03 split | V10/S03/P0002, P0017 | confirmed |
| RR-05 | "P0099 gives a reason" | V10/S03/P0099–0100 | **confirmed with bound**: the reason is represented thought, never voiced (RF-04) |
| RR-07 | Nursing facts | V10/S03/P0114; V10/S07/P0046–0048; V12/S04/P0549–0551 | confirmed |
| RR-08 | Protective correction "confirmed in Y2, March of Y3, V09, V12" | V13/S02/P0561, P0568; V10/S07/P0059; V09/S04/P1391; V12/S04/P0623–0625 | **partly not supported**: P0059 has no junior present; P1391 is not protective (RF-02) |
| RR-10 | Re-audition costs | V01/S05/P0632, P0657–0658 | confirmed |
| RR-11 | "Stops Yuuko" is wrong | V01/S05/P0250–0251, P0273–0274 | confirmed |
| RR-12 | Y2 silence; behind-the-scenes action | V13/S02/P0588, P0611; V08/S04/P0224, P0226 | confirmed |
| RR-13 | V02 self-report | V02/S04/P0617, P0620; S05/P0035 | confirmed (but see RF-07 on what it triangulates) |
| RR-14 | Post-concession Reina evidence | V02/S03/P0034; V03/S04/P1352, P1383; V04/S11/P0147 | confirmed. X's P0270, which the record left unchecked, is now checked and supports it (S-03) |
| RR-16 | V09 label [C Asuka] | V09/S04/P1375 | confirmed |
| RR-17 | Hit downgraded to [B] | V01/S05/P0376 | confirmed |
| RR-20 | "Asuka finds Kaori the more frightening (P0572)" | V13/S02/P0572 | **not supported**: Natsuki's interior (RF-01). P0550 and P0552 are confirmed |
| RR-21 | P0584 is Kumiko's | V12/S04/P0584 | confirmed |
| RR-22 | P0544 hedge | V13/S02/P0544 | confirmed |
| RR-23 | 胸を張れる is first person | V10/S03/P0052 | confirmed |
| RR-24 | Kumiko's distinct [C] | V01/S05/P0694–0695 | **confirmed with bound**: distinct in content but prompted by Asuka's line (RF-07) |
| RR-25 | Adverse cluster includes "P0572" as Asuka's | V13/S02/P0572 | **partly not supported** (RF-01). The other items are confirmed |
| RR-26 | V03 operation and delegation | V03/S03/P0704–0706, P0718–0723; V03/S04/P0121–0132; V10/S03/P0110 | confirmed |
| RR-39 | Non-following counterexample | V10/S07/P0080–0087, P0103 | confirmed; bounded by P0029 (S-09) |
| RR-43 | V12 reading anchors (source side only) | V12/S04/P0537, P0577–0590, P0650–0664 | confirmed on the source side; the reading row was not opened |
| RR-46 | P0659 is narration | V03/S04/P0658–0659 | confirmed |
| RR-47 | V02/S03/P0149 speaker is Nozomi | V02/S03/P0147–0149 | confirmed with bound: the purple-swimsuit speaker using わたしら fits Nozomi; the name is not in the window |
| RR-54 | "S-PSY-NATSUKI: P0572 — Confirmed" | V13/S02/P0572 | the source supports a Natsuki reading, but the monograph's §8 uses it as Asuka's. This is an internal inconsistency (RF-01) |
| RR-56 | Rumour rebuttal | V10/S03/P0039 | confirmed |
| RR-57 | ごめん at the split warning | V01/S05/P0360–0362 | confirmed; Asuka replies it is not Kaori's fault (P0362) |
| RR-58 | V03 hem echo | V03/S03/P0036; V03/S04/P0720 | confirmed |
| RR-59 | V04/S02 timing; 本音混じり is Kumiko's | V04/S02/P0133, P0193–0194 | confirmed |
| RR-60 | 高坂さん → 麗奈ちゃん in one scene | V03/S04/P1352, P1383 | confirmed |
| RR-61 | Yuuko's letter; regret advice "V10/S13/P0002" | V10/S13/P0002, P0004 | **locator error**: the advice is at P0004 (RF-06) |
| RR-62 | V07 retired conduct | V07/S01/P0406–0407, P0445–0446 | confirmed |

**Summary.** 33 rows sampled:
- 26 confirmed;
- 3 confirmed with a bound (RR-05, RR-24, RR-47);
- 4 partly not supported or carrying a locator error (RR-08, RR-20 with RR-25/RR-54, RR-61).

## 6. Required revisions and optional improvements

### Required

- **RF-01 — P0572 is Natsuki's interior, not Asuka's statement.** `HIBIKE-V13 / S02 / P0572` / 香織のほうが夏紀は怖い.
  - Natsuki finds Kaori scarier than Asuka because Kaori's unconditional kindness unsettles her (無条件の優しさ…ソワソワ) [B Natsuki].
  - Minimal correction: relabel it [B Natsuki] with that reason, in M-K2 Errors, the §8 Adverse note, §19.1(ii) (remove it), KC-15 (drop it as an "edge" anchor and keep the firm prohibitives), §24's adverse list, the reconciliation's OCC-009, RR-20, RR-25 and §6 qualification evidence, and ledger change line ~240.
  - If an Asuka-owned anchor is wanted, cite her joking accusation at P0553 (いじめんとって) as [C Asuka, teasing], with Kaori's rebuttal at P0555.

- **RF-02 — Re-scope M-K3.** `HIBIKE-V10 / S07 / P0059` / 後輩にそんなこと言っちゃダメ; `HIBIKE-V09 / S04 / P1391`.
  - At P0059 Kaori corrects Asuka's disparagement of an **absent** junior (Natsuki), with only third-years present.
  - Minimal correction:
    - Trigger: "Asuka disparages, needles or misleads a junior, present or absent".
    - Delete the inhibitor sentence "With no junior present… rather than protecting anyone".
    - Rewrite the §3 bullet: "in front of juniors" holds for Y2 and V12 only.
    - Move V09/P1391 out of M-K3 support. It is a playful correction of Asuka usurping the club cheer (なだめる); place it under deflection or theatre-calling.
    - Rewrite the arbitration row as "correct when a junior is the target".
    - Change the perturbation axis "junior present vs absent" to "junior targeted vs not".
  - M-K3 then rests on three clean occurrences (V13, V10/S07, V12), still Y2 → COLLEGE_2.

- **RF-03 — GRAD_TRIP chronology is not [G].** `HIBIKE-V10 / S07 / P0021` / 晴香たちは北宇治高等学校を卒業した; `HIBIKE-V10 / S03 / P0003` / 卒業旅行でまた会えるとはいえ.
  - Minimal correction to the §2 table: "graduation ski trip in March, **after** the ceremony and after the letter was written. Order relative to the joint concert (POSTGRAD_MARCH) [G]."

- **RF-04 — P0099 is represented thought, never voiced.** `HIBIKE-V10 / S03 / P0099–P0100` / 即座に否定しなかった; うまく言葉が出なかった.
  - Replace "then gives a deeper reason, Asuka's existence itself" (§4.1, §18 Y1, §22 row "reason given", ledger line 91) with: "in thought (Kaori-focal) she holds that Asuka's existence itself is special, but does not say it; Asuka sees disappointment". This is also the regret the letter names (P0005).
  - This matters for voice: generic method §19 forbids voicing private thoughts.

- **RF-05 — 飼い殺し is Asuka's word.** `HIBIKE-V10 / S03 / P0047–P0049` / あすかが笑いながら引き取った.
  - Kaori breaks off with a hedge; Asuka completes the sentence with 飼い殺し; Kaori frowns.
  - Minimal correction in §6, §17 (Y1) and ledger line ~474: attribute 飼い殺し to Asuka, and say Kaori's own clause is unfinished and hedged. Add 飼い殺し to the voice negatives for Kaori.

- **RF-06 — The regret-advice locator.** `HIBIKE-V10 / S13 / P0004` / 伝えておかないと後悔しちゃうよ.
  - In §5.6, M-K8 and RR-61, cite P0004 for the advice and keep P0002 for the letter precedent only.
  - Optionally note that `HIBIKE-V13 / S04 / P0527` re-presents the same letter and is not independent support.

- **RF-07 — U-01 triangulation and confidence.** `HIBIKE-V01 / S05 / P0694–P0695`; `HIBIKE-V12 / S04 / P0563–P0566`; `HIBIKE-V02 / S04 / P0617`.
  - Kumiko's 負けたかった is reached by recalling Asuka's 納得 line, so it is not an independent leg.
  - V12 恐かった is tied to the escalating advocacy (エスカレート…コントロールできなく), not to the purpose of the re-audition.
  - V02 P0617 shows acceptance of the outcome.
  - Minimal correction:
    - In ownership rule 2 and §21 U-01, mark Kumiko's reading as derived from Asuka's.
    - List P0563–0566 as context on her fear of the factional escalation.
    - Lower confidence to **moderate**.
    - Keep §5.3's [D] conclusion as a candidate.

- **RF-08 — Locator and cue fixes.**
  - §15 puffed cheeks: `V10/S03/P0008`, not P0011.
  - §15 arm tug and release: `V01/S03/P0520–P0523`, not P0525.
  - §12 emotional table "corrective こら": `V12/S04/P0623`.
  - §12 table and M-K10: いたずら成功 is the narrator's simile for a wink (`V12/S04/P0533`, とばかりに), not speech.
  - §8: "こら, which Asuka obeys" → Asuka denies and protests (P0624, P0626), then complies with the cookie redirection (P0627–0628).
  - Ownership rule 3: 天使のように is at `V13/S02/P0568`.
  - M-K10: the cookie-wrapping offer is to Kumiko (P0661).

- **RF-09 — Label and scope hygiene.**
  - §4 and M-K2: Hazuki (`V01/S02/P0329`) is encouragement of a beginner, not retention. OCC-032 (Asuka) is peer retention. Keep both as related, not as junior-retention support.
  - M-K7: "feels responsible" (ごめん, P0361) is [E]; note Asuka's reply at P0362.
  - §19.2: P0585 is [B Natsuki] on Asuka's indifference to the whole confrontation.
  - M-K4: "intolerable" → "would hate it" (イヤやな, P0109, about the contest).

### Optional improvements

- **OI-01** Add the recurring hand-to-mouth laugh and head tilt to §15 (loci in §4 above).
- **OI-02** Add uncited evidence:
  - `V02/S03/P0270` (concern for Reina; closes a stated limit);
  - `V07/S01/P0972–0975` (retired helper);
  - `V10/S07/P0029` (deliberately beside Asuka; bounds KC-05);
  - `V10/S07/P0067–0068` (initiates concern about Yuuko's appointment);
  - `V09/S04/P1370` (matching dresses);
  - `V12/S03/P0884` and `V04/S09/P0042` (close stated limits as other-owned memory and perception).
- **OI-03** Cite `V01/S05/P0240` (いや、でも、オーディションで…): her first calming move appeals to the audition's legitimacy, which links M-K7 to M-K1.
- **OI-04** At `V03/S04/P1352–P1353`, Kumiko infers that the thanks rests on mistaking Reina's shout for encouragement. This is a perception limit for §6.
- **OI-05** §14 bus row: "on the bus to the contest (after the re-audition), joining after Asuka starts". Pineapple: "relays the shop staff's recommendation".
- **OI-06** §15/§16: "relief" at `V02/S05/P0035` is [E]. The text gives covered eyes and crouching while others cry.
- **OI-07** §9.1: "late at night" for `V04/S02/P0161` was not verifiable within the A4 window. Check it or drop the time qualifier.
- **OI-08** §12: note the Y1 Kansai copula at `V10/S03/P0047`. Also note the extra Y3 ふふ at `V02/S03/P0034` and `V04/S02/P0190`.

## 7. Verdict (fidelity property only)

**PASS_WITH_REQUIRED_REVISIONS.**

**Reasons.**
1. **Boundary and selection hold.** Every locator I checked lies within V01–V14 and resolves to the cited paragraph. The state architecture (Y1 split from the letter, V07 re-dating, V13 states) is sound. Retellings are not double-counted. No later state is backported. Cues stay short. No claim requires a reread.
2. **Most of the draft is faithful.** The ten mechanisms' behaviour anchors are overwhelmingly correct. The v0.1 corrections it makes (failed restraint, Y2 silence, practice labels, jealousy, nursing self-report, P0584) all survive source checking. My 15-occurrence own sample found no contradiction.
3. **Defects that must be fixed before acceptance:**
   - a speaker/focalizer misattribution that recurs in six places and props up KC-15 (RF-01);
   - a mechanism whose stated trigger and inhibitor are contradicted by one of its own cited occurrences (RF-02);
   - an unwarranted [G] on chronology the text states outright (RF-03);
   - an unspoken thought presented as a given reason (RF-04);
   - a harsh word given to the wrong speaker (RF-05);
   - one wrong locator for a mechanism's support (RF-06);
   - an over-confident "triangulation" that counts a derived reading as independent (RF-07).

   Each has a minimal, local correction, and none overturns the identity thesis or the generative rule. Several errors are propagated into `INT-KAORI_LEDGER_CHANGES.md` (lines ~91, ~240, ~474) and the reconciliation record, which need the same corrections.
