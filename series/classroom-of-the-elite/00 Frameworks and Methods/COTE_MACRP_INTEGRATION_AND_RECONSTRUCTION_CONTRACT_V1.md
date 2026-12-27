---
title: MACRP integration and reconstruction contract — Binding amendment to the COTE synthesis architecture
series: Classroom of the Elite
artifact_type: synthesis_architecture
version: '1.1'
status: canonical
authority_state: canonical
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
incorporated_documents:
- document: COTE_Multi_Document_Synthesis_Architecture_v1.md
  version: '1.1'
  sha256: 9fc0acd1b11d03a590e40db1a1d8d6a90f738787894b081d7dfc0f3a711347e0
- document: COTE_CHARACTER_MONOGRAPH_ARCHITECTURE_V1.md
  version: '1.0'
  sha256: 70ccdc2a0b4733b1e0201e556387850ada10a026025d8312e370816845516881
composed_without_amendment:
- document: COTE_BEHAVIORAL_RECONSTRUCTION_PROTOCOL_THROUGH_Y2.md
  version: '1.4'
  sha256: e6f5d5b40f7de797b2a73e566080a4c56b48c54c8d4291a297dfb81ba8130a4f
content_amendment: true
amendment_scope: Stable character identity, boundary-versioned retrieval, operational models, prediction scoring, independent validation, rolling maintenance
adoption_boundary: Y3V04
applies_to: Existing completed corpus and subsequent authorized analysis
created_at: '2026-12-22'
---

# MACRP integration and reconstruction contract

## 1. Authority

This amendment adopts the complete [synthesis architecture v1.1](COTE_Multi_Document_Synthesis_Architecture_v1.md) and the complete [character-monograph amendment](COTE_CHARACTER_MONOGRAPH_ARCHITECTURE_V1.md). Both govern wherever this document is silent. It adds to them and replaces nothing.

The [behavioral reconstruction protocol](COTE_BEHAVIORAL_RECONSTRUCTION_PROTOCOL_THROUGH_Y2.md) (below, "the Y2 protocol") stays byte-locked and calibrated at Y2SL. Models under this contract use its pipeline and vocabulary. A model state after Y2SL records `calibration: NOT_CALIBRATED_BEYOND_Y2SL` until a later protocol extends that boundary.

The [global MACRP protocol](../../../governance/source-policies/MANGA_ANIME_MULTI_AGENT_CHARACTER_RECONSTRUCTION_PASS_PROTOCOL.md) governs any run the owner invokes. MACRP never admits a source. A new volume enters only as a sequential continuation under the Year 3 method and the topology policy's multi-agent reading rule. A MACRP baseline is a commit on `main`; volume work not yet merged there is recorded as an unintegrated delta without authority.

A new interpretation is accepted in a ledger, claim register or monograph before a model uses it.

## 2. Responsibility and workstream map

Existing homes keep their responsibilities. Observations stay in the volume evidence ledgers and the seventeen rolling ledgers; changed claims go to the longitudinal claim and revision ledger; the MACRP run record holds what has no home (authorization, baseline, receipts, occurrence register, dispositions, comparison, leads). Section 11 gives the paths for new layers.

| Workstream | Primary COTE evidence home |
|---|---|
| 1 Psychology; 2 Cognition | Character ledgers; year specialists 02, 03, 05 |
| 3 Interiority | Character and voice ledgers, keeping narration apart from speech |
| 4 Behavioral microanalysis | Volume evidence ledgers and illustration audits |
| 5 Ordinary life | Ordinary-life and counter-curriculum ledger |
| 6 Linguistic behavior | Japanese voice ledger; passage indexes |
| 7 Humor and play | Voice and ordinary-life ledgers. No COTE ledger owns humor, so each run names an owner |
| 8 Relationship conditioning | Relationship ledger |
| 9 Ethics and conflict | Ethics ledger |
| 10 Competence and agency | Ability ledger; institution and exam ledger |
| 11 Longitudinal development | Claim and revision ledger; question tracker; succession ledger |
| 12 Adversarial evidence | Reviewer B's record; accepted counterexamples enter the affected ledger |

## 3. Stable character identity

Every assessed character has one permanent ID: `COTE_CHAR_<TOKEN>`. `<TOKEN>` is the ASCII family name, then the given name, in upper case, joined by an underscore. It is the registry slug in upper case: `ayanokoji-kiyotaka` becomes `AYANOKOJI_KIYOTAKA`. Both names are required because Ayanokōji, Horikita and Sakayanagi each name two people. Where the corpus attests no given name, use the family name alone, with a role qualifier if it collides.

IDs never change with class, office, alias or later disclosure, and are never reused. A new name becomes an alias. If two IDs prove to be one person, keep both and record `same_person_as`. File names use the token alone, because `COTE_CHAR_LEDGER_` and `COTE_CHAR_MONOGRAPH_` already use the prefix. Existing ledger names keep their short forms.

The local ID never substitutes for a discovery ID. The registry currently holds eight COTE entities, all resting on Year 2 evidence. Record a match in `registry_entity_id`; otherwise use `null`. Only the discovery agent creates registry rows.

| Token | Registry entity (`classroom-of-the-elite:` + slug) |
|---|---|
| `AYANOKOJI_KIYOTAKA` | `ayanokoji-kiyotaka` |
| `HORIKITA_SUZUNE` | `horikita-suzune` |
| `ICHINOSE_HONAMI` | `ichinose-honami` |
| `KARUIZAWA_KEI` | `karuizawa-kei` |
| `KOENJI_ROKUSUKE` | `koenji-rokusuke` |
| `NAGUMO_MIYABI` | `nagumo-miyabi` |
| `RYUEN_KAKERU` | `ryuen-kakeru` |
| `SAKAYANAGI_ARISU` | `sakayanagi-arisu` |

The following tokens have no registry entity yet:

| Group | Tokens |
|---|---|
| Horikita-origin class | `KUSHIDA_KIKYO`, `HIRATA_YOSUKE`, `SUDO_KEN`, `SATO_MAYA`, `MATSUSHITA_CHIAKI`, `HASEBE_HARUKA`, `MIYAKE_AKITO`, `YUKIMURA_TERUHIKO` (alias Keisei), `SAKURA_AIRI`, `IKE_KANJI`, `SHINOHARA_SATSUKI`, `ONODERA_KAYANO`, `WANG_MEIYU` (alias Mii-chan) |
| Ryūen-origin class | `SHIINA_HIYORI`, `IBUKI_MIO`, `ISHIZAKI_DAICHI`, `YAMADA_ALBERT`, `KATSURAGI_KOHEI` (transferred in) |
| Ichinose-origin class | `KANZAKI_RYUJI`, `HIMENO_YUKI` |
| Sakayanagi-origin class | `HASHIMOTO_MASAYOSHI`, `KITO_HAYATO`, `KAMURO_MASUMI`, `YAMAMURA_MIKI`, `MORISHITA_AI`, `SHIRAISHI_ASUKA`, `NISHIKAWA_RYOKO`, `SANADA_KOSEI`, `YOSHIDA` |
| Younger cohort | `NANASE_TSUBASA`, `AMASAWA_ICHIKA`, `YAGAMI_TAKUYA`, `HOSEN_KAZUOMI`, `UTOMIYA_RIKU`, `TSUBAKI_SAKURAKO`, `ISHIGAMI_KYO` |
| Seniors | `HORIKITA_MANABU`, `TACHIBANA_AKANE`, `KIRYUIN_FUKA`, `KIRIYAMA_IKUTO` |
| Adults | `CHABASHIRA_SAE`, `HOSHINOMIYA_CHIE`, `MASHIMA_TOMOYA`, `SAKAGAMI`, `SAKAYANAGI_CHAIRMAN`, `TSUKISHIRO`, `AYANOKOJI_ATSUOMI`, `MATSUO_EIICHIRO` |

Listing a token is not an eligibility finding. The master table, with Japanese names and aliases, lives in the monograph index once that index exists. Verify each Japanese name against the source when its entry is created.

Item addresses append a local code to the ID, for example `COTE_CHAR_RYUEN_KAKERU:R03`. Codes: `S` state, `H` history, `K` knowledge, `M` motive, `R` rule, `D` directed relationship, `P` preference, `V` voice, `A` ability, `N` negative constraint, `X` counterexample.

## 4. State boundaries and contamination

| Selector | Evidence admitted | Retrieval route |
|---|---|---|
| `@Y1` | Through Y1FF (*First File*) | `THROUGH_Y1` ledgers for Ayanokōji Kiyotaka and Horikita Suzune, relationships, institutions, polities and claims. For everyone else, the Year 1 specialists and volume readings |
| `@Y2` | Through Y2SL (*Second List*), with Volume 0 | The Year 2 rolling ledgers; some file names omit the `THROUGH_Y2` suffix |
| `@Y3V04` | Through Y3V04 | `THROUGH_Y3V04` ledgers and their predecessor chain back to `THROUGH_Y2`, because each Year 3 ledger holds only its own additions |
| `@Y3V05` | Through Y3V05, once that volume is admitted and closed | `THROUGH_Y3V05` ledgers and the same chain |

A finer selector may name any source code, as in `@Y2V05`. Evidence order is the architecture's analytical reading order: Volume 0 falls between Y2V08 and Y2V09, whatever its story date.

**Two clocks.** Every model item carries a `span` with both:

- `valid_from` and `valid_until`: the story period the item describes;
- `evidence_through`: the latest source unit needed to support it, with `closed_by` naming the unit that showed the end of a closed period.

**Retrieval modes.**

- `AS_OF(B)` asks who the person was at B. It returns an item when its story period covers B and at least one passage it cites lies at or before B. If `closed_by` is later than B, the item is returned as still open. If an item and its revision both qualify, return the revision. From a returned item use only the wording dated at or before B, and undated wording that its passages up to B can carry. When `evidence_through` is later than B, part of the support came later: judge the strength again from the passages up to B, so that one occurrence is an observation and not a rule. This is the default.
- `FORECAST(B)` returns only items with `evidence_through` at or before B, whole or not at all. It is the only mode allowed for predictions, because even the way an item is worded may owe something to later volumes.
- `RETRO(S, seen from B)` returns state S as later evidence explains it. Every use carries the label `RETRO` and may not be described as what was known at S.

*Revised 2026-12-22, after testing.* `AS_OF` first carried the strict condition that now belongs to `FORECAST`. A reader who applied it to the letter lost almost every rule and state at mid-year points, because one later citation withdrew the whole item. The [validation record](../08%20Audits%20and%20Manifests/COTE-MACRP-R-2026-12-A/COTE_CHARACTER_VALIDATION_RECORD.md) reports the results under both readings. The Volume 5 predictions were made before any model existed and are not affected.

**Contamination rules.**

1. Never edit the meaning of an accepted item. A change creates a new item with `revises: <old ID>`; the old item stays retrievable at its own boundary. Closing a story period is the one permitted edit.
2. Later evidence that a trait was already operative creates a new item with an early `valid_from`, a late `evidence_through` and `change_cause: REVEALED_NOT_NEW`. It requires earlier conduct consistent with the trait or a source statement that dates it.
3. Reader knowledge is not character knowledge. Each `K` item states when the character learned the fact and by what route.
4. A state block written by an analyst who has read past that state records `analyst_exposure`. It can support retrospective consistency only, never prospective credit.
5. The "Frozen Year-1 baseline" sections of Year 2 ledgers are Year 2 summaries. Use them to find Year 1 evidence, not as `@Y1` evidence.

## 5. Vocabulary crosswalk

COTE vocabulary governs inside COTE artifacts. These axes answer different questions and are never merged.

| Question | COTE term | MACRP or generic equivalent |
|---|---|---|
| What kind of statement is it? | `TF`, `VF` | `DIRECT_OBSERVATION` |
| | `CI` | The thought or statement is `DIRECT_OBSERVATION`; the motive or trait it asserts is `SOURCE_ATTRIBUTED` |
| | `IR` | The rule or record is `DIRECT_OBSERVATION`; the evaluation it contains is `SOURCE_ATTRIBUTED` |
| | `SI`, `IT` | `ANALYTICAL_INFERENCE`; use `HYPOTHESIS` where the evidence only permits it |
| | `UA` | `UNRESOLVED` |
| | `VJ` | None. A value judgment stays in the ethics home and never grounds a behavioral rule |
| | No code | `UNSUPPORTED`; add by name |
| How well supported is the tendency? | `DEMONSTRATED`, `STRONG_GENERALIZATION`, `BOUNDED_EXTRAPOLATION`, `SPECULATIVE` | None. `DEMONSTRATED` is not `DIRECT_OBSERVATION`: it means a close analogue exists |
| How many answers remain? | `NARROWLY_DETERMINED`, `BRANCHED`, `OPEN_FIELD`, `ABSTAIN_ON_CLOSURE` | None |
| How far may this person be modeled here? | `PORTABLE_BOUNDED`, `CONTEXT_ANCHORED`, `STRUCTURAL_ONLY`, `ABSTAIN_CHARACTER_SPECIFIC` | None. It is not a capability grade |
| How far may speech be rendered? | The four `VOICE_…` permissions | None |
| Has the rule been tested? | No COTE term; adopt the generic set | `OBSERVED`, `CANDIDATE_POLICY`, `PROMOTED_POLICY` |
| Did the person change? | `DEVELOPMENT`, `REVERSAL` | `DISPOSITION`, `KNOWLEDGE`, `RELATIONSHIP`, `CONTEXT`, `ROLE` or `RESOURCE` |
| | `REVELATION_OF_PRIOR_STATE` | `REVEALED_NOT_NEW` |
| | `RELATIONSHIP_SPECIFIC_EXPRESSION` | Directed conditioning, not change |

COTE voice coverage `A`/`B`/`C`, evaluator tiers A–E, MACRP tests A–G and the Y2 protocol's own Tests A–J share letters and nothing else. Write `MACRP-A` or `Y2P-A`.

## 6. Operational-model contract

One Markdown file holds one character: `COTE_CHAR_MODEL_<TOKEN>_THROUGH_<BOUNDARY>.md`. Prose may explain; the YAML carries the retrievable content. A model may exist without a monograph. Every field is present. Where evidence is missing, write `UNKNOWN` (never tested) or `LIMITATION` (tested and shown absent), and never fill a field to complete the form.

Front matter: `artifact_type: character_reconstruction_model`, the authority quartet, `character_id`, `source_boundary`, `model_version`, `basis_commit`, `calibration`, `validation_status`, `do_not_use_as_literary_evidence: true`.

```yaml
# Every item in every list below, shown or not, carries:
# span: {valid_from: "", valid_until: null, closed_by: null, evidence_through: ""}
identity:
  character_id: COTE_CHAR_<TOKEN>
  names: {ja: "", romanized: "", aliases: []}
  registry_entity_id: null
  monograph: null                  # path when one exists
source_boundary:
  admitted_through: Y3V04
  excluded: []                     # what was left out, and why
  inspection_lanes: [TEXT, STILL_IMAGE]
  interior_access: ""              # own narration | others' focalization | outside only, by unit
  analyst_exposure: ""             # latest unit the author had read
envelope: {}                       # the eight dimensions of monograph amendment Section 2
states:
- id: S-Y2
  selector: "@Y2"
  polity: POLITY-...               # stable ID, with the class letter at that date
  role: ""
  self_conception: ""
  dominant_tensions: []
  changes_from_prior: [{what: "", change_cause: "", evidence: []}]
history:                           # when it happened, was disclosed, was known
- {id: H01, event: "", occurred: "", disclosed: "", known_to_character: "", evidence: []}
motives:
- id: M01
  motive: ""
  protected_interest: ""
  basis: SELF_REPORT | ENACTED | ATTRIBUTED_BY_OTHER | INFERRED
  yields_to: []                    # motive IDs and conditions, or UNKNOWN
  span: {}
  evidence: []
rules:                             # attention, appraisal and decision
- id: R01
  revises: null
  trigger: ""                      # as the character perceives it
  appraisal: ""
  competing_priorities: []
  winning_priority: ""             # or UNKNOWN; never guessed
  response_family: []
  excludes: []                     # required: what the rule makes unlikely
  counterconditions: []
  alternatives: []                 # rival explanations of the same conduct
  characteristic_error: ""
  relationship_scope: general | [<character IDs>]
  mode: ORDINARY_DOMINANT | MIXED | STRATEGIC_DOMINANT | ACUTE_STRESS
  support_class: ""
  maturity: OBSERVED
  epistemic_status: ANALYTICAL_INFERENCE
  occurrences: []                  # distinct events; retellings count once
  evidence: []                     # Y3V04-E028; COTE:Y3V04:spine12:para0114
  counterevidence: []
  disconfirmed_by: ""
  span: {}
  tests: []                        # prediction or probe IDs, with exposure
knowledge:
- {id: K01, proposition: "", state: knows, route: "", from: "", false_belief: false, evidence: []}
relationships:                     # directed: this character toward another
- id: D01
  toward: COTE_CHAR_<TOKEN>
  trust: ""
  leverage_and_dependence: ""
  disclosure: ""
  refusal_capacity: ""
  modifies: []                     # rule IDs changed for this recipient, and how
  span: {}
  evidence: []
ordinary_life:
- id: P01
  item: ""
  category: EXPLICIT_PREFERENCE | REPEATED_VOLUNTARY_CHOICE | SITUATIONAL_CHOICE | ACCOMMODATION | IMPOSED_CONDUCT | UNKNOWN
  audience_and_constraint: ""
  occurrences: []
  evidence: []
  span: {}
written_speech:                    # Japanese; outward speech and narration kept apart
- id: V01
  recipient_or_mode: ""
  self_reference: ""
  address: ""
  register: ""
  under_stress: ""
  would_be_wrong: []
  voice_coverage: ""
  voice_permission: ""
  evidence: []                     # passage-index entries
abilities:
- {id: A01, capacity: "", demonstrated: true, limits: "", willingness: "", evidence: []}
stress:
- {load: "", observed_change: "", recovery: "", singular: true, evidence: []}
negative_constraints:
- {id: N01, unlikely: "", basis: REFUSAL | AVERSION | REPEATED_CHOICE_AGAINST, scope: "", evidence: []}
counterexamples:
- {id: X01, against: R01, conduct: "", resolution: "", evidence: []}
scenario_permissions:              # one per domain, never a single global grant
- {domain: "", permission: "", voice_permission: "", reason: ""}
abstention:
- {question: "", missing_evidence: "", gate: null, would_resolve: ""}   # gate: Y1H-, Y2H- or LC- ID
```

**Construction rules.**

1. A rule with an empty `excludes` is not a rule. Move it to `states` or delete it.
2. One occurrence supports `OBSERVED` at most. `CANDIDATE_POLICY` needs independent occurrences or an explicit statement confirmed by conduct. `PROMOTED_POLICY` needs a passed prospective or held-out test, or a sealed holdout on occurrences not used to build the rule.
3. A `CHECKPOINT_ONLY` or `PROVISIONAL_TRAJECTORY` finding cannot exceed `OBSERVED`.
4. Another character's model of the subject, including Ayanokōji Kiyotaka's, is `ATTRIBUTED_BY_OTHER` until the subject's own conduct supports it.
5. A stable preference needs an explicit preference that conduct does not contradict, or a repeated voluntary choice. A missing opportunity is `UNKNOWN`.
6. Open or partly answered `Y1H-` and `Y2H-` questions gate abstention. A model may not close one.
7. Quote only the short Japanese anchors a claim needs. Generated speech never enters the model.

Scenario requests use the Y2 protocol's worksheet (its Section 16) with `BOUNDARY` set to the chosen selector and the rule IDs used listed. Outputs remain derivative and outside the corpus.

## 7. Prediction freeze and scoring

**Freeze.** Before anyone on the project reads the target volume, commit `COTE_PREDICTION_REGISTER_<TARGET>_FROM_<BOUNDARY>.md`. After the freeze it is never edited. It may draw on model rules, ledger claims, question states or Y2 protocol guardrails; a register does not wait for models. It carries the `draft_noncurrent` quartet, since a forecast is never character evidence.

```yaml
- id: PRED-Y3V05-001
  character_id: COTE_CHAR_<TOKEN>
  selector: "@Y3V04"
  basis: []                        # rule, claim, question or guardrail IDs
  condition: ""                    # the situation that would test it
  expected: []                     # response family
  excluded: []                     # what would contradict it; required
  live_alternatives: []
  support_class: ""
  determinacy: ""
  distance: D1                     # D0-D3, generic method Section 11
  confidence: HIGH | MODERATE | LOW | OPEN
  voice_constraint: null
```

The register also records its freeze time and author, who had access to the target file, any exposure to reviews or publicity, and latent model knowledge (`CANNOT_BE_EXCLUDED` by default). The freeze commit is recorded in the validation ledger. Include predictions of abstention and ordinary conduct, not only strategic turns. Predict conduct, not plot results.

**Adjudication.** After the volume reading is locked, someone other than the forecaster scores each prediction in `COTE_PROSPECTIVE_VALIDATION_LEDGER.md`. Decide first whether the source gave a real opportunity, then judge fit.

| Score | Meaning | Generic outcome | Y2 protocol class |
|---|---|---|---|
| `SUPPORTED` | The condition arose and conduct fell in the expected family | `SUPPORTED` | `HIT_CORE_BEHAVIOR`, `HIT_WITHIN_RESPONSE_FAMILY` |
| `PARTIALLY_SUPPORTED` | A material part held and a material part failed, or conduct followed a stated alternative | `PARTLY_SUPPORTED` | A `HIT_` class plus a cause code |
| `CONTRADICTED` | The condition arose and conduct was excluded, or fell outside both the expected family and the stated alternatives | `CONTRADICTED` | A `MISS_` class |
| `NOT_TESTED` | The condition never arose | `NO_DIAGNOSTIC_OPPORTUNITY` | `SOURCE_INSUFFICIENT` |
| `UNDERDETERMINED` | The condition arose, but the source leaves the conduct or its meaning open | `UNRESOLVED` | `UNDERDETERMINED_BUT_COMPATIBLE` |
| `INVALID` | The prediction could not be a fair test | `CONFOUNDED`, or excluded | None |

**Cause codes**, required for `PARTIALLY_SUPPORTED`, `CONTRADICTED` and `INVALID`:

- From the Y2 protocol: `MISS_CHARACTER_MODEL`, `MISS_RELATIONSHIP_MODEL`, `MISS_KNOWLEDGE_STATE`, `MISS_CONTEXT_OR_INSTITUTION`, `MISS_VOICE_REALIZATION`, `GENUINE_LATER_DEVELOPMENT`, `NEW_REVELATION_OF_PRIOR_STATE`.
- Added: `MISS_PRIORITY_ORDER` (the right motives, the wrong winner); `INVALID_EXPOSURE`; `INVALID_NONDIAGNOSTIC` (excluded nothing); `INVALID_PREMISE` (the entering record was already wrong); `INVALID_CONFOUNDED`.

`GENUINE_LATER_DEVELOPMENT` and `NEW_REVELATION_OF_PRIOR_STATE` explain a miss; they never change its score. Each needs a source passage that shows the transition or dates the trait. Report counts by score with exclusions, never an accuracy percentage. The Y2 protocol's 23 calibration cases are published and invented. They serve as regression checks, never as predictions or sealed probes.

## 8. Independent validation

Validation asks two separate questions: does the model predict what the evidence supports, and does it decline where the evidence stops? Both must pass. A blanket refusal fails as surely as an unsupported certainty.

| Test | COTE application | Requirement |
|---|---|---|
| MACRP-A Canonical encounter | Withhold the outcome of a source scene and compare | A or B for each changed subject |
| MACRP-B Counterfactual pair | Change one variable: recipient, audience, knowledge, stakes or state | A or B for each changed subject |
| MACRP-C Discrimination | Same circumstances for several leaders or same-role peers; apply the Y2 protocol's distinguishability test | C, or a control arm in A |
| MACRP-D Extended interaction | Several rounds, with actor-relative knowledge | When extended interaction is a declared use |
| MACRP-E Caricature | For example, a strategist who manipulates in every scene, or kindness read as consent | Every changed subject |
| MACRP-F Monograph only | A fresh reader answers from the portrait alone | Every new or generally revised monograph of a central subject |
| MACRP-G Calibration | Unsupported questions mixed with positive controls that require a specific answer | Every changed subject |

A large cast may run the full battery on a recorded, stratified sample, but E and G cover every changed subject. The probe designer does not revise the models, the judge is neither respondent nor model author, and each result records outcome exposure, latent knowledge and probe exposure.

**Boundary probe.** Every model with more than one state also passes one retrieval check: a fresh reader asks an `AS_OF` question whose correct answer differs from the later state. A later fact in the answer is a failure.

**Monograph acceptance.** Record two results separately, neither by the author: self-containment, question by question from the portrait alone, and fidelity, against the source passages. Each monograph also states what the source shows of romantic and intimate psychology, or that it shows nothing, under Section 10.

**Model acceptance.** Reviewer A audits rule by rule (`PASS`, `PASS_WITH_BOUND`, `NEEDS_TARGETED_SOURCE_REVIEW`, `INSUFFICIENT_EVIDENCE`) and draws a sample of source the model does not cite. Reviewer B seeks counterexamples and rival readings. A model stays `draft_noncurrent` until both accept it, then becomes `active_provisional` while Year 3 is incomplete.

## 9. Rolling maintenance

One new volume updates only what it changes. After the volume reading and its ledger successors close:

1. **Score** the frozen predictions.
2. **Triage** every character for whom the volume holds evidence, and every character with an affected directed relationship. Record one outcome each in the volume's delivery audit:

| Outcome | Action |
|---|---|
| `NO_CHANGE` | Advance `reviewed_through` in the monograph index. No new file |
| `LEDGER_ONLY` | Evidence repeats a known pattern. As above, and name the ledger entries |
| `MODEL_DELTA` | A rule, state, relationship, preference or permission changed. Issue a model successor |
| `PORTRAIT_REVISION` | History, motive, development or the portrait's argument changed. Issue a monograph successor, then the model |
| `REASSESS` | Eligibility may have changed. Reopen the qualification record |

3. **Successors.** Carry every unaffected item over unchanged, with its ID. Add, revise or close only affected items. Open with a change table: item, old, new, cause, evidence.
4. **Relationships** are edited one direction at a time; a change in A toward B is not evidence of one in B toward A.
5. **Claims.** A changed interpretation is recorded first in the claim ledger with its transition (`PRESERVE`, `STRENGTHEN`, `REVISE`, `DOWNGRADE`, `REJECT`, `OPEN`).
6. **Validation** reruns for changed rules and rules that depend on them. Unchanged rules keep earlier results, labeled with the version tested.
7. **Freeze** the next register before the next volume is opened.

A successor at a later boundary lists its predecessor in `current_lookup_supersedes` and leaves `supersedes` empty, following COTE ledger practice: the predecessor stays authoritative at its own boundary. A correction at the same boundary uses reciprocal `supersedes` and `superseded_by`, so one subject at one boundary has one current file.

A sweep of the whole cast is due only at a year end, after a change to this contract, or when validation shows a defect shared across models.

## 10. Ethical and epistemic controls

1. **No clinical diagnosis.** Do not assign a disorder, syndrome, trauma category or personality type. Describe conduct, conditions and cost. A diagnosis a character states is `SOURCE_ATTRIBUTED`.
2. **Five separate questions.** For any consequential intervention, answer each on its own: Did the person consent, and to what? Was there coercion or manufactured scarcity? What could the person do, refuse or leave? Who knew what? Which institutional powers applied? The Year 3 method's environmental-authorship and consent tables remain the primary record.
3. **No substitution between them.** Sincere preference is not proof of free choice. Affection is not consent to the method. Constraint does not erase the constrained person's agency, and agency does not excuse the one who built the constraint.
4. **Competence is not authority.** Strategic success, accurate prediction and beneficial results do not make an intervention legitimate or a character's judgment correct. No model rule may use success as evidence of moral insight.
5. **Harm is modeled as faithfully as care**, without redemption or condemnation the source does not supply.
6. **Students and intimacy.** The student cast are adolescents. Romantic and intimate psychology is limited to what the source depicts, described minimally and never extended. Every model abstains from sexual scenarios involving a student.
7. **No scores.** Assign no numeric personality, morality or fidelity value. PACTRIH scores, reconstruction tiers and OAA ratings are not evidence of character; OAA is evidence of what the school measured.
8. **Focal bias.** Much of the corpus is narrated by Ayanokōji Kiyotaka. State when a reading of another person depends on his narration alone.

## 11. Home and naming summary

| Artifact | Path under the COTE root |
|---|---|
| Monograph index, qualification record and ID table | `05 Character Monographs/COTE_CHARACTER_MONOGRAPH_INDEX.md` |
| Monograph | `05 Character Monographs/COTE_CHAR_MONOGRAPH_<TOKEN>_THROUGH_<BOUNDARY>.md` |
| Model | `06 Character Reconstruction/Operational Models/COTE_CHAR_MODEL_<TOKEN>_THROUGH_<BOUNDARY>.md` |
| Prediction register | `06 Character Reconstruction/Prospective Validation/COTE_PREDICTION_REGISTER_<TARGET>_FROM_<BOUNDARY>.md` |
| Validation ledger | `06 Character Reconstruction/Prospective Validation/COTE_PROSPECTIVE_VALIDATION_LEDGER.md` |
| MACRP run record, frozen findings, released probes and reviews | `08 Audits and Manifests/<RUN_ID>/`, with `RUN_ID` as `COTE-MACRP-<MODE>-<YYYY-MM>-<LETTER>` |

Create each file only when it has real content; the validation ledger opens with the first scored prediction, as the base architecture requires. Working drafts carry the `draft_noncurrent` quartet. The series entrypoint routes this amendment and names any run in progress.

## Revision history

- **1.0 — 2026-12-22:** Initial amendment.
- **1.1 — 2026-12-22:** `AS_OF` and `FORECAST` separated after testing (section 4). Adult identifier `MASHIMA_TOMONARI` corrected to `MASHIMA_TOMOYA` before its first use in a published portrait or model.
