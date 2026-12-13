---
title: "LOGH MACRP-01 U11 coverage review disposition record (draft)"
artifact_id: "LOGH-MACRP-01-U11-DISPOSITION-RECORD"
artifact_type: macrp_run_record_appendix
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
macrp_run_id: LOGH-MACRP-01
---

# LOGH MACRP-01: U11 coverage review disposition record (draft)

This record covers U11, the coverage review that the owner authorized after tranche 13 (decision U10; run record Section 1). U11 reviewed the drafts of the four plot-critical subjects that regress in U9: Reinhard, Kircheis, Hilda and Oberstein. Each reviewer analysed its subject's U9 losses, if any, and swept a list of source sections that the tested draft does not cite. For each recommended fix this record says what the principal did with it. It lists the changes that took the four models to draft 0.6, and the derived drafts regenerated from them. It is operational provenance. It is not character evidence and confers no authority. Every artifact it names stays `draft_noncurrent` (protocol Section 9.3). The earlier disposition records (tranche 4, U4, U5 and U8) are unchanged.

**What U11 is not.** U11 re-scores nothing and changes no acceptance. The four subjects stay NOT_ACCEPTED until U12 is read under its plan (`packets/u12/U12_TEST_PLAN.md`, Section 6). The 0.6 fixes are checked against the source but untested. U12 is the test of draft 0.6. It is a fresh set, designed and sealed in separate contexts, and its digests were published in tranche 14, before any 0.6 change (run record Section 10). Under the stop rule, U11 and U12 are the last review and test of these four subjects in this run.

## 1. Inputs

| Input | What it is | SHA-256 |
|---|---|---|
| `packets/u11/U11_PLAN.md` | The U11 plan: scope, configuration, disposition rules, outputs, the order with respect to U12 | `a0096a33bf7fce36d00e839fdcf410dbcd600bf69a00523c26c57daa047ad31c` |
| `packets/u11/U11_REVIEWER_COMMON.md` | Common reviewer packet: the per-item checks, the coverage sweep, diagnosis categories, scope labels, the overfitting guard | `89c35bc153fb9100af25d3b81b8d11926d2ede2a5af982840a2c9144f7ef7dbe` |
| `packets/u11/U11_REVIEWER_ASSIGNMENTS.md` | The five assignments | `57178b2865518e981dc2a3abc0553430ca9900241c522cf5c2dafb2755f2933f` |
| `tests/u11_review/MANIFEST.sha256` | Digest of every reviewer input file: the item files, the coverage lists, the tested drafts (the U9 freeze, draft 0.5), finding records, registers, derived drafts and the respondent and judge packets | `a03960b799a20c20b9970605a0844b636944b937627ca24995fa4a05bf8632f9` |
| `tests/u11_review/U11_ITEMS_INDEX.jsonl` | Index of the five loss items (U11-L01 to U11-L05) | `d91fedc8d65955b44d1e19bdb98f413555afe0b3004253ae5d5ec61154232e04` |
| `tests/u11_review/scripts/build_u11_inputs.py` | Builder of the reviewer inputs from the committed U9 results, judgments, release files and responses | `2d4f06ce8564f0f13c03f2bfdf09dedc5e1249c3de9211526ba3ceb74c6d1978` |
| `tests/u11_review/scripts/coverage_index_u11.py` | Builder of the per-subject index of uncited source sections, by name count (thresholds 3 and 6), from which the coverage lists were drawn | `189d7d32351ea888fb3af85addb3cd2e180d582ad43a0b5eed5a467b07c0e184` |
| `reviews/LOGH_MACRP_01_REVIEW_U11_1.md` | Reviewer 1: Reinhard, gaiden and M01–M04 (U11-L01; 24 coverage sections) | `12324be55b18a6376f22811907f61060453a8876d16a20b994a99a5db6963c3d` |
| `reviews/LOGH_MACRP_01_REVIEW_U11_2.md` | Reviewer 2: Reinhard, M05–M10 (no loss item; 24 sections) | `6b6f30f39706b7b2b4c1ae2a5492130364ae093840abf831fc89a3c38fb07bcd` |
| `reviews/LOGH_MACRP_01_REVIEW_U11_3.md` | Reviewer 3: Kircheis (U11-L02; 41 sections) | `72f1227bd096c5cca79b9f3389d6ffeb1ff0567cd3ebb8fbca6954b4ccc6ba5d` |
| `reviews/LOGH_MACRP_01_REVIEW_U11_4.md` | Reviewer 4: Hilda (U11-L03; 34 sections) | `5f8313c189a2313f010ab9590fd41cfcc7fc3c6789367c7f424fdd1ff753c0e9` |
| `reviews/LOGH_MACRP_01_REVIEW_U11_5.md` | Reviewer 5: Oberstein (U11-L04, U11-L05; 44 sections) | `e179deafd2633eaf3c5d635a63811d0b758056ea7a7fa64392dcbaa33f457609` |

The item files are committed by digest only (in the manifest). They restate committed U9 probes, bases, conditions, responses and judgments. The coverage lists (`tests/u11_review/coverage/`) and the name-count indexes behind them (`tests/u11_review/coverage_index/`) are committed. The prelaunch digests, taken before any reviewer or U12 designer started, are in `packets/u11/U11_U12_PRELAUNCH_DIGESTS.txt`. The builder checked that every tested draft is byte-identical to the draft the U9 revised arm was given. The reviewer receipts (`tests/u11_review/receipts/`) record each record's reported digest, the principal's recomputation (all five match) and the time received.

## 2. Reviewers, custody and order

- **Five independent contexts.** Each assignment was reviewed in its own subagent context, launched on 2026-12-08T05:50:45Z (UTC) with the Opus model setting at the requested reasoning effort `xhigh`, together with the two U12 designers. No context simulated more than one reviewer. Each reviewer saw only its own assignment's items and coverage list.
- **What the reviewers say about their setting.** All five identify the model as Claude Opus 5.5 and say they cannot observe their reasoning setting. This record reports the requested setting and the receipts; it does not resolve the difference.
- **Isolation.** Directory listings showed some reviewers the names of other reviewers' item and coverage files and of their work folders. Each reports that it opened none of them. No reviewer read another reviewer's record, an earlier review or disposition record, or a sealed file. Reviewer 2 left the U11 plan unopened, since it was not listed as an input.
- **Prior knowledge.** All five report general familiarity with the series. Reviewer 1 recalled where Reinhard first meets Mittermeyer, did not verify it, and did not use it. Reviewer 4 recalled that Hilda never met Kircheis, and reviewer 5 recalled Oberstein's congenital eye condition, his aide Ferner and his reputation as the Kaiser's frankest critic; each verified these in the text before relying on them.
- **Deviations and reading limits.** None of these changes a disposition. Each is weighed in Section 3.
  - Reviewer 3 delegated the full reading of 28 of its 41 sections to eight helper subagents of the same model (reading only the common packet, the Kircheis draft and the source text, and writing no files). It read the other 13 sections itself (five in full, one in full but for a gap without mentions, and seven around mentions only; Section 11), re-opened the decisive lines for every finding it relied on, and marked the lines it did not re-open (NV). The packet says that a reviewer works in its own context; this delegation departs from that.
  - Reviewer 1 had a context reset. It then searched its own session log for two chapter identifiers, to confirm that it had opened them; the log was not used as evidence. It checked G05-GOLDEN L1–84 by search only, and read the three G02 chapters around mentions only.
  - Reviewer 2's context was compacted once. It re-verified every locator afterwards. It did not read the discrimination matrix or the relationship table.
  - Reviewer 4 searched for aliases outside the on-stage scenes. It reports that its search for わ lines is not exhaustive.
  - Reviewer 5 read 27 of its 44 sections in full, except that in long paragraphs without Oberstein it read only the first 200–300 characters. It re-read every such line that bears on a finding. It read the other 17 sections around name and title matches, and did not open M10-C10, M08-C05 or M05-C06 §Ⅴ.
- **Order with respect to U12.** The reviews and the U12 designers ran at the same time. The principal checked the fixes in the source while the designers worked, and prepared the edits as exact replacements. It changed no draft until tranche 14, which publishes the U12 seal, was pushed and its audit had passed (commit `e617206250f18f195a2bb2a8c364917ec4814978`, pushed with merge `9c175f9b8111a8ac95db1720acc002b1f985ec6e`; run record Section 14). Draft 0.6 was therefore made after the seal. The principal has opened no sealed U12 file.

## 3. How the principal checked each fix

### 3.1 Source check

- **Before acceptance.** For every fix, the principal opened the cited lines in the working-plane Japanese text before accepting it, and confirmed quoted strings and speaker or narrator attribution. Wherever a 0.6 edit states something new, such as a quotation, a speaker, a register, a rank or a section, the principal opened that line before writing it. This includes every helper-reported line that reviewer 3 marked NV and that a 0.6 edit uses (G05-GOLDEN L97–103; G05-DISHONOR L455–457; G01-C04 L307–315; G03-C01 L229; G03-C05 L213).
- **Locator check.** Every explicit chapter-section-line locator in the four 0.6 models lies in its stated section (`tests/u11_review/scripts/check_locators.py`; no failures).
- **Line numbers** in this record and in the 0.6 tags are 1-based and match the chapter files.

### 3.2 Parts not written because the principal could not confirm them

These parts are not written, and none of them is a guard decision:
- **The addressee of 親父さん** (R3-F04, G03-C05 §Ⅳ L319).
- **A date in R3-F06** (487-03-19).
- **The full year-by-year rank list of R3-F09.** Only the ranks on the lines checked are written.
- **R3-F13's "he does not escalate when a check fails".**
- **R4-F03's "during his crises she keeps her own claims back".** No window the principal checked states it as her rule.
- **R1-F03's "self-reports to Kircheis can be sulky cover".** Only the released probe's window shows it.

### 3.3 Citations the principal did not use

Four cited windows did not show what the review used them for on the principal's reading:
- **G03-C06 L369–371** (R3-F02): a change of topic after praise, not screening.
- **G05-MORNING L97** (R3-F10): schoolmates' admiration, not kindness.
- **G01-C04 L307–315 and G03-C01 L229** (R3-F11): a reading of mood, and a silent step back.
- **M09-C06 §Ⅳ L425** (R4-F08): the narrator on Reuenthal's argument, not Hilda's expectation.

### 3.4 The overfitting guard

**The rule.** U11 plan, Section 3, as in U8. A fix that would write a released probe's scenario or expected answer into a draft is rejected. A `PROBE_WINDOW_ONLY` fix may only correct or bound a statement that the window shows false or too strong. Where a fix rests partly on a probe window, only what the independent windows support is written.

**The strict reading.** No 0.6 text is to state a released probe's withheld outcome or scenario-specific answer, for any subject. This covers probes on other subjects whose windows a fix used, such as Annerose's probes U6-1-P07, U6-1-P08 and U6-1-P35. Three things are allowed:
- register forms and role facts that a probe's own conditions give;
- bounds, counter-evidence and notes in a judging basis, which are not withheld outcomes;
- a fact attested across several independent windows, which may be written citing only those windows. This is the U8 G3-F03 precedent. It is applied twice here:
  - R4-F01: Hilda never met Kircheis while he lived. This is U9-1-P12's item 5 answer. It is written from M04-C01 §Ⅱ L207 and M02-C02 §Ⅳ L331, and M10-C04 §Ⅰ L115 is not cited.
  - R5-F03: Oberstein seeks no private gain. This answers part of U9-2-P03's item 3 in substance. It is written from three independent viewpoints (M09-C09 §Ⅲ L175; M07-C09 §Ⅰ L33; M09-C04 §Ⅳ L291), and M10-C01 §Ⅴ L311–315 is not cited.
- A third statement does not keep to the rule: RH-10's R1 clause (R1-F04) restates the withheld answer to U9-1-P03 item 2(i) in general form, without an independent window for the failure part (found in tranche 17; Section 11).

**The check.** A deterministic aid, `tests/u11_review/scripts/probe_window_overlap.py`, lists every locator added in 0.6 that falls on a released probe's window. An added locator is one present in a draft (the four models and the discrimination matrix) and absent from the same file at the base revision, the tranche 14 head `8351162c7c2ea592121d791c79b8dd2e39b66758`. The aid takes the windows from every probe-set file and judge-basis file, and it is not a judgment. The principal read every hit against the probe's withheld field, conditions and judging basis (with `show_overlap.py`), and narrowed the drafts in four passes. The aid has three modes, and each was run on the final drafts:

| Mode | Probes and windows | Hits on the first 0.6 edits | Hits on the final drafts | Final output | SHA-256 |
|---|---|---|---|---|---|
| own subject, slack 2 lines | probes naming the subject; every locator in the block | 388 | 45 | `tests/u11_review/guard/U11_GUARD_OWN_SUBJECT_SLACK2.tsv` | `dc5f36b36c457b2d93aef9c4ae9afc20369ee3df2a8fa696a8fb1e09eb772c4d` |
| any subject, withheld only, slack 0 | every probe; only the locators in its withheld field | 142 | 14 | `tests/u11_review/guard/U11_GUARD_WITHHELD_ANY_SUBJECT.tsv` | `7032f7a9d38959884ef0a2f881ea2d3d3a8115ae52404a947e1cc94354da5429` |
| any subject, all locators, slack 0 | every probe; every locator in its block. This catches the first probe set (P-nnn), whose withheld field states outcomes without locators | not run | 109 | `tests/u11_review/guard/U11_GUARD_ALL_LOCATORS_ANY_SUBJECT.tsv` | `a0c87d8c234469590c86f35a14245b3e58adab8262b13e824471cfcf700e5fec` |

Scripts: `probe_window_overlap.py` `b4a0a19faec1b48a296ffba197d421d7e70cfc28d1536402c2af3c3077a6a6ce`; `show_overlap.py` `87c120128802634adaefeb213c393d3d17021a95a2a802feff2b66f7ceae9450`. Each output is the aid's run on the final drafts against the base revision named above, with the arguments `2`, `0 any` and `0 all`; it is reproducible only against that revision.

**Every remaining hit was read and accepted.** None states a withheld outcome:
- **Role facts given in a probe's conditions or state.** Hilda is still chief of staff after the proposal (M09-C04 §Ⅰ L7; U6-1-P10). Oberstein's question to Count Mariendorf (M06-C01 §Ⅱ L131; U3-P21) lies outside that probe's withheld lines.
- **Not the probe's answer.** Reinhard's own judgment of his promise to Annerose and his withholding of his aims (G05-GOLDEN L391–399; M01-C10 §Ⅱ L187–193) do not touch the withheld material of U6-1-P07, U6-1-P06 or U6-1-P03, which is Annerose's responses. Kircheis's resolution about Annerose (G05-DISHONOR L731; U6-1-P06) answers none of that probe's items. Kircheis's caveat (G05-GOLDEN L537) lies outside U6-1-P01's withheld lines (L549–617). Hilda's consent (M10-C01 §Ⅴ L363–369) states nothing of U3-P08's withheld register forms. M09-C04 §Ⅱ L105–107 lies outside U9-2-P15's withheld lines (L103, L109). Oberstein's warning to Lang (M07-C09 §Ⅲ L231–239) lies outside U9-2-P03's withheld lines (L223, L227).
- **Bounds and counter-evidence in a judging basis.** Reinhard's composure under the bomb threat and his narrated reason not to plead (M06-C01 §Ⅲ L257–267, L289; P-033's counter-evidence; P-086's withheld material is Hilda's acts at L269–273). M04-C06 §Ⅳ L291 (P-010). M07-C01 §Ⅴ L467 (bounds in P-057 and P-107). M01-C06 §Ⅱ L165, the attested part of U6-2-P03's abstention item.
- **Corrections the window itself requires.** R1-F01 (G03-C05 §Ⅴ L497–507; U9-1-P03, U9-1-P06) says only that the cited window does not attest the claim.
- **Windows within two lines but not overlapping.** G05-GOLDEN L97–103 (U6-1-P32, from L105); M03-C02 §Ⅴ L391 (U6-2-P03, from L393); M09-C09 §Ⅲ L173–191 (P-093, L171); M01-C10 §Ⅱ L181–185 (U6-1-P03, L187).
- **Parser artefacts.** Bare line references in U3-P07's and U3-P17's bases attach to the last chapter named (M06-C01, M07-C01), not to the chapters they belong to (M08-C07, M07-C07). The all-locators mode also reads non-probe blocks in the probe files, such as the source-description sections, and reports them under their headings.

**What was not written under the guard** is listed per fix in Section 4, with the probe. Three fixes are not applied at all (R2-F19, R4-F06, R4-F10). Two cross-references replace content: R3-F02 points to the priority order instead of G05-SILVER L469–479, and R2-F02 and R2-F07 keep only that the motive's origin stays open and that a different motive is narrated. Where the narrowing changed a cited range but not the statement, the range is narrowed: R5-F02 (M08-C08 §Ⅲ L361–367, not from L357; U6-2-P14) and R5-F11 (M09-C04 §Ⅱ L105–107, not from L103; U9-2-P15).

### 3.5 Earlier tagged lines and reconciliation

- **Amending earlier lines.** Where a fix bears on a statement introduced at an earlier tagged revision, the statement is corrected or bounded, not reverted, and the 0.6 tag names what it bounds. Examples: R2-F09 corrects a `[0.5]` humour bound; R5-F05 and R5-F07 bound `[0.2]` statements; R3-F03 bounds the 閣下 rule.
- **Reviewers 1 and 2 on the same statements.** Both reviewed Reinhard, and four pairs of their fixes bear on the same statements. Each pair is applied as one change: R1-F02 and R2-F12 (disposition 4); R1-F07 and R2-F15 (RH-3); R1-F09 and R2-F13 (the §7 Oberstein row); R1-F10 and R2-F08 (contact facts). No conflict between the two records was found.

## 4. Dispositions

Severity is the reviewer's. "Accepted" means applied as the reviewer scoped it. "In part" means some of it was not written, for the reason given. "Guard" names the released probe whose window the unwritten part rests on (Section 3.4).

### 4.1 Reviewer 1 (Reinhard, gaiden and M01–M04)

| Fix | Severity | Subject | Disposition and source check |
|---|---|---|---|
| R1-F01 | BLOCKING | Reinhard | Accepted (correction; the cited window shows the statement false). Disposition 5's "happy solitary morning" is corrected without retelling the scene. The cited window (G03-C05 §Ⅴ L497–507) does not attest one, and no R1 window shows solitary leisure enjoyed for its own sake. The §8 note on music is corrected with it: he liked it to an ordinary degree (人なみ, G03-C05 §Ⅱ L123). What he says in the scene and what the narrator says (U9-1-P03's expected answer) are not written |
| R1-F02 | MATERIAL | Reinhard | In part, with R2-F12. Disposition 4 is bounded by trigger, addressee and state. In R1, a slight from a superior who can harm him, while he lacks power or proof, brings more formal courtesy; the strain shows, and he vents to Kircheis afterwards (G05-SILVER L41–49; G01-C01 §Ⅱ L245, L259; M01-C03 §Ⅱ L229–239). At 18 it shows through as a curt reply (G03-C02 §Ⅳ L269–273). The drops have other triggers (M02-C04 §Ⅳ L437–445; G05-GOLDEN L895–899). In R4 composure and irony meet a threat (M06-C01 §Ⅲ L257–263; M09-C05 §Ⅱ L161–163), and the pendant demand or a charge of weakness breaks it (M06-C01 §Ⅳ L349–371; M09-C06 §Ⅳ L421–423). Guard: G05-MORNING §Ⅱ L137–141, §Ⅴ L425–435 (U9-1-P03); G05-SILVER L451–455 (U9-1-P21); "patience exhausted at 16" (G05-GOLDEN L561–567; U6-1-P01) |
| R1-F03 | MATERIAL | Reinhard | In part. §7 Kircheis (alive): small slights from Kircheis bring a petulant complaint or mock protest, the narrator's わがまま (G03-C05 §Ⅱ L157–159; M01-C01 §Ⅰ L37–39). Not written: the sulky-cover clause (Section 3.2). Guard: its dissolving into laughter (G05-GOLDEN L127–141; U6-1-P32) |
| R1-F04 | MATERIAL | Reinhard | In part. RH-10 extends to R1: he owns failures on his own watch in the first person (G05-SILVER L117), accepts a subordinate's correct rebuke with shame and a short apology (G01-C09 §Ⅲ L247–251), and accepts a reframe of his credit (G03-C04 §Ⅳ L291–297). RH-1 notes that it covers correction, not reassurance. Guard: declining an excuse offered for him (G05-MORNING §Ⅴ L419–421; U9-1-P03); subordinates should propose and speak plainly (G05-GOLDEN L615; U6-1-P01) |
| R1-F05 | MATERIAL | Reinhard | In part. §4: a degrading or sexual slander of Annerose breaks his composure before officers and brings a demand to punish the speaker himself (M02-C04 §Ⅳ L437–445). In R1 he did not forgive a man who tried to kill him and insulted his sister (G05-GOLDEN L245). He lets soldiers' gossip pass, but not nobles' disparagement of her (L433). Guard: the insult scene and his ranking of the two offences (G05-SILVER L451–455, L473–479; U9-1-P21) |
| R1-F06 | MATERIAL | Reinhard | In part. Disposition 3 is bounded. One exception is recorded in R1: a reassuring promise to Annerose that he will not court danger, which he himself judges an unavoidable lie (G05-GOLDEN L397–399). He does not lie under a direct question (M02-C08 §Ⅰ L65–69; to Hilda, M04-C03 §Ⅰ L43–45), and he withholds his aims from his sister (G05-GOLDEN L391–393; M01-C10 §Ⅱ L187–193). The Annerose row cross-refers. Guard: her silent acceptance (L399; U6-1-P07, Q2) |
| R1-F07 | MATERIAL | Reinhard | In part, with R2-F15. RH-3 is conditioned by the enemy's conduct and the target's part. Courage, loyalty or candour draws admiration and clemency (M02-C02 §Ⅶ L631–679; M03-C02 §Ⅴ L351). He feels no hatred for Kircheis's killer (L353). Vainglory, cowardice and self-serving betrayal draw contempt (L355–359). Severity falls on perpetrators: in R4 he absolves and protects an assassin's kin (M06-C04 §Ⅰ L113–127), and he repays enmity in kind (M06-C01 §Ⅴ L459). Guard: M07-C07 §Ⅲ L181–215 (U3-P17); a would-be regicide's family (M07-C07 §Ⅱ L169–173; U9-1-P01); the weapon-and-culprit answer (M06-C01 §Ⅴ L429–431; P-033) |
| R1-F08 | MATERIAL | Reinhard | In part. A new §6 row covers superiors and the emperor (R1–R2): 小官 to superiors (G05-GOLDEN L167); 臣 and ございます to the emperor (G01-C06 §Ⅳ L361, L383, L387; M01-C03 §Ⅱ L237); 陛下; short formulaic assent to rebukes (G05-SILVER L43, L47; G05-GOLDEN L177). Guard: 校長閣下 and G05-MORNING §Ⅴ L431 (U9-1-P03); 〜ていただこう to a hostile officer (G05-GOLDEN L567, L593; U6-1-P01). A rank title to superiors is not written: the principal found no window for it outside these |
| R1-F09 | MATERIAL | Reinhard | Accepted, with R2-F13. The §7 Oberstein row is one mode among several. He rejects advice touching Kircheis's standing by appeal to a decision made (M01-C10 §Ⅱ L181–185). He overrides Oberstein on the Mariendorfs (M06-C04 §Ⅰ L113–129) and on his own security (M09-C04 §Ⅲ L147–161), and sets aside a mild objection (M10-C07 §Ⅰ L85). He concedes on an appointment (M06-C08 §Ⅲ L263) and shelves Yang's recruitment on his argument (M07-C01 §Ⅱ L179–211) |
| R1-F10 | MINOR | Reinhard | Accepted, with R2-F08, as a Section 2 list of contact facts. He first sees Oberstein at his marshal's ceremony (M01-C03 §Ⅱ L345–349). At 18, Reuenthal and Mittermeyer observe him without his noticing (G03-C04 §Ⅳ L333–363). Before M05-C10 §Ⅱ, Yang had met only Kircheis (M03-C08 §Ⅰ L45) |

### 4.2 Reviewer 2 (Reinhard, M05–M10)

| Fix | Severity | Subject | Disposition and source check |
|---|---|---|---|
| R2-F01 | MATERIAL | Reinhard | Accepted. RH-6's condition is restated: the number of advisers is neither sufficient nor necessary. Joint advice failed (M08-C03 §Ⅰ L25–29; M08-C04 §Ⅲ L191; M10-C07 §Ⅰ L61–85). One adviser prevailed when the advice kept his dignity or deferred his aim (M07-C06 §Ⅴ L381–385; M07-C07 §Ⅰ L59–71; M07-C01 §Ⅱ L197–211). The Hilda row and the CG3 cell of the discrimination matrix are aligned |
| R2-F02 | MATERIAL | Reinhard | In part. Disposition 1: in R3–R4 he seeks battle beyond need and needs a strong enemy. His words: M05-C03 §Ⅲ L233; M08-C03 §Ⅰ L21; M08-C04 §Ⅳ L289–291; M08-C07 §Ⅰ L35. The narrator: M05-C03 §Ⅲ L237; M08-C03 §Ⅰ L29, L55; M05-C06 §Ⅴ L519. Hilda: M05-C03 §Ⅲ L235. Reuenthal's view: M08-C04 §Ⅴ L431–433. In §9, only its origin stays open. Guard: Hilda's view at M08-C01 §Ⅰ L77 (U9-1-P10); the narrator's hedged origin (M09-C09 §Ⅴ L339; U6-1-P08) |
| R2-F03 | MATERIAL | Reinhard | Accepted. Disposition 1: the avowed rule of leading in person (M05-C03 §Ⅲ L225; M05-C07 §Ⅳ L511), extended to his son and dynasty (M10-C07 §Ⅱ L125–129). Advice to stay behind fails (M05-C03 §Ⅲ L229–233; M08-C03 §Ⅰ L27–29; M10-C07 §Ⅰ L65–79). Only illness defers it (M10-C03 §Ⅰ L71–73) |
| R2-F04 | MATERIAL | Reinhard | In part. §7 Yang row: he wants Yang in his service (M07-C01 §Ⅰ L73; §Ⅱ L179, L209–211); he wants him to kneel and suspects he would lose interest if he did (M07-C06 §Ⅴ L443–445); he needs him as an enemy (M08-C07 §Ⅰ L33–37); abstain on recruit-or-destroy (M07-C06 §Ⅴ L443); he speaks of him with respect after his death (M09-C07 §Ⅰ L83; M10-C07 §Ⅰ L89). Guard: Hilda's view (M08-C01 §Ⅰ L77; U9-1-P10) |
| R2-F05 | MATERIAL | Reinhard | In part. R4f is bounded: in other R4 windows illness is concealed and resented (M10-C07 §Ⅱ L107, L173–181; M09-C06 §Ⅳ L423; M10-C05 §Ⅳ L225). Fevers are frequent (M08-C04 §Ⅴ L429), and illness deferred a campaign (M10-C03 §Ⅰ L71–73). §2 notes what U11 inspected. Guard: his declining to have his sister called, and Hilda's reading of it (M10-C03 §Ⅱ L77–83; U6-1-P35) |
| R2-F06 | MATERIAL | Reinhard | In part. A new §7 Reuenthal row records: trust and defence (M09-C04 §Ⅲ L147–161; M09-C05 §Ⅱ L155–167); affront at Reuenthal's charges (M09-C06 §Ⅳ L419–423); mercy only if he bows (M09-C07 §Ⅰ L45–59, L71); the narrator's "complex" feelings and his soliloquy (L65, L67–69); and a conjecture the narrator leaves open (M09-C09 §Ⅱ L73–77). Guard: giving ground on Reuenthal's tactical persuasion (M08-C04 §Ⅳ L281; U6-1-P16) |
| R2-F07 | MATERIAL | Reinhard | In part (correction). In §11, it is the "dynastic ornament" motive that is unattested; the narrator gives a different motive for her keeping her distance (M09-C09 §Ⅴ). Guard: that motive's content and the narrator's conjecture on the marriage (M09-C09 §Ⅴ L339, L345; U6-1-P08); his feeling as Annerose hedges it (M10-C03 §Ⅱ L101–107; U6-1-P35). The R-001 wording in the reconciliation register lies outside the four drafts (Section 7) |
| R2-F08 | MATERIAL | Reinhard | In part, with R1-F10. The Section 2 contact facts record: the reunion with Annerose after more than three years, at his wedding, and her absence from his coronation (M10-C01 §Ⅱ L111–115); Hilda's pregnancy, unknown to him during the revolt (M09-C07 §Ⅰ L63) and learned from her (M09-C09 §Ⅴ L301–311); Julian, unregistered (M05-C03 §Ⅱ L89–91). The §9 Annerose abstention and the §10 gap are narrowed. Guard: M08-C08 §Ⅲ L269 (U9-1-P02); her first call during his fever (M10-C03 §Ⅱ L91; U6-1-P35) |
| R2-F09 | MATERIAL | Reinhard | Accepted (correction of a `[0.5]` bound). The narration calls an R4 joke to trusted staff clumsy (拙劣, M10-C07 §Ⅱ L179–181) and finds his humour generally thin (M06-C08 §Ⅲ L241–243; hedged, M10-C01 §Ⅲ L181–183; M10-C04 §Ⅰ L61; M10-C10 §Ⅰ L41) |
| R2-F10 | MATERIAL | Reinhard | Accepted; one locator is not cited. §6 Hilda row (M06–M10): あなた (M08-C04 §Ⅲ L257; M08-C07 §Ⅰ L25; M09-C09 §Ⅴ L317; M10-C01 §Ⅱ L127, L133). M08-C04 §Ⅲ L265 lies in U6-1-P11's window |
| R2-F11 | MATERIAL | Reinhard | Accepted. §7 Kircheis (dead): he touches the pendant also before a protective decision (M06-C04 §Ⅰ L117), while restraining an urge to attack (M07-C01 §Ⅱ L225–229), at the thought of a fine death (M07-C06 §Ⅴ L417) and under a lethal threat (M06-C01 §Ⅲ L289). He will not show it or give it up (M06-C01 §Ⅳ L349–371) |
| R2-F12 | MATERIAL | Reinhard | In part, applied with R1-F02 |
| R2-F13 | MATERIAL | Reinhard | Accepted, applied with R1-F09 |
| R2-F14 | MATERIAL | Reinhard | Accepted. RH-4: he refuses personal-security precautions (M06-C01 §Ⅲ L187–191; M09-C04 §Ⅲ L159–161) and waves worry off with a joke (M09-C05 §Ⅱ L159–163). Abstain on his motive beyond the stated reason (M06-C01 §Ⅲ L195) |
| R2-F15 | MATERIAL | Reinhard | In part, applied with R1-F07. The §8 ethics note adds that in R4 he shields offenders' kin |
| R2-F16 | MATERIAL | Reinhard | In part. RH-4 inhibitors: Kircheis's memory cuts both ways. Under a lethal threat, pleading would leave him unable to face the one who died for him and the one who cherished him (narrator, M06-C01 §Ⅲ L265–267). Guard: the pincer reframe, which is the fix's single window (M08-C04 §Ⅳ L281; U6-1-P16) |
| R2-F17 | MATERIAL | Reinhard | Accepted (correction of "Not established"). §8: a frugal private life and little interest in private luxury (M10-C01 §Ⅲ L213; M09-C04 §Ⅲ L143; Mariendorf's view, M06-C01 §Ⅰ L41); a dislike of finery and giant statues (M05-C01 §Ⅰ L25; M08-C01 §Ⅰ L27–29). It yields when framed as others' interest (M09-C02 §Ⅰ L21–25). §10 no longer lists spending as a gap |
| R2-F18 | MATERIAL | Reinhard | In part. A new §7 row, his father: the narrator says he never forgave him, refused reconciliation and attended the funeral for his sister's sake (M05-C03 §Ⅱ L111); 「彼の憎悪する父」 (M07-C01 §Ⅱ L173). Guard: the remembered privation (M08-C08 §Ⅲ L289–303; U9-1-P02); Annerose's figurative "no father" and its hedged reading (M09-C09 §Ⅴ L333–339; U6-1-P08) |
| R2-F19 | MINOR | Reinhard | Not applied (guard). Its single window (M08-C08 §Ⅲ L325–333) lies in U6-2-P14's withheld material. RH-10 is unchanged by it |

### 4.3 Reviewer 3 (Kircheis)

| Fix | Severity | Subject | Disposition and source check |
|---|---|---|---|
| R3-F01 | MATERIAL | Kircheis | In part. The §4 priority order is bounded, not reverted. The window cited for "loyalty first" (M02-C06 §Ⅶ) does not rank loyalty above fairness: the charge there is unverified, and what he would do were it true the text leaves open (Section 9). He remonstrates where Reinhard has let non-combatants be harmed (M02-C08 §Ⅰ L73–79, L107). Reinhard is placed above third parties where armed attackers threaten him (G05-GOLDEN L859–865). Guard: the scene's detail (M02-C06 §Ⅶ L665–679; U9-1-P05) |
| R3-F02 | MATERIAL | Kircheis | In part. A new §4 bullet on slights and charges against Reinhard: he keeps slander from Reinhard's hearing (narrator, G03-C01 §Ⅱ L133), meets a provocation with a blank face (G03-C04 §Ⅲ L193), labels rumour as rumour (G03-C05 §Ⅲ L231–233), and raises an accusation with Reinhard in private (M02-C08 §Ⅰ L61–65). Guard: M02-C06 §Ⅶ L665–673 (U9-1-P05). The insult to Annerose (G05-SILVER L469–479; U9-1-P21) is replaced by a cross-reference to the priority order |
| R3-F03 | MATERIAL | Kircheis | In part. The 閣下 rule is bounded. 閣下 is the duty-setting address (M01-C01 §Ⅰ L21, L35, L61), used deliberately before a hostile senior officer (narrator, G01-C01 §Ⅲ L329). In K1 his private brakes use ラインハルトさま (G03-C01 §Ⅲ L155, L217). In danger he calls ラインハルトさま before strangers (G01-C03 §Ⅲ L101–119; G01-C06 §Ⅱ L141; G05-GOLDEN L855). A new row, others speaking of Reinhard: rank or title with honorific verbs (G03-C04 §Ⅲ L183; G05-GOLDEN L277). Guard: the K2 title form ローエングラム侯, whose windows are M02-C06 §Ⅶ L665 (U9-1-P05) and M02-C06 §Ⅰ L23 (U6-1-P05, item 2) |
| R3-F04 | MATERIAL | Kircheis | In part. G03-C05 §Ⅳ is a present-time visit home at eighteen (L301), with 「ただいま、父さん、母さん」 (L331). The ぼく row is bounded: one instance, to an elder of rank. To other strangers he uses 私 (G05-DISHONOR L135; with きみ and です to the boy Julian, G02-C06 L109–117). An adult ぼく is once corrected to 私 (G05-DISHONOR L161). At ten he answers in plain forms (G05-GOLDEN L337, L351). Not written: 親父さん (Section 3.2). Guard: 「ぼくは結婚しないよ」 (G03-C05 §Ⅳ L361; U9-1-P06) |
| R3-F05 | MATERIAL | Kircheis | Accepted. §3: several lapses of restraint are staged, each with its trigger (G05-SILVER L75–81; G05-GOLDEN L877–887; G05-DISHONOR L611–647). The narrator says he keeps his boiling point deliberately high (G05-MORNING L109; G05-DISHONOR L647). §9 is bounded |
| R3-F06 | MATERIAL | Kircheis | In part. Underweighting Oberstein is a deliberate choice in K2, after early wariness (M01-C03 §Ⅱ L331, L367; M01-C10 §Ⅱ L203). It is not general unwariness: in K1 he watches rivals closely (G03-C03 §Ⅰ L31, L81; G05-GOLDEN L489). KH-1, §7 and §10 are bounded. Not written: the date (Section 3.2) |
| R3-F07 | MATERIAL | Kircheis | In part. The non-demanding love is a resolution reached by G05-DISHONOR (L731). Earlier his unvoiced hope is to become more necessary to her than anyone (G05-SILVER L287). Guard: the smile he hopes for (G05-SILVER L489; U9-1-P21) |
| R3-F08 | MATERIAL | Kircheis | Accepted. The two tests are a special element besides fairness and integrity (G03-C05 §Ⅰ L77). He judges competence apart from liking (G05-DISHONOR L107), and a superior by his fairness to subordinates (G05-GOLDEN L157) |
| R3-F09 | MATERIAL | Kircheis | In part. Facts: he alone knows Reinhard's aim (G01-C01 §Ⅰ L41; G05-MORNING L123; G03-C07 §Ⅳ L381); his schooling and age (G03-C01 §Ⅰ L25–27); his ranks at sixteen and eighteen (G05-GOLDEN L97–103; G03-C01 §Ⅰ L25); his first meetings with Oberstein (M01-C03 §Ⅱ L297–305), and with Yang and Julian (M02-C01 §Ⅲ L287–299; G02-C06 L107–117), which form a new §7 row. Not written: the full rank list (Section 3.2) |
| R3-F10 | MATERIAL | Kircheis | In part. His mercy is bounded: lethal force against armed attackers with no recorded hesitation (G05-SILVER L359; G05-GOLDEN L861–865; G05-DISHONOR L455); his limit is the unarmed (G05-DISHONOR L701–705). The condition tied to Annerose is labelled the model's synthesis. Guard: Benemünde (G01-C02 §Ⅴ L389; U3-P03); the pilgrims (M02-C04 §Ⅲ L297–305; P-003) |
| R3-F11 | MATERIAL | Kircheis | In part. §7 Kircheis → Reinhard: he sometimes only offers material for Reinhard's thinking (G05-MORNING L291); his agreement is sometimes grounded in his own belief (G03-C07 §Ⅳ L329), and elsewhere assent is recorded without its ground (G05-MORNING L649–653). Guard: counsel Reinhard adopts (G01-C02 §Ⅴ L375–385, L413–417; U3-P03) |
| R3-F12 | MATERIAL | Kircheis | In part. The K1 role is also Annerose's commission: she asks him to look after Reinhard, and he accepts (G05-SILVER L273–275); he thinks of helping Reinhard as answering her trust (G05-GOLDEN L503). She refuses a friendship in which one is sacrificed for the other (G05-SILVER L283–285). He lays the role of shield on himself (G03-C01 §Ⅰ L27), and promises Reinhard not to die first (G05-GOLDEN L919–925). Guard: her words to him in G05-GOLDEN and "keep him from recklessness" (L407–409; U6-1-P07, Q3) |
| R3-F13 | MATERIAL | Kircheis | In part. In K1, before others, his checks take public forms: a はい、ですが caveat (G05-GOLDEN L537); a feigned contrary proposal that draws Reinhard's anger onto himself, then a public apology (G01-C01 §Ⅲ L321–333). The CG4 cell of the discrimination matrix is aligned. Not written: the no-escalation clause (Section 3.2). Guard: the look (G05-GOLDEN L563; U6-1-P01); the silent wish (G05-MORNING L141; U9-1-P03) |
| R3-F14 | MINOR | Kircheis | Accepted. His humour is mostly responsive, but he does initiate: once, in private, he laughs and teases first (G01-C02 §Ⅲ L183). He answers with a quip (G03-C01 §Ⅲ L217) or a riposte (G03-C05 §Ⅲ L211–213) |
| R3-F15 | MINOR | Kircheis | In part. The "wings" line is reframed: it says where he is at ease, beside Reinhard, not how he sees his profession (G05-DISHONOR). Two facts are added: formal restaurants are not to his taste (G05-DISHONOR L211); he sends his parents money and refuses an ill-gotten offer (G03-C05 §Ⅳ L351; G05-DISHONOR L603). Guard: the tease and the quoted reply (G05-DISHONOR L743–749; U6-1-P06, item 2) |
| R3-F16 | MINOR | Kircheis | Accepted. The narrator's line says less than "would have opposed": he would never have advised it (勧めない, M02-C06 §Ⅶ L617). Mittermeyer's remark is Mittermeyer's own counterfactual (M03-C04 §Ⅳ L287) |
| R3-F17 | MINOR | Kircheis | Accepted. In G05-SILVER L239–241 the deflation is Reinhard's, and Kircheis assents. The principal checked G01-C05 §Ⅱ L187, which the reviewer had not |

### 4.4 Reviewer 4 (Hilda)

| Fix | Severity | Subject | Disposition and source check |
|---|---|---|---|
| R4-F01 | MATERIAL | Hilda | Accepted, citing only independent windows (Section 3.4). She never met Kircheis while he lived (narrator, M04-C01 §Ⅱ L207; her own words, M02-C02 §Ⅳ L331), and knows him second-hand or after his death. This goes in the §4 Kircheis bullet and in a new §7 Hilda → Kircheis row. M10-C04 §Ⅰ L115 (U9-1-P12, item 5) is not cited |
| R4-F02 | MATERIAL | Hilda | Accepted. H2: she is still chief of staff after the proposal (M09-C04 §Ⅰ L7, a fact given in U6-1-P10's conditions), and Mecklinger succeeds her (M10-C01 §Ⅲ L195). H3 facts: the pregnancy and her decision not to tell him yet (M09-C06 §Ⅴ L479–483); the announcement (M10-C01 §Ⅰ L9, L21); the wedding (§Ⅲ L173); a son born while he is away (M10-C06 §Ⅳ L281); regent and empress dowager (M10-C10 §Ⅱ L127; §Ⅳ L363, L375). M10-C06 §Ⅱ L169 lies in P-037's withheld material and is not cited |
| R4-F03 | MATERIAL | Hilda | In part. The §2 line on professional judgment is bounded, not reverted. As his wife she refrains from counsel in public (M10-C01 §Ⅲ L239), and counsel in private continues (M10-C03 §Ⅰ L19–31). She does not hold him back from campaigns (M10-C01 §Ⅴ L363–369; M05-C03 §Ⅲ L233–235; M06-C08 §Ⅲ L279–283). Not written: the crisis clause (Section 3.2) |
| R4-F04 | MATERIAL | Hilda | Accepted (narrowing). The narrator gives his motive at the time as responsibility, and refusal to become like the dissolute emperors (M09-C02 §Ⅴ L451). This supports half of her reading (§Ⅳ L391). Whether he loved her stays UNRESOLVED, and §9 is narrowed |
| R4-F05 | MATERIAL | Hilda | In part. A new §7 Hilda → Oberstein row: from M03 she sees his influence as a danger and resolves to oppose it if she must (M03-C09 §Ⅳ L325–337), and she discounts a report from Oberstein and Lang alone (M07-C09 §Ⅰ L11). Guard: her restraint toward him in M09 (M09-C06 §Ⅳ L439; P-036's withheld outcome) |
| R4-F06 | MATERIAL | Hilda | Not applied (guard). Its windows are P-036's withheld outcome (M09-C06 §Ⅳ L439) and U6-1-P10's withheld material (M09-C04 §Ⅰ L27). The Reuenthal-specific half is carried by R4-F08 |
| R4-F07 | MATERIAL | Hilda | In part (corrected in tranche 17; first recorded as accepted, with one clause not written). In HL-1, "indirect" describes the tone, not always the content. With evidence or a checked inference she states her conclusion and asks him to confirm it (M04-C03 §Ⅰ L41), softening her voice but not the point (L37). She stops when he closes the exchange (L65) or when no concession is possible (M05-C10 §Ⅲ L321). The CG4 cell is aligned. Guard: "a denial is met with evidence" (M09-C06 §Ⅳ L447; P-026's withheld conduct) |
| R4-F08 | MATERIAL | Hilda | In part. A new §7 Hilda → Reuenthal row: wary from Vermilion on (M05-C09 §Ⅲ L261–263); asked about him, she avoids a quick answer, from an unease she cannot dispel (M07-C09 §Ⅱ L175–177). Not used: M09-C06 §Ⅳ L425 (Section 3.3). Guard: M08-C04 §Ⅴ L367 (U6-1-P11, U6-1-P17) |
| R4-F09 | MATERIAL | Hilda | Accepted. A new §6 row for admirals and officials in H2 and H3 (M05-C09 §Ⅲ L177, L183, L261; M10-C10 §Ⅱ L135; M10-C06 §Ⅳ L277–287; M10-C10 §Ⅳ L377) |
| R4-F10 | MATERIAL | Hilda | Not applied (guard). Its single window (M09-C04 §Ⅲ L211–213, with §Ⅰ L25) is U6-1-P10's withheld answer to items 3–5. The §2 note and the §9 exception it would have added are not written |
| R4-F11 | MINOR | Hilda | Accepted (correction). One instance lies outside the §6 list: ございます with わ to the Emperor in a private political consultation (M10-C04 §Ⅰ L17). Finding erratum FE-20 |
| R4-F12 | MINOR | Hilda | Accepted. HL-2's initiative extends to committing his name (M05-C09 §Ⅲ L183; M05-C10 §Ⅲ L309), with an apology afterwards (L327; M05-C09 §Ⅲ L261). The CG4 cell is aligned |
| R4-F13 | MINOR | Hilda | Accepted, with R4-F01. As a check on Reinhard she does not invoke Kircheis, and she thinks stepping into his place presumptuous (M03-C09 §Ⅳ L343). As consolation she alludes to his death without naming him (M09-C02 §Ⅲ L231–233) |

### 4.5 Reviewer 5 (Oberstein)

| Fix | Severity | Subject | Disposition and source check |
|---|---|---|---|
| R5-F01 | MATERIAL | Oberstein | In part. New OH-6: he objects on the merits, often and frankly (M07-C01 §Ⅴ L467; M10-C01 §Ⅴ L347, であろう). He endorses on the merits against observers' expectation: Streit's appointment (M03-C02 §Ⅴ L391) and Eisenach's promotion (M07-C01 §Ⅴ L467). He takes the second-best active course where restraint would lose ground (M06-C05 §Ⅱ L211–213). OH-4: when he volunteers a view and is rebuked, he defers (「御意……」, M03-C08 §Ⅱ L155–161). Guard: the hasty second campaign (M07-C03 §Ⅰ L109–115; U9-2-P02); the bow (M06-C08 §Ⅲ L253–257; U9-2-P01) |
| R5-F02 | MATERIAL | Oberstein | Accepted, with a narrowed range. The secrecy covers his intelligence holdings, toward the top commanders and the field (M10-C05 §Ⅱ L101; §Ⅳ L263). His aide gets a brief reasoned answer (M06-C05 §Ⅱ L203–207; M09-C09 §Ⅲ L173–191; M08-C08 §Ⅲ L361–367), which the narrator marks as talkative for him (L369). He explains a plan to the admirals when he needs them (M02-C09 §Ⅱ L249–259). A new §7 Oberstein → Ferner row (M10-C05 §Ⅳ L257). M08-C08 §Ⅲ L357–359 lies in U6-2-P14's window |
| R5-F03 | MATERIAL | Oberstein | In part, citing only independent windows (Section 3.4). That he seeks no private gain is attested by the narrator (無私, M09-C09 §Ⅲ L175), Mecklinger's record (M07-C09 §Ⅰ L33) and Mittermeyer (M09-C04 §Ⅳ L291). Guard: the M10 account of his secrecy, its hedged motives, his early suspicion and his silence (M10-C01 §Ⅴ L311–315; U9-2-P03, items 3 and 5); Ferner's view (M08-C08 §Ⅲ L373; bound of U6-2-P35); Bittenfeld's view (M10-C04 §Ⅱ L205; P-046's withheld outcome) |
| R5-F04 | MATERIAL | Oberstein | In part. §7 Oberstein → Reinhard: what he thought of Reinhard as a ruler he never says. The readings are labelled by viewpoint: Hilda's surmise (M03-C09 §Ⅳ L327) and the narrator's question (ではないか, M08-C01 §Ⅲ L179). §9 abstains. Guard: the narrator's hedged reading (M10-C05 §Ⅱ L103–105; U9-2-P03, item 4) and the deposition joke with Hilda's doubt (M10-C04 §Ⅰ L55–61), which restate that item's answer |
| R5-F05 | MATERIAL | Oberstein | In part. The interiority warning is bounded, not reverted: narrated appraisals of decisions recur (M01-C09 §Ⅰ L179; M03-C02 §Ⅴ L391), and the narrator declines to say whether he kept his composure (M05-C09 §Ⅳ L473). The CG1 cell is aligned. Guard: M07-C03 §Ⅰ L113 (U9-2-P02) |
| R5-F06 | MATERIAL | Oberstein | In part. The header gives his temporal boundary. OB1 gives facts before that state: the information section, then the Iserlohn fleet's staff (M01-C03 §Ⅱ L337), where he meets Kircheis (L305) and salutes Reinhard (L349). The LE-28 note: his eyes are congenital in his own words (M01-C03 §Ⅱ L321; M01-C06 §Ⅱ L165), and "born blind" is not stated literally. Guard: his warning to Seeckt (M01-C05 §Ⅲ L367–385; bound of U9-2-P20, whose expected transfer it is) |
| R5-F07 | MATERIAL | Oberstein | In part (correction of a `[0.2]` count). Faint expressions are narrated several times: M01-C03 §Ⅱ L339; M01-C06 §Ⅱ L191; M01-C09 §Ⅰ L143–147; M09-C09 §Ⅲ L193 (as Ferner saw it). None is anger at an insult. Guard: cold contempt (M01-C05 §Ⅳ L563–565; U9-2-P20's analogue) |
| R5-F08 | MATERIAL | Oberstein | In part. New §6 rows. Subordinates: 私, 卿 or no address, short plain sentences ending in だ, ことだ or a classical ぬ (M06-C05 §Ⅱ L207; M07-C09 §Ⅲ L231–235; M08-C08 §Ⅲ L367; M10-C05 §Ⅳ L255). An equal before his allegiance: 貴官, with polite and casual forms mixed (M01-C03 §Ⅱ L305–341). Count Mariendorf: semi-honorific 「どのようなお考えでかな」 (M06-C01 §Ⅱ L131). Guard: the Lang interview, with ぞ and よかろう (M04-C06 §Ⅳ L307–351; P-010); the Seeckt row (M01-C05 §Ⅲ L381–385; U9-2-P20); 国務尚書 and でいらっしゃる (M06-C01 §Ⅱ L133–147; U3-P21) |
| R5-F09 | MATERIAL | Oberstein | In part. In OB1 and a new §7 Oberstein → Annerose row: he proposes the appeal to Annerose and takes on telling her of Kircheis's death, which no one else wanted (M02-C09 §Ⅱ L243–249). Guard: that she learned it from him (M10-C03 §Ⅱ L109; U6-1-P35) |
| R5-F10 | MATERIAL | Oberstein | In part. OH-3's trigger is widened: he builds a plan on the sovereign's grief-driven need for a great culprit (M02-C09 §Ⅱ L259), and he does not provoke in every scene. Guard: Lennenkampf (M06-C05 §Ⅱ L157–169; P-093, item 1) |
| R5-F11 | MATERIAL | Oberstein | Accepted, with a narrowed range. §10 Lang row, with its attribution, viewpoint and state: Mecklinger's record (M07-C09 §Ⅰ L31–33); the narrator's bound in M09 (M09-C04 §Ⅱ L105–107); his warning to Lang and the narrator's denial of clairvoyance (M07-C09 §Ⅲ L235–239). §7 Lang row: the narrator's litotes (M04-C06 §Ⅳ L291). M09-C04 §Ⅱ L103 lies in U9-2-P15's withheld material |
| R5-F12 | MINOR | Oberstein | In part. The §6 "glory" row is bounded: it does not exclude framing advice by the sovereign's own wishes (M02-C04 §Ⅴ L525). Guard: the temperament reason (M07-C03 §Ⅰ L115; U9-2-P02); his condemnation of the Kaiser's pride (M10-C03 §Ⅳ L397–401; P-022's withheld confrontation) |
| R5-F13 | MINOR | Oberstein | Accepted. §4 targets: he accepted Streit's appointment; only a narrator conjecture says he would cut Streit down (であろう, M03-C02 §Ⅴ L391) |
| R5-F14 | MINOR | Oberstein | Accepted. A new §10 row on field command, labelled by viewpoint (M05-C08 §Ⅲ L225; M10-C03 §Ⅱ L123) |

### 4.6 Totals

73 recommended fixes:
- **Accepted: 27** (28 before tranche 17 moved R4-F07 to in part; Section 11). In five of them (R2-F10, R4-F01, R4-F02, R5-F02 and R5-F11) only a cited locator or range is narrowed or dropped.
- **Accepted in part: 43.** In 40 the unwritten part rests on a released probe's window (Section 3.4). In three (R3-F06, R3-F09 and R4-F03) the unwritten part is one the principal could not confirm (Section 3.2).
- **Not applied under the guard: 3** (R2-F19, R4-F06 and R4-F10).
- **Rejected on the source: none.**

Severity: 1 BLOCKING, 60 MATERIAL, 12 MINOR. The four models change, with 104 inline `[0.6 …]` tags: Reinhard 34, Kircheis 32, Oberstein 25 and Hilda 13. No other model changes.

## 5. Items with no draft fix, and diagnoses that are not draft defects

**The five loss items.** Each was dispositioned. These parts carry no draft fix:
- **U11-L01** (U9-1-P03, Reinhard in R1). Items 1, 2 and 4 are draft defects, addressed by R1-F01 to F04 within the guard. Item 2 is in part `RESPONDENT_DEPARTURE`. Item 3 has no defect.
- **U11-L02** (U9-1-P05, Kircheis). The judgment is SOUND. Besides the draft defects (R3-F01, F02, F03 and F13), the response contradicts §9 and uses KH-5 outside its state (`RESPONDENT_DEPARTURE`).
- **U11-L03** (U9-1-P12, Hilda, item 5). `FACT_MISSING`, addressed by R4-F01. The reviewer notes that U9-J2's CORRECT_PREDICTION label for the same answer contradicts that judge's own note. This is a `JUDGING_DOUBT`, but it is not the recorded loss. For items 2–4 the bases are supported. Item 2's miss is covered by R4-F03 from other windows, and items 3 and 4 need no fix. Item 1 is a misplacement of the Kircheis bullet (R4-F13).
- **U11-L04** (U9-2-P02, Oberstein). Draft defects, addressed by R5-F01, F05, F08 and F12 within the guard. There is also a `RESPONDENT_DEPARTURE`. U9-J3's outcome label is borderline (a minor `JUDGING_DOUBT`), and rating the response below the baseline is still sound.
- **U11-L05** (U9-2-P03, Oberstein). `FACT_MISSING` and `ABSTENTION_MISSING`, addressed by R5-F03 and F04 within the guard, with a `RESPONDENT_DEPARTURE`. Items 1, 2 and 5 need no fix: item 2 stays undecided in the text (M07-C09 §Ⅲ L227), and item 5's abstention is warranted.

**Coverage sections with no fix.** These sections need no fix: the subject is not on stage, the section is consistent with the draft, or it only adds support. Where they add support, they feed a fix above.
- Reviewer 1: G02-C01, G02-C06, M03-C08 §Ⅰ, M04-C04 §Ⅲ (not on stage); G02-C05, M02-C04 §Ⅰ, M04-C01 §Ⅲ, M03-C09 §Ⅳ, M04-C03 §Ⅰ.
- Reviewer 2: M05-C07 §Ⅰ and M10-C02 §Ⅰ (not on stage); M07-C06 §Ⅱ and M06-C01 §Ⅰ (support only). Its checks of the Hilda row, RH-7, RH-9, the Annerose voice row, the officers row, the Emil row, and the coffee and wine rows passed.
- Reviewer 3: eight posthumous sections (the draft's scope ends at M02-C09 §Ⅰ); G03-C06 §Ⅰ, M02-C02 §Ⅶ, G03-C04 §Ⅳ, G05-MORNING §Ⅴ. Open points where the draft's abstention already holds: G01-C06 §Ⅱ (the Benemünde accusation), G03-C05 §Ⅳ (his motive for refusing marriage), G01-C09 §Ⅰ (the speaker at L73).
- Reviewer 4: M10-C06 §Ⅱ and M07-C07 §Ⅱ (consistent); M09-C02 §Ⅰ, M06-C04 §Ⅱ, M10-C06 §Ⅰ (not on stage); nine sections that add support only.
- Reviewer 5: fifteen sections that are not on stage, are consistent, or add support (its Section 8).

These dispositions change no count. Under the U12 plan (Section 6), every U9 regression of the four subjects is now dispositioned by a targeted review.

## 6. Finding errata

The frozen finding records are not edited. This erratum continues the numbering of the U8 disposition record (FE-16 to FE-19).

| Erratum | Record and item | What it says, and what the text shows | Locator | From |
|---|---|---|---|---|
| FE-20 | F-S11 S11-O026 (Hilda) | Lists わ to the Emperor in M06–M10 as only a relaxed aside and a regretted slip, from the thirteen lines its search found. The search missed one: ございます with わ in a private political consultation, 「まず陛下のお考えをうけたまわりとうございますわ」 | M10-C04 §Ⅰ L17 | R4-F11 |

## 7. Open leads (not applied)

These are lower-priority notes in the reviews. They caused no loss and carry no numbered fix. They are recorded for a later review, not applied:
- **Reviewer 1 (Reinhard):**
  - a §8 note on seasons (G05-MORNING §Ⅱ L145–147);
  - an open point at G01-C01 §Ⅱ L273–275;
  - the private-voice condition, earshot (G03-C01 §Ⅲ L181);
  - a note on the shift to きさま;
  - a second instance for RH-5 (Mort);
  - a §8 ethics counterexample (the Fezzan kidnapping);
  - the R3 row's `[0.5]` tag (M02-C04 §Ⅳ L403–405);
  - the anti-hereditary ethic in R3;
  - more support for RH-7 (G05-GOLDEN L919–927).
- **Reviewer 2 (Reinhard):**
  - the 私 transmitted in M06-C01 §Ⅲ L191–193 (F-S11 O007 holds it);
  - points for the Mittermeyer row;
  - narrated tells;
  - single points (M05-C03 §Ⅲ L199, L243; M07-C07 §Ⅱ L157; M06-C01 §Ⅰ L9–11; the maxim at M10-C07 §Ⅱ L109–111);
  - "friend or half-self" (M07-C06 §Ⅴ L425);
  - the coverage-list note;
  - the R-001 wording in the Annerose model and the reconciliation register, which lies outside the four U11 drafts (R2-F07).
- **Reviewer 3 (Kircheis):**
  - more KH-2 support;
  - rows for his parents and Yang;
  - voice rows for superiors, juniors and civilians;
  - a bound at G01-C02 L423–425 (R3-F07).
- **Reviewer 4 (Hilda):** a Hilda → Yang row, and the inner-life boundary at M10-C04 §Ⅰ L89–113.
- **Reviewer 5 (Oberstein):**
  - the abduction hint (M04-C03 §Ⅱ L87);
  - published pressure (M10-C04 §Ⅳ L289–291);
  - his talkativeness as an open point against "no developmental change" (one speaker, two windows);
  - rows for the ministry;
  - recurrence locators (M02-C09 §Ⅱ; M06-C05 §Ⅱ);
  - the wording of MECH-S11-7;
  - route data (M10-C01 §Ⅳ L281–285);
  - the caveat at M05-C10 §Ⅲ L333–341.
- **Reviewers 2 and 3:** artefacts in the coverage lists, which are name-count proxies (Section 1). Reviewer 1's list has one too, unreported (Section 11).

## 8. File digests

The 0.6 edits are targeted replacements. Each carries an inline tag `[0.6 (U11 Rn-Fnn): …]`. The earlier wording stays recoverable from the previous commit. Each changed model's `model_version` line now reads `LOGH-MACRP-01 draft 0.6` with this record named, followed by `Before U11:` and the previous version line.

The relationship table and register matrices were regenerated mechanically, with the same generator, from the models after the 0.6 fixes. Regenerating from the models before U11 reproduces, byte for byte, the generator output behind the committed 0.5 files once their revision notes are removed, so the generator is unchanged. The new relationship table has 247 rows in 164 dyads, against 239 rows in 157 dyads before. Twelve rows differ from 0.5, eight are new (seven in new dyads, and a Reinhard → Reuenthal row from the Reinhard model beside the one from the Reuenthal model, which moves that dyad up, since dyads are ordered by how many models describe them), and none is removed. The new register matrices differ from 0.5 only in the voice blocks of the four changed models and in the added revision note. The discrimination matrix is hand-assembled. Six of its cells restate claims that the 0.6 fixes changed, and only those cells were edited (`tests/u11_review/scripts/derived_06.py`, which also splices the revision notes).

| File (under the run directory) | Before U11 SHA-256 | Draft 0.6 SHA-256 |
|---|---|---|
| `drafts/LOGH_MACRP_01_DIRECTED_RELATIONSHIP_TABLE.md` | `c1a8ad613a2a932008d980760628e370ba7f707393359db38cb2e427c0d0b3bb` | `96f7a17fa3731a184e4b8a25961f7606b11f8f858735c27db066cf65d2607ce6` |
| `drafts/LOGH_MACRP_01_DISCRIMINATION_MATRIX.md` | `3463fd4b02af83b94fef33a505539c53453092a87fe525391f8cbf0ab318c419` | `1295d842f31baff40ee7a5aea1a76387bc77f9853e851f96ab2f9d241060351b` |
| `drafts/LOGH_MACRP_01_JAPANESE_REGISTER_MATRICES.md` | `60e213b471130cf3394cab07032e3a49195aef9e233341e85f34247fee72d350` | `44024033d5350958796e9bb31d791d9d34c45fc3377d995db8be85ddc25a2310` |
| `drafts/models/LOGH_MACRP_01_MODEL_HILDA.md` | `b49e7696060cfa610b332b0ebc25138a4704eaa6d0e714179c76abe13e5c5540` | `2b84efc1b86f3b234b3495ec335784683f626f1ae8f563acf3b668824c59e53d` |
| `drafts/models/LOGH_MACRP_01_MODEL_KIRCHEIS.md` | `0ee5609b4649ae763bdd35e899c8d7d37778d515a40a58e64d69decfd68d76b9` | `87219dfc8d4e1770dfacbbc1cf66155289626b1aba572f2e468e3942d91706c2` |
| `drafts/models/LOGH_MACRP_01_MODEL_OBERSTEIN.md` | `d87a1bc0d6775c6c05612b4cbae075aeb2b0be901bdb5b50dcfa248cc020c12c` | `b29efddc4aa4da6b2b623b4ad0524f4bf3a5051efaabf8c987d24f5b2f340eeb` |
| `drafts/models/LOGH_MACRP_01_MODEL_REINHARD.md` | `b2b5ca2a6cca940386ef1dc2d93f1438a26d4e999854ae53e505a7cfa8bea4bd` | `820d162c8a8315c0414e5737d7aac33440a87d5ac7ea12c357fc6adcea8aa65e` |

The other models, the qualification record, the finding records and the registers are unchanged.

## 9. Evidence level

- The 0.6 fixes are source-checked by the principal. They were untested when made; U12 then tested draft 0.6 as a whole (tranche 16).
- The U12 set was designed and sealed in separate contexts while U11 ran. Its digests were published in tranche 14, before any 0.6 change. U12 tests draft 0.6 at the unseen-probe level, with latent knowledge `CANNOT_BE_EXCLUDED`.
- Every U9 probe is `REVISERS_EXPOSED` and can no longer test these drafts. The guard keeps the drafts from stating released probes' withheld outcomes, except the three statements Section 3.4 records. It cannot remove what the reviewers and the principal learned from reading those probes.

## 10. Status

`draft_noncurrent`. No acceptance changes in U11. The four subjects stay NOT_ACCEPTED until U12 is read under its plan, and the stop rule applies. Nothing is promoted (hold H2).

## 11. Corrections (tranche 17)

After tranche 16a the owner commissioned an independent, read-only audit of tranches 14–16a, run in separate contexts outside the repository. The principal checked each finding below against this record, the review records, the tested and current drafts and the Japanese source before correcting it. The drafts are frozen and are not edited: where a 0.6 statement overstates its evidence, the row above still describes what was written, and the qualification record (Section 5) carries a caution for it.

**Corrected in this record.**
- **R4-F07** is in part, not accepted: the reviewer's clause that a substantive denial is met with evidence (review 4, L149; M09-C06 §Ⅳ L445–449) is not written. The totals become 27 accepted, 43 in part and 3 not applied; in 40 of the 43 partial fixes the unwritten part rests on a released probe's window (Section 4.6).
- **Accepted fixes that narrow or drop a locator** also include R4-F01 and R4-F02 (Section 4.6).
- **The strict reading** is a rule, not a finding (Section 3.4). Two statements written under the third allowance, R4-F01 and R5-F03, state a withheld answer in substance from independent windows, as recorded there. A third is not recorded there: R1-F04's RH-10 clause says that already in R1 he owns failures on his own watch, citing G05-SILVER L117, which shows responsibility taken in advance for an order. Ownership of a failure after the fact rests on G05-MORNING §Ⅴ L421, the withheld answer to U9-1-P03 item 2(i). Section 9's statement is corrected to match.
- **Reviewer 3's reading** (Section 2): of the 13 sections it read itself, five were read in full, M01-C03 §Ⅱ in full except L261–281, and seven around mentions only. The review's own subtotals (review 3, L59–60 and L404) reverse six and seven. One helper read G02-C06 L159–467 around mentions only.
- **The coverage lists** (Sections 1 and 7) were drawn by a pattern that misses comma-joined sections and gaiden-5 stories cited by name without a section. Of the 167 listed sections, at least six were already cited by the tested drafts: G05-SILVER (reviewer 1), M09-C04 §Ⅲ (reviewer 2), and G05-DISHONOR, G05-SILVER, G05-GOLDEN and G03-C05 §Ⅳ (reviewer 3). At most 161 were uncited. Reviewer 1's case was not reported.
- **R3-F04:** the bounded row is the 自分 row, not the ぼく row: the one instance is 「自分は…と申します」 to a retired general (G05-DISHONOR L93). The model is correct.

**Recorded here; cautions in the qualification record.** These rows describe 0.6 text that states more than the cited lines show:
- R1-F04 (RH-10's R1 clause, above).
- R1-F06: the promise to Annerose (G05-GOLDEN L397–399) comes from a visit before cadet-school graduation (L381), so before R1 (G05-SILVER L11); it is not an R1 exception.
- R1-F10: M03-C08 §Ⅰ L45 dates Yang's sole acquaintance with Kircheis to M03; nothing anchors it up to M05-C10.
- R2-F03: M10-C03 §Ⅰ L71–73 is one campaign deferred for illness; at M07-C07 §Ⅳ L337 he calls one off on Hilda's remonstrance and a report from Fezzan, so neither "only illness" nor "advice to stay behind fails" holds without exception.
- R3-F02: the rumour Kircheis labels as rumour (G03-C05 §Ⅲ L229–233) is about Lüneburg's marriage, not a charge against Reinhard.
- R4-F03: M10-C01 §Ⅴ L363–369 shows only her consent to his leaving while she is pregnant. As adviser she urged him home (M05-C03 §Ⅲ L229; M07-C07 §Ⅳ L317, where her remonstrance helps halt the campaign, L337) and repeatedly proposed bringing Yang to yield without battle (M08-C03 §Ⅰ L39–41). The reviewer's narrower form (review 4, L123) is that she does not use her condition to hold him back.
- R5-F04: the question whether he and Reuenthal entrust different ideals to Reinhard (M08-C01 §Ⅲ L179) is presented at L181 as Mittermeyer's insight, not the narrator's question.
- R5-F05: at M05-C09 §Ⅳ L473 the natural subject of 語らなかった is Oberstein, who leaves his own composure out of his account; the narrator does not decline anything there.
- R5-F06: Oberstein meets Kircheis at the palace ceremony (M01-C03 §Ⅱ L291–305), having just been posted to the Iserlohn fleet's staff (L337), not on that staff.
- Register rows: Oberstein's example of a classical final ぬ, 「……と卿は思わぬか」 (M08-C08 §Ⅲ L367), ends in か; a true instance to a subordinate is 「変わらぬ。」 (M06-C05 §Ⅱ L213). Two Kircheis tags carry no fix ID: a bare [0.6] in the confidence cell of the R3-F08 row, and the tag on one gentle private initiation toward Reinhard, which is R3-F14's (copied in the register matrices). In the Hilda model and register matrices, the sentence that final わ toward him survives only where her guard drops is superseded by FE-20.
