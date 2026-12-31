---
study_id: historical-ethical-agents
artifact_id: HEA-ENTRY
artifact_type: study_entrypoint
scope: HISTORICAL_AGENTS_RESEARCH_PROGRAM
generation: HEA-V1
status: active_provisional
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
do_not_use_as_literary_evidence: true
canonical_home: studies/historical-ethical-agents/CURRENT_STATE_AND_CORPUS_MAP.md
character_evaluation:
  state: HOLD
  reason: These are real historical people under source-critical research; no adopted method admits them to character scoring or reconstruction
  release_when: The owner adopts a historical assessment protocol and names the units it covers
---

# Historical Ethical Agents

This study researches 23 real people, political leaders and thinkers from Zhou China to the twentieth century, from sources that are read and criticized rather than from reputation. It keeps three things apart that popular comparison runs together: what a person did, what they argued, and how others portrayed them. Its dossiers are meant to stand as history. They may later serve as evidence for [PACTRIH](../pactrih-ethical-topology/README.md) comparisons, under a method the owner has yet to adopt.

**No one is scored here.** Eight of the 23 already have provisional rows in the PACTRIH dataset. Those rows record no period, evidence or reasons. They stay in force and unchanged.

## Where to start

| To | Read |
| --- | --- |
| See who is covered and how far each dossier has got | [Research matrix](RESEARCH_MATRIX.md) |
| Understand how sources are read | [Research method](HISTORICAL_RESEARCH_METHOD.md) |
| Know where evidence is kept and what depends on what | [Architecture](HISTORICAL_SYNTHESIS_ARCHITECTURE.md) |
| Review the proposed scoring rules (draft, not in force) | [Assessment protocol](HISTORICAL_ASSESSMENT_PROTOCOL.md) |
| Decide what only the owner can decide | [Owner decisions](governance/OWNER_DECISIONS.md) |
| Follow open problems in the constructs | [Method questions](governance/METHOD_QUESTIONS.md) |
| Find identities, units and links to inherited rows | [Subject registry](registry/subjects.jsonl) |

## State

```yaml
project_initialization:
  status: canonical
  architecture_lifecycle: INITIAL
  governing_method: HISTORICAL_RESEARCH_METHOD.md
  synthesis_architecture: HISTORICAL_SYNTHESIS_ARCHITECTURE.md
  method_status: active_provisional
  source_reconnaissance_complete: true
  required_ledgers_initialized: true
  sequential_analysis_lock: CLOSED
  next_permitted_operation: NONE
historical_research:
  state: active
  basis: owner commission of 2026-12-30
  assessment_protocol: DRAFT_NOT_ADOPTED
  formal_screening_or_scoring: NOT_AUTHORIZED
```

The lock is `CLOSED` because the study admits no narrative source. Historical research has its own state, explained in [Section 5 of the architecture](HISTORICAL_SYNTHESIS_ARCHITECTURE.md#5-reading-contract).

## Plan

| Tranche | Subjects | Why together |
| --- | --- | --- |
| 1, pilot | Socrates, Mill, Johnson | The hardest tests of the method: a person known only through others, a philosopher who also held office, and a president with a vast archive |
| 2 | Lincoln, Deng, Thatcher | Governing leaders with large bodies of their own words |
| 3 | Nasser, Castro, Amin, Hitler | Personal rule, where official records mislead most |
| 4 | Confucius, Han Fei, Ashoka, Marcus Aurelius | Ancient evidence: compiled sayings, attributed essays, inscriptions, private notes |
| 5 | Aquinas, Ibn Khaldun, Machiavelli, Wang Yangming | Large written works beside uneven records of conduct |
| 6 | Kant, Wollstonecraft, Nietzsche | Modern authors with letters and early biographies |
| 7 | Arendt, Fanon | Works in copyright and restricted archives |

The pilot comes first so that faults in the method are found before it is applied widely. All pilot subjects are development cases and can never be presented as unseen tests of it.

## Checkpoint

| Item | State |
| --- | --- |
| Method, architecture, registry | Written |
| Assessment protocol | Draft 0.4, revised after a first review and further dossiers; not ready for adoption |
| Dossiers | Progress for each person is in the [research matrix](RESEARCH_MATRIX.md). Only a dossier marked `CLOSED` is complete |
| Next | Owner decisions D6 and D7 for the protocol; research, audit, synthesis and closing check for each remaining tranche |
