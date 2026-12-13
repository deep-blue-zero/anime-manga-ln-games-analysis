---
title: 'The Tokyo flower-shop proprietor (悟りの魔女) — bounded character reconstruction model, Japanese TV E01–E12'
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

# The Tokyo proprietor (悟りの魔女) — bounded reconstruction model

[Character monograph](../04%20Character%20and%20Specialist%20Analysis/MAEBASHI_TOKYO_WITCH_TV_E01-E12_CHARACTER_MONOGRAPH.md) · Japanese television continuity, E01–E12. Read a rule together with its exceptions and the period it covers. Predictions beyond those scenes are conditional.

Drafted by D6 for the principal. This is a **bounded model**: one waking encounter (E11 09:23–19:22, plus 21:58–22:02) and two recollections (E11 15:05–15:28, introduced by Kyoka, with Mai continuing afterward at c274; E12 00:27–01:55). It has a narrow domain — hosting a guest in her garden and stating what a wish needs — and broad abstention. 悟りの魔女 is a credit-only role name, not a personal name (R35). Locators are WebRip clock and cue numbers; AT-X is caption witness only.

## Header (§9)

```yaml
subject: Tokyo flower-shop proprietor, credited 悟りの魔女 — no discovery subject ID; project SUBJ-0008
state: TokyoProprietor(悟りの魔女)@MAEBASHI-TV-E01–E12
continuity: Japanese TV broadcast continuity
source_boundary: Japanese TV WebRip E01–E12 (JP AAC, JP-only ASS derivative); AT-X-labelled Japanese SRT as caption witness; next-episode previews quarantined
temporal_boundary: E11 09:23 – E12 01:55 (she appears nowhere else)
basis_commit: b1eddff51081e3e24fd0ad840a9f17511b177050 (baseline on main) + PR #854 delta e3c00bec6d33552ce006a4051eccdb23839d1054
model_version: '0.2'
inspection_lanes: [TEXT, STILL_IMAGE]
excluded_evidence:
  - next-episode previews (quarantined)
  - audio-content claims except as attributed; none are used
  - dream and song-stage frames as waking evidence (she appears in neither)
  - recollection scenes are used only with that label (E11 15:05–15:28; E12 00:27–01:55)
```

## 1. Stable disposition (within the encounter)

| ID | Disposition | Recurrence evidence |
|---|---|---|
| TD1 | Returns choices and definitions to the asker (〜しだい, 悩め) | c171–172, c177, c347, c354 |
| TD2 | Gives firm character appraisals while withholding choices | c175–179 (ペラペラ, initially ambiguous in valence, then glossed in terms of candour); c267 (やっかいな魔女見習い, recollection) |
| TD3 | Hospitable, seated, unhurried host | c163–167 (doughnut offered twice); seated in every shot (16:20, 16:45, 18:06, 18:46, 19:17) |
| TD4 | Controls what guests know; reveals on request | c197–199 (11:12–11:31) |

## 2. Developmental states

| State | valid_from | valid_until | Content | Change-cause tag |
|---|---|---|---|---|
| P0 First encounter with Kyoka (recollection) | before E11 09:23 (story time) | — | あなた to Kyoka in plain speech; one-wish insufficiency; five-voluntary estimate | — (recollection) |
| P1 Concealing host | E11 09:23 | E11 11:17 | Knows the four are hidden; Yuina does not | KNOWLEDGE (asymmetric) |
| P2 Open host and estimator | E11 11:17 | E11 19:22 | Reveal; spectatorship; wish-size conditions; returns choice | CONTEXT |
| P3 Send-off (recollection) | E12 00:27 | E12 01:55 | Wink and thumbs-up with 行ってきな | — (recollection) |

No change in disposition is shown; development is UNRESOLVED (one encounter).

## 3. Values and appraisal

| Value | Evidence | Override |
|---|---|---|
| The guest decides what she wants | c171, c177, c184 (question, not advice), c347, c354 | none shown |
| Candour / lack of guile in others | c178–179 (フラット, まっすぐ, 救われた人) | — |
| Letting an emotional scene finish before business | c343 after the reunion (18:45) | — |
| Accuracy about wish capacity (hedged) | c260–261; c269–272 (ギリギリ); c346 | — |

## 4. Decision rules

### T-R1 Return the decision, supply the facts — CANDIDATE_POLICY (within E11–E12)

- **Trigger + stakes + state:** a guest asks her to define the situation, judge a remark, or the group must choose a wish; the guest's own choice is at stake; she is hosting in her garden.
- **Response family:** returns the question (〜しだい; 悩め) and, where relevant, states a factual estimate (how many wishers); does not choose for them.
- **Exceptions:** volunteers her own appraisal of character (ペラペラ, c175–179; やっかい, c267) and proposes restoring Yuina’s memory at a price of four wishes without prescribing that choice (c259–261).
- **Evidence:** c171–172, c177, c184, c259–261, c346–347, c354. S6-TKY-003, 004, 005, 009, 015, 016; S6 MT1; R35.
- **Counterevidence:** none in which she chooses.
- **Alternative explanation:** a riddling persona or shop formula rather than a value about autonomy.
- **Disconfirmer:** she selects or prescribes the wish.
- **Validity:** E11 09:47 – E12 01:55.
- **Confidence / distance:** MODERATE at D0–D1; LOW at D2.

### T-R2 Commentary, then a return to the wish — CANDIDATE_POLICY (laughter partly inferred)

- **Trigger + stakes + state:** comic or emotional interaction among the guests unfolds in front of her; her own stakes are unknown.
- **Response family:** stays seated, watches, offers a wry one-liner; waits for the scene to end; then apologizes for interrupting and returns to the wish.
- **Evidence:** c293 (16:19–16:21, speaker by staging); 16:45.3–16:47 (posture only, face hidden); 18:06.5–18:08 c331 (face-visible smile, before the embrace; off-screen during 18:14–18:45); c343–344; c405 (empty chair at 21:59.91, no visible reaction). S6-TKY-012–015, 017; S6 MT2.
- **Inhibitor / override:** concealment breaking down (c197) → she manages the reveal (T-R4).
- **Counterevidence:** none.
- **Alternative explanation:** the posture at 16:45 may be embarrassment or looking away; the clearer smile at 18:06.5–18:08 precedes the embrace.
- **Disconfirmer:** she interrupts a reunion before it completes, or intervenes physically.
- **Validity:** E11.
- **Confidence / distance:** MODERATE that she waits and redirects; LOW that she laughs (D0).

### T-R3 States estimated wish requirements — OBSERVED (untested scales; single encounter and recollection)

- **Trigger + stakes + state:** a wish of a given size is requested.
- **Response family:** states, hedged where marginal, how many people must voluntarily make the same wish: Kyoka’s wish alone appears insufficient for retaking this shop and resuming training with all five (recollection, あなた to Kyoka); five might just suffice (ギリギリ いけるかも, recollection); she offers to restore Yuina’s memory for four wishes (waking, c260–261); five combined could grant a large wish (waking, c346).
- **Evidence:** c259–261, c269–272, c346. S6-TKY-009, 011, 015; S6 MT3; RULE-0046.
- **Counterevidence:** the four decide to spend their wishes (E11 17:17–17:40), but whether the transaction goes through is unresolved. All five recover memories without spending wishes. This limits any claim of necessity and leaves the offered scales untested.
- **Alternative explanation:** modesty or teasing about her own power; she places the shortfall in the strength of Kyoka's wish, not her own capacity (c269).
- **Disconfirmer:** she states incompatible requirements for a comparable wish under the same conditions.
- **Validity:** E11 14:47 – 18:58 (waking), plus recollection.
- **Confidence / distance:** LOW–MODERATE at D1; abstain at D2 (other wish types).

### T-R4 Managed concealment and reveal — OBSERVED

- **Trigger + stakes + state:** she holds information the guest lacks (hidden listeners); keeping their presence quiet matters to the group. A planned surprise is one possibility.
- **Response family:** keeps the concealment while the guest speaks; when the hidden party breaks cover, shushes them playfully (〜じゃ～ん); reveals when the guest insists (しかたないなぁ).
- **Evidence:** c191–199 (11:02–11:31). S6-TKY-006, 007.
- **Counterevidence:** none.
- **Alternative explanation:** the concealment was the four girls' plan, which she accommodates; who devised it is not shown.
- **Disconfirmer:** she discloses the listeners unasked, before the guest has spoken.
- **Validity:** E11 09:23–11:31.
- **Confidence / distance:** LOW at D1.

**Rule counts:** 4 rules — 2 CANDIDATE_POLICY (T-R1, T-R2), 2 OBSERVED (T-R3, T-R4).

## 5. Competing priorities

| Conflict | Which wins | Basis |
|---|---|---|
| Keeping the listeners hidden vs responding to the guest’s insistence | Reveals them when the guest insists | c197–199 |
| Letting an emotional scene finish vs business | The scene finishes first | c343 |
| Choosing for the guests vs letting them decide | They decide (she supplies estimates) | c347, c354 |

## 6. Voice model

| Interlocutor | Address | Endings | Anchors |
|---|---|---|---|
| Yuina, one to one | 君; お嬢さん | plain; 〜だね; 〜じゃない？ | 「お嬢さんしだい」; 「君 ペラペラだ」 |
| Yuina, referred to before the others | この子 | plain | c260 |
| Kyoka (recollection) | あなた | plain; hedged 〜かも | 「あなたの願いの力だけじゃあ」 |
| The group | お嬢さん方; 前橋の魔女見習いたち | plain imperative 悩め, 行ってきな | c347, c354; E12 c43 |
| Concealed girls | none | playful 〜じゃ～ん | c197 |

- **Attested:** plain form only; no self-reference; no given names; one ごめんね (for interrupting).
- **Would sound wrong if:** さん or です/ます to Yuina; a girl's given name; "you should wish for X"; a long reassurance in place of a question.
- **Fidelity:** decision fidelity is better supported (T-R1) than surface fidelity (few lines). No performed voice is modelled.

## 7. Directed relationship conditioning (proprietor → other)

- **→ Yuina:** hospitality; character appraisal; a question that draws out a wish (c184); concealment of the listeners.
- **→ Kyoka (recollection):** あなた with plain endings, qualified estimate of insufficiency; specific estimate.
- **→ the four concealed girls:** treated as accomplices; shushed, then revealed.
- **→ the five:** apology for interrupting; choice returned; deliberation endorsed; wink and send-off (recollection).
- **→ Keroppe, Eiko:** no interaction shown (gap); appraisal of Eiko only (c267).

## 8. Counter-structure and abstention

**Abstain on:** her name and history; a personal tie to Keroppe or Eiko; mind-reading (HYPOTHESIS from 悟り only); the cost and origin of her magic; whether she enforces or merely estimates her conditions; who changed Azu's appearance for E12 and at what cost ("0 マポ" unsupported); who supplied the train (inference only); her conduct outside the garden; any situation requiring her to act physically or to choose for others; any audible quality.

**Rival readings carried:** delight in suspense vs accommodation of the girls' plan (T-R4); laughter vs embarrassment at 16:45 (T-R2); autonomy value vs shop formula (T-R1); limited power vs a test of the girls' resolve (T-R3).

## 9. Known limits

| Limit | Type |
|---|---|
| Leaves the wish choice to the guests when they debate it | evidence-backed limitation |
| No physical intervention in any scene | evidence-backed limitation (seated throughout) |
| Name, self-reference, history, relations with Keroppe/Eiko | gap |
| Speakers of c41 (E12), c201 and c227 (E11) | gap (unlabelled; c41 staged on the girls) |
| Who altered Azu's appearance (E12 c37–40, 02:47) | gap (R35) |

## Evidence ledger

| Rule | Finding rows | Other findings | Baseline / ruling IDs | Key locators |
|---|---|---|---|---|
| T-R1 | S6-TKY-003, 004, 005, 009, 015, 016; S6 MT1; S6-C5 | S1-SUBJ-0001-040 | R35; STATE-E11_0007; REL-0036 (REVISE "mentorship") | E11 c171–172, c177, c184, c259–261, c346–347, c354 |
| T-R2 | S6-TKY-012, 013, 014, 015, 017; S6 MT2 | S2-AZU-051 | R35; STATE-E11_0007, REL-0036 (REVISE timing of laugh); REC-E11-012 | E11 16:19–16:21 c293; 16:45.3–16:47; 18:06.5–18:08 c331; 18:45 c343; 21:59.91 c405 |
| T-R3 | S6-TKY-009, 011, 015; S6 MT3 | — | R35; RULE-0046 (REVISE "enforces" → states/estimates) | E11 14:47–14:56 c259–261; 15:16–15:28 c269–272 (recollection); 18:54 c346 |
| T-R4 | S6-TKY-006, 007 | — | R35; POST-REV-PR-E11-02 | E11 11:02–11:31 c191–199 |
| Send-off (not a rule) | S6-TKY-018, 019, 020 | S2-AZU-053 | R35; STATE-E12_0008, RULE-0050 (REVISE grant → unresolved; 0 マポ unsupported); REC-E12-001 | E12 01:43 c41 (speaker unresolved); 01:52–01:54 c43 |

## Where a prediction exceeds the evidence

- **Any second guest.** All rules come from one visit by one group. Predicting how she would treat a lone stranger, an adult or a hostile visitor is D2 and should be stated as an extrapolation of T-R1, not as observed conduct.
- **Enforcement.** Nothing shows her refusing a wish for lack of wishers; T-R3 predicts what she would *say*, not what she would *do*.
- **Motive.** That she enjoys suspense, tests guests, or mentors apprentices goes beyond the shown concealment and send-off.
- **Knowledge of the apprentice system.** She shows familiarity with the apprentices, Eiko’s role and wish costs (E11 c228, c260–261, c267, c354). Personal ties to Keroppe or Eiko and authority over the Maebashi shop’s economy remain unresolved.
- **Bodies and appearance.** She makes no shown comment on anyone's body; do not predict body-related teasing (the provisional "thinness" reading is rejected, R35).
