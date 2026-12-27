---
title: "Birdie Wing — Analytical Method"
artifact_id: BW_ANALYTICAL_METHOD
artifact_type: analytical_method
series: birdie-wing
version: "1.1"
status: canonical
authority_generation: BW-INITIAL
authority_scope: "Governing procedure for bounded readings of the original television anime"
source_boundary: "BW-E01–BW-E13 (S01E01–S01E13) admitted"
created: 2026-12-11
last_updated: 2026-12-12
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
do_not_use_as_literary_evidence: true
---

# Birdie Wing — Analytical Method

Use this method with the [source register](BW_SOURCE_REGISTER.md) and [synthesis architecture](BW_SYNTHESIS_ARCHITECTURE.md). The corpus [anime method](../../governance/analytical-methods/GENERIC_ANIME_EPISODE_ANALYTICAL_METHOD.md) supplies the source-bounded baseline. TV Tokyo's public premise identifies Eve and Aoi Amawashi as golfers from different competitive worlds. Their motives, the force of those differences and the development of their relationship are questions for the admitted episodes. [TV Tokyo series introduction](https://www.tv-tokyo.co.jp/anime/birdie-wing/story/)

## Episode boundary and reading sequence

1. **Identify the witness and freeze the entering state.** Use overall broadcast order and bind the exact main-feature witness, derivatives, clock and inspected components. Carry forward only the accepted prior-unit state. Record who knows what, unresolved match conditions, promises, forecasts, confidence and what would disconfirm them. Freeze this record before inspecting the episode. If a participant already knows a resolution, record the actual exposure and restrict prospective credit to unaffected questions or an independently frozen account.
2. **Reconstruct the episode.** Segment by changes in event, time, location, point of view, competitive conditions or dramatic action. Check transitions between on-course play, off-course negotiation and any memory or replay. After applicable freezes, write a readable current-episode story synopsis near the front of the reading, after source and entering-state notes. Give the concrete opening, choices, match turns and ending within the episode's disclosure boundary. Mark testimony and uncertain outcomes in prose and cite material events by locator.
3. **Analyze consequential turns.** For each major choice, identify the options that the named participant could see, the constraints, the action and how its consequences were established. Examine competing explanations and any scene that weakens the preferred interpretation. Capture recurring state under the lenses below, retaining local evidence in the reading.
4. **Reconcile and close the episode.** Preserve independent contributions, challenges, unresolved gaps and dispositions in its checkpoint. Adjudicate entering forecasts using only knowledge through this episode. Record the exiting state and next unresolved questions, then update the named ledgers and corpus map in the same accepted transaction.

## What to observe

**Golf as dramatic action.** For consequential shots or match turns, recover who plays, the competitive format or local rule, the relevant hole and score or stakes when disclosed, the attempted choice and the verified result. Distinguish a shown outcome, a reported result, a forecast and a dramatized visualization. Use familiar golf rules to clarify opportunities only where the episode establishes that those rules apply. Where a score or causal step is withheld by a cut, retain the gap. Record named techniques as used, including observed conditions, limits, costs and failed uses. A character's boast or a stylized trajectory alone establishes no general capability.

**Access and obligation.** Follow who sets the rules, controls entry, supplies resources or expertise, carries risk and can sanction someone. Trace a promise, sponsorship or social debt by speaker, recipient, claimed terms and later enforcement. Compare competitive settings by what the episode depicts and records, including who gains or loses the ability to play. Treat publicity, commentary and participant descriptions as attributed perspectives.

**Character and relationships.** Track Eve's and Aoi's choices, disclosure, trust, rivalry, support and obligations toward specific people. Apply the same test to coaches, caddies, competitors, household members and institutional actors where the source supports it. Separate behavior, self-report, attributed belief and inference. Track the direction and reciprocity of each change. An act of help may create obligation, affection, competitive leverage or several simultaneously. Preserve evidence for plausible alternatives and keep intimacy or motive claims bounded by what the source gives.

**Audiovisual form.** Ask how framing, scale, geography, eyelines, impact, timing, crowd perspective, voice and music affect the understanding of a shot or exchange. Mark depicted game action separately from subjective imagery, named technique and editorial emphasis when the evidence permits. Repeated imagery or sound becomes a longitudinal motif when the links and changes in function can be demonstrated.

## Evidence and inspection

Use the `BUNDLE_MEDIATED` lane for the standing episode pass. Inspect ordered frame material and mapped Japanese text with enough surrounding evidence to recover the scene. Use high-fidelity frames for material score displays, attribution and expression. An SRT cue gives a wording candidate on its registered subtitle clock. Check the Japanese main audio when wording, speaker or register is decisive, particularly for absent lines, conflicting labels and the machine-transcribed E23. Retain original-language text anchors sparingly with their witness and cue IDs. Attribute any analytical gloss and preserve consequential ambiguities.

Continuous motion, the ordering of quick cuts, delivery, a sound bridge or audiovisual synchronization can alter a reading of match mechanics or relationships. Apply the [episode bundle specification](../../governance/source-policies/MANGA_ANIME_EPISODE_BUNDLE_SPECIFICATION.md). Record `VIDEO_NOT_REQUIRED` when the inspected channels suffice. Use `VIDEO_TARGETED_ESCALATION` for a recoverable interval and `VIDEO_FULL_EPISODE_ESCALATION` when the claim requires episode-wide continuity. Verify actual `CONTINUOUS_AV` or audio inspection capability for the assigned channel, report effective sampling if known, and use higher-rate inspection or measurement for events shorter than the observable interval. A sampled image establishes its depicted instant. Acoustic measurement establishes measured signal features. Direct listening establishes audibly inspectable content, with attribution and uncertainty. It does not supply an independent Japanese text witness.

For escalated claims, record the question, interval, witness clock and derivative transform, significance and required channels in the [evidence and claim ledger](BW_EVIDENCE_AND_CLAIM_LEDGER.md). Route review and merge dispositions through the [audiovisual reconciliation protocol](../../governance/source-policies/MANGA_ANIME_AUDIOVISUAL_RECONCILIATION_PROTOCOL.md). Keep a load-bearing observation unresolved while its required channel is unavailable. Advisory formal questions can remain open with their effect bounded.

Every material assertion receives a stable evidence or claim reference. Mark its status as depicted observation, attributed account, supported inference, hypothesis or open question. When the particulars conflict, test edition/clock, Japanese wording, attribution and perspective before treating a discrepancy as a story inconsistency. A later explanation updates the current claim record and leaves the earlier freeze recoverable.

## Season 1 architecture review amendments (`v1.1`, post-`BW-E13`)

Season 1 (`BW-E01`–`BW-E13`) exposed five recurring verification requirements now standardized for Season 2 (`BW-E14`–`BW-E25`):

1. **Sub-second motion, collision, chirality, and 2D-parallax arbitration:** Whenever a load-bearing claim depends on ball proximity/ricochet, lip-sync, club selection, anatomical chirality, or physical contact geometry (e.g., `BW-E01` boxcar clearance, `BW-E07` Rose's right prosthesis, `BW-E11` YB #3 non-collision, `BW-E13` `7H` overhanging-lip rollback and `01:31.33` 2D-parallax cheek-kiss trap), escalate to targeted **`4`–`12 fps` high-rate bursts plus `1080p` coordinate verification** rather than relying on `4 s` bundle frames or `~1 fps` summaries.
2. **Japanese audio, pronoun census, channel taxonomy, and uncaptioned speech:** Because Jimaku SRT systematically flattens `あたし`/`わたし`/`わたしら` under uniform kanji `私`, misapplies or omits `＜＞`/`📱` markers, and leaves key background audio uncaptioned (`BW-E12` BG Aoi pronoun, `BW-E13` `Match 16` TV PA and live Amane–Ichina argument), every episode transaction requires **100% continuous spoken Japanese audio inspection + targeted lossless `48 kHz` stereo WAV verification**, a **complete episode-wide first-person pronoun census**, explicit separation of the **three-tier acoustic/lip-sync taxonomy** (dry open-mouth aloud / clenched-teeth or hybrid power-reverb / quiet internal), and verification of `📱`/`⚟` POV flips and uncaptioned background speech.
3. **Strict preview, metadata, and shared-sheet quarantine:** Programmatically mask non-ASCII metadata before writing each pre-exposure freeze; strip live or orphaned `次回予告` cues; generate cropped safe contact sheets whenever preview frames spill onto a narrative contact sheet (`BW-E12` `CS030`); and verify closing slates cautiously for season teasers.
4. **Golf-rules and studio continuity-anomaly separation:** Distinguish explicitly between diegetic rules/outcomes, uncalled novice errors, and verified production/script continuity or arithmetic errors (e.g., `BW-E13` Kōran `14H`/`5&3` Rule 3.2 math error and Raiō `7H` Rule 22.3 odd/even tee-order violation).
5. **Season 2 decode and `BW-E23` unreviewed-transcript protocol:** Probe `-hwaccel cuda` first on Season 2 Moozzi2 HEVC 10-bit witnesses (logging any fallback explicitly before CPU decode). At `BW-E23` (`S02E10`), use the unreviewed Japanese machine transcript strictly to locate passages, verify all material wording and attribution through lossless `48 kHz` Japanese audio listening, and keep claims requiring independent text strictly `OPEN`.
