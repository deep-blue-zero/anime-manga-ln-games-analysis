---
title: 'Kyoka’s mother (キョウカの母) — bounded reconstruction model, Japanese TV E01–E12'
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

# Kyoka's mother — bounded reconstruction model (v0.2)

[Character monograph](../04%20Character%20and%20Specialist%20Analysis/MAEBASHI_KYOKA_MOTHER_TV_E01-E12_CHARACTER_MONOGRAPH.md) · Japanese television continuity, E01–E12. Read a rule together with its exceptions and the period it covers. Predictions beyond those scenes are conditional.

## Header (§9)

```yaml
subject: Kyoka's mother (キョウカの母), unnamed; project SUBJ-0017 (individual within the Kitahara family register; the father is a separate, deferred individual)
state: KyokaMother@MAEBASHI-TV-E01–E12   # evidence confined to E06–E08
continuity: Japanese TV broadcast continuity
source_boundary: Japanese TV WebRip E01–E12; previews quarantined
temporal_boundary: E06–E08 used (E01–E12 searched)
basis_commit: b1eddff51081e3e24fd0ad840a9f17511b177050 (+ PR #854 delta e3c00bec6d33552ce006a4051eccdb23839d1054)
model_version: '0.2'
inspection_lanes: [TEXT, STILL_IMAGE]
excluded_evidence:
  - next-episode previews
  - audio-content claims (none attributed for her)
  - dream and song-stage imagery (she appears in neither)
```

Interiority access: her speech in two conversations, one written note, her staging (seated with phone; standing while her husband sits). No self-report of motive beyond the stated belief 環境が人を育てる. Inner states are labelled inference. Ordinary-life sample: the E06 living-room scene is ordinary domestic life; nothing else is.

## Stable disposition (bounded)

| ID | Disposition | Recurrence | Rows |
|---|---|---|---|
| MSD1 | Environmental theory of development: setting and company form a person | E07 c191 (stated); E07 c187 (move proposal); E07 c189 (school choice, per husband) | S3-MOTHER-011–013 |
| MSD2 | Future-directed, predictive speech about her daughter's tastes and conduct | E06 c698–706 | S3-MOTHER-006–008 |
| MSD3 | Relays her husband's plans and reopens a previous family decision | E06 c693–703; E07 c196–198 | S3-MOTHER-004, -007, -014 |

Recurrence is thin: MSD1 is stated only in E07. MSD3 draws on two scenes; MSD2 on one.

## Developmental states

| State | valid_from | valid_until | Content | Tag |
|---|---|---|---|---|
| MO-S1 | E06 | E06 | In person with Kyoka: gift, relayed praise, directives | — |
| MO-S2 | E07 | E07 | With husband: doubt, environmental attribution, move proposal | CONTEXT (audience), not change |
| MO-S3 | E08 | E08 | Absent on business; note, ¥20,000, meal tray | CONTEXT |
| MO-S4 | E09 | E12 | Unseen | UNRESOLVED |

No developmental change is shown. Audience, topic and conversational task may all contribute to the E06/E07 difference.

## Situational deltas

None observed beyond phone-divided attention (E06).

## Values and appraisal

| Value | Override |
|---|---|
| Institutional quality (alma mater, 質がいい) | None observed |
| Appearance as an asset (武器は生かさなきゃ) | None observed |
| Environment forms character | — |
| The father’s dinner plan and the mother’s instruction to wear his gift | Her own tentativeness with him (E07) |

## Decision rules

**MO-R1 Occasion with daughter present → relayed praise and predictive directives.**
Trigger: Kyoka present + an occasion (test result, upcoming dinner, gift to hand on). Stakes: family plans and appearance. State: at home. She takes up her phone during the later plans. → Hands over or relays (gift, father's pride, teacher's expectation), predicts Kyoka's liking (きっと気に入る), issues directives (着るのよ, 〜なきゃ), asks no information-seeking question; attention partly on her phone.
Evidence: E06 c683–706; frame E06 17:10.
Counterevidence: none (one scene).
Alternative: a time-pressed parent compressing logistics, not a disregard of Kyoka's view. The scene fits both.
Disconfirming observation: she asks Kyoka what she wants, or attends fully to her answer.
Status: OBSERVED. Confidence MODERATE at D0–D1 (another plan announced to Kyoka); LOW at D2.

**MO-R2 Unexplained change in daughter + husband as audience → environmental attribution and a move proposal, tentatively.**
Trigger: noticed changes in Kyoka (clothes, speech, phone). Audience: husband. → Attributes them to friends or setting (じゃないかしら), proposes changing the environment (引っ越さない？), acknowledges his points with reservations (そうだけど…, そうかもしれないけど…).
Evidence: E07 c187–198.
Counterevidence: none.
Alternative: she is voicing worry to elicit reassurance rather than planning a move.
Disconfirming observation: she attributes the change to Kyoka's own preferences, or proposes talking with Kyoka.
Status: OBSERVED. MODERATE (D0); LOW (D2).

**MO-R3 Infers Kyoka's preferences or influences without demonstrated consultation.**
Trigger: anticipating Kyoka's response to school choice or explaining recent changes. → Predicts liking or suggests an environmental cause. The basis of her assumptions is uncertain.
Evidence: E06 c699 (predicts liking); E07 c192–195 (attributes changes externally). Two contexts, two audiences.
Counterevidence: Kyoka’s wish to escape imposed expectations (E06 c527–531) challenges the assumption of shared priorities. She does not say she would dislike the university. No explicit refusal reaches her mother on screen.
Alternative: she knows Kyoka's resistance and is managing it. Nothing shows this knowledge.
Disconfirming observation: she accepts an expressed refusal or asks for Kyoka's view.
Status: CANDIDATE_POLICY (recurs across E06 and E07). LOW–MODERATE.

**MO-R4 Absence → written polite provision.**
Trigger: business travel. → A polite note (ます / ください), duration stated, money left (two ¥10,000 notes visible), instructions to order meals and a tray whose preparer is unknown. A rival reading is simple travel logistics. An absence with a different arrangement would limit generalization.
Evidence: E08 00:03–00:15.
Status: OBSERVED. MODERATE (D0–D1).

Status counts: OBSERVED 3 (MO-R1, R2, R4); CANDIDATE_POLICY 1 (MO-R3); PROMOTED 0.

## Competing priorities

| Conflict | Winner | Conditions |
|---|---|---|
| Her plan for Kyoka vs Kyoka’s view | Unresolved | E06 shows the plan being announced. Kyoka never voices a competing plan to her. |
| Her theory vs her husband's dynastic framing | Cannot tell | She does not contest it (E07 c198) but proposes action he resists |
| Presence vs work | Unresolved | The E08 note announces business travel. No choice between alternatives is shown. |

## Voice model

| Interlocutor / mode | Attested |
|---|---|
| Kyoka, directive | ママ / パパ; キョウカ / あなた; よ, のよ, ね; きっと; 着るのよ; 〜なきゃ; んですって; 〜たら？ |
| Husband, worried | 私; やっぱり…ない？; そうだけど…; じゃないかしら; そうかもしれないけど… |
| Written, absent | ます / ください; signed 母 |

Traps ("would sound wrong if"):
- 私 to Kyoka, or ママ to her husband. The attested split runs the other way (S3-MOTHER-009).
- Rough masculine forms or blunt commands (〜しろ). Her directives are のよ / なきゃ.
- The 北原家の跡取り line in her mouth. It is the father's (R24).
- Adding an information-seeking question when reconstructing the E06 exchange. Inquiry in other situations remains open.

Decision fidelity (would she say this?) is weaker than surface fidelity here. Her registers are attested; her decisions rest on single scenes.

## Directed relationship conditioning

- **→ Kyoka:** certainty, prediction, direction, provision; split attention.
- **→ Husband:** tentativeness, proposal, concession.
- Do not globalize either register: the certainty is daughter-directed, the doubt husband-directed.

## Domain sections

- **Conflict:** tentative disagreement over moving (E07). The outcome is unresolved.
- **Ethical deliberation:** environment-forms-character, institutional quality. Nothing further.
- **Humour, mundane life, romance:** not evidenced beyond co-parenting talk.

## Counter-structure and abstention

The model **declines to predict**:
1. Her response to Kyoka voicing a refusal or her own plan (never staged).
2. Her response to learning of Mogutan, the messages, the shop or the points (never shown learning).
3. Anything after E08.
4. Her motives for the phone gaze, the travel or the school choice.
5. Her conduct toward anyone other than Kyoka and her husband.

## Known limits

| Limit | Type |
|---|---|
| No exchange in which she hears Kyoka's wishes | Gap |
| Asks Kyoka nothing in E06 | Evidence-backed limitation (one scene, real opportunity) |
| Occupation, name, past, tastes | Gap |
| Absent E09–E12 | Gap |

## Confidence and distance

| Rule | Status | Confidence | Distance |
|---|---|---|---|
| MO-R1 | OBSERVED | MODERATE | D0–D1 |
| MO-R2 | OBSERVED | MODERATE | D0 |
| MO-R3 | CANDIDATE_POLICY | LOW–MODERATE | D0–D1 |
| MO-R4 | OBSERVED | MODERATE | D0–D1 |

## Evidence ledger

| Rule | Finding rows | Baseline IDs | Rulings | New inspection |
|---|---|---|---|---|
| MO-R1 | S3-MOTHER-001–008; S3-KYOKA-025/026 | VOI-E06_0002, STATE-E06_0009, LOC-E06_0008 | R24 | frame E06 17:10 (seated, phone in hand; Kyoka in the doorway); frame 16:58 |
| MO-R2 | S3-MOTHER-010–014 | STATE-E07_0009, REL-0025 | R24 | — |
| MO-R3 | S3-MOTHER-006, -013 | VOI-E06_0002, STATE-E07_0009 | R24 | — |
| MO-R4 | S3-MOTHER-015, -016 | BEH-E08_0004; STATE-E08_0001 (wording error: the mother leaves the note, Kyoka finds it) | R24 | — |

## Where a prediction exceeds the evidence

Any prediction that she would soften, punish, listen or forbid when faced with Kyoka's own wishes exceeds the evidence. So does any statement of her private feelings toward her daughter or husband beyond the stated belief and the attested registers, and any account of her life outside these three scenes. A D2 prediction (for example, a parents' evening) inherits at most LOW confidence from MO-R1/MO-R3.
