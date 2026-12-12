---
title: "Birdie Wing — Competitive State Ledger"
artifact_id: BW_COMPETITIVE_STATE_LEDGER
artifact_type: competitive_state_ledger
series: birdie-wing
version: "1.0"
status: canonical
authority_generation: BW-INITIAL
authority_scope: "Cumulative competition, golf technique and institutional access state"
source_boundary: "BW-E01 (S01E01) admitted"
created: 2026-12-11
last_updated: 2026-12-11
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
do_not_use_as_literary_evidence: true
---

# Birdie Wing — Competitive State Ledger

This ledger tracks the rules and material conditions that govern who can play, what a player can attempt and what an outcome changes. The [method](BW_ANALYTICAL_METHOD.md) governs what qualifies as an observation. Link every delta to a reading and [evidence reference](BW_EVIDENCE_AND_CLAIM_LEDGER.md). Coverage starts at `BW-E01`.

## Match and shot state

Assign a stable contest ID at first disclosure and reuse it for later turns, replays and resolution. Record only known score or hole state, with unknowns explicit. Keep story order and disclosure order separate. Record a single consequential shot as a turn within its contest. Retain the claim history when a correction changes an established result.

| Contest / turn ID | Episode and story position | Participants and format | Entering score, conditions and stakes | Attempt and observed or reported result | Exiting state and implications | Evidence / uncertainty |
| --- | --- | --- | --- | --- | --- | --- |
| `BW-CT-001` | `BW-E01` (`00:00:01`–`00:02:05`, final round) | Disguised Eve (as Chris Christina) in Nafrece Ladies Open (72-hole official pro tour, Hole 18 `467Y Par 4`) | `-6` on HUD (`F:000002, 000045`), 4th after 6 straight back-nine birdies from 38th; strong wind; Chris needs top-50 money-list 10-year continuous seed (`C0016`) and paid wire fee to finish 4th without winning (`C0025`–`C0026`) | Rejects caddie's `5`-iron for `7`-iron (`F:000019`); sticks high-spin 2nd shot ~1 m from cup (`C0011`); Hole 18 birdie putt cut-elided | Contractual 4th-place target and bank wire confirmed (`C0034`); Aoi detects sandbagging on TV (`C0024`) without suspecting impersonation | `BW-E01-EV-001`, `EV-002`, `EV-003`; final numeric score (`-6` vs `-7`) unshown ([E01 Reading](episodes/e01/BW_E01_DEEP_READING.md)) |
| `BW-CT-002` | `BW-E01` (`00:04:05`–`00:09:13`, night) | Eve (3 clubs + Lily proxy) vs. masked `"CC"` (Chris Christina, red `Arios` bag) + broker Kevin; informal `1H` (`343Y Par 4`) underground rail-yard match | `6,000 Euru` (`ユール`, 10× normal ~`600 Euru`); active freight track on left; formal rules suspended | CC drives `230Y` fairway (`C0085`); Lily hits Eve's delegated tee shot `>70Y` (`C0090`); Eve hits `Blue Bullet` driver off deck ~`270Y`, threading cleanly between moving boxcars without contact (`00:08:11`–`00:08:16`), smashing greenside bunker rake (`~00:08:25`) to stop inches from cup (not holed) | Eve unmasks Chris with `7`-iron grip (`00:08:57`–`00:08:59`); Chris folds mid-hole (forfeit & `6,000 Euru` payout cut-elided, reported by Lily `C0143`–`C0144`) | `BW-E01-EV-005`–`EV-009`; rake targeting vs. opportunistic read remains rival explanations |
| `BW-CT-003` | `BW-E01` (`00:13:46`–`00:19:03`, next morning) | Eve (3 clubs) vs. Hélène Robert (Nafrece U15 junior champion, substituted by uncle Robert); unsanctioned `3`-hole match on U15 Championship resort course | `2,000 Euru` (if Eve wins) vs. Lily's undisclosed `1/60 PG RX-78-2` Gunpla (`F:000689`); Hole 1 `383Y Par 4` with central pine, right pond, left bunker | H1: Eve hits `Blue Bullet` shearing pine branch (`C0226`), hooded `7`-iron onto green (`C0230`), flagstick-in birdie putt (`F:000590`, legal under 2019+ Rule 13.2a); Hélène's H1 play/score cut-elided. H2: Eve hits `Blue Bullet` off tee (`C0243`); Hélène forfeits immediately (`C0245`) | Eve wins `2,000 Euru` (handover cut-elided) and Lily keeps Gunpla; Hélène publicly cites U15 tourney in 2 days while privately terrified of being crushed by her age-4 ideal (`C0259`–`C0266`) | `BW-E01-EV-013`, `EV-014`, `EV-015`; Hélène's Hole 1 score unshown |
| `BW-CT-004` | `BW-E01` (`00:19:49`–`00:22:13.5`, resort Hole 2 tee) | Aoi Amawashi (`48`-inch driver) vs. Eve (3 clubs); ad-hoc demonstration converting to zero-Euru duel | Eve demands ≥`100 Euru`; Aoi refuses wagering (`神聖なゴルフ`, `C0297`) and offers 1 swing to persuade Eve (`C0300`) | Aoi's serene-smile `48`-inch drive sends her yellow `パッくん` ball visibly rolling past Eve's resting H2 `Blue Bullet` ball (`00:21:20`–`00:21:22`, `F:000765`); Eve vows zero-Euru duel & swings between white tee markers (`00:22:07`–`00:22:13.5`, ball flight cut-elided) | Both commit to a zero-Euru "life-or-death" match (`C0318`–`C0319`); exact hole count, rules, and match outcome deferred to `BW-E02+` | `BW-E01-EV-016`, `EV-017`; no scored hole completed in `BW-E01` |

## Technique and constraint

Track the conditions, demonstrated result, failures, and any cost or limit of a technique. A character's description enters with its attribution. Revisit limits when evidence tests them again.

| Technique / delta ID | Named actor | Episode / situation | Attempt, conditions and outcome | Limit, cost or counterexample | Evidence / confidence |
| --- | --- | --- | --- | --- | --- |
| `BW-TQ-001` | Eve (`イヴ`) | `BW-E01` (Rail-yard H1 `00:07:53`; Resort H1 `00:15:54` & H2 `00:17:37`) | **`直撃のブルー・バレット` (Direct-Impact Blue Bullet):** Only demonstrated color of `虹色の弾丸` / `レインボー・バレット`. Driver off deck (~`270Y`, clean boxcar-gap pass + single bunker-rake ricochet to inches) and off tee (shearing thick pine limb; deep fairway H2 drive). Shouted aloud in all 3 uses. | **First verified limit:** Cleanly outdriven in carry/roll by Aoi's relaxed `48`-inch drive on Hole 2 (`00:21:20`–`00:21:22`, `C0307`). Other rainbow color variants unseen/unexplained in `BW-E01`. | `BW-E01-EV-006`, `EV-007`, `EV-014`, `EV-015`, `EV-017` (Depicted observation) |
| `BW-TQ-002` | Eve (`イヴ`) | `BW-E01` (Pro H18 `00:00:25`; Resort H1 `00:16:37`–`00:16:58`) | **3-Club Versatility (Hooded `7`-Iron & Aggressive Pin-In Putting):** Rejects `5`-iron for `7`-iron at pro tour (`C0007`); aggressively delofts ("hoods") `7`-iron to hit a zero-waver straight approach (`C0230`–`C0232`); drills legal Rule 13.2a pin-in birdie putt (`F:000590`). | Origin of 3-club kit (economic necessity vs. Leo Millafoden pedagogy) remains open; pro caddie immediately notices anomalous 2-club-shorter clubbing (`C0007`). | `BW-E01-EV-001`, `EV-005`, `EV-013`, `EV-014` (Depicted observation) |
| `BW-TQ-003` | Aoi Amawashi (`天鷲 葵`) | `BW-E01` (Resort H2 tee `00:20:35`–`00:21:23`) | **`48`-Inch Driver Swing (Smiling Backswing):** Handles extra-long `48`-inch shaft smoothly despite slight frame (`C0301`–`C0303`), smiling at the top of her swing (`パッくん、羽ばたいて…大空に！`) to visibly roll past Eve's Hole 2 `Blue Bullet`. | No failure, directional limit, or multi-hole consistency test depicted yet in `BW-E01`. | `BW-E01-EV-017` (Depicted observation) |

## Access and authority

Track consequential changes in eligibility, control of facilities, caddie or coaching support, obligations and sanctions. Identify who imposes or enforces each condition and who is affected.

| Access delta ID | Episode / disclosure horizon | Actor or institution | Mechanism and affected party | Before / after or open constraint | Evidence / competing interpretation |
| --- | --- | --- | --- | --- | --- |
| `BW-AC-001` | `BW-E01` (`00:01:33`–`00:02:23`) | Pro tour seed system / Chris Christina (`Arios`-bag pro) → Eve & Lily | Top-50 money-list 10-year continuous seed fragility (`C0016`) motivates illicit prosthetic body-double contract capped at 4th place (`C0025`–`C0026`), paid by bank wire (`C0034`). | Chris retains seed safety (unshown putt); Eve remains uncredentialed outside pro tour (`C0031`); caddie's suspicion (`C0007`) remains an open detection risk. | `BW-E01-EV-001`, `EV-003`; Chris's `Arios` sponsorship is inferred visually from bag branding (`F:000002, 000045`), not phone text (`F:000053`) |
| `BW-AC-002` | `BW-E01` (`00:10:08`–`00:11:11`) | Corrupt Nafrece police officer → Klein Clara, Eve, Lily & 3 dependent children | Extortion leveraging illegal squatting and unlicensed bar operation (`The White Hart`, `C0156`); officer rejects `10 Euru` bills and presses baton under Klein's chin (`00:10:18`–`00:10:21`). | Eve forfeits entire `6,000 Euru` rail-yard haul (`F:000380`) to repel officer temporarily; household remains under recurring extortion pressure; legal-ID/citizenship status and children's parentage remain `OPEN`. | `BW-E01-EV-009`, `EV-010` (Depicted + Klein testimony) |
| `BW-AC-003` | `BW-E01` (`00:12:52`–`00:19:41`) | Local fixer Robert (`顔役`) & Lily Lipman → Eve & Hélène Robert | Robert overrides gated U15 Championship course access to stage an unsanctioned 3-hole wager (`2,000 Euru` vs. Lily's `1/60 PG` Gundam collateral, `F:000689`) and substitutes niece Hélène (`C0192`). | Eve gains `2,000 Euru` and temporary resort access leading to her encounter with Aoi; how Robert controls U15 venue access remains open. | `BW-E01-EV-012`, `EV-013`, `EV-015`, `EV-016` |
| `BW-AC-004` | `BW-E01` (`00:01:12`, `00:09:13`, `00:13:12`–`00:14:45`) | `AMAWASHI co.` / `Ἀθηνᾶ Golf` (`天鷲世良`, Amane Shinjō) → Aoi Amawashi | Corporate logistics (12-hr flight, pre-booked practice tee times `C0138`, complete U15 opponent scouting `C0177`) paired with maternal victory expectation (`C0180`). | Aoi enters U15 Championship with maximum institutional backing, yet Amane's intelligence dossier has a complete blind spot for unindexed underground player Eve (`C0235`–`C0238`). | `BW-E01-EV-002`, `EV-009`, `EV-012`, `EV-013` |
