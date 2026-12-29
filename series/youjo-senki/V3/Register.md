---
series: YOUJO_SENKI
artifact_type: longitudinal_register
scope: "Accepted volume partitions and revision history"
generation: YS_V3
version: "1.0"
source_boundary: "Japanese light novels V01–V14, locked EPUB witnesses"
status: active_provisional
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Reading and evidence register

Read the [series map](../CURRENT_STATE_AND_CORPUS_MAP.md) first. The [witness register](Witnesses.md) and [member index](Members.tsv) set the denominator. This register links accepted volume partitions. It supplies the initial state for all seven responsibilities in the [architecture](Architecture.md). Old V2 and CMR interpretations enter as comparison targets only. At initialization there is no carried narrative, provisional character inference, directed tie, decision, system rule or prediction outcome. The only starting question is what each actor can see and choose at the first disclosure.

## Accepted sequence

| Unit | Reading | Evidence | Decisions | Claims | Coverage and review | Legacy audit |
| --- | --- | --- | --- | --- | --- | --- |
<!-- append-unit -->

## Ledger contract

All TSVs have one header, UTF-8 and literal tabs. Each row inherits the volume and the Japanese witness from its partition. The durable key for a local row is its directory plus its ID. Cite E01 in V01 as V01/E01 outside that directory. A route such as `11.52-55,11.80` means inclusive, one-based CMR-0 member and paragraph ranges in that volume. Use `I09` for a directly inspected image in order of first reference. Supply the member in the surrounding text or image record. Disjoint citations are separate occurrences. Shared citations never count as independent support by themselves. Reuse the earliest ID for the same person or continuing claim. Never recycle a withdrawn identifier.

* **Coverage.tsv** — `spine  class  blocks  focus  principal  specialist  critic  legacy`. One row for every spine position. Enter actual inclusive ranges within the member, `all` for the full nonzero range and a dash for no blocks inspected. Keep images separate in the transaction. Mark mixed sections explicitly. Record narrated focus and role for each textual section, including exclusions.
* **Names.tsv** — `id  form  reading  display  status  route  identity`. Use the attested script, evidence of reading or unknown, an established project label or identified transliteration, and the role or alias at disclosure. Only a separate witness can certify an official Latin spelling. Record additions and changes. Stable IDs identify people, not titles. Earlier ambiguity survives a later join.
* **Evidence.tsv** — `id  route  type  confidence  facets  actors  proposition  limit  claim`. One occurrence or tightly related contrast per row. Give the time or disclosure cue and individual access, including the speaker, thinker, recipient, public audience or later observer as relevant. Directed edges use `A>B` and never imply a reverse edge. Use the ID from Names or a specific anonymized role when unidentified. Multiple facets or claim IDs use commas. Retain contextual conditions, negative opportunities, contrary evidence, speech acts and the narrowest supported conclusion. An explicit no-change decision belongs in the transaction.
* **Decisions.tsv** — `id  evidence  level  authority  purpose  options  order  action  report  effect  rival`. Join to E rows. Differentiate tactical, operational, strategic and political consequences. Record the actor's information, incentives, constraints and learning. Unobserved stages remain unknown. Record later attribution separately at its disclosure.
* **Claims.tsv** — `id  transition  prior  proposition  support  challenge  test`. Link E rows and each rival or actual adverse occurrence. Use `NEW` for initial registration, then PRESERVE, STRENGTHEN, REVISE, DOWNGRADE, REJECT or OPEN. The prior field points to the earlier version or a dash. The transaction dates the delta. A later entry governs the revised claim within its scope. Earlier formulations stay retrievable.
* **Legacy.md** — give each tested proposition an ID and exact predecessor locus, authority and claim, the new evidence and countercase, rival explanation, confidence, novelty, materiality, severity, decision, effect on dependencies and proposed correction. Use verified, rejected, unresolved or out of scope for the finding, distinct from the claim transition. Separate extraction, omission, integration, attribution, inference, chronology, migration and genuine disagreement. Record failed challenges too. Classify by consequence, from editorial or minor to major or critical. The end audit binds the detailed per-diagnostic and per-model joins.
* **Transaction.md** — freeze the entering basis, actual contemporaneous questions and dispositions, reader contributions and inspected ranges, correction rounds, retrieval, §15.6 review, remaining uncertainty, cumulative checkpoint and next operation. Bind accepted outputs and the complete predecessor by digest or Git object. Keep a participant's limited sample distinct from the principal's whole reading. A new checkpoint inherits the previous one in full. The accepted reading supplies the narrative explanation of the exit state.

Evidence types follow the novel method. OBSERVATION records conduct or the occurrence of an utterance. SELF_REPORT records the speaker's account. NARRATOR_PRESENTATION identifies framing. INFERENCE requires convergent evidence. HYPOTHESIS is contestable. CONTRADICTION preserves a conflict. EVALUATION marks value judgment. UNRESOLVED retains a gap. Use HIGH, MODERATE, LOW or UNRESOLVED as confidence in the proposition as stated. Use facets time, mind, act, voice, relation, daily, world, body, form, history, office and ethics where relevant. Preserve CMR labels in comparison, including distinctions between statements, observer interpretations, institutional effects and conditional patterns. An old citation is a route to test, never a second witness.
