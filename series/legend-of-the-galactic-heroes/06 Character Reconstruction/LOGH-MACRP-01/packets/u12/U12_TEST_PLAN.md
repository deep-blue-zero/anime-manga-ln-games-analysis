# LOGH MACRP-01: U12 test plan (fixed before the designers are launched)

This plan was written before any U12 designer was launched, and so before any U12 probe existed. It fixes the design, the arms, the judging design, the scoring rules, the acceptance reading and the stop rule for the fresh sealed probe set U12. It follows the U9 plan (`packets/u9/U9_TEST_PLAN.md`) except where stated.

## 1. Authorization and purpose

- **Authorization.** The owner, 2026-12-08, in reply to "Should I go ahead with that U10 plan: Littenheim left as a draft, and a coverage review plus a fresh sealed test for Reinhard, Kircheis, Hilda and Oberstein, with the stop rule?": "Yes". The review is U11 (`packets/u11/U11_PLAN.md`); this test is U12.
- **Purpose.** Test the drafts that result from U11 (draft 0.6, or draft 0.5 for a subject U11 does not change) for the four plot-critical subjects not accepted after U9: Reinhard, Kircheis, Hilda and Oberstein. Every U9 probe is released and `REVISERS_EXPOSED`, so only a set designed and sealed in contexts that no reviser shares can show whether the U11 fixes hold.
- **Not in scope.**
  - No source is admitted, and there is no sequential re-reading.
  - No draft is revised between the freeze and the end of judging.
  - No earlier judgment is re-scored.
  - No test of any other subject: Littenheim stays untested and noncurrent (owner decision U10).
  - No promotion, and MACRP-F is not used.

## 2. Design

- **Two designer contexts:**
  - U12-1: Reinhard and Kircheis;
  - U12-2: Hilda and Oberstein.

  Each is launched in its own new subagent context with the Opus model setting at the `xhigh` effort setting. Neither designer sees the other's files, any draft, any review or any loss item. Each half seals its own five files.
- **More probes per subject.** U9 gave each of these subjects two to five probes. U12 asks for at least two A or B, two E and two G probes per subject, and coverage in at least two C probes: about seven to nine probes each.
- **Weighted toward uncited passages.** The designers receive a list of the chapter sections each current draft cites (`packets/u12/U12_CITED_SECTIONS.md`: locators only, no content). At least half of each subject's A, B, E and G probes must draw their tested passage from a section not on that subject's list. In U9 most losses fell on uncited sections, and U11 sweeps uncited sections, so this tests the fixes where the drafts were weakest.
- **Packet.** `packets/u12/U12_PROBE_DESIGNER_PACKET.md`. It gives the designers every released probe set (the tranche 4 set and its supplement, U3, both U6 halves and both U9 halves). It also lists the 50 probes studied with their source passages in targeted reviews: the 30 of U5, the 15 of U8 and the 5 of U11. Designers must also keep out of those probes' chapter sections for the same subject.
- **Seal before revision.**
  - The designers are launched at the same time as the U11 reviewers.
  - Each hands back only file names, SHA-256 digests, byte lengths and counts per test type.
  - The principal records the ten digests in run record Section 10 and publishes them in a pushed tranche **before any 0.6 change is made to any draft**, so that the set is sealed before revision begins (protocol Section 10.4).
  - The principal opens no sealed file until the freeze (Section 3) is recorded.

## 3. Freeze

- **Drafts.** The four subjects' drafts as committed in the tranche that records U11 (draft 0.6, or 0.5 where U11 changes nothing). Any character outside the four whom a probe names is given at its current draft, frozen the same way. Before release, the principal records the SHA-256 of every draft given to a respondent and checks it against the blob at the freeze head. Any draft changed after the freeze stops the test.
- **Baseline.** As in U9: the frozen baseline documents that analyze the named characters, checked against the frozen release.

## 4. Arms, respondents and judges

As in U9 (Section 4 there), unchanged:
- **Arms.** Revised (the frozen drafts of the named characters), Baseline (the baseline documents), Control (the character's name and the conditions only; every A and C probe).
- **Respondents.** One fresh context per arm and batch, launched with the Sonnet model setting at medium effort, under `packets/testing/RESPONDENT_COMMON.md`. One response per arm per probe. Each respondent writes in its own work folder.
- **Blinding.** The tranche 4 normalization rules with the U6 additions, plus one U9 addition: gaiden story locators (`G05-MORNING`, `G05-GOLDEN` and the like) are normalized like chapter locators. A recorded seed, logged substitutions, a residual scan, and an independent shuffle for each judge.
- **Judges.** Two independent judges for every probe, in separate contexts, launched with the Opus model setting at high effort, under `packets/testing/JUDGE_COMMON.md`, with the sealed judging basis, the respondent conditions and the Japanese source:
  - U12-J1 and U12-J2 for U12-1;
  - U12-J3 and U12-J4 for U12-2.

  Judge A is U12-J1 or U12-J3; judge B is U12-J2 or U12-J4.

## 5. Scoring

As in U9 (Section 5 there):
- Counts only. Each judge's W/T/L is reported separately, with the agreement counts.
- Secondary judgments: calibration, decoy resistance, voice, individuation and the G abstention items.
- The cited and uncited split.
- Stratum `U12_SEALED`:
  - probe exposure `SEALED_FROM_REVISERS`;
  - outcome exposure per probe, as the designer labelled it;
  - latent knowledge `CANNOT_BE_EXCLUDED`;
  - the results describe the frozen drafts only.
- **Basis defects.** A probe whose basis a judge flags, and the principal confirms wrong in the source, is reported apart and kept out of the counts, with the decision and its locator recorded.

## 6. Acceptance reading and stop rule (fixed now, before any result exists)

For each of the four subjects, at the version frozen for U12:

1. **Criterion (d) on U12, strict reading.** A regression is any judgment, by either judge, in which the revised response is worse than the baseline response, in a U12 probe that names the subject: outcome, decoy, G abstention items, individuation, voice or calibration. A loss in a multi-character probe attaches to every subject it names. A subject with any U12 regression is not accepted.
2. **Earlier regressions.** Every earlier regression of these subjects was, or will be, reviewed against the source in a targeted review:
   - the tranche 4 and U3 regressions in U5;
   - the U6 regressions in U8;
   - the U9 regressions in U11.

   An earlier regression does not count against the U12 version when both of these hold: a targeted review dispositioned it, and the U12 version shows no regression in U12. The earlier regressions stay recorded in Section 12.2.
3. **Coverage.** A subject is assessed only if U12 holds the probes its composition requires (packet Section 3), or a sealed note explains each missing probe. A subject whose U12 coverage is short without such a note is not accepted, and the gap is recorded.
4. **Other criteria.** (a), (b), (c) and (e) are read as in Section 12.2. Section 10.4 is met for the U12 version if the seal is published before any 0.6 change and no reviser reads a sealed file before the freeze.
5. **Other readings reported alongside.** The result is also reported under three other readings:
   - the U3 reading: a regression in any earlier probe or in U12 counts, so no subject could be accepted, because every one of the four has an earlier regression;
   - the outcome-only reading: only the primary judgment counts, in U12 and, through point 2, earlier;
   - the attributed reading: a loss in a multi-character probe attaches to a named subject unless the notes of every judge who rated the loss place its cause only in other named characters' parts. The principal records the note each attribution rests on.

   The owner may choose a reading other than the one in point 1. That choice changes Section 12.2 and the qualification record, not the test.
6. **Stop rule** (owner decision U10). U11 and U12 are the last review and test of these four subjects in this run.
   - A subject accepted under the reading in force becomes eligible for promotion under owner decision D3.
   - A subject not accepted keeps its drafts `draft_noncurrent`, and the run closes for it: no further review, revision or test of that subject is proposed in this run. Its production obligation, if any, works from the frozen findings and the source (qualification record, Section 5).

## 7. Records

After the test, as in U9:
- the released U12 files (front matter added to the Markdown files, JSONL bytes unchanged);
- the batch and judge packets;
- the responses (generated text, never evidence);
- the blinding keys and logs;
- the judgments and the receipts;
- a U12 results record;
- the acceptance of the four subjects in run record Section 12.2;
- the qualification record's acceptance section, updated for the result.
