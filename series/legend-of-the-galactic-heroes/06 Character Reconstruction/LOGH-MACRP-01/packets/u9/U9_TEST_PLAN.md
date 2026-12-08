# LOGH MACRP-01: U9 test plan (fixed before the designers are launched)

This plan was written before any U9 designer was launched, and so before any U9 probe existed. It fixes the design, the arms, the judging design, the scoring rules and the acceptance reading for the fresh sealed probe set U9. It follows the U6 plan (`packets/u6/U6_TEST_PLAN.md`) except where stated.

## 1. Authorization and purpose

- **Authorization.** The owner, 2026-12-06, in reply to "For the 14 not accepted, you can authorize a targeted review plus a new sealed test, switch to the outcome-only reading, or leave them as drafts. Which do you want?": "Review and retest". The review is U8 (`packets/u8/U8_PLAN.md`); this test is U9.
- **Purpose.** Test the drafts that result from U8 (draft 0.5, or draft 0.4 for a subject U8 does not change) for the 14 subjects not accepted after U6: Reinhard, Kircheis, Annerose, Hilda, Mittermeyer, Bittenfeld, Evangeline Mittermeyer, Oberstein, Frederica, Schönkopf, Trunicht, Rubinsky, Littenheim and Ivan Konev. Every U6 probe is released and `REVISERS_EXPOSED`, so only a set designed and sealed in contexts that no reviser shares can show whether the U8 fixes remove the U6 regressions.
- **Not in scope.** No source is admitted; no sequential re-reading; no revision of any draft between the freeze and the end of judging; no re-scoring of any earlier judgment; no test of the eight subjects accepted after U6; no promotion; MACRP-F is not used.

## 2. Design

- **Two designer contexts,** as in U6: U9-1 (Reinhard, Kircheis, Annerose, Hilda, Mittermeyer, Bittenfeld; Evangeline Mittermeyer) and U9-2 (Oberstein, Frederica, Schönkopf, Trunicht, Rubinsky; Littenheim, Ivan Konev), each launched in its own new subagent context with the Opus model setting at the `xhigh` effort setting. Neither designer sees the other's files, any draft, any review or any loss item. Each half seals its own five files.
- **Packet.** `packets/u9/U9_PROBE_DESIGNER_PACKET.md`. It gives the designers every released probe set (the tranche 4 set and its supplement, U3, and both U6 halves), and lists the 45 probes studied with their source passages in the two targeted reviews (the 30 of U5 and the 15 of U8), which the designers must also keep out of for the same subject at the level of the chapter section.
- **Seal before revision.** The designers are launched at the same time as the U8 reviewers. Each hands back only file names, SHA-256 digests, byte lengths and counts per test type. The principal records the ten digests in run record Section 10 and publishes them in a pushed tranche **before any 0.5 change is made to any draft**, so that the set is sealed before revision begins (protocol Section 10.4). The principal opens no sealed file until the freeze (Section 3) is recorded.

## 3. Freeze

- **Drafts.** The 14 subjects' drafts as committed in the tranche that records U8 (draft 0.5, or 0.4 where U8 changes nothing). Any character outside the 14 whom a probe names is given at its current draft, frozen the same way. Before release, the principal records the SHA-256 of every draft given to a respondent and checks it against the blob at the freeze head. Any draft changed after the freeze stops the test.
- **Baseline.** As in U6: the frozen baseline documents that analyze the named characters, checked against the frozen release.

## 4. Arms, respondents and judges

As in U6 (Section 4 there), unchanged except for work folders:
- **Arms.** Revised (the frozen drafts of the named characters), Baseline (the baseline documents), Control (the character's name and the conditions only; every A and C probe).
- **Respondents.** One fresh context per arm and batch, launched with the Sonnet model setting at medium effort, under `packets/testing/RESPONDENT_COMMON.md`. One response per arm per probe. **Each respondent writes in its own work folder** (a U6 lesson: shared folders let helper scripts overwrite one another).
- **Blinding.** The tranche 4 normalization rules with the four U6 additions, a recorded seed, logged substitutions, a residual scan, an independent shuffle for each judge.
- **Judges.** Two independent judges for every probe, in separate contexts, launched with the Opus model setting at high effort, under `packets/testing/JUDGE_COMMON.md`, with the sealed judging basis, the respondent conditions and the Japanese source: U9-J1 and U9-J2 for U9-1, U9-J3 and U9-J4 for U9-2. Judge A is U9-J1 or U9-J3; judge B is U9-J2 or U9-J4.

## 5. Scoring

As in U6 (Section 5 there): counts only; each judge's W/T/L reported separately with the agreement counts; secondary judgments on calibration, decoy resistance, voice, individuation and G abstention items; the cited and uncited split. Stratum `U9_SEALED`: probe exposure `SEALED_FROM_REVISERS`; outcome exposure per probe as the designer labelled it; latent knowledge `CANNOT_BE_EXCLUDED`; the results describe the frozen drafts only. A probe whose basis a judge flags and the principal confirms wrong in the source is reported apart and kept out of the counts, with the decision and its locator recorded.

## 6. Acceptance reading (fixed now, before any result exists)

For each of the 14 subjects, at the version frozen for U9:

1. **Criterion (d) on U9, strict reading.** A regression is any judgment, by either judge, in which the revised response is worse than the baseline response, in a U9 probe that names the subject: outcome, decoy, G abstention items, individuation, voice or calibration. A loss in a multi-character probe attaches to every subject it names. A subject with any U9 regression is not accepted.
2. **Earlier regressions.** Every earlier regression of these subjects was reviewed against the source in a targeted review: the tranche 4 and U3 regressions in U5, and the U6 regressions in U8. Under this plan, an earlier regression does not count against the U9 version when both of these hold: a targeted review dispositioned it (U5 or U8), and the U9 version shows no regression in U9. The earlier regressions stay recorded in Section 12.2.
3. **Coverage.** A subject is assessed only if U9 holds at least the probes its kind requires (packet Section 3), or a sealed note explains each missing type. A subject whose U9 coverage is missing a required type without such a note is not accepted, and the gap is recorded.
4. **Other criteria.** (a), (b), (c) and (e) are read as in Section 12.2. Section 10.4 is met for the U9 version if the seal is published before any 0.5 change and no reviser reads a sealed file before the freeze.
5. **Other readings reported alongside.** The result is also reported under three other readings: the U3 reading, under which a regression in any earlier probe or in U9 counts (no subject could then be accepted, because every one of the 14 has an earlier regression); the outcome-only reading (only the primary judgment counts, in U9 and, through point 2, earlier); and an attributed reading, under which a loss in a multi-character probe attaches to a named subject unless the notes of every judge who rated the loss place its cause only in other named characters' parts. The principal records the note each attribution rests on. The owner may choose a reading other than the one in point 2. That choice changes Section 12.2 and the qualification record, not the test.

## 7. Records

After the test, as in U6: the released U9 files (front matter added to the Markdown files, JSONL bytes unchanged), the batch and judge packets, the responses (generated text, never evidence), the blinding keys and logs, the judgments, the receipts, a U9 results record, the acceptance of the 14 subjects in run record Section 12.2, and the qualification record's acceptance section updated for the result.
