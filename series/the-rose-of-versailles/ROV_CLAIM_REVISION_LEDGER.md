---
title: "The Rose of Versailles — claims and revisions"
series: the-rose-of-versailles
artifact_id: ROV_CLAIM_REVISION_LEDGER
artifact_type: claim_revision_ledger
generation: ROV-G1
version: "1.5"
status: canonical
authority_scope: "Claim, open-question and forecast schemas, controls, corrections, history and current claim and question state through volumes 01-02; the records are in ledgers/"
source_boundary: "Japanese volumes 01-02 accepted; nothing later admitted"
canonical_home: series/the-rose-of-versailles/ROV_CLAIM_REVISION_LEDGER.md
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
---

# Claims and revisions

| Control | Current value |
|---|---|
| Claims / questions / predictions | 51 / 28 / 0 |
| Admitted source horizon | V02 / i0190 |
| Referent of ばら | OPEN after volume 02; the title’s own word is said once of a person, Antoinette, in court nobles’ flattery that she quotes to her mirror (V02/i0097) (ROV-Q-0001) |
| Historical accuracy claims | OUT_OF_SCOPE |
| Anime, film, stage, reception, side-story-collection or summary claims | OUT_OF_SCOPE |
| Claims from `series/dear-brother/` | NOT_ADMISSIBLE; related project only |

## Schemas

**Record IDs:** claims `ROV-Cnnnn`; revisions `ROV-RV-nnnn`; questions `ROV-Q-nnnn`; predictions `ROV-FC-nnnn`. IDs are never reused.

Claim: `claim_id | proposition | domain | witness/packaging_group | unit/chapter/horizon | evidence_label/confidence | warrant_summary | supporting_locators/record_ids | counterevidence | strongest_alternative | falsifier | full_reading_anchor | status | latest_revision`. Use ROV-C0001 onward; domains CHARACTER, KNOWLEDGE, POSITION, VITAL_STATUS, PRESENTATION, RELATIONSHIP, ADDRESS, REGISTER, FORM, CHRONOLOGY, HISTORICAL_NARRATION, ACCOUNT, DEPICTED_HISTORY, ACTION, FRAMING, DISCLOSURE, INSTITUTION, CONTEXT, ETHICS, EDITION. Status SUPPORTED/CONTESTABLE/PROVISIONAL/OPEN/CONTRADICTED. A horizon is written `VNN/iNNNN`; in the volume 01 rows “V01” alone means V01/i0193. Evidence later than a claim's horizon enters by a revision, not in the claim's own cells. A labelled EVALUATION may follow the warrant; it is never part of the proposition.

A DEPICTED_HISTORY or HISTORICAL_NARRATION claim states what the work depicts or how its narration presents history, and through which channel; it never states or implies historical accuracy or inaccuracy. An ACCOUNT claim names its source and keeps the account apart from what the page shows. A PRESENTATION claim describes dress, role, address and self-report in the pages' terms and assigns no modern identity category. A FRAMING claim names whose view it concerns (a character, the narration or a candidate work-level pattern), gives the strongest rival reading, and for a work-level stance cites a pattern across channels with counterexamples. An ETHICS claim describes depicted moral reasoning and its framing; any analyst EVALUATION is labelled and kept out of the proposition. A CONTEXT claim with an external basis (general history, popular anecdote, the title's outside associations, an adaptation, reception or critical readings) names that basis and may frame a question only; it never establishes an event, motive, outcome, context, correction or the work's stance. An EDITION claim concerns the supplied witnesses, such as a discontinuity between packaging groups, and is not a narrative claim.

Revision: `revision_id | claim_id | date | predecessor | old_formulation | transition | new_formulation | new_horizon | support/counterevidence | reason | affected_claims/artifacts | live_alternative`. Use PRESERVE/STRENGTHEN/REVISE/DOWNGRADE/REJECT/OPEN. Earlier formulations and prospective freezes remain intact. A disclosure about the past appends revisions to affected claims at the new horizon; it never rewrites what an earlier unit established at its own horizon.

Question: `question_id | opened_horizon | issue | competing_answers_at_opening | diagnostic_requirement | flagged_clues_with_freeze_refs | outside_context_notes_used (ROV-OC IDs or NONE) | affected_claims | disposition/adjudications | closing_horizon_or_OPEN`. A question about what ばら names can be expected; none is opened before the first authorized reading. A question closed by a later disclosure keeps its opening answers and their credit; an answer that was never live at the opening horizon, or that an analyst knew from an adaptation, a side story or general history, is not credited as prospective. A question the supplied volumes leave unanswered is recorded as UNRESOLVED_AT_BOUNDARY, not filled from outside sources.

Prediction: `prediction_id | frozen_horizon | forecast | grounding_claims | confidence | falsifier | test_scope | prior_exposure (adaptations, side stories, general history, outside descriptions) | freeze_reference`. Independent adjudication records evidence, opportunity, reasoning and SUPPORTED/PARTLY_SUPPORTED/CONTRADICTED/NO_DIAGNOSTIC_OPPORTUNITY/CONFOUNDED/UNRESOLVED. A forecast made by an analyst who already knows the outcome from an adaptation, outside descriptions or the historical fate of a real person is a RETROSPECTIVE_CONSISTENCY_TEST, not prospective success. A forecast grounded in the work's own historical narration is credited to that narration's horizon, not to the analyst.

Every participant in the current run could have known the work's later course, so no prediction is recorded with prospective credit.

## Partitions

The records stand in one file per volume. A row stays in the file of the volume that wrote it, under its first ID and horizon; a later judgement on it is a revision row in the file of the volume that made it. Counts and ID ranges are generated from the rows.

| Volume | Rows | Rows by table, first and last ID |
|---|---|---|
| [V01](ledgers/ROV_CLAIM_REVISION_LEDGER_V01.md) | 46 | claim 25 (ROV-C0001 to ROV-C0025); question 14 (ROV-Q-0001 to ROV-Q-0014); revision 7 (ROV-RV-0001 to ROV-RV-0007) |
| [V02](ledgers/ROV_CLAIM_REVISION_LEDGER_V02.md) | 54 | claim 26 (ROV-C0026 to ROV-C0051); question 14 (ROV-Q-0015 to ROV-Q-0028); revision 14 (ROV-RV-0008 to ROV-RV-0021) |

## Current claim and question state

Generated from the rows with each volume; no source for a claim. The proposition is the formulation of the latest revision, or the row's own where there is none; for a question it is the issue as opened. A text that ends in “…” is cut here and stands in full in its row.

| ID | Current proposition or issue | Status | Latest revision | Partition |
|---|---|---|---|---|
| [ROV-C0001](ledgers/ROV_CLAIM_REVISION_LEDGER_V01.md) | Oscar’s name, succession, career and sonship are assigned at birth by her father because his house has no son; narration itself calls her the youngest daughter | SUPPORTED | initial | V01 |
| [ROV-C0002](ledgers/ROV_CLAIM_REVISION_LEDGER_V01.md) | Oscar’s sex is public knowledge at the French court; it had not reached a foreigner received there until i0032, and a stranger at her coach takes her for a gentleman | SUPPORTED | ROV-RV-0009 (PRESERVE, V02) | V01 |
| [ROV-C0003](ledgers/ROV_CLAIM_REVISION_LEDGER_V01.md) | The origin of the rule stands as stated; V02 shows its end, when no pleasant thing is left that she wants and she is afraid of being bored | CONTESTABLE | ROV-RV-0017 (PRESERVE, V02) | V01 |
| [ROV-C0004](ledgers/ROV_CLAIM_REVISION_LEDGER_V01.md) | Mother and daughter each withhold from the other the doubt the other would need to know | SUPPORTED | initial | V01 |
| [ROV-C0005](ledgers/ROV_CLAIM_REVISION_LEDGER_V01.md) | Decorative grounds follow the occasion and are not direct evidence of the pictured person’s feeling | SUPPORTED | initial | V01 |
| [ROV-C0006](ledgers/ROV_CLAIM_REVISION_LEDGER_V01.md) | The rule of first address reaches Antoinette as a restraint and is converted by her into a pleasure and then a weapon | SUPPORTED | initial | V01 |
| [ROV-C0007](ledgers/ROV_CLAIM_REVISION_LEDGER_V01.md) | Antoinette and Jeanne are set side by side by placement: a position held by birth and marriage, against a position sought by an untested claim of birth, by looks and by nerve | PROVISIONAL | ROV-RV-0004 (REVISE, V01); continued in ROV-C0020 (ROV-RV-0001) | V01 |
| [ROV-C0008](ledgers/ROV_CLAIM_REVISION_LEDGER_V01.md) | Oscar states as her own the role imposed on her and uses it to refuse the Dauphine | SUPPORTED | initial | V01 |
| [ROV-C0009](ledgers/ROV_CLAIM_REVISION_LEDGER_V01.md) | The refusal to greet du Barry repeats the tactics of Antoinette’s childhood tricks with one chosen victim, in public | SUPPORTED | ROV-RV-0005 (REVISE, V01) | V01 |
| [ROV-C0010](ledgers/ROV_CLAIM_REVISION_LEDGER_V01.md) | The narration foretells tragedy and death for Antoinette while the scenes beside it are comic and small; it also foretells a fateful meeting of three people and Fersen’s effect on ladies | SUPPORTED | initial | V01 |
| [ROV-C0011](ledgers/ROV_CLAIM_REVISION_LEDGER_V01.md) | The charge still rests on the King’s daughters alone; the narration’s own indictment of du Barry leaves it out | SUPPORTED | ROV-RV-0010 (PRESERVE, V02) | V01 |
| [ROV-C0012](ledgers/ROV_CLAIM_REVISION_LEDGER_V01.md) | The quarrel ends by du Barry’s removal, without another word shown between the two; the narration sums it up as submission (屈服) | SUPPORTED | ROV-RV-0011 (PRESERVE, V02) | V01 |
| [ROV-C0013](ledgers/ROV_CLAIM_REVISION_LEDGER_V01.md) | Her mother’s envoy loses force further: Antoinette names her mother in order to refuse Mercy; her mother’s order counts where it agrees with her own dislike, against Rohan | SUPPORTED | ROV-RV-0018 (STRENGTHEN, V02) | V01 |
| [ROV-C0014](ledgers/ROV_CLAIM_REVISION_LEDGER_V01.md) | Antoinette gives successive reasons for her silence: offence, counsel, play, own dignity; then consents for her mother against her will; later retells it as her aunts' spite | CONTESTABLE | initial | V01 |
| [ROV-C0015](ledgers/ROV_CLAIM_REVISION_LEDGER_V01.md) | The narration presents Antoinette's pride at sixteen as newly born and firm, while leaving her wish for jewels in place | SUPPORTED | initial | V01 |
| [ROV-C0016](ledgers/ROV_CLAIM_REVISION_LEDGER_V01.md) | Oscar's stated view of Antoinette changes at her defeat: from a lesser evil chosen for blood to admiration of pride | SUPPORTED | initial | V01 |
| [ROV-C0017](ledgers/ROV_CLAIM_REVISION_LEDGER_V01.md) | Oscar’s silence about the candle girl stands for V01; in V02 she charges a duke in public, by implication, for a child outside her circle, without result and after he has mocked her, and takes up a girl whom she has met once and who has just attacked her mother | SUPPORTED | ROV-RV-0014 (REVISE, V02) | V01 |
| [ROV-C0018](ledgers/ROV_CLAIM_REVISION_LEDGER_V01.md) | Between Louis and Antoinette there is affection and indulgence and no dislike; to the shyness and scolding of V01 the narration adds a physical defect of his, for which the marriage is not complete, and a deception of hers over gambling | SUPPORTED | ROV-RV-0012 (REVISE, V02) | V01 |
| [ROV-C0019](ledgers/ROV_CLAIM_REVISION_LEDGER_V01.md) | The condition of V01/i0179 stands; the narration of V02 adds a “first error”, the belief that if she was happy the people were happy too, and she again names forgetting the court as her happiness | CONTESTABLE | ROV-RV-0015 (REVISE, V02) | V01 |
| [ROV-C0020](ledgers/ROV_CLAIM_REVISION_LEDGER_V01.md) | Jeanne and Antoinette can be read as a pair, now also by debt and by friendship: borrowed splendour follows the reading of the Queen’s debts, and Jeanne forges the word 親友 (“dearest friend”) just after the real friendship is sealed (INFERENCE, MODERATE to HIGH) | SUPPORTED | ROV-RV-0016 (STRENGTHEN, V02) | V01 |
| [ROV-C0021](ledgers/ROV_CLAIM_REVISION_LEDGER_V01.md) | The separation stands: V02 shows Jeanne standing by at the murder of the Marquise, which she most probably wanted (INFERENCE, HIGH), and says nothing new of the attack on Rosalie, whom she does not mention again | SUPPORTED | ROV-RV-0021 (PRESERVE, V02) | V01 |
| [ROV-C0022](ledgers/ROV_CLAIM_REVISION_LEDGER_V01.md) | Still no speaker names an author for the prices; the hope of a happy age turns into disappointment, and Robespierre and the innkeeper set hard living beside the Queen’s amusements | SUPPORTED | ROV-RV-0013 (REVISE, V02) | V01 |
| [ROV-C0023](ledgers/ROV_CLAIM_REVISION_LEDGER_V01.md) | Accounts in this volume must be judged item by item: the same partisan source is right on i0116 and unproved on i0076, and Mercy enlarges the King's words | SUPPORTED | initial | V01 |
| [ROV-C0024](ledgers/ROV_CLAIM_REVISION_LEDGER_V01.md) | The unmasked man at the ball is Fersen, by his own statement | SUPPORTED | ROV-RV-0008 (STRENGTHEN, V02) | V01 |
| [ROV-C0025](ledgers/ROV_CLAIM_REVISION_LEDGER_V01.md) | Antoinette did not consent to being unmasked | SUPPORTED | initial | V01 |
| [ROV-C0026](ledgers/ROV_CLAIM_REVISION_LEDGER_V02.md) | The unmasked man of the ball names himself Hans Axel von Fersen, a Swedish count and student without position | SUPPORTED | initial | V02 |
| [ROV-C0027](ledgers/ROV_CLAIM_REVISION_LEDGER_V02.md) | Once she knows that others face death for her wish, Antoinette takes the blame before the King | SUPPORTED | initial | V02 |
| [ROV-C0028](ledgers/ROV_CLAIM_REVISION_LEDGER_V02.md) | Antoinette asks herself whether what she feels after Fersen’s departure is loneliness; the word love is the narration’s alone | SUPPORTED | initial | V02 |
| [ROV-C0029](ledgers/ROV_CLAIM_REVISION_LEDGER_V02.md) | For Oscar the crown ends the allowance made to a child; for Maria Theresa it is a duty for which the child is not ready; Antoinette takes it as release from instruction | SUPPORTED | initial | V02 |
| [ROV-C0030](ledgers/ROV_CLAIM_REVISION_LEDGER_V02.md) | Oscar tells Antoinette before others that audiences are her duty, and in her presence charges the duke by implication with shooting a child, without saying that this, as is most probable, kept her away; what she heard at Arras, Mercy’s charge and her own judgement of the Countess she keeps back | SUPPORTED | ROV-RV-0019 (REVISE, V02) | V02 |
| [ROV-C0031](ledgers/ROV_CLAIM_REVISION_LEDGER_V02.md) | The duke is charged by implication with the shot before the court and is asked nothing; the person who charged him is confined for a month to content him; a favourite who drives away from a dying woman is not pursued either | SUPPORTED | ROV-RV-0020 (STRENGTHEN, V02) | V02 |
| [ROV-C0032](ledgers/ROV_CLAIM_REVISION_LEDGER_V02.md) | Oscar tells Fersen that she was raised as a man to succeed her father and is neither unnatural nor lonely; she leaves “happiness as a woman” unanswered | CONTESTABLE | initial | V02 |
| [ROV-C0033](ledgers/ROV_CLAIM_REVISION_LEDGER_V02.md) | Rosalie’s appeal at Oscar’s coach mirrors Jeanne’s at the Marquise’s: neither claim nor lie, and one coin in place of a new life | SUPPORTED | initial | V02 |
| [ROV-C0034](ledgers/ROV_CLAIM_REVISION_LEDGER_V02.md) | Courtiers, as Antoinette quotes them to her mirror, call her ばら (“rose”) of Versailles; this shows what flatterers call her and not what the title names | SUPPORTED | initial | V02 |
| [ROV-C0035](ledgers/ROV_CLAIM_REVISION_LEDGER_V02.md) | At the dinner Oscar judges a duke by what he has done and not by his house, and at home, before André, she asks whether a duke is forgiven whatever he does | SUPPORTED | initial | V02 |
| [ROV-C0036](ledgers/ROV_CLAIM_REVISION_LEDGER_V02.md) | Antoinette’s belief in the Countess, begun at the first song and put into the words “pure soul” after one talk about money, is repeated against Mercy in the same words without naming a ground | SUPPORTED | initial | V02 |
| [ROV-C0037](ledgers/ROV_CLAIM_REVISION_LEDGER_V02.md) | The narration calls it Antoinette’s first error to have believed that if she was happy the people were happy too, which reverses her mother’s sentence that a queen is happy through theirs | SUPPORTED | initial | V02 |
| [ROV-C0038](ledgers/ROV_CLAIM_REVISION_LEDGER_V02.md) | What Antoinette says she finds in the Countess is release from being queen, as she once found it in forgetting her rank at a ball | SUPPORTED | initial | V02 |
| [ROV-C0039](ledgers/ROV_CLAIM_REVISION_LEDGER_V02.md) | After i0159 Antoinette has been told that her stakes would be taxes; she breaks the promise given for them, plays again and again, and hides it from the man who told her | SUPPORTED | initial | V02 |
| [ROV-C0040](ledgers/ROV_CLAIM_REVISION_LEDGER_V02.md) | On the floor before the pregnant Madame Vigée-Lebrun Antoinette shows kindness and a wish of her own for a child, while the narration places the obstacle in Louis’s body | SUPPORTED | initial | V02 |
| [ROV-C0041](ledgers/ROV_CLAIM_REVISION_LEDGER_V02.md) | The rule of thinking only of pleasant things ends in fear: when no amusement is left that she wants, Antoinette says that she is afraid of being bored | SUPPORTED | initial | V02 |
| [ROV-C0042](ledgers/ROV_CLAIM_REVISION_LEDGER_V02.md) | Rosalie strikes on two marks that do not distinguish her enemy, dress and curls, before she has seen the face, the one mark that would have told her; the blow is aimed at an innocent lady, who is unhurt | SUPPORTED | initial | V02 |
| [ROV-C0043](ledgers/ROV_CLAIM_REVISION_LEDGER_V02.md) | Oscar wants to keep and help Rosalie; whether she means the revenge she promises to train her for is left open | CONTESTABLE | initial | V02 |
| [ROV-C0044](ledgers/ROV_CLAIM_REVISION_LEDGER_V02.md) | Alone with Oscar’s coat Rosalie is shocked by a thought of her own and asks in tears why Oscar was born a woman; most naturally she has found an attachment that she feels to be impossible for that reason | SUPPORTED | initial | V02 |
| [ROV-C0045](ledgers/ROV_CLAIM_REVISION_LEDGER_V02.md) | André’s 好きだ (“like” or “love”) at i0131 shows a deep attachment to Oscar as she is; that it is a lover’s love, and that he does not say it aloud, stay inferences | SUPPORTED | initial | V02 |
| [ROV-C0046](ledgers/ROV_CLAIM_REVISION_LEDGER_V02.md) | The narration explains friendships between ladies as a fashion and denies a homosexual sense to them; it says nothing of Oscar at the mention of ladies in men’s dress, and gives no category to any single person | SUPPORTED | initial | V02 |
| [ROV-C0047](ledgers/ROV_CLAIM_REVISION_LEDGER_V02.md) | At Arras Robespierre sets hard living and the Queen’s amusements side by side before an officer who serves her, and the innkeeper vouches for him and says that everyone is coming to feel it; neither says that the one causes the other | SUPPORTED | initial | V02 |
| [ROV-C0048](ledgers/ROV_CLAIM_REVISION_LEDGER_V02.md) | By the dying woman’s word Rosalie is not her child, and by broken phrases that Rosalie joins she is a noble’s; this takes Rosalie out of the family story of two Valois girls and leaves Jeanne’s claim where it was | SUPPORTED | initial | V02 |
| [ROV-C0049](ledgers/ROV_CLAIM_REVISION_LEDGER_V02.md) | Jeanne’s lie about the Queen succeeds in good part because it gives Rohan what he longs for | SUPPORTED | initial | V02 |
| [ROV-C0050](ledgers/ROV_CLAIM_REVISION_LEDGER_V02.md) | The Countess de Polignac profits from Antoinette’s friendship at each request, and meets a doubt raised by a sum, whose wording is not printed, with an appeal to her heart and no word about money; that her tears are feigned is not shown | SUPPORTED | initial | V02 |
| [ROV-C0051](ledgers/ROV_CLAIM_REVISION_LEDGER_V02.md) | The lady who drove away from Rosalie’s dying mother is the Countess de Polignac | SUPPORTED | initial | V02 |
| [ROV-Q-0001](ledgers/ROV_CLAIM_REVISION_LEDGER_V01.md) | What does ばら (“rose”) name in this work? | OPEN | — | V01 |
| [ROV-Q-0002](ledgers/ROV_CLAIM_REVISION_LEDGER_V01.md) | Whose story does the volume tell first, and how is attention divided? | PARTLY_ANSWERED at V01; OPEN for the work | — | V01 |
| [ROV-Q-0003](ledgers/ROV_CLAIM_REVISION_LEDGER_V01.md) | How does historical narration relate to scene? | ANSWERED at V01; retest each volume | — | V01 |
| [ROV-Q-0004](ledgers/ROV_CLAIM_REVISION_LEDGER_V01.md) | How are role and presentation assigned, chosen or imposed, and who says so? | OPEN | — | V01 |
| [ROV-Q-0005](ledgers/ROV_CLAIM_REVISION_LEDGER_V01.md) | What does rank permit or prevent in the decisions shown? | ANSWERED for V01; retest | — | V01 |
| [ROV-Q-0006](ledgers/ROV_CLAIM_REVISION_LEDGER_V01.md) | Is any part of the aunts’ story about du Barry’s marriage confirmed by another source? | OPEN | — | V01 |
| [ROV-Q-0007](ledgers/ROV_CLAIM_REVISION_LEDGER_V01.md) | What does the mother’s book of precepts say, and does Antoinette read it each month as asked? | OPEN | — | V01 |
| [ROV-Q-0008](ledgers/ROV_CLAIM_REVISION_LEDGER_V01.md) | What was the mother about to say of Rosalie? | V02/i0146 | — | V01 |
| [ROV-Q-0009](ledgers/ROV_CLAIM_REVISION_LEDGER_V01.md) | Will Antoinette learn that her mother stood behind Kaunitz's letter, and does Mercy know it? | OPEN | — | V01 |
| [ROV-Q-0010](ledgers/ROV_CLAIM_REVISION_LEDGER_V01.md) | Will the wine scene or the false order be told to Antoinette, or the candle girl be spoken of again, and is she dead? | OPEN | — | V01 |
| [ROV-Q-0011](ledgers/ROV_CLAIM_REVISION_LEDGER_V01.md) | What does Jeanne do to the Marquise, what does La Motte know, and did she license a killing (i0185–i0187)? | OPEN | — | V01 |
| [ROV-Q-0012](ledgers/ROV_CLAIM_REVISION_LEDGER_V01.md) | What becomes of Rosalie and of her mother? | V02/i0173 | — | V01 |
| [ROV-Q-0013](ledgers/ROV_CLAIM_REVISION_LEDGER_V01.md) | What does the unmasked man do when he learns whom he unmasked, and how does he answer the demand for rank? | V02/i0010 | — | V01 |
| [ROV-Q-0014](ledgers/ROV_CLAIM_REVISION_LEDGER_V01.md) | What is the forgetting the narration speaks of, and does the work keep it as the cause of tragedy? | OPEN | — | V01 |
| [ROV-Q-0015](ledgers/ROV_CLAIM_REVISION_LEDGER_V02.md) | Does Maria Theresa’s 「わすれないで…」 (“do not forget …”) reach Antoinette? | OPEN | — | V02 |
| [ROV-Q-0016](ledgers/ROV_CLAIM_REVISION_LEDGER_V02.md) | Is André’s vow to give or stake his life for Oscar ever told or kept? | OPEN | — | V02 |
| [ROV-Q-0017](ledgers/ROV_CLAIM_REVISION_LEDGER_V02.md) | Will Antoinette learn that Oscar advised Fersen to leave? | OPEN | — | V02 |
| [ROV-Q-0018](ledgers/ROV_CLAIM_REVISION_LEDGER_V02.md) | Is Oscar’s denial of loneliness and unnaturalness confirmed or qualified by her own thought? | OPEN | — | V02 |
| [ROV-Q-0019](ledgers/ROV_CLAIM_REVISION_LEDGER_V02.md) | Who is Martine Gabrielle de …, and is she Rosalie’s mother? | OPEN | — | V02 |
| [ROV-Q-0020](ledgers/ROV_CLAIM_REVISION_LEDGER_V02.md) | Will Rosalie find out who the lady of the coach is, and what does Oscar mean to allow when she does? | OPEN | — | V02 |
| [ROV-Q-0021](ledgers/ROV_CLAIM_REVISION_LEDGER_V02.md) | Is Rosalie’s feeling for Oscar ever told, and does Oscar notice it? | OPEN | — | V02 |
| [ROV-Q-0022](ledgers/ROV_CLAIM_REVISION_LEDGER_V02.md) | Will Louis learn of the gambling and the debts, and who pays them? | OPEN | — | V02 |
| [ROV-Q-0023](ledgers/ROV_CLAIM_REVISION_LEDGER_V02.md) | How will Jeanne make good her claim to be the Queen’s friend and her undertaking to see to Rohan’s affair, and what does she get from him? | OPEN | — | V02 |
| [ROV-Q-0024](ledgers/ROV_CLAIM_REVISION_LEDGER_V02.md) | What does the Countess de Polignac think while she weeps and offers to go? | OPEN | — | V02 |
| [ROV-Q-0025](ledgers/ROV_CLAIM_REVISION_LEDGER_V02.md) | Will an heir be born, and does anyone speak to Louis of the obstacle? | OPEN | — | V02 |
| [ROV-Q-0026](ledgers/ROV_CLAIM_REVISION_LEDGER_V02.md) | Which errors follow the one that the narration calls the first? | OPEN | — | V02 |
| [ROV-Q-0027](ledgers/ROV_CLAIM_REVISION_LEDGER_V02.md) | How did the coach accident happen? | OPEN | — | V02 |
| [ROV-Q-0028](ledgers/ROV_CLAIM_REVISION_LEDGER_V02.md) | Will Antoinette learn what is said of her at Arras, and what her friend’s coach did? | OPEN | — | V02 |

## Safeguards

A depicted-history, narration, account, action, framing, presentation, disclosure or form inference names the witness and links the relevant ledger records plus the full argument. Decorative rendering, rose imagery and detailed costume drawing are not direct state, symbol, accuracy or stance evidence; keep alternatives. Adaptations, general history, reception, outside summaries and the related project cannot silently enter claims, and no claim judges historical accuracy.

Append material changes with the accepted volume, never automatic confirmations. Corrections of a record use `correction_id | prior_record | date | old/new | source_basis | affected_claims`, with IDs `ROV-CC-nnn`; a changed judgement uses a revision. A warrant summary is retrieval, not replacement prose. Before synthesis, reconcile names, titles, positions, knowledge, whereabouts and vital status, presentation records, chronology and ages, accounts and their conflicts, directionality, framing attributions, question dispositions and counterexamples. A changed central premise, such as the setting or an edition discontinuity between packaging groups, triggers review of dependent arguments, while earlier freezes keep their historical scope.

| Correction ID | Prior record | Date | Old / new | Source basis | Affected claims |
|---|---|---|---|---|---|
| ROV-CC-001 | ROV-C0007 | 2026-12-28 | Counterevidence cited i0129 and i0179, later than its horizon; now moved to ROV-RV-0001 | Architecture review, finding 3 | ROV-C0020 |
| ROV-CC-002 | ROV-C0025 | 2026-12-28 | Evaluation inside the proposition; now labelled EVALUATION after the warrant | Architecture review, finding 15; i0192 | None |
| ROV-CC-003 | ROV-Q-0001 | 2026-12-28 | Edition's plural French title not mentioned; now recorded as apparatus. i0092 “a dress”; now a hat and fan | i0002–i0003; page note i0092 | None |
| ROV-CC-004 | ROV-Q-0006, ROV-Q-0007 | 2026-12-28 | Dispositions stopped at i0097; now at V01/i0193 | i0107, i0129, i0137 | ROV-C0011, ROV-C0013 |
| ROV-CC-005 | ROV-Q-0013, ROV-Q-0014 | 2026-12-28 | “Outside knowledge disclosed at entry”; now ROV-OC-0001 | Architecture review, finding 14 | ROV-C0024, ROV-C0019 |
| ROV-CC-006 | ROV-C0024 | 2026-12-28 | Support gains the key of the unmasked man, ROV-P0029 | ROV-PC-006 | None |
| ROV-CC-007 | ROV-C0002, ROV-C0003, ROV-C0011, ROV-C0012, ROV-C0013, ROV-C0017, ROV-C0018, ROV-C0019, ROV-C0020, ROV-C0021, ROV-C0022, ROV-C0024, ROV-Q-0001, ROV-Q-0002, ROV-Q-0003, ROV-Q-0004, ROV-Q-0005, ROV-Q-0006, ROV-Q-0007, ROV-Q-0008, ROV-Q-0009, ROV-Q-0010, ROV-Q-0011, ROV-Q-0012, ROV-Q-0013, ROV-Q-0014 | 2026-12-28 | Continued with V02: ROV-C0002 Latest revision “initial”, now “ROV-RV-0009”; ROV-C0003 Latest revision “ROV-RV-0003”, now “ROV-RV-0017”; ROV-C0011 Latest revision “ROV-RV-0002”, now “ROV-RV-0010”; ROV-C0012 Latest revision “initial”, now “ROV-RV-0011”; ROV-C0013 Latest revision “initial”, now “ROV-RV-0018”; ROV-C0017 Latest revision “initial”, now “ROV-RV-0014”; ROV-C0018 Latest revision “initial”, now “ROV-RV-0012”; ROV-C0019 Latest revision “initial”, now “ROV-RV-0015”; ROV-C0020 Latest revision “ROV-RV-0001, from ROV-C0007; ROV-RV-0006”, now “ROV-RV-0001, from ROV-C0007; ROV-RV-0016”; ROV-C0021 Latest revision “initial”, now “ROV-RV-0021”; ROV-C0022 Latest revision “ROV-RV-0007”, now “ROV-RV-0013”; ROV-C0024 Status “PROVISIONAL”, now “SUPPORTED”, Latest revision “initial”, now “ROV-RV-0008”; ROV-Q-0001 Disposition; ROV-Q-0002 Disposition; ROV-Q-0003 Disposition; ROV-Q-0004 Disposition; ROV-Q-0005 Disposition; ROV-Q-0006 Disposition; ROV-Q-0007 Disposition; ROV-Q-0008 Disposition, Closing horizon “OPEN”, now “V02/i0146”; ROV-Q-0009 Disposition; ROV-Q-0010 Disposition; ROV-Q-0011 Disposition; ROV-Q-0012 Disposition, Closing horizon “OPEN”, now “V02/i0173”; ROV-Q-0013 Disposition, Closing horizon “OPEN”, now “V02/i0010”; ROV-Q-0014 Disposition | ROV-C0002: i0032; i0077–i0078; ROV-C0003: i0157–i0158; ROV-C0011, ROV-Q-0006: i0044; ROV-C0012: i0039; i0044–i0045; ROV-C0013: i0121; i0135; ROV-C0017: i0105; i0172; ROV-C0018: i0151; i0159; i0175; ROV-C0019: i0125; i0137; ROV-C0020: i0176–i0182; ROV-C0021: i0085–i0086; i0132–i0134; ROV-C0022: i0119–i0120; ROV-C0024: i0007 p1 b2; ROV-RV-0008; i0007 p1 b2; ROV-Q-0001: i0097; i0100–i0190; rose tally; ROV-Q-0002: i0066–i0190; i0006–i0190; V02 reading, section 35; ROV-Q-0003: i0011; i0041; i0044; i0059; i0115; i0125; i0151; i0174; V02 reading, section 30; ROV-Q-0004: i0032; i0064; i0077–i0078; i0104; i0127–i0129; i0137; i0161–i0162; i0173; i0190; ROV-Q-0005: i0023–i0027; i0082–i0083; ROV-RV-0020; ROV-X-0008; ROV-X-0010; V02 reading, section 31; ROV-Q-0007, ROV-Q-0009, ROV-Q-0010: all story pages of V02; ROV-Q-0008: i0052; i0145–i0146; ROV-A-0035; i0145–i0146; ROV-Q-0011: i0054; i0085–i0089; i0133; ROV-RV-0021; ROV-Q-0012: i0051–i0052; i0073–i0081; i0141–i0147; i0164–i0173; ROV-V-0015; ROV-V-0016; ROV-Q-0013: i0007; i0009; i0010; i0007; i0010; ROV-Q-0014: i0057; i0125; i0137; i0158; ROV-RV-0015 | ROV-C0002, ROV-C0003, ROV-C0004, ROV-C0007, ROV-C0011, ROV-C0012, ROV-C0013, ROV-C0015, ROV-C0016, ROV-C0017, ROV-C0018, ROV-C0019, ROV-C0020, ROV-C0021, ROV-C0022, ROV-C0024, ROV-C0031, ROV-C0034 |

| History ID | Date | Operation | Result |
|---|---|---|---|
| ROV-CH-001 | 2026-12-28 | V01 records | 25 claims, 14 questions and 0 revisions in force through volume 01 |
| ROV-CH-002 | 2026-12-28 | Architecture review repairs | 25 claims, 14 questions and 7 revisions in force through volume 01, after the architecture and supplementary reviews. Corrections ROV-CC-001 to ROV-CC-006 |
| ROV-CH-003 | 2026-12-28 | V02 records | 51 claims, 28 questions and 21 revisions in force through volumes 01–02 |
| ROV-CH-004 | 2026-12-28 | Division by volume | Rows of volumes 01–02 moved unchanged into `ledgers/`, one file per volume; IDs, wording and horizons as before. Schemas, controls, corrections, history and current state stay here |
