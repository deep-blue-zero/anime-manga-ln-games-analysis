---
title: "RECIP-YUUKO-NATSUKI — reciprocal-configuration audit of the Yuuko and Natsuki draft monographs"
artifact_id: RECIP-YUUKO-NATSUKI
artifact_type: macrp_reciprocal_model_audit
run_id: HIBIKE-MACRP-2026-12-A
participant_role: "reciprocal-configuration auditor (Yuuko – Natsuki)"
subjects: [Yoshikawa Yuuko, Nakagawa Natsuki]
reviewed_artifacts:
  - path: "<working plane>/drafts/YUUKO/HIBIKE_YUUKO_CHARACTER_MONOGRAPH.md"
    sha256: a6a63459f63aa1f507042e70414fa06ef94e72e4548fbf3633ae87066ff56f39
    version: "0.2"
  - path: "<working plane>/drafts/NATSUKI/HIBIKE_NATSUKI_CHARACTER_MONOGRAPH.md"
    sha256: 039a7ea2aeb89defe76bcb2c0de9633c6a2a821400fa8ece4521430c13a7eb15
    version: "0.2"
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
---

# RECIP-YUUKO-NATSUKI — reciprocal-configuration audit

Abbreviations. **YM** = the Yuuko draft v0.2; **NM** = the Natsuki draft v0.2 (its mechanisms are cited as NM1–NM12, which is that draft's own numbering). Section numbers such as "YM §9.3" refer to the draft's sections. "Verified" means I read the paragraph in the source in this audit. Focalizer codes: K Kumiko, N Natsuki, Nz Nozomi, Y Yuuko, T Takuya. Evidence labels as in COMMON_PACKET §3 ([A]–[G]). Locators are `VXX/SNN/P####` (series prefix HIBIKE omitted).

## 1. Receipt

- **Role.** RECIP-YUUKO-NATSUKI, reciprocal-configuration auditor for the Yuuko–Natsuki pair (stage 4). I did not write either draft and edited neither.
- **Context separation.** Independent subagent context. The principal gave no diagnosis. No other participant's output was available to me.
- **Packets read and hash-verified before work.** COMMON_PACKET_W2.md (40eb9593…0570c1), COMMON_PACKET.md (52dc497c…8b966d31b), AMENDMENT_A3.md (f9b76c8a…2f642), AMENDMENT_A4.md (f4c38a14…14fb8), RECIP-YUUKO-NATSUKI.md (72e92066…7f813): all matched. I also read AMENDMENT_A1.md (SHA-256 da9f892a3442d3a4efdc662c2d1ab4aa2921cc141039165b4e65331018c7bf08), because COMMON_PACKET_W2 names it as applicable; its bound is looser than A4's, so A4 governed. To find the files I listed `packets/`, which showed only the file names of other briefs. I opened none of them.
- **Drafts.** Both reviewed drafts hash-verified as in the front matter and read in full. No other draft, reconciliation record or reviewed-v0.1 file was opened.
- **Source windows read** (each a located or cited paragraph with surrounding context; logged by my helper script in `_scratch/RECIP-YUUKO-NATSUKI/`):
  - V02/S03/P0296-P0315 (the contested cited range itself, P0297-P0315, plus one paragraph);
  - V02/S04/P0234-P0243; V02/S04/P0412-P0436 (cited ranges P0413-P0416 and P0423-P0436, read as two windows);
  - V04/S12/P0014-P0024;
  - V09/S03/P0219-P0227;
  - V09/S04/P0488-P0492, P0493-P0520 (cited range P0489-P0520, read as two windows), P0536-P0541;
  - V09/S05/P0349-P0358;
  - V10/S01/P0052-P0060; V10/S13/P0080-P0084;
  - V12/S02/P0734-P0740;
  - V13/S02/P0743-P0746, P0822-P0832, P1034-P1040;
  - V13/S03/P0252-P0265, P0276-P0285, P0295-P0301, P0556-P0563;
  - V13/S04/P0343-P0353, P0551-P0556, P0565-P0574, P0678-P0688, P0698-P0703, P0718-P0740 (cited ranges P0719-P0734 and P0736-P0747, read as two windows), P0755-P0768;
  - V13/S05/P0001-P0006, P0010-P0020;
  - V14/S07/P0015-P0020.
  Four windows exceed eleven paragraphs only because the cited range itself is longer (V02/S03, V02/S04 second window, V09/S04/P0493-P0520, V13/S04/P0718-P0740). No window extends more than one paragraph beyond a cited range. Approximate totals: V13 about 159 of 2760 paragraphs (5.8%); V02 55 of 2645; V09 58 of 3213; V10 14; V04 11; V12 7; V14 6. All are within the wave-2 bound.
- **Search lines.** These were keyword searches showing the locator and at most about 10 characters either side of the hit, and I did not read the paragraphs in full: V13 date cues (卒業式, 一月, 二月, 三月, 合格, クリスマス and similar); 観覧車 in V13/S03; jurisdiction and status words in V08/V09 (権限, 管轄, 部長サマ, 副部長サマ, 押しつけへん, 聞き分け); 泣いとる, 卒業式 and 親ポジ in V10/S01; 遠回り and 余計なお世話 in V09, V10 and V13.
- **Order.** In an audit, the drafts' interpretations were necessarily read before the source. The baseline was consulted only afterwards, by grep for matching lines (Natsuki, Yuuko, brake) in the held Asuka and Kumiko monographs under `04 Character Modeling/`. I read matching lines only, not those monographs in full.
- **Findings, drafts and probe material seen.** No findings files. Only the two assigned drafts. No probe material. I never opened `coordinator/`, `probes_custody/`, `test_admin/` or `findings/`, except to write this file. I did not use the web or git.
- **A3 disclosures.** (a) I never listed the runtime's shared session scratchpad directory or any subfolder. (b) I never opened, read or ran any file there; I saw no `draw.py` and no `pd3` folder. All helper files I created are in `_scratch/RECIP-YUUKO-NATSUKI/` (tool.py, read_log.txt).
- **Auto-loaded instructions observed.** The workspace `AGENTS.md` (workspace organization and version-control rules) and an index of the user's persistent memory notes were present in my context. Neither affected the analysis.
- **Latent-knowledge statement.** I recognize the work and its characters in general terms from background knowledge, including that Yuuko and Natsuki are a bickering president–vice-president pair. I used no recalled event, detail or wording as evidence. Every source claim below rests on the windows listed above or is attributed to a draft.
- **Model and effort.** The runtime identifies the model as [model identifier withheld: operator rule, no model identifiers in repository artifacts; as recorded by the participant; matches the owner-specified model: yes] ([model identifier withheld: operator rule, no model identifiers in repository artifacts; as recorded by the participant; matches the owner-specified model: yes]). Effort setting: UNKNOWN.

## 2. Sampled scope

**Selection rule.** I checked an occurrence when at least one of these held:
- (i) both drafts cite it but describe it differently;
- (ii) one draft's state assignment or knowledge claim for the pair depends on it;
- (iii) one draft's prohibition or developmental claim about the pair is contradicted by an occurrence the other draft cites;
- (iv) a date cue fixes a phase boundary (V13 chronology).

I added two targeted searches for re-presentations: the post-Kansai walk home, and the V10/S01 graduation morning.

**Inspected outside both drafts' explicit claims:**
- the V13 date cues (S02 January, S03 February, S04 from mid-February to after graduation, S05 after the gig);
- the contrabass and roomwear attributions;
- the letter's report of a post-Kansai detour (V10/S13/P0081);
- V13/S02/P0822-P0832 as evidence that the brake ran from Yuuko to Natsuki in Y1;
- Kumiko's relay paragraphs (V09/S04/P0536-P0541), used to test a held-model claim.

**What this sample cannot show.** Shared occurrences I did not reopen, where both drafts agree and at least one marks the passage V, are not independently confirmed by me. They include:
- the V08/S04 camp-schedule quarrel;
- the courtyard night outside the drafts' quoted paragraphs;
- the V12/S02 OG visit;
- the V14/S07 trip;
- the V13/S02 Y1 collar grab and Mizore "key" scene (both drafts mark it S or V-part);
- the V09/S04 Kansai hug-fight (S in both).

Agreement between the drafts on S-only items confirms nothing. Under the A4 bound I could not check:
- whether Asuka's pairing rationale reached Natsuki only (V13/S03/P0168-P0182; S in both drafts);
- whether a further post-Kansai walk scene is depicted outside the letter (my search found only the letter and its re-presentation).

## 3. Directed perception table

"Source" gives the focalizer and my check. ✔ means the draft's claim is supported in that state; ✖ means it is contradicted or misindexed; ○ means the draft omits something the source shows and the omission matters for the pair.

| State (YM / NM) | Direction | YM says | NM says | Source (focalizer; check) | Verdict |
|---|---|---|---|---|---|
| Y1 (Y1_OLD_REGIME / NATSUKI@Y1) | Y→N | Yuuko stays partly for Mizore; she confides why only Nozomi holds Mizore's key (OCC-008) | Yuuko learned in Y1 why Natsuki stayed (OCC-011, S) | After Natsuki's outburst Yuuko scolds her as short-sighted and prescribes waiting (「いまは黙って待つべき時期でしょ」, V13/S02/P0828); she elbows her (P0831). Natsuki reads her as 30% anger, 50% exasperation, 20% worry (P0822) [B] (N; verified) | ○ both: Yuuko is the corrector of Natsuki's escalation in Y1; neither draft models it |
| Y1 | N→Y | Natsuki is surprised Yuuko can think (P0487) [B] | — | Natsuki concedes the scolding (「ほんまにね」, P0824; P0827) and says she acted before she knew it (「気づいたらやっちゃってた」, P0829) (N; verified) | ○ NM: omits Natsuki accepting Yuuko's correction; also see RR-NATSUKI-08 |
| Y2 (Y2_* / NATSUKI@V01–V03) | N→Y | Natsuki tries to pull Yuuko's arm off Nozomi and fails (V02/S04/P0239) | Natsuki sides with Nozomi against Yuuko (OCC-023, S) | Natsuki confronts Yuuko in a voice Kumiko reads as genuinely angry (「夏紀も本気で怒っている」, P0241, [B]) and defends Nozomi (「希美が何したって言うん？」, P0242). Yuuko's reply, 「なんもせえへんかったから」 (P0243), is addressed to Natsuki (K; verified) | ✔ NM in substance (now verified); ○ YM: records only failed restraint, not an open allegiance conflict with Natsuki |
| Y2 | N→Y | Natsuki reassures Yuuko; Yuuko turns it into a tease that Natsuki loves her (V02/S04/P0431-P0436) | Reassurance placed at V02/S03/P0298-0315 (OCC-020); and "no sincere spoken line to Yuuko before GRAD" (§20) | With eyes averted, Natsuki tells Yuuko it was good Mizore had her (V02/S04/P0428-P0430), then denies consoling her (「違いますけど？」, P0433). V02/S03/P0297-P0315 is a clothes-insult exchange ending in a yearly contest challenge (K; verified) | ✔ YM; ✖ NM (mislocation and contradicted rule) |
| Y2 summer (retrospective) | both | — | Mizore confides in Yuuko and Natsuki: "the secret of the three" | Mizore voices her fears to both of them; Yuuko receives them gently, strokes her back and repeats 「無理せんでいい」 (V13/S03/P0278-P0284); Natsuki watches the two "indulge each other" from a little way off (P0285) [B] (N; verified) | ✔ NM; ○ YM: absent from Yuuko's Y2 knowledge and from her care record |
| Late Y2 → (retrospective) | N→Y | Natsuki recalls restraining her (V13/S03/P0298-P0300), filed under escalation inhibitors | Natsuki repeatedly and gently stops Yuuko from making Nozomi notice; rival motives (P0299; P0300) | 「やんわりと制止した」 (P0298), and it works. The counter-allegiance (「優子がみぞれの味方になるなら」, P0300) is Natsuki's interior (N; verified) | ✔ NM; YM correctly gives Yuuko no knowledge of the motive, but misfiles the restraint (it checks disclosure pressure, not physical escalation) |
| Y2 winter (BUCHO_DESIGNATE / VP-APPOINT) | Y→N | Learns of Natsuki's post only at the meeting (V04/S12/P0018) | — | 「聞いてないねんけど」 (P0018); she calls the pair's compatibility the worst and says everyone knows it (「相性が最悪って、みんな知ってるやろ」, P0023) (T; verified) | ✔ YM; ○ the P0023 public framing is missing from both |
| Y2 winter | N→Y | Natsuki knew her own post; P0022 does not fix when she heard of Yuuko's | "She knew both appointments before the meeting" (§17) | P0014: in Takuya's narration, no one in the room knew the vice-president choice [B], though Natsuki did; P0019: Natsuki had not told Yuuko; P0022: she was startled "when I heard you were president", time unfixed (T; verified) | ✔ YM; ✖ NM overstates |
| Office (BUCHO_Y3_* / VP/V07-V08, VP/V09) | N→Y | Override contested; evidence, then anger; relay through Kumiko | NM6a: bodily evidence; trumpet matters routed to Tomoe; Kumiko as monitor | P0496 (chill, slow sit-ups); P0500 (Tomoe); P0502 (「そんなにうちらは信用できひん？」); P0506 (the joint resolution); P0516-P0520 (quiet threat, whispered monitor request); the narrator calls it 「本気の口論」 (P0501) (K; verified) | ✔ both on the mechanism; ✖ NM's "wordless in VP states" (P0502-P0506 are sincere spoken appeals) |
| Office | Y→N | Contests by what authority (P0495) and her trumpet jurisdiction (P0499); admits to Kumiko that Natsuki does a lot (P0540) | Contested in the moment, ratified only afterwards | Verified P0495, P0499, P0538-P0541. Yuuko is not told of the whispered monitor request (P0519-P0520) | ✔ both |
| Office, post-Kansai | Y→N | Endorses a forcible stopper close by, with Natsuki present (V09/S05/P0355-P0356) | Yuuko names the function from experience (P0356, labelled [B]); infers Asuka's design (P0353) | P0353: Yuuko's theory that Asuka chose her partly for having reliable companions; P0356: 「コイツとは言ってないでしょ！」, then the stopper remark (K; verified) | ✔ YM; NM's label should be [A]/[C], and Yuuko infers that Asuka weighed her having companions, not the brake assignment as such |
| Office, Kansai result (reported) | N→Y | Not used | Not used | The letter says that after the Kansai contest Natsuki took a deliberate detour to walk home with her (「わざわざ遠回りしてうちについてきて」); Yuuko called it unnecessary but was glad (V10/S13/P0081) [C, written retrospect]. Re-presented at V13/S04/P0532 | ○ both: a second "following" occurrence (reported), relevant to YM-08 and NM6b |
| Retired (to graduation eve) / NATSUKI@RETIRED (to December) | N→Y | Natsuki says Yuuko sees value before it shines (V10/S10/P0030) [B] | The same, as praise said to Nozomi | Not rechecked (V in both drafts) | ✔ (agreement of two V claims) |
| January (YM RETIRED_Y3 / NM GRAD) | N→Y | Yuuko objects to being decided for (S: V09/S03/P0224; V13/S02/P1036-P1039) | One located example only (§8) | Two verified occurrences: V09/S03/P0219-P0224 (an outing; 「アンタに勝手に決められるのが癪なの」) and V13/S02/P1034-P1039 (Sumire's band; snow places it in January) (K; N) | ✔ YM; ✖ NM undercounts |
| Late February walk | both | Yuuko: Natsuki helps her anyway (P0347); she probably could have managed alone (P0349) | Natsuki agrees, 「やろうな」 (P0351), and says watching her manage alone irritates her (P0353) | Verified P0343-P0353. Placed before graduation by date cues (V13/S04/P0007, two weeks before graduation; graduation day at P0466) [D, text order] | ✔ both; state labels differ (YM RETIRED_Y3, NM GRAD) |
| Hypothetical boyfriend (February) | N→Y / Y→N | Yuuko welcomes a double date (V13/S03/P0263) | Natsuki's possessive irritation (P0254); internal refusal (P0264) | Verified. Yuuko perceives only an odd outburst (「情緒不安定なん？」, P0261) | ✔ both; ○ the knowledge asymmetry is unflagged in both |
| Graduation pivot (GRADUATION / GRAD) | Y→N | The letter: teasing blocks her thanks; dependence; the switch | Natsuki reads it alone; next day, 「ありがと」 | V10/S13/P0081-P0083: she realized Natsuki's role only after retirement (「引退してから気づいた」); without Natsuki she probably could not have kept going (verified) | ✔ both; ○ neither orders the letter's dependence claim after the walk's self-sufficiency claim |
| Graduation morning | N→Y | Nozomi resents Yuuko's "parent position" (OCC-081, O; V10/S01) | V10/S01 placed in RETIRED, placement [G] | V10/S01/P0001 is the graduation morning. Natsuki spots Yuuko already crying (「アイツ、もう泣いとるわ」, P0048) and glosses it as a parent watching a child leave (P0054-P0056); then they approach (P0059). This is the same happening as V10/S13/P0061-P0063 (Nz; verified) | ✔ YM state; ✖ NM state; both miss that Natsuki originates the "parent" frame |
| Post-graduation spring (YM: none; NM: GRAD) | Y→N | Placed in RETIRED_Y3: spoken thanks (P0738), the choice (P0760), roomwear, 部長やからね | Post-graduation; Yuuko rebuts the self-theory | V13/S04/P0547 (the day after graduation), P0701 (「卒業式はもう終わったやん」), V13/S05/P0001 (the after-party after the performance) (N; verified) | ✖ YM: backports post-letter intimacy into RETIRED_Y3; ✔ NM |
| Post-graduation spring | N→Y | — | Natsuki tells Yuuko of her Mizore discomfort, "her envy (P0729)" and her self-indictment | Said aloud: 苦手 (P0719), the "pierces me" line (P0722), denial of jealousy after Yuuko asks (「嫉妬？」/「んなワケない」, P0723-P0724), half-indifference (P0726), indifference theory (P0731), selfishness (P0734). Narration only: envy (P0729), atonement and pushing Nozomi (P0733) (N; verified) | ✖ NM knowledge boundary; ○ YM omits what Yuuko now knows |
| Post-graduation spring | Y→N | Choice line (P0760), then her own reset (thigh slap) | Natsuki answers only unseen (P0767-P0768, S) | Natsuki teases first (「そんな恥ずかしいこと」, P0763; narration 「茶化した夏紀に」, P0765). Yuuko protests that it was that kind of moment (「そういう流れだったでしょうが！」, P0764). Natsuki is ambivalent inside (P0765). After checking Yuuko is not looking, she says she too could choose no one but her (P0767-P0768) (N; verified) | ✖ YM reset attribution; ○ YM omits Natsuki's reciprocal choice; ✔ NM (now verified) |
| Post-graduation spring | Y→N | — | — | Yuuko noticed Natsuki was dry at school and guesses she cried at home (「学校では全然普通やったのに」, V13/S04/P0565); Natsuki admits it (P0566) (N; verified) | ○ both (minor) |
| Post-graduation spring | N→Y | — | Expects Yuuko to defend Mizore | 「みぞれに過保護な優子なら反論するかと」, but Yuuko neither affirms nor denies (P0720) [B] (N; verified) | ○ YM: an adverse case for "does not stay neutral when Mizore is threatened" (YM §20) |
| University (UNI_* / UNI-Y1) | N→Y / Y→N | Yuuko clasps her hands behind her back, holding back (V12/S02/P0739) | Natsuki leans on Yuuko's shoulder (P0739) | Both: Natsuki leans on her; Yuuko complains (「アンタ、重いのよ」) but does not push her off (K; verified) | ○ YM omits the received lean and its acceptance |
| University end-state | — | Year not fixed | University Y1 September, after the August concert | V14/S07/P0018: first contact with Mizore and Nozomi since the August music-college concert (N; verified); "September" not checked | NM's dating is supported as [D]; YM can adopt "after the August concert" |

## 4. Reciprocity and asymmetry findings

### 4.1 Agreements confirmed from the source

- **AG-1. Office override.** NM6a and NM7 agree with YM-02 and YM-07. I verified V09/S04/P0488-P0520 and P0536-P0541:
  - Yuuko contests jurisdiction (P0495, P0499);
  - Natsuki routes Yume's matters to Tomoe (P0500) and makes non-teasing appeals (P0502-P0506);
  - Natsuki's quiet threat silences Yuuko (P0516-P0517);
  - Natsuki whispers a monitor request to Kumiko (P0520);
  - Kumiko interprets Natsuki's intent to Yuuko (P0538);
  - Yuuko admits, with red ears, that Natsuki does a lot (P0540-P0541).

  Both drafts index this to the office states and agree that compliance runs through a third party. This is INDEPENDENT_CONFIRMATION.
- **AG-2. Mutual choice exchange (V13/S04/P0756-P0768).** Both drafts give the content consistently. NM's S-marked P0767-P0768 is now verified.
- **AG-3. Thanks for the letter (V13/S04/P0569-P0570).** Consistent: Natsuki thanks her; Yuuko marks it as unusually frank.
- **AG-4. The hypothetical-boyfriend exchange (V13/S03/P0252-P0265).** The drafts are complementary: Natsuki's possessive interior (P0254) and its group scope (P0255) are hers; Yuuko's earlier remark that she would take to her bed if Mizore got a boyfriend is recalled in P0255; Yuuko proposes a double date (P0263) and Natsuki refuses it inwardly (P0264).

### 4.2 Legitimate divergences (perspective)

- **LD-1. V02/S04/P0239.** YM treats it as a failed inhibitor of Yuuko's escalation. NM treats it as allegiance to Nozomi. Both are true, but each draft should cross-reference the other reading. In YM's case the reading is incomplete (see RR-YUUKO-03).
- **LD-2. Dependence.** Natsuki believes Yuuko could cope alone (V13/S04/P0445, her thought, retrospective, time [G]; P0351, spoken agreement). Yuuko says so too (P0349), then writes the opposite in the letter (V10/S13/P0083). These are different viewpoints, but **story order matters**: the walk (late February) comes before the letter (graduation eve). Neither draft states the order.
- **LD-3. Natsuki's restraint of Yuuko in late Y2.** The motive is Natsuki's interior (V13/S03/P0299-P0300). YM correctly withholds it from Yuuko.

### 4.3 Contradictions between the drafts, resolved from the source

| # | Point | YM | NM | Source | Disposition |
|---|---|---|---|---|---|
| C-1 | State of the sleepover, gig and after-party | RETIRED_Y3 | GRAD (after graduation) | Post-graduation: V13/S04/P0547, P0701; V13/S05/P0001 | MATERIAL_CORRECTION to YM |
| C-2 | Pastel roomwear (V13/S04/P0681) | Yuuko's | Natsuki's (§14) | Yuuko's (「パステルカラーのルームウェア」, P0681). Natsuki is lightly dressed (P0685) and dislikes bulky clothes while sleeping (「ごわごわしてるの嫌」, P0686) | MATERIAL_CORRECTION to NM (misattribution). NM keeps P0554, the pastel-pink denim skirt worn to dress up for Yuuko the day after graduation (P0553-P0554) |
| C-3 | V02/S03/P0297-P0315 | Camp contest challenge | Natsuki reassures Yuuko about Mizore (OCC-020) | Clothes-insult exchange → 「こうなったら、勝負な」 (P0309); Natsuki: Yuuko loses every time (P0310). The reassurance is at V02/S04/P0428-P0430 | MATERIAL_CORRECTION to NM (mislocation) |
| C-4 | Sincere spoken lines from Natsuki to Yuuko before GRAD | Present (V02 reassurance; V09 appeals) | Prohibited; "wordless" in VP states | V02/S04/P0428-P0430; V09/S04/P0502-P0506; V13/S04/P0353 | MATERIAL_CORRECTION to NM |
| C-5 | Who resets the register at V13/S04/P0763-P0765 | Yuuko (her "sentiment exit") | Not attributed | Natsuki teases first (P0763, P0765); Yuuko protests the loss of the moment (P0764) | MATERIAL_CORRECTION to YM |
| C-6 | V10/S01 placement | GRADUATION | RETIRED, [G] | Graduation morning (V10/S01/P0001) | MATERIAL_CORRECTION to NM; co-presentation link required in both |
| C-7 | Count of "decided for" | Two (V09/S03/P0224; V13/S02/P1036-P1039) | One | Two, verified | MATERIAL_CORRECTION to NM |
| C-8 | Appointment knowledge | Natsuki knew her own post; P0022 time unfixed | Natsuki knew both before the meeting | YM is right (V04/S12/P0014, P0019, P0022) | MATERIAL_CORRECTION to NM |
| C-9 | 〜んさ as a marker that tells Yuuko from Natsuki | YM §12: "one of her few discriminating markers" | — | Natsuki: 「どこがダサいんさ」 (V02/S03/P0301). The speaker is fixed by strict alternation between narrated anchors at P0299 (Yuuko rebuts) and P0308 (Natsuki rubs her arm) | NEW_COUNTEREXAMPLE to YM |
| C-10 | What Yuuko is told at the sleepover | No knowledge row | "her envy (P0729)" told to Yuuko | Yuuko asks 「嫉妬？」 and hears a denial. The envy and the atonement theory are narration only | MATERIAL_CORRECTION to NM (knowledge boundary) |

### 4.4 Asymmetries the source shows and the drafts flatten

- **FA-1. The brake runs both ways, by state.**
  - In Y1, Yuuko corrects Natsuki's escalation after the fact with her own wait strategy (V13/S02/P0822-P0831), and Natsuki concedes.
  - From Y3 office onward, Natsuki overrides Yuuko's load and body.
  - Asuka's design (Y2 winter; S in both drafts) installs only the second direction as an office role.
  - Both drafts present a one-directional brake. NM §8 says "No located instance shows Natsuki conceding to an override by Yuuko". That is true of overrides, but it hides Natsuki accepting Yuuko's correction in Y1. YM never presents Yuuko as Natsuki's corrector.
  - Status: INCREASED_SPECIFICITY. The evidence is integration: the range sits inside YM's OCC-007, but neither draft uses it at the pair level.
- **FA-2. Mirrored allegiances over Mizore and Nozomi.**
  - Natsuki takes Nozomi's side openly in Y2 (V02/S04/P0241-P0242; also P0425, where she calls Nozomi a hundred times better than Yuuko).
  - In late Y2 she deliberately counterbalances Yuuko (V13/S03/P0300).
  - NM records this (U15). YM has no slot for Natsuki as an opponent on Mizore–Nozomi questions: its §19 conflict channel is "bickering as default". In this domain the pair's conflict is a structured opposition, not play.
  - Status: ADDED_CONTEXT, integration.
- **FA-3. Information asymmetry.** Natsuki is the pair's information hub. She holds, and Yuuko is not shown receiving:
  - Asuka's brake assignment (S in both drafts);
  - Nozomi's jealousy confession (S in both drafts);
  - Mizore's explicit statement that she disliked the self that loved Nozomi (V13/S03/P0560-P0563, in the Ferris-wheel sequence; verified);
  - her own atonement theory (narration);
  - her envy of Mizore (narration);
  - her counter-allegiance motive;
  - her possessive fantasy.

  Yuuko holds little that Natsuki lacks. Her wait strategy, her personal motive for helping Mizore, and the reason only Nozomi holds Mizore's key are all told to Natsuki (YM YM-05). NM states part of this. YM lists two items but not the post-sleepover position, in which Yuuko hears the indifference-and-selfishness version of Natsuki's self-theory without its atonement core.
- **FA-4. Sincere lines and resets are produced by the pair, typically by the receiver.**
  - V02/S04/P0430-P0436: Natsuki gives; Yuuko, the receiver, teases.
  - V13/S04/P0569-P0573: Natsuki gives; Yuuko, the receiver, marks the frankness; Natsuki then turns to teasing herself.
  - V13/S04/P0760-P0765: Yuuko gives; Natsuki, the receiver, teases; Yuuko protests the reset.

  Each draft assigns the reset to its own subject as a personal "sentiment exit". The source supports a joint pattern instead, together with YM's own rival reading (the letter's complaint that Natsuki's teasing blocks thanks, V10/S13/P0081). Status: RIVAL_INTERPRETATION, which YM should adopt for the V13 instance.
- **FA-5. The order of thanks.**
  - Yuuko writes thanks first (the letter, graduation eve).
  - Natsuki speaks thanks first (V13/S04/P0569, the day after graduation).
  - Yuuko's spoken thanks (P0738) and her choice line (P0760) come later still, at the post-graduation sleepover.

  YM's RETIRED_Y3 placement reverses this order. NM's undifferentiated GRAD state hides it.
- **FA-6. Following the withdrawn partner.** One depicted occurrence (the courtyard, V13/S04/P0393-P0453) and one reported by the recipient (the post-Kansai detour, V10/S13/P0081). Both drafts treat the pattern as n=1. Status: recovery of unretained source evidence. The paragraph is cited by both drafts for other content; the detour content is retained by neither.

## 5. Phase table

Story-time phases of the relationship, with the triggering occurrences and how each draft indexes them. "Consistent" means the draft places the phase's evidence in compatible states without backporting.

| Phase | valid_from → valid_until | Triggering / defining occurrences | YM index | NM index | Consistency |
|---|---|---|---|---|---|
| P0 Acquaintance | middle school → Kitauji entry | Same middle school, "a friend of a friend" (V13/S02/P0050, P0219; S/R in both) | MINAMI_PRE | MS | Consistent (S only) |
| P1 Y1 confidants and rivals | Kitauji entry → Taki's arrival | Yuuko tells Natsuki her wait strategy (V13/S02/P0479-P0489, YM V); Natsuki's outburst, Yuuko's scolding and Natsuki's concession (P0743-P0746, P0822-P0832, verified); exchange of reasons for staying (P0835-P0870, S/V); Mizore "key" explanation, teasing apology, vow (P0874-P0904); a yearly contest already running (V02/S03/P0310, 「毎回負けるのに」) | Y1_OLD_REGIME | Y1 | Both index it correctly; both miss the Yuuko→Natsuki correction (FA-1) |
| P2 Y2 public antagonists, private co-carers | V01 → Y2 Kansai | Camp contest challenge (V02/S03/P0309-P0313); open allegiance conflict (V02/S04/P0239-P0243); Natsuki's sincere reassurance and Yuuko's tease (P0428-P0436); the three-person secret during the summer break (V13/S03/P0278-P0284) | Y2_KAORI_PARTISAN, Y2_MERIT_CONCEDED | V01, V02 | YM omits the allegiance conflict and the secret; NM mislocates the reassurance and forbids what P0430 shows |
| P3 Counterbalanced quartet | after the pre-Kansai exchange (V13/S03/P0290-P0298) → retirement and later | Natsuki gently stops Yuuko's attempts to make Nozomi notice (P0298); counter-allegiance (P0300) | Filed as an escalation inhibitor | V02 onward (NM3, U15) | NM consistent; YM misfiles it |
| P4 Designated pair | V04/S12 → Y3 April | Yuuko is surprised by Natsuki's post (P0018) and calls the pair the worst match (P0023); Natsuki knew her own post (P0019); Asuka's brake assignment to Natsuki (V13/S03/P0168, S) | BUCHO_DESIGNATE | VP-APPOINT | Consistent, except NM's "knew both" (C-8) |
| P5 Office: contested override | Y3 April → Kansai result | V08/S04 schedule quarrel; V09/S03/P0219-P0224 decided-for; V09/S04 fever night (P0489-P0560); courtyard (V13/S04/P0393-P0453); Kansai hug-fight (S); post-Kansai detour (V10/S13/P0081, reported) | BUCHO_Y3_EARLY / CONTEST | VP/V07-V08, VP/V09 | Consistent on the core mechanism. NM's "wordless" claim fails (P0502-P0506). The detour is missing in both |
| P6 Post-office ratification in role | Kansai result → handover | Yuuko endorses a forcible stopper, with Natsuki present (V09/S05/P0355-P0356) | BUCHO_POST_KANSAI | VP/V09 | Consistent |
| P7 Retired companions | handover → graduation eve | December: praise said to Nozomi (V10/S10/P0030); January: Sumire's band decided for both (V13/S02/P1034-P1039); February outings; late-February walk: acknowledgment, self-sufficiency, Natsuki's stake (V13/S04/P0343-P0353) | RETIRED_Y3 | RETIRED (to December), then GRAD (from January) | Compatible, but the boundaries differ by about two months; a joint simulation needs one phase key (see RR-NATSUKI-04) |
| P8 Graduation pivot | graduation eve → graduation day | The letter: written thanks, dependence, recognition dated to after retirement, the detour (V10/S13/P0001-P0006, P0079-P0086); morning crying banter seen by Natsuki and Nozomi (V10/S01/P0048-P0060 = V10/S13/P0061-P0069); Natsuki dry at the ceremony | GRADUATION | GRAD | YM consistent; NM misplaces V10/S01 |
| P9 Post-graduation spring: spoken reciprocity | day after graduation → university entry | Natsuki cried at home and thanks her aloud (V13/S04/P0565-P0570); sleepover: self-indictment and rebuttal, the choice exchange (P0718-P0768); gig; after-party (V13/S05/P0001-P0020) | **Not indexed: misplaced into RETIRED_Y3** | GRAD | YM backports the most intimate and reconciling exchanges to before the letter (C-1) |
| P10 University bandmates | university Y1 (V12/S02, August; V14/S07, after the August concert) | Natsuki leans on Yuuko at Mizore's concert (V12/S02/P0739); trip, licence camp, Natsuki privately decides to drive back (V14/S07, NM V) | UNI_MAINLINE, UNI_ENDSTATE | UNI-Y1/V12, UNI-Y1/V14 | Consistent; YM should adopt the P0018 anchor |

**Backporting check (task 3).** The one material backport is YM's placement of P9 inside P7. As placed, Yuuko says aloud 「だからアンタに感謝してるの」 (V13/S04/P0738) and the choice line (P0760) before she writes the letter. YM's own §23 step 1 then forbids "the candour of the letter before graduation eve", so the draft contradicts itself. NM backports nothing of this kind. Its fault runs the other way: it pushes Y2 and office sincerity forward, denying the early states lines the source gives them (C-4).

## 6. Joint predictions

Each situation gives the state, what each draft predicts for both characters, whether the predictions fit together, and any dependence on a third party or institution. The predictions are generated by me from the drafts and are not evidence.

1. **Office camp; Yuuko feverish and insisting on handling a junior's collapse** (BUCHO_Y3_CONTEST / VP/V09).
   - YM: Yuuko contests Natsuki's authority and asserts her status; she falls silent under a quiet threat; she complies only after a relay, with a demonstrative exit, and ratifies later through someone else.
   - NM: Natsuki cites bodily evidence, applies sarcastic politeness, threatens quietly, routes section matters to the manager and enlists a monitor. She does not win by fiat.
   - **Fit:** the predictions mesh, and the source confirms them (V09/S04/P0493-P0541).
   - **Third parties:** the manager's institutional role (Tomoe, P0500); the cancellable leaders' meeting (P0498); an adult supervisor (Niiyama, P0496); Kumiko as relay. Without Kumiko or another relay, neither draft can say whether Yuuko would comply. That is a joint limit.
2. **Natsuki accepts an invitation on behalf of both** (VP/V09, or January Y3).
   - YM: Yuuko goes, with ironic politeness, and objects to having been decided for.
   - NM: Natsuki decides for Yuuko (marked [E], n=1).
   - **Fit:** the behaviours mesh, but NM's confidence is understated. There are two occurrences in two states (C-7).
   - **Third party:** the inviter (Kumiko's circle; Sumire).
3. **High stakes: Yuuko moves to force Nozomi to face Mizore's hurt, with Natsuki present** (Y2 summer to late Y2).
   - YM: escalation in Y2 and gatekeeping later; Natsuki appears only as a restraint, which fails in an acute crisis.
   - NM: Natsuki physically intervenes, sides with Nozomi and challenges Yuuko. In calmer late-Y2 moments she gently stops Yuuko, and succeeds.
   - **Fit:** inconsistent. A joint simulation driven by YM would under-generate the open Yuuko–Natsuki conflict the source shows (V02/S04/P0240-P0243) and the success of Natsuki's later restraint (V13/S03/P0298).
   - **Third parties:** Mizore and Nozomi as allegiance anchors. After office, Kumiko as president becomes the channel Yuuko chooses (V10/S12, YM V).
4. **High stakes, private: one of them voices sentiment about the relationship** (post-graduation spring).
   - YM: Yuuko says it, then exits through a joke of her own.
   - NM: Natsuki deflects and gives a brief acceptance; she answers in kind only when unseen.
   - Source: Yuuko says it; Natsuki teases; Yuuko defends the moment; Natsuki answers unseen (V13/S04/P0760-P0768).
   - **Fit:** inconsistent. YM would have Yuuko undercut her own sincerity, where the source shows Natsuki doing it.
   - **Third parties:** none. The scene is Natsuki's room.
5. **Yuuko withdrawn after strain or failure in office** (BUCHO_Y3_CONTEST or POST_KANSAI).
   - YM (YM-08): she seeks solitude, sends the follower away, and takes relief only from Natsuki, under a hostile frame.
   - NM (NM6b): Natsuki follows under a 「ただの嫌がらせ」 frame.
   - **Fit:** consistent. Both should cite the second, reported occurrence (V10/S13/P0081) and raise support accordingly.
   - **Third party:** an audience of juniors inhibits both (YM-08; NM4).
6. **University: Mizore succeeds publicly with Nozomi present** (UNI states).
   - YM: Yuuko holds back and guards lightly.
   - NM: Natsuki watches Yuuko rather than the stage, teases her as overprotective and leans on her.
   - **Fit:** consistent, but YM lacks the received lean and Yuuko's grumbling acceptance (V12/S02/P0739).
   - **Third parties:** Mizore and Nozomi; no institution.

## 7. Required revisions and obligations

### 7.1 Required revisions — Yuuko draft (for its author)

- **RR-YUUKO-01 (material; phase backport).**
  - *Problem:* post-graduation material is filed under RETIRED_Y3 or GRADUATION. It includes:
    - the sleepover (OCC-076: P0630-P0770, including P0631-P0633, P0681-P0686, P0702-P0705, P0738, P0756-P0760);
    - the gig (OCC-077);
    - the after-party album page and 「部長やからね」 (OCC-078, V13/S05);
    - Natsuki's thanks the day after graduation (OCC-083, P0547-P0575).
  - *Required:* add a state for the day after graduation to university entry (`YUUKO@POST_GRAD_SPRING`), using V13/S04/P0547 and P0701 and V13/S05/P0001 as anchors, and move these occurrences there. Then correct every place that relies on the old placement:
    - §2 state table and "knows" rows;
    - §3 ("after retirement she thanks Natsuki aloud" → in late RETIRED she acknowledges Natsuki's help aloud while claiming self-sufficiency (P0347-P0349); she thanks Natsuki aloud only after graduation, after the letter);
    - §5 identity claims (「部長やからね」 is post-graduation);
    - YM-07 "Ratification, by state";
    - YM-09 "Acceptance through the role";
    - §9.3 and §13 Natsuki row ("from RETIRED" → spoken relationship sentiment from post-graduation);
    - §14 comfort row;
    - §18;
    - §22 state column;
    - §23 step 1, which as placed contradicts the draft's own data.
- **RR-YUUKO-02 (material; reset ownership).** In §9.3 and §14 ("sentiment exit by play"), the V13/S04/P0764-P0765 reset is produced by Natsuki's tease (P0763; 「茶化した夏紀に」, P0765), and Yuuko's thigh slap protests the lost moment (P0764). Recast as a pair-produced reset, usually started by the receiver (V02/S04/P0432: Yuuko as receiver; V13/S04/P0763: Natsuki as receiver). Strengthen YM-07's recipient-produced rival with this case. Keep V10/S13/P0084-P0086 as Yuuko's own written retraction.
- **RR-YUUKO-03 (material; missing allegiance conflict).** Add V02/S04/P0239-P0243:
  - Natsuki confronts Yuuko in what Kumiko reads as genuine anger [B] and defends Nozomi;
  - Yuuko's 「なんもせえへんかったから」 answers Natsuki;
  - in late Y2 Natsuki's gentle restraint of Yuuko's attempts to make Nozomi notice succeeds (V13/S03/P0298).

  Revise §8 (Y2 ladder: include peers' counter-allegiance), §19 (Yuuko→Natsuki conflict channel: an allegiance opposition over Mizore and Nozomi, not only bickering) and YM-01 inhibitors (the restraint succeeds against disclosure pressure, which is distinct from the failed physical restraint). Natsuki's counter-allegiance motive (P0300) must stay outside Yuuko's knowledge.
- **RR-YUUKO-04 (Y1 brake direction).** Use V13/S02/P0822-P0831 (inside OCC-007): Yuuko scolds Natsuki's outburst and prescribes waiting (P0828), and Natsuki concedes (P0824, P0829). Add to §9.3, §19 and YM-03 (the Y1 wait strategy applied to a peer). In Y1 Yuuko is Natsuki's corrector; the office brake reverses this direction.
- **RR-YUUKO-05 (Y2 knowledge and care).** Add V13/S03/P0278-P0285, a Y2-summer occurrence revealed late (REVEALED_NOT_NEW): Mizore voices her fears to Yuuko and Natsuki; Yuuko comforts her with 「無理せんでいい」; it is a three-person secret. Add it to the Y2 "knows" row and to §9.1.
- **RR-YUUKO-06 (post-sleepover knowledge boundary).** In the new state, Yuuko knows:
  - Natsuki's Mizore discomfort (P0719, P0722);
  - her denial of jealousy (P0723-P0724);
  - half-indifference about the Y2 audition (P0726);
  - the indifference and selfishness self-account (P0731, P0734).

  She is not shown to know Natsuki's envy (P0729), the atonement theory and the self-blame over Nozomi (P0733), the counter-allegiance (V13/S03/P0300) or the boyfriend fantasy (V13/S03/P0254). Add these to §20 constraints. Record P0720 (Yuuko does not defend Mizore against Natsuki's private criticism, Natsuki-focal [B]) as a qualifying case for the §20 limitation "does not stay neutral when Mizore is threatened".
- **RR-YUUKO-07 (received reciprocity).**
  - §19, Natsuki→Yuuko row: add Natsuki's spoken reciprocal choice (V13/S04/P0767-P0768), said after she checks that Yuuko is not looking.
  - §15 "Received from others": add Natsuki's lean at V12/S02/P0739, which Yuuko grumbles at but does not refuse.
- **RR-YUUKO-08 (reported occurrence).** Add the post-Kansai detour, Natsuki following her home, from the letter (V10/S13/P0081; re-presented at V13/S04/P0532, not counted twice), as [C], written and retrospective. Add it to YM-08 support (currently one full scene) and to YM-07. Also date Yuuko's recognition of Natsuki's role to after retirement (「引退してから気づいた」, P0083).
- **RR-YUUKO-09 (order of the dependence statements).** §21: the spoken claim of self-sufficiency (V13/S04/P0349, late February, before graduation [D]) precedes the written claim of dependence (V10/S13/P0083, graduation eve). Natsuki agreed with the first (P0351). Keep [G], but state the order.
- **RR-YUUKO-10 (voice).** §12 and §20: 〜んさ is not discriminating. Natsuki says 「どこがダサいんさ」 (V02/S03/P0301). Move it to the shared forms, with the Natsuki-voice bleed warnings.
- **RR-YUUKO-11 (co-presentation).** OCC-081 (V10/S01, Nozomi-focal) and OCC-080 (V10/S13) are one happening (V10/S01/P0001, P0048, P0059). Link them and count once. Note that the "parent" frame starts in Natsuki's remark (V10/S01/P0054-P0056) before Nozomi's irritation (P0058).
- **RR-YUUKO-12 (minor).**
  - UNI_ENDSTATE: anchor to V14/S07/P0018 (after the August music-college concert) [D].
  - BUCHO_DESIGNATE: add P0023, where Yuuko publicly calls the pair the worst match.

### 7.2 Required revisions — Natsuki draft (for its author)

- **RR-NATSUKI-01 (material; sincere lines before GRAD).** The rule appears in §4 (row "Spoken sincerity with Yuuko"), NM4 inhibitors, NM5, §13 Yuuko row, §18 VP states, §20 ("Do not give her a sincere spoken line to Yuuko before GRAD"; "wordless" in VP states) and §23.8. It is contradicted by:
  - V02/S04/P0428-P0430: in Y2, eyes averted, she tells Yuuko it was good Mizore had her, then denies consoling her (P0433);
  - V09/S04/P0502, P0504, P0506: in VP/V09, non-teasing appeals about trust and the joint resolution, in what the narrator calls 「本気の口論」 (P0501);
  - V13/S04/P0353: before graduation, she states her stake.

  Restate the development as a change of content, not of channel: from reassurance about third parties, and appeals about load, to statements about the relationship itself (P0768).
- **RR-NATSUKI-02 (mislocation).** OCC-020 is cited as V02/S03/P0298-0315, but that range is a clothes-insult exchange ending in a yearly contest challenge (P0309-P0312). The reassurance is at V02/S04/P0428-P0430. Fix §18 @V02 and §22. Add the yearly contest (「毎回負けるのに」, P0310) to the humour and competition rows.
- **RR-NATSUKI-03 (material; knowledge boundary).** §18 @GRAD says she tells Yuuko of "her envy (P0729)", and §19 says "envy … confided to her". Correct both: Yuuko asks 「嫉妬？」 and is told no (P0723-P0724). The envy (P0729) and the atonement theory and Nozomi self-blame (P0733) are narration only. Extend the rule "never tells Nozomi 罪滅ぼし" to Yuuko as well.
- **RR-NATSUKI-04 (material; chronology and phase key).** §0.6 #15 places three events "after graduation": the questionnaire stall (V13/S02/P0016-0024), Mizore's confession (V13/S03/P0560-0576) and Yuuko's guitar reason (V13/S04/P0319-0333). The date cues show:
  - V13/S02 present time is January (P0147; admission already decided, P0056);
  - V13/S03 is February (P0002), and the confession falls in the Ferris-wheel sequence of Mizore's admission-celebration outing (P0408; cues P0511-P0620);
  - V13/S04 opens past mid-February, two weeks before graduation (P0007); graduation is P0466; the day after is P0547; the sleepover follows graduation (P0701).

  Re-sequence §0.6. Mark every GRAD item as pre-graduation, graduation day, or post-graduation, or split GRAD, so that the order letter → Natsuki's spoken thanks → choice exchange is preserved, and so the draft can be joined to the Yuuko draft's states. Also restate "hears for the first time": she had long known that Mizore disliked herself (「ずっと前から知っていた」, V13/S03/P0562), and she had known Mizore's feeling for Nozomi since Y2 (P0278-P0284, P0298-P0299; NM3). What is new is Mizore's explicit statement.
- **RR-NATSUKI-05 (V10/S01).** Move V10/S01 from RETIRED to the graduation morning (V10/S01/P0001). Link OCC-058 and OCC-062 as one happening. Resolve U8 for V10/S01. Add Natsuki's "parent" gloss on Yuuko's tears (P0054-P0056) to §19.
- **RR-NATSUKI-06 (occurrence count).** OCC-082 and OCC-083 are one continuous conversation: P0734 → P0735-P0737 → P0738. "Two sleepovers" (§0.6) is unsupported in the paragraphs checked. Merge them and adjust the context-coverage counts.
- **RR-NATSUKI-07 (decided-for count).** Arbitration item 2 ("[E, n=1]") and §8 ("the one located example") both need a second case: V09/S03/P0219-P0224 (VP/V09). Upgrade to [D], two states.
- **RR-NATSUKI-08 (NM1 escalation).** "Deliberate, not impulsive" overstates. V13/S02/P0744 narrates an involuntary onset (「勝手に右手が扉をつかむ」, with the circuits "burning out") and adds that too much reason remained to call it impulse. P0745 adds a deliberate decision not to brake. Afterwards she tells Yuuko it happened before she knew it (P0829) [C]. Restate as involuntary onset with deliberate continuation, and keep her own account as a rival.
- **RR-NATSUKI-09 (Y1 brake direction).**
  - Add V13/S02/P0822-P0831: Yuuko corrects her after the fact, and she concedes.
  - Scope §8's "no instance of conceding" to overrides.
  - In §17 and §19, note that the office brake reverses the Y1 direction.
- **RR-NATSUKI-10 (NM6b and NM5).**
  - NM6b: add the post-Kansai detour reported in Yuuko's letter (V10/S13/P0081 [C]; re-presented at V13/S04/P0532). This gives two cases, one depicted and one reported. Extend `valid` through the Kansai result. Revise "No such scene is available".
  - NM5 "Characteristic errors": the complaint that Natsuki will not let her say thanks is Yuuko's written claim (V10/S13/P0081) [C], re-presented when Natsuki reads it. It is not [B].
- **RR-NATSUKI-11 (appointment knowledge).** In §17 and §18 @VP-APPOINT, she knew her own post (V04/S12/P0019). When she heard of Yuuko's (P0022) is [G]. Takuya's narration says the room did not know the vice-president choice (P0014) [B].
- **RR-NATSUKI-12 (attribution).** §14: P0681's pastel roomwear is Yuuko's. Keep P0554 (pastel-pink denim skirt, dressing up for Yuuko after graduation, P0553-P0554). Re-describe OCC-081.
- **RR-NATSUKI-13 (labels).**
  - V09/S05/P0356 is Yuuko's utterance [A]/[C].
  - P0353 shows Yuuko inferring that Asuka weighed her having reliable companions, not inferring the brake assignment (§17, §19).
  - NM6a transfer limits: V13/S04/P0445 is Natsuki's thought, not something she "says".
- **RR-NATSUKI-14 (allegiance conflict).** With OCC-023 now verified (V02/S04/P0239-P0242), add to §8 "With Yuuko" one open conflict in which Natsuki challenges Yuuko on Nozomi's behalf. Cross-reference it in U15.
- **RR-NATSUKI-15 (voice, minor).** Add 〜んさ as attested (V02/S03/P0301). Add a "Yuuko-voice bleed" warning that mirrors the Yuuko draft's: ironic politeness, でしょうが and 〜んさ are shared.

### 7.3 Obligations for held models (future run; no edits)

- **OBL-KUMIKO-01.** The held Kumiko monograph cites V09/S04/P0481-P0553 for "near-overreach in the Mizore/Nozomi matter … Yuuko and Natsuki help limit the intervention". In the paragraphs I checked (P0488-P0520, P0536-P0541), the passage is the Yuuko–Natsuki fever argument, with Kumiko as hidden witness, then Natsuki's whispered monitor request and Kumiko's intercession with Yuuko. No limiting of Kumiko's Mizore/Nozomi intervention appears there. A future run should verify the locator in the unread paragraphs (P0481-P0487, P0521-P0535, P0542-P0553). It should also consider recording Kumiko's relay role in this pair mechanism (P0520, P0538).
- **OBL-ASUKA-01.** The held Asuka monograph treats Yuuko and Natsuki as a designed pair (V13/S03/P0135-P0189), which is consistent with both drafts. A future run should make two things explicit there:
  - the design is shown conveyed to Natsuki; Yuuko builds her own partial theory (V09/S05/P0353) [C];
  - in Y1 the corrective direction ran from Yuuko to Natsuki (V13/S02/P0822-P0831), so the brake is an installed office role, not a pre-existing relational direction.

  This is a check, not a found error.
- **Reina, Shuuichi.** No obligation arises from this configuration.

## 8. Verdict

**PASS_WITH_REQUIRED_REVISIONS (configuration).**

**Compatible as is:**
- the office mechanism (Yuuko contests, Natsuki overrides with evidence and a quiet threat, compliance through a relay, ratification later; verified);
- the courtyard night;
- the knowledge asymmetry around Asuka's design.

**Not yet usable for joint simulation outside the office phase:**
- **Phase indexing.** The Yuuko draft backports the post-graduation exchanges (spoken thanks, the choice line, 「部長やからね」) to before the letter (RR-YUUKO-01). The Natsuki draft's GRAD state mixes pre- and post-graduation events and misorders them (RR-NATSUKI-04).
- **Reciprocity rule.** The Natsuki draft forbids, before GRAD, sincere lines the source gives her in Y2 and in office (RR-NATSUKI-01).
- **Knowledge boundary.** The Natsuki draft has her confide envy to Yuuko when she denies it (RR-NATSUKI-03).
- **Flattened asymmetries.** Both drafts flatten four asymmetries: the brake ran from Yuuko to Natsuki in Y1, the allegiances over Mizore and Nozomi mirror each other, the reset is produced by the pair, and Natsuki holds most of the pair's information.

Re-audit after the RR-YUUKO-01–03 and RR-NATSUKI-01–04 revisions, using a shared phase key such as §5 of this record.
