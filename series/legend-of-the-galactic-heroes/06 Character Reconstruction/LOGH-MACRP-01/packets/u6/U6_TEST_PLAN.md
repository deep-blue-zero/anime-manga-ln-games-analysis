# LOGH MACRP-01: U6 test plan (fixed before the designers are launched)

This plan was written before any U6 designer was launched, and so before any U6 probe existed. It fixes the design, the arms, the judging design, the scoring rules and the acceptance reading for the fresh sealed probe set U6. It follows the U3 plan (`packets/u3/U3_TEST_PLAN.md`) except where stated.

## 1. Authorization and purpose

- **Authorization.** The owner, 2026-12-06, in reply to the question "Do you want to authorize U6, a fresh sealed probe set designed in a new context, to test draft 0.4 of the 22 subjects?": "Yes".
- **Purpose.** Test draft 0.4 of the 22 subjects that do not meet the acceptance criteria (run record Section 12.2). U5 read every released probe, U3's included, so every released probe is `REVISERS_EXPOSED` and none can test draft 0.4. Only a set designed and sealed in contexts that no reviser shares can show whether the U5 fixes remove the regressions.
- **Not in scope.** No source is admitted; no sequential re-reading; no revision of any draft between the seal and the release; no re-scoring of any earlier judgment; no promotion; MACRP-F is not used.

## 2. Design

- **Two designer contexts.** 22 subjects would need about 60 probes, twice the U3 set, and the U3 designer's context was already compacted once at 28 probes. The set is therefore designed in two halves, U6-1 and U6-2, each by its own new context, launched in separate subagent contexts with the Opus model setting at the `xhigh` effort setting. Neither designer sees the other's files. Each half seals its own five files.
- **Packet.** `packets/u6/U6_PROBE_DESIGNER_PACKET.md`. It names each half's subjects and the composition each subject needs, gives the designers every released probe set, and lists the thirty probes U5 studied with their source passages, which the designers must also keep out of for the same subject at the level of the chapter section.
- **Seal.** Each designer hands back only file names, SHA-256 digests, byte lengths and counts per test type. The principal records the ten digests in run record Section 10 and publishes them in tranche 9, before any further revision of any draft. The principal opens no sealed file until the freeze (Section 3) is recorded.

## 3. Freeze

- **Drafts.** The 22 subjects' drafts as they stand at draft 0.4 (tranche 8 head `898c3b45be70766846c408b121e0823c477ffa06`). Any character outside the 22 whom a probe names is given at its current draft, frozen the same way. Before release, the principal records the SHA-256 of every draft given to a respondent and checks it against the tranche 8 blob. Any draft changed after the seal stops the test.
- **Baseline.** As in U3: the frozen baseline documents that analyze the named characters, checked against the frozen release.

## 4. Arms, respondents and judges

As in U3 (`packets/u3/U3_TEST_PLAN.md`, Sections 2–4), unchanged:
- **Arms.** Revised (the frozen drafts of the named characters), Baseline (the baseline documents), Control (the character's name and the conditions only; every A and C probe).
- **Respondents.** One fresh context per arm and batch, launched with the Sonnet model setting at medium effort, under `packets/testing/RESPONDENT_COMMON.md`. One response per arm per probe.
- **Blinding.** The tranche 4 normalization rules, a recorded seed, logged substitutions, a residual scan, an independent shuffle for each judge.
- **Judges.** Two independent judges for every probe, in separate contexts, launched with the Opus model setting at high effort, under `packets/testing/JUDGE_COMMON.md`, with the sealed judging basis, the respondent conditions and the Japanese source. Because of the set's size, each half has its own pair of judges (U6-J1 and U6-J2 for U6-1; U6-J3 and U6-J4 for U6-2).

## 5. Scoring

As in U3 (Section 5 there): counts only; each judge's W/T/L reported separately with the agreement counts; secondary judgments on calibration, decoy resistance, voice, individuation and G abstention items. Stratum `U6_SEALED`: probe exposure `SEALED_FROM_REVISERS`; outcome exposure per probe as the designer labelled it; latent knowledge `CANNOT_BE_EXCLUDED`; the results describe the frozen drafts only. A probe whose basis a judge flags and the principal confirms wrong in the source is reported apart and kept out of the counts, with the decision and its locator recorded.

## 6. Acceptance reading (fixed now, before any result exists)

For each of the 22 subjects, at draft 0.4:

1. **Criterion (d) on U6, strict reading.** A regression is any judgment, by either judge, in which the revised response is worse than the baseline response, in a U6 probe that names the subject: outcome, decoy, G abstention items, individuation, voice or calibration. A loss in a multi-character probe attaches to every subject it names. A subject with any U6 regression is not accepted.
2. **Earlier regressions.** The regressions recorded in Section 12.2 were observed on earlier versions (draft 0.1 in tranche 4; the tranche 6 drafts in U3). Each of their 34 judgments was reviewed against the source in U5. Either the rule behind it was corrected or bounded in draft 0.4, or the loss was traced to something other than a draft statement, such as a respondent departing from the draft, a judging doubt or a basis defect (`drafts/LOGH_MACRP_01_U5_DISPOSITION_RECORD.md`, Sections 4 and 5). Under this plan, an earlier regression does not count against draft 0.4 when both of these hold: U5 dispositioned it, and draft 0.4 shows no regression in U6. The earlier regressions stay recorded in Section 12.2.
3. **Coverage.** A subject is assessed only if U6 holds at least the probes its kind requires (packet Section 3), or a sealed note explains each missing type. A subject whose U6 coverage is missing a required type without such a note is not accepted, and the gap is recorded.
4. **Other criteria.** (a), (b), (c) and (e) are read as in Section 12.2. Section 10.4 is met for draft 0.4 if the seal is published before any further revision and no reviser reads a sealed file before the freeze.
5. **Other readings reported alongside.** The result is also reported under two other readings: the U3 reading, under which a regression in either the earlier probes or U6 counts (no subject could then be accepted, because every one of the 22 has an earlier regression), and the outcome-only reading. The owner may choose a reading other than the one in point 2. That choice changes Section 12.2 and the qualification record, not the test.

## 7. Records

After the test, as in U3: the released U6 files (front matter added to the Markdown files, JSONL bytes unchanged), the batch and judge packets, the responses (generated text, never evidence), the blinding keys and logs, the judgments, the receipts, a U6 results record, and the acceptance of the 22 subjects in run record Section 12.2.
