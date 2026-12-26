---
title: "REV-F-MAYU — fidelity review of the Kuroe Mayu monograph draft v0.1"
artifact_id: "REV-F-MAYU"
artifact_type: macrp_fidelity_review
run_id: HIBIKE-MACRP-2026-12-A
participant_role: "Reviewer A — fidelity (MACRP protocol §10.1; initiation §5.5.1 acceptance item 2; generic method §17)"
subjects: [Kuroe Mayu]
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
reviewed_artifact:
  path: "<working plane>/drafts/MAYU/HIBIKE_MAYU_CHARACTER_MONOGRAPH.md"
  sha256: 8676bf403439da3769b377e5549f8a8bb49397b3becf1a0bd28b2ef1c037332e
companion_files_read:
  - path: "drafts/MAYU/INT-MAYU_RECONCILIATION.md"
    sha256: 0ec3054cc69e6f694520d560939ef2addd7d6bdccfb9954c448691ad838bf862
  - path: "drafts/MAYU/INT-MAYU_LEDGER_CHANGES.md"
    sha256: 1b28afc2b7bf159d20e57d9c2782d1561e596c98d123c8dee4df1d24eb69e09a
---

# REV-F-MAYU — fidelity review of the Kuroe Mayu monograph (draft v0.1)

## 1. Receipt

**Role.** Participant REV-F-MAYU, Reviewer A (fidelity), run HIBIKE-MACRP-2026-12-A, stage 4. I did not write the draft and have no part in its revision.

**Context separation.** I worked in an independent subagent context. My only instruction was the principal's launch message, which named the five packet files and their hashes, the output path and the reply format. It gave no diagnosis of the draft. I read no other participant's output.

**Packet verification.** All five SHA-256 values named in the launch message matched:
- `COMMON_PACKET_W2.md` 40eb959347d989f75bea92e925353412934a20da9e76696c30d90a60dbe570c1;
- `COMMON_PACKET.md` 52dc497c1b80969519d8c8f930ad84951478837869a4a3bc80642d4b8966d31b;
- `AMENDMENT_A3.md` f9b76c8a2267a8d80079a9f47c710012da460bcb9b84d7e63f88f1f26a12f642;
- `AMENDMENT_A4.md` f4c38a14cb5e236693e550ec2b47ee1f2ae88b06f63c32d82a781808f9514fb8;
- `REV-F-MAYU.md` bc4130ffa08d6eee6aa1e2609c1066b3d07c7b9814de0dc74e772c486d3c408e.

W2 makes `AMENDMENT_A1.md` binding, so I also read it in full. No hash was given for it; I computed da9f892a3442d3a4efdc662c2d1ab4aa2921cc141039165b4e65331018c7bf08. The draft's hash matched the brief. Companion hashes are in the front matter.

**Inputs actually inspected.**
- The draft, read in full.
- `INT-MAYU_RECONCILIATION.md`, read in full.
- `INT-MAYU_LEDGER_CHANGES.md`: one Grep for the items my corrections touch. I saw only its lines 59, 77, 80, 95, 122, 126, 157, 162, 337, 358 and 378; lines 95 and 126 were truncated in the display.
- Governance, read-only:
  - protocol §10 heading and §10.1 (protocol l.431–436), plus a Grep listing of the §10.2–§10.4 headings;
  - generic method §17–§19 (l.276–294). The display ran to l.300, so it also showed the §20 text and the §21 heading, which lie outside the authorized §14–§19. I made no use of them.
- Baseline artifacts under `series/sound-euphonium/`: none opened. I saw baseline wording only where the ledger change set quotes it (l.122, l.157).
- `findings/`: nothing read. Other drafts: none. `coordinator/`, `probes_custody/`, web, git: never opened or used.

**Source ranges actually read** (working-plane text; every paragraph displayed in full):

| Volume | Ranges | Paragraphs |
|---|---|---|
| V11 | S02 P0133–0136, P0183–0200, P0342–0348, P0819–0829, P0955–0963; S03 P0192–0200, P0229–0234, P0244–0249, P0785–0796, P0828–0841, P1053–1059; S04 P0039–0045, P0083–0101, P0127–0133, P0257–0276, P0315–0322, P0486–0492, P0515–0520, P0539–0547, P0558–0568, P0696–0699, P0738–0744, P0765–0775, P0932–0938, P0991–0995, P1008–1022, P1036–1042, P1153–1163 | 264 / 3495 (about 7.6%) |
| V12 | S02 P0149–0153, P0190–0194, P0549–0553, P0561–0566, P0578–0590, P0597–0599; S03 P0047–0052, P0155–0161, P0165–0179, P0186–0199, P0216–0225, P0371–0385, P0437–0443, P0449–0460, P0518–0533, P0723–0728, P0736–0740, P0766–0775, P0841–0847, P1125–1129, P1135–1143; S04 P0125–0143, P0161–0166, P0317–0321, P0339–0352, P0362–0368, P0375–0395, P0475–0478, P0802–0809, P0826–0837, P0847–0851, P0864–0867, P0878–0882, P1086–1093, P1194–1199 | 305 / 3315 (about 9.2%) |
| V14 | S04 P0007–0017, P0062–0069; S06 P0060–0077, P0087–0098, P0103–0105; S09 P0001–0013, P0024–0027, P0036–0039, P0083–0096, P0100–0108; S10 P0016–0023, P0030–0033, P0038–0087; S14 P0455–0465, P0580–0586, P0781–0789, P0815–0848, P0856–0858, P0870–0874 | 227 / 2166 (about 10.5%) |
| V06 | S03 P0363–0367 (to identify the volume's single 真由 hit) | 5 |
| others | none | 0 |

**Bound statement (W2 §2, A1, A4).**
- **V14 is marginally above "about 10%".** It reached 10.5% before my first coverage check. I read no V14 paragraph after that check, and I recorded what I could not check as limits (§2).
- **Windows.** Most windows are the located paragraph with five or fewer paragraphs of context on each side.
- **Two windows approach a whole-scene read**, because the draft cites locators densely in both and the union of ±5 windows covers nearly the whole span:
  - V12 S04 P0339–0395, the stair landing: 42 of its 57 paragraphs. Cited locators are P0340, P0350, P0365, P0367, P0377–0380, P0390, P0391, P0393 and P0395.
  - V14 S10: 62 of the section's 87 paragraphs. Cited locators are P0019–0022, P0032, P0039–0048, P0054, P0056, P0061–0063, P0066 and P0068–0087.

  I disclose both as A4-sensitive.
- **Locator-only searches.** Name searches displayed locators without text: 真由/黒江 counts for V01–V14, and the own-sample candidate list (§4).

**Order of work.** I read the draft and the reconciliation record (interpretation) before opening the source. My verification was therefore not blind. I chose the own-sample occurrences from a locator-only list of name hits, before reading their text.

**Probe material seen.** None.

**Amendment A3 statement.**
- (a) I never used, listed or opened the runtime's shared session scratchpad or any of its subfolders. One disclosure: early on I ran `ls _scratch` on the **working-plane** `_scratch/` folder. It displayed the names of other participants' folders. I opened none of them.
- (b) I never opened, read or ran any file there that I did not create. I never touched `draw.py` or anything in a folder named `pd3`.
- My helper files are in `_scratch/REV-F-MAYU/` only: `rd.py`, `loc.py`, `uncited.py` and `readlog.tsv`. I ran them with `python -I`.

**Auto-loaded instructions observed.** The runtime displayed:
- the workspace `AGENTS.md`;
- the user's memory index;
- a git-status snapshot of an unrelated branch;
- a commit-attribution reminder;
- a skills list, MCP server notes, an auto-mode note and a deferred-tool list.

I used none of these as evidence.

**Latent-knowledge statement.** I recognize the work and have general latent familiarity with the franchise. While attributing the speakers at V14 S14 P0820–0825, recalled franchise knowledge briefly came to mind. I settled the attribution from the text alone: Mayu asks Kumiko at P0818, and Kumiko asks Mayu at P0827. I used no recalled event or detail as evidence.

**Observed settings.** The runtime exposes model identifier [model identifier withheld: operator rule, no model identifiers in repository artifacts; as recorded by the participant; matches the owner-specified model: yes]. Effort: UNKNOWN.

## 2. Sampled scope

**What I checked.** Statuses use generic method §17. The denominators are the items listed in §3.
- **Boundary.** I parsed every locator in the draft (473) and in the reconciliation record (382). All lie in V11, V12 or V14 and within their sections' paragraph ranges. The only parser exceptions are bare `S06`, `S09` or `S10` written without a volume, which the draft uses as shorthand for V14.
- **Absence claims, by name count.** Mayu has no name hit in V01–V10, V13 or V12 S05. The single V06 hit is 真由美, a different character (V06 S03 P0365).
- **Mention density.** The draft's counts of paragraphs naming 真由 or 黒江 reproduce exactly: V11 204, V12 226, V14 237.
- **Priority claims.** I checked all of the draft's §24 priorities against source:
  - all eight MM1 offers;
  - MM3's grade-6 and Kitauji instances;
  - the MM4 instances in V11–V12;
  - the V14 S10 chronology;
  - all five norm-check addressees;
  - Kumiko's speech and Mayu's unshown response.
- **Coverage.** Every mechanism, every state boundary, every voice-table row and a sample of load-bearing claims in §§1–22. The table in §3 lists each item checked, with locators.
- **Own sample.** 16 uncited name-hit occurrences in V11 and V12, of which 10 were testable.
- **Reconciliation spot-check.** 32 register rows.

**What I did not check (limits, not verified).**
- **V14 outside my windows.** The V14 bound left these unread: S01, S02, S03 and S15 entirely, and S14 outside P0455–0465, P0580–0586, P0781–0789, P0815–0848, P0856–0858 and P0870–0874. Claims resting only there remain specialist-inspected or integrator-read, not reviewer-verified. They include:
  - the exam and first-choice pass (S14 P0083, P0317, P0391, P0476);
  - souvenirs (P0475–0490);
  - the 愛してる game (P0694);
  - Okinawa plans (P0599, P0611, P0888);
  - the staring exercise (P0795–0799);
  - P0810–0811;
  - the boys' hearsay (S03), the tako party (S02), Kanade's April interior (S01) and the necklaces (S15).
- **V11–V12 occurrences the register marks specialist-only (S) and I did not open.** Examples:
  - V11 S02 P0718–0741 and P0940–0954 (origin of the ママ nickname);
  - V11 S03 P0474–0520, P0546–0560, P0769–0784, P1108–1113 and P1143–1171;
  - V11 S04 P0577–0593 and P0612–0619;
  - V12 S03 P0512–0516, P0535–0594, P0619–0623, P1100 and P1180–1239;
  - V12 S04 P0396–0447, P0605–0620, P0915–0962 and P1212–1216.
- **Reread-scale claims cannot be verified under A4.** These are §12's turn-shape statistics (394-turn concordance, mean turn length, ね frequency, the 140-token 私 count) and §15's gesture counts (head tilt about 17, drooping brows about 10). So are the corpus-wide negative universals: the first-name request is never renewed; never 久石さん; no keigo to juniors; no anger anywhere.

**Non-exhaustiveness.** Nothing here implies exhaustive verification. A PASS means the claim held in every window I read, not that I read every relevant window.

## 3. Rule-by-rule table

**Status key.**
- `PASS`, `PASS_WITH_BOUND`, `NEEDS_TARGETED_SOURCE_REVIEW` and `INSUFFICIENT_EVIDENCE` are the generic method's §17 statuses.
- Where a cited locator **contradicts** the claim, I record `INSUFFICIENT_EVIDENCE (contradicted)` and point to the required revision.
- RF-nn refers to §6.

### 3.1 Mechanisms (§7)

| Item | Locators checked | Status | Note |
|---|---|---|---|
| MM1 Offer, don't act | V11 S04 P0087–0101, P0558–0568, P0765–0775; V12 S03 P0165–0179, P0441, P0449–0460, P0520–0533, P0768–0771; V12 S04 P0128–0142, P0350, P0384–0395; participation V11 S04 P0698, V12 S03 P0438, V12 S04 P0866; Seira contrast V11 S04 P0098–0099 | PASS_WITH_BOUND | The pattern holds. There are eight offers, none enacted. Offers continue after P0524. She says she never wanted to withdraw at Seira (P0099). **Bound:** the trigger, the addressee and the recipient conditioning overstate Kumiko-specificity in V11 (RF-03) |
| MM2 Inclusion and memory over distinction | V11 S03 P0793; V11 S04 P0767–0772; V11 S02 P0824–0828; V12 S04 P0363–0367, P0375; V14 S06 P0089–0095; V14 S10 P0032, P0077 | PASS | The おまけ framing (V12 S04 P0367) and the reunion motive (V14 S06 P0093) are exact. "Effort can go unrewarded" is an acceptable paraphrase of V11 S04 P0770. Kanade's uptake is 温情 (P0771) |
| MM3 Self-adjustment | V14 S09 P0024–0027, P0036–0039, P0083–0092; V11 S04 P1039–1041; V14 S06 P0071–0077 | PASS | 本心 (P0027) and the reinforcement (P0092) are exact. P1041 concerns her conduct, which fits MM3. Its reuse in §16 and §18 is wrong (RF-07) |
| MM4 Asymmetric persistence | V11 S04 P0259–0268, P1008–1022; V12 S04 P0377–0395, P0829–0834; V14 S04 P0066; V14 S14 P0856–0858, P0870–0873 | PASS_WITH_BOUND | Agata: she backs off at once (あっさり, P0266). **But** with the title of Kumiko's piece she asks two more gentle questions after Kumiko's evasion (P1013, P1015) before leaving (RF-06). Each self-exclusion refusal yields to a single override (P0830; V14 S04 P0066; V14 S14 P0872), so "persists" fits only the cross-scene offers and the sincerity claim (P0377–0395). Not checked: V14 S14 P0694; whether the first-name request is ever renewed |
| MM5 Behind the camera | V11 S04 P0486–0492, P0515–0520; V12 S02 P0597–0599; V12 S04 P0133, P0826–0837, P1086–1093; V14 S04 P0062–0069; V14 S09 P0013 | PASS_WITH_BOUND (core); three evidence items fail | The core holds: she photographs, dislikes being photographed (P0518, P0520), and yields under a pull or insistence. **Failures:** the embarrassment and the Kumiko wish at V14 S04 belong to Reina (RF-01). The wall photos at V12 S04 P0133 predate her membership (RF-04). V12 S04 P1092 is probably the printed copy of the P0837 photo, so it cannot show the aversion persisting afterwards (RF-04). V14 S09 P0013 goes on to note the merits of attention (optional O-01) |
| MM6 Norm-check | V11 S03 P0835–0838; V11 S04 P0091, P1039; V12 S04 P0135–0138 | PASS | Addressees confirmed: three to Kanade, one to the group, one to Kumiko. She never retracts (V11 S04 P0093–0101; V12 S04 P0138) |
| MM7 Permission-framed joining; refusal template | V11 S04 P0259–0275; V12 S03 P0530–0533; V14 S04 P0010, P0066; V14 S14 P0858, P0871–0873; own sample V11 S04 P0316–0321 | PASS | Hesitant yes (P0273–0274). Accepts the stated reason, which is a lie (P0262–0265). Refusal 少し強い (V14 S04 P0066, Reina's view). Not checked: V14 S14 P0441, P0475–0490 |
| MM8 Approach and touch | V12 S02 P0580, P0584; V12 S03 P0048, P0176–0179, P0450, P0769–0771, P1139–1141; V12 S04 P0340, P0391; V14 S14 P0819; V14 S06 P0063; V11 S04 P0993–0995 | PASS_WITH_BOUND | The touch inventory holds where read. **Bound:** of the three "seeks out someone practising alone" instances, only V12 S04 P0340 supports the claim (RF-05). Not checked: V11 S03 P0515 |
| MM9 Non-escalation | V12 S03 P0524–0533; V11 S03 P0839–0841; V11 S04 P0771–0775; V12 S04 P0362–0395; V14 S10 P0022–0023, P0043; V14 S09 P0083–0088; own sample V11 S04 P0540, V12 S04 P0164 | PASS | No heat in any window read. The appraisal cites V14 S09 P0007 as [B], but it is focal narration and should be [A] (RF-10e) |
| MM10 Outcome reception | V11 S04 P0742; V12 S03 P0441, P0453–0455, P0843; V12 S04 P0881; V14 S10 P0046–0049 | PASS | The Supporting list should flag OCC-051 as a report via Midori (RF-10j). Kanade's narration that Mayu is fully satisfied with losing (V14 S10 P0049) is uncited (O-02) |
| MM11 Rule-seeking through her own principle | V14 S09 P0100–0106; V12 S03 P0380; V12 S03 P0524 followed by P0770; V12 S04 P0365 | PASS | Deference first (彼女がそう言うのならば), then her own principle (P0106). Exact |
| Arbitration summary | as above | PASS_WITH_BOUND | Two rows need bounds. "Self-exclusion until override": in every checked case one override sufficed. "Self-benefiting wish vs reluctance: yield": gentle follow-ups occur first (P1013–1015) |

### 3.2 State boundaries (§2 table and §18)

| State | Locators checked | Status | Note |
|---|---|---|---|
| `MAYU@PRE_KITAUJI` | V14 S09 windows; V12 S04 P0365 | PASS | Seira's rule, its 向上心 criticism and the grade-6 repair are all placed correctly |
| `MAYU@V11_ARRIVAL` | V11 S02 P0133–0136; V11 S04 P0696–0699; V12 S02 P0581–0583; V11 S03 P0246–0248 | PASS_WITH_BOUND | Anchors confirmed. Minor: "Kumiko's inherited piece" is listed as unknown, yet by P1014–1016 she learns it was taught by someone, probably a senior |
| `MAYU@V11V12_KYOTO_A` | V11 S04 P0698, P0738–0744; V12 S03 P0186–0191 | PASS | — |
| `MAYU@V12_KANSAI_SOLOIST` | V12 S03 P0438–0441, P0453–0460, P0524; V12 S04 P0384–0386, P0804 | PASS | Kumiko's demand for a fair, full-strength contest is at P0384–0386 |
| `MAYU@V12_NATIONAL_A` | V12 S04 P0864–0881; V14 S10 P0016–0087 | PASS_WITH_BOUND | Chronology correct: asked after the result (P0020); before nationals (P0061–0063). **Knowledge slip:** "for Kumiko's sake" is Kanade's unspoken thought (P0062). Mayu hears only the demand (RF-09) |
| `MAYU@V14_POSTRET` | V14 S14 P0819–0848, P0856–0874 | PASS_WITH_BOUND | Start anchor P0083 not checked (V14 bound) |
| Unresolved placement of V14 S02–S04 | V14 S04 P0009 | PASS | Club season confirmed: a career session, with club practice afterwards |
| Absence in V01–V10, V13 and V12 S05 | name counts | PASS | Name-based only; pronoun-only presence is untested |

### 3.3 Voice (§12) and relationship-conditioned voice table (§13)

| Item | Locators checked | Status | Note |
|---|---|---|---|
| Family register is standard Japanese | V11 S02 P0185 | PASS | — |
| Hakata line is play | V11 S02 P0193–0196 | PASS | — |
| One やし token; HYPOTHESIS | V11 S03 P0793 | PASS | — |
| Does not join Kansai banter | V11 S02 P0186–0190 | PASS_WITH_BOUND | One scene, and silence only |
| Politeness scope | V11 S02 P0135; V14 S09 P0012; V14 S14 P0786 | PASS_WITH_BOUND | Consistent in every window read. Universality not checkable |
| Signature constructions 1–4, 6, 7 | V11 S04 P0272; V12 S03 P0530; V14 S04 P0010; V12 S04 P0829; V14 S14 P0858; V11 S03 P0836; V14 S06 P0089; V11 S02 P0826; V14 S10 P0048; V11 S03 P0832–0833 | PASS | Construction 5 (受け売り, V11 S03 P1157) not checked |
| Under pressure | V12 S03 P0525–0526; V14 S10 P0022–0023, P0039 | PASS | — |
| Turn statistics; 私 count; §15 gesture counts | — | INSUFFICIENT_EVIDENCE (for this review) | Reread-scale; keep the specialist-count label |
| Row: Kumiko | the Kumiko windows above | PASS | — |
| Row: Kanade | V11 S03 P0232, P0840; V14 S06 P0071; V14 S10 | PASS_WITH_BOUND | Two items not checked: あなた before learning her name, and "never 久石さん" |
| Row: Reina, Midori, Hazuki, Tsubame | V11 S04 P0093, P0318–0320; V12 S03 P1125; V14 S14 P0457 | PASS | Her address to them. Their address to her is a separate §1 error (RF-10a) |
| Row: juniors | V12 S02 P0150 | PASS_WITH_BOUND | Task imperatives not checked |
| Row: boys | V12 S03 P0218, P0222; V14 S14 P0835 | PASS | — |
| Row: Hashimoto | V14 S14 P0781–0788 | PASS_WITH_BOUND | Form confirmed. "Proposes a frame" overstates (RF-08) |
| Row: Taki | V11 S04 P0699; V12 S03 P0440; V12 S04 P0866 | PASS | — |
| Row: parents | V11 S02 P0185; V14 S04 P0014 | PASS | — |
| Row: self-introduction | V11 S02 P0135–0136 | PASS | — |
| Row: childhood peers | V14 S09 P0024, P0083, P0088 | PASS_WITH_BOUND | S09 P0074 not checked |

### 3.4 Other load-bearing claims

| Claim (draft §) | Locators checked | Status | Note |
|---|---|---|---|
| §1 structural limit: Kumiko cannot read her, later finds her easy to read | V11 S03 P0796; V11 S04 P0563, P1159–1163; V14 S14 P0847–0848 | PASS | "Kumiko says" here is narration, not speech (minor) |
| §1 names and address | V11 S02 P0186; V11 S03 P0790; V11 S04 P0092–0094; V12 S02 P0192; V12 S04 P0848; V14 S10 P0085; V14 S04 P0015–0017; V11 S02 P0957 | INSUFFICIENT_EVIDENCE (contradicted) | Hazuki calls her bare 真由, not 真由ちゃん (RF-10a). The rest holds. Origin of the ママ nickname not checked |
| §2 circumstances | V14 S09 P0002–0004; V11 S03 P0790–0791 | PASS | — |
| §3 identity thesis | synthesis | PASS_WITH_BOUND | Depends on RF-03 (MM1 trigger) and RF-04 (persistence after the photo) |
| §4 story-time changes | V12 S04 P0395, P0826–0837, P1092; V14 S10 P0083–0087; V14 S14 P0459, P0825, P0840 | PASS_WITH_BOUND | Item 2's "aversion persists afterwards (P1092)" is unsupported (RF-04). Item 4: the wish for mundane talk predates retirement by her own account (P0840; O-05) |
| §4 re-readings by others | V14 S10 P0068–0077; V14 S14 P0847–0848; V12 S04 P0477 | PASS | — |
| §5.1 personal history | V14 S09 P0001–0108 windows; V11 S02 P0821; V11 S03 P0785–0791 | INSUFFICIENT_EVIDENCE (contradicted) for the Seira request; PASS otherwise | The request to her parents to finish at Seira is not in the text (RF-02). "She says she has never shouted" is narration (RF-10e) |
| §5.2 wants | V12 S03 P0168; V14 S09 P0008–0010; V14 S10 P0054, P0044, P0072; V11 S03 P0793, P0246; V11 S04 P0767–0770, P0127–0131; V14 S06 P0071–0077, P0089–0095; V11 S02 P0824–0828; V12 S03 P1139–1141; V12 S04 P0339–0395; V14 S14 P0828 | PASS_WITH_BOUND | The hug condition is at P1141 (RF-10d). Exam locators not checked |
| §5.3 fears | V11 S04 P0083–0101, P0772; V12 S03 P0377; V11 S03 P0793; V14 S14 P0457–0464; V14 S09 P0006, P0096 | PASS | V11 S02 P0171 not checked |
| §5.4 shame: embarrassment in the V14 S04 photo is Reina's perception | V14 S04 P0062–0069 | INSUFFICIENT_EVIDENCE (contradicted) | The embarrassment is Reina's own (P0068), and so is the wish (P0069). Mayu shows a calm smile (RF-01) |
| §5.5 identity claims | V11 S02 P0200; V11 S03 P0196; V12 S03 P0194, P0198, P1127; V12 S04 P0138; V14 S06 P0104; V14 S14 P0833 | PASS | The いつも正直 locator is P0138 (RF-10c) |
| §6.1–6.5 attention and perception | V11 S03 P0232; V14 S14 P0835; V12 S04 P0804; V12 S03 P0377, P0380, P0382–0383, P0454; V11 S04 P0260–0274; V12 S02 P0550–0551; V14 S06 P0063; V11 S02 P0826 | PASS | — |
| §6.6 self-disclosure deflection | V12 S03 P0155–0161, P0166; V14 S09 P0004 | PASS_WITH_BOUND | The transfer denial is her own speech at V12 S03 P0166. V14 S09 P0004 only narrates the postings (RF-10b) |
| §8 conflict and repair | V12 S03 P0520–0533; V12 S04 P0126; V14 S10 P0078–0087; V14 S09 P0083–0096 | PASS | Visible dejection at P0525 is uncited (O-03) |
| §9.1–9.3 care, attachment, romance | V11 S04 P0133; V12 S02 P0587–0589; V14 S09 P0036, P0090, P0094; V14 S14 P0828–0842 | PASS_WITH_BOUND | Most care items are specialist-only. S09 P0090 says she declined **all** later confessions |
| §10 heuristics | V14 S09 P0008–0010, P0092; V11 S04 P0101; V14 S10 P0054; V14 S06 P0098; V11 S03 P0833; V12 S03 P0198–0199 | PASS | — |
| §11 self-deception and influence reading | V12 S02 P0563–0565; V11 S02 P0821–0822; V12 S03 P0169, P0175, P0195–0199; V14 S09 P0027, P0039, P0102–0106; V14 S10 P0056 | PASS_WITH_BOUND | The moving row depends on RF-02. 意図的に modifies the lip-pursing, not the gaze. "As her own technique" is an inference (RF-10f) |
| §14 preference rows (sampled) | photography, being photographed, attention, bento, lunch with Tsubame, gym clothes, seated playing, ensemble, Asuka's piece (V11 S04 P1009), poor playing, getting along, camps (V12 S03 P0050), Agata, night walk, letter, Tokyo plan, moving | PASS_WITH_BOUND | Three corrections: bento "every day" is overstated (RF-10g); the Agata row cites the wrong window (RF-10h); the moving row needs RF-02 |
| §15 embodied behavior (sampled) | V11 S03 P0197; V11 S04 P0042, P1155; V12 S03 P0169; V12 S04 P0385; V14 S06 P0088; V14 S10 P0023, P0039; V14 S14 P0465 | PASS_WITH_BOUND | Counts not verifiable. "Grips her own upper arm" (V14 S10) not checked |
| §16 competence vector | V11 S02 P0961–0963; V12 S04 P0477; V14 S10 P0046–0048; V14 S14 P0457–0464, P0582–0585 | PASS | Not checked: V14 S01, V14 S06 P0052, V12 S03 P0582 |
| §16 pedagogy | V11 S04 P1039–1041; V14 S14 P0781–0788 | INSUFFICIENT_EVIDENCE (contradicted) for "asks to be corrected on the soli"; PASS_WITH_BOUND for Hashimoto | RF-07, RF-08 |
| §17 authority and institution | V12 S03 P0194; V11 S03 P0785–0789; own sample V11 S03 P1056; V12 S04 P0803–0808, P0848, P0851 | PASS_WITH_BOUND | "Constructive frame" with Hashimoto overstates (RF-08) |
| §20 negative constraints | all windows | PASS_WITH_BOUND | Consistent everywhere I read. Several bullets need the "in sampled contexts" scope the draft uses elsewhere |
| §21 uncertainty rows (sampled) | V12 S03 P0385; V14 S10 P0043; V14 S14 P0459/P0585; V14 S06 P0075–0076; V11 S02 P0185; V11 S03 P0793; V14 S04 P0009 | PASS | Moving row: see RF-02 |
| §22 locator corrections to the baseline | V11 S03 P0192–0200, P0828–0841; V11 S04 P0083–0101, P0127–0133, P0486–0520, P0558–0568, P0991–1022 | PASS | All five relocations confirmed |

### 3.5 Cross-cutting checks

| Check | Status | Note |
|---|---|---|
| Locators inside HIBIKE-V01–V14 and within section ranges | PASS | 473 locators parsed from the draft and 382 from the reconciliation record. Bare `S09` and similar shorthand should take full locator grammar (RF-10i) |
| Locators resolve to cited content (speaker, focalizer, situation) | PASS_WITH_BOUND | Most resolve. Speaker or identity failures: V14 S04 P0068–0069, V11 S02 P0821, V11 S04 P1041. Over-extensions: V12 S04 P0133, P1092; V11 S04 P0993; V14 S06 P0065 |
| Self-report, narration, others' perception and behavior kept apart | PASS_WITH_BOUND | Generally careful. Failures: RF-01, RF-10e, RF-10f |
| V11–V12 mainline, V13 and V14 evidence kept distinct; no backporting | PASS | V13 is unused. V14-RETRO is marked REVEALED_NOT_NEW. The V14 S10 recollection is placed correctly. V14 S04 is left unplaced |
| Retellings not counted as independent support | PASS_WITH_BOUND | P1092 is counted as a separate occurrence (RF-04). OCC-051 is unflagged in MM10 (RF-10j). V14 S10 P0040 is correctly treated as a relay |
| Cues of about 20 Japanese characters or fewer | PASS | No Japanese run longer than 20 characters anywhere in the draft |
| Claims needing a reread rather than targeted windows | Flag | §12 turn statistics and the 私 count; §15 gesture counts; corpus-wide negatives (no anger anywhere; no offer after V12 S04 P0395; the first-name request never renewed; never 久石さん; no keigo to juniors). The draft scopes most of them ("within name-hit coverage", "in sampled scenes"). Keep that scope in §20 as well |

## 4. Own-sample results

**Selection rule.** I took a locator-only list of 真由 hits lying more than 10 paragraphs from any locator or OCC range cited by the draft or its register: V11 13 hits, V12 17, V14 3. From it I chose windows spread across sections, and read each with three or fewer paragraphs of context on each side. V14 could not be sampled, because the V14 bound had been reached; its uncited pool was in any case three hits (S02 P0004, P0014; S14 P0233). Six hits were bare mentions without conduct and could not test anything.

| # | Locator (focalizer) | Situation | Draft prediction tested | Result |
|---|---|---|---|---|
| 1 | V11 S03 P1056 (Kumiko) | Officers' meeting. Kumiko relays Mayu's report of Seira's per-competition member auditions | §17: information, not policy. Kumiko relays it; the officers decide | Consistent. This is a re-presentation of OCC-018, not new conduct |
| 2 | V11 S04 P0042 (Kumiko) | Midori's lecture. Mayu covers her mouth to hold back a laugh at Kumiko | §14 and §15: laughter behind her hand | Consistent (ordinary life) |
| 3 | V11 S04 P0316–0321 (Kumiko) | Low-brass Agata plan. She declines, citing a plan made that morning with Tsubame. Offered a merged outing, she defers to Tsubame (つばめちゃんがいいなら) | MM7 and MM4: accepts a refusal, then joins on others' terms with a permission frame | Consistent. This, not P0259–0265, is the support for §14's "Agata with Tsubame and the low brass" (RF-10h) |
| 4 | V11 S04 P0540 (Kumiko) | Audition eve. Kanade's insinuating どうなるかわかりません; Mayu only nods quietly | MM9; §13 Kanade row: no counter-irony | Consistent, bounded: her reaction is minimal |
| 5 | V12 S02 P0150–0151 (Kumiko) | Low-brass drill. She judges Suzume's volume with a hedged, wry question form | §12 plain evaluation; §6.5 musical attention; §13 juniors row | Consistent, bounded: the criticism is softened into a question with 苦笑. "Candid content" should allow this tact form |
| 6 | V12 S02 P0192–0193 (Kumiko) | Reina calls her 真由ちゃん; Kumiko is startled | §1 names: Reina moves from 黒江さん to 真由ちゃん | Consistent (others' conduct) |
| 7 | V12 S03 P0217–0223 (Kumiko) | Camp. She likes seeing Midori and Motomu together and says they would make a lovely couple | §6.1 dyads; §13 boys row ("hopes Midori and Motomu get together"); §5.2 getting along | Consistent. This is the uncited occurrence behind §13's unlocated claim |
| 8 | V12 S03 P0726 (Kumiko) | Kumiko tells Shuuichi that Mayu is skilled and that she accepts Taki's verdict | §16 others' comparisons [C] | Consistent (perception) |
| 9 | V12 S04 P0164 (Kumiko) | Kanade makes a barbed compliment to Midori; Mayu nods hard: そうだね | MM9; §13 Kanade row: takes Kanade's irony literally | Consistent, bounded: the irony is Kumiko's reading (唇を微かにゆがめる) |
| 10 | V12 S04 P0319 (Kumiko) | Kumiko reflects that the pro-Kumiko movement is edging Mayu out of the group; Mayu is absent | §17 knowledge boundary: not shown to know of factional talk | Consistent. Kumiko's perception is missing from §19 (O-06) |
| — | V11 S02 P0345; V11 S04 P0546, P0935; V12 S03 P0738; V12 S04 P1197; V11 S02 P0957 | Mentions only: shoe locker; heard practising; seat order; a memory; Seira uniform; Hazuki's ママ | — | Not testable. P0935's seat order matches the seat logic of V12 S03 P0456. P0957 confirms ママ in use |

**Summary.** Of 10 testable occurrences, 7 were consistent and 3 consistent with a bound. None contradicted the draft. Seven are ordinary-life scenes and three sit near decisive moments (#3, #4, #10). The sample tests ordinary conduct and voice well. It does not test a new decisive conflict.

## 5. Reconciliation spot-check

I sampled 32 register rows, choosing those whose sources I read.

| Row | Source read | Does the source support the disposition? |
|---|---|---|
| R-01 V14 S10 chronology | S10 P0016–0023, P0061–0063 | Yes |
| R-03 Offers never enacted | all eight offers | **Yes, with correction.** Offer 1 (V11 S04 P0087) goes to the whole group, not to "the affected person" |
| R-04 Count and addressee | V11 S04 P0083–0101, P0558–0568 | **Partly.** Eight offers confirmed. "Kanade answers or closes the topic" in P0083–0101 is wrong: Midori and Hazuki answer, and Kumiko follows up (P0090–0100) |
| R-05 Offers after the prohibition | V12 S03 P0524, P0770; V12 S04 P0130, P0350 | Yes |
| R-06 Inclusion over distinction | as in MM2 | Yes |
| R-07 Asymmetric persistence | V11 S04 P0259–0266, P1008–1022; V14 S14 P0870–0873 | **Partly.** The title instance shows two follow-up questions before yielding |
| R-09 Behind the camera | V12 S04 P0133, P0826–0837, P1086–1093; V14 S04 P0062–0069 | **No, for its additions.** The core is confirmed. The new wall-photo item (P0133) predates her membership. P1092 is probably the same photo. The V14 S04 confirmation rests on a misattribution |
| R-10 Corridor detail rejected | V14 S10 P0020–0021 | Yes |
| R-11 Moving overstated in the baseline | V12 S02 P0561–0566; V11 S02 P0819–0822 | **No, as stated.** P0563–0565 is confirmed. "P0821 confirmed" as a request to finish at Seira is a misreading. The rival reading itself survives (RF-02) |
| R-12 Full-participation norm overstated | V12 S04 P0802–0809, P0847–0851 | Yes |
| R-13 あうんの呼吸 attribution | V14 S14 P0781–0788 | **Partly.** Mayu supplies the idiom. The idea (ツーカー感) is Hashimoto's (P0783–0785) |
| R-15 Three baseline locator errors | V11 S03 P0192–0200, P0828–0841; V11 S04 P0083–0101, P0127–0133, P0486–0520, P0991–1022 | Yes |
| R-20 憧れ and the hug wish (integrator had not read) | V12 S03 P1125–1129, P1135–1143 | Yes. Now reviewer-verified; the hug condition is at P1141 |
| R-21 いつも正直; 意外と頑固 | V12 S04 P0138, P0142 | Yes |
| R-22 Influence reading | V12 S03 P0052, P0169, P0175–0199, P0768–0771 | **Partly.** "Her own technique" is inferred from 覚えがある (P0195) and a self-mocking smile (P0196); it is not stated |
| R-29 Agata 先約 is a lie | V11 S04 P0262–0266 | Yes |
| R-32 Family register | V11 S02 P0185 | Yes |
| R-33 Hakata line is play | V11 S02 P0193–0196 | Yes |
| R-34 やし token | V11 S03 P0793 | Yes |
| R-38 Reads overt dismay | V11 S04 P0260–0261, P0273–0274 | Yes |
| R-39 Norm-check addressees | V11 S03 P0836, P0838; V11 S04 P0091, P1039; V12 S04 P0135 | Yes |
| R-40 Bluntness is not irony | V11 S02 P0826; V11 S03 P0832–0833; V12 S02 P0578, P0587 | Yes |
| R-42 Selective non-disclosure | V14 S09 P0027, P0039, P0102–0106; V14 S10 P0056 | Yes |
| R-46 Seeking out people practising alone | V14 S10 P0020; V11 S04 P0993–0995; V14 S06 P0063–0069 | **Partly.** Rejecting V14 S10 is right. "The other instances stand" is not supported for V11 S04 P0993 or V14 S06 P0065 (RF-05) |
| R-50 Story time of V14 S06 and S10 | V14 S10 P0016–0020, P0063 | Yes for S10. The S06 same-day claim was not separately checked |
| R-51 Kanade's revision rests on the result | V14 S10 P0076–0077 | Yes |
| R-52 Kanade answers for Kumiko | V12 S04 P0835 | Yes |
| R-56 そのままで: sincere or brush-off | V14 S06 P0075–0076 | Yes. Kanade's inward irritation comes first |
| R-57 V14 S04 is club season | V14 S04 P0009 | Yes |
| R-58 Floats continuing only after Kumiko | V14 S14 P0818–0825 | Yes. Speaker alternation confirmed by P0818 and P0827 |
| R-59 Kumiko finds her わかりやすい | V14 S14 P0846–0848 | Yes |
| R-62 Institutional agency | V11 S03 P0785–0789; V12 S03 P0194; V11 S03 P1056 | Yes |

**Tally.**
- Supported as stated: 24 rows.
- Supported with a correction or partly: 6 rows (R-03, R-04, R-07, R-13, R-22, R-46).
- Not supported as stated: 2 rows (R-09's additions, R-11's P0821 element).

**Related errata routing.**
- E-10 should say that the baseline's `REINA@V14_POSTGRAD` entry was right about **whose** embarrassment it was: the change set quotes it as filed under Reina's own state (ledger change set l.157). Only its post-graduation state label was wrong.
- E-08 should be narrowed in the same way as R-13.

## 6. Required revisions and optional improvements

**Required revisions** (minimal corrections; each with locator).

- **RF-01 — Misattributed embarrassment and wish (V14 S04 P0066–0069).** Reina is the focalizer.
  - P0068 shows **Reina** looking down in embarrassment while Mayu wears a calm smile (穏やかな笑み).
  - P0069 is **Reina's** own represented thought: she does not want Kumiko to see the photo.
  - **Correction.** Delete the Mayu attributions in §5.4, the MM5 response range and §18 ("V14 club-season windows"), in reconciliation OCC-072, and in ledger change C-08 (l.162). Keep: a firm refusal (少し強い, P0066, Reina's view), overridden by Midori, then a calm smile (P0068).
  - **Restate E-10.** Only the baseline's state label was wrong, not its subject.
- **RF-02 — Seira-stay misreading (V11 S02 P0819–0822).**
  - What she says she asked for: to stay at one school until graduation, so she will not transfer again this year (P0821).
  - Separately, she says she would really have liked three years at Seira, and that it cannot be helped. Kumiko hears resignation (諦め, P0822).
  - The text has no request to her parents to finish at Seira.
  - **Correction** in §5.1, §11 (moving row), §14 (moving row), §21 and §22, and in OCC-012, R-11, D-07 and ledger lines 59 and 77. The moving rival reading keeps this counter-evidence, reworded.
- **RF-03 — MM1 trigger and recipient conditioning overstate Kumiko-specificity in V11.**
  - P0087 is asked of the whole group and justified by "long-standing members first" (V11 S04 P0091).
  - P0562 fears that "either of the two" euphonium players (Kumiko or Kanade) could drop.
  - After the Kyoto result she says she worried that someone who had worked hard at Kitauji (Kanade) would be pushed out by her (P0770, P0772).
  - **Correction.** The trigger reads: the beneficiaries are long-standing members generally (V11), and Kumiko for the soli (V12 S03 onwards). Change the response range to "a question-form offer to the group (P0087) or to Kumiko". Drop "All eight occurrences are with Kumiko"; write "all in Kumiko's presence; seven addressed to her, six of them about the soli". P0560–0562 concerns A-membership, not the soli. Pair the Kansai opportunity note with V14 S10 P0032, where she apologizes to Kanade, when prompted, for Kanade's losing A.
- **RF-04 — MM5 over-extended evidence.**
  - V12 S04 P0133: the wall photos are of contests before her transfer, so her absence from them is structural. It is a Kumiko-focal image, not conduct. Remove it from MM5 and R-09.
  - V12 S04 P1086–1093: the photo Kaho hands over is a selfie with Kumiko between Mayu and Kanade, matching the P0826–0837 occasion. Treat P1092 as the printed result of OCC-061, not a later occurrence. Drop "aversion persists afterwards (P1092)" from §4 item 2, MM5 (validity and response range) and ledger lines 80 and 337.
  - Persistence after the V12 group photo is therefore [G]: V14 S04 is unplaced relative to it.
  - `NEEDS_TARGETED_SOURCE_REVIEW` only to confirm the photo's identity. V12 S04 P1072–1085 was not read.
- **RF-05 — MM8 "seeks out someone practising alone".**
  - At V11 S04 P0993–0995 she says she was looking for a practice spot and heard the euphonium.
  - At V14 S06 P0060–0069 Kanade is stargazing, not practising. Mayu says she is on a walk, and only Kanade suspects otherwise (P0069).
  - **Correction.** Keep only V12 S04 P0340 (やっぱりここにいたね). Recast the other two as "drawn by the sound" and "joins Kanade on a walk (Kanade's suspicion [C])". Apply to MM8, R-46 and ledger l.358.
- **RF-06 — MM4 title instance (V11 S04 P1009–1019).** After Kumiko's evasion (P1012) Mayu asks two more gentle questions (P1013, P1015), then apologizes and leaves (P1019). **Correction:** remove it from "Drops at once", or bound that list: low-stakes curiosity asks get gentle follow-ups before she yields. Also state that her self-exclusion refusals each yield to a single override (V12 S04 P0830; V14 S04 P0066; V14 S14 P0872).
- **RF-07 — P1041 is a conduct correction (V11 S04 P1038–1041).** It follows 私、変なことしたかな (P1039) in reply to Kanade's question about why she is practising the soli now. **Correction** in §16 ("She asks to be corrected on the soli") and §18 ("asks to be corrected"): "invites Kanade to point out anything odd in her conduct, promising to fix it all". MM3's use stands.
- **RF-08 — Hashimoto (V14 S14 P0783–0788).**
  - Hashimoto asks for ツーカー感 (P0783) and gropes for a term (P0785).
  - Mayu supplies the idiom あうんの呼吸 (P0786), with a laugh (ふふ). He adopts it as what he meant (P0788).
  - **Correction** in §16, §17 ("constructive frame"), §22, §23 G, R-13, E-08 and ledger l.378: the idea is Hashimoto's; the wording is Mayu's.
- **RF-09 — Knowledge slip in `MAYU@V12_NATIONAL_A` (V14 S10 P0061–0062).** Mayu hears only 「絶対に、全国で金をとってくださいね」. "For Kumiko's sake" is Kanade's unspoken thought (P0062). Remove it from the "Knowledge she has" column.
- **RF-10 — Locator and label fixes.**
  - (a) §1: Hazuki calls her 真由, not 真由ちゃん (V11 S02 P0186; V11 S03 P0790; V11 S04 P0092–0094).
  - (b) §6.6: the transfer denial is V12 S03 P0166, her speech. V14 S09 P0004 only narrates the postings.
  - (c) §5.5 and §10: いつも正直 is V12 S04 P0138, not "P0130 area".
  - (d) §5.2 and §9.2: the hug wish is V12 S03 P1139–1141; the condition is at P1141.
  - (e) §5.1 says "She says she has never shouted…", but V14 S09 P0007 is focal narration. MM9's appraisal label for it should be [A], not [B].
  - (f) §11 influence reading: 意図的に (V12 S03 P0169) modifies the lip-pursing, not a lowered gaze. "Recognizes the technique as her own" (P0195–0196) is [D] inference from 覚えがある and a self-mocking smile.
  - (g) §14 bento: she always brings one and tries to make it herself as far as she can (できるだけ, V14 S04 P0012–0014). Not "every day".
  - (h) §14 Agata row: cite V11 S04 P0316–0321 (plan with Tsubame; defers to her on merging with the low brass). P0259–0265 shows only Kumiko's refusal.
  - (i) MM4 cue 無視されちゃうの？ is V12 S04 P0393. Replace bare `S09 Pnnnn` and similar with full locator grammar.
  - (j) MM10: flag OCC-051 as a report via Midori (re-presentation).

**Optional improvements.**
- **O-01.** V14 S09 P0013 qualifies her dislike of attention: being noticed has many merits. Consider adding this to §5.3, §14 and MM5.
- **O-02.** Add uncited other-character perceptions, labeled [C]:
  - Kanade's narration that Mayu is fully satisfied with losing (V14 S10 P0049);
  - Kanade sees no trace of a lie (V14 S06 P0096);
  - Kanade sees her look 後ろめたそう (V14 S10 P0039);
  - Kumiko sees 後ろめたさ when juniors ask why she is never in the photos (V11 S04 P0517);
  - Kumiko reads her smile as signalling "I am no threat" (V11 S02 P0827), and as very lonely-looking (V11 S04 P1159).
- **O-03.** V12 S03 P0525: after the prohibition she visibly droops (あからさまに落胆, Kumiko's perception). This is exterior evidence for §8 and §20. Her interior stays an abstention.
- **O-04.** V12 S03 P0166 gives a second self-reported reason for choosing Kitauji: the band looked fun. Record it beside "the strongest band" (V11 S02 P0824). V12 S03 P1127 adds an ideal-self statement: なりたい自分になるのって難しい.
- **O-05.** V14 S14 P0840: she had wanted mundane talk with Kumiko for a while. Qualify §4 item 4 and §18's "only once the contest frame is gone": the wish predates retirement; what changes is that it is realized.
- **O-06.** V12 S04 P0319: Kumiko perceives that the pro-Kumiko movement is pushing Mayu out of the group. Add this to the §19 Kumiko row and the §17 knowledge boundary.
- **O-07.** §12 and §15 counts: state outright that they are reread-scale specialist outputs that this review could not verify.

## 7. Verdict (fidelity property only)

**`PASS_WITH_REQUIRED_REVISIONS`.**

**Reasons.**
- **The load-bearing structure is faithful to the source** in every window I read:
  - the eight-offer pattern and its persistence after the prohibition (MM1);
  - grade-6 self-adjustment and its Kitauji analogue (MM3);
  - the five norm-check addressees (MM6);
  - the V14 S10 chronology and Kanade's result-based revision;
  - Kumiko's speech framed as a personal plea, with Mayu's response unshown;
  - the stair-landing reframing;
  - the state boundaries, with V13 unused and no backporting;
  - the locator corrections to the baseline;
  - every quoted cue at 20 Japanese characters or fewer.

  My 10 testable own-sample occurrences contain no contradiction. Of 32 register rows, 24 are supported as stated.
- **The required revisions are local, but some are material:**
  - one identity misattribution: Reina's embarrassment and wish given to Mayu (RF-01);
  - one misreading: the Seira-stay request (RF-02);
  - one over-generalized trigger: MM1's Kumiko-only conditioning (RF-03);
  - evidence items that over-extend MM5, MM8, MM4, §16 and §17 (RF-04 to RF-08);
  - a knowledge slip, and minor locator and label errors (RF-09, RF-10).

  None overturns a mechanism. RF-03 changes MM1's trigger and recipient conditioning. RF-01 and RF-04 thin MM5 and make "aversion persists after the group photo" unresolved.
- **Not `FAIL`.** The errors do not falsify a core policy, and each has a minimal correction.
- **Not `PASS`.** RF-01 and RF-02 put content into the portrait that the cited text does not contain.
- **Scope of this verdict.** It covers the sampled scope in §2 only. V14 S01, S02, S03, S15 and most of S14 were not reviewer-verified under the reading bound.
