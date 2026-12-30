---
study_id: historical-ethical-agents
artifact_id: HEA-OWNER-DECISIONS
artifact_type: decision_requests
scope: OWNER_ONLY_DECISIONS
generation: HEA-V1
status: active_provisional
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
do_not_use_as_literary_evidence: true
canonical_home: studies/historical-ethical-agents/governance/OWNER_DECISIONS.md
---

# Decisions for the owner

Research, audits and monographs continue while these are open. Scoring does not. Nothing here has been decided unless its status says so.

| ID | Decision | Status | Blocks |
| --- | --- | --- | --- |
| D1 | Accept a separate study root and its slug | `OPEN` | Pushing and merging the study |
| D2 | Adopt the historical assessment protocol | `OPEN`, not ready | Any screening or score |
| D3 | Authorize the record and release changes | `OPEN` | Formal records and score releases |
| D4 | Authorize publishing the branch | `OPEN` | Review on GitHub |
| D5 | Keep the character agents out of this root | `OPEN` | Nothing yet |
| D6 | Say where descriptions of the levels come from | `OPEN` | D2 |
| D7 | Choose a rule for divided conduct | `OPEN` | D2 |
| D8 | Decide how inherited rows without evidence are shown | `OPEN` | Nothing |

## D1. Home and slug

**Recommended:** register `studies/historical-ethical-agents/` with branch `studies/historical-ethical-agents`. The [architecture](../HISTORICAL_SYNTHESIS_ARCHITECTURE.md#1-purpose-and-boundary) gives the reasons. The routing descriptor in `.repository/` is the proposal. Links inside the study are relative, so another slug costs one rename.

**Alternative:** a `historical/` folder in the PACTRIH study. It needs no registry row. It would occupy the branch that the recurring assessor uses, and it could not carry its own evaluation hold.

## D2. The assessment protocol

**Recommended: do not adopt it yet.** [A review by a separate context](METHOD_REVIEW_01.md) found that two careful scorers could not be expected to agree under version 0.2. Version 0.3 [answers its findings](METHOD_REVIEW_01_RESPONSE.md), except for two that only the owner can settle, D6 and D7. The order would be:

1. decide D6 and D7;
2. authorize trials on invented cases (Section 7 of [the draft](../HISTORICAL_ASSESSMENT_PROTOCOL.md));
3. adopt the protocol as `PACTRIH-HISTORICAL-1.0` if every axis passes.

Adoption would permit screening and blind scoring of eligible profiles. It publishes nothing.

Two rules are judgment calls that the owner may want to change:

- **Replacement (Section 6).** If any axis differs, the whole sealed vector is proposed, and the owner accepts or declines it. The alternative keeps the old row whole when all seven old values lie inside the credible span. That favours continuity. It also lets a number with no recorded evidence decide what is published.
- **Phases (Section 6).** If the best-evidenced unit is a phase, such as Johnson's presidency, the owner chooses whether it succeeds the inherited row or stands beside it.

## D3. Records and release

Section 9 of the draft lists six changes to schemas, tools and the atlas (A1–A6). They touch guardrail paths, so they belong in their own tranche on `agent/tooling`, with tests and the full gate. **Recommended:** authorize that work when D2 is close. Without it, judgments can be prepared and sealed as noncurrent candidates, and no inherited row can be corrected.

## D4. Publication

Work is committed locally on `pactrih-historical-analysis`. **Recommended:** after D1, publish it as `studies/historical-ethical-agents` and open one PR for the method and pilot, then one PR for each later tranche. None of these carries a score.

## D5. Character agents

The evaluation hold in the entrypoint keeps the PACTRIH assessor and the reconstruction evaluator away. It does not bind the discovery agent, which scans `studies/` for character analysis. **Recommended:** add one line to the discovery policy excluding this root, because its subjects are real people. If the discovery agent enrolled one first, the row would have to be withdrawn.

## D6. Descriptions of the levels

The shared method says what each axis asks. It does not say what separates a 3 from a 6. Fictional profiles were compared with published ones. Historical scorers are not allowed to see those, so for them nothing fills the gap.

**Recommended:** take the descriptions from the shared rubric that is being developed for PACTRIH as a whole (draft PR #1280, not in force), once the owner has settled and adopted it. Real and fictional people would then be read on one scale. This study has not opened that draft.

**Alternative:** write descriptions for historical people here. It would be quicker, and it would create a second scale under the same seven names.

## D7. Divided conduct

Nearly every ruler on the roster treated some people as mattering and others as not. The constructs do not say how that becomes one number. The question can arise on every axis.

| Option | It reads | Weakness |
| --- | --- | --- |
| Best-treated group | What the person was capable of | A tyrant kind to followers reads as humane |
| Group most in the person's power | How power was used on those who could least refuse | One group can decide the whole axis |
| Breadth | How far the conduct reached, across all who were affected | "How far" needs its own description |
| Words only | A separate reading for each group, and no number | Most rulers would have no profile |

**Recommended:** decide after the three-arm trial in Section 7 of the draft, which shows what scorers do with each. Until then the draft applies the last option.

## D8. Inherited rows without evidence

The eight historical rows are on public display and record no evidence, period or reasons. **Recommended:** label them so in the atlas now, whatever is decided about scoring. A stronger step would also leave them out of comparisons, PCA and clusters until they are reassessed. That would move other profiles on the map, so it needs its own release.
