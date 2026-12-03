---
title: "Makeine — Claims, disclosure and revision"
artifact_id: MAKEINE_CLAIM_AND_DISCLOSURE_LEDGER
artifact_type: claim_revision_ledger
series: makeine
version: "1.1"
status: canonical
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
do_not_use_as_literary_evidence: false
authority_generation: MAKEINE-NOVEL-RUN-01
source_boundary: "MK-NOVEL-RUN-01: V01 accepted (MK-LN-V01 s001-s041)"
canonical_home: series/makeine/ledgers/MAKEINE_CLAIM_AND_DISCLOSURE_LEDGER.md
created: 2026-12-01
last_updated: 2026-12-03
recommended_reasoning_class: DEEP_SYNTHESIS
---

# Makeine — Claims, disclosure and revision

## Responsibility and present state

Keep major interpretations, rival explanations, prospective forecasts and consequential corrections recoverable at their actual evidence boundaries. **Claims: 16 (`MK-CL-000001`–`MK-CL-000016`). Predictions: 6 (`MK-PRED-0001`–`MK-PRED-0006`, frozen at V01 exit). Post-freeze revisions: 0 (all 6 pre-acceptance V01 critical-review items resolved prior to seal).**

## Claim schema

| Field | Required meaning |
| --- | --- |
| `claim_id` | Stable `MK-CL-000001` sequence, retained across revisions |
| `statement`, `source_stream` | Precise proposition and `NOVEL`, `ANIME`, `PARATEXT` or `COMPARATIVE` scope |
| `epistemic_class` | Depicted event, narratorial assertion, character report, source wording, interpretation, hypothesis, forecast or value judgment |
| `subject`, `boundary` | Actual person/object, story state and permitted disclosure frontier |
| `support`, `counterevidence` | Stable evidence IDs and independent-work relationships; do not inflate reprints/adaptations into corroboration |
| `alternatives`, `discriminators` | Credible competing explanations and observations that would change the assessment |
| `assessment` | Confidence and reasons, separated from any assessed likelihood; no unsupported numeric precision |
| `limits`, `debts` | Missing source/channel evidence, uncertainty and the responsible next operation |
| `current_authority`, `dependencies` | Current argument/reading and downstream portraits, specialists or models relying on it |

## Prediction and exposure schema

Use `MK-PRED-0001` for a real prospective prediction. Record the participant/context, exact authorized horizon, prior exposure, forecast, alternatives, confidence/rationale and observable resolving conditions. Freeze that content before exposing the participant to its resolution. Later adjudication records a new source boundary and outcome separately; do not edit the initial formulation to improve apparent accuracy.

A forecast formed after relevant exposure is retrospective, even if produced in a new chat. Recognizing a plot outcome or receiving a coordinator's novel-based prompt can compromise an anime forecast. Preserve the exposure record and qualify credit; do not fabricate blindness.

## Revision schema

Every material revision records claim ID, earlier formulation and boundary, transition (`PRESERVE`, `STRENGTHEN`, `REVISE`, `DOWNGRADE`, `REJECT` or `OPEN`), current formulation, new supporting/counterevidence, reason, responsible transaction and affected downstream artifacts. Keep a revision history rather than overwriting earlier states.

Classify apparent contradiction before resolving it: source/extraction or translation error; duplicate/variant; changed disclosure; character misunderstanding or deception; supported narrator limitation; adaptation divergence; paratext conflict; or unresolved inconsistency. A confident narrator and agreement among agents are not independent proof. Unsuccessful verification is not demonstrated falsehood.

## Freeze and correction behavior

Accepted novel-only findings retain their original boundary when anime work begins. Comparison creates medium-attributed claims and may motivate a separately authorized novel source recheck. It does not transfer anime gestures, vocal intention or added events into the novel record.

Correct frozen readings through attributable errata or superseding analysis under the governing freeze controls. Propagate a material correction into every affected current specialist, portrait and model, with bounded review; a footnote is insufficient when a central premise changes. Preserve supported alternatives and unaffected analysis.

The principal/integrator owns updates during [transaction closeout](../integration/MAKEINE_READING_TRANSACTION_PROTOCOL.md). An independent review's disagreement remains visible until source-grounded adjudication; a passing repository check does not resolve literary disagreement.

---

## Active Claim Register (`NOVEL` — `V01` Accepted Baseline)

*All claims below carry `source_stream: NOVEL` (unless marked `PARATEXT`/`STILL_IMAGE`), `boundary: V01`, `current_authority: MAKEINE_V01_DEEP_READING.md`.*

| Claim ID | Epistemic Class | Subject & Statement | Support / Counterevidence | Competing Alternatives & Discriminators | Confidence & Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `MK-CL-000001` | `INFERENCE` | **Nukumizu Kazuhiko:** Displays asymmetric reliability—acute concrete outward perception paired with a defensively downward self-model masking explicit longing for ordinary warmth and romance. | Support: `MK-EV-000002`, `000004`, `000010`, `000016`, `000021`, `000026`. Counterevidence: Self-reports of contented solitude (`[s026:p0052]`, `[s038:p0051]`). | *Alt:* Genuine emotional self-sufficiency disrupted reluctantly. *Discriminator:* Sustained somatic distress when separated (`[s034:p0157]`, `[s034:p0227]`) and explicit longing (`[s012:p0006]`, `[s034:p0005]`). | High / `ACTIVE` |
| `MK-CL-000002` | `OBSERVATION` | **V01 Lexicon, Orthography & Attribution:** `モブ` and `勝ちヒロイン` do not appear verbatim in V01; V01 uses zero *gikun* pun ruby; `00012.jpeg` = `𠮟`; `[s036:p0126]` (`心は半分取られたかもしれないな`) refers to Hakamada Sousuke, not Yanami Anna. | Support: `MK-EV-000009`, `000023`–`000025`. Counterevidence: None (exhaustive witness check across `s001`–`s041`). | *Alt:* None within V01 witness. Later volumes may introduce `モブ`/`勝ちヒロイン` independently. | Verified / `ACTIVE` |
| `MK-CL-000003` | `INFERENCE` | **V01 Structural & Intermission Design:** V01 varies the `幼馴染` loss across three permutations (with Ch. 3 inverting it so childhood friend Koto wins), uses embedded `文芸部活動報告` drafts as emotional mirrors, and deploys three 3rd-person Intermissions to expose specific epistemic blind spots of Kazuhiko's 1st-person narration. | Support: `MK-EV-000007`, `000012`, `000015`, `000017`, `000019`–`000020`. | *Alt:* Intermissions and drafts function primarily as comic relief. *Discriminator:* Intermission 2 materially reframes Lemon's grief (`[s027:p0042]`) and Intermission 3 solves Ch. 3's `赤飯` mystery (`[s033:p0030]`). | High / `ACTIVE` |
| `MK-CL-000004` | `OBSERVATION` / `INFERENCE` | **V01 Visual Framing (`STILL_IMAGE`/`PARATEXT`):** Imigimuru's 19 unique images reinforce tragicomic irony (`s013`, `s025`, `s037`), center losing-heroine subjectivity (`s031`, `s035` cropping Sousuke's face), segregate ensemble from outside leads (`s010`), and provide subtle counterpoint to Kazuhiko's self-doubt (`s023` showing Komari's blush). | Support: `MK-EV-000001`, `000008`, `000010`, `000014`, `000016`, `000019`, `000022`–`000023`. | *Alt:* Pure commercial anime-style illustration conventions. Visual evidence remains complementary, never overriding prose. | High / `ACTIVE` |
| `MK-CL-000005` | `HYPOTHESIS` | **Kazuhiko → Anna (V01):** Primarily motivated by first-friendship attachment and fierce protective respect for her emotional dignity, rather than active romantic pursuit, though nascent aesthetic/emotional openness remains an open seed. | Support: `MK-EV-000003`–`000004`, `000021`–`000023`. Counterevidence/H2 cues: Physical fluster (`[s028:p0051]`, `[s030:p0839]`), gaze-tracking (`[s034:p0216]`), `並んでいる時間が好きだ` (`[s038:p0053]`). | *Alt (H2):* Unrecognized early romantic infatuation. *Discriminator:* Active defense of Anna's love for Sousuke (`[s034:p0405]`) and 2–3-year friendship prerequisite (`[s038:p0032]`) favor H1 at V01. | Moderate-High (H1) / `OPEN` (H2) |
| `MK-CL-000006` | `HYPOTHESIS` | **Anna → Kazuhiko & Heartbreak Architecture (V01):** Anna experiences delayed somatic grief (`[s018:p0415]`), navigates parental Sousuke expectations (`[s018:p0031]`), still actively loves Sousuke at V01 close (`[s036:p0001]`), and views Kazuhiko as a trusted platonic confidant/friend (`[s038:p0042]`) with bruised vanity explaining `……そんなこと？`/`……そっちかー` (`[s030:p0863]`, `[s038:p0015]`). | Support: `MK-EV-000003`–`000004`, `000006`–`000007`, `000018`, `000021`–`000023`. Counterevidence/H2 cues: Aesthetic sandwich care (`[s034:p0153]`), grooming before "confession" (`[s036:p0224]`), frosty shift (`[s030:p0863]`). | *Alt (H2):* Faint nascent romantic investment conflicting with residual Sousuke love. Also `UNRESOLVED`: Himemiya Karen's private awareness of Anna's pain. | High (ongoing Sousuke love) / `OPEN` (H2) |
| `MK-CL-000007` | `INFERENCE` | **Yakishio Lemon:** Sublimates heartbreak through solitary night sprinting (`[s027:p0042]`) and conscious social grace (`[s030:p0089]`); her relaxed physical intimacy with Kazuhiko (`ぬっくん`, `甘えたい時もあるんだよ` `[s030:p0132]`) is safe platonic camaraderie in V01. | Support: `MK-EV-000008`, `000014`–`000016`, `000021`. | *Alt:* Rebound romantic interest in Kazuhiko. *Discriminator:* Actively nudges Kazuhiko toward Anna (`[s034:p0216]`–`[s034:p0222]`) and ships him with Komari (`[s036:p0137]`). | High / `ACTIVE` |
| `MK-CL-000008` | `INFERENCE` | **Komari Chika:** Beneath severe spoken social anxiety and bathroom-stall isolation (`[s024:p0302]`), exhibits V01's sharpest emotional courage—direct confession (`[s030:p0561]`), zero-stutter artistic autonomy (`[s032:p0040]`–`[s032:p0042]`), morning-after repair with Koto (`[s032:p0062]`), and wingman solidarity for Kazuhiko (`[s036:p0189]`). | Support: `MK-EV-000005`, `000010`, `000013`, `000017`–`000019`, `000022`–`000023`, `000027`. | *Alt:* Purely dependent timid wallflower. Directly falsified by Ch. 3–4 conduct. | High / `ACTIVE` |
| `MK-CL-000009` | `INFERENCE` | **Nukumizu Kaju:** Her theatrical domestic brocon register (`佳樹`/`お兄様`) is situational performance concealing formidable operational and social mastery (`[s033:p0010]`–`[s033:p0034]`), genuine pride in Kazuhiko's social steps (`[s024:p0044]`–`[s024:p0072]`), and strategic partner-vetting (`[s034:p0195]`). | Support: `MK-EV-000005`, `000011`, `000020`–`000021`. | *Alt:* Unfiltered naive sister-complex gag. Directly falsified by Intermission 3 keigo switch & dry-goods store nuance. | High / `ACTIVE` |
| `MK-CL-000010` | `INFERENCE` | **Shikiya Yumeko:** Her lethargic, ellipsis-broken spoken cadence masks top-10 academic acumen (`[s022:p0363]`) and crisp, zero-ellipsis analytical interiority (`[s033:p0005]`–`[s033:p0012]`). | Support: `MK-EV-000005`, `000010`, `000020`. | *Alt:* Vacant/ditzy gyaru. Directly falsified by Intermission 3 interiority. | High / `ACTIVE` |
| `MK-CL-000011` | `OBSERVATION` / `INFERENCE` | **Mitsuki–Chihaya–Lemon Triangle (V01):** Mitsuki's rejection of Lemon is unintentional and unvoiced (grounded in his self-effacing obliviousness `[s024:p0361]` and calm intellectual rapport with Chihaya `[s022:p0197]`–`[s022:p0205]`), leaving Lemon's feelings unconfronted at V01 close. | Support: `MK-EV-000008`, `000014`–`000016`, `000025`. | *Unknown:* Chihaya's private awareness or feelings regarding Lemon remain `UNRESOLVED`. | High (V01 facts) / `OPEN` (Chihaya interiority) |
| `MK-CL-000012` | `OBSERVATION` / `INFERENCE` | **Tamaki–Koto Resolution (V01):** Ten-year mutual devotion was stalled solely by reciprocal misreading of Tamaki's defensive Christmas remark (`[s030:p0768]`–`[s030:p0771]`); once resolved via Kazuhiko's mediation, both commit openly while preserving Komari's club mentorship. | Support: `MK-EV-000012`, `000017`–`000019`, `000030`. | *Alt:* None contradicting explicit V01 dialogue (`[s030:p0808]`–`[s030:p0828]`, `[s032:p0070]`–`[s032:p0082]`). | High / `ACTIVE` |
| `MK-CL-000013` | `INFERENCE` | **Hakamada Sousuke & Ch. 4 Turning Point:** Sousuke's harm stems from oblivious guilt-management rather than malice (evidenced by his ego-free acceptance of scolding `[s034:p0420]` and warm classroom rapport `[s036:p0069]`–`[s036:p0078]`); Kazuhiko's defense of Anna and Anna's bilateral-consensus rebuke (`[s036:p0015]`) complete Kazuhiko's transition out of unilateral martyrdom. | Support: `MK-EV-000021`–`000023`, `000030`. | *Alt:* Sousuke as calculated villain. Falsified by `[s034:p0414]`–`[s034:p0420]`, `[s036:p0040]`, `[s036:p0069]`–`[s036:p0078]`. | High / `ACTIVE` |
| `MK-CL-000014` | `OBSERVATION` / `INFERENCE` | **Institutional & Material Ecology:** Tsuwabuki's lunchtime clubroom ban (`[s024:p0306]`), Student Council audit (`[s022:p0356]`), acoustically porous emergency stairs (`[s018:p0020]`/`[s018:p0351]` → `[s034:p0329]`), LINE exclusion (`[s024:p0231]`), and Toyohashi/Atsumi transit geography (`[s030:p0713]`) materially drive character choices rather than acting as passive backdrop. | Support: `MK-EV-000006`, `000013`, `000022`, `000026`–`000027`, `000029`. | *Alt:* Pure genre convenience. Falsified by tightly linked causal callbacks across chapters. | High / `ACTIVE` |
| `MK-CL-000015` | `HYPOTHESIS` | **Yanami (and Komari) Household Budget Pressure:** Recurring V01 domestic/food cues (`[s019:p0003]`, `[s019:p0011]`, `[s030:p0351]`–`[s030:p0361]`; Komari `[s030:p0457]`, `[s034:p0286]`) suggest real household austerity or irregular income alongside genuine food love, tempered by counter-cues (`お歳暮` `[s022:p0149]`, father's backyard BBQ `[s024:p0206]`). | Support: `MK-EV-000007`, `000017`. Counterevidence: `MK-EV-000028`. | *Alt:* Eccentric parental frugality or pure comedic overspending. Tested by `MK-PRED-0001`. | Moderate / `OPEN` |
| `MK-CL-000016` | `UNRESOLVED` | **V01 Open Plot & Paratext Boundaries:** Konuki's hidden voice-recorder misconception (`[s027:p0009]`–`[s027:p0019]`), Koto's past with Shikiya (`[s022:p0361]`), Koto's `部員全員、兼部` (`[s024:p0351]`) & `来年の合宿` slip (`[s030:p0455]`), expired sauce aftermath, Houkobaru Hibari's character, and `初恋通りの半端モノ`'s text remain open at V01 close. Afterword (`[s039]`) stays segregated as `PARATEXT`. | Support: `MK-EV-000015`, `000031`–`000032`. | Monitored across subsequent sequential units without speculative filling. | `UNRESOLVED` / `OPEN` |

---

## Frozen Prospective Predictions (`V01` Exit Boundary — Prior to Opening `V02`)

*Exposure disclosure: Coordinator, specialists, and reviewer hold general pretrained-model awareness of Makeine's existence beyond V01, with strict procedural sequestration (zero non-V01 source files read). All predictions below are bounded V01-horizon procedural forecasts, not epistemically blind tests.*

| Pred ID | Horizon & Context | Forecast | Competing Alternatives | Confidence & Rationale | Observable Falsifier | Outcome (Later Boundary) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `MK-PRED-0001` | V01 exit (`MK-NOVEL-RUN-01`) | Later depictions of Yanami Anna's family will confirm modest/irregular income or cost-conscious parenting rather than affluence. | Eccentric frugality despite wealth; pure allowance overspending (`MK-EV-000028` counter-cues). | Moderate (`[s019:p0003]`, `[s019:p0011]`, `[s030:p0351]`–`[s030:p0361]`). | Direct depiction showing Yanami's household is wealthy and shortfalls reflect only allowance overspending. | *Pending V02+* |
| `MK-PRED-0002` | V01 exit (`MK-NOVEL-RUN-01`) | Ayano Mitsuki returning Abe Koubou (`[s024:p0327]`) or summer contact will trigger explicit confrontation/closure among Lemon, Mitsuki, and Chihaya. | Mitsuki/Chihaya recede to cameos; Lemon resolves feelings off-page. | High (unvoiced feelings + explicit library-return hook). | Mitsuki/Chihaya leave club orbit without a Lemon-centered closure arc. | *Pending V02+* |
| `MK-PRED-0003` | V01 exit (`MK-NOVEL-RUN-01`) | Kazuhiko, Anna, Lemon, and Komari remain the core 1st-year club unit, pushing Kazuhiko and Komari into management/survival duties as Tamaki and Koto step back for exams. | Anna or Lemon quits immediately; seniors manage club smoothly without handover pressure. | High (3rd-year exams `[s018:p0169]`, Koto `222/228`, Shikiya audit, closing-day commitment). | Anna or Lemon withdraws immediately, or seniors retain smooth control. | *Pending V02+* |
| `MK-PRED-0004` | V01 exit (`MK-NOVEL-RUN-01`) | Kaju will leverage her Momozono/Tsuwabuki Student Council ties (Shikiya, Houkobaru Hibari `[s033:p0025]`–`[s033:p0034]`) or direct visits to enter Kazuhiko's school circle and evaluate his clubmates. | Kaju stays strictly confined to home-bedroom comedy scenes. | High (deliberate Intermission 3 bridge + explicit vetting vow `[s034:p0195]`). | Zero further overlap between Kaju and Tsuwabuki Student Council or clubmates. | *Pending V02+* |
| `MK-PRED-0005` | V01 exit (`MK-NOVEL-RUN-01`) | Either Konuki's mistaken voice-recorder triangle theory (`[s027:p0009]`–`[s027:p0019]`) or Koto's unexplained history with Shikiya (`[s022:p0361]`) will resurface meaningfully. | Both remain one-off V01 gags/flavor lines. | Moderate (explicitly planted unresolved threads). | Neither thread recurs meaningfully in subsequent volumes. | *Pending V02+* |
| `MK-PRED-0006` | V01 exit (`MK-NOVEL-RUN-01`) | As Anna's attachment to Sousuke loosens, friction between her "we're just friends" baseline (`[s038:p0042]`) and possessive/teasing reactions when Kazuhiko grows close to other girls will test whether `……そっちかー` (`[s038:p0015]`) was bruised pride alone or a nascent romantic seed. | Total platonic indifference or enthusiastic wingmanning by Anna without possessive friction. | Moderate (`[s030:p0863]`, `[s038:p0015]` balanced against `[s036:p0001]`). | Anna exhibits zero possessive/jealous friction when Kazuhiko forms close 1-on-1 ties with other girls. | *Pending V02+* |

---

## Revision & Errata Log

- **V01 Pre-Acceptance Adjudication (2026-12-03):** Six independent critical-review items (`REV-V01-01`–`REV-V01-06`, reviewer `e56d0375`) were directly re-verified against `MK-LN-V01` and resolved prior to V01 freeze (detailed in `MAKEINE_V01_DEEP_READING.md` §8.2 and `checkpoints/MAKEINE_NOVEL_V01_CHECKPOINT.md`). **Post-freeze revisions/errata to date: 0.**
