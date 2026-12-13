---
title: 'Kamiizumi Mai (上泉マイ) — character reconstruction model'
series: MAEBASHI
artifact_type: character_reconstruction_model
generation: V2
status: canonical
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
mutable_in_place: true
run_id: MAEBASHI-MACRP-R-2026-12-A
---

# Kamiizumi Mai — reconstruction model

[Character monograph](../04%20Character%20and%20Specialist%20Analysis/MAEBASHI_MAI_TV_E01-E12_CHARACTER_MONOGRAPH.md) · Japanese television continuity, E01–E12. Read a rule together with its exceptions and the period it covers. Predictions beyond those scenes are conditional.

## §9 Header

```yaml
subject: Kamiizumi Mai (上泉マイ); discovery ID maebashi-witches:mai@anime; project SUBJ-0005
state: Mai@MAEBASHI-TV-E01–E12 (development tracked by valid_from/valid_until; default prediction state is the late waking state, E10 20:20 onward, unless a rule says otherwise)
continuity: Japanese TV broadcast continuity
source_boundary: Japanese TV WebRip E01–E12 (1080p HEVC, Japanese AAC, JP-only ASS derivative); AT-X-labelled SRT as caption witness; owner's attributed playback observations as recorded in the Phase 2 correction record
temporal_boundary: E01–E12
basis_commit: b1eddff51081e3e24fd0ad840a9f17511b177050 (baseline) plus PR #854 delta e3c00bec6d33552ce006a4051eccdb23839d1054
model_version: '0.2'
inspection_lanes: [TEXT, STILL_IMAGE]
excluded_evidence:
  - next-episode previews E01–E11 (quarantined)
  - audio-content claims (timbre, pitch, loudness, who is audibly speaking) except as attributed in the correction record
  - Yuina's E12 dream (11:05–16:58) and all song-stage imagery as waking evidence; they enter only as labelled conditional characterization
```

Evidence routes: Mai's direct speech (captions; AT-X labels where present), shown behaviour (frames), others' reports (Yuina, Kyoka, Azu, Keroppe, her mother), and recollections Mai narrates. The source gives no narrated interiority; all inner states below are labelled inference. Row IDs `S5-MAI-###` are from the frozen S5 finding record; `R##` are principal rulings; `D5-N#` are new inspections made for this draft (see the change record).

## §10 Layers

### Stable disposition (with recurrence)

| ID | Disposition | Recurrence evidence | Valid |
|---|---|---|---|
| SD1 | Effort-economy in social friction: prefers de-escalation and sufficiency to contest when she has no personal stake | E01 c330, c396–398; E02 c107, c384–387; E04 c82–84; E07 c96–99 (S5-MAI-002, -004, -005, -007, -017, -046) | E01–E12, weaker after E07 |
| SD2 | Rule-bound systems invite mastery and exploitation | childhood notebook (E04 c291–294, REVEALED_NOT_NEW); E04 05:42–06:10 controller, requested combination and result; E03 coda チートすぎ; streaming (E06, E09) (S5-MAI-015, -018, -022, -031) | childhood–E12 |
| SD3 | Plain, -すぎ-marked verdicts on others' conduct; candour on a peer's behalf | E03 c185–204; E08 c334; E09 c362–365; E10 c16; E12 c122 (S5-MAI-014, -049, -051, -052) | E03–E12 |
| SD4 | Differentiated register: polite ます with customers and outsiders, plain with peers, soft/yielding with Yua | E02 c473–475; E06 c295; E04 c246; E05 c410 (S5 §2.2) | E01–E12 |
| SD5 | Pragmatic, cost-focused reasoning about goals | E01 c346–356; E02 c485 (５人じゃなきゃ やっぱり無理？); E05 c322 (one vote per day → more votes) | E01–E12 |

### Developmental states

| State | valid_from | valid_until | Content | Change cause |
|---|---|---|---|---|
| DS0 Hidden Kumai, wish undisclosed | before E01 | E04 20:49 | Runs Kumai under a pseudonym, her identity initially hidden from the group; trains as a witch because Keroppe said she could become Yua's best friend (reported E05 c356–359) | REVEALED_NOT_NEW (account, skills, motive) |
| DS1 Yua-focused | E04 10:40 | E05 19:28 | Open spending request, resource transfer and apologies to Yua. The covert votes predate this reunion. | RELATIONSHIP (Yua's return intensifies an existing pursuit; theft already reported at E04 c191–194) |
| DS1a Exposed thief | E04 07:28 | E05 12:05 | Peers know of the thefts. Mai confirms the motive to Kyoka and Yuina at c321–322. | KNOWLEDGE |
| DS1b Exposed Kumai | E04 20:49 | — | Peers and Yua learn she is Kumai. Yua’s later memory is uncertain (E10 c319–321). | KNOWLEDGE |
| DS2 Refused, pending | E05 19:28 | E10 13:55 | Wish 保留 (E05 c629) → 検討中 (E06 c497, reported by Yuina); stays for the shop's calm (c643); account hers again (E06 c600–601; restoration not shown) | RELATIONSHIP; RESOURCE |
| DS3 Decentered, raised standard | E10 13:55 | E12 end | Yua's DM met with ふ～ん; peers fill the space (c323–333); vow to aim near 100 and find things beyond Yua (c475–477) | DISPOSITION |
| DS3x Erased then restored | end of E10 | E11 reunion | Memory of the shop erased; finds herself heading to Tokyo (c222); restored at reunion | KNOWLEDGE |

### Situational deltas

- **Self-exposure** (theft named, Kumai revealed, notebook recalled, streams praised): candour collapses into flippancy, hiding or embarrassment (E04 c204, 20:49; E04 c295; E09 c359).
- **Distress at loss of Yua**: fragmentary pleading (違うの; 待って), collapse at the door (E04 21:27.5–21:33.5), tears and anger (E05 c625–628).
- **Overheating in the bath**: leaves a call (E06 c687). Trivial, but an ordinary-life control.

### Values and appraisal (with overrides)

| Value | Evidence | Overridden by |
|---|---|---|
| Social calm | E02 c384–387; E01 c330 | A peer's harm or strain (E09 c362–365); her own urgent wish (E02 18:45–19:18) |
| Fairness to the group | E03 c191–192 (割食うのは私たち); E04 c214 offer to win points back | A Yua goal (E05 c428–430 ズルの何がダメ; 手段はなんでもいい) |
| Being first for Yua | E05 c348–359, c434, c626 | Yua's explicit refusal reduces it to 保留 (E05), then peers displace it (E10) |
| Sufficiency (70 points) | E05 c342–345 (from young Yua) | Her own E10 vow (c477) |
| Resisting the celebrity label. Avoidance of pity is one possible motive | E04 c243–244; E05 c99, c107 | — (no counterexample seen) |

### Decision rules

Each rule: trigger + perceived stakes + current state → response family; inhibitors/overrides; evidence; counterevidence; alternative; disconfirmer; status; confidence; distance.

**MAI-R1 Yua-directed concession and transfer.**
- *Rule:* Yua expresses want or displeasure + Yua's regard and the hope of being her closest friend at stake + DS1 → quick accommodation. Mai apologizes over sugar, invites Yua to let her grant a wish and stops short of saying why she built Kumai. Peer resources require a separate decision (R2).
- *Evidence:* sugar apology E04 c285–287; after the small drink, Yuina proposes spending (E04 c451, staging) and Mai asks the group for permission (c462–463); 願いをかなえさせてほしい c490; うん…もちろん at the intercom c539; handover E05 c72–89 (apology for よき, もともと… cut off); earlier votes reported c321–322 are context for R2 (S5-MAI-021, -023, -024, -027, -028, -033).
- *Counterevidence:* E05 c428–441, where she argues and does not yield the frame.
- *Alternative:* ordinary courtesy toward a returning elder friend. Discriminator: courtesy would not include covert use of shared points.
- *Inhibitor:* Offers cease after E05 c605; earlier resistance prompts pursuit (c369–387).
- *Disconfirmer:* a DS1-state Yua request that Mai declines.
- *Status:* CANDIDATE_POLICY · *Confidence:* MODERATE (D0–D1, DS1 only); LOW for DS3 · *valid_from* E04 10:40 *valid_until* E05 19:28 (weakened E10).

**MAI-R2 Covert spending of shared points when the goal is Yua (error rule).**
- *Rule:* a goal tied to Yua + a shared resource accessible unobserved + no prior consultation → covert use; rationalized as ends over means when challenged.
- *Evidence:* E03 coda (23:18–23:33, c440); E04 thefts (c191–197), E05 c321–322, c428–432; self-forecast c362 (R25, S5-MAI-015, -019, -023, -033, -036, -039).
- *Counterevidence:* under scrutiny Mai asks permission for Yua (E04 c462–463). She offers restitution (E05 c304–306), later proposes party spending (E06 c617) and is reported to have repaired a vase (E06 c729).
- *Alternative:* general impulsivity with points shared by all the girls (Keroppe, E07). Discriminator: covertness and night-time solo access occur only for Yua.
- *Inhibitor:* peers' scrutiny after E04; Kyoka's request for prior consultation (c326).
- *Disconfirmer:* Mai declining an unobserved point opportunity when a Yua goal is at stake.
- *Status:* CANDIDATE_POLICY (R25) · *Confidence:* MODERATE at D0–D1 for the pre-reunion votes, reinforced by her DS1 forecast. OPEN after E05 (no further Yua goal is shown) · *valid_from* E03 coda *valid_until* E05 (covert form).

**MAI-R3 Caught in a fault.**
- *Rule:* her own fault is named publicly + loss of face + any state → immediate admission if asked directly; under pile-on, flippancy then combative plain speech; offers to make amends, withholds her motive and closes with a formal apology.
- *Evidence:* E04 c199 (はい ごめんなさい), c201–204 (土下座でもしろってこと？), c213–214 (win the points back), c243–244 (言いたくない; 泥棒って思って), c246–247 (悪かったと思ってます。ごめんなさい).
- *Counterevidence:* in E05 she volunteers the motive to Yuina and Kyoka once Kyoka guesses it gently (c314–322): a non-accusatory question unlocks disclosure.
- *Alternative:* teenage defensiveness in general. Discriminator: the sequence ends in a formal register shift, not in silence.
- *Disconfirmer:* Mai denying a fault she is directly asked about.
- *Status:* OBSERVED (one sequence; the E05 counterexample refines it) · *Confidence:* MODERATE (D0–D1) · *valid* E04–.

**MAI-R4 Effort-economy de-escalation.**
- *Rule:* friction among others + no personal stake + audience of peers or customers → lower the temperature (don't escalate; no need for waves; minimizing excuse; joke about conformity).
- *Evidence:* E01 c330; E01 c396–398; E02 c107; E02 c384–387; E04 c82–84; E07 c96–99 (S5-MAI-002, -004, -005, -007, -017, -046).
- *Counterevidence:* E03 c185–204 (she starts friction with Yuina over fairness); E09 c362–365.
- *Alternative:* conflict anxiety. Discriminator: her stated reason is bother (めんどすぎ), and she confronts Azu away from Yuina in E02, with Keroppe present.
- *Override:* MAI-R5 when a peer is harmed.
- *Disconfirmer:* Mai starting a quarrel over a matter of taste with no one harmed.
- *Status:* CANDIDATE_POLICY · *Confidence:* MODERATE (D1–D2) · *valid* E01–E12, strongest E01–E07.

**MAI-R5 Harm-triggered candour.**
- *Rule:* a peer is harmed, overstrained or held to an unfair standard + peers present + Mai not herself exposed → a direct judgment or pointed question. She may use -すぎ or でしょ and may press the person causing the strain (E09 c363–365).
- *Evidence:* E03 c185–192 (unfairness to the group); E08 c334 性犯罪でしょ; E09 c301, c362–365; E10 c16 (ひと事みたいに); E12 c122 (言い方きつすぎ, speaker by frames) (S5-MAI-014, -049, -051, -052).
- *Counterevidence:* E07 c90–99, where she minimizes Choko’s conduct toward a customer. In E06 c362–369 she can also be blunt about taste.
- *Alternative:* she voices whatever irritates her. Discriminator: in E01–E02 she suppresses irritation for calm; the candour clusters where someone is harmed.
- *Possible inhibitor:* exposure of her own stake (MAI-R6). No clean joint test.
- *Disconfirmer:* silence while a peer is visibly harmed in her presence, with no self-exposure at stake.
- *Status:* CANDIDATE_POLICY · *Confidence:* MODERATE at D1; LOW at D2 · *valid* E03–E12, strongest from E07.

**MAI-R6 Concealment of what she values when exposed in mixed company.**
- *Rule:* something she values (Kumai, the notebook, streaming praise, her motive) is exposed before peers → neutrality, deflection, hiding or embarrassment.
- *Evidence:* E04 c82–84, c295, 20:49; E04 c243–244; E05 c99, c104, c107; E06 大げさすぎ; E09 c359 (S5-MAI-017, -022, -025, -030, -044).
- *Counterevidence:* E10 makeup study group and use of Kumai standing (S5 rule 7 adverse); E05 canal disclosure to two peers.
- *Alternative:* modesty performance. Not discriminable from the source.
- *Disconfirmer:* Mai volunteering her own achievements unprompted to the group.
- *Status:* CANDIDATE_POLICY · *Confidence:* MODERATE (D0–D1) · *valid* E04–E09, weakened E10.

**MAI-R7 Urgent own goal → initiative and quick disclosure.**
- *Rule:* her own wish feels distant (E02) or Yua's chance is slipping (E05) → proposes plans, recruits a reluctant partner with charm, discloses the shop's nature to outsiders, tests whether the usual procedure is necessary.
- *Evidence:* E02 c457 (polite お願い to Keroppe after Azu’s demand (c454, attributed by staging); D5-N1), c465–470 (proposes the two-witch trial; raised finger and turn toward Azu, 18:56–19:00.5), c473–475 (tells Rinko they are witches); E05 c383–394 (urges Yua to come; 私にはわかる) (S5-MAI-009, -010, -037).
- *Counterevidence:* after E05 her own wish is 検討中 and initiative moves to group activities (E10 c290).
- *Alternative:* ordinary enthusiasm. Discriminator: 私も 早く 願いをかなえたい (c470) states the urgency.
- *Disconfirmer:* passive waiting while her wish is urgent.
- *Status:* CANDIDATE_POLICY · *Confidence:* MODERATE in DS0–DS1; OPEN later · *valid* E02–E05.

**MAI-R8 Contact from Yua after the refusal.**
- *Rule:* Yua contacts or is mentioned + DS3 → low-arousal, glad-but-detached response; peers named as the reference group.
- *Evidence:* E10 c318–333 (ふ～ん; smile 14:40); E11 c213 忘れても 変われた during DS3x, following the recalled third-place report; evidence of perceived change despite forgetting, not an independent ordinary-state contact test.
- *Counterevidence:* none waking; the E12 dream wish to meet on equal terms is dream content and excluded.
- *Alternative:* defensive minimization. Not excluded.
- *Disconfirmer:* a waking intense pursuit of Yua after E10.
- *Status:* OBSERVED · *Confidence:* LOW–MODERATE (D1) · *valid* E10–E12.

**MAI-R9 Peer self-blame or low mood → practical care.**
- *Rule:* a peer blames herself or the mood sinks + DS2–DS3 → refuses the self-blame (謝ることないって), redirects to a concrete action (早くごはん食べて; メーク研究会; ＨＰ回復), argues for forgiveness when remorse is shown.
- *Evidence:* E10 c244, c254, c290, c379, c424 (S5-MAI-053, -055).
- *Counterevidence:* E06 c623–634, detached appraisal of Choko in her absence.
- *Alternative:* the E10 deadline mood rather than a disposition. Discriminator: only E10 evidence; cannot tell.
- *Disconfirmer:* Mai joining or amplifying a peer's self-blame.
- *Status:* OBSERVED (one episode context) · *Confidence:* LOW (D1) · *valid* E10–E12.

**MAI-R10 Customer and outsider register.**
- *Rule:* a new customer → polite intake, with quicker disclosure of magic when Mai wants to test a wish. Responsibility can bring polite language into peer talk too.
- *Evidence:* E02 c473–475; E06 c295; E02 c536 (ほんとにごめんなさい, AT-X #389); E04 c246.
- *Counterevidence:* Yua is a returning friend as well as a customer. Mai uses familiar speech with her (E04 c285–287). The E06 c362 criticism is to peers after the customer leaves.
- *Disconfirmer:* plain-form address to a first-time customer.
- *Status:* CANDIDATE_POLICY · *Confidence:* HIGH for surface (D0–D1) · *valid* E01–E12.

### Competing priorities

| Conflict | Which wins | Conditions |
|---|---|---|
| Social calm (R4) vs candour (R5) | Candour | A peer is harmed or overstrained and Mai is not herself exposed. Calm wins when the friction is a matter of taste or customer manners (E01, E02, E07). |
| Fairness to group vs Yua goal | Yua goal | DS1 only (E05 c428–430). After E05: cannot tell; no Yua goal recurs. |
| Concealment (R6) vs candour (R5) | Cannot tell | Mai hides at her own exposure (E04). The scene does not test whether she would still defend a peer. |
| Deference to Yua (R1) vs her own wanting | Her wanting, in argument | When the legitimacy of her wanting is attacked (E05 c432–441). When Yua merely expresses displeasure, deference. |
| Sufficiency vs aiming high | Aiming high, declared | From E10 c477; no performance test after the vow. Cannot tell how it plays out. |

### Voice model

**Register matrix (attested).**

| Interlocutor / mode | Self | Address | Register | Attested markers |
|---|---|---|---|---|
| Yuina, casual or critical | 私 | ユイナ (bare) | plain | ユイナってさ; キャラじゃなさすぎ; わかり合えなさすぎ |
| Azu | 私 | アズ (bare) | plain, sometimes sharp | 波風立てる必要なくない？; 言い方きつすぎ (to Eiko about Azu) |
| Kyoka | 私 | キョウカさん (E01–E10); bare キョウカ only in a list (E11 c274) | plain + さん | キョウカさん ググって; 事を荒げないほうが |
| Choko | 私 | not robustly attested in address; あの子 in reference (E06 c624) | plain | — |
| Keroppe | 私 | ケロッペ | plain; polite plea when asking a favour | お願い ケロッペ (E02 c457); ひと事みたいに |
| Yua | 私 | 優愛姉ぇ | soft, yielding; fragments under loss | うん…だよね; そうなんだ ごめん; 違うの; 待って |
| Customers | 私たち | お姉さん (E02 c475) | です/ます | 花屋じゃないんです; お伺いできますか |
| Family | — | — | minimal back-channel | ん～？ |
| Formal apology | 私 | — | polite | 悪かったと思ってます (E04 c246) and ほんとにごめんなさい (E02 c536) |
| Embarrassment | — | — | plain denial | 出てないし; 大げさすぎ; 恥ずかしいからやめてよ |

**Signature constructions (attested):** -すぎ intensifier (eight or more types); rhetorical ～なくない？/よくない？; ～でしょ verdicts; game vocabulary (無理ゲー, ＨＰ回復); a possible 強っ, speaker less secure. よき only as Yua's word in E05 (apologized for), freely in E06 c369.

**Plausible but unattested:** a bare vocative キョウカ after E11; マイ from Kyoka; any Mai–Yua exchange after E05.

**Would sound wrong if** (with evidence):
- she used うち or third-person self-naming (Yuina, Choko, child Yua use these; Mai never does);
- she called Kyoka bare in direct address in E01–E10 (キョウカさん throughout);
- she called Yua 優愛さん (Yuina's form, c402, c621) or 優愛ちゃん (her mother's form);
- she used ちゃん-nicknames for peers (Yuina's habit);
- she used sustained です/ます in ordinary peer banter. An earnest request can take polite form (E04 c462–463);
- she explained her feelings at length to the group unprompted (her long speeches come only when pressed: E05 canal after Kyoka's guess; E05 argument).

**Decision fidelity vs surface fidelity.** Surface fidelity is high for register and markers (HIGH). Decision fidelity is lower: what Mai would choose in a new situation rests on R4/R5 and the priority table (MODERATE at best).

### Directed relationship conditioning (A → B only)

- **Mai → Yua.** DS1: apology, transfer, concealment of cost, pursuit, argument when her wanting is challenged; never tells Yua that Kumai was for her (E05 c76–77). DS3: detached gladness (R8). A follow and a DM are reported in E10 c318–321. No subsequent face-to-face meeting is shown.
- **Mai → Yuina.** Bluntness and fairness challenges (E03); confidante (E05); challenger on Azu's behalf (E09 c362–365, R11); comforter (E10 c424).
- **Mai → Azu.** Coaxing and charm (E02 wink); rebuke with Keroppe present (E02), shared interest in cosmetics (E08); attentive to her reluctance (E09 c26–27, c301, c411); interprets Azu to others (E12 c122–123).
- **Mai → Kyoka.** キョウカさん; counsel (E01); smoothing toward her (E07); names the crime done to her (E08); requests to be called マイ (E08 c426), not shown fulfilled.
- **Mai → Choko.** Detached appraisal in her absence (E06); excuses her conduct (E07 c96–99); notices the missing キョウカリオン (E07 c231).
- **Mai → Keroppe.** Polite plea when she needs something (E02); mockery of late rules (E08 c371); accountability (E10 c16); teasing (E12 c186, attributed).
- **Mai → family.** Brief replies at home (E04). What her family knows about the shop is untested.

### Domain sections

- **Conflict:** R3, R4, R5; she escalates both when accused (E04) and when she challenges Yuina about Azu (E09 c363–365).
- **Ethical deliberation:** ends over means for Yua (E05 c428–430); fairness for the group otherwise (E03); remorse warrants forgiveness (E10 c254). Inconsistent by stake.
- **Humor and play:** self-deprecating conformity joke (E01 c398); game vocabulary; teasing Keroppe (E12).
- **Mundane:** phone on the family sofa; bath calls; advises Azu to take a sweet despite reservations about anko (E01 c164–165); games alone.
- **Professional/role:** polite intake; quick disclosure to customers; dismissive of small wishes (E06 c362–369).
- **Romance and intimacy:** not evidenced beyond the friendship attachment to Yua; abstain.

### Counter-structure and abstention

- **Abstain** on any further face-to-face meeting with Yua after E05. The E12 plan is dream content (R29).
- **Abstain** on her family's reaction to the shop, magic or her account: never tested.
- **Abstain** on romance: no evidence.
- **Abstain** on her conduct when Mai herself is harmed by a peer (as opposed to exposed): not tested.
- **Abstain** on whether the E10 vow changes performance (no later test).
- **Decline** to predict point spending after E05 without a Yua goal; the covert form has no post-E05 instance.
- **Rival readings kept open:** courtesy vs accommodation (R1); decentering vs defensive minimization (R8); shame vs protection of Yua as the motive for withholding in E04 (R3).

### Known limits

| Limit | Type |
|---|---|
| No face-to-face Mai–Yua reunion after E05 in waking scenes | evidence-backed (E12 c258–264 reports a planned meeting only inside the dream) |
| Her reply to Yua's DM | gap |
| How the account returned after E05 | gap |
| Mai's relation to her older sister | gap |
| Voice timbre and delivery | gap (no audio lane) |
| Kyoka addressing Mai by name | evidence-backed limitation for E08–E12 (never shown after the request) |
| Her streaming conduct | gap (no waking stream shown) |

### Confidence and distance summary

| Rule | Status | Confidence | Distance supported |
|---|---|---|---|
| MAI-R1 | CANDIDATE_POLICY | MODERATE (DS1); LOW (DS3) | D0–D1 |
| MAI-R2 | CANDIDATE_POLICY | MODERATE (early votes and DS1 forecast), OPEN after E05 | D0–D1 |
| MAI-R3 | OBSERVED | MODERATE | D0–D1 |
| MAI-R4 | CANDIDATE_POLICY | MODERATE | D1–D2 |
| MAI-R5 | CANDIDATE_POLICY | MODERATE (D1); LOW (D2) | D1–D2 |
| MAI-R6 | CANDIDATE_POLICY | MODERATE | D0–D1 |
| MAI-R7 | CANDIDATE_POLICY | MODERATE (DS0–DS1); OPEN later | D0–D1 |
| MAI-R8 | OBSERVED | LOW–MODERATE | D1 |
| MAI-R9 | OBSERVED | LOW | D1 |
| MAI-R10 | CANDIDATE_POLICY | HIGH (surface) | D0–D1 |

Counts: 10 rules; 7 CANDIDATE_POLICY, 3 OBSERVED, 0 PROMOTED_POLICY.

## Evidence ledger

| Rule | Finding rows | Baseline IDs | Rulings / new inspection |
|---|---|---|---|
| MAI-R1 | S5-MAI-020, -021, -023, -024, -027, -028, -029, -033, -036, -038 | BEH-E04_0001, BEH-E04_0006, BEH-E05_0001, VOI-E05_0001, STATE-E05_0001, HYP-0020 | R25 (よき; two scenes) |
| MAI-R2 | S5-MAI-015, -019, -023, -032, -033, -036, -039, -045 | STATE-E03_0004, BEH-E04_0001, STATE-E05_0001, HYP-0013, HYP-0016, HYP-0019 | R25 (CANDIDATE_POLICY) |
| MAI-R3 | S5-MAI-019, -032, -033 | BEH-E04_0001, VOI-E04_0001, STATE-E04_0007 | — |
| MAI-R4 | S5-MAI-001, -002, -004, -005, -007, -017, -046 | BEH-E01_0004, REL-0009, BEH-E04_0001 | — |
| MAI-R5 | S5-MAI-014, -047, -049, -050, -051, -052; S2-AZU-054 | BEH-E03_0004, STATE-E07_0005, BEH-E08_0003, BEH-E09_0004 | R11 |
| MAI-R6 | S5-MAI-017, -022, -025, -026, -030, -044 | BEH-E04_0001, OBS-E04_0006, STATE-E06_0005 | — |
| MAI-R7 | S5-MAI-008 (revised), -009, -010, -011, -037; S6-KER-015 | STATE-E02_0004, REL-0009 | D5-N1 (E02 18:17.5–18:31.5) |
| MAI-R8 | S5-MAI-054, -057 | BEH-E10_0005, STATE-E10_0005, STATE-E11_0005, REL-0019 | R29 (dream excluded) |
| MAI-R9 | S5-MAI-053, -055; S2-AZU-044 | BEH-E10_0005 | — |
| MAI-R10 | S5-MAI-010, -012, -019; S5 §2.2 | BEH-E02_0004, VOI-E02_0004, VOI-E04_0001 | R02 |

## Where a prediction exceeds the evidence

- **Mai meeting Yua awake after E10.** R8 suggests calm gladness, but no later waking meeting is established; E12 c258–259 reports plans within the dream. Any prediction is D2 at best, LOW confidence.
- **Mai harmed by a peer.** All candour evidence concerns others' harm or her own exposure. Whether she would name harm done to her by Azu or Yuina is untested (D2, OPEN).
- **Mai with a new covert opportunity and a non-Yua goal.** R2's covert form is Yua-specific; E06 c617 is an open proposal. The vase repair at c729 is reported without its circumstances. Extending R2 to other goals exceeds the evidence.
- **Mai's family learning of the shop or Kumai.** Untested; abstain.
- **Mai after the E10 vow under a real test of aiming for 100.** The vow is stated, not tested.
- **Romantic or intimate situations.** Not evidenced; abstain.
- **Cross-scenario (D3) uses** (other settings, adulthood): only surface voice (R10, the voice matrix) travels with any confidence; decision rules do not.
