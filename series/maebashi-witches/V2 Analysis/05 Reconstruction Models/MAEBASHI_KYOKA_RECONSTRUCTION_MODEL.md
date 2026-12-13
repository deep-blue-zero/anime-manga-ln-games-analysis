---
title: 'Kitahara Kyoka (北原キョウカ) — reconstruction model, Japanese TV E01–E12'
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

# Kitahara Kyoka — reconstruction model (v0.4)

[Character monograph](../04%20Character%20and%20Specialist%20Analysis/MAEBASHI_KYOKA_TV_E01-E12_CHARACTER_MONOGRAPH.md) · Japanese television continuity, E01–E12. Read a rule together with its exceptions and the period it covers. Predictions beyond those scenes are conditional.

## Applying the model

**School and the speaker problem.** In E06 c440–446 someone in the group praises Kyoka as a pupil of 崎女. The remark prompts more praise and she denies being either a genius or a rich young lady. The familiar teasing suggests a peer in the exchange. AT-X 90 supplies no individual label. The distinction between modesty and a claim about family wealth is worth keeping even if the speaker remains unidentified.

## Header (§9)

```yaml
subject: Kitahara Kyoka (北原キョウカ); discovery ID maebashi-witches:kyouka@anime; project SUBJ-0003
state: Kyoka@MAEBASHI-TV-E01–E12   # default predictive state = E12 waking end; earlier states below are history
continuity: Japanese TV broadcast continuity
source_boundary: Japanese TV WebRip E01–E12 (JP cues, AT-X SRT as caption witness, native frames); next-episode previews quarantined
temporal_boundary: E01–E12
basis_commit: b1eddff51081e3e24fd0ad840a9f17511b177050 (+ PR #854 delta e3c00bec6d33552ce006a4051eccdb23839d1054)
model_version: '0.4'
inspection_lanes: [TEXT, STILL_IMAGE]
excluded_evidence:
  - next-episode previews (quarantined)
  - audio-content claims except as attributed (owner's E02 playback; no audio lane in this run)
  - Yuina's E12 dream (11:05–16:58) and song-stage imagery as waking evidence; used only as labelled conditional characterization or not at all
```

Interiority access: speech (captions), shown behaviour (frames), others' reports. No narrator. Kyoka's inner states are reconstructed only as labelled inference. Her own E06 account (c527–534) is self-report, viewpoint-bound.

Ordinary-life sample: shop work (E02 broom, E03 ribbon, E09 tea and jam), group chat planning (E06), food (E09 cup noodles), streaming habit (E06–E07), Tokyo planning (E10). Thin but present. Home ordinary life is shown only in E06–E08 and mostly under strain.

## 1. Stable disposition

| ID | Disposition | Recurrence evidence | Finding rows / baseline |
|---|---|---|---|
| SD1 | Makes rules explicit: questions terms, counts, asks consequences | E02 c111–143; E03 c408; E04 c158; E05 c185–186, c207; E09 c480; E10 c4 | S3-KYOKA-002, -008, -013; BEH-E02_0003, VOI-E02_0001 |
| SD2 | Procedural fairness among peers; defends the belittled; separates cause from excuse | E01 c325–335; E02 c310–313; E05 c124–127; E07 c90–96; E10 c251 | S3-KYOKA-001, -003, -028, -049; BEH-E01_0003, INT-E02_0001, BEH-E10_0004 |
| SD3 | Role-formal toward outsiders: keigo, さん, responsibility for the shop as a unit | E02 c498, c535; E04 c312; E10 c157; E12 c46 | S3-KYOKA-005/006, -054; VOI-E02_0004, STATE-E12_0004 |
| SD4 | Self-reference 自分 without exception in secure lines | E01–E12 | S3 §2A.2 |
| SD5 | Pre-emptive softening and self-correction (別に…わけじゃない, 違ったらごめんだけど, ごめん。今の嫌な言い方だった) | E01 c331; E04 c233; E05 c314; E08 c149, c205 | S3-KYOKA-001, -010, -014, -040 |
| SD6 | Guardedness about her private life with adults; selective disclosure to peers | E06 c525–559 (Yuina only), c683–706 (mother); E08 c330–331 (group, by transmission) | S3-KYOKA-020, -025/026; STATE-E06_0001 |
| SD7 | Quiet practical provision for expressed or inferred wants | E02 c364, c434; E03 c98; E06 c641–645, c712–717; E08 c430–437; E09 c91, c281 | S3-KYOKA-004, -007, -024; new inspection E08 20:39–20:40.5 |

## 2. Developmental states

| State | valid_from | valid_until | What is true | Change-cause tag from prior state |
|---|---|---|---|---|
| K-S1 Organizer-auditor | E01 | E05 | あなた/君, no bare names; guards shared points; home known only by peers' report of the flat | — (initial) |
| K-S2 Disclosed to Yuina | E06 c525 | E06 end | Wish to leave home, parental pressure, 免罪符, Mogutan told to Yuina only (arcade); compliance before mother; misreads Choko | REVEALED_NOT_NEW (home pressure, Mogutan habit); KNOWLEDGE (Yuina now knows); RELATIONSHIP (Yuina) |
| K-S3 Rupture and breach | E07 | E07 end | Confronts Choko; restates points rule and refuses Keroppe (c146, c175); register drops −10/−50 at her tips (INF); within earshot of parents (INF); DM shock | RELATIONSHIP (Choko); RESOURCE (points; INF); CONTEXT (private messages) |
| K-S4 Collapse and repair | E08 | E08 end | Alone at home (note, ¥20,000); hard line on Choko; self-indictment; group sees the messages; asks Choko what she wants; チョコ; mayor vow | KNOWLEDGE (Choko's situation); RELATIONSHIP (name pact); ROLE (civic aim); DISPOSITION (partial: judging-from-above indicted) |
| K-S5 Mayor-designate among peers | E09 | E10 | 市長 nickname; student-council plan; bare ユイナ/アズ; peers as 推し; erasure questions; farewell pledge | RELATIONSHIP; ROLE |
| K-S6 Amnesic continuity | E11 | E11 | Interest in running for student-council president persists after the loss of the shop memories; Tokyo wish for shop + five (recollection); chooses Yuina over shop | UNRESOLVED (how the aim persisted); DISPOSITION (person over institution, partial) |
| K-S7 Finale waking | E12 waking | E12 end | First argues against showing Eiko consideration (recollected discussion), then cedes the shop in keigo; waking アズ; no clearly attributed reply to the waking report (c346) | CONTEXT |
| (K-S8 dream) | E12 11:05 | E12 16:58 | Dream-Kyoka as sitting mayor, self-blaming over Mogutan. **Not a state of Kyoka.** Excluded from prediction | — |

## 3. Situational deltas

- **Acute shame** (E08 13:24–15:23): self-punishing speech, crouching in a hole, refusal of comfort by comparison, redirection of help. Lifted by peers' insistence and a customer to serve.
- **Improved mood after public recognition on stream** (E07 09:09–09:46, peers report humming and skipping): visible to peers, unexplained to them.
- **Shock** (E07 coda): tear, startle, hand over mouth, withdrawal from frame.
- **Embarrassment at public praise** (E06 c440 別に自分は大したことは; E09 c164 少してれくさい): deflection, not denial of the role.

## 4. Values and appraisal

| Value | What she attends to | Override conditions |
|---|---|---|
| Procedural fairness / transparency | Who decided, what it costs, whether it was explained | Possible private exception (K-R8) |
| Shared resources serve the group | Spending judged by its service to collective work (air conditioner yes, frivolous drink no) | Same as above |
| Customer autonomy | Customers' choices are theirs | Overridden when the wish is spent on her (E08 c401–406) |
| Legitimacy of means | Shortcuts that defeat the purpose (homework by magic, votes by points) | No override observed |
| Not being defined by others (学歴, gender roles, 自慢の娘) | Labels: お嬢様, 天才 rejected (E06 c446) | Minimal assent before her mother. No direct test with her father |
| Responsibility to the unseen sufferer | After E08: "a place where no one has to suffer" | — |

## 5. Decision rules

Notation: confidence (HIGH / MODERATE / LOW / OPEN) and distance (D0 attested … D3 cross-scenario) are given for the rule's core prediction at D0–D1 unless stated.

**K-R1 Audit of opaque terms.**
Trigger: an authority (Keroppe; a system rule) states or applies terms without prior explanation. Stakes: the group's effort and future. State: any. → Response family: direct questions ending in の, arithmetic on the terms, a normative 〜べき, a question about consequences.
Inhibitors: none observed. Overrides: none observed.
Evidence: E02 c111–143; E03 c408; E05 c185–186, c207; E09 c480; E10 c4.
Limit the claim to consequential terms affecting shared work. The exact speaker of the arithmetic at E02 c131–135 and the conclusion at E05 c207 is uncertain. No universal response to every unexplained term is established.
Alternative explanation: distrust of Keroppe specifically rather than of opaque terms in general. The systemic conclusion at E05 c207 would fit either reading, and speaker attribution there is uncertain. The rival stays live because every attested authority is Keroppe.
Disconfirming observation: a waking scene where a new, unexplained cost is imposed and she does not question it while unthreatened.
Status: CANDIDATE_POLICY. Confidence HIGH (D0–D1); MODERATE at D2 with a non-Keroppe authority.

**K-R2 Defence of a belittled peer; cause is not excuse.**
Trigger: one peer demeans or pressures another, or a peer's conduct harms someone. Stakes: the target's dignity; fairness. State: not herself the target. → Defends the target; may first concede the critic's valid premise (E02: exploited labour) and then deny that it licenses contempt. When given a cause for bad conduct, holds that understanding does not excuse it (E10 c251).
Inhibitors: when she is herself in the wrong (E07–E08), she turns the standard on herself rather than defending.
Evidence: E01 c325–335; E02 c310–313; E05 c124–127; E07 c90–96, c116–118; E10 c251–252.
Counterevidence: E06 c464/c491. She herself demeans an absent peer's motivation, so the defence is of the present target and not a general refusal to judge.
Alternative: conflict-avoidance dressed as fairness. Weakened by E07, where she creates conflict against Mai's smoothing (S5-MAI-046).
Disconfirming observation: she joins a pile-on against a present, unthreatening peer.
Status: CANDIDATE_POLICY. HIGH (D0–D1).

**K-R3 Formal apology for the shop.**
Trigger: the shop has visibly wronged an outsider. Stakes: the shop's standing. State: on duty. → Formal keigo apology (大変失礼いたしました), repeated with a bow at the formal close. Mai adds a personal apology in this case.
Evidence: E02 c498 (no bow, gaze to screen right), c535 (deep bow from ~23:15.25); Mai's c536 (R02). E03 04:13–04:25 group apology (lines not individually assigned).
Counterevidence: none.
Alternative: she is the most keigo-competent member and so the default spokesperson, rather than taking responsibility. The behaviour is the same; the motive differs.
Disconfirming observation: she shifts blame to a peer before an outsider.
Status: OBSERVED (one context, two utterances). Confidence MODERATE at D1 (another shop error); register prediction HIGH (see voice model).

**K-R4 Non-punitive inquiry into a peer's fault.**
Trigger: a peer has breached a group rule (points). Stakes: group trust (しこり). State: she is not complicit. → Asks the peer directly, disclaims anger, hedges any guess (違ったらごめんだけど), leaves room for a reason, and closes with a procedural request (consult first).
Evidence: E04 c226–238; E05 c314–326.
Counterevidence: E07 c90–96 (Choko). Here she names the conduct and calls the denial a lie: when the harm falls on a customer, or when the peer lies, inquiry becomes confrontation.
Alternative: tactical politeness toward Mai specifically. Only Mai is tested in this form.
Disconfirming observation: a points breach by a peer met with punishment or public shaming without inquiry.
Status: CANDIDATE_POLICY (two episodes). MODERATE.

**K-R5 Customer autonomy, with self-exclusion.**
Trigger: a peer second-guesses a customer's wish. Stakes: the customer's ownership of their wish. → そうかな？ and a statement that wishes are the customer's own (人それぞれ; とやかく言う必要はない), or a check of the customer's feelings before a plan (E09).
Override: when the wish is spent on her, she objects that a better wish exists (E08 c401, c406).
Evidence: E06 c370–372; E07 c266–268; E09 c239–240. Override: E08 19:05–19:20 (R09).
Counterevidence: the override itself.
Alternative: deference to the shop's founding formula rather than a value of her own. Weakened by E09, where she acts on it against Yuina's plan.
Disconfirming observation: she overrides a customer's stated wish about the customer's own life.
Status: CANDIDATE_POLICY. MODERATE (HIGH for the そうかな？ dissent itself).

**K-R6 Overreach: judging a peer from above (error rule).**
Trigger: Choko dozes as the shop gains momentum. Kyoka reports asking why and hearing a leisure explanation in return (E06 c464–473). The care load remains hidden. She judges motivation and proposes covering the shortfall (c490–491). After the birthday clash and absence she would open without Choko and denies doing so for Choko’s sake (E08 c100–117, c149–153).
A separate limit appears at E08 c202–205. She apologizes for dismissive wording about festival wishes. No withdrawal of the opening plan follows there.
Override: disclosure of the hidden cause → self-indictment (一番ガキでバカなのは自分だ) and redirection of help.
Evidence: E06 c464, c491; E07 c116–118; E08 c100–117, c146–153; retraction c205; override c311–317.
Counterevidence: E06 c412–420. She protects peers from overwork when the cause (heat) is visible.
Alternative: hurt over Choko's E07 rebuff is the driver, not a general habit (E07 c123 targeted her face). Both fit E08; E06 c464 precedes the rebuff, which favours the habit reading.
Disconfirming observation within this period would be her withholding judgment or seeking context beyond a similarly unconvincing explanation under comparable shop pressure. There is no post-E08 test.
valid_from E06, valid_until E08 (indicted by her). After E08: OPEN.
Status: CANDIDATE_POLICY (for E06–E08). MODERATE.

**K-R7 Refusal of sympathy by comparison; help redirected.**
Trigger: sympathy offered after her own failure is exposed. Stakes: her worth relative to others. → Refuses (つらくなんかない…君に比べれば), withdraws (消えちゃいたい), turns help toward the other's need (quit and come back as a customer so I can grant your wish).
Inhibitors: peers' explicit anti-comparison (Yuina c338–339), Choko's insistence (c353–354), a customer to serve (siblings).
Evidence: E08 13:24–16:30, c309–379.
Counterevidence: none (one sequence).
Alternative: acute shame rather than a stable self-worth pattern.
Disconfirming observation: she accepts help at first offer after a comparable exposure.
Status: OBSERVED. LOW–MODERATE.

**K-R8 Covert private exception (error rule).**
Trigger: an available stream and a tip opportunity in the shop, without a direct challenge. The first follows parental pressure. No similar immediate trigger is shown for the second, days later (E07 c227–231). A private exception to the shared rule is possible if the tips caused the drops.
Inhibitors: being challenged face to face (she refuses Keroppe's offer, c173–175). Keroppe's silent presence did not inhibit the second occasion.
Evidence: E07 08:36–08:57 (−10), 20:42–21:09 (−50); rule c146 on the day of the first sequence (R07).
Counterevidence: E05 c647, E07 c146, c175. Her stated rule and refusals.
Alternative (strong): the tips were pocket money (E06 c554) and the drops have another cause. The link is editing adjacency and no rate is shown.
A record identifying another use for both drops would disconfirm the tip explanation. Repayment or admission would support use and weaken only the separate claim of concealment. None is shown.
Status: OBSERVED (register drops only). Private spending inferred, LOW.

**K-R9 Assent before a parent.**
Trigger: her mother relays plans and gives instructions. Kyoka acknowledges praise briefly, uses polite わかりました for the dinner plan and plain うん after the dress directive. No counter-wish is voiced. She closes the cabinet before leaving her room. Concealment is inferred.
Evidence: E06 c683–706 (R24).
Counterevidence: none in a parent's presence. Her contrary wish exists (E06 c527–531).
Alternative: fear; strategy (she plans to leave); fatigue; habit. Cannot tell.
Disconfirming observation: she voices her own wish to a parent.
Status: OBSERVED (one scene). MODERATE at D0–D1; LOW at D2 (e.g., a direct parental question about her friends).

**K-R10 Reciprocal disclosure upon candour.**
Trigger: Yuina admits she has no further ambition, in a one-to-one exchange in the public arcade. Kyoka calls her honest, uses 君 and adds a wish for autonomy while explicitly retaining the wish to help people.
Evidence: E06 c520–534.
Possible inhibitors include a wider listening group or a parent’s presence. The arcade itself is public.
Counterevidence: none.
Alternative: Yuina's specific trustworthiness rather than candour as the key.
Disconfirming observation: equal candour from another peer met with deflection.
Status: OBSERVED. LOW.

**K-R11 Legitimate means toward goals; refusal of shortcuts.**
Trigger: a shortcut that defeats a goal's purpose is offered (magic for homework; points for votes). → Declines briefly (意味ないでしょ　それ; そういう不正はちょっと). Long-horizon goals are restated with proper first steps (student council).
Evidence: E07 c175; E08 c463; E09 c160–161; E10 c467–468; E11 c204–205.
Counterevidence: K-R8, a possible private exception concerning the way she finds comfort.
Alternative: refusals are social reflexes to jokes and temptations, not principle. Her civic intention persists through erasure (E11 c204–206). This tests persistence of the aim, leaving conduct in an actual election open.
Disconfirming observation: she takes an improper shortcut toward the civic goal. The E11 corridor supports continued interest, without testing election conduct.
Status: CANDIDATE_POLICY. HIGH (D0–D1 refusal); MODERATE for goal persistence at D2.

**K-R12 Quiet provision for an unmet want.**
Trigger: a peer has expressed or implied a want that has gone unmet. → Acts practically without fuss: takes over a task (貸して), steers toward the wanted thing, supplies resources (her door, her aunt's cake, ingredients kept in the locker).
Evidence: E02 c364, c434; E03 c98; E06 c641–645, c712–717; E08 c430–437.
Counterevidence: E06 c725–732. She deflects Choko's direct birthday request, but to protect the surprise.
Alternative: status display. Weakened by the E08 supermarket ingredients.
Disconfirming observation: she ignores a known, cheap-to-meet want of a friend.
Status: CANDIDATE_POLICY. MODERATE.

**K-R13 Person over institution (late).**
Trigger: keeping an institution (the shop) would cost a specific friend. → Chooses the friend (ユイナ抜きじゃ意味ないよ); cedes the institution formally.
Evidence: E11 c316–321; E12 c35, c46.
Counterevidence: E11 c265–266. Her own earlier wish was shop + five. E12 c17–18: her first response is to deny the usurper consideration.
Alternative: deference to the group consensus rather than her own priority. E11 shows her leading; E12 shows her following.
Disconfirming observation: she chooses the shop over a friend's restoration.
valid_from E11.
Status: OBSERVED. LOW–MODERATE.

Status counts: CANDIDATE_POLICY 7 (K-R1, R2, R4, R5, R6, R11, R12); OBSERVED 6 (K-R3, R7, R8, R9, R10, R13); PROMOTED_POLICY 0.

## 6. Competing priorities

| Conflict | Which wins | Conditions |
|---|---|---|
| Fairness / naming harm vs group harmony | Fairness | When the harm fell on a customer or a peer lies (E07 c90–118, over Mai's smoothing). Harmony-seeking appears when she includes herself in the fault first (E01) |
| Her stated rule vs her private refuge | Unresolved | Refuses a direct shortcut (E07 c175). Private comfort may win if the paired tips caused the drops (K-R8). |
| Standards vs empathy | Standards, then empathy | Standards while the cause is hidden; empathy (and self-indictment) once disclosed |
| Customer autonomy vs self-effacement | Self-effacement voiced, autonomy stands | She objects to a wish for her but does not overrule it (E08) |
| Institution vs person | Person | When a specific friend's loss is at stake (E11). Desert first, then consensus, with an adversary (E12 c17 → c35) |
| Privacy vs disclosure | Privacy with parents; disclosure to a candid peer; group disclosure only after collapse | — |
| Speed vs legitimacy | Legitimacy | No exception on the civic goal |
| Self-punishment vs accepting help | Self-punishment, until peers insist | One sequence only |
| Her own family's plan vs her wish | Cannot tell | Never confronted on screen |

## 7. Voice model

Speech is downstream of decision: appraisal → objective → speech act → relationship filter → register → wording. Captions are written text; nothing here models timbre, pitch or delivery.

**Register matrix**

| Interlocutor / mode | Attested | Plausible but unattested |
|---|---|---|
| Peers, ordinary (E01–E07) | plain; 自分; 君 / あなた; third-person あの子 / この子 for Choko; そうかな？; 〜の questions; 別に…わけじゃない | — |
| Peers after the name pact (E08–E12) | チョコ, ユイナ, アズ (bare); 自分も; short assent | Bare マイ: unattested (gap; Mai asked for it at E08 c426) |
| Peer in conflict | Names the act (舌打ちしたり　暴言吐いたり); なんでそんなウソを; normative でしょ | Insults: none attested |
| Peer, support | 大丈夫？ / 大丈夫ならいい (E05); 教えて　さっきの続き (E08) | — |
| Keroppe | plain, demanding (出てきて。話があるの); suspicious (それで　本心は？); あなた | — |
| Adult customers and outsiders | 大変失礼いたしました, 差し上げます, 出場されるんですか, ありがとうございます, name + さん | — |
| Mother (in person) | ありがとう / そう / うん / わかりました | A counter-wish: untested |
| Streamer (written DM) | DMありがとうございます。元気をもらっています | — |
| Collapse / shame | 消えちゃいたい; 一番ガキでバカなのは自分だ; mock-polite お似合いですよ; エロモグラ | — |
| Embarrassment | 別に自分は大したことは…; 少してれくさい | — |
| Humour | Pedantic correction (永遠 → 永久); dry deflection | Gag catchphrases: none attested |

**"Would sound wrong if" traps (with evidence)**

1. Kyoka saying 私 or あたし about herself. 自分 throughout (S3 §2A.2). The one AT-X block mixing 私 under her label is best read as another speaker.
2. Kyoka calling a peer ちゃん-suffixed (ユイナちゃん, チョコちゃん). Not attested; she moves from 君 / あの子 to bare names.
3. Kyoka using Yuina's エモ coinages or Azu's 無理 / きもい as her own. Not in her secure lines.
4. Treating shop speech as uniformly formal misses the distinction between speaking for the shop to adults and inviting children to state a wish. With Yayoi and Taizo she uses plain forms, including あるよね？ (E08 c374–379, AT-X #279).
5. Kyoka voicing a long, effusive thanks. Her thanks are short (ありがとう　チョコ).
6. Kyoka arguing openly with her mother in E06–E08. Not attested; she assents.
7. Kyoka accepting the label お嬢様 or 天才. She rejects it (E06 c446).

**Decision fidelity vs surface fidelity.** A generated line can be right in decision (she would object to an unexplained fee) and wrong in surface (an objection with 私 or emotive slang). Test both. Her surface is the more stable layer; her decisions may bend under private pressure (K-R8) and she assents before her mother (K-R9).

## 8. Directed relationship conditioning (Kyoka → other)

| Toward | Conditioning | Evidence |
|---|---|---|
| Yuina | Sponsor and checker; sole E06 confidante; chooses her over the shop; corrects her overreach | E02 c364; E06 c525–559; E09 c239; E11 c319 |
| Choko | Pre-E08: judgment from conduct, あの子, confrontation; E08: self-indictment, asks what Choko wants, チョコ; after: warmth, provision | E06 c464; E07 c90–118; E08 c311–465 |
| Mai | 君; hedged inquiry; defence against Azu; listens to her streams; no vocative name | E04 c226–238; E05 c112–127, c151, c314–326; E09 c357 |
| Azu | Rebuke, counter, concession when warranted; bare アズ from E09 | E02 c310–313; E05 c126, c647; E09 c302; E10 c251; E12 c36, c384 |
| Keroppe | Auditor; suspicious of his motives; refuses his temptations | E02; E03; E07 c144–175 |
| Eiko | 栄子さん; customer-first check; formal cession; initial reluctance to show her consideration (recollection) | E09 c164, c240; E12 c17–18, c46 |
| Mother | Minimal assent, cabinet closed beforehand. Concealment inferred | E06 c683–706 |
| Father | No direct exchange shown; within earshot of his heir line (INF) | E07 c187–198 |
| Mogutan (persona) | Comfort, tips, polite thanks → shock → 許さない → エロモグラ | E06–E08 |
| Customers generally | Usually keigo, with plain speech to children (E08 c379); defence of their choices; objection when the wish benefits her | E02; E06 c370; E07 c266; E08 c401–406 |

Do not globalize: the 君 → name shift is relationship-specific (no マイ), and the assent pattern is parent-specific.

## 9. Domain sections

- **Conflict.** Opens with そうかな？, names the act, separates cause from excuse, may include herself in the fault (E01). She challenges the suggestion of blame at E07 c132 and withdraws into the hole in E08. Her E08 エロモグラ targets Mogutan, so reserve restraint in insult for the observed peer exchanges.
- **Ethical deliberation.** Procedure (explain in advance; consult first), legitimacy of means, customers' ownership of wishes, a duty to the unseen sufferer (E08 vow). The possible private exception (K-R8) is the main counter-case.
- **Humour and play.** Dry: pedantic correction, under-reaction, embarrassment at praise. She plays along with group games but no gag persona is attested.
- **Mundane behaviour.** Works unasked; offers tea; brings provisions; plans timetables; streams and tips at night alone.
- **Role (shop).** Organizer, auditor, spokesperson to outsiders, persuader on spending.
- **Romance and intimacy.** Not depicted. Abstain.

## 10. Counter-structure and abstention conditions

Counterexamples to keep in view: K-R8 against SD2 and K-R11; E06 c464 against K-R2; E08 c401–406 against K-R5; E12 c17–18 against K-R13; E07 c123, where Choko's anger at her "celebrating-you-anyway" face shows her fairness can land as condescension.

The model **declines to predict**:

1. How she would respond if a parent heard and opposed her wish to leave home. Never tested.
2. Whether she would admit or repay the 60 points if asked directly. Never asked; the link itself is inference.
3. Any romantic or intimate situation. Not depicted; she is a minor.
4. Conduct in actual office or an election. Office is shown only in Yuina's dream.
5. Her stance toward Mogutan's prosecution (testifying, reporting). Not shown (R23); dream self-blame excluded.
6. How she addresses Mai by name. A gap, not a refusal.
7. Post-E08 judgment of a peer with a hidden difficulty. K-R6 is indicted but untested afterward.
8. Anything inferred from dream or song-stage imagery about her waking feelings.

## 11. Known limits

| Limit | Type |
|---|---|
| No parental confrontation; parents absent E09–E12 | Gap |
| No reckoning for the 60 points; link to tips inferred | Gap (and inference) |
| No waking vocative マイ despite a name pact | Partial opportunity; treat as gap |
| She does not volunteer her wish in brief turns with her mother, who never asks for it (E06) | Evidence-backed limitation (one scene) |
| She does not accept sympathy at first offer after exposure (E08) | Evidence-backed limitation (one sequence) |
| School life apart from the E11 corridor | Gap |
| Performed voice | Not inspectable in this run (no audio lane); owner's E02 identification attributed only |
| Romance | Not depicted |

## 12. Confidence and distance summary

| Rule | Status | Confidence | Distance supported |
|---|---|---|---|
| K-R1 | CANDIDATE_POLICY | HIGH | D0–D1 (MODERATE at D2) |
| K-R2 | CANDIDATE_POLICY | HIGH | D0–D1 |
| K-R3 | OBSERVED | MODERATE | D1 |
| K-R4 | CANDIDATE_POLICY | MODERATE | D0–D1 |
| K-R5 | CANDIDATE_POLICY | MODERATE | D0–D1 |
| K-R6 | CANDIDATE_POLICY (E06–E08) | MODERATE; OPEN after E08 | D0 |
| K-R7 | OBSERVED | LOW–MODERATE | D0 |
| K-R8 | OBSERVED drops, inferred spending | LOW | D0 |
| K-R9 | OBSERVED | MODERATE (D0–D1), LOW (D2) | D0–D1 |
| K-R10 | OBSERVED | LOW | D0 |
| K-R11 | CANDIDATE_POLICY | HIGH (refusal), MODERATE (persistence) | D0–D2 |
| K-R12 | CANDIDATE_POLICY | MODERATE | D0–D1 |
| K-R13 | OBSERVED | LOW–MODERATE | D0 |

A D3 prediction (crossover, counterfactual) must state its assumed chronology (default: after E12 waking), interlocutor relationship and setting, and inherits at most LOW confidence from these rules.

## Evidence ledger

| Rule | Finding rows (S3 unless marked) | Baseline IDs | Rulings | New inspection (D3) |
|---|---|---|---|---|
| K-R1 | KYOKA-002, -008, -013; S6-KER-011, -017, -021 | BEH-E02_0003, VOI-E02_0001 | R32 | — |
| K-R2 | KYOKA-001, -003, -028, -029, -049; S2-AZU-044 | BEH-E01_0003, INT-E02_0001, VOI-E07_0001, BEH-E10_0004 | R05 | caption E05 c124–127 |
| K-R3 | KYOKA-005, -006; S5-MAI-012 | BEH-E02_0003, VOI-E02_0004, REC-E02-014 | R02, R03 | — |
| K-R4 | KYOKA-010, -014 | BEH-E04_0004, HYP-0013 | — | — |
| K-R5 | KYOKA-048; S4-CHOKO-021, -037; S1-SUBJ-0001-033 | STATE-E09_0003 | R09 | caption E06 c370–372 |
| K-R6 | KYOKA-019, -038, -040, -041 | PAT-0007, REL-0024, STATE-E08_0001 | R28 | caption E08 c100–117 |
| K-R7 | KYOKA-041, -042, -043; S4-CHOKO-035; S1-SUBJ-0001-029 | STATE-E08_0001, VOI-E08_0001 | R10 | — |
| K-R8 | KYOKA-022, -030, -032, -033 | BEH-E07_0003, INT-E07_0007–0012 (−70 rejected), HYP-0028, HYP-0038 | R07 | — |
| K-R9 | KYOKA-025, -026; MOTHER-001–008 | VOI-E06_0002, STATE-E06_0009 | R24 | — |
| K-R10 | KYOKA-020, -021; S1-SUBJ-0001-016 | STATE-E06_0001, HYP-0011, LOC-E06_0005 | R04 | — |
| K-R11 | KYOKA-030, -044, -045, -051; S1-SUBJ-0001-030 | STATE-E08_0001, STATE-E09_0003, STATE-E11_0003 | — | caption E10 c467–468 |
| K-R12 | KYOKA-004, -007, -024 | BEH-E03_0005, BEH-E06_0001–0003 | — | frames E02 17:29–17:30.5, E08 20:39–20:40.5; caption E08 c430–437 |
| K-R13 | KYOKA-052, -053, -054; S6-TKY-011 | REL-0002, STATE-E11_0003, STATE-E12_0004 | R35 | caption E11 c263–266, E12 c17–18 |

## Where a prediction exceeds the evidence

- **Anything about her parents beyond assent.** One in-person scene, one overheard-at-most scene, one note. A prediction of rebellion, reconciliation or disclosure at home is speculation.
- **Her honesty about the points.** The model cannot say whether she would lie, confess or deny under direct questioning. The breach itself is inferred, and she was never asked.
- **Her mature politics or office conduct.** The vow and discussion of a student-council candidacy are attested; content beyond "a place where no one has to suffer" and "make Maebashi better" is not.
- **Her inner reasons for silence at home, for the Mogutan attachment, for the vow.** These are labelled inferences from her own E06 account and E08 words. A reconstruction that states them as her thoughts exceeds the source.
- **Dream material.** Dream-Kyoka's self-blame over new victims (E12 c311–312) and her mayoralty are Yuina's dream. Using them to predict waking Kyoka exceeds the evidence.
- **Relations with Mai by name, with her father directly, and with Eiko after E12.** None is shown.
- **D3 transfers** (other settings, adulthood): only the surface voice (自分, keigo to outsiders, そうかな？) travels with moderate confidence. Decision rules travel at LOW.
