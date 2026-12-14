---
study: PACTRIH_ETHICAL_TOPOLOGY
artifact_type: assessment_protocol
scope: ELIGIBILITY_SCREENING_AND_INDEPENDENT_ASSESSMENT
generation: V1.0
status: active_provisional
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Eligibility screening and independent assessment

This protocol decides whether a character may be scored, and how. The seven
constructs and the 0–10 ordinal scale stay as defined in the
[scoring protocol](SCORING_PROTOCOL.md). Scores already in
[the CSV](../data/pactrih_scores.csv) are unaffected. A run that finds no
character ready to score has done its job.

Method version: `PACTRIH-ASSESSMENT-1.0`. Records cite this string.

## 1. Define the profile first

A profile is one person, in one continuity, over one stated period or
operational state. Its ID is `<analysis_subject_id>~<profile-slug>`.

- Use the discovery registry's `analysis_subject_id` when the subject is
  enrolled. Otherwise use the same form and record `NOT_ENROLLED`. Screening
  never creates or edits a discovery row.
- Assess only individual fictional characters. Factions, historical agents and
  collective subjects need a separately approved method.
- Keep adaptations, routes, timelines and alternate selves apart. If a player
  chooses the conduct, describe the authored role and list what varies.
- If the CSV or a screening already covers this subject, say how the new profile
  differs. A new label for the same scope is a duplicate. The orchestrating
  context makes this check, because the screener does not see the CSV.
- Conduct outside the profile's period may mark its boundary. It supports no axis.

## 2. Screen for evidence, without scores

The screener reads current repository analysis at one exact `main` commit and
records findings in words. **Screening never proposes, hints at or ranks a
score.** The screener does not open the CSV, the atlas or the dossiers.

### Gates

| Gate | Pass when | Fail when |
| --- | --- | --- |
| E1 Identity and scope | Person, continuity, medium, period and unit are each definite | Two versions or periods would have to be merged |
| E2 Evidentiary authority | Every item is current on `main` and traces to located conduct | The case rests on noncurrent files, unmerged branches, reputation, wikis or model memory |
| E3 Ethical agency | Enough choices were voluntary and informed, with a real alternative | Conduct is mainly coerced, compelled, uninformed or untested |
| E4 Construct coverage | Each axis has located support and its own limits | An axis would have to be filled by impression |
| E5 Discrimination | The evidence separates this profile from plausible rival readings | Two substantially different profiles fit equally well |

Use `PASS_WITH_LIMITS` when a gate holds but a stated condition narrows what the
profile can claim. Any such gate makes the profile at best
`ELIGIBLE_WITH_LIMITS`.

E2 deserves care. A discovery row, a monograph's existence or a reconstruction
grade shows where to look; none shows that the evidence suffices. When several
files retell one scene, that is one observation. If a current ledger rests on a
reading that has since become noncurrent, cite the ledger, not the reading, and
pass E2 with limits.

E3 deserves the same care. Someone who never had power over anyone has not shown
restraint. Record such circumstances as untested.

### Axis questions

| Axis | Evidence that can support it | Not enough alone |
| --- | --- | --- |
| P | Conduct that treats someone as mattering apart from their use | Warmth, politeness, accurate reading of people |
| A | Response to another's refusal, boundary, consent or different plan | Valuing one's own freedom; kind intent |
| C | Keeping or breaking a norm when that costs something | Stated rules; rules imposed on others |
| T | Choices for ends beyond self and intimates, or a local choice made when a wider end was visibly open to them | A job title; a grand setting; an intense private wish |
| R | Recognizing fault, revising a premise, weighing a rival claim | Intelligence, worry, tactical adjustment |
| I | Using, or declining to use, people as means when that would help | Teamwork, paid work, ordinary requests |
| H | Inflicting, allowing, risking or refusing serious harm, including nonphysical harm | A gentle genre; strength; narrative scale |

For each axis record supporting evidence, contrary evidence, what the evidence
cannot show, and the circumstances never tested. Then choose `SUFFICIENT`,
`SUFFICIENT_WITH_LIMITS` or `INSUFFICIENT`.

- `SUFFICIENT`: more than one located choice bears on the axis, and contrary
  evidence has been weighed.
- `SUFFICIENT_WITH_LIMITS`: the direction is supported, but scale, motive or the
  number of tests leaves it wide. Say which.
- `INSUFFICIENT`: no located choice distinguishes this axis from its opposite.

Violence, politics and public dilemmas are not required. Repeated ordinary
choices about consent, promises, apology, exclusion and favours can support every
axis. For H, everyday evidence supports a bounded reading only when the
character had real chances to hurt, pressure or neglect someone, and the record
says how extreme situations remain untested. What the character did outweighs
what they proposed and others stopped. What others predicted of them is not
their conduct.

### Dispositions

| Disposition | Meaning | May be scored |
| --- | --- | --- |
| `ELIGIBLE` | All gates pass and all seven axes are sufficient | Yes |
| `ELIGIBLE_WITH_LIMITS` | All seven axes are supported, with stated limits that stay attached to the result | Yes |
| `PARTIALLY_SUPPORTED` | Some axes are supported and at least one is not | No |
| `DEFERRED_EVIDENCE` | Too little evidence for a bounded profile | No |
| `BLOCKED_AUTHORITY` | Relevant material exists but is not current authority | No |

One supported axis is enough for `PARTIALLY_SUPPORTED`; none means
`DEFERRED_EVIDENCE`. An unsupported axis is never filled by a midpoint, a similar character or a
guess. Supported axes of a deferred profile are kept as prose. Each deferral
names the specific change that would justify another look, with repository paths
where possible.

### Independent eligibility review

A second context, which has not seen the screener's record, reads the same
evidence and reaches its own findings. It then compares the two and argues both
ways: what would make an admission unjustified, and what would make a deferral
too strict. The record keeps both dispositions and the reasoning that settled
them. If the contexts still disagree about whether an axis is supported, adopt
the less permissive finding.

## 3. Score only reviewed, eligible profiles

Three separate contexts take part:

1. The **principal** scores all seven axes from the evidence packet.
2. The **critic** gets the same packet and scores independently before seeing
   any proposed vector.
3. The **integrator** compares them, returns to the evidence, and decides.

`python tools/pactrih_maintenance.py blind-packet --record <screening_id>` prints
the packet. It contains scope and evidence routes and lists what is withheld.
Neither scorer may have screened the same profile.

Each axis records an integer, a rationale, located support, contrary evidence,
the nearest alternative score and why it lost, confidence, limits, and a
comparison with calibration anchors. Anchors show how the scale has been used.
They are never evidence about the new character.

The integrator does not average. Where the two scores or the adopted score
differ, the record says which evidence decided it. A difference of three or more
cannot be adopted with high confidence. Both initial positions are kept
permanently. Agreement is a fact about the evaluators, not proof.

If scoring shows that an axis lacks support, stop. Return to screening and
record a superseding disposition.

### Reporting evaluators

Record what the runtime actually shows: model family, configuration and the
context's inputs, with `NOT_OBSERVABLE` for anything else. Separate contexts of
one model family are `SAME_MODEL_FAMILY`. They can share blind spots, so never
call them human review or cross-provider validation.

## 4. Review evidence changes

`currentness` reports changed files, changed cited sections, lost authority and
new nearby analysis. It cannot tell whether a change matters.

An evidence review answers that, with a reviewer and a separate critic. It
states what changed, which axes it bears on, and one conclusion:

- `NO_MATERIAL_EFFECT` or `SUPPORT_STRENGTHENED`: the state stays, and the
  profile is bound to the newer evidence.
- `REASSESSMENT_REQUIRED`: the state changes, and a full new screening and
  assessment follow. The old scores stay published until a successor is
  accepted.

The test is whether the changed evidence could reasonably change an axis
judgment or the profile's scope. It need not point the other way. A limit that
already existed is not a change, but it leaves less support to absorb one. The
critic reaches a conclusion before opening the reviewer's. When they disagree,
the record keeps both, and real doubt means `REASSESSMENT_REQUIRED`, which costs
a fresh look and moves no score.

A review that binds an inherited score to evidence for the first time must not
claim that the evidence is why the score was given.

Later story events do not correct an earlier profile. If a character changes,
open a separate profile for the later period. Use `ANALYTICAL_CORRECTION` only
when the earlier reading was wrong about its own period.

## 5. Lifecycle

| From | To | Requires |
| --- | --- | --- |
| — | `CANDIDATE` | Eligible screening and a complete independent assessment |
| `CANDIDATE` | `REVIEWED` | `ROUTINE` phase and the release that adds the row, in the same PR. The owner's merge is the decision |
| `CANDIDATE`, `REVIEWED`, `INHERITED` | `REASSESSMENT_REQUIRED` | An evidence review that found the change material |
| `CANDIDATE` | `WITHDRAWN` | A stated reason |
| Any live state | `SUPERSEDED` | A successor that is already `REVIEWED` |

`INHERITED` marks the 100 v12 rows, which record no evidence basis. A candidate
never displaces an accepted score.

## 6. Correcting an inherited row

The first 100 CSV rows are preserved byte-for-byte and several checks depend on
that. A correction cannot be made by editing a row and updating the hash.

The proposed route, which **is not implemented and needs its own review**:

1. Keep the v12 prefix and its pins unchanged.
2. Add a successor overlay that maps an inherited name to one `REVIEWED`
   assessment.
3. Generate the atlas from the CSV plus the overlay, and show both values.
4. Extend the validator to require the overlay to cite the assessment and its
   accepted predecessor, with a test that the prefix is unchanged.

Until then, a reviewed need to change an inherited score is recorded as
`REASSESSMENT_REQUIRED` and reported to the owner.
