# UCRM v1.0: design record, 2026-12-22

This record explains how the [UCRM specification](../analytical-methods/UNIFIED_CHARACTER_RECONSTRUCTION_MODEL_SPEC.md) came to say what it says. It is a report. It sets no rule and is not evidence about any character.

**Owner decision requested.** Approve the specification as the repository's standard for representing reconstruction models that declare it. It binds only those models. It is recommended, with SHOULD, for a new architecture that includes reconstruction, and optional everywhere else. Short amendments to three governing documents, one template and the routing table register it. No model is converted, no assessment changes, and no tool, schema or CI check is added.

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
| MACRP Section 7.3 lets an unchanged rule keep its results. A rule can be unchanged while what it depends on changes | For a model that declares conformance, "unchanged" includes the closure. MACRP Section 7.3 now says so, because MACRP would otherwise prevail |
| Method Section 11.1 says that its descriptions of warrant "add no status, grade or readiness category". A determinacy label could look like one | Determinacy describes a single answer, never a rule or a character, and does not replace the reasoning in words. COTE's names were adopted and credited. The reviewer of temporal and validation practice had advised putting them in the Method instead. That was declined for now: a Method amendment would reach every model, and this reaches only those that declare UCRM. Section 8 leaves it open |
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

## 5. Feasibility test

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
| Closure could grow without limit (implementation) | Accepted. One step, with interacting rules as stubs |
| Required fields pressed authors to invent (usability) | Accepted. Any required field may be absent-marked, and an observed rule has a short form |
| No way to say "claimed only for this stretch", and old speech habits shown after a break (usability) | Accepted. `asserted_through`, and `during` on recipient profiles |
| Nothing said about giving a model whole (usability) | Accepted. Allowed, with its exposure recorded; a way to assemble by hand is described |
| Audiovisual claims were not tied to an inspection lane (governance) | Accepted. An entry in a permitted lane is required, and the header separates lanes of evidence from lanes inspected |
| `STRENGTHEN` was allowed for a second look or a new domain (governance) | Accepted. The table now defers to MACRP Section 8.1 |
| A disagreement between YAML and Markdown was said to end currentness (governance) | Accepted. It is a defect. Only front matter and the authority graph decide currentness |
| Determinacy belongs in the Method (governance, citing earlier advice) | Declined for now; see Sections 3 and 8 |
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

Most of the retrieval and digest defects from the two rounds now have a small test in the prototype, and those tests pass. The package digest is specified and was not implemented. **These last corrections were checked by the author only.** The first round found faults in the author's draft, and the second found faults in the author's corrections, so a third reader would probably find more. Phase 4 of the roadmap should start by having someone else implement Sections 17.2 and 17.3 from the text.

## 7. Pilot and serialization experiment

**Pilot.** Convert one or two of the four candidates as noncurrent drafts beside the originals, under Section 21.3 of the specification. Yang is the cheapest test of the single form. Ayanokōji is the hardest test of dated statements. Record the hours or tokens spent, including any new citation work needed to replace line numbers, what did not map, and what an independent reader finds changed.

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

## 8. Open questions

| Question | Why it is open |
|---|---|
| Is the authoring cost worth it? | Two excerpts grew more than threefold. No benefit has been measured. If the pilot shows none, the specification should shrink |
| Will authors judge `wording_needs` reliably? | Dated retrieval depends on it, and only a reader can check it. No two authors have been compared |
| Should determinacy and permission names move to the Method? | They might be useful to every model. That is a wider decision than this one |
| How should nuances that found no field in the trial be held, such as evidence against a rival or a deliberately reversed offer of help? | `rivals[].against` was added and prose is now freer. Whether that is enough needs a real conversion |
| Should several models share one evidence sidecar? | It would save repetition and couple their digests. Left to the pilot |
| Is Section 17.2 now simple enough to apply by hand? | It has eleven steps, each answering a demonstrated leak or loss. Real use may show that a coarser rule is good enough |
| How well do the branch and build rules work? | They were tested only on small changes to an invented linear novel |
| Can the respondent infer from a gap that something changes later? | A withheld confidence grade is itself a signal. Naming no reason reduces this and does not remove it |

## 9. Registration

| Path | Change |
|---|---|
| [Specification](../analytical-methods/UNIFIED_CHARACTER_RECONSTRUCTION_MODEL_SPEC.md) | New, normative |
| [Worked examples](../analytical-methods/UNIFIED_CHARACTER_RECONSTRUCTION_MODEL_EXAMPLES.md) | New, synthetic |
| [Method](../analytical-methods/GENERIC_CHARACTER_RECONSTRUCTION_METHOD.md) v1.4 | One paragraph in Section 3, one context link |
| [MACRP](../source-policies/MANGA_ANIME_MULTI_AGENT_CHARACTER_RECONSTRUCTION_PASS_PROTOCOL.md) v1.2 | One table row in Section 1.2, one sentence in Section 7.3, one paragraph in Section 9.5 |
| [Architecture template](../analytical-methods/GENERIC_MULTI_DOCUMENT_SYNTHESIS_ARCHITECTURE_TEMPLATE.md) v1.3 | One declaration in Section 8 |
| [Agent routing](../AGENT_ROUTING.md) | One reading row in Section 6 |
| [MACRP run record template](../source-policies/templates/MANGA_ANIME_MACRP_RUN_RECORD_TEMPLATE.md) v1.2 | Protocol version, and one field for the model format |

The capability specification, authority rules, controls, schemas, tools, registries and every `series/` and `studies/` file are unchanged.
