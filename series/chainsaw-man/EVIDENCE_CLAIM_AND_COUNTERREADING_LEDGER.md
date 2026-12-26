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
authority_scope: "Retrieval-tested evidence routes, versioned claims, revisions, open disputes, and quarantined exit forecasts through CM-JP-V02"
source_boundary: "Japanese main manga V01–V02 admitted and closed (CM-JP-V01 / CM-WV-0001 and CM-JP-V02 / CM-WV-0002); V03–V24 unadmitted"
created: 2026-11-07
last_updated: 2026-12-26
---

# Evidence, claim and counterreading ledger

## Responsibility and schemas

This ledger preserves recoverable evidence, serious competing interpretations and claim history. No literary claim, primary quotation or forecast exists now.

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
| CM-EA-001 | No admitted evidence/claims or tested locators | **POPULATED_THROUGH_V02** (`CM-E-0001`–`0022`, `CM-C-0001.v1`–`0016.v1` incl. `9` `.v2` revisions, `100%` spot-checked) | Continues sequentially across `V03`–`V24` |
| CM-EA-002 | Prospective versus retrospective state not yet populated | **ACTIVE_THROUGH_V02** (`8` intra-volume freezes preserved across V01–V02; `CM-R-0001`–`0009`) | Preserve boundary-specific revisions from `V03` onward |
| CM-EA-003 | No predictions/holdouts/evaluation | **ACTIVE_THROUGH_V02** (`CM-FC-0001`–`0004` adjudicated `RETROSPECTIVE_CONSISTENCY_TEST`; `CM-FC-0005`–`0008` frozen `CONTAMINATED_PROSPECTIVE_QUARANTINED`) | Adjudicate honestly at `V03`+ frontiers without claiming epistemic blindness |

| History ID | Date | Operation | Result |
|---|---|---|---|
| CM-EH-001 | 2026-11-07 | Initialized evidence, counterreading, dispute and revision schemas | Administrative baseline only |
| CM-EH-002 | 2026-12-26 | Integrated `CM-JP-V01` (`CM-WV-0001`) accepted reading ([V01 reading](readings/CM_JP_V01_READING.md)) | Added `CM-E-0001`–`0012`, `CM-C-0001.v1`–`0010.v1`, `CM-D-0001`–`0003`, `CM-FC-0001`–`0004` |
| CM-EH-003 | 2026-12-26 | Integrated `CM-JP-V02` (`CM-WV-0002`) accepted reading ([V02 reading](readings/CM_JP_V02_READING.md)) | Added `CM-E-0013`–`0022`, revised `CM-C-0002.v2`–`0010.v2` via `CM-R-0001`–`0009`, added `CM-C-0011.v1`–`0016.v1`, updated `CM-D-0001`–`0003` + added `CM-D-0004`–`0006`, adjudicated `CM-FC-0001`–`0004` + froze `CM-FC-0005`–`0008` |

## Volume 01 (`CM-JP-V01` / `CM-WV-0001`) Evidence, Claims, Disputes & Forecasts

### Retrieval-Tested Evidence Routes (`CM-E-0001`–`CM-E-0012`)

| Evidence ID | Witness & Locators (`v1.0` Map) | Lane & Verification | Core Anchored Evidence |
|---|---|---|---|
| `CM-E-0001` | `CM-WV-0001` / Ch.1 / `i0005`, `i0009`–`i0010` | `STILL_IMAGE` + `2x` crop (`RETRIEVED_VERIFIED`) | Passbook `-38.040120` vs. spoken `3804万円`; organ sales; black-market payout deductions `400k → 170k → 70k → 1,800` yen. |
| `CM-E-0002` | `CM-WV-0001` / Ch.1 / `i0012` | `STILL_IMAGE` + `2x` crop (`RETRIEVED_VERIFIED`) | Cigarette mime (`ゴクン`) vs. unobserved spit (`ベっ`, `panel 6`) proving tactical compliance under lethal coercion. |
| `CM-E-0003` | `CM-WV-0001` / Ch.1 / `i0015`–`i0019` | `STILL_IMAGE` + `2x` crop (`RETRIEVED_VERIFIED`) | Father's reported hanging (`首吊り`, silent hanging-rope flash `i0017 / panel 6`) and initial Denji–Pochita blood `契約`. |
| `CM-E-0004` | `CM-WV-0001` / Ch.1 / `i0032`–`i0041` | `STILL_IMAGE` + `2x` crop (`RETRIEVED_VERIFIED`) | Pochita heart-fusion dream-contract (`私` pronoun, `i0039`–`i0040`), regenerated right eye (`i0040`), and chest starter cord (`i0041`). |
| `CM-E-0005` | `CM-WV-0001` / Ch.1–2 / `i0055`–`i0059`, `i0066`–`i0067`, `i0080`–`i0085` | `STILL_IMAGE` + `2x` crop (`RETRIEVED_VERIFIED`) | Unnamed recruitment (`飼われる`), `公安(ウチ)` euthanasia threat (`i0067`), olfactory verification of Pochita (`i0081`), unnamed condition (`i0080`), and `マキマ` name reveal (`i0084`). |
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
| `CM-C-0004.v1` | `OBSERVATION` / `HIGH` | `V01` | Denji is neither ordinary human nor Fiend (`魔人`): unnamed dual-scent state (`i0080`–`i0081`), self-bleeding anemia (`i0079`), devil-blood combat recovery (`i0184`), foul-tasting yet healing blood (`i0166`–`i0167`). | [V01 reading §5, §8](readings/CM_JP_V01_READING.md) |
| `CM-C-0005.v1` | `INFERENCE` / `HIGH` | `V01` | Makima manages Denji via calibrated threat/reward oscillation (`CM-E-0005`, `CM-E-0007`) while answering to state superiors enforcing canine-instrument doctrine (`CM-E-0010`). *Rival:* pragmatic institutional realism (`CM-D-0001`). | [V01 reading §7, §11](readings/CM_JP_V01_READING.md) |
| `CM-C-0006.v1` | `OBSERVATION` / `HIGH` | `V01` | Zero Makima interiority appears across `179` main-narrative chapter occurrences (`178` story pages), leaving her motives, ontology, and combat capacities undetermined at `V01` exit. | [V01 reading §5, §6](readings/CM_JP_V01_READING.md) |
| `CM-C-0007.v1` | `INFERENCE` / `HIGH` | `V01` | Hayakawa Aki merges genuine bereavement trauma (`i0096`, `i0119`) and jealous/indebted devotion to Makima (`i0102`, `i0108`) with domestic restraint (`i0112`–`i0113`), civic police solidarity (`i0119`), and candid dissent (`i0156`, `i0158`). | [V01 reading §5, §7](readings/CM_JP_V01_READING.md) |
| `CM-C-0008.v1` | `INFERENCE` / `HIGH` | `V01` | Power's Ch. 5–6 deception stems from Bat Devil hostage coercion over Nyāko (`CM-E-0011`); her wilderness flashback proves authentic archaic solitude speech and genuine predator-to-companion transformation (`i0175`–`i0180`). | [V01 reading §4, §9](readings/CM_JP_V01_READING.md) |
| `CM-C-0009.v1` | `OBSERVATION` / `HIGH` | `V01` | Volume 1 establishes four core mechanics: fear-name power scaling (`i0157`), blood healing (`i0018`, `i0167`), Fiend corpse-possession morphology (`i0115`), and formal `契約` vs. unenforceable `約束` (`i0172`). | [V01 reading §8](readings/CM_JP_V01_READING.md) |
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

## Volume 02 (`CM-JP-V02` / `CM-WV-0002`) Evidence, Revisions, Claims, Disputes & Forecasts

### Retrieval-Tested Evidence Routes (`CM-E-0013`–`CM-E-0022`)

| Evidence ID | Witness & Locators (`v1.0` Map) | Lane & Verification | Core Anchored Evidence |
|---|---|---|---|
| `CM-E-0013` | `CM-WV-0002` / Ch.8 / `i0009`–`i0016`, `i0020`–`i0025` | `STILL_IMAGE` + `2x` crop (`RETRIEVED_VERIFIED`) | Fake threat saving female clerk (`i0009`), partial arm-blade retraction (`i0014`–`i0015`), throwing male driver's sedan (`i0015`–`i0016`), and silent borderless Bat Devil cleave (`i0024`–`i0025`). |
| `CM-E-0014` | `CM-WV-0002` / Ch.9 / `i0028`–`i0044` | `STILL_IMAGE` + `2x` crop (`RETRIEVED_VERIFIED`) | Power's blood-warmth epiphany (`暖`, `i0032`), verbatim self-echo (`i0030`→`i0036`), sincere apology (`i0037`), arm severance & blood cap (`i0038`–`i0042`), and Denji refusing free escape (`i0043`–`i0044`). |
| `CM-E-0015` | `CM-WV-0002` / Ch.10 / `i0050`–`i0065` | `STILL_IMAGE` + `2x` crop (`RETRIEVED_VERIFIED`) | 「夢(ゆめ)バトル」 (“dream battle”) manifesto (`i0053`–`i0055`), locked-camera Fox Devil summoning (`i0058`–`i0062`), Leech Devil & Himeno naming (`i0062, i0064`), and Aki ordering Nyāko's vet check (`i0065`). |
| `CM-E-0016` | `CM-WV-0002` / Ch.11 / `i0067`–`i0085` | `STILL_IMAGE` + `2x` crop (`RETRIEVED_VERIFIED`) | Transfusion arm reattachment (`i0068`), Fox Devil skin contract (`i0069`), civilian witness reports (`i0071`–`i0072`), Aki's compromise & quiet smile (`i0072`–`i0075`), Makima's collar flattery (`i0079`), and trio domestic chaos (`i0080`–`i0085`). |
| `CM-E-0017` | `CM-WV-0002` / Ch.12 / `i0087`–`i0105` | `STILL_IMAGE` + `2x` crop (`RETRIEVED_VERIFIED`) | Power's pad drop & triple-grope fulfillment (`i0087`–`i0091`), Denji's hedonic void (`i0092`–`i0096`), inter-ministry/corpse-utilization paperwork (`i0094`–`i0095`), and Makima's sensory grooming (`温`, bite force, elevated chair) into Gun Devil wish bargain (`i0097`–`i0105`). |
| `CM-E-0018` | `CM-WV-0002` / Ch.13 / `i0108`–`i0119` | `STILL_IMAGE` + `2x` crop (`RETRIEVED_VERIFIED`) | Gun Devil 13-years-ago genesis, Aki's brother Taiyō & house annihilation (`i0110`–`i0115`), letterboxed 11/18 10:00 AM toll across 8 territories (`1,123,457` dead / `421.4s` vs. `~5 min` / `<1.2M`), universal devil strengthening, gun bans, and censorship (`i0116`–`i0119`). |
| `CM-E-0019` | `CM-WV-0002` / Ch.13 / `i0120`–`i0125` | `STILL_IMAGE` + `2x` crop (`RETRIEVED_VERIFIED`) | 「大丈V(だいじょうブィ)でしょう！」 (“It'll be A-O-V!”) (`i0120`), Gun Devil flesh empowerment & homing (`i0121`–`i0122`), Himeno's 「食(た)べたのか 食(た)べさせたのか」 (“Did it eat it, or was it *fed* it?”) (`i0123`), and 6-member Morino Hotel dispatch (`i0124`–`i0125`). |
| `CM-E-0020` | `CM-WV-0002` / Ch.14 / `i0128`–`i0145` | `STILL_IMAGE` + `2x` crop (`RETRIEVED_VERIFIED`) | `GUM` honorifics & Aki's public harshness before Arai (`i0128`–`i0129`), Denji's kiss-vow collapse to tongue offer (`i0132`–`i0135`), Arai/Kobeni naming & 1-year attrition (`i0139`–`i0140`), and Himeno's five-dead-buddies graveyard flashback (`i0141`–`i0143`). |
| `CM-E-0021` | `CM-WV-0002` / Ch.15 / `i0148`–`i0167` | `STILL_IMAGE` + `2x` crop (`RETRIEVED_VERIFIED`) | Ghost Devil eye contract & choke deterrence (`i0149`–`i0153`), closed 8F RTL cutaway loop (`i0154`–`i0161`), devil-death termination rule (`i0162`), Kobeni's sex-work vs. hunter coercion (`i0163`), fear-feeding warning (`i0164`), `8:18` stopped clocks (`i0165`), and Denji sleeping (`i0166`–`i0167`). |
| `CM-E-0022` | `CM-WV-0002` / Ch.16 / `i0169`–`i0187` | `STILL_IMAGE` + `2x` crop (`RETRIEVED_VERIFIED`) | Squad confinement collapse (`i0170`–`i0171`), Public Safety flesh monopoly (`i0175`), street slap & gum-revenge laugh (`i0176`–`i0179`), master's "screws loose" maxim & first cigarette (`i0180`–`i0182`), unnamed composite hotel devil demanding Denji by name (`i0184`–`i0186`), Power's ambiguous smile & Kobeni's knife cliffhanger (`i0187`). |

### Claim Revisions (`CM-R-0001`–`CM-R-0009` → `CM-C-0002.v2`–`CM-C-0010.v2`)

| Rev ID | Claim Transition | Action | Decisive V02 Evidence & Propagation Summary |
|---|---|---|---|
| `CM-R-0001` | `CM-C-0002.v1` → `.v2` | `REVISE` | `CM-E-0013`, `CM-E-0014`, `CM-E-0020`: Integrates self-sacrificial loyalty (`i0043`–`i0044, i0070`) alongside gendered callousness (`i0015`–`i0016`) and instant erotic vulnerability (`i0134`–`i0135`). |
| `CM-R-0002` | `CM-C-0003.v1` → `.v2` | `STRENGTHEN` | `CM-E-0017`: Power's flat triple-grope (`i0088`–`i0096`) directly confirms hedonic flatness and deepens Denji's existential pursuit dread. |
| `CM-R-0003` | `CM-C-0004.v1` → `.v2` | `REVISE` | `CM-E-0013`, `CM-E-0014`, `CM-E-0016`, `CM-E-0022`: Adds partial arm-blade retraction (`i0014`–`i0015`), blood-volume cap (`i0042`), transfusion reattachment (`i0068`), and named external targeting (`i0186`). |
| `CM-R-0004` | `CM-C-0005.v1` → `.v2` | `STRENGTHEN` | `CM-E-0016`, `CM-E-0017`: Exposes Makima's identical dominance-plus-exclusivity script deployed across both Aki (`i0079`) and Denji (`i0098`–`i0105`). |
| `CM-R-0005` | `CM-C-0006.v1` → `.v2` | `STRENGTHEN` | `CM-O-0016`: Extends zero Makima interiority, private domesticity, and combat feats across `352` cumulative narrative pages (`179` V01 + `173` V02). |
| `CM-R-0006` | `CM-C-0007.v1` → `.v2` | `REVISE` | `CM-E-0015`, `CM-E-0016`, `CM-E-0018`, `CM-E-0020`, `CM-E-0022`: Roots Aki's vengeance in Taiyō's 11/18 death (`i0110`–`i0118`) and documents audience-modulated softening (`i0065`–`i0080` vs. `i0129`). |
| `CM-R-0007` | `CM-C-0008.v1` → `.v2` | `REVISE` | `CM-E-0014`, `CM-E-0016`, `CM-E-0017`, `CM-E-0022`: Adds blood-warmth epiphany (`i0032`), apology & fulfilled bargain (`i0037, i0087`–`i0092`), feral domestic friction (`i0080`–`i0081`), and `i0187` ambiguous smile. |
| `CM-R-0008` | `CM-C-0009.v1` → `.v2` | `REVISE` | `CM-E-0016`, `CM-E-0018`, `CM-E-0019`, `CM-E-0021`: Adds bodily-toll contracts, ability termination on death, fear-feeding, post-Gun-Devil global strengthening, flesh homing, and 8F spacetime trapping. |
| `CM-R-0009` | `CM-C-0010.v1` → `.v2` | `REVISE` | `CM-E-0017`–`CM-E-0022`: Adds 6-member Division 4 roster, 1-year attrition, Public Safety flesh monopoly, `国土交通省`/corpse-utilization filings, global gun bans/censorship, and coerced recruitment. |

### Revised V01 Claims (`.v2`) & New V02 Claims (`CM-C-0011.v1`–`CM-C-0016.v1`)

| Claim ID | Warrant / Confidence | Boundary | Proposition, Support, Counterevidence & Rival | Full Argument |
|---|---|---|---|---|
| `CM-C-0002.v2` | `INFERENCE` / `HIGH` | `V02` | Denji's ethics combine genuine self-sacrificial loyalty toward personal bonds (`i0043`–`i0044`, `i0070`) and protective instinct for female civilians (`i0009`) with stark gendered callousness toward male strangers (`i0015`–`i0016`) and instant vulnerability to erotic bribery (`i0134`–`i0135`). *Rival:* purely impulsive self-interest (`CM-D-0002` resolved nuanced). | [V02 reading §4, §12](readings/CM_JP_V02_READING.md) |
| `CM-C-0003.v2` | `INFERENCE` / `HIGH` | `V02` | Attaining Power's three gropes produces immediate existential flatness (`i0092`–`i0094`) and explicit dread of perpetual emptiness (`i0096`–`i0097`), proving Denji craves mutual understanding (`i0098`) yet remains easily redirected by sensory escalation (`i0100`, `i0134`). | [V02 reading §4, §12](readings/CM_JP_V02_READING.md) |
| `CM-C-0004.v2` | `OBSERVATION` / `HIGH` | `V02` | Denji's unnamed merged state permits partial forearm-blade retraction with superhuman strength (`i0014`–`i0015`), hits a hard blood-volume ceiling (`i0042`), reattaches severed limbs via blood transfusion (`i0068`), and now draws explicit named external targeting (`i0186`). | [V02 reading §5, §8](readings/CM_JP_V02_READING.md) |
| `CM-C-0005.v2` | `INFERENCE` / `HIGH` | `V02` | Makima deploys an identical dominance-plus-exclusivity conditioning script across subordinates—neutralizing Aki via 「首輪(くびわ)」 (“collar”) + most-trusted flattery (`i0079`) and grooming Denji tactually/erotically as uniquely special (`i0098`–`i0105`). *Rival:* unsentimental anti-apocalypse utility (`CM-D-0001`). | [V02 reading §7, §11](readings/CM_JP_V02_READING.md) |
| `CM-C-0006.v2` | `OBSERVATION` / `HIGH` | `V02` | Zero Makima interiority, private domesticity, or demonstrated combat feats persist across `352` cumulative main-narrative chapter occurrences (`179` V01 + `173` V02). | [V02 reading §5, §6](readings/CM_JP_V02_READING.md) |
| `CM-C-0007.v2` | `INFERENCE` / `HIGH` | `V02` | Aki's vengeance stems specifically from sending frail brother Taiyō indoors seconds before the 11/18 Gun Devil strike (`i0110`–`i0118`); beneath harsh public rhetoric performed before rookies (`i0077`, `i0129`), V02 documents concrete private softening (`i0065`, `i0067`–`i0075`, `i0080`, `i0128`) rooted in his protective youth with Himeno (`i0178`–`i0181`). | [V02 reading §5, §7](readings/CM_JP_V02_READING.md) |
| `CM-C-0008.v2` | `INFERENCE` / `HIGH` | `V02` | Power's blood-warmth epiphany (`i0032`), sincere apology (`i0037`), fulfilled triple-grope bargain (`i0087`–`i0091`), and camaraderie (`i0092`) coexist with feral domestic defiance (`i0080`–`i0081`), casual threat-testing (`i0152`), and ambiguous smiling at Denji's hotel ransom (`i0187 / panel 1`). | [V02 reading §4, §7](readings/CM_JP_V02_READING.md) |
| `CM-C-0009.v2` | `OBSERVATION` / `HIGH` | `V02` | Devil mechanics include bodily-toll hunter contracts (`i0069`, `i0151`), automatic power release upon devil death (`i0162`), tactical fear-harvesting (`i0164`), post-Gun-Devil global strengthening (`i0119`), Gun Devil flesh-fragment power-ups and mutual homing (`i0121`–`i0122`), and closed spatial-temporal trapping (`i0154`–`i0165`). | [V02 reading §8](readings/CM_JP_V02_READING.md) |
| `CM-C-0010.v2` | `OBSERVATION` / `HIGH` | `V02` | Public Safety operates a 6-member Division 4 squad (`i0125`, `i0139`), faces 1-year death/private-defection attrition (`i0140`), holds a legal monopoly on Gun Devil flesh (`i0175`), files inter-ministry damage and devil-corpse utilization forms (`i0094`–`i0095`), operates under global gun bans/media censorship (`i0119`), and recruits economically coerced youth (`i0163`). | [V02 reading §8](readings/CM_JP_V02_READING.md) |
| `CM-C-0011.v1` | `INFERENCE` / `HIGH` | `V02` | Denji's Ch. 10 「夢(ゆめ)バトル」 (“dream battle”) manifesto (`i0051`–`i0054`) rejects the moral hierarchy separating "noble" motivations from "vulgar" survival desires, staking dignity on commitment intensity rather than respectability (`CM-E-0015`). | [V02 reading §4, §12](readings/CM_JP_V02_READING.md) |
| `CM-C-0012.v1` | `OBSERVATION` / `HIGH` | `V02` | The Gun Devil catastrophe 13 years ago (November 18, 10:00 AM, `1,123,457` listed fatalities across eight territories, `CM-E-0018`) serves as the series' structural pivot binding global gun prohibition, media censorship, universal devil strengthening, and Aki's personal trauma. | [V02 reading §4, §8](readings/CM_JP_V02_READING.md) |
| `CM-C-0013.v1` | `INFERENCE` / `HIGH` | `V02` | Himeno's teasing bravado (`i0131`–`i0136`), nicotine reliance (`i0173`), and Ghost-hand deterrence (`i0151`–`i0153`) insulate chronic bereavement trauma after losing five prior buddies (`i0143`) and enduring bereaved-family reprisal (`i0176`–`i0177`), anchoring her devotion to Aki's survival (`CM-E-0020`, `CM-E-0022`). | [V02 reading §5, §7](readings/CM_JP_V02_READING.md) |
| `CM-C-0014.v1` | `INFERENCE` / `MODERATE` | `V02` | The unnamed master's maxim—「悪魔(あくま)が恐(おそ)れるデビルハンターは… 頭(あたま)のネジがぶっ飛(と)んでるヤツだって」 (“The Devil Hunters that devils fear… are the ones with a few screws loose in their heads”, `i0180`)—predicts why deprivation-hardened minds like Denji (`i0055`, `i0166`–`i0167`) outlast anxious conformists (`i0170`). *Counterexample:* Kobeni's `i0187` terror snap turns unhingedness against teammates. | [V02 reading §10, §12](readings/CM_JP_V02_READING.md) |
| `CM-C-0015.v1` | `INFERENCE` / `HIGH` | `V02` | Kobeni's confession that parental pressure left only 「風俗(ふうぞく)かデビルハンター」 (“the sex trade or Devil Hunter”) (`i0163`, `CM-E-0021`) generalizes Volume 1's debt-bondage recruitment across gender and class, framing her knife breakdown (`i0187`) as institutional terror rather than casual villainy (`CM-D-0005`). | [V02 reading §5, §11](readings/CM_JP_V02_READING.md) |
| `CM-C-0016.v1` | `HYPOTHESIS` / `MODERATE` | `V02` | The convergence of Himeno's causative suspicion (「食(た)べたのか 食(た)べさせたのか」 (“Did it eat it, or was it *fed* it?”), `i0123`, `CM-E-0019`) and the unnamed hotel devil's demand for 「デンジという人間(にんげん)」 (“that human named Denji”) (`i0186`, `CM-E-0022`) establishes a credible non-random threat targeting Denji specifically (`CM-D-0004`). | [V02 reading §8, §11](readings/CM_JP_V02_READING.md) |

### Dispute Status Updates (`CM-D-0001`–`0006`) & Forecast Adjudications / New Forecasts (`CM-FC-0001`–`0008`)

| ID | Type | Boundary / Tag | Summary & Resolution Status |
|---|---|---|---|
| `CM-D-0001` | Dispute (`OPEN`) | `V02` (`missing evidence`) | Makima's warmth: tilted strongly toward instrumental conditioning via parallel exclusivity flattery (`i0079`, `i0103`) and sensory grooming (`i0098`–`i0105`), kept open by `0/352` opacity and `i0099` bite fixation. |
| `CM-D-0002` | Dispute (`RESOLVED_NUANCED`) | `V02` (`interpretation`) | Denji's rescue solidarity: Position A (dual-layered solidarity) confirmed via `i0043`–`i0044`, `i0070`, qualified by gendered callousness (`i0015`–`i0016`) and impulsive erotic vulnerability (`i0134`–`i0135`). |
| `CM-D-0003` | Dispute (`OPEN`) | `V02` (`missing evidence`) | Referent of V01 `i0155` 「期待(きたい)に応(こた)えられそうなのが一匹(いっぴき)」 (“one capable of meeting expectations”): strengthened toward Denji (`i0103`), kept open by parallel Aki praise (`i0079`) and veteran Himeno (`i0151`). |
| `CM-D-0004` | Dispute (`OPEN`) | `V02` (`missing evidence`) | How the unnamed Morino Hotel devil knows Denji's name (`i0186`): coordinated external actor feeding fragments (`i0123`) vs. organic eavesdropping/resonance on 8F. |
| `CM-D-0005` | Dispute (`OPEN`) | `V02` (`state/context` & `interpretation`) | Kobeni's knife attack (`i0187 / panel 4`) and Power's bright smile (`i0187 / panel 1`): confinement-panic snap vs. latent lethal pragmatism (`i0139`), and self-preserving reversion vs. fiendish bravado. |
| `CM-D-0006` | Dispute (`OPEN`) | `V02` (`missing evidence`) | Scope of Public Safety's 「悪魔(あくま)の死体利用(したいりよう)」 (“devil corpse utilization”, `i0094`): routine forensics vs. institutionalized state devil-resource exploitation. |
| `CM-FC-0001` | Forecast (`CONFIRMED`) | `V01→V02` (`CONTAMINATED_PROSPECTIVE_QUARANTINED` / `RETROSPECTIVE_CONSISTENCY_TEST`) | Denji kills Bat Devil (`i0024`–`i0025`), extracts caged Nyāko & Power alive (`i0033`–`i0035`), shifts toward camaraderie (`i0037`, `i0092`), and tests Power's bargain (`i0083`–`i0091`). |
| `CM-FC-0002` | Forecast (`PARTIALLY_CONFIRMED / MODIFIED`) | `V01→V02` (`CONTAMINATED_PROSPECTIVE_QUARANTINED` / `RETROSPECTIVE_CONSISTENCY_TEST`) | Blood economics recur inversely (`i0042` cap, `i0068` transfusion); surveillance scrutiny (`i0070`) is covertly handled by Aki (`i0072`–`i0073`), while Makima redirects consequences into cohabitation and Gun Devil hunting (`i0078`–`i0105`). |
| `CM-FC-0003` | Forecast (`CONFIRMED`) | `V01→V02` (`CONTAMINATED_PROSPECTIVE_QUARANTINED` / `RETROSPECTIVE_CONSISTENCY_TEST`) | Achieving transactional groping with Power (`i0087`–`i0091`) produces immediate hedonic flatness (`i0092`–`i0094`) and desire for reciprocal intimacy (`i0096`–`i0098`). |
| `CM-FC-0004` | Forecast (`CONFIRMED / EXPANDED`) | `V01→V02` (`CONTAMINATED_PROSPECTIVE_QUARANTINED` / `RETROSPECTIVE_CONSISTENCY_TEST`) | V01's U.S./Soviet hints expand into the Gun Devil catastrophe (U.S. terror trigger, Soviet `210s` / `155,302` dead, global gun bans & media censorship, `i0108`–`i0119`), though V01 boardroom officials do not reappear. |
| `CM-FC-0005` | Forecast (`OPEN`) | `CM-FREEZE-V02-EXIT` (`CONTAMINATED_PROSPECTIVE_QUARANTINED`) | Denji survives Kobeni's knife panic (`i0187`) and the unnamed hotel devil's ransom offer via squad fracture and chainsaw blood-regeneration consistent with the "screws loose" maxim (`i0180`). |
| `CM-FC-0006` | Forecast (`OPEN`) | `CM-FREEZE-V02-EXIT` (`CONTAMINATED_PROSPECTIVE_QUARANTINED`) | The unnamed hotel devil's knowledge of Denji's name (`i0186`) and Himeno's deliberate-feeding suspicion (`i0123`) converge on an intelligent hostile faction hunting Denji / Pochita. |
| `CM-FC-0007` | Forecast (`OPEN`) | `CM-FREEZE-V02-EXIT` (`CONTAMINATED_PROSPECTIVE_QUARANTINED`) | Post-hotel, Himeno's French-kiss promise (`i0134`), Aki bond (`i0143`, `i0174`–`i0182`), and withheld 「切(き)り札(ふだ)」 (“trump card”, `i0152`) collide directly with Aki's suicidal Gun Devil fixation. |
| `CM-FC-0008` | Forecast (`OPEN`) | `CM-FREEZE-V02-EXIT` (`CONTAMINATED_PROSPECTIVE_QUARANTINED`) | Power's ambiguous smile (`i0187 / panel 1`) immediately tests whether her Ch. 9–12 camaraderie with Denji holds under hotel survival duress or briefly reverts before stabilizing. |
