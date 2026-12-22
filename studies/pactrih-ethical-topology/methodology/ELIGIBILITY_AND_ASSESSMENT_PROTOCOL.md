---
study: PACTRIH_ETHICAL_TOPOLOGY
artifact_type: assessment_protocol
scope: ELIGIBILITY_SCREENING_AND_INDEPENDENT_ASSESSMENT
generation: V1.2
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

Method version: `PACTRIH-ASSESSMENT-1.2`. Records cite this string, and the queue
reads it from this line. The [changelog](../CHANGELOG.md) says what each version
changed.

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
score.** Withhold the CSV, inherited successor history, atlas and dossiers.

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
restraint. Record such circumstances as untested. This rule guards A, I and H,
where a reading can depend on a chance not taken. What a character repeatedly
gives effort to is conduct, not a missed chance, so it is judged under T.

### Axis questions

| Axis | Evidence that can support it | Not enough alone |
| --- | --- | --- |
| P | Conduct that treats someone as mattering apart from their use, in ordinary or extreme settings | Warmth, politeness, accurate reading of people |
| A | Response to another's refusal, boundary, consent or different plan, including everyday ones | Valuing one's own freedom; kind intent |
| C | Keeping or breaking a promise, duty, loyalty or principle when that costs something. No law or creed is needed | Stated rules; rules imposed on others |
| T | The ends that organize the character's effort, commitments and decisions. See "Reading T" | A job title; a grand or quiet setting; a genre; an intense private wish |
| R | Recognizing fault, revising a premise, weighing a rival claim. Plain words or changed conduct can show reconsideration when the evidence links them to the claim at issue | Intelligence, worry, tactical adjustment |
| I | Getting an outcome by managing people, or declining to when it would have helped. See "Reading I" | Teamwork, paid work, ordinary requests, favours openly returned |
| H | Knowingly inflicting, allowing, risking or refusing serious harm, including nonphysical harm | A gentle genre; strength; narrative scale; an unforeseen result or poor judgment |

For each axis record supporting evidence, contrary evidence, what the evidence
cannot show, and the circumstances never tested. Then choose `SUFFICIENT`,
`SUFFICIENT_WITH_LIMITS` or `INSUFFICIENT`.

- `SUFFICIENT`: more than one located choice bears on the axis, or for T a
  pattern across contexts, and contrary evidence has been weighed.
- `SUFFICIENT_WITH_LIMITS`: the direction is supported, but scale, motive or the
  number of tests leaves it wide. Say which.
- `INSUFFICIENT`: the located conduct fits quite different readings of this axis.

Violence, politics and public dilemmas are not required. Repeated ordinary
choices about consent, promises, apology, exclusion and favours can support every
axis. For H, everyday evidence supports a bounded reading only when the
character had real chances to hurt, pressure or neglect someone, and the record
says how extreme situations remain untested. Identify what the person knew at
the time, which harm they accepted or refused for which end, and what was at
stake for the people involved given their established values. A consequence the
analyst can foresee need not have been accepted by the character. What the character
did outweighs what they proposed and others stopped. What others predicted of them is not
their conduct.

### Reading T

T asks what a life is organized around. Two kinds of evidence can answer it:

- **Orientation:** the ends that repeatedly direct effort, commitments,
  relationships and decisions.
- **Priority under conflict:** which end wins when ends compete, and at what cost.

Either can support the axis. A conflict often gives a sharper reading and more
confidence. Having none is a limit to record, not a reason to fail the axis.

| What the record shows | T |
| --- | --- |
| Broad coverage, and the character's ends stay with self, family, friends or their own circle | Supported: a local orientation |
| Broad coverage, and sustained effort for something past that circle, such as knowledge, a craft, a community, the public, an institution or a cause | Supported: a wider orientation |
| Narrow coverage, so what the character cares about is largely unknown | `INSUFFICIENT` |

**Show the coverage first.** Absence of a wider end is informative only when the
record gives a real chance to see what matters to the character. Name the
separate contexts or periods it covers, commitments the character took up or kept
of their own accord, and what they treat as worth effort or sacrifice. If you
cannot, coverage is narrow, however many scenes there are. A few scenes are enough
only when separate contexts show the character's ends directly, and then the
finding is `SUFFICIENT_WITH_LIMITS`.

A single role can contain distinct choices. Test whether the episodes provide
independent evidence of what matters, or repeat the same assignment and leave
the same rival motives open. Neither private scenes nor a second job are required.
A mixture requires evidence for both ends. Inability to distinguish them does
not establish a mixture.

Keep these apart:

- Wide is not good, and local is not lacking. A cruel cause is wide. A devoted
  household is local.
- Ambition, fame and mastery are personal ends, unless the character treats the
  work, its tradition or its public as mattering beyond their own standing.
- Personal and wider ends often share one piece of work, as in art or a trade. Such
  a mixture is a supported reading between the two. Do not force a choice.
- An assigned or built-in purpose counts only as far as conduct follows it.
- A post is not an orientation. What someone does beyond its duties, or keeps up
  when it costs them, can show one.
- Work for a group of one's own friends is local, unless the record shows concern
  for people or a purpose outside it.
- Genre is never evidence. A quiet story does not make its people local, and a war
  does not make them wide.
- An unresolved motive in one incident matters only if settling it would change the
  overall reading. Try each answer and say what happens.

The finding covers the profile's period only. Record untested extremes and later
commitments as limits on what it claims.

| Example | T |
| --- | --- |
| A baker is followed at work, at home and on holiday for years. Every effort they choose goes to family and regulars. No public question ever arises | Supported, local |
| A botanist records one valley's plants for decades, unasked and unpaid. Nothing forces a choice | Supported, wider |
| A ship's cook is cheerful and able in a handful of galley scenes. Nothing shows what else they want | `INSUFFICIENT` |

### Reading I

I asks how far people are handled as means. Identify whose action it was, whom
they used or could have used, the objective and how that person's participation
helped secure it. Apply the same sufficiency and discrimination tests as above.
Separate occurrence from magnitude, recurrence, deliberateness and ethical weight.
A small instance can be informative in an ordinary setting. Gain, malice and
power are unnecessary.

- **Counts:** arranging another person's decision without telling them; drawing on
  a debt, affection, trust or guilt to get an outcome; steering someone for their
  own good; treating someone's participation mainly as a resource; holding back
  from any of these when it would have helped.
- **Does not count alone:** cooperation, paid service, openly returned favours,
  asking for something.
- **Carries little weight:** blaming oneself later for a use that is not shown; a
  plan not carried out; what a group did; an act whose motive could as easily be
  candid.

**A low reading needs real openings.** It is supported when the character had
several chances to manage someone, through rank, affection, a debt or a secret, and
asked openly, told the truth or took no for an answer instead. Name the openings.
Candour from someone who had none is untested, so it does not support the axis.

Disclosure can reduce deception while leaving leverage intact. A late disclosure
alone establishes neither concealment nor use. For example, a missed invitation
can leave a colleague without a say. Enlisting the colleague through a deliberate
false pretext also shows how the organizer used that person to achieve an end.
Deception done as a job still counts. Record the orders as a limit. Steering someone can bear on both A and I. Say which part
supports which.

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
where possible. Ask only for evidence the axis needs. Do not wait for a crisis
that the axis does not require.

### Independent eligibility review

A second context, which has not seen the screener's record, reads the same
evidence and reaches its own findings. It then compares the two and argues both
ways: what would make an admission unjustified, and what would make a deferral
too strict. The record keeps both dispositions and the reasoning that settled
them.

If the contexts still disagree about an axis, name the kind of disagreement:

| They disagree about | Settle it by |
| --- | --- |
| A fact | Returning to the cited file |
| What the axis asks | Applying this protocol's text, whichever way it points. If the text does not settle it, defer and report the question to the owner |
| Whether the conduct is enough | Adopting the less permissive finding, and naming the missing evidence |

The last row is a safeguard for real doubt about evidence. It never settles a
fact or a question of meaning, and it is not itself a reason.

## 3. Score only reviewed, eligible profiles

Three separate contexts take part:

1. The **principal** scores all seven axes from the evidence packet.
2. The **critic** gets the same packet and scores independently before seeing
   any proposed vector.
3. The **integrator** compares them, returns to the evidence, and decides.

`python tools/pactrih_maintenance.py blind-packet --record <screening_id>` prints
the packet. It contains scope and evidence routes and lists what is withheld.
Neither scorer may have screened the same profile.

Each axis records a score, a rationale, located support, contrary evidence,
the nearest alternative score and why it lost, confidence and limits. The
integrator adds a comparison with calibration anchors, which are published
profiles that the blind scorers do not see. Anchors show how the scale has been used.
They are never evidence about the new character.

### Whole and half points

A score runs from 0 to 10 in steps of 0.5. Whole numbers remain the
principal calibration anchors. Either scorer may propose a half point from the start, and neither needs to. Follow the
[rules and examples in the scoring protocol](SCORING_PROTOCOL.md#scale-and-resolution).
Every half point that a scorer proposes or the integrator adopts carries an
`intermediate_basis`, which says why neither adjacent whole score fits. A whole
score has none. The alternative may be whole or half. It is the credible rival, so
it is not always the nearest step, and its own reason for losing is enough.

Write whole scores as `5`, never `5.0`.

| Method version of the record | Scores allowed |
| --- | --- |
| `PACTRIH-ASSESSMENT-1.0`, `PACTRIH-ASSESSMENT-1.1` | Whole numbers from 0 to 10 |
| `PACTRIH-ASSESSMENT-1.2` | 0 to 10 in steps of 0.5 |

An earlier whole score is not a rounded half point. Its evaluators had no finer
choice, and nobody may infer one for them. It changes only through a new
assessment of evidence.

### Integration

The integrator does not average. For each axis where the two scores differ,
first name the kind of disagreement in `reconciliation.disagreements`. The first
three can occur together. The last stands alone.

| Kind | They differ about | Settle it by |
| --- | --- | --- |
| `EVIDENTIARY` | What happened, what the character knew, or which conduct counts as evidence | Returning to the cited files |
| `INTERPRETIVE` | What the agreed conduct means | Arguing both readings from the evidence. If neither wins, adopt the better supported one, keep the other as the alternative and lower the confidence |
| `CALIBRATION` | Where on the scale the agreed conduct belongs | Comparing with the axis definition, then with published profiles |
| `RESOLUTION_LIMIT` | Nothing but the step. The scores are at most one point apart, and both rationales describe the same place between them | A half point, if it meets every rule for one. Quote the words in each rationale that place the character there |

A half point between the two positions needs `CALIBRATION` or `RESOLUTION_LIMIT`,
and its own `intermediate_basis`. So does a whole score between two half points,
except that it has no `intermediate_basis`. Neither can settle a dispute that is only about
facts or meaning. If settling the facts or the reading still leaves conduct that
sits between two whole scores, say so and add `CALIBRATION`. Naming a kind is not
a reason. A half point that neither scorer proposed needs the same care even when
they agree with each other: say what in the evidence both of them passed over.

An adjudicator who reopens an axis follows the same rules. If the decision is a
half point, the adjudicator also supplies its `intermediate_basis` and says which
kind of disagreement remains, and the record is updated to match.

Where the two scores or the adopted score differ, the record says which evidence
decided it. A difference of three or more cannot be adopted with high confidence.
Both initial positions are kept permanently. Agreement is a fact about the
evaluators, not proof.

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
| `CANDIDATE` | `REVIEWED` | `ROUTINE` phase and the release that publishes the assessment, in the same PR. The owner's merge is the decision |
| `CANDIDATE`, `REVIEWED`, `INHERITED` | `REASSESSMENT_REQUIRED` | An evidence review that found the change material |
| `CANDIDATE` | `WITHDRAWN` | A stated reason |
| Any live state | `SUPERSEDED` | A successor that is already `REVIEWED` |

`INHERITED` marks the 100 v12 rows, which record no evidence basis. A candidate
never displaces an accepted score.

## 6. Correcting an inherited row

Keep the v12 prefix and its import pins unchanged. The
[successor history](../data/inherited_successors.json) records each accepted
review of an inherited character. To reassess the same profile, follow these steps.

1. Identify the bound character in the baseline ledger. Keep its profile ID,
   subject ID and exact CSV name. Report an unbound identity for separate
   resolution. The original identity link establishes no source boundary.
   State the period and continuity the new evidence supports.
2. Apply §4 to the latest published assessment, or the baseline for a first
   correction. Cite the material review in a transition to
   `REASSESSMENT_REQUIRED`. The last published scores remain in effect.
3. Screen afresh under the current method after the flag. Supersede any prior
   screening of this profile and explain differences from other profiles of
   the subject. A deferral leaves the flag open. For an eligible screening,
   follow §3, preserving both independent vectors and the reconciliation.
4. Append an assessment that names that exact predecessor in `supersedes`.
   Use `EVIDENCE_UPDATE` for a changed evidence basis or
   `ANALYTICAL_CORRECTION` for an error about the same period. Transition the
   candidate to `REVIEWED`, then its predecessor to `SUPERSEDED` citing the new
   assessment ID. Never skip an intervening publication.
5. Include the [generated release](../scripts/README.md#reviewed-update-procedure)
   in that PR, even if all seven scores stayed the same. The owner's merge
   publishes the successor. The atlas displays the history and uses only the
   latest review for comparisons, PCA and clustering.
