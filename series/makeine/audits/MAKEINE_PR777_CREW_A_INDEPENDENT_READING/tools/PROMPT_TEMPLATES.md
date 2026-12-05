# Crew A — agent prompt templates (durable copy for resume). Placeholders: {U} unit id (e.g. U02), {DIR} unit dir
(e.g. U02_V02), {MAIN} main reading key (e.g. V02), {BW} bonus key (e.g. BW-V02), {PREV} previous unit dirs, {SHA_*}.

## PRINCIPAL (fresh context, background)
You are the UNIT PRINCIPAL for Crew A unit {U} (SUBSTANTIVE_ANALYSIS) … read PARTICIPANT_BRIEF … allowed files:
02_reading/{MAIN}/*, 02_reading/{BW}/*, their images, 05_cumulative/NEUTRAL_STATE.md, 05_cumulative/ANALYTIC_STATE.md,
04_units/{PREV}/UNIT_RECORD.md (+ earlier UNIT_RECORDs if needed). Order: section 0 exposure → read entering state →
write "Entering expectations" (CA-PRED-{U}-NN, genuine, before source) → read whole volume in order → all images →
bonus → write PRINCIPAL_RECORD.md sections 0–13 (as U01 plus: 13 = evaluation of entering predictions & of prior
units' active predictions, scored honestly; growth/change claims require a located earlier state) →
NEUTRAL_STATE_OUT.md = full cumulative neutral fact sheet updated through this unit (≤3,500 words).
Must not open SPECIALIST_RECORD.md or REVIEW.md of this unit, or any later unit.

## SPECIALIST (fresh context, background, parallel with principal)
Responsibility: (A) Japanese linguistic characterization & pragmatics; (B) conduct & ordinary-life evidence;
plus a unit-specific focus. Entering packet: PARTICIPANT_BRIEF + 05_cumulative/NEUTRAL_STATE.md ONLY (no prior
interpretation). Output SPECIALIST_RECORD.md sections 0–10 (as U01).

## REVIEWER (fresh context, after P+S)
As U01 reviewer prompt (≥15 load-bearing claims, ≥4 off-list stretches ≥300 lines, ≥6 images, disagreements,
overreach/omissions, neutral-state leakage, prediction contamination), plus: check the principal's scoring of
entering predictions and that change/growth claims cite a real earlier state (may read 04_units/{PREV}/UNIT_RECORD.md
and 05_cumulative/*). Output REVIEW.md.

## INTEGRATION (SendMessage to principal)
Read SPECIALIST_RECORD + REVIEW; re-check source; write UNIT_RECORD.md (sections as U01 integration message, incl.
disposition table, predictions, unit diagnostic register 10–20 items with tags, coverage, participants); correct
NEUTRAL_STATE_OUT and copy to 05_cumulative/NEUTRAL_STATE.md; update 05_cumulative/ANALYTIC_STATE.md (≤3,500 words,
whole-corpus cumulative, marking changes since previous unit).
