---
title: "REV-X-NATSUKI — adversarial and name-and-reference review of the Nakagawa Natsuki monograph draft 0.1"
artifact_id: REV-X-NATSUKI
artifact_type: macrp_adversarial_review
run_id: HIBIKE-MACRP-2026-12-A
participant_role: "Reviewer B — adversarial and name-and-reference (protocol §10.1; handoff §15.6)"
subjects: [Nakagawa Natsuki]
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
reviewed_artifact:
  path: "<working plane>/drafts/NATSUKI/HIBIKE_NATSUKI_CHARACTER_MONOGRAPH.md"
  sha256: ea18fa3216de1e8eec85f4e589ae17a28eca2c043ff6b85d7ab070cfbdba988c
companion_files_read:
  - path: "drafts/NATSUKI/INT-NATSUKI_RECONCILIATION.md"
    sha256: 640958f117d5fb07febc7d654beb050801ee07ac07ec6620378a3622934060fd
  - path: "drafts/NATSUKI/INT-NATSUKI_LEDGER_CHANGES.md (lines 1-140 only)"
    sha256: adddf16bec2c1ab3394798646d024a96ff048d27038cd08f0420d33d1f537501
---

# REV-X-NATSUKI — adversarial and name-and-reference review

Locators use `HIBIKE-VXX / SNN / P####`, shortened to `VXX/SNN/P####`. "The draft" is the monograph; "the record" is `INT-NATSUKI_RECONCILIATION.md`. Labels [A]–[G] follow the draft's §1. Japanese cues are kept short.

## 1. Receipt

**Role.** Participant REV-X-NATSUKI, Reviewer B (adversarial, name-and-reference), run HIBIKE-MACRP-2026-12-A, stage 4. I did not write the draft.

**Context separation.** I worked in my own subagent context. I received no diagnosis from the integration author or from other reviewers. I did not open `coordinator/`, `probes_custody/`, any file in `findings/` (apart from writing this file), any other draft, the web or git.

**Packets verified (SHA-256 matched before reading).**
- `packets/COMMON_PACKET_W2.md` (40eb9593…0c1); `packets/COMMON_PACKET.md` (52dc497c…b31); `packets/AMENDMENT_A1.md` (da9f892a…bf08); `packets/AMENDMENT_A3.md` (f9b76c8a…f642); `packets/REV-X-NATSUKI.md` (15e41ed5…f99).
- `packets/AMENDMENT_A4.md` (f4c38a14…fb8), delivered by the coordinator mid-task; verified and applied from that point.
- The draft (ea18fa32…988c) matched before review.

**Other packet material seen.** A directory listing of `packets/`. To resolve my brief's references "paths as for Reviewer A" and "front matter as for Reviewer A", I grepped `packets/REV-F-NATSUKI.md` and `packets/REV-S-NATSUKI.md` for role and front-matter lines and read `REV-F-NATSUKI.md` lines 10-14 and 30-32 only (input paths and front-matter fields). I read no other brief.

**Governance read (read-only).**
- `MANGA_ANIME_MULTI_AGENT_CHARACTER_RECONSTRUCTION_PASS_PROTOCOL.md` §7–§10.1.
- `MANGA_ANIME_ANALYTICAL_HANDOFF_AND_INTEGRATION_CONTRACT.md` §15 (including §15.6).
- `GENERIC_CHARACTER_RECONSTRUCTION_METHOD.md` §14–§19 and part VII (failure modes).

**Baseline artifacts.** None opened. My checks run against the source, not against baseline prose.

**Companions.** The record, read in full. The ledger change set, lines 1-140 only (scope rules and LC-CS-01 to LC-CS-11).

**Source reading.** All windows are full paragraphs, opened through a helper that logs ranges (`_scratch/REV-X-NATSUKI/readlog.tsv`).

*Before A4 arrived* (W2 §2 bound):
- V13/S02/P0695-0732 (38) and V13/S02/P0739-0786 (48).
- V12/S03/P0566-0574; V12/S04/P0353-0356, P0440-0446.
- V02/S02/P0586-0594; V03/S04/P0294-0299, P1349-1354; V03/S03/P0728-0735; V09/S05/P0334-0340.

*After A4* (located paragraph, about ±5 paragraphs):
- V01/S05/P0116-0121
- V02/S04/P0081-0085, P0088-0094, P0098-0103
- V04/S04/P0049-0053; V04/S11/P0095-0099; V04/S12/P0016-0022
- V07/S02/P0339-0346
- V08/S02/P0267-0271; V08/S04/P1194-1200, P1225-1233, P1276-1282
- V09/S04/P0493-0500, P0760-0770, P0782-0789; V09/S05/P0351-0358
- V10/S01/P0045-0050; V10/S09/P0051-0054; V10/S13/P0064-0069
- V13/S02/P0084-0090, P1034-1040
- V13/S03/P0057-0061, P0165-0170, P0296-0301
- V13/S04/P0348-0355, P0441-0448, P0509-0514, P0723-0730, P0731-0734, P0737-0745, P0759-0769
- V13/S05/P0027-0032

**Disclosure on A4.** Three post-A4 windows in V13/S04 (P0723-0730, P0731-0734, P0737-0745) were each centred on a separate load-bearing locator (P0726, P0733, P0741). Being adjacent, they cover 21 paragraphs of one scene. I stopped there.

**Totals (paragraphs read / volume total).**

| Volume | Read | Share |
|---|---|---|
| V01 | 6 / 3004 | 0.2% |
| V02 | 27 / 2645 | 1.0% |
| V03 | 20 / 3073 | 0.7% |
| V04 | 17 / 2186 | 0.8% |
| V07 | 8 / 1658 | 0.5% |
| V08 | 28 / 3308 | 0.8% |
| V09 | 42 / 3213 | 1.3% |
| V10 | 16 / 2366 | 0.7% |
| V12 | 20 / 3315 | 0.6% |
| V13 | 177 / 2760 | 6.4% |

**Line-level searches.** These are grep hits, with output truncated to 60–140 characters.
- Per-section counts of 夏紀/中川 in all fourteen volumes.
- Truncated 夏紀/中川 hits in:
  - V04/S04, S11;
  - V08/S02;
  - V09/S01, S06;
  - V10/S09, S11;
  - V11;
  - V12/S03, S04;
  - V14/S01, S13, S14.
- 高坂さん in V02–V14; 麗奈/高坂 in V13, V14/S07 and V12/S02.
- V02 なんとも思わん / 遠くから / 罪滅ぼし / 不完全燃焼.
- Key words in V08/S04/P1100-1299.
- V07/S02 夏紀/あすか.
- 泣いとる in V10; V10/S13 卒業 / 手紙.
- 慇懃 in V13.
- Kumiko address forms in V01–V03.
- 奏 (Kanade) in V13 and V14/S07: no hits.
- Mock-polite forms (ドーモ, サマ, みぞれサン) in V08–V14.
- いい人 in V13.

**Read order.** I read the draft and the record before any source window. Source reading was verification and counterexample search, not first reading.

**Probe material seen.** None.

**Amendment A3 disclosure.**
- (a) I never listed the runtime's shared scratchpad directory or any subfolder of it.
- (b) I never opened, read or ran any file there. In particular I never saw a file named `draw.py` or a folder named `pd3`.
- All helper files are in `_scratch/REV-X-NATSUKI/`: `win.py` and `readlog.tsv`, both written by me. I opened no other participant's scratch folder.

**Auto-loaded instructions observed** (none used as evidence):
- the workspace `AGENTS.md`;
- a user auto-memory index about other projects;
- a git-status snapshot of an unrelated repository;
- a commit-attribution reminder;
- a skills list;
- the coordinator's A4 notice.

**Latent-knowledge statement.** I recognise the franchise and have general background familiarity with it. I used none of it as evidence. Every claim here rests on a source locator I opened, or on the draft or record as cited. Where I could not check something under the bound, I record it as a limit.

**Model and effort.** The runtime exposes the model identifier [model identifier withheld: operator rule, no model identifiers in repository artifacts; as recorded by the participant; matches the owner-specified model: yes]. Effort: UNKNOWN.

## 2. Sampled scope

**Checked against source.**

| Area | Draft sections |
|---|---|
| Opening | §1–§3 |
| Mechanisms | All twelve, NM1–NM12 (§7), with the arbitration list |
| Conflict and care | §8; §9 |
| Self-deception | §11 |
| Voice | §12–§13 (address and register claims) |
| Ordinary life | §14 (sample) |
| Musical and institutional | §16 (pedagogy); §17 |
| States | §18: @V02, @RETIRED, @GRAD, @UNI |
| Relationships and constraints | §19 (Yuuko, Nozomi, Kanade, Tomoe, Asuka rows); §20; §21 (U1, U2, U7) |
| Exit | §23 |

**Not checked.**
- Most §14 and §15 entries.
- The competence-vector specifics in §16.
- V14/S07 detail.
- V01/S03 napping.
- V13/S01 retirement detail.
- The courtyard night beyond P0441-0448.
- The V08 Tomoe scene.
- §22 rows I did not touch.
- The ledger change set beyond LC-CS-11.

**Could not be checked under A4** (recorded as limits):
- whether the V07/S02 "routing Kumiko to Asuka" actually occurs (OCC-033);
- the dating of V10/S12 relative to the RETIRED/GRAD boundary;
- the second narrator mark of deliberate mock-politeness that §12 claims;
- Natsuki's address forms for Hazuki, Midori and Motomu.

Nothing here implies exhaustive verification.

## 3. Rival readings

Disposition key:
- **KEPT** — the draft keeps the rival;
- **REJECTED-EV** — the draft rejects it with evidence;
- **REJECTED-WEAK** — the draft rejects it on insufficient evidence;
- **OMITTED** — the draft silently omits it.

| # | Draft attribution | Strongest rival the source supports | Evidence | Draft disposition |
|---|---|---|---|---|
| RV-01 | §3: her Y1 counsel "pushed [Nozomi] to quit", marked [A] | Nozomi had already broken and was weighing light music before asking. The push is the V13 focal narration's retrospective self-indictment, not established causality | `V13/S02/P0720` (ついには心が折れた); `P0712` (軽音部に行くのか); self-indictment `P0729` (間違いなく夏紀だった) | **OMITTED** in the monograph. The ledger (LC-CS-01) says causality "stays OPEN", but §3 states it as fact |
| RV-02 | NM3: at the push, autonomy preservation and fear of binding (P0725) | The sin the text itself names is wanting Nozomi to smile at once, putting momentary comfort before saying "stay". That is conflict avoidance, not only principle | `V13/S02/P0731-0732` (笑ってくれるなら … 罪だった); later 「残れと言えばよかった」 (P1031, per draft) | **OMITTED** from NM3. P0731 is not cited |
| RV-03 | NM1: a "collateral-cost brake" that wins when others would pay, read as a decision policy | The stop is an **involuntary freeze under threat**: terror, a sense of rupture, a tongue that will not move. Until then she had deliberately kept the brake off | `V13/S02/P0770-0773` (舌がもつれて動かなくなる); `P0744-0745` (意図的に自分にブレーキをかけなかった) | **OMITTED**. NM1 also says "her first impulse ignores externalities", against P0744 (理性が残りすぎていた) |
| RV-04 | NM2: Y2 non-resentment of Kumiko as an earned-outcome fairness rule | (a) Low investment: "half of me didn't care". (b) The rule is premised on her own effort deficit. (c) In V08 the refusal is framed as an affront (失礼) at being handed a seat out of pity: pride and respect, not only fairness | (a) `V13/S04/P0725-0726`; (b) `V13/S03/P0166` (おこがましい … 努力をしていない); (c) `V08/S04/P1227-1229` | (a) **KEPT** only as "Adverse", never as a competing motive. (b) and (c) **OMITTED** |
| RV-05 | NM6: anti-overfunctioning, "owned as her own motive" (irritation, self-gratification) | In the courtyard scene the narrated aim is to tear off Yuuko's president mask and drag out the fragile part by force, and she wants Yuuko's tears not to be lost **in front of her**: a wish for privileged access to Yuuko's concealed vulnerability. The baseline's "forcibly creates permission" describes the interaction accurately: Yuuko refuses (いらん), does not resist, then admits 「……疲れた」 | `V13/S04/P0441-0448` (無理やりに引きずり出してやる P0445; 自分の前から失われてしまう P0448); `P0444` | **REJECTED-WEAK**. The record (R36, LC-CS-10) issues a MATERIAL_CORRECTION of the baseline resting on two self-reports, Yuuko's (P0349) and Natsuki's (P0445). Both are [C] about capacity, and neither contradicts the observed pattern |
| RV-06 | NM7: recusal from Nozomi; "characteristic error … can look like abdication" | Natsuki's appraisal is borne out. She says Nozomi wants neither friend's indulgence now; Nozomi herself says Natsuki's kindness would be hard to bear right now. The reception is **ambivalent**: a complaint that she should come herself, plus refusal of her coming | Appraisal `V09/S04/P0766`; reception `P0786` vs `P0789` (いま夏紀に優しくされんの、正直キツイし) | Partly **KEPT** (the draft mentions the refusal) but framed only as adverse. Nozomi's 過保護 diagnosis is adopted as the error. The confirming reading is **OMITTED** |
| RV-07 | §11/§18 @V02/U1: the V02 「遠くから見てただけ」 is contradicted by V13's 「遠くから冷笑した」 | The two refer to different objects and periods. V02/P0102 concerns Nozomi's suffering in Y1. The P0733 冷笑 clause concerns the moment "everyone read the air and dashed off", whose immediate context is Taki's climate-building in Y2. The V02 watching claim is then not contradicted at all; only the advice act is omitted | `V02/S04/P0102`; `V13/S04/P0727-0728` (空気作り), `P0733` | **OMITTED**. The draft treats the identity as settled (§11; record D3; LC-CS-02) |
| RV-08 | U2: restraint of Yuuko | Jurisdiction and disbelief (P0299); factional allegiance (P0300); going along with Nozomi's pretence (P0299, last clause) | `V13/S03/P0298-0300` | **KEPT** |
| RV-09 | NM12 and the endpoint: 「身勝手」 as her own self-theory, resolved | The S05 endpoint may absorb Yuuko's reframe, in which twisting other people's gratitude is itself 身勝手. The endpoint is also a counterfactual written answer, not a spoken stance | `V13/S04/P0738` (身勝手な理屈やな); `V13/S05/P0030-0032` | **OMITTED** (optional; the wording echoes her own P0734 too, so this is a rival, not a correction) |
| RV-10 | NM8: tears need solitude | Tears also begin with Yuuko present. Yuuko reports heavy crying at a puppy film, which Natsuki concedes as ノーカン | `V13/S04/P0762` (にじみ始めた視界); `V10/S13/P0067-0068` | Mostly **KEPT** in the NM8 qualification; P0762 is missing |
| RV-11 | §16: weak pedagogy given as a competence limit | Reluctance from a beginner's complex. This is Kumiko's speculative perception [B] | `V07/S02/P0339` (コンプレックスだったのか … 助言をくれたことはほとんどない) | **OMITTED** |

## 4. Counterexamples

Each entry carries a disposition against the draft. "INT-unverified" means the record lists the containing window as specialist-inspected only.

| # | Locator (focalizer) | Occurrence | Rule bounded or contradicted | Disposition |
|---|---|---|---|---|
| CX-01 | `V13/S02/P0752`, `P0754`, `P0760` (Natsuki, retro) | Facing the Y1 third-years in moral outrage, she keeps a polite-form shell around insults: 〜ですけど (P0752), 〜ちゃいますか (P0754), 〜間違ってます？ (P0760). She also calls them アンタら | NM9 lists moral-outrage anger at the Y1 seniors as an inhibitor, and its disconfirmer is "mock-politeness used as an attack on someone she is morally furious with". §20 forbids exactly this | **NEW_COUNTEREXAMPLE** (inside OCC-009; INT-unverified). The inhibitor holds toward a junior (V08 Kanade), not toward seniors |
| CX-02 | `V08/S04/P1197`, `P1199` (Kumiko) | In official VP capacity before Taki she says 「私は副部長として」 and refers to Kanade as 久石さん. Two paragraphs later she says コイツ, with Kyoto-honorific はる and humble いただけますか | NM11, §12 tiers, the §13 Taki and Kanade rows, trap T3 and U7 ("私 n=1, Kaori Y1") | **NEW_COUNTEREXAMPLE** (inside OCC-043; INT-unverified). Spoken 私 is an institutional and teacher register in Y3, not only a Y1 state |
| CX-03 | `V13/S02/P1036-1039` (Natsuki) | She accepts the band for both of them; Yuuko objects to being decided for | Arbitration item 2 and NM3 (autonomy over others' choices). This is a non-bodily choice, so item 1 does not license it | **NEW_COUNTEREXAMPLE** to NM3's scope. It is cited in §8 but not reconciled with NM3 or the arbitration list |
| CX-04 | `V09/S04/P0766`, `P0789` | Nozomi's own words match Natsuki's stated reason for sending Kumiko | NM7 "characteristic error"; record R40 and E-07 "adverse" | **RIVAL_INTERPRETATION** (see RV-06) |
| CX-05 | `V13/S04/P0441-0448` | The courtyard trigger is concealment behind the president mask, not load or illness | NM6 trigger ("peer leader absorbing load or ignoring illness") and its motive | **INCREASED_SPECIFICITY** plus RIVAL (see RV-05) |
| CX-06 | `V13/S04/P0727-0728`, `P0733` | The object of 冷笑 is most plausibly the Y2 effort climate | §11 and record D3 equating it with V02/P0102 | **MATERIAL_CORRECTION** of the draft's inference (see RV-07) |
| CX-07 | `V13/S03/P0166`; `V13/S04/P0726` | Non-resentment is explicitly premised on not having made matching effort, and on half-indifference | NM2's validity "V01 → V09" and "Fairness wins in every observed decision" | **PERSISTENT_LIMITATION**. No occurrence tests her acceptance of a fair loss after she has invested (Y3) |
| CX-08 | `V10/S13/P0002` (明日は卒業式), `P0064` | The letter section is dated to the eve of graduation | §2 and §18 place V10/S13 in @RETIRED (valid until Y3 December) | **MATERIAL_CORRECTION** (state placement). It belongs to @GRAD's opening. The dating of V10/S12 was not checked |
| CX-09 | `V12/S04/P0443`, `P0355`; `V12/S03/P0570` (Kumiko) | P0443: Kanade recalls that Natsuki and Kumiko told her Kitauji judges by ability only (re-presentation of OCC-043). P0355: Kumiko recalls Kanade telling Natsuki it was self-protection. P0570: Kanade's theory that a three-euphonium A lineup reflected Natsuki's weaker playing [B] | Scope says Natsuki has only V11 mentions after V10, plus V12/S02; §16 competence | **NEW_EVIDENCE** (re-presentations; no independent support for NM2). Scope correction. Also unlisted: V14/S13/P0041 and V09/S06/P0017 |
| CX-10 | `V13/S04/P0762` | Her vision blurs with Yuuko present | NM8 "conditions of tears" | **NEW_EVIDENCE** for the qualification |
| CX-11 | `V03/S03/P0730` | 「アンタならやれる」 to Kumiko as encouragement | §12 ("アンタ … to Kumiko and Kanade in heat") | **MATERIAL_CORRECTION** (minor) |
| CX-12 | `V08/S02/P0269` | Public VP welcome: full name, です, うち, and her beginner status offered as reassurance | §13 "Public / VP" row (V04/S12 only); T3 | **NEW_EVIDENCE**: うち persists in public institutional address |
| CX-13 | `V13/S04/P0741-0743` | 「いいヤツでしょうが」 is reactive self-praise | NM12 disconfirmer ("spontaneous self-praise") | Bounds the test (see §5) |
| CX-14 | `V04/S04/P0049-0052`; `V04/S11/P0095-0098`; `V10/S09/P0053`; `V10/S11/P0021` | Low-brass lunch teasing of Riko; class crepe stall teasing Yuuko; chops on Satsuki's and Hazuki's heads; a remark on Riko and Takuya's long-distance relationship | §14 (V04 cited only via S07) and NM10 support | **NEW_EVIDENCE** (recovery of unretained ordinary life) |

No counterexample was found to:
- 高坂さん ×4 / "never 麗奈". Every 高坂さん hit I checked outside the four was another speaker. Reina does not appear in V13 or V14/S07.
- The "no Natsuki-side interior toward Kanade" limitation (no 奏 in V13 or V14/S07).
- "No mock-politeness toward Mizore". The ドーモ to Nozomi at V13/S06/P0071 fits the draft's "no mock-politeness *attack*".

## 5. Failure-mode findings

**State collapse.**
- (1) NM2 applies Y2 premises (effort deficit, half-indifference) across V01→V09 without a Y3 test (CX-07).
- (2) NM6 merges two triggers and two motives:
  - V08–V09 bodily-load overrides, externally focalized;
  - V13 extraction of concealed emotion, focal and retrospective.
- (3) V10/S13 is filed under @RETIRED (CX-08).
- (4) §3 lists "stable rules" (collateral brake, autonomy) whose Y1 and Y3 evidence differs in kind: an involuntary freeze (RV-03); pseudo-neutrality the draft itself calls a failure.

**Caricature.** Largely avoided. The §12 medium limit, the near-miss traps and the Mizore register guard against dialect and catchphrase overfitting. No finding.

**Over-hedging and over-abstention.** Minor.
- §13 marks Tomoe's address "not verified" although 友恵 sits in a window INT verified (`V09/S04/P0500`).
- NM7 stays CANDIDATE with six occurrences. That is acceptable, but the reason is not stated.

**Self-description taken as a full account of motive.**
- (1) NM6's title "owned as her own motive", with the record's R36/LC-CS-10 correction, rests on two self-reports (RV-05).
- (2) §3's causal clause about the push rests on the retrospective self-indictment (RV-01).

The draft handles NM12 correctly as [C]. NM6 does not get the same discipline.

**Other characters' perception taken as fact.**
- NM7 adopts Nozomi's 過保護 diagnosis as the characteristic error (RV-06).
- §14 "napping … is real" rests on a Kumiko-focal observation. That is mild.

**Omitted ordinary life.** The V04 anthology's other Natsuki scenes (S04, S11), V08/S02, V10/S09 and V10/S11 are absent (CX-14). Not severe: V13 supplies dense ordinary life.

**Mechanisms lacking arbitration.** The arbitration list is **outcome-defined**. Two choices that look alike are classed by which motive won:
- Nozomi's quitting while "heart broken" counts as a "life choice", so NM3 wins;
- Kanade's sabotage of her own audition counts as "self-erasure", so NM6/NM2 win.

No prior criterion separates the two. Her own later heuristic is that she should have said "stay" (P1031, per draft), which re-arbitrates the Y1 case. The list is also domain-based where the evidence is recipient-based: with Yuuko she decides for her even in non-bodily matters (CX-03). "Unique standing (Yuuko)" in NM7 is defined by naming the person.

**Disconfirming observations that are not real tests.**
- NM6, "leaving Yuuko to collapse when she has standing". The draft says standing is contested and ratified only afterwards, so the condition cannot be applied in advance.
- NM12, "spontaneous self-praise". This is worded so that it excludes P0741.
- NM4, "therapeutic comfort talk delivered straight". The inhibitor already allows direct sentences in RETIRED privacy, so any such sentence is absorbed.
- NM8, "prolonged public weeping over her own loss". This has a near-zero base rate.

By contrast, NM9's disconfirmer **is** a real test, and CX-01 meets it.

## 6. Name-and-reference check (§15.6)

**Sampled scope.**

| Area | Sections sampled |
|---|---|
| Opening | §1–§3 |
| Substantial middle | §7 (NM1, NM3, NM6, NM7, NM9, NM11, NM12) and §11 |
| Relationship sections | §9, §13, §19 |
| Exit state | §18 @UNI-Y1/V12, @UNI-Y1/V14; §23 |
| Also checked | §17 and the record's §6 named-subject table |

**Questions asked.** Speaker, thinker and recipient attribution; referents of role labels; knowledge boundaries.

**Classified material findings.**

| # | Place | Finding | Classification | Repair |
|---|---|---|---|---|
| N-01 | §6; NM1 ("an uninvolved peer") | The threat names the low-brass first-years as a group (`V13/S02/P0766`, 低音パートの一年). The would-be quitter is an unnamed 誰か (P0769). Those actually targeted are named in the V02 retelling as Riko and Takuya (`V02/S04/P0090`) | UNNECESSARY_GENERICIZATION, with a knowledge-boundary note (in-scene the victim is unspecified) | Write "her low-brass section-mates (named later, in her V02 retelling, as Riko and Takuya)". The record's own §15.6 classification of this as a hypothetical JUSTIFIED_ROLE_REFERENCE should be revised |
| N-02 | NM7 ("Yume monitoring to Tomoe (V09/S04/P0496)") | At P0496 she says monitoring is left to "other people", with Niiyama-sensei attending. Tomoe is named only at P0500, for trumpet matters, after Yuuko's jurisdiction objection | INCORRECT_IDENTITY_OR_ATTRIBUTION (agent and locator) | Cite P0496 for "others plus Niiyama-sensei" and P0500 for Tomoe |
| N-03 | §11; §18 @V02; record D3 | The object of the V13 冷笑 clause is resolved to the Y1 Nozomi period without marking. The context points to Y2 | AMBIGUOUS_REFERENT, treated as resolved | Mark it [E]/[G] and give both readings (RV-07) |
| N-04 | NM6 trigger ("A peer leader") | Every supporting occurrence is Yuuko; the Kanade case is a junior | UNNECESSARY_GENERICIZATION (also generic-method failure mode 5) | Name Yuuko as the recipient. Treat transfer to other peers as untested |
| N-05 | §2; §18 @RETIRED ("Yuuko writes her a letter (V10/S13)") | The letter is dated to the eve of graduation (`V10/S13/P0002`) | KNOWLEDGE_BOUNDARY_REQUIRED (state and time placement) | Move it to @GRAD |
| N-06 | §3 ("Mizore, Kumiko, Yuuko and the juniors call her いい人") | Kumiko's label is attested as a recalled line (`V13/S04/P0504`), not in P0510-0513 | JUSTIFIED (attribution holds) | Add the P0504 locator for Kumiko |
| N-07 | Record §6 entries: Y1 third-years; juniors (P0713); mother; imagined boyfriend | — | JUSTIFIED_ROLE_REFERENCE, as the record classifies | None |

**Clean.** Takuya (Gotou) is now unified. Speaker attributions were correct in every checked quotation:
- 「アンタを選ぶ」 = Yuuko (P0760);
- the reply = Natsuki (P0768);
- 「コイツとは言ってないでしょ！」 = Yuuko (`V09/S05/P0356`);
- 高坂さん ×4 = Natsuki (`V03/S03/P0733`, `V08/S03/P0625` per draft, `V09/S05/P0338`, `V12/S02/P0328` per draft);
- 「アイツ、もう泣いとる」 = Natsuki about Yuuko (`V10/S01/P0048-0049`).

No SOURCE_REQUIRED_ANONYMITY case arose.

## 7. Required revisions and optional improvements

**Required.**
- **RX-01 (§3; §21).** Relabel "which pushed her to quit" from [A] to Natsuki's retrospective self-indictment [C], with objective causality [G]. Add the rival from `V13/S02/P0712`, `P0720`.
- **RX-02 (NM9; §12; §13 Asuka and seniors; §20).** Revise the inhibitor. Toward seniors in moral outrage the polite shell persists as insolence (`V13/S02/P0752-0760`); it drops toward a junior (V08 Kanade). Delete or scope the §20 prohibition. Record the disconfirmer as met.
- **RX-03 (NM11; §12–§13; T3; U7).** Add spoken 私 and 久石さん before Taki in official VP capacity (`V08/S04/P1197`), plus コイツ, はる and いただけますか (`P1199`). Update "n=1" and the Taki and Kanade rows, and move U7 toward a register or role tier.
- **RX-04 (NM6; record R36; LC-CS-10; §20).**
  - Split NM6 into (a) bodily-load override (V08–V09) and (b) extraction of concealed emotion (V13 courtyard).
  - Add the rival motive: privileged access to Yuuko's vulnerability (`V13/S04/P0445-0448`).
  - Name Yuuko as the recipient.
  - Mark "owned motive" as [C].
  - Downgrade R36's MATERIAL_CORRECTION of the baseline to RIVAL_INTERPRETATION / ADDED_CONTEXT, because P0441-0445 fit "forcibly creates permission".
  - Replace the "when she has standing" disconfirmer with an observable condition.
- **RX-05 (NM7; record R40, E-07).**
  - Fix the P0496/P0500 attribution (N-02).
  - Record the reception as ambivalent [G]: P0786 vs P0789.
  - Add that her appraisal (P0766) is confirmed by Nozomi (P0789).
  - Drop the one-sided "error" framing.
- **RX-06 (§11; §18 @V02; record D3; LC-CS-02).** Remove the claim that V13/S04/P0733 corrects V02 「遠くから見てただけ」. Mark the referent of the 冷笑 clause as [E]/[G] (Y2 context, P0727-0728). Keep the omission of the advice act as the only V02/V13 tension.
- **RX-07 (NM2).**
  - Add competing motives: (a) half-indifference and an effort-deficit premise (`V13/S03/P0166`; `V13/S04/P0726`); (b) affront at a pitied seat (`V08/S04/P1229`).
  - Scope the non-resentment rule to states where she judges her effort insufficient.
  - Record the untested Y3 invested-loss case as an evidence gap.
- **RX-08 (NM1; §6).**
  - Correct "first impulse ignores externalities": the escalation was deliberate (`V13/S02/P0744-0745`).
  - Add the rival that the stop was an involuntary freeze under threat (P0770-0773).
  - Repair "an uninvolved peer" (N-01).
- **RX-09 (§7 arbitration).**
  - Make arbitration recipient-scoped: Yuuko is decided-for in non-bodily choices (`V13/S02/P1036-1039`).
  - State an advance criterion separating "life choice" from "self-erasure", or record "evidence cannot tell" as a limit.
- **RX-10 (§2; §18).** Move V10/S13 into @GRAD (N-05). Check the dating of V10/S12.
- **RX-11 (NM4; NM8; NM12 disconfirmers).** Rewrite them as tests that a plausible observation could fail.

**Optional.**
- Scope line: add the retrospective mentions in V12/S03–S04, plus V14/S13 and V09/S06.
- §14 and NM10: add the CX-14 occurrences.
- §13 and §19:
  - Tomoe = 友恵 (`V09/S04/P0500`);
  - 夢ちゃん for Yume (P0500);
  - the public VP うち (`V08/S02/P0269`).
- §12: アンタ to Kumiko outside heat (`V03/S03/P0730`).
- §14: the chocolate shake is her own utterance 「うちはチョコ派」 (`V01/S05/P0120`). Relabel it [A] utterance / EXPLICIT_PREFERENCE.
- NM8: add `V13/S04/P0762`.
- §12: "the narrator twice marks it as deliberate". I found one mark (`V13/S02/P0087`, to Yuuko). Cite the second or say "once".
- §16: add Kumiko's beginner-complex reading (`V07/S02/P0339`) and Kanade's competence theory (`V12/S03/P0570`), both [B].
- §3 and §18 @GRAD: note RV-09 (the endpoint as a counterfactual written answer that may echo Yuuko's P0738).
- §17 and §19: Yuuko's own inference about Asuka's design (`V09/S05/P0353`) strengthens the knowledge-asymmetry row.

## 8. Verdict

**PASS_WITH_REQUIRED_REVISIONS.**

**Strengths.** The draft is unusually careful:
- state boundaries;
- the V10/S10 focalizer;
- re-presentation counting;
- the near-miss traps;
- 高坂さん ×4;
- the camp-confession dating;
- the Kanade-interior limitation.

All of these held where I checked.

**Material defects.**
- **Counterexamples** in windows the integrator did not verify falsify two voice and register rules: NM9's outrage inhibitor (CX-01) and the 私 tier (CX-02).
- **Self-report as motive.** The motive accounts of NM6 and §3 rest on self-reports, and a baseline correction (R36) was issued on that basis.
- **One-sided reception.** NM7's reception reading adopts Nozomi's perception and omits her confirming line.
- **Ambiguous referent.** The V02/V13 "from afar" equation resolves an ambiguous referent as fact.
- **Arbitration** is outcome-defined rather than predictive.

None of these requires rebuilding the model. RX-01 to RX-11 are targeted and source-located.
