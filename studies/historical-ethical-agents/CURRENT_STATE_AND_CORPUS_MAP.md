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

**No one is scored here.** Eight of the 23 already have provisional rows in the PACTRIH dataset. Those rows record no period, evidence or reasons. They stay as published.

**Who made it.** Language models of one family did the research, the writing and every check. Each step was done in a separate session with a task of its own, and every session already knew these people's reputations. These files call such a session a *context*. Where they speak of a researcher, writer, reader, checker, auditor or reviewer, they mean one too, and the *integrator* is the session that directs the study. No person has checked the work against the sources, and no historian has read it.

## Where to start

| To | Read |
| --- | --- |
| See what the owner has decided, and what is open | [Owner decisions](governance/OWNER_DECISIONS.md) |
| See who is covered, and open a dossier | [Research matrix](RESEARCH_MATRIX.md) |
| See what the dossiers show when they are read together | [Comparison](HISTORICAL_COMPARISON.md) |
| Know what could happen to the eight inherited rows | [Legacy register](LEGACY_REVIEW_REGISTER.md) |
| Know what the evidence could support for the 15 new people | [Candidate register](CANDIDATE_REGISTER.md) |
| Understand how sources are read | [Research method](HISTORICAL_RESEARCH_METHOD.md) |
| Know where evidence is kept and what depends on what | [Architecture](HISTORICAL_SYNTHESIS_ARCHITECTURE.md) |
| Review the proposed scoring rules (draft, not in force) | [Assessment protocol](HISTORICAL_ASSESSMENT_PROTOCOL.md), with two [rules in full](governance/PROPOSED_SCORING_RULES.md) |
| See how a person is described without numbers (allowed for two people first) | [Reading procedure](HISTORICAL_READING_PROCEDURE.md), and a [dry run on an invented person](governance/READING_DRY_RUN.md) |
| Follow open problems in the constructs | [Method questions](governance/METHOD_QUESTIONS.md) |
| Read what separate reviews found wrong with the method | [First](governance/METHOD_REVIEW_01.md) and [second review](governance/METHOD_REVIEW_02.md), with the [first](governance/METHOD_REVIEW_01_RESPONSE.md) and [second response](governance/METHOD_REVIEW_02_RESPONSE.md) |
| Read how the draft rules did on invented cases | [First](governance/METHOD_REVIEW_03.md), [second](governance/METHOD_REVIEW_04.md) and [third trial](governance/METHOD_REVIEW_05.md), each with an answer beside it |
| See how reliable the checks of the dossiers are | [Tests of the checks](governance/TESTS_OF_THE_CHECKS.md) |
| Look up how the 23 names were fixed | [Names](governance/NAMES.md) |
| See what the dossiers could test in other models (put off, so none may be used now) | [Handoff](CROSS_MODEL_HANDOFF.md) |
| Choose later people, or keep the corpus current | [Expansion and continuity](governance/EXPANSION_PLAN.md) |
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
  readings_in_words: ALLOWED_FOR_TWO_PEOPLE_FIRST
  assessment_protocol: DRAFT_NOT_ADOPTED
  formal_screening_or_scoring: NOT_AUTHORIZED
```

The lock is `CLOSED`, and no next operation is named, because the study admits no narrative source. Historical research has its own state, explained in [Section 5 of the architecture](HISTORICAL_SYNTHESIS_ARCHITECTURE.md#5-reading-contract).

## Tranches

| Tranche | Subjects | Why together |
| --- | --- | --- |
| 1, pilot | Socrates, Mill, Johnson | The hardest tests of the method: a person known only through others, a philosopher who also held office, and a president with a vast archive |
| 2 | Lincoln, Deng, Thatcher | Governing leaders with large bodies of their own words |
| 3 | Nasser, Castro, Amin, Hitler | Personal rule, where official records mislead most |
| 4 | Confucius, Han Fei, Ashoka, Marcus Aurelius | Ancient evidence: compiled sayings, attributed essays, inscriptions, private notes |
| 5 | Aquinas, Ibn Khaldun, Machiavelli, Wang Yangming | Large written works beside uneven records of conduct |
| 6 | Kant, Wollstonecraft, Nietzsche | Modern authors with letters and early biographies |
| 7 | Arendt, Fanon | Works in copyright and restricted archives |

All 23 people shaped the method while it was being used. None can be presented as an unseen test of it.

## Checkpoint

| Item | State |
| --- | --- |
| Dossiers | 23 of 23 closed. Every dossier was audited and checked by contexts that had not written it. All of them belong to one family of language models |
| Errors that are left | On 1 January 2027 a random sample found that 14 of 69 claims would have misled a reader. Every monograph was then read whole beside its ledger and its sources, and 2,501 changes were entered. In a second sample, drawn after that, it was still 8 of 69, and the study allows one in ten. What the sample showed is corrected, but the rest of the corpus probably holds faults at about the same rate on average. Single dossiers can lie far from it: when all claims on two people were tested on 2 January 2027, 40 of 123 on Hitler would have misled, and 4 of 74 on Ashoka. Both are mended ([tests of the checks](governance/TESTS_OF_THE_CHECKS.md#6-what-did-the-test-before-use-find)). There is no further full round. The claims on a person are tested before that person is described or scored ([D12](governance/OWNER_DECISIONS.md#d12-a-further-round-of-checks)) |
| Method and architecture | Research method 1.13, architecture 1.2. Two separate reviews and three trials of the wording on invented cases, all answered |
| Assessment protocol | Draft 0.11, not in force. Readings in words have a procedure of their own, which the owner has allowed for two people first (D2). Numbers need decisions D6, D7 and D9, and then scoring trials on invented cases |
| Screening and scores | None. No inherited value was known to anyone who researched, wrote or audited a dossier. On 1 January 2027, after the dossier on Hitler was closed, the owner told the integrator the values of Hitler's row; since then the integrator has entered 20 changes of wording in the monograph on him, 13 in his files after the first random test, 173 after the whole reading, 10 after the second test and 502 after the test before use, which others had worded and judged. Its own words there are half a sentence in one ledger entry (HIT-C066), taken from the monograph, and notes on these checks. Readers who knew no value compared the changed wording. Only the last of these rounds changed a grade: the certainty of three claims ([register](LEGACY_REVIEW_REGISTER.md)) |
| Evidence given up over copyright | Claims on Nasser, Castro, Deng and Thatcher had lost evidence, and seven findings of the audit on Amin had been left out in whole or part, because the evidence had been read in books that private persons had put online. On 2 January 2027 the owner allowed such books as long as they are cited ([D10](governance/OWNER_DECISIONS.md#d10-works-in-copyright)). The books were then read again, and the evidence is back in all five dossiers. In all, 93 claims changed, two that had been taken out returned, and five on Amin are new. Six grades of certainty rose and none fell, but one of the two claims that returned is now graded weak and had been well supported before (NAS-C085). One reader tested every change at the page, and another compared with the page what the first had worded ([what they found](governance/TESTS_OF_THE_CHECKS.md#7-what-did-the-tests-of-the-returned-evidence-find)) |
| Publication | One draft PR from the branch `studies/historical-ethical-agents`. On 2 January 2027 the owner agreed that corrections are pushed to it when they are finished ([D4](governance/OWNER_DECISIONS.md#d4-publication)). PR #1298 and PR #1311, which keep the character agents out of this folder, were merged on 2 January 2027 |
| Reviews of the draft PR | Two were posted on 2 January 2027. The first advises the owner to take the corpus as provisional, to keep scores on hold, and to have the missing evidence put back first. It criticizes one sentence on Johnson in the [comparison](HISTORICAL_COMPARISON.md#35-self-examination-and-harm-r-and-h), which is corrected, and it asks that whoever writes a reading in words not see how the dossier had sorted the claims by question, which has been the rule since version 0.8 of the [reading procedure](HISTORICAL_READING_PROCEDURE.md#3-the-packet). It also proposes a test for errors that lean one way, by another family of models. That belongs to D11, which the owner has put off. The second found that the PACTRIH assessor would list files of this study as leads, and PR #1311 has since prevented it ([D5](governance/OWNER_DECISIONS.md#d5-character-agents)). The page of the PR names one inherited value of Hitler, so no session that reads, describes or judges people may open it |
| Next, by the study | The claims on Hitler and Ashoka have been tested at their sources and mended. Facts, groups of people and affairs that these two dossiers lacked are being added, and then the two are described in words. The two texts are pushed only after the owner has read them |
| Next, by the owner | Merge this study, and read the two texts when they are ready. On 2 January 2027 the owner [answered eight questions](governance/OWNER_DECISIONS.md) and put two of them off: a label for the inherited rows (D8), and test cases and outside readers (D11). The others matter only if scores are wanted |
| Next, if scores are wanted | Scoring trials on invented cases, then the inherited rows, then others whose evidence allows a score ([order of work](governance/EXPANSION_PLAN.md#4-keeping-the-corpus-sound)) |
