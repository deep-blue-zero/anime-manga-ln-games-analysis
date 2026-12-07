---
title: "INT-NOZOMI — Proposed ledger changes for Kasaki Nozomi (傘木希美)"
artifact_id: INT-NOZOMI-LEDGER-CHANGES
artifact_type: macrp_ledger_change_set
run_id: HIBIKE-MACRP-2026-12-A
participant_id: INT-NOZOMI
participant_role: "wave-2 integration author (reviser)"
subjects: [Kasaki Nozomi]
source_record: INT-NOZOMI-RECONCILIATION
target_ledgers:
  - "03 Longitudinal Ledgers/HIBIKE_CHARACTER_STATE_LEDGER.md"
  - "03 Longitudinal Ledgers/HIBIKE_RELATIONSHIP_STATE_LEDGER.md"
  - "03 Longitudinal Ledgers/HIBIKE_VOICE_REGISTER_LEDGER.md"
  - "03 Longitudinal Ledgers/HIBIKE_BEHAVIOR_GESTURE_LEDGER.md"
  - "03 Longitudinal Ledgers/HIBIKE_MUSIC_PEDAGOGY_PERFORMANCE_LEDGER.md"
  - "03 Longitudinal Ledgers/HIBIKE_INSTITUTIONAL_STATE_LEDGER.md"
created: '2026-12-06'
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
---

# INT-NOZOMI — Proposed ledger changes for Kasaki Nozomi (傘木希美)

## 1. Scope and application rules

- This file proposes changes to the six mutable ledgers. **No ledger has been edited.** A reviewer may apply, amend or reject each entry on its own.
- Every entry gives:
  - an ID and an operation (ADD, REPLACE, AMEND or ANNOTATE);
  - the target ledger and the section or state;
  - the proposed content, in that ledger's style;
  - locators and epistemic status;
  - the reconciliation-register row (RR-xx in `INT-NOZOMI_RECONCILIATION.md` §3) and any erratum (E-xx, §5 there).
- Baseline line numbers are as observed on 2026-12-06 and may drift. The quoted baseline text identifies the target.
- Frozen readings, checkpoints and the claim-revision ledger are not touched. Errata against them are routed here, to mutable homes, as ANNOTATE or REPLACE entries.
- **Evidence layers stay separate:**
  - V02–V12 mainline;
  - V13 retrospective (V13 memory scenes are dated to their own story-time but remain recollection-bounded, [B]/[C]);
  - V14 end-state.
  No entry backports a later layer into an earlier state.
- Statuses:
  - [A] direct observation;
  - [B] self-report;
  - [C] another's perception or report;
  - [D] analytical inference;
  - HYP hypothesis;
  - [G] unresolved.
- "Finder-only" marks a locator that a wave-1 finder inspected but I did not re-open.
- Mechanism labels are OBSERVED or CANDIDATE_POLICY only.
- Locators follow the ledgers' own style. A short form such as `S03 / P0150` takes the volume of the nearest preceding full locator in the same bullet or table cell; if there is none, it takes the volume of the target section.

## 2. CHARACTER_STATE ledger

### CS-01 — `NOZOMI@V02`: omission motive to [G]; freeze; re-targeted want

- **Operation:** REPLACE bullet 5; AMEND bullet 4; ADD three bullets.
- **Target:** `### Kasaki Nozomi — NOZOMI@V02` (l.170–176).
- **Replace bullet 5**, "Direct motive for not inviting Mizore to quit is respect, not established jealousy: `HIBIKE-V02 / S04 / P0369`", with:

```markdown
- **Omission motive [G]:** her self-reported reasons vary by addressee — impersonal framing and `あの子にはわたしらの気持ちはわからん` to Kumiko (`HIBIKE-V02 / S03 / P0157-P0159`); a recalled "no need" to Yuuko (`S03 / P0168`); "no need", then respect for Mizore's persistence, to Mizore at the repair scene (`S04 / P0366-P0369`). Both of her own accounts share the "no need" premise. Respect is a repair-scene self-report [B], not an established cause. Jealousy is not dated to Y2 either: Kumiko's suspicion (`S03 / P0160-P0162`) is [C].
```

- **Amend bullet 4** to:

```markdown
- Blind spot: treats the omission as needing no explanation ("no need": `S03 / P0168`; `S04 / P0366`); does not grasp the scale of Mizore's exclusivity — `S04 / P0355`; Kumiko judges she will never know (`S04 / P0380`).
```

- **Add:**

```markdown
- **Upward petition versus intimate-crisis freeze:** petitions Asuka repeatedly and directly (`S02 / P0536-P0551; P0724-P0737`), but when Yuuko seizes her collar and Mizore flees she reaches out and freezes (`S04 / P0228-P0233`); Yuuko rebukes her inaction (`S04 / P0416`).
- **Want (re-targeted):** wishes Asuka would tell her what is wrong with her; Asuka sees something she cannot and will not explain it (`S03 / P0203-P0206`) [B]. This is not an invitation for Kumiko to correct her.
- **Evidence note:** the rule against symmetric knowledge after the reconciliation rests on `S04 / P0375; P0380`. The V07 reading's paratext citation (§24.5) is not admissible support for it.
```

- **Status:** bullet 5 [B] accounts, with the motive [G]; freeze [A]; want [B].
- **RR:** RR-04, RR-05, RR-39, RR-06, RR-25.
- **Errata:** E-04, E-05.

### CS-01b — Mizore V02 table, row "Nozomi update"

- **Operation:** REPLACE row text.
- **Target:** the Mizore V02 table, l.166: "Direct explanation changes omission from rejection-proof to respect for persistence; asymmetry survives".
- **Replace with:**

```markdown
| Nozomi update | Nozomi's direct explanation ("no need", then respect for persistence) displaces Mizore's rejection reading; the explanation is her self-report [B] and her operative motive remains [G]; asymmetry survives | `HIBIKE-V02 / S04 / P0366-P0369`; `HIBIKE-V02 / S04 / P0375` | High (scene); [G] (motive) |
```

- **Status:** [B]/[G].
- **RR:** RR-04.
- **Erratum:** E-04.

### CS-02 — New state `NOZOMI@MS_RETROSPECTIVE`

- **Operation:** ADD block.
- **Target:** `## HIBIKE-V13 character-state additions - retrospective Natsuki expansion`, after `NOZOMI@V13_RETROSPECTIVE`.

```markdown
### Kasaki Nozomi - `NOZOMI@MS_RETROSPECTIVE`

- **Window (story-time):** from her appointment as Minami captain after the MS2 summer contest to Kitauji entrance. Evidence is recollection-bounded except the V02/S01 opening, which is Mizore-focal.
- **Captaincy:** as new captain she urges the group to reach nationals next year, inside Mizore's memory - `HIBIKE-V02 / S01 / P0027-P0028`. Peers call her `部長` even outside the club - `HIBIKE-V13 / S02 / P0219-P0224` [B/C].
- **Leadership maxims:** `正しいだけじゃ上手くいかへん`; quitting is a last resort - `HIBIKE-V13 / S02 / P0257; P0264` [B, recollected].
- **After the MS3 contest:** asks a thoughtless question on the bus, apologizes and falls silent - `HIBIKE-V02 / S01 / P0019-P0021` [A, Mizore-focal].
- **Stated reason to continue at Kitauji:** `音楽が好きやから` - `HIBIKE-V13 / S02 / P0349` [B].
- **Knowledge:** no evidence that she registers the scale of Mizore's attachment. The later promise asymmetry may originate in the captain's group exhortation (HYP).
- **Constraint:** do not give MS Nozomi the reflective voice of her later states; first person differs by volume block (see voice entry VR-01).
```

- **Status:** as marked per bullet.
- **RR:** RR-21, RR-31, RR-11.

### CS-03 — New state `NOZOMI@Y1_RETROSPECTIVE`

- **Operation:** ADD block.
- **Target:** the same V13 section, after CS-02.

```markdown
### Kasaki Nozomi - `NOZOMI@Y1_RETROSPECTIVE`

- **Window (story-time):** Kitauji April of Y1 to her quitting in Y1 summer.
- **Recruiter:** draws Natsuki and many others into band with low-coercion invitation; `バレたか` when caught - `HIBIKE-V13 / S02 / P0357-P0382` (finder-only).
- **Reform push:** presses for change; her face goes blank when peers rail; quitting is proposed on a walk without Mizore; she answers `保留` - `S02/P0490-P0497; P0601; P0630-P0634` (finder-only) [B/C].
- **Exit consultation:** `信じてた` (`S02/P0703`); tears (`P0709`); believes she could fix things, `うちならどうにかできる` (`P0710`); feels bound because she was captain (`P0715-P0717`); Natsuki's advice is nonbinding (`P0726-P0728`); she quits and joins an adult band (`P0733`) [A within Natsuki's memory / B].
- **Her later account (Y2 report about Y1):** effort should be rewarded, `報われん` (`HIBIKE-V02 / S03 / P0130`); she protested for diligent juniors (`S03 / P0149`) [B].
- **Mizore side:** Mizore learns of the quitting only afterwards - `HIBIKE-V04 / S10 / P0013-P0018` (finder-only).
- **Knowledge at exit:** does not foresee that Mizore will experience the omission as abandonment (`HIBIKE-V02 / S04 / P0355`, later self-report).
- **Bound:** admits a slight debt for having recruited Natsuki - `HIBIKE-V13 / S02 / P0671-P0673` (finder-only). Natsuki's guilt is Natsuki's; objective causality remains open.
```

- **Status:** as marked.
- **RR:** RR-21, RR-18, RR-22.

### CS-04 — `NOZOMI@V09`: knowledge re-grounding; envy-to-role scope

- **Operation:** ANNOTATE bullet 7; ADD two bullets.
- **Target:** `### Kasaki Nozomi — NOZOMI@V09` (l.671–678).
- **Annotate bullet 7**, "Can convert envy/pride into disciplined support, calling it her `唯一の抵抗`", by appending:

```markdown
  Single depicted occurrence: CANDIDATE_POLICY, not a general rule.
```

- **Add:**

```markdown
- **Knowledge of Mizore's attachment:** knows that Mizore has been waiting for her (`S04 / P0824`) [B] and sees Mizore's state at the hug (`S04 / P1305`) [A], yet misreads its valence and scale — says they were not especially close (`S03 / P0650`) and that Mizore might dislike her (`S03 / P0654`). Partial knowledge with misread valence; long-term awareness remains [G].
- **Promise asymmetry:** has forgotten the promise Mizore keeps, `そうやっけ？` - `S04 / P1247-P1248`.
```

- **Status:** knowledge bullet [B]/[A], with synthesis [D]; promise [A].
- **RR:** RR-19, RR-23, RR-31.
- **Erratum:** E-06 (re-grounds V13 reading rule 10 on these locators instead of Natsuki's suspicion [C]).

### CS-05 — `NOZOMI@V10`: S10 focalizer and the Yuuko stance

- **Operation:** REPLACE bullets 3 and 4; ADD one bullet.
- **Target:** `### Kasaki Nozomi — NOZOMI@V10` (l.781–787).
- **Replace bullet 3**, "Natsuki's S10 conversation shows Nozomi can frame musical continuation non-catastrophically…", with:

```markdown
- **V10/S10 is Nozomi-focal** (`HIBIKE-V10 / S10 / P0001; P0003; P0035`). In it she frames musical continuation non-catastrophically: an instrument may be paused and resumed (`S10 / P0127-P0129`), with standard でしょ/だよ reassurance (`P0131-P0134`). Natsuki's burnout reaches us only through Natsuki's speech and Nozomi's guesses (`P0116`) [B/C].
```

- **Replace bullet 4**, "Her feelings toward Yuuko are nameable and positive…", with:

```markdown
- **Yuuko:** the spoken praise of Yuuko in S10 is Natsuki's (`S10 / P0028-P0030`); Nozomi's line is a tease (`P0031`). Her own stance is focal thought: `憧れ` does not fit, she cannot admit `うらやましい`, speaking ill would be easier, and she wants to face her own ugliness (`P0035`). Liking, admiration, envy and comparison may coexist [D]; do not model her as directly declaring that she likes Yuuko on this evidence.
```

- **Add:**

```markdown
- **Graduation morning:** irritated by Yuuko's `親ポジション` toward Mizore (`S01 / P0058`); feels ignored and goes cold when Mizore turns to Yuuko (`S01 / P0070-P0077`); improvises a photo pretext out of guilt (`P0084-P0085`); `……うれしい` (`P0088`).
```

- **Status:** [A] focal; [B]/[C] for Natsuki's state.
- **RR:** RR-01, RR-02, RR-12, RR-44.
- **Errata:** E-01, E-02.

### CS-06 — `NOZOMI@V13_RETROSPECTIVE`: re-presentation and locator

- **Operation:** AMEND bullet 1 (locator); REPLACE bullet 3; ADD two bullets.
- **Target:** `### Kasaki Nozomi - NOZOMI@V13_RETROSPECTIVE` (l.1068–1073).
- **Amend bullet 1:** change `HIBIKE-V13 / S03 / P0710-P0724` to `HIBIKE-V13 / S03 / P0710-P0712` (`一生懸命になってへんと不安`). P0716–P0724 concern Natsuki's change and are already cited under bullet 5.
- **Replace bullet 3** ("**Mizore:** says she respects Mizore's continued practice … `S03/P0290-P0300; P0341-P0346`; S06/P0074-P0075") with:

```markdown
- **Mizore:** directly admits jealousy to Natsuki at the Y3 camp while preserving that she likes Mizore, `夏紀にだけは言うけど` (`S03/P0342`); the lost continuation must not be reconstructed (`P0345-P0346`). Later uses ordinary-friend framing in her own focal section (`S06/P0074-P0075`). The respect explanation at `HIBIKE-V13 / S03 / P0290-P0297` is Natsuki's memory of the V02 repair scene, a re-presentation of `HIBIKE-V02 / S04 / P0366-P0369` (Natsuki was present, `V02/S04/P0365`). It is not V13-state evidence and inherits the V02 [G] motive. `HIBIKE-V13 / S03 / P0298-P0300` is Natsuki's doubt about Nozomi's unawareness [C].
```

- **Add:**

```markdown
- **Role refusal with substitution:** declines the five-person band and offers to be staff, `五人でしょ` (`S02/P1002-P1007`); has refused Yuuko's guitar invitations each time (`S02/P0990`, Natsuki's habitual report [C]) and refuses vocals without a reason (`S04/P0220`). She still steers Natsuki's band name (`S03/P0742-P0746`). Two readings are kept: respect for others' authorship, and keeping to her own lane.
- **Natsuki's perception:** senses a shared, complicit `疎外感` with Nozomi (`S04/P0218`) [C, low weight].
```

- **Status:** as marked.
- **RR:** RR-03, RR-37, RR-45, RR-46.
- **Errata:** E-03, E-09.

### CS-07 — Agency attribution (direction-specific), cross-state

- **Operation:** ADD bullet.
- **Target:** `NOZOMI@V13_RETROSPECTIVE`, where the direction-specific contrast appears. The bullet cites the earlier states explicitly by volume.

```markdown
- **Agency attribution - CANDIDATE_POLICY:** minimizes her own causal role in others' choices — `うちはなんもしてへん` (`HIBIKE-V09 / S04 / P1299`); Natsuki stayed "by her own will" (`HIBIKE-V13 / S04 / P0228`); Mizore will decline for herself (`HIBIKE-V10 / S12 / P0676`); impersonal framing of the quit (`HIBIKE-V02 / S03 / P0157`). Yet in the same V13 exchange she insists that Natsuki's help to *her* mattered, `感謝してるよ`, holding it against Natsuki's deflection (`HIBIKE-V13 / S04 / P0237; P0240-P0242`). The minimization is direction-specific. Bounds: `言い出したのは私` accepts accountability for the promise (`HIBIKE-V09 / S04 / P1282`); a slight debt for recruiting Natsuki (`HIBIKE-V13 / S02 / P0671-P0673`, finder-only).
```

- **Status:** [A]/[B] occurrences; policy CANDIDATE_POLICY.
- **RR:** RR-18.

### CS-08 — `NOZOMI@V08`: dejection at the exclusivity cue

- **Operation:** AMEND bullet 2; ADD bullet.
- **Target:** `### Kasaki Nozomi — NOZOMI@V08` (l.633–637).
- **Amend bullet 2** to:

```markdown
- Can miss the degree of Mizore's exclusivity; broadens invitations while Mizore tightens (`HIBIKE-V08 / S04 / P0552-P0565`).
```

- **Add:**

```markdown
- **Exclusivity cue [G]:** when Mizore says there is no one she wants to invite (`……いない`), Nozomi answers `そっかー` with dejection and a self-mocking twist of the lips; Kumiko cannot tell why - `S04 / P0565-P0566`. Do not resolve this as guilt, relief or hurt.
```

- **Status:** [A] (Kumiko-focal external view); interpretation [G].
- **RR:** RR-24.

### CS-09 — Ordinary life and preferences (cross-state calibration)

- **Operation:** ADD block.
- **Target:** after CS-02 and CS-03 in the V13 section. Each item carries its own volume.

```markdown
### Kasaki Nozomi - ordinary-life calibration (state-tagged)

- **Sweetness:** favours a less-sweet cream (`HIBIKE-V10 / S10 / P0001`) [A, focal]; finds excess sweetness unpleasant (`HIBIKE-V09 / S03 / P0704` [B]; `HIBIKE-V10 / S10 / P0124` [A, finder-only]). Two occurrences of aversion.
- **Bright events:** likes Christmas brightness and illuminations (`HIBIKE-V10 / S10 / P0003; P0027`; `HIBIKE-V13 / S06 / P0032`). Repeated.
- **Carousel camel:** first says she has no attachment to camels (`HIBIKE-V13 / S06 / P0018`) and says `乗りたい` only when Natsuki asks (`P0044`). SITUATIONAL_CHOICE (elicited), not an explicit preference.
- **Novelty in food:** picks a shaved-ice flavour because she has never tried it (`HIBIKE-V09 / S03 / P0622`, finder-only); buys green tea without hesitation (`HIBIKE-V13 / S03 / P0707`). One occurrence each.
- **Accommodation:** eats a barely touched churro at Natsuki's urging after Mizore declines it (`HIBIKE-V13 / S03 / P0672-P0682`, finder-only).
- **Money:** short of pocket money (`HIBIKE-V10 / S10 / P0046`, finder-only); no money for lodging, would take a part-time job to live alone (`HIBIKE-V10 / S01 / P0015-P0022`); yet pays for group projects (`HIBIKE-V13 / S03 / P0740`; `S04 / P0172`, finder-only).
- **Idleness and fullness:** waiting idly is `落ち着かん` (`HIBIKE-V09 / S03 / P0625`, finder-only); Natsuki says she packs schedules (`HIBIKE-V13 / S03 / P0381`; `S02 / P0186`) [C].
- **Organizer roles:** runs banner day (`HIBIKE-V13 / S04 / P0113-P0178`, finder-only); accepts the reunion-organizer role (`S04 / P0256`) [B].
- **Clothing:** always loafers, per Natsuki (`HIBIKE-V13 / S02 / P0101`) [C, finder-only].
- **University choice:** by grades and commute (`HIBIKE-V13 / S03 / P0025`, finder-only) [B]; plans an orchestra circle (`HIBIKE-V10 / S10 / P0066`, finder-only) and joins one (`HIBIKE-V12 / S02 / P0676`).
```

- **Status:** as marked per item.
- **RR:** RR-35 (camel REVISE), RR-48.

### CS-10 — New university states, V12 mainline and V14 end-state kept separate

- **Operation:** ADD two blocks.
- **Target 1:** `## HIBIKE-V12 character-state additions` (l.972ff), after `MOTOMU@V12`.

```markdown
### Kasaki Nozomi - `NOZOMI@V12_UNIV`

- **Mainline status:** attends the same university as Natsuki and Yuuko (`HIBIKE-V11 / S04 / P0123`, mention).
- **At Mizore's performance:** hair down, glossy dress (`HIBIKE-V12 / S02 / P0665-P0666`); plays in a university orchestra circle and smiles with `照れと苦さ` (`P0676-P0679`).
- **After Mizore's solo:** a sigh that carries more than emotion (`P0709`); praises it; `懐かしかった` (`P0720`); notes a resemblance to Niiyama (`P0721`).
- **Deflection persists:** refuses Yuuko's barrette, `これがいまの私だしね` (`P0726-P0729`).
- **Teasing the pair:** `アンタら二人が仲いいのはわかった` (`P0687`, finder-only).
- **Constraint:** the V12 reading and the V11–V12 checkpoint carry no Nozomi line although this section depicts her. Do not fill her university interior beyond this external Kumiko-focal evidence.
```

- **Target 2:** `## HIBIKE-V14 character-state additions - end-state, succession, and ordinary-life calibration` (l.1088ff).

```markdown
### Kasaki Nozomi - `NOZOMI@V14_POSTGRAD`

- **Group chat:** instant replies, `笑`, `金欠`, concrete trip suggestions - `HIBIKE-V14 / S07 / P0024-P0043` (finder-only).
- **Life frame:** orchestra plus a part-time job; no driving licence - `S07/P0058-P0063`.
- **Mizore:** tugs Mizore's sleeve to show her the sea, `見て、海！` - `S07/P0094-P0095`.
- **Pair teasing:** teases the `元部長` - `S07/P0083-P0087`.
- **Attribution limit:** the untagged `ひと口ちょうだい` (`S07/P0108`) is probably hers [D]; never use it as sole support.
- **Constraint:** V14 end-state; do not backport into `NOZOMI@V12_UNIV`.
```

- **Status:** [A] Kumiko-focal (V12); [A] Natsuki-focal (V14); P0108 [D].
- **RR:** RR-36, RR-33, RR-34, RR-10.
- **Erratum:** E-08.

## 3. RELATIONSHIP_STATE ledger

### RS-01 — V02 `Mizore ↔ Nozomi`: omission bullet and label asymmetry

- **Operation:** REPLACE bullet 2; ADD bullet.
- **Target:** `## HIBIKE-V02 update` / `### Mizore ↔ Nozomi` (l.48–56).
- **Replace** "Nozomi's omission is directly explained as respect for Mizore's persistence: `HIBIKE-V02 / S04 / P0369`" with:

```markdown
- Nozomi gives a direct explanation at the repair scene — "no need", then respect for Mizore's persistence (`HIBIKE-V02 / S04 / P0366-P0369`) — but her reasons differ by addressee (`S03 / P0157-P0168`); operative motive [G].
```

- **Add:**

```markdown
- **Direction-specific labels:** to Kumiko she calls Mizore `幼馴染み` (`S03 / P0166`); a year later, to the same addressee, she says they were not especially close (`HIBIKE-V09 / S03 / P0650`); in Natsuki's memory Mizore rejects "childhood friend" (`HIBIKE-V13 / S02 / P0446-P0455`). Do not fix one shared label for the history.
```

- **Status:** [B]/[G]; labels [B]/[C].
- **RR:** RR-04, RR-30.
- **Erratum:** E-04.

### RS-02 — `MIZORE_NOZOMI@V09`: lateral disclosure and awareness

- **Operation:** ADD two bullets before "Do not collapse into".
- **Target:** `### Mizore ↔ Nozomi — MIZORE_NOZOMI@V09` (l.360–369).

```markdown
- **Lateral disclosure economy (CANDIDATE_POLICY):** Nozomi takes envy and guilt to a third party — Kumiko (`S04 / P0800-P0839`; `本音`, P0839) and, at the Y3 camp, Natsuki (`HIBIKE-V13 / S03 / P0342`) — rather than to Mizore. Adverse: a light direct apology to Mizore in V02 (`HIBIKE-V02 / S04 / P0374`).
- **Awareness:** the fact of Mizore's waiting is known (`S04 / P0824`); its valence and scale are misread (`S03 / P0650-P0654`); long-term awareness stays [G]. Natsuki's doubt that Nozomi is truly unaware (`HIBIKE-V13 / S03 / P0298-P0299`) is [C] and should not be the main support.
```

- **Status:** [B]/[A] occurrences; policy CANDIDATE_POLICY; awareness [G].
- **RR:** RR-17, RR-23.
- **Erratum:** E-06.

### RS-03 — V13 `Nozomi <-> Mizore`: bullet 1 is a re-presentation

- **Operation:** REPLACE bullet 1.
- **Target:** `### Nozomi <-> Mizore - V13_RETROSPECTIVE / S06_CALIBRATION` (l.547ff).
- **Replace** "Nozomi explains that excluding Mizore from the quit invitation reflected respect … `HIBIKE-V13 / S03 / P0290-P0297`" with:

```markdown
- The respect explanation at `HIBIKE-V13 / S03 / P0290-P0297` is Natsuki's memory of the V02 repair scene (re-presentation of `HIBIKE-V02 / S04 / P0366-P0369`). It links to that occurrence, is not counted as V13 evidence, and inherits the V02 [G] motive status.
```

- **Status:** occurrence-counting correction.
- **RR:** RR-03.
- **Erratum:** E-03.

### RS-04 — New dyad `Yuuko <-> Nozomi`

- **Operation:** ADD block.
- **Target:** `## HIBIKE-V13 relationship-state additions - retrospective and post-retirement evidence`, after the four-person group block (l.565ff). The ledger has no Yuuko–Nozomi dyad; bullets are state-tagged by volume.

```markdown
### Yuuko <-> Nozomi - `CROSS_STATE (V02-V14)`

**State:** jurisdiction friction over Mizore inside a durable group friendship; not hostility [D].

- **V02 (Y2 return):** Yuuko seizes Nozomi's collar over Mizore (`HIBIKE-V02 / S04 / P0228-P0233`) and rebukes her inaction and obliviousness (`S04 / P0416`).
- **V10 graduation morning:** Nozomi is irritated by Yuuko's `親ポジション` (`HIBIKE-V10 / S01 / P0058`) and goes cold when Mizore turns to Yuuko (`P0077`); teases the Yuuko–Natsuki pair (`P0105`).
- **V10 retirement:** challenges Yuuko's view of Mizore, `少なくとも、いまはもう` (`HIBIKE-V10 / S12 / P0679-P0681`); her prediction that Mizore will decline for herself proves right (`P0676`; `P0712-P0739`).
- **V10/S10 inner stance:** admiration does not fit and envy cannot be admitted (`HIBIKE-V10 / S10 / P0035`) [A, focal thought]. The spoken praise of Yuuko there is Natsuki's.
- **V13 retrospective:** cannot scold Yuuko, so is not fit to be her vice-president (`HIBIKE-V13 / S04 / P0230-P0235`) [B]; has refused Yuuko's guitar invitations (`S02/P0990`) [C]; gives motion-sick Yuuko her lap (`S03/P0427`, finder-only).
- **V12 university:** refuses Yuuko's barrette (`HIBIKE-V12 / S02 / P0726-P0729`).
- **V14 end-state:** Yuuko agrees with her "rarely" (`HIBIKE-V14 / S07 / P0075`) and tells Mizore she need not share (`P0110`).
- **Exclusion:** `HIBIKE-V10 / S01 / P0106` (the pair is "drawn") is Mizore's remark, not Nozomi's private score.
```

- **Status:** as marked; dyad characterization [D].
- **RR:** RR-29, RR-08, RR-02, RR-48.

## 4. VOICE_REGISTER ledger

### VR-01 — First person and address forms

- **Operation:** ADD two bullets.
- **Target:** `## HIBIKE-V02 update` / `### Nozomi` (l.116–120).

```markdown
- **First person:** `わたし` in V02–V04 speech, including the MS3 bus scene (`HIBIKE-V02 / S01 / P0021`); `うち` from V08 onward, including V13 recollections of middle school and high-school entry (`HIBIKE-V13 / S02 / P0306; P0349`). The same story period is voiced differently in different volume blocks, so treat the shift as a volume-block convention [D]; in-story conditioning is a minority rival reading. `私` appears at pivots (`HIBIKE-V09 / S04 / P1282; P1306`; `HIBIKE-V10 / S12 / P0707`) and in the university register (`HIBIKE-V12 / S02 / P0729`).
- **Address:** `アンタ` to Kumiko early (`HIBIKE-V02 / S03 / P0151`), later `久美子ちゃん` (`HIBIKE-V04 / S11 / P0116`); petitionary keigo upward to Asuka (`HIBIKE-V02 / S02 / P0536-P0551`); public です/ます in the flute introduction (`HIBIKE-V08 / S02 / P0297`); `窮屈そう、ですか` to Niiyama (`HIBIKE-V09 / S04 / P0373-P0379`).
```

- **Status:** [A] tokens; convention reading [D].
- **RR:** RR-11, RR-13.
- **Erratum:** E-07 (part).

### VR-02 — Replace "Expansive Kansai narration"

- **Operation:** REPLACE bullet 1.
- **Target:** `## HIBIKE-V02 update` / `### Nozomi`, bullet 1.
- **Replace** "Expansive Kansai narration; comparatively long turns and easy social approach." with:

```markdown
- Kansai speech base with comparatively long turns and easy social approach in V02. This is speech, not narration: V02 is Kumiko-focal. "Expansive" describes V02 only. In retirement-period reassurance and argument a standard でしょ/だよ cluster appears (`HIBIKE-V10 / S10 / P0127`; `HIBIKE-V10 / S12 / P0676`; `HIBIKE-V13 / S02 / P1005`).
```

- **Status:** [A].
- **RR:** RR-12.
- **Erratum:** E-07.

### VR-03 — University register (V12 mainline)

- **Operation:** ADD block.
- **Target:** `## HIBIKE-V12 voice/register additions` (l.452ff).

```markdown
### Nozomi

- **University register:** `私` with softened endings, `これがいまの私だしね` (`HIBIKE-V12 / S02 / P0726-P0729`); `本当` (`P0663`); teasing `アンタら二人が仲いいのはわかった` (`P0687`, finder-only).
- **Constraint:** keep the V14 group-chat rhythm (energetic, punctuated) in the V14 entry; do not merge the two layers.
```

- **Status:** [A], Kumiko-focal.
- **RR:** RR-11, RR-36.

### VR-04 — V10 calibration row "Nozomi — post-crisis"

- **Operation:** REPLACE row.
- **Target:** `## HIBIKE-V10 voice/register calibration…`, row l.394.
- **Replace with:**

```markdown
| **Nozomi — post-crisis (V10/S10 is Nozomi-focal)** | Buoyant social speech coexists with focalized jealousy (S01) and a withheld inner stance on Yuuko (`S10 / P0035`). The spoken praise of Yuuko is Natsuki's (`S10 / P0028-P0030`); Nozomi's line is a tease (`P0031`). Reassurance to Natsuki about pausing and resuming music uses でしょ/だよ (`P0127-P0134`) | Do not map cheerful form to either total concealment or total interior transparency; do not generate direct praise of Yuuko from this evidence |
```

- **Status:** [A] focal.
- **RR:** RR-01, RR-02.
- **Errata:** E-01, E-02.

## 5. BEHAVIOR_GESTURE ledger

### BG-01 — Grip leakage under suppressed affect

- **Operation:** ADD row.
- **Target:** `## HIBIKE-V09 behavior/gesture update` table (l.274ff), after the Nozomi rows.

```markdown
| Nozomi | grips or crushes an object, her hair or another's wrist under suppressed affect: bottle squeeze (V02), rag dropped then crumpled, bangs crushed, Mizore's wrist gripped, bag gripped (V10) | somatic leakage precedes or replaces verbal admission; cross-state OBSERVED pattern | `HIBIKE-V02 / S03 / P0129`; `HIBIKE-V09 / S03 / P0199; P0241`; `HIBIKE-V09 / S04 / P0476; P1258`; `HIBIKE-V10 / S10 / P0026` |
```

- **Status:** [A]. Fingertip clench in V13 memory (`HIBIKE-V13 / S02 / P0331`) is finder-only and is not added.
- **RR:** RR-15.

### BG-02 — Weight-conditioned deflection of incoming care

- **Operation:** ADD row.
- **Target:** `## HIBIKE-V13 behavior/gesture additions` table (l.344ff).

```markdown
| Nozomi / incoming care | Refuses to let Natsuki carry her luggage, `いらんいらん`, narrated as something she never does; earlier declines Mizore's offer (V04) and later Yuuko's barrette (V12); light affection and routine praise are accepted (`S04/P0275`; `HIBIKE-V02 / S02 / P0835-P0836`) | deflection scales with the weight of what is offered; not a blanket refuser (appraisal CANDIDATE_POLICY) | `S04/P0150-P0156`; `HIBIKE-V04 / S11 / P0126`; `HIBIKE-V12 / S02 / P0726-P0729` |
```

- **Status:** [A]; appraisal CANDIDATE_POLICY.
- **RR:** RR-14.

### BG-03 — Mask restoration and its exceptions

- **Operation:** ADD row.
- **Target:** the V09 table, after the row "re-dons cheerful reassurance immediately after crying" (l.280).

```markdown
| Nozomi | restoration is fast but imperfect: practised smile on a focal morning (S01/P0001); a smile that shows teeth (S04/P0802); flat voice at the hug (S04/P1309); Mizore sees her smile as `作り物めいている` (`HIBIKE-V08 / S01 / P0018`) [C] | the mask is readable by intimates and fails at peak load | `S01 / P0001`; `S04 / P0802; P1309`; `HIBIKE-V08 / S01 / P0018` |
```

- **Status:** [A]/[C]. Finder-only exceptions are not added: blank face (`HIBIKE-V13 / S02 / P0601`) and momentary sadness (`S02 / P1046-P1047`).
- **RR:** RR-16.

### BG-04 — V14 sleeve-tug reversal

- **Operation:** ADD row.
- **Target:** `## HIBIKE-V14 behavior/gesture additions` table (l.372ff).

```markdown
| Nozomi / Mizore | Nozomi tugs Mizore's sleeve to show her the sea | reverses the earlier direction of sleeve-tugging (Mizore → Nozomi: `HIBIKE-V04 / S11 / P0124`; `HIBIKE-V10 / S01 / P0079-P0082`); post-school touch is no longer one-directional | `HIBIKE-V14 / S07 / P0094-P0095` |
```

- **Status:** [A].
- **RR:** RR-33.

### BG-05 — Ordinary-state gestures (low weight)

- **Operation:** ADD block.
- **Target:** after the V13 table (before `### V13 Natsuki ordinary-state constraints`).

```markdown
### Nozomi ordinary-state gestures (state-tagged, low weight)

- **Shrugs** as the default response to social oddity: `HIBIKE-V02 / S03 / P0186` (verified); also `HIBIKE-V02 / S02 / P0502; P0533`, `S03 / P0135; P0153`, `HIBIKE-V09 / S04 / P1295`, `HIBIKE-V12 / S02 / P0668` (finder-reported).
- **Initiating touch with Kumiko:** shoulder taps (`HIBIKE-V02 / S02 / P0499`, finder-only; `HIBIKE-V08 / S04 / P0506`); steering her by the back (`HIBIKE-V09 / S03 / P0610-P0612`, finder-only).
- **Displacement:** yanks the curtain at reflected light (`HIBIKE-V09 / S01 / P0017`); folds her oshibori into a boat (`HIBIKE-V10 / S10 / P0084; P0101`, finder-only).
- **Care for Yuuko:** gives motion-sick Yuuko her lap (`HIBIKE-V13 / S03 / P0427`, finder-only).
- **Constraint:** none of these is sole support for a mechanism.
```

- **Status:** [A], mostly finder-observed.
- **RR:** RR-48.

## 6. MUSIC_PEDAGOGY_PERFORMANCE ledger

### MP-01 — Competence descriptors, evaluation and the Kansai external view

- **Operation:** ADD two rows; ANNOTATE one row.
- **Target:** `## HIBIKE-V09 music/pedagogy/performance update` table (l.202ff).

```markdown
| Nozomi competence and evaluation | Y3 top flute seat; Kumiko hears `芯の通った凛とした音` and improvisatory flair [C]; Hashimoto's note; Niiyama praises before the `窮屈そう` critique, which Nozomi meets with visible antagonism and then a compliant `はい`; in her own focal hearing her flute is a `悲鳴` | competence is real and externally recognized; evaluation is not one scalar; praise precedes critique | `HIBIKE-V08 / S01 / P0022`; `HIBIKE-V09 / S03 / P0179`; `HIBIKE-V09 / S04 / P0348; P0362; P0371-P0379`; `HIBIKE-V09 / S01 / P0024` |
| Nozomi at Kansai | looks straight at Taki and plays sharply in the free piece; external view only; her reaction to the result is not depicted | do not supply an interior reaction to the result | `HIBIKE-V09 / S04 / P1439` |
```

- **Annotate** the row "Negative emotion → support | Nozomi uses envy/pride as motive to support Mizore perfectly" (l.211) by appending: "single depicted occurrence; CANDIDATE_POLICY".
- **Status:** [A]/[C].
- **RR:** RR-26, RR-42, RR-19.

### MP-02 — Post-retirement coaching, repertoire and continuation

- **Operation:** REPLACE one row; ADD one row; ADD one bullet.
- **Target 1:** `## HIBIKE-V10 music / pedagogy / performance update…` table. Replace the row "**Natsuki continuation** | Post-retirement uncertainty; Nozomi frames pause/restart as permissible | … | S10" with:

```markdown
| **Natsuki continuation (S10 is Nozomi-focal)** | Natsuki voices post-retirement uncertainty to Nozomi; Nozomi frames pause and restart as permissible | Musical identity can be discontinuous in time without becoming false; Natsuki's state here is [B]/[C], not narrated interior | `HIBIKE-V10 / S10 / P0072-P0081; P0114-P0136` |
```

- **Add to the same table:**

```markdown
| **Nozomi retiree initiative** | Proposes a retiree–junior ensemble and predicts that Mizore will decline for herself; searches repertoire for an awkward instrumentation; coaches juniors | Post-retirement musical initiative and teaching without office | `S12 / P0661-P0684; P0770-P0782; P0832-P0836` |
```

- **Target 2:** `## HIBIKE-V14 …` / `### Music beyond institutional competition` (l.378ff). Add:

```markdown
- Nozomi continues flute in a university orchestra circle (V12 mainline: `HIBIKE-V12 / S02 / P0676-P0679`; V14 end-state: `HIBIKE-V14 / S07 / P0058-P0063`). Earlier, after quitting Kitauji in Y1, she joined an adult band (`HIBIKE-V13 / S02 / P0733`, retrospective). Leaving one institution did not end her playing.
```

- **Status:** [A]; Natsuki's state [B]/[C].
- **RR:** RR-28, RR-36, RR-01.
- **Erratum:** E-01 (part).

## 7. INSTITUTIONAL_STATE ledger

### IS-01 — Vice-presidency: her own account beside Asuka's; return by recognition

- **Operation:** ADD bullet (V13); ADD bullet (V02).
- **Target 1:** `## HIBIKE-V13 institutional additions…` / `### Yuuko + Natsuki - complementary leadership design`, after "Nozomi is not a simple substitute…" (l.382).

```markdown
- Nozomi's own account (retired): capable enough, but Yuuko's partner must be someone who can scold Yuuko, and she cannot; Asuka "said something similar" - `HIBIKE-V13 / S04 / P0230-P0235` [B]. Asuka's reason (an outsider who lacks shared time, `S03 / P0168-P0180`, in Natsuki's memory) and Nozomi's are compatible, not rival facts.
```

- **Target 2:** `## HIBIKE-V02 update` / `### Former-member return problem` (l.53–56).

```markdown
- Nozomi seeks return through recognition: she petitions Asuka for permission (`HIBIKE-V02 / S02 / P0536-P0551`); Asuka is `特別` because she tried to stop her quitting (`S02 / P0736-P0737`; `S03 / P0180-P0186`); she defers to Asuka's unexplained reason (`S03 / P0203-P0206`). Authorization-by-recognition is a CANDIDATE_POLICY.
```

- **Status:** [B]; policy CANDIDATE_POLICY.
- **RR:** RR-27, RR-20.

### IS-02 — Organizing without sovereignty; social persistence of the old office

- **Operation:** ADD row (V10); ADD bullet (V13).
- **Target 1:** `## HIBIKE-V10 institutional update…` table (l.262ff).

```markdown
| **Retiree initiative without office** | Nozomi, a retiree without office, proposes a retiree–junior ensemble and coaches juniors (`HIBIKE-V10 / S12 / P0661-P0684; P0832-P0836`) | Organizing capacity can operate outside formal leadership |
```

- **Target 2:** `## HIBIKE-V13 institutional additions…`, as a new subsection after the leadership-design block.

```markdown
### Nozomi - former office as social residue

- Called `部長` even outside the middle-school club (`HIBIKE-V13 / S02 / P0219-P0224`, recollection); Minami juniors still call her `部長` in Y3 and she corrects them gently (`HIBIKE-V09 / S02 / P0226-P0231`; `HIBIKE-V08 / S02 / P0295`).
- Not chosen for Kitauji office (`HIBIKE-V13 / S03 / P0168-P0180`), yet takes organizer roles after retirement: banner day (`S04/P0113-P0178`, finder-only) and the reunion (`S04/P0256`).
```

- **Status:** [A]/[B]/[C] as marked.
- **RR:** RR-28, RR-27.

## 8. Change-set index

| Entry | Ledger | Section / state | Operation | RR rows | Errata |
|---|---|---|---|---|---|
| CS-01 | CHARACTER_STATE | `NOZOMI@V02` | REPLACE, AMEND, ADD | RR-04, RR-05, RR-06, RR-25, RR-39 | E-04, E-05 |
| CS-01b | CHARACTER_STATE | Mizore V02 table, "Nozomi update" | REPLACE | RR-04 | E-04 |
| CS-02 | CHARACTER_STATE | new `NOZOMI@MS_RETROSPECTIVE` | ADD | RR-11, RR-21, RR-31 | — |
| CS-03 | CHARACTER_STATE | new `NOZOMI@Y1_RETROSPECTIVE` | ADD | RR-18, RR-21, RR-22 | — |
| CS-04 | CHARACTER_STATE | `NOZOMI@V09` | ANNOTATE, ADD | RR-19, RR-23, RR-31 | E-06 |
| CS-05 | CHARACTER_STATE | `NOZOMI@V10` | REPLACE, ADD | RR-01, RR-02, RR-12, RR-44 | E-01, E-02 |
| CS-06 | CHARACTER_STATE | `NOZOMI@V13_RETROSPECTIVE` | AMEND, REPLACE, ADD | RR-03, RR-37, RR-45, RR-46 | E-03, E-09 |
| CS-07 | CHARACTER_STATE | `NOZOMI@V13_RETROSPECTIVE` (cross-state) | ADD | RR-18 | — |
| CS-08 | CHARACTER_STATE | `NOZOMI@V08` | AMEND, ADD | RR-24 | — |
| CS-09 | CHARACTER_STATE | ordinary-life calibration | ADD | RR-35, RR-48 | — |
| CS-10 | CHARACTER_STATE | new `NOZOMI@V12_UNIV`; new `NOZOMI@V14_POSTGRAD` | ADD | RR-10, RR-33, RR-34, RR-36 | E-08 |
| RS-01 | RELATIONSHIP_STATE | V02 `Mizore ↔ Nozomi` | REPLACE, ADD | RR-04, RR-30 | E-04 |
| RS-02 | RELATIONSHIP_STATE | `MIZORE_NOZOMI@V09` | ADD | RR-17, RR-23 | E-06 |
| RS-03 | RELATIONSHIP_STATE | V13 `Nozomi <-> Mizore` | REPLACE | RR-03 | E-03 |
| RS-04 | RELATIONSHIP_STATE | new `Yuuko <-> Nozomi` | ADD | RR-02, RR-08, RR-29, RR-48 | — |
| VR-01 | VOICE_REGISTER | V02 `Nozomi` | ADD | RR-11, RR-13 | E-07 |
| VR-02 | VOICE_REGISTER | V02 `Nozomi`, bullet 1 | REPLACE | RR-12 | E-07 |
| VR-03 | VOICE_REGISTER | V12 additions, new `Nozomi` | ADD | RR-11, RR-36 | — |
| VR-04 | VOICE_REGISTER | V10 calibration row | REPLACE | RR-01, RR-02 | E-01, E-02 |
| BG-01 | BEHAVIOR_GESTURE | V09 table | ADD | RR-15 | — |
| BG-02 | BEHAVIOR_GESTURE | V13 table | ADD | RR-14 | — |
| BG-03 | BEHAVIOR_GESTURE | V09 table | ADD | RR-16 | — |
| BG-04 | BEHAVIOR_GESTURE | V14 table | ADD | RR-33 | — |
| BG-05 | BEHAVIOR_GESTURE | V13, new subsection | ADD | RR-48 | — |
| MP-01 | MUSIC_PEDAGOGY_PERFORMANCE | V09 table | ADD, ANNOTATE | RR-19, RR-26, RR-42 | — |
| MP-02 | MUSIC_PEDAGOGY_PERFORMANCE | V10 table; V14 "Music beyond institutional competition" | REPLACE, ADD | RR-01, RR-28, RR-36 | E-01 |
| IS-01 | INSTITUTIONAL_STATE | V13 leadership design; V02 return problem | ADD | RR-20, RR-27 | — |
| IS-02 | INSTITUTIONAL_STATE | V10 table; V13 new subsection | ADD | RR-27, RR-28 | — |

---

## Revision 0.2 (2026-12-06)

This section was appended in the revision round. Sections 1–8 above are unchanged and remain the record of the reviewed state (preserved byte-for-byte as `INT-NOZOMI_LEDGER_CHANGES_v0.1_REVIEWED.md`). Each entry below amends the named proposal; a reviewer applying that proposal should apply the amendment with it. **No ledger has been edited.** Rules of §1 apply. "(r)" marks a locator verified by an independent reviewer and not re-opened by me. RR rows and new occurrences are listed in `INT-NOZOMI_RECONCILIATION.md`, section "Revision 0.2".

### R2-01 — amends BG-01 (grip leakage)
- In the proposed row, replace "an object, her hair or another's wrist" with "an object, her hair or her own wrist", and replace "Mizore's wrist gripped" with "her own wrist gripped with the other hand, out of Mizore's sight, as she admits lacking talent (`HIBIKE-V09 / S04 / P1258`; Natsuki winces)".
- **Reason:** source check of P1258. The v0.1 row misstated whose wrist.
- **RR:** RR-15. **Status:** [A].

### R2-02 — amends BG-02 (incoming care)
- Delete "and later Yuuko's barrette (V12)". The V12 scene is an offer to tie her hair up, met with a hesitant reach and a decline (`HIBIKE-V12 / S02 / P0725-P0729`): a self-presentation choice, not care.
- Replace the row's mechanism wording "deflection scales with the weight…" with: "declining is conditional on recipient and stake — accountability when she has wronged the offerer (`HIBIKE-V09 / S04 / P1282; P1299; P1306`), independence against practical help (`HIBIKE-V13 / S04 / P0150-P0156`), debt avoidance toward Mizore (`HIBIKE-V04 / S11 / P0126`); light affection and routine praise are accepted".
- Add: "Mizore's disappointment at `HIBIKE-V04 / S11 / P0128` goes unremarked; whether Nozomi registers it is not shown."
- **RR:** RR-14. **Status:** [A]; criterion CANDIDATE_POLICY [D].

### R2-03 — amends BG-03 (mask restoration)
- After "a smile that shows teeth (S04/P0802)" insert "(Kumiko's narration attributes to her the belief that it reads as a smile [C]; again `S04/P1255`)".
- Add: "toward Niiyama, affect shows openly while the verbal form complies (`S04 / P0376; P0379`)", and "at graduation the mask slips in speech: an involuntary negation of Mizore's prospects said aloud to Natsuki, then regretted (`HIBIKE-V10 / S01 / P0038-P0039`)".
- **RR:** RR-16. **Status:** [A]/[C].

### R2-04 — amends CS-04 (`NOZOMI@V09`)
- In the knowledge bullet, after "that Mizore might dislike her (`S03 / P0654`)" add "— said to Kumiko; weeks earlier her focal thought was that she is surely not disliked (`S01 / P0021`) [A], so the fear is not a stable interior state".
- Add bullet: "**Salience before the crisis:** in Y1–Y3P Mizore may have been of low salience to her — `S03 / P0650` [B]; `S03 / P0651` [C]; `HIBIKE-V04 / S10 / P0043` [C, Mizore]. Indifference is barred only from Y3R onward."
- Add bullet: "**Two tracks:** a stated music-college plan (`HIBIKE-V08 / S05 / P0036-P0050`) beside actual preparation for a general university (`S03 / P0285-P0287`, finder-only [C]; `S04 / P1253`). After the crisis she tells Mizore she lacks the talent and will take the same university as Natsuki and the others (`S04 / P1257`)."
- **RR:** RR-23, RR-04. **Status:** as marked.

### R2-05 — amends CS-05 (`NOZOMI@V10`), graduation-morning bullet
- Insert at the start: "tenses at Mizore's name and involuntarily says aloud, to Natsuki, a negation of Mizore's professional prospects, then regrets it (`S01 / P0035-P0039`);".
- **RR:** RR-44. **Status:** [A] focal.

### R2-06 — amends CS-06 (`NOZOMI@V13_RETROSPECTIVE`)
- In the replacement bullet 3, replace "Later uses ordinary-friend framing in her own focal section (`S06/P0074-P0075`)" with "Later registers, in her own focal section, that the four can now choose everything as friends, felt as wonderful and slightly lonely (`S06/P0074-P0075`). The wish for ordinary friendship with Mizore is older (`HIBIKE-V09 / S03 / P0652` [B]). What is lost — the club, or her centrality to Mizore — is [G]."
- Add to the first-person note (see R2-10): V13 voices her re-presented Y2 line with `わたし` (`S03 / P0294`).
- Note: the jealousy confession to Natsuki (`S03/P0341-P0342`) is breezy and voluntary, not pressed.
- **RR:** RR-37, RR-45 (unchanged), new ordinary-friend row. **Status:** [A] focal; [B].

### R2-07 — amends CS-09 (ordinary-life calibration), sweetness bullet
- Replace with: "**Sweetness:** favours a less-sweet cream (`HIBIKE-V10 / S10 / P0001`) [A, focal]; one mild explicit remark that something was a little too sweet (`HIBIKE-V09 / S03 / P0704`); one narrated sensation of excess sweetness in an emotional beat, after which she eats the rest (`HIBIKE-V10 / S10 / P0124`, finder-only). The second is not a preference statement."
- **RR:** RR-35. **Status:** [A]/[B].

### R2-08 — amends CS-10 (university states)
- **V12 block:**
  - In "At Mizore's performance", add: "Kumiko sees a resemblance to Niiyama (`P0666`) [C]."
  - In "After Mizore's solo", delete "notes a resemblance to Niiyama (`P0721`)" (wrong locator and wrong perceiver) and add `私は……なんか、懐かしかった` (`P0720`).
  - Replace "**Deflection persists:** refuses Yuuko's barrette…" with "**Self-presentation:** Yuuko offers a barrette so she can tie her hair up (`P0725`); her hand reaches hesitantly, then withdraws (`P0726`); `いいよ。私はこのままで` (`P0727`), `これがいまの私だしね` (`P0729`). A self-presentation choice, not deflection of care."
- **V14 block:** replace "**Pair teasing:** teases the `元部長` - `S07/P0083-P0087`" with "**元部長:** admiringly calls Yuuko `さすがは元部長` (`S07/P0083`); Yuuko answers that Nozomi was a 元部長 too (`P0084`); the untagged jab at `P0085` is probably Natsuki's [D]. Re-ties her hair from a tie on her wrist (`P0077`)."
- **RR:** RR-36, RR-34, RR-14. **Status:** [A]; P0666 [C]; P0085 [D].

### R2-09 — amends RS-01 and RS-02 (Mizore ↔ Nozomi)
- **RS-01**, replacement bullet: after "her reasons differ by addressee (`S03 / P0157-P0168`)" add "— including `わたしが声かける必要ないでしょ` (`S03 / P0168`) — and a low-salience account is also supported (`HIBIKE-V04 / S10 / P0043` [C, Mizore]; `HIBIKE-V09 / S03 / P0650` [B], `P0651` [C])".
- **RS-02**, lateral-disclosure bullet: replace "rather than to Mizore" with "rather than to Mizore **before Mizore discovers the plan**; after discovery she tells Mizore she lacks the talent (`S04 / P1257`). Her own words to Kumiko are that she can talk `本音` with her (`P0839`) [B]; that Kumiko is no threat is Kumiko's inference (`P0840`) [C]; she concedes the apology belongs to Mizore (`P0838-P0839`). Rival kept: disclosure goes to whoever presses her at her low point (Natsuki sent Kumiko, `P0815`)."
- **RR:** RR-04, RR-17. **Status:** as marked; motive [G].

### R2-10 — amends VR-01 (first person and address)
- Replace the first-person bullet with: "**First person (bounded block defaults):** `わたし` in V02 speech (44 tokens), including the MS3 bus scene (`HIBIKE-V02 / S01 / P0021`), with exceptions — `私` opening the petition to Asuka (`S02 / P0536`), `うちら` in her grievance monologue (`S03 / P0149`), `うち` in a confiding aside (`S02 / P0828`); V03–V04 thin (three `わたし` tokens; `うちら` at `HIBIKE-V03 / S03 / P0101`); `うち` from V08 onward, including V13 recollections of MS and HS entry (`HIBIKE-V13 / S02 / P0306; P0349`), but `わたし` in V13's re-presented Y2 line (`HIBIKE-V13 / S03 / P0294`). Treat the shift as a volume-block convention [D], not maturation; re-quotations of V02-era lines may keep `わたし`."
- In the address bullet, add: "`私` then `わたし` within the Asuka petition (`S02 / P0536; P0544; P0551; P0732`); Kansai negation inside keigo, `…わけちゃうんです` (`S02 / P0544`)."
- **RR:** RR-11, RR-13. **Erratum:** E-07 (part). **Status:** [A] tokens; convention [D].

### R2-11 — amends VR-03 (university register)
- Add `私は……なんか、懐かしかった` (`HIBIKE-V12 / S02 / P0720`), and note that `これがいまの私だしね` declines an offer to tie her hair up (self-presentation).
- **RR:** RR-11, RR-36.

### R2-12 — amends RS-03 (V13 Nozomi ↔ Mizore)
- Append to the replacement bullet: "The re-presentation adds a witness channel only: Natsuki hears the answer as a cheerful one given to an ordinary friend (`S03 / P0295`) [C]. Its first person is `わたし` (`P0294`)."
- **RR:** RR-03.

### R2-13 — amends RS-04 (Yuuko ↔ Nozomi)
- Replace the V12 bullet with: "**V12 university:** declines Yuuko's offer to tie her hair up, after a hesitant reach (`HIBIKE-V12 / S02 / P0725-P0729`); self-presentation, not jurisdiction friction."
- In the V14 bullet, add: "admiringly calls Yuuko `さすがは元部長` (`HIBIKE-V14 / S07 / P0083`) — light spoken admiration, so the V10/S10 thought-only stance is bound to RET–GRAD; Yuuko answers that Nozomi was one too (`P0084`)."
- Add: "**Disclosure:** none to Yuuko is shown; the only tests are the Y1 query (`HIBIKE-V02 / S03 / P0163-P0168`) and the V10 thought-only stance. Treat as an evidence gap."
- **RR:** RR-29, RR-34. **Status:** [A]; gap.

### R2-14 — amends MP-01 (competence and evaluation)
- In the competence row, after "the `窮屈そう` critique" insert "(addressed to both soloists, `S04 / P0374`; specific advice aimed at Mizore, `P0377`)", and add "Y3 third-movement solo assigned to her and Mizore, skill well proven, no objection (`HIBIKE-V09 / S02 / P0092`)".
- In the Kansai row, add: "Kitauji does not advance (`S04 / P1477-P1484`)."
- **RR:** RR-26, RR-42. **Status:** [A]/[C].

### R2-15 — amends IS-01 (vice-presidency; return by recognition)
- **Target 1 bullet:** replace the text from `Asuka "said something similar"` through `P0230-P0235` [B] with "`HIBIKE-V13 / S04 / P0230-P0233` [B]; the remark that Asuka said something similar (`P0234`) is probably Natsuki's [D]".
- **Target 2 bullet:** change `S03 / P0180-P0186` to `S03 / P0178-P0186`, and add: "Asuka twice offers the advisor route and she refuses both times (`S02 / P0550-P0551; P0733-P0734`), so practical gatekeeping is rejected. The vow was made in pique (`S03 / P0180`), and she later concedes Asuka was right (`P0183`): vow-consistency is a kept rival. Asuka's own reason, told only to Kumiko, was compound and lies outside Nozomi's knowledge (`HIBIKE-V03 / S04 / P0295-P0300`)."
- **RR:** RR-27, RR-20. **Status:** [A]/[B]; policy CANDIDATE_POLICY.

### R2-16 — amends IS-02 (former office as social residue)
- Add to the V13 subsection: "In V14 Yuuko reminds the group that Nozomi was a `元部長` too (`HIBIKE-V14 / S07 / P0084`)."
- **RR:** RR-28.

### R2 index

| ID | Amends | Operation | RR | Review item |
|---|---|---|---|---|
| R2-01 | BG-01 | AMEND | RR-15 | own check |
| R2-02 | BG-02 | AMEND | RR-14 | RF-02, RF-07, RS-09 |
| R2-03 | BG-03 | AMEND | RR-16 | RF-03, RX-01, RX-07, RX-13 |
| R2-04 | CS-04 | AMEND, ADD | RR-23, RR-04 | RF-11, RX-09, RS-03 |
| R2-05 | CS-05 | AMEND | RR-44 | RX-07 |
| R2-06 | CS-06 | AMEND | RR-37 | RX-06, RF-08, RF-01 |
| R2-07 | CS-09 | REPLACE | RR-35 | RF-06 |
| R2-08 | CS-10 | AMEND, REPLACE | RR-36, RR-34, RR-14 | RF-02, RX-15, RS-04; own check |
| R2-09 | RS-01, RS-02 | AMEND | RR-04, RR-17 | RX-02, RX-09, RF-03, NR-11 |
| R2-10 | VR-01 | REPLACE, AMEND | RR-11, RR-13 | RF-01, RX-14, RS-07 |
| R2-11 | VR-03 | AMEND | RR-11, RR-36 | RF-02 |
| R2-12 | RS-03 | AMEND | RR-03 | RX optional |
| R2-13 | RS-04 | REPLACE, AMEND, ADD | RR-29, RR-34 | RF-02, RF-09, RX-15 |
| R2-14 | MP-01 | AMEND | RR-26, RR-42 | RF-10, RF-12, RS-03 |
| R2-15 | IS-01 | AMEND | RR-27, RR-20 | RF-04, RX-10, RF O-05 |
| R2-16 | IS-02 | AMEND | RR-28 | RS-04 |
