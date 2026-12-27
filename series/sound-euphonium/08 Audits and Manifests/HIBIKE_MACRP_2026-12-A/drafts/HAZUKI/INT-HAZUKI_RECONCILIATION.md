---
title: "INT-HAZUKI — reconciliation record for Katou Hazuki (加藤葉月)"
artifact_id: INT-HAZUKI-RECONCILIATION
artifact_type: macrp_reconciliation_record
run_id: HIBIKE-MACRP-2026-12-A
participant_role: "integration author (reviser) for Katou Hazuki"
subjects: ["Katou Hazuki (加藤葉月)"]
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
created: 2026-12-06
updated: 2026-12-06
---

# INT-HAZUKI — reconciliation record for Katou Hazuki

## 1. Receipt

### Role

- **Participant:** INT-HAZUKI.
- **Run and wave:** wave-2 integration of run HIBIKE-MACRP-2026-12-A.
- **Role:** integration author (reviser) for Katou Hazuki.
- **Outputs:** three files in `drafts/HAZUKI/` — this record, the draft monograph and a ledger change set.

### Context separation

- I worked in an independent subagent context launched by the principal.
- The runtime summarized my context once during the task. After that summary I re-displayed some windows I had already read, so as not to rely on memory. None of those re-displays went outside ranges already read and logged.
- I received none of the principal's conclusions.

### Packet verification

I checked these SHA-256 values before starting work. All six matched the values given.

| Packet | SHA-256 |
|---|---|
| COMMON_PACKET_W2 | `40eb959347d989f75bea92e925353412934a20da9e76696c30d90a60dbe570c1` |
| COMMON_PACKET | `52dc497c1b80969519d8c8f930ad84951478837869a4a3bc80642d4b8966d31b` |
| AMENDMENT_A1 | `da9f892a3442d3a4efdc662c2d1ab4aa2921cc141039165b4e65331018c7bf08` |
| AMENDMENT_A3 | `f9b76c8a2267a8d80079a9f47c710012da460bcb9b84d7e63f88f1f26a12f642` |
| AMENDMENT_A4 | `f4c38a14cb5e236693e550ec2b47ee1f2ae88b06f63c32d82a781808f9514fb8` |
| INT-HAZUKI | `6134e2a39021f171e24a36c73eaa363a151ad3a472c97390de5f93cdb43eb3a8` |

### Inputs inspected

**Packets.** All six above, read in full.

**Governance (read-only).** Under `governance/source-policies/`:
- Initiation §5.5–§5.5.1, including the acceptance outcomes and the fourteen responsibilities.
- Handoff contract §15.6.
- MACRP protocol §7–§10.

The output of one of my own commands holding governance text was written to the runtime's per-session tool-results file, and I read it there. That file is not the shared scratchpad.

**Method.** `00 Frameworks and Methods/HIBIKE_CHARACTER_MODELING_METHOD.md`, read in full.

**Baseline (read-only, Hazuki hits plus context).**
- **Character-state ledger.**
  - Hazuki's own entries: `HAZUKI@V01`, `@V04-S05-S06`, `@V07` and `@V10`.
  - Hazuki mentions inside others' entries, at lines 29, 317, 504, 521, 588, 752 and 779.
- **Relationship ledger.**
  - V01 row, line 23.
  - V04 rows, lines 127–129.
  - `HAZUKI_REINA@V07`.
- **Voice ledger.** Lines 72–76, 184 and 197.
- **Gesture ledger.** The V07 `### Hazuki` section and other hits.
- **Music ledger.** Lines 26, 98, 163–164, 193, 229 and 257.
- **Institutional ledger.** Lines 101, 168, 199 and 277.
- **Claim-revision ledger.** All Hazuki rows: V04-017 to V04-021 and V04-027; V07 rows 10–15; V08 rows 16 and 40; V1-V10-C015, C017, C085 and C105; V11-041 and V11-097 to V11-099; V12-149.
- **Checkpoints.** V01–V03, line 268; V08–V09, line 51.
- **Deep readings.** Hazuki passages in the readings for V01, V02, V04, V07, V08, V10, V11, V12 and V14.
- **Monographs.** Kumiko, Reina, Shuuichi and Asuka, Hazuki hit lines only, read as context.

**Findings.**
- `S-GRP-Y1` and `S-RC`, each read in full; I re-read their Hazuki sections later.
- Passages located by searching for Hazuki's name forms, read only around each hit:
  - `S-GRP-JUNIORS`, including its Receipt;
  - `S-REL-KANADE`;
  - `S-GRP-ADULTS`;
  - `S-PSY-MAYU`;
  - `S-VOX-MAYU`;
  - `S-VOX-NATSUKI`;
  - `S-GRP-SENIORS`;
  - `S-GRP-RIKKA`;
  - `AUD-KAORI-F`;
  - `AUD-KAORI-X`.

**Source windows read.** I viewed these through a logging script in `_scratch/INT-HAZUKI/`. The ranges below are merged, and none is in V05, V06 or V13.

- **V01** (119 paragraphs, 4.0%)
  - S02: P0017–0030, P0071–0073, P0326–0332, P0366–0381
  - S04: P0250–0258, P0273–0279, P0413–0420, P0679–0683, P0720–0740
  - S05: P0514–0524, P0529–0546
- **V02** (24, 0.9%)
  - S02: P0554–0560, P0566–0572
  - S03: P0025–0029, P0074–0078
- **V03** (25, 0.8%)
  - S03: P0213–0223, P0282–0290
  - S04: P1354–1358
- **V04** (150, 6.9%)
  - S01: P0092–0098
  - S05: P0128–0134, P0183–0188
  - S06: P0031–0052, P0061–0067, P0075–0081, P0089–0108, P0119–0123, P0150–0167, P0177–0187
  - S09: P0001–0004, P0020–0055
- **V07** (96, 5.8%)
  - S01: P0155–0165, P0432–0437, P0444–0447, P0712–0722, P0739–0760, P0781–0805, P0952–0968
- **V08** (64, 1.9%)
  - S02: P0736–0742
  - S03: P0543–0550, P0733–0746, P0812–0818, P0911–0919
  - S04: P0984–0994, P1344–1351
- **V09** (26, 0.8%)
  - S04: P0064–0074, P0404–0418
- **V10** (105, 4.4%)
  - S02: P0001–0006, P0019–0026, P0038–0045, P0059–0064, P0072–0077, P0112–0122
  - S09: P0001–0010, P0033–0037
  - S12: P0413–0418, P0448–0452, P0512–0518, P0845–0862, P0961–0969
- **V11** (89, 2.5%)
  - S02: P0145–0155, P0469–0475, P0637–0643
  - S03: P0772–0779, P0788–0794, P0883–0893
  - S04: P0054–0062, P0087–0097, P0129–0135, P0702–0712
- **V12** (87, 2.6%)
  - S02: P0372–0397, P0405–0408
  - S03: P0072–0077, P0814–0822, P0839–0857
  - S04: P0249–0264, P1022–1028
- **V14** (56, 2.6%)
  - S02: P0014–0024, P0044–0049, P0055–0059
  - S14: P0080–0090, P0250–0260, P0302–0307, P0862–0867

**Search use.**
- I located windows with text searches over the source: name forms, テニス, メロン, and terms for lag resolution after V10/S12/P0862.
- Search results show matching single paragraphs. I used these to find locations; anything I used as evidence I then opened inside a window listed above.
- One lexical search of V04/S05–S06 for anticipated-loss wording returned no hits.

**Amendment A4 compliance (truthful disclosure).** Every window was anchored on a cited, contested or name-located paragraph, and I never set out to read a whole scene. Adjacent windows anchored on several cited locators did, however, merge into stretches longer than about eleven paragraphs:
- V01/S02 P0017–0030 and P0366–0381;
- V01/S04 P0720–0740;
- V01/S05 P0529–0546;
- V04/S06 P0031–0052, P0089–0108 and P0150–0167;
- V04/S09 P0020–0055;
- V07/S01 P0739–0760, P0781–0805 and P0952–0968;
- V08/S03 P0733–0746;
- V09/S04 P0404–0418;
- V10/S12 P0845–0862;
- V12/S02 P0372–0397;
- V12/S03 P0839–0857;
- V12/S04 P0249–0264.

In effect, the V04/S06 confession sequence, the V04/S09 café scene and the V12/S02 career scene were covered almost continuously. No volume exceeded 6.9%, and the overall wave-2 bound of 10% was kept.

**Checks not possible under the bound.** I recorded each of these as a limit and did not widen the reading:
- the rest of the V07 walk;
- V11/S04 P0754–0757, the other former B members;
- V12/S04 P0900–0980;
- whether Hazuki's V10 timing lag is resolved;
- V12/S05;
- the 19 earlier-reader items marked U in §2.

### Order of reading

I read the specialists' records before verifying, so every check was made knowing the claim under test. This includes the speaker check at V12/S03/P0854. That check was not blind, but explicit tags in the scene make it decisive (§3, RR-04).

### Findings and drafts seen

- **Findings.** The `findings/` listing showed 24 `REV-*` file names. I never opened any of them. I opened only the `S-` and `AUD-` files listed above.
- **Drafts.** The `drafts/` listing showed the folders AZUSA, KANADE, KAORI, MAYU, MIZORE, NATSUKI, NOZOMI, TAKI and YUUKO. I never opened any of them; I opened only my own folder, `HAZUKI/`.

### Probe material seen

None. I did not open `probes_custody/` or `coordinator/`, and I used neither git nor the web.

### Amendment A3

- (a) I never listed the shared scratchpad directory or any of its subfolders.
- (b) I never opened, read or ran any file there. This includes any `draw.py` and anything in a folder named `pd3`. All my helper files are in `_scratch/INT-HAZUKI/`: `win.py`, `merge.py` and `read_log.txt`.

### Auto-loaded instructions observed

- The workspace `AGENTS.md`, covering title layout and repository boundaries.
- The user's auto-memory index, on unrelated topics.
- A git-status snapshot of an unrelated repository branch.
- A commit-attribution reminder.
- A skills list, MCP server instructions and environment information.

None of these bears on Hazuki.

### Latent knowledge

- I recognized the work.
- I have general recall that Hazuki is a tuba beginner who is turned down by Shuuichi, and that adaptations exist.
- I used none of this as evidence. Every claim in the drafts rests on the source windows listed above, or is marked U (unverified, earlier reader's report).

### Observed settings

- The runtime exposes the model identifier [model identifier withheld: operator rule, no model identifiers in repository artifacts; as recorded by the participant; matches the owner-specified model: yes].
- A reasoning-effort value of 40 appears in the runtime context; its scale is not documented.
- Everything else is UNKNOWN.

## 2. Occurrence register

**Focalizers.** K = Kumiko, H = Hazuki, M = Midori, Mi = Mirei.

**Check column.**
- **V** means I verified the occurrence in the source.
- **U** means an earlier reader reported it and I did not re-check it.

**Re-presentations** are linked to their original occurrence and never counted as independent support.

**Abbreviations used in the mapping columns.**
- Specialist records: Y1 = `S-GRP-Y1`, RC = `S-RC`, JUN = `S-GRP-JUNIORS`, KAN = `S-REL-KANADE`, ADU = `S-GRP-ADULTS`, PMY = `S-PSY-MAYU`, VMY = `S-VOX-MAYU`, VNA = `S-VOX-NATSUKI`, SEN = `S-GRP-SENIORS`, RIK = `S-GRP-RIKKA`, KAO = `AUD-KAORI-F` and `AUD-KAORI-X`.
- Baseline homes: SL = state ledger, RL = relationship ledger, VL = voice ledger, GL = gesture ledger, ML = music ledger, IL = institutional ledger, CRL = claim-revision ledger, Rd = deep reading.

| OCC ID | Locator | Foc. | Situation | Specialist-local IDs mapped | Baseline citations mapped | Re-presentation link | Check |
|---|---|---|---|---|---|---|---|
| OCC-HAZUKI-001 | V01/S02/P0017-P0030 | K | First meeting: name indifference, あたし once, red-hair wish inhibited, アンタ | Y1 §3.2.1, §3.2.2 (hair) | VL Hazuki V01 (P0017) | — | V |
| OCC-HAZUKI-002 | V01/S02/P0071-P0073 | K | Self-report: former tennis club | Y1 §3.2.2 (cited at V02/S03/P0027: wrong locator) | — | — | V |
| OCC-HAZUKI-003 | V01/S02/P0326-P0332 | K | Trumpet trial: no sound; Kaori encourages | KAO (V01/S02/P0329) | — | — | V |
| OCC-HAZUKI-004 | V01/S02/P0366-P0381 | K | Asuka steers her to tuba via Midori; still wants trumpet | — | — | — | V |
| OCC-HAZUKI-005 | V04/S01/P0092-P0098 | K | First low-brass ensemble delight | — | ML line 98 | — | V |
| OCC-HAZUKI-006 | V04/S05/P0128-P0134 | H | Needles Midori with サファイア; hedged crush admission | Y1 §3.2.1 (peer names) | SL HAZUKI@V04 | — | V |
| OCC-HAZUKI-007 | V04/S05/P0183-P0188 | H | Doubts Kumiko and Shuuichi are just friends; triangle worry | — | Rd V04 line 216 | — | V |
| OCC-HAZUKI-008 | V04/S09/P0001-P0004, P0020-P0055 | M | Café and shopping: melon soda, body image, praise distrust, Kaori-softness wish, reluctant purchase | Y1 H5, §3.2.2, C4; RC (read P0030-P0057) | CRL V04-027; SL MIDORI@V04 | — | V |
| OCC-HAZUKI-009 | V01/S04/P0250-P0258, P0273-P0279 | K | Midori discloses crush and plan; Hazuki protests | Y1 C4, §3.2.4 | — | — | V |
| OCC-HAZUKI-010 | V04/S06/P0031-P0052 | H | Withdrawal reason (friendship, dislike of romance); Midori's rebuke; cheek touch | Y1 C3, H1 | Rd V04 line 216; CRL V04-018; RL line 129 | — | V |
| OCC-HAZUKI-011 | V04/S06/P0061-P0067 | H | Pulls Shuuichi aside; Kumiko: 行ってきなって | — | SL line 29 (Kumiko, V01/S04/P0416) | **Same occurrence as V01/S04/P0413-P0420 (K)**: one event, two depictions, identical dialogue | V |
| OCC-HAZUKI-012 | V04/S06/P0075-P0081, P0089-P0108 | H | Cheek slap; stairwell request pressed through an incipient refusal (perceived at P0091); P0104 aversion to suspense; P0107 clothes and skirt | Y1 H1, §3.2.4 (→Shuuichi), §3.2.2 (clothes) | SL HAZUKI@V04 bullet 1 | — | V |
| OCC-HAZUKI-013 | V04/S06/P0119-P0123 | H | Festival stall: pickled cucumber, the exception | Y1 §3.2.2 | — | — | V |
| OCC-HAZUKI-014 | V04/S06/P0150-P0167, P0177-P0187 | H | Confession, refusal, true reason, advice, offer of help, P0185 murmur, artificial laughter | RC M4; Y1 H1, R1, §3.2.6 | SL HAZUKI@V04 bullets 2–4; RL lines 127–128; VL lines 184, 197; CRL V04-019, V04-020 | — | V |
| OCC-HAZUKI-015 | V01/S04/P0720-P0740 | K | Days later: apology (つけ込んでしもうた), ははーん, この葉月様 | Y1 C5, H4 | RL line 23 (P0727, P0733); SL HAZUKI@V01 bullet 2 | Later in story time than OCC-014; not a re-presentation | V |
| OCC-HAZUKI-016 | V01/S04/P0679-P0683 | K | Asuka's Ｂ確定 remark (Hazuki's presence not confirmed; context only) | Y1 §3.2.3 | — | — | V |
| OCC-HAZUKI-017 | V01/S05/P0514-P0524, P0529-P0546 | K | Solo dispute: pro-Reina, merit, no-blame line (P0543); Midori urges yielding | Y1 H2, C2 | SL HAZUKI@V01 bullet 3; CRL V1-V01-C018 (Midori) | — | V |
| OCC-HAZUKI-018 | V02/S02/P0554-P0560, P0566-P0572 | K | Protests first-years' exclusion | Y1 H3 | Rd V02 (Hazuki passage, about line 188) | — | V |
| OCC-HAZUKI-019 | V02/S03/P0025-P0029 | K | Self-report: swimming school until elementary | Y1 §3.2.2 | — | — | V |
| OCC-HAZUKI-020 | V02/S03/P0074-P0078 | K | Melon ice cream; Midori's メロン好き | Y1 §3.2.2 ("shaved ice") | — | — | V |
| OCC-HAZUKI-021 | V03/S03/P0213-P0223 | K | Beginner shame, then retraction | Y1 H3 | — | — | V |
| OCC-HAZUKI-022 | V03/S03/P0282-P0290 | K | Cries at Seira; 上には上が | Y1 §3.2.2 | — | Re-presented at V11/S02/P0165 (OCC-076, U) | V |
| OCC-HAZUKI-023 | V03/S04/P1354-P1358 | K | Curbs Midori's gossip in Reina's presence | Y1 H4 (counter) | — | — | V |
| OCC-HAZUKI-024 | V07/S01/P0155-P0165 | K | Concert survey: denies having a wish | Y1 H1 (adverse) | SL HAZUKI@V07 bullet 1; CRL V07 row 10 | — | V |
| OCC-HAZUKI-025 | V07/S01/P0432-P0437, P0444-P0447 | K | Seniors hear about きらきら星; Kaori proposes a themed piece; Hazuki absent | KAO (P0445-P0446) | CRL V07 row 11; IL line 168 | — | V |
| OCC-HAZUKI-026 | V07/S01/P0712-P0722 | K | Taki's replacement offer; 私、大丈夫です; あなたが要です | RC (P0714-P0722); Y1 §3.2.1 (Taki です) | SL HAZUKI@V07 bullet 3; CRL V07 row 14; ML line 164 | — | V |
| OCC-HAZUKI-027 | V07/S01/P0739-P0741 | K | Takuya: 気持ちが焦ってる | SEN (P0740, NEW) | — | — | V |
| OCC-HAZUKI-028 | V07/S01/P0742-P0760, P0781-P0805 | K | Walk: guesses dating, releases guilt; regret aversion; ensemble fear; cheek slap | Y1 H1, H3, §3.2.4; RC upgrade path | SL HAZUKI@V07 bullet 2; RL HAZUKI_REINA@V07; CRL V07 row 12; GL ### Hazuki | — | V |
| OCC-HAZUKI-029 | V07/S01/P0952-P0968 | K | Deflects Midori's pride; moved by Reina's praise | Y1 H5 | SL HAZUKI@V07 bullet 4; RL HAZUKI_REINA@V07; CRL V07 rows 13, 15 | — | V |
| OCC-HAZUKI-030 | V08/S02/P0736-P0742 | K | Nickname pair introduced; お笑いコンビ; Mirei refuses みっちゃん | Y1 §3.2.1; JUN (Mirei rows) | — | — | V |
| OCC-HAZUKI-031 | V08/S03/P0543-P0550 | K | 幼馴染み joke; Mirei: 関係ないですよね; Mirei apologizes | JUN Mirei row 2 | — | — | V |
| OCC-HAZUKI-032 | V08/S03/P0733-P0746 | K | Bell reach, slapped away; Kumiko's reading; turn to apology | Y1 C6, H4; JUN Mirei row 3 | CRL V08 row 16 | — | V |
| OCC-HAZUKI-033 | V08/S03/P0812-P0818 | K | Mirei: Hazuki is worse than her yet enjoys every day [C] | Y1 H4 | — | — | V |
| OCC-HAZUKI-034 | V08/S03/P0911-P0919 | K | Repair dinner proposal; still みっちゃん | Y1 H4 (repair); JUN Mirei row 3 | — | — | V |
| OCC-HAZUKI-035 | V08/S04/P0984-P0994 | K | Grieves Tomoe; Natsuki's sacrifice reading and redirection | Y1 §3.2.4 (→Tomoe); SEN item 7; VNA (bare 葉月) | — | — | V |
| OCC-HAZUKI-036 | V08/S04/P1344-P1351 | K | Audition: pats Mirei, やったやん | Y1 C10, H2; JUN Mirei row 4 | CRL V08 row 40; ML line 193; IL line 199; SL line 588; Checkpoint V08–V09 line 51 | — | V |
| OCC-HAZUKI-037 | V09/S04/P0064-P0074 | K | Riko's graduation joke; Hazuki objects in standard polite Japanese | Y1 H3 (P0066-P0074) | — | — | V |
| OCC-HAZUKI-038 | V09/S04/P0404-P0418 | K | Prompts Kanade; 考えすぎちゃう？ | KAN §3.6 | — | — | V |
| OCC-HAZUKI-039 | V10/S02 (six windows, P0001-P0122) | H | Y2 summer study session: household, studying, Kumiko's consideration, envy of goals, tuba only, tells Reina of Mirei, present happiness | Y1 §3.2.2, H1 (adverse), H5 | SL HAZUKI@V10 bullet 1; CRL V1-V10-C015, C017 | — | V |
| OCC-HAZUKI-040 | V10/S09/P0001-P0010, P0033-P0037 | Mi | Hair talk; 「うちには無理やろ」; partial twin-tail | Y1 open question 4 | — | — | V |
| OCC-HAZUKI-041 | V10/S12/P0413-P0418 | K | Comedy talk with Tsubame | JUN Tsubame row 1; Y1 §3.2.2 (leisure) | — | — | V |
| OCC-HAZUKI-042 | V10/S12/P0448-P0452 | K | Hugs Tsubame | Y1 H4 | — | — | V |
| OCC-HAZUKI-043 | V10/S12/P0512-P0518 | K | Kumiko catches Hazuki looking; imagines Hazuki and Shuuichi [C] | — | SL line 752 (KUMIKO@V10) | — | V |
| OCC-HAZUKI-044 | V10/S12/P0845-P0862 | K | 足引っ張ってる; timing diagnosis; まだ難しい; credits seniors; sole tuba of her year | Y1 H3, §3.2.6 | SL HAZUKI@V10 bullets 2–3; Rd V10 line 963; CRL V1-V10-C085; ML line 229 | — | V |
| OCC-HAZUKI-045 | V10/S12/P0961-P0969 | K | Mid-November: Mirei praises tone; Hazuki credits her advice | — | SL line 779 (MIREI@V10); IL line 277; CRL V1-V10-C105 | — | V |
| OCC-HAZUKI-046 | V11/S02/P0145-P0155 | K | First to greet Mayu; introduces Tsubame and Kumiko | Y1 §3.2.4 (→Mayu) | — | — | V |
| OCC-HAZUKI-047 | V11/S02/P0469-P0475 | K | Midori names Hazuki vice part leader | Y1 §3.2.3 | — | — | V |
| OCC-HAZUKI-048 | V11/S02/P0637-P0643 | K | Tuba introduction; first-year instruction officer | Y1 §3.2.3, §3.2.4 (→Asuka) | — | — | V |
| OCC-HAZUKI-049 | V11/S03/P0772-P0779 | K | Burden question; chair-tipping; Mayu: 危ないよ; worries about the piece | PMY (P0775, recte P0777); VMY (P0777, "he") | — | — | V |
| OCC-HAZUKI-050 | V11/S03/P0788-P0794 | K | Asks Mayu whether she was A | VMY (P0790) | — | — | V |
| OCC-HAZUKI-051 | V11/S03/P0883-P0893 | K | 聞き方怖いで、部長; Asuka comparison; arm round Kumiko | Y1 H4 | CRL V11-041 | — | V |
| OCC-HAZUKI-052 | V11/S04/P0054-P0062 | K | Coaches Motomu; な、みっちゃん | Y1 H2; JUN Mirei row 8 | — | — | V |
| OCC-HAZUKI-053 | V11/S04/P0087-P0097 | K | Rejects Mayu's 遠慮 | Y1 H2 | — | — | V |
| OCC-HAZUKI-054 | V11/S04/P0129-P0135 | K | Exam lament; groundless reassurance from Mayu and Tsubame [C] | PMY (P0133) | — | — | V |
| OCC-HAZUKI-055 | V11/S04/P0702-P0712 | K | A after two B years; 「……はい」 | Y1 C10 | CRL V11-097 to V11-099; ML line 257 | — | V |
| OCC-HAZUKI-056 | V12/S02/P0372-P0397, P0405-P0408 | K | Career decision and relief; Michie; cream soda, named melon soda (one occasion) | Y1 §3.2.2, H1; ADU (P0385-P0392, P0395) | — | — | V |
| OCC-HAZUKI-057 | V12/S03/P0072-P0077 | K | Satsuki: easier because Hazuki was A [B] | JUN Satsuki row 8 | — | — | V |
| OCC-HAZUKI-058 | V12/S03/P0814-P0822 | K | Taki "odd this year"; overrides Kumiko's deflection; な、パートリーダー | Y1 H1, H2 (error), §3.2.4 (→Taki) | — | — | V |
| OCC-HAZUKI-059 | V12/S03/P0839-P0857 | K | Merit argument versus Midori; shoulder grip; 誰も悪くないのに…; Kumiko cries | Y1 C1, H2 | Rd V12 line 274 | — | V |
| OCC-HAZUKI-060 | V12/S04/P0249-P0264 | K | 合格決まってないコンビ; leans on Kumiko; post-club fear | Y1 H3, §3.2.3 | — | — | V |
| OCC-HAZUKI-061 | V12/S04/P1022-P1028 | K | Eve of nationals: 一昨年は見てるだけ; 緑の境地 | Y1 §3.2.4 (→Midori) | — | — | V |
| OCC-HAZUKI-062 | V14/S02/P0014-P0024, P0044-P0049, P0055-P0059 | Mi | Takoyaki party: filling food, hug, bacon and sausage | Y1 C8; JUN Mirei row 17 | Rd V14 lines 170, 781 | — | V |
| OCC-HAZUKI-063 | V14/S14/P0080-P0090 | K | Admission decided in December; Hokkaido; オツですなー; chair-tipping | Y1 §3.2.2 | — | — | V |
| OCC-HAZUKI-064 | V14/S14/P0250-P0260 | K | Jazz solo; ソロはめっちゃうれしい | Y1 open question 5 | — | — | V |
| OCC-HAZUKI-065 | V14/S14/P0302-P0307 | K | 奏ちゃん; お洒落な曲 | KAN §3.6 | — | — | V |
| OCC-HAZUKI-066 | V14/S14/P0862-P0867 | K | "Challenge" andagii | Y1 §3.2.2 | Rd V14 line 781 | — | V |
| OCC-HAZUKI-067 | V03/S02/P0596 | — | 少女漫画の読みすぎ tease | Y1 §3.2.1 | — | — | U |
| OCC-HAZUKI-068 | V04/S05/P0037 | H | 少女漫画の読みすぎ tease | Y1 §3.2.1 | — | — | U |
| OCC-HAZUKI-069 | V08/S04/P0296-P0297 | — | ははーん diagnosis | Y1 §3.2.1 | — | — | U |
| OCC-HAZUKI-070 | V01/S05/P0557 | — | Private insult of Shuuichi | Y1 §3.2.4 | — | — | U |
| OCC-HAZUKI-071 | V04/S06/P0019 | H | Dislikes the "cog" framing | Y1 §3.2.4 | — | — | U |
| OCC-HAZUKI-072 | V09/S03/P0005 | — | Praises Tsubame's effort | Y1 §3.2.4 | — | — | U |
| OCC-HAZUKI-073 | V11/S04/P0109 | — | Joking pressure on Mirei | Y1 §3.2.4 | — | — | U |
| OCC-HAZUKI-074 | V01/S02/P0092, P0150 | K | Shoulder and back slaps | Y1 H4 | — | — | U |
| OCC-HAZUKI-075 | V04/S04/P0116; V08/S04/P0996 | — | Natsuki's elbow-on-shoulder and head rub | VNA | — | — | U |
| OCC-HAZUKI-076 | V11/S02/P0165 | K | Re-presentation of the Seira tears | Y1 §3.2.2 | — | Re-presents OCC-022 | U |
| OCC-HAZUKI-077 | V07/S02/P0522-P0524 | — | Azusa credits a senior's coaching for Hazuki's improvement | RIK | — | — | U |
| OCC-HAZUKI-078 | V12/S02/P0491-P0497 | K | Hazuki–Mirei moment | JUN Mirei row 13 | — | — | U |
| OCC-HAZUKI-079 | V01/S04/P0239 | K | Convenience-store rice ball | Y1 §3.2.2 | — | — | U |
| OCC-HAZUKI-080 | V14/S14/P0311 | K | Voices an instrument (クルシイヨー) | Y1 §3.2.1 | — | — | U |
| OCC-HAZUKI-081 | V11/S04/P0121 | K | な、久美子 tag | Y1 §3.2.1, §3.2.4 | — | — | U |
| OCC-HAZUKI-082 | V07/S01/P0900-P0951 | K | Ensemble follows her stabilized pulse | — | SL HAZUKI@V07 bullet 4; CRL V07 row 15; GL ### Hazuki | — | U |
| OCC-HAZUKI-083 | V01/S04/P0297 | K | Gotou writes fingering numbers for her | — | ML line 26 | — | U |
| OCC-HAZUKI-084 | V04/S01/P0072-P0078 | K | Asuka teaches her basics | — | IL line 101 | — | U |
| OCC-HAZUKI-085 | V07/S01/P0633-P0664 | K | Reina corrects her tempo | — | RL HAZUKI_REINA@V07; SL line 521 | — | U |

## 3. Reconciliation register

**Column key.**
- **Insp.** — whether the finder inspected the source, per its Receipt. For the cross-file passages I read only the passage around each name hit, not each record's Receipt; there the column says "receipt not consulted".
- **REC/INT** — REC means recovery of source evidence the baseline never retained. INT means integration of evidence the baseline readings or ledgers already hold, into character-level synthesis.

| Row | Finding (participant, local ID) | OCC | Baseline claim / locator | Insp. | My verification → result | Disposition | Transition | Affected homes | REC/INT |
|---|---|---|---|---|---|---|---|---|---|
| RR-01 | Y1 §3.1: FULL_MODEL, Tier A, bounded to club and peer contexts from Y1 to Y3 | 008–066 | Method lists Hazuki at Tier A | yes (source first; 6–21% per volume) | 66 occurrences across 8 states and five context types (§6) confirm the breadth | INDEPENDENT_CONFIRMATION | PRESERVE (as QUALIFIED_PENDING, bounded) | Monograph front matter, §2; this record §6 | — |
| RR-02 | RC: PARTIAL_MODEL. Premises: "single conflict mechanism"; "no observed repair cycle"; later states "ensemble presence" | 009, 010, 014, 015, 017, 018, 024, 028, 029, 031, 032, 034, 044, 053, 055, 056, 058, 059 | — | partly (V04/S06 P0150–P0187, V04/S09, V07/S01 P0700–P0726, V11/S02 P0134–P0141; otherwise census) | Premises refuted. Repair cycles: 014 (P0185) → 015; 032 → 034. Conflicts: 009, 010, 017, 018, 031, 032, 053, 058–059. Differentiated later conduct: 024, 028, 029, 044, 055, 056, 059 | REJECTED_INFERENCE (premises); tier kept as RIVAL_INTERPRETATION fallback | REJECT premises; OPEN fallback (Tier B if Tier A requires Y3 interior) | This record §4, §6; monograph §2, §21 | — |
| RR-03 | RC M4: rejection → performed normalcy → support; one occurrence | 014, 015, 028 | SL HAZUKI@V04; RL lines 127–128; CRL V04-019, V04-020 | yes (P0150–P0187) | Confirmed: P0161, P0184, P0187. Added: reparative murmur P0185; apology V01/S04/P0727; guilt release V07/S01/P0749–P0759 as a second occurrence in a later state | INDEPENDENT_CONFIRMATION + INCREASED_SPECIFICITY | STRENGTHEN | Monograph HZ-M6, §8; SL HAZUKI@V04, @V07 | INT (P0185: REC) |
| RR-04 | Y1 C1: speaker of V12/S03/P0854 is Hazuki, not Midori | 059 | Rd V12 line 274 ("Midori's important formulation…", P0814–P0856) | yes | Confirmed.<br>• P0839–P0840 and P0848 name Hazuki as the active questioner.<br>• P0850 and P0852 continue with bare 久美子 and echo her own 胸を張って (P0844).<br>• P0853: an unnamed arm grips Kumiko's shoulder.<br>• P0854 itself is untagged.<br>• Midori says 久美子ちゃん (P0841).<br>• Reina is silent (P0857).<br>Speaker: Hazuki [D, high]. The check was exposure-aware | INDEPENDENT_CONFIRMATION (of C1); MATERIAL_CORRECTION (baseline) | STRENGTHEN C1; REVISE baseline | Erratum E1; SL new HAZUKI@V12; monograph HZ-M2, §20 (9) | INT |
| RR-05 | Y1 C3: the V04/S06 rebuke targets an altruistic pretext, not fear of rejection | 010, 012 | Rd V04 line 216 ("I might lose"); CRL V04-018 STRENGTHEN; RL line 129 | yes | Confirmed.<br>• Her represented reasons: friendship with Kumiko, friendships broken by romance, dislike of romance (P0033–P0036).<br>• Midori: 言い訳, 自己満足, 失礼 (P0038–P0049).<br>• Refusal is first perceived later (P0091), so SL's "acts despite anticipated loss" holds for the stairwell step only | MATERIAL_CORRECTION | REVISE (baseline framing) | Erratum E2; CRL V04-018; SL HAZUKI@V04 bullet 1 | INT |
| RR-06 | Y1 C4: "Midori supports without controlling" has counterexamples | 008, 009, 010 | RL line 129; CRL V04-021 PRESERVE | yes | Confirmed: disclosure against protest (009); categorical moral pressure (010); purchase override (008) [C] | NEW_COUNTEREXAMPLE | REVISE RL line 129 | RL; monograph §19 | INT |
| RR-07 | Y1 C5: Hazuki's self-reported manoeuvre is missing from her character entry | 015 | RL line 23 (P0727); SL HAZUKI@V01 | yes | Confirmed: つけ込んでしもうた…最悪の女 (P0727); days of low mood (P0738); ははーん; 葉月様 (P0734–P0739) | INDEPENDENT_CONFIRMATION | PRESERVE; add to SL | SL HAZUKI@V01; monograph §8, §11 | INT |
| RR-08 | (mine) Unheard murmur at V04/S06/P0185: a reparative motive | 014 | Not cited in any ledger line read (P0184 and P0187 are cited) | n/a | Read in its window | NEW_EVIDENCE | STRENGTHEN | Monograph HZ-M6; SL HAZUKI@V04 | REC |
| RR-09 | (mine) V01/S04/P0413–P0420 and V04/S06/P0061–P0067 are one occurrence | 011 | SL treats HAZUKI@V01 and HAZUKI@V04-S05-S06 as separate states; Y1 lists them separately | n/a | Identical dialogue; V04/S05–S06 retells Y1 spring events | ADDED_CONTEXT (counting correction) | REVISE (state structure: count once) | Erratum E5; SL cross-reference; monograph §2, §22 | INT |
| RR-10 | Y1 C6: the bell boundary violation | 032, 034 | CRL V08 row 16 REVISE | yes | Confirmed; repair dinner added (P0913–P0918) | INDEPENDENT_CONFIRMATION | STRENGTHEN (as a repair cycle) | GL; RL new Hazuki↔Mirei; monograph HZ-M4 | INT |
| RR-11 | Y1 C8: "likes filling meat" is overstated | 062 | Rd V14 lines 170, 781 | yes | Confirmed: one party; お腹にたまるもん; bacon and sausage, in-context reason | MATERIAL_CORRECTION (minor) | DOWNGRADE to SITUATIONAL_CHOICE | Erratum E3; SL new HAZUKI@V14; monograph §14.2 | INT |
| RR-12 | Y1 C10: accepting merit costs her | 036, 055 | CRL V08 row 40; V11-097, V11-098 | yes | Confirmed: やったやん (P1348); held-back tears (P0710) | INDEPENDENT_CONFIRMATION | PRESERVE | Monograph HZ-M2 | INT |
| RR-13 | Y1 H1: aversion to unresolved states | 010, 012, 014, 028, 056, 058; adverse 024, 039 | SL HAZUKI@V04 bullet 1 | yes | Confirmed: P0104 [A], P0786 [B], 腹くくった, P0819–P0821. Added: refusal perceived at P0091; at P0164 she herself calls it his first refusal | INDEPENDENT_CONFIRMATION + INCREASED_SPECIFICITY | PRESERVE (OBSERVED; general rule CANDIDATE_POLICY) | Monograph HZ-M1 | INT |
| RR-14 | Y1 H1 and §3.2.4: "insistence after refusal (P0090–P0096)" | 012, 014 | — | yes | Specified: the refusal is cut off mid-sentence (P0092) and concerns the meeting request. After the confession is refused she presses only for the true reason (P0164–P0166) | INCREASED_SPECIFICITY | PRESERVE with qualifier | Monograph HZ-M1, §20 (2) | INT |
| RR-15 | Y1 H2: earned-position realism | 017, 036, 052, 053, 059 | SL HAZUKI@V01 bullet 3 | yes | Confirmed. Added: no-blame consolation in Y1 (P0543) and Y3 (P0854) | INDEPENDENT_CONFIRMATION + INCREASED_SPECIFICITY | PRESERVE | Monograph HZ-M2; SL new HAZUKI@V12 | INT |
| RR-16 | Y1 H2 (error) and →Taki: "privately criticizes him as ワンマン; redirects blame to Taki's method" (P0815–P0818) | 058, 059 | — | yes | Revised.<br>• P0814: this year's Taki is odd.<br>• P0816: he used to seem more one-man; lately not at all.<br>• P0818: hedged (たまーに).<br>• P0842: she defends the merit method.<br>• P0843: blaming Taki's handling is Midori's line | MATERIAL_CORRECTION (of the specialist finding) | REVISE | Monograph §17, §21; this record §4 (D7) | — |
| RR-17 | Y1 H3: belonging stake with musical self-effacement; open question 5 (V14 solo) | 018, 021, 024, 028, 037, 044, 060, 061; bound 064 | SL HAZUKI@V07 rule; CRL V07 row 12 | yes | Confirmed through V12. V14/S14/P0253–P0258 shows open joy at a solo, which answers open question 5 and bounds the mechanism | INDEPENDENT_CONFIRMATION; NEW_COUNTEREXAMPLE (V14 state) | PRESERVE with valid_until V12 | Monograph HZ-M3, §18; SL new HAZUKI@V14; ML | REC (V14 solo response) |
| RR-18 | Y1 H4: read-and-announce and touch-first intervention with weak boundary calibration | 015, 030–032, 034, 042, 051, 059, 062 | CRL V08 row 16; GL | yes | Confirmed. Added: nickname kept after refusal (V08/S02/P0741 → V08/S03/P0914, V10/S02/P0060, V10/S12/P0965, V11/S04/P0059, P0061); joking intrusion (V08/S03/P0545–P0549) | INDEPENDENT_CONFIRMATION + INCREASED_SPECIFICITY | STRENGTHEN | Monograph HZ-M4; GL; RL new Hazuki↔Mirei | REC (nickname persistence as pattern) |
| RR-19 | Y1 H5: praise credibility weighted by evaluator severity | 008, 029, 039, 045 | SL HAZUKI@V07 rule; RL HAZUKI_REINA@V07 | yes | Confirmed. Added Mirei's technical praise (V10/S12/P0961–P0965) as a third evaluator | INDEPENDENT_CONFIRMATION + ADDED_CONTEXT | PRESERVE (CANDIDATE_POLICY) | Monograph HZ-M5 | INT |
| RR-20 | Y1 §3.2.1: "Kansai to every addressee; no shift to standard Japanese observed" | 026, 035, 037 | VL Hazuki V01 | yes | Contradicted.<br>• V09/S04/P0067 is standard polite, with no Kansai marker, to Riko.<br>• V07/S01/P0717 uses 私 to Taki.<br>• V08/S04/P0989 is polite with Kansai residue | NEW_COUNTEREXAMPLE; MATERIAL_CORRECTION | REVISE | VL; monograph §12, §13 | REC |
| RR-21 | Y1 §3.2.1: "with Taki, plain です (大丈夫です)" | 026 | ML line 164 (range only) | yes | Exact form: 「い、いえ！ 私、大丈夫です！」 — a shift to 私 | INCREASED_SPECIFICITY | REVISE | VL; monograph §12 | REC |
| RR-22 | Y1 §3.2.2: melon "shaved ice"; three occasions | 020, 008, 056 | — | yes | V02/S03/P0076 is メロンアイス (ice cream). V12/S02 cream soda (P0373) and melon soda (P0407) are one occasion. Three occasions in three states stand | MATERIAL_CORRECTION (wording) + INDEPENDENT_CONFIRMATION (category) | PRESERVE category; REVISE description | Monograph §14.2 | REC |
| RR-23 | Y1 §3.2.2: tennis and swimming both at V02/S03/P0027 | 002, 019 | — | yes | Tennis club is at V01/S02/P0072. V02/S03/P0027 is swimming school until elementary | MATERIAL_CORRECTION (locator) | REVISE | Monograph §14.1 | REC |
| RR-24 | Y1 §3.2.2: clothes "indifferent" (EXPLICIT) | 012, 008 | — | yes | P0107: she calls herself as careless about clothes as he is, while tugging an unfamiliar skirt. V04/S09/P0042–P0046: she wishes for Kaori-like softness but thinks it would look odd on her | RIVAL_INTERPRETATION / INCREASED_SPECIFICITY | REVISE (inhibited self-presentation wish; HZ-M7) | Monograph §14.2, HZ-M7 | REC |
| RR-25 | Y1 §3.2.2: pickled cucumber as EXPLICIT_PREFERENCE | 013 | — | yes | P0121: she usually eats few pickles; this one is the exception | INDEPENDENT_CONFIRMATION | PRESERVE (standing exception) | Monograph §14.2 | REC |
| RR-26 | Y1 §3.2.3: "@V04 fear of disgust and pity; prefers being relied on to relying" | 012, 014 | — | yes | Fear verified (P0064, cannot raise her face). Pity-aversion verified (P0163). "Disgust" as the object, and "prefers being relied on", not verified under A4 | PERSISTENT_LIMITATION (unverified parts) | PRESERVE (fear, pity-aversion); OPEN (rest) | Monograph §5, §21 | — |
| RR-27 | Y1 §3.2.4: private insult of Shuuichi (V01/S05/P0557) | 070 | — | yes (by its Receipt) | Not checked | — | OPEN | Monograph §19 (marked UNVERIFIED) | — |
| RR-28 | Y1 §3.2.1: ははーん ×3; 少女漫画 ×2 | 015, 067, 068, 069 | — | yes | Only V01/S04/P0734–P0736 verified | INDEPENDENT_CONFIRMATION (one) | PRESERVE (one); OPEN (others) | Monograph §13 near-miss | — |
| RR-29 | Y1 §3.2.4: dislikes the 歯車 framing (V04/S06/P0019) | 071 | — | yes | Not checked | — | OPEN | — | — |
| RR-30 | JUN Mirei rows 2, 3, 4, 8, 13, 17 | 030–036, 052, 062, 078 | SL line 588 | yes (Receipt shows source reading) | Rows 2, 3, 4, 8 (to P0062) and 17 confirmed; row 13 not read | INDEPENDENT_CONFIRMATION | PRESERVE; row 13 OPEN | RL new Hazuki↔Mirei; monograph §19 | REC (dyad) |
| RR-31 | JUN Satsuki row 8 (easier because Hazuki was A); row 2 (loves Hazuki however she is) | 057 | — | yes | Row 8 confirmed (P0072–P0077) [B]. Row 2: locator not recorded, not checked | INDEPENDENT_CONFIRMATION (row 8) | PRESERVE; OPEN (row 2) | Monograph §9.1, §19 | REC |
| RR-32 | JUN Tsubame row 1: comedy | 041 | — | yes | Confirmed | INDEPENDENT_CONFIRMATION | PRESERVE | Monograph §14.3 | REC |
| RR-33 | KAN §3.6: 加藤先輩; 考えすぎちゃう？; 奏ちゃん and お洒落な曲; thin evidence | 038, 065 | — | receipt not consulted | Confirmed both windows; agree the evidence is thin | INDEPENDENT_CONFIRMATION | PRESERVE | Monograph §13, §19 | REC |
| RR-34 | ADU: 意外と優しい attributed to Hazuki (V12/S02/P0395); Michie's "decide on momentum" advice (P0385–P0392) | 056 | — | receipt not consulted | P0395 is untagged; turn order favours Kumiko. P0385–P0392 confirmed as Hazuki's report [B] | UNRESOLVED_CONFLICT (§15.6 AMBIGUOUS_REFERENT) | OPEN (do not attribute to Hazuki) | Monograph §17, §21 (R6) | — |
| RR-35 | PMY: chair warning at V11/S03/P0775; groundless reassurance at V11/S04/P0133 | 049, 054 | — | receipt not consulted | Content confirmed; chair warning is at P0777 | MATERIAL_CORRECTION (locator, minor) | PRESERVE content | Monograph §15 | — |
| RR-36 | VMY: "he" tips his chair (P0777); Hazuki's question at P0790 | 049, 050 | — | receipt not consulted | The chair-tipper is Hazuki, female. P0790 confirmed | MATERIAL_CORRECTION (§15.6 INCORRECT_IDENTITY_OR_ATTRIBUTION, pronoun) | REVISE | Route to VMY's reviewer; no Hazuki home affected | — |
| RR-37 | VNA: Natsuki calls her bare 葉月; elbow on shoulder and head rub (V04/S04/P0116; V08/S04/P0996) | 035, 075 | — | receipt not consulted | Bare 葉月 confirmed (P0988). Light chop and back rub confirmed (P0984–P0987). Elbow and head rub not checked | INDEPENDENT_CONFIRMATION (address) | PRESERVE; OPEN (gestures) | Monograph §9.1, §15 | — |
| RR-38 | SEN: Takuya's 気持ちが焦ってる (P0740) is NEW; item 7, "Natsuki and Hazuki read Tomoe's withdrawal as a sacrifice (V08/S04/P0991)" | 027, 035 | — | receipt not consulted | P0740 confirmed. P0991 is Natsuki's reading alone. Hazuki grieves and protests the unfairness (P0989), then answers Natsuki's redirection (P0994, by turn order) | P0740: NEW_EVIDENCE (consistent); item 7: MATERIAL_CORRECTION (attribution) | PRESERVE (P0740); REVISE (item 7) | Monograph HZ-M2 (inhibitor), HZ-M8, §20 (9) | REC |
| RR-39 | RIK: Azusa credits a senior's coaching for Hazuki's improvement (V07/S02/P0522–P0524) | 077 | — | receipt not consulted | Not checked | — | OPEN | — | — |
| RR-40 | KAO: Kaori encourages Hazuki (V01/S02/P0329); Kaori proposes a きらきら星-themed piece (V07/S01/P0445–P0446) | 003, 025 | CRL V07 row 11; IL line 168 | receipt not consulted | Both confirmed. Hazuki is absent from the second; whether she learns of it is not shown (§15.6 KNOWLEDGE_BOUNDARY_REQUIRED) | INDEPENDENT_CONFIRMATION | PRESERVE, with knowledge boundary | Monograph §2 (Y1-WINTER), §20 (10) | INT |
| RR-41 | (mine, on the baseline) "Peer correction… lets care become anticipatory"; "Hazuki learns to feel the delay" | 044, 045 | SL HAZUKI@V10 bullet 3; Rd V10 line 963; CRL V1-V10-C085; ML line 229 | n/a | Diagnosis given (P0852–P0856); 「うちにはまだ難しいわ」 (P0857). Mirei's later praise is for long tones and tone shape (P0964). No paragraph showing the timing fixed was found by name search | MATERIAL_CORRECTION (overstatement) / PERSISTENT_LIMITATION | OPEN (downgrade "learns") | Erratum E4; SL HAZUKI@V10; ML line 229 | INT |
| RR-42 | (mine) V10/S12/P0516–P0517 as possible evidence of Hazuki's later romance | 043 | SL line 752 (KUMIKO@V10, correctly Kumiko's jealousy) | n/a | Kumiko catches Hazuki looking at *Kumiko*; Kumiko imagines Hazuki and Shuuichi. This is Kumiko's projection [C] | REJECTED_INFERENCE (for any Hazuki use) | REJECT transfer to Hazuki; PRESERVE as Kumiko's state | Monograph §9.2, §20 (11) | — |
| RR-43 | (mine) V12/S03/P0816–P0821: Hazuki overrides Kumiko's explicit deflection with an institutional reason | 058 | — | n/a | Confirmed; Kumiko's two readings conflict (P0819 versus P0848) | NEW_EVIDENCE + RIVAL_INTERPRETATION | OPEN (R2 kept) | Monograph HZ-M1, §21 | REC |
| RR-44 | (mine) Y3 offices: Midori part leader, Hazuki vice part leader and first-year instruction officer | 047, 048 | No IL entry found for Hazuki's offices | n/a | Confirmed (V11/S02/P0472, P0640) | NEW_EVIDENCE | STRENGTHEN | IL; SL new HAZUKI@V11; monograph §17 | REC |
| RR-45 | (mine) Y3 career decision; Michie as homeroom teacher | 056 | — | n/a | Confirmed (P0372–P0397) | NEW_EVIDENCE | STRENGTHEN | SL new HAZUKI@V12; IL; monograph §14, §17 | REC |
| RR-46 | (mine) V04/S05/P0128–P0129: the サファイア needle | 006 | — | n/a | Confirmed. Midori protests the forbidden name; Hazuki: 名前で呼んだだけ | INDEPENDENT_CONFIRMATION (of Y1 §3.2.1, "switches to 緑輝") | PRESERVE (緑輝 is read サファイア) | VL; monograph §12 | REC |

## 4. Disagreements between specialists and how the source resolves them

| # | Disagreement | Source resolution |
|---|---|---|
| D1 | **Tier.** `S-GRP-Y1` gives FULL_MODEL (Tier A). `S-RC` gives PARTIAL_MODEL, citing a single conflict mechanism, no repair cycle, and later "ensemble presence" | Resolved toward a bounded Tier A. Conflicts are multiple (OCC-009, 010, 017, 018, 031, 032, 053, 058–059). Repair cycles exist (014 → 015; 032 → 034). V07, V11 and V12 conduct is differentiated (024, 026, 028, 029, 053, 055, 056, 059). Both specialists agree there is no Y3 interior; that remains the largest gap, and `S-RC`'s placement stays as the fallback (RR-02) |
| D2 | **Number of post-rejection occurrences.** `S-RC` M4 has one occurrence. `S-GRP-Y1` adds the V07 guilt release only as a relationship line | Two occurrences in distinct states: V04/S06/P0150–P0187 and V07/S01/P0749–P0759. The V01/S04/P0727 apology belongs to the same reparative arc (RR-03) |
| D3 | **Tomoe.** `S-GRP-SENIORS` item 7 says Natsuki *and* Hazuki read Tomoe's withdrawal as a sacrifice. `S-GRP-Y1` says Hazuki grieves their shared promise | V08/S04/P0989 is Hazuki's grief and protest; P0991 is Natsuki's sacrifice reading. `S-GRP-Y1` is right (RR-38) |
| D4 | **意外と優しい (V12/S02/P0395).** `S-GRP-ADULTS` attributes it to Hazuki; no other specialist addresses it | The line is untagged and turn order favours Kumiko. Kept unresolved [G] and not used (RR-34) |
| D5 | **Gender of the chair-tipper.** `S-VOX-MAYU` says "he" at V11/S03/P0777; every other record says Hazuki | The source shows Hazuki. Pronoun error (RR-36) |
| D6 | **Dialect.** `S-GRP-Y1` holds that her Kansai never shifts; its own table also records that she uses です with Taki. No other specialist disagrees | V09/S04/P0067 (standard polite to Riko) and V07/S01/P0717 (私 to Taki) settle it against "never shifts" (RR-20, RR-21) |
| D7 | **Taki.** `S-GRP-Y1` says she privately criticizes Taki as ワンマン and redirects blame to his method. No other specialist addresses it | V12/S03/P0814–P0818: this year he is odd; he *used to* seem one-man, lately not; hedged. P0842: she defends the method. P0843: the blame is Midori's (RR-16) |
| D8 | **Natsuki's gestures.** `S-VOX-NATSUKI` reports an elbow on the shoulder and a head rub; `S-GRP-Y1` reports none | Partly resolved. A chop and a back rub are confirmed at V08/S04/P0984–P0987; the rest is unchecked (RR-37) |
| D9 | **Kumiko's reading of the deflection override (V12/S03).** This is a conflict inside the source, which `S-GRP-Y1` reports | Both readings are Kumiko's, within one scene: 虎の尾を踏みたがる (P0819) and 楽天的だが馬鹿ではない…タイミングを (P0848). The source does not settle it, so both rival readings are kept (RR-43) |

## 5. Baseline errors in frozen artifacts (erratum candidates)

Frozen readings and checkpoints are not edited. Each erratum below is routed to a mutable home; file C gives the proposed ledger text.

| # | Frozen artifact and locator | Error type | Correct content | Routed to |
|---|---|---|---|---|
| E1 | V12 deep reading, line 274: "Midori's important formulation is that a problem can become large even when nobody is simply bad", citing V12/S03/P0814–P0856 | Speaker misattribution. The cited range also merges Hazuki's and Midori's turns | The line at V12/S03/P0854 is Hazuki's turn. Midori's Y3 contribution in this scene is cohesion advocacy plus blaming Taki's handling (P0841, P0843, P0845) | Claim-revision ledger (new erratum row); CHARACTER_STATE new `HAZUKI@V12` (file C, LC-07) |
| E2 | V04 deep reading, line 216 ("Midori refuses to let 'I might lose' become a retrospective alibi"); CRL V04-018 ("Midori prevents fear of rejection from becoming an excuse", STRENGTHEN) | Motive framing | Hazuki's represented reasons for withdrawing are friendship preservation and dislike of romance (V04/S06/P0033–P0036). Midori attacks those as excuse and self-satisfaction (P0038–P0049). Hazuki first perceives a coming refusal later, at P0091 | Claim-revision ledger: V04-018 → REVISE. RELATIONSHIP line 129 (LC-10). CHARACTER_STATE `HAZUKI@V04-S05-S06` bullet 1 qualifier (LC-02) |
| E3 | V14 deep reading, lines 170 and 781 ("Hazuki likes filling meat") | Overstated preference | One party, two utterances: SITUATIONAL_CHOICE with a preference stated in context (V14/S02/P0020, P0057) | Claim-revision ledger; CHARACTER_STATE new `HAZUKI@V14-END` (LC-08) |
| E4 | V10 deep reading, line 963 ("Hazuki learns to feel the delay"); CRL V1-V10-C085 ("support requires embodied anticipatory timing", acceptable); state ledger `HAZUKI@V10` bullet 3 (mutable) | Overstatement: a learned outcome is not shown | Kumiko diagnoses the lag; Hazuki finds it still hard (P0857). Mirei later praises tone and long tones, not timing (P0961–P0965). Resolution not shown | CHARACTER_STATE `HAZUKI@V10` (LC-05); MUSIC line 229 (LC-22); claim-revision ledger note |
| E5 | State ledger structure: `HAZUKI@V01` and `HAZUKI@V04-S05-S06` as separate states | Chronology and counting. V04/S05–S06 retells Y1 spring; the invitation scene is one occurrence (V01/S04/P0413–P0420 = V04/S06/P0061–P0067) | Cross-reference both entries and count the occurrence once | CHARACTER_STATE (LC-02) |
| E6 | Ledgers overall | Omission, not error. No Hazuki state entries for V08–V09, V11, V12 or V14, and no Hazuki dyads after `HAZUKI_REINA@V07` | — | File C, LC-04, LC-06 to LC-08, LC-12 to LC-17 |

The checkpoints carry no Hazuki-specific error. The V08–V09 checkpoint, line 51, is consistent with the source.

## 6. Qualification recommendation (initiation §5.5.1)

### Recommendation

`QUALIFIED_PENDING` — project-local **Tier A, bounded**. The scope is school states Y1–Y3, with V14 end-state observations held separately.

### Deciding evidence (decided from evidence, not from prominence)

**1. Distinct, verified occurrences across eight states.** 66 occurrences, distinguishing all five context types the method's Tier A requires.

| Context type | Occurrences |
|---|---|
| Ordinary | OCC-008, 020, 039, 041, 054, 062–066 |
| Stressed | OCC-028, 044, 060 |
| Intimate | OCC-010 to 015, 060 |
| Competitive | OCC-017, 036, 055, 059 |
| Institutional | OCC-026, 047, 048, 053, 055, 056, 058 |

**2. Eight mechanisms.** Each has adverse evidence or recorded limits, and a disconfirming observation. Several survive state change:
- HZ-M1: Y1 and Y3.
- HZ-M2: Y1, Y2 and Y3.
- HZ-M3: Y1 to Y3, bounded at V14.
- HZ-M4: Y1 to V14.

**3. Recipient-conditioned voice and conduct.** About fifteen interlocutors, with register counterexamples (RR-20, RR-21).

**4. Interior access in two units.** V04/S05–S06 and V10/S02.

**5. Rejected counter-argument.** `S-RC`'s case for PARTIAL rests on premises the source contradicts (RR-02).

### Largest gaps

1. **No focalized interior in Y3.** Y3 mechanisms are [D], drawn from conduct.
2. **Family and home** are an evidence gap, with one cue only (V10/S02/P0004).
3. **Romance after Y1** is an evidence gap.
4. **No adult state; no V13 occurrence.**
5. **19 earlier-reader items not re-checked** under the A4 bound. They are marked U and are never deciding evidence.
6. **The Y2 timing problem is unresolved** in the text read.

### Fallback

Tier B, if acceptance requires focalized interior in every major state for Tier A.

### Next review trigger

Any of the following:
- the independent fidelity and self-containment review of this draft;
- a cold re-reading of V12/S03/P0839–P0857;
- a sealed-probe run;
- discovery of adverse occurrences in unread V11–V12 windows (notably V11/S04 P0754–P0757 and V12/S04 P0900–P0980).

## 7. Did the baseline treat Hazuki principally as a component of another's development?

**Verdict: qualify.**

### Against the claim (where the baseline treats her as a subject)

- The baseline has its own Hazuki state entries for V01, V04 and V07, with modelling rules.
  - `HAZUKI@V04`: "prosocial choice and active pain coexist".
  - `HAZUKI@V07`: "social brightness does not imply musical self-confidence".
- The V04 relationship rows say explicitly that her friendship choice is "not merely a pre-confession convenience".
- For Y1, the specialists' comparisons and my source checks agree that the baseline treats her as a subject with her own mechanisms.

### For the claim (Y2 onward)

From Y2 on, the baseline treats her principally as a foil or recipient in others' development:

- **No own entries.** There is no Hazuki state entry for V08–V09, V11, V12 or V14. Her V08 conduct appears only inside Mirei's entry (line 588), the V08–V09 checkpoint (Mirei's guilt) and claim rows about Mirei.
- **V10 framed as others' lessons.**
  - Her V10 timing is framed as Kumiko's and Mirei's teaching (`HAZUKI@V10` bullet 3; CRL V1-V10-C085, C105; MIREI@V10 line 779).
  - Her V10 appearance in Kumiko's entry concerns Kumiko's jealousy (line 752).
- **No dyads.** The relationship ledger has no Hazuki dyad after `HAZUKI_REINA@V07`, and that dyad itself is framed through Reina's standards.
- **Lost line.** Her most material Y3 utterance is credited to Midori (E1), so the baseline has no Y3 Hazuki model at all.
- **Specialist comparisons.**
  - `S-GRP-Y1` classes much of its Hazuki material as integration of evidence present in readings but missing from character synthesis (C5 and others).
  - `S-RC`'s "ensemble presence" reading of the later states reproduces the same component view, and the source refutes it (RR-02).

### Reasons for "qualify" rather than "agree"

The component framing is not total. V07 claim rows record her own choice under Taki (row 14) and her own fear (row 12), and the music ledger records her A selection as delayed threshold-crossing (line 257). The pattern is therefore one of state coverage, not of how she is conceived: she is a subject in Y1 and a satellite from Y2 onward.
