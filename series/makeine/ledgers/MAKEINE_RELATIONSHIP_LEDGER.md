---
title: "Makeine — Directed relationships"
artifact_id: MAKEINE_RELATIONSHIP_LEDGER
artifact_type: relationship_ledger
series: makeine
version: "1.1"
status: canonical
supersedes: []
superseded_by: []
do_not_use_as_current_authority: false
do_not_use_as_literary_evidence: false
authority_generation: MAKEINE-NOVEL-RUN-01
source_boundary: "MK-NOVEL-RUN-01: V01 accepted (MK-LN-V01 s001-s041)"
canonical_home: series/makeine/ledgers/MAKEINE_RELATIONSHIP_LEDGER.md
created: 2026-12-01
last_updated: 2026-12-03
recommended_reasoning_class: SUBSTANTIVE_ANALYSIS
---

# Makeine — Directed relationships

## Responsibility and present state

Preserve how one named person treats another, what each can know and how their conduct changes. **Relationship records: 18 directed records (`MK-REL-001`–`MK-REL-018`, `V01` accepted baseline).** Every pairing separates `A → B` from `B → A` and retains competing nonromantic and romantic explanations explicitly.

## Relationship-record schema

| Field | Required meaning |
| --- | --- |
| `relationship_id`, `source_stream` | Stable dyad/group identity and separately scoped novel/anime evidence |
| `actor`, `recipient`, `observers` | Directional agency, addressee and other participants; never assume reciprocity |
| `source_boundary`, `story_time` | When the conduct occurs and what has been admitted |
| `public_label`, `private_account` | Source-used relationship terms and reported self-understanding, with speaker attribution |
| `conduct` | Concrete help, avoidance, teasing, disclosure, initiative, conflict, repair or other observed interaction |
| `trust_and_access` | What is entrusted, disclosed, withheld or misunderstood; distinguish access from inferred intimacy |
| `obligation_and_power` | Constraints, dependency, asymmetry and practical stakes when supported |
| `affect_and_attachment` | Supported interpretations of comfort, attraction, disappointment or jealousy; alternatives remain explicit |
| `change`, `counterconditions` | What changed, contextual exceptions, opportunity to observe and rival causal explanations |
| `epistemic_status` | Depicted conduct, report, narratorial framing, analytical inference or hypothesis |
| `evidence_ids`, `claim_ids`, `transaction` | Exact source observations, current claim/revision state and acceptance record |

## Interpretation and preservation

Separate A's belief about B, B's stated view, observable behavior, the narrator's reading and the analyst's inference. A mutual relationship claim needs support for both directions. Treat a failure to say something differently from a source-established absence of feeling.

Romantic, friendly, habitual, situational and performative explanations can compete. Record what evidence would distinguish them, not only the interpretation currently favored. Narrative framing can invite a reading without establishing a person's conscious motive. A later episode's staging cannot decide what happened inside a novel character's mind.

Retain ordinary interactions as well as crises: who initiates, accommodates, listens, interrupts, invites, jokes or withdraws, and under what conditions. Do not reduce a person to a relational role. Keep the record's detail sufficient for portraits to reconstruct how this person behaves differently with different people.

The integrator closes updates with the [reading transaction](../integration/MAKEINE_READING_TRANSACTION_PROTOCOL.md), cross-links person-specific consequences to the [character ledger](MAKEINE_CHARACTER_STATE_LEDGER.md), and routes revisions through the [claim ledger](MAKEINE_CLAIM_AND_DISCLOSURE_LEDGER.md).

---

## Directed Relationship Records (`NOVEL` — `V01` Baseline)

*All records below carry `source_stream: NOVEL`, `source_boundary: V01`, `transaction: MK-NOVEL-RUN-01/V01 (ACCEPTED 2026-12-03)`.*

| Rel ID | Actor → Recipient | Public Label / Private Account | Conduct, Trust, Obligation & Change (V01) | Affect, Attachment & Competing Hypotheses | Evidence / Claims |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `MK-REL-001` | Kazuhiko → Anna | Classmate / creditor → voluntary friend (`友達になってくれないか！` `[s038:p0005]`; inwardly `並んでいる時間が好きだ` `[s038:p0053]`) | Pays ¥3,617 + ¥1,000, rescues from Karen hug (`[s014:p0083]`–`[s014:p0094]`), maintains daily stairwell lunches (`¥3,617→¥3,267→¥2,867→¥2,367→¥1,867→¥2,867`), panics over rumors and unilaterally zeroes ledger (`[s034:p0100]`), suffers appetite loss (`[s034:p0157]`), physically defends her against Sousuke (`[s034:p0399]`–`[s034:p0412]`), initiates explicit friendship (`[s038:p0005]`). | **H1 (Primary V01 fit):** First real friendship & protective respect (actively defends her love for Sousuke `[s034:p0138]`, `[s034:p0405]`; rejects quick crushes `[s038:p0032]`). **H2 (Open):** Physical fluster (`[s028:p0051]`, `[s030:p0839]`), gaze-tracking (`[s034:p0216]`), and closing warmth as nascent pre-romantic seed. | `MK-EV-000003`–`000004`, `000008`, `000014`, `000021`–`000023` / `MK-CL-000005` |
| `MK-REL-002` | Anna → Kazuhiko | Stranger/debtor (`反応は『無』` `[s018:p0159]`) → sole safe confidant (`[s024:p0221]`) → confirmed friend (`そもそも友達でしょ` `[s038:p0042]`, `振られ仲間` `[s038:p0059]`) | Cooks steadily improving bentos despite mother's Sousuke assumption (`[s018:p0031]`), worries about his loneliness (`[s022:p0269]`), bristles when teasing is brushed off (`……そんなこと？` `[s030:p0863]`), withdraws hurt at abrupt write-off (`[s034:p0119]`, `[s034:p0145]`), demands bilateral consensus (`[s036:p0015]`), reflexively pre-rejects him (`[s038:p0005]`), then affirms friendship (`[s038:p0042]`). | **H1 (Primary V01 fit):** Platonic confidant + post-dump wounded pride (still explicitly loves Sousuke `[s036:p0001]`; preps rejection `[s038:p0005]`). **H2 (Open):** Aesthetic sandwiches (`[s034:p0153]`), grooming (`[s036:p0224]`), and `……そっちかー` (`[s038:p0015]`) as early unrecognized investment. | `MK-EV-000003`–`000004`, `000006`–`000007`, `000018`, `000021`–`000023` / `MK-CL-000006` |
| `MK-REL-003` | Kazuhiko → Lemon | Distant `カースト上位` athlete → respected clubmate (`焼塩さん`→`焼塩` `[s030:p0124]`–`[s030:p0140]`) | Avoids seat awkwardly (`[s014:p0048]`), tactically schedules Mitsuki visit for her (`[s020:p0036]`), protects her during 35°C heatstroke (`[s020:p0115]`–`[s022:p0009]`), respects her emotional grace (`[s030:p0089]`) and Ch. 4 advice (`[s034:p0219]`–`[s034:p0222]`). | Non-romantic friendly admiration despite brief physical awareness (`[s020:p0119]`, `[s028:p0060]`). | `MK-EV-000008`, `000016`, `000021` / `MK-CL-000007` |
| `MK-REL-004` | Lemon → Kazuhiko | Ignored classmate → trusted buddy (`ぬっくん` `[s020:p0111]`, `呼び捨てでいいよ` `[s030:p0124]`) | Revises opinion (`あんた結構いい奴だね` `[s020:p0049]`), shares spoon (`[s022:p0254]`), drags him into beach sprint (`[s030:p0105]`), draws him in picture diary (`[s032:p0091]`), actively nudges him to reconcile with Anna (`[s034:p0216]`–`[s034:p0222]`). | **H1 (Strong V01 fit):** Safe platonic camaraderie (`甘えたい時もあるんだよ` `[s030:p0132]` = low-guard post-heartbreak indulgence, corroborated by matchmaking nudge `[s034:p0216]`). **H2 (Weak):** Rebound testing. | `MK-EV-000008`, `000016`, `000021` / `MK-CL-000007` |
| `MK-REL-005` | Kazuhiko → Komari | Bewildering eccentric → respected writer & prickly comrade (`小鞠さん`→`小鞠`/`お前` `[s022:p0448]`, `[s022:p0451]`) | Hands phone charger (`[s016:p0089]`), praises prose (`[s030:p0283]`), shares stairwell hideout after bathroom-lunch disclosure (`[s024:p0302]`–`[s024:p0312]`), silently honors request to cry alone (`[s030:p0915]`), gives vending-machine & `特濃` milk (`[s034:p0296]`, `[s036:p0115]`). | Protective, non-romantic fellow-outcast solidarity (briefly notes cuteness `[s036:p0130]` without romantic shift). | `MK-EV-000005`, `000010`, `000013`, `000019`, `000022`–`000023` / `MK-CL-000008` |
| `MK-REL-006` | Komari → Kazuhiko | Terrified stranger (`温水君` + `です/ます`) → prickly reliant ally (`温水`/`お前`, `『明日だけでなくて、ずっと』` `[s024:p0019]`) | Smacks him to stay in club permanently (`[s024:p0011]`–`[s024:p0021]`), speaks aloud without phone (`[s024:p0313]`), trusts him with sparkler grief (`[s030:p0900]`–`[s030:p0917]`), pushes his writing (`[s032:p0111]`), calls Anna to "save" him (`[s034:p0378]`), sacrifices herself to Lemon's drills (`か、貸し、だぞ` `[s036:p0189]`). | Non-romantic deep peer trust & club solidarity (freshly rejected by Tamaki; actively runs wingman for Kazuhiko/Anna). | `MK-EV-000005`, `000010`, `000013`, `000019`, `000022`–`000023` / `MK-CL-000008` |
| `MK-REL-007` | Kazuhiko → Kaju | Older brother (`佳樹`/`お前`; `お兄ちゃん` `[s034:p0194]`) | Affectionate exasperation; naturally carries her grocery bag (`[s024:p0029]`), feels moved to try harder by her pride (`[s024:p0081]`), casually enforces boundaries (wrapping her in futon `[s034:p0196]`–`[s034:p0201]`). | Steady sibling affection with firm pragmatic boundaries. | `MK-EV-000005`, `000011`, `000021` / `MK-CL-000009` |
| `MK-REL-008` | Kaju → Kazuhiko | Devoted sister (`お兄様`; publicly humble `兄` `[s033:p0022]`) | Cooks bento/dinner, genuinely worries over his isolation (aborted dry-goods `赤飯` `[s024:p0044]`–`[s024:p0072]`), conducts covert camp observation & `赤飯` delivery (`[s033:p0030]`, `[s034:p0174]`), actively vets female peers (`佳樹がちゃんと見極めないと` `[s034:p0195]`, cool on Komari `[s034:p0189]`). | Genuine protective pride fused with theatrical brocon devotion and strategic gatekeeping. | `MK-EV-000005`, `000011`, `000020`–`000021` / `MK-CL-000009` |
| `MK-REL-009` | Anna → Sousuke | 12-year childhood friend (`草介` → `あなた` `[s036:p0001]`) | Pushes him to chase Karen (`[s012:p0029]`–`[s012:p0030]`), hides pain under parental expectations (`[s018:p0031]`), finally confesses 12-year ongoing love while releasing all claim on him (`勝手に幸せになっちまえ！` `[s034:p0429]`–`[s036:p0005]`). | Deep, explicit unrequited romantic devotion entering autonomous post-confession release. | `MK-EV-000003`, `000006`, `000022` / `MK-CL-000006`, `000013` |
| `MK-REL-010` | Sousuke → Anna | Childhood friend (`杏菜`) | Chases Karen without looking back (`[s012:p0036]`), suspected Anna's feelings (`[s034:p0359]`), attempts guilt-driven offloading onto Kazuhiko (`[s034:p0336]`, `[s034:p0397]`), accepts Anna's autonomous rejection of his pity (`[s036:p0001]`–`[s036:p0006]`). | Non-romantic fond childhood attachment clouded by oblivious guilt (not malice). | `MK-EV-000003`, `000022` / `MK-CL-000013` |
| `MK-REL-011` | Anna ↔ Karen (asymmetric) | Public `親友` (`華恋ちゃん` / `杏菜`); Anna privately `乳牛女`/`悪魔` (`[s014:p0004]`, `[s014:p0166]`) | *Anna → Karen:* Torn between valuing friendship (`[s012:p0107]`) and jealous hurt; shifts to another classroom group by Ch. 4 (`[s034:p0021]`). *Karen → Anna:* Warm hugs & persistent trio invitations (`[s014:p0077]`, `[s018:p0329]`). | Karen's awareness of Anna's pain is `UNRESOLVED` (oblivious sincerity/new-couple shyness `[s018:p0337]` vs. Anna's hostile projection). | `MK-EV-000003`–`000004` / `MK-CL-000006` |
| `MK-REL-012` | Lemon → Mitsuki / Mitsuki → Lemon | Elementary-school childhood friends (`光希` / `檸檬`) | *Lemon → Mitsuki:* Unvoiced crush (`[s030:p0093]`), avoids club walk-home after reveal (`[s026:p0021]`), grieves not being seen as a girl (`[s030:p0095]`). *Mitsuki → Lemon:* Warm casual care (jelly, cheek-wipe `[s022:p0183]`–`[s022:p0192]`), self-effacing obliviousness (`[s024:p0361]`, `[s024:p0372]`). | Unspoken one-sided romantic longing met by warm, oblivious platonic care; closure untested in V01. | `MK-EV-000008`, `000014`–`000016` / `MK-CL-000011` |
| `MK-REL-013` | Mitsuki ↔ Chihaya | Cram-school peers → newly dating couple (`千早` / `光希さん` + `です/ます`) | Intellectual rapport (`特進コース` `[s018:p0115]`), calm mutual dating (`つい最近` `[s026:p0010]`); Mitsuki declines Thu study room easily (`[s022:p0201]`) and Chihaya departs gracefully (`[s022:p0203]`). | Low-drama mutual early romance; Chihaya's interiority `UNRESOLVED`. | `MK-EV-000008`, `000014`, `000025` / `MK-CL-000011` |
| `MK-REL-014` | Komari → Tamaki / Tamaki → Komari | Club junior & president (`部長` / `小鞠ちゃん`) | *Komari → Tamaki:* Sincere first love sparked by recognition & bare-handed protection (`[s030:p0555]`–`[s030:p0569]`), transitions cleanly to continued literary mentorship after rejection (`[s032:p0049]`). *Tamaki → Komari:* Warm pride in her writing (`[s030:p0282]`), momentarily flattered (`[s030:p0664]`), cleanly rejects her (`[s030:p0900]`). | Cleanly resolved one-sided crush preserved as healthy mentorship. | `MK-EV-000017`–`000019` / `MK-CL-000012` |
| `MK-REL-015` | Tamaki ↔ Koto | 10-year childhood friends → reciprocal couple (`古都` / `慎太郎`) | Stalled by mutual misreading of Christmas non-confession (`[s030:p0768]`–`[s030:p0771]`); Koto guarded him from rivals since middle school (`[s030:p0816]`). Camp slap & Kazuhiko's bus-stop intervention unlock open mutual commitment (`[s030:p0825]`–`[s030:p0828]`, `[s032:p0082]`). | Confirmed mutual long-term romantic attachment (V01's structural counter-inversion where the childhood friend wins). | `MK-EV-000012`, `000018`–`000019` / `MK-CL-000012` |
| `MK-REL-016` | Komari ↔ Koto | Fujoshi clubmates & senior/junior (`先輩` / `小鞠ちゃん`) | Shared literary/BL bond (`[s016:p0014]`–`[s016:p0019]`) briefly fractured by Tamaki rivalry (`[s030:p0577]`) and actively healed by Komari's morning initiative (`先輩いないと、寂しい` `[s032:p0062]`–`[s032:p0075]`). | Durable affection and mentorship resilient enough to survive romantic loss. | `MK-EV-000005`, `000018`–`000019` / `MK-CL-000008`, `000012` |
| `MK-REL-017` | Peer Girl Solidarity (`Anna ↔ Lemon`, `Anna ↔ Komari`, `Lemon ↔ Komari`) | First-year Literature Club peers (`檸檬ちゃん`/`八奈ちゃん`/`小鞠ちゃん`) | Anna & Lemon bond rapidly (`新入部員` crown `[s026:p0031]`, famires consolation `[s026:p0060]`, Lemon decodes Anna's muffled speech `[s030:p0632]`); Anna & Komari warm from `泥棒猫` frost (`[s018:p0225]`) to shared books (`[s036:p0201]`); Lemon breezes through Komari's walls (`[s030:p0370]`) while Komari tactically deploys Lemon's energy (`[s036:p0174]`). | Organic non-competitive group solidarity independent of Kazuhiko. | `MK-EV-000014`, `000016`, `000022`–`000023`, `000027` / `MK-CL-000006`, `000007`, `000008` |
| `MK-REL-018` | Institutional & Male-Peer Dyads (`Shikiya → Kaju`, `Kazuhiko ↔ Tamaki/Sousuke`, `Amanatsu ↔ Konuki`) | Student council, peer, and faculty ties | Shikiya notices Kaju's skill (`君……よく働く……` `[s033:p0014]`) and links her to President Houkobaru (`[s033:p0026]`); Kazuhiko shares easy banter with Tamaki (`[s028:p0016]`) and warm report-card chat with Sousuke (`[s036:p0069]`–`[s036:p0078]`); Amanatsu and Konuki maintain high-school classmate camaraderie (`小抜ちゃん` `[s022:p0036]`, `[s022:p0058]`). | Grounding institutional/social fabric beyond the core quartet. | `MK-EV-000020`, `000029`–`000030` / `MK-CL-000009`, `000010`, `000013` |
