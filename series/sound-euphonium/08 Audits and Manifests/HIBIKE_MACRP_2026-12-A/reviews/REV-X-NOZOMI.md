---
title: "REV-X-NOZOMI — Adversarial and name-and-reference review of the Kasaki Nozomi monograph draft"
artifact_id: REV-X-NOZOMI
artifact_type: macrp_adversarial_review
run_id: HIBIKE-MACRP-2026-12-A
participant_role: "Reviewer B — adversarial and name-and-reference (MACRP protocol §10.1; handoff contract §15.6)"
subjects: [Kasaki Nozomi]
reviewed_artifact:
  path: "<working plane>/drafts/NOZOMI/HIBIKE_NOZOMI_CHARACTER_MONOGRAPH.md"
  sha256: 37012dfedecc94380d815e3f7d19ac7593e30510b406f2e4ab93163f0fb1686c
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
---

# REV-X-NOZOMI — Adversarial and name-and-reference review of the Kasaki Nozomi monograph draft

Conventions.
- Locators: `HIBIKE-VXX / SNN / P####`; in tables `V09/S04/P0840` abbreviates it.
- "The draft" is the reviewed monograph. "The register" is `INT-NOZOMI_RECONCILIATION.md`. OCC numbers are the draft's.
- Statuses follow COMMON_PACKET §3: [A] direct observation; [B] self-report; [C] another character's perception; [D] inference; HYP; [G] unresolved.
- Japanese cues are kept to about 20 characters. Everything here is review analysis, not literary evidence.

---

## 1. Receipt

**Role.** REV-X-NOZOMI, Reviewer B (adversarial and name-and-reference), run HIBIKE-MACRP-2026-12-A. I did not write the draft.

**Context separation.** Independent subagent context. The principal's message gave the packet paths and hashes and no diagnosis of the draft.

**Hash checks (all matched before work began).**
- `packets/COMMON_PACKET_W2.md` 40eb9593…70c1; `packets/COMMON_PACKET.md` 52dc497c…b31b; `packets/AMENDMENT_A3.md` f9b76c8a…f642; `packets/AMENDMENT_A4.md` f4c38a14…4fb8; `packets/REV-X-NOZOMI.md` 9646f571…be98256.
- Draft 37012dfe…686c (matches the brief).
- Companions (computed, no reference value given): reconciliation 96f461ae…5211; ledger changes 702caeea…d68a.

**Packets and briefs read.**
- In full: COMMON_PACKET_W2, COMMON_PACKET, AMENDMENT_A3, AMENDMENT_A4, REV-X-NOZOMI.
- `packets/AMENDMENT_A1.md` in full, because W2 says it applies; no reference hash was given to me (computed da9f892a…bf08).
- `packets/REV-F-NOZOMI.md` in full, only because my brief says "paths as for Reviewer A" and "front matter as for Reviewer A". A grep for "Reviewer A|Role:" over REV-F-NOZOMI and REV-S-NOZOMI displayed one role line of REV-S-NOZOMI. I saw the file names in `packets/` (directory listing). Nothing else in `packets/` was opened.

**Governance read (read-only).**
- MACRP protocol §7–§10 (lines 289–486, which include §10.2–§10.4).
- Generic method §14–§19, and in the same window §20–§22 and Part VII failure modes (lines 244–327).
- Handoff contract §15 in full (lines 198–250), including §15.6.
- Heading lists of these three files.

**Draft and companions.**
- Draft: read in full.
- Reconciliation record: read in full.
- Ledger-change file: heading list, a grep for contested terms, and lines 139–160 (CS-04), 317–331 (RS-02), 370–384 (VR-01).

**Baseline artifacts.** None opened. No baseline comparison in this record rests on my own reading of the baseline.

**Findings, other drafts, coordinator, probes.**
- No file under `findings/` opened. This file is my only write there.
- No other draft opened. I listed only `drafts/NOZOMI/`.
- `coordinator/` and `probes_custody/` never opened. No probe material seen.
- No web, no git.

**Scratch isolation (A3).**
- (a) I never listed the runtime's shared session scratchpad or any of its subfolders.
- (b) I opened, read or ran no file there: no `draw.py`, nothing in any `pd3` folder.
- My helpers live only in `_scratch/REV-X-NOZOMI/`: `view.py` (logging viewer that refuses windows over 12 paragraphs), `loc.py` (locate-only search printing the locator and ±12 characters), `fpcount.py` (counts only), and `readlog.jsonl`.
- When creating my folder I listed `_scratch/` once (`ls | head`). That showed other participants' folder names (COV, CUSTODIAN, INT-AZUSA … INT-YUUKO). I opened none of them.

**Source ranges actually read (A4 bound; from `readlog.jsonl`; 360 paragraphs in total).**

| Volume | Read / total | Ranges |
|---|---|---|
| V02 | 49 / 2645 (1.9%) | S02 P0544–P0551, P0732–P0740; S03 P0157–P0168, P0178–P0186; S04 P0379–P0389 |
| V03 | 16 / 3073 (0.5%) | S03 P0121–P0130; S04 P0295–P0300 |
| V04 | 5 / 2186 (0.2%) | S10 P0041–P0045 |
| V07 | 10 / 1658 (0.6%) | S02 P0183–P0192 |
| V08 | 39 / 3308 (1.2%) | S01 P0003–P0013; S02 P0299–P0304; S04 P0488–P0498, P0556–P0566 |
| V09 | 119 / 3213 (3.7%) | S01 P0006–P0016; S02 P0112–P0122; S03 P0646–P0656, P0670–P0681; S04 P0368–P0379, P0474–P0484, P0800–P0806, P0807–P0816, P0817–P0827, P0832–P0842, P1246–P1257 |
| V10 | 53 / 2366 (2.2%) | S01 P0033–P0043, P0078–P0088 (P0077 also displayed); S12 P0637–P0647, P0692–P0699; S13 P0062–P0072 |
| V11 | 5 / 3495 (0.1%) | S03 P0689–P0693 |
| V12 | 11 / 3315 (0.3%) | S02 P0681–P0691 |
| V13 | 44 / 2760 (1.6%) | S02 P0862–P0871; S03 P0290–P0297, P0564–P0574, P0709–P0715; S06 P0068–P0075 |
| V14 | 9 / 2166 (0.4%) | S07 P0080–P0088 |

- Each window is a located paragraph with about five paragraphs either side. Five windows span 12 paragraphs (located paragraph plus 5 and 6): V09/S04 P0368–P0379 and P1246–P1257, V09/S03 P0670–P0681, V02/S03 P0157–P0168, and V10/S01 P0077–P0088, of which only P0077–P0078 were displayed. No longer window was opened.
- The viewer refused two attempted 13- and 14-paragraph windows, which were narrowed before anything was displayed.

**Locate-only displays** (locator plus ±12 characters, not read in full):
- name hits for 希美/傘木 in V03, V04, V07, V11, V12/S03–S04, V10/S13, V09/S02, V09/S05, uncited V10/S12, and the V13 stretches S02 P0760–P0870 and S04 P0295–P0470;
- V02 hits for 許可 and Taki proximity;
- V13/S03 hits for 恋/諦め;
- a Yuuko-praise pattern in V10, V13 and V14;
- わたし hits in V03, V04, V13 and V14.

**Counts only:** 希美/傘木 hits per volume and section; quoted わたし per volume; paragraph counts of the four Nozomi-focal sections.

**Order.** For every decisive passage I read the source myself. My verdicts rest on the source, not on the draft's paraphrase.

**Auto-loaded instructions observed:**
- the workspace `AGENTS.md` (file placement and version-control rules);
- the user's auto-memory index (unrelated topics);
- an auto-mode tooling note;
- a git-status snapshot of an unrelated repository branch;
- a system note that my final report goes through a hand-back tool.

None was used as evidence.

**Latent-knowledge statement.**
- I recognize the work and know in general terms that adaptations exist, including one centred on the Nozomi/Mizore arc.
- I used no recalled plot, adaptation or paratext detail as evidence. Where memory suggested something (for example that an advisor route existed in V02), I checked the source and cite only what I read.

**Observed settings.** Runtime model identifier: [model identifier withheld: operator rule, no model identifiers in repository artifacts; as recorded by the participant; matches the owner-specified model: yes] Effort: UNKNOWN.

---

## 2. Sampled scope

**What I checked.**
- Every mechanism (MECH-01–MECH-14) and the main motive attributions in §3, §5, §8, §9, §11, §12, §20, §21 and §23, for rival readings and internal consistency.
- Source checks of the load-bearing locators behind the most contestable clauses:
  - OCC-028, 030, 034, 035, 037, 038, 042, 043, 062, 064, 065, 010, 011, 014, 015, 018;
  - the V13 re-presentation at V13/S03/P0290–P0297;
  - OCC-071 and OCC-087;
  - OCC-082, the Mizore account.
- An uncited-occurrence sample of 15 windows across V03, V04, V07, V08, V09, V10, V11, V13 and V14, chosen by name search. Ordinary scenes are included.
- A name-and-reference sample: §1–§3 (opening), §7–§8 (middle), §9, §13 and §19 (every relationship section), and §18 UNIV, §20 and §23 (exit and operational profile).

**What I did not check (limits, not verified, not implied).**
- Finder-only occurrences that no contested claim of mine needed: OCC-040, 046, 051, 069, 072–086, 088–097.
- V09/S02/P0226–P0231: whether the juniors who say 部長 are from Minami. I saw only located snippets.
- V08/S05/P0036–P0050: the brochure scene, and whether §19's quotation-formatted "Nozomi's choice is mine" has a source cue.
- V12/S02/P0660–P0732: the barrette, and which paragraph carries the Niiyama resemblance. §18 says OCC-067; the register says P0721, which is inside OCC-068.
- Who speaks the 44 quoted わたし tokens in V02. My count is 44, matching the draft; the speakers are unverified.
- V13/S02 P0601 and P0630 (Mizore's absence from the walk).
- Any baseline artifact.
- The reconciliation register beyond the rows my findings touch.

This review is a sample. It does not certify the rest of the draft.

---

## 3. Rival readings

Dispositions:
- `KEPT` means the draft records the rival.
- `KEPT_UNARBITRATED` means it records the rival without stating which reading wins under which conditions.
- `CONTRADICTED_INTERNALLY` means the draft keeps the rival in one section and asserts the opposite in another.
- `SILENTLY_OMITTED` means the rival is absent.
- `REJECTABLE_NOT_REJECTED` means the source refutes the rival but the draft never says so.

| Claim | Strongest rival the source supports | Evidence (locator, focalizer, status) | Draft disposition |
|---|---|---|---|
| §3 identity thesis: worth rests on striving inside a serious collective | Worth tracks **recognition by an authority whose judgment she respects**. The striving self-report is partly her own tentative self-question | Asuka's recognition: she will not return until 先輩がわたしを認めてくれる (V02/S03/P0185) [B]. Not chosen: 新山先生はうちには声をかけへんかった, and Mizore as 選ばれた人間 (V09/S04/P0810, P0812) [B]. Effort that goes 報われん under an advisor who gave up (OCC-013) [B]. The striving line at V09/S03/P0675 is phrased as a doubt about herself (…好きなだけなんとちゃうか) [B, interrogative] | SILENTLY_OMITTED. The thesis carries no status label |
| MECH-01: face wins toward Mizore **and adult evaluators** | Audience conditioning targets Mizore and onlookers. Toward an adult evaluator her affect shows openly while only the verbal form complies | Toward Niiyama: 反感を隠さない態度 (V09/S04/P0376) and 不満の感情をあらわにしていた, yet 「はい」 (P0379); Kumiko-focal [A, external]. Toward Mizore: the mask is re-donned as she approaches (V09/S04/P0842) [A] | CONTRADICTED_INTERNALLY: §8 and §13 describe the open antagonism that MECH-01 denies |
| MECH-02 appraisal: Kumiko is a safe confidant with "no stake"; disclosure to Mizore would make her small | (a) The "no threat" reason is **Kumiko's** guess, not Nozomi's. (b) The lateral route follows **who presses her at her low point**, and Nozomi concedes the account is owed to Mizore | P0839: Nozomi says only that she can talk 本音 with Kumiko [B]. P0840: それはきっと…脅威と見なしていないからだ is Kumiko's inference [C]. P0838–P0839: Kumiko says the apology belongs to Mizore; Nozomi: まあ、それもそうやけどさあ [B]. P0814 explains the music-college claim, not non-disclosure | SILENTLY_OMITTED (b); (a) misattributed. See RX-02 |
| MECH-02 arbitration: "not being seen as lesser" wins in every encounter with Mizore | Once Mizore has discovered the plan, Nozomi lowers her own status to Mizore's face | Mizore reveals she knew (V09/S04/P1251–P1253). Nozomi: 才能はないって、自分ではわかってるし (P1257) [A] | SILENTLY_OMITTED |
| MECH-03 effort ethic | The pattern is partly **anxiety about not striving**, and **liking striving together** with peers, rather than a moral principle | 一生懸命になってへんと不安 (V13/S03/P0712) [B]; V09/S03/P0675 [B] | KEPT_UNARBITRATED. The two sources are filed under MECH-06 and §5, with no arbitration |
| MECH-04 causal self-minimization | A principled autonomy ethic (a choice belongs to the chooser), and minimization limited to continuation or blame, not neutral history | She plainly states that she brought Mizore into the MS band: わたしがあの子に声かけたから (V02/S03/P0166) [B] | KEPT (the autonomy ethic is §10 heuristic). The P0166 bound is omitted |
| MECH-05 envy-to-role conversion (single occurrence) | **Support framing is a recurring re-entry script.** In Y2R, with no claim to the A team, she already casts herself as support | Ａのメンバーを支えて (V02/S02/P0544); みんなを支えたいと思ってるだけなんです (P0732) [B] | SILENTLY_OMITTED |
| MECH-06: expansion wins over Mizore's exclusivity and she "misses the cost" | Widening as a **deliberate attempt to widen Mizore's world** or de-centre herself; she registers the exclusivity | After widening: みぞれが好きな子、誰でも呼んでいいよ (V08/S04/P0564). Dejection at 「……いない」 (P0565–P0566) [A, external]. Only P0556 says she shows no sign of noticing the stiffening (その異変に、希美が気づく気配はない), Kumiko's perception [C] | CONTRADICTED_INTERNALLY: §11 keeps this rival as [G]; MECH-06 asserts the opposite |
| MECH-07 authorization by recognition | (a) Practical gatekeeping. (b) **Keeping a vow made in pique** (pride and consistency) | (a) Refuted: Asuka twice offers the advisor route (滝さんのとこに行って許可を, V02/S02/P0550; さっさと顧問のとこに行けば, P0733) and Nozomi refuses (P0551; それじゃあ意味ないんです、先輩じゃないと, P0734) [A]. (b) The vow was made because …それにカチンと来て (V02/S03/P0180), and she concedes 結局、先輩のほうが正しかったわけや (P0183) [B] | (a) REJECTABLE_NOT_REJECTED: the draft lists the advisor route as a future disconfirmer, although the source already tested and refuted it. (b) SILENTLY_OMITTED |
| MECH-08 deflection | Avoidance of weight; honesty; modesty; accountability | Draft §21 | KEPT_UNARBITRATED ("Unranked"). The occurrences differ by recipient and stake (Mizore after the lie: accountability, P1282; Natsuki's bag: independence; Yuuko's barrette: self-presentation), so a conditional ranking is possible |
| MECH-10 counter-question when pressed about herself | She counter-questions **while a lie or status exposure is live**, and answers directly otherwise | Direct first-turn answers: 嫌いじゃない。それだけはほんま (V09/S04/P0817–P0819); to Mizore, P1256–P1257; an expansive self-questioning answer to Kumiko (V09/S03/P0672–P0675) [A] | SILENTLY_OMITTED. "Adverse: none located" is false (RX-03) |
| MECH-12 comic pairing | Teasing as edge or distance, perceived as mean | 希美ってばすぐ意地悪言う, Yuuko (V12/S02/P0689) [C] | SILENTLY_OMITTED (minor) |
| MECH-13 status motive | Her own self-correction (favouritism → recognition of talent) | V09/S04/P0812 | KEPT |
| MECH-14 persuade-first exit | The exit as a collective action of motivated members centred on her | 傘木希美を中心としたやる気のある部員たち (V11/S03/P0691), Kumiko's narration [C], a re-presentation | KEPT in part (Natsuki's advice [G]) |
| §8 omission motive (why she did not invite Mizore) | **Low salience:** Mizore was one friend among many, not someone she thought to invite. This also undercuts the "presumed closeness" account | Mizore's Y1 focal theory: 希美にとってみぞれはどうでもいい存在 … 当たり前の行為なのだ (V04/S10/P0043) [C]. Kumiko: one friend among many (V09/S03/P0651) [C]. Nozomi: 昔から特別親しいって関係でもなかった (P0650) [B] | SILENTLY_OMITTED from the five-account list and §21 |
| §3, §4, §9.2: RET ordinary-friend frame with Mizore as development | The RET frame concerns **the four after the club**. Wanting ordinary friendship with Mizore predates RET | V13/S06/P0074: 四人で遊びに行くのも、旅行に行くのも … ただの友達としてなんだって選択できる [A, Nozomi-focal]. Y3P: 普通に仲良くなりたいって思ってるだけ (V09/S03/P0652) [B]. Y2: Natsuki hears 後ろめたさなんて微塵も感じさせない … ただの友達に対する答え (V13/S03/P0295) [C, inside a re-presentation] | SILENTLY_OMITTED (scope misread) |
| §11 awareness of Mizore's attachment | Kumiko's harsh characterological reading: a self-directed path-maker unaware of those she treads on | 踏みつけた存在を…意識すらしていない (V09/S04/P0484) [C] | SILENTLY_OMITTED from the list of perceptions (the paragraph lies inside cited OCC-038) |
| §5, §21: love of the flute in V02 (Open) | Sincere, durable attachment is better supported than Kumiko's V02 self-persuasion reading | 練習楽しみすぎて … めっちゃ吹きたい (V08/S01/P0008) [A, Mizore-focal]. みぞれよりうちのほうが絶対に音楽好き (V09/S04/P0808) [B]. Continuation at university | KEPT, but over-hedged (§5 below) |

---

## 4. Counterexamples

The search covered uncited source and the uncited paragraphs inside cited ranges.

| # | Locator (focalizer) | Occurrence | Rule tested | Result |
|---|---|---|---|---|
| CE-01 | V09/S04/P0371, P0375–P0379 (Kumiko), cited OCC-037 | Wary eyes; 窮屈そう、ですか said involuntarily; resentment not hidden; compliant 「はい」 | MECH-01 "face wins toward adult evaluators"; recipient conditioning "strongest toward adult authority" | **Contradicts** |
| CE-02 | V09/S04/P0817–P0819; P1256–P1257; V09/S03/P0672–P0675 (Kumiko) | Direct first-turn answers to pressing questions about her feelings and plans, including to Mizore | MECH-10 and its disconfirmer; "Adverse: none located" | **Contradicts** (disconfirmer met three times) |
| CE-03 | V09/S04/P0475–P0484 versus P0832–P0834 (Kumiko) | She **solicits** the verdict (本気やったら、うちのこと軽蔑する？), receives ……しますよ、さすがに, smiles with teeth, and leaves after Kumiko's follow-up plea and arm grab. At P0832–P0833 Kumiko **volunteers** the verdict, and she accepts | §8 "solicited verdict → accepted; unexpected verdict → avoidance"; MECH-10 inhibitor; §13 Kumiko Y3 row | **Contradicts** (the conditions are reversed; the operative difference is before versus after the breakdown) |
| CE-04 | V09/S04/P0839–P0840 (Kumiko) | The "no threat" reason is Kumiko's きっと inference | MECH-02 appraisal labelled [B] | **Contradicts the label** |
| CE-05 | V09/S04/P1257 (Kumiko) | Admits lacking talent to Mizore | MECH-02 "the second motive wins in every encounter with Mizore" | **Bounds** (holds only before Mizore discovers the plan) |
| CE-06 | V09/S03/P0672, P0675 (Kumiko), cited OCC-035 | Y3P, before the breakdown: 気持ちを持ってるのは間違いない (the wish to go professional) alongside doubt | MECH-03 inhibitor ("after V09 … without professional ambition", citing OCC-035) | **Contradicts the dating** (state collapse) |
| CE-07 | V13/S06/P0074–P0075 (Nozomi) | The ordinary-friend frame covers the four after the club | §3 "chooses ordinary friendship"; §4 development row; §9.2; §13 Mizore RET–UNIV; §23 | **Contradicts the scope** |
| CE-08 | V09/S03/P0650, P0652 (Kumiko) | Y3P: wants ordinary friendship with Mizore | §4 "ordinary-friend framing" dated to RET | **Contradicts the dating** |
| CE-09 | V10/S01/P0038–P0039 (Nozomi) | The negation of Mizore's prospects is **spoken** to Natsuki: 否定の言葉が、無意識に口から飛び出した | §12 "involuntary inner speech"; §13 GRAD row "inner, not spoken" | **Contradicts** |
| CE-10 | V09/S01/P0009 (Nozomi) | 居場所 attaches to いちばん端の、自分の定位置. Mizore is not mentioned | §9.2 "Mizore-adjacency is part of her 居場所" | **Unsupported** |
| CE-11 | V13/S03/P0294 (Natsuki memory) | Nozomi says わたしが腐ってたときも inside V13 (a re-presentation of the V02 repair) | §12, §20, §23 and ledger VR-01: わたし is barred in V08–V14 scenes | **Bounds** (an exception for re-presented V02 scenes; also qualifies the volume-block argument) |
| CE-12 | V04/S10/P0043 (Mizore) | Mizore's theory that Nozomi did not invite her because Mizore did not matter to her | §8 list of omission accounts | **Omitted rival** (recovery of a neighbour of cited OCC-009) |
| CE-13 | V02/S03/P0180, P0183 (Kumiko) | Vow made in pique; concedes Asuka was right | MECH-07 appraisal | **Omitted rival** |
| CE-14 | V02/S02/P0550–P0551, P0733–P0734 (Kumiko) | The advisor route is offered twice and refused | MECH-07 disconfirmer (stated as untested) | **Consistent; strengthens.** The draft does not register that the opportunity was tested |
| CE-15 | V02/S02/P0544, P0732 (Kumiko) | Seeks re-entry as support for the A members | MECH-05 "single occurrence"; transfer limits | **Bounds** (support framing recurs under a different trigger) |
| CE-16 | V08/S04/P0563–P0566 (Kumiko) | After widening, invites Mizore to name anyone; dejected at the answer | MECH-06 error "misses the cost" | **Bounds** |
| CE-17 | V10/S01/P0084–P0085 (Nozomi) | On her own initiative proposes a two-person photo with Mizore: 一緒に写真撮らへん？ | MECH-06 disconfirmer ("narrowing a plan to an exclusive pair on her own initiative") | **Meets the disconfirmer once** (guilt-driven improvisation; it should be registered and explained, not ignored) |
| CE-18 | V02/S03/P0166 (Kumiko) | States that she brought Mizore into the MS band | MECH-04 | **Bounds** (minimization concerns continuation or blame, not neutral history) |
| CE-19 | V10/S12/P0643 (Kumiko) | 珍しくなだめる側に回っている: Kumiko sees soothing as unusual for her | §6 "monitors group mood and intervenes in friction"; §8 "mediate" | **Bounds** (mediation is usually done by teasing, V12/S02/P0686–P0687, verified; soothing is atypical [C]) |
| CE-20 | V14/S07/P0083–P0087 (Natsuki) | Nozomi's line is narrated as 感心したように (admiring). The 元部長 jab at P0085 is **Natsuki's**. At P0084 Yuuko says 希美だって元部長やし | MECH-12 and §13 "teasing the 元部長"; §19 Yuuko "suppressed envy (inner only)"; §17 "元部長 teasing" as Nozomi's title | **Bounds and misattributes**: there is light spoken admiration of Yuuko in UNIV, and the teasing is mostly Natsuki's |
| CE-21 | V03/S04/P0297–P0299 (Kumiko) | Asuka's later account: blocked Nozomi's return because of the risk to Mizore before Kansai, and her own nationals agenda | MECH-07 Errors: "The withheld reason in fact concerned Mizore" (no locator) | **Supplies the missing locator and bounds the claim** (Asuka's agenda; outside Nozomi's knowledge) |
| CE-22 | V13/S02/P0863–P0870 (Natsuki memory, Y1) | Natsuki stays so that 希美の誘いがなかったことになる does not happen. Yuuko predicts Nozomi would not mind [C] | MECH-04 error (she underestimates her causal weight) | **Consistent; new support** (recovery from a stretch the register flags as unread) |
| CE-23 | V08/S01/P0004–P0012 (Mizore) | Y3P morning routine: runs ahead, めっちゃ吹きたい, 鍵開けて。はよ一緒に練習しよ; Mizore unlocks each morning (an implicit rule) | §14 ordinary life; flute-love rival; Mizore relation | **Consistent; omitted ordinary routine** |
| CE-24 | V03/S03/P0121–P0123; V07/S02/P0185–P0187 (Kumiko) | Y2M: hugs Kumiko from behind and hangs on her shoulder; waves broadly | §15 touch ("hanging on her" has no locator); Y2M thin | **Consistent; supplies the missing locator** |
| CE-25 | V08/S02/P0299, P0303; V08/S04/P0493–P0494; V09/S02/P0114; V10/S12/P0696–P0697; V10/S13/P0062–P0072; V11/S03/P0691 | Public です/ます flute pitch; a quiet 頑張れ to Mizore; peer greetings; walks on with Mizore while the pair bickers | §12–§13 registers; ordinary-context recipe | **Consistent** |

---

## 5. Failure-mode findings

**State collapse.**
- MECH-03 dates its inhibitor "after V09" but cites OCC-035, which is Y3P and states the opposite ambition (CE-06).
- The ordinary-friend frame is dated to RET although it is stated in Y3P (CE-08) and perceived in Y2 [C] (CE-07).
- §20 bans "indifference to Mizore" with no state, yet its evidence is Y3R and GRAD (OCC-042, OCC-065). The Y1–Y3P evidence supports low salience (CE-12; V09/S03/P0650–P0651). A state-unbound ban would wrongly forbid accurate Y1 portrayals.
- The わたし ban is worded as a volume rule but fails on a V13 re-presentation (CE-11).

**Caricature.**
- Largely avoided: there are explicit warnings against catchphrase loops, permanent cheerfulness and dialect-as-voice.
- Residual risk: MECH-10 turns the counter-question into a default turn shape despite three direct-answer occurrences (CE-02); §13 turns Kumiko's reading 「彼女は断罪されたい」 (V09/S04/P0815 [C]) into the instruction "She wants a verdict".

**Over-hedging and over-abstention.**
- MECH-08's rivals are left "Unranked" although the occurrences separate by recipient and stake.
- "Love of the flute in V02" is left Open although V08/S01/P0008, V09/S01/P0014, V09/S04/P0808 and university continuation favour durable attachment [D], with V02 strain kept as Kumiko's [C].
- Elsewhere the draft predicts usefully and abstains in the right places (the Kansai result, the adult band).

**Self-description taken as a full account of motive.**
- The §3 identity thesis rests on self-reports (OCC-013; V09/S03/P0675, which is phrased as a doubt) and carries no status.
- MECH-04's appraisal rests on one utterance (P0228); MECH-06's appraisal on one self-report (P0712). Both are labelled [B], but each is promoted to the mechanism's appraisal without arbitration.

**Other characters' perception taken as fact.**
- MECH-02 appraisal: Kumiko's P0840 labelled as Nozomi's [B].
- MECH-01 appraisal: "her belief that showing teeth reads as a smile (P0802) [A]". P0802 (そう彼女は思い込んでいるのだ) and P1255 (他者から笑顔に見えるのだと…信じているのだ) are attributions in Kumiko-focal narration, so the status is [C] or narratorial, not [A].
- §6 "misses Mizore's stiffening": P0556 is Kumiko's 気配はない.

**Omitted ordinary life.** Mostly well covered. Omitted:
- the Y3P morning practice routine and key ritual (CE-23);
- the Y2M physical play with Kumiko (CE-24);
- the mock-exam talk opening V09/S01 (P0006–P0007).

**Mechanisms lacking arbitration.**
- MECH-08 (unranked).
- MECH-13: admiration versus rivalry, with no "wins when".
- MECH-11: a pointer with no mechanism fields.
- MECH-14: only evidence and arbitration fields.
- MECH-09 and MECH-12: nominal competing motives only.

**Disconfirming observations that are not real tests.**
- MECH-12 ("taking offence as the target of a joke") does not test comic pairing.
- MECH-03 restricts its disconfirmer to pre-V09, so its post-V09 claim cannot be falsified.
- MECH-13 needs a Nozomi-focal passage, of which only four exist. V10/S01/P0035–P0039 is such a test opportunity, and it supports the rule, but the draft does not present it as the test.
- Disconfirmers already met in the source, yet not registered: MECH-06 (CE-17), MECH-10 (CE-02), MECH-07 (CE-14, met in the confirming direction).

---

## 6. Name-and-reference check (handoff §15.6)

**Sampled scope.**
- §1–§3 (opening and identity thesis);
- §7 MECH-01–MECH-14 and §8 (substantial middle);
- §9, §13 and §19 (every relationship section, including the Mizore, Natsuki, Yuuko, Kumiko, Asuka and Niiyama rows);
- §18 UNIV, §20 and §23 (exit state and operational profile).

**Overall.**
- Known people are normally named, and pronouns are mostly unambiguous.
- Role labels usually carry analytic work, as §15.4 allows: "the old Kitauji club" as an institution; "the recognizing senior (Asuka)" in MECH-07, where the role is the mechanism; "the injured party" in MECH-02.
- No source-required anonymity is broken.
- The material findings are below.

| # | Location in draft | Finding | Class | Repair |
|---|---|---|---|---|
| NR-01 | MECH-02 appraisal and recipient conditioning ("a confidant with standing but no stake"; "a junior who is no threat (Kumiko)") | The thinker is Kumiko (V09/S04/P0840), not Nozomi | `INCORRECT_IDENTITY_OR_ATTRIBUTION` | Attribute to Kumiko [C]; keep Nozomi's own words (P0839) as [B] |
| NR-02 | §8 "A solicited, non-absolving verdict from a trusted junior" versus "An unexpected moral verdict" | Who initiated each verdict is reversed (Nozomi solicits at P0475; Kumiko volunteers at P0832–P0833) | `INCORRECT_IDENTITY_OR_ATTRIBUTION` | Correct the initiators; re-state the condition (RX-04) |
| NR-03 | §12 "involuntary inner speech (OCC-064)" | Speech mode wrong: spoken aloud to Natsuki (V10/S01/P0038–P0039) | `INCORRECT_IDENTITY_OR_ATTRIBUTION` | "involuntary spoken negation, regretted in focal thought" |
| NR-04 | §13 Mizore Y3P–Y3R row cites 「わざわざ言うほど」 | The addressee is Kumiko (V09/S03/P0680), not Mizore | `INCORRECT_IDENTITY_OR_ATTRIBUTION` (minor) | Move it to the Kumiko Y3 row, or label it as a statement about withholding from Mizore |
| NR-05 | §13 Yuuko UNIV row; MECH-12 "teasing the 元部長"; §17 and §5 "元部長 teasing in V14" as Nozomi's informal title | One phrase points at two people. In §13/MECH-12 Nozomi teases Yuuko as 元部長; in §17/§5 Nozomi is the 元部長. At V14/S07 Nozomi's line is admiring (P0083), Yuuko's retort makes Nozomi 元部長 (P0084), and the teasing jab is Natsuki's (P0085) | `AMBIGUOUS_REFERENT` | Name the referent each time; credit P0085 to Natsuki |
| NR-06 | §9.3 "so that she could give it up" | Mizore says she could have given up **Nozomi** (V13/S03/P0571–P0573) | `AMBIGUOUS_REFERENT` | "…so that she could give Nozomi up" |
| NR-07 | MECH-01 "adult evaluators" / "adult authority" | The generic label covers only Niiyama, whose occurrence contradicts the claim. Asuka is a student; Taki has no evidence | `UNNECESSARY_GENERICIZATION` | Name Niiyama; state the gap for Taki |
| NR-08 | MECH-08 "the offerer's disappointment goes unnoticed (OCC-022)" | One Mizore occurrence is turned into a general "offerer" rule (it also globalizes relationship behaviour) | `UNNECESSARY_GENERICIZATION` | "Mizore's disappointment (V04/S11/P0128) goes unremarked" |
| NR-09 | §23 "petition to the recognizing senior" | The exit profile drops the name and the Y2R-only bound | `UNNECESSARY_GENERICIZATION` | "petition to Asuka (Y2R only)" |
| NR-10 | MECH-07 Errors "The withheld reason in fact concerned Mizore" | Analyst knowledge stated with no locator; Nozomi never learns it | `KNOWLEDGE_BOUNDARY_REQUIRED` | Cite Asuka's later account (V03/S04/P0297–P0299, which adds her own nationals agenda) and mark it as outside Nozomi's knowledge |
| NR-11 | §8 recalled reply to Yuuko: 「声かける必要ないでしょ」 | The cue drops the agent; the source is 『わたしが声かける必要ないでしょ』 (V02/S03/P0168). §15.3: keep the actual agent | `AMBIGUOUS_REFERENT` (minor) | Restore わたしが; note its bearing on MECH-04 |
| NR-12 | §1 focalizer inventory ("Mizore (V02/S01, V08/S01, V08/S05)") | Omits Mizore-focal V04/S10 (OCC-009, and P0043, CE-12) | `INCORRECT_IDENTITY_OR_ATTRIBUTION` (minor) | Add V04/S10 |
| NR-13 | §8 "an adult evaluator"; §17 and §19 "Minami juniors"; MECH-02 "the injured party" | Role labels that carry analysis (evaluation, the MS title, harm by the lie) | `JUSTIFIED_ROLE_REFERENCE` | None required. Naming Niiyama in §8 would help. The Minami origin of the juniors was not verified by me (limit) |

No `SOURCE_REQUIRED_ANONYMITY` finding.

---

## 7. Required revisions and optional improvements

**Required revisions.**
- **RX-01 (MECH-01; §7, §13, §23).**
  - Delete "toward adult evaluators" from the face-wins clause and "adult authority" from recipient conditioning.
  - Record OCC-037 (V09/S04/P0376, P0379) as adverse: with Niiyama, verbal form complies while affect shows openly.
  - Reconcile with §8 and §13.
- **RX-02 (MECH-02).**
  - Relabel the appraisal. "No stake / no threat" is Kumiko's inference (V09/S04/P0840) [C]. "Disclosure would make her small" is [D] extrapolated from P0814, which explains the music-college claim.
  - Add the competing-motive evidence at P0838–P0839: she concedes the apology belongs to Mizore.
  - Replace "the second wins in every depicted encounter" with "before Mizore discovers it". At P1257 she tells Mizore she lacks the talent.
  - State the opportunity rival: disclosure goes to whoever presses at her low point.
- **RX-03 (MECH-10).**
  - Register the adverse occurrences V09/S04/P0817–P0819, P1256–P1257 and V09/S03/P0672–P0675.
  - Narrow the trigger to questions that expose a live lie or a status loss, or downgrade the mechanism to CANDIDATE_POLICY.
- **RX-04 (§8 responses to correction; MECH-10 inhibitor; §13 Kumiko Y3).**
  - Correct the facts: the OCC-038 verdict was solicited (P0475) and her exit followed Kumiko's follow-up plea and grip (P0480–P0484); the OCC-042 verdict was volunteered (P0832–P0833).
  - Condition on state (before versus after the breakdown and confession), or mark [G].
- **RX-05 (MECH-03).**
  - Remove OCC-035 from the post-V09 inhibitor. It is Y3P ambivalence, with the professional wish stated at V09/S03/P0672.
  - Rest the post-V09 claim on OCC-043 (P1257) and OCC-067 only.
  - Give a post-V09 disconfirmer.
- **RX-06 (ordinary-friend frame; §3, §4, §9.2, §13 Mizore RET–UNIV, §23).**
  - Re-scope V13/S06/P0074–P0075 to the four after the club ("chooses" → "registers that they can choose").
  - Add the Y3P antecedent (V09/S03/P0652) and the Y2 perception [C] (V13/S03/P0295), and drop the claim that the frame is new in RET.
  - Keep the rival for the loss [G]: the end of the club versus de-centring from Mizore.
- **RX-07 (§12 thought–speech gap).** Correct OCC-064 to spoken negation (V10/S01/P0038–P0039). Add it as GRAD speech leakage toward Natsuki in MECH-01.
- **RX-08 (§9.2).** Delete "Mizore-adjacency is part of her 居場所" or mark it HYP. V09/S01/P0009 ties 居場所 to her own seat.
- **RX-09 (§8, §21, §20).**
  - Add the low-salience omission account: V04/S10/P0043 [C, Mizore]; V09/S03/P0651 [C]; P0650 [B], which also weakens "presumed closeness".
  - State-bind the "indifference" ban: it holds for Y3R onward, with Y1–Y3P low salience allowed.
- **RX-10 (MECH-07).**
  - Record the tested opportunity: the advisor route was offered and refused twice (V02/S02/P0550–P0551, P0733–P0734). This rejects the practical-gatekeeper rival.
  - Add the vow-consistency rival (V02/S03/P0180, P0183).
  - Source the "withheld reason" (NR-10).
- **RX-11 (MECH-05).** Add the Y2R support framing (V02/S02/P0544, P0732) as a rival or bound to "envy conversion is unique". Keep the single-occurrence status for the envy sequence itself.
- **RX-12 (MECH-06).**
  - Bound "misses the cost". P0556 shows only no sign of noticing [C], and P0564–P0566 show that she registers Mizore's exclusivity.
  - Register V10/S01/P0085 as an instance of the disconfirmer, with its guilt context.
  - Align with §11.
- **RX-13 (status labels).**
  - The teeth-smile belief (V09/S04/P0802; also P1255) → Kumiko-focal attribution [C].
  - §6 "misses Mizore's stiffening" → [C].
  - §3 identity thesis → [D], with the recognition-by-authority rival (§3 above) kept beside it.
- **RX-14 (first person; §12, §20, §23; ledger VR-01).** Bound the わたし ban to exclude re-presentations of V02 scenes (V13/S03/P0294), and qualify the volume-block argument accordingly.
- **RX-15 (names and references).** Apply NR-04–NR-12. For NR-05, credit V14/S07/P0085 to Natsuki and add P0083 as light spoken admiration of Yuuko in UNIV, so that §19's "inner only" stays bound to RET–GRAD.

**Optional improvements.**
- Rank MECH-08's rivals conditionally by recipient and stake, and rank flute love as sincere [D] with V02 strain [C].
- Fill MECH-11 and MECH-14 with the full mechanism fields. Replace MECH-12's disconfirmer with a test of its trigger, for example teasing a pair with no latent affection.
- Add Kumiko's harsh reading (V09/S04/P0484) [C] to §11's list of perceptions.
- Add V02/S03/P0166 as a bound and V13/S02/P0863–P0870 as support in MECH-04.
- Add V10/S12/P0643 [C] and V12/S02/P0689 [C] to §6, §8 and MECH-12 to qualify "mediates".
- Add the Y3P morning routine (V08/S01/P0004–P0012) and the Y2M touch (V03/S03/P0123) to §14 and §15; the latter supplies a locator for "hanging on her".
- For "never Yuuko" (MECH-02, §23), cite the refused opportunities (V02/S03/P0163–P0168; OCC-045) rather than absence.
- Note in §8 that V13/S03/P0295–P0296 adds Natsuki's appraisal of the tone (a witness channel) even though it is not an independent occurrence.
- Resolve the Niiyama-resemblance locator (§18 says OCC-067; the register says P0721, inside OCC-068).

---

## 8. Verdict

**`PASS_WITH_REQUIRED_REVISIONS`.**

**Strengths.**
- The draft is unusually careful about state layers, focalization and re-presentation.
- It keeps the hardest rivals (the omission motive, Mizore's held-back appraisal, awareness of Mizore's attachment) at [G].
- It abstains where the source is silent, guards against catchphrase caricature, and keeps names and referents largely clear.

**Why revisions are required.**
- Several mechanism clauses are contradicted by the very occurrences they cite: MECH-01 toward Niiyama, MECH-10's "no adverse", MECH-02's universal arbitration, §8's verdict conditions.
- Kumiko's inferences are labelled as Nozomi's self-report or as direct observation in two load-bearing appraisals.
- One inhibitor is misdated across the breakdown (OCC-035).
- The RET ordinary-friend frame is mis-scoped and misdated.
- One spoken line is recorded as inner speech.
- Four supported rival readings are silently omitted: low salience for the omission; vow-keeping for the return; recurrent support framing; recognition-seeking in the identity thesis.

**Why not FAIL.** Each defect is local and can be repaired from paragraphs already located, without new reading. None of them overturns the draft's state structure or its central Mizore asymmetry.
