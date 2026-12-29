---
title: "RECIP-MIZORE-NOZOMI — reciprocal-configuration audit of the Mizore and Nozomi draft monographs"
artifact_id: "RECIP-MIZORE-NOZOMI"
artifact_type: macrp_reciprocal_model_audit
run_id: HIBIKE-MACRP-2026-12-A
participant_role: "reciprocal-configuration auditor (Mizore – Nozomi)"
subjects: [Yoroizuka Mizore, Kasaki Nozomi]
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
reviewed_artifacts:
  - path: "<working plane>/drafts/MIZORE/HIBIKE_MIZORE_CHARACTER_MONOGRAPH.md"
    sha256: f71c1c4698f816d3859a47621d3c229b371d2b5af56ddb587ccb47cc52eadd6a
    version_reviewed: "0.2 (front-matter title string still reads 0.1)"
  - path: "<working plane>/drafts/NOZOMI/HIBIKE_NOZOMI_CHARACTER_MONOGRAPH.md"
    sha256: bc67a2f13c0d9c77a9342a1f17a0185f037bdcfb5d9ed5c1129a0aed29330dd4
    version_reviewed: "0.2"
---

# RECIP-MIZORE-NOZOMI — reciprocal-configuration audit

Abbreviations: **MD** = Mizore draft (its OCC numbers are written `M-OCC-NNN`); **ND** = Nozomi draft (`N-OCC-NNN`). Locators are `VXX/SNN/P####` (all `HIBIKE-`). Focalizer is named for every source check. Status labels follow COMMON_PACKET §3 ([A] direct, [B] self-report, [C] other's perception or narratorial attribution, [D] inference, [G] unresolved). Materiality: **MAT** = would make a joint two-person simulation wrong; **MOD** = distorts a mechanism, label or state; **MIN** = wording or label.

## 1. Receipt

- **Role.** Reciprocal-configuration auditor for Mizore – Nozomi (brief `packets/RECIP-MIZORE-NOZOMI.md`). I did not write either model and edited neither.
- **Context separation.** Independent subagent context. I received no other participant's conclusions beyond what the two drafts themselves state.
- **Packet integrity.** SHA-256 verified before use, and all matched:
  - COMMON_PACKET_W2 `40eb959347d989f75bea92e925353412934a20da9e76696c30d90a60dbe570c1`;
  - COMMON_PACKET `52dc497c1b80969519d8c8f930ad84951478837869a4a3bc80642d4b8966d31b`;
  - AMENDMENT_A3 `f9b76c8a2267a8d80079a9f47c710012da460bcb9b84d7e63f88f1f26a12f642`;
  - AMENDMENT_A4 `f4c38a14cb5e236693e550ec2b47ee1f2ae88b06f63c32d82a781808f9514fb8`;
  - brief `bd7c2f09078ce21fb65faa7ca74d05011a263d612405421dc14d6f5af77e9aff`.

  Both reviewed drafts matched the brief's values (front matter above). I also read `packets/AMENDMENT_A1.md`, because COMMON_PACKET_W2 incorporates it; no hash was supplied for it, so none was verified.
- **Inputs actually inspected.**
  - Packets: COMMON_PACKET_W2, COMMON_PACKET, AMENDMENT_A1, AMENDMENT_A3, AMENDMENT_A4, my brief. I listed the `packets/` directory once (file names only, which include other participants' briefs and a test-administration file); I opened none of those.
  - Drafts: both monographs, read in full.
  - Source text (A4 bound: located paragraph with at most about five paragraphs either side; every window is centred on a locator one of the drafts cites). Ranges are listed in §2.
  - Baseline (read-only): name and locator searches (Grep, matching lines only) over the held monographs in `04 Character Modeling/` for Asuka, Kumiko, Reina and Shuuichi. I read no other baseline file, and none of the governance files.
- **Order.** This is an audit of drafts, so I read their interpretations first. For every decisive passage I then opened the source and decided from it. I searched the baseline after the source checks.
- **Findings, drafts and probes seen.** Only the two drafts named in my brief. In `findings/` I wrote only this file and opened nothing. I never opened `coordinator/`, `probes_custody/` or `test_admin/`. Probe material seen: **none**. I used no web and ran no git. The runtime placed a git-status snapshot in my context; I did not use it.
- **AMENDMENT_A3 disclosure.** (a) I **never** listed the runtime's shared session scratchpad directory or any of its subfolders. (b) I **never** opened, read or ran any file there, including any `draw.py` or anything in a folder named `pd3`. I created `_scratch/RECIP-MIZORE-NOZOMI/` and left it empty. Before creating it I ran one listing of the working-plane `_scratch/` folder with its output suppressed (`| head -0`); no folder names were displayed to me, and I opened no other participant's folder.
- **Auto-loaded instructions observed.** The workspace `AGENTS.md` (layout and version-control rules), a user auto-memory index naming unrelated project notes, and environment metadata. None of them altered this method.
- **Latent-knowledge statement.** I recognise the work and the general shape of the Mizore–Nozomi arc, including the *Liz and the Blue Bird* frame, and I am aware that adaptations exist. I did not use recalled events, details or adaptation material as evidence. Every claim here rests on the two drafts plus the source windows in §2. Where neither covers something, I say so.
- **Model/effort.** The runtime exposes a model identifier ([model identifier withheld: operator rule, no model identifiers in repository artifacts; as recorded by the participant; matches the owner-specified model: yes]). Effort setting: UNKNOWN.

## 2. Sampled scope

**Selection rule.**
1. Every occurrence on which the two drafts make claims about the same happening and either disagree or one omits the other's half.
2. The load-bearing directed-perception locators at each relationship-phase boundary (§5).
3. Within those, only paragraphs one of the drafts already cites (A4 preference), opened as located paragraph ± ≤5.

No independent name-search sampling was done.

**Windows read.** Focalizer and the purpose of each window are given.

| Window | Foc. | Purpose |
|---|---|---|
| V02/S02 P0543-0545, P0550-0551 | Kumiko | ND petition and advisor-route citations |
| V02/S03 P0157-0169 | Kumiko | omission accounts; addressee of P0168 |
| V02/S03 P0542-0551 | Kumiko | Asuka's V02 account (MD M-OCC-102) |
| V02/S04 P0226-0236 | Kumiko | face-to-face flight (ND N-OCC-017) |
| V04/S10 P0041-0045 | Mizore | Y1 belief (MD M-OCC-022; ND N-OCC-099 state) |
| V07/S01 P0246-0251, P0513-0528 | Kumiko | questionnaire; Mizore's programme criteria (ND N-OCC-023) |
| V08/S01 P0004-0013 | Mizore | morning key scene (ND N-OCC-102; MD M-OCC-033) |
| V08/S04 P0162-0167 | Kumiko | ND N-OCC-107 |
| V08/S04 P0538-0566 | Kumiko | joke reading; pair invitation and widening (ND N-OCC-028; MD M-OCC-035). This is the union of ±5 windows on P0542/0543, P0555/0556 and P0564-0566; it covers most of a short exchange, and I note that here |
| V08/S05 P0038-0050 | Mizore | pamphlet (MD M-OCC-037; ND N-OCC-029) |
| V09/S03 P0082-0090 | Kumiko | Mizore's knowledge of school visits (MD M-OCC-039) |
| V09/S03 P0646-0656 | Kumiko | Nozomi's account of the relationship (ND N-OCC-034) |
| V09/S04 P1253-1258, P1279-1283, P1287-1309 | Kumiko | Kansai-eve confrontation and hug (MD 054-056; ND N-OCC-043) |
| V10/S01 P0033-0043, P0066-0074, P0078-0088 | Nozomi | graduation morning (MD 058-059; ND N-OCC-064-065) |
| V10/S12 P0671-0681 | Kumiko | ensemble invitation debate (MD 062; ND N-OCC-045) |
| V12/S02 P0715-0733 | Kumiko | post-concert scene (MD 066; ND N-OCC-068) |
| V13/S03 P0278-0288 | Natsuki | "secret of three" dating (MD 073; ND N-OCC-083) |
| V13/S05 P0001-0008 | Natsuki | state of the after-party (MD 114; ND N-OCC-086) |

About 270 paragraphs in all, the largest share about 2% of any one volume. Nothing I needed was blocked by the bound except the items marked "not checked" below.

**What this sample cannot show.**
- Errors on which both drafts agree, at locators outside these windows: Y1 walk, V13 outings, V14 trip, V10/S10, V13/S06, V09/S04 camp scenes P0269-0856.
- Whether the V03/S04 P0295-0300 Asuka account, V04/S11 P0124 and V14/S07 are cited correctly. These were not opened.
- Nozomi's response when Mizore reaches her at V12/S02 P0734 and after. Not read.

## 3. Directed perception table

"Model claim" gives what each draft says one character perceives, believes or wants of the other in that state. "Verdict" is about the source and the knowledge boundary.

| # | States (M / N) | Dir. | Model claim | Source check | Verdict |
|---|---|---|---|---|---|
| DP-01 | Y1_QUIT_DAY / Y1 | M→N | MD: she believes she is only a same-club childhood friend to Nozomi (M-OCC-022 [A]). ND: Mizore's Y1 theory of low importance (N-OCC-099 [C]), **state Y2M** | V04/S10 P0043, Mizore-focal: 「どうでもいい存在に違いない」; she loves Nozomi more than Yuuko admires Kaori | Supported. ND state code wrong (Y1, not Y2M). MD paraphrase omits the explicit "insignificant" valuation (MIN) |
| DP-02 | Y2_PRECRISIS / Y2R | N→M | MD: Nozomi does not know she is avoided (102 P0550 [C]). ND: does not know Mizore's distress until the confrontation (N-OCC-018 P0355) | V02/S03 P0550, Kumiko-focal, Asuka speaking: 「夢にも思ってへん」; Nozomi thinks they are close childhood friends | Supported for the period **before V02/S04 P0228**. From P0228 Nozomi knows Mizore fled from her, though not why (P0235: Kumiko's inference that she does not understand). MD never updates this; ND correct |
| DP-03 | Y2_PRECRISIS / Y2R | M→N | MD §0.6: Mizore flees from Nozomi's flute (V02/S02) and hides in the empty classroom | V02/S04 P0226-0236, Kumiko: a **separate face-to-face flight** on the eve of the Y2 Kansai contest (「明日の本番」, P0226). Nozomi calls after her and stands frozen; Yuuko seizes Nozomi's collar | MD conflates two occurrences and omits the one that precedes the classroom (MAT, RR-MIZORE-02). ND N-OCC-017 correct |
| DP-04 | Y1 / Y1 (told in Y2R) | N→M | MD §21, §19.1: Nozomi tells Kumiko she did not need to ask Mizore (P0168). ND: recalled **reply to Yuuko** | V02/S03 P0166-0168, Kumiko: Yuuko had asked 「なんでみぞれには声かけないん？」; Nozomi recalls answering 『わたしが声かける必要ないでしょ』 and says she barely remembers | ND right. MD imprecise (MIN). Knowledge consequence: Yuuko knew in Y1 that Nozomi was not inviting Mizore |
| DP-05 | Y2_WINTER_CHAIR / Y2M | M→N | ND: Mizore makes sure Nozomi's requested works are included (N-OCC-023). MD: programme built on her own criteria (028, 029, 031) | V07/S01 P0250: Nozomi's questionnaire names 『アルメニアンダンス・パート１』 and 『カンタベリー・コラール』. P0518-0522: Mizore's stated criteria are pieces she wants to play, plus 「希美が吹きたいって言ってたから」 and 「それ、希美が希望してたから」 | ND right on substance. MD flattens a live Nozomi-routing occurrence in Y2 winter (MAT, RR-MIZORE-03). ND wrong that the titles are unrecorded (MOD, RR-NOZOMI-09) |
| DP-06 | Y3_SPRING / Y3P | M→N | ND: Nozomi eager to play, asks Mizore to unlock so they can practise together (N-OCC-102 (r)). MD: keys by tacit rule (033) | V08/S01 P0007-0012, Mizore-focal: 「待っていてくれたのか」, her mouth loosening; then the key request, her cheeks stiffen, 「ほら、やっぱり」 | Both drafts miss Mizore's focal reading of Nozomi's wait as instrumental. It is direct [A] support for MD MECH-01's appraisal (MOD, RR-MIZORE-06) |
| DP-07 | Y3_SPRING / Y3P | M→N, N→M | MD §0.6 item 7: **Nozomi shows** the pamphlet. ND: Mizore shows it; Nozomi stops at Niiyama's name | V08/S05 P0038-0045, Mizore-focal: Mizore brought it (「新山先生がくれた」); Nozomi's hand stops at Niiyama's name and a shadow crosses her face; Mizore, uneasy, says 「希美？」. Nozomi says she may apply, hedging 「まあ確定とちゃうけど」 | ND right. MD wrong on who holds what (MAT for knowledge: this is how Nozomi learns that Niiyama approached Mizore, which ND ties to her wound, P0810) |
| DP-08 | Y3_SPRING / Y3P | N→M | ND: widens the festival plan; misses Mizore's stiffening [C]; deflated when Mizore names no one. MD: Mizore stiffens when the plan is widened (035 †) | V08/S04 P0550-0556, Kumiko: Nozomi first asks Mizore's plans and says 「じゃあ一緒に行こうや」 (pair). Mizore's voice rises and her eyes widen; she answers 「希美がいいなら」. Nozomi then says 「でも二人だけじゃ物足りひんよな」 and widens. P0556: Kumiko sees Mizore stiffen and no sign that Nozomi notices. P0564-0566 as ND | Both drafts omit the **pair-first invitation** (MAT for ND MECH-06; RR-NOZOMI-01, RR-MIZORE-15). Not found in either draft; baseline readings and ledgers not checked |
| DP-09 | Y3_SPRING / Y3P | M→N | MD MECH-02: disclosure "never wins with Nozomi in a group setting". ND: Nozomi treats Mizore's music-college remark as a joke (P0542 [A]) | V08/S04 P0538-0543, Kumiko: asked why music college, in a room with Nozomi, Yuuko, Natsuki, Reina and Kumiko, Mizore answers 「希美が受けるなら、私も」. Nozomi laughs it off as 「みぞれなりのジョークやん」. Mizore falls silent. P0543: Kumiko's narration says Nozomi alone thinks it a joke [C]; Yuuko watches Nozomi anxiously | MD MECH-02 has an unregistered counterexample (MAT, RR-MIZORE-04). ND: utterance [A] correct, but the belief at P0543 is Kumiko's attribution [C], and a face-regulating deflection is a live rival given her own hidden plan [G] (MIN, RR-NOZOMI-14) |
| DP-10 | Y3_SUMMER_PRE / Y3P | M→N | MD: Mizore knows Nozomi tours many schools (039) | V09/S03 P0084-0086, Kumiko: 「希美はいろんな学校、見に行ってる」, said flatly to Reina and juniors | Supported; agreement |
| DP-11 | Y3_SUMMER_PRE / Y3P | N→M | ND: Nozomi says they were never especially close; wants ordinary friendship; fears Mizore dislikes her (N-OCC-034 [B]). MD: **absent** from §19 and §19.1 | V09/S03 P0647-0654, Kumiko: watching Mizore play with others feels strange; not especially close, so she does not know how to treat her; Mizore does not put thoughts into words; 「うち相手やとよそよそしい」 (but not with Yuuko or Kumiko); the solo does not mesh; 「ほんまはうちのこと嫌いなんちゃうか」. P0651: Kumiko's [C] that Mizore is one friend among many for her | ND right. MD omits the counterpart's view of Mizore's Nozomi-specific withholding (MAT, RR-MIZORE-05). Pair-level, see RA-08 |
| DP-12 | Y3_SUMMER_PRE / Y3P | N→M | ND §6, §11: Kumiko perceives that Nozomi does not notice Mizore's one wish (N-OCC-107 [C]) | V08/S04 P0165, Kumiko-focal thought | Correctly labelled [C] |
| DP-13 | Y3_BREAKTHROUGH / Y3R | M→N | Both: Mizore knows the mock-exam school; hears Nozomi lacks the talent and will sit for Natsuki's university; cannot see Nozomi grip her own wrist | V09/S04 P1253-1258, Kumiko: 「この前の模試で」; 「夏紀たちと同じ大学を受けようかな」; P1258 grip hidden from Mizore, with Natsuki watching | Agreement verified. Note that both drafts list this knowledge in states that begin earlier (see §5, PH-10) |
| DP-14 | Y3_BREAKTHROUGH / Y3R | N→M | MD §8: Nozomi **sees** Yuuko over Mizore's shoulder (P1281). ND: Kumiko's inference [C] | V09/S04 P1281: 「気づいたらしい」 | ND right; MD overstates (MIN, RR-MIZORE-09) |
| DP-15 | Y3_BREAKTHROUGH / Y3R | both | MD 055: 「嫌だった？」 after 「なんかキツイな」. ND: invitation to anger, credit-giving, tease (P1291) | V09/S04 P1287-1291: Nozomi answers the check-in with her own abort, 「嫌というか……いや、やっぱりなんでもな…」, then thanks Mizore | Both drafts flatten Nozomi's abort in direct dyadic exchange (MOD; RR-NOZOMI-11, RR-MIZORE-14) |
| DP-16 | Y3_BREAKTHROUGH / Y3R | both | MD §6: Mizore "feels Nozomi stiffen" [A]. ND: leaps into the hug, stiffens, ends it | V09/S04 P1292-1307, Kumiko: Mizore spreads her arms (P1292) and says 「……大好きのハグ」; Nozomi, finding it nostalgic (P1296), leaps in. After 「大好き」 she stiffens; Mizore's fingers dig into her back and she looks up uneasily, 「希美？」 (P1305). Nozomi redirects to the oboe (P1306) and gently pushes her back; Mizore nods silently (P1307) | ND right. MD's "feels" is interior under Kumiko focalization: [A] conduct, [C] 不安げ, [D] "feels" (MIN). MD omits the push-back and her silent acceptance |
| DP-17 | Y3_RETIRED_EXAM / RET | N→M | Both: Nozomi expects Mizore to decline for herself; Yuuko predicts she would accept from Nozomi | V10/S12 P0673-0681, Kumiko: Nozomi suggests inviting Mizore offhandedly; Yuuko objects; 「ちゃんと自分で断るでしょ」 / Yuuko 「希美の誘いやったら受けるよ」 / Nozomi 「少なくとも、いまはもう」 | Agreement. Nozomi explicitly models Mizore's **earlier** dependence as past, so she knows of the routing (supports ND §11). ND's "prediction confirmed" overstates (see JP-4) |
| DP-18 | GRADUATION / GRAD | N→M | MD 058 and §19: Nozomi denies Mizore's prospects **in thought** (†). ND: spoken aloud to Natsuki, regretted | V10/S01 P0034-0039, Nozomi-focal: Natsuki raises Mizore; 「否定の言葉が、無意識に口から」; Mizore absent | ND right; MD wrong (MOD, RR-MIZORE-07). Mizore never learns of it, a boundary both must keep |
| DP-19 | GRADUATION / GRAD | both | MD 059: 「大事な話」, hem tug, 「さっき、言いかけてた」 (generic repair, no threat). ND: photo pretext born of guilt **at having negated Mizore's prospects**; comfortable silence | V10/S01 P0067-0088, Nozomi-focal: P0070 she did not expect to be dodged (「はぐらかされるとは思っていなかった」) and reads Mizore as not caring about her frown. P0079: Mizore turns back to Nozomi only after Yuuko's gaze leaves her, and tugs her **セーラー服の裾**. P0080: 「希美、どうしたの？」. P0084: Nozomi has forgotten what she meant to say, sees Mizore waiting 「忠犬よろしく」, and is moved by 「過去の行いに対する後ろめたさ」. P0085: photo. P0088: 「……うれしい」 | Both flatten. Nozomi misperceives Mizore's attentiveness, and Mizore's check-in disproves it. ND over-specifies the guilt's object and omits P0070 and the 忠犬 perception (MOD, RR-NOZOMI-04, -05). MD omits P0080 (MOD, RR-MIZORE-08). ND O.7 says "sleeve"; the source says hem (MIN) |
| DP-20 | UNI1_V12 / UNIV | N→M | ND §13 and §9.2: sincere praise of Mizore's concert **to Mizore**, 「私は……なんか、懐かしかった」 | V12/S02 P0719-0733, Kumiko: the line cuts into the Yuuko–Natsuki quarrel **before** Mizore arrives (Mizore calls 「希美！」 and runs in at P0731-0732) | ND addressee error (MOD, RR-NOZOMI-06). MD 066, that she runs to Nozomi first, is supported |

## 4. Reciprocity and asymmetry findings

Classification: **AGREE**, **LEGIT** (legitimate divergence of perspective), **CONTRA** (the two models contradict each other), **FLAT** (an asymmetry the source shows that a model flattens), **SHARED-OMIT** (both miss it).

1. **RA-01 CONTRA — pamphlet holder (DP-07).** The source favours ND. MD's error also inverts a knowledge transfer: through Mizore's pamphlet, Nozomi learns that Niiyama approached Mizore and not her. That is ND's documented wound (P0810, via ND).
2. **RA-02 CONTRA — the graduation negation (DP-18).** The source favours ND. Under MD as written, a simulator could leak a Nozomi "thought" into Mizore's scene. Under ND it is a spoken remark to Natsuki in Mizore's absence.
3. **RA-03 CONTRA — dating of the "secret of three".** MD places it in Y2_PRECRISIS; ND (N-OCC-083) places it in Y2M. V13/S03 P0278 (Natsuki-focal): 「二年生の夏休み期間」, and it took place several times, in an empty classroom. The source favours MD. Its significance: Mizore's fears were confided to the three Minami survivors (P0284) during the very weeks Nozomi was petitioning to return. ND should index it to Y2R.
4. **RA-04 CONTRA — the V13/S05 after-party.** ND assigns N-OCC-086 to RET; MD assigns M-OCC-114 to GRADUATION. Both are the same post-performance party (V13/S05 P0001-0006). By ND's own rule (after the ceremony = GRAD) and section order (V13/S05 follows the V13/S04 graduation scene, where ND's own N-OCC-091 is "after the ceremony"), MD is right [D]. The ordering inside V13/S04 was not checked.
5. **RA-05 CONTRA (label) — "Nozomi sees Yuuko" (DP-14).** ND right; MD should mark it [C].
6. **RA-06 CONTRA (addressee and stage) — P0168 (DP-04).** ND right. The Y1 Yuuko question belongs in both models' knowledge tables: Yuuko knew of the omission in Y1, Nozomi was asked about it, and she barely remembers it in Y2.
7. **RA-07 FLAT in MD — Y2-winter programme routing (DP-05).** ND carries it, so for MD this is **integration** of evidence present in the counterpart draft. It qualifies MD MECH-04, which treats V07 curation as her own judgment, and MD §7.1. Bounded initiative in V07 still routes through Nozomi, so MD's valid range for Nozomi-routing (JHS → Y3_BREAKTHROUGH) is if anything strengthened, while its "adverse: programme criterion" entry is weakened.
8. **RA-08 FLAT in both — mutual under-estimation is the pair's core asymmetry.**
   - The source shows each girl believing she matters less to the other than she does:
     - Mizore: 「どうでもいい存在に違いない」 (V04/S10 P0043, Y1, focal); the instrumental reading of Nozomi's wait (V08/S01 P0009, Y3, focal); 「希美はいついなくなるかわからない」 (per MD 109).
     - Nozomi: Mizore is 「よそよそしい」 to her alone and may dislike her (V09/S03 P0652-0654, Y3P [B]).
   - Mizore's Nozomi-specific withholding (MD MECH-02) reaches Nozomi as coldness. Nozomi's widening (ND MECH-06) reaches Mizore as proof of being one of many.
   - MD lacks the Nozomi half. ND has it, but its "low salience through Y3P" allowance (§20, §23) partly flattens it: in Y3P she invites Mizore first (P0552), frets about Mizore's distance, and wants ordinary friendship.
   - Neither draft states the configuration. A paired simulation built from the drafts as written would produce one devoted and one indifferent party, which §19 of MD and §20 of ND both forbid in principle.
9. **RA-09 SHARED-OMIT — pair-first, then widen (DP-08).**
   - This is **recovery**: it is absent from both drafts; readings and ledgers were not checked.
   - The sequence: Nozomi's dyadic invitation → Mizore's visible delight and 「希美がいいなら」 → Nozomi widens ("two isn't enough") → Mizore stiffens (Kumiko [C]: Nozomi shows no sign of noticing) → "invite anyone you like" → 「……いない」 → Nozomi's self-mocking deflation.
   - It is the clearest single occurrence of the pair's asymmetry in an ordinary context, and it falsifies ND MECH-06's claim that pair-narrowing happens only under guilt.
10. **RA-10 LEGIT, unjuxtaposed — the hug ritual.** For Nozomi it is 「懐かしいな、それ」 (P1296), a game she evidently knew. For Mizore it marks never having been invited: 「誰とも、やらなかったから。……希美とも」, per MD 046 (not re-read here). The same ritual carries opposite histories. Both readings are legitimate. A joint model should hold them side by side, because Nozomi's leap into the hug answers Mizore's history without knowing it.
11. **RA-11 SHARED-OMIT — the direct channel depends on a contest deadline and witnesses.**
    - Both Mizore–Nozomi direct exchanges fall within two days of a Kansai contest:
      - V02/S04 opens on the eve (「明日の本番」, P0226), with the face-to-face flight; the repair follows in the same section;
      - V09/S04 is two days before (「明後日のコンクール」, P1303).
    - Kumiko and Natsuki witness both. Yuuko intervenes in both: she seizes Nozomi's collar (P0235) and holds Mizore at the repair (per MD), and she stands watching inside the hall (P1280) before breaking up the scene (P1307-1308).
    - MD names the "trusted witness" condition for Mizore's side only. ND names "being watched" for Nozomi's side only. Neither models the joint institutional and third-party condition.
12. **RA-12 SHARED-OMIT — symmetric lateral routing with shared custodians.**
    - Mizore discloses to Kumiko, Yuuko and Natsuki (the secret of three). Nozomi discloses to Kumiko and to Natsuki (「夏紀にだけは言うけど」, per ND N-OCC-039).
    - Natsuki holds both girls' secrets. Kumiko holds both camp confessions (Mizore's dawn talk and Nozomi's envy confession) and later relays the V10 invitation.
    - Each draft models its own subject's routing. Neither records that the pair's mutual ignorance is maintained by the same two custodians' silence.
13. **RA-13 FLAT in both — withholding is symmetric inside the dyad (DP-15).** MD treats protective abort-and-retract as Mizore's signature (MECH-02). At P1289 Nozomi aborts in answer to Mizore's own check-in. Nozomi's answer to 「大好き」 is a redirection, and Mizore's to being pushed back is silence (P1306-1307).
14. **RA-14 AGREE (verified) — the Kansai-eve core.** Verified at source:
    - Mizore's knowledge of the mock exam (P1253);
    - Nozomi's teeth-smile with [C] attribution (P1255, per ND);
    - 「夏紀たちと同じ大学を受けようかな」 (P1257) and the hidden wrist grip (P1258);
    - retraction and gratitude (P1279);
    - 「怒っていい」 and 「怒れない」 (P1282-1283);
    - Mizore's thanks for their first meeting and Nozomi's 「なんもしてへん」 (P1298-1302);
    - Nozomi's respect and support vow (P1303);
    - 「大好き」 redirected to the oboe (P1304-1306).

    Both drafts index the founding occurrence the same way from opposite self-reports: Nozomi spoke first (V02/S03 P0166 [B, Nozomi]; V09/S04 P1302 [B, Mizore]). The label divergence (Nozomi's 幼馴染み in Y2, her "never especially close" in Y3P, Mizore's 「違う」 in Y1 per both drafts) is LEGIT and both drafts keep it.
15. **RA-15 FLAT in both — GRAD misperception pair (DP-19).**
    - Nozomi believes Mizore has not noticed her change (P0070). Mizore asks 「希美、どうしたの？」 (P0080).
    - Nozomi experiences Mizore as waiting "like a faithful dog" (P0084) and acts from guilt over past conduct. Mizore receives the photo invitation with 「……うれしい」.
    - MD reads P0082 as "generic repair, no threat"; with P0080 in view it is the second of two welfare checks.
16. **RA-16 FLAT in MD — Asuka's gatekeeping is partly institutional.**
    - MD §0.3 and §0.6 say "to protect Mizore". V02/S03 P0544 (Kumiko, Asuka speaking) adds "the band's important oboist", with the return timed to the end of the contest.
    - ND cites a later compound account (V03/S04 P0295-0300), which I did not open, but says it was told "only later". Asuka already gave Kumiko the core in V02 (P0544, P0550).
    - The Y2 reunion's timing was set by the contest calendar and a senior's triage. That is a third-party and institutional dependency neither draft states as a pair condition.
17. **RA-17 LEGIT — the *Liz* recasting converges.** In MD, Mizore plays the bird who accepts Liz's choice (Nozomi decides; Mizore flies). In ND, Nozomi concedes that she is Liz and Mizore is the bird (P0826, per ND). The two recastings are mutually consistent, and Kumiko's earlier casting of Nozomi as the bird (V08/S04 P0166) is correctly kept as Kumiko's.

## 5. Phase table

Relationship phases are given in story order. "MD idx" and "ND idx" are each draft's state labels. ✓ = consistent and not backported; ✗ = defect.

| Phase | valid_from | valid_until | Triggering occurrence(s) | MD idx | ND idx | Check |
|---|---|---|---|---|---|---|
| PH-0 Founding | JHS (undepicted) | JHS3 | Nozomi speaks to friendless Mizore and brings her into the band; [B] from both sides | §18.1 (013) | MS (N-OCC-014) | ✓ |
| PH-1 Captain and silent follower | JHS3 summer | Kitauji entry | Exhortation to reach nationals; Mizore's nod (V02/S01) | JHS3 | MS | ✓ (both treat the "promise" origin as HYP) |
| PH-2 Co-entry | Y1 April | Y1 quit day | Mizore joins for Nozomi (V13 flashback) | Y1_APRIL | Y1 | ✓ |
| PH-3 Rupture | Y1 summer | — | Nozomi quits without telling Mizore; Mizore learns from a senior; Yuuko had asked Nozomi about it (V02/S03 P0166) | Y1_QUIT_DAY | Y1 → OUT | ✗ ND N-OCC-099 labelled Y2M (DP-01); both should record Yuuko's Y1 question (RA-06) |
| PH-4 Unacknowledged estrangement | Y1 autumn | Nozomi's Y2 July petition | Undepicted; Mizore practises as "insurance" (MD); Nozomi outside the band (ND) | (interval) | OUT | ✓ |
| PH-5 Return attempt; avoidance unknown to Nozomi | Y2 July | V02/S04 P0228 | Daily petitions; Asuka's gatekeeping for Mizore and the contest (P0544); Mizore's flight at the flute (V02/S02); secret of three in summer vacation (V13/S03 P0278) | Y2_PRECRISIS | Y2R | ✗ ND dates the secret of three to Y2M (RA-03) |
| PH-6 Avoidance made visible | V02/S04 P0228 (eve of Y2 Kansai) | the repair | Face-to-face flight; Nozomi frozen; Yuuko seizes her | **not indexed** | Y2R (N-OCC-017) | ✗ MD missing (RR-MIZORE-02). Neither draft has a boundary at P0228, where Nozomi's knowledge changes |
| PH-7 Light repair, unequal heat | V02/S04 repair | Y2 Kansai result | Mizore's question; Nozomi's light apology; Mizore denies misreading; Kumiko [C] unequal heat | Y2_REPAIR | Y2R | ✓ content; ND has no internal boundary but handles "after the repair" in §18 |
| PH-8 Surface normality; routing active | Y2 autumn | Y3 spring | Café decline (V04/S11); Mizore includes Nozomi's requested works (V07/S01 P0520-0522) | Y2_AUTUMN, Y2_WINTER_CHAIR | Y2M | ✗ MD omits the V07 routing (RA-07) |
| PH-9 Latent divergence | Y3 April | Mizore's reframe (V09/S04 P0668) and Nozomi's exposure (P0730) | Pamphlet (V08/S05); pair-then-widen and the "joke" (V08/S04); school tours known (V09/S03 P0086); Nozomi's distance complaint (V09/S03 P0652-0654); two hidden tracks (ND) | Y3_SPRING, Y3_SUMMER_PRE | Y3P | ✗ MD pamphlet error (RA-01); MD omits P0538-0540 and P0650-0654; both omit P0552 |
| PH-10 Split crisis, separate confidants | P0668 (Mizore) / P0730 (Nozomi) | P1243 | Reframe and solo; Nozomi's breakdown and confession to Kumiko; Nozomi's jealousy confession to Natsuki (order [G], per ND) | Y3_BREAKTHROUGH (from P0668) | Y3R (from P0730) | LEGIT offset (different triggers). But see PH-11 |
| PH-11 Confrontation and asymmetric declaration | V09/S04 P1244 (two days before Kansai, P1303) | P1309 | Mock-exam disclosure; plan and wrist grip; grievance and retraction; mutual aborts; 「大好き」 → oboe; push-back | inside Y3_BREAKTHROUGH | inside Y3R | ✗ **shared**: neither draft has a state boundary here. MD lists "knows Nozomi will not take the music path (P1257)" for a state that starts at P0668; ND lists "knows Mizore's grievance and love" for a state that starts at P0730. Both risk backporting post-confrontation knowledge into the camp scenes (RR-MIZORE-13, RR-NOZOMI-03). MD §23.1 partly compensates; ND does not |
| PH-12 Decoupling | Y3 Kansai result | V10/S12 | Mizore keeps the oboe as Nozomi's gift (V09/S05); Nozomi predicts autonomy; invitation via Kumiko; refusal | Y3_POST_KANSAI, Y3_RETIRED_EXAM | Y3R → RET | ✓, but ND overstates its prediction (JP-4) |
| PH-13 Four friends | Y3 January | Graduation and after | Outings; ferris-wheel account; GRAD morning (P0067-0088) | Y3_RETIRED_EXAM, Y3_POST_ACCEPTANCE, GRADUATION | RET, GRAD | ✗ V13/S05 party state conflict (RA-04); GRAD guilt object (DP-19) |
| PH-14 Separate institutions | University entrance | End of corpus | V12 concert (Mizore runs to Nozomi); V14 trip (Nozomi tugs Mizore's sleeve) | UNI1_V12, UNI1_V14 | UNIV (mainline / end-state) | ✓ boundaries; ✗ ND addressee at V12 P0720 (DP-20) |

**Backporting check.**
- Neither draft backports intimacy or reconciliation across a published-state boundary. Both keep the V13 present frame out of V10 and the V14 licence and sleeve-tug out of V12.
- The defects are within-state: PH-6 and PH-11.
- There is also one retrospective claim: ND §18 loads "in retrospect she knew Mizore had always been waiting" (a Y3R self-report, P0824) into Y3P knowledge (RR-NOZOMI-15).

## 6. Joint predictions

For each situation: what each draft predicts for its own subject, what it implies for the counterpart (MD §19.1; ND §19 and O.7), whether the four predictions cohere, and the third parties or institutions involved.

| # | Situation (states) | MD → Mizore | MD → Nozomi | ND → Nozomi | ND → Mizore | Coherent? | Third party / institution |
|---|---|---|---|---|---|---|---|
| JP-1 | **Ordinary.** Y3 spring morning; Nozomi has run ahead and asks Mizore to unlock (Y3_SPRING / Y3P) | Brief 「……うん」; countdown dread; possible aborted question (033) | Constructed brightness | Eager to play, bright, wants to practise together (N-OCC-102) | No mechanism for perceiving Mizore's inner reaction | Coherent at the surface. Both miss Mizore's focal deflation (V08/S01 P0009), so the pair model under-predicts the asymmetry | The tacit key rule only |
| JP-2 | **Ordinary.** Y3P planning a festival outing with Yuuko and Natsuki present | Stiffens when widened; 「……いない」 (035 †) | Widens | Widens to the group; offers Mizore "anyone"; deflates (MECH-06) | — | Mutually coherent but **both wrong at the opening**: the source has a dyadic invitation first (P0552) and Mizore's visible delight. ND MECH-06 forbids an unforced pair invitation | Natsuki raises the festival; Yuuko and Natsuki are the widening targets |
| JP-3 | **High-stakes, group.** Y3 spring; a junior or Kumiko asks Mizore, with Nozomi present, why she is applying to music college | MECH-02: no disclosure with Nozomi in a group; §23.2 suggests 「……さあ、知らない」-type evasion | — | Laughs it off as Mizore's joke (N-OCC-028) | Presupposes a sincere statement to deflect | **Incoherent.** ND's predicted conduct needs a Mizore output that MD forbids. The source (V08/S04 P0538-0540) has Mizore state the bare rule. Fix: for a direct factual question about her plan, MD MECH-10 (literal uptake) outranks MECH-02 (RR-MIZORE-04) | Questioner; Yuuko's anxious watching (P0543) |
| JP-4 | **High-stakes.** Retired; Nozomi herself, face to face, invites Mizore to a retirees' ensemble (Y3_RETIRED_EXAM / RET) | NO_DIAGNOSTIC_OPPORTUNITY; decoupling makes a short refusal with thanks plausible but unproven | Expects her to refuse if it hinders (062) | Proposes lightly; leaves consent to Mizore; would not press (N-OCC-045) | "Will choose for herself, a prediction confirmed" | Compatible on refusal, but ND claims a confirmation the source does not give: the real invitation came through Kumiko with an exit pre-supplied (per MD 063). Yuuko's rival prediction (P0677) stays live. Keep [G] | Retirement status; exam schedule; the ensemble contest's "until March" horizon; Kumiko as relay; Yuuko as counter-predictor |
| JP-5 | **High-stakes, ritual.** Graduation morning; Mizore returns from a private talk with Yuuko; Nozomi asks about it | 「大事な話」 with partial telling; hem tug; 「さっき、言いかけてた」; 「……うれしい」 | Feels dodged (059 [C]) | Comfortable silence; territorial jolt; photo invitation **out of guilt at negating Mizore's prospects** | — | Outcome coherent (photo, acceptance). Mechanism incoherent: ND makes the invitation contingent on a remark Mizore never heard, whereas the source gives guilt over past conduct plus Mizore's expectant waiting (P0084). MD lacks the welfare check (P0080) that disproves Nozomi's belief (P0070) | Yuuko: Mizore waits until Yuuko's gaze leaves her (P0079); the Yuuko–Natsuki byplay; the ceremony |
| JP-6 | **Ordinary, public.** University; after Mizore's concert, with Yuuko, Natsuki and Kumiko (UNI1_V12 / UNIV) | Runs to Nozomi first calling her name; thanks everyone in a clear voice (066) | — | Sincere, brief praise "to Mizore" (懐かしかった); hair left down | Not distant, not deferential | ND's addressee is wrong (the line comes before Mizore arrives, P0720 vs P0731). Nozomi's actual response to Mizore's arrival is not established in either draft or in my windows. Abstain | Yuuko's barrette offer; Kumiko as focalizer |

**Dependence summary.**
- No high-stakes pair occurrence in the sampled corpus is purely dyadic. Each depends on at least one of the following:
  - Kumiko (confidant to both, relay, witness);
  - Natsuki (custodian of both girls' secrets; watcher at P1258);
  - Yuuko (guardian; collar-grab; counter-predictor; Mizore manages her gaze at P0079);
  - Asuka (Y2 gatekeeper);
  - Niiyama (the pamphlet trigger and the reframe);
  - the contest calendar (both direct exchanges fall within two days of Kansai) and retirement status.
- A joint simulator should refuse to stage a Mizore–Nozomi confrontation or repair without a stated institutional deadline and witness set, or should flag it as out of the evidenced range.

## 7. Required revisions and obligations

Classification after each item: MATERIAL_CORRECTION / NEW_COUNTEREXAMPLE / INCREASED_SPECIFICITY / ADDED_CONTEXT. "Integration" means the evidence is already present in the counterpart draft; "recovery" means it is absent from both drafts (baseline readings and ledgers not checked).

### 7.1 Required revisions — Mizore draft (author: Mizore integrator)

- **RR-MIZORE-01 (MAT; MATERIAL_CORRECTION; integration).** §0.6 item 7 and dependent prose: Mizore, not Nozomi, brings Niiyama's pamphlet. Nozomi reads it, stops at Niiyama's name, and says she may apply, hedged (V08/S05 P0038-0045, Mizore-focal). Record this as the moment Nozomi learns that Niiyama approached Mizore.
- **RR-MIZORE-02 (MAT; MATERIAL_CORRECTION + NEW_EVIDENCE for MD; integration from ND N-OCC-017).**
  - Index the face-to-face flight (V02/S04 P0228-0236, Kumiko-focal; eve of the Y2 Kansai contest, P0226) as its own occurrence.
  - Correct §0.6 item 4, which makes the flute flight the precursor of the classroom hiding.
  - In Y2_PRECRISIS, bound "Nozomi does not know she is avoided" (102 P0550) to the period before P0228. After it she knows Mizore fled, not why (P0235 [C]).
  - Add Yuuko's collar-grab to §19 (Yuuko → Nozomi on Mizore's behalf).
- **RR-MIZORE-03 (MAT; NEW_COUNTEREXAMPLE to MECH-04's "adverse: programme criterion"; integration from ND N-OCC-023).**
  - Y2_WINTER_CHAIR, MECH-04 and §7.1: her programme criteria explicitly include Nozomi's wishes (V07/S01 P0520, P0522), alongside her own (P0518). Nozomi's requests are named at P0250.
  - Move this to MECH-04 Supporting.
  - Restate "her own judgment wins for programme sense" as "own wants plus Nozomi's wishes plus performer welfare (029)". The stamina objection (029) stays as her own criterion.
- **RR-MIZORE-04 (MAT; NEW_COUNTEREXAMPLE; recovery for MD).**
  - MECH-02 says it "never wins with Nozomi in a group setting". V08/S04 P0538-0540: asked why music college, with Nozomi present, she states 「希美が受けるなら、私も」. Nozomi recasts it as a joke and Mizore falls silent (P0542-0543).
  - Bound MECH-02 to fears, grievances and suspicions. State that a direct factual question can draw the bare rule through the literal channel (MECH-10).
  - Revise the disconfirmer and the §23.1 row "Nozomi mentions the future (≤ Y3_SUMMER_PRE)". Add Nozomi's joke to §19.1.
- **RR-MIZORE-05 (MAT; ADDED_CONTEXT; integration from ND N-OCC-034).**
  - Add to §19 and §19.1 (Y3 row) Nozomi's Y3 account to Kumiko (V09/S03 P0647-0654 [B]): never especially close; Mizore does not voice her thoughts; she is よそよそしい toward Nozomi but not toward Yuuko or Kumiko; the solo does not mesh; Mizore may dislike her.
  - Cite it in MECH-02 recipient conditioning as counterpart-side corroboration that the withholding is Nozomi-specific and reads to Nozomi as coldness (RA-08).
- **RR-MIZORE-06 (MOD; INCREASED_SPECIFICITY; recovery).**
  - Add V08/S01 P0007-0009 (Mizore-focal): she hopes Nozomi waited for her; at the key request she thinks 「ほら、やっぱり」. This is [A] support for MECH-01's appraisal (being one of many, valued for use) and for §6.
  - In §14 and §17, note that the morning practice is requested by Nozomi (「はよ一緒に練習しよ」, P0010).
- **RR-MIZORE-07 (MOD; MATERIAL_CORRECTION; integration).** M-OCC-058 and §19: Nozomi's negation of Mizore's professional prospects is **spoken** to Natsuki, unintended and regretted. Natsuki raised Mizore's name (V10/S01 P0034-0039, Nozomi-focal). Mizore is absent and never learns of it. Change [C] "thought" and the † mark.
- **RR-MIZORE-08 (MOD; NEW_EVIDENCE for MECH-07; recovery).**
  - GRADUATION and MECH-07: add 「希美、どうしたの？」 (V10/S01 P0080). Also add P0079: she turns back to Nozomi only after Yuuko's gaze leaves her.
  - Note the counterpart misperception at P0070 (Nozomi thinks Mizore has not noticed).
  - Recount MECH-07 as five check-in questions. Weaken the "generic repair" rival for P0082, which follows a welfare question.
- **RR-MIZORE-09 (MIN; MATERIAL_CORRECTION of label).** §8 and 055: Nozomi's noticing Yuuko at P1281 is Kumiko's inference (「気づいたらしい」) and should be [C]. §6 at P1305: Mizore's "feeling" the stiffening is [D]. The [A] content is her fingers digging into Nozomi's stiffened back and her uneasy 「希美？」; 不安げ is [C].
- **RR-MIZORE-10 (MIN; INCREASED_SPECIFICITY).** §0.6 item 8 and RS-10: the interval is stated — the contest is 「明後日」 (P1303). Add that Nozomi ends the hug by gently pushing her back and Mizore nods silently (P1307).
- **RR-MIZORE-11 (MIN; MATERIAL_CORRECTION).** §19.1 Y2 row and §21 #1: P0168 is Nozomi's recalled reply to Yuuko's Y1 question (V02/S03 P0166-0168). Record in Y1_QUIT_DAY knowledge context that Yuuko knew of the omission in Y1.
- **RR-MIZORE-12 (MIN; ADDED_CONTEXT).** §0.3 and §0.6: Asuka's V02 reason includes protecting "the band's important oboist" until the contest is over (V02/S03 P0544) and Nozomi's unawareness (P0550). "To protect Mizore" alone over-resolves it. ND cites a later compound account (not checked here).
- **RR-MIZORE-13 (MAT, shared with RR-NOZOMI-03).** Introduce a boundary at the Kansai-eve confrontation (V09/S04 P1244, or P1257 for the plan), or tag each post-confrontation knowledge item with valid_from. Today Y3_BREAKTHROUGH (from P0668) lists knowledge first acquired at P1257.
- **RR-MIZORE-14 (MIN; ADDED_CONTEXT).** 055: record that Mizore's 「嫌だった？」 draws Nozomi's own abort (「いや、やっぱりなんでもない」, P1289) and thanks, not a repair.
- **RR-MIZORE-15 (MOD; ADDED_CONTEXT; recovery).** 035: record Nozomi's initial dyadic invitation (V08/S04 P0550-0552) and Mizore's visible delight and 「希美がいいなら」 (P0553-0554) before the widening and stiffening (P0555-0556). This is the ordinary-context occurrence of RA-08.

### 7.2 Required revisions — Nozomi draft (author: INT-NOZOMI)

- **RR-NOZOMI-01 (MAT; NEW_COUNTEREXAMPLE; recovery).**
  - MECH-06, §11, §20 and §23: Nozomi opens with a dyadic invitation to Mizore on her own initiative, with no guilt in play (「じゃあ一緒に行こうや」, V08/S04 P0552). Three paragraphs later she widens it (「でも二人だけじゃ物足りひんよな」, P0555).
  - The draft's disconfirmer ("narrowing to an exclusive pair on her own initiative without guilt") is met in the opening position.
  - Restate the mechanism as "pair-open, then widen" for this occurrence. Revise "narrowing occurs once, under guilt".
- **RR-NOZOMI-02 (MAT; NEW_COUNTEREXAMPLE to the low-salience allowance; partly integration).**
  - §11, §20 and §23 allow "low salience of Mizore" through Y3P. Register as adverse:
    - the pair invitation (P0552);
    - her fretting that Mizore is distant toward her alone, that the solo does not mesh, and that Mizore may dislike her (V09/S03 P0647-0654);
    - her Y2 description of them as long-time close childhood friends (V02/S03 P0166);
    - Asuka's report that she thinks them close (V02/S03 P0550 [C]).
  - Either bound low salience to Y1, where the support is her impersonal account plus others' perceptions, or keep it [G] with these entries. For Y3P the better-supported reading is "salient, perceived as distant, not understood" (RA-08).
- **RR-NOZOMI-03 (MAT, shared with RR-MIZORE-13).** Y3R combines two knowledge regimes: P0730-P1243 (exposure and confessions; Mizore's grievance and love not yet heard) and P1244 onward (knows that Mizore saw the mock-exam form; has heard 「ずっといま」 and 「大好き」). Split the state, or give §18's "knows Mizore's grievance and love" a valid_from of P1244. Mirror this in §23's Y3R recipe.
- **RR-NOZOMI-04 (MOD; MATERIAL_CORRECTION).**
  - N-OCC-065, MECH-04 and MECH-06: the photo invitation comes from 「過去の行いに対する後ろめたさ」 (V10/S01 P0084). The object of the guilt is unspecified [G] (Y1 omission, Y3 lie, or the morning remark). "Guilt at having negated Mizore's prospects" over-specifies.
  - Also record that she had forgotten what she meant to say (P0084) and that she sees Mizore waiting 「忠犬よろしく」. This is a Nozomi → Mizore perception at GRAD.
- **RR-NOZOMI-05 (MOD; ADDED_CONTEXT; recovery).** GRAD: add P0070. She did not expect Mizore to dodge and reads Mizore as unconcerned by her frown, after which Mizore asks 「希美、どうしたの？」 (P0080). Her model of Mizore at GRAD includes an expectation of transparency and a misreading of Mizore's attentiveness.
- **RR-NOZOMI-06 (MOD; MATERIAL_CORRECTION).** §13 (Mizore, UNIV) and the §9.2 markers: 「私は……なんか、懐かしかった」 (V12/S02 P0720) is said to Yuuko, Natsuki and Kumiko before Mizore arrives (P0731-0733). Remove it as a Mizore-directed realization. "Praise" is an interpretation of a nostalgia remark [D].
- **RR-NOZOMI-07 (MIN; MATERIAL_CORRECTION).** O.7 and §9.2: the V10/S01 P0079 tug is on Nozomi's セーラー服の裾 (hem), not her sleeve. Restate the "reversed sleeve-tug" contrast accordingly. V04/S11 P0124 was not checked.
- **RR-NOZOMI-08 (MOD; MATERIAL_CORRECTION of state labels).**
  - N-OCC-099 (V04/S10 P0043) is Y1 summer, not Y2M.
  - N-OCC-083 (secret of three) is Y2 summer vacation (V13/S03 P0278), i.e. Y2R, not Y2M.
  - N-OCC-086 (V13/S05 P0003) is the post-performance party in the section after the graduation scene: GRAD by the draft's own rule, aligned with MD 114. Verify the V13/S04 ordering.
  - Update §18 (Y2M "does not know" items) and §22.
- **RR-NOZOMI-09 (MOD; MATERIAL_CORRECTION).** N-OCC-023: the titles are in the source (『アルメニアンダンス・パート１』, 『カンタベリー・コラール』, V07/S01 P0250). Record them as an explicit request on one occasion. Record in §19 (reverse conditioning) that Mizore routes the programme through these wishes (P0520, P0522).
- **RR-NOZOMI-10 (MIN; MATERIAL_CORRECTION).** O.6 and MECH-07: Asuka gave Kumiko the core reason already in V02 (V02/S03 P0544: Mizore's trauma and the band's oboist; P0550: Nozomi does not dream she is avoided). Revise "told only to Kumiko, later".
- **RR-NOZOMI-11 (MIN; ADDED_CONTEXT; recovery).** N-OCC-043: add P1287-1289. To Mizore's 「嫌だった？」 she answers with her own abort, then thanks her. This is relevant to MECH-01 (face toward Mizore cracks verbally, then is restored) and to RA-13.
- **RR-NOZOMI-12 (MIN; label).** O.2 and MECH-06: "Mizore's inviting [Ririka] threatens Nozomi's standing with Mizore" is unlabelled inference. Mark it [D] with rivals: discomfort at her own maxim being applied back to her, or at Ririka specifically. The cheek twitch and crumpled rag reach us through Kumiko's narration.
- **RR-NOZOMI-13 (MIN; label).** §18 RET "a prediction confirmed": the test is partial. The invitation reached Mizore via Kumiko with an exit pre-supplied (per MD 063), and Nozomi's learning of the outcome is not shown in the windows read. Align with MD MECH-04's confounds.
- **RR-NOZOMI-14 (MIN; label).** N-OCC-028: the utterance treating Mizore's statement as a joke is [A]. That she believes it a joke is Kumiko's attribution (P0543 [C]). Keep a face-regulating deflection, given her own hidden plan, as a [G] rival.
- **RR-NOZOMI-15 (MIN).** §18 Y3P: "in retrospect she knew Mizore had always been waiting" (P0824) is a Y3R retrospective self-report [B]. Do not load it into live Y3P knowledge without that caveat.

### 7.3 Obligations for held models (future run; no edits)

- **OBL-KUMIKO-01.**
  - The held Kumiko monograph treats the Mizore/Nozomi matter as near-overreach and moral questioning (V09/S04 P0481-P0553 and general statements). A locator search found no citation of three scenes: Nozomi's pool-side account to her (V09/S03 P0646-P0656), Nozomi's envy confession to her (V09/S04 P0800-P0856, per ND), or her relay of the retirees' invitation (V10/S12 P0712-P0740, per MD).
  - A future run should model Kumiko as the pair's **dual confidant and relay**, who holds both sides' disclosures and withholds each from the other.
  - Her verdicts about Nozomi (V08/S04 P0165; V09/S03 P0651; V02/S04 P0380 per MD) should be kept as her perceptions. Both drafts now consume them as [C].
- **OBL-ASUKA-01.** The held Asuka monograph's Nozomi-gatekeeping mechanism rests on V02 (V02/S02 P0538-P0554; V02/S03 P0538-P0560). That is consistent with V02/S03 P0544 and P0550 as checked here: Mizore's destabilisation plus her indispensability as oboist. ND cites a later compound account (V03/S04 P0295-P0300), including Asuka's own nationals motive, which the held monograph does not cite by locator. This audit did not open it. A future run should verify it and, if confirmed, integrate it into the Nozomi row.
- **OBL-REINA-01.** A name search of the held Reina monograph found no Mizore or Nozomi content. Reina's camp challenge to Mizore (V09/S04 P0269-P0285, per MD) and her reading of Nozomi's jealousy (V09/S04 P0312, P0326; ND finder-only) are absent. A future run should check them and add them as Reina conduct and perception.
- **OBL-SHUUICHI-01 (low priority).** No Mizore or Nozomi content found. ND relies on Shuuichi's report of Nozomi's cram school (V09/S03 P0285-P0287, finder-only). A future run should record it if verified.

## 8. Verdict

**PASS_WITH_REQUIRED_REVISIONS (configuration), not yet fit for joint two-person simulation.**

- **Where the configuration holds.** Each draft is careful on its own:
  - the decisive Kansai-eve sequence agrees and is source-verified (RA-14);
  - the *Liz* recasting converges (RA-17);
  - published-state boundaries are respected;
  - both drafts forbid a symmetric love declaration and keep the "promise" as HYP.
- **Where it does not hold.** Run together, the models contradict each other at six points, and the source decides each:
  - pamphlet holder, the spoken negation, P1281 and P0168 favour ND;
  - the secret-of-three dating and the V13/S05 state favour MD.
- **Material flattenings.** Three in MD: V07 programme routing, Nozomi's perception of Mizore's distance, and the group disclosure at V08/S04 P0540. Two in ND: the pair-first invitation, and the low-salience allowance against the Y3P evidence.
- **Shared defects.** No state boundary at the confrontation (PH-11), and no joint model of the deadline-and-witness condition under which the pair ever speaks directly (RA-11).
- **Most important pair-level correction (RA-08).** The source's asymmetry is not one devoted and one indifferent party. It is **mutual under-estimation**: Mizore's Nozomi-specific withholding reads to Nozomi as coldness, and Nozomi's widening reads to Mizore as proof of being one of many.
- **What closes the audit.** Resolving the MAT items: RR-MIZORE-01 to -05 and -13; RR-NOZOMI-01 to -03.
