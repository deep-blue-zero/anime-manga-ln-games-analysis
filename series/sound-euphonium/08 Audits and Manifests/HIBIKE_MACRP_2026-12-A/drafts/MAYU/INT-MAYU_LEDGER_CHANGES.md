---
title: "INT-MAYU proposed ledger change set — Kuroe Mayu (黒江真由), run HIBIKE-MACRP-2026-12-A"
artifact_id: INT-MAYU-LEDGER-CHANGES
artifact_type: macrp_ledger_change_set
run_id: HIBIKE-MACRP-2026-12-A
participant_id: INT-MAYU
participant_role: "integration author (reviser), wave 2"
subject: "Kuroe Mayu (黒江真由)"
target_ledgers:
  - 03 Longitudinal Ledgers/HIBIKE_CHARACTER_STATE_LEDGER.md
  - 03 Longitudinal Ledgers/HIBIKE_RELATIONSHIP_STATE_LEDGER.md
  - 03 Longitudinal Ledgers/HIBIKE_VOICE_REGISTER_LEDGER.md
  - 03 Longitudinal Ledgers/HIBIKE_BEHAVIOR_GESTURE_LEDGER.md
  - 03 Longitudinal Ledgers/HIBIKE_MUSIC_PEDAGOGY_PERFORMANCE_LEDGER.md
  - 03 Longitudinal Ledgers/HIBIKE_INSTITUTIONAL_STATE_LEDGER.md
reconciliation_record: drafts/MAYU/INT-MAYU_RECONCILIATION.md
created: 2026-12-06
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
---

# INT-MAYU proposed ledger change set

## 1. Scope and rules

- **No ledger has been edited.** These are proposals for the acceptance tranche.
- **Each entry is separable.** It can be accepted, revised or rejected without the others. Where two entries touch the same bullet, the dependency is stated.
- **Operations:**
  - ADD: a new bullet or row.
  - REVISE: replace an existing bullet or row, quoted in "Current" so the change is auditable.
  - CORRECT-LOCATOR: change a citation only.
  - NOTE: an annotation that leaves the existing text in place.
- **Content style** follows each target ledger's existing conventions: bold-label bullets with backticked locators in the character-state, behavior and V12 sections; tables in the V14 sections; numbered items in the V11 institutional section.
- **Labels in content:**
  - [A] direct observation;
  - [B] the subject's self-report;
  - [C] another character's perception;
  - [D] analytical inference;
  - [G] unresolved.
  OBSERVED and CANDIDATE_POLICY label mechanisms. Nothing is proposed as PROMOTED_POLICY.
- **Row references** point to the reconciliation record's §3 (R-nn) and §5 (E-nn). OCC IDs point to its §2.
- **Frozen readings and the V11–V12 checkpoint are not targets.** Where they are in error, these entries carry the correction into the mutable ledger and cite the erratum candidate.

## 2. HIBIKE_CHARACTER_STATE_LEDGER.md

### C-01 — `MAYU@V11`: REVISE "Biography", REVISE "Core defensive strategy", ADD "Environment choice" detail and "Membership wish"

- **Target:** the `### Kuroe Mayu — MAYU@V11` block.
- **Current:**
  - "Biography: repeated moves create high social adaptability; standard Japanese is portable, and local/dialect performance can be playful rather than identity inconsistency."
  - "Core defensive strategy: when her competence threatens cohesion, reduce her own claim before demanding the group absorb conflict. …"
- **Proposed content:**

```markdown
- **Biography:** repeated moves follow her father's postings; standard Japanese is her **family register** (`両親が標準語で話すから`) - `HIBIKE-V11 / S02 / P0183-P0197`. Social adaptiveness is a compatible reading, not the stated reason. A Hakata line is performed once, on request, credited to a former classmate - playful, not a false self - `S02 / P0193-P0196`.
- **Environment choice:** chose the strongest available band so she can keep liking music (`好きなものを好きでいられる環境`), dislikes long exposure to poor playing, and had asked to finish all three years at Seira - `S02 / P0821-P0828` [B]. P0821 is listed in the V11 locator index but was not interpreted.
- **Membership wish:** wants to be an A-member again and worries whether she will be useful - `S03 / P0791-P0793` [B]; glad Kanade also passed - `S04 / P0765-P0775`.
- **Core competitive policy - offer, don't act:** when her success could displace a valued long-standing member (observed only with Kumiko), she competes fully in action but offers in speech to withdraw or swap, routed to that person; never unilateral. Her stated criterion is others' happiness in the current institution: at Seira full effort was "correct" because it pleased everyone - `S04 / P0083-P0101`; `S04 / P0558-P0568` [A/B]. OBSERVED; prediction CANDIDATE_POLICY.
```

- **Locators:** as above (OCC-010, 012, 018, 022, 027, 031).
- **Status:** [A]/[B]; the mechanism is OBSERVED / CANDIDATE_POLICY.
- **Rows:** R-03, R-16, R-17, R-32. Related: E-06 (checkpoint frozen rule, not edited).

### C-02 — `MAYU@V12`: REVISE "Attachment strategy", REVISE "Belonging", ADD "Persistence against prohibition" and "Instrumental results"

- **Target:** the `### Kuroe Mayu - MAYU@V12` block.
- **Current:**
  - "Attachment strategy: broad connection and low exclusivity are supported by transfer history and Liz interpretation - `HIBIKE-V12 / S02 / P0559-P0599`."
  - "Belonging: accepts final full-participation norm and becomes visibly included in the group photograph - `HIBIKE-V12 / S04 / P0792-P0843`."
- **Proposed content:**

```markdown
- **Attachment strategy:** broad, low-exclusivity connection; Liz is `欲張り` for fixing on one bird - `HIBIKE-V12 / S02 / P0587-P0589`. On moving she reports pleasures and denies dislike - `S02 / P0563-P0565` [B]; against this, she had asked to stay at Seira (`HIBIKE-V11 / S02 / P0821`) and later grieves lapsed friendships (`HIBIKE-V14 / S09 / P0005-P0006; P0107-P0108`). Keep "enjoys moving" as self-report with counter-evidence [G], not fact.
- **Persistence against prohibition:** after Kumiko's explicit `二度とそういうこと言わないで` - `S03 / P0518-P0533` - she offers again silently with a hand stroke (`S03 / P0766-P0775`), at the festival (`S04 / P0115-P0142`) and at the stair landing (`S04 / P0339-P0395`). A refusal ends an offer within the scene but not across scenes [A]. No further offer within name-hit coverage after `S04 / P0395`; cause [G].
- **Participation and the speech:** auditions fully in all three auditions without any special norm. Kumiko's pre-audition speech is framed as her own possibly selfish hope (`S04 / P0808`); Mayu is seen observing (`S04 / P0804`) and her response is not shown. National-audition effort is attested by Shuuichi's report (`S04 / P0848`), Kumiko's unheard belief (`S04 / P0851; P0873`) and Mayu's later self-report (`HIBIKE-V14 / S10 / P0046-P0048`) [C/B].
- **Belonging:** enters the group photograph only after declining, being pulled in and asking whether her presence would make the others happy (`S04 / P0826-P0837`); aversion persists afterwards (`S04 / P1092`) [A].
- **Instrumental results:** contest results matter to her as making a happy ending and reunion likelier - `HIBIKE-V14 / S06 / P0089-P0095` [B] (story-concurrent with this state).
```

- **Locators:** OCC-040, 046, 050, 054, 055, 060, 061, 062, 063, 066; concurrent OCC-048.
- **Status:** [A]/[B]/[C]; the unresolved items are marked.
- **Rows:** R-05, R-06, R-11, R-12, R-31. Errata: E-04, E-05.
- **Dependency:** none. The "Belonging" revision can be taken alone.

### C-03 — ADD cross-state mechanism row "Persistence asymmetry"

- **Target:** a row in the `MAYU@V14_RETROSPECTIVE / POST_COMPETITION` table, or a bullet in `MAYU@V12` if the ledger prefers per-state placement.
- **Proposed content (table row):**

```markdown
| Persistence asymmetry | Drops self-benefiting asks at the first refusal (Agata invitation, the song title, the 愛してる game) but persists with self-lowering proposals (offers to yield, photo and gift refusals) and with the claim that her wish to support Kumiko is real; self-exclusion breaks under a concrete reciprocal offer, a physical pull or insistence | `HIBIKE-V11 / S04 / P0259-P0268; P0993-P1022`; `HIBIKE-V14 / S14 / P0675-P0694`; `HIBIKE-V12 / S04 / P0339-P0395; P0826-P0837`; `HIBIKE-V14 / S14 / P0857-P0874` | CANDIDATE_POLICY [D]; about a dozen occurrences, V11 to V14 |
```

- **Status:** [D] CANDIDATE_POLICY.
- **Row:** R-07 (with R-29 for the Agata correction).

### C-04 — ADD state-boundary and knowledge note for the V12 end of Kumiko's third year

- **Target:** after the `MAYU@V12` block, as a new sub-block.
- **Proposed content:**

```markdown
### Kuroe Mayu - `MAYU@V12` sub-states (state-addressable)

| Sub-state | Opens | Closes | Knowledge added |
|---|---|---|---|
| `MAYU@V12_KANSAI_SOLOIST` | named Kansai soloist - `HIBIKE-V12 / S03 / P0436-P0441` | national audition result - `S04 / P0862-P0881` | Kumiko is hurt and forbids offers (`S03 / P0518-P0533`); Kanade's motive questions on the same camp night (`HIBIKE-V14 / S06 / P0056-P0109`); Kumiko demands a fair full contest (`S04 / P0339-P0395`); hears the speech (`S04 / P0804`) |
| `MAYU@V12_NATIONAL_A` | national result | gold-day reconciliation - `HIBIKE-V14 / S10 / P0063-P0087` | Her "heat" account to Kanade is given **after the national audition result and before nationals**, in a chance corridor meeting (`HIBIKE-V14 / S10 / P0019-P0062`); Kanade's later 強欲 reading, apology and `真由先輩` (`S10 / P0068-P0087`) |

**Constraint:** V14 S06 and the S10 corridor recollection are story-concurrent with V12; the S10 gold-day repair is valid only from the gold day and must not be backported.
```

- **Status:** [A] for the boundaries; the knowledge entries are [A]/[C].
- **Rows:** R-01, R-50. Erratum: E-07 (V14 reading §13 chronology).

### C-05 — `MAYU@V14_RETROSPECTIVE / POST_COMPETITION`: REVISE row "Ordinary future"

- **Current:** "| Ordinary future | Wants a partner, clothing, trivial friendship talk, and may continue euphonium | `S14/P0821-P0848` | High for present desires, not guaranteed outcomes |"
- **Proposed content:**

```markdown
| Ordinary future | Wants trivial friendship talk with Kumiko (romance, comedians, small things) because it makes a friendship feel real; mild wish for a partner at university; floats continuing euphonium **only after Kumiko says she may continue**; continuity with her V11 plan of a Tokyo university and living alone, carried through to a first-choice pass after a Tokyo exam | `S14/P0821-P0848` (continuing at `P0825`); `HIBIKE-V11 / S04 / P0127-P0131`; `S14/P0083; P0317; P0391; P0476` | High for stated present desires; the continuing-music wish is responsive, not self-initiated |
```

- **Status:** [B]/[A]. The S14 exam locators were inspected by specialists, not by me.
- **Rows:** R-25, R-58. Erratum: E-13.

### C-06 — `MAYU@V14_RETROSPECTIVE / POST_COMPETITION`: NOTE on row "Learned conflict repair"

- **Proposed content (appended to the constraint cell):**

```markdown
REVEALED_NOT_NEW: dated to grade 6; the same "tell me and I'll fix it" offer appears at Kitauji before this disclosure - `HIBIKE-V11 / S04 / P1035-P1042` (`私、全部直すから`) - and on the Kansai camp night - `HIBIKE-V14 / S06 / P0071-P0076`. Inhibited when no concrete request is given; does not extend to requests that would require her to stop lowering herself.
```

- **Status:** [A]; the mechanism is CANDIDATE_POLICY.
- **Rows:** R-02, R-18.

### C-07 — `MAYU@V14_RETROSPECTIVE / POST_COMPETITION`: REVISE row "Rule adoption"

- **Current:** "| Rule adoption | Seira friends tell her she should choose her own friends; Mayu adopts the new rule because trusted peers say it is right | `S09/P0097-P0106` | High |"
- **Proposed content:**

```markdown
| Rule adoption | Aware that following one person's rule clashes with another's (`S09/P0102`); adopts the Seira friends' rule because it matches her own prior principle of treating boys and girls alike, while keeping an unspoken reservation (`S09/P0106`). **Bound:** a stated rule does not override a valued person's perceived distress - Kumiko's explicit prohibition is followed by further offers (`HIBIKE-V12 / S03 / P0518-P0533`, then `P0766-P0775`; `S04 / P0115-P0142; P0339-P0395`); rules about her value order (Seira's 向上心 criticism) are not adopted | `S09/P0097-P0106`; as cited | High for S09; CANDIDATE_POLICY for transfer |
```

- **Status:** [A]/[D].
- **Rows:** R-05, R-08. Erratum: E-09 (V14 reading §12.3).

### C-08 — `REINA@V14_POSTGRAD`: CORRECT state placement of the "Photo/Mayu state" bullet

- **Current:** "Photo/Mayu state: unusual embarrassment and wish that Kumiko not see the photo are direct; exact reason remains underdetermined - `S04/P0065-P0069`."
- **Proposed operation:** move the bullet out of `REINA@V14_POSTGRAD`. V14 S04 is a club-season lunch in Kumiko's third year: a career session at `S04/P0009`, with practice afterwards. File it under a Mayu club-season item, with a pointer left in Reina's V14 club-season material if the ledger keeps one.
- **Proposed content:**

```markdown
- **Photo refusal (club season, Reina-focalized):** firm `私はいいよ` at a lunch photo, overridden by Midori; embarrassment and the wish that Kumiko not see the photo are Reina's perception; cause [G]. Order relative to the V12 S04 group photo is unresolved - `HIBIKE-V14 / S04 / P0060-P0069`; club-season placement `S04 / P0009`.
```

- **Status:** [A]/[C].
- **Row:** R-57. Erratum: E-10.

### C-09 — `MAYU@V14_RETROSPECTIVE / POST_COMPETITION`: NOTE on row "Agency reclassification"

- **Proposed content (appended):**

```markdown
Kanade's stated warrant is the **result** (subdued by the outcome), not agreement with Mayu's method, which she still finds hard to understand - `S10/P0045; P0076-P0077`. Treat the reclassification as Kanade's re-reading of a largely stable Mayu, not as a Mayu development.
```

- **Status:** [C]/[D].
- **Rows:** R-51, R-61.

### C-10 — `MAYU@V14_RETROSPECTIVE / POST_COMPETITION`: REVISE row "Receiving care"

- **Proposed content:**

```markdown
| Receiving care | Souvenirs are things bought for other people; buys none for herself and declines a share (`気を遣わないで`); declines a whole snack because of dinner, then accepts half when Kumiko frames it as a return for Mayu's souvenir | `S14/P0475-P0493`; `S14/P0857-P0874` (reciprocity at `P0872`) | High; the override is reciprocal framing, not persuasion alone |
```

- **Status:** [A]. `P0475-P0493` is specialist-inspected (OCC-083); `P0857-P0874` was verified.
- **Row:** R-60 (with R-07).

### C-11 — ADD Mayu negative constraints (all states)

- **Target:** a closing bullet list after the V14 Mayu formulation.
- **Proposed content:**

```markdown
**Mayu negative constraints (evidence-backed limitations):** no overt anger, retaliation, sarcasm or irony toward peers despite real provocations; no unilateral withdrawal or shown underperformance in any audition; no office-seeking; no triumph at winning or resentment at losing; no romantic targeting; no pressing of self-benefiting invitations after refusal. **Abstain:** cause of photo aversion; what ended the offers; Kitauji interior; her appraisal of Kanade; adult life; written register; family and teacher dialogue.
```

- **Status:** OBSERVED limitations; the abstentions are evidence gaps.
- **Rows:** R-03, R-09, R-31, R-41, R-53.

## 3. HIBIKE_RELATIONSHIP_STATE_LEDGER.md

### C-13 — `Kanade <-> Mayu — V11`: ADD bullets

```markdown
- Kanade proposes `黒江先輩` herself at first contact (`HIBIKE-V11 / S02 / P0811`, specialist-inspected) and refuses Mayu's later given-name invitation (`S03 / P0227-P0248`); the distance is Kanade-authored.
- Kanade is the most frequent trigger of Mayu's candid-statement norm-checks (`私、変なこと言ったかな`-type): `S03 / P0836; P0838`; `S04 / P1039`. Mayu keeps the content and takes Kanade's irony literally (`S03 / P0840`; `S04 / P0774`).
- Kanade's merit argument and handshake close Mayu's second offer to yield (`S04 / P0558-P0568`).
```

- **Status:** [A] (P0811 is [A] by specialist inspection).
- **Rows:** R-39, R-55.

### C-14 — ADD `Kanade <-> Mayu — V12` and extend `Kumiko <-> Mayu` (V12)

```markdown
### Kanade <-> Mayu — `V12` (Kumiko-focalized, with V14 S06 same-day interior)

- On the Kansai-result camp night Mayu sits close, asks what Kanade thinks of her and offers to change; Kanade gives no concrete request, answers with polite advice to stay as she is (sincere or brush-off [G]) and learns Mayu's reunion/happy-ending motive - `HIBIKE-V14 / S06 / P0056-P0109`.
- To Kumiko (Mayu absent), Kanade calls Mayu's offers an insult to Kumiko and Kitauji and admits she dislikes but recognizes her - `HIBIKE-V12 / S04 / P0396-P0447` [C].
- In the group photo Kanade answers "Kumiko would be pleased" for Kumiko, not for herself - `S04 / P0835`.
- No offer by Mayu to yield her A place to Kanade appears within name-hit coverage after Kanade's Kansai cut (opportunity note) [D].
```

Additions to `Kumiko <-> Mayu` (V12):

```markdown
- Kumiko forbids further offers (`S03 / P0518-P0533`); Mayu persists across scenes (`S03 / P0766-P0775`; `S04 / P0115-P0142; P0339-P0395`).
- At the stair landing Mayu returns the question of Kumiko's own real feeling and leaves (`S04 / P0377-P0390`); Kumiko later admits to herself an unacknowledged hostility (`S04 / P0441`).
- In the bath Kumiko recognizes Mayu's elicitation as **her own** technique (`S03 / P0195`); influence effect real, intent unsupported.
```

- **Status:** [A]/[C]/[D] as marked. OCC-056 was not read by me; it was inspected by two specialists.
- **Rows:** R-22, R-23, R-30, R-52, R-56.

### C-15 — `Kanade <-> Mayu - V14`: ADD bullets

```markdown
- The "how serious were you" interrogation is a recollection set after the national audition result and before nationals; Mayu passes by chance (`たまたま`) while Kanade practises - `HIBIKE-V14 / S10 / P0019-P0022`. Not a post-gold exchange.
- On the gold day Mayu asks whether Kanade never came to like her (`S10 / P0072`); Kanade's stated warrant for apology is the result (`S10 / P0076-P0077`); Mayu accepts the handshake and `真由先輩` with a strong grip and a bursting smile (`S10 / P0083-P0086`, Kanade's perception).
- Ririka's hearsay of a wordless handshake (`HIBIKE-V12 / S04 / P1215`, `らしい`) conflicts in detail with the depicted exchange; minor, possibly partial hearsay [G].
- Mayu's interior toward Kanade is never focalized (S09 has no Kanade): an evidence gap, not a neutral default.
```

- **Status:** [A]/[C]/[G].
- **Rows:** R-01, R-27, R-28, R-51, R-53.

### C-16 — `Kumiko <-> Mayu - V14_POST_COMPETITION`: ADD bullets

```markdown
- Kumiko finds Mayu `わかりやすい` and recognizes she had over-read her inside the contest frame - `S14/P0846-P0848`; reverses Kumiko's earlier "cannot read her" reports (`HIBIKE-V11 / S03 / P0796`; `S04 / P0563`). Kumiko's re-reading, not Mayu's change.
- The half-share is framed by Kumiko as a return for Mayu's souvenir - `S14/P0872`.
- Mayu floats continuing euphonium only after Kumiko says she may continue - `S14/P0825`.
```

- **Status:** [A]/[C].
- **Rows:** R-58, R-59, R-60.

## 4. HIBIKE_VOICE_REGISTER_LEDGER.md

### C-17 — Mayu (V11 section): REVISE bullet 1, ADD bullet

- **Current:** "Portable controlled standard Japanese; frequent soft questions, self-minimizing offers, and concern about imposition."
- **Proposed content:**

```markdown
- Plain standard Japanese stated as her **family register** (`両親が標準語で話すから`, `HIBIKE-V11 / S02 / P0185`); "socially adaptive/portable" (method note) is a compatible rival reading, not the stated reason. First person `私` throughout; never `あたし`/`うち`. One stray Kansai-type token (`最後の年やし`, `S03 / P0793`) - hypothesis: convergence or authorial slip; not dialect.
- Plain-worded evaluation without irony is already present in V11: `たかが部活なんだし` (`S03 / P0832`), which Kumiko explicitly reads as not irony (`S03 / P0833`); dislike of long exposure to poor playing (`S02 / P0826`). Extends the V12 "softness does not imply conceptual submission" back to V11.
```

- **Status:** [A]/[B]; the rival interpretation is noted. The first-person claim rests on a specialist's concordance.
- **Rows:** R-32, R-34, R-40.

### C-18 — ADD "Mayu address by addressee" (all states)

```markdown
### Mayu - address and politeness by addressee (V11-V14)

| Addressee | Mayu's form | Register |
|---|---|---|
| Kumiko | `久美子ちゃん` from first conversation | plain |
| Kanade | `あなた` before learning her name, then `奏ちゃん` | plain |
| Reina, Midori, Hazuki, Tsubame; juniors | `〜ちゃん` | plain; task imperatives to juniors softened with `ね` |
| Boys | `〜君` | plain |
| Hashimoto (adult guest instructor) | — | `です/ます` (`HIBIKE-V14 / S14 / P0778; P0786`) |
| Taki | roll-call `はい` only | — (gap) |
| Self-introduction | `黒江真由です` | polite |

How others address her: Kanade `黒江先輩` → `真由先輩` from the gold day (`HIBIKE-V14 / S10 / P0085`); Reina `黒江さん` early V11, then `真由ちゃん`; juniors `真由先輩`; Shuuichi `黒江`.
```

- **Status:** [A] (specialist concordance; spot-checked).
- **Row:** R-35.

### C-19 — ADD "Mayu speech-act templates and near-miss traps"

```markdown
- **Permission-framed requests:** `〜ていい(かな)？` / `〜しない？` to join (e.g., `HIBIKE-V11 / S04 / P0259; P0272`; `HIBIKE-V12 / S03 / P0530`; `HIBIKE-V14 / S04 / P0010`); on refusal `そっか`, accepting the stated reason.
- **Receipt refusal:** `私は` + `いい/大丈夫/遠慮` + reason (+ thanks) - photo, snack, souvenirs (`HIBIKE-V12 / S04 / P0829`; `HIBIKE-V14 / S04 / P0066`; `S14 / P0858; P0490`); yields to reciprocal framing or insistence.
- **Candid statement + norm-check, no retraction:** `私、変なこと言ったかな`-type. Addressees: Kanade 3 (`HIBIKE-V11 / S03 / P0836; P0838`; `S04 / P1039`), Midori and the group 1 (`S04 / P0091`), Kumiko 1 (`HIBIKE-V12 / S04 / P0135`).
- **Right-dislocation and reported evaluation:** `同窓会に呼ばれたいんだ、私` (`HIBIKE-V14 / S06 / P0089`); `これは先輩の受け売り` (`HIBIKE-V11 / S03 / P1157`).
- **Near-miss traps:** dialect density, keigo to juniors or Kanade, surname/さん to peers, irony, competitive talk, long therapeutic reassurance, a calculating inner voice. No written voice exists - do not synthesize one.
```

- **Status:** [A]; templates are OBSERVED. `HIBIKE-V14 / S14 / P0490` and `HIBIKE-V11 / S03 / P1157` are specialist-inspected (the latter's phrase location confirmed by a locator-only search); the others were verified.
- **Rows:** R-37, R-39, R-41.

### C-20 — Mayu (V14 section): REVISE bullet 1

- **Current:** "Standard-Japanese accommodation and self-modification offers predate Kitauji; S09 confirms developmental continuity rather than a third-year tactic - `HIBIKE-V14 / S09 / P0017-P0092`."
- **Proposed content:**

```markdown
- Self-modification offers predate Kitauji; S09 confirms behavioral continuity rather than a third-year tactic - `HIBIKE-V14 / S09 / P0017-P0092`. S09 contains no register or dialect observation; her standard Japanese is attested as the family register at `HIBIKE-V11 / S02 / P0185`.
- Under Kanade's interrogation (`S10 / P0019-P0062`, Kanade-focalized) her turns lengthen and `ね` nearly disappears; she evades a motive question (`聞かなくてもいいんじゃないかなぁ`) and then falls silent.
```

- **Status:** [A]/[C]. The second bullet rests on specialist counts.
- **Rows:** R-36, R-47. Erratum: E-12.

## 5. HIBIKE_BEHAVIOR_GESTURE_LEDGER.md

### C-21 — V11 table: CORRECT-LOCATOR for the Mayu photography row

- **Current:** "| Mayu | photographs others extensively, avoids own image | … | `S04 / P0130-P0210` |"
- **Proposed:** replace the locator with `S04 / P0483-P0520` (aversion cue at `P0517-P0520`). `S04 / P0130-P0210` is career talk and other material.
- **Status:** CORRECT-LOCATOR.
- **Row:** R-15. Erratum: E-02. E-01 and E-03 share the pattern in the frozen V11 reading.

### C-22 — V12 bullets: REVISE "Group photo"; ADD persistence evidence

- **Current:** "Group photo: Mayu moves from behind the camera into visible group inclusion - `S04/P0823-P0843`."
- **Proposed content:**

```markdown
- **Group photo:** inclusion is negotiated - `私は遠慮しておくよ`, a physical pull, then the conditional question whether her presence would make the others happy - `S04/P0826-P0837`; aversion persists afterwards (awkward smile, `S04/P1092`); she is also absent from the club photos on the wall (`S04/P0133`). Cause of the aversion remains OPEN.
```

- **Status:** [A].
- **Row:** R-09.

### C-23 — ADD Mayu microbehavior rows (V11–V14)

```markdown
| Mayu / touch | initiates touch overwhelmingly toward Kumiko (sleeve and hem tugs, finger holding, arm grip, hand stroke with a silent swap offer, shoulder); Kumiko's pull-back or discomfort does not stop it in the moment | intimacy-seeking; misses discomfort; do not transfer the intensity to juniors or boys | `HIBIKE-V12 / S02 / P0571-P0584`; `S03 / P0048; P0176-P0179; P0766-P0775`; `S04 / P0391` |
| Mayu / question gesture | head tilt (`小首を傾げる`) accompanies questions across all states (about 17 occurrences, specialist count) | most reliable nonverbal marker of her questions | e.g., `HIBIKE-V11 / S03 / P0833`; `HIBIKE-V14 / S14 / P0779` (specialist list, S-VOX-MAYU) |
| Mayu / instrument | hugs her instrument before performances; careful handling | attachment to the instrument as performance ritual | `HIBIKE-V11 / S04 / P1155`; `HIBIKE-V14 / S14 / P0465; P0812` |
| Mayu / under interrogation | grips her own upper arm, fingertips to her mouth, toe tap (Kanade's perception) | stress visible in body while speech stays calm | `HIBIKE-V14 / S10 / P0023; P0036; P0039` |
```

- **Status:** [A]/[C]. The head-tilt count and some locators were inspected by specialists only.
- **Row:** R-45.

### C-24 — ADD row "Mayu / seeking out" with an exclusion

```markdown
| Mayu / seeking out | goes to someone practising or alone (caught listening; `やっぱりここにいたね`; night walk to Kanade) | approach as care and curiosity | `HIBIKE-V11 / S04 / P0993`; `HIBIKE-V12 / S04 / P0340`; `HIBIKE-V14 / S06 / P0065`. **Not** `HIBIKE-V14 / S10 / P0020`: there she passes Kanade by chance (`たまたま`) |
```

- **Status:** [A].
- **Row:** R-46.

### C-25 — ADD row "Mayu / reading hesitation"

```markdown
| Mayu / reading hesitation | registers overt dismay and asks about it (`ダメ、かな？`), but proceeds over a hesitant yes and accepts a stated excuse that is in fact a lie | takes affirmatives and stated reasons at face value | `HIBIKE-V11 / S04 / P0259-P0274` |
```

- **Status:** [A]/[D].
- **Rows:** R-29, R-38.

## 6. HIBIKE_MUSIC_PEDAGOGY_PERFORMANCE_LEDGER.md

### C-27 — "Kumiko <-> Mayu duet as social-performance coupling": ADD bullet

```markdown
- The frame `あうんの呼吸` is **Mayu's** proposal (`S14/P0786`), adopted by Hashimoto (`S14/P0788`) after his own diagnosis `遠慮がち / よそよそしい` (`S14/P0783`).
```

- **Status:** [A].
- **Row:** R-13. Erratum: E-08 (V14 reading l.527). The existing ledger bullet crediting Hashimoto with the 遠慮がち diagnosis is correct and should stay.

### C-28 — "Music beyond institutional competition": REVISE the Mayu clause; ADD post-retirement playing note

- **Current:** "Mayu may also continue; Midori chooses nonprofessional music; …"
- **Proposed content:**

```markdown
- Mayu floats continuing euphonium only after Kumiko says she may continue (`S14/P0825`) - a responsive, not self-initiated, inclination. Midori chooses nonprofessional music; Natsuki/Yuuko move into light music; Reina remains professional-track.
- Mayu reports that her own playing has deteriorated and apologizes for holding the duet back (`S14/P0457-P0464`, self-report); Kumiko hears her tone as stable and brilliant (`S14/P0585`); Taki finds both euphonium entrances too cautious (`S14/P0582`). Compatible readings: her own standard versus a listener's impression, against the volume's general post-break decay.
```

- **Status:** [A]/[B]/[C].
- **Rows:** R-26, R-58. Erratum: E-13.

### C-29 — V12 section: ADD "National audition evidence class"

```markdown
### Mayu's national audition - evidence class

- Mayu's full effort is attested indirectly: Shuuichi reports her practising (`HIBIKE-V12 / S04 / P0848`); Kumiko believes it without hearing her (`S04 / P0851; P0873`); Mayu later says she did not hold back but lacked Kumiko's heat for that soli with Reina, and guesses that is what Taki heard (`HIBIKE-V14 / S10 / P0046-P0048`, Mayu's theory of Taki). She mouths `おめでとう` to Kumiko at the result (`S04 / P0881`).
```

- **Status:** [C]/[B].
- **Row:** R-12.

### C-30 — V11 table: ADD Mayu soli-practice row

```markdown
| Mayu soli practice | self-initiated soli trading with Kumiko, playing the trumpet line opposite her; visible joy afterwards; later asks to be corrected | `HIBIKE-V11 / S04 / P0270-P0290; P1035-P1042`; capacity and pleasure in the featured line coexist with offers to yield |
```

- **Status:** [A].
- **Rows:** R-18; R-37 and R-38 (both include OCC-025, this practice scene).

## 7. HIBIKE_INSTITUTIONAL_STATE_LEDGER.md

### C-31 — V12 "Participant-authored stake": NOTE on bullet 2

- **Current:** "Kumiko's final speech makes full participation the publicly owned Team Oumae/Kitauji norm while naming it as her own institutional preference - `S04/P0792-P0818`."
- **Proposed content (appended note):**

```markdown
- **Note (Mayu):** the speech is framed as possibly Kumiko's own selfish hope (`S04/P0808`). Mayu is seen observing (`S04/P0804`); her response is not shown, and her full participation predates the speech (all three auditions). Do not cite this speech as the cause of Mayu's participation or as her acceptance of a norm.
```

- **Status:** [A].
- **Row:** R-12. Erratum: E-05.

### C-32 — V11 item 8: NOTE (confirmation and office)

```markdown
- Confirmed: Mayu approves of Seira's per-competition auditions and reports them (`HIBIKE-V11 / S03 / P0785-P0789`); Team Oumae decides. Mayu holds no office and declines the idea of being president (`HIBIKE-V12 / S03 / P0192-P0194`); her institutional influence is information supply and peer-assigned roles (photographer, theme-song proposer).
```

- **Status:** [A]/[B].
- **Row:** R-62.

### C-33 — V12 "Painful legitimacy": NOTE (knowledge boundary)

```markdown
- **Knowledge boundary (Mayu):** she is absent from the first-years' pro-Kumiko talk that Kumiko overhears (`HIBIKE-V11 / S04 / P0577-P0593`, specialist-inspected); do not give her that knowledge. Whether she is present at, or only discussed in, the V12 factional-pressure scene (`S03/P0814-P0856`) is **unchecked**: a name search finds her name there, so check presence before giving her knowledge of that pressure when modeling her appraisal.
```

- **Status:** [A] for V11, by specialist inspection only; [G] for V12, a recorded limit under the minimal-reading bound.
- **Row:** R-63. Related: E-11.

## Revision 0.2 (2026-12-06)

This section was appended after three independent reviews of v0.1. The proposals above are left as they stood at v0.1 (preserved copy: `INT-MAYU_LEDGER_CHANGES_v0.1_REVIEWED.md`). Where this section conflicts with them, this section governs. No ledger was edited; these remain proposals. Row references (R-, E-) are to the reconciliation record, including its Revision 0.2 section.

### C-01 — revised (Seira wording; the competitive policy)

- **Environment choice**, replacing the v0.1 wording: chose the strongest available band so she can keep liking music (`好きなものを好きでいられる環境`), and dislikes long exposure to poor playing - `HIBIKE-V11 / S02 / P0824-P0828` [B]. She has asked her parents to let her stay at one school until graduation (`S02 / P0821`); separately, she would really have liked three years at Seira, and Kumiko hears resignation (`S02 / P0822`) [B]/[C]. There is no request to finish at Seira.
- **Core competitive policy**, replacing "offer, don't act": she competes fully in action. In speech she offers to give up her place or the soli, voiced to the affected person, to the group (`S04 / P0087-P0091`) and to a friend (by report). Beneficiaries: long-standing members (V11, including A places) and Kumiko for the soli (from V12 S03). Observed: no unilateral withdrawal and no approach to the conductor. Evidence gap: no offer was ever accepted. Evidence cannot tell: disposition vs compliance with the merit norm put to her (`S04 / P0102-P0106`; `S04 / P0564-P0568`).
- **Rows:** R-03, R-11, R-64. Review items RF-02, RF-03, RX-02, RX-03.

### C-02 — revised (norm; persistence; photo)

- **Attachment strategy:** in the counter-evidence clause, replace "she had asked to stay at Seira (`HIBIKE-V11 / S02 / P0821`)" with "she would really have liked three years at Seira (`HIBIKE-V11 / S02 / P0822`)".
- **Participation and the speech:** delete "without any special norm". Replace it with: the merit norm was put to her before Kyoto (`HIBIKE-V11 / S04 / P0102-P0106`) and, in Kumiko's own name, before the national audition (`S04 / P0384-P0386`); her response to the later speech is not shown (`S04 / P0804`).
- **Belonging:** delete "aversion persists afterwards (`S04 / P1092`)". `S04 / P1092` is the print of the same photo. Name it Kaho's three-person photo; once included, she leans toward Kumiko (`S04 / P0837`). Persistence afterwards is [G].
- **Persistence against prohibition:** unchanged. Add: after Kumiko's request in her own name, she says she still thinks Kumiko should take the solo (`S04 / P0390`, not counted as an offer); no further offer follows within name hits.
- **Rows:** R-09, R-11, R-64, R-72. Review items RF-02, RF-04, RX-01, OI-01.

### C-06 — note revised

- Replace "the same 'tell me and I'll fix it' offer appears at Kitauji … (`私、全部直すから`)" with: at Kitauji, when Kanade asks why she is practising the soli now, she asks whether she did something odd and invites Kanade to point out anything odd in her conduct, promising to fix it all - `HIBIKE-V11 / S04 / P1038-P1041`. This is a conduct correction addressed to Kanade, not a musical one.
- The camp-night instance (`HIBIKE-V14 / S06 / P0071-P0076`) stands.
- **Rows:** R-74. Review items RF-07, RS-09.

### C-08 — operation withdrawn and replaced

- **Withdrawn:** the move of the bullet out of `REINA@V14_POSTGRAD`, and the wording that makes the embarrassment and the wish "Reina's perception" of Mayu. The bullet's subject is correct: the embarrassment and the wish that Kumiko not see the photo are Reina's own (`HIBIKE-V14 / S04 / P0068-P0069`).
- **Proposed operation:** relabel the bullet's state only. V14 S04 is a club-season lunch in Kumiko's third year (`S04 / P0009`), so the bullet belongs to Reina's club-season material, not `REINA@V14_POSTGRAD`.
- **Separate Mayu item (club season):**

```markdown
- **Photo refusal (club season, Reina-focalized):** a firm `私はいいよ` (Reina hears it as 少し強い), overridden by Midori; in the photo Mayu wears a calm smile - `HIBIKE-V14 / S04 / P0066-P0068`. Cause [G]. Order relative to Kaho's three-person photo (`HIBIKE-V12 / S04 / P0826-P0837`) is unresolved.
```

- **Rows:** R-57. Erratum: E-10 (restated). Review item RF-01.

### C-22 — revised

Replacement content:

```markdown
- **Group photo (Kaho's three-person photo):** inclusion is negotiated - `私は遠慮しておくよ`, a physical pull, then the conditional question whether her presence would make the others happy; once included she leans toward Kumiko - `S04/P0826-P0837`. The later print shows an awkward smile at that moment (`S04/P1092`). Persistence of the aversion afterwards is [G]. Cause OPEN.
```

The wall-photo clause (`S04/P0133`) is deleted: those photos predate her transfer. **Rows:** R-09. Review items RF-04, OI-01.

### C-24 — revised

Replacement row:

```markdown
| Mayu / seeking out | goes looking for Kumiko (`やっぱりここにいたね`) | approach as care | `HIBIKE-V12 / S04 / P0340`. **Not seeking out:** `HIBIKE-V11 / S04 / P0993-P0995` (drawn by the sound while looking for a practice spot); `HIBIKE-V14 / S06` (joins Kanade on a walk; only Kanade suspects otherwise); `HIBIKE-V14 / S10 / P0020` (passes Kanade by chance, `たまたま`) |
```

**Rows:** R-46. Review items RF-05, RX-06.

### C-27 — revised

Replacement bullet:

```markdown
- Hashimoto finds the duet hesitant and stiff (`遠慮がち / よそよそしい`) and asks for a closer rapport (`ツーカー感`), groping for a word (`S14/P0783-P0785`). Mayu supplies the idiom `あうんの呼吸` (`S14/P0786`), which he adopts as what he meant (`S14/P0788`). The idea is his; the wording is hers.
```

**Rows:** R-13. Erratum: E-08 (narrowed). Review item RF-08.

### C-30 — revised

In the row, replace "later asks to be corrected" with "later invites Kanade to point out anything odd in her conduct (`P1038-P1041`)". **Rows:** R-74. Review item RF-07.

### C-31 — revised

Replacement note:

```markdown
- **Note (Mayu):** the speech is framed as possibly Kumiko's own selfish hope (`S04/P0808`). Mayu is seen watching (`S04/P0804`); her response is not shown. Her full participation is attested before the speech (Kyoto and Kansai auditions). The merit norm had already been put to her before Kyoto (`HIBIKE-V11 / S04 / P0102-P0106`) and, in Kumiko's own name, at the stair landing (`S04/P0384-P0386`). Do not cite this speech as the cause of Mayu's participation or as her acceptance of a norm.
```

v0.1's "predates the speech (all three auditions)" is withdrawn: the national audition follows the speech. **Rows:** R-12, R-64. Review items RX-01, RS-11.

### C-33 — revised

Replace the V12 clause with:

```markdown
In the V12 third-years' discussion of her (`HIBIKE-V12 / S03 / P0834-P0850`) she is absent. Midori says a transfer student cannot say some things (`P0845`), Hazuki says she holds back too much (`遠慮しすぎ`, `P0846`), and Kumiko names her habit of offering to withdraw (`遠慮ぐせ`, `P0849`) - perceptions [C]. Do not give her knowledge of that discussion. Her presence in `S03/P0814-P0833` is unchecked.
```

- **Status:** [A] for her absence (reviewer-verified; P0845-P0849 read by the author); [G] for P0814-P0833.
- **Rows:** R-63. Review item RX-13.

### New proposals

- **C-34 (character-state ledger, Mayu club-season states): ADD "Positional rival".** "Her self-limitation may be a transfer student's constraint rather than a trait: Midori (`HIBIKE-V12 / S03 / P0845`); Kumiko's hypothesis (`HIBIKE-V12 / S04 / P0354-P0355`), which Mayu rebuts (`P0365-P0369`); practised transfer-student conduct (`HIBIKE-V14 / S09 / P0097`, reviewer-inspected). Contested, not refuted." **Rows:** R-67. Review item RX-05.
- **C-35 (relationship ledger, `Kanade <-> Mayu - V14`): ADD a 強欲 definition.** "Kanade's gold-day reading: Mayu is greedy, faithful to her own desire, which is everyone's happiness; Kanade concedes on the gold result and accepts her way of life (`HIBIKE-V14 / S10 / P0068-P0077`). A sincerity-compatible rival to the self-sacrifice framing, not a pressure-tactic reading." **Rows:** R-66. Review items RX-04, RS-02.
- **C-36 (voice ledger, beside C-18): ADD a Hazuki note.** "Hazuki is a girl. Mayu's `〜ちゃん` to her is confirmed (`葉月ちゃん`, `HIBIKE-V11 / S04 / P0093`). Hazuki calls Mayu bare `真由` (`P0092-P0094`), not `真由ちゃん`." **Rows:** R-70. Review items RX-08, RF-10a, OI-03.

### C-03 — revised (persistence asymmetry)

In the row, replace "Drops self-benefiting asks at the first refusal (Agata invitation, the song title, the 愛してる game)" with "Backs off at once from self-benefiting invitations (the festival invitation, `HIBIKE-V11 / S04 / P0259-P0266`; the 愛してる game). On a low-stakes curiosity question she may ask one or two gentle follow-ups before yielding (the song title, `S04 / P1012-P1019`). Self-exclusion refusals each yield to a single override (`HIBIKE-V12 / S04 / P0830`; `HIBIKE-V14 / S04 / P0066`; `HIBIKE-V14 / S14 / P0872`)." **Rows:** R-07. Review item RF-06.

### C-19 — revised (near-miss traps)

Replace "competitive talk" with "competitive rhetoric (claiming the role, 闘志, trash talk); plain statements of serious effort are in character (`HIBIKE-V14 / S10 / P0046; P0048`)". **Review item:** RX-11.

Unchanged: C-04, C-05, C-07, C-09 to C-18, C-20, C-21, C-23, C-25, C-28, C-29 and C-32. RF-10g (bento) affects no proposal here: the ledgers carry no "every day" claim from me.
