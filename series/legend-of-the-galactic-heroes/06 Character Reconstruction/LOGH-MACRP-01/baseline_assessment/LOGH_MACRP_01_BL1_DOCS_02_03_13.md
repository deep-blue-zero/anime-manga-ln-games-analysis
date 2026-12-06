---
title: "LOGH MACRP-01 baseline inventory BL1 — Documents 02, 03 and 13"
artifact_id: "LOGH-MACRP-01-BL1"
artifact_type: macrp_baseline_inventory_record
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
macrp_run_id: LOGH-MACRP-01
participant_role: "principal-support context BL1 (baseline inventory; packet-only, independent context)"
working_plane_sha256: "ebc7db8351cdbc2ab584697a2836b8454ea91702493b309ea816bc5909cfffe5"
sanitization: "Committed unaltered except that Japanese runs longer than 25 characters were truncated (protocol Section 6.6), local absolute paths were replaced with neutral descriptions, and this front matter was prepended."
---

# BL1: Baseline inventory of Documents 02, 03 and 13

Run: LOGH-MACRP-01, principal-support context BL1.
Scope: `02_REINHARD_VON_LOHENGRAMM_CHARACTER_AND_PHILOSOPHY.md` (read in full), `03_YANG_WENLI_CHARACTER_AND_PHILOSOPHY.md` (read in full), `13_COMPARATIVE_REFERENCE_MATRICES_AND_OPEN_QUESTIONS.md` (read in full).
Method: close reading, followed by targeted locator spot-checks with grep/sed against the working-plane chapter files in `logh_text/`. Chapter files are aligned with the book chapter headings: `M02-C06` opens with `第六章　勇気と忠誠`, and an internal-heading check found no misaligned splits. Section anchors below are the documents' own headings. Nothing here is new character interpretation; source observations appear only to test locators or to show that material exists but was not extracted.

Rating scale: NONE / THIN / MODERATE / SUBSTANTIAL, describing what is actually on the page in these three documents.

---

## 0. Cross-cutting finding: many locators in 02 and 03 point to the wrong chapter

I spot-checked about 16 citations in 02 and about 17 in 03 against the chapter files. Roughly half point to the wrong chapter, usually the next one (cited chapter = actual + 1). A uniform +1 numbering offset could explain part of the pattern, for example counting a cast page or prologue as chapter 1. It does not explain all of it: several citations are exactly right (`M02-C09`, `M05-C08`, `M08-C05`, `M10-C10`, `G04-C01`), and the gaiden errors are +2 or name the wrong story. The method document's own example locator, "M02, Chapter 7 「誰がための勝利」, Westerland decision sequence" (`LOGH_Full_Series_Analytical_Method_v1.md` § III.1), also fails: the decision is in `M02-C06`, and ヴェスターラント occurs 0 times in `M02-C07`.

### Doc 02 locator audit

| Claim (doc 02 section) | Cited | Found in source | Status |
|---|---|---|---|
| Sebastian lacks will/ability to support himself (III.1) | `G01-C03 「クロプシュトック事件」` | `G01-C02` (父親セバスティアン…意欲にとぼ…) | WRONG |
| `自分の正当な権利を主張しない者は…` (III.3) | `G05-DISHONOR 「汚名」` | `G05-MORNING` (Reinhard to Kircheis, after 弱さに甘んじる奴は、おれは軽蔑する) | WRONG STORY |
| Court as spider's web (IV.1) | `G01-C04 「軍規をただす」` | `G01-C02 「蜘蛛の巣」` (宮廷とは蜘蛛の巣だ) | WRONG |
| Emperor as shield to whom Annerose's safety is entrusted (IV.2) | `G01-C04` | Same line in `G01-C02` | WRONG |
| `誠意の欠落を、ラインハルトはうやうやしさでお…` (VI.3) | `G01-C03` | `G01-C01` | WRONG |
| Universe "within ten years" (VII.6) | `G03-C02` | `G03-C01` (一○年かそこらで宇宙を手にいれてしまうかもしれん) | WRONG |
| "Asks how he can obtain it" (VII.6) | `G03-C08` | `G03-C07` (どうやって宇宙を手にいれることができるか！) | WRONG, and mischaracterized (see §9) |
| Narrator: claim near-delusional at the time (II) | `G03-C07–08` | `G03-C07` (誇大妄想にちかい空疎な歎き) | OK (range) |
| Fair courts and fair taxation formula; reform list (VII.3, VIII.1, VIII.2) | `M03-C03` (×3) | `M03-C02` (公平な裁判と、おなじく公平な税制度) | WRONG |
| Westerland: 2 million, women and children, `……わかった` (XI) | `M02-C07` (×2) | `M02-C06` (二〇〇万人を見殺しにするのか / ……わかった) | WRONG |
| `宇宙を手にお入れください` (V.3) | `M02-C09` | `M02-C09` | OK |
| Pendant at Vermilion; narrator says Reinhard made Kircheis unable to answer (XII.2) | `M05-C07–08` | `M05-C08` (彼を答えられなくしたのはラインハルト自身だった) | OK |
| Death 26 July SE 801 (XXI) | `M10-C10` | `M10-C10` | OK |
| `宇宙を手に入れたら……みんなで……` (XIX.5) | `M10-C10` | `M10-C10` | OK |
| Felix as friend to Alexander; Hilda may choose constitutional government (XVII) | `M10-C10` | `M10-C10` (仲よくしてやってくれ / 立憲体制に移行するなら、それもよし) | OK |
| Hilda: "not defeated by illness" (XVI.1) | no locator | `M10-C10` (病に斃れたのではありません), spoken by Hilda | LOCATOR ABSENT, claim exists |

### Doc 03 locator audit

| Claim (doc 03 section) | Cited | Found in source | Status |
|---|---|---|---|
| Tai-long, mother's death at five, father's death days before sixteen, money lessons (II table, III.1–4) | `M01-C02` (×7) | `M01-C01` (五歳になったとき、母親が死んだ; 一六歳になる数日前) | WRONG (systematic) |
| `独裁者は出現させる側により多くの責任がある…` (III.2) | `M01-C02` | `M01-C01` | WRONG |
| `人は人であるということじたいで自由にはなれな…` (III.3) | `M01-C02` | `M01-C01` | WRONG |
| Captain for six hours (IV.2) | `G04-C01` | `G04-C01` (大尉の生命は六時間で終わった) | OK |
| `彼の精神が司法官であったことは一度もなく…` (V.1) | `G04-C08` | `G04-C07` | WRONG |
| Econia thoughts; `もっとも単純で素朴な疑問を忘れると…` (V.3, XVI.3) | `G04-C06` | `G04-C05` | WRONG |
| Spiral-shaped thought (V.4) | `G04-C06` | `G04-C05` (しばしば螺旋状をなして回転し、結論へと直行しない) | WRONG |
| Wonders whether his absence would give followers a richer future (VI.2, IX.7) | `M08-C03` | `M08-C02` | WRONG |
| Greenhouse: one autonomous republican planet (VII.6) | `M08-C03` | `M08-C02` | WRONG |
| Majority's right to choose autocracy (VII.6) | `M08-C03` (by context) | `M08-C02` (人民多数の敵対者となる) | WRONG |
| Democratic forms as "armor for weak human beings" (VII.5) | `M08-C03` | Not located: grep of M07–M08 for 鎧/よろい/弱さ/弱い人 found nothing | UNVERIFIED |
| `何百年かにひとり出現するかどうか…` (VII.3) | `M03-C09` | `M03-C08` | WRONG |
| `慈悲深い皇帝の専制政治より…` (X.1) | `M03-C06` | `M03-C05` 「査問会」 | WRONG |
| `宙域管制` (VIII.2) | `M07` | `M07-C04` (also `M02-C07`) | OK (volume level) |
| Democracy as luxury hotel (VII.7) | `M07` | `M07-C08` | OK (volume level) |
| Unfinished essay: Reinhard as savior legend (VII.8) | `M10-C07` | `M10-C06` (深刻な意味で、民主共和主義にとっての敵対者) | WRONG |
| Death 1 June SE 800 (XX) | `M08-C05` | `M08-C05` | OK |

Consequence for the run: no locator in 02 or 03 should be reused unless it has been checked against the chapter file.

---

## 1. Reinhard von Lohengramm / ラインハルト・フォン・ローエングラム

### 1.1 Where analyzed
- **Home: Doc 02, all sections I–XXIV.** Chief anchors for character work: "II. Developmental map: five Reinhards without five separate selves"; "III. Childhood, poverty, father, and Annerose"; "IV. … 3. Aesthetic disgust as political cognition"; "VI. Early military formation across the gaiden"; "VII. The anatomy of ambition"; "IX. … 7. Command strengths and command failure mode"; "XI. Westerland: the decisive moral fracture"; "XII. Life after Kircheis: command without intimate equality"; "XVI. Illness, mortality, speed, and compressed historical time"; "XVIII. Public ruler and private person"; "XIX. Japanese voice, address, and register"; "XX. Ethical assessment"; "XXII. Evidence cautions and unresolved questions"; "XXIII. Comparative identifiers" (with "Matrix-ready ethical profile").
- **Doc 03:** "XVI. Reinhard as rival, political problem, and unrealized interlocutor"; "VII. … 8. The unfinished essay: Reinhard as realized savior legend"; "VII. … 3. Democracy for ordinary rulers".
- **Doc 13:** "II. Character matrix › A. Principal figures"; "IV. Command matrix"; "V. Relationship matrix" (three Reinhard rows); "VI. Ethical case matrix" (Westerland); "VII. Institutional failure-mode matrix" (charismatic founder dependence, personality cult); "IX. Reusable one-sentence formulations"; "X. Open questions" §§1, 4, 11, 13.

### 1.2 Coverage by workstream (Doc 02 unless noted)

| # | Workstream | Rating | What is actually there |
|---|---|---|---|
| 1 | Psychology | SUBSTANTIAL | Layered motives in "VII. The anatomy of ambition": revenge, merit, liberation, glory, aesthetic contempt, desire to possess history. Also grief converted into mission (XII.1); ethic of strength as "a psychological defense against becoming his father" (III.3); paired virtue/danger list (I); shame (XIII.4, XVIII.3). Mostly interpretive prose with few locators. |
| 2 | Cognition | MODERATE | "Aesthetic disgust as political cognition" (IV.3); habit of asking what political objective a battle serves (VI.2); command "information style" and "failure mode" (IX.7); ability to delay revenge for strategic protection (IV.2). Which priority wins is addressed case by case: glory over prudent withdrawal at Vermilion (VII.4, IX.5), personal closure over containment in the corridor (IX.6), state necessity over intervention at Westerland (XI). There is no general appraisal model and no attention analysis. |
| 3 | Interiority | THIN | A few represented-thought moments: asks at Vermilion whether he has reached his limit (XII.2); after Westerland asks whether no other path existed, with disgust "that may also be directed at himself" (XI.3, hedged). Interior reasoning in `G01-C03` is paraphrased, not quoted. The represented interior response to fatal illness (`M10-C08`: no fear of death, surprise and disappointment at dying of illness rather than in battle) is not used. |
| 4 | Behavioral microanalysis | THIN | Ceremonial politeness as a weapon (VI.3, one narratorial quote); one pendant grip (XII.2); "grieves visibly, rages, feels shame" (XVIII.3) with no instances. No recurring gesture inventory. |
| 5 | Ordinary life | THIN | "Material austerity" is asserted repeatedly (VII.5, XVIII.1, XXIII "Relation to ordinary life") with no locator and no concrete food, drink, leisure or routine. The gaiden household is treated abstractly as "ordinary happiness" (III.2). |
| 6 | Linguistic behavior | MODERATE | "XIX": `おれ` (young/private, "especially with Kircheis") vs `予` (sovereign); `卿` to officers; Kircheis's `ラインハルトさま`; ceremonial mastery; rhetorical features listed (declarative certainty, future-oriented verbs, spatial metaphors); "Emotional leakage" with the final unfinished phrase. Five Japanese sentence quotations in the document. The pronoun claims have no locators or counts, 私 is not mentioned, and address forms toward Annerose and Hilda are absent. |
| 7 | Humor and play | NONE | Nothing beyond "almost boyish in moments of rivalry or wounded pride" (XVIII.3). |
| 8 | Relationship conditioning | MODERATE | Rich relational functions for Annerose, Kircheis, Hilda, Yang, Oberstein, Reuenthal, Mittermeyer and Müller, plus the "distributed conscience" list (XII.3). All are political or moral functions, not directed behavioral differences. The only directed behavior: `おれ` with Kircheis, `卿` with officers, elaborate deference to superiors. |
| 9 | Ethics and conflict | SUBSTANTIAL | Westerland (XI, four subsections), "XX. Ethical assessment" (eight subsections incl. strongest defense and indictment), matrix-ready ethical profile, war responsibility. |
| 10 | Competence and agency | SUBSTANTIAL (professional) / THIN (transferable) | Military identity by campaign (IX.1–6), command identifiers (IX.7), administrative reform (VIII), talent recognition (X). Capacity outside the professional sphere appears once: he "cannot solve private responsibility with military decisiveness" (XIII.4). No capacity-vs-willingness analysis. |
| 11 | Longitudinal development | MODERATE | Five-phase map with "what remains stable / what changes" (II); "two flattenings" caution against retrospective sanctification and condemnation (II); "Does Reinhard become morally worse?" (XII.3); late revisions (XVII.2, XXI.2). Phases are at volume-range resolution. Intra-phase states (fever, grief, post-Yang) are named only in XIX.5 and not modeled. |
| 12 | Adversarial evidence | MODERATE | Strongest defense vs strongest indictment (XX.8); eight evidence cautions (XXII); Kircheis counterfactual limited (V.2, XXII.2); refuses to outsource Westerland to Oberstein (XI.2). No counterexamples are tested against the trait claims (e.g. austerity, "values unwelcome facts"), and no negative-constraint list says what he would not do. |

### 1.3 Probes requested by the assignment
- **Conditional mechanisms.** Mostly trait and function statements ("revolutionary autocrat", "his virtues and his danger have the same source"). Three passages come closest to a trigger-to-behavior form:
  - Westerland is narrated as a sequence (could intervene, knows the risk, recoils, consents), but it is not generalized into conditions under which state necessity wins.
  - The command failure mode: his need for a proportionate victory "can override the less glorious option" (IX.7). The trigger is implied (worthy rival, reputation at stake); there are no exceptions and no contrast case, although the doc's own Amritsar patience (IX.2) would supply one.
  - Grief converted into a concrete mission (V.3, XII.1).

  No passage specifies exceptions.
- **Ordinary life.** THIN, as rated above. The source has material: lines co-mentioning Reinhard with coffee (≈34) and wine (≈35); in `G01-C01` he crosses his legs in the command seat while Kircheis orders coffee; brushing back his hair (≈12 co-mention lines); a suppressed urge to bite his nails (one passage). None of it is extracted.
- **Japanese voice.** MODERATE (XIX). Spot-check: he uses 私 with Hilda before the coronation (`M04-C03`: 「フロイライン、なにか私に言いたいことがある…」). XIX's `おれ`/`予` binary omits this register. The address forms 姉上 (19 files) and フロイライン (29 files) are not discussed.
- **Relationship-conditioned behavior.** Functional only (see 8). No table of how he speaks or acts toward Kircheis vs Hilda vs Oberstein vs Mittermeyer vs Annerose vs Yang.
- **Professional vs personal identity.** "XVIII. Public ruler and private person" plus the `おれ`/`予` person-versus-office reading (XIX.1) and the "dominant identity" column (II). Conceptual and MODERATE. No off-duty behavior is described.
- **Characteristic errors.** Treated as large political and ethical errors: Vermilion exposure, corridor prolongation, Westerland consent, and a "risk" of premature aesthetic dismissal (Grimmelshausen, VI.4), which is stated as a risk, not shown as an error. A self-diagnosed error is not extracted: in `G03-C07` he says 「あれは驕っていたかもしれん。戦士でなく、猟…」, in the passage doc 02 cites (wrongly as `G03-C08`) only for the "how can I obtain the universe" line.
- **Longitudinal states.** See 11.

### 1.4 Form of the analysis
Predominantly trait adjectives and political-functional interpretation; for example, "a revolutionary autocrat whose moral legitimacy begins in an accurate recognition" (I). A few recurring behaviors are named: politeness as controlled contempt, asking the purpose of a battle, forgiving failure when courage is visible (X.2). One narrated decision sequence (Westerland). No conditional mechanisms with stated exceptions.

### 1.5 Locator density
About 24 distinct chapter-level locators plus about 9 volume or volume-range locators, in about 45 citation instances over 858 lines. Five Japanese sentence quotations (G05 line, `宇宙を手にお入れください`, `誠意の欠落を…`, `……わかった`, `宇宙を手に入れたら……みんなで……`) and four term-level items (`おれ`, `予`, `卿`, `ラインハルトさま`). Whole sections carry no locator: VIII.4–7, X, XII.3, XIII.1–3, XV, XVIII, XIX.1–4, XX. In the spot-check, 9 of about 16 citations were wrong (§0).

### 1.6 Epistemic labeling
The scope note promises to separate narrator judgment, historiography, inference and interpretation. In practice:
- **Labeled well.** The G05 line is marked as "character philosophy, not automatically the series' verdict". The G01 politeness line is marked "narratorial assertion". The narrator's "harsh implication" at Vermilion is labeled. Hilda's elegy is called "intimate elegy, not neutral medical fact". The narrator's statement that Kircheis would never have recommended Westerland is said to establish contrast, not proof (XI.2).
- **Interpretation stated as interior fact, without locator:**
  - The ethic of strength is "a psychological defense against becoming his father" (III.3). The relevant source, Kircheis-focalized knowledge in `G05-MORNING` that Reinhard's hatred of his father was 単質でも単色でもなかった, is not cited.
  - "So long as the universe remains unconquered, grief has a direction" (XII.1).
  - "His loneliness is partly chosen" (XVIII.2).
  - Annerose's withdrawal motive, "rather than allowing his revolution to make her its dynastic ornament" (III.2), is stated as her intention without evidence.
- **Narrator judgment carried as fact.** "His blood warms in war even when his intellect condemns the reason" (VI.2) is attributed to the gaiden without a locator or narrator label.

### 1.7 Candidate deficiencies
| Cause | Deficiency |
|---|---|
| INADEQUATE_VERIFICATION | The locator errors in §0: 9 of about 16 checked, including the Westerland decision, the reform formula and every G01 citation that was checked. |
| PRESENT_NOT_EXTRACTED | **Pendant as a recurring, conditioned gesture.** Doc 02 uses it once (Vermilion). The source shows touching or fingering it in `M03-C04`, `M03-C08` (just after Oberstein leaves), `M04-C09`, `M05-C08`, `M06-C01` (Kümmel incident; Hilda notices the gesture; he freezes when asked to let the assassin touch it), `M06-C04`, `M07-C01`, `M08-C01` (after Hilda's sharp remonstrance), and `M10-C10` (gives it to Annerose: 「姉上、このペンダントを……」). |
| PRESENT_NOT_EXTRACTED | **Represented interiority at mortal illness** (`M10-C08`: no fear of death, surprise and disappointment at dying of illness rather than in battle). XVI treats illness symbolically and institutionally. |
| PRESENT_NOT_EXTRACTED | **Father's death and Reinhard's reaction** (`G05-MORNING`, focalized through Kircheis). |
| PRESENT_NOT_EXTRACTED | **Self-acknowledged arrogance** in `G03-C07`. |
| PRESENT_NOT_EXTRACTED | **Ordinary-life details:** coffee and wine, posture, hair gesture, suppressed nail-biting. |
| PRESENT_NOT_EXTRACTED | **Emil von Selle (エミール):** 30 files, ≈50 lines co-mentioning Reinhard; absent from doc 02. |
| PRESENT_NOT_EXTRACTED | **Kümmel incident** (`M06-C01`): source describes him as 信じられないほどかたくなに; absent. |
| PRESENT_NOT_EXTRACTED | **Address and register:** 私 to Hilda (`M04-C03`); 姉上; フロイライン. |
| INSUFFICIENTLY_SPECIFIC_MECHANISM | The command failure mode (IX.7) and "aesthetic cognition" (IV.3) have no trigger conditions and no exceptions. Westerland is not generalized. Nothing discriminates when he accepts patience (Amritsar) from when rivalry overrides it (Vermilion, corridor). |
| MISSING_OPERATIONAL_ARTIFACT | No relationship-conditioned behavior table, voice exemplar bank, characteristic-error catalogue, ordinary-life inventory, or state model (fever, grief, rivalry) despite the "emotional leakage" note in XIX.5. |
| EXTRACTED_NOT_INTEGRATED (risk) | Doc 02 still calls Documents 04, 05, 09, 10 and 15 "planned" (VIII/IX.7, XI.4, XIII.4, XV.5, XIX), so it was evidently never revised after they were written. Doc 08 mentions "Emil" once, and doc 15 carries pronoun-table rows; I did not read those documents, so whether they hold Reinhard material absent from 02 is not established here. |
| EVIDENCE_GAP_SOURCE_CANNOT_CLOSE | The unrealized Yang meeting; Kircheis counterfactuals. The doc acknowledges both (XIV.4, XXII.2). |
| MISSING_SOURCE | None. Doc 02 stays inside M/G and does not use the G05 interview. |

### 1.8 Doubtful or inconsistent claims
1. **Mischaracterized gaiden line (VII.6).** "Later he asks how he can obtain it (`G03-C08`)." Source (`G03-C07`): a frustrated exclamation after a setback ("how can I obtain the universe if rebel commanders outdo me!"), not a question of method.
2. **Internal tension about Yang as "conscience".** The heading "XIV.3 Yang as external conscience" sits over text saying "Calling Yang a 'conscience' would overstate the relationship", while XII.3 lists Yang among those across whom "conscience becomes distributed".
3. **Odd temporal phrase (I).** "his final decades are compressed into several years": internally incoherent wording.
4. **Unverified generalization repeated in Doc 13.** "Material austerity" is asserted without any locator (VII.5, XVIII.1, XXIII), and Doc 13 repeats it ("Desires little material luxury").
5. **Incomplete pronoun claim (XIX.1).** The `おれ`/`予` description omits 私 register (spot-checked: `M04-C03`).
6. **Doc 13 compresses away a Doc 02 caveat.** The Doc 13 relationship matrix gives Reinhard/Kircheis "Very high, uniquely trusted" ability to contradict. Doc 02 V.2 and XI.2 stress that Reinhard bypassed Kircheis at Westerland and that the restraint had "no procedural right to review".
7. **Doc 13 claim with no Doc 02 basis.** Doc 13 Reinhard/Annerose: "Her approval enables Hilda." Doc 02 contains nothing on Annerose's approval of Hilda; its home may be Doc 04 (not read).

---

## 2. Yang Wen-li / ヤン・ウェンリー

### 2.1 Where analyzed
- **Home: Doc 03, all sections I–XXIV.** Chief anchors for character work: "II. Developmental map: from merchant's son to democratic legend"; "III. Father, childhood, money, and historical vocation"; "IV. El Facil and the manufacture of unwanted herohood"; "V. 『螺旋迷宮』: historian before 'Miracle Yang'"; "VI. Yang's intellectual method"; "VIII. … 7. Command profile"; "IX. The campaigns as a developmental sequence"; "XI. Repeated refusal of political sovereignty" (incl. "6. What he is willing to claim"); "XII. Refusal as integrity, abdication, or both"; "XVII. Tea, pension, books, and ordinary life as political end"; "XVIII. Japanese voice, irony, rank language, and indirect authority"; "XIX. Ethical assessment"; "XX. Assassination and the anti-heroic character of death"; "XXII. Evidence cautions and unresolved questions"; "XXIII. Comparative identifiers".
- **Doc 02:** "XIV. Yang Wen-li: rival, limit, and unrealized interlocutor"; IX.5–6 (Vermilion, corridor).
- **Doc 13:** "II.A Principal figures"; "IV. Command matrix"; "V. Relationship matrix" (Reinhard/Yang, Yang/Frederica, Yang/Julian); "VI. Ethical case matrix" (inquiry and arrest, Vermilion, assassination); "VII" (competence postponing reform, personality cult); "IX"; "X. Open questions" §§3, 12.

### 2.2 Coverage by workstream (Doc 03 unless noted)

| # | Workstream | Rating | What is actually there |
|---|---|---|---|
| 1 | Psychology | SUBSTANTIAL | Reluctance with three changing functions (II: aversion, principle, avoidance); distrust of heroic self-importance (VI.5); self-erasure (VI.2); "avoidance inside the ideal" (XVII.5); five possible causes of reluctance (XXII.2). Interpretive, few locators. |
| 2 | Cognition | MODERATE | Reasoning style is SUBSTANTIAL: spiral thought, strength and limitation (V.4); analogy without determinism (VI.1); inward skepticism (VI.2); uncertainty as method (VI.4); "He does not infer jurisdiction from accuracy" (VI.5). Which priority wins is explicit: civilian supremacy over tactical advantage (IX.6, XIX.1), obeying a summons vs legitimacy of the proceeding (X.3). Attention and cognitive error patterns are THIN. |
| 3 | Interiority | MODERATE | Several labeled interior moments: free-person reflection, explicitly "Yang's interior reflection" (III.3); wondering how many would care without the hero aura (IV.2); Econia questions and self-correction (V.3); self-absence thought (VI.2). The narrator verdict (V.1) is labeled. The death scene's represented thought is unused (§2.7). |
| 4 | Behavioral microanalysis | THIN | A list ("humor, slouch, domestic incompetence, dislike of ceremony, and pension fantasies", IV.4) with no instances or locators. |
| 5 | Ordinary life | MODERATE | A whole section (XVII): pension, tea, books, domestic disorder, others' labor as infrastructure; marriage (XIII.3). Entirely generic: XVII has zero locators, and there are no specific foods, drinks, routines or preferences. |
| 6 | Linguistic behavior | MODERATE | "XVIII": `私`, hedges (`と思う`, `かな`, `どうだろう`), irony, rank and address (`提督`/`閣下`), soft voice with hard limits, language under stress. Six Japanese sentence quotations in the doc (four Yang, one Tai-long, one narrator). XVIII has no locators or examples, and register is not related to particular addressees. |
| 7 | Humor and play | MODERATE (function) / zero instances | "Humor as anti-idolatry" (five functions, VI.3); "Irony and deflation" (XVIII.3); comic rhythm inherited from Tai-long (III.1). Not one joke is quoted or located. |
| 8 | Relationship conditioning | MODERATE | Frederica (XIII), Julian (XIV), Reinhard (XVI), Tai-long (III), Schönkopf's proposals (VII.2), the Yang Fleet (XV.2). Directed behavior only in fragments: Frederica and Julian "often understand feelings he phrases obliquely" (XVIII.3); quiet resistance in formal language toward superiors (XVIII.4). Nothing on Cazellnu, Attenborough, Bucock, Merkatz or other relations as behavior. |
| 9 | Ethics and conflict | SUBSTANTIAL | Vermilion, covert force after arrest, responsibility for followers, deception, assassination security, personhood and autonomy, defense and indictment (XIX); integrity vs abdication (XII). |
| 10 | Competence and agency | SUBSTANTIAL | Command profile table (VIII.7); campaigns as sequence (IX). Capacity vs willingness is addressed explicitly: "more comfortable diagnosing power than building party structures" (XVII.5), XII.2–3. Domestic incompetence is noted (XVII.3). |
| 11 | Longitudinal development | MODERATE | Seven-phase map (II) with stable traits and change; caution against projecting later doctrine backward (II); "reluctance changes function" (II); the theory matures under Reinhard (XVI.2). State-level coverage is a single paragraph, "Language under stress" (XVIII.6). |
| 12 | Adversarial evidence | SUBSTANTIAL | Integrity vs abdication arguments (XII); critique of Vermilion (IX.6, XIX.1); followers' coercion (XIX.2); ten evidence cautions (XXII), including posthumous vs living Yang; an explicit negative-constraint list, "He will not claim" (XI.6). No counterexamples are tested against behavioral trait claims. |

### 2.3 Probes requested by the assignment
- **Conditional mechanisms.** Better than Doc 02. Three passages approach mechanism form, though none has observable triggers or behavioral exceptions:
  - The Astarte five-step institutional pattern (IX.1): authority creates an unsound situation, then collapse transfers responsibility to him, then the institution rewards him without reform.
  - The refusal pattern across five contexts, with a stated exception when no lawful civilian authority exists (XI.1–5).
  - The obedience boundary, "bounded by office and law, not worship of officeholders" (X.3).
- **Ordinary life.** Conceptually developed, evidentially empty. In the source:
  - Lines co-mentioning Yang with brandy (≈28 across 26 files), tea (≈68), his beret (≈84) and head-scratching (≈30). The words brandy/ブランデー and beret/ベレー occur 0 times in the entire baseline corpus.
  - Tea-strength preference (`G04-C02`: the tea was a little too strong for his taste).
  - Feet on the desk (`M08-C02`).
  - Household visit to the Cazellnus with bavarois for Mrs Cazellnu (`M06-C02`).
- **Japanese voice.** The 私 claim survives spot-check (e.g. `M06-C02` 「私みたいに平和で無害な人間に…」; 「フレデリカ、私がいま気になっていることがあ…」, with plain-form endings to intimates). Unextracted: addressee-conditioned sentence register. Example: teineigo banter with the senior Cazellnu in `M06-C02` (「なんです、マダム・キャゼルヌのご亭主」… 「やはり奥さんでしょ」).
- **Relationship-conditioned behavior.** Functional and thin (see 8). In the death chapter `M08-C05`: joking farewell to Frederica (「宇宙一の美男子に会ってくるよ」); she brushes his hair; his final apologies (「ごめん、フレデリカ。ごめん、ユリアン。ごめ…」). None of it is extracted.
- **Professional vs personal identity.** MODERATE to SUBSTANTIAL conceptually: the El Facil hero image vs the private man ("a theory of symbolic alienation", IV.2–4); "rarely performs the title as identity" (XVIII.4); the pension as a bounded occupation (XVII.1). Evidence is thin beyond `G04-C02`.
- **Characteristic errors.** Treated: spiral delay and complexity as shelter (V.4), under-assertion (XIX.6), porous security (XIX.5), avoidance (XVII.5). Unextracted: the narrator's statement in `M06-C05` that the psychological moves of the Alliance power group and Lennenkampf 「ヤンの予測や用心のおよぶところではなかった」. This is a direct narrator verdict on a limit of his foresight.
- **Longitudinal states.** See 11.

### 2.4 Form of the analysis
Mixed. Traits ("historian forced into command", "anti-heroic hero"), a few recurring patterns (the Astarte cycle, the repeated refusals), and principle-boundary statements. It is closer to conditional form than Doc 02, but its triggers are institutional situations, not observable cues, and behavioral exceptions are absent.

### 2.5 Locator density
About 19 distinct chapter-level locators plus about 9 volume or range locators, in about 45 citation instances over 951 lines. Six Japanese sentence quotations, plus term-level items (`宙域管制`, `私`, hedges, `提督`, `閣下`). Sections with no or almost no locators: VI (one), XII, XIII, XIV (two), XV (`G02` volume only), XVII, XVIII, XIX (`M06` only). In the spot-check, 10 of about 17 citations were wrong and 1 could not be located (§0).

### 2.6 Epistemic labeling
- **Better than Doc 02.**
  - Tai-long's lesson: "formative character evidence rather than a narratorial axiom" (III.2).
  - The G04 historian line is attributed: "the narrator states" (V.1).
  - The interior reflection is labeled (III.3).
  - "Posthumous Yang differs from living Yang" (XXII.9).
- **Weaknesses.**
  - "trauma" is listed among the causes of reluctance (XXII.2) with no evidence.
  - Motives are stated as fact without locators. Examples: "He often prefers private retirement to political institution-building" (XII.2); he "wishes someone else would perform the exhausting work" (XVII.5).
  - The narrator's G04 claim that his mind was "always" that of a historian is used as the key to his "entire character" (V.1: "This distinction governs his entire character"). That extends a narrator verdict about one inquiry into a whole-life interior fact.

### 2.7 Candidate deficiencies
| Cause | Deficiency |
|---|---|
| INADEQUATE_VERIFICATION | 10 of about 17 checked locators are wrong (§0), including all seven childhood citations, both inquiry quotations, both G04 quotations, all three M08 strategic-thought citations, and the M10 essay. The "armor" claim (VII.5) is unverified. |
| PRESENT_NOT_EXTRACTED | **Death-scene interiority** (`M08-C05`: relief that Frederica and Julian are not with him; thinks of his wife; "あれ" as he sinks; final apologies). |
| PRESENT_NOT_EXTRACTED | **Foresight-limit narrator verdict** (`M06-C05`). |
| PRESENT_NOT_EXTRACTED | **Ordinary-life specifics:** brandy, beret, head-scratching, feet on desk, tea strength. Corpus-wide absent, not just absent from 03. |
| PRESENT_NOT_EXTRACTED | **Addressee-conditioned register:** Cazellnu banter (`M06-C02`); farewell joke and hair-brushing with Frederica (`M08-C05`). |
| PRESENT_NOT_EXTRACTED | **Relationships with Bucock, Merkatz, Sitolet, Jessica Edwards, Lap and Fischer** (source counts in §8): all absent from 03. |
| INSUFFICIENTLY_SPECIFIC_MECHANISM | The refusal pattern has no cue-level account of when "principle" vs "avoidance" vs "aversion" is operating (II says "the text permits all three readings in different proportions" without saying which cues decide). Humor functions have no triggers or exceptions. |
| MISSING_OPERATIONAL_ARTIFACT | No voice exemplar bank, no relationship-conditioned behavior table, no ordinary-life inventory with locators, no characteristic-error catalogue. |
| EXTRACTED_NOT_INTEGRATED (risk) | Doc 03 still calls Documents 04, 06, 10 and 15 "planned" (XIII, XV.4, XVIII, XIX.4). `G02` is used only at volume level, although Doc 06 (21 Cazellnu mentions) and Doc 12 evidently treat the diary at length (not read). |
| EVIDENCE_GAP_SOURCE_CANNOT_CLOSE | The outcome of the meeting with Reinhard; counterfactual peacetime career. Both acknowledged (XXII.7–8). |
| MISSING_SOURCE | None. |

### 2.8 Doubtful or inconsistent claims
1. **Command risk profile: Doc 03 vs Doc 13.** Doc 03 VIII.7: risk tolerance "Moderate for himself". Doc 13 IV: "high toward personal/institutional exposure". These conflict.
2. **Locator errors only, not substantive errors, in the two M03 quotations.** Doc 03 X.1 says the benevolent-emperor quotation "appears while democracy humiliates him". That is correct in substance: the quote is in `M03-C05` 「査問会」. Only the cited chapter (`M03-C06`) is wrong. Likewise the `M03-C09` principle quote is actually in `M03-C08` 「帰還」.
3. **Unverified quotation framing (VII.5).** "Armor for weak human beings" (`M08-C03`) could not be found. If it is a paraphrase, the doc presents it as Yang's description without marking it as one.
4. **Narrator scope extended (V.1).** "This distinction governs his entire character" turns a narrator verdict about the G04 inquiry into a lifetime interior claim.
5. **Unevidenced cause (XXII.2).** "trauma" as a cause of reluctance has no locator anywhere in 03.

---

## 3. Other characters in Docs 02 and 03

### 3.1 Siegfried Kircheis / ジークフリード・キルヒアイス
- **Where:** Doc 02 "V. Kircheis and the original shared project" (1–3); XI.2; XII.2; XIX.3; XXII.2. Doc 13 II.A, IV, V, IX.
- **Coverage:**

  | Workstream | Rating | Note |
  |---|---|---|
  | Psychology | THIN | Belief in the project; "loyal contradiction". |
  | Cognition, interiority, behavior, ordinary life, humor | NONE | |
  | Linguistic | THIN | `ラインハルトさま` (present in 32 files). |
  | Relationship | SUBSTANTIAL | Only relative to Reinhard, as "informal constitutional restraint". |
  | Ethics | THIN | Would have opposed Westerland (narrator-based). |
  | Competence | NONE in 02 | Doc 13 IV supplies a command row with no 02 basis. |
  | Longitudinal | THIN | Death and afterlife as relic and name. |
  | Adversarial | MODERATE | Counterfactual explicitly limited (V.2, XXII.2). |

- **Form:** functional role. **Locators:** about 5 (`G01-C03`, `M02-C09`, `M05-C07–08`, gaiden volumes); Japanese: last words and address form.
- **Deficiencies:** Kircheis exists in 02 only as Reinhard's function. Doc 13 attributes "Self-revision: High" and an operational command profile with no 02 support (EXTRACTED_NOT_INTEGRATED or unsupported; the home is presumably Doc 04/05). PRESENT_NOT_EXTRACTED: Kircheis-focalized passages such as `G05-MORNING` and `G03-C07` (his reply 「ご経験を積まれたのです」).

### 3.2 Hildegard (Hilda) von Mariendorf / ヒルデガルド・フォン・マリーンドルフ
- **Where:** Doc 02 "XIII. Hilda: political-intellectual partner, not substitute conscience" (1–4); IX.5; XVI.1; XVII.3. Doc 13 II.A, V, IX, X.1, X.11.
- **Coverage:**

  | Workstream | Rating | Note |
  |---|---|---|
  | Cognition | MODERATE | Sees the political whole; the Heinessen move. |
  | Relationship | SUBSTANTIAL | Relative to Reinhard. |
  | Competence | MODERATE | Political, not detailed. |
  | Longitudinal | THIN | |
  | Linguistic | NONE | Reinhard's フロイライン address and her わたし are not mentioned. |
  | All others | NONE | |

- **Locators:** `M05-C09`, `M09-C02–04`, `M10-C10` (about 3). The "not defeated by illness" speech is used without a locator.
- **Deficiencies:** analyzed only as a partner function (Doc 02 defers to "planned" 04). Doc 13 adds "comparatively low self-deception" with no basis in 02.

### 3.3 Annerose / アンネローゼ
- **Where:** Doc 02 III.1–2 ("Annerose as person, wound, and moral limit"); IV.2; XII.3. Doc 13 II.B, V, IX.
- **Coverage:**

  | Workstream | Rating | Note |
  |---|---|---|
  | Psychology | THIN | Emotional labor; withdrawal, with motive asserted. |
  | Relationship | MODERATE | Relative to Reinhard. |
  | Ethics | THIN | Doc 13: "ethical limit on causal blame". |
  | All others | NONE | |

- **Locators:** `G01-C03`, `G01-C04` (both wrong per §0).
- **Deficiencies:** her withdrawal motive is asserted as intention without evidence (III.2). The deathbed pendant transfer (`M10-C10`) is PRESENT_NOT_EXTRACTED. The Doc 13 claim "Her approval enables Hilda" has no 02 basis.

### 3.4 Paul von Oberstein / オーベルシュタイン
- **Where:** Doc 02 XI.1–2, XI.4; XV.1 ("necessity without affection"); XII.3. Doc 13 II.A, VI (hostage strategy), VII, IX. Doc 03 XIX.4 (passing).
- **Coverage:** Ethics MODERATE (Westerland reasoning); relationship with Reinhard MODERATE ("neither friendship nor simple manipulation"); everything else NONE.
- **Locators:** `M02-C07` (wrong).
- **Deficiencies:** relational and ethical function only. Reinhard's behavior around him (e.g. fingering the pendant after Oberstein leaves, `M03-C08`) is PRESENT_NOT_EXTRACTED.

### 3.5 Julian Mintz / ユリアン・ミンツ
- **Where:** Doc 03 "XIV. Julian Mintz: ward, student, son, and non-replicating heir" (1–4); XV; XXI.4. Doc 02 XVII.3, XXI.2 (passing). Doc 13 II.A, V, IX, VI (Shiva).
- **Coverage:**

  | Workstream | Rating | Note |
  |---|---|---|
  | Relationship | MODERATE | Household reversal ("Yang's life is made habitable by Julian"). |
  | Competence | THIN | |
  | Longitudinal | MODERATE | Ward to heir. |
  | Ordinary life | THIN | Cooking, tea, as service to Yang. |
  | All others | NONE | |

- **Locators:** `M03-C01`, `M10-C07–10`.
- **Deficiencies:** Doc 03 defers his home to 04 and 06. In Doc 03 his only interior presence is as a learner.

### 3.6 Frederica Greenhill Yang / フレデリカ
- **Where:** Doc 03 "XIII. Frederica Greenhill Yang: aide, legal mind, spouse, and keeper of political memory" (1–4); X.2. Doc 13 II.A, V, IX, X.12.
- **Coverage:** Relationship MODERATE; competence THIN to MODERATE (procedure, publicity); longitudinal THIN (aide, spouse, leader); all others NONE.
- **Locators:** essentially none of her own (inquiry context `M03-C05–06`; `M06` marriage).
- **Deficiencies:** home deferred to "planned" 04 and 06. `M08-C05` interactions are PRESENT_NOT_EXTRACTED.

### 3.7 Yang Tai-long / ヤン・タイロン
- **Where:** Doc 03 III.1–3, III.5; VII.8; XXI.3.
- **Coverage:**

  | Workstream | Rating | Note |
  |---|---|---|
  | Psychology | THIN | |
  | Linguistic | THIN | Comic seriousness. |
  | Humor | THIN | |
  | Relationship | MODERATE | As Yang's formative influence. |
  | Ethics | MODERATE | Dictatorship lesson; money as negative freedom. |
  | All others | NONE | |

- **Locators:** `M01-C02` (×4, all wrong; actual `M01-C01`). One Japanese quotation, correctly attributed to him as speaker.
- **Deficiencies:** INADEQUATE_VERIFICATION (locators). He is mentioned in `G04-C01`, `G04-C02` and `M03-C06`, and Doc 03 does not cite those passages.

### 3.8 Compact entries: some analysis, short of a full entry
| Character | Where | Coverage (non-NONE only) | Locators | Notes and deficiencies |
|---|---|---|---|---|
| Oskar von Reuenthal | 02 XV.2, X.3, XVI; 13 II.A, IV, V, VI, IX, X.5 | Psychology THIN ("can imagine himself as a historical center"); ethics THIN | 0 in 02 | Doc 13 adds a "family wound" and three rival explanations (X.5) not argued in 02. Distributed. |
| Wolfgang Mittermeyer | 02 XV.3, XII.3; 13 II.A, IV, V, IX | Relationship THIN (honorable loyalty, home) | 0 | Doc 13's "Loyalty may delay open institutional criticism" has no 02 basis. |
| Neidhardt Müller | 02 X.2, XV.4, XII.3; 13 IV | Competence THIN (endurance) | 0 | "Fortress campaign" and Vermilion are unlocated. |
| Sebastian von Müsel | 02 III.1, III.3 | Psychology THIN (weak, drinking) | `G01-C03` (wrong; actual `G01-C02`) | `G05-MORNING` (death, funeral, Reinhard's hatred) is PRESENT_NOT_EXTRACTED. |
| Friedrich IV | 02 III.1, IV.2, VII.1 | Relationship THIN (captor and shield) | `G01-C04` (wrong) | |
| Grimmelshausen | 02 VI.4 | Psychology THIN ("humane judgment") | `G03` volume only | Source: 9 files, ≈38 co-mention lines with Reinhard. |
| Lüneburg | 02 VI.4 | THIN (one sentence) | `G03` volume | Source: ≈64 co-mention lines with Reinhard. |
| Alexander Siegfried | 02 XVII.1–2, XXI.2 | Relationship THIN (name as inheritance) | `M10-C10` | |
| Walter von Schönkopf | 03 VII.2, XI, XV.4, XIX.2; 13 II.B, IV, IX | Ethics THIN (dictatorship proposals) | `M02-C03–06` | Distributed. |
| Alex Cazellnu | 03 XV.1, XVII.2, IX.5; 13 II.B, IX, X.12 | Competence THIN (logistics) | `G02` volume | The Yang–Cazellnu senior/junior relationship and banter (`M06-C02`) are PRESENT_NOT_EXTRACTED; 242 source lines co-mention them. |
| Bruce Ashbey | 03 V.2 | THIN (predecessor legend) | `G04-C08` (wrong) | |
| Trunicht | 03 I, VII, IX.4; 02 VIII.5; 13 II.B, VII, IX | Ethics THIN (negative model) | 0 | Distributed: no home in these docs. |
| Felix | 02 XVII.2, XV.3; 13 V | THIN | `M10-C10` | |

---

## 4. Document 13: which matrices concern characters, and what each establishes

General properties of Doc 13:
- It declares itself a compression ("primary_sources: Synthesis Documents 01–12 and evidence ledger 14").
- It contains **zero source locators and zero Japanese quotations**, so nothing in it can be verified on its own terms.
- Every cell is a trait or functional label. No behavior, voice or ordinary-life content appears beyond single phrases.
- Several cells introduce claims not argued in 02 or 03 (listed below).

| Matrix (anchor) | Character-related? | What it establishes per character |
|---|---|---|
| "I. Master series thesis" | Partly | Reinhard and Yang as thesis poles; relationship roles in one sentence each (Annerose ignites, Kircheis supplies contradiction, Hilda converts charisma, Frederica and Julian convert memory, Mittermeyer carries Reuenthal's child). |
| "II.A Principal figures" | Yes | Twelve dimensions (philosophy, power, violence, legitimacy, truth, institutions, ordinary life, virtue, danger, self-revision, final function) for **Reinhard, Yang, Kircheis, Hilda, Oberstein, Reuenthal, Mittermeyer, Frederica, Julian**. One-phrase cells. The "Ordinary life" column is the only ordinary-life content for seven of the nine; for Kircheis and Oberstein it is a single phrase. |
| "II.B Supporting figures and negative models" | Yes | Five dimensions for **Bucock, Schönkopf, Cazellnu, Trunicht, Rubinsky, Earth Cult leadership (collective), Annerose**. |
| "III. Regime matrix" | No (regimes) | Personal names appear only inside regime descriptors. |
| "IV. Command matrix" | Yes (professional competence only) | Level, tempo, risk, logistics, deception, subordinates, politics and settlement for **Reinhard, Yang, Kircheis, Mittermeyer, Reuenthal, Müller, Bucock, Merkatz, Schönkopf, Attenborough, Bittenfeld**. The Kircheis, Merkatz, Attenborough and Bittenfeld rows have no basis in 02 or 03. The Yang risk cell conflicts with 03 VIII.7. |
| "V. Relationship matrix" | Yes | Ability to contradict, intimacy, symmetry, function and inheritance for nine relationships: Reinhard/Kircheis, Reinhard/Hilda, Reinhard/Yang, Yang/Frederica, Yang/Julian, Reinhard/Annerose, Mittermeyer/Reuenthal, Reuenthal/Felix, Iserlohn ensemble. These are dyadic summaries, not directed behavior. |
| "VI. Ethical case matrix" | Partly (cases) | Westerland (Reinhard); inquiry and arrest, Vermilion, assassination (Yang); Reuenthal rebellion; Oberstein hostage strategy; Shiva (Julian side). |
| "VII. Institutional failure-mode matrix" | Partly | Trunicht (demagoguery), Oberstein methods, Yang cult, Reinhard charisma, Yang and the Alliance ("competence postponing reform"). |
| "VIII. Military-science-fiction placement" | No | |
| "IX. Reusable one-sentence formulations" | Yes | One sentence each for Reinhard, Yang, Kircheis, Hilda, Oberstein, Reuenthal, Mittermeyer, Frederica, Julian, Bucock, Schönkopf, Cazellnu, Trunicht, Rubinsky, the Earth Cult and Annerose. |
| "X. Open questions" | Partly | §1 Hilda; §3 Yang's restraint; §4 Reinhard and coexistence; §5 Reuenthal (structural, psychological and conspiratorial explanations; names Lang and "Rubinsky-linked forces"); §12 Yang's posthumous authority; §11 and §13 Reinhard's order. |

Claims in Doc 13 with no basis in 02 or 03 (they may rest on 04, 05, 06 or 09, which I did not read):
- Kircheis: "Self-revision: High"; the whole command row.
- Hilda: "comparatively low self-deception".
- Reuenthal: "family wound", "fatalistically selective about himself".
- Mittermeyer: "Loyalty may delay open institutional criticism".
- Reinhard/Annerose: "Her approval enables Hilda".
- Ethical case matrix: the phrase "terror never moves history" is quoted with no attribution.

---

## 5. Characters mentioned only in passing in these documents
- **Doc 02:** Mecklinger, Wahlen, Bittenfeld, Kessler (lists in IV.1, VIII.3, X.1–2); Benemünde and Klopstock (one mention each, IV.1); Rudolf (comparison); the Earth Cult (agents).
- **Doc 03:** Arthur Lynch (IV.1); Murai, Attenborough, Poplan (lists in IX.5, XV.2); Baghdash (XIX.4); Renenkampf (XIX.2, as object of the M06 operation); Rudolf (comparison); "Greenhill" only inside Frederica's name. Dwight Greenhill, coup leader and her father, is not named.
- **Doc 13:** Merkatz, Attenborough, Bittenfeld (command matrix only); Lang (X.5); Felix (V).

## 6. Characters distributed across documents without one home (within this scope)
- **Kircheis:** function in 02, command row and self-revision in 13. Doc 02 defers to "planned" 04 and 05.
- **Hilda:** 02 XIII plus 13 matrices; no Hilda home in these docs (02 defers to 04).
- **Annerose:** 02 III plus 13 II.B/V.
- **Oberstein:** 02 XI/XV plus 13 VI/VII; Doc 03 passing.
- **Julian and Frederica:** 03 XIII/XIV plus 13; Doc 03 defers to 04 and 06.
- **Reuenthal, Mittermeyer, Müller:** 02 XV (paragraph-level) plus 13 (matrix-level). Doc 02 defers to "planned" 05.
- **Schönkopf, Cazellnu, Trunicht:** scattered paragraphs in 03 plus 13 II.B.
- **Bucock, Merkatz, Rubinsky:** Doc 13 only, within this scope.

## 7. Characters substantively present in the source but barely analyzed in these documents
Counts are grep counts of source chapter files containing the name, and of lines co-mentioning the protagonist. They are rough presence indicators only.

| Character | Source presence | In 02/03/13 |
|---|---|---|
| Bucock (ビュコック) | 68 files; 74 lines with ヤン | 0 in 03; 13 only |
| Merkatz (メルカッツ) | 66 files; 106 lines with ヤン | 0 in 03; 13 command row only |
| Cazellnu (キャゼルヌ) | 83 files; 242 lines with ヤン | Logistics function only |
| Attenborough (アッテンボロー) | 65 files; 133 lines with ヤン | Lists only |
| Poplan (ポプラン) | 69 files | One list mention |
| Murai (ムライ) | 58 files | Lists only |
| Konev (コーネフ) | 55 files | 0 |
| Fischer (フィッシャー) | 40 files | 0 |
| Sitolet (シトレ) | 23 files | 0 |
| Jessica Edwards (ジェシカ) | 29 files; 25 lines with ヤン | 0 |
| Lap (ラップ) | 19 files | 0 |
| Dwight Greenhill | Coup leader | Unnamed |
| Emil von Selle (エミール) | 30 files; ≈50 lines with ラインハルト | 0 in 02/13 |
| Kissling (キスリング) | 21 files; ≈25 with ラインハルト | 0 |
| Streit (シュトライト) | 36 files; ≈36 with ラインハルト | 0 |
| Lutz, Fahrenheit, Kempf | 40–45 files each | 0 in 02 |
| Heinrich von Kümmel (キュンメル) | 16 files; Reinhard-centered incident `M06-C01` | 0 |
| Magdalena von Westpfahlen (ヴェストパーレ) | 6 files (gaiden) | 0 |
| Ansbach (アンスバッハ) | 11 files | 0 |

These figures may have homes in Docs 05 and 06 (not read). Within Docs 02, 03 and 13 they are effectively unanalyzed, including where they condition the protagonists' behavior: Bucock and Merkatz for Yang; Emil, Kümmel and Streit for Reinhard.

## 8. Consolidated list of doubtful or inconsistent claims
1. **Systematic locator errors** in 02 and 03 (§0). Also in the method document's own example locator for Westerland (`LOGH_Full_Series_Analytical_Method_v1.md` § III.1 vs source `M02-C06`).
2. **Doc 02 VII.6:** `G03` "asks how he can obtain it". This is a misread exclamation of frustration, and it is in `G03-C07`.
3. **Doc 02 XIV.3:** the heading "Yang as external conscience" contradicts the text below it and the XII.3 list.
4. **Doc 02 I:** "his final decades are compressed into several years" (incoherent).
5. **Doc 02 XIX.1:** the pronoun account omits 私 (`M04-C03`).
6. **Doc 02, repeated and echoed by Doc 13:** "material austerity" has no locator anywhere.
7. **Doc 02 III.3:** the father-defense reading is stated as fact without evidence. Doc 02 III.2: Annerose's withdrawal motive is stated as intention without evidence.
8. **Doc 03 VII.5:** the "armor" description is unverified at `M08-C03` (also absent from `M08-C02`).
9. **Doc 03 V.1:** a narrator verdict about the G04 inquiry is generalized to "his entire character".
10. **Doc 03 XXII.2:** "trauma" as a cause of reluctance is unevidenced.
11. **Doc 03 VIII.7 vs Doc 13 IV:** conflicting Yang risk profiles.
12. **Doc 13 V vs Doc 02 V.2/XI.2:** the Reinhard/Kircheis "Very high" ability to contradict omits Doc 02's Westerland-bypass caveat.
13. **Doc 13 cells without basis in 02 or 03:** listed in §4.
14. **Docs 02 and 03:** cross-references still describe Documents 04, 05, 06, 09, 10 and 15 as "planned", while Doc 13 lists them as existing. The two protagonist homes were not revised after the later documents were written.
