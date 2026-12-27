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

Frontier: end of V02. Detailed rows: [V01–V05 partition](ledgers/HQ_ACTION_STATE_V01_V05.md). Locators below are V02 unless marked.

**Situation.** All four first-years are members of Karasuno's club. The three-against-three was won 25–23, 25–21, and the practice match against Aoba Jōsai 13–25, 25–22, 25–23 (a Tuesday). Kageyama set because the opposing school required it (HQ-G-0007); who sets in official matches is undecided. The Inter-High qualifiers are near. There is no coach, and Takeda is asking someone called Ukai (i0190). Nishinoya came back to the gymnasium the day after the match.

**The pair's attack.** Kageyama fits the toss to Hinata's run, jump and swing, and Hinata does not follow the ball. In the cases drawn it succeeds when the ball reaches Kageyama under control and the toss is accurate (i0009–i0015, i0020–i0025, i0107–i0109). It fails when the toss is inaccurate (i0017, i0103–i0106). It also draws the block away from Tanaka (i0031–i0032, i0114–i0116). Earlier tosses to Hinata, in V01, failed for want of a shared timing (HQ-A-0007, HQ-A-0008).

**Defence.** Hinata can slow a spike by touching it (i0064, i0148–i0149). Hinata and Tsukishima receive badly, and strong serves aimed at one player cost points until Sawamura covers more floor (i0138–i0146). Nishinoya, who can receive, has not yet played with the team (i0194–i0196).

| Who | Knows | Does not know |
|---|---|---|
| Hinata | Kageyama's “we” and part of his quarrel with Kindaichi (HQ-K-0013) | That Kageyama overheard him at lunch in V01 (HQ-K-0004); that Kageyama never thought of replacing him |
| Kageyama | That Hinata was afraid; that Hinata overheard the quarrel | What Hinata feared (HQ-K-0011); that he was called the “strongest ally” (HQ-K-0005) |
| The pair | Told by Takeda what Sawamura hoped for them | Uptake doubtful (HQ-K-0009) |
| Sawamura | That the team is not yet enough; believes that Sugawara and Tanaka helped the pair | Dawn practice: UNRESOLVED (HQ-K-0010) |
| Karasuno's seniors | Why Nishinoya was suspended and who else is missing (HQ-K-0014) | That a former teammate had told the coach that they had reached their limit with Kageyama (HQ-K-0012), so far as shown |
| Reader | Irihata's guess about Kageyama, which the pair do not hear (HQ-K-0015); that Kageyama believes the last toss of the V01 final was refused (HQ-K-0003) | Whether the teammates agreed to it |

**Open.** What do several hitters and a better reception change? Will Kageyama adapt to others as he does to Hinata? Does Hinata's freedom from watching the ball become judgement (HQ-D-0007)? Why did Kageyama toss on Thursday in V01 (HQ-CD-0002)?

## Administrative gaps

| Administrative gap | Initial state | Effect | Closure |
|---|---|---|---|
| HQ-AA-001 | CLOSED for V01 and V02 (`HQ-TX-0001`, `HQ-TX-0002`); open for later volumes | Rows warranted only within accepted volumes | Authorized page inspection and full reading |
| HQ-AA-002 | Page map and segmentation verified for V01 and V02; exact panel timing stays unverified | No invented event phases, results or chronology | Exact page map and source-grounded temporal analysis, volume by volume |
| HQ-AA-003 | Collective and institutional responsibility not evidence-established | Specialist domains remain anticipated | Recurring evidence and role-gap review |

| History ID | Date | Operation | Result |
|---|---|---|---|
| HQ-AH-001 | 2026-11-07 | Initialized causal, timing, knowledge and group schemas | Zero narrative state rows; full causal prose remains mandatory |
| HQ-AH-002 | 2026-12-26 | Opened for run HQ-RUN-20261226-COL-V01-V45 | Accepted rows go to five-volume partitions `ledgers/HQ_ACTION_STATE_Vaa_Vbb.md`; this file keeps schemas, rules and the compact current view |
| HQ-AH-003 | 2026-12-26 | Volume 01 integrated under `HQ-TX-0001` | Action, time, knowledge, group and cause rows in the V01–V05 partition; current view opened |
| HQ-AH-004 | 2026-12-26 | Volume 02 integrated under `HQ-TX-0002` | Action, time, knowledge, group and cause rows in the V01–V05 partition; current view rewritten |
