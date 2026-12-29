---
title: "REV-F-YUUKO — fidelity review of the Yoshikawa Yuuko character monograph draft v0.1"
artifact_id: REV-F-YUUKO
artifact_type: macrp_fidelity_review
run_id: HIBIKE-MACRP-2026-12-A
participant_role: "Reviewer A — fidelity (MACRP protocol §10.1; initiation §5.5.1 acceptance item 2; generic method §17)"
subjects: [Yoshikawa Yuuko]
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
reviewed_artifact:
  path: drafts/YUUKO/HIBIKE_YUUKO_CHARACTER_MONOGRAPH.md
  sha256: ecfb7586b5fb87663cf46390ab8fd669c106ddaa3a7b6b4c22e11c7a74b105aa
  companions_read:
    - path: drafts/YUUKO/INT-YUUKO_RECONCILIATION.md
      sha256: fd82d9e9403438e118cf8bac21657a483b7f7377ab14db61cf32a2581296b933
    - path: drafts/YUUKO/INT-YUUKO_LEDGER_CHANGES.md
      sha256: 3080aad37289ba5a6c62900cd64e40ee0750ec218fb7175d0af0c4ccb32eb63d
---

# REV-F-YUUKO — fidelity review of the Yuuko monograph draft v0.1

Notation. Locators are `HIBIKE-VXX / SNN / P####`; inside tables the series prefix is dropped (`V09/S05/P0029`). Focalizers: K Kumiko, N Natsuki, Mz Mizore, Nz Nozomi, R Riko, T Takuya, H Haruka, Y Yuuko. Japanese cues are kept to 20 characters or fewer. "Draft" means the reviewed monograph. "Contradicted" after `INSUFFICIENT_EVIDENCE` means the cited source passage says something different from the draft's claim, not merely that support is thin.

## 1. Receipt

**Role.** REV-F-YUUKO, Reviewer A (fidelity) for the Yuuko monograph draft, stage 4 of run HIBIKE-MACRP-2026-12-A. I am not the draft's author and had no part in wave 1 or in integration.

**Context separation.** Independent subagent context. I received no coordinator or integrator diagnosis beyond the frozen packets and amendments listed below. I did not see any other reviewer's work.

**Packets read and verified (SHA-256 matched before use).** `packets/COMMON_PACKET_W2.md` (40eb9593…0c1); `packets/COMMON_PACKET.md` (52dc497c…b31b); `packets/AMENDMENT_A1.md` (da9f892a…bf08); `packets/AMENDMENT_A3.md` (f9b76c8a…f642); `packets/REV-F-YUUKO.md` (f59fb505…2bb5). During the task the coordinator delivered **Amendment A4** by message; I checked `packets/AMENDMENT_A4.md` against the stated hash (f4c38a14…4fb8, matching) and applied it from that point on (see source ranges below).

**Draft and companions.** The draft's SHA-256 matched the brief before I began and again before writing this file. I read the draft in full, `INT-YUUKO_RECONCILIATION.md` in full and `INT-YUUKO_LEDGER_CHANGES.md` in full. I edited none of them.

**Governance read (read-only).** `MANGA_ANIME_MULTI_AGENT_CHARACTER_RECONSTRUCTION_PASS_PROTOCOL.md` §7–§10; `GENERIC_CHARACTER_RECONSTRUCTION_METHOD.md` §14–§19.

**Baseline artifacts.** None opened. I therefore did not verify the reconciliation register's "baseline claim" column; my spot-check (section 5) tests whether the source supports each disposition, taking the integrator's statement of the baseline claim as given.

**Findings, other drafts, probes.** I did not open any specialist finding record, any other draft, `coordinator/` or `probes_custody/`, the web or git. One disclosure: at the start, to check that my output path was free, I ran a directory listing of `findings/` piped through a filter for the string `REV-F`; it returned nothing, and no other file name was displayed to me. Before writing I confirmed the path again by testing that exact file name only.

**Scratch isolation (A3).** (a) I never listed, used or opened the runtime's shared session scratchpad or any subfolder of it. (b) I never opened, read or ran any file there; I never saw a file named `draw.py` or a folder named `pd3`. My only helper is `_scratch/REV-F-YUUKO/win.py` (a paragraph-window printer that logs each range to `_scratch/REV-F-YUUKO/readlog.txt`), created by me in my private folder.

**Source ranges actually read.** Before A4 arrived I read V10/S13 P0001-P0050 and P0060-P0086 (the Yuuko-focal section, as one decisive scene; 77 paragraphs). Everything after that followed A4: only cited, contested or load-bearing paragraphs, or name-search hits for my own sample, with at most about five paragraphs of context on each side. One exception: to identify the setting of V01/S05/P0691 I read V01/S05/P0683-P0685, three paragraphs beyond the ±5 limit. Grep displays used only to locate lines (locator lists, or a truncated single line) are not counted as reading.

| Volume | Ranges read (section / paragraphs) | Paragraphs | Share |
|---|---|---|---|
| V01 | S05 P0244-P0254, P0262-P0270, P0349-P0359, P0655-P0663, P0683-P0694 | 52 | 1.7% |
| V02 | S02 P0626-P0630; S03 P0673-P0677, P0699-P0703, P0707-P0716; S04 P0234-P0244, P0247-P0253, P0312-P0315, P0321-P0331, P0372-P0376, P0413-P0423, P0430-P0436, P0718-P0727 | 91 | 3.4% |
| V03 | S02 P0555-P0566; S03 P0122-P0128; S04 P0647-P0657, P1160-P1165 | 36 | 1.2% |
| V04 | S07 P0006-P0011, P0082-P0084, P0088-P0096; S10 P0038-P0040, P0044-P0048, P0050-P0055, P0062-P0066; S11 P0096-P0099; S12 P0008-P0012, P0018-P0022, P0038-P0040 | 54 | 2.5% |
| V07 | S01 P0820-P0830, P1005-P1015; S02 P0553-P0561 | 31 | 1.9% |
| V08 | S02 P0256-P0258, P0264-P0267, P0538-P0541; S03 P0619-P0625, P1060-P1066; S04 P0222-P0226, P0495-P0505, P0512-P0523, P0884-P0894 | 64 | 1.9% |
| V09 | S02 P0099-P0101; S03 P0221-P0226; S04 P0174-P0180, P0260-P0270, P0494-P0501, P0506-P0521, P0532-P0534, P0539-P0546, P0640-P0650, P1086-P1091, P1306-P1317; S05 P0024-P0034, P0040-P0042, P0064-P0074, P0077-P0079, P0148-P0157, P0338-P0348, P0350-P0357 | about 148 | 4.6% |
| V10 | S01 P0056-P0060; S07 P0052-P0056, P0070-P0074; S10 P0001-P0003, P0026-P0035; S12 P0672-P0682, P0685-P0689, P0695-P0710, P0722-P0726; S13 P0001-P0050, P0060-P0086 (pre-A4) | 142 | 6.0% |
| V11 | S03 P0309-P0313; S04 P0120-P0125, P0806-P0810 | 16 | 0.5% |
| V12 | S02 P0275-P0277, P0290-P0300, P0313-P0315, P0649-P0654, P0716-P0731, P0737-P0740; S03 P1167-P1171; S04 P1197-P1202 | 54 | 1.6% |
| V13 | S02 P0072-P0076, P0178-P0182, P0216-P0221, P0840-P0844, P0895-P0903, P0925-P0927, P0940-P0943, P0989-P0991, P1035-P1044; S03 P0001-P0011, P0066-P0071, P0318-P0328, P0602-P0605, P0665-P0668; S04 P0071-P0080, P0233-P0239, P0318-P0322, P0326-P0333, P0340-P0354, P0358-P0363, P0375-P0377, P0381-P0390, P0399-P0403, P0413-P0416, P0422-P0426, P0432-P0435, P0440-P0446, P0452-P0454, P0487-P0491, P0540-P0543, P0566-P0570, P0630-P0634, P0679-P0688, P0701-P0711, P0736-P0740, P0755-P0766, P0778-P0780, P0816-P0821; S05 P0013-P0021 | 253 | 9.2% |
| V14 | S07 P0001-P0009, P0046-P0050, P0081-P0094, P0099-P0103, P0108-P0112; S12 P0015-P0019; S13 P0039-P0043 | 48 | 2.2% |

No volume exceeds the W2 bound of about 10%. V05, V06 not opened (the draft states Yuuko is absent there; I did not test that). V09 count includes seven nonexistent paragraph numbers requested while resolving a bad locator (S05 P0640-P0646).

**Order of reading.** For every claim I read the draft's statement first and then the source window. I had no access to the baseline, so no baseline interpretation preceded any source reading.

**Auto-loaded instructions observed.** The workspace `AGENTS.md` (file placement and version-control rules), the user's auto-memory index (notes on unrelated projects), a git-status snapshot of an unrelated branch, and a commit-attribution reminder (not applicable; no git used). None is evidence and none overrode the packets.

**Latent-knowledge statement.** I recognise *Sound! Euphonium* as a widely known work with adaptations, and I have general background familiarity with its cast. I did not use recalled events or details as evidence; every judgment below rests on a source window listed above or on the draft's own text. Where I needed a fact (for example that 川島 is a junior in Kumiko's year) I took it from the source (V09/S05/P0342-P0343).

**Observed model and effort settings.** The runtime exposes the model identifier [model identifier withheld: operator rule, no model identifiers in repository artifacts; as recorded by the participant; matches the owner-specified model: yes]. Effort: UNKNOWN.

## 2. Sampled scope

**Checked.** 110 rule-table rows across every section of the draft that carries a locator: the state table and identity block (§2), wants/fears/shame/identity claims (§5), attention (§6), all twelve mechanisms YM-01 to YM-12 (§7), repair modes (§8), care and romance (§9), blind spots (§11), the voice model and every row of the voice table (§12–§13), the preference table and ordinary-life claims (§14), embodied behaviour (§15), music and authority (§16–§17), parts of the relationship matrix and negative constraints (§19–§20), and the evidence matrix entries behind them (§22). I also tested ten uncited occurrences (section 4) and twenty reconciliation rows (section 5).

**Not checked.** I did not verify: the remaining V13/S02 Y1 flashback lines the integrator marked verified (P0458-P0473, P0479-P0489, P0593-P0600, P0630-P0638, P0824-P0839, P0874-P0894); V13/S03 P0035, P0099-P0102, P0139-P0152, P0250-P0265, P0296-P0316, P0374-P0427; V13/S04 P0064-P0070, P0113-P0114, P0230-P0232, P0307, P0567 context; V08/S02/P0104-P0142 (Reina "good terms"); V07/S01/P0235-P0273, P0403-P0408; V09/S02/P0214-P0217; V09/S04/P0525, P0547 onward; V10/S07 Asuka lines other than P0072; V10/S01 P0097-P0106; V12/S02 P0640-P0648 and the vocals claim; V14/S07 part-time job and licence camp; the V13/S02/P0835 私 drift; Yuuko's absence from V05–V06; and every baseline artifact. A4 prevented me from widening windows where a claim's support lay outside ±5 paragraphs; those cases are recorded as `NEEDS_TARGETED_SOURCE_REVIEW`.

**What this sample cannot show.** It is a targeted, claim-led sample, not exhaustive verification. Corpus-wide absence claims ("no verbal apology", "never with juniors", "in every state") cannot be confirmed by targeted windows; I report them as bounded. My apology check was a short word search limited to Yuuko-heavy sections plus four hits read in context.

**Boundary and selection (task 1).** Every locator I resolved lies inside HIBIKE-V01–V14; none points to V05–V06 or to paratext. One locator does not resolve at all (V09/S05/P0643-P0645; V09/S05 ends at P0391). No mechanism depends on reading most of a volume or arc. The claims that would need a reread to establish as stated are the universal absence/presence claims noted above; the draft mostly hedges them, and the remaining ones are flagged in the table.

## 3. Rule-by-rule table

### 3.1 Metadata, identity and states (§1–§2)

| Claim (draft §) | Locators checked | Status | Bound or reason |
|---|---|---|---|
| Focal access: Yuuko focal only in V10/S13; named focalizers elsewhere (§1) | V10/S13/P0008, P0032, P0039 (Y); V10/S10/P0001-P0003, P0035 (Nz); V10/S07/P0053 (H); V04/S10/P0040, P0062 (Mz); V04/S12/P0012, P0039 (T); V04/S07/P0011 (R); V13/S02-S05 windows (N); V14/S07/P0048, P0112 (N) | PASS_WITH_BOUND | Every window I read agrees; not every section was checked |
| Minami origin; six years with Mizore (§2) | V10/S13/P0048 | PASS | — |
| Middle-school acquaintance with Natsuki (§2) | V13/S02/P0219 | PASS_WITH_BOUND | Natsuki's narration places Yuuko as a "friend of a friend" level acquaintance (サブ友達); the bond is weak before Kitauji |
| Same university as Natsuki and Nozomi, "private", "different department" (§2; OCC-084) | V11/S04/P0123; V14/S07/P0006 | NEEDS_TARGETED_SOURCE_REVIEW | Same university and the girls' band are supported. "Private" and "different department" are not at the cited locator; give a locator or drop (RF-11) |
| `YUUKO@Y1_OLD_REGIME` valid_until "Taki's arrival (two years before V01)" | Draft §1 temporal layers; V10/S13/P0048 sequence | INSUFFICIENT_EVIDENCE — contradicted | By the draft's own layering (V01–V04 = her Y2), her Y1 is the year before V01 and Taki arrives at V01's start (RF-10) |
| `YUUKO@Y2_KAORI_PARTISAN` does not know "Kaori's private concession to Reina" | V01/S05/P0684-P0691 | INSUFFICIENT_EVIDENCE — contradicted | At the re-audition Kaori declines and tells Reina she should play; Yuuko, beside her, is visibly surprised (P0691). She witnesses the concession (RF-05) |
| `YUUKO@BUCHO_DESIGNATE`: learns at the meeting that Natsuki is vice (P0018); Natsuki already knew of Yuuko's appointment (P0022) | V04/S12/P0018-P0022 | PASS_WITH_BOUND | P0018 confirmed. P0022 says Natsuki was startled "when she heard" Yuuko was president; when that was is not stated. P0019 shows that Natsuki knew of her own vice appointment and did not tell Yuuko (RF-14) |
| `YUUKO@BUCHO_POST_KANSAI`: her own Asuka theory | V09/S05/P0353 | PASS | [C], correctly labelled |
| `YUUKO@RETIRED_Y3`: retired when routing the invitation | V10/S12/P0700-P0708 | PASS | Defers to 部長のアンタ (P0708) |
| `YUUKO@UNI_MAINLINE` evidence includes OCC-087 (V12/S04/P1200) | V12/S04/P1200 | INSUFFICIENT_EVIDENCE — contradicted | P1200 is Kumiko's recollection, in V12, of Yuuko hiding tears and rallying the band after the V09 Kansai result. It re-presents OCC-051/053; it is not a university-state occurrence (RF-02) |
| `YUUKO@UNI_ENDSTATE` (V14/S07) | V14/S07/P0001-P0009, P0081-P0112 | PASS_WITH_BOUND | Part-time job and licence camp not checked |

### 3.2 Thesis, wants, fears, shame, identity, attention (§3, §5, §6)

| Claim | Locators checked | Status | Bound or reason |
|---|---|---|---|
| "Never shown to apologise in words" (§3; §8) | Apology-word search in Yuuko-heavy sections; hits in context at V02/S04/P0314, P0374-P0375; V13/S02/P0899; V13/S04/P0237-P0239; V14/S07/P0093; also V09/S04/P0645 | PASS_WITH_BOUND | No Yuuko apology found in what I checked (P0899 is Natsuki's; P0314 Mizore's; P0374 Nozomi's). She tells Yume not to apologise (V09/S04/P0645) and counsels a junior to apologise (V13/S04/P0387). The draft correctly keeps the generalization a HYPOTHESIS |
| Thanks shown "late, in writing, through third parties, or inside a joke" (§3) | V10/S13/P0045-P0050; V13/S04/P0347 | PASS_WITH_BOUND | At graduation she thanks Mizore directly and at length in speech (P0050); retired, she tells Natsuki to her face that Natsuki helps her (V13/S04/P0347). "Late" covers both; the thesis should say direct spoken thanks occur with Mizore |
| 「うちは？」 (OCC-021) | V02/S04/P0326 | PASS | The exact paragraph is P0326 |
| 「届いていたのか」; fear she cannot name; denial | V10/S13/P0032-P0039 | PASS | [A], Yuuko-focal |
| 「希美には勝たれへん」, joke-coated | V02/S04/P0422-P0423 | PASS | She says it laughing (P0422) |
| Minami silver/bronze; evaluation sheets | V02/S03/P0700-P0702 | PASS | [C] |
| Tells crying junior she knows everything | V13/S04/P0383 | PASS | N-focal |
| National gold as office stance | V07/S01/P1012; V08/S02/P0541 | PASS | — |
| Wants to keep playing at university (Y1); diversification; guitar partly because Natsuki plays | V04/S10/P0046; V13/S04/P0326-P0333 | PASS | P0326 dates the diversification to when Nozomi and others quit (Y1): it is revealed, not new |
| Endings; Kaori's adult change | V13/S04/P0702-P0705, P0071-P0079 | PASS | OCC-073 was S-only in the draft; now verified |
| Shame signs: red ears (V02/S03/P0716; V09/S04/P0540), blush and 何が？ (V04/S10/P0063-P0065), cough and flush (V04/S12/P0010-P0012), curve mirror, signature | Same, plus V09/S04/P0541 | PASS_WITH_BOUND | The V09 red ears are at P0541, not P0540 |
| Identity claims | V08/S04/P0498; V02/S04/P0418; V13/S04/P0320, P0360; V13/S02/P0902; V13/S05/P0018; V14/S07/P0084-P0086 | PASS | V14 rejections are at P0084 and P0086 |
| Notices Mizore's panic pattern | V02/S04/P0249 | PASS | — |
| Pre-empts conflicts (Natsuki's credit) | V13/S04/P0341-P0342 | PASS | [B] |
| Asuka comparison denied | V08/S04/P0500-P0504; V09/S04/P0507 | PASS | P0500 also shows her citing Asuka as precedent |
| Sees value early (Natsuki's remark) | V10/S10/P0030 | PASS | Utterance in Nozomi's section, [B] |
| Predicted Mizore's music-college choice (OCC-071) | V13/S03/P0320-P0327; V04/S10/P0050-P0055 | PASS_WITH_BOUND | V13/S03 is her after-the-fact claim of understanding [C]; the only dated prior "prediction" is the Y1 remark, which she calls 勝手なイメージ |
| 律義に returns greeting | V10/S13/P0021 | PASS | — |

### 3.3 Mechanisms (§7)

| Rule | Locators checked | Status | Bound or reason |
|---|---|---|---|
| **YM-01** Protective escalation routed by cost | V01/S05/P0244-P0270; V02/S04/P0234-P0253, P0413-P0416; V03/S02/P0555-P0562; V09/S04/P0174-P0179; V10/S12/P0674-P0708; V12/S02/P0721-P0730, P0739; own sample V07/S01/P0828-P0829 | PASS_WITH_BOUND | Core arbitration by state holds. (a) The V01 inhibitors include the president's calming hand, which she shakes off (P0244), as well as Kaori's (P0250-P0251). (b) "Unfounded" favouritism accusation: she cites a rumoured link between Reina's father and Taki (P0262); call it rumour-based. (c) The adverse OCC-043 is not "private": a dinner-table dispute visible to others, with Yume caught between them, ended by Tomoe's intervention and mutual bows (P0175-P0177). The disconfirmer needs a definition of "public" (RF-12) |
| **YM-02** Office fusion and load absorption | V09/S04/P0494-P0521, P0532-P0546, P0650; V13/S04/P0434, P0444-P0446; V10/S13/P0082-P0083 | PASS_WITH_BOUND | Fusion, contest, status claims and 部長の私 (P0533) confirmed. "Accepted a stop only when Natsuki forced one": compliance is not depicted in P0516-P0521 or P0542-P0546. Natsuki asks Kumiko to make sure she returns to her room (P0520), and next day says she would not listen (P0650) [B]. The compliance moment needs targeted review (RF-09). Optional: P0506 shows a joint resolution, taken after watching Asuka, not to load one person, which she breaks |
| **YM-03** Long-horizon institutional design | V09/S05/P0026, P0029, P0033, P0338-P0357; V10/S12/P0700-P0702; own sample V08/S04/P0889-P0890 | PASS_WITH_BOUND | P0351 is not a planned office: she reveals that the existing 黄前相談所作戦 was her strategy to give Kumiko influence over the next cohort |
| **YM-04** Effort ethic, grudging merit concession | V02/S03/P0673-P0677, P0699-P0716; V09/S05/P0029; own sample V01/S05/P0684-P0691 | PASS_WITH_BOUND | The P0712 concession is confirmed. Uncited V02/S03/P0677, in the same conversation, has her insist she was absolutely not wrong about the prefecture incident (絶対間違ってへん) and that she still thinks Kaori should play. The concession is goal-conditional necessity coexisting with maintained preference, not a retraction (RF-04) |
| **YM-05** Selective motive disclosure | V10/S13/P0026-P0036; V13/S02/P0840-P0843; V04/S10/P0044-P0046; V13/S03/P0326-P0327 | PASS_WITH_BOUND | Confirmed. Refinement: she voices a generic motive to Mizore herself (Mizore makes people want to help her, P0030); denial follows only when Mizore personalises it (P0031-P0036). She discloses her motive to Natsuki (talent and hard work, V13/S03/P0327), which supports the routing rule |
| **YM-06** Need to be counted, met by being chosen | V02/S04/P0326, P0423; V10/S13/P0039-P0045; V13/S04/P0755-P0760 | PASS | — |
| **YM-07** Contest-then-concede; objection to being decided for | V08/S04/P0495-P0517; V09/S03/P0221-P0224; V13/S02/P1035-P1044; V09/S04/P0539-P0541; V09/S05/P0355-P0356 | PASS_WITH_BOUND | Objection to being decided for: PASS. V08: the plan change at P0517 is Kumiko's inference (のだろう); visible conduct is writing on the calendar with puffed cheeks. V09 compliance: see YM-02. "Never to Natsuki's face in office" is bounded by V09/S05/P0355-P0356: still president, in Natsuki's presence, she denies meaning her and then endorses having someone like her who forcibly stops you (RF-09) |
| **YM-08** Overload withdrawal, Natsuki-gated | V13/S04/P0375-P0377, P0399-P0403, P0413-P0416, P0422-P0426, P0432-P0435, P0440-P0446, P0452-P0454; V13/S04/P0340-P0354 | PASS (behaviour); INSUFFICIENT_EVIDENCE (scope split) | The courtyard sequence is confirmed paragraph by paragraph. But "both say she could have managed alone (P0349, P0351)" is on the Y3-winter walk, after talk of how she managed the year's disputes (P0340-P0347, P0353). The referent is Natsuki's help in general, not the courtyard night. The only courtyard-night support for in-the-moment self-sufficiency is Natsuki's represented thought (P0445) [B]. Her spoken (P0349) and written (V10/S13/P0083) self-reports therefore conflict on the same scope; the adopted scope split is unsupported (RF-01) |
| **YM-09** Credit deflection; rule enforced on others | V04/S10/P0063-P0065; V10/S13/P0036-P0045; V13/S04/P0736-P0740; V13/S05/P0017-P0018; V12/S02/P0313-P0314 | PASS_WITH_BOUND | 「部長やからね」 is said after retirement (V13/S05/P0018), so the "public credit as president" exception holds in RETIRED_Y3 too, not only in office |
| **YM-10** Tear routing | V13/S03/P0009; V10/S13/P0042, P0063-P0069; V13/S04/P0489-P0490, P0540-P0543, P0446; V09/S05/P0153-P0157; V03/S02/P0557; V13/S05/P0019; V12/S04/P1200 | INSUFFICIENT_EVIDENCE — contradicted (parts) | (a) V13/S04/P0542 is Natsuki recalling her own tears at an animal film with Yuuko; it is not Yuuko's. (b) V10/S13/P0067 is Yuuko teasing Natsuki about crying; Yuuko's own crying rests on Natsuki's retort (P0068) and her minimising reply (P0069). (c) V12/S04/P1200 is a re-presentation of V09 (see 3.1). The rest holds: open tears V13/S03/P0009, V10/S13/P0042, V13/S04/P0489-P0490; concealed V09/S05/P0153-P0157 [B], V03/S02/P0557 [B], V13/S05/P0019 [B] (RF-02) |
| **YM-11** Regret-avoidance by total effort | V09/S05/P0029-P0031; V13/S04/P0358-P0363 | PASS_WITH_BOUND | Confirmed with the [G] tension. Optional: the letter's hindsight lines (V10/S13/P0003), what she could have done better followed by いまさら言うてもしゃあない, bear on the same [G] |
| **YM-12** Junior persuasion | V09/S05/P0064-P0079; V13/S04/P0381-P0387 | PASS_WITH_BOUND | Persuasion confirmed. The adverse "Yume shrinks in her presence (V09/S05/P0643-P0645)" cannot resolve: V09/S05 ends at P0391. The nearest match is V09/S04/P0641-P0647 (camp final day, before the persuasion): Yume apologises repeatedly, near tears, and Yuuko reassures her (そんな謝らんでいいって). It does not show the persuasion landing as pressure. The pressure evidence is V09/S05/P0078 (Kumiko: 荒療治; Yume shrinks further) (RF-03) |

### 3.4 Conflict, care, morality, blind spots (§8–§11)

| Claim | Locators checked | Status | Bound or reason |
|---|---|---|---|
| V01 conflict with Reina; Reina slaps her hand; Kaori apologises | V01/S05/P0244-P0270 | PASS | — |
| Repair: teasing reframe; withdrawal first; routed thanks; public self-correction; staged reconciliation with withheld facts | V02/S04/P0430-P0436; V01/S05/P0659-P0661; V09/S04/P0539-P0541; V09/S05/P0024-P0031; V13/S04/P0387-P0390 | PASS | Optional: add the mutual bows after the dinner-table dispute (V09/S04/P0177) as a nonverbal repair, prompted by Tomoe |
| Mizore care: parfait unasked; first pick; light guarding; Natsuki's "parent" line; Nozomi's "parent position"; restraint at university | V13/S03/P0001-P0009; V14/S07/P0099-P0110; V13/S02/P0072-P0075; V10/S01/P0058; V12/S02/P0737-P0739 | PASS | — |
| Kaori: speaks to her with です/ます and はる, "only with Kaori"; "do not use はる with anyone but Kaori" (§9.2, §12, §13, §20) | V04/S10/P0039; V07/S01/P0821 | INSUFFICIENT_EVIDENCE — contradicted | The attested はる is a referent honorific about Kaori, used while talking to others: to Mizore (V04/S10/P0039) and to Natsuki and Kumiko (V07/S01/P0821). Use in direct address to Kaori is not shown at the cited locators (RF-07) |
| Romance: dating view; "No romantic history is depicted" (§9.6) | V13/S03/P0066-P0071 | PASS_WITH_BOUND | The dating view (P0070) holds. Natsuki's narration at P0067 reports that boys tend to drop her as a romantic prospect because of her fierce temper, that she has been confessed to several times, and that she refused each time [B]. No scene is depicted, but romantic history is reported (RF-08) |
| Haruka's critique; Asuka's prediction | V10/S07/P0053-P0054, P0070-P0074 | PASS_WITH_BOUND | Asuka's reason is specific: her charisma draws so much support that any leader above her stops functioning (P0072). "Cannot work below the top" loses that mechanism |
| Overestimates Mizore's compliance (V10/S12 prediction disconfirmed) | V10/S12/P0672-P0682, P0722-P0726 | PASS_WITH_BOUND | The ask reaches Mizore through Kumiko, by Yuuko's own routing; Kumiko frames the refusal as refusing Nozomi's invitation (P0725) |

### 3.5 Voice (§12–§13)

| Claim or row | Locators checked | Status | Bound or reason |
|---|---|---|---|
| 私 role-indexed (V04/S12/P0009; V01/S05/P0660; V09/S04/P0533; V09/S05/P0031) | Same; V07/S01/P1008-P1015; V08/S02/P0266 | PASS_WITH_BOUND | Each cited 私 confirmed. But the first concert speech (V07/S01/P1008-P1015) and the presidential self-introduction (V08/S02/P0266) contain no 私; the speech says 今年のうちの目標. 私 is optional inside role frames |
| 〜んさ protest questions | V01/S05/P0249; V02/S04/P0236; V03/S03/P0128 | PASS | The V03 instance is banter-protest to Natsuki, not peak anger |
| Standard feminine forms at indignation peaks | V13/S04/P0402, P0736, P0764; V03/S02/P0562; non-peak: V09/S03/P0224, P0226; V12/S02/P0651-P0653, P0717, P0739; V13/S02/P0896, P1039; V14/S07/P0084 | PASS_WITH_BOUND | Attested at peaks, but equally frequent in calm or playful speech, so a weak indicator. The draft's "tendency, not a rule" hedge is needed; treat peak-indexing as [D] |
| Ironic politeness with Natsuki/Nozomi | V10/S13/P0063, P0065; V13/S04/P0400; V13/S02/P0075, P1043; V09/S03/P0222 | PASS | — |
| Self-status question under correction | V09/S04/P0513; V08/S04/P0498 | PASS | V08/S04/P0498 holds both the question (うちをなんやと思ってんの) and the assertion |
| Role register: feet apart, swallow, rally formula, clap, 私 (V07/S01/P1007-P1015) | V07/S01/P1007-P1015; V08/S02/P0257, P0265 | PASS_WITH_BOUND | Feet apart and swallow (P1011) and rally formula (P1015) confirmed; no 私 or clap in that range; the clap is attested at V08/S02/P0257, P0265 |
| Quiet short turns | V13/S04/P0443; V09/S04/P0507-P0508 | PASS | — |
| 感謝しなさーい; マジエンジェル as her phrase | V12/S02/P0292; V08/S04/P0224 | PASS | Tomoe reports マジエンジェル as Yuuko's phrase |
| Letter: stacked negation, burn request, signature, 部長スイッチ, 自分に酔ってた | V10/S13/P0001-P0006, P0081-P0086 | PASS | — |
| ぜ at V13/S04/P0819 "likely Natsuki's" | V13/S04/P0819-P0820 | PASS_WITH_BOUND | P0820 names Natsuki as the speaker; "likely" can become "is" |
| にゃ slip | V14/S07/P0099-P0101 | PASS | — |
| Row Natsuki | Many above | PASS | — |
| Row Mizore (アンタ only in V02 emergency) | V02/S04/P0313, P0324, P0330 | PASS | — |
| Row Nozomi | V02/S04/P0234-P0243; V10/S12/P0674-P0682; V12/S02/P0721-P0730 | PASS | — |
| Row Kaori | see 3.4 | INSUFFICIENT_EVIDENCE — contradicted | はる (RF-07); です/ます to Kaori not verified |
| Row Reina (アンタ; 高坂; 後輩) | V01/S05/P0245, P0249; V02/S03/P0712; V02/S02/P0628; V12/S02/P0299 | PASS | — |
| Row Kumiko (久美子; 部長のアンタ) | V10/S12/P0700, P0708 | PASS | — |
| Row Juniors: surname + さん "(formal request)" | V09/S05/P0065, P0070; V10/S12/P0687; V09/S04/P0645 | PASS_WITH_BOUND | 川島さん at V10/S12/P0687 is a casual greeting, not a request; アンタ for warmth to Yume confirmed (V09/S04/P0645) |
| Row Adults (猫かぶり) | V13/S04/P0630-P0633 | PASS | — |
| Row Riko/Gotou | V03/S04/P0649 | PASS | Bare surname 後藤 confirmed (own sample) |

### 3.6 Ordinary life and preferences (§14)

| Item | Locators checked | Status | Bound or reason |
|---|---|---|---|
| Household rule; curve mirror; parade gait | V10/S13/P0008-P0012 | PASS | — |
| "Being easily steered (Natsuki calls her an easy mark, V10/S13/P0069)" | V10/S13/P0067-P0071 | INSUFFICIENT_EVIDENCE — contradicted | P0069 is Yuuko's own line contrasting her trickle of tears (チョロ) with Natsuki's gush (ザバー). Nobody calls her an easy mark there (RF-06) |
| Mock exams; same target university | V08/S04/P0519, P0523 | PASS | — |
| Graduation-album committee (V13/S05) | V13/S05/P0013-P0016 | INSUFFICIENT_EVIDENCE — contradicted | The album-committee member is Sumire, who points to the pages she handled (P0015-P0016) (RF-06) |
| Guitar purchase: New Year savings, "choosing the cutest on the spot" | V13/S02/P0940-P0943 | PASS_WITH_BOUND | She asked for something cute; Natsuki recommended the same model as her own; Yuuko decided at once, and Natsuki guesses she meant to follow the advice all along |
| Ice gift split | V12/S02/P0290-P0293 | PASS | — |
| "Sleeps hot and dislikes bulky sleepwear" | V13/S04/P0679-P0688 | INSUFFICIENT_EVIDENCE — contradicted (part) | 寝てるときにごわごわしてるの嫌 (P0686) is Natsuki's line. Yuuko says she is hot in an over-heated room (P0683-P0684) and wears light pastel roomwear (P0681): one situational occurrence (RF-06) |
| Croquette (two states) | V04/S07/P0088-P0096; V08/S02/P0266 | PASS | EXPLICIT_PREFERENCE confirmed |
| Sweet things (crêpe ruse) | V04/S11/P0097-P0099 | PASS | [B] for Natsuki's premise |
| Tea at the drink bar | V13/S02/P0179 | PASS | Habitual narration [B] |
| Pink items | V04/S07/P0083; V12/S02/P0276 | PASS | — |
| Girly dress | V13/S02/P0182; V12/S02/P0276 | PASS | Optional: Natsuki attributes the style to an admired senior from band days (P0182) |
| Cute concept | V12/S02/P0651-P0653 | PASS | — |
| Coloured nails after retirement | V13/S03/P0665-P0668 | PASS | [B] |
| Fast rides, motion sickness | V13/S03/P0602-P0605 | PASS | Reports [B] |
| Guitar wish | V13/S02/P0926 | PASS | — |
| Antwerp Blue as car music | V14/S07/P0048 | PASS | — |
| Dislikes roundabout dealings | V10/S13/P0005 | PASS | — |
| Dating dislike | V13/S03/P0070 | PASS | — |
| Ocean trip wish | V14/S07/P0007-P0009 | PASS | — |
| Mizore first pick; slowing pace | V14/S07/P0101; V10/S13/P0025 | PASS | First pick is framed as a punishment to Natsuki for teasing her |
| Model manners with adults | V13/S04/P0630-P0633 | PASS | — |
| Condiment unattributed | V04/S07/P0006-P0011 | PASS | — |
| Mock-sulk as affection-seeking; deliberate sulk V14 | V13/S02/P1042-P1044; V14/S07/P0087 | PASS | [B]; narration marks V14 sulk as deliberate |

### 3.7 Embodied, musical, institutional (§15–§17), relationships and constraints (§19–§20)

| Claim | Locators checked | Status | Bound or reason |
|---|---|---|---|
| Touch with Natsuki: tackle-hug, chin-grab, forehead poke, head to shoulder | V09/S04/P1313-P1317; V12/S02/P0716-P0719; V13/S04/P0759, P0441-P0453 | PASS_WITH_BOUND | Chin-grab is at P0719, not P0717 |
| Touch with Mizore; Mizore initiates hand-hold; final push | V02/S04/P0312, P0321, P0329; V10/S13/P0040, P0074 | PASS | — |
| Juniors: shoulders; Kumiko's shoulder; junior's hand | V09/S05/P0067, P0357; V13/S04/P0385 | PASS | — |
| Conflict touch; stamping; heel walk; puffed cheeks; trembling fingers; hands behind back | V01/S05/P0246; V02/S04/P0235-P0253; V03/S02/P0561; V09/S04/P0501; V13/S02/P0900; V08/S04/P0517; V08/S02/P0540; V13/S04/P0413; V12/S02/P0314, P0739 | PASS | "In every state" claims remain bounded by sample |
| Clap before command (Takuya likens it to Asuka) | V04/S12/P0039; V08/S02/P0257, P0265 | PASS | — |
| First part on both pieces; Yume's report of Reina's corrections | V09/S02/P0099-P0101; V09/S04/P1089 | PASS | Kumiko asks, Reina confirms |
| 故郷の空 solo | V09/S05/P0065 | PASS | — |
| Part leader; drum major | V08/S02/P0266; V08/S03/P0619, P1065 | PASS | — |
| *Daphnis*: avoidance gives way "after the V02 Kansai success" | V02/S04/P0718-P0726 | PASS_WITH_BOUND | She hears another school (秀大附属) play it during the Kansai contest; the window does not show Kitauji's result first. "Trauma-linked" is [D]; the text calls the piece 因縁深い for Minami alumni (RF-13) |
| Seating decision; others' attributions; self-interest UNSUPPORTED | V09/S04/P0260-P0270, P1089; V09/S05/P0029-P0030 | PASS | — |
| After defeat; plan; blackboard rap | V09/S05/P0024-P0042 | PASS | — |
| Succession; Reina veto | V09/S05/P0338-P0357 | PASS_WITH_BOUND | Consultation office: see YM-03 |
| Open to future leadership (V13/S04/P0709-P0710) | V13/S04/P0707-P0711 | PASS_WITH_BOUND | Implied: Natsuki suggests it, and Yuuko asks whether Natsuki would be vice; she neither accepts nor declines |
| Natsuki's direct thanks; next-day gloat | V13/S04/P0566-P0570 | PASS | — |
| Nozomi cannot scold her | V13/S04/P0233 | PASS | [C] Nozomi |
| Nozomi refuses guitar invitations | V13/S02/P0989-P0990 | PASS | — |
| Reina friction "nothing new" | V09/S04/P1088 | PASS | K interior |
| Negative constraint: V01 protest and Y3 seating not self-interested | V01/S05/P0249-P0262; V09/S04/P0266-P0269 | PASS | — |

### 3.8 Cross-cutting checks (task 2)

- **Separation of evidence kinds.** Largely kept. Three slips: the V08 plan change (Kumiko's inference) and the V09 compliance (not shown) are presented as observed conduct; "Natsuki says … (P0445)" is Natsuki's represented thought, not speech (both [B], but the verb matters for a Natsuki-focal book).
- **V11–V12 / V13 / V14 kept distinct; no backporting.** Kept, except OCC-087 (a V12 recollection of V09 filed under UNI_MAINLINE). The checked dated items (guitar purchase two years before V13 present, V13/S02/P0941-P0943; nails after retirement; Y1 diversification, V13/S04/P0326) are placed correctly.
- **Retellings counted as support.** OCC-006 (three tellings, one occurrence) is handled correctly. V12/S04/P1200 is counted as an independent occurrence and must not be (RF-02).
- **Cue length.** All 82 Japanese cues in the draft are 20 characters or fewer.

## 4. Own-sample results

Ten occurrences of the subject not cited by the draft, found by name search, spread over V01–V10, plus five later legacy references. Each is tested against the draft's predictions.

| # | Locator | Foc. | Occurrence | Draft prediction tested | Result |
|---|---|---|---|---|---|
| S1 | V01/S05/P0352-P0359 | K (overheard) | Asuka says Yuuko really loves Kaori; Kaori says that is nice but often troublesome; Yuuko is irritated all along | YM-01: Kaori devotion becomes a cause that burdens and is restrained by its object | Consistent |
| S2 | V01/S05/P0684-P0691 | K | Yuuko stands beside Kaori when Kaori declines the solo and tells Reina to play; Yuuko's eyes widen | State-table knowledge cell for `Y2_KAORI_PARTISAN`; YM-04 development row | Contradicting (knowledge cell); adds context to YM-04 (RF-05) |
| S3 | V02/S03/P0677 | K | Before conceding on merit she insists she was not wrong about the prefecture incident and still thinks Kaori should play | YM-04 concession "real"; §8 no apology | Bounded: concession without retraction; apology opportunity declined (RF-04) |
| S4 | V03/S04/P0647-P0657 | K | Ignores Natsuki's 練習中やで, goes to 後藤 with news of Asuka's exam result, slaps the desk | Voice table (後藤); §15 slaps on surfaces; band-as-institution care | Consistent |
| S5 | V07/S01/P0820-P0830 | K | In a pink Otohime costume she fantasises about Kaori wearing it; complains about singing with Natsuki in standard form (歌わなきゃならないんだか); she had volunteered for Urashima so Mizore's turtle act could go ahead | YM-01/§9.1 protective accommodation of Mizore; standard forms outside anger; Kaori devotion persisting | Consistent |
| S6 | V07/S02/P0553-P0561 | K | Gushes over Kaori's looks; covers her mouth at once when the former president tells her to be quiet | Deference to seniors; Kaori devotion in office | Consistent |
| S7 | V08/S04/P0884-P0894 | K | First to applaud Tomoe's move to manager, then moves calmly to the next agenda item in です/ます meeting register | YM-03 pre-emption; role register | Consistent |
| S8 | V08/S03/P1065 | K | As drum major, keeps smiling and waving through the end of the parade | Drum-major role; YM-02 public mask | Consistent |
| S9 | V09/S04/P0650 | K | Next day Natsuki tells Kumiko Yuuko is stubborn, cannot rest unless she does everything herself, and would not listen when told to sleep | YM-02/YM-07 compliance after override | Bounded: compliance not shown; Natsuki reports non-compliance [B] (RF-09) |
| S10 | V10/S12/P0687 | K | Casual greeting 今日も川島さんは元気そうやね (no speaker tag; most naturally Yuuko's reply to Midori, P0685-P0686) | Voice-table juniors row ("formal request") | Bounded: surname + さん also in casual address |

Legacy references, all re-presentations or others' perceptions [B], not new conduct: V11/S03/P0311 (Reina claps as Yuuko did), V11/S04/P0808 (Kumiko recalls Yuuko publicly questioning the adviser two years earlier), V12/S03/P1169 (Kumiko remembers her as the ideal president), V14/S12/P0017 (appointed by predecessors), V14/S13/P0041 (a later junior cites Yuuko and Natsuki as an accelerator-and-brake pairing). All consistent with the draft; none should be counted as support.

Summary: six consistent, three bounded, one contradicting. No sampled occurrence breaks a mechanism; the contradiction and two of the bounds expose state-table and qualification errors.

## 5. Reconciliation spot-check

Twenty rows sampled. "Supports" means the source windows I read support the disposition and transition as recorded; baseline-claim wording was not checked (no baseline access).

| Row | Disposition recorded | My windows | Result |
|---|---|---|---|
| R-01 | MATERIAL_CORRECTION: she asserts 判断ミス; only self-satisfaction hedged | V09/S05/P0024-P0031 | Supports |
| R-03 | MATERIAL_CORRECTION: Yume motive is [B]; Yuuko absent P0258-P0272 | V09/S04/P0260-P0270 | Supports |
| R-04 | MATERIAL_CORRECTION of locator to V08/S03/P0622; "Reina concurs (P0624)" | V08/S03/P0619-P0625 | Supports the locator. P0624 is Kumiko reporting what Reina said earlier, and P0625 suggests Reina is absent. LC-03's "Natsuki to Kumiko and Reina" and "Reina's concurrence" need rewording (RF-15) |
| R-08 | ADDED_CONTEXT: shove fells two; arm marked | V02/S04/P0234-P0253 | Supports |
| R-11 | NEW_EVIDENCE: withdraws first | V01/S05/P0655-P0663 | Supports |
| R-12 | NEW_EVIDENCE (S-only): confronts seniors' condescension; hides tears | V03/S02/P0555-P0566 | Supports, bounded: she rebuffs the president's apologetic request as underestimating the juniors (舐めんとって), and the tension dissolves; "condescension" is her frame |
| R-15 | Tears reconciled by object and frame | see YM-10 | Partly unsupported: P0542 misattributed, P1200 a re-presentation (RF-02) |
| R-16 | RIVAL_INTERPRETATION; downgrade to HYPOTHESIS | V14/S07/P0081-P0087 | Supports. Note also V13/S05/P0018, where retired she invokes 部長 herself, which sharpens the contrast |
| R-20 | MATERIAL_CORRECTION of S-PSY: contest-then-concede in V08 | V08/S04/P0495-P0517 | Supports with label bound: the concession is Kumiko's inference |
| R-29 | NEW_EVIDENCE + specificity for V02/S04/P0236 | V01/S05/P0249; V02/S04/P0236; V03/S03/P0128 | Supports |
| R-30 | MATERIAL_CORRECTION scoped to form | see 3.5 | Supports as a tendency only |
| R-37 | Locator correction to V08/S04/P0519, P0523 | V08/S04/P0512-P0523 | Supports |
| R-42 | PERSISTENT_LIMITATION; generalization HYPOTHESIS | apology checks in 3.2 | Supports, within my limited check |
| R-46 | NEW_EVIDENCE: appointment knowledge asymmetry | V04/S12/P0018-P0022 | Partly supports: P0018 and P0019 carry it; P0022 is ambiguous on timing (RF-14) |
| R-47 | MATERIAL_CORRECTION: standing contested, domain-routed, ratified later | V09/S04/P0494-P0501, P0539-P0541 | Supports |
| R-48 | UNRESOLVED_CONFLICT; scope split adopted | V13/S04/P0340-P0354, P0440-P0446; V10/S13/P0083 | Unsupported as resolved: P0349 is not courtyard-scoped (RF-01) |
| R-52 | NEW_EVIDENCE (not verified by integrator): Kaori end-state loss | V13/S04/P0071-P0079 | Supports |
| R-55 / R-66 | V10/S10 is Nozomi-focal | V10/S10/P0001-P0003, P0026-P0035 | Supports |
| R-56 / R-57 | Bias-aware routing after retirement; 筋 while retired | V10/S12/P0695-P0710 | Supports |
| R-63 | ADDED_CONTEXT incl. *Daphnis* development (not verified by integrator) | V02/S04/P0718-P0727 | Supports the change of attitude; timing claim bounded (RF-13) |

Also checked in passing: R-13, R-24, R-25, R-27, R-28, R-31, R-34, R-35, R-36, R-43, R-49, R-53, R-58, R-68: all supported by the windows listed in section 3. R-41 (ordinary-life table): three item-level errors (RF-06).

## 6. Required revisions and optional improvements

### Required revisions

**RF-01 — YM-08, §21 (dependence), INT-YUUKO R-48 and D-2, ledger LC-05.** V13/S04/P0349 and P0351 are on the Y3-winter walk (RETIRED_Y3), after talk of how she managed the year's disputes (P0340-P0347), and Natsuki's reply at P0353 is general. They are not courtyard-night statements. *Minimal correction:* in YM-08 cite only Natsuki's represented thought (P0445) [B] for in-the-moment self-sufficiency; move P0349/P0351 to §21 as a spoken self-report about Natsuki's help in general; state that it conflicts with the letter (V10/S13/P0083) on the same scope; downgrade the "scope split" from adopted [D] to HYPOTHESIS; in LC-05 delete "On the courtyard night … (P0349)".

**RF-02 — YM-10, §15/§21 tears items, OCC-083 and OCC-087, ledger LC-17.** (a) Delete V13/S04/P0542 as Yuuko's tears; it is Natsuki's own recollection of crying. (b) Re-source animal-film tears to V10/S13/P0068 (Natsuki's claim) [B] and P0069 (her minimising admission) [C], not P0067. (c) Remove OCC-087 (V12/S04/P1200) as an occurrence; record it as Kumiko's later re-presentation of OCC-051/053, take it out of `YUUKO@UNI_MAINLINE`, and drop it from the concealed-tears support.

**RF-03 — YM-12 adverse item and OCC-055.** The locator V09/S05/P0643-P0645 does not exist. *Minimal correction:* cite V09/S05/P0078 (Kumiko's 荒療治; Yume shrinks further) as the adverse evidence; if OCC-055 is kept, relocate it to V09/S04/P0641-P0647 in `BUCHO_Y3_CONTEST`, describe it as Yume's repeated apology and Yuuko's reassurance, and remove it from YM-12's adverse list.

**RF-04 — YM-04, §4 (merit concession), §18, ledger LC-02.** Add V02/S03/P0677 [A]: in the same conversation she insists she was not wrong (絶対間違ってへん) and still thinks Kaori should play. *Minimal correction:* describe the P0712 concession as goal-conditional necessity without retraction, and add an apology-opportunity note for the V01 accusation.

**RF-05 — §2 state table, `YUUKO@Y2_KAORI_PARTISAN` "does not know".** Replace "Kaori's private concession to Reina (shown to Kumiko later in V01)" with: she witnesses Kaori's concession at the re-audition (V01/S05/P0684-P0691), visibly surprised. Note this as context preceding the V02 merit concession.

**RF-06 — §14 three misattributions.** (a) Delete "Being easily steered (Natsuki calls her an easy mark, V10/S13/P0069)": P0069 is her own trickle-versus-gush line. (b) Delete "served on the graduation-album committee": the member is Sumire (V13/S05/P0015-P0016); OCC-078 should read only "album photo; 部長やからね". (c) Replace "Sleeps hot and dislikes bulky sleepwear" with "felt hot in an over-heated room and wore light pastel roomwear (V13/S04/P0681-P0684), one situational occurrence"; the bulky-sleepwear line (P0686) is Natsuki's.

**RF-07 — はる usage (§9.2, §12 near-miss, §13 Kaori row, §20, ledger LC-11).** *Minimal correction:* "uses the honorific はる when referring to Kaori, including when speaking to others (V04/S10/P0039; V07/S01/P0821); use in direct address to Kaori is not shown at these locators." Reword the negative constraint to "do not use referent はる for anyone but Kaori."

**RF-08 — §9.6 romance.** Replace "No romantic history is depicted" with: no romantic scene is depicted; Natsuki's narration reports several confessions, each refused, and that boys tend to drop her as a romantic prospect because of her temper (V13/S03/P0067) [B]. Coverage responsibility 9 should include this.

**RF-09 — V09 compliance (YM-02, YM-07; §15 "stomping exit while still complying").** Compliance after Natsuki's anger is not depicted in V09/S04/P0516-P0521 or P0542-P0546; Natsuki has Kumiko make sure Yuuko returns (P0520) and next day reports she would not listen (P0650) [B]. *Minimal correction:* mark the compliance as NEEDS_TARGETED_SOURCE_REVIEW (locate the stomping-exit paragraph and give its locator) and add P0650 as adverse. Also relabel V08/S04/P0517 as [A] writing with puffed cheeks plus Kumiko's inference of a plan change [B], and bound YM-07's "never to Natsuki's face in office" with V09/S05/P0355-P0356.

**RF-10 — §2 state table chronology.** Change `YUUKO@Y1_OLD_REGIME` valid_until to "Taki's arrival (V01 spring)"; the Y1 period is the year before V01.

**RF-11 — §2 identity.** Give a locator for "private university" and "different department" or delete them; V11/S04/P0123 supports only "same university".

**RF-12 — OCC-043, YM-01 adverse item, §8 ladder.** Replace "private dispute with Reina" with "a dinner-table dispute visible to others, content inaudible, Yume caught between them; Natsuki mediates and Tomoe's intervention ends it with mutual bows (V09/S04/P0175-P0177)". Define "public" in the YM-01 disconfirmer, for example "before the assembled band or audibly to bystanders".

**RF-13 — §16 *Daphnis*.** Replace "after the V02 Kansai success" with "at the Kansai contest, hearing another school's performance (V02/S04/P0718-P0726)", and mark "trauma-linked" as [D].

**RF-14 — §2/§17 appointment knowledge, ledgers LC-06 and LC-22.** Cite V04/S12/P0019 (Natsuki knew of her own vice appointment and did not tell Yuuko) for the asymmetry; state that P0022 does not fix when Natsuki learned of Yuuko's appointment.

**RF-15 — ledger LC-03 and LC-10, OCC-038.** Reword "Natsuki to Kumiko and Reina … Reina's concurrence at P0624" to "Natsuki to Kumiko (V08/S03/P0620-P0622); Kumiko reports that Reina said something similar (P0624)".

### Optional improvements

- YM-03 / §17: describe P0351 as the reveal of an existing strategy (黄前相談所作戦), not a plan.
- YM-05: add V10/S13/P0028-P0031 (generic motive voiced to Mizore; denial follows personalisation) and V13/S03/P0327 (motive disclosed to Natsuki).
- YM-09: note that 「部長やからね」 is post-retirement (V13/S05/P0018).
- YM-10 [G]: add Natsuki's view that she has been easily moved to tears since middle school (V13/S04/P0490) and that what was exposed in Y2 was hidden once she became president (P0446), both [B], alongside the pre-office V03 case.
- YM-11 [G]: add the letter's hindsight lines (V10/S13/P0003).
- §12: note that 私 is optional in role frames (V07/S01/P1008-P1015 and V08/S02/P0266 have none); treat standard feminine forms as pervasive, with peak-indexing [D]; note that V08/S04/P0498 carries both status forms; upgrade the ぜ warning to "is Natsuki's (P0820)".
- §13 juniors row: drop "(formal request)" or add the casual 川島さん (V10/S12/P0687).
- §6/§11: date the Mizore music-college "prediction" to V04/S10/P0050-P0055 and label V13/S03/P0320-P0327 as her later claim [C].
- §14: the guitar was Natsuki's recommendation of her own model (V13/S02/P0941-P0942); Natsuki links her dress style to an admired senior (V13/S02/P0182); first pick for Mizore is framed as a punishment for Natsuki (V14/S07/P0101).
- §16/§18: she considered the light-music club in middle school (V13/S04/P0318); diversification dates to Y1 (P0326), so it is REVEALED_NOT_NEW.
- §17: give Asuka's mechanism (charisma that drains support from any leader above her, V10/S07/P0072); say openness to future office (V13/S04/P0707-P0711) is implied.
- §8: add the mutual bows (V09/S04/P0177) and her telling Yume not to apologise (V09/S04/P0645) beside the apology gap.
- YM-02: add V09/S04/P0506 (a joint decision, after Asuka's year, not to load one person, which she breaks).
- §19/§12: the softer gaze at V12/S02/P0300 is hedged by Kumiko (perhaps the eyeliner).
- Small locator fixes: red ears V09/S04/P0541; chin-grab V12/S02/P0719; 元部長 rejections V14/S07/P0084, P0086; 「うちは？」 V02/S04/P0326.

## 7. Verdict (fidelity property only)

**PASS_WITH_REQUIRED_REVISIONS.**

Reasons:
- **Boundary and selection.** Every resolvable locator lies in V01–V14; none uses V05–V06, paratext or adaptations. One locator does not resolve (RF-03). No mechanism depends on a reread; the universal absence and presence claims are mostly hedged.
- **Rule-by-rule.** Of 110 rule-table rows, 99 are `PASS` or `PASS_WITH_BOUND`. All twelve mechanisms survive in their core arbitration. Eleven rows are wholly or partly `INSUFFICIENT_EVIDENCE` (most of them contradicted by the cited passage) or `NEEDS_TARGETED_SOURCE_REVIEW`. The failures are local: four misattributions of another character's line or act to Yuuko (RF-02a, RF-06), one retelling counted as an independent university-state occurrence (RF-02c), one nonexistent locator (RF-03), one misplaced locator that undermines an adopted resolution (RF-01), two state-table errors (RF-05, RF-10), and a voice rule scoped to the wrong usage (RF-07).
- **Epistemic labelling.** Self-report, other-character perception and observed conduct are kept apart well across the V13 Natsuki-focal material and the V09/V10 attributions. The exceptions are the V08 and V09 compliance claims and the YM-08 scope split.
- **Own sample.** Ten uncited occurrences: six consistent, three bounded, one contradicting a state-table cell; none breaks a mechanism.
- **Reconciliation.** Of twenty sampled rows, twelve are supported as recorded, six are supported with bounds, and two (R-15, R-48) are unsupported in part.

The required revisions are text corrections at given locators. Only RF-09 (the V09 compliance paragraph) and RF-11 (the department locator) need a further targeted source check. None needs wider reading. After these corrections the draft's fidelity would support its stated `draft_unvalidated` status; this review does not speak to self-containment, adversarial challenge or validation testing.
