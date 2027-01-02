---
title: Manga / Anime Analytical Handoff and Integration Contract
artifact_id: MANGA_ANIME_ANALYTICAL_HANDOFF_AND_INTEGRATION_CONTRACT
artifact_type: analytical_handoff_integration_contract
version: "1.11"
status: canonical
scope: cross-session analytical transfer, evidence-state preservation, receipt, integration acceptance, and analytical language, quotation, register and referential clarity
created: 2026-09-13
last_updated: 2027-01-01
maintainer: ChatGPT + user
do_not_use_as_current_authority: false
do_not_use_as_literary_evidence: true
canonical_home: governance/source-policies/MANGA_ANIME_ANALYTICAL_HANDOFF_AND_INTEGRATION_CONTRACT.md
drafted_against_commit: a003f5ddb170ffee450e7854e21a79c0a78e4964
supersedes: null
superseded_by: null
---

# Manga / Anime Analytical Handoff and Integration Contract

> **Transfer the artifact, its evidence boundary, its unresolved obligations, and the exact state on which it was built. A prose summary alone is not an adequate transfer of substantial analysis.**

This contract defines cross-session transfer and acceptance. The [topology policy](MANGA_ANIME_EXECUTION_TOPOLOGY_AND_CAPABILITY_ROUTING_POLICY.md) allocates execution responsibilities; the [long-series protocol](MANGA_ANIME_LONG_SERIES_HYBRID_EXECUTION_PROTOCOL.md) defines phase readiness. Existing repository authority and [pre-commit guidance](../policies/CHANGE_INTEGRATION_CHECKLIST.md) continue to control publication.

The reusable [stage handoff template](templates/MANGA_ANIME_ANALYTICAL_STAGE_HANDOFF_TEMPLATE.md) implements this contract. Its headings and YAML are a documentation template, not a newly enforced repository schema. Equivalent established project formats are acceptable when the required information remains recoverable.

## 1. When a handoff is required

Use this contract when responsibility moves to a different session/environment and the receiving operation could otherwise lose scope, source provenance, analytical substance, unresolved evidence needs, or concurrency state. Important examples are architecture-to-local integration, local-to-cloud synthesis, cloud-to-local AV completion, and interrupted long-run recovery. The [audiovisual reconciliation protocol](MANGA_ANIME_AUDIOVISUAL_RECONCILIATION_PROTOCOL.md) specializes this contract for the relay between bundle-mediated reading and continuous audiovisual review.

A trivial internal action need not create a new artifact. For substantial transfers, use one operational packet with one start-here surface. This packet does not become another current series entrypoint.

Specialist and reviewer contributions inside one source-unit transaction ([topology Section 4.1](MANGA_ANIME_EXECUTION_TOPOLOGY_AND_CAPABILITY_ROUTING_POLICY.md#multi-agent-source-reading)) are preserved in that unit's transaction record under topology Section 4.1.5. They need a packet under this contract only when a responsibility, rather than a contribution, changes hands, or when substantial work would otherwise be lost.

## 2. Identity, scope, and authority

Retain the analytical artifact's established ID and canonical target path across sessions. A transfer ID identifies the transaction; it does not replace the artifact ID. Different responsibilities may warrant distinct artifacts, but environment labels alone do not justify `CLOUD_ANALYSIS`, `LOCAL_ANALYSIS`, and `FINAL_ANALYSIS` as competing monographs.

Record current authority using the existing policy and eligibility rules. A working cloud copy is not canonical merely because its ID matches a canonical artifact. A local commit does not establish semantic validity merely by existing. Preserve the adopted version until its successor is explicitly accepted through the applicable process.

Use operational stage states separately:

| `stage_state` | Meaning |
|---|---|
| `PLANNED` | Assignment defined; work not begun |
| `IN_PROGRESS` | Assigned work underway; results may be incomplete |
| `READY_FOR_HANDOFF` | Producer's declared scope is finished or truthfully bounded; transfer prepared |
| `ACCEPTED` | Receiver has verified the transfer and accepted responsibility |
| `BLOCKED` | A named requirement prevents the next assigned action |
| `INTEGRATED` | Accepted changes incorporated into the designated target; exact result recorded |

These states are not replacements for CANONICAL, ACTIVE/PROVISIONAL, SUPERSEDED, or HISTORICAL/LEGACY. `READY_FOR_HANDOFF` does not imply full artifact readiness; `INTEGRATED` does not by itself mean merged to `main` or cleared of all later-stage work.

## 3. Minimum transfer contents

A substantial packet must make the following recoverable. It may use a single Markdown record plus the delivered documents rather than many sidecars.

| Field group | Required information |
|---|---|
| Identity | Transfer ID, project/root, canonical entrypoint, artifact IDs and target paths |
| Assignment | Producer/receiver roles, assigned stage, requested output responsibility, permitted changes, next action |
| Authorization | Recoverable current owner instruction, permitted source range, write scope, and continuation boundary |
| Base | Repository, branch when relevant, full commit, current target blob/hash where available, governing policy/method revisions |
| Evidence | Source inventory/version, language/edition/continuity, inspected corpus boundary, routes to relevant witnesses |
| Inputs | Required artifacts, exact paths/IDs, version/hash references, access/inspection status, missing inputs |
| Outputs | Exact delivered files, intended role, identity/path, bytes/hash and version where available |
| Analytical state | Main conclusions, counterreadings, claim changes, unresolved questions, evidence limitations |
| Remaining work | Mandatory versus optional work, claims affected, acceptable resolution, responsible next stage |
| Preservation | Existing prose/IDs/locators/freezes that must remain intact; work that must not be redone |
| Receipt | Receiver integrity check, base drift assessment, acceptance/blocker, integration result and unresolved items |

Exact file hashes are required for substantial delivered files whenever their bytes are accessible. When bytes cannot be obtained, record the exact provider revision/ID and that integrity is not yet verified. The recipient must resolve that gap before applying a destructive replacement; never invent a checksum or mark an inaccessible file verified.

Do not include credentials, signed access tokens, unnecessary personal paths, raw media, or private acquisition material in a public receipt. A full private transport manifest and a sanitized public integration record may have different publication scopes; do not label both as interchangeable canonical analytical sources.

## 4. Source and knowledge boundaries

Specify the analyzed source boundary separately from the inventory that happens to be available. Include continuity, edition, language, release/build or inventory revision when material, and whether retrospective knowledge is allowed.

For prospective work, freeze entering and exiting knowledge boundaries. A recipient may have access to later documents but must not use them when the assignment excludes them. A new handoff does not authorize a new source range, adaptation, language witness, or live-service release.

A live-service assignment must use an exact locked inventory or other recoverable boundary rather than an indefinite description such as all current material. A later source release is a separate scope decision.

Distinguish primary evidence, deterministic derivatives, sequential interpretation, cumulative synthesis, and hypotheses. Availability in the same ZIP does not give these objects equal evidentiary status.

## 5. Input completeness and retrieval

The packet must contain the full produced analysis, not merely an abstract. It must provide sufficient source and corpus routes to test consequential claims without reconstructing the project from conversation history.

For large corpora, include a compact dispatch manifest and verified retrieval routes rather than insisting that every source fit in one upload. Mark inputs as fully inspected, partly inspected, available but not inspected, or inaccessible. These are inspection claims; a directory count is not proof of a reading.

The receiving session first reads governing state, scope, target contract, and unresolved questions, then retrieves the material needed for its analytical role. A source inventory is not itself evidence that the model consumed every listed item. Do not falsely report complete corpus coverage because search returned relevant snippets.

A useful small bootstrap can direct deep retrieval. A reductive bootstrap that removes contradiction, temporal state, or source distinctions cannot support a comprehensive synthesis by itself.

## 6. Coverage and unresolved evidence obligations

For each material evidence channel or source tranche, record requirement and inspection state independently:

| Requirement | Meaning |
|---|---|
| `REQUIRED` | Necessary to meet the artifact's approved responsibility |
| `OPTIONAL` | Useful enrichment that is not a completion prerequisite |
| `OUT_OF_SCOPE` | Excluded from this assignment; no implied coverage |

| Inspection state | Meaning |
|---|---|
| `COMPLETE_FOR_DECLARED_SCOPE` | Required inspection for the stated boundary completed, with an evidence route |
| `PARTIAL` | Some material inspected; remaining coverage explicitly identified |
| `PENDING` | Assigned but not yet inspected |
| `UNAVAILABLE` | A required access/processing/inspection route failed or does not exist here |
| `NOT_APPLICABLE` | No inspection claim because this channel is outside the responsibility |

Completeness must name a boundary. Do not use an unqualified `audio: COMPLETE` to describe a few sample clips, or `video: COMPLETE` for a set of sampled stills. Record the actual inspection method and sampling limitations.

Unresolved evidence obligations should identify affected claim IDs or stable section locators, the missing observation, source/interval, analytical consequence, next owner, and acceptance condition. Reuse existing claim IDs; do not rename an established claim system to satisfy this template.

For example, a pause may support a bounded timing observation while bodily hesitation remains unverified. The recipient should test the latter, not infer it from the former. A targeted AV question needs a source and interval when available; an unknown interval remains unknown until located.

Required unresolved evidence blocks the corresponding completion claim. Optional enrichment does not block an otherwise adequate scoped artifact. The producer may not silently convert REQUIRED into OPTIONAL to declare success. Scope changes require the authority applicable to the project and explicit recording.

For consequential refusals, preserve the public-safe incident reference, hold state, affected obligation and actual coverage from [topology Section 9.1](MANGA_ANIME_EXECUTION_TOPOLOGY_AND_CAPABILITY_ROUTING_POLICY.md#91-explicit-refusals-and-orchestration). Use `PENDING`, `PARTIAL` or `UNAVAILABLE` as applicable; neither a refusal nor an excluded post-refusal result establishes completed evidence inspection or independent review. Transfer only permitted material, never refused payloads or restricted raw logs. Record downstream reliance or unknown exposure.

## 7. Claim revision and preservation

Transfer enough of the argument to preserve its intellectual content: reasons, significant evidence, alternative explanations, disconfirming cases, developmental states, and limitations. Do not treat locators as decorative citations that can be dropped in a stylistic rewrite.

Use the archive policy's transition vocabulary:

| Claim/section | Earlier formulation | Transition | Proposed formulation | Evidence and counterevidence | Affected downstream homes |
|---|---|---|---|---|---|
| Existing ID or stable locator | Exact or faithful scoped statement | PRESERVE / STRENGTHEN / REVISE / DOWNGRADE / REJECT / OPEN | Revised bounded statement | Recoverable source route | Exact target paths |

The receiving analyst may revise supported conclusions, but must identify a reason beyond authorship preference or unfamiliarity. Preserve adequate incoming analysis and repair actual gaps. Do not gratuitously redo all prior readings, compress mature prose, discard unresolved disagreement, or convert retrospective corrections into false prospective knowledge.

## 8. Producer closeout

Before handoff, the producer verifies that delivered files exist, their identities and target paths are explicit, scope and limitations match actual work, output hashes/counts match the package, and pending obligations have a next owner.

Read back the final delivered documents. Check for truncation, broken tables, missing sections, unresolved placeholders, corrupted names, unsupported locators, and accidental inclusion of internal operational material. Perform the editorial check in section 15.6 on substantial analytical prose. Record known defects rather than passing them off as completed work.

A brief synopsis is useful as navigation, but must accompany rather than replace substantive outputs. The packet should say what must not be redone and what must still be tested.

## 9. Receiver acceptance

Before altering a live target, the receiver:

1. Verifies that this assignment is currently authorized and identifies the right repository/root and entrypoint.
2. Confirms the delivered file list and hashes or equivalent immutable revisions; inspects the actual full outputs.
3. Checks the source and knowledge boundary and the producer's coverage claims.
4. Compares the base snapshot with the current target state.
5. Accepts responsibility for named remaining work or records a precise blocker.

Receipt acceptance is not semantic approval of every claim. The receiver still performs its assigned analysis and the relevant acceptance review. Tool success or a model's own confidence cannot substitute for this check.

A receiving session must recover active refusal holds and dependent obligations before resuming. Accepting custody of a permitted partial handoff does not clear a refusal, authorize redispatch or certify a dependent stage. Identify the allowable next action and keep mandatory obligations blocked under topology Section 9.1.

## 10. Concurrency and stale-base handling

Where the target has advanced since dispatch, compare the handed-off base, returned candidate, and current target. Do not overwrite newer ledger rows, later source progress, or concurrent specialist corrections with stale whole-file content.

Classify drift as irrelevant to the scope, mechanically reconcilable, semantically material, or unresolved. Document the classification and changed paths. Reassess affected claims when drift is material; do not force a nominally clean merge at the expense of meaning.

The exact-head check required for publication is separate from a file hash. A matching blob does not prove the branch has not advanced. After any ambiguous write, inspect remote state before retrying. The live checklist governs atomic commits, non-forced updates, approved identities, readback, and failure recovery.

## 11. Semantic acceptance criteria

Acceptance must evaluate the artifact's actual responsibility, not only syntax or length. At minimum check source-boundary accuracy, traceable consequential claims, epistemic distinctions, state/relationship specificity where relevant, counterevidence, required-channel closure, consistency with current eligible corpus state, preservation of incoming analytical substance, and, for substantial analytical prose, the complete writing standard in section 15.

A full raw-source reread is not universally required. Verify the sources needed for high-impact new claims, quotations, contested conclusions, suspect locators, and representative checks appropriate to the artifact. Record the review scope; do not imply exhaustive verification when only a bounded audit was performed.

For AV integration, verify the actual inspection route and whether new findings change interpretation. For mature synthesis, check that it makes an argument rather than restates headings. For reconstruction, check its behavior/state constraints and prediction responsibilities separately from literary prose.

For a substantive sequential source reading, acceptance also establishes the criteria of topology Section 4.1.6. A multi-agent review receipt is evidence of process, not of correctness.

Passing a repository validator is necessary where required, but it is not a literary-quality certificate.

Refusal-related acceptance is dependency-specific. Exclude inadvertent post-refusal outputs, identify and resolve any downstream contamination, and accept only independently valid outputs with every required obligation met. A classifier label supplies no substantive finding; an allowed write does not prove fidelity or independence. Required independent review cannot be replaced by self-review. Do not promote a candidate with any outstanding required refusal-related obligation; optional unresolved enrichment may remain open within the declared scope under Section 6.

## 12. Publication receipt and promotion

The integration owner records accepted/rejected/deferred outputs, meaningful claim changes, exact target paths, remaining evidence obligations, checks performed and their actual results, resulting commit when one exists, and whether branch publication and main integration occurred.

Do not fabricate a commit ID, test result, or remote readback. A proposal package can legitimately have `published_commit: null` and `repository_checks: NOT_RUN`.

Respect the specialized owners of global indexes and character discovery. Coordinate their work when required; do not edit their outputs simply because this receipt lists them as downstream dependencies.

Promotion to current authority follows existing eligibility and archive rules. An optional open question can remain in a canonical scoped artifact; unresolved mandatory evidence cannot be hidden behind a canonical status label. Preserve a still-current prior version when a proposed replacement is not ready.

## 13. Retention and recovery

Store adopted conclusions in their established topical homes and current state in the canonical entrypoint. Retain a sanitized transfer/integration record only where it has a genuine provenance or recovery responsibility under the project architecture.

Do not commit bulky transport ZIPs or duplicate all input documents. Do not delete non-identical analysis merely because a handoff is over. Retire redundant handoff copies only after useful information is preserved and dependencies checked under the archive policy.

After interruption, recover actual current state and the last verified transfer or source-unit boundary. Distinguish drafted, handed off, accepted, integrated, and published. Never infer completion from the last conversational sentence.

## 14. Common invalid handoffs

A handoff is inadequate when it supplies only a summary of a substantial monograph; lists sources without their scope/versions; calls inaccessible audio inspected; treats frame extraction as continuous-video viewing; omits known contradictions; conceals a failed write; replaces a current entrypoint with a cloud copy; or claims that an unintegrated draft is canonical.

Repair the missing component or deliver truthfully bounded work. Do not solve a transfer defect by inventing evidence or flattening the analysis until it fits a convenient payload.

<a id="15-named-subjects-and-referential-clarity-in-analytical-prose"></a>

## 15. Analytical language, quotations, register and referential clarity

> **Analyze characters as identifiable individuals, not interchangeable narrative functions. Keep a role when it explains the story; keep anonymity when the source requires it.**

This section applies to all substantial analytical prose in the corpus, whether or not the work crosses sessions: sequential readings and synopses, character monographs, operational reconstruction models, relationship and comparative studies, specialist and integrated syntheses, causal analyses and event reconstructions, and longitudinal or retrospective commentary, for manga, anime, light novels, visual novels, game scripts and comparable sources. It is a writing and acceptance standard. Project methods retain their document structures except for the presentation of standalone operational character models specified in section 15.9.

### 15.1 Named-subject default

When a character's identity is established within the permitted analytical knowledge boundary, use the character's canonical name, or an unambiguous natural short form, as the normal reference. An institutional role, social position, narrative function, relationship label or epithet must not become the habitual substitute for an available personal identity. Literary archetypes such as the heroine, the rival or the guardian are not substitutes for identities.

The aim is not maximal repetition of names. Pronouns, occasional epithets and stylistic variation remain appropriate when the subject is unmistakable. Neither a low nor a high proportion of proper names is by itself a defect or a proof of clarity.

### 15.2 Knowledge boundaries, concealment and aliases

Distinguish at least three boundaries:

| Boundary | Governs |
|---|---|
| Scene-level knowledge | What the focalizer and the characters know at that moment. |
| Completed-source analytical knowledge | What the reader can establish by the end of the authorized unit. |
| Project-level admitted knowledge | What the project has established through its current cumulative evidence boundary. |

A source-facing reconstruction may keep an initially unnamed figure unnamed when the source deliberately conceals the identity. A retrospective synopsis may use a name disclosed later within the same admitted unit, but must not hide that the identity was concealed at the earlier point. Where useful, state both, for example: a witness knows the rescuer only by an epithet; the unit later identifies the rescuer by name.

Do not resolve an identity the evidence treats as inference; keep it marked as inference. Do not invent names for unnamed characters. Do not replace an alias before the identity relationship is established at the relevant boundary. Do not expose a secret identity in a passage meant to preserve first-encounter knowledge. Do not conflate characters who occupy similar roles. Preserve meaningful changes of name, title or persona. Do not give a character, or an earlier passage, knowledge that arrives only later. Intentional anonymity, mistaken identity and concealment are narrative phenomena, not prose defects.

**Japanese name readings and official spellings.** Treat the written name, its Japanese reading, and its official Latin-script or English spelling as separate, evidence-bearing facts. For each newly introduced or substantively revised name, preserve the original script exactly as attested; verify the kana reading using source furigana/ruby, an attributable official Japanese name/profile listing, or an unambiguous spoken identification of that same person in authorized material. An ordinary kanji reading, dictionary, automated transcription, fan database, or model inference is not proof of a personal-name reading. A spoken witness establishes only what can actually be heard and attributed, not the spelling by itself.

**Required official spelling check.** Check each newly introduced or substantively revised character name and each subject of a new or substantively revised monograph or operational model, even when the spelling is inherited. Commissioned rereads and modernization passes cover the characters in their assigned scope. Apply the same check before discovery enrollment or substantive name or identity revision. Reuse a reviewed record that matches the subject and scope unless new evidence calls it into question. No retrospective sweep is required.

For each required check without adequate reviewed evidence, actively seek an official Latin-script or English rendering within the access and knowledge limits below. Check the applicable original publication and licensed edition first where accessible, then the publisher's or creator's official profiles, official franchise or adaptation sites, and other licensed material as needed. Search by the attested original form where possible. Inspect the underlying reference. Search snippets and fan sources are leads only. An applicable verified form suffices absent a material conflict. A spelling attested only in an adaptation may guide display when the correspondence is already established and no better applicable form is available. Attribute it to that adaptation and leave the original edition's spelling unverified.

**Blind and prospective readings.** Readers must not search or open results, profiles or links that could reveal excluded information. Where the assignment permits, a detached verifier outside the blind reading may check authorized naming metadata for a form already disclosed to the reader. Return only the supplied key, safe spelling or reading and verification status. Withhold even a spelling that would reveal a concealed identity, alias connection or later disclosure. Keep citations, URLs, search material and any revealing rationale outside the reader's accessible context until release. The verifier must not contribute exposed knowledge to independent interpretation or judgment. Stricter packet or access restrictions prevail.

If no safe route exists, retain the attested form or a boundary-safe description. Record deferral and the earliest permitted review point without revealing restricted details. At that point the responsible integrator completes the check or records remaining access limits. Preserve frozen readings and document any accidental exposure and its effect on independence before claiming blind results.

**Record and disposition.** In the existing evidence or acceptance record (discovery notes for enrollment), cite the reviewed record or identify the references checked, their scope and the outcome. Distinguish a verified form, conflicting forms, an unsuccessful search and a check blocked or deferred by access or knowledge limits. An unsuccessful search establishes only what was found in the sources consulted. Carry pending checks into handoff under section 6. Keep sensitive details separate until release.

Prefer an official English or Latin-script spelling verified for the applicable work, medium, continuity and edition (for example, the licensed light-novel spelling for that light-novel subject). An approved verified kana reading may be romanized consistently when no official spelling is verified; label it as project transliteration, not official localization. Record the forms, whether each is verified, transliterated, disputed or unknown, and an exact source locator or attributable official metadata reference in the existing project name/identity ledger, reading or acceptance record. Official naming metadata establishes only the named form, not narrative admission, identity across adaptations or any new character fact. Do not acquire otherwise unauthorized sources, consult future narrative material to settle a prospective name, or silently resolve conflicting readings/spellings. Preserve disagreements with source/continuity qualifiers and use the source-script name or an unambiguous descriptive reference while unresolved. A descriptive reference is not an invented name.

Keep established identities and their identifiers stable; apply the registry-specific rules in [Character discovery: name evidence](../../characters/README.md#name-evidence-and-stable-identifiers). If a spelling or reading correction changes identity or attribution, use the substantive correction route rather than an editorial substitution.

### 15.3 Attribution

A reader should be able to tell which named person acted, who observed it, who formed a belief or inference, who spoke and who received the communication, who was affected by a decision, and whether an invoked title matters to the interpretation. Avoid sequences in which one descriptor, such as the girl, the teacher or the prince, could refer to different people without an explicit transition. A causal sentence must keep its actual agent.

### 15.4 Purposeful role labels

Use a role label when it carries analytical work the name alone would not: a reputation as experienced by people who do not know the person; authority exercised through an office; the obligations of a post; a competitive or institutional structure that shapes perception; the title by which a character is known inside a focalized passage. Evaluate each use. Do not convert every role reference into a name.

### 15.5 Frozen and historical artifacts

Reference repairs in frozen or historical analytical material remain subject to existing edit authority, the archive policy, and the [frozen-release protections in routing section 8.2](../AGENT_ROUTING.md#84-frozen-release-administrative-maintenance). This section grants no new edit authority. Do not edit artifacts declared byte-immutable, hash-locked or archival-locked, or assigned `NONE_FROZEN`; keep those artifacts unchanged and direct the repair to an already authorized separate erratum, wrapper or successor, as applicable. Incrementing a version does not waive any authority restriction or lock.

Where existing authority and protections permit the edit, a repair that only restores names or resolves ambiguity, leaving attribution, focalization, historical knowledge, claims, observations, locators and arguments unchanged, may be applied as a recorded editorial repair: increment the artifact's version and keep a record of what changed and why. A change that alters attribution, focalization, knowledge state or claim meaning is a substantive correction and uses the archive policy's revision vocabulary and a visible erratum; it is never folded silently into an editorial pass.

### 15.6 Editorial verification before semantic acceptance, authority promotion, or integration

Before semantic acceptance, authority promotion, or integration of substantial analytical prose, perform a bounded editorial check. Include the following name-and-reference check and review the same sample against sections 15.7–15.10.

1. Sample the introduction or synopsis, at least one substantial middle section, and the concluding synthesis or exit state. For long, character-intensive documents, extend the sample to every major relationship and any section where actors could be confused.
2. Ask: are known people consistently identifiable; are titles serving a purpose; is anyone reduced to a recurring archetype or functional label; are pronouns unambiguous; is concealment preserved where the source requires it; are speaker, thinker and recipient correctly attributed; does each description respect its knowledge boundary? For newly introduced or substantively revised Japanese names, check the recorded original form, reading, official spelling or labeled transliteration, source locator, and unresolved status against section 15.2; a name is not verified merely by repeated use. For subjects covered by the required spelling check, confirm the record or reviewed reference covers the assigned scope, including inherited spellings. Check the basis for fallback, any conflicts, separation of blind readers from restricted metadata and the disposition of due or pending checks. A bare transliteration label does not establish that a search occurred.
3. Classify material name and reference findings as `JUSTIFIED_ROLE_REFERENCE`, `SOURCE_REQUIRED_ANONYMITY`, `KNOWLEDGE_BOUNDARY_REQUIRED`, `UNNECESSARY_GENERICIZATION`, `AMBIGUOUS_REFERENT` or `INCORRECT_IDENTITY_OR_ATTRIBUTION`, and repair only supported defects.
4. Check the language of exposition and the register appropriate to the artifact, including the prohibition on first-person analytical narration and the priority of analytical clarity over literary ornament in section 15.9. Check whether a reader can identify the actors, the analytical proposition and its evidentiary basis without decoding mannered diction, figurative language or a cryptic heading. Distinguish analyst self-reference from attributed quotations and necessary operational provenance; verify that any editorial conversion preserves the strength and basis of the claim. Can a reader identify the evidence for each consequential inference in the sample? Include a quotation and its English rendering if present, extending the sample as needed. If the work under review contains a translation-sensitive quotation as defined in section 15.8, select one and check whether the commentary explains how the choice of wording affects the claim. Check accuracy, attribution and any ambiguity that affects the argument. Section 11's source verification requirements still apply.
5. For sustained argument, trace a central judgment through a concrete detail to its implications and strongest material qualification. For shorter records, check that the wording preserves attribution, uncertainty and limits. For standalone operational character models, include the [model review](../analytical-methods/CHARACTER_RECONSTRUCTION_EDITORIAL_STANDARD.md#editorial-review) in this same sample, within the scope of the work.
6. Record the sampled scope, material findings and their disposition in the existing producer closeout, acceptance or integration record. Use the classifications in step 3 for name and reference findings only. Describe other issues in plain language. Correct material departures before acceptance or record the affected work as pending.

A mechanical scanner may list candidate labels for review. It must not certify correctness by frequency counts, and it must not perform automatic substitution. The check requires human-readable semantic judgment.

### 15.7 Language of analysis

Write analytical exposition in English, including descriptive headings, summaries, arguments, conclusions and analytical commentary in tables and ledgers. Inspect sources directly in the languages and editions the project admits. The publication language imposes no translation step on source inspection. Retain canonical names, original titles, locators, identifiers and controlled vocabulary. Gloss significant foreign terms in English on first use.

### 15.8 Quotations and translation

Quote the verified wording of the source actually inspected. Follow each non-English direct quotation immediately with a parenthetical English translation. For example, an illustrative Japanese phrase is 「仕方がない」 (“It can't be helped”). English quotations need no duplicate rendering. Keep quotations brief, attributable and traceable under the project's citation and publication rules.

Distinguish verbatim evidence from paraphrase and reconstruction. Identify a borrowed translation by edition or track. A single document-level note may identify analyst translations throughout. If only a localization is available, identify it and limit the claim accordingly. Never back-translate to supply an unattested original or silently substitute subtitles for spoken dialogue.

Where an interpretation turns on register, wordplay, forms of address or an omitted subject, explain what the English rendering loses. Preserve plausible alternatives when the wording leaves a consequential question open. A choice made in translation cannot independently establish the interpretation it assumes.

#### Translation-sensitive quotations

If a defensible change in English wording could materially change a conclusion or the confidence it warrants, or if the conclusion depends on a nuance the translation obscures, add a brief explanation beside the quotation or in a linked note. Keep the immediate parenthetical translation. Routine quotations need no additional annotation.

1. Give an idiomatic English rendering in the parentheses. Add a literal gloss where it helps the reader see what the rendering supplies, omits or changes.
2. Identify the relevant feature of the original and explain its effect in this exchange or passage. Address the relationship between speakers, cultural context or an allusion where the evidence supports it and it affects the reading.
3. Give any credible alternative rendering that changes the inference. Explain which evidence favors a reading, what remains uncertain and which conclusions hold across the alternatives. If the evidence cannot decide between them, qualify the claim accordingly.

Use continuous prose or a note as space permits. For example, in an invented exchange, a speaker replies 「もういい。」 (“That's enough.”) after asking a friend for help and watching the first attempt fail. “Never mind” suggests the speaker is withdrawing the request. Either reading supports stopping the attempt. A claim that the speaker has lost patience with the friend needs further evidence, such as the speaker's next remark.

### 15.9 Register by analytical purpose

Use clear academic prose in episode, chapter, volume and equivalent sequential readings. Identify what the source shows, who perceives or reports it, and how the evidence supports the interpretation. Qualify uncertain motives and address credible alternatives when they affect the conclusion. A useful test is whether a later reader could identify what evidence would change the judgment.

For example, if a scene shows a speaker pausing before an answer, describe the timing and context. Explain what supports an inference of reluctance and whether another explanation remains plausible. Avoid narrating an inferred private struggle as an observed event.

**Analytical voice and grammatical person.** Use an impersonal, third-person academic voice in all substantial analytical exposition covered by this section, including sequential readings, character reconstructions, relationship studies, monographs and syntheses. Do not use first-person singular or plural analyst narration (for example, "I argue," "I read this as," "my interpretation," or the editorial "we"). Present arguments through the evidence, the analysis or explicitly identified analytical judgments, not the rhetorical identity of an authoring model. Preserve attribution of observations, inferences, hypotheses, competing interpretations, uncertainty and confidence. Impersonal prose does not require passive voice or imply that an inference is an established fact.

This prohibition does not apply to attributed source quotations, character dialogue, narrator speech or their faithful translations, or to clearly demarcated methodological and operational records where first-person attribution is necessary to document actual inspection, actions, independent contributions or analytical provenance. Prefer precise, objective descriptions of those procedures and retain relevant distinctions between observers. Do not remove or obscure necessary provenance to satisfy the voice standard.

For example, replace "I interpret the pause as reluctance" with "The pause supports an inference of reluctance," retaining the evidence and any alternative explanations. Replace "I did not find an earlier occurrence" with "A search of the admitted earlier material did not identify an occurrence," retaining the actual search scope and limitations. Do not convert a bounded negative finding into proof of absence. Editorial conversion must preserve the claim, evidentiary basis, locators, knowledge boundary, uncertainty, counterarguments and substantive reasoning. Apply section 15.10; no retrospective rewrite or new edit authority is implied.

#### Analytical Monograph Register

Write substantial analysis across the corpus in an impersonal, thesis-driven scholarly voice. Give the reader an interpretation worth testing and the means to judge it. A synthesis should state its governing thesis early, identify the question it answers and let the evidence determine how far the answer holds. If the evidence leaves the central question open, explain what can still be established and where the alternatives diverge.

**Develop the argument.** Start from something specific that a person says, does, perceives or fails to notice, or from a choice of language, framing, sequence or form. Explain why that detail bears on the claim. A description such as *self-sacrificing* leaves several questions open. Who chose the cost? Who else incurred it? What happened when the same choice was available at someone else's expense? Pursue the distinctions that change the reading. Use an abstract term only when its meaning is clear in the conduct or form it explains.

**Test the explanation.** Give a credible competing reading its strongest evidence. Identify what it explains well, where it fails and what would distinguish the accounts if the evidence cannot. Follow changes across occasions when the scope permits. A character may recognize a mistake long before gaining the capacity to act differently. Preserve such uneven development, genuine contradictions and disagreement between observers. Avoid inventing a motive, a rival or a developmental arc to complete an argument.

**Write with a discernible judgment.** Name the actor and use direct verbs. State supported conclusions plainly and place uncertainty beside the proposition it qualifies. Give headings enough substance to orient the reader. A precise contrast, a change of pace or a brief concluding sentence can make a difficult inference memorable. The preceding analysis must earn that emphasis. Avoid conversational asides, repeated declarations of importance, stock reversals and strings of abstract labels. A strong conclusion tells the reader what the evidence changes about the opening claim.

**Prioritize analytical clarity over literary ornament.** Write in contemporary, natural scholarly English. Sophistication should reside in the interpretation, explanatory reasoning and treatment of evidence rather than in affected diction or rhetorical complexity.

Avoid purple prose, unnecessarily archaic or mannered expressions, cryptic headings, theatrical narration and figurative language that obscures an otherwise straightforward analytical proposition. Identify characters, actions, motives, relationships and narrative functions explicitly where doing so improves comprehension.

Metaphor, rhetorical questions, irony and aesthetic judgments are permissible when they materially contribute to the analysis. They should not substitute for an explicit analytical conclusion or require the reader to reconstruct the analyst's intended meaning.

When clarity and literary elegance conflict, prioritize clarity. This does not require simplistic prose, mechanical sentence structures or the elimination of disciplinary terminology. Preserve analytical depth, nuance and a distinctive scholarly voice.

**Worked editorial example.** The [Kanon leadership synthesis](../../series/love-live-superstar/05%20Specialist%20Synthesis/character_and_relationship/02_KANON_CENTER_LEADERSHIP_VOICE_AND_DECENTERING.md) describes her classmates in S1E09 with the sentence, "Here at last is a public admirably equipped to understand an artist's troubles." A clearer formulation in context is: "Kanon's classmates encounter a version of the same creative difficulty she faces as the group's lyricist. Neither the classmates tasked with suggesting a name nor Kanon can yet articulate a distinctive group identity. Kanon tells these classmates that the other members rely on her too much. The group expects her to express in lyrics what her classmates struggle to capture in a name." The revision states the participants, shared problem and interpretive significance rather than relying on the reader to decode the ironic characterization of a public and an artist. It does not establish that the classmates themselves recognize or sympathize with Kanon's predicament. This is an example of exposition, not a new finding or authorization to edit the cited synthesis. Keep the example and its link outside blind or restricted assignments unless permitted by their scope.

#### Stylistic exemplar

The reference is [*Hikigaya Hachiman — Narration, Self-Deception, and Growth*, V2](../../series/oregairu/V2%20Analysis/05%20Specialist%20Synthesis/02_HIKIGAYA_HACHIMAN_NARRATION_SELF_DECEPTION_AND_GROWTH.md) (full-series spoilers). Section 2 distinguishes detecting possible interest, judging how likely it is and allowing it to guide action. Section 7 shows how a familiar explanation can retain its force within a narrower range. Section 12 tracks two related capacities developing at different rates. Section 23 turns the argument's own assumptions into questions that could weaken it. Section 25 returns to the opening problem with a more precise answer.

These passages illustrate how to reason in prose. Follow this contract for names, translations, attribution and evidence. The exemplar supplies no findings for another work and prescribes no jargon, cadence, paragraph length or quota of rhetorical contrasts. Consulting it is optional. Keep it outside blind and restricted reading assignments unless expressly within scope.

#### Application by artifact

| Artifact | What the register requires |
|---|---|
| Sequential reading or synopsis | Preserve the events, viewpoint and knowledge available at the unit. Keep the synopsis intelligible as a sequence of events. Develop local interpretations in the analysis and leave later outcomes open. |
| Monograph, relationship study, specialist or integrated synthesis | Sustain a thesis across the most informative cases. Explain ordinary conduct as well as exceptional decisions. Account for changes of perspective, form and relationship where they affect the argument. |
| Comparative study | Establish the basis for comparison. Explain which differences in context, medium or evidence could account for the apparent contrast and qualify the conclusion accordingly. |
| Ledger, table or audiovisual observation | Keep the entry concise and attributable. Preserve locators, the channel inspected and the distinction between observation and inference. A short record need not contain an essay. |
| Operational reconstruction model | State the conditions, expected conduct and limits in concise prose. Use the [character reconstruction editorial standard and model template](../analytical-methods/CHARACTER_RECONSTRUCTION_EDITORIAL_STANDARD.md) for standalone models, including those built under project-specific methods. |

**Illustration with invented evidence.** At two rehearsals, Nell volunteered to play first. At the public recital she asked to go second. A ledger can stop with those observations and their locators. A synthesis might continue as follows.

> At rehearsal, the other players had been waiting for someone to begin. Nell broke the silence both times. At the recital the order was already settled when she asked to exchange places. The contrast suggests that Nell is willing to end a delay even if she has little preference for the opening spot. Yet she may simply enjoy playing first in private. What would she do at a rehearsal where another player was already scheduled to open?

The same distinction matters in a model. A stalled rehearsal supports a conditional expectation that Nell might volunteer again. Whether she would volunteer to open a public performance remains uncertain. The [model template](../analytical-methods/CHARACTER_RECONSTRUCTION_EDITORIAL_STANDARD.md#worked-rule) shows how to preserve that limit.

Other artifacts retain the outline, evidence labels, coverage and review standards their methods require.

### 15.10 Applicability and preservation

Apply these conventions to new analytical prose and substantive revisions, including work still awaiting initial acceptance. Limit review of previously accepted work to the revised scope. An explicit owner instruction may specify an exception for a named output. Record its scope in the existing project or acceptance record. The language of a source or earlier reading alone creates no exception.

Source transcripts, raw evidence fields, machine syntax and creative passages retain their own conventions. The surrounding analysis follows this standard. Existing restrictions on source publication remain in force.

This amendment requires no retrospective conversion and grants no edit authority. Respect section 15.5 and all existing freezes. In separately authorized translations, preserve claims, uncertainty, dissent, evidence locators and the original knowledge boundary. Record substantive reinterpretation separately under section 7 and the applicable correction procedure.

## Changelog

### v1.11 - 2027-01-01 - Refusals and dependent acceptance

Sections 6, 9 and 11 preserve refusal holds and dependent obligations in handoffs and semantic acceptance.

### v1.10 - 2026-12-31 - Clarity over literary ornament

Sections 15.6 and 15.9 explicitly prioritize intelligible, contemporary scholarly prose over ornament, provide a worked editorial example and extend the existing bounded review to clarity of analytical propositions. Preserve the existing evidentiary, stylistic and applicability safeguards; no retrospective conversion is authorized.

### v1.9 - 2026-12-31 - Official spelling checks and blind readings

Sections 15.2 and 15.6 require a documented official spelling check, define safe verification and deferral for restricted readings, and preserve source boundaries, stable identifiers and frozen work.

### v1.8 - 2026-12-29 - Translation-sensitive quotations

Section 15.8 specifies when and how to explain a consequential translation choice. Section 15.6 includes such a passage in the existing editorial sample when present. Section 15.10 continues to govern scope and preservation.

### v1.7 - 2026-12-28 - Analytical Monograph Register

Sections 15.6 and 15.9 apply the register by analytical purpose, identify the Hachiman synthesis as a stylistic exemplar and include standalone model presentation in the existing editorial review. Section 15.10 continues to govern revisions and exceptions.

### v1.6 - 2026-12-24 - Japanese name evidence

Adds source-bound verification of Japanese names, readings and official spellings to section 15.2 and its existing editorial acceptance check. Preserves stable IDs, knowledge boundaries, disputed forms and frozen artifacts; no retrospective conversion or source admission is authorized.

### v1.5 - 2026-12-23 - Impersonal analytical voice

Specifies third-person analytical exposition in section 15.9 and checks it in section 15.6. Preserves source quotations, necessary methodological and operational provenance, epistemic distinctions, and existing applicability and freeze protections. No retrospective conversion is required.

### v1.4 - 2026-12-23 - Analytical writing conventions

Extends section 15 and its existing editorial review to cover exposition, translation fidelity and register. Preserves sections 15.1–15.5 and the prior section 15 anchor.

### v1.3 - 2026-11-15 - Multi-agent source reading

Section 1 keeps intra-unit specialist and reviewer contributions in the unit's transaction record under topology Section 4.1 rather than requiring a packet for each, and Section 11 adds that section's acceptance criteria for substantive source readings. Transfer, receipt and publication requirements are unchanged.

### v1.2 - 2026-10-24 - Audiovisual reconciliation link

Points the bundle-mediated to continuous-AV relay to the audiovisual reconciliation protocol, which specializes this contract. No requirement here changes.

### v1.1 - 2026-10-14 - Named subjects and referential clarity

Adds section 15: the named-subject default, knowledge-boundary and concealment safeguards, attribution and purposeful-role rules, reference repairs subject to existing edit authority and frozen-artifact protections, and a bounded editorial check before semantic acceptance, authority promotion, or integration. Adds the producer-closeout check, the corresponding handoff-template checklist item, and a requirement to record sampled scope and material findings in the producer closeout, acceptance or integration record. Existing transfer and receipt formats, receipt-versus-semantic-acceptance distinctions, stage states, and publication controls remain unchanged.

### v1.0 - 2026-09-13 - Proposed initial contract

Establishes stable identity across relays, source/knowledge boundaries, full-output transfer, requirement-versus-coverage separation, claim-level obligations, stale-base reconciliation, semantic acceptance, and truthful integration receipts.
