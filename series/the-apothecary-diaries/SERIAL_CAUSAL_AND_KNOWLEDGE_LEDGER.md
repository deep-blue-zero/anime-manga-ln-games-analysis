---
title: "The Apothecary Diaries — Serial Causal and Knowledge Ledger"
artifact_id: AP_SERIAL_LEDGER
artifact_type: serial_state_ledger
version: "1.2"
status: canonical
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
authority_generation: AP-INITIAL
authority_scope: "Accepted INITIAL serial causal/knowledge ledger through AP-JP-V02 (AP-WV-0002): 26 timeline nodes, 26 knowledge rows, 21 causal models, 21 institutional rules, 9 serial disputes"
source_boundary: "Admitted: Japanese V01–V02 (AP-WV-0001–0002); authorized unadmitted: Japanese V03–V16 (AP-WV-0003–0016); separate simplified Chinese V15 (AP-WV-ZH15) strictly NOT_ADMITTED"
created: 2026-11-07
last_updated: 2026-12-26
---

# Serial causal and knowledge ledger

## Responsibility

This ledger keeps event ordering, explanations, access to information and institutional conditions separable across Japanese volume readings. It avoids the common failure where a later explanation overwrites an earlier uncertainty. At committed frontier **`AP-JP-V02` (`AP-WV-0002`, `AP-TX-0002`)**, it holds `26` temporal/disclosure nodes (`AP-T-0001`–`0026`), `26` knowledge-asymmetry rows (`AP-K-0001`–`0026`), `21` depicted causal models (`AP-M-0001`–`0021`), `21` institutional rules (`AP-I-001`–`021`), and `9` serial disputes (`AP-SD-0001`–`0009`), with full arguments in [V01 deep reading](readings/AP_JP_V01_READING.md) and [V02 deep reading](readings/AP_JP_V02_READING.md).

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
| AP-SA-002 | `CLOSED_FOR_V01_V02` (`OPEN` for V03–V16) | V01 (32-chapter) and V02 (22-chapter) spines, five-clock timelines, and 8 intra-volume freezes audited | V03–V16 map strictly prospectively upon admission |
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

## Admitted serial registers (`AP-JP-V02` / `AP-WV-0002` Extensions)

All rows below share state key `AP-WV-0002 + frontier V02 + prospective_ja_mode`, analytical home [V02 deep reading](readings/AP_JP_V02_READING.md).

### Event & disclosure timeline (`AP-T-0013`–`0026`)

| Event ID | Story-world time | Discourse locator | Narrator disclosure | Character discovery | Reader reassessment |
|---|---|---|---|---|---|
| `AP-T-0013` | ~30+ yrs pre-V02 (Former reign) | `S25 P0137`, `S30 P0022`–`P0023`, `S36 P0073`, `P0085`–`P0087`, `S40 P0003`, `P0033` | Retroactive Ch. 7, 10, 14, 16, 18 | Jinshi knows abdominal-incision birth; Maomao knows Luomen’s forced castration & timber ban | Links `女帝` (“Female Emperor” / Former Empress Dowager) policies across Luomen’s castration, Quack Doctor’s village ruin, and Shishou’s power. |
| `AP-T-0014` | ~17–19 yrs pre-V02 *(tension w/ `AP-T-0001` 16 yrs)* | `S36 P0019`–`P0020`, `P0053`–`P0058`, `P0088` | Retroactive Ch. 14 (Jinshi shift) | Jinshi/Gaoshun lived it; Maomao unaware of Basen milk-brotherhood & abdominal-incision tie | Explains why Luomen attended the current Empress Dowager while Ah-Duo was neglected; sharpens `19`-vs.-`16` tension (`AP-SD-0001`). |
| `AP-T-0015` | ~17–18 yrs pre-V02 (pre-Luomen exile) | `S46 P0014`–`P0026`, `S48 P0007`–`P0054`, `P0092` | Retroactive Ch. 20 (Lakan shift) | Lakan/Fengxian/Meimei lived it; Maomao infers conception mechanics Ch. 20 | Discloses Lakan’s facial-recognition impairment, youthful blue-rose prank, Fengxian’s wager, and Luomen’s fall triggering Lakan’s 3-year tour. |
| `AP-T-0016` | ~14–17 yrs pre-V02 (3-yr exile + aftermath) | `S26 P0032`–`P0041`, `S27 P0006`–`P0012`, `S48 P0055`–`P0116`, `P0241`–`P0250` | Layered Ch. 8, 9, 20 | Lakan finds `ゆびきり` (“finger-cutting vow/curse”) fingertips & sees toddler Maomao with Luomen; Maomao learns via brothel leaks | Explains Maomao’s warped left pinky, Fengxian’s maimed left ring finger & `梅毒` (“syphilis”), and Lakan’s 10-year restitution. |
| `AP-T-0017` | ~10 yrs pre-V02 | `S18 P0011`, `P0019`, `P0054`–`P0062` | Retroactive Ch. 4 (archive + Gaoshun) | Gaoshun handled pre-eunuch; Maomao reads wooden slips | Establishes Gaoshun’s earlier outer-court investigative career and blowfish-like `鱠` (“vinegared raw fish”) precedent. |
| `AP-T-0018` | ~5–6 yrs pre-V02 (accession) | `S13 P0033`, `S14 P0070`–`P0071`, `S36 P0037`–`P0042`, `P0059` | Layered Ch. 1, 2, 14 | Jinshi/Gaoshun enacted disguise; Maomao unaware | Dates slavery abolition (`官奴婢`/`奴婢`) and launch of Jinshi’s 24-year-old eunuch mask + daily tuber-powder regimen. |
| `AP-T-0019` | V02 Month 1 (<1 mo post-New Year) | `S10`–`S16` | Prologue & Ch. 1–2 (Jinshi shift Prologue) | Maomao hired via `冬虫夏草` (“winter-worm summer-grass”), fails `官女` exam, solves flour blast; Suirei smelled | Opens Emperor wager, Outer Court arc, and concealed Day-1 `祭具` (“ritual implements”) theft (`S31 P0009`). |
| `AP-T-0020` | V02 Month 1–2 (Winter) | `S17`–`S21` | Ch. 3–5 (Jinshi shifts Ch. 3, 4) | Loulan debuts; Maomao runs `後宮教室`, solves seaweed coma & `焊` (“solder”) will | Introduces Lakan, Basen, & Loulan; plants `礼部` (“Ministry of Rites”) coma & low-melting alloy nodes. |
| `AP-T-0021` | V02 Month 2 (Late Winter) | `S22`–`S29` | Ch. 6–9 (Jinshi shifts Ch. 8, 9) | Maomao disguises “Jinka”, tends Fengxian; Jinshi deduces Lakan’s paternity | Exposes Maomao’s street-inn misinference, Luomen eunuch-physician hint to Jinshi, & Maomao’s glare at Lakan’s name. |
| `AP-T-0022` | V02 ~2 mos Outer Court service | `S30`–`S31` | Ch. 10–11 | Maomao tastes tuber powder blindly, finds Suirei’s garden; Lihaku links theft/pipe | Produces overlapping-circle conspiracy model & Jinshi’s `牛黄` (“ox bezoar”) bounty. |
| `AP-T-0023` | V02 Month 2–3 (`中祀` day + aftermath) | `S32`–`S35` | Ch. 12–13 | Maomao rescues celebrant Jinshi (with Lakan’s entry aid), exposes Suirei’s coffin swap | Confirms Jinshi’s royal ritual officiation & Suirei’s live escape with external accomplices. |
| `AP-T-0024` | V02 Late Winter → Early Spring | `S36`–`S41` | Ch. 14–17 (Jinshi shift Ch. 14; Lihaku shift Ch. 17) | Gyokuyou’s missed menses returns Maomao to Jade Pavilion; paper diagnosis; Lihaku test | Delivers Ch. 14 non-eunuch/age-19 reveal, Quack Doctor sacrifice, & Jinshi–Lihaku trust. |
| `AP-T-0025` | V02 Spring (~1 mo prep to banquet) | `S42`–`S48` | Ch. 18–20 (Jinshi shifts Ch. 18, 19; Lakan shifts Ch. 19, 20) | Gyokuyou pregnancy confirmed; forced dyed roses & `爪紅` lure; Maomao beats Lakan; Lakan buys Fengxian | Introduces Shishou, resolves Lakan–Fengxian arc, discloses Madam-signed contract asymmetry. |
| `AP-T-0026` | V02 Epilogue (several days post-banquet) | `S49`–`S51` | Final Chapter | Maomao dances on outer wall, tears stitches, carried down by Jinshi, demands `牛黄` | Closes V02 with warming ease, court elixir-hoarding rumor, & V03 hooks. |

### Knowledge-asymmetry register (`AP-K-0013`–`0026`)

| Knowledge ID | Proposition / hypothesis | Knower(s) at V02 close | Non-knower(s) at V02 close | Locator & epistemic state |
|---|---|---|---|---|
| `AP-K-0013` | Emperor–Jinshi “gardener” wager (`賭け`) awaiting a new `東宮` (“Crown Prince”). | Emperor, Jinshi, Gaoshun (contextual), Reader | Maomao, consorts, court | `S10`–`S12`, `S36 P0089`–`P0092` (secret imperial arrangement) |
| `AP-K-0014` | Verdigris Madam snatched Luomen’s brush and signed a binding deed differing from `［傍点：猫猫の］見た書類` (“the document *Maomao* saw”). | Jinshi, Gaoshun, Madam, Luomen (glimpsed `S12 P0041`), Reader | Maomao (`S45 P0072`) | `S12 P0041`, `S45 P0078`–`P0080` (withheld contract terms) |
| `AP-K-0015` | Jinshi is `19` (not `24`), physically intact taking daily `男でなくす薬` (“medicine making one not a man”), and Basen is Gaoshun’s youngest son / Jinshi’s milk-brother. | Emperor, Jinshi, Gaoshun, Suiren (household), Reader | Maomao (blind taste `S30 P0065`), Lihaku, consorts, court | `S36 P0019`–`P0066` (strictly concealed status; Lakan knows high rank `S27 P0080`, intact physiology unverified) |
| `AP-K-0016` | Jinshi officiated `中祀` (“Middle Rite”) as royal celebrant. | Jinshi, Gaoshun, Basen, Maomao (willfully unprobed `S35 P0071`), Lakan (presumed), ritual staff, Reader | Lihaku, Rear Palace ladies, outer-court clerks | `S32 P0153`–`P0168`, `S35 P0071`–`P0072` (active non-inquiry by Maomao) |
| `AP-K-0017` | Luomen’s merged biography: Western-trained abdominal-incision surgeon + Lakan’s paternal uncle + Maomao’s adoptive father. | Reader (full merge); Lakan (uncle + adoptive father); Maomao (West + castration + exile, NOT abdominal incision); Jinshi (surgeon & adoptive father unmerged) | Jinshi (unmerged `S26 P0108`–`P0110`, `S36 P0086`, unaware of Lakan kinship); Maomao (unaware of Empress Dowager surgery) | `S25 P0122`–`P0144`, `S26 P0104`–`P0110`, `S36 P0085`–`P0088`, `S46 P0014`, `S48 P0103` (fragmented distribution) |
| `AP-K-0018` | Jinshi’s disguised street-inn visit was confidential business, not hiring a serving-girl prostitute (`飯盛り娘`). | Jinshi, Gaoshun, Reader (contact still undisclosed) | Maomao (holds false brothel-inn belief `S25 P0165`–`P0167`) | `S25 P0161`–`P0167` vs. `S26 P0093`–`P0095` (documented Maomao error) |
| `AP-K-0019` | Lakan is Maomao’s biological father and syphilitic Fengxian is her biological mother (and Lakan’s actual buyout bride). | Maomao, Lakan (learns Fengxian lives Ch. 20), Luomen, Verdigris seniors, Reader; Jinshi & Gaoshun (paternity only, NOT bride `S49 P0074`–`P0081`) | Jinshi (unaware who Lakan bought out), capital public | `S27 P0089`, `S48 P0169`–`P0189`, `S48 P0244`–`P0250`, `S49 P0074`–`P0081` |
| `AP-K-0020` | Exact perceptual modality of Lakan’s facial-recognition impairment: he identifies Luomen unmistakably as the singular `竜王駒` (“Dragon King shogi piece”), whereas only Fengxian and Maomao appear as human faces. | Lakan, Reader | Maomao (truthfully reports Lakan can clearly tell *who* `誰なのかしっかりわかる` she and Luomen are at `S48 P0263`, while unaware of the `竜王駒` vs. human-face modality), Jinshi, Gaoshun | `S45 P0023`–`P0031`, `S46 P0017`, `S48 P0100`–`P0101` vs. `S48 P0256`–`P0263` |
| `AP-K-0021` | Meimei deliberately opened the courtyard window so Lakan heard Fengxian (rather than Lakan reading the letter inside the rose box, `薔薇を入れた箱に入った文`, authorship unstated). | Meimei, Madam, Lakan, Reader | Maomao (`S48 P0280`, learns only *who* from Meimei’s letter `S49 P0004`), Jinshi | `S48 P0150`–`P0189` vs. `S48 P0092`, `P0280`, `S49 P0004` |
| `AP-K-0022` | Suirei faked death via `曼荼羅華`+`河豚毒` (“Korean morning glory” + “blowfish poison”) and walked out via non-contracted coffin impostors; backers unknown. | Suirei & faction (full); Maomao, Jinshi, Gaoshun, outer-court physician, Reader (escape only) | Court public, possibly Lihaku (`秘密裡に終わらせた` “closed secretly”, `S36 P0004`) | `S35 P0132`–`P0191`, `S36 P0004`–`P0006` (suppressed security breach) |
| `AP-K-0023` | Gyokuyou’s confirmed second pregnancy under Jade Pavilion gag order (`箝口令`). | Emperor, Gyokuyou, Hongniang, Jade Trio, Maomao, Jinshi, Gaoshun, Reader | Lihua, Lishu, Loulan, Shishou, outer court | `S36 P0108`, `S37 P0009`, `S42 P0007`–`P0009`, `S44 P0001` |
| `AP-K-0024` | Internal stem-dyeing mechanism of V02’s multicolored roses & Lakan’s youthful origin of the palace blue-rose rumor. | V02 trick: Maomao, Emperor (`S44 P0060`), Jinshi, Gaoshun, Xiaolan, Reader; Youth origin: Lakan, Luomen, Reader | Outer-court nobles, Shishou, Loulan; Maomao guesses generic `暇人` (“idle person”, `S44 P0062`) | `S44 P0047`–`P0065`, `S46 P0014`, `S48 P0092` |
| `AP-K-0025` | Jinshi’s 20,000-silver buyout integrity test of Lihaku following Ch. 17’s physique-check misunderstanding. | Jinshi, Gaoshun, Lihaku, Reader | Maomao (`S41 P0358`), Pairin, Lakan | `S41 P0140`–`P0318`, `P0358` |
| `AP-K-0026` | Specific adult curriculum of `後宮教室` (“Rear Palace classroom”) & spare illustrated books gifted to Emperor and Lihua. | Maomao, Four High Consorts & four attendants, Emperor, Jinshi (partial via eavesdropping `S17 P0097`), Reader (implied) | Lower consorts, court officials | `S17 P0071`–`P0116`, `S37 P0012`–`P0028`, `S44 P0011`–`P0015` |

### Depicted causal models (`AP-M-0011`–`0021`, strictly text-bounded)

| Model ID | Domain | Depicted V02 mechanism (strictly bounded to V02 Japanese prose) | Key locators & limits |
|---|---|---|---|
| `AP-M-0011` | Airborne flour ignition | Flammable fine powders (`小麦粉` “wheat flour”, `蕎麦粉` “buckwheat flour”) floating in air (`空中に舞うと`) ignite explosively from fire/sparks (`火種`, smoking `煙管`). | `S14`–`S16` *(skipped air-dispersal step in box test)* |
| `AP-M-0012` | Seaweed detoxification | Unnamed edible `海藻` (“seaweed”) causes blowfish-like coma, cyanosis, and convulsions ~30 min post-meal unless detoxified by soaking in slaked lime (`石灰に漬ける`). | `S18 P0067`–`P0222` *(experimental proof aborted by double forced vomiting)* |
| `AP-M-0013` | Solar focus & low-melting `焊` solder | Water-filled glass bowl focuses sunlight (`一点へと集まっていく`, blindness hazard) to melt a secret low-melting solder (`焊《はんだ》` of `鉛` “lead” + `錫` “tin” + unnamed `青みがかった結晶` “bluish crystal”), which also melts near a ritual brazier (`釜`). | `S21 P0126`–`P0175`, `S35 P0048`–`P0068` *(skipped solar elevation, soft-metal torque, melt timing)* |
| `AP-M-0014` | Multi-sensory disguise craft | Replacing luxury incense with worn odor-retaining commoner clothes, oil-dulling hair, binding belly padding, clay/charcoal pigments, cheek cotton, and spicy throat/lip swelling (`数種の刺激物`) disguises sight, scent, build, and voice. | `S22 P0026`–`S24 P0030` |
| `AP-M-0015` | Venereal latency & surgical delivery | `梅毒` (“syphilis”) hides in a curable `潜伏期間` (“latent period”, treatable early with Luomen’s non-mercury/non-arsenic powder) before causing rashes, tumors, nasal loss, and memory disintegration; abdominal incision (`腹を切って赤子を取り出した`) saves young mother and preserves uterus (`子宮は無事`). | `S26 P0028`–`P0041`, `S36 P0085`–`P0088` |
| `AP-M-0016` | Stochastic trap stacking | Layering multiple uncertain, accident-disguised disruptions (`いくつか罠を仕掛けていて`) raises aggregate success with deniability (`偶然がいくつも重なればそれは必然になる`). | `S31 P0078`–`P0119`, `S35 P0032`–`P0074` *(Kounen & metalworker links unproven)* |
| `AP-M-0017` | Mutually offsetting fake-death drug | Calibrated compounding of `曼荼羅華` (`別名朝鮮朝顔`, toxic/anesthetic) + `河豚毒` (“blowfish poison”) + unnamed toxins makes poisons cancel each other (`毒が毒を相殺し`), halting detectable pulse/heartbeat before revival. | `S30 P0134`–`P0144`, `S35 P0115`–`P0174` *(exact recipe unattested)* |
| `AP-M-0018` | Daily male-potency suppression | Daily intake of foreign-imported tuber powder (`異国より取り寄せた芋の粉`) plus select foods suppresses male function (`男でなくす薬`), risking permanent impotence (`不能`). | `S30 P0065`, `S36 P0023`–`P0046` *(plant unnamed)* |
| `AP-M-0019` | Saliva paste-viscosity breakdown | Human or cattle saliva (`唾液`/`よだれ`) destroys viscosity (`とろみ`) in starch pastes (`葛湯` “kudzu drink” and wheat-flour papermaking `糊` “paste”), yielding fuzzy, fragile paper. | `S40 P0081`–`P0126` *(village fix unconfirmed on-page)* |
| `AP-M-0020` | Forced off-season budding & stem dyeing | Steam-heated greenhouse + hot-stone night warming forces off-season rose buds (`狂い咲き` “out-of-season blooming”); cut white-rose stems draw dyed water upward (`茎から水ごと色素が吸い上げられ`) to tint petals while darkening leaves; crushed `片喰` (“wood sorrel” / `ねこあし`) intensifies `鳳仙花` (“garden balsam”) red nail dye. | `S44 P0016`–`P0058`, `S48 P0017`–`P0018` *(buds never reached full bloom `S42 P0112`)* |
| `AP-M-0021` | Accelerated alcohol uptake, cycle conception, & perceptual/regrowth claims | Strong distilled spirits + absorption-accelerating salt and sugar (`吸収をよくする塩と砂糖`) rapidly floor a severe alcohol lightweight (`下戸`) under a 1-in-10 poison bluff; menstrual-cycle tracking enables intentional courtesan pregnancy; unintegrated facial features yield `碁石`/`将棋の駒` perception; severed fingertips partially regrow (`指の先って切っても、伸びてくる`). | `S45 P0098`–`P0173`, `S46 P0008`–`P0026`, `S48 P0230`–`P0296` |

### Institutional rule updates (`AP-I-001`–`012`) & new V02 rules (`AP-I-013`–`021`)

- **V02 Updates to `AP-I-001`–`012` (`REVEALED_NOT_NEW` vs. `GENUINE_CHANGE`, full detail in [V02 §7.1](readings/AP_JP_V02_READING.md)):** `AP-I-001` (`REVEALED_NOT_NEW`: Jinshi/Gaoshun daily `男でなくす薬` workaround `S36`); `AP-I-002` (`REVEALED_NOT_NEW`: `女官狩り` “maid hunts” & village sales `S14 P0070`, `S40 P0038`–`P0043`); `AP-I-003` (`GENUINE_CHANGE` + `REVEALED_NOT_NEW`: Loulan 10-day rotation & Gyokuyou pregnancy `S36`, `S42`); `AP-I-004` (`REVEALED_NOT_NEW`: skilled Outer Court `医局` contrast & `女帝` castration of Luomen `S25`, `S30`); `AP-I-005`–`009` & `012` (`CONFIRMED`/`EXTENDED`/`GENUINE_CHANGE`: Outer Court leave vs. Rear Palace egress; Suiren cleaning & male-only tasting limit `S36 P0024`; later Spring Garden Party in peony season `S42 P0101`; cremation/hush-up/pay-cut/clemency; Shishou & Lakan factional checks on the sovereign `S42 P0135`, `P0152`); `AP-I-010`–`011` (`REVEALED_NOT_NEW`: Jinshi’s royal `中祀` & wager; buyout formulas, scarcity pricing `売り惜しみ`, motherhood ban, `ゆびきり`, & `飯盛り娘` inns).

| Rule ID | Institution / practice | Stated rule & locator | Observed procedure, workaround & enforcement asymmetry |
|---|---|---|---|
| `AP-I-013` | Slavery abolition & Outer Court female labor stratification (`官女` vs. `下女`) | Slavery abolished (`官奴婢` `S13 P0033` vs. `奴婢` `S14 P0071`); exam-certified `官女` serve as clerks while menial work relies on private livery-wearing `下女` (`S13 P0022`–`P0035`, `S25 P0002`). | `官女` refuse cleaning and police `下女` horizontally (`S13 P0038`–`P0076`); hidden contract gap between `［傍点：猫猫の］見た書類` and Madam-signed deed (`S45 P0079`–`P0080`). |
| `AP-I-014` | Rear Palace Consort Seminar (`後宮教室`) | Restricted strictly to Four High Consorts + 1 attendant each upon written consort recommendation (`S17 P0018`–`P0073`, `P0091`). | Bars Jinshi outside; imports pleasure-quarter manuals billed to Jinshi (`S17 P0045`–`P0056`), boosting visits & serving as informal elite currency (`S36 P0093`, `S44 P0011`–`P0015`). |
| `AP-I-015` | Outer Court ministerial siloing & whistleblower suppression | Specialized jurisdictions (`礼部` rites/education/diplomacy, `刑部` penal law, `軍部` security, `医局` medicine, `書庫` public logs, `投書箱` petition box; `S32 P0005`–`P0018`, `P0088`, `S35 P0053`, `P0085`). | Siloing blocks cross-incident detection until archive cross-indexing (`S32 P0027`–`P0064`); safety whistleblowers exiled to `書庫` (`S32 P0046`–`P0052`), while `医局` tolerates an unofficial herb plot & uses `減給` (“pay cut”, `S30 P0126`, `S38 P0039`). |
| `AP-I-016` | State ritual hierarchy (`中祀`), purification (`禊`/`精進料理`), & guard exclusion | Imperial kin perform major rites (`S32 P0031`), preceded by semimonthly bathing/meatless fasts (`S30 P0005`–`P0020`); armed guards bar low-status entry & blood pollution (`S32 P0076`–`P0112`). | Guard strikes Maomao yet immediately yields to Lakan’s verbal guarantee (`私が責任を取るよ`, `S32 P0142`), then faces Lakan’s private harassment (`S36 P0017`). |
| `AP-I-017` | Military patronage, tactician talent-spotting (`適材適所`), & aristocratic impunity | Formal rank badges (`玉飾り`) and court decorum (`S41 P0091`, `P0217`, `S42 P0140`–`P0152`) coexist with factions (`派閥`, `S41 P0282`–`P0284`). | Lakan promotes overlooked talent under routine cover (`S26 P0128`, `S41 P0285`–`P0287`) while exercising open upward impunity (`S18 P0254`–`P0256`, `S42 P0142`–`P0152`). |
| `AP-I-018` | Custodial penal cremation (`火刑`/`火葬`), non-invasive inquest (`検死`), & mortuary taboo | In-custody prisoner deaths forfeit burial and undergo cremation after 24 hours post-`検死` (`S35 P0085`–`P0086`, `P0108`). | Respectful non-dissection (`切り刻むことはない`, `S35 P0140`) and social avoidance of shunned corpse handlers (`忌を司る職`, `S35 P0159`) enable Suirei’s escape, hushed up officially (`S36 P0004`). |
| `AP-I-019` | `女帝` paper-tree embargo (`伐採禁止`), `宮廷御用達` craft networks, & rural labor extraction | Former Empress Dowager banned felling fine paper trees (still restricted without stated reason, `S40 P0003`–`P0005`, `P0033`); workshops rely on `宮廷御用達` (“Imperial Purveyor”) status (`S21 P0011`, `S40 P0064`). | Depressed paper adoption below 50% (keeping `木簡` “wooden slips” common, `S40 P0002`–`P0007`), ruined exporting villages, and drove rural families to sell daughters and higher-priced castrated sons into palace service (`S40 P0037`–`P0043`). |
| `AP-I-020` | Clan primogeniture (`長子`/`家督`), merged father-commander authority, & state-selected overseas study (`西方留学`) | Eldest sons hold primacy (`S18 P0227`); noble fathers may double as military superiors (`S48 P0050`); overseas study requires state selection (`S25 P0124`). | Father exiles Lakan on a 3-year `遊説` (“distant tour”, `S48 P0048`–`P0054`) until Lakan seizes headship (`S48 P0113`); state-selected study does not shield Luomen from forced castration (`S25 P0137`). |
| `AP-I-021` | Non-physician compounding ban & private venereal-disease containment (`梅毒`) | Non-physicians carrying pharmacy tools risk poisoning suspicion (`S12 P0051`); no public-health authority exists, and brothel survival requires taking clients (`S26 P0039`). | Delays `梅毒` disclosure during `潜伏期間` (`S26 P0036`–`P0038`); sheltering Fengxian in an annex is assessed as unusual private leniency (`かなり寛容`, `S26 P0041`–`P0043`). |

### Serial continuity & causal disputes (`AP-SD-0001` refined + `AP-SD-0005`–`0009`)

| Serial Dispute ID | Linked claim dispute | Boundary & conflicting routes (`AP-JP-V02`) | Status & needed evidence |
|---|---|---|---|
| `AP-SD-0001` *(refined)* | `AP-D-0001`, `AP-D-0009` | `S36 P0019`, `P0037`, `P0058`–`P0059` resolve Jinshi’s persona vs. true age (`24` vs. `19`) and reconcile `十六年来の世話役` (`V01 S40 P0198`) via `乳離れして間もなく` (“shortly after weaning”), yet sharpen a ~1–2 year cross-volume conflict with `AP-T-0001` (`V01 S54 P0066` 16-year chronicle date). | `REFINED_AND_SHARPENED` (`OPEN`); requires explicit birth-year reconciliation in `V03`+. |
| `AP-SD-0005` | `AP-D-0007` | Unproven operational links connecting Suirei’s faction to V01 Kounen’s death (`S31 P0039`, `S35 P0034`) and the Ch. 5 metalworker’s lead death (`S35 P0042`–`P0043`), plus unidentified mastermind, adoptive father (`S36 P0005`), tavern tipster (`S18 P0229`), and fake morgue team (`S36 P0004`). | `OPEN`; requires conspirator testimony in `V03`+. |
| `AP-SD-0006` | `AP-D-0009` | Luomen’s banishment-to-Verdigris chronology: exiled right after Maomao’s conception (`S48 P0046`), deduced to have opened Lakan’s bloody fingertip letter inside Lakan’s dusty mansion room (`S48 P0102`–`P0103`), yet arriving at Verdigris House during Fengxian’s latent `梅毒` period (`S26 P0036`). | `OPEN`; unshown timeline steps in V02. |
| `AP-SD-0007` | `AP-D-0008` | Skipped technical steps across V02 demonstrations: Ch. 2 unshaken flour box (`S14 P0108`–`P0123`), Ch. 5 solar angle & soft-metal key torque (`S21 P0126`–`P0160`), Ch. 12–13 brazier-melt timing (`S35 P0050`–`P0068`), and Ch. 16 unverified cattle-saliva paper fix (`S40 P0122`–`P0126`). | `OPEN`; bounded narrative-mechanics limits. |
| `AP-SD-0008` | `AP-D-0010` | Two-stage slavery-abolition tension (`S13 P0033` `官奴婢` abolished since Former Emperor vs. `S14 P0071` `奴婢` abolished upon Current Emperor’s accession), plus Jinshi’s street-inn contact (`S26 P0094`), Madam-signed contract terms (`S45 P0078`–`P0080`), timber-ban rationale (`S40 P0003`–`P0005`), and two unsolved Lingli-pregnancy poisonings (`S36 P0111`). | `OPEN`; monitor in `V03`+. |
| `AP-SD-0009` | `AP-D-0011` | Rival conception-agency accounts (`S20 P0028`–`P0029`, `S48 P0030`–`P0044`, `P0230`–`P0238`) and the unseen letter inside the rose box (`薔薇を入れた箱に入った文`, authorship unstated, `S48 P0280` vs. `S48 P0092`, `P0151`). | `OPEN`; unstated in V02. |

## Update history

| History ID | Date | Operation | Result |
|---|---|---|---|
| AP-SL-H001 | 2026-11-07 | Initialized distinct temporal, knowledge, causal and institution schemas | Administrative obligations retained; zero narrative state rows |
| AP-SL-H002 | 2026-12-26 | `AP-TX-0001` (`AP-JP-V01` / `AP-WV-0001`): Closed `AP-SA-001`, closed `AP-SA-002` for V01, populated `AP-T-0001`–`0012`, `AP-K-0001`–`0012`, `AP-M-0001`–`0010`, `AP-I-001`–`012`, and `AP-SD-0001`–`0004` | Established initial V01 serial, causal, knowledge, and institutional baseline (`1/16` admitted) |
| AP-SL-H003 | 2026-12-26 | `AP-TX-0002` (`AP-JP-V02` / `AP-WV-0002`): Closed `AP-SA-002` for V02, added `AP-T-0013`–`0026`, `AP-K-0013`–`0026`, `AP-M-0011`–`0021`, updated `AP-I-001`–`012`, added `AP-I-013`–`021`, refined `AP-SD-0001`, added `AP-SD-0005`–`0009` | Extended serial, causal, knowledge, and institutional ledgers through V02 (`2/16` admitted) |
