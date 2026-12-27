---
title: 'RB-G4 Adversarial review'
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

# RB-G4 adversarial review: Choko, Choko's mother, Choko's grandmother, Yayoi, Tsubaki

Run MAEBASHI-MACRP-R-2026-12-A. Role RB (Reviewer B, adversarial, workstream 12), role ID RB-G4. Date: 2026-12-09 (local clock). Output of a detached, packet-only participant. I did not write, and did not edit, any draft.

## 1. Receipt

- **Role and context.** RB-G4. I ran in a fresh, separate context, dispatched by the principal's session. My context was not compacted.
- **Packet files read (in full, first).** `packets/PACKET_00_COMMON.md`, `packets/PACKET_50_REVIEW.md`.
- **Order followed (independence).** Source first. I read the caption joins before opening any draft. I then read the ten G4 drafts. After that I searched (grep, not a full read) `findings/S4_FINDINGS.md` and read `reconciliation/PRINCIPAL_RULINGS.md` in full. Finally I extracted frames to test specific draft claims. I did not open any baseline file (V2 ledgers, episode readings, correction record, qualification) or any title-root material. I did not read `drafts/changes/` (I saw only the file names in a directory listing) or `drafts/studies/`.
- **Caption reading (WebRip clocks, `joined/E##_compact.txt`).**
  - E07: the whole file (00:01–23:24).
  - E08: 02:25–23:18.
  - E06: 01:04–03:00; 06:57–09:27; 11:27–14:57; 17:11–23:32.
  - E09: 00:58–03:15; 04:12–04:44; 14:10–14:15; 16:41–17:04.
  - E10: 14:41–17:35; 19:44–20:31.
  - E11: 10:44–14:54; 16:06–16:41; 18:04–19:44.
  - E12: 00:04–01:38; 10:20–17:47.
  - E01: 03:54–05:50. E02: 09:11–09:52. E04: 00:52–02:53, 03:58–04:17, 12:47–13:16. E05: 06:33–07:52.
  - **Uncited-source search across all twelve joins:** チョコ, 知代子, 泰造, タイちゃん, 弥生, 椿, ねぇね, 巻き戻, 遡, あくび, 看護師, 夜勤, リハビリ; Choko-labelled lines containing うち.
- **Frames extracted** with `scripts/grab_frames.py` (GPU decode) into `frames/RB-G4/`, plus contact sheets made with `scripts/sheet.py`:
  - E08 04:44–05:26 (2 s); 04:59–05:04 (1 s); 05:07–05:25.5 (0.5 s); 08:55–09:12 (1 s).
  - E07 00:42–00:47 (1 s); 01:01.5–01:07.5 (1 s); 01:07–01:13 (0.5 s); 10:44–11:02 (2 s); 12:00–12:56 (2 s); 17:05–17:20 (1 s); 20:40–20:54 (1 s).
- **Drafts read.** All ten G4 drafts in `drafts/monographs/` and `drafts/models/` (MAEBASHI_CHOKO_*, MAEBASHI_CHOKO_MOTHER_*, MAEBASHI_CHOKO_GRANDMOTHER_*, MAEBASHI_YAYOI_*, MAEBASHI_TSUBAKI_*). I read them after the caption pass and before any frame extraction.
- **Auto-loaded instructions I noticed.**
  - A user-level CLAUDE.md: decode video on the GPU, batch frame extraction, no more than 2–3 parallel ffmpeg jobs. I followed it.
  - The project AGENTS.md: route AV work to the unified workspace.
  - The workspace AGENTS.md: a toolkit and layout note.
  - None of these bears on the content of this review.
- **Latent knowledge.** I did not recognize *Maebashi Witches* beyond what the packet and the source supplied. No recalled detail entered the findings; every claim below is located in the captions or in frames.
- **Model identity.** The runtime declared it as Claude Opus 5.5. I did not verify this independently.
- **Material I was told not to read.** A listing of the working-plane root showed the directory name `sealed-probes`. I never opened, listed or searched it. A listing of `frames/` showed other roles' folder names, and I opened none of them. I did not read `reviews/`.
- **Not available to me.** The "generic method §VII" failure-mode list is not in my packet. I applied the failure modes that PACKET_50 names: rival readings, uncited counterexamples, omitted evidence, state collapse, revelation versus change, caricature, over-hedging, unjustified certainty and relationship globalisation.
- **No audio lane.** None of the claims below concerns audible voice. Every speaker attribution is either a caption witness (AT-X label) or a frame-based observation of mouth movement, and it is labelled as one.

## 2. Scope statement

This is an adversarial challenge, not a fidelity audit. I tested the central mechanisms and the most consequential claims of the five subjects against uncited source across E01–E12. I attacked the decisive scenes:

- E06 coda through E07 05:05;
- E07 10:44–12:56;
- the E07 home sequence;
- E08 04:44–05:26 and 08:55–13:20;
- the E08 siblings' wish;
- E10 15:31–16:42;
- E11 11:53–12:04;
- the E12 dream boundary.

I did not check every locator in the drafts, and I did not check the E08 song stage, E10 15:46–15:50, E11 11:53–12:03 or E08 12:46–13:07 visually. Nor did I check the drafts' cast-card claims or the E07 memorial staging. Findings marked "frame-based" rest on my 0.5–2 s sampling and should be confirmed by Reviewer A at finer resolution. Nothing here implies exhaustive verification.

## 3. Challenge table

Severity: `DECISIVE` = it changes a central mechanism, a limiting example or a binding ruling's application; `MATERIAL` = it changes a rule, a relationship or a portrait claim that a reader would act on; `MINOR` = a local bound or inconsistency.

| # | Sev. | Artifact / rule or claim | Evidence (cue / clock) | Challenge | Minimal correction |
|---|---|---|---|---|---|
| C1 | DECISIVE | Choko monograph ll. 24, 58, 104, 123, 150; model §6 "Honesty vs face"; R2 timeline; R5 ("hours after"); Tsubaki monograph ll. 42, 57 | E06 coda runs straight into E07 c1–c128, the same evening (c85 `誕生日の続き`). E07 c226–231: Kyoka cheerful `次の日から`; Choko `ずっと 気まずそう`; `この何日か`. The cake is still in the fridge (c234). Board `七夕まつりまで あと5日` (12:18, frame). E08 c73–74 `しばらく`; Azu's two fever readings on different days (c81, c141); Choko returns on festival day (08:55 `チョコきたー`). | **Chronology is compressed and wrong in three places.** (a) The denial is the same evening, not "the next day". (b) The walk and the day-service sighting come several days later, not "later that day", "the same afternoon" or "hours after". (c) The E08 accountability comes after the collapse, the disclosure to Yuina, a multi-day absence and help-seeking at school, not "a day later" or "the next day". This removes the temporal contrast R5 relies on and misstates R2's delay. | Re-date every instance: denial = same evening; walk = several days after the party (`この何日か`); apology = on her return on festival day, after an absence of several days. Restate R2's "delayed accountability" as conditional on the collapse, the E07 disclosure and the school help, not on an overnight interval. |
| C2 | DECISIVE | Choko model §8 "Choko → Azu, Mai" / "Choko → Kyoka: her only formal apology"; R2 evidence; §6 honesty row; monograph E08 section and Relationships ("Kyoka also receives her only formal apology") | E08 08:56–09:03, c212–216: Choko kneels in a dogeza with `ごめんなさい`, `迷惑たくさんかけました` (frames 08:56–09:03: yellow uniform, white beret, kneeling, Kyoka on the dais at 08:59). Keroppe mocks it (c214–215). The others refuse the apology (`土下座とかいいから`, `謝ること 何もないじゃん`, `戻ってきてくれて よかった`, c218–221). Ruling DEP-D8-1 is principal-verified. | **A principal-verified ruling about Choko's own conduct is absent from all of Choko's drafts.** Her first accountability act is a bodily, formal apology to the whole group, Kyoka included. The group refuses it before she apologizes to Kyoka individually (c253). This changes the error rule's endpoint (group first, then the person she resented) and contradicts "only formal apology". It is also the strongest waking evidence of how the group answers her contrition. | Add E08 08:56–09:03 (c212–221) to R2 and to the monograph. Order: dogeza to the group → refused → thanks Yuina (c228) → disclosure → `まず キョウカリオン。ごめんなさい` (c253). Change "only formal apology" to "first individual apology". Record the group's refusal as a relationship fact (the group → Choko). |
| C3 | MATERIAL | Choko monograph E07 ("Kyoka seats Tsubaki anyway"; "Kyoka seats customers… E07 01:02–01:10", used against "leader"); Tsubaki monograph ("Kyoka invites her to sit"); Tsubaki model (Kyoka → Tsubaki "seats her"); S4-TSUBAKI-008 as carried | E07 c27 (01:07.42) AT-X labels only `（キョウカ）んっ…`. `でも わかった` and `じゃあ いったん そこに座ろうか` (c27–28) are unlabelled. Frames: at 01:07 Kyoka is stern and silent. At 01:08.0–01:08.5 Choko's mouth is open, eyes closed. At 01:09.5–01:11 Choko turns smiling to Tsubaki, mouth open, her arm around her. Tsubaki answers `はいはい`. | **The person who seats Tsubaki is, on frames, Choko, not Kyoka** (frame-based attribution; inference from staging). After Kyoka's wordless stern look, Choko concedes and herself invites the customer to sit. This is the real counterexample to R2, and it also weakens the use of this passage to show that "Kyoka sets the agenda". | Re-attribute c27–28 to Choko as frame-based (PROBABLE), pending Reviewer A. Use c27–28, not c13–17, as R2's "exception". In the Tsubaki drafts, credit the seating to Choko (probable) and say that Kyoka's part is a stern `んっ…`. Drop E07 01:02–01:10 from the anti-"leader" evidence. |
| C4 | MATERIAL | Choko model R2 "Exception: calm redirection (c13–17)"; §6 "Kindness… won minutes later"; monograph "The limiting example" ("Within minutes she redirects the same woman calmly"); Capabilities ("can redirect an elder calmly, yet she insulted one") | Ruling R05: Choko approached to steer Tsubaki out, not to help. Kyoka lists `店から追い出そうとしたり` among the misconduct (c90). Frames 00:42–00:46 show Choko with an arm around Tsubaki, guiding her. | **The drafts contradict the ruling they cite.** The E07 section applies R05 (removal), but the model and the limiting example reuse c13–17 as kindness winning. The gentle manner is the means of removal, not a counterexample to hostility. | Recast c13–17 as "hostile goal, gentle means" (R05). Move the genuine counterexample to c27–28 (C3). In the limiting example, replace "redirects the same woman calmly" with "after being checked by Kyoka, seats her and is kind to her (c27–28)". |
| C5 | MATERIAL | Choko R5 trigger and "stated hours after she resented Kyoka's managed celebration"; voice model address switch | E07 09:13–09:54: the peers note Kyoka's odd cheer for days (`ご機嫌よすぎ`, `スキップ`, `鼻歌`). The frame at 12:10 shows a Mogutan notification on Kyoka's phone. Mai: Choko has not said `キョウカリオーン` for days (c231). Choko's line: `変に ニコニコして気を遣われるの` (c274). | **Strongest rival reading, which the drafts omit.** The "smiling and tiptoeing" Choko objects to is most plausibly Kyoka's anomalous cheer over the preceding days. To Choko it looks like managed niceness after the rupture; it is in fact Mogutan-driven. On this reading the trigger is the rupture's aftermath, not the c117 celebration. Mai's c231 report is also omitted from the address model: Choko withholds キョウカリオン during the rupture. That is evidence of address withdrawal under conflict. | Add the rival trigger to R5, with the alternative weighed. Add c231 to the voice model ("キョウカリオン withheld for several days during the rupture, reported by Mai"). Delete "hours after". |
| C6 | MATERIAL | Choko R6 (resources include "MAPO"); "The one personal request in the record"; "She asks before she takes"; Capabilities ("She can rewind time") | Ruling R07: the −70 register drop belongs to Yuina's E07 time rewind (frames 20:42–20:50 show the hourglass register beside the rewind). Rewinding is offered to all apprentices (E02 c13, c20; E07 c311 `魔法を使えば 時間を遡れる`). Keroppe names Choko's routine rewinds (c296, c309–316). | **Unaddressed rival reading.** If a rewind costs shared points, as Yuina's did, then Choko's daily rewinds for the household may have drawn on the group's shared MAPO, without asking. She did this while asking permission for a small cake (E06 c721–724) and while Kyoka was policing personal use (E07 c145–146). The source does not show that her rewinds cost points; Keroppe names stamina (c312). The drafts never raise the question, and their "asks before taking" / "one personal request" framing presupposes the answer. Rewinding is also a shop-wide capability, not hers alone. | Add as `UNRESOLVED` under R6 and Interpretive uncertainty: "whether Choko's routine rewinds drew the shared register (R07 shows a rewind cost points for Yuina)". Bound "asks before taking" accordingly. In Capabilities: "uses the shop's rewind magic routinely" rather than an implied personal power. |
| C7 | MATERIAL | Choko R6 "Family-first allocation"; §6 "Family vs self: Family wins" | E08 c276–281: the shop is where she can be `普通`; she rewinds `お店のことと 家のことを` to do both. E08 c419: she loves `チョコの時間`. E07 12:45: collapse. | **Caricature risk / rule that predicts the wrong family.** Her main observed allocation was not family over self. She refused to trade her refuge (shop time) for household time and paid for both with her own stamina until she collapsed. "Family first" predicts that she would drop the shop. She did not, even when depleted. | Reformulate: "keeps both her refuge and the household by self-depletion. Family outranks her leisure only where the two cannot both be kept (not shown)." Add the collapse as the outcome, and add the E07–E08 shop attendance as a counterexample to "family first". |
| C8 | MATERIAL | Grandmother monograph Capabilities ("Bed-bound much of the time"; "Limits: mobility… seated while others stand"; "She can sit at the table, read in bed"); model "Shown behaviour: lying in bed, sitting at the table, reading in bed" | E08 04:46–04:54: she sits on a dining chair (not in bed) while Choko massages her legs. 05:00: she rises. 05:02: she walks out of the room with Yayoi and Taizo, with no visible aid (frames). 05:12.5–05:17: she reads in a railed care bed. | **Omitted waking counterevidence.** She stands up and walks unaided in E08. "Bed-bound" is Choko's E07 report (c345), and the E08 picture partly contradicts it, or shows improvement, depending on whether the scene falls before or after the school help (timing not established). The railed care bed is also unmentioned. | Add: "seated on a chair for the massage; rises and walks out with the children unaided (E08 05:00–05:02); reads to them in a railed care bed." Mark "bed-bound" as Choko's report, partly contradicted on screen. Keep the timing relative to the help open. |
| C9 | MATERIAL | Mother monograph ("long blonde… hair (E08 05:16ff.…)"; "E08 04:44–05:25 is the only waking scene in which the mother acts and speaks"; "She wakes and says…") | Frames 05:07–05:25.5 at 0.5 s show only Choko and, at 05:12.5–05:17, the grandmother with the children. The mother is never in frame. The 05:16 frame is the grandmother in bed. | **Locator and modality error.** In E08 the mother speaks off-screen. Her waking is not shown and her hair is not visible there. "Acts" overstates a voice-only presence. | Change E08 to "voice off-screen (captioned lines c131–137)". Remove E08 05:16 from the appearance locators. Source her appearance from the inserts (E08 13:02; E10 15:46–15:50) and the E11 recollection only. |
| C10 | MATERIAL | Mother monograph and model, `あのさ` (c135) reading; MO-R1 "rather than an open question" | Frames 05:08–05:25: Choko carries a sheet of paper and holds it up toward the off-screen mother from 05:18. Her mouth is open at 05:18.0 and 05:23.5–05:24.0. | **Omitted evidence relevant to the rival reading.** Choko faces her mother holding a document as `あのさ…` is captioned. This raises the plausibility that she was opening a topic that the mother's schedule question then overtook. The document's content is not legible. The drafts' alternative ("the mother's own opener") remains possible, but it no longer has equal weight. | Record the paper and the mouth timing as DIRECT_OBSERVATION. Keep the "overtaken bid" as ANALYTICAL_INFERENCE, now weakly favoured. Do not guess what the paper is. |
| C11 | MATERIAL | Choko monograph "Under uncertainty she tends to ask before taking… `ねえ これ もらっていい？` (E06 c635)"; operational profile "She asks before she takes" | E06 c632–637: the line is recollected inside Azu and Mai's phone list of Choko's faults. Azu frames it as `ずうずうしい` (c636). The same list carries another recollected excuse, `学校で友達に捕まっちゃって` for lateness (c632). | **Evidence turned against its framing.** In context, c635 illustrates cheekiness (asking for others' things), not caution. The lateness excuse is a second candidate cover story, alongside the earwax excuse, that R1 and R8 do not consider. | Re-label c635 as "asking for others' things, framed by Azu as cheek". Drop it from "asks before taking". Add c632 to R1 as a possible cover (its truth is unknown). Withdraw "She asks before she takes" from the operational profile, or rest it on E06 c724 alone. |
| C12 | MATERIAL | Yayoi monograph and model: c367 assigned to Taizo; "It would sound wrong for Yayoi to use タイちゃん" | E07 c365–367 form a parallel casting sequence: `弥生は…アズアズね` / `おばあちゃんは…マイマイ` / `タイちゃんは…チョコちゃん！`. c366–369 are unlabelled. Frames 17:09–17:16 are a wide shot with mouths not readable. At 17:17–17:18 both children's mouths are open. | **Unjustified certainty.** The parallel topic structure supports Yayoi casting all three roles, Taizo included. タイちゃん may be the family's name for him, not only his self-name (Taizo self-names at c338 and E08 c381, but that does not bar his sister from using it). The prohibition on Yayoi using タイちゃん is unsupported. | Mark c367–369 as uncertain speaker (Yayoi or Taizo). Delete "would sound wrong for Yayoi to use タイちゃん". Note the rival reading: Yayoi casts everyone and gives her brother the "leader Choko" role. |
| C13 | MINOR | Choko R3 (inhibitor: "She does not repeat the comparison after Yuina's c407–408") vs R3 evidence E10 c370–374; operational profile | E10 c366–374 (after E07): "lucky" relative to other carers. The trigger there is a pause and Yuina's `チョコ？`, not someone affirming her suffering. | **Internal inconsistency.** The rule cites a post-c407 comparison while saying none occurs, and the E10 instance does not meet the stated trigger. | Either remove the inhibitor claim or exclude E10 from R3. Widen the trigger to "talk turns to her circumstances". |
| C14 | MINOR | "The one personal request in the record" (monograph; model values table: "Overridden once") | E08 c424–429 (three requests when Kyoka asks: complaining, name, birthday next year); E10 c289; E06 c740. | **Overclaim.** She makes several personal requests. What is unique is unprompted spending of shared resources on herself. | "The only unprompted request to spend shared resources on herself." |
| C15 | MINOR | Choko R7 ("does not take a side") | E11 c352 `アズアズに 一票` (unlabelled; nickname suggests Choko) backs Azu against Yuina's proposal (c348–351). | A small counterexample in a procedural disagreement. | Bound R7 to quarrels; note that she does vote in group decisions (E11 c352; E12 c33). |
| C16 | MINOR | Choko model abstention 1 ("No comparable post-E08 trigger is shown" for customers) | E09 c89 `お客さん ストップチョコちゃん` (closes the queue); E09 c128 `お久しチョコちゃん` greets a returning customer warmly. | **Gap overstated.** Post-E08 customer conduct exists, though nothing hostile. | Cite E09 c89 and c128 as post-E08 customer conduct (calm, warm). Keep the hostile-customer abstention. |
| C17 | MINOR | Tsubaki TS-P1, "Alternative explanation… In E07 she does [act on the correction]: she accepts the invitation and sits" | E07 c18–28: told `入るお店 間違ってるから`, she does not leave. The sitting answers a later invitation (c27–28), not the correction. | **The discriminating test is mis-specified.** Acting on an invitation does not show that she processed the correction. | Say that the correction was never acted on (she was seated instead), so the alternative stays live. |
| C18 | MINOR | Yayoi YA-R1 status `CANDIDATE_POLICY (two scenes, one evening)` | DEP-D2-4: single-instance mechanisms are OBSERVED. | **Status inflation.** One evening at one table is one occasion. | OBSERVED. |
| C19 | MINOR | Choko monograph E11 reunion (`怖かった`, c337) cited as hers without qualification; R9 counterexample | E11 c337–338 are unlabelled. | **Unflagged attribution.** | Add "unlabelled; staging and the hug suggest Choko". |

## 4. Rival readings for the central mechanisms (strongest version, for the record)

- **R1 Persona as shield.** Rival: the persona is mostly what she says it is, a chosen relief space (E08 c276). Concealment is incidental. The drafts already weigh this, and it is handled adequately. Also add the c632 lateness excuse (C11).
- **R2 Outburst.** Rival (a): displaced carer fatigue toward an old woman. This is strengthened by her wish critique (`家族に迷惑かけない`, c262), which mirrors her own burden. Rival (b): unpaid bill. Both are carried. What the drafts lack is the correct time structure (C1), the group dogeza (C2), and the real de-escalation, Choko seating Tsubaki after Kyoka's look (C3).
- **R5 Honest affect.** Rival trigger: Kyoka's Mogutan-driven cheer over several days (C5).
- **R6 Family first.** Rival: "keep both by self-depletion" (C7). Unresolved rival on shared-point spending (C6).
- **Mother MO-R1.** Rival strengthened: an overtaken bid, with a document in hand (C10).
- **Grandmother.** Rival to "bed-bound / mobility-limited": she is partly ambulatory on screen in E08 (C8).
- **Yayoi.** Rival: she casts every role, including Taizo's (C12).
- **Tsubaki TS-P1.** Rival: non-processing; it is not excluded (C17).

## 5. Ranked required corrections

1. **C1:** Re-date the outburst sequence. The denial is the same evening; the walk and day-service sighting are several days later; the apology comes on her return on festival day. Remove "next day", "later that day", "same afternoon", "hours after" and "a day later" from the Choko and Tsubaki drafts.
2. **C2:** Add the principal-verified E08 dogeza group apology (08:56–09:03, c212–221), the group's refusal, and the corrected order before c253. Replace "only formal apology".
3. **C3:** Re-attribute E07 c27–28 (`でも わかった` / `そこに座ろうか`) to Choko on frames (pending RA). Correct "Kyoka seats Tsubaki" in the Choko, Tsubaki and Tsubaki-model drafts.
4. **C4:** Stop using c13–17 (removal, R05) as a kindness counterexample in R2, §6 and the limiting example. Use c27–28 instead.
5. **C7:** Reformulate R6 as "keeps both refuge and household by self-depletion", with the collapse as the outcome.
6. **C6:** Add as UNRESOLVED whether Choko's routine rewinds drew the shared register (R07: a rewind cost 70). Bound "asks before taking"; describe the rewind as the shop's magic.
7. **C5:** Add the rival R5 trigger (Kyoka's cheer over several days) and Mai's c231 report of キョウカリオン withheld during the rupture.
8. **C8:** Grandmother: add the E08 chair, rising, unaided walking and railed bed. Mark "bed-bound" as Choko's report, partly contradicted.
9. **C9:** Mother: in E08 she is voice-only and off-screen. Remove "E08 05:16ff." from the appearance locators and "acts".
10. **C11:** Re-label E06 c635 as cheek (Azu's framing). Withdraw "asks before taking" from the profile. Add c632 as a possible cover.
11. **C10:** Record Choko's paper and mouth timing at E08 05:18–05:24. Keep the overtaken-bid reading as inference, weakly favoured.
12. **C12:** Yayoi: c367–369 are of uncertain speaker. Delete the タイちゃん prohibition and add the "Yayoi casts all" rival reading.
13. **C13–C19:** Fix the R3 inconsistency; bound "one personal request" to unprompted spending of shared resources; bound R7 (votes); cite the E09 post-E08 customer conduct; respecify the TS-P1 test; downgrade YA-R1 to OBSERVED; flag E11 c337–338 as unlabelled.

## 6. Strongest positive finding

The Choko and mother drafts keep Yuina's E12 dream out of every rule, development claim and household inference. Choko's `寝てるお母さんの体力 全回復` and her "Chokoland on hold because she likes her house" (E12 c244–248) fall inside 11:05–16:58, and the drafts carry them only as dream content. A sceptic would expect these lines to leak into the mother's development or Choko's E12 state, because they are the only footage that appears to show the household after the help. They did not leak. The drafts also distinguish Tsubaki (customer, short grey hair, day-service van) from Choko's grandmother (household, long grey-brown hair) throughout, although Choko critiques Tsubaki's wish in terms that mirror her own home.

I also confirmed several contested attributions the drafts make:

- c26 `たぶん わかってないと思う` is Choko's (mouth open at E07 01:02.5 and 01:04.5).
- c338–339 belong to Yuina (R10), and the drafts keep them out of Choko's evidence.
- Tsubaki's c19 thanks are addressed to Choko, who has her arm around her (00:42–00:46).

## 7. Counts

- DECISIVE: 2 (C1, C2).
- MATERIAL: 10 (C3–C12).
- MINOR: 7 (C13–C19).
- Total: 19.
