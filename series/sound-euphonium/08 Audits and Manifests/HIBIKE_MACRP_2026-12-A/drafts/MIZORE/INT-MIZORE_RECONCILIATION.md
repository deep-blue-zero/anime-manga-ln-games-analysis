---
title: "INT-MIZORE reconciliation record — Yoroizuka Mizore (鎧塚みぞれ)"
artifact_id: INT-MIZORE-RECONCILIATION
artifact_type: macrp_reconciliation_record
run_id: HIBIKE-MACRP-2026-12-A
participant: INT-MIZORE
role: integration author (reviser), wave 2
subject: Yoroizuka Mizore
created: 2026-12-06
updated: 2026-12-06
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
companion_drafts:
  - drafts/MIZORE/HIBIKE_MIZORE_CHARACTER_MONOGRAPH.md
  - drafts/MIZORE/INT-MIZORE_LEDGER_CHANGES.md
---

# INT-MIZORE reconciliation record

This record reconciles three frozen wave-1 findings with the baseline and the source text: S-PSY-MIZORE, S-VOX-MIZORE and S-REL-MIZORE-NOZOMI. It also uses targeted passages from other wave-1 findings that mention Mizore. The record supports the draft monograph and the ledger change set listed in the front matter.

Conventions:
- Occurrence IDs (`OCC-MIZORE-NNN`) are canonical for all three drafts.
- Locators use `HIBIKE-VXX / SNN / P####`. Inside tables the prefix is shortened to `VXX/SNN/P####`.
- Japanese cues are at most about 20 characters long.
- Epistemic labels:
  - [A] DIRECT_OBSERVATION under the stated focalizer.
  - [B] SOURCE_ATTRIBUTED self-report.
  - [C] SOURCE_ATTRIBUTED report or perception of another character, or narratorial summary.
  - [D] ANALYTICAL_INFERENCE within one state.
  - [E] ANALYTICAL_INFERENCE across states.
  - HYPOTHESIS.
  - [G] UNRESOLVED.

## 1. Receipt (W2 §5)

**Role.** INT-MIZORE, wave-2 integration author (reviser) for Yoroizuka Mizore in run HIBIKE-MACRP-2026-12-A.

**Context separation.**
- I worked in an independent subagent context. I received no principal diagnosis beyond the packet files.
- My context was compacted once, after the reading and verification phase and before any output was written. The carry-over summary held only my own notes, the verified results and the packet rules.
- I did not open `coordinator/` or `probes_custody/`, used no web access and ran no git command.
- I opened no drafts folder other than my own output folder. A directory listing showed sibling folders MAYU, NATSUKI and YUUKO; I opened none of them.
- In the baseline repository I did not open `08 Audits and Manifests/HIBIKE_MACRP_2026-12-A/`. I saw its name in a listing only, and stayed out of it to keep this record independent of any run-level diagnosis.

**Packet inputs read.**
- `packets/COMMON_PACKET_W2.md` and `packets/INT-MIZORE.md`, both in full.
- `packets/COMMON_PACKET.md` §2–§3.
- `packets/AMENDMENT_A1.md`.
- `packets/AMENDMENT_A2.md`. It was announced by a coordinator message while this file was being written. I checked its SHA-256 (72f2706a…3118), and it matches the notice.
- `packets/AMENDMENT_A3.md`. It was announced by a coordinator message after files A and B had been drafted. I checked its SHA-256 (f9b76c8a…f642), and it matches the notice.

**Scratch-space disclosure (A3).**
- **(a) Did I list the shared scratchpad?** No. I never listed the runtime's shared scratchpad directory or any of its subfolders.
  - I checked this against my own session transcript. The only commands that touched that path were: one `mkdir -p` of the directory, writing my own helper `win.py` into it, running `win.py`, and reading or truncating my own `readlog.txt`.
  - No `ls`, Glob, Grep or Read was ever directed at that directory.
- **(b) Did I open, read or run any file there that I did not create?** No. The only files I opened, read or ran there were the two I created myself: `win.py` (a source-window printer that logs every window) and `readlog.txt` (its log). I never opened, read or ran `draw.py`, and never touched any folder named `pd3`.
- **Use after A3.** After A3 I stopped using the shared scratchpad entirely. My last access was before A3 arrived: reading my own `readlog.txt` to compute the source-range table below. I created the private folder `_scratch/INT-MIZORE/` and needed no further helper files.

**Findings and drafts seen.**
- Read in full: `findings/S-PSY-MIZORE.md`, `findings/S-VOX-MIZORE.md` and `findings/S-REL-MIZORE-NOZOMI.md`. Before writing, I re-checked their receipts, tables and mechanism sections by targeted extraction.
- Read only as passages matching Mizore's name forms, located with Grep and cited as those participants' observations:
  - S-PSY-NOZOMI
  - S-VOX-NOZOMI
  - S-PSY-YUUKO
  - S-VOX-YUUKO
  - S-REL-YUUKO-NATSUKI
  - AUD-KAORI
- **Optional input under A2:** `findings/S-RC.md` (roster census). Its SHA-256 (2de8c4c5…540ce) matches the notice. I read only its Mizore-bearing parts:
  - the census row (l.184);
  - the focalization map for V02, V04 and V08 (§3.2, l.290-301);
  - corrections F-1 and F-2 (l.318-331);
  - the triage definitions and the Mizore triage entry (§3.6, l.389-417);
  - grep hits for Mizore's name forms.

  Its tier labels are the census author's own and do not decide §6 (R-55).
- I read no wave-2 draft by any other participant.

**Probe material seen.** None.

**Baseline material inspected (read-only).** All of it lies under ``.
- **Governance:** initiation policy §5.5.1; handoff contract §15.6; MACRP protocol §7–§10.
- **Method:** `00 Frameworks and Methods/HIBIKE_CHARACTER_MODELING_METHOD.md`, including §10 (24-section format) and §11 (tiers).
- **Ledgers (`03 Longitudinal Ledgers/`):**
  - The six mutable ledgers, as Mizore and Nozomi blocks and hit lines. Character-state blocks used: MIZORE@V02 (l.156ff), @V04-S10 (l.319), @V07 (l.499), @V08 (l.627), @V09 (l.683), @V10 (l.788) and @V13_RETROSPECTIVE (l.1060). There are no Mizore states for V03, V11, V12 or V14.
  - The V01-V03, V08-V09 and V11-V12 checkpoints, as Mizore lines. The V11-V12 checkpoint has none.
- **Readings (`02 Sequential Readings/`), all frozen:**
  - V02 §4.1, §4.12, §4.25–4.27, §5.3, §7.3 and §12.3, plus l.552, l.825 and l.875.
  - V04 S10 and §5.6.
  - V07 §6.
  - V08 §30 and §32.10.
  - V09 §6 (l.206–218).
  - V10 §25 (l.620–632) and §35.
  - V13 §13–15, §25.3 and §31.
  - V14 l.288, l.667 and l.730.
  - The V03 and V12 readings were checked by grep: they have no Mizore entries.
- **Existing monographs:** not used. No Mizore monograph exists.

**Source ranges read (verification only).**
- All windows were read in the working-plane text `text/HIBIKE-VXX.txt`. Many lines were truncated to 120–260 characters.
- Counts are paragraphs actually printed. Each share is the count divided by the volume's paragraph count.

| Volume | Ranges | ¶ read | Share |
|---|---|---|---|
| V02 | S01 P0024-0030, P0044-0049; S02 P0343-0346, P0655-0658, P0972-0979; S03 P0157-0169, P0359-0365, P0381-0400, P0462-0470; S04 P0264-0345, P0350-0392 | 203 / 2645 | 7.7% |
| V03 | S02 P0343-0346; S04 P1142-1166 | 29 / 3073 | 0.9% |
| V04 | S10 P0001-0020, P0041-0068 | 48 / 2186 | 2.2% |
| V07 | S01 P0001-0002, P0089-0094, P0276-0292, P0332-0340, P0403-0408 | 40 / 1658 | 2.4% |
| V08 | S01 P0012-0033; S05 P0038-0050 | 35 / 3308 | 1.1% |
| V09 | S03 P0082-0090, P0114-0126, P0196-0218, P0232-0241; S04 P0286-0300, P0588-0640, P0679-0686, P0712-0718, P0736-0757, P0855-0867, P1244-1310; S05 P0189-0201 | 253 / 3213 | 7.9% |
| V10 | S01 P0064-0090, P0104-0106; S12 P0226-0256, P0668-0740; S13 P0013-0060 | 182 / 2366 | 7.7% |
| V12 | S02 P0696-0712, P0728-0744; S03 P0024-0033 | 42 / 3315 | 1.3% |
| V13 | S02 P0440-0457, P0626-0636, P0884-0892; S03 P0003-0015, P0276-0306, P0545-0582, P0605-0620; S04 P0127-0141, P0488-0492 | 156 / 2760 | 5.7% |
| V14 | S07 P0024-0045, P0060-0074 | 37 / 2166 | 1.7% |

- **Name-hit greps (hit lines only, not window reads):** V09/S05 P0001-0160 and V09/S04 after P1441. Neither has a Mizore hit.
- **Re-checks:** speaker checks inside ranges already read: V04/S10 P0006; V07/S01 P0337, P0403-0408; V09/S03 P0118-0126; V10/S12 P0233; V12/S02 P0710-0712, P0733-0736; V14/S07 P0034-0036.
- **New paragraphs beyond the logged windows (included in the table):**
  - V09/S03 P0114-0117: 4 ¶, context for Ririka's request.
  - V07/S01 P0001-0002: 2 ¶, seen incidentally while checking the text-file format.
- **Not read:** V01, V05, V06 and V11.
- **Order of work:** I read the specialists' findings and the baseline first and the source second. This is the expected order for wave-2 verification.

**Auto-loaded instructions observed (not used as evidence).**
- The workspace `AGENTS.md` (file-placement and git boundary rules).
- A user auto-memory index.
- A git-status snapshot of an unrelated branch.
- A runtime reminder about commit attribution. No commit was made.

**Latent-knowledge statement.**
- I recognise the work as *Sound! Euphonium*.
- I am aware that anime adaptations exist, including a film centred on Mizore and Nozomi, and I have general background familiarity with the series.
- I used no recalled or adaptation detail as evidence. In particular I did not supply, from memory, the form Mizore uses to address Kumiko. It stays an evidence gap (R-44).

**Observed model and effort settings.**
- Runtime model identifier: [model identifier withheld: operator rule, no model identifiers in repository artifacts; as recorded by the participant; matches the owner-specified model: yes]. Effort setting: UNKNOWN (not exposed).
- This identifier is recorded only because W2 §5 requires it in the Receipt. It appears nowhere else in this draft set, which follows the W2 §4 rule against naming a model in drafts.

## 2. Occurrence register

Column key:
- **Foc** is the focalizer: Miz, Kum, Noz, Yuu, Nat, or Narr (narratorial recap).
- **W2** shows whether I verified the occurrence in the source during this wave:
  - **Y**: read in my windows.
  - **†**: specialist-inspected only and not re-verified. Such rows are used only where the claim is not contested.
- **Re-presentations** are linked to their originals and are never counted as independent support.

| OCC | Locator | Foc | State | Situation (one line) | Maps to (specialist IDs; baseline) | Re-presentation link | W2 |
|---|---|---|---|---|---|---|---|
| OCC-MIZORE-001 | V02/S01/P0018 | Miz | JHS3 | Hears her own voice as flatter and more inorganic than she intended | S-VOX F-09 | — | † |
| OCC-MIZORE-002 | V02/S01/P0026-0028 | Miz | JHS3 | Blames the previous silver on too little effort. New president Nozomi exhorts the group 「マジで全国行こうな」; Mizore nods silently | S-PSY O2; S-REL F10 (origin, HYPOTHESIS) | Candidate origin of OCC-054 P1247 | Y |
| OCC-MIZORE-003 | V02/S01/P0046-0049 | Miz | JHS3 | Feigns sleep; the unspoken thought 「大嫌い」 | S-PSY O1; S-VOX F-09; char ledger MIZORE@V02 "Spoken baseline" | — | Y |
| OCC-MIZORE-004 | V02/S02/P0343-0346 | Kum | Y2_PRECRISIS | Evasive formula 「さあ、知らない」 to Kumiko | S-VOX F-06; voice ledger V02 | Formula recurs at OCC-048 P0609 (separate occurrence) | Y |
| OCC-MIZORE-005 | V02/S02/P0655-0658 | Kum | Y2_PRECRISIS | Kumiko infers from Mizore's early practice that she must love the band | S-PSY O5 | — | Y |
| OCC-MIZORE-006 | V02/S02/P0798-0819 | Kum | Y2_PRECRISIS | Somatic distress and flight at Nozomi's flute | char ledger "Somatic trigger"; gesture ledger V02; S-VOX F-14 | — | † |
| OCC-MIZORE-007 | V02/S02/P0972-0979 | Kum | Y2_PRECRISIS | Kumiko notes she has no Kansai speech; 「住んでない。なぜ？」; the cause is a cousin in Saitama, hedged with たぶん (P0977) | S-VOX F-01; V02 reading §7.3, l.825 | — | Y |
| OCC-MIZORE-008 | V02/S03/P0157-0169 | Kum | Y2_PRECRISIS | Nozomi tells Kumiko why she did not ask Mizore: nobody asked, there was no need (P0168), 「あんま覚えてないや」. Kumiko privately suspects jealousy (P0160-0162). Mizore is absent | S-REL F2, §5.1(1); V02 reading l.552, l.875 | — | Y |
| OCC-MIZORE-009 | V02/S03/P0359-0366 | Kum | Y2_PRECRISIS | 「べつに」 about games; 「その曲、やめて」 「ダフニスとクロエ。嫌い」; bench-pat | S-VOX §5.3, F-15, O4 | — | Y (P0359-0365) |
| OCC-MIZORE-010 | V02/S03/P0381-0400 | Kum | Y2_PRECRISIS | Contest-unfairness theory; 「こんなの、なくなってしまえばいいのに」, then 「ごめん」 | char ledger "Competition theory"; S-VOX F-08 | — | Y |
| OCC-MIZORE-011 | V02/S03/P0462-0470 | Kum | Y2_PRECRISIS | Echo 「ロボット？」 (P0464); naming answer 「……三日月」 (P0468) | S-VOX F-05 | — | Y |
| OCC-MIZORE-012 | V02/S04/P0273 | Kum | Y2_REPAIR | 「違う。希美は、悪くない。悪いのは、全部… | S-PSY §3.4, §3.7, M3 (cited as P0287 — locator error, R-50); V02 reading | — | Y |
| OCC-MIZORE-013 | V02/S04/P0281-0299 | Kum | Y2_REPAIR | History to Kumiko: no interest in band at first (P0281); joined the middle-school band because Nozomi invited her (P0283-0285); describes herself as hating talking to people; joined the high-school band fearing the tie would lapse (P0295); practice as insurance, 「怖かったから」 (P0297-0299) | S-PSY O5, O7; S-VOX F-10; char ledger "Technique function" | — | Y |
| OCC-MIZORE-014 | V02/S04/P0287, P0303-0310 | Kum | Y2_REPAIR | 「希美は、特別なの」 and 「大切な友達」 (P0287); 気持ち悪い (P0305/P0308); the contest should vanish (P0310), a second occurrence after OCC-010 | char ledger "Core threat" P0287-0305; S-VOX §5.1 | — | Y |
| OCC-MIZORE-015 | V02/S04/P0316-0339 | Kum | Y2_REPAIR | With Yuuko: 「私には希美しかいない」 (P0320); pity accusation (P0328); 「……痛い」 (P0331); grips Yuuko's hem (P0338); guilt toward those who quit (P0339) | S-PSY O8; S-VOX F-12, F-13; char ledger "Yuuko update" | — | Y |
| OCC-MIZORE-016 | V02/S04/P0356-0392 | Kum | Y2_REPAIR | Grips Yuuko's arm (P0356) and hem (P0360); asks Nozomi why she was not invited; 「誘う必要なんてなかった」 (P0366) and respect for her persistence (P0369); 「勘違いなんて、してない」 (P0377), which Kumiko reads as a lie (P0380); asks Nozomi to listen to and practise with her, with a hedged request (P0385-0391) | S-PSY O9; S-REL F2, A-repair; S-VOX F-07; char ledger "Nozomi update" P0369, P0375; rel ledger l.53 | Original of OCC-074 | Y |
| OCC-MIZORE-017 | V02/S04/P0589-0631 | Kum | Y2_REPAIR | Says she will play for Nozomi (P0594); the transformed solo | char ledger "Expression"; music ledger V02 | — | † |
| OCC-MIZORE-018 | V02/S05/P0041 | Kum | Y2_REPAIR | 「たったいま、好きになった」 (competition) | char ledger "Competition ending"; voice ledger V02 | — | † |
| OCC-MIZORE-019 | V03/S02/P0345 | Narr | (recap) | Narratorial recap: she overcame the trauma at Kansai with Yuuko's support | S-PSY O11 | — | Y |
| OCC-MIZORE-020 | V03/S04/P1142-1166 | Kum | Y2_AUTUMN | 「最高のリード」; nerves before her first nationals; 「金賞だったら、希美が褒めてくれる」 (P1157); fist bump attributed to Yuuko's custom (P1161-1163) | S-PSY O10 (state table cites P1149-1150; correct is P1157); S-VOX F-16; no V03 reading entry | — | Y |
| OCC-MIZORE-021 | V04/S10/P0001-0020 | Miz | Y1_QUIT_DAY | Only Nozomi made the A team bearable (P0005); asks a senior politely why Nozomi is absent (P0006, P0011); learns of the quitting; considers clinging or anger, does neither, 「動くことが怖かった」 (P0013-0018) | S-PSY O3; S-VOX F-04; S-REL §3.1; char ledger @V04-S10 | — | Y |
| OCC-MIZORE-022 | V04/S10/P0041-0054 | Miz | Y1_QUIT_DAY | 「香織先輩は、いい人だね」 (P0041); blames no one; in her own thought, 「幼馴染み。ただ、それだけ」 (P0043); 空っぽ (P0049); Yuuko suggests music college or an orchestra abroad, answered 「……そうかな」 (P0050-0054) | S-PSY O4; contradicts S-VOX §5.1 and S-REL BC-02 "never" rule (R-26) | — | Y |
| OCC-MIZORE-023 | V04/S10/P0062-0068 | Miz | Y1_QUIT_DAY | Imagines Yuuko's view as pity for 「幼馴染みに見捨てられた」 her (P0062); 「……ありがとう」 (P0063); swallows the pity question (P0067-0068) | S-PSY O8; voice ledger V04; gesture ledger V04; rel ledger V04 | — | Y |
| OCC-MIZORE-024 | V04/S11/P0105-0128 | Kum | Y2_AUTUMN | Festival service talk; tugs Nozomi's sleeve (P0124); offers Nozomi a crepe, which is declined; visibly disappointed (P0125-0128) | S-VOX F-13, O18, M4; S-VOX-NOZOMI | — | † |
| OCC-MIZORE-025 | V07/S01/P0001-0002 | Kum | Y2_WINTER_CHAIR | Grips the cuffs of her uniform sleeves, bows, 「……よろしく」 | S-VOX F-13 | — | Y (re-check) |
| OCC-MIZORE-026 | V07/S01/P0089-0094 | Kum | Y2_WINTER_CHAIR | Public announcement ending 「……ます」, eyes on her feet | S-VOX F-17 | — | Y |
| OCC-MIZORE-027 | V07/S01/P0253-0257 | Kum | Y2_WINTER_CHAIR | 「どっちも、やろ」 (volitional), then starts writing the program | S-VOX F-02; S-PSY P6 | — | † |
| OCC-MIZORE-028 | V07/S01/P0276-0292 | Kum | Y2_WINTER_CHAIR | Survey left blank; 「希望とか、あんまりない」; 「……浦島太郎」 repeated when not understood; then 「あれ、やりたい」 | S-VOX F-05, F-07; voice ledger V07 | — | Y |
| OCC-MIZORE-029 | V07/S01/P0332-0340 | Kum | Y2_WINTER_CHAIR | Privately to co-chair Kumiko: a run of hard pieces means players tire and cannot play, and 「やっぱり変」 (P0337) | S-PSY O12, P3 | — | Y |
| OCC-MIZORE-030 | V07/S01/P0403-0408 | Kum | Y2_WINTER_CHAIR | Former president Ogasawara asks about the new president; Mizore answers before Kumiko, gripping her skirt hem: 「優子は頑張ってます。すごく」. Kaori (みぞれちゃん); 「……はい。安心して、大丈夫です」 | S-VOX F-04, F-13; AUD-KAORI; institutional ledger V07 l.164 | — | Y |
| OCC-MIZORE-031 | V07/S01/P0482-0554 | Kum | Y2_WINTER_CHAIR | Program curation under 「……楽しい、こと」; encores chosen to pre-empt a Yuuko–Natsuki fight; teasing narrowed eyes (P0549) | voice ledger V07 l.289; music ledger l.162; S-PSY P6; S-VOX F-12 | — | † |
| OCC-MIZORE-032 | V07/S02/P0168-0191 | Kum | Y2_WINTER_CHAIR | Gives a gift together with thanks | S-PSY P5; S-VOX F-08 | — | † |
| OCC-MIZORE-033 | V08/S01/P0012-0033 | Miz | Y3_SPRING | Keyholder by tacit rule (P0012); aborted question 「希美はさ、」 (P0013-0017); grips her chest cloth (P0016); sees Nozomi's smile as 作り物めいて (P0018); 「……希美は練習、好きだね」 (P0020); 「そうだね」, voiced flatter than intended (P0025-0028); wishes the performance never comes (P0032-0033) | S-VOX F-03, F-06, F-09; voice ledger V08 l.323 | — | Y |
| OCC-MIZORE-034 | V08/S02/P0318 | Kum | Y3_SPRING | Oboe trivia to juniors closing with 「……おもしろかった？」 | S-VOX F-03, F-12 | — | † |
| OCC-MIZORE-035 | V08/S04/P0530-0566 | Kum | Y3_SPRING | Music college if Nozomi applies; stiffens when Nozomi widens the festival plan; asked whom she would invite: 「……いない」 | S-REL A (jealousy); rel ledger V08 l.342 | — | † |
| OCC-MIZORE-036 | V08/S05/P0006-0024 | Miz | Y3_SPRING | Niiyama recognises her possibility and offers support; formula with rising intonation 「ありがとうございます？」 | S-VOX F-04; music ledger l.195 | — | † |
| OCC-MIZORE-037 | V08/S05/P0038-0050 | Miz | Y3_SPRING | Notices a shadow on Nozomi's face at Niiyama's name and asks anxiously 「希美？」 (P0041-0042); Nozomi might apply (P0044); 「希美が受けるなら、私も」 (P0046/P0049); the narrator says that was her only reason (P0050) | S-PSY P1; S-REL A; rel ledger V08 l.343 | — | Y |
| OCC-MIZORE-038 | V09/S01/P0004 | Noz | Y3_SUMMER_PRE | Mizore's gaze causes Nozomi visceral discomfort | gesture ledger V09 l.278; S-REL B | — | † |
| OCC-MIZORE-039 | V09/S03/P0082-0090 | Kum | Y3_SUMMER_PRE | Knows Nozomi is visiting many schools; 「志望校がひとつだけ」; piano and theory preparation | S-PSY O16; S-VOX O28 | — | Y |
| OCC-MIZORE-040 | V09/S03/P0103-0113 | Kum | Y3_SUMMER_PRE | Grand piano at home and childhood lessons; 「全然、普通」 | S-VOX O6 | — | † |
| OCC-MIZORE-041 | V09/S03/P0114-0126 | Kum | Y3_SUMMER_PRE | Ririka asks boldly to come; 「……べつに、来てもいい」; 「いい。無理してない」; eyes on the far end of the flute section; 「後輩は大事にしろって、希美が言ってたか… | S-PSY P1; S-REL BC-11 | — | Y |
| OCC-MIZORE-042 | V09/S03/P0196-0241 | Kum | Y3_SUMMER_PRE | 「ほかの子、誘っていい？」 to Nozomi, because 剣崎さん wanted to play together; invites Kumiko, 「……来る？」 (P0216); 「希美は、そっちのほうが好き……でしょ？… (P0234), citing Nozomi's festival remark (P0238); Nozomi's cheek twitches and she crumples the rag; no Mizore reaction recorded (P0241) | S-PSY P1; S-REL A, BC-11; S-VOX F-07, F-18; gesture ledger l.279 | — | Y |
| OCC-MIZORE-043 | V09/S03/P0601-0616 | Kum | Y3_SUMMER_PRE | Pool referee: starts the race early and awards 「……一点」 | S-VOX F-12; S-VOX F-05 (「……審判」) | — | † |
| OCC-MIZORE-044 | V09/S04/P0203, P0282 | Kum | Y3_SUMMER_PRE | Rhythm game on a violet handheld; perfect clear | S-VOX O4 | — | † |
| OCC-MIZORE-045 | V09/S04/P0267-0281 | Kum | Y3_SUMMER_PRE | Defends Yuuko's not forcing a junior; 「信用、できるはずがない」 (P0277); the closed-in fantasy (P0281) | S-PSY P3, state table; S-REL A; S-VOX F-18 | — | † |
| OCC-MIZORE-046 | V09/S04/P0286-0300 | Kum | Y3_SUMMER_PRE | Kumiko proposes the 大好きのハグ as an icebreaker; 「それ、南中の」; 「私はそれ、嫌い」; 「誰とも、やらなかったから。……希美とも」; headphones; 「おやすみ」 | S-PSY O13; S-VOX §5.2, M6; V09 reading §6.2 l.218; claim ledger row 25 | — | Y |
| OCC-MIZORE-047 | V09/S04/P0578-0586 | Kum | Y3_SUMMER_PRE | Walking alone at night; sneakers off; will not play outdoors because the reed may crack (P0581) | S-VOX O3, O5, F-14 | — | † |
| OCC-MIZORE-048 | V09/S04/P0588-0640 | Kum | Y3_SUMMER_PRE | Dawn talk: 「足りてない私のせい」 (P0592); echo 「期待、」 (P0594); 「ずっと、一緒にいてほしい」 (P0603); 「気持ち悪い？」 (P0605); 「さあ。知らない」 (P0609); 「希美が決めたことが、私の決めたこと」 (P0613); remembers saying Nozomi tours other schools (P0618-0619); 「矛盾？」 (P0623); 「わからない」 (P0626); knees-up (P0631); bare 「ねえ、」 to Kumiko (P0632); 「さっきの曲、もう一回聞きたい」 (P0635); 「その音、好き」 (P0638) | S-PSY O2, O16, P1; S-REL A, BC-05; S-VOX F-05, F-06, F-07, F-14; rel ledger V09 l.377 | — | Y |
| OCC-MIZORE-049 | V09/S04/P0668-0709 | Kum | Y3_BREAKTHROUGH | Self-sought consultation with Niiyama: a polite long turn (P0680); a plain curious question 「……それが、旦那さん？」 (P0683); a special person need not be one type (P0686); Liz/blue-bird reframe; grips Niiyama's hem (P0672) | S-VOX F-04, F-13; music ledger V09 l.207-208 | — | Y (P0679-0686); † rest |
| OCC-MIZORE-050 | V09/S04/P0712-0718 | Kum | Y3_BREAKTHROUGH | 「あの、」 「通しで吹いて、いいですか」 to Taki; 「はい」 | S-VOX F-04, F-07; gesture ledger l.281 | — | Y |
| OCC-MIZORE-051 | V09/S04/P0736-0757 | Kum | Y3_BREAKTHROUGH | 「でも、」 with eyes on the downcast Nozomi; score and tempo correct, the sound overwhelms the ensemble (P0742); 「できます」 to Taki (P0745); wants to follow Nozomi but cannot leave the members (P0756) | S-PSY O15, M7; music ledger l.209-210 | — | Y |
| OCC-MIZORE-052 | V09/S04/P0801-0829 | Kum | Y3_BREAKTHROUGH | Nozomi confesses envy and rivalry to Kumiko (P0808-0814); Mizore absent | S-REL F2 §5.1(4), F9; S-PSY-NOZOMI (P0804, P0824) | — | † |
| OCC-MIZORE-053 | V09/S04/P0855-0867 | Kum | Y3_BREAKTHROUGH | Kumiko notes she is not listening in this mode (P0857); she only watched the hug fad; 「誘われるのを待ってばっかり」; wonders whether telling her feelings would have changed things | S-PSY O14; S-VOX §5.2 | — | Y |
| OCC-MIZORE-054 | V09/S04/P1244-1279 | Kum | Y3_BREAKTHROUGH | Confrontation: 「中学ぶり」 (P1244); the promise, and Nozomi's 「そうやっけ？」 (P1247-1248); 「私、知ってる」, the mock exam (P1251-1253); 「いつも勝手」, 「ずっといま」 (P1259-1263); 「希美と一緒にいたかったから！」 (P1266); 「希美が、重すぎるの」 (P1275); apology and thanks (P1279) | S-PSY O16, M3; S-REL F10, F17, A; voice ledger V09; rel ledger V09 l.366 | — | Y |
| OCC-MIZORE-055 | V09/S04/P1281-1290 | Kum | Y3_BREAKTHROUGH | Nozomi sees Yuuko (P1281); 「怒れない」 (P1283); 「希美の選択」 (P1285); Nozomi 「なんかキツイな」 (P1287); 「嫌だった？」 (P1288); 「どういたしまして？」 (P1290) | S-REL F17; S-VOX F-04 | — | Y |
| OCC-MIZORE-056 | V09/S04/P1292-1309 | Kum | Y3_BREAKTHROUGH | Opens her arms: 「……大好きのハグ」 (P1294); thanks for their first meeting (P1298-1302); 「大好き」 (P1304); notices Nozomi stiffen, 「希美？」 (P1305); Nozomi deflects to the oboe and pushes her back (P1306-1307); Kumiko thinks Nozomi knew they were watched (P1309) | S-REL BC-08; S-VOX F-16; gesture ledger l.282; rel ledger l.366 | — | Y |
| OCC-MIZORE-057 | V09/S05/P0189-0201 | Kum | Y3_POST_KANSAI | 「待って」; grips Kumiko's hem; 「私、いっぱい考えた」; will continue the oboe without Nozomi, music as Nozomi's gift | S-PSY M4, M5; S-REL BC-05; S-VOX F-13; rel ledger l.367 | — | Y |
| OCC-MIZORE-058 | V10/S01/P0038-0039 | Noz | GRADUATION | Nozomi involuntarily denies Mizore's professional prospects in thought | S-PSY-NOZOMI | — | † |
| OCC-MIZORE-059 | V10/S01/P0064-0090 | Noz | GRADUATION | 「大事な話」, unexplained (P0066-0068); reports the thanks contest (P0071-0073); turns toward Yuuko (P0077); checks Yuuko's gaze, then tugs Nozomi's hem (P0079); 「さっき、言いかけてた」; 「……うれしい」 「ありがとう、希美」 (P0088-0090) | S-PSY O18; S-REL B, BC-12; char ledger NOZOMI@V10 | P0071-0073 re-presents OCC-064 | Y |
| OCC-MIZORE-060 | V10/S01/P0104-0106 | Noz | GRADUATION | Mizore, looking knowing, murmurs that the two (Yuuko and Natsuki) are 「引き分け」 | S-PSY P6; S-VOX F-12; S-REL pair E (misattributes it to Nozomi, R-31) | — | Y |
| OCC-MIZORE-061 | V10/S12/P0226-0256 | Kum | Y3_RETIRED_EXAM | Taki gives her a room and occasional exam coaching (P0231); first refusal of the ensemble contest: retired, and cannot do contest practice through March (P0233); Kumiko recalls Reina's 意外に自信家 (P0234); 「……ならよかった」 (P0236); 「そうじゃなくて、」, then 「やっぱり、いい」 (P0242-0254) | S-PSY O17, P4; S-VOX F-06; music ledger V10 | — | Y |
| OCC-MIZORE-062 | V10/S12/P0668-0711 | Kum | Y3_RETIRED_EXAM | Mizore absent. Nozomi proposes inviting her; Yuuko objects coldly on exam grounds (P0673-0674); Nozomi says she will decline if she must (P0676); Yuuko says she will accept if Nozomi asks (P0677); 「そこまで馬鹿じゃない」 (P0679); Yuuko falls silent; the invitation is routed through Kumiko (P0700-0702) | S-REL F7, F15, BC-06; V10 reading §25 l.624 | — | Y |
| OCC-MIZORE-063 | V10/S12/P0712-0740 | Kum | Y3_RETIRED_EXAM | 「……どうしたの」 (P0715); 「提案？」 (P0720); Kumiko's offer names exam busyness as an exit (P0721); 「私は出ない」, with no reason given (P0724); Kumiko is both surprised and not (P0725); 「誘ってくれてうれしかった」 (P0730); asks Kumiko to relay thanks (P0732); 「自分でも言うよ？」 (P0735); Nozomi probably knew (P0739) | S-PSY P4; S-REL F15; S-VOX F-06; V10 reading §25 l.628-630; char ledger @V10; rel ledger l.414; voice ledger l.402 | — | Y |
| OCC-MIZORE-064 | V10/S13/P0013-0060 | Yuu | GRADUATION | Runs, which is rare; 「優子がいたから」; 「挨拶は大事」; prompted by Yuuko's remark (P0030), 「だから優子は、私を助けてくれたの？」 (P0031); Yuuko's fear (P0032); 「助けてくれてた。ずっと」 (P0035); 「だから、走った」 (P0037); takes Yuuko's hand (P0040); thanks (P0041); 「私、ダメなこと言った？」 (P0044); thanks contest, 「私の負け」 (P0052-0060) | S-PSY O8, O19, P5; S-REL F14; S-VOX F-08, F-12, F-16; S-PSY-YUUKO; char ledger @V10; rel ledger l.415 | Original of OCC-059 P0071-0073 | Y |
| OCC-MIZORE-065 | V12/S02/P0696-0712 | Kum | UNI1_V12 | Concert program; the first piece is *Daphnis et Chloé* (P0697-0704); Nozomi reports that Mizore played the solo with assurance (P0708); Yuuko's worry about her standing at music college; Natsuki: 「過保護か」 (P0710-0712) | S-PSY O20; S-VOX §5.3, F-08; no V12 reading or ledger entry | — | Y |
| OCC-MIZORE-066 | V12/S02/P0728-0744 | Kum | UNI1_V12 | Runs through the hall in her dress, 「希美！」 first (P0731); Yuuko's hand on her shoulder, 「みぞれ、落ち着いて」 (P0734-0735); Nozomi's praise (P0737); 「みんな、来てくれてありがとう」 (P0741); a strikingly clear voice (P0742) | S-PSY O20; S-VOX F-08 | — | Y |
| OCC-MIZORE-067 | V12/S03/P0024-0033 | Kum | UNI1_V12 | Taki: Niiyama has high expectations; he has thought a lot since "that performance last year" | S-PSY O21 | — | Y |
| OCC-MIZORE-068 | V13/S02/P0440-0457 | Nat | Y1_APRIL (retro) | Oboe because Nozomi said to join the band, not to play oboe (P0442-0444); 幼馴染み? 「違う」; friend? 「多分」 (P0446-0449); 「……希美といられるだけでいい」, then 「なんでもない」 (P0452-0455); Natsuki is put off (P0457) | S-REL F1, A; S-VOX §5.1, F-06; S-PSY state table | — | Y |
| OCC-MIZORE-069 | V13/S02/P0626-0636 | Nat | Y1_QUIT_DAY (retro) | Mizore, an A member, was not on the walk where quitting was proposed (P0630-0631); Nozomi said 「保留」 (P0634) | S-REL §5.1(3) | — | Y |
| OCC-MIZORE-070 | V13/S02/P0884-0892 | Nat | Y1 (retro) | Yuuko's theory: Mizore chose Kitauji for Nozomi and would have quit if Nozomi had asked (P0888) | S-REL F16; S-VOX §5.9 | — | Y |
| OCC-MIZORE-071 | V13/S03/P0003-0015 | Nat | Y3_POST_ACCEPTANCE | Yuuko orders her a parfait unasked; she tilts her head and nods vaguely (P0003-0007); passed by a competitive recommendation route (P0008); 「受かった」, copying Natsuki's peace sign (P0009); Niiyama recommended the school and she chose it readily, never saying she wants to be a professional [C] (P0013-0015) | S-VOX O15, F-16, O28; S-VOX-YUUKO | — | Y |
| OCC-MIZORE-072 | V13/S03/≈P0073-0078 | Nat | Y3_POST_ACCEPTANCE | Says she cannot imagine wanting a partner | S-VOX preference table | — | † |
| OCC-MIZORE-073 | V13/S03/P0277-0289 | Nat | Y2_PRECRISIS (retro, iterative) | Natsuki remembers Mizore crouched with a towel, voicing fear and 気持ち悪い to Yuuko and Natsuki; 「三人だけの秘密」; Natsuki's harsh reading; Nozomi kept out (P0287) | S-PSY O23; S-REL F4; S-VOX §5.6 | Echoes the wording of OCC-014 but differs in witnesses and objects; may partly overlap V02/S04 [G] | Y |
| OCC-MIZORE-074 | V13/S03/P0290-0297 | Nat | Y2_REPAIR (retro) | Natsuki's memory of Nozomi's explanation; P0294 repeats P0369 | S-REL F3; S-VOX §5.6; rel ledger l.549; char ledger l.1072; V13 reading §15.1 | **Re-presentation of OCC-016**; not independent | Y |
| OCC-MIZORE-075 | V13/S03/P0298-0306 | Nat | Y3_POST_ACCEPTANCE | Factional allegiance: 夏紀は希美の味方 (P0298-0300); Yuuko: Mizore never said aloud that she wanted to be together (P0303) | S-REL F5; S-VOX §5.7 | — | Y |
| OCC-MIZORE-076 | V13/S03/P0395-0421 | Nat | Y3_POST_ACCEPTANCE | Free fall ×5; 「次はコレがいい」; 「夏紀と乗りたい」 | S-VOX O20, F-07; gesture ledger l.360; char ledger @V13 | — | † |
| OCC-MIZORE-077 | V13/S03/P0435-0441 | Nat | Y3_POST_ACCEPTANCE | Her mother buys her clothes; 「なんでもいい」 if wearable | S-VOX O9 | — | † |
| OCC-MIZORE-078 | V13/S03/P0454-0471 | Nat | Y3_POST_ACCEPTANCE | 「夏紀は夏紀」 | char ledger @V13; rel ledger l.543; voice ledger l.507 | — | † |
| OCC-MIZORE-079 | V13/S03/P0483-0510 | Nat | Y3_POST_ACCEPTANCE | Raises the Reticulum star topic unprompted, knowledge learned from Nozomi | S-VOX O24, §5.5 | — | † |
| OCC-MIZORE-080 | V13/S03/P0528-0540 | Nat | Y3_POST_ACCEPTANCE | Natsuki is good to Mizore; she rejects hidden motive as the measure | char ledger @V13; rel ledger l.544 | — | † |
| OCC-MIZORE-081 | V13/S03/P0545-0582 | Nat | Y3_POST_ACCEPTANCE | Ferris wheel: 「友達」; 「好き」; never disliked Nozomi, 「一度も」; 「希美を好きな自分は嫌いだった」; 「そうだったらよかったのに」 (P0567); 「…諦めきれたから」 (P0571-0573); 「理由もなく一緒にはいない」 (P0576); 「学校とか部活とか」 (P0578) | S-PSY O22; S-REL F8, BC-09; S-VOX F-10; char ledger @V13; rel ledger l.551; V13 reading §14 | — | Y |
| OCC-MIZORE-082 | V13/S03/P0605-0620 | Nat | Y3_POST_ACCEPTANCE | 「希美はどっちが好きかな」 (P0608); 「また来たい、みんなで」 (P0611); echoes 「友達」 (P0614); copies the W-pose (P0616-0617); 「やっぱり、観覧車が好き」 (P0619) | S-VOX F-07, F-12, O21; char ledger @V13 | — | Y |
| OCC-MIZORE-083 | V13/S04/P0127-0141 | Nat | Y3_POST_ACCEPTANCE | Touches Natsuki's nape; 「髪形が違っても、夏紀」; grips her fingers; 「うれしい」 | S-VOX F-16 | — | Y |
| OCC-MIZORE-084 | V13/S04/P0488-0492 | Nat | GRADUATION (retro frame) | Hands her handkerchief to a crying oboe junior without crying herself (Natsuki's account) | S-PSY state table | — | Y |
| OCC-MIZORE-085 | V13/S04/P0719-0730 | Nat | Y3_POST_ACCEPTANCE | Natsuki tells Yuuko she finds Mizore ちょっと苦手 and sometimes painful to be with | S-REL F6; S-REL-YUUKO-NATSUKI | — | † |
| OCC-MIZORE-086 | V13/S06/P0007-0030 | Noz | Y3_POST_ACCEPTANCE | Merry-go-round camel: 「乗る」, cannot say yet whether it is fun; repeats the ferris-wheel wish | S-VOX O21, O23 | — | † |
| OCC-MIZORE-087 | V14/S07/P0018 | Nat | UNI1_V14 | Reference to the same August concert as OCC-065/066 | S-PSY state table | **Re-presentation of OCC-065/066** | † |
| OCC-MIZORE-088 | V14/S07/P0024-0045 | Nat | UNI1_V14 | Group chat: 『行く』 (P0026); after a silence 『和歌山』 (P0034), which Yuuko endorses (P0035); 『パンダ』, a lone 『が』, 『見たい』 (P0037-0041); Natsuki confirms Wakayama (P0044) | S-PSY O24; S-REL F12; S-VOX F-11; V14 reading l.288; voice ledger l.557 | — | Y |
| OCC-MIZORE-089 | V14/S07/P0060-0074 | Nat | UNI1_V14 | 「免許、もう持ってる」 (P0063); 「この前」 (P0067); Yuuko's parental remark (P0068-0069); 「平気だった」 (P0071); 「できる」 (P0073) | S-PSY O24; S-REL F12; S-VOX O30 | — | Y |
| OCC-MIZORE-090 | V14/S07/P0088-0110 | Nat | UNI1_V14 | Laughs, shaking (P0088-0093); Nozomi tugs Mizore's sleeve (P0095); Yuuko gives her first pick (P0101-0110); 「……じゃばら」 (P0104) | S-REL F12, BC-12; S-VOX F-05, F-12, O17; S-REL-YUUKO-NATSUKI | — | † |
| OCC-MIZORE-091 | V13/S02/P0194-0209 | Nat | Y1 (retro) | Natsuki's したたか counter-model and slight aversion | S-REL F6; S-VOX §5.8 | — | † |
| OCC-MIZORE-092 | V09/S04/P0842-0851 | Kum | Y3_BREAKTHROUGH | Runs after Nozomi with a handkerchief | S-PSY O15 | — | † |
| OCC-MIZORE-093 | V08/S03/P0383-0400 | Kum | Y3_SPRING | Double-reed leader; a junior reads sparse replies as dislike and Kumiko reframes | S-REL A (institutional); rel ledger RIRIKA_MIZORE@V08 | — | † |
| OCC-MIZORE-094 | V02/S03/P0490-0505 | Kum | Y2_PRECRISIS | 「……すみません」 to Asuka | S-VOX F-04, F-08 | — | † |
| OCC-MIZORE-095 | V02/S03/P0745-0755 | Kum | Y2_PRECRISIS | Niiyama's apology for capping her; the narrator states that Kumiko did not notice Mizore's trembling voice | S-PSY O6; music ledger l.51-52 | — | † |
| OCC-MIZORE-096 | V07/S01/P0578-0612 | Kum | Y2_WINTER_CHAIR | Volunteers for the turtle and mirror-ball play | gesture ledger V07 | — | † |
| OCC-MIZORE-097 | V13/S02/P0038-0046 | Nat | Y3_POST_ACCEPTANCE | Deadpan: a light beam might be edible if caught; naming answer 「光」 | S-VOX F-05, F-12 | — | † |
| OCC-MIZORE-098 | V13/S02/P0412-0437 | Nat | Y1_APRIL (retro) | Natsuki first takes her curt replies as dislike; 「オーボエに先輩はいない」; her oboe explanation sounds mechanical to Natsuki | S-VOX F-05, F-09; S-PSY state table | — | † |
| OCC-MIZORE-099 | V02/S04/P0720-0726 | Kum | Y2_REPAIR | *Daphnis* becomes listenable; 「……私も」 | S-VOX preference table; V02 reading §4.35 | — | † |
| OCC-MIZORE-100 | V13/S03/P0628-0656 | Nat | Y3_POST_ACCEPTANCE | Declines churros; asks for salty popcorn | S-VOX O16 | — | † |
| OCC-MIZORE-101 | V04/S10/P0024 | Miz | Y1_QUIT_DAY | Her parents bought her oboe in middle school | S-VOX O7 | — | † |
| OCC-MIZORE-102 | V02/S03/P0541-0552 | Kum | Y2_PRECRISIS | Asuka blocks Nozomi's return because the sole oboist is destabilised; Mizore is unaware | S-PSY state table; S-REL §3.1; institutional ledger l.55 | — | † |
| OCC-MIZORE-103 | V13/S02/P0462 | Nat | Y1_APRIL (retro) | Takes Natsuki's ironic instruction literally: 「わかった」 | S-VOX F-05 | — | † |
| OCC-MIZORE-104 | V13/S04/P0806-0807 | Nat | Y3_POST_ACCEPTANCE | Initiates the W-pose as a shared code | S-VOX F-12 | — | † |

**Counting rule applied.**
- OCC-074 → OCC-016, OCC-059 (P0071-0073) → OCC-064, and OCC-087 → OCC-065/066 are re-presentations. They add only the re-presenting focalizer's perspective.
- OCC-073 is treated as Natsuki's iterative memory [C]. It may partly overlap V02/S04, so it is never counted as V02 corroboration.

## 3. Reconciliation register

Column key:
- **Insp.** shows whether the finder inspected the source occurrence, judged from its Receipt ranges:
  - Y: inspected.
  - Yc: S-VOX read the passage only in compact view.
  - P: inspected in part.
- **W2** is my own verification:
  - V: confirmed.
  - V*: confirmed with a correction.
  - †: not re-verified.
- **Rec/Int** marks a finding as recovery of unretained source evidence or integration of evidence the baseline already holds.
- **Homes:**
  - Mono § is a monograph section.
  - CSL, RSL, VRL, BGL, MPL and ISL are the character-state, relationship-state, voice-register, behavior-gesture, music-pedagogy-performance and institutional-state ledgers.
  - Err marks an erratum candidate (§5).

| R | Finding (specialist IDs) | OCC | Baseline claim / locator | Insp. | W2 result | Disposition (Rec/Int) | Transition | Homes |
|---|---|---|---|---|---|---|---|---|
| R-01 | Contest hatred withheld from Nozomi; withheld speech (S-PSY O1; S-VOX F-09) | 003, 001 | char ledger MIZORE@V02 P0048-0049; V02 reading l.145 | Y | V (003) | INDEPENDENT_CONFIRMATION (Int) | PRESERVE | Mono §5, §11, MECH-02 |
| R-02 | Failure is attributed to her own insufficient effort (S-PSY O2) | 002, 048 | none | Y | V (P0026; P0592) | NEW_EVIDENCE (Rec) | STRENGTHEN | Mono §7, §16; CSL @V02 row; LC-01 |
| R-03 | Freeze on abandonment cue (S-PSY O3) | 021 | char ledger @V04-S10 keeps only P0067-0068 | Y | V | NEW_EVIDENCE (Rec) | STRENGTHEN | MECH-01; CSL LC-05 |
| R-04 | 空っぽ; Yuuko planted the music-college idea in Y1 (S-PSY O4) | 022 | V08 reading §30.2 and music ledger l.195, "opportunity before desire" | Y | V | ADDED_CONTEXT (Rec) | REVISE (earlier seed) | Mono §16, §18; MPL LC-34 |
| R-05 | Kumiko's misreading that she loves the band (S-PSY O5) | 005, 013 | none | Y | V | NEW_EVIDENCE of focalizer error (Rec) | PRESERVE (as modeling caution) | Mono §21 |
| R-06 | Practice as relational insurance (S-PSY O7) | 013 | char ledger "Technique function" | Y | V (P0297-0299) | INDEPENDENT_CONFIRMATION (Int) | PRESERVE | MECH-05 |
| R-07 | The pity question in three iterations under rising safety (S-PSY O8) | 023, 015, 064 | rel ledger V04 (P0067-0068 only) | Y | V*: the V10 iteration was prompted by Yuuko's remark (P0030), not raised spontaneously | INCREASED_SPECIFICITY (Int) + ADDED_CONTEXT | STRENGTHEN (qualified) | MECH-02; RSL LC-16 |
| R-08 | Face-saving denial after the repair (S-PSY O9) | 016 | none | Y | V (P0377; Kumiko's reading P0380) | NEW_EVIDENCE (Rec) | STRENGTHEN | MECH-03; VRL |
| R-09 | Nationals motive mediated by Nozomi's praise (S-PSY O10) | 020 | no V03 reading entry; no CSL @V03 | Y | V*: the praise line is P1157; the S-PSY state table cites P1149-1150 | NEW_EVIDENCE (Rec) + locator correction | STRENGTHEN | CSL LC-04; MPL LC-35 |
| R-10 | Narratorial recap overclaims recovery (S-PSY O11) | 019, 054 | none | Y | V (V03/S02 P0345; contradicted by P1263) | ADDED_CONTEXT (Rec) | PRESERVE (caution) | Mono §21; CSL LC-04 |
| R-11 | Performer-welfare objection that overrides the majority (S-PSY O12, P3) | 029 | none | Y | V*: said privately to co-chair Kumiko; subject of 疲れて unexpressed; adds an aesthetic 「やっぱり変」; override of the majority not shown in my window | INCREASED_SPECIFICITY (Rec) | REVISE (addressee and scope) | MECH-09; ISL LC-39 |
| R-12 | Hug refusal: onlooker/exclusion history vs coercive ritual (S-PSY O13; S-VOX §5.2, M6) | 046, 053, 056 | V09 reading §6.2 l.218 "Generic social ritual can feel coercive"; claim ledger row 25; gesture ledger l.282 | Y | V | RIVAL_INTERPRETATION (Rec) | OPEN (both kept; lean to exclusion) | MECH-13; Mono §21; BGL LC-32; CSL LC-08 |
| R-13 | Self-insight about waiting to be invited (S-PSY O14) | 053 | not cited anywhere | Y | V | NEW_EVIDENCE (Rec) | STRENGTHEN | MECH-09; CSL LC-08 |
| R-14 | Post-run attention on Nozomi (S-PSY O15, M7) | 051, 092 | music ledger l.209 (balance only) | Y | V (P0737-0739, P0756); † (P0842-0851) | NEW_EVIDENCE (Rec) | STRENGTHEN as CANDIDATE_POLICY | MECH-07 |
| R-15 | Knew of Nozomi's divergent plans: non-confrontation, not ignorance (S-PSY O16) | 039, 048, 054 | rel ledger V09 "initially organizes future choice around Nozomi" | Y | V | INCREASED_SPECIFICITY (Int) | STRENGTHEN | MECH-04; CSL LC-08 |
| R-16 | V10 refusal as held-out validation; first refusal precedes it (S-PSY O17, P4; S-REL F15; S-VOX F-06) | 061, 062, 063 | V10 reading §25 l.630 (exam reason attributed to Mizore); CSL @V10; RSL l.414; VRL l.402 | Y | V*: Mizore gives no reason at P0724; the exam framing is Yuuko's (P0674) and Kumiko's (P0721); her own grounds appear only at P0233 (retired; no contest practice through March); she asks Kumiko to relay thanks, then says she will also say it herself | ADDED_CONTEXT (Rec) + MATERIAL_CORRECTION of speaker attribution (Int) | REVISE | Err E-1; CSL LC-09; RSL LC-15; VRL LC-25; ISL LC-40 |
| R-17 | Withholding the content of the Yuuko talk from Nozomi; plural attention (S-PSY O18) | 059 | reading cites P0079-0095 only | Y | V | NEW_EVIDENCE (Rec) | STRENGTHEN | Mono §9, §19; CSL LC-09 |
| R-18 | Gratitude delivered in person (S-PSY O19, P5; S-REL F14) | 064, 063, 066, 032 | CSL @V10; RSL l.415 | Y | V (064, 063, 066) | INDEPENDENT_CONFIRMATION (Int) | PRESERVE | MECH-14 |
| R-19 | V12 concert; *Daphnis* dislike reversed to playing its solo (S-PSY O20; S-VOX F-08, §5.3) | 009, 065, 066, 087, 099 | no V12 reading, ledger or checkpoint entry | Y | V*: the solo is known only from Nozomi's report [C] (P0708); the performance is elided | NEW_EVIDENCE (Rec) | STRENGTHEN (new state) | Mono §2, §16, §18; CSL LC-10; MPL LC-37 |
| R-20 | Taki on her effect (S-PSY O21) | 067 | none | Y | V ([B] Taki) | NEW_EVIDENCE (Rec) | STRENGTHEN | MPL LC-37 |
| R-21 | Relationship theory: wished it were romance so she could give up; institutions as containers (S-PSY O22; S-REL F8) | 081 | CSL @V13 "inadequate category"; RSL l.551 | Y | V | INDEPENDENT_CONFIRMATION + INCREASED_SPECIFICITY (Int) | REVISE (wording) | Mono §9, §21; CSL LC-11 |
| R-22 | Y2-summer confidences to Yuuko and Natsuki, excluding Nozomi (S-PSY O23; S-REL F4) | 073 | none | Y | V* (Natsuki's iterative memory [C]; possible overlap with V02/S04 [G]) | NEW_EVIDENCE (Rec); REVEALED_NOT_NEW for the Y2 state | STRENGTHEN (as [C]) | Mono §18; CSL LC-11 |
| R-23 | V14 trip agency, licence, written voice (S-PSY O24; S-REL F12; S-VOX F-11) | 088, 089, 090 | V14 reading l.288 "Mizore answers sparsely"; VRL l.557; RSL V14 | Y | V (088, 089) | ADDED_CONTEXT (Rec), not MATERIAL_CORRECTION (see D-2) | REVISE (additive) | Err E-5; CSL LC-12; RSL LC-19; VRL LC-26 |
| R-24 | Nozomi's motive for not inviting Mizore to quit is unresolved (S-REL F2, §5.1) | 008, 016, 069, 070, 052 | V02 reading l.552 "should currently be modeled from … respect"; l.875 (V1-V02-C010); CSL l.166, l.176; RSL l.53 | Y | V | MATERIAL_CORRECTION (Int) | OPEN (cause [G]); DOWNGRADE of "direct motive = respect" | Err E-2; CSL LC-02, LC-03; RSL LC-13 |
| R-25 | The V13 retelling is counted as V13 evidence (S-REL F3; S-VOX §5.6) | 074 → 016 | RSL l.549; CSL l.1072; V13 reading §15.1 | Y | V (P0294 repeats P0369) | MATERIAL_CORRECTION, counting (Int) | REVISE | Err E-3; RSL LC-14; CSL LC-11 |
| R-26 | Label asymmetry; "Mizore never uses 幼馴染み" (S-REL F1, BC-02; S-VOX §5.1) | 008, 022, 023, 068, 081 | baseline does not label the pair | Y | V*: in her Y1 focal thought she uses 幼馴染み as the reductive category she believes others assign (V04/S10 P0043, P0062); in speech she rejects it (V13/S02 P0447) | NEW_COUNTEREXAMPLE to the specialists' rule (Rec) | REVISE (rule narrowed) | Mono §12, §13, §20; VRL LC-27 |
| R-27 | Promise asymmetry; candidate origin in Nozomi's middle-school exhortation (S-REL F10) | 054, 002 | not cited | Y | V (P1247-1248; P0027-0028) | NEW_EVIDENCE (Rec) + HYPOTHESIS (origin) | STRENGTHEN (P1247); origin stays HYPOTHESIS | Mono §11, §21; RSL LC-17 |
| R-28 | Nozomi predicted the refusal; Yuuko predicted acceptance (S-REL F15, F7, BC-06) | 062, 063 | V10 reading l.624 | Y | V | ADDED_CONTEXT (Int) | STRENGTHEN | Mono §19; RSL LC-15 |
| R-29 | Yuuko's Y1 theory of Mizore (S-REL F16) | 070 | absent | Y | V (P0884-0892; narrower than S-REL's P0876-0896) | NEW_EVIDENCE [C] (Rec) | PRESERVE (as Yuuko's theory) | Mono §19, §21 |
| R-30 | Confrontation sequencing: Mizore's grievance precedes Nozomi's outburst; Nozomi sees Yuuko before her managed replies (S-REL F17) | 054, 055 | VRL cites 「ずっといま」 | Y | V | NEW_EVIDENCE (Rec) | STRENGTHEN | Mono §8; RSL LC-17 |
| R-31 | "Nozomi privately scores the exchange against Yuuko as 引き分け" (S-REL pair E) | 060 | none | Y | V*: the speaker is Mizore, who rules Yuuko and Natsuki a draw (P0106) | REJECTED_INFERENCE (speaker misattribution) | REJECT | Mono §14 (correct attribution) |
| R-32 | Over-compliance with Nozomi's stated norm; limit on Nozomi-vigilance (S-REL BC-11; S-PSY M7) | 042 | gesture ledger l.279 (Nozomi's rag) | Y | V (P0234-0241) | INDEPENDENT_CONFIRMATION (BC-11) + NEW_COUNTEREXAMPLE to vigilance (Int) | STRENGTHEN BC-11; vigilance kept at CANDIDATE_POLICY | MECH-04, MECH-07 |
| R-33 | Standard-Japanese baseline; its cause is a hedged self-report (S-VOX F-01) | 007 | VRL l.148; V02 reading l.825 "family/relational linguistic background affecting her speech" (no locator) | Y | V (P0974, P0977) | INDEPENDENT_CONFIRMATION + INCREASED_SPECIFICITY (Rec) | DOWNGRADE (cause to [B], hedged) | Err E-4; VRL LC-21 |
| R-34 | Turn shape; ね only to Nozomi; no よ (S-VOX F-03) | 033, 048 | "sparse" | Y | V (P0020, P0025-0028) | INCREASED_SPECIFICITY (Int) | PRESERVE (purposive-sample caveat) | Mono §12 |
| R-35 | Politeness by hierarchy; formula probes; address forms (S-VOX F-04, M3) | 021, 030, 036, 049, 050, 055, 094 | no Mizore politeness entry | Y | V (P0006/P0011, P0405/P0408, P0680/P0683, P0715, P1290) | NEW_EVIDENCE (Rec) | STRENGTHEN | MECH-11; Mono §13; VRL LC-22 |
| R-36 | Literal uptake; echo questions; naming answers (S-VOX F-05, M1) | 011, 028, 048, 063, 097 | VRL V13 "slower and more literal" | Y | V (P0464, P0468, P0283-0285, P0594, P0623, P0720) | INDEPENDENT_CONFIRMATION (Int) + NEW_EVIDENCE (Rec) | STRENGTHEN | MECH-10; VRL LC-23 |
| R-37 | Abort-and-retract across states (S-VOX F-06, M2) | 033, 061, 068 | none | Y | V (all three) | NEW_EVIDENCE (Rec) | STRENGTHEN | MECH-02; VRL LC-24 |
| R-38 | Requests move from hedged to bare desire, already in V07 (S-VOX F-07) | 016, 028, 042, 048, 050, 076, 082 | VRL V13 | Y | V (P0391, P0287 V07, P0198, P0635, P0715, P0611) | INCREASED_SPECIFICITY (Int) | STRENGTHEN | MECH-09; Mono §12 |
| R-39 | Thanks and apologies: sparse, direct, growing (S-VOX F-08) | 010, 023, 054, 064, 066 | none for V12 | Y | V | INDEPENDENT_CONFIRMATION + NEW_EVIDENCE (V12) | STRENGTHEN | MECH-14 |
| R-40 | Rule-play, contests, deadpan, seeking uptake (S-VOX F-12; S-PSY P6) | 043, 060, 064, 082, 097 | gesture ledger V07 (turtle play) | Yc | V (060, 064, 082) | NEW_EVIDENCE (Rec) | STRENGTHEN | Mono §14 |
| R-41 | Hem/sleeve grip as pre-verbal anchor (S-VOX F-13, M5) | 015, 016, 025, 030, 033, 049, 057, 024 | none | Y | V*: more occurrences than S-VOX's four: hem grip on Yuuko (V02/S04 P0338, P0360), arm grip (P0356), and self-grip while addressing others (V07/S01 P0001, P0404; V08/S01 P0016) | INCREASED_SPECIFICITY (Rec) | STRENGTHEN | MECH-12; BGL LC-29 |
| R-42 | Knees-up as a comfort posture (S-VOX F-14) | 047, 048 | gesture ledger V02 crisis curl only | Y | V (P0631) | ADDED_CONTEXT (Rec) | PRESERVE | Mono §15; BGL LC-30 |
| R-43 | Touch moves from receiving to initiating (S-VOX F-16) | 056, 064, 083, 090 | gesture ledger V09, V10 | Y | V (056, 064, 083) | INCREASED_SPECIFICITY / NEW_EVIDENCE | STRENGTHEN | MECH-12; BGL LC-31 |
| R-44 | No vocative for Kumiko located (S-VOX §6) | 048 | none | Y | V*: a bare 「ねえ、」 addresses Kumiko without a name (P0632) | INCREASED_SPECIFICITY (gap narrowed, not closed) | PRESERVE (gap) | Mono §13, §20 |
| R-45 | Post-reaction check-in questions (new synthesis) | 037, 055, 056, 064 | none | — | V (P0042, P1288, P1305, P0044) | NEW_EVIDENCE (Int: the loci sit inside ranges others cite but are never synthesised) | STRENGTHEN as CANDIDATE_POLICY | MECH-07; VRL LC-28 |
| R-46 | Quit-day inquiry routed to a senior (new) | 021 | none | — | V (P0006) | INDEPENDENT_CONFIRMATION of S-REL M1 (Int) | STRENGTHEN | MECH-01 |
| R-47 | Yuuko's "never said she wanted to be together" (S-VOX §5.7) | 075, 054 | none | Y | V: a knowledge boundary; Yuuko was inside the hall (P1280) when Mizore said it (P1266) | ADDED_CONTEXT | PRESERVE (as Yuuko's [C]) | Mono §19, §21 |
| R-48 | Decoupling of career and role from Nozomi (S-PSY M4; S-REL M2, BC-05) | 057, 061, 063 | rel ledger V09–V10 | Y | V | INDEPENDENT_CONFIRMATION (Int) | PRESERVE | MECH-04; Mono §18 |
| R-49 | Effect-based judgment and literal defence of others' worth (S-PSY M8; S-REL M8) | 030, 045, 064, 078, 080, 083 | CSL @V13 | Y | V (030, 064, 083) | INDEPENDENT_CONFIRMATION + ADDED_CONTEXT (V07 defence of Yuuko) | STRENGTHEN | MECH-08; CSL LC-06 |
| R-50 | S-PSY cites P0287 for 「悪いのは、全部私」 | 012, 014 | V02 reading uses P0273 (correct) | Y | V*: the line is at P0273; P0287 is 「希美は、特別なの」 | MATERIAL_CORRECTION (specialist locator) | REVISE (locator only) | Mono §22 |
| R-51 | Baseline omissions: no Mizore in the V03 reading, V12 reading or V11-V12 checkpoint; no CSL @V03, @V12 or @V14 | 020, 065-067, 088-089 | as stated | Y | V | PERSISTENT_LIMITATION of the baseline (Rec) | STRENGTHEN (new states proposed) | CSL LC-04, LC-10, LC-12 |
| R-52 | Nozomi's first-person pronoun shift (S-REL F11; S-VOX-NOZOMI ties it to volume blocks) | — | VRL has no Nozomi pronoun entry | Y | † (not Mizore-central) | RIVAL_INTERPRETATION between specialists (out of scope) | OPEN | none (route to the Nozomi integrator) |
| R-53 | Ordinary-life inventory (S-VOX WS5 O1–O31) | 040, 044, 047, 071, 076, 077, 086, 090, 100 | locator-index text only | Yc | V (071, 088); † others | NEW_EVIDENCE / INDEPENDENT_CONFIRMATION | PRESERVE | Mono §14 |
| R-54 | Natsuki's wary counter-model of Mizore (S-REL F6; S-REL-YUUKO-NATSUKI) | 091, 085, 073 | RSL V13 "low-pressure, literal" | Y | † (091, 085); V (073 P0286-0289) | NEW_COUNTEREXAMPLE / ADDED_CONTEXT [C] | PRESERVE (as [C]) | Mono §19; RSL LC-20 |
| R-55 | S-RC census: Mizore-focal sections are V02/S01, V04/S10, V08/S01 and V08/S05; V13 is Natsuki-focal in S01–S05 and Nozomi-focal in S06 (F-2); FULL_MODEL triage (census definitions) | 001-003, 021-023, 033, 036-037, 068, 086 | V13 reading l.58, l.112 (consistent) | N for decisive Mizore scenes (S-RC §6 says so) | V: all four focal sections were confirmed from my windows, and my V13 rows are already Natsuki- or Nozomi-focal. Correction: S-RC says the four sections span "her Y2 and Y3 states", but V02/S01 is JHS3 and V04/S10 is Y1 | INDEPENDENT_CONFIRMATION (focal map) + minor correction of state labels; the census tier is not used for §6 | PRESERVE | Mono §1, §2 |

## 4. Disagreements and their resolution

**D-1. Who says 引き分け at V10/S01 P0106.**
- S-REL (pair E): Nozomi privately scores the exchange against Yuuko as a draw.
- S-PSY P6 and S-VOX F-12: Mizore rules Yuuko and Natsuki a draw.
- Source (OCC-060): Mizore murmurs it with a knowing look.
- Resolution: S-REL is rejected (R-31). The occurrence belongs to Mizore's rule-play repertoire, not to Nozomi's jurisdiction friction.

**D-2. Severity of the V14 trip-agency finding.**
- S-PSY O24: MATERIAL_CORRECTION of the V14 reading's "answers sparsely".
- S-REL F12: NEW_EVIDENCE.
- Source (OCC-088): she answers sparsely, and those sparse messages set the destination. The reading's sentence is true but incomplete.
- Resolution: ADDED_CONTEXT, routed as an additive ledger entry with a low-severity erratum note (E-5), not a correction.

**D-3. The 幼馴染み rule.**
- S-VOX §5.1: do not have Mizore use 幼馴染み.
- S-REL BC-02: never let either speak the other's category.
- Source: in V04/S10 Mizore-focal thought she uses the word twice (P0043 「ただ、それだけ」; P0062, imagining Yuuko's pity). In Y1 speech she rejects it as a description (V13/S02 P0447).
- Resolution: in speech, she never applies 幼馴染み as her own valuation of the bond. In Y1 thought, the word marks the reductive "only that" category she believes others, and perhaps Nozomi, assign. Generating it in her represented thought is licensed only in that sense (R-26).

**D-4. The hug refusal.**
- Baseline V09 §6.2: generic group intimacy feels coercive.
- S-PSY O13 and S-VOX M6: exclusion and onlooker history.
- Source: her stated reason is never having done it with anyone, Nozomi included (P0298), and the later self-insight about waiting (P0861-0866). The setting is an imposed icebreaker (P0288), but she never cites the imposition.
- Resolution: both readings stay open. Lean toward exclusion/onlooker history, because it is the only reason she states and because it predicts the later initiation (R-12).

**D-5. Did Mizore follow Nozomi out of ignorance?**
- Baseline RSL V09: "initially organizes future choice around Nozomi".
- S-PSY O16: she held 「希美が決めたことが、私の決めたこと」 despite knowing Nozomi was looking elsewhere.
- Source: OCC-039 (P0086) and OCC-048 (P0618-0619) show she knew and voiced it. OCC-054 (P1251-1253) shows she knew about the mock exam by Kansai eve.
- Resolution: compatible readings. The modeled policy is maintained non-confrontation, not ignorance (R-15).

**D-6. Status of withholding after V09.**
- S-VOX M2: CANDIDATE_POLICY after V09.
- S-PSY M2: OBSERVED.
- Source: the abort at V10/S12 P0252-0254 (OCC-061) and the withheld 「大事な話」 (OCC-059) show withholding persists in Y3 winter.
- Resolution: OBSERVED through @GRADUATION. In the post-V10 states the withholding is boundary-keeping, not threat-driven. University-state status is UNKNOWN.

**D-7. The V10 pity question.**
- S-PSY O8: "asked as gratitude".
- Source (OCC-064): Yuuko's remark that Mizore makes people want to help prompts it (P0030).
- Resolution: specificity added. The third iteration is a response to an opening, not an unprompted disclosure (R-07).

**D-8. Addressee of the stamina objection.**
- S-PSY O12: "to committee; overrides majority".
- Source (OCC-029): said privately to co-chair Kumiko. Its subject is unexpressed, and it adds 「やっぱり変」.
- Resolution: REVISE (R-11). The criterion stands; the channel is dyadic and institutional.

**D-9. How harsh Natsuki is about Mizore.**
- S-REL F6: wary counter-model.
- Baseline RSL V13: "low-pressure, literal".
- Both are supported, and both are Natsuki's perceptions [C]. Keep both. Neither is narrator fact.

**D-10. Nozomi's pronoun shift (S-REL F11 vs S-VOX-NOZOMI).** Not central to Mizore. Recorded as R-52 and routed to the Nozomi integrator.

## 5. Baseline errors in frozen artifacts (erratum candidates)

Frozen readings and checkpoints are never edited. Each candidate is routed to a mutable home through the ledger change set (file C).

**E-1 — V10 reading §25, l.630: speaker attribution (MATERIAL_CORRECTION).**
- The reading has Mizore preparing for music-school exams and not wanting the added project, citing `HIBIKE-V10 / S12 / P0726-P0739`.
- In that scene Mizore gives no reason. 「私は出ない」 stands alone (P0724).
- The exam framing comes from Yuuko (P0673-0674, in Mizore's absence) and from Kumiko's offer (P0721).
- Mizore's own grounds appear only in an earlier, separate occurrence (P0233): she is retired, and cannot do contest practice through March.
- Also: "says she will thank Nozomi herself" should read "asks Kumiko to relay thanks, then adds that she will also say it herself" (P0730-0735).
- A minor point: the reading says Yuuko "immediately worries that Mizore will accept merely because Nozomi asks". In fact Yuuko first objects on exam grounds (P0673-0674) and predicts acceptance afterwards (P0677).
- Routes: CSL LC-09, RSL LC-15, VRL LC-25.

**E-2 — V02 reading l.552 and l.875 (V1-V02-C010); CSL MIZORE@V02 l.166 and NOZOMI@V02 l.176; RSL l.53: over-resolution of cause (MATERIAL_CORRECTION).**
- Nozomi gives two addressee-varying accounts:
  - To Kumiko: there was no need to ask, and 「あんま覚えてないや」 (V02/S03 P0168).
  - To Mizore: 「誘う必要なんてなかった」, then respect for her persistence (V02/S04 P0366-0369).
- There is also a situational account: Mizore was absent from the walk where quitting was proposed (V13/S02 P0630-0631).
- Nozomi later reports rivalry (V09/S04 P0808-0814, specialist-inspected).
- The baseline's "direct motive is respect" treats one managed self-report as settling the cause.
- Correction: the stated reasons are [B]; the cause is UNRESOLVED [G]. Only the negative claim is safe: there is no evidence of calculated exclusion.
- The claim ledger's DOWNGRADE of jealousy (C010) stays correct. Its replacement claim is what over-resolves.
- Routes: CSL LC-02, LC-03; RSL LC-13.

**E-3 — V13 reading §15.1; CSL NOZOMI@V13 l.1072; RSL l.549: counting (MATERIAL_CORRECTION).**
- V13/S03 P0290-0297 is Natsuki's memory of V02/S04 P0362-0369. P0294 repeats P0369.
- It must not count as V13-state evidence or as revision.
- Routes: RSL LC-14, CSL LC-11.

**E-4 — V02 reading l.825: an unlocated causal claim stated as settled.**
- The reading says "family/relational linguistic background affecting her speech" has no locator.
- The only source is Mizore's hedged self-report: a cousin in Saitama, 「たぶん、そのせい」 (V02/S02 P0977), after 「住んでない。なぜ？」 (P0974).
- Downgrade to hedged [B]. Route: VRL LC-21.

**E-5 — V14 reading l.288: understatement (low severity).**
- "Mizore answers sparsely" omits that her one-word messages chose the destination (V14/S07 P0034-0041).
- She also discloses an unannounced licence (P0063-0073).
- ADDED_CONTEXT, not an error of fact. Routes: CSL LC-12, RSL LC-19.

**E-6 — V09 reading §6.2 l.218: a rival interpretation, not an error.** Annotate as OPEN against the stated exclusion reason (V09/S04 P0298, P0861-0866). Routes: BGL LC-32, CSL LC-08.

**E-7 — Omissions (PERSISTENT_LIMITATION, not errors).**
- The V03 reading has no Mizore entry, though V03/S04 P1142-1166 is decisive for the Y2-autumn motive.
- The V12 reading and the V11-V12 checkpoint have no Mizore, though V12/S02 P0696-0744 is her only university-performance scene.
- The character-state ledger has no MIZORE@V03, @V12 or @V14.
- Routes: CSL LC-04, LC-10, LC-12; MPL LC-37.

No error of focalizer or chronology was found in the Mizore-bearing baseline lines I checked.

## 6. Qualification recommendation (initiation §5.5.1)

**Recommendation: `QUALIFIED_PENDING`.**

**Tier:** project-local **Tier A** for the band-arc states MIZORE@Y2_PRECRISIS through MIZORE@Y3_POST_KANSAI (HIBIKE-V02–V09). The post-retirement, graduation and university states (V10, V12–V14) carry Tier-B-level evidence: few occurrences, all focalised by others. The tier is a project-local evidence grade, not a global capability grade.

**Deciding evidence.**
1. **Four Mizore-focal sections give dated interior access.** They are V02/S01 (JHS3), V04/S10 (Y1 quit day), V08/S01 and V08/S05 (Y3 spring). They anchor her wants, fears, appraisal and the gap between thought and speech, all directly (OCC-001-003, 021-023, 033, 036-037).
2. **All five method-§11 contexts are evidenced:**
   - ordinary: OCC-044, 047, 071, 076-082, 088-090;
   - stressed: OCC-006, 010, 012-016, 021, 054;
   - intimate: OCC-048, 054-056, 064, 081, 083;
   - competitive: OCC-002, 010, 020, 049-051;
   - institutional: OCC-021, 026, 029-031, 050, 061-063, 093.
3. **Counterexamples rule out a generic "quiet oboist" sketch:**
   - initiative in bounded frames (OCC-028, 042, 050, 056, 088);
   - rule-play and deadpan (OCC-043, 060, 064, 097);
   - calm refusal (OCC-061, 063);
   - effect-based moral judgment (OCC-030, 080, 083);
   - long dyadic speech (OCC-013-015, 048, 081).
4. **The mechanisms carry adverse evidence and disconfirming observations.** Several were tested by later states, e.g. the refusal at OCC-063 against the policy at OCC-048 P0613.

**Largest gaps.**
- **No Mizore-focal passage after V08.** All post-V08 interior is inferred from Kumiko, Nozomi, Yuuko or Natsuki.
- Her reaction to the Y3 Kansai elimination is undepicted: no name hit in V09/S05 P0001-0160.
- The university-state evidence is one concert scene (the solo known by report) and one trip.
- Family is known only by report: her mother's clothes, her parents' oboe purchase, the cousin.
- No teaching method is depicted.
- Romance is a single self-report (OCC-072, not re-verified).
- No vocative for Kumiko by name was located.

**Why not `COMPLETE_AT_BOUNDARY`.** The gaps after V08 are evidence gaps the source could have filled, not boundaries. No validation has been run. Two baseline claims central to her Y2 model are under correction (E-1, E-2).

**Why not `DEFERRED_EVIDENCE`.** Every §5.5.1 responsibility can be addressed from verified occurrences or explicit, evidence-backed limitations.

**Next review trigger** (whichever comes first):
- an independent fidelity review of this draft;
- results of the coordinator's sealed probes;
- acceptance or rejection of erratum candidates E-1 or E-2;
- a decision by the Nozomi integrator that changes the omission or confrontation sequencing.

### 6.1 Named-subject check (handoff §15.6)

Sampled scope in the monograph:
- the introduction (§1–§3, including the portrait);
- a middle section (§7 MECH-01 to MECH-07, and §13);
- the conclusion (§21–§24).

| Sample | Finding | Classification |
|---|---|---|
| Portrait, §3 | All participants are named (Nozomi, Yuuko, Natsuki, Kumiko, Niiyama, Taki). "A senior" on the quit day is a role reference: the bassoon senior is unnamed in my window, and the name is not needed | JUSTIFIED_ROLE_REFERENCE |
| §7 MECH-01–07 | "Others" in "others' view of the bond" refers to Mizore's imagined Yuuko view (P0062) and to Nozomi's label (V02/S03 P0166). Both are named where cited | JUSTIFIED_ROLE_REFERENCE |
| §7 MECH-07 | "a familiar person" is used for the generalised trigger, and named instances follow (Nozomi, Yuuko) | JUSTIFIED_ROLE_REFERENCE |
| §13 voice table | "juniors" and "seniors" are role classes with named exemplars (Ririka 剣崎さん; Asuka, Kaori, Ogasawara) | JUSTIFIED_ROLE_REFERENCE |
| §19 / §21 | V07/S01 P0403-0408 was first noted in my working notes as "the former president". Re-checked: Ogasawara asks, and Kaori replies before Mizore's final line. The draft names both | Prevented INCORRECT_IDENTITY_OR_ATTRIBUTION (corrected before writing) |
| §21 | The S-REL 引き分け attribution was corrected to Mizore | Prevented INCORRECT_IDENTITY_OR_ATTRIBUTION |
| §23 scenarios | Generated examples use named participants and a stated state. No unnamed "friend" stands in for a named character | none found |

No UNNECESSARY_GENERICIZATION or AMBIGUOUS_REFERENT remains in the sampled scope.

## 7. Was Mizore treated principally as a component of another character's development?

**Verdict: qualified agreement with S-PSY.** The baseline did **not** treat Mizore principally as a component of Kumiko's (or anyone's) development. But it under-modeled her own continuity and framed some of her material instrumentally.

**For agreement:**
- The character-state ledger carries autonomous MIZORE@ states for V02, V04-S10, V07, V08, V09, V10 and V13.
- The readings give her dedicated sections: V02 §4.25–4.27; V09 §6; V10 §25; V13 §13–15.
- Her mechanisms (somatic threat response, competence as security, refusal) are modeled as hers.
- The baseline also kept the V04 pity misread unbackported.

**Qualifications:**
1. **No monograph exists**, although the method lists her as an initial Tier-A candidate.
2. **Her states lapse whenever the focal volume belongs to someone else.** There is no Mizore in the V03 reading, the V12 reading or the V11-V12 checkpoint, and no ledger state for V03, V12 or V14 (E-7). Her post-graduation continuity is therefore absent from the baseline. She is present where she drives a crisis and absent where she merely lives.
3. **Several entries frame her as a test of an arc rather than as a person with policies.**
   - The V10 refusal is titled "V09 differentiation passes a held-out test". The reading then misattributes the reason she gives (E-1).
   - V13 §13 is titled "literal recognition defeats motive-purity logic", casting her mainly as the instrument of Natsuki's correction.
4. **The source design routes many of her declarations through Kumiko as addressee** (V02/S04, V09/S04, V10/S12). The baseline inherits this framing without flagging it. It reads, for example, the V02 omission and the V09 school divergence partly through what Kumiko learns.
5. **Her Y2 model leans on Nozomi's development.** The cause of the omission was settled from Nozomi's managed self-report (E-2), which fixes Mizore's injury as a misreading of respect.

Net: she is a principal subject in the baseline's crisis volumes and a component elsewhere. The monograph corrects this by giving her own continuity across V03, V12 and V14, and by keeping her V13 material as her own policies rather than as Natsuki's lesson.

## Revision 0.2 (2026-12-06)

This section is appended for the revision round. Sections 1–7 above are the draft-0.1 record and are not rewritten. A byte-for-byte copy of that record is preserved as `INT-MIZORE_RECONCILIATION_v0.1_REVIEWED.md` (SHA-256 f54aff2fa6890bd97f694ed4558a75adf1cb348b9f6348f2ef00a9f9e6068996). Where a row, disagreement or recommendation below changes, the change applies from monograph draft 0.2 on.

### R2-1. Receipt for the revision round

**Inputs read.**
- `packets/REVISION_ROUND.md` (SHA-256 checked: 6a7ed202…cdf9c, matches the coordinator message).
- `packets/AMENDMENT_A3.md` (f9b76c8a…f642, matches) and `packets/AMENDMENT_A4.md` (f4c38a14…14fb8, matches).
- The three reviews of monograph draft 0.1 (01b04252…70a6), each hash checked against the coordinator message: `findings/REV-F-MIZORE.md` (7ead4005…), `findings/REV-X-MIZORE.md` (04b00ab6…), `findings/REV-S-MIZORE.md` (3593eaa8…). All three were read in full.
- My own draft-0.1 files (monograph, this record, the ledger change set).
- Targeted lines of two wave-1 findings already authorised in wave 2: `findings/S-VOX-MIZORE.md` (F-01 l.128, F-04 l.160, F-06 l.203, F-14 l.356) and `findings/S-REL-MIZORE-NOZOMI.md` (l.184; BC-08 l.321).
- Targeted lines of the baseline ledgers (read-only): music-pedagogy-performance ledger l.50-52 and l.207-210; behavior-gesture ledger l.57-60 and l.199-203; voice-register ledger l.323 and l.504-508.

**Not opened.** `coordinator/`, `probes_custody/`, the web, git, other participants' drafts folders, other participants' scratch folders, and the shared session scratchpad.

**Scratch-space disclosure (A3), revision round.**
- (a) I did not list the shared session scratchpad or any of its subfolders during the revision round. (The runtime's environment description names a session scratchpad directory; I did not use it.)
- (b) I did not open, read or run any file there. I did not open `draw.py` or any folder named `pd3`.
- All helper files for this round are in my private folder `_scratch/INT-MIZORE/`, and I created each of them: `w.py` (bounded window printer that refuses windows wider than 11 paragraphs and logs every printed locator), `hits2.py` (co-occurrence locator search, truncated lines), `readlog_r2.txt` (the log), `ranges.py` (compresses the log into the table below) and `check_v02.py` (draft checks: front matter, cue length, OCC coverage, internal-ID pointers).
- The wave-2 disclosure in §1 stands unchanged for the earlier work.

**Source ranges read under A4.** Every window was centred on a cited, contested or load-bearing locator, or on a paragraph located by a name or term search. Lines were printed truncated (typically 240–400 characters).

| Volume | Ranges (section, paragraphs) | ¶ |
|---|---|---|
| V02 | S01 P0001-0002 (file head), P0024-0030, P0034-0037; S02 P0004, P0010, P0015, P0044, P0065, P0457 (hit lines); S03 P0158-0168, P0253, P0255, P0257 (hit lines), P0359-0366, P0396-0400, P0462-0468, P0492-0502, P0544-0550, P0749-0754; S04 P0270-0273, P0283-0286, P0311-0317, P0326-0340, P0356-0365; S05 P0010 (hit line) | 116 (+2) |
| V03 | S02 P0012, P0095 (hit), P0345-0348; S03 P0759-0766; S04 P1153-1157, P1160-1164, P1369-1371 | 27 |
| V04 | S10 P0002-0006, P0020-0024, P0030-0033, P0039-0043 | 19 |
| V07 | S01 P0251-0257, P0280-0286, P0339-0342, P0401-0408; S02 P0178-0180, P0188-0189 | 31 |
| V08 | S02 P0303-0306, P0316-0318; S04 P0543-0545; S05 P0013-0021, P0045-0050 | 25 |
| V09 | S01 P0011-0013, P0020-0022; S02 P0007, P0092, P0178 (hits), P0221-0226; S04 P0200-0203, P0260-0262, P0265-0297, P0673-0685, P0688-0705, P0749-0756, P0803-0808, P0880, P1212 (hits), P1244-1245, P1257-1266, P1271-1282, P1482, P1497 (hits); S05 P0170-0179 | 138 |
| V10 | S01 P0066-0073, P0080-0083; S12 P0230-0236, P0242-0254, P0673-0677, P0719-0724, P0735-0740 | 49 |
| V11 | S03 P0154-0156, P0986-0988; S04 P0122-0124 | 9 |
| V12 | S02 P0731-0734; S03 P0027-0030 | 8 |
| V13 | S02 P0037-0044, P0053-0056, P0189-0199, P0456-0463, P0626-0634; S03 P0007-0010, P0285-0289, P0299-0303, P0488-0492, P0545-0550, P0576-0578, P0610-0615; S05 P0004-0012 | 83 |
| V14 | S07 P0100-0106 | 7 |

- Total: 512 distinct paragraphs, plus the two file-head paragraphs. Term searches that printed only locators are not counted.
- **Adjacent windows (disclosed as a possible stretch of the bound).** Three ranges are unions of adjacent windows, each window ≤11 paragraphs and each checking a different cited locator: V09/S04 P0265-0297 (the defence of Yuuko at P0266-0268; Reina's challenge and the trust disclosure at P0277-0281; the hug game at P0287-0297); V09/S04 P0673-0705 (the consultation lines cited by draft 0.1, P0673-0705, with P0686-0687 not read); V02/S04 P0326-0340 (the pity accusation at P0328-0333 and the hem grip and admission at P0338-0339). No window was widened beyond about five paragraphs either side of its target.

**Limits: needed, but not checked under A4.**
- V09/S05 P0161 (first name hit in that section): not read.
- V11/S03 P0415 and V11/S04 P0144: read by a reviewer and reported consistent; not re-read.
- The exact interval in days between the Kansai-eve confrontation (V09/S04 P1244) and the Kansai competition.
- OCC-091 P0200-0209 (the faction framing): still specialist-inspected only.
- OCC-031 (encore choice and the quarrel it pre-empts): specialist-inspected only.
- OCC-085 tense (past 苦手 at P0719, present difficulty at P0722): reviewer-read, not re-read.
- The Y1 Kitauji competition result: not located; no claim uses it.
- V02/S04 P0262 (crouching): specialist-inspected only.
- The quit-day senior's instrument: specialist-reported only; the monograph does not state it.
- Several orientation facts about other characters' speech (dialect of Asuka, Kaori, Ririka, Kumiko) were left blank in the cast table rather than read for.

**Auto-loaded context observed (not used as evidence).** The workspace `AGENTS.md`, a user auto-memory index, a git-status snapshot of an unrelated branch, a runtime reminder about commit attribution (no commit was made) and a runtime environment description that names a session scratchpad (not used).

**Model and effort.** The runtime model identifier and effort setting are recorded in the §1 Receipt above and did not change. Following the rule against naming a model in drafts, they are not repeated here or in the monograph.

**Latent knowledge.** As in §1: no recalled or adaptation detail is used as evidence. In the draft-0.2 cast table I removed details I could not locate in the windows read (for example a senior's instrument and some speakers' dialect), rather than fill them from general familiarity.

### R2-2. Changed dispositions in the reconciliation register

| Row | Review item(s) | Draft-0.1 disposition | Draft-0.2 disposition | Basis |
|---|---|---|---|---|
| R-02 | RF-05 | NEW_EVIDENCE; "failure attributed to her own insufficient effort" | REVISE. In her JHS2 recollection the attribution is collective: the group was complacent after a JHS1 Kansai gold, and 「自分たちの努力が足りなかった」 (V02/S01 P0026). In Y3 it is individual (V09/S04 P0592). "Self-blame for collective results" is withdrawn | V02/S01 P0024-0028; V09/S04 P0592 |
| R-04 | RX-06 | ADDED_CONTEXT; REVISE (earlier seed) | ADDED_CONTEXT, narrowed: Yuuko's Y1 mention (V04/S10 P0049-0054) is an earlier mention not shown to take root. In Y3 spring she thinks she has no talent and that music college means nothing without Nozomi (V08/S05 P0021); the focal narration says Nozomi was her only reason (P0050) [C, narratorial] | V08/S05 P0013-0021, P0045-0050 |
| R-07 | OI-09 | STRENGTHEN (qualified) | The continuity across the three iterations is [E]. The Y3 iteration may equally be a literal uptake of Yuuko's remark (rival kept) | V10/S13 P0030-0031 |
| R-08 | RF-13 | V (Kumiko's reading P0380) | P0380 recorded as Kumiko's perceived concealment [C], not as Mizore's concealment | V02/S04 P0377-0380 |
| R-09 | RF-12 | STRENGTHEN | STRENGTHEN, with adverse evidence for an insurance-only motive: she shares the anticipation of the nationals stage (「それは、私も」, V03/S04 P1155) and admits she had been glad at the Y2 prefectural result (V02/S04 P0339) | V03/S04 P1153-1157; V02/S04 P0337-0340 |
| R-10 | RF-08, RX-13 | PRESERVE (caution): "contradicted by P1263" | Partly contradicted, not falsified. Her performance functions from then on and the somatic avoidance does not recur in sampled scenes after V02/S04, but the hurt persists (V09/S04 P0279-0280, P1263). Not used as interior evidence | V03/S02 P0345; V09/S04 P0279-0280, P1263 |
| R-12 / D-4 | OI-04, RX-09 | OPEN (lean to exclusion) | OPEN, with a third context: Kumiko proposes the game directly after Reina's challenge and Mizore's tearful disclosure (V09/S04 P0269-0291). A discriminating observation is defined (a private, unimposed invitation from Nozomi refused, or a group-imposed ritual with Nozomi accepted); neither occurs: NO_DIAGNOSTIC_OPPORTUNITY | V09/S04 P0269-0297 |
| R-14 | RF-11 | STRENGTHEN as CANDIDATE_POLICY ("duty overrides pull") | The delay is momentary social inhibition during a break: members crowd her with praise and she cannot shake them off at once | V09/S04 P0749-0756 |
| R-16 / R-28 / R-48 | OI-10, RX-09 | Held-out validation of decoupling | Decoupling kept as the preferred reading, with three confounds: Nozomi's licence 「ちゃんと自分で断るでしょ」 (V10/S12 P0676); Kumiko's pre-supplied exit 「断ってくれてもいい」 (P0721); Kumiko's conclusion that Nozomi 「とうに知っていた」 (P0739) [C]. The post-V10 disconfirmer is NO_DIAGNOSTIC_OPPORTUNITY. The prediction of acceptance at P0677 is Yuuko's by turn order, and was tested with its condition only partly met (the invitation came through Kumiko) | V10/S12 P0673-0677, P0719-0724, P0735-0740 |
| R-20 | RF-14f, RX-12 | V ([B] Taki) | Label corrected to [C] (another character's statement). Taki says he looks forward to her future, declines to predict whether she will be a good player (「それはわかりませんが」) and reports that Niiyama expects a great deal | V12/S03 P0027-0030 |
| R-26 / D-3 | RF-10, RX-03 | V*: thought-use = the category "others" assign | REVISE. P0043 is Mizore's belief about what she is **to Nozomi** (「希美にとってみぞれは」…「ただ、それだけ」), with 「嫌がらせでもなんでもない」; P0062 is her imagined picture of Yuuko's pity. Her Y1 spoken 「違う」 keeps a literal-factual rival: by her own account they became friends in middle school (V02/S04 P0285) [G]. The speech rule stands with that rival recorded | V04/S10 P0039-0043; V02/S04 P0283-0286; V13/S02 P0447 |
| R-33 | RS-08 | DOWNGRADE (cause to hedged [B]) | Unchanged, plus one exception to "no Kansai-dialect forms": a literal, expressionless echo of Natsuki's 「なー」, which Yuuko reads as non-uptake | V13/S05 P0012 |
| R-34 | RF-02, RX-01, RS-05 | PRESERVE: "ね only to Nozomi; no よ" | MATERIAL_CORRECTION of my own draft-0.1 rule. ね is attested to Yuuko (「香織先輩は、いい人だね」, V04/S10 P0041, spoken) and to Kumiko (「窓、開けるの上手いね」, V10/S12 P0242); よ is attested (「自分でも言うよ？」, V10/S12 P0735). The negative rules are REJECTED; frequency unmeasured; no addressee tendency evidenced | V04/S10 P0039-0043; V10/S12 P0242-0254, P0735-0740 |
| R-35 | RX-15, OI-08 | STRENGTHEN | STRENGTHEN with the Y3-spring leaks: 「……なぜ？」, 「なぜ、私？」, 「してない……です」 with です added after a pause, and the echo 「……可能性」 to Niiyama. Leak condition restated as puzzlement or curiosity questions. The formal self-introduction to new members is ceremonial (V08/S02 P0303-0305) | V08/S05 P0013-0021; V08/S02 P0303-0306 |
| R-36 | RF-07 | STRENGTHEN | OCC-103 corrected: Yuuko tells Mizore she may ignore Natsuki, Mizore says 「わかった」, Natsuki protests 「わかるなわかるな」. Whether Yuuko meant it seriously is open. The V10/S12 window abort (OCC-061) is added here as a processing abort | V13/S02 P0456-0463; V10/S12 P0242-0254 |
| R-37 / D-6 | RX-04 | STRENGTHEN; D-6: OBSERVED through @GRADUATION | REVISE. OCC-061 is a processing abort about a stiff window (Kumiko waits for her 「思考がまとまる」, P0253), not protective withholding; it moves to MECH-10. OCC-059 「大事な話」 is [G]: protective withholding, or a literal categorising answer followed by partial telling (she adds 「でも、優子に負けた」, P0071); Nozomi's sense of being dodged is [C] (P0070). D-6 resolution changes to: OBSERVED through Y3_BREAKTHROUGH; [G] from Y3_RETIRED_EXAM to GRADUATION; UNKNOWN at university | V10/S12 P0242-0254; V10/S01 P0066-0073, P0080-0083 |
| R-41 / R-43 | RX-08, RS-06 | STRENGTHEN | Two categories defined. Anchoring grips (hem, sleeve, arm, own clothing, with a request to stay or a hard utterance) are Mizore-initiated from Y2. Affiliative touch is received in Y2 (Yuuko grips her shoulders and rubs her hands, V02/S04 P0312, P0317) and initiated from Y3 | V02/S04 P0311-0317, P0337-0340, P0356-0365 |
| R-44 | RX-10 | PRESERVE (gap) | Gap narrowed further: a second bare 「ねえ、」 to Kumiko in Y2 autumn | V03/S03 P0759 |
| R-45 | RS-15, RX optional 1 | Four questions, three volumes | Restated: four check-in questions (V08/S05 P0042; V09/S04 P1288, P1305; V10/S13 P0044) and one prompt to finish a broken-off sentence (V10/S01 P0082), in three volumes, plus the post-run watching and following. Rival appraisal added: generic repair under literal processing | V10/S01 P0080-0083 |
| R-47 | RX-12 | PRESERVE: "Yuuko was inside the hall when Mizore said it" | Two readings kept: Yuuko did not hear P1266 [D] (she is first described inside the glass-walled hall, watching, at P1280); or Yuuko's words are literally true of a present-tense request, since P1266 is a past-tense explanation (「…いたかったから！」) [G] | V09/S04 P1257-1266, P1278-1282; V13/S03 P0299-0303 |
| R-49 | RF-04, RF-09 | STRENGTHEN | OCC-045 split: P0266-0268 is the defence of Yuuko (「無理やりは長持ちしない」; Kumiko notes she becomes 饒舌); the trust and Liz disclosure moves to new OCC-109. The V07 defence is addressed to the **retired** president Ogasawara, with Kaori present; both graduate the following day | V09/S04 P0265-0285; V07/S01 P0339-0342, P0401-0408; V07/S02 P0178-0180, P0188-0189 |

**Unchanged rows.** All other rows (R-01, R-03, R-05, R-06, R-11, R-13, R-15, R-17–R-19, R-21–R-25, R-27, R-29–R-32, R-38–R-40, R-42, R-46, R-50–R-55) keep their draft-0.1 dispositions. Where they cite labels such as "[B Taki]" or "[A within memory]", read them under the draft-0.2 label scheme: another character's statement is [C]; a V13 flashback scene is [A] with the focalizer noted.

### R2-3. New rows

| R | Finding | OCC | Basis | W2 | Disposition | Transition | Homes |
|---|---|---|---|---|---|---|---|
| R-56 | Y2_PRECRISIS knowledge: Mizore knows Asuka is shielding her and taking blame (two apologies; 「このままじゃ、あすか先輩が悪者に」; 「あの子は何も悪くないのに」, overheard by Kumiko). That あの子 is Nozomi is [D] from Asuka's account; Nozomi is the one unaware of being avoided (P0550 [C]) | 094, 102 | V02/S03 P0492-0502, P0544-0550 | Y | MATERIAL_CORRECTION of my draft-0.1 state table (RF-01) | REVISE | Mono §2, §9.2, §19 |
| R-57 | Y1 wider social fearfulness: trembles at a senior's narrowed eyes; A-team practice painful with no one close; assertive people like Yuuko 「ちょっと怖かった」; Y2 self-report of disliking talk and having no friends in middle school | 021, 107, 013 | V04/S10 P0002-0006, P0020-0024; V02/S04 P0283-0286 | Y | NEW_EVIDENCE (RF-06, RX-05) | STRENGTHEN (bounded to Y1; Y2 [B]) | MECH-01, §4, §5 |
| R-58 | Choice belongs to the chooser, as a competing appraisal for not asking Nozomi: Nozomi's silence is 「嫌がらせでもなんでもない」 (Y1 thought); 「怒れない」 because it is 「希美の選択」 (Y3) | 022, 055 | V04/S10 P0043; V09/S04 P1281-1290 (draft-0.1 window) | Y | RIVAL_INTERPRETATION (RX-05) | OPEN [G] | MECH-01, §10, §21 |
| R-59 | Intrinsic attachment and habit as a rival to the insurance motive: Kumiko perceives deep love for her instrument; Nozomi says she practises 「息するみたいに」; a recap says opening the music room each weekday morning was her job | 105, 052, 111 | V03/S03 P0765; V09/S04 P0806-0808; V11/S03 P0155 | Y | RIVAL_INTERPRETATION (RX-06) | OPEN [G] | MECH-05, §21 |
| R-60 | Rival explanations for the contained Y2/Y3 solo: Nozomi's "she matched my level" (Kumiko demurs) and Reina's "she does not trust Nozomi" (Mizore denies distrust) | 052, 109 | V09/S04 P0803-0808, P0269-0281 | Y | RIVAL_INTERPRETATION (RX-06) | OPEN [G] | MECH-06, §21 |
| R-61 | Musical self-assessment: 「自分には才能なんてない」 (Y3 spring, focal) against Kumiko's endorsement of Reina's 「意外に自信家」 (Y3 winter) | 036, 061 | V08/S05 P0021; V10/S12 P0232-0234 | Y | NEW_EVIDENCE + RIVAL (RX-07) | OPEN [G] | §5, §16, §21 |
| R-62 | State reassignment: OCC-091, 097, 116 are V13 present-frame scenes before her result (Y3_RETIRED_EXAM); OCC-085, 104, 114 follow the graduation scene (GRADUATION). OCC-091 is narrowed to P0189-0209; P0195 is Natsuki's したたか, said to Yuuko, who objects that Natsuki speaks harshly when Mizore is absent | 091, 097, 116, 085, 104, 114 | V13/S02 P0053-0056, P0189-0199; V13/S05 P0004-0012 | Y (P0200-0209 †) | MATERIAL_CORRECTION of my draft-0.1 state assignment (RF-14b) | REVISE | Mono §2, §17 |
| R-63 | 「受かった」 scene: "chose readily on Niiyama's recommendation" is Natsuki's [C] account and omits the Nozomi-conditioned Y3-spring choice | 071, 037 | V13/S03 P0007-0010; V08/S05 P0049-0050 | Y | ADDED_CONTEXT (RF-14d) | REVISE (label) | §5, §16 |
| R-64 | V11 recaps for UNI1 circumstances [C]: morning keys and living near the school; Ririka "entrusted" with the part; the music college is Taki's alma mater, and the other three attend one university | 111, 112, 113 | V11/S03 P0154-0156, P0986-0988; V11/S04 P0122-0124 | Y | NEW_EVIDENCE (OI-01, RX-10) | STRENGTHEN (circumstances only) | Mono §1, §2, §14, §16, §17 |
| R-65 | Regard for Asuka: apology and fear she will be cast as the villain (Y2 summer); 「待ってますって、伝えてほしい」, relayed through Kumiko (Y2 autumn) | 094, 105 | V02/S03 P0492-0502; V03/S03 P0759-0766 | Y | NEW_EVIDENCE (OI-02) | STRENGTHEN | §9.2, §19, MECH-14 |
| R-66 | Further uncited occurrences now cited: typhoon day 「学校休みだったの、うれしい」; Y1 「……優子は？」 and the question-with-question norm; Ririka's pre-contest advice; post-result Niiyama session and target school; crab sticks and 「なー」; second bench-pat 「どうぞ」; fringe-touching with Nozomi; 「……ならよかった」 about Ririka; short hair at the university concert | 106, 107, 108, 110, 114, 115, 116; 061, 066 | V03/S02 P0345-0348; V04/S10 P0030-0033; V09/S02 P0221-0226; V09/S05 P0170-0179; V13/S05 P0004-0012; V09/S04 P0200-0203; V13/S02 P0053-0056; V10/S12 P0235-0236; V12/S02 P0731-0734 | Y | NEW_EVIDENCE (RX-10, OI-06) | STRENGTHEN | Mono §4, §12, §14, §15, §16 |
| R-67 | Correction to a wave-1 claim: the voice finding (F-04) calls the V07 visitor the "graduated president". At V07/S01 P0402-0403 Ogasawara is retired, not graduated; graduation is the day after a V07/S02 scene | 030 | V07/S01 P0339-0342, P0401-0408; V07/S02 P0178-0180, P0188-0189 | Y | MATERIAL_CORRECTION (specialist wording; also my draft-0.1 "graduated seniors") (RF-09) | REVISE | §3, §18.2, §19 |
| R-68 | V09/S05: the first Mizore name hit is P0161 (not read). Post-result conduct is depicted at P0171-0179 (A members coach B members before retirement; individual session with Niiyama; her target school; she has told Niiyama of Kumiko's and Reina's interest). Her reaction to the result itself stays undepicted | 110 | V09/S05 P0170-0179 | Y (P0161 not read) | ADDED_CONTEXT (RX-10) | REVISE (gap narrowed) | §2, §18.2, §20 |
| R-69 | MECH-06 content and operational criteria: the piece, the roles, Niiyama's judgment that she cannot play with feeling she does not feel (P0688 [C]), and Mizore's own reasoning from the bird's side (P0700-0702) | 049, 109 | V09/S01 P0011-0013, P0020-0022; V09/S04 P0673-0705, P0269-0285 | Y | INCREASED_SPECIFICITY (RS-03) | STRENGTHEN | MECH-06 |
| R-70 | OCC-015 and OCC-016 participants: Kumiko alone first (P0270-0310), Yuuko bursts in (P0311); at 016 Yuuko holds her and Kumiko and Natsuki are present (P0356-0365). "Single safe listener" replaced by "trusted addressee, often with an ally or chosen witness present, or under direct challenge"; also 049 (she chooses to speak with Kumiko present, V09/S04 P0673-0675) | 012–016, 049, 109 | V02/S04 P0270-0273, P0311-0317, P0356-0365; V09/S04 P0673-0681 | Y | MATERIAL_CORRECTION of my draft-0.1 condition (RF-03) | REVISE | MECH-01, MECH-02, §12, §13 |

### R2-4. Disagreements: updated resolutions

- **D-3 (the 幼馴染み rule).** Resolution revised as in R-26: in speech she does not apply 幼馴染み as her own valuation; her 「違う」 may also correct a fact [G]. In Y1 thought the word marks her belief about what she is to Nozomi (P0043) and her imagined picture of Yuuko's pity (P0062). The draft-0.1 phrase "the category she believes others, and perhaps Nozomi, assign" is withdrawn.
- **D-4 (the hug refusal).** Unchanged in outcome; a third context and a discriminating observation added (R-12).
- **D-6 (withholding after V09).** Resolution revised as in R-37: OBSERVED to Y3_BREAKTHROUGH; [G] from Y3_RETIRED_EXAM to GRADUATION. The V10/S12 abort is a processing abort.
- **D-7 (the V10 pity question).** Continuity labelled [E]; literal-uptake rival added (R-07).
- **Reviewer disagreements.** Where the reviews differed in emphasis, I did not decide by majority. The source decided, and supported rival readings stay open in the monograph (§21 there).

### R2-5. Errata candidates

- E-1 to E-7 against frozen baseline artifacts are unchanged.
- Corrections in this round are to my own draft-0.1 files and to one specialist wording (R-67). None is a new erratum against a frozen artifact.

### R2-6. Qualification (update to §6)

- Recommendation remains `QUALIFIED_PENDING`. The first next-review trigger in §6 fired: three independent reviews of draft 0.1 each returned PASS_WITH_REQUIRED_REVISIONS. Draft 0.2 addresses all 61 items (RF-14 counted once with six sub-parts); none was declined outright; RS-14 was addressed in part (a full Nozomi temperament profile is out of subject scope).
- No validation has been run. The reviews did not re-check draft 0.2.
- §6 "Deciding evidence" item 3, "long dyadic speech", should read "long speech with a trusted addressee, often with an ally or chosen witness present, or under direct challenge" (R-70).
- §6 "Largest gaps": "no name hit in V09/S05 P0001-0160" stays true; the post-result conduct at P0171-0179 is now cited (R-68).

### R2-7. Named-subject check (update to §6.1)

- The reviewers' wider checks found errors my sampled check missed: 「香織先輩は、いい人だね」 is speech to Yuuko, not thought; the evaluator in the P0043 幼馴染み thought is Mizore's belief about Nozomi's view; Taki's V12 statements were labelled as self-report; the speaker of V10/S12 P0677 is Yuuko by turn order; the V07 visitors are retired, not graduated; the OCC-103 instruction is Yuuko's. All are corrected in monograph draft 0.2.
- Draft 0.2 adds a cast table (§0.3) so that every named person in the monograph is introduced once, with role and relation.
