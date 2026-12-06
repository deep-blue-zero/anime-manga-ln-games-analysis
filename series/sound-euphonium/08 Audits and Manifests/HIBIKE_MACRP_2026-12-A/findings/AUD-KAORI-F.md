---
title: "AUD-KAORI-F — Independent fidelity audit of the Kaori v0.1 monograph"
artifact_id: "AUD-KAORI-F"
artifact_type: macrp_specialist_finding_record
run_id: HIBIKE-MACRP-2026-12-A
participant_role: "independent monograph fidelity auditor (Reviewer-A function for the existing Kaori v0.1)"
subjects: [Nakaseko Kaori]
workstreams: [monograph fidelity audit, mechanical locator audit, state chronology and boundary audit, epistemic-label audit, Japanese voice-model audit, uncited-source backtesting, relationship-matrix audit, negative-constraint audit]
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
---

# AUD-KAORI-F — Independent fidelity audit of `HIBIKE_KAORI_CHARACTER_MONOGRAPH.md` v0.1

## 1. Receipt

**Role.** I am the independent monograph fidelity auditor (the Reviewer-A function) for the existing Kaori v0.1 monograph.
- Subject: Nakaseko Kaori (中世古香織).
- Target: `04 Character Modeling/HIBIKE_KAORI_CHARACTER_MONOGRAPH.md` v0.1 (active_provisional, Tier B).

**Target lock.**
- SHA-256 recorded at the start of work, before I opened the monograph: `faba364fac0eb5212f699c3ed22b229a855b8a63fba27e793487661bfa0e9337` (55,248 bytes).
- I re-hashed it immediately before writing this record, and it is unchanged.

**Context separation.**
- I worked in an independent subagent context. I have not seen the principal's diagnosis or any other participant's output.
- This context was compacted once during the work. The working conclusions were carried forward in a summary.
- Before writing, I re-checked every decisive cue below against the text files. Two locators in my working notes were wrong and are corrected here: the Natsuki "behind the scenes" hearsay is `P0611`, not `P0636`, and the "いい子ちゃん" narration is `P0474`.

**Order of work.**
1. I read `00 Frameworks and Methods/HIBIKE_CHARACTER_MODELING_METHOD.md` in full.
2. I recorded the target hash.
3. I took a source sample by Grep plus windowed Read, writing my own reading notes before opening the monograph. This covered most of the V01, V03, V07, V09, V10, V12 and V13 windows below.
4. I read the monograph in full.
5. I opened all 62 unique cited locators.
6. I backtested uncited material.
7. I checked whether the readings and ledgers retain the evidence.
8. I skimmed the Shuuichi and Asuka audits to learn the project's audit standard.

Further windows were opened after step 4 for locator verification and backtesting. I did not timestamp each window, so the split between before and after the monograph is approximate. All decisive Kaori scenes were first read in the source before I read the monograph's interpretation of them: V01 S04–S05, V03 S04, V07 S01–S02, V09 S04, V10 S03, V10 S07, V12 S04 and V13 S02.

**Source inputs actually read.** Inputs were the text files `text/HIBIKE-VXX.txt`. I searched with Grep for 香織, 中世古 and かおり, and for あすか as a cross-check in V14. Windowed reads are listed below; ranges are approximate and include context.

| Vol | Paragraph ranges read (approx.) | Share of volume |
|---|---|---|
| V01 | S02 P0234-P0239, P0284-P0339; S03 P0129-P0134, P0505-P0530, P0563-P0567; S04 P0040-P0053, P0374-P0391, P0440-P0449; S05 P0022-P0026, P0222-P0277, P0350-P0385, P0500-P0507, P0575-P0701, P0750-P0752 | ~12% |
| V02 | S02 P0358; S03 P0032-P0083, P0147-P0151, P0265-P0273, P0675-P0714; S04 P0610-P0625; S05 P0033-P0036; single grep lines P0524, P0904 | ~5% |
| V03 | S02 P0468-P0579; S03 P0028-P0039, P0125-P0128, P0698-P0737; S04 P0091-P0170, P0295-P0299, P0350-P0353, P0553-P0555, P0593-P0599, P0656-P0661, P0700-P0732, P1052-P1054, P1110-P1111, P1347-P1386; S05 P0008 | ~11% |
| V04 | S02 P0124-P0197; S04 P0100-P0104; S08 P0040-P0045, P0053-P0055; S09 P0040-P0043; S10 P0036-P0046; S11 P0145-P0168, P0236-P0242; S14 P0046-P0048 | ~6% |
| V05, V06 | Grep only: 0 Kaori hits | 0% |
| V07 | S01 P0340-P0479, P0820-P0822, P0970-P0999; S02 P0062, P0189, P0484-P0495, P0550-P0565 | ~12% |
| V08 | S02 P0112, P0132-P0134, P0568-P0569; S03 P0060-P0069, P0463-P0465; S04 P0200-P0217 (speaker-identification grep only), P0218-P0235 | ~1–2% |
| V09 | S02 P0290-P0294; S03 P0350-P0354; S04 P1360-P1410 | ~2% |
| V10 | S03 P0001-P0118 (the only Kaori-focal section, read in full as a decisive scene); S07 P0001-P0175 (Haruka-focal graduation trip, read in full as a decisive scene) | ~12.4% |
| V11 | Two grep lines only (S02 P0600, S03 P1049); not used | ~0% |
| V12 | S03 P0883-P0885; S04 P0517-P0666, P0690-P0691, P0750-P0752 | ~5% |
| V13 | S02 P0465-P0614, P0821-P0910; S04 P0061-P0084, P0322-P0326, P0390-P0391 | ~10% |
| V14 | Grep only: 0 hits for 香織, 中世古, かおり or あすか | 0% |

**Amendment A1 compliance.** No volume reached a third of its paragraphs; the maximum was about 12–13%. I was within the bound when A1 arrived and stayed within it. I produced no paragraph-by-paragraph record sequence. Findings below are organized by claim, state, mechanism and relationship.

**Baseline material seen (read-only).**
- The method document, read in full.
- The Kaori monograph, read in full.
- Excerpts of `03 Longitudinal Ledgers/`:
  - `HIBIKE_CHARACTER_STATE_LEDGER.md`: Kaori entries around lines 89–94 and 817–833.
  - `HIBIKE_RELATIONSHIP_STATE_LEDGER.md`: around lines 279–292 and 403–412.
  - `HIBIKE_VOICE_REGISTER_LEDGER.md`: grep lines, including around lines 395 and 408.
  - Behavior-ledger grep lines.
- A programmatic, range-aware scan of locator strings across `02 Sequential Readings/`, `03 Longitudinal Ledgers/` and `04 Character Modeling/`, used only to check retention. I read matched locator strings, not the interpretations around them.
- The header of the V01 locator index in `07`.
- In `08 Audits and Manifests/`: the headings and decision section of `HIBIKE_SHUUICHI_CHARACTER_MONOGRAPH_AUDIT.md`, and the headings and Kaori grep lines of `HIBIKE_ASUKA_CHARACTER_MONOGRAPH_AUDIT.md`. Both were used only as models of the audit standard.

**Not read.** I did not read `coordinator/`, `probes_custody/`, `findings/` (other participants' work) or `drafts/`. I did not use the web and did not run git.

**Instructions auto-loaded by my runtime.**
- A workspace operating-instructions file (`AGENTS.md`, about workspace layout and version control).
- A user auto-memory index naming unrelated prior work.

Neither concerns Kaori, and neither was used as evidence.

**Latent knowledge statement.**
- I recognized the work (*Sound! Euphonium* / 響け！ユーフォニアム) and have general background familiarity with its main arcs, including the V01 trumpet-solo dispute and the existence of a close Asuka–Kaori relationship.
- I did not use recalled knowledge as evidence. Every proposition below was checked against the text files.
- Recall may have influenced where I searched first. To counter that, backtesting was driven by grep hits, not by memory.

**Model and effort.**
- Model: the runtime reports [model identifier withheld: operator rule, no model identifiers in repository artifacts; as recorded by the participant; matches the owner-specified model: yes] ([model identifier withheld: operator rule, no model identifiers in repository artifacts; as recorded by the participant; matches the owner-specified model: yes]).
- Effort or reasoning settings: `UNKNOWN`.

## 2. Selection method

**Rule.**
1. I grepped 香織, 中世古 and かおり in every volume and checked the referent of each window used. The name often appears in other characters' speech.
2. Before reading the monograph, I chose a sample in each volume with hits:
   - the first appearance in each state;
   - each conflict;
   - each repair;
   - each type of ordinary-life scene;
   - each adverse occurrence.

   Kaori-focal material was read in full as scenes. V10 S03 is the only Kaori-focal section I found. Decisive multi-party scenes were also read as scenes:
   - V01 S05: the solo crisis and the re-audition;
   - V10 S07: the graduation trip;
   - V12 S04: the adult meeting;
   - V13 S02: the Natsuki encounter and the A-member announcement.
3. After reading the monograph, I opened each of the 62 unique cited locators and checked it against every claim that uses it. Where the claim depended on context outside the range, I read adjacent paragraphs.
4. For uncited backtesting I prioritized:
   - Kaori's speech and Kaori-focal thought;
   - other characters' attributions bearing on load-bearing claims (nursing motive, B-member status, junior retention, Reina, correction of Asuka);
   - address terms and voice markers.
5. For the retention check, I ran a range-aware script comparing target paragraphs against `HIBIKE-VXX / SNN / P####` strings in `02`/`03`/`04`. It misses short-form ledger citations such as `S04 / P1369-P1394`, so every "recovery" call below is provisional to that degree.

**Focalizer key (verified for the windows used).**

| Volume / section | Focalizer |
|---|---|
| V01–V03 | Kumiko |
| V04 S02, S11 | Kumiko |
| V04 S10 | Mizore (a flashback period when Kaori is a second-year) |
| V07 S01–S02 | Kumiko |
| V08 S04 | Kumiko (retrospective speech by Tomoe) |
| V09 S04 | Kumiko |
| V10 S03 | Kaori (an embedded scene plus the frame of the graduation letter) |
| V10 S07 | Haruka |
| V12 S04 | Kumiko |
| V13 S02, S04 | Natsuki (narration in Natsuki's section) |

**What the selection cannot show.**
- Grep hits in V02, V04, V08 and V11 were sampled, not reviewed exhaustively.
- V13 S02 outside P0465-P0614 and P0821-P0910 was not read.
- Frequency statements (for example, how often "もう" occurs) count hits in my windows, not in the corpus.
- I checked only the working-plane text, not EPUB identity, so primary-source identity is assumed from the packet.
- Stretches of prose between windows were not read, so pacing and cumulative tone are not audited.
- Absence claims are made only where the text gave an opportunity.

## 3. Findings

### 3.0 Verdict

**PASS WITH REQUIRED REVISIONS (R-01 to R-11; see §8).**

The core of v0.1 survives direct source checks:
- persistence without entitlement;
- fairness that is not absolutist;
- care that is active, not passive;
- selective directness toward Asuka;
- adult tolerance of uncertain reciprocity;
- a formal relationship label kept open.

Ten MATERIAL_CORRECTION findings (MC-01 to MC-10) affect epistemic labels, state chronology, the developmental axis and two "motive remains open" claims. They require revision before promotion, but none requires rejecting the identity thesis.

### 3.1 Mechanical locator audit

**Denominators**
- 62 unique locator strings.
- 163 citation instances.

**Existence**
- 62/62 unique locators resolve: start and end paragraphs are present in the text files.
- Because every instance uses one of these strings, 163/163 instances resolve.
- Invalid or non-resolving: 0/62.

**Support, classified per unique locator by its worst use in the monograph**

| Class | Count | Share |
|---|---|---|
| A — supports the claim as stated | 44/62 | 71% |
| B — PASS_WITH_BOUND (label, range or overstatement) | 13/62 | 21% |
| C — locator valid, but the claim it carries is materially misstated | 5/62 | 8% |

Support was not classified for each of the 163 instances individually.

**B (13):**

| Locator | Bound |
|---|---|
| `HIBIKE-V01 / S02 / P0236-P0239` | Supports the part-leader role. The "warm/well-liked" reputation in the first row of §19 rests on other paragraphs. |
| `HIBIKE-V01 / S05 / P0236-P0270` | Kaori *attempts* to stop Yuuko. P0251 shows Yuuko does not stop. |
| `HIBIKE-V01 / S05 / P0353-P0381` | The "tap/hit" is Kumiko's auditory inference, hedged with おそらく at P0376. |
| `HIBIKE-V03 / S04 / P0121-P0170` | The shared birthday object is Asuka's report of an earlier event, not a depicted occurrence. The food is cover-framed facilitation (see N-07). |
| `HIBIKE-V09 / S04 / P1369-P1394` | Kaori's wish to visit is attributed by Asuka ([C]), not [A]/[B]. |
| `HIBIKE-V10 / S03 / P0052-P0067` | An embedded Y1-autumn scene, not the graduation state. |
| `HIBIKE-V10 / S03 / P0066-P0104` | Overbroad. The "Asuka tests people" theory sits at P0074. |
| `HIBIKE-V10 / S03 / P0076-P0116` | Spans two states: the Y1 scene and the letter. |
| `HIBIKE-V10 / S03 / P0109-P0116` | The "writing is hard" paraphrase is acceptable, but the letter's explicit stated reason, at P0003, is uncited. |
| `HIBIKE-V10 / S03 / P0115-P0116` | Omits that P0116 also demands a reply. |
| `HIBIKE-V13 / S02 / P0515-P0544` | The §18.1 "pressure: low" is contradicted just after the range, at P0550-P0552. |
| `HIBIKE-V13 / S02 / P0533` | A single occurrence carrying a general prior (§6.4); a rival reading is available. |
| `HIBIKE-V13 / S02 / P0540-P0544` | The statement is hedged, and Kaori's laugh at P0545 is omitted. |

**C (5):**

| Locator | Material misstatement |
|---|---|
| `HIBIKE-V01 / S05 / P0589-P0604` | Private practice is labelled "[C] Asuka account". Kumiko observes it directly at P0575 (MC-01). |
| `HIBIKE-V07 / S01 / P0393-P0462` | Labelled post-graduation, but the scene is after retirement and before graduation. The jealousy cue rests on a hedged perception that is set aside (MC-02, MC-03). |
| `HIBIKE-V10 / S03 / P0093-P0104` | §15.2's "unresolved condition" omits the direct focal reason at P0099 (MC-05). |
| `HIBIKE-V10 / S03 / P0098-P0104` | §4.4 and O-02 have the same omission, plus the regret at P0005 (MC-05). |
| `HIBIKE-V13 / S04 / P0064-P0066` | Used to say the nursing motive "remains open". The motive is self-reported at V12 S04 P0549-P0551 (MC-06). |

**A (44):**
- V01: `S03 / P0131-P0133`, `S03 / P0514-P0525`, `S04 / P0378-P0387`; `S05 / P0240-P0270`, `S05 / P0353-P0357`, `S05 / P0367-P0381`, `S05 / P0653-P0664`, `S05 / P0653-P0670`, `S05 / P0668-P0670`, `S05 / P0668-P0695`, `S05 / P0681-P0692`, `S05 / P0681-P0695`.
- V02: `S03 / P0686-P0712`, `S03 / P0708-P0712`.
- V03: `S03 / P0036`, `S03 / P0036-P0039`; `S04 / P0093-P0117`, `S04 / P0093-P0170`, `S04 / P0121-P0149`, `S04 / P0718-P0727`, `S04 / P1378-P1382`.
- V04: `S02 / P0185-P0195`.
- V07: `S01 / P0411-P0412`.
- V10: `S03 / P0066-P0067`, `S03 / P0076-P0085`, `S03 / P0086`, `S03 / P0093-P0095`, `S03 / P0109-P0115`; `S07 / P0045-P0095`.
- V12: `S04 / P0563-P0566`, `S04 / P0563-P0633`, `S04 / P0563-P0665`, `S04 / P0577-P0590`, `S04 / P0577-P0633`, `S04 / P0584`, `S04 / P0591-P0628`, `S04 / P0591-P0633`, `S04 / P0605-P0633`, `S04 / P0629-P0633`.
- V13: `S02 / P0515-P0522`, `S02 / P0515-P0530`, `S02 / P0519-P0522`, `S02 / P0521`; `S04 / P0070-P0079`.

All are in `HIBIKE-VXX / SNN / P####` grammar.

**Against the model standard.** The Shuuichi audit reports locator integrity of 151/151 occurrences and 72/72 unique references. Kaori v0.1 meets the same mechanical standard: 0 invalid. Its weakness lies elsewhere: semantic fidelity of state and label is lower, with 18/62 locators needing a bound or a correction.

### 3.2 Own pre-monograph reading, by domain (summary)

**Competition and musicianship (V01 Y3)**
- Kaori is the Y3 trumpet part leader.
- Before the audition she says Reina is better, in a toilet conversation Kumiko overhears: `HIBIKE-V01 / S04 / P0378-P0387`.
- She practises the solo from memory, which Kumiko sees directly: `HIBIKE-V01 / S05 / P0575`.
- She asks Asuka for a verdict and forbids a joking one: `HIBIKE-V01 / S05 / P0367-P0377`.
- She publicly requests a re-audition through Taki: `HIBIKE-V01 / S05 / P0653-P0656`.
- Offered the solo, she declines (吹かないです, then 吹けないです) and tells Reina with あなた that Reina should play it: `HIBIKE-V01 / S05 / P0681-P0688`.
- In her own retrospective words: frustration, acceptance that Reina's solo got them this far, "last contest", no regrets: `HIBIKE-V02 / S04 / P0615-P0620`.

**Institutional position across states (Y1–Y3)**
- Y1 autumn (Kaori-focal), to Asuka in private:
  - she tracks attrition in low brass;
  - she asks why Asuka did not stop quitters;
  - she criticizes trumpet-section seniority;
  - she asks Asuka to change the club.

  `HIBIKE-V10 / S03 / P0020-P0030, P0050, P0066`.
- Y2 (Natsuki-focal):
  - she approaches a disengaged first-year and says "don't quit";
  - she explains the seniority system in hedged terms;
  - she presses for an answer.

  `HIBIKE-V13 / S02 / P0515-P0555`. At the A-member announcement, defended by first-years, she stays silent with her head down: `HIBIKE-V13 / S02 / P0577-P0588`.

**Asuka attachment**
- Y1 autumn:
  - the after-practice detour alone with Asuka is a daily pleasure;
  - monopolizing Asuka gives her a "ささやかな優越感" (direct focal);
  - she declares love;
  - she cannot answer the "if I weren't special" question, for a stated reason.

  `HIBIKE-V10 / S03 / P0019, P0076-P0080, P0098-P0104`.
- Y3: the crisis behaviours of V03.
- The graduation letter, written the evening before graduation: `HIBIKE-V10 / S03 / P0001-P0005, P0109-P0116`.
- Post-graduation lunch and Asuka's "可愛い彼女" tease: `HIBIKE-V07 / S02 / P0486-P0489`.
- Matching rings: `HIBIKE-V09 / S04 / P1392`.
- Adult cohabitation: `HIBIKE-V12 / S04 / P0537, P0588`.

**Juniors and peers**
- Retention advocacy appears in Y1, Y2 and Y3.
- She corrects Asuka on a junior's behalf in Y2, at Y3 March and as an adult.
- She maintains a warm approach to Reina across V01–V12.
- She defends Yuuko's character to Haruka.
- She is sad that Aoi quit.

**Voice and ordinary life:** see §3.6 and §3.7.

### 3.3 Rule-by-rule audit of the load-bearing sections

The KC set is audited separately in §3.9. Of the 52 rule rows below:
- 24 PASS;
- 18 PASS_WITH_BOUND;
- 1 NEEDS_TARGETED_SOURCE_REVIEW;
- 1 INSUFFICIENT_EVIDENCE;
- 8 carry a MATERIAL_CORRECTION.

| # | Monograph rule | Status | Basis (locators; focalizer) |
|---|---|---|---|
| 1 | §2 compact identity thesis (warmth + realism + persistence + non-entitlement + continuity) | PASS_WITH_BOUND | Every component is attested. As a conjunction it is close to compatible with any behaviour. It needs the decision priorities in §4 of this record (M1–M5), otherwise it predicts little. |
| 2 | §3 Tier-B density and simulation boundary | PASS | Honest Tier-B framing. |
| 3 | §4.1 `KAORI@EARLY_KITAUJI` | PASS_WITH_BOUND | The boundary is correct, but the state omits: the Y1-autumn V10 S03 embedded scene (story-earlier than V13 S02); her public silence as a B-member, `HIBIKE-V13 / S02 / P0577-P0588` (Natsuki-focal); the behind-scenes hearsay at `P0611`; and her pressing at `P0545-P0572`. |
| 4 | §4.2 `KAORI@V01_SOLO` | PASS_WITH_BOUND | The architecture is correct. The practice label is wrong (MC-01). The costs of the re-audition and the failed restraint of Yuuko are missing (MC-08, MC-09). |
| 5 | §4.3 `KAORI@V03_ASUKA_CRISIS` | PASS_WITH_BOUND | The behaviour is confirmed (Kumiko-focal). The "shared birthday object" is Asuka's report. The covert facilitation and delegation are missed (§3.5 N-07). |
| 6 | §4.4 `KAORI@V10_GRADUATION_RETROSPECTIVE` | MATERIAL_CORRECTION | MC-04 (two states fused, undated) and MC-05 (P0099 and P0005 omitted). |
| 7 | §4.5 `KAORI@POSTGRAD_V07_V09` | MATERIAL_CORRECTION | MC-02 (chronology), MC-03 (jealousy), MC-10 (V09 label). Kaori's practical concert-programme suggestion is confirmed at `HIBIKE-V07 / S01 / P0444-P0446` (Kumiko-focal). |
| 8 | §4.6 `KAORI@POSTGRAD_V12` | PASS | Confirmed. The P0584 ambiguity is correctly kept open. Add `P0549-P0551`, `P0588` and `P0652` (§3.5). |
| 9 | §5.1 continuity as primary value | PASS | Confirmed. Add retention of juniors as a second domain (M2). |
| 10 | §5.2 fairness without absolutist reform | PASS | `HIBIKE-V13 / S02 / P0540-P0550`; `HIBIKE-V10 / S03 / P0050`. |
| 11 | §5.3 "recognition matters most when voluntarily given" | NEEDS_TARGETED_SOURCE_REVIEW | Kaori solicits the verdict (`P0367`) and constrains its content (`P0377`). An alignment-seeking reading rivals a voluntary-recognition reading. Neither is settled by the source. |
| 12 | §5.4 fear of replacement explicit in the letter | PASS | The utterance is [A] and its content is self-report; label it dually (R-11). |
| 13 | §5.5 high self-worth coexists with attachment insecurity | PASS | `HIBIKE-V10 / S03 / P0094` (direct focal: she knows she is loved). Natsuki perceives "圧倒的な自己肯定感" at `HIBIKE-V13 / S02 / P0521` [B]. |
| 14 | §6.1 notices participation and emotional continuity | PASS | Add attrition tracking at `HIBIKE-V10 / S03 / P0020-P0030` and her anxious glance at Reina at `HIBIKE-V01 / S04 / P0041-P0046` (Kumiko-focal). |
| 15 | §6.2 accurate status perception | PASS | `HIBIKE-V01 / S04 / P0378`; `HIBIKE-V02 / S04 / P0617`. |
| 16 | §6.3 reads Asuka closely but not infallibly | PASS_WITH_BOUND | Accurate habit knowledge: Aoi reports Kaori told her where Asuka goes for serious talks, `HIBIKE-V03 / S04 / P0596-P0597` (Kumiko-focal; [C] Aoi). Her own theory that Asuka tests people is at `HIBIKE-V10 / S03 / P0074` (focal thought). Her idealization of Asuka is not modelled: `P0043-P0045`, `P0090` (M6). |
| 17 | §6.4 often de-centers own judgment | INSUFFICIENT_EVIDENCE | It rests on one occurrence, `HIBIKE-V13 / S02 / P0533`. Rival readings: hierarchy prudence toward a first-year, or candor conditioned on audience. With Asuka in private she is frank (`HIBIKE-V10 / S03 / P0050`), and in the same V13 scene she presses (`P0550-P0552`). |
| 18 | §7.1 competitive persistence without entitlement | PASS | Confirmed, with the cost context of MC-08. |
| 19 | §7.2 relational version (strong ask, no totalization) | PASS_WITH_BOUND | "無理にとは言いません" is paired in the same paragraph with a demand for a reply and a stated fallback of coming to ask in person (`HIBIKE-V10 / S03 / P0116`). Refusal is permitted, but evasion is not. Two states are fused (MC-04). |
| 20 | §7.3 adult advice version | PASS | `HIBIKE-V12 / S04 / P0629-P0630`. Asuka's "さすが経験者は違うな" ties the advice to Kaori's own V01 stance. |
| 21 | §8.1 low-force boundary setting | PASS_WITH_BOUND | Her attempt to restrain Yuuko fails (MC-09). |
| 22 | §8.2 "persist privately rather than escalate publicly" | MATERIAL_CORRECTION | MC-08. |
| 23 | §8.3 attachment threat increases physical insistence | PASS | Confirmed. Add the public-setting inhibition at `HIBIKE-V01 / S03 / P0520-P0527`. |
| 24 | §8.4 "adult repair becomes more interpretive" | MATERIAL_CORRECTION | MC-07 (protective correction of Asuka is stable from Y2). |
| 25 | §9.1 care is active | PASS | Add: covert facilitation in V03 (N-07); helping beginners per Tomoe at `HIBIKE-V08 / S04 / P0224` [C]; encouraging Hazuki at `HIBIKE-V01 / S02 / P0329` (Kumiko-focal). |
| 26 | §9.2 accepts care; embarrassed by overinvestment | PASS | Add the post-graduation Yuuko scene at `HIBIKE-V07 / S02 / P0550-P0552` (Kumiko-focal). |
| 27 | §9.3 strong attachment raises directness | PASS_WITH_BOUND | Directness toward Asuka depends on privacy and channel (`HIBIKE-V01 / S03 / P0527`: in public she wants to speak but does not). Kaori is also directly affectionate with others: `HIBIKE-V10 / S07 / P0094`, `HIBIKE-V07 / S02 / P0556`, `HIBIKE-V12 / S04 / P0652`. |
| 28 | §9.4 mature attachment tolerates asymmetry | PASS | `HIBIKE-V12 / S04 / P0577-P0590`; P0584 kept open. |
| 29 | §10.1 serious about trumpet; do not exaggerate authority | PASS | P0575 adds direct evidence of seriousness. |
| 30 | §10.2 recognizes a superior player without withdrawing effort | PASS | Strengthened by `HIBIKE-V02 / S04 / P0617-P0620` (N-01). |
| 31 | §10.3 values fair opportunity partly because she lived under seniority exclusion | PASS_WITH_BOUND | Her B-member exclusion is now directly observed at `HIBIKE-V13 / S02 / P0577-P0588` (N-02). The "because" remains [D]. |
| 32 | §10.4 negative technical constraint | PASS | — |
| 33 | §11.1 prefers earned participation over inherited status | PASS_WITH_BOUND | The preference is hedged (`P0544`) and not acted on publicly in Y2 (`P0588`). |
| 34 | §11.2 fairness is relationally embedded | PASS | — |
| 35 | §11.3 asks a capable person to reform rather than taking the role herself | PASS | INCREASED_SPECIFICITY: a second occurrence of delegating to Asuka at `HIBIKE-V13 / S02 / P0564`; delegation to Kumiko and Natsuki in V03 (N-07); ineffective behind-scenes action at `HIBIKE-V13 / S02 / P0611` [C]. |
| 36 | §11.4 nursing fact is not a personality proof | MATERIAL_CORRECTION | MC-06. |
| 37 | §12.1 voice baseline | PASS_WITH_BOUND | No address-term table (method §6.1). Markers have no locators. Kansai density varies by addressee and state (§3.6). |
| 38 | §12.2 spoken directness is selective | PASS | — |
| 39 | §12.3 written voice as a separate channel | PASS | INCREASED_SPECIFICITY: the letter states its own reason: Asuka "はぐらかしてばっかり" when one tries to talk seriously (`HIBIKE-V10 / S03 / P0003`, uncited). |
| 40 | §12.4 adult voice | PASS | "内緒" at `P0565`; "こら" at `P0623`. |
| 41 | §12.5 voice negatives | PASS_WITH_BOUND | Add: first person is 私; うち appears only as in-group "our". Kansai is not merely "compatible" but addressee-weighted (§3.6). |
| 42 | §13 ordinary life and embodiment | PASS_WITH_BOUND | Thin. Add the items with preference labels (§3.7). |
| 43 | §14 relationship matrix | PASS_WITH_BOUND | Rows need additions; Aoi and Mizore rows are missing (§3.8). |
| 44 | §14.1 Asuka category remains open | PASS | Supported by `HIBIKE-V10 / S03 / P0095` ("単なる親愛などではなかった", focal) against P0113 ("友達でいてくれてありがとう", letter), and `HIBIKE-V07 / S02 / P0488-P0489`. The label stays open. |
| 45 | §15 developmental axis | MATERIAL_CORRECTION | MC-04 (ordering). |
| 46 | O-01 what Kaori needed from the re-audition | PASS_WITH_BOUND | It is no longer only "high-but-not-direct": Kaori's own retrospective self-reports are at `HIBIKE-V02 / S04 / P0615-P0620` and `HIBIKE-V12 / S04 / P0629-P0630`. |
| 47 | O-02 conditionality of love on specialness | MATERIAL_CORRECTION | MC-05. |
| 48 | O-03 to O-06 | PASS | Correctly open. For O-05, add `HIBIKE-V13 / S02 / P0564, P0611` and `HIBIKE-V10 / S03 / P0050`. |
| 49 | §18.1 discouraged junior | PASS_WITH_BOUND | "pressure: low" is contradicted: she presses and waits for an answer at `HIBIKE-V13 / S02 / P0550-P0552`, and the recipient finds her scarier than Asuka (`P0572`). |
| 50 | §18.4 Asuka refuses disclosure, by state | MATERIAL_CORRECTION | MC-07. Identifying Asuka's deflection predates adulthood: `HIBIKE-V01 / S05 / P0375`; `HIBIKE-V10 / S03 / P0003`. |
| 51 | §18.5 future commitment from Asuka | PASS_WITH_BOUND | The P0116 reply demand (see row 19). |
| 52 | §19 evidence matrix | PASS_WITH_BOUND | Label fixes: MC-01, MC-03, MC-10, and dual labels for self-reports (R-11). |

### 3.4 Material corrections

Each correction gives the monograph claim, the source evidence (locator, focalizer, audience, epistemic status), the correction, its comparison class, and whether it is recovery or integration.

**MC-01 — the epistemic label for private practice (§4.2, §19 row "privately practices after losing", O-01).**
- **Claim:** the fact is known through Asuka only: "[C] Asuka account + later alignment; High-but-indirect".
- **Source:** `HIBIKE-V01 / S05 / P0575`, Kumiko-focal, unobserved by Kaori. Kumiko sees Kaori practising at Kumiko's own spot, gaze off the score, and infers she has the solo part memorized ("ソロ部分の楽譜を完全に覚えて").
  - The practice itself is [A] direct observation.
  - Memorization is Kumiko's inference from posture [B].
  - Duration and secrecy ("ずっと", "秘密") remain Asuka's account [C] (`P0589-P0590`).
- **Correction:** split the row into practice [A] and duration/secrecy [C], and raise confidence in practice to High (direct).
- **Class:** MATERIAL_CORRECTION; NEW_EVIDENCE.
- **Retention:** recovery. P0575 is cited in no reading, ledger or monograph.

**MC-02 — chronology of the V07 S01 scene (§4.5, §19 row "Postgrad Kaori … gently possessive").**
- **Claim:** `HIBIKE-V07 / S01 / P0393-P0462` belongs to `KAORI@POSTGRAD_V07_V09`.
- **Source (Kumiko-focal):**
  - the scene comes shortly after the retirement ceremony (`HIBIKE-V07 / S01 / P0345`, 引退式);
  - third-years discuss helping at the regular concert while in exam season (`P0393`);
  - graduation is still ahead at `HIBIKE-V07 / S02 / P0189` ("明日の卒業式").

  The scene is therefore post-retirement and pre-graduation. The genuinely post-graduation V07 material is uncited:
  - the lunch invitation, Asuka's "可愛い彼女" tease and Kaori blushing, with third-years still practising after graduation: `HIBIKE-V07 / S02 / P0486-P0489`;
  - Yuuko's effusive reaction and Kaori's "恥ずかしい" demurral, then her direct compliment to Asuka: `HIBIKE-V07 / S02 / P0550-P0556`.
- **Origin:** `HIBIKE_RELATIONSHIP_STATE_LEDGER.md` (around line 279) labels `ASUKA_KAORI@POST-GRAD/V07` with `S01 / P0410-P0467`. The monograph inherited the error.
- **Correction:**
  - rename the state to cover the V07 post-retirement scene;
  - place S02 P0486-P0489 and P0550-P0556 as the first post-graduation evidence;
  - fix the ledger in the same revision.
- **Class:** MATERIAL_CORRECTION; NEW_EVIDENCE for S02 P0550-P0556.
- **Retention:** integration for S02 P0487-P0489, which the relationship ledger already cites in short form. Recovery for S02 P0550-P0556.

**MC-03 — the jealousy/possessive cue (§4.5 "mild jealousy/possessive affect", §14.1 "jealousy/possessive cues", §19 "gently possessive", Moderate-high).**
- **Source:** the only cited cue is `HIBIKE-V07 / S01 / P0462`, Kumiko-focal. Kumiko senses Kaori's gaze as "剣呑" while Asuka pats Mizore, then decides to treat it as "気のせい" and avoids probing.
  - This is a hedged perception that Kumiko herself sets aside: [B], low weight.
- **Better evidence for exclusivity (not jealousy):**
  - `HIBIKE-V10 / S03 / P0019`, Kaori-focal [A]: monopolizing Asuka yields a small sense of superiority;
  - `HIBIKE-V03 / S04 / P0104`, Kumiko-focal [B]: Kaori slips between Asuka and Kumiko "as if guarding the spot", which is Kumiko's simile.
- **Correction:** re-word as "enjoyment of exclusivity [A]; guarding behaviour [B]; jealousy as such is [B] hedged and low." Downgrade the §19 row to Moderate, with the cue attributed to Kumiko.
- **Class:** MATERIAL_CORRECTION; INCREASED_SPECIFICITY.
- **Retention:** P0019 is recovery, absent from every checked artifact. P0104 is integration, inside the monograph's own range.

**MC-04 — the V10 S03 state is two states, and §15 is misordered (§4.4, §7.2, §15, §15.2).**
- **Source (Kaori-focal):** the embedded park scene is explicitly dated "一年目の秋" of Kaori and Asuka at Kitauji (`HIBIKE-V10 / S03 / P0017`). It contains:
  - attrition talk (`P0020-P0030`);
  - the reform question (`P0050-P0067`);
  - the love declaration (`P0076-P0080`);
  - the specialness question (`P0098-P0104`).

  The frame letter is written the evening before graduation (`P0002`, "明日はついに卒業式") and read after it: `P0001-P0005, P0109-P0116`.
- **Consequences:**
  - The love declaration is the story-earliest Kaori material in the corpus. It precedes the V13 S02 Y2 scene and the V01 solo arc by about two years.
  - §15's sequence "external confirmation → legitimate pursuit → painful acceptance → **direct attachment claim** → tolerance" places the claim after V01. The source places it before.
  - Only the letter's primacy, cohabitation ask and regret postdate V01–V03.
- **Correction:**
  - split into `KAORI@Y1_AUTUMN` (merged into or placed before `EARLY_KITAUJI`) and `KAORI@GRADUATION_LETTER`;
  - re-sequence §15 so that the direct claim is early and stable;
  - make development lie in reframing specialness (V12) and in closing the deflection channel in writing (letter), not in learning to claim.
- **Class:** MATERIAL_CORRECTION (state boundary).
- **Retention:** integration. The paragraphs are cited; the dating is lost.

**MC-05 — the "unresolved condition" reading of Kaori's silence (§4.4, §15.2, O-02).**
- **Claim:** Kaori "cannot immediately answer"; the question "reveals an unresolved condition inside the admiration structure."
- **Source, uncited (Kaori-focal):**
  - `HIBIKE-V10 / S03 / P0099` [A] gives the represented reason. She did not deny at once because she could not digest Asuka's premise: for Kaori, Asuka's "存在そのものが特別", so Asuka ceasing to be special is impossible.
  - The letter states her one lasting regret: not having denied Asuka's question ("否定してあげられなかった", `P0005`, self-report).
- **Counter-pressure, which keeps a residual tension:**
  - minutes earlier Kaori grounds specialness in Asuka's being extraordinary ("あすかはすごいの。特別だから", `P0090`, speech [A]);
  - focal narration describes Asuka as radiant and unlike others (`P0095`).
- **Correction:** state the represented reason (the premise is incoherent for her) and the later regret. Keep a bounded UNRESOLVED [G] only on whether her concept of "special" can come apart from exceptionalism (P0090 vs P0099). Do not present her silence as evidence of conditional love.
- **Class:** MATERIAL_CORRECTION; RIVAL_INTERPRETATION retained in bounded form.
- **Retention:** P0099 is integration; it lies inside the V10 deep-reading range P0066-P0104, but no character-level synthesis uses it. P0005 is recovery.

**MC-06 — the nursing motive (§11.4, KC-11, §19 "motive open").**
- **Claim:** the motive is unestablished and "remains open". The only citation is Natsuki's narration, `HIBIKE-V13 / S04 / P0064-P0066`.
- **Source:**
  - `HIBIKE-V12 / S04 / P0549-P0551`, Kumiko-focal, Kaori speaking to Kumiko. Kaori says she attends nursing school to become a nurse and gives the motive herself: an aunt's influence ("親戚の叔母さんの影響"), and a long-held wish for "誰かを助けるようなお仕事". This is a self-report: SOURCE_ATTRIBUTED, bounded by self-presentation, and modestly framed ("べつにすごくないよ").
  - Earlier, Kaori-owned sources for the fact: the letter's plan of a nursing school near Asuka's university (`HIBIKE-V10 / S03 / P0114`); Haruka-focal `HIBIKE-V10 / S07 / P0046-P0048`, where Kaori expects no time for an instrument and Haruka judges nursing a fit for her "優しさと意志の強さ" [B].
- **Correction:** the motive is self-reported; do not call it "open". KC-11's warning remains valid in narrower form: do not upgrade a self-report to an essence claim. Whether she chose the school's *location* because of Asuka is UNRESOLVED; P0114 juxtaposes the two without stating cause.
- **Class:** MATERIAL_CORRECTION; NEW_EVIDENCE.
- **Retention:** recovery for V12 P0549-P0551. Integration for V10 S03 P0114 and V10 S07 P0046-P0048, which lie inside the monograph's own ranges.

**MC-07 — protective correction of Asuka is not adult development (§8.4, §18.4 V12 bullet).**
- **Claim:** V12 Kaori "can … warn Kumiko against treating persuasive Asuka talk as binding authority"; by V12 she is "more likely to identify the deflection pattern".
- **Source:** the same pattern holds in three states.

| State | Locator | Focalizer | Conduct |
|---|---|---|---|
| Y2 | `HIBIKE-V13 / S02 / P0553-P0569` | Natsuki | She reproves Asuka several times ("あすか、言い方を考えて" at P0561; "一年生にいじわるしないであげて" at P0568), then reassures Natsuki that Asuka likes to tease ("この子、人をからかうのが好きだから", P0569). |
| Y3 March | `HIBIKE-V10 / S07 / P0059` | Haruka | "後輩にそんなこと言っちゃダメ" |
| Adult | `HIBIKE-V12 / S04 / P0622-P0625` | Kumiko | "こら、後輩をいじめないの", then "don't take it all at face value". |

  That is three distinct occurrences in three states; the V13 reassurance and the V12 warning are nearly identical in function. Recognizing Asuka's deflection is also early: "またそうやってはぐらかす" (`HIBIKE-V01 / S05 / P0375`, Y3, Kumiko-focal), and the letter's stated reason (`HIBIKE-V10 / S03 / P0003`).
- **Correction:** the protective correction of Asuka on a junior's behalf, and recognition of her deflection, are stable from Y2 and Y3 respectively. What is genuinely new in V12 is the retrospective account of how factional support escalated (`HIBIKE-V12 / S04 / P0563-P0566`).
- **Class:** MATERIAL_CORRECTION (developmental validity); NEW_EVIDENCE.
- **Retention:** recovery for V13 S02 P0553-P0569, absent from every checked artifact. Integration for V10 S07 P0059, inside the Haruka range P0045-P0095.

**MC-08 — "persist privately rather than escalate publicly" is over-general (§8.2), and the re-audition carried costs (§4.2, §7.1).**
- **Source (Kumiko-focal):** Kaori publicly and formally requests a re-audition (`HIBIKE-V01 / S05 / P0653-P0656`). The setting and consequences:
  - it is the day before the contest, at a rented hall with limited time (`P0632`, `P0658`);
  - members stir, and Reina's fingers on her score tremble (`P0657`);
  - Taki says there is no time to test the whole trumpet section (`P0658`);
  - others stand to withdraw so the test can proceed (`P0660-P0661`).
- **Correction:**
  - Re-scope §8.2: with Asuka she persists privately, but on the solo she escalates publicly through the legitimate procedural channel (the conductor), not through faction.
  - Record the cost to the group's time and to Reina as unflattering context.
  - Evidence cannot tell whether Kaori weighed that cost; no focal access exists.
- **Class:** MATERIAL_CORRECTION (scope); ADDED_CONTEXT (adverse).
- **Retention:** integration. Most paragraphs lie within the cited P0653-P0670; P0632 is adjacent.

**MC-09 — the attempt to restrain Yuuko fails, and Kaori's distress feeds the faction (§2, §8.1, KC-04, §19 "restrains Yuuko", [A] High).**
- **Source (Kumiko-focal):**
  - Kaori tries to stop Yuuko, but "しかし優子は止まらない" (`HIBIKE-V01 / S05 / P0251`);
  - Kaori apologizes to Reina in Kansai and explains that Yuuko is protecting her (`P0268`);
  - Kaori's own denial breaks off (`P0270`), she repeats that she is fine (`P0272`), and her voice trembles;
  - the room's sympathy turns against Reina ("香織がかわいそう", `P0273-P0274`).
- **Correction:**
  - "restrains" becomes "attempts to restrain; unsuccessful".
  - Add that her visible distress, without evidence of intent, amplified sympathy for her faction. This is an adverse occurrence for the efficacy of low-force boundary setting.
  - KC-04's correction should read "Kaori does not endorse and tries to stop Yuuko; she cannot control the situation". This is consistent with Kaori's own V12 retrospective (`HIBIKE-V12 / S04 / P0563-P0566`).
- **Class:** MATERIAL_CORRECTION; NEW_COUNTEREXAMPLE.
- **Retention:** integration. P0251 is inside the cited range; P0273-P0274 are adjacent.

**MC-10 — the V09 alumni-visit label (§4.5, §19 "Kaori strongly wanted alumni visit … [A/B] High").**
- **Source (Kumiko-focal):**
  - the wish is Asuka's attribution: she came because "香織がどうしてもって言うから" (`HIBIKE-V09 / S04 / P1375`, [C]);
  - Kaori's soothing of Asuka is [A] (`P1391-P1392`, mild-reproach "もう");
  - the matching gold pinky ring is Kumiko's observation (`P1392`, [B] perception of an object).
- **Correction:** label the wish [C] (Asuka), the ring [B] and the soothing [A].
- **Rival reading:** Asuka may be attributing her own wish to Kaori, consistent with her deflective style. Evidence cannot tell.
- **Class:** MATERIAL_CORRECTION (label); RIVAL_INTERPRETATION.
- **Retention:** integration.

### 3.5 New evidence, increased specificity and added context (uncited occurrences)

| ID | Locator; focalizer; audience | Conduct or content | Status | Bears on | Class | Retention |
|---|---|---|---|---|---|---|
| N-01 | `HIBIKE-V02 / S04 / P0615-P0620`; Kumiko-focal; to Kumiko, in the wings at Kansai | Kaori: she was "悔しかった" when Reina got the solo; "私ならここまで来れへんかった"; this is her "最後のコンクール"; she wants no regrets | SOURCE_ATTRIBUTED (self-report) [B]; speech [A] | O-01, KC-03, §10.2, Reina row | NEW_EVIDENCE; INCREASED_SPECIFICITY | recovery |
| N-02 | `HIBIKE-V13 / S02 / P0577-P0588`; Natsuki-focal; full club, A-member announcement, Kaori in Y2 | First-years protest that Kaori is not an A member. A third-year cites seniority ("香織だって来年になれば…", P0582). Defended, Kaori "うつむいて黙っている" (P0588) | Conduct [A] (silence); reason not given | §10.3, §11.1, §4.1, negative constraints | NEW_EVIDENCE (direct confirmation of B-member status, previously Yuuko's account at `HIBIKE-V02 / S03 / P0149`); evidence-backed limitation | recovery |
| N-03 | `HIBIKE-V13 / S02 / P0611`; Natsuki-focal narration (hearsay); `HIBIKE-V08 / S04 / P0224, P0234`; Kumiko-focal, Tomoe's account | She acted behind the scenes for the persecuted first-years, without effect ("なんの力にもならなかった"). She helped beginners. She was seen bowing her head during the Y2 conflict | [C] hearsay and retrospective | §11.3, M5 | NEW_EVIDENCE; ADDED_CONTEXT | P0611: recovery; V08: integration (state ledger range P0195-P0242) |
| N-04 | `HIBIKE-V13 / S02 / P0545-P0572`; Natsuki-focal; to Natsuki, then with Asuka present | She laughs after the hedged fairness statement, and Natsuki cannot understand why (P0545). She presses and visibly waits for Natsuki's answer (P0550-P0552). Asuka jokingly calls it bullying (P0553). She suggests Asuka help Natsuki (P0564). Natsuki finds Kaori scarier than Asuka ("香織のほうが夏紀は怖い", P0572; see also P0521) | Conduct [A]; Natsuki's affect [B] | §18.1, §6.4, §11.3, recipient effects | NEW_COUNTEREXAMPLE ("pressure: low"); ADDED_CONTEXT | recovery |
| N-05 | `HIBIKE-V13 / S02 / P0474`; Natsuki's section, narration | Kaori, Y2, is liked by most first-years but resented by third-years as "いい子ちゃん" | [B]/[C] group perception | Institutional position, M5 | ADDED_CONTEXT | recovery |
| N-06 | `HIBIKE-V10 / S03 / P0019-P0030, P0050`; Kaori-focal; to Asuka in private, Y1 autumn | Daily exclusive detour; superiority from monopolizing Asuka (P0019). She finds Asuka's favourite salty chips too salty (P0021). She tracks low-brass attrition and asks "引き止めなかったの？" (P0030). She frankly criticizes trumpet-section seniority (P0050) | [A] focal thought and speech | MC-03, M2, M5, context for the low-brass envy at `HIBIKE-V04 / S02 / P0194` | NEW_EVIDENCE | P0019, P0021: recovery; P0030, P0050: integration (inside the Asuka monograph's range P0029-P0116, unused for Kaori) |
| N-07 | `HIBIKE-V03 / S03 / P0704-P0727`; Kumiko-focal, Natsuki's attribution; `HIBIKE-V03 / S04 / P0121-P0134`; Kumiko-focal, to Kumiko with Asuka nearby | Kaori named the operation to bring Asuka back (P0704-P0706) and supplied the memo naming Asuka's mother's favourite sweets (P0718-P0727). She hands Kumiko a paper bag framed as study-session snacks, using a cover in Asuka's presence, and delegates: "あすかのこと、よろしくね" (P0132). Kumiko reads this as the operation (P0134) | [C] for authorship of the operation; [A] for the handover; [B] for Kumiko's reading | §4.3 ("food/gifts" understates), §9.1, §11.3 | INCREASED_SPECIFICITY; NEW_EVIDENCE | S03: recovery; S04: integration (within cited P0121-P0149) |
| N-08 | `HIBIKE-V03 / S04 / P0596-P0597`; Kumiko-focal; Aoi to Asuka | Aoi found Asuka because Kaori told her where Asuka goes for serious talks | [C] Aoi | §6.3, Aoi row | NEW_EVIDENCE | recovery |
| N-09 | `HIBIKE-V10 / S03 / P0043-P0045, P0090`; Kaori-focal | She rejects Asuka's self-villainization ("悪役ぶるの、よくない"; "また嘘ついて"). She grounds Asuka's specialness in exceptionalism (P0090) | [A] speech | §6.3, M6, MC-05 | NEW_EVIDENCE; RIVAL_INTERPRETATION | integration (inside broad readings and the Asuka monograph range) |
| N-10 | `HIBIKE-V10 / S03 / P0104`; Kaori-focal | She thinks that if she asked Asuka to stop clowning in front of her, Asuka would comply, but it would mean nothing unless it came from Asuka's own will ("あすか自身の意思でなければ") | [A] focal thought | §7.2 and §18.5 non-coercion; M3 | INCREASED_SPECIFICITY (the strongest direct evidence for the non-coercion principle, unused for it) | integration (inside cited ranges) |
| N-11 | `HIBIKE-V10 / S03 / P0003, P0116`; letter, Kaori-authored | The letter's stated reason is that Asuka deflects serious talk. It pairs "無理にとは言いません" with "返事、ずっと待って…" and a fallback of asking in person | [A] authored text; content is self-report | §7.2, §12.3, §18.5 | INCREASED_SPECIFICITY; ADDED_CONTEXT | P0003: recovery; P0116: integration |
| N-12 | `HIBIKE-V10 / S07 / P0081-P0103`; Haruka-focal; to Haruka in the bath | Kaori does not follow Asuka, which Haruka finds unusual (P0084), and says she is not always with Asuka ("いつもあすかと一緒にいるわけじゃない", P0085). On Aoi quitting she says "葵のこと好きだった" and it was a little lonely (P0094), then "全部全部、これでよかった" (P0096). She takes Haruka along to Asuka (P0097-P0103) | [A] speech; Haruka's surprise [B] | KC-05, M2, M3, Haruka and Aoi rows | NEW_COUNTEREXAMPLE (to an "always follows" reading); NEW_EVIDENCE | integration (inside cited P0045-P0095) for P0081-P0095; P0096-P0103 adjacent |
| N-13 | `HIBIKE-V10 / S07 / P0073, P0122`; Haruka-focal | Kaori defends Yuuko as kind ("優子ちゃんは優しい子だと思う"). Haruka privately views Kaori as a devotee who gives herself to Asuka (P0122) | [A] speech; [B] Haruka's perception | Yuuko row; rival to the P0085 self-claim | ADDED_CONTEXT; RIVAL_INTERPRETATION | integration for P0073; P0122 outside the cited range: recovery |
| N-14 | Reina maintenance across states: `HIBIKE-V01 / S04 / P0041-P0046`; `HIBIKE-V02 / S03 / P0034, P0270`; `HIBIKE-V03 / S04 / P1352, P1383`; `HIBIKE-V04 / S11 / P0147`; `HIBIKE-V12 / S04 / P0557, P0570-P0573`. All Kumiko-focal | She looks anxiously at Reina when audition rules are announced; at the pool she turns to Reina first; she watches Reina with concern after Taki's comment; she thanks "高坂さん" for speaking to Taki; "麗奈ちゃんのおかげ" (P1383, one paragraph after the cited P1382); in costume she calls out to Reina first; as an adult she jokes lightly about her own solo dispute and asks after Reina | [A] conduct and speech | Reina row: approach is a REPEATED_VOLUNTARY_CHOICE | NEW_EVIDENCE; INCREASED_SPECIFICITY | mostly recovery |
| N-15 | `HIBIKE-V01 / S03 / P0520-P0527`; Kumiko-focal; in public | She tugs Asuka's arm, flusters, then at P0527 looks as if she wants to speak to Asuka but says nothing | [A] conduct; Kumiko's reading of "言いたげ" [B] | §9.3, §8.3 channel conditioning | INCREASED_SPECIFICITY | P0520-P0525: inside cited P0514-P0525; P0526-P0527: recovery |
| N-16 | `HIBIKE-V01 / S05 / P0751`; Kumiko-focal; on the contest bus | After Asuka starts singing loudly, Kaori, smiling wryly, sings the trumpet part. The two third-years singing leads the others to join | [A] | Care, leadership by example | NEW_EVIDENCE | recovery |
| N-17 | `HIBIKE-V12 / S04 / P0537, P0547, P0549-P0551, P0588, P0652, P0657`; Kumiko-focal | Cohabitation framed as cheaper (P0537, residual Kansai "安上がりやしね"). One sugar cube in her tea (P0547). Nursing motive (MC-06). "私が無理やりお願いした" about cohabitation (P0588). "北宇治の音楽が好きだよ" (P0652). She teases Asuka about being "beaten" by Kumiko (P0657) | [A]; P0588 and P0551 are self-reports | §4.6, §13, §7.2 (P0588 sits uneasily with the "no-force" framing) | NEW_EVIDENCE; ADDED_CONTEXT | P0588: integration (inside the monograph's ranges, unused); the others: recovery or integration |
| N-18 | `HIBIKE-V13 / S04 / P0064-P0079`; Natsuki-focal; Yuuko's account | Yuuko met Kaori: still beautiful, but "大人やった", which made Yuuko a little lonely. Kaori visited the club several times as an alumna (P0070) | [B]/[C] | §4.6, §19 | INDEPENDENT_CONFIRMATION | integration |

### 3.6 Japanese voice audit (method §6.1)

The monograph gives no address-term table and no locators for its markers. Both are required (R-10). These are the observed values; all paragraphs below are Kaori speech.

**Address terms**

| Addressee | Term | Locators (focalizer) |
|---|---|---|
| Reina | 麗奈ちゃん (default, V01–V12) | `HIBIKE-V01 / S04 / P0378`; `HIBIKE-V01 / S05 / P0268`; `HIBIKE-V02 / S04 / P0617`; `HIBIKE-V03 / S04 / P1383`; `HIBIKE-V04 / S11 / P0147`; `HIBIKE-V12 / S04 / P0557, P0570, P0573` (Kumiko) |
| Reina | 高坂さん (once, formal thanks) | `HIBIKE-V03 / S04 / P1352` |
| Reina | あなた (once, the decisive concession) | `HIBIKE-V01 / S05 / P0688` |
| Kumiko | 黄前さん (Y3 and adult) | `HIBIKE-V03 / S04 / P0099, P0120, P0145`; `HIBIKE-V12 / S04 / P0526` |
| Natsuki | 中川さん (Y2) → 夏紀ちゃん (Y3) | `HIBIKE-V13 / S02 / P0519, P0555, P0569`; `HIBIKE-V03 / S04 / P0107` |
| Yuuko | 優子ちゃん | `HIBIKE-V01 / S05 / P0270`; `HIBIKE-V07 / S02 / P0552`; `HIBIKE-V10 / S07 / P0073` |
| Mizore | みぞれちゃん | `HIBIKE-V07 / S01 / P0407` |
| Asuka, Haruka, Aoi | bare given names (あすか, 晴香, 葵) | passim, e.g. `HIBIKE-V10 / S07 / P0094`, `HIBIKE-V10 / S03 / P0003` |

The Natsuki shift from surname with さん to given name with ちゃん is the clearest state-sensitive address change. Because the observations span two years, the intervening step is not observed.

**First person.**
- First person is consistently 私.
- うち appears only as in-group "our", for the club or the class: `HIBIKE-V04 / S02 / P0155`; `HIBIKE-V04 / S11 / P0159`; `HIBIKE-V13 / S02 / P0540`.
- No Kaori first-person うち was found in my windows.
- This is a negative constraint worth stating (R-10).

**Kansai density: weighted by addressee and state.**
- **Heavier:**
  - the V01 crisis (`HIBIKE-V01 / S05 / P0268, P0272`, ほんま);
  - the decisive concession (`P0688`, "吹くべきやと思う");
  - the Kansai wings (`HIBIKE-V02 / S04 / P0615, P0617`);
  - post-contest thanks to Reina (`HIBIKE-V03 / S04 / P1383`).
- **Near-standard:**
  - with Natsuki in Y2 (`HIBIKE-V13 / S02 / P0519-P0569`);
  - with Haruka on the graduation trip (`HIBIKE-V10 / S07`);
  - mostly standard in adult speech (`HIBIKE-V12 / S04`), with residual Kansai at `P0537`.
- **The letter:** standard written Japanese mixing polite and plain forms (`HIBIKE-V10 / S03 / P0002-P0005, P0109-P0116`).
- **Pattern** (ANALYTICAL_INFERENCE [D]): Kansai rises under emotional load and in Kitauji-insider moments of the Y3 year, and drops with juniors she is guiding and in adult composure. Rival reading: authorial variation. Evidence cannot separate the two.

**Recurring markers** (counts from my windows only)
- Mild-reproach "もう": `HIBIKE-V01 / S05 / P0356`; `HIBIKE-V03 / S02 / P0565`; `HIBIKE-V09 / S04 / P1391`; `HIBIKE-V10 / S07 / P0051`; `HIBIKE-V13 / S02 / P0555`. Most are aimed at Asuka's teasing or at embarrassment.
- "ふふ": `HIBIKE-V04 / S02 / P0190`; `HIBIKE-V07 / S01 / P0350`; `HIBIKE-V10 / S07 / P0127`; `HIBIKE-V12 / S04 / P0546`.
- Playful "内緒": `HIBIKE-V10 / S07 / P0174`; `HIBIKE-V12 / S04 / P0565`.
- "こら", once, to Asuka on a junior's behalf: `HIBIKE-V12 / S04 / P0623`.

**Voice negatives to add**
- No first-person うち.
- No Asuka-style villain self-presentation; she objects to it (`HIBIKE-V10 / S03 / P0043`).
- No disparagement of juniors.
- Reproach directed at Asuka is soft ("もう", "こら", "言い方を考えて"), not accusatory, except under attachment threat in V03.

### 3.7 Ordinary life (with preference labels)

| Item | Locator; focalizer | Label |
|---|---|---|
| Strawberry soft-serve while Asuka eats chocolate | `HIBIKE-V02 / S03 / P0049`; Kumiko | SITUATIONAL_CHOICE (one occasion) |
| Asuka's favourite salty chips are too salty for her; she eats them anyway | `HIBIKE-V10 / S03 / P0021`; Kaori | ACCOMMODATION; mild aversion (one occasion) |
| One sugar cube in her tea | `HIBIKE-V12 / S04 / P0547`; Kumiko | SITUATIONAL_CHOICE |
| Survey or questionnaire entry naming 『私のお気に入り』, embarrassed when Asuka peeks | `HIBIKE-V07 / S01 / P0409-P0412`; Kumiko | Nominated piece. What the form asked is not established in my window, so preference status is UNKNOWN beyond the nomination |
| Declines sledding on the graduation trip | `HIBIKE-V10 / S07 / P0014`; Haruka | SITUATIONAL_CHOICE (one occasion; not an aversion claim) |
| Souvenir browsing; keeps the meaning of a flower "内緒" | `HIBIKE-V10 / S07 / P0127-P0174`; Haruka | SITUATIONAL_CHOICE |
| Rabbit costume at the culture festival, publicizing her class | `HIBIKE-V04 / S11 / P0147-P0167`; Kumiko | IMPOSED_CONDUCT or ACCOMMODATION; who chose the costume is unknown (P0167) |
| Sunfes costume work and fittings | `HIBIKE-V04 / S02 / P0124-P0197`; Kumiko | Role conduct; assignment not established |
| Envy of low brass ("いいなあ、低音は") | `HIBIKE-V04 / S02 / P0194`; Kumiko | EXPLICIT utterance; cause [D]. Context: Y1 criticism of trumpet seniority at `HIBIKE-V10 / S03 / P0050` |
| Expects no time for an instrument in nursing school | `HIBIKE-V10 / S07 / P0046`; Haruka | Self-report |
| Groceries and tea handling as an adult | `HIBIKE-V12 / S04 / P0591-P0633`; Kumiko | Domestic conduct, already in §13.3 |

No food, colour or hobby reaches REPEATED_VOLUNTARY_CHOICE in my windows. Food preferences should remain UNKNOWN; the monograph correctly does not assert any.

### 3.8 Relationship matrix audit

- **Asuka.** PASS_WITH_BOUND.
  - Add: P0019 exclusivity; P0095 ("not mere affection") against P0113 ("thank you for being my friend"); P0099 and P0005 (MC-05); P0104 non-coercion; V07 S02 P0486-P0489.
  - Add as counterexample: V10 S07 P0081-P0087 (not always following).
  - Add the cohabitation self-report "無理やり" (V12 P0588).
  - Re-date the declaration to Y1 autumn.
- **Yuuko.** PASS_WITH_BOUND. "Restrains its excess" becomes "attempts, fails at V01" (MC-09). Add:
  - the post-graduation embarrassment at V07 S02 P0550-P0552;
  - her defence of Yuuko's character at V10 S07 P0073;
  - the retention cluster as one event told three times: `HIBIKE-V02 / S03 / P0686` (Yuuko to the first-years, Kumiko-focal); `HIBIKE-V04 / S10 / P0039` (Yuuko to Mizore, Mizore-focal: "続けてほしい"); `HIBIKE-V13 / S02 / P0835` (Yuuko, Natsuki-focal: Kaori comforted her).
- **Reina.** PASS_WITH_BOUND. Add N-01 and N-14. The trajectory from rival, to soloist she endorses, to younger musician she cares for is supported. Her approach to Reina is repeated and voluntary.
- **Kumiko.** PASS_WITH_BOUND. Add the V03 delegation (N-07) and the address term 黄前さん. Kumiko also receives Kaori's frank self-reports (N-01, MC-06). The monograph's "does not grant full access" stays valid for Kaori's uncertainty about Asuka.
- **Natsuki.** PASS_WITH_BOUND.
  - Add N-02, N-04 and N-05.
  - Add the recipient effect: unconditional kindness unsettles Natsuki (P0521, P0572) [B].
  - Add the address shift (§3.6).
- **Haruka.** PASS. Add N-12 and the letter's comment on Haruka at `HIBIKE-V10 / S03 / P0004` (she has become stronger).
- **Aoi.** Missing; optional row. Evidence: N-08 (V03 S04 P0596-P0597) and N-12 (V10 S07 P0089-P0096).
- **Mizore.** Missing; optional row. Evidence is thin:
  - `HIBIKE-V07 / S01 / P0406-P0407`: relief at Mizore's assurance, みぞれちゃん;
  - `HIBIKE-V04 / S10 / P0040`: Mizore-focal awareness of Kaori as a kind second-year.

  Mark it as an evidence gap.
- **Kitauji / trumpet section.** PASS_WITH_BOUND. Add Y2 B-member silence (N-02), behind-scenes action (N-03), Y1 private critique (N-06), and leadership by example on the bus (N-16).

### 3.9 Negative-constraint (KC) audit

Of 12 KCs: 9 PASS, 2 PASS_WITH_BOUND, 1 MATERIAL_CORRECTION.

| KC | Status | Note |
|---|---|---|
| KC-01 passive angel | PASS | Strengthened by N-04 (she presses) and N-03 (she acts). |
| KC-02 secret merit denier | PASS | — |
| KC-03 never competitive | PASS | Strengthened by N-01 ("悔しかった", "最後のコンクール"). |
| KC-04 Yuuko's political cause | PASS_WITH_BOUND | The correction overstates success (MC-09). |
| KC-05 Asuka satellite | PASS | Strengthened by N-12 (P0085). Haruka's devotee reading (P0122) is a rival perception [B]. |
| KC-06 omniscient Asuka reader | PASS | Plus M6 (idealization). |
| KC-07 generic low self-esteem | PASS | `HIBIKE-V10 / S03 / P0094`. |
| KC-08 politeness means indirectness | PASS_WITH_BOUND | Directness depends on channel and privacy (N-15). |
| KC-09 softness means no boundaries | PASS | — |
| KC-10 formal romance certainty | PASS | — |
| KC-11 nursing destiny | MATERIAL_CORRECTION | MC-06. |
| KC-12 adult serenity as complete closure | PASS | — |

**Missing constraints supported by the source** (each is an evidence-backed limitation):
1. Does not publicly challenge senior authority in Y2, even when defended (`HIBIKE-V13 / S02 / P0588`; effort without effect at `P0611`).
2. Does not accept a solo offered against a comparison she has heard; she declines (`HIBIKE-V01 / S05 / P0681-P0686`).
3. Does not disparage or tease juniors, and corrects Asuka for doing so (MC-07, three states).
4. Does not accept Asuka's self-villainization at face value (`HIBIKE-V10 / S03 / P0043-P0045`).
5. Uses 私, never うち, for herself (§3.6).
6. Does not use factional pressure; she escalates only through a legitimate procedure (MC-08).

## 4. Mechanisms

All mechanisms are stated in the packet §3 form. None is promoted; statuses are OBSERVED or CANDIDATE_POLICY.

### M1 — Earned-chance persistence with merit acceptance (competition)

- **Trigger.** A desirable musical role is decided in circumstances she cannot own: the V01 audition, followed by factional protest.
- **Appraisal.** Before and after, she judges the rival stronger: `HIBIKE-V01 / S04 / P0378` (overheard by Kumiko) and `HIBIKE-V02 / S04 / P0617` (self-report).
- **Competing motives and which wins.**
  - The wish for the solo in her last contest (`HIBIKE-V02 / S04 / P0617, P0620`) competes with merit realism, with group welfare, and with avoiding an award given out of pity.
  - Under a legitimate comparative procedure, pursuit wins: she requests the re-audition (`HIBIKE-V01 / S05 / P0653-P0656`).
  - After the comparison is heard, and when offered the solo outside merit, merit realism wins: she declines and endorses Reina (`P0681-P0688`).
  - Evidence cannot tell what she would do if refused the re-audition.
- **Behaviour.** Private practice ([A] at P0575); a private bid for Asuka's verdict (P0367-P0377); a formal public request; concession plus endorsement; later warmth toward the winner (N-14).
- **Inhibitors.** An award out of pity (she declines). Lack of a legitimate procedure. Seniority hierarchy when she is junior (M5).
- **Validity.**
  - valid_from: V01 (Y3).
  - valid_until: no later competitive occurrence. As an adult the stance is articulated as advice (`HIBIKE-V12 / S04 / P0629-P0630`).
- **Recipient conditioning.**
  - Reina: direct, あなた at the decisive turn.
  - Asuka: demands a verdict and forbids a joking one.
  - Taki: formal.
- **Errors.**
  - The timing imposed costs (P0632, P0657-P0661).
  - Her visible distress earlier amplified her faction's sympathy (P0270-P0274) without evidence of intent.
- **Supporting occurrences (distinct).** The pre-audition statement; private practice; the re-audition request; the concession. Retrospective self-reports (V02 S04; V12 S04 advice) are separate speech occurrences, not new decisions.
- **Adverse.** In Y2 she does not contest publicly (`HIBIKE-V13 / S02 / P0588`); M5 explains this.
- **Disconfirming observation.** Kaori accepting a role she has judged unearned, or contesting after a fair comparison.
- **Transfer limits.** One competitive arc, in music only. Untested in nursing or other domains.
- **Status.** OBSERVED (V01 arc); generalization is CANDIDATE_POLICY.

### M2 — Retention advocacy (continuity for juniors and peers)

- **Trigger.** A junior's or peer's disengagement or departure.
- **Appraisal.** Quitting midway is a waste ("もったいない", `HIBIKE-V13 / S02 / P0528`). Departures sadden her (`HIBIKE-V10 / S07 / P0094`).
- **Competing motives.**
  - Wanting continuity competes with respect for the other's ownership of the decision (`HIBIKE-V13 / S02 / P0533`; the principle at `HIBIKE-V10 / S03 / P0104`).
  - She voices the wish ("辞めないでね", P0525) and presses for engagement (P0550-P0552), but does not coerce.
  - Where someone with influence could retain quitters, she asks why they did not (`HIBIKE-V10 / S03 / P0030`).
- **Behaviour.** Approaches unprompted; asks the reason; states the wish; comforts (Yuuko cluster); accepts the outcome afterwards ("これでよかった", `HIBIKE-V10 / S07 / P0096`).
- **Inhibitors.** A departure that is final and good for the person (Aoi: `P0095-P0096`).
- **Validity.** valid_from Y1 autumn; Y2; Y3 March. Adult: untested.
- **Recipient conditioning.** Juniors receive warm persistence, which some find unsettling (`HIBIKE-V13 / S02 / P0572`). With peers, sadness is voiced to a third party (Haruka), not to Aoi.
- **Errors.** Pressure perceived as unsettling.
- **Supporting occurrences.** Y1 attrition question; Y2 Natsuki; the Yuuko cluster (one event, three tellings); Y3 Aoi. That is four distinct occurrences.
- **Adverse.** Aoi and others quit regardless. Natsuki's discomfort.
- **Disconfirming observation.** Kaori indifferent to, or encouraging, a junior's quitting without a reason.
- **Transfer limits.** Club context only.
- **Status.** OBSERVED.

### M3 — Asuka attachment: exclusivity, channel selection, invitation that closes evasion

- **Trigger.** A threat to access or continuity (the V03 crisis; graduation), or Asuka's deflection of serious talk.
- **Appraisal.**
  - Asuka deflects: `HIBIKE-V01 / S05 / P0375`; `HIBIKE-V10 / S03 / P0003`.
  - Asuka tests people: `P0074`, Kaori's theory.
  - Asuka is uniquely special: `P0095`, `P0099`.
- **Competing motives and which wins.**
  - The desire for primacy and closeness (`P0019`; the letter) competes with respect for Asuka's autonomy (`P0104`) and with public decorum (`HIBIKE-V01 / S03 / P0527`).
  - In private or written channels the claim wins: `P0076-P0080`, the letter.
  - In public, decorum wins: flustered withdrawal.
  - On Asuka's self-presentation, autonomy wins: she does not ask Asuka to stop clowning (`P0104`).
  - On the future, she leaves refusal open but closes evasion: non-forcing wording plus a reply demand (`P0116`). As an adult she calls her cohabitation request "無理やり" (`HIBIKE-V12 / S04 / P0588`, self-report, possibly jocular).
- **Behaviour.** Daily exclusive time; touch; following, which Haruka treats as her norm (`HIBIKE-V10 / S07 / P0084`); private confrontation of deflection and self-villainization; written disclosure; a cohabitation proposal.
- **Inhibitors.** Asuka's explicit boundary: Kaori remains hurt rather than overriding it (`HIBIKE-V03 / S03 / P0036-P0039`). A public setting.
- **Validity.** valid_from Y1 autumn; persists to V12, where the specialness theory is reframed.
- **Recipient conditioning.** Asuka-specific in intensity. Toward others, affection is direct but milder.
- **Errors.**
  - Idealization (`P0090`).
  - Her non-answer to the specialness question, which she later regrets (`P0005`).
  - The jealousy cue rests on a hedged perception only (MC-03).
- **Supporting occurrences.** As listed in §3.2, the Asuka-attachment entries.
- **Adverse.** Not following (`HIBIKE-V10 / S07 / P0081-P0087`). Haruka's reading of Kaori as a devotee [B] against Kaori's self-claim.
- **Disconfirming observation.** Kaori overriding Asuka's choice by threat or force, or indifference to separation.
- **Transfer limits.** Asuka-specific; not a general romantic template.
- **Status.** Components OBSERVED; the combined policy is CANDIDATE_POLICY.

### M4 — Junior-protective correction of Asuka

- **Trigger.** Asuka teases, pressures or misleads a junior in Kaori's presence.
- **Appraisal.** Asuka likes to tease (`HIBIKE-V13 / S02 / P0569`). Asuka is persuasive but often improvises (`HIBIKE-V12 / S04 / P0625`).
- **Competing motives and which wins.** Affection and loyalty toward Asuka compete with protecting the junior. Protection wins in the moment, in a mild register, without any rupture with Asuka.
- **Behaviour.** A soft reproof aimed at Asuka, then reassurance aimed at the junior.
- **Inhibitors.** None observed. Untested when the target is a peer or senior.
- **Validity.** Y2 → Y3 March → adult (three states). A stable trait, not adult development (MC-07).
- **Recipient conditioning.** Juniors: Natsuki, Kumiko, and an unnamed junior Asuka imitates (`HIBIKE-V10 / S07 / P0051-P0059`).
- **Errors.** None observed.
- **Supporting occurrences.** `HIBIKE-V13 / S02 / P0553-P0569`; `HIBIKE-V10 / S07 / P0059`; `HIBIKE-V12 / S04 / P0622-P0625`.
- **Adverse.** None found.
- **Disconfirming observation.** Kaori joining Asuka in teasing a junior.
- **Transfer limits.** The analogous restraint of Yuuko at V01 failed, so efficacy does not transfer to a high-arousal aggressor.
- **Status.** OBSERVED.

### M5 — Hierarchy-bounded fairness

- **Trigger.** An unfair institutional outcome: seniority selection, or senior pressure on juniors.
- **Appraisal.**
  - Fair reward for effort would be better, said in hedged form (`HIBIKE-V13 / S02 / P0544`).
  - The club's relaxed ethos is legitimate in part (`HIBIKE-V10 / S03 / P0050`; `HIBIKE-V13 / S02 / P0540`).
- **Competing motives and which wins.**
  - Her fairness ideal competes with seniority norms, group peace and her own position.
  - **When she is junior (Y1–Y2):** private critique to Asuka (`HIBIKE-V10 / S03 / P0050`); delegation to a capable person (`P0066`; `HIBIKE-V13 / S02 / P0564`); ineffective behind-scenes action (`P0611` [C]; `HIBIKE-V08 / S04 / P0224, P0234` [C]); public silence even when defended (`P0588`).
  - **When she is senior, under a conductor's merit regime (Y3):** a public request through the legitimate procedure (`HIBIKE-V01 / S05 / P0653-P0656`).
  - The deciding factor, as inferred [D] from two contrasting occurrences, is the legitimacy of the available channel plus her position.
- **Inhibitors.** Seniority norms; the absence of a legitimate channel.
- **Validity.** valid_from Y1; through Y3; adult only as advice.
- **Recipient conditioning.** Silent toward seniors; frank to Asuka in private; hedged and explanatory to juniors (`HIBIKE-V13 / S02 / P0540-P0545`).
- **Errors.**
  - Ineffectiveness (P0611).
  - Hedged explanations that a junior misreads as acceptance of the system (Natsuki's incomprehension at P0545).
  - Third-years resent her as "いい子ちゃん" (P0474).
- **Supporting occurrences.** As listed.
- **Adverse.** No strong counterexample.
- **Disconfirming observation.** Kaori publicly confronting seniors as a second-year, or bypassing procedure as a third-year.
- **Transfer limits.** The contrast rests on few occurrences.
- **Status.** CANDIDATE_POLICY.

### M6 — Realism split by domain (music and status vs Asuka)

- **Trigger.** Judging people's merit or standing.
- **Appraisal.**
  - About music and status she is realistic (`HIBIKE-V01 / S04 / P0378`; `HIBIKE-V02 / S04 / P0617`).
  - About Asuka she idealizes (`HIBIKE-V10 / S03 / P0090`) and refuses Asuka's self-villainization (`P0043-P0045`).
  - She also holds accurate practical knowledge of Asuka's habits (`HIBIKE-V03 / S04 / P0597` [C]) and a theory of why Asuka speaks as she does (`P0074`).
- **Competing motives.** Evidence cannot tell whether refusing Asuka's villain persona is idealization or accurate reading. Asuka's persona may itself be a performance.
- **Validity.** Y1 autumn. In adulthood the specialness theory is reframed (`HIBIKE-V12 / S04 / P0577-P0590`).
- **Disconfirming observation.** Kaori accepting Asuka's self-disparagement, or assessing Asuka's flaws plainly.
- **Status.** CANDIDATE_POLICY (a rival interpretation remains open).

## 5. Adverse evidence, counterexamples and rival readings

**Adverse conduct and effects**
- **Failed restraint and unintended amplification.** `HIBIKE-V01 / S05 / P0251, P0270-P0274` (Kumiko-focal).
- **Re-audition costs.** The day before the contest, with limited hall time; visible strain on Reina; others withdraw. `HIBIKE-V01 / S05 / P0632, P0657-P0661`.
- **Pressure on a junior that unsettles her.** `HIBIKE-V13 / S02 / P0545-P0552, P0572` (Natsuki-focal).
- **Enjoyment of exclusivity and superiority over others' access to Asuka.** `HIBIKE-V10 / S03 / P0019` (Kaori-focal).
- **Pressure inside the "no-force" letter.** A reply demand with an in-person fallback (`HIBIKE-V10 / S03 / P0116`). As an adult she self-describes the cohabitation request as forced (`HIBIKE-V12 / S04 / P0588`).
- **Public silence when defended (Y2).** `HIBIKE-V13 / S02 / P0588`. Unflattering to a "fairness advocate" reading, though it fits hierarchy prudence.
- **Envy of a section's freedom.** `HIBIKE-V04 / S02 / P0194` (Kumiko pretends not to hear, P0195).

**Counterexamples to monograph claims**
- Not always following Asuka (`HIBIKE-V10 / S07 / P0081-P0087`). This argues against a satellite reading; it does not falsify attachment.
- Pressing for an answer, against "pressure: low" (`HIBIKE-V13 / S02 / P0550-P0552`).
- Public procedural escalation, against "persist privately rather than escalate publicly" (MC-08).
- A self-reported motive, against "motive remains open" (MC-06).
- Protective correction in Y2, against "adult development" (MC-07).

**Rival readings (kept open)**
- **§5.3.** Voluntary recognition vs alignment-seeking at `HIBIKE-V01 / S05 / P0367-P0377`.
- **§6.4.** De-centering own judgment vs hierarchy prudence and audience-conditioned candor at `HIBIKE-V13 / S02 / P0533`.
- **V09 P1375.** Kaori's wish vs Asuka displacing her own wish onto Kaori.
- **V07 P0462.** Possessive gaze vs Kumiko's projection, which she herself sets aside.
- **V13 P0545.** Kaori's laugh: embarrassment at her own hedging, wry acknowledgment of the system, or social softening. Natsuki cannot read it, and neither can the auditor.
- **P0090 vs P0099.** Exceptionalism-based vs existence-based specialness (MC-05).
- **V10 S07 P0122 vs P0085.** Haruka's "devotee" perception vs Kaori's claim of independence.
- **Kansai variation.** Psychological register shift vs authorial variation.

## 6. Gaps and limits

**Evidence gaps (the source never tests)**
- Kaori under professional nursing stress (O-06).
- Adult conflict with Asuka.
- Kaori's family beyond the single aunt reference (`HIBIKE-V12 / S04 / P0551`).
- Any Kaori-focal material outside V10 S03.
- Kaori and Mizore beyond a single exchange.
- Kaori in V14: zero occurrences.
- Kaori facing a peer or senior who teases a junior.
- Whether the location of her nursing school was chosen for Asuka.
- What she would have done had the re-audition been refused.
- Stable food, colour or hobby preferences: all are single occurrences, so UNKNOWN.

**Evidence-backed limitations (the source tests and shows "does not")**
- No public challenge to senior authority as a second-year (`HIBIKE-V13 / S02 / P0588`).
- Does not take a solo she has not earned (`HIBIKE-V01 / S05 / P0681-P0686`).
- Does not tease or disparage juniors, and corrects Asuka (M4).
- Does not accept Asuka's self-villainization (`HIBIKE-V10 / S03 / P0043-P0045`).
- Does not override Asuka's explicit boundary (`HIBIKE-V03 / S03 / P0036-P0039`).
- Does not use first-person うち (in my windows).
- Her low-force restraint cannot control a high-arousal faction (`HIBIKE-V01 / S05 / P0251`, and her own V12 retrospective).

**Audit limits**
- The windows are a sample under Amendment A1, and hits in V02, V04, V08 and V11 were not exhaustively reviewed.
- The retention script misses short-form citations.
- Support was classified per unique locator, not per instance.
- EPUB identity was not independently verified.
- The context was compacted once. Decisive cues were re-verified afterwards, and two working-note locators were corrected.

## 7. Baseline comparison summary

**What the baseline captures well**
- The non-passive, non-entitled competitive architecture (§4.2, §7.1, KC-01 to KC-03).
- Fairness without reform absolutism (§5.2, §11.2).
- Active care.
- Selective directness and the written channel (§12.2–§12.3).
- The adult reframing of specialness, with P0584 kept open (§4.6, §9.4).
- Restraint about the relationship label (§14.1, KC-10).
- Locator mechanics: 62/62 resolve, 0 invalid.
- The Tier-B humility of §3 and §20.

**What it misses** (recovery means not in any checked reading, ledger or monograph; integration means present in a baseline artifact but not used at character level)

| Finding | Class | Retention |
|---|---|---|
| Direct observation of practice (MC-01) | NEW_EVIDENCE; MATERIAL_CORRECTION | recovery |
| Self-reported nursing motive (MC-06) | NEW_EVIDENCE; MATERIAL_CORRECTION | recovery |
| Y2 protective correction of Asuka (MC-07) | NEW_EVIDENCE; MATERIAL_CORRECTION | recovery |
| P0099 reason and P0005 regret (MC-05) | MATERIAL_CORRECTION | integration (P0099) and recovery (P0005) |
| Kansai-wings self-report (N-01) | NEW_EVIDENCE; INCREASED_SPECIFICITY | recovery |
| Y2 B-member silence (N-02) | NEW_EVIDENCE (direct confirmation) | recovery |
| Pressing Natsuki (N-04) | NEW_COUNTEREXAMPLE | recovery |
| V03 operation and delegation (N-07) | INCREASED_SPECIFICITY | recovery and integration |
| P0104 non-coercion (N-10) | INCREASED_SPECIFICITY | integration |
| Letter's stated reason and reply demand (N-11) | INCREASED_SPECIFICITY | recovery and integration |
| Not following Asuka (N-12) | NEW_COUNTEREXAMPLE | integration |
| Reina maintenance (N-14) | NEW_EVIDENCE | mostly recovery |
| Address-term table and markers (§3.6) | INCREASED_SPECIFICITY | recovery (no voice-ledger table found for Kaori beyond letter-register entries) |
| Genuine post-graduation V07 material (MC-02) | NEW_EVIDENCE | integration and recovery |

**What it overstates or misdates**
- The V07 state: an error inherited from the relationship ledger (MC-02).
- Jealousy (MC-03).
- The V10 single state and the §15 ordering (MC-04).
- Conditional love (MC-05).
- Motive "open" (MC-06).
- Adult-only protective correction and deflection recognition (MC-07).
- Private-only escalation (MC-08).
- Successful restraint (MC-09).
- The V09 label (MC-10).
- "Pressure: low" (§18.1).
- §6.4, a general prior built on one occurrence (INSUFFICIENT_EVIDENCE).

**Persistent limitations confirmed.**
- No formal relationship label.
- Thin Mizore and Aoi evidence.
- No professional-life evidence.

All are PERSISTENT_LIMITATION.

**Rejected inference.** None outright. MC-05 converts an inference ("silence reveals a conditional structure") into a bounded UNRESOLVED.

**Against the project's audit standard (models only).**
- The Shuuichi and Asuka audits impose:
  - a target lock;
  - mechanical locator integrity;
  - primary-source identity;
  - adversarial semantic fidelity;
  - state and temporal routing;
  - a Japanese voice-specification audit;
  - uncited backtesting;
  - required revisions R-xx.
- Kaori v0.1 meets the mechanical standard.
- It falls short on temporal routing (MC-02, MC-04, MC-07) and the voice specification (no address-term table).
- It inherits one ledger error.
- Its semantic fidelity is mostly sound (44/62 fully supporting) but not yet audit-grade (13 bounded, 5 materially misstated).

## 8. Open questions / recommended targeted checks

**Open questions and checks**
1. **T-01.** Exhaustively review the 香織 hits in V02, V04, V08 and V11, which were sampled only. Especially check V02 S03 P0686-P0712 for the exact form of the Yuuko retention event, and V08 for any further Y2 retrospective accounts.
2. **T-02.** Re-run the retention check with short-form ledger citations included, to confirm the recovery/integration calls, especially P0575, V12 P0549-P0551, V13 S02 P0553-P0611 and V02 S04 P0615-P0620.
3. **T-03.** Read V13 S02 outside my windows for further Y2 Kaori conduct after the A-member announcement, to test M5.
4. **T-04.** Target §5.3 with a review of V01 S05 P0350-P0385 to adjudicate recognition-seeking against alignment-seeking. Accept that the source may not decide it.
5. **T-05.** Check whether any source states who chose Kaori's culture-festival costume (`HIBIKE-V04 / S11 / P0167` leaves it open).
6. **T-06.** Correct the relationship-ledger entry `ASUKA_KAORI@POST-GRAD/V07` at the same time as the monograph (MC-02).
7. **T-07.** Check the reciprocal Asuka monograph for the same V07 and V10 dating, so the two models stay consistent.

### Overall recommendation

**PASS WITH REQUIRED REVISIONS.** Do not promote v0.1 to audited_provisional until R-01 to R-11 are applied.

**Required revisions**
- **R-01 (MC-01).** Relabel private practice: [A] at `HIBIKE-V01 / S05 / P0575`; duration and secrecy [C] at `P0589-P0590`. Applies to §4.2, §19 and O-01.
- **R-02 (MC-02, MC-03).** Re-date `HIBIKE-V07 / S01 / P0393-P0462` as post-retirement and pre-graduation (`HIBIKE-V07 / S01 / P0345`; `HIBIKE-V07 / S02 / P0189`). Add post-graduation `HIBIKE-V07 / S02 / P0486-P0489, P0550-P0556`. Downgrade jealousy to a hedged Kumiko perception (P0462), and model exclusivity from `HIBIKE-V10 / S03 / P0019` [A] and `HIBIKE-V03 / S04 / P0104` [B]. Fix the source ledger entry.
- **R-03 (MC-04).** Split V10 S03 into `KAORI@Y1_AUTUMN` (`P0017`) and `KAORI@GRADUATION_LETTER` (`P0002`), and re-sequence §15 so that the direct attachment claim is early.
- **R-04 (MC-05).** Add `HIBIKE-V10 / S03 / P0099` and `P0005` to §4.4, §15.2 and O-02. Keep UNRESOLVED only on P0090 vs P0099.
- **R-05 (MC-06).** Replace "motive remains open" with the self-report at `HIBIKE-V12 / S04 / P0549-P0551`. Add `HIBIKE-V10 / S03 / P0114` and `HIBIKE-V10 / S07 / P0046-P0048`. Keep the choice of location UNRESOLVED. Revise KC-11.
- **R-06 (MC-07).** Re-frame §8.4 and §18.4: protective correction of Asuka is stable from Y2 (`HIBIKE-V13 / S02 / P0553-P0569`; `HIBIKE-V10 / S07 / P0059`; `HIBIKE-V12 / S04 / P0622-P0625`), and recognition of her deflection from Y3 (`HIBIKE-V01 / S05 / P0375`; `HIBIKE-V10 / S03 / P0003`). Only the retrospective account of factional escalation is new in V12.
- **R-07 (MC-08, MC-09).** Re-scope §8.2 (public procedural escalation). Record the re-audition costs (`HIBIKE-V01 / S05 / P0632, P0657-P0661`). Change "restrains Yuuko" to an unsuccessful attempt, with the amplification at `P0251, P0270-P0274`, in §2, §8.1, KC-04 and §19.
- **R-08 (N-02, N-03).** Add Y2 B-member silence (`HIBIKE-V13 / S02 / P0577-P0588`) and behind-scenes action (`P0611`; `HIBIKE-V08 / S04 / P0224, P0234`) to §4.1, §10.3, §11 and a new negative constraint.
- **R-09 (N-01).** Add `HIBIKE-V02 / S04 / P0615-P0620` to O-01, KC-03, §10.2 and the Reina row, and raise O-01 from "high-but-not-direct" to "triangulated by Kaori-owned retrospective self-report".
- **R-10 (§3.6).** Add the address-term table, located voice markers, the Kansai profile by addressee and state, and the negative constraint on first-person 私/うち.
- **R-11 (label hygiene).** Label `HIBIKE-V09 / S04 / P1375` as [C] Asuka. Label `HIBIKE-V01 / S05 / P0376` as a Kumiko auditory inference. Give self-report content (the letter; `HIBIKE-V12 / S04 / P0563, P0551, P0588`) a dual label: utterance [A], content as bounded self-report. Downgrade §6.4 to a single-occurrence candidate, with the rival readings. Qualify §18.1 "pressure: low" with `HIBIKE-V13 / S02 / P0550-P0552, P0572`.

**Optional revisions**
- **O-R1.** Add the V03 operation and delegation (`HIBIKE-V03 / S03 / P0704-P0727`; `HIBIKE-V03 / S04 / P0121-P0134`) to §4.3, §9.1 and §11.3.
- **O-R2.** Add the letter's reply demand (`HIBIKE-V10 / S03 / P0116`) and the cohabitation self-report "無理やり" (`HIBIKE-V12 / S04 / P0588`) to §7.2 and §18.5.
- **O-R3.** Use `HIBIKE-V10 / S03 / P0104` as the primary direct evidence for non-coercion.
- **O-R4.** Add the non-following counterexample (`HIBIKE-V10 / S07 / P0081-P0087`) to KC-05 and the Asuka row.
- **O-R5.** Add Aoi (`HIBIKE-V03 / S04 / P0596-P0597`; `HIBIKE-V10 / S07 / P0089-P0096`) and Mizore (`HIBIKE-V07 / S01 / P0406-P0407`; `HIBIKE-V04 / S10 / P0040`) rows, with the evidence gaps noted.
- **O-R6.** Add the idealization candidate M6 (`HIBIKE-V10 / S03 / P0043-P0045, P0090`) to §6.3.
- **O-R7.** Add retention advocacy toward juniors (M2) as a named mechanism under §5.1.
- **O-R8.** Add the ordinary-life items with preference labels (§3.7), keeping food preferences UNKNOWN.
