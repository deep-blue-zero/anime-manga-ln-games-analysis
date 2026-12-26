---
title: "REV-F-AZUSA — fidelity review of the Sasaki Azusa monograph draft 0.1"
artifact_id: REV-F-AZUSA
artifact_type: macrp_fidelity_review
run_id: HIBIKE-MACRP-2026-12-A
participant_role: "Reviewer A — fidelity (MACRP protocol §10.1; generic method §17)"
subject: "Sasaki Azusa (佐々木梓)"
created: 2026-12-06
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
reviewed_artifact:
  path: "<working plane>/drafts/AZUSA/HIBIKE_AZUSA_CHARACTER_MONOGRAPH.md"
  sha256: 7fc3eb44b735731d4958a2b589ac49a0c7cff433114cead2e2d647de2ec23110
companions_consulted:
  - path: "<working plane>/drafts/AZUSA/INT-AZUSA_RECONCILIATION.md"
    sha256: c2da1f09e5be208053a2bd41303ce6a1393781a127213ec9e8e84455865db12b
---

# REV-F-AZUSA — fidelity review of the Sasaki Azusa monograph draft 0.1

Conventions. Locators are `HIBIKE-VXX / SNN / P####`. "Foc." is the focalizer of the passage. Japanese cues are at most about 20 characters. Statuses are those of the generic method §17: `PASS`, `PASS_WITH_BOUND`, `NEEDS_TARGETED_SOURCE_REVIEW`, `INSUFFICIENT_EVIDENCE`. Where the source contradicts a claim, I use `INSUFFICIENT_EVIDENCE` and say "contradicted" in the note. Draft occurrence keys are shortened to their numbers (for example 052 = OCC-AZUSA-052).

## 1. Receipt

- **Role.** REV-F-AZUSA, Reviewer A (fidelity) for the Azusa monograph draft, run HIBIKE-MACRP-2026-12-A. I am not the draft's author. I did not edit the draft or either companion file.
- **Context separation.** I worked in my own context and exchanged nothing with any other participant. I did not open `coordinator/`, `probes_custody/`, the web, or git. I opened no file in `findings/` and no other draft. I ran one count of the entries in `findings/` (it printed a number, not names) to confirm my output path was free. I did not open any other participant's `_scratch/` folder.
- **Packets read in full, SHA-256 verified against my principal's list (all matched):**
  - `COMMON_PACKET_W2.md` 40eb9593…0c1
  - `COMMON_PACKET.md` 52dc497c…b31b
  - `AMENDMENT_A3.md` f9b76c8a…642
  - `AMENDMENT_A4.md` f4c38a14…14fb8
  - `REV-F-AZUSA.md` aade9a0a…abef
  - `AMENDMENT_A1.md` was also read because W2 says it applies. Its SHA-256 is da9f892a…bf08; no expected value was given to me.
- **Reviewed artifact.** The draft's SHA-256 matched the brief (7fc3eb44…3110). I read it in full.
- **Companions.** I read `INT-AZUSA_RECONCILIATION.md` in full (SHA-256 c2da1f09…b12b). I did not read `INT-AZUSA_LEDGER_CHANGES.md`; I only computed its SHA-256 (1af5a86a…0e).
- **Governance read** (read-only, `governance/`): the MACRP protocol §7.2–§7.4 and §10.1, plus its heading list; the generic method §17–§19 and its heading list. I did not open any baseline artifact under `series/sound-euphonium/`.
- **Source ranges read** (A4 windows; logged by my helper in `_scratch/REV-F-AZUSA/reads.log`):
  - V01 (30 paragraphs, 1.0%): S01/P0008–P0017; S03/P0693–P0701, P0711–P0721.
  - V02 (36, 1.4%): S02/P0758–P0762, P0770–P0779; S04/P0179–P0189, P0555–P0564.
  - V03 (13, 0.4%): S02/P0126–P0129; S03/P0181–P0189.
  - V05 (198, 7.6%): S01/P0004–P0009, P0027–P0033. S02/P0099–P0104, P0204–P0210, P0226–P0229, P0308–P0317, P0385–P0389, P0677. S03/P0240–P0241, P0283–P0293, P0302–P0308, P0366–P0372, P0393–P0401, P0661–P0669. S04/P0222–P0230, P0319, P0377–P0381, P0468, P0505, P0561–P0569, P0578–P0583, P0659–P0665, P0738–P0746, P0809–P0817, P0821–P0827, P0842–P0848, P0855–P0861, P0875–P0879, P0993–P1000, P1067–P1073. S05/P0007–P0015.
  - V06 (269, 9.7%): S01/P0001–P0007, P0025–P0029. S02/P0491–P0497, P0661–P0667. S03/P0079–P0083, P0121, P0189–P0193, P0248–P0255, P0264–P0269, P0273–P0281, P0347, P0415, P0436–P0443. S04/P0062–P0066, P0188–P0197, P0208, P0224–P0230, P0241–P0245, P0296–P0302, P0308, P0382–P0386, P0399–P0405, P0420–P0426, P0433, P0442–P0450, P0518–P0526. S05/P0306–P0312, P0412–P0432, P0444–P0463, P0476–P0480, P0508–P0516, P0563–P0567, P0643–P0653, P0721–P0725, P0781–P0787, P0799–P0806. S06/P0008–P0017, P0023–P0031, P0040–P0050.
  - V07 (38, 2.3%): S01/P0678–P0683; S02/P0062–P0070, P0230, P0258–P0268, P0516–P0523, P0596–P0598.
  - V08 (20, 0.6%): S02/P0729–P0733; S03/P1005–P1018, P1028.
  - V09 (5, 0.2%): S02/P0252–P0256.
  - V10 (15, 0.6%): S06/P0037–P0042, P0097–P0101; S12/P0073–P0076.
  - V11 (48, 1.4%): S03/P1117–P1122, P1126–P1136; S04/P0167–P0177, P0181–P0195, P0452–P0456.
  - V04, V12, V13, V14: no paragraph read. Name counts only (梓, 佐々木, 立華, and several surnames). Name searches printed locator IDs and counts only, never paragraph text.
  - V06 reached 9.7%, just under the W2 10% bound. I stopped reading V06 there and recorded the remaining V06 checks as limits (§2).
- **Reading order.** I read the packets, then the draft, then the reconciliation record, then the governance excerpts, and only then the source windows. My verification is therefore a targeted check of a draft whose conclusions I had read. It is not a blind reading.
- **Findings, drafts and probe material seen.** No finding record. No draft except the Azusa draft and its reconciliation companion. No probe material.
- **Auto-loaded instructions observed:** the workspace `AGENTS.md` (layout and version-control rules); a user auto-memory index naming unrelated projects; a git-status snapshot of an unrelated branch; a commit-attribution reminder; environment notes. None was used for content. I made no git call.
- **Latent knowledge.** I recognize the work and its general premise and know of the character. I used no recalled plot fact as evidence. Every source claim below rests on a window listed above, or is marked as unchecked.
- **A3 disclosure.** (a) I never listed the runtime's shared scratchpad directory or any of its subfolders. (b) I never opened, read or ran any file there. I saw no `draw.py` and nothing in a folder named `pd3`. My only helper is `_scratch/REV-F-AZUSA/win.py` with its log `reads.log`.
- **Observed settings.** The runtime names the model "[model identifier withheld: operator rule, no model identifiers in repository artifacts; as recorded by the participant; matches the owner-specified model: yes]" ([model identifier withheld: operator rule, no model identifiers in repository artifacts; as recorded by the participant; matches the owner-specified model: yes]). Effort: UNKNOWN (not exposed).

## 2. Sampled scope

**What I checked.**
- The boundary of every occurrence row in §22: all 83 locators lie in V01–V03 and V05–V11. Name counts for 梓 and 佐々木 are zero in V04, V12, V13 and V14, which agrees with the draft. 立華 occurs once in V14.
- Source windows covering a load-bearing part of almost every occurrence, 001–083. The exceptions are listed under "not checked" below.
- Every mechanism (MECH-1 to MECH-7 and the coping component), the two CANDIDATE generalizations, the 私 CANDIDATE, all nine state rows of §2, all fifteen voice-table rows of §13, and the load-bearing claims of §1.1–§1.2, §3–§6, §10–§12 and §14–§21 (§3 below).
- Eleven uncited occurrences of my own choosing (§4).
- Seventeen rows of the reconciliation register (§5).

**What I did not check, or checked only in part** (limits; I did not widen the windows):
- 008: the twins as speakers (P0099–P0100 seen; speakers not identified in my window).
- 022 and 023: the addressee and situation around P0468 and P0505 (single paragraphs only).
- 040: 佐々木 does not occur at V06/S03/P0347, the one paragraph I read. The claim is supported elsewhere (V06/S04/P0062, P0065), but the locator itself is unconfirmed.
- 043: the "odd satisfaction at changing her with her own hand" (P0061) was not read.
- 044 (Kanon banter, P0175–P0179) was not read.
- 049: the shove and accusation (P0259–P0295) were not read. P0296–P0302 are consistent with them (Serina looks down at her; she rises, brushes off sand, picks up a torn button).
- 051: Mirai's "you are the one who depends" line (P0379–P0381) was not read. P0384 gives the "wants to be needed" diagnosis.
- 066: the leap for joy (after P0653) was not read.
- 067: the hand-out (P0703–P0720) was not read; P0721–P0725 confirm the reciprocal misanga and that the set was for the whole part.
- 077: the speaker of P1028 is not identified in my window.
- The unread middle of the childhood prologue (V06/S01/P0008–P0024), the middle of the dream (V05/S04/P0862–P0874) and the rest of the bracelet passage (V05/S04/P1001–P1014).
- Negative universals over V05–V06, such as "never displayed toward seniors" (MECH-1), "not observed with seniors or family" (MECH-4), "no case at or before V06 in which she approaches an independent friend unprompted" (MECH-4) and "toward seniors [humour] is responsive, not initiated" (§12). Verifying these would require reading most of V05–V06, which is a reread. I flag them as reread-dependent (§3, row L-40).
- I did not read the baseline, so I make no judgment on the reconciliation's baseline dispositions except where the source alone decides them.

Nothing here implies exhaustive verification. A `PASS` means the cited locators I read support the claim at its stated label. It does not mean the claim survives every unread passage.

## 3. Rule-by-rule table

### 3.1 Mechanisms and candidate policies

| ID | Draft claim (short) | Locators read (Foc.) | Status | Note / bound |
|---|---|---|---|---|
| M-1 | MECH-1 being needed as security | V05/S02/P0206–P0210; S03/P0305–P0306, P0664–P0666; S04/P0740–P0741; V06/S04/P0399–P0401 (all Azusa) | PASS_WITH_BOUND | Trigger, appraisal, the gap between "no return expected" (P0740) and the interior pleasure (P0741), and recipient conditioning are all supported. Bounds: 043's satisfaction element is unread. The Y3 "transformed" form rests on one scene (071) and is correctly marked [D]. "Never displayed toward seniors" is reread-dependent (L-40). |
| M-2 | MECH-2 status-threat smoothing; ambition open to safe addressees | V05/S04/P0378–P0379, P0468, P0809–P0810, P0824; V05/S05/P0011; V07/S02/P0066 (Azusa; V07 Kumiko) | PASS_WITH_BOUND | The instances hold. The modest formula appears already at V05/S02/P0229 (私なんて全然ですよ, to the seniors), earlier than 021. P0379 narrates both the automatic delivery (勝手に) and a strategic purpose (遠回しなアピール; だから、梓は謙遜する). The draft's "comes out unbidden while she arranges her face" is accurate but omits the narrated purpose. The **characteristic error drawn from 026 is contradicted**: see M-2e. |
| M-2e | MECH-2 error: "believes she has never been caught up in a major incident (026), although her MS story contradicts this (014, 049)"; repeated in §11 and in the §2 Y1_USEFULNESS row | V05/S04/P0810 (Azusa) | INSUFFICIENT_EVIDENCE (contradicted) | P0810 says she has never been *directly* caught up in a big dispute (大きな騒動に直接巻き込まれた). The context is band strife, and she credits her considerate practice for it. The same paragraph says that from middle-school experience she correctly understood how frightening a band can be (中学時代の経験から…正しく理解). 014 is consistent with this: she stayed beside Kumiko but out of the senior's line of fire. 049 is a private rupture with a non-band friend. → RF-02 |
| M-2g | CANDIDATE: she assumes envy everywhere | V05/S05/P0011; V05/S04/P0379, P0845–P0847, P0855–P0856 (Azusa) | PASS_WITH_BOUND | The belief is her represented view (P0011). But the text also supplies grounds for it: the displaced second-years (P0379), and Shiori's remark, which Azusa reads as a jab Shiori could not hold back (嫌みを言わずにはいられなかった, P0855); Shiori then does not smile at her for the rest of the day (P0856). The appraisal is partly realistic, not a pure misreading. → RF-12 |
| M-3 | MECH-3 worry converted into escalation | V06/S01/P0006, P0027; V05/S04/P0226–P0227; V06/S05/P0307–P0312, P0427–P0430; V06/S03/P0255, P0273 (Azusa) | PASS_WITH_BOUND | Supported. Rest happens when a senior prescribes it while the club is off (P0255, P0273). The trigger is narrower than the source: V05/S02/P0677 (inside 020's locator) and V05/S04/P0809 show a self-generated driver (期待に応えられない自分が嫌い; anxiety at practising less than others). → O-2 |
| M-4 | MECH-4 pre-emptive withdrawal and erasure of feeling | V06/S04/P0224–P0230, P0241–P0245, P0300, P0399, P0403–P0405, P0444; V06/S05/P0510, P0564–P0566 (Azusa) | PASS_WITH_BOUND | Triggers, "pride wins" in middle school (P0300), withdrawal first in Y1, and repair through a third party (P0421–P0425; P0564) are supported. Two bounds. (1) The knowledge framing: the narration says she **knew** and chose not to look (本当はわかっていた; 見ないふりをした, P0403; 気づかないようにしていただけで, P0444), so "does not admit even to herself" overstates. → RF-03. (2) "Untested after V06" is no longer true: Serina reports that in Y2 Azusa wrote the marching-contest date into her planner unbidden (V10/S06/P0039, Serina-focal). → RF-14 |
| M-5 | MECH-5 disclosure managed by interlocutor | V05/S04/P0662–P0665; V05/S03/P0285; V06/S04/P0399–P0404; V07/S02/P0264–P0266, P0517–P0521 (Azusa; V07 Kumiko) | PASS_WITH_BOUND | The formula pair (029, 074), the strategic disclosure (P0285) and the full confession to Mirai are supported. Bound: to Kumiko she *alludes* unprompted to a hard year (いろいろとありましたから, P0264) before deflecting. When Kanon raises it she concedes 確かに大変やったわ (P0520), but gives no content. → RF-14 |
| M-6 | MECH-6 scaffolded care-receiving | V06/S05/P0427–P0430, P0444–P0463; V05/S04/P0226 (Azusa) | PASS | Supported in detail: the refusal to the teacher, burden-avoidance (P0430), the recalled permission (P0456), the 私 request with gaze averted (P0457–P0458), shame markers (P0459), and the reciprocated hug (P0463). The permission's original utterance is uncited: V05/S04/P0226 (頼ることがあかんとも思ったことない). → O-1 |
| M-7 | MECH-7 regret-aversion (CANDIDATE) | V06/S05/P0510, P0514; V11/S04/P0182; V06/S06/P0029 (Azusa; V11 Kumiko) | PASS_WITH_BOUND | P0182 ties regret directly to suppressing her wish to do music, so the career link is sourced, not only inferred. The cross-state link remains [D] over two occurrences; CANDIDATE is the right status. |
| M-C | Coping component "forget and move forward" | V05/S03/P0285; V05/S01/P0029–P0031; V06/S05/P0510; V08/S03/P1013; V05/S04/P0879 (Azusa; V08 Kumiko) | PASS_WITH_BOUND | Supported. The draft places the 014 instance "after the disclosure to Shiho". In the text it is narrated before the disclosure, as a standing policy (嫌なことは全部忘れて、前だけを向く). Azusa herself reports that it failed with Serina (P0510). → RF-13 |
| C-私 | CANDIDATE: 私 marks exposed or formal turns (§12, §13) | V05/S02/P0229; V05/S04/P0222, P0230, P0468, P0505; V06/S04/P0399, P0401, P0404, P0433; V06/S05/P0458, P0645, P0653 (Azusa) | INSUFFICIENT_EVIDENCE (counterexamples) | Her most exposed turn, the full confession to Mirai, is in うち (P0399, P0401, P0404). A serious polite question to Mirai is in うち (P0222), and so are both turns to Shiori (P0468, P0505). She returns to うち one line after the 私 self-insight (P0645 → P0653). 私 occurs in a modest set phrase (P0229), a pledge (P0433), the self-insight (P0645) and the hedged hug request (P0458). No exposure rule predicts the switch. → RF-04 |

### 3.2 State boundaries (§2)

| ID | State | Locators read | Status | Note |
|---|---|---|---|---|
| S-1 | AZUSA@CHILD | V06/S01/P0003, P0006, P0027–P0029; V06/S04/P0064 | INSUFFICIENT_EVIDENCE (contradicted boundary) | valid_until is given as "joining the middle-school band (033)". 033 is a primary-school pupil asking a teacher to join the 金管バンド after the care place ended following grade 3. At V06/S04/P0064 she says she joined the brass band and continued it in middle school (そのまま中学も続けてる). The content of the row (dislike of long holidays, しっかり, worry relief) passes. → RF-01 |
| S-2 | AZUSA@MS | V01/S01/P0008–P0017; V05/S03/P0287–P0289; V06/S02/P0662–P0666; V06/S04/P0062–P0066, P0296–P0302, P0403–P0405 | PASS_WITH_BOUND | The row is supported, except the "does not know that she depended on being needed" cell. P0403 and P0405 narrate a long-hidden inner self that she knew of but would not admit. → RF-03 |
| S-3 | AZUSA@Y1_USEFULNESS | V05/S01/P0004–P0033; V05/S04/P0226, P0379, P0822; V05/S05/P0007 | PASS_WITH_BOUND | The boundaries hold. V05/S05/P0007 (inside 031's range) confirms that the 030 performance sent Rikka to Kansai (まさか座奏のほうで関西行けるとは), so the [D] in §1.2 can be upgraded. Two cells are wrong: "her own dependence" as not known (RF-03), and the "never caught up in a major incident" belief framed as ignorance (RF-02). |
| S-4 | AZUSA@Y1_RUPTURE | V06/S02/P0491–P0497; V06/S03/P0189–P0193, P0264–P0269, P0436–P0443; V06/S04/P0188–P0245 | PASS_WITH_BOUND | Supported (the Kansai silver is now V at P0269). "She does not admit her anger or dependence, even to herself" → bound per RF-03. |
| S-5 | AZUSA@Y1_REPAIR_SUCCESSION | V06/S04/P0399–P0450; V06/S05/P0306–P0806 windows | PASS | Supported. The jersey is received after the graduation ceremony (V06/S06/P0047). |
| S-6 | AZUSA@Y1_MARCH | V07/S01/P0678–P0683; V07/S02/P0062–P0070, P0258–P0268, P0516–P0523, P0598 | PASS_WITH_BOUND | Kumiko-focal and externally observed, as stated. The knowledge cell "main parts at Rikka go to first- and second-years (072)" is mis-scoped. P0068 says that for this joint concert (今回は), reportedly (らしい), main parts go to first- and second-years rather than retired third-years, and P0516 confirms this for the joint concert. → RF-07 |
| S-7 | AZUSA@Y2 | V08/S03/P1005–P1018; V09/S02/P0254; V10/S06/P0037–P0042, P0097–P0101 | PASS_WITH_BOUND | Supported. Serina's school is not named in my windows, but she is a no-club student (帰宅部, P0038) addressed in class by 川島緑輝 (P0041–P0042), which fits "non-band student at Kitauji" as [D]. |
| S-8 | AZUSA@Y3_SPRING_SUMMER | V11/S03/P1117–P1136; V11/S04/P0167–P0195 | PASS | Supported. Charisma is hearsay (らしい, P1129, P1131). The rally is observed (P1135). The shoulder pat is at P0193. |
| S-9 | AZUSA@Y3_WINTER_RETIREMENT | V06/S06/P0008–P0050 | PASS_WITH_BOUND | Supported, and correctly set after V11 (Mirai 二年前に卒業, P0015). The knowledge cell omits the Y3 marching result: national gold and the solo responsibility (P0008–P0010). → RF-08 |
| S-X | No V12–V14 evidence; V11 is the last mainline volume | Name counts (梓, 佐々木) | PASS_WITH_BOUND | Zero name hits in V04 and V12–V14. Unnamed references cannot be excluded by counts. No later state is backported anywhere I checked. V06/S06 is kept out of Y1 states. |

### 3.3 Voice table (§12–§13)

| ID | Row | Locators read | Status | Note |
|---|---|---|---|---|
| V-0 | §12 "Politeness does not switch her to standard Japanese" (also §13 near-miss and §20 #12) | V05/S02/P0229; V05/S04/P0222, P0228, P0230, P0468, P0505; V06/S03/P0415, P0442; V06/S05/P0645, P0648 | INSUFFICIENT_EVIDENCE (overstated) | Some turns to seniors are fully standard keigo: 気にかけてくださってありがとうございます (P0442); P0229; P0228. Kansai traces occur elsewhere (くれはった P0222; 子ら P0505; 言うてる P0648). The pattern is polite です/ます with intermittent Kansai traces, not an invariant. → RF-05 |
| V-1 | Amika, Y1 spring: うち; teasing アンタ; cue ぜんぶみる | V05/S02/P0104, P0207 | PASS_WITH_BOUND | アンタ is at P0104. The cue ぜんぶみる is said **to Shiho** about Amika (P0207), not to Amika. → RF-13 |
| V-2 | Amika, rupture | V06/S04/P0241–P0245 | PASS | A soft but definite refusal (P0241), and guilt at the bare wrist (P0244). |
| V-3 | Amika, repair: いままでごめん | V06/S04/P0442; V06/S05/P0566, P0723 | PASS | The cue is now V (いままでごめんな, P0442). |
| V-4 | Shiho: 頼られてる自分が好きやねん; categorical line | V05/S03/P0305–P0306; V06/S02/P0494 | PASS | — |
| V-5 | Taichi: 的場 (S) | V05/S05/P0013; V05/S04/P0565 | PASS_WITH_BOUND | She refers to him as 的場 to Amika (P0013). Her narration uses 太一. Direct address was not seen. |
| V-6 | Kanon and peers | — | NEEDS_TARGETED_SOURCE_REVIEW | 044 was not read. |
| V-7 | Mirai: 私 in serious turns; keigo with Kansai morphology | V05/S04/P0222, P0228, P0230; V06/S04/P0399–P0404, P0433; V06/S05/P0645–P0653 | INSUFFICIENT_EVIDENCE (contradicted in part) | The confession is in うち. Register mixes standard and Kansai. "Halting confession" passes (P0405). Also, before Mirai her usually quick tongue shrinks (V05/S02/P0226), which the row omits. → RF-04, RF-05 |
| V-8 | Shiori, Minami | V05/S02/P0229; V05/S04/P0468, P0505; V06/S03/P0415, P0442 | PASS_WITH_BOUND | うち to Shiori; standard keigo thanks to Minami. "Decorous" passes. |
| V-9 | Teacher: 母は今日仕事なんで | V06/S05/P0427 | PASS | — |
| V-10 | Mother: お母さん (S); 私 in the request | V06/S05/P0444–P0449, P0458 | PASS | お母さん is now V (P0444). Her gaze stays fixed out of the window even when asking (P0445). |
| V-11 | Serina: middle-school excuses; Y1 direct statement | V06/S02/P0664, P0666; V06/S05/P0510–P0516 | PASS | The direct statement is in うち (P0514). |
| V-12 | Kumiko: そりゃそうやろ; deflection; Y3 comic polite and hedge | V07/S02/P0066, P0266; V08/S03/P1005; V11/S04/P0174, P0186–P0192 | PASS_WITH_BOUND | "Teasing" at 076 is voiced as worry (舐められやすいから心配やわ, P1005). |
| V-13 | Reina: embarrassed at praise | V07/S02/P0259, P0264 | PASS | — |
| V-14 | Rikka juniors, Y3: rally, words not given | V11/S03/P1135 | PASS | — |
| V-15 | Erika: アンタ; inherited phrase | V06/S06/P0030, P0043, P0049–P0050 | PASS | — |

### 3.4 Load-bearing claims

| ID | Claim (draft locus) | Locators read (Foc.) | Status | Note |
|---|---|---|---|---|
| L-01 | §1.1 Amika "In Y3 she is popular (069)"; §22 069 "Amika popular" | V06/S06/P0016–P0017 (Azusa) | INSUFFICIENT_EVIDENCE (contradicted) | It is Amika telling Azusa that **Azusa** is popular (さすが梓ちゃん、人気者だね). → RF-06 |
| L-02 | §1.1 ウナギ "the family's old dog" | V05/S02/P0308; V06/S03/P0274, P0277 | PASS_WITH_BOUND | A Maltese her mother keeps for Azusa's grandparents (祖父母の家から母が預かっている, P0308). Very old (P0274). The collar was a middle-school Okinawa souvenir (P0277–P0278). → RF-13 |
| L-03 | §1.1 father: "nothing else is known" | V05/S02/P0313 | PASS_WITH_BOUND | Also: ties were cut, and she barely remembers his face. |
| L-04 | §1.1 Shiori "warns Azusa…(028)" | V05/S02/P0228; V05/S04/P0843–P0848, P0855–P0856 (Azusa) | PASS_WITH_BOUND | Shiori is the vice part leader (P0228). The warning includes "everyone recognizes you are second-best" (P0847). Azusa reads it as a jab (P0855). → RF-12 |
| L-05 | §1.1 Mirai two years above [D] | V06/S06/P0015 | PASS | Direct support: 二年前に卒業していった未来. The [D] can become [A]. |
| L-06 | §1.2 Kita-chuu graduates mostly to Minami Uji (007) | V05/S01/P0006 (Azusa) | PASS_WITH_BOUND | This is Azusa's speech, not narration. |
| L-07 | §1.2 the A-division in Y1 spring "was four third-years plus first-year Azusa" | V05/S04/P0379 | PASS_WITH_BOUND | In context this is the trombone A-members, not the whole A-division. → RF-13 |
| L-08 | §1.2 Kansai silver; first-half results announced at once (038) | V02/S04/P0557–P0559, P0564; V06/S03/P0121, P0266, P0269 | PASS | 038 is now V (P0269). The procedure is narrated at P0266, inside 038, and at P0121. |
| L-09 | §1.2 Y1 marching nationals | V06/S05/P0799–P0806 | PASS | National gold (P0805); she presses her nails into her fist (P0804). Now V. |
| L-10 | §3 "smooths every status threat she can foresee" | V05/S04/P0379, P0564–P0569 | PASS_WITH_BOUND | "Every" overgeneralizes. The draft itself records 024 as adverse. |
| L-11 | §4 diligence and extra practice "stable from Y1 onward" | V05/S04/P0809 | PASS_WITH_BOUND | The self-practice is a habit from middle school (中学時代からの癖). → RF-13 |
| L-12 | §4 love of the trombone, from Y1; onset unknown | V05/S04/P0815, P1067, P1071; V06/S05/P0784 | PASS | — |
| L-13 | §4 and §14 narrow interests (an evidence-backed limitation, two states) | V06/S04/P0066; V06/S03/P0248–P0249, P0275, P0277 | PASS | — |
| L-14 | §5 "She calls herself the second-best player after Mirai (027)" | V05/S04/P0824; P0847 | PASS_WITH_BOUND | This is an interior 自負, not a statement. A senior corroborates it [B] (P0847). → RF-13 |
| L-15 | §5 fear of being surpassed (017) | V05/S03/P0394, P0398 | PASS_WITH_BOUND | The text gives a question and relief at her bigger hand. "Fear" is [D]. |
| L-16 | §5 and MECH-6 "no thought of relying" (017) | V05/S03/P0396 | PASS_WITH_BOUND | Literally about not holding the train strap. The narration gives it a figurative edge (頼るという発想すらなかった). |
| L-17 | §5 shame markers (062, 014, 074) | V06/S05/P0459; V05/S03/P0289; V07/S02/P0259 | PASS | — |
| L-18 | §5 identity claims: hard practice (006, 041); not like the others (023); not interested in romance (016); no hobbies (043) | V03/S03/P0187; V06/S03/P0415; V05/S04/P0505; V05/S03/P0369–P0370; V06/S04/P0066 | PASS | The situation around 023 was not read. |
| L-19 | §6 "registers her dependency only when a senior names it (051–052)" | V06/S04/P0403–P0405, P0444; V05/S03/P0305, P0665 | INSUFFICIENT_EVIDENCE (overstated) | She stated the self-interest herself (P0305) and confirmed it inwardly (P0665). The narration says she knew the rest but would not look (P0403). → RF-03 |
| L-20 | §6 "material tokens" misanga arc (036, 048, 055, 067) | V06/S03/P0191; V06/S04/P0244, P0446–P0448; V06/S05/P0723 | PASS | The origin is uncited: a blue misanga as an amulet for her performance (V05/S04/P0995–P0998). → O-6 |
| L-21 | §8 slap, apology, maxim (034, 045) | V06/S02/P0492–P0497; V06/S04/P0190–P0196 | PASS | — |
| L-22 | §8 middle-school non-blame of Kaede (035) | V06/S02/P0661–P0667 | PASS | Serina's disgust is narrated (嫌悪に顔をゆがめ, P0661). |
| L-23 | §9 romance (016) | V05/S03/P0368–P0370 | PASS | Addressee: Amika. |
| L-24 | §10 ethic (014) | V05/S03/P0285–P0293 | PASS | At P0291 she also tells Shiho that at Rikka nobody takes positions by cowardly means and every senior is respectable. This bounds M-2g: she voices trust in Rikka's fairness alongside the private envy appraisal. |
| L-25 | §10 consideration over self-absorption (026) | V05/S04/P0810 | PASS | — |
| L-26 | §10 reciprocity lineage (042, 059, 071) | V06/S03/P0438–P0443; V06/S05/P0421–P0422; V06/S06/P0046–P0050 | PASS | — |
| L-27 | §11 self-deception bullets | V06/S04/P0225–P0229, P0399–P0405; V06/S05/P0645 | PASS_WITH_BOUND | The anger escaping and surprising her (P0225–P0226) and the しっかり correction (P0645) pass. The "underrates her history" bullet fails (M-2e), and the "does not see" framing needs RF-03. |
| L-28 | §12 mother reference: 母 to a teacher; お母さん to her mother | V06/S05/P0427, P0444 | PASS | — |
| L-29 | §14 hayaben as REPEATED_VOLUNTARY_CHOICE (050) | V06/S04/P0308 | INSUFFICIENT_EVIDENCE (miscategorized) | P0308 is the weekday schedule of the whole band (平日の立華高校吹奏楽部…タイムスケジュール). → RF-09 |
| L-30 | §14 potatoes; quiche; ketchup; mother's bento; potato salad as ACCOMMODATION | V06/S03/P0249–P0252; V06/S04/P0519–P0524; V05/S02/P0309–P0310, P0316 | PASS | "じゃがバター" is named as a particular favourite (P0252). |
| L-31 | §14 "She says she has no complaints (012) [A]" | V05/S02/P0314 | PASS_WITH_BOUND | Narrated, not said. She voices no complaints to her mother, and the insistent repetition (不満なんて、あるはずがない) allows a suppression reading (HYPOTHESIS). → RF-13 |
| L-32 | §14 home life (025, 012) | V05/S04/P0744–P0746; V05/S02/P0311, P0316–P0317 | PASS | The TV is used as background against the silence, and she speaks to the screen (P0311, P0317). |
| L-33 | §15 "hard back slaps to Kumiko (003) and Erika (071)" | V02/S02/P0760; V06/S06/P0049 | PASS_WITH_BOUND | 003 is a light slap (背を軽く叩く) that hurts because she is strong. 071 does not say how hard. → RF-13 |
| L-34 | §15 deliberate smile (015, 047); best smile (019) | V05/S03/P0306; V06/S04/P0228; V05/S04/P0227 | PASS | A further managed smile when receiving Amika's misanga (V05/S04/P0999). |
| L-35 | §15 nails into palm (020, S) | V05/S04/P0319; V06/S05/P0804 | PASS | Now V. A second occurrence at the nationals results (P0804). |
| L-36 | §16 Ryuusei "as a dark horse" (scouting) | V08/S03/P1015–P1018 (Kumiko) | PASS_WITH_BOUND | She relays a rumour (噂). → RF-13 |
| L-37 | §16 marching solo (068) | V06/S05/P0782–P0786 | PASS | — |
| L-38 | §17 Y3 president: hearsay charisma; observed rally | V11/S03/P1117, P1129–P1135 | PASS | — |
| L-39 | §20 abstain: "Rikka contest results in Y2–Y3" | V06/S06/P0008–P0011 (Azusa) | INSUFFICIENT_EVIDENCE (contradicted) | Y3 marching national gold, and her solo (無事全国で金賞取れてよかった; めっちゃ緊張した). Speaker attribution is [D], from dialect and the exchange with Amika. → RF-08 |
| L-40 | Negative universals over V05–V06 (MECH-1, MECH-4, §12 humour) | — | NEEDS_TARGETED_SOURCE_REVIEW | Would need a reread to verify. Restate as "not observed in inspected passages". → O-8 |
| L-41 | §21 junior perception [G] | V08/S03/P1009–P1014; V11/S03/P1129–P1132; V06/S06/P0017, P0043 | PASS_WITH_BOUND | Keeping it open is right. P0017 (Amika: Azusa is popular) is missing from the support for (d) and (e). |
| L-42 | §22 verification marks | Reconciliation §2 versus monograph §22 | INSUFFICIENT_EVIDENCE (traceability) | §22 shows a bare V where the reconciliation records partial H or S: 002, 003, 005, 012, 019, 045, 058, 067, 076. 082's "wants a performance-related job" is at V11/S04/P0182, inside 083. → RF-11 |
| L-43 | Retellings not double-counted | V01/S03/P0704–P0721 vs V05/S01/P0004–P0033; V02/S02/P0770–P0779 vs V06/S03/P0079–P0083 | PASS_WITH_BOUND | 005/038, 049/052, 076/078 and 080/081 are correctly paired. **002 and 007 are not paired** although they are one outing seen from two focalizers. 003 and V06/S03/P0079–P0083 may also be one meeting. → RF-10 |
| L-44 | Cues ≤ ~20 characters | All cues in §12–§13 and §22 | PASS | Every cue I checked is exact (or a clean truncation) and within the limit. |
| L-45 | Separation of self-report, narration, others' perception and observed conduct | Passim | PASS_WITH_BOUND | Generally good: Kumiko's readings are [B] (075, 080, 081), and Serina's view of Azusa is kept as Serina-focal (079). Lapses are L-14, L-31 and L-19 (narration rendered as speech or ignorance). |

## 4. Own-sample results

None of these occurrences is cited by the draft. Each was located by name search and read under the A4 bound. The predictions tested are the draft's own.

| # | Locator | Foc. | Kind | What the text shows | Draft prediction tested | Result |
|---|---|---|---|---|---|---|
| 1 | V01/S03/P0711–P0721 | Kumiko | Y1 spring outing (ordinary) | Azusa rebuts Kumiko's reasons and waits for a clear answer (反論され; 明確な答えを, P0711). On hearing Kumiko wanted a fresh start she seems oddly relieved (ひどくほっとしている, P0721). | §7 coping and 007's interior (relief at her own fresh start) | Consistent. It is also **the same conversation** as 007 (V05/S01/P0004–P0009, where Azusa rebuts "distance, grades"), so 007 is not independent of 002. → RF-10 |
| 2 | V03/S02/P0126–P0129 | Kumiko | Ordinary gossip (hearsay) | A Kitauji friend reports romance news about middle-school acquaintances "because Azusa said so". | §9 no own-romance interest | Bounded. Relaying others' news neither supports nor contradicts the claim. Hearsay [B]. |
| 3 | V05/S04/P0855–P0861, P0875–P0879 | Azusa | Decisive (after Shiori's remark); dream | After the remark she stands unsettled. She dreams of a childhood game of tag, ends up alone, says she has to run flat out, goes barefoot and decides to move forward (先へ、先へ). | MECH-3 escalation; forward coping; もっと上へ (070) | Consistent (bounded: dream symbolism is narratorial; P0862–P0874 unread). This resolves the "unchecked dream locus" in §21 only in part. |
| 4 | V05/S04/P0993–P1000 | Azusa | Ordinary (gift) | Amika gives her a blue misanga as an amulet for her performance. Her guileless thanks "tickle" Azusa (くすぐったかった). Azusa suppresses welling emotion behind a smile (P0999). | MECH-1 gratification; §15 managed smile; misanga arc | Consistent. It also supplies the uncited origin of the misanga arc. Amika habitually makes misangas for friends (V05/S02/P0387), which bounds the token reading. |
| 5 | V06/S03/P0079–P0083 | Azusa | Pre-Kansai meeting with Kumiko | Azusa feels a shiver at seeing that Kumiko seriously aims at nationals (本気なんだな). She answers that you have to believe it to keep going. | MECH-2: open ambition and competitive regard toward Kumiko | Consistent. The topic overlaps V02/S02/P0770–P0779 (003), which may be the same meeting from Kumiko's side. Counting needs a targeted check. |
| 6 | V06/S06/P0008–P0010 | Azusa | Y3 winter, decisive outcome | She says the marching contest ended in national gold this year, that she was on edge, and that the solo made her very nervous; a weight is off her shoulders. | §20 abstention on Y3 results; MECH-3 transfer to Y3 | **Contradicting** §20's abstention item. Consistent with MECH-3-type load and relief (bounded). → RF-08 |
| 7 | V07/S01/P0678–P0683 | Kumiko | Y1 March, institutional | Azusa is at Kitauji for a planning meeting with Kitauji's officers about the March joint concert (北宇治の幹部の人らと打ち合わせ). | §17 organizing role (080, middle school only) | Consistent. It extends the organizing role into Y1. → O-7 |
| 8 | V07/S02/P0516–P0523 | Kumiko | Y1 March, ordinary banter | Kanon says Azusa's year was hard because she was impressive from the start. Azusa concedes it was hard, shyly (確かに大変やったわ). P0516 confirms solo allocation by year for the joint concert. | MECH-5; §20 #8 (does not volunteer the hard year) | Bounded. She concedes the fact when a Rikka peer raises it and gives no content. It also supports RF-07. |
| 9 | V10/S06/P0037–P0042 | Serina | Y2, ordinary | Azusa wrote the marching-contest date into Serina's planner unbidden (佐々木が勝手に書いた). Serina sees her as someone whose compassionate gaze draws in lonely people, and resents being drawn in anyway. | MECH-1 (isolates) as Serina's perception [B]; MECH-4 transfer ("untested after V06") | Consistent with MECH-1 (as a perception). **Contradicting** "untested after V06": one post-repair initiative toward Serina is reported. → RF-14 |
| 10 | V11/S03/P1117–P1122 | Kumiko | Y3, president | Kanade calls her "the rumoured President Sasaki". Kumiko had been watching her, entranced (見とれていた). | §17 charisma as hearsay; §21 (d)/(e) | Consistent. |
| 11 | V11/S04/P0452–P0456 | Kumiko | Y3, ordinary | Kumiko thinks Azusa (like Reina) takes the music-college path too much for granted. | V11/S04/P0176 (she asks whether Kumiko will go to music college) | Consistent (bounded: Kumiko's perception [B]). |

One further window, V08/S02/P0729–P0733, contains only references to Azusa and no conduct. I do not count it as a test.

**Tally:** 7 consistent, 2 bounded, 2 contradicting a specific draft statement (#6, #9). Neither contradiction touches a mechanism's core; both correct an abstention or transfer statement. #1 and #5 also expose occurrence-pairing gaps.

## 5. Reconciliation spot-check

| Row | Disposition in the register | Locators I read | Supported? | Note |
|---|---|---|---|---|
| R-01 | Child origin narrowed to structure and worry relief | V06/S01/P0003, P0006, P0027–P0029 | Yes (bounded) | P0008–P0024 are unread by me as well. The monograph's §2 boundary error (RF-01) does not arise from this row. |
| R-08 | Modest formula revised to "habitual, semi-automatic" (rival to "deliberate") | V05/S04/P0379 | Partly | The narration states the purpose (遠回しなアピール; だから…謙遜する) as well as the automatic delivery (勝手に). Better disposition: INCREASED_SPECIFICITY keeping both. The specialist's "deliberate indirect appeal" is not rejected by the text. Monograph §21 already keeps both. |
| R-12 | Material correction: interior pleasure at P0741 | V05/S04/P0740–P0741 | Yes | — |
| R-14 | New counterexample to "intervention-prone"; 035 fits the smoothing | V05/S03/P0285–P0293; V06/S02/P0662–P0666 | Yes | — |
| R-17 | Maxim applied sincerely (本心); functional bypass | V06/S04/P0190–P0192, P0225 | Yes | — |
| R-24 | "Jacket" → ジャージ embroidered 瀬崎 | V06/S06/P0040, P0047 | Yes | — |
| R-25 | Phrase lineage: Minami → (Mirai) → Azusa → Erika | V06/S03/P0438–P0443; V06/S05/P0421–P0422; V06/S06/P0050 | Yes | P0438's "borrowed from my senior" precedes the phrase and refers to Minami's advice, as the register says. |
| R-26 | V02 contest-day distance and red eyes; cross-focal pair with 038 | V02/S04/P0184–P0187, P0557–P0564; V06/S03/P0269 | Yes | — |
| R-28 | V07 ambition, いろいろ, protective reassurance | V07/S02/P0066–P0070, P0264–P0266, P0598 | Yes | The row is right. The monograph's generalization to "at Rikka" is not (RF-07). |
| R-33 | 私 CANDIDATE kept; "INDEPENDENT_CONFIRMATION (partial)" | V06/S04/P0399–P0404; V05/S04/P0222; V06/S05/P0645, P0653 | No | Counterexamples in the confession itself. Should be NEW_COUNTEREXAMPLE, with the CANDIDATE downgraded (RF-04). |
| R-34 | Potato salad → ACCOMMODATION | V05/S02/P0309–P0310 | Yes | — |
| R-38 | Day off taken under senior prescription plus closure | V06/S03/P0255, P0273 | Yes | — |
| R-41 | Junior perception OPEN with rivals (c)–(e); P0043 supports admiration | V06/S06/P0017, P0043; V08/S03/P1009–P1013 | Yes (incomplete) | P0017 also supports it but is misattributed in the monograph (RF-06). |
| R-42 | Later states "externally observed, interior-free" | V11/S03/P1129–P1135; V07/S02 windows | Yes | — |
| R-45 | Mother profile preserved | V06/S01/P0006; V06/S04/P0519–P0524; V06/S05/P0446–P0463 | Yes | — |
| R-47 | 001–003 added as new Kumiko-focal evidence | V01/S01/P0008–P0017; V01/S03/P0693–P0721; V02/S02/P0758–P0779 | Partly | The content is right. 002 and 007 are one outing (unpaired), and 003 may pair with V06/S03/P0079–P0083 (RF-10). |
| R-50 | Regret-aversion added as CANDIDATE | V06/S05/P0510, P0514; V11/S04/P0182 | Yes | P0182 makes the career-regret link explicit. |

**Summary:** of 17 rows, 13 are supported, 3 partly (R-08, R-41 incomplete, R-47) and 1 not (R-33).

## 6. Required revisions and optional improvements

### Required revisions

**RF-01 — CHILD state boundary.** §2 (AZUSA@CHILD valid_until), §1.3, §14 ("choosing the band"), §18.
- Locators: HIBIKE-V06 / S01 / P0003, P0029; HIBIKE-V06 / S04 / P0064.
- 033 is joining a **primary-school** 金管バンド, after the care place closed following grade 3. She continued the band into middle school.
- Minimal correction: valid_until = joining the primary-school brass band. Record the primary-school band years before Kita-chuu as an unmodelled period (evidence gap). AZUSA@MS starts with continuation at Kita-chuu.

**RF-02 — Misread P0810.** Delete MECH-2's characteristic error ("believes she has never been caught up…, although…014, 049"), the §11 bullet "She underrates her own history", and the §2 Y1_USEFULNESS parenthesis.
- Locator: HIBIKE-V05 / S04 / P0810.
- Replace with: "Narrated belief that her considerateness has kept her out of *direct* involvement in band disputes. The caution is grounded in middle-school experience (中学時代の経験から). 014 is an instance of the same self-protective distance."

**RF-03 — Knowledge-state framing.** §2 cells (MS "does not know…"; Y1_USEFULNESS "her own dependence"; Y1_RUPTURE "even to herself"), §6 "registers her dependency only when a senior names it", and the §11 framing.
- Locators: HIBIKE-V06 / S04 / P0403, P0405, P0444; HIBIKE-V05 / S03 / P0305, P0665.
- Minimal correction: "Knows at some level but will not acknowledge (本当はわかっていた…見ないふりをした). The specific abandonment anger surfaces unbidden and surprises her (HIBIKE-V06 / S04 / P0225–P0226)." Adjust §23 accordingly: under pressure she denies and deflects; she is not genuinely uncomprehending.

**RF-04 — 私 rule.** §12 first-person CANDIDATE, §13 Mirai row, and the §13 near-miss.
- Counterexamples: HIBIKE-V06 / S04 / P0399, P0401, P0404 (the confession in うち); HIBIKE-V05 / S04 / P0222, P0230, P0468, P0505; HIBIKE-V06 / S05 / P0653.
- Minimal correction: うち is default, including with seniors and in confession. 私 is occasional, in a polite set phrase (HIBIKE-V05 / S02 / P0229), a pledge (HIBIKE-V06 / S04 / P0433), the self-insight (HIBIKE-V06 / S05 / P0645) and the hedged request (HIBIKE-V06 / S05 / P0458). Mark the switch rule UNRESOLVED.

**RF-05 — Register with seniors.** §12 "Politeness does not switch her to standard Japanese", the §13 near-miss, and §20 #12.
- Locators: HIBIKE-V06 / S03 / P0442; HIBIKE-V05 / S02 / P0229; HIBIKE-V05 / S04 / P0228, P0222, P0505.
- Replace with: "Polite です/ます with intermittent Kansai traces (うち, -はる, lexical items). Some short turns are fully standard keigo."

**RF-06 — Popularity misattributed.** §1.1 (Amika), §22 069.
- Locator: HIBIKE-V06 / S06 / P0017.
- Correction: Amika remarks that Azusa is popular [B]. Add the remark to §17 (Y3 winter) and to §21 as support for (d) and (e).

**RF-07 — Joint-concert scope.** §2 Y1_MARCH "Knows" and §17 "Institutional knowledge passed down".
- Locators: HIBIKE-V07 / S02 / P0068; P0516.
- Correction: "For the March joint concert, main parts reportedly go to first- and second-years rather than retired third-years (らしい)." It is not a Rikka rule.

**RF-08 — Y3 contest result.** §20 abstain list and the §2 Y3_WINTER "Knows" cell.
- Locator: HIBIKE-V06 / S06 / P0008–P0010.
- Correction: Y3 marching national gold, with Azusa as soloist (speaker [D]), is attested. Keep only the Y2 results and the Y3 concert-contest result as unknown.

**RF-09 — Hayaben.** §14 row and OCC-050 content.
- Locator: HIBIKE-V06 / S04 / P0308.
- Correction: the band-wide weekday routine, IMPOSED_CONDUCT (institutional). It is not a voluntary choice.

**RF-10 — Occurrence pairing.** OCC-002, OCC-007, OCC-003; §1.2 (Sunrise Festival); §1.3.
- Locators: HIBIKE-V01 / S03 / P0704–P0721 versus HIBIKE-V05 / S01 / P0004–P0033.
- Correction: mark 002 and 007 as one outing with two focalizations, counted once, and note the convergence (Kumiko sees relief; Azusa narrates her own fresh start). Flag a possible pairing of 003 (HIBIKE-V02 / S02 / P0770–P0779) with HIBIKE-V06 / S03 / P0079–P0083 as NEEDS_TARGETED_SOURCE_REVIEW.

**RF-11 — §22 verification marks.** Carry the reconciliation's partial marks into §22 for 002, 003, 005, 012, 019, 045, 058, 067 and 076. Several of these are now V by this review, at the paragraphs listed in §1. Move "wants a performance-related job" from 082 to 083 (HIBIKE-V11 / S04 / P0182).

**RF-12 — Shiori's remark and the envy appraisal.** §1.1 (Shiori), the MECH-2 inhibitor (028), MECH-2's "assumes envy everywhere", and §10.
- Locators: HIBIKE-V05 / S04 / P0847, P0855–P0856, P0379.
- Correction: Azusa reads 028 as a resentful jab, and a senior corroborates that she is second-best. The envy appraisal (031) has grounds in the text (displaced seniors; Shiori), so present it as partly realistic. Keep the CANDIDATE generalization, but drop any implication that it is a pure misreading. Note her voiced trust in Rikka's fairness (HIBIKE-V05 / S03 / P0291) as a coexisting stance.

**RF-13 — Minor fidelity wording**, one line each:
- §15 "hard back slaps" → light slap that hurts because she is strong (HIBIKE-V02 / S02 / P0760); 071 does not specify how hard.
- §5 "calls herself second-best" → interior 自負 (HIBIKE-V05 / S04 / P0824).
- §14 "She says she has no complaints" → narrated thought, insistent; suppression is a HYPOTHESIS (HIBIKE-V05 / S02 / P0314).
- §1.1 ウナギ → a Maltese her mother keeps for her grandparents, elderly (HIBIKE-V05 / S02 / P0308; HIBIKE-V06 / S03 / P0274).
- §4 diligence → a habit since middle school (HIBIKE-V05 / S04 / P0809).
- §13 Amika row → the cue ぜんぶみる was said to Shiho (HIBIKE-V05 / S02 / P0207).
- §6 and §16 Ryuusei → she relays a rumour (HIBIKE-V08 / S03 / P1018).
- §1.2 A-division → the trombone A-members (HIBIKE-V05 / S04 / P0379).
- §7 coping → for 014, a standing policy narrated *before* the disclosure (HIBIKE-V05 / S03 / P0285), reported as failing (HIBIKE-V06 / S05 / P0510).
- OCC-040 → re-point to HIBIKE-V06 / S04 / P0062, P0065.

**RF-14 — Transfer and disclosure bounds.**
- MECH-4 transfer: "untested after V06" → one post-repair initiative toward Serina, reported by Serina (HIBIKE-V10 / S06 / P0039).
- MECH-5 disconfirmer and §20 #8: she may allude to the hard year unprompted and concede it when a peer raises it, but withholds content (HIBIKE-V07 / S02 / P0264, P0520).

### Optional improvements

- **O-1.** MECH-6: cite the permission's original utterance (HIBIKE-V05 / S04 / P0226) and Mirai's "be helped sometimes" advice (HIBIKE-V06 / S04 / P0421).
- **O-2.** MECH-3 trigger: add the self-generated driver (HIBIKE-V05 / S02 / P0677; HIBIKE-V05 / S04 / P0809).
- **O-3.** §15:
  - nails into her fist at the nationals results (HIBIKE-V06 / S05 / P0804);
  - the ニカッ grin already in Y1 March (HIBIKE-V07 / S02 / P0067);
  - the ニカッ grin as Mirai's own (HIBIKE-V06 / S05 / P0418), which makes the 071 grin an inherited gesture [D].
- **O-4.** §1.2 upgrades:
  - Kansai qualification (HIBIKE-V05 / S05 / P0007);
  - Y1 marching national gold, now V (HIBIKE-V06 / S05 / P0805);
  - Mirai's graduation timing (HIBIKE-V06 / S06 / P0015).
- **O-5.** Ordinary-life coping: she habitually releases stress by blasting loud notes (いつも, HIBIKE-V05 / S04 / P0812).
- **O-6.** The origin of the misanga arc (HIBIKE-V05 / S04 / P0995–P0999), with Amika's habit of making misangas for friends (HIBIKE-V05 / S02 / P0387).
- **O-7.** §17: the Y1 March planning meeting with Kitauji's officers (HIBIKE-V07 / S01 / P0682).
- **O-8.** Restate the negative universals (L-40) as "not observed in inspected passages".
- **O-9.** §1.1:
  - Shiori is vice part leader (HIBIKE-V05 / S02 / P0228);
  - 杏奈 is a senior (HIBIKE-V05 / S04 / P0567);
  - before Mirai, Azusa's usually quick tongue shrinks (HIBIKE-V05 / S02 / P0226).
- **O-10.** Others keep calling her しっかり after her own Y1 self-correction (HIBIKE-V07 / S02 / P0598; HIBIKE-V11 / S03 / P1132). This is useful for §4 and §21.

## 7. Verdict (fidelity property only)

**PASS_WITH_REQUIRED_REVISIONS.**

**Reasons.**
- **Boundaries hold.** Every locator lies inside HIBIKE-V01–V14, and the occurrences resolve to the cited speakers and focalizers in the windows I read. The V12–V14 absence agrees with the name counts. No later state is backported, and V06/S06 is correctly kept as a Y3-winter state.
- **The mechanisms are sound at their stated statuses.** MECH-1, MECH-3, MECH-4, MECH-5 and MECH-6 are well supported by the cited passages, and MECH-7 and the coping component are properly left as CANDIDATE. Self-report, narration and Kumiko's or Serina's perceptions are mostly kept apart. Cues are exact and short. Retellings are mostly paired.
- **Several statements are contradicted or materially overstated by the cited or adjacent text.** None overturns a mechanism, but each would mislead a simulation or a later reviser:
  - a wrong CHILD boundary (RF-01);
  - a misread "characteristic error" built on P0810 (RF-02);
  - a knowledge-state framing at odds with the narrated "knew but would not look" (RF-03);
  - a first-person rule refuted by the confession itself, and an over-absolute register rule (RF-04, RF-05);
  - a misattributed popularity remark (RF-06);
  - a mis-scoped "Rikka rule" (RF-07);
  - a wrong abstention (RF-08);
  - a miscategorized preference (RF-09);
  - an unpaired cross-focal occurrence (RF-10);
  - verification marks that overstate checking (RF-11).
- **Own sample.** Of eleven uncited occurrences, seven are consistent, two bounded and two contradict a peripheral statement. None contradicts a mechanism's core prediction.
- **Reconciliation.** Thirteen of seventeen sampled rows are supported. One (R-33) is not, and its error propagates to RF-04.

The verdict rests on the sampled scope in §2. It is not a claim of exhaustive verification.
