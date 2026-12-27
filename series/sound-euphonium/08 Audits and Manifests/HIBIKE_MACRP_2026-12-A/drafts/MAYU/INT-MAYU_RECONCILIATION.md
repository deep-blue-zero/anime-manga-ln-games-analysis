---
title: "INT-MAYU reconciliation record — Kuroe Mayu (黒江真由), run HIBIKE-MACRP-2026-12-A"
artifact_id: INT-MAYU-RECONCILIATION
artifact_type: macrp_reconciliation_record
run_id: HIBIKE-MACRP-2026-12-A
participant_id: INT-MAYU
participant_role: "integration author (reviser), wave 2"
subject: "Kuroe Mayu (黒江真由)"
companion_drafts:
  - drafts/MAYU/HIBIKE_MAYU_CHARACTER_MONOGRAPH.md
  - drafts/MAYU/INT-MAYU_LEDGER_CHANGES.md
created: 2026-12-06
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
---

# INT-MAYU reconciliation record — Kuroe Mayu (黒江真由)

## 1. Receipt

**Role.** Participant INT-MAYU, run HIBIKE-MACRP-2026-12-A, wave 2. Integration author (reviser) for Kuroe Mayu. I reconcile three frozen wave-1 finding records with the baseline and the source, and I draft a monograph and a ledger change set. I am not a reviewer of my own drafts.

**Context separation.**
- I worked in my own context. My only instruction was the launch message naming the two packet files.
- I received no principal diagnosis and no other wave-2 output.
- My context was compacted twice mid-task. Each compacted summary contained only my own working notes and verification results, not external conclusions.
- I deliberately did not open the run record under `08 Audits and Manifests/HIBIKE_MACRP_2026-12-A/`, so as not to be exposed to the principal's diagnosis of the baseline.

**Packet and governance files read.**
- `packets/COMMON_PACKET_W2.md` (full).
- `packets/INT-MAYU.md` (full).
- `packets/COMMON_PACKET.md`: read; §2 and §3 applied.
- `packets/AMENDMENT_A1.md` (full).
- `governance/source-policies/MANGA_ANIME_PROJECT_INITIATION_AND_ARCHITECTURE_POLICY.md`: §5.5 and §5.5.1 (full text).
- `governance/source-policies/MANGA_ANIME_ANALYTICAL_HANDOFF_AND_INTEGRATION_CONTRACT.md`: §15 to §15.6.
- `governance/source-policies/MANGA_ANIME_MULTI_AGENT_CHARACTER_RECONSTRUCTION_PASS_PROTOCOL.md`: §7–§10 as authorized. While reading on, I also saw §11. I made no use of it.

**Baseline artifacts inspected** (read-only, under `series/sound-euphonium/`).
- `00 …/HIBIKE_CHARACTER_MODELING_METHOD.md` (full, including §10 format and §11 tiers).
- `02 …/HIBIKE_V11_DEEP_READING.md`: the "Mayu @ V11" section, §10–§12, and claim rows V11-050 to V11-156 where Mayu is named.
- `02 …/HIBIKE_V12_DEEP_READING.md`: §5, §15–§17, claim rows V12-020 to V12-049, V12-144, V12-179, V12-182, and the line-390 state table.
- `02 …/HIBIKE_V14_DEEP_READING.md`: §1 map, §7, §9, §12, §13, §19, §23, §24, §26–§29, and Mayu-hit lines.
- `03 Longitudinal Ledgers/`: all Mayu entries in the six mutable ledgers. These include `MAYU@V11`, `MAYU@V12` and `MAYU@V14_RETROSPECTIVE / POST_COMPETITION`, together with neighbouring `KANADE@V14`, `KUMIKO@V14_POSTGRAD` and `REINA@V14_POSTGRAD`. I also read `HIBIKE_V11-V12_CHECKPOINT.md` §5, its frozen rule, its §7 movement and its §13 negative constraints.
- `04 …/HIBIKE_KUMIKO_CHARACTER_MONOGRAPH.md`: Mayu-hit lines only, read as context.
- `CURRENT_STATE_AND_CORPUS_MAP.md`: lines 198–206 and 900–912.
- `07 …/HIBIKE_V11_LOCATOR_INDEX.md`: the header and one cue-row check (V11 S02 P0821 appears as a verbatim cue row).

**Findings seen.**
- Read in full: `findings/S-PSY-MAYU.md`, `findings/S-VOX-MAYU.md`, `findings/S-REL-KANADE.md`.
- A Grep of `findings/` for Mayu name forms returned hits in two further records only: `S-PSY-KANADE.md` and `S-VOX-KANADE.md`. I read only the matching passages, and I cite them as those participants' observations.
- No `drafts/` material was listed for me, and I read none.
- **Amendment A2.** Received mid-task from the coordinator, while file A was being finalized.
  - I read `packets/AMENDMENT_A2.md` and verified its SHA-256 as `72f2706a…3118`.
  - A2 makes `findings/S-RC.md` an optional input. I verified its SHA-256 as `2de8c4c5…540ce`.
  - **I read these parts of S-RC:** its front matter; the §3.6 operational tier definitions; its Mayu census row (l.176); its Mayu triage entry (l.426–429); its statement that it did not source-read Mayu's decisive scenes (l.151, l.644); and a Grep of all its Mayu mentions, including §3.3, which has no Mayu item.
  - S-RC added nothing load-bearing to my drafts. Its mention counts (V11 204, V12 226, V14 237) agree with S-VOX-MAYU's independent Grep, so no source check was needed. Its tier label is discussed in §6.

**Probe material seen.** None. I never opened `coordinator/` or `probes_custody/`. I did not use the web or run git.

**Source ranges actually read** (working-plane text, verification windows displayed in full):

| Volume | Ranges (inclusive) | Paragraphs | Share |
|---|---|---|---|
| V11 | S02 P0183–0197, P0815–0830; S03 P0192–0200, P0785–0796, P0828–0841; S04 P0083–0101, P0127–0135, P0259–0268, P0270–0290, P0483–0492, P0505–0520, P0558–0570, P0738–0744, P0765–0775, P0993–1022, P1035–1042, P1153–1163 | 231 / 3495 | 6.6% |
| V12 | S02 P0559–0567, P0576–0593; S03 P0045–0055, P0165–0199, P0371–0385, P0436–0460, P0518–0533, P0766–0775, P0841–0847; S04 P0115–0142, P0339–0395, P0477–0478, P0501, P0605–0620, P0712–0714, P0800–0812, P0826–0837, P0845–0852, P0862–0882, P1088–1098, P1212–1216 | 323 / 3315 | 9.7% |
| V14 | S04 P0001–0017, P0060–0069; S06 P0071–0076, P0086–0098, P0104; S09 P0001–0010, P0024–0027, P0036–0046, P0083–0092, P0102–0108; S10 P0010–0022, P0030–0034, P0038–0050, P0062–0087; S14 P0455–0465, P0580–0587, P0776–0792, P0805–0812, P0821–0835, P0846–0848, P0857–0860, P0869–0874 | 218 / 2166 | 10.1% |
| other volumes | none | 0 | 0% |

**Bound statement.**
- V14 reached 10.1%. That is marginally above "about 10%". When the count reached the bound I stopped reading V14.
- V12 stayed under the bound, and V11 well under it.
- I also ran Grep-only searches that displayed locators without text. These were Mayu-name locator lists for V12 S03 P0276–0359, P0461–0470, P0471–0499 and P0861–1027 (all without a 真由 hit), and for V12 S04 P0396–0880. After A4 I ran two more locator-only searches (see A4 below).

**Order of work.** My role is verification. I read the findings and the relevant baseline first, then opened targeted windows to check contested claims, load-bearing locators, corrections and disagreements. My source reading therefore followed my exposure to interpretation; it was not blind.

**Tools.** I used a small display script in the session scratchpad, outside the project. It prints locator ranges and logs them for the coverage count. It is not a project file. I wrote no files other than the three drafts in `drafts/MAYU/`.

**Amendment A3 (scratch-space isolation and exposure disclosure).**
- Received mid-task, after files A and B were drafted. I read `packets/AMENDMENT_A3.md` and verified its SHA-256 as `f9b76c8a…f642`.
- After that I did not use, list or open the shared scratchpad. I needed no further helper files, so I did not create `_scratch/INT-MAYU/`. My SHA-256 values were computed directly on the draft files.
- To answer truthfully, I searched my own session transcript for every tool call that touched the scratchpad path.
- **(a) Did I list the shared scratchpad or any subfolder?** **No.** No `ls`, `dir`, `find`, Glob or other listing of the scratchpad or its subfolders appears among my tool calls.
- **(b) Did I open, read or run any file there that I did not create?** **No, to my knowledge.** The only files I opened, read or ran there were two of my own:
  - `show.py`, which I wrote and ran about thirty times. The runtime also re-displayed its contents automatically after each of my two context compactions; I did not request those displays and did not run it again after A3.
  - `coverage_log.jsonl`, which `show.py` wrote and which I read for the coverage counts.
- I never opened, read or ran `draw.py` or anything in a folder named `pd3`.
- **One caveat, disclosed for completeness.** `show.py` and my inline coverage one-liners ran with the shared scratchpad as script directory or working directory. Python searches that directory first when importing modules such as `json` or `collections`. A same-named module placed there by another participant could therefore have been imported silently. Checking would require listing the folder, which A3 forbids. I observed no anomalous behavior: the displayed text matched the source format and the coverage counts were stable.

**Amendment A4 (minimal verification reading).**
- Received while file C was being finalized. I read `packets/AMENDMENT_A4.md` and verified its SHA-256 as `f4c38a14…14fb8`.
- After A4 I read **no further source paragraphs**. My only source contact was two locator-only searches that displayed locators, not text:
  - a name search over V12 S03 P0814–0856 (the factional-pressure scene cited by the institutional ledger), with hits at P0818, P0833–0834, P0837, P0839, P0843–0845 and P0849;
  - a phrase search confirming a specialist's locator for one quoted phrase (V11 S03 P1157).
- **Limit recorded instead of widening the reading.** Whether Mayu is present in, or only discussed during, that scene was not checked. File C (C-33) therefore states the knowledge boundary only for the V11 first-years' talk and flags the V12 scene as unchecked.
- To keep file C within what was verified, I replaced locators that had no verified or specialist-inspected basis with ones that do, and labeled specialist-only locators as such.

**Auto-loaded instructions observed.** The runtime displayed:
- the workspace `AGENTS.md` (file-placement and git rules);
- the user's memory index;
- a git-status snapshot of an unrelated repository branch;
- a commit-attribution reminder.

I used none of these as evidence. I ran no git.

**Latent-knowledge statement.**
- I recognize the work. I have general latent familiarity with the franchise, and I know an anime adaptation of Kumiko's third year exists and diverges from the novels.
- I used no recalled event or detail as evidence. Every claim below rests on the source windows I read or on a specialist's recorded inspection, and is marked accordingly.

**Observed model and effort settings.**
- Model: the runtime exposes a model identifier. Under W2 §4 I do not name it in this draft; it is reported in the reply.
- Effort: UNKNOWN.

## 2. Occurrence register

**Keys.**
- Focalizers: K = Kumiko, Ka = Kanade, M = Mayu, R = Reina, Mi = Mirei, Sh = Shuuichi.
- Mapped finding IDs:
  - PSY = S-PSY-MAYU (mechanisms M1–M7, corrections C1–C8 in its §7)
  - VOX = S-VOX-MAYU (F1–F10, M1–M6, baseline items B1–B19)
  - REL = S-REL-KANADE (KM-01–05, BK-01–15)
  - PK = S-PSY-KANADE
  - VK = S-VOX-KANADE
- Check column:
  - **V**: I read the whole cited range.
  - **P**: I read part of it (the part read is named).
  - **S**: specialist-inspected only; I did not read it.
  - **RP→**: a re-presentation (retelling or report) linked to the original occurrence. It is not counted as independent support.
- Evidence classes:
  - [MAIN]: V11–V12 mainline, Kumiko-focalized.
  - [V14-RETRO]: S09, Mayu's own retrospective, published in V14.
  - [V14-CONC]: V14 windows story-concurrent with V11–V12 (S01–S04, S06, S10).
  - [V14-END]: S14–S15 end state.
  - Mayu is absent from V01–V10, V13 and the V12 S05 adult epilogue.

### 2.1 Pre-Kitauji retrospective [V14-RETRO]

| OCC | Locator | Foc. | Situation (one line) | Maps | Check |
|---|---|---|---|---|---|
| OCC-MAYU-001 | HIBIKE-V14 / S09 / P0001–0010 | M | Frequent moves; New-Year messages lapse (felt as deletion); family; "find the good in people"; has never shouted at anyone or been shouted at (P0007) | PSY §3.2–3.3; VOX F9; char ledger MAYU@V14 rows 1–2; V14 reading §12 | V |
| OCC-MAYU-002 | V14 / S09 / P0011–0090 | M | Grade 6: transfer greeting; Ruriha's jealousy; sincere offer to change (本心, P0027); hides it from her parents; stops talking to boys | PSY M1; VOX F6, F10; char ledger "Learned conflict repair"; behavior ledger V14 S09 row | P (P0024–0027, P0036–0046, P0083–0090) |
| OCC-MAYU-003 | V14 / S09 / P0091–0092 | M | Ruriha and Nishimura later date; Mayu takes it as proof that self-adjustment was right | PSY M1; char ledger "Reinforcement" | V |
| OCC-MAYU-004 | V14 / S09 / P0093–0096 | M | Keeps Ruriha's letter as a treasure; friendship lapses after the next move | PSY §3.3; VOX F9 | S |
| OCC-MAYU-005 | V14 / S09 / P0097–0106 | M | Seira friends' rule (befriend whom you like; beware strange men); her awareness that rules collide (P0102); endorses the rule through her own principle (P0106) | PSY M5; VOX F6; char ledger "Rule adoption" | P (P0102–0106) |
| OCC-MAYU-006 | V14 / S09 / P0107–0108 | M | At Kitauji, wishes for a lifelong friend | PSY §3.3; char ledger "Durable-bond desire" | V |

Off-page pre-Kitauji events that she reports at Kitauji are **re-presentations**, not independent support:
- the Seira stay request (inside OCC-012, P0821);
- Seira soloist custom and audition practice (inside OCC-018);
- Seira's reaction to たかが部活 (inside OCC-019, P0838);
- Seira's 「向上心」 rebuke (inside OCC-055, P0365; RP of the same Seira stance as OCC-019's report);
- 「ハッピーエンドが好き」 (inside OCC-048, P0098);
- the Seira friends' warning about her judgment (inside OCC-088, P0833; RP→OCC-005).

### 2.2 Arrival to the Kyoto result [MAIN, V14-CONC]

| OCC | Locator | Foc. | Situation | Maps | Check |
|---|---|---|---|---|---|
| OCC-MAYU-010 | V11 / S02 / P0133–0204 | K | Class introduction (polite); thanks Kumiko; parents speak standard Japanese (P0185); one Hakata line performed on request, credited to a former friend (P0193–0196) | VOX F1, F2, F8; PSY §3.3; V11-142, V11-156; voice ledger V11; method doc l.52; MAYU@V11 "Biography" | P (P0183–0197) |
| OCC-MAYU-011 | V11 / S02 / P0718–0741 | K | Joins with her own euphonium; polite self-introduction; mother bought the instrument | VOX F1, F9, F10; PSY state table; music ledger V11 | S |
| OCC-MAYU-012 | V11 / S02 / P0807–0832 | K | Kanade's first-contact probe (Kanade proposes 黒江先輩, P0811); Mayu: had asked to finish at Seira (P0821); chose the strongest band (P0824); dislikes long exposure to poor playing (P0826); 好きなものを好きでいられる環境 (P0828) | PSY §3.3; VOX F5; REL KM-01; VK item 5; MAYU@V11 "Environment choice"; V11 locator index (P0821 cue row) | P (P0815–0830; P0811 not read) |
| OCC-MAYU-013 | V11 / S02 / P0940–0963 | K | Mama nickname anecdote; wants to be friends with Kanade; Kumiko's 焦燥 at her sound | PSY; VOX F8; V11-066/067; music ledger V11 | S |
| OCC-MAYU-014 | V11 / S03 / P0192–0200 | K | New gym clothes, ズボラ self-label, prefers seated playing to marching (P0199) | VOX F8, F9; PSY §3.3; **cited by V11-050/055/057/059–062/068/142/155/156 for other content** | V |
| OCC-MAYU-015 | V11 / S03 / P0227–0248 | K | Labels Kanade's liking for Kumiko; asks Kanade to use her given name; Kanade refuses | PSY M4 (weak); VOX F2, F8; VK; REL; V11-056 | S |
| OCC-MAYU-016 | V11 / S03 / P0474–0520 | K | Comforts Kaho; unfazed after a 2 km march; costume shirt swap by a permission question; sleeve tug | VOX F4, F9, F10 | S |
| OCC-MAYU-017 | V11 / S03 / P0546–0560 | K | Midori's jellyfish image of Mayu, endorsed by Kanade (others' perception) | PSY §5; VOX §5 | S |
| OCC-MAYU-018 | V11 / S03 / P0769–0796 | K | Small care acts (chair); approves Seira's per-competition auditions (P0785–0789); Seira soloists were third-years (P0791); wants A again, worries about being effective (P0793, the one やし token); Kumiko cannot tell what is calculated (P0796) | PSY M2, M3; VOX F1; V11-084; institutional ledger V11 item 8 | P (P0785–0796) |
| OCC-MAYU-019 | V11 / S03 / P0829–0841 | K | Quit talk: たかが部活 (P0832); Kumiko: not irony (P0833); Kanade calls it 過激; norm-checks addressed to Kanade (P0836, P0838); Seira reacted the same (P0838, RP); calls Kanade 大人 (P0840) | PSY C1; VOX F5, M4, B2; REL; **V11-055/059/060/061 cite the wrong range** | V |
| OCC-MAYU-020 | V11 / S03 / P1108–1113 | K | Musical ad-lib for Hazuki's group; Kanade's finger tremor | VOX F8; REL; VK; behavior ledger V11 (Kanade row) | S |
| OCC-MAYU-021 | V11 / S03 / P1143–1171 | K | Ribbon on the case; 上手な演奏って連鎖する, credited to a senior; carries a sewing kit and sews deftly | PSY §3.7; VOX F5, F9; behavior ledger l.320; V11-067 | S |
| OCC-MAYU-022 | V11 / S04 / P0083–0101 | K | Offer 1 (辞退とかできないのかな); reasons that full effort was "correct" at Seira; long-standing members first; norm-check to Midori and the group (P0091) | PSY M2, §7 missed; VOX M2, M4; V11-055 (partly); MAYU@V11 "Core defensive strategy" | V |
| OCC-MAYU-023 | V11 / S04 / P0127–0135 | K | Plans a Tokyo university and living alone (P0127–0131); reassurance to Hazuki (P0133, possibly joint with Tsubame) | PSY §3.3; VOX F9; **V11-063/064/065/068 and behavior ledger l.319 cite P0130–0210 for photography** | V |
| OCC-MAYU-024 | V11 / S04 / P0244–0268 | K | Invites Kumiko to Agata; reads Kumiko's dismay (ダメ、かな？ P0260); Kumiko's 先約 is a lie (P0263); Mayu accepts it (P0265) | PSY M4; VOX M1, F4, F9 | P (P0259–0268) |
| OCC-MAYU-025 | V11 / S04 / P0270–0290 | K | Self-initiated soli practice: asks permission and proceeds over a hesitant yes (P0272–0274); plays the trumpet line; joy afterwards | PSY §3.7; VOX F4, F6; MAYU@V11 "Enjoyment" | V |
| OCC-MAYU-026 | V11 / S04 / P0483–0520 | K | Photography: hundreds of prints for others; 撮るの好きだから; aversion to her own image, ぞっとしちゃう (P0517–0520) | PSY M6, C1; VOX M3, F9, B1; V11-063/064/065/068 | P (P0483–0492, P0505–0520) |
| OCC-MAYU-027 | V11 / S04 / P0558–0570 | K | Offer 2, about the two-euphonium configuration (申し訳ない P0562); Kumiko cannot separate kindness from deference (P0563); Kanade dissuades her and offers a handshake (P0564–0568) | PSY M2; VOX M2; REL; PK; V11-055/056/057/094 | V |
| OCC-MAYU-028 | V11 / S04 / P0577–0593 | K | First-years' pro-Kumiko talk, overheard by Kumiko; **Mayu absent** | PSY C8; V11-052/053 | S |
| OCC-MAYU-029 | V11 / S04 / P0612–0619 | K | Before the audition: expressionless face that softens (P0615) | VOX F6 | S |
| OCC-MAYU-030 | V11 / S04 / P0696–0744 | K | Kyoto result: A, not soloist; はい at roll call; Kumiko reads her smile as pure congratulation (P0742) | PSY M7; VOX F1; music ledger V11 | P (P0738–0744) |
| OCC-MAYU-031 | V11 / S04 / P0765–0775 | K | Glad Kanade also passed; had predicted "Kumiko and me" (P0770); remark about effort going unrewarded; Kanade's sarcasm; そんなことないよ、全然 (P0774) | PSY M3; VOX §5, F7; REL | V |
| OCC-MAYU-032 | V11 / S04 / P0993–1022 | K | Overhears Kumiko's inherited piece, likes it, asks its title, backs off (P1018–1022) | PSY M4, C1; VOX B3; **V11-069/071/072 cite S03/P0350–0420** | V |
| OCC-MAYU-033 | V11 / S04 / P1035–1042 | K | Practises the soli; norm-check to Kanade (P1039); 私、全部直すから (P1041) | PSY M1, §7 missed; VOX M4 | V |
| OCC-MAYU-034 | V11 / S04 / P1153–1163 | K | Before the Kyoto stage: hugs her instrument; 北宇治として本番に立つ; Kumiko senses 何かが異質 | PSY §7 missed; VOX F10 | V |
| OCC-MAYU-035 | V14 / S01 / P0011–0023 | Ka | Kanade's April interior: hears Mayu play; chooses not to know her; 上位互換 thought (Mayu perceived only) | REL KM-01, §3.0; PK; VK; behavior ledger V14 Kanade row; KANADE@V14 | S |

### 2.3 Kyoto result to the gold day [MAIN, V14-CONC]

| OCC | Locator | Foc. | Situation | Maps | Check |
|---|---|---|---|---|---|
| OCC-MAYU-040 | V12 / S02 / P0531–0599 | K | Pool: thanks Tsubame; film camera and albums; holds Kumiko's fingers; 仲間だね。私たち; moving is "not disliked", with 楽しいことも多い and new acquaintances as pleasures (P0563–0565); researched Kitauji online; bronze-prize remark; Liz is 欲張り; そういう子、嫌い？; absent from the photo (P0599) | PSY §3.3, C2; VOX F5, F9, F10; V12-024..029; behavior ledger V12; MAYU@V12 "Attachment strategy" | P (P0559–0567, P0576–0593) |
| OCC-MAYU-041 | V12 / S03 / P0045–0055 | K | Camp: greases slides; brings her face close; 久美子ちゃんのためなら … なんでもする (P0052); camps are fun | PSY §5; VOX F4, F10 | V |
| OCC-MAYU-042 | V12 / S03 / P0128–0199 | K | Bath: own shampoo; deflects a nerves question; likes watching people get along (P0168); 意図的に (P0169); offer 3 (P0170); Kumiko's reflection that the offer claims superiority (P0175); arm grip; elicits Kumiko's audition history; Kumiko recognizes her **own** method (P0195); cannot hold office; only says what she thinks | PSY §3.4, §5; VOX F4, F10 | P (P0165–0199) |
| OCC-MAYU-043 | V12 / S03 / P0371–0385 | K | 心配なんだね; prefers explicit criteria; worries about the unselected (P0377); wants photos with other schools; no rivalry (Kumiko's view); sarcasm passes (P0385) | PSY M5; VOX F8, F10 | V |
| OCC-MAYU-044 | V12 / S03 / P0436–0460 | K | Kansai result: soloist; mouthed ごめんね (P0441); shirt-hem tug and seat offer (P0450–0453); misreads Kumiko's freeze (P0454); moves seats しぶしぶ (P0460) | PSY M2, M7; VOX M2, F4, F10; V12-034/035; behavior ledger V12 seat offer | V |
| OCC-MAYU-045 | V12 / S03 / P0512–0516 | K | Mayu–Reina soli pairing heard as beautiful (Kumiko's perception) | PSY §3.7; V12-036/037; MAYU@V12 "Musical state" | S (baseline-cited) |
| OCC-MAYU-046 | V12 / S03 / P0518–0533 | K | Kumiko's anger and prohibition 二度とそういうこと言わないで (P0524); stammered apology; offer (P0523); asks to join and is refused (P0530–0532) | PSY §7 C5; VOX F4; uncited in baseline | V |
| OCC-MAYU-047 | V12 / S03 / P0535–0594 | K | Kanade–Kumiko bench talk; Kanade: the difference is taste (P0582); **Mayu absent** | REL KK-10 | S |
| OCC-MAYU-048 | V14 / S06 / P0056–0109 | Ka | Camp night, same day as OCC-044–047: sits close to Kanade; asks Kanade's opinion of her (P0071); offers to change (P0074); Kanade's 黒江先輩はそのままで… (P0076); 同窓会に呼ばれたいんだ (P0089); results matter instrumentally (P0093); indifferent who plays the soli (P0095); happy endings (P0098, RP); rarely feels 闘志 (P0104) | PSY M1, M3; VOX F5, F7; REL KM-03; PK; VK; char ledger "Temporal contest motive"; voice ledger V14; relationship ledger Kanade↔Mayu V14 | P (P0071–0076, P0086–0098, P0104) |
| OCC-MAYU-049 | V12 / S03 / P0619–0623 | K | Notices Kumiko's fatigue; suggests she bathe early | PSY §3.4; VOX F10 | S |
| OCC-MAYU-050 | V12 / S03 / P0766–0775 | K | Silent かわろうか while stroking Kumiko's hand; Kumiko feels 不快感; Mayu stays 平然 | PSY M2; VOX F10, B13; V12-032 | V |
| OCC-MAYU-051 | V12 / S03 / P0841–0847 | K | Midori reports that Mayu told her the soloist role troubles her | PSY M2, M7 | V; **RP→ an off-page Mayu–Midori talk** |
| OCC-MAYU-052 | V12 / S03 / P1100–1142 | K | Performance-day ponytail; 自分に自信がある子に憧れて (P1127); proposes a 大好きのハグ (P1139) | PSY §3.3, §7 missed; VOX F5, F9 | S |
| OCC-MAYU-053 | V12 / S03 / P1180–1239 | K | Kansai stage: plays the soli (P1195–1196); photographs others and stays behind the camera; Kanade's 熱視線 accusation aimed at Kumiko | PSY M2, M6; VOX M3; REL KK-12 | S |
| OCC-MAYU-054 | V12 / S04 / P0115–0142 | K | Festival: has waited for Kumiko; hands a dropped score to lost-and-found; absent from the club photos on the wall (P0133); offer (P0130); 私はいつも正直; norm-check to Kumiko (P0135); 意外と頑固 (P0142) | PSY M4, §7 missed; VOX M2, M4 | V |
| OCC-MAYU-055 | V12 / S04 / P0339–0395 | K | Stair landing: finds Kumiko practising; offer (P0350); reframes the club as time with friends; Seira's 向上心 rebuke (P0365, RP); knows her view angers people (P0367); returns the 本音 question (P0377–0380); それならやっぱり (P0390); leaves | PSY §3.6, M2–M4; VOX F3, M2, M6; V12-021..023, 032, 038–040; voice ledger V12; MAYU@V12 | V |
| OCC-MAYU-056 | V12 / S04 / P0396–0447 | K | Kanade's accusations (宇宙人, 侮辱) and Kumiko's admitted hostility; **Mayu absent** | PSY §5; REL KK-13; PK; VK | S (Grep: locators only) |
| OCC-MAYU-057 | V12 / S04 / P0477–0478 | K | Reina: Mayu won because she was better; **Mayu absent** | PSY §3.2 | V |
| OCC-MAYU-058 | V12 / S04 / P0605–0620 | K | Asuka's secondhand theory, via Kumiko's report, of a type who has ability but wants to entrust things to others; **Mayu absent** | PSY §5 | V |
| OCC-MAYU-059 | V12 / S04 / P0712–0714 | K | Kumiko's notebook: function is not person; accepts 思い出作り as legitimate (P0713); **Mayu absent** | REL (correction 1); relationship ledger V12 | V |
| OCC-MAYU-060 | V12 / S04 / P0800–0812 | K | Kumiko's pre-audition speech, framed as 私の勝手な希望かもしれない (P0808); Mayu is seen observing (P0804); her response is not shown | PSY C3; VOX B11; V12-041/048/144; checkpoint §5; institutional ledger V12 | V |
| OCC-MAYU-061 | V12 / S04 / P0826–0837 | K | Group photo: 私は遠慮しておくよ; pulled in; 私が写ってたら、二人ともうれしい？ (P0834); Kanade answers for Kumiko (P0835) | PSY M6; VOX M3, B10; REL KM-05; V12-043/044; behavior ledger l.338 | V |
| OCC-MAYU-062 | V12 / S04 / P0845–0852 | K | Shuuichi reports Mayu practising (P0848); Kumiko believes she is giving full effort without having heard her (P0851); **Mayu absent** | PSY C3 | V |
| OCC-MAYU-063 | V12 / S04 / P0862–0882 | K | National audition result: はい！ at roll call (P0866); A, not soloist; Kumiko's belief (P0873); mouthed おめでとう (P0881) | PSY M7; VOX F1, F4 | V |
| OCC-MAYU-064 | V14 / S10 / P0019–0062 | Ka | Recollected corridor talk, after the national audition result and before nationals. Kanade practises; Mayu comes by chance (たまたま) carrying her euphonium (P0020–0021); evades a motive question, then stays silent; regrets not being A with Kanade (P0032); relays her stair-landing question (P0040); 好きになったものは仕方がない (P0044); did not hold back (P0046); heat difference (P0048); everyone's happiness is best (P0054); Kanade demands gold (P0061–0062) | PSY state table, C6, M7; VOX F3, F6, F10; REL KM-04; PK; VK; V14 reading §13 l.368 | P (P0019–0022, P0030–0034, P0038–0050) |
| OCC-MAYU-065 | V12 / S04 / P0915–0962 | K | Send-off photos at Tsubame's request; proposes Asuka's piece as the part's theme song; Kanade defers to Kumiko | PSY §3.7; VOX F9; REL KK-15, KM-05 | S |
| OCC-MAYU-066 | V12 / S04 / P1071–1098 | K | Before nationals: calm; meets Seira friends; awkward smile in Kaho's photo (P1092); 「私もうれしいよ」 with no speaker tag (P1098) | PSY §7 missed; VOX M3, B10 | P (P1088–1098) |
| OCC-MAYU-067 | V14 / S10 / P0010–0018, P0063–0087 | Ka | Gold day: Kanade's frame and regret; 好きになってはくれなかった？ (P0072); 強欲 (P0068–0070); 勝ち負けなんてないよ (P0077); Kanade's ritual apology, handshake and 真由先輩 (P0078–0086); 私たち now includes Mayu (P0087) | PSY C6; VOX F2, F10; REL KM-04, BK-01, BK-05; PK; VK; relationship ledger Kanade↔Mayu V14; voice ledger V14 | P (P0010–0018, P0062–0087) |
| OCC-MAYU-068 | V12 / S04 / P1212–1216 | K | Ririka's hearsay that Kanade shook Mayu's hand without words (P1215, らしい) | PSY §5 | V; **RP→OCC-067, conflicting detail** |

### 2.4 V14 club-season windows, Kumiko's third year, exact state unresolved [V14-CONC]

| OCC | Locator | Foc. | Situation | Maps | Check |
|---|---|---|---|---|---|
| OCC-MAYU-070 | V14 / S02 / P0055–0101 | Mi | Tako party: brings marshmallows and expensive honey; keeps eating sweet takoyaki; Kanade's ironic さすが黒江先輩 | VOX F9; REL; VK; V14 reading §26 | S |
| OCC-MAYU-071 | V14 / S03 / P0008–0069 | Sh | Boys report thinking she likes them (Shuuichi's hearsay frame) | PSY §3.3; VOX F7, F10 | S |
| OCC-MAYU-072 | V14 / S04 / P0001–0069 | R | Club-season lunch after a career session (P0009): asks to join (P0010); makes her own bento (P0012–0014); blushes at ママ; irons her hair; accepts Midori's styling; agrees music is shared enjoyment; refuses a photo firmly (P0066), is overridden, and is embarrassed and hopes Kumiko will not see it (P0065–0069) | PSY M6; VOX F4, F9, M3, M5; **REINA@V14_POSTGRAD files P0065–0069 as a post-graduation item**; music ledger V14 | P (P0001–0017, P0060–0069) |

### 2.5 End state: exams to Okinawa [V14-END]

| OCC | Locator | Foc. | Situation | Maps | Check |
|---|---|---|---|---|---|
| OCC-MAYU-080 | V14 / S14 / P0083, P0317, P0391, P0476 | K | Targets national/public universities; daily timed past papers; passes her first choice; the exam was in Tokyo | PSY §3.3; VOX F9 | S |
| OCC-MAYU-081 | V14 / S14 / P0270–0275 | K | Kumiko notices Kanade's 真由先輩 | VOX F2; REL; PK | S |
| OCC-MAYU-082 | V14 / S14 / P0421–0471 | K | Reina arranges a duet for Kumiko and Mayu; Mayu invites Kumiko to stay and practise (P0441); reports her own decline and apologizes (P0457–0464); "for ensemble, friends are best"; hugs her instrument (P0465) | PSY §3.7; VOX F4; relationship ledger V14; music ledger V14 | P (P0455–0465) |
| OCC-MAYU-083 | V14 / S14 / P0475–0493 | K | Souvenirs only for others (人のために買うもの); had never eaten Tokyo Banana; 気を遣わないで | PSY M6; VOX F9, M5; char ledger "Receiving care"; V14 reading l.547 | S |
| OCC-MAYU-084 | V14 / S14 / P0569–0587 | K | Taki's rehearsal: euphonium entrances too cautious, for both players (P0582); Kumiko hears Mayu's tone as stable and brilliant (P0585) | PSY §3.7; relationship ledger V14 (P0584–0587) | P (P0580–0587) |
| OCC-MAYU-085 | V14 / S14 / P0594–0611 | K | Okinawa plans: looks up the sea-opening date; wants to shop for clothes; wants a fresh sata andagi | VOX F9 | S |
| OCC-MAYU-086 | V14 / S14 / P0675–0694 | K | Explains the 愛してるゲーム and invites Kumiko; backs off at refusal (そっか) | PSY M4; VOX F4, F8 | S |
| OCC-MAYU-087 | V14 / S14 / P0776–0813 | K | Hashimoto: どうされたんですか？ (P0778); his diagnosis 遠慮がち / よそよそしい (P0783); **Mayu proposes** あうんの呼吸 (P0786) and he adopts it (P0788); staring exercise; laughter; 私も同じこと思ってたの answers Kumiko's proposal (P0810–0811) | PSY C7, §5; VOX F1, F8; V14 reading l.527; music ledger V14; behavior ledger V14 | P (P0776–0792, P0805–0812) |
| OCC-MAYU-088 | V14 / S14 / P0819–0848 | K | Walk: closes distance; floats continuing euphonium only after Kumiko does (P0825); wants a partner at university (P0828); Seira friends' warning (P0833, RP→OCC-005); envies Kumiko and Shuuichi (P0835); comedians; エスパーみたい; Kumiko: 真由ちゃんがわかりやすい (P0847); she had over-read Mayu (P0848) | PSY §3.2, §3.3; VOX F7, F8, F9; char ledger "Ordinary future"; relationship ledger V14; V14 reading l.553 | P (P0821–0835, P0846–0848) |
| OCC-MAYU-089 | V14 / S14 / P0857–0874 | K | Declines a whole sata andagi because of dinner; いいよ、私は; Kumiko frames the half-share as a return for Mayu's souvenir (P0872); accepts | PSY M4; VOX M5, F9; char ledger "Receiving care"; behavior ledger V14 | P (P0857–0860, P0869–0874) |
| OCC-MAYU-090 | V14 / S14 / P0881–0894 | K | Matching clothes with Kumiko; Reina pouts | VOX F9; relationship ledger V14; V14 reading §26 | S |
| OCC-MAYU-091 | V14 / S15 / P0028–0074 | Ka | After graduation: gives Kanade and Ririka sea-glass necklaces; unfazed after walking the island | PSY §3.7; VOX F9, F10 | S |

## 3. Reconciliation register

**Conventions.**
- "Finder inspected" comes from the finding's own Receipt and ranges. All three wave-1 records report reading source windows before the baseline for decisive scenes. Each also reports exceeding the one-third A1 bound before A1 reached it.
- **Transition** applies to the baseline claim named. When a finding has no baseline counterpart, the baseline column reads "none" and the transition is **OPEN**: the claim enters as new and unpromoted, at the status shown in the monograph.
- **Homes**: B§n = monograph section n; CS, RS, VR, BG, MP, IS = the six ledgers (character state, relationship state, voice register, behavior and gesture, music, pedagogy and performance, institutional state); C-n = entry n in the ledger change set; E-n = erratum candidate in §5.

| R | Finding (finder) | OCC | Baseline claim / locator | Finder inspected | My verification → result | Disposition | Transition | Homes |
|---|---|---|---|---|---|---|---|---|
| R-01 | Six-state model; "heat" explanation given after the national audition and before nationals (PSY §3.2, C6) | 063, 064, 067 | V14 reading l.368: "then asks" after gold | yes | Read S10 P0019–0022: recollected; Kanade practising; before nationals → confirmed | MATERIAL_CORRECTION (chronology) | REVISE | B§2, B§18; CS C-04; E-07 |
| R-02 | Self-adjustment on displeasure, dated to grade 6 (PSY M1) | 002, 003, 033, 048 | CS MAYU@V14 "Learned conflict repair", "Reinforcement" | yes | S09 P0024–0027, P0083–0092; V11 S04 P1041; V14 S06 P0074 → confirmed. V11 P1041 shows the pattern at Kitauji before the V14 disclosure | INDEPENDENT_CONFIRMATION + NEW_EVIDENCE | STRENGTHEN | B§7 MM3; CS C-06 |
| R-03 | Offers are routed to the affected person and never enacted: "offer, don't act" (PSY M2; VOX M2) | 022, 027, 042, 044, 046, 050, 054, 055 | Checkpoint frozen rule "harm reduction by self-limitation"; MAYU@V11 "Core defensive strategy"; V11-055; V12-032 | yes (both) | All eight read → confirmed. She auditions all three times; no unilateral withdrawal | INCREASED_SPECIFICITY | REVISE (predictive wording) | B§7 MM1; CS C-01; E-06 |
| R-04 | Offer count and addressee: PSY 8 (7 of 8 to Kumiko); VOX 7 plus the seat | same | V11-055; V12-032 | yes | Eight in all, including the seat offer. All in Kumiko's presence; in V11 S04 P0083–0101 and P0558–0568 Kanade answers or closes the topic | INDEPENDENT_CONFIRMATION (counts reconciled) | STRENGTHEN | B§7 MM1, B§22 |
| R-05 | Offers continue after Kumiko's explicit prohibition (PSY C5) | 046, 050, 054, 055 | V14 reading §12.3 l.348 "stated comfort rules as moral instructions"; CS "Rule adoption … because trusted peers say it is right" | yes | P0524 followed by P0770, V12 S04 P0130, P0350 → confirmed | NEW_COUNTEREXAMPLE | REVISE (bound the rule) | B§7 MM11, B§10; CS C-07; E-09 |
| R-06 | Inclusion over distinction (PSY M3) | 018, 031, 048, 055, 064, 067 | V12-021/023/047; CS "Temporal contest motive" | yes | P0793; P0767–0770; S06 P0089–0095; S10 P0032, P0077 → confirmed. Added detail: she wants A-membership, and results matter instrumentally for the reunion (S06 P0093) | INDEPENDENT_CONFIRMATION + INCREASED_SPECIFICITY | STRENGTHEN | B§5, B§7 MM2; CS C-02 |
| R-07 | Asymmetric persistence: yields on asks that benefit herself, persists on self-lowering (PSY M4) | 015, 024, 032, 086 vs 044, 054, 055, 061, 083, 089 | none | yes | 024, 032, 054, 055, 061, 089 read → confirmed. Override by a concrete reciprocal offer (P0872) or a physical pull (P0830) | NEW_EVIDENCE (ANALYTICAL_INFERENCE) | OPEN | B§7 MM4; CS C-03 |
| R-08 | Rule-seeking filtered by her own principle (PSY M5) | 005, 033, 043 | CS "Rule adoption"; V14 reading §12.3 | yes | S09 P0102–0106 (rule collision; 「べつにつかまっても構わないのに」); V12 S03 P0371–0385 → confirmed | INCREASED_SPECIFICITY | REVISE | B§7 MM11; CS C-07 |
| R-09 | Behind the camera; inclusion negotiated; aversion persists after the group photo (PSY M6; VOX M3, B10) | 026, 040, 053, 054, 061, 066, 072, 083 | V11-063/064/065; V12-026..029, 043, 044; BG l.338 "moves … into visible group inclusion"; checkpoint OPEN | yes | 026, 061, 066, 072 read → confirmed. New: absent from the wall photos (V12 S04 P0133). Cause still OPEN | INDEPENDENT_CONFIRMATION + INCREASED_SPECIFICITY | PRESERVE (cause OPEN); REVISE (BG wording) | B§7 MM5; BG C-22 |
| R-10 | Outcome reception (PSY M7), including "practises alone in a corridor after the result" | 030, 044, 051, 063, 064 | V12-045/046 | yes | P0742, P0441, P0881 confirmed. **Corridor detail wrong**: Kanade was practising; Mayu came by chance carrying her euphonium (S10 P0020–0021) | INDEPENDENT_CONFIRMATION; MATERIAL_CORRECTION of one detail | PRESERVE (pattern) / REJECT (detail) | B§7 MM10, B§16 |
| R-11 | V12-025 overstated (PSY C2) | 012, 040, 001, 006 | V12-025 "enjoys repeated moves"; MAYU@V12 "Attachment strategy" | yes | P0821 confirmed. **PSY understates**: she also says 楽しいことも多い and that new acquaintances please her (P0563–0565). The claim is a self-report with counter-evidence | MATERIAL_CORRECTION + NEW_COUNTEREXAMPLE (recovery of P0821; V11 index lists the cue, so integration at index level) | REVISE (to SA + rival) | B§11, B§21; CS C-02; E-04 |
| R-12 | "Accepts the full-participation norm" overstated (PSY C3; VOX B11) | 060, 062, 063, 064; 022, 027, 044 | V12-041/048; V12 reading l.390; MAYU@V12 "Belonging"; checkpoint §5 bullet; IS "publicly owned … norm" | yes | P0800–0812: personal plea (P0808); Mayu only seen observing (P0804). Effort evidence is SA (P0848, P0851, P0873) plus her own later report (S10 P0046–0048). She auditioned all three times without any such norm → confirmed | MATERIAL_CORRECTION (source class) + RIVAL_INTERPRETATION | REVISE | B§17, B§21; CS C-02; IS C-31; E-05 |
| R-13 | あうんの呼吸 is Mayu's proposal (PSY C7) | 087 | V14 reading l.527; PSY also names MP | yes | P0783 Hashimoto's diagnosis; P0786 Mayu's proposal; P0788 adopted → confirmed for the V14 reading. **The music ledger is correct**: it credits Hashimoto only with 遠慮がち / よそよそしい | MATERIAL_CORRECTION (agency attribution, minor) | REVISE | B§16, B§17; MP C-27; E-08 |
| R-14 | V11 reading "protects Mayu from becoming the hated outsider" (PSY C8) | 028, 001 | V11 reading l.211 | yes | S09 P0008–0010 read (wants not to be disliked, a later and dated value). Her absence from OCC-028 is specialist-only | REJECTED_INFERENCE (as fact); kept as HYPOTHESIS | DOWNGRADE | B§21; E-11 |
| R-15 | Three locator errors (PSY C1; VOX B1–B3) | 014, 019, 022, 023, 026, 027, 032 | V11-050/055/057/059–062/068/142/155/156 → S03/P0192–0270; V11-063/064/065/068 + BG l.319 → S04/P0130–0210; V11-069/071/072 → S03/P0350–0420 | yes | S03 P0192–0200 is gym clothes; S04 P0127–0135 is career talk; scenes found at S03 P0829–0841, S04 P0083–0101, P0558–0568, P0483–0520, P0993–1022 → confirmed. (S03 P0350–0420 not read; both finders inspected it) | MATERIAL_CORRECTION (locator) | REVISE (locators) | B§22; BG C-21; E-01, E-02, E-03 |
| R-16 | Seira-relative ethic 「清良ではそれが正解だったから」 (PSY §7 missed) | 022 | MAYU@V11 (range cited, content not retained) | yes | P0083–0101 → confirmed | ADDED_CONTEXT (integration) | STRENGTHEN | B§10; CS C-01 |
| R-17 | A-membership wish and worry about being effective (PSY) | 018, 064 | none | yes | P0793; S10 P0032 → confirmed | NEW_EVIDENCE | OPEN | B§5, MM2; CS C-01 |
| R-18 | 私、全部直すから at Kitauji before the V14 disclosure (PSY) | 033 | none | yes | P1041 → confirmed | NEW_EVIDENCE | OPEN | MM3; CS C-06 |
| R-19 | Prefers explicit criteria (PSY) | 043 | none | yes | P0371–0385 → confirmed | NEW_EVIDENCE | OPEN | MM11; B§6 |
| R-20 | 自分に自信がある子に憧れて; hug wish (PSY, VOX) | 052 | none | yes (both) | not read (outside my bound); two independent inspections | NEW_EVIDENCE | OPEN | B§5 |
| R-21 | 私はいつも正直 / 意外と頑固 (PSY) | 054 | none | yes | P0115–0142 → confirmed | NEW_EVIDENCE | OPEN | MM4; B§11 |
| R-22 | Influence reading: 意図的に, なんでもする, elicitation, hand stroke (PSY §5) | 041, 042, 050 | V11-057, V12-033 (REVISE: intent not established) | yes | P0052, P0169, P0175–0199, P0768–0771 → confirmed. New context: Kumiko recognizes the technique as **her own** (P0195), which weakens a special-manipulation reading | RIVAL_INTERPRETATION (bounded) + ADDED_CONTEXT | PRESERVE (intent UNSUPPORTED; effect kept) | B§11, B§21 |
| R-23 | Kanade's 宇宙人 / 侮辱 accusations; Kumiko's admitted hostility (PSY; REL KK-13) | 056 | none for V12 Kanade layer | yes (both) | not read; locator-only Grep | NEW_EVIDENCE (adverse perception) | OPEN | B§19, B§21; RS C-14 |
| R-24 | Asuka's secondhand theory (PSY) | 058 | none | yes | P0605–0620 → confirmed as Kumiko's report of Asuka | RIVAL_INTERPRETATION (secondhand) | OPEN | B§21 |
| R-25 | Tokyo plan → university (PSY; VOX) | 023, 080 | none | yes | P0127–0131 → confirmed; S14 items not read | NEW_EVIDENCE | OPEN | B§5, B§18; CS C-05 |
| R-26 | Self-reported decline vs Kumiko's hearing of her tone: UNRESOLVED_CONFLICT (PSY) | 082, 084 | none | yes | P0459 and P0585 → both present. Compatible: her own standard against a listener's; S14's general post-hiatus decay (V14 reading l.563) | RIVAL_INTERPRETATION (conflict softened to compatible readings) | OPEN | B§16, B§21; MP C-28 |
| R-27 | Gold-day sadness 好きになってはくれなかった？ (PSY) | 067 | V14 reading §13 (range cited) | yes | P0072 → confirmed | ADDED_CONTEXT | STRENGTHEN | B§9, B§19; RS C-15 |
| R-28 | Handshake hearsay vs depiction (PSY) | 067, 068 | none | yes | P1215 (らしい) vs S10 P0083–0086; the exchange is at a plaza corner with Kumiko not watching (S10 P0066) → partial hearsay is possible | UNRESOLVED_CONFLICT (minor) | OPEN | B§21 |
| R-29 | Agata: "Kumiko had a prior plan" (VOX F9, M1 inhibitor) vs "yields at first refusal" (PSY M4) | 024 | none | yes (both) | P0263: the 先約 is Kumiko's lie; Mayu does not know it is a lie → VOX corrected; PSY stands | MATERIAL_CORRECTION (of VOX) | OPEN | MM4, MM7; B§14 |
| R-30 | No offer to Kanade when Kanade is cut at Kansai (PSY) | 044, 048 | none | yes | Locator-only Grep: no 真由 hit in V12 S03 P0276–0359, P0461–0499, P0861–1027 → no offer within name hits | NEW_EVIDENCE (opportunity note, bounded) | OPEN | MM1 recipient conditioning |
| R-31 | What ended the offers (PSY open check 1; VOX M2 inhibitors) | 055–064 | none | yes | Locator-only Grep of V12 S04 P0396–0880: name hits only in absent-Mayu talk, speech, photo, notebook, results; no offer after P0395 | PERSISTENT_LIMITATION (cause UNRESOLVED) | OPEN | MM1; B§21 |
| R-32 | Standard Japanese is the family register (VOX F1, B4) | 010 | method doc l.52 "socially adaptive"; MAYU@V11 "standard Japanese is portable" | yes | P0185 → confirmed | RIVAL_INTERPRETATION (source gives a household reason) | REVISE (attribution of reason) | B§12; CS C-01; VR C-17 |
| R-33 | Hakata line is play, not a false self (VOX F1) | 010 | VR V11 bullet 2 | yes | P0192–0196 → confirmed | INDEPENDENT_CONFIRMATION | PRESERVE | B§12 |
| R-34 | One Kansai token やし (VOX F1, B7) | 018 | none | yes | P0793 → present | NEW_EVIDENCE (HYPOTHESIS: convergence or authorial slip) | OPEN | B§12 near-miss |
| R-35 | Address and politeness by addressee (VOX F2, B6) | 010, 011, 012, 015, 072, 087 | none in VR | yes | 久美子ちゃん, 奏ちゃん, ちゃん to peers in my windows; polite to Hashimoto (P0778, P0786) → confirmed where read | NEW_EVIDENCE | OPEN | B§13; VR C-18 |
| R-36 | Sentence-final and turn-shape counts (VOX F3) | VOX corpus (394 turns) | none | yes | not re-run; counts are VOX's deterministic output over hand-attributed turns | NEW_EVIDENCE (method-limited; state trends UNRESOLVED) | OPEN | B§12 |
| R-37 | Permission-framed requests and the refusal template (VOX F4, M1, M5; B8) | 016, 024, 025, 040, 046, 072, 082; 042, 061, 072, 083, 089, 002 | V11-142 "soft questions and self-minimization" | yes | 024, 025, 046, 061, 072, 089 read → confirmed | INCREASED_SPECIFICITY | STRENGTHEN | MM7; B§12; VR C-19 |
| R-38 | Characteristic error "does not read the other's unease" (VOX M1) | 024, 025, 040, 048 | none | yes | **Counterexample**: she reads Kumiko's dismay (P0260). **Support**: she proceeds over a hesitant yes (P0273–0274) | NEW_COUNTEREXAMPLE (bounds the specialist claim) | OPEN (narrowed) | MM7, MM8; B§11 |
| R-39 | Norm-checks "all to Kumiko" (VOX F5, M4) | 019, 022, 033, 054 | none | yes | P0836, P0838, P1039 answer **Kanade**; P0091 answers Midori and the group; only V12 S04 P0135 answers Kumiko | MATERIAL_CORRECTION (addressee) | OPEN (corrected) | MM6; B§13; VR C-19 |
| R-40 | Bluntness is not irony; softness ≠ submission, already in V11 (VOX F5, B9) | 012, 019, 040, 055 | VR V12 l.464 | yes | P0826, P0832–0833, P0578, P0587 → confirmed | INDEPENDENT_CONFIRMATION + ADDED_CONTEXT | STRENGTHEN | B§12; VR C-17 |
| R-41 | No written voice anywhere (VOX F6) | — | none | yes | consistent with my windows | PERSISTENT_LIMITATION (evidence gap) | OPEN | B§12, B§20 |
| R-42 | Thought–speech gap is selective non-disclosure, not masking (VOX F6) | 002, 005, 064 | none | yes | S09 P0027 (本心), P0102–0106 read; S10 P0056 not read | DIRECT_OBSERVATION for S09; transfer is CANDIDATE_POLICY | OPEN | B§11 |
| R-43 | Humor and play inventory and its limits (VOX F8) | 010, 026, 043, 086, 087, 088 | none | yes | P0505–0508, P0383, P0786, P0846 read → confirmed | NEW_EVIDENCE | OPEN | B§14 |
| R-44 | Preference table (VOX F9) | many | V14 reading §26; CS "Ordinary future" | yes | Partly read. Agata row corrected (R-29). Bento, hair, iron and lunch rows are confirmed where read (072) | NEW_EVIDENCE / ADDED_CONTEXT | OPEN | B§14 |
| R-45 | Touch inventory centred on Kumiko (VOX F10, M6, B13) | 016, 040, 041, 042, 044, 050, 055, 088 | BG V12 "tactile ease" | yes | 041, 042, 044, 050, 055 read → confirmed | NEW_EVIDENCE | OPEN (BG STRENGTHEN) | MM8; B§15; BG C-23 |
| R-46 | "Seeks out people practising alone: finds Kanade (S10 P0020)" (VOX F10) | 064 | none | yes | たまたま (P0020) → that instance rejected; the other instances (V11 S04 P0993; V12 S04 P0340; V14 S06 P0065) stand | MATERIAL_CORRECTION | REJECT (instance) | MM8; B§15 |
| R-47 | VR V14 "Standard-Japanese accommodation … S09 confirms" (VOX B5) | 002, 010 | VR V14 bullet 1 | yes | No register or dialect observation in the S09 windows I read; family register at V11 S02 P0185 | REJECTED_INFERENCE (linguistic half only) | REVISE | B§12; VR C-20; E-12 |
| R-48 | Sarcasm passing over her: obliviousness vs bracing (VOX §5) | 031, 043, 064 | none | yes | P0385 (Kumiko undecided); S10 P0043 (Kanade reads bracing) | RIVAL_INTERPRETATION | OPEN | MM9; B§21 |
| R-49 | Shampoo-smell minor conflict (VOX §5) | 042, 048 | none | yes | not read | UNRESOLVED_CONFLICT (low stakes) | OPEN | B§21 |
| R-50 | Story-time placement of V14 S01, S06 and S10 (REL §3.0, BK-01) | 035, 048, 064, 067 | V14 reading §1 map | yes | S06 same day as the Kansai result; S10 frame is October with a recollection inside V12 S04 → confirmed | INDEPENDENT_CONFIRMATION + ADDED_CONTEXT | STRENGTHEN | B§2, B§18 |
| R-51 | Kanade's revision rests on the result, not doctrinal agreement (REL KM-04) | 067 | RS Kanade↔Mayu V14; CS "Agency reclassification" | yes | P0076–0077 → confirmed | ADDED_CONTEXT | STRENGTHEN | B§19; RS C-15 |
| R-52 | Kanade answers for Kumiko in the photo (REL KM-05) | 061 | V12-043 | yes | P0835 → confirmed | ADDED_CONTEXT | STRENGTHEN | B§19; RS C-14 |
| R-53 | Mayu's interior toward Kanade is a gap (REL §6) | 001–006 | none | yes | S09 windows read contain no Kanade | PERSISTENT_LIMITATION | OPEN | B§19, B§21 |
| R-54 | V12 reading l.191 assigns Kanade's replacement claim to Kumiko's notebook (REL correction 1) | 056, 059 | V12 reading l.191 | yes | P0712–0714 is Kumiko's first-person notebook → speaker confirmed | MATERIAL_CORRECTION (speaker) | REVISE | E-14 |
| R-55 | Kanade proposed 黒江先輩 herself (VK item 5) | 012 | CS KANADE@V11 "Maintains Kuroe-senpai" | yes (VK) | P0811 not read by me | ADDED_CONTEXT (Kanade-side) | STRENGTHEN | B§19; RS C-13 |
| R-56 | 黒江先輩はそのままでよろしいのでは？: sincere or brush-off (VK item 21) | 048 | none | yes | P0075–0076 read; Kanade's inner irritation precedes it | RIVAL_INTERPRETATION | OPEN | B§19, B§21 |
| R-57 | S04 lunch is club season, not post-graduation (my check; PSY open check 3) | 072 | CS REINA@V14_POSTGRAD "Photo/Mayu state … S04/P0065-P0069" | n/a (PSY could not place it) | P0009 career session; club practice afterwards → S04 precedes retirement. Its order relative to the V12 S04 group photo is UNRESOLVED | MATERIAL_CORRECTION (state label / chronology) | REVISE | B§18; CS C-08; E-10 |
| R-58 | "Mayu may also continue" (baseline) | 088 | V14 reading l.553; MP "Music beyond institutional competition"; CS "Ordinary future" | n/a (my check) | P0825: she floats it only after Kumiko says she may continue | INCREASED_SPECIFICITY | REVISE | B§16; MP C-28; CS C-05; E-13 |
| R-59 | Kumiko finds Mayu わかりやすい (my check) | 088 | RS V14 "over-read the relationship" | n/a | P0847–0848 → reverses Kumiko's earlier unreadability reports (V11 S03 P0796; V11 S04 P0563) | ADDED_CONTEXT | STRENGTHEN | B§3, B§19; RS C-16 |
| R-60 | New source items from my windows | 012 (P0824), 043 (P0377), 044 (P0454, P0460), 054 (P0133), 055 (P0367, P0377–0380, P0390), 059 (P0713), 066 (P1098), 048 (P0093), 001 (P0004, P0007), 005 (P0106), 064 (P0044), 089 (P0872) | none | n/a | read | NEW_EVIDENCE | OPEN | B§§5–11, 19 |
| R-61 | Mayu is principally a component of Kumiko's development (PSY §7 item 4) | — | Kumiko monograph l.1570; checkpoint §7 Kumiko↔Mayu movement | yes | see §7 below | ANALYTICAL_INFERENCE | — (qualify) | §7; B§3 |
| R-62 | Institutional agency: approves Seira's per-competition auditions; Team Oumae decides; holds no office (PSY; VOX; my check) | 018, 042 | IS V11 item 8 (policy authorship correction) | yes | V11 S03 P0785–0789; V12 S03 P0192–0194 → confirmed | INDEPENDENT_CONFIRMATION | PRESERVE | B§17; IS C-32 |
| R-63 | Knowledge boundary for factional talk (PSY C8) | 028 | IS V12 "Painful legitimacy" (V12 S03 P0814–0856); V11 reading l.211 | yes (PSY) | V11 S04 P0577–0593 not read (specialist-only: Mayu absent). V12 S03 P0814–0856: locator-only name search after A4 shows name hits; presence not checked → limit | PERSISTENT_LIMITATION (V12 presence UNCHECKED) | OPEN | B§17, B§21; IS C-33; E-11 |

## 4. Disagreements between specialists and how the source resolves them

**D-01 Norm-check addressee.**
- VOX says all five norm-checks go to Kumiko. PSY does not address the point.
- The source settles it against VOX. V11 S03 P0836 and P0838, and V11 S04 P1039, answer **Kanade**. V11 S04 P0091 answers Midori and the group. Only V12 S04 P0135 answers Kumiko.
- Kanade is therefore the most frequent trigger (3 of 5). Kanade is also the interlocutor who most directly challenges Mayu's candid statements.
- MM6 is rewritten accordingly.

**D-02 Agata invitation.**
- VOX files the outing as an opportunity because "Kumiko had a prior plan". PSY reads Mayu yielding at the first refusal.
- The source: Kumiko's 先約 is a lie (V11 S04 P0263). Mayu accepts the stated reason (P0265) without testing it.
- PSY's reading stands. VOX's inhibitor "the other's prior plan" is restated as "the other's stated reason, true or not".

**D-03 V14 S10 corridor.**
- PSY: Mayu "practises alone in a corridor after the result". VOX: she "finds Kanade".
- The source contradicts both. Kanade is the one practising; Mayu passes by chance (たまたま) carrying her euphonium (P0020–0021).
- Neither "solitary post-loss practice" nor "seeking out Kanade" may be cited from this occurrence.

**D-04 Reading unease.**
- VOX M1 lists "does not read the other's unease" as a characteristic error. PSY lists a blind spot for a peer's unease (Tsubame).
- The source bounds both. She reads overt dismay and checks it (V11 S04 P0260). She proceeds over a mild, hesitant yes (P0273–0274). Tsubame's unease is reported only through Kumiko (V12 S02 P0551).
- Kept as: she registers clear negative signals, but takes an affirmative or a stated reason at face value even when hesitation shows.

**D-05 Offer count.**
- PSY counts 8, with 7 of 8 directed at Kumiko. VOX counts 7 offers plus the seat offer.
- These are the same eight occurrences. All eight occur with Kumiko present. In the two V11 occurrences Kanade intervenes. No count conflict remains.

**D-06 Whether refusal inhibits offers.**
- VOX lists "Kumiko's explicit refusal" as an inhibitor. PSY says refusals and the prohibition do not inhibit.
- The source supports both readings at different scopes. A refusal ends the offer **in the moment** (VOX's own behavior row: "accepts the refusal in the moment and comes back to it later"). It does not prevent later offers: P0524 is followed by P0770, V12 S04 P0130 and P0350.
- Recorded as an in-scene inhibitor that does not hold across scenes.

**D-07 Moving.**
- PSY says she claims only that she does not dislike moving. VOX records "does not dislike moving, against her aunt's pity".
- Both understate the source. She also names pleasures of moving (楽しいことも多い; new acquaintances make her happy, P0563–0565).
- Rival readings kept: compartmentalized truth (moving has real pleasures; the lapses hurt) vs a defended self-narrative. The counter-evidence is V11 S02 P0821, S09 P0005–0006 and P0107–0108.

**D-08 Post-retirement playing.**
- PSY records an UNRESOLVED_CONFLICT between her self-reported decline (P0459) and Kumiko's hearing of a stable, brilliant tone (P0585).
- The source allows a compatible reading: her measure is her own former standard; Kumiko's is a listener's impression; and the volume records a general decay after the break (V14 reading l.563).
- Kept as rival readings, not a contradiction.

**D-09 Hashimoto attribution.**
- PSY says both the V14 reading and the music ledger credit Hashimoto with あうんの呼吸.
- The baseline check shows only the V14 reading does (l.527). The music ledger credits Hashimoto with 遠慮がち / よそよそしい, which is correct (P0783).
- The erratum targets the reading only.

**D-10 Sarcasm.**
- Kumiko is undecided between maturity and not thinking (V12 S03 P0385). Kanade reads bracing (V14 S10 P0043). VOX keeps the rival.
- The source cannot decide: no Mayu interior exists for these moments. Kept UNRESOLVED.

**D-11 Story time of V14 S04.**
- PSY could not place the lunch photo refusal.
- The source places it in the club season of Kumiko's third year: a career session precedes it and practice follows it (P0009). Its order relative to the V12 S04 group photo remains UNRESOLVED.

**D-12 Sincerity vs pressure.**
- Kanade reads the offers as 下手に出てる, 宇宙人 and later 強欲. Kumiko reads 頑固. S09 narration confirms sincerity in the childhood analogue (本心, P0027).
- PSY and VOX both hold "sincere, with pressuring effects". The source supports this. Intent to pressure: UNSUPPORTED. Awareness of the effect: UNRESOLVED.

## 5. Baseline errors in frozen artifacts (erratum candidates)

Frozen readings and the checkpoint are not edited. Each candidate is routed to a mutable home:
- the six ledgers, via the companion change set C-n;
- the monograph's §22 locator notes;
- the erratum home the acceptance tranche designates for frozen readings. No erratum register was among my inputs.

| E | Frozen artifact and claim | Error type | Source finding | Routed to |
|---|---|---|---|---|
| E-01 | V11 reading claims V11-050, 055, 057, 059, 060, 061, 062, 068, 142, 155, 156 cite `S03/P0192-P0270` for the quit talk, withdrawal offers, survival narrative, register and so on | Wrong locator | That range is gym clothes, marching, a first-name request and seating preference. The quit talk is V11 S03 P0829–0841. The offers are V11 S04 P0083–0101 and P0558–0568. Register is V11 S02 P0183–0197 | B§22; erratum home; BG C-21 (for the shared pattern) |
| E-02 | V11-063, 064, 065, 068 cite `S04/P0130-P0210` for photography | Wrong locator | Career talk and other material. Photography is at V11 S04 P0483–0520 | B§22; BG C-21 (mutable copy at BG l.319); erratum home |
| E-03 | V11-069, 071, 072 cite `S03/P0350-P0420` for the secret song | Wrong locator | The scene is V11 S04 P0993–1022. My read of the cited range: not read; two finders inspected it and found no Mayu | B§22; erratum home |
| E-04 | V12-025 "enjoys repeated moves rather than merely enduring them" (STRENGTHEN) | Self-report converted to fact; counter-evidence unretained | P0563–0565 are her own words. V11 S02 P0821; V14 S09 P0005–0006, P0107–0108 | CS C-02; erratum home |
| E-05 | V12-041 and V12-048; V12 reading l.390 table; checkpoint §5 "accepts full participation when Kitauji explicitly chooses that norm" | Source-class and causal overstatement | The speech is a personal plea (P0808). Mayu's response is not shown (P0804). Her participation predates and does not depend on the speech. Her national-audition effort is SA (P0848, P0851, P0873) plus her later self-report (V14 S10 P0046–0048) | CS C-02; IS C-31; erratum home |
| E-06 | Checkpoint frozen rule "default to **harm reduction by self-limitation**" | Under-specified in the competitive domain | In competition the observed default is a self-limitation **offer** routed to the affected person, never enacted. Enacted self-limitation appears outside competition (photos, souvenirs, childhood) | CS C-01; B§7 MM1, B§23; erratum note (frozen text unedited) |
| E-07 | V14 reading §13 l.368: Kanade "then asks Mayu how serious she had been" | Chronology | Asked after the national audition result and before nationals, recollected in S10 (P0019–0020). Not a post-gold rationalization | CS C-04; B§18; erratum home |
| E-08 | V14 reading l.527: Hashimoto says they need something closer to `あうんの呼吸` | Speaker / agency attribution | Mayu proposes あうんの呼吸 (P0786); Hashimoto adopts it (P0788). His own diagnosis is 遠慮がち / よそよそしい (P0783) | MP C-27; erratum home |
| E-09 | V14 reading §12.3 l.348: "other people's stated comfort rules as moral instructions" | Overgeneralization | Kumiko's explicit prohibition (V12 S03 P0524) is followed by further offers. The S09 adoption is filtered through her own principle (P0106) | CS C-07; erratum home |
| E-10 | (Mutable.) Character-state ledger `REINA@V14_POSTGRAD`: "Photo/Mayu state … S04/P0065-P0069" | State label / chronology | V14 S04 is a club-season lunch: a career session at P0009, practice afterwards | CS C-08 |
| E-11 | V11 reading l.211: self-removal "also protects Mayu from becoming the hated outsider" | Inference stated as fact | Mayu is absent from the overheard first-years' talk (V11 S04 P0577–0593, specialist-inspected). The not-to-be-disliked value is later and dated (V14 S09 P0008–0010) | B§21 (HYPOTHESIS); erratum home |
| E-12 | (Mutable.) Voice ledger V14: "Standard-Japanese accommodation … S09 confirms" | Inference beyond source | S09 has no register observation. The family register is stated at V11 S02 P0185. The behavioral half (self-modification predates Kitauji) stands | VR C-20 |
| E-13 | V14 reading l.553 "Mayu also says she may continue euphonium"; MP "Mayu may also continue"; CS "Ordinary future … may continue euphonium" | Order and initiative lost | She floats it only after Kumiko does (P0825) | MP C-28; CS C-05; erratum home |
| E-14 | V12 reading l.191: Kanade's explicit replacement claim cited to V12 S04 P0711–P0715 | Speaker / locator (REL finding) | P0712–0714 is Kumiko's first-person notebook. The relationship ledger's own use of that range is correct | erratum home |

Also noted, not an erratum:
- The method document's V1 note that controlled standard Japanese fits a "socially adaptive" character (l.52) is a governing-method file. It is recorded as a RIVAL_INTERPRETATION in VR C-17, not edited.
- The V11 locator index lists V11 S02 P0821 as a verbatim cue row. The Seira-stay evidence is therefore integration at index level, not unretained source.

### 5.1 Named-subject and attribution check (handoff §15.6)

**Sampled.** Baseline: the Mayu sections of the V11, V12 and V14 readings, the six ledgers' Mayu entries, and checkpoint §5. My own monograph draft: §3, §7, §13, §19 and §23.

| Finding | Class | Disposition |
|---|---|---|
| あうんの呼吸 assigned to Hashimoto (V14 reading l.527) | INCORRECT_IDENTITY_OR_ATTRIBUTION | E-08 |
| Kanade's replacement claim assigned to Kumiko's notebook locator (V12 reading l.191) | INCORRECT_IDENTITY_OR_ATTRIBUTION | E-14 |
| VOX's norm-check addressee "Kumiko" | INCORRECT_IDENTITY_OR_ATTRIBUTION (specialist) | R-39; MM6 |
| VOX's "finds Kanade" and PSY's "practises alone" at S10 P0020 | INCORRECT_IDENTITY_OR_ATTRIBUTION (specialist) | R-10, R-46 |
| 「私もうれしいよ」 at V12 S04 P1098, no speaker tag | AMBIGUOUS_REFERENT | Monograph treats it as probably Mayu; not load-bearing |
| "the soli holder" and "the president" used for Kumiko in my mechanisms | JUSTIFIED_ROLE_REFERENCE | Kept where the role is the trigger; Kumiko is named at first use |
| Mayu's knowledge of the first-years' and second-years' factional talk | KNOWLEDGE_BOUNDARY_REQUIRED | Monograph states she is not shown to know |
| Baseline "Mayu" described as an "Asuka echo" (V11-069) | JUSTIFIED_ROLE_REFERENCE in Kumiko's focalization | Monograph keeps it as Kumiko's perception, not Mayu's trait |

## 6. Qualification recommendation (initiation §5.5.1)

**Outcome: `QUALIFIED_PENDING`.** Evidence supports a monograph, and production is required. My draft is the candidate. It is unaccepted and unvalidated, so `COMPLETE_AT_BOUNDARY` is not available.

**Project-local tier: B** (strong description, partial simulation capacity). This is not a global grade.

**Deciding evidence (differentiated portrait test).**
1. **Convergent evidence** across three volumes and six focalizers: Kumiko, Kanade, Reina, Mirei, Shuuichi, and Mayu herself in S09. Three further characters report on her inside Kumiko-focalized scenes: Midori, Ririka by hearsay, and Asuka via Kumiko. The same policies recur from V11 S02 to V14 S14: permission questions, offers that are never enacted, the refusal template, behind-the-camera conduct, and candid evaluations without irony.
2. **Directed variation.** She behaves differently toward:
   - Kumiko: touch, offers, the 本音 contest;
   - Kanade: literal reception of irony, norm-checks, a sought-for liking;
   - juniors: concrete comfort and softened task imperatives;
   - boys: 君 and romantic indifference;
   - adults: polite form;
   - her childhood group: capitulation.
3. **Counterexamples that rule out a generic "gentle, self-effacing" sketch:**
   - persistence against an explicit prohibition;
   - plain-worded aesthetic judgments;
   - full competition while offering to yield;
   - the stair-landing reversal;
   - Kanade's and Kumiko's adverse readings.
4. **One focalized section** with dated interior history (S09), which makes the self-adjustment and friendship-lapse material REVEALED_NOT_NEW rather than invented.

**Why not Tier A.** The method requires distinguishing ordinary, stressed, intimate, competitive and institutional behavior "where applicable".
- Competitive and ordinary behavior are well attested.
- Intimate behavior is attested only from outside.
- Stressed behavior at Kitauji is thin and exterior: the bath, Kumiko's anger, the stair landing, Kanade's interrogation. Interior stress exists only at age 12.
- Institutional agency is thin: she holds no office, supplies information, and takes peer-assigned roles.

One could argue that institutional agency is "not applicable". I do not rely on that, because the stressed-state gap alone limits simulation of Mayu under pressure at Kitauji.

**Rival tier judgment (S-RC, optional input under A2).**
- The census triages Mayu as FULL_MODEL (≈ Tier A, scoped to V11–V14). Its deciding evidence is density (668 paragraphs), three non-self focalizers, and one focal section.
- By its own statement (l.151, l.644), this is an eligibility judgment from focal access and distribution, made without source-reading her decisive scenes. Its tier definitions are its own, not §5.5.1.
- I agree that Mayu is eligible. I differ on the tier for the reason above: dense multi-focalizer observation exists, but no Kitauji interior, and stressed behavior at Kitauji is exterior and thin.
- The difference does not affect the outcome (`QUALIFIED_PENDING`). The acceptance review should settle the tier.

**Largest gaps:**
- no Kitauji interior (every V11–V12 inner state is inferred through Kumiko, who repeatedly says she cannot read her);
- no adult or post-university state;
- no family dialogue on page;
- no written voice;
- no speech to teachers beyond roll-call;
- her appraisal of Kanade;
- the cause of her photo aversion;
- what ended the offers;
- her interior during the stair landing and after Kumiko's anger.

**Next review trigger:**
- the acceptance review of this draft (self-containment and fidelity, separately), and the sealed-probe results this run holds;
- reassess (`REASSESS_AFTER_REVISION`) if a probe or reviewer finds a load-bearing mechanism wrong (especially MM1, MM3 or MM4);
- reassess if any new authorized source adds Mayu-focalized Kitauji material or an adult state.

The planned home `04 Character Modeling/HIBIKE_CHARACTER_QUALIFICATION_REGISTER.md` does not yet exist. This recommendation should be recorded there when it is created.

## 7. Was Mayu treated principally as a component of another character's development?

**Verdict: QUALIFY.** The answer is "no" at the reading and ledger level and "largely yes" at the synthesis level. Within V11–V12, retention bias follows Kumiko's and Kanade's arcs.

**Not principally, at the reading and ledger level.**
- The readings give Mayu autonomous sections (the V11 "Mayu @ V11" section, V12 §5, V14 §12–§13).
- The character-state ledger gives her three state entries.
- The V14 layer is genuinely Mayu-centred: S09 genealogy, S06 motive, S10 revision.
- PSY's comparison and my own check agree on this.

**Selected for other arcs, in V11–V12.**
- What is retained is what bears on Kumiko's fairness arc and Kanade's merit arc: the withdrawal offers, the seat offer, the stair landing, the group photo.
- Autonomous material inside the same Kumiko-focalized scenes went unretained:
  - the Seira-stay request (index-level only);
  - the A-membership wish;
  - the Seira 正解 criterion;
  - the V11 correction request;
  - the explicit-criteria preference;
  - the hug wish and 憧れ;
  - the Tokyo plan;
  - the address system.
- The locator errors cluster in Mayu-centred scenes (the quit talk, photography, the song). That pattern suggests these scenes were cited from memory of Kumiko's narrative rather than located as Mayu's.

**Yes, at the synthesis level.**
- No Mayu monograph exists.
- Her only character-level synthesis sits inside Kumiko's monograph, where she is "a stress test of Kumiko's fairness" (l.1570).
- The checkpoint's Kumiko↔Mayu movement ("total-place threat → … co-belonging") is written from Kumiko's side.
- Several changes the baseline books as dyadic development are other characters re-reading a largely stable Mayu:
  - Kanade's revision at V14 S10, which rests on the result (P0076–0077);
  - Kumiko's realization that she had over-read Mayu and now finds her わかりやすい (V14 S14 P0847–0848);
  - Reina's "she was better" (V12 S04 P0477).

**Source-imposed component.** Every V11–V12 scene is Kumiko-focalized. Part of the Kumiko frame is therefore the text's, not the baseline's. The baseline is responsible for what it dropped from those scenes, not for the focalization itself.

**Consequence for the monograph.** Mayu's policies are modeled as hers, with recipient conditioning, and are present from V11 S02 to V14 S14. "Development" is reserved for the few story-time changes:
- the offers stop;
- photo inclusion becomes conditional;
- Kanade re-authors the dyad;
- post-retirement mundane closeness with Kumiko, and a decline she reports herself.

Other characters' re-readings are recorded as their development, not hers.

## Revision 0.2 (2026-12-06)

This section was appended after three independent reviews of the v0.1 drafts. The sections above are left as they stood at v0.1 (preserved copy: `INT-MAYU_RECONCILIATION_v0.1_REVIEWED.md`). Where this section conflicts with them, this section governs for v0.2.

### R0.2-1 Receipt additions

**Instruction.** The coordinator's revision-round message for run HIBIKE-MACRP-2026-12-A.

**Inputs read and hash-verified** (SHA-256, all matching the message):
- `packets/REVISION_ROUND.md` 6a7ed202df8eef1198bd849d45f1691c641418ccec7b9057cc92edb7fe4cdf9c
- `packets/AMENDMENT_A3.md` f9b76c8a2267a8d80079a9f47c710012da460bcb9b84d7e63f88f1f26a12f642
- `packets/AMENDMENT_A4.md` f4c38a14cb5e236693e550ec2b47ee1f2ae88b06f63c32d82a781808f9514fb8
- `findings/REV-F-MAYU.md` f958a7caf4522f218065dfbc80979d65253135bb1fe9ad1db1d2b9510d5f6903
- `findings/REV-X-MAYU.md` 17dbc48391a3c7ef10dba485a39ff30b24648e59cfb9d3dfc6f8ba87835ac27e
- `findings/REV-S-MAYU.md` bdd2ddb2d3401867432db657f31a547b32afd1fae44ea94578e5dca844572c12

The message lists RF-01 to RF-08 and RX-01 to RX-10. The files contain RF-01 to RF-10 (RF-10 with sub-items a to j) and RX-01 to RX-14. I addressed every item in the files.

**Preserved copies** (byte-for-byte; hashes checked after copying):
- `HIBIKE_MAYU_CHARACTER_MONOGRAPH_v0.1_REVIEWED.md` 8676bf403439da3769b377e5549f8a8bb49397b3becf1a0bd28b2ef1c037332e (the reviewed draft named in the message)
- `INT-MAYU_RECONCILIATION_v0.1_REVIEWED.md` 0ec3054cc69e6f694520d560939ef2addd7d6bdccfb9954c448691ad838bf862
- `INT-MAYU_LEDGER_CHANGES_v0.1_REVIEWED.md` 1b28afc2b7bf159d20e57d9c2782d1561e596c98d123c8dee4df1d24eb69e09a

**Other inputs consulted in this round** (all read-only and previously authorized): the baseline institutional ledger (V11 section) and character-state ledger block headers, for the Orientation; the S-VOX-MAYU address table (lines 180–192) and phone note (line 466). Nothing was edited.

**Source reading in this round (A4).** I read only located paragraphs with narrow context, using my own script in `_scratch/INT-MAYU/`, which logs each range (37 ranges in `read_log.jsonl`, phase `rev02`).
- **New paragraphs:** V11 S03 P0775–0778; V11 S04 P0102–0110, P0315–0321; V12 S03 P0848–0849; V12 S04 P1086–1087.
- **Re-reads** (already counted):
  - V11 S02 P0819–0823.
  - V11 S04 P0087–0101, P0560–0564, P0770–0772, P0993–0995, P1011–1019, P1038–1041.
  - V12 S02 P0585–0589.
  - V12 S03 P0166–0172, P0186–0191, P0195–0196, P0450–0456, P0520–0524, P0845–0847.
  - V12 S04 P0128–0131, P0133, P0137–0138, P0348–0355, P0365–0369, P0384–0390, P0826–0837, P1088–1094.
  - V14 S04 P0062–0069; V14 S09 P0007, P0102–0107; V14 S10 P0030–0034, P0046–0049, P0061–0062, P0068–0080; V14 S14 P0783–0788.
- **Locator-only searches** (no paragraph text read beyond the hit line): 合宿 in V12 S03–S04 and V14 S06.
- **Coverage after this round:** V11 251 of 3495 paragraphs (7.18%); V12 327 of 3315 (9.86%); V14 218 of 2166 (10.1%). I read no new V14 paragraph in this round, because V14 had reached the bound.

**A3 statement.**
- In this round I used only my own folder `_scratch/INT-MAYU/`: `show.py`, `read_log.jsonl`, and text files I wrote to stage long appended sections (`part4.md` to `part7.md`).
- I did not list, open, read or run anything in the shared session scratchpad in this round. I did not open another participant's folder.
- After context compactions the runtime automatically re-displays recently used files. After the latest compaction it re-displayed my own `_scratch/INT-MAYU/show.py`. The automatic re-display of the shared copy, disclosed in the v0.1 Receipt, was not an action of mine, and I did not use it.

**Other boundaries.** I did not open `coordinator/` or `probes_custody/`, the web, or git. No model or AI system is named in any draft. Generated text is not used as evidence. No adaptation evidence was used.

### R0.2-2 Rows changed by the reviews

| Row | v0.1 position | v0.2 change | Review items |
|---|---|---|---|
| R-03 | Offers "routed to the affected person and never enacted" | Offers are voiced to the affected person, to the group (V11 S04 P0087–0091) and to a friend (V12 S03 P0843, RP; V12 S04 P0369). Three separate statements replace "offer, don't act": observed, no unilateral withdrawal or approach to Taki; evidence gap, no offer was ever accepted; evidence cannot tell, disposition vs compliance with the merit norm put to her (V11 S04 P0102–0106, P0564–0568; V12 S04 P0384–0386). Disposition STRENGTHEN kept for the observed pattern; its framing is REVISED | RF-03, RX-02, RX-03 |
| R-04 | "Kanade answers or closes the topic" in V11 S04 P0083–0101 | Wrong for offer 1: Hazuki and Midori react, and Kumiko follows up at P0098–0106. Count: eight offers, all in Kumiko's presence; seven addressed to her, six of them about the soli. Not counted: V12 S03 P0441 and V12 S04 P0390. 申し訳ない (V11 S04 P0562) belongs to offer 2 | RF-03, RS-07 |
| R-07 | "Drops at once" on self-benefiting asks | Bounded: on low-stakes curiosity she asks gentle follow-ups first (V11 S04 P1013, P1015) and then leaves (P1019). Self-exclusion refusals each yield to a single override (V12 S04 P0830; V14 S04 P0066; V14 S14 P0872) | RF-06 |
| R-09 | Aversion persists after the group photo (P1092); absent from wall photos (P0133) | P0133 removed: the wall photos predate her transfer, so her absence is structural. P1092 is the print of the same photo (OCC-061), not a later occurrence. Persistence after it: [G]. The print's identity is probable [D] (V12 S04 P1072–1085 unread). The photo is now named Kaho's three-person photo; once included she leans toward Kumiko (P0837) | RF-04, OI-01 |
| R-11 | "P0821 confirmed" (a request to finish at Seira) | P0821 is a request to stay at one school until graduation. The Seira wish is separate: she would really have liked three years there, and Kumiko hears resignation (P0822). "PSY understates" stands | RF-02 |
| R-13 | あうんの呼吸 is Mayu's proposal | Hashimoto's idea, Mayu's wording. He asks for a closer rapport (ツーカー感, P0783) and gropes for a term (P0785); she supplies the idiom (P0786); he adopts it (P0788). The correction of the baseline is narrowed to the wording | RF-08 |
| R-22 | Kumiko recognizes the technique as her own (P0195) | 意図的に (V12 S03 P0169) modifies the lip-pursing, not a lowered gaze. The recognition (P0195–0196) is [D], inferred from 覚えがある and a self-mocking smile | RF-10f |
| R-46 | Instances V11 S04 P0993, V12 S04 P0340 and V14 S06 P0065 stand | Only V12 S04 P0340 stands as seeking out. V11 S04 P0993–0995: drawn by the sound while looking for a practice spot. V14 S06: she joins Kanade on a walk, and only Kanade suspects she came looking ([C]; P0057–0069 reviewer-inspected, not re-read). Disposition REJECT extended to both | RF-05, RX-06 |
| R-57 | S04 is club season | Unchanged, and added: the embarrassment and the wish that Kumiko not see the photo (V14 S04 P0068–0069) are Reina's own. Mayu refuses firmly, is overridden by Midori, and wears a calm smile (P0066–0068) | RF-01 |
| R-63 | V12 S03 P0814–0856 presence unchecked | V12 S03 P0834–0850: Mayu is absent (reviewer-verified; I read P0845–0849). Midori's transfer-student remark (P0845), Hazuki's 遠慮しすぎ (P0846) and Kumiko's 遠慮ぐせ (P0849) are [C]. P0814–0833 remains unchecked (limit) | RX-13 |

**Register entries changed.**
- **OCC-MAYU-012:** "had asked to finish at Seira (P0821)" becomes "asked to stay at one school until graduation (P0821); would really have liked three years at Seira (P0822)". RF-02.
- **OCC-MAYU-018:** P0775–0778 now read; the chair warning is about Hazuki's chair (hers). RX-08.
- **OCC-MAYU-022:** span extended to P0083–0110; P0102–0110 read in this round (Kumiko cites Reina's aim of competing with the best members). RX-01.
- **OCC-MAYU-066:** P1086–1087 now read. Kaho holds out the print (P1091–1093) and Mayu then comments. This settles the reviewers' disagreement over who hands it over by the source, not by majority. RF-04.
- **OCC-MAYU-072:** the Mayu attributions of embarrassment and the wish are deleted (Reina's, P0068–0069). Mayu wears a calm smile (P0068). "Makes her own bento" becomes "brings a bento and tries to make it herself as far as she can (P0012–0014)". RF-01, RF-10g.
- **New OCC-MAYU-092:** V11 S04 P0315–0321 (author read). Festival plan with Tsubame; defers to her on joining the low brass. RF-10h.
- **New OCC-MAYU-093:** V12 S03 P0834–0850 (read P0845–0849; the rest reviewer-inspected). Third-years discuss her; Mayu absent. RX-13.

**Disagreement and erratum entries changed.**
- **D-07 Moving:** the Seira wording is corrected as for OCC-012. The resolution is unchanged: compartmentalization is better supported, [G]. RF-02.
- **E-08:** narrowed. The baseline is right that the closer-rapport idea is Hashimoto's; only the word あうんの呼吸 is Mayu's. RF-08.
- **E-10:** restated. The subject of the baseline `REINA@V14_POSTGRAD` bullet (Reina's embarrassment and wish) is correct. Only its state label is wrong: V14 S04 is club season, not post-graduation. RF-01.

### R0.2-3 New rows

| Row | Claim | Evidence | Evidence class | Disposition | Review items |
|---|---|---|---|---|---|
| R-64 | The merit norm was put to her before Kyoto and before the national audition; v0.1's "without any such norm" is withdrawn | V11 S04 P0102–0106; V12 S04 P0384–0386; her response to the later speech not shown (P0804) | [A] | REVISE (my own v0.1) | RX-01, RS-11 |
| R-65 | Stated group-climate motive for withdrawing | V12 S04 P0369 | [B] | NEW_EVIDENCE; STRENGTHEN | RX-03 |
| R-66 | Kanade's 強欲 is a sincerity-compatible rival to the self-sacrifice framing, ending in repair | V14 S10 P0068–0070, P0076–0077 | [C] | RIVAL_INTERPRETATION kept open | RX-04, RS-02 |
| R-67 | Positional rival: a transfer student's constraint vs personality | V12 S03 P0845; V12 S04 P0354–0355, with her rebuttal at P0365–0369; V14 S09 P0097 (reviewer-inspected) | [C]/[B] | Contested, not refuted; failure mode "role mistaken for personality" | RX-05 |
| R-68 | Grade-6 self-fault search and waiting precede the no-fault conclusion; MM3's disconfirmer names an observable; MM11 is an observed pattern only | V14 S09 P0023 (reviewer-inspected), P0024–0027 | [A] | REVISE | RX-09 |
| R-69 | Seira is a girls' school; practised transfer-student conduct; Kitauji days enjoyable. The Kitauji interior gap is narrowed to "no scene-level interior" | V14 S09 P0097 (reviewer-inspected); P0107 | [A] | NEW_EVIDENCE | RX-12 |
| R-70 | Hazuki is a girl; Mayu calls her 葉月ちゃん; Hazuki calls her bare 真由 | V12 S03 P0848; V11 S03 P0777; V11 S04 P0092–0094 | [A] | CORRECTION of my own v0.1 | RX-08, RF-10a, OI-03 |
| R-71 | Unattributed drawings on the back of the print are the only possible inscription by Mayu, pending attribution | V12 S04 P1094 | [G] | OPEN | OI-05 |
| R-72 | Once Kumiko asks in her own name for a full contest, no further offers that club season; cause [G]; other recipients and accepted offers stay abstentions | V12 S04 P0384–0395; no later offer within name hits | [A] for the absence | Bounded prediction | RX-10, RS-13 |
| R-73 | Kanade's recoil on the camp night was concealed and is not Mayu's error | V14 S06 P0060, P0063 (reviewer-inspected) | [C] | REJECT (v0.1 error entry) | RX-07 |
| R-74 | V11 S04 P1041 is a conduct correction addressed to Kanade, following P1039 | V11 S04 P1038–1041 | [A] | REVISE (wording in §16 and §18) | RF-07, RS-09 |
| R-75 | In `MAYU@V12_NATIONAL_A` she hears only Kanade's demand; "for Kumiko's sake" is Kanade's unspoken thought | V14 S10 P0061–0062 | [A] | REVISE (knowledge column) | RF-09 |
| R-76 | The P1215 hearsay has an unnamed source; Ririka adds a comment. Asuka's theory is spoken on page in Kumiko's account | V12 S04 P1212–1216; P0605–0620 | [A] | Attribution corrected | RX-14 |

### R0.2-4 Limits carried forward

- Reviewer-cited V14 paragraphs were not re-read, because V14 is at the bound: V14 S09 P0013, P0023, P0090, P0097; V14 S06 P0057–0065; V14 S14 P0840; V14 S03 P0018.
- V12 S03 P0834 and P1139–1141, and V12 S04 P0319, were not re-read.
- The identity of the V12 S04 P1092 print is probable; V12 S04 P1072–1085 was not read.
- Whether V12 S04 contains a second camp is not established.
- Mayu's presence in V12 S03 P0814–0833 is unchecked beyond a name search.
- The §6 qualification recommendation is not changed. The revisions correct framing and evidence but remove no load-bearing mechanism; reviewers may reassess.
