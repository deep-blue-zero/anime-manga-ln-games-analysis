---
title: "LOGH MACRP-01 frozen finding record — S01 Principals A: psychology, cognition, interiority, ethics, competence, longitudinal states"
artifact_id: "LOGH-MACRP-01-F-S01"
artifact_type: macrp_targeted_evidence_record
macrp_record_role: frozen_specialist_finding
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
macrp_run_id: LOGH-MACRP-01
participant_role: "independent specialist S01 (Principals A)"
---

# F-S01: Principals A (Reinhard, Kircheis, Annerose, Hilda)

## 1. Assignment and boundary as understood

- **Role.** Independent specialist S01, run LOGH-MACRP-01.
- **Workstreams.**
  - 1 Psychology
  - 2 Cognition
  - 3 Interiority
  - 9 Ethics and conflict
  - 10 Competence and agency
  - 11 Longitudinal development
  - 12 Adverse evidence, for my subjects
- **Subjects.**
  - Reinhard von Müsel / von Lohengramm, including the Müsel period.
  - Siegfried Kircheis.
  - Annerose von Grünewald.
  - Hildegard (Hilda) von Mariendorf.
- **Questions I answer.**
  - Perception, appraisal and misreading.
  - Which obligation wins when priorities conflict, and under which conditions.
  - Responses to humiliation, criticism, failure and ambiguity.
  - Blind spots and gaps between principle and conduct.
  - Where each subject errs.
  - Capacity versus willingness.
  - Developmental states with valid_from and valid_until.
- **Admissible sources.**
  - Only the Japanese text of M01–M10 and G01–G05.
  - G05-INTERVIEW and the `*-CAST` files are paratext. I did not use them.
  - The concordance was used only to locate passages. Nothing in this file cites it.
- **Baseline timing.** I read the baseline only after sections 1–7 of this file were written. The point of first opening is marked in section 8.
- **Exposure.** analyst_exposure is POST_REVEAL throughout. I know the whole series, and where later knowledge shapes a reading, I say so.

### Internal chronology relied on, established from in-text dates and ages

| Piece | Year and age | Notes |
|---|---|---|
| G05-SILVER | Imperial year 482, Reinhard 15 | |
| G05-GOLDEN | 483, Reinhard 16 | Includes a flashback to the first meeting, in childhood |
| G05-MORNING | 484, Reinhard 17 | §Ⅰ gives "一七歳, 大佐"; the father dies in §Ⅳ |
| G03 | 485, Reinhard 18 | |
| G01 | 486, Reinhard 19 | |
| G05-DISHONOR | Late 486 | Kircheis serves apart from Reinhard |
| M01 | 487 onward | |

- G02, G04 and G05-DAGON fall outside my subjects. I did not mine them.
- **Section markers.** G05-SILVER, G05-GOLDEN and G05-DISHONOR have no section markers. I cite them by approximate character offset within the file, e.g. `G05-SILVER @~19.9k`.
- **Prologue file names.** The packet's `M01-C00` and `M06-C00` exist as `M01-PRO.txt` and `M06-PRO.txt`. I used neither.

### Developmental states used

| Code | Subject and state | valid_from | valid_until | Defining change |
|---|---|---|---|---|
| R0 | Reinhard, childhood | — | 482 | Known only by flashback (G05-GOLDEN; M01-C01 §Ⅱ) |
| R1 | Reinhard, gaiden youth, age 15–19 | G05-SILVER (482) | end of G01 / start of M01 (487) | Rising rank; Kircheis present daily |
| R2 | Reinhard, M01–M02 with Kircheis alive | M01 | M02-C06 §Ⅶ (Westerland decision) | Independent command; Oberstein joins in M01-C06 |
| R2x | Reinhard, rupture interval (exceptional) | M02-C06 §Ⅶ | M02-C09 §Ⅰ (Kircheis's death) | Unrepaired breach with Kircheis |
| R3 | Reinhard, post-Kircheis regent and conqueror | M02-C09 §Ⅲ | coronation (Kaiser by M06-C01) | Loss, self-blame, the pendant, Annerose's withdrawal |
| R4 | Reinhard, sovereign | M06 | M10 late | Imperial "予"; Hilda as adviser, then empress |
| R4f | Reinhard, fever episodes (situational delta) | M08-C05 onward, intermittent. **Amended after baseline reading; see §8:** first adult fever is M05-C05 §Ⅳ, so the delta spans R3–R5 | — | Fever is not a baseline state |
| R5 | Reinhard, terminal | M10-C10 (as inspected) | death, M10-C10 §Ⅳ | |
| K1 | Kircheis, gaiden | 482 | 486 | |
| K2 | Kircheis, M01 to Westerland | M01 | M02-C06 §Ⅶ | |
| K3 | Kircheis, rupture to death | M02-C08 | M02-C09 §Ⅰ | Afterwards present only as Reinhard's memory and the pendant |
| A1 | Annerose, imperial consort | gaiden | M02-C09 | |
| A2 | Annerose, withdrawal | M02-C09 §Ⅲ | M09-C09 §Ⅴ | |
| A3 | Annerose, re-engagement | M09-C09 §Ⅴ | M10 end | |
| H1 | Hilda, pre-service | G03-C06 (age 17) | M02-C02 | |
| H2 | Hilda, adviser and secretary | M03 | M09-C02 | |
| H3 | Hilda, betrothed and empress | M09-C02 §Ⅳ / M09-C09 §Ⅴ | M10 end | |

## 2. Queries and inspection log

### Method

- I used local helper scripts for regex search with context windows, character-range reads, per-file hit counts and section offsets. They lived in `_tmp_S01` and were deleted (see receipt).
- I read local windows around hits, expanding to the whole scene where needed. I did not read any whole chapter.
- **Longest contiguous windows:**
  - M02-C08 §Ⅰ–Ⅱ: the Kircheis confrontation scene, plus the next scene.
  - M02-C09 §Ⅰ–Ⅲ: the assassination and aftermath scenes, read in several windows.
  - M09-C02 §Ⅱ–Ⅳ: the Westerland survivor, the night scene and the proposal scene.

### Query families

- **Subject-name frequency per file:** ラインハルト, キルヒアイス, アンネローゼ, ヒルダ, フロイライン, マリーンドルフ.
- **Interiority markers:** 心のなかで, 内心, 胸中, 自問, 自嘲, 後悔, 悔い, 思った near subject names.
- **Correction and conflict lexicon:** 説教, 諫, 意見, 冗談, 赦せ, すまない, 悪かった, 甘え.
- **Emotion and anger lexicon:** グラス (glass), 怒, 屈辱, 不快.
- **Key-event terms:** ヴェスターラント, ナンバー２, ペンダント, 発熱/熱, 一〇歳以上, 卑怯, そのていど.
- **Food and leisure lexicon:**
  - Food and drink: チシャ, コーヒー, クリーム, ケーキ, パイ, タルト, ワイン, ミルク, 蜂蜜, パン.
  - Arts and pastimes: 音楽会, 演劇, 乗馬, チェス, 書物.
- **Dates and ages:** 一五歳 … 一九歳; 帝国暦四八x年.
- **Address forms (verified in text):** ラインハルトさま, ジーク, ヒルダと呼ぶ, おれ/予/私 near Reinhard's lines.

### Approximate windows per source

| Source | Windows | Notes |
|---|---|---|
| G05 (SILVER, GOLDEN, MORNING, DISHONOR) | ~16 | |
| G03 | ~10 | |
| G01 | ~14 | |
| M01 | ~8 | |
| M02 | ~11 | Including multi-window reads of C08 and C09 |
| M03 | ~5 | |
| M04 | ~2 | |
| M05 | ~10 | |
| M06 | ~6 | |
| M07 | ~4 | |
| M08 | ~6 | |
| M09 | ~10 | |
| M10 | ~9 | |

- Unused: M01-PRO, M06-PRO, G02, G04, G05-DAGON and G05-INTERVIEW.
- **Coverage bias:** sampling leans towards scenes where my subjects interact. Peacetime governance (M06–M09) and Kircheis's independent command (M02) are thinly sampled. See section 7.

## 3. Observations

Fields are condensed where they do not apply.

- **Routes:** DS = direct speech; DB = directly presented behavior; NI = narrated interiority; RB = behavior reported by another character; OS = observer/narrator/historian statement; INF = inference.
- **Statuses:** DIR = DIRECTLY_OBSERVED; SA = SOURCE_ATTRIBUTED; AI = ANALYTICAL_INFERENCE; HYP = HYPOTHESIS; UNR = UNRESOLVED.
- **Quotations:** Japanese quotations are anchors of 25 characters or fewer.

### 3.1 Reinhard and Kircheis, gaiden youth (R1 / K1)

**S01-O001 — Reinhard@R1 (482, age 15)**
- **Locator:** G05-SILVER @~18.8k. Gaiden fiction.
- **Speakers and setting:** Reinhard and Kircheis versus the conspirators. External narration with a brief inside view.
- **Situation:** Crisis aboard ship. Reinhard is not in control.
- **Conduct:**
  - Earlier in the piece, Reinhard stages fear to extract information.
  - When the target is revealed to be Annerose, his widened eyes are glossed "なかばは演技ではなかった" (only half acting).
- **Interpretation:**
  - At 15 he already uses deliberate performance as a tool. (DIR)
  - The narrator marks the point where performance and real feeling merge: news touching Annerose. (DIR)
  - This also marks where his foresight ran out: he had not anticipated that she was the target. (AI)
- **Capacity and willingness:** High capacity and willingness for tactical deception.
- **Related:** O003.
- **Transfer:**
  - Supported: performed affect as a tool, from youth on.
  - Unsupported: inferring a general habit of feigning from one episode.
- **Confidence:** MODERATE.

**S01-O002 — Reinhard@R1 (age 15)**
- **Locator:** G05-SILVER @~4.8k.
- **Speaker and addressee:** Reinhard to Kircheis (DS).
- **Situation:** Threat aboard ship.
- **Conduct:** Orders Kircheis to shoot anyone who lays hands on them and says "責任はおれがとる" (I'll take responsibility).
- **Interpretation:**
  - Assumes command responsibility unasked, while holding no formal authority over Kircheis's conscience. (DIR)
  - Early instance of a stable pattern: he authorizes force and claims the responsibility. (AI; compare M02-C06 §Ⅶ, where responsibility is precisely what is contested)
- **Confidence:** HIGH for the act. MODERATE as a pattern.

**S01-O003 — Reinhard and Kircheis@R1/K1 (age 15)**
- **Locator:** G05-SILVER @~19.9k–20.1k.
- **Speakers and audience:** Reinhard, Kircheis and the captured captain.
- **Mode:** DS and DB, with an external note on Kircheis's expression.
- **Situation:** The enemy has surrendered. Reinhard is in control and has a real choice between mercy and execution.
- **Conduct:**
  - The captain calls Annerose a whore.
  - Reinhard asks Kircheis's view.
  - Kircheis shows "つねにないきびしい拒否" (an unusually stern refusal).
  - Reinhard executes the man. He states the reason himself: trying to kill them was tolerable, but the man "言ってはならぬことを言った" (said what must not be said).
- **Interpretation:**
  - An insult to Annerose overrides surrender norms for both youths. (DIR)
  - Kircheis is not the more merciful party here: he gives the refusal first, and it is labeled unusual. (DIR)
- **Alternatives:** Reinhard asking Kircheis could be genuine consultation or a request for endorsement. (UNR)
- **Related:**
  - Counterexample to "Kircheis always restrains": O024 (he cannot shoot a helpless old woman).
  - Threshold contrast: O035.
- **Transfer:**
  - Supported: an Annerose-insult trigger works for both.
  - Unsupported: generalizing to "Kircheis is vindictive".
- **Confidence:** HIGH.

**S01-O004 — Reinhard@R1 (age 15)**
- **Locator:** G05-SILVER, the scene with the commanding officer Helder (window inspected; offset not recorded).
- **Speaker and addressee:** Reinhard to his superior (DS).
- **Conduct:** Answers a charge against Kircheis by turning the defense into an indictment of the ship's lax discipline.
- **Interpretation:**
  - He meets accusation with counter-accusation framed in the superior's own institutional terms. (DIR)
  - The style recurs: he attacks the premise rather than pleading. (AI)
- **Confidence:** MODERATE. Limitation: the window was partial.

**S01-O005 — Reinhard@R1 (age 16)**
- **Locator:** G05-GOLDEN @~18.7k, plus an NI passage earlier in the piece.
- **Speaker and audience:** Reinhard answering Krumbach's provocation, with Kircheis present.
- **Mode:** DS, plus external narration of Kircheis's restraint.
- **Situation:** A provocation by someone who outranks him.
- **Conduct:**
  - Kircheis tries to stop him with a look ("表情で制止したが").
  - Reinhard says it anyway; his patience is narrated as exhausted.
- **Interior evidence (NI, elsewhere in the piece):**
  - He regrets his powerlessness to protect his sister.
  - His thinking moves from defense toward offense.
- **Interpretation:**
  - At 16, Kircheis's nonverbal brake is available but can be overridden when Reinhard's patience is exhausted. (DIR)
  - Felt powerlessness turns into offensive planning. (SA, via the NI)
- **Related:** O015, where at 19 the brake works.
- **Confidence:** MODERATE.

**S01-O006 — Reinhard and Kircheis@R0, as remembered**
- **Locator:** G05-GOLDEN (flashback); M01-C01 §Ⅱ @~8.2k.
- **Speaker and addressee:** Child Reinhard to child Kircheis (DS, in the retold scene).
- **Conduct:**
  - Calls him by his surname.
  - Uses ぼく/きみ.
  - Says he will enter the cadet school, rise and free his sister ("出世して姉さんを解放").
- **Interpretation:**
  - The founding motive is stated as rescuing Annerose. (DIR)
  - Later dynastic and personal-power aims are layered over it. (AI; see O021 and O042)
- **Linguistic notes:**
  - The adult private pronoun おれ is not used in this childhood scene.
  - The surname address persists for life. (DIR across the corpus)
- **Confidence:** HIGH.

**S01-O007 — Reinhard and Kircheis@R1/K1 (age 17)**
- **Locator:** G05-MORNING §Ⅰ @~2.6k.
- **Mode:** DS, then narrator judgment.
- **Conduct:**
  - Watching Kessler resist through indirect means, Reinhard says he will try to imitate it ("みならうとしようか").
  - The narrator says he naturally preferred directness.
  - Kircheis is described as basically similar in temperament but made more cautious by his self-assigned role as brake.
  - Kircheis fears being separated at each personnel reshuffle (NI).
- **Interpretation:**
  - Reinhard's indirection is learned against his inclination, so it should break down under pressure. (SA plus AI; compare O013, O049)
  - Kircheis's restraint is partly a role he chose, not only his temperament. (SA)
  - Kircheis's attachment includes a fear of separation. (DIR, NI)
- **Transfer:** Unsupported: reading Kircheis's caution as innate timidity.
- **Confidence:** HIGH for the narrator's statement. MODERATE for the operative weight.

**S01-O008 — Reinhard, Kircheis and Annerose@R1/K1/A1 (484)**
- **Locator:** G05-MORNING §Ⅳ @~14.6k–16.8k.
- **Situation:** The father's death and funeral.
- **Reinhard:**
  - Unmoved. Says he will attend the funeral or "姉上にしかられる" (Sister will scold me).
  - Tries to smile and gives up.
  - Accepts the uncharitable version of how the family obtained its title.
- **Kircheis:** Withholds judgment on that version ("判断がつかなかった").
- **Annerose:** Had bought the burial plot. Her voice trembles as she thanks Kircheis.
- **Narrator:** Probably only one person truly mourned the father (hedged with おそらく).
- **Interpretation:**
  - Reinhard's hatred of his father is stable. His conduct is governed by Annerose's expectations, not by his own feeling. (DIR)
  - Kircheis suspends judgment where Reinhard concludes. (DIR)
  - Annerose acts practically and quietly for family obligations she alone honors. (DIR; the "only mourner" claim is SA)
- **Related:** O031 and O046 (Annerose as quiet practical agent).
- **Confidence:** HIGH.

**S01-O009 — Reinhard@R1 (age 17)**
- **Locator:** G05-MORNING §Ⅵ @~22.5k.
- **Mode:** Narrator.
- **Conduct:** Delivers a verdict with "ことさら一七歳の少年らしい一面性" (deliberately, with a 17-year-old's one-sidedness).
- **Interpretation:**
  - The narrator marks the one-sidedness as deliberate (ことさら), a stance taken, not simple naivety. (SA)
  - Caution against reading all of youthful Reinhard's absolutism as cognitive limitation. (AI)
- **Confidence:** MODERATE.

**S01-O010 — Reinhard and Kircheis@R1/K1 (485, age 18)**
- **Locator:** G03-C01 §Ⅱ.
- **Mode:** DS. Private, off duty.
- **Situation:** Reinhard rants after his superior Grimmelshausen ignores his advice.
- **Kircheis:** Turns Reinhard's own principle back on him: a narrow-minded commander rejects capable subordinates' advice.
- **Reinhard:**
  - "おれは説教されるのが嫌い" (I hate being lectured).
  - Then a sarcastic jab.
  - Then immediate regret.
  - Then "冗談だ" (just a joke).
- **Interpretation:**
  - The correction lands because it is framed as his own principle. (AI)
  - His reflex is a barb followed by quick repair toward Kircheis. (DIR)
- **Related:** O011 (same loop); O038 (the loop fails).
- **Preference:** Dislike of being lectured, EXPLICIT_PREFERENCE (self-report, sincere in context; repeated at M02-C08 §Ⅰ).
- **Confidence:** HIGH.

**S01-O011 — Reinhard and Kircheis@R1/K1 (age 18)**
- **Locator:** G03-C07 §Ⅰ.
- **Mode:** DS and NI.
- **Conduct:**
  - Reinhard makes a barbed reply and at once feels he has wounded Kircheis (NI).
  - Kircheis says that if he minded the sarcasm he would have hanged himself long ago.
  - Reinhard blushes, recognizes he is "甘えている" (leaning on Kircheis's indulgence) (NI), and changes the subject.
  - In the same chapter he dismisses the enemy as having no one worth noticing (an underestimate).
- **Interpretation:**
  - Self-awareness of dependency is present at 18 and produces embarrassment, not change. (DIR)
  - Kircheis absorbs the cost by joking. (DIR)
- **Related:** O038 (unconscious 甘え named again by the narrator); O051 (the adult names it to Yang).
- **Confidence:** HIGH.

**S01-O012 — Reinhard@R1 (age 18)**
- **Locator:** G03-C01 §Ⅳ.
- **Mode:** NI plus narrator judgment.
- **Conduct:**
  - Privately sneers at old Grimmelshausen ("心のなかで").
  - Is irritated that an incompetent man disconcerted him.
  - The narrator says that at 18 Reinhard could not understand the old, the untalented or the ugly, and had never thought about them.
- **Interpretation:**
  - A documented perceptual blind spot about the inner lives of the weak or unattractive. (SA, from the narrator; the sneer is DIR)
  - Its later fate is partly tested: O027 shows Kircheis, not Reinhard, feeling for the bereaved. (AI)
- **Disconfirming evidence to look for:** adult Reinhard modeling the motives of the old or weak accurately.
  - Partial counterexample: in M09-C02 §Ⅱ he is shaken by a Westerland survivor, but that is guilt, not understanding.
- **Confidence:** HIGH for the narrator's statement. MODERATE for persistence.

**S01-O013 — Reinhard@R1 (age 18)**
- **Locator:** G03-C02 §Ⅳ.
- **Mode:** NI.
- **Situation:** Placed under Lüneburg, whose rank equals his.
- **Conduct:**
  - Feels something close to humiliation.
  - Then doubts himself: perhaps his ambition is "妄想にすぎない" (a mere delusion).
- **Interpretation:**
  - Humiliation produces self-doubt as well as anger. This is a rarely shown vulnerability. (DIR)
- **Related:** O049 (doubt at near-defeat: "ここまでしかこれない男"). The pattern recurs at extreme points.
- **Confidence:** HIGH.

**S01-O014 — Reinhard@R1 (age 18)**
- **Locator:** G03-C08 §Ⅰ.
- **Mode:** DS.
- **Conduct:**
  - Refuses to use blackmail documents: he will not be a blackmailer; he wants to be hated openly; it is "私の好みではない" (not to my taste).
  - Has the documents sealed, not destroyed.
- **Interpretation:**
  - A stated aesthetic and ethical principle against covert coercion. (DIR)
  - Keeping the documents preserves the option. (DB; whether that was prudence or temptation is UNR)
- **Related:** O018 (he accepts a slander tactic a year later); O032 (Oberstein).
- **Confidence:** HIGH.

**S01-O015 — Reinhard and Kircheis@R1/K1 (486, age 19)**
- **Locator:** G01-C01 §Ⅳ (also §Ⅲ).
- **Mode:** DB and DS, plus Reinhard's inferred understanding.
- **Situation:** Battle, with a pursuit option.
- **Conduct:**
  - Kircheis stops the pursuit with a look, then offers a face-saving reason: the remainder can be left to others, no need to trouble the commander ("お手をわずらわす必要はない").
  - Reinhard reads the subtext: do not monopolize credit and invite envy.
  - Later he says he will succeed by his strengths and perish by his weaknesses, then adds self-mockingly that he would like it to be so.
  - He admires the capable enemy.
  - In §Ⅲ he clicks his tongue inwardly at the chief of staff.
- **Interpretation:**
  - At 19 the nonverbal brake works when paired with a face-saving reason. (DIR)
  - He has self-knowledge of a strength/weakness coupling. (DS; whether he acts on it is a separate question, see O049)
- **Related:** O005 (the brake failed at 16).
- **Confidence:** HIGH.

**S01-O016 — Reinhard and Kircheis@R1/K1 (age 19)**
- **Locator:** G01-C02 §Ⅴ.
- **Mode:** DS plus narrator.
- **Conduct:**
  - Reinhard cannot understand why Benemünde would want to harm Annerose ("よくわからぬ").
  - Kircheis says it is not a matter of reason or interest.
  - The narrator says Reinhard's imagination fails before female jealousy.
  - Kircheis feels some sympathy for Benemünde, overridden if she harms Annerose (NI).
- **Interpretation:**
  - Reinhard's motive-modeling covers interest and ambition but fails on jealousy and erotic rivalry. (SA plus DIR)
  - Kircheis models emotional motives better. (DIR)
  - Kircheis's sympathy is real but ranks below Annerose's safety. (DIR, NI)
- **Related:** O018 (obtuse in sexual matters, his own laugh); O064 (narrator on low desire).
- **Confidence:** HIGH.

**S01-O017 — Reinhard and Annerose@R1/A1 (age 19)**
- **Locator:** G01-C03 §Ⅱ and §Ⅴ.
- **Mode:** DB, DS and narrator.
- **Conduct:**
  - He hides his contempt for Flegel by willpower.
  - Annerose tells him to share a little of the credit with others ("すこしは他人に功績をわけて"). He blushes.
- **Interpretation:**
  - Reinhard can suppress contempt in public. (DIR)
  - Annerose corrects through brief, gentle admonition, and he accepts without arguing. (DIR)
- **Recipient conditioning:** No barb toward Annerose in any inspected window. (AI)
- **Confidence:** HIGH.

**S01-O018 — Reinhard@R1 (age 19)**
- **Locator:** G01-C05 §Ⅲ.
- **Mode:** DS and DB.
- **Conduct:**
  - Accepts Reuenthal's proposal to counter slander with slander (the dragon versus the snake).
  - Laughs at his own obtuseness in sexual matters.
- **Interpretation:**
  - Under threat to his own position and Annerose's, he accepts a covert tactic resembling what he refused in O014 on grounds of taste. (DIR)
  - The principle bends when the self or Annerose is at stake. (AI; CANDIDATE)
- **Alternatives:** He may distinguish counter-slander from blackmail. The text does not show him drawing the distinction. (UNR)
- **Confidence:** MODERATE.

**S01-O019 — Reinhard, Annerose and Kircheis@R1/A1/K1 (age 19)**
- **Locator:** G01-C05 §Ⅴ.
- **Mode:** DS and NI.
- **Conduct:**
  - Annerose asks whether he wants to rise still higher ("さらに高くを望むの？").
  - He deflects deliberately instead of lying.
  - Privately she asks Kircheis to watch over him.
  - Kircheis wishes to be one in heart with both of them (NI).
- **Interpretation:**
  - Toward Annerose his honesty constraint shows as evasion, not falsehood. (DIR)
  - The text makes this explicit later (O038).
  - Annerose's influence on Reinhard runs through Kircheis. (DIR)
- **Confidence:** HIGH.

**S01-O020 — Reinhard and Annerose@R1/A1 (age 19)**
- **Locator:** G01-C06 §Ⅱ and §Ⅳ.
- **Mode:** DS and NI.
- **Conduct:**
  - Reinhard insists on prosecuting Benemünde.
  - Annerose's interior: she sympathizes with her rival's grief and reflects that love and justice are among the things that want bloodshed ("流血を望むもの").
  - In §Ⅳ Reinhard inwardly treats his new countship as a waypoint and vows no one will oppose him.
- **Interpretation:**
  - Annerose understands her brother's punitive drive as love and justice, and grieves it rather than opposing it openly. (DIR, NI)
  - Reinhard's punitive response to threats against Annerose is consistent from 15 to 19. (AI, with O003)
- **Confidence:** HIGH.

**S01-O021 — Reinhard and Kircheis@R1/K1 (age 19)**
- **Locator:** G01-C09 §Ⅰ and §Ⅳ.
- **Mode:** DS and narrator.
- **Conduct:**
  - Uses an irregular stratagem and promises Kircheis "今回かぎりだ" (this once only); he will never use such a crooked method again.
  - After victory he says he can boast to Annerose, and "勝ったのはおれたちさ" (it was we who won).
  - The narrator says that until death Kircheis never flattered him.
  - The narration ironically notes that Reinhard counts only gains, not losses.
  - He falls asleep on Kircheis's shoulder.
- **Interpretation:**
  - He seeks Kircheis's moral consent for irregular methods. (DIR)
  - Victory is meaningful as something to report to Annerose. (DIR)
  - He credits the pair, not himself alone. (DIR)
  - He discounts costs. (SA, ironic narrator)
- **Confidence:** HIGH.

**S01-O022 — Reinhard@R1**
- **Locator:** G01-C07 §Ⅱ.
- **Mode:** Narrator judgment.
- **Statement:** Contempt directed at others often contains misunderstanding and prejudice.
- **Interpretation:** The narrator flags Reinhard's contempt-judgments as error-prone. (SA)
- **Confidence:** MODERATE as applied to Reinhard: general narration, though applied in his context.

**S01-O023 — Kircheis@K1 (late 486, away from Reinhard)**
- **Locator:** G05-DISHONOR @~22.6k.
- **Mode:** DS plus narrator.
- **Conduct:** Answers Basel rudely ("よけいなお世話だ"). The narrator says "怒りと若さ" (anger and youth) roughened his tone.
- **Interpretation:** Kircheis loses self-control, rarely, when unsupervised and morally provoked. (DIR)
- **Transfer:** Unsupported: "Kircheis never loses his temper".
- **Confidence:** HIGH.

**S01-O024 — Kircheis@K1**
- **Locator:** G05-DISHONOR @~24.3k.
- **Mode:** NI.
- **Situation:** An armed confrontation; an unarmed old woman is involved.
- **Conduct:**
  - Cannot pull the trigger, although he judges he ought to.
  - Thinks "ラインハルトなら引金を引くだろう" (Reinhard would pull it), and that this is why he falls short of Reinhard.
- **Interpretation:**
  - An evidence-backed limit on willingness, not capacity: he cannot kill the helpless who pose no threat to Annerose. (DIR)
  - His self-model ranks Reinhard's ruthlessness as superior competence. (DIR)
- **Related:**
  - O003: he endorses an execution when Annerose is insulted.
  - O036: the narrator says he would never have advised Westerland.
- **Confidence:** HIGH.

**S01-O025 — Kircheis@K1**
- **Locator:** G05-DISHONOR @~25.3k–25.8k.
- **Mode:** DB, NI and DS.
- **Conduct:**
  - Credits Kaiserling in the official record and keeps his own memory of events private.
  - What matters to him is loving Annerose, not seeking her love ("愛をもとめることではない").
  - Says his wings can grow only beside Reinhard ("おそばにいてこそ伸ばせる").
- **Interpretation:**
  - Credit-giving and self-effacement are voluntary. (DIR)
  - His love for Annerose is framed as non-demanding. (DIR, NI)
  - His professional self-concept is defined by proximity to Reinhard. (DS)
- **Preference:** Serving beside Reinhard, EXPLICIT_PREFERENCE (sincere, with no audience pressure).
- **Confidence:** HIGH.

**S01-O026 — Kircheis@K1 (485)**
- **Locator:** G03-C05 §Ⅰ.
- **Mode:** NI and DS.
- **Conduct:**
  - Judges people by whether they are useful to Reinhard and kind to Annerose (NI).
  - Asks himself whether he could eliminate Grimmelshausen if necessary (NI).
  - Declines Annerose's offer to help with his promotion, to protect her standing. Her unfinished "ジーク、あなたは……" shows she understands.
- **Interpretation:**
  - His appraisal is explicitly instrumental to the siblings. (DIR)
  - He is willing to consider eliminating an obstacle. (DIR) This complicates the "gentle Kircheis" picture.
  - He refuses privilege that would cost Annerose. (DIR)
- **Confidence:** HIGH.

**S01-O027 — Kircheis@K1**
- **Locator:** G03-C05 §Ⅴ.
- **Mode:** NI.
- **Conduct:**
  - Is ashamed of having inwardly blamed the Beckmanns, who had lost their sons.
  - Recalls childhood: trout with lemon juice, and Annerose making Reinhard thank Kircheis.
- **Interpretation:**
  - He corrects his own uncharitable judgment of the bereaved. (DIR)
  - Annerose taught manners within the trio. (DIR, as memory)
- **Confidence:** HIGH.

### 3.2 M01–M02, Kircheis alive (R2 / R2x / K2 / K3)

**S01-O028 — Reinhard@R2**
- **Locator:** M01-C01 §Ⅰ.
- **Mode:** NI against DS.
- **Situation:** On duty, with senior staff.
- **Conduct:** Polite in speech, insulting in thought.
- **Interpretation:** Contempt is managed by splitting inner and outer expression. (DIR) This matches O017.
- **Confidence:** HIGH.

**S01-O029 — Reinhard and Kircheis@R2/K2**
- **Locator:** M01-C02 §Ⅶ.
- **Mode:** DS and NI.
- **Conduct:**
  - Accepts Kircheis's advice to disengage. The narrator says his reason agreed while his feelings were unsatisfied.
  - Says he would have liked to win a little more ("もうすこし勝ちたかった").
  - Sends Yang a message of respect.
  - Kircheis privately prefers easy victories to admirable enemies (NI).
- **Interpretation:**
  - When reason and wish diverge in a non-guilty, non-humiliated state, Kircheis's advice wins. (DIR)
  - The two men's valuations of a strong enemy diverge. (DIR)
- **Related:** O050 and O060 (need for a worthy enemy).
- **Confidence:** HIGH.

**S01-O030 — Annerose and Kircheis@A1/K2**
- **Locator:** M01-C03 §Ⅲ.
- **Mode:** DS, DB and NI.
- **Situation:** Off duty, private visit.
- **Annerose:**
  - Bakes by hand, saying it is a pleasure ("これが楽しいものだから").
  - Sends Reinhard to the cellar so she can speak to Kircheis alone.
  - Compares Reinhard to an antelope that might fall off a cliff.
  - Asks Kircheis to scold him: if he won't listen to Kircheis, nothing can be done.
  - Apologizes for burdening him.
- **Kircheis (NI):**
  - Imagines having fled to the Alliance with the siblings.
  - Laments being the wrong age at the moment it was needed.
- **Interpretation:**
  - Annerose arranges private access. (DB)
  - She appraises Reinhard's risk as overreach. (DS)
  - She delegates correction to Kircheis. (DIR) This is a stable channel; see O019 and O039.
- **Preference:** Baking, EXPLICIT_PREFERENCE (sincere self-report at home).
- **Confidence:** HIGH.

**S01-O031 — Reinhard@R2**
- **Locator:** M01-C06 §Ⅳ.
- **Mode:** NI.
- **Conduct:**
  - Judges Oberstein useful.
  - Thinks Oberstein would kill women and children, and that Kircheis dislikes him.
  - Wonders whether Annerose and Kircheis would approve, then concludes "これはやらなくてはならない" (this must be done).
- **Interpretation:**
  - He anticipates the intimates' disapproval and overrides it on grounds of necessity. (DIR)
  - First explicit priority ordering in R2: ambition and efficacy above the moral comfort of the intimates. (AI)
- **Confidence:** HIGH.

**S01-O032 — Reinhard and Kircheis@R2/K2**
- **Locator:** M01-C10 §Ⅱ.
- **Mode:** DS, NI and narrator.
- **Conduct:**
  - Rebuffs Oberstein's warning against keeping a number two ("ですぎるな"; it is already decided).
  - Hides from Annerose another side of himself ("姉には見せたくない").
  - Kircheis does not guard against Oberstein because he trusts the bond.
- **Interpretation:**
  - In R2 Reinhard protects Kircheis's status against advice. (DIR)
  - Kircheis's trust in the bond is a characteristic risk: underestimating structural threats. (AI; this is POST_REVEAL)
- **Confidence:** HIGH.

**S01-O033 — Hilda and Reinhard@H1/R2**
- **Locator:** M02-C02 §Ⅲ–Ⅳ.
- **Mode:** DS, NI and narrator.
- **Hilda:**
  - Presents a four-reason analysis for siding with Reinhard.
  - Offers herself as hostage.
  - Says she was born into an interesting age ("おもしろい時代に").
  - Takes coffee with plenty of cream and sugar.
  - Her pleading look is narrated as about 30% acting.
  - Asks for a written guarantee.
- **Reinhard:**
  - Privately intends to purge most nobles: let those who cannot survive perish.
  - The narrator ironically links this to Rudolf.
  - Says he regrets Kircheis's absence ("キルヒアイスがいないのが残念だ").
- **Interpretation:**
  - Hilda's competence: anticipatory political calculation, measured performance and contractual safeguards. (DIR)
  - Her motive includes curiosity about history. (DS)
  - Reinhard wants Kircheis as a witness to good things, not only as a brake. (DS)
- **Preference:** Coffee with cream and sugar, SITUATIONAL_CHOICE. A single occurrence; not a favorite.
- **Confidence:** HIGH.

**S01-O034 — Kircheis@K2**
- **Locator:** M02-C06.
- **Mode:** Narrator summary.
- **Conduct:**
  - Has wide discretion and wins 60-plus engagements.
  - Leaves occupied planets to govern themselves and forbids looting.
  - Is courteous to older subordinates.
  - Accepts that loyalty requires the recipient to deserve it.
- **Interpretation:** Independent operational competence and restraint in occupation. (SA, narrator)
- **Limitation:** A summary, not scenes. Evidence on his command decision-making is thin; see section 7.
- **Confidence:** MODERATE.

**S01-O035 — Reinhard@R2→R2x**
- **Locator:** M02-C06 §Ⅶ.
- **Mode:** DS and narrator.
- **Situation:** Learns of the planned nuclear attack on Westerland with time to act. A real opportunity.
- **Conduct:**
  - First intends to stop it.
  - Oberstein argues to let it happen.
  - Reinhard objects: "二〇〇万人を見殺しにするのか" (let two million die?).
  - Then says "……わかった" (understood), persuaded by the larger population and the faster end to the war.
  - The narrator says Kircheis would never have advised this.
  - Afterwards Reinhard asks whether there was no other way. Oberstein allows no shifting of responsibility.
  - Reinhard's disgust, aimed at Oberstein or at himself, is left unresolved by the text.
- **Interpretation:**
  - The Westerland decision rule: the moral veto lost to a utilitarian timetable argument when it came from a cold adviser and Kircheis was absent. (DIR, with AI on the conditions)
  - The decision immediately produces guilt that seeks an outlet. (DIR)
- **Alternatives:** Ambition versus a sincere belief in lives saved. The text gives both. (UNR as to dominance)
- **Related:** O037, O061, O062.
- **Confidence:** HIGH for the conduct. MODERATE for the condition set.

**S01-O036 — Kircheis@K2**
- **Locator:** M02-C06 §Ⅶ (end).
- **Mode:** DS and NI.
- **Conduct:**
  - Defends Reinhard charitably against the rumor and imposes a gag order.
  - Asks himself what he would do if it were true, and finds no answer.
- **Interpretation:** Loyalty first, suppression of the information second, moral judgment suspended. (DIR) What would win if the rumor were true is UNR.
- **Confidence:** HIGH.

**S01-O037 — Reinhard and Kircheis@R2x/K3**
- **Locator:** M02-C08 §Ⅰ.
- **Mode:** DS and NI. Private, one to one, with no audience.
- **Conduct:**
  - Reinhard offers wine or coffee and wishes for Annerose's apple tart. Kircheis notices a fleeting displeasure.
  - The narrator says that since childhood Reinhard could not lie only to Annerose and Kircheis ("噓をつけない"). He admits the truth unwillingly.
  - He feels the old childhood equality and wishes for hierarchy, out of guilt.
  - Losing on the merits, he lashes out: "お説教はたくさんだ" (enough sermons), and asks who asked for Kircheis's opinion and what Kircheis is to him.
  - Kircheis answers in formal register, as the faithful subordinate of "ローエングラム侯".
  - Reinhard knows a private apology would mend it but cannot make one. The narrator calls this unconscious 甘え. He loses confidence.
- **Interpretation:**
  - Under fresh guilt, a moral correction from the intimate who is most often right produces a status attack instead of repair. (DIR)
  - The barb–regret–repair loop of O010 and O011 fails here. (AI)
  - Capacity for apology exists; willingness is blocked. (SA, narrator)
- **Linguistic note:** Kircheis's switch to the title is a rebuke in register. (DIR)
- **Related:** O010, O011, O038.
- **Confidence:** HIGH.

**S01-O038 — Reinhard and Annerose@R2x/A1**
- **Locator:** M02-C08 §Ⅱ.
- **Mode:** NI, DS and letter.
- **Reinhard:**
  - Justifies himself by utilitarian totals and calls Kircheis a formalist (NI).
  - Is displeased that Annerose rates Kircheis's judgment higher, and jealous of her separate letter to him.
  - Fiercely defends Kircheis to Oberstein, even if the whole universe became his enemy.
  - Is annoyed that Oberstein is right in theory.
- **Annerose's letter:** Better to consult Siegfried than to regret after losing ("失ってから後悔する").
- **Interpretation:**
  - Self-justification, jealousy and protective loyalty coexist. (DIR)
  - He defends Kircheis to third parties while punishing him in private. (AI)
  - Annerose foresaw the risk and again routed correction through Kircheis. (DIR)
- **Confidence:** HIGH.

**S01-O039 — Kircheis and Reinhard@K3/R2x**
- **Locator:** M02-C09 §Ⅰ @~4.3k–5.3k.
- **Mode:** NI, DS and DB.
- **Kircheis:**
  - Is disarmed under the new rule and tells himself not to claim privilege.
  - Sad, but believes Reinhard will understand eventually ("いずれわかってくださる"), then doubts it.
- **Reinhard:** Avoids his eyes and intends to make him use formal address.
- **After the assassination:**
  - Reinhard thinks "自分のせいだ" (my fault).
  - Regresses, telling Kircheis they will go to Annerose.
  - Refuses to deliver the message: "噓をつくな、ミッターマイヤー" (don't lie).
  - Kircheis's last words ask him to take the universe and tell Annerose that Siegfried kept the old vow.
- **Interpretation:**
  - Kircheis's last priorities: Reinhard's goal, then the promise to Annerose. (DIR)
  - Reinhard's first appraisal is self-blame, followed by denial and regression. (DIR)
  - Acute grief is an exceptional state, not baseline. (AI)
- **Confidence:** HIGH.

**S01-O040 — Reinhard and Annerose@R3/A2**
- **Locator:** M02-C09 §Ⅱ–Ⅲ @~11.5k–12.5k.
- **Mode:** DS, DB and reported speech.
- **Reinhard:**
  - Neither eats nor sleeps beside the body.
  - Oberstein, in reported speech, judges that Reinhard wants a "big culprit".
  - In §Ⅲ Oberstein provokes him ("こわいのですか、姉君が", are you afraid of your sister?) and praises him for blaming himself rather than Oberstein.
- **Annerose:**
  - Sheds no tears. Says "かわいそうなラインハルト" (poor Reinhard) and that he now has nothing left to lose.
  - Leaves Schwarzen and sets terms: they will not meet for a while; she has only a past; he may come when tired, "まだあなたは疲れてはいけません" (but you must not be tired yet).
  - Stays silent when asked whether she loved Kircheis.
- **Interpretation:**
  - Annerose's response is controlled, compassionate toward Reinhard and self-directed (withdrawal), not accusatory. (DIR)
  - Her silence on love is UNR.
  - The separation is her initiative, with stated terms. (DIR)
- **Confidence:** HIGH for the acts. Motive: see O068 and O071.

**S01-O041 — Reinhard@R3 (onset)**
- **Locator:** M02-C09 §Ⅲ @~13.5k–14.5k.
- **Mode:** DS, NI and narrator.
- **Conduct:**
  - Orders all Lichtenrade males aged ten and over executed ("一〇歳以上の男子"), using his own age at cadet-school entry as the threshold.
  - Challenges his admirals to try to overthrow him; Reuenthal hears a changed laugh.
  - Says he has shed much blood already and a few more drops ("数滴") make no difference.
  - Thinks a hunger of the heart can never be filled ("心の飢え").
- **Interpretation:**
  - Severity toward the living rises immediately after the loss. (DIR)
  - He personalizes the threshold. (DIR)
  - The narrator explicitly flags the hunger as permanent: a new state, not a mood. (SA via NI)
- **Valid_from:** R3.
- **Related:** O044 (later: he does not want to be a killer of children); O066.
- **Confidence:** HIGH.

### 3.3 Post-Kircheis regent and conqueror (R3)

**S01-O042 — Hilda and Reinhard@H2/R3**
- **Locator:** M03-C04 §Ⅱ–Ⅲ.
- **Mode:** NI, DS and DB.
- **Hilda (NI):**
  - Wants him to be a builder, not a conqueror; she is not a pacifist.
  - Holds back the question "what would Kircheis say?": only Annerose could say that. Kircheis had held the reins.
- **Reinhard on Kempf:** If he dies of it, that is the measure of the man.
- **At lunch with Hilda:**
  - He values her mind.
  - She criticizes indirectly, in past tense, and deflects playfully ("そんな目をなさるとこわいですわ", don't look at me like that, it frightens me).
  - He says he too does not want to be a killer of infants ("幼児殺害者になるのはいやだ") and wants to be more generous, and as right as possible, compared with his enemies.
- **Hilda's motive:** Posterity's judgment; she does not see usurpation as shameful.
- **Interpretation:**
  - Hilda's correction style: indirect, past tense, ironic and self-limiting. She explicitly declines the Kircheis lever. (DIR)
  - Reinhard is receptive to correction framed as his own wish to be generous. (DIR)
- **Related:** O041 (the contrast is the point).
- **Confidence:** HIGH.

**S01-O043 — Reinhard@R3**
- **Locator:** M03-C04 §Ⅴ.
- **Mode:** DS (alone) and NI. Hilda is the observer.
- **Conduct:**
  - Alone where Kircheis died, he says "おれは寒いのだ、キルヒアイス" (I'm cold, Kircheis).
  - Wishes he could go back twelve years and opens the pendant.
  - Hilda wonders whether he opens his heart only to the dead ("死者にたいしてしか") and resolves to act.
- **Interpretation:**
  - Private register (おれ) survives only in speech to the dead. (DIR)
  - Hilda reads it and takes initiative. (DIR)
- **Confidence:** HIGH.

**S01-O044 — Reinhard@R3**
- **Locator:** M03-C09 §Ⅲ.
- **Mode:** DB, NI and DS.
- **Conduct:**
  - Furious at Müller's defeat: throws a glass, shuts himself in his study, intends punishment.
  - Sees the pendant in a mirror and remembers Kircheis's plea for clemency after Amritsar.
  - Pardons Müller ("それでいいだろう、キルヒアイス？").
  - Has Shaft arrested for corruption.
- **Interpretation:**
  - Anger goes onto objects, then an internalized Kircheis regulates the punitive impulse. (DIR)
  - Counterexample to "severity always rises after loss" (O041, O066). (DIR)
- **Confidence:** HIGH.

**S01-O045 — Annerose and Hilda@A2/H2**
- **Locator:** M04-C01 §Ⅱ.
- **Mode:** DS, DB and NI (Hilda's).
- **Situation:** Hilda goes as envoy because Annerose will not see Reinhard.
- **Annerose:**
  - Says she has neither need nor right to guards.
  - Calls herself the guilty woman who took Kircheis's life ("罪の深い女").
  - Shelters Konrad of the enemy Mohdel house.
  - Tests Hilda: does that include you yourself?
  - Accepts the guards but will not move.
  - Asks to be called Annerose.
- **Hilda:**
  - Makes an emotional appeal against her own preference for reasoning.
  - Is at a loss for an answer for the first time, but not ashamed.
  - Walks rather than drives, as exercise.
- **Interpretation:**
  - Annerose's self-blame is explicit. (DS)
  - Her protection of the vulnerable crosses partisan lines. (DIR)
  - She probes motives with precise questions. (DIR)
  - Hilda flexes method when reason fails. (DIR)
- **Preference:** Walking as moderate exercise, SITUATIONAL_CHOICE. A single occurrence.
- **Confidence:** HIGH.

**S01-O046 — Reinhard@R3**
- **Locator:** M04-C02 §Ⅳ.
- **Mode:** DS and narrator.
- **Conduct:** Says "流血の道だな" (a path of blood). The narrator notes that Kircheis would never have allowed sacrificing the innocent Molt.
- **Interpretation:** Accepts the means knowingly. (DIR) The narrator again uses Kircheis as the measure of what Reinhard lost. (SA)
- **Confidence:** MODERATE. Limitation: one window only.

**S01-O047 — Reinhard and Hilda@R3/H2**
- **Locator:** M05-C06 §Ⅴ.
- **Mode:** DS and narrator.
- **Conduct:**
  - Tells Emil to retreat when necessary and to learn from Yang, not from him.
  - Says he set out to take back what was taken from him, "だが……" (but…), and breaks off.
  - The narrator hedges that Emil may be a substitute figure.
  - Hilda advises avoiding Yang. Reinhard replies, self-mockingly, that his legitimacy rests on invincibility, not saintly virtue.
  - Keeps Hilda off the flagship, citing his duty to her father.
- **Interpretation:**
  - His advice to others contradicts his own conduct. (DIR; see O048)
  - He knows his legitimacy depends on never losing, which binds his choices. (DS)
- **Confidence:** HIGH.

**S01-O048 — Reinhard@R3**
- **Locator:** M05-C08 §Ⅲ–Ⅳ.
- **Mode:** DB, NI and DS.
- **Situation:** Near defeat by Yang.
- **Conduct:**
  - Fingers the pendant and misses Kircheis's counsel.
  - Thinks: has he won all along only to lose at the end? Was he a man who could come only this far ("ここまでしかこれない男")?
  - Refuses to escape: has a coward ever been the final victor? If he is killed here, he was only that sort of man ("そのていどの男").
  - The narrator notes he has forgotten his own lesson to Emil.
- **Interpretation:**
  - Self-worth tied to strength overrides his stated retreat principle when his own person is at stake. (DIR plus SA)
  - Characteristic error: he cannot take his own advice. (AI)
- **Related:** O015, O047.
- **Confidence:** HIGH.

**S01-O049 — Hilda@H2**
- **Locator:** M05-C09 §Ⅰ–Ⅱ.
- **Mode:** DB, DS and NI.
- **Conduct:**
  - Commandeers a cruiser, half by persuasion and half by after-the-fact consent.
  - Plans a strike on Heinessen that exploits Yang's character, saying she must use it while knowing it is base ("卑劣を承知で").
  - Picks Mittermeyer by intuition while distrusting intuition.
  - Then fears she may have planted ambition in Reuenthal ("愚行のきわみ", the height of folly).
- **Interpretation:**
  - When Reinhard's life is at stake she acts beyond her authority and accepts ethically uncomfortable means, owning the discomfort. (DIR)
  - Her error profile includes post-hoc self-reproach over second-order effects. (DIR)
- **Confidence:** HIGH.

**S01-O050 — Reinhard@R3**
- **Locator:** M05-C10 §Ⅱ.
- **Mode:** DS to Yang.
- **Conduct:**
  - Speaks of the vow with Kircheis: Kircheis was always the one sacrificed ("いつも彼"), and Reinhard leaned on him completely.
  - Says that if that friend were alive, Yang would now be a corpse.
  - Says he is not an avenger but wanted an equal opponent ("互角の敵手").
- **Interpretation:**
  - To an admired enemy, he volunteers self-criticism about dependency. (DS)
  - His motive is framed as rivalry, not revenge. (SA, self-report)
- **Confidence:** HIGH.

**S01-O051 — Reinhard and Hilda@R3/H2**
- **Locator:** M05-C10 §Ⅲ; M06-C05 §Ⅰ.
- **Mode:** DS and narrator.
- **Conduct:**
  - Refuses viscerally to meet Trünicht.
  - Hilda appeals to keeping pledges. He concedes the substance but still will not meet him.
  - To Hilda: he is a narrow-hearted man ("私は心の狭い男だ"), cannot thank her now, and asks for a little time.
  - Appoints Lennenkampf and dismisses Oberstein's warning: if he fails, he will be cut off.
  - M06-C05 §Ⅰ: the appointment later leaves him with anger and regret.
- **Interpretation:**
  - Correction is accepted in substance with a delayed, self-aware acknowledgment. (DIR)
  - He dismisses personnel risk on the theory that he can always cut losses. (DIR; outcome negative)
- **Confidence:** HIGH.

### 3.4 Sovereign (R4, with the R4f fever delta)

**S01-O052 — Hilda@H2 (with childhood background)**
- **Locator:** M06-C01 §Ⅰ.
- **Mode:** Narrator, NI and DS.
- **Background:**
  - As a child she was indifferent to noble accomplishments; she had an eye for recognizing experts; she said she did not need to be cute ("かわいくなくてもいいもん"); she read and walked in the fields.
- **Conduct:**
  - Hesitates, unusually for her, to rebuke her dying cousin, then indulges his request. This becomes the origin of the incident.
  - Her father warns against mixing public and private.
- **Narrator:** Her flaw (and probably Reinhard's) is interpreting the irrational through reason.
- **Interpretation:**
  - Private compassion overrode her public judgment once, with serious consequences. (DIR)
  - The narrator names a shared cognitive bias. (SA)
- **Preference:** Reading and field walks in childhood, REPEATED_VOLUNTARY_CHOICE. Narrator summary of habit.
- **Confidence:** HIGH.

**S01-O053 — Reinhard and Hilda@R4/H2**
- **Locator:** M06-C01 §Ⅲ–Ⅴ @~19.7k–20.0k and after.
- **Mode:** DS, DB and narrator.
- **Situation:** Hostage crisis.
- **Conduct:**
  - Will not plead. He values the power not to obey someone he hates ("きらいな奴の命令をきかずにすむ力").
  - Says there is nothing worth regretting, and jokes self-mockingly about a fourteen-day dynasty.
  - Refuses to let the pendant be touched ("いやだ").
  - When the baron grabs the pendant, Reinhard strikes him; the narrator calls the reaction out of the ordinary. The detonator falls.
  - §Ⅴ: Should one punish the weapon the culprit held? He absolves the Mariendorfs ("兇器を…処罰するか").
  - To the pendant he says that fighting to keep power brings no joy and that he wants to shatter himself.
  - The narrator says he always answers enmity with equal or greater retaliation.
- **Interpretation:**
  - Humiliation-avoidance outranks survival. (DIR)
  - The pendant is a boundary object that triggers impulsive violence. (DIR)
  - Clemency to the Mariendorfs uses the instrument–agent distinction. (DS)
  - The narrator's retaliation rule is SA, and O044 qualifies it.
- **Confidence:** HIGH.

**S01-O054 — Reinhard@R4**
- **Locator:** M06-C04 §Ⅰ.
- **Mode:** DS and narrator.
- **Conduct:**
  - Is sarcastic to Oberstein about a number two and the empress.
  - Ends the Mariendorfs' confinement and forbids blaming them, though privately hurt and publicly undermined.
- **Interpretation:** He protects Hilda's family at a cost to himself. (DIR)
- **Confidence:** MODERATE.

**S01-O055 — Reinhard and Hilda@R4/H2**
- **Locator:** M07-C06 §Ⅰ.
- **Mode:** DS, DB and NI (Hilda's).
- **Conduct:**
  - Hilda again urges him to avoid Yang.
  - He is sarcastic: even a peerlessly clever Fräulein makes mistakes. Then "赦せ" (forgive me). He does not change course.
  - Later: "予は負けたのだ" (I lost) and the credit goes to the Fräulein.
  - Barely restrains himself from biting his nails.
- **Hilda (NI):**
  - He fears being said to have lost more than losing itself.
  - Would he choose death by a great enemy over decline? (Left as a question.)
  - She joined him for the height of his gaze and the strength of his wings.
  - His motives are private just anger plus public just aspiration.
- **Interpretation:**
  - The barb–apology loop is intact toward Hilda in R4, but apology does not mean compliance. (DIR)
  - He acknowledges failure explicitly after the fact. (DIR)
- **Confidence:** HIGH.

**S01-O056 — Reinhard and Hilda@R4/H2**
- **Locator:** M07-C07 §Ⅰ.
- **Mode:** DB and DS.
- **Conduct:**
  - Smashes a glass, then hears Lutz out calmly.
  - Hilda corrects an overestimate of coordinated enemy action.
- **Interpretation:**
  - Object discharge, then composure toward the person. (DIR)
  - Hilda contributes analytically to calibration. (DIR)
- **Confidence:** MODERATE.

**S01-O057 — Reinhard and Hilda@R4/H2**
- **Locator:** M07-C09 §Ⅴ.
- **Mode:** DB, DS and narrator via Hilda.
- **Conduct:**
  - Dresses before evacuating, for appearances; puts his gown on Emil; ignores the risk of snipers.
  - Vows not to return until Yang kneels.
  - On Elfriede: proposes abortion, then leaves the matter to Hilda ("フロイラインにまかせる").
  - When Hilda mentions Annerose he rebuffs her ("あなたには関係のないことだ", none of your concern). Hilda apologizes and notes the inconsistency.
- **Narrator via Hilda:** He is not cruel; his sensibility is devoted to the universe and one other being.
- **Interpretation:**
  - Appearance and dignity outrank safety. (DIR)
  - He delegates matters of sexuality and reproduction. (DIR)
  - Annerose is a closed topic, and Hilda is excluded. (DIR)
- **Confidence:** HIGH.

**S01-O058 — Reinhard and Hilda@R4/H2**
- **Locator:** M08-C01 §Ⅰ–Ⅱ @~3.4k–9.0k.
- **Mode:** DS, DB and NI (Hilda's).
- **Hilda (NI, §Ⅰ):** His true motive for the campaign is personal pride and rivalry. Were Yang to kneel, he would be disappointed.
- **Reinhard:**
  - Smiles a little maliciously to invite her rebuttal, and calls her unexpectedly stubborn. The narrator says this is "ignoring his own character".
  - §Ⅱ: misreads, or pretends to misread, her expression in order to invite her strategic view.
  - Muses about giving Yang five fleets ("五個艦隊ほど"); the narrator leaves unclear at whom the irony is aimed.
  - Hilda's reductio: then go home and fight when Yang is stronger. He does not answer and toys with the pendant.
- **Interpretation:**
  - In R4 he solicits contradiction from Hilda. (DIR)
  - A reductio built on his own premise silences him but does not change his course. (DIR)
- **Confidence:** HIGH.

**S01-O059 — Reinhard and Hilda@R4f/H2**
- **Locator:** M08-C05 §Ⅰ @~5.7k–6.0k.
- **Mode:** DS, NI (Hilda's) and narrator.
- **Hilda:**
  - Argues that concession leaves the rights and responsibility with him.
  - Does not press, believing battle is his spiritual nourishment.
- **Reinhard:**
  - Hurt: among the living only she says such things, and he cannot be expected always to welcome it.
  - Fever brings Kircheis in a dream: Kircheis has come to admonish him.
  - Uses おれ in front of Hilda.
  - Agrees, to Kircheis, only to talk ("話しあってみるだけだ").
  - Publicly justifies talks by his fever, the troops' fatigue and supply.
  - Emil brings hot milk with honey.
- **Narrator:** The dead man's spirit achieved what Hilda, Mittermeyer and Reuenthal could not.
- **Interpretation:**
  - The internalized Kircheis still outranks every living adviser. (SA plus DIR)
  - He conceals the real cause behind a public rationale. (DIR)
  - Fever lowers the register barrier (おれ before Hilda). This is a situational delta. (DIR)
- **Confidence:** HIGH.

**S01-O060 — Reinhard@R4f**
- **Locator:** M08-C07 §Ⅳ.
- **Mode:** DS, NI and narrator.
- **Conduct:**
  - States a principle: if one noble's death saves ten thousand commoners, so be it; those who don't want to starve should work.
  - Ill, refuses food and snaps at Emil, then immediately regrets it: he nearly became a tyrant ("暴君になってしまう").
  - Apologizes: "悪かった、エミール" (I was wrong, Emil); he sometimes cannot manage his own short temper. Eats two spoonfuls.
  - Is surprised that Steinmetz delayed marriage to imitate him.
- **Interpretation:**
  - The barb–regret–repair loop extends to a subordinate child in R4. (DIR)
  - He is blind to the effect of his own example on subordinates. (DIR)
- **Confidence:** HIGH.

**S01-O061 — Reinhard@R4**
- **Locator:** M09-C02 §Ⅱ.
- **Mode:** DB, DS and narrator.
- **Situation:** A Westerland survivor attacks and accuses him.
- **Conduct:**
  - Reinhard is stunned.
  - Oberstein takes the blame.
  - Reinhard forbids the execution ("もうヴェスターラントでひとりも", not one more for Westerland).
  - Indecisive, his shoulders slump.
- **Interpretation:**
  - Westerland guilt is the strongest inhibitor in R4: it halts his usual retaliation (compare the narrator's rule in O053). (DIR)
- **Confidence:** HIGH.

**S01-O062 — Reinhard and Hilda@R4/H2**
- **Locator:** M09-C02 §Ⅲ.
- **Mode:** DS and DB.
- **Situation:** At night, drinking; wine spilled.
- **Reinhard:**
  - Says he is a murderer and a coward who does not deserve cheers ("歓呼には値しない").
  - Asks her not to go and not to leave him alone ("ひとりにしないでくれ").
- **Hilda:**
  - Avoids both the "only two million" line and full justification.
  - Frames the events in sequence: crime, then retribution (Kircheis's death), then results.
  - Says it was necessity, not choice ("選択ではなく必然"); she will be a good straw to cling to.
- **Interpretation:**
  - His first explicit request for help in the inspected corpus, at a point of collapse. (DIR)
  - Hilda's craft: she chooses a frame that neither excuses nor condemns. (DIR)
- **Confidence:** HIGH.

**S01-O063 — Reinhard and Hilda@R4→H3**
- **Locator:** M09-C02 §Ⅳ–Ⅴ.
- **Mode:** DS, NI and narrator.
- **Reinhard:**
  - Proposes through her father, with roses, on Mittermeyer's model.
  - Will not be like the dissolute Goldenbaum emperors.
  - Ashamed of depending on a woman other than one person.
  - Thinks: Kircheis died unmarried, so may he marry? (NI)
- **Count Mariendorf:** Calls him a "genius boy", inexperienced.
- **Hilda:** Thinks he proposes from duty. On her own feelings: "わからないわ" (I don't know); she respects him. "わたし立てない" (I can't stand up).
- **Narrator:** Corrects posterity's "ascetic" verdict: low desire, not discipline, plus restraint about abusing power; guilt over Kircheis "かもしれない" (perhaps).
- **Interpretation:**
  - Romantic conduct is copied from models and governed by duty and anti-Goldenbaum principle. (DIR)
  - Guilt toward Kircheis even governs marriage permission. (NI)
  - Hilda's self-knowledge has a gap in matters of affect. (DS)
  - The historian's verdict is explicitly qualified. (SA)
- **Confidence:** HIGH.

**S01-O064 — Reinhard@R4**
- **Locator:** M09-C04 §Ⅰ @~1.2k–3.4k.
- **Mode:** Narrator.
- **Conduct:**
  - Never neglected imperial duty; the only time he abandoned public duties was right after losing Kircheis.
  - In idle time he sips coffee half absent-mindedly, reads thick dull books, plays 3D chess with Emil and Lücke, and rides with them.
  - The narrator calls his life unrelated to refined pleasures ("風流と無縁"); idle time weighs on him.
  - Refuses other women while awaiting Hilda's answer, a rationalization since he finds them bothersome anyway.
  - After this he begins attending theater, music and painting he had shown little interest in, because being alone weighs on him ("ひとりでいると気が重くなる", narrator's にちがいなかった). The escorts dread it.
- **Interpretation:**
  - Leisure is undirected. (SA)
  - His arts attendance is avoidance of solitude, not taste: SITUATIONAL_CHOICE, compare O065.
  - Duty is robust under private stress. (SA)
- **Confidence:** HIGH.

**S01-O065 — Reinhard and Hilda@R1/H1 (contrast)**
- **Locator:** G03-C06 §Ⅱ.
- **Mode:** NI and DS.
- **Conduct:**
  - Reinhard is relieved not to be invited to a concert he has no interest in.
  - Hilda at 17 prefers politics and military affairs to art and offers, half in jest, to become his chief of staff ("参謀長になって").
- **Interpretation:**
  - Reinhard's lack of interest in concerts is stable from 18. His later arts attendance (O064) is situational, not a change of taste.
  - Hilda's interest is explicit from 17.
- **Preference:**
  - Reinhard, no interest in concerts: EXPLICIT_PREFERENCE (NI).
  - Hilda, politics over art: EXPLICIT_PREFERENCE.
- **Confidence:** HIGH.

**S01-O066 — Reinhard@R4**
- **Locator:** M09-C06 §Ⅰ; M09-C07 §Ⅰ.
- **Mode:** DS, DB, NI and narrator.
- **Conduct:**
  - Offers Mittermeyer the right to refuse the Reuenthal command.
  - Sweeps a glass aside.
  - Earlier he had trusted Reuenthal against rumors.
  - The narrator says that when grief and guilt over the dead flow back onto the living, severity accelerates.
  - He is angered that Mittermeyer is not angry.
  - C07: feeling says killing Reuenthal won't bring peace; reason says it must be done; deeper, he asks whether Reuenthal so hates bowing to him ("頭をさげるのが").
  - He contrasts Reuenthal with Yang, who was never his vassal.
  - Recalls his own challenge to his admirals (O041), then rejects guilt by the principle of superior strength.
- **Interpretation:**
  - Narrator-stated mechanism: grief transferred onto the living raises severity. (SA)
  - Reinhard reads Reuenthal's pride accurately, through a lens of personal rejection. (DIR)
  - He resolves guilt about his own words by appeal to the strength principle. (DIR)
- **Confidence:** HIGH.

**S01-O067 — Reinhard, Hilda and Annerose@R4→H3/A3**
- **Locator:** M09-C09 §Ⅴ.
- **Mode:** DS, NI and narrator.
- **Reinhard:**
  - Proposes again: her advice has never once been wrong ("一度も誤ったことがない").
  - Asks whether it isn't cold today and whether she has caught cold. The narrator presents this as his best tenderness.
- **Hilda:** Knows his flaws and values them; she wanted to be chosen.
- **Annerose:**
  - Thanks Hilda for loving her brother ("好きになってくださって").
  - Says Reinhard never had a father.
- **Narrator:**
  - Annerose kept her distance deliberately so he would not chase her shadow; her bond with Kircheis complicates this.
  - Historians are divided along gender lines; one can only compare probabilities.
  - Had she refused the marriage, he would have obeyed.
- **Interpretation:**
  - Annerose re-engages actively. (DIR)
  - The deliberate-distance reading is SA and contested in the text itself (UNR).
  - Annerose holds a veto. (SA, counterfactual)
- **Confidence:** HIGH for the conduct. UNR for Annerose's motive.

### 3.5 Terminal (R5), with A3 and H3

**S01-O068 — Annerose, Hilda and Reinhard@A3/H3/R4**
- **Locator:** M10-C01 §Ⅱ.
- **Mode:** DS, DB and NI (Hilda's).
- **Annerose:**
  - Says she can only ask; she made a devoted person unhappy; may Hilda be happy.
  - Skipped the coronation but attends the wedding.
- **Hilda:** Notices Annerose's pallor.
- **Reinhard:** Says he will call her Hilda and asks her to call him Reinhard. Hilda infers Annerose advised this. Later they revert to empress and Majesty.
- **Interpretation:**
  - Annerose mediates intimacy indirectly. (INF via Hilda)
  - The private naming does not hold against the formal habit. (DIR)
- **Confidence:** MODERATE.

**S01-O069 — Annerose, Hilda and Reinhard@A3/H3/R4**
- **Locator:** M10-C03 §Ⅱ @~4.0k–5.0k.
- **Mode:** DS, DB and NI (Annerose's).
- **Situation:** Reinhard says he does not need his sister. Hilda overrides him and calls her.
- **Annerose:**
  - Says the emperor is Hilda's ("あなたのものです"): please do not abandon him.
  - Says that three and a half years ago he may have felt she had abandoned him; she knew he wanted comfort, but she knew something else as well.
- **Annerose (NI):**
  - On learning of Kircheis's death from Oberstein, her consciousness sank into dark water.
  - She had sensed Kircheis's eyes changing from admiration to something deeper and more serious, and had felt bewilderment and awe ("とまどいと畏れ").
- **Narrator's question:** Did she wish for her brother's genius to bloom, and was the wish granted? Left open.
- **Annerose to Hilda:** Reinhard shares the past with Annerose and the future with Hilda, and with the unborn child.
- **Narrator:** Annerose will never bear or raise children.
- **Interpretation:**
  - Annerose perceived Kircheis's love and responded with ambivalence, not reciprocation or rejection. (DIR, NI)
  - The withdrawal was not ignorance of Reinhard's need. (DS)
  - Hilda overrides the emperor's stated wish on personal matters. (DB)
- **Limitation:** The "something else" she knew is expressed through the memory narration, not stated outright. Exact content is UNR.
- **Confidence:** HIGH for the conduct and NI. UNR for the full motive.

**S01-O070 — Reinhard and Hilda@R4/H3**
- **Locator:** M10-C04 §Ⅰ.
- **Mode:** DS and NI (Hilda's).
- **Hilda:** Reads that he wants to go to Heinessen himself.
- **Reinhard:**
  - Says Oberstein always argues so correctly that no rebuttal is left.
  - Jokes that Oberstein might depose him; pays clumsy compliments.
- **Hilda (NI):** Fears his ceasing to be himself more than the journey. Her being his wife constrains him.
- **Reinhard:** "……すまない" (sorry).
- **Interpretation:**
  - He resents unanswerable correctness. (DS)
  - Marriage operates as a real constraint that he accepts with apology. (DIR)
- **Confidence:** MODERATE.

**S01-O071 — Annerose@A3**
- **Locator:** M10-C06 §Ⅱ–Ⅲ.
- **Mode:** DB and DS.
- **Situation:** An assassin attacks.
- **Conduct:**
  - Throws a statue at the assassin and shields Hilda bodily.
  - Orders Kessler, announcing that the empress is giving birth ("ご出産なさいます"), with pride in her eyes.
  - Holds the baby.
- **Interpretation:**
  - Physical courage and command are shown when family is endangered. (DIR)
  - There is no earlier physical test, so this is an evidence gap filled, not demonstrated development.
  - Her earlier practical agency (O008, O030, O040, O045) makes it consistent: REVEALED_NOT_NEW is defensible for initiative, not for physical courage specifically.
- **Confidence:** HIGH.

**S01-O072 — Reinhard and Annerose@R5/A3**
- **Locator:** M10-C10 §Ⅱ.
- **Mode:** DS and NI (Annerose's).
- **Situation:** Annerose and Hilda nurse him in turns.
- **Reinhard:** "夢を見ていました、姉上" (I was dreaming, Sister): he has seen enough.
- **Annerose (NI):**
  - His gentleness signals death.
  - Was battle his goal since some change, or his essence from the start? Unanswered.
  - She did not want thanks; she wanted him to ignore her and fly. He was her only thread to the world after Kircheis.
- **Reinhard:** Gives her the pendant, returning Kircheis ("キルヒアイスもお返しします"), long borrowed.
- **Interpretation:**
  - Terminal softening is noted by Annerose. (NI)
  - The pendant's return closes the loop of guilt and dependency. (DIR)
  - The essence-or-change question is explicitly UNR in the text.
- **Confidence:** HIGH.

**S01-O073 — Reinhard and Hilda@R5/H3**
- **Locator:** M10-C10 §Ⅳ.
- **Mode:** DS and narrator.
- **Reinhard:**
  - Wants his son to have an equal friend (Felix).
  - Says the empire should be ruled by whoever is strong ("強い者がそれを支配すればよい").
  - Says of Oberstein that he always has a plausible reason. Ambiguous.
  - Tells Hilda she may govern more wisely than he; a constitutional transition is acceptable; the dynasty need not survive if Alexander lacks ability.
  - Last words: once he holds the universe … everyone together … ("みんなで……").
- **Hilda:** Says he died having spent his allotted life, then sheds her first tears.
- **Interpretation:**
  - The strength principle is consistent to the end, applied even against his own dynasty. (DIR)
  - The final wish is for the trio's togetherness, the childhood frame. (DS; how to read it is AI)
- **Confidence:** HIGH.

## 4. Mechanisms and patterns

**MECH-R1: Correction uptake depends on framing and guilt state (Reinhard)**
- **Status:** CANDIDATE_POLICY.
- **Trigger:** Someone corrects him on strategy or ethics.
- **Appraisal:** He asks whether the correction attacks his competence or dignity, or invokes his own principle.
- **Which priority wins:**
  - His own principle turned back on him (O010), a face-saving rationale (O015), a reductio from his premise (O058), or past-tense indirection (O042): he accepts or falls silent; accepting in substance is possible.
  - A direct moral rebuke while he holds fresh guilt (O037): status attack, no repair.
  - Advice touching his invincibility or personal duel (O047, O055, O058): verbal acknowledgment without change of course.
- **Counterconditions:**
  - Fever and the internalized Kircheis can override his resistance (O059).
  - Advice from Kircheis, while alive and outside guilt states, usually won (O029).
- **Valid:** R1–R5. The modality changes: after R2 the most effective corrector is the dead Kircheis.
- **Recipient conditioning:**
  - Annerose: accepted without argument (O017).
  - Kircheis: loop with repair (O010, O011), failure in R2x (O037).
  - Hilda: sarcasm, then apology, without compliance (O055); solicited contradiction (O058).
  - Oberstein: resented correctness (O070).
- **Characteristic error:** Confuses being lectured with being diminished. His later acknowledgment comes too late to change the decision (O055, O051).
- **Disconfirming observation:** A direct moral rebuke under guilt that he accepts at once.
- **Transfer limits:** Not observed with peers outside the inner circle in this sample.

**MECH-R2: Barb, then regret, then repair (Reinhard, toward dependants and intimates)**
- **Status:** CANDIDATE_POLICY.
- **Supporting:** O010, O011, O055, O060.
- **Adverse:** O037 (no repair under guilt).
- **Trigger:** Irritation, especially when he is shown to be wrong or is ill.
- **Behavior:** A sharp remark, followed within the scene by NI of regret and a minimal repair ("冗談だ", "赦せ", "悪かった").
- **Inhibitor:** Fresh guilt toward the same person blocks the repair (SA, narrator, O037).
- **Error:** Repair addresses the relationship, not the decision.

**MECH-R3: Object discharge of anger, then composure, then a regulator check (Reinhard)**
- **Status:** CANDIDATE_POLICY.
- **Supporting:** O044, O056, O066 (glasses); O053 (striking the baron, an impulsive variant).
- **Regulator:**
  - After R2 the pendant and remembered Kircheis can reverse a punitive intention (O044, O059).
  - Westerland guilt can halt retaliation (O061).
- **Counterexamples:** O041 (Lichtenrade), O066 (Reuenthal). The regulator did not engage or did not prevail.
- **What decides it:** The evidence suggests the regulator engages when the target is a loyal subordinate who failed (Müller), and fails when the target is a political enemy or a defector (Lichtenrade, Reuenthal). (HYP)

**MECH-R4: Strength-contingent self-worth overrides stated prudence (Reinhard)**
- **Status:** CANDIDATE_POLICY.
- **Supporting:** O015, O041, O048, O053, O066, O073.
- **Trigger:** A threat to his person or legitimacy, or an option that would look like flight or begging.
- **Appraisal:** "If I fall here, I was only that sort of man."
- **Behavior:**
  - Refuses retreat, escape or pleading.
  - Seeks a direct duel with a worthy enemy.
- **Overrides:** His own stated principle of retreat (O047 versus O048).
- **Counter:** Fever plus the internalized Kircheis (O059).
- **Valid:** From R1, where self-knowledge is stated in G01-C01, to R5, where it is applied against his own dynasty.
- **Error:** Exposes himself and his state to avoidable risk.
- **Disconfirming observation:** A voluntary retreat to save himself without external override.

**MECH-R5: Necessity override of anticipated intimate disapproval, followed by guilt (Reinhard)**
- **Status:** CANDIDATE_POLICY.
- **Supporting:** O031, O035, O037, O038, O061, O062.
- **Trigger:** An efficacious but morally tainted option, usually urged by Oberstein.
- **Competing priorities:** Hegemony and timetable versus the moral comfort of Annerose and Kircheis.
- **Which wins:** Necessity wins at the decision point (O031, O035). Guilt surfaces afterwards.
- **What the guilt drives:**
  - Self-justification (O038).
  - Displaced aggression (O037).
  - Decades-long inhibition (O061).
  - Self-condemnation that seeks help (O062).
- **Valid:** R2 onward.
- **Recipient conditioning:** Oberstein is tolerated because he is right in theory (O038, O070).

**MECH-R6: Motive-modeling blind spots (Reinhard)**
- **Status:** CANDIDATE_POLICY. The narrator and source attribute the blind spots repeatedly.
- **Domains:**
  - Jealousy (O016).
  - Sexuality and romance (O018, O057, O063).
  - The inner life of the old, weak or plain (O012).
  - His own example's effect on subordinates (O060).
  - Contempt-driven misjudgment (O022).
- **Not a blind spot:** Pride and ambition in others, which he reads well (O066).
- **Error:** Underestimating opponents driven by non-rational motives. Misreading his own influence.

**MECH-R7: Honesty constraint toward Annerose and Kircheis expressed as evasion (Reinhard)**
- **Status:** CANDIDATE_POLICY.
- **Supporting:** O019, O032, O037 (narrator).
- **Behavior:** He will not lie to them, so he deflects, withholds or reveals unwillingly.
- **Counter:** Annerose is a closed topic with Hilda (O057). The constraint does not extend to Hilda in R4.

**MECH-R8: Dependency, then embarrassment, then concealment, then collapse request (Reinhard)**
- **Status:** CANDIDATE_POLICY.
- **Supporting:** O011, O037, O050, O062, O063.
- **Behavior:**
  - Recognizes dependence and blushes or changes the subject.
  - Asks openly only at collapse (O062).
  - Shame follows (O063).

**MECH-K1: Graduated braking (Kircheis)**
- **Status:** CANDIDATE_POLICY.
- **Supporting:** O005, O007, O010, O015, O029, O037.
- **Sequence:**
  1. A look.
  2. A face-saving rationale.
  3. A principle turned back on Reinhard.
  4. A direct moral appeal (only in R2x, and it failed).
- **Valid:** K1–K3.
- **Conditions:** The role is self-assigned and he is more cautious in it than his temperament (O007).
- **Error:** Trust in the bond leads him to underweight structural threats (O032, O039).

**MECH-K2: Ordering of Kircheis's priorities**
- **Status:** CANDIDATE_POLICY.
- **Supporting:** O003, O016, O024, O026, O036, O039.
- **Order:** Annerose's safety and honor, then Reinhard's goals and person, then fairness and mercy to third parties.
- **Behavior:**
  - Mercy is genuine but conditional (O016, O024).
  - Loyalty first; moral judgment suspended when evidence implicates Reinhard (O036).
- **Limit:** Cannot kill the helpless who pose no threat to Annerose (O024).

**MECH-A1: Influence by request, delegation and arranged privacy (Annerose)**
- **Status:** CANDIDATE_POLICY.
- **Supporting:** O017, O019, O030, O038, O068.
- **Behavior:** Brief admonition to Reinhard; requests to Kircheis to watch or scold him; letters.
- **After Kircheis's death:** The channel shifts to Hilda (O068, O069).

**MECH-A2: Self-blame and controlled withdrawal (Annerose)**
- **Status:** OBSERVED, A2.
- **Supporting:** O040, O045, O069.
- **Behavior:** Takes the guilt on herself, sets terms of distance and keeps practical charity going (Konrad).
- **Rival readings:** Deliberate strategic distance (narrator, O067) versus grief-driven self-punishment. UNR.

**MECH-H1: Calibrated indirect correction (Hilda)**
- **Status:** CANDIDATE_POLICY.
- **Supporting:** O042, O055, O058, O059, O062.
- **Tools:** Past-tense framing, playful deflection, reductio, reframing guilt as necessity.
- **Restraint:** Declines the Kircheis lever (O042). Does not press when he is hurt (O059).
- **Error:** Rational modeling of irrational actors (narrator, O052).

**MECH-H2: Initiative beyond authority when Reinhard's life is at stake (Hilda)**
- **Status:** CANDIDATE_POLICY.
- **Supporting:** O043, O049, O069.
- **Behavior:**
  - Commandeers resources.
  - Uses base means while owning the discomfort.
  - Overrides Reinhard's stated wish.
- **Error:** Post-hoc anxiety about second-order effects (O049). Private compassion overrides public prudence (O052).

## 5. Preferences and ordinary life

| Subject | Claim | Category | Locators | Notes |
|---|---|---|---|---|
| Reinhard | Dislikes lettuce | EXPLICIT_PREFERENCE | G05-MORNING §Ⅳ; G01-C05 §Ⅱ | Narrator-stated dislike plus a childhood concealment anecdote (pocketing lettuce); he later wishes he had eaten whatever Annerose cooked |
| Reinhard | Dislikes black bread as served on ship | SITUATIONAL_CHOICE | G05-SILVER @~8.8k | One occasion ("家畜の餌") |
| Reinhard | Wants Annerose's baking (onion pie, apple tart) | REPEATED_VOLUNTARY_CHOICE | G05-SILVER; M02-C08 §Ⅰ | The wish attaches to Annerose's cooking, not to a dish |
| Reinhard | Drinks coffee | REPEATED_VOLUNTARY_CHOICE | G05-SILVER; M02-C08 §Ⅰ; M09-C04 §Ⅰ | No stated preference for how he takes it |
| Reinhard | Hates being lectured | EXPLICIT_PREFERENCE | G03-C01 §Ⅱ; M02-C08 §Ⅰ | |
| Reinhard | No interest in concerts | EXPLICIT_PREFERENCE | G03-C06 §Ⅱ | |
| Reinhard | Arts attendance in M09 | SITUATIONAL_CHOICE | M09-C04 §Ⅰ | Avoidance of solitude, not taste |
| Reinhard | Idle-time activities | REPEATED_VOLUNTARY_CHOICE (habitual, narrator) | M09-C04 §Ⅰ | Coffee, dull books, 3D chess, riding; "風流と無縁" |
| Reinhard | Wine | SITUATIONAL_CHOICE | M02-C08 §Ⅰ; M09-C02 §Ⅲ | |
| Reinhard | Hot milk with honey when ill | ACCOMMODATION | M08-C05 §Ⅰ | Brought by Emil |
| Kircheis | Cream in coffee | UNKNOWN | G05-SILVER @~8.7k | "クリームをたっぷり" completes Reinhard's order; whose cup is ambiguous |
| Kircheis | Pocketed lettuce like Reinhard | ACCOMMODATION | G01-C05 §Ⅱ | Complicity, not dislike |
| Kircheis | Trout with lemon juice | UNKNOWN | G03-C05 §Ⅴ | A childhood memory, not a stated preference |
| Annerose | Baking by hand | EXPLICIT_PREFERENCE | M01-C03 §Ⅲ | Repeated by mention across pieces |
| Hilda | Politics and military affairs over art | EXPLICIT_PREFERENCE | G03-C06 §Ⅱ | |
| Hilda | Reading and field walks in childhood | REPEATED_VOLUNTARY_CHOICE | M06-C01 §Ⅰ | Narrator |
| Hilda | Coffee with plenty of cream and sugar | SITUATIONAL_CHOICE | M02-C02 | Single occurrence |
| Hilda | Walking as exercise | SITUATIONAL_CHOICE | M04-C01 §Ⅱ | |

### Linguistic findings

**Reinhard's first person, by audience and state:**
- ぼく in childhood (O006).
- おれ with Kircheis in private (R1–R2) and to the dead Kircheis (O043).
- 私 in public and formal settings (R1–R3).
- 予 as emperor (R4–R5).
- Slips back to おれ in front of Hilda under fever (O059) and in interior monologue under stress (O066).

**Reinhard's address forms:**
- Always calls Kircheis by surname.
- Calls Annerose 姉上 in speech; 姉さん in childhood.
- Calls Hilda フロイライン, then ヒルダ briefly (M10-C01), then reverts to 皇妃.

**Kircheis:**
- Uses ラインハルトさま in private.
- Switches to the title as a rebuke in register (O037).

**Annerose:** Calls Kircheis ジーク.

## 6. Counterexamples and rival readings

1. **"Kircheis is the merciful one."** Countered by O003, where he refuses mercy first after the insult to Annerose, and O026, where he contemplates eliminating Grimmelshausen. His mercy is conditional (MECH-K2).
2. **"Severity follows loss."** Countered by O044 (Müller pardoned) and O061 (Westerland guilt halts retaliation). Retained only with the target-type condition (MECH-R3).
3. **"Barb, regret, repair" is universal.** Countered by O037 (no repair under guilt).
4. **Anti-covert-means principle.** Countered by O018 (slander tactic) and O031 and O035 (Oberstein's methods).
5. **"Reinhard never lies to Annerose."** Holds, but via evasion and withholding (O019, O032). Toward Hilda, Annerose is a closed topic (O057).
6. **"Ascetic emperor."** The narrator corrects this himself (O063): low desire, not discipline.
7. **"Annerose is passive."** Countered by O008, O030, O040, O045 and O071.
8. **"Hilda is purely rational."**
   - She indulges her cousin (O052).
   - She uses intuition (O049).
   - She makes an emotional appeal (O045).
   - She cannot answer (O045) and does not know her feelings (O063).
9. **"Youthful absolutism is naivety."** The narrator marks one instance as deliberate (O009).
10. **Rival readings left open by the text itself:**
    - Reinhard's disgust after Westerland: at Oberstein or at himself (O035).
    - Annerose's love for Kircheis (O040, O069).
    - Annerose's distance: strategy or grief (O067).
    - Battle as essence or as change (O072).
    - What Kircheis would have done had the Westerland rumor been true (O036).

## 7. Evidence-backed limitations and evidence gaps

### Evidence-backed limitations (opportunity given, conduct shown)

- **Reinhard cannot apologize to Kircheis in R2x.** He knows the remedy and cannot use it (O037).
- **Reinhard cannot model jealousy** (O016).
- **Reinhard cannot follow his own retreat principle when his person is at stake** (O048).
- **Reinhard cannot leave the pendant untouched; it triggers impulsive action** (O053).
- **Kircheis cannot shoot the helpless** (O024).
- **Hilda once fails to rebuke privately when the public interest required it** (O052).
- **Hilda cannot answer Annerose's question** (O045). Limited weight.
- **Annerose cannot or will not say whether she loved Kircheis** (O040). This is an evidentiary limit on us as much as a character limit.

### Evidence gaps (not tested, or not inspected by me)

- **Kircheis's independent command decisions.** Narrator summary only (O034).
- **Kircheis's handling of a direct conflict between Annerose's wishes and Reinhard's.** Never staged in my sample.
- **Reinhard's peacetime governance decisions in detail.** Thinly sampled; the narrator asserts competence (O064).
- **Hilda's ordinary leisure as an adult** beyond walking and reading.
- **Annerose's daily life in A2** beyond Konrad and the guards.
- **The onset and diagnosis of Reinhard's illness.** I did not inspect the passages; R5's valid_from is set by inspected scenes only.
- **Annerose's physical courage before M10-C06.** Untested.

## 8. Assessment of the baseline

**Baseline first opened here.**
- I opened the baseline directory only after sections 1–7 above were written to this file. The shell clock read about 21:47 local.
- Nothing in sections 1–7 was revised after reading, with one exception: the R4f row in the state table. That amendment is marked in place and explained in 8.4.
- The observations in 8.5 were found **after** reading the baseline, while I was checking its claims against the source. They are labeled as such.

**What I read:**
- **02 (Reinhard):** lines 1–260 and 286–858.
- **04:** §III (the trio), §IV (Hilda), §XI.1–2, §XII matrix, §XIV.1–2.
- **05:** §IV (Kircheis), §V (Hilda), the §XIV.1 matrix, §XVI.2.
- **13:** §II.A rows, the §V relationship matrix, the §VI ethics matrix, the §IX one-line formulations, §X.1 and §X.4.

### 8.1 Locator errors (verified against the source text)

| # | Baseline location | Baseline cites | Source shows | How verified |
|---|---|---|---|---|
| 1 | 02 §III.3 | G05-DISHONOR for "自分の正当な権利を主張しない者は…" | **G05-MORNING §Ⅵ** (@~26.5k). The speaker is Reinhard ("弱さに甘んじる奴は、おれは軽蔑する" immediately precedes it). | The phrase does not occur in G05-DISHONOR. |
| 2 | 02 §VI.3 | G01-C03 for the "誠意の欠落を" + "うやうやしさでおぎなった" line | **G01-C01 §Ⅰ** (@~4.3k) | The same passage says he feigned mediocrity against his nature. |
| 3 | 02 §IV.1 | G01-C04 「軍規をただす」 for the court as a spider's web | 蜘蛛 occurs only in **G01-C02**, whose chapter title is 「蜘蛛の巣」 | G01-C04 has no hit. I did not check whether Reinhard himself voices the image. |
| 4 | 02 §VII.6 | "obtain the universe within ten years" at G03-C02 | **G03-C01 §Ⅲ** (@~11.5k) | The source writes the numeral as 一○年, so a 一〇 search misses it. |
| 5 | 02 §VII.6 | "how can he obtain it" at G03-C08 | **G03-C07 §Ⅳ** (@~16.5k) | The narrator's verdict "誇大妄想にちかい" is in the same passage. So 02 §II's "G03-C07–08" is right about C07; C08 was not checked. |
| 6 | 02 §XI (intro); 05 §IV.4; 04 §III.4 | Westerland decision at M02-C07; 04 gives "M02-C07/C09" | Decision: **M02-C06 §Ⅶ**. Confrontation with Kircheis: **M02-C08 §Ⅰ**. C09 is the death. | ヴェスターラント occurs only in M02-C06 (10 hits) and M02-C08 (5); none in C07. |
| 7 | 04 §IV.3–4 | "M09-C03" for the night scene, Hilda as "straw", and the first proposal through her father | **M09-C02 §Ⅲ** (straw) and **M09-C02 §Ⅳ** (proposal) | 藁 occurs only in M09-C02. |
| 8 | 04 §IV.1 | M06-C02 for Hilda as chief secretary "worth more than a fleet" (Mittermeyer) | **M06-C01 §Ⅰ** (@~2.75k) | Not found in M06-C02–C03 with the same pattern. |
| 9 | 04 §III.6 | M10-C07 for naming the child Alexander Siegfried | **M10-C06 §Ⅴ** (@~16.3k) | |
| 10 | 02 §XII.2 | Narrator's "harsh implication" that Reinhard made Kircheis unable to answer (M05-C07–08) | **Not found** in the M05-C08 §Ⅲ windows I read | Unverified, not a confirmed error. |
| 11 | 04 §III.3 | The scene where "either would judge the other if he failed to act" | Not located in my windows | Unverified. |

### 8.2 Confirmations from direct inspection

- **Westerland (02 §XI.1–3).** Confirmed (O035):
  - Reinhard first intends to intervene.
  - He objects with the two-million figure.
  - He consents with "……わかった".
  - Afterwards he asks whether there was no other way, and his disgust is left ambiguous.
  - The narrator says Kircheis would never have advised it.
  - The claim that remorse is real is strengthened by M09-C02 §Ⅱ–Ⅲ (O061, O062).
- **Only Annerose and Kircheis cannot be lied to; the regression to childhood equality; "when did I ask your opinion" (04 §III.4).** Confirmed at M02-C08 §Ⅰ (O037).
- **Annerose's anti-sacrifice norm (04 §III.2; 05 §IV.3).** Confirmed at G05-SILVER @~11.4k: "どちらかがどちらかの犠牲になる" relationships do not last; she wants them to give to each other.
- **The coffee split that respects Reinhard's pride.** Confirmed at G05-SILVER @~9.7k.
- **Kircheis's last words (02 §V.3).** Confirmed at M02-C09 §Ⅰ.
- **Vermilion (02 §VII.4, §IX.5, §IX.7).** Confirmed (O047, O048):
  - He refuses evacuation.
  - He frames death as a verdict ("そのていどの男").
  - Glory chains prudence.
  - His failure mode is the need for a proportionate victory.
- **Fever before the diagnosis, with M05 as the onset (02 §XVI.1).** Confirmed at M05-C05 §Ⅳ, which corrected my own state table (8.4).
- **Shame at depending on a woman other than "the one" (04 §IV.3).** Confirmed at M09-C02 §Ⅴ.
- **Hilda as "straw".** Confirmed at M09-C02 §Ⅲ.
- **Second proposal: her advice was never wrong (04 §IV.4).** Confirmed at M09-C09 §Ⅴ.
- **Hilda constrained by the wife role in M10 (04 §IV.4).** Confirmed at M10-C04 §Ⅰ (O070).
- **Felix as an equal friend; the dynasty conditional; constitutional option (02 §XVII.2, §VIII.4).** Confirmed at M10-C10 §Ⅳ (O073).
- **Kircheis's courteous, non-humiliating command (05 §IV.2).** Confirmed at M02-C06 (narrator; O034).
- **Kircheis's non-possessive love (05 §IV.3).** Confirmed at G05-DISHONOR @~25.3k (O025).
- **13: Annerose works on Reinhard rarely through policy debate; her approval enables Hilda.** Confirmed:
  - Admonitions and delegated correction (O017, O030, O038).
  - The narrator's counterfactual that Reinhard would have obeyed her refusal of the marriage (M09-C09 §Ⅴ).
- **Ceremonial politeness as controlled contempt (02 §VI.3).** Confirmed at G01-C01 §Ⅰ and M01-C01 §Ⅰ (O028).
- **02 §XXIII: little capacity to inhabit ordinary peace.** Confirmed by the narrator at M09-C04 §Ⅰ ("風流と無縁"; idle time weighs on him) (O064).

### 8.3 Refinements and counterexamples

1. **Kircheis's mercy is conditional (05 §IV; 13 rows: "prefers proportion", "humane treatment of … enemies").**
   - The baseline is right about civilians and occupied populations (M02-C06).
   - It omits conditions where mercy loses:
     - He gives the refusal of mercy first after the insult to Annerose (G05-SILVER @~19.9k, O003).
     - He asks himself whether he could eliminate Grimmelshausen (G03-C05 §Ⅰ, O026).
     - His explicit appraisal criterion is relational: useful to Reinhard, kind to Annerose.
   - His braking role is self-assigned and more cautious than his temperament (G05-MORNING §Ⅰ, O007).
   - His one documented loss of temper is in G05-DISHONOR (O023).
   - Recommended form: MECH-K2 (priority ordering), not "humane by nature".
2. **"Kircheis would have opposed Westerland" is SOURCE_ATTRIBUTED.** It comes from the narrator.
   - Kircheis's own NI asks what he would do if the rumor were true and finds no answer (M02-C06 §Ⅶ end, O036).
   - This supports the baseline's caution about counterfactuals (02 §XXII.2; 04 §XIV.1) and should be cited as the reason for it.
3. **The mechanism of the Westerland breach.**
   - 04 §III.4 frames it as "office subordinating relationship". The source supports this and adds a specific, earlier-attested mechanism (MECH-R2):
     - Barb, then regret, then repair succeeded at G03-C01 §Ⅱ and G03-C07 §Ⅰ.
     - It failed at M02-C08 §Ⅰ because fresh guilt blocked the apology. The narrator calls this unconscious 甘え.
     - Jealousy of Annerose's separate letter to Kircheis adds to it (M02-C08 §Ⅱ).
   - The breach is therefore also a characteristic error of correction uptake, not only structure.
4. **"Listens to Hilda", "capacity for correction" (02 §XII.3, §XX.7; 13 Hilda row).**
   - Refine: he listens, often does not comply, and acknowledges afterwards:
     - Advice on Yang refused at M05-C06 §Ⅴ, then refused again with sarcasm and "赦せ" at M07-C06 §Ⅰ, then "功はフロイラインにある".
     - Silenced by a reductio without changing course (M08-C01 §Ⅱ).
     - Concedes on Trünicht in substance, but asks for time to thank her (M05-C10 §Ⅲ).
   - The only adviser whose correction reliably changed his course after M02 is the internalized Kircheis:
     - M03-C09 §Ⅲ: Müller pardoned.
     - M08-C05 §Ⅰ: talks with Yang. The narrator says the dead man's spirit did what Hilda and the admirals could not.
     - M05-C08 §Ⅲ (8.5): the narrator says he would have obeyed Kircheis's advice.
5. **"Grief converted into mission"; the relic (02 §XII.1–2).**
   - Supported. The source adds a behavioral regulator function: the pendant appears at moments of punitive impulse or doubt and can reverse decisions (MECH-R3).
   - Naming the child (04 §III.6) is explicitly framed by the narrator as not atonement ("贖罪ではなく") but gratitude and more (M10-C06 §Ⅴ, see 8.5). The baseline's "political mourning" should carry that qualification.
6. **"Restrains some forms of vengeance" (02 §XII.3) needs conditions.**
   - The narrator states a mechanism: severity accelerates when grief and guilt over the dead flow onto the living (M09-C06 §Ⅰ).
   - Instances:
     - Lichtenrade males aged ten and over (M02-C09 §Ⅲ).
     - Reuenthal (M09-C06–07).
   - Against the mechanism:
     - Müller pardoned (M03-C09 §Ⅲ).
     - The Westerland survivor spared (M09-C02 §Ⅱ).
     - The Mariendorfs absolved by the "weapon versus culprit" distinction (M06-C01 §Ⅴ).
7. **Hilda's "comparatively low self-deception" (13).**
   - True for political analysis. Documented gaps:
     - The narrator names her flaw as interpreting the irrational through reason (M06-C01 §Ⅰ).
     - She indulges her dying cousin against public prudence (M06-C01 §Ⅰ).
     - She says she does not know her own feelings (M09-C02 §Ⅳ).
     - She chooses by intuition, then reproaches herself (M05-C09).
   - Her frankness (02 §XIII.2) is calibrated, not unconditional:
     - She declines to use the Kircheis lever (M03-C04 §Ⅱ).
     - She does not press when he is hurt (M08-C05 §Ⅰ).
     - She is rebuffed on Annerose (M07-C09 §Ⅴ).
8. **Annerose as "institutionally peripheral" (04 §III.2) and "without moral authorship" (13).**
   - Institutionally correct. But:
     - She self-attributes guilt for Kircheis's death ("罪の深い女", M04-C01 §Ⅱ).
     - She shows repeated practical agency:
       - Burial plot (G05-MORNING §Ⅳ).
       - Arranging private access (M01-C03 §Ⅲ).
       - Setting the terms of separation (M02-C09 §Ⅲ).
       - Sheltering Konrad (M04-C01 §Ⅱ).
       - Overriding events physically (M10-C06 §Ⅱ–Ⅲ).
   - 02 §III.2 says she withdraws "rather than allowing his revolution to make her its dynastic ornament". I found no source support for that motive in my windows. The attested motives are:
     - Self-blame.
     - "生きかたがちがう" (M02-C09 §Ⅲ).
     - The narrator's contested reading that she kept her distance deliberately (M09-C09 §Ⅴ, historians divided).
     - Her own later statement that she knew he wanted comfort (M10-C03 §Ⅱ).
   - Treat the "ornament" reading as baseline inference, not textual motive.
   - The baseline does not use Annerose's represented interiority about Kircheis's love ("とまどいと畏れ", M10-C03 §Ⅱ) or her deathbed reflections (M10-C10 §Ⅱ). These are the main direct evidence on her and leave her love UNRESOLVED.
9. **Austerity (02 §VII.5, §XVIII.1).**
   - The narrator corrects posterity's "ascetic" label: low desire, not discipline, plus restraint about abusing power (M09-C02 §Ⅴ).
   - His arts attendance in M09 is avoidance of solitude, not taste (M09-C04 §Ⅰ).
   - Recommend replacing "austerity" as a virtue-claim with "low appetite (narrator), plus anti-Goldenbaum principle".
10. **Relation to truth (02 §XXIII: "despises flattering concealment").**
    - Add his own concealments:
      - Evasion toward Annerose (G01-C05 §Ⅴ).
      - Hiding a side of himself from her (M01-C10 §Ⅱ).
      - A public rationale masking the real cause of the talks (M08-C05 §Ⅰ).
11. **Politeness and indirection are learned, against temperament.** The baseline omits this:
    - The narrator at G01-C01 §Ⅰ: feigning mediocrity was contrary to his nature.
    - G05-MORNING §Ⅰ: he learns indirect resistance from Kessler.
    - Predictive consequence: under threat to his person or dignity, the learned layer drops (O005, O053).
12. **Developmental map (02 §II).**
    - Compatible with my R1–R5.
    - Recommended additions:
      - An explicit exceptional interval, R2x (M02-C06 §Ⅶ to M02-C09 §Ⅰ).
      - Fever as a recurring situational delta from M05-C05 §Ⅳ, not only in M07–M10.
    - "Refusal to lie" as a late stable trait is better put as "cannot lie to two people; evades instead".
13. **Kircheis's "ラインハルトさま" (02 §XIX.3, "originates before imperial office").**
    - Refine: at M10-C06 §Ⅴ, Reinhard himself realizes the honorific cannot have been used from their first meeting and wonders when it began, apparently after cadet school (the window is cut there).
    - The childhood scene has ぼく/きみ and surname address (O006).
    - The honorific originates before office but not before rank consciousness.

### 8.4 Amendment to my own record caused by the baseline

- **What changed.** Baseline 02 §XVI.1 placed fever onset in M05. I verified it at M05-C05 §Ⅳ: fever above 38°C from overwork, the first time in seven years.
- **Why I missed it.** My pre-baseline R4f row started at M08-C05 because my fever query was too narrow. My windows had covered the M08 episodes only.
- **Where the amendment is.** The row is amended in place and marked.
- **What it does not change.** The mechanism claims in O059 are unaffected.

### 8.5 Post-baseline source observations (found while verifying; not part of the pre-baseline record)

**S01-O074 — Reinhard@R3 (R4f delta)**
- **Locator:** M05-C05 §Ⅳ @~17.4k–19.0k.
- **Mode:** NI (memory), DS and DB.
- **Content:**
  - Fever brings a memory that as a child he sometimes stayed in bed with a slight fever to feel Annerose's palm on his forehead.
  - She fed him vegetable soup.
  - Hilda had assigned Emil to care for him.
  - Reinhard teases Emil gently, notices that he used the past tense about his father, and promises to make him his physician.
- **Interpretation:** Fever regresses him toward Annerose-centered care memory. The pattern recurs:
  - Kircheis in the M08-C05 dream.
  - Annerose nursing him in M10-C10.
  - (AI; CANDIDATE)
- **Additional point:** He shows attentive tenderness toward a dependent child. (DIR)
- **Confidence:** HIGH.

**S01-O075 — Reinhard and Kircheis@R1/K1 (485)**
- **Locator:** G03-C01 §Ⅲ @~11.5k.
- **Mode:** DS.
- **Conduct:**
  - Reinhard boasts he might take the universe in about ten years.
  - Kircheis says only "ラインハルトさま！".
  - Reinhard immediately corrects himself ("慢心こそ最大の敵"), laughs ruefully at himself and taps Kircheis's shoulder.
- **Interpretation:** A one-word brake works when Reinhard is in a secure mood. (DIR) This supports MECH-K1.
- **Confidence:** HIGH.

**S01-O076 — Reinhard and Kircheis@R1/K1 (December 485)**
- **Locator:** G03-C07 §Ⅳ @~16.5k.
- **Mode:** DS plus narrator.
- **Conduct:**
  - Frustrated at being outguessed, Reinhard asks how he can take the universe if he is outdone like this.
  - The narrator calls it a lament close to megalomania that only Kircheis knew was not a castle in the air.
  - Kircheis reframes the failure as gained experience, not a setback.
- **Interpretation:** Kircheis's reframing works on failure-induced self-doubt. (DIR) Related: O013.
- **Confidence:** HIGH.

**S01-O077 — Kircheis and Annerose@K1/A1 (flashback in G05-SILVER)**
- **Locator:** G05-SILVER @~9.5k–11.6k.
- **Mode:** NI and DS.
- **Conduct:**
  - Kircheis wants to share a future with both siblings.
  - He splits the last coffee because giving Reinhard all of it would make Reinhard angry.
  - He treats respecting Reinhard's pride as one of his important roles.
  - He outscored Reinhard in practical subjects.
  - After Annerose's anti-sacrifice request, he wanted to ask whether he was necessary to her personally, and suppressed the question.
- **Interpretation:** His attentiveness to Reinhard's pride and his suppressed claim on Annerose are both direct NI. (DIR) This refines O025.
- **Confidence:** HIGH.

**S01-O078 — Reinhard@R1 (age 17)**
- **Locator:** G05-MORNING §Ⅵ @~26.5k.
- **Mode:** DS.
- **Conduct:**
  - Contempt for those who acquiesce in weakness.
  - Says that those who do not assert their own rights are accomplices when others' rights are violated (the line 02 mislocates).
- **Interpretation:** The ethic of strength is explicit at 17 and continuous with M09-C07 §Ⅰ and M10-C10 §Ⅳ (MECH-R4). (DIR)
- **Confidence:** HIGH.

**S01-O079 — Reinhard@R3**
- **Locator:** M05-C08 §Ⅲ @~9.7k–10.5k.
- **Mode:** Narrator and NI.
- **Conduct:**
  - He switches from a sound interception plan without full confidence.
  - The narrator says he would surely have obeyed had Kircheis advised it.
  - His innate drive needed a reaction against passive tactics.
  - He was tempted to defeat Yang without his admirals.
  - He fingers the pendant.
- **Interpretation:** This is a direct statement of the error mechanism in MECH-R4, and of Kircheis's posthumous primacy over living advisers (8.3 item 4). (SA)
- **Confidence:** HIGH.

**S01-O080 — Reinhard@R4 (M10)**
- **Locator:** M10-C06 §Ⅴ @~15.3k–16.7k.
- **Mode:** NI plus narrator.
- **Conduct:**
  - Names his son Siegfried, recalling his own childhood remark that it was a vulgar name.
  - The narrator: not atonement but gratitude and more; time with Annerose seemed repaired after more than a thousand days.
  - He wonders when Kircheis began saying "ラインハルトさま".
- **Interpretation:** The guilt mechanism should not be extended to the naming. (SA)
- **Confidence:** HIGH.

**S01-O081 — Reinhard@R1 (486)**
- **Locator:** G01-C01 §Ⅰ @~4.3k.
- **Mode:** Narrator.
- **Conduct:** Feigns mediocrity "本来の気質に反することだが" (against his nature) and makes up for lack of sincerity with deference.
- **Interpretation:** Indirection is acquired technique, not temperament. (SA) Supports 8.3 item 11.
- **Confidence:** HIGH.

### 8.6 What the baseline lacks that the reconstruction needs

The baseline is strong on political and ethical structure and on relational function. For reconstruction utility it lacks the following:

1. **Micro-mechanisms of correction uptake.** MECH-R1, R2 and K1, including the recipient-specific differences.
2. **Kircheis's and Hilda's characteristic errors.** Over-trust in the bond (O032, O039); intuition followed by self-reproach, and the cousin indulgence (O049, O052).
3. **Annerose's represented interiority.** M10-C03 §Ⅱ; M10-C10 §Ⅱ; G01-C06 §Ⅱ.
4. **Ordinary-life evidence with preference categories.** Section 5.
5. **Linguistic shifts by state.** おれ to the dead and under fever; ヒルダ naming that reverts; the register-shift rebuke.

## 9. Receipt

### Role and context

- **Role and code:** independent specialist S01 (Principals A), run LOGH-MACRP-01.
- **Separate context:** I worked in a separate subagent context. Part-way through, my context was compacted (summarized) by the runtime. The source observations gathered before compaction were carried forward in my own working notes, and I re-verified key locators after compaction. I saw no other specialist's findings, no principal diagnosis and nothing in `macrp_sealed/`.

### Files and directories opened

**Packet files:**
- `scratchpad/macrp_work/SPECIALIST_COMMON.md`
- `scratchpad/macrp_work/assignments/S01.md`
- Nothing else in `macrp_work/`.

**Source text (`scratchpad/logh_text/`):**
- A directory listing and the head of `_manifest.json`.
- My regex scripts scanned all chapter files for hits and skipped `*-CAST`. Local windows were read from:
  - G05: SILVER, GOLDEN, MORNING, DISHONOR.
  - G03: C01, C02, C05, C06, C07, C08, plus the first-line titles of all G03 files.
  - G01: C01, C02, C03, C05, C06, C07, C09, plus the first-line titles of all G01 files.
  - M01: C01, C02, C03, C06, C10.
  - M02: C02, C06, C08, C09.
  - M03: C04, C09.
  - M04: C01, C02.
  - M05: C05, C06, C08, C09, C10.
  - M06: C01, C04, C05.
  - M07: C06, C07, C09.
  - M08: C01, C05, C07.
  - M09: C02, C04, C06, C07, C09.
  - M10: C01, C03, C04, C06, C10.
- **Not used:** G02, G04, G05-DAGON (search hits only), G05-INTERVIEW, CAST files, M01-PRO and M06-PRO.

**Concordance (`scratchpad/concordance/`):**
- The head lines of `pronouns.tsv` and `address.tsv`, plus their rows for my subjects.
- Used for retrieval only. Nothing in this file cites it.

**Other:**
- A runtime tool-results file holding the overflow of one of my own source reads (M09-C02).

**Baseline (`scratchpad/macrp_packets/baseline/`):**
- Directory listing.
- 02: lines 1–260 and 286–858, plus a heading grep.
- 04: §III, §IV, §XI.1–2, §XII, §XIV.1–2, plus a heading grep.
- 05: §IV, §V, §XIV.1, §XVI.2, plus a heading grep.
- 13: §II.A, §V, §VI, §IX, §X.1, §X.4, plus a heading grep.
- All baseline reading came **after** sections 1–7 were written; see the §8 header.

**Findings folder:**
- Directory listings of `scratchpad/macrp_findings/`. They showed other folder and file names (`_tmp_S06`, `_tmp_S07`, `_tmp_S10`; and, in a final listing after I deleted my temp folder, `F-S02`…`F-S13`, `_tmp_S02`, `_tmp_S11`, `_tmp_S12`). I opened none of them.
- My own `_tmp_S01/` helper scripts.
- This output file.

### Helper scripts

- My helper scripts (`s.py`, `r.py`, `c.py`, `secs.py`) were in `scratchpad/macrp_findings/_tmp_S01/`.
- **That folder was deleted before finishing.**
- All Python ran with `python -I`.

### Prior knowledge

- I recognized the work (Legend of the Galactic Heroes) and know its general plot from prior knowledge. That familiarity guided which queries I ran (for example, knowing that Westerland, the pendant and the Vermilion crisis exist).
- No claim in this file rests on that knowledge. Every observation is anchored to an inspected window, and the chronology was established from in-text dates and ages.
- No adaptation, wiki or translation material was used.

### Auto-loaded instructions

- The runtime showed the workspace-level `AGENTS.md` (outside this repository), which routes audiovisual-tooling work to another folder.
- It is not relevant to this task and did not influence the work.

### Model and reasoning settings

- The system prompt identifies the model as "Opus 5.5" (claude-opus-5-5).
- Reasoning-effort settings are not exposed.

### Quotation discipline

- Japanese anchors are each 25 characters or fewer and are used sparingly.
- No generated dialogue.
- analyst_exposure is POST_REVEAL throughout.
