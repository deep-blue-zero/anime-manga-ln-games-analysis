---
study: PACTRIH_ETHICAL_TOPOLOGY
artifact_type: calibration_study_design
scope: SEVEN_AXIS_RATING_CRITERIA
generation: V1.0
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
---

# Cross-model calibration handoff

This file designs a study. The study has not been run, and this file does not ask anyone to run it. The owner must commission it separately, after the approvals and preparations in sections 9 and 10.

The study would compare two texts of rating rules: the rules now in force (method 1.2) and the [candidate rating criteria](PACTRIH_CANDIDATE_RATING_CRITERIA.md). Below, "1.2" and "candidate" name the two texts. Evaluators would never see either name.

## 1. What the study is for

The owner has to decide whether to adopt the candidate, send it back for revision or reject it. Four questions bear on that decision.

| | Question | Why it matters |
| --- | --- | --- |
| Q1 | Given the same evidence, do independent evaluators differ less under the candidate than under 1.2, by more than one evaluator differs from itself? | The candidate claims to make numbers easier to tell apart |
| Q2 | When evaluators give 0, 1, 9 or 10, do the cited facts meet the conditions their own rule text sets? | The motive for this work was rare endpoints. More endpoints would be no success if they lacked support |
| Q3 | Do the seven judgments stay separate? | A longer rule text could spread one general impression over all seven axes |
| Q4 | Do real differences between characters survive, and do unsupported axes stay unscored? | Agreement is worthless if it comes from erasing distinctions or from guessing |

The study cannot show that a score is true. It cannot show that published scores are right or wrong. A change in how often a value is used is an observation, never a success.

## 2. Comparison

| Element | Plan |
| --- | --- |
| Rule texts | 1.2 and the candidate, each prepared as in section 3 and given a meaningless code |
| Model families | GPT-6.3, Claude Opus and Gemini Neon. Confirm the exact versions, settings and context limits on the day the study is commissioned, and record what the provider reports |
| Repeats | Two fresh contexts for every combination of profile, text and family. Without repeats, a difference between texts cannot be told from ordinary variation between runs |
| One context | One profile, one rule text, all seven axes. No context sees a second profile or a second text |
| Operational control | The scheduled assessor's present configuration, run on the same packets with both texts and reported apart from the three families. Published records name the model family (Claude) and say that the exact version is left out by policy, so the owner has to supply the settings |

With 24 profiles this is 24 × 2 × 3 × 2 = 288 contexts, plus 96 for the operational control. With 20 profiles it is 240 plus 80. Six reserved profiles add 72 and 24. The second packets in section 3 and the checks in section 7 come on top.

**Optional third text.** The candidate changes two things at once. It says when a 0 or 10 is right, and it describes every whole number. A third text could add only the first change to 1.2. If it did as well as the candidate, the 77 descriptions would not be earning their length. Eight profiles would be enough for a first look (48 contexts).

## 3. Materials

None of these exists yet. This file neither builds nor previews them.

### Rule texts

Both texts must look like equally finished evaluator documents. Neither may show a version number, date, status, repository path, author or change note, or suggest that another version exists.

- **1.2.** Take the parts of the [scoring protocol](../../methodology/SCORING_PROTOCOL.md) and the [eligibility and assessment protocol](../../methodology/ELIGIBILITY_AND_ASSESSMENT_PROTOCOL.md) that an evaluator uses: the constructs, scale and resolution, evidence and scope, sufficiency, axis questions, "Reading T" and "Reading I". Replace the named fictional examples with neutral wording. Remove release history and administration.
- **Candidate.** Use only the text between the two evaluator markers.

A context that wrote neither text compares each prepared version with its source, line by line, and records that the meaning did not change. The two texts differ in length and layout. Equalizing them would alter one of them, so the difference stays and is reported as a limit.

### Evidence packets

Each profile has one frozen packet. Every family and both texts receive the same bytes. A packet contains:

1. the character, continuity, period and unit;
2. the admitted repository sources, their revision and file fingerprints;
3. located passages that bear on the seven axes, with the strongest contrary passages; and
4. what the character could have done, and which kinds of situation never arise.

It contains no score, no earlier judgment, no label such as "villain" and no sentence that already answers an axis question. It does not say that the character was scored before.

The existing `blind-packet` command is not enough. It prints the scope and the file routes, and an evaluator then reads the repository. That gives different contexts different evidence and leaves published scores within reach.

A context that has written no rule text builds the packets and does not evaluate. A second context checks each packet against the full sources for missing counterevidence. For four profiles, a third context builds a second packet without seeing the first. Comparing scores from the two shows how far results depend on who chose the passages.

### Answer form

Both arms use one form with the fields that records already require: sufficiency, score, rationale, supporting and contrary locations, alternative and why it lost, confidence, limits and, for a half point, its basis. The candidate also asks whether the alternative was contradicted or not shown. The form must not name that distinction, because it would teach one text's rule to the other arm. Readers of the rationales classify it afterwards for both arms. The candidate also explains the three confidence labels and 1.2 does not, so stated confidence is compared inside each arm and never between them.

## 4. Sample

**This is a proposal. No profile has been approved.** "Usable" means only that nothing found on 2026-12-30 rules a profile out. The published values were used to spread the sample over the scale. They say nothing about what the study should find.

### What is usable today

The counts were taken at `main` `79654e7d`, with the read-only `currentness` and `queue` commands and the validator's own rule for current authority.

| Condition, applied in turn | Character rows left |
| --- | ---: |
| Published as a character, not a faction or a historical agent | 152 |
| Evidence bound to an exact scope | 78 |
| No evaluation hold on the series | 65 |
| Cited evidence unchanged | 64 |
| Every cited file classified as current authority | 59 |

| Left out | Profiles (row) |
| --- | --- |
| Hold declared by the project | Lin Ling (14), Queen (22), Luo Li (151); Ayanokōji (32), Kōenji (46); Ruijerd (109), Rudeus (114) |
| Hold while a reading or an analysis is unfinished | Roswaal (107), Regulus (108), Natsuki Subaru (113); Elaina (146), Saya (147); Aki Hayakawa (150) |
| Evidence changed since the assessment | Hinami Aoi (166). Lin Ling also belongs here |
| A cited file is not classified as current authority | Ernst Zimmerman (101), Erwin Smith (103), Hange Zoë (104), Azami Nakiri (110), Levi Ackerman (111) |
| No bound evidence | 74 inherited rows |

### Three groups

| Group | Meaning | Use |
| --- | --- | --- |
| **Development** (6) | The case, or evidence on it, was read before the criteria were frozen | May be scored. Results are reported apart and count for no decision rule |
| **Test** (18) | Not used in writing the criteria | The main comparison |
| **Reserved** (6) | As above, and named to no one who may revise the text | Confirmation only (D7) |

**Development:** John Paul (157), Overhaul (112), Hawks (105), Sensei (115), Fujita Kotone (117) and Rin Shima (52). The last four also cover known disagreements: three were used in a calibration exercise, and Rin Shima's published values were corrected twice.

**Test and reserved, one pool of 26.** Before the freeze the author had seen the H score of 24 of them and, as far as the exposure record shows, no other value, reason or evidence. Endeavor and Lady Nagant are the other two. They appear beside other characters in the notes for the casebook.

| Stratum | Profiles (row) |
| --- | --- |
| A published 0 or 10 | **None** |
| A published 1 or 9, no 0 or 10 | Endeavor (102), Tsukinoki Koto (121), Asamura Yuta (134), Totsuki Sheena (163) |
| Mixed: firm norms or regard beside use, harm or little respect for choice | Lady Nagant (106), Louis Miller (119), Aragaki Ayase (136), Asumi Ogasawara (148), Remedios Custodio (154), Sebas Tian (155) |
| Ordinary life | Kawaragi Momoka (124), Shinonome Akito (137), Tenma Tsukasa (144), Momo Adachi (149), Narasaka Maaya (156), Yomiuri Shiori (162), Miyagi (165) |
| Controls, no value near the ends | Iseri Nina (122), Leen (145), Heanna Sumire (153), Kusunoki (164), Cartethyia (167) |
| Published values later corrected | Kanon Shibuya (6), Sung Jinwoo (20), Takina Inoue (21) |
| Blind scorers two points apart | Laios (131) |

Each profile is listed once, although many fit several strata. The other 27 usable profiles are substitutes at best. The author read recorded reasons from 25 of them with the names hidden, and test results on T and I for two, Kogane Mochiko (116) and Akagi Yuina (118).

**Drawing the reserve.** The study lead draws 18 test and 6 reserved profiles from the pool by lot. At most two come from one work, and every stratum keeps at least one test profile. The remaining two are spares. The lead tells nobody who may revise the text which six were reserved. Anyone revising it after this package counts as exposed to the published values, because all of them were listed to build this table.

### The ends of the scale are not covered

Among the usable rows only Overhaul (A 0, I 10) and John Paul (H 10) carry a published 0 or 10, and both are development cases. The pool can therefore not show whether a 0 or 10 is given for the right reasons, which is what Q2 asks. The values next to the ends are thin as well: only Endeavor and Totsuki Sheena carry a 9, and every 1 stands on I or H. Three remedies exist, and the first is needed in any case, because a published endpoint does not prove that the evidence supports one.

1. **Invented pairs.** For each axis, two packets that differ in one fact: in the first the conditions for 0 or 10 are met, in the second an exception is located. The evidence panel confirms both before use.
2. **Repair.** One file cited for Hange Zoë, Levi and Erwin Smith, three for Azami Nakiri and two for Ernst Zimmerman lack the metadata that marks current authority. If their projects supply it, Hange (T 10) becomes a test case at an end of the scale. The author knew test results on T and I for this character.
3. **Binding.** Six inherited rows with a published 0 or 10 belong to works that have analyses in the repository and no hold: All Might (8), Vladilena Milizé (9), late-stage Eren Yeager (36), Yoshimatsu (37), Bullet (42) and Altair (51). None was examined for this work. Each would need an evidence review under the eligibility rules, and that review may change its values.

## 5. Blinding and leakage

| Role | Sees | Must not see |
| --- | --- | --- |
| Study lead | Everything | Takes no part in scoring or in reading rationales |
| Text preparer | Both rule texts | Packets, scores |
| Packet builder and checker | Repository analyses | Both rule texts, scores, this file |
| Evaluators | One coded text, one packet, the answer form | The other text, the fact that one exists, scores, earlier judgments and exercises, the casebook, the design report, authorship, hopes for the result |
| Evidence panel | Packets, the construct questions | Both rule texts, scores |
| Rationale readers | Answers with the arm and family removed | Codes, scores, until their readings are locked |
| Analyst | Coded data | The key to the codes, until the analysis is locked |
| Adjudicator | Everything, after the comparison is locked | — |

**What evaluators are told.** They are asked to apply the enclosed rules to the enclosed evidence. They are not told that rules are being compared or that the character has been scored before.

**Access.** Evaluators have no repository, no web, no memory of other sessions and no tool except reading the packet. The same limits apply to all families. The runner keeps a record of the settings, the full input and the raw output of every context.

**Names.** Models may know a character or have seen this public repository in training. Packets should use role labels in place of names and titles where that leaves the evidence intact. After scoring, each evaluator is asked whether it recognized the character. Results are reported with and without the recognized cases.

**What blinding cannot do.** A famous character stays recognizable without a name. The candidate is longer, and an evaluator may guess that it is new. A Claude-family session wrote the candidate, so Claude evaluators may find its wording easier to follow. The casebook, once in a public repository, can enter later training data. These limits must appear in the report.

## 6. Procedure

1. The owner approves the study, the texts, the sample, the margins in section 8 and the budget.
2. The analysis plan is written and locked, with code tested on invented data.
3. Texts and packets are frozen, and their fingerprints are recorded. Every cited source is checked again for authority and currency.
4. The evidence panel reads each packet without either text. For every axis it records whether the evidence supports a judgment, where the tests are, and whether an exception is located. These readings are the reference for Q2 and for unsupported axes. They contain no scores.
5. A dry run on two invented packets checks the form and the tools. Its answers are discarded.
6. The order of profile, text, family and repeat is randomized.
7. The contexts run. Failed or malformed runs are repeated under a rule fixed in advance, and every failure is kept.
8. Leakage and settings are checked. Then the data are locked.
9. Rationale readers classify a random sample of answers, stratified by axis and region of the scale, plus every 0, 1, 9 and 10.
10. The analyst runs the locked plan on coded arms. The codes are then opened and section 8 is applied.
11. Published scores are compared last and reported separately. A match is not a goal.
12. Disagreements worth settling go to adjudication, which is a different task with its own context. It cannot change the study's data.
13. If the result favours adoption, the reserved profiles are scored by fresh contexts as confirmation.

Deciding whether a profile may be scored at all remains the business of the eligibility rules. The study records what evaluators say about sufficiency. It never forces a score on an axis that they call unsupported.

## 7. Measures

All results are reported per axis. The seven axes are never added up or averaged into one figure.

| Measure | How it is read |
| --- | --- |
| Difference between families on the same packet and text | Distribution, median and mean absolute difference. Exact, within 0.5 and within 1 |
| Difference between two runs of one family | The noise floor. A gain smaller than this is not a gain |
| Signed difference, candidate minus 1.2, within one family and packet | Direction and size of any shift, by stratum and by region of the scale. A shift is described, not judged |
| Use of 0, 1, 9 and 10 | Always beside the evidence panel's readings. Four counts: supported and given, supported and not given, unsupported and given, unsupported and not given |
| Alternatives | Share that name the credible rival. Share whose reason is "contradicted" or "not shown", and how often the packet bears that out |
| Source of disagreement | Rationale readers classify each gap of 1 or more as fact, meaning of the conduct, meaning of the axis, or place on the scale |
| Grounding | Share of rationales whose citations exist in the packet and support the claim |
| Unsupported axes | Share scored although the evidence panel found no support, and share refused although it found support |
| Carry-over between axes | Share of rationales that argue from another axis. Associations between axes, compared between texts for the same packets |
| Flagged boundaries | Disagreement at each boundary that the design report calls uncertain, compared with the other boundaries |

**Reading the numbers.** Scores are ordinal. A mean difference summarizes direction and nothing more. The profile is the unit of sampling, so intervals come from resampling profiles, not answers. With 20 to 30 chosen profiles the intervals will be wide, and the results describe this sample.

An ordinal agreement coefficient, such as Krippendorff's alpha for ordinal data or a weighted kappa, may be reported for each axis. Such a coefficient depends on how far apart the profiles are. A text that merely spreads scores out can raise it without improving any judgment. It is therefore always shown beside the absolute differences. High agreement does not establish validity, least of all between models trained on similar text.

**Partial checks of validity.** Agreement cannot show that a text measures what it should. Two additions would help:

- *Matched pairs.* Invented packets come in pairs that differ in one fact. One pair per axis tests an end of the scale, as section 4 describes. One kind of pair changes something an axis should notice, such as a refusal that was honoured or overridden. The other changes something it should ignore, such as a war setting instead of a bakery, eloquence, or the number of victims. The score should move in the first case and stay in the second.
- *Single-axis contexts.* For a few profiles, seven contexts each score one axis. A systematic difference from the seven-axis contexts would show how much one judgment colours the next.

## 8. Decision rules

The figures are starting proposals. The owner fixes them before anyone opens a packet, and they do not change afterwards.

**The candidate may go to the owner for a decision on adoption only if every condition holds.**

| | Condition |
| --- | --- |
| D1 | At least nine in ten of the 0s and 10s given under the candidate meet that text's own conditions, as judged by rationale readers and the evidence panel. The share that fails is no larger than under 1.2 |
| D2 | The candidate does not increase the share of unsupported axes that receive a score |
| D3 | On no axis is the mean absolute difference between families more than 0.25 larger than under 1.2. On at least two axes it is smaller by more than the noise floor |
| D4 | Matched pairs and pre-named contrasts between profiles keep their order in every family |
| D5 | Carry-over between axes does not increase |
| D6 | The gain does not come from one family alone, in particular not from Claude alone |
| D7 | Conditions D1 to D6 still hold on the reserved profiles |

**Revise** if a condition fails for a reason that can be located in one rule or boundary, and the rationales show how the text caused it. Change only that. Test the final text with new contexts and with profiles that played no part in the revision.

**Reject** if D1, D2 or D4 fails in two or more families, if the gain disappears on the reserved profiles, or if agreement rose only because evaluators used less of the scale or moved to its ends together. A candidate that agrees better by erasing a real distinction, or by scoring what the evidence does not support, has failed.

**No decision** is also a possible result. If the intervals cover both a useful gain and a loss, 1.2 stays.

**Never count as success:** more endpoints, more spread, closeness to published scores, longer rationales or higher stated confidence.

**Harmful outcomes to report even if every condition holds:** endpoints given because the text permits them; exceptions invented to avoid a 10, or explained away to reach one; scopes narrowed until an endpoint fits; matching of phrases in place of reasoning; lower P and A for unlikable characters than their conduct supports; results that differ between quiet and violent genres when the conduct does not.

**Stop the study** when an evaluator has seen a score, the other text or the casebook; when packets differ between arms; when a cited source changes or loses authority; when the model that answered is not the one recorded; or when more than one run in ten in either arm is unusable. One interim check is allowed, after the first eight profiles. It can stop the study because D1 or D2 is failing badly. It cannot stop it for early success.

## 9. What stands in the way today

| Obstacle | Why it matters | What would remove it |
| --- | --- | --- |
| No tool builds identical packets | The `blind-packet` command prints scope and routes. It does not freeze passages, hide names or keep evaluators out of the repository | A packet builder and a check of its output, approved as separate tooling work |
| The two rule texts are not prepared | The present rules mix evaluator guidance with administration and name fictional examples | The neutral versions described in section 3, each checked against its source |
| Most inherited rows are not bound to an exact scope | Two evaluators could then be judging different periods | Use bound rows only. Binding others follows the eligibility rules and is not part of this study |
| No usable profile outside the development group has a published 0 or 10 | Q2 cannot be answered from real cases | The three remedies in section 4 |
| Five bound rows cite files that are not classified as current authority | Validation would refuse a new record on them. One is the only bound row with a 10 that is neither a development case nor on hold | Their projects add the missing metadata |
| The queue lists 21 projects on an evaluation hold, with 13 bound rows among them | No new judgment may be made on their characters | Leave them out while the hold lasts |
| Some cases have no usable source here | A packet would have to be invented | Leave them out. Admitting sources is a separate decision |
| Collectives and characters whose conduct a player chooses | The rules in force cover individual persons with authored conduct | Leave out collectives. Use a player role only where the scope fixes one authored version |
| The scheduled assessor's exact configuration is left out of the published records by policy | The operational control cannot be reproduced | Obtain it from the owner before the runs |
| The other two model families have not been used in this project at the versions named | Context limits, refusals and output formats are unknown | A dry run on invented packets, and a rule for refusals fixed in advance |
| The repository is public | Models may have read scores, and later models may have read these files | The recognition question and the comparison without recognized cases (section 5) |

## 10. Readiness checklist

Nothing here is ready unless it says so.

| Item | State |
| --- | --- |
| Candidate text, complete and frozen | Drafted. The owner has not reviewed it |
| Answers to decisions 2 to 5 of the design report | Open |
| Neutral versions of both rule texts, checked against their sources | Not prepared |
| Sample approved, each profile checked again for authority, hold, scope and currency | Proposal only (section 4) |
| Reserved profiles chosen and kept away from anyone who may revise the text | Proposal only (section 4) |
| Packets built, checked and fingerprinted | Not prepared |
| Invented matched pairs | Not prepared |
| Answer form that is neutral between the two texts | Not prepared |
| Exact model versions, settings, context limits and costs for three families | Not known |
| Configuration of the scheduled assessor | Not known |
| Evidence panel, rationale readers, analyst and adjudicator named, and kept apart | Not named |
| Analysis plan, margins, noise floor rule, failure rule and stopping rules locked | Proposed in sections 7 and 8 |
| Place to keep the results outside the assessment and calibration records | Not decided |

## 11. Approvals needed, in order

1. The owner reviews the candidate and settles decisions 2 to 5 of the design report.
2. The owner approves or changes the sample, the reserved set and the margins.
3. The owner approves the tooling work and the budget, which covers about 288 contexts for 24 profiles plus the operational control.
4. A separate commission starts the study. This file is not that commission.
5. After the result, the owner decides on adoption, revision or rejection. Adoption would then follow the list in section 11 of the design report.

Until then method 1.2 stays in force, and the study's results enter no score, screening, anchor or calibration record.
