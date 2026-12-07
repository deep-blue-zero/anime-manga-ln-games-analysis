---
title: "INT-HAZUKI — proposed ledger changes for Katou Hazuki (加藤葉月)"
artifact_id: INT-HAZUKI-LEDGER-CHANGES
artifact_type: macrp_ledger_change_set
run_id: HIBIKE-MACRP-2026-12-A
participant_role: "integration author (reviser) for Katou Hazuki"
subjects: ["Katou Hazuki (加藤葉月)"]
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
created: 2026-12-06
updated: 2026-12-06
---

# INT-HAZUKI — proposed ledger changes

## 0. Scope and conventions

**What this file is.** A set of proposed, separable additions and corrections to the six mutable ledgers in `03 Longitudinal Ledgers/`. No ledger has been edited. Each entry can be accepted or rejected on its own.

**Entry fields.** Each entry gives:
- an ID;
- the target ledger and section or state;
- the operation: ADD, REVISE or ANNOTATE;
- proposed content written in that ledger's own style;
- locators;
- epistemic status;
- the row it comes from in the reconciliation register of `INT-HAZUKI_RECONCILIATION.md` (RR-NN).

**Locators** use the ledgers' form, `HIBIKE-VXX / SNN / P####`, with short cues.

**Epistemic labels:**
- [A] direct observation;
- [B] self-report;
- [C] another character's perception;
- [D] inference.

**Erratum routing.** Errata against frozen readings (E1–E4 in the reconciliation record) also need rows in the claim-revision ledger. That ledger is not one of the six, so those rows are named here but not drafted.

## 1. HIBIKE_CHARACTER_STATE_LEDGER

### LC-01 — `HAZUKI@V01`: ADD bullets

- **Target.** `## Katou Hazuki — HAZUKI@V01`, after the existing three bullets.
- **Proposed content:**

```markdown
- Beginner entry: cannot sound the trumpet at the trial; steered to tuba through Midori by Asuka while still wanting trumpet — `HIBIKE-V01 / S02 / P0326-P0332`; `HIBIKE-V01 / S02 / P0366-P0381`.
- After the festival she confesses her own pre-emptive move to Kumiko and condemns it (`つけ込んでしもうた`; `最悪の女`), then diagnoses Kumiko's unawareness (`ははーん…無自覚`) and appoints herself helper (`この葉月様が協力したろう`) — `HIBIKE-V01 / S04 / P0720-P0740`.
- Merit stance ends without blaming the winner: `べつに高坂さんが悪いわけやないやろ` — `HIBIKE-V01 / S05 / P0543`.

**Modeling rule:** her decency includes self-indictment; do not erase the manoeuvre to keep her purely generous.
```

- **Status.** [A]; [B] for the self-report at P0727.
- **Register rows.** RR-07, RR-15.

### LC-02 — `HAZUKI@V04-S05-S06`: REVISE bullet 1 and ADD

- **Target.** `### Katou Hazuki — HAZUKI@V04-S05-S06`.
- **Change.** Replace bullet 1 ("Acts on attraction despite anticipated loss rather than converting uncertainty into non-action"). Add a cross-reference note and new bullets.
- **Proposed content:**

```markdown
- **Re-presentation note:** S05–S06 retell Y1 spring events also shown in V01/S04 from Kumiko's side; the invitation scene is one occurrence (`HIBIKE-V01 / S04 / P0413-P0420` = `HIBIKE-V04 / S06 / P0061-P0067`). Count it once; the two depictions are not independent support.
- Her represented reason for withdrawing is friendship preservation and dislike of romance, not fear of losing — `HIBIKE-V04 / S06 / P0033-P0036`. Midori attacks that reason as `言い訳` / `自己満足` — `P0038-P0049`.
- Represented aversion: dragging out the same state is worse to her than romance itself — `HIBIKE-V04 / S06 / P0104`. She perceives Shuuichi's coming refusal (`P0091`) and presses through it to secure the meeting (`お願い` / `行くだけでいいから`, `P0092-P0096`); acting despite anticipated refusal is valid from this point, not from the Midori scene.
- Unheard reparative murmur after offering help: `あのとき、気ぃ遣わせてしもうたし` — `HIBIKE-V04 / S06 / P0185`.
```

- **Status.** [A] (Hazuki is focalizer).
- **Register rows.** RR-05, RR-08, RR-09, RR-13, RR-14.

### LC-03 — `HAZUKI@V07`: ADD bullets

- **Target.** `### Katou Hazuki — HAZUKI@V07`.
- **Proposed content:**

```markdown
- Under Taki's replacement offer she shifts register: `私、大丈夫です！` — `HIBIKE-V07 / S01 / P0717`; Takuya separately diagnoses `気持ちが焦ってる` — `P0740`.
- Guesses Kumiko–Shuuichi, asks once why it was hidden, then releases Kumiko (`気にせんでええって前にも言ったやろ`) — `HIBIKE-V07 / S01 / P0742-P0760`. Second occurrence of post-loss generosity (first: V04/S06).
- Knowledge boundary: she is absent when the seniors hear that `きらきら星` was her first piece — `HIBIKE-V07 / S01 / P0432-P0447`; whether she learns of it is not shown.
```

- **Status.** [A].
- **Register rows.** RR-03, RR-21, RR-38, RR-40.

### LC-04 — new `HAZUKI@V08-V09`: ADD entry

- **Target.** A new entry in the V08–V09 additions, near `MIREI@V08`.
- **Proposed content:**

```markdown
### Katou Hazuki — `HAZUKI@V08-V09`

- Laughs at the nickname pair and keeps using `みっちゃん` after Mirei refuses it to her face — `HIBIKE-V08 / S02 / P0736-P0742`; later uses `HIBIKE-V08 / S03 / P0914`; `HIBIKE-V10 / S02 / P0060`; `HIBIKE-V11 / S04 / P0059`, `P0061`.
- Jokes into Mirei's coldness toward Satsuki and is told `葉月先輩には関係ないですよね` (Mirei then apologizes) — `HIBIKE-V08 / S03 / P0543-P0550`.
- Reaches for Mirei's bell, is slapped away, turns at once to apology (`うちも怒らせたよ。どうする？`) — `P0733-P0746`; proposes a repair dinner — `P0911-P0919`. Kumiko's reading `線引きを知らない優しさ` is [C].
- Grieves Tomoe's lost last contest and their shared promise (`みんなでＡ行こうな`) — `HIBIKE-V08 / S04 / P0989`; the sacrifice reading is Natsuki's (`P0991`), not Hazuki's.
- B again below first-year Mirei; congratulates her (`やったやん`) — `P1344-P1351`.
- To her tuba seniors her polite register can become fully standard: `そんな寂しいこと言わないでくださいよ` — `HIBIKE-V09 / S04 / P0067`.

**Modeling rule:** inclusive intervention outruns her reading of a junior's boundary; repair is fast and self-initiated; merit acceptance is costly, not indifferent.
```

- **Status.** [A]; [C] for Kumiko's reading.
- **Register rows.** RR-10, RR-12, RR-18, RR-20, RR-38.

### LC-05 — `HAZUKI@V10`: REVISE bullet 3 and ADD

- **Target.** `### Katou Hazuki — HAZUKI@V10`.
- **Change.** Replace bullet 3 ("Peer correction from Kumiko/Mirei lets care become anticipatory rather than reactive") and add bullets.
- **Proposed content:**

```markdown
- Kumiko diagnoses the lag (`しっかり聞きすぎ`) — `HIBIKE-V10 / S12 / P0852-P0856`; Hazuki: `うちにはまだ難しいわ` — `P0857`. By mid-November Mirei praises long-tone sound and stable tone shape, credited to her basics advice — `P0961-P0965`. Resolution of the timing lag itself is **not shown** (OPEN).
- S02 (Hazuki focal): envies people with goals and has low motivation without a set career — `HIBIKE-V10 / S02 / P0041`; tuba only — `P0075`; tells Reina of Mirei's admiration and is privately shocked that Reina takes no pleasure in praise — `P0060-P0062`.
- S09 (Mirei focal): names and vetoes a style wish (`うちには無理やろ`), tries a partial twin-tail, pushes it onto Kumiko — `HIBIKE-V10 / S09 / P0033-P0037`.
- Kumiko's glance-reading at `HIBIKE-V10 / S12 / P0512-P0518` is Kumiko's projection; do not use it as evidence of Hazuki's romance.
```

- **Status.** [A] for S02. [C] for Kumiko's and Mirei's readings. The timing outcome is OPEN.
- **Register rows.** RR-41, RR-42, RR-19.

### LC-06 — new `HAZUKI@V11`: ADD entry

- **Target.** HIBIKE-V11 additions.
- **Proposed content:**

```markdown
### Katou Hazuki — `HAZUKI@V11`

- Vice low-brass part leader under Midori and first-year instruction officer — `HIBIKE-V11 / S02 / P0472`; `P0640-P0642`.
- First to greet the transfer student Mayu — `HIBIKE-V11 / S02 / P0145-P0155`; asks whether Mayu was an A member — `HIBIKE-V11 / S03 / P0790`.
- Rejects Mayu's offer to yield (`なんでそこで遠慮すんねん`) — `HIBIKE-V11 / S04 / P0087-P0097`; coaches Motomu to aim at Midori — `P0054-P0062`.
- Defuses Kumiko's Asuka-like questioning with touch and a joke (`聞き方怖いで、部長`) — `HIBIKE-V11 / S03 / P0883-P0893`.
- Named A after two B years; mouth trembles, tears held back, `……はい` — `HIBIKE-V11 / S04 / P0702-P0712`.

**Modeling rule:** no focalized interior in Y3; model from conduct. Office-holding does not change her register with peers.
```

- **Status.** [A]; [C] for Kumiko's narration of the B years (P0705).
- **Register rows.** RR-15, RR-18, RR-44.

### LC-07 — new `HAZUKI@V12`: ADD entry (routes erratum E1)

- **Target.** HIBIKE-V12 additions.
- **Proposed content:**

```markdown
### Katou Hazuki — `HAZUKI@V12`

- Commits to a childcare course at a short college; relief (`今日ので腹くくった`); Michie, her homeroom teacher, recommended it — `HIBIKE-V12 / S02 / P0372-P0397`.
- Raises the Taki/Mayu topic over Kumiko's explicit deflection, citing the part's future (`低音の今後に関わる`) — `HIBIKE-V12 / S03 / P0814-P0822`. Her Taki remark: he used to seem one-man, lately not; hedged — `P0816-P0818`.
- Defends the merit audition method against Midori's cohesion argument — `P0842`; then consoles Kumiko: `誰も悪くないのに問題が大きくなる` — `P0854` (speaker = Hazuki by turn continuity, address form and the `胸を張って` echo; the V12 reading's attribution to Midori is an erratum).
- Fears post-club emptiness, leans on Kumiko (`合格決まってないコンビ`) — `HIBIKE-V12 / S04 / P0249-P0264`; eve of nationals: `一昨年は見てるだけ`; `緑の境地` — `P1022-P1028`.

**Modeling rule:** merit bluntness and no-blame consolation are one sequence; do not split them across speakers.
```

- **Status.** [A]. The speaker attribution at P0854 is [D, high].
- **Register rows.** RR-04, RR-15, RR-43, RR-45.
- **Claim-revision ledger erratum row needed.** "V12 reading line 274: Midori → Hazuki (V12/S03/P0854)".

### LC-08 — new `HAZUKI@V14-END`: ADD entry (routes erratum E3)

- **Target.** HIBIKE-V14 additions.
- **Proposed content:**

```markdown
### Katou Hazuki — `HAZUKI@V14-END`

- End-state only; never backport. Open joy at a solo in a post-retirement jazz arrangement (`ソロはめっちゃうれしい`) — `HIBIKE-V14 / S14 / P0250-P0260`.
- Admission decided in December; wants a Hokkaido trip — `HIBIKE-V14 / S14 / P0080-P0090`.
- Party food: asks for filling food and brings bacon/sausage on one occasion — `HIBIKE-V14 / S02 / P0014-P0024`; `P0055-P0059` — SITUATIONAL_CHOICE, not a standing meat preference.
- Hugs Mirei with Satsuki; Mirei answers `暑いので離れてください` — `HIBIKE-V14 / S02 / P0047`.
```

- **Status.** [A]; S02 is Mirei-focal.
- **Register rows.** RR-11, RR-17, RR-30.
- **Claim-revision ledger erratum row needed.** "V14 reading lines 170 and 781: downgrade to situational choice".

## 2. HIBIKE_RELATIONSHIP_STATE_LEDGER

### LC-09 — V01 table row `Kumiko ↔ Hazuki`: ANNOTATE

- **Target.** V01 table, line 23.
- **Proposed annotation:**

```markdown
Add to the Hazuki column: "Confesses her pre-emptive move and apologizes; afterwards appoints herself helper — `HIBIKE-V01 / S04 / P0720-P0740`. The invitation scene `P0413-P0420` is re-presented from Hazuki's side at `HIBIKE-V04 / S06 / P0061-P0067`."
```

- **Status.** [A]/[B].
- **Register rows.** RR-07, RR-09.

### LC-10 — V04 delta row `Hazuki ↔ Midori`: REVISE

- **Target.** V04 delta table, line 129 ("Midori supports action without controlling outcome across S05–S06").
- **Proposed replacement:**

```markdown
| Hazuki ↔ Midori | Midori leaves the decision to Hazuki but controls its framing: attacks the friendship pretext as `言い訳`/`自己満足` — `S06 / P0038-P0049`; in Y1 she had disclosed Hazuki's crush against her protest — `HIBIKE-V01 / S04 / P0250-P0279`; overrides a low-stakes refusal (shopping) — `S09 / P0047-P0055` | Agency support with framing control; Hazuki protests Midori's disclosures and distrusts her praise yet accepts her pushes. |
```

- **Status.** [A]; [C] for the S09 purchase, which is Midori-focal.
- **Register rows.** RR-05, RR-06.

### LC-11 — new `HAZUKI_KUMIKO@V07`: ADD

- **Proposed content:**

```markdown
### Hazuki ↔ Kumiko — `HAZUKI_KUMIKO@V07`

- Hazuki guesses the hidden relationship, asks once why it was kept from her, and releases Kumiko from guilt — `HIBIKE-V07 / S01 / P0742-P0760`; then discloses her own ensemble fear to Kumiko alone — `P0781-P0805`.
- **State rule:** asymmetric concealment (Kumiko hides; Hazuki discloses) does not damage the dyad in the windows read.
```

- **Status.** [A].
- **Register rows.** RR-03.

### LC-12 — new `HAZUKI_KUMIKO@V10-V12`: ADD

- **Proposed content:**

```markdown
### Hazuki ↔ Kumiko — `HAZUKI_KUMIKO@V10-V12`

- Hazuki names Kumiko's over-consideration in her own focalization — `HIBIKE-V10 / S02 / P0024`; confides `足引っ張ってる` and receives Kumiko's timing diagnosis — `HIBIKE-V10 / S12 / P0847-P0857`.
- Asks after the president's burden — `HIBIKE-V11 / S03 / P0776`; defuses her questioning tone — `P0883-P0893`.
- Overrides Kumiko's deflection — `HIBIKE-V12 / S03 / P0819-P0821`; consoles her with a no-blame line and a shoulder grip; Kumiko cries — `P0852-P0855`.
- Leans on Kumiko as fellow undecided examinee — `HIBIKE-V12 / S04 / P0249-P0264`.
- Kumiko's readings of Hazuki conflict within one scene: `虎の尾を踏みたがる` (P0819) vs `楽天的だが馬鹿ではない` (P0848) [C]; keep both.
```

- **Status.** [A]; [C] where marked.
- **Register rows.** RR-04, RR-43.

### LC-13 — new `HAZUKI_MIREI@V08-V14`: ADD

- **Proposed content:**

```markdown
### Hazuki ↔ Mirei — `HAZUKI_MIREI@V08-V14`

- V08: nickname kept after refusal; joking intrusion rebuffed (`葉月先輩には関係ないですよね`); bell reach slapped away; Hazuki turns to apology and proposes dinner — `HIBIKE-V08 / S02 / P0736-P0742`; `HIBIKE-V08 / S03 / P0543-P0550`, `P0733-P0746`, `P0911-P0919`. Mirei tells Kumiko Hazuki is worse than her yet enjoys every day — `P0812-P0818` [C].
- V08: Hazuki congratulates A-selected Mirei across their B/A gap — `HIBIKE-V08 / S04 / P1344-P1351`.
- V10: Hazuki passes Mirei's admiration to Reina — `HIBIKE-V10 / S02 / P0060-P0062`; Mirei praises Hazuki's tone, Hazuki credits her advice — `HIBIKE-V10 / S12 / P0961-P0965`.
- V14: Mirei tolerates a hug with a dry protest — `HIBIKE-V14 / S02 / P0047`.
- **State rule:** status asymmetry runs on Mirei's side; Hazuki shows no rank defence and accepts instruction from the junior.
```

- **Status.** [A]; [C] where marked.
- **Register rows.** RR-10, RR-18, RR-19, RR-30.

### LC-14 — new `HAZUKI_MAYU@V11-V12`: ADD

- **Proposed content:**

```markdown
### Hazuki ↔ Mayu — `HAZUKI_MAYU@V11-V12`

- First greeter; introduces her to Tsubame and Kumiko — `HIBIKE-V11 / S02 / P0145-P0155`; asks her A status — `HIBIKE-V11 / S03 / P0790`; Mayu warns her about chair-tipping (`危ないよ`) — `P0777`.
- Rejects Mayu's offer to yield — `HIBIKE-V11 / S04 / P0087-P0097`; argues Mayu should hold her head up — `HIBIKE-V12 / S03 / P0844-P0846`.
```

- **Status.** [A].
- **Register rows.** RR-15, RR-35, RR-36.

### LC-15 — new `HAZUKI_TSUBAME@V10-V11`: ADD

- **Proposed content:**

```markdown
### Hazuki ↔ Tsubame — `HAZUKI_TSUBAME@V10-V11`

- Comedy companions; Hazuki hugs her — `HIBIKE-V10 / S12 / P0413-P0418`; `P0448-P0452`; Hazuki introduces her to Mayu — `HIBIKE-V11 / S02 / P0145-P0155`.
```

- **Status.** [A]. The evidence is thin.
- **Register rows.** RR-32.

### LC-16 — new `HAZUKI_MIDORI@Y3`: ADD

- **Proposed content:**

```markdown
### Hazuki ↔ Midori — `HAZUKI_MIDORI@V11-V12`

- Midori is low-brass part leader and names Hazuki vice — `HIBIKE-V11 / S02 / P0472`.
- Open merit-vs-cohesion disagreement, as in Y1 (`HIBIKE-V01 / S05 / P0514-P0546`) — `HIBIKE-V12 / S03 / P0839-P0845`; Hazuki addresses her as `パートリーダー` to recruit agreement — `P0821`.
- On the eve of nationals Hazuki measures herself against Midori's composure: `Ａになっても緑の境地には至れへんかった` — `HIBIKE-V12 / S04 / P1026`.
```

- **Status.** [A].
- **Register rows.** RR-15, RR-44.

### LC-17 — new `HAZUKI_NATSUKI-TOMOE@V08`: ADD

- **Proposed content:**

```markdown
### Hazuki ↔ Natsuki (with Tomoe) — `HAZUKI_NATSUKI@V08`

- Natsuki chops and rubs a downcast Hazuki, calls her bare `葉月`; Hazuki, polite, grieves Tomoe's lost contest; Natsuki supplies the sacrifice reading and redirects to audition practice; Hazuki accepts — `HIBIKE-V08 / S04 / P0984-P0994`. Kumiko's narration names a bond between the two as Y1 B members — `P0990` [C].
```

- **Status.** [A]; [C] where marked.
- **Register rows.** RR-37, RR-38.

## 3. HIBIKE_VOICE_REGISTER_LEDGER

### LC-18 — `Katou Hazuki — V01`: ADD bullets

- **Proposed content:**

```markdown
- Self-reference `うち`; `あたし` once at first meeting — `HIBIKE-V01 / S02 / P0023`; `アンタ` to peers — `P0029`.
- Name indifference: `加藤でも葉月でも` — `HIBIKE-V01 / S02 / P0017`.
- Protest register toward Midori: `なんでそんなこと言うん！` / `もう緑！` — `HIBIKE-V01 / S04 / P0250-P0279`.
- Mock-grandiose self-title at a turning point: `この葉月様が協力したろう` — `HIBIKE-V01 / S04 / P0739`.
```

- **Status.** [A].
- **Register rows.** RR-07, RR-20.

### LC-19 — new Hazuki cross-state register table: ADD

- **Target.** New subsection `## Katou Hazuki — V04–V14 register calibration`.
- **Proposed content:**

```markdown
| Recipient / situation | Register | Evidence | Modeling implication |
|---|---|---|---|
| Taki, under challenge | `私` + です, minimal | `HIBIKE-V07 / S01 / P0717 / 「い、いえ！ 私、大丈夫です！」` | Her Kansai base does not survive a tense authority exchange. |
| Tuba seniors (Riko) | fully standard polite | `HIBIKE-V09 / S04 / P0067 / 「そんな寂しいこと言わないでくださいよ」` | Polite register can erase the dialect entirely. |
| Natsuki, grief | polite with Kansai residue | `HIBIKE-V08 / S04 / P0989` | Mixed forms under emotion. |
| Reina | `高坂さん` (Y1) → `麗奈` (Y2) | `HIBIKE-V01 / S05 / P0543`; `HIBIKE-V10 / S12 / P0850` | Do not give Y1 Hazuki first-name familiarity. |
| Midori, needled | the disliked given name | `HIBIKE-V04 / S05 / P0128-P0129 / 「べつに、名前で呼んだだけやんか」` | Deflection by teasing when cornered. |
| Mirei | `みっちゃん`, kept after refusal | `HIBIKE-V08 / S03 / P0914`; `HIBIKE-V11 / S04 / P0061 / 「な、みっちゃん」` | Nickname persistence is a boundary signal, not just affection. |
| Kumiko (Y3) | `部長` teasing; bare `久美子` | `HIBIKE-V11 / S03 / P0885 / 聞き方怖いで、部長`; `HIBIKE-V12 / S03 / P0852` | Never `久美子ちゃん` (Midori's form). |
| Peer recruitment | `な、X` tags | `HIBIKE-V12 / S03 / P0821 / な、パートリーダー`; `P0846` | Tag-recruitment is her stance marker. |
| Turning points | mock-formal stock | `HIBIKE-V04 / S06 / P0177 / 素直になりたまえよ`; `HIBIKE-V14 / S14 / P0090 / オツですなー` | Occasional, not a constant tic. |
| High emotion | compression | `HIBIKE-V11 / S04 / P0711 / 「……はい」` | Strong feeling shortens her. |
| Own playing | joking self-deprecation | `HIBIKE-V10 / S12 / P0847-P0848` (eyes not laughing, [C]) | The joke invites contradiction. |
```

- **Negative constraints to append:**

```markdown
- Do not write Hazuki's Kansai as invariant across addressees; it thins or disappears with seniors and Taki.
- Do not let dialect density stand in for her voice; Midori, Natsuki, Riko and Takuya also speak Kansai.
```

- **Status.** [A]; [C] where marked.
- **Register rows.** RR-20, RR-21, RR-46.

## 4. HIBIKE_BEHAVIOR_GESTURE_LEDGER

### LC-20 — `### Hazuki` (V04): ADD

- **Proposed content:**

```markdown
- Steels herself with cheek slaps before exposure — `HIBIKE-V04 / S06 / P0078`; again at `HIBIKE-V07 / S01 / P0803`.
- Grabs Shuuichi's arm to override an incipient refusal — `HIBIKE-V04 / S06 / P0094`.
- Calls herself careless about clothes while tugging the hem of an unfamiliar skirt — `HIBIKE-V04 / S06 / P0107`.
```

- **Status.** [A].
- **Register rows.** RR-13, RR-24.

### LC-21 — `### Hazuki` (V08–V14): ADD

- **Proposed content:**

```markdown
- Hands-on reach for a junior's instrument bell, slapped away — `HIBIKE-V08 / S03 / P0735-P0744`; congratulatory back-pat — `HIBIKE-V08 / S04 / P1348`.
- Hugs her tuba when upset — `HIBIKE-V09 / S04 / P0066`; `HIBIKE-V10 / S12 / P0858`; taps her shoe after the timing talk — `P0862`.
- Hugs Tsubame — `HIBIKE-V10 / S12 / P0448-P0451`; arm round Kumiko — `HIBIKE-V11 / S03 / P0885-P0891`; shoulder grip — `HIBIKE-V12 / S03 / P0853`; leans on Kumiko — `HIBIKE-V12 / S04 / P0249-P0263`.
- Chair-tipping, warned by Mayu — `HIBIKE-V11 / S03 / P0776-P0777`; again in V14 — `HIBIKE-V14 / S14 / P0083-P0090`.
- Tears: open at Seira's performance — `HIBIKE-V03 / S03 / P0283`; held back at A selection (trembling mouth, one big blink) — `HIBIKE-V11 / S04 / P0710`.
```

- **Status.** [A].
- **Register rows.** RR-18.

## 5. HIBIKE_MUSIC_PEDAGOGY_PERFORMANCE_LEDGER

### LC-22 — row `Hazuki response lag` (line 229): ANNOTATE

- **Proposed annotation:**

```markdown
Append: "Hazuki finds it still hard (`うちにはまだ難しいわ`, `S12 / P0857`). By mid-November Mirei praises long tones and tone-shape stability, credited to her basics advice (`S12 / P0961-P0965`). Resolution of the timing lag is not shown."
```

- **Status.** [A]; [C] for the readings.
- **Register rows.** RR-41.

### LC-23 — row `Hazuki as rhythmic foundation` (line 163): ANNOTATE

- **Proposed annotation:**

```markdown
Append: "Takuya's diagnosis `気持ちが焦ってる` — `S01 / P0740`. The piece is named by Midori as 『トランペット吹きの休日』 — `S01 / P0953`."
```

- **Status.** [A].
- **Register rows.** RR-38.

### LC-24 — new rows: ADD

- **Proposed content:**

```markdown
| Beginner entry | Hazuki cannot sound trumpet at the trial; Kaori encourages; steered to tuba | Instrument assignment can precede desire | `HIBIKE-V01 / S02 / P0326-P0332`; `P0366-P0381` |
| Listening recalibration | Cries at Seira's national-level performance without knowing the piece; `上には上がおんねんなぁ` | Strong listening response is affective before it is technical | `HIBIKE-V03 / S03 / P0282-P0290` |
| Senior-to-junior tuba teaching | As first-year instruction officer she introduces the tuba (about 10 kg; small players manage it here) | Former beginner becomes transmitter | `HIBIKE-V11 / S02 / P0640-P0642` |
| End-state featured role | Post-retirement jazz solo; open joy | V14 only; Y1–Y3 self-minimization does not transfer | `HIBIKE-V14 / S14 / P0250-P0260` |
```

- **Status.** [A].
- **Register rows.** RR-17, RR-44.

## 6. HIBIKE_INSTITUTIONAL_STATE_LEDGER

### LC-25 — Y3 offices and audition announcement: ADD

- **Proposed content:**

```markdown
| Y3 low-brass offices | Midori part leader; Hazuki vice part leader and first-year instruction officer | Former beginner holds formal transmission roles | `HIBIKE-V11 / S02 / P0472`; `P0640` |
| Y3 audition announcement | Michie reads the roster by part; Hazuki named A after two B years | Delayed threshold-crossing is publicly marked | `HIBIKE-V11 / S04 / P0702-P0712` |
| Homeroom and career guidance | Michie, Hazuki's homeroom teacher, recommends her short college; Hazuki is grateful | Institutional care outside music | `HIBIKE-V12 / S02 / P0372-P0397` |
```

- **Status.** [A]; [B] for the recommendation, which Hazuki reports.
- **Register rows.** RR-44, RR-45.

### LC-26 — retirement timing rule: ADD (if not already recorded)

- **Proposed content:**

```markdown
| Retirement timing | Seniors retire in November if the band reaches nationals, in September if it stops at Kansai | Contest outcome sets the end of seniors' membership | `HIBIKE-V09 / S04 / P0070-P0073` |
```

- **Status.** [A]: an attributed explanation by Mirei and Takuya.
- **Register rows.** RR-17. This is context for Hazuki's denial of her seniors' graduation.

### LC-27 — member perception of the Y3 audition system: ADD

- **Proposed content:**

```markdown
| Member perception of Y3 selection | Hazuki: this year's Taki seems odd, no longer one-man (hedged); she defends the merit method against cohesion; Midori blames Taki's handling | Member critique and member endorsement of the same system coexist | `HIBIKE-V12 / S03 / P0814-P0818`; `P0839-P0845` |
```

- **Status.** [A].
- **Register rows.** RR-16.
