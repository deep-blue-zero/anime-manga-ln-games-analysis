---
title: "REV-X-MAYU — adversarial and name-and-reference review of the Kuroe Mayu monograph draft v0.1"
artifact_id: REV-X-MAYU
artifact_type: macrp_adversarial_review
run_id: HIBIKE-MACRP-2026-12-A
participant_role: "Reviewer B — adversarial and name-and-reference (MACRP protocol §10.1; handoff contract §15.6)"
subjects: [Kuroe Mayu]
reviewed_artifact:
  path: drafts/MAYU/HIBIKE_MAYU_CHARACTER_MONOGRAPH.md
  sha256: 8676bf403439da3769b377e5549f8a8bb49397b3becf1a0bd28b2ef1c037332e
companion_inputs:
  - path: drafts/MAYU/INT-MAYU_RECONCILIATION.md
    sha256: 0ec3054cc69e6f694520d560939ef2addd7d6bdccfb9954c448691ad838bf862
  - path: drafts/MAYU/INT-MAYU_LEDGER_CHANGES.md
    sha256: 1b28afc2b7bf159d20e57d9c2782d1561e596c98d123c8dee4df1d24eb69e09a
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
---

# REV-X-MAYU — adversarial and name-and-reference review

## 1. Receipt

**Role.** Participant REV-X-MAYU, Reviewer B (adversarial and name-and-reference), run HIBIKE-MACRP-2026-12-A, stage 4. I did not write the draft or its companions.

**Context separation.** I worked in an independent subagent context, launched by the principal with a message naming five packet files and their SHA-256 values. I received no principal diagnosis, no other reviewer's output and no specialist finding record.

**Packet verification.** SHA-256 values computed before work. All matched the launch message:
- `packets/COMMON_PACKET_W2.md` 40eb9593…0c1;
- `packets/COMMON_PACKET.md` 52dc497c…31b;
- `packets/AMENDMENT_A3.md` f9b76c8a…642;
- `packets/AMENDMENT_A4.md` f4c38a14…fb8;
- `packets/REV-X-MAYU.md` 37bad070…0fb0.

The draft's SHA-256 matched the brief (8676bf40…332e).

**Other packet material opened (disclosed).**
- `packets/AMENDMENT_A1.md`, read in full, because COMMON_PACKET_W2 says it applies unchanged.
- `packets/W3_BRIEF_MANIFEST.json`, which holds only file names and hashes. I opened it to identify Reviewer A's brief.
- `packets/REV-F-MAYU.md`. My brief says the governance paths and front matter are "as for Reviewer A". I ran a Grep for role, path and front-matter lines (lines 10, 12, 13, 31) and read lines 31–33. I saw Reviewer A's role line, its governance paths, its front-matter specification and the first words of its section list. I read none of its tasks.
- A listing of the `packets/` directory, which showed other participants' brief file names. I opened none of those files except the two above.

**Governance read (read-only).**
- MACRP protocol §7–§10 (full).
- Generic character reconstruction method §14–§19, plus its §VII failure-mode list, which protocol §10.1 invokes.
- Handoff contract §15–§15.6 (full).
- The section-heading lists of these three files.

**Inputs actually inspected.**
- The draft: read in full.
- `INT-MAYU_RECONCILIATION.md`: read in full.
- `INT-MAYU_LEDGER_CHANGES.md`: Grep only, for lines matching my findings (propagation check). I saw lines 73, 79, 80, 112, 157, 162, 208, 222, 284, 301, 358, 421 and 425.
- Baseline artifacts: **none opened**. I made no independent baseline comparison.
- `findings/`: none opened. I ran one filtered listing (`ls findings/ | grep REV-X-MAYU`) to check whether my output path already existed. It displayed no file names.
- No other draft opened.

**Source ranges actually read** (working-plane text; every paragraph displayed in full is listed):

| Volume | Ranges | Paragraphs | Share |
|---|---|---|---|
| V11 | S02 P0179–0183, P0726, P0766–0770; S03 P0368, P0520, P0546, P0561, P0774–0778, P1055–1059; S04 P0086–0091, P0097–0099, P0104–0110, P0294, P0437, P0451, P0634, P0680, P0775, P0991–0996, P1036–1043 | 61 / 3495 | 1.7% |
| V12 | S02 P0193; S03 P0378, P0381, P0722, P0726, P0834–0850, P1061, P1063, P1187; S04 P0118, P0136–0138, P0339–0341, P0349–0357, P0364–0371, P0380–0392, P0439–0442, P0506–0511, P0568, P0605–0608, P0617–0620, P0828, P0837, P0860, P0927, P0943, P1082, P1093–1096, P1213–1216 | 95 / 3315 | 2.9% |
| V14 | S03 P0010, P0015, P0018–0022, P0056–0060; S06 P0051–0053, P0057–0065, P0104; S09 P0023, P0038, P0093, P0097, P0107–0108; S10 P0042–0049, P0066–0072, P0077; S12 P0040; S14 P0354, P0475, P0480, P0580–0583, P0795 | 56 / 2166 | 2.6% |
| other | none (V10, V12 S05 and V13 only by locator-only search) | 0 | 0% |

**Reading method and bound.**
- Every window is a paragraph that either the draft cites or one of my own searches located, with at most about five paragraphs of context on each side (A4).
- Where several located paragraphs lay close together, their windows abut (for example V12 S03 P0834–0850, built from hits at P0837, P0839, P0843 and P0849). No whole scene was read.
- Besides the reads above, I ran locator-only searches that displayed locators without text: name presence in V10, V12 S05 and V13; offer, anger, irony, touch, receipt, written-message and photo terms co-occurring with 真由; address forms.
- Order of work: I read the draft and the reconciliation first, then opened source windows to test claims. My source reading was therefore not blind to the draft's interpretation.

**Tools.** A display and Grep helper with a read log, kept in `_scratch/REV-X-MAYU/` (`show.py`, `read_log.jsonl`). It ran under isolated Python, with the working plane, not any scratch folder, as working directory. I wrote no other file except this record.

**Amendment A3 disclosure.**
- (a) I never listed the runtime's shared session scratchpad or any of its subfolders.
- (b) I never opened, read or ran any file there. I never opened `draw.py` or anything in a folder named `pd3`.

**Probe material seen.** None. I never opened `coordinator/` or `probes_custody/`, used the web, or ran git.

**Auto-loaded instructions observed.** I used none of these as evidence:
- the workspace `AGENTS.md` (file-placement and git rules);
- the user's memory index;
- a git-status snapshot of an unrelated repository branch;
- a commit-attribution reminder;
- an environment block naming a session scratchpad path, which I did not use.

**Latent-knowledge statement.**
- I recognize the work and franchise.
- Before checking, I recalled that Katou Hazuki is female. I used only the source for that point (V12 S03 P0848, 彼女 referring to 葉月).
- I am generally aware that an anime adaptation of Kumiko's third year exists. I did not use it.
- No recalled event or detail is used as evidence.

**Observed model and effort settings.** The runtime reports model identifier [model identifier withheld: operator rule, no model identifiers in repository artifacts; as recorded by the participant; matches the owner-specified model: yes]. Effort: UNKNOWN.

## 2. Sampled scope

**Reviewed in full against my own reading:** the draft, all 24 sections.

**Tested against source:**
- Load-bearing claims of the thesis (§3), MM1–MM3, MM8, MM11, §17 and §20–§23.
- The §21 rival-reading table.
- The Kanade, Kumiko and Hazuki references.

Each test was either a targeted counterexample search or a check of the cited window.

**Not tested** (no implication of verification):
- the voice statistics in §12 (turn counts, sentence-final frequencies);
- head-tilt and brow counts (§15);
- most preference-table rows (§14);
- V14 S01, S02, S04, S14 (beyond P0475, P0480, P0580–0583 and P0795) and S15;
- the Okinawa items;
- V12 S02 pool content;
- V12 S03 P0512–0516 and P1100–1142;
- V11 S02 P0940–0963;
- most specialist-only (`S`) occurrences, except V14 S06 P0051–0065 and V12 S03 P0834–0850, which I sampled.

No baseline artifact was opened. Baseline dispositions in the draft and reconciliation (E-01 to E-14) were not re-audited.

**Search limits.** Name-based searches (真由, 黒江) miss pronoun-only or unnamed appearances. Co-occurrence searches return only paragraphs that contain both terms.

## 3. Rival readings

Disposition key:
- **KEPT**: the draft records the rival.
- **REJECTED-E**: the draft rejects the rival with evidence.
- **OMITTED**: the draft silently omits the rival.
- **MISREPRESENTED**: the draft records the rival but mischaracterizes it.

| # | Draft mechanism or attribution | Strongest rival reading the source supports | Evidence | Draft disposition |
|---|---|---|---|---|
| RV-01 | MM1 / §3: "she offers, but does not act". The speech/action split is treated as her disposition, with "action" won by ensemble pleasure and doing what she is asked | **Compliance with explicit asks.** Each time she raised withdrawal, a valued peer put the merit norm to her. She never acted against it, and the offers ended after the third, most explicit ask | Kumiko answers offer 1 with Reina's best-members norm (V11 S04 P0105–0106, ベストメンバーで挑みたい), after her interior at P0105. Kanade's merit argument (V11 S04 P0564–0568). Kumiko's explicit request at the stair landing: 公平にオーディションで競いたい (V12 S04 P0384); 全力で挑んでほしい (P0386). No offer after P0395 | **Partly KEPT** (Kanade only). P0105–0106 lies outside the integrator's V11 window. P0384–0386 was read but is not used in MM1, and §17 contradicts it (CX-01, CX-02) |
| RV-02 | Same | **Untested acceptance.** No one ever accepted an offer, so what she would do if accepted is unknown. Her first offer asks whether withdrawal is *possible* (辞退とかできないのかな, V11 S04 P0087), which is a question about an institutional route. She says she never wished to withdraw at Seira (P0099) | V11 S04 P0087, P0099 | **OMITTED.** "Does not act" is written as a disposition; it should be an evidence gap on acceptance plus an observed absence of unilateral action |
| RV-03 | MM1 appraisal: not displacing or distressing the insider; "routed through the affected person" (§3) | **Group-climate motive, voiced to the group and to friends.** Her stated reason at the stair landing is the club atmosphere: 部の雰囲気が丸くなるなら (V12 S04 P0369). Offer 1 is put to the group and invokes long-standing members generally (V11 S04 P0087–0091). She discussed the topic with Midori (P0369; Midori's report, V12 S03 P0843) | V12 S04 P0367–0369; V11 S04 P0091; V12 S03 P0843 | **Partly KEPT** ("others' happiness", "long-standing members first"). P0369 is uncited. "Routed through the affected person" is contradicted (CX-04) |
| RV-04 | MM1, MM7, §21 "hated outsider" (HYPOTHESIS, from the baseline) | **Positional reading: a transfer student's constraint, not a personal trait.** Midori: 転入生やねんから言えへんこともある (V12 S03 P0845). Kumiko suspects her reserve is a response to the surrounding mood and likens it to Kanade's and Asuka's self-protective self-suppression (V12 S04 P0354–0355). Mayu's own narration says her transfer-student conduct became practised, 板についてきた (V14 S09 P0097) | V12 S03 P0845; V12 S04 P0354–0355; V14 S09 P0097 | **OMITTED.** The two source-attributed rivals and the S09 support are absent. Failure mode 10 (role mistaken for personality) is not examined. Mayu rebuts Kumiko's version at P0365–0369, so the rival is contested, not refuted |
| RV-05 | MM2: inclusion and memory over distinction; "membership itself is not a matter of indifference to her"; §3 "She **wants in**: membership" | **Deference covers membership too, and results matter.** Offer 1 gives up the competition slot itself (私が出ちゃうとひと枠埋まっちゃう, V11 S04 P0091), not only the solo. After the national result she says it is best that Kumiko plays and Kitauji gets results at nationals (V14 S10 P0048) | V11 S04 P0091; V14 S10 P0048 | **OMITTED.** There is no arbitration between the A-membership wish (V11 S03 P0793) and seniority deference. P0091 was read by the integrator but not integrated |
| RV-06 | §3 thesis: "Others repeatedly misread her as calculating, alien, pitying or ambitionless"; §21 sincerity row | **Kanade's 強欲 reading is a sincerity-compatible rival, not a pressure-tactic claim.** She is faithful to her own desire, and its content is everyone's happiness; she is taken for a self-sacrificing good person but is "selfish" (V14 S10 P0068–0070). "Ambitionless" matches her own account: 本当にこだわりがない (V12 S04 P0367). The pity effect is conceded in draft §11 | V14 S10 P0068–0070; V12 S04 P0367 | **MISREPRESENTED.** §21 files 強欲 under "a pressure tactic", and §3 labels the readings misreadings. Kanade's theory competes with the draft's self-sacrifice framing (MM1, MM4) on the draft's own evidence |
| RV-07 | MM3 appraisal: "She does not have to think herself at fault" | **Self-fault search first, then a no-fault conclusion.** At 12 her first thought is that she may have hurt Ruriha unknowingly, and she waits without disliking her (V14 S09 P0023). Only later does she conclude she was blameless (P0038). This is a dated, focal [A] analogue of the Kitauji norm-check, 私、変なこと言ったかな (MM6) | V14 S09 P0023, P0038 | **OMITTED** (P0023 is outside the integrator's S09 windows) |
| RV-08 | MM3 inhibitor ("a request that would require her to stop lowering herself is not honored"); MM11 ("distress wins") | **Framing decides.** A prohibition voiced as reproach (二度とそういうこと言わないで, V12 S03 P0524) is followed by more offers. A request framed as Kumiko's own wish (私は…北宇治が見たい / 全力で挑んでほしい, V12 S04 P0386) is followed by one more yield remark (P0390), then no further offers, and by full effort (V14 S10 P0046, P0048). HYPOTHESIS | V12 S03 P0524; V12 S04 P0386–0390 | **Partly KEPT.** "Stair-landing confrontation" is among the [G] causes, but the draft does not discriminate the two request types, and the MM3 inhibitor overstates "not honored" |
| RV-09 | MM8: "goes looking for someone practising alone" | **Approach on cue or by chance.** In V11 she was looking for a practice spot and heard the euphonium (V11 S04 P0995). The V14 S06 meeting with Kanade is a chance encounter on a walk: こんなところで何やってるの？ (P0058), お散歩だよ (P0065). Kanade was looking at the sky, not practising (P0061) | V11 S04 P0993–0995; V14 S06 P0057–0065 | **Contradicted** for S06 (CX-05). The draft correctly rejected the parallel S10 P0020 instance but kept this one |
| RV-10 | §11 / §21 moving: compartmentalized truth vs defended narrative | **Supports compartmentalization.** In her focal summary of the Kitauji period, days at Kitauji are enjoyable, yet she remembers past friends at odd moments (北宇治で過ごす日々は楽しいが, V14 S09 P0107) | V14 S09 P0107 | **KEPT** as a rival, but this [A] evidence is unused. It was read by the integrator |
| RV-11 | §12 / §21: standard Japanese is her family register; social adaptiveness is [E], "the source does not state" | **Learned transfer-student self-presentation is stated**, though not for language: 転校生としての振る舞い方も板についてきた (V14 S09 P0097) | V14 S09 P0097 | **Partly REJECTED-E** (the family register is stated at V11 S02 P0185). The rejection should be narrowed: adaptiveness of *conduct* is source-stated; adaptiveness of *register* stays [E] |
| RV-12 | MM10: outcome reception | Kanade perceives her as satisfied from the heart that Kumiko plays (V14 S10 P0049) | V14 S10 P0049 [C] | Consistent; uncited. No rival |

## 4. Counterexamples

Searches in uncited source that contradict or bound the draft's rules. Each item notes whether the occurrence was read by the integrator ("INT-read") or lies outside its windows ("outside INT"). Baseline retention was not checked.

| CX | Locator (focalizer) | What it shows | Draft rule affected | Class |
|---|---|---|---|---|
| CX-01 | V11 S04 P0105–0106 (K) | Before the Kyoto audition, Kumiko's answer to the withdrawal question invokes Reina's ベストメンバー norm; P0106 follows Kumiko's interior at P0105. Mayu's reply is not shown within P0107–0110. Outside INT | §17 "She had auditioned fully in all three auditions **without any such norm**"; §20; ledger change set line 79 ("without any special norm") | NEW_COUNTEREXAMPLE → MATERIAL_CORRECTION of the draft |
| CX-02 | V12 S04 P0384–0387 (K) | Two days before the national audition, Kumiko asks her directly to compete at full strength. Kumiko's interior: たとえそれが、真由の望みでないとしても. INT-read, not integrated | §17 (as CX-01); MM3 inhibitor; MM1 "what ended the offers" | NEW_COUNTEREXAMPLE (integration) |
| CX-03 | V11 S04 P0091 (K) | Offer 1 covers the competition slot (ひと枠) as well as the solo. INT-read | MM2 ("membership not a matter of indifference"); §3 "wants in"; MM1 trigger ("contested euphonium position: soli, seat, part configuration") | NEW_COUNTEREXAMPLE (integration) |
| CX-04 | V11 S04 P0087–0091 (K); V12 S03 P0843 (K, Midori's report); V12 S04 P0369 (K) | Withdrawal talk is addressed to the gathered group, where Hazuki and Midori react first (P0088–0089), and is discussed with Midori | §3 "routed through the affected person" | NEW_COUNTEREXAMPLE |
| CX-05 | V14 S06 P0057–0065 (Ka) | Chance encounter on a walk; Kanade not practising | MM8 response range ("the night walk to Kanade" as seeking out someone practising alone); ledger change set line 358 | MATERIAL_CORRECTION (outside INT; specialist claim not re-checked) |
| CX-06 | V11 S04 P0993–0995 (K) | She was looking for a practice spot and heard the sound | MM8 "goes looking": only V12 S04 P0340 (やっぱりここにいたね) clearly shows seeking, and it is toward Kumiko | INCREASED_SPECIFICITY (bounds the rule) |
| CX-07 | V14 S06 P0060, P0063 (Ka) | Kanade deliberately smiles (意図的に, P0060); her startle at Mayu's closeness is inward (内心で, P0063) | §6.4 and MM8 "characteristic error: she misses … Kanade's inward recoil" | MATERIAL_CORRECTION. Mayu had no signal to read; this is a concealed interior, not her perceptual error |
| CX-08 | V14 S09 P0023 (M) | Self-fault hypothesis and wait-without-disliking at 12 | MM3 appraisal; MM6 has a childhood analogue | NEW_EVIDENCE / bound (outside INT) |
| CX-09 | V14 S09 P0097 (M) | Seira is 清良女子高校, a girls' school, chosen because it is a strong band. It suited her because there was no trouble arising from the presence of boys. Transfer-student conduct had become practised | §9.3 (romance), MM8 transfer limit (boys), §12/§21 adaptiveness, §2 identity (the draft never says Seira is a girls' school) | NEW_EVIDENCE (outside INT) |
| CX-10 | V14 S09 P0107 (M) | Kitauji-period interior: days at Kitauji are enjoyable; she recalls past friends | §1 / §21 "Kitauji interior: gap"; §11 moving row | Bound: there is no *scene-level* Kitauji interior, but there is one summary statement. INT-read, not integrated |
| CX-11 | V12 S03 P0834–0850 (K) | Mayu is **absent**; Midori, Hazuki, Reina and Kumiko discuss her. Midori: the two players are equal and the difference is taste (P0834). Hazuki: あの子はあの子で遠慮しすぎ (P0846). Kumiko: 遠慮ぐせ; she casually offers to withdraw from the audition (P0849, a re-presentation) | Resolves the reconciliation's unchecked limit (R-63, C-33) for this window. §16 locator for Midori's "taste" claim (draft cites only P0582) | ADDED_CONTEXT; KNOWLEDGE_BOUNDARY confirmed (outside INT) |
| CX-12 | V14 S10 P0048 (Ka) | Results matter to her: it is best if Kumiko plays and Kitauji gets results at nationals | MM2 and §10, which rest on her self-report こだわりがない (V12 S04 P0367) | Bound on a self-report taken as the full account (INT-read) |
| CX-13 | V12 S04 P0137–0138 (K) | 私はいつも正直なんだけどな (P0138) answers Kumiko's 自分の気持ちに正直でいていいんだよ？ | §5.5 and §10 cite "V12 S04 P0130 area" | Locator correction |
| CX-14 | V12 S04 P1093–1094 (K) | Mayu hands Kumiko a photo whose back carries Kaho's and Kanade's messages and four unattributed animal drawings | §12 "No text authored by Mayu exists" | Limit only: authorship of the drawings unknown |

**Searches that found no counterexample** (these support the draft):
- **No norm-check in V12 or V14** other than V12 S04 P0135. The V11 S02 P0182 and P0769, S03 P1058 and S04 P1040 hits and the V12 S04 P0510 hit are other speakers or narration.
- **No offer after V12 S04 P0395.** Offer-term hits at P0568, P0607, P0618–0620 and P0860 are narration or others' speech. In V14, the S12 P0040 and S14 P0354 hits are not Mayu's.
- **No Mayu–Taki co-occurrence in V11 or V14.** V12 co-occurrences (S03 P0726, P0837–0843; S04 P0477–0478, P0927) are others' speech or narration.
- **No anger or irony term attributed to Mayu.** The V12 S04 P1094 and V14 S10 P0043 and P0077 hits concern others. V12 S04 P0420 falls within the scene the draft records as Mayu-absent (P0396–0447) and was not read.
- **No photograph term near her name in V14 S14 or S15**, so the claim "after retirement, untested" stands.
- **Absent by name** from V10, V12 S05 and V13.
- **No 真由先輩 from Kanade before V14 S10 P0085.** The V12 hits are juniors' (S03 P0378, P0381; S04 P0828, P1082).
- **Attributions confirmed:** Shuuichi's bare 黒江 (V12 S03 P0722); Taki as the speaker of the V14 S14 P0582 entrance note (P0583).

## 5. Failure-mode findings

| FM | Failure mode | Finding | Severity |
|---|---|---|---|
| FM-01 | State collapse | Largely avoided. The state table is careful, REVEALED_NOT_NEW items are dated, and post-retirement conduct is not backported. Residual: the thesis speaks of a "largely stable Mayu" while MM3's childhood form (enacted self-change, S09 P0083–0090) differs from its Kitauji form (verbal offer with no change absent a concrete request, V11 S04 P1038–1041). The draft notes this but does not state it as a state difference | Minor |
| FM-02 | Caricature | (a) The §23 calibration rule ("if a draft line from her is … competitive … it is wrong") would suppress her attested statements of serious effort: 手を抜いたわけじゃない (V14 S10 P0046); ちゃんと本気でやった (P0048). (b) The thesis generalizations "wants in: membership" and "routed through the affected person" turn a mixed record into a single trait (CX-03, CX-04) | Material |
| FM-03 | Over-hedging / over-abstention | (a) §23-A "After V12 S04 P0395, abstain on whether she would still offer": the source gives an opportunity (two days to the audition, the audition, the result) and an observed absence. A bounded prediction (no further offer in the rest of the club season; cause [G]) is supported. (b) §20 "Abstain: her appraisal of Kanade": interior is unknown, but conduct supports predictions (seeks her liking, V11 S03 P0246, V14 S06 P0071, V14 S10 P0072; delighted repair, P0083–0087; necklace gift, V14 S15). Abstention should be confined to interior | Material (a); minor (b) |
| FM-04 | Self-description taken as a full account of motive | MM2 and §10 rest on [B] self-reports (こだわりがない; いつも正直) and are not bounded by her own counter-statements (V14 S10 P0048) or conduct (V11 S04 P0091; S10 P0022 evasion). Conversely, the thesis treats others' readings as "misreadings", which privileges self-report (RV-06) | Material |
| FM-05 | Other characters' perception taken as fact | Kanade's concealed recoil is booked as Mayu's perceptual error (CX-07). Elsewhere [C] labels are used well | Material (one item) |
| FM-06 | Omitted ordinary life | The girls'-school fact and its stated appeal (S09 P0097), and Kitauji enjoyment (S09 P0107), are omitted. Otherwise §14 is strong | Minor |
| FM-07 | Mechanisms lacking arbitration between competing motives | MM1's action-side "winner" (ensemble pleasure) cannot be separated from compliance with three explicit asks (RV-01); "evidence cannot tell" should be recorded. MM2 has no arbitration between the membership wish and seniority deference (CX-03) | Material |
| FM-08 | Disconfirming observations that are not real tests | MM3's disconfirmer is escaped by "when no third party's comfort is at stake". The prohibition case (V12 S03 P0524 → further offers) already meets it unless the club atmosphere is counted as a third party, which makes the rule unfalsifiable. MM11's "distress wins" is circular: further offers *increased* Kumiko's distress (限界, V12 S04 P0351; 不快感, V12 S03 P0775), so "perceived distress" can only be Mayu's unobserved perception. MM1's "offers aimed at someone who is neither an insider nor valued" is elastic (Midori and the group received withdrawal talk) | Material |

## 6. Name-and-reference check (handoff §15.6)

**Sampled scope.**
- Opening: reading note, §1–§3.
- Substantial middle: §6 and §7 (MM1–MM11).
- Every major relationship section: §9, §13, §19.
- Exit state: §18 `MAYU@V14_POSTRET`, §20, §23, §24.
- §16 and §21 where they touch persons.

I asked the §15.6 questions of each sample. Known people are generally named, and focalizers are stated for most perceptions.

**Classified findings.**

| NR | Location | Finding | Class | Materiality |
|---|---|---|---|---|
| NR-01 | §6 item 1; §9.1 | "tells Hazuki to stop tipping **his** chair" / "telling Hazuki **his** chair is unsafe". Hazuki is referred to as 彼女 (V12 S03 P0848); the scene is V11 S03 P0777 | INCORRECT_IDENTITY_OR_ATTRIBUTION | Material for simulation (gender of a peer; MM8 "no touch toward boys") |
| NR-02 | §21 sincerity row | Kanade's 強欲 is attributed as a "pressure tactic" reading. Kanade's stated theory is sincere desire-fulfilment (V14 S10 P0070) | INCORRECT_IDENTITY_OR_ATTRIBUTION (belief attributed to a character) | Material |
| NR-03 | §6.4; MM8 errors | Mayu is credited with missing "Kanade's inward recoil". The recoil is Kanade's concealed interior, which Mayu cannot know (V14 S06 P0060, P0063) | KNOWLEDGE_BOUNDARY_REQUIRED | Material |
| NR-04 | §3 thesis; §23 scenario A | "When her competence threatens **a valued insider** … routed through **the affected person**". Every observed case is Kumiko, and no offer reached Kanade at Kansai (draft MM1). The role label generalizes a single-person pattern into a transferable class | UNNECESSARY_GENERICIZATION | Material (licenses unsupported transfer) |
| NR-05 | §21 handshake row; §19 | "Ririka's hearsay: wordless (V12 S04 P1215, らしい)". The hearsay's source is unnamed; Ririka is credited only with the evaluative remark 認めるところがあったのかも | INCORRECT_IDENTITY_OR_ATTRIBUTION | Minor |
| NR-06 | MM2 errors; §21 Asuka row | "Asuka's secondhand theory, via Kumiko" can be read as Kumiko reporting Asuka's words. In fact Asuka speaks on page (V12 S04 P0608, P0618–0620) on Kumiko's account (P0607), with Kaori present (P0606) | AMBIGUOUS_REFERENT | Minor |
| NR-07 | §2, §4, §18, §21 | "the group photo" (V12 S04 P0826–0837) is Kaho's photo of Kumiko, Kanade and Mayu (Kaho's invitation at P0828; posing at P0837). The phrase suggests a club photo and obscures who is present, which matters for 二人とも (P0834) and the V14 S04 ordering question | AMBIGUOUS_REFERENT (event and participants) | Minor |
| NR-08 | §1 names | "Kumiko, Reina, Midori, **Hazuki** and Tsubame call her 真由ちゃん". Hazuki refers to her as bare 真由 in third person (V12 S03 P0839, P0844). Her direct address was not verified under A4 | Unverified address claim (no class assigned; limit) | Minor |
| NR-09 | MM1 (president, soli holder); §13 (Hashimoto, Taki); §17 (Team Oumae) | Role labels carry the trigger or institutional structure, and the person is named | JUSTIFIED_ROLE_REFERENCE | — |
| NR-10 | §2 (S09 history unknown to Kitauji characters); §17 (factional talk) | Knowledge boundaries are stated. CX-11 confirms that Mayu is absent from the V12 S03 P0834–0850 discussion | KNOWLEDGE_BOUNDARY_REQUIRED (correctly handled) | — |
| NR-11 | whole sample | No concealed or unnamed identity requiring anonymity | SOURCE_REQUIRED_ANONYMITY: none | — |

**Exit-state sample.** The §18 V14_POSTRET names (Kumiko, Reina, Hashimoto, Taki) are consistent. The Taki attribution at V14 S14 P0582 was confirmed (P0583).

## 7. Required revisions and optional improvements

**Required revisions.**

- **RX-01 (§17, §20, §2; ledger change set line 79).** Delete "without any such norm". State that:
  - the best-members norm was put to her before Kyoto (V11 S04 P0105–0106);
  - Kumiko explicitly asked her to compete at full strength before the national audition (V12 S04 P0384–0386);
  - her response to the later speech is still not shown (P0804).

  Keep the correction that the speech is not the cause of her participation.
- **RX-02 (§3, MM1, §23-A).** Replace the disposition "she offers, but does not act" with three separate statements:
  - observed: no unilateral withdrawal and no approach to Taki despite opportunity;
  - evidence gap: no offer was ever accepted, so abstain on her conduct if one were (cite V11 S04 P0087 and P0099);
  - "evidence cannot tell": the action-side winner cannot be separated from compliance with explicit asks (Kanade at V11 S04 P0564–0568; Kumiko at V11 S04 P0106 and V12 S04 P0386).

  Add the stair-landing request as a candidate cause of the offers ending, [G].
- **RX-03 (§3, MM1, MM2).** Bound "wants in: membership" with V11 S04 P0091, where she offers to give up the slot itself. Add arbitration, or "cannot tell", between the A-membership wish (V11 S03 P0793) and seniority deference. Widen MM1's trigger to include competition slots. Cite her stated group-climate motive (V12 S04 P0369) in the MM1 appraisal. Replace "routed through the affected person" with "voiced to the affected person, to the group (V11 S04 P0087–0091) and to a friend (V12 S03 P0843; V12 S04 P0369)".
- **RX-04 (§3, §21, §4).** Re-file Kanade's 強欲 (V14 S10 P0068–0070) as a RIVAL_INTERPRETATION of the self-sacrifice framing (sincere, self-directed desire for everyone's happiness), not as a pressure-tactic reading. Reword the thesis sentence so that others' readings are "competing readings, some partly supported" rather than "misreadings". "Ambitionless" matches her self-report (V12 S04 P0367), and the pity effect is conceded in §11.
- **RX-05 (§21; MM1, MM7 transfer limits).** Add the source-attributed positional rivals:
  - Midori's transfer-student constraint (V12 S03 P0845);
  - Kumiko's self-protection hypothesis (V12 S04 P0354–0355), with Mayu's rebuttal (P0365–0369);
  - S09 P0097 (practised transfer-student conduct).

  Examine "role mistaken for personality" explicitly.
- **RX-06 (MM8, §15; ledger change set line 358).** Remove V14 S06 P0065 as a seeking-out instance: it was a chance encounter on a walk, and Kanade was not practising (P0057–0065). Requalify V11 S04 P0993 as approach on hearing the sound (P0995). State that "goes looking" rests on V12 S04 P0340, toward Kumiko, and that both Kanade encounters (V14 S06; V14 S10 P0020) were by chance.
- **RX-07 (§6.4, MM8 characteristic errors).** Remove "Kanade's inward recoil" as a Mayu error. It was concealed (V14 S06 P0060, P0063). Keep Kumiko's visible pull-back.
- **RX-08 (§6, §9.1).** "his chair" → "her chair" (Hazuki; V12 S03 P0848; V11 S03 P0777).
- **RX-09 (MM3, MM11).** Add S09 P0023 to the MM3 appraisal: first a self-fault search and waiting, then the no-fault conclusion at P0038. Repair MM3's disconfirmer escape clause and MM11's circular "distress wins". Either name an observable that separates the cases (for example request framing, RV-08, as HYPOTHESIS), or downgrade the arbitration claims to an OBSERVED pattern without predictive arbitration.
- **RX-10 (§23-A, §20).** Replace "abstain on whether she would still offer" with a bounded prediction: no further offers in the rest of that club season once the affected person has explicitly asked for full-strength competition (observed with opportunity; cause [G]). Confine the §20 Kanade abstention to her interior, and allow conduct predictions.
- **RX-11 (§23 calibration rule; §12 near-misses).** Narrow "competitive … is wrong" to competitive *rhetoric*: claiming the role, 闘志, trash talk. Statements of serious effort (V14 S10 P0046, P0048) are in character.
- **RX-12 (§2, §9.3, §11, §12, §21, §1).** Integrate the S09 evidence:
  - P0097: Seira is a girls' school; it suited her because there was no boy-related trouble; transfer-student conduct had become practised;
  - P0107: Kitauji days are enjoyable; she recalls past friends.

  Narrow "Kitauji interior: gap" to "no scene-level Kitauji interior; one summary statement (S09 P0107)". Narrow the §12 adaptiveness rejection to register only.
- **RX-13 (§17, §21; reconciliation R-63 / ledger C-33).** Record that Mayu is absent from the V12 S03 P0834–0850 factional discussion. Add Hazuki's 遠慮しすぎ (P0846) and Kumiko's 遠慮ぐせ report (P0849) as [C] perceptions.
- **RX-14 (locators and attribution).**
  - Honesty claim: cite V12 S04 P0138, with Kumiko's prompt at P0137.
  - Midori's "taste" judgment: cite V12 S03 P0834 (Kanade's at P0582; their equivalence noted at P0835).
  - P1215 hearsay: source unnamed; Ririka credited with the comment only (NR-05).
  - Asuka's theory: spoken on page on Kumiko's account (NR-06).
  - Thesis and §23-A: name Kumiko instead of "a valued insider", and mark transfer to other insiders as unsupported (NR-04).

**Optional improvements.**
- **OI-01.** Name the V12 S04 photo as Kaho's three-person photo and note that, once included, Mayu leans toward Kumiko (P0837).
- **OI-02.** In §3, replace "plays at a level that can take a national-contest soli" with "won the Kansai soli; lost the Kyoto and national auditions to Kumiko".
- **OI-03.** Verify Hazuki's direct address before listing her among the 真由ちゃん users.
- **OI-04.** Cite Kanade's perception of her genuine satisfaction (V14 S10 P0049, [C]) in MM10.
- **OI-05.** Note the unattributed drawings on the V12 S04 P1094 photo back as the only possible Mayu-made inscription, pending attribution.
- **OI-06.** In §10, cross-reference the honesty heuristic to the S10 evasion (P0022) and the S09 non-disclosure (P0039, P0106).
- **OI-07.** V14 S03 P0018 dates the boys' misreading to after the Sun Festival (a greeting with eye contact), which narrows the V14 S03 placement.

## 8. Verdict

**PASS_WITH_REQUIRED_REVISIONS.**

**Why it passes.** The draft is evidence-dense and state-aware. It is careful about focalization and keeps abstention boundaries. My counterexample searches confirmed several of its central claims:
- no further withdrawal offers after V12 S04 P0395;
- no norm-check after V12 S04 P0135;
- no Mayu–Taki dialogue;
- no anger or irony attributed to her;
- no Kanade 真由先輩 before the gold day;
- absence from V10, V12 S05 and V13.

**Why revisions are required.**
- **Contradicted by source:** the §17 "no norm" claim (V11 S04 P0105–0106; V12 S04 P0384–0386) and the MM8 seeking-out instance (V14 S06 P0057–0065). Both recur in the ledger change set.
- **Rivals misrepresented or omitted:** Kanade's 強欲 is misrepresented, and the positional (transfer-student) and compliance rivals are omitted.
- **Over-generalized thesis:** "wants in: membership", "routed through the affected person" and "a valued insider".
- **Non-diagnostic disconfirmers:** those of MM3 and MM11.
- **Attribution defects:** Hazuki's gender, and Kanade's concealed recoil booked as Mayu's error.

None of these requires rebuilding the portrait. RX-01 to RX-06 should be applied before any self-containment or sealed-probe test of MM1, MM2, MM3 or MM8.
