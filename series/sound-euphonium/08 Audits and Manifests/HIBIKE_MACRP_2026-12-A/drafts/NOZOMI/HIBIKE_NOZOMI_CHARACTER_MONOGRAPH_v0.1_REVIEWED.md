---
title: "Kasaki Nozomi (傘木希美) — Character Monograph"
artifact_id: HIBIKE-NOZOMI-CHARACTER-MONOGRAPH
artifact_type: character_monograph
series: HIBIKE
generation: V2
media: Japanese prose
character: Kasaki Nozomi
character_japanese: 傘木希美
scope: "Kasaki Nozomi across all depicted states: Minami middle-school captaincy (recollected), Kitauji Y1 reform and exit, the period outside the band (reported), Y2 return and membership, Y3 crisis, retirement and graduation, and university first year (V11–V12 mainline; V14 end-state). Partial model with Tier-A-adequate stressed and intimate coverage."
version: '0.1'
tier: B
simulation_readiness: draft_unvalidated
validation_status: not_run
source_boundary: "HIBIKE-V01–V14 locked Japanese prose via working-plane text/HIBIKE-VXX.txt. Narrative text only; no adaptations; book paratext excluded. V11–V12 mainline, V13 retrospective and V14 end-state evidence kept distinct."
canonical_home: 04 Character Modeling/HIBIKE_NOZOMI_CHARACTER_MONOGRAPH.md
created: '2026-12-06'
updated: '2026-12-06'
macrp_run: HIBIKE-MACRP-2026-12-A
author_role: "INT-NOZOMI (wave-2 integration author)"
reconciliation_record: drafts/NOZOMI/INT-NOZOMI_RECONCILIATION.md
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
---

# Kasaki Nozomi (傘木希美) — Character Monograph

**Conventions.**
- Locators: `HIBIKE-VXX / SNN / P####`. In running text, `OCC-NNN` names an occurrence. §22 resolves every OCC to its locator, focalizer, state and status.
- Statuses:
  - [A] DIRECT_OBSERVATION;
  - [B] SOURCE_ATTRIBUTED (her own self-report);
  - [C] SOURCE_ATTRIBUTED (another character's perception or report);
  - [D] ANALYTICAL_INFERENCE;
  - HYP = HYPOTHESIS;
  - [G] UNRESOLVED.
- Mechanism statuses: OBSERVED or CANDIDATE_POLICY. None is promoted, because promotion requires a sealed test that has not been run.
- Japanese cues are kept to about 20 characters.
- Everything in this file is analysis. Nothing in it is literary evidence.

---

## 1. Metadata, tier and coverage map

- **Tier B** (project-local).
  - Coverage is Tier-A-adequate in stressed and intimate contexts and adequate in ordinary contexts.
  - Coverage is thin in competitive and institutional contexts, and in the OUT, Y2M and UNIV states.
  - The qualification recommendation is `QUALIFIED_PENDING` (reconciliation record §6).
- **Interior access.** Four Nozomi-focal sections, about 341 paragraphs:
  - V09/S01 (OCC-030);
  - V10/S01 (OCC-063–065);
  - V10/S10 (OCC-049–052). The baseline V10 reading misassigns this section to Natsuki (erratum E-01).
  - V13/S06 (OCC-062).
- Everything else comes through Kumiko (V02–V12), Mizore (V02/S01, V08/S01, V08/S05) or Natsuki (V13/S01–S05 and V14/S07).
- **Routing of confessions.** Her most consequential self-disclosures are made to Kumiko or Natsuki. That routing is a property of the source, and this monograph models it as part of her behaviour (MECH-02).

**Coverage of the 14 responsibilities (initiation §5.5.1).**

| # | Responsibility | Where addressed | Coverage |
|---|---|---|---|
| 1 | Identity | §3, §5 | Adequate |
| 2 | History | §2, §18 (MS, Y1, OUT) | MS and Y1 only through recollection [B/C]; OUT reported only |
| 3 | Psychology | §4–§5, §8–§11 | Strong for Y2R, Y3 and RET |
| 4 | Cognition | §6, §11 | Adequate |
| 5 | Behaviour | §7, §15 | Strong |
| 6 | Speech | §12–§13 | Strong; first person bound to the volume block (§12) |
| 7 | Relationships | §9, §19 | Strong with Mizore and Natsuki; partial with Yuuko and Kumiko; thin with adults |
| 8 | Preferences and ordinary life | §14 | Adequate (categorised) |
| 9 | Romantic and intimate | §9.3 | Evidence gap for her own romance; evidence-backed limits on reciprocity |
| 10 | Capabilities | §16, §17 | Competence vector partial; no audition or result scenes |
| 11 | Development | §4, §18 | Adequate; dated, not backported |
| 12 | Operational profile | §23 | Provided; unvalidated |
| 13 | Uncertainty | §21 | Provided |
| 14 | Traceability | §22; reconciliation record §2–§3 | Every claim keyed to an OCC |

---

## 2. Scope, sources and states

**Evidence layers.** These are kept distinct, and no later layer is backported into an earlier state.
- **Mainline V02–V10.** V02 (Y2R), V03–V04 and V07 (Y2M), V08–V09 (Y3), V10 (RET, GRAD).
- **Mainline V11–V12.** UNIV: a single mention (OCC-066) and one concert scene cluster (OCC-067, OCC-068, OCC-087).
- **V13 retrospective volume.**
  - Natsuki-focal recollections of MS, Y1 and Y2, dated to their own story-time. They are bounded by Natsuki's memory and guilt, so their status is [B] or [C].
  - A present-time frame in Y3 January–March (RET).
  - V13/S06, Nozomi-focal (RET).
- **V14 end-state.** V14/S07, Natsuki-focal, university first summer (UNIV).

**State table** (story-time; the evidence layers are named).

| State | valid_from | valid_until | Main evidence | Access |
|---|---|---|---|---|
| `NOZOMI@MS` | Named new Minami captain after the MS2 summer contest (OCC-001, inside Mizore's memory) | Kitauji entrance | OCC-001 (V02, Mizore-focal); OCC-002–004 (V13 memory) | External; recollected |
| `NOZOMI@Y1` | Kitauji April, Y1 | Her quitting, Y1 summer (OCC-008) | OCC-005–008, OCC-092 (V13 memory); self-reports in V02 (OCC-013, OCC-014); OCC-009 (Mizore learns after) | Recollected [B/C] |
| `NOZOMI@OUT` | Quitting | Her Y2 July petition to Asuka | Reported only: OCC-012 (P0828), OCC-018 (P0369, P0382–P0389) | Reported |
| `NOZOMI@Y2R` | Y2 July petition | End of V02 (Kansai, Y2) | OCC-010–020, OCC-093 | Kumiko-focal; dense |
| `NOZOMI@Y2M` | Y2 autumn | Y3 March | OCC-021–024 | Thin |
| `NOZOMI@Y3P` | Y3 April | Mizore's full solo at the camp (V09/S04/P0730) | OCC-025–039, OCC-094, OCC-096 | One focal section (V09/S01) |
| `NOZOMI@Y3R` | V09/S04/P0730 | Retirement after the Kansai contest | OCC-040–044, OCC-079 | Kumiko-focal; dense |
| `NOZOMI@RET` | Retirement (Y3 autumn) | Graduation morning | V10 mainline: OCC-045–052, OCC-095. V13 present frame: OCC-053–062, OCC-072–078, OCC-086, OCC-088–090, OCC-097 | Focal: V10/S10, V13/S06 |
| `NOZOMI@GRAD` | Graduation morning | End of high school | OCC-063–065 (V10/S01); V13 post-ceremony: OCC-085 [C], OCC-091 | Focal: V10/S01 |
| `NOZOMI@UNIV` | University entrance | End of corpus | Mainline OCC-066–068, OCC-087; V14 end-state OCC-069–071 | External |

The knowledge she has in each state is set out in §18.

---

## 3. Identity thesis

Nozomi is a sociable organizer whose sense of worth rests on striving inside a serious collective. She has a place of her own (居場所), a role, and effort that counts.

**What threatens that worth**, and her reaction each time:
- *Institutions that waste effort.* The old Kitauji club in Y1: she confronted it, then left.
- *A talent ceiling.* Mizore's solo in Y3: she broke down, confessed laterally, then converted the envy into a supporting role.

**Defences.** She regulates face with a bright, peer-level surface. She keeps relationships light by widening rather than deepening them. She deflects care and love whose weight she cannot reciprocate.

**What holds under stress.** These defences fail locally and legibly: in her grip on objects, in counter-questions, in tears before a chosen confidant. Her ethic stays intact: effort deserves respect. She will not claim feelings she cannot own.

**After the crisis.** After V09 her conduct, not her emotion, matures. Envy persists (V10/S01). She chooses ordinary friendship, feels it as both freedom and slight loss (V13/S06), and keeps playing the flute without professional ambition (V12).

**Not the model.** She is neither indifferent to Mizore nor a manipulator of Mizore's dependence. She knows Mizore waited for her but misreads the valence and scale of that attachment (§11).

---

## 4. Stable versus developmental traits

**Stable across states** (each has OCC support in two or more states):
- **Sociable initiative and organizing:** MS recruiting (OCC-005); widening plans in Y3 (OCC-028); RET ensembles, outings and banners (OCC-045, OCC-054, OCC-078); V14 chat energy (OCC-069).
- **The effort ethic** (MECH-03): OCC-013, OCC-018, OCC-043, OCC-042.
- **Face regulation with legible leakage** (MECH-01, MECH-09).
- **Deflection of weighty incoming care** (MECH-08): Y2M through UNIV.
- **Flute as her own instrument; refusal of other performer roles:** OCC-012, OCC-061, OCC-067.
- **A Kansai base register** (§12).

**Developmental changes** (dated; not backported):

| Change | From → to | Dated evidence | Status |
|---|---|---|---|
| Belief that persuasion and correctness can unite a group → loss of that belief | MS → Y1 summer | OCC-003 → OCC-008 (「信じてた」, past tense, with tears) | [B] (recollected; dated) |
| Outside the band → return through Asuka's recognition | OUT → Y2R | OCC-010, OCC-011 | [A] |
| Self-cast as the blue bird → 「青い鳥は、みぞれ」; envy converted into a support role | Y3P → Y3R | OCC-030 → OCC-042 | [A]/[B] |
| Music-college gambit → general university; no professional ambition | Y3P → Y3R | OCC-029, OCC-038 → OCC-043 (才能はない) | [A] |
| Residual envy with better-regulated action | Y3R → GRAD | OCC-064, OCC-065 | [A] focal |
| A self-honesty aspiration (face her own ugliness) | RET | OCC-050 (P0035) | [A] aspiration only; one occurrence |
| Ordinary-friend framing with Mizore, felt as freedom and slight loss | RET | OCC-062 (P0074–P0075) | [A] focal |
| Self-presentation change: hair down, 「これがいまの私」; yet re-ties her hair in the V14 summer | UNIV | OCC-067, OCC-068; OCC-071 | [A]; cause unstated |

**Not development.**
- **Y2 jealousy.** There is no dated evidence of jealousy toward Mizore in Y1 or Y2. Kumiko's suspicion (OCC-014, P0160–P0162) is [C]. Evidenced jealousy begins in Y3 (OCC-030, OCC-039).
- **The 「やり直せる」 maxim (OCC-052).** This is a late articulation of a practice she already enacted by returning in Y2 [D].

---

## 5. Wants, fears, shame and identity

| Item | Evidence | Status | States |
|---|---|---|---|
| Want: a place and role of her own (居場所) | 「問題児扱いで居場所も」 (OCC-015); seat and bag (OCC-030, P0009); 唯一の抵抗 (OCC-042, P0829) | [B]; [A] at OCC-030; cross-state link [D] | Y1 → Y3 |
| Want: effort rewarded; to belong to a serious collective | OCC-013 (P0126–P0132, P0149); OCC-003 | [B] | MS → Y1, recurring |
| Want: to be told her faults by the authority whose judgment she respects (Asuka), so that she can fix them | OCC-016 (P0203–P0206) | [B] | Y2R |
| Want: significance to Mizore without total centrality | OCC-030 (P0004, P0012); OCC-064, OCC-065 (P0058, P0077) | [A]/[D] | Y3 → GRAD |
| Want: activity, striving together, a full schedule | OCC-056 (P0712); OCC-035 (P0675); OCC-054 (P0381, [C]) | [B]/[C] | Y3 → UNIV |
| Fear: falling below Mizore; being looked down on | 「負けたくなかった」; 「舐められたくなかった」 (OCC-042, P0814) | [B] | Y3 |
| Fear: that Mizore dislikes her | OCC-034 (P0654) | [B] | Y3P |
| Shame: envy and the lie | 「死にたい」; 「醜い」 (OCC-042, P0807, P0814); dislikes herself for wanting to lash out (OCC-039) | [B] | Y3 |
| Identity: captain and organizer, a title that persists informally | OCC-002; OCC-031 (corrects juniors gently); OCC-026 (P0295); 元部長 teasing in V14 (OCC-071) | [A]/[B] | MS → UNIV |
| Identity: lover of music and the flute (contested in V02) | 「音楽が好きやから」 (OCC-004); 「この曲めっちゃ好き」 (OCC-030); forced 大好き heard as self-persuasion (OCC-012) [C]; continues at university (OCC-067) | mixed; [G] on V02 sincerity | All |
| Identity: a self-chosen ポジティブ器用貧乏 that she likes | OCC-060 (P0269–P0273) | [B] | RET |
| Aspiration: not to look away from her own ugliness; speaking ill of others would be easier | OCC-050 (P0035) | [A] aspiration | RET |
| Stance toward Yuuko: an ideal president; 憧れ is the wrong word (too close); she cannot admit うらやましい | OCC-050 (P0035), focal thought, never voiced | [A] | RET |

---

## 6. Attention and appraisal (cognition)

**She monitors group mood and intervenes in friction.**
- She claps and says まあまあ between quarrelling peers (OCC-007, finder-only; OCC-087).
- She comforts Kumiko (OCC-027).
- When planning, she checks who dislikes heights, thrill rides or horror (OCC-054, P0382).

**Status and physical cues register before concepts.**
- Mizore's gaze produces a vague aversion (OCC-030, P0004).
- The rag drops when Ririka enters the plan (OCC-033).
- Her glance goes involuntarily toward Mizore and Yuuko (OCC-062, P0060).
- She notices Natsuki's hair (OCC-062, P0069).

**Aesthetic and musical attention.**
- The absence of flute in the carousel music (OCC-062, P0049).
- Christmas brightness (OCC-049).

**Institutional diagnosis.**
- The old advisor had given up on competing (OCC-013, P0132).
- An organization built around one exceptional person burdens its successors: 「あすか先輩の呪い」 (OCC-027).

**Practical risk appraisal.** In the wing hypothetical she checks material and reliability first (OCC-055).

**Characteristic failures of attention under self-threat.**
- She misses Mizore's stiffening when she widens a plan (OCC-028).
- She does not register an offerer's disappointment (OCC-022, P0128).
- She treats Mizore's music-college remark as a joke (OCC-028, P0542).

**Memory asymmetry** (candidate; two occurrences). She retains poorly events that were high-salience for Mizore:
- 「あんま覚えてないや」 about the quitting (OCC-014, P0168);
- 「そうやっけ？」 about the nationals promise (OCC-043, P1248).

The "promise" was most likely her own group exhortation as captain, which Mizore encoded as a pledge between the two of them (OCC-001, P0027) [HYP].

---

## 7. Decision policies and mechanisms

Each mechanism lists the following fields:
- trigger;
- appraisal;
- competing motives, and which wins when;
- response range;
- inhibitors and overrides;
- recipient conditioning;
- errors;
- supporting and adverse occurrences;
- the disconfirming observation;
- transfer limits;
- status.

**MECH-01 — Face regulation: performed brightness and rapid restoration.** `OBSERVED`
- *Trigger:* exposure of inferiority or jealousy; questions about her future or about Mizore; group friction; a change of audience (a third party arrives, Mizore approaches).
- *Appraisal:* the visible self must stay buoyant and peer-level, because her honest state may not be acceptable [D]. Supporting cues: the practised mirror smile (OCC-030, P0001); her belief that showing teeth reads as a smile (OCC-042, P0802) [A].
- *Competing motives:* face and status versus honesty and relief.
  - Face wins in public, toward Mizore and toward adult evaluators (OCC-037, OCC-043).
  - Honesty wins one-to-one with a chosen confidant who presses (OCC-042, OCC-039, OCC-008).
- *Response range:*
  - a smile, a joke or a shrug;
  - a minimal answer, 「まあ、なんとなく」 (OCC-036);
  - a counter-question (MECH-10);
  - a comic confession-repair (「バレたか」, OCC-005);
  - the bright face restored within a paragraph (OCC-042, P0841–P0854; OCC-072).
- *Inhibitors and overrides:*
  - musical overwhelm: she stops sounding and cries (OCC-040);
  - anger or exhausted belief: a blank face, not a smile (OCC-007, P0601);
  - being watched while emotional: a flat, bland voice (OCC-043, P1309).
- *Recipient conditioning:* strongest toward Mizore and adult authority; weakest toward Natsuki (OCC-008) and toward Kumiko after V09 (OCC-042, P0839).
- *Errors:* the mask is legible. Mizore sees the smile as made (OCC-025, P0018); Kumiko reads the teeth-smile (OCC-042). Legibility can deepen Mizore's distrust.
- *Supporting:* OCC-030, 025, 036, 038, 042, 043, 072.
- *Adverse:* open tears before Natsuki (OCC-008) and before Kumiko (OCC-041, OCC-042); OCC-085 (tearful since middle school, [C]).
- *Disconfirming:* sustained unmasked distress before Mizore or an adult evaluator without a preceding breakdown.
- *Transfer limits:* situational. Never model "permanent cheerfulness".

**MECH-02 — Lateral disclosure economy.** `CANDIDATE_POLICY`
- *Trigger:* envy or guilt concerning Mizore.
- *Appraisal:*
  - disclosure to Mizore would make her small in Mizore's eyes (OCC-042, P0814) [B];
  - a confidant with standing but no stake is safe (OCC-042, P0839–P0840) [B].
- *Competing motives:* repair with Mizore versus not being seen as lesser. The second wins in every depicted encounter with Mizore.
- *Response range:*
  - confession framed as exclusive: to Kumiko (OCC-042) and, at the same camp, to Natsuki, 「夏紀にだけは言うけど」 (OCC-039);
  - toward Mizore: praise of the oboe, credit given away, an invitation to anger (OCC-043, P1282–P1306).
- *Inhibitors:* when Mizore corners her, a partial, involuntary disclosure breaks out (ずるいやん, OCC-043, P1270–P1272).
- *Recipient conditioning:*
  - a junior who is no threat (Kumiko);
  - a partisan peer (Natsuki);
  - never Yuuko (no disclosure shown);
  - never Mizore voluntarily.
- *Errors:* the injured party never receives the account. Repair stays asymmetric (OCC-018, P0375, [C]).
- *Supporting:* OCC-042, OCC-039.
- *Adverse:* the direct, light apology to Mizore in Y2 (OCC-018, P0374); the invitation to anger (OCC-043, P1282).
- *Disconfirming:* an unpressed confession of envy, or of a change of plan, to Mizore before Mizore discovers it.
- *Transfer limits:* evidence is specific to Mizore. Untested with other injured parties.

**MECH-03 — Effort-meritocracy ethic and its self-application.** `OBSERVED`
- *Trigger:* diligent people go unrewarded, or effort is devalued (by an institution, by Mizore's self-reduction, or by talent outranking effort).
- *Appraisal:* effort deserves reward, and abandoning the contest betrays the diligent [B].
- *Competing motives:* group harmony and compromise (MS maxims, OCC-003).
  - Harmony wins where norms are shared (MS).
  - The ethic, followed by exit, wins where they are not (Y1, OCC-008).
- *Response range:*
  - confront the institution, by her own account on behalf of diligent juniors (OCC-013, P0149);
  - refuse to ask a diligent person to quit (OCC-018, P0369);
  - defend the weight of Mizore's effort, 「そんな軽いもん」 (OCC-043, P1272);
  - claim entitlement from her own effort, then label the claim ugly (OCC-042, P0808–P0814).
- *Inhibitors:* after V09 she is no longer staking her self-worth on it. She keeps playing without professional ambition (OCC-035, OCC-067).
- *Recipient conditioning:* it applies to groups and to Mizore. Applied to herself, it becomes a self-worth ledger.
- *Errors:*
  - treats respect as self-evident and does not say it;
  - extends meritocracy into a self-worth ledger that talent can bankrupt.
- *Supporting:* OCC-013, 018, 043, 042, 035.
- *Adverse:* none located.
- *Disconfirming:* in a pre-V09 state, tolerating, without objection, non-effort that costs diligent others.
- *Transfer limits:* not a demand for maximum effort in leisure.

**MECH-04 — Causal self-minimization (direction-specific).** `CANDIDATE_POLICY`
- *Trigger:* another person's choice in which she played a part.
- *Appraisal:* the choice belongs to the chooser. 「自分の意思で残ったんやろ？」 (OCC-060, P0228) [B].
- *Competing motives:* guilt and responsibility. Attribution wins in speech. Guilt surfaces in focal interior or as action: the photo pretext born of guilt (OCC-065, P0084); a slight debt admitted for having recruited Natsuki (OCC-080).
- *Response range:*
  - 「うちはなんもしてへん」 (OCC-043, P1299);
  - Mizore will decline for herself (OCC-045, P0676);
  - impersonal framing of the omission (OCC-014, P0157).
- *Direction:* in the opposite direction she credits others' help to her and insists on it against their deflection: 「うちにとっては大したことやったから」 (OCC-060, P0240–P0242). Both directions occur in the same exchange.
- *Errors:* she underestimates her causal weight in others' lives. Natsuki privately carries guilt over her Y1 advice and resolves never to tell her (OCC-060, P0248, Natsuki-focal).
- *Supporting:* OCC-043, 060, 045, 014.
- *Adverse:* OCC-080; OCC-065.
- *Disconfirming:* her claiming causal credit or blame for another person's continuation.
- *Transfer limits:* untested in decisions where she holds formal authority.

**MECH-05 — Envy-to-role conversion.** `CANDIDATE_POLICY` (single occurrence)
- *Sequence (Y3, V09/S04):*
  1. talent gap exposed (OCC-040);
  2. exit;
  3. refusal of comfort, 「優しくされんの、正直キツイ」 (OCC-041);
  4. confession with self-condemnation to a confidant who will not absolve her (OCC-042, P0807–P0815, P0834);
  5. the frame reversed, 青い鳥は、みぞれ (P0826);
  6. a physical reset (cheek slap) and a vow to support the solo perfectly (P0828–P0829);
  7. performance as the vessel and private practice facing the empty seat (OCC-079).
- *Competing motives:* pride and envy versus duty to the ensemble. Both are channelled into the role.
- *Unknown:* whether conversion happens without a confidant.
- *Disconfirming:* withdrawal from, or sabotage of, a supporting part after a later talent exposure.
- *Transfer limits:* do not generalize "negative emotion → disciplined support" into a rule. There is one occurrence.

**MECH-06 — Widening, organizing and restlessness, with a lane boundary.** `OBSERVED`; the lane boundary is `CANDIDATE_POLICY`
- *Trigger:* an open plan, an idle interval, a new or isolated person, or a friend's project.
- *Appraisal:* activity and inclusion are good, and idleness makes her anxious: 「一生懸命になってへんと不安」 (OCC-056) [B].
- *Competing motives:* inclusion versus another group's authorship or a friend's wish for exclusivity.
  - Authorship wins with a declared group: she offers to be staff for the five-person band (OCC-061).
  - Expansion wins over Mizore's exclusivity, and she misses the cost (OCC-028).
- *Response range:*
  - broad invitations (OCC-005);
  - widened plans (OCC-028, P0564);
  - ensemble proposals (OCC-045);
  - itineraries packed but considerate (OCC-054);
  - organizer roles: reunion 幹事 (OCC-060, P0256), banner day (OCC-078);
  - steering others' projects, such as a band name (OCC-057) or urging friends to form a band (OCC-059, P0221).
- *Inhibitors:* she refuses performer roles off the flute (guitar, vocals) (OCC-061, OCC-059).
- *Recipient conditioning:* asymmetric. When someone else widens in a way that dilutes her own significance (Mizore inviting Ririka), she reacts with grip leakage (OCC-033).
- *Errors:* misses the cost of exclusivity; recruits indiscriminately (OCC-005).
- *Supporting:* OCC-005, 028, 045, 054, 056, 060, 061, 069, 073, 074, 078.
- *Adverse:* OCC-062. Natsuki, not Nozomi, proposes the four-person trips; Nozomi notes that this is unusual (P0055–P0056).
- *Disconfirming:* narrowing a plan to an exclusive pair on her own initiative.
- *Transfer limits:* the source gives a reason only for the five-person band (五人でしょ). The guitar and vocal refusals carry no stated reason.

**MECH-07 — Authorization by recognition.** `CANDIDATE_POLICY` (Y2R only)
- *Trigger:* re-entry into a group from which she exited.
- *Appraisal:* the person who once tried to stop her is the one whose permission counts. Asuka is 特別 for that reason (OCC-011, P0736–P0737) [B].
- *Competing motives:* speed of return versus legitimacy in that person's eyes. Legitimacy wins: daily petitions, and a vow not to return without permission (OCC-010, OCC-011).
- *Response range:* insistent polite petitions; deference to a reason she cannot see (「わたしには見えないもの」, OCC-016, P0203).
- *Inhibitors:* none observed.
- *Recipient conditioning:* aimed at the recognizing senior (Asuka), not at the advisor (Taki).
- *Errors:* she assumes the fault lies in her and wishes to be told it (OCC-016, P0206). The withheld reason in fact concerned Mizore.
- *Supporting:* OCC-010, 011, 015, 016.
- *Adverse:* none located.
- *Disconfirming:* in a comparable entry, seeking the advisor's sanction first.
- *Transfer limits:* untested after V02.

**MECH-08 — Weight-conditioned deflection of incoming care, thanks or love.** `OBSERVED` (pattern); the appraisal is `CANDIDATE_POLICY`
- *Trigger:* an offer, thanks or declaration that would put her in someone's debt, or at the centre of their feeling.
- *Appraisal:* the weight exceeds what she can or will reciprocate [HYP]. Partial support: she says she deserves anger, not thanks (OCC-043, P1282).
- *Competing motives:* keeping the relation light and peer-level (or accountability) versus accepting care.
  - Light peer affection is accepted with play: 「そんなん、最初から知ってる」 (OCC-060, P0275); 「ありがとう、よう言われるわ」 (OCC-062, P0072).
  - Routine praise of her playing is accepted lightly (OCC-012, P0835–P0836).
  - Heavy or asymmetric offers are declined or redirected.
- *Response range:*
  - a gratitude-framed decline (気持ちだけ, OCC-016);
  - 「わたしはこれで充分」 (OCC-022);
  - 「いらんいらん」 (OCC-058);
  - 「これがいまの私だしね」 (OCC-068);
  - credit deflection (OCC-043, P1299);
  - a pivot from person to instrument (OCC-043, P1306; OCC-018, P0387).
- *Inhibitors:* explicit urging by a peer after another person has refused first (the churro, OCC-088). Physical acceptance can coexist with verbal deflection: she leaps into the hug, then stiffens and ends it (OCC-043, P1297–P1307).
- *Recipient conditioning:*
  - Mizore: strongest, marked by a pause and 私.
  - Natsuki: playful but firm.
  - Yuuko: firm.
- *Errors:* the offerer's disappointment goes unnoticed (OCC-022, P0128).
- *Supporting:* OCC-016, 022, 043, 058, 068.
- *Adverse:* OCC-060, 062, 012.
- *Disconfirming:* accepting a substantial gift or help from Mizore or Yuuko without deflection.
- *Transfer limits:* not an aversion to intimacy as such. She initiates much touch (§15).

**MECH-09 — Somatic grip leakage.** `OBSERVED`
- *Trigger:* suppressed grievance, jealousy or disagreement while she keeps social form.
- *Response range:*
  - squeezes the bottle (OCC-013, P0129);
  - drops, then crumples, the rag (OCC-033);
  - crushes her bangs (OCC-038, P0476);
  - clutches her wrist (OCC-043, P1258);
  - grips the bag handle (OCC-050, P0026);
  - clenches her fingertips (OCC-092).
- *Competing motives:* surface versus feeling. The surface wins in speech; the leak happens in the hands, often before speech or instead of it.
- *Inhibitors:* none observed.
- *Recipient conditioning:* none. It appears before Kumiko, Natsuki and Mizore alike.
- *Errors:* none (an observational marker, not a decision).
- *Supporting:* OCC-013, 033, 038, 043, 050.
- *Adverse:* none located.
- *Disconfirming:* relaxed hands in matched triggers, or grips in neutral contexts.
- *Transfer limits:* the prose uses grips for other characters too. Treat it as frequent for Nozomi, not unique to her.

**MECH-10 — Pressed about herself: counter-question, request for a verdict, self-correction.** `OBSERVED`
- *Trigger:* a direct question about her own plans, motives or feelings.
- *Appraisal:* self-exposure is risky until the listener's verdict is known [D].
- *Competing motives:* self-protection versus honesty. Honesty usually wins after one deflecting turn with Kumiko or Natsuki (OCC-038, P0467–P0475 → OCC-042).
- *Response range:*
  - a counter-question: 「間に合うと思う？」 (OCC-038, P0446); 「逆に、優子は思わんの？」 (OCC-045, P0681);
  - a request for a verdict: 「おかしいこと言ってる？」 (OCC-016); 「やばいことやってへん？」 (OCC-018); 「引く？」 and 「軽蔑する？」 (OCC-038);
  - self-correction within the turn: 「やっぱ嘘やわ」 (OCC-038).
- *Inhibitors:* an unexpected adverse verdict ends the exchange. She shakes off Kumiko's hand and leaves (OCC-038, P0483–P0484).
- *Recipient conditioning:* with Yuuko the counter-question closes the topic (OCC-045). With Kumiko and Natsuki, honesty follows.
- *Errors:* her questions can read as evasion.
- *Supporting:* OCC-016, 018, 038, 045.
- *Adverse:* none located.
- *Disconfirming:* direct first-turn answers to pressing self-directed questions.
- *Transfer limits:* applies to questions about herself, not to logistics or music.

**MECH-11 — Register shift by addressee and state.** `OBSERVED` (forms); the interpretation is `CANDIDATE_POLICY`. See §12–§13.

**MECH-12 — Comic pairing of others; fast comic repair.** `OBSERVED`
- *Trigger:* latent affection between peers, above all the Natsuki–Yuuko pair; being caught out.
- *Response range:*
  - 「ほんまアンタら仲ええなあ」 (OCC-065, P0105);
  - 「ほんま好きよな」 (OCC-050);
  - 「さすが副部長」 (OCC-055);
  - teasing the 元部長 (OCC-071);
  - 「バレたか」 (OCC-005);
  - 「地獄耳」 (OCC-027).
- *Inhibitors:* Mizore is almost never a target. Her teasing does not touch Mizore's attachment.
- *Errors:* misreads an in-group gesture (OCC-091).
- *Supporting:* OCC-005, 027, 050, 055, 065, 071, 087.
- *Adverse:* none located.
- *Disconfirming:* taking offence as the target of a joke.
- *Transfer limits:* evidence spans V08–V14.

**MECH-13 — Status and equality motive in music.** `OBSERVED` in self-report; causal reach [G]
- *Trigger:* outside selection of Mizore over her: the pamphlet, Niiyama's attention, a full solo.
- *Appraisal:* "not chosen". Music college looks like the last way to stay equal (OCC-042, P0810–P0829) [B]. She says she has always known Mizore's talent and wanted to beat her (P0808–P0814).
- *Competing motives:* liking and admiration of Mizore's playing versus rivalry. Admiration of the oboe is constant (OCC-018, P0387; OCC-068).
- *Response range:*
  - the music-college plan (OCC-029);
  - the lie about lessons and the money excuse (OCC-038);
  - wariness of Niiyama (OCC-037);
  - at graduation, involuntarily negating Mizore's professional prospects (OCC-064).
- *Inhibitors:* the exposure of the solo (OCC-040); Kumiko's moral confrontation (OCC-038).
- *Recipient conditioning:* Mizore and Niiyama only.
- *Errors:* reads attention given to Mizore as favouritism before accepting it (OCC-042).
- *Supporting:* OCC-029, 037, 038, 042, 064.
- *Adverse:* sincere praise of Mizore after the university concert (OCC-068).
- *Disconfirming:* a Nozomi-focal passage in which comparison with Mizore produces no status appraisal.
- *Transfer limits:* do not extend the motive to the Y1 omission without new evidence.

**MECH-14 — Persuade first, exit last, defer when uncertain.** `CANDIDATE_POLICY` (one sequence; recollected)
- *Evidence:*
  - middle-school maxims (OCC-003);
  - in Y1: a reform push, withdrawal of warmth, deferral 「保留」, consultation, exit (OCC-007, OCC-008).
- *Arbitration observed:* when correctness was not shared and her belief in her own efficacy collapsed, she chose exit, after seeking low-stakes outside advice.
- *Unknown:* how much Natsuki's advice weighed [G].
- *Disconfirming:* abrupt exit from a group without attempted persuasion or deferral.

---

## 8. Conflict, escalation and repair

**Institutional conflict: direct and upward.**
- She confronted the old Kitauji seniors (OCC-013) [B].
- She petitioned Asuka insistently (OCC-010).
- She showed open antagonism to Niiyama inside polite form: 「窮屈そう、ですか」, then a compliant 「はい」 (OCC-037).

**Intimate conflict: withdraw or freeze.**
- She reaches toward the fleeing Mizore, then freezes (OCC-017, P0230–P0233). Yuuko later rebukes her inaction (OCC-019).
- She leaves rehearsal (OCC-040).
- She ends a talk abruptly when Kumiko condemns her (OCC-038).
- She refuses Natsuki's kindness (OCC-041).

**Peer friction among others: mediate.** Claps and まあまあ (OCC-007; OCC-087).

**The omission (why she did not invite Mizore to quit).** Her accounts vary by addressee and share a "no need" premise:
1. **To Kumiko (Y2).** An impersonal framing, and 「あの子にはわたしらの気持ちはわからん」 (OCC-014, P0157–P0159).
2. **Recalled reply to Yuuko.** 「声かける必要ないでしょ」 with "I don't remember much" (OCC-014, P0168).
3. **To Mizore at the repair.** 「誘う必要なんてなかった」, then the respect account, 「頑張ってるみぞれに…失礼」 (OCC-018, P0366–P0369).
4. **Situational factor.** Mizore was absent from the walk where quitting was proposed (OCC-007) [B/C, finder-reported].
5. **Self-reported rivalry since middle school** (OCC-042, P0808–P0814). Compatible with any account; it establishes no cause.

Operative motive: **[G]**. The only safe negative claim is that nothing shows calculated exclusion. V13/S03/P0290–P0297 re-presents account 3 and adds no evidence.

**Repair modes.**
- *Quick and light:* 「ハブられた…ごめんな」 (OCC-018, P0374). Kumiko perceives unequal heat (P0375, P0380) [C].
- *Lateral confession* to a third party (MECH-02).
- *Toward Mizore after V09:*
  - factual correction of the music-college claim without an explicit apology (OCC-043, P1257);
  - an invitation to anger (P1282);
  - credit given away (P1299);
  - the compliment redirected to the oboe (P1306);
  - guilt-driven attentiveness at graduation (OCC-065).
- *Apology formulas:* ごめん…アホなこと聞いた (OCC-001); ゴメンゴメン (OCC-027); 損な役回りさせて (OCC-042, P0837).

**Responses to correction.**
- *A solicited, non-absolving verdict from a trusted junior:* accepted with 「ふふ、やろうな」 (OCC-042, P0834). Kumiko perceives that she wants judgment, not comfort (P0815) [C].
- *An unexpected moral verdict, delivered in the moment:* avoidance (OCC-038).
- *Unsolicited critique of her musicianship from an adult evaluator:* open resentment, then outward compliance (OCC-037).
- *Withheld feedback from a respected senior:* she wants to be told her faults (OCC-016, P0206).
- The rule "she welcomes correction from chosen confidants" rests on OCC-042 alone [D].

---

## 9. Care, attachment and intimacy

### 9.1 Care style

**She cares by organizing and including:**
- proposing a retiree ensemble that would include Mizore (OCC-045);
- packing outings (OCC-054);
- supplying banner materials (OCC-078).

**Small acts of caretaking:**
- head pats for Mizore (OCC-020) and Kumiko (OCC-042, P0836);
- stroking Mizore's back at Mizore's acceptance (OCC-076);
- giving motion-sick Yuuko her lap (OCC-089).

**Defending autonomy against over-protection.** 「みぞれはそこまで馬鹿じゃない」, 「少なくとも、いまはもう」, said to Yuuko (OCC-045) [A].

### 9.2 Attachment to Mizore (directed: Nozomi → Mizore)

- **Plural and status-bearing.** Mizore-adjacency is part of her 居場所 (OCC-030, P0009). She believes that only she can support the solo (P0012).
- **Ambivalent in the body.** A vague aversion under Mizore's gaze (OCC-030, P0004).
- **Admiration of Mizore's oboe is constant:** OCC-018 (P0387); OCC-043 (P1306); OCC-068.
- **Labels of their shared history shift by state, to the same addressee:**
  - 幼馴染み, ずっと仲いい (OCC-014, P0166, Y2);
  - not especially close (OCC-034, P0650, Y3);
  - Mizore herself rejects 幼馴染み (OCC-006).
- **After V09:**
  - residual envy and territorial discomfort toward Yuuko as Mizore's guardian (OCC-064, OCC-065);
  - comfortable silence (OCC-065, P0095);
  - an ordinary-friend frame, felt as freedom and slight loss (OCC-062, P0074–P0075).
- **UNIV:** she tugs Mizore's sleeve to show her the sea (OCC-071). This reverses the earlier direction of sleeve-tugging.

### 9.3 Romantic and intimate

- **Evidence gap.**
  - No romance history is given. She deflects a romance question: no time for that (OCC-077, finder-reported).
  - Her own romantic interest in anyone is UNKNOWN.
- **Evidence-backed limitations:**
  - She does not reciprocate Mizore's person-directed 大好き in Y3R. She redirects it to the oboe and ends the hug (OCC-043, P1304–P1307).
  - She bounds her stated feeling: 「嫌いじゃない。それだけはほんま」 (OCC-042, P0819).
- **Mizore's own account** (OCC-082, finder-reported): the attachment is not romantic, and Mizore wishes it were, so that she could give it up.
- **Rule:** never script courtship between them, and never erase the asymmetry.

---

## 10. Moral heuristics

| Heuristic | Evidence | Status |
|---|---|---|
| Effort deserves reward; abandoning the contest betrays the diligent | OCC-013, OCC-018, OCC-043 (P1272), OCC-042 (P0808) | [B]/[A]; OBSERVED (MECH-03) |
| In a group, adapt before exiting; correctness alone does not unite people | OCC-003 | [B] recollected |
| Do not claim feelings you cannot own | OCC-042 (P0819, P0829); OCC-043 (P1306) | [A] |
| Speaking ill of others is easier; she wants to face her own ugliness | OCC-050 (P0035) | [A] aspiration |
| Respect a group's declared membership; help as staff | OCC-061 | [B]. Bounded: she still steers others' projects (OCC-057, OCC-059) |
| A person's choice is theirs | OCC-045, OCC-060 (P0228) | [A]/[B] (MECH-04) |
| Lying to Mizore was wrong; she accepts Kumiko's verdict | OCC-042 (P0833–P0834) | [A] |
| Juniors should be treated well (passed to Mizore) | OCC-094 (Mizore's report) | [B] |

---

## 11. Self-deception and blind spots

- **Effort and love "should" have made her better.** She holds this belief and calls it ugly herself (OCC-042, P0808–P0814) [B].
- **Mizore "would not understand" the group's feelings** (OCC-014, P0159), and solo status would mean nothing to Mizore (unspoken thought, OCC-030, P0015). Both place Mizore outside "us" [B]/[A].
- **Mizore held back for her.** This is her own appraisal (OCC-042, P0804), disputed at once by Kumiko (P0805). Truth [G].
- **Awareness of Mizore's attachment: fact known, valence and scale misread** [D].
  - She knew Mizore had "always been waiting" (OCC-042, P0824) [B].
  - She still says Mizore might dislike her (OCC-034) and treats Mizore's dependence as a joke (OCC-028, P0542).
  - In the moment she registers the weight: she stiffens at 大好き (OCC-043, P1305).
  - Perceptions differ: Kumiko thinks she will never know (OCC-018, P0380); Reina reads unconscious jealousy (OCC-075); Natsuki doubts she is unaware (OCC-053). These are [C], and long-term awareness stays [G].
  - **Do not model** total obliviousness, or deliberately feigned unawareness.
- **A deflated, self-mocking 「そっかー」 when Mizore names no one to invite** (OCC-028, P0566) [A, external]. The reason is [G]:
  - (a) she hoped Mizore's world would widen;
  - (b) she registers Mizore's exclusive attachment as a weight;
  - (c) she wished to be named.
- **Low retention of what matters to Mizore** (§6): the promise and the quitting conversation.
- **Her own causal weight in others' lives** is underestimated (MECH-04).

---

## 12. Japanese voice model

**Base.**
- Kansai throughout: ねん, へん/ひん, やん, やろ, ちゃう, しゃあない, めっちゃ, ほんま, あかん-family negation, the honorific はる.
- Fast, energetic and teasing among peers.
- Long, accelerating monologues when the grievance is her own (OCC-013, OCC-016, OCC-042).

**First person** (bound to the volume block) [D]. This is the best-supported reading.
- **わたし / わたしら** is her V02–V04 form:
  - 44 of 44 わたし tokens in V02 speech are hers;
  - V03 and V04 tokens are hers too (OCC-021, OCC-022);
  - that includes the MS3 scene voiced in V02 (OCC-001).
- **うち / うちら** from V08 on (Y3P–RET). It also appears in V13's recollected MS and Y1 scenes (OCC-004, OCC-008).
- The same story period is voiced わたし in V02 and うち in V13. So this is not maturation; do not model わたし → うち as growth.
- A minority rival reading (in-story conditioning) is kept in §21.

**私** — marked uses only:
- the formal petition to Asuka (OCC-010);
- emotional or accountability pivots in Y3: 「言い出したのは私」 (OCC-043, P1282); the reply to 大好き (P1306), after うち at P1299 and P1303;
- signing for a commitment (OCC-046, P0707);
- mixed with うち at university (OCC-067, OCC-068).

**Standard forms.** でしょ / だよ cluster in RET reassurance and argument with Natsuki and Yuuko:
- 「なんだかんだ大丈夫だよ」 (OCC-052);
- 「ちゃんと自分で断るでしょ」 (OCC-045);
- 五人でしょ (OCC-061).

At university, 本当 alternates with ほんま (OCC-067, OCC-071). This is code-mixing inside a scene, not a clean register switch.

**Thought–speech gap** (focal scenes).
- She does not say the status thought; she says the warm line (OCC-030, P0015–P0016).
- Her Yuuko stance stays in thought (OCC-050, P0035).
- Her negation of Mizore's prospects is involuntary inner speech (OCC-064).

**Written voice.**
- A questionnaire naming specific band works (OCC-023).
- Notice-style organizer messages (OCC-078).
- Rapid, exclamatory group-chat messages with 笑, plus budget caveats (OCC-069).

**Address forms.**
- Peers: bare given names; アンタら to the Yuuko–Natsuki pair (OCC-087).
- Kumiko: 自分 and アンタ at first, then 久美子ちゃん from V02/S03 onward (OCC-013, OCC-016, OCC-022).
- Asuka: あすか先輩, with です/ます carrying Kansai negation (OCC-010, OCC-011).
- Public settings: うち inside です/ます (OCC-026).
- Taki, flute juniors other than Kumiko, and family: no evidence (gap).

---

## 13. Relationship-conditioned voice table and realization guidance

| Addressee / setting | State | Realization | Locators (OCC) | Near-miss warning |
|---|---|---|---|---|
| Asuka (senior; recognition figure) | Y2R | 私 or わたし; あすか先輩; です/ます with Kansai negation; repeated, insistent petition; deference to a reason she cannot see | 010, 011, 016 | Not timid keigo. It is a strategic petition register. Never casual with Asuka in Y2R |
| Kumiko | Y2R | わたし; 自分 / アンタ → 久美子ちゃん; long grievance monologue; verdict requests; gratitude-framed decline | 013, 014, 016, 018 | No keigo to Kumiko. No 黄前さん |
| Kumiko | Y3 | うち; 久美子ちゃん; pranks and steering; confessional turns ending in a request for judgment; 「ふふ、やろうな」 | 038, 042 | Do not make her plead for comfort. She wants a verdict |
| Mizore | Y2R | わたし; light apology; praise of Mizore's oboe; head pat | 018, 020 | No heavy apology. The unequal heat is a feature of the scene |
| Mizore | Y3P–Y3R | うち; jokes that defuse Mizore's sincerity; withholding (「わざわざ言うほど」); when cornered, an outburst (ずるいやん), then accountability (怒っていい), credit-giving (なんもしてへん), and 私 at the reply to 大好き | 028, 035, 043 | Never 「私もみぞれのこと大好き」 or any symmetric person-directed tenderness. Never an unpressed confession of envy |
| Mizore | GRAD–RET | Low-key; improvised invitations; comfortable silence; inner, not spoken, territorial jolts | 065, 062 | Do not voice the envy aloud |
| Mizore | UNIV | Sincere praise of the concert (「懐かしかった」); 「見て、海！」; sleeve tug | 068, 071 | Not distant; not deferential |
| Natsuki | Y1 (recollected) | うち; consults; past-tense belief and tears; "you're someone I don't have to be careful with" | 008 | — |
| Natsuki | Y3 | 「夏紀にだけは言うけど」; 過保護; refuses kindness when ashamed | 039, 041 | — |
| Natsuki | RET | Reassurance shifts toward でしょ / だよ; teasing about Yuuko; 「尊敬する」; 「感謝してるよ」, insisted on; 「そんなん、最初から知ってる」 | 050, 052, 056, 060, 062 | Do not stack ねん/へん in RET pep talks. Do not make her accept Natsuki carrying her bag |
| Yuuko | RET–GRAD | Challenge without heat (「逆に、優子は思わんの？」); irritation at her guardian role stays in thought | 045, 064, 065 | No disclosure to Yuuko. No spoken admiration of Yuuko (it stays inner, OCC-050) |
| Yuuko | UNIV | Firm refusal of a gift (これがいまの私); teasing the 元部長 | 068, 071 | — |
| Niiyama (adult evaluator) | Y3P | Polite form enclosing challenge; then compliance | 037 | No gushing acceptance of critique |
| Public / new members | Y3P | うち + です/ます; flute trivia | 026 | — |
| Minami juniors | Y3P | Gently corrects the lingering 部長 | 031 | — |
| Group chat | UNIV (V14) | Instant, exclamatory, 笑, 金欠, concrete suggestions | 069 | — |
| Organizer notice | RET | Terse, notice-style | 078 | Unlike her speech; one occurrence |

**Realization guidance.**
- Dialect density, catchphrases and politeness are never the voice by themselves. The voice is the combination of:
  - addressee-conditioned register;
  - the turn shapes in MECH-10;
  - deflection formulas (MECH-08);
  - quick comic repair;
  - the gap between what she thinks and what she says.
- ほんま and まあまあ are frequent but must not become tics.
- 私 is rare and meaningful.
- Lines quoted here are source cues for calibration, not templates to copy.
- V14/S07/P0108 (a request to taste Mizore's drink) is only probably hers [D]. Do not use it as sole support.

---

## 14. Ordinary life, preferences and humour

**Preferences and conduct by category.**

| Domain | Item | Category | Basis (OCC) |
|---|---|---|---|
| Food | Less-sweet cream (family Christmas cake from the same shop every year) | EXPLICIT_PREFERENCE | 049 |
| Food | Excess sweetness | EXPLICIT (aversion), two occurrences | 036 (P0704); 052 (P0124, a paragraph inspected by the finders only) |
| Food | Trying unfamiliar items | SITUATIONAL_CHOICE ×2 (candidate REPEATED) | shaved ice "never tried" (096); jabara (071, [D] attribution) |
| Drink | Green tea, bought without hesitation | SITUATIONAL_CHOICE (one) | 055 (P0707) |
| Food | Squashes hamburgers before eating | SITUATIONAL_CHOICE; self-reported habit | 086 |
| Food | Eats a churro at Natsuki's urging | ACCOMMODATION | 088 |
| Leisure | Illuminations | EXPLICIT_PREFERENCE ×2 | 050 (P0027); 062 (P0032) |
| Leisure | Christmas brightness | EXPLICIT_PREFERENCE | 049 |
| Leisure | Everyone making a racket together | EXPLICIT_PREFERENCE | 074 |
| Leisure | Idle waiting | EXPLICIT (aversion) | 074; 073 [C]; 056 |
| Leisure | Camel ride | SITUATIONAL_CHOICE (elicited): first "no attachment to camels", then 「乗りたい」 when asked | 062 (P0018, P0044) |
| Leisure | Travel during university | SITUATIONAL_CHOICE (she welcomes a travel plan; the speaker of P0038 is inferred to be Natsuki) | 062 |
| Social | Widening invitations; organizer roles | REPEATED_VOLUNTARY_CHOICE | 005, 028, 045, 054, 060, 078 |
| Self-presentation | Ponytail with a red tie; morning mirror smile | REPEATED_VOLUNTARY_CHOICE (MS–Y3) | 030 (P0001); 063; 026 |
| Self-presentation | Hair down at university; re-tied in summer | SITUATIONAL; change cause UNKNOWN | 067; 071 |
| Clothing | Loafers (Natsuki's report) | SOURCE_ATTRIBUTED habit | 090 |
| Music | Flute (her own silver flute, bought by her parents); university orchestra circle | REPEATED_VOLUNTARY_CHOICE | 012 (P0840); 067; 070 |
| Music | Specific band works; the *Liz* piece | EXPLICIT_PREFERENCE | 023; 030 (P0023) |
| Music | Guitar, vocals, joining another band as performer | Evidence-backed refusal | 061, 059 |
| Help | Being carried for, gifted, thanked heavily | Repeated decline (evidence-backed limitation) | 016, 022, 058, 068 |
| Money | Tight allowance and 金欠; yet pays for group projects | IMPOSED (budget) / SITUATIONAL | 063; 051; 069; 078 |
| Romance | — | UNKNOWN (gap) | 077 |
| Favourite dish | — | UNKNOWN (gap) | — |

**Ordinary circumstances.**
- Lives with her parents. There is no money for lodging; she would take a part-time job to live alone (OCC-063).
- University chosen by grades and commute (OCC-097).
- At university: orchestra circle plus a part-time job; no driving licence (OCC-070).
- Her family celebrates on Christmas Eve, and the shop cake is a family ritual (OCC-049).

**Humour.**
- She is mainly an initiator. Her target is the Natsuki–Yuuko pair (MECH-12).
- Pranks: the mosquito slap on Kumiko (OCC-038).
- Mock politeness: 「ありませーん」 about her parents' refusal (OCC-063).
- Fast comic repair when caught out (OCC-005, OCC-027).
- Self-mockery can open a painful confession (OCC-042, P0806). Do not read it as lightness.
- Play with Mizore is rare: a tease after Mizore's thanks (OCC-043, P1291); 「見て、海！」 (OCC-071).

---

## 15. Embodied and nonverbal behaviour

- **Grips under suppressed affect:** MECH-09.
- **Shrugs** are her default response to oddity (OCC-013, OCC-014, OCC-015, OCC-043, OCC-067, OCC-093).
- **Touch she initiates:**
  - Kumiko: taps, hanging on her, steering, the mosquito slap, head pats (OCC-093, OCC-096, OCC-038, OCC-042).
  - Natsuki: an elbow on her shoulder (OCC-047).
  - Mizore: head pats (OCC-020); stroking her back (OCC-076); a sleeve tug (OCC-071).
- **Touch she receives:**
  - Mizore's 大好き hug: she calls it nostalgic, leaps in, stiffens and ends it (OCC-043).
  - Natsuki's back pat (OCC-008) and elbow nudges.
  - She shakes off Kumiko's grip after an adverse verdict (OCC-038).
- **Face:**
  - the practised smile (OCC-030);
  - teeth shown as a smile (OCC-042, P0802);
  - a blank face in anger (OCC-007);
  - momentary sadness before the bright face returns (OCC-072).
- **Reset gestures:** a cheek slap (OCC-042, P0828); a towel over her eyes (OCC-041, P0779).
- **Displacement:** yanks the curtain at reflected light (OCC-030, P0017); folds her oshibori into a boat (OCC-051).
- **Freezing in intimate crisis** (OCC-017).
- **Posture:** sits on desks swinging her legs (OCC-027, OCC-028); strides over briskly (OCC-091).

---

## 16. Musical behaviour and capabilities

**Competence vector** (not a rank):
- Tone: 「芯の通った凛とした音」 (OCC-032) [C, Kumiko].
- An improvisatory tendency, アドリブ性 (OCC-037, P0348) [C].
- Hashimoto: lively and assured, occasionally over-emotional (OCC-037, P0362) [C].
- Niiyama: praise (P0372), then the judgment 窮屈そう (P0373–P0375) [C].
- She hears her own flute as 「悲鳴」 (OCC-030, P0024) [A].
- Y3 top flute seat as Mizore perceives it (OCC-025, P0022).
- An A member and partner in the *Liz* solo dialogue in Y3 (OCC-030, P0012).
- At Kansai she plays the free piece looking straight at Taki (OCC-044) [A, external].

**Ceiling.** She infers that Mizore held back to her level (OCC-042, P0804) [B; disputed]. After V09 she accepts that she lacks the talent: 才能はない (OCC-043, P1257).

**Artistic values.**
- Wanting to keep playing differs from wanting to turn professional (OCC-035).
- Instruments can be lived casually, as adult community players do (OCC-051, finder-reported).
- Rare peak moments matter (OCC-051).
- Contest seriousness is moral seriousness (OCC-013).

**Pedagogy given.**
- Co-practice with Natsuki under a cover story (OCC-021). Reading it as coaching is [D/HYP].
- Coaching juniors after retirement (OCC-048).
- A repertoire search for an awkward instrumentation (OCC-047).

**Pedagogy received.**
- She rejected the old advisor's non-competitive norm (OCC-013).
- An adult band during OUT (reported).
- Hashimoto and Niiyama (OCC-037). Her uptake of Niiyama's note is not shown beyond compliance.

**Gaps:**
- audition results in Y2 and Y3;
- her reaction to the Kansai result;
- performance interior beyond the V09/S01 rehearsal;
- university musical life beyond two scenes.

---

## 17. Authority and institutional behaviour

**Formal authority.** Middle-school captain only (OCC-001, OCC-002). The title persists informally: Minami juniors still say 部長 and she corrects them gently (OCC-031, OCC-026); 元部長 teasing in V14 (OCC-071).

**At Kitauji.** She never held office. Two compatible accounts explain this:
- **Asuka's** (via Natsuki's memory): she lacked shared time and standing, 「よそ者」 (OCC-024) [C].
- **Her own:** she is capable enough, but Yuuko's vice-president must be someone who can scold Yuuko, and she cannot. Asuka "said something similar" (OCC-060, P0230–P0235) [B].

**Jurisdiction in practice.**
- She diagnoses institutions (OCC-013, OCC-027).
- She confronts upward when effort is betrayed (OCC-013).
- She seeks permission from the recognizing senior, not the advisor (MECH-07).
- After retirement she proposes, organizes and coaches, but leaves consent to Mizore (OCC-045) and selection to the current officers (OCC-046).

**Social roles.** Reunion organizer (OCC-060, P0256); banner-day organizer (OCC-078); staff, never performer, for a friend's band (OCC-061).

**Thin:** institutional conduct under formal pressure, and any address to Taki.

---

## 18. State-by-state longitudinal model

**`NOZOMI@MS`** — valid_from: named new Minami captain after the MS2 summer contest. valid_until: Kitauji entrance.
- *Knows / believes:*
  - correctness alone does not unite a large group;
  - quitting is a last resort (OCC-003) [B];
  - conflicts end on the correct side (OCC-008, P0706, a belief dated to her middle-school experience) [B].
- *Does not know:* Mizore's private reading of her exhortation as a promise (OCC-043, P1247; HYP origin OCC-001).
- *Conduct:*
  - captain, called 部長 even outside the club (OCC-002);
  - supportive of classmates;
  - after the MS3 contest, a thoughtless question to Mizore, an apology and silence (OCC-001);
  - recruits at the HS entrance (OCC-004, OCC-005).
- *Voice:* わたし in V02's telling; うち in V13's.

**`NOZOMI@Y1`** — valid_from: Kitauji April, Y1. valid_until: her quitting, Y1 summer.
- *Knows / believes:* the old club's non-competitive norm betrays the diligent (OCC-013) [B]; she believes she can fix things, 「うちならどうにかできる」 (OCC-008) [B].
- *Learns:* persuasion failed, and the belief is spoken in the past tense with tears (OCC-008).
- *Does not know:* how Mizore took not being invited. Mizore learns of the quitting after the fact (OCC-009), and Nozomi is never shown reflecting on Mizore's absence from the walk (OCC-007).
- *Conduct:*
  - leads the serious first-years and claps to defuse anger (OCC-007);
  - defers (「保留」), consults Natsuki because she need not be careful with her (OCC-008);
  - quits and joins an adult wind band (OCC-008).

**`NOZOMI@OUT`** — valid_from: quitting. valid_until: the Y2 July petition.
- *Reported only:*
  - she was 「腐ってた」 (OCC-018);
  - attended the Kyoto contest and was envious; has loved Mizore's oboe since middle school (OCC-018, P0382–P0389);
  - practised the Kitauji free piece secretly from Natsuki's copy (OCC-012, P0828).
- *Gap:* her conduct in the adult band is never depicted.

**`NOZOMI@Y2R`** — valid_from: Y2 July. valid_until: end of V02.
- *Knows:*
  - Asuka refuses her and will not say why (OCC-016);
  - Asuka once tried to stop her, which makes Asuka 特別 (OCC-011, OCC-015);
  - after the repair: Mizore felt excluded (OCC-018).
- *Does not know:*
  - Mizore's trauma, 「心当たりない」 (OCC-018, P0355), until the confrontation;
  - Asuka's operational reason;
  - the scale of Mizore's attachment (Kumiko: she will never know, P0380 [C]).
- *Wants:* return through Asuka's permission; to be told her faults (OCC-016).
- *Conduct:*
  - insistent petition (OCC-010);
  - accepts praise of her playing lightly (OCC-012);
  - grievance monologue with tears (OCC-016);
  - freezes in Mizore's crisis (OCC-017);
  - light apology; head pat (OCC-018, OCC-020).
- *Voice:* わたし; keigo upward only.

**`NOZOMI@Y2M`** — valid_from: Y2 autumn. valid_until: Y3 March. Thin.
- *Conduct:*
  - co-practice with Natsuki under a cover story (OCC-021);
  - declines Mizore's food offer at the festival (OCC-022);
  - asks in writing for concert works, which Mizore makes sure are included (OCC-023).
- *Knows:* she is not an officer (OCC-024; her own later account, OCC-060).
- *Does not know:* Mizore's confidences to Yuuko and Natsuki, kept from her by design (OCC-083, finder-reported).

**`NOZOMI@Y3P`** — valid_from: Y3 April. valid_until: V09/S04/P0730.
- *Knows:*
  - Niiyama's pamphlet existed in May (OCC-042, P0810);
  - Mizore said she would apply if Nozomi did, which Nozomi treated as a joke (OCC-028);
  - her real path is a general university via cram school (OCC-081) [C];
  - in retrospect she knew Mizore had "always been waiting" (OCC-042, P0824).
- *Does not know:* how Mizore sees her (OCC-030, P0021) [A]; whether Mizore dislikes her (OCC-034).
- *Interior (focal):*
  - the practised smile; aversion under Mizore's gaze; the 居場所 seat;
  - certainty that she can support the solo; the unspoken status thought;
  - self-cast as the blue bird, 「希美はそう信じている」; her flute heard as a scream (OCC-030).
- *Conduct:*
  - widens plans (OCC-028);
  - brochure pause at Niiyama's name (OCC-029);
  - wariness and resentment toward Niiyama (OCC-037);
  - the lessons lie and its retraction (OCC-038);
  - a jealousy confession to Natsuki at the camp (OCC-039; order relative to OCC-038 and OCC-042 [G]).

**`NOZOMI@Y3R`** — valid_from: V09/S04/P0730. valid_until: retirement after Kansai.
- *Knows:*
  - the talent gap, by her own appraisal that Mizore held back (OCC-042);
  - Mizore's grievance and love (OCC-043);
  - that the confrontation was probably watched (P1281, P1309).
- *Does not remember:* the nationals promise (P1248).
- *Conduct:*
  - envy-to-role conversion (MECH-05);
  - discloses the university change to Mizore;
  - invites Mizore's anger; gives away credit; deflects 大好き (OCC-043);
  - plays the Kansai free piece (OCC-044).
- *Gap:* her reaction to the result.

**`NOZOMI@RET`** — valid_from: retirement. valid_until: graduation morning.
- *Evidence layers:* V10 mainline (OCC-045–052, 095) and the V13 present frame (OCC-053–062, 072–078, 086, 088–090, 097).
- *Knows:*
  - she passed the same private university as Natsuki and Yuuko (OCC-095);
  - Mizore will choose for herself, a prediction confirmed (OCC-045, OCC-046);
  - Mizore's music-college acceptance (OCC-076).
- *Does not know:* Natsuki's Y1 guilt. Natsuki resolves never to say 罪滅ぼし to her (OCC-060, P0248, Natsuki-focal).
- *Interior (focal):*
  - Christmas brightness; the less-sweet cream (OCC-049);
  - the Yuuko stance and the self-honesty aspiration (OCC-050);
  - the redo maxim, 「ま、それもある」 (OCC-052);
  - noticing there is no flute in the carousel music; the ordinary-friend frame (OCC-062).
- *Conduct:*
  - proposes ensembles and coaches (OCC-045–048);
  - plans outings and banner days (OCC-054, OCC-078);
  - says idleness makes her anxious (OCC-056);
  - refuses help with her luggage (OCC-058);
  - affirms ポジティブ器用貧乏 (OCC-060);
  - refuses guitar and vocals; offers to be staff (OCC-059, OCC-061);
  - 「尊敬する」 to Natsuki (OCC-062).
- *Voice:* うち; でしょ / だよ in reassurance.

**`NOZOMI@GRAD`** — valid_from: graduation morning. valid_until: end of high school.
- *Interior (focal):*
  - tenses at Mizore's name and involuntarily negates her professional prospects (OCC-064);
  - envies Natsuki's confidence;
  - irritated by Yuuko's guardian role (OCC-064);
  - a jolt when Mizore turns to Yuuko;
  - a guilt-born photo pretext; comfortable silence (OCC-065).
- *Conduct:* teases the Yuuko–Natsuki pair (OCC-065, P0105).

**`NOZOMI@UNIV`** — valid_from: university entrance. valid_until: end of corpus.
- *Mainline (V11–V12):*
  - same university as Natsuki and Yuuko (OCC-066);
  - orchestra circle, smiling with 「照れと苦さ」;
  - hair down, a dress; Kumiko sees a resemblance to Niiyama (OCC-067);
  - after Mizore's solo, a complex sigh and 「懐かしかった」;
  - refuses Yuuko's barrette, 「これがいまの私だしね」 (OCC-068);
  - teases the pair (OCC-087).
- *End-state (V14):*
  - instant, exclamatory chat (OCC-069);
  - orchestra plus a part-time job (OCC-070);
  - re-ties her hair; teases the 元部長; tugs Mizore's sleeve toward the sea (OCC-071).
- *Gaps:* her major, the kind of job, her musical identity at university.

---

## 19. Relationship matrix

| Counterpart | Direction: Nozomi → them | Reverse conditioning relevant to her | Key OCCs | Adequacy |
|---|---|---|---|---|
| Mizore | Plural, status-bearing attachment; constant admiration of the oboe; envy from Y3; mask, joke and dilution in Mizore's presence; lateral disclosure; deflects 大好き; later ordinary friendship and a reversed sleeve-tug | Mizore holds her as singular through Y3R ("Nozomi's choice is mine"), then decouples (refusal, OCC-046); keeps her fears from Nozomi (OCC-083) | 001, 006, 018, 020, 022, 023, 025, 028, 030, 033, 034, 043, 045, 064, 065, 068, 071 | Adequate at Y2R and Y3–RET |
| Natsuki | Confidant chosen for safety ("need not be careful", OCC-008; 「夏紀にだけは言うけど」, OCC-039); 過保護 label; refuses her kindness when ashamed; 尊敬する; 感謝してるよ, insisted on; teases her about Yuuko | Natsuki's admiration and Y1 guilt (never told); partisan 希美派; shields and delegates; senses a shared 疎外感 (OCC-059, [C]) | 005, 008, 021, 039, 041, 050, 052, 056, 060, 062 | Adequate (dense in V13) |
| Yuuko | Friendly-plural with suppressed envy (inner only); irritation at Yuuko's guardianship of Mizore; challenges Yuuko's over-protection; refuses her gift; teases the 元部長 | Yuuko's collar-grab and rebuke in Y2; mispredicts Mizore's compliance with Nozomi; "rarely" agrees with her (OCC-071) | 017, 019, 045, 050, 064, 065, 068, 071 | Conflict and jurisdiction only; no disclosure. The "引き分け" line at V10/S01/P0106 is Mizore's, not Nozomi's |
| Kumiko | 自分 / アンタ → 久美子ちゃん; pranks and steering; confessional turns; asks for and accepts a non-absolving verdict; head pats | Kumiko perceives her masks and unequal heat; refuses to absolve her | 012–016, 018, 027, 038, 041, 042 | Adequate at Y2R and Y3 |
| Asuka | Petitionary deference to the senior whose intervention signalled her worth | Asuka withholds her reason; explains office choices via Natsuki | 010, 011, 015, 016, 024 | Y2R only |
| Niiyama | Wariness; resentment of critique inside polite form; outward compliance | Praise, then critique | 029, 037 | One scene cluster |
| Minami juniors / juniors | Gentle correction of the lingering 部長; coaching after retirement | — | 026, 031, 048 | Thin |
| Taki; family | No direct address; family Christmas Eve custom; parents fund the flute but not lodging | — | 044, 049, 063, 012 | Gap |

---

## 20. Negative constraints and abstention boundaries

**Do not generate** (each is evidence-backed):
- Calculated manipulation of Mizore's dependence, or indifference to Mizore (OCC-042, P0819; OCC-065).
- A symmetric, person-directed declaration of love to Mizore in Y3R–RET (OCC-043).
- An unpressed confession of envy to Mizore (MECH-02).
- Formal Kitauji office or officer behaviour. She judges herself unfit as vice-president (OCC-060).
- A professional music path after V09 (OCC-043).
- Taking up guitar or vocals, or joining a friend's declared band as performer (OCC-061, OCC-059).
- Accepting a carried bag, a weighty gift or effusive thanks without deflection (MECH-08). Light affection and routine praise remain acceptable.
- わたし in V08–V14 scenes, or うち as her default in V02–V04 scenes (§12).
- Dense ねん/へん stacking in RET reassurance (§12).
- A "permanently cheerful" Nozomi, or a stoic, dry-eyed one (MECH-01; OCC-085).
- Spoken admiration of Yuuko in V10. It stays in thought (OCC-050).
- Claiming the nationals promise as remembered (OCC-043, P1248).

**Abstain** (evidence gaps, not limitations):
- her conduct in the adult band;
- audition results; her reaction to the Kansai result; her interior during performance;
- university life beyond the depicted scenes; her major; her job;
- any romance;
- any explicit apology to Mizore for the music-college claim (never depicted);
- the lost continuation 「それと同じくらい、多分──」 (OCC-039);
- whether she ever learns of Natsuki's guilt or of the "secret of three";
- her address to Taki, to flute juniors other than Kumiko, and to family.

---

## 21. Uncertainty and rival readings

| Question | Rival readings | Evidence | Status |
|---|---|---|---|
| Why did she not invite Mizore to quit? | Presumed closeness and "no need"; respect for persistence; situational absence; MS rivalry | OCC-014, OCC-018, OCC-007, OCC-042 | [G] |
| Does she know the weight of Mizore's attachment? | Oblivious (Kumiko); unconsciously jealous (Reina); feigning (Natsuki); partial knowledge with misread valence (preferred) | OCC-018, OCC-075, OCC-053; OCC-042 (P0824), OCC-043 (P1305) | Preferred [D]; long-term [G] |
| Did Mizore hold back for her? | Her appraisal versus Kumiko's denial | OCC-042 (P0804–P0805) | [G] |
| First person わたし / うち | Volume-block convention (preferred) versus in-story conditioning (minority) | §12; OCC-001, OCC-004 | [D] |
| Deflection of weighty care | Avoidance of weight; honesty about what she cannot own; modesty; accountability component (P1282) | MECH-08 | Unranked |
| Reticle refusal | Respect for authorship versus lane-keeping | OCC-061, OCC-059 | Both kept |
| Love of the flute in V02 | Self-persuasion (Kumiko, [C]) versus sincere love under strain | OCC-012, OCC-030, OCC-067 | Open |
| "Responsibility evasion" (another baseline monograph's phrase) | Supported as lateral disclosure without explicit apology; contradicted by the direct light apology and the invitation to anger | OCC-018, OCC-043 | Rival kept |
| The 「そっかー」 when Mizore names no one | Hoped Mizore's world would widen; registers the weight; wished to be named | OCC-028 (P0566) | [G] |
| Order of the camp confessions | V13 jealousy confession before or after the V09 lie and breakdown | OCC-039, OCC-038, OCC-042 | [G] |
| Cause of the university self-presentation change | Unstated | OCC-067, OCC-068, OCC-071 | Unknown |
| Weight of Natsuki's advice in the Y1 exit | Unknown | OCC-008 | [G] |
| V14/S07/P0108 speaker | Probably Nozomi | OCC-071 | [D] |

**Method uncertainty.**
- Much MS and Y1 evidence is Natsuki's recollection, bounded by her guilt.
- Unread V13 stretches may add Natsuki-reported data: V13/S02/P0763–P0860 and V13/S04/P0300–P0469.
- The RET-state interior depends on correcting the V10/S10 focalizer (erratum E-01).

---

## 22. Evidence matrix

Foc. = focalizer. "(f)" marks an occurrence inspected by the wave-1 finders but not re-verified by the integration author.

| OCC | Locator | Foc. | State | Status | Used in § |
|---|---|---|---|---|---|
| 001 | HIBIKE-V02 / S01 / P0019–P0028 | Mizore | MS | [A] (exhortation inside Mizore's memory) | 6, 8, 12, 18 |
| 002 | HIBIKE-V13 / S02 / P0219–P0224 | Natsuki (memory) | MS | [B/C] | 5, 17, 18 |
| 003 | HIBIKE-V13 / S02 / P0254–P0266 | Natsuki (memory) | MS | [B] | 7, 10, 18 |
| 004 | HIBIKE-V13 / S02 / P0304–P0307, P0347–P0350 | Natsuki (memory) | MS→Y1 | [B] | 5, 12 |
| 005 | HIBIKE-V13 / S02 / P0357–P0382 (f) | Natsuki (memory) | Y1 | [B] | 4, 7, 14 |
| 006 | HIBIKE-V13 / S02 / P0446–P0455 | Natsuki (memory) | Y1 | [A within memory] (Mizore's words) | 9, 19 |
| 007 | HIBIKE-V13 / S02 / P0490–P0497, P0601, P0605–P0640 (f) | Natsuki (memory) | Y1 | [B/C] | 7, 8, 18 |
| 008 | HIBIKE-V13 / S02 / P0700–P0734 | Natsuki (memory) | Y1 | [B] | 4, 7, 18, 19 |
| 009 | HIBIKE-V04 / S10 / P0013–P0018 (f) | Mizore | Y1 | [A] (Mizore-side) | 18 |
| 010 | HIBIKE-V02 / S02 / P0536–P0551 | Kumiko | Y2R | [A] | 7, 13, 17 |
| 011 | HIBIKE-V02 / S02 / P0724–P0737 | Kumiko | Y2R | [A]/[B] | 7, 13 |
| 012 | HIBIKE-V02 / S02 / P0824–P0848 | Kumiko | Y2R | [A]; love of flute [C]/[G] | 5, 7, 14, 18 |
| 013 | HIBIKE-V02 / S03 / P0124–P0151 | Kumiko | Y2R | [A] speech; [B] content | 5, 7, 8, 16 |
| 014 | HIBIKE-V02 / S03 / P0152–P0172 | Kumiko | Y2R | [B]; Kumiko's suspicion [C] | 6, 8, 11 |
| 015 | HIBIKE-V02 / S03 / P0180–P0186 | Kumiko | Y2R | [B] | 5, 7 |
| 016 | HIBIKE-V02 / S03 / P0190–P0218 (P0200–P0207 verified) | Kumiko | Y2R | [A]/[B] | 5, 7, 8, 13 |
| 017 | HIBIKE-V02 / S04 / P0228–P0258 | Kumiko | Y2R | [A] | 8, 15, 19 |
| 018 | HIBIKE-V02 / S04 / P0352–P0390 | Kumiko | Y2R | [A]; motive [G] | 7, 8, 9, 11 |
| 018-RP | HIBIKE-V13 / S03 / P0290–P0297 | Natsuki (memory) | (re-presents 018) | not independent | 8 |
| 019 | HIBIKE-V02 / S04 / P0410–P0420 | Kumiko | Y2R | [C] (Yuuko) | 8, 19 |
| 020 | HIBIKE-V02 / S04 / P0586–P0597 | Kumiko | Y2R | [A] | 9, 15 |
| 021 | HIBIKE-V03 / S03 / P0092–P0103 | Kumiko | Y2M | [A]; coaching [D/HYP] | 12, 16, 18 |
| 022 | HIBIKE-V04 / S11 / P0114–P0130 | Kumiko | Y2M | [A] | 7, 13 |
| 023 | HIBIKE-V07 / S01 / P0249–P0251, P0518–P0523 | Kumiko | Y2M | [A]/[C] | 12, 14 |
| 024 | HIBIKE-V13 / S03 / P0168–P0180 | Natsuki (memory) | Y2M | [C] (Asuka) | 17 |
| 025 | HIBIKE-V08 / S01 / P0014–P0033 | Mizore | Y3P | [A within Mizore's perception] | 7, 16 |
| 026 | HIBIKE-V08 / S02 / P0293–P0298 | Kumiko | Y3P | [A] | 12, 13, 17 |
| 027 | HIBIKE-V08 / S04 / P0504–P0517 | Kumiko | Y3P | [A] | 6, 8, 14 |
| 028 | HIBIKE-V08 / S04 / P0528–P0566 | Kumiko | Y3P | [A]; P0566 reason [G] | 6, 7, 11 |
| 029 | HIBIKE-V08 / S05 / P0036–P0050 | Mizore | Y3P | [A]; motive [G] | 7, 18 |
| 030 | HIBIKE-V09 / S01 / P0001–P0024 | **Nozomi** | Y3P | [A] | 3, 5, 6, 7, 11, 12, 16, 18 |
| 031 | HIBIKE-V09 / S02 / P0226–P0231 | Kumiko | Y3P | [A] | 5, 17 |
| 032 | HIBIKE-V09 / S03 / P0179 | Kumiko | Y3P | [C] | 16 |
| 033 | HIBIKE-V09 / S03 / P0187–P0241 | Kumiko | Y3P | [A] | 6, 7 |
| 034 | HIBIKE-V09 / S03 / P0641–P0656 | Kumiko | Y3P | [B] | 5, 9, 11 |
| 035 | HIBIKE-V09 / S03 / P0669–P0682 | Kumiko | Y3P | [B] | 5, 7, 16 |
| 036 | HIBIKE-V09 / S03 / P0694–P0704 | Kumiko | Y3P | [A] | 7, 14 |
| 037 | HIBIKE-V09 / S04 / P0348, P0360–P0379 | Kumiko | Y3P | [A]; descriptors [C] | 8, 13, 16 |
| 038 | HIBIKE-V09 / S04 / P0437–P0484 | Kumiko | Y3P | [A] | 7, 8, 13 |
| 039 | HIBIKE-V13 / S03 / P0330–P0347 | Natsuki (memory) | Y3P | [B]; order [G] | 4, 5, 7, 18 |
| 040 | HIBIKE-V09 / S04 / P0730–P0756 (f) | Kumiko | Y3P→Y3R | [A] | 7 |
| 041 | HIBIKE-V09 / S04 / P0766–P0790 | Kumiko | Y3R | [A] | 7, 15 |
| 042 | HIBIKE-V09 / S04 / P0800–P0856 | Kumiko | Y3R | [A] speech; [B] content | 5, 7, 8, 10, 11, 16 |
| 043 | HIBIKE-V09 / S04 / P1244–P1312 | Kumiko | Y3R | [A] | 7, 8, 9, 11, 12, 13 |
| 044 | HIBIKE-V09 / S04 / P1439 | Kumiko | Y3R | [A] (external) | 16 |
| 045 | HIBIKE-V10 / S12 / P0661–P0684 | Kumiko | RET | [A] | 7, 9, 17 |
| 046 | HIBIKE-V10 / S12 / P0700–P0739 (f) | Kumiko | RET | [A] | 17, 19 |
| 047 | HIBIKE-V10 / S12 / P0770–P0782 | Kumiko | RET | [A] | 15, 16 |
| 048 | HIBIKE-V10 / S12 / P0832–P0836 | Kumiko | RET | [A] | 16, 17 |
| 049 | HIBIKE-V10 / S10 / P0001–P0005 | **Nozomi** | RET | [A] | 14 |
| 050 | HIBIKE-V10 / S10 / P0026–P0036 | **Nozomi** | RET | [A] | 5, 10, 12, 19 |
| 051 | HIBIKE-V10 / S10 / P0037–P0113 (f) | **Nozomi** | RET | [A]/[B] | 14, 16 |
| 052 | HIBIKE-V10 / S10 / P0114–P0136 | **Nozomi** | RET | [A] | 4, 12 |
| 053 | HIBIKE-V13 / S03 / P0298–P0300 | Natsuki | RET (Y2 memory) | [C] | 11 |
| 054 | HIBIKE-V13 / S03 / P0378–P0384 | Natsuki | RET | [A]; P0381 [C] | 6, 7, 14 |
| 055 | HIBIKE-V13 / S03 / P0689–P0708 (P0706–P0708 verified) | Natsuki | RET | [A] | 6, 14 |
| 056 | HIBIKE-V13 / S03 / P0709–P0724 | Natsuki | RET | [B] | 5, 7 |
| 057 | HIBIKE-V13 / S03 / P0742–P0746 | Natsuki | RET | [A] | 7, 10 |
| 058 | HIBIKE-V13 / S04 / P0150–P0156 | Natsuki | RET | [A] | 7, 14 |
| 059 | HIBIKE-V13 / S04 / P0218–P0221 | Natsuki | RET | [A]; P0218 [C] | 7, 19 |
| 060 | HIBIKE-V13 / S04 / P0225–P0280 | Natsuki | RET | [A]/[B] | 5, 7, 17 |
| 061 | HIBIKE-V13 / S02 / P0988–P1008 | Natsuki | RET | [A]/[B] | 7, 10, 17 |
| 062 | HIBIKE-V13 / S06 / P0001–P0075 | **Nozomi** | RET | [A] | 3, 4, 6, 9, 14 |
| 063 | HIBIKE-V10 / S01 / P0015–P0022 | **Nozomi** | GRAD | [A] | 14 |
| 064 | HIBIKE-V10 / S01 / P0033–P0060 | **Nozomi** | GRAD | [A] | 7, 9, 18 |
| 065 | HIBIKE-V10 / S01 / P0070–P0106 | **Nozomi** | GRAD | [A] | 7, 9, 18, 19 |
| 066 | HIBIKE-V11 / S04 / P0123 | Kumiko | UNIV (mainline) | [A] | 18 |
| 067 | HIBIKE-V12 / S02 / P0660–P0680 | Kumiko | UNIV (mainline) | [A] | 4, 14, 18 |
| 068 | HIBIKE-V12 / S02 / P0705–P0732 | Kumiko | UNIV (mainline) | [A] | 7, 9, 18 |
| 069 | HIBIKE-V14 / S07 / P0024–P0043 (f) | Natsuki | UNIV (V14) | [A] | 12, 14 |
| 070 | HIBIKE-V14 / S07 / P0058–P0063 | Natsuki | UNIV (V14) | [A] | 14 |
| 071 | HIBIKE-V14 / S07 / P0073–P0112 | Natsuki | UNIV (V14) | [A]; P0108 [D] | 9, 13, 15 |
| 072 | HIBIKE-V13 / S02 / P1046–P1047 (f) | Natsuki | RET | [C] | 7 |
| 073 | HIBIKE-V13 / S02 / P0186 (f) | Natsuki | RET | [C] | 14 |
| 074 | HIBIKE-V09 / S03 / P0235, P0625 (f) | Kumiko | Y3P | [B] | 14 |
| 075 | HIBIKE-V09 / S04 / P0312, P0326 (f) | Kumiko | Y3P | [C] | 11, 21 |
| 076 | HIBIKE-V13 / S03 / P0009 (f) | Natsuki | RET | [A] | 9, 18 |
| 077 | HIBIKE-V13 / S03 / P0055 (f) | Natsuki | RET | [B] | 9 |
| 078 | HIBIKE-V13 / S04 / P0113–P0178 (f) | Natsuki | RET | [A] | 7, 12, 14 |
| 079 | HIBIKE-V09 / S04 / P0871, P0997 (f) | Kumiko | Y3R | [A]/[C] | 7 |
| 080 | HIBIKE-V13 / S02 / P0671–P0673 (f) | Natsuki (memory) | Y1 | [B] | 7 |
| 081 | HIBIKE-V09 / S03 / P0285–P0287 (f) | Kumiko | Y3P | [C] (Shuuichi) | 18 |
| 082 | HIBIKE-V13 / S03 / P0547–P0578 (f) | Natsuki | RET | [B] (Mizore) | 9 |
| 083 | HIBIKE-V13 / S03 / P0278–P0287 (f) | Natsuki (memory) | Y2M | [B/C] | 18, 19 |
| 084 | HIBIKE-V13 / S02 / P0876–P0902 (f) | Natsuki (memory) | Y1 | [C] (Yuuko) | 19 |
| 085 | HIBIKE-V13 / S04 / P0490 (f) | Natsuki | GRAD | [C] | 7 |
| 086 | HIBIKE-V13 / S05 / P0003 (f) | Natsuki | RET | [B] | 14 |
| 087 | HIBIKE-V12 / S02 / P0681–P0704 (f) | Kumiko | UNIV (mainline) | [A] | 6, 12, 14 |
| 088 | HIBIKE-V13 / S03 / P0650, P0672–P0682 (f) | Natsuki | RET | [A] | 7, 14 |
| 089 | HIBIKE-V13 / S03 / P0427 (f) | Natsuki | RET | [A] | 9 |
| 090 | HIBIKE-V13 / S02 / P0101 (f) | Natsuki | RET (habitual statement) | [C] | 14 |
| 091 | HIBIKE-V13 / S04 / P0798, P0811 (f) | Natsuki | GRAD (post-ceremony event) | [A] | 7, 15 |
| 092 | HIBIKE-V13 / S02 / P0331 (f) | Natsuki (memory) | MS→Y1 | [A within memory] | 7 |
| 093 | HIBIKE-V02 / S02 / P0499–P0533 (f) | Kumiko | Y2R | [A] | 15 |
| 094 | HIBIKE-V09 / S03 / P0126 (f) | Kumiko | Y3P | [B] (Mizore's report) | 10 |
| 095 | HIBIKE-V10 / S12 / P0650–P0653 (f) | Kumiko | RET | [B] | 18 |
| 096 | HIBIKE-V09 / S03 / P0610–P0622 (f) | Kumiko | Y3P | [A] | 14, 15 |
| 097 | HIBIKE-V13 / S03 / P0025, P0030 (f) | Natsuki | RET | [B] | 14 |

---

## 23. Scenario-simulation guidance (operational profile)

1. **Choose one state.** Pick it from §18 and load only that state's knowledge.
   - Never mix the Y3R confrontation knowledge with Y2R scenes.
   - Never let V13 recollections leak into what V02 Kumiko knows.
   - Never let V14 end-state behaviour into V12 scenes unless it is consistent with them.
2. **Gate knowledge.**
   - **Before Y3R** she does not know Mizore's view of her, and treats Mizore's dependence lightly.
   - **In any state** she does not know:
     - Mizore's confidences to Yuuko and Natsuki;
     - Natsuki's Y1 guilt;
     - any explicit apology she owes for the music-college claim (never depicted).
3. **Choose the context recipe.**
   - **Ordinary:** fast Kansai banter, planning, teasing the Natsuki–Yuuko pair, novelty choices, touch she initiates, restlessness when idle (MECH-06, MECH-12).
   - **Stressed:**
     - bright surface first (MECH-01);
     - grip leakage (MECH-09);
     - counter-question or verdict request (MECH-10);
     - tears or a breakdown only with a chosen confidant, or under musical overwhelm.
   - **Intimate with Mizore:**
     - light frames, dilution and jokes (Y3P);
     - when cornered: outburst, then accountability, credit-giving and deflection of 大好き (Y3R);
     - comfortable silence with inner territorial jolts (GRAD);
     - ordinary friendship (RET–UNIV).
   - **Competitive:** effort ethic; envy toward one person, converted into a role. Thin evidence: do not invent audition-result behaviour.
   - **Institutional:** upward confrontation when effort is betrayed; petition to the recognizing senior; post-retirement organizing without sovereignty. Thin evidence beyond these.
4. **Condition on the recipient** (§13).
   - Disclosure goes to Kumiko or Natsuki, never to Yuuko, and to Mizore only when she is cornered.
   - Keigo only upward and in public.
5. **Check the voice.**
   - First person by volume block.
   - 私 only at pivots or at university.
   - でしょ / だよ in RET reassurance.
   - No catchphrase loops.
6. **Abstain** where §20 lists a gap. State the abstention rather than fill it.
7. **Run the falsification checks.** Each mechanism's "disconfirming observation" is what a test should probe. A generated scene that violates one is an error unless new source evidence is cited.
8. **Generated text is never evidence.** Scenes produced with this guidance must not be cited as support for any claim in this file.

---

## 24. Validation results

No validation has been run on this draft. No sealed probe, held-out replay or reciprocal test has been applied.

Accordingly:
- every mechanism remains OBSERVED or CANDIDATE_POLICY;
- `simulation_readiness` is `draft_unvalidated`;
- `validation_status` is `not_run`.

Suggested first tests (proposals only):
- replay of the V10/S12 ensemble scene, predicting Nozomi's stance toward Mizore's consent;
- the paired camp confessions (OCC-039 versus OCC-042) for recipient-conditioned disclosure;
- a Y2R-versus-RET voice discrimination test (first person, でしょ / だよ);
- a held-out ordinary scene from V13/S04 that is not used here.
