---
title: "Haikyu!! — Collective Action and State Ledger"
artifact_id: HQ_ACTION_LEDGER
artifact_type: collective_action_state_ledger
version: "1.1"
status: canonical
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
authority_generation: HQ-INITIAL
authority_scope: "INITIAL-generation register rules and current view, plus the rows accepted through the frontier recorded in CURRENT_STATE_AND_CORPUS_MAP.md"
source_boundary: "Japanese colour-edition main V01–V45 in accepted order; the admitted frontier is stated in CURRENT_STATE_AND_CORPUS_MAP.md. 10th Chronicle and Final Guidebook are a separately admitted lane"
created: 2026-11-07
last_updated: 2026-12-26
---

# Collective action and state ledger

## Responsibility

Preserve how individual perceptions and choices relate to collective outcomes, depicted time and group constraints. This is not a results table. No activity phase, institution, group, event or character state is established at INITIAL.

## Schemas

| Register / key | Required fields |
|---|---|
| Action movement `HQ-A-nnnn` | Exact witness/frontier; source-established movement and actors; entering conditions; perception/appraisal; options/constraints; choice/non-action; coordination; shown consequence; omitted links; rival cause; evidence and full reading |
| Temporal relation `HQ-T-nnnn` | Page/panel positions; disclosure order; depicted order/simultaneity/replay hypothesis; phase/time constraint if source-established; supporting/contrary evidence; alternatives; confidence |
| Knowledge `HQ-K-nnnn` | Subject/group member/narrator/reader position; proposition; known/believed/reported/unknown status; acquisition route/time; audience; who lacks it; evidence; prospective/retrospective mode |
| Group/institution `HQ-G-nnnn` | Source-established group; membership/role boundary; rule versus custom versus testimony; resource/access conditions; observed practice/enforcement; exceptions; collective versus individual interest; change evidence |
| Causal dependency `HQ-CD-nnnn` | Outcome/question; proposed contributing action/information/resource; necessary/sufficient/correlated/unknown relation; counterfactual/rival; evidence limits; claim versions and downstream effects |

Store exact state as witness/version + admitted frontier + disclosure + depicted-time constraint + knowledge + role/resources + directed relationship links. Unknowns remain explicit. Scores, techniques, rules and positions enter only if inspected pages establish them; external knowledge cannot populate a missing cell.

## Analytical and update rules

The full reading develops each mechanism and its alternatives. The ledger routes that argument. Parallel panels, commentary and reaction inserts require separate temporal inference, not automatic succession. A successful result does not uniquely identify intention, cause or ability; missing motion cannot be reconstructed as direct observation.

At each accepted volume, append new/changed states and explicit inspected no-change findings. Preserve earlier hypotheses and knowledge states; later explanations create linked revisions. Group-level claims require evidence about scope and diversity rather than one speaker's confident assertion.

Checkpoint review retrieves the central action chains, tests plausible alternative contributions and distinguishes individual/collective knowledge. Consequential timing/identity changes trigger claim, character, visual and specialist dependency review. One active sequential owner mutates this ledger; independent checkpoint review can propose changes with evidence.

## Current view

Frontier: end of V01. Detailed rows: [V01–V05 partition](ledgers/HQ_ACTION_STATE_V01_V05.md).

**Situation.** A three-against-three in Karasuno's gymnasium is unfinished: Kageyama, Hinata and Tanaka against Tsukishima, Yamaguchi and Sawamura. The last board read shows 2–1 (i0153). Kageyama has announced that he will fit the toss to Hinata's fastest run and highest jump, and it has not been tried (i0189). If his side loses, he may not set while the present third-years remain. Joining the club is refused to neither (HQ-G-0003).

**Tosses to Hinata so far.** Thursday practice: a high toss, hit cleanly (i0125–i0127). Saturday: Hinata runs and calls, Kageyama redirects, and Hinata only grazes the ball over (i0165–i0168). Planned quick tosses, with Hinata told to match them: three misses, then one touch with a net fault (i0181–i0184). Sugawara's diagnosis: Hinata lacks the skill to match, and the toss wastes his quickness (i0184–i0185). His inexperience remains a rival cause (HQ-A-0005, HQ-A-0007, HQ-A-0008).

| Who | Knows | Does not know |
|---|---|---|
| Hinata | Kageyama was benched, fears an unanswered toss, and envies his ability | That Kageyama overheard him at lunch (HQ-K-0004); Sawamura's hope (HQ-K-0006) |
| Kageyama | That Hinata wants to beat him and does not want to lose any more | That he was called the “strongest ally” (HQ-K-0005); Sawamura's hope |
| Sugawara, Tanaka | Sawamura's hope; the secret dawn practice | None shown |
| Sawamura | The match and Kageyama's fear | Dawn practice: UNRESOLVED (HQ-K-0007) |
| Tsukishima, Yamaguchi | Tsukishima saw the final (i0141) and reports the nickname as rumour (i0159); how much Yamaguchi knew before the match is not shown | The dawn practice, so far as shown |
| Reader only | That Kageyama believes the last toss of the final was refused (HQ-K-0003) | Whether the teammates agreed to it |

**Open.** Does the new toss work, and through whose adjustment? Why did Kageyama toss on Thursday (HQ-CD-0002)? Why is Sugawara heard (HQ-CD-0003)? Rallies between 22 and 24 points at i0034–i0037 cannot be counted (HQ-T-0005).

## Administrative gaps

| Administrative gap | Initial state | Effect | Closure |
|---|---|---|---|
| HQ-AA-001 | CLOSED for V01 (`HQ-TX-0001`); open for later volumes | Rows warranted only within accepted volumes | Authorized page inspection and full reading |
| HQ-AA-002 | Page map and segmentation verified for V01; exact panel timing stays unverified | No invented event phases, results or chronology | Exact page map and source-grounded temporal analysis, volume by volume |
| HQ-AA-003 | Collective and institutional responsibility not evidence-established | Specialist domains remain anticipated | Recurring evidence and role-gap review |

| History ID | Date | Operation | Result |
|---|---|---|---|
| HQ-AH-001 | 2026-11-07 | Initialized causal, timing, knowledge and group schemas | Zero narrative state rows; full causal prose remains mandatory |
| HQ-AH-002 | 2026-12-26 | Opened for run HQ-RUN-20261226-COL-V01-V45 | Accepted rows go to five-volume partitions `ledgers/HQ_ACTION_STATE_Vaa_Vbb.md`; this file keeps schemas, rules and the compact current view |
| HQ-AH-003 | 2026-12-26 | Volume 01 integrated under `HQ-TX-0001` | Action, time, knowledge, group and cause rows in the V01–V05 partition; current view opened |
