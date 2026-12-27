---
title: "LOGH MACRP-01 review disposition record (draft)"
artifact_id: "LOGH-MACRP-01-REVIEW-DISPOSITION-RECORD"
artifact_type: macrp_run_record_appendix
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
macrp_run_id: LOGH-MACRP-01
---

# LOGH MACRP-01: review disposition record (draft)

This record says what the principal did with each finding of the two independent reviews (protocol Section 10.1), and lists the changes that turned the draft models from version 0.1 into version 0.2. It is operational provenance. It is not character evidence and confers no authority; every artifact it names stays `draft_noncurrent` (hold H2).

## 1. Inputs

| Input | What it is | SHA-256 |
|---|---|---|
| `reviews/LOGH_MACRP_01_REVIEW_A.md` | Reviewer A, source fidelity (separate context) | `cbc9d64ab6fb88b9e538e719913624e5155ba8a5f2e42f79e67ae600b31ad32a` (working-plane bytes, before front matter) |
| `reviews/LOGH_MACRP_01_REVIEW_B.md` | Reviewer B, adversarial (separate context) | `9461c4a02da13dd9f221bdeec6a05fafe477fcee16117880dbddf71b3cab11ea` (same) |
| Draft 0.1 | The 52 models and the cross-character drafts as committed in tranche 3 (commit `55e3b532d3964f75bb216cd44cc0a17a62117965`) | Per file in Section 6 |

The reviewers read the tranche 3 drafts, the frozen findings and the Japanese source text. Neither saw a probe, a response or a judgment.

## 2. How the principal checked each finding

- **Every quotation was checked in the source.** Before accepting a finding, the principal opened the cited lines in the working-plane Japanese text and confirmed each quoted string verbatim, with its speaker or narrator. No finding was accepted on the reviewer's word alone.
- **Line numbers.** Reviewer A cites 1-based line numbers. Reviewer B's line numbers are one lower than the 1-based numbers in the same chapter files, because its tool did not count the header line. Locators in this record and in the 0.2 drafts are 1-based, at section level where a section exists.
- **Scope of the check.** The principal checked the passages the reviews name, and read further only where a fix needed the surrounding scene. No new sampling was done, so the reviews' sampling limits (Section 8) still apply.
- **What drove the fixes.** Only the two reviews. The reviews preceded the test results. When the fixes were applied, the principal had verified the receipts of judges J1 and J3, including J1's basis-issue flag on P-119. The receipt script extracts those flags; the principal had read no judgment beyond them. No fix was chosen or worded from a test outcome.
- **Frozen models.** No fix touches the nine models hashed before the Supplement 1 hand-back (run record Section 6). Their hashes were re-verified after the fixes.

## 3. Reviewer A dispositions

Reviewer A recommended thirteen targeted fixes (its Section 10). All thirteen are accepted.

| Fix | Ties in Review A | Disposition | Where applied |
|---|---|---|---|
| F1 | Item 50; L1 | **Fixed.** The futility analysis at M04-C04 §Ⅴ is Schneider's. Merkatz concedes in part and defers; his acceptance is narrated later (M04-C05 §Ⅳ), and the defection is presented as forced (M04-C07 §Ⅰ). The obligation-over-analysis core keeps its other support. | MODEL_MERKATZ (three edits) |
| F2 | C4; L2 | **Fixed.** Mittermeyer's remark answers the Fezzan bombing (M08-C01 §Ⅱ L93; §Ⅲ L169), not the Kümmel plot. It is removed from the Kümmel compact. The error comes from the frozen finding: erratum FE-01. | COMPACT_KUMMEL |
| F3 | Item 18; X9; L4 | **Fixed.** JH-6 is split: the "ornament" line (M08-C06 §Ⅴ); the narrator's M09 framing, which calls his assessment objective rather than self-derision (「自嘲ではなく、客観的な認識」, M09-C01 §Ⅱ); and the hedged M10-C04 §Ⅳ passage. Only the M10 passage carries a narrator diagnosis. | MODEL_JULIAN; matrix CG3 |
| F4 | Item 58; L3 | **Fixed.** The M04 out-play predates the terminal-illness state; it is removed from RUH-6 as that rule's error. | MODEL_RUBINSKY |
| F5 | X1; X2 | **Fixed.** CG1 and CG5 Oberstein humour cells now match the model (dry definitional wit; no laughter). | Matrix CG1, CG5 |
| F6 | X10; X11 | **Fixed.** CG4 cells for FR-1 (a bereavement rule) and KH-5 (resignation, not initiative) are marked as gaps. | Matrix CG4 |
| F7 | Item 31; L5 | **Fixed.** "Childish" is Reuenthal's own admission (M07-C01 §Ⅰ). | MODEL_REUENTHAL |
| F8 | Item 39; L6 | **Fixed.** One layer is Bucock's stated 正論; the other is represented thought (内心). | MODEL_BUCOCK |
| F9 | C12; L7 | **Fixed.** The narrator says Reinhard moved Lennenkamp to block the MP major (G05-GOLDEN). "Procedural fairness" now rests on Kircheis's appraisal and Lennenkamp's words. | COMPACT_LENNENKAMP (two edits) |
| F10 | Items 1, 3, 17, 60; V31; X3 | **Fixed (five bounds).** RH-6 bounded to war and Yang decisions. Reinhard's "low appetite" bounded to carnal desire (G03-C05 §Ⅱ). Julian's rejection reading made momentary. SKH-4's acceptance marked as not shown. Oberstein's emotional levers made instrumental, never an appeal from his own feeling. | MODEL_REINHARD, MODEL_JULIAN, MODEL_SCHONKOPF, MODEL_OBERSTEIN; matrix CG5; register matrices (regenerated) |
| F11 | V6; V16; L9 | **Fixed.** ジーク is Annerose's vocative. Kircheis's dying self-reference (M02-C09 §Ⅰ) is the single exception. | MODEL_REINHARD, MODEL_KIRCHEIS, MODEL_ANNEROSE |
| F12 | C2 | **Fixed.** The Fork compact's basis gains F-S08 O035. | COMPACT_FORK |
| F13 | Item 62; L8 | **Fixed.** Trunicht's belief about Reuenthal keeps the narrator's ようである. | MODEL_TRUNICHT |

**Other Review A items.**
- **Graded PASS and not changed.** L10 (Frederica FR-4: the narrator also credits Schönkopf). Reviewer A graded it PASS and noted it for completeness. The rule concerns Frederica's conduct, which the shared credit does not alter.
- **Not acted on.** V20 (Annerose's address to Reinhard is plain rather than "polite-intimate") is a single observation. Reviewer A notes that register descriptions were not tested systematically. It is carried as a lead for the register matrices (run record Section 13).
- **Listed but unchecked by Reviewer A.** V35 and V40. They stay untested.

## 4. Reviewer B dispositions

Reviewer B recorded 23 challenges: none blocking, 8 material and 15 minor. All 23 are accepted, as a revision or a bound.

| Challenge | Type; severity | Disposition | Where applied |
|---|---|---|---|
| C01 | OVERREACH; MATERIAL | **Fixed.** In private, Yang speaks to Cazellnu as a junior: 後輩としての言葉遣い, です/ます, 先輩 (M03-C03 §Ⅱ). The table's contradictory row is regenerated. | MODEL_CAZELLNU; relationship table |
| C02 | OVER_HEDGING; MINOR | **Fixed.** The abstention narrows to a prediction: polite forms in duty contexts (M04-C05 §Ⅲ; M07-C04 §Ⅰ). | MODEL_CAZELLNU |
| C03 | UNCITED_COUNTEREXAMPLE; MATERIAL | **Bounded.** "Only the dead Kircheis reliably" is downgraded. Living advisers prevail jointly or with an independent reason: Hilda stops the relief of Lennenkamp (M05-C06 §Ⅲ), and with Reuenthal and Mittermeyer halts the campaign against Iserlohn, which the narrator calls temporary (M07-C07 §Ⅳ). | MODEL_REINHARD RH-1, RH-6; MODEL_HILDA row; matrix CG3; relationship table |
| C04 | OMITTED_EVIDENCE; MATERIAL | **Bounded.** RH-4's countercondition adds a subordinate's sacrifice framed as duty (Urvashi, M09-C05 §Ⅲ). | MODEL_REINHARD; matrix CG3 |
| C05 | UNCITED_COUNTEREXAMPLE; MINOR | **Bounded.** RH-2 adds a case where barbs end in a concession on the decision without verbal repair (M07-C07 §Ⅳ). | MODEL_REINHARD; MODEL_HILDA row |
| C06 | CARICATURE; MINOR | **Fixed.** CG3 "Who can correct him": both men check themselves against authoritarianism. They differ in the object: Reinhard checks how enemies are treated (「度をすぎればそれが予をルドルフにするぞ」, M07-C07 §Ⅱ); Yang checks the seizure of power. | Matrix CG3 |
| C07 | OMITTED_EVIDENCE; MATERIAL | **Bounded.** Y5 gains Yang's 善処 message through Julian and the seizure of more than 500 ships (M06-C03 §Ⅱ; M06-C05 §Ⅰ). YH-2 and YH-4 are bounded: lawful order addressed to him binds him; a treaty obligation that others can be left to evade does not bind him in the same way. | MODEL_YANG; matrix CG3 |
| C08 | OMITTED_EVIDENCE; MINOR | **Bounded.** No bare given names, but Reuenthal teases with 疾風ウォルフ (M02-C08 §Ⅱ; M08-C04 §Ⅰ). | MODEL_MITTERMEYER; register matrices |
| C09 | OMITTED_EVIDENCE; MINOR | **Bounded.** Oberstein's interiority warning gains its exceptions (M05-C06 §Ⅳ–Ⅴ), the cold sneer, and OH-3's extension to peers in council (M06-C08 §Ⅱ). "Almost none" stays. | MODEL_OBERSTEIN; matrix CG5 |
| C10 | OVERREACH; MATERIAL | **Fixed** with F2; erratum FE-01. | COMPACT_KUMMEL |
| C11 | UNCITED_COUNTEREXAMPLE; MATERIAL | **Bounded.** A Church agent reports that the Church readied Kümmel 「一年以上も前から」 (M05-C10 §Ⅳ). Independence of his motive from the Church is not established, and Church contact is not shown to come first. "Recruitment never staged" stays. | COMPACT_KUMMEL; erratum register AE-15 |
| C12 | OVERREACH; MATERIAL | **Fixed.** Reinhard says nothing at the body (M07-C07 §Ⅱ L123). The fiction verdict is an unattributed evaluation closed by 「との評」 (L125–127). Erratum FE-02. | COMPACT_LEBELLO |
| C13 | OMITTED_EVIDENCE; MINOR | **Bounded.** Concealment is attested (M07-C02 §Ⅲ; M07-C07 §Ⅱ); sustained fabrication is not. | COMPACT_LEBELLO; register matrices |
| C14 | OMITTED_EVIDENCE; MATERIAL | **Fixed.** Murai calls his role self-chosen: 「私の任務はヤン提督のひきたて役」 (M04-C05 §Ⅳ). The UNRESOLVED framing is replaced, and "humour is rare" is bounded. | COMPACT_MURAI; register matrices |
| C15 | CARICATURE; MINOR | **Bounded.** Two attributed evaluations of competence are added (M08-C09 §Ⅱ, focalized on Reuenthal; M06-C04 §Ⅱ). | MODEL_TRUNICHT |
| C16 | CARICATURE; MINOR | **Fixed** with F5. Trunicht's mocking 「冗談ですよ」 (M09-C05 §Ⅳ) is in his model's voice row and now in the matrix. | Matrix CG1, CG5 |
| C17 | OVERREACH; MINOR | **Downgraded.** 私事ながら occurs once from Lutz and once from Mecklinger (G01-C03 §Ⅲ), so it is not a distinguishing marker. | Matrix §8 |
| C18 | OMITTED_EVIDENCE; MINOR | **Fixed.** Wahlen's state range starts in M01 (Amritsar, M01-C08 §Ⅵ). | COMPACT_WAHLEN; qualification record |
| C19 | OMITTED_EVIDENCE; MINOR | **Bounded.** Before the rupture, 閣下 in private is a braking signal (「閣下はよせ」, M01-C09 §Ⅱ). The row no longer says "invariant". | MODEL_KIRCHEIS; register matrices |
| C20 | OMITTED_EVIDENCE; MINOR | **Bounded.** Julian bursts out 「迷惑です！」 when classed with Trunicht (M04-C07 §Ⅰ). | MODEL_JULIAN |
| C21 | OMITTED_EVIDENCE; MINOR | **Bounded.** わし also appears in panic (G01-C03 §Ⅲ), so it marks stress, not only rage. | COMPACT_BRAUNSCHWEIG; register matrices |
| C22 | OVERREACH; MINOR | **Fixed** with F11. | As F11 |
| C23 | OMITTED_EVIDENCE; MINOR | **Bounded.** Mittermeyer also corrects Reinhard and worries about his fevers (M07-C07 §Ⅳ). | MODEL_MITTERMEYER; relationship table |

**B5, directed relationships.**
- **Fixed with C01–C23:** Yang ↔ Cazellnu (C01, C02), Reinhard ↔ Hilda (C03, C05), Mittermeyer ↔ Reuenthal (C08), Kircheis ↔ Reinhard (C19) and Mittermeyer → Reinhard (C23).
- **Oberstein → Reinhard: row added.** It records Oberstein's represented trust in his lord's competence when Reinhard withholds a plan from him (M05-C06 §Ⅳ).
- **Kept:** Julian ↔ Yang and Trunicht ↔ Yang, which withstood challenge.

**B6, qualification borderline cases.**
- **Supported and unchanged:** Müller, Bittenfeld and Kessler.
- **Rationales revised:**
  - Braunschweig: the record now states why convergence across G01 and M02 outweighs his thin interiority while Dwight Greenhill stays deferred.
  - Wahlen: represented thought is "sparse rather than thin"; the reread now runs M07–M10; the range starts at M01.
  - Franz von Mariendorf: "no staged independent crisis decision".
  - Kümmel: the off-stage handler relationship does not meet the missing-relationships criterion.
- **Outcomes unchanged:** no outcome moved.

## 5. Errata in frozen finding records

Two defects trace to frozen finding records. Those records are historical snapshots and are not edited (protocol Section 13.2, "Separation of record types"). The defects are recorded here, and the 0.2 drafts cite these entries instead of the defective observation. The erratum register covers the frozen baseline (documents 00–15), not the run's own findings, so these entries are kept separate from its LE and AE rows.

| Erratum | Finding | Defect | Source | Raised by |
|---|---|---|---|---|
| FE-01 | F-S04 O014 | The occasion label is wrong. Mittermeyer's 「あのオーベルシュタインは死ななかったか。奴が人間であると証明する、せっかくの好機であったのにな」 answers the bombing at the Fezzan acting governor's residence, in which Silverberg died and Oberstein and Lutz were wounded. It is not a reaction to the Kümmel plot. | M08-C01 §Ⅱ L93 (the bombing); §Ⅲ L169 (the remark) | Review A C4, L2; Review B C10 |
| FE-02 | F-S08 O056 | The attribution is wrong. The verdict that Lebello could believe fictions others made but could not make one himself is an unattributed evaluation, not Reinhard's: 「感想らしきものを皇帝が口にすることもなかった」, then the verdict closed by 「との評もある」. | M07-C07 §Ⅱ L123, L125–127 | Review B C12 |

Neither erratum changes any other observation in those records.

## 6. File digests, draft 0.1 to draft 0.2

The 0.2 edits are targeted replacements. Each carries an inline tag `[0.2: … (Review A Fn / Review B Cnn)]`, or a parenthesis in a front-matter field, so the 0.1 wording stays recoverable from the tranche 3 commit. Each changed full model's `model_version` line now names this record. Each changed compact gained such a line; the compacts had none before. The relationship table and the register matrices are derived files and were regenerated from the 0.2 models. Twenty-seven files changed:

| Draft (under `drafts/`) | v0.1 SHA-256 (tranche 3, commit 55e3b532) | v0.2 SHA-256 |
|---|---|---|
| `LOGH_MACRP_01_DIRECTED_RELATIONSHIP_TABLE.md` | `d34a60952f0a0c74205f684b438ddd92f129c3d1ae69c620c23b473c27941a2b` | `9d62f44f8b138379addd2f7bc195716fd38ae2602d13a8ea343a2d4918bd8af4` |
| `LOGH_MACRP_01_DISCRIMINATION_MATRIX.md` | `a2f77a0a982c8a558fb0b02f1bbedd933f0e896e7d0c6887655e042f82aadd8e` | `5b480d72b7290d8d82d8de4e6cfdf0bcae24cbb1a7a355de3613d28f8d9ef3f7` |
| `LOGH_MACRP_01_JAPANESE_REGISTER_MATRICES.md` | `8655d1ca314e3eb975b5d49af4a2d2298245006f8a871dc20be13cabde217b27` | `ee58a5d2bed5faf6035167cd0982ada7e266d5190c68d82a02952ea57998050c` |
| `LOGH_MACRP_01_LOCATOR_AND_ATTRIBUTION_ERRATUM_REGISTER.md` | `07701218f6dabd512d3bce65c02a0536375c007a7a00a61e4179f598cb356339` | `0df0e7864d606062f547cc131a83ab160a8a6fb39293285ab0d7026314d631e8` |
| `LOGH_MACRP_01_MONOGRAPH_QUALIFICATION_RECORD.md` | `72e132cfa5acdc9d540f2f7486d8513f1edd8066d2eedf7b60fb2225aa528d30` | `827560ee10accb84d44124499951a6317d4807ec39933d7fea19982823de7ee8` |
| `models/LOGH_MACRP_01_COMPACT_BRAUNSCHWEIG.md` | `f8434e254d49c2d232b49710a394431b12ad2c4a1c56f05afa8e57a7584b58f3` | `b024be250807a2b924e7beba25f38f751ed2539c7724c3add00b826550b147cc` |
| `models/LOGH_MACRP_01_COMPACT_FORK.md` | `4a7c0639f226fa468b8b67bcffcb753800c40d9c58f516f4b71d6d7a4384bc17` | `5de4a367495ad41eaa18d27f35b079d33b1ce12469b3c94cf16f519b78ef72a2` |
| `models/LOGH_MACRP_01_COMPACT_KUMMEL.md` | `ea9415ef48366865df8b6c81301f665aa2f0020bd4d74bead260a827efcf74fd` | `ba07258ae64f104d7520deca916b71cdaca7d18bfe3a2a04d3b24c3646947a90` |
| `models/LOGH_MACRP_01_COMPACT_LEBELLO.md` | `6f85a6b72adfa5e113115e5717bda2a8dec9d9ad0fc110124ed5d9c34ac7be21` | `783ffae73b4d29be6d823ff9311969b471bf6dbb3a27c4ccbfcce39d07143e17` |
| `models/LOGH_MACRP_01_COMPACT_LENNENKAMP.md` | `96eb9528e0930ca8eb6b06750c38cb115f21a851453de4fdad7e0949e9ff661f` | `73867bfc4c1c92fccdfad8ae16eee4e4cf49bf693550a571a9bcbe459edc19a3` |
| `models/LOGH_MACRP_01_COMPACT_MURAI.md` | `3ca40bdfa79f0073f57af19dee175a172d9fc43d1eb9c9da128d900777f45154` | `64fb64d4ac989a811fa10a1f78091b4da61a91c9780f9699e07b6543a4167d47` |
| `models/LOGH_MACRP_01_COMPACT_WAHLEN.md` | `983193a6039753d58fc57050264a5a7d36defad51a523375a2b1910128afc792` | `bb6d4113a7899640257127465728a99a3d0073b1b154dda0246039dff79c04ee` |
| `models/LOGH_MACRP_01_MODEL_ANNEROSE.md` | `6e0839d561dbb78c69985105f3e843018c8502475a3c8037b0ae92a78936ca26` | `7111c1b9c1259d4a03d9d468a1e42c8ff13a7e88d9d0eef623591c89395eca76` |
| `models/LOGH_MACRP_01_MODEL_BUCOCK.md` | `3c23281450f49febce34fc955d1f3b84da339a715841f7bffc903138f21ba3a6` | `7aafb1b873d56c279a4005e27a067184f31254374b3bb2a26ae620b7d2b0cb84` |
| `models/LOGH_MACRP_01_MODEL_CAZELLNU.md` | `d05c1717c86e22a36dcf104c66f6926d2277b3b998b4974839d9ee17e4bd0d72` | `3e09de0bd1a52119e2968d69c61f0a6ac5f5c8d8a2f88c172cce606a1d26006b` |
| `models/LOGH_MACRP_01_MODEL_HILDA.md` | `ccec7058098e79ba210faa397783cc20c4b3d8545d372a4f9fc322023d2308b9` | `dacb80637e978c9401f4eed65054644ea0e1280b897de6ca04bf15c082e06637` |
| `models/LOGH_MACRP_01_MODEL_JULIAN.md` | `34968384cfb57d16d67a45144a6b5f410d7872d0ec6ee36f78f632e17544d57f` | `ddf15e6b38d91fdb508e41632b2ead24971ee2bfd97504134832635ca62a12ad` |
| `models/LOGH_MACRP_01_MODEL_KIRCHEIS.md` | `6d7b872d58ecc10e4e65e336e04c3dcc87555c4871cdc2f9986f999d61c017b1` | `ee0252b4d584a7d5c5021dcd3b02b82861a80b491301ccc1d3dd39b5a4e61a8f` |
| `models/LOGH_MACRP_01_MODEL_MERKATZ.md` | `c4aff2e28be8c6d4d9bbd8834c79afeaafb30dbc94b0cb7dfcd4eef698d3432e` | `867b52f26772633f344f5868a7606bd0133cfabd56fba74679cfb8b691432031` |
| `models/LOGH_MACRP_01_MODEL_MITTERMEYER.md` | `4faf97518dc78d00fc6972985ff080380e50a9438ca14fbca926192bfc20d96f` | `6c62ef8e00eb149c7be3b5fd5f0be55c1701f80cc630cf4100c0ae58397fda0d` |
| `models/LOGH_MACRP_01_MODEL_OBERSTEIN.md` | `ffb60cd13ded6c91c226468352f042d93488666bf41a608e2ea6f93804bc52d3` | `e52ae4bde010831115d4cc0184912f6a9c13e866126a4519853e59a33a029e3d` |
| `models/LOGH_MACRP_01_MODEL_REINHARD.md` | `6acaef914a3fe21511715ea3d8a81b3a90105ea7666cc854bb9e477350d3d1c1` | `45d67afeda6d46d14277b50d9abf7ed9c4eca3e8334b5766394ee37e78fd144d` |
| `models/LOGH_MACRP_01_MODEL_REUENTHAL.md` | `a1fefc18dcbcadde72ad2dab69c93db33569deee9c334c34746c513021219feb` | `9cd948c9601a2f43d3196882404b7f1ec9ac2619f6dc9c0d2c253e4424774dc4` |
| `models/LOGH_MACRP_01_MODEL_RUBINSKY.md` | `8530c43c5ada8b037d677882d9007751afaa9c19963b964067e9d6cba11fb2e8` | `294f678e34f2d3761e63288c1e5ed021efbfadf36b43c64118caa68432a25888` |
| `models/LOGH_MACRP_01_MODEL_SCHONKOPF.md` | `4c9d5a96e55d95addf4562fd9005645cd1cdc104b120cc75b0dfc9e98976bfcc` | `f67eb68fe3362945fb96e1002bbacd0940d2a0007acd4981ab6c0e0f9a8b63b7` |
| `models/LOGH_MACRP_01_MODEL_TRUNICHT.md` | `927d62ddecbca04cea00351088d2c5bc659ae8b8c415d49213d55706a1e22982` | `a594675300493627513f78afa12675a5062a54ef44f5331d80e3f71fde54d2e6` |
| `models/LOGH_MACRP_01_MODEL_YANG.md` | `cdc4a43908272fc8ff6904b2089b51a3484e6c024f08fd079e9130cc63505a99` | `afc7f7d71bc01e9b71486d62f7e224c87c841d15711f3cc4e560d030723fe7c2` |

The other 30 model files and the occurrence, reconciliation and erratum registers are unchanged, apart from AE-15 in the erratum register (C11), which is listed above.

## 7. Evidence level of the 0.2 changes

- **Level.** Every 0.2 change is a *source-verified correction* (protocol Section 11): a claim corrected against direct source inspection, with its locator.
- **Not tested.** The tests ran on draft 0.1. The respondents' model files match the 0.1 digests. Under protocol Section 11, "a test of an earlier version does not describe a changed rule." No test result describes a 0.2 rule, and no change here is claimed as an improvement on unseen probes.
- **Exposure for any future test.** Every released probe has now been seen by the principal, who wrote the 0.2 fixes; the principal batched, blinded and aggregated them. A rerun of these probes on draft 0.2 would carry probe exposure `REVISERS_EXPOSED`. It could at most confirm a targeted fix (Section 10.4), and only for a probe that exposed the defect being fixed. No probe was designed against a review finding.

## 8. Systematic patterns and coverage

**Patterns found by both reviews.**
1. **Locators hold; claims overreach.** Reviewer A found the models' locators accurate in nearly every case it opened. The defects are in what a row claims, not where it points.
2. **Compound rows with a single locator.** A row bundles sub-claims from different chapters, and the cited locator supports only one of them (JH-6, RUH-6, SKH-4).
3. **Subjects made more self-voiced and self-initiating than the text shows.** Narrator or third-party contributions were folded into the subject: Merkatz, Reuenthal, Bucock, Lennenkamp and Lebello.
4. **Finding-level errors pass through.** The models trust the frozen findings, so an error in a finding reaches the model unchecked (FE-01, FE-02).
5. **Universal negatives miss exceptions.** "Never" and "only" claims built from searches missed a self-reference (ジーク), an epithet (疾風ウォルフ) and evidence from scenes the model does not cite (Reinhard's correction by living advisers; Yang's covert circumvention).
6. **Omitted evidence from uncited windows is the largest class.** Eleven of Review B's 23 challenges are OMITTED_EVIDENCE, and three more are uncited counterexamples. The models represent the scenes they cite well and thin out elsewhere.
7. **Derived drafts drift from the models.** The matrix restated positions the models had revised (Oberstein's humour), and one relationship row transposed Cazellnu's register onto Yang's direction.

**Coverage.** Both reviews sampled; neither is a census.

| Subject group | Reviewed by A | Reviewed by B |
|---|---|---|
| Full models (21) | All 21: three or four rules each; voice rows for 10 | 8 in full (Reinhard, Yang, Kircheis, Mittermeyer, Oberstein, Cazellnu, Julian, Trunicht); 3 in part (Müller, Bittenfeld, Kessler) |
| Compacts (31) | 10: two claims each (Fork, Kümmel, Murai, Lebello, Poplin, Lennenkamp, Karin, Mecklinger, Dwight Greenhill, Kempf) | 5 in full (Murai, Lebello, Kümmel, Wahlen, Poplin); 2 in part (Franz von Mariendorf, Braunschweig); 1 line (Lutz) |
| Cross-character drafts | Discrimination matrix: 11 cells | Matrix: 4 of 6 groups and §8; relationship table: 8 dyads; qualification record: 7 borderline cases |

**Not reviewed by either reviewer:**
- **Compacts (17):** Eisenach, Fahrenheit, Lichtenlade, Evangeline Mittermeyer, Littenheim, Benemünde, Erwin Josef II, Bagdash, Patrichev, Fischer, Mashengo, Ivan Konev, Boris Konev, Jessica Edwards, Kesselring, Boltik and Dominique.
- **Drafts:** the Japanese register matrices as a whole.
- **Registers:** the occurrence and reconciliation registers.

Per-subject acceptance weighs this coverage (run record Section 12).
