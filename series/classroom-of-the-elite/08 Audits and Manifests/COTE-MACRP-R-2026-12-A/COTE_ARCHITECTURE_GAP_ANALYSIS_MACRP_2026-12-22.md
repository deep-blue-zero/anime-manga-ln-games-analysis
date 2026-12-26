---
title: COTE architecture gap analysis against the global MACRP protocol
series: Classroom of the Elite
artifact_type: architecture_gap_analysis
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
source_boundary: Y3V04
created_at: '2026-12-22'
---

# COTE architecture gap analysis against the global MACRP protocol

## 1. Result

COTE's evidence, boundary and abstention rules are strong, and several exceed the generic method. The gaps are in what sits on top of them: no stable character IDs, no model format, no scoring record, no independent model test, and no rule for carrying a new volume into portraits and models. The proposed amendment, `COTE_MACRP_INTEGRATION_AND_RECONSTRUCTION_CONTRACT_V1.md`, covers those points only. No frozen file needs to change.

| Topic | Verdict | Remedy (contract section) |
|---|---|---|
| A1 Responsibility and workstream mapping | PARTIAL | Map to existing homes; add a run directory (2, 11) |
| A2 Stable IDs | GAP | `COTE_CHAR_<TOKEN>` with a starter table (3) |
| A2 Boundary-versioned retrieval | PARTIAL | Two dates per item and an `AS_OF` rule (4) |
| A3 Machine-facing model contract | GAP | One file per character with YAML blocks (6) |
| A4 Prediction freeze and scoring | PARTIAL | Register format, six scores, cause codes (7) |
| A5 Independent validation | PARTIAL for monographs, GAP for models | Two reviews, tests A–G, boundary probe (8) |
| A6 Rolling maintenance | PARTIAL | Five-way triage per character (9) |
| A7 Ethical and epistemic controls | PARTIAL | Carry existing controls into models; add three rules (10) |

Paths below are relative to `series/classroom-of-the-elite/` unless they begin with `governance/` or `characters/`. "Monograph amendment" means `COTE_CHARACTER_MONOGRAPH_ARCHITECTURE_V1.md`; "Y2 protocol" means `COTE_BEHAVIORAL_RECONSTRUCTION_PROTOCOL_THROUGH_Y2.md`; both are in `00 Frameworks and Methods/`.

## 2. Findings by topic

### A1. Responsibilities and workstreams — PARTIAL

**What works.** The seventeen ledger homes listed in `COTE_Y3_CORPUS_MAP_THROUGH_Y3V04.md` cover ten of MACRP's twelve workstreams. The base architecture's primary-home rule (Sections X and XI) already prevents parallel authorities, and its claim ledger (Section V.6) already houses reconciliation of changed claims.

**What is missing.**

- Humor and play (workstream 7) has no ledger owner. The base architecture treats humor inside specialist 15 with voice and genre.
- Adversarial evidence (workstream 12) has no owner. Ledgers record counterevidence, but nobody is assigned to search for it across a character.
- No home exists for the run-level records MACRP Section 13.2 requires: the run record, frozen independent findings, receipts, the occurrence register and probe digests.
- The occurrence register matters here. A Year 3 ledger, its predecessors, a volume reading and a specialist can all cite one scene, and nothing in COTE says it counts once.

**Remedy.** Map the workstreams, require each run to name an owner for humor, and house runs in `08 Audits and Manifests/<RUN_ID>/`. MACRP Section 13.2 prefers an existing audit home, and that directory now holds one file.

### A2. Identity and boundary retrieval — GAP and PARTIAL

**Identity.** The monograph amendment (Sections 3 and 5) requires a "stable identity" and a `<CHARACTER_ID>` in file names, but never defines either. Existing ledger names use short tokens that are ambiguous outside their context: `HORIKITA` could mean Suzune or Manabu, `SAKAYANAGI` Arisu or the chairman, and `AYANOKOJI` Kiyotaka or Atsuomi. `characters/registry/classroom-of-the-elite.jsonl` holds eight entities, each citing Year 2 evidence. Hiyori, Kushida, Hirata, Hashimoto and every adult have none. The contract therefore derives its tokens from the registry's own slugs and creates no registry identity.

**Retrieval.** Snapshots are well separated by boundary, and the base architecture (Section I.3) distinguishes four chronologies. Four weaknesses remain:

1. Each Year 3 ledger holds only its additions and links back for the rest. The Year 3 Volume 4 Ayanokōji Kiyotaka ledger, for example, is about 530 words including metadata. A reader who opens only the newest file gets a volume delta, not a current state.
2. At Year 1, only Ayanokōji Kiyotaka and Horikita Suzune have character ledgers. Everyone else must be retrieved from the Year 1 specialists and volume readings.
3. The Year 2 ledgers contain "Frozen Year-1 baseline" sections. They were written at Year 2 and could be mistaken for Year 1 evidence.
4. No rule covers a trait that was true early but disclosed late. A single `valid_from` / `valid_until` pair cannot express it, and an early-state query would then return later knowledge.

**Remedy.** Each model item records its story period and, separately, the latest source needed to support it. `AS_OF(B)` filters on both; `RETRO` returns later explanations under a label. Volume 0 keeps its place between Year 2 Volumes 8 and 9.

### A3. Model contract — GAP

The Y2 protocol defines scenario inputs and outputs (Sections 4, 9 and 16), and the monograph amendment asks for a compact operational profile (Section 4, item 11). Neither defines a stored per-character model, rule IDs, validity periods, counterevidence fields or a test record. The Y2 protocol's character guardrails (Section 10) are short cautions and describe themselves as not replacing profiles.

Precedents checked:

| Precedent | Reused | Not reused |
|---|---|---|
| `series/attack-on-titan/00 Frameworks and Methods/AOT_CHARACTER_MODEL_SCHEMA_V1.md` | Rule table fields, directed relationships, "would be wrong if" constraints | 22 prose sections, which are heavy for supporting characters |
| Williams model, *Genocidal Organ* | State table with "prohibited completion"; validation kept outside the frozen model | Prose-embedded rules |
| Chihiro Hashima model, *A Sister's All You Need* | Knowledge by audience and period | Local readiness label |
| MACRP Section 7.3 and generic method Section 10 | Mechanism fields and rule maturity | Nothing |

No existing schema carries the second date A2 needs, so the contract extends these fields rather than adopting one format whole.

### A4. Prospective prediction — PARTIAL

The design exists: base architecture Section XXV.10 and Y2 protocol Section 13. It has never run. The Year 3 Volume 1 delivery audit states that no timestamped predictions existed, and the Year 3 Volume 4 question tracker says no prediction result is admitted. The tracker's closing list names things to watch for; it makes no scorable forecast.

Missing are a register format, a required statement of what would contradict each prediction, exposure records, and a score for an invalid test. The current result classes also mix outcome with cause. `GENUINE_LATER_DEVELOPMENT` sits beside `HIT_CORE_BEHAVIOR`, so a contradicted prediction can be filed as development and never counted as a miss.

**Remedy.** Score first with the six requested labels, then assign a cause. The existing class names survive as cause codes. The entrypoint's existing instruction that the principal "retains the entering forecasts" should point to the new register.

**Timing.** The register must be committed before anyone reads Year 3 Volume 5. It does not depend on finished models: ledger claims, question states and Y2 protocol guardrails are sufficient bases.

### A5. Independent validation — PARTIAL and GAP

**Monographs.** The entrypoint already requires a portrait-only check and a separate source-fidelity check. The monograph amendment (Section 7) asks for review without requiring an independent reviewer. It also omits one of the fourteen responsibilities in initiation policy Section 5.5.1 as a named item: romantic and intimate psychology.

**Models.** No independent test exists. The Y2 protocol's 23 calibration cases were checked against COTE's own syntheses, and the closeout audit describes them as invented situations. All 23 passed, but they show internal consistency, not predictive skill.

**Abstention.** COTE is already ahead of the generic method here. Permission levels, the distinguishability test and voice permissions (Y2 protocol Section 12B) should be used as they stand. What is missing is the opposite check: positive controls that catch a model declining where the evidence is sufficient.

**Remedy.** Tests E and G for every changed subject, with sampling allowed for the rest, and a probe that asks an `AS_OF` question whose answer differs from the later state.

### A6. Rolling maintenance — PARTIAL

Ledger succession is adequate (Year 3 method Section VI). Monographs have a successor rule (monograph amendment Section 7) but no trigger threshold, and models have no rule. Nothing states what happens to a character a new volume barely touches. Without that, portraits and models would either all be reissued with each volume or drift out of date unnoticed.

**Remedy.** Triage each affected character as `NO_CHANGE`, `LEDGER_ONLY`, `MODEL_DELTA`, `PORTRAIT_REVISION` or `REASSESS`. The first two only advance a `reviewed_through` date in the index.

### A7. Ethical and epistemic controls — PARTIAL

The substance is strong:

- specialist 12 distinguishes explanation from justification, protection from ownership and dependency from love;
- the Year 3 method (Sections XIII and XIV) separates twelve fields of environmental authorship and ten dimensions of consent;
- base architecture Section XXV.7 denies that Ayanokōji Kiyotaka's model of another person is truth about that person.

Three things are missing. No governing document prohibits clinical diagnosis for the whole cast. The Year 1 Ayanokōji Kiyotaka specialist does so for him alone (`COTE_Y1_02_…`, Section 0.1), and the monograph amendment only prefers explanation to "unsupported diagnostic or typological labels". No rule limits intimate modeling of a largely adolescent cast, though initiation policy Section 5.5.1 does so for monographs. And nothing carries these controls into models, where strategic success could become evidence of sound judgment.

## 3. Ethics framework and the "Observer Map"

**The Observer Map is not in the repository.** It is a document the owner supplied to earlier sessions from outside. Six project records mention consulting it, all as navigation and never as governing authority:

- `series/gundam-universal-century/audits/UC_BOOTSTRAP_MANIFEST.md`
- `series/gundam-witch-from-mercury/audits/GWFM_BOOTSTRAP_MANIFEST.md`
- `series/maebashi-witches/V2 Analysis/07 Audits and Manifests/MAEBASHI_V2_BOOTSTRAP_MANIFEST.md`
- `series/makeine/audits/MAKEINE_BOOTSTRAP_MANIFEST.md`
- `studies/pactrih-ethical-topology/audits/ASSESSMENTS_REZERO_AND_MUSHOKU.md`, which calls it the "Owner-supplied Anime Repo Observer Map, §§1–5"
- `studies/pactrih-ethical-topology/audits/ASSESSMENTS_CARE_AND_AGENCY.md`

Several of these state that live repository governance supersedes the map's dated content.

*What was searched:* the whole working tree of the clone except `.git`, case-insensitively, for "observer map", "observer_map", "observer-map", "observermap" and "anime repo observer" in file contents, and for `*observer*` in file names. The file-name matches are unrelated character studies. Other branches and Google Drive were not searched.

**Ethics.** File names containing "ethic" or "moral" were searched outside `series/`, and "ethic" was searched in the contents of `governance/`. No general ethics framework governs series analysis. The one dedicated framework is PACTRIH (`governance/policies/PACTRIH_ETHICAL_ASSESSMENT_MAINTENANCE.md` and `studies/pactrih-ethical-topology/`). It belongs to a separate study, and its policy says a PACTRIH score is never evidence about a character anywhere in the repository. For COTE, the applicable ethical rules are the base architecture, the Year 3 method, initiation policy Section 5.5.1 and MACRP workstream 9.

## 4. Redundancies and incompatible assumptions

| Issue | Evidence | Resolution |
|---|---|---|
| Support classes read as epistemic statuses | `DEMONSTRATED` means a close analogue exists; MACRP's `DIRECT_OBSERVATION` means the source presents the thing | Keep both axes; crosswalk in contract Section 5 |
| Permission classes read as capability grades | `PORTABLE_BOUNDED` could look like a tier; MACRP Section 1.3 forbids self-grading | State that permission applies per scenario and is not a grade |
| No COTE code for `HYPOTHESIS` or `UNSUPPORTED` | Year 1 method claim codes | Add by name |
| No COTE rule-maturity status | Generic method Section 10; MACRP Section 7.3 | Adopt the generic three |
| Three overlapping lists for change versus revelation | Base architecture Sections IV.3 and XVII; Year 3 method Section V | Models use the Year 3 list, mapped to the generic change causes |
| Two result lists differ by one class | Y2 protocol adds `MISS_VOICE_REALIZATION` | Use the longer list |
| Letter collisions | Voice coverage A/B/C, evaluator tiers A–E, MACRP tests A–G, Y2 protocol Tests A–J, Reviewers A and B | Prefix the test names |
| Supersession | COTE ledgers use `current_lookup_supersedes` with `supersedes: []`; the generic method expects reciprocal supersession | First form across boundaries, second for corrections at one boundary |
| One file per subject and state (generic method Section 13) against one file per character | Convenience against isolation | One file, protected by dated items and the boundary probe |
| Reconstruction placed under "methods" (base architecture Section XXV.12) | That rule covers protocols, not models | New `06 Character Reconstruction/` |
| The Y2 protocol reads as a current model source | It is byte-locked in the Year 2 checksum list and calibrated at Y2SL | Models after Y2SL are marked uncalibrated |

**MACRP never admits a source.** MACRP Section 1.3 is explicit. Year 3 Volume 5 therefore needs its own admission as a sequential continuation, with its own authorization record, multi-agent reading and closed transaction. The entrypoint currently records `continuation_authorized: false` and `authorized_end: Y3V04`, so it must be updated first.

**MACRP baselines must be on `main`.** Section 2.1 excludes unintegrated branch work from the baseline. Year 3 Volume 5 material that has not merged can enter a run only as a named delta "that carries no authority". This affects sequencing; see Section 6.

**MACRP-R does not fill capture gaps.** Reopening early volumes to collect missing ordinary-life or voice evidence is MACRP-T work (Section 3.1). Under an R run those needs go to the follow-up queue.

## 5. What was deliberately not added

- No numeric scale, new claim register, new relationship ledger, validator or repository schema.
- No extension of the Y2 protocol's calibration.
- No standalone humor ledger; the evidence so far fits two existing homes.
- No restatement of MACRP's procedures, which apply directly.

## 6. Decisions for the coordinator

1. **Sequencing.** Recommended: take the MACRP baseline at current `main` (Year 3 Volume 4), freeze predictions, read Volume 5 as a sequential unit, and carry Volume 5 into the run as a declared unintegrated delta. Keep the affected monographs and models `draft_noncurrent` until the Volume 5 transaction merges. The alternative is to wait for that merge and refreeze, which is cleaner but depends on the CI agent or the owner.
2. **Adoption edits.** The entrypoint must point `project_initialization.synthesis_architecture` to the new contract, which incorporates both earlier documents, and must record the Volume 5 authorization.
3. **Token form.** Family name plus given name is recommended over the existing short ledger tokens because three families collide.
4. **Observer Map.** Ask the owner for the document if its content is meant to bind. Otherwise record it as unavailable and governed by live repository policy.

**Hashes of the incorporated documents**, computed from the clone's working files. Confirm them against the Git blobs, since line-ending conversion would change them:

| Document | SHA-256 |
|---|---|
| Base architecture v1.1 | `9fc0acd1b11d03a590e40db1a1d8d6a90f738787894b081d7dfc0f3a711347e0` (matches the value recorded in the monograph amendment) |
| Monograph amendment v1.0 | `70ccdc2a0b4733b1e0201e556387850ada10a026025d8312e370816845516881` |
| Y2 protocol v1.4 | `e6f5d5b40f7de797b2a73e566080a4c56b48c54c8d4291a297dfb81ba8130a4f` (matches the Year 2 checksum list) |
