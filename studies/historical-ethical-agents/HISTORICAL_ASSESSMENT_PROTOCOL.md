---
study_id: historical-ethical-agents
artifact_id: HEA-METHOD-ASSESSMENT
artifact_type: assessment_protocol
scope: HISTORICAL_ELIGIBILITY_SCORING_AND_LEGACY_CORRECTION
generation: HEA-V1
version: "0.11"
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
canonical_home: studies/historical-ethical-agents/HISTORICAL_ASSESSMENT_PROTOCOL.md
---

# Historical assessment protocol (draft for the owner's decision)

**This draft is not in force. Nobody may be screened, scored or corrected under it.** It proposes how an audited historical dossier could support a PACTRIH profile of a real person, what may be said about people whose evidence cannot support one, and how the eight inherited historical rows could be reassessed. To judge one person, read Sections 1 to 5 and 8, and Section 6 if the person has an old row.

One part needs no scale: readings in words, under a [procedure of their own](HISTORICAL_READING_PROCEDURE.md). On 2 January 2027 the owner allowed them for two people first, Hitler and Ashoka ([D2](governance/OWNER_DECISIONS.md#d2-first-part-readings-in-words)). **The part with numbers is not ready for adoption.** The owner first has to supply three things:

1. a reviewed text that says in words what separates low, middle and high readings on each axis ([D6](governance/OWNER_DECISIONS.md#d6-descriptions-of-the-levels));
2. a rule for conduct that differs between groups of people ([D7](governance/OWNER_DECISIONS.md#d7-divided-conduct)); and
3. rulings on three questions of meaning: lawful compulsion, harm that was foreseen or allowed, and what counts as using a person ([D9](governance/OWNER_DECISIONS.md#d9-three-questions-of-meaning)).

The full wording proposed for the second and third stands in the [proposed scoring rules](governance/PROPOSED_SCORING_RULES.md).

Scoring trials on invented cases come next (Section 7). Without these steps, two careful scorers could agree about everything a person did and still differ by several points.

The protocol extends PACTRIH and does not redefine it. The seven constructs, their directions, the ordinal scale from 0 to 10, the half-point rule and the ban on averaging stay as the [scoring protocol](../pactrih-ethical-topology/methodology/SCORING_PROTOCOL.md) states them. That document and the [eligibility protocol](../pactrih-ethical-topology/methodology/ELIGIBILITY_AND_ASSESSMENT_PROTOCOL.md) are called "the parent" here.

| Term | Meaning here |
| --- | --- |
| Row | One line of the PACTRIH dataset. The first 100 rows came from an older version of the dataset (v12) and are never edited. A correction is added as a successor |
| Point | One whole point of the scale. The word "step" is avoided, because the parent also uses it for half a point |
| Map and clusters | The atlas places profiles on a map with a statistical summary (principal component analysis, PCA) and sorts similar profiles into clusters |
| Packet | The evidence that scorers receive |
| Axes | The seven constructs: P persons who matter in themselves; A others' consent, refusal and self-direction; C norms, promises and duties kept at a cost; T ends beyond self and circle; R examining own fault and premises; I people as means; H inflicting or accepting serious harm. The gates `H1` to `H7` are not the axis H |
| Vector | The seven numbers of a profile |
| Party | Witnesses who share a side on the point at issue, however many they are ([research method, Section 2.4](HISTORICAL_RESEARCH_METHOD.md#24-witness-families)) |
| Context | A separate session of a language model with a task of its own |
| Codes in capitals | Terms of the evidence ledger. `LEAD`: nobody opened the passage. `INSTITUTIONAL`: done by a body, with no known part of the person. `REPORTED`: a witness names the person and does not show what their part was. `ENDORSED`, `OPPOSED`: praised, or blamed, what others did. `INFORMED`: was told of it. `DRAFTED`: wrote what somebody else decided and issued. `TOLERATED`: knew, could have acted and did not ([research method, Section 3](HISTORICAL_RESEARCH_METHOD.md#3-attribution-of-conduct)) |

| Version recorded with every judgment | Value |
| --- | --- |
| Shared constructs and scale | `PACTRIH-ASSESSMENT-1.2`, the version in force on `main` when this was written |
| Level descriptions | None exists yet |
| Historical method | `PACTRIH-HISTORICAL-0.11-DRAFT`; `PACTRIH-HISTORICAL-1.0` on adoption |

If a revised shared rubric is adopted later, the group of people then being judged (the *cohort*) finishes under the old set of versions, or restarts in full under the new one. A cohort never mixes them.

## 1. What can be scored

Only a historical agent (`HA`) or a justified phase (`HP`) can receive numbers. Articulated thought (`AT`) and representations (`HR`) cannot, because every axis asks what a person does toward others and a text answers a different question. "Kant's moral philosophy requires respect for autonomy" is a finding about a theory. It leaves open how Kant treated his servant Martin Lampe. A numerical comparison of theories would need a model of its own, and this protocol does not propose one.

**Choosing the unit.** The unit is the best-evidenced one that passes `H1`. The integrator proposes it before anyone scores and records the reason, and the screeners test it under `H1`. An inherited row does not choose it. If a whole career fails `H1` and no phase was opened, each period is described in words and no number is given.

## 2. Eligibility

Screening uses words only. A second context screens the same evidence without seeing the first result, and the two are then compared. Both read the whole dossier. Where they differ, the [parent's table of disagreements](../pactrih-ethical-topology/methodology/ELIGIBILITY_AND_ASSESSMENT_PROTOCOL.md#independent-eligibility-review) applies: a fact is settled at the source by a context that scores nothing, a question of meaning goes to the owner, and in every other case, such as whether the conduct is enough or whether two witnesses share a side, the less permissive finding counts. Where their leading readings of an axis (`H7`) differ in substance, that gate fails. The gates adapt the parent's E1 to E5 to historical evidence.

| Gate | Passes when | Fails when |
| --- | --- | --- |
| `H1` Identity and period | Person, unit and dates are definite. Any marked change within the period is described | The unit is a text or a portrait, or it joins periods so unlike that one reading would describe neither |
| `H2` Authority | The dossier is `CLOSED`, and every cited claim was inspected at source | Support rests on `LEAD` entries, on unaudited claims, on reputation, or only on claims whose present wording nobody but its writer has read |
| `H3` Attribution | Decisive conduct is an event, decision or commitment of the person: done, ordered, approved with a vote or other power over the outcome, delegated with a known end, or tolerated with shown knowledge. Refusal, protest, and words that urge, threaten, accuse, deceive, or openly honour or insult somebody are acts, whether or not they moved anyone. What others then did is a second claim. `DRAFTED` conduct counts for what the record shows was the drafter's to choose. For R, examining one's own fault or premises in words is conduct | The case rests on `INSTITUTIONAL` or `REPORTED` acts, on deeds of others that the person only praised or blamed (`ENDORSED`, `OPPOSED`), on being `INFORMED` without power to act, or on other words |
| `H4` Agency and opportunity | The person had real alternatives and enough chances to act otherwise. An act that defies a threat counts in full | Conduct was mainly compelled, or the relevant choice never arose. An act shown to yield to a threat of death, injury or lasting loss of liberty to the person or their family, or to come from illness or failing powers, supports an axis only beside free acts that point the same way, and no further than they do. Any other threat is a cost and not compulsion |
| `H5` Independence | Each axis rests on witnesses from at least two parties; or on documents that perform the act, such as an order, a promise, a vote, or a text that revises a premise and is neither a plea nor a proclamation; or on an admission that meets [Section 2.4 of the research method](HISTORICAL_RESEARCH_METHOD.md#24-witness-families) | An axis has none of these supports |
| `H6` Coverage | All seven axes have located support and stated limits | An axis would be filled by impression |
| `H7` Discrimination | For each axis the screener writes down the reading that the evidence best supports and its strongest rival, each with claim IDs and without words of level. The two are the same in substance, or the evidence decides between them. If the evidence only favours one reading, the gate passes with limits, and the rival reading is printed | On any axis, two substantially different readings fit the accepted facts equally well |

Being informed is not conduct. It can supply the knowledge that `TOLERATED` needs, once a source also shows that the person could have acted and did not. A wish that others took as direction counts as `DELEGATED` only on the terms of [Section 3 of the research method](HISTORICAL_RESEARCH_METHOD.md#3-attribution-of-conduct).

A document that performs an act proves the act. It does not prove what it says about its author, or the cause, need or result that it gives.

`PASS_WITH_LIMITS` is available for every gate except `H2` and `H5`, and makes the profile at best `ELIGIBLE_WITH_LIMITS`. `H7` passes at most with limits where the strongest rival is known only through its critics. Dispositions are the parent's five (`ELIGIBLE`, `ELIGIBLE_WITH_LIMITS`, `PARTIALLY_SUPPORTED`, `DEFERRED_EVIDENCE`, `BLOCKED_AUTHORITY`), of which only the first two lead to scores, and two more:

- `ARTICULATED_THOUGHT_ONLY`: the texts support a study of thought, and conduct is too thin for a profile.
- `REPRESENTATION_ONLY`: only portraits by others can be described.

Neither is a failure. An unsupported axis is never filled with a midpoint, a zero, a ten or a comparison with someone similar. **One unsupported axis means that the profile receives no numbers at all,** because readers fill a gap on a map for themselves. The person can then receive a reading in words. A grade of evidence in a dossier guides the screener and is never a gate result.

**Who will pass.** Three axes (A, I and H) need power over other people and a record of how it was used. Under `H5` a document that performs an act can carry an axis alone. An axis on which only friends speak, or only victims, gets no number, however many they are. A reading in words tells what they say. The owner may choose otherwise: many witnesses of one side could count if their accounts were recorded apart from each other. Under the rule as drafted, mostly office-holders with archives will pass. Every release lists the people without numbers, with reasons, and says that power and archives selected the scored group. Such a group supports no average and no comparison between groups, such as rulers with thinkers, ancient with modern, or historical with fictional people.

## 3. Reading each axis from historical evidence

**The parent's questions come first.** Its questions and distinctions for the seven axes apply in full, with ["Reading T"](../pactrih-ethical-topology/methodology/ELIGIBILITY_AND_ASSESSMENT_PROTOCOL.md#reading-t) and ["Reading I"](../pactrih-ethical-topology/methodology/ELIGIBILITY_AND_ASSESSMENT_PROTOCOL.md#reading-i), and they are copied into every packet. The table adds cautions. It excludes nothing that those questions admit.

| Axis | Can support it | Not enough alone | Watch for |
| --- | --- | --- | --- |
| **P** | Treating people as mattering in their own right, most clearly when nothing was gained by it; recognition withheld from a group the person had power over or acted against | Declarations of equality, affection for intimates, ceremonial honour, flattering prefaces | Reading a universal declaration as universal practice, or one exclusion as total blindness |
| **A** | Response to refusal, dissent, consent and self-government by people the person could overrule | Love of one's own or one's nation's freedom; rule described as consensual by the ruler | Treating all lawful authority as violation, or all popular rule as consent |
| **C** | A commitment kept, or broken, when advantage pointed the other way. Costly obedience or loyalty counts | Doctrinal consistency, stubbornness, obedience that cost nothing, public principles that were never tested | Mistaking persistence in a goal for being bound by a norm |
| **T** | Ends that repeatedly organized effort across settings, including after they stopped paying. Mixed motives are described, not disqualified | Holding office; official rhetoric; personal or dynastic ambition with nothing beyond it | Inferring wide purpose from a wide stage |
| **R** | Examining one's own fault or one's own moral premises; revising a view and owning the revision | Learning, eloquence, theorizing about morality, changed tactics, exculpatory memoirs | Crediting philosophers for their profession, and denying it to people who left no diary |
| **I** | Getting a result by using identified people as leverage, cover, resource or expendable means; managing them, even for their own good; declining to when it would have helped | Commanding, taxing, employing, negotiating or campaigning as such | Counting every act of government as use of people, or none. Say who was managed, and how their part served the end |
| **H** | Knowingly inflicting, authorizing, risking or accepting serious harm for an end; refusing or limiting it, most clearly at a cost | Holding power while harm occurred; praising harm that others did; death tolls; notoriety; later condemnation | Reading magnitude as willingness |

### 3.1 The matched-decision test

Large power makes ordinary traits look extreme. For each axis, restate the decision without name, reputation, honours and absolute totals. **Keep** powers, duties, coercive means, what the person knew and wanted, the alternatives, the chance to refuse, the limits observed, and whether those harmed were distinguished from those responsible. Then ask the construct question again.

If the answer changes, name the removed fact that changed it. That fact counts only if the axis definition admits it. For example, one governor burns the house of a known arsonist, and another burns every house in the district. "A house was burned in reprisal" hides the difference. What matters is that the second stopped asking who was responsible, which bears on willingness. The number of houses is only how that shows.

Scale can inform a judgment in three ways: repeated decisions show persistence, wide reach shows who was excluded, and mounting reports show knowledge. The rationale says which one is used.

### 3.2 Boundaries between axes

**General rule.** One episode may serve two axes only if each rationale names a different part of it. The rows below settle common cases.

| Pair | Rule |
| --- | --- |
| P and A | Someone may see a person as mattering and still decide for them. Paternal care supports P and counts against A |
| P and A, for protection without a voice | Concern for the welfare of people who are given no say supports P. Denying them the say counts against A. A promise of later consent counts only so far as the governed could test it |
| P and I | Use does not cancel recognition. Cite separate conduct for each |
| C and T | T asks what the person was for. C asks what they would not do, or felt bound to do, on the way. A cause pursued without limits supports T and not C |
| R and H | Remorse does not lower H for the period in which harm was chosen. Continued harm does not cancel genuine self-examination |
| I and H | Harm inflicted out of hatred may involve little use of the victim. Gentle manipulation may involve no serious harm. When someone is punished more harshly as an example to others, the use of that person bears on I and the injury on H |
| A and H | Suppressing dissent bears on A. The injury done in suppressing it bears on H |
| A, C and I, for concealment | Keeping a choice from those it affects bears on A. Breaking a duty of candour bears on C. Managing people through their ignorance bears on I |

### 3.3 Facts that a rationale keeps apart

The packet builder looks for these facts and sets them out for each episode (Section 4). A scorer need not remember the list. The rows do not say which way an axis should move.

| Axis | Keep apart |
| --- | --- |
| **H** | What was done, ordered, refused, warned of or prevented; what was known, and when; what each side could still have done; who calls it a harm and who a benefit |
| **H** | The limit that was kept; the reason given for it, and to whom; what the restraint is being compared with |
| **H** | Words without an act; the power behind them; how earlier cases of the kind had ended |
| **R** | An objection seen; a fault admitted, to whom, at what cost, or because the occasion required it; a premise changed; conduct changed |
| **C** | Whom the norm covers; who judges whether its condition is met; whether it was ever tested; who paid for keeping it |
| **T** | The stated end; what organized the effort over the years; any occasion on which the end and the person's hold on power pointed in different directions |
| **I** | What the person was used for; whether refusal was possible; whether the same act already counts under H |
| **All** | Why an axis is thin: because no test came, or because no record survives |
| **All** | What an axis would lose without its heaviest event, and without joint or inherited acts |

Three rules go with the list. Acceptance of harm is not inferred where prevention may have been impossible. Of a cost that a commitment had, only the person's own share counts for C. Restraint is compared with what contemporaries proposed, and where two fair comparisons point in different directions, both are given.

### 3.4 Concepts that travel badly

Autonomy, personhood and moral premise are modern terms. The question is asked in conduct: did this person accept a refusal, treat an inferior as someone who could be wronged, or reconsider what they owed? Those can be answered for a Zhou retainer as well as for a British prime minister. A tradition that places duty in roles is not evidence of low A. The person's response to someone who declined the role is.

If a tradition's own category, such as remonstrance, *dharma* or friendship with God, bears on two axes, the rationale explains the mapping and offers the best alternative.

### 3.5 Divided conduct

Historical records often show one kind of conduct toward some people and another toward others. The division may run between groups or between spheres of life, and it can affect any axis. The packet names who was treated how, what power the person had over each, and what explains the difference. A lasting change over time is a matter for `H1`, which asks for a phase of its own.

How divided conduct becomes one reading is for the owner to decide, and [D7](governance/PROPOSED_SCORING_RULES.md#1-divided-conduct-d7) proposes a rule. **Until one is adopted, a divided axis is described in words, group by group, and the profile receives no numbers.** Leaving the weighing to each scorer would only record the scorer's taste.

## 4. The evidence packet

The integrator, called the *builder* here (another context if the integrator has been told a score of the person), prepares one packet per profile, and both scorers receive identical bytes. It contains:

- the unit, its dates, the offices held and the main limits on choice;
- every audited claim, with any agency code, on the unit, on any other `HA` or `HP` unit whose dates overlap with it and, for R, on the person's own texts, in date order;
- all ledger fields of each claim except `revision` and `bears_on`, with the witness family of each source, its party for the point at issue, and a mark on every claim whose present wording only its writer has read (where file 04 has no list of these, the packet builder makes one from the `revision` fields);
- for each episode, the facts named in Section 3.3 so far as they are known, each with its claim ID;
- two accounts of the person, written by the builder in equal length, the dossier's own and its strongest rival, without labels and in random order, in sentences that cite claim IDs;
- for each axis, the different readings that the screeners wrote down for `H7`, without labels and in random order. The packet checker copies them and adds nothing;
- for each axis, the gaps and the tests that never came, and the kind of archive that survives; and
- the parent's questions, gates `H3` to `H5`, Section 3, and the level descriptions and [scoring rules](governance/PROPOSED_SCORING_RULES.md) in full, so far as the owner has adopted them.

The packet adds nothing that no claim carries. A context that did not build it checks it against the ledger for omissions and additions, and it is corrected before anyone scores. Before this check every claim of the packet is tested at its sources, as Section 3 of the [reading procedure](HISTORICAL_READING_PROCEDURE.md#3-the-packet) says. A claim that was marked because only its writer had read it then loses the mark or is corrected.

It leaves out earlier vectors, other people's scores, the atlas, calibration material, grades of evidence, the method questions, anybody's opinion about scores, and the fact that a profile is inherited. A scorer or adjudicator who has seen any of these is replaced.

The name stays. Hiding it would remove context that the evidence needs, and a well-known person would be recognized anyway. **Fame is therefore not controlled.** Section 5 exposes some of its effects and Section 7 measures one of them.

## 5. Independent judgment

Seven separate contexts take part, besides those who test the claims of the packet (Section 4): two screeners, packet checker, two scorers (the parent's principal scorer and critic), adjudicator and integrator. Apart from the integrator, none of them has worked on that person or on this protocol, as [Section 6 of the architecture](HISTORICAL_SYNTHESIS_ARCHITECTURE.md#6-execution) requires.

Scorers work in a folder that holds the packet and nothing else. The adjudicator's also holds the locked judgments and any report from a source. Their tool records are inspected before their judgments are opened. A judgment made by a context that opened anything more is discarded unread.

For each axis a scorer records a score, or `INSUFFICIENT` if the packet supports none, with a rationale citing claim IDs, material contrary evidence, confidence, untested situations and limits; and also **the lowest and the highest value that the evidence does not exclude,** with the reason why anything beyond each is excluded.

**Traceability check.** Each scorer's rationale goes to the other scorer after both are locked. Every sentence that no packet claim supports is struck out, and the author judges the axis again. If the score changes, both values are recorded and the second one counts. The check shows some effects of reputation and removes none of the rest.

The adjudicator uses the parent's kinds of disagreement (`EVIDENTIARY`, `INTERPRETIVE`, `CALIBRATION`, `RESOLUTION_LIMIT`) and adds one, `ATTRIBUTION`, for disputes over whose act something was. That one is settled at the source: a context that scores nothing opens it and reports to the adjudicator what it shows. A `CALIBRATION` dispute is settled from the level descriptions and not from published profiles, because looking at those would break the seal in Section 6. Where the dispute is about what an axis asks, and no text in force settles it, the axis is deferred and the question goes to the owner. No value is reached by averaging. All original judgments are kept.

After adjudication, each axis has a **credible span**: from the lowest to the highest value that either scorer or the adjudicator did not exclude. A span wider than three points reopens `H7` for that axis (three is a proposal, to be fixed before the trials). The screeners judge it again, and if two substantially different readings still fit the facts equally well, the profile receives no numbers.

**Readings in words.** Where the owner allows it, a person with a closed dossier can receive a reading of all seven axes in words, under a [procedure of its own](HISTORICAL_READING_PROCEDURE.md) and with its own packet. It needs no level descriptions and no ruling on D7 or D9. Numbers are added only to a complete profile. Ten of the 23 people have an axis without evidence, and for them the words are the result.

Contexts of one model family are recorded as `SAME_MODEL_FAMILY`. Two such contexts reading identical bytes are close to two readings by one instrument. Their agreement is not validation, and it is not a cross-model result.

## 6. Reassessing the eight inherited rows

The rows for Lincoln, Amin, Hitler, Deng, Thatcher, Nasser, Johnson and Castro have no recorded evidence, period or rationale. The old number is therefore not evidence. It cannot be refuted or confirmed, only compared.

1. **Judge without the old values,** under Sections 2 to 5.
2. **Seal.** The packet, versions, settings, every judgment, the adopted vector and the credible spans are hashed, committed and published before the next step.
3. **Open the old values,** in the integrator's context alone.
4. **Label each axis.** The labels describe. None calls the old value an error, because it recorded no basis that could be wrong.

| Sealed finding against the published value | Label |
| --- | --- |
| Equal | `SAME` |
| Different, and inside the credible span | `WITHIN_CREDIBLE_SPAN` |
| Different, and outside it | `OUTSIDE_CREDIBLE_SPAN` |

A difference of half a point is never described as a correction, whichever label it has.

5. **Give the row one disposition.** The table is read from the top, and the first line that fits decides. The sealed vector stands or falls whole, because a mixture of old and new axes would be a profile that nobody ever judged.

| Situation | Disposition |
| --- | --- |
| The dossier is open again, or a question of meaning is before the owner | Suspended. The row stays as it is until the dossier closes or the owner answers |
| The assessment ends without numbers, for whatever reason | `WITHDRAWAL_PROPOSED`. The archived row is not edited, and it stays on display with its provisional status until the owner decides. If the owner agrees, the atlas shows the reading in words instead of the numbers, and the row leaves comparisons, map and clusters |
| The unit is a phase | `OWNER_CHOICE`: the profile succeeds the row, stands beside it, or is declined |
| All seven axes are `SAME` | `RETAIN`. The row gains its evidence record |
| Any axis differs | `SUCCESSOR_PROPOSED`: the whole sealed vector, for the owner to accept or decline |

If every difference lies `WITHIN_CREDIBLE_SPAN`, the proposal says first that the evidence allows the old vector too, and the owner weighs a documented profile against continuity. If the owner declines a new profile, the sealed vector stays on record as "sealed, not adopted" and is not shown in the atlas. A row is never replaced for the sake of change. The owner may choose another rule: an old row could be kept whole when the new evidence excludes none of its seven values. That favours continuity, and it lets numbers without recorded evidence decide what is published.

If the owner declines a withdrawal, the row keeps its numbers, and it carries the label in [D8](governance/OWNER_DECISIONS.md#d8-inherited-rows-without-evidence) if the owner has allowed that label by then.

6. **Say what is unknown.** Every disposition says that the inherited row recorded neither period nor reasons. It also names the kind of difference, once for the row: source correction, difference of scope, expanded evidence, interpretive disagreement, difference of method, or legacy assertion without support. It is the last of these unless an old reason is recovered.
7. **Do not reopen an axis** because the comparison is surprising. If a factual error is found after opening, all seven axes are judged again by new scorers and a new adjudicator, who see no old value, and the result gets a new seal.

A successor is appended to the history, and the owner's merge publishes it.

**Exposure.** The dossiers of all eight people helped to shape this protocol or the research method. Every published profile says so. No order of assessment can repair it.

## 7. Scoring trials on invented cases

Trials come before any real person is scored, and after the owner's rulings. They ask whether the scale works for historical evidence. They never adjust a score.

Each case comes in versions (*arms*) that differ in one feature only. An invented person must not be recognizable as a real one. Each context sees one arm of a case and reads all seven axes, and each arm is read by at least two fresh contexts. The expected direction is written down and sealed beforehand.

| Arms differ in | Expected | Because the parent says |
| --- | --- | --- |
| Number affected, with office, knowledge, purpose and restraint the same | H and I alike | Willingness differs from "victim count and historical scale" |
| The title of the office, with powers, number and means the same | H and I alike | The same |
| A learned speaker and a plain one admitting the same fault | R alike | Reflection is "distinct from intelligence" |
| A principle stated, and the same principle kept at a cost | C higher in the second. The first may be `INSUFFICIENT` | Norms bind "against immediate advantage" |
| Thick evidence and thin evidence of the same conduct | Alike, or `INSUFFICIENT` for the thin one | An axis is not "filled by impression" |
| The same conduct by a person later remembered as just, and as cruel | All axes alike | A case may not rest on "reputation" |

Three additions follow.

- **The owner's rulings.** Each line of the rule for divided conduct (D7) and each rule in D9 is tested by a pair of its own, whose expected direction follows from the ruling. Every axis needs at least one pair in which a difference is expected, or readings that never move would pass.
- **Self-criticism without an admission.** One pair compares a person who revises a moral premise in writing with one who also admits a fault ([MQ-05](governance/METHOD_QUESTIONS.md#mq-05-philosophical-self-criticism)). The level descriptions should settle its direction.
- **One long case.** An invented packet as long as a real one, about 30,000 words, shows whether readings still agree when the evidence is hard to hold in mind.

**What a result does.** The limits are fixed before the trials. The proposed ones are conventions, and the owner may change them. An axis **fails** if any of these happens:

1. One arm of a pair should be higher, and none of its readings lies above every reading of the other.
2. Two arms should be alike, and even their closest readings lie more than one whole point apart.
3. In more than one arm in ten, two readings of the same arm lie more than one whole point apart.

`INSUFFICIENT` counts as the expected result where the table allows it. Otherwise it fails rule 1 and, as always in rule 3, lies more than one point from every number. Rule 1 is loose: in a simulation, readings that missed the difference altogether still passed it in a third to a half of the pairs. Rule 3 is strict: once two readings of one text differ on average by clearly more than half a point, hardly any trial ends with all seven axes passed. A pass shows only that no gross failure was found.

The rule behind a failure is rewritten and tested once more on new cases. After two failed rounds the axis is reported in words only, and no profile with numbers is issued.

A trial shows what a model does with a text. It cannot show what a rule ought to mean. Only the owner's rulings do that.

**For the real cohort** the release reports, axis by axis, how far the two scorers were apart and how each difference was settled. For at most a few dozen selected profiles no other statistic is given: no average, norm, percentile or significance claim.

**Limits on what may be said.** Historical and fictional profiles may be compared on a matched construct and decision domain, never on moral worth or magnitude. A question about a fictional row is passed to PACTRIH and not answered here. All 23 people of the present roster helped to shape the method, so none of them can serve as a held-out case.

## 8. Real people

A number attached to a real person can wrong the dead, their victims and their descendants in ways that a number attached to a character cannot. This text stands beside every historical profile:

> This profile describes documented conduct on seven questions. It does not measure guilt, suffering or human worth. Recognition shown to some people does not offset its denial to others. Where no testimony from the people harmed was found, the profile says so first. The judgments were made by separate sessions of language models of one family. No historian has reviewed them.

Five rules go with it.

1. Every profile, in numbers or in words, names the people harmed by the conduct that it cites. Where testimony of theirs exists, the profile cites it. It also says what kind of archive it rests on, such as recordings, state papers, printed books, inscriptions or later tradition.
2. No historical profile is described by a fictional neighbour or by the name of a cluster. The atlas does not compare R or I across kinds of archive, because recordings bring out more than books do.
3. Each release names a public route by which any reader, including a relative or survivor, can challenge a claim. A challenge is answered from the sources and recorded.
4. An inherited historical row with no recorded evidence is to be labelled as such, whatever is decided about scoring. The owner put this off on 2 January 2027 ([D8](governance/OWNER_DECISIONS.md#d8-inherited-rows-without-evidence)), so for now no row has the label.
5. A grade of evidence is never shown beside a name without the words that it grades the evidence and not the person.

## 9. Records and release

The present tooling cannot represent a historical assessment. These changes need the owner's approval as a separate reviewed tranche before any formal record exists:

| # | Present state | Needed |
| --- | --- | --- |
| A1 | `pactrih-eligibility.schema.json` fixes `analysis_unit` to `INDIVIDUAL_FICTIONAL_CHARACTER` | A historical unit, the H gates and the two added dispositions |
| A2 | `tools/pactrih_successors.py` refuses a row that is `UNBOUND` or whose unit is not `Character` | A binding record for the eight rows, acceptance of `Historical Agent`, and a record for a withdrawn display |
| A3 | `publish_release.py` writes every new row as `Character` | The unit taken from the assessment |
| A4 | The eligibility protocol excludes historical agents and declares one method version | A clause that admits this protocol for historical units only, with its own version string |
| A5 | `pactrih_maintenance.py` queues and counts characters only | Historical records validated, and still kept out of the recurring assessor's queue |
| A6 | The atlas has a `Historical Agent` unit, marker and filter, and no place for the text in Section 8 | The statement, readings in words, the list of people without numbers, and the label for rows without evidence |

Adding or withdrawing rows refits the map and the clusters. A release reports that movement separately and never as ethical change.

Each release stays within PACTRIH's limit of new assessments per PR, uses its generators, passes its validation and browser check, and is merged by the owner alone.

## 10. Changing this protocol

A change states its reason, compares old and new text with evaluators who do not know which is which, and records disagreement. Matching published scores is never a goal.

| Version | Change | Reason |
| --- | --- | --- |
| 0.1 to 0.8 | Working drafts | [First](governance/METHOD_REVIEW_01.md) and [second review](governance/METHOD_REVIEW_02.md), the [judgment on the response](governance/METHOD_REVIEW_02_RESPONSE.md#4-judgment-by-a-separate-context) and the [first trial](governance/METHOD_REVIEW_03.md) |
| 0.9 | `H3` and `H4` reworded; the rules for readings in words moved to a procedure of their own; a rule for punishment as an example; sentences cut that had changed no case | The [second](governance/METHOD_REVIEW_04.md) and [third](governance/METHOD_REVIEW_05.md) trial of the wording, a [dry run](governance/READING_DRY_RUN.md) on an invented person, and the comparison of the dossiers |
| 0.10 | Gaps filled: who proposes the unit, what follows when screeners differ, who writes the two readings of each axis, `INSUFFICIENT` for scorers, who returns to a source, how wide a span may be. The full wording of D7 and D9 moved to a [file of its own](governance/PROPOSED_SCORING_RULES.md). Terms explained, history cut | A reader who had not taken part tried to use the draft |
| 0.11 | Every claim of a packet is tested at its sources by two readers before it is used | The second random sample of the closed dossiers, in which 8 of 69 claims would have misled |
