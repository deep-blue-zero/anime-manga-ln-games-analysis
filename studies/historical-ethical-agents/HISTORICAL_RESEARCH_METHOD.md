---
study_id: historical-ethical-agents
artifact_id: HEA-METHOD-RESEARCH
artifact_type: analytical_method
scope: SOURCE_CRITICAL_HISTORICAL_RESEARCH
generation: HEA-V1
version: "1.5"
status: active_provisional
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
do_not_use_as_literary_evidence: true
canonical_home: studies/historical-ethical-agents/HISTORICAL_RESEARCH_METHOD.md
---

# Historical research method

This method governs how the study reads sources about real people and what it may claim from them. It contains no scores and no scoring rule. Rating is governed by the separate [assessment protocol](HISTORICAL_ASSESSMENT_PROTOCOL.md), which is a noncurrent draft until the owner adopts it. Where the results go is set by the [synthesis architecture](HISTORICAL_SYNTHESIS_ARCHITECTURE.md).

**Governing principle.** A historical person is known only through records that somebody had reasons to make, keep and copy. Every claim therefore says what the record is, what it can establish, and what would change the reading.

## 1. Analysis units

Four units are kept apart. A dossier may hold several. None is silently converted into another.

| Unit | Code | What it is about | Can it become an atlas profile? |
| --- | --- | --- | --- |
| Historical agent | `HA` | The conduct, decisions and attributable commitments of a real person over a stated period | Candidate, once the assessment protocol is adopted |
| Historical phase | `HP` | A historical agent restricted to one role or period | Candidate, under the phase test below |
| Articulated thought | `AT` | Claims, arguments and prescriptions in a bounded set of texts | No. A separate model would be needed |
| Historical representation | `HR` | A bounded textual portrayal of a person | No |

Socrates is the plainest case. Plato's Socrates in the *Apology*, Xenophon's Socrates in the *Memorabilia* and Aristophanes' Socrates in the *Clouds* are three `HR` units. What can be recovered about the man tried in 399 BCE is an `HA` question, and it may have a much thinner answer than any of the three.

**Principles are evidence, not conduct.** What a person argued is evidence of what they argued, and sometimes of what they valued. It is not evidence that they acted on it. The reverse also holds: missing evidence of conduct limits the `HA` unit and leaves the `AT` unit intact.

**Phase test.** Open an `HP` unit only when all three hold:

1. the period has its own dated evidence for conduct, not just a later summary;
2. the person's role, power or declared commitments differed in a way that changes which choices were open to them; and
3. merging the periods would hide a difference that bears on an ethical reading.

A phase is never opened to add rows or to isolate a person's best or worst years. The dossier says which phases were considered and rejected.

**Identifiers.** `hist:<person-slug>` names the person. `hist:<person-slug>@<unit-slug>` names a unit, for example `hist:lyndon-b-johnson@presidency-1963-1969`. IDs are recorded once in [the subject registry](registry/subjects.jsonl) and never reused.

## 2. Source criticism

### 2.1 What each source record states

Each source used in a dossier has an ID (`<PREFIX>-S01`) and records, where it can be established:

1. author, date, place, genre, intended audience and purpose;
2. how close the author was to the event, decision or speech, and how long afterwards it was written;
3. transmission: autograph, authenticated copy, edition, stenographic record, reconstructed speech, manuscript tradition, compilation, or later editing;
4. attribution disputes and editorial intervention;
5. interests: self-presentation, hostility, patronage, official function, legal exposure, piety, ideology;
6. the exact edition, translation and translator inspected, with a stable URL, DOI or bibliographic reference;
7. the access grade and witness family (below); and
8. how far it was searched: read whole, read in named parts, or searched for named words.

### 2.2 Source classes

| Class | Meaning |
| --- | --- |
| `P1` | The person's own text or act in a form close to its production: autograph, authenticated letter, promulgated order, recording, critical edition of an undisputed work |
| `P2` | Contemporary record by a participant or official body: minutes, transcripts, court files, inscriptions, dispatches |
| `P3` | Contemporary testimony by others: diaries, press, petitions, reports of affected people |
| `R1` | Retrospective testimony by a participant, including memoirs and later interviews |
| `R2` | Later tradition or compilation: disciples' collections, ancient biography, hagiography, chronicle |
| `SC` | Modern scholarship, including critical introductions |
| `RF` | Reference works used for orientation or bibliography only |

A `P1` source is not thereby truthful. A royal inscription is a primary source for what the king wanted read.

### 2.3 Access grades

| Grade | Meaning | May support a claim? |
| --- | --- | --- |
| `ORIGINAL` | The passage was read in its original language in an identified edition | Yes |
| `TRANSLATION` | The passage was read in an identified translation | Yes, limited where wording matters |
| `VIA` | The passage was read only as quoted in another identified work | Yes, naming the carrier, never as direct inspection |
| `ABSTRACT` | Only an abstract, preview or review of a work was read | Only for what that text itself says |
| `LEAD` | Known from bibliography or general knowledge; not opened | **No** |

`LEAD` entries are useful and must be labelled. General knowledge held by a model is a lead. It becomes evidence only when a source is opened. No page number, quotation or archival reference is supplied from memory.

### 2.4 Witness families

Later works often repeat one testimony. Sources that depend on the same account belong to one **witness family** and count once. Each dossier names its families and says which claims rest on one family only. Ten biographies citing one memoir are one witness.

**Witnesses who share a side.** Plato and Xenophon wrote separately, so they are two families. Both were devoted to Socrates, so they are one **party**. The source basis names parties as well as families. A claim supported by one party alone is at most `WELL_SUPPORTED`, however many of its members say it.

### 2.5 What a record can establish

State which of these a source supports. Moving to a later row needs further evidence, and the dossier shows it.

| Rung | Question |
| --- | --- |
| `EVENT` | Did it happen? |
| `UTTERANCE` | Did the person say or write this, in these or similar words? |
| `DECISION` | Did the person decide it, and with what authority? |
| `CONTRIBUTION` | How far did that decision cause what followed? |
| `STATED_REASON` | What reason did the person give, to whom, and when? |
| `COMMITMENT` | Does repeated or costly conduct show that the reason governed action? |
| `INTERPRETATION` | What do later readers, or this analysis, make of it? |

## 3. Attribution of conduct

For each consequential decision, record five things.

**Agency.** One of `DIRECT` (did it), `ORDERED`, `APPROVED`, `DELEGATED` (set the end and left the means), `TOLERATED` (knew, could have acted, did not), `DRAFTED` (wrote what another authority decided and issued), `ENDORSED` (praised or defended what others did, without power over the outcome), `INSTITUTIONAL` (done by a body the person led, with no located personal act), `REPORTED` (a witness names the person and does not show what their part was).

The code says what the person's part was. How well that is confirmed belongs in `certainty`. If a single witness says that someone ordered an execution, the code is `ORDERED` and the certainty is low. An ancient person is otherwise marked down twice for one weakness. `APPROVED` needs power over the outcome. Without it, approval shows an attitude and is `ENDORSED`.

**Knowledge.** What the person demonstrably knew at the time, and how that is known. Hindsight goes in a separate sentence.

**Alternatives.** The options that contemporaries, preferably named ones, treated as open. An alternative that nobody then proposed may be noted as the analyst's, and carries less weight.

**Constraint and opportunity.** What limited the choice, and what the person's office made possible. A monarch and a private tutor face different tests. Greater power produces more evidence about some questions. It is not itself a finding.

**Cost.** What keeping or breaking the commitment cost the person, and what it cost others.

Keep these questions separate: whether the person was sincere, whether the policy worked, and what the conduct shows about ethical orientation. A failed policy is not evidence of indifference, and a successful one is not evidence of care.

## 4. Whose evidence survives

Records favour rulers, authors and literate men. Each dossier looks for evidence from people subject to the person's decisions and says what was found, what was sought and not found, and what no longer exists or was never made. Examples are petitions, trial records, testimony to commissions, opposition press, letters from relatives and household evidence.

**Silence rule.** The absence of a recorded protest, regret or alternative is evidence only when the record would very probably have preserved it. Otherwise it is recorded as untested.

## 5. Language and translation

1. Read decisive passages in the original wherever a text is openly available. Identify the edition.
2. Give the original wording briefly, followed by an English rendering in parentheses. Name the translator, or mark the rendering as the study's own.
3. Where a term carries the argument, such as *ren* 仁, *dhaṃma*, *ʿaṣabiyya*, *virtù* or *Achtung*, explain the choice of rendering, give a credible rival, and say whether the claim survives it.
4. A model's reading of an original text is an analyst's reading. It is not verified philology. Say so in the source basis, and check decisive passages against a published translation or commentary.
5. Keep three things apart: what the words mean, how they are idiomatically rendered, and what they did in their setting.

## 6. Context without excuse or anachronism

Context explains what concepts, information and choices were available. It does not settle an ethical question by declaring conduct normal for its time. Two checks apply:

- **Against excuse:** did any contemporary, including those affected, object, refuse or act otherwise? If so, the alternative was thinkable.
- **Against anachronism:** is the analysis using a modern term as if the person had it? Mark it as the analyst's term, and describe the conduct in words the person's contemporaries would have recognized.

## 7. Scholarship

Use specialist scholarship for textual status, chronology and consequential interpretation. Where credible scholars disagree on something that matters, give each side its best evidence and say what would decide it. Agreement among scholars who share one witness family is not independent confirmation. Encyclopedic web pages, quotation sites and search snippets are never evidence. A scholarly reference work with a named author, such as the *Stanford Encyclopedia of Philosophy*, is `SC` for its author's interpretation and `RF` for everything else.

## 8. Claims

A material claim gets a stable ID in the subject's evidence ledger. The ledger is JSON Lines. Each line has these fields:

| Field | Content |
| --- | --- |
| `claim_id` | `<PREFIX>-C001`, never reused |
| `unit_ids` | The analysis units the claim is about |
| `date` | When the conduct or text belongs, not when it was reported |
| `statement` | One proposition, in the words the evidence allows |
| `rung` | From Section 2.5 |
| `agency` | From Section 3, or `NA` for texts |
| `support` | List of `{source_id, locator, access, note}` |
| `contrary` | The same, for evidence that weakens or limits the claim |
| `certainty` | `ESTABLISHED`, `WELL_SUPPORTED`, `CONTESTED`, `WEAK` or `UNRESOLVED` |
| `limits` | What the claim does not show |
| `bears_on` | Questions from the seven [shared constructs](../pactrih-ethical-topology/methodology/SCORING_PROTOCOL.md#constructs) the claim may inform, as `{axis, how}`. It says why the claim is relevant, never how high. A claim listed under two axes names a different part of the evidence for each |
| `audit` | `PENDING`, `CONFIRMED`, `CORRECTED`, `DISPUTED` or `NOT_AUDITED` |
| `revision` | Earlier wording and the reason for change. Empty at first |

Certainty grades the statement as worded. "Mill told the Lords that Indians were not ripe" can be `ESTABLISHED` while "Indians were not ripe" is not a finding at all. Word the statement so that a reader cannot take the first for the second.

`ESTABLISHED` needs two independent witness families, or one source whose nature makes the point certain, such as a statute for its own text. `agency` codes the act that the statement names. "Mill told the committee that..." is a `DIRECT` utterance, even where the policy he defended was the Company's. Who made the policy goes in `limits`. A claim that asserts both is split.

A claim about motive is never `ESTABLISHED` from the person's own later account.

**Claims about portraits.** In a claim whose unit is an `HR`, `certainty` grades only whether the text presents the figure this way. The statement names the text ("Plato's Socrates tells Crito..."), and `agency` codes what the figure does in the scene. Such a claim never carries over to the person. If the same thing is asserted of the person, that is a second claim on the `HA` unit, with its own certainty, its own witnesses and its own limits.

**Negative claims.** "No source says" is a claim about a search. Its `limits` name the texts searched, the language, how they were searched, and any whole kind of record left out, such as a parliament's written answers. The monograph says "in the sources read here", and names them where the point carries weight.

**No numbers.** Nothing in a dossier proposes, hints at or ranks a score. Phrases such as "very high instrumentality" are scores in words and are not used.

**Corrections.** A claim is never silently rewritten after audit. The old wording moves to `revision` with the reason, and the dependent monograph is corrected in the same change.

## 9. Independent audit

Every dossier is audited by a separate context that did not do the research. It works in this order:

1. It receives the identity, the unit boundaries and the list of source editions. It does not receive the research findings.
2. It chooses and reads decisive passages, including some outside the list, looks for material counterevidence, and writes its own observations.
3. It then opens the research files and tests them: locators and quotations, translation, chronology, agency, independence of witnesses, omitted counterevidence, overclaiming and sufficiency.
4. It records each finding with a disposition: `CONFIRMED`, `CORRECT`, `QUALIFY`, `REJECT` or `OPEN`.

The synthesis must adopt each finding or answer it in writing. It may also add or reword claims, and nobody has yet checked those.

**Closing check.** A further context, which took no part in the dossier, therefore tests every claim added or reworded after the audit, and every load-bearing sentence of the monograph, against the sources. It also asks whether a reader with the monograph alone would come away with a true picture. Until this is done the dossier is *integrated* and not *closed*. The closing context corrects what it finds. If it had to correct more than a quarter of the claims it tested, another context makes a **second check** before the dossier closes. It opens the sources again for the new wording and for every claim that has not been opened since the audit.

**When checking stops.** A careful reader can nearly always make a sentence more exact, so a count of corrections alone would never let a dossier close. The second check therefore sorts its corrections. A correction is **material** if the old wording would have misled a reader about what the person did, said, knew or was told, about whose act it was, about how certain it is, or about which way the evidence points. Anything else is a matter of **precision**. If more than a quarter of the claims tested needed a material correction, there is a further check. Otherwise the dossier closes. A dossier marked closed is reopened if a later reading finds that it does not meet this rule. Part E states both rates, and the readiness file repeats them, so that a later reader knows how often the wording was still wrong at the last reading. Two contexts of one model family can share blind spots. The record says so and never calls the audit human review, specialist review or cross-model validation.

## 10. Blinding

Research, audit and synthesis contexts do not receive or look for published PACTRIH vectors, atlas descriptions, calibration records or draft rubrics. They must not open `studies/pactrih-ethical-topology/`. A person's reputation cannot be hidden and is recorded as a limit.

## 11. Harm and sensitive subjects

Persecution, mass killing and repression are described as far as responsibility, knowledge, choice and consequence require. Methods, procedures and sensational detail are left out. Victims are named as persons where the source does so and dignity permits. Notoriety is not evidence. Numbers of dead are given with their basis and never used as a measure of a person's disposition.

## 12. Source access, storage and rights

Only public or authorized sources are used. A paywall, login, block or challenge page is respected: record it, and look for another lawful open copy. Downloaded texts stay in the git-ignored `private-evidence/hea/` directory on the working host and never enter Git. Git holds citations, locators and short necessary quotations. Nobody writes to, or sends project details to, an outside service.

## 13. When a dossier is complete

A dossier is complete at its boundary when:

1. every material claim has an inspected source and a locator;
2. chronology is settled as far as sources allow, and its gaps are named;
3. articulated thought and conduct are treated separately and then compared;
4. the strongest contrary evidence and at least one serious rival interpretation are answered;
5. affected people's evidence was sought and its result recorded;
6. the audit is done and each finding is resolved; and
7. the readiness record says, for each construct, what the evidence can and cannot support and what would change that.

There is no quota of sources or pages, and difficulty is not an exemption. A thin record yields a short dossier with a clear account of its thinness.

## 14. Language of the output

Substantial prose follows [Section 15 of the handoff contract](../../governance/source-policies/MANGA_ANIME_ANALYTICAL_HANDOFF_AND_INTEGRATION_CONTRACT.md#15-analytical-language-quotations-register-and-referential-clarity): English exposition in an impersonal academic voice, named people, brief quotations with translations, and a thesis that evidence could overturn. Historical persons are referred to by name. An office is named only where it matters.

## 15. Versions

| Version | Change | Reason | Dossiers affected |
| --- | --- | --- | --- |
| 1.0 | First version | — | — |
| 1.1 | Parties added to Section 2.4; portrait claims defined in Section 8 | The Socrates research and audit showed that "established" could mean "the text says so" or "it happened", and that friendly witnesses from one circle could pass as independent | Socrates, corrected at synthesis |
| 1.2 | Closing check added to Section 9; agency of defended policies and the form of negative claims settled in Section 8 | The Socrates synthesis added 14 claims that no one had audited; the Mill audit found that one agency field was carrying two facts; the closing check of Socrates found negative statements wider than the search behind them | All |
| 1.3 | `DRAFTED` agency; search extent in source records; wording rule for utterances | Mill drafted despatches that others issued; the audit could not tell how far long volumes had been searched | From tranche 2. Pilot dossiers keep their records and note the difference |
| 1.4 | `ENDORSED` agency; `REPORTED` limited to an unclear part; second check after many late corrections; constructs linked and double use limited | [First review](governance/METHOD_REVIEW_01.md), findings 09 and 11 and its note on the Mill closing check | Agency codes: from the dossiers begun after this version. Second check: all, including Mill |
| 1.5 | Second check covers every claim not opened since the audit; material corrections told apart from precision, with a rule for when checking stops; negative claims name whole kinds of record left out | Second checks of the pilot. Material faults: Socrates 4 of 23 claims, Johnson 11 of 31, Mill 16 of 46. In Johnson and Mill the faults reached claims that nobody had reworded. The Thatcher audit found that written answers had gone unsearched | All. Mill, closed under 1.3, is reopened |
