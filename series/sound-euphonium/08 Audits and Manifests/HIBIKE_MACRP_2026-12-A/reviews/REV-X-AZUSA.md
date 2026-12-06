---
title: "REV-X-AZUSA — adversarial and name-and-reference review of the Sasaki Azusa monograph draft 0.1"
artifact_id: "REV-X-AZUSA"
artifact_type: macrp_adversarial_review
run_id: HIBIKE-MACRP-2026-12-A
participant_role: "Reviewer B — adversarial and name-and-reference (MACRP protocol §10.1; handoff contract §15.6)"
subjects: [Sasaki Azusa (佐々木梓)]
workstreams: [rival readings, counterexamples in uncited source, failure modes, name-and-reference check]
reviewed_artifact: "drafts/AZUSA/HIBIKE_AZUSA_CHARACTER_MONOGRAPH.md"
reviewed_artifact_sha256: 7fc3eb44b735731d4958a2b589ac49a0c7cff433114cead2e2d647de2ec23110
status: draft_noncurrent
supersedes: []
superseded_by: []
do_not_use_as_current_authority: true
do_not_use_as_literary_evidence: true
---

# REV-X-AZUSA — adversarial and name-and-reference review

Conventions: locators `HIBIKE-VXX / SNN / P####`; OCC numbers are the draft's `OCC-AZUSA-NNN` (written `OCC-nnn`); "draft" means the frozen monograph unless a companion file is named. Statuses follow COMMON_PACKET §3. Cues are at most about 20 Japanese characters.

## 1. Receipt

- **Role.** REV-X-AZUSA, Reviewer B (adversarial and name-and-reference), run HIBIKE-MACRP-2026-12-A, 2026-12-06. I am not the draft's author and did not edit it.
- **Context separation.** Independent agent context. No exchange with any other participant. I did not open `coordinator/`, `probes_custody/`, any file in `findings/` (other than writing this one), any other draft or `drafts/` subfolder, the web, or git. I never opened another participant's `_scratch/` folder.
- **Packets read, SHA-256 verified before work (all matched):** `COMMON_PACKET_W2.md` 40eb9593…0c1; `COMMON_PACKET.md` 52dc497c…b31b; `AMENDMENT_A3.md` f9b76c8a…642; `AMENDMENT_A4.md` f4c38a14…4fb8; `REV-X-AZUSA.md` 928bc5dd…756. I also read `AMENDMENT_A1.md` (named as applicable by W2; hash da9f892a…bf08, no reference value in my brief). Listing `packets/` showed other briefs' file names; I opened none of them. Because I did not open the Reviewer A brief, I used the COMMON_PACKET §4 front matter with `artifact_type: macrp_adversarial_review` and added the reviewed artifact's hash.
- **Draft and companions.** Monograph hash verified (7fc3eb44…3110) and read in full. Companions read in full: `INT-AZUSA_RECONCILIATION.md` (c2da1f09…b12b) and `INT-AZUSA_LEDGER_CHANGES.md` (1af5a86a…0e).
- **Governance and method read** (read-only, repository ``): handoff contract §15 (incl. §15.6); MACRP protocol §7 and §10.1; generic character reconstruction method §14–§19 (`governance/analytical-methods/GENERIC_CHARACTER_RECONSTRUCTION_METHOD.md`). Directory listings only: `governance/`, `governance/source-policies/`, `governance/analytical-methods/`, `00 Frameworks and Methods/`. No baseline readings, ledgers or monographs were opened.
- **Findings / drafts seen:** none besides the three AZUSA files above. **Probe material seen:** none.
- **Source ranges read** (A4 windows, each a located paragraph with at most about five paragraphs either side; logged in `_scratch/REV-X-AZUSA/reads.log`):
  - V01: S03/P0696–P0701.
  - V02: S02/P0770–P0779; S04/P0179–P0186.
  - V05: S02/P0318; S03/P0261–P0270, P0283–P0293, P0392–P0398; S04/P0219–P0230, P0808–P0815, P0841–P0847; S05/P0008–P0013.
  - V06: S01/P0003–P0008, P0025–P0029; S02/P0264–P0274, P0403–P0407, P0459–P0474, P0486–P0497, P0597–P0608, P0660–P0667; S04/P0223–P0229, P0356–P0363, P0399–P0405; S05/P0152–P0162, P0302–P0312, P0398–P0406, P0425–P0432, P0455–P0461, P0474–P0481, P0642–P0652.
  - V07: S02/P0589–P0600. V08: S03/P1007–P1018. V10: S06/P0001, P0036–P0041. V11: S03/P1126–P1136; S04/P0177–P0186.
  - Approximate paragraphs read: V01 6, V02 18, V05 63, V06 162, V07 12, V08 12, V10 7, V11 21. Far below 10% of each volume.
- **Locating searches (truncated hit lines only, not windows):** 頼る-family phrases (V05, V06); 桃花 (V05, V06); いろいろは / 知らんけど (V01–V03, V05–V11); name forms 西条・花音, 高木・栞, 瀬崎, 恵里佳, 杏奈, 麻美, 楓 (V05, V06; display cut to three lines per volume); 南宇治 (V05); ordinary-life terms near 梓 (V05, V06); 芹菜 / 佐々木 / 梓 (V10, first 20 lines).
- **Reading order.** Draft and companions first, then governance, then source. My source checks were therefore targeted at cited, contested or name-located loci; this is not a blind reading.
- **Could not check under A4 (limits, not widened):** the draft's other unchecked loci (V05/S04/P0857–P0879, P0984–P1014; V06/S05/P0797–P0809; V06/S01/P0014–P0018); the 名瀬 ruby; whether the V02/S04 phone call precedes or follows the V06/S02 slap in story time; whether Momoka recurs in Azusa-relevant conduct beyond the two windows read.
- **Auto-loaded instructions observed:** workspace `AGENTS.md` (layout and version-control rules); a user auto-memory index naming unrelated projects; a git-status snapshot of an unrelated branch; a commit-attribution reminder. None used for content; no git call made.
- **Latent knowledge.** I recognize the work and its general premise and have some general recollection of the Rikka volumes. I used no recalled fact as evidence: every source claim below cites a paragraph I read, and every claim about the draft cites the draft.
- **A3 disclosure.** (a) I never listed the runtime's shared scratchpad directory or any subfolder. (b) I never opened, read or ran any file there; I saw no `draw.py` and nothing in a `pd3` folder. My helper `win.py` and `reads.log` are in `_scratch/REV-X-AZUSA/` and were written by me.
- **Observed settings:** the runtime exposes the model identifier "[model identifier withheld: operator rule, no model identifiers in repository artifacts; as recorded by the participant; matches the owner-specified model: yes]" ([model identifier withheld: operator rule, no model identifiers in repository artifacts; as recorded by the participant; matches the owner-specified model: yes]); effort UNKNOWN.

## 2. Sampled scope

- **Draft sections examined in full:** §1–§24. Adversarial weight on §2 (states), §5–§7 (wants, mechanisms), §10–§13 (heuristics, self-deception, voice), §14 (ordinary life), §17, §20, §23.
- **Source checks by purpose:**
  - Cited loci rechecked: OCC-002, 003, 004, 014, 017, 019, 026, 028, 031, 032/033, 034, 035, 047, 052, 057, 060, 062, 063, 066, 075, 076, 081, 083.
  - Uncited counterexample searches: around Shiho's pre-slap confrontation and the colour-guard senior (V06/S02); Mirai's injury and post-collapse scolding (V06/S05); the Kaede incident (V06/S02); reliance self-knowledge (V05/S03); school tests and score memory (V06/S02); V07 leisure; V10 Serina's planner.
- **What the sample cannot show:** I did not test every first-person or register token, every Amika scene, or the Y3 epilogue beyond the draft's own windows. Absence of a finding below is not verification.

## 3. Rival readings

| Mechanism / attribution | Strongest rival the source supports | Draft treatment |
|---|---|---|
| MECH-1 appraisal "relied on = looking down on the other" (OCC-052) | The line is self-condemnation in a shame state that adopts Serina's and Shiho's accusations wholesale: she cites Serina's charge (V06/S04/P0399) and ends ほんま、志保の言うとおりなんです (P0404). In the moment of the slap, her represented thought is protective: かわいそうな目に遭ってほしくなかった (V06/S02/P0487). | §21 keeps "care and self-regard coexist", but MECH-1 lists the self-condemnation as the operative appraisal and **silently omits** P0487 as a competing motive. |
| MECH-1 / §21 helper motive in Y2 | Serina's Y2 perception: Azusa draws in lonely people "like a bug zapper", 誘蛾灯みたい (V10/S06/P0040). This is [B], memory-based, and confirms the pattern only in Serina's eyes. | **Omitted.** The draft says the Y2–Y3 form is unknown. |
| MECH-2 envy belief (OCC-031) | It is an accurate social reading, not a presumptive bias. Shiori warns her: 当然やと思わんといてな, and that the other third-years want the solo, ほかの三年もソロをやりたい (V05/S04/P0845, P0847). Azusa also normalizes envy (V05/S03/P0293) and is relieved that Rikka seniors acknowledge skill without dirty tactics (P0291). | **Omitted.** The draft frames envy as a fear and an assumption "everywhere" (§5, §10). |
| MECH-2 "never caught up in a major incident" as an error (OCC-026) | The text says 直接巻き込まれたことは一度もない, in a band (吹奏楽部) frame (V05/S04/P0810). OCC-014 *supports* it: she stayed out for fear of harm (V05/S03/P0289). It is a self-credit for her avoidance policy. | **Rejected with the wrong evidence.** The draft cites 014 and 049 as contradictions. |
| MECH-2 modesty formula (OCC-021) | Trained habit versus strategy. | Kept (§21). |
| MECH-3 trigger and appraisal at OCC-057 | Identification and succession: the part leader Mirai is absent through injury before nationals (V06/S05/P0152–P0158, P0303–P0307). Azusa's appraisal is 未来先輩みたいにならないと (P0308), so that everyone can be at ease. She also mirrors Mirai's own concealed injury, which Minami calls 単なるアンタのエゴや (P0157). | **Silently omitted.** Mirai's injury is absent from the draft. The appraisal "their worry is a burden she causes" does not fit 057. |
| MECH-4 appraisal "she has been left, so she leaves first" | Middle school: emotion-avoidance. She ran because Serina's new friendships made her feel bad, そんな気持ちになるのが嫌やから (V06/S04/P0399). That is not pre-emptive retaliation. Only the Amika case is framed as abandonment, 見捨てられたって思いました (P0404). | **Omitted.** Two different appraisals are merged into one. |
| §6, §11, §2 RUPTURE: unawareness ("does not admit … even to herself"; "registers dependency only when a senior names it") | Knowing disavowal. 本当はわかっていた … 認める勇気がなかった … 見ないふりをした (V06/S04/P0403). The P0226 surprise is real, but it sits beside P0403's knowledge. | **Omitted.** P0403 lies inside the cited OCC-052 range but is not used. |
| OCC-066 "self-insight" | The inability to rely was already represented in Y1 spring: 梓は他人を頼るのが苦手だ, and she likes being relied on (V05/S03/P0267). What is new at 066 is the *re-evaluation* of しっかり as inability. | **Omitted.** The draft treats it as discovery (§5, §11, §18). |
| §17 "the speaker's standing decides uptake" (Shiho vs Mirai) | Shiho's diagnosis is substantively Mirai's (V06/S02/P0469–P0471, P0486). The rival explanations: (a) accumulated self-evidence between the two (Kansai, the misanga, the 047 slip, the Serina memory); (b) framing, angry and with 迷惑 in front of others versus private and affiliative (053). | **Omitted.** The claim is labelled [A], although it is [D]. |
| MECH-5 Kumiko "turmoil no" | She does volunteer competitive anxiety to Kumiko, unprompted (V02/S02/P0771, P0777–P0778). What she withholds is relational turmoil. | **Partly omitted.** OCC-003 is cited for realism, but the MECH-5 scope is not narrowed. |
| OCC-075 Kumiko's "conflict-free" reading as an effect of deflection | Kumiko infers it from watching the pair (V07/S02/P0598), far from P0266. For the reconciled Y1-March present it is arguably accurate, and wrong only about the past. | **Omitted.** MECH-5 lists it under "characteristic errors". |
| MECH-6 trigger: permission plus incapacity | The draft's conjunctive trigger is right. The rival "permission is enough" is refuted by two failed earlier permissions (V05/S04/P0226; V06/S04/P0360). Mirai herself notes the failure: それを聞いてたなら … (V06/S05/P0404). | Kept in form, but the **adverse evidence is omitted**. |
| MECH-7 regret-aversion | The Serina link is [D]. P0182 is generic career reasoning. | Kept as CANDIDATE with [D]. Adequate. |
| OCC-063 potato gift | Serina may know Azusa's taste (037, 056). HYPOTHESIS only; the text states no such knowledge (V06/S05/P0477). | Omitted. Optional. |
| Junior distance (OCC-076) | The draft's five rivals stand. Add Azusa's own tentative self-attribution, 無意識のうちにそういう部分があるんかも (V08/S03/P1011), and Kumiko's leadership note (P1014). | Mostly kept. |

## 4. Counterexamples (uncited source)

1. **She moves to intervene against a senior (Y1).** Vice-president 小山桃花 dresses Amika down. Azusa's foot impulsively steps forward; Shiho pulls her back (HIBIKE-V06 / S02 / P0459–P0463; focalizer Azusa). Shiho guesses she meant to complain to Momoka, まさか桃花先輩に文句言う, and Azusa flinches: 図星 (P0467–P0468).
   - Earlier in the same section she deferred to Momoka with わかりました (P0266–P0272). Whether this was the same day was not checked.
   - This bounds MECH-1's transfer limit ("not under senior power where helping is costly"), MECH-2's recipient conditioning, §10's "Do not generalize … into fearless intervention", §17 and §20 #1. Protective anger can override deference to hierarchy in Y1; a peer's restraint, not her own inhibition, stopped it.
   - NEW_COUNTEREXAMPLE.
2. **Shiho gives Mirai's diagnosis first.** 梓はいつまであみかに頼るの; it is Azusa herself who would be in trouble without Amika (V06/S02/P0469–P0471). Azusa denies it loudly (P0472). Affects §17 and the rival above.
3. **Protective interior at the slap.** V06/S02/P0487 is a competing motive missing from MECH-1.
4. **Mirai's injury and absence** drive OCC-057:
   - HIBIKE-V06 / S05 / P0152–P0158: Mirai's concealed injury; Minami's rebuke.
   - P0303–P0308: Taichi's and Anna's anxiety; Azusa resolves to become like Mirai.
   - Mirai's post-collapse scolding: なんでも頑張りゃいいってもんやない, and well-meant effort can harm the club (V06/S05/P0399). The third repetition of the permission (P0402–P0404). Azusa's tears of self-reproach for burdening the club (P0401).
5. **Two failed prior permissions** from Mirai (V05/S04/P0226; V06/S04/P0360–P0362). Adverse for any "permission suffices" reading; supports MECH-6's conjunctive trigger.
6. **うち in the most exposed turns to a senior.**
   - Confession to Mirai: うちはその子から逃げたんです (V06/S04/P0399); also P0401, P0404.
   - Earlier serious question: うちやから教えてくれはった (V05/S04/P0222); also P0230.
   - 私 occurs at V06/S05/P0645 and P0458.
   - This contradicts §12's 私 rule, the §13 Mirai row and the §13 near-miss warning.
7. **Standard polite Japanese to seniors and adults.**
   - To Mirai: V05/S04/P0228, P0230; V06/S04/P0359, P0362; V06/S05/P0400, P0403, P0405, P0645.
   - To the teacher (先生, unnamed): V06/S05/P0427.
   - Kansai forms recur intermittently (はる at P0222; 言うてる at P0648).
   - This contradicts §12 ("Politeness does not switch her to standard Japanese"), the §13 near-miss, §20 #12 and the §23 response check.
8. **The child joins a primary-school 金管バンド.** うち、金管バンドに入りたい (V06/S01/P0029); she is past grade 3 (P0003). She can still play pieces from a primary-school recital (V06/S02/P0405).
   - The draft's §2 has AZUSA@CHILD end at "Joining the middle-school band (033)": an incorrect event.
   - Self-practice is a habit from middle school, 中学時代からの癖 (V05/S04/P0809), against §4 "stable from Y1 onward".
9. **Already self-aware in Y1 spring that she cannot rely on others** (V05/S03/P0267). Bounds OCC-066 and §11.
10. **Knowing disavowal** at V06/S04/P0403. Bounds §2 RUPTURE, §6 and §11.
11. **Kaede's false accusation** precedes OCC-035. Kaede blames Azusa for leaking her crush (V06/S02/P0603–P0608). Serina: 自分のミスを棚に上げて, and Azusa was even told to leave the group (P0660). Serina's disgust targets Kaede; toward Azusa it is incomprehension, 意味わからんわ (P0667). This is a middle-school dispute in which Azusa was directly involved: the only good evidence for a "she underrates her history" reading, and the draft does not cite it.
12. **Academic record is not unknown.** Her score memory works only for what interests her, so she is not good at school tests: テストはあまり得意なほうではなかった (V06/S02/P0405). Against §14 "school subjects: UNKNOWN" and the §20 abstention.
13. **Free time used for leisure in Y1 March.** She plans sightseeing and photos with Amika at the venue; band leaves few chances, こういうとこに来る機会 (V07/S02/P0591–P0595). She invites Kumiko. Bounds §14 "free time: evidence-backed limitation" to the Y1 summer state.
14. **Habitual stress release by blasting loud notes**: ストレスがたまったとき, いつも (V05/S04/P0812). Inside the cited OCC-026 range but not integrated anywhere.
15. **Post-V06 initiative toward Serina (Y2).** Azusa wrote マーコン！ in Serina's planner without asking (V10/S06/P0039; Serina focal, reported act). Against "MECH-4 … untested after V06": an unprompted bid to a once-estranged friend.
16. **"Dark horse" is a relayed rumour**: 龍聖は今年のダークホースって噂やし (V08/S03/P1018). Not her appraisal (§6, §16).

## 5. Failure-mode findings

- **State collapse and state errors.**
  - The CHILD→MS boundary misnames the event (counterexample 8). The primary-school band years are unmodelled.
  - Gap between AZUSA@Y1_USEFULNESS (valid_until 030/031) and AZUSA@Y1_RUPTURE (valid_from 034): no state covers the post-prefectural interval.
  - OCC-003 (V02/S02/P0771: they are heading to Kansai) and OCC-004 (pre-Kansai call) are filed under USEFULNESS in §1.3 and §18, contrary to the draft's own definitions.
  - The single pre-Kansai request (004) is generalized into a "contest day" policy (§16, §23).
  - "もっと上へ" is attributed to the Y3 winter (§5), but the same wish is in Y1 spring: もっと上に行きたい (V05/S04/P0809).
- **Caricature (dialect as voice).** The rules "Kansai kept under politeness" and 私-for-exposure would push simulated speech away from the source in polite and confessional turns (counterexamples 6–7). The draft's own warnings against dialect density are good; these two rules defeat them.
- **Over-hedging and over-abstention.**
  - Academic record (counterexample 12).
  - "MECH-1 Y2–Y3 form unknown" and "MECH-4 untested after V06" ignore V10/S06/P0039–P0040.
  - "Do not have her diagnose the cause" (§23) is stronger than the text, which has a tentative self-attribution at V08/S03/P1011.
- **Self-description taken as motive.** MECH-1's appraisal and §3's thesis lean on the shame-state confession (rival readings above). The confession should be SOURCE_ATTRIBUTED self-report and weighed against P0487 and 064.
- **Others' perception taken as fact.**
  - Ryuusei rumour (counterexample 16).
  - "Most Kita-chuu graduates went to Minami Uji" (§1.2) is Azusa's claim (V05/S01/P0006).
  - The causal link in 075.
  - The [B] labels in §17 for Kumiko's memory and Kanade's hearsay are correct.
- **Omitted ordinary life.** School tests, score memory, loud-note stress release, V07 leisure and photos, childhood routine (V06/S01/P0005). Also liking primary school and having many friends there (P0003), which bears on the "narrow interests" picture of childhood.
- **Mechanisms lacking arbitration.**
  - MECH-1 never states when protection beats deference to a senior: deference while calm (V06/S02/P0272); impulse after a second humiliation of Amika (P0462).
  - MECH-3's two triggers (worry *about her* versus group anxiety after the leader's loss) have different appraisals.
  - MECH-7's "recipient conditioning: Serina and Kumiko" is not a conditioning claim.
- **Role labels turned into class rules.** "A trusted/secure senior" in MECH-3, -4, -5 and -6 always denotes Mirai (037/039, 051–053, 062, 066). "Seniors" in recipient conditioning is generalized from one person.
- **Disconfirmers that are not real tests.**
  - MECH-1's disconfirmer is placed in its own derivation states and uses "uncomplicated", which is not testable.
  - MECH-6's has no possible test in the corpus. It should be recorded as untestable, not as a disconfirmer.

## 6. Name-and-reference check (§15.6)

**Sampled scope:**
- Opening: §1.1–§1.3, §2, §3.
- Middle: §7, all mechanisms.
- Relationship sections: §8, §9, §13, §19.
- Exit state: the §18 Y2–Y3 rows, §20, §23.
- Spot-checked §22 rows: 008, 035, 047, 057, 060, 075, 076.
- Companion: ledger C-14.

| # | Location | Finding | Class |
|---|---|---|---|
| N-01 | §13 row "Amika, rupture" (047) | The deliberate smile and denial at 047 are addressed to Shiho (V06/S04/P0227–P0229), not Amika. | INCORRECT_IDENTITY_OR_ATTRIBUTION |
| N-02 | MECH-4 response range "impulsive blame"; §23 "an impulsive line blaming the friend" | It is unclear whether the line is said to the friend. It was said to a third party about her (P0224–P0226). | AMBIGUOUS_REFERENT |
| N-03 | §6, §16 Ryuusei | A rumour Azusa relays is attributed to her as an appraisal (V08/S03/P1018). | INCORRECT_IDENTITY_OR_ATTRIBUTION |
| N-04 | §7 MECH-5 errors; §19 Kumiko (075) | Kumiko's belief is attributed causally to Azusa's deflection. Its stated basis is observation (V07/S02/P0598). | INCORRECT_IDENTITY_OR_ATTRIBUTION |
| N-05 | §8 / §22 035 "Serina finds this contemptible" | Serina's disgust is at Kaede; toward Azusa it is incomprehension (V06/S02/P0660–P0667). | INCORRECT_IDENTITY_OR_ATTRIBUTION |
| N-06 | Ledger C-14 "refuses a teacher's pickup" | The pickup is the mother's, arranged by the teacher (V06/S05/P0425–P0428). | INCORRECT_IDENTITY_OR_ATTRIBUTION |
| N-07 | §2 AZUSA@CHILD valid_until "middle-school band (033)" | Wrong event identity: a primary-school 金管バンド (V06/S01/P0029). | INCORRECT_IDENTITY_OR_ATTRIBUTION |
| N-08 | §1.1 "Anna" | 杏奈 is a second-year senior and the trombone 指導係 (V06/S02/P0190, P0398; addressed 杏奈先輩 at V06/S05/P0305). "A trombone-part member" hides the seniority that MECH-3's "strongest toward seniors" needs. | UNNECESSARY_GENERICIZATION |
| N-09 | MECH-3/4/5/6 "a trusted / secure senior" | Every instance is Mirai. The role label converts one relationship into a class. | UNNECESSARY_GENERICIZATION |
| N-10 | §19 / §22 008 "the twins" | The 西条 twins, 花音 and 美音, are introduced just before 008 (V05/S02/P0082–P0086). I did not reopen P0099–P0101, so the identity is a strong inference. Kanon is listed separately, so the referent is split. | UNNECESSARY_GENERICIZATION |
| N-11 | §1.1 and §8: Momoka absent; Kaede without surname | 小山桃花 (vice-president; V06/S02/P0082) is the senior in the rupture's central scene and is never named. Kaede's surname 水村 is attested (V06/S02/P0598). | UNNECESSARY_GENERICIZATION |
| N-12 | §1.2 Minami Uji | Azusa's claim is presented as fact (V05/S01/P0006). | KNOWLEDGE_BOUNDARY_REQUIRED |
| N-13 | §2/§1.3 V06/S06 placement | Correctly kept out of every Y1 state. The handover knowledge (Erika, jersey) is bounded. Positive. | KNOWLEDGE_BOUNDARY_REQUIRED (met) |
| N-14 | §1.1, §10, §22 014 "a senior" targeting Kumiko | The source never names the senior (その先輩, V05/S03/P0287–P0289). | SOURCE_REQUIRED_ANONYMITY |
| N-15 | MECH-6 / §22 060 "the teacher" | The source has only 先生 (V06/S05/P0425–P0430). | SOURCE_REQUIRED_ANONYMITY |
| N-16 | §3 "a senior whose regard is not transactional"; §17 梓部長; "Rikka juniors" | The role carries analytical work; Mirai is named at 053. 梓部長 is the title used inside the focalized passage. | JUSTIFIED_ROLE_REFERENCE |

**Identities confirmed in source:**
- Kanade as the V11 reporter (V11/S03/P1129–P1131).
- 瀬崎未来 (V05/S04/P0344; V06/S06/P0040 hit).
- 高木栞 as vice part leader (V05/S02/P0228).
- 西条花音 (V05/S02/P0086).
- Erika from Kita-chuu (V06/S06/P0015).
- Mirai as the speaker of 頼ることは悪くない (V06/S05/P0402).

## 7. Required revisions and optional improvements

**Required.**

- **RX-01 (chronology).**
  - Correct AZUSA@CHILD valid_until and §18 to the primary-school 金管バンド (V06/S01/P0003, P0029), and add the primary-band years to §1.3.
  - Move the onset of self-practice into AZUSA@MS (V05/S04/P0809).
  - Add the primary-school repertoire memory (V06/S02/P0405) to §21's origin note as context, not as a love-of-music claim.
- **RX-02 (state boundaries).**
  - Close the USEFULNESS–RUPTURE gap. Either define an interval state, or move valid_until/valid_from to Amika's move to the colour guard.
  - Reassign OCC-003 and OCC-004.
  - Stop generalizing 004 into a contest-day policy (§16, §23).
- **RX-03 (voice).**
  - Replace the 私 rule with an unresolved alternation: うち in the confession (V06/S04/P0399, P0401, P0404) and in V05/S04/P0222 and P0230; 私 at V06/S05/P0458 and P0645.
  - Replace "politeness never switches her to standard Japanese" with "polite turns are often standard 丁寧語 with intermittent Kansai" (locators in §4 item 7).
  - Fix §12, §13 (Mirai row and near-misses), §20 #12 and the §23 response check.
- **RX-04 (MECH-3).**
  - Split the triggers: worry about her (019, 032–033) versus group anxiety after Mirai's injury and absence (V06/S05/P0152–P0158, P0303–P0308).
  - Give 057 its own appraisal (become like Mirai so that all are reassured).
  - Add Mirai's injury to §1.1, and Mirai's scolding and Azusa's self-reproach (P0399–P0405) as evidence.
  - Record identification with Mirai as a rival.
- **RX-05 (Momoka counterexample).**
  - Integrate V06/S02/P0264–P0272 and P0459–P0474.
  - Revise the MECH-1 transfer limit, MECH-2 recipient conditioning, §10's middle-school bound, §17 and §20 #1: Y1 protective anger can override deference; a peer stopped it.
  - Add Momoka to §1.1. Add P0487 as MECH-1's competing protective motive.
- **RX-06 (P0810).**
  - Remove "although … contradicts this (014, 049)" from MECH-2 and §11.
  - Record 直接 and the band scope. If the "underrates" reading is kept, base it on the Kaede incident (V06/S02/P0603–P0608, P0660) as [G].
  - Integrate P0810 as her stated long-standing avoidance policy, and P0812 as habitual coping.
- **RX-07 (self-knowledge).**
  - Model knowing disavowal (V06/S04/P0403) and the Y1-spring awareness that she cannot rely on others (V05/S03/P0267).
  - Revise §2 RUPTURE ("even to herself"), §6, §11 and the 066 "self-insight": the new element is the re-evaluation of しっかり.
  - Do not use the train-strap gesture (V05/S03/P0396) as the main evidence for "no thought of relying".
- **RX-08 (motive attribution).**
  - Relabel MECH-1's "looking down" appraisal as a SOURCE_ATTRIBUTED self-report under shame that echoes Serina and Shiho (P0399, P0401, P0404).
  - Relabel §17 "standing decides uptake" as [D], with the rivals in §3 and Shiho's prior diagnosis (V06/S02/P0469–P0471, P0486).
  - Split MECH-4's appraisal into emotion-avoidance (middle school, P0399) and abandonment anger (Y1, P0404).
- **RX-09 (role labels).** Name Mirai wherever "a trusted/secure senior" is used. State that transfer to other seniors is untested.
- **RX-10 (attribution fixes).** N-01 to N-06, N-08, N-10, N-11 and N-12 as tabled in §6. Ledger C-14 and C-12 (075) follow.
- **RX-11 (ordinary life, over-abstention).**
  - Academic record (V06/S02/P0405).
  - Score memory as a capability (§16).
  - Bound "free time" with V07/S02/P0591–P0595.
  - Loud-note stress release (V05/S04/P0812).
- **RX-12 (post-V06 transfer).** Add V10/S06/P0039 (reported act) and P0040 ([B] perception). Revise "untested after V06" and "Y2–Y3 form unknown" to say what is and is not observed.
- **RX-13 (MECH-2 envy).** Recast as a socially corroborated consideration burden (V05/S04/P0845–P0847; V05/S05/P0011; V05/S03/P0291, P0293), not a fear or bias (§5, §10).
- **RX-14 (tests).**
  - Replace MECH-1's disconfirmer with one outside its derivation states, or mark it untestable in the corpus.
  - Mark MECH-6 as untestable within V01–V14.
  - Add the two failed prior permissions as adverse evidence (V05/S04/P0226; V06/S04/P0360; V06/S05/P0404).

**Optional.**
- Scope MECH-5's Kumiko "turmoil no" to relational turmoil, since she does voice contest anxiety (V02/S02/P0771–P0778). Add 明工 as a named rival there.
- Add the potato-gift HYPOTHESIS (Serina knows her taste); the text is silent.
- Note that Serina also addresses her as アンタ (V06/S05/P0479).
- Remove MECH-7's "recipient conditioning".
- Add the president 翔子 to §1.2 for completeness.
- Add the tentative self-attribution at V08/S03/P1011 to §11 and §21.

## 8. Verdict

**PASS_WITH_REQUIRED_REVISIONS.**

The draft is substantial, state-aware and mostly faithful. Its V06/S06 placement, its absence checks and its [B] handling of hearsay are sound.

It cannot pass as is, for three reasons:
- **A misidentified event and state gaps.** The childhood band is misidentified (RX-01), and the post-prefectural interval belongs to no state (RX-02).
- **Voice rules that the source contradicts in the most exposed turns.** These are the 私 rule and the rule that she never uses standard Japanese with seniors (RX-03).
- **Uncited counterexamples that change mechanism bounds.** Momoka (RX-05), Mirai's injury (RX-04), knowing disavowal (RX-07) and the misread of P0810 (RX-06).

None of these requires rebuilding the model.
