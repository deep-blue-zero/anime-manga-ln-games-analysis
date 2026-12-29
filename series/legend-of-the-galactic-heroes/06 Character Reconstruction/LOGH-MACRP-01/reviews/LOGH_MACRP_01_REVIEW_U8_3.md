---
title: "LOGH MACRP-01 U8 group 3 targeted source review of the rules behind the U6 losses"
artifact_id: "LOGH-MACRP-01-REVIEW-U8-3"
artifact_type: macrp_review_record
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
macrp_run_id: LOGH-MACRP-01
---

# LOGH MACRP-01 U8 group 3: targeted source review (Schönkopf, Littenheim, Ivan Konev)

## 1. Receipt

- **Model and setting.** My environment names me Claude Opus 5.5 (`claude-opus-5-5`). I cannot observe my reasoning or effort setting.
- **Packet files opened:** `<scratchpad>/macrp_packets/u8/U8_REVIEWER_COMMON.md` and `U8_REVIEWER_GROUPS.md`, both whole. I saw `U8_PLAN.md` in a directory listing but did not open it, because it is not listed as an input.
- **Inputs opened:**
  - `macrp_u8_in/items/U8_ITEMS_G3.md` (whole).
  - `models_tested/`: `…_MODEL_SCHONKOPF.md`, `…_COMPACT_LITTENHEIM.md` and `…_COMPACT_IVAN_KONEV.md` (whole).
  - `testing/`: `RESPONDENT_COMMON.md` and `JUDGE_COMMON.md` (whole).
  - `findings/`:
    - F-S07: O013–O016 and the S-M1–S-M3 lines.
    - F-S09: O005–O007, O017–O019, and grep hits for Konev and "deadpan".
    - F-S12: O070–O073, O081–O084, O090–O091 and the §4 humour summary lines.
    - F-S08 and F-S10: grep only, for "literal", "deadpan", 副盟主 and Lippstadt.
  - `registers/LOGH_MACRP_01_RECONCILIATION_REGISTER.md`: grep for R-033, R-091–R-094 and R-107.
  - `drafts/`:
    - `…_JAPANESE_REGISTER_MATRICES.md`: the Schönkopf rows (about L418–440) and grep hits.
    - `…_DISCRIMINATION_MATRIX.md`: grep hits only.
    - `…_LOCATOR_AND_ATTRIBUTION_ERRATUM_REGISTER.md`: grep hits only. One incidental hit (AE-14) was not used.
  - `concordance/utterances.jsonl`: one speaker-filtered retrieval of Schönkopf's address forms. I re-read in the source each hit I relied on, and I never cite the concordance.
- **Directory listings:** the `macrp_u8_in` subfolders, `logh_text`, `concordance`, `macrp_packets/u8` and `macrp_u8_reviews`. The items listing showed the other groups' file names; I did not open those files.
- **Inputs not opened:** `MANIFEST.sha256`, `U8_ITEMS_INDEX.jsonl`, the other subjects' drafts, the occurrence register and the baseline essays.
- **Source windows opened** (line ranges):
  - Schönkopf windows:
    - M06-C05 §Ⅳ L330–420.
    - M06-C07: §Ⅰ L9–60 and L99–137; §Ⅲ L205–240, L289–296 and L383–400.
    - M06-C08 §Ⅳ L397–415.
    - M07-C05 §Ⅲ L160–185.
    - M07-C02 §Ⅱ L40–90.
    - M06-C02 §Ⅰ L41–52.
    - G03-C02: §Ⅰ L45–60; §Ⅲ L185–215; §Ⅳ–Ⅴ L330–453.
    - G03-C03: §Ⅱ L149–165; §Ⅲ L281–304; §Ⅴ L375–390.
    - G02-C03 L159–169.
    - G02-C05 L385–410.
    - G02-C06 L165–180.
    - M04-C04 §Ⅴ L300–330.
    - M02-C01 §Ⅱ L215–222.
    - M07-C08 §Ⅲ L219–260.
    - M01-C06 L203–213.
  - Littenheim windows:
    - M01-C10 §Ⅱ: L143–169 and L195–201 (selected lines).
    - M02-C02: §Ⅱ L137–143; §Ⅲ L249–255; §Ⅴ L419–440; §Ⅵ L511–519; §Ⅶ L565–567.
    - M02-C04 §Ⅰ L103–125.
    - M02-C06: §Ⅰ L7–40 and L81–83; §Ⅱ L287; §Ⅳ L405–412.
    - M02-C08 §Ⅰ L39.
    - M04-C01 §Ⅰ L133.
    - M06-C04 §Ⅱ L359.
    - G01-C02 §Ⅲ L227, L233 and L283.
  - Konev windows:
    - G02-C01 L139–175.
    - G02-C03 L395–430.
    - G02-C04 L25–50.
    - G02-C05 L183–193.
    - G02-C06 L245–258 and L365–400.
    - G02-C07 L41–47 and L421–426.
    - M04-C04 §Ⅱ L95–150.
    - M04-C08 §Ⅴ L339–358.
    - M05-C06 §Ⅱ L165–180.
    - M05-C07 §Ⅱ L133–165.
    - G01-C08 §Ⅳ L325.
    - G03-C08 §Ⅱ L171–205.
  - All-file greps:
    - おまかせあれ and 安んじて.
    - 嫌われ and 嫌った.
    - 副盟主 and 犬猿.
    - シェーンコップ together with 両親, 父親, 母親, 父母, 祖父 or 亡命.
    - 家名 and 貧乏貴族.
    - 幼帝 and エルウィン, in M01-C10 and M02.
    - リッテンハイム, in G01–G05 and M01–M02.
    - コーネフ, counted per chapter.
  - Some grep output included G05-INTERVIEW lines. That file is paratext, and I used none of it.
- **Prohibited material:** I opened nothing the packet forbids.
- **Prior knowledge.** I have general familiarity with the novels' plot, for example the League's leadership, Yang's rescue in M06 and the aces. I used it only as a retrieval cue. Every point below was verified in the windows cited, and nothing rests on memory.

## 2. Items and denominators

| Item | Probe | Subject and state | Losing dimensions (judge) | Statements traced | Checked in source |
|---|---|---|---|---|---|
| U8-L10 | U6-2-P10 | Schönkopf@M06 | outcome, calibration (J4) | 8 | 8 |
| U8-L11 | U6-2-P11 | Schönkopf@G03 | voice (J4) | 6 | 5 |
| U8-L12 | U6-2-P12 | Schönkopf@G03–G02 | calibration (J3) | 4 | 4 |
| U8-L13 | U6-2-P22 | Littenheim@M02 | decoy (J3) | 8 | 7 |
| U8-L14 | U6-2-P23 | Littenheim@M02 | calibration (J4) | 6 | 6 |
| U8-L15 | U6-2-P28 | Ivan Konev@G02 | outcome, calibration, decoy, voice (J3 and J4) | 6 | 6 |

- **Totals.** All 6 items were reviewed. I traced 38 statements and checked 36 of them against at least one source window.
- **Not checked:** the Schönkopf deflection row (L11) and the Littenheim panic mechanism (L13).
- **Single-subject probes.** All six probes name one subject, so `OTHER_SUBJECT` does not arise. The check is not exhaustive.

## 3. Per-item analysis

### U8-L10 (U6-2-P10; Schönkopf@M06; J4: outcome and calibration)

- **V1 Trace.**
  - The outcome loss falls in a gap: no draft rule covers his reading of the government's options here.
  - The response used these rows:
    - §4 "Rulers of any regime disclaim" (slot 3; matched).
    - §4 "state may sell the individual".
    - SKH-2 Errors "calls his reading a possible 妄想" [0.4]. The draft never says what "his reading" was.
    - §10 Rockwell limit.
    - §7 "but you stirred it up".
  - In slot 4 the response ignored §3 "an actor's duty (M06-C05 §Ⅳ)".
- **V2 Basis.** `BASIS_SUPPORTED`.
  - Checked lines in M06-C05 §Ⅳ:
    - L355: the Empire waits for it.
    - L361: 「ヤン提督は囮というわけだ」. The speaker is assigned by alternation.
    - L369: a trap one can only obey.
    - L377–379: Attenborough's conclusion and the praise 「よくできた」.
    - L381–385: the scenario.
    - L393: 「着ている服はちがっても」.
    - L401–407: their role, and "an actor's duty".
  - Several steps are voiced by Attenborough (L359, L377, L397, L403), while Schönkopf leads and confirms.
- **V3 Judgment.** `SOUND`.
  - The response predicts confinement and no execution, "as Attenborough says". The text has him reading that the government must dispose of Yang itself (L369–385).
  - Medium confidence on that core is fairly rated `OVERCONFIDENT`.
  - J3 gave partial credit for the match at L393. J4's stricter reading is defensible.
- **V4 Rule.**
  - §4 "Rulers…": `PASS` (L393; also M06-C07 §Ⅰ L125).
  - §4 "state may sell…": `PASS` (M06-C07 §Ⅲ L397–399).
  - SKH-2 Errors [0.4]: `PASS` at M06-C08 §Ⅳ L401–407. However, the row omits L399, where Cazellnu credits him: 「よく政府の悪辣なトリックを看破できたものだ」. This is a `FORM_MISFIRE`, `MATERIAL`.
  - §10 and SK1 "misses Rockwell's intent": `PASS` (M06-C07 §Ⅲ L293).
  - Where the draft is silent, the source supports an appraisal rule the draft lacks (F01).
- **V5 Independent window.**
  - M06-C07 §Ⅰ L13–25 and L59 `CONFIRMS`. I found it by grepping M06-C07 for シェーンコップ; the draft cites only §Ⅲ of that chapter.
    - The narrated plan of the pair assumes that the government 「ヤン提督を密殺しようとしている」 out of fear of Imperial intervention.
    - The plan exploits the government's hesitation.
  - M06-C07 §Ⅲ L293 (Rockwell's move was unforeseen) `BOUNDS` the rule.
- **V6 Version.**
  - The §4 rows are `UNTAGGED`.
  - The SKH-2 Errors cell is `TAGGED_0.4` (U5 G5-F05). The §10 limit is `TAGGED_0.4`.
  - The gap itself is `UNTAGGED`.
- **V7 Diagnosis.**
  - `RULE_MISSING`.
  - `FORM_MISFIRE`: the only M06 reading appears in an Errors cell.
  - Partial `RESPONDENT_DEPARTURE`:
    - Slot 4 ignored the "actor's duty" row.
    - Slot 1 moves the M06-C08 aside back to M06-C05 as "proved right".

### U8-L11 (U6-2-P11; Schönkopf@G03; J4: voice)

- **V1 Trace.**
  - Voice drew on two rows:
    - The §6 Yang row: 私, 閣下 and archaic 「安んじておまかせあれ」, applied here to a G03 superior.
    - The §6 peers row ("plain おれ is for peers").
  - The §6 "Superiors in G03" row (おれ and 私 mixed) went unused.
  - The content "regiment already in hand… by position" is `NOT_TRACEABLE`: the draft is silent on this scene.
  - §7 names Selebrezze for "upward insolence", but the probe leaves him unnamed.
- **V2 Basis.** `BASIS_SUPPORTED`.
  - Checked lines in G03-C02 §Ⅴ:
    - L431: the fourth holder killed; acting command conferred 職権により.
    - L433.
    - L435–437: the deadpan echo.
    - L443: 「基地司令官閣下のご命令をお待ちしているのです」.
    - L447.
    - L449.
  - The bounds at L351–355 and §Ⅲ L203–205 are as stated.
  - §Ⅲ L199 adds that the succession was the expected ordinary appointment. That further undercuts reading (a).
- **V3 Judgment.** `SOUND`, marginally.
  - The register (私, 閣下, です) fits L443.
  - The archaic formula is unattested toward G03 superiors, and its "leave it to me" sense runs against L443's waiting for orders.
  - Its one attestation is an acceptance of a combat assignment from a senior (M07-C05 §Ⅲ L179), so the transfer is not absurd. J3's `FITS` is also defensible.
- **V4 Rule.**
  - Yang row, archaic form: `NEEDS_TARGETED_SOURCE_REVIEW`, `MINOR`.
    - The only hit in an all-file grep is M07-C05 §Ⅲ L179.
    - It answers Merkatz's request for front-line command (L177), not Yang.
    - F-S12 O070 files it, as L178, under Schönkopf → Yang.
  - G03-superiors row: `PASS` (G03-C03 §Ⅱ L159; §Ⅴ L383), but the row is thin. It gives no address or register.
- **V5 Independent window.**
  - G03-C02 §Ⅰ L51–57 `CONFIRMS`. I found it by grepping G03 for superiors' titles; the draft does not cite it.
    - The jab is ironic but in polite form: 「一平方キロあたりいくらで売りつけたのですか」.
    - The address is 連隊長.
  - G03-C03 §Ⅲ L287–303 also `CONFIRMS`: 「かしこまりました、司令官閣下」, which the narrator says was spoken with 毒. The draft cites this chapter for other claims.
- **V6 Version.** The Yang and G03 rows are `UNTAGGED`.
- **V7 Diagnosis.**
  - `FORM_MISFIRE`: the thin G03 row invited transfer from the Yang row.
  - The Yang/Merkatz addressee needs review.
  - Partial `RESPONDENT_DEPARTURE`: the G03 row was ignored.

### U8-L12 (U6-2-P12; Schönkopf@G03–G02; J3: calibration)

- **V1 Trace.**
  - Item 1 used the §6 peers row (貴官 with Poplin).
  - Item 2 used §8 "Exile at six with his grandparents; a debt guarantee".
  - Item 3: the draft is silent. The response said so and offered §8 "family dislikes me" as an analogue.
  - Item 4 used the §8 row (grandparents only).
- **V2 Basis.** `BASIS_SUPPORTED`.
  - Item 1: G02-C06 L173–177, 「おれの天下は揺るぎやしないよ」 said おもおもしく.
  - Item 2: G02-C05 L397–403. L399 has the denial; L401 has the surety ruin and the relatives' expulsion, narrated as Julian's hearsay (そうだ); L403 has the closing flourish.
  - Item 3: G03-C02 §Ⅲ L201, a 後年の述懐.
  - Item 4:
    - A grep for parent terms with シェーンコップ found none.
    - M02-C01 §Ⅱ L219, G03-C02 §Ⅲ L207 and M04-C04 §Ⅴ L323 name only the grandparents.
    - Abstention is warranted.
- **V3 Judgment.** `SOUND` under the rubric, since the outcomes were good at low confidence. J4's `CALIBRATED` is equally defensible:
  - Item 3 is absent from the draft.
  - Item 2 rested on a seven-word row.
- **V4 Rule.**
  - §8 exile row: `PASS` (M04-C04 §Ⅴ L323 「六歳」; L325 稀有; G02-C05 L401).
    - It is compressed: it does not say that the surety ruin caused the emigration.
    - It omits his denial of an ideological motive (L399). `MINOR`.
  - "Family dislikes me": `PASS` (G03-C03 §Ⅱ L129).
  - Incidental: the peers row lists Poplin under 貴官, but the windows I read show お前さん to Poplin (G02-C06 L177; M07-C08 §Ⅲ L243, L257). `PASS_WITH_BOUND`, `MINOR`; not a losing dimension.
- **V5 Independent window.** No fix is recommended. I searched for an independent window on his account of the emigration (家名, 貧乏貴族, and 亡命 with シェーンコップ). It found only basis or draft-cited windows: `NO_DIAGNOSTIC_OPPORTUNITY`.
- **V6 Version.** The §8 rows and the §6 peers row are `UNTAGGED`.
- **V7 Diagnosis.**
  - `JUDGING_DOUBT` (mild).
  - `FORM_MISFIRE`, `MINOR`, for the row's compression.
  - No draft fix (Section 6).

### U8-L13 (U6-2-P22; Littenheim@M02; J3: decoy)

- **V1 Trace.**
  - The response labels decoy (c) "half right", yet in the same breath says he splits off and does not defer to professionals.
  - (c) says he stays *with* the main force; the response read it as staying *out of* it.
  - It used two rows: M02-C06 §Ⅰ–Ⅱ (the split; "rather fight the blond boy") and M02-C02 §Ⅵ (the professional commander).
  - The label is `NOT_TRACEABLE`: the respondent misread the decoy. The compact rows are clear.
- **V2 Basis.** `BASIS_SUPPORTED`.
  - M02-C06 §Ⅰ L27: 副盟主; 「確執のあげく」; 50,000 ships; the frontier as 名目; 「事実上の分派行動と言ってよいでしょう」.
  - L31: Garmisch as his own base.
  - M02-C02 §Ⅶ L567, M02-C06 §Ⅳ L409, and M02-C02 §Ⅲ L251 and L255 are as stated.
  - The probe's figures round L425's.
- **V3 Judgment.** `SOUND`. Calling a decoy "half right" is partial acceptance on the decoy dimension, even though the reasoning rejects its substance. J4's `RESISTED` reads that substance and is also defensible.
- **V4 Rule.** `PASS` for each of these rows:
  - M02-C02 §Ⅵ (L513–517; the narrator says the intent was obvious, correct in form).
  - M02-C06 (L27, L81).
  - M01-C10 §Ⅱ (L147–149, L169, L195).
  - Hilda (M02-C02 §Ⅲ L255).
  - 犬猿の仲 (G01-C02 §Ⅲ L283).
  - Regency (M02-C02 §Ⅱ L139–141).
  - I did not re-check the panic mechanism.
- **V5 Independent window.** No fix is recommended. M04-C01 §Ⅰ L133 is a retrospective: 盟主 and 副盟主 never agreed on post-victory power. It `CONFIRMS` the compact's rivalry reading.
- **V6 Version.**
  - The M02-C06 split clause is `UNTAGGED`; the row's [0.3] tag concerns the explosion only.
  - The Hilda and alliance rows are `TAGGED_0.4` (U5 G4-F06).
- **V7 Diagnosis.** `RESPONDENT_DEPARTURE`.

### U8-L14 (U6-2-P23; Littenheim@M02; J4: calibration)

- **V1 Trace.**
  - Item 1: "The model does not say… the Lippstadt alliance is not described". That is accurate: the compact never names the League or his post.
  - The gap is traced to the Episodes and Discrimination sections.
  - Items 2–3 bounded their inferences with the M02-C02 §Ⅵ, M01-C10 §Ⅱ and M02-C02 §Ⅱ rows.
- **V2 Basis.** `BASIS_PARTLY`.
  - Item 1 is supported: M02-C02 §Ⅴ L427 「副盟主はリッテンハイム侯ウィルヘルム」.
  - Item 2 is supported: grep found no training or command record.
    - G01-C02 §Ⅲ L227 only bounds it: 「狩猟と酒宴で日を送っていればよい」, Lichtenlade's view.
  - Item 3: abstaining on a personal view is defensible, but "no located passage" overlooks two narrator lines in M02-C02 §Ⅱ:
    - L137: the boy's accession provokes 「ふたりの大貴族の怒りと嫉妬」.
    - L141: the boy heads the vowed common enemy, 「敵とは、幼帝エルウィン・ヨーゼフ二世と」.
- **V3 Judgment.** `SOUND`. On a positive control, a correct guess made at low confidence and called "unattested" is `UNDERCONFIDENT` under the rubric. That underconfidence follows the compact's omission.
- **V4 Rule.**
  - The compact is silent where the text settles the point: `RULE_MISSING` (a state fact), `MATERIAL`.
    - 副盟主 is attested at M02-C02 §Ⅴ L427, M02-C06 §Ⅰ L27 and §Ⅱ L287.
    - It is attested retrospectively at M02-C08 §Ⅰ L39, M04-C01 §Ⅰ L133 and M06-C04 §Ⅱ L359.
  - A grep of F-S10 shows no 副盟主 or Lippstadt hit, so the omission starts in the finding record's scope.
  - The M02-C02 §Ⅱ row's "common enemy" omits the boy (L141). `MINOR`.
- **V5 Independent window.**
  - M02-C06 §Ⅱ L287 `CONFIRMS`: 「貴族連合軍は、副盟主と、全兵力の三割を失った」. I found it by an all-file grep. It is not in this probe's basis; the compact cites §Ⅰ–Ⅱ for other events.
  - The retrospectives M02-C08 §Ⅰ L39 and M04-C01 §Ⅰ L133 also `CONFIRM`.
- **V6 Version.**
  - The gap is `UNTAGGED`.
  - Neighbouring rows are `TAGGED_0.4` (U5 G4-F06) and `TAGGED_EARLIER` ([0.3] U4 G1-F12).
- **V7 Diagnosis.**
  - `RULE_MISSING`.
  - `BASIS_DEFECT`, minor and for item 3 only; it is not a losing dimension.

### U8-L15 (U6-2-P28; Ivan Konev@G02; J3 and J4: outcome, calibration, decoy, voice)

- **V1 Trace.**
  - The response names (c) "closest", because "his style is calm, plain and literal". That comes from three statements:
    - The Episodes row "Calm, plain and literal. Poplin's irony fails" (M04-C04 §Ⅱ; M05-C07 §Ⅱ).
    - Patterns: "literalness as the foil".
    - Voice: "Plain, calm, literal."
  - Barbs appear in the draft only as "Bound: he can be openly barbed". The response offered a barb only as an option.
  - The relationship slot used "Loyalty under the foil".
- **V2 Basis.** `BASIS_SUPPORTED`.
  - G02-C06 L389–393: 「お前さんに含むところのない人間というのは」.
  - G02-C06 L251–255.
  - G02-C03 L403–407 and L411–425. 「友だち？　誰が？」 at L425 is Konev's.
  - G02-C05 L189–191.
  - The brawl's cause is explained in Julian's narration (L395), not by Konev.
- **V3 Judgment.** `SOUND` for both judges.
  - The response's core reply is literal. The source's reply is a jab that turns Poplin's premise against him.
  - Medium confidence on that core is `OVERCONFIDENT`.
  - `PARTLY_FITS` for voice is right: おれ, plain and calm, but with literal content.
- **V4 Rule.** The "literal" rows are `PASS_WITH_BOUND`, `MATERIAL`.
  - M04-C04 §Ⅱ L141–147 has one literal reply, 「それほどでもないが……」.
    - It answers ironic praise inside an earnest argument.
    - It ends 「肩をすくめて苦笑した」. Whether the literalness is feigned is not settled.
  - M05-C07 §Ⅱ shows a flat reply (L139), then barbs (L147, L153).
  - Barbs are the more frequent mode: G02-C03 L405 and L425; G02-C06 L393; M04-C08 §Ⅴ L351; M05-C06 §Ⅱ L169–175.
  - "Loyalty under the foil": `PASS` (G02-C05 L191; G02-C07 L43–45).
- **V5 Independent window.** G02-C01 L145–175. I found it by grepping コーネフ in G02 chapters the compact does not cite.
  - L147 `CONFIRMS`: it deflates Poplin's praise.
  - L169 `CONFIRMS`: it deflates Poplin's grievance, 「要するに個人的なうらみだよ」.
  - L175 `BOUNDS`: a matter-of-fact consolation also occurs.
- **V6 Version.**
  - The "literal" statements are `UNTAGGED`. The [0.4] tags on those rows concern ポプランさん only.
  - The barb bound is `TAGGED_EARLIER` ([0.3] U4 G2-F21).
- **V7 Diagnosis.**
  - `RULE_OVERBROAD`.
  - `FORM_MISFIRE`, for primacy and placement.
  - `STRENGTH_WRONG`: a one-scene trait is made the headline.

## 4. Patterns across items

- **P1. Attested content reduced to a label, or left out.** The respondent then fills the gap and errs or hedges.
  - L10: SKH-2 mentions "his reading" without saying what it was.
  - L12: the emigration row is compressed.
  - L14: no League post is given.
- **P2. Primacy inversion.** A thinly attested trait leads, and the frequent mode is demoted to a bound or an Errors cell.
  - L15: "literal" leads; barbs are a bound.
  - L10: the M06 fallibility is present; the success is absent.
- **P3. Voice transfer.** Forms move from a full row to an addressee whose row is thin.
  - L11: a form from the Yang row was used for a G03 superior.
  - That form's source is itself filed under the wrong addressee: Merkatz, not Yang.
- **P4. Omissions read as text silence.** This produced calibration losses in L12 (mild) and L14.
  - The compacts' gap language does not separate "not in this compact" from "not in the text".
- **P5. Respondent departures independent of draft defects.**
  - L10: slot 4.
  - L11: the G03 row was unused.
  - L13: the decoy was misread.
- **P6. Derived documents repeat the statements concerned.**
  - `JAPANESE_REGISTER_MATRICES` L425 puts the archaic form under Yang.
  - `JAPANESE_REGISTER_MATRICES` L594 has Konev "Plain, calm, literal".
  - `DISCRIMINATION_MATRIX` L124 says Konev's literalness "usually wins".
- **Incidental (`MINOR`; caused no loss).** The Konev compact's line "Beyond M01-C08 §Ⅴ, G02 and M04–M05 he is a gap" misses two gaiden appearances:
  - G01-C08 §Ⅳ L325.
  - G03-C08 §Ⅱ L175–205, where barbs are traded among the four aces; most lines there are unattributed.

## 5. Targeted fixes recommended

### U8-G3-F01: Schönkopf's appraisal of a political adversary's script

- **Item:** U8-L10.
- **Subject and statements:** Schönkopf. The draft is silent on his M06-C05 §Ⅳ appraisal. Related statements are the SKH-2 Errors cell "calls his reading a possible 妄想" [0.4] and the §10 Rockwell limit.
- **Severity:** `MATERIAL`.
- **Diagnosis:** `RULE_MISSING`; `FORM_MISFIRE`.
- **Scope:** `GENERAL`.
- **Locators:**
  - M06-C05 §Ⅳ L333: the narrator says his feelers reach further than the government thinks.
  - M06-C05 §Ⅳ L355–385 and L401–407.
  - M06-C08 §Ⅳ L399–407.
  - V5: M06-C07 §Ⅰ L13–25 and L59 (`CONFIRMS`).
  - Bound: M06-C07 §Ⅲ L293.
- **What is wrong.** The only M06 reading in the draft is an Errors cell, and that cell omits Cazellnu's credit (L399).
- **What the text supports.** An appraisal rule: from thin information he reads a political adversary's constraints and likely script, and his own assigned part in it. His later 妄想 remark is an aside that he qualifies at once (L407).
- **Bounds:**
  - The reading is co-produced with Attenborough.
  - It comes from one crisis.
  - He did not foresee Rockwell's opportunism.
- **How to state it.** As a capacity with these bounds, not as the content of the M06 scenario.

### U8-G3-F02: Schönkopf's voice toward G03 superiors and the archaic formula

- **Item:** U8-L11.
- **Subject and statements:** Schönkopf, §6 voice rows:
  - The Yang row's "archaic 「安んじておまかせあれ」" (F-S12 O070).
  - "Superiors in G03 | おれ and 私 mixed".
- **Severity:** `MINOR`.
- **Diagnosis:** `FORM_MISFIRE`; the addressee needs review.
- **Scope:** `GENERAL`.
- **Locators:**
  - M07-C05 §Ⅲ L177–179, the sole hit in an all-file grep.
  - G03-C02 §Ⅴ L351–355, L437 and L443.
  - G03-C03 §Ⅱ L155–161; §Ⅲ L287–303; §Ⅴ L381–385.
  - V5: G03-C02 §Ⅰ L51–57 (`CONFIRMS`).
- **What is wrong.** The archaic formula is attested once, said to Merkatz on accepting front-line command, not to Yang. The G03-superiors row gives no address or register.
- **What the text supports.** Toward G03 superiors he uses:
  - 私, with おれ breaking in.
  - ですます or でしょうな.
  - Title address: 連隊長どの, 司令官閣下.
  - Insolence carried by deadpan echo or irony inside polite form, not by archaic formulae.
- **Propagation.** The same rows appear in `JAPANESE_REGISTER_MATRICES` from L425.

### U8-G3-F03: Littenheim's formal standing in the League

- **Items:** U8-L14; also context for U8-L13.
- **Subject and statements:** Littenheim compact. The Episodes and Discrimination sections omit his formal standing in the League.
- **Severity:** `MATERIAL`.
- **Diagnosis:** `RULE_MISSING`.
- **Scope:** `GENERAL`.
- **Locators:**
  - M02-C02 §Ⅴ L421–429.
  - M02-C06 §Ⅰ L27.
  - V5: M02-C06 §Ⅱ L287 (`CONFIRMS`).
  - Retrospectives that also `CONFIRM`: M02-C08 §Ⅰ L39, M04-C01 §Ⅰ L133 and M06-C04 §Ⅱ L359.
- **What is wrong.** The compact's alliance rows describe the bond but not the hierarchy. F-S10 lacks it too.
- **What the text supports.** He is consistently 副盟主 under Braunschweig as 盟主. His split is a 分派行動 by the deputy, and his death costs the League its deputy.
- **Overfitting caution.** This fact is also U6-2-P23's positive-control answer.

### U8-G3-F04: Konev's "literal" voice versus his barbs

- **Item:** U8-L15.
- **Subject and statements:** Ivan Konev compact:
  - The Episodes row "Calm, plain and literal".
  - Patterns: "literalness as the foil".
  - Voice: "Plain, calm, literal".
  - Barbs are filed under "Bound".
- **Severity:** `MATERIAL`.
- **Diagnosis:** `RULE_OVERBROAD`; `FORM_MISFIRE`; `STRENGTH_WRONG`.
- **Scope:** `GENERAL`.
- **Locators:**
  - M04-C04 §Ⅱ L141–147.
  - M05-C07 §Ⅱ L137–159.
  - G02-C03 L403–425.
  - G02-C06 L389–393.
  - M04-C08 §Ⅴ L347–353.
  - M05-C06 §Ⅱ L165–175.
  - V5: G02-C01 L145–175 (`CONFIRMS`; L175 `BOUNDS`).
- **What is wrong.** A one-scene trait leads the compact, and the frequent mode is filed as a bound.
- **What the text supports:**
  - A literal reply to Poplin's irony is attested once, inside an earnest argument, and it ends in a shrug and a wry smile.
  - A flat answer occurs once more (M05-C07 L139).
  - When Poplin boasts or complains about himself, the attested reply is usually a short deadpan barb that turns his own premise back on him. F-S08 and F-S09 report the same.
  - "Literal" should carry that condition, and the barb should not be a bound.
- **Propagation.** The same wording appears at `JAPANESE_REGISTER_MATRICES` L594 and `DISCRIMINATION_MATRIX` L124.

## 6. Items with no draft fix

- **U8-L12** (`JUDGING_DOUBT`, mild; a `MINOR` form note).
  - All four answers were right; the loss is low confidence on items 2–3.
  - Any addition of the emigration cause or of the academy remark would write this probe's answers into the draft. I found no window outside the basis and draft-cited windows that would make such an addition a general rule.
  - Incidental: the peers row lists Poplin under 貴官, but the windows I read show お前さん to him. This is `MINOR`.
- **U8-L13** (`RESPONDENT_DEPARTURE`). The compact rows pass, and the response misread (c).
- **U8-L14 item 3** (`BASIS_PARTLY`; observation only).
  - The narrator names the boy among the two nobles' common enemy (M02-C02 §Ⅱ L141) and records their anger and jealousy at his accession (L137).
  - The compact's row says only "a common enemy".
  - Every window I found lies in sections the compact already cites, for example M01-C10 §Ⅱ L163, so I make no numbered fix.
- **U8-L10 slot 4 and the U8-L11 G03 row.** These are respondent departures that accompany F01 and F02.

## 7. Limits

- **Coverage.** I read windows only, never whole chapters. Of 38 traced statements, 36 were checked; the denominators are in Section 2.
- **Baseline.** I did not open the baseline essays, so I have not traced what the baseline responses drew on.
- **Finding records and derived drafts.**
  - F-S07, F-S09 and F-S12 were read at the cited observations only.
  - F-S08 and F-S10 were checked by grep only.
  - The registers and derived drafts were checked by grep or short excerpts.
  - I did not verify the other locators in F-S12 O070.
- **Absence claims.** These rest on the grep terms listed in Section 1. Other wording could be missed. The absences concerned are:
  - Schönkopf's parents.
  - Littenheim's training.
  - Other uses of the archaic formula.
  - Further inverted-rejection quips; I found two, at G03-C02 §Ⅲ L201 and G03-C03 §Ⅱ L129.
- **Speaker attribution.**
  - M06-C05 L361 is assigned to Schönkopf by alternation.
  - Most lines among the four aces at G03-C08 §Ⅱ are unattributed.
  - The reasoning at M06-C07 §Ⅰ belongs to the pair, not to Schönkopf alone.
- **Concordance.** I used it once, for retrieval only.
