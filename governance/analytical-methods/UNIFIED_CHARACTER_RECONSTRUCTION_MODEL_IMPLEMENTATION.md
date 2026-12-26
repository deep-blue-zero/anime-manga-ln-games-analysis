# UCRM implementation contract

This contract defines how to load and compare UCRM models, select dated records and assemble a scenario packet. Start with the [authoring guide](UNIFIED_CHARACTER_RECONSTRUCTION_MODEL_SPEC.md). Numbered section references here point to the [field reference](UNIFIED_CHARACTER_RECONSTRUCTION_MODEL_REFERENCE.md), which defines model fields and their analytical meaning. It applies to hand checks and future tools. Implementing a tool, enabling a CI check and approving a renderer for current model packages each require their own authorization.

## Serialization and digests

Content is YAML restricted to what JSON can express, using the profile that the repository's existing evidence digest already uses:

1. **Every scalar is a string or `null`.** Numbers and booleans are not used. Counts are quoted.
2. **Every string that a YAML parser would read as another type MUST be quoted.** With the repository's pinned parser, unquoted `12:06` becomes `726`, `04.5` becomes `4.5`, `NO` becomes false and `2026-12-22` becomes a date. A file conforms only if a string-only loader and an ordinary safe loader give the same result.
   Quote sentences in inline `{…}` mappings when punctuation would change the value, such as a comma that would end the scalar. Reject stray keys. Quoting all such sentences is a convenient authoring convention.
3. No anchors, aliases, merge keys, explicit tags or duplicate keys. One document per block or file.
4. UTF-8 without a byte-order mark, NFC, LF line endings.
5. Unknown keys are an error in the core and are allowed only under `extensions` (Section 16).

Front matter follows the repository's existing rules, including its boolean veto flag. In package form the flag is stored as `"true"` or `"false"` and printed as a boolean.

**Digests** are SHA-256 over the canonical JSON of the existing [evidence-set digest](../../tools/character_index_core.py) (its restricted RFC 8785 profile). The objects hashed are:

| Digest | Object |
|---|---|
| Record | The record as loaded, with its explanation, without `maturity`, `promoted_by`, `rev` and an evidence entry's `review`. Those record what was concluded about the content, so changing them must not void the test that led to the change |
| Closure | `{canonicalization: "ucrm-closure/1.0", records, stubs, qualification, provenance, header}` for the [static closure](#dependency-traversal). The four lists hold `{id, digest}` in ID order. `header` holds `continuity`, `source_boundary`, `orders`, `branches` (or `null`), and the declared `persons` and `domains` whose `ref` is a value in its records, stubs or qualification dependencies, in declared order |
| Model | `{canonicalization: "ucrm-model/1.0", header, records}`. `header` holds every component that is not a list of records, except `authority` and `section_commentary`, and without `identity.model_version`, which changes even when only a maturity does. `records` lists `{id, digest}` in ID order for all records except `VAL` and `REV` |
| Passages | `{canonicalization: "ucrm-passages/1.0", passages}`: the `{component, key, text}` of each profile passage and central tension delivered, in document order. `component` is `executive_profile` or `central_tensions` |
| Passage basis | `{canonicalization: "ucrm-passage-basis/1.0", passages, qualification, provenance}` for the same delivered passages. `passages` holds each descriptor as stored, with its `component` and without `text`, in document order. `qualification` and `provenance` hold `{id, digest}` in ID order, as defined under [Passage basis](#passage-basis) |
| Commentary | The list of section-commentary texts, as defined below |
| Scenario packet (`package_digest`) | SHA-256 of the exact bytes given to the respondent. Retain the delivered bytes as the test receipt |
| File | In single form with no sidecars, SHA-256 of the exact model file bytes. For multiple files, hash the canonical JSON array of `{name, digest}` in filename order, one entry per canonical content file. Include the Markdown authority carrier, canonical model YAML where used, evidence sidecars and any canonical changelog. Names are repository-relative paths and each digest covers the file’s exact bytes. External validation receipts and scenario packets are separate artifacts |

### Single-form loading

1. Read the first authority front matter and map it to the logical authority fields as specified in Section 5. Require both H2 sections and the first structured header. Recognize data only in `yaml ucrm` fences within **Reconstruction records**. Load the header once, then append record lists by component in file order. Reject a repeated header field. Unrecognized core keys are errors. Allow declared extensions only under `extensions`.
2. In **Character profile**, recognize an exact anchor line `<a id="profile-KEY"></a>` or `<a id="tension-KEY"></a>`, one empty line and one ordinary Markdown paragraph. A key matches `[a-z][a-z0-9-]*`. Read its nonempty source lines up to the first blank line, next heading or end of file. Reject additional block elements, embedded HTML, lists and explicit Markdown hard breaks (two trailing spaces or a line-ending backslash). Strip incidental leading and trailing ASCII spaces on each accepted line and join soft-wrapped lines with one ASCII space. Retain internal spaces and literal inline Markdown. The logical `text` excludes the terminating LF. Require NFC before extraction. Rewrapping alone preserves this logical text.
3. Match anchors one-to-one with the ordered header descriptors for `executive_profile` and then `central_tensions`. Require at least one profile passage and a nonempty list of supporting record IDs per descriptor. Reject duplicate keys within a component, a missing or extra anchor, a different order, unattributed prose in the profile (the optional subheading `### Central tensions` is permitted immediately before the first tension) or a descriptor that also supplies `text`. Insert the extracted string as `text` in the logical passage before hashing, the same shape that canonical package YAML provides directly.
4. For a titled record, extract its explanation between its H4 heading and its `yaml ucrm` fence, removing leading and trailing blank lines and retaining internal line breaks. Match the explicit anchor and heading to the block’s record ID and declared title. An explanation beside a block belongs to exactly one record. Reject the same explanation field supplied in both places. Grouped short records may carry explanations as statements in their blocks.
5. Exclude headings, anchors, front matter, fenced data, extracted profile paragraphs and record explanations from commentary. Other prose, including the boundary sentence, is section commentary under Section 5. Hash its contiguous text runs in document order, removing only leading and trailing blank lines. No commentary goes in a dated packet. For a model package, take the texts in `section_commentary` in declared order. Include logical profile passages in the model header digest and only delivered passages in the passages digest.

6. In either form, and for entries in a sidecar, expand `declarations.evidence_defaults` before any check, selection or digest. Copy the fields of the set named by `use` into the entry. The entry’s own value wins, and `record` is merged field by field. Then drop `use` and `evidence_defaults`. An entry with `use` in a sidecar that several models share is an error. A model with shared fields and the same model written out in full therefore have the same record and model digests. Their file digests differ.

Before tools exist, identify an exact source by commit, path and record ID. A manual check cannot attest to an uncomputed digest.

## Dated selection

### Query

`{subject, continuity, branch, build, story_position S, evidence_cutoff C, mode, persons, domains, situation, distances}`

| Mode | Returns |
|---|---|
| `AS_OF` (default) | The character at S, as the source had shown them by C |
| `FORECAST` | Only records untouched by anything after C, whole or not at all |
| `RETROSPECTIVE` | The character at S using evidence available to a later reader at C |

Supply S in the story order and C in the disclosure order. One position can supply both only where the project declares that the orders agree. Check ordering within each clock. `distances` maps rule IDs, and domains of the question, to the operator’s Method Section 11 assessment, `D0`, `D1`, `D2` or `D3`. An absent entry means unknown. It is never read as in range. Assess each rule against the scenario using its cited evidence. A domain’s entry is used only where no rule covers that domain. Assess it against the evidence of the states, beliefs, dispositions, motives and appraisals delivered for the domain. A stored confidence at D2 does not establish that this question is D2.

### Eligibility

**Records are judged as stored.** Links to records that do not qualify are removed only at step 12, so that a missing dependency is noticed and not erased.

**Scope comes first, in every mode.** Discard every record and evidence entry of another continuity, of a branch that is neither the queried one nor an ancestor of it, or of a later build than the one asked about. A discarded entry counts as later than C in the steps below, and a record supported only by discarded entries is discarded too. Discarded records go to the operator's list. They are never `UNPLACED`, and the respondent is not told of them.

**Resolve revisions after the scope filter and before testing any knowledge, state or scope reference.** Build an effective-ID map across in-scope records. A `CORRECTION` replaces its target at every cutoff. An in-scope `REINTERPRETATION` replaces its target only after all of `revises.evidence` is disclosed by C. Follow applicable replacements transitively before testing the effective target itself for disclosure, wording and period. An unavailable correction leaves the old error suppressed and its replacement unavailable. Never fall back to the erroneous target. A `SUCCESSOR_STATE` has its own period and creates no redirection. Reject revision cycles and competing effective replacements on the same branch and cutoff. Keep original IDs and reasons with the operator.

**`AS_OF`**

1. **Period.** `valid_from` ≤ S, and S comes before `valid_until`. An ending counts only if a `closed_by` entry is ≤ C. Otherwise the record is still open, and is flagged `REOPENED` for the operator. A record with the bound `AT_OR_BEFORE` is `UNPLACED` for any earlier S. Past `asserted_through`, a record is returned with the flag `BEYOND_ASSERTED_PERIOD`. A `CTR` that has begun is returned with its period even after that period ends.
2. **Support.** For a record with its own `evidence`, require at least one in-scope entry disclosed by C. For an evidence-free `PERM`, `ABST` or `LIMIT`, apply step 5’s basis or explicit wording test. Apply a record’s own period when present and its inherited period when the type uses basis records.
3. **Statements.** A statement is returned only if everything it needs is ≤ C. If the core statement is withheld, so is the record. `priorities` is returned whole or not at all, judged by its `when` or, if that is absent-marked, by the record's default. The core statement is `summary` for `STATE`, `RULE` and `REL`, `when` for `INT`, the explanation for `NOTE`, and for other records the first field listed in Section 9.4 or 15. A `RULE` is also withheld if its trigger, or every `likely` response, is withheld. A rival or a modifier is returned whole or not at all, judged by the evidence it cites or, if it cites none, by the record's default.
4. **Everything that is not a statement is dated too.**
   - A code that states a conclusion (`outcome` with `prevailing`, `effect`, `category`, `shown`, `disposition` with `replaced_by`) needs every entry the record cites. Otherwise it reads "not established".
   - The `stance` and `accessibility` of a `KNOW` record are dated by the record's `wording_needs`, like its plain text. If they are withheld they read `UNRESOLVED`, and step 9 uses that value. Apply Section 10.4’s `reader_learns` truth and stance masking before step 9. If access changes later, that is a new record.
   - `helped_by` goes with the `conditions` of recovery, and `mediated_by` with its modifier. Scopes such as `applicability` go with the core statement. An item of a scope, or a recipient profile, with its own `wording_needs` is left out until all of those entries are ≤ C, and only the operator is told. A `setting` narrows the scope, so leaving it out would widen the rule. It reads “not established here” instead, and the rule is marked `BASIS_INCOMPLETE` with the field `applicability.setting`. The mark is given wherever `setting` reads that way, including under step 8, so it does not show which case applies. Likewise, if withholding items leaves `toward` or `domains` empty, the field reads “not established here”, the rule carries the mark with that field, and the field is never read as `GENERAL`. If at least one item remains, no mark is needed: the rule then claims less, not more.
   - Evidence entries later than C are removed from every list and shown only to the operator.
5. **Passages and qualification.** A plain explanation needs the entries in the record’s `explanation_needs`. Without that field it needs every evidence entry its record cites or names anywhere, as an extension always does. An authored profile paragraph or tension needs all its explicit evidence, or, without that list, every entry cited by its named records. Withhold the whole paragraph if any needed entry is out of scope or after C. Treat `BOUNDARY` as available only once the full declared boundary relevant to the query has been examined. A paragraph whose fallback basis contains an evidence-free permission, abstention or limit follows that record’s qualification references or `wording_needs`. Keep its position in the surviving sequence and resolve corrected references first. Withhold paragraphs whose wording depends on a replaced reading until the author reconciles their wording with the replacement. For retrospective time labels, apply the rule below. For a `PERM`, `ABST` or `LIMIT` relying on `records`, require every entry cited by those basis records by C and at least one effective basis record in force at S. Where a `LIMIT` names neither evidence nor records, require explicit `wording_needs` on the record or its core statement and check every referenced entry (or `BOUNDARY`) by C. Dated states in `scope.states` and records in `recipient_profiles[].during` are tested at S as well as C. Unknown or unplaced qualification cannot establish a grant or a voice profile. Section 18.4 specifies the conservative permission for unresolved scope.
6. **Exceptions are never silently lost.** These limit a rule or a claim: counterconditions, `CTR`, `LIMIT`, a `NOTE` that `QUALIFIES`, `bounds`, `yields_to`, modifiers, and an `INT` whose outcome is not `UNRESOLVED`. If one of them has some entry ≤ C but is withheld for its wording, the respondent is told, beside each record that it limits: "an exception or limit is attested at" those entries, "and its wording is not established here". If no entry is ≤ C, nothing had yet been shown, and only the operator is told. An item of `yields_to` is returned whole or not at all. The notice is itself a small piece of hindsight. It is accepted, because the alternative is a rule that looks unqualified.
7. **Strength.** For each rule returned in full, name and count its occasions as Section 17.4 defines them. Begin from the entries that its `summary` cites, or the record’s `evidence` if the summary cites none. Reduce them to distinct occurrences under Section 11.5, keep those that are ≤ C and, in story time, no later than S, and count several entries from one scene once. A tool can list the entries. Whether two of them are one scene is for a person to decide. The respondent gets the entries and the number. A stub gets neither. If any support or counterevidence was removed, `support` is withheld as well, because it was judged on more. `maturity` is capped at `OBSERVED` when one occasion remains, and at `CANDIDATE_POLICY` when the promoting test used later material. The operator sees `REASSESS_STRENGTH`. The capped maturity is delivered with the rule. That `support` is missing tells an attentive respondent that something later bears on the rule. This too is accepted.
8. **Absence markers** describe the whole boundary. Before its end, each reads `{absent: UNKNOWN, note: not established here}`, whatever its kind.
9. **Knowledge.** For each effective ID in `requires_knowledge`:
   - If the target or its proposition is outside the query scope or undisclosed by C, withhold the rule. Tell only the operator why.
   - If the disclosed record is outside its period at S, its effective stance is `SUSPECTS`, `DOUBTS` or `UNAWARE`, or its access is `UNATTENDED`, `SUPPRESSED` or `LOST`, mark the rule `KNOWLEDGE_NOT_HELD` and give the disclosed proposition. This rejects an affirmative premise without predicting the opposite behavior.
   - If placement, stance or access is unresolved or absent-marked, mark `BASIS_INCOMPLETE` with the affected field. An in-force `KNOWS` or `BELIEVES` with `ACCESSIBLE` satisfies an affirmative premise. The character can act on a false belief.
   - For a trigger about suspicion, doubt or ignorance itself, state that condition in `perceives` and link its `KNOW` record through `depends_on`.
10. **Effective links.** Use the resolved IDs above for all subsequent checks. A later change in the character under `SUCCESSOR_STATE` does not by itself change the earlier record’s meaning.
11. **States.** A rule is flagged `OUTSIDE_STATED_STATE` if none of its `applicability.states` is returned as in force at S. If no state qualifies, the scenario packet says that the state is not established at C. It does not borrow a neighboring one.
12. **Links.** Only now are links to records that do not qualify removed. An `INT` that is left with fewer than two rules is withheld, and step 6 applies to it. The exception is a rule that has been disclosed and is missing only because S lies outside its period. An `INT` that has lost its prevailing rule, or one of its `JOINT` rules, keeps its other rules and has the outcome "not established". An `XFER` that has lost a source rule is withheld too. Repeat this step until nothing changes. A link inside something that steps 3 to 6 withheld is not a removed link, since those steps have dealt with it. If a removed link is mandatory (Section 17.3), its field reads "not established here", or "not in force at this point" if the target was disclosed and S lies outside its period. Targets that remain are kept, and so is the `when` of an item. Every rule whose closure contains that field is marked `BASIS_INCOMPLETE`. The respondent learns which field is affected. The operator also learns which record and why. `applicability.states` and `requires_knowledge` are exempt, because steps 9 and 11 deal with them. Resolve revised IDs before checking knowledge or state in steps 9–11. If the effective target is unavailable, the link is missing after those checks. A `SUCCESSOR_STATE` is different: the character has changed, so the rule's basis may have too. If one list names both the earlier and the later record, one that qualifies is enough.

**`FORECAST`** returns a record only if everything it cites is ≤ C: support, counterevidence, `closed_by`, modifiers, statements and any `BOUNDARY`. Records that a later event closed are therefore absent, sometimes including the state itself, and the scenario packet says so. This filter reduces hindsight. It does not remove it, because the author chose and worded the records after reading on. A result obtained this way is `MASKED` at best (MACRP Section 10.3). Only a model frozen before the material was read supports a prospective claim.

**`RETROSPECTIVE`** uses the same scope, effective-ID and wording tests. For each retained proposition, give its status, when it concerns the character and when its evidence became available. Retain `SOURCE_ATTRIBUTED`, `HYPOTHESIS`, `UNRESOLVED` and other epistemic qualifications in the label. Include the relevant dated knowledge. A reader’s access to a later revelation grants the character no additional knowledge at S.

**Story time and disclosure.** In every mode, compare `about_story_position`, where supplied, with S. Otherwise use the story positions of the occurrences needed for the wording (through `rests_on` for claims). Use an occurrence’s disclosure position as its story position only where the declared orders locate the same unit in both. A later disclosure of an earlier event can support a claim about S. A later act of testimony remains a later act even where its report concerns an earlier event. Preserve the witness and source attribution for that claim. Return any event or detail shown to occur after S only as “later than S,” separately from the basis for behavior at S. If needed occurrences span both periods, split the propositions or withhold the undated combination from claims about S. Where the story time is unknown or incomparable, report it as unplaced.

A record whose start is unknown or incomparable is `UNPLACED`. If it passes every other step at C, the respondent sees it in a separate list, not as fact at S. Otherwise only the operator does.

## Closure and delivery

### Dependency traversal

The unit of retrieval is a rule with its **closure**: everything needed to read it and apply it correctly. Any other record that the assembler selects, such as a relationship or a voice record, brings its closure in the same way. The field that makes a link decides what kind of link it is.

| Link | Fields | Followed |
|---|---|---|
| **Mandatory**: without the target, the record is misread or misapplied | Those in the next table | To the end |
| **Provenance**: what the evidence is, and what it rests on | Every evidence ID cited anywhere in a record or stub, then `rests_on`, `re_presentation_of` and `variant_of` | To the end |
| **Qualification** | `records` on `PERM`, `ABST` and evidence-free `LIMIT`, their `scope.states` where present, and `recipient_profiles[].during` on `VOICE` | Resolve to decide whether the parent qualifies. Bind the full target and its evidence in the static closure. Deliver the target only if selected through another route |
| **Optional context** | `about` (except for a domain that no rule covers, below), links in prose, `revises` toward the older record, `replaced_by`, and `records` on a `NOTE` | The operator may add one step of related context. The reverse link from a record to a qualifying `NOTE` is mandatory |

| Each of these in the closure | Brings into the closure |
|---|---|
| `RULE` | The records in `applicability.states`, `requires_knowledge`, `appraisal.records`, `priorities.favors` and `priorities.over`; every `PERM` and `ABST` whose scope covers it, and every `LIMIT` that applies to it; every `INT` that names it; every `REL`, `STATE`, `STRESS` or `VOICE` record with a modifier of it that applies |
| `INT` | With `PREVAILS`, the prevailing rule. With `JOINT`, all its rules. Any other rule that it names comes as a **stub** |
| `MOT` | The `record` of each `yields_to` |
| `XFER` | Its `source_rules`; every `PERM`, `ABST` and `LIMIT` whose scope or `applies_to` includes one of its `target.domains` |
| Any record | Its `depends_on`; every `CTR` against it; every `LIMIT` whose `applies_to` names it; every `NOTE` that names it and `QUALIFIES`; every `CORRECTION` or `REINTERPRETATION` of it |

**The closure is the smallest set that contains the starting records and satisfies this table.** Each record is taken once, and one already taken is not followed again. A cycle therefore ends, nothing is lost by it, and the order of work does not matter. For qualification dependencies, follow qualification and provenance links transitively with the same visited-ID rule. Resolve changes through applicable corrections and reinterpretations. A passage’s `records` supplies its wording basis under the eligibility rules and does not by itself select a record for delivery. Nothing outside these tables expands the set. If a motive yields to a second and that one to a third, all three are delivered. A preference that shares a scene with the rule is not.

Terms used in the table:

- A `PERM` or `ABST` scope matches the rule or target domain and the recipient in the question. `GENERAL` matches every recipient, and an omitted optional dimension imposes no restriction. For a transfer also test the question’s target domain. At least one listed `scope.states` must qualify at S and C. If `distance_through` is present, compare the query distance of the rule, or of the domain where the domain itself is tested, with the inclusive ceiling in order D0, D1, D2, D3. Above the ceiling the scope does not match. Unknown distance or state cannot establish a grant. For a potentially applicable restriction, use the conservative limit in Section 18.4. A `LIMIT` applies when `applies_to` names the rule, an applicable domain or `GENERAL`.
- A modifier **applies** if its `REL` record is `toward` someone present or is `mediated_by` them, if its `VOICE` record has a profile for someone present, or if its `STATE` or `STRESS` record is in force. Whether `when` holds is left to the respondent. A modifier whose rule is not delivered, in full or as a stub, is left out.
- A **stub** is `{id, title, applicability, trigger, likely, counterconditions, lines}`, with `likely` taken from the response. `lines` names every `CTR` against the rule, every `EVIDENCE_BACKED` limit that applies to it, every `NOTE` that names it and `QUALIFIES`, every record with a modifier of it that applies, and every `INT` that names it. Omit optional stub fields absent from the rule. The delivered stub adds the rule's maturity and marks, and one sentence for each line. A stub shows what the other rule would say and what might stop it. It is not followed, and it cannot support a prediction. To use that rule, select it. A rule that is in the closure is never also a stub.

**Use in another domain.** If the question concerns a domain that is not in the rule's `applicability.domains`, the rule is being transferred. This holds for each rule delivered in full. Every `XFER` record that has it among its `source_rules` and that domain in `target.domains` then joins the starting records. If none qualifies, the rule is marked `NO_TRANSFER_RECORD`, with the domain it lacks. A question with several domains is checked one domain at a time.

**What is delivered, and what is only hashed.** Every record in the closure is delivered with all its returned fields: the whole of each rival, the `part` of each confidence and its explanation included. Evidence entries are delivered in short form: ID, kind, locator, position, route, `source_voice`, `attribution`, inspection and `observation`, with the IDs that a claim rests on and any `re_presentation_of` and `variant_of` links. Without the observations, a respondent could not judge how close the question is to the evidence. The full entries stay with the operator. Their complete content still counts in the digest below, so provenance is exact without filling the respondent's context.

**Static closure for validation.** Start at the tested record and traverse the tables without a query. Include every potentially applicable modifier, permission, abstention and limit, ignoring state, recipient presence and distance as query filters. Keep structural scope intersections such as a shared domain or target. Use stored interaction outcomes. Exclude branches exclusive with the starting record. For a tested transfer start with its `XFER`. An unresolved reference prevents computation of a closure digest.

- `records` contains the full mandatory records, hashed by the record rule above. `stubs` contains only rules absent from `records`. Hash each stub’s projected fields with `lines` represented by a sorted list of `{id, digest}` for the complete records on those lines.
- `qualification` contains full record digests for the basis, scope states and voice periods reached by qualification links, including those from stub-line records. Follow further qualification dependencies and effective revision targets. Omit IDs already present in `records`. If an ID appears only as a stub it also appears with its full digest in `qualification`. The stub covers a projection and the qualification check relies on the full record.
- `provenance` contains all evidence cited by full records, qualification dependencies, stubs and their lines. Follow `rests_on`, `re_presentation_of` and `variant_of` transitively, deduplicating by ID. For the static digest retain in-scope revision alternatives that could become effective at different cutoffs. The four lists and the referenced header data form the closure digest defined above. A change to a permission’s basis can invalidate a test even when that basis was never respondent-facing.

<a id="passage-basis"></a>

**Passage basis for validation.** A delivered profile paragraph or tension may rest on records that no starting record depends on. The passages digest covers only its words, so a second digest covers what those words rest on.

- `qualification` contains the full record digest of every record that a delivered passage names, whether or not the passage also gives explicit `evidence`. Follow qualification links from those records, and any in-scope `CORRECTION` or `REINTERPRETATION` of them, with the visited-ID rule above. Do not follow their other mandatory links. The paragraph rests on the records it names.
- `provenance` contains the evidence that the descriptors and those records cite, followed to the end as in the static closure.

A corrected record, period, locator or occurrence beneath a paragraph therefore ends the result even if the paragraph reads the same. Rewrapping the paragraph changes neither digest. The operator computes this. It adds nothing to the packet and selects no record for delivery.

### Assembly order

1. Model identity, version, authority and conformance.
2. Continuity, branch, S, C and mode.
3. The state at S, with qualifying executive-profile paragraphs and central tensions in reading order.
4. What the character knows, believes and cannot reach at S, where relevant.
5. The domains and circumstances of the scenario, including what the scenario leaves unstated.
6. Applicable rules and appraisals.
7. Relationship, stress and situational modifiers for those present.
8. Counterconditions, counterexamples, limits and interactions.
9. Voice records for the recipient, and the voice permission.
10. Permission, distance, support and abstentions for this use.
11. The evidence entries behind the items above, in short form.

The assembler starts from the rules selected for the question, every `STATE` in force at S, every `REL` toward someone present, the `VOICE` and `STRESS` records in force, every `KNOW` record withheld from someone present, and any other record the operator selects. For each domain of the question that no rule covers in the sense of Section 17.4, it also starts from the in-force `KNOW`, `DISP`, `MOT` and `APPR` records that those states name in `about`; from every `PERM`, `ABST` and `LIMIT` that matches that domain and the persons present, whether or not an `XFER` record leads to it; and from any other `KNOW`, `DISP`, `MOT` or `APPR` record in force that the operator judges to bear on the question in that domain. It delivers the closure of them all. Apart from what the operator added, none of this is optional.

Steps 1 to 4, 8 and 10 are mandatory, and so is the closure of every record delivered. Text that the assembler writes itself, such as a list of what the question leaves open, names only circumstances found in the question or in the records returned.

**When the scenario packet is too large**, in the unit that the operator names, optional context goes first, and then other records that the operator added. Then whole rule groups go, a group being a selected rule with whatever only its closure needs, in the reverse of the operator's order of relevance. A rule that another closure still needs stays. The scenario packet names each rule removed. If a removal leaves a domain with no rule that covers it, add what such a domain needs before checking the size again, and say that its rule was removed, not that there is none. Nothing mandatory is dropped, shortened or replaced by a stub to save space. If the first rule's group does not fit with the mandatory steps, assembly fails, and reports the size it needed. It does not return a misleading subset.

**What withheld content looks like.** A required field that is withheld, or a required list that becomes empty, reads `{absent: UNKNOWN, note: not established here}`. For a rule, "required" follows its stored maturity. An optional one is left out. An ending not disclosed at C is delivered as `valid_until: null`. `wording_needs`, `explanation_needs`, `closed_by`, `reader_learns`, `revises`, `rev`, `review` and `promoted_by` go only to the operator, because each can show that something changes later. So does `asserted_through`, until S has passed it.

**The respondent part must also contain**, where they apply: the permission that Section 18.4 gives for each domain of the question; the states in force, or that none is established; records with no known date, in a list of their own; the marks on every record and stub, each with its field, and for `KNOWLEDGE_NOT_HELD` the proposition; notices of attested exceptions, identical ones once; pairs of rules, or of modifiers of one rule, whose interaction is not recorded; the label "later than S"; the capped maturity of each rule and stub; the occasions behind each rule in full, with their number; each domain that no rule covers, or that no rule applies if none is covered; rules removed for size; and the IDs and titles of other records that qualified.

**Keep the text that was delivered**, with its digest. The specification fixes what a scenario packet contains and not its layout, so two assemblers can word the same scenario packet differently.

**Giving the whole model is allowed**, and is often simplest when it fits and the query covers the full evidence and story boundary. It is not a substitute for an earlier cutoff: a respondent who holds the whole file and is told to answer as of V2 has been exposed to the rest, and the result is recorded that way. Shorter is not assumed to be better, nor longer harmless. Record what was delivered.

**By hand, until tools exist:** apply the scope and revision rules, then check evidence, wording and knowledge at the stated positions. Follow the dependency tables for selected rules, and mark any missing basis. Then read the finished text from start to end as someone who has reached only C, and list everything in it that tells them what happens later. Titles, names, forms of address, triggers, conditions and verb tense are where this is usually found, because no ID or date there gives it away. If something is found, do not deliver the packet. Correct the model and assemble it again. A model that others already cite is corrected through a successor (Section 21.2). Record who assembled it and who read it.

### Operator and respondent

A scenario packet has a **respondent part** and an **operator part**.

- **Both** receive the marks `KNOWLEDGE_NOT_HELD`, `OUTSIDE_STATED_STATE`, `BEYOND_ASSERTED_PERIOD`, `BASIS_INCOMPLETE` (with the field), `NO_TRANSFER_RECORD` and `UNPLACED`, "interaction not recorded", notices of an attested exception or limit, records that qualified but were not selected (IDs and titles), and anything omitted for size.
- **Only the operator** receives `REOPENED`, `REASSESS_STRENGTH`, discarded branches, and the counts, IDs and reasons for content withheld by the cutoff, including missing dependencies. Attached to a record, each of these tells the reader that something about it changes later.
- The respondent is told, once and for the whole scenario packet, that it is bounded at C and that anything not stated is not established at C.
- The respondent part carries Sections 18.1 to 18.3, and the meaning of the permission values that apply, printed in full. A link will do for a respondent who also works in the repository.
- The respondent part uses names and plain words beside every code and ID: what a motive is, not only its number.

<a id="20-validation-records"></a>

## Validation records

| Field | Content |
|---|---|
| `id`, `layer`, `method` | `method` names the check: a tool and version, `FIDELITY_AUDIT`, `ADVERSARIAL_REVIEW`, or `MACRP_TEST_A` to `MACRP_TEST_G` (not to be confused with the modes MACRP-R, -T and -F) |
| `target` | `model_id`, `model_version`, `commit`, `file_digest`, `model_digest`, `bound_to` (one or more of `FILE`, `MODEL`, `CLOSURE`), and either `records` (each with its `closure_digest` and, for a rule, the `maturity` it had) or `WHOLE_MODEL` |
| `delivery` | For operational tests: retrieval contract; assembler and version, or `BY_HAND`; query; starting records; any size limit; passages digest; passage-basis digest; scenario packet digest (`package_digest`); and where the delivered text is kept. For a whole model given as it stands: `FULL_MODEL`, the scenario packet digest and the commentary digest |
| `performed_by` | Role; `AUTHOR` or `NON_AUTHOR`; what the person or agent had already seen, including the draft and the author's conclusions |
| `exposure` | The three facts of MACRP Section 10.3: outcome, latent knowledge, probe |
| `question` | Link to the frozen question or audit scope |
| `result`, `calibration` | In the owning vocabulary. For `NO_GROUND_TRUTH`, `result` holds the judgment in words and is never `SUPPORTED` or `PASS` |
| `validity` | `VALID`, or `INVALID_QUESTION` or `UNDERDETERMINED_QUESTION` with the reason. Such questions stay in the denominator report |
| `scope`, `exclusions`, `limitations` | What was sampled, what was not, and what the result cannot show |
| `record` | The full record's path, commit and anchor |

`id`, `layer`, `method`, `target`, `performed_by`, `result`, `validity` and `limitations` are always required. The others are required for operational tests and audits. A structural check omits them.

Reviewers who share a model, a context or the author's conclusions are not independent merely because they are separate sessions. Record what was shared.

**What a result is bound to** is stated in `target.bound_to`, and depends on what was tested. At least:

| Result | Bound to |
|---|---|
| Structural, and any finding about authority, conformance, maturity, promotion or evidence review | `FILE`: the file digest |
| Analytical, on named records | `CLOSURE`: the closure digest of each |
| Operational, on an assembled scenario packet | `CLOSURE`: the list of starting records and the closure digest of each, the passages digest, the passage-basis digest, the query, and the contract and assembler |
| Operational, on `FULL_MODEL` | `MODEL`: the model digest and the commentary digest |
| Any other `WHOLE_MODEL` result | `MODEL`: the model digest |

**When a result still applies** is computed from digests, never typed:

| State | Condition |
|---|---|
| `CURRENT` | Everything it is bound to is unchanged, and the model digest is the one tested |
| `CARRIED` | The model digest has changed, and everything the result is bound to has not |
| `HISTORICAL` | Something it is bound to has changed, including the assembler. The result describes the earlier version only |
| `UNBOUND` | The result does not give every digest that its kind requires, as with most existing records |

- A structural result, and any `WHOLE_MODEL` result, therefore never carries.
- **The record digest excludes maturity, promotion links and evidence reviews**, so that entering a conclusion does not void the test it came from. The structural file digest and the digest of any packet containing those values still bind their exact bytes. No earlier result vouches for edited review or promotion fields. After any change to one, the structural check is run again.
- **A promotion needs a qualifying result**: one that `promoted_by` names, that is `VALID`, that the rule survived, whose exposure MACRP Section 7.3 or the project's own promotion standard accepts, and that is `CURRENT` or `CARRIED` for this rule. If it has become `HISTORICAL`, recompute the closure at the tested commit and compare:
  - the closure is identical, and only something else that was delivered or hashed has changed: the rule is unchanged and the promotion stands;
  - only the header differs, for example because the boundary was widened or a volume that no entry in the closure uses was divided into chapters: the rule is unchanged under MACRP Section 7.3. The promotion stands if a `REV` entry records who judged that the change does not bear on the rule, and why;
  - a record or evidence entry differs: the rule is changed. It returns to `CANDIDATE_POLICY` or `OBSERVED` until it is retested. This is strict, and it includes changes that turn out not to matter. The pilot reports how often it happens.
- A changed date is a change. It alters what an `AS_OF` query returns.
- For a native model, a rule counts as "unchanged" under MACRP Section 7.3 only if the records and evidence in its closure are unchanged too. A change to the header alone is the case above.
- **Independently verified** is a statement about one file digest, made in the validation home and never in the model. It requires an error-free run of an approved validator and a published source audit by someone other than the author. The audit covers every rule above `OBSERVED` and a stated sample of the rest. It says who checked what. It is not a conformance level, a grade or a claim of accuracy beyond what was checked.
- Retest when a result is needed for a use and is `HISTORICAL`. A model without current results is usable, and says so.

## Tools and diagnostics

No tool, schema file or CI check is introduced by version 1.0. This section fixes what they must do. It names no language or model provider.

**Schemas**, in a future `governance/schemas/character-reconstruction/`: model, decision rule, developmental state, relationship, communication, evidence, validation, and `extensions/`. They cover shape and closed vocabularies. Reference resolution, time and closure are code, not schema.

| Tool | Input | Output | Must |
|---|---|---|---|
| `validate_character_model` | A model in either form, with sidecars | A report listing errors and warnings by code and record ID | Apply the single-form loading rules or parse canonical package content, then check the field, citation and coverage requirements in Sections 7–16. Exit nonzero on any error |
| `render_character_model` | `MODEL.yaml` and sidecars | `MODEL.md` | Produce identical bytes from identical inputs and renderer version. Print the declared dates and repository-relative paths, preserve authored prose and emit Section 5 front matter. The clock, working directory and other environment values must not affect output |
| `resolve_character_state` | A model and a query | The qualifying records, with flags | Apply the dated selection contract, resolving revisions before testing state and knowledge. Report incomparable positions |
| `assemble_reconstruction_context` | A model, a query, a size limit | A scenario packet with respondent and operator parts, and the digests that Section 20 needs | Implement Sections 17.3 to 17.5. Report every missing mandatory link. Fail rather than break closure |
| `audit_model_provenance` | A model and a repository snapshot | A provenance report | Check that paths, commits and anchors exist, count distinct occurrences, list shared evidence, identify evidence-bound fields that fail Section 9.2, report the size of each rule's closure, and compute validation states |

**Errors.** Report the record ID or header path and the specific requirement that failed.

| Check | Conditions that fail |
|---|---|
| Format and identifiers | Invalid serialization, duplicate key or ID, unknown core field or vocabulary, unresolved reference, contradictory front matter, sidecar digest mismatch, changed generated Markdown, malformed or mismatched profile anchor or descriptor, missing required coverage entry or duplicate source for a record explanation |
| Required fields | A required field missing without a permitted absence marker, a `NOTE` with no explanation, an empty `wording_needs` or one outside the statement’s allowed citations (`BOUNDARY` is allowed), an `explanation_needs` that is empty, names an entry that neither the record nor its prose cites (`BOUNDARY` is allowed) or omits one the prose names, an unknown `use`, a shared field that belongs to a single entry, or a model resting on captions, subtitles or script text without `audiovisual_check` |
| Evidence-bound wording | A † field meeting **none** of the exceptions in Section 9.2. Accept its own statement evidence, the single-entry record case, a permitted tentative status or a valid absence marker |
| Time and revisions | Typed derived support dates, `valid_until` without `closed_by`, an undeclared explicit `about_story_position`, an invalid revision cycle or competing active replacements, or `KNOWS` with `story_truth` other than `TRUE` |
| Evidence and permissions | `CLAIM` without `rests_on`, a supplied claim position inconsistent with the derived one, a claim mixing incompatible sources or branches, an unresolved permission basis, invalid distance ceiling, `EVIDENCE_BACKED` limit without evidence and opportunity, or an evidence-free `LIMIT` without either basis records or `wording_needs` |
| Medium and attribution | `PERFORMED_VOICE` without an observation in a permitted lane and class, a `DIRECT_OBSERVATION` about the character or a record excluded by Section 16 resting on presentation alone, a presentation-only inference with no `presentation_basis.connection`, or a `route` absence marker outside the presentation cases in Section 11 |
| Maturity and history | Maturity above `OBSERVED` without recurrence or explicit establishment, promotion without a qualifying bound result or an applicable Section 20 exception, or a revision that changes an existing record without updating its `rev` as Section 21 requires. An initial entry and unchanged records listed for review keep their existing revision |

An unreviewed header-only change makes the existing promotion unconfirmed. Flag the header change for human judgment and reject a claim that the promotion still qualifies until the Section 20 revision entry exists. A structural pass or rendered document confers no change in repository standing.

**Warnings for human review.** Report every title, name, scope, trigger and form of address with the earliest cutoff at which it is delivered, so that a person can read them for later events. Report a record hidden until its last cited entry only because it has no `wording_needs` or `explanation_needs`, and a state in force with neither a rule nor anything named in `about`. Report wording that anticipates a later unit, long undifferentiated evidence lists, shared evidence changed without a joint review, repeated paraphrases, absent substantive counterexamples or rivals, a crisis-only sample, unplaced records, unbound results and a required `KNOW` whose stance does not affirm its proposition. Flag substantive-looking commentary, missing presentation alternatives, prose dependencies with no corresponding link or headings that assert more than the record. For models with at least ten rules, report any closure containing more than half of the records. A warning calls for a source or scope decision.

**Existing tools.** Reuse the restricted YAML loader, canonical serializer and authority parser in `tools/character_index_core.py`. The repository validator already checks links, encoding, secrets, publication hazards and the authority graph; do not duplicate it. Introducing a UCRM CI check requires separate approval. Initial CI reporting is advisory for declared native models only. Making it a merge condition requires a further governance change.

**Enforceable now, by reading:** forms, authority, IDs, the separation of axes, absence states, evidence entries, permissions, revision entries and hand-assembled scenario packets. **Needs tools before it can be relied on:** package form as current authority, computed digests and validation states, automated retrieval and independent verification.

**Never enforceable by a program:** that a passage supports its sentence, that wording owes nothing to later reading, that a rival is a serious one, that commentary is free of substance, that an author has declared every dependency, or that a model is worth having. A vague model can satisfy every check here. That is why fidelity review is separate and is not optional before a model is offered as mature (Method Section 17).
