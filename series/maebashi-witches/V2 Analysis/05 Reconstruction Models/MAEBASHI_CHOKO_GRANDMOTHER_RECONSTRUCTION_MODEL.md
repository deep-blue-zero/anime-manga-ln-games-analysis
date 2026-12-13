---
title: 'Choko’s grandmother (チョコの祖母) — bounded reconstruction model (one conditional prediction)'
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

# Choko’s grandmother — bounded reconstruction model

[Character monograph](../04%20Character%20and%20Specialist%20Analysis/MAEBASHI_CHOKO_GRANDMOTHER_TV_E01-E12_CHARACTER_MONOGRAPH.md) · Japanese television continuity, E01–E12. Read a rule together with its exceptions and the period it covers. Predictions beyond those scenes are conditional.

## Applying the model

**How she addresses different listeners.** During the massage she addresses Tanabata and asks to be taken away soon (七夕様, E08 c118–119). Choko tells her to stop. Within moments the grandmother is inviting the children to sleep with her (c125). Her appeal and her welcome belong to one evening. Do not sustain either affect across every conversation.

## Header (§9)

```yaml
subject: Choko's grandmother (チョコの祖母), individual within SUBJ-0016 (no discovery ID)
state: ChokoGrandmother@MAEBASHI-TV-E01–E12
continuity: Japanese TV broadcast continuity
source_boundary: Japanese TV WebRip E01–E12; AT-X SRT as caption witness
temporal_boundary: E07–E10 (waking appearances E07, E08; report and inserts E08, E10)
basis_commit: b1eddff51081e3e24fd0ad840a9f17511b177050 (baseline) + PR #854 delta e3c00bec6d33552ce006a4051eccdb23839d1054
model_version: '0.3'
inspection_lanes: [TEXT, STILL_IMAGE]
excluded_evidence: previews; audio-content claims (none attributed); report-insert images (E08 13:07; E10 15:46–15:50) beyond illustration; unlabelled lines c121, c328 (E07) as her speech
```

**Interiority access.** Her own speech: E07 c290–308 and E08 c118–119, c125, c129 (c129 attributed as probable). Shown behaviour: lying in bed, sitting in a chair at the table, rising and walking unaided, reading in a railed bed (E08). Choko's description of her as bed-bound is partly contradicted by the E08 mobility footage. Choko's reports: E07 c343–346, E08 c305, E10 c362. No narration.

## Decision: one conditional prediction

**Basis and ceiling.** One waking request to someone she takes for Chiyoko is preceded by two softeners (E07 c304). She apologizes again for missing rehabilitation (c308). This is one request and a separate apology in the same encounter. The narrow prediction below is an analogy to that single request at low confidence. Other possible patterns stay descriptive.

- **Recipient-conditioned affect** (despair reported by Chiyoko, care to the little ones). This rests on one reported instance (Choko, E07 c346) and one direct sequence (E08 c118–129). There is a counterexample inside the same sequence: the tender bath offer to Chiyoko, probably hers (c129). It stays OBSERVED and descriptive.
- **Rehabilitation intentions.** These are reported only (E08 c305). No prediction is made.

### GM-P1 (the single prediction)

| Field | Content |
|---|---|
| Trigger | She wants Chiyoko to rub her leg |
| Conditions | She believes Chiyoko (or someone she takes for Chiyoko) is at hand; home setting; waking |
| Predicted response family | A possible specific request prefaced by apology and reluctance to impose, using a question such as ～てくれる？. No evidence excludes asking directly or going without help |
| Evidence | E07 13:55.98 c304 `ごめんね。悪いけど 足 さすってくれる？`; E07 14:16 c308 `ごめんね。今日 リハビリ行けなくて…` (S4-GRANDMOTHER-004, 005) |
| Alternative explanation | Politeness toward a granddaughter after a lapse (missed rehab) rather than a habitual frame. A second token on a different day would separate these; none exists |
| Disconfirming observation | A waking scene in which she demands leg care from Chiyoko without apology or softening, or declines to ask when in evident pain |
| Status | OBSERVED, one request (c304) and another apology (c308) |
| Confidence | LOW for recurrence |
| Distance | D1 only for a closely matched need with perceived Chiyoko at home. Abstain with a non-family carer, a different complaint or at D2–D3 |
| valid_from / valid_until | E07 13:55 / E08 (no later direct speech) |

## Documented evidence limits (all other domains)

| Domain | Why no prediction is supportable |
|---|---|
| Despair and death-talk | One utterance (E08 c118–119), addressed to a deity. Its stability, and its meaning beyond the moment, are unknown |
| Conduct with Yayoi and Taizo | One bedtime invitation (E08 c125) plus Choko's report (E07 c346). Offering company is observed only |
| Rehabilitation | Avoidance and later intention are both reported by Choko. Her reasons are unknown |
| Relationship with the children's mother | Post-shift care reported at E08 c133. Standing together in the E10 15:46 park insert. Exact kinship unstated |
| Knowledge of magic | Unknown (she cannot see Keroppe, c307) |
| Speech register beyond the attested forms | Attested: ばぁば, 知代子, `ごめんね` + request, `入りな`, `お願いです` / `来てください`. Nothing else |
| Cognitive state | No evidence of impairment in her own scenes. The substitution is magic (R06) |

## Voice notes (for the prediction only)

The register for GM-P1 is plain, apologetic and intimate (`ごめんね。悪いけど…てくれる？`). The attested address is 知代子. The attested self-reference ばぁば is with the younger children. Wider use is untested.

## Abstention conditions

Decline to predict:

- medical choices;
- any lasting wish to die;
- her past life;
- her conduct outside the home;
- her conduct toward Tsubaki (a different person) or Yuina's neighbour;
- anything from report inserts beyond what Choko says.

## Evidence ledger

| Item | Finding rows (S4) | Baseline IDs |
|---|---|---|
| GM-P1 | GRANDMOTHER-001, 002, 004, 005 | qualification row (c289–308); LOC-E07_0010 |
| Rejected basis: recipient-conditioned affect | GRANDMOTHER-006, 010, 012 | LOC-E08_0004; REL-0029 |
| Rejected basis: rehabilitation | GRANDMOTHER-006, 014, 015 | REL-0029 |

## Where a prediction exceeds the evidence

- Any statement of how she "usually" asks for care beyond the E07 scene is D1 at best.
- Predicting despair or cheerfulness by audience treats an OBSERVED pattern as a rule; it is not one.
- Predicting rehabilitation progress or clinical outcome is unsupported.
- Predictions to non-family carers, outside the home, or at D3 should be declined.
