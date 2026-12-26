---
title: "Chainsaw Man — Evidence, Claim and Counterreading Ledger"
artifact_id: CM_CLAIM_LEDGER
artifact_type: evidence_claim_counterreading_ledger
version: "1.2"
status: canonical
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
authority_generation: CM-INITIAL
authority_scope: "Retrieval-tested evidence routes, claims, open disputes, and quarantined exit forecasts through CM-JP-V01"
source_boundary: "Japanese main manga V01 admitted and closed (CM-JP-V01 / CM-WV-0001); V02–V24 unadmitted"
created: 2026-11-07
last_updated: 2026-12-26
---

# Evidence, claim and counterreading ledger

## Responsibility and schemas

This ledger preserves recoverable evidence, serious competing interpretations and claim history. At INITIAL (2026-11-07) it held no literary claim, primary quotation or forecast; the volume sections below hold the current records.

| Record / key | Required fields |
|---|---|
| Evidence `CM-E-nnnn` | Witness/version/digest route; chapter/image occurrence/panel/balloon; spine/member/map version; inspection lane/channel; observation or short quote/paraphrase and status; frontier; retrieval result; full argument; limits |
| Claim `CM-C-nnnn.vN` | Proposition; warrant class; exact source/knowledge/state boundary; confidence/reason; support; counterevidence; strongest rival; falsifier/discriminator; full prose/current authority; dependencies |
| Revision `CM-R-nnnn` | Prior/new formulation/version/boundary; transition; decisive evidence and reasoning; rival disposition; affected state/form/study/model; propagation status; reviewer/date |
| Dispute `CM-D-nnnn` | Incompatible claims/routes; source and knowledge position; possible causes; live alternatives; needed evidence; retained resolution history |
| Forecast `CM-FC-nnnn` | Prediction/rival; known boundary and exposure; exact pre-source freeze; target test evidence; later outcome; independent evaluator; opportunities/confounds |

Warrant classes: OBSERVATION, SELF_REPORT, NARRATOR_PRESENTATION, INFERENCE, HYPOTHESIS, CONTRADICTION, EXTERNAL_REFERENCE, EVALUATION, UNRESOLVED. Confidence high/moderate/low/unresolved needs a reason. Revision vocabulary: PRESERVE, STRENGTHEN, REVISE, DOWNGRADE, REJECT, OPEN.

Dispute causes distinguish witness/page mapping, chronology/disclosure, knowledge asymmetry, report reliability, role/audience, state/context, rendering, interpretation, missing evidence and possible textual inconsistency. Multiple explanations may remain open.

## Update and preservation

Full readings/studies own developed causal, relational, linguistic and visual arguments. This register routes them; it cannot replace them with thesis labels. Create and retrieve evidence before promoting central claims. A missing locator stays unresolved.

Append claim versions without deleting former formulations or full counterarguments. A later interpretation records why it changes the earlier one and whether the earlier prospective account remains valid at its boundary. Propagate to all named dependencies. Frozen prose and predictions are immutable under the project freeze rules.

A locator correction retains old/new mappings and checks equivalence; changed evidence is a substantive revision. Independent review of major dispute closure must examine primary routes rather than the winning claim's summary.

Forecasts freeze before source exposure. Exposed tests are RETROSPECTIVE_CONSISTENCY_TEST. Synthetic outputs remain separate derived objects, never source quotations or independent evidence.

| Administrative ID | Boundary condition | State | Closure requirement |
|---|---|---|---|
| CM-EA-001 | No admitted evidence/claims or tested locators | **POPULATED_THROUGH_V01** (`CM-E-0001`–`0012`, `CM-C-0001.v1`–`0010.v1`, `100%` spot-checked) | Continues sequentially across `V02`–`V24` |
| CM-EA-002 | Prospective versus retrospective state not yet populated | **ACTIVE_AT_V01** (`4` intra-volume freezes preserved) | Preserve boundary-specific revisions from `V02` onward |
| CM-EA-003 | No predictions/holdouts/evaluation | **ACTIVE_AT_V01** (`CM-FC-0001`–`0004`, labeled `CONTAMINATED_PROSPECTIVE_QUARANTINED`) | Adjudicate honestly at `V02`+ frontiers without claiming epistemic blindness |

| History ID | Date | Operation | Result |
|---|---|---|---|
| CM-EH-001 | 2026-11-07 | Initialized evidence, counterreading, dispute and revision schemas | Administrative baseline only |
| CM-EH-002 | 2026-12-26 | Integrated `CM-JP-V01` (`CM-WV-0001`) accepted reading ([V01 reading](readings/CM_JP_V01_READING.md)) | Added `CM-E-0001`–`0012`, `CM-C-0001.v1`–`0010.v1`, `CM-D-0001`–`0003`, `CM-FC-0001`–`0004` |
| CM-EH-003 | 2026-12-26 | Revised claims on committed evidence, without page reinspection | Added `CM-R-0001`–`0003`, `CM-C-0004.v2` and `CM-C-0009.v2`; `.v1` wording retained |

## Volume 01 (`CM-JP-V01` / `CM-WV-0001`) Evidence, Claims, Disputes & Forecasts

### Retrieval-Tested Evidence Routes (`CM-E-0001`–`CM-E-0012`)

| Evidence ID | Witness & Locators (`v1.0` Map) | Lane & Verification | Core Anchored Evidence |
|---|---|---|---|
| `CM-E-0001` | `CM-WV-0001` / Ch.1 / `i0005`, `i0009`–`i0010` | `STILL_IMAGE` + `2x` crop (`RETRIEVED_VERIFIED`) | Passbook `-38.040120` vs. spoken `3804万円`; organ sales; black-market payout deductions `400k → 170k → 70k → 1,800` yen. |
| `CM-E-0002` | `CM-WV-0001` / Ch.1 / `i0012` | `STILL_IMAGE` + `2x` crop (`RETRIEVED_VERIFIED`) | Cigarette mime (`ゴクン`) vs. unobserved spit (`ベっ`, `panel 6`) proving tactical compliance under lethal coercion. |
| `CM-E-0003` | `CM-WV-0001` / Ch.1 / `i0015`–`i0019` | `STILL_IMAGE` + `2x` crop (`RETRIEVED_VERIFIED`) | Father's reported hanging (`首吊り`, silent hanging-rope flash `i0017 / panel 6`) and initial Denji–Pochita blood `契約`. |
| `CM-E-0004` | `CM-WV-0001` / Ch.1 / `i0032`–`i0041` | `STILL_IMAGE` + `2x` crop (`RETRIEVED_VERIFIED`) | Pochita heart-fusion dream-contract (`私` pronoun, `i0039`–`i0040`), regenerated right eye (`i0040`), and chest starter cord (`i0041`). |
| `CM-E-0005` | `CM-WV-0001` / Ch.1–2 / `i0055`–`i0059`, `i0066`–`i0067`, `i0080`–`i0085` | `STILL_IMAGE` + `2x` crop (`RETRIEVED_VERIFIED`) | Unnamed recruitment (`飼われる`), `公安(ウチ)` euthanasia threat (`i0067`), olfactory verification of Pochita (`i0081`), unnamed condition (`i0080`), and `マキマ` name reveal (`i0084`). *Revised by `CM-R-0002`: the smell is Makima's report that Pochita is alive, not a verification.* |
| `CM-E-0006` | `CM-WV-0001` / Ch.2 / `i0072`–`i0079` | `STILL_IMAGE` + `2x` crop (`RETRIEVED_VERIFIED`) | Muscle Devil empathy dilemma (`i0072`), teeth-pulled cord (`i0076`), rescued child wrapped in coat (`i0078`), and self-cutting anemia (`i0079`). |
| `CM-E-0007` | `CM-WV-0001` / Ch.3 / `i0094`–`i0109` | `STILL_IMAGE` + `2x` crop (`RETRIEVED_VERIFIED`) | Alley beating, cigarette-extinguishing spit (`i0097`), groin kicks (`i0098`–`i0099`), `命の恩人` (`i0108`), `悪魔として処分されます` (`i0106`), and `マキマさんって悪い人なの？` (`i0107`). |
| `CM-E-0008` | `CM-WV-0001` / Ch.4 / `i0112`–`i0126` | `STILL_IMAGE` + `2x` crop (`RETRIEVED_VERIFIED`) | Domestic abundance, Higashi-Nerima `魔人` definition (`i0113 / panel 6`, `i0115`), Aki's murdered family (`i0119`), `D.E.P` magazine salvage (`i0121`), hedonic flatness (`i0123`), and breast goal (`i0126`). |
| `CM-E-0009` | `CM-WV-0001` / Ch.5 / `i0128`–`i0149` | `STILL_IMAGE` + `2x` crop (`RETRIEVED_VERIFIED`) | Power's debut, `公安対魔特異4課` (`4` unglossed, `i0133`), Nerima `業務妨害` breach (`i0138`–`i0141`), Makima's `静かにできる？` freeze (`i0144`), and Nyāko-for-breasts bargain (`i0147`). |
| `CM-E-0010` | `CM-WV-0001` / Ch.6 / `i0151`–`i0158` | `STILL_IMAGE` + `2x` crop (`RETRIEVED_VERIFIED`) | `17:00` pass (`i0151`), boardroom Cold War/Soviet briefing & canine mandate (`i0154`–`i0155`), fear-name devil law (`i0156`–`i0157`), and Aki's `だらだら生きたいだけ` distortion (`i0158`). |
| `CM-E-0011` | `CM-WV-0001` / Ch.6–7 / `i0160`–`i0181` | `STILL_IMAGE` + `2x` crop (`RETRIEVED_VERIFIED`) | Power's `設定` slip (`i0160`), downcast doorway pause (`i0163 / panel 3`), Bat Devil healing & blood disgust (`i0166`–`i0167`), broken `約束` (`i0172`–`i0174`), feral flashback (`i0175`–`i0178`), and grief empathy (`i0179`–`i0180`). |
| `CM-E-0012` | `CM-WV-0001` / Ch.7 / `i0184`–`i0189` | `STILL_IMAGE` + `2x` crop (`RETRIEVED_VERIFIED`) | Denji drinking Bat Devil blood aloud for boobs (`i0184`), airy white-gutter Pochita memory & silent empathy (`i0186`), `イイイイ` fist eruption (`i0187`), and borderless aerial climax (`i0188`–`i0189`). |

### Claims Ledger (`CM-C-0001.v1`–`CM-C-0010.v1`)

| Claim ID | Warrant / Confidence | Boundary | Proposition, Support, Counterevidence & Rival | Full Argument |
|---|---|---|---|---|
| `CM-C-0001.v1` | `INFERENCE` / `HIGH` | `V01` | Denji's outward docility is tactical survivalism calibrated to extreme deprivation (`CM-E-0001`, `CM-E-0002`, `CM-E-0007`, `CM-E-0011`). *Rival:* conditioned compliance upgraded by better sensory bribes. | [V01 reading §3, §12](readings/CM_JP_V01_READING.md) |
| `CM-C-0002.v1` | `INFERENCE` / `HIGH` | `V01` | Beneath crude material/sexual appetites, Denji shows unrewarded Pochita-anchored empathy (`CM-E-0006`, `CM-E-0007`, `CM-E-0008`, `CM-E-0012`). *Rival:* empathy surfaces only alongside self-interest (`CM-D-0002`). | [V01 reading §4, §12](readings/CM_JP_V01_READING.md) |
| `CM-C-0003.v1` | `INFERENCE` / `HIGH` | `V01` | Reaching scarcity-forged security triggers hedonic flatness (`i0123`), making Denji's breast goal a structural substitute for conviction (`CM-E-0008`). *Rival:* ordinary adolescent fixation without existential crisis. | [V01 reading §4, §12](readings/CM_JP_V01_READING.md) |
| `CM-C-0004.v1` | `OBSERVATION` / `HIGH` | `V01` | Denji is neither ordinary human nor Fiend (`魔人`): unnamed dual-scent state (`i0080`–`i0081`), self-bleeding anemia (`i0079`), devil-blood combat recovery (`i0184`), foul-tasting yet healing blood (`i0166`–`i0167`). *Revised:* `CM-C-0004.v2`. | [V01 reading §5, §8](readings/CM_JP_V01_READING.md) |
| `CM-C-0005.v1` | `INFERENCE` / `HIGH` | `V01` | Makima manages Denji via calibrated threat/reward oscillation (`CM-E-0005`, `CM-E-0007`) while answering to state superiors enforcing canine-instrument doctrine (`CM-E-0010`). *Rival:* pragmatic institutional realism (`CM-D-0001`). | [V01 reading §7, §11](readings/CM_JP_V01_READING.md) |
| `CM-C-0006.v1` | `OBSERVATION` / `HIGH` | `V01` | Zero Makima interiority appears across `179` main-narrative chapter occurrences (`178` story pages), leaving her motives, ontology, and combat capacities undetermined at `V01` exit. | [V01 reading §5, §6](readings/CM_JP_V01_READING.md) |
| `CM-C-0007.v1` | `INFERENCE` / `HIGH` | `V01` | Hayakawa Aki merges genuine bereavement trauma (`i0096`, `i0119`) and jealous/indebted devotion to Makima (`i0102`, `i0108`) with domestic restraint (`i0112`–`i0113`), civic police solidarity (`i0119`), and candid dissent (`i0156`, `i0158`). | [V01 reading §5, §7](readings/CM_JP_V01_READING.md) |
| `CM-C-0008.v1` | `INFERENCE` / `HIGH` | `V01` | Power's Ch. 5–6 deception stems from Bat Devil hostage coercion over Nyāko (`CM-E-0011`); her wilderness flashback proves authentic archaic solitude speech and genuine predator-to-companion transformation (`i0175`–`i0180`). | [V01 reading §4, §9](readings/CM_JP_V01_READING.md) |
| `CM-C-0009.v1` | `OBSERVATION` / `HIGH` | `V01` | Volume 1 establishes four core mechanics: fear-name power scaling (`i0157`), blood healing (`i0018`, `i0167`), Fiend corpse-possession morphology (`i0115`), and formal `契約` vs. unenforceable `約束` (`i0172`). *Revised:* `CM-C-0009.v2`. | [V01 reading §8](readings/CM_JP_V01_READING.md) |
| `CM-C-0010.v1` | `OBSERVATION` / `HIGH` | `V01` | `公安対魔特異4課` (numeral `4` unglossed) operates as a police-resented probationary experiment inside a jurisdictionally regulated hunter market (`業務妨害`, `i0141`) and Cold War geopolitical frame (`ソ連`, `i0154`). | [V01 reading §8](readings/CM_JP_V01_READING.md) |

### Open Disputes (`CM-D-0001`–`CM-D-0003`) & Frozen Exit Forecasts (`CM-FC-0001`–`CM-FC-0004`)

| ID | Type | Boundary / Tag | Summary & Resolution Criteria |
|---|---|---|---|
| `CM-D-0001` | Dispute (`OPEN`) | `V01` (`missing evidence`) | Makima's warmth toward Denji: pure instrumental conditioning vs. non-zero possessive pet-fondness (`i0057`, `i0067`, `i0155`, `i0158`). |
| `CM-D-0002` | Dispute (`OPEN`) | `V01` (`interpretation`) | Denji's Ch. 7 rescue launch: dual-layered empathy (`i0186`) vs. appetite-first pursuit (`i0184`). |
| `CM-D-0003` | Dispute (`OPEN`) | `V01` (`missing evidence`) | Referent of Makima's 「期待に応えられそうなのが一匹」 (“one capable of meeting expectations”, `i0155`): Aki, Power, or unseen Division 4 member. |
| `CM-FC-0001` | Forecast (`OPEN`) | `CM-FREEZE-V01-EXIT` (`CONTAMINATED_PROSPECTIVE_QUARANTINED`) | Chainsaw-Denji defeats Bat Devil and extracts caged Nyāko & Power alive, shifting their dynamic toward uneasy camaraderie and testing Power's bargain (`i0147`). |
| `CM-FC-0002` | Forecast (`OPEN`) | `CM-FREEZE-V01-EXIT` (`CONTAMINATED_PROSPECTIVE_QUARANTINED`) | Mid-combat devil-blood drinking recurs against anemia (`i0079`, `i0184`), while exceeding Power's `17:00` pass draws direct Makima/Public Safety scrutiny (`i0106`, `i0151`, `i0157`). |
| `CM-FC-0003` | Forecast (`OPEN`) | `CM-FREEZE-V01-EXIT` (`CONTAMINATED_PROSPECTIVE_QUARANTINED`) | Achieving transactional breast-groping with Power yields hedonic disillusionment echoing `i0123`, pushing Denji toward deeper reciprocal intimacy (`i0021`). |
| `CM-FC-0004` | Forecast (`OPEN`) | `CM-FREEZE-V01-EXIT` (`CONTAMINATED_PROSPECTIVE_QUARANTINED`) | The unspecified U.S. incident (`米国の件`), rumored Soviet devil weaponization (`ソ連`), and boardroom oversight over Makima escalate into major structural drivers (`i0154`–`i0155`). |

### Claim revisions (`CM-R-0001`–`CM-R-0003`, 2026-12-26)

The `.v1` rows and the V01 reading keep their wording. Use the revised versions below as current.

| Revision ID | Transition | Former wording and evidence | Revised wording, rival and what stays open | Affected records |
|---|---|---|---|---|
| `CM-R-0001` | DOWNGRADE | V01 reading §8 says the Bat Devil could renege without penalty because the deal was a 「約束」 (“promise”) and not a 「契約」 (“contract”). §8 also says V01 does not specify what happens when a contract is broken. | V01 shows the two words in different deals, one broken 「約束」 (“promise”) (`i0172`–`i0174`), and no penalty for it on the page. That contracts bind and promises do not is a HYPOTHESIS. *Rival:* the Bat Devil acts in bad faith and the choice of word has no effect. OPEN until a contract is broken on the page or a rule is stated. | `CM-C-0009`, `CM-I-0003`, `CM-A-0006`, `CM-REL-0016`; V01 reading §4, §7.8, §8, §12.1 |
| `CM-R-0002` | REVISE | `CM-K-0001` gives Denji and Makima the same confirmed knowledge of the heart merger, and treats `i0055` and `i0081` as one report of a dual scent. | Pochita tells Denji of the heart exchange (`i0039`–`i0040`), and Denji still believes him dead until `i0081`. Makima says that Denji's friend is alive inside him (`i0081`). That she knows the heart itself was replaced is not shown. Her two smell reports differ. At `i0055` the smell is neither human nor devil. At `i0081` both scents are reported. Each is Makima's report, and neither is an observation. OPEN: recheck the Japanese on both pages for the exact claim and her certainty. | `CM-S-0002`, `CM-K-0001`, `CM-E-0005`, `CM-C-0004`; V01 reading §5.2, §8 |
| `CM-R-0003` | DOWNGRADE | `CM-I-0002`, `CM-K-0008` and V01 reading §8 say that Denji's and Power's blood tastes foul to devils. | Only the Bat Devil is shown finding their blood foul (`i0166`, `i0181`). Whether other devils would is a HYPOTHESIS. OPEN until another devil tastes it. | `CM-I-0002`, `CM-K-0008`, `CM-C-0004`; V01 reading §8 |

| Claim ID | Warrant / Confidence | Boundary | Current proposition |
|---|---|---|---|
| `CM-C-0004.v2` | `OBSERVATION` / `HIGH`, except the scent, which is Makima's report | `V01` | Denji is neither an ordinary human nor a Fiend (`魔人`). His state has no name (`i0080`). Makima reports both scents at `i0081`, after reporting neither at `i0055`. His blades cause anemia (`i0079`), devil blood restores him in combat (`i0184`), and his blood tastes foul to the Bat Devil yet heals it (`i0166`–`i0167`). |
| `CM-C-0009.v2` | `OBSERVATION` / `HIGH` for blood healing; reported rules for the rest; `HYPOTHESIS` / `UNRESOLVED` for the contract difference | `V01` | V01 shows devils healing by drinking blood (`i0018`, `i0167`). Makima states that a devil's power grows with fear of its name (`i0157`), and Aki defines Fiends as devils in human corpses with distinctive heads (`i0115`). V01 uses `契約` and `約束` for different deals. Whether the difference affects enforcement is open (`CM-R-0001`). |
