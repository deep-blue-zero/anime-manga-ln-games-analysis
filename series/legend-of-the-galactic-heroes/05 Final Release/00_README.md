---
title: 銀河英雄伝説 / Legend of the Galactic Heroes — Complete Full-Series Synthesis
subtitle: Corpus guide, mature thesis, document map, source policy, and reuse instructions
version: '1.0'
date: '2026-08-11'
source_status_label: Definitive second-pass synthesis complete
governing_architecture: series/legend-of-the-galactic-heroes/00 Frameworks/LOGH_Multi_Document_Synthesis_Architecture_v1.1.md
status: canonical
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
primary_corpus: 田中芳樹『銀河英雄伝説』本伝1–10・外伝1–5
character_evaluation:
  state: HOLD
  reason: 'Independent Japanese reread of the main and gaiden volumes, draft PR #1130'
  release_when: 'The reread is integrated or closed, and the character references it affects are settled'
character_reconstruction_runs:
- run_id: LOGH-MACRP-01
  protocol: governance/source-policies/MANGA_ANIME_MULTI_AGENT_CHARACTER_RECONSTRUCTION_PASS_PROTOCOL.md
  modes: MACRP-T with MACRP-R components; MACRP-F not authorized
  pass_state: completed
  run_record: series/legend-of-the-galactic-heroes/06 Character Reconstruction/LOGH-MACRP-01/LOGH_MACRP_01_RUN_RECORD.md
  held_artifacts: []
  outputs_authority: >-
    Current derived character references under architecture v1.1 Part XII.
    Run drafts, findings and tests remain noncurrent provenance.
  character_directory: "series/legend-of-the-galactic-heroes/06 Character Reconstruction/LOGH_MONOGRAPH_QUALIFICATION_RECORD.md"
  claim_revision_ledger: "series/legend-of-the-galactic-heroes/03 Evidence and Crosswalk/LOGH_CLAIM_REVISION_LEDGER.md"
  discovery_and_evaluation_leads: >-
    The directory lists the 52 profile paths, boundaries and remaining gaps.
    Run record Section 13 identifies the shared tables, evidence changes and test limits.
  next_authorized_action: >-
    None in this run. See the owner decision and closure in Sections 1, 12.2 and 13.
  registration_note: Administrative routing metadata under AGENT_ROUTING Section 8.2; no analytical content of this release is changed
project_initialization:
  status: canonical
  architecture_lifecycle: STABILIZED
  governing_method: series/legend-of-the-galactic-heroes/00 Frameworks/LOGH_Full_Series_Analytical_Method_v1.md
  method_status: canonical
  synthesis_architecture: series/legend-of-the-galactic-heroes/00 Frameworks/LOGH_Multi_Document_Synthesis_Architecture_v1.1.md
  architecture_status: canonical
  source_reconnaissance_complete: true
  required_day_one_infrastructure_initialized: true
  required_ledgers_initialized: true
  required_day_one_infrastructure:
    - series/legend-of-the-galactic-heroes/00 Frameworks/LOGH_Sequential_Reread_Architecture_v1.2.md
    - series/legend-of-the-galactic-heroes/07 Sequential Reread/EDITION.md
    - series/legend-of-the-galactic-heroes/07 Sequential Reread/WITNESSES.tsv
    - series/legend-of-the-galactic-heroes/07 Sequential Reread/SPINE.tsv
    - series/legend-of-the-galactic-heroes/07 Sequential Reread/STATE.md
    - series/legend-of-the-galactic-heroes/07 Sequential Reread/TRANSACTIONS.md
  sequential_analysis_lock: OPEN
  next_permitted_operation: NONE
sequential_execution:
  mode: continuous_sequential
  unit_type: volume
  authorized_start: M01
  terminal_boundary: G05
  committed_high_water_mark: G05
  next_candidate_operation: NONE
  confirmation_between_units: false
  run_state: completed
  evaluation_readiness: PENDING_ANALYSIS
sequential_reread:
  generation: LOGH-SR1
  authorization: Owner-commissioned Japanese reread and diagnostic audit of the existing corpus
  routing: series/legend-of-the-galactic-heroes/07 Sequential Reread/TRANSACTIONS.md
  architecture_supplement: series/legend-of-the-galactic-heroes/00 Frameworks/LOGH_Sequential_Reread_Architecture_v1.2.md
  authority: Operational records for this run only. All analytical candidates await owner review.
  participation: Independent principal, specialist, critic and retrospective auditor under topology section 4.1
  order: M01 through M10, main-only freeze, then G01 through G05 including separate interview paratext
  registration: Administrative routing under section 8.2. Earlier literary and reconstruction authorities retained.
---

# 銀河英雄伝説 / *Legend of the Galactic Heroes*
## Complete Full-Series Synthesis
### Corpus guide, mature thesis, document map, source policy, and reuse instructions

**Complete spoilers for all ten main novels and all five gaiden volumes.**

## 1. What this corpus is

This package is a source-grounded, multi-document analysis of Tanaka Yoshiki’s complete supplied Japanese prose corpus:

- the ten main novels, from 『黎明篇』 through 『落日篇』;
- the four long-form gaiden volumes;
- the five fictional works collected in 『短篇集』;
- and the long Tanaka Yoshiki interview in 『短篇集』, treated strictly as paratext rather than narrative canon.

It is not a plot guide, adaptation summary, character encyclopedia, or collection of isolated political quotations. It reads LOGH simultaneously as:

- political and constitutional fiction;
- military chronicle and strategic novel;
- dynastic and relational tragedy;
- fictional historiography;
- satirical institutional analysis;
- domestic and civic fiction;
- and military science fiction whose technological conservatism preserves the visibility of human judgment.

The sixteen numbered documents divide the work by governing question. Each major subject has a primary analytical home, supported by cross-references and a volume-level evidence ledger. This structure is designed to prevent a single master essay from flattening the differences among character psychology, regime legitimacy, campaign mechanics, moral judgment, Japanese voice, and historical narration.

The original Japanese EPUBs are the evidentiary authority and are **not redistributed** in the delivery archive.

## 2. Mature full-series thesis

*Legend of the Galactic Heroes* is a work about **whether political power can become answerable, transmissible, corrigible, and capable of ending war after institutions have ceased to deserve the ideals they claim**.

Its famous opposition between Reinhard von Lohengramm and Yang Wen-li is indispensable but incomplete if reduced to “autocracy versus democracy.” The two protagonists are coequal and non-symmetrical answers to different failures.

Reinhard begins from an accurate moral and political diagnosis. The Goldenbaum order converts birth into entitlement, talent into humiliation, women into dynastic property, and ordinary people into material for aristocratic life. His revolution destroys hereditary privilege, promotes ability, improves administration, and gives the Empire an energy and justice the old dynasty had long abandoned. Yet his cure joins reform to conquest and makes exceptional personal judgment the final author of political order. He proves that rotten institutions may require transformative agency. He does not prove that transformative ability creates an unlimited right to rule.

Yang begins from a different danger. The Free Planets Alliance retains constitutional and democratic forms while electoral opportunism, patriotic spectacle, war exhaustion, military guardianship, media capture, and bureaucratic fear hollow them out. Yang repeatedly possesses the competence and prestige to seize political control. His democratic significance lies in refusing to infer jurisdiction from superiority. He proves that power can be restrained by a principle its possessor could violate with apparent practical justification. He does not solve the problem of how a decaying republic can survive when its most capable defender refuses to become its sovereign.

The series therefore refuses a simple institutional scoreboard.

- Reinhard wins the galaxy without abolishing Yang’s argument.
- Yang loses the state without making democratic legitimacy meaningless.
- The Lohengramm Empire becomes a real administrative order, but the founder remains its final arbitration mechanism.
- Iserlohn preserves republican principle, but depends upon military emergency, inherited prestige, and a posthumous Yang image he would have distrusted.
- Fezzan controls flows without possessing a legitimate public destination for them.
- The Earth Cult preserves origin as grievance but cannot build a plural future.

The mature political question is not which system always produces better rulers. It is:

> **What arrangement can prevent rulers, soldiers, parties, financiers, priests, and heroes from converting superior capacity into an unanswerable claim over other people’s futures?**

LOGH answers provisionally rather than utopically. Durable politics requires several sources of correction at once:

- lawful and understandable authority;
- public participation or meaningful consent;
- administrative competence;
- distributive justice;
- truthful information;
- professional restraint;
- institutions capable of contradicting leaders;
- succession not dependent on genetic or heroic equivalence;
- and the ability to convert victory into a peace in which a rival political claim may continue to exist.

This is why the final settlement matters more than a final battlefield ranking. Julian cannot conquer the Empire. He can force republicanism to be recognized as a political existence rather than erased as criminal residue. Reinhard does not become a democrat. He accepts bounded plural survival and leaves Hilda freedom to consider constitutional development. The ending does not reconcile monarchy and democracy into one perfect form. It ends the demand that one must destroy the other before history can continue.

The last sentence—`……伝説が終わり、歴史がはじまる。`—therefore names a transfer of responsibility. Reinhard and Yang no longer concentrate the galaxy’s political argument in their persons. Hilda, Julian, Frederica, Mittermeyer, their children, their offices, and later historians must govern, remember, revise, and disagree without relying on irreplaceable legends to settle every question.

## 3. Six outcomes that must remain separate

A recurring error in LOGH analysis is to treat “winning” as one undivided result. This corpus keeps six outcomes distinct:

1. **Tactical victory** — success in an immediate engagement.
2. **Operational success** — achievement of a campaign-level military objective.
3. **Strategic advantage** — improvement of the larger military-political position.
4. **Political control** — ability to govern territory and institutions.
5. **Legal, constitutional, or sociological authority** — recognized title to rule.
6. **Moral and historical legitimacy** — whether the exercise of power can be justified and sustained under later judgment.

Vermilion is the clearest warning. Yang approaches tactical decision against Reinhard; Hilda and the Imperial command system achieve strategic-political decision at Heinessen; the Alliance government retains legal command authority long enough to order cessation; Reinhard gains galactic control; none of those facts alone settles the democratic or moral argument.

The same discipline applies to Westerland, the Alliance coup, the first and second Ragnarok operations, the arrest and rescue of Yang, Reuenthal’s rebellion, Oberstein’s hostage policy, and Shiva.

## 4. Source hierarchy

### Tier 1 — Main-series fiction: `M01–M10`

The ten main novels govern the principal chronology, character arcs, regime transformations, and ending. Later volumes may revise the reader’s interpretation of earlier ambiguity, but they do not erase what characters knew at the earlier point.

### Tier 2 — Gaiden fiction: `G01–G05` fictional works

The gaiden are canonical fiction with different chronological functions. They are read first as local works and then as retrospective revisions of the main series. They deepen prehistory, military ecology, household life, historiography, and the Reinhard–Kircheis and Yang–Iserlohn worlds. They are not permission to project later outcomes into every early scene.

`G05` is internally separated into:

- `G05-DAGON` — 「ダゴン星域会戦記」;
- `G05-SILVER` — 「白銀の谷」;
- `G05-GOLDEN` — 「黄金の翼」;
- `G05-MORNING` — 「朝の夢、夜の歌」;
- `G05-DISHONOR` — 「汚名」.

### Tier 3 — Authorial paratext: `G05-INTERVIEW`

The Tanaka Yoshiki interview can clarify composition history, confirm an already visible pattern, or identify a consciously used contrast. It cannot establish fictional events, override narrative ambiguity, or turn one authorial remark into the work’s final doctrine.

### Non-governing material

Prior chat responses, summaries, adaptation memory, fandom consensus, and general knowledge were used only as hypothesis or retrieval aids. Every load-bearing conclusion in this pass was rechecked against the Japanese prose.

## 5. Evidence labels

The documents distinguish the following claim types:

- **Textual fact:** directly dramatized event or explicit uncontested information.
- **Character belief:** what a person thinks, remembers, or asserts.
- **Narrator assertion:** retrospective statement made by the narrative voice.
- **In-world historiography:** judgment attributed to later historians, biographers, memoirists, journalists, or official records.
- **Strong inference:** conclusion closely supported by converging evidence but not explicitly stated.
- **Interpretation:** literary, political, ethical, or formal reading advanced by this corpus.
- **Counterfactual:** explicitly hypothetical causal test.
- **Value judgment:** normative evaluation, kept distinct from causal explanation.
- **Paratext:** author interview or publication-context evidence outside narrative canon.

A narrator’s confident tone does not remove the need to identify the claim type. LOGH often moves from event to later judgment, counterfactual, irony, and correction within a single paragraph.

## 6. Locator and naming conventions

Stable source codes and chapter locators are defined in `CORPUS_INVENTORY_AND_LOCATOR_MAP.md`.

Examples:

- `M02-C08, Westerland decision sequence`;
- `M05-C07, Vermilion`;
- `M08-C05, Yang assassination corridor`;
- `G04-C09, Yang on historical distance`;
- `G05-INTERVIEW §国家`.

Page numbers are not used because they vary by edition and rendering. A descriptive anchor is a retrieval aid, not a fabricated section title.

Names follow the stable corpus spellings listed in Document 15. Japanese forms are retained when pronunciation, title, address, or political vocabulary is analytically relevant.

## 7. Document map

| No. | File | Primary responsibility |
|---:|---|---|
| 00 | `00_README.md` | Corpus scope, mature thesis, source policy, document map, glossary, and reuse guidance. |
| 01 | `01_SERIES_ARCHITECTURE_CHRONOLOGY_AND_VOLUME_PROGRESSION.md` | Main-series structure, chronology, political phase changes, volume progression, and transition from interstate war to succession. |
| 02 | `02_REINHARD_VON_LOHENGRAMM_CHARACTER_AND_PHILOSOPHY.md` | Reinhard’s psychology, ambition, reform, rule, conquest, relationships, voice, illness, succession, ethics, and historical afterlife. |
| 03 | `03_YANG_WENLI_CHARACTER_AND_PHILOSOPHY.md` | Yang’s formation, historical method, democratic restraint, command, ordinary life, refusal of sovereignty, death, and memory. |
| 04 | `04_RELATIONSHIPS_FAMILY_FRIENDSHIP_AND_POLITICAL_INHERITANCE.md` | Family, friendship, household, grief, contradiction, children, succession, and non-identical inheritance. |
| 05 | `05_IMPERIAL_ENSEMBLE_AND_THE_LOHENGRAMM_ORDER.md` | Imperial supporting cast, differentiated excellence, court/state functions, old-order remnants, and post-founder viability. |
| 06 | `06_REPUBLICAN_ENSEMBLE_AND_THE_ISERLOHN_COMMUNITY.md` | Republican ensemble, civilian courage, logistics, irregular force, Iserlohn civic life, and continuity after Yang. |
| 07 | `07_FEZZAN_EARTH_CULT_AND_THIRD_FORCES.md` | Fezzan, finance, passage, intelligence, Earth Cult, sacred resentment, defectors, liminal actors, and conspiracy causality. |
| 08 | `08_REGIMES_LEGITIMACY_AND_STATECRAFT.md` | Comparative legitimacy, institutions, elite selection, information, civil–military control, administration, succession, and peace. |
| 09 | `09_WAR_COMMAND_LOGISTICS_GEOGRAPHY_AND_MILITARY_TECHNOLOGY.md` | Levels of war, commanders, campaigns, logistics, corridors, fortresses, technology, doctrine, and military-SF placement. |
| 10 | `10_ETHICS_CIVIL_MILITARY_RELATIONS_AND_POLITICAL_VIOLENCE.md` | Obedience, atrocity, coups, occupation, terror, rebellion, hostages, surrender, sacrifice, and answerable necessity. |
| 11 | `11_HISTORIOGRAPHY_NARRATION_JAPANESE_LANGUAGE_GENRE_AND_MOTIFS.md` | Narratorial modes, archive, great-man history, obituary, Japanese voice, titles, genre mixture, motifs, humor, and final line. |
| 12 | `12_GAIDEN_PREHISTORY_PARATEXT_AND_RETROSPECTIVE_REVISION.md` | Two-pass reading of all gaiden fiction and strict separation of the author interview as paratext. |
| 13 | `13_COMPARATIVE_REFERENCE_MATRICES_AND_OPEN_QUESTIONS.md` | Reusable character, regime, command, relationship, ethical, failure-mode, and military-SF matrices; open research questions. |
| 14 | `14_VOLUME_BY_VOLUME_EVIDENCE_LEDGER.md` | Chronological audit spine recording local claims, later revisions, counterevidence, and specialist-document destinations. |
| 15 | `15_JAPANESE_TERMINOLOGY_AND_PASSAGE_INDEX.md` | Exact-language retrieval: names, political/military terms, address registers, narratorial formulas, and short passage anchors. |

## 8. Recommended reading paths

### Complete literary synthesis

`00 → 01 → 02 → 03 → 04 → 05 → 06 → 07 → 08 → 09 → 10 → 11 → 12 → 13`

Use Documents 14 and 15 as audit and retrieval layers while reading.

### Politics and constitutional theory

`00 → 08 → 10 → 02 → 03 → 06 → 13`

### Military strategy and command

`01 → 09 → 02 → 03 → 05 → 06 → 14`

### Character and relationship analysis

`02 → 03 → 04 → 05 → 06 → 07`

### Historiography, Japanese language, and formal analysis

`11 → 15 → 12 → 14`

### Fast comparative reference

`00 → 13`, then follow matrix entries to specialist documents.

### Source verification

`CORPUS_INVENTORY_AND_LOCATOR_MAP → 14 → 15 → original Japanese chapter`

## 9. Primary-home and cross-reference rule

Repeated events appear in several documents only when the governing question changes.

For example:

- Westerland’s **character effect on Reinhard and Kircheis** belongs primarily in 02 and 04.
- Its **revolutionary/statecraft consequence** belongs in 08.
- Its **moral responsibility** belongs in 10.
- Its **retrospective narration and historical labeling** belong in 11.

Cross-references should point to the primary home rather than reproduce the full argument. This is the corpus’s main anti-duplication rule.

## 10. Compact glossary

- **Charismatic arbitration:** a founder personally resolves conflicts among offices, virtues, and elite subordinates that institutions cannot yet settle impersonally.
- **Differentiated excellence:** Reinhard’s ability to recruit unlike forms of talent rather than demand one model of the ideal subordinate.
- **Distributed insufficiency:** the republican succession pattern in which no one can replace Yang, forcing partial competencies to be shared.
- **Non-identical inheritance:** successful succession preserves an ideal without requiring the successor to reproduce the predecessor’s personality or genius.
- **Power of passage:** Fezzan’s and other intermediaries’ ability to move capital, information, people, symbols, and violence across borders.
- **Performance legitimacy:** authority gained through competence, reform, victory, and public benefit rather than inherited title or consent.
- **Republican non-domination:** freedom understood as not living under an uncontrolled master, even a benevolent one.
- **Military guardianship:** the claim that soldiers’ seriousness or competence entitles them to replace civilian political authority.
- **Political conversion of victory:** the process by which battlefield result becomes governance, settlement, recognition, or peace.
- **Dirty hands:** action believed necessary for public purpose that remains morally compromising rather than becoming clean through success.
- **Result bias:** judging a decision only through its known outcome while ignoring the information and alternatives available at the time.
- **Legend:** concentrated public memory that can preserve, mobilize, simplify, or distort.
- **History:** both past process and the later discipline of comparing records, claims, contexts, and consequences.
- **Post-charismatic politics:** governance after the exceptional founder or hero can no longer personally settle conflicts.
- **Bounded plural recognition:** a peace in which a rival political claim survives without requiring total territorial or ideological victory.

## 11. Adaptation boundary

This corpus does not treat the OVA, *Die Neue These*, manga adaptations, games, music, visual direction, voice acting, or adaptation-original scenes as evidence for what the novels establish. Those materials may be examined in a later adaptation study using the prose corpus as the baseline.

Likewise, familiar adaptation dialogue must not be quoted as though it were the novel’s wording. Document 15 exists in part to prevent that leakage.

## 12. Reuse guidance

For future project discussions:

1. Begin with the relevant specialist document rather than reconstructing the whole series.
2. Use Document 13 for cross-series comparison and compact formulations.
3. Use Document 14 when chronology, later revision, or volume-specific evidence matters.
4. Use Document 15 before making a claim that depends on an exact Japanese term or quotation.
5. Return to the original chapter when wording, attribution, or ambiguity is load-bearing.
6. Keep fact, character belief, narrator assertion, historian judgment, inference, and value judgment separate.
7. Treat open questions in Document 13 as invitations to further analysis, not defects to be silently closed.

## 13. Final orientation

The corpus’s most compact conclusion is this:

> **Reinhard demonstrates why history sometimes demands transformative power. Yang demonstrates why transformative power must not become its own title to rule. The series’ future belongs to successors and institutions capable of preserving both insights without requiring either man to return.**

The value of LOGH lies in refusing to make that future easy. Competence can justify trust without creating consent. Democracy can possess superior legitimacy while producing terrible government. Autocracy can deliver reform without becoming self-authorizing. Loyalty can be humane, servile, constitutional, or catastrophic. Military victory can preserve a people, destroy a republic, found a state, or fail to make peace. Historical memory can resist domination while manufacturing new idols.

The legend ends because the heroes die. History begins because everyone else must live with what they made.
