---
title: "LOGH MACRP-01 Reviewer B adversarial review record"
artifact_id: "LOGH-MACRP-01-REVIEW-B"
artifact_type: macrp_review_record
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
macrp_run_id: LOGH-MACRP-01
---

# LOGH MACRP-01: Reviewer B adversarial review record

Role: Reviewer B (adversarial evidence workstream). This record challenges the frozen tranche-3 drafts. It writes no model text and does not edit any draft. Every result below rests on a sample. Nothing here is a claim of exhaustive verification.

## 1. Receipt

**Model and setting.** My system context says I run as Claude Opus 5.5 (`claude-opus-5-5`). I cannot observe the reasoning or effort setting. The work spanned one context compaction. The findings collected before it were carried forward in a summary, and I re-opened the key source lines after it (listed below).

**Packet files opened (in full):** `<scratchpad>/macrp_packets/review/REVIEWER_COMMON.md` and `<scratchpad>/macrp_packets/review/REVIEWER_B.md`. I read both at the start and again before writing.

**Drafts opened** (`<scratchpad>/macrp_review_in/drafts/`):

- Full models read in full: `models/LOGH_MACRP_01_MODEL_REINHARD.md`, `_MODEL_YANG`, `_MODEL_KIRCHEIS`, `_MODEL_MITTERMEYER`, `_MODEL_OBERSTEIN`, `_MODEL_CAZELLNU`, `_MODEL_JULIAN`, `_MODEL_TRUNICHT`.
- Full models read in part (States through Decision rules, §§2–5): `_MODEL_MULLER`, `_MODEL_BITTENFELD`, `_MODEL_KESSLER`.
- Compacts read in full: `_COMPACT_MURAI`, `_COMPACT_LEBELLO`, `_COMPACT_KUMMEL`, `_COMPACT_WAHLEN`, `_COMPACT_POPLIN`.
- Compacts read in part (States through Gaps): `_COMPACT_FRANZ_MARIENDORF`, `_COMPACT_BRAUNSCHWEIG`.
- One line by grep: `_COMPACT_LUTZ` (line 49).
- `LOGH_MACRP_01_DISCRIMINATION_MATRIX.md`: full.
- `LOGH_MACRP_01_MONOGRAPH_QUALIFICATION_RECORD.md`: full.
- `LOGH_MACRP_01_DIRECTED_RELATIONSHIP_TABLE.md`: header, heading list, lines 57–208, and dyad rows by grep.
- `LOGH_MACRP_01_JAPANESE_REGISTER_MATRICES.md`: one line by grep (line 653).
- `LOGH_MACRP_01_LOCATOR_AND_ATTRIBUTION_ERRATUM_REGISTER.md`: header and status block, plus rows LE-22, AE-03, AE-04, AE-07, AE-12 and AE-15 by grep.
- Directory listings of `drafts/` and `drafts/models/`, file names only.

**Findings** (`<scratchpad>/macrp_review_in/findings/`). I read these at grep level, never as whole records. Some greps ran recursively over the whole folder, so every record was scanned, but only matched lines were displayed. The entries I viewed are:

- F-S02: lines near 245 and 655.
- F-S04: O014.
- F-S05: O043.
- F-S08: lines near 23 and 395; O056 (lines 325–332); M14 (lines 405–412); line 441.
- F-S09: grep hits for Murai and Lebello.
- F-S10: §3.9 O100–O101, MECH-S10-11, lines 483–485, 501, 585–587 and 632.
- F-S12: O110, M13 and O130 (lines 738–746); lines 912, 1082 and 1137.
- F-S13: O046, O048, M07, M08; header line 31.

**Not opened:**

- any file under `<scratchpad>/macrp_review_in/registers/`
- any baseline document under `<scratchpad>/macrp_packets/baseline/`, including the numbered 00–15
- `<scratchpad>/concordance/`
- `drafts/governance_proposals/`, which is not listed in common packet §1, so I treated it as off-limits
- `<scratchpad>/logh_text/_manifest.json`
- every other full model and compact

**Forbidden items.** I opened none of the following: `<scratchpad>/macrp_sealed/`; any file or folder named probes, release or testing; `<scratchpad>/macrp_findings/`; `<scratchpad>/subject_compile*`; `<scratchpad>/compact_in/`; any repository folder; git history; the web; any other reviewer's, respondent's or judge's output. I used no adaptation material.

**Working files.** I created one scratch folder, `<scratchpad>/rb_tools/`. It holds a search helper (`tx.py`, run with `python -I`) and a few temporary text extracts. They are tools, not records.

**Source windows opened** (`<scratchpad>/logh_text/`, chapter, section, approximate lines). Unless marked "grep", I read the window directly; grep windows were read through context lines.

| Group | Windows |
|---|---|
| Gaiden | G01-C02 §Ⅲ (grep); G01-C03 §Ⅲ L96–188; G03-C04 §Ⅱ L88–176; G04 (ぼく scan, zero hits); G05-MORNING §Ⅳ L360–376 |
| M01 | M01-C01–C04 (ぼく hits, grep); M01-C06 §Ⅰ L80–90 (grep); M01-C08 §Ⅵ L644; M01-C09 §Ⅱ L396–438 |
| M02 | M02-C04 §Ⅱ (grep hits only); M02-C05 §Ⅳ L470–480; M02-C08 §Ⅱ L258–266; M02-C09 §Ⅰ L152 |
| M03 | M03-C03 §Ⅱ L82–198 and L264; M03-C04 §Ⅴ L388; M03-C06 §Ⅱ L156; M03-C07 §Ⅰ L26–28 and §Ⅱ L150–154, L208–218; M03-C09 §Ⅰ L6, §Ⅳ L350–360 (grep), §Ⅵ L560–598 (grep) |
| M04 | M04-C05 §Ⅱ L124, §Ⅲ L306–338, §Ⅳ L446–468; M04-C07 §Ⅰ L40–68 and L118–134; M04-C08 §Ⅵ (Kümmel hits); M04-C09 §Ⅲ L206–238 |
| M05 | M05-C01 §Ⅰ L6 (grep, year line); M05-C06 §Ⅱ–Ⅴ L160–190 and L376–444; M05-C10 §Ⅲ L238–294 (date lines, grep) and §Ⅳ L396–458 |
| M06 | M06-C02 §Ⅲ L204–222; M06-C03 §Ⅱ L66–184; M06-C04 §Ⅱ L228–262; M06-C05 §Ⅰ L44–50; M06-C08 §Ⅱ L130–210 |
| M07 | M07-C02 §Ⅲ–Ⅳ L220–332; M07-C04 §Ⅰ L12–38 and §Ⅲ L180–298; M07-C06 §Ⅳ L352 (grep, false hit); M07-C07 §Ⅱ L82 and L118–204, §Ⅳ L296–336; M07-C09 §Ⅳ L248–328 and §Ⅴ L392 (grep) |
| M08 | M08-C01 §Ⅰ L46 (grep), §Ⅱ L90–124, §Ⅲ L162–172; M08-C04 §Ⅰ L60–86, §Ⅱ–Ⅲ (grep hits); M08-C06 §Ⅰ (first-person scan); M08-C09 §Ⅱ L160–172 |
| M09 | M09-C01 §Ⅴ L368–422; M09-C04 §Ⅲ L174; M09-C05 §Ⅱ–Ⅳ L160–310 and L482–500; M09-C06 §Ⅲ L356–372; M09-C06–C09 (お前 scan) |
| M10 | M10-C01 §Ⅴ L356–368 (grep) |

The corpus-wide grep scans were:

- ジーク
- 先輩
- 予 used as a pronoun
- 私事ながら
- 死ななかった
- 疾風ウォルフ
- キュンメル
- 意見をいれ and 進言
- オーベルシュタイン with 笑 or 思った
- 宇宙暦 and 帝国暦 date lines in M03-C09 and M05

I also ran these scans on chapter subsets:

- ぼく in M01 and G04
- quoted フレデリカ in M01–M05
- きみ with ユリアン
- ポプラン with ヤン
- 冗談 in M09
- お前 between Mittermeyer and Reuenthal
- per-section mention density for Kircheis, Murai, Lebello, Wahlen and Trunicht

**Prior knowledge.** I recognise the work and its broad plot from general background. I did not use that as evidence. One recalled impression, that Yang uses ぼく somewhere, was tested in the text and not confirmed (§4). No judgment below depends on memory. Where speaker attribution mattered, I read the passage myself.

## 2. Sample and denominators

| Stratum | How chosen | Count | Items |
|---|---|---|---|
| B1 | Required | 2 of 2 | Reinhard, Yang |
| B2 | By comparison-group traffic, plus the register conflict visible in the relationship table (two rows for Yang → Cazellnu) | 6 of 19 in full; 3 more in part for B6 | Imperial: Kircheis, Mittermeyer, Oberstein. Republican: Cazellnu, Julian. Trunicht. Partial: Müller, Bittenfeld, Kessler |
| B3 | Three post-index compacts chosen for contamination checking. Wahlen and Poplin chosen because B6 and CG2 needed them | 5 of 31 in full (3 of the 11 post-index); 2 more in part; 1 single line | Post-index: Murai, Lebello, Kümmel. Other: Wahlen, Poplin. Partial: Franz von Mariendorf, Braunschweig (both B6). Line: Lutz |
| B4 | The groups that the sampled models feed | 4 of 6 groups, plus §8 | CG1 (Müller, Bittenfeld and Oberstein cells), CG2 (register row), CG3 (whole table), CG5 (whole table), §8 (Wahlen and Lutz rows) |
| B5 | Dyads touching B1–B2 subjects where two models or two directions could disagree | 8 dyads from the priority block (lines 57–208). I did not count the table's total rows | Yang↔Cazellnu, Reinhard↔Hilda, Mittermeyer↔Reuenthal, Kircheis↔Reinhard, Julian↔Yang, Trunicht↔Yang, Oberstein↔Reinhard, Mittermeyer→Reinhard |
| B6 | Required | 7 of 7 | Müller, Bittenfeld, Kessler, Braunschweig, Wahlen, Franz von Mariendorf, Kümmel |

**Uncited sections per B1–B3 subject.** I checked each section listed here by script against the model's own text. The model does not cite the chapter, or does not cite the named section.

| Subject | Uncited sections read | Count |
|---|---|---|
| Reinhard | M05-C06 §Ⅲ; M07-C07 §Ⅱ and §Ⅳ; M09-C05 §Ⅱ–Ⅲ; G01-C03 §Ⅲ | 4 |
| Yang | M06-C03 §Ⅱ; M07-C04 §Ⅰ. M07-C04 §Ⅲ is cited by the model; I re-read it as a check | 2 |
| Kircheis | G01-C03 §Ⅲ; G03-C04 §Ⅱ | 2 |
| Mittermeyer | M02-C08 §Ⅱ; M04-C09 §Ⅲ; M05-C06 §Ⅳ; M06-C08 §Ⅱ; M07-C07 §Ⅳ; M08-C04 §Ⅰ | 6 |
| Oberstein | M05-C06 §Ⅳ; M05-C06 §Ⅴ; M06-C08 §Ⅱ | 3 |
| Cazellnu | M04-C05 §Ⅲ; M07-C04 §Ⅰ | 2 |
| Julian | M04-C07 §Ⅰ; M07-C04 §Ⅲ | 2 |
| Trunicht | M02-C05 §Ⅳ; M06-C04 §Ⅱ; M08-C09 §Ⅱ; M09-C01 §Ⅴ (the model cites only "(M09)" broadly) | 4 |
| Murai | M03-C07 §Ⅱ; M04-C05 §Ⅳ. The compact does not cite it; it is listed among F-S12 O130's locators for register only | 2 |
| Lebello | M06-C02 §Ⅲ; M07-C02 §Ⅲ–Ⅳ | 2 |
| Kümmel | M05-C10 §Ⅳ; M04-C08 §Ⅵ | 2 |
| Wahlen | M01-C08 §Ⅵ; M07-C09 §Ⅳ; M08-C01 §Ⅱ | 3 |
| Poplin | M06-C03 §Ⅱ; M07-C04 §Ⅲ | 2 |

**Tallies.**

- Challenges recorded in §3: 23.
- By type: OMITTED_EVIDENCE 11; UNCITED_COUNTEREXAMPLE 3; OVERREACH 5; CARICATURE 3; OVER_HEDGING 1; CONTAMINATION_SIGNAL 0; STATE_COLLAPSE 0; FALSE_CONVERGENCE 0.
- By severity: BLOCKING 0; MATERIAL 8; MINOR 15.
- Rules recorded as withstanding challenge in §4: 22.

## 3. Challenges

| # | Model file | Rule or claim challenged | Type | Severity | Status | Locators opened | Note (at most 80 words) |
|---|---|---|---|---|---|---|---|
| C01 | MODEL_CAZELLNU §7 (also DIRECTED_RELATIONSHIP_TABLE row 94) | Yang → Cazellnu: "plain style to him in private" | OVERREACH | MATERIAL | NEEDS_TARGETED_SOURCE_REVIEW | M03-C03 §Ⅱ L102–108, L264 | The narrator says the opposite: in private Yang takes a junior's speech toward Cazellnu (「後輩としての言葉遣い」, L104). His lines are です/ます and include 「…しないでくださいよ、先輩」 (L264). Cazellnu's own plain register (F-S12 O110, M13) appears to have been transposed onto the reverse direction. MODEL_YANG's row (先輩 with polite forms) is correct. The generated table now carries both rows. |
| C02 | MODEL_CAZELLNU §9 | Abstain on "Yang's duty-context register toward him (F-S12 §7)" | OVER_HEDGING | MINOR | NEEDS_TARGETED_SOURCE_REVIEW | M04-C05 §Ⅲ L306–338; M07-C04 §Ⅰ L12–38 | In two duty settings Yang keeps です/ます with Cazellnu: an officers' lunch (M04-C05 §Ⅲ L312, L318) and a finance discussion aboard the flagship (「それはわかりますが」, M07-C04 §Ⅰ L32). This is enough to predict polite style in duty contexts too, at least for these settings. |
| C03 | MODEL_REINHARD RH-6; RH-1 second clause (also matrix CG3 and the table's Reinhard → Hilda row) | "After M02, only the dead Kircheis reliably changes his course"; disconfirmer "a living adviser reversing him on Yang or war"; RH-1: acknowledges without changing course on a personal duel or Yang | UNCITED_COUNTEREXAMPLE | MATERIAL | PASS_WITH_BOUND | M05-C06 §Ⅲ L184; M07-C07 §Ⅳ L298–336 | Two uncited reversals by living advisers. Mid-campaign, Hilda's three reasons stop his relief of Lennenkamp (「ヒルダの意見をいれるしかなかった」, plus a force-strength reason). Reuenthal, Mittermeyer and Hilda dissuade him from leading against Iserlohn after he says 「予はヤン・ウェンリーとみずから結着をつけたい」 (L312). The narrator credits Hilda's remonstrance alongside a Fezzan report and calls the halt temporary (L336). The disconfirmer is met in bounded form. |
| C04 | MODEL_REINHARD RH-4 | Counterconditions: "Fever plus Kircheis's memory" | OMITTED_EVIDENCE | MATERIAL | PASS_WITH_BOUND | M09-C05 §Ⅱ L160–164, §Ⅲ L224–232, L292, L304 | The core is confirmed: at Urvashi he faces the rebels' guns (「撃つがいい」, L228). He then leaves because Lutz insists on staying behind and Müller leads him away (L304). The narrator frames leaving as duty: 「皇帝には皇帝の、踏みはずせない道があった」 (L292). A subordinate's sacrifice works as an override the counterconditions omit. The disconfirmer's "outside override" clause saves the rule but does not name this trigger. |
| C05 | MODEL_REINHARD RH-2 | "Barb, regret, repair … aimed at the relationship, not the decision" | UNCITED_COUNTEREXAMPLE | MINOR | PASS_WITH_BOUND | M07-C07 §Ⅳ L318–336 | His barbs at Hilda (「慎重も度がすぎれば優柔不断」, L320) and a scornful laugh (L324) get no verbal repair. Instead his tone weakens (L334) and he concedes the decision (L336). Here the concession goes to the decision, the reverse of the rule's stated aim. |
| C06 | DISCRIMINATION_MATRIX CG3 | "Who can correct him": Reinhard corrected only by the dead Kircheis vs Yang's self-check against authoritarian reasoning | CARICATURE | MINOR | PASS_WITH_BOUND | M07-C07 §Ⅱ L166–174 | In an uncited scene Reinhard invokes an anti-Rudolf check on himself to restrain a subordinate's zeal (「度をすぎればそれが予をルドルフにするぞ」, L172). He also orders an enemy's family left unharmed (L168). The two differ in the object of the self-check (the treatment of enemies versus the seizure of power), not in whether one exists. The row exaggerates the contrast. |
| C07 | MODEL_YANG Y5, YH-2, YH-4 (also CG3 "Lawful order") | YH-2 "lawful order beats advantage"; the Y5 pensioner state as passive | OMITTED_EVIDENCE | MATERIAL | PASS_WITH_BOUND | M06-C03 §Ⅱ L136–156; M06-C05 §Ⅰ L44–50 | As a pensioner, Yang sends through Julian a message hoping the Merkatz fleet will 「善処」 over ships slated for destruction at Lesavik (L140–144). Julian reports Yang's view: 「現在は待つ時期だ」 (L156, attributed via Julian). The seizure of over 500 ships (M06-C05 §Ⅰ L46) turned the rumours serious. Compliance holds for orders addressed to him, not for treaty obligations he can covertly evade. Using Julian as courier bounds YH-4. |
| C08 | MODEL_MITTERMEYER §6 | "No given-name vocatives pass between him and Reuenthal in either direction" | OMITTED_EVIDENCE | MINOR | PASS_WITH_BOUND | M02-C08 §Ⅱ L258–266; M08-C04 §Ⅰ L60–86 | Bare given names: the claim holds. But Reuenthal teases him with the epithet that contains his given name: 「お気の毒だ、疾風ウォルフ」 (M02-C08 §Ⅱ L266) and twice at M08-C04 §Ⅰ (L72, L80). A literal reading of the rule would suppress this attested banter vocative. L78 also confirms the poor-joke exchange. |
| C09 | MODEL_OBERSTEIN: interiority warning, §3 "Minimal affect display", §6 "would sound wrong", OH-3 | Almost no represented thought after M01-C05; provocation as a lever on the sovereign | OMITTED_EVIDENCE | MINOR | PASS_WITH_BOUND | M05-C06 §Ⅳ L388–392, §Ⅴ L442; M06-C08 §Ⅱ L146, L190–206 | Uncited windows give post-M01 represented thought (he wanted to know the plan, and trusts his lord not to boast idly; L388, L392) and a cold sneer at a flatterer, shared with Reuenthal (L442). He provokes a peer, not the sovereign (「いまにして良心に痛みをおぼえるか」, M06-C08 L146), and admits his own carelessness (L194). "Almost none" survives. OH-3's sovereign-only scope does not. |
| C10 | COMPACT_KUMMEL (others' conduct after the plot) | "Mittermeyer says it was a pity Oberstein did not die (F-S04 O014)" | OVERREACH | MATERIAL | NEEDS_TARGETED_SOURCE_REVIEW | M08-C01 §Ⅱ L92, §Ⅲ L164–168; corpus scan for 死ななかった | The only occurrence, 「あのオーベルシュタインは死ななかったか」 (M08-C01 §Ⅲ L168), answers the Fezzan bombing (「フェザーンでの不幸な事件」, L166), long after the Kümmel plot. F-S04 O014 gives the right locator but labels it "On the Kümmel incident"; the compact inherits that label. This is not a contamination signal: a finding supports the claim, but the finding is wrong. |
| C11 | COMPACT_KUMMEL mechanism and gaps (also erratum AE-15) | Motive represented at M03-C09 §Ⅳ "before and apart from any Earth Church presence"; recruitment never shown | UNCITED_COUNTEREXAMPLE | MATERIAL | PASS_WITH_BOUND | M05-C10 §Ⅳ L396–418; date lines M05-C10 §Ⅲ L268, §Ⅳ L454; M05-C01 §Ⅰ L6; M03-C09 §Ⅰ L6 | A Church agent tells his superior that Kümmel has been readied 「一年以上も前から」, that a physician has been sent, and that his 「器量と健康に嫉妬」 makes him easy to steer (L414, L418; source-attributed). The scene falls before 20 June 490 (帝国暦). M03-C09 covers April–May 489. So "apart from any Church presence" is not established. The recruitment itself remains unstaged. |
| C12 | COMPACT_LEBELLO LB4 | "Reinhard later: he could believe fictions others made but could not make one himself" | OVERREACH | MATERIAL | NEEDS_TARGETED_SOURCE_REVIEW | M07-C07 §Ⅱ L118–126 | Reinhard says nothing at the body: 「感想らしきものを皇帝が口にすることもなかった」 (L122). The fiction verdict (L124) is an unattributed evaluation, closed by 「との評もあるが」 (L126). The misattribution originates in F-S08 O056 ("Reinhard (later)") and propagated. It is not contamination. AE-12 does not cover it. |
| C13 | COMPACT_LEBELLO voice | "Would sound wrong if: … inventing a cover story" | OMITTED_EVIDENCE | MINOR | PASS_WITH_BOUND | M07-C02 §Ⅲ L222; M07-C07 §Ⅱ L82 | Concealment is attested. He hides Lennenkamp's death and Yang's escape from the citizens, and the street fighting is processed as 「論評に値せぬ事故」 (M07-C02 §Ⅲ L222). Sustained fabrication is not attested: the narrator says a schemer would have kept up the 虚構 and blamed Yang (M07-C07 §Ⅱ L82). The rule holds for fabrication, not for concealment or minimizing official framing. |
| C14 | COMPACT_MURAI | "Whether his staff caution is temperament or a role Yang assigned him is UNRESOLVED"; "humour is rare" | OMITTED_EVIDENCE | MATERIAL | NEEDS_TARGETED_SOURCE_REVIEW | M04-C05 §Ⅳ L446–468; M03-C07 §Ⅱ L208–218 | Murai tells Julian 「私の任務はヤン提督のひきたて役」 (L452). He weighed what role to play, settled it after Iserlohn fell, and deliberately voiced common-sense objections and kept a line with Merkatz (L460). This retrospective self-report supports a self-chosen role, a third option the dichotomy omits. He laughs twice in the scene (L454, L458). The section sits among F-S12 O130's locators, recorded there for register only. |
| C15 | MODEL_TRUNICHT | Model omits attested competence and contribution | CARICATURE | MINOR | PASS_WITH_BOUND | M08-C09 §Ⅱ L160–172; M06-C04 §Ⅱ L228–262 | Two uncited evaluations credit capacity: 「相応の才幹があった」 as head of state (M08-C09 §Ⅱ L166, in a passage focalized on Reuenthal), and a 「すくなからぬ貢献」 to the new dynasty that earned no matching respect (M06-C04 §Ⅱ L256, narrator). Both are attributed evaluations, not interiority. Without them, the model reads as pure opportunism. |
| C16 | DISCRIMINATION_MATRIX CG5 Humour row (and CG1 Oberstein cell) | Trunicht "None attested"; Oberstein "None shown" | CARICATURE | MINOR | NEEDS_TARGETED_SOURCE_REVIEW | M09-C05 §Ⅳ L482–500; MODEL_TRUNICHT §6; MODEL_OBERSTEIN §3 | Trunicht's 「冗談ですよ」 after baiting Reuenthal (M09-C05 §Ⅳ L496) is in MODEL_TRUNICHT's own voice row (F-S12 O203), yet the matrix says none is attested. Oberstein's "None shown" (CG1 and CG5) conflicts with MODEL_OBERSTEIN §3 (dry definitional wit, MODERATE). The row makes two subjects humourless where their models are not. |
| C17 | DISCRIMINATION_MATRIX §8 (Lutz row) | Voice marker "私事ながら to the Emperor" | OVERREACH | MINOR | PASS_WITH_BOUND | M09-C04 §Ⅲ L174; G01-C03 §Ⅲ L168–172; corpus scan | A corpus-wide scan finds the phrase twice: Lutz to the Emperor (M09-C04 §Ⅲ L174) and Mecklinger to Reinhard (G01-C03 §Ⅲ L172). One instance, shared with another admiral, is not a distinguishing marker. COMPACT_LUTZ is hash-frozen; the matrix row is not. |
| C18 | COMPACT_WAHLEN header (also qualification record range) | State "Wahlen@M02..M10-C10" | OMITTED_EVIDENCE | MINOR | NEEDS_TARGETED_SOURCE_REVIEW | M01-C08 §Ⅵ L644 | At Amritsar the Third Fleet is assigned 「ワーレンに」 (M01-C08 §Ⅵ L644), so the subject is active in M01. The start of the range is a locator slip. It does not change behaviour. |
| C19 | MODEL_KIRCHEIS §6 voice | "Reinhard, private: ラインハルトさま, keigo, invariant" | OMITTED_EVIDENCE | MINOR | PASS_WITH_BOUND | M01-C09 §Ⅱ L396–438 | Before the rupture, in private, Kircheis opens a correction with 「閣下……」, and Reinhard answers 「閣下はよせ」 (L402–404). In private, 閣下 serves as a braking signal, consistent with KH-1, so the address is not invariant. MODEL_REINHARD's Kircheis row already cites this scene. The two models disagree. |
| C20 | MODEL_JULIAN §3 | Adverse note: "Insults to himself are tolerated (M09-C01)" | OMITTED_EVIDENCE | MINOR | PASS_WITH_BOUND | M04-C07 §Ⅰ L40–68 | Told that his posting makes him look like Trunicht's favourite, Julian bursts out 「迷惑です！」 (L64), and Bucock tells him to lower his voice (L66). Being classed with Trunicht triggers the sharpness and the elder-regulation pattern. The tolerance claim holds for personal slights, not for that association. |
| C21 | COMPACT_BRAUNSCHWEIG voice | "Archaic わし + おった in rage" | OMITTED_EVIDENCE | MINOR | PASS_WITH_BOUND | G01-C03 §Ⅲ L96–188 | わし also appears in panic, not rage: 「わしはここだ……早く早く、助けてくれ」 (L108). The archaic first person belongs to him under stress generally, not to rage alone. |
| C22 | MODEL_REINHARD §6; MODEL_KIRCHEIS §6 | "every ジーク in the text is Annerose's"; "Annerose alone calls him ジーク" | OVERREACH | MINOR | PASS_WITH_BOUND | M02-C09 §Ⅰ L152; M03-C04 §Ⅴ L388; G05-MORNING §Ⅳ L374; corpus scan | Kircheis names himself in his dying message: 「ジークは昔の誓いをまもった」 (M02-C09 §Ⅰ L152). The message is recalled at M03-C04 §Ⅴ L388. Every vocative ジーク I found is Annerose's (for example G05-MORNING §Ⅳ L374). The vocative claim holds. "Every ジーク in the text" does not. |
| C23 | MODEL_MITTERMEYER §7 | Mittermeyer → Reinhard: "Instant uptake of correction; loyalty pledged" | OMITTED_EVIDENCE | MINOR | PASS_WITH_BOUND | M07-C07 §Ⅳ L306–310 | The row records only his uptake. Here he backs Reuenthal in dissuading the Emperor (L308), and the narrator says he worries over Reinhard's recurrent fevers (L310). Correction and personal care also run from him to Reinhard. One direction of correction stands in for both. |

**Contamination check (post-index compacts).** For Kümmel, Murai and Lebello I traced roughly fourteen claims to the frozen finding each one cites: about six in Kümmel, four in Murai and four in Lebello. I chose the claims my source reading touched. Every claim I checked has a supporting finding entry. I found no CONTAMINATION_SIGNAL. I found two errors that propagated from findings into compacts: F-S04 O014 (C10) and F-S08 O056 (C12). In both, the compact repeats a finding the source does not support. In neither does it add content beyond the finding.

## 4. Rules that withstood challenge

| Model | Rule or claim | What I tried | Locators |
|---|---|---|---|
| MODEL_REINHARD | R4 state boundary: no pronoun 予 before M06-C01 §Ⅱ | A corpus scan for 予. The earliest hit is a false positive (ご猶予, M05-C10 §Ⅳ L414). No pronoun use precedes the boundary in the hits I reviewed | M05-C10 §Ⅳ L414; scan |
| MODEL_REINHARD | Speech to Hilda not relaxed after marriage | Read for a register shift | M10-C01 §Ⅴ L356–368 |
| MODEL_REINHARD | RH-2 with the living Kircheis (repair by joke) | Uncited gaiden window | G01-C03 §Ⅲ (「明日はコーヒーをおごってもらうぞ」) |
| MODEL_REINHARD | RH-4 core (refuses flight under threat) | Uncited Urvashi window | M09-C05 §Ⅲ L224–232 |
| MODEL_YANG | W1 no ぼく | Scanned M01 and G04: zero hits in G04, and the M01-C01–C04 hits belong to other speakers | scan |
| MODEL_YANG | W4 Frederica's given name only from M05-C07 §Ⅱ | Scanned quoted フレデリカ in M01–M05. The M03-C06 hit belongs to another speaker | M03-C06 §Ⅱ L156 |
| MODEL_YANG | W2 no きみ to Julian | Scanned きみ with ユリアン. The hits in M04-C07 §Ⅰ and M07-C04 §Ⅲ belong to other speakers (Bucock, Attenborough and others) | M04-C07 §Ⅰ L62, L132; M07-C04 §Ⅲ L198–228 |
| MODEL_YANG | Never shouts at Julian | Read the Fezzan-order scene | M04-C05 §Ⅱ L124 |
| MODEL_YANG | Yang → Cazellnu: 先輩 with polite forms | Three settings | M03-C03 §Ⅱ; M04-C05 §Ⅲ; M07-C04 §Ⅰ |
| MODEL_YANG | §4 scope of means (he owns the fraught deception) | Cited window, re-read | M07-C04 §Ⅲ (「半歩まちがえれば詐欺」) |
| MODEL_CAZELLNU | Cazellnu → Yang: おれ and お前さん; CZH-4 refuses the joke; fear of Trunicht; wit works with Yang | Cited scene and one uncited scene | M03-C03 §Ⅱ L136, L148; M07-C04 §Ⅰ L34–38 |
| MODEL_JULIAN | W3: ぼく even in grief | First-person scan | M08-C06 §Ⅰ |
| MODEL_JULIAN | JH-1: fear of having no place in the household | Uncited window | M07-C04 §Ⅲ L272 |
| MODEL_KIRCHEIS | W9: no ぼく to Reinhard in the gaiden except in recollection | Scan | G01-C02 §Ⅲ |
| MODEL_KIRCHEIS | Fear for Reinhard over himself; secures credit for Reinhard; self-blame | Uncited gaiden windows | G03-C04 §Ⅱ L106, L176; G01-C03 §Ⅲ L140 |
| MODEL_MITTERMEYER | No sober お前 to Reuenthal | お前 scan of M09-C06–C09 | scan |
| MODEL_MITTERMEYER | MH-1 outrage override | Two uncited windows | M04-C09 §Ⅲ L232–236; M06-C08 §Ⅱ L140–144 |
| MODEL_OBERSTEIN | OH-1 error column (hated, accepts it); minimal display | Uncited council and Lang windows | M06-C08 §Ⅱ L198 (「嫌われるのはかまわぬが」), L204 |
| COMPACT_POPLIN / CG2 | No direct line from Poplin to Yang | Scanned ポプラン with ヤン in M02-C05, M03-C07–C08, M05-C02, M05-C07–C08, M07-C04 §Ⅲ, M08-C02–C03. Also read M06-C03 §Ⅱ: banter with Julian, L102–114 | scan; M06-C03 §Ⅱ |
| COMPACT_LEBELLO | Fear of concentrated power predates Imperial pressure (S08-M14) | Uncited window | M06-C02 §Ⅲ L214–218 |
| MODEL_TRUNICHT | TRH-1 exposure management; servility to the new master | Uncited windows | M02-C05 §Ⅳ L472–476; M09-C01 §Ⅴ |
| COMPACT_WAHLEN / matrix §8 | "Rare narrator-marked joke"; admiration of Yang with resolve | Uncited window | M07-C09 §Ⅳ L298–302, L314–316 |

**Failed attempts by type.**

- STATE_COLLAPSE: I tested Reinhard's 予 boundary, Yang's given-name boundary for Frederica, and Kircheis's post-rupture formality. All held.
- FALSE_CONVERGENCE: I tested the CG2 register row and the CG1 response-to-correction row for the Müller and Bittenfeld columns. I found none.

## 5. Uncited-search log

How chosen:

- **Reinhard:** the query 意見をいれ; 予 hits in chapters the model does not cite; 脱出.
- **Yang:** Julian/Merkatz scenes after Y5 began, and 先輩 hits.
- **Kircheis:** Kircheis-mention density in gaiden sections the model does not cite.
- **Mittermeyer:** 疾風ウォルフ and お前 scans, plus council scenes.
- **Oberstein:** オーベルシュタイン with 笑 or 思った.
- **Cazellnu:** 先輩.
- **Julian:** きみ with ユリアン, and shouting.
- **Trunicht:** mention density.
- **Murai, Lebello and Wahlen:** mention density.
- **Kümmel:** all キュンメル hits.
- **Poplin:** ポプラン with ヤン.

| Subject | Section | Outcome | Rule concerned |
|---|---|---|---|
| Reinhard | M05-C06 §Ⅲ | COUNTERS | RH-6 (bounded form; C03) |
| Reinhard | M07-C07 §Ⅱ, §Ⅳ | COUNTERS / BOUNDS | RH-6 and RH-1 (C03); RH-2 (C05); CG3 (C06) |
| Reinhard | M09-C05 §Ⅱ–Ⅲ | CONFIRMS / BOUNDS | RH-4 (C04) |
| Reinhard | G01-C03 §Ⅲ | CONFIRMS | RH-2 with the living Kircheis |
| Yang | M06-C03 §Ⅱ | BOUNDS | YH-2, Y5, YH-4 (C07) |
| Yang | M07-C04 §Ⅰ | CONFIRMS | Register to Cazellnu; the joke lands with him |
| Kircheis | G01-C03 §Ⅲ | CONFIRMS | Voice; self-blame (L140) |
| Kircheis | G03-C04 §Ⅱ | CONFIRMS | Priority of Reinhard over self (L106, L176) |
| Mittermeyer | M04-C09 §Ⅲ; M06-C08 §Ⅱ | CONFIRMS | MH-1 |
| Mittermeyer | M02-C08 §Ⅱ; M08-C04 §Ⅰ | BOUNDS | §6 vocative claim (C08) |
| Mittermeyer | M05-C06 §Ⅳ | CONFIRMS | Corrects a peer without heat |
| Mittermeyer | M07-C07 §Ⅳ | BOUNDS | §7 row toward Reinhard (C23) |
| Oberstein | M05-C06 §Ⅳ–Ⅴ | BOUNDS | Interiority warning; affect display (C09) |
| Oberstein | M06-C08 §Ⅱ | BOUNDS / CONFIRMS | OH-3 scope (C09); OH-1 error column |
| Cazellnu | M04-C05 §Ⅲ | COUNTERS | §7 Yang → Cazellnu row (C01); abstention (C02) |
| Cazellnu | M07-C04 §Ⅰ | COUNTERS / CONFIRMS | Same row (C01, C02); CZH-1 and wit with Yang |
| Julian | M04-C07 §Ⅰ | BOUNDS | §3 adverse note (C20) |
| Julian | M07-C04 §Ⅲ | CONFIRMS | JH-1 |
| Trunicht | M02-C05 §Ⅳ | CONFIRMS | TRH-1 |
| Trunicht | M06-C04 §Ⅱ; M08-C09 §Ⅱ | BOUNDS | Omitted competence and contribution (C15) |
| Trunicht | M09-C01 §Ⅴ | CONFIRMS | Servility to the new master |
| Murai | M04-C05 §Ⅳ | COUNTERS / BOUNDS | UNRESOLVED weighting; humour note (C14) |
| Murai | M03-C07 §Ⅱ | CONFIRMS | Staff critic who questions, then executes |
| Lebello | M06-C02 §Ⅲ | CONFIRMS | S08-M14 |
| Lebello | M07-C02 §Ⅲ–Ⅳ | BOUNDS / CONFIRMS | "Cover story" (C13); principled rhetoric; overload |
| Kümmel | M05-C10 §Ⅳ | COUNTERS / BOUNDS | Mechanism timing; AE-15 (C11) |
| Kümmel | M04-C08 §Ⅵ | NO_DIAGNOSTIC_OPPORTUNITY | Hilda's thought on his illness only |
| Wahlen | M07-C09 §Ⅳ | CONFIRMS | Rare joke; resolve; represented thought (see B6) |
| Wahlen | M08-C01 §Ⅱ | CONFIRMS / BOUNDS | Tact toward Lutz (L100, L116); represented thought (L120), relevant to B6 |
| Wahlen | M01-C08 §Ⅵ | BOUNDS | State range (C18) |
| Poplin | M06-C03 §Ⅱ | CONFIRMS | Banter with Julian (L102–114) |
| Poplin | M07-C04 §Ⅲ | CONFIRMS | Irreverence toward the Alliance (「ヤン艦隊が名札を変えただけ」) |

## 6. Discrimination and relationships

### B4: comparison groups

| Group | What I checked | Result |
|---|---|---|
| CG1 | Müller and Bittenfeld cells for response to correction and humour; Oberstein's humour cell | Müller and Bittenfeld cells hold (M09-C05 §Ⅲ L276–278; M05-C06 §Ⅳ L376–382, §Ⅴ L424). The Oberstein cell "None shown" conflicts with his model (C16). No false convergence found in these rows |
| CG2 | Register-to-Yang row | Cazellnu cell (Cazellnu → Yang, plain) is correct. The Poplin cell withstood a scan. The group's "genuine similarities" were not tested |
| CG3 | Whole table against uncited Reinhard and Yang windows | Exaggerated difference in "Who can correct him" (C06). C03 and C07 propagate into the "Who can correct him" and "Lawful order versus advantage" cells. The "genuine similarities" were not tested |
| CG5 | Whole table | The humour row makes Trunicht and Oberstein humourless against their own models (C16). This also flattens a difference the models draw: Trunicht's mocking 「冗談ですよ」 versus Oberstein's dry definitional wit. Other rows were not counter-tested |
| §8 | Wahlen and Lutz rows | Wahlen's marker holds. Lutz's marker is not distinctive (C17) |

### B5: directed relationships

| Dyad | Finding | Tie |
|---|---|---|
| Yang ↔ Cazellnu | One direction transposed onto the other: Cazellnu's plain register appears as Yang's. MODEL_YANG's row is correct. The table carries two contradictory Yang → Cazellnu rows | C01, C02 |
| Reinhard ↔ Hilda | Reinhard → Hilda: "often does not comply on Yang or war" cites M05-C06 §Ⅴ, but §Ⅲ of the same chapter and M07-C07 §Ⅳ show compliance. Hilda → Reinhard (calibrated counsel) is confirmed by the same scenes | C03, C05 |
| Mittermeyer ↔ Reuenthal | Epithet vocative omitted. No sober お前 withstood | C08 |
| Kircheis ↔ Reinhard | 閣下 as private braking, before the rupture. Reinhard's joke repair with the living Kircheis confirms RH-2 for that state | C19 |
| Julian ↔ Yang | Withstood: no きみ, no shouting, ぼく throughout | §4 |
| Trunicht ↔ Yang | Withstood: Yang's aversion leaks only in private (M07-C02 §Ⅲ L252) | §4 |
| Oberstein ↔ Reinhard | Reinhard withholds his plan from Oberstein, and Oberstein's represented thought shows trust in his lord's competence (M05-C06 §Ⅳ L388–392). The Oberstein → Reinhard row lacks this | C09 |
| Mittermeyer → Reinhard | Only uptake is recorded. His correction of Reinhard and his care for him are omitted | C23 |

Apart from C03, I found no relationship frozen across a state change in the eight dyads.

## 7. Qualification borderline cases (B6)

| Case | Outcome given | My judgment | Evidence opened | Note |
|---|---|---|---|---|
| Müller | QUALIFIED_PENDING | Supports the given outcome | M09-C05 §Ⅲ L224–232, L276–278; M05-C06 §Ⅴ L424 | Instant apology and protective interposition recur; MUH-3 has a second instance |
| Bittenfeld | QUALIFIED_PENDING | Supports | M05-C06 §Ⅳ L376–382; M07-C07 §Ⅱ L174 | Takes correction from Mittermeyer and defers to the Emperor, consistent with "not a pure hothead" |
| Kessler | QUALIFIED_PENDING | Supports | M07-C09 §Ⅳ L248–328 | Concern for Annerose and public order; formally correct coldness toward Trunicht; prefers the front. Consistent with the stated constraints |
| Braunschweig | QUALIFIED_PENDING | Either | G01-C03 §Ⅲ L96–188 | Interiority is limited for both Braunschweig and Dwight Greenhill (DEFERRED). The record should state why convergence across G01 and M02 outweighs thin interiority here and not there |
| Wahlen | DEFERRED_EVIDENCE | Either | M07-C09 §Ⅳ L266, L302, L316; M08-C01 §Ⅱ L100, L116, L120 | Uncited windows supply represented thought (sympathy for Lutz; a wry smile at his own dislike of Oberstein; a resolve marked by the narrator), so "thin" is overstated. His family remains unstaged, which still supports deferral. The proposed reread should include M07–M08, not only M09–M10 |
| Franz von Mariendorf | DEFERRED_EVIDENCE | Supports | M01-C06 §Ⅰ L80–90 | The one decision I found in an uncited window is a narrator summary, not staged. The rationale would be more precise as "no staged independent crisis decision" |
| Kümmel | DEFERRED_EVIDENCE | Supports | M05-C10 §Ⅳ L396–418; M04-C08 §Ⅵ | M05-C10 adds an off-stage handler relationship, reported by a Church agent and never staged. It does not meet the missing-relationships criterion |

## 8. Recommended dispositions

| Challenge | Disposition | Evidence basis |
|---|---|---|
| C01 | Revise the Yang → Cazellnu register in MODEL_CAZELLNU §7 and regenerate the table row | M03-C03 §Ⅱ L104, L264 |
| C02 | Revise: narrow or lift the abstention for the duty contexts attested | M04-C05 §Ⅲ L312; M07-C04 §Ⅰ L32 |
| C03 | Bound RH-6 and RH-1's second clause and downgrade "only … reliably"; carry the bound into CG3 and the Reinhard → Hilda rows | M05-C06 §Ⅲ L184; M07-C07 §Ⅳ L312–336 |
| C04 | Bound the RH-4 counterconditions with the subordinate-sacrifice and duty override | M09-C05 §Ⅲ L292, L304 |
| C05 | Bound RH-2 (concession on the decision without verbal repair) | M07-C07 §Ⅳ L320–336 |
| C06 | Revise the CG3 cell so the contrast concerns the object of the self-check | M07-C07 §Ⅱ L172 |
| C07 | Bound YH-2 and YH-4. Add the covert circumvention to the Y5 state | M06-C03 §Ⅱ L140–156; M06-C05 §Ⅰ L46 |
| C08 | Bound the vocative claim to bare given names | M02-C08 §Ⅱ L266; M08-C04 §Ⅰ L72, L80 |
| C09 | Bound the interiority warning, the affect line and OH-3's scope. Keep "almost none" | M05-C06 §Ⅳ L388–392, §Ⅴ L442; M06-C08 §Ⅱ L146, L194 |
| C10 | Revise: detach the remark from the Kümmel context. Refer F-S04 O014's occasion label to the erratum register | M08-C01 §Ⅲ L166–168 |
| C11 | Bound the timing claim in COMPACT_KUMMEL and AE-15. Keep "recruitment never staged" | M05-C10 §Ⅳ L414, L418 |
| C12 | Revise the attribution in LB4 to an unattributed evaluation. Refer F-S08 O056 to the erratum register | M07-C07 §Ⅱ L122–126 |
| C13 | Bound "cover story" to fabrication | M07-C02 §Ⅲ L222; M07-C07 §Ⅱ L82 |
| C14 | Revise the UNRESOLVED framing to account for the self-report. Bound "humour is rare" | M04-C05 §Ⅳ L452–460 |
| C15 | Bound the Trunicht model with the attributed evaluations of competence | M08-C09 §Ⅱ L166; M06-C04 §Ⅱ L256 |
| C16 | Revise the CG5 humour cells and the CG1 Oberstein humour cell to match the models | M09-C05 §Ⅳ L496; MODEL_OBERSTEIN §3 |
| C17 | Downgrade the Lutz marker (single instance, shared) | M09-C04 §Ⅲ L174; G01-C03 §Ⅲ L172 |
| C18 | Revise the start of the state range | M01-C08 §Ⅵ L644 |
| C19 | Bound "invariant" in the Kircheis voice row | M01-C09 §Ⅱ L402–404 |
| C20 | Bound the Julian adverse note | M04-C07 §Ⅰ L60–66 |
| C21 | Bound the Braunschweig voice marker to stress generally | G01-C03 §Ⅲ L108 |
| C22 | Revise the wording to vocative ジーク | M02-C09 §Ⅰ L152 |
| C23 | Bound the Mittermeyer → Reinhard row | M07-C07 §Ⅳ L308–310 |
| §4 rows | Keep | As listed in §4 |

## 9. Limits

- **Sample.** I examined 2 of 2 protagonists, 6 of 19 other full models in full (3 more in part), 5 of 31 compacts in full (3 of the 11 post-index), 4 of 6 comparison groups and 8 dyads. Everything outside the sample is untested here, and passing rows are not certified beyond the windows named.
- **Inputs not opened.** I did not open the registers or the baseline, so I could not check claims that rest only on R-, A- or baseline rows. AE and LE rows were checked only where named above.
- **Findings.** I read finding records at grep level. A claim may be supported by a finding passage I did not display. The contamination check covers only the roughly fourteen claims it names.
- **Scans.** My regex scans can miss variant spellings (for example おまえ against お前), stripped ruby, or speech attributed only by context. Some attributions rest on grep context windows rather than full-scene reading. Where a result depended on the speaker, I read the scene.
- **Chronology.** The C11 timing argument rests on in-text date lines and the agent's "more than a year", which is approximate. It shows that independence from the Church is not established. It does not show that Church contact came first.
- **Independence.** The review spans a context compaction, and findings from before it were carried forward in summary. I re-opened the decisive source lines afterwards, but not every window.
- **Scope of judgment.** No percentages, capability grades or replacement text are given. The statuses are rule-level fidelity judgments on the evidence named.
