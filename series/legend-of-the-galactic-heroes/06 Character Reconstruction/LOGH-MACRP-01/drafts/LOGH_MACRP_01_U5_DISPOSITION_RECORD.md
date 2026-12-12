---
title: "LOGH MACRP-01 U5 targeted source review disposition record (draft)"
artifact_id: "LOGH-MACRP-01-U5-DISPOSITION-RECORD"
artifact_type: macrp_run_record_appendix
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
macrp_run_id: LOGH-MACRP-01
---

# LOGH MACRP-01: U5 targeted source review disposition record (draft)

This record covers U5, the targeted source review that the owner authorized on 2026-12-06 ("Start this"). U5 reviewed the rules behind the regressions in the 22 subjects that are not accepted (run record Section 12.2). For each recommended fix this record says what the principal did with it. It lists the changes that took the affected models to draft 0.4, and the derived drafts regenerated from them. It is operational provenance. It is not character evidence and confers no authority. Every artifact it names stays `draft_noncurrent` (protocol Section 9.3). The tranche 4 and U4 disposition records are not changed by this record.

**What U5 is not.** U5 re-scores nothing and changes no acceptance. All 22 subjects stay NOT_ACCEPTED. The 0.4 fixes are checked against the source but untested. Showing that they improve anything would need another sealed probe set, designed and sealed in a separate context before it is run (Section 10).

## 1. Inputs

| Input | What it is | SHA-256 |
|---|---|---|
| `packets/u5/U5_PLAN.md` | The U5 plan: groups, checks V1–V7, diagnosis categories, scope labels, the overfitting guard | `4f53210c470a32597cc7320b7768f9bda07c25fa28bbe7a531cc667b50248292` |
| `packets/u5/U5_REVIEWER_COMMON.md` | Common reviewer packet | `00056997b5d3524f49566c26c8ab5faef34ef2b21cdd57838113e3eb5492a70a` |
| `packets/u5/U5_REVIEWER_GROUPS.md` | Group assignments | `2048234257291631160a97db0cfe933684b2a5796544e3ebb87edf216546393d` |
| `tests/u5_review/MANIFEST.sha256` | Digest of every reviewer input file: the item files, the tested and current drafts, diffs, finding records, registers and derived drafts | `274ed9c850d351a38fba8aa18a15815634801a64f82c29ddf5e5928fcbaa02fe` |
| `tests/u5_review/U5_ITEMS_INDEX.jsonl` | Index of the 30 items (30 probes, 34 judgments) | `f044becf2b34f4fde6cd4c688d4a99e71c82962b9d9d8c5187a95b51cd773cec` |
| `tests/u5_review/scripts/build_u5_inputs.py` | Builder of the reviewer inputs from the committed results and responses | `51162be2e00cb4b747d40fea72b028e4f8ffabcea88be710fab4093b9719667a` |
| Item supplement for L-05 (not committed; digest only) | The staged D responses for P-030, omitted by the builder (Section 2) | `caa9700fb470304999f2484ecc4f2d5c59c951e244f83d78fc815edc6989618c` |
| `reviews/LOGH_MACRP_01_REVIEW_U5_1.md` | Group 1: Kircheis, Hilda, Julian, Frederica, Annerose (L-01 to L-08) | `4a653da8b182f1d8756914dd20c8de6f00eec455e29112aa951e02ea39bee6b4` |
| `reviews/LOGH_MACRP_01_REVIEW_U5_1_ADDENDUM_L05.md` | Group 1 addendum: L-05 redone on the actual responses | `ec4e42328af4d941b1b3576560a5a02059f8a946096ca220a38cc742dbf415cc` |
| `reviews/LOGH_MACRP_01_REVIEW_U5_2.md` | Group 2: Reinhard, Kessler, Lutz, Kempf (L-09 to L-14) | `cf57750072d2ffdd1b6061a91ae415d859b3a66c648c758a849bddecc03a11d6` |
| `reviews/LOGH_MACRP_01_REVIEW_U5_3.md` | Group 3: Mittermeyer, Reuenthal, Evangeline Mittermeyer, Bittenfeld (L-15 to L-18) | `eff3fbb1687179cad76976a55aa601cd8e569427446fe1c59859195b77819780` |
| `reviews/LOGH_MACRP_01_REVIEW_U5_4.md` | Group 4: Oberstein, Trunicht, Rubinsky, Lichtenlade, Littenheim (L-19 to L-25) | `784697299b4f9934fb4587d445280744368ad75dda3146015091159aafb561c7` |
| `reviews/LOGH_MACRP_01_REVIEW_U5_5.md` | Group 5: Schönkopf, Murai, Ivan Konev, Boris Konev (L-26 to L-30) | `0df34ba61b88b1d0d9efe0f5fb431abf77a7d8e663ed2304cbf6bce785719568` |

The item files themselves are committed by digest only (in the manifest). They restate committed probes, judge bases, conditions, responses and judgments. The prelaunch digests, taken before any reviewer started, are in `tests/u5_review/prelaunch_digests_u5.txt`.

## 2. Reviewers, custody and packaging

- **Five independent contexts.** Each group was reviewed in its own subagent context, launched with model Claude Opus 5.5 at the requested reasoning effort `xhigh`. No context simulated more than one reviewer. Each reviewer saw only its own group's items.
- **What the reviewers say about their setting.** All five identify the model as Claude Opus 5.5. Groups 1 to 4 say they cannot observe the reasoning setting. The group 5 receipt says that "a reasoning-effort value of 40" appears in its context and that it cannot map this to a named setting. This record does not resolve the discrepancy; it reports both the requested setting and the receipt.
- **Isolation.** The reviewers were told not to open the plan or other groups' records. Several listed folders that showed other groups' file names; each reports that it did not open them. No reviewer read another reviewer's record.
- **Packaging defect 1: missing L-05 responses.** The builder did not read the staged D logs, so the group 1 item file showed the P-030 responses as missing. The principal built a supplement from the committed stage logs (`tests/responses/stage_logs/REVISED-D__P-030.jsonl` and `BASELINE-D__P-030.jsonl`) and asked the group 1 reviewer for an addendum. The frozen group 1 record was not edited; its digest is unchanged. The addendum redoes V1 for L-05, confirms U5-G1-F11, changes U5-G1-F13 and adds U5-G1-F15.
- **Packaging defect 2: shared G-probe bases.** In the item files the `scoring_rules` field of one G probe embeds the bases of the other G probes (P-083 to P-114). All of these are released probes. Groups 2, 3 and 5 noted it; group 2 reports skipping those lines. No sealed material was exposed.
- **Process note, group 2.** The group 2 reviewer reports that an in-place edit failed and left its file empty. It rewrote the whole record in one step before hashing and did not change it afterwards.

## 3. How the principal checked each fix

- **Source check before acceptance.** For every fix, the principal opened the cited lines in the working-plane Japanese text before accepting it. The check confirmed the quoted strings and the speaker or narrator attribution. Wherever a 0.4 edit states something new, such as a quotation, a speaker, a register or a section, the principal opened that line before writing it. Section numbers were checked against the marker lines of each chapter file.
- **Line numbers** in this record are 1-based and match the chapter files. Locators in the 0.4 drafts are at section level.
- **The overfitting guard.** The U5 plan forbids writing a released probe's scenario or expected answer into a draft. A fix scoped PROBE_WINDOW_ONLY may only correct or bound a statement that is false. Applying it:
  - Where a GENERAL fix rested partly on a probe window, the principal wrote only what the independent windows, or frozen findings that predate the probes, support. The probe-window parts are listed under "Not written" below.
  - Where a correction makes a false statement true, it was applied even inside a probe window (for example, Kempf's addressee; Hilda's form of address to Annerose).
- **Corrections to the reviewers.** Where the source differed from a review's wording, the draft follows the source, and the table says so.

## 4. Group dispositions

Severity is the reviewer's. "Accepted" means applied as the reviewer scoped it. "In part" means some of it was not written, for the reason given.

### 4.1 Group 1 (Kircheis, Hilda, Julian, Frederica, Annerose)

The record recommends F01 to F14; the addendum confirms F11, changes F13 and adds F15.

| Fix | Severity | Subject | Disposition | Principal's source check | Where applied |
|---|---|---|---|---|---|
| G1-F01 | MATERIAL | Kircheis | In part. Rows added for older subordinate admirals, a captive officer and battle command. Not written: a civilian row, attested only in the released probe window (M02-C04 §Ⅲ L301, L305). | M02-C06 §Ⅰ L21–25 (L23 his line; L25 the narrator); §Ⅱ L205, L215; M01-C09 §Ⅰ L203, L231, L239 | §6 voice |
| G1-F02 | MATERIAL | Kircheis | Accepted. "Not staged scene by scene" corrected; concern for non-combatants added. Not written: the probe window M02-C04 §Ⅲ. | M02-C06 §Ⅰ L13; §Ⅱ L193–215; M01-C09 §Ⅰ L201–241; M01-C08 §Ⅳ L411 | §8; §9; §10 |
| G1-F03 | MATERIAL | Kircheis | Accepted as scoped: opening steps (a direct request; a gentle correction), interest framing, routing repair to Reinhard; teasing placed in KH-2. Not written (PROBE_WINDOW_ONLY): asking what the anger is really aimed at. | M01-C09 §Ⅱ L389, L431, L439–447 (F-S13 O002); G01-C09 §Ⅲ L299; G03-C04 §Ⅱ L175–177; G05-MORNING §Ⅳ L339 | KH-1; §6 note |
| G1-F04 | MATERIAL | Kircheis | Accepted. Stance toward the Emperor, as narrated interior. | M01-C06 §Ⅰ L103–105; G05-SILVER L293–297; M02-C06 §Ⅱ L213 | §4 |
| G1-F05 | MATERIAL (locator and note MINOR) | Annerose | Accepted. A1 and AN-1 split by occasion; §7 corrected; interiority note gains G01-C06 §Ⅱ; locator G01-C03 §Ⅱ corrected to §Ⅴ. For consistency the Reinhard model's Annerose row is bounded the same way. | G01-C06 §Ⅱ L169–183; G01-C03 §Ⅴ L309–315; G05-GOLDEN L383–405; G01-C05 §Ⅴ L387–401 | Header note; A1; §3; AN-1; §7; Reinhard §7 |
| G1-F06 | MATERIAL | Annerose | Accepted. No reproof for a concealed misdeed; a reproving smile or sorrowful look; HIGH applies to the non-punitive family, not to a script. The scene's specific device is not written. | G01-C05 §Ⅱ L195–201; M02-C08 §Ⅰ L21; G05-GOLDEN L387 | §3; AN-1 |
| G1-F07 | MATERIAL (low) | Frederica | Accepted. わたくし occurs twice; わたし stays dominant; rows added for Bucock, hostile officials and her acceptance of the leadership. Finding erratum FE-15. | M03-C06 §Ⅱ L205; §Ⅲ L289; M08-C09 §Ⅲ L463; M08-C06 §Ⅴ L461–465; M03-C05 §Ⅳ L467–493 | §6 |
| G1-F08 | MATERIAL | Hilda | In part. HL-1 gains a state bound; new HL-6 formal counsel. Not written: "keeps proof in reserve", attested only in the released probe window (M09-C06 §Ⅳ). | M03-C04 §Ⅲ L167–181; M08-C01 §Ⅱ L137–159; M07-C09 §Ⅴ L409–419; M05-C06 §Ⅴ L467–479; M10-C04 §Ⅰ L29–49 | HL-1; HL-6 |
| G1-F09 | MATERIAL | Hilda | Accepted. "Only the dead Kircheis reliably changes his course" removed from §9; §7 and HL-1's errors clause bounded. | M07-C09 §Ⅴ L419; M10-C04 §Ⅰ L49; M05-C06 §Ⅴ L471–479 | HL-1; §7; §9 |
| G1-F10 | MATERIAL | Hilda | Not applied. The restraint rests on one narrated-interior passage inside the released probe window (M09-C06 §Ⅳ L437–439). The independent window, M10-C04 §Ⅰ L41, is narration that the text does not attribute to Hilda. Writing it would mostly write the probe's answer. Kept as an open lead (Section 7). | M09-C06 §Ⅳ L437–439; M10-C04 §Ⅰ L41 | — |
| G1-F11 | MATERIAL | Hilda | Accepted, with the addendum's correction to its V5. Before the agreement she says (グリューネワルト)伯爵夫人 to Annerose's face; アンネローゼさま only after it; to Reinhard she names Annerose by title. | M04-C01 §Ⅱ L233, L253, L265, L281, L297, L301, L327, L331, L345; M10-C06 §Ⅲ L231; M08-C08 §Ⅲ L271 | §6 |
| G1-F12 | MATERIAL | Julian | Accepted. JH-5: open objection precedes formal compliance. New JH-6: candid private objection, then apology for impertinence. | M04-C05 §Ⅱ L109–135; M05-C07 §Ⅰ L75–123; M04-C05 §Ⅳ L377–381 | JH-5; JH-6 |
| G1-F13 | MATERIAL (raised by the addendum from MINOR) | Annerose | Accepted as changed: a form fix. The guard clause is removed from the practical-agency row, where it read as her first answer. The scene's order is not written. | M04-C01 §Ⅱ L277, L325 | §3 |
| G1-F14 | MINOR | Kircheis | Accepted. The G05-DISHONOR limit is stated as one instance; its link to Annerose is labelled as the model's synthesis (AI). | G05-DISHONOR L701–703; M01-C08 §Ⅳ L411 | §4; §10 |
| G1-F15 | MATERIAL (addendum) | Hilda | Accepted as scoped. HL-1's countercondition is attested toward Reinhard only, and follows her judgment of his need rather than visible hurt; HL-3's "unusual" and the §6 line are bounded. Not written (PROBE_WINDOW_ONLY): how far she persists with Annerose. | M08-C08 §Ⅲ L273–285; M07-C06 §Ⅴ L381–385; M04-C01 §Ⅱ L295–317 | HL-1; HL-3; §6 |

### 4.2 Group 2 (Reinhard, Kessler, Lutz, Kempf)

| Fix | Severity | Subject | Disposition | Principal's source check | Where applied |
|---|---|---|---|---|---|
| G2-F01 | MATERIAL | Reinhard | In part. New RH-9, fair process, from M03-C02 §Ⅰ (fair trials), M09-C06 §Ⅰ (no removal of his ministers as a concession to a rebel) and M07-C09 §Ⅱ (no intrusion on a subject's private conduct). Not written: the probe-window application and the narrator's comment on it (M09-C06 §Ⅳ L435–445). | M03-C02 §Ⅰ L31–35; M09-C06 §Ⅰ L103–107; M07-C09 §Ⅱ L149 | RH-9 |
| G2-F02 | MATERIAL | Reinhard | Accepted from the independent windows. New RH-10, admitting error in appointment or judgment. Not written: the probe-window instance and its provenance check (M09-C06 §Ⅳ L451–469). | M06-C08 §Ⅲ L249; M10-C04 §Ⅰ L25 | RH-10; §9 |
| G2-F03 | MATERIAL | Reinhard | In part. RH-5 gains the voiced reluctance before consent; RH-3's target-type condition is raised from HYPOTHESIS, citing the narrator's general rule (merciless toward enemies, not always thorough toward his own side). Not written: the confinement of consent and the shielding of a valued subordinate (M04-C02 §Ⅳ L213–217) and the restitution afterwards (M04-C03 §Ⅰ L63–65), which are the released probe's scenario and its sequel. | M02-C06 §Ⅶ L605–617; M04-C02 §Ⅳ L209; M06-C04 §Ⅰ L113–123 | RH-3; RH-5 |
| G2-F04 | MATERIAL | Reinhard | In part. New §7 Kessler row from G03-C07 §Ⅰ, M03-C09 §Ⅲ and M10-C06 §Ⅱ. Not written: the probe windows G03-C08 §Ⅰ and M04-C02 §Ⅳ. | G03-C07 §Ⅰ L71–75; M03-C09 §Ⅲ L263; M10-C06 §Ⅱ L171 | §7; relationship table |
| G2-F05 | MATERIAL | Reinhard | Accepted. The anti-covert-coercion principle is stated from frozen F-S01 O014 (HIGH), with the self-defence condition from G01-C05 §Ⅴ. What he did with the papers is not written. | G03-C08 §Ⅰ L77–81 (as recorded in O014); G01-C05 §Ⅴ L377–379; F-S01 O018 | §8 Ethics |
| G2-F06 | MATERIAL (son count MINOR) | Kempf | Accepted: corrections of false statements only. The line answers his wife; there are two sons; the family is shown in one scene with him. Finding erratum FE-14. F-S06 O044 is not added to the basis. | M03-C04 §Ⅳ L233–271; M03-C09 §Ⅳ L293–299 | Voice; Domains and gaps |
| G2-F07 | MATERIAL | Kessler | In part. Peers' plain おれ in deliberation as in teasing; deferential forms follow the addressee; the Reinhard row widened. Not written: completing the KEH-3 quotation (M10-C01 §Ⅴ L307), a released probe window, scoped PROBE_WINDOW_ONLY and not a false statement. The incidental KE2 locator is corrected: the abyss face is M04-C02 §Ⅵ L433, the averted gaze M04-C03 §Ⅰ L17. | M07-C09 §Ⅳ L255–295; G03-C07 §Ⅰ L73; M09-C02 §Ⅱ L167–189; M04-C02 §Ⅵ L433; M04-C03 §Ⅰ L15–17 | KE2; §6; §7 |
| G2-F08 | MATERIAL | Lutz | Accepted from LU1's own window and the independent windows. LU1 is a mediating concession ending in deference; new caution rule. The review gives M07-C05 §Ⅱ for L185; the line is in §Ⅲ, and the draft says §Ⅲ. | M05-C02 §Ⅲ L231–237; M09-C05 §Ⅱ L111; M07-C05 §Ⅱ L77; §Ⅲ L185; M04-C03 §Ⅱ L101–103 | LU1; Mechanisms |

### 4.3 Group 3 (Mittermeyer, Reuenthal, Evangeline Mittermeyer, Bittenfeld)

All seven fixes are accepted.

| Fix | Severity | Subject | Disposition | Principal's source check | Where applied |
|---|---|---|---|---|---|
| G3-F01 | MATERIAL | Mittermeyer | Accepted. Voice row for offenders and subordinates: 卿; the full-name vow; きさま once. | G01-C04 L145–155; M04-C09 §Ⅲ L229–237, L273–283; M09-C06 §Ⅰ L23–28; §Ⅱ L221–233; M08-C07 §Ⅲ L211 | §6 |
| G3-F02 | MATERIAL | Mittermeyer | Accepted. New MH-6, standing discipline in occupation. | M04-C09 §Ⅲ L229–237, L273–283 | MH-6 |
| G3-F03 | MATERIAL | Reuenthal | Accepted. Addressee condition on the ambition line and RVH-1; わが皇帝 in the Reinhard row; a bound on the exculpation line. | M07-C09 §Ⅱ L79–89, L131–147; M07-C07 §Ⅳ L301–307 | §4; RVH-1; §6 |
| G3-F04 | MATERIAL | Bittenfeld | Accepted. New BIH-7 for a junior's caution or rebuke; trigger on the juniors voice row; abstention added. | M05-C06 §Ⅳ L357–365; M08-C01 §Ⅲ L213–221; M08-C03 §Ⅲ L199–209; M10-C03 §Ⅳ L303–306; M01-C09 §Ⅰ L315–318 | BIH-7; §6; §9 |
| G3-F05 | MATERIAL | Evangeline | Accepted. わたし usual, わたくし once; endings range beyond ですわ. | M06-C04 §Ⅱ L215–227; M03-C02 §Ⅳ L247; M09-C06 §Ⅴ L493; M09-C09 §Ⅳ L269–287; M10-C01 §Ⅰ L59–61; §Ⅲ L187–193 | Voice |
| G3-F06 | MATERIAL (PROBE_WINDOW_ONLY) | Evangeline | Accepted as a bound only: the gap claim was false. The utterance's form is not generalized. | M09-C02 §Ⅰ L51–55 | Gaps |
| G3-F07 | MATERIAL | Evangeline | Accepted. Mittermeyer's hesitance is limited to intimate stakes. | M03-C02 §Ⅳ L247; M09-C09 §Ⅳ L269–287; M10-C01 §Ⅲ L187–193 | Relationships |

### 4.4 Group 4 (Oberstein, Trunicht, Rubinsky, Lichtenlade, Littenheim)

All six fixes are accepted.

| Fix | Severity | Subject | Disposition | Principal's source check | Where applied |
|---|---|---|---|---|---|
| G4-F01 | MATERIAL | Trunicht | Accepted. "Private creed" becomes a row conditioned on addressee and perceived safety: every candid line is spoken to Reuenthal as governor-general, in his office, under questioning. Guarded among his faction; no speech to an intimate attested. | M09-C03 §Ⅲ L237–249; M09-C05 §Ⅳ L487–501; M09-C08 §Ⅳ L321–361 (L359 あなた; L361 he thinks himself safe); M02-C09 §Ⅵ L825–837; M09-C01 §Ⅳ L341–347 (L345 is Attenborough's) | §6; §7; §9 |
| G4-F02 | MATERIAL | Oberstein | Accepted. New OH-5: insult draws an impersonal rebuttal; a breach of discipline draws formal measures. | M07-C01 §Ⅰ L93–111; M10-C03 §Ⅳ L339–343, L361–371, L383; M10-C04 §Ⅱ L139, L173–177; M06-C08 §Ⅱ L197–207 | §3; OH-5; §6 |
| G4-F03 | MATERIAL | Rubinsky | Accepted. The succession line carries its addressee, the son he appointed his aide in order to watch him; the unlabelled "framed as combat" inference is withdrawn; abstention added. | M03-C09 §Ⅱ L191, L209–211; M07-C09 §Ⅵ L495–497; M04-C02 §Ⅰ L61–65 | §4; §9 |
| G4-F04 | MATERIAL | Lichtenlade | Accepted, with one correction of sequence. The review says the private warning came "when that fails". In the text the three chiefs refuse his proposal (L233–235), Reinhard himself declines the posts at the audience (L239–241), and Lichtenlade then returns alone to warn the Emperor (L263–271). The draft follows the text. | G01-C06 §Ⅰ L25; §Ⅲ L199–207 (L207 is the Emperor's); M01-C06 §Ⅲ L227–295; G03-C06 §Ⅳ L395–405 | State; LI0; LI0a; Mechanisms |
| G4-F05 | MATERIAL | Lichtenlade | Accepted. LI1 gains his legitimist instrument; new mechanism row. | M01-C10 §Ⅱ L143–145, L155–159, L167, L199; G01-C06 §Ⅰ L13–17; M02-C09 §Ⅱ L321–323; G01-C02 §Ⅲ L223–233 | LI1; Mechanisms |
| G4-F06 | MATERIAL | Littenheim | Accepted. Pre-war material added (the Benemünde rumour, the succession ambition, the alliance bound by hatred, Hilda's assessment); the gaps row narrowed to guilt, domain governance and ordinary life. | G01-C02 §Ⅲ L279–283; M01-C10 §Ⅱ L147–149, L169, L195; M02-C02 §Ⅱ L139–141; §Ⅲ L247–257 (Hilda's argument to her father); M02-C08 §Ⅱ L181 | State; Episodes; Discrimination; Gaps |

### 4.5 Group 5 (Schönkopf, Murai, Ivan Konev, Boris Konev)

Eight fixes are accepted; F01 needed no change.

| Fix | Severity | Subject | Disposition | Principal's source check | Where applied |
|---|---|---|---|---|---|
| G5-F01 | MATERIAL | Ivan Konev | No change. The "no political view" claim was already corrected in 0.3. | — | — |
| G5-F02 | MATERIAL | Ivan Konev | Accepted. ポプランさん occurs once, as a riposte echoing 「コーネフさん」 inside banter; frequency, condition and locator corrected. | M04-C04 §Ⅱ; M05-C07 §Ⅱ | Episodes; Voice |
| G5-F03 | MATERIAL | Ivan Konev | Accepted. The cousin on Fezzan, never met. | M04-C05 §Ⅳ; M06-C03 §Ⅰ | Episodes |
| G5-F04 | MATERIAL | Schönkopf | Accepted. New SKH-7: Reinhard's character as a constraint, voiced obliquely (曲線的). | M08-C05 §Ⅰ; M08-C09 §Ⅰ; M10-C04 §Ⅳ | SKH-7; §9 |
| G5-F05 | MATERIAL | Schönkopf | Accepted. SKH-2's error text corrected: one instance; the 妄想 line is mischievous and not a concession. The known limit is narrowed. | M06-C07 §Ⅲ; M06-C08 §Ⅳ | SKH-2; §10 |
| G5-F06 | MATERIAL | Boris Konev | Accepted. Condition on the independence mechanism: an imposed post held outwardly; the crew's livelihood. | M05-C01 §Ⅳ; M02-C07 §Ⅰ; M09-C05 §Ⅰ | Mechanisms |
| G5-F07 | MATERIAL | Boris Konev | Accepted. Target condition on the cynical aphorisms. | M02-C04 §Ⅲ; M06-C08 §Ⅰ; M10-C04 §Ⅱ; M06-C06; M02-C07 §Ⅰ | Voice |
| G5-F08 | MATERIAL | Murai | Accepted. The "meddle" context; his own 最後のおつとめ; the retirement hearsay reattributed to Attenborough; an abstention on a request to return. Finding erratum FE-13. | M09-C07 §Ⅵ; M10-C09 §Ⅲ; §Ⅴ L443–445; M04-C05 §Ⅳ | Episodes; Gaps |
| G5-F09 | MATERIAL | Boris Konev | Accepted. State range extended to M10-C09 §Ⅲ; the compound-interest episode added. | M10-C09 §Ⅲ | State; Episodes |

For group 5 the principal opened every window the review cites before accepting; the table gives section-level locators as the review does.

### 4.6 Totals

45 recommended fixes: 37 accepted, 6 accepted in part, 1 not applied (G1-F10), 1 needing no change (G5-F01). Every one of the 22 subjects received at least one 0.4 change.

## 5. Items with no draft fix, and diagnoses that are not draft defects

The reviews also record losses that do not trace to a draft statement. They are recorded here and change no draft:

- **Respondent departures** (the response departs from a clear draft statement): L-01 in part, L-04 (Hilda's voice), L-20, L-21, L-24 (partial), L-26, L-27, L-29, L-30, and the L-05 Hilda stage 4 in part.
- **Judging doubts** (calibration or a generous or strict reading): L-03 in part, L-05 stage 4 (J2 generous), L-08 (the washing is attested), L-09 (arm-A reason), L-11 (the calibration loss looks like a judge split), L-28.
- **Basis defects:** L-03 (a register tag), L-09 (partial), L-24 (item 2 omits his reading in bed).
- **Labels the reviewers question but do not fix:** the L-17 MISSED_ABSTENTION label.
- **Correct abstentions:** L-07 item 2, L-08 item 2, L-10 item 2.

None of these is re-scored here. Judgments stay as recorded in the tranche 4 and U3 results.

## 6. Finding errata

The frozen finding records and registers are historical snapshots and are not edited (protocol Section 13.2). The defects below trace to them and continue the numbering of the U4 record (FE-03 to FE-12). The 0.4 drafts cite these entries where a correction departs from a finding.

| Erratum | Record | Defect | Source | Raised by |
|---|---|---|---|---|
| FE-13 | F-S08 O028 | It reports that Poplin says Murai intends full retirement. The line is Attenborough's, and it is hearsay (聞くところでは). The review cited O027 for this; the bullet is in O028. | M10-C09 §Ⅴ L443–445 | G5-F08 |
| FE-14 | F-S11 O044 (Kempf) | "Warm plain speech to his son: 「あたりまえだ、帰ってくるさ」". The line answers his wife. | M03-C04 §Ⅳ L263–265 | G2-F06 |
| FE-15 | F-S12 O067 (interpretation) and reconciliation register R-048 | "The only Frederica わたくし found" and "a single occurrence". A second instance is to Bucock in private, with ですわ. | M03-C06 §Ⅱ L205 | G1-F07 |

## 7. Open leads

Recorded for any later review; none is applied:

- **Hilda and Oberstein (G1-F10).** Whether she declines to turn her closeness to Reinhard against a harsh but principled official. The only attestation is narrated interior inside a released probe window.
- **Reuenthal toward despised opponents.** The group 3 review notes that his voice table has no row for きさま to Lang and Trunicht.
- **Hilda's honorifics toward Annerose** (addendum, MINOR, PROBE_WINDOW_ONLY): でいらっしゃいます and あえて申しあげます exceed the row's "です/ます". No independent window was found.
- **Rubinsky, L-22 item 1.** RU3 omits the whereabouts question (M10-C03 §Ⅲ L267); not a losing dimension.

## 8. File digests

The 0.4 edits are targeted replacements. Each carries an inline tag `[0.4: … (U5 Gn-Fnn)]`. The earlier wording stays recoverable from the previous commit. Each changed model's `model_version` line now reads `LOGH-MACRP-01 draft 0.4` (or `compact draft 0.4`) with this record named, followed by `Before U5:` and the previous version line.

The relationship table and register matrices were regenerated mechanically, with the same generator, from the models after the 0.4 fixes. Regenerating from the models before U5 reproduces, byte for byte, the generator output behind the committed 0.3 files, so the generator is unchanged. The new output differs from 0.3 only in rows from the changed models and in the added revision note. The discrimination matrix is hand-assembled. Eight of its cells restate claims that the 0.4 fixes changed, and only those cells were edited.

| File (under the run directory) | Before U5 SHA-256 | Draft 0.4 SHA-256 |
|---|---|---|
| `drafts/LOGH_MACRP_01_DIRECTED_RELATIONSHIP_TABLE.md` | `6425ecdec2674f9a64ddf35a32321e82fc47ad90def3c5b6052f8f41926e8df9` | `5718559185aeb5fce693b8d712683c33e9bfff4e58a344a5ed92a60eb0690367` |
| `drafts/LOGH_MACRP_01_DISCRIMINATION_MATRIX.md` | `cdd65da4ca74a6e4ef402b4ac54207b6dfda2b084cead45f1eb1b9e80888b992` | `d78f558ed155aa81f1595750fb5582a8fef0f379833436cfebca01d2c2457c00` |
| `drafts/LOGH_MACRP_01_JAPANESE_REGISTER_MATRICES.md` | `16480ae035d560104af616ed553502d341dc8c65007c7ca00cabc7ad136f51e3` | `ffca5a83442c75bbe138a222cc805817b788bbb2bad65a55ecae982192adc042` |
| `drafts/models/LOGH_MACRP_01_COMPACT_BORIS_KONEV.md` | `3807850d5d028a3235644abbc39ef7a3d1178320bd5fbeae909778c5a9572235` | `62d3619c33c35647307cff55484958f59ed390b4b6c4ab7b2e7e057086cf51d2` |
| `drafts/models/LOGH_MACRP_01_COMPACT_EVANGELINE.md` | `0086bb3f30f255460d26d7f08befb0d53fc34864cd616c0ef881c2a50074645e` | `9aab115da5a109ceb3742a21a06839383669df7d98c322b3252c344a58f1b218` |
| `drafts/models/LOGH_MACRP_01_COMPACT_IVAN_KONEV.md` | `1eb97282f9795a6daa3f8ec35f24b96409ef76eda0059f04daf960465b9095ff` | `06eacb36b10fbb36ae67e4ce6b065127920b2342c96f9209347ae336ed0bf4e4` |
| `drafts/models/LOGH_MACRP_01_COMPACT_KEMPF.md` | `8da1c76514a4bed8fb3ceb42e21ebff691a47446fc9bf75485717892dabab3a1` | `8c8d1287f44402d9ba352ee5b931f6ee43fa926db627e788d6344d9a2fe5a13a` |
| `drafts/models/LOGH_MACRP_01_COMPACT_LICHTENLADE.md` | `6fbf177a7f53bd4c29fd7e0553865d00a073bc9ee64f089b2b0bb1d330de7ac4` | `74b984d097675d6d7299a655409d68d4b13871d9094fd0e9fe352535c0d93186` |
| `drafts/models/LOGH_MACRP_01_COMPACT_LITTENHEIM.md` | `aa24ae80835da765bc16fb3fc3eeda86e559c87ca513632a0eefae0bd66defdf` | `5a898dd474d107832d85b0006336e974f5cb788bd7cb2aaa29fa1a83bd33fedf` |
| `drafts/models/LOGH_MACRP_01_COMPACT_LUTZ.md` | `b772708e06537184a6d7066e7ab5a8a4aff415623b6d1747f87edb36bd3ac1f2` | `afa544fc6d8c3fce0919ebbd7560cab4f8ae8a4f419386519f8507221ed32421` |
| `drafts/models/LOGH_MACRP_01_COMPACT_MURAI.md` | `64fb64d4ac989a811fa10a1f78091b4da61a91c9780f9699e07b6543a4167d47` | `ba4f21205baca192eda65d79f315db9869bbfd67bd533d8fa68581605dc62dd7` |
| `drafts/models/LOGH_MACRP_01_MODEL_ANNEROSE.md` | `7111c1b9c1259d4a03d9d468a1e42c8ff13a7e88d9d0eef623591c89395eca76` | `e5b69d4e292ef8ae587b8470b275ac60ff3ad8d85f1cf2c4453b5fa21f68d75a` |
| `drafts/models/LOGH_MACRP_01_MODEL_BITTENFELD.md` | `a5a39b2adda066f28a31370845c1119387d08c7cba5cccd62047c04a02c9ea40` | `e8ac89ea894f03bddb83256e142ca1bd251012b8293ec1217679144cd77e75a1` |
| `drafts/models/LOGH_MACRP_01_MODEL_FREDERICA.md` | `06106a6d8f08db3917113791d24e2dc479fc0b5b04b4c08267cc58a9c4155d68` | `6c247e42456f44bf6564c71f65f7b43f85ff1cba7fdccfeea7eef96c1acf914c` |
| `drafts/models/LOGH_MACRP_01_MODEL_HILDA.md` | `dacb80637e978c9401f4eed65054644ea0e1280b897de6ca04bf15c082e06637` | `0d7db2044d3b2c5ce9798085e64bee9f5147706eb90e1722ece69e20dbaa6505` |
| `drafts/models/LOGH_MACRP_01_MODEL_JULIAN.md` | `ddf15e6b38d91fdb508e41632b2ead24971ee2bfd97504134832635ca62a12ad` | `6756289e4c5019ee2c46e3d41518984aa3a7b757fb3051129cf33f6b0cd390b6` |
| `drafts/models/LOGH_MACRP_01_MODEL_KESSLER.md` | `3390e2caf22c533d66efd906ef0c7e54a3ef0eb52b598f9395619fbd490028fa` | `36e1601920e7d53e6f2fb6827c745835ab6c9230863bc823b483b8bb65769b4f` |
| `drafts/models/LOGH_MACRP_01_MODEL_KIRCHEIS.md` | `ee0252b4d584a7d5c5021dcd3b02b82861a80b491301ccc1d3dd39b5a4e61a8f` | `0762d0eb0b71e3679ef05a498856b1ca5e825968968e0d5f70d3dac92ead6cc9` |
| `drafts/models/LOGH_MACRP_01_MODEL_MITTERMEYER.md` | `6c62ef8e00eb149c7be3b5fd5f0be55c1701f80cc630cf4100c0ae58397fda0d` | `b579497ea4b0b104ad323535d43cff4d67d9093fc6965869c089500351684edc` |
| `drafts/models/LOGH_MACRP_01_MODEL_OBERSTEIN.md` | `e52ae4bde010831115d4cc0184912f6a9c13e866126a4519853e59a33a029e3d` | `122760d194109e5bd20de80ad31d55a401d4590fd755e656135287057bfab84b` |
| `drafts/models/LOGH_MACRP_01_MODEL_REINHARD.md` | `45d67afeda6d46d14277b50d9abf7ed9c4eca3e8334b5766394ee37e78fd144d` | `6301e5510c879173c798b1532f3ce6261ef3a695c6dde19ea8ece5b2c416e216` |
| `drafts/models/LOGH_MACRP_01_MODEL_REUENTHAL.md` | `9cd948c9601a2f43d3196882404b7f1ec9ac2619f6dc9c0d2c253e4424774dc4` | `5d93b6531ce8c790a1730519bbd008815114bac6e9f060830cf3c08b6c77434e` |
| `drafts/models/LOGH_MACRP_01_MODEL_RUBINSKY.md` | `294f678e34f2d3761e63288c1e5ed021efbfadf36b43c64118caa68432a25888` | `61d1feddd8bfeae94932e463ac6475597e67aa5f2780945c4d4408106b2b5fd9` |
| `drafts/models/LOGH_MACRP_01_MODEL_SCHONKOPF.md` | `f67eb68fe3362945fb96e1002bbacd0940d2a0007acd4981ab6c0e0f9a8b63b7` | `0ffb0b463779a5bc1ab7e3f21cdae84c5b6dad6110ff7f3b56e8c1159aa8831b` |
| `drafts/models/LOGH_MACRP_01_MODEL_TRUNICHT.md` | `a594675300493627513f78afa12675a5062a54ef44f5331d80e3f71fde54d2e6` | `b5f1e8686be955c70ee9ae1c058c2867210f88e5b93bab5b991fbd503fb0a715` |

The other models, the qualification record, the finding records and the registers are unchanged.

## 9. Evidence level

- **Level.** Every 0.4 change is a *source-verified correction* (protocol Section 11): a claim corrected against direct source inspection, with its locator.
- **Untested.** No 0.4 change has been tested. The tranche 4 and U3 probes are released, and U5 read them, so they cannot test 0.4. A test of 0.4 needs a fresh sealed probe set designed and sealed in a separate context before it is run.
- **Exposure.** The reviewers and the principal read released probes, bases, responses and judgments. The overfitting guard (Section 3) kept probe scenarios and answers out of the drafts, but a future test must treat the U5 item windows as known to the revisers.
- **Coverage.** U5 is targeted, not a census. It reviewed the draft statements that the losing responses drew on, plus the silences the reviewers judged relevant, in 30 items across 22 subjects. Each review states its own limits (each record, Section 7).
- **Recurring defects.** The five reviews independently found the same kinds:
  - voice rows without an addressee, setting or frequency condition;
  - single instances presented as rules;
  - retrieval gaps hardened into negative claims;
  - an addressee dropped when a finding was compressed into a row;
  - negative rules without the condition under which they change;
  - frozen observations never integrated into the drafts.

## 10. Status

- **Acceptance.** Unchanged: the 22 subjects stay NOT_ACCEPTED (run record Section 12.2).
- **Pass state.** Blocked, awaiting the owner's decision H2 and any fresh sealed test of draft 0.4.
- **Authority.** The 0.4 drafts, like every draft in this run, are `draft_noncurrent` and outrank neither the frozen finding records nor the frozen release.
