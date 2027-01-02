---
study_id: historical-ethical-agents
artifact_id: HEA-METHOD-RESEARCH
artifact_type: analytical_method
scope: SOURCE_CRITICAL_HISTORICAL_RESEARCH
generation: HEA-V1
version: "1.13"
status: active_provisional
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
do_not_use_as_literary_evidence: true
canonical_home: studies/historical-ethical-agents/HISTORICAL_RESEARCH_METHOD.md
---

# Historical research method

This method governs how the study reads sources about real people and what it may claim from them. It contains no scores and no scoring rule. Rating is governed by the separate [assessment protocol](HISTORICAL_ASSESSMENT_PROTOCOL.md), which is a draft and not in force until the owner adopts it. Each person has a *dossier* of six files: 01 source basis, 02 readings, 03 evidence ledger, 04 audit, 05 monograph, 06 readiness. The [synthesis architecture](HISTORICAL_SYNTHESIS_ARCHITECTURE.md) says what goes where.

**Governing principle.** A historical person is known only through records that somebody had reasons to make, keep and copy. Every claim therefore says what the record is and what it can establish.

**Who does the work.** Language models of one family do the research, the writing and every check. Each step is done in a separate session with a task of its own, and every session already knows the person's reputation. This method calls such a session a *context*. Where it speaks of a researcher, writer, reader, checker, auditor or reviewer, it means one too, and the *integrator* is the session that directs the study.

**The seven questions.** The evidence is sorted by the seven questions of PACTRIH, another study in this repository, which describes fictional characters and real people by *profiles* and shows these in an *atlas*. A question is also called an *axis* or a *construct*. P: persons who matter in themselves. A: others' consent, refusal and self-direction. C: norms, promises and duties kept at a cost. T: ends beyond self and circle. R: examining own fault and premises. I: people as means. H: inflicting or accepting serious harm.

## 1. Analysis units

Four units are kept apart. A fifth entry, the *address*, is only a place for claims about scattered texts. A dossier may hold several units. None is silently converted into another.

| Unit | Code | What it is about | Can it become an atlas profile? |
| --- | --- | --- | --- |
| Historical agent | `HA` | The conduct, decisions and attributable commitments of a real person over a stated period | Candidate, once the assessment protocol is adopted |
| Historical phase | `HP` | A historical agent restricted to one role or period | Candidate, under the phase test below |
| Articulated thought | `AT` | Claims, arguments and prescriptions in a bounded set of texts | No. A separate model would be needed |
| Historical representation | `HR` | A bounded textual portrayal of a person | No |
| Address | `AT` with the status `ADDRESS_ONLY` | Scattered or disputed texts that are not one body of thought | No. Nothing is judged from it |

Socrates is the plainest case. Plato's Socrates in the *Apology*, Xenophon's Socrates in the *Memorabilia* and Aristophanes' Socrates in the *Clouds* are three `HR` units. What can be recovered about the man tried in 399 BCE is an `HA` question, and it may have a much thinner answer than any of the three. A chronicle or legend that tells a connected story of the person gets an `HR` unit of its own. What it reports may also serve, as one witness, for claims on the `HA` unit. A witness too slight for a unit, such as a hostile remark in a rival's book, is named in a claim on the `HA` unit or on the portrait that it disputes.

**Principles are evidence, not conduct.** What a person argued is evidence of what they argued, and sometimes of what they valued. It is not evidence that they acted on it. The reverse also holds: missing evidence of conduct limits the `HA` unit and leaves the `AT` unit intact.

**Phase test.** Open an `HP` unit only when all three hold:

1. the period has its own dated evidence for conduct, not just a later summary;
2. the person's role, power or declared commitments differed in a way that changes which choices were open to them; and
3. merging the periods would hide a difference that bears on an ethical reading.

A phase is never opened to add rows or to isolate a person's best or worst years. The dossier says which phases were considered and rejected.

A difference in the record is not a difference in the choices. Years for which independent witnesses happen to survive are described in a sentence of the monograph, and they are not a phase. Where one unit joins positions of very different power, every sentence about conduct names the period that it belongs to.

**What an `AT` unit may hold.** It is one work, or one corpus that its author or its transmission holds together. What is left over from twenty years of writing of several kinds is not a body of thought. Like disputed chapters, letters and occasional pieces, it may be given an address. Where a claim about one work has a parallel in another work of the same author, `limits` names it as a parallel. Where one title has had two texts, such as a report in a magazine and the book made from it, the claim names the version.

**Writing that is an act.** An unsigned article for a movement, an order or a letter that gives somebody an instruction is conduct, and belongs to the `HA` unit. One inscription can hold both: its orders, gifts and reported acts belong to `HA`, its teaching to `AT` ([example](subjects/ashoka/01_SOURCE_BASIS.md#21-can-at-and-ha-be-kept-apart)). The readiness file says so where it also states a doctrine. Talk reported in a memoir, a letter or a diary belongs to the person, even where it states a doctrine, and it does not settle what a printed text means. A letter counts as something done to the person addressed only where an answer or a later event shows that it arrived. Otherwise it shows what its writer thought or admitted on that day. A collection of sayings that was handed down as a book, such as the *Analects*, is a text, and `limits` names the hearer where one is known.

**Background.** What lies outside every unit, such as an episode from before the period studied, is told in file 02 with its date. It gets no claim.

**Identifiers.** `hist:<person-slug>` names the person. `hist:<person-slug>@<unit-slug>` names a unit, for example `hist:lyndon-b-johnson@presidency-1963-1969`. IDs are recorded once in [the subject registry](registry/subjects.jsonl) and never reused, with a prefix of three letters for the person's sources and claims, such as `LBJ`.

## 2. Source criticism

### 2.1 What each source record states

Each source used in a dossier has an ID (`<PREFIX>-S01`) and records, where it can be established:

1. author, date, place, genre, intended audience and purpose;
2. how close the author was to the event, decision or speech, and how long afterwards it was written;
3. transmission: autograph, authenticated copy, edition, stenographic record, reconstructed speech, manuscript tradition, compilation, or later editing;
4. attribution disputes and editorial intervention;
5. interests: self-presentation, hostility, patronage, official function, legal exposure, piety, ideology;
6. the exact edition, translation and translator inspected, with a stable URL, DOI or bibliographic reference;
7. its class, access grade, witness family and party (below); and
8. how far it was searched: read whole, read in named parts, or searched for named words.

### 2.2 Source classes

| Class | Meaning |
| --- | --- |
| `P1` | The person's own text or act in a form close to its production: autograph, authenticated letter, promulgated order, inscription issued in the person's name, recording, critical edition of an undisputed work |
| `P2` | Contemporary record by a participant or official body: minutes, transcripts, court files, other inscriptions, dispatches |
| `P3` | Contemporary testimony by others: diaries, press, petitions, reports of affected people |
| `R1` | Retrospective testimony by a participant, including memoirs and later interviews |
| `R2` | Later tradition or compilation: disciples' collections, ancient biography, hagiography, chronicle |
| `SC` | Modern scholarship, including critical introductions and articles by research institutions that name their author or their sources |
| `RF` | Reference works, chronologies and catalogues. They serve for orientation. Beside other evidence they may show a date, an office, a place or who was present |

A `P1` source is not thereby truthful. A royal inscription is a primary source for what the king wanted read. A friend's memoir is `R1`, however soon after the death it was printed. A fact known only from a reference work supports no claim.

### 2.3 Access grades

| Grade | Meaning | May support a claim? |
| --- | --- | --- |
| `ORIGINAL` | The passage was read in its original language in an identified edition | Yes |
| `TRANSLATION` | The passage was read in an identified translation | Yes, limited where wording matters |
| `VIA` | The passage was read only as quoted in another identified work | Yes, naming the carrier, never as direct inspection |
| `ABSTRACT` | Only an abstract, preview or review of a work was read | Only for what that text itself says |
| `LEAD` | Known from bibliography or general knowledge; not opened | **No** |

`LEAD` entries are useful and must be labelled. General knowledge held by a model is a lead. It becomes evidence only when a source is opened. No page number, quotation or archival reference is supplied from memory.

Lines that a library's public search shows from a book that can only be borrowed are `VIA`. They give exact words without the page around them, so the lines before and after are searched for too, and `limits` says that the page was not seen. An editor's headnote or summary is the editor's, and what a witness said is cited from the text itself. A scan without a text layer can be read from its page images, and it counts as unobtainable only after that has been tried.

Nothing is inferred from what a `VIA` quotation leaves out.

### 2.4 Witness families

Later works often repeat one testimony. Sources that depend on the same account belong to one **witness family** and count once. Each dossier names its families and says which claims rest on one family only. Ten biographies citing one memoir are one witness. A ruler's own inscriptions are one witness too, in however many places they stand. A word that only one copy of six has is reported as that copy's.

The source basis counts how many claims rest on each source, and names every source that carries more than a tenth of them. The list of sources under a single claim hides such dependence.

**Witnesses who share a side.** Plato and Xenophon count as two families, although Xenophon probably knew Plato's works. Both were devoted to Socrates, so they are one **party**. The source basis names parties as well as families. A claim supported by one party alone is at most `WELL_SUPPORTED`, however many of its members say it. This limit is called the *cap*.

Side is judged for the point at issue. Two officials of one regime are one party where both gain by the same story. A diary that one of them kept at the time and a defence that the other made at a trial serve opposite interests, and they are two. Two exceptions apply to a person's own words. **An admission** is not one party's evidence where the person concedes the point to their own cost. Cost is judged by the standards of those who received the report or, for a private record, of those whom the act concerned. If an emperor rewards stratagems, a commander who reports to him that his offer of terms was a pretence concedes nothing. Repentance can serve a ruler in a proclamation, and a confession can serve a prisoner. In these three cases the cap stays. **A report of one's own order** proves the order where it was made in the course of command, to people who could check it. It does not prove the cause, the need or the result that it gives. A later account of an order that does its author credit stays one party's evidence. Within one party, `limits` says who saw the thing and who only heard of it.

The cap applies to each claim. Where many records of one party come from different people on different days and agree with events that outsiders attest, the monograph may say in words that the pattern is firmer than any single claim. The grades stay as they are.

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

**Borrowed words.** A private note may be copied or summarized from somebody else's book or speech. Before a note is read as the person's own view, look for its source. A copied note shows what the person read and thought worth keeping. It shows their own view only where they changed it, added to it or later acted on it.

**Conflicting statements.** Where one person gives two accounts of the same matter, the ledger records both, each with its date and audience. Neither is preferred because it is later, more private or more damaging. The claim says which account other evidence supports, or that nothing found decides between them. An act that its author tells twice, in different works, is cited from both, because the motive and the author's own part often differ.

## 3. Attribution of conduct

For each consequential decision, file 02 records five things: agency, knowledge, alternatives, constraint and opportunity, and cost. The ledger has a field for agency alone. The paragraphs from "Wishes" to "Duress and danger" are special cases of agency.

**Agency.** One of `DIRECT` (did it), `ORDERED`, `APPROVED`, `DELEGATED` (set the end and left the means), `TOLERATED` (knew, could have acted, did not), `DRAFTED` (wrote what another authority decided and issued), `ENDORSED` (praised or defended what others did, without power over the outcome), `OPPOSED` (blamed or argued against what others did, again without that power), `INFORMED` (was told of something or had it put before them, where that is the whole content of the claim), `INSTITUTIONAL` (done by a body the person led, with no located personal act), `REPORTED` (a witness names the person and does not show what their part was).

The code says what the person's part was. How well that is confirmed belongs in `certainty`. If a single witness says that someone ordered an execution, the code is `ORDERED` and the certainty is low. An ancient person is otherwise marked down twice for one weakness. `APPROVED` needs power over the outcome. Without it, approval shows an attitude and is `ENDORSED`.

**Wishes.** A ruler whose wishes are treated as orders may never need to give one. A wish is `DELEGATED` if the sources show both the wish and that others took it as direction. One source may show both, and `certainty` then says how weak that is. If only the second is shown, the code is `REPORTED`, and `limits` states what is missing.

**Acts of a body.** An announcement on state radio, or a decision of a council that the person led, takes the code of the person's own part where it gives their words or records what they did. Otherwise it is `INSTITUTIONAL`. Where such an act could hardly have happened without the person's consent, the code does not change: `limits` gives the ground for inferring consent, and the monograph calls it an inference. Where several leaders approved together, the code is `APPROVED`, and `limits` names the others and says whether the person's weight among them is known.

**Acts without a fitting code.** The list has no code for someone who carries out an order, signs together with others under threat, or speaks words written by someone else. An act done on another's order is `DIRECT`, and so is speaking words that someone else wrote. A signature given with others under threat, by someone without power over the outcome, is `ENDORSED`. In each case `limits` says who decided.

**Order and effect.** A certain order proves that it was given. It does not prove that anyone obeyed. What followed is a claim of its own, or `limits` says that nothing found shows it. A pardon or an amnesty is coded as the act that it is. It shows what the person was willing to leave unpunished, and does not show that they had ordered the deed or known of it beforehand. "The promise was kept" and "nothing was printed" are statements about effects, and they need evidence of their own.

**An order for a lesser thing.** Where an order to arrest, remove or bring back a person ended in death, the order is one claim and the death another. `limits` says how earlier orders of the kind had ended and whether the person who gave this one knew it.

**Persuasion.** Someone without command may still move others to act. The urging is `DIRECT`, and that the others then did it is a second claim about an effect.

**Joint acts.** Two rulers may issue one text, and an office may word it. The statement names the colleague. `limits` says what is known of the person's own share and of who worded the text. A reason given in such a text is the government's, and it is not used as a private motive.

**Inherited rules.** A ruling is compared with the rule in force before it. The dossier says whether it was new, confirmed older law, carried it further or departed from it, and names the texts in which older law was looked for. An inherited rule that the person left alone is not conduct by itself. It is `TOLERATED` only where a source shows that the rule was disputed or put to the person, who could have changed it. It is `APPROVED` where the person confirmed it.

**Duress and danger.** A signature given under threat, or silence kept in personal danger, keeps its ordinary code. `limits` names the pressure and who reports it. The readiness file does not treat an act that yields as a free choice if death, injury or lasting loss of liberty threatened the person or their family. Loss of office, standing or property is a cost and leaves the choice free. An act that defies the pressure is a free act, and `limits` says what it risked. Acts from years of failing powers are treated like acts that yield, and `limits` names the witness for the decline.

**Knowledge.** What the person demonstrably knew at the time, and how that is known. For someone in office, what they were told is often better recorded than what they ordered, so it is looked for in its own right. Hindsight goes in a separate sentence.

**Alternatives.** The options that contemporaries, preferably named ones, treated as open. An alternative that nobody then proposed may be noted as the analyst's, and carries less weight.

**Constraint and opportunity.** What limited the choice, and what the person's office made possible. A monarch and a private tutor face different tests. Greater power produces more evidence about some questions. It is not itself a finding.

**Cost.** What keeping or breaking the commitment cost the person, and what it cost others.

Keep these questions separate: whether the person was sincere, whether the policy worked, and what the conduct shows about ethical orientation. A failed policy is not evidence of indifference, and a successful one is not evidence of care. Benefits are attributed with the same care as harm: the record has to show the person's own part in either.

## 4. Whose evidence survives

Records favour rulers, authors and literate men. Each dossier looks for evidence from people subject to the person's decisions and says what was found, what was sought and not found, and what no longer exists or was never made. Examples are petitions, trial records, testimony to commissions, opposition press, letters from relatives and household evidence. It names the groups that were looked for. Official and diplomatic files record the deaths of well-known people, so other victims have to be sought by place, trade and community in other kinds of record.

**Silence rule.** The absence of a recorded protest, regret or alternative is evidence only when the record would very probably have preserved it. Otherwise it is recorded as untested.

**Dense records.** Many documents on one quarrel or one year show that it was well recorded. They do not show how much it weighed in the life, and the number of claims on a trait is no measure of the trait.

## 5. Language and translation

1. Read decisive passages in the original wherever a text is openly available. Identify the edition.
2. Give the original wording briefly, followed by an English rendering in parentheses. Name the translator, or mark the rendering as the study's own.
3. Where a term carries the argument, such as *ren* 仁, *dhaṃma*, *ʿaṣabiyya*, *virtù* or *Achtung*, explain the choice of rendering, give a credible rival, and say whether the claim survives it.
4. A model's reading of an original text is an analyst's reading. It is not verified philology. Say so in the source basis, and check decisive passages against a published translation or commentary.
5. Keep three things apart: what the words mean, how they are idiomatically rendered, and what they did in their setting.

**Texts known mainly in translation.** For every sentence that carries weight, at least two independent translations are compared, with the original where it can be read. The dossier names the place where they part and does not take one of them for the text. Where only one translation is open, the dossier says that it is the only one read. A sentence in the original on which an argument turns is compared with a second edition, an older one if possible: two modern prints of one passage of the *Muqaddima* had lost a "not".

**Dates in another calendar.** A converted date is marked as converted, and the source basis says how it was calculated. Where two sources give one paper different dates, both are reported, with what each would mean.

## 6. Context without excuse or anachronism

Context explains what concepts, information and choices were available. It does not settle an ethical question by declaring conduct normal for its time. Two checks apply:

- **Against excuse:** did any contemporary, including those affected, object, refuse or act otherwise? If so, the alternative was thinkable.
- **Against anachronism:** is the analysis using a modern term as if the person had it? Mark it as the analyst's term, and describe the conduct in words the person's contemporaries would have recognized.

## 7. Scholarship

Use specialist scholarship for textual status, chronology and consequential interpretation. Where credible scholars disagree on something that matters, give each side its best evidence and say what would decide it. Agreement among scholars who share one witness family is not independent confirmation. Quotation sites, the snippets of web search engines and encyclopedic web pages for which nobody answers are never evidence. What a museum, an archive or a research institute states on its own pages may stand beside other evidence, under its name. A scholarly reference work with a named author, such as the *Stanford Encyclopedia of Philosophy*, is `SC` for its author's interpretation and `RF` for everything else.

A work is opened before it is cited for a silence, a change of view or the position of a school. Where it is closed, the position is given in the words of a named reporter, and the dossier says so. A rival reading known only through its critics is weaker evidence of what the rival holds. A report of several scholars' opinions keeps the strength of each: "inauthentic or mostly inauthentic" is not "rejects".

## 8. Claims

A claim on which the monograph or a grade of evidence rests gets a stable ID in the evidence ledger. The ledger is JSON Lines. Each line has these fields:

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
| `bears_on` | Which of the seven questions, P to H, the claim may inform, as `{axis, how}`. It says why the claim is relevant, never how high. A claim listed under two axes names a different part of the evidence for each |
| `audit` | `PENDING` (before the audit), `CONFIRMED`, `CORRECTED`, `DISPUTED` (informed readers still differ) or `NOT_AUDITED` (opened by its writer alone, because it was added since or the audit left it out; marked with a dagger in the monograph) |
| `revision` | Earlier wording and the reason for change. Empty at first |

Certainty grades the statement as worded. `WELL_SUPPORTED`: good evidence that falls short of `ESTABLISHED`, with nothing serious against it. `CONTESTED`: serious witnesses or scholars contradict it. `WEAK`: slight evidence. `UNRESOLVED`: the evidence read does not decide. "Mill told the Lords that Indians were not ripe" can be `ESTABLISHED` while "Indians were not ripe" is not a finding at all. Word the statement so that a reader cannot take the first for the second.

`ESTABLISHED` needs two witness families from different parties, or one source whose nature makes the point certain, such as a statute for its own text or an order for the fact that it was given, or an admission or a report of one's own order that meets Section 2.4. `agency` codes the act that the statement names. "Mill told the committee that..." is a `DIRECT` utterance, even where the policy that he defended was the East India Company's. Who made the policy goes in `limits`. A claim that asserts both is split. So is a claim that joins a rule and its exception.

A claim about motive is never `ESTABLISHED` from the person's own later account.

**Two kinds of `WEAK`.** `WEAK` means that the evidence is slight. One early or close witness whom nobody contradicts is one case. A late story, or one that better evidence contradicts, is another. `limits` says which it is, and so does the monograph.

**Disputed meaning.** Where serious readers differ about what a passage means and the claim depends on the choice, the statement names the reading that it follows, `contrary` gives the strongest rival, and `certainty` is at most `CONTESTED`. A claim that holds on every serious reading says so and keeps its grade. A claim that only repeats an ambiguous line names its possible senses in `limits`. A rival reading may turn the evidence round and not merely weaken it. `limits` then says what the passage would show if the rival were right.

**Claims about portraits.** In a claim whose unit is an `HR`, `certainty` grades only whether the text presents the figure this way. The statement names the text ("Plato's Socrates tells Crito..."), and `rung` and `agency` code what the figure does in the scene. Such a claim never carries over to the person. If the same thing is asserted of the person, that is a second claim on the `HA` unit, with its own certainty, its own witnesses and its own limits. Wherever such a grade is quoted, in prose or in a table, its object is named: "established for the *Analects*", never "established" alone.

**Claims about texts.** In a claim whose unit is an `AT`, `certainty` grades only whether the text says or argues this. Who wrote the text is a separate question, and it gets a claim of its own. The source basis sorts the texts of the unit into undisputed, disputed and generally rejected ones, and says where a text survives only in notes taken by hearers or in papers that the author did not publish. A claim that rests on anything but an undisputed text says so in `limits`, and the monograph says so in the sentence.

In such a claim `ESTABLISHED` is nearly automatic, because the text is there to be read. A ledger in which most claims carry that grade may still rest on one doubt, such as who wrote a group of inscriptions. The readiness file says how many claims depend on each doubt of that kind.

**Who is speaking inside a text.** Words given to a character in a story, to an objector or to a quoted authority belong to that speaker, whom the statement names. They become the author's own view only where the text adopts them. Where it cannot be settled who speaks, the statement says so, and no reading of the author rests on that passage alone.

**Later use.** What later people made of a text is told in file 02 and in the monograph. It is not a claim about the author. If a claim is needed, its unit is the text that was used, its agency is `NA`, and the statement names the later reader.

**Negative claims.** "No source says" is a claim about a search. Its `limits` name the texts searched, the language, how they were searched, and any whole kind of record left out, such as a parliament's written answers. The monograph says "in the sources read here", and names them where the point carries weight. The words searched are given, with their inflected forms, and a text damaged by machine reading is searched for damaged forms too. A phrase can run over a line or page break, so the search is repeated with the breaks taken out.

A thesis may rest on an absence only after a last search made when the monograph is written. The dossier names each kind of record that was open and each known kind that was not.

**Quotation and paraphrase.** A quotation is taken from a sentence that was read to its end, together with its neighbours. Where a source gives several reasons, the claim gives them all or says that it selects. A paraphrase is tested for words harsher than the source and for words milder than it.

**No numbers.** Nothing in a dossier proposes, hints at or ranks a score. Phrases such as "very high instrumentality" are scores in words and are not used.

**Corrections.** A claim is never silently rewritten after audit. The old wording moves to `revision` with the reason, and every sentence of files 02, 05 and 06 that rests on the claim is corrected in the same change.

**Claims taken out.** A claim that leaves the ledger keeps its ID, which is not used again. File 04 lists it under the heading "Claims taken out of the ledger", with its old statement and the reason.

## 9. Independent audit

The checks follow one another, each by a fresh context: the audit; the writing of files 05 and 06, with an answer to every finding; the closing check; a second check, and more until little is left that only its writer has read; the reading of file 06; the reading of the monograph; and its editorial check ([Section 14](#14-language-of-the-output)). Then the dossier is closed.

The audit is made by a separate context that did not do the research. It works in this order:

1. It receives the identity, the unit boundaries and the list of source editions. It does not receive the research findings.
2. It chooses and reads decisive passages, including some outside the list, looks for material counterevidence, and writes its own observations.
3. It then opens the research files and tests them at the sources, every decisive claim and at least three in five of all: locators and quotations, translation, chronology, agency, independence of witnesses, omitted counterevidence, overclaiming and sufficiency.
4. It records each finding with a disposition: `CONFIRMED`, `CORRECT`, `QUALIFY`, `REJECT` or `OPEN`.

The context that writes the monograph and the readiness file (the *synthesis*) adopts each finding or answers it in file 04. Nobody has yet checked the claims that it adds or rewords.

**Closing check.** A further context, which took no part in the dossier, therefore opens every claim at its source, and with it every load-bearing sentence of the monograph. It also asks whether a reader with the monograph alone would come away with a true picture. It corrects what it finds. Until the rule below is met the dossier is *integrated* and not *closed*.

**When checking stops.** A check that corrects a sentence writes a new one, and nobody else has read it. In this study 370 of 892 repaired claims had to be changed again by the next reader, some of them for older faults ([tests of the checks](governance/TESTS_OF_THE_CHECKS.md#3-do-repairs-hold)). A check that reports few serious faults is therefore no reason to stop. Checking stops when little is left that only its writer has read:

1. After the closing check a fresh reader opens the sources for every claim and sentence that the closing check changed, and for every claim that it confirmed. This is the **second check**. Another reader then judges at the same sources which of the faults found would have misled. The method first asked for a sample of twenty confirmed claims only, and that was too little. A sample can pass by chance: if a quarter of the confirmed claims misled, it would do so about one time in eleven. It can also pass because its reader judges too mildly. For Wang Yangming the first reader of the sample found no claim that would mislead, and the second found three. In four dossiers 136 confirmed claims were left over, and most of these had not been opened since the closing check. They were then opened, and 38 of them would have misled.
2. Each further check is made by another fresh reader and covers what the check before it changed, with the sentences that rest on it. Where only a few claims are left, the integrator may be that reader, if it wrote none of the wording. Its part of file 04 says so.
3. The dossier can close when no more than one claim in ten carries wording that only its writer has read, and when file 06 and the monograph have had their own readings (below and [Section 14](#14-language-of-the-output)).

One in ten is a convention. It marks the point at which another reader is worth the cost, and it does not measure quality. A claim carries such wording if the last check changed its statement, its limits, its evidence, or a sentence that rests on it. File 04 lists the claims that are left, under the heading "Wording that only its writer has read", and later parts say which of them have been read since. The readiness file gives their number, and no later judgment may rest on one of them alone. A dossier marked closed is reopened if a later reading finds that it does not meet this rule.

**Small repairs.** From the second check on a sentence is changed only if it is false or would mislead. The repair is the smallest that makes it true: a cut, the source's own word in place of the wrong one, or the missing half in the source's words. Every other repair opens the question again.

**The readiness file is read whole.** The checks follow the claims that they test, but a later judge reads the readiness file first. Before the dossier is closed, a fresh reader compares every sentence of file 06 with the entries that it cites, and names the claims that the file leaves out and should not. A second fresh reader judges each proposed change at the ledger, and at the source where in doubt, and accepts, rewords or rejects it. New words may not say more than the ledger or tip the balance the other way, and a change that only adds length is rejected. What the second reader words anew is read by the integrator before it is entered, and in this study it was therefore not counted as wording that only its writer has read. The reading of the monographs showed later that this is too little (below). File 04 lists what would have misled a reader.

In the files of all 23 people this reading found 291 passages that would have misled a reader, although each dossier had passed at least two checks. Most of them lacked something that the ledger has: the only witness, a condition, a date, or the half of an entry that points the other way.

**The monograph is read whole.** The checks follow the claims that they test, and a monograph can say more or less than its ledger. Before the dossier is closed, fresh readers therefore compare every sentence of file 05 with the entries that it cites and with the source around each quotation. They ask five questions:

1. Does the sentence say what the entry says, no more and no less, and is it clear whose word it is?
2. Does the source go on? The next sentence or page may limit the quoted words, turn them or add a reason.
3. Is a list of reasons, victims, exceptions or steps complete, and if not, is it told as open?
4. Is each negative and each "only" borne out by everything that was read?
5. Do two sentences side by side suggest a link that no source makes?

Another fresh reader judges each proposed change at the source, as for file 06. What that reader words anew is new wording like any other, and a further reader compares it with the source. In this study the rule was made late, after a random test had failed (below). All 23 monographs were read in this way after their dossiers had been closed. The readers proposed 2,287 changes and 2,501 were entered. By the judges' decision 1,839 of them mended wording that would have misled. The judges had worded 1,133 lines themselves. At first only the integrator read these, beside the judges' reasons and not beside the sources. Those on Hitler it left to two other readers, because it had been told his inherited scores. When further readers opened the sources, 248 of the lines needed other words, and 86 of these would have misled.

**What is counted.** In its part of file 04 each check says how many claims it opened and how many it corrected, separately for claims that the check before it had changed (*repaired*) and for all others (*older*). One pooled rate would hide bad repairs. A claim counts as corrected if its ledger entry, or a sentence of the monograph that rests on it, had to change. A wrong sentence of the monograph or of the readiness file that rests on no claim counts as one claim. The rates describe the claims tested, which are the doubtful ones. They are no estimate for the whole dossier.

**How serious the faults were.** The checker lists each correction with the old wording, the new wording and what the source shows. A context that made none of the corrections sorts the list. A correction is **material** if the old wording would have misled a reader about what the person did, said, knew or was told, about whose act it was, about how certain it is, or about which way the evidence points. Anything else is a matter of **precision**. The sorting tells a later reader how serious the faults were. It does not decide whether a dossier closes.

A [test](governance/TESTS_OF_THE_CHECKS.md#1-are-checkers-fair-to-their-own-corrections) suggests that checkers judge their own corrections too mildly. The shares of material faults printed in the audit files are therefore probably too low.

Two contexts of one model family can share blind spots. The record says so and never calls the audit human review, specialist review or cross-model validation.

**A check hardly lengthens the dossier.** What a check adds is new wording that nobody has tested. A check therefore narrows a statement to what the source shows, or drops what cannot be shown. It adds a fact only where the narrower sentence would still mislead, and a claim only when it splits an old one. It opens no new themes. The monograph may grow by about two words in a hundred. Anything beyond that is paid for by taking out something that the argument does not need, and never a hard case, evidence on either side or a named witness. Evidence that was noticed and not used is listed in the audit part.

**Which way faults lean.** An audit says whether its findings point one way. Six first audits found a lean, each time in favour of the person described. The later checks of single dossiers found faults on both sides and no common lean. The reading of the whole monographs showed one. Two readers sorted the 885 passages that would have misled, and by both, 341 had made the person look better and 217 worse ([tests of the checks](governance/TESTS_OF_THE_CHECKS.md)). Repairs are made whichever way they point.

**Where checks look first.** A machine comparison finds a wrong quotation and misses a wrong paraphrase, so paraphrases are read against the source first. Claims added at synthesis come next, because they have proved the least reliable. Each sentence of the monograph is compared with the certainty and the limits of the entry that it cites. A sentence that tells as fact what the ledger calls one late memory, an inference or a disputed report is easily missed. A statement that something is not recorded is compared first with the sources that its own entry names: in the second random sample (below) three of the eleven faults that misled were of this kind. After heavy cutting, the monograph is compared section by section with its earlier version, to see that nothing needed was lost. A table that carries the argument is tested row by row, and a wrong row counts against the claim that it cites.

**A random sample at the end.** The checks of single dossiers cannot say how many faults are left, because they choose the doubtful claims and because their readers tend to be mild. When all dossiers of a tranche are closed, a program therefore draws three claims and one sentence from each. Nobody can choose the seed. The classes and the limit are written down before the draw: no more than one claim in ten may mislead. Two readers open each claim at its sources and do not know of each other's verdicts. Every item in which either noted a fault goes to a third reader, who sees both notes side by side and asks what the old words made a reader believe, and words the repairs. Another reader judges the repairs at the sources and classes the old words once more, without being told the third reader's class. The highest rate decides, and it is published whatever it is. If more claims mislead than the limit allows, the kinds of fault are looked for in every dossier, and a new sample is drawn. If that fails too, the owner decides whether another round is worth its cost.

In this study the first sample failed: 14 of 69 claims would have misled. The second was drawn after every monograph had been read whole, and it failed narrowly, with 8 of 69 ([tests of the checks](governance/TESTS_OF_THE_CHECKS.md#5-how-many-faults-are-left)). The owner decided against a third round for now: the claims on a person are tested before they are used ([D12](governance/OWNER_DECISIONS.md#d12-a-further-round-of-checks)). When this was first done, 40 of 123 claims on Adolf Hitler would have misled, and 4 of 74 on Ashoka. So a rate for all dossiers says little about a single one ([Section 6 of the tests](governance/TESTS_OF_THE_CHECKS.md#6-what-did-the-test-before-use-find)).

**Before a claim is used.** As long as no sample has passed, a claim serves no later judgment, in words or in numbers, until two readers have opened it at its sources without knowing what the other found, and a third has compared their notes there. What the third words anew is read by one more, and what that reader words by another.

**Repairs to a closed dossier.** If a closed dossier has to be changed, for example because a source must be given up, the changed claims have again been read by their writer alone, and the same rule applies to them.

**Testing the checkers.** Once for each *tranche*, a group of dossiers researched together, faults are planted in a private copy of a closed dossier. Two checkers read it without seeing each other's lists, and the record says how many faults each found. So far this has been done once, with 30 claims of Lincoln's dossier. Where the owner can provide one, a specialist or a model of another family reads twenty central claims of the tranche.

In that [one test](governance/TESTS_OF_THE_CHECKS.md#2-what-does-one-careful-reader-miss) two readers found the same seven of eight planted faults, and few of the small faults that were there already. A closed dossier can still hold faults that mislead, as the random samples above showed.

## 10. Blinding

Research, audit and synthesis contexts do not receive or look for published PACTRIH numbers (*vectors*), atlas descriptions, calibration records or draft rubrics. They must not open `studies/pactrih-ethical-topology/`. A person's reputation cannot be hidden and is recorded as a limit.

**Later use.** The dossiers and everything derived from them are one witness family. A later model may have been trained on them, so its agreement with a dossier confirms nothing by itself ([handoff](CROSS_MODEL_HANDOFF.md)).

## 11. Harm and sensitive subjects

Persecution, mass killing and repression are described as far as responsibility, knowledge, choice and consequence require. Methods, procedures and sensational detail are left out. Victims are named as persons where the source does so and dignity permits. Notoriety is not evidence. Numbers of dead are given with their basis and never used as a measure of a person's disposition.

## 12. Source access, storage and rights

Only public or authorized sources are used. A paywall, login, block or challenge page is respected: record it, and look for another open copy. Downloaded texts stay in the git-ignored `private-evidence/hea/` directory on the working host and never enter Git. Git holds citations, locators and short necessary quotations. Nobody writes to, or sends project details to, an outside service.

**Works in copyright.** Any copy that is open to everyone may support a claim, as long as the claim cites the work. This includes a book that a private person has put on a public archive or a website. The owner decided so on 2 January 2027 ([D10](governance/OWNER_DECISIONS.md#d10-works-in-copyright)). The entry cites the work itself, by author, title, edition and page. Where the copy is a private upload, the source basis says so and names the site. For a book it gives no link, because the study does not send readers to whole books copied without leave. Shadow libraries, which exist to share books without leave, are not used. A copy from a library, a publisher or the holder of the rights comes first where one is open. A private scan can be incomplete or wrongly described, so its title page, edition and page numbers are checked before it is used. No scan and no long passage of a work in copyright enters Git. This is a working rule and not legal advice.

An article is cited from the newspaper, magazine or journal that printed it where its copy is open. Where it is not, a public copy on another site may be cited, and its entry says that it is a copy and who keeps the site. Speeches, laws, state papers and court records may be read in any copy, and the citation names the body that issued them. A thesis that asks for its author's consent before quotation is paraphrased, and only the documents that it prints are quoted.

**Evidence given up under the older rule.** Until 2 January 2027 a book in copyright on a private upload supported no claim. For that reason claims on Nasser, Castro, Deng and Thatcher were moved to other sources, narrowed or taken out, and findings of the audit on Amin were left unused. File 04 of each dossier says which. Claims on Hitler and Ibn Khaldun were moved to other sources for the same reason, and none was lost. The evidence that was given up may now return. It is first read again at its page, and a reader who did not write the change then tests it. Until a dossier says that this has been done, it stands without that evidence, and what it says about "lawful" copies and copies "given up" describes the older rule. File 04 and the field `revision` may quote briefly from such copies.

## 13. When a dossier is ready for the closing check

A dossier is *integrated* when:

1. every claim has an inspected source and a locator;
2. chronology is settled as far as sources allow, and its gaps are named;
3. articulated thought and conduct are treated separately and then compared;
4. the strongest contrary evidence and at least one serious rival interpretation are answered;
5. affected people's evidence was sought and its result recorded;
6. the audit is done and each finding is resolved; and
7. the readiness file says, for each of the seven questions, what the evidence can and cannot support and what would change that.

There is no quota of sources or pages, and difficulty is not an exemption. A thin record yields a short dossier with a clear account of its thinness.

**Grades of evidence.** For each unit and each question the readiness file gives one of three grades.

| Grade | Meaning |
| --- | --- |
| `EVIDENCE_SUFFICIENT` | There are dated acts, real room to act otherwise, and witnesses from more than one party or documents that are themselves the act. The evidence may still point in two directions |
| `EVIDENCE_LIMITED` | The evidence bears on the question, and a stated limit narrows what it could support |
| `EVIDENCE_MISSING` | The record cannot answer the question. This says something about the record and nothing about the person |

For a text or a portrait, the grade says how clearly the text speaks to the question. A line above every table says that the grades describe the evidence and not the person. Files written before version 1.10 call these grades SUPPORTED, SUPPORTED_WITH_LIMITS and NOT_SUPPORTED.

## 14. Language of the output

Substantial prose follows [Section 15 of the handoff contract](../../governance/source-policies/MANGA_ANIME_ANALYTICAL_HANDOFF_AND_INTEGRATION_CONTRACT.md#15-analytical-language-quotations-register-and-referential-clarity): English exposition in an impersonal academic voice, named people, brief quotations with translations, and a thesis that evidence could overturn. Historical persons are referred to by name. An office is named only where it matters.

**Names.** The English form of each subject's name is compared with the name list of a national library. The [record of names](governance/NAMES.md) gives the result, and a new person is added to it.

**Editorial check.** Before a dossier is closed, a context that did not write the monograph reads it whole. It lists what a reader could not understand: who acts, what is claimed, and on what it rests. A second context judges each proposed change, and new wording is read before it is entered, as with file 06 (Section 9).

## 15. Versions

The reasons stand in the [first](governance/METHOD_REVIEW_01.md) and [second review](governance/METHOD_REVIEW_02.md), the [judgment on the answer to the second](governance/METHOD_REVIEW_02_RESPONSE.md#4-judgment-by-a-separate-context) and the audits.

| Version | New in it | Dossiers affected |
| --- | --- | --- |
| 1.0 | First version | — |
| 1.1 | Parties; claims about portraits | Socrates, corrected at synthesis |
| 1.2 | Closing check; agency of defended policies; negative claims | All |
| 1.3 | `DRAFTED`; extent of searches; wording of utterances | From tranche 2. Pilot dossiers keep their records |
| 1.4 | `ENDORSED`; `REPORTED` only for an unclear part; second check; limits on double use | Agency codes: dossiers begun after this version. Second check: all |
| 1.5 | Wider second check; material faults told apart from precision; a rule for when checking stops; whole kinds of record left out | All. Mill, closed under 1.3, was reopened |
| 1.6 | Scope of further checks; sides judged for the point at issue; wishes taken as orders; object of a portrait grade; articles by research institutions; copied notes; conflicting statements | All |
| 1.7 | A check cuts before it adds; a sample may stand for claims not opened since the audit | All not yet closed. Socrates stands |
| 1.8 | Claims about texts: what `certainty` grades, authorship, who is speaking | From Han Fei on |
| 1.9 | `OPPOSED` and `INFORMED`; acts of a body; order and effect; pardons; benefits; many records of one party; two kinds of `WEAK`; disputed meanings; later use | All not yet closed, from their next stage on. Codes already given stay valid |
| 1.10 | *Units:* addresses, limits of text units and phases, background, collections of sayings. *Sources:* two translations, closed works, opinions of scholars, admissions and reports of one's own orders, copies that support no claim. *Conduct:* joint acts, inherited rules, persuasion, duress, orders that ended in death. *Claims:* quotations read whole, paraphrases, claims taken out, searches across page breaks. *Checks:* rule for closing, small repairs, reading of file 06, separate rates, sorting by another context, every confirmed claim opened again, reading of the whole monograph, random sample at the end, planted faults. *Language:* names and editorial check | Rules on units, sources, conduct and claims: dossiers open at the time. Rule for closing: all 23, except that another reader judged the faults found in confirmed claims for four of them only (Wang Yangming, Deng, Ashoka, Nietzsche). Reading of file 06 and editorial check: all 23, most of them after they had been closed. Reading of the monograph: all 23, after they had been closed |
| 1.11 | In a random sample the class given by whoever judges the repairs counts too; what follows when a second sample fails; statements that something is not recorded compared first with the sources that their entry names; claims tested before they are used | None is opened again for it. The last rule applies when a dossier is used |
| 1.12 | A work in copyright may be read in any copy that is open to everyone, private uploads included, as long as the claim cites it | Nasser, Castro, Deng, Thatcher and Amin, which had lost evidence under the older rule |
| 1.13 | Before a claim is used, the words of the fourth reader are read once more | None is opened again for it |
