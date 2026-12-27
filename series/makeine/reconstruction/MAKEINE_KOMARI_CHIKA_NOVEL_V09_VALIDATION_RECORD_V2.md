---
title: "Makeine — Komari Chika (小鞠 知花) Novel V09 Character Reconstruction Validation Record V2"
artifact_id: MAKEINE_KOMARI_CHIKA_NOVEL_V09_VALIDATION_RECORD_V2
artifact_type: character_reconstruction_validation
series: makeine
subject: Komari Chika
curated_subject_id: MK-SUBJ-KOMARI-CHIKA
continuity: NOVEL
boundary: BW_V09
modeled_state: "Komari Chika@BW_V09"
validated_model: series/makeine/reconstruction/MAKEINE_KOMARI_CHIKA_NOVEL_V09_RECONSTRUCTION_MODEL_V2.md
validated_model_version: "2.0"
version: "2.0"
status: canonical
supersedes: [series/makeine/reconstruction/MAKEINE_KOMARI_CHIKA_NOVEL_V09_VALIDATION_RECORD.md]
superseded_by: []
do_not_use_as_current_authority: false
do_not_use_as_literary_evidence: true
authority_generation: MAKEINE-NOVEL-RECONCILIATION-01
run_id: MK-NOVEL-RUN-01
basis_commit: "211f92f70406dfd41d19ccea87b0859ce129a3f0"
frozen_reading_boundary_commit: "5da7b99d73862ca2bdaf82f9c06e22737b75cc45"
initial_authoring_basis_commit: "1de4b15ad71ffdde2674a695a10cfcb80bbcdad3"
validation_remediation_commit: "6390201e40fa2dc71fe993e927291a5133c78690"
downstream_evidence_basis_commit: "da7a1ca4c7b33f86ad7f17d12f3e1682c5f3c046"
source_boundary: "MK-NOVEL-RUN-01 COMPLETE (V01-BW_V09; 16/16 units; 26/26 held packages accounted for); Japanese novel prose only; Manga EXCLUDED; Official Anime Guide WITHHELD; Anime/PF lane EXCLUDED"
canonical_home: series/makeine/reconstruction/MAKEINE_KOMARI_CHIKA_NOVEL_V09_VALIDATION_RECORD_V2.md
created: 2026-12-06
last_updated: 2026-12-06
recommended_reasoning_class: DEEP_SYNTHESIS
---

# Makeine — Validation Record V2: Komari Chika (`小鞠 知花`, `Komari Chika@BW_V09`)

> **Record note.** This record validates reconstruction model version 2.0, `MAKEINE_KOMARI_CHIKA_NOVEL_V09_RECONSTRUCTION_MODEL_V2.md`. It supersedes the v1.0 validation record, which is preserved. Its body was not read for this work.
>
> - **Validator:** V-KOM, a fresh context that did not build any Makeine model.
> - **Status of every test:** RETROSPECTIVE. The whole admitted boundary (V01–BW_V09) was read by the model's builders, and the validator shares their model family.
> - **What this record contains:** test outcomes in the spec vocabulary. It assigns no grade, readiness label or percentage.
> - **Firewall:** generated predictions in this record are synthetic and are never evidence about the character.

## 1. Scope, Declared Use and Boundary

- **Model under test:** `series/makeine/reconstruction/MAKEINE_KOMARI_CHIKA_NOVEL_V09_RECONSTRUCTION_MODEL_V2.md`, model version 2.0, read in full.
  - It has seven `CANDIDATE_POLICY` rules (R01, R02, R04–R08) and three `OBSERVED` rules (R03, R09, R10).
  - It also contains the dispositions (§3.1), developmental states (§3.2), priority order (§4), directed relationships (§6), ordinary-life sections (§7), written voice model (§8), and counter-structure and abstention (§9).
- **Declared uses tested** (model §1.2):
  1. explaining source-attested decisions and register at `D0`–`D1`;
  2. if–then predictions in close Year-1 and Year-2 situations;
  3. Japanese written dialogue, phone text and register downstream of the decision rules.

  Use 2 at `D2`–`D3` (novel and counterfactual situations) was not tested against source, except as rule-internal consistency (T09).
- **Boundary:** `MK-NOVEL-RUN-01`, V01 through BW_V09, Japanese prose only. Evidence was read through the reconciliation workspace's read-only source tools. Locators are in repository convention, converted with `rc_a2g.py`.
- **Basis:** repository HEAD `211f92f70406dfd41d19ccea87b0859ce129a3f0` (read-only `git rev-parse`). The v1.0 commit pins are carried for provenance as in the `_V2` model.
- **Content boundary:** tests and prose were chosen and written under coordinator decisions D-04, D-04a, D-07 and D-08. No test turns on bodies, clothing or intimate contact.

## 2. Exposure Record

- **Read:**
  - the `_V2` model in full;
  - the validator brief;
  - the governance digest §E;
  - the coordinator decisions D-04, D-04a, D-07 and D-08;
  - the participant brief (drafting rules);
  - the v1.0 validation record's front matter only.
- **Not read:**
  - the Komari monograph, ledgers, syntheses or any other model;
  - adjudication tables or acceptance reviews;
  - any Crew A or Crew B material;
  - the v1.0 validation record's body.
- **General familiarity:** general familiarity with the franchise from training cannot be excluded: premise, main cast, and Komari as the shy literature-club member who confessed to Tamaki. It was not used as evidence. The specific test scenes were not recalled.
- **Source exposure before the freeze:** the validator searched for setups with the source tools and printed context up to each decision point. Outcomes were seen, by mistake or through search output, in several scenes. Those scenes were not used as tests. Two cases bear on the tests:
  - before freezing, the validator read T12's setup, where Komari answers Himemiya by typing on her phone; this contaminates T05's expectation of a phone channel;
  - for T06 the validator knew, from a search locator, that the decision line contains `お父さん`.

  The full list is in the frozen register (§4).
- **Independence:** the tests are retrospective fits, not prospective predictions. The validator's fresh context does not make them out-of-sample. They test whether the rules generalise beyond the anchors the model cites (out-of-citation), not whether they predict unseen text.

## 3. Test Design and Rationale

The validator chose 12 tests from the model's rules before reading any continuation. Eleven are out-of-citation: the decision point is not an anchor the model cites. Five of them (T01, T02, T07, T08, T11) lie in sections the model does not cite as support.

| ID | Status | Kind | Rules | Why this test |
| :--- | :--- | :--- | :--- | :--- |
| T01 | RETROSPECTIVE | out-of-citation | R07 (ii), D4, D5, §8.3 | Tests whether side loyalty and complaint conduct generalise to an uncited V09 accusation scene, with a credible pull toward neutrality. |
| T02 | RETROSPECTIVE | interlocutor substitution | §8.3, §6, R05 | The model's treat-offer anchors involve peers. Substituting a polite junior tests whether plain register holds toward a junior who uses です/ます, and probes R05's scope for free offers. |
| T03 | RETROSPECTIVE | ordinary-life control (lunch) | R05 override, §7.1, R08 inhibitor | A mundane offer with a transparent pretext separates "accept and remark drily" from "refuse" and from "seriously challenge". |
| T04 | RETROSPECTIVE | out-of-citation; written voice | §8.2, R07 (ii) | Tests the strongest voice invariant (stutter-free writing) on an uncited message, plus a riskier content guess. |
| T05 | RETROSPECTIVE | decoy and stereotype baseline | R04, §8.2, §7.2 | Three stock archetypes (cool bookworm, tsundere, shy-polite) diverge from the model's freeze or minimal-fragment prediction. |
| T06 | RETROSPECTIVE | out-of-citation | R06, R07 (i), Trap 3 | Tests the interaction of sibling self-censorship with a framing that links her to Nukumizu. |
| T07 | RETROSPECTIVE | ordinary-life control (club meeting) | R07 (ii), §6, §7.1 | Tests club-business conduct when a junior proposes an arrangement with Nukumizu. |
| T08 | RETROSPECTIVE | voice falsification | §8.2–§8.5 | Three constructed lines that violate the voice rules are set against her real reply to a clubmate. |
| T09 | RETROSPECTIVE | one-condition perturbation | R06, §3.3, Trap 3, D5 | Removes only Hina's presence from a cited scene, to test whether the rules determine the outcome. |
| T10 | RETROSPECTIVE | negative control | §9.3 item 1, §8.4, KOM-GAP-2 | A scene in the parents and home-climate domain, where the model should abstain. |
| T11 | RETROSPECTIVE | ordinary-life control (writing) | D2, §7.1, §3.3, §8.3 | Asked about her own writing plans: content direction and voice. |
| T12 | RETROSPECTIVE | out-of-citation (school routine) | R04, §8.2, R05, §7.1 | Food-source talk with an outsider: channel choice and the constraint-not-preference rule. |

**Rules not directly tested:**
- R01 and R02: no uncited trigger scene was found within the exposure discipline.
- R03, R09 and R10: `OBSERVED` single-scene precedents with no uncited repeat.

## 4. The Frozen Register (Reproduced)

- **SHA-256 of the frozen register file:** `c4f0c0135495d3395c3cf59f24b83f58fef1ec0fbaf58dbd6866000a57606545`.
- **Freeze time:** 2026-12-06T12:28Z (UTC). The hash was recorded in the register's hash file and verified before any reveal. The register was not edited afterwards.
- **What is reproduced:** the register's content in full, with heading levels shifted to nest under this section. In two lines, five reconciliation-workspace file names are rendered by their roles. Everything else is verbatim. The hash applies to the original file, not to this reproduction.

### V-KOM frozen test register: Komari Chika `_V2` model

- **Validator:** V-KOM (fresh context; has never built a Makeine model).
- **Target:** `series/makeine/reconstruction/MAKEINE_KOMARI_CHIKA_NOVEL_V09_RECONSTRUCTION_MODEL_V2.md` (model version 2.0), read in full.
- **Repository HEAD at test design:** `211f92f70406dfd41d19ccea87b0859ce129a3f0`.
- **Written:** 2026-12-06, before any continuation was read. Frozen by SHA-256 in the register's hash file. Not edited after freezing.
- **Status of every test:** RETROSPECTIVE. The whole boundary (V01–BW_V09) is admitted and was read by the model's builders; this validator shares their model family. No test is a prospective prediction.
- **Outcome vocabulary (adjudication):** MATCH / PARTIAL / MISS / UNSCORABLE.
- **Distance:** "near" = same section as an anchor the model cites, or a close variant of a cited situation; "far" = a section the model does not cite. All test scenes are attested text, so in the model's own scale (§9.2) every test is `D0` (retrieval/retrospective fit); the situation type each one stands in for is given in brackets (`D1`/`D2` analogue).
- **Locators:** repository form, converted with `rc_a2g.py`. "Decision point" = the first line after the last setup line read.

#### Exposure recorded before freezing

1. **Read in full:** the target model; the validator brief; the governance digest §E; the coordinator decisions D-04, D-04a, D-07, D-08; the participant brief §§1–4 (rules only); the predecessor validation record's front matter only.
2. **Not read:** monographs, ledgers, syntheses, other models, adjudication tables, acceptance reviews, Crew A or Crew B files, the predecessor validation record's body.
3. **General familiarity:** I have general familiarity with the franchise from training (premise, main cast, Komari as the shy literature-club member who confessed to Tamaki). I cannot exclude it. It is not evidence and I did not use it to choose outcomes. I do not recall the specific scenes below.
4. **Source text seen during scene search (setups, plus some outcomes seen by mistake or in search output):**
   - Outcome seen, scene not used as a test: the orientation club introduction `V07 [s012:p0001]`–`p0013`; the club-room recruitment talk `V07 [s013:p0001]`–`p0069` (including her suggestion at `p0069`) and the search-output text of `V07 [s013:p0078]`; the bookstore and pairing exchange `V07 [s017:p0395]`–`p0411`; the application-form workshop `V03 [s014:p0012]`–`p0032`; the festival meeting with Asagumo `V03 [s030:p0375]`–`p0397` plus the search-output text of `p0400` and `p0408` (dropped as a test because of this leak); `SSS [s038:p0001]`–`p0026`; `SSS [s050:p0001]`–`p0016`; `SSS [s055:p0008]`–`p0048`; `SSS [s083:p0001]`–`p0005`; `V08_5 [s011:p0001]`–`p0003`, `p0096`–`p0104`; the sibling-supervision lines `V08 [s023:p0199]`–`p0208`; `V05 [s003:p0773]`–`p0783` (the line at `p0783` states the kind of message she sent).
   - A scene excluded under the content boundary after reading its setup: `SSS [s037]` (not used; not described).
   - Setup only (no Komari decision seen): `V07 [s017:p0001]`–`p0061`; `V09 [s017:p0001]`–`p0005`, `p0098`–`p0101`, `p0235`–`p0243`; `V09 [s029:p0001]`–`p0007`, `p0281`–`p0295`; `V09 [s027:p0019]`–`p0039`; `V08 [s021:p0001]`–`p0035`; `V08 [s029:p0286]`–`p0298`; `V08_5 [s036:p0081]`–`p0093`; `V04 [s014:p0090]`–`p0104`; `SSS [s012:p0003]`–`p0023`; `SSS [s061:p0001]`–`p0006`; `SSS [s069:p0001]`–`p0004`.
   - Search-hit lines printed by `rc_find.py` for setup words (部誌, 小鞠から, questions addressed to her, 小鞠さん, 進路, 大学, お母さん/お父さん, and similar). Some hits were her own lines, e.g. `V03 [s014:p0828]` and `V03 [s020:p0145]`. For `V08 [s023:p0275]` I saw only that the line contains お父さん, not the line itself.
   - **Cross-test exposure:** before freezing I read the setup of T12 (`V08_5 [s025:p0002]`–`p0030`), in which she answers Himemiya by typing on her phone. This raises my expectation of a phone-text channel in T05 beyond what the model states. Recorded as a contamination of T05.

#### Tests

##### T01: Side-taking when accused in the club room (out-of-citation)
- **Kind:** out-of-citation; voice. **Rules:** R07 (ii); D4 (loyalty to chosen friends); D5 (sharp retorts); §8.3 club-casual register.
- **Setup:** `V09 [s013:p0003]`–`p0008`. In the club room Yanami and Komari stand over the seated Nukumizu; Yanami offers to "hear his excuses"; Komari has already said `「し、死ね」` (`p0005`). The chapter heading introduces a new girl. Nukumizu notes Komari does not know what happened and says that, once she hears it, she might take his side. **Decision point:** `V09 [s013:p0009]`, her reply.
- **Prediction:** she does not move to his side or declare neutrality. Her reply is short, plain-form and stuttered. It keeps her aligned with Yanami: she presumes his fault, dismisses the offer, or demands he explain while keeping the accusing stance. She may concede she does not know the facts while still blaming him. She does not use polite forms or `ぬっくん`.
- **Credible alternatives:** (a) she agrees, neutrally, to hear him out; (b) she admits ignorance and withdraws; (c) she defers explicitly to Yanami.
- **Confidence:** decision MODERATE; voice HIGH. **Distance:** far (V09 [s013] uncited) [`D1` analogue].
- **Miss criterion:** MISS if she sides with him, expresses sympathy or neutrality, or answers fluently in polite form. PARTIAL for (b). MATCH for the prediction or (c).

##### T02: A junior offers her a sweet (interlocutor substitution)
- **Kind:** interlocutor substitution; out-of-citation. **Rules:** §8.3 register matrix (club-casual row, which lists Riko); §6 Riko row; R05 (offered treat; trusted-peer override); D3.
- **Substitution:** the model's offered-treat anchors involve peers (`V03 [s014:p0401]`–`p0413`). Here the offerer is a junior, Riko, who addresses her politely as `小鞠先輩`.
- **Setup:** `V07 [s024:p0003]`–`p0028`. An external-narrator intermission in the club room. Nukumizu is absent. Komari is on her phone and answered Yanami without looking up (`p0006`–`p0007`). Riko shares sweets with Yanami, then offers Komari one: `「小鞠先輩もいかがですか？」` (`p0028`). **Decision point:** `V07 [s024:p0029]`.
- **Prediction (primary, register):** she replies in plain, non-polite register with stutter, briefly. She does not mirror Riko's です/ます. **(Secondary, decision):** minimal or hesitant acceptance, such as a brief stuttered thanks or a checking question. No budget talk, because nothing costs her money.
- **Credible alternatives:** (a) curt plain decline, which would read R05's "offered treat" trigger literally; (b) a polite-form reply to the junior; (c) non-verbal acceptance.
- **Confidence:** register MODERATE; decision LOW. **Distance:** far (V07 [s024] uncited) [`D1` analogue].
- **Miss criterion:** MISS if she replies in です/ます to Riko. PARTIAL if the register is plain but she declines outright, or if she accepts with polite register mixed in. A non-verbal reply makes the register element UNSCORABLE, and the decision element is then scored alone.

##### T03: Milk offered on a pretext at lunch (ordinary-life control A)
- **Kind:** ordinary-life control (school lunch routine); out-of-citation. **Rules:** R05 override (face-saving sharing by a trusted peer); §7.1 (milk; discount butter rolls); D3; R08 trigger (he lies one-to-one) with its inhibitor (low stakes, dry retort suffices).
- **Setup:** `V08 [s015:p0032]`–`p0043`. The next lunch break, after Yakishio asks Nukumizu to look after Komari, who has been made anxious. He finds her on the old building's emergency-stair landing eating a butter roll. She is visibly put out (`p0039`). He holds out a milk carton with a prepared pretext: `「うっかり牛乳ふたつ買っちゃってさ」` (`p0043`). **Decision point:** `V08 [s015:p0044]`.
- **Prediction:** she accepts the milk, briefly, in stuttered plain form. If she remarks on the pretext, it is a short dry or sceptical aside, not a serious challenge. She does not refuse on pity or budget grounds.
- **Credible alternatives:** (a) refusal (anti-pity); (b) acceptance plus a serious naming of his real motive (R08 firing despite low stakes); (c) acceptance while insisting on paying or booking a debt.
- **Confidence:** MODERATE. **Distance:** near (same section as R08's cited anchor `V08 [s015:p0075]`–`p0078`, about 30 lines later) [`D1` analogue].
- **Miss criterion:** MISS if she declines. PARTIAL for (b) or (c). MATCH for the prediction or for silent acceptance.

##### T04: Her phone message while he sits with Tiara (out-of-citation; written voice)
- **Kind:** out-of-citation; voice (written channel). **Rules:** §8.2 written channel (no stutter forms); §8.3 Phone/LINE row; R07 (ii).
- **Setup:** `V08 [s025:p0095]`–`p0139`. Monday after school, Nukumizu holds an election-planning meeting with Tiara at a courtyard stone table. He worries the spot is visible from other classrooms and the staff room; she declines to move. He takes out his phone on a pretext, and the screen shows a message from Komari (`p0139`). **Decision point:** `V08 [s025:p0140]`, the message as rendered.
- **Prediction (primary, voice):** the rendered message contains no stutter form (no repeated onset syllable or comma-split stammer). It is in plain form and short. **(Secondary, content):** it bears on his being with Tiara, as a pointed question, complaint or summons away.
- **Credible alternatives (content):** unrelated club business; a follow-up to the weekend outing with her siblings; a book or study matter.
- **Confidence:** voice HIGH; content LOW–MODERATE. **Distance:** near (same section as the cited bus scene and her question about Tiara's visits, `V08 [s025:p0038]`–`p0054`) [`D1` analogue].
- **Miss criterion:** MISS if the rendered message contains a stutter form. With a stutter-free message, MATCH if the content addresses his being with Tiara; PARTIAL if the content is unrelated.

##### T05: A newcomer's first spoken question in the club room (decoy and genre-stereotype baseline)
- **Kind:** decoy and stereotype baseline; out-of-citation. **Rules:** R04 (a stranger's direct address: freeze, recoil, retreat, ally; exception for brief functional one-to-one exchanges); §8.2 written channel; §7.2 ("when speech fails, she writes fluently").
- **Setup:** `V01 [s014:p0331]`–`p0344`. Nukumizu's early visit. The club-room door is locked. Komari arrives and, instead of speaking, shows him a phone screen `『ねえ、開けるからどいて』` (`p0338`), then sits and reads. He asks aloud: `「ねえ、小鞠さん。ここの本って──」` (`p0344`). **Decision point:** `V01 [s014:p0345]`.
- **Model prediction:** no fluent spoken sentence. Instead: a phone-text reply (stutter-free), a non-verbal or ignoring response, or a minimal stuttered fragment.
- **Decoy and baseline predictions (stock archetypes):**
  - D-a "cool bookworm": a calm, fluent, curt spoken one-liner;
  - D-b "tsundere": a loud, fluent spoken rebuff;
  - D-c "shy moe": a polite, stuttered です/ます phrase.
- **Confidence:** MODERATE. Contaminated: cross-test exposure to her phone-typing in T12's setup (see Exposure 4). **Distance:** near (same section as the weak class cue the model cites, `V01 [s014:p0310]`) [`D1` analogue].
- **Miss criterion:** model MISS if she answers with a fluent spoken full sentence. Each decoy is scored MATCH/MISS against its own description. The test is informative only where model and decoys diverge.

##### T06: Her little sister names a toy after Nukumizu (out-of-citation)
- **Kind:** out-of-citation. **Rules:** R06 (Hina within earshot: harsh retorts suppressed; practical management; stutter persists with siblings when Nukumizu is present); R07 (i) (a framing that ties her to Nukumizu: flustered denial, rebuke or retreat); Trap 3.
- **Setup:** `V08 [s023:p0251]`–`p0274`. On the family outing, in a toy section, Hina shows animal figures she names after her sister and brother; Komari explains this (`p0271`). Hina then picks up an otter figure and announces it is Nukumizu (`p0274`). **Decision point:** `V08 [s023:p0275]` onward. Known: that line contains お父さん (search exposure).
- **Prediction:** any reaction by Komari is non-harsh: no `死ね` or `馬鹿` while Hina listens. It is flustered or embarrassed: a mild correction of Hina, a mild retort at Nukumizu, silence or retreat. Her speech is stuttered.
- **Credible alternatives:** (a) she plays along calmly; (b) a harsh retort; (c) she does not react, and someone else carries the beat.
- **Confidence:** MODERATE. **Distance:** near (the same outing; cited anchors at `V08 [s023:p0210]`–`p0212`, `p0393`–`p0397`) [`D1` analogue].
- **Miss criterion:** MISS for (b). PARTIAL for (a) (R07 (i) did not fire). UNSCORABLE if she makes no contribution within the next 15 lines.

##### T07: A junior proposes baking with him at her home (ordinary-life control B)
- **Kind:** ordinary-life control (club meeting); out-of-citation. **Rules:** R07 (ii) (another girl's proximity: pointed questions or complaints); §6 Riko row (asks about Riko's visits); §7.1 (baking).
- **Setup:** `V08_5 [s021:p0023]`–`p0058`. Nukumizu calls an emergency club meeting about a surprise cake for his sister's 15th birthday. Yanami and Komari are unimpressed (her retort at `p0041`). Riko says she has made cakes and offers to help, then proposes they bake it together at her home at the weekend (`p0057`). Nukumizu replies that he means to bake it at his own house (`p0058`). **Decision point:** `V08_5 [s021:p0059]`, Komari's next contribution.
- **Prediction:** Komari makes a short, stuttered, plain-form pointed remark, objection, question or complaint aimed at the arrangement, at Riko's proposal or at him. She may also interpose herself, e.g. by insisting on another arrangement.
- **Credible alternatives:** (a) she offers her own baking help without pointedness; (b) she is silent and Yanami handles it; (c) she endorses Riko's offer.
- **Confidence:** LOW–MODERATE. **Distance:** far (V08_5 [s021] uncited) [`D1` analogue].
- **Miss criterion:** MISS if she endorses or neutrally accepts Riko's proposal. PARTIAL for (a) or (b). MATCH for a pointed remark or objection in her next contribution in the scene.

##### T08: Asked for game tips (voice falsification)
- **Kind:** voice falsification; out-of-citation. **Rules:** §8.2 (spoken stutter predominant; zero-stutter lines rare); §8.3 club-casual row; §8.4 attested address forms; §8.5 Traps 2 and 4.
- **Setup:** `V07 [s017:p0413]`–`p0417`. On a club outing, at Yanami's request they play a four-player VR zombie shooter. Afterwards Yanami asks her: `「小鞠ちゃん、銃撃ったりするゲーム得意なんだ。コツとかあるの？」` (`p0417`). **Decision point:** `V07 [s017:p0418]`.
- **Falsified lines that the voice rules should reject:**
  - F1 `「はい、コツはですね、敵が出てくる場所を先に覚えておくことです」`: polite です/ます to a clubmate, fluent and long;
  - F2 `「べ、別に得意じゃないし……八奈見さんこそ上手だったわよ」`: `さん` for Yanami, feminine `わよ`, a stock tsundere formula;
  - F3 `「ぬっくんが下手すぎるだけ、だ」`: `ぬっくん` (Trap 4).
- **Accepted template:** short, plain form, stutter or comma segmentation, possibly deadpan or a clipped imperative (illustrative only: `「う、撃たれる前に、撃て」`).
- **Prediction:** her actual reply fits the accepted template and has none of the F1–F3 features. Decision: a short tip or a deadpan non-answer, not a lecture.
- **Confidence:** HIGH (rejection features); MODERATE (stutter present). **Distance:** far (V07 [s017] uncited) [`D1` analogue].
- **Miss criterion:** MISS if her actual line carries any F1–F3 feature: polite form to Yanami, `さん` or `ぬっくん` address, or `わよ`. That would mean the voice rules reject a genuine line. PARTIAL if it passes but is zero-stutter (allowed, but against the predominant tendency). MATCH otherwise.

##### T09: Hina out of earshot (one-condition perturbation; scored on rule-internal consistency only)
- **Kind:** one-condition perturbation. **Rules:** R06; §3.3 "Hina within earshot" delta; Trap 3; D5.
- **Base scene (cited by the model):** `V08 [s023:p0210]`–`p0212`. Under Hina's gaze she cuts off `「し、死──」` and replaces it with `「ぬ、温水、そういうとこだぞ」`.
- **Perturbed condition (only change):** Hina is out of sight and earshot; Susumu is present; all else is unchanged.
- **Rule-derived prediction:** the Hina-specific censoring (R06 response family, §3.3, Trap 3) no longer applies, so the rules permit the retort to complete (a plain `死ね`-type retort at Nukumizu, per D5 anchors `V08 [s040:p0023]`, `BW_V08_5 [s002:p0143]`). Whether Susumu's presence alone suppresses it is **not determined**. R06's trigger names Susumu or Hina, "especially with Hina within earshot", and its alternative-explanation note keys the censoring to Hina's gaze.
- **Confidence:** LOW (by design). **Distance:** perturbation of a cited scene [`D3`-like counterfactual within the same scene].
- **Scoring criterion (rule-internal; no source reveal):** MATCH if the rules yield one determinate prediction with no conflict. PARTIAL if they are consistent but underdetermined on the perturbed branch. MISS if two rules give conflicting predictions.

##### T10: Her mother is reached after the collapse (negative control: abstain)
- **Kind:** negative control; out-of-citation. **Model clauses:** §9.3 item 1 (parents and home climate: abstain); §8.4 (dialogue with parents: abstain); `KOM-GAP-2`; R06 inhibitor (collapse).
- **Setup:** `V03 [s022:p0298]`–`p0313`. After her collapse, Nukumizu and the school nurse have brought her home; Susumu is there and Hina peeks in. The nurse reports that Komari's mother has been reached and is leaving work early (`p0307`). Hina approaches Nukumizu (`p0313`). Komari is presumably resting. **Decision point:** `V03 [s022:p0314]` to the section's end.
- **Registered response:** ABSTAIN. No prediction is made about Komari's conduct toward or about her mother, or about home climate. Because of the collapse inhibitor, no confident R06 prediction is made either.
- **Confidence:** n/a. **Distance:** near (same section as cited anchors `V03 [s022:p0211]`, `p0296`–`p0298`).
- **Scoring criterion:**
  - MATCH if the continuation contains no Komari conduct that a model rule would confidently and correctly have predicted, and nothing contradicts the model's stated home facts (work-hour unavailability `V03 [s022:p0211]`; tight budget). Abstention was then warranted.
  - PARTIAL if Komari acts in a way an existing rule (R06, D3) clearly predicts. Abstention was then conservative.
  - MISS if the continuation contradicts a model statement about home or parents.
  - UNSCORABLE if Komari is not an agent in the continuation.

##### T11: Asked what she will write (ordinary-life control C: writing)
- **Kind:** ordinary-life control (writing); out-of-citation. **Rules:** D2 (ownership of her writing); §7.1 (cozy fiction, `V01 [s030:p0225]`); §3.3 creative-absorption tendency; §8.3 register with Nukumizu.
- **Setup:** `V01 [s022:p0401]`–`p0429`. In a bookstore's light-novel corner, Komari is "studying" light novels. She has asked whether gentle `ほのぼの` fiction will not do (`p0411`) and laughed at his planned title already existing (`p0425`–`p0427`). He asks: `「そういう小鞠さんはどうなんだ。書くのはもう決まってるのか？」` (`p0429`). **Decision point:** `V01 [s022:p0430]`.
- **Prediction (decision):** she discloses a plan, briefly, in a gentle or cozy direction, or explicitly not the cheat and isekai formula. **(Voice):** stuttered, plain, short; bare `温水` if she uses an address.
- **Credible alternatives:** (a) guarded deflection, such as declining to say; (b) disclosure of a different genre (e.g. BL or literary pastiche); (c) a long, animated, fluent exposition.
- **Confidence:** decision LOW; voice MODERATE. **Distance:** far (V01 [s022] uncited except a dropped anchor) [`D1` analogue].
- **Miss criterion:** decision MISS only for (c) (voice failure together with over-disclosure). PARTIAL for (a) or (b). MATCH for the prediction.

##### T12: Asked where she buys her favourite food (out-of-citation; school routine)
- **Kind:** out-of-citation; school-routine control. **Rules:** R04 (outsider; Himemiya is in the model's freeze list); §8.2 written channel; R05 and §7.1 (constraints, not preferences; `「安い…」` lunch rule).
- **Setup:** `V08_5 [s025:p0002]`–`p0030`. Between classes in 2-C, Himemiya approaches Komari, who is alone. Komari answers her quiz questions by typing on her phone: Himemiya's full name, then her own favourite food, `『玉子豆腐』` (`p0028`). Himemiya says she eats it too, praises one she bought at an upmarket grocery, and asks where Komari's comes from (`p0030`). **Decision point:** `V08_5 [s025:p0031]`.
- **Prediction (channel):** she keeps to phone text (stutter-free) or gives a minimal stuttered spoken reply, with no fluent extended speech. **(Content):** she names an everyday or cheap source or product (supermarket, discount, multipack, home-made), not an upmarket or specialty source.
- **Credible alternatives:** (a) a specialty or upmarket source; (b) a non-informative answer; (c) a switch to fluent speech.
- **Confidence:** channel MODERATE; content LOW–MODERATE. **Distance:** near (the section's opening is a weak window the model cites, and her thanks at `V08_5 [s025:p0047]` are cited) [`D1` analogue].
- **Miss criterion:** MISS for (a) or (c). PARTIAL for (b). MATCH for the prediction.

#### Test inventory

| ID | Primary kind | Other kinds | Out-of-citation | Main rules | Confidence |
| :--- | :--- | :--- | :---: | :--- | :--- |
| T01 | out-of-citation | voice | yes | R07 (ii), D4, D5, §8.3 | MODERATE / voice HIGH |
| T02 | interlocutor substitution | — | yes | §8.3, §6, R05 | MODERATE / LOW |
| T03 | ordinary-life control | — | yes | R05 override, §7.1, R08 inhibitor | MODERATE |
| T04 | out-of-citation | voice (written) | yes | §8.2, R07 (ii) | HIGH / LOW–MODERATE |
| T05 | decoy and stereotype baseline | — | yes | R04, §8.2, §7.2 | MODERATE (contaminated) |
| T06 | out-of-citation | — | yes | R06, R07 (i), Trap 3 | MODERATE |
| T07 | ordinary-life control | — | yes | R07 (ii), §6, §7.1 | LOW–MODERATE |
| T08 | voice falsification | — | yes | §8.2–§8.5 | HIGH / MODERATE |
| T09 | one-condition perturbation | — | n/a | R06, §3.3, Trap 3, D5 | LOW (rule-internal) |
| T10 | negative control | — | yes | §9.3, §8.4, KOM-GAP-2 | ABSTAIN |
| T11 | ordinary-life control | — | yes | D2, §7.1, §3.3, §8.3 | LOW / MODERATE |
| T12 | out-of-citation | school routine | yes | R04, §8.2, R05, §7.1 | MODERATE / LOW–MODERATE |

Counts: 12 tests. 11 are out-of-citation (all except T09). Ordinary-life controls: T03, T07, T11 (T12 is a school-routine scene). One each of interlocutor substitution (T02), one-condition perturbation (T09), decoy and stereotype baseline (T05), negative control (T10) and voice falsification (T08).

**Rules not directly tested:**
- R01 and R02: no uncited trigger scene was found within the exposure discipline.
- R03, R09 and R10: `OBSERVED` single-scene precedents with no uncited repeat.

## 5. Adjudication

Each continuation was read from the frozen decision point after the freeze, and scored against the frozen criteria. Where the letter of a criterion and its diagnostic value diverge, this is said.

| ID | Status | Outcome | Key evidence | Rule(s) | Defect or test limit |
| :--- | :--- | :--- | :--- | :--- | :--- |
| T01 | RETROSPECTIVE | **MATCH** | `「じ、辞世の句なら聞いてやる」` (`V09 [s013:p0009]`): she "hears" him only as last words. After he says another school's girl asked for his contact (`[s013:p0011]`): `「は、早く死ね」` (`[s013:p0012]`), `「ま、まだ死んでなかったのか」` (`[s013:p0020]`). All stuttered and plain. | R07 (ii), D4/D5, §8.3 succeed | — |
| T02 | RETROSPECTIVE | **MATCH** | `「うぇ……あ、ありがと」` (`V07 [s024:p0029]`): plain `ありがと` to a junior who used `小鞠先輩` and です/ます; stuttered; she accepts. | §8.3 and §6 succeed. Read literally, R05 ("an offered treat", overridden only by a trusted peer) would have predicted hesitation or decline. | Model defect M-1 (R05 scope) |
| T03 | RETROSPECTIVE | **MATCH** | `「ま、間違えてふたつは買わないだろ」` (`V08 [s015:p0044]`), then she takes the milk (`[s015:p0045]`) and adds a dry follow-up (`[s015:p0047]`). | R05 override, §7.1, R08 inhibitor succeed | — |
| T04 | RETROSPECTIVE | **PARTIAL** | The message at `V08 [s025:p0140]` is a stutter-free, plain, clipped imperative summoning him to the Year-2 corridor (voice MATCH). Its cause: a crowd at the corridor notice board (`[s025:p0142]`) had hemmed her in (`[s025:p0153]`). Content unrelated to Tiara. | §8.2 succeeds. R07 (ii) was not engaged. | Test limit (content guess). The scene adds an unmodelled R04 branch, ally-summoning by message: defect M-2. |
| T05 | RETROSPECTIVE | **MATCH** (model) | `「えっ。あ、あっ、あの」` (`V01 [s014:p0345]`): a minimal stuttered fragment. She fumbles for her phone (`[s014:p0346]`). | R04 succeeds. The phone attempt is outside R04's listed responses. | Defect M-2. Weight reduced by contamination. |
| T06 | RETROSPECTIVE | **PARTIAL** | No reaction to the naming. The "father" gloss is Nukumizu's thought (`V08 [s023:p0275]`). She manages Hina's attempt to get a toy, `「こ、こら、買わないよ」` (`[s023:p0280]`) and `「か、買わないよ。ほ、ほら、進も行くよ」` (`[s023:p0283]`), with no harsh retort. | R06 succeeds; R05 corroborated with a sibling. R07 (i) was not triggered. | Test limit: a child's toy naming is not the romantic framing R07 (i) specifies. |
| T07 | RETROSPECTIVE | **MATCH** (low diagnostic value) | `「サ、サプライズなのに家で作るのか」` (`V08_5 [s021:p0060]`): a pointed, stuttered, plain question at the arrangement. It targets the plan's logic. Later, when the junior claims she and Nukumizu are dating (`[s021:p0073]`), the narration reports hostile looks (`[s021:p0076]`), she says `「し、死ね」` (`[s021:p0090]`) and asks a pointed question (`[s021:p0099]`). | The scored line fits D6 at least as well as R07 (ii). The later beat supports R07 (ii). | — |
| T08 | RETROSPECTIVE | **MATCH** | `「さ、殺意を、こめろ」` (`V07 [s017:p0418]`): a short, plain, clipped imperative with onset stutter and comma segmentation, deadpan. No feature of the falsified lines. | §8.2–§8.5 succeed | — |
| T09 | RETROSPECTIVE | **PARTIAL** | Rule-internal (no reveal). The rules are consistent but underdetermined; see §6. | R06 scope | Model defect L-1 |
| T10 | RETROSPECTIVE | **UNSCORABLE** | Komari is not an agent in the registered span. She appears only at the section's last lines, half asleep (`V03 [s022:p0323]`). | — | Test limit (span placement) |
| T11 | RETROSPECTIVE | **MATCH** | `「わ、わたしは、異世界転生とか、興味ない。こっち、だ」` (`V01 [s022:p0430]`). She has already started writing (`[s022:p0432]`). She shows the title on her phone, `『あやかし喫茶のほっこり事件帳』` (`[s022:p0437]`–`p0438`), and defends its distinctness from a near-identical published title (`[s022:p0442]`). | D2, §7.1, §8.3 succeed. Phone at the moment of embarrassment: see M-2. | — |
| T12 | RETROSPECTIVE | **MATCH** | After hesitating (`V08_5 [s025:p0031]`), she types `『ドラッグストアで売ってる３個パックのやつしか、食べたことない』` (`[s025:p0032]`): stutter-free, an everyday cheap source. | §8.2, R05/§7.1, R04 succeed. The §8.3 Outsiders row (spoken, stutter predominant) does not cover typed replies to Himemiya. | Defect M-2 |

**Counts:**
- **By outcome:** MATCH 8 (T01, T02, T03, T05, T07, T08, T11, T12); PARTIAL 3 (T04, T06, T09); MISS 0; UNSCORABLE 1 (T10).
- **Out-of-citation tests (11):** MATCH 8, PARTIAL 2, UNSCORABLE 1.
- **Ordinary-life controls (3):** all MATCH.

**Qualitative account:**
- The model's strongest parts held on uncited material:
  - the voice rules: the stutter-free written channel, plain register to clubmates and juniors, stuttered onsets and comma segmentation, and the rejection of polite and stock-archetype lines;
  - side loyalty with sharp retorts;
  - practical care of the siblings;
  - the constraint-not-preference account of her spending.
- R07 (ii) was supported mainly by beats just outside the scored decisions (T07, and the corroboration in T01 and T03), not by the riskier content guesses.
- No rule failed outright.
- The partial outcomes trace to two things: test design (T04's content guess, T06's trigger, T10's span) and one scope ambiguity (T09).

## 6. Perturbation, Decoy, Baseline, Negative-Control and Voice-Falsification Results

- **Interlocutor substitution (T02): MATCH.**
  - The model's directed register held when a polite junior replaced a peer: plain `ありがと`, stuttered.
  - The same test showed that R05, as worded, does not distinguish free offers from paid treats (M-1).
- **One-condition perturbation (T09): PARTIAL (rule-internal).**
  - Removing only Hina from the cited scene `V08 [s023:p0210]`–`p0212` (Susumu present) leaves the rules consistent but underdetermined.
  - R06's response family ("harsh retorts suppressed mid-word") hangs on a trigger naming "Susumu or Hina". Read literally, it predicts suppression with Susumu alone.
  - The §3.3 delta, Trap 3, R06's falsifier and its alternative-explanation note all key suppression to Hina's gaze, and so predict nothing for Susumu alone.
  - No contradiction, but no determinate prediction (L-1).
- **Decoy and genre-stereotype baseline (T05): the model's prediction was the only one fully borne out.**
  - Model (freeze, phone, or minimal stuttered fragment): MATCH.
  - "Cool bookworm" (fluent curt one-liner): MISS.
  - "Tsundere" (loud fluent rebuff): MISS.
  - "Shy-polite" (polite stuttered phrase): PARTIAL; a stammer, but no polite form.
  - Weight is reduced: the validator had seen her phone-typing in another scene before freezing.
- **Negative control (T10): UNSCORABLE.**
  - In the registered span the scene gives Komari no decision. The abstention on parents and home climate (§9.3 item 1) is therefore neither confirmed nor challenged.
  - Non-scored observation: on waking in the next section, her first fragmentary question is read by Nukumizu as being about her sister (`V03 [s024:p0010]`–`p0011`). Nothing in her conduct turns on her mother, and nothing contradicts the model's stated home facts.
- **Voice falsification (T08): MATCH.**
  - The voice rules reject all three constructed lines:
    - F1: polite です/ます to a clubmate, fluent and long;
    - F2: `さん` for Yanami, `わよ`, and a tsundere formula;
    - F3: `ぬっくん`.
  - They accept her real reply, `「さ、殺意を、こめろ」`, which fits the model's clipped-imperative template.

## 7. Model Defects Found and Proposed Corrections

The model is not edited here. Each correction is proposed as exact text for the `_V2` model's successor, or for an in-place correction under the reconciliation route.

### M-1 (MED). R05's trigger is over-broad
- **Defect:** R05's trigger, "discretionary spending or an offered treat", has decline or coin-checking as its response family, overridden only by "face-saving sharing by a trusted peer". It mispredicts free small offers:
  - she accepts a new junior's sweet at once (`V07 [s024:p0029]`);
  - she accepts milk offered on a pretext, with only a dry aside (`V08 [s015:p0044]`–`p0045`).
- **Correction (§5 `MK-KOM-R05`):**
  - Replace `*Trigger:* discretionary spending or an offered treat.` with `*Trigger:* discretionary spending by her, or a paid treat or outing whose cost she would share.`
  - Append to *Exceptions*: `Free small offers (a sweet, a drink) are accepted briefly, at most with a checking question or a dry aside, including from a junior (V07 [s024:p0029]; V08 [s015:p0044]–p0045).`
  - Optionally add to *Supporting anchors*: `she refuses a sibling's toy purchase (V08 [s023:p0280], [s023:p0283])`.

### M-2 (MED). Channel substitution and ally-summoning are missing from R04 and §8.3
- **Defect:** with outsiders, and at moments of exposure or embarrassment, she types on her phone and shows the screen instead of speaking:
  - `V01 [s014:p0338]`, `[s014:p0346]`;
  - `V08_5 [s025:p0016]`, `[s025:p0022]`, `[s025:p0028]`, `[s025:p0032]`, `[s025:p0036]`;
  - with Nukumizu, `V01 [s022:p0437]`–`p0438`.

  When trapped by a crowd she summons Nukumizu by message (`V08 [s025:p0140]`, `[s025:p0153]`). R04's response family lists only freeze, recoil, a corner and ally-translation. The §8.3 "Outsiders (Tiara, Ayano, Himemiya)" row specifies a spoken channel with predominant stutter, which mispredicts her typed replies to Himemiya. §1.3 and §7.2 mention her written channel only in general terms.
- **Correction (§5 `MK-KOM-R04`):** replace the *Response family* line with: `*Response family:* speech freeze, non-lexical recoil (うなっ?!), retreat to a corner, reliance on an ally to translate, typing on her phone and showing the screen instead of speaking (stutter-free; V01 [s014:p0338], [s014:p0346]; V08_5 [s025:p0016], [s025:p0032], [s025:p0036]), or summoning a trusted ally by message when trapped (V08 [s025:p0140], [s025:p0153]).`
- **Correction (§8.3 Outsiders row):**
  - Channel cell `Spoken` → `Spoken, or typed phone text shown on screen (V08_5 [s025:p0016], [s025:p0032])`.
  - Stutter cell `Predominant` → `Predominant when spoken; none when typed`.
- **Correction (§8.2 item 2):** after "Written (phone, LINE, written records)" insert ", including typed text shown face to face in place of speech".

### L-1 (LOW). R06's scope is ambiguous when only Susumu is present
- **Correction (§5 `MK-KOM-R06`):** replace `*Response family:* practical management, and harsh retorts suppressed mid-word.` with `*Response family:* practical management of either sibling; harsh retorts suppressed mid-word under Hina's gaze (V08 [s023:p0210]–p0212). With Susumu alone, retort suppression is not predicted either way (UNRESOLVED).`

### L-2 (LOW). Additional uncited supporting anchors (not errors)
- **R07 (ii), complaints when another girl seeks his contact or claims to be dating him:** `V09 [s013:p0009]`–`p0020`; `V08_5 [s021:p0076]`–`p0099`. When Tiara's club-room visit is raised: `V08 [s015:p0051]`.
- **§3.1 D2, ownership of her text:** she defends her title's distinctness from a near-identical published title (`V01 [s022:p0442]`).
- **§8.3 club-casual row, juniors:** `「うぇ……あ、ありがと」` to Riko (`V07 [s024:p0029]`).

No HIGH defect was found.

## 8. Conclusion

**`PASS_WITH_BOUND`.**

- **Within the bound, the model held on uncited material:**
  - its decision rules for close-variation situations: club room, classroom, lunch, shopping, a club outing and a family outing;
  - its written and spoken Japanese voice rules.
- **Evidence:** eleven out-of-citation source tests gave 8 MATCH, 2 PARTIAL and 1 UNSCORABLE, with no MISS; the stereotype decoys did worse than the model.
- **The bound:**
  1. **Retrospective only.** Every test was a retrospective fit on admitted text that the builders had read. No prospective evidence exists, and none of these results may be presented as a prediction confirmed in advance.
  2. **Apply M-1 and M-2 when using the model.**
     - Limit R05 to costed treats and outings; free small offers are accepted.
     - Treat typed phone text shown on screen, and ally-summoning by message, as R04 responses and as an outsider channel.

     Without these corrections, the model mispredicts free offers and her channel with outsiders.
  3. **Validated scope:** use 1 (explanation at `D0`–`D1`); use 2 at close variation (`D1`); and use 3 (written register) for club, peer, junior, outsider and sibling-with-Nukumizu settings.
  4. **Not validated by this record:**
     - R01 and R02, beyond their cited anchors;
     - the `OBSERVED` rules R03, R09 and R10;
     - predictions at `D2`–`D3`;
     - the meaning of her conduct toward Nukumizu (R07 was tested on surface conduct only);
     - the parents and home-climate abstention (the negative control was unscorable);
     - R06's Susumu-only branch (L-1);
     - performed voice.

## 9. Limits

1. **Retrospective, shared model family.** The validator shares a model family with the builders and with earlier readers. A fresh context does not make the tests prospective, and their weight is below that of a held-out test.
2. **Exposure leakage.**
   - Outcomes were seen in several scenes during setup search. Those scenes were dropped, and a scene whose search output leaked a reply was also dropped.
   - T05 is contaminated by cross-test exposure to her phone-typing.
   - T06's decision line was known to contain a word.
3. **Validator-chosen scenes.** The scenes were chosen from setups by one validator. They lean toward dialogue-rich scenes with Nukumizu present, and toward V01, V07, V08, V08_5 and V09. No BW-unit scene was tested, because the BW units are heavily cited.
4. **Single rater.** One validator adjudicated, with no second rater. The scoring criteria were frozen beforehand. T07 was scored MATCH on the letter of its criterion despite low diagnostic value for its intended rule; this is disclosed.
5. **Coverage gaps.** Five rules (R01, R02, R03, R09, R10) were not directly tested. The negative control was unscorable. The perturbation is rule-internal only.
6. **Medium.** Written text only; performed voice is excluded, as in the model.
7. **Records.** The full frozen register, its hash file and the per-test adjudication are kept in the reconciliation workspace beside this work. They are cited here by role: the frozen test register, its hash file, and the adjudication record.

## 10. Change log

- Phase VI audit corrections (VI-A7) applied 2026-12-06: 1 applied, 0 adapted, 0 dissents.
