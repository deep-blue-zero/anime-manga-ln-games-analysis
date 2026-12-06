---
title: "REV-X-MIZORE — adversarial and name-and-reference review of the Yoroizuka Mizore monograph draft 0.1"
artifact_id: REV-X-MIZORE
artifact_type: macrp_adversarial_review
run_id: HIBIKE-MACRP-2026-12-A
participant_role: "Reviewer B — adversarial and name-and-reference (MACRP protocol §10.1; handoff contract §15.6)"
subjects: [Yoroizuka Mizore]
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
reviewed_artifact:
  path: drafts/MIZORE/HIBIKE_MIZORE_CHARACTER_MONOGRAPH.md
  sha256: 01b042527597a357ccbefc6c11ace3dfbc6f94f20585b077f63eaf1671d070a6
companions_read:
  - path: drafts/MIZORE/INT-MIZORE_RECONCILIATION.md
    sha256: f54aff2fa6890bd97f694ed4558a75adf1cb348b9f6348f2ef00a9f9e6068996
  - path: drafts/MIZORE/INT-MIZORE_LEDGER_CHANGES.md
    sha256: 19c532968ffc97d0a06c181c9453553be07dafef7d39c13f86bcadfee07430c5
---

# REV-X-MIZORE — adversarial and name-and-reference review

Locators use `HIBIKE-VXX / SNN / P####`, shortened in tables to `VXX/SNN/P####`. "OCC-NNN" means the draft's `OCC-MIZORE-NNN`. Cues are at most about 20 Japanese characters. Focalizer is named for each occurrence. Labels follow the draft's key: [A] direct, [B] Mizore's self-report, [C] another character's report or perception or a narratorial recap, [D]/[E] inference, [G] unresolved. "Recovery" means source evidence not retained anywhere in the draft set; "integration" means evidence inside a range the draft already cites but does not use.

## 1. Receipt

**Role.** REV-X-MIZORE, Reviewer B (adversarial and name-and-reference), stage 4. I did not write the draft or its companions.

**Context separation.** Independent subagent context. I received no principal diagnosis beyond the packet files and the brief. No compaction occurred.

**Packet verification.** SHA-256 verified before work, all matching the brief: `COMMON_PACKET_W2.md` (40eb9593…70c1), `COMMON_PACKET.md` (52dc497c…d31b), `AMENDMENT_A3.md` (f9b76c8a…f642), `AMENDMENT_A4.md` (f4c38a14…4fb8), `REV-X-MIZORE.md` (6be6ba70…49d1). Draft SHA-256 verified: 01b04252…70a6 (match).

**Other packet read.** `packets/REV-F-MIZORE.md` (SHA-256 a1f2144f…73f2), read in full only because my brief directs "front matter as for Reviewer A" and "paths as for Reviewer A". It contains no findings. A directory listing of `packets/` showed the names of other participants' briefs; I opened none of them.

**Inputs actually inspected.**
- The draft, read in full. Companions `INT-MIZORE_RECONCILIATION.md` (in full) and `INT-MIZORE_LEDGER_CHANGES.md` (first ~9 kB, its section index, and LC-23–LC-32).
- Governance (read-only): MACRP protocol §7–§10 (in full); generic character reconstruction method §14–§19 (in full); handoff contract §15.6 (in full).
- Baseline series artifacts under `series/sound-euphonium/`: **none opened.** I relied on the source text and the draft set only.
- Source text (verification windows, all under the A4 bound; every window is a located name hit or a cited locator with at most about five paragraphs of context; logged by my own helper):

| Volume | Ranges read (paragraphs printed) | ¶ | Share |
|---|---|---|---|
| V02 | S04 P0285-0291, P0293-0297, P0336-0340, P0354-0361 | 25 / 2645 | 0.9% |
| V03 | S02 P0342-0348; S03 P0755-0769 | 22 / 3073 | 0.7% |
| V04 | S10 P0004-0012, P0039-0045 | 16 / 2186 | 0.7% |
| V08 | S05 P0012-0024, P0038-0050 | 26 / 3308 | 0.8% |
| V09 | S02 P0088-0095, P0219-0229, P0351-0356, P0363-0370; S03 P0232-0241; S04 P0800-0808, P1257-1266, P1278-1282; S05 P0157-0166, P0170-0181 | 89 / 3213 | 2.8% |
| V10 | S01 P0064-0070, P0079-0090; S12 P0230-0236, P0242-0254, P0672-0680, P0717-0726, P0728-0740 | 71 / 2366 | 3.0% |
| V11 | S03 P0155-0157, P0983-0989; S04 P0123-0124 | 12 / 3495 | 0.3% |
| V12 | S02 P0703-0712, P0729-0735; S03 P0024-0033 | 27 / 3315 | 0.8% |
| V13 | S02 P0440-0449; S03 P0298-0303; S05 P0001-0012 | 28 / 2760 | 1.0% |

- Name-search hit lines (grep output only, truncated at 160–260 characters, no surrounding context): all Mizore hits in V11 (5 lines), V03/S03 (10), V09/S02 (14), V12/S04 (4), V13/S05 (4), V04/S12 (1), and the first 4 hits of V04/S11. Also per-volume and per-section hit counts (locators only), and a vocabulary grep (手加減/合わせて/抑え/本気) over V09/S04 P0700-0899 that printed 7 hit lines.
- One window exceeds ±5 of its name hit: V10/S12 P0242-0254, which is the draft's own cited locus for the abort (reconciliation OCC-061, "P0242-0254"). V10/S12 P0728-0740 runs two paragraphs past ±5 of P0735; both sit inside the cited OCC-063 range.
- Order: I read the draft first and the source second. No decisive passage was read before the draft's interpretation of it; this is a review, not a first reading.

**Findings and drafts seen.** No file in `findings/` was opened. One shell command listed `findings/` piped into a count for my own output name (result 0; no names displayed). No other draft was opened; a listing of `drafts/MIZORE/` showed only the three files under review.

**Probe material seen.** None. `coordinator/` and `probes_custody/` were never listed or opened. No web access, no git command.

**Scratch disclosure (A3).** (a) I never listed the runtime's shared session scratchpad directory or any subfolder of it. (b) I never opened, read or ran any file there; in particular no `draw.py` and nothing in a folder named `pd3`. My only helper (`win.py`, a bounded window printer that refuses windows wider than 15 paragraphs) and its log (`readlog.txt`) live in `_scratch/REV-X-MIZORE/`. I opened no other participant's scratch folder.

**Auto-loaded instructions observed (not evidence).** The workspace `AGENTS.md` (placement and git boundaries); a user auto-memory index; a git-status snapshot of an unrelated branch; a commit-attribution reminder (no commit made); a runtime note offering a session scratchpad (not used, per A3).

**Latent-knowledge statement.** I recognise the work as *Sound! Euphonium* and know that adaptations exist, including a film centred on Mizore and Nozomi. A general recollection that Mizore's playing had been read as restrained for Nozomi's sake prompted my vocabulary grep in V09/S04; the resulting finding (§3, R-06) rests only on the located text (P0804-0806). No other recalled detail was used, and none is cited as evidence.

**Observed model and effort settings.** Runtime model identifier [model identifier withheld: operator rule, no model identifiers in repository artifacts; as recorded by the participant; matches the owner-specified model: yes]; effort UNKNOWN. Recorded only because W2 §5 requires it.

## 2. Sampled scope

**What I checked.**
- Rival readings for MECH-01–MECH-14 and for the thesis, the music-college motive, the 幼馴染み rule, the V03 recap caution and Yuuko's V13 claim (§3).
- A counterexample search outside the draft's citations: every Mizore hit in sections the draft never cites (V03/S03, V09/S02, V11/S03–S04, V12/S04, V13/S05, V04/S12) and the first hits after the draft's own V09/S05 grep boundary (P0161-0179). Plus targeted re-reads of cited ranges whose unused paragraphs bear on a rule (V04/S10, V08/S05, V09/S03–S04, V10/S01, V10/S12, V12/S02–S03).
- Failure modes listed in the brief (§5).
- The §15.6 name-and-reference check on the opening (§1–§3), a middle section (§7.2 MECH-01–MECH-04, MECH-07, MECH-08), every major relationship section (§9, §13, §19), §17, the exit states (§18.2 @GRADUATION, @UNI1_V12, @UNI1_V14) and the conclusion (§20–§21) (§6).

**What I did not check.** I did not audit every locator or every voice-table cue (that is Reviewer A's property). I did not open the baseline series artifacts, so I make no claim about baseline wording. I did not read V01, V05–V07 or V14 windows; V01, V05 and V06 have no Mizore name hit. I did not count her utterances, so my sentence-final findings are counterexamples, not frequencies. Nothing here implies exhaustive verification. Under A4 I could not check whole scenes; where a reading needs a longer window, I say so.

## 3. Rival readings

Treatment codes: **KEPT** (draft states and holds the rival), **REJECTED_WITH_EVIDENCE**, **PARTLY_KEPT**, **SILENTLY_OMITTED**.

| R | Draft claim | Strongest rival the source supports (locator, focalizer, label) | Draft treatment |
|---|---|---|---|
| R-01 | MECH-01: withholding toward Nozomi is driven by fear that asking would confirm loss or unimportance | (a) Choice-belongs-to-chooser appraisal as a cause of not asking: in Y1 focal thought she frames Nozomi's not telling her as natural for Nozomi, 「嫌がらせでもなんでもない」 (V04/S10/P0043, Miz, [A]); she later says she cannot be angry because it is 「希美の選択」 (V09/S04/P1285, Kum). (b) Generalised wariness, not Nozomi-specific: see R-02 | PARTLY_KEPT: the principle sits in §10 but is not offered inside MECH-01 as a competing appraisal for non-asking |
| R-02 | MECH-01 transfer limit: "not general social anxiety. She questions a senior politely (021)" | In the same occurrence she trembles when the senior narrows her eyes, 「みぞれは震え上がった」 (V04/S10/P0004, Miz, [A]); A-team practice is 苦痛 because 「周りに親しい人間もおらず」 (P0005, [A]); her self-report of disliking talk and having no friends in middle school (V02/S04/P0285, Kum, [B]) | SILENTLY_OMITTED. P0004-0005 lie inside the cited OCC-021 range (integration) |
| R-03 | MECH-02: aborts and withheld answers after V09 (061, 059) are protective withholding of need or suspicion | (a) Processing abort: the V10 abort concerns opening a window; Kumiko waits for 「思考がまとまる」 and gets 「やっぱり、いい」 (V10/S12/P0242-0254, Kum). Nothing in the window touches need or suspicion. (b) 「大事な話」 is a literal categorising answer; she then goes on to tell the thanks contest (V10/S01/P0068-0073, Noz). "Dodging" is Nozomi's perception, 「はぐらかされるとは思っていなかった」 (P0070, [C]) | SILENTLY_OMITTED. Both loci are inside cited ranges (integration). D-6's resolution and LC-24 ("not a lost thought") rest on these two occurrences |
| R-04 | MECH-03: retraction keeps grievance as self-blame; gratitude wins only "in speech" | The retraction is stated as her actual purpose: she meant only to say thanks (V09/S04/P1279, Kum, [A]); grievance-as-residue is inference | PARTLY_KEPT (labelled as appraisal; status [D] should be explicit) |
| R-05 | MECH-04: the V10 refusal shows decoupling from Nozomi | Confounds, not an opposite reading: Kumiko's offer pre-supplies an exit, 「断ってくれてもいい」 (V10/S12/P0721, Kum); Nozomi had already licensed refusal, 「ちゃんと自分で断るでしょ」 (P0676), and Kumiko concludes Nozomi 「とうに知っていた」 (P0739, [C]). The refusal is consistent with decoupling and also with a refusal Nozomi expected and licensed | PARTLY_KEPT (§21 #8 notes exam framing; MECH-04 cites 063 without the confounds) |
| R-06 | MECH-05: practice is relational insurance; "Adverse: none located" | (a) Intrinsic attachment to the instrument and practice as habit: Kumiko sees 「深い愛情を注いでいる」 toward her instrument (V03/S03/P0765, Kum, [C]); Nozomi: 「息するみたいに練習する」 since middle school (V09/S04/P0808, Kum, [C]); narratorial recap 「とにかく基礎練習ばかりをこなす人」 (V11/S03/P0155, Kum, [C]). (b) The insurance motive itself rests on two self-reports (V02/S04/P0297; V09/S04/P1266) | SILENTLY_OMITTED. Self-description is taken as the full motive (failure mode, §5) |
| R-07 | MECH-06: containment lifts when she has an inhabitable role or addressee (Niiyama's reframe) | Relational restraint: Nozomi tells Kumiko that Mizore had been holding back, 「うちのレベルに合わせてたから」 (V09/S04/P0804-0806, Kum, [C Nozomi]); Kumiko demurs 「そういうわけじゃないと思いますけど」 (P0805). Rival held by one character, contested by another: [G] | SILENTLY_OMITTED. Inside the cited OCC-052 range (marked †), so integration |
| R-08 | MECH-07: check-ins appraise "did I cause this / is the tie threatened" | Generic repair under literal processing (MECH-10): she asks Nozomi to finish an unfinished sentence, 「さっき、言いかけてた」 (V10/S01/P0082, Noz), a check that implies no threat | SILENTLY_OMITTED (and P0082 is unused support for MECH-07 itself) |
| R-09 | MECH-09: initiative is released by *bounded* frames | Initiative tracks addressee familiarity/safety: every bounded example is with Kumiko, Nozomi, Taki, Niiyama or the four friends. The source does not separate boundedness from familiarity | SILENTLY_OMITTED (no discriminating occurrence cited) |
| R-10 | MECH-13: hug refusal = onlooker history (preferred) vs coercion | — | KEPT (both readings held). Its disconfirmer does not discriminate them (§5) |
| R-11 | §16, §18.1, LC-05: "The seed [of music college] was Yuuko's in Y1" | Narratorial statement in a Mizore-focal section that her only reason for the music path was Nozomi, 「本当にただそれだけだった」 (V08/S05/P0050, [C/free indirect]); focal thought 「自分には才能なんてない」 and she only wants to be allowed to be with Nozomi (P0021, Miz, [A]). The Y1 suggestion is an earlier *mention* that got 「……そうかな」, not shown to take root | SILENTLY_OMITTED (P0050 appears only in the reconciliation register; P0021 nowhere) |
| R-12 | §20 #2, D-3: in speech she rejects 幼馴染み as a valuation (V13/S02/P0447) | Literal-factual correction: by her own account the two met through Nozomi's invitation in middle school (V02/S04/P0285, [B]), so 「違う」 may correct a fact (MECH-10), not a valuation. Weakened but not removed by her Y1-summer thought use (V04/S10/P0043) | SILENTLY_OMITTED |
| R-13 | §18.2, §21 #4: the V03 recap (019) is "falsified for modeling" by 「ずっといま」 | Scope reading: the Kumiko-focal recap says she overcame the trauma *at Kansai* with Yuuko's support (V03/S02/P0345, [C]), i.e. performance functioning; V09/S04/P1261-1263 shows the grievance about being left without a word persisted. Both can hold | REJECTED, but without considering scope; "falsified" overclaims |
| R-14 | §19, §21 #6, R-47: Yuuko's V13 claim that Mizore never said to Nozomi she wanted to be together is a knowledge-boundary error | (a) Literal truth: 「希美と一緒にいたかったから！」 (V09/S04/P1266) is a past-tense explanation; Yuuko's 「一緒にいたいなんて言ってへん」 (V13/S03/P0303, Nat) can be accurate for a present request. (b) Whether Yuuko heard is not stated: she stands inside the glass hall 「様子をうかがうように」 (V09/S04/P1280) | SILENTLY_OMITTED (draft asserts "Yuuko did not hear" as fact) |
| R-15 | Thesis: central fear is being "one of many" to Nozomi | Separation / loss of co-presence: focal wish 「その隣を歩きたい。一緒にいたい」 (V08/S05/P0045, Miz, [A]); institutional-end dread (033, 081). "One of many" is directly supported (V02/S04/P0289, [B]) | KEPT (§5 lists both fears) |
| R-16 | Omission cause (Nozomi did not invite her to quit) | — | KEPT as [G] with all accounts; good practice |

## 4. Counterexamples

All occurrences below are absent from the draft's occurrence register unless marked "integration". State labels use the draft's state names.

| C | Locator (focalizer) | State | Occurrence (paraphrase; cue) | What it contradicts or bounds | Rec/Int |
|---|---|---|---|---|---|
| C-01 | V04/S10/P0041-0042 (Miz) | Y1_QUIT_DAY | Spoken 相槌 to Yuuko: 「香織先輩は、いい人だね」 | Contradicts §12 "ね found only toward Nozomi" and §13 "ね only here"; contradicts the draft's "in Y1 thought" attribution (§7 MECH-08, §13, §19) | Integration (inside 022) |
| C-02 | V10/S12/P0242 (Kum) | Y3_RETIRED_EXAM | 「窓、開けるの上手いね」 to Kumiko | Second ね to a non-Nozomi addressee, Y3 winter | Integration (inside 061) |
| C-03 | V10/S12/P0735 (Kum) | Y3_RETIRED_EXAM | 「自分でも言うよ？」 | Contradicts §12 "No よ found"; the draft itself quotes this line in §7.1 and MECH-14 | Integration (inside 063) |
| C-04 | V04/S10/P0004-0005 (Miz) | Y1_QUIT_DAY | Trembles when the senior narrows her eyes; A-team practice painful without close people | Bounds MECH-01 transfer limit "not general social anxiety" (R-02) | Integration (inside 021) |
| C-05 | V04/S10/P0040 (Miz) | Y1_QUIT_DAY | Has still not learned all seniors' faces; wishes she had been born kind and pretty like Kaori; P0042: envies Yuuko's ease in voicing love | Bounds §6 (attention is narrow, not only Nozomi-acute) and §5 identity/shame (self-image envy absent) | Recovery (P0040); integration (P0042) |
| C-06 | V08/S05/P0013-0021 (Miz) | Y3_SPRING | Plain 「……なぜ？」 to Niiyama, then 「…してない……です」; echo 「……可能性」; focal thought 「自分には才能なんてない」; reasons that the teacher has no merit in helping her | Meets MECH-11's disconfirmer ("neutral plain speech to a teacher") earlier than the one leak the draft allows; adds focal self-assessment of no talent, missing from §5/§16 (R-11) | Integration (inside 036 †) |
| C-07 | V10/S12/P0234 (Kum) | Y3_RETIRED_EXAM | Kumiko endorses Reina's 「意外に自信家」 after Mizore implies the ensemble would run to March | Contrasts with C-06 (Y3 spring "no talent"): a perception split or state change on musical self-assessment, absent from the monograph | Integration (inside 061) |
| C-08 | V08/S05/P0045 (Miz) | Y3_SPRING | At Nozomi's mention of a music college she is excited and wants to walk beside her | 037 is approach, not freeze or withholding; it does not support MECH-01, where the draft lists it | Integration (inside 037) |
| C-09 | V03/S03/P0755-0769 (Kum) | Y2_AUTUMN | Habitually the last two in the music room with Kumiko; bare 「ねえ、」 to Kumiko; asks whether Kumiko will visit Asuka and relays 「待ってますって、伝えてほしい」; Kumiko perceives deep love for her instrument | Earlier 「ねえ、」 than §12's only cite (048, Y3); care for a senior (Asuka) absent from §9/§19 (Asuka has no occurrence in the Seniors row); a relayed message with no shown personal follow-up bounds MECH-14's disconfirmer; Kumiko as relay channel already in Y2; R-06 rival | Recovery |
| C-10 | V03/S02/P0347-0348 (Kum) | Y2_AUTUMN | 「学校休みだったの、うれしい」, volunteered to Kumiko about a typhoon day off | Bounds §4 "bare desire statements: present in V07": bare feeling statements in ordinary talk exist in Y2 autumn | Recovery |
| C-11 | V09/S02/P0221-0226 (Kum) | Y3_SUMMER_PRE | Surrounded by double-reed juniors; nods to Ririka's stream of instructions, 「梨々花に言われるがままに」; Kumiko: 「あれではどちらが先輩かわからない」 | Bounds MECH-04 recipient conditioning and §13: small-matter accommodation is not Yuuko-specific (cf. 071) | Recovery |
| C-12 | V09/S05/P0173-0179 (Kum) | Y3_POST_KANSAI | After the Kansai result: individual session with Niiyama; 「無表情のまま会釈した」; Niiyama 「鎧塚さんから話は聞いたわ」 about Kumiko and Reina's interest; a pamphlet of 「みぞれの志望校」 | Y3_POST_KANSAI is not "057 only": a target school exists before 057, and she relays juniors' interests to a teacher. Bounds the "reaction to the result undepicted" gap (post-result conduct is depicted; reaction is not). The draft's grep stopped at P0160; hits begin at P0161 | Recovery |
| C-13 | V09/S04/P0804-0808 (Kum) | Y3_BREAKTHROUGH | Nozomi: Mizore was holding back to match her level; Mizore practises 「息するみたいに」 | R-07 and R-06 rivals | Integration (inside 052 †) |
| C-14 | V09/S04/P1258 (Kum) | Y3_BREAKTHROUGH | Nozomi grips her own wrist; 「その仕草が見えていない」 to Mizore, facing her | Bounds MECH-07: a distress cue with no opportunity to register; record as opportunity-limited, not a miss | Integration (inside 054) |
| C-15 | V10/S12/P0236 (Kum) | Y3_RETIRED_EXAM | Told that Ririka has done well as part leader: 「……ならよかった」 | Successor care; absent from §19 Juniors row | Integration (inside 061) |
| C-16 | V11/S03/P0155 (Kum, recap) | Y2–Y3 (retro) | Opening the music room on weekday mornings was her 役目; she 「学校の近所に住んでいた」 | Adds residence to §14 ordinary circumstances; upgrades "keyholder by tacit rule" (033) | Recovery |
| C-17 | V11/S03/P0987 (Kum) | succession (retro) | Ririka: 「みぞれ先輩に託されましたからねー」 about leading the part | A handover act, reported [C]; bounds "not observed giving orders" and the "no teaching method" gap only slightly, but the Juniors row and §17 omit succession | Recovery |
| C-18 | V11/S04/P0123 (Kum) | post-graduation | She entered the music college that is Taki's alma mater | Identity and circumstances (§2, §16) | Recovery |
| C-19 | V12/S02/P0733 (Kum) | UNI1_V12 | Her flushed cheeks hidden by 「短い黒髪」 (cf. long hair swaying at graduation, V10/S01/P0066, Noz) | An appearance change; the monograph records no appearance at all (coverage #1) | Integration (inside 066) |
| C-20 | V13/S05/P0004-0012 (Nat) | Y3_POST_ACCEPTANCE | Silently picks the crab sticks out of a potato salad (「カニカマを箸で取り除いている」); thanks Natsuki for eating them; echoes Natsuki's 「なー」 expressionlessly, and Yuuko says 「伝わってへんやん」 | One aversion-type SITUATIONAL_CHOICE missing from §14's food row (claim stays a single occurrence, not a stated dislike); the echo bounds §20 #1 "No Kansai forms": she can echo an interlocutor's form literally (MECH-10), which others read as non-uptake | Recovery |
| C-21 | V12/S03/P0028-0030 (Kum) | UNI1_V12 | Taki: 「それはわかりませんが」 she will be a good player; Niiyama expects a lot; his own priority is graduates' happiness | Contradicts §18.2 "Taki and Niiyama hold high expectations of her" | Integration (inside 067) |

No counterexample was found to: the omission cause staying [G]; the re-presentation links; the V10 refusal being given without a reason at P0724; the Kumiko focalizer error at 005; the hug rival readings; the written-channel separation in V14.

## 5. Failure-mode findings

**State collapse.**
- §4 "Touch: receiving → initiating … Receives in Y2 (015, 016); initiates from Y3" and LC-31 contradict MECH-12 and LC-29. In Y2 she initiates grips on Yuuko's hem and arm (V02/S04/P0338, P0356, P0360, Kum) and tugs Nozomi's sleeve (024 †). The trajectory holds only if "affiliative touch" is separated from "anchoring grip"; the draft never draws the line.
- §12/§13 apply a single sentence-final profile (no よ; ね only to Nozomi) across JHS3→UNI. C-01–C-03 break it in Y1 and Y3 winter.
- MECH-02 is extended to GRADUATION on two occurrences that do not carry the mechanism's appraisal (R-03).

**Caricature.** The draft guards well against dialect, ellipsis, one-word and "kuudere" caricature (§13 guidance 1–6). The new risk is caricature by negative rule: forbidding よ and non-Nozomi ね would flatten her voice into a register the source does not show. The "Nozomi-only anxiety" framing of MECH-01 is the inverse error: it removes the Y1 general wariness the focal text records (C-04, C-05).

**Over-hedging / over-abstention.** None material in the sample. The abstentions in §20 are mostly justified gaps. One under-use: "reaction to the Kansai result: undepicted" can be kept while adding the depicted post-result conduct (C-12).

**Self-description taken as a full account of motive.** MECH-05 (insurance) rests on two self-reports and lists no adverse evidence, despite three other-perceived accounts of intrinsic attachment and habit (R-06). The draft handles the other self-descriptions well (§11 "hates talking to people" against her long dyadic talks).

**Other characters' perception taken as fact.**
- MECH-04 response range: "following Nozomi's stated norm even against Nozomi's actual wish (042)". Nozomi's wish is inferred from Kumiko's view of her cheek and the crumpled rag (V09/S03/P0241); Nozomi says aloud that she does like a crowd (P0235). Needs [C]/[D].
- MECH-02 / §18.2 "withholds the content of that talk from Nozomi": the dodge is Nozomi's perception (V10/S01/P0070).
- §19 "Yuuko did not hear …" (R-14).
- §18.2 Taki's expectations (C-21).

**Omitted ordinary life.** Residence near the school (C-16), late-night practice routine with Kumiko (C-09), the typhoon-day remark (C-10), the window episode (V10/S12/P0242-0248), food-picking at the party (C-20), juniors' fussing before a contest (C-11), the haircut (C-19).

**Mechanisms lacking arbitration.** MECH-11, MECH-12 and MECH-13 have no competing-motive entry at all. Where the evidence cannot tell, the entry should say so (protocol §7.3).

**Disconfirming observations that are not real tests.**
- MECH-04 (post-V10) and §20 #6: "reverses a self-authored decision because Nozomi asks — not found". No occurrence after V10 gives Nozomi that opportunity; the V10 invitation was relayed through Kumiko and not pressed. This is NO_DIAGNOSTIC_OPPORTUNITY, so §20 #6 is an evidence gap, not an evidence-backed limitation.
- MECH-13: "refusal of a ritual she chose herself" is close to tautological, and it does not discriminate the two rival readings the draft keeps.
- MECH-05: "practised mainly for pleasure before the Y2 repair" cannot be observed. The source has no pre-repair Mizore-focal practice scene beyond V04/S10, where the only stated reason is Nozomi (P0005).
- MECH-06: "full expressive output with no frame" depends on an unobservable frame.
- MECH-14: met in part by the relayed message to Asuka (C-09), which is not thanks but has the same relay shape.

**Labeling.** The §1 key defines [B] as Mizore's self-report, yet the draft uses "[B Nozomi]" (008), "[B Noz]" (052) and "[B, Taki]"/"[B Taki]" (067, §16, §19). These are other characters' reports, [C] by the draft's own key.

## 6. Name-and-reference check (§15.6)

**Sampled scope.** Opening: §1, §2 state table, §3 portrait. Middle: §7.2 MECH-01–MECH-04, MECH-07, MECH-08. Every major relationship section: §9.1–§9.3, §13 voice table, §19 matrix. Also §17 (factions). Exit states: §18.2 @GRADUATION, @UNI1_V12, @UNI1_V14. Conclusion: §20–§21. Questions asked: are people identifiable; are role labels purposeful; are speaker, thinker and recipient right; are knowledge boundaries respected.

| NR | Location in draft | Finding | Classification |
|---|---|---|---|
| NR-01 | MECH-01 appraisal ("only that' in others' eyes (022)"); §20 #2 ("the category she believes others assign (022, 023)"); LC-27 | The source names the evaluator: Mizore's belief about her worth to Nozomi, 「希美にとってみぞれは」… (V04/S10/P0043). P0062 is a different referent (imagined Yuuko view). "Others" merges two named people into a generic label | UNNECESSARY_GENERICIZATION |
| NR-02 | §7 MECH-08 ("in Y1 thought, Kaori is a good person"); §13 Seniors row ("香織先輩 in Y1 thought"); §19 Seniors row | 「香織先輩は、いい人だね」 is spoken to Yuuko as a 相槌 (V04/S10/P0041-0042). Only "blames no one" is thought (P0043). Thinker vs speaker and the recipient are wrong | INCORRECT_IDENTITY_OR_ATTRIBUTION |
| NR-03 | §18.2 @UNI1_V12 ("Taki and Niiyama hold high expectations of her") | Taki attributes high expectation to Niiyama and declines to predict himself (V12/S03/P0028-0030) | INCORRECT_IDENTITY_OR_ATTRIBUTION (minor) |
| NR-04 | §19 Yuuko row; §21 #6 | "Yuuko did not hear" is asserted; the source places her inside the glass hall watching (V09/S04/P1280) and does not say whether she heard | KNOWLEDGE_BOUNDARY_REQUIRED (state as [D] with the R-14 rival) |
| NR-05 | §11 ("Natsuki's perception [C] (S-REL A)"); §12 (S-VOX F-01, F-06, F-14; R-33); §13 (S-VOX F-04; S-REL BC-08); §14 (R-53); §20 #1 (R-33) | Working IDs of frozen specialist records or of the reconciliation stand in for a locator. A monograph-only reader cannot identify the Natsuki passage behind "S-REL A" or the evidence behind "F-06" | AMBIGUOUS_REFERENT (self-containment) |
| NR-06 | §17 ("'Natsuki should be on Nozomi's side' (075)") | Natsuki's own resolution in focal thought, conditional on Yuuko taking Mizore's side (V13/S03/P0300). Unattributed in §17 and placed in a sentence about Mizore's faction | AMBIGUOUS_REFERENT (minor) |
| NR-07 | §3 portrait, §8, §2 ("a senior") | The quit-day senior is unnamed in the source (V04/S10/P0004-0012) | JUSTIFIED_ROLE_REFERENCE |
| NR-08 | §13 Juniors row (「剣崎さん」) | A reference form in speech to Nozomi, not a vocative to Ririka; the column is "Address / reference", so acceptable | JUSTIFIED_ROLE_REFERENCE |
| NR-09 | §1 focalization list | Omits Kumiko's V04/S11 (OCC-024) and the V11 Kumiko recaps; the scope line counts V11 as an appearance volume but the draft has no V11 occurrence | AMBIGUOUS_REFERENT (minor; scope) |

Named participants are otherwise consistently identifiable in the sample; no pronoun ambiguity of consequence was found; §23 scenarios use named characters and states.

## 7. Required revisions and optional improvements

**Required.**

- **RX-01 (voice; sentence-finals).** Delete "No よ found" and "ね found only toward Nozomi" (§12) and "ね only here" (§13 Nozomi row). Record よ at V10/S12/P0735 and ね toward Yuuko (V04/S10/P0041) and Kumiko (V10/S12/P0242). If no count exists, state the finals as "attested; frequency unmeasured". Carry the change into any ledger entry that carries the rule.
- **RX-02 (attribution).** Re-attribute 「香織先輩は、いい人だね」 as speech to Yuuko (V04/S10/P0041-0042) in §7 MECH-08, §13 and §19. Keep "blames no one" as P0043 thought.
- **RX-03 (referent; 幼馴染み rule).** In §3, MECH-01, §20 #2 and LC-27, name the evaluator: P0043 is her belief about her worth to Nozomi; P0062 is an imagined Yuuko view. Add the R-12 rival (literal-factual 「違う」, V02/S04/P0285).
- **RX-04 (MECH-02 scope).** Remove 061 (V10/S12/P0242-0254) from protective-withholding support. Hold 059 as [G] between withholding and literal categorisation followed by partial telling (V10/S01/P0068-0073; the dodge is Nozomi's [C] at P0070). Then either cut MECH-02's post-V09 validity back to UNRESOLVED or CANDIDATE_POLICY, or support it with other occurrences. Split processing aborts from protective aborts. Revise D-6 and LC-24's "not a lost thought".
- **RX-05 (MECH-01 transfer and support).** Replace "not general social anxiety" with a bounded statement: Y1 general wariness toward seniors and the A team (V04/S10/P0004-0005; V02/S04/P0285 [B]), plus Nozomi-specific somatic flight in Y2. Move 037 out of MECH-01 support (V08/S05/P0045 shows approach), and add the choice-belongs-to-chooser appraisal as a competing cause of non-asking (R-01).
- **RX-06 (omitted rivals).** Add, with labels: R-06 for MECH-05 (V03/S03/P0765; V09/S04/P0808; V11/S03/P0155, all [C]) and change "Adverse: none located"; R-07 for MECH-06 (V09/S04/P0804-0806 [C Nozomi], contested at P0805 → [G]); R-11 for the music-college path (V08/S05/P0050, P0021). Rewrite "the seed was Yuuko's" in §16 and §18.1 and in LC-05 as an earlier suggestion not shown to take root.
- **RX-07 (self-assessment).** Add to §5 and §16 the Y3-spring focal 「自分には才能なんてない」 and the wish to be allowed to be with Nozomi (V08/S05/P0021, [A]). Add the Y3-winter contrasting perception 「意外に自信家」 (V10/S12/P0234, [C]) as a state change or perception split [G].
- **RX-08 (touch trajectory).** Reconcile §4 and LC-31 with the Y2 initiated grips (V02/S04/P0338, P0356, P0360; 024 †). Define anchoring grip vs affiliative touch, or drop "receives in Y2".
- **RX-09 (non-tests).** Reclassify MECH-04's post-V10 disconfirmer and §20 #6 as an evidence gap (no opportunity). Name the confounds on the decoupling reading (V10/S12/P0676, P0721, P0739). Replace MECH-13's disconfirmer with an observation that separates onlooker history from coercion. Mark MECH-05's and MECH-06's disconfirmers as unobservable within the corpus.
- **RX-10 (uncited occurrences).** Integrate C-09, C-11, C-12, C-15, C-16, C-17, C-18, C-19 and C-20 into the occurrence register and the relevant sections (§2 Y3_POST_KANSAI, §9/§19 Seniors and Juniors, §13, §14, §16–§17, MECH-04, MECH-14, §20 #1 as "literal echo excepted"). Correct the V09/S05 grep statement: hits begin at P0161.
- **RX-11 (labels and perception-as-fact).** Relabel [B Nozomi], [B Noz] and [B Taki] as [C], or extend the §1 key. Label "against Nozomi's actual wish" (042) as Kumiko-perceived [C]/[D].
- **RX-12 (exit-state attribution and knowledge boundary).** Fix §18.2 @UNI1_V12 per V12/S03/P0028-0030. Restate §19/§21 #6 as [D] with the R-14 rival.
- **RX-13 (V03 recap).** Replace "falsified for modeling" with a scope note (R-13). Keep the caution against using the recap as interior evidence.
- **RX-14 (self-containment).** Replace working IDs (S-VOX F-01/F-04/F-06/F-14, S-REL A, S-REL BC-08, R-33, R-53, R-55) in the monograph body with OCC locators or explicit statements.
- **RX-15 (MECH-11).** Record the Y3-spring plain puzzlement questions to Niiyama (V08/S05/P0013, P0015, P0019) and restate the leak condition as puzzlement or curiosity questions. The disconfirmer as written is partly met.

**Optional.**
- Add V10/S01/P0082 「さっき、言いかけてた」 as MECH-07 support and C-14 as an opportunity-limited case.
- State R-08 (generic repair) and R-09 (familiarity vs boundedness) as rivals; name an observation that would separate them.
- Add competing-motive entries ("evidence cannot tell") to MECH-11, MECH-12 and MECH-13.
- Add C-10 to §4's bare-statement row.
- Add §6 notes on narrow attention in Y1 (C-05) and the cost-benefit reasoning about Niiyama's offer (V08/S05/P0016).
- §1 focalizer list: add V04/S11 (Kumiko) and the V11 recaps.

## 8. Verdict

**PASS_WITH_REQUIRED_REVISIONS** (adversarial and name-and-reference properties only).

**Reasons.** The architecture resists most failure modes. It holds the omission cause as [G], links re-presentations, keeps the hug rivals, flags Kumiko's focalizer error, separates the V14 written channel, and gives careful anti-caricature voice guidance. But four groups of defects must be fixed before acceptance:
1. Two negative voice rules contradicted by occurrences inside the draft's own cited ranges (RX-01).
2. Speech/thought and referent misattributions in relationship sections (RX-02, RX-03, RX-12).
3. A post-V09 extension of MECH-02 resting on occurrences that do not carry its appraisal (RX-04).
4. Several silently omitted rivals and uncited occurrences that bound the insurance, expression, music-path and social-anxiety claims (RX-05–RX-07, RX-10).

None requires restructuring the model. All can be repaired locally from the locators given here.
