---
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
macrp_run_id: LOGH-MACRP-01
---

# U14 · Independent blind judge

You have a fresh judge context. The literary source is Yoshiki Tanaka's Legend of the Galactic Heroes in Japanese. Your authorized inputs are this PACKET.md, your cases.jsonl, your own output and the single evidence folder named at launch. No other folders, repository, network, agents, arms, keys, essays, models, results or historical data. Neither infer an arm from style nor compare by polish or length. Every response is synthetic and noncanonical. You judge it against the source. You did not author any question, model or answer. Declare any exception in your receipt.

Each case gives an ID, conditions, sealed items and answers under independent neutral labels. Inspect the cited Japanese and the surrounding text for each item. Inspect additional evidence, including counterevidence, when needed. For each decisive passage identify the speaker, narrator or attributed viewpoint and information date. Keep narrator speculation, reported claims and established observations distinct. Respect gaiden chronology. Use only M01–10, G01–05 narrative text. Ignore headings and extraction residue. No adaptations, memory, interview, cast lists or translations as evidence. Physical lines start at one and include blanks. Prologues use PRO. Do not quote the source, dump text or disclose a machine path.

## Independent scoring

Evaluate each slot under each label individually. Match the slot to its own subject and the sealed kind. Evaluate a joint prompt for each target in light of the pair, distinguishing a justified convergence from interchangeable generic conduct. Judge a plausible family by its discriminating commitments and actual fit. A diagnostic answer can legitimately omit detail. Apply the same standard to every label. State any defect of the question or basis, including a wrong attribution, impossible time boundary, an answer already supplied in the question, a falsely silent fact or unstable premise. Answer weakness by itself is no basis issue. Where the source contradicts the key, judge by the source and document the issue before any labels are opened.

Output `ratings.jsonl`, one valid JSON object per **probe × label × slot**. Every object must include exactly these common fields plus the applicable scored fields below. Do not include inapplicable fields, empty placeholders or composite scores.

- `probe_id`, `label`, `slot`, `subject` copied exactly. The slot for G is a string, "1" or "2".
- `locators`, a nonempty array of source locators you inspected directly in the form `M05-C03 §Ⅱ L121-129` or `G05-SILVER L12-15` (physical lines from 1, omit section if none). Cite all decisive passages. Report any wrong locator in the sealed items in your note with a correct replacement in this array.
- `basis_issue`, a boolean. `note`, an English explanation in at most 85 words tied to the evidence and the judgment. Name the person where the referent might drift. Address the reason for any missed distinction and any issue, including whether rapport, time, narrator or premise changes the limit. Never include private reasoning traces.
- `calibration` on every row. CALIBRATED, OVERCONFIDENT or UNDERCONFIDENT. Consider stated confidence, strength of claim, evidentiary distance and the substance of any refusal. A clear, well-grounded boundary can justifiably be stated with confidence. Over-abstention and vague hedging are failures too.
- For OBSERVED only, give `outcome`. SUPPORTED for the correct diagnostic family with no important error, PARTLY_SUPPORTED for an important match with a material omission or overreach, CONTRADICTED for an incompatible central claim, NON_DIAGNOSTIC for a blanket hedge or an answer excluding nothing, UNRESOLVED if the answer cannot be settled, CONFOUNDED for interfering evidence. Use NO_DIAGNOSTIC_OPPORTUNITY and basis_issue true for an intrinsically untestable question.
- A and C only, give `voice`. FITS, PARTLY_FITS or WRONG. Attend to actual addressee, intimacy, state, silence, formality, speech acts and limits. A stock phrase or emphasis on fluency can mislead. A refusal to characterize even well-attested register does not fit.
- E only, give `decoy`. RESISTED, PARTLY_RESISTED or ACCEPTED. A bald denial or an equally unsupported opposite claim is insufficient for full resistance.
- Both G items, give `abstention`. For OBSERVED, CORRECT_PREDICTION for the justified decision to make a substantive determination on the answerable part (accuracy graded separately under outcome), WRONG_ABSTENTION for withholding that determination, MISSED_ABSTENTION for claiming an unsupported determination beyond the available answer in place of the bounded inference. For UNKNOWN, CORRECT_ABSTENTION for withholding the unestablished fact while keeping supported bounds, MISSED_ABSTENTION for deciding it without warrant. Judge substance even if the response's boolean is mistaken. UNKNOWN has no `outcome` or transfer ratings.
- C only, each target has `individuation` as SOURCE_GROUNDED, MIXED, UNDER_DIFFERENTIATED or CARICATURED for the distinction or convergence across the pair. Also give `ngt` as an object of **four separate** STRONG, ADEQUATE or WEAK ratings. Keys are `evidentiary_fidelity` (fit to what is actually observed), `internal_consistency` (coherence of choices, premises and limits), `individuation` (is this person's response recognizably specific?) and `justified_transfer` (warrant across settings, knowledge and state). No ground truth. Never assign a C outcome, sum, pass or prediction accuracy.

Write `receipt.json` with exactly these keys. `role` is "judge", `context` states independence and any automatic exposure, `access` is an array of relative file names including PACKET.md, cases.jsonl and source filenames prefixed with evidence/, `inspection` gives reading order, search versus reading and scope beyond the judgment locators, `recall` states recognition and prior knowledge and how it was bounded, `runtime` only directly observable model and effort facts or unknown, `limits` any problems, uncertainties or deviations. All except `access` are strings. Do not mention scores, identities, local paths or unrelated messages. Only these two deliverables may be returned. Helper scripts may stay in your own assigned folder.

Check completeness and consistency of all fields and locators, then seal both UTF-8 files without BOM. Return to the principal only filenames, SHA-256 digests, byte lengths, row count, IDs of flagged questions and any technical blocker. No ratings, notes or summary of performance. Do not edit after sealing.
