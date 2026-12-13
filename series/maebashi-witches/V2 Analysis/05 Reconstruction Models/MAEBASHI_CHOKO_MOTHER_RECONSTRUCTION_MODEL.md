---
title: 'Choko’s mother (チョコの母) — bounded reconstruction model'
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

# Choko’s mother — bounded reconstruction model

[Character monograph](../04%20Character%20and%20Specialist%20Analysis/MAEBASHI_CHOKO_MOTHER_TV_E01-E12_CHARACTER_MONOGRAPH.md) · Japanese television continuity, E01–E12. Read a rule together with its exceptions and the period it covers. Predictions beyond those scenes are conditional.

## Applying the model

**The joint birthday.** Choko reports sharing a birthday celebration with her mother and recalls when she last had an individual cake (E08 c259–260). This links her mother to the emotional weight of the interruption. It tells us neither that the two have the same date of birth nor whose choice the joint celebration was.

## Header (§9)

```yaml
subject: Choko's mother (チョコの母), individual within SUBJ-0016 (no discovery ID)
state: ChokoMother@MAEBASHI-TV-E01–E12
continuity: Japanese TV broadcast continuity
source_boundary: Japanese TV WebRip E01–E12; AT-X SRT as caption witness
temporal_boundary: E07 (first report) – E11 (last direct speech, recollected); E12 dream excluded
basis_commit: b1eddff51081e3e24fd0ad840a9f17511b177050 (baseline) + PR #854 delta e3c00bec6d33552ce006a4051eccdb23839d1054
model_version: '0.3'
inspection_lanes: [TEXT, STILL_IMAGE]
excluded_evidence: previews; audio-content claims (none attributed for her); E12 dream (c247 stamina restoration) as waking evidence; report-insert images used only as illustration of Choko's report
```

**Interiority access.** Two exchanges with Choko. E08 c131–137 (waking, off screen in the sampled shots, speaker inferred from dialogue) and E11 c207–208 (recollection). Everything else comes from Choko's reports (E07 c342, c350, c405; E08 c132–133, c259; E09 c332–333; E10 c358–364), from Keroppe (E07 c318) and from report-insert images (E08 13:02, 13:07; E10 15:46–15:50), apart from a probable visual identification at E08 19:30.5. She has no narration and no solo scene.

## Stable disposition

| ID | Disposition | Recurrence |
|---|---|---|
| SD1 | Attentive to her daughter's practical schedule and load | E08 c135–136 (direct); E07 c342 context |
| SD2 | Warm, plain, apologetic register at home | E08 c131, c137; E11 c207–208 |

Both rest on very few tokens. Treat them as description, not as tested dispositions.

## Developmental states

| State | valid_from | valid_until | Content | Cause |
|---|---|---|---|---|
| MS-A Stretched | E07 report, earlier onset undated | E08 post-shift exchange | Night shifts and one reported instance of post-shift housework and elder care. Promise of a meal and apology | CONTEXT |
| MS-B Supported | E08 (school help) | E11 | Booklet in the household; more slack; encourages leisure; welcomes reliance | RESOURCE, RELATIONSHIP |
| MS-C Knowledge of magic | — | — | Not shown | UNRESOLVED |

## Situational deltas

After a night shift she reports sleeping longer than expected. Choko attributes tiredness to work and household care. Embarrassment remains unverified (E08 c131–133).

## Values and appraisal

- **The daughter's welfare and time.** Evidenced by the promise to cook (c136), the leisure permissions (reported) and the welcome for reliance (E11). Override conditions are unknown.
- **The household running.** Evidenced by the post-shift housework and care (reported c132–133).

## Decision rules

### MO-R1 Post-shift practical apology

- **Rule.** After post-shift sleep she checks tomorrow’s work schedule, promises a meal and apologizes. Anticipating Choko’s burden is plausible. The precise object of apology, guilt and any reluctance to ask about feelings remain open.
- **Evidence.** E08 c131–137 (S4-MOTHER-008).
- **Counterevidence.** None observed.
- **Alternative.** The apology and promise are simply what any tired parent says. In that case the rule predicts the response family but not a person-specific stance.
- **Disconfirmer.** Repeatedly declining to discuss or take any task in similar circumstances would weaken a practical-support reading. Asking about feelings is compatible with practical help.
- **Note.** Choko’s paper and the timing of her mouth movement (E08 05:18–05:24) weakly favour the reading that her mother overtakes an incipient bid by Choko (c135 `あのさ…`). This remains ANALYTICAL_INFERENCE outside the rule.
- **Status, confidence, distance.** OBSERVED. MODERATE at D0–D1. LOW at D2.

### MO-R2 Endorses her daughter's leisure and reliance once help is speakable

- **Rule.** Trigger: Choko has a chance of time for herself, or relies on her, after outside help exists. Stakes: Choko's wellbeing. State: MS-B. Likely response: encouragement (`遊んできていい`, `もう１泊`) and expressed relief at being relied on.
- **Evidence.** E09 c332–333 (reported; speaker by content); E10 c358–359 (reported); E11 c207–208 (direct, recollected) (S4-MOTHER-012, 013, 015).
- **Counterevidence.** None.
- **Alternative.** The attitude predates the help and simply had no occasion. In that case the state dependence is wrong, but the response family still holds.
- **Disconfirmer.** A waking refusal of Choko's leisure after E08.
- **Status, confidence, distance.** CANDIDATE_POLICY with moderate confidence at D1 for encouraging leisure on reported occasions, one attribution probable. OBSERVED once for welcoming reliance in recollection. Low at D2. The two responses need not share a cause.

## Competing priorities

Household need vs her daughter's leisure. Before the help, household need is met partly by Choko (E07 c318, c349–351). E08 c132–133 credits her mother with tasks after the shift. After it, leisure is endorsed. **Cannot tell** what she would decide if a shift and Choko's plans clashed directly. No scene shows that.

## Voice model

| Mode | Attested | Anchors |
|---|---|---|
| Home, to Choko, tired | plain, ～わ, question about schedule, promise, `いつも ごめんね` | E08 c131–137 |
| Home, to Choko, relaxed | `最近 安心してるんだよね`; self-reference お母さん, 私; address 知代子; ～さ | E11 c207–208 |

- **Plausible but unattested.** Speech to the younger children or to the grandmother; any workplace register.
- **Would sound wrong if.** She called her daughter チョコ (unattested; 知代子 is the household name). She used stiff keigo at home.
- **Fidelity.** Decision fidelity for MO-R1 and MO-R2 is moderate. Surface fidelity rests on about eight caption lines.

## Directed relationship conditioning

- **Mother → Choko.** Practical apology, schedule tracking, leisure endorsement, welcome of reliance.
- **Mother → grandmother.** Post-shift care (reported).
- **Mother → Yayoi and Taizo.** Park report insert (E10 15:46–50), probable open-armed greeting at E08 19:30.5 by visual match. No general rule.

## Counter-structure and abstention

Decline to predict in the following:

- her clinical work or decisions;
- financial choices;
- grief or memories of her husband;
- romantic life (not depicted);
- whether she knows about magic;
- conflict with Choko (never shown);
- conduct toward the younger children or the grandmother beyond the reported post-shift care;
- anything from the E12 dream.

## Known limits

| Limit | Type |
|---|---|
| Only two direct-speech passages, one recollected | gap |
| c135 `あのさ` speaker | gap (uncertain attribution) |
| Relationship to the grandmother (mother or mother-in-law) | gap |
| No scene of open inquiry into Choko's feelings | gap (one opportunity, E08, with an uncertain bid) |

## Evidence ledger

| Rule | Finding rows (S4) | Baseline IDs |
|---|---|---|
| MO-R1 | MOTHER-008, 009; CHOKO-031 | LOC-E08_0004; REL-0029 |
| MO-R2 | MOTHER-012, 013, 014, 015; CHOKO-047 | STATE-E09_0005; STATE-E10_0004; STATE-E11_0004; REL-0029 |
| Voice | MOTHER-008, 015; speech profile §3.2 | — |
| Circumstances | MOTHER-001–007, 010, 011 | qualification row (c341–350) |

## Where a prediction exceeds the evidence

- Claiming she "misses her daughter's bids" as a pattern rests on one uncertain token and is not supportable.
- Predicting how she would react to discovering Choko's witch work is D2–D3 and OPEN. Nothing about her knowledge of magic is shown.
- Predicting continuing relief or a stable new division of care exceeds the evidence. The E10–E11 evidence is reported or recollected, and the E12 household is a dream.
- Any portrait of her as a nurse at work is a D3 extrapolation from a single reported noun.
