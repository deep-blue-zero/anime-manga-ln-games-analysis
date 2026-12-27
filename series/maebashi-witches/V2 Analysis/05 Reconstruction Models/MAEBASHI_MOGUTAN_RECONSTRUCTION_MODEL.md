---
title: 'Mogutan · モグタン — bounded reconstruction model, Japanese TV E01–E12'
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

# Mogutan — bounded reconstruction model (v0.2)

[Character monograph](../04%20Character%20and%20Specialist%20Analysis/MAEBASHI_MOGUTAN_TV_E01-E12_CHARACTER_MONOGRAPH.md) · Japanese television continuity, E01–E12. Read a rule together with its exceptions and the period it covers. Predictions beyond those scenes are conditional.

## Header (§9)

```yaml
subject: "Mogutan / モグタン; project SUBJ-0018. Three referents: P = streaming persona; O = operator of the DM account headed モグタン; N = 屑 土竜次郎 (26), named in the E12 waking news graphic"
state: Mogutan@MAEBASHI-TV-E01–E12   # P: E06–E08; O: E07 coda; N: E12 waking (17:05–17:12)
continuity: Japanese TV broadcast continuity
source_boundary: Japanese TV WebRip E01–E12; previews quarantined
temporal_boundary: E06–E08, E12 used
basis_commit: b1eddff51081e3e24fd0ad840a9f17511b177050 (+ PR #854 delta e3c00bec6d33552ce006a4051eccdb23839d1054)
model_version: '0.2'
inspection_lanes: [TEXT, STILL_IMAGE]
excluded_evidence:
  - next-episode previews
  - audio-content claims (baseline semitone/baritone measures not used; no audio lane)
  - Yuina's E12 dream (15:00–15:31 TV report and dialogue) as waking evidence
  - any identity link P = O = N stated as fact (strong inference only)
```

Interiority access: none. P's words are performance for an audience. O's words are text messages. N has no speech or action. All motive is excluded or labelled inference.

## Model constraint (applies to every rule)

**C1 Referent separation.** A rule is stated for P, O or N, never for "Mogutan" as one person. Cross-referent predictions (for example, "P's kindness on air predicts O's conduct") are disallowed. The shared name, avatar and the news inset support a strong inference of one operator. The source shows no operator, typist or arrest of a person performing as P.

## Stable disposition

| Referent | Disposition | Recurrence |
|---|---|---|
| P | Ritualized recognition of tippers by handle + catchphrase; low-key, non-demanding company; gratitude for tips | E06 c452–454, c553 (recollection); E07 c202–209, c421–423 |
| O | None established across encounters | One thread, E07 c436–450 |
| N | None evidenced | — |

## Developmental states

| State | valid_from | valid_until | Content | Tag |
|---|---|---|---|---|
| P-S1 | E06 | E07 pre-ED | Comfort stream; tip rituals; on-air event reference | — |
| O-S1 | E07 coda (22:46) | E07 coda (at least 23:33.5) | Private escalation to Kyoka | CONTEXT (channel), not change |
| P-S2 | E08 06:43 | E08 07:05 | Teased "apology" → capsule toys | — |
| N-S1 | E12 waking 17:05 | E12 end | Reported arrest on suspicion (graphic on Mai's phone) | KNOWLEDGE (in-world report) |
| (dream) | E12 15:00 | E12 15:31 | Identical graphic on a mall screen in Yuina's dream; excluded | — |

## Decision rules

**MG-R1 (P) Kyoka tips on air → named recognition, with variable follow-up.**
Trigger: Kyoka’s tip. The repeated core is a thanks formula and キョンちゃん. At the first E07 pairing the persona reads her message and recalls her event attendance. At the second it uses 自分らしく and says her visits are enough. No single occasion requires all these elements.
Evidence: E06 06:57–07:03 (c452–454, AT-X #97), 11:17–11:20 (c553); E07 08:37–08:51 (c202–209), 20:57–21:07 (c421–423).
Boundary: the ordinary question at E06 10:55–11:06 gets an answer without a tip formula. No second named payer tests the suffix choice.
Alternative: standard streaming practice rather than a characteristic of this persona. It still predicts at D0–D1.
Disconfirming observation: P repeatedly ignores comparable visible tips from Kyoka on air.
Status: CANDIDATE_POLICY. HIGH (D0–D1).

**MG-R2 (P) Public announcement → gratitude to みんな and commerce, framed as a tease.**
Trigger: a broadcast with news. → A teased solemn opening (謝らなくてはいけないこと) resolved into a sale (capsule toys), applause, thanks for everyone's support.
Evidence: E08 06:43–07:05, c165–171.
Counterevidence: none.
Alternative: a scripted gag with no bearing on anything private. Nothing on air refers to Kyoka.
Disconfirming observation: a genuine on-air apology for conduct.
Status: OBSERVED. MODERATE (D0); LOW (D1).

**MG-R3 (O) Repeat paying viewer known from an event → stepwise private escalation.**
Context: Kyoka, a repeat supporter associated with an event, is a minor. Whether the account knows her age is unknown. → Opens in P's formula (モグタンです), thanks for tips with a concern echoing P (無理させてないかな), then appearance praise, an image of her from the event, her region, a meeting proposal and Tokyo offer, a shift to 俺, a photo request (23:22) followed by a shirtless image (23:24).
Evidence: E07 22:46–23:33.5, c436–450. Images at 23:12–23:14 and 23:24 precede further incoming bubbles by 23:32–23:33.5. Their wording is left open.
Counterevidence: none (one thread).
Alternative: none on conduct; motives (sexual exploitation, grooming, opportunism) are not shown and are not modelled.
Disconfirming observation: (in another thread) O stops at thanks.
Status: OBSERVED. MODERATE for the sequence at D0. Abstain for another viewer.

Status counts: CANDIDATE_POLICY 1 (MG-R1); OBSERVED 2 (MG-R2, MG-R3); PROMOTED 0.

**N: documented evidence limit.** N has no speech and no shown action. The graphic reports allegations involving several women (strap) or girls (headline), under the charge わいせつ物頒布罪. No conditional prediction about N is supportable. Any rule for N would restate the allegation as character.

## Competing priorities

Cannot tell for any referent: no motive is shown. P balances audience warmth and revenue without visible tension. For O, no competing consideration is visible.

## Voice model

| Referent / mode | Attested |
|---|---|
| P, stream | third-person モグタン; みんな; handle + ちゃん; soft imperatives (〜てってね, 〜ちゃってね); catchphrases; idle-chat fillers (えっと, まあ) |
| P, announcement | 実は…; はい　拍手！; 改めて　ごっつぁんで～す |
| O, private | モグタンです (formula) → 〜だったね → 今度会わない？ → 俺は… → 送ってよ |
| N | none |

Traps:
- P using 俺 on air. Unattested; 俺 appears only in O's thread.
- P addressing a viewer without ちゃん or by real name. Unattested.
- Uniform keigo from O. The account opens with モグタンです before moving to casual requests. Kyoka’s polite reply is visible as a draft.
- Any spoken line for N.

Surface fidelity for P is relatively well attested; decision fidelity beyond MG-R1 is thin.

## Directed relationship conditioning

- P → Kyoka: recognition, validation, restraint (public).
- O → Kyoka: private escalation (one thread).
- N → Kyoka: none shown.
- Do not transfer P's public restraint to O, or O's conduct to P's on-air behaviour.

## Domain sections

Commerce (tips, events, merchandise) for P; boundary violation toward a minor for O. Romance: not depicted. The approach to a minor is modelled as conduct only.

## Counter-structure and abstention

The model **declines to predict**:
1. Any referent's motives or private life.
2. Whether P, O and N are one person.
3. O's conduct toward anyone other than Kyoka; N's toward anyone.
4. Any response to Kyoka after E07; any legal outcome, verdict or Kyoka's role in it (R23).
5. Anything from Yuina's dream (the mall-screen report and the five's dream dialogue).
6. Who took the event photo, and how.

## Known limits

| Limit | Type |
|---|---|
| Operator never shown | Gap |
| One private thread | Gap |
| N has no speech or action | Evidence limit (documented) |
| P's performed voice | Not inspectable in this run |

## Confidence and distance

| Rule | Status | Confidence | Distance |
|---|---|---|---|
| MG-R1 | CANDIDATE_POLICY | HIGH | D0–D1 |
| MG-R2 | OBSERVED | MODERATE | D0 |
| MG-R3 | OBSERVED | MODERATE (D0) | D0 |

## Evidence ledger

| Rule | Finding rows | Baseline IDs | Rulings | New inspection |
|---|---|---|---|---|
| C1 | S3-MOGUTAN-015–018; S3 §2C (MG-M3) | REL-0028, CLM-0139 | R23 | — |
| MG-R1 | S3-MOGUTAN-001–007 | REL-0028, STATE-E07_0010 (on-air parts) | — | frame E06 10:58 (pink mole avatar with sunglasses; burrow set with TV and tea things); caption E07 c178–201 |
| MG-R2 | S3-MOGUTAN-013, -014 | qualification SUBJ-0018 | — | — |
| MG-R3 | S3-MOGUTAN-008–012; S3-KYOKA-034/035 | STATE-E07_0010 (revise "covert-photographing": photographer not shown), CLM-0078, ETH-0028, REC-E07-016 | R23 | WebRip cues E07 c436–450 (incl. c438 最近投げ銭ありがとうね) |
| N limit | S3-MOGUTAN-016–018 | CLM-0139; qualification images 000748 (dream) / 000855 (waking) | R01, R23 | — |

## Where a prediction exceeds the evidence

Statements about the operator's intent or history, about other victims, about a verdict, or about Kyoka's involvement in the arrest exceed the evidence. So does treating the persona's on-air warmth as evidence of the operator's character, or the arrest graphic as proof that the account's typist is 屑 土竜次郎. A D2 prediction (P on a different stream topic) can draw on MG-R1's surface at MODERATE confidence; O’s single sequence is D0 only. No behavioural prediction for N is supported.
