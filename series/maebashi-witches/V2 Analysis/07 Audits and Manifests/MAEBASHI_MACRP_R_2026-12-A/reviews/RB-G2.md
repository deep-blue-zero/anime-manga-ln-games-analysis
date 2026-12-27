---
title: 'RB-G2 Adversarial review'
series: MAEBASHI
artifact_type: macrp_review_record
generation: V2
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
mutable_in_place: true
run_id: MAEBASHI-MACRP-R-2026-12-A
---

> Returned review of the December 10 text before corrections. [Editorial decisions](../REVIEW_DECISIONS.md) supersede conflicting assessments. Private work paths are abbreviated.

# RB-G2 — Adversarial review, group G2 (Azu, Rinko)

Run MAEBASHI-MACRP-R-2026-12-A · role RB (Reviewer B, adversarial, workstream 12) · 2026-12-09 (dispatch date)

## Receipt

- **Role ID:** RB-G2. I ran in a fresh, separate context. I did not edit or write any draft. I wrote only to this file and to `frames\RB-G2\`.
- **Packet files read, in full:** `packets\PACKET_00_COMMON.md`, `packets\PACKET_50_REVIEW.md`. The generic method document (§VII failure modes) is not in my packet. I applied the failure modes PACKET_50 lists for RB.
- **Order of reading (independence):**
  1. Source first. I grepped all twelve `joined\E##_compact.txt` files for the subjects' names and address terms (`アズ|あず|凛子|りんこ|リンコ|梓|三葉`; 226 hits). I then read the caption joins **before opening any draft** for: E02 (whole episode), E03 (whole episode), E09 00:00–01:25 and 10:47–21:59, E10 (whole episode), E11 05:59–22:06, and E12 00:00–23:31.
  2. Drafts, read in full: the Azu monograph, the Azu model, the Rinko monograph and the Rinko model.
  3. `reconciliation\PRINCIPAL_RULINGS.md`, read in full after the drafts.
  4. `findings\S2_FINDINGS.md`, by targeted grep only (rows S2-AZU-014, 019, 028, 034, 036, 042, 043, 046, 048, 053, 055 and the verification notes). I did not read it in full.
  5. Source again, after the drafts, to test the drafts' claims. Caption joins: E01 15:10–22:08; E04 11:40–15:33; E05 04:02–05:59, 06:41–06:58 and 16:25–16:35; E06 03:46–04:27 and 08:27–16:37; E07 00:01–04:36 and 08:46–11:00; E08 00:00–07:17 and 13:45–16:58. One TSV check: E10 c253–257. One grep: `心配` in E08.
- **Frames inspected.** All were extracted after I read the drafts; all are under `frames\RB-G2\`. Each was decoded with CUDA by `scripts\grab_frames.py`, except the contact sheet, which I made with ffmpeg `-hwaccel cuda`:
  - E01 15:37–15:57 (2 s) and 16:49–16:53 (2 s).
  - E02 18:00–18:06 (1 s), 18:54–18:57 (1 s) and 23:27–23:31 (2 s).
  - E03 09:16–09:22 (2 s), 10:48–10:58 (2 s), 15:16–15:32 (2 s) and 15:34–15:48 (3.5 s); a contact sheet of 13:38–14:58 at one frame per 4 s.
  - E07 09:08–09:29 (3 s) and 10:30–10:36 (2 s).
  - E08 03:04–03:06 (1 s) and 03:37–03:43 (1.5 s).
  - E09 21:03–21:15 (2 s).
  - E10 00:59–01:13 (2 s), 08:44–08:50 (3 s), 10:22–10:26 (2 s) and 10:54–10:56 (1 s).
  - E11 06:30–06:36 (2 s), 12:26–12:52 (6.5 s) and 18:14–18:30 (1–2 s).
- **Not read:** the baseline ledgers and the episode readings in the title root, which is why no source-before-baseline order arises for them. I also did not read `drafts\changes\`, `drafts\studies\`, the other subjects' drafts, `principal-checks.md` or the S2 file in full.
- **Instructions loaded by my runtime:** the user's global CLAUDE.md (decode video on the GPU with `-hwaccel cuda`; at most 2–3 parallel ffmpeg jobs), which I followed. Also `AGENTS.md` and `Audiovisual Analysis tooling\AGENTS.md` (workspace routing), which have no bearing on this review.
- **Latent knowledge:** I knew only that *Maebashi Witches* is a recent TV anime. I recalled no plot, character or scene detail beyond the packet. No recalled detail entered these findings.
- **Model identity:** the runtime reports itself as claude-opus-5-5.
- **Context:** my context was not compacted.
- **Forbidden material:** I did not open, list or search `sealed-probes\`. My one listing of the working-plane root excluded `sealed-probes` and `reviews`. I did not read anything under `reviews\`.
- **Audio:** none. I make no claim about who is audibly speaking. Where I assign a speaker, the basis is an AT-X label, the caption sense, or a visible open mouth (stated each time as staging inference).

## Scope

- **What I challenged:** the four G2 drafts. I tested central mechanisms, state claims and relationship claims against uncited source in all twelve caption joins and in bounded frames.
- **What this is not:** it is not a fidelity audit (that is RA's job). I did not re-verify every locator the drafts cite.
- **Spot checks that passed are recorded only where they bear on a challenge.** In particular:
  - E03 10:50–10:58: the boutique flashback is Azu's. The heart earrings match.
  - E02 c468: `うん まあ…` is plausibly Azu's; her mouth is open at 18:54–18:55.
  - E01 c353, c357 and c380 are Azu's by staging.
  - E03 09:18: the manager chat is visible on screen (`オファー受けていい？`).
  - E03 13:38–14:58: no frame in the sample shows Azu's fuller body inside the song stage.

## Challenge table

Severity: `DECISIVE` means the draft's own stated disconfirmer is met, or a central rule is falsified as written. `MATERIAL` means a rule, state or relationship claim must change. `MINOR` means a wording change or an omission that changes no rule.

| # | Sev. | Affected artifact and claim | Evidence (clock, cue, frames) | Challenge | Minimal correction |
|---|---|---|---|---|---|
| C01 | DECISIVE | Azu model SD3 ("Refuses to name care"); AZU-R06, whose disconfirmer is "a plain, unhedged affectionate statement in an ordinary, low-stakes setting". Azu monograph, E08 "Mocking care" and "Her manner does not change". | **E08 02:44–03:09, c72–79.** Choko has announced she is staying away. Someone asks whether Azu's concern is about points (`マポの話？`). Azu corrects them: `普通に心配強っだけどさ` (c78). Frame 03:05 shows Azu with her mouth open; Yuina answers `アズちゃんのデレ`. **03:42, c92:** to the feverish Yuina, `んなのやっとくから` (frame 03:43: Azu at Yuina's feet, hand on her leg; Yuina again says `デレ`). | In an ordinary shop scene Azu names her worry about Choko outright, and corrects a points-based reading of her motive. That meets R06's own disconfirmer. The monograph also misplaces the line: it quotes `心配強っ` as part of the Yuina-fever texting at 05:34, two minutes later, aimed at a different person. | Restate SD3 and R06: she names concern rarely, in her verdict idiom (`心配強っ`), typically about an absent friend or to correct a reading of her motive; she never names friendship. Re-locate the line to E08 03:04 (c78) and its target to Choko. Add c92 as plain practical care. Change "Her manner does not change" to "her harshness persists (R26) alongside occasional plain statements of concern". |
| C02 | MATERIAL | Azu model §8 "Azu → Choko. Insufficient evidence. Abstain"; abstention item 6. Monograph: "thinly evidenced". | E06 c631 and c636: she lists Choko's lateness and cheek (📱アズ). E06 c664–666: she offers to buy Choko's birthday present (`アズは…プレゼント買うけど`). E07 c228–230: she notices that Choko still looks awkward with Kyoka (c228 labelled アズ; c230 unlabelled, probably hers). E08 c78: C01. | Four uncited passages give a usable directed profile: critical inventory, a practical gift role, perception of Choko's discomfort, and stated worry. Blanket abstention is over-hedging. | Replace the abstention with "Azu → Choko: blunt critique; practical contribution (the birthday present); notices her discomfort; states worry when she is absent (E06–E08)". Status OBSERVED, LOW–MODERATE. |
| C03 | MATERIAL | Azu → Mai (model §8 and monograph summary: "shielding; open defence; shared cosmetics"); AZU-R09. | **E05 04:16–04:24, c118–124:** Azu holds Mai to account for the points spent on Yua (`あの女の使い込み`, `残り１`), and Mai apologizes. **c128–129:** Choko reminds Azu that the day before she said she would not speak ill of Mai's friend in front of her; Azu breaks off. **c154–155:** `情報 小出しにすんのやめて`, `構ってちゃん？` to Mai. **E06 c619:** `マポドロしないで` (📱アズ). | This is relationship globalisation. The drafts' Azu → Mai is uniformly protective. One day after the E04 freeze, Azu disparages Yua in front of Mai and presses her over shared resources. That is a counterexample to R09's durability, and it never appears. | Add an accountability strand to Azu → Mai (E05 c118–155; E06 c619). Add E05 c128–129 to R09's counterevidence: the shielding resolve lapsed within a day when shared points were at stake. Competing priorities: shared resources vs shielding Mai — resources won (E05). |
| C04 | MATERIAL | Azu → Kyoka (model §8 "Verdicts on looks… predict no contest"; monograph "verdicts… rarely argument"); operational profile "When a friend is hurt…". | **E08 14:31, c334:** AT-X labels アズ: `アズが凸ろうか？`, an offer to confront Kyoka's harasser. **E08 c330:** offers Kyoka the memory transfer so she need not explain (speaker inferred Azu, DEP-D8-2). | Protective, openly announced action toward Kyoka is omitted. The profile's "protective action that is not announced to the friend (E04)" is too narrow. | Add E08 c330 and c334 to Azu → Kyoka and to the friend-hurt profile line ("an offer to confront the offender, said in front of the friend"). |
| C05 | MATERIAL | Monograph Identity: "She is not attending school" (present tense). Model §11: "evidence-backed: she is not attending (RB Keroppe, not denied)". Abstention item 2. | E03 00:23–00:26 (c6–7): Keroppe's question is set at recruitment, inside a **recollection**. **E06 16:32, c685** (📱アズ): `宿題やんないと`, homework during term. **E09 11:20–11:34** (S2-AZU-036): she is in her class's group chat. E02 23:29 [coda]: by the monograph's own description she is "in her uniform" at home. | This is state collapse: a pre-E01, recollected state is carried as a stable present fact. Later source is at least compatible with enrolment, and possibly attendance. | Write "was not attending school at recruitment (RB, recollection); current attendance UNRESOLVED (E06 homework; E09 class chat)". Reclassify the §11 limit from "evidence-backed" to "gap". |
| C06 | MATERIAL | Monograph E10: "This is a choice to be seen… It is not a forced loss of form." Model ST7: "Body disclosed by her own act", valid_from E10 08:43. | **E09 21:09:** after the shop is lost the five land in Yuina's room. Azu sits on Yuina's bed, in plain view behind the others. **21:11:** she pulls the quilt over herself. **E10 01:03–01:07:** the four stand around the mound (Azu's earring and face partly visible); Choko's `アズアズ？` is answered by `こっち 見ないで`. | Revelation is treated as choice. The loss of form was forced, and the four were present at it. What Azu chose at 08:43 was to stop hiding and to state her goal. | Split ST7: "exposed involuntarily, hides (E09 21:09 – E10 08:43)" and "emerges and states her goal by choice (E10 08:43)". Rewrite the monograph sentence to: "The loss of form was forced; coming out from under the quilt, in answer to Yuina's own exposure, was her choice." |
| C07 | MATERIAL | AZU-R05 ("A verbal apology comes only under a condition set by others…"); ST2 ("Apology made under a condition"); monograph "only under a condition" and "the order is: imposed condition…". | **E03 07:41–07:46, c170–174:** Yuina's condition is cut off by her own `はい 決まり`; Azu said only `それは…`. Its premise was that the others would bring Rinko. **c206–208:** Rinko returns alone while the four are out. **c272:** Azu herself offers the performance (`あなたの心のお花 咲かせたい`). | The rival reading is omitted: the apology was **self-initiated**. Azu never accepted the condition, and the event it named never happened. The four were absent from the conversation that led to the song. Calling the apology "conditioned" credits a premise that did not occur. | R05: drop "under a condition set by others". Keep "after a staged occasion she herself proposed". ST2: "apology after a recital she proposed; a prior condition was proposed by Yuina, not accepted, and not fulfilled". Monograph: rewrite the order sentence to match. |
| C08 | MATERIAL | AZU-R04 trigger and alternative explanation ("…she would have misread [Keroppe's phrase] for anyone"); monograph "The insult (E02)" begins with Keroppe's report. | **E02 17:34, c435:** `アズ 帰る`; she was leaving. **17:51–18:05:** Rinko enters. Frame 18:03: Azu, arms crossed, eyes Rinko. Frame 18:05: eyes shut, head turned; the caption has `んっ…フン` (c445; Azu by staging, INF). **c454:** `いいから教えて！` is Azu's by staging (principal position, DEP-D5-1). | The contempt is visible on first sight of Rinko's body, before Keroppe says `プラスサイズモデル` or `今の自分に悩んでる`. Azu is also the one who demands information about her. Both are omitted, and both cut against the "ambiguous phrase" alternative. | Add c435, c445 (staging) and c454 (principal position) to the monograph's E02 sequence and to R04's evidence. In R04, note that the alternative is further weakened because the reaction precedes the phrase. |
| C09 | MATERIAL | AZU-R03 ("A stranger gets the verdict only"; disconfirmer "She offers an unsolicited fix to a stranger"). | **E03 10:11–10:14, c215–216:** to Rinko, a customer she has met once, `魔法でスリムになれますよ`. **c272:** she offers the song. | R03's disconfirmer is met by Azu's own conduct toward a stranger. The slimming pitch is an unsolicited fix, misdirected but a fix. | Narrow R03 to the taste domain: clothes, make-up and plans for her own people. Or record E03 c215 and c272 as fixes offered to a customer in service mode, and keep the stranger clause only for peers' detractors (Yua). |
| C10 | MATERIAL | AZU-R08 trigger "An easy shortcut is offered **that would hurt others**"; monograph operational profile "…that would harm others". | Ruling R11 rejects "would spoil the fireworks for everyone" and requires "a dark wish, implied to be about the weather". The monograph's own E09 text says the harm to others "is not said". | The model and profile reintroduce the rejected inference into the trigger, so the ruling is not applied. | Trigger: "an easy shortcut, offered by Keroppe and implied to concern the weather". Keep "self-regard" as her stated reason (c378). Remove "would hurt others" from both artifacts. |
| C11 | MATERIAL | AZU-R10 alternative explanation ("weakened by … c337 (fear stated)"); model §3 relies on it in part. | **E11 18:21–18:27, c337** (`…怖かった`): frame 18:22 shows **Choko** crying with her mouth open. c338 `完全に詰んだと思ったし`: frame 18:28 shows **Mai** crying. Azu's affect is frames 18:15–18:17: Azu weeps with her mouth open on c335 while holding Yuina. | This is a speaker misattribution. "Fear stated" is Choko's line, not Azu's. | Remove c337 from R10. Cite instead E11 18:15–18:17 (Azu crying through c335) and the embrace (18:18–18:20) as the evidence against "comic convention". |
| C12 | MATERIAL | RIN-R01 "Listener-calibrated candour", Counterevidence "None"; RIN-R01 alternative "fatigue or timing". | **E02 21:16–21:35 (c514–521):** the same listener, Azu, insults her face to face; no reply from Rinko is captioned. **E03 09:45, c208:** on finding Azu alone, `まあ そのほうがいいかも`. | The same person drew silence on day 1 and candour on day 2. So the variable is not the listener's type. Rinko herself names the condition she prefers: privacy. That rival is stronger than fatigue and goes unstated. | Counterevidence: E02 c514–521 (same listener, silence). Alternative: "privacy and a night's reflection (c208, c224) rather than listener type". Keep OBSERVED, LOW at D1. |
| C13 | MATERIAL | Rinko monograph "What changed her answer: the source never settles it"; "Why she returned: lost, preoccupied, or flyers"; RIN-R03 "Cause not shown". | **E03 19:27–19:32, c383:** the register shows `４００もたまってる`. Points are the reward for a granted wish (E02 04:11–04:16, c125–127). Entry rule: Keroppe says the shutter lights only for a real wish (E07 c24–25), and the entrance appears to those who want a wish granted (E10 c250–251). | The in-world ledger and the entry rule are omitted. The series itself marks her wish as granted after the recital, and gives its own mechanism for her finding the shop. Abstaining with "never settles" goes further than the evidence warrants. | Add c383 (and c125–127) and the entry rule. Write: "the shop's ledger counts a wish granted after the recital; what the wish was is unstated; that the refusal is its outcome is ANALYTICAL_INFERENCE from the series' formula". |
| C14 | MATERIAL | Rinko monograph Orientation: "The apprentices decide that her body is her wish." | Only Azu voices the slimming reading (E02 c519–520; E03 c215–218). Mai's proposal (c465–467) and Mai's pitch (c473–475) name no content. Keroppe's phrase is `今の自分に悩んでる` (c464). | This globalises Azu's misreading to the five. | "Azu decides that her body is her wish." |
| C15 | MINOR | Azu monograph E02: "Nothing in the captions says how Azu leaves." | E03 03:13–03:21, c81–85: Yuina demands Azu's apology and asks Keroppe to open Azu's door; Keroppe refuses on privacy grounds (`アズのドア`). | She left through her own door, and Yuina's first attempt to make her apologize is omitted. | Add one line from c81–85. |
| C16 | MINOR | Monograph "Afterwards … In E10 the four bring the insult back unprompted". | E07 04:00–04:05, c107–108: Yuina calls Azu's customer a `大惨事`; Azu answers `古傷エグんなし`. | An earlier recall exists, and Azu's own word for the incident is an "old wound". | Add E07 c107–108 before E10. |
| C17 | MINOR | Model rival reading "E11 `加工 強っ`: her own image or a stranger's"; monograph uncertainty item. | Frame E11 06:32: the printed photo is the slim Azu in a purple yukata (the E09 indoor festival; cf. the group photo at 18:30). | The rival reading can be resolved: under erasure she judges her own shop-form photo to be "heavily edited". | Resolve it as her own transformed image (DB, frame). Keep the class-chat exit baseline-attributed. |
| C18 | MINOR | Monograph E11 "Relief … comes out as complaint". | Frames 18:15–18:17 show Azu weeping, holding Yuina; 18:18–18:20 show the embrace and the group hug. | Visible tears and an embrace accompany the complaint and are omitted from the monograph (the model's §3 has them). | Add "weeping, she holds Yuina (18:15–18:20)". |
| C19 | MINOR | Rinko model SD2 "Separates who did harm from who apologizes", listed as a stable disposition. | c87 and c105 belong to one scene (E03 03:24–04:52). | One context is presented as a stable disposition. RIN-R02 already carries it as OBSERVED. | Move SD2 out of §1, or mark it "single context". |
| C20 | MINOR | Rinko monograph "Rinko asks questions before making any charge"; RIN-R04 "asks before she judges". | c221–222: `私が気に入らない？` and `…怠慢女だと思ってる？`. | These questions carry charges. A rival reading is confrontation in question form. | "She puts her charges as questions". Keep "no lecture". |

**Counts:** DECISIVE 1 · MATERIAL 13 · MINOR 6. Total 20.

## Strongest rival reading per central mechanism

- **R01/R02 exposure and trust tiers.** The E12 condition (`店にいるときのアズの格好`) may be **role continuity**: meeting Eiko inside the shop as the shop apprentice she was, rather than concealment from outsiders. The drafts' Eiko-specific alternative does not cover this. It cannot be separated with one instance.
- **R04 projection.** The source supports **first-sight aversion to the body itself** (C08), not misreading of Keroppe's words.
- **R05 repair.** The apology was **self-initiated, postponed until she had something to offer**, rather than conditioned by others (C07).
- **R06/SD3 care as complaint.** **Register habit, with plain concern surfacing when the person is absent** (C01). The drafts' "no added meaning" alternative is weaker than this.
- **R07 advantage resentment.** **Kinship aversion**, `同族嫌悪` (E04 c343–344), is already listed. It is the strongest rival and remains unseparated.
- **RIN-R01 calibrated candour.** **Privacy** (C12).
- **RIN-R03 refusal.** **The granted wish, per the series' ledger** (C13), rather than an unexplained change.

## Required corrections, ranked by consequence

1. C01. Restate SD3 and R06 (E08 c78 meets R06's disconfirmer); re-locate `心配強っ` to Choko, E08 03:04.
2. C06. Split ST7: forced exposure at E09 21:09, chosen emergence at E10 08:43; fix the monograph sentence "not a forced loss of form".
3. C07. Remove "under a condition set by others" from R05, ST2 and the monograph (Rinko came alone; condition never accepted; c272 self-offered).
4. C05. Change "not attending school" to recruitment-time only, current status UNRESOLVED (E06 c685; E09 class chat).
5. C08. Add first-sight contempt (E02 c445, frames 18:03–18:05) and Azu's demand (c454) to the E02 sequence and to R04.
6. C11. Remove c337 (Choko's line) from R10; cite Azu's crying at 18:15–18:17.
7. C10. Remove "that would hurt others" from R08 and the profile (R11 not applied).
8. C03. Add Azu's accountability toward Mai (E05 c118–155; E06 c619) and R09's lapse within a day.
9. C09. Narrow R03, or record E03 c215 and c272 as fixes offered to a stranger.
10. C13. Rinko: add the 400-point ledger (c383) and the shop's entry rule; replace "never settles".
11. C12. Rinko RIN-R01: add E02 counterevidence and the privacy rival (c208).
12. C14. Rinko Orientation: "Azu decides", not "the apprentices decide".
13. C02. Replace the Azu → Choko abstention with an OBSERVED profile (E06 c631–666; E07 c228–230; E08 c78).
14. C04. Add the protective offers to Kyoka (E08 c330, c334).
15. C15–C20. The minor additions and wording changes in the table.

## Strongest positive finding

The Azu drafts **refuse the most tempting false arc in the source**, and the source bears them out. E12's 「どっちのアズもアズ」 (c236–237) looks like the closing line of a self-acceptance arc. The drafts quarantine it as Yuina's dream. I confirmed the dream frame independently: the line falls between c209 and c342, and waking comes at 17:00.19 (`夢？`). In its place they anchor development in waking evidence:

- the E11 Tokyo trip in her fuller body (c281–282). My frame 18:20 shows the five in a group hug outdoors; the hooded figure in a beanie is consistent with Azu covering up, though that identification is my inference;
- the E12 waking condition (c37–40), which keeps the four apart from outsiders.

A sceptic would also not expect the drafts to have corrected the E03 apology order on their own: the four apologized first (04:13–04:25), and Azu's apology comes only after the song (frame 15:22 shows Azu speaking in stage costume). Nor would a sceptic expect them to have kept the size-nine boutique flashback with Azu rather than Rinko, which my frames E03 10:50–10:58 confirm (matching heart earrings).
