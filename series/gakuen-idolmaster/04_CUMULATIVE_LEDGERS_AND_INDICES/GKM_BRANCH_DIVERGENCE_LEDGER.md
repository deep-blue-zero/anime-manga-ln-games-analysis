---
title: "Gakuen Idolmaster V2 - Branch Divergence Ledger"
project: "Gakuen Idolmaster"
document_type: "persistent ledger"
version: "2.4"
source_lock: "GAKUMAS V2 Source Locks 1.0–1.3"
initialized: "2026-08-13"
last_updated: "2026-12-06 — Source Lock1.3 dated continuity and affiliation controls; 2026-11-26 — separate Saki Dear and Unit Story sleep evidence"
status: "active; cumulative; dated entries retain their source boundaries"
---

# BRANCH DIVERGENCE LEDGER

## Schema

| field | meaning |
| --- | --- |
| branch_id | stable branch-family identifier |
| track_scope | route in which the branch occurs |
| source_family | files composing the branch |
| variants | mutually exclusive states |
| invariant_candidate | what may be compared across states |
| biography_safe | YES / CONDITIONAL / INVARIANT-ONLY / NO |
| confidence | high / moderate / tentative |
| notes | unresolved mapping or cautions |

## Phase 1 entries

| branch_id | track | source family | variants | invariant candidate | biography safe | confidence | notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| BR-S1-OPEN | P1[IDOL] | `opening-normal-*`, `opening-true-*` | conditional route-start fragments | initial work posture, Producer address, self-presentation | INVARIANT-ONLY | high | do not concatenate all openings |
| BR-S1-STEP1 | P1[IDOL] | `after-step-1-normal-01..03` | selected development scenes | response to training, weakness, care, work | INVARIANT-ONLY | high | exact gameplay selector not reconstructed |
| BR-S1-MID | P1[IDOL] | `after-audition-mid-failure` + normal 01..04 | failure; four explicit success grades | defeat response, standard of success, self-evaluation | CONDITIONAL / INVARIANT-ONLY | high | Saki sources directly distinguish highest through barely passing |
| BR-S1-STEP2 | P1[IDOL] | `after-step-2-normal-01..03` | selected development scenes | later training adaptation | INVARIANT-ONLY | high | not a three-scene required sequence |
| BR-S1-FINAL | P1[IDOL] | `after-audition-final-failure` + normal 01..04 | failure; four success grades | final-pressure response, Producer relationship | CONDITIONAL / INVARIANT-ONLY | high | mutually exclusive results |
| BR-S1-END | P1[IDOL] | `ending-normal-01..05`, `ending-true-01` | five normal endpoints; one true-labeled endpoint | end-state desire and relationship | NO for event merge; INVARIANT-ONLY for traits | high | exact mapping from result grade to ending number remains local |
| BR-S2-A | P2[IDOL] | `after-audition-a-normal-02/03` | two successful presentations | early N.I.A. self-assessment | CONDITIONAL | high | exact grade/condition semantics not universalized |
| BR-S2-B | P2[IDOL] | `after-audition-b-normal-02/03` | two successful presentations | response to rising public pressure | CONDITIONAL | high | exact grade/condition semantics not universalized |
| BR-S2-MIDFAIL | P2[IDOL] | `after-audition-mid-failure-01` | qualification/ranking failure | recovery behavior | CONDITIONAL | high | unsuccessful branch cannot precede FINALE in same run |
| BR-S2-FINAL | P2[IDOL] | character final failure/normal + `presult_002` failure/normal/true | failed objective; success; FINALE first | response to audience/fan-based judgment | CONDITIONAL / INVARIANT-ONLY | high | branch labels distributed across pstory and presult |
| BR-S3-WORLD | P3 | common vs Saki vs REVERSI exposition | Sena-current; Ume-current/Sena-former; REVERSI special | stable H.I.F. reform rules | NO for champion merge; YES for shared rules | high | world-state branch exists before competition result |
| BR-S3-SELECTION | P3[TRACK] | common Selection fragments + character success/failure + presult | failure; qualification | response to harsher Selection | CONDITIONAL | high | three-exam rule invariant; exact fragment assembly partly technical |
| BR-S3-FINAL | P3[TRACK] | final exposition + character final + presult | non-victory/failure; normal completion; Prima Stella true-labeled | pressure response, song choice, Producer partnership | CONDITIONAL / INVARIANT-ONLY | high | prescribed/free rounds invariant |
| BR-U1-PTRACK | U1 vs individual P tracks | entire unit story versus one-idol Produce routes | ensemble Producer assignment; individual assignment | Producer pedagogy repeated across structures | NO for biography merge; INVARIANT-ONLY for repeated traits | high | U1 is track-level branch, not an optional result |
| BR-CHAMPION-HISTORY | U1 / P3-C / P3-SAKI | U1 ending and P3 starts | Saki summer champion; Sena current; Ume current | institution's seasonal title logic only | NO | high | missing transitions must not be invented |
| BR-PRODUCER-13 | P1/P2 across 13 idols | all character routes | thirteen parallel selected-idol biographies | repeated Producer methods | NO for event merge; INVARIANT-ONLY for method | high | one Producer is not presumed to complete all routes sequentially |

## Filename-semantics rule

A trailing numeric suffix is classified only after source inspection. It may encode:

- result grade;
- technical part position;
- dialogue-pool index;
- stage number;
- runtime composition fragment.

The ledger must not infer one universal meaning from filename shape.

## Phase 3 — Saki-specific branch entries

| branch_id | track | source family | variants | invariant candidate | biography safe | confidence | notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| BR-SAKI-P1-RESULT | P1-SAKI | Saki mid/final result files and endings | failure; four graded successes; normal endpoints; true-labeled endpoint | standards of excellence, affective discharge, demand for analysis, resistance to “completion” praise | CONDITIONAL / INVARIANT-ONLY | high | ordinary failure cycle is comparable; no one biography contains every result |
| BR-SAKI-P1-SCENEPOOL | P1-SAKI | `opening-*`, `after-step-*` | alternate/conditional developmental scenes | body-history, plateau anxiety, Producer reliance, care practice | INVARIANT-ONLY | high | do not narrate every pool member sequentially |
| BR-SAKI-SUMMER-CHAMPION | D-SAKI vs U1 vs D-UME | `adv_dear_hski_021–023`; `adv_unit_01-04_20..25`; `adv_dear_hume_022.txt` A1 204–216 | Ume wins summer Prima Stella in D-SAKI; Saki wins in U1; Sena wins in D-UME | summer H.I.F. as title/succession pressure | NO for result merge | high | HSCA-002: D-UME Ume calls herself the loser (297); Saki calls it a draw (303–309) and says she caught up (350). Neither line adjudicates Saki's placement. |
| BR-SAKI-P3-WORLD | P3-SAKI vs P3-C | Saki world explanation and common Series 3 | Ume incumbent/Sena former; Sena incumbent | winter H.I.F. reform, Selection, prescribed/free rounds | NO for champion merge; YES for shared rules | high | Saki's route must not inherit Sena-current fact from common track |
| BR-SAKI-P3-RESULT | P3-SAKI | Saki selection/final fragments, result wrappers, Dear Idol 036–037 | selection failure/success; final non-victory/normal; true-labeled Prima Stella; D-SAKI narrative victory | response to title pressure and Producer–idol accumulated production | CONDITIONAL | high | Dear Idol supplies the richest personal victory narrative; system files remain branch wrappers |
| BR-SAKI-COMMUNICATION | C-SAKI | communication episodes 000–019 | internally ordered multipart episodes; globally floating song/relationship states | linguistic voice, song self-interpretation, leisure, care, partnership | CONDITIONAL / C2-C4 | moderate-high | do not impose numeric episode order as exact chronology without internal anchors |
| BR-SAKI-PEVENT | PE-SAKI | 83 Produce Events | run-conditioned school/activity/job/advice scenes | repeated habits, competence, care, revision behavior | INVARIANT-ONLY | high on C3 status | later event/support pass decides which ordinary patterns survive broader evidence |
| BR-SAKI-SONG-SELF | D/C-SAKI | `Fighting My Way`, `Campus mode!!`, `がむしゃらに行こう！`, `Wildest Flower`, `GO MY WAY!!`, H.I.F. songs | distinct self-models and narrative placements | controlled disclosure, appropriation, propulsion from deficiency | INVARIANT-ONLY until AV | moderate | textual dramaturgy is established; sonic continuity remains pending |
| BR-SAKI-U1-PREMONITION | C3 @ U1 | `adv_unit_01-04_04.txt` A1 225–227, 462, 575, 676–681 | Three-way `藤田さん` / `月村さん` / `咲季さん` choice; Saki's premonition occurs in the third branch | U1 nightmare and insomnia remain shared U1 scenes | NO for branch merge | high | HSCA-046; `SAKI-L058`, `LOC-HSCA-046A` |
| BR-SAKI-UME-FEAR *(2026-11-07)* | D-SAKI vs U1 | `adv_dear_hski_009`, `adv_dear_hski_022`, `adv_dear_hski_025`, `adv_dear_hski_026` vs `adv_unit_01-04_13`, `adv_unit_01-04_15`, `adv_unit_01-04_18`, `adv_unit_01-04_21` | waking forecast before a contest Saki goes on to win (D-SAKI); post-defeat nightmare months before the summer H.I.F. (U1) | Saki’s fear that Ume will stop finding her worth competing against and leave her behind, not only fear of losing rank; in both tracks the actual Ume contradicts the imagined abandonment and asks for Saki’s continued presence | INVARIANT-ONLY; NO for event merge | high | recorded under method §4.3 from `GKM_CORE_01_HANAMI_SAKI.md` v2.1 §3.6.1 and `GKM_RELATIONSHIP_SYSTEMS_I_HANAMI_REVERSI_AND_SYNGUP.md` §3.5.1; dream-Ume (`04_13`) is Saki-imagined and never Ume evidence; the nightmare, the sleeplessness shown in that sequence and the `悔しくなかったら` confession belong to U1. *Written qualification (HSCA-049, 2026-11-26).* D-SAKI separately gives Saki’s request that the Producer hear her doubts each night until the audition and her later own account of company until she felt sleepy (`adv_dear_hski_025.txt` L894–898 and `adv_dear_hski_026.txt` L60–75). Both are distinct from the U1 night sequence. The number of nights and the location of the preceding exchange remain open. |

## Phase 3 — Kotone branch notes

| branch/state | source family | divergence rule | analytical consequence |
| --- | --- | --- | --- |
| `P1[KOTONE]` result ladder | Series 1 pstory | failure/normal/strong result states are alternatives | use to infer standards and response patterns, not cumulative biography |
| `P2[KOTONE]` result ladder | Series 2/N.I.A. pstory | result states are alternatives; Series 2 presupposes successful P1 macro-progress, not one exact grade | failure language may reveal fear without becoming canonical result |
| no Kotone `P3` pstory in Source Lock | pstory inventory | snapshot absence | do not fabricate Series-3 gameplay chronology; later H.I.F. evidence comes through Dear/modular sources |
| `D-KOTONE` H.I.F. | Dear 21–27 | coherent late longitudinal state | can be analyzed as Dear-route development without claiming missing P3 mechanics |
| `U1` Re;IRIS | Unit Story | separate coherent unit track | use for capacity/comparison, not as automatically shared P-route past |
| `cidol 011` Re;IRIS dream/alternate state | Idol Communication | explicitly comparative/dreamlike state | reveals preference/possibility, not literal P-route biography |


## Phase 3 — Mao branch notes

| branch ID | track | source family | divergent states | invariant character evidence allowed | merge rule | confidence | note |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `BR-MAO-P1-RESULT` | `P1[MAO]` | 31 Series-1 objects | intermediate/final failure; graded normal successes; true-labeled ending | reactions to evaluation, cute/cool anxiety, stage appetite, failure persistence | **NO additive result biography** | high | weak/strong/true outcomes map possibility-space |
| `BR-MAO-P1-END05` | `P1[MAO]` | `ending-normal-05` | low-performance branch includes practice avoidance / desire to give up | reveals that self-acceptance does not make motivation frictionless | branch-specific only | high | counterevidence to seamless growth story |
| `BR-MAO-P2-RESULT` | `P2[MAO]` | 11 Series-2 objects | N.I.A. failure/success paths | protector behavior, fan/rival orientation, competitive grief | **NO result merge** | high | subordinate trap/help scenes are route possibilities, not fixed sequence |
| `BR-MAO-P3-SELECTION` | `P3-C[MAO]` | `selection-failure-01` vs `selection-normal-02` | fail qualification / survive with weakest hand | late “ugly struggle can still be cool” and strategic self-use | conditional | high | shared P3 rules come from common exposition |
| `BR-MAO-P3-FINAL` | `P3-C[MAO]` | `final-failure-01` vs `final-normal-02` plus Dear late route | final failure / nonfailure gameplay states; Dear has its own Prima Stella culmination | persistence and title pressure can cross-inform only when scope named | **DO NOT force one exact gameplay result into Dear** | high | Dear 036 is D-MAO authority for its victory state |
| `BR-MAO-D-U1` | `D-MAO` vs `U1` | Dear route vs Unit Story 01 | solo longitudinal producer relation vs ensemble dorm/unit context | stable senior-care traits may be compared | no biography merge | high | U1 Mao remains a supporting senior, not the Dear protagonist |
| `BR-MAO-COMMU` | `C-MAO` | rank-3 communications | modular song/life scenes with floating placement | relational self, succession, acting craft, preferences | invariant-only unless internally dated | high | do not construct one exact order from numeric episode labels |

## Phase 3 - Lilja branch/route notes

| branch object | classification | rule |
| --- | --- | --- |
| `P1[LILJA]` | C1 within P1 | coherent first Produce progression; do not merge result grades into one exact biography |
| `P2[LILJA]` | C1/C3 | N.I.A. success/failure fragments show confidence and failure semantics; exact results are branch-scoped |
| `P3-C[LILJA]` | C3 fragments | only four Lilja pstory fragments exist in Source Lock: selection failure/normal and final failure/normal |
| `D-LILJA` | C1 longitudinal Dear track | coherent 001-037 arc; Dear 036 REVERSI victory/Lilja Prima Stella authoritative only here |
| `M-LILJA` | C4/modular | idol communications/events supply song, culture, family, ordinary life, and performance hypotheses; chronology must be source-adjudicated |
| REVERSI public-history material | D-LILJA / modular | relationship publicity is usable evidence for dyad/production but not a license to merge Sumika's future V2 route wholesale |
## China branch topology delta

| track/state | evidence | status | do-not-merge rule |
| --- | --- | --- | --- |
| `P1[CHINA]` | 31 Series-1 pstory objects / 813 messages | coherent route family | result branches remain conditional; P1 true ending is not every P1 outcome |
| `P2[CHINA]` | 11 Series-2/N.I.A. pstory objects / 149 messages | coherent result-state family | supports macro progression but does not dictate exact D-CHINA scene history |
| `P3-C[CHINA]` | 4 Series-3 fragments / 33 messages | **conditional fragments only** | never reconstruct a complete China Series-3 Produce biography from these files |
| `D-CHINA` | Dear 001–037 | strong longitudinal character track | Dear 036 Prima Stella victory is authoritative **inside D-CHINA only** |
| `M-CHINA` | cidol/events/live/growth/startup | modular | use for character invariants and compatible texture, not forced chronology |

China's four P3-C fragments are `selection-failure-01`, `selection-normal-02`, `final-failure-01`, and `final-normal-02`. Their coexistence with D-CHINA victory is possibility-space evidence, not contradiction requiring collapse.
## Shinosawa Hiro branch control

| branch / track | source | divergence | rule |
| --- | --- | --- | --- |
| `P1[HIRO]` | Series 1 Produce Story | normal/failure result states around early hobbyist growth | use for P1 trait/result evidence only; do not force one audition grade universally |
| `P2[HIRO]` | Series 2 Produce Story | N.I.A. success/failure texture; low-ability pleasure begins changing | branch-scoped evidence for desire-to-improve transition |
| `P3-C[HIRO]` | Series 3 four fragments | selection failure, selection normal, final failure, final normal | **conditional result fragments only**; no complete P3 route exists in Source Lock 1.0 |
| `D-HIRO` | Dear 021-037 | winter H.I.F. path culminating in Dear 036 Prima Stella | distinct longitudinal authority; victory does not overwrite P3-C failure branches |
| `M-HIRO` | Produce Events / idol commus / live / startup | modular ordinary-life, song/image, work and social evidence | use as compatible trait/relationship evidence only when continuity does not require a specific result state |

P3 failure fragments are analytically valuable because they prove that separation/ending has become genuinely frightening. They must not be read as having occurred in the same result state as D-HIRO's Prima Stella victory.

## Phase 3 — Rinami branch divergence

- **P1[RINAMI]**: coherent Series-1 route; late-blooming third-year, produced-natural onee-san strategy, technical recovery, public validation.
- **P2[RINAMI]**: coherent Series-2/N.I.A. result progression; competition becomes desirable without erasing care.
- **P3-C[RINAMI]**: Source Lock 1.0 contains only four conditional result fragments: `selection-failure-01`, `selection-normal-02`, `final-failure-01`, `final-normal-02`. Treat as result-state evidence only.
- **D-RINAMI**: Dear 001–037 longitudinal route; includes summer-H.I.F. loss/homecoming, H.O.F., and Dear 036 Prima Stella. **Do not merge Dear 036 into P3-C result states.**
- **M-RINAMI**: Produce Events, CIDOL/song commus, live/growth/startup provide modular evidence; assign to longitudinal chronology only when explicit.
- Explicit Dear 037 confession/vow is D-RINAMI authority. Do not silently project that exact outcome into every modular or conditional state.

## Phase 3 — Sumika branch divergence

- **P1[SUMIKA]**: coherent Series-1 route; strategic noninvestment gradually gives way to owned frustration, renewed training and top-idol intent. *Scoped 2026-11-15 (GKM-SAA-134): this progression holds for the true ending and `ending-normal-01`/`-03`; `ending-normal-04`/`-05` keep a face-saving continuation as an alternative state (see the dated section below).*
- **P2[SUMIKA]**: coherent Series-2/N.I.A. result progression; public success and seriousness are established without guaranteeing one exact result grade globally.
- **P3-C[SUMIKA]**: Source Lock 1.0 contains only four conditional result fragments: `selection-failure-01`, `selection-normal-02`, `final-failure-01`, `final-normal-02`. Treat as result-state evidence only.
- **D-SUMIKA**: Dear 001–037 longitudinal route; summer selection loss, body reconstruction, REVERSI, public trauma disclosure and Dear 036 Prima Stella. **Do not merge Dear 036 into P3-C failure states.**
- **M-SUMIKA**: Produce Events, CIDOL/song commus, live/growth/startup supply modular trait, song, relationship and work evidence; assign chronologically only when internally anchored.
- P3 selection-failure explicitly allows the REVERSI unit/promise to end in that result state; P3 final-failure instead has Sumika and Lilja make a new next-year rivalry promise. These outcomes must not be sequenced as one history.


## Phase 3 — Ume branch divergence

- **P1[UME]**: coherent Series-1 Produce route; supplementary-admit beginning, slow-start development, Saki-centered competitive orientation and early fan-facing correction.
- **P2[UME]**: coherent Series-2/N.I.A. result progression; winning/losing etiquette and broader public competition deepen Ume's rivalry ethics.
- **P3-C[UME]**: Source Lock 1.0 contains only four conditional result fragments (`selection-failure-01`, `selection-normal-02`, `final-failure-01`, `final-normal-02`). Treat as result-state evidence only; **do not fabricate a complete Series-3 route**.
- **D-UME**: Dear 001–037 longitudinal trajectory; includes equality/fear, victory over Saki, post-pursuit individuation, H.I.F. development and Dear 036 Prima Stella. Do not merge D-UME victory into P3-C.
- **M-UME**: Produce Events, CIDOL/song commus, live/growth/startup provide modular relationship, body, song, fan and family evidence; place longitudinally only when internally anchored.
- Dear 036–037's `world's strongest idol` formulation is D-UME authority, not a universal endpoint automatically inherited by every result branch.

## Phase 3 — Misuzu branch divergence

- **P1[MISUZU]**: coherent Series-1 Produce route; post-SyngUp! state, self-paced developmental contract, selective effort and early solo formation.
- **P2[MISUZU]**: coherent Series-2/N.I.A. progression; jealousy, public competition and social/rival pressure become more explicit.
- **P3-C[MISUZU]**: Source Lock 1.0 contains only four conditional result fragments. Treat them as result-state evidence only; **do not fabricate a complete Series-3 biography**.
- **D-MISUZU**: Dear 001–037 longitudinal trajectory; includes Temari/Rinha reconfiguration, H.I.F. defeat, wrong-path overtraining, Producer mutuality and Dear 036–037 Prima Stella/night-sky summit. D-MISUZU outcomes do not automatically overwrite P3-C.
- **M-MISUZU**: Produce Events, six CIDOL/song-commu clusters, live/growth/startup provide modular work, care, song, fan and unit evidence; place longitudinally only when internally anchored.
- The temporary-unit/Begrazia material does not imply permanent SyngUp! restoration; unit membership is modular and can coexist with solo identity.

## Juo Sena branch and state controls - Phase 3

| track | source count | permitted use | prohibition |
| --- | ---: | --- | --- |
| `P1[SENA]` | 31 Produce Story objects | early ceiling, perfect-image management, failure/normal/true-labeled response space | do not assemble mutually exclusive outcomes into one biography |
| `P2[SENA]` | 11 N.I.A. objects | external legitimacy, strategy, recognition, stat-defying performance, changed loss response | do not treat one result branch as universal ranking fact |
| `D-SENA` | Dear 001-027 | strongest longitudinal developmental spine from retirement plan to generative supremacy | do not overwrite P1/P2 branch states mechanically |
| `M-SENA` | CIDOL, Produce Events, live, growth, startup | modular character, work, song, relationship, and institutional evidence | exact chronology remains source-specific |
| `P3[SENA]` | 0 | none | do not invent or infer a Series-3 Produce Story route from other characters' routes |

**True-labeled caution:** `ending-true-01` supports a true-labeled P1 state, including intensified possession/history language. It does not authorize treating all P1 results, Dear, and later modular stories as one literal uninterrupted sequence.

**Cross-track invariant:** Sena's competence, command, measurement habit, possessive recognition, fear of stagnation, and hunger for meaningful opposition recur across state families. The meaning of retirement, loss, and ownership changes substantially by track and development stage.

## Tsubame branch controls — 2026-08-16

- `P1[TSUBAME]` = 31 Series-1 Produce Story objects.
- `P2[TSUBAME]` = 11 Series-2/N.I.A. Produce Story objects.
- `D-TSUBAME` = Dear 000–027 longitudinal route.
- `M-TSUBAME` = modular song/idol communications.
- **No Series-3 Produce Story is present in Source Lock 1.0. Do not create or cite `P3-C[TSUBAME]` from absence.**
- Dear's summer/winter H.I.F. state must not be projected automatically into P1/P2 chronology where the source does not establish equivalence.
- `クライアイ` can inform thematic/voice analysis across the character model but remains modular unless a stronger placement is established.



## Source Lock 1.1 — transcript refresh, 2026-11-12

| branch ID | track | source family | divergent states | invariant character evidence allowed | merge rule | confidence | note |
| --- | --- | --- | --- | --- | --- | --- | --- |
| BR-R86-HIF-RESULT | D-KOTONE / D-SENA / D-TSUBAME and corresponding P3 | GKM-R86-01–03 | Dear 036 winners respectively Kotone, Sena, Tsubame. P3 final-failure names Sena, Kotone, Sena respectively | continued professional purpose and rivalry can be compared | preserve each winner in its track | high | Selection-failure and normal fragments give no later winner |
| BR-R86-KOTONE-037 | D-KOTONE | `adv_dear_fktn_037.txt` L380–504 | `あります` and `ありません` produce distinct exchanges | Kotone's restriction on a verbal reply and continued collaboration | only common scenes may be claimed as branch-invariant | high | D031 first praise branch is empty |
| BR-R86-MAO-HIRO | M-MAO 018 / M-HIRO 022 | GKM-R86-08 | Mao has one offered prompt before Producer pledge. The player, via the Producer, chooses whether Hiro recaps | common later work in each commu | keep gated words and recap framing visible | high | Hiro choice changes recollection presentation |
| BR-R86-SCHOOL | P3 common lesson | GKM-R86-09 | each school lesson has three selection-dependent teacher answers | Asari treats different explanations as valid | preserve target-specific remarks and versioned ruby | high | Sena and Ume answers are different prompts |
| BR-R86-CAMPAIGN | E027→E030 and M campaign witnesses | GKM-R86-05, 06, 08 | E027 sports-drink with Sena, Misuzu and Temari. M first-round apparel variants name local leads. E030 has Lilja lead perfume with the Hanamis, while M briefs distinguish local selection | students help create briefs and performances | compare structure with separate casting and facts | high | no presumed reconciliation of sponsor, slot or casting |

## Source Lock 1.2 — transcript refresh, 2026-11-15

| branch ID | track | source family | divergent states | invariant evidence allowed | merge rule | confidence | note |
| --- | --- | --- | --- | --- | --- | --- | --- |
| BR-R88-HKNE-DEAR | Kanae Dear | GKM-R88-01 | 006 publication replies; 010 local register; one-option prompts in 001 and 008 | publication, Kanae's surprise, and China's positive response are shared. The two prompts have different scene-level results. | qualify Producer intent and Kanae's responses by option | high for topology | Hiro's suspicion precedes the choice; Kanae's L138 suspicion is one branch |
| BR-R88-HKNE-RESULT | Kanae Produce 001 | GKM-R88-02 | mid and final each have four distinct passing scripts and one failure; reaction menus after announcements | fear of visible failure, learning from China, and differentiated self-evaluation recur | result and post-result response are separate C3 coordinates | high | final passes anticipate live; mid-failure retry remains a proposal |
| BR-R88-HKNE-END | Kanae Produce 001 endings / live | GKM-R88-02, GKM-R88-06 | two normal endings name failed productions; true depicts post-live commitment; four pairs of live wrappers | emerging interest occurs in multiple result states | preserve individual endings, wrapper pairing and open dispatch conditions | high | files labelled `normal` include failure; true eligibility unverified |
| BR-R88-HKNE-ACT | Kanae activity 017 and 018 | GKM-R88-03 | two-option setups and follow-ups; first follow-up choice has nested two-way `Condition` (bought/sold out or victories/defeat) | both pursuits can test restraint and initiative | displayed options and condition outcomes have different roles; predicates unresolved | high for raw topology | alternative cheesecake / ordinary non-versus play branches |

## Source-to-analysis audit corrections — 2026-11-15

Source authority: the owner-authorized change plan of the source-to-analysis audit of 2026-11-15, as landed by the content editors in the homes named in the note column, plus findings whose canonical home is this ledger (for those, A1 was re-read by the ledger editor and is marked so). Existing rows stay as issued; the rows below add branch families or annotate a named row. GKM-SAA-213 (whether Kanae's voice narrates China's P3 selection-failure documentary) receives a row only after the audiovisual queue confirms it.

| branch ID | track | source family | divergent states | invariant evidence allowed | merge rule | confidence | note |
| --- | --- | --- | --- | --- | --- | --- | --- |
| BR-TEMARI-D010 | D-TEMARI | `adv_dear_ttmr_010` L156–L224 | choice 1: the Producer says Misuzu is currently the better idol while adding that he would rather produce Temari (L156–L213); choice 2: Temari concludes he has wanted her from the start (L214–L224) | Temari's origin disclosure in the shared scenes | quote the "Misuzu is better" line as choice 1 only | high | GKM-SAA-182; new Temari branch set; CORE-Temari §16.8 |
| BR-TEMARI-D013 | D-TEMARI | `adv_dear_ttmr_013` L35–L42; L403 against L818 | Kotone or Saki as Temari's partner for the promotion | the partner's reaction differs; Temari's own acts are reported invariant (audit comparison) | partner reactions stay branch-scoped | high for topology | GKM-SAA-182; CORE-Temari §16.8 (line-by-line check of Temari's acts not repeated there) |
| BR-TEMARI-D005 | D-TEMARI | `adv_dear_ttmr_005` L138–L161 | three-way choice of the Producer's reply when Temari tells him to pose like an idol for her photo; Temari answers `知ってる`, `……うわ、ノリノリで気持ち悪い。` or `やめてあげない。` | tonal variants of one teasing exchange | quote a reply only with its choice | high (A1 re-read by the ledger editor) | GKM-SAA-182; register entry |
| BR-TEMARI-P1 | P1[TEMARI] | `adv_pstory_001_ttmr_after-audition-final-failure-01` L21–L58; `adv_pstory_001_ttmr_ending-true-01` L60–L170 | the failure exchange (denial of being depressed; hurt at "disastrous") is choice 1; the expansion from "world's best to the Producer" to a world-scale goal is choice 2 of the true ending | the core invariants hold across branches | the quoted scenes are branch-scoped | high | GKM-SAA-182; CORE-Temari §3.1.2 |
| BR-TEMARI-SALES | M-TEMARI (Produce Event 002) | `adv_pevent_002_ttmr_sales_*-01/-02` pairs | in the pair checked, the -01 and -02 files differ only in the Producer's closing line in each of the three choice branches (L36, L50, L64) | the shared work scene | treat the pair as one scene with two closing evaluations | high for the checked pair (A1 re-read by the ledger editor) | GKM-SAA-182; register entry |
| BR-KOTONE-P1-FEAR | P1[KOTONE] | `adv_pstory_001_fktn_after-audition-mid-failure-01` L62; `after-audition-final-failure-01` L91; `after-step-2-normal-03` L133; `ending-normal-05` L36 | a recurring, branch-scoped fear that poor results will make the Producer give up on her (`見限` / `見捨て`; `契約解除` in the `ending-normal-05` trunk) | the fear as a recurring possibility | possibility space, not cumulative biography | high | GKM-SAA-011; CORE-Kotone §3.1.4, §11.6 |
| BR-LILJA-P1-FEAR | P1[LILJA] | `adv_pstory_001_kllj_after-audition-mid-failure-01` L49; `after-audition-final-failure-01` L114; `ending-normal-05` L40–L85 | a branch-only fear that the Producer will stop producing her (mid-failure choice 1; final-failure choice 3; `ending-normal-05` choice 2); the `ending-normal-05` shared tail answers it with a formal renewed request as if it were invariant | — | a shared tail can treat a branch-only state as habitual; cite the fear with its choice | high | GKM-SAA-060; CORE-Lilja §14, §20 |
| BR-CHINA-PRODUCE-INV | P1/P2/P3-C[CHINA] | `adv_pstory_003_kcna_final-failure-01` L38–L54; `adv_pstory_003_kcna_selection-failure-01` L88–L109; `adv_pstory_001_kcna_after-audition-final-normal-01` L41–L71; P3 `selection-normal-02`; P2 `ending-normal-02` | apology to supporters first (P3 failures); frustration read as growth (P2 final failure); success held as provisional (P1 final-normal-01 choice 1); `立派なアイドル` redefined as striving (P3 selection-normal-02); "believe in me" (P2 ending-normal-02) | these responses recur across result states | the fragments stay separate from D-CHINA | high | GKM-SAA-210 (PARTIAL: the P1 `せんせい` variant was not landed, no locator); CORE-China §24.8, CHINA-C34 |
| Shinosawa Hiro branch control (note) | outside Hiro-owned tracks (C4 relative to D-HIRO) | `adv_dear_kcna_013` L153–L164; `adv_dear_kcna_014` L39–L81; `adv_dear_ttmr_029` L69 | in D-CHINA and D-TEMARI Hiro is partly produced by Sena, and in D-CHINA she says her situation is almost being produced by China's Producer | the Hiro core's Producer-relationship conclusions are scoped to Hiro's own tracks | do not merge host-track producing relations into D-HIRO | high | GKM-SAA-219 (PARTIAL: "China's Producer claims part of the credit" is not in the cited A1 and is not recorded); CORE-Hiro §0, §9.1 |
| BR-HIRO-P1-HINGE | P1[HIRO] | `adv_pstory_001_shro_after-audition-mid-failure-01` L39; `after-audition-final-failure-01` L27–L34, L39, L53–L60, L149; `ending-true-01` L127–L168 | the frustration hinge is partly branch-conditional: mid-failure choice 1 (she cannot understand `悔しい`); in the final failure her tears belong to the shared trunk (L27–L34, before the choice group at L39), choice 1 holds only her naming of the feeling as frustration and sorrow (L53–L60), and choice 3 holds "I cannot keep losing" (L149); the P1 true ending affirms the partnership over the dream, the inverse of D-HIRO | the final-failure tears (shared trunk) | cite each branch state with its choice; HIRO-C05 has track variants | high (A1 re-read by the ledger editor, delta sweep) | GKM-SAA-070 (verifier V3 fix: tears moved from choice 1 to the shared trunk); CORE-Hiro §5.1, §20, §21; EVM-Hiro HIRO-C05 |
| BR-HIRO-STRUCTURE | M-HIRO (Produce Event 002); P1[HIRO]; live | `adv_pevent_002_shro_sales_*-01/-02` (24 pairs); `adv_pstory_001_shro_ending-normal-04` L29; `ending-normal-05` L25; `adv_live_shro_001_start-04-01`, `end-04-01` | in every sales pair the -01 and -02 files differ only in the Producer's closing line, in each of the three choice branches; P1 `ending-normal-04` and `-05` follow a `模擬演習`, not a live | the shared work scene; the post-exercise debrief | treat each sales pair as one scene with two closing evaluations; whether live start/end-04 lack crowd commands because of a crowdless setting is an audiovisual question routed to the Carbon queue, and no setting is asserted | high for the text (A1 re-read by the ledger editor); live-04 setting OPEN | GKM-SAA-221; register entry; AV routing by X19 |
| BR-RINAMI-P-PATTERN | P1[RINAMI], P2[RINAMI], P3-C[RINAMI] | P1 `after-audition-final-failure-01` L51, L95, L111–L117; `ending-normal-05` L17; P2 `final-failure-01` L67; P2 `b-normal-03` L68; P3 `final-normal-02` L11, L17 | across result states the pattern runs from borrowed belief to self-felt frustration to owned ambition | the pattern, not any one result | parallel to, not identical with, D-RINAMI; P3-C remains four fragments | high | GKM-SAA-072; CORE-Rinami §8 |
| P1[SUMIKA] (annotation) and P3-C[SUMIKA] | P1[SUMIKA]; P3-C[SUMIKA]; P3-C[LILJA] | `adv_pstory_001_ssmk_ending-normal-04` L36–L49, L96–L114; `ending-normal-05` L26–L31, L122–L131; `ending-true-01` L92; `adv_pstory_003_ssmk_final-failure-01` L108–L112; `adv_pstory_003_kllj_final-failure-01` L45–L59; `adv_pstory_003_ssmk_selection-failure-01` L53–L92; `adv_pstory_003_kllj_selection-failure-01` L59–L69 | the P1 progression holds for the true ending and `ending-normal-01`/`-03`, while `-04`/`-05` keep a face-saving continuation; P3 final-failure evidence divides into P3-C[SUMIKA] (rivalry) and P3-C[LILJA] (shared-dream rally); in both selection-failure fragments Sumika reaches for resignation or soothing closure, and in P3-C[LILJA] Lilja resists | Sumika's reach for closure after selection failure | label each P3 fragment by its owning track | high | GKM-SAA-134, HSCA-171; CORE-Sumika §6, §19; EVM-Sumika SUMIKA-C10, C28 |
| BR-MISUZU-D027 | D-MISUZU | `adv_dear_hmsz_027` L323–L440 | a three-way choice on the Producer's motive: love of idols, the grandest movement, or an urge to make history | the dream beyond one person and `あなたをトップアイドルにする` (L376–L440) | cite the motive only with its choice | high | GKM-SAA-141; CORE-Misuzu §16 |
| BR-R86-HIF-RESULT (annotation) | P3 final-failure for D-TSUBAME; D-TSUBAME 037 | `adv_pstory_003_atbm_final-failure-01` L37; `adv_dear_atbm_037` L181 | in the P3 final-failure state Tsubame judges that she cannot become a hero; in the D-TSUBAME victory state she says she became the idol she wanted to be | professional resolve survives both states | her hero self-evaluation is outcome-conditioned | high | GKM-SAA-260; Tsubame winter refresh, "Rivalry survives the title" |
| BR-R88-HKNE-RESULT (annotation) | Kanae Produce 001 | `adv_pstory_001_hkne_after-audition-final-failure-01` L18; `before-audition-final-normal-01` L114–L119; `after-audition-mid-normal-03` L29–L46; `ending-normal-04` L80–L83; `ending-normal-02` L56–L65, L87–L95 | shared stake: losing her place beside China (final-failure-01); option-bound: the `近侍` position (option 3), topping the hierarchy (option 1), failure barring her return to China (option 2), `欲` / `エゴ` unfit for a servant but admissible for an idol (`ending-normal-02`, both options) | the stake of her place beside China | keep option-bound stakes with their options | high | GKM-SAA-100; KANAE Produce Series 001, "Recurring stakes across states" |
| BR-MAO-COMMU (annotation) | C-MAO and D-MAO | `adv_cidol-amao-3-018_03` L17, L174; `adv_dear_amao_023` L574; `adv_dear_amao_024` L255–L269; `adv_dear_amao_026` L95 | not invariant-only: CIDOL 018_03 L17 presupposes D-MAO 023 L574 and 024 L255–L269, and L174 recalls D-MAO 026 L95, anchoring CIDOL 018 after D-MAO 026 where both tracks apply | — | relative order only | high | GKM-SAA-195; `GKM_COMMU_REVISION_86_DEEP_READING.md` |
| `P3[SENA]` (annotation) | P3-C[SENA] presupposed | `adv_pevent_003_cmmn_school_1-006-02` L5, L13; `adv_pevent_003_cmmn_school_3-005-02` L5, L13 | Source Lock 1.0 lesson variants ending `-02` presuppose a P3-C[SENA] run (the Producer as Sena's `担当`; a `4連覇` defence) | none beyond the lesson exchanges | C3 conditional states; the Sena Series-3 Produce Story family is still absent from Source Lock 1.0, so no biography follows | high | GKM-SAA-116; continuity map §3.3, §8 |

## Carbon character and claim write-through — 2026-11-25

| Branch or state | Accepted evidence at its scope | Remaining boundary |
| --- | --- | --- |
| `BR-R86-KOTONE-037` · D-KOTONE | Native bounded SRC-0024 Sept 12 choice 1 gives the printed stem and L512–523 continuation. The streamer masks the first turn around 7944.7–7948.5 s. The turn reaches about 7970.5 s. SRC-0025 Sept 21 gives choice 2 timing and an edition-specific compact comparison. | The same choice in both versions and identical performance across versions remain OPEN. The locked script's two verbal-reply limitations remain common. [Current recording control](../05_AUDIOVISUAL_ANALYSIS/03_FUJITA_KOTONE/GKM_KOTONE_CARBON_AV_UPDATE_20261125.md) |
| Lilja Dear 037 | `adv_dear_kllj_037.txt` L321 selects the answer, and L367–375 is shared after the branches. L380 later tests a still condition. | The drawing shown does not identify the earlier choice by itself. Loaded voice and native picture comparisons retain their own edition limits. [Current Lilja AV](../05_AUDIOVISUAL_ANALYSIS/05_KATSURAGI_LILJA/GKM_LILJA_CARBON_AV_UPDATE_20261125.md) |
| `LOC-SAA-291C` · P3 China selection failure | `adv_pstory_003_kcna_selection-failure-01.txt` L91–99 uses a blackout and narrator role. Three Kanae-coded takes align in the captured mix at 43.77, 50.77 and 55.02 s, flanked by China-coded takes near 36.64 and 62.40 s. | Texture and role do not collapse this result fragment into D-CHINA or name an in-world narrator. [Current China AV](../05_AUDIOVISUAL_ANALYSIS/06_KURAMOTO_CHINA/GKM_CHINA_CARBON_AV_UPDATE_20261125.md) |
| `BR-R88-HKNE-RESULT` · Kanae Produce 001 | Native A, C and True results are attested in the specified captures. The B/D compilation presents associated ending dialogue with uploader letter graphics. Seven transition scripts and sixteen wrapper takes have matched sound evidence. | Native B/D HUD, exact rendered conditions, lesson/supply2 Run B tails and dispatch from overlapping thresholds remain OPEN. [Current Kanae evidence and inspection](../05_AUDIOVISUAL_ANALYSIS/14_HIWATARI_KANAE/GKM_KANAE_EVIDENCE_AND_INSPECTION.md) |
| `BR-HIRO-STRUCTURE` and AV-CARBON-SAA-221 | Indexed Hiro asset onsets at about 134.62, 139.42 and 184.53 s, along with the song comparison, bind the D `光景` dance rehearsal wrapper. The same recording moves on to a separate E narrative ending. Native grade badge, exact spoken rendering and how two written closing lines align to the single ending voice still need their specific evidence. | [Documentary and perceived state](../05_AUDIOVISUAL_ANALYSIS/07_SHINOSAWA_HIRO/GKM_HIRO_CARBON_CHARACTER_RECONCILIATION_20261125.md) |
| Misuzu C performance · AV-CARBON-SAA-241 | The recorded Misuzu-coded opening assets match the C-stage capture at about 3.08 and 5.18 s. The written messaging labels the character Ume, while the actor and voice assets identify Misuzu. The runtime speaker label remains OPEN. | [Current Misuzu scope](../05_AUDIOVISUAL_ANALYSIS/11_HATAYA_MISUZU/GKM_MISUZU_CARBON_CHARACTER_RECONCILIATION_20261125.md) |


## Source Lock 1.3 — participant affiliations and unproven source joins (admitted 2026-12-05; integrated 2026-12-06)

The original branch ledger remains intact. The following rows add merge controls, not a newly discovered gameplay selector or deletion of any earlier branch. Original source identities and raw bindings are in the [revision93 delta](../01_CORPUS_AUDIT_AND_SOURCE_LOCK/GKM_SOURCE_DELTA_20261205.tsv); the two current source-facing studies supply the scoped interpretation.

| branch ID | track | source family | divergent states | invariant evidence allowed | merge rule | confidence | note |
| --- | --- | --- | --- | --- | --- | --- | --- |
| BR-R93-E031-AFFILIATION | E031-MAO versus E031-TSUBAME | GKM-R93-06: `adv_event_031_main-01/02/03.txt` versus `adv_event_031_main-04/05/06.txt`; [reading](../03_SOURCE_FACING_READINGS/02_STORY_EVENT_READINGS/GKM_EVENT_031_AND_REVISION_93_SUPPORTS_READING.md) | Mao-Producer recruitment and dorm week versus Tsubame-Producer recruitment and several-day Amaya-home stay; each has its own consultation and naming state | Comparable complementary craft, conflict and responses to help, with each statement kept in its source construction | NO confirmed additive biography; C3-like participant separation, not a verified dispatch predicate | high for affiliations and local order; OPEN technical selection | No explicit branch/choice selector found in these A1 files; similar drink-bar memory does not make the stays consecutive |
| BR-R93-COMMUNICATION-JOINS | M-MAO023 / M-TSUBAME020 / E031 | GKM-R93-01/02/06: `adv_cidol-amao-3-023_01/02/03.txt`; `adv_cidol-atbm-3-020_01/02/03.txt`; Event031 six scripts; [communication](../03_SOURCE_FACING_READINGS/01_CHARACTER_CORE_READINGS/GKM_COMMUNICATION_REVISION_93_MAO_TSUBAME_DEEP_READING.md) and [event](../03_SOURCE_FACING_READINGS/02_STORY_EVENT_READINGS/GKM_EVENT_031_AND_REVISION_93_SUPPORTS_READING.md) | Each communication is internally ordered; the repeated noir/duet premise does not establish a complete interleaving with either Event031 construction | Domain-specific expertise and distinct partner responses may be compared | CONDITIONAL comparison; no automatic appointment, stay or final-live merge | high for internal order; cross-family join OPEN | Mao023 part02 L117–313 is explicitly two years earlier, returning to present L316–321; retain that boundary in any excerpt |
| BR-R93-SUPPORT-JOINS | C4 support states relative to new communications/Event031 | GKM-R93-03/04/05: support2-0085, support3-0116, support3-0117, all admitted parts; [readings](../03_SOURCE_FACING_READINGS/02_STORY_EVENT_READINGS/GKM_EVENT_031_AND_REVISION_93_SUPPORTS_READING.md) / [arcade](../03_SOURCE_FACING_READINGS/01_CHARACTER_CORE_READINGS/GKM_COMMUNICATION_REVISION_93_MAO_TSUBAME_DEEP_READING.md) | No mutual-exclusion or technical branch predicate established; separately modular show, arcade and menu/play states, with internal recalls | Situated care, learning, competitive pleasure and stopping counterexamples | C4 comparison; no additive global biography or invented developmental onset | high for the source-local facts; exact wider placement OPEN | Support3-0117 part01's survey improvement and part02's accepted advice do not establish advice-to-tasting chronology or causality; preserve unnamed recipient and relationship-specific physical permission |

The separate `adv_event_unit_introduction-01.txt` L7–19 names no members or event. It selects neither Event031 affiliation and does not join the communication and support states. New Source Lock1.3 text contributes no native UI/dispatch observation and no new Gate E/F/G closure; earlier recording editions and source-lock scopes remain as recorded.
