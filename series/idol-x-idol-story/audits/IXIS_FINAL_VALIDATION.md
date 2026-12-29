---
title: "IDOL x IDOL STORY! — Final validation of the first pass"
series: idol-x-idol-story
artifact_id: IXIS_FINAL_VALIDATION
artifact_type: final_validation_record
generation: IXIS-G1
version: "1.2"
status: canonical
authority_scope: "Who validated the first pass V01 to V12 as a whole, at which state, with which verdicts, limits and pages; what became of the findings; what nobody has read independently; no literary finding of its own and no grade"
run_id: IXIS-RUN-20261228-V01-V12
source_boundary: "Japanese collected volumes V01 to V12 (IXIS-JP-V01-W01 to IXIS-JP-V12-W01), the assigned corpus; the end of the supply and not of the work"
canonical_home: series/idol-x-idol-story/audits/IXIS_FINAL_VALIDATION.md
created: 2026-12-29
last_updated: 2026-12-29
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
recommended_reasoning_class: DEEP_SYNTHESIS
---

# IDOL x IDOL STORY! — Final validation of the first pass

**Result.** The first pass was tested as a whole by three independent validators. All seven verdicts are PASS_WITH_LIMITS. In the sample drawn for fidelity no page contradicted a passage, and no thesis of the synthesis, of a portrait or of a study fell. Five statements or groups of statements of the [synthesis](../studies/IXIS_SERIES_SYNTHESIS.md) had to be repaired, and three steps of its argument are weaker since. The corrections made in answer to the validators were read once more by an independent reader, at commit `e04f4a3db`, and pass with limits. What was changed in answer to that last reading nobody has read independently ([§5](#s5)). The freeze followed ([closeout](IXIS_FIRST_PASS_CLOSEOUT.md)).

<a id="s1"></a>

## 1. Who validated what, and at which state

Each validator worked in a context of its own, had written, reviewed or entered nothing in the project, and edited no tracked file.

| Validator | Object | State |
|---|---|---|
| First | Meaning and argument, agreement of the documents, contamination, prose: the synthesis in full; of portraits, studies and models the sections on thesis, change, rivals, limits, profile and rules; twelve sections as an editorial sample | Commit `9b7b1f4a3`; the synthesis in the text before its last four edits (§§2, 10.3, 11.3 and 11.4), which the fourth reader checked |
| Second | Fidelity to the source: a drawn sample of fourteen pages with every passage that cites them; all quotations, locators and record numbers by script | Commit `9b7b1f4a3`; the synthesis as it lay in the working tree when the sample was drawn |
| Third | Models, their tests, the coverage record and the audits | `9b7b1f4a3`; the synthesis was not read |

A fourth independent reader checked the entries of `175e474dd`, among them the synthesis at its latest changes, its entry in the [acceptance record](IXIS_PORTRAIT_AND_STUDY_ACCEPTANCE.md#synthesis), the review of the architecture and the errata in the readings. The verdict on these entries was PASS_WITH_LIMITS too, on the condition that its findings be entered or answered. This reader knew the findings of the first validator and, outside eight pages, worked from the page notes.

A fifth reader, the last before the freeze, had taken no part in the project either. This reader compared what the final validation had changed, as it stands in commit `e04f4a3db`, with the page notes, read the synthesis in full and tested this record against the reports of the first four. Both verdicts, on the entries and on the synthesis as amended, are PASS_WITH_LIMITS. The condition for the synthesis was that three findings be entered, and they are ([§4](#s4)). The findings of the first four were known to this reader.

<a id="s2"></a>

## 2. The seven verdicts

The limits are given in the validators' own terms. What they asked to have entered has been entered since ([§4](#s4)).

| Verdict | Result | Limits |
|---|---|---|
| SEMANTIC | PASS_WITH_LIMITS | The thesis, the counts and the findings on persons rest on the portraits and studies. To be entered were Suzu's account of herself, described the wrong way round; a generalisation that fails on three persons; nine smaller points of the synthesis; and a medical statement given to the wrong speaker. No finding overturns the thesis |
| CONVERGENCE | PASS_WITH_LIMITS | Synthesis, studies, portraits, models and records agree on what is settled and what is open. Limits: one evening counted three times without saying so, the object of Ritsu's "muted", the eve of the festival in one header, two models that declared agreement and differed in expected conduct, the sender of a letter |
| CONTAMINATION | PASS_WITH_LIMITS | No outside work, adaptation, later volume or industry practice is used. Limit: rules of the genre stated as fact in the synthesis; "once entered, PASS" |
| EDITORIAL | PASS_WITH_LIMITS | A sample of twelve sections besides the synthesis; one error of attribution met |
| SOURCE_FIDELITY | PASS_WITH_LIMITS | Between 1,134 and 1,299 of the 2,270 story pages still rest on one reader. The test of quotations proves agreement with the notes and not with the pages; a misreading in a note would pass it. The sample is weighted towards pages with many citations, and its rate cannot be carried over to the unread pages. No page was opened for the synthesis; of fourteen of its sentences compared with the notes twelve agree, one needed a limit and one a wider locator |
| RECONSTRUCTION | PASS_WITH_LIMITS | One tester per person, not blind to V11 and V12, all of one model family; most rules untested or tested once; rules rewritten after the test untested in their wording; promotion not by one measure; that the tests began only when the registers had been committed rests on the testers' own lines and on file times; the sample is 18 of 262 units and 12 of 228 rules |
| RECORDS | PASS_WITH_LIMITS | Counts exact, no grade, no contradiction between the records; omissions in the acceptance and coverage records |

**What the second validator counted.** The fourteen pages were drawn by a rule and a seed written down before, one from each volume and two more, from pages that only one context had opened. They were described before any passage on them was read. Of 252 passages that cite them 246 are sound, six needed a limit and none is contradicted. All 11,752 Japanese quotations have a source in the page notes, and none of 41,042 locators is malformed or out of range.

**What the third validator repeated.** One prediction of each of the eighteen persons was judged anew before the tester's reason was read. All eighteen judgements agree. The outcome words were known, so that this was no blind repetition. The eighteen prediction registers are unchanged since they were committed.

<a id="s3"></a>

## 3. Pages opened

All at native size, without sheets.

- First validator, 7: V08 i0168, i0169; V12 i0111, i0118, i0160, i0195, i0197.
- Second, 14: V01 i0194; V02 i0052; V03 i0129; V04 i0023; V05 i0172; V06 i0115; V07 i0036; V08 i0089, i0131; V09 i0030; V10 i0012, i0022; V11 i0110; V12 i0155.
- Third, 1: V11 i0016.
- Fourth reader, 8: V04 i0137; V05 i0024, i0025; V06 i0129; V11 i0150; V12 i0107, i0160, i0188.
- Integrator, 3, for doubtful findings of these four: V03 i0129; V10 i0163; V12 i0111.
- Fifth reader, 5: V03 i0129; V09 i0138; V11 i0043; V12 i0111, i0140.
- Integrator, 3, for findings of the fifth: V09 i0138; V11 i0147; V12 i0160.

<a id="s4"></a>

## 4. What became of the findings

An integrator took each finding as a claim and tested it on the page note, and on the page where the note did not decide.

| Source | Must, should, note | Adopted | Qualified | No action | Rejected |
|---|---|---:|---:|---:|---:|
| First validator | 3, 14, 11 | 25 | 2 | 1 | 0 |
| Second | 0, 8, 5 | 10 | 0 | 3 | 0 |
| Third | 0, 8, 6 | 13 | 0 | 1 | 0 |
| Fourth reader | 2, 9, 5 | 11 | 1 | 4 | 0 |
| Fifth reader | 1, 5, 7 | 12 | 1 | 0 | 0 |

*Qualified.* Yuri is not shown to waver in what she wants only since V07; before that she gives up her own way for her sister. Of the three deeds counted for the evening of the power cut one is earlier and only told there, in a look back (V10 i0175). Hostile posts are treated in the portraits of Urara and Karin and not in the study of the audition. That Ritsu closed herself against a sight she could not bear had MODERATE in the [study of directed relationships](../studies/IXIS_DIRECTED_RELATIONSHIPS.md), §8.3, and that her "muted" is an inner act LOW to MODERATE elsewhere. The fifth reader held that the two can be told apart; since both rest on the same balloon (V12 i0160 P5), the lower grade now stands in both. *No action* was needed where a finding was a remark, had been recorded already, or concerns a frozen register, which is not altered.

**In the synthesis.** What the genre does is no longer stated as a fact; no other series was compared. The reply to the rival that sees a manner of serials is now LOW, and only one of the entrants, Karin, clearly asserts a gift or a place of her own (§12.3). Three persons fall back behind an owned wish into an older doubt, need or fear and three are not shown to; the others were not examined, and this section therefore no longer speaks for the thesis (§6.4). Of three pairs only two leave out what is about rank (§7.4). These are the three steps that are weaker, and §13 there names them. The integrator found one more error: Shuri's trust is in the hours that she has danced, and in singing she says that she lacks practice (V10 i0163 P1).

**Elsewhere.** The word that a medicine can make the voice hoarse is most probably Kaede's report and not the doctor's sentence (V12 i0111 P4); it was corrected in the portrait of Tsumugi and followed into the V12 reading and its claim (IXIS-CR-0462). Changed rows are IXIS-PCR-0129, IXIS-FRV-0072 and IXIS-FRV-0073. The old wordings stand in the [reconciliation, §12](../checkpoints/IXIS_LONGITUDINAL_RECONCILIATION.md#12-corrections-and-debts), the changes in models and maps in the [coverage record, §5](../reconstruction/IXIS_RECONSTRUCTION_COVERAGE.md). The fourth reader's two grave findings were a bullet in §10.3 of the synthesis whose dates contradicted each other after an edit, and an erratum in the V12 reading that read as if Anon had put her question to herself (V12 i0107 P2; V11 i0184 P4). Both are repaired.

**After the last reading.** The one grave finding concerned a summary. The synthesis (§13), this record, the acceptance record and the reconciliation had said that three persons go back on a wish. Karin does not. While she sings she tries not to think of being acknowledged, and the feeling pulls her all the same (V09 i0138 P1, P3); she withdraws nothing, and in V11 she owns a further wish (V11 i0043 P4). For Tsumugi the word contradicted §10.3 of the synthesis. The summaries now say what §6.4 shows. That Karin's is the one clear case of a gift or a place asserted holds among the entrants only, since Tsubasa insists on his rank (V04 i0138 P3). The current index of the claim ledger had excluded the doctor as the source of the word on hoarseness, which the page does not (IXIS-CR-0463). The other changes make this record and its neighbours more exact.

<a id="s5"></a>

## 5. What nobody has read independently

- Everything changed in answer to the last reading: in the synthesis, §§1, 5.6, 6.4, 12.3, 13 and 14; in the study of directed relationships, §8.3; in the claim ledger, the row IXIS-CR-0463, two places of the current index and the count of the questions; in the reconciliation, §12; in the convergence, acceptance and coverage records and the entrypoint; and in this record. The last reader worked on commit `e04f4a3db` and has seen none of these changes.
- The three things that the check of the second round of portraits did not cover ([acceptance record, §4](IXIS_PORTRAIT_AND_STUDY_ACCEPTANCE.md#s4)).
- The codings behind three counts: the forty-four steps of the synthesis, the 125 statements in the study of directed relationships, and the difficulty of the thirteen. Each has one coder.
- For 244 of the 262 units of the held-out test the judgement of one tester alone. The third validator read twelve of the 228 rules in full.

The validators also name what they left aside: the first most of the prose of portraits and studies outside the sections above, the volume readings and the ledgers except by search; the third the ledgers beyond the rows concerned, the studies and the synthesis; the fifth reader the readings, portraits, studies, models and ledgers outside the changed lines and their surroundings. Apart from five pages this reader too worked from the page notes, and an error in a note would have passed. Authors, reviewers, validators and integrators are agents of one model family and may share blind spots.

<a id="s6"></a>

## 6. How many pages rest on one reader

Two figures are given, because they count different things.

- **1,299** of 2,270 story pages by the strict count. It starts from the 1,313 of the [source-completion audit, §10](IXIS_SOURCE_COMPLETION_AUDIT.md#s10), for which no second reader has left a record at native size, and takes off the fourteen pages of the second validator. Pages that the other validators and readers opened in order to test a known statement are not taken off. Thirty more pages a second reader has seen at half size only.
- **937** by the log of image calls as it stood when the sample was drawn. It counts pages which only one context had opened until then, whole or in a crop, whoever that context was. Later contexts of the principal are included, and an opening is not a written second reading.

If only contexts with a separate role are counted in that log, the number is 1,134. The strict count is the upper bound and the figure to use.
