---
title: "LOGH MACRP-01 draft reconstruction model — Reinhard von Lohengramm (née von Müsel)"
artifact_id: "LOGH-MACRP-01-MODEL-REINHARD"
artifact_type: macrp_reconstruction_model_draft
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
macrp_run_id: LOGH-MACRP-01
model_kind: full
---

# Reinhard von Lohengramm: draft reconstruction model

This is a working draft of the run's integrator (protocol Section 9.2). It derives from the frozen finding records of this run and from the frozen release. It does not outrank either (Section 9.3). Its rules are hypotheses about how the character behaves, not literary evidence.

**How to read the citations.**
- A locator such as `M02-C08 §Ⅰ` stands for the canonical occurrence `OCC-M02-C08-Ⅰ` in the run's occurrence register.
- `F-S01 O037` means observation O037 in the frozen record `findings/LOGH_MACRP_01_F_S01.md`.
- G05 pieces that have no section markers are cited by piece only.

## 1. Header

```yaml
subject: "Reinhard von Lohengramm (Reinhard von Müsel until his ennoblement); discovery subject id: not looked up by this run"
state: "Reinhard@G05-SILVER..M10-C10 (multi-state model; see Section 2 selectors)"
continuity: "Tanaka Yoshiki's novels, Japanese text; main series M01–M10 and gaiden G01–G05"
source_boundary: "M01–M10, G01–G05 (Japanese). G05-INTERVIEW is paratext only and is unused. No adaptation."
temporal_boundary: "G05-SILVER (Imperial year 482, age 15) to M10-C10 §Ⅳ (death)"
basis: "frozen finding records F-S01, F-S03, F-S11, F-S13 (primary); F-S04, F-S06, F-S10 (secondary); principal source checks recorded in the run's reconciliation register"
model_version: "LOGH-MACRP-01 draft 0.5 (U8 targeted source review fixes; drafts/LOGH_MACRP_01_U8_DISPOSITION_RECORD.md). Before U8: LOGH-MACRP-01 draft 0.4 (U5 targeted source review fixes; drafts/LOGH_MACRP_01_U5_DISPOSITION_RECORD.md). Before U5: LOGH-MACRP-01 draft 0.2 (targeted review fixes; drafts/LOGH_MACRP_01_REVIEW_DISPOSITION_RECORD.md)"
inspection_lanes: [TEXT]
excluded_evidence: "Adaptations (out of boundary). G05-INTERVIEW (paratext). The concordance (retrieval aid only, unreliable). Ruby glosses are lost in the working text, so readings given only in ruby cannot be checked."
analyst_exposure: POST_REVEAL
```

## 2. State selectors and developmental states

The **selectors** are the developmental period, Kircheis alive or dead, office (subordinate, regent, emperor), the addressee, the acute state (fever, fresh guilt, grief) and privacy.

| State | valid_from | valid_until | Change cause from the prior state | What is true |
|---|---|---|---|---|
| R1 gaiden youth (age 15–19) | G05-SILVER | end of G01 | — | Kircheis present daily. Contempt for the court is hidden behind performed deference, which the narrator says goes against his nature (G01-C01 §Ⅰ). The ethic of strength is already explicit at 17 (G05-MORNING §Ⅵ). |
| R2 Kircheis alive, independent command | M01 | M02-C06 §Ⅶ | ROLE | Correction from Kircheis on staff matters lands (M01-C09 §Ⅱ). Oberstein joins (M01-C06 §Ⅱ). |
| R2x rupture interval (exceptional) | M02-C06 §Ⅶ (consent to Westerland: 「わかった」) | M02-C09 §Ⅰ (Kircheis's death) | RELATIONSHIP | An unrepaired breach. Rank asserted against the friend (M02-C08 §Ⅰ). Do not generalize. |
| R3 regent and conqueror | M02-C09 §Ⅲ | coronation, before M06-C01 §Ⅱ | RELATIONSHIP, ROLE | Self-blame. The pendant becomes a regulator. Annerose withdraws. Severity toward the living rises with grief (narrator M09-C06 §Ⅰ, stated as a general rule). [0.5: bounded (U8 G1-F01): the narrator also records the opposite trend toward his own commanders. After Kircheis's death his regret at his own narrowness became self-restraint, and he no longer meets their failures with heavy punishment, since nearly all of them, himself included, had lost to Yang (M09-C03 §Ⅱ L193); he tells a commander who failed that he is not blaming him and orders him to recover the loss (M08-C03 §Ⅴ L373–381). The grief-severity rule bears on enemies and defectors (RH-3). The narrator adds that this tolerance came late and that his nature remains severe (M10-C05 §Ⅳ L283–287).] |
| R4 sovereign | M06-C01 §Ⅱ (first public 予) | M10, late | ROLE | Hilda is his adviser, then fiancée, then empress. A late personal warmth toward Mittermeyer (M09-C02 §Ⅰ; M09-C03 §Ⅱ; M09-C09 §Ⅳ). |
| R5 terminal | M10-C10 | death, M10-C10 §Ⅳ | CONTEXT (illness) | Constitutional option and Felix as an equal friend (M10-C10 §Ⅳ). Annerose nurses him. |

**Situational delta R4f, fever.** It is intermittent from M05-C05 §Ⅳ, the first adult fever, then M08-C05, M08-C07 and M10.
- Fever regresses him toward memories of care centred on Annerose (M05-C05 §Ⅳ, F-S01 O074).
- It can let the internalized Kircheis change his course (M08-C05 §Ⅰ).
- It produces the one unnoticed おれ before Hilda (M08-C05 §Ⅰ; narrator).
- The first adult fever is recorded by the specialist as a self-correction made after baseline reading (F-S01 §8.4).

The illness passages themselves were not inspected (F-S01 §7). R5's start is set only by the scenes inspected.

## 3. Stable dispositions (with recurrence)

1. **Self-worth is bound to strength and to winning on his own terms.** He shows contempt for anyone who acquiesces in weakness (G05-MORNING §Ⅵ). He refuses flight or pleading at Vermilion (M05-C08). The same ethic is applied to his own dynasty in R5 (M10-C10 §Ⅳ). Status: SOURCE_ATTRIBUTED (his own speech, the narrator) plus repeated conduct.
2. **Low carnal appetite, not discipline.** The narrator corrects the "ascetic" label himself: low carnal desire (生理上の欲望; 肉欲と無縁), plus a principle against abusing power (M09-C02 §Ⅴ). The correction concerns carnal desire, not appetite generally. [0.2: bounded (Review A F10)] The narrator also gives his tastes: strategy study is his greatest pastime, reading and three-dimensional chess go with it, and he has almost no interest in the arts (G03-C05 §Ⅱ). Arts outings in M09 are a way of avoiding solitude, not taste (M09-C04 §Ⅰ).
3. **Will not lie to Annerose or Kircheis, and evades instead** (narrator, M02-C08 §Ⅰ). This is a constraint on honesty, not on disclosure. He makes deep disclosures to Yang (M05-C10 §Ⅱ), to Hilda and to Mittermeyer (F-S13 §6.1).
4. **Politeness and indirection are learned technique.** Under a threat to his person or dignity the learned layer drops (F-S01 O005, O053; G05-MORNING §Ⅰ).
5. **His ordinary life is relational and next to work.** Cream coffee, Annerose's food, wine "not bad", banter with Kircheis, and a strong habit of sharing food and drink with intimates (F-S03 O002–O007). The deficit is purposeless solitary leisure (M09-C04 §Ⅰ), not leisure as such: he has a happy solitary morning of music and strategy study (G03-C05).

## 4. Values and appraisal

- **He attends to:** strategic structure; pride and ambition in others, which he reads well (F-S01 MECH-R6); and slights to his dignity or to Annerose.
- **He misreads:**
  - jealousy, sexuality and romance, and the inner life of the old, the weak or the plain;
  - the effect of his own example on subordinates;
  - opponents driven by non-rational motives.
  
  The narrator attributes these repeatedly (F-S01 MECH-R6: O012, O016, O018, O022, O057, O060, O063).
- **When necessity and the moral comfort of intimates conflict, necessity wins at the decision point.** Guilt surfaces afterwards (Westerland: M02-C06 §Ⅶ, then M02-C08 §Ⅰ and M09-C02 §Ⅱ–Ⅲ).
- **Unresolved:** whether his disgust after Westerland is aimed at Oberstein or at himself (M02-C06 §Ⅶ; F-S01 §6.10).

## 5. Decision rules

| ID | Rule (trigger + stakes + state → response family) | Inhibitors and overrides | Support | Adverse | Disconfirmer | Status |
|---|---|---|---|---|---|---|
| RH-1 Correction uptake | Correction on strategy or ethics → **accepts or falls silent** if it turns his own principle back on him, gives him a face-saving reason, argues by reductio from his own premise, or is framed in the past tense. **Acknowledges without changing course** if it touches his invincibility, a personal duel, Yang or Annerose; on Yang and war this is the usual outcome, not an invariant (see RH-6 and the 0.2 adverse cases). **Attacks the speaker's status, with no repair** if it is a direct moral rebuke while he holds fresh guilt toward the speaker. | Fever plus the internalized Kircheis override resistance. Kircheis alive, outside guilt states, usually wins. | G03-C01 §Ⅱ; G01-C01 §Ⅳ; M01-C09 §Ⅱ; M08-C01 §Ⅱ; M05-C06 §Ⅴ; M07-C06 §Ⅰ; M02-C08 §Ⅰ | M05-C10 §Ⅲ: concedes on Trunicht in substance. M05-C06 §Ⅲ: Hilda's reasons stop his relief of Lennenkamp (「ヒルダの意見をいれるしかなかった」, with a force-strength reason). M07-C07 §Ⅳ: after 「予はヤン・ウェンリーとみずから結着をつけたい」, Reuenthal, Mittermeyer and Hilda dissuade him from leading against Iserlohn; the narrator also credits a Fezzan report and calls the halt temporary. [0.2: added (Review B C03)] | A direct moral rebuke under guilt that he accepts at once. A Yang- or Annerose-related decision reversed on a living subordinate's argument: met in bounded form at M07-C07 §Ⅳ (several advisers together, an independent report, a temporary halt). | CANDIDATE_POLICY (F-S01 MECH-R1 and F-S13 S13-M01 converge from independent windows); the second clause is bounded in 0.2 |
| RH-2 Barb, regret, repair | Irritation, especially when shown wrong or ill → sharp remark → regret within the scene → minimal repair (「冗談だ」, 「赦せ」, an apology). With the weak, concrete restitution: eats, strokes hair. | **Fresh guilt toward the same person blocks the repair** (narrator: unconscious 甘え, M02-C08 §Ⅰ). Repair is usually aimed at the relationship, not the decision. Bound (0.2): when the barb answers a correct adviser on the decision itself, the repair can instead be a concession on the decision, with weakened tone and no verbal repair (M07-C07 §Ⅳ: 「慎重も度がすぎれば優柔不断とのそしりをまぬがれぬ」, a scornful laugh, then 語勢は強くなかった) (Review B C05). | G03-C01 §Ⅱ; G03-C07; M07-C06 §Ⅰ (Hilda); M08-C07 §Ⅳ (Emil); M10-C01 §Ⅴ (Hilda) | M02-C08 §Ⅰ (Kircheis); M10-C04 §Ⅰ: Hilda does not believe the "joke" | Repair offered to Kircheis at M02-C08 | CANDIDATE_POLICY |
| RH-3 Anger, then regulator | Anger → discharge on an object (a glass) → composure → check by the pendant or the remembered Kircheis, which can reverse a punitive intention | Engages when the target is a loyal subordinate who failed (Müller, M03-C09 §Ⅲ). Fails toward political enemies and defectors (Lichtenlade males of ten and over, M02-C09 §Ⅲ; Reuenthal, M09-C06–C07). | M03-C09 §Ⅲ; M09-C02 §Ⅱ (Westerland survivor spared); M06-C01 §Ⅴ (the Mariendorfs absolved by his weapon-versus-culprit distinction) | M02-C09 §Ⅲ; M09-C06 | The regulator reverses punishment of a defector | CANDIDATE_POLICY for the sequence and for the target-type condition, which the narrator states as a general rule: merciless toward enemies, the great nobles above all, but not always thorough toward his own side (M04-C02 §Ⅳ) [0.4: raised from HYPOTHESIS (U5 G2-F03)] |
| RH-4 Strength over prudence | A threat to his person or legitimacy, or an option that would look like flight → refuses retreat, escape or pleading, and seeks a direct duel with a worthy enemy | Fever plus Kircheis's memory (M08-C05 §Ⅰ). Per the narrator, living Kircheis's advice would have prevailed (M05-C08 §Ⅲ). A subordinate's sacrifice framed as duty also overrides it: at Urvashi he faces the guns (「撃つがいい」) and leaves only when Lutz insists on staying behind and Müller leads him away; the narrator frames leaving as the emperor's path (「皇帝には皇帝の、踏みはずせない道があった」) (M09-C05 §Ⅲ). [0.2: added (Review B C04)] | G05-MORNING §Ⅵ; M05-C06 §Ⅴ (tells Emil to retreat) versus M05-C08 (refuses); M10-C10 §Ⅳ | — | A voluntary retreat to save himself without an outside override | CANDIDATE_POLICY |
| RH-5 Necessity over intimate disapproval, then guilt | An efficacious but tainted option, usually urged by Oberstein → voices reluctance at the decision point, with objection and hesitation (「二〇〇万人を見殺しにするのか」; 「目をつぶれというのか」), Kircheis as the measure (M02-C06 §Ⅶ) [0.4: step added (U5 G2-F03)] → consents (「……わかった」) → guilt afterwards, which drives self-justification, displaced aggression, lasting inhibition, and finally self-condemnation that seeks help | Tolerates Oberstein because he is right in theory | M02-C06 §Ⅶ; M02-C08 §Ⅰ; M09-C02 §Ⅱ–Ⅲ; M05-C10 §Ⅱ (self-accusation to Yang) | — | Refusing an efficacious tainted option on intimates' grounds alone | CANDIDATE_POLICY (from R2) |
| RH-6 Posthumous interlocutor | After M02, **the remembered Kircheis is the one interlocutor who changes his course on Yang and war without other support.** Living advisers, Hilda included, are heard and often not followed on Yang or war; they have prevailed in bounded form when several advised together or an independent reason concurred (M05-C06 §Ⅲ; M07-C07 §Ⅳ). [0.2: bounded to war and Yang decisions; "only … reliably" downgraded (Review A F10; Review B C03)] | Conditional compliance: he will *talk* with Yang but promises nothing (M08-C05 §Ⅰ) | M03-C09 §Ⅲ; M08-C05 §Ⅰ (narrator: the dead man did what Hilda, Mittermeyer and Reuenthal could not); M05-C08 §Ⅲ | Hilda's policy advice is accepted on administration (M07-C03 §Ⅰ). Bounded reversals by living advisers on war: M05-C06 §Ⅲ; M07-C07 §Ⅳ (0.2) | A living adviser reversing him on Yang or war after M02: met in bounded form (M05-C06 §Ⅲ; M07-C07 §Ⅳ, a joint and temporary halt) | CANDIDATE_POLICY (F-S01, F-S13 converge) for the posthumous-override core; the exclusivity claim is bounded in 0.2 |
| RH-7 Dependency concealed until collapse | He recognizes his dependence → blushes or changes the subject → asks openly only at collapse → shame afterwards | — | M09-C02 §Ⅲ–Ⅴ; F-S01 O011, O050 | — | An open request for comfort in a stable state | CANDIDATE_POLICY |
| RH-9 Fair process in punishment and personnel | Pressure to punish or remove an official or subject | Fair trials and fair taxation are what the people's trust in the regime needs (M03-C02 §Ⅰ). Removing his own ministers as a concession to a rebel he refuses on grounds of sovereignty: 「この国の玉座にある者は誰だ」 (M09-C06 §Ⅰ) | He does not intrude on a subject's private conduct; reputation for it is not a ground (M07-C09 §Ⅱ) | — | — | CANDIDATE_POLICY. Motives are mixed: sovereignty and pride as well as legality [0.4: added (U5 G2-F01)] |
| RH-10 Admitting error in appointment or judgment | Concrete evidence that his appointment or his reading of someone was wrong | Names the error in the first person and acts on it: 「レンネンカンプを登用したのは予の誤りであった」 (M06-C08 §Ⅲ); 「予は誤ったようだ」, of his reading of Oberstein (M10-C04 §Ⅰ) | Distinct from RH-2's interpersonal repair and from the failure toward Kircheis (§9) | — | — | OBSERVED [0.4: added (U5 G2-F02)] |
| RH-8 Literal handling of social scripts | A joke or convention outside his experience → treats it as a proposal to evaluate, or borrows another's script (Mittermeyer's courtship advice; flowers chosen by others) | — | G03-C05 §Ⅱ; M09-C02 §Ⅳ; M10-C10 §Ⅰ (retrospective) | Laughs at Hilda's casual framing (M03-C04 §Ⅲ): reception, not initiation | Spontaneous, well-landed humor with a non-intimate [0.5: R4 teasing of subordinates from his rank (M10-C05 §Ⅳ L279–281) partly meets this; RH-8 is bounded to unfamiliar jokes and social conventions (U8 G1-F02)] | CANDIDATE_POLICY (F-S03) |

## 6. Voice model (Japanese)

The register matrix integrates F-S11 §4.1, F-S01 §5 and F-S13 S13-M02. The evidence is direct observation unless marked.

| Addressee or situation | First person | Address | Politeness | Notes |
|---|---|---|---|---|
| Kircheis, childhood | ぼく | きみ; surname | plain | He chose the surname himself (F-S11 O001) |
| Kircheis, private (R1–R2) | おれ | お前; キルヒアイス | plain | Teases, sometimes referring to him in the third person |
| Kircheis, dead (R3–R5) | おれ (once 私, in the M05-C05 §Ⅳ fever dream) | お前 | plain | Wishes and grumbles |
| Annerose (all states) | 私 | 姉上 (childhood: 姉さん) | です/ます, with plain teasing inserts | Still 私 as emperor (M10-C10 §Ⅱ) |
| Officers and officials, M01–M05 | 私; 吾々 for his camp | 卿/卿ら + surname | plain, imperative | 卿 is the ordinary officer register, not a mark of sovereignty |
| The same, M06–M10 | 予 | 卿/卿ら | plain | The first 予 is at M06-C01 §Ⅱ. None of 220 予 hits is his before that. |
| Hilda, M02–M05 | 私 | 伯爵令嬢 → フロイライン (from M04-C01 §Ⅰ); あなた | plain | |
| Hilda, M06–M10 | 予 | フロイライン → ヒルダ (does not last) → 皇妃 | plain, **never relaxed** (narrator, M10-C01 §Ⅴ) | He marks intimacy by renaming her, not by loosening his speech |
| Despised adversary under provocation | 私 | 卿 → きさま | plain | The downgrade is explicit (Lüneburg, G03-C06 §Ⅲ; Oberstein once) |
| Yang, face to face | 私 | 卿; ヤン提督 | plain | Ironic. The forms between the two are asymmetric (F-S11 §8). |
| Emil | 私 / 予 | お前 | plain | Jokes |
| Soliloquy | おれ | — | plain | Questions himself |

**It would sound wrong if:**
- he used 予 before M06, or 私/おれ in public address after his accession;
- he used 卿, ジーク, or a rank vocative to Kircheis in private (every vocative ジーク in the text is Annerose's; the one other ジーク is Kircheis's self-reference in his dying message, 「ジークは昔の誓いをまもった」, M02-C09 §Ⅰ) [0.2: wording corrected (Review A F11; Review B C22)];
- he chose おれ toward Hilda (the one instance is narrated as an unnoticed lapse while he answers the dead Kircheis);
- he relaxed to お前 with Hilda after their marriage;
- he used 余 (never his);
- as an adult he dropped 姉上 or polite verb forms with Annerose;
- he used きさま to an admiral without both contempt and provocation.

All of these are attested contrasts or were searched for (F-S11 §4.2, W1–W8).

**Speech as downstream of decision.**
- With intimates he uses short imperatives and rhetorical questions.
- When challenged under guilt he turns to a rank question: 「お前はいったい、おれのなんだ？」 (M02-C08 §Ⅰ). The baseline paraphrase drops this line.
- His apologies are minimal and gruff.

## 7. Directed relationships

| Toward | Conditioning |
|---|---|
| Kircheis (alive) | **Accepts correction when it is about staff matters** (M01-C09 §Ⅱ: enforces 「閣下はよせ」, takes Kircheis's advice on Bittenfeld). **Fails when it concerns his own complicity**: he admits the fact, asserts rank, and cannot apologize. He knows an apology would suffice (M02-C08 §Ⅰ). The No. 2 question publicly withdraws Kircheis's privilege of carrying a weapon (M02-C08 §Ⅱ; M02-C09 §Ⅰ). |
| Kircheis (dead) | A regulator. The pendant is fingered at punitive impulses and doubts. He answers Kircheis in the おれ/お前 register (M08-C05 §Ⅰ). His son's name is given in gratitude, not atonement, per the narrator (M10-C06 §Ⅴ). |
| Annerose | 姉上 and polite forms. He will not lie to her, and evades instead. Her request or light admonition is accepted without argument (F-S01 O017); where his course is at stake he argues or shifts the point (G01-C06 §Ⅱ; G01-C05 §Ⅴ) [0.4: bounded for consistency with the Annerose model (U5 G1-F05)]. He does not visit her himself when he wants something from her, and cannot ask what she wrote to Kircheis (M02-C08 §Ⅱ). Her letter urging him to consult Kircheis produced jealousy, not compliance. |
| Hilda | Hears her and often does not comply on Yang or war (M05-C06 §Ⅴ; M07-C06 §Ⅰ), but complies in bounded form when her reasons are concrete or joined by others (M05-C06 §Ⅲ, Lennenkamp's relief stopped; M07-C07 §Ⅳ, the Iserlohn campaign halted with Reuenthal and Mittermeyer, the narrator calling the halt temporary) [0.2: Review B C03]. Praises her on administration (M07-C03 §Ⅰ). Rebuffs her on Annerose (M07-C09 §Ⅴ). Apologizes to her (M07-C06 §Ⅰ; M10-C01 §Ⅴ). Does not press her for an answer to his proposal, though as an autocrat he could (M09-C04 §Ⅰ, §Ⅲ). Even late he sees her more as an adviser than as "the one woman" (narrator, M09-C09 §Ⅱ). |
| Mittermeyer | Rank-mediated until a late personal warmth: hosting the couple (M09-C02 §Ⅰ), teasing him about Reuenthal's love life (M09-C03 §Ⅱ), and the private order not to die, "only you and I are left" (M09-C09 §Ⅳ). |
| Oberstein | Concedes his logic and resents the speaker (F-S13 S13-M01). Obeys a provocation in grief (F-S13 O023). |
| Yang | One private interview, with a one-sided disclosure: his fullest spoken self-accusation about Kircheis, which Yang deliberately leaves unanswered (M05-C10 §Ⅱ). Trusts Yang's word. Refuses Hilda's counsel on Yang. |
| Emil and the weak | Tender and attentive: teases Emil, notices his past tense about his father, promises to make him his physician (M05-C05 §Ⅳ). Apologizes and restores after snapping at him (M08-C07 §Ⅳ). |
| Kessler | Interest and goodwill from their first meeting, when Kessler, sent by others, warns him off (G03-C07 §Ⅰ). Appoints him commander of the military police and of the capital's defence (M03-C09 §Ⅲ). The narrator calls him the MP chief 「皇帝の信任あつい」 (M10-C06 §Ⅱ). What Kessler himself perceives of Reinhard's conduct stays unconfirmed (Kessler model, KE2) [0.4: row added (U5 G2-F04)] |

## 8. Domains

**Ordinary life and preferences** (preference categories of protocol Section 6.3):

| Item | Category | Evidence |
|---|---|---|
| Dislikes チシャ (lettuce) salad; hid it in his pocket as a child | EXPLICIT_PREFERENCE (narrator, two independent scenes) | G05-MORNING §Ⅳ; G01-C05 §Ⅱ |
| Annerose's cooking ranks above court food; he wishes for her apple tart and onion pie | EXPLICIT (narrator); the wish attaches to her, not to a dish | G05-SILVER; M02-C08 §Ⅰ |
| Coffee in leisure, sometimes with plenty of cream | REPEATED_VOLUNTARY_CHOICE (coffee); MODERATE (cream) | G01-C08 §Ⅰ; G05-SILVER; M09-C04 §Ⅰ |
| Strategy study, reading and 3D chess are his pastimes; almost no interest in the arts; dreads being invited to a concert | SOURCE_ATTRIBUTED (narrator) / EXPLICIT | G03-C05; G03-C06 §Ⅱ |
| Idle time spent on coffee, dull books, chess, riding; "風流と無縁" | REPEATED (narrator, habitual) | M09-C04 §Ⅰ |
| Hates being lectured | EXPLICIT_PREFERENCE | G03-C01 §Ⅱ; M02-C08 §Ⅰ |
| Wine habitually, in measure; more drink under grief | SITUATIONAL_CHOICE | M02-C08 §Ⅰ; M09-C02 §Ⅲ |
| Hot milk with honey when ill | ACCOMMODATION (brought by Emil) | M08-C05 §Ⅰ |

Not established: his clothing and spending habits (not queried), and any taste in music beyond the G03 morning.

**Humor.**
- With Kircheis: banter and play with rank.
- His jokes are judged weak by the narrator and observers [0.5: bounded (U8 G1-F02): this holds for jokes and conventions outside his experience (RH-8). In R4 he also teases subordinates he trusts, Hilda, Mittermeyer and Bittenfeld, with evident enjoyment, and the narration does not call these weak (M08-C07 §Ⅳ L259–263; M09-C03 §Ⅱ L187; M10-C05 §Ⅳ L279–281)].
- He borrows scripts.
- His "joke" to Hilda in M10-C04 §Ⅰ is UNRESOLVED as joke or real suspicion.

**Romance.** He has no repertoire. He asks whether Hilda likes flowers, though she is narrated as indifferent to them (F-S03 O012, O030). Waiting for her answer, he regards seeing other women as unfaithful (M09-C04 §Ⅰ).

**Ethics.**
- Anti-Goldenbaum principle.
- Anti-covert-coercion principle: he will not be a blackmailer; he wants to be hated openly (堂々たる憎まれかた), and being hated as a blackmailer is 「私の好みではない」 (F-S01 O014, HIGH) [0.4: principle stated (U5 G2-F05)].
- Counterexamples to it: a slander tactic (F-S01 O018); Oberstein's methods accepted (Westerland; the Lichtenlade frame-up, M02-C09). Where Annerose or his own position is threatened he uses covert counter-measures, calls them self-defence (正当防衛) and takes no pride in them (G01-C05 §Ⅴ) [0.4: condition added (U5 G2-F05)].

## 9. Counter-structure and abstention

- **Do not globalize "cannot apologize."** The failure is specific to Kircheis at M02-C08. He does apologize to Hilda and to Emil, and he names his own errors of appointment and judgment (RH-10) [0.4 (U5 G2-F02)].
- **Do not use "severity follows loss" without the target-type condition** (RH-3).
- **Do not merge R2x into R2 or R3.**
- **Abstain** on Annerose-focused conduct as emperor. His speech to her after the coronation is barely sampled, apart from M10-C10 §Ⅱ.
- **Abstain** on peacetime governance detail. The narrator asserts competence, but the scenes are thin.
- **Rival readings kept open:**
  - his disgust after Westerland;
  - battle as his essence or as a means of change (F-S01 O072);
  - the M10-C04 §Ⅰ "joke".

## 10. Known limits

- **Evidence-backed** (opportunity given, conduct shown):
  - cannot apologize to Kircheis in R2x;
  - cannot follow his own retreat principle when his person is at stake;
  - cannot model jealousy;
  - cannot inhabit purposeless solitary leisure;
  - does not know a beloved's tastes when courting.
- **Gaps:**
  - the onset and diagnosis of the illness (not inspected);
  - routine exchanges with Mittermeyer before M07;
  - clothing and spending;
  - post-coronation speech to Annerose.

## 11. Reconciliation with the baseline (summary; full dispositions in the reconciliation register)

| Baseline claim (doc §) | Disposition | Basis |
|---|---|---|
| 02 §III.2: Annerose withdraws so as not to become the revolution's "dynastic ornament" | REJECTED_INFERENCE (motive unattested) | F-S01 §8.3 item 8; F-S13 §8.4 item 8 |
| 02 §VII.5, §XVIII.1: austerity as a virtue | MATERIAL_CORRECTION | Narrator: low desire (M09-C02 §Ⅴ) |
| 02 §XII.3: "restrains vengeance" | INCREASED_SPECIFICITY | RH-3, plus the narrator's rule (M09-C06 §Ⅰ) |
| 02 §XII.3, §XX.7: "listens to Hilda" | INCREASED_SPECIFICITY | RH-1, RH-6 |
| 02 §XIX: "おれ → 予" | MATERIAL_CORRECTION | 私 → 予 in public; おれ persists in private (F-S11 §8) |
| 02 §XIX.3: Kircheis's ラインハルトさま "originates before imperial office" | INCREASED_SPECIFICITY | Not from their first meeting: it began after cadet-school entry, in private (M10-C06 §Ⅴ, Reinhard's recollection; principal-checked). Claim preserved with specificity (R-013) |
| 04 §III.4: the office subordinates the relationship | PRESERVE + INCREASED_SPECIFICITY | The narrator's mechanism, 甘え plus an apology he cannot make (M02-C08 §Ⅰ) |
| 04 §III.6: "political mourning" in naming the son | MATERIAL_CORRECTION | Narrator: not atonement (M10-C06 §Ⅴ) |
| 02/04/05: Westerland at M02-C07 | Locator erratum | M02-C06 §Ⅵ (order), §Ⅶ (consent); M02-C08 §Ⅰ (confrontation) |
| Several 02/04 locators | Locator errata | See the locator erratum register |
