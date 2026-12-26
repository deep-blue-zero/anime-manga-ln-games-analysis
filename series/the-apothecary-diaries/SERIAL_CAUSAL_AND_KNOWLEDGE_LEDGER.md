---
title: "The Apothecary Diaries — Serial Causal and Knowledge Ledger"
artifact_id: AP_SERIAL_LEDGER
artifact_type: serial_state_ledger
version: "1.1"
status: canonical
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
authority_generation: AP-INITIAL
authority_scope: "Accepted INITIAL serial causal/knowledge ledger through AP-JP-V01 (AP-WV-0001): 12 timeline nodes, 12 knowledge rows, 10 causal models, 12 institutional rules, 4 serial disputes"
source_boundary: "Admitted: Japanese V01 (AP-WV-0001); authorized unadmitted: Japanese V02–V16 (AP-WV-0002–0016); separate simplified Chinese V15 (AP-WV-ZH15) strictly NOT_ADMITTED"
created: 2026-11-07
last_updated: 2026-12-26
---

# Serial causal and knowledge ledger

## Responsibility

This ledger keeps event ordering, explanations, access to information and institutional conditions separable across Japanese volume readings. It avoids the common failure where a later explanation overwrites an earlier uncertainty. At committed frontier **`AP-JP-V01` (`AP-WV-0001`, `AP-TX-0001`)**, it registers `12` temporal/disclosure nodes (`AP-T-0001`–`0012`), `12` knowledge-asymmetry rows (`AP-K-0001`–`0012`), `10` depicted causal models (`AP-M-0001`–`0010`), `12` institutional rules (`AP-I-001`–`012`), and `4` serial disputes (`AP-SD-0001`–`0004`), with full arguments in [V01 deep reading](readings/AP_JP_V01_READING.md).

The registers share evidence IDs but have distinct responsibilities. Full arguments, including causal alternatives and linguistic evidence of uncertainty, remain in the cited readings. A table is not a substitute for them.

## Operational register schemas

| Register / ID | Required fields and distinctions |
|---|---|
| Event/time `AP-T-nnnn` | Witness/version; event identity as established; disclosure unit/section; story-time constraints and uncertainty; predecessor/successor evidence; publication/edition relation if relevant; admitted frontier; focalization; supporting evidence; alternative placement; full reading |
| Knowledge `AP-K-nnnn` | Named knower or reader/narrator position; proposition; belief/knowledge/rumor/misconception/unknown state; acquisition route/time; confidence; who lacks it; disclosure position; concealment/audience; supporting and contrary evidence; change relation; prospective/retrospective mode |
| Causal model `AP-M-nnnn` | Event/question; conditions; actor perception/appraisal; affect; options and constraints; choice/non-action; mechanism; consequence; asserted versus inferred links; rival model; discriminating evidence; missing link; current claim version; dependent findings |
| Institution/practice `AP-I-nnnn` | Source-established institution/practice; stated rule and speaker authority; observed procedure; resources/eligibility; exceptions; who is constrained; enforcement/consequence; change/continuity; rival description; evidence; full argument |
| Continuity/dispute `AP-SD-nnnn` | Conflicting event/knowledge/rule routes; witness/language; boundary; possible cause; alternative state models; needed evidence; dispute ID in claim ledger; affected outputs and unresolved status |

A knowledge row must never use a later source to fill an earlier person's mind. “Narrator knows,” “reader has been told” and “subject believes” are different row keys. Silence can mean absence of evidence; it does not itself prove ignorance or concealment.

Use explicit `UNKNOWN`, `UNRESOLVED`, `NOT_APPLICABLE_WITH_REASON` or bounded intervals rather than blank cells that resemble certainty. Narrative-date estimates are hypotheses with routes. Causal-state confidence attaches to the individual link, not merely the outcome.

## State and continuity rules

The common state key is `witness/version + source frontier + disclosure position + story-time constraint + epistemic mode`. Subject/role/resource and directed relationship conditions are linked to the character ledger. Edition comparison remains `EDITION_COMPARATIVE` and never overwrites the Japanese prospective state.

A new revelation creates a new knowledge/revision event. A genuine change in rules requires its mechanism or an explicit unresolved cause; different testimony alone does not establish institutional change. A successful explanation proposed inside the story is still testimony until the text supplies relevant corroboration.

Classify contradictions using the claim-ledger dispute enum. Preserve both models while unresolved. Record whether an apparent contradiction is in source bytes, character assertions, narrator presentation or analyst interpretation. Each requires a different correction path.

## Update, validation and history

After each future full reading, append newly established events/knowledge and changes, then update current-view pointers. A no-change finding names the inspected unit and dimensions checked. Never silently replace an earlier row with the final state. Changes to story ordering or mechanisms trigger all linked claim/subject/study dependency checks.

Review central chains against their primary routes: does each asserted causal link have the claimed evidence; can a rival explain the same sequence; did the agent confuse information availability with an actual inference? Check at least one low-stakes or routine counterexample where available before promoting a generalized decision tendency.

The active sequential owner maintains this surface; a checkpoint reviewer reconciles it at a frozen boundary. Later synthesis may propose reclassification, retaining original rows and full arguments through the claim-revision route.

| Administrative gap ID | State at V01 (`AP-TX-0001`) | Consequence | Resolution status |
|---|---|---|---|
| AP-SA-001 | `CLOSED` (`AP-TX-0001`, 2026-12-26) | Serial baseline initialized for `AP-JP-V01` (`AP-T-0001`–`0012`, `AP-K-0001`–`0012`, `AP-M-0001`–`0010`, `AP-I-001`–`012`) | Resolved for V01; extends sequentially through V02–V16 |
| AP-SA-002 | `CLOSED_FOR_V01` (`OPEN` for V02–V16) | V01 32-chapter spine, five-clock timeline, and 4 intra-volume freezes audited | V02–V16 map strictly prospectively upon admission |
| AP-SA-003 | `OPEN` (deferred to checkpoint `AP_CP01`) | Standalone specialist commissioning awaits multi-volume role-gap review | Assessed at `AP_CP01` (`V04`) and subsequent checkpoints |

## Admitted serial registers (`AP-JP-V01` / `AP-WV-0001`)

All rows below share state key `AP-WV-0001 + frontier V01 + prospective_ja_mode`, analytical home [V01 deep reading](readings/AP_JP_V01_READING.md).

### Event & disclosure timeline (`AP-T-0001`–`0012`)

| Event ID | Story-world time | Discourse locator | Narrator disclosure | Character discovery | Reader reassessment |
|---|---|---|---|---|---|
| `AP-T-0001` | 16 years pre-V01 | `S54 P0066`–`P0071`, `S55 P0046`–`P0047` | Retroactively disclosed Ch. 28–29 via archive + confrontation | Maomao reads chronicle Ch. 28; Ah-Duo/Fengming lived it | Reframes Ah-Duo’s infertility and links synchronous `皇弟` birth to Gaoshun’s 16-year care of Jinshi (`S40 P0198`). |
| `AP-T-0002` | 16 years pre-V01 (infancy) | `S54 P0078`–`P0085`, `S55 P0055`–`P0069` | Retroactively disclosed Ch. 28–29 | Maomao discovers Luomen’s banishment/mutilation & infant honey cause; Ah-Duo still ignorant | Overturns Ch. 3’s blanket face-powder attribution (`S15 P0046`) and explains palace medicinal flora (`S54 P0081`). |
| `AP-T-0003` | ~5–14 years pre-V01 | `S33 P0077`–`P0085`, `S54 P0034`, `S55 P0073`–`P0080` | Layered across Ch. 17, 28, 29 | Maomao links Lishu’s infant honey trauma to Fengming’s abrupt rejection | Explains Lishu’s ostracism, honey recoil, and secret watching of Garnet Pavilion. |
| `AP-T-0004` | ~3 months pre-Ch. 1 | `S11 P0005`–`P0006`, `S32 P0076`, `S57 P0023` | Opened Ch. 1; bare-face cause Ch. 16; merchant-house trade link Ch. 31 | Jinshi discovers trade-list overlap in Ch. 31 | Converts abduction from isolated premise into trigger for Ch. 31 mass dismissal. |
| `AP-T-0005` | Summer (V01 Month 1–2) | `S11`–`S18` | Sequential Ch. 1–6 (Jinshi shifts Ch. 3, 6) | Gyokuyou heeds warning; Lihua rejects; Jinshi unmasks Maomao | Installs Maomao in Jade Pavilion; reveals Jinshi’s manipulative `試金石` role. |
| `AP-T-0006` | Late Summer (~Month 2–4) | `S19`–`S25` | Sequential Ch. 7–11 (Jinshi shift Ch. 8; Yinghua shift Ch. 10) | Maomao solves border wood & cacao; confides Fuyou conjecture only to Gyokuyou | Links Ch. 7 frontier cover-up to Fuyou’s Ch. 8/11 grant; plants wall-climb puzzle (`S25 P0097`). |
| `AP-T-0007` | Late Summer–Autumn (~2 months) | `S26`–`S27` | Sequential Ch. 12–13 | Maomao detects hoarded powder on Lihua; nurses recovery | Exposes Maomao’s hot rage threshold and class-tiered punishment (`S27 P0008`). |
| `AP-T-0008` | Autumn (~6+ months from home) | `S28`–`S29` | Sequential Ch. 14–15 (eunuch flashback; Jinshi shift) | Maomao demonstrates flame colors; Jinshi launches burn search | Seeds Fengming’s identification two months later (`S50 P0004`, `P0012`). |
| `AP-T-0009` | Early Winter (Garden Party) | `S29`–`S40` | Sequential Ch. 15–20 (Gaoshun, Lihaku, Jinshi shifts) | Maomao detects poison, exposes Lishu’s seafood intolerance & dish swap; Jinshi hides Qilin pin | Establishes Lishu as target, inside job, and Jinshi’s exalted-rank clues. |
| `AP-T-0010` | Winter (~10 months from home) | `S41`–`S48` | Sequential Ch. 21–24 (Lihaku, Hongniang, Gaoshun shifts) | Maomao visits home, reconstructs a Ch. 23 attempted murder (unconfirmed, `AP-D-0006`); Jinshi misreads Lihaku payment | Deepens pleasure-district mirror (`S45 P0141`), Luomen’s clinical superiority, and Jinshi’s `俺` jealousy. |
| `AP-T-0011` | Deep Winter (Pre-New Year) | `S49`–`S56` | Sequential Ch. 25–30 (Jinshi/Gaoshun shifts) | Maomao solves Kounen salt death, refutes bound-foot climb, confronts Fengming, bids Ah-Duo farewell | Unifies 16-year conspiracy, settles Fengming via suppressed-motive bargain, plants unconfirmed swap conjecture. |
| `AP-T-0012` | Late Winter / New Year | `S57`–`S58` | Sequential Ch. 31 & Final Ch. (Jinshi/Gaoshun shifts + coda) | Maomao dismissed via trade purge; Gaoshun orchestrates banquet reunion; Jinshi visits brothel | Resolves Ch. 31 miscommunication and opens V02 buyout transition. |

### Knowledge-asymmetry register (`AP-K-0001`–`0012`)

| Knowledge ID | Proposition / hypothesis | Knower(s) at V01 close | Non-knower(s) at V01 close | Locator & epistemic state |
|---|---|---|---|---|
| `AP-K-0001` | East-yard silk deteriorates from lack of shade-drying (`陰干し`), not water quality. | Maomao, Reader | Laundry maids | `S14 P0036`–`P0037` (withheld by Maomao) |
| `AP-K-0002` | Maomao’s left-arm scars are self-inflicted pharmacological experiments, not paternal abuse. | Maomao, Luomen, Reader (partly Hongniang) | Jade Trio, courtesans, neighbors | `S19 P0020`–`P0035`, `S22 P0012` (uncorrected misconception) |
| `AP-K-0003` | Jinshi runs off-the-record consort chastity tests (`試金石`) for the Emperor. | Emperor, Jinshi, Gaoshun, Reader | Maomao, consorts | `S20 P0037`–`P0041` (secret institutional role) |
| `AP-K-0004` | Fuyou’s feigned-sleepwalking fraud conjecture. | Maomao, Gyokuyou, Reader | Jinshi, Gaoshun | `S25 P0058`–`P0094` (unconfirmed conjecture; concealed from Jinshi) |
| `AP-K-0005` | Jinshi’s concealed Qilin hairpin, 16-year lifelong care by Gaoshun, and heavy legislative workload. | Jinshi, Gaoshun, Reader | Maomao | `S40 P0161`–`P0204`, `S48 P0020`–`P0021` (concealed status clues) |
| `AP-K-0006` | Courtly romantic/sponsorship symbolism of gifted hairpins. | Gyokuyou, Hongniang, Jade Trio, Jinshi, Lihaku, Reader | Maomao (learns guarantor rule by Ch. 21; blind to romantic layer) | `S32 P0103`–`P0108`, `S43 P0011`–`P0016` (cultural blind spot) |
| `AP-K-0007` | Ch. 23 layered-liquor wheat-straw murder reconstruction. | Luomen (inferred), Maomao, Reader | Brothel patrons, authorities | `S45 P0103`–`P0139` (unconfessed hypothesis; withheld) |
| `AP-K-0008` | Why Jinshi raged and broke his teacup in Ch. 24 (assuming sexual payment to Lihaku). | Jinshi, Gyokuyou, Gaoshun, Hongniang, Reader | Maomao (`S53 P0206`) | `S46 P0058`–`P0075`, `S48 P0014`–`P0016` (semantic omission) |
| `AP-K-0009` | Fengming’s hidden 16-year infant-honey guilt and Luomen’s exact bond to Maomao. | Maomao, Fengming (executed), Reader | Jinshi, Gaoshun, Ah-Duo | `S55 P0042`–`P0150` (deliberately suppressed to shield Ah-Duo) |
| `AP-K-0010` | Ah-Duo was the unnamed drinking host (`家主`) who dismissed tipsy Jinshi on farewell eve. | Ah-Duo, Jinshi, Reader | Maomao (`S56 P0082`, `P0090`) | `S56 P0089`–`P0090` (missed referent) |
| `AP-K-0011` | Maomao’s unvoiced baby-swap conjecture (`S56 P0115`–`P0135`). | Maomao (self-dismissed), Reader | Jinshi, Gaoshun, Ah-Duo, Luomen | `S56 P0115`–`P0135` (unconfirmed speculation; `AP-D-0002`) |
| `AP-K-0012` | Jinshi dismissed Maomao to avoid treating her as a tool, and Gaoshun engineered the epilogue reunion via Lihaku. | Jinshi (motive only), Gaoshun (both), Reader | Maomao | `S57 P0091`–`P0097`, `S58 P0115`–`P0116` (withheld behind-the-scenes action) |

### Depicted causal models (`AP-M-0001`–`0010`)

| Model ID | Domain | Depicted V01 mechanism (strictly bounded to text) | Key locators & linked claim |
|---|---|---|---|
| `AP-M-0001` | Cosmetic toxicology | White-lead face powder (`鉛《えん》白《ぱく》入りのおしろい`, named Ch. 29) enters via pores, mouth and nose (`S26 P0095`) and, by Jinshi’s inference (`S15 P0045`), via placenta and nursing, causing wasting, headache, abdominal pain, nausea, and infant death. | `S14 P0061`, `S15 P0045`, `S26 P0095`, `S55 P0055` (`AP-C-0004.v1`) |
| `AP-M-0002` | Dose / host relativity | Toxicity scales with body mass (`S19 P0013`), acquired habituation (excluding `河豚`/`蕎麦`), acute overload (salt `S49 P0078`), and infant vulnerability (ordinary honey `S55 P0063`). | `S18 P0039`, `S36 P0061`, `S39 P0009`, `S49 P0078`, `S55 P0063` (`AP-C-0004.v1`, `0010.v1`) |
| `AP-M-0003` | Excretion nursing | Recovery from accumulated cosmetic poison via stopping exposure + fiber, hydration, salted broth, urination, ventilation, sponge bathing, and steam-bath sweating. | `S27 P0003`–`P0039` (`AP-C-0010.v1`) |
| `AP-M-0004` | Phytotoxic smoke / contact | Toxic local plants (e.g. `石楠花《しゃくなげ》`) poison via ingestion (whittled chopsticks) or burning green wood (campfires), striking diners and bystanders; actual field-camp species unverified. | `S19 P0055`–`P0056`, `P0078`–`P0086` (`AP-C-0010.v1`) |
| `AP-M-0005` | Evaporative cooling & stimulants | Unglazed water-jar evaporation cools fats enough to set cacao confections; stimulants cross-tolerate with alcohol and over-circulate blood in excess (`鼻血`). | `S21 P0019`, `P0055`–`P0057`, `P0072` (`AP-C-0010.v1`) |
| `AP-M-0006` | Flame-color assay | Minerals/powders soaked in water or dry-added color charcoal flames (unnamed red/blue-green powders; table salt = yellow), transferable from fireworks to forensic shard testing. | `S28 P0098`–`P0110`, `S29 P0018`, `S49 P0071`–`P0074` (`AP-C-0010.v1`) |
| `AP-M-0007` | Food intolerance (`食べられない食物`) | Specific foods (`鯖`, `あわび`, `蕎麦`, eggs/wheat/dairy) trigger hives (`発疹`/`蕁麻疹`), airway narrowing, respiratory distress, or heart failure—equivalent to poison if served knowingly. | `S37 P0069`, `S39 P0006`–`P0023` (`AP-C-0005.v1`) |
| `AP-M-0008` | Latent trace forensics | Cloth-wiped silver tarnishes with arsenic (`S36 P0049`) and retains skin-oil grip zones revealed by powder-and-cotton dusting (hand count/position readable; ridge patterns unreadable). | `S36 P0049`, `S40 P0074`–`P0086` (`AP-C-0005.v1`, `0010.v1`) |
| `AP-M-0009` | Fluid density & gastric absorption | Light liquor layered atop dense liquor lets a straw bypass the toxic top layer; water is counterproductive if gastric acid slows raw toxin uptake, yet dilutes pre-dissolved liquid toxins. | `S45 P0050`–`P0052`, `P0125`–`P0127` (`AP-C-0010.v1`, `0011.v1`) |
| `AP-M-0010` | Architectural & vital-sign forensics | Protruding corner builder-bricks allow agile wall-climbing (`S50 P0074`, `S56 P0007`) yet preclude bound-foot (`纏足`) solo climbing; bloodied shredded fingernails prove live moat immersion (`S50 P0080`–`P0081`). | `S50 P0042`, `P0074`–`P0081`, `S56 P0007` (`AP-C-0010.v1`, `0011.v1`) |

### Institutional rules & observed workarounds (`AP-I-001`–`012`)

| Rule ID | Institution / practice | Stated rule & locator | Observed procedure, workaround & enforcement asymmetry |
|---|---|---|---|
| `AP-I-001` | Rear Palace male exclusion (`後宮男子禁制`) | Only Emperor, male imperial kin, and eunuchs enter (`S11 P0016`, `S41 P0047`–`P0048`). | Gatehouse rooms (`S41 P0051`); causes medical shortage (`S22 P0057`) & covert liaisons (`S22 P0123`). |
| `AP-I-002` | Maid 2-year term, 20% remittance & abduction loophole | 2-year paid service (`S11 P0008`), 20% natal cut (`S18 P0017`), willful-blindness buyer exemption (`S32 P0081`). | Hongniang’s broken-pitcher restitution + untaxed hazard bonus (`S18 P0060`–`P0069`). |
| `AP-I-003` | Consort fertility mandate, bestowal (`下賜`), & retirement | Salaried literate career (`S16 P0007`) tied to male heirs (`S14 P0008`, `S53 P0029`, `S55 P0025`). | Imperial favor grants Ah-Duo detached palace (`S55 P0152`); Fuyou manipulates disfavor (`S25 P0077`–`P0083`). |
| `AP-I-004` | Medical office gender/castration bottleneck | Women barred; male physicians refuse castration (`S22 P0057`, `S55 P0044`–`P0045`). | Lone incompetent physician relies informally on Maomao (`S22 P0058`, `S28 P0029`). |
| `AP-I-005` | Confinement & hairpin-guaranteed home leave (`里帰り`) | Escape = death (`S22 P0147`); temporary leave requires high-ranking guarantor (`S41 P0071`, `S46 P0042`). | Maomao trades Verdigris access for Lihaku’s sponsorship (`S41 P0085`–`S43 P0003`); corner-brick climbs go unseen. |
| `AP-I-006` | Pavilion labor division & food-tasting protocol (`毒見役`) | Cleaning/laundry belong to lower bureaus (`S19 P0003`); tasters swallow and use silver (`S18 P0035`, `S36 P0049`–`P0050`). | Jade & Garnet staffs breach rank lines for security/loyalty (`S22 P0016`, `S53 P0129`). |
| `AP-I-007` | Consort–eunuch chaperone mandate | Eunuchs require a lady-in-waiting witness when visiting High Consorts (`S19 P0041`, `S49 P0007`). | Jinshi uses rule to detain Maomao (`S49 P0007`–`P0012`); waived in Ah-Duo’s private farewell drinking (`S56 P0089`). |
| `AP-I-008` | Collective liability, class-tiered penalties, & cover-ups | Curses = clan death (`S14 P0011`); poisoning triggers execution, kin mutilation, 80 trade-link dismissals (`S57 P0008`–`P0012`). | Eunuch flogged vs. noble maid confined (`S27 P0008`); elite falsification power (`S53 P0088`, `S57 P0015`). |
| `AP-I-009` | High consort ritual codes & banquet endurance | 7-day mourning (`S16 P0002`), Four Consorts colors (`S34 P0021`), `出家` remarriage reset (`S33 P0078`). | Maomao’s heated-stone underclothes adopted up to the Emperor (`S29 P0101`–`P0106`); attendants weaponize color/menu against Lishu (`S40 P0126`). |
| `AP-I-010` | Jinshi’s extra-departmental oversight | Stands above all 3 Rear Palace divisions (`S22 P0045`), runs consort blacklists (`S20 P0038`), vets bills (`S48 P0021`). | Unexplained rank + concealed `麒麟` hairpin (`S40 P0192`); beauty lever fails on Maomao (`S29 P0053`). |
| `AP-I-011` | Pleasure-district commercial rules | Age-15 personal client floor (`S53 P0142`), referral entry (`S44 P0060`), no-touch fees (`S58 P0053`), blacklisting (`S45 P0097`). | Debt coercion on Maomao (`S44 P0078`) coexists with brothel protection from street assault (`S50 P0046`–`P0047`). |
| `AP-I-012` | Imperial command (`勅命`) vs. factional noncompliance | Sovereign order (`S26 P0022`, `P0035`) and safety bans (`S26 P0032`). | Aristocratic Crystal Pavilion maids defy `勅命` until physically checked by Jinshi and Maomao (`S26 P0059`–`P0107`). |

### Serial continuity & causal disputes (`AP-SD-0001`–`0004`)

| Serial Dispute ID | Linked claim dispute | Boundary & conflicting routes (`AP-JP-V01`) | Status & needed evidence |
|---|---|---|---|
| `AP-SD-0001` | `AP-D-0001` | Jinshi’s apparent age (~20 estimate `S22 P0047` vs. younger unmasked face `S37 P0034`, `S46 P0051`) vs. Gaoshun’s 16-year lifelong care (`S40 P0185`, `P0198`). | `OPEN`; requires explicit age/timeline disclosure in `V02`+. |
| `AP-SD-0002` | `AP-D-0004` | Unexplained operational connection between Fengming’s colored-flame slips (`S28`–`S29`) and the Garden Party soup poison (`S36`–`S40`, `S55`). | `OPEN`; requires later testimony if revisited. |
| `AP-SD-0003` | `AP-C-0004.v1` | Unverified cause of death of the two post-accession imperial princesses (`S14 P0004`, `P0008`) after Ch. 29 removes Ah-Duo’s son from the lead-powder list (`S55 P0049`). | `OPEN`; bounded forensic silence in V01. |
| `AP-SD-0004` | `AP-D-0005`, `AP-D-0006` | Ch. 23 tobacco-sting palatability gap (`S45 P0123` vs. `S45 P0127`) and unverified Ch. 14 cacao rumor (`S28 P0017`). | `OPEN`; unconfirmed in V01. |

## Update history

| History ID | Date | Operation | Result |
|---|---|---|---|
| AP-SL-H001 | 2026-11-07 | Initialized distinct temporal, knowledge, causal and institution schemas | Administrative obligations retained; zero narrative state rows |
| AP-SL-H002 | 2026-12-26 | `AP-TX-0001` (`AP-JP-V01` / `AP-WV-0001`): Closed `AP-SA-001`, closed `AP-SA-002` for V01, populated `AP-T-0001`–`0012`, `AP-K-0001`–`0012`, `AP-M-0001`–`0010`, `AP-I-001`–`012`, and `AP-SD-0001`–`0004` | Established initial V01 serial, causal, knowledge, and institutional baseline (`1/16` admitted) |
