---
title: 'Keroppe (ケロッペ) — character reconstruction model, Japanese TV E01–E12'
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

# Keroppe — reconstruction model

[Character monograph](../04%20Character%20and%20Specialist%20Analysis/MAEBASHI_KEROPPE_TV_E01-E12_CHARACTER_MONOGRAPH.md) · Japanese television continuity, E01–E12. Read a rule together with its exceptions and the period it covers. Predictions beyond those scenes are conditional.

Drafted by D6 for the principal. Locators use the WebRip clock and WebRip cue numbers (`c###`); AT-X is caption witness only. Row IDs `S6-KER-###` refer to the frozen S6 finding record; other `S#-` IDs to the other frozen findings; `R##` to the principal rulings. Nothing here is validated: no rule is PROMOTED_POLICY.

## Applying the model

**Ease of recruitment.** In E02 c394–401 he explains that gathering several fairly ordinary girls is easier for him than hunting for the rare prodigy. When Azu hears contempt he shifts from comparative value to personal comfort, likening the more ordinary option to a family restaurant alongside expensive French dining. The analogy softens an admission of convenience. He has supplied no pedagogical argument about teamwork. The use of the same comparison at parting in E12 has different stakes.

## Header (§9)

```yaml
subject: Keroppe (ケロッペ) — discovery subject maebashi-witches:keroppe@anime; project SUBJ-0006
state: Keroppe@MAEBASHI-TV-E01–E12
continuity: Japanese TV broadcast continuity
source_boundary: Japanese TV WebRip E01–E12 (JP AAC, JP-only ASS derivative); AT-X-labelled Japanese SRT as caption witness; next-episode previews quarantined
temporal_boundary: E01 (cold open) – E12 (end-credit C-part)
basis_commit: b1eddff51081e3e24fd0ad840a9f17511b177050 (baseline on main) + PR #854 delta e3c00bec6d33552ce006a4051eccdb23839d1054
model_version: '0.4'
inspection_lanes: [TEXT, STILL_IMAGE]
excluded_evidence:
  - next-episode previews (quarantined)
  - audio-content claims (pitch, timbre, alarm, "unlock sound") except as attributed to the owner, Phase 1 or Gemini hearings; never strengthened
  - Yuina's E12 dream (11:05–16:58; dream Keroppe 15:49–15:55) and song-stage imagery as evidence of waking conduct
  - the E12 end-credit C-part (23:13–23:35) as evidence of waking conduct; used only for the visible zipper movement and separately labelled coda address
  - the E03 cold open is recollection; used with that label
```

## 1. Stable disposition

| ID | Disposition | Recurrence evidence | Notes |
|---|---|---|---|
| SD1 | Manager's stance: explains, bills, announces conditions, evaluates service | E01 c283–310 (coaching, 反省会, 接客業として アウト); E03 c394–400 (fees); E05 c174–213 (earning rule, zero rule, 節約モード); E09 c476; E10 c93–94 (solo target); E11 c116–118 | Holds for the five (E01–E09, E12) and for Eiko (E10–E11) |
| SD2 | Third-person self-reference by the name Yuina gave | E01 c238–239 onward; E02 「ケロッペ的には」; E05 c275; E09 c375; E11 c366; E12 c61, c65, c80–81, c192 | No first-person pronoun attested (S6 2A.2); none before the E01 naming |
| SD3 | Playful, slangy surface with mock-polite announcements | E01 魔女ガチャ; E05 戻ることになりま～す; E07 見えておりません; E09 失敗となります～; E12 予想外でしたわ | Mock-polite register is used for bad news and stagey moments |
| SD4 | Emotional distance from the apprentices' losses, stated as policy | E05 c193–194; E09 c486; E10 c10–11, c17–18 | Gives way once (E12 meadow) |
| SD5 | No apology; deflection under blame | E02 c141; E03 c409–410; E04 c113, c319–321; E08 c59; E11 c378–380; E12 c64–65 | No apology identified E01–E12 (S6 2A.2; R31) |
| SD6 | Physical non-retaliation | E04 c250; E08 02:13, 09:10; E09 c98–100 | Complains (ケロ虐, 雑じゃない？) |
| SD7 | Explains by everyday analogy | E02 c400–401 (ファミレス); E05 c180 (マック/スタバ); E10 c103–105 (ハーブ/ハムスター/ありんこ); E11 c382–383 (phone battery); E12 c187–188 | Surface habit; new inspection of captions |

## 2. Developmental states

| State | valid_from | valid_until | Content | Change-cause tag |
|---|---|---|---|---|
| ST0 Unnamed recruiter | E01 00:00 | E01 07:11 (c149–152) | No self-reference; recruits Yuina by diagnosing a lack | — |
| ST1 Named manager of five; recruits ignorant of later terms | E01 07:11 | E09 takeover | Self-names; terms disclosed in sequence (E01 stamina → E02 lockout → E03 fees → E04 point use → E05 stage-only earning, zero rule → E08 disguise) | KNOWLEDGE (recruits'), not change in him |
| ST1a Shape round with high group balance | ≈E06 04:00 | E09 takeover | Round/very round; slim again at zero | RESOURCE / UNRESOLVED (association inferred, mechanism unknown; R33) |
| ST2 Announcer of failure conditions to the five | E09 21:20 | E10 00:58 | Volunteers 24-hour window; confirms erasure only when asked; declines rescue | KNOWLEDGE (recruits'); erasure-as-new vs withheld is HYPOTHESIS (R32) |
| ST3 Manager of Eiko's solo account | E10 02:49 | E12 03:36 | Same duties for Eiko; register shift to あなた…ですよ in E11 | ROLE / CONTEXT |
| ST4 Former manager restoring goodwill | E12 02:45 | E12 10:40 | Free uniforms (「敵って思われるのは モヤる」); offer to continue; name-specific attachment stated | RELATIONSHIP: general affiliation **REVEALED_NOT_NEW (partial)** (E05 c275, E06 c785–788); name-specific pleasure newly stated |
| ST5 Manager of the five again (restored shop) | E12 17:00 (post-dream) | E12 21:34 | Restoration agent and payout not shown | UNRESOLVED |

Frames not modelled as states: recollection Keroppe (E03 00:23–01:14), dream Keroppe (E12 15:49–15:55), coda host Keroppe (E12 23:13–23:35).

## 3. Situational deltas

- **Body shape** (slim / egg / round / very round / melted "slime"): co-varies with the group balance on E03–E09 evidence but also with bathing (E09 09:16–09:47) and shot-to-shot within a scene (E11 06:01–06:14). Not a decision variable; do not predict shape from balance (R33).
- **Costume and props** (shades, 引退 stamps, tailcoat and moustache, 餞別 sign): accompany announcements; production gag in part.
- **Hidden vs visible**: hidden in E05 10:23–10:38, he says 「君らのこと好きだから」 then disparages them; whether concealment changes candour is not testable from one case.

## 4. Values and appraisal

| Value / appraisal target | Evidence | Overridden when |
|---|---|---|
| Entertainment (SOURCE_ATTRIBUTED, 「おもしろければ なんでもＯＫ！」) | E10 c92; E07 c170–171 (curiosity about Kyoka's spending) | Priority untested |
| Care for the apprentices (SOURCE_ATTRIBUTED) | E05 c275; E07 c161, c165 | Sincerity and priority unresolved |
| Running the shop (points, staffing) | Fees E03; quotas E09–E10; offer to continue E12 c174–175 | E09 c478: does not act to save the five's shop |
| Courtesy of requests (polite vs shouted) | E02 c454–461 | — (one case) |
| How he is perceived (not as an enemy) | E12 c80; E04 c321, E12 c65 (feigned hurt) | — |
| Being named and addressed by these girls | E12 c192–193; E01 c151–152 (accepts with a grin); E06 c785–788 | Only stated when separation is final and under teasing |
| Aptitude / talent | E05 c278; E09 c223–225; E10 c81, c98–99; E11 c118 | — |
| Fairness of terms to the recruits | Not shown as a value; Kyoka's 事前に説明 is answered with クレーマー系女子？ (E03 c408–410) | — |

## 5. Decision rules

Format: trigger + perceived stakes + current state → response family; inhibitors / overrides / exceptions; evidence; counterevidence; alternative explanation; disconfirmer; status; confidence; distance.

### K-R1 Event-triggered disclosure without systematic pre-briefing — CANDIDATE_POLICY

- **Trigger + stakes + state:** a contractual or financial term of the shop's system (cost, lockout, fee, earning rule, termination, deadline) is about to bind or has just bound, and no one has asked about it in advance; the term bears on the girls' bodies, money or membership; he is managing their shop.
- **Response family:** states the term at that moment or after, often with a pun, a mock-polite announcement or 「言ってなかったっけ？」; if challenged on timing, deflects (K-R2).
- **Exceptions (bounded):** (a) when a girl requests a purchase or asks directly about a consequence, he may flag a cost or explain a consequence before it binds. Neither example quotes an exact price (E06 c385 air conditioning; E09 c233–235 surcharge; E05 c187–189 zero rule when Kyoka asks); (b) bodily-cost warnings are sometimes early (E02 c14–19 and E03 c18–20). E03 c309–310 is a reminder after exertion. E07 c287 reports an earlier warning.
- **Evidence:** E01 c449 (21:21); E02 c324–325; E03 c394–400; E04 c112–114; E05 c174–176 (「また あと出し？」); E08 c369–371 (「あと出し…設定厨」). See also E05 c212–213, c274. S6-KER-008, 013, 017, 018, 021, 036; S6 M1; R32.
- **Counterevidence:** the exceptions above, the volunteered deadline (E09 c476) and the opening solo target (E10 c93–94); E06 c392–394 shows him also not announcing good news (balance >1,000) — consistent with indifference rather than strategy.
- **Alternative explanation:** indifference or assumed knowledge (his own E04 c114 excuse: he thought they had mastered points), not strategic withholding. The model predicts timing, not purpose.
- **Disconfirmer:** a waking scene in which he volunteers an adverse contractual or financial term, unasked, well before it binds.
- **Validity:** E01–E09 (five); untested for Eiko's account except E10 c93–94 (target stated at the start).
- **Confidence / distance:** MODERATE at D0–D1 (event-triggered disclosure); LOW at D2; purpose OPEN.

### K-R2 Deflection under blame or fairness challenge — CANDIDATE_POLICY

- **Trigger + stakes + state:** an apprentice accuses him of exploitation, withholding or abandonment, or calls him an enemy; his standing is at stake.
- **Response family:** one of (i) joke/pun, (ii) counter-accusation that relocates fault to the accuser, (iii) a complaint of hurt, sincerity open. He can also justify the terms by promising better returns (E02 c141–143). No apology identified.
- **Evidence:** (i) E04 c107–114, c319–321. E02 c325 is a delivery gag, E04 c194–195 a pun while exposing Mai; (ii) E03 c409–410 (クレーマー系女子？); E11 c378–380 (乗っ取られたのは 君たち); (iii) E04 c321 and E12 c64–65. E08 c59 follows rough handling. Also E02 c141–143 (promise of rising rewards). S6-KER-011, 017, 018, 020, 030, 041, 042.
- **Counterevidence:** E12 c79–81 — a goodwill gift in response to 「敵」 (see K-R8), which coexists with (iii) in the same scene.
- **Alternative explanation:** comic register of a mascot role rather than a character policy; it would still predict the surface.
- **Disconfirmer:** a waking apology for a fee, a withheld term or the takeover.
- **Validity:** E02–E12.
- **Confidence / distance:** HIGH at D0–D1 that no apology follows; MODERATE for which of (i)–(iii) is chosen (cannot tell what selects among them).

### K-R3 Minimizing losses — CANDIDATE_POLICY

**Separate OBSERVED pattern:** treating sincere acts as spectacle (Choko's floor apology, E08 c212–216; possible second instance E04 c250, speaker inferred). E12 c47–61 counters generalization. The policy confidence and disconfirmer below apply only to minimizing losses.

- **Trigger + stakes + state:** training failure or memory loss is raised, or an apprentice makes a conspicuous public apology. Keroppe is acting as manager before the meadow scene.
- **Response family:** frames the loss as harmless (戻るだけ, 悲しむことない, アフターフォロー) or the act as show (謝罪会見); when Mai challenges his distance over erasure he invokes the cost of empathy (E10 c16–18). No such restatement follows the E08 blow.
- **Evidence:** E05 c193–194 → 「大丈夫じゃない！」; E09 c486 → 「やだ～！！」; E10 c10–11, c16–18 (Mai: ひと事みたい); E08 c214–216 → 黙れ カエル！ and a blow; E04 c250 「感動の瞬間 泣ける～」 after Mai's apology (speaker inference: unlabelled, answered by Azu's 潰すよ？). S6 M2; R32.
- **Counterevidence:** E01 c46 praises an immediate apology. E12 c47–61 responds to the surprise of the five giving up the shop. In the meadow he voices a loss of his own (c192–193).
- **Alternative explanation:** a self-protective stance he names himself (身が持たない), i.e. he registers the cost of empathy, rather than an inability to perceive distress.
- **Disconfirmer:** a pre-E12 waking instance in which he anticipates and accommodates distress before it is voiced.
- **Validity:** E04/E05–E11. Overridden once in E12 (see K-R7).
- **Confidence / distance:** HIGH at D0–D1 within E05–E11; LOW after E12.

### K-R4 Tailored inducement, accepting refusal — CANDIDATE_POLICY (temptations OBSERVED in two shown cases; recruitment hooks partly reported)

- **Trigger + stakes + state:** he perceives a girl's private lack or suppressed wish; membership or spending is at stake; he is alone with her.
- **Response family:** offers a hook or shortcut aimed at that lack (company and memories; the phone self made real; spending on herself, or a dark wish probably involving the weather). Azu’s refusal ends the offer. Kyoka’s homework objection gets a second suggestion followed by からの～？ (E07 c174–177).
- **Evidence:** shown — E01 c52–69 (Yuina); E03 c6–16 (Azu, recollection); E07 c144–177 (Kyoka), E09 c370–378 (Azu). Reported — E05 c356–359 (Mai, her report); E07 c353–355 (Choko, her report). S6 M3; S2-AZU-038; S3-KYOKA-030.
- **Inhibitor:** a direct refusal (E07 c174–175; E09 c377–378).
- **Counterevidence:** Eiko's hook is not shown; he discovers rather than recruits her (E09 c223–225).
- **Alternative explanation:** benign encouragement (E07 「君が大切だから」, c161) rather than inducement; Kyoka's later spending cannot be causally attributed to him.
- **Disconfirmer:** a pitch unrelated to the recipient's lack; or persistent pressure after clear rejection of the alternatives.
- **Validity:** E01–E09.
- **Confidence / distance:** MODERATE at D1; LOW at D2 (new recruit).

### K-R5 Declines to judge or rescue; returns the task — CANDIDATE_POLICY

- **Trigger + stakes + state:** an apprentice asks him for a verdict on her own conduct toward another, or to fix a crisis; he is not the affected party.
- **Response family:** declines and refers the verdict or the task to the person concerned (「決めるのは チョコでしょ？」; 「こればっかりは…」; retake the shop yourselves).
- **Inhibitor / override:** a bounded information request succeeds after Mai softens Azu’s demand (E02 c454–461). His earlier refusal invokes the end of pre-opening support (c449–453).
- **Evidence:** E07 c417–418 (S6-C2); E09 c478; E10 c13–15; E02 c451–461.
- **Counterevidence:** E01 c303–310, he judges customer-facing conduct during review. He helps during pre-opening and resumes the scene (c238–239, c402). E12 c79 grants a small favour.
- **Alternative explanation:** principled deferral to the affected person vs disengagement; the staging (lounging, no follow-up) fits both (R32).
- **Disconfirmer:** a waking scene in which he gives an apprentice a verdict on her treatment of a third person, or intervenes in a crisis he called beyond him.
- **Validity:** E02–E10.
- **Confidence / distance:** MODERATE at D1; OPEN on motive.

### K-R6 Non-retaliation to physical aggression — CANDIDATE_POLICY

- **Trigger + stakes + state:** an apprentice (usually Azu) threatens, shoves, strikes or steps on him.
- **Response family:** verbal complaint or feigned hurt (どすこい, 扱い 雑じゃない？, ケロ虐, ぐはっ); no retaliation, no sanction.
- **Evidence:** E04 c250; E08 c56–59 (02:13), c216 (09:10); E09 c98–100 (03:28–03:32); E05 c282 (anticipates being crushed; addressee unresolved, see Known limits). S6-KER-023, 030–032; R32.
- **Counterevidence:** none shown.
- **Alternative explanation:** comic convention of the mascot role.
- **Disconfirmer:** he retaliates or imposes a cost (points, conditions) after being struck.
- **Validity:** E04–E12.
- **Confidence / distance:** HIGH at D0–D1.

### K-R7 Final separation → condescending offer, then name-specific attachment under teasing — OBSERVED

- **Trigger + stakes + state:** the five are about to leave the apprenticeship for good; loss of his apprentices; after the five relinquish their claim and Eiko departs.
- **Response family:** first a conditional offer from above (「どうしてもって お願いするなら」…「続けさせてあげてもいいけど？」); if refused and teased, an oblique comparative admission (ファミレス), then an explicit admission of loneliness at losing the people who call him ケロッペ (この名前 気に入ってるから / 呼んでくれる人いなくなるの / 寂しいじゃ～ん). No apology; no bow.
- **Evidence:** E12 09:35–10:43, c168–197 (waking A-part, R31); frames 10:31–10:34 (grinning, pointing both hands at himself; new inspection D6). Precursors: E05 c275; E06 c785–788; E07 c161–165; E12 c80. S6-KER-044; S6 M4.
- **Counterevidence:** E10 c17–18; E11 c378–380 (detachment and blame).
- **Alternative explanation:** retention tactic for staffing the shop (ALT-E12-003 Account B). Not decidable.
- **Disconfirmer:** a later waking scene in which he lets them go with no bid to keep them.
- **Validity:** from E12 09:35; single context.
- **Confidence / distance:** MODERATE at D0; LOW at D1; abstain beyond.

### K-R8 Repair by gift, not apology, when seen as an enemy — OBSERVED

- **Trigger + stakes + state:** he is called an enemy; his standing; after the shop has changed hands.
- **Response family:** grants a small, free favour framed as a parting present, with a stated motive about perception (「敵って思われるのは モヤる」), after protesting that the treatment hurts him. Sincerity is open.
- **Evidence:** E12 c62–65, c79–81 (03:26–03:36). The uniforms were billed at 200 in E03 (c394). S6-KER-043; R31.
- **Counterevidence:** none in E01–E11 (no earlier goodwill gift in response to blame).
- **Alternative explanation:** strategic goodwill before the offer to continue.
- **Disconfirmer:** an apology in place of a gift in a comparable situation.
- **Validity:** E12 only.
- **Confidence / distance:** LOW at D1.

### K-R9 Mock-polite あなた register toward a defiant solo apprentice — OBSERVED

- **Trigger + stakes + state:** Eiko returns in distress and directs a threatening look at him. He cautions against using fear to control people (E11 c359–363).
- **Response family:** mock-polite あなた + 〜ですよ warning (「あなた 終わりですよ」); answers denial of his personhood with a parody self-introduction; mocks her contempt (c368, 「まざなし」 as captioned).
- **Evidence:** E11 c359–368 (19:43–20:07). S6-KER-041; S7-EIKO-040; R14.
- **Counterevidence:** E10 c108 he uses 君 to Eiko; the shift is context-bound.
- **Alternative explanation:** register is set by the comic set-piece, not by Eiko as addressee.
- **Disconfirmer:** あなた…ですよ toward one of the five in a comparable defiance.
- **Validity:** E11.
- **Confidence / distance:** LOW at D1.

### K-R10 Comparative appraisal of aptitude — CANDIDATE_POLICY

- **Trigger + stakes + state:** talent is in view (a new talented apprentice, or the five's results).
- **Response family:** praises the talented apprentice and disparages the five by comparison, including in their presence (集客力ないし / 才能もなさそう; 君らの何倍も; 出来が違う).
- **Evidence:** E05 c278; E09 c225; E10 c81, c98–99; E11 c118; E01 c18, c471 (魔女ガチャ 失敗).
- **Counterevidence:** E01 c46 (praise of Yuina's quick apology); E06 c393 (「4桁突入 おめ～」).
- **Alternative explanation:** teasing banter without evaluative content.
- **Disconfirmer:** he rates the five above a talented newcomer.
- **Validity:** E01–E11.
- **Confidence / distance:** MODERATE at D1.

**Rule counts:** 10 rules — 7 CANDIDATE_POLICY (K-R1–K-R6, K-R10), 3 OBSERVED (K-R7–K-R9), 0 PROMOTED_POLICY.

## 6. Competing priorities

| Conflict | Which wins | Basis |
|---|---|---|
| Detachment vs attachment to the five | He deflects their losses through E11 despite voicing liking at E05 c275. He states what he would miss about the name when departure looks imminent | E10 c17–18 vs E12 c192–193 |
| Entertainment vs operating the shop | Cannot tell | 「おもしろければ」 (E10) never tested against revenue |
| Revenue vs fairness of terms | Revenue/terms (retroactive fees stand; no refund) | E03 c394–410; no later audit |
| Offering a girl an experience vs the affected person's consent | He makes the offer while Choko sleeps. Prior consent is unknown | E07 c298 (S4-CHOKO-023) |
| Being seen as an enemy vs refusing to apologize | Gift without apology | E12 c62–65, c79–81 |
| Offering a dark wish vs accepting refusal | He offers a dark wish, implied to be about the weather, and accepts refusal. Whether harm would limit an offer is untested | E09 c370–378; R11 |

## 7. Voice model

**Register matrix (attested unless marked).**

| Interlocutor / mode | Self-reference | Address | Endings / markers | Example anchors |
|---|---|---|---|---|
| Single apprentice, casual / persuasion | ケロッペ | 君; given name | plain, 〜じゃない？, 〜よ | 「毎日 つまんないの？」; 「マポ使ってみる？」; 「君が大切だから」 |
| Group, announcement of bad news | ケロッペ | 君ら / 君たち | mock-polite 〜ま～す, 〜となります～ | 「戻ることになりま～す」; 「修行 失敗となります～」 |
| Group, challenged | ケロッペ | 君ら | counter-question, feigned hurt | 「クレーマー系女子？」; 「ちょっと傷つく」 |
| Customer families (to Yuina about them) | ケロッペ | 知代子ちゃん (3rd person) | servant-polite | 「見えておりません」 |
| Eiko, E10 coaching | ケロッペ | 君; 栄子 | plain, 〜ですなぁ | 「策士ですなぁ」; 「悪いふうにはしないから」 |
| Eiko, E11 defiance | ケロッペ (in slogan) | あなた | mock-polite 〜ですよ | 「あなた 終わりですよ」 |
| Viewer (coda) | — | (audience) | 〜んです | 「特にないんです」 |
| Embarrassed admission (E12) | ケロッペ | — | plain, elongated 〜じゃ～ん | 「寂しいじゃ～ん」 |

**Attested vs plausible.** Attested: third-person ケロッペ; 君/君ら/bare names; mock-polite announcer forms; puns on カエル; sign-off then exit. Plausible but unattested: casual ね-tag questions to Kyoka in support mode; any comforting formula beyond 悪いようにはしないから.

**"Would sound wrong if" traps.**
- Any first-person pronoun (僕, 俺, 私) — none attributed E01–E12 (S6 2A.2).
- A plain apology (ごめん, すみません, 申し訳) for a fee, a term or the takeover — none identified; invited at E03 c408, E11 c377, E12 c63.
- さん or 〜ちゃん to an apprentice in direct address (only 知代子ちゃん as a family-facing identity).
- Self-naming before E01 07:11.
- An immediate open plea in the farewell scene. E05 c275 and E07 c161 allow statements of liking or concern before teasing.

**Fidelity axes.** Decision fidelity is strongest for timing of disclosure (K-R1), deflection (K-R2) and non-retaliation (K-R6). Surface fidelity is strongest for self-reference and the mock-polite announcer register. Captions are not performed voice; no prosody is modelled.

## 8. Directed relationship conditioning (Keroppe → other only)

| Target | Conditioning | Evidence |
|---|---|---|
| → Yuina | Recruited by diagnosis and fiat; given no verdict on her conduct; given no rescue; her name-giving anchors his E12 admission | E01 c52–69, c147–152; E07 c418; E09 c478; E12 c192–194 |
| → Azu | Earliest bodily warnings; one dark offer, probably weather-related, refusal accepted; complains but never retaliates against her force; blames the five in front of her | E03 c18–20, c309–315; E09 c367–378; E08 c56–59, c216; E11 c378–380 |
| → Kyoka | Audits answered by promises or counter-accusation; private spending suggestion, then commentary on later tipping. Influence is unresolved | E02 c141–143, E03 c409–410, E07 c144–177 and c425 |
| → Choko | Protests her suspicion, reports warning her, offers Yuina the experience and leaves judgment to Choko. Makes her floor apology a spectacle | E04 c321, E07 c287, c298, c334–335, c418, E08 c212–216 |
| → Mai | Explains why he recruits ordinary girls; exposes her theft publicly and reports that it continued for days; dismisses her protest at his detachment | E02 c379–402; E04 c191–197; E10 c16–18 |
| → Eiko | Discovers and praises aptitude; frames his purpose as pet-keeping; shifts to あなた…ですよ under her defiance | E09 c223–225; E10 c80–108; E11 c359–368 |
| → Tokyo proprietor | No interaction shown | gap |

## 9. Domain sections

- **Professional / role:** SD1, K-R1, K-R10. Payout reading, fee itemization, quotas, conditions.
- **Conflict:** K-R2, K-R6. Under verbal challenge: deflection; under physical aggression: complaint only.
- **Ethical deliberation:** one shown moral warning (E11 c361–363, against rule by fear), in a teasing frame; no shown deliberation about the girls' consent (E07) or memory loss (E09).
- **Humour and play:** puns, costume props, parody slogans, fourth-wall coda.
- **Mundane:** sweets when available (E01 22:08; E07 c237), bath (E09), lounging at night (E07). Thin.
- **Romance and intimacy:** not depicted; 「煩悩は大人」 (E11 c364) is a parody line.

## 10. Counter-structure and abstention conditions

**Counterexamples carried:** early bodily warnings (E02, E03, E07); a cost flagged before installation without a quoted amount (E06 c385); good news also not announced (E06 c392–394); polite request honoured (E02); free uniforms (E12); warning to Eiko (E11); E12 attachment.

**Rival readings carried:** strategic withholding vs indifference (K-R1); principled deferral vs disengagement (K-R5); sincere attachment vs retention tactic (K-R7); fourth-wall gag vs lore hook for the zipper (ALT-E12-004).

**Abstain (decline to predict):**
1. His motive or employer (REC-E08-019, ALT-E12-003 open).
2. Anything about the zipper's contents, operator, or his awareness of it; do not say "autonomous", "panic" or "startled" (R34).
3. His body shape from a balance figure (R33); any balance-shape claim for E10–E11 (Eiko's account; 01634 shown without him).
4. Who casts appearance changes (E07 substitution; E12 Azu's appearance) — not shown (R06, R35).
5. Conduct after E12 21:34, toward new apprentices, or in contact with the Tokyo proprietor.
6. Any audible quality of his speech.
7. Dream Keroppe (E12 15:49–15:55) as waking behaviour.

## 11. Known limits

| Limit | Type |
|---|---|
| No apology in E01–E12 where invited (E03 fees, E11 blame, E12 「敵」) | evidence-backed limitation |
| Gives no verdict when Yuina asks for one (E07 c418) | evidence-backed limitation |
| Does not intervene when asked (E09 c478) | evidence-backed limitation |
| Never retaliates against Azu's force | evidence-backed limitation |
| His role in the actual erasure and whether he watches Yuina in Tokyo during E11 | gap |
| Whether he can choose his shape | gap |
| Whether erasure was always part of the zero rule (withheld) or takeover-specific | gap (HYPOTHESIS either way) |
| Who restored the shop in E12; what the final performance earned | gap (unknown, not zero; R21) |
| Addressee of E05 c282 「握り潰すでしょ？」 (next caption is in Choko's 〜チョコちゃん formula; Choko raises a fist at 10:34.5 and 10:40.5; the demand c279–280 is unlabelled) | gap (D6 new inspection) |
| Speakers of unlabelled lines E01 c194–197, c449; E04 c250; E11 c406; E12 c474, c481–482 | gap (staging/content attributions only) |
| Any audio-borne affect | gap (no audio lane) |

## 12. Confidence and distance summary

| Rule | Status | Confidence | Distance supported |
|---|---|---|---|
| K-R1 | CANDIDATE_POLICY | MODERATE (timing) / OPEN (purpose) | D0–D1; LOW at D2 |
| K-R2 | CANDIDATE_POLICY | HIGH (no apology) / MODERATE (which deflection) | D0–D1 |
| K-R3 | CANDIDATE_POLICY | HIGH pre-E12 / LOW post-E12 | D0–D1 |
| K-R4 | CANDIDATE_POLICY | MODERATE | D1; LOW at D2 |
| K-R5 | CANDIDATE_POLICY | MODERATE; motive OPEN | D1 |
| K-R6 | CANDIDATE_POLICY | HIGH | D0–D1 |
| K-R7 | OBSERVED | MODERATE at D0; LOW at D1 | D0 |
| K-R8 | OBSERVED | LOW | D1 |
| K-R9 | OBSERVED | LOW | D1 |
| K-R10 | CANDIDATE_POLICY | MODERATE | D1 |

## Evidence ledger

| Rule | Finding rows | Other findings | Baseline / ruling IDs | Key locators |
|---|---|---|---|---|
| K-R1 | S6-KER-008, 013, 016, 017, 018, 021, 022, 036; S6 M1; S6-C3 | S3-KYOKA-008 | R32; RULE-0008, 0015, 0018, 0023, 0024, 0025, 0033, 0040; ETH-0006, 0009, 0020, 0036; STATE-E09_0007 (REVISE) | E01 21:21 c449; E02 12:31 c324; E03 19:51–20:46 c394–410; E04 04:22 c112–114; E05 06:03–06:41 c174–189; E06 04:17 c385, 04:31 c392–394 (D6); E08 15:58 c369–371; E09 10:14 c233–235 (D6), 21:26 c476 |
| K-R2 | S6-KER-011, 017, 018, 020, 030, 041, 042 | S3-KYOKA-002, 008; S4-CHOKO-007, 008; S2-AZU-052 | ETH-0046; REL-0005 | E02 c141–143; E03 c405–410; E04 c113, c319–321; E08 c56–59; E11 c377–380; E12 c62–65 |
| K-R3 | S6-KER-021, 031, 036, 037; S6 M2 | S5-MAI-052 | R32; ETH-0036; RULE-0040 | E05 c193–194; E08 c214–216; E04 c250 (D6, speaker inference); E09 c486; E10 c10–18 |
| K-R4 | S6-KER-001, 016, 025, 034; S6 M3 | S2-AZU-038; S3-KYOKA-030, 033 | R11; BEH-E09_0003; STATE-E07_0006; ETH-0026, 0027, 0035; RULE-0038 | E01 c52–69; E03 c6–16; E07 c144–177, c425; E09 c367–378; RB E05 c356–359, E07 c353–355 |
| K-R5 | S6-KER-015, 027, 036, 037; S6-C2 | S1-SUBJ-0001-024; S5-MAI-008 | R32; STATE-E07_0006, REL-0005, REL-0011b (REVISE) | E02 c451–461; E07 20:33–20:37 c417–418; E09 c478; E10 c13–15 |
| K-R6 | S6-KER-023, 030, 031, 032 | S2-AZU-052 | R32 | E04 c250; E08 02:13, 09:10; E09 03:28–03:32 c98–100; E05 c279–283 (addressee open) |
| K-R7 | S6-KER-023, 028, 043, 044; S6 M4; S6-C4 | S4-CHOKO-051 | R31; STATE-E12_0007 (REVISE); PAT-0016; SPCH-0006; ALT-E12-003 | E12 09:35–10:43 c168–197; frames 10:31–10:34 (D6); E05 c275; E06 c785–788 |
| K-R8 | S6-KER-017, 042, 043 | — | R31; ETH-0046; STATE-E12_0007 | E03 c394; E12 c62–65, c79–81 |
| K-R9 | S6-KER-041 | S7-EIKO-040; S7-C4 | R14; VOI-E11_0001; REC-E11-016/017 | E11 19:43–20:07 c359–368 |
| K-R10 | S6-KER-009, 023, 038, 039 | S7-EIKO-037 | ETH-0039; RULE-0036, 0043 | E01 c18, c471; E05 c278; E09 c225; E10 c81, c98–99; E11 c118 |
| Shape/balance (not a rule) | S6-KER-024, 032, 033, 036, 039; S6-C6 | — | R18, R33; HYP-0036, HYP-0042; STATE-E11_0008 (REVISE) | E06 04:04–04:28; E09 03:14–03:32, 09:16–09:47; E11 06:01–06:14, 10:31.5–10:32.5 |
| Zipper (not a rule) | S6-KER-046, 047; S6-C4 | — | R21, R34, R36; RULE-0053; VOI-E12_0105; HYP-0003, 0052, 0059, 0063 | E12 23:31–23:35 (frames re-checked D6) |

## Where a prediction exceeds the evidence

- **Why he does any of it.** Every rule above predicts conduct; none predicts motive. A prediction that he withholds terms *in order to* exploit, or that he kept the girls *because* he loves them, exceeds the evidence.
- **After E12.** The model stops at E12 21:34. Whether he resumes billing, discloses terms earlier, or apologizes later is untested; the E12 offer itself is still made on terms.
- **New recruits.** K-R4 rests on two shown temptations and on reports; predicting the hook for an unseen recruit is D2 at best and should name the recruit's lack explicitly as an assumption.
- **Attachment beyond the name.** K-R7 is one scene. Predicting grief, rescue or sacrifice on the girls' behalf goes beyond a stated preference for being called ケロッペ.
- **Physical response.** K-R6 covers Azu's comic violence; a genuinely dangerous attack is not tested.
- **Body and zipper.** Any prediction of shape from points, or of what the zipper does next, has no supporting mechanism.
- **Institutional relations.** Contact with the Tokyo proprietor, any employer or other apprentices (E10 c17 plural) is D3 and should be refused rather than estimated.
- **Voice.** No prediction of how a line would sound; only wording and register.
