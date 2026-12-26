# UCRM v1.0: design record, 2026-12-22, amended 2026-12-23 and 2026-12-24

This record explains how the [UCRM specification](../analytical-methods/UNIFIED_CHARACTER_RECONSTRUCTION_MODEL_SPEC.md) came to say what it says. It is a report. It sets no rule and is not evidence about any character. Sections 1 to 6 describe the first version, with later changes noted. Section 7 covers the amendments that followed the external review. Sections 1–10 record the design and tests as of `2f69a79e8`. The [authoring and adoption amendment](#11-authoring-and-adoption-amendment) describes the current proposal and a first pilot. [Section 12](#12-three-local-trials) covers the changes made after three local trials and in the review that followed them.

**Original proposal at `2f69a79e8`.** Approve the specification as the repository's standard for representing reconstruction models that declare it. It binds only those models. It is recommended for a new architecture that includes reconstruction, without obliging one to justify another choice, and optional everywhere else. Short amendments to three governing documents, one template and the routing table register it. No model is converted, no assessment changes, and no tool, schema or CI check is added.

**Basis.** Drafted against `main` at `5e482e5aea1bdc7ae5729581c04eb0f3917d0302`, which is the state that the counts below describe. The corrected Ayanokōji model (v1.1) was then still in [pull request 1055](https://github.com/deep-blue-zero/anime-manga-ln-games-analysis/pull/1055) and was read as a design reference only. It has since been merged, at `a5fe29fa3c65e34068a62e0c0b9490596712bb2a`, which this record is published on top of. That adds one model to the counts and changes no finding.

## 1. What the four models show

Two reviewers read the models separately from the author. One compared their form, and the other examined time, provenance and test records. Counts come from their scripts and are approximate where they say so. No claim was checked against a novel or an episode.

| Model | Strongest at | Weakest at |
|---|---|---|
| Ayanokōji Kiyotaka (COTE), [v1.0](../../series/classroom-of-the-elite/06%20Character%20Reconstruction/Operational%20Models/COTE_CHAR_MODEL_AYANOKOJI_KIYOTAKA_THROUGH_Y3V05.md) and [v1.1](../../series/classroom-of-the-elite/06%20Character%20Reconstruction/Operational%20Models/COTE_CHAR_MODEL_AYANOKOJI_KIYOTAKA_THROUGH_Y3V05_V1_1.md) | Addresses, dates, state boundaries, mandatory exclusions, abstention | Long citations dominate the text. Evidence is pooled by record, dates sit inside prose, and no line of argument is visible |
| [Yang Wen-li](../../series/legend-of-the-galactic-heroes/06%20Character%20Reconstruction/models/LOGH_MODEL_YANG.md) (LOGH) | Compact rules with their exceptions. A record of revised, rejected and open readings | Needs other registers to interpret. Table columns change meaning |
| [Nishikigi Chisato](../../series/lycoris-recoil/03%20V2%20Working%20Artifacts/04%20Character%20Reconstruction/LYCORIS_RECOIL_CHISATO_OPERATIONAL_RECONSTRUCTION.md) (Lycoris) | Choice under stated conditions, organized by what she has been told. Confidence that differs within one prediction | Rules have no IDs. A search by artifact type misses the file |
| [Shibuya Kanon](../../series/love-live-superstar/05%20Specialist%20Synthesis/Independent%20AV%20V2.4/models/LLS_KANON_RECONSTRUCTION.md) (Love Live) | Rival explanations with their own tests, disconfirmers, limits of transfer | Structure lives in sentences. Evidence is cited by physical line. The file is a noncurrent draft |

**The finding that shaped the specification.** COTE's first Ayanokōji model parsed, had every contract field and was labeled as reviewed. Its correction changed 39 entries and 41 wordings. By the reviewer's grouping, 19 of the 41 said more than the passage or stated an inferred inner state as fact, 13 had a wrong actor, date, count or event, and 9 omitted or merged something. A format check could have caught one at most. Evidence belonged to the record as a whole, which may have made it harder to see which field lacked support. That explanation is a judgment. It would not account for the 13 plain factual errors.

**Other findings that led to rules**

| Finding | Where it went |
|---|---|
| In the 49 COTE models, `knowledge.state` has 130 values in 270 records, and 11 rules hold a sentence where a code belongs | A few closed vocabularies, with a note beside them; everything else is prose |
| `tests` is empty in 326 of 359 rules | No field that implies a process nobody ran |
| `alternatives` means rival explanations in the contract and other responses in about nine models, judging from the first two or three rules of each | `rivals` and `also_plausible` are separate |
| In 212 of 336 relationships, the text names a volume later than the record's start | Dated statements instead of dates inside prose |
| None of Ayanokōji's twelve relationships names the rule it changes | Typed links from relationship to rule |
| `R01`, `D1`, `V00` and `Y1` each mean different things in different projects | Whole-word ID prefixes |
| Hand-typed `evidence_through` is later than the last cited unit in 91 items by one script and 134 by another that counted more record types, and hid one state from a query | Derived dates are never typed |
| About half of LOGH's sampled chapter locators were wrong; COTE's Year 1 spine numbers shifted between extractions | Stable project IDs beside native locators; no bare line numbers |
| In LOGH, 4 of 19 tested supplements still matched the published draft. In COTE, 1,199 entries changed after the sealed test while the version stayed 1.0 | Results bound to digests, with the applicable state computed |

**What Chisato's and Kanon's models would lose in COTE's fields**, and what is intended to hold it here: the governing contradiction (`executive_profile`, `central_tensions`), what the character attends to first (`APPR`), confidence that varies inside one prediction (`support.part`), rivals with their own tests (`rivals`), a third person who changes the outcome (`mediated_by`), what the audience knows and the character does not (`KNOW.reader_learns`), warnings about reading speech (`reading_cautions`), worked cases that change one condition (applications), and portrayals by different authors (branches and continuities). A reviewer's trial conversion (Section 6) shows that some of it still does not fit.

**Not generalized from COTE:** school-year selectors, required `polity`, the four strategic modes, compulsory leverage and refusal slots, text-only voice, and the Ayanokōji file as a template. It is the outlier among its own project's models.

## 2. Existing practice

406 Markdown files in 20 series carry `artifact_type: character_reconstruction_model` in their front matter, and all 406 carry the full authority quartet. By the share of text in each form, 49 are mainly embedded YAML (all COTE), 27 mainly tables, 123 mainly prose and 207 mixed. The thresholds are arbitrary. The median size is about 25 KB. No `.yaml` file is tracked under `series/` or `studies/`. At least 55 more files look like models under other type names. This is why the specification leaves undeclared models alone, and why conformance has a transitional level.

## 3. Conflicts found, and how each was resolved

| Conflict | Resolution |
|---|---|
| The brief preferred `MODEL.yaml` as canonical. The repository reads authority only from Markdown front matter, so YAML can never be current evidence | Content and authority are separated. YAML may be canonical for content; the generated `MODEL.md` is the only citable authority carrier. A package cannot become current until the owner approves a renderer. The single form works today |
| Every edit to a cited file makes capability assessments stale, but validation results arrive after publication | Results live outside the model and outside its digest |
| MACRP Section 7.3 lets an unchanged rule keep its results. A rule can be unchanged while what it depends on changes | For a model that declares conformance, "unchanged" includes the closure, now with every mandatory dependency and the evidence beneath it. MACRP Section 7.3 says so, because MACRP would otherwise prevail |
| Method Section 11.1 says that its descriptions of warrant "add no status, grade or readiness category". A determinacy label could look like one | Determinacy describes a single answer, never a rule or a character, and does not replace the reasoning in words. COTE's names were adopted and credited. The reviewer of temporal and validation practice had advised putting them in the Method instead. That was declined for now: a Method amendment would reach every model, and this reaches only those that declare UCRM. Section 9 leaves it open |
| `UNRESOLVED` and `OPEN` belong to several vocabularies | Codes are always written with their field name. No owner's list was changed |
| The brief named a `governance/…` branch. The repository audits only `agent/…` and similar branches, and [the lifecycle policy](../policies/BRANCH_LIFECYCLE.md) sends governance work to `agent/governance` | `agent/governance` was used, as the brief allowed |
| `MACRP-F` already names the full-reread mode, so COTE's shorthand for test F would be ambiguous | Tests are written `MACRP_TEST_A` to `MACRP_TEST_G` |
| The capability specification already owns scenario readiness | `PERM` records an author's bound on use, and must not be reported as readiness |

## 4. Principal decisions

1. **Attach evidence to statements** in the fields where errors clustered (inner states, causes, exceptions), and allow pooled evidence elsewhere. Requiring it everywhere would make models unreadable and tedious to write.
2. **Strings only.** This reuses the canonical JSON profile and the YAML restrictions the repository already has. It also removes silent retyping (`12:06` becoming `726`).
3. **`wording_needs`.** COTE's tested rule says to use only wording dated by the cutoff, but the wording is not dated. An author's declaration, defaulting to "needs everything", makes the rule computable and fails toward withholding.
4. **Two positions in a query.** One boundary cannot serve as both story point and evidence cutoff in a nonlinear work.
5. **Three kinds of `revises`.** Corrections, reinterpretations and real change behave differently under an earlier cutoff.
6. **Prose has a permanent place.** Renderers print it and never write it.
7. **Rules are not executed.** Modifiers have five defined meanings, no weights and no default order.

**Departures from the brief's illustrative rule structure**

| Brief | Specification | Reason |
|---|---|---|
| `epistemic.determinacy` on a rule | On a scenario application | It depends on the scenario |
| One `confidence` and `extrapolation_distance` | A list of pairs, each optionally for part of a response | The Method grades confidence at a distance, and Chisato's model needs parts |
| `response.alternatives` | `also_plausible`, with `rivals` separate | The word had acquired two meanings |
| `span.evidence_through` | Derived | Typed values were wrong |
| `validation.tests`, `validation.status` on the rule | External records, state computed | A stored status goes stale, and storing it changes the tested content |
| `revision.superseded_by` on the rule | `revises` on the newer record only | One direction to maintain; the other is computed |

## 5. Feasibility test of the first version

A disposable prototype was written to find out whether the rules can be implemented as worded, and rewritten after the reviews from the revised text. It is about 400 lines, is not in the repository and is not a tool. It loads a single-form file, checks it, resolves dated queries, assembles packages, renders a rule and computes digests with the repository's own serializer.

On the [synthetic model](../analytical-methods/UNIFIED_CHARACTER_RECONSTRUCTION_MODEL_EXAMPLES.md) of 38 records it reports no errors. It caught all 30 defects planted by the author: values that change type when unquoted, a sentence cut by an unquoted comma, duplicate keys and IDs, dangling references, unknown keys and vocabulary at three levels, typed derived dates, endings without evidence, positions outside the order, rules resting on one occurrence, inner states without evidence, rules that exclude nothing, promotion without a test, misdated or baseless claims, faulty `wording_needs`, performed voice drawn from prose, missing coverage, undated limits and revised records without a new revision number. The author chose the defects, so this shows that the checks can be written, not that they are complete.

**Trying it found faults in the draft specification**, all since corrected:

| Fault | Correction |
|---|---|
| At V3 a belief was returned with "false", which is the V4 revelation | `story_truth` is shown as unresolved until its own evidence |
| Notes on absence describe the whole boundary, so they mention later volumes | Notes are replaced at earlier cutoffs |
| An explanation discussed a later counterexample, though the rule's supporting evidence was all earlier | Explanations need everything the record cites |
| Flags such as `REOPENED` told the respondent that something changes later | Operator only |
| Plain text that needed all the evidence hid a rule's trigger, and so most of the rule | `wording_needs` may be set once for a record |

**The first prototype was too lenient.** It passed an example that broke several of the specification's own rules, which reviewers then found by reading. The rewritten one also found an example sentence that YAML had silently cut at a comma. Section 7 of the specification now warns about that.

**One leak no structural check would have found.** The first draft of the synthetic voice profile warned against a speech about Mio's childhood while citing only V1. The reader does not learn of that childhood until V3. It was noticed because the author had listed the late words to search for. Undeclared hindsight remains a matter for human review.

**Not tested:** a complete real character, a real branching or live-service work (only small changes to the synthetic model), a large model, evidence sidecars, a full renderer, cross-platform output, or whether anyone can write such a model at reasonable cost.

## 6. Independent review

Three reviewers read the draft in separate contexts, without the author's conclusions. One checked governance and authority. One tried to implement and break the rules from the text alone. One represented an analyst and a language model, and converted two excerpts of real models. All three are agents of the same model family as the author, and the governance reviewer ran the author's prototype, so their agreement is not fully independent. They worked read-only, and their reports are summarized here, not reproduced.

**Measured cost of conversion.** Kanon's rule R05 with her paragraph on Chisato grew from 386 to 1,322 words (3.4 times), and one row of Chisato's information-state table from 120 to 455 (3.8 times). About 78% of the YAML characters were keys, IDs, codes, punctuation and absence notes. The conversions also lost some meaning and sharpened some falsely. They were a private exercise on the draft, and were not repeated on the revision.

| Finding (raised by) | Disposition |
|---|---|
| Records of another route could reach the respondent, and an undated record could bypass the cutoff (implementation) | Accepted. Scope is applied first, in every mode. Undated records pass the same cutoff |
| An ending disclosed late left no state (implementation) | Accepted. An ending counts only when it is disclosed |
| Promoting a rule voided the test that promoted it (implementation, governance) | Accepted. Maturity, the link to the test and evidence reviews are outside the digest. `promoted_by` added |
| Digests stayed equal when a state, a domain or the story order changed (implementation, governance) | Accepted. The closure now includes them |
| `VERIFIED` turned a dated audit into a badge on the model (governance) | Accepted. The level is removed. Independent verification is a validation record about one digest |
| Conformance was called opt-in here and a default there (governance) | Accepted. One wording throughout: recommended for new architectures, optional otherwise |
| The example declared itself native and broke the specification; its packages dropped parts of a rule; both sample answers claimed too much (usability, implementation) | Accepted. The example, packages and answers were rebuilt, and the checks tightened |
| Prose could not say anything that a field did not (usability) | Accepted. It may, if it cites its evidence |
| A withheld exception left its rule looking unqualified (implementation) | Accepted. The respondent is told that an exception is attested and where |
| Hindsight in statements about the whole source, in titles and in confidence grades (implementation) | Accepted. `BOUNDARY` wording, neutral titles, and confidence withheld when any support or counterevidence is |
| Closure could grow without limit (implementation) | Accepted at the time as one step, with interacting rules as stubs. The external review showed that one step is too few. Section 7 replaces it with a complete closure, still bounded |
| Required fields pressed authors to invent (usability) | Accepted. Any required field may be absent-marked, and an observed rule has a short form |
| No way to say "claimed only for this stretch", and old speech habits shown after a break (usability) | Accepted. `asserted_through`, and `during` on recipient profiles |
| Nothing said about giving a model whole (usability) | Accepted. Allowed, with its exposure recorded; a way to assemble by hand is described |
| Audiovisual claims were not tied to an inspection lane (governance) | Accepted. An entry in a permitted lane is required, and the header separates lanes of evidence from lanes inspected |
| `STRENGTHEN` was allowed for a second look or a new domain (governance) | Accepted. The table now defers to MACRP Section 8.1 |
| A disagreement between YAML and Markdown was said to end currentness (governance) | Accepted. It is a defect. Only front matter and the authority graph decide currentness |
| Determinacy belongs in the Method (governance, citing earlier advice) | Declined for now; see Sections 3 and 9 |
| Rules above `OBSERVED` carry heavy fields; cut the roadmap, tool table and digest rules until tools exist (usability) | Partly. The short form was added. The contracts stay because the task required them, and they bind no one until tools exist |
| Undocumented rule conflicts cannot be computed (implementation) | Accepted. It is the author's review duty, and the package marks "interaction not recorded" |
| Statements in this record were wrong or too favorable: the count of 413 files, the cause of COTE's errors, the retrieval comparison (governance, usability) | Accepted and corrected |

**Second round.** A fourth reviewer, new to the work, read the revision, implemented retrieval again from the text and found 3 blocking, 9 material and 8 minor defects. All were accepted. The main ones:

| Finding | Correction |
|---|---|
| Coded fields, such as an interaction's outcome, had no cutoff | Codes that state a conclusion need everything the record cites. References to records that do not qualify are removed |
| Modifiers and closed counterexamples could disappear silently, and a stub dropped the other rule's exceptions | The notice of a withheld exception covers them, a counterexample is returned after its period ends, and a stub carries a line for each |
| Promotion still voided an operational result, because the package prints maturity and version | The package digest leaves them out |
| Looking back, a later event could be presented as true at the earlier point | Such statements are labeled "later than S". Evidence entries may carry a story position |
| The example still held hindsight: a motive about people being hurt was dated before anyone is hurt | Reworded, and four records re-dated to their first evidence |
| `COMPATIBLE` contradicted the ban on deviations, and declaring it would have changed cited files | It is declared in the mapping document only |
| Digests could not be reproduced from the text | The hashed objects are defined |

Most of the retrieval and digest defects from the two rounds have a small test in the prototype. The last corrections of this round were checked by the author only, and this record predicted that a third reader would probably find more. The external review and Section 7 did.

## 7. Amendments after the external review

Two external reviews reached the draft pull request: a set of seven findings from the owner's reviewer, and an automated review comment with three. Both were treated as input to be checked. All ten were found to be right in substance. Several were resolved differently from the way they were put.

### 7.1 External findings and their disposition

| Finding | Author's own check | Resolution |
|---|---|---|
| **1. One-step closure can omit something indispensable** (both reviews) | Confirmed. In the published example, a change to a motive that another motive yields to left the rule's digest unchanged | Accepted. Section 17.3 sorts every link into mandatory, provenance and optional, by field. The closure is the smallest set that satisfies one table, so cycles end and order does not matter. Optional links are never followed. `depends_on` was added for dependencies that no field expresses, and `XFER` joins when a rule is used outside its domains |
| **2. The consequences of incomplete applicability are not stated** | Confirmed. The flags existed, and nothing said what a respondent may do with them | Accepted. Section 18.2 has one table from each mark to two questions: can the rule support a prediction, and can it decide between response families? The answers use the existing determinacy, permission and confidence terms. No new scale. Two marks were added, `BASIS_INCOMPLETE` and `NO_TRANSFER_RECORD` |
| **3. "Only the first supports a claim about the character"** | Confirmed. It excluded legitimate audiovisual characterization, and conflicted with the audiovisual method, which allows such inference | Accepted. Section 16 keeps conduct, presentation, inference and unresolved attribution apart, with five conditions for an inference. Presentation alone still supports no event, knowledge or shown ability |
| **4. Substantive prose can sit outside the digest** | Confirmed for the specification. The example itself held one such sentence | Accepted, with a small addition. Commentary is limited to navigation, and a `NOTE` record holds argument that spans records. A digest over all commentary was considered as the main remedy and rejected: it would show that a stray qualification had changed, and still never deliver it |
| **5. Every user of a model must read the whole specification** | Confirmed in the routing row | Accepted. Section 1.1 says which sections each task needs, and routing points there from a single row. A separate consumption document was considered and rejected, because two texts would drift apart. Sections 18.1 to 18.3 are written to be handed to a respondent as they stand |
| **6. The roadmap does not put the cost question first** | Confirmed | Accepted, with the changes in Section 8 |
| **7. Examples and adversarial tests** | The earlier tests did not cover these cases | Accepted. See 7.3 |
| **8. A result can stay current although maturity, promotion or commentary changed** (comment) | Confirmed. Those fields are outside the digest by design, so that a promotion does not void its own test | Accepted differently. Putting them into the digest would restore the earlier defect. Each result now states what it is bound to. A structural result is bound to the exact file, so any change ends it. An operational result is bound to what was delivered, including the whole-model case |
| **9. Dependencies are filtered before they are checked** (comment) | Confirmed. The prototype had tested the right order. The text had stated the wrong one | Accepted. Records are judged as stored, and links are removed last |
| **10. The closure invariant is not guaranteed** (comment) | The same as finding 1, with evidence beneath a claim added | Accepted. The digest follows provenance to the end |

### 7.2 Trade-offs

| Choice | Gain | Price |
|---|---|---|
| Complete closure over mandatory links | No silent omission. Two implementations can agree | Packages and invalidation grow with the density of links. A size warning and the pilot watch this |
| Interacting rules stay stubs unless the interaction is decided | The closure does not run through every rule | A respondent sees the other rule and may not predict from it |
| Full evidence is hashed, and a short form delivered | Exact provenance without filling the context | A respondent must ask for more detail |
| A missing dependency is marked by field, and the reason goes to the operator | The gap is visible | The respondent can infer that something exists later |
| The specification fixes what a package contains, not its layout. Its digest is over the delivered text and is never recomputed | Simple, and it claims no more than was shown: separate readings agreed on every static closure, and on dated packages only after the layout was guessed alike | An operational result ends when the assembler changes |
| Strict loss of promotion | Consistent with MACRP Section 7.3 | Some changes that do not matter cost a retest |
| The specification grew from about 12,600 to about 17,700 words | The contracts are explicit | It is long. Section 1.1 limits who has to read it. If the pilot is unfavorable, Sections 17, 20 and 23 are the first to cut |

### 7.3 What was tested, reviewed by hand, or left

The prototype was extended to about 560 lines. It is still disposable, is not in the repository and is not a tool. All test counts are of cases written by the author, so they show that the rules can be implemented as worded, and not that they are complete.

- **Planted structural defects:** 32 of 32 caught.
- **Retrieval and digest checks carried over:** 25 of 25 pass. One expectation was changed on purpose, since a withheld confidence is now shown as missing rather than left out.
- **New focused checks:** 69 of 69 pass. Two failed at first. In one the check was too strict: two limits applied, and it expected one. The other was a fault in the prototype, which had lost the link from a record to its replacement.

| Required case | How it was covered |
|---|---|
| Mandatory motive several links away | Programmatic: delivered, and a change three links away changes the digest |
| Cycle | Programmatic: ends, keeps every record, same set from either side and in 20 record orders. A reviewer's separate implementation agreed over 200 |
| Optional reference | Programmatic: does not expand the closure or change the digest |
| Mandatory dependency withheld by the cutoff | Programmatic: marked with its field, reason to the operator only |
| Withheld exception that could reverse the answer | The notice is programmatic. What a respondent then does (Section 18.2) was reviewed by hand only |
| Required knowledge not possessed | Programmatic: undisclosed, ended, suppressed, unresolved and held |
| Rule outside its state | Programmatic, including a state that is not yet disclosed |
| Transfer to another domain | Programmatic: with and without an `XFER`, and with limits on the new domain |
| Changed occurrence beneath a claim | Programmatic: digest changes. An unrelated occurrence changes nothing |
| Presentation supporting an inference | Programmatic for form, in audiovisual and prose cases. Whether an inference is good was reviewed by hand |
| Substantive prose in retrieval and digest | Programmatic for `NOTE`. Whether commentary is free of substance needs a reader |
| Budget too small | Programmatic: whole rule groups are removed and named, or assembly fails |

**Not implemented or not tested:** a real character; per-branch endings and exclusive branches in the closure digest; package form and its renderer; the file digest and the computed validation states; the promotion check in Section 20; `RETROSPECTIVE` beyond its labels; whether any respondent is in fact misled by a mark or a gap; and whether respondents follow Section 18.

### 7.4 Final independent review

Three reviewers in fresh contexts read the amended files before this section was written, and were told not to open this record. **A** checked governance. **B** received only the specification and Part A of the example, and implemented retrieval and digests from the text. **C** represented a literary analyst and a respondent, sketched one small excerpt from each of the four models privately, and answered the example's questions. No model file was changed.

**Limits on their independence.** All three are agents of the same model family as the author, so shared blind spots are likely, and their agreement is not independent corroboration. The author wrote their questions. A and C could see the author's wording in the diff and the examples. B saw no other implementation and no conclusion. None opened a source work.

**The most useful result.** From the text alone, B computed the same digests as the author's prototype for the model and for all four static closures. No dated package matched. The text left the delivered form of a withheld record open in seven places. That is why the claim about package digests was narrowed, and later dropped (Section 7.5).

| Reviewer | Finding | Disposition |
|---|---|---|
| B | Blocking. In a transfer, limits on the target domain were lost, including an instruction to abstain | Accepted. A domain asked about counts as the rule's own, and `XFER` brings the limits on its targets |
| B | Blocking. A withheld `yields_to` could be read as silent or as marked | Accepted. What steps 3 to 6 withhold is not a removed link |
| B | Blocking. The form of withheld content was undefined, yet hashed | Accepted. Section 17.4 defines it, and the digest is compared within one assembler only |
| B | Later knowledge leaked through priorities, codes of access, kinds of absence, ending dates, link fields and unlabeled later events | Accepted, six corrections. Two weaker signals are accepted openly: the notice of an exception, and missing confidence |
| B | The capped maturity never reached the respondent | Accepted. Delivered, not hashed |
| B | A version number alone voided whole-model results | Accepted. It is left out of the model digest |
| B | A permission for another person bound the scene | Accepted. Scopes are matched with the question |
| B | An `ABST` notice listed ordinary evidence at early cutoffs | Accepted. It goes to the operator only |
| B | Links should resolve to a record's successor | Partly. It is enough that one of several named versions qualifies. Following successors automatically would hide that a rule's basis has changed |
| B | Stubs carried no qualifying note | Accepted |
| C | Blocking. Prose had no way to record presentation, such as a narrator's irony | Accepted. `attribution` is a core evidence field and `presentation_basis` a shared one |
| C | An undated explanation disappears with its qualifications, and the example showed it | Accepted. An explanation may be a list of dated statements, and the example has a `NOTE` |
| C | The respondent was asked for distance without a definition or the observations | Accepted. Both are now supplied |
| C | Both sample answers claimed too much | Accepted and corrected |
| C | `priorities`, `characteristic_errors`, `yields_to` and `bridge` invited invention, and the example contained some | Accepted. The first three are loosened, and the example's bridge now says what is not shown |
| C, A | Presentation could still support events. `UNRESOLVED` was a loophole. A song performed in the story was classed as presentation | Accepted. All three corrected |
| C | Dreams and imagined scenes had no place | Accepted. They are recorded like narrated thought |
| C | Shorten: one line for unrecorded fields, defaults for evidence entries, no summary on observed rules | Deferred to the first pilot conversion, which should measure them. Adding shorthand before anyone has used the long form could be wrong in new ways |
| A | Promoted rules would be demoted by a wider boundary alone | Accepted. If only the header changed, a recorded judgment keeps the promotion |
| A | The promotion check omitted that the rule must have survived a valid test | Accepted |
| A | The reading table gave operators and checkers too little, and choosing a format too much | Accepted |
| A | An audiovisual entry could not say how delivery was observed | Accepted. `observed_as`, using the audiovisual method's own classes |
| A | A new architecture had to justify not adopting UCRM | Accepted. It is a recommendation without a duty to explain |
| A | Method Section 5 (interiority access) and situational change outside stress have no named field | Declined for now. Routes, voice layers and rule modifiers carry them. The pilot will show whether that is enough |
| A | Eight smaller points: pointers, packet-only wording, home of applications, sidecar digest, roadmap order and similar | Accepted |

### 7.5 Second check

After the corrections above, B implemented the revised text again and A reread it. Neither found anything blocking. B again computed the same model digest and the same four closure digests, and the same records, stubs and marks at every cutoff tried, apart from one mark that the text had not assigned to stubs. Its V2 package matched the author's exactly once one optional field was read the same way.

| Reviewer | Finding | Disposition |
|---|---|---|
| B | A normative layout for the package, hashed, is not worth its complexity | **Accepted, and it replaced a table.** Section 17.4 lists what a package contains. The delivered text is kept and hashed. An operational result is bound to its closures, passages, query and assembler |
| B | An operational result could not be recomputed from what was recorded | Accepted. `delivery` now names the starting records, size limit and assembler |
| B | One later corroborating scene unsettled a belief at every earlier cutoff | Accepted. The code follows the record's `wording_needs` |
| B | A link to a replaced record broke | Accepted for corrections and reinterpretations: the link leads to the replacement. Declined for successor states, where the character has changed |
| B | An emptied required list, disclosed targets outside their period, the size rule, and three contents without a place | Accepted |
| B | Deliver an interacting rule in full, in place of a stub | Declined. A respondent holding the full rule is more likely to predict from it, and that is what the stub prevents. The pilot can compare the two |
| A | Section 20 contradicted itself on header-only changes, and missed the case of an identical closure | Accepted |
| A | No revision kind covered a change of maturity | Accepted. `MATURITY_REVIEWED` |
| A | The example understated what is delivered | Accepted. It now prints the omitted fields and counts the fixed instructions: about 2,000 and 2,200 words, against about 3,500 for the whole model. **At this size retrieval saves little** |
| A | The example's answers and one transfer statement still claimed slightly more than the package supports | Accepted and corrected |
| A | The interiority-access and situational fields are still missing; audio-only sources have no lane value | Declined for now. The first is a pilot question. The second belongs to the lane policy, which this change does not amend |

The corrections made after this second check were tested with the prototype and reread by the author only.
## 8. Pilot and serialization experiment

**The question to settle.** The main open question is whether the added structure is worth its cost. The 3.4 and 3.8 times in Section 6 come from two small excerpts of the first draft. They are observations and not representative figures. They also measure what is stored, which is not what a respondent receives.

**Pilot.** The external review proposed an order, and it is adopted: Yang, Ayanokōji, Chisato, Kanon. It runs from the cheapest test of cost to the hardest tests of expression. The author adds three things. The first conversion is moved ahead of every tool, because it can be done by hand and its result decides whether tools are worth building. An unfavorable result at one step should lead to simplification before the next, and not to four conversions of the same form. Yang's step should also try the two savings that Reviewer C proposed: one line that lists unrecorded fields, and defaults for evidence fields. Section 25 of the specification lists what each step measures. No conversion was made for this pull request.

**Experiment.** The question is whether form matters when content is held constant.

| Element | Design |
|---|---|
| Arms | Structured YAML; compact Markdown tables; analytical prose; UCRM hybrid. A no-model arm shows how much the respondent already knows |
| Second factor | Whole model against an assembled package, since a comparison of form alone cannot test dated retrieval, closure or statement-level evidence |
| Content | One frozen inventory of propositions per character, expressed in all four arms. An independent check confirms that no arm says more **or less**. Length is reported, and a second comparison equalizes it by selection |
| Characters | At least two real ones, plus one invented character, for whom latent knowledge is excluded by construction |
| Questions | Written and sealed by someone who does not write the arms: dated states, recipient changes, rule conflicts, limits, abstentions with positive controls, find-the-evidence items and `NO_GROUND_TRUTH` scenarios |
| Respondents | Language models, and a few human readers, since the specification claims that a person can read the result |
| Conditions | Fresh context per answer, identical instructions, arm order varied, more than one respondent model, repeated runs |
| Measures | Fidelity, later facts leaked, over- and under-abstention, calibration, evidence found, tokens. Separately: the cost of authoring each arm, the time to make a specified correction, and errors introduced by making it |
| Judging | Blind to arm after normalization, by a source-aware judge who wrote neither arms nor questions. Counts with denominators, all exposure facts recorded |
| Fixed beforehand | Hypotheses, exclusions, the number of questions, the size of difference that would matter, and what result would count **against** UCRM. If prose or tables do as well at lower cost, the specification should shrink |

Neither has been run. **There is no evidence that UCRM improves reconstruction.** The nearest existing result compares having a COTE model with having none, not one format with another.

## 9. Open questions

| Question | Why it is open |
|---|---|
| Is the authoring cost worth it? | Two excerpts grew more than threefold. No benefit has been measured. If the pilot shows none, the specification should shrink |
| Will authors judge `wording_needs` reliably? | Dated retrieval depends on it, and only a reader can check it. No two authors have been compared |
| Should determinacy and permission names move to the Method? | They might be useful to every model. That is a wider decision than this one |
| How should nuances that found no field in the trial be held, such as evidence against a rival or a deliberately reversed offer of help? | `rivals[].against` was added and prose is now freer. Whether that is enough needs a real conversion |
| Should several models share one evidence sidecar? | It would save repetition and couple their digests. Left to the pilot |
| Is Section 17.2 simple enough to apply by hand? | Probably not for a tired reader, as one reviewer said. Its twelve steps each answer a demonstrated leak or loss. Real use may show that a coarser rule is good enough |
| How large does a closure become in a real model? | It is 15 of 25 records in the synthetic model, which is about one lamp. In a model whose rules share motives it could approach the whole, and retrieval would then save nothing |
| Is the rule for lost promotions too strict? | Any changed record in the closure returns a promoted rule to `CANDIDATE_POLICY`, even if the change does not matter. MACRP Section 7.3 was read that way. The pilot counts how often it happens |
| Will authors declare every dependency? | No program can tell. Each link enlarges the closure and voids more results, which is a reason to leave one out |
| How well do the branch and build rules work? | They were tested only on small changes to an invented linear novel |
| Can the respondent infer from a gap that something changes later? | A withheld confidence grade is itself a signal. Naming no reason reduces this and does not remove it |

## 10. Registration

| Path | Change |
|---|---|
| [Specification](../analytical-methods/UNIFIED_CHARACTER_RECONSTRUCTION_MODEL_SPEC.md) | New, normative |
| [Worked examples](../analytical-methods/UNIFIED_CHARACTER_RECONSTRUCTION_MODEL_EXAMPLES.md) | New, synthetic |
| [Method](../analytical-methods/GENERIC_CHARACTER_RECONSTRUCTION_METHOD.md) v1.4 | One paragraph in Section 3, one context link |
| [MACRP](../source-policies/MANGA_ANIME_MULTI_AGENT_CHARACTER_RECONSTRUCTION_PASS_PROTOCOL.md) v1.2 | One table row in Section 1.2, one sentence in Section 7.3, one paragraph in Section 9.5 |
| [Architecture template](../analytical-methods/GENERIC_MULTI_DOCUMENT_SYNTHESIS_ARCHITECTURE_TEMPLATE.md) v1.3 | One declaration in Section 8 |
| [Agent routing](../AGENT_ROUTING.md) | One reading row in Section 6, which points to the reading table in the specification, and a mention of UCRM respondents under packet-only participants |
| [MACRP run record template](../source-policies/templates/MANGA_ANIME_MACRP_RUN_RECORD_TEMPLATE.md) v1.2 | Protocol version, and one field for the model format |

The capability specification, authority rules, controls, schemas, tools, registries and every `series/` and `studies/` file are unchanged.

## 11. Authoring and adoption amendment

On 2026-12-23 the owner clarified the purpose of the standard in the review of PR #1059. A person should be able to read the character profile directly. An AI reader should be able to find the state, rule, exception and evidence needed for a particular question. The revised proposal makes UCRM the default for each newly authored standalone model, including the next one in an established project. A project can name a different format in its architecture. Existing models retain their standing. Converting one requires a separate project decision.

The [authoring guide](../analytical-methods/UNIFIED_CHARACTER_RECONSTRUCTION_MODEL_SPEC.md), [blank template](../analytical-methods/UNIFIED_CHARACTER_RECONSTRUCTION_MODEL_TEMPLATE.md) and [Mio example](../analytical-methods/UNIFIED_CHARACTER_RECONSTRUCTION_MODEL_EXAMPLE_MIO.md) show the model an author saves. The author writes each profile passage once in Markdown and connects it to structured records. A dated scenario packet contains only material eligible for the question. The [field reference](../analytical-methods/UNIFIED_CHARACTER_RECONSTRUCTION_MODEL_REFERENCE.md) defines the fields. Packet builders and reviewers use the [implementation contract](../analytical-methods/UNIFIED_CHARACTER_RECONSTRUCTION_MODEL_IMPLEMENTATION.md) for retrieval and validation.

### Later review findings

| Finding (automated review comments on PR #1059) | Disposition |
|---|---|
| A knowledge or state check could use a record that had been corrected | Accepted in `d4e1dfd20`. Revisions are resolved before any check |
| A permission, abstention or limit could change without changing the rule's digest | Accepted in `d4e1dfd20`. Its basis is part of the static closure |
| An operational result could survive a correction to the evidence beneath a delivered profile paragraph, because only the paragraph's words were hashed | Accepted. Confirmed on the Mio model: HIST-01 supports a profile paragraph and is outside RULE-01's closure. Results are now also bound to a passage-basis digest |
| The pull request description was out of date | Accepted |

The passage basis covers the records a paragraph names and their evidence. It does not cover everything those records depend on. Following every link would end results for changes the paragraph does not mention, and in a small model it would approach the whole.

A disposable script loaded the standalone Mio model, reproduced its published model and V2 passages digests, and passed 11 of 11 cases for the new digest. They cover changed wording, period, locator, descriptor, abstention basis and added correction, each with the paragraph unchanged; an unrelated record; a paragraph that was not delivered; a maturity change; a reworded paragraph; and a rewrapped one. The author of the amendment wrote the cases and no second reader has checked it. The script is not in the repository.

The same amendment restored the condition in MACRP Section 7.3 to every record a rule depends on. The interim wording, "supporting records", could be read to leave out exceptions and motives.

### First pilot on Yang Wen-li

The following comparison is proposed for a separately authorized pilot. It has not been run. Use the [Yang Wen-li model](../../series/legend-of-the-galactic-heroes/06%20Character%20Reconstruction/models/LOGH_MODEL_YANG.md) at a recorded commit. The model records tests against draft 0.3 and marks reference v1.0 as untested.

1. Freeze a small inventory of claims, their conditions and their cited occurrences. Include Yang's rule about lawful orders (YH-2) and the circumstances in which he accepts coffee despite preferring tea (YH-7). Retain the original prose, tables and supporting references for that inventory as the comparison text. Express the same inventory in a noncurrent UCRM draft. A second reader checks both forms for lost exceptions, added claims and changes in certainty.
2. Set questions and expected evidence before giving either form to readers. Include a question about YH-2 before a later exception is known, one after that exception, and a question that distinguishes drinking coffee as a guest from the intensity of Yang's dislike. Score recognition of supported conduct and abstention on unsupported intensity separately.
3. Give human readers the opening prose from each form. Ask them to explain a choice, a condition that changes it and a limit on the evidence. Give AI readers the same dated questions in fresh contexts. Compare answers from the original selection and the full UCRM draft. Repeat the UCRM questions with only the dated packet to isolate the effect of retrieval. Record eligible claims found, later facts leaked, citations traced to distinct occurrences, missed exceptions and tokens delivered. Keep the inputs, answer keys and denominators with the results.
4. Time authoring and review. Make one specified evidence correction in disposable copies of both forms. Record the time, dependent passages or records missed, and test results needing review. Report where the extra structure helped or cost time. Use that evidence to decide whether to simplify the format before attempting a second character.

## 12. Three local trials

On 2026-12-23 the author wrote three noncurrent UCRM models outside the repository, against the specification at `81ec0c4c3`: Akiyama Mizuki (*Project SEKAI*), Vladilena Milizé (*86*, the novels) and Wien Margarete (*Love Live! Superstar!!*). The owner asked for them. They are not the pilot proposed in Section 11. They convert no model, and nothing in the repository rests on them. For each, the questions and an answer key were fixed first, a second reader checked the draft against the source, and one reader per form answered six questions.

**Result.** There was no sign that UCRM predicts a character better than the models the repository already has. On four questions worth two points each, the dated packets scored two points lower than no model for Lena and one point higher for Wien. The Mizuki trial had no reader without a model. UCRM readers handled the questions that the source leaves open correctly. All three first drafts passed the structural checks, and all three had serious errors that only the comparison with the source found.

**Limits.** One reader per form is too few to separate a difference from chance. The author wrote the models, scored the answers and knew which form each reader had. Author, checkers and readers are agents of one model family. The works are well known, and several readers remembered the scenes.

| Problem met while writing or reading | Change |
|---|---|
| With no rule in force, nothing led from a state to the beliefs and motives that mattered | A state names them in `about`. Such a packet starts from them and says that no rule applies |
| Prose beside a record that has ended needed its closing evidence, so it was hidden while the record was in force | `explanation_needs`. The default stays as it was, because it is the safe one |
| Titles, names, scopes, triggers and forms of address gave later events away. They cite nothing, so no check on IDs or dates saw it | The rule for wording without its own evidence, `wording_needs` on single scope items and recipient profiles, and a full reading of every packet before publication |
| `wording_needs` was easy to overlook on the record or the statement | One stated order of lookup, and a warning for a record that is hidden only because the field is missing |
| Evidence entries took 40 to 44 percent of each model, much of it repeated source details | Shared evidence fields |
| A rule with few scenes behind it led a reader to the wrong answer in a scene with higher stakes | The packet names the occasions behind each rule and counts them, and Section 18.1 says what a rule with a narrow basis cannot decide |
| One model was first written from captions. Checking it against the project's audiovisual records corrected speakers, a place and the size of an audience | The audiovisual check |

The same amendment settled what "this specification" covers, one name for each document, two references that no longer pointed at their target, a circular step in the assembly order, and the meaning of the two default permissions in the authoring guide.

A second agent of the same model family then read the amendment against the Mio model and found eight gaps in it. Among them: two different tests for “no rule applies”, a count with no defined basis, limits lost from a packet without a rule, and a scope item whose removal would have widened a rule. All eight were corrected.

A disposable script applied the new rules to the Mio model and passed all 19 cases. The published model and passages digests are unchanged, since the Mio model was not edited. The author wrote the cases.

### Changes on 2026-12-24

**Checking the evidence.** The author wrote another local model outside the repository, of Ayase Saki (*Days with My Stepsister*, the novels). Its first draft passed the structural checks with 31 factual errors. None was traced to a mistake in the project's ledgers or readings, and at least nine contradicted the ledgers. Five of the scenes had no row in the ledger extracts that were compared. The authoring guide now asks for each entry to be compared with the ledgers and readings first, and then with the source. The author's checkers are agents of the same model family. The model has not been compared with any other, so this trial says nothing about whether the format helps.

**Two review findings.** The review of `1f14c0e89` found two gaps in the retrieval rules. Both were confirmed and accepted.

| Finding | Change |
|---|---|
| If a rule fitted one of two domains, the packet could omit the beliefs, permissions, abstentions and limits for the other. A domain without a rule had no distance | Coverage is decided for each domain. An uncovered domain brings its own records, with or without a transfer record, and has its own distance. Permission is given for each domain, because one strictest value for the whole packet would let a restriction on one domain close the other. An unknown distance never counts as in range |
| A `setting` withheld for its date read “not established here”, and the rule stayed unmarked, so it could be used as if it had no limit | The rule carries `BASIS_INCOMPLETE` for that field. It supports a prediction only where the question matches the occasions behind it, and elsewhere a hypothesis. The same holds if no recipient or domain is left. A list that keeps an item needs no mark, because the rule then claims less |

The author added one case that the review did not raise: a domain whose only rule is removed for size is treated as uncovered, and the packet says why. The worked examples include the cases that the review asked for. A disposable script passed 18 of 18 cases for these changes, and the 19 earlier cases still pass. The author wrote the cases and is the only one to have checked these two corrections. The Mio model and its published digests are unchanged.
