---
title: "INT-KANADE reconciliation record — Hisaishi Kanade (久石奏)"
artifact_id: INT-KANADE-RECONCILIATION
artifact_type: macrp_reconciliation_record
run_id: HIBIKE-MACRP-2026-12-A
series: HIBIKE
character: Hisaishi Kanade
character_japanese: 久石奏
author_role: INT-KANADE (wave-2 integration author)
created: '2026-12-06'
updated: '2026-12-06'
companion_drafts:
  - drafts/KANADE/HIBIKE_KANADE_CHARACTER_MONOGRAPH.md
  - drafts/KANADE/INT-KANADE_LEDGER_CHANGES.md
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
---

# INT-KANADE reconciliation record — Hisaishi Kanade (久石奏)

Conventions used throughout:
- Locators are `HIBIKE-VXX / SNN / P####`, shortened to `VXX/SNN/P####` inside tables. Cues are kept under about 20 Japanese characters.
- Focalizer codes: **K** = Kumiko, **Ka** = Kanade, **Ri** = Ririka, **Mi** = Mirei, **Ha** = Hazuki.
- Specialist-local IDs carry a prefix:
  - `PSY-` = S-PSY-KANADE;
  - `VOX-` = S-VOX-KANADE;
  - `REL-` = S-REL-KANADE.
  - Baseline rows are cited by artifact and line or row as the specialists reported them, or as I read them.
- "Verified" means I displayed the cited paragraphs myself during this wave (see §1.4). "Specialist-only" means only a wave-1 specialist inspected it; such items are used as that specialist's observation and kept at lower weight where load-bearing.
- Status labels: [A] DIRECT_OBSERVATION; [B]/[C] SOURCE_ATTRIBUTED (self-report / other character's perception); [D]/[E] ANALYTICAL_INFERENCE; HYPOTHESIS; [G] UNRESOLVED.

## 1. Receipt

### 1.1 Role
- Participant **INT-KANADE**, wave-2 integration author (reviser) for Hisaishi Kanade, run HIBIKE-MACRP-2026-12-A.
- Brief: `packets/INT-KANADE.md`, under `packets/COMMON_PACKET_W2.md`, which incorporates `packets/COMMON_PACKET.md` §2–3 and `packets/AMENDMENT_A1.md`. I read all four.

### 1.2 Context separation
- I worked in my own agent context. I received no diagnosis or conclusions from the principal beyond the brief.
- My context was compacted once during the run. The automatic summary covered only my own earlier reading and notes. It contained no other participant's work.
- I did not open `coordinator/`, `probes_custody/`, any file under `drafts/` other than the three I wrote, the web, or git.
- **Scratchpad incident (disclosed).**
  - I wrote a small display helper into the session scratchpad. My first write replaced an existing file of the same name (`show.py`) at the scratchpad root. I had not created that file and had not read it, so its earlier contents could not be recovered.
  - The scratchpad is shared with other participants' working folders. I then moved my helper into a private subfolder and renamed my read log.
  - I did not open any other participant's scratchpad files. I could not notify the owner of the overwritten file. The principal should be aware that one participant's helper script may have been lost.
- **Amendment A3 disclosure (scratch-space isolation).** A3 reached me while I was drafting. I read `packets/AMENDMENT_A3.md` and verified its SHA-256 (f9b76c8a…f642). To answer accurately, I audited the tool-call record of my own session transcript, which is outside the scratchpad.
  - **(a) Did I list the shared scratchpad? Yes, once.**
    - At about 00:35 (before A3) I ran `ls -la` on the scratchpad **root**.
    - It displayed the root-level entry names, sizes and times only. They included a file named `draw.py` and a folder named `pd3`, along with other participants' files and folders (for example `kanade`, `kanade1`, `mayu_*`, `census.*`, `readlog.txt`).
    - I never listed the contents of any subfolder except my own `INT-KANADE_w2/`.
  - **(b) Did I open, read or run any file I did not create? No.**
    - I never opened, read or ran `draw.py`, anything in `pd3`, or any other file I did not create.
    - My only interaction with a file I had not created is the overwrite of the root `show.py` described above. Its prior contents were never displayed to me.
    - Everything I ran there was my own helper and my own read log, inside `INT-KANADE_w2/`.
  - **After A3.**
    - I have not used, listed or opened the scratchpad again, including my own subfolder.
    - My helper and a reconstructed copy of my read log now live in `_pipeline/macrp_20261205/_scratch/INT-KANADE/`. I recreated them from my own records, not by copying from the scratchpad.

### 1.3 Inputs actually inspected (files)
- **Finding records, read in full (authorized):** `findings/S-PSY-KANADE.md`, `findings/S-VOX-KANADE.md`, `findings/S-REL-KANADE.md`.
- **Other finding records, Grep for Kanade name forms only (brief-authorized):** matching passages of:
  - `S-PSY-MAYU.md` (matching lines with short context);
  - `S-VOX-MAYU.md`, `S-PSY-NATSUKI.md`, `S-VOX-NATSUKI.md`, `S-REL-YUUKO-NATSUKI.md` (matching lines only).
  - Items I use from these are cited as that participant's observation. Load-bearing ones were checked in source (V09/S02/P0005-0012; V08/S04/P1028-1046; V10/S12/P0998-1001; V12/S04/P1212-1217).
- **Governance, read-only:**
  - initiation policy §5.5.1;
  - MACRP protocol §7–§10;
  - handoff contract §15 (§15.6 named-subject check).
- **Amendment A2 and roster census (optional input).**
  - A2 arrived from the coordinator while I was drafting. I read `packets/AMENDMENT_A2.md` and verified its SHA-256 (72f2706a…3118). I also verified the SHA-256 of `findings/S-RC.md` (2de8c4c5…540ce) as frozen.
  - **I read the census only in part:** its Grep-matching Kanade lines (the roster row, the focal-section lists, the method caveats) and its Kanade recommendation passage (lines 400–416).
  - Its tier label (FULL_MODEL, agreeing with method Tier A) is the census author's own and does not decide §6.
  - The census author states that they did not source-read Kanade's decisive scenes.
  - One load-bearing census pointer was verified in source: V11/S03/P1115-1137, now OCC-KANADE-089.
- **Baseline, read-only, under `series/sound-euphonium/`:**
  - `00 Frameworks and Methods/HIBIKE_CHARACTER_MODELING_METHOD.md`: §1–5.1 and §9–17.
  - `02 Sequential Readings/`: Kanade passages of the V08 deep reading (lines near 208, 358, 414), V11 (Kanade lines and claim table), V12 (lines 185–195) and V14 (lines near 127, 143, 422).
  - `03 Longitudinal Ledgers/`: the Kanade sections of the six mutable ledgers named in the brief, plus the opening lines of their V08–V14 sections, for format.
  - `CURRENT_STATE_AND_CORPUS_MAP.md`: Kanade grep lines only.
- **Baseline not opened:**
  - all character monographs (no Kanade monograph exists; the Kumiko, Reina, Shuuichi and Asuka monographs were not needed);
  - `08 Audits and Manifests/HIBIKE_MACRP_2026-12-A/` (avoided for independence);
  - locator indexes.

### 1.4 Source ranges actually displayed (verification windows)
The reading was targeted. Each range was opened to check a contested claim, a load-bearing locator, a correction or a disagreement. Counts are displayed paragraphs from my read log, a copy of which is kept at `_scratch/INT-KANADE/int_kanade_readlog.tsv`. Overlaps were negligible.

| Volume | Ranges displayed | Share of volume |
|---|---|---|
| V08 (3,308) | S02 P0466-0484; S03 P0117-0131, P0162-0169, P0686-0719, P0876-0912; S04 P0674-0697, P0958-0966, P0984-0988, P1028-1046, P1057-1068, P1186-1196, P1203-1211, P1214-1284. Also a non-display keyword check of S02 P0506-0536 for Kanade/Mirei/seniority terms (no text shown; no hits). | 273 ≈ 8.3% |
| V09 (3,213) | S02 P0005-0012; S03 P0063-0076; S04 P0061-0062, P1216-1217, P1420-1428, P1484-1494; S05 P0132-0141 | 56 ≈ 1.7% |
| V10 (2,366) | S05 P0001-0004, P0035-0048; S12 P0619-0624, P0745-0769, P0998-1001 | 53 ≈ 2.2% |
| V11 (3,495) | S02 P0800-0834; S03 P0243-0250, P1115-1137 (after A2); S04 P0560-0568, P0768-0775 | 83 ≈ 2.4% |
| V12 (3,315) | S02 P0341-0349; S03 P0403-0415, P0458-0466, P0554-0590, P1012-1025, P1211-1236; S04 P0396-0448, P0864-0869, P1091-1097, P1134-1138, P1212-1217 | 185 ≈ 5.6% |
| V14 (2,166) | S01 P0001-0023; S06 P0001-0008, P0014-0104; S10 P0001-0087; S12 P0040-0052; S13 P0074-0088; S14 P0268-0280, P0536-0568; S15 P0066-0090 | 308 ≈ **14.2%** |
| V01–V07, V13 | none (all three specialists report no Kanade occurrence) | 0% |

**Bound statement (truthful).**
- V14 exceeds the W2 ~10% bound (14.2%). The cause: I read the decisive Kanade-focalized scenes V14/S06 and S10 almost whole. They carry the contested ordering, motive and concession questions, and the three specialists disagreed on them.
- Once I noticed the overrun, I opened no further V14 range.
- All other volumes are under the bound.

**Amendment A4 (minimal verification reading).**
- A4 reached me after all my source reading and the monograph draft were finished, while I was writing the ledger change set. I read `packets/AMENDMENT_A4.md` and verified its SHA-256 (f4c38a14…4fb8).
- My session's tool record shows my last source display was V11/S03/P1115-1137, at about 00:57 local time. That is before A4's start (~01:20). I displayed no source paragraph after receiving A4.
- No check was abandoned because of A4. The items marked "S" (specialist-only) in §2 and §3 were already limits before A4 and remain limits. Under A4 any future check of them must use the located paragraph with at most about five paragraphs of context on each side.

### 1.5 Findings and drafts seen
- The three Kanade finding records in full.
- Grep-matching Kanade passages from five other finding records (§1.3).
- The roster census `findings/S-RC.md`, partially, after A2 (§1.3).
- No drafts by other participants.

### 1.6 Probe material seen
- None. I never opened `probes_custody/` or `coordinator/`.

### 1.7 Auto-loaded instructions observed
- Workspace `AGENTS.md` (workspace layout and git-boundary rules).
- A user auto-memory index listing unrelated topics.
- An environment git-status snapshot of an unrelated repository branch.
- A commit-attribution reminder.
- The context-compaction summary of my own work.
- The coordinator's notices of amendments A2, A3 and A4.
- None of these supplied character content. I ran no git.

### 1.8 Latent-knowledge statement
- I recognize the series and have general background familiarity with it and its adaptations. Latent knowledge: RECOGNIZED; its influence on where I looked CANNOT_BE_EXCLUDED.
- No recalled detail is used as evidence. Every claim in these drafts rests on a V01–V14 locator that I or a named specialist displayed.
- Where a prior expectation existed, I tested it against the source. Examples: Kansai density toward seniors; Kanade as a third-year in V14/S01.

### 1.9 Observed model/effort settings
- The runtime reports a model identifier. Under W2 §4 (never name a model or AI system in a draft) it is withheld from this draft and reported to the principal in the reply.
- Effort: UNKNOWN (not exposed as a named setting).

## 2. Occurrence register

Each row is one distinct occurrence (a scene or a tightly bound exchange). A re-presentation (a retelling, a recollection, or a later reference to an earlier event) is linked to its original and never counted as independent support. "Check": V = I verified it in source; S = specialist-inspected only.

### 2.1 Kanade's first year (V08–V10; Kumiko's second year)

| ID | Locator (cue) | Foc. | Situation | Maps (specialist IDs; baseline) | Re-presentations / links | Check |
|---|---|---|---|---|---|---|
| OCC-KANADE-001 | V08/S02/P0466-0484 (自分だけが知ってる P0482) | K | First meeting with Kumiko. Kanade knows Kitauji's nationals performance (DVD) and the silver-euphonium senior. Names euphonium's obscurity as its appeal. | REL-KK-01; PSY §3.1 entry; VOX §3.16; V08 reading line 358 (cites S02/P0650-P0710) | Repeated as a claim at V12/S03/P0572 (re-presentation) | V |
| OCC-KANADE-002 | V08/S02/P0686-0707 (月永君) | K | Needles Motomu with a stressed surname. Midori mediates; switch to 求君 (P0700). Kumiko senses 慇懃無礼 (P0701). | PSY §3.5–3.6; VOX §3.3; REL §3.6 | — | S |
| OCC-KANADE-003 | V08/S02/P0756-0761 | K | Trusts Kumiko's instrument advice; chooses a horn like Kumiko's. | PSY §3.7; VOX §3.16 | — | S |
| OCC-KANADE-004 | V08/S02/P0776-0794 (飼い猫 P0778) | K | Midori's animal typology of Kanade. Kanade laughs at Midori's comparisons. | VOX §3.15; REL §3.6 | V11/S03/P0532 (asks for a sequel; separate occurrence) | S |
| OCC-KANADE-005 | V08/S03/P0117-0131 (P0122-0123) | K | Kanade takes over and reframes Mirei's question on whether non-ability factors affect selection. Kumiko theorizes a protective motive (P0131). | PSY-M1 valid_from; REL §3.5; V08 reading line 208 and institutional ledger V08 "Procedural legitimacy" (both cite S02/P0506-P0536) | Mirei-question takeover repeated at V11/S04/P0027-0039 (REL; separate occurrence, S) | V |
| OCC-KANADE-006 | V08/S03/P0162-0169 (鈍感ではない P0167) | K | Self-stated rule: no casual speech with people she is not close to; keigo to elders taught from childhood. Kumiko sees a boundary line (P0169). | PSY identity claim; VOX §3.3 rule; VOX-M1 | — | V |
| OCC-KANADE-007 | V08/S03/P0320-0368 | K | Rumour accuracy; "many friends, tight lips" (P0348); brokers Kumiko's labour (P0361-0364). | PSY §3.3; VOX §3.16; REL §3.1a | — | S |
| OCC-KANADE-008 | V08/S03/P0522-0539 | K | Casual speech with Mirei (one Kansai turn, P0526) and with Satsuki by agreement (P0537). | VOX §3.6; REL §3.5–3.6 | — | S |
| OCC-KANADE-009 | V08/S03/P0652-0666 | K | Corrects Natsuki's rushing without deference (Kumiko's reading). | PSY §3.5 | — | S |
| OCC-KANADE-010 | V08/S03/P0686-0719 (くみこせんぱい P0697; お心が広い P0716) | K | Proximity and touch test on Kumiko. The address switch to 久美子先輩 comes at P0697, **before** the forced-choice question (P0701). Kumiko refuses the choice (P0708-0710). Kanade concedes (P0713) and ends with ironic さすが. | PSY §3.1 exit, §3.5, PSY-M3; VOX §3.3, VOX-M2, §3.7; REL-KK-02, BK-05; voice ledger V08 "diagnostic test" (S03/P0690-P0720); behaviour ledger V08 (P0690-P0704) | — | V |
| OCC-KANADE-011 | V08/S03/P0768-0800 (美玲のほうが好き P0780) | K | Comforts Mirei with touch and a ventriloquized grievance; offers to be on her side (P0784). | PSY row 11 (core range); REL §3.5; VOX §3.17; V08 reading line 414 (P0810-P0848) | Kumiko's projection reading at P0897 (inside OCC-012) | S |
| OCC-KANADE-012 | V08/S03/P0876-0912 (頑張るってなんですか P0894) | K | Middle-school disclosure. She expected Kumiko to smooth things over (P0879). "No need to fit the other person" (P0883). In her second middle-school year a visibly hard-working, less efficient player was chosen over her (P0887-0891). Stamping, trembling fist (P0892-0893). Retracts (P0899). Says もういいです, with 慰めは supplied by Kumiko (P0909). Sulks (P0910). Refuses みっちゃん (P0911). | PSY-W1, F1, E3, §3.5; VOX §3.7, §3.17; REL-KK-03; character ledger KANADE@V08 (S03/P0876-P0912) | Re-presented in her stairwell account (OCC-025) | V |
| OCC-KANADE-013 | V08/S03/P1047-1052 (馴れ合い) | K | Jab at the band's closeness (Satsuki present). | VOX §3.9; REL §3.6 | — | S |
| OCC-KANADE-014 | V08/S04/P0111-0118 (策士; 性分でして P0117) | K | Ironic jab at Natsuki; a character-framed apology. | PSY §3.5; VOX §3.10 | — | S |
| OCC-KANADE-015 | V08/S04/P0600-0609 | K | Kumiko hears unsmooth legato (P0600) and a precise fast passage (P0609). | PSY §3.7, row 8 | — | S |
| OCC-KANADE-016 | V08/S04/P0632-0657 (口だけ敬語 P0640) | K | Ririka scene: a polite turn to Kumiko with a Kansai aside to Ririka (P0638); a frown at Ririka's hug (P0639); Ririka calls her keigo mockery (P0640); いちばん banter (P0654-0657). | VOX §3.7, NM-14, VOX-M1; REL §3.4 | — | S |
| OCC-KANADE-017 | V08/S04/P0674-0697 (P0677; P0690) | K | Ririka probes Kanade about Natsuki. Contempt outburst about a senior there is no need to mind (P0677). Kumiko reads her as believing she controls her feelings (P0678). When Reina appears, the narration states that Kanade switches to the perfect-kouhai surface (P0690). The greeting at P0691 has no speaker tag. | REL-KN-01; PSY §3.2; VOX baseline row 2; V08 reading §21 and claim ledger #26 (S04/P0689-0690) | — | V |
| OCC-KANADE-018 | V08/S04/P0958-0966 (P0963) | K | Kanade overhears Natsuki's private grief and flees. | PSY §5 (mixed motive) | — | V |
| OCC-KANADE-019 | V08/S04/P0984-0988 (P0986) | K | Kanade stops and stiffens when Natsuki is mentioned. | PSY §5; VOX §3.17 | — | V |
| OCC-KANADE-020 | V08/S04/P1028-1046 (後輩に聞くなんて P1045) | K | Restaurant. Outraged that Natsuki asked her to teach a passage (P1039). A senior seeking a junior's instruction is strange. **Own norm:** she could never ask a junior (P1045). | REL-BK-12, §3.2; S-PSY-NATSUKI (lines 272, 549) | Inverted by OCC-038 | V |
| OCC-KANADE-021 | V08/S04/P1057-1068 (甘い P1065) | K | Kumiko asks whether she cannot dislike Natsuki (P1057). Kumiko infers she is trying to hate (P1061) and calls her selfish act 甘い (P1065). | PSY §5; REL-KK-04 | — | V |
| OCC-KANADE-022 | V08/S04/P1075-1114 | K | 中川先輩 noted as unchanged (P1075). Counter-reads Kumiko (P1081). Parfait "revenge" and food sharing (P1085-1102). 冗談ですよ (P1094). わかってますよ (P1114). | REL-KK-04; VOX §3.10, §3.16 | — | S |
| OCC-KANADE-023 | V08/S04/P1133-1142 | K | Before her audition: pale lips; sits three seats away; instrument on the floor. | VOX §3.17 | — | S |
| OCC-KANADE-024 | V08/S04/P1184-1211 (P1194; P1203-1204) | K | Deliberate audition misses. Natsuki hauls her before Taki. Polite anger: 「何勝手なこと…ですかっ」 (P1194). Exchange about responsibility (P1203-1204). | PSY-M2; VOX §5; REL §3.2; character, music and behaviour ledgers V08 (S04/P1141-P1213); S-REL-YUUKO-NATSUKI #19 | — | V |
| OCC-KANADE-025 | V08/S04/P1214-1254 (身を守るため P1248) | K | Stairwell. Pinned to the wall (P1215). "I dislike her even now" (P1221). Natsuki's theory that Kanade spared her (P1227), then her threat to withdraw (P1229-1231). Slip 私はなんのために (P1237). 三年生だからです (P1244). Weak senior a sin (P1246). Fear of enemies, and an explicit denial: not for your sake, to protect myself (P1248). Artificial sweetness in her voice (narration, P1250). 頑張るって (P1251). Nobody wants me (P1253). The unvoiced 私は間違っていない (P1254). | PSY-W2, F1, M2, §5; VOX §3.4, §3.7, NM-3; REL §3.2; character ledger KANADE@V08; voice ledger V08 "threat/collapse" | Recalled by Kumiko at V12/S04/P0355 (re-presentation) | V |
| OCC-KANADE-026 | V08/S04/P1255-1284 (頑張ってるよ P1268) | K | Kumiko's wrist grip. 甘い (P1257). なぜです (P1258). Kumiko's villain-role reading (P1261) and Kanade's broken denial (P1262). "This is not middle school" (P1263). Specific recognition (P1268). Tears and clinging (P1269-1271). 何するんですか (P1274). Forehead flick (P1275). なんなんです！ (P1276). Teasing demand (P1277). すみませんでした (P1279). First 夏紀先輩, inside a complaint (P1281). | PSY-M3, §3.5; VOX §3.7; REL-KK-05, KN-02; relationship ledger KUMIKO_KANADE@V08; character ledger "Repair" row | — | V |
| OCC-KANADE-027 | V08/S04/P1331-1340 (P1340) | K | All three euphoniums make A. Relief rendered as an exhalation that Kumiko reads as genuine. | PSY §3.8; VOX §5 | — | S |
| OCC-KANADE-028 | V09/S02/P0005-0012 (唇を締めすぎ P0005) | K | Kanade corrects Natsuki's embouchure and breath support. 「はい、は一回です」 (P0010). Narration: the two now get on well (P0012). | PSY §3.7; REL §3.2; S-PSY-NATSUKI line 272; S-VOX-NATSUKI line 237 | — | V |
| OCC-KANADE-029 | V09/S02/P0064 | K | Natsuki seeks Kanade's help, never the reverse. | PSY §3.7 [C] | — | S |
| OCC-KANADE-030 | V09/S03/P0063-0076 (梨々花やし P0075) | K | Pulls Ririka away by the collar. Self-aware teasing (P0073). いちばん banter in Kansai (P0075). | REL §3.4, BK-14; VOX §3.6, §3.15 | — | V |
| OCC-KANADE-031 | V09/S04/P0023-0062 | K | Impression of Natsuki's teaching (P0053), heard as mimicry (P0055). Mock threat 表出る (P0057). 緑先輩 in a Kanade line (P0062, attribution per VOX). | PSY §3.7; VOX §3.6, §3.13; S-PSY-NATSUKI line 302 | — | S (P0061-0062 V) |
| OCC-KANADE-032 | V09/S04/P0386-0415 | K | Patron analysis (Medici, Ludwig II). Hazuki calls it overthinking. | PSY §3.3; VOX §3.8; REL §3.6 | — | S |
| OCC-KANADE-033 | V09/S04/P0907-0926 | K | Ironic challenge to Vice-President Natsuki on next year's officer capacity. Cites Rikka's three-office model, researched earlier. | PSY §3.3; REL-KN-03, M-K8 | — | S |
| OCC-KANADE-034 | V09/S04/P0999-1022 (事実ですから P1021) | K | Teases Yume as "comrades' communication". Self-praise bit. | PSY-M7; VOX §3.15 | Same frame with Yume at V12/S02/P0237-0242 (separate occurrence, S) | S |
| OCC-KANADE-035 | V09/S04/P1216-1217 (川島先輩 P1217) | K | Calls Midori 川島先輩 after the 緑先輩 of P0062. Midori address alternates within one section. | VOX §3.3 (lists both); REL §3.6 | — | V |
| OCC-KANADE-036 | V09/S04/P1420-1428 (P1425) | K | Backstage at Kansai. Natsuki ruffles her hair and thanks the juniors. Kanade covers her mouth; her eyes waver. Fist bump. | REL-KN-04, BK-09; S-PSY-NATSUKI line 177; S-VOX-NATSUKI line 514 | — | V |
| OCC-KANADE-037 | V09/S04/P1484-1494 (ここで終わり P1491-1492) | K | After the Kansai "dud gold": shoulders curled; 「……せんぱい」; visible loss. | PSY §3.8; VOX §3.6 (attribution "probable") | — | V (attribution strong) |
| OCC-KANADE-038 | V09/S05/P0132-0141 (せんぱぁい P0134) | K | Sleeve-tug; asks Natsuki to teach her. Natsuki says there is nothing to teach and asks for help instead; Kanade helps, not displeased (P0140). | REL-KN-05, BK-12; PSY §5 (open); S-PSY-NATSUKI line 302 | Inversion of OCC-020 | V |
| OCC-KANADE-039 | V10/S02/P0062-0095 | Ha | Peers discuss Kanade as very guarded and clever (P0068, P0082). | PSY §5; VOX §3.16 | — | S |
| OCC-KANADE-040 | V10/S05/P0001-0063 | Ka | At Ririka's home. Knows she is cute (P0002). Skirt bought by her mother; father drives her (P0001-0004). Baking led by Ririka (P0009-0010). Dry deflection (P0013). Craving for tropézienne (P0035). Values Ririka's self-aware use of herself (P0037-0038). Assistant routine and a planned low-effort "very important" contribution (P0041-0048). 上質な時間 (P0061). | PSY §3.3, §3.9; VOX §3.12, §3.15–3.16; REL-M-K11; behaviour ledger V10 "Cooks…" | — | V (P0001-0004, P0035-0048); rest S |
| OCC-KANADE-041 | V10/S09/P0014-0017 | Mi | Twin tails at Satsuki's suggestion. | VOX §3.16 | — | S |
| OCC-KANADE-042 | V10/S12/P0151-0216, P0274-0282 | K | Organizes an elite ensemble-contest group, recruiting Mirei. Clings to Kumiko's arm with Ririka present (P0160). "A little lonely?" (P0211). | PSY §3.7; VOX §3.16; REL-M-K3 | — | S |
| OCC-KANADE-043 | V10/S12/P0619-0624 (P0622) | K | Kumiko privately rates herself technically above Kanade. | PSY §3.7; REL §3.1a | — | V |
| OCC-KANADE-044 | V10/S12/P0745-0769 (P0760; P0768) | K | Visits retired Natsuki and hides behind Kumiko. **She herself** had her fringe cut 5 mm; Natsuki cannot tell (P0760). Kumiko infers she wanted Natsuki's attention (P0762). Ironic さすが…お心が広い (P0768), with a 慇懃 tone (P0769). | PSY §3.9; VOX §3.7, §3.15–3.16; REL-KN-06 | — | V |
| OCC-KANADE-045 | V10/S12/P0985-1001 (P0999-1000) | K | Ensemble contest. Insight on the free piece. 「私はいつでも優しいですけど」 (P0999). Her snort reminds Kumiko of Natsuki (P1000). | PSY §3.7; VOX §3.17; S-VOX-NATSUKI line 494 | — | V (P0998-1001); rest S |

### 2.2 Kanade's second year to the Kansai audition (V11; V14/S01–S02 in-time)

| ID | Locator (cue) | Foc. | Situation | Maps | Re-presentations / links | Check |
|---|---|---|---|---|---|---|
| OCC-KANADE-046 | V11/S02/P0272-0282 (二人だけでも P0272) | K | "Two euphoniums would be fine", said before Mayu joins. Arm hug. Kumiko reads a childish core (P0282). | REL-KK-06; VOX §3.15 | — | S |
| OCC-KANADE-047 | V11/S02/P0800-0834 (黒江先輩とお呼びしても？ P0811) | K | **Day 0** of Mayu contact, right after the meeting at which the first-years join (P0810). Kumiko: 先制パンチ (P0807). Kanade proposes the surname address herself (P0811). Self-introduction as a second-year (P0813). Curtsy (P0814). Probing questions (P0818-0832). | VOX §3.3, VOX-M2; REL-KM-01; PSY §3.5 | — | V |
| OCC-KANADE-048 | V14/S01/P0001-0023 (上位互換 P0020) | Ka | **Day +1** (the day after the first-years joined, P0004). Rain and humidity spoiling her hair (P0001-0003). Information is a weapon (P0011). She does not want to know about Mayu (P0013). Her past slight of Natsuki was about weak playing (P0014). She is a second-year (P0014). Heard Mayu play after school (P0015). Mayu is 格上 (P0016). Seniors outplaying juniors is good (P0017). Mayu as an upward-compatible replacement for Kumiko (P0019-0020). | PSY §3.1, F2, §3.3; VOX-M6, §3.12; REL-KM-01, KN-08; V14 reading lines 127 and 143; behaviour ledger V14; character ledger KANADE@V14 | — | V |
| OCC-KANADE-049 | V11/S03/P0227-0250 (P0247-0248) | K | Mayu says Kanade likes Kumiko (P0232). Inversion tease (P0233). Refuses Mayu's given-name invitation, hiding behind Kumiko (P0244-0248). Kumiko's theory: given name = respect for ability (P0249-0250). | VOX §3.3; REL §3.3; PSY §3.5 | — | V (P0243-0250) |
| OCC-KANADE-050 | V11/S03/P0828-0840 | K | Challenges "only a club"; "pay no mind to a junior's words". Mayu calls her grown-up (P0840). | PSY §3.5; S-PSY-MAYU (P0830-0838); S-VOX-MAYU line 376 | — | S |
| OCC-KANADE-051 | V11/S03/P1100-1113 | K | "I like the current you too" to Kumiko (P1100-1107). Mouth twitch and trembling fingers after Mayu plays (P1111-1113). | REL-KK-07; PSY §3.8; VOX §3.17; behaviour ledger V11 row | — | S |
| OCC-KANADE-089 | V11/S03/P1115-1137 (運命に逆らわない P1125) | K | Rikka's waiting area. Kanade relays a friend's report that Kumiko and Rikka's president Azusa are close (P1120). Ironic さすが…素敵です at Kumiko drifting into the presidency (P1125), then "no, I'm praising you" with うふふ (P1127-1128). Relays Azusa's reputed charisma (P1129-1131). Asks about Azusa's future career (P1133). "So the gap is what matters" (P1136). | S-RC (V11/S03 Azusa row); VOX §3.7 formula (not cited there) | — | V |
| OCC-KANADE-052 | V11/S04/P0083-0099 | K | Presses Mayu not to withdraw (P0085-0086). | PSY-M6 | — | S |
| OCC-KANADE-053 | V11/S04/P0546-0568 (本気でいきましょう) | K | Kumiko corrects Kanade's triplet (P0547-0552). サスガ部長 (P0558). A self-referential joke about her own V08 sandbagging (P0565). Pledge and handshake with Mayu (P0564-0568). | PSY §3.6–3.8, PSY-M6; VOX §3.7, §3.15; REL §3.3; music ledger V11 (S04/P0546-P0558) | — | V (P0560-0568); rest S |
| OCC-KANADE-054 | V11/S04/P0698-0702 | K | Selected for A at Kyoto. | PSY §3.7 | — | S |
| OCC-KANADE-055 | V11/S04/P0765-0775 (温情？ P0771; 素敵な性格 P0773) | K | Congratulates Kumiko (P0765). Kanade had expected not to make A (P0769). Mayu says she dislikes seeing a hard worker go unrewarded (P0770). Kanade: 温情？ (P0771), then ironic praise (P0773). Cold glance at vagueness (P0775). | PSY §3.5, row 12; VOX baseline row 6; REL §3.3; V11 reading claim table V11-058 (S04/P0500-P0565) | — | V |
| OCC-KANADE-056 | V14/S02/P0017-0066 | Mi | Party: proposes a cracker party (P0017). Bakes often with Ririka in her own kitchen (P0029-0030). Deflects a question about her home to Midori's house (P0034-0036). Saccharine さすが黒江先輩 (P0061). Calls plain octopus おもしろみがない (P0066). | VOX §3.16; REL §3.4–3.6; PSY §3.9 | — | S |

### 2.3 Kansai audition to Nationals (V12; V14/S06 and S10 flashback in-time)

| ID | Locator (cue) | Foc. | Situation | Maps | Re-presentations / links | Check |
|---|---|---|---|---|---|---|
| OCC-KANADE-057 | V12/S02/P0146-0149 (音が汚すぎます) | K | Blunt correction of Suzume, which Mirei reframes. | PSY §3.7; VOX §5 | — | S |
| OCC-KANADE-058 | V12/S02/P0341-0349 (P0344; P0349) | K | Graduated Natsuki visits and pushes ice cream on a "dieting" Kanade. 若者はたんと食え (P0345-0346). Natsuki: you're glad of the attention (P0349). Kanade denies it and turns away. | REL-KN-07; VOX §3.15–3.16; PSY §3.9; S-VOX-NATSUKI lines 238, 345 | — | V |
| OCC-KANADE-059 | V12/S02/P0523 | K | Inverted retraction: no need to make it a joke (Kumiko should stay president). | VOX §3.10; REL §1 | — | S |
| OCC-KANADE-060 | V12/S03/P0367-0379 (貧乏くじ P0373) | K | Warns Kumiko against taking on others' troubles. Juniors fear Kanade (P0379). | REL-KK-08; VOX §3.15 | Precursor of OCC-085 | S |
| OCC-KANADE-061 | V12/S03/P0403-0415 (P0411) | K | Kansai audition results: Kanade not A. Expressionless stare at Taki. | PSY §3.1, §3.7; VOX-M7 | Same day as OCC-075–077 | V |
| OCC-KANADE-062 | V12/S03/P0458-0466 (わかってましたから P0464) | K | Kumiko feels a senior's duty to speak (P0462). Kanade pre-empts consolation. | PSY-M5; VOX-M7; REL-KK-09, M-K2, BK-06 | — | V |
| OCC-KANADE-063 | V12/S03/P0554-0590 (好みの違い程度 P0582) | K | Bench talk, before dinner on results day. Taki is at fault (P0557); his criteria waver (P0560); pandering to the contest, reworded (P0562-0564). Endorses having two euphoniums in the band, a configuration that excludes her (P0566). Quotes Kumiko's words back (P0568). Asuka above Kumiko (P0572). Tuba change attributed to structure (P0574). Kumiko and Mayu differ only in taste, so the president who serves the club should play, and the club would cohere better (P0582). Asks whether Taki favoured a third-year (P0584). Factions; 盲信; thinking must not be outsourced (P0588). | PSY-M1, §3.4, §3.6–3.7; VOX §3.8–3.9; REL-KK-10, M-K1, BK-03, BK-15 | Same-day private appraisal at OCC-076 (cross-focalization, independent) | V |
| OCC-KANADE-064 | V12/S03/P1012-1025 (衝突の許されない P1018) | K | Morning practice. Infers the Kumiko–Reina quarrel. Quarrelling as healthy; relations that forbid collision are warped (P1016-1018). Enjoys watching Kumiko worry (P1021). Less time together since the audition (P1025). | PSY §3.5, row 6; REL-KK-11, M-K8 | Echoed at OCC-085 (P0560) | V |
| OCC-KANADE-065 | V12/S03/P1211-1236 (嘘が上手 P1230) | K | Accuses Kumiko of 熱視線 toward Mayu (P1213). Better still if Kumiko had the soli (P1217). Stop playing the good person (P1222). Likes every Kumiko (P1224). Kumiko pushes her arm back (P1225). 味方 (P1227). Kumiko: I have no enemies (P1228). Kanade's smile vanishes: "you've become a good liar" (P1229-1230). Closes in for the photo before Mayu can be invited (P1235). 笑ってください (P1236). | REL-KK-12, BK-07, BK-10, M-K3; PSY-E4; VOX §3.10, §3.17 | — | V |
| OCC-KANADE-066 | V12/S04/P0169-0170 | K | Openly amused at Motomu crying; Kumiko rebukes her. | REL §3.6; VOX §5 | — | S |
| OCC-KANADE-067 | V12/S04/P0396-0448 (乗っ取 P0440; 目が曇 P0447) | K | Behind the gym. Has tailed Mayu (P0398-0399). Questions Kumiko's 深入り. Detached about her own seat (P0410). Kumiko should be angry (P0414-0417). Tears of anger: 侮辱/愚弄 (P0419-0420). Kumiko reads 同族嫌悪 (P0421). 黙秘権 (P0425). Half her reason concerns Kumiko. Dislike is not non-recognition; Mayu is better; shock but no complaint (P0431-0433). Kumiko confirms the criticism targeted Taki (P0434). 恐怖 (P0436). Feared Mayu would take over Kumiko's place (P0440). Kumiko recognizes her own hidden hostility (P0441). "Saved" by the merit rule (P0443-0445). Cannot tell whether affection clouds her judgement (P0447). | PSY-W3, F2, E4, PSY-M4, §3.6, row 13; VOX §3.7, §3.10, row 12; REL-KK-13, KM-02, BK-02, BK-10; V12 reading line 191 (S04/P0711-P0715) | Kumiko's recollection of OCC-025 at P0355 (re-presentation) | V |
| OCC-KANADE-068 | V12/S04/P0828-0837 (P0835) | K | Mayu asks whether her presence pleases both. Kanade: Kumiko would be pleased (answering for Kumiko). Arm hug in the photo (P0837). | REL-KM-05, M-K3 | — | S |
| OCC-KANADE-069 | V12/S04/P0864-0869 (P0868) | K | Nationals audition list: Kanade unselected again. Her face is unchanged, staring at Taki. Kumiko looks away to spare her. | PSY-M5; VOX-M7; REL-KK-14 | Kanade's later private regret (OCC-078) corroborates in part | V |
| OCC-KANADE-070 | V12/S04/P0947-0964 (P0951) | K | Reveals she knew the title of Kumiko's notebook song from seeing it while Kumiko slept. Defers the theme-song decision to Kumiko (P0960). | REL-KK-15, KM-05 | — | S |
| OCC-KANADE-071 | V12/S04/P1083-1097 (隣に私がいなくて P1094) | K | Treats Kaho as a "toy". Practised selfie wink (P1092). Photo note in Kanade's handwriting (P1094; who drew the animals is not stated). 「お守り代わりに」 (P1096). | VOX §3.11, §3.15; REL-KK-16 | — | V (P1091-1097) |
| OCC-KANADE-072 | V12/S04/P1134-1138 (百パーセント P1137) | K | Takes Kumiko's hand before the performance; asks to see Kitauji's hundred percent. | VOX-M5 override; REL-KK-16 | — | V |
| OCC-KANADE-073 | V12/S04/P1212-1217 (らしい P1215) | K | Ririka's hearsay: Kanade silently shook Mayu's hand on gold day. | S-PSY-MAYU (UNRESOLVED_CONFLICT) | Conflicts with the depiction at OCC-080 | V |
| OCC-KANADE-074 | V12/S03/P0535-0553 (冗談ですので P0545) | K | Opening of the bench talk: joke-retraction; frilled parasol (P0546-0548). | VOX §3.10, §3.16 | Same scene as OCC-063 | S |
| OCC-KANADE-075 | V14/S06/P0001-0036 (よろしい P0031) | Ka | Camp, night of the Kansai results day (P0008, P0022). Ririka nestles (P0030). Office ambivalence: avoids posts, but would be pleased to be asked; who values her present self? (P0018-0022). Declines comfort (P0031). Had been prepared since spring (P0034). | PSY-W2, M5, M9; VOX §3.12; REL §3.4, BK-06 | Same day as OCC-061–063 | V |
| OCC-KANADE-076 | V14/S06/P0037-0064 (つまらない P0048) | Ka | Mock-formal exchange with Ririka (P0041-0042). Kumiko absent with Reina, so the evening goes flat (P0048). Avoids crowds (P0049-0050). Kumiko and Mayu hard to tell apart (P0052). Presses her temple (P0053). Mayu sits close: closing distance herself is fun, being closed upon is not (P0056-0063). | PSY §3.2, PSY-M7; VOX §3.12, NM-14, VOX-M4; REL-KK-17, BK-04; behaviour ledger V14 | Independent private corroboration of OCC-063 (P0582) | V |
| OCC-KANADE-077 | V14/S06/P0065-0104 (下手に出てる P0075) | Ka | Night walk with Mayu. Mayu asks what Kanade thinks of her (P0071) and offers to change (P0074). Kanade reads silent pressure (P0075) and advises her to stay as she is (P0076). Scepticism of universal harmony dates from kindergarten (P0080). Probes Mayu's motive (P0082-0086). Contempt contingent on motive (P0086-0087). 同窓会/ハッピーエンド (P0089-0098). Her value-order model (P0099-0102). 私たち excludes Mayu (P0103-0104). | PSY-E3, §3.10; VOX §3.12, §5; REL-KM-03; relationship ledger V14 (S06/P0089-P0104) | — | V |
| OCC-KANADE-078 | V14/S10/P0001-0022 (来年こそは P0009) | Ka | Nationals gold day: regret and a concealed fist (P0007-0009). Congratulates Mayu (P0013). Recollection begins: after the national-audition results, before Nationals (P0016, P0020). Models Kumiko as 善良 and 甘い (P0018). Finds Mayu practising alone (P0020). Mayu: no need to ask (P0022). | PSY §3.8; VOX-M7, §3.12; REL-KK-18, M-K2; behaviour ledger V14 (S10/P0003-0009) | Corroborates OCC-069 | V |
| OCC-KANADE-079 | V14/S10/P0023-0062 (非常に頑──いえ P0053) | Ka (recollected) | The pre-Nationals interrogation of Mayu. A right to ask (P0030-0031). Mock tears (P0031). Meritocracy obvious (P0033). Mayu rates Kanade (P0034). 貴方 (P0035). Mayu's question to Kumiko (P0040). なんと素敵な問い (P0041). Mayu braced for irony (P0043). Hard to understand (P0045). A difference in heat (P0048). Self-cut word (P0053). Mayu reveals her intent openly (P0056). Win gold, or Kumiko is not rewarded (P0061-0062). | PSY-E2, §3.5; VOX §3.4, §3.9; REL-KM-04; S-PSY-MAYU chronology note | Recollected within OCC-078's day; sole depiction of this exchange | V |
| OCC-KANADE-080 | V14/S10/P0063-0087 (真由先輩とお呼びしても？ P0085) | Ka | Gold day concession. 強欲/わがまま (P0068-0070). "Did you not come to like me?" (P0072). Mayu kept to herself throughout (P0076). Subdued by the result (P0077). Formal apology framed as closure and ritual (P0078-0081). Strong handshake (P0083-0084). Permission for 真由先輩 (P0085). 私たち now includes Mayu (P0087). | PSY-M3, M6, §3.5; VOX §3.3–3.4, §3.10; REL-KM-04, BK-05; relationship and character ledgers V14 (S10/P0068-P0087) | Later referenced at OCC-083; contrasts with the hearsay OCC-073 | V |

### 2.4 Vice-president to handoff (V14/S12–S15; November of Kanade's second year to March)

| ID | Locator (cue) | Foc. | Situation | Maps | Re-presentations / links | Check |
|---|---|---|---|---|---|---|
| OCC-KANADE-081 | V14/S12/P0040-0052 (梨々花を選ぶんですね P0043) | Ri | Officer appointment. Mock hurt at being passed over (P0043). 冗談 and acceptance of the support role as natural (P0045-0046). "So you think I can't be president?" (P0048); Kumiko denies it (P0049). "If you insist" (P0050); wink (P0051). | PSY-W2, M9; VOX §3.15; REL-KK-19, BK-07, BK-13; institutional ledger V14 | Contrast with OCC-082 (private rationale) | V |
| OCC-KANADE-082 | V14/S13/P0074-0088 (手綱 P0086) | K | Kumiko's private deliberation, Kanade absent. Kanade unsuited to president; works from behind others (P0076). Reina favours Kanade for her skill (P0078-0081). Only Ririka can hold her reins (P0086). | PSY-M9; REL-KK-19, BK-13; institutional ledger V14 | — | V |
| OCC-KANADE-083 | V14/S14/P0268-0280 (前からですよ P0271-0272) | K | Kumiko notices 真由先輩 for the first time; Kanade says it is "from before". Dislikes parades for the tanning; Kitauji's strength is seated performance (P0279). | VOX §3.3, §3.16; REL-KK-21, BK-05 | References OCC-080 | V |
| OCC-KANADE-084 | V14/S14/P0338-0340, P0447 | K | Reputed competent VP (P0340). Mirei's cute side is for intimates only (P0339). Midori's hearsay that Kanade pushed Motomu into the colour-guard lead (P0447). | PSY §3.7; REL §3.5–3.6 | — | S |
| OCC-KANADE-085 | V14/S14/P0513-0568 (右腕 P0563) | K | Appears beside Kumiko (P0515). Refuses Kumiko's offer to intervene: successors must be relied on (P0537-0552). Ririka is too kind, like Kumiko (P0547). Upper arm against hers (P0549). Kumiko over-carried as president (P0552). Collision is healthier (P0560). Ririka's right arm (P0563). Kumiko's 好きだな brings a blush and a self-praise cover (P0565-0568). | PSY-E5, M8, M9; VOX §3.13, §3.15; REL-KK-20, BK-07, M-K8; character ledger KANADE@V14; relationship ledger | — | V (P0536-0568); P0513-0535 S |
| OCC-KANADE-086 | V14/S14/P0630-0641 | K | The successor conflict is resolved by Ririka's outburst, not Kanade's method. Shopping-trip hearsay (P0637-0639). | PSY-M8; VOX §3.16 | — | S |
| OCC-KANADE-087 | V14/S15/P0001-0065 | Ka | Okinawa, after Kumiko's graduation. Matching muumuu (P0007). Relief in Kansai to Ririka (P0010). "Excellent VP" banter (P0022-0024). Leans on Ririka (P0026). Watches fireworks away from the crowd (P0034-0035). Teases Kumiko (P0039). | VOX §3.6, §3.15–3.17; REL §3.4, KK-22 | — | S |
| OCC-KANADE-088 | V14/S15/P0066-0090 (もちろんです P0088) | Ka | Ririka fastens her necklace (P0066). 私はなんでも似合いますから (P0068). Frustrated and pleased at Kumiko's composure (P0070). 寂しいんでしょ: cheeks heat, deflects (P0077-0079). 北宇治を頼んだよ (P0085). Equal eye level (P0087). Answers without teasing; shared 寂寥 (P0088-0089). | PSY §3.9; VOX §3.12, VOX-M5; REL-KK-22, BK-08, BK-09; voice ledger V14; character ledger KANADE@V14 | — | V |

**Counting notes.**
- The V14/S10 interrogation (OCC-079) is the only depiction of that exchange and counts once. The gold-day scene (OCC-080) is a separate occurrence.
- V12/S04/P0355 and V12/S03/P0572 are re-presentations and are not counted.
- V12/S04/P1215 (OCC-073) is hearsay about the gold-day handshake. It is not evidence of Kanade's conduct and counts only as Ririka's report.
- OCC-063 and OCC-076 are independent: the same day, different focalizers, and Kumiko never learns the second.

## 3. Reconciliation register

Column key:
- **Insp.** = whether the finder inspected the source, per its Receipt: Y = within its displayed windows.
- **My check** = V verified (result stated), S = not re-checked by me.

| Row | Material finding (specialist IDs) | OCC | Baseline claim / locator | Insp. | My check and result | Disposition | Transition | Affected homes |
|---|---|---|---|---|---|---|---|---|
| R-01 | Story-time state sequence Y1_ENTRY → Y2_VP; V14/S01, S06, S10 are in-time interior (PSY §3.1; REL §3.0, BK-01) | 010, 025–026, 047–048, 061, 075, 078–081, 088 | Character ledger blocks only KANADE@V08–V11, V14 (no V12) | Y (all) | V: dates hold (V14/S01/P0004; S06/P0008, P0022; S10/P0016, P0020) | INCREASED_SPECIFICITY | STRENGTHEN | Monograph §2, §18; CHARACTER_STATE ledger |
| R-02 | V14/S01 is in-time (day after first-years join), and Kanade is a second-year (PSY row 14) | 048 | V14 reading line 127 "third-year psychology"; line 143 `KANADE@EARLY_V14_RETROSPECTIVE` | Y | V: P0004 (昨日…新しい仲間), P0014; V11/S02/P0813 | MATERIAL_CORRECTION (baseline). Also corrects VOX-M6's "no explicit date" | REVISE | Reading erratum E-06; monograph §18 |
| R-03 | Avoidance of Mayu is avoidance of knowing her personally, not of contact (REL-KM-01; VOX-M6; PSY §3.3) | 047, 048, 067, 077 | Behaviour ledger V14 and character ledger KANADE@V14: "deliberate avoidance despite information-seeking habit" | Y | V: probing on day 0 (V11/S02/P0810-0832), non-inquiry on day +1 (V14/S01), tailing in summer (V12/S04/P0398), probing of motive at camp (V14/S06/P0082-0086) | NEW_COUNTEREXAMPLE (qualifies the baseline) | REVISE | Monograph KM-8; BEHAVIOR and CHARACTER_STATE ledgers |
| R-04 | Address switch to 久美子先輩 as a "recognition-gated" upgrade after the test (PSY §3.1 exit, PSY-M3; VOX-M2 "after she passes"; REL-BK-05 "tied to a recognition exchange") | 010 | Voice and behaviour ledgers V08 cite the test (P0690-P0720) without switch timing | Y | V: the syllabified 久美子先輩 (P0697) **precedes** the forced-choice question (P0701) and its outcome (P0708-0713). Gating holds for Natsuki (P1281) and Mayu (V14/S10/P0085), not for Kumiko. | MATERIAL_CORRECTION (to the specialist formulations) | REVISE: "self-timed upgrade; recognition-gated in 2 of 3 senior cases" | Monograph KM-4, §12–13; VOICE ledger |
| R-05 | Full address trajectory: 黄前先輩→久美子先輩; 中川先輩→夏紀先輩; 月永君→求君; 黒江先輩→真由先輩; 前からですよ (VOX row 4; REL §3.1a, §3.2–3.3) | 002, 010, 026, 047, 080, 083 | Readings and ledgers record only 黒江先輩 and 真由先輩 | Y | V for Kumiko, Natsuki, Mayu. **New:** Midori alternates (緑先輩 V09/S04/P0062; 川島先輩 P1217) | NEW_EVIDENCE; NEW_COUNTEREXAMPLE (Midori: not monotonic) | STRENGTHEN, with a transfer limit | VOICE ledger; monograph §13 |
| R-06 | 黒江先輩 is self-proposed as a permission question (VOX row 5) | 047 | Character ledger V11: "maintains Kuroe-senpai … rather than granting immediate intimacy" | Y | V: P0811 | ADDED_CONTEXT | REVISE (wording) | CHARACTER_STATE ledger V11 |
| R-07 | Polite frame persists under hostility; plain forms only inside disclosure (VOX row 1, VOX-M3) | 024–026, 067, 079–080 | Voice ledger V08: "register disintegrates … do not preserve cute-politeness in crisis"; V08 reading §32.2 | Y | V: です/ます at P1194, P1196, P1258, P1274, P1276; plain at P1246, P1253; artificial sweetness narrated right before disclosure (P1250); V12/S04/P0419 polite, P0447 plain | MATERIAL_CORRECTION (narrow) + INDEPENDENT_CONFIRMATION (cuteness drops at disclosure) | REVISE | VOICE ledger; monograph KM-3, NM list |
| R-08 | Reina-switch occurrence rejected (VOX row 2, REJECTED_INFERENCE) | 017 | V08 reading §21 (S04/P0689-0690); claim ledger #26 | Y (VOX did not resolve P0691) | V: P0690 is narration that explicitly states the surface switch when Reina appears. P0691's greeting is unattributed. | Baseline surface claim supported (narrated, [C]-K); VOX's rejection **not adopted**; locator narrowed to P0690 | PRESERVE (claim), with INCREASED_SPECIFICITY (locator) | Reading erratum E-07 (refinement); VOICE ledger note |
| R-09 | Kansai is addressee-indexed (Ririka ≫ Mirei once; never Kumiko or seniors, not even in anger) (VOX §3.6, row 3) | 008, 016, 030, 040, 087 | Voice ledger V08: "casual/dry/teasing with Ririka and Mirei" | Y | V (samples): V09/S03/P0075; polite to Kumiko in the Ririka scene (V08/S04/P0674-0697). Concordance counts not re-run. | INCREASED_SPECIFICITY | STRENGTHEN | VOICE ledger; monograph §12–13 |
| R-10 | Ironic さすが…お心が広い/器が大きい formula, distinct from sincere さすが (VOX §3.7, row 6) | 010, 044, 053, 056, 081, 089 | V11 reading "polite irony as blade" | Y | V: V08/S03/P0716; V10/S12/P0768 (narration flags 慇懃, P0769). **Added** a further instance not in VOX: V11/S03/P1125 (さすが…姿勢が素敵です, followed by "no, I'm praising you"). The rest S. | NEW_EVIDENCE + INDEPENDENT_CONFIRMATION | STRENGTHEN | VOICE ledger; monograph §12 |
| R-11 | 素敵な性格 irony locator (PSY row 12) | 055 | V11 claim table V11-058 (also -143, -096 in part) cites S04/P0500-P0565 | Y | V: the cue is at P0773 | MATERIAL_CORRECTION | REVISE (erratum) | Reading erratum E-04 |
| R-12 | Arrival, Asuka and obscurity locator (PSY row 10; REL-KK-01) | 001 | V08 reading line 358: S02/P0650-P0710 | Y | V: cue at P0482, within P0466-0484 | MATERIAL_CORRECTION | REVISE (erratum) | Reading erratum E-01 |
| R-13 | Seniority question locator (PSY row 9) | 005 | V08 reading line 208 and institutional ledger V08 "Procedural legitimacy": S02/P0506-P0536 | Y (PSY); REL did not read S02/P0506-0536 | V: Kanade's reframe of Mirei's question is at S03/P0117-0131 (P0123). A keyword check of S02/P0506-0536 found no Kanade/Mirei/seniority terms (text not displayed). A different newcomer question there cannot be excluded. | MATERIAL_CORRECTION (for the Kanade/Mirei attribution) | REVISE | Reading erratum E-02; INSTITUTIONAL ledger |
| R-14 | Mirei-intervention core is S03/P0768-0800 (PSY row 11) | 011 | V08 reading line 414: P0810-P0848 | Y | S (outside my windows) | INCREASED_SPECIFICITY | OPEN (verify before patching) | Reading erratum E-03 (candidate) |
| R-15 | Kanade's replacement-fear statement is at V12/S04/P0440 (PSY row 13; REL-KK-13) | 067 | V12 reading line 191: S04/P0711-P0715 (Kumiko's notebook, per both specialists) | Y | V: P0440 | MATERIAL_CORRECTION (locator and speaker) | REVISE | Reading erratum E-05 |
| R-16 | The V12 Kanade arc is absent from the baseline: demotion, "I knew", Taki critique, friction ethic, bias confession, Nationals non-selection, tokens (PSY row 1; VOX rows 11–12; REL §7) | 060–072 | No KANADE@V12; V11-V12 checkpoint 0 hits; V12 reading 5 mentions | Y | V (OCC-061–065, 067, 069, 071–072) | NEW_EVIDENCE | STRENGTHEN (add) | All six ledgers (new V12 entries); monograph §18 |
| R-17 | Merit judgement against her own interest: "endorses two euphoniums **for the soli**" (PSY-M1 adverse; PSY §3.7) | 063 | — | Y | V: P0566 endorses two euphoniums **in the band** (the structure that excludes her), not a two-player soli | MATERIAL_CORRECTION (specialist misreading of the object); the substance holds | REVISE | Monograph KM-1; MUSIC ledger V12 |
| R-18 | Advocacy for Kumiko is a parity claim plus an office tiebreak, not a superiority claim (REL-KK-10, BK-03, M-K1; PSY §3.4) | 063, 067, 076 | Not in the baseline | Y | V: P0582; V14/S06/P0052 (private, same day). **Added:** P0582 also appeals to club cohesion, in tension with her friction ethic (P1016-1018) and her V08 condemnation of non-ability criteria | NEW_EVIDENCE; INDEPENDENT_CONFIRMATION (two inspecting specialists plus cross-focalization); RIVAL_INTERPRETATION (cohesion clause) | STRENGTHEN | Monograph KM-5, §21; RELATIONSHIP ledger V12 |
| R-19 | Seniority-favouritism hypothesis about Taki (REL-BK-15, M-K1 error) | 063 | — | Y | V: P0584 | ADDED_CONTEXT ([D]) | PRESERVE | Monograph KM-1 errors |
| R-20 | Friction ethic dated to V12/S03/P1016-1018, before the vice-presidency (PSY row 6; REL-KK-11) | 064, 085 | Character ledger KANADE@V14 cites only S14/P0560-P0563 | Y | V | INCREASED_SPECIFICITY (valid_from) | REVISE | CHARACTER_STATE, INSTITUTIONAL ledgers |
| R-21 | Pre-emptive acceptance and refusal of consolation after a personal non-selection (PSY-M5; VOX-M7; REL-M-K2, BK-06) | 061, 062, 069, 075, 078 | Behaviour ledger V14 has the S10 concealment only | Y | V (all five) | INDEPENDENT_CONFIRMATION + NEW_EVIDENCE (V12) | STRENGTHEN | Monograph KM-6; BEHAVIOR, CHARACTER_STATE ledgers |
| R-22 | PSY "observed only in Y2"; VOX "Y1 differs (self-sabotage)"; REL "V12–V14" | 012, 024–027 | — | Y | V: a weak Y1 comfort refusal at V08/S03/P0909 (Kumiko supplies 慰めは). Kanade had **no fair personal non-selection** in Y1: she was selected after her sabotage. "Only Y2" is therefore an opportunity limit, not a development finding. | NEW_COUNTEREXAMPLE (weak) + PERSISTENT_LIMITATION (opportunity) | REVISE (validity note) | Monograph KM-6, §4 |
| R-23 | Open distress at a collective loss (PSY §3.8; VOX "probable" attribution) | 037 | — | Y | V: attribution to Kanade strong (Kumiko–Kanade exchange) | NEW_COUNTEREXAMPLE (to universal masking) | STRENGTHEN | Monograph KM-6 inhibitors; §20 |
| R-24 | V08 misses: mixed motive (PSY §5, row 3) vs self-protection | 018, 019, 021, 025, 026 | V08 reading claim 32 STRENGTHEN (self-protection); character ledger "Break behavior" | Y | V: explicit denial that it was for Natsuki's sake (P1248). The slip at P1237 negates the accidental-miss excuse and does not discriminate between the readings, so PSY's use of P1237 is downgraded. Conduct (P0963 flight; P0986 freeze) and the [C] readings (Kumiko P1061, P1261; Natsuki P1227) keep the rival alive. Her broken denial (P1262) is equivocal. | RIVAL_INTERPRETATION; UNRESOLVED_CONFLICT | OPEN (claim 32 remains her stated account [B]) | Monograph §5, §21; CHARACTER_STATE ledger V08 note |
| R-25 | Middle-school history and the fear of resentment (PSY-F1: "resented for legitimately displacing a well-liked senior"; PSY row 15) | 012, 025 | V1 correction: the rival's seniority is unstated | Y | V: she **was displaced** by a visibly hard-working player (P0887-0891); the seniority is unstated. The resentment fear at P1248 is a forecast about Natsuki, not a recalled past event. | INCREASED_SPECIFICITY | REVISE (F1 wording) | Monograph §5 |
| R-26 | Natsuki causal account must be multi-sourced (REL error #5, KN-08) | 017, 025, 048 | Relationship ledger KANADE_NATSUKI@V08 causal clause stated as fact | Y | V: V08/S04/P0677 (contempt); P1244-1248 (seniority, enemies); V14/S01/P0014 (weak playing) | RIVAL_INTERPRETATION | REVISE (attribute) | RELATIONSHIP ledger |
| R-27 | Help direction with Natsuki; V08 trigger inverted by V09 (REL-KN-05, BK-12; PSY §5 open) | 020, 028, 029, 038 | Relationship ledger V09 generic | Y | V: help flows Kanade → Natsuki (V09/S02/P0005-0012; S05/P0134-0140). **New:** an explicit pride norm, "I could never ask a junior" (V08/S04/P1045). Its Y2 transfer (does she ask juniors?) is untested. | INCREASED_SPECIFICITY; NEW_EVIDENCE (norm) | STRENGTHEN | RELATIONSHIP, MUSIC ledgers; monograph §5, §16, §19 |
| R-28 | "Notices a 5 mm fringe change" (PSY §3.9) | 044 | — | Y | V: Kanade had **her own** fringe cut 5 mm; Natsuki cannot tell (P0760). VOX and REL read it correctly. | MATERIAL_CORRECTION (specialist; inverted) | REJECT (PSY wording) | Monograph §14, §19 |
| R-29 | Comparative rank below Kumiko and Mayu (PSY §3.7) | 043, 048, 067 | — | Y | V: Kumiko's self-rating is [C] (V10/S12/P0622); Mayu 格上 is Kanade's interior [A] (V14/S01/P0016); P0433. Kanade's own Kumiko-vs-Mayu view is parity. | INDEPENDENT_CONFIRMATION (with an attribution split) | PRESERVE | Monograph §16 |
| R-30 | Direction-sensitive proximity, valid from Y1 (VOX row 9; REL-BK-04, M-K5) | 016, 030, 049, 076, 088 | Behaviour ledger V14 (S06/P0056-0063) | Y | V: V14/S06/P0056-0063. Y1 occurrences S (both VOX and REL inspected V08/S04/P0639). | INDEPENDENT_CONFIRMATION + NEW_EVIDENCE | STRENGTHEN (valid_from Y1) | BEHAVIOR ledger; monograph KM-9 |
| R-31 | Sincere received recognition breaches composure (REL-BK-09, M-K7) | 026, 036, 085, 088 | Character ledger V08 "Repair" | Y | V (all four) | NEW_EVIDENCE (V09, V14) | STRENGTHEN | Monograph KM-10 |
| R-32 | Disclosure, then retraction or deflection (VOX-M5) | 022, 059, 074, 081, 088 | — | Y | V: V14/S12/P0045; override at V14/S15/P0088-0089 | NEW_EVIDENCE | PRESERVE (CANDIDATE_POLICY) | Monograph KM-10 |
| R-33 | Jurisdiction denial and Ririka-like-Kumiko comparison (PSY-M8; REL-KK-08, KK-20) | 060, 085, 086 | Character ledger KANADE@V14 "Kumiko correction" | Y | V: V14/S14/P0536-0568 (P0547 comparison) | INDEPENDENT_CONFIRMATION + ADDED_CONTEXT | STRENGTHEN | Monograph KM-11 |
| R-34 | KANADE@V14 "accepts vice-president as authored role rather than consolation" (REL error #3, REJECTED_INFERENCE for the contrast clause) | 075, 081, 082, 085 | Character ledger KANADE@V14 (S14/P0562-P0564) | Y | V: mock hurt (S12/P0043); probe (P0048); Kumiko's concealed rationale (S13/P0076, P0086); same-period wish to be asked (S06/P0018-0022); support identity owned later (S14/P0563) | REJECTED_INFERENCE (contrast clause); support identity INDEPENDENT_CONFIRMATION | REVISE (drop the clause; the consolation dimension is OPEN) | CHARACTER_STATE ledger V14 |
| R-35 | 右腕 locator (REL error #4) | 081, 085 | Relationship ledger Ririka↔Kanade: S14/P0562-P0564 | Y | V: acceptance S12/P0045, P0050; 右腕 S14/P0563 | INCREASED_SPECIFICITY | REVISE | RELATIONSHIP ledger |
| R-36 | VP rationale has a reverse regulatory direction in Kumiko's private reasoning (REL error #6, KK-19) | 081, 082 | Institutional ledger V14: "Kanade = vice for support/strategic regulation" | Y | V: S12/P0046 vs S13/P0076, P0086 | ADDED_CONTEXT | REVISE | INSTITUTIONAL ledger |
| R-37 | The concession's warrant is the result (REL-KM-04; PSY §3.5) | 080 | Relationship ledger V14: "recognizes Mayu's agency" | Y | V: the warrant is that Mayu's way of being, held throughout, got what she wanted (P0076-0077), not that Mayu plays better | INCREASED_SPECIFICITY | STRENGTHEN | Monograph KM-7; RELATIONSHIP ledger |
| R-38 | Timing of the V14/S10 interrogation (PSY §8 Q3; REL §3.0) | 079 | — | Y | V: after the national-audition results, before Nationals (P0016, P0020); a separate occasion from V12/S04/P0396-0448 | INCREASED_SPECIFICITY | STRENGTHEN (resolves an open question) | Monograph §18 |
| R-39 | 「非常に頑──いえ」: self-cut word tied to the old grievance (PSY [E]) vs a self-corrected insult (VOX) | 079 | — | Y | V: 非常に + a break + reformulation fits a self-censored insult (an adjective such as 頑固) better than a 頑張- form | RIVAL_INTERPRETATION | OPEN (lean: insult) | Monograph §21 |
| R-40 | Gold-day handshake: Ririka's hearsay (silent) vs the V14/S10 dialogue (S-PSY-MAYU) | 073, 080 | — | (S-PSY-MAYU) | V: V12/S04/P1215 is marked らしい | UNRESOLVED_CONFLICT (hearsay vs later depiction) | OPEN | Monograph §21 |
| R-41 | Ordinary life and preferences (VOX §3.16; PSY §3.9) | 022, 040, 056, 058, 083, 087 | Behaviour ledger V10 "Cooks…" | Y | V: V10/S05/P0035-0048 (Ririka leads; Kanade is assistant and commentator); V14/S14/P0279; V12/S02/P0344 | NEW_EVIDENCE; ADDED_CONTEXT ("Cooks") | STRENGTHEN; REVISE ("Cooks") | BEHAVIOR ledger; monograph §14 |
| R-42 | The only written text is in her ordinary teasing key (VOX §3.11, row 13) | 071 | Voice ledger V10 letter principle (Kaori, Yuuko) | Y | V: P1094 handwriting hers; the animal drawings' author unstated | NEW_EVIDENCE; RIVAL_INTERPRETATION of the principle as applied (n = 1) | PRESERVE (limitation) | VOICE ledger; monograph §12 |
| R-43 | Humour map: initiator/receiver, joke-retraction, katakana play (VOX §3.15, row 17) | 030, 034, 040, 044, 058, 085, 088 | Incidental only | Y | V (samples: V09/S03/P0073-0075; V12/S02/P0349) | NEW_EVIDENCE | STRENGTHEN | Monograph §14 |
| R-44 | Jealousy is display, not demand; her declared いちばん is Ririka (REL-BK-14, M-K3) | 030, 042, 046, 065, 076, 081 | Baseline REVISE of the V1 "exclusive Kumiko" claim | Y | V: V09/S03/P0075; V12/S03/P1213, P1235; V14/S06/P0048 | INDEPENDENT_CONFIRMATION of the baseline REVISE | STRENGTHEN | Monograph §9, §19 |
| R-45 | Kumiko conceals her VP verdict and denies it when probed (REL-KK-19, BK-07, M-K9) | 081, 082 | Not in the institutional ledger | Y | V | ADDED_CONTEXT (Kumiko side) | PRESERVE | INSTITUTIONAL ledger note; monograph §19 |
| R-46 | Knowledge asymmetries: notebook song; 真由先輩 unnoticed (REL-KK-15, KK-21) | 070, 083 | — | Y | V for KK-21; S for KK-15 | NEW_EVIDENCE | PRESERVE | Monograph §18 knowledge |
| R-47 | Value "no need to change oneself for others", Y1 and Y2 (PSY-E3, row 5; VOX row 21 rival) | 012, 077 | Character ledger V08 "Projection" | Y | V: V08/S03/P0883; V14/S06/P0075-0076 | NEW_EVIDENCE + RIVAL_INTERPRETATION (sincere vs brush-off) | PRESERVE both | Monograph §10, §21 |
| R-48 | Office ambivalence and support identity (PSY-M9, W2) | 075, 081, 085 | — | Y | V | NEW_EVIDENCE | PRESERVE (CANDIDATE_POLICY) | Monograph KM-12 |
| R-49 | Competence vector: legato, precision, forward time feel (PSY row 8) | 015, 053 | Music ledger keeps the triplet correction | Y | S | NEW_EVIDENCE ([C], Kumiko-perceived, small n) | PRESERVE | MUSIC ledger; monograph §16 |
| R-50 | Natsuki-like snort noticed by Kumiko (S-VOX-NATSUKI line 494; VOX gestures) | 045 | — | Y | V: V10/S12/P1000 | ADDED_CONTEXT ([C]) | PRESERVE | Monograph §15 |
| R-51 | Mayu's "a hard worker unrewarded" draws Kanade's 温情？ (my link to the middle-school wound) | 012, 055 | — | n/a | V: V11/S04/P0770-0771 | HYPOTHESIS ([D]) | OPEN | Monograph §21 |
| R-52 | "Later Kanade remains calculating" (method V1 note) is not a total description (PSY §5; VOX row 15) | 040, 048, 067, 072, 088 | V2 readings already revised it | Y | V: V12/S04/P0447; V14/S01/P0013 | INDEPENDENT_CONFIRMATION of the V2 revision; NEW_COUNTEREXAMPLE | REJECT (V1 total description); PRESERVE (V2) | Monograph §20 |
| R-53 | Peer conduct: Motomu needling into Y2; Mirei's closeness without institutional backing (REL §3.5–3.6) | 002, 066, 084 | — | Y | S | NEW_EVIDENCE (thin) | PRESERVE (low weight) | Monograph §19 |
| R-54 | No Kanade state beyond March of her second year; no V13 Kanade (PSY row 20; all) | — | — | Y | V (no V13 range needed; specialists' Grep is concordant) | PERSISTENT_LIMITATION | PRESERVE | Monograph §2, §20 |
| R-55 | Repair at V08 needed Natsuki's refusal and withdrawal threat as well as recognition (PSY row 21) | 025, 026 | Character ledger KANADE@V08 "Repair" row | Y | V: P1229-1231 + P1263 + P1268 | ADDED_CONTEXT | REVISE | CHARACTER_STATE ledger V08 |
| R-56 | Roster census (S-RC, optional under A2): Kanade 900 paragraphs; focal V10/S05 and V14/S01, S06, S10, S15; counterparts Mayu, Natsuki, Ririka, Mirei; census label FULL_MODEL | 040, 048, 075–080, 087–088, 089 | Method §11: Tier-A candidate | **N** for decisive scenes (census author's own statement) | V: focal list concordant with the three specialists and my reads. The census appearance row lists V09/S04 only, but Kanade also occurs in V09/S02, S03 and S05 (OCC-028, 030, 038), so the row is incomplete. The census pointer V11/S03/P1115-1137 is verified (OCC-089). | INDEPENDENT_CONFIRMATION (counts and focal access only); ADDED_CONTEXT (OCC-089) | PRESERVE (census label not adopted as the §5.5.1 outcome) | Reconciliation §6 (context only); monograph KM-8, §12 |

## 4. Disagreements between specialists and their source resolution

| # | Disagreement | Positions | Source resolution | Kept rivals |
|---|---|---|---|---|
| D-1 | Reina-switch occurrence | VOX: REJECTED_INFERENCE (P0691 greeting unattributed). PSY and REL: no position. Baseline: switch at P0689-0690. | V08/S04/P0690 is Kumiko-focalized narration that names the switch to the perfect-kouhai surface. VOX is right about the P0691 greeting only. | None for the narrated switch. The verbal greeting stays unattributed. |
| D-2 | Timing of the 久美子先輩 switch | PSY and VOX: after the recognition test. REL: P0697-0698, "tied to a recognition exchange". | The switch (P0697) comes before the forced-choice question (P0701). REL's locator is right; all three gate formulations are too strong for Kumiko. | The switch may itself be part of the test's charm offensive [D]. |
| D-3 | Order of probing, non-inquiry and tailing | VOX: UNRESOLVED; suggests V14/S01 precedes V12 tailing. REL: order UNR. PSY: April window. | Day 0 is the probing (V11/S02/P0810ff), day +1 the non-inquiry (V14/S01/P0004), summer the tailing (V12/S04/P0398) and the motive probing at camp (V14/S06/P0082-0086). | — |
| D-4 | Is V14/S01 dated? | VOX: "no explicit date". PSY and REL: the day after the first-years join. | P0004 dates it. PSY and REL are right. | — |
| D-5 | The 5 mm fringe | PSY: Kanade notices the change. VOX and REL: Kanade had her fringe cut to bait the seniors. | P0760: her own cut; Natsuki cannot tell. | — |
| D-6 | Object of the two-euphonium endorsement | PSY: two euphoniums "for the soli". REL: does not cite P0566. | P0566: two euphoniums in the band, the structure that excludes her. | — |
| D-7 | 「頑──」 | PSY: a word tied to the old 頑張る grievance [E]. VOX: a self-corrected insult. | Grammar (非常に + a break + いえ, then a reformulation) favours an insult. | Both kept; lean toward the insult. |
| D-8 | Validity of comfort refusal | PSY: Y2 only. VOX: Y1 differs. REL: V12–V14. | One weak Y1 instance (V08/S03/P0909). No fair personal non-selection exists in Y1, so the dating is an opportunity limit. | — |
| D-9 | Motive of the V08 misses | PSY: mixed motive, UNRESOLVED. Baseline: self-protection (claim 32). REL: confirms the repair dynamics without weighing the motive. | Explicit self-report: self-protection, with an explicit denial of benefit to Natsuki (P1248). Conduct and two [C] readings support a softer layer. | Both kept (§5 of the monograph). |
| D-10 | Midori address | VOX: switch to 緑先輩 attested by V09/S04/P0062; switch scene not located. REL: 緑先輩 "by V11/S03/P0511". | Within V09/S04: 緑先輩 (P0062) and then 川島先輩 (P1217). Not a discrete one-way switch. | Speaker attribution of P0062 rests on VOX; I displayed only P0061-0062. |
| D-11 | Whether help ever flows Natsuki → Kanade | PSY: open. REL: inversion of the V08 trigger. | V09/S05/P0134-0140: Kanade's request is play; Natsuki asks Kanade instead; help still flows Kanade → Natsuki. | — |

## 5. Baseline errors in frozen artifacts (erratum candidates)

Frozen readings and checkpoints are never edited. Each item below is routed to a mutable home: the ledger change set (`INT-KANADE_LEDGER_CHANGES.md`), the draft monograph, and the run's erratum register as the coordinator designates. Mutable-ledger defects appear here only for completeness; their corrections are in file C.

| ID | Artifact (frozen unless noted) | Error type | Current | Proposed | Basis | Route |
|---|---|---|---|---|---|---|
| E-01 | V08 deep reading, line 358 | Wrong locator | S02/P0650-P0710 for arrival, Asuka admiration and obscurity | S02/P0466-0484 (cue P0482) | R-12 | Erratum register; monograph evidence matrix |
| E-02 | V08 deep reading, line 208 | Wrong locator | S02/P0506-P0536 for the Kanade/Mirei seniority question | S03/P0117-0131 (Kanade's reframe P0123) | R-13 | Erratum register; INSTITUTIONAL ledger (file C, IN-01) |
| E-03 | V08 deep reading, line 414 | Locator precision (candidate) | Mirei intervention P0810-P0848 | Core S03/P0768-0800 (PSY; unverified by me) | R-14 | Erratum register after verification |
| E-04 | V11 deep reading, claim table V11-058 (partly -143, -096) | Wrong locator | S04/P0500-P0565 for the 素敵な性格 irony | S04/P0770-0775 (cue P0773) | R-11 | Erratum register; VOICE ledger (file C, VR-06) |
| E-05 | V12 deep reading, line 191 | Wrong locator and speaker | S04/P0711-P0715 | S04/P0440 (Kanade speaking to Kumiko) | R-15 | Erratum register; CHARACTER_STATE ledger KANADE@V12 (file C) |
| E-06 | V14 deep reading, lines 127 and 143 | Wrong chronology and status | "Third-year psychology"; `KANADE@EARLY_V14_RETROSPECTIVE` | Second-year; in-time interior of April Y2, the day after the first-years join (`KANADE@Y2_SPRING_THREAT`) | R-02 | Erratum register; CHARACTER_STATE ledger (file C) |
| E-07 | V08 deep reading §21; V1 claim ledger #26 | Locator precision | S04/P0689-0690, including a verbal greeting | The narrated switch at P0690; the greeting at P0691 is unattributed | R-08 | Erratum register (refinement, not rejection) |
| E-08 | V11-V12 checkpoint | Omission (no Kanade) | 0 Kanade mentions | Note the V12 Kanade arc (R-16) | R-16 | Erratum register note; file C V12 entries |
| E-09 | CHARACTER_STATE ledger KANADE@V14 (mutable) | Unsupported contrast clause | "rather than consolation" | Delete; consolation dimension OPEN | R-34 | File C CS-07 |
| E-10 | RELATIONSHIP ledger Ririka↔Kanade (mutable) | Locator conflation | Acceptance and 右腕 both at S14/P0562-P0564 | Acceptance S12/P0045, P0050; 右腕 S14/P0563 | R-35 | File C RS-07 |
| E-11 | RELATIONSHIP ledger KANADE_NATSUKI@V08 (mutable) | Unattributed causal claim | Causal clause stated as fact | Attribute, and add Kanade's own accounts | R-26 | File C RS-02 |
| E-12 | VOICE ledger V08 threat/collapse row (mutable) | Overstatement | "Register disintegrates … do not preserve cute-politeness" | Polite frame persists; plain only in disclosure | R-07 | File C VR-02 |
| E-13 | INSTITUTIONAL ledger V08 "Procedural legitimacy" (mutable) | Locator (Kanade/Mirei attribution) | S02/P0506-P0536 | S03/P0117-0131 for the Kanade/Mirei question | R-13 | File C IN-01 |

## 6. Qualification recommendation (initiation §5.5.1)

### 6.1 Record

| Field | Value |
|---|---|
| Stable identity | Hisaishi Kanade (久石奏). Kitauji euphonium player, one school year below Oumae Kumiko. Enters in April of Kumiko's second year. Vice-president from November of her own second year. |
| Boundary | `KANADE@Y1_ENTRY` through `KANADE@Y2_VP`, ending at the March handoff (V08–V12; V14/S01, S02, S06, S10, S12–S15). There is no Kanade in V01–V07 or V13. Nothing after March of her second year. |
| Outcome | **QUALIFIED_PENDING** |
| Tier (project-local) | **A, bounded to the boundary above** |
| Monograph path | Draft: `drafts/KANADE/HIBIKE_KANADE_CHARACTER_MONOGRAPH.md`. Canonical home: `04 Character Modeling/HIBIKE_KANADE_CHARACTER_MONOGRAPH.md`. |
| Next review trigger | (1) Results of the separate self-containment and fidelity reviews, or of the run's acceptance tranche. (2) Any sealed-probe outcome contradicting KM-1, KM-5, KM-6 or KM-4. (3) Admission of any source beyond V01–V14 that extends Kanade past March of her second year. (4) Verification of the open locator E-03 and of the Midori attribution (D-10). |

### 6.2 Deciding evidence
- **All five context types are present, each with at least two independent occurrences:**
  - ordinary: OCC-040, 056, 058, 087;
  - stressed: OCC-024–026, 067, 075;
  - intimate: Ririka in OCC-040 and 075; Kumiko in OCC-026, 067 and 088;
  - competitive: OCC-024, 053, 061, 069, 079;
  - institutional: OCC-033, 063, 081–082, 085.
- **Interior from five Kanade-focalized sections** (V10/S05; V14/S01, S06, S10, S15). These supply same-period interior for the Y2 states that V11–V12 show only from outside, and they cross-check Kumiko's inferences: OCC-063 against OCC-076, and OCC-069 against OCC-078.
- **Mechanisms survive counterexamples.** The "calculating" sketch is bounded by sincere occurrences (OCC-067 P0447; OCC-072; OCC-088). Universal masking is bounded by OCC-037. The address rule is bounded by OCC-010 and OCC-035. Self-sabotage is bounded to V08 (no recurrence).
- **Three inspecting specialists converge** on the state sequence, the V12 omission and the comfort-refusal script. Their disagreements are resolved from source (§4).

### 6.3 Largest gaps
- **Y1 interior.** Apart from V10/S05, her first-year interior is Kumiko's inference [C].
- **Absent states:** no `KANADE@Y3`, presidency or retirement period, graduation, or adult state.
- **Untested domains:** family (one evasion; father drives, mother buys clothes), money, study, solo cooking, phone and message texts, romance (none evidenced; she is a minor), anger at a peer intimate, and conflict or repair with Ririka.
- **Thin relations:** direct speech to Taki (2 segments), Y2 juniors (about 2 occurrences), and Motomu, Midori, Satsuki and Hazuki beyond surface conduct.
- **Missing other-side interior:** no Mayu- or Natsuki-focalized appraisal of Kanade exists anywhere in the corpus.

### 6.4 Alternatives considered
- **DEFERRED_EVIDENCE: rejected.** The bounded evidence supports a full model of the bounded band.
- **COMPLETE_AT_BOUNDARY: not chosen.** The draft is unreviewed and unvalidated, and some locators remain open (E-03; D-10).
- **REASSESS_AFTER_REVISION:** the default fallback if the fidelity review fails on any mechanism.
- **The roster census's FULL_MODEL label** (S-RC) agrees in direction. It is an eligibility judgment from focal access and distribution, under the census author's own definitions, and did not decide this recommendation (A2).

### 6.5 Pre-checks for the reviewers (not acceptance)
- **Self-containment.** The monograph is written to be usable on its own. It restates every load-bearing fact with a locator. It refers to other monographs only as context and copies none of their text.
- **Named-subject check (handoff §15.6), as performed.**
  - *Sampled scope:* monograph §1–3 (introduction), §7 and §12–13 (middle), §20–23 (conclusion), and every row of §19 (each major relationship: Kumiko, Natsuki, Mayu, Ririka, Mirei, Taki, Midori, Motomu, Satsuki, Hazuki, juniors, Reina, Asuka).
  - *Results:*
    - All major subjects are named. JUSTIFIED_ROLE_REFERENCE is used for "the first-years" and "the juniors" as groups, and for "the teacher" only where Kanade's own role-framing matters.
    - SOURCE_REQUIRED_ANONYMITY: the middle-school rival is unnamed in the source and stays unnamed.
    - KNOWLEDGE_BOUNDARY_REQUIRED: at entry Kanade knows Asuka as "the silver-euphonium senior" from the DVD. The monograph names Asuka for the reader and marks Kanade's knowledge form. Kumiko's private VP rationale (V14/S13) is marked as unknown to Kanade.
    - No UNNECESSARY_GENERICIZATION, AMBIGUOUS_REFERENT or INCORRECT_IDENTITY_OR_ATTRIBUTION remained after drafting. One near-miss (the speaker of V08/S04/P0691) is explicitly left unattributed.

## 7. Was Kanade treated principally as a component of another character's development?

**Answer: qualify.** The baseline treats her autonomously where she drives the plot, and as a component of Kumiko's development elsewhere.

**Autonomous treatment** (agreeing with PSY §3.12, VOX §7 and REL §7):
- The V08 deep reading builds `KANADE@V08` with its own mechanism (self-sabotage as legitimacy defence).
- The V14 reading covers her four focalized sections.
- The character-state ledger has her own V08, V09, V10, V11 and V14 blocks.

**Kumiko-component treatment:**
- **The V12 gap.** V12 holds Kanade's two personal non-selections, her Taki critique, her friction ethic and her bias confession. Yet the character-state ledger has no `KANADE@V12`, the relationship ledger has no Kumiko↔Kanade entry between V08 and V14, the V11-V12 checkpoint has no Kanade line, and the V12 reading has 5 mentions, one of them with a wrong locator and speaker (E-05).
- **The monograph layer.** Where Kanade appears in the Kumiko monograph, she appears as a test of Kumiko's recognition-then-challenge rule. This is reported by PSY and REL. I did not open that monograph and rely on their reports.
- **The omissions cluster where Kanade's interests diverge from Kumiko's arc:** OCC-061–065, 067 and 069, and the V14/S06 interior OCC-075.

**Qualifications to the specialists' framing:**
1. The V12 volume has a deliberate Kumiko/Mayu soli focus and finite length. That rival explanation cannot be excluded from counts alone (PSY's own caveat).
2. Even where the baseline is autonomous, two errors are chronology errors that make Kanade derivative of publication order rather than of Kumiko: the V14 "third-year" mislabel (E-06) and the S01 "retrospective" label.
3. The relationship ledger's V08 causal clause about Natsuki is stated without attribution (E-11). That is a Kumiko-perspective inference standing in for Kanade's own accounts.

On balance, the claim is supported for V11–V12 and the monograph layer, and rejected for V08 and V14.

## Revision 0.2 (2026-12-06)

This section is appended for the revision round. Sections 1–7 above are left as written and stand as the v0.1 history. The v0.1 text of this record is preserved byte-for-byte as `INT-KANADE_RECONCILIATION_v0.1_REVIEWED.md` (sha256 bd0fd1ef97bb1601591b3968681ba9495028d098e74e1a4ac314c78b7f960172). Where an entry below conflicts with §1–§7, this section governs.

### R2.1 Trigger and inputs
- **Reviews of monograph v0.1** (sha256 005ac52b…6c515c99), each verified by SHA-256 before reading:
  - fidelity `findings/REV-F-KANADE.md` (ecdce44d…527ce): PASS_WITH_REQUIRED_REVISIONS, RF-01–RF-13;
  - adversarial `findings/REV-X-KANADE.md` (aed7428d…bd1b): PASS_WITH_REQUIRED_REVISIONS, RX-01–RX-15;
  - self-containment `findings/REV-S-KANADE.md` (e74211a0…a2): PASS_WITH_REQUIRED_REVISIONS, RS-01–RS-13.
- **Packets** verified and followed: `packets/REVISION_ROUND.md` (6a7ed202…f9cdf9c), `packets/AMENDMENT_A3.md` (f9b76c8a…f642), `packets/AMENDMENT_A4.md` (f4c38a14…4fb8).
- **Re-consulted:** `findings/S-VOX-KANADE.md`, for the concordance basis and counts (RS-10).
- **Not opened:** `coordinator/`, `probes_custody/`, the web, git, other participants' drafts and scratch folders, and the shared session scratchpad (A3). To my record, no baseline reading, monograph or ledger was opened in this round.
- **Helpers (A3):** all helpers are in `_scratch/INT-KANADE/`: `show.py` (display), the read log, and two new non-display helpers. `cuecheck.py` lists Japanese runs in my own draft. `presence.py` reports only whether a cue occurs in a located paragraph range, and shows no source text.

### R2.2 Source reading in this round (A4)
**Display windows.** 43 windows, 309 displayed paragraph instances. Each window was opened to check a reviewed, contested or load-bearing locator.

| Volume | Windows displayed |
|---|---|
| V08 | S02 P0468-0475; S03 P0120-0125, P0696-0713, P0879-0895; S04 P0636-0641, P0960-0964, P1100-1108, P1186-1199, P1203-1211, P1226-1231, P1246-1253, P1248 (tail of a truncated line), P1261-1268, P1276-1281 |
| V09 | S04 P0053-0064, P1422-1427; S05 P0252-0254 |
| V10 | S09 P0013-0017; S10 P0035-0037; S12 P1106-1112 |
| V11 | S02 P0816-0828; S03 P0244-0248, P0530-0534, P1102-1107; S04 P0084-0099, P0563-0568 |
| V12 | S02 P0343-0349; S03 P0133-0138, P0550-0553, P0568-0580, P0584-0590; S04 P0412-0420, P0442-0446 |
| V14 | S01 P0013; S02 P0034-0037; S06 P0047-0050, P0074-0076, P0089-0098; S10 P0038-0042, P0072-0074, P0076-0077; S14 P0556-0568; S15 P0032-0036 |

**Merged windows.** Several windows merge adjacent located paragraphs and run to at most 18 paragraphs. Examples are V08/S03 P0879-0895 and V11/S04 P0084-0099. Each stays within the located paragraph plus about five paragraphs either side of a cited locator.

**New paragraphs and cumulative share.** Paragraphs displayed for the first time in this round, with the cumulative distinct share for the whole wave:

| Volume | New this round | Cumulative distinct paragraphs |
|---|---|---|
| V08 | +18 | 291 (8.8%) |
| V09 | +13 | 69 (2.1%) |
| V10 | +15 | 68 (2.9%) |
| V11 | +27 | 110 (3.1%) |
| V12 | +10 | 195 (5.9%) |
| V14 | +9 | 317 (**14.6%**) |

**V14 bound.** V14 was already over the W2 ~10% bound (§1.4). The nine new V14 paragraphs are located A4 checks of reviewed items only. No other volume exceeds the bound.

**Non-display presence checks.** These printed only "found/missing" and paragraph numbers, never source text. 47 distinct ranges were checked:
- **Cue wording** for every attested cue newly quoted in monograph v0.2 (§13, §12, KM cards): 30 ranges, each the cited paragraph ±1. All were found.
- **Orientation facts:**
  - V10/S10 P0034-0036 (優子, 部長);
  - V09/S04 P0053-0064 (コントラバス, P0060);
  - V14/S06 P0001-0050 (合宿 at P0008, P0049; オーディション at P0008, P0022);
  - V14/S15 P0001-0090 (names and 沖縄, 卒業);
  - V14/S10 P0001-0030 and V12/S04 P0850-0870 (十月: not found);
  - V14/S12 P0001-0060 (十一月 at P0002).
- **Appearance and name locators:** single paragraphs V12/S04/P0442, V08/S04/P0963, P1190, P1249, P1264, V11/S03/P0243-0245, P0531, V10/S09/P0017, V08/S02/P0474, V12/S03/P0571, V09/S05/P0251-0254.

Three of these ranges span more than A4's display window (V14/S06, S12, S15). Nothing in them was displayed. Each locator that rests only on such a keyword hit is listed in R2.6 as a limit.

**Model identity.** As before, the runtime model identifier is withheld from all drafts and given to the principal in the reply only.

### R2.3 Changed dispositions (supersede the rows named)
| Row | Change | Basis | New disposition / transition |
|---|---|---|---|
| R-03 | "Not of contact" withdrawn. V14/S01/P0013 represents both not wanting to know Mayu and wanting as much distance as possible. Represented aversion (knowledge and proximity) coexists with strategic probing (V11/S02/P0818-0826), tailing (V12/S04/P0398-0399) and questioning (V14/S06/P0082-0086; V14/S10/P0023-0062). Conduct does not follow the wish. | RF-02, RX-06; V (P0013) | NEW_COUNTEREXAMPLE to blanket avoidance kept; REVISE ("approach–avoidance") |
| R-04 | "2 of 3 senior cases" → recognition-gated in **2 of 4** senior cases (Natsuki, Mayu). Self-timed before any test for Kumiko; unknown for Midori. | RF-01; V | MATERIAL_CORRECTION (unchanged); REVISE wording |
| R-05 | The Midori NEW_COUNTEREXAMPLE is **withdrawn**. V09/S04/P0062 「緑先輩のほうが…」 is Motomu's line (P0063 names him). Midori's address is 川島先輩 in Y1 (V08/S04/P1246; V09/S04/P1217), then 緑先輩 in Y2 (V11/S03/P0532, P0534; V12/S03/P0552; V14/S02/P0036). This is a one-way switch, and its scene is not located. My v0.1 error came from attributing P0062 from a two-paragraph display that stopped before the speaker cue. | RF-01; V (all six locators) | NEW_EVIDENCE; STRENGTHEN (no transfer limit) |
| D-10 | Withdrawn. Resolution as in R-05; no rival kept. | RF-01 | — |
| R-07 | "Plain forms only inside disclosure" → **mainly at peaks of arousal**: disclosure (V08/S04/P1253; V12/S04/P0447), accusation (V08/S04/P1246 周りは気にする), advocacy (V08/S03/P0894, including ほかのやつら), assertion (V12/S04/P0414 ひとつもない) and a sulky aside inside a polite turn (V08/S03/P0881). あなた alternates with 中川先輩 inside the reckoning (P1246, P1248, P1253). The polite frame still dominates and returns within turns. | RF-06, RX-07; V | MATERIAL_CORRECTION (narrow) against the baseline, with a bound; REVISE |
| R-13 | Annotation. P0123 is Kanade's precise restatement of Mirei's question (do higher years get priority?). It is a clarifying question [A], not a voiced value. The locator correction is unchanged. | RX-11; V (P0120-0125) | MATERIAL_CORRECTION (unchanged) |
| R-14 / E-03 | The cited sentence is at V08/S03/P0779-0784 (P0780 likes Mirei better; P0784 offers to side with her), verified by the fidelity reviewer, not by me. The baseline range P0810-0848 contains Kumiko's intervention (P0825-0827) and Kanade's reaction (P0823-0824), so it is not replaced wholesale. **E-03 proposal changed:** add P0779-0784 for the cited sentence and keep P0810-0848. P0810-0822 remains unchecked. | RF-13; Rv | INCREASED_SPECIFICITY; REVISE (additive); remainder OPEN |
| R-18 | Annotation. Parity plus office is her **summer** position only. At V12/S03/P0579 her rhetoric goes beyond parity (if Taki were truly contest-first, giving Mayu the soli would be unthinkable). In April she privately ranked Mayu a 上位互換 of Kumiko (V14/S01/P0019-0020). The causal account stays [G] with three rivals: re-appraisal, attachment-driven revision, and a fear-framed rather than settled April thought. | RX-05; V (P0568-0580; P0013 window; April lines from §1.4 windows) | INDEPENDENT_CONFIRMATION of the summer parity; RIVAL_INTERPRETATION ×3 [G]; REVISE |
| R-21 | KM-6's cost: "Kumiko looks away **to spare her**" (V12/S04/P0868) is relabelled as Kumiko's motive inferred [D]. | REV-F optional; RX-12 | unchanged; REVISE label |
| R-22 | Opportunity note refined. Kanade's one fair Y1 group non-selection is the ensemble-contest vote (V10/S12/P1106-1111: her group second in both votes, not chosen). Her reaction is not depicted. | RX-09; V | PERSISTENT_LIMITATION (opportunity), refined |
| R-24 | Self-account (a) split into **(a1)** avoiding enmity (P1248) and **(a2)** sparing herself humiliation by yielding first (P1253). 自意識過剰ですよ (P1228), her dismissal of Natsuki's theory, is added as support for (a). Kumiko's villain-role reading (P1261) is listed separately as (c). KM-6 gains a [D] rival link from (a2) to the Y2 "I knew" (V12/S03/P0464). | RX-04; V (P1226-1231, P1246-1253, P1261-1268) | RIVAL_INTERPRETATION; UNRESOLVED_CONFLICT; OPEN (unchanged) |
| R-25 | Annotation. The link from the middle-school displacement to the P1248 forecast is [D]. As an attested model of the forecast resentment, Kumiko had just told her the reverse story: a senior's cruelty after Kumiko displaced her (V08/S04/P1105). | RF-12, RS-08; V (P1100-1108) | INCREASED_SPECIFICITY; REVISE (label) |
| R-30 | The Y1 aversion half is downgraded. At V08/S04/P0639 the frown follows Ririka's smirk after she ignores Kanade's warning, so it is ambiguous [D]. The interior basis stays V14/S06/P0056-0063. | RF-10; V (P0636-0641) | INDEPENDENT_CONFIRMATION (Y2) + NEW_EVIDENCE; STRENGTHEN for Y2, Y1 ambiguous |
| R-41 | The ice cream is **pushed on her** (V12/S02/P0346) after she cites a diet. Eating is not depicted. Kumiko reads her as inwardly not displeased [C]. She denies being glad of the attention (P0349). The v0.1 ledger wording "then eats" is withdrawn (file C, Revision 0.2). | REV-F optional; RX O-6; V (P0343-0349) | NEW_EVIDENCE; REVISE (wording) |
| R-09 | Annotation. Kansai with Ririka is **light**: about one Ririka-addressed segment in five carries a verified marker (VOX concordance: at least 14 of 65). Her interior narration is standard Japanese. | RS-07; S (counts) | unchanged |

**Erratum proposals changed:**
- **E-03:** now additive, as in R-14 above.
- **E-12:** the proposed text "Polite frame persists; plain only in disclosure" becomes "Polite frame dominates; plain finals mainly at peaks of arousal, withdrawn within the turn". The other errata are unchanged.

**Occurrence-register corrections (§2):**
- **OCC-KANADE-031.** "Mock threat 表出る (P0057)" and "緑先輩 in a Kanade line (P0062)" are withdrawn. 表出る is Natsuki's line, and P0062 is Motomu's. Kanade's conduct in the window:
  - P0053: she praises Kumiko's clear teaching while impersonating Natsuki's vague Kansai advice;
  - P0056: no picking fights with the vice-president;
  - P0058: 野蛮な解決方法;
  - P0059 (narration): since the audition their sarcasm has become direct.
  Check: V (P0053-0064).
- **OCC-KANADE-052.** "Presses Mayu not to withdraw (P0085-0086)" is withdrawn.
  - Kanade's only line is P0086: Mayu, as a euphonium player, is naturally a candidate.
  - The withdrawal idea is Mayu's (P0087, P0091). Hazuki pushes back (P0088-0089, P0092, P0094) and Kumiko questions it (P0098).
  - Kanade is silent through P0099, and her reaction is not depicted.
  Check: V (P0084-0099). Removed from KM-7 support (RF-04, RX-01).
- **OCC-KANADE-053.**
  - P0565: Kanade reassures Mayu that three euphoniums made A last year, and jokes that Kumiko gets frighteningly angry at holding back.
  - P0566: the condemnation of holding back is Kumiko's own statement.
  - P0567: Kanade relays it as Kumiko's position (という主張なようです) and pledges 本気でいきましょう.
  - P0568: handshake. The reflection on her V08 conduct is Kumiko's [C].
  - Her own voice on the norm comes only at V12/S04/P0419 and P0443-0445.
  Check: V (P0563-0568). RF-05, RX-02.
- **OCC-KANADE-011.** The core is now P0779-0784 (Rv), as in R-14.
- **OCC-KANADE-016.** Partly verified (V for P0636-0641). The frown reading is as in R-30.
- **OCC-KANADE-041.** V10/S09/P0013-0017 verified. Friends tie her bob into twin tails. Mirei calls her face the "cute type" (P0017).

### R2.4 New rows from the reviews
| Row | Finding (review item) | OCC | Check and result | Disposition | Transition | Affected homes |
|---|---|---|---|---|---|---|
| R-57 | Personal attacks on an office-holder occur, in Y1 toward Vice-President Natsuki before the repair: この人 to Taki (V08/S04/P1196); "what responsibility can 中川先輩 take" (P1204); a weak senior's existence is a sin (P1246); あの人 (P0677). My v0.1 "never" limit is wrong. (RF-03, RS-06) | 017, 024, 025 | V | MATERIAL_CORRECTION (of draft v0.1) | REVISE: limit restricted to Kumiko and Taki and to the post-repair period | Monograph KM-11, §8, §20 |
| R-58 | Direct speech to Taki: two segments, both in the V08 audition (V08/S04/P1196, P1207). V12/S03/P0557 is said to Kumiko about Taki. Taki and Michie sit at the judging table (P1190). He defers judgement to the next audition (P1210). (RF-08, RS-04) | 024 | V | INCREASED_SPECIFICITY | REVISE | Monograph KM-3, §13, §17 |
| R-59 | Crowd avoidance downgraded. At V14/S06/P0049-0050 she walks aimlessly away from the plaza, and the distance she keeps is from insects at the lamps. At V14/S15/P0034-0035 she and Ririka watch fireworks apart from the other second-years, on a small island (P0036). (RF-09) | 076, 087 | V | MATERIAL_CORRECTION (of draft) | DOWNGRADE to SITUATIONAL_CHOICE | Monograph §14 |
| R-60 | Arrival and entry motive. She heard Kitauji at Nationals in Nagoya in person and rewatched the DVD (V08/S02/P0470). She knows Asuka only by epithet (P0468, P0473), and Kumiko supplies the name (P0474). In Y2 she still says あの赤眼鏡の先輩 (V12/S03/P0570). She judges Asuka outstanding and better than Kumiko (P0572). The stated motive is [B]; flattery aimed at Kumiko is a rival reading. (RX-08) | 001, 063 | V | NEW_EVIDENCE; RIVAL_INTERPRETATION | STRENGTHEN | Monograph §0.6, §5.6, §21 |
| R-61 | Recognition test (KM-10). Breach instances: V08/S04/P1265-1268; V09/S04/P1424-1425; V14/S14/P0565-0568. Non-breach contrasts: V08/S03/P0708-0709 (後輩はみんな好き called ずるい); V11/S04/P0770-0771 (温情？); V14/S06/P0031. A teacher as source is untested. (RS-05, RX-13) | 010, 026, 036, 055, 075, 085 | V | ADDED_CONTEXT | PRESERVE (CANDIDATE_POLICY) | Monograph KM-10, §20, §23 |
| R-62 | Strategic vs personal inquiry. The day-0 questions are all threat-relevant: why she transferred (her parents' job moves), whether she will move again, why Kitauji, whether she wants contest results (V11/S02/P0818-0826). Kumiko reads Mayu's smile as "I am no threat" [C] (P0827). (RS-09, RX-06) | 047 | V | INCREASED_SPECIFICITY | REVISE | Monograph KM-8 |
| R-63 | Knowledge-item content. Natsuki's grief to Tomoe (V08/S04/P0962-0963). Kumiko's middle-school story and Natsuki's background (P1105-1107). Mayu's reunion and happy-ending motive (V14/S06/P0089-0098). Mayu's question to Kumiko (V14/S10/P0040), Kanade's ironic reply (P0041) and her noticing first that Kumiko was cornered (P0042). (RS-03) | 018, 022, 077, 079 | V | ADDED_CONTEXT | PRESERVE | Monograph §0.7, §18 |
| R-64 | V12 Kansai bench, specifics. The Y1 audition came before the Kyoto contest (V12/S03/P0568-0569). The tubas in A went from two to four, with Satsuki and Kamaya Suzume added for balance (P0574). Kumiko summarizes, and Taki's preferences at Kyoto are set against pandering to the contest (P0576-0577). The P0579 rhetoric. Suspicion that the soli went to Mayu as a third-year memory (P0584). Second-year factions; the seniors' blind trust (P0588). (RS-02) | 063 | V | INCREASED_SPECIFICITY | STRENGTHEN | Monograph §0.4, KM-1, KM-5 |
| R-65 | Natsuki care after the repair. A tissue for the crying Natsuki during Tomoe's speech (V09/S05/P0253). Natsuki's gratitude, "because you two were here", and Kanade's covered mouth and wavering eyes (V09/S04/P1424-1425). The retired Natsuki picks a café Kanade had mentioned (V10/S10/P0036; Nozomi-focalized hearsay). (REV-F optional; RX O-1) | 036, 090, 091 | V | NEW_EVIDENCE | STRENGTHEN | Monograph §9.3, §14 |
| R-66 | Midori's typology and the jellyfish image. Kanade recounts Midori's animal comparisons to Reina, and Midori calls her cat-like (V11/S03/P0530-0534). Mayu as a jellyfish, beautiful but stinging up close, borrowed from 緑先輩 (V12/S03/P0550-0553). (REV-F optional) | 093, 094 | V | NEW_EVIDENCE | PRESERVE | Monograph KM-4, §6 |
| R-67 | Mayu asks Kanade to teach her and says she wants to be closer. Kanade thanks her, then declines: there is nothing to teach (V12/S03/P0133-0137). (RS-12; REV-F §12 bound) | 095 | V | NEW_EVIDENCE | PRESERVE | Monograph §0.8, §12 |
| R-68 | Camp interior. She wants to tease Kumiko, finds her away with drum major Reina, and feels bored (V14/S06/P0048). Mayu offers to change anything disliked. Kanade inwardly finds that silent pressure (そういうところが嫌) and says そのままでよろしいのでは (P0074-0076). (RX-05; RS-12) | 076, 077 | V | NEW_EVIDENCE; RIVAL_INTERPRETATION (sincere vs brush-off) | PRESERVE | Monograph KM-6, §0.8, §21 |
| R-69 | Gold day. Asked whether she never came to like Mayu, she answers いえ at once (V14/S10/P0072-0074). Concession and 完敗です. Mayu's "no winning or losing" misses the point, and she is defeated by results (P0076-0077). (RX O-2; REV-F optional) | 080 | V | NEW_EVIDENCE (affective layer [G]) | PRESERVE | Monograph KM-7, §21 |
| R-70 | Liking declaration, then mock crying as a routine with Kumiko (V11/S03/P1102-1105). Shoulder-length black hair with a sweet scent; she hides behind Kumiko and declines Mayu's given-name offer (V11/S03/P0244-0248). (RX-13; RS-11) | 049, 051 | V | NEW_EVIDENCE | PRESERVE | Monograph KM-6, KM-10, §0.9 |
| R-71 | Appearance as the prose gives it, always [C]: V08/S04/P0963 (cat-like eyes), P1249 (legs), P1264 (symmetrical bob disordered); V11/S03/P0244, P0531; V10/S09/P0017; V12/S04/P0442 (white socks). (RS-11) | 018, 025, 026, 041, 049, 067, 093 | V (all in displayed windows; wording confirmed by non-display check) | ADDED_CONTEXT | PRESERVE | Monograph §0.9, §1 coverage (Identity → Partial) |
| R-72 | Successor-era claims. She is more adroit than Kumiko (器用, V14/S14/P0558). Friction ethic, and Ririka's stomach (P0560). 右腕 (P0563). "I like that about you" (P0565) draws flustered self-praise and a blush. (RX O-3; RS-05) | 085 | V | INDEPENDENT_CONFIRMATION | PRESERVE | Monograph §5.4, KM-10 |
| R-73 | Proximity-test sequence. The 久美子先輩 switch comes at P0697. Liking question at P0701, effort reframe at P0704. Kumiko's answer at P0708. "Isn't that answer sly?" at P0709. Apology at P0713. (RS-04) | 010 | V (P0696-0713) | INCREASED_SPECIFICITY | PRESERVE | Monograph §0.6 E3, KM-4 |
| R-74 | Audition and stairwell sequence: P1186 miss; P1193, P1197 Natsuki; P1198, P1204 Kanade; P1205 dragged out; P1207 to Taki; P1210 deferred judgement; P1227-1231 accusation and withdrawal threat; P1250 artificial sweetness; P1264 disordered bob; P1265-1268 recognition; P1277-1281 apology and first 夏紀先輩. (RS-04, RX-04) | 024, 025, 026 | V | INCREASED_SPECIFICITY | PRESERVE | Monograph §0.6 E7–E8 |
| R-75 | Y2 stamping on Kumiko's behalf (V12/S04/P0418). (RX O-4) | 067 | V | NEW_EVIDENCE | PRESERVE | Monograph §15 |
| R-76 | Post-repair seating. Kanade and Natsuki settle seats so Natsuki sits beside Kumiko, and Kumiko guesses seniority deference [C] (V09/S04/P0327). This is outside selection. (REV-F optional) | 096 | Rv | NEW_EVIDENCE (bounding) | PRESERVE | Monograph KM-1 transfer limits |
| R-77 | Y1 technique request. 黄前先輩; she asks Kumiko about a slur that will not go smooth and notes the advice in her score; Kumiko judges her good at relying on others [C] (V08/S03/P0245-0251). (REV-F optional) | 097 | Rv | NEW_EVIDENCE | PRESERVE | Monograph §14, §16 |

**New occurrences (monograph §22):**

| ID | Locator | Foc. | Situation | Check |
|---|---|---|---|---|
| OCC-KANADE-090 | V10/S10/P0036 | No | Retired Natsuki picks a café Kanade had recommended | V |
| OCC-KANADE-091 | V09/S05/P0253 | K | Tissue for the crying Natsuki | V |
| OCC-KANADE-092 | V10/S12/P1106-1111 | K | Her ensemble group second in both votes; not chosen | V |
| OCC-KANADE-093 | V11/S03/P0530-0534 | K | 緑先輩; Midori's typology; "cat-like" | V |
| OCC-KANADE-094 | V12/S03/P0550-0553 | K | Jellyfish image of Mayu borrowed from 緑先輩 | V |
| OCC-KANADE-095 | V12/S03/P0133-0138 | K | Declines Mayu's request to teach her | V |
| OCC-KANADE-096 | V09/S04/P0327 | K | Seating deference | Rv |
| OCC-KANADE-097 | V08/S03/P0245-0251 | K | Slur question; 黄前先輩 | Rv |

**Declined.** O-8 (the second-years' protest, V12/S03/P0634-0636) is not adopted. It is optional context, not a contested or load-bearing locator, so under A4 it was not opened.

### R2.5 Effect on §6 (qualification recommendation)
- The recommendation is **unchanged**: QUALIFIED_PENDING at Tier A, bounded to April Y1–March Y2.
- §6.4 named E-03 and D-10 as open locators.
  - D-10 is now resolved: the Midori address switch is one-way.
  - E-03 is narrowed to V08/S03/P0810-0822.
  - A new open item is added: the scene of Midori's address switch is not located.
- The decisive conditions in §6.2 are unaffected. The corrections in R-05, R-57 and OCC-052/053 change mechanism limits and support. They do not remove any mechanism.
- Acceptance still requires separate self-containment and fidelity reviews of monograph v0.2.

### R2.6 Limits added in this round
- **Reaction gaps:**
  - Kanade's reaction to Mayu's first withdrawal idea is not depicted (V11/S04/P0087-0099).
  - Her reaction to the ensemble-contest result is not depicted (V10/S12/P1106-1111).
- **Not asserted:**
  - who played the soli at Nationals;
  - the month of Nationals, which was not found by keyword in the ranges checked and is carried from the specialists' chronology.
- **Keyword-hit only (no display in this round):**
  - V14/S06/P0008 and P0022 (camp and audition);
  - V14/S15/P0001-0004 (Okinawa);
  - V14/S12/P0002 (November).
- **Reviewer-checked only (Rv):**
  - V08/S03/P0779-0784;
  - V09/S04/P0327;
  - V08/S03/P0245-0251;
  - V08/S04/P0321-0324;
  - V11/S02/P0442;
  - V14/S14/P0107;
  - V14/S02/P0097-0099;
  - V12/S03/P0982.
- **Specialist only:** the voice-concordance figures were not recounted. The monograph attributes them to the voice specialist (§0.10).
- **Bound:** V14 cumulative reading stands at 14.6%, over the ~10% bound (R2.2).
