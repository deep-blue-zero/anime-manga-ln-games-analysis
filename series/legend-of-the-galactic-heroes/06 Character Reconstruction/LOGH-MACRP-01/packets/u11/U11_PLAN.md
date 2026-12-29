# LOGH-MACRP-01 U11 plan: coverage review of the four plot-critical drafts

Fixed before any reviewer or designer is launched. Its digest is recorded with the prelaunch digests.

## 1. Authorization and scope

- **Authorization.** The owner, 2026-12-08. Asked about the open item U10 (the five subjects not accepted after U9), the owner wrote: "U10: 4/5 not accepted characters listed are considered plot critical, so what would you suggest". The principal recommended:
  - leaving Littenheim's draft noncurrent;
  - for Reinhard, Kircheis, Hilda and Oberstein, a coverage review rather than another per-loss review, then a fresh sealed test with more probes per subject;
  - a stop rule fixed in advance.

  Asked "Should I go ahead with that U10 plan: Littenheim left as a draft, and a coverage review plus a fresh sealed test for Reinhard, Kircheis, Hilda and Oberstein, with the stop rule?", the owner replied: "Yes". This authorizes this review (U11) and a fresh sealed test of its result (U12, `packets/u12/U12_TEST_PLAN.md`).
- **Why a coverage review.** U5 and U8 each fixed the rules behind the losses they were given, and the next fresh sealed set found new losses elsewhere for the same subjects (run record Section 12.2). In U9, three of the four probes with a primary loss lie on chapter sections the tested draft does not cite. The fourth (Kircheis, U9-1-P05) is on a cited section, where the draft settles what the passage leaves open (U9 results record, Section 6). U11 therefore does two things:
  - (A) it reviews the rules behind the U9 losses, as U8 did for U6;
  - (B) it sweeps source sections the tested drafts do not cite, to find rules that are wrong, too strong, missing a condition or an abstention, or missing.
- **Scope.**
  - *(A) Loss items:* every U9 judgment in which the revised response was rated worse than the baseline, for the four subjects: 5 probes, 8 judgments, built by script (`build_u11_inputs.py`).
  - *(B) Coverage lists:* source sections the tested draft cites nowhere, selected by script from surface-name counts (`coverage_index_u11.py`):
    - Kircheis: every uncited section with at least 6 occurrences of his name (41 sections);
    - Hilda: every uncited section with at least 3 (34 sections);
    - Oberstein: every uncited section with at least 3 (44 sections);
    - Reinhard: his name occurs in far more uncited text than one review can read, so two reviewers split his range:
      - reviewer 1: the gaiden and M01–M04, the 3 uncited sections per volume with the most occurrences (24 sections);
      - reviewer 2: M05–M10, the 4 per volume (24 sections).

    Name counts are a retrieval proxy, not evidence.
- **Not in scope.**
  - No new source admitted, and no sequential re-reading.
  - No re-scoring of any judgment.
  - No change to any frozen finding record or released probe.
  - No change to Littenheim's draft, or to any subject outside the four except where a derived draft row for one of the four names them.
  - No promotion, and MACRP-F is not used.

## 2. Configuration

- **Reviewers.** Five independent reviewer contexts, each launched in a separate subagent context with the Opus model setting at the `xhigh` effort setting:
  - reviewer 1: Reinhard, gaiden and M01–M04, with loss item U9-1-P03;
  - reviewer 2: Reinhard, M05–M10;
  - reviewer 3: Kircheis, with U9-1-P05;
  - reviewer 4: Hilda, with U9-1-P12;
  - reviewer 5: Oberstein, with U9-2-P02 and U9-2-P03.

  Each receives:
  - the common packet and the assignments;
  - its loss items and coverage list;
  - the tested drafts (the U9 freeze, unchanged since);
  - the frozen findings and registers, and the derived drafts;
  - the respondent and judge common packets;
  - the baseline 00–15, the Japanese source and the concordance.

  No reviewer sees another's output, an earlier review, a disposition record, an aggregate result or any sealed file.
- **Principal.** Dispositions every recommended fix. Before accepting a fix, the principal opens the cited lines in the Japanese source and verifies quoted strings and speaker or narrator attribution. Wherever a fix states something new, the principal opens that line before writing it. Where the two Reinhard reviewers bear on the same statement, the principal reconciles them in the source.

## 3. Disposition rules

As in U8 (`packets/u8/U8_PLAN.md`, Section 3), unchanged:
- A fix is accepted only if the source supports it as a statement about the subject across the relevant state range: a correction, a bound, a condition, an abstention or a voice condition.
- A fix that would write a released probe's scenario or expected answer into a draft is rejected.
- A `PROBE_WINDOW_ONLY` fix is accepted only where the probe window shows a draft statement to be false or too strong.
- Findings of `RESPONDENT_DEPARTURE`, `BASIS_DEFECT` or `JUDGING_DOUBT` are checked and recorded; they change no count.
- Errors in a frozen finding record are recorded as finding errata, continuing the FE numbering.
- Where a fix bears on a statement introduced at an earlier tagged revision, the statement is corrected or bounded, never silently reverted.
- The narrowest change the text supports is preferred over removing a supported statement.

Added for U11 (coverage findings):
- A rule added from a coverage section must hold beyond that one scene: it is stated with its state range, condition and strength, and the reviewer's second window (Section 5 of the common packet) is checked.
- A scene summary is not a rule. A draft gains a rule, a bound, a condition, an abstention boundary, a fact the draft lacks and needs (for example who a character has or has not met), or a voice condition, never a retelling.
- Each draft stays usable: the principal prefers corrections and bounds of existing statements to additions, and records every recommended fix it does not apply, with the reason.

## 4. Outputs and versions

- Changed drafts become **draft 0.6**, with inline `[0.6: …]` tags. Only the four subjects' drafts change. The derived drafts (relationship table, register matrices, discrimination matrix) are revised where a 0.6 change touches them.
- A U11 disposition record (`drafts/LOGH_MACRP_01_U11_DISPOSITION_RECORD.md`) gives every finding, its disposition, the principal's source check and the digests.
- The five review records, the packets, the inventory and the coverage lists are committed.

## 5. Order with respect to U12 (protocol Section 10.4)

- The two U12 designers are launched at the same time as the reviewers. They never see a draft, a review or a loss item; they receive only a list of the chapter sections each draft cites (locators, no content). The principal opens no sealed U12 file before the U12 freeze.
- **No draft is changed until the U12 seal is published.** The principal records the U12 digests in the run record and pushes them in a tranche before the first 0.6 change, so that the set is sealed before revision begins (protocol Section 10.4).

## 6. What U11 can and cannot show

- U11 can show whether the rules behind the U9 losses are supported by the source, and whether the drafts hold what the swept sections show.
- U11 cannot show that any fix improves a reconstruction. Every U9 probe is released and `REVISERS_EXPOSED`. Only U12 can test draft 0.6.
- **Acceptance.** U11 changes no acceptance. The four subjects stay `NOT_ACCEPTED` until U12 is read under its plan.
