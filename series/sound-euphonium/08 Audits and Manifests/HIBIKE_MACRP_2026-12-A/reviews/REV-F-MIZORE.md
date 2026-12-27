---
title: "REV-F-MIZORE — fidelity review of the Yoroizuka Mizore monograph, draft 0.1"
artifact_id: REV-F-MIZORE
artifact_type: macrp_fidelity_review
run_id: HIBIKE-MACRP-2026-12-A
participant_role: "Reviewer A — fidelity (MACRP protocol §10.1; initiation §5.5.1 acceptance item 2; generic method §17)"
subjects: [Yoroizuka Mizore]
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
reviewed_artifact:
  path: drafts/MIZORE/HIBIKE_MIZORE_CHARACTER_MONOGRAPH.md
  sha256: 01b042527597a357ccbefc6c11ace3dfbc6f94f20585b077f63eaf1671d070a6
companion_inputs:
  - path: drafts/MIZORE/INT-MIZORE_RECONCILIATION.md
    sha256: f54aff2fa6890bd97f694ed4558a75adf1cb348b9f6348f2ef00a9f9e6068996
  - path: drafts/MIZORE/INT-MIZORE_LEDGER_CHANGES.md
    sha256: 19c532968ffc97d0a06c181c9453553be07dafef7d39c13f86bcadfee07430c5
---

# REV-F-MIZORE — fidelity review

Locators use `VXX/SNN/P####` (all in `HIBIKE-`). Cues stay at or under about 20 Japanese characters. "Draft" means the reviewed monograph; "register" means the reconciliation record. OCC numbers are the draft's.

## 1. Receipt

**Role.** REV-F-MIZORE, Reviewer A (fidelity) for the Mizore monograph draft 0.1. I did not write the draft or any wave-1 finding.

**Context separation.** I worked in an independent subagent context. I received no principal diagnosis beyond the packet files and the launch instruction. I did not open `coordinator/`, `probes_custody/`, `findings/` (except to write this file), any other draft folder, the web or git.

**Integrity checks (all matched before any other reading).**
- `packets/COMMON_PACKET_W2.md` 40eb959347d989f75bea92e925353412934a20da9e76696c30d90a60dbe570c1
- `packets/COMMON_PACKET.md` 52dc497c1b80969519d8c8f930ad84951478837869a4a3bc80642d4b8966d31b
- `packets/AMENDMENT_A3.md` f9b76c8a2267a8d80079a9f47c710012da460bcb9b84d7e63f88f1f26a12f642
- `packets/AMENDMENT_A4.md` f4c38a14cb5e236693e550ec2b47ee1f2ae88b06f63c32d82a781808f9514fb8
- `packets/REV-F-MIZORE.md` a1f2144f2ff55de939b53a95a5e57e57aa373a899c5fdb443dc73c5ba4a973f2
- Reviewed draft: 01b042527597a357ccbefc6c11ace3dfbc6f94f20585b077f63eaf1671d070a6 (matches the brief).

**Inputs actually inspected.**
- Packets: W2 (full), COMMON_PACKET (full; §2–§3 applied), `AMENDMENT_A1.md` (da9f892a…bf08; read because W2 refers to it), A3, A4, my brief. I read no other participant's brief.
- The draft (full), the register (full), the ledger change set (one targeted grep only; the hit at its line 57, LC-01, repeats the "self-blame for collective results" claim).
- Governance: protocol §10.1; generic method §17 and §19.
- Baseline artifacts under `series/sound-euphonium/`: **not opened.**
- Source text: verification windows only. Paragraph counts are deduplicated from my private read log. The window printer caps each paragraph at 400 characters by default (sometimes lower), so a few long paragraphs were seen only in part.

| Vol | Ranges read | ¶ | Share |
|---|---|---|---|
| V02 | S01 P0001-0020, P0024-0030, P0034-0038, P0044-0049; S02 P0192-0201, P0341-0346, P0654-0659, P0796-0819, P0972-0979; S03 P0160-0169, P0357-0366, P0386-0400, P0462-0470, P0489-0505, P0543-0550, P0745-0755; S04 P0270-0275, P0280-0299, P0302-0310, P0318-0322, P0326-0339, P0355-0381, P0384-0392, P0589-0596, P0720-0726; S05 P0036-0042 | 284 / 2645 | 10.7% |
| V03 | S02 P0342-0347; S03 P0731-0737, P0755-0771; S04 P1145-1166 | 52 / 3073 | 1.7% |
| V04 | S10 P0001-0020, P0022-0026, P0040-0054, P0060-0068 | 49 / 2186 | 2.2% |
| V07 | S01 P0001-0002, P0089-0094, P0251-0257, P0276-0292, P0330-0341, P0401-0409, P0547-0551, P0809-0819; S02 P0170-0191 | 91 / 1658 | 5.5% |
| V08 | S01 P0012-0033; S02 P0314-0320; S03 P0386-0392; S04 P0162-0167, P0532-0543, P0548-0556, P0559-0566; S05 P0014-0024, P0037-0050 | 96 / 3308 | 2.9% |
| V09 | S01 P0002-0006; S02 P0088-0094; S03 P0082-0090, P0106-0112, P0114-0126, P0177-0183, P0196-0201, P0213-0218, P0231-0241, P0602-0612, P0645-0654; S04 P0201-0204, P0264-0300, P0308-0313, P0429-0436, P0579-0582, P0588-0640, P0668-0686, P0703-0718, P0736-0757, P0806-0814, P0842-0867, P1240-1309, P1480-1484; S05 P0003-0006, P0186-0201 | 391 / 3213 | 12.2% |
| V10 | S01 P0036-0040, P0064-0090, P0101-0106; S12 P0228-0256, P0670-0680, P0712-0740; S13 P0013-0045, P0050-0060, P0070-0076 | 158 / 2366 | 6.7% |
| V11 | S03 P0153-0157, P0413-0417, P0985-0989; S04 P0121-0125, P0142-0146 | 25 / 3495 | 0.7% |
| V12 | S02 P0326-0339, P0701-0712, P0730-0744; S03 P0023-0034; S04 P0715-0729 | 68 / 3315 | 2.1% |
| V13 | S02 P0050-0058, P0189-0209, P0440-0465, P0626-0636, P0884-0892; S03 P0003-0015, P0072-0080, P0277-0289, P0298-0306, P0332-0339, P0545-0582, P0606-0620; S04 P0127-0141, P0487-0492, P0719-0730 | 214 / 2760 | 7.8% |
| V14 | S07 P0016-0045, P0060-0074, P0088-0110 | 68 / 2166 | 3.1% |

- Name-hit searches for みぞれ printed locators only, not text. V01, V05 and V06 have no hits and were not read.
- After drafting this review I re-printed 100 paragraphs (36 windows) that were already inside the ranges above, to check the wording of quotations and details I cite. No paragraph outside these ranges was opened, and the counts above are unchanged.

**Bound deviations (stated truthfully).**
- V09 (12.2%) and V02 (10.7%) exceed the W2 "about 10%" bound, counting every printed paragraph as read even where it was capped. I noticed this only at tally time and opened no new paragraphs afterwards.
- Most windows are the located paragraph with at most about five paragraphs of context. Where the draft cites many locators densely, adjacent windows join into long runs that cover most of a scene. Examples: V09/S04 P0588-0640 and P1240-1309; V13/S03 P0545-0582; V10/S13 P0013-0045 with P0050-0060; V02/S04 P0355-0381 with P0384-0392. This is in tension with A4's "no whole scenes". I did not read whole sections.

**Order of work.** Draft and register first, then source. This order is inherent to a fidelity check; I did not read the baseline's interpretations at all.

**Findings/drafts seen.** Only the three files in `drafts/MIZORE/`. No `findings/` record. No other draft.

**Probe material seen.** None.

**Scratch disclosure (A3).** (a) I never listed the runtime's shared scratchpad directory or any subfolder. (b) I never opened, read or ran any file there; I never touched `draw.py` or any `pd3` folder. My only helper files are in `_scratch/REV-F-MIZORE/`: `win.py` (window printer and logger), `readlog.txt` (its log), and `tally.py`, `chk.py` and `occ.py`. The last three only compute range tallies and locator coverage from the log and the draft; they read no source text.

**Auto-loaded instructions observed (not used as evidence).** The workspace `AGENTS.md`; a user auto-memory index; a git-status snapshot of an unrelated branch; a runtime reminder about commit attribution (no commit made).

**Latent-knowledge statement.** I recognise the work as *Sound! Euphonium* and know that adaptations exist. No recalled or adaptation detail is used as evidence. Every factual claim here rests on the windows listed above; for example, the Y3 Kansai result is taken from V09/S04 P1480-1484 and V09/S05 P0005-0006.

**Observed model/effort settings.** The runtime exposes the model identifier [model identifier withheld: operator rule, no model identifiers in repository artifacts; as recorded by the participant; matches the owner-specified model: yes]; effort setting UNKNOWN.

## 2. Sampled scope

**Checked.**
- OCC coverage, computed from my read log against the §22 matrix:
  - 67 of the 104 rows have cited paragraphs that lie wholly inside my windows;
  - 24 rows lie partly inside them, the long cited spans of 017, 031, 052 and 062 only thinly;
  - 13 rows were not opened.
  - Every row marked W2 = Y was opened at least in part except 074, a re-presentation of 016.
  - Opening a row's paragraphs is not the same as auditing every claim built on it. §3 gives the claims actually audited.
- Every state row (§2), every arbitration row (§7.1), all 14 mechanisms, all 9 voice-table rows, the §12 register rules, the §20 constraints and the portrait's load-bearing claims were audited against those windows.
- Own sample: 14 windows outside the draft's citations (§4).
- Register: 22 rows (§5).
- A script check of all 193 quoted strings in the draft: none exceeds 20 characters.

**Not checked.**
- The baseline artifacts and the ledger change set (beyond one grep). I cannot say whether the ledger rows faithfully carry the draft's claims.
- Rows not opened at all: 024 (V04/S11), 074, 076, 077, 078, 079, 080 (V13/S03), 086 (V13/S06), 096 (V07/S01), 097, 098 (V13/S02), 100 (V13/S03), 104 (V13/S04). Claims resting only on these rows are unverified here; most are † ordinary-life rows.
- Partly opened rows: the unread parts are unverified. These include most of 017 (V02/S04 P0589-0631), 031 (V07/S01 P0482-0554), 052 (V09/S04 P0801-0829) and 062 (V10/S12 P0668-0711).
- S-VOX distributional statistics (median turn length, ellipsis share, 101- and 45-utterance counts). They need an utterance census; targeted windows cannot verify them.
- Whether any further Mizore-focal section exists beyond the four the draft names (I confirmed the four, and that V09/S01 and V10/S01 are Nozomi-focal and V10/S13 Yuuko-focal).

This review does not imply exhaustive verification.

## 3. Rule-by-rule table

Status key (generic method §17): PASS; PWB = PASS_WITH_BOUND; NTSR = NEEDS_TARGETED_SOURCE_REVIEW; IE = INSUFFICIENT_EVIDENCE. "Contradicted" means the source I read contradicts the claim; it is filed as IE and carries a required revision (§6).

### 3.1 Boundary, selection and counting

| Item | Status | Note |
|---|---|---|
| All opened locators lie in V02–V14 | PASS | No locator outside the boundary |
| Locators resolve to cited content | PWB | Mismatches: OCC-002 (JHS2, not JHS3), 022 (speech, not thought), 045 (content conflated), 063 (knowledge locator), 091 (state), 102 (knowledge), 103 (speaker). See RF-01, -04, -05, -07, -10, -14 |
| Focal map (four Mizore-focal sections) | PWB | Confirmed V02/S01, V04/S10, V08/S01, V08/S05; other sections not exhaustively checked |
| V11–V12 / V13 / V14 kept distinct; no backporting | PASS | No later state found in an earlier state's evidence |
| Re-presentations not counted | PWB | 059 (P0071-0073) and 087 handled; 074 handled according to the draft's own note (its locator not opened). Unlisted: V02/S04 P0293 is her own retelling of the quit-day occurrence (021); V12/S04 P0728 is Kumiko's memory of 056. Neither is double-counted |
| Cue length ≤ ~20 chars | PASS | 0 of 193 quotes exceed 20 |
| Claims needing a reread | PWB | Only the S-VOX distributional statistics (§12 shape) and "no Kansai marker in 101 utterances" depend on a census. The draft labels them as specialist-sample figures; keep them so |
| V11 coverage | PWB | The draft cites no V11 evidence and the register's Receipt says the integrator did not read V11. V11 has five name hits; all are [C] and consistent (§4 S6–S7) |

### 3.2 State table (§2)

| State | Status | Locators checked; note |
|---|---|---|
| JHS3 | PASS | V02/S01 P0036 (Kyoto silver), P0027-0028, P0046-0049 |
| Y1_APRIL | PWB | V13/S02 P0440-0457. 「違う」 to 幼馴染み (P0447) also admits a literal-factual reading (they met in middle school: V02/S04 P0285; V09/S04 P1302) |
| Y1_QUIT_DAY | PASS | V04/S10 P0001-0018, P0043, P0062-0068; V13/S02 P0630-0631 |
| Y2_PRECRISIS | IE (contradicted) | "Does not know that Asuka is blocking Nozomi's return" is contradicted by V02/S03 P0494-0502: Mizore apologises to Asuka and fears Asuka will be made the villain (このままじゃ、あすか先輩が悪者に, P0496). It is Nozomi who does not know (P0550). RF-01 |
| Y2_REPAIR | PASS | V02/S04 P0362-0381, P0384-0392; the knowledge asymmetry (008 unknown to her) is a sound [D] |
| Y2_AUTUMN | PWB | V03/S04 P1157 confirmed; the same exchange has her share Kumiko's anticipation of the stage (P1155). The 019 caution is overstated (RF-08, RF-12) |
| Y2_WINTER_CHAIR | PASS | V07/S01 P0001-0002, P0089-0094, P0251-0257, P0276-0292, P0330-0341, P0401-0409, P0547-0551; V07/S02 P0170-0191 |
| Y3_SPRING | PASS | V08/S01 P0012-0033; V08/S05 P0014-0024, P0037-0050; V08/S04 P0535-0543, P0548-0556 |
| Y3_SUMMER_PRE | PASS | V09/S03 P0086; V09/S04 P0618-0619 (she remembers Nozomi saying she visits other schools), V09/S04 P1253 |
| Y3_BREAKTHROUGH | PASS | V09/S04 P0668-0686, P0703-0718, P0736-0757, P0842-0866, P1240-1309 |
| Y3_POST_KANSAI | PASS | Gold without advancement: V09/S04 P1482-1484, V09/S05 P0005-0006; decision V09/S05 P0189-0201 |
| Y3_RETIRED_EXAM | PWB | "Knows the invitation came from Nozomi's suggestion" rests on V10/S12 P0721 (Kumiko names 希美先輩たち) and P0732, not P0735 (RF-14a) |
| Y3_POST_ACCEPTANCE | PASS | V13/S03 P0003-0015, P0072-0080, P0545-0582, P0606-0620; V13/S04 P0127-0141 |
| GRADUATION | PASS | V10/S01 P0064-0090, P0101-0106; V10/S13 P0013-0045, P0050-0060 |
| UNI1_V12 | PWB | V12/S02 P0701-0712, P0730-0744; V12/S03 P0026-0032. Taki declines to predict her future (それはわかりませんが, V12/S03 P0030); "Taki and Niiyama hold high expectations" (§18.2) should say Niiyama's expectation is reported by Taki |
| UNI1_V14 | PWB | V14/S07 P0024-0045, P0060-0074, P0088-0110. S07 covers the trip itself (from V14/S07 P0060, in the car), not only its planning |

### 3.3 Arbitration rows (§7.1)

| Row | Status | Note |
|---|---|---|
| Nozomi co-presence vs own preference | PASS | 037, 041, 042, 048, 057, 063 confirmed |
| Clarity vs avoiding confirmation | PWB | "a safe single listener" is false for 016 (Yuuko, Kumiko and Natsuki present, V02/S04 P0359-0365). RF-03 |
| Performer welfare vs majority | PASS | V07/S01 P0334-0337 (dyadic, to co-chair) |
| Role status vs participation | PASS | V10/S12 P0233, P0724 |
| Relayed vs in-person thanks | PASS | V10/S12 P0730-0735 |
| Taking sides vs synthesis | PASS | V07/S01 P0253-0257, P0547-0551; V10/S01 P0106 |
| Grievance vs gratitude | PASS | V09/S04 P1275-1279, P1283-1285 |

### 3.4 Mechanisms

| Mechanism | Status | Checked; note |
|---|---|---|
| MECH-01 freeze/flight/withholding | PWB | 003, 021, 033, 037 confirmed. (1) Condition (a) "single safe listener" contradicted at 016 (RF-03). (2) Transfer limit "not general social anxiety" contradicted by Y1 focal text: she trembles at a senior's narrowed eyes (V04/S10 P0004) and found Yuuko 苦手, assertive people ちょっと怖かった (P0022); see also V02/S04 P0285 (RF-06). (3) 006: nausea and sweating precede the flute sound in the scene (V02/S02 P0799-0810); "flight" is Kumiko's simile (P0819). (4) Y3 appraisal support lies inside 045's cited range but is not used for this mechanism: 「希美はいついなくなるかわからない」 (V09/S04 P0279) |
| MECH-02 withheld thought, voiced under safety | PWB | 033 P0013-0017, 068, 059, 061 confirmed. "Disclosure wins with a single listener in an enclosed setting" is contradicted: the core-fear and Liz disclosure is made under Reina's challenge with Kumiko present (V09/S04 P0277-0281); the Niiyama consultation is held in front of Kumiko by Mizore's choice (P0673-0680) (RF-03, RF-04). The V10 abort (V10/S12 P0242-0254) concerns a window, so it supports the form, not the threat appraisal. 059 is partial: she volunteers 「優子に負けた」 at once (V10/S01 P0071) |
| MECH-03 escalation then retraction | PWB | V02/S03 P0398-0400; V02/S04 P0377; V09/S04 P1259-1279 confirmed. "Self-blame for collective results (002, 048)" is wrong in both loci (RF-05) |
| MECH-04 Nozomi-anchored norm; decoupling | PASS | 037, 041 P0126, 042 P0234-0241, 048 P0613, 057 P0197, 063 confirmed. Further support the draft does not use here: in 034 (V08/S02 P0318, cited only for §14 and §16) she credits the trivia format to Nozomi (希美も言ってた). The V10 disconfirmation test is weaker than stated: Nozomi never asked in person (OI-10) |
| MECH-05 competence as insurance → gift | PWB | V02/S04 P0297-0299; V03/S04 P1157; V09/S05 P0197 confirmed. "Adverse: none located" omits V02/S04 P0339 (うれしかった、本当は) and V03/S04 P1155 (RF-12) |
| MECH-06 expression gated by frame | PASS | V09/S04 P0680, P0705, P0742 confirmed; Hashimoto V02/S03 P0463; Niiyama V02/S03 P0753. Add her own diagnosis 「私は、リズにはなれない」 (V09/S04 P0281) |
| MECH-07 check-in questions (CANDIDATE) | PWB | V08/S05 P0041-0042; V09/S04 P1288, P1305; V10/S13 P0044; V09/S04 P0844-0846 confirmed. "Duty wins in rehearsal" misreads P0749-0756: it is a break, she is mobbed by praising members, and she does follow Nozomi soon after (P0842) (RF-11) |
| MECH-08 effect-based defence of worth | PWB | V07/S01 P0405; V10/S13 P0035; V13/S04 P0135 confirmed; her defence of Yuuko's judgment that forcing does not last is V09/S04 P0267 (Kumiko-focal narration: she becomes 饒舌 when defending Yuuko, P0268). The cue 「信用、できるはずがない」 (P0277) belongs to the Nozomi-trust disclosure, not to this mechanism (RF-04). The Kaori line is speech to Yuuko, not thought (RF-10) |
| MECH-09 bounded initiative | PASS | V07/S01 P0287; V09/S03 P0198; V09/S04 P0715, P1292-1294; V14/S07 P0034-0041. Bound: the group's adoption of her suggestion (和歌山) is helped by Yuuko's indulgence (V14/S07 P0035) |
| MECH-10 literal uptake | PWB | V02/S03 P0464, P0468; V07/S01 P0283-0285; V09/S04 P0594, P0623; V10/S12 P0720 confirmed. 103 is misattributed: the instruction is Yuuko's (V13/S02 P0458-0461), protective, not Natsuki's irony (RF-07) |
| MECH-11 politeness by hierarchy | PWB | V04/S10 P0006; V07/S01 P0405, P0408; V09/S04 P0680, P0683, P0715 confirmed. A second plain question to Niiyama, inside 036: 「なぜ、私？」, then a trailing です (V08/S05 P0015). It is surprise and self-effacement rather than curiosity, so "only the curiosity leak exists" is too strong |
| MECH-12 grips | PASS | V02/S04 P0338, P0356, P0360; V07/S01 P0001, P0404; V08/S01 P0016; V09/S04 P0672; V09/S05 P0191; V10/S01 P0079 confirmed. Uncited second bench-pat: V09/S04 P0201-0202 |
| MECH-13 hug refusal | PWB | V09/S04 P0288-0300, P0858-0866, P1294 confirmed. The proposal comes directly after Reina's challenge and Mizore's tearful disclosure (P0273-0287); that context belongs in the rival-reading set (OI-04) |
| MECH-14 gratitude in person | PWB | V07/S02 P0171, P0174; V09/S04 P1298-1302; V10/S12 P0730-0735; V10/S13 P0037-0045, P0050-0059; V12/S02 P0741 confirmed. Bound: in Y2 autumn she relays a non-thanks message to Asuka through Kumiko with no in-person follow-up seen (V03/S03 P0766) |

### 3.5 Voice-table rows (§13) and register rules (§12)

| Row / rule | Status | Note |
|---|---|---|
| Nozomi row | IE (contradicted in part) | Realizations confirmed (V08/S01 P0020, P0027, P0032; V09/S04 P1263, P1275, P1290; V10/S01 P0088-0090). "ね only here" is contradicted: 「香織先輩は、いい人だね」 to Yuuko (V04/S10 P0041), 「窓、開けるの上手いね」 to Kumiko (V10/S12 P0242) (RF-02) |
| Yuuko row | PWB | 023, 015, 064 confirmed. Omits her Y1 focal aversion (V04/S10 P0022) (RF-06) |
| Natsuki row | IE (contradicted in part) | "Literal uptake of irony (Y1)" rests on 103, which is Yuuko's instruction (RF-07). 083 confirmed |
| Kumiko row | PWB | Long disclosures, 042, 029, 063 confirmed; a second bare 「ねえ、」 to Kumiko (V03/S03 P0759). ね (V10/S12 P0242) and よ (P0735) occur toward Kumiko |
| Juniors row | PASS | V09/S03 P0118, P0201; V08/S02 P0318 |
| Seniors row | PWB | V04/S10 P0006; V07/S01 P0405-0408 confirmed. "香織先輩 in Y1 thought" is speech to a peer (RF-10). Add V02/S03 P0494-0501 (すみません at P0494 and P0501; concern for Asuka at P0496) |
| Teachers row | PWB | Confirmed; add the plain question at V08/S05 P0015 (inside 036) |
| Group/public row | PASS | V07/S01 P0092-0093 |
| Written chat row | PASS | V14/S07 P0026, P0034-0041 |
| Standard Japanese; hedged cousin cause | PASS | V02/S02 P0974-0977 |
| Shape statistics (median ~8; ~¼ ellipsis) | PWB | Specialist-sample figures, unverifiable by targeted windows; keep the sample label |
| Long turns "always to a single listener" | IE (contradicted) | V09/S04 P0267 and P0277-0281 (to Reina, Kumiko present); P0680 (Niiyama, Kumiko present) (RF-03) |
| "No よ found" | IE (contradicted) | 「自分でも言うよ？」 (V10/S12 P0735), which the draft itself quotes in MECH-14 (RF-02) |
| "ね only toward Nozomi" | IE (contradicted) | See Nozomi row (RF-02) |
| Evasion 「さあ、知らない」; 「べつに」 | PASS | V02/S02 P0345; V09/S04 P0609; V02/S03 P0359 |
| Request grammar | PASS | V02/S04 P0391; V09/S03 P0198; V09/S04 P0715; V07/S01 P0287 |

### 3.6 Negative constraints (§20) and load-bearing claims

| Item | Status | Note |
|---|---|---|
| §20.1 Kansai | PWB | No unambiguous Kansai form in any Mizore line I read. 「どっちも、やろ」 (V07/S01 P0255) is read as volitional, which fits her next line, a proposal to include both (P0257). Out of context the string could also be the Kansai copula, so "is volitional" should be stated as the preferred reading, not as a certainty |
| §20.2 幼馴染み | PWB | V04/S10 P0043 states what she believes she is **to Nozomi**, not what "others" assign (RF-10); V13/S02 P0447 admits a literal reading |
| §20.3 Long speech "dyadic and enclosed" | IE (contradicted) | RF-03. "No long group-directed speech" stands |
| §20.4–§20.5, §20.7–§20.10 | PASS | V09/S04 P1306 (deflection); no irony seen |
| §20.6 No reversal after V10 | PWB | The condition "because Nozomi asks" was never directly met (OI-10) |
| Portrait: "blames the silver on too little effort" (002) | IE (misdescribed) | P0026 recalls the JHS2 Kansai silver and attributes it to collective complacency (自分たちの努力); the JHS3 silver followed all-out practice (P0028, P0036) (RF-05) |
| Portrait, §18.2 and §19: "defends Yuuko to the graduated seniors" | IE (misdescribed) | They are retired, not graduated: Ogasawara calls herself もう元部長 (V07/S01 P0403), and Asuka has already retired (P0341). Graduation is the next day (V07/S02 P0179, P0189) (RF-09) |
| 019 "falsified for modeling by 054" | PWB | Overstated (RF-08) |
| 016 "Kumiko reads her denial as a lie" | PWB | P0380 is Kumiko's thought that Nozomi will never know Mizore's feelings: perceived concealment (RF-13) |
| 045 locator content | IE (misresolved) | P0267-0281 holds two occurrences (RF-04) |
| 071 "chose readily" used in §5 | PWB | Natsuki's account (V13/S03 P0013) omits the Nozomi-conditioned choice (V08/S05 P0049-0050) (RF-14d) |
| 075/054 "Yuuko did not hear" | PWB | Yuuko is first seen inside the hall at P1280, after P1266-1279; that she did not hear is [D] |
| 084 handkerchief | PWB | Natsuki observes it in the scene (V13/S04 P0491); [A] under her focalization fits the draft's own scheme better than [C] |
| 085 Natsuki's aversion | PWB | 苦手やった is past tense (V13/S04 P0719); たまに苦しくなる is present (V13/S04 P0722) |
| 091 state | IE (mislabelled) | V13/S02 P0189-0209 is the Y3 present frame (waiting for her result, P0189-0194), not Y1 retro; §17 "retrospection" also wrong (RF-14b) |
| Re-presentation rule, cue rule, publication/story-time rule | PASS | — |

## 4. Own-sample results

Fourteen windows located by name search and read under A4. None overlaps a cited OCC range, except that S2 also uses P0004, which lies inside 021, as context. Spread: V03, V04, V07, V09, V10, V11, V12, V13; ordinary life and decisive scenes.

| # | Locator | Focalizer | Occurrence (paraphrase) | Prediction tested | Result |
|---|---|---|---|---|---|
| S1 | V03/S03 P0755-0769 | Kumiko | Y2 autumn: last two in the music room; careful swabbing; bare 「ねえ、」; asks Kumiko to tell Asuka 待ってます | §13 Kumiko row; MECH-05; MECH-14 | Consistent (§13, MECH-05). **Bounded** for MECH-14: a relayed message to a senior with no in-person insistence seen |
| S2 | V04/S10 P0022 (with P0004) | Mizore | Trembles at a senior's narrowed eyes; has found Yuuko 苦手 since middle school and is afraid of assertive people | MECH-01 transfer limit; §9.2 Yuuko trajectory | **Contradicting** "not general social anxiety" and the Yuuko row's starting point |
| S3 | V07/S01 P0811-0817 | Kumiko | First to raise her hand for the stage performance; in a turtle costume, she poses and jumps on a classmate's instruction, expressionless; Kumiko finds her 意外にノリノリ | MECH-09; §13 kuudere near-miss | Consistent |
| S4 | V09/S02 P0088-0093; V09/S03 P0177-0182 | Kumiko | Reina and Kumiko judge her solo model-correct but held back | MECH-06 (pre-breakthrough restraint) | Consistent [C] |
| S5 | V09/S03 P0645-0654 | Kumiko | Pool: she plays in the water with Yuuko and Ririka; Nozomi tells Kumiko Mizore is distant with her alone and wonders if Mizore dislikes her | MECH-01/02 Nozomi-specific withholding; MECH-13 transfer limit; §11 underrated effect | Consistent |
| S6 | V11/S03 P0155 | Kumiko | Retrospect: she opened the room each morning, lived near the school, did endless basic practice | §17 keyholder; MECH-05; §14 circumstances | Consistent; **new detail** (lives near school) [C] |
| S7 | V11/S03 P0415, P0987; V11/S04 P0123, P0144 | Kumiko | Ririka says Mizore entrusted the part to her; others cite her music-college path to Kumiko; the college is Taki's alma mater | §16 path; §19 juniors | Consistent [C] |
| S8 | V09/S04 P0201-0202 | Kumiko | Bench-pat with 「どうぞ」 to Kumiko and Reina | §15 bench-pat | Consistent (second instance) |
| S9 | V09/S04 P0429-0436 | Kumiko | Nozomi reports she went to bed early, tired; teachers are strict with her | 048 P0592 load | Consistent [C] |
| S10 | V10/S13 P0070-0076 | Yuuko | Last morning walk of the four; Yuuko gently pushes her back; she turns: 「何？」 | §2 GRADUATION | Consistent |
| S11 | V12/S02 P0326-0339 | Kumiko | Natsuki organises attendance at her concert, sure she will be glad | §19 Natsuki; UNI1 continuity | Consistent [C] |
| S12 | V12/S04 P0728 | Kumiko | Kumiko recalls Mizore and Nozomi's hug | — | Re-presentation of 056; not counted |
| S13 | V13/S02 P0050-0058 | Natsuki | Y3 January: staying for a lesson; she touches her fringe repeatedly while talking to Nozomi and "sparkles" (Natsuki) | §9.1 attachment after V09; §15 | **Bounded**: consistent with continued intensity; adds a gesture absent from §15/MECH-12 |
| S14 | V13/S03 P0332-0339 | Natsuki | Natsuki's phase model of the pair and praise of her playing | §18 phases; §16 | Consistent [C] |

Net: 11 consistent, 2 bounded, 1 contradicting (S2). Most uncited material is other-focalized [C] perception, so it tests the draft's perception layer more than its mechanisms.

## 5. Reconciliation spot-check

| Row | Disposition in register | Source check | Result |
|---|---|---|---|
| R-02 | NEW_EVIDENCE: failure attributed to her own insufficient effort (002, 048) | V02/S01 P0026 is a JHS2, collective attribution; V09/S04 P0592 is individual, about coaching | Partly supported; revise (RF-05) |
| R-03 | Freeze on abandonment cue | V04/S10 P0018 | Supported |
| R-07 | Pity question in three iterations | V04/S10 P0067; V02/S04 P0328; V10/S13 P0030-0031 | Supported with bound: the third is equally a literal uptake of Yuuko's remark; continuity is [E] |
| R-08 | Face-saving denial | V02/S04 P0377, P0380 | Supported; "lie" overreads P0380 (RF-13) |
| R-09 | Nozomi-mediated motive; P1157 | V03/S04 P1157 | Supported; P1155 omitted (RF-12) |
| R-10 | Recap overclaims recovery | V03/S02 P0345; V09/S04 P1263; P0280 | Supported in part; "contradicted" overstated (RF-08) |
| R-11 | Stamina objection said privately to co-chair | V07/S01 P0334-0337 | Supported |
| R-12 | Hug refusal: both readings | V09/S04 P0295-0298, P0861-0866 | Supported; context omitted (OI-04) |
| R-16 | No reason at P0724; exam framing is Yuuko's and Kumiko's | V10/S12 P0674, P0721, P0724, P0233 | Supported (E-1 correct) |
| R-19 | Solo known only by Nozomi's report | V12/S02 P0704-0708 | Supported |
| R-24 | Omission cause [G] | V02/S03 P0168; V02/S04 P0366-0369; V13/S02 P0630-0634; V09/S04 P0808-0814 | Supported |
| R-26 | 幼馴染み rule narrowed | V04/S10 P0043, P0062; V13/S02 P0447 | Supported with correction: V04/S10 P0043 is her belief about Nozomi's valuation (RF-10) |
| R-31 | 引き分け is Mizore's | V10/S01 P0106 | Supported |
| R-34 | ね only to Nozomi; no よ | V04/S10 P0041; V10/S12 P0242, P0735 | **Contradicted** (RF-02) |
| R-35 | Politeness by hierarchy | V04/S10 P0006; V07/S01 P0405; V09/S04 P0680, P0683 | Supported; a second plain question at V08/S05 P0015 |
| R-36 | Literal uptake incl. 103 | V13/S02 P0458-0463 | Partly: 103 misattributed (RF-07) |
| R-41 | Grips | V02/S04 P0338, P0356, P0360; V07/S01 P0001, P0404; V08/S01 P0016 | Supported |
| R-44 | No Kumiko vocative; bare ねえ | V09/S04 P0632; V03/S03 P0759 | Supported; a second instance exists |
| R-47 | Yuuko's knowledge boundary | V09/S04 P1266, P1280 | Supported as [D] |
| R-49 | Effect-based defence | V07/S01 P0405; V09/S04 P0267; V10/S13 P0035; V13/S04 P0135 | Supported; 045 locator conflated (RF-04) |
| R-50 | P0273 vs P0287 | V02/S04 P0273, P0287 | Supported |
| R-55 | Four focal sections | V02/S01, V04/S10, V08/S01, V08/S05 | Supported for the four |

Register occurrence rows also checked and found wrong: OCC-102 ("Mizore is unaware"; RF-01), OCC-103 (speaker; RF-07), OCC-091 (state; RF-14b), OCC-045 (content; RF-04).

## 6. Required revisions and optional improvements

### 6.1 Required revisions

**RF-01 — Y2_PRECRISIS knowledge (state table §2; register OCC-102).** V02/S03 P0494-0501, with P0544 and P0550. Replace "Does not know that Asuka is blocking Nozomi's return" with the following. She knows Asuka is taking the villain's part on her behalf; she apologises twice, fears that Asuka will be cast as the villain, and says that あの子 is not at fault (P0494, P0496, P0499, P0501). This is [A], overheard by Kumiko. That あの子 is Nozomi and the matter is her return is [D], supported by Asuka's account to Kumiko (P0544). The one unaware is Nozomi (P0550).

**RF-02 — Sentence-final rules (§12; §13 Nozomi row; R-34).** Delete "No よ found" and "ね only toward Nozomi". Record ね to Yuuko (V04/S10 P0041) and to Kumiko (V10/S12 P0242), and よ in 「自分でも言うよ？」 (V10/S12 P0735). Keep only "sparse; no evidenced tendency by addressee".

**RF-03 — Disclosure and long-turn conditions (MECH-01 condition a; MECH-02; §7.1; §12; §13 near-miss 4; §20.3).** Replace "single safe listener / dyadic and enclosed" with: disclosure and long turns occur with a trusted addressee, often with an ally or a chosen witness present, and also under direct challenge. Evidence: 016 with Yuuko holding her and Kumiko and Natsuki present (V02/S04 P0359-0365); V09/S04 P0267 and P0277-0281 (to Reina, Kumiko present); P0673-0680 (she chooses to consult Niiyama in front of Kumiko). Keep "no long group-directed speech".

**RF-04 — Split OCC-045 (§22; MECH-08; MECH-01/02/06).** (a) V09/S04 P0267-0268: defence of Yuuko's judgment, 「無理やりは長持ちしない」 (MECH-08). (b) V09/S04 P0270-0285: under Reina's challenge she says she cannot trust Nozomi because Nozomi may vanish at any time, and that she cannot be Liz and would keep the bird closed in [A]. Use (b) as MECH-01 Y3 appraisal support, MECH-06 self-diagnosis and a MECH-02 counter-condition. Move the cue 「信用、できるはずがない」 to (b). Kumiko-focal narration that the trauma is 「完全に解消されたわけではない」 (P0280) is [C].

**RF-05 — OCC-002 and "self-blame for collective outcomes" (portrait §3; §4 row 3; MECH-03 errors; §11; ledger LC-01).** OCC-002 recalls her JHS2 thought that that year's Kansai silver came from the group's complacency (V02/S01 P0026). The JHS3 silver followed all-out practice (P0028, P0036) and frames her question about what contests are (P0001). V09/S04 P0592 attributes the coaching demands to her own insufficiency. Rewrite as "effort attribution, collective in JHS2 recollection and individual in Y3"; remove "self-blame for collective results".

**RF-06 — Social fear beyond Nozomi (MECH-01 transfer limits; §9.2; §19 Yuuko row).** V04/S10 P0004 (inside 021), P0022 (uncited, Mizore-focal); V02/S04 P0285 (013 [B], which the draft already lists as a tension in another section). State that the abandonment content is Nozomi-specific but that Y1 focal text shows wider social fearfulness, including of Yuuko. Begin the Yuuko trajectory with that Y1 aversion.

**RF-07 — OCC-103 speaker (MECH-10; §13 Natsuki row; register).** V13/S02 P0458-0463: Yuuko tells Mizore she may ignore Natsuki; Mizore's 「わかった」 accepts it; Natsuki protests. Reassign to Yuuko; drop "ironic instruction" and the Natsuki-row "literal uptake of irony".

**RF-08 — The V03 recap (019) (§18.2; §21.4; R-10).** Replace "falsified" with: partly contradicted. The somatic avoidance does not recur after V02/S04 in the sampled scenes, but the hurt persists (V09/S04 P0279-0280; P1263).

**RF-09 — "Graduated seniors" (portrait §3; §18.2; §19 Seniors row).** V07/S01 P0403 (Ogasawara: もう元部長), P0341; V07/S02 P0179, P0189. Ogasawara and Kaori are retired third-years, and graduation is the next day. Write "retired seniors".

**RF-10 — Speech vs thought, and whose valuation (MECH-08; §13 and §19 Seniors rows; §20.2; D-3).** 「香織先輩は、いい人だね」 is spoken to Yuuko (V04/S10 P0041-0042). In P0043 the "幼馴染み。ただ、それだけ" category is what she believes she is to Nozomi; replace "others assign" and "perhaps Nozomi" with "Nozomi".

**RF-11 — MECH-07 and §10 "duty in rehearsal".** V09/S04 P0749-0756, P0842-0846. During a break, mobbed by praising members, she does not leave; she follows Nozomi with a handkerchief soon after. Recast as momentary social inhibition, not duty overriding pull.

**RF-12 — MECH-05 adverse evidence and the Y2_AUTUMN motive.** Add two pieces of qualifying evidence and change "Adverse: none located":
- V02/S04 P0339: asked by Yuuko about the prefectural result, she was in fact glad (うれしかった、本当は), and also sorry toward the members who quit.
- V03/S04 P1155: she shares Kumiko's anticipation of playing on the nationals stage (それは、私も).
Both stand beside P1157 (praise from Nozomi).

**RF-13 — OCC-016 wording (MECH-03; register).** V02/S04 P0380: Kumiko thinks Nozomi will never learn Mizore's feelings. Write "Kumiko perceives concealment", not "reads it as a lie".

**RF-14 — Minor locator and state corrections.** (a) Y3_RETIRED_EXAM knowledge: cite V10/S12 P0721, P0732, not P0735. (b) OCC-091 is the V13 present frame (V13/S02 P0189-0209), not Y1 retro; in §17 replace "Natsuki's retrospection" with a present-frame exchange between Yuuko and Natsuki. (c) OCC-085: past 苦手やった (V13/S04 P0719), present 苦しくなる (V13/S04 P0722). (d) §5: mark OCC-071's "chose readily" as Natsuki's [C] account omitting V08/S05 P0049-0050. (e) UNI1_V14 includes the trip itself (V14/S07 P0060-0074, P0088-0110). (f) §18.2 UNI1_V12: Taki defers on her future (V12/S03 P0030); Niiyama's expectation is reported.

### 6.2 Optional improvements

- **OI-01** Add V11 [C] evidence: lived near the school (V11/S03 P0155); entrusted the part to Ririka (P0987); the college is Taki's alma mater (V11/S04 P0123; V12/S02 P0330).
- **OI-02** Seniors: record her regard and concern for Asuka (V02/S03 P0496; V03/S03 P0762-0766; V07/S02 P0186).
- **OI-03** List V02/S04 P0293 (her retelling of the quit day) and V12/S04 P0728 among re-presentations.
- **OI-04** MECH-13: note the proposal follows Reina's challenge and Mizore's tearful disclosure (V09/S04 P0273-0287) as a third context.
- **OI-05** MECH-04: use 034's 希美も言ってた (V08/S02 P0318) as further support.
- **OI-06** §15/MECH-12: second bench-pat (V09/S04 P0201-0202); fringe-touching toward Nozomi (V13/S02 P0055, Natsuki-observed).
- **OI-07** OCC-084: relabel [A] under Natsuki's focalization.
- **OI-08** MECH-11: add the plain question at V08/S05 P0015.
- **OI-09** MECH-02: label the 023→015→064 continuity [E], keep the literal-uptake rival for V10/S13 P0031, and note that 059 is partial withholding.
- **OI-10** §19 Yuuko row and §20.6: the prediction that she would accept an invitation from Nozomi (V10/S12 P0677, which the draft attributes to Yuuko) was tested only indirectly. The invitation reached Mizore through Kumiko, who named 希美先輩たち (P0721). Say "against the prediction, with its condition only partly met".
- **OI-11** §11: perfect clears appear in the same V02 scene as 「べつに」 (V02/S03 P0397).

## 7. Verdict (fidelity property only)

**PASS_WITH_REQUIRED_REVISIONS.**

**Reasons.**
- Most locators I opened resolve to the cited speaker, focalizer, situation and chronology. I opened 91 OCC rows, 67 of them wholly and 24 partly, including the decisive V02/S04, V09/S04 and V10/S12–S13 occurrences.
- Epistemic labels are mostly kept apart correctly: focal thought, self-report, other-character perception and narratorial recap.
- State boundaries hold, V11–V12, V13 and V14 evidence stay distinct, re-presentations are not counted, and every cue is within 20 characters.
- The register's central corrections (E-1 speaker attribution at V10/S12; the omission cause as [G]; the 引き分け speaker) are borne out by the source.
- The defects are material but local, and each is fixable from targeted windows without a reread:
  - one state-knowledge claim contradicted by the source (RF-01);
  - two voice rules contradicted by occurrences the draft itself cites (RF-02);
  - mechanism conditions stated more narrowly than the source allows (RF-03, RF-06);
  - one conflated locator that hides a major Y3 disclosure (RF-04);
  - one misdescribed early occurrence propagated into a stable-trait claim and a ledger row (RF-05);
  - one speaker misattribution (RF-07);
  - several overstatements (RF-08 to RF-14).
- None of these overturns the draft's architecture or its principal mechanisms. A FAIL is not warranted. Acceptance should wait until RF-01 to RF-07 at least are made and re-checked.
