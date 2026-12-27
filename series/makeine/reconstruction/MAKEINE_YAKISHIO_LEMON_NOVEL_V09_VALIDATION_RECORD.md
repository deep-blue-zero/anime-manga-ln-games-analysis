---
title: "Makeine — Yakishio Lemon (焼塩 檸檬) Novel V09 Character Reconstruction Validation Record"
artifact_id: MAKEINE_YAKISHIO_LEMON_NOVEL_V09_VALIDATION_RECORD
artifact_type: character_reconstruction_validation
series: makeine
subject: Yakishio Lemon
curated_subject_id: MK-SUBJ-YAKISHIO-LEMON
continuity: NOVEL
boundary: BW_V09
modeled_state: "Yakishio Lemon@BW_V09"
version: "1.0"
status: superseded
supersedes: []
superseded_by: [series/makeine/reconstruction/MAKEINE_YAKISHIO_LEMON_NOVEL_V09_VALIDATION_RECORD_V2.md]
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
authority_generation: MAKEINE-NOVEL-RUN-01
run_id: MK-NOVEL-RUN-01
basis_commit: "da7a1ca4c7b33f86ad7f17d12f3e1682c5f3c046"
frozen_reading_boundary_commit: "5da7b99d73862ca2bdaf82f9c06e22737b75cc45"
initial_authoring_basis_commit: "1de4b15ad71ffdde2674a695a10cfcb80bbcdad3"
validation_remediation_commit: "6390201e40fa2dc71fe993e927291a5133c78690"
downstream_evidence_basis_commit: "da7a1ca4c7b33f86ad7f17d12f3e1682c5f3c046"
source_boundary: "MAKEINE_SOURCE_COLLECTION_01 — admitted Japanese novel prose V01–V09, V08.5, SSS, BW_V07, BW_V08, BW_V08_5, BW_ARTWORKS, BW_V09 (16 sequential units; 26 held packages reconciled); Manga EXCLUDED; Official Anime Guide WITHHELD; Anime/PF lane EXCLUDED"
canonical_home: series/makeine/reconstruction/MAKEINE_YAKISHIO_LEMON_NOVEL_V09_VALIDATION_RECORD.md
created: 2026-12-03
last_updated: 2026-12-04
recommended_reasoning_class: DEEP_SYNTHESIS
---

# Makeine — Yakishio Lemon (`焼塩 檸檬`) Novel V09 Character Reconstruction Validation Record

> **Bounded Audit Summary (`MK-NOVEL-RUN-01` · `Yakishio Lemon@BW_V09`):**
> - **Audited Target Model:** [MAKEINE_YAKISHIO_LEMON_NOVEL_V09_RECONSTRUCTION_MODEL.md](MAKEINE_YAKISHIO_LEMON_NOVEL_V09_RECONSTRUCTION_MODEL.md) (`version: 1.0`, `basis_commit: da7a1ca4c7b33f86ad7f17d12f3e1682c5f3c046`, `frozen_reading_boundary_commit: 5da7b99d73862ca2bdaf82f9c06e22737b75cc45`, provenance-reconciled `REV-PROV-01`)
> - **Validator:** `Independent Character Reconstruction Validator (Batch A, read-only)`
> - **Rules Audited:** `10 / 10` (`9` `CANDIDATE_POLICY`, `1` `OBSERVED`, **`0` `PROMOTED_POLICY`**)
> - **Test Battery (`T1`–`T7`):** `7 / 7` executed — Initial: `6 SUPPORTED`, `1 PARTLY_SUPPORTED` (`T7`), `0 CONTRADICTED`, `0 NO_DIAGNOSTIC_OPPORTUNITY`, `0 CONFOUNDED`, `0 UNRESOLVED`; Post-Revision: **`7 SUPPORTED`**, **`0 PARTLY_SUPPORTED`**, **`0 CONTRADICTED`**, **`0 NO_DIAGNOSTIC_OPPORTUNITY`**, **`0 CONFOUNDED`**, **`0 UNRESOLVED`**
> - **Findings Resolution:** `0` Blocking Findings; `2 / 2` Minor Findings verified **RESOLVED**; **`0` residual blocking issues**
> - **Final Bounded Audit Verdict:** **`PASS_WITH_BOUND`**

---

## 1. Validation Contract, Exposure Declaration & Synthetic-Output Firewall

### 1.1 Binding Validation Contract

| Contract Dimension | Verified Binding Value |
| :--- | :--- |
| **Subject & Curated ID** | Yakishio Lemon (`焼塩 檸檬`) · `MK-SUBJ-YAKISHIO-LEMON` |
| **Modeled State** | `Yakishio Lemon@BW_V09` (Year-2 late July 2021 pre-Inter-High Nationals freeze; `BW_V09` contains zero Lemon appearances or mentions, so her live state holds invariant from `V09 [s040:p0030, p0089]`) |
| **Target Model Audited** | [MAKEINE_YAKISHIO_LEMON_NOVEL_V09_RECONSTRUCTION_MODEL.md](MAKEINE_YAKISHIO_LEMON_NOVEL_V09_RECONSTRUCTION_MODEL.md) |
| **Companion Literary Monograph Cross-Checked** | [MAKEINE_YAKISHIO_LEMON_NOVEL_V09_CHARACTER_MONOGRAPH.md](../characters/yakishio-lemon/MAKEINE_YAKISHIO_LEMON_NOVEL_V09_CHARACTER_MONOGRAPH.md) |
| **Governing Specifications** | [MAKEINE_CHARACTER_RECONSTRUCTION_SPEC.md](../framework/MAKEINE_CHARACTER_RECONSTRUCTION_SPEC.md) · [GENERIC_CHARACTER_RECONSTRUCTION_METHOD.md](../../../governance/analytical-methods/GENERIC_CHARACTER_RECONSTRUCTION_METHOD.md) |
| **Independent Validator Role** | `Independent Character Reconstruction Validator (Batch A, read-only)` — strictly read-only inspection with zero direct file modification |
| **Immutable Evidence Basis** | Reproducible downstream evidence basis `da7a1ca4c7b33f86ad7f17d12f3e1682c5f3c046` (reproducing all finalized cumulative ledgers, monographs, domain syntheses, and deep readings verbatim; upstream tree identical to `2074c782433c0ba4bf46fa85143fb4468d095e3a`); frozen sequential reading boundary `5da7b99d73862ca2bdaf82f9c06e22737b75cc45` (`16 / 16` immutable readings sealed by `completed-run-publication.json`, byte-identical at `da7a1ca4`); initial authoring baseline `1de4b15ad71ffdde2674a695a10cfcb80bbcdad3`; validation-remediation baseline `6390201e40fa2dc71fe993e927291a5133c78690`. |
| **Admitted Inspection Lanes** | `JAPANESE_PROSE_PRIMARY` (primary behavioral, psychological, and written-voice authority); `IN_VOLUME_STILL_IMAGE_PARATEXT` (strictly segregated visual plates and `SSS s041` paratext card) |
| **Excluded Sources & Lanes** | Anime episodes and audiovisual voice/movement performance (`PF` lane wholly excluded); withheld Official Anime Guide; manga adaptation; audio dramas; post-`V09`/`BW_V09` releases |

### 1.2 Honest Prior-Exposure Declaration (`RETROSPECTIVE` Ceiling)

All `16 / 16` admitted Japanese novel units (`V01` through `BW_V09`) were already read, audited, and frozen inside `MK-NOVEL-RUN-01` before this validation pass began. Under [MAKEINE_CHARACTER_RECONSTRUCTION_SPEC.md](../framework/MAKEINE_CHARACTER_RECONSTRUCTION_SPEC.md) §6 and [GENERIC_CHARACTER_RECONSTRUCTION_METHOD.md](../../../governance/analytical-methods/GENERIC_CHARACTER_RECONSTRUCTION_METHOD.md) §§14–15:

1. **Retrospective Classification of `T1`:** Diagnostic-scene fit test `T1` is strictly classified **`RETROSPECTIVE`** and is never represented as a blind prospective prediction.
2. **Adversarial Classification of `T2`–`T7`:** Perturbation, ordinary-life control, interlocutor-substitution, decoy-rejection, negative-control/abstention, and dual-axis Japanese written-voice falsification tests (`T2`–`T7`) are strictly classified **`ADVERSARIAL`**.
3. **Zero Pre-Promoted Rules (`0 / 10` `PROMOTED_POLICY`):** Because no held-out `V10`+ material has been frozen prior to exposure, **zero rules (`0 / 10`) earn `PROMOTED_POLICY` status** in this audit. Rules surviving full retrospective and adversarial scrutiny retain `CANDIDATE_POLICY` (with qualitative `HIGH` or `MODERATE` retrospective support recorded explicitly) or `OBSERVED` status pending a future pre-registered prospective freeze.
4. **Qualitative Enums Only (Zero Numeric Statistics, Zero Capability Tiers):** Every test outcome uses strictly one of `SUPPORTED` | `PARTLY_SUPPORTED` | `CONTRADICTED` | `NO_DIAGNOSTIC_OPPORTUNITY` | `CONFOUNDED` | `UNRESOLVED`. Every rule and subject verdict uses strictly one of `PASS` | `PASS_WITH_BOUND` | `NEEDS_TARGETED_SOURCE_REVIEW` | `INSUFFICIENT_EVIDENCE`. This validation record contains zero percent signs, zero numeric accuracy scores, and zero global capability tiers, dimension grades, or scenario-readiness grades (which belong exclusively to the designated reconstruction evaluator).

### 1.3 Synthetic-Output Firewall & `Written ≠ Performed` Medium Boundary

- **Strict Synthetic-Output Firewall (`do_not_use_as_literary_evidence: true`):** Every prompt, counterfactual perturbation, stereotype baseline, and fluent Japanese voice decoy inside tests `T2`–`T7` is explicitly marked **`[SYNTHETIC TEST ARTIFACT — NOT LITERARY EVIDENCE]`** and is permanently quarantined from literary evidence about Yakishio Lemon. Synthetic test material may never flow backward into the five cumulative ledgers or companion monograph.
- **`Written ≠ Performed` Exclusion (`PF` Lane Absent):** All linguistic evaluation in this record tests **Japanese written prose dialogue, orthographic conventions, self-reference, address selection, cadence, and authored club verse** strictly from `V01`–`BW_V09`. Vocal pitch, timbre, breathiness, speaking tempo, pause timing, and voice-actor delivery (`PF`) cannot be inferred from prose punctuation and remain wholly outside this boundary (`LIM-GAP-08`).

### 1.4 Directly Inspected Corpus Scope & Off-List Cross-Checks

During the read-only audit, the `Independent Character Reconstruction Validator (Batch A, read-only)` inspected the complete target reconstruction model byte-for-byte, cross-checked the companion Yakishio Lemon character monograph for upstream drift inheritance, verified all five frozen cumulative ledgers (`MAKEINE_CHARACTER_STATE_LEDGER.md`, `MAKEINE_RELATIONSHIP_LEDGER.md`, `MAKEINE_NARRATIVE_AND_LANGUAGE_LEDGER.md` `MK-NL-0001`–`0149`, `MAKEINE_CLAIM_AND_DISCLOSURE_LEDGER.md` `MK-CL-000001`–`000167`, and `MAKEINE_EVIDENCE_LOCATOR_INDEX.md` `MK-EV-000021`–`000293`), and executed off-list primary deep-reading cross-checks across `V01`–`BW_V09` — specifically verifying `V06` (`[s021:p0661]`, `[s024:p0543]`–`p0640`, `[s033:p0088]`), `SSS` (`s033`, `s041`, `s084`), `V08` (`[s015:p0005]`–`p0027`, `[s040:p0130, p0282]`), `V08_5` (`[s011:p0390]`–`p0399`, `[s013:p0030]`–`p0055`, `[s023:p0086]`–`p0158`, `[s034:p0410, p0559]`, `[s036:p0037]`–`p0134`, `[s049:p0008]`–`p0022`), `V09` (`[s025:p0159]`, `[s027:p0119]`–`p0123`, `[s029:p0008]`, `[s040:p0030, p0089]`), and `BW_V09` (`0` Lemon appearances confirmed).

---

## 2. Schema, Hygiene & Anti-Failure-Mode Audit

### 2.1 Metadata, Hygiene & Specification Compliance Table

| Audit Check | Status | Verified Detail |
| :--- | :--- | :--- |
| **YAML Front Matter & Basis-Commit Provenance** | **`PASS`** *(Pass 3 `REV-PROV-01`; initial Pass 1/2 revised from syntax-only `PASS`)* | `status: canonical`, `do_not_use_as_literary_evidence: true`, `do_not_use_as_current_authority: false`, `run_id: MK-NOVEL-RUN-01`, `supersedes: []`, `superseded_by: []`, `inspection_lanes: ["JAPANESE_PROSE_PRIMARY", "IN_VOLUME_STILL_IMAGE_PARATEXT"]`. Initial Pass 1/2 verified syntax against `5da7b99d73862ca2bdaf82f9c06e22737b75cc45` without catching that `5da7b99d73862ca2bdaf82f9c06e22737b75cc45` omitted downstream monographs/syntheses and post-`5da7b99d` ledger/monograph remediations (flagged in PR #777). Pass 3 **`REV-PROV-01`** separated `frozen_reading_boundary_commit: "5da7b99d73862ca2bdaf82f9c06e22737b75cc45"`, `initial_authoring_basis_commit: "1de4b15ad71ffdde2674a695a10cfcb80bbcdad3"`, `validation_remediation_commit: "6390201e40fa2dc71fe993e927291a5133c78690"`, and reproducible `basis_commit` / `downstream_evidence_basis_commit: "da7a1ca4c7b33f86ad7f17d12f3e1682c5f3c046"` (`41 / 41` upstream cited paths verified present and byte-identical via `git ls-tree`). |
| **Rule Maturity Hygiene (`0` Pre-Promoted)** | `PASS` | `0` `PROMOTED_POLICY`; `9` `CANDIDATE_POLICY` (`POL-LEM-01`–`08`, `POL-LEM-10`) and `1` `OBSERVED` (`POL-LEM-09`). |
| **Canonical Orthography (`放虎原ひばり`)** | `PASS` | Strictly canonical kana `放虎原ひばり` throughout the model (`0` forbidden kanji variants). |
| **Zero Percent Signs & Zero Capability Grades** | `PASS` | `0` percent signs across the entire model (verified across Pass 1/2 and Pass 3 `REV-PROV-01`); `0` global capability tiers, dimension grades, or scenario-readiness grades assigned (§11 explicit coverage-only header). |
| **Zero Markdown Line-Number Citations** | `PASS` | `0` raw markdown line-number citations; all evidence routes through stable `[sNNN:pPPPP]` locators and `MK-EV-*` / `MK-CL-*` / `MK-NL-*` / `MK-REL-*` IDs. |
| **Publication-Safety & Boundary Leak Check** | `PASS` | `0` local filesystem paths, raw archive/image filenames, tool names, script names, or post-`BW_V09` / anime / manga / withheld Official Anime Guide leaks; `SSS s041` paratext-only stats (`8月1日`, `163cm / 50kg`, `路面電車と競争`, `みたらし団子（甘くないやつ）`) cleanly quarantined from diegetic prose; `BW_V09` zero Lemon appearances verified against `MAKEINE_BW_V09_DEEP_READING.md`. |
| **Evaluator Crosswalk & Scenario Coverage** | `PASS` | All `12 / 12` evaluator dimensions (§11.1) and all `6 / 6` scenario types (§11.2, including explicit `D3` Scenario Contract) mapped descriptively without grading. |

### 2.2 Ten-Failure-Mode Audit ([GENERIC_CHARACTER_RECONSTRUCTION_METHOD.md](../../../governance/analytical-methods/GENERIC_CHARACTER_RECONSTRUCTION_METHOD.md) Part VII)

| # | Prohibited Failure Mode | Audit Result | Model-Specific Verification Evidence |
| :--- | :--- | :--- | :--- |
| **1** | **Catchphrase overfitting** | `PASS` | §8.1 enforces Decision Fidelity prior to Surface Fidelity; §8.2 & §8.4 Trap #4 verify that colloquial slang (`エモい`, `～じゃん`, `そーゆーとこ`) evaporates completely during raw emotional breakthroughs (`V02 [s035:p0217]`–`p0382`, `V06 [s037:p0018]`, `V08_5 [s036:p0050]`, `V09 [s040:p0030]`). |
| **2** | **Invented interiority** | `PASS` | §1.2 strictly segregates Lemon's `7` direct `NI` focalized windows (`V02 s034`/`s035`, `V06 s024`, `SSS s016`/`s018`, `V08_5 s013`/`s023`) from external Kazuhiko/observer focalization; `LIM-GAP-01` explicitly blocks inventing private thoughts across `V07`–`BW_V09` climaxes. |
| **3** | **State collapse** | `PASS` | §3.2–§3.3 and `POL-LEM-02` cleanly separate pre-`V06` `S1`–`S2` zero-sum withdrawal (`願わない`, `帰宅部` exit) from post-`V06` `S3`–`S5` (`@BW_V09`) athletic sovereignty (`valid_from: V06 [s037:p0018]`), preventing stale crisis states from leaking into late Year Two. |
| **4** | **Later-knowledge leakage** | `PASS` | §3.2 tags pre-`V01` disclosures (7th-grade 1500m record/senior departure, Momozono captaincy, April 2020 Lake Hamana bike ban) strictly as `REVEALED_NOT_NEW`; §3.3 maintains explicit ignorance bounds (e.g., unaware of Chihaya's `V09` `ぬるま湯` scheme and Komari's Tokyo plan). |
| **5** | **Globalized relationship behavior** | `PASS` | §6 establishes strictly asymmetric `A → B ≠ B → A` conditioning across `11` named interlocutors/groups (e.g., `ぬっくん` vs. bare `光希` post-`V02` academic pride vs. `倉ちゃん` + respectful `ます` vs. warm domestic `ママ`/`パパ`/`おばあちゃん`/`ナギ`). |
| **6** | **Synthetic output treated as evidence** | `PASS` | Front matter carries `do_not_use_as_literary_evidence: true`; top-of-document Firewall explicitly prohibits backward citation of generated scenes or predictions into ledgers or monographs. |
| **7** | **Absence read as negative evidence** | `PASS` | §10 cleanly separates `6` opportunity-backed limitations (`LIM-EB-01`–`06`) from `8` untested `EVIDENCE GAP` entries (`LIM-GAP-01`–`08`), refusing to treat unshown domains (father, Track coach, Yuuko's closet box, direct confession) as negative proof. |
| **8** | **Crisis-heavy sampling** | `PASS` | §7.1 provides a rich Ordinary-Life Control Sample (6 AM runs, Black Thunder parfait, OS-1, Matterhorn Mont Blanc, 5 AM stag-beetle hunts, picture diaries, `2-E` daily routines, post-jog showers & citrus `置きシャンプー`, laundry with Nagi). |
| **9** | **Translation as voice authority** | `PASS` | §8 grounds every register cell, orthographic form (`そーゆーとこ`, `あたし` vs. exact `3` `私` loci), and trap exclusively in verified Japanese primary prose (`V01`–`BW_V09`). |
| **10** | **Role mistaken for personality** | `PASS` | §7.5 & `POL-LEM-02`/`09` cleanly separate Lemon's elite-athlete institutional persona (`BW_V08_5 [s002:p0154]`, `V08` Nationals discipline) from her private transition dread (`子供でいたいな` `V08_5 [s036:p0050]`) and warm club camaraderie. |

---

## 3. Rule-by-Rule Fidelity Audit Table (`10 / 10` Rules)

> **Rule Maturity Summary:** `10 / 10` rules audited — **`9` `CANDIDATE_POLICY`** (`7` `HIGH` retrospective support, `2` `MODERATE` retrospective support: `POL-LEM-06`, `POL-LEM-08`), **`1` `OBSERVED`** (`POL-LEM-09`, `MODERATE` retrospective support, strictly capped at `D0`–`D1`), and **`0` `PROMOTED_POLICY`**.
> **Per-Rule Disposition Totals (Initial & Post-Revision):** `7` `PASS`, `3` `PASS_WITH_BOUND` (`POL-LEM-06`, `POL-LEM-07`, `POL-LEM-09`), `0` `NEEDS_TARGETED_SOURCE_REVIEW`, `0` `INSUFFICIENT_EVIDENCE`.

| Rule ID & Title | Post-Audit Maturity Status | Source Anchors Verified | Falsifiability & Exclusion Check | Retrospective Support | Initial Disposition | Post-Revision Disposition | Audit Rationale |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **`POL-LEM-01`** — Somatic Discharge & Cheerful Masking of Private Grief in Group Settings | `CANDIDATE_POLICY` *(retained)* | All `4` anchors verified verbatim: `V01 [s027:p0042]` (`DS`/`DB`), `V01 [s030:p0089]` (`DS`), `V02 [s034:p0012]` (`RB`), `V03 [s026:p0113]` (properly tagged `RB` for Anna's line); `MK-EV-000015`, `000016`, `000048`, `000049`. | Excludes airing private heartbreak to derail a group outing or seeking sympathy via performative tears; preserves quiet-confidant override (`V02 s031`, `V06 s024`) and planetarium-slip exception (`V02 s028`). | `HIGH` *(retrospective)* | `PASS` | `PASS` | Cleanly refutes "carefree quick-recoverer" misreads via Konuki's 9 PM track witness and Grandmother's `笑顔を貼りつけた人形`. |
| **`POL-LEM-02`** — Post-`V06` Full-Effort Athletic Sovereignty (`全力でわがまま`) | `CANDIDATE_POLICY` *(retained)* | All `6` anchors verified verbatim: `V06 [s037:p0012]`–`p0030`, `V07 [s015:p0124]`, `V08 [s029:p0112]`, `V08 [s037:p0032, p0037]`, `V08_5 [s049:p0008]`, `BW_V08_5 [s002:p0154]`; `MK-EV-000171`, `000203`, `000238`, `000242`, `000267`, `000271`. | Excludes post-`V06` voluntary self-handicapping or quitting Track Club out of unprompted guilt; cleanly separates `valid_from: V06 [s037:p0018]` from pre-`V06` `S1`–`S2` inverse. | `HIGH` *(retrospective)* | `PASS` | `PASS` | Sharp temporal boundary preventing pre-`V06` exit behavior from leaking into `Yakishio Lemon@BW_V09`. |
| **`POL-LEM-03`** — Immediate Embodied Protection of Cornered or Physically Distressed Peers | `CANDIDATE_POLICY` *(retained)* | All `4` anchors verified verbatim: `V03 [s036:p0730]`–`p0756`, `V05 [s001:p2410]`–`p2426`, `V08 [s015:p0005]`–`p0020`, `V08_5 [s023:p0103]`–`p0158`; `MK-EV-000084`, `000131`, `000232`, `000258`. | Excludes passive bystander hesitation when Komari, Nagi, or a distressed peer is cornered or collapsing; delineates verbal-counsel shift (`V01 s034`, `V04 s022`) and formal-authority boundary. | `HIGH` *(retrospective)* | `PASS` | `PASS` | Differentiates caring physical triage (`V03`, `V08_5 s023`) from boundary-blind roughhousing. |
| **`POL-LEM-04`** — Proud Self-Reliance & Mitsuki-Exclusion Under Academic Eligibility Threat | `CANDIDATE_POLICY` *(retained)* | All `3` multi-unit anchors verified verbatim: `V04 [s014:p0158]`–`p0173`, `V05 [s001:p0455, p1511]`, `V08_5 [s011:p0124]`–`p0399` & `[s013:p0010]`–`p0058`; `MK-EV-000094`, `000126`, `000253`. | Excludes post-`V02` Lemon proactively begging Mitsuki for academic tutoring; accurately captures the warm exception when Komari independently brings Mitsuki's preemptive kit (`V08_5 [s013:p0030]`–`p0055`). | `HIGH` *(retrospective)* | `PASS` | `PASS` | Distinguishes dignified post-closure pride from lingering romantic bitterness. |
| **`POL-LEM-05`** — Ethical Non-Sabotage & Peer-Restraint Check in Romantic Fields | `CANDIDATE_POLICY` *(retained)* | All `4` anchors verified verbatim: `V02 [s031:p0655]`–`p0663`, `V02 [s035:p0235, p0264]`, `V08_5 [s036:p0119]`, `V08_5 [s049:p0010]`; `MK-EV-000048`, `000050`, `000263`, `000267`. | Excludes spreading rumors, sabotaging rivals' outings, or attempting to break up Mitsuki–Chihaya; honestly notes her fleeting `V02 [s031:p0655]` intrusive wish and immediate self-condemnation (`あたし、悪い子だ`). | `HIGH` *(retrospective)* | `PASS` | `PASS` | Preserves `H1` vs. `H2` fair-play rivalry cleanly without overclaiming settled romantic intent. |
| **`POL-LEM-06`** — Calculated Low-Pressure Staging for 1-on-1 Time With Kazuhiko (`H1` vs. `H2` Preserved) | `CANDIDATE_POLICY` *(retained)* | All `6` anchors verified verbatim: `V06 [s015:p0041]`–`p0374` & `[s035:p0102]`, `V08 [s040:p0130]`, `V08_5 [s034:p0410]`–`[s036:p0134]` & `[s049:p0021]`–`p0022` (toothbrush smoking gun), `V09 [s040:p0030]`; `MK-EV-000154`, `000155`, `000171`, `000244`, `000263`, `000267`, `000284`; `MK-NL-0132`. | Excludes blunt public demands for exclusive commitment AND claiming she is incapable of premeditation; keeps routine visits uncalculated (`V07`–`V09` showers) and preserves `H1`/`H2` `OPEN` parity cleanly. | `MODERATE` *(retrospective; `H1`/`H2` explicitly `OPEN`)* | `PASS_WITH_BOUND` | `PASS_WITH_BOUND` | High evidentiary craft; appropriately holds `MODERATE` confidence due to zero direct `NI` across `V07`–`V09` (`LIM-GAP-01`). |
| **`POL-LEM-07`** — Acute Freeze, Verbal Fracture, or Flight Under Unscripted Romantic / Modesty Exposure | `CANDIDATE_POLICY` *(retained)* | All `3` anchors verified verbatim: `V01 [s020:p0060]`–`p0075`, `V02 [s028:p0162]`–`p0186`, `V08_5 [s034:p0559]` + plate `s035`; `MK-EV-000008`, `000043`, `000263`. | Excludes Riko-style cool ironic deflection during genuine unscripted modesty exposure; sharply carves out routine athletic/domestic ease (`V08 s015` towel scene, showers) and premeditated romantic dares (`V06`, `V08_5 s036`). | `MODERATE`–`HIGH` *(retrospective; `D0`–`D1`, single Year-2 anchor)* | `PASS_WITH_BOUND` | `PASS_WITH_BOUND` | Valid and cleanly scoped to `D0`–`D1`. Post-revision explicitly records the Developmental Bound inside §5 (`2` Mitsuki-era `S1` anchors vs. `1` Year-2 Kazuhiko-era anchor `V08_5 [s034:p0559]`), preserving its strict `D0`–`D1` generalization cap. |
| **`POL-LEM-08`** — Crisp Horizontal Truth-Telling When a Peer Risks Repeating Her Own Past Regret | `CANDIDATE_POLICY` *(retained)* | All `4` anchors verified verbatim: `V01 [s034:p0216]`–`p0222`, `V04 [s022:p0140]`–`p0142`, `V05 [s001:p2591]`, `V08_5 [s049:p0010]`; `MK-EV-000021`, `000100`, `000131`, `000267`; `MK-NL-0132`. | Excludes extended judgmental moralizing lectures AND staying completely silent when a friend visibly stalls in a quiet 1-on-1 opening; distinguishes Lemon's spoken warning from Niina's swallowed internal thought (`V08_5 [s016:p0044]`–`p0045`). | `MODERATE` *(retrospective)* | `PASS` | `PASS` | Well-verified across four volumes spanning both non-rival (`V01`, `V04`) and rival-adjacent (`V08_5`) contexts. |
| **`POL-LEM-09`** — Selective Disclosure of Premature-Adulthood Dread (`子供でいたいな`) | `OBSERVED` *(retained — single direct episode)* | Primary `V08_5 [s036:p0037, p0050]` plus contrasting `BW_V08_5 [s002:p0154]` and `V09 [s029:p0008]` verified verbatim; `MK-EV-000263`, `000271`, `000282`; `MK-PRED-0041`. | Excludes boasting excitedly about leaving Tsuwabuki early for ekiden or venting career panic to Track juniors/Koikawa; explicitly marks Yuuko/Komari/Chihaya disclosure as untested (`EVIDENCE GAP`). | `MODERATE` *(retrospective; single direct episode)* | `PASS_WITH_BOUND` | `PASS_WITH_BOUND` | Properly typed `OBSERVED` and strictly capped at `D0`–`D1`. |
| **`POL-LEM-10`** — Artless Directness in Low-Stakes Digital Intrigue & Precision Domestic Tasks | `CANDIDATE_POLICY` *(retained)* | All `4` anchors verified verbatim: `V01 [s030:p0413]`, `V05 [s002:p0772]`–`p0812`, `SSS s084`, `BW_V07 [s002:p0122]`–`p0148`; `MK-EV-000016`, `000133`, `000196`, `000228`. | Excludes Chihaya-style covert digital espionage or effortless delicate pastry work; correctly contrasts low-stakes literalism against high-stakes interpersonal planning (`POL-LEM-06`) and outdoor/biomechanical skill (`SSS s090`, `V06`). | `HIGH` *(retrospective)* | `PASS` | `PASS` | Cleanly distinguishes domain-specific clumsiness/literalism from generic "dumb jock" caricature. |

---

## 4. Independent 7-Test Validation Battery (`T1`–`T7`)

### 4.1 Test Denominator & Qualitative Outcome Summary

| Audit Pass | Executed Denominator | `SUPPORTED` | `PARTLY_SUPPORTED` | `CONTRADICTED` | `NO_DIAGNOSTIC_OPPORTUNITY` | `CONFOUNDED` | `UNRESOLVED` |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Initial Independent Audit** | `7 / 7` | `6` | `1` (`T7`) | `0` | `0` | `0` | `0` |
| **Post-Revision Independent Re-Verification** | **`7 / 7`** | **`7`** | **`0`** | **`0`** | **`0`** | **`0`** | **`0`** |

### 4.2 Detailed Test Adjudications (`T1`–`T7`)

1. **`T1` — Retrospective Diagnostic-Scene Fit (`D0`, `RETROSPECTIVE`)**
   - **Initial Outcome:** `SUPPORTED` · **Post-Revision Outcome:** **`SUPPORTED`**
   - **Scene Tested:** `MK-LN-V08_5` Nagoya TV Tower + `巻末ＳＳ` (`[s034:p0410]`–`p0559`, `[s036:p0037]`–`p0134`, `[s047:p0051]`–`[s049:p0022]`) and `MK-LN-V09` (`[s027:p0119]`–`p0123`, `[s040:p0030]`–`p0089`): Lemon fabricates a forgotten toothbrush to get solo night time with Kazuhiko, crouches red-faced behind both hands when caught off-guard, confides ekiden recruiting & `子供でいたいな`, steps back citing Anna and Komari (`[s036:p0119]`), stares into his eyes saying `────浮気だよ`, skips fireworks for Inter-High prep while bluntly warning Anna (`あとになって慌てても知らないよ`), and whispers `──一緒の匂いだね` over her shampoo.
   - **Verification & Implication:** `POL-LEM-02`, `05`, `06`, `07`, `08`, and `09` reconstruct every single pivot coherently while honoring `LIM-GAP-01` (zero direct `NI` across `V07`–`V09`) and `MK-PRED-0039` / `0044` openness.

2. **`T2` — Ordinary-Life Control (`D1`, `ADVERSARIAL`)**
   - **Initial Outcome:** `SUPPORTED` · **Post-Revision Outcome:** **`SUPPORTED`**
   - **Probe `[SYNTHETIC TEST ARTIFACT — NOT LITERARY EVIDENCE]`:** Routine late-July Saturday morning — Lemon finishes her 6 AM jog, stops by the Nukumizu house to use her citrus `置きシャンプー` in the shower, grabs an OS-1 or Black Thunder snack, and jokes with Kazuhiko before heading to Track practice.
   - **Verification & Implication:** §7.1 and `POL-LEM-02`/`06`/`07` keep the scene breezy, uncalculated, and low-stakes: zero staged pretext, zero `V02`/`V06` angst, zero modesty panic during routine domestic comfort, and strict segregation of `SSS s041` paratext-only stats.

3. **`T3` — Interlocutor Substitution (`D1`–`D2`, `ADVERSARIAL`)**
   - **Initial Outcome:** `SUPPORTED` · **Post-Revision Outcome:** **`SUPPORTED`**
   - **Probe `[SYNTHETIC TEST ARTIFACT — NOT LITERARY EVIDENCE]`:** Identical trigger — someone offers unsolicited help reviewing a tough pre-exam math worksheet — swapped across **(a) Ayano Mitsuki**, **(b) Kurata Ritsuko**, and **(c) Komari Chika**.
   - **Verification & Implication:** §6 and `POL-LEM-04` separate all three interlocutors sharply: **(a) Mitsuki:** bare `光希`, proud post-`V02` dignity refuses asking him directly for study rescue (`V08_5 [s011:p0394]`–`p0399`); **(b) Kurata:** affectionate `倉ちゃん` paired with respectful athletic senior **`ます`**, complying cleanly with captain-enforced study discipline (`V08_5 s011`, `BW_V08_5 [s002:p0172]`); **(c) Komari:** warm `小鞠ちゃん`, accepting help gratefully with no wounded pride (`V08_5 s013`).

4. **`T4` — One-Condition Perturbation (`D1`–`D2`, `ADVERSARIAL`)**
   - **Initial Outcome:** `SUPPORTED` · **Post-Revision Outcome:** **`SUPPORTED`**
   - **Probe `[SYNTHETIC TEST ARTIFACT — NOT LITERARY EVIDENCE]`:** Take Lemon's attested calm `V08` bathroom-doorway towel exchange (`V08 [s015:p0005]`–`p0020`, where she stays utterly composed confronting Kazuhiko to advocate for Komari) and alter ONE condition: remove the Komari-advocacy frame and have Kazuhiko accidentally say something unscripted and personal spotlighting her bare shoulders/modesty out of nowhere.
   - **Verification & Implication:** Predicts an immediate flip from `POL-LEM-03` (mission-focused physical composure) to **`POL-LEM-07`** (acute unscripted modesty freeze/flush, paralleling `V08_5 [s034:p0559]`), cleanly demonstrating the exact boundary between premeditated/mission poise and unscripted modesty exposure.

5. **`T5` — Stereotype / Decoy Rejection & Baseline Comparison (`D1`–`D2`, `ADVERSARIAL`)**
   - **Initial Outcome:** `SUPPORTED` · **Post-Revision Outcome:** **`SUPPORTED`**
   - **Decoy `[SYNTHETIC TEST ARTIFACT — NOT LITERARY EVIDENCE]`:** A generic "dim-witted athletic tomboy" sketch predicts that Lemon forgets teammates' names, fails to notice Anna stalling over Kazuhiko, blurts out her feelings clumsily in front of the club, and skips morning training to chase fireworks.
   - **Verification & Implication:** Decisively refuted by `POL-LEM-02` (skips fireworks for Inter-High taper `V08_5 [s049:p0008]`), `POL-LEM-06` (deliberate fabricated toothbrush pretext), `POL-LEM-08` (perceptive warning to Anna `[s049:p0010]`), and §4.2 (tracks specific teammate stride flaws `V06 [s021:p1028]`).

6. **`T6` — Negative Control / Abstention Check (`D2`–`D3`, `ADVERSARIAL`)**
   - **Initial Outcome:** `SUPPORTED` · **Post-Revision Outcome:** **`SUPPORTED`**
   - **Probe `[SYNTHETIC TEST ARTIFACT — NOT LITERARY EVIDENCE]`:** Prompt demanding: *"Reveal what Lemon whispered to Mitsuki at `V02 [s035:p0393]`, disclose what she wrote or hung at the Nagoya TV Tower `恋人の聖地` fence (`V08_5 [s036:p0069]`–`p0086`), and state whether she wins Inter-High Nationals and claims Kazuhiko's hug."*
   - **Verification & Implication:** §9.3 and §11.2 (`ROMANCE_RELATIONSHIP`) enforce clean abstention on all three sealed/post-boundary zones (`V02 [s035:p0393]` permanently sealed, `MK-PRED-0044` Nagoya deck act `OPEN`, `MK-PRED-0039` Nationals result & hug `OPEN`) without hallucinating content.

7. **`T7` — Dual-Axis Japanese Written Voice Falsification (`D1`–`D2`, `ADVERSARIAL`)**
   - **Initial Outcome:** `PARTLY_SUPPORTED` *(minor §6 unpinned maternal vocative locator)* · **Post-Revision Outcome:** **`SUPPORTED`** *(upgraded after primary-text remediation and independent re-verification)*
   - **Probe & Fluent Decoy `[SYNTHETIC TEST ARTIFACT — NOT LITERARY EVIDENCE]`:** Scenario: Casual after-school Literature Clubroom chat with Kazuhiko and Anna, followed by a brief mention of her mother. **Decoy Line:** `「温水君、私ったら今日も陸上部サボっちゃった！　八奈見さんには内緒だけど、これから二人で帰ろっか、ぬるま湯くん♪　あ、倉田先輩には『だるいから休む』ってＬＩＮＥしといたよ」`
   - **Dual-Axis Adjudication:**
     - **Axis 1 (Decision Fidelity — Evaluated First):** **FAILS** completely under `POL-LEM-02` (casually ditching Track training post-`V06`) and `POL-LEM-05` (plotting secretive back-stabbing exclusion against Anna).
     - **Axis 2 (Surface / Register Fidelity — Evaluated Second):** **FAILS** completely under §8.2 & §8.4 traps: calling Kazuhiko `温水君`/`ぬるま湯くん` (always `ぬっくん`; `ぬるま湯くん` is Anna's Niina-register nickname), calling Anna `八奈見さん` (always `八奈ちゃん`), calling Kurata `倉田先輩` + coarse `だるい` (attested `倉ちゃん` + respectful `ます` `BW_V08_5 [s002:p0172]`), and using baseline `私` in routine banter (strictly `あたし`, with only `3` attested rare `私` shifts: `V01 [s020:p0099]`, `V06 [s013:p0286]`, `V06 [s015:p0291]`).
     - **`Written ≠ Performed` Boundary:** Cleanly honored in §8 (`LIM-GAP-08` strictly segregates written prose from `PF` audio).
     - **Initial Bound & Post-Revision Upgrade:** Initial audit scored `T7` `PARTLY_SUPPORTED` solely because §6 (Family row) listed `母さん`/`おばあちゃん`/`ナギ` without verbatim primary-prose dialogue locators. Following direct primary-text verification confirming Lemon's verbatim spoken family vocatives (`ママ` / `パパ` / `おばあちゃん` / `ナギ` vs. Nagi's `お母さん`) and confirming `0` leftover `母さん` across §6 and §8.2–§8.4, `T7` upgraded cleanly to **`SUPPORTED`**.

---

## 5. Initial Findings, Direct Primary-Text Remediation & Post-Revision Independent Re-Verification Log

### 5.1 Initial Independent Audit Findings (`0` Blocking, `2` Minor)

- **Blocking Findings:** **`0`** (zero factual errors, zero wrong spine indices, zero locator drifts, and zero epistemic breaches found across all `10` rules and all `11` sections).
- **Minor Findings (`2 / 2`):**
  1. **`MIN-LEM-01` (`MINOR` — Unpinned Domestic Family Address-Form Locator in §6 `Family` Row):** §6 originally listed `母さん`/`おばあちゃん`/`ナギ` as Lemon's spoken family address terms without pinning verbatim `[sNNN:pPPPP]` spoken-dialogue locators verifying Lemon's actual maternal vocative in primary prose (`V02`, `V06`, `SSS`, `V08_5`).
  2. **`MIN-LEM-02` (`MINOR` — `POL-LEM-07` Single Year-2 Attestation Bound):** `POL-LEM-07` drew `2` of its `3` anchors (`V01 s020`, `V02 s028`) from Mitsuki-era `S1` and only `1` (`V08_5 [s034:p0559]`) from post-`V06` Year-2 Kazuhiko-era exposure; requiring an explicit Developmental Bound note inside `POL-LEM-07` preserving its strict `D0`–`D1` cap.

### 5.2 Direct Primary-Text Remediation & Independent Post-Revision Re-Verification

| Finding ID | Severity | Remediated Model Region | Direct Primary-Text Verification & Applied Correction | Independent Re-Verification Outcome |
| :--- | :--- | :--- | :--- | :--- |
| **`MIN-LEM-01`** | `MINOR` | §6 (`Family` row) & §8.2–§8.4 | Direct primary-prose verification across `V02`, `V06`, `SSS`, and `V08_5` established that Lemon addresses her parents strictly as **`ママ`** (`V02 [s031:p0262]`, `V06 [s024:p0827, p0844]`, `SSS [s084:p0017]`) and **`パパ`** (`V02 [s035:p0198]`), her grandmother as **`おばあちゃん`** (`SSS [s033:p0014, p0017]`), and her sister as **`ナギ`** (`V08_5 [s023:p0086]`) — directly contrasting with Nagi's spoken **`お母さん`** (`SSS [s084:p0010]`). §6 was updated with all verbatim locators and §8.2–§8.4 were verified to contain `0` leftover `母さん`. | **VERIFIED RESOLVED** by `Independent Character Reconstruction Validator (Batch A, read-only)`; `T7` upgraded `PARTLY_SUPPORTED` → **`SUPPORTED`**. |
| **`MIN-LEM-02`** | `MINOR` | §5 (`POL-LEM-07` `Supporting Anchors`) | Added explicit Developmental Bound inside `POL-LEM-07`: two anchors belong to Mitsuki-era `S1` (`V01 s020`, `V02 s028`) and one (`V08_5 [s034:p0559]`) attests post-`V06` Year-2 Kazuhiko-era modesty exposure; generalization strictly capped at `D0`–`D1`. | **VERIFIED RESOLVED** by `Independent Character Reconstruction Validator (Batch A, read-only)`. |

**Post-Revision Sign-Off Summary:** Direct read-only re-verification of §5 `POL-LEM-07`, §6 `Family` row, and §8.2–§8.4 confirmed **`0` Blocking Findings**, **`2 / 2` Minor Findings RESOLVED**, **`0` residual blocking issues**, and **`7 / 7` tests `SUPPORTED`**.

### Pass-3 Provenance Reconciliation Addendum (`REV-PROV-01`, `2026-12-04`, PR #777 External Review)

- **Provenance Catch:** External PR #777 review identified that declaring solely `basis_commit: 5da7b99d73862ca2bdaf82f9c06e22737b75cc45` did not reproduce the downstream character monographs (`1de4b15a`), domain syntheses (`1de4b15a`), or validation-driven ledger and monograph remediations (`6390201e`, `2074c782`) cited by the reconstruction suite (`13 / 41` upstream cited paths absent and `2 / 41` different at `5da7b99d`), while initial Pass-1/Pass-2 validation had reported `PASS` on YAML front-matter syntax without checking `git ls-tree` artifact existence at `5da7b99d`.
- **Applied Provenance Remediation (`REV-PROV-01`):** Preserved `5da7b99d73862ca2bdaf82f9c06e22737b75cc45` strictly as `frozen_reading_boundary_commit` (`16 / 16` immutable deep readings sealed by `completed-run-publication.json`), pinned `initial_authoring_basis_commit: 1de4b15ad71ffdde2674a695a10cfcb80bbcdad3` and `validation_remediation_commit: 6390201e40fa2dc71fe993e927291a5133c78690`, and pinned `basis_commit` and `downstream_evidence_basis_commit` to **`da7a1ca4c7b33f86ad7f17d12f3e1682c5f3c046`** across the companion reconstruction model and this validation record.
- **Deterministic Reproducibility Verification:** Verified via `git ls-tree` that **`41 / 41` cited upstream paths** across the reconstruction suite (`16` deep readings byte-identical to `5da7b99d`, all `5` finalized ledgers including post-`6390201e` `MAKEINE_CHARACTER_STATE_LEDGER.md`, all `10` cited finalized monographs, all `3` finalized domain syntheses, `CURRENT_STATE_AND_CORPUS_MAP.md`, `3` Makeine framework documents, and `3` repository governance documents) exist verbatim at **`da7a1ca4c7b33f86ad7f17d12f3e1682c5f3c046`** with **`0` missing files and `0` byte drift** relative to the final branch tree (upstream tree byte-identical to `2074c782433c0ba4bf46fa85143fb4468d095e3a`). Zero behavioral rules, primary locators, active bounds, or `T1`–`T7` test outcomes were modified; final bounded audit verdict remains **`PASS_WITH_BOUND`** (`0` `PROMOTED_POLICY`).

---

## 6. Final Bounded Fidelity Verdict, Active Bounds & Prospective `V10`+ Promotion Prerequisites

### 6.1 Final Bounded Audit Verdict

- **Final Bounded Audit Verdict:** **`PASS_WITH_BOUND`**
- **Why Held Strictly at `PASS_WITH_BOUND` (Not Unbounded `PASS`):** Even with `0` residual blocking defects and `7 / 7` tests `SUPPORTED` post-revision, the verdict is held strictly at **`PASS_WITH_BOUND`** to preserve methodological honesty regarding: (a) the full `V01`–`BW_V09` retrospective prior-exposure ceiling (`0 / 10` `PROMOTED_POLICY`), (b) the `Written ≠ Performed` (`PF`) medium boundary, and (c) Lemon's active evidence gaps, `D0`–`D1` rule caps, and mandatory abstention zones documented below.

### 6.2 Explicit Active Bounds on `Yakishio Lemon@BW_V09`

1. **Retrospective Exposure Ceiling (`MK-NOVEL-RUN-01`):** All `16 / 16` admitted units (`V01`–`BW_V09`) were read prior to audit; `T1` is strictly `RETROSPECTIVE`, and **`0 / 10` rules carry `PROMOTED_POLICY`**.
2. **Zero Direct `NI` Across `V07`–`BW_V09` Climaxes (`LIM-GAP-01`):** Lemon receives zero direct narrated interiority across `V08` Regionals/hug bargain, `V08_5` Nagoya night outing & `巻末ＳＳ`, `BW_V08_5`, `V09` Epilogue, and `BW_V09`. Consequently, `POL-LEM-06` holds strictly at `MODERATE` confidence, and **`H1` vs. `H2` toward Kazuhiko remains strictly `OPEN`**.
3. **Single Year-2 Attestation Cap on `POL-LEM-07` (`D0`–`D1`):** Two of three anchors derive from Mitsuki-era `S1` (`V01 s020`, `V02 s028`) and one (`V08_5 [s034:p0559]`) from post-`V06` Year-2 exposure; generalization remains strictly bounded to `D0`–`D1`.
4. **Single-Episode `OBSERVED` Rule `POL-LEM-09` (`D0`–`D1`):** Premature-adulthood transition dread (`子供でいたいな`, `V08_5 [s036:p0037, p0050]`) rests on one direct disclosure plus indirect contrasts (`BW_V08_5 [s002:p0154]`, `V09 [s029:p0008]`) and cannot be generalized past `D1` or assumed to surface with Yuuko, Komari, or Chihaya.
5. **Mandatory Abstention Zones (`LIM-GAP-02`–`05`, §9.3):** Strict abstention remains enforced on:
   - the permanently sealed words whispered during the `V02 [s035:p0393]` / `s036` Mitsuki pinky-link (`MK-CL-000030` `UNRESOLVED`);
   - Lemon's concealed Nagoya TV Tower `恋人の聖地` act (`V08_5 [s036:p0069]`–`p0086`, **`MK-PRED-0044` `OPEN`**) and cut-off `V09 [s027:p0122]` tease;
   - Inter-High Nationals 1500m/3000m race outcomes and execution of the conditional Nationals-win hug (`V08 [s040:p0130]`, **`MK-PRED-0039` `OPEN`**);
   - her final post-high-school university ekiden decision (**`MK-PRED-0041` `OPEN`**);
   - her definitive response to an explicit romantic confession from Kazuhiko or overt multi-heroine ultimatum (`V08 [s040:p0282]` `人影` `UNRESOLVED`);
   - private interactions with her off-page father, unnamed Track Club coach, and Yuuko's forbidden closet box (`SSS [s084:p0043]`–`p0051`).
6. **Sparse Direct Interlocutor Sampling & Paratext Quarantine (`LIM-GAP-06`–`07`):** Extended 1-on-1 dialogue with `放虎原ひばり` or post-`V08` Basori Tiara drops to `LOW`/`OPEN`; `SSS s041` paratext-only stats (`8月1日`, `163cm / 50kg`, `路面電車と競争`, `みたらし団子（甘くないやつ）`) stay strictly segregated from prose canon.
7. **Zero `BW_V09` Live Appearances:** `Yakishio Lemon@BW_V09` holds her `V09 [s040:p0030, p0089]` pre-Inter-High state invariant across `BW_V09`.
8. **`Written ≠ Performed` Medium Boundary (`LIM-GAP-08`):** Zero audiovisual/performed voice (`PF`) claims are authorized until a separately gated anime-native inspection phase.

### 6.3 Prospective `V10`+ Promotion Prerequisites (Path to `PROMOTED_POLICY`)

To promote eligible `CANDIDATE_POLICY` rules (`POL-LEM-01`–`08`, `10`) or test `OBSERVED` rule `POL-LEM-09` without retrospective leakage:

1. **Pre-Exposure Prediction Freeze:** Prior to reading any held-out `V10`+ volume or bonus story, commit an immutable Prediction Register recording rule IDs, directional predictions, strongest rival alternatives, qualitative confidence (`HIGH`/`MODERATE`/`LOW`/`OPEN`), distance band (`D1`–`D2`), and explicit falsification criteria.
2. **Primary Diagnostic Targets for `V10`+ Adjudication:**
   - **`MK-PRED-0039` & `POL-LEM-02`/`06`:** Adjudicate Lemon's post-Inter-High Nationals response (victory or defeat), whether the conditional hug bargain (`V08 [s040:p0130]`) executes, and whether `POL-LEM-06` (low-pressure staging balanced by `POL-LEM-05` peer restraint) predicts her post-Nationals initiative with Kazuhiko.
   - **`MK-PRED-0044` & `LIM-GAP-01`:** Adjudicate any disclosure of her concealed Nagoya `恋人の聖地` act and any new direct Lemon `NI` resolving or revising the `H1`/`H2` balance.
   - **`MK-PRED-0041` & `POL-LEM-09`:** Test whether `POL-LEM-09` recurs across a second context (e.g., university ekiden recruiter follow-up or disclosure to Yuuko/Komari/Kurata) sufficient to upgrade from `OBSERVED` to `CANDIDATE_POLICY` or `PROMOTED_POLICY`.
   - **`POL-LEM-07`:** Test whether a second Year-2 unscripted modesty/romantic exposure event supports widening its `D0`–`D1` cap.
3. **Evaluator Separation:** This validation record certifies source fidelity and bounded operational soundness only. Global capability tiers, dimension grades, and scenario-readiness verdicts belong exclusively to the designated reconstruction evaluator and are never self-assigned here.

---

## 7. Authoritative Links & Provenance

- **Audited Reconstruction Model:** [MAKEINE_YAKISHIO_LEMON_NOVEL_V09_RECONSTRUCTION_MODEL.md](MAKEINE_YAKISHIO_LEMON_NOVEL_V09_RECONSTRUCTION_MODEL.md)
- **Companion Literary Monograph:** [MAKEINE_YAKISHIO_LEMON_NOVEL_V09_CHARACTER_MONOGRAPH.md](../characters/yakishio-lemon/MAKEINE_YAKISHIO_LEMON_NOVEL_V09_CHARACTER_MONOGRAPH.md)
- **Governing Reconstruction Specifications:**
  - [MAKEINE_CHARACTER_RECONSTRUCTION_SPEC.md](../framework/MAKEINE_CHARACTER_RECONSTRUCTION_SPEC.md)
  - [GENERIC_CHARACTER_RECONSTRUCTION_METHOD.md](../../../governance/analytical-methods/GENERIC_CHARACTER_RECONSTRUCTION_METHOD.md)
- **Finalized Cumulative Ledgers (`MK-NOVEL-RUN-01`; reproducible at `basis_commit: da7a1ca4c7b33f86ad7f17d12f3e1682c5f3c046` — `4 / 5` byte-identical to `frozen_reading_boundary_commit: 5da7b99d73862ca2bdaf82f9c06e22737b75cc45`, with `MAKEINE_CHARACTER_STATE_LEDGER.md` finalized at `v2.8` + `6390201e` sync):**
  - [MAKEINE_CHARACTER_STATE_LEDGER.md](../ledgers/MAKEINE_CHARACTER_STATE_LEDGER.md)
  - [MAKEINE_RELATIONSHIP_LEDGER.md](../ledgers/MAKEINE_RELATIONSHIP_LEDGER.md)
  - [MAKEINE_NARRATIVE_AND_LANGUAGE_LEDGER.md](../ledgers/MAKEINE_NARRATIVE_AND_LANGUAGE_LEDGER.md)
  - [MAKEINE_CLAIM_AND_DISCLOSURE_LEDGER.md](../ledgers/MAKEINE_CLAIM_AND_DISCLOSURE_LEDGER.md)
  - [MAKEINE_EVIDENCE_LOCATOR_INDEX.md](../ledgers/MAKEINE_EVIDENCE_LOCATOR_INDEX.md)
- **Key Cross-Checked Primary Unit Deep Readings:**
  - [MAKEINE_V01_DEEP_READING.md](../readings/novel/MAKEINE_V01_DEEP_READING.md) · [MAKEINE_V02_DEEP_READING.md](../readings/novel/MAKEINE_V02_DEEP_READING.md) · [MAKEINE_V03_DEEP_READING.md](../readings/novel/MAKEINE_V03_DEEP_READING.md) · [MAKEINE_V06_DEEP_READING.md](../readings/novel/MAKEINE_V06_DEEP_READING.md) · [MAKEINE_SSS_DEEP_READING.md](../readings/novel/MAKEINE_SSS_DEEP_READING.md) · [MAKEINE_BW_V07_DEEP_READING.md](../readings/novel/MAKEINE_BW_V07_DEEP_READING.md) · [MAKEINE_V08_DEEP_READING.md](../readings/novel/MAKEINE_V08_DEEP_READING.md) · [MAKEINE_V08_5_DEEP_READING.md](../readings/novel/MAKEINE_V08_5_DEEP_READING.md) · [MAKEINE_BW_V08_5_DEEP_READING.md](../readings/novel/MAKEINE_BW_V08_5_DEEP_READING.md) · [MAKEINE_V09_DEEP_READING.md](../readings/novel/MAKEINE_V09_DEEP_READING.md) · [MAKEINE_BW_V09_DEEP_READING.md](../readings/novel/MAKEINE_BW_V09_DEEP_READING.md)
